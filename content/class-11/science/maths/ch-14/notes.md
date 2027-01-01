# Ch 14 · Probability

Nobody can say what the next throw of a die will be. Yet we can say exactly how much to expect of it. This chapter does it with the sets of Chapter 1 and the counting of Chapter 6, and asks one question: **which outcomes are in, and how much do they weigh together?**

*Read beside the book:* [NCERT Mathematics Class 11, Chapter 14](https://ncert.nic.in/textbook.php?kemh1=14-14). The italic line under a heading names the place there. In the drawings **gold shows the outcomes we are asked about**.

:::tip You need from earlier
- **Union, intersection, complement** and Venn diagrams (Ch 1).
- **ⁿCᵣ, n!** and “at least” counts (Ch 6).
- **Favourable over possible** for dice, coins and cards (Class 10).
- **Adding fractions** quickly.
:::

## Six puzzles to settle

*The whole chapter in six questions*

<figure class="fig" id="six">

<svg viewBox="0 0 340 172" role="img" aria-label="Six small question cards" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="6" y="6" width="104" height="76" rx="8" stroke-opacity="0.4"/><text x="16" y="23" font-size="12" text-anchor="start" class="uf" stroke="none" font-weight="700">1</text><text x="58" y="48" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">rain or no rain</text><text x="58" y="68" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">so ½ and ½?</text><rect x="118" y="6" width="104" height="76" rx="8" stroke-opacity="0.4"/><text x="128" y="23" font-size="12" text-anchor="start" class="uf" stroke="none" font-weight="700">2</text><text x="170" y="48" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">two dice</text><text x="170" y="68" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">sum 9 or 10?</text><rect x="230" y="6" width="104" height="76" rx="8" stroke-opacity="0.4"/><text x="240" y="23" font-size="12" text-anchor="start" class="uf" stroke="none" font-weight="700">3</text><text x="282" y="48" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">70 % tea</text><text x="282" y="68" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">50 % coffee</text><rect x="6" y="90" width="104" height="76" rx="8" stroke-opacity="0.4"/><text x="16" y="107" font-size="12" text-anchor="start" class="uf" stroke="none" font-weight="700">4</text><text x="58" y="132" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">three letters</text><text x="58" y="152" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">just two right?</text><rect x="118" y="90" width="104" height="76" rx="8" stroke-opacity="0.4"/><text x="128" y="107" font-size="12" text-anchor="start" class="uf" stroke="none" font-weight="700">5</text><text x="170" y="132" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1 2 3 4 5 6</text><text x="170" y="152" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">a silly ticket?</text><rect x="230" y="90" width="104" height="76" rx="8" stroke-opacity="0.4"/><text x="240" y="107" font-size="12" text-anchor="start" class="uf" stroke="none" font-weight="700">6</text><text x="282" y="132" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">four throws</text><text x="282" y="152" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">at least one six?</text></svg>
<figcaption>Guess first. The last section answers all six.</figcaption>
</figure>

1. Tomorrow it rains or it does not. Two cases, so is the chance of rain ½?
2. Two dice: 9 is 3 + 6 or 4 + 5, and 10 is 4 + 6 or 5 + 5. Are the sums 9 and 10 equally likely?
3. In a class 70 % drink tea and 50 % drink coffee. That is 120 %. A mistake?
4. Three letters go blindly into three addressed envelopes. What is the chance that exactly two are right?
5. In a lottery you mark six numbers. Is 1, 2, 3, 4, 5, 6 a silly choice?
6. You throw one die four times. Is “at least one six” more likely than not?

```ng-explain
id: six-guess
prompt: On paper, write 1 to 6 with a guess for each. Leave a line free under every guess.
lines: 3
answer: Keep the page. The last section returns to all six.
```

**In one breath:** Six guesses on paper, six answers at the end.

## First, list what can happen

*Before NCERT 14.1 · class work only in the CBSE line, but every answer starts here*

An experiment whose result you cannot know beforehand is a **[[random]] experiment**. Each possible result is an **[[outcome]]**. The set of all outcomes is the **[[sample space|sample-space]]**, S.

- One die: S = {1, 2, 3, 4, 5, 6}, so n(S) = 6.
- Two coins: S = {HH, HT, TH, TT}, so n(S) = 4.
- Two dice: pairs such as (2, 5), so n(S) = 6 × 6 = 36.

<figure class="fig" id="sums">

<svg viewBox="0 0 300 212" role="img" aria-label="All 36 results of two dice with their sums; the six results with sum 7 are gold" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="90" y="148" width="28" height="28" stroke-opacity="0.4"/><rect x="90" y="120" width="28" height="28" stroke-opacity="0.4"/><rect x="90" y="92" width="28" height="28" stroke-opacity="0.4"/><rect x="90" y="64" width="28" height="28" stroke-opacity="0.4"/><rect x="90" y="36" width="28" height="28" stroke-opacity="0.4"/><rect x="90" y="8" width="28" height="28" stroke-opacity="0.4"/><rect x="118" y="148" width="28" height="28" stroke-opacity="0.4"/><rect x="118" y="120" width="28" height="28" stroke-opacity="0.4"/><rect x="118" y="92" width="28" height="28" stroke-opacity="0.4"/><rect x="118" y="64" width="28" height="28" stroke-opacity="0.4"/><rect x="118" y="36" width="28" height="28" stroke-opacity="0.4"/><rect x="118" y="8" width="28" height="28" stroke-opacity="0.4"/><rect x="146" y="148" width="28" height="28" stroke-opacity="0.4"/><rect x="146" y="120" width="28" height="28" stroke-opacity="0.4"/><rect x="146" y="92" width="28" height="28" stroke-opacity="0.4"/><rect x="146" y="64" width="28" height="28" stroke-opacity="0.4"/><rect x="146" y="36" width="28" height="28" stroke-opacity="0.4"/><rect x="146" y="8" width="28" height="28" stroke-opacity="0.4"/><rect x="174" y="148" width="28" height="28" stroke-opacity="0.4"/><rect x="174" y="120" width="28" height="28" stroke-opacity="0.4"/><rect x="174" y="92" width="28" height="28" stroke-opacity="0.4"/><rect x="174" y="64" width="28" height="28" stroke-opacity="0.4"/><rect x="174" y="36" width="28" height="28" stroke-opacity="0.4"/><rect x="174" y="8" width="28" height="28" stroke-opacity="0.4"/><rect x="202" y="148" width="28" height="28" stroke-opacity="0.4"/><rect x="202" y="120" width="28" height="28" stroke-opacity="0.4"/><rect x="202" y="92" width="28" height="28" stroke-opacity="0.4"/><rect x="202" y="64" width="28" height="28" stroke-opacity="0.4"/><rect x="202" y="36" width="28" height="28" stroke-opacity="0.4"/><rect x="202" y="8" width="28" height="28" stroke-opacity="0.4"/><rect x="230" y="148" width="28" height="28" stroke-opacity="0.4"/><rect x="230" y="120" width="28" height="28" stroke-opacity="0.4"/><rect x="230" y="92" width="28" height="28" stroke-opacity="0.4"/><rect x="230" y="64" width="28" height="28" stroke-opacity="0.4"/><rect x="230" y="36" width="28" height="28" stroke-opacity="0.4"/><rect x="230" y="8" width="28" height="28" stroke-opacity="0.4"/><rect x="90" y="8" width="28" height="28" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="118" y="36" width="28" height="28" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="146" y="64" width="28" height="28" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="174" y="92" width="28" height="28" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="202" y="120" width="28" height="28" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="230" y="148" width="28" height="28" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><text x="104" y="166" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">2</text><text x="104" y="138" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">3</text><text x="104" y="110" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">4</text><text x="104" y="82" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">5</text><text x="104" y="54" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">6</text><text x="104" y="26" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">7</text><text x="132" y="166" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">3</text><text x="132" y="138" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">4</text><text x="132" y="110" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">5</text><text x="132" y="82" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">6</text><text x="132" y="54" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">7</text><text x="132" y="26" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">8</text><text x="160" y="166" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">4</text><text x="160" y="138" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">5</text><text x="160" y="110" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">6</text><text x="160" y="82" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">7</text><text x="160" y="54" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">8</text><text x="160" y="26" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">9</text><text x="188" y="166" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">5</text><text x="188" y="138" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">6</text><text x="188" y="110" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">7</text><text x="188" y="82" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">8</text><text x="188" y="54" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">9</text><text x="188" y="26" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">10</text><text x="216" y="166" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">6</text><text x="216" y="138" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">7</text><text x="216" y="110" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">8</text><text x="216" y="82" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">9</text><text x="216" y="54" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">10</text><text x="216" y="26" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">11</text><text x="244" y="166" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">7</text><text x="244" y="138" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">8</text><text x="244" y="110" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">9</text><text x="244" y="82" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">10</text><text x="244" y="54" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">11</text><text x="244" y="26" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">12</text><text x="104" y="191" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">1</text><text x="81" y="166" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">1</text><text x="132" y="191" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">2</text><text x="81" y="138" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">2</text><text x="160" y="191" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">3</text><text x="81" y="110" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">3</text><text x="188" y="191" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">4</text><text x="81" y="82" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">4</text><text x="216" y="191" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">5</text><text x="81" y="54" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">5</text><text x="244" y="191" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">6</text><text x="81" y="26" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">6</text><text x="174" y="207" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">first die</text><text x="68" y="92" font-size="12" text-anchor="end" fill="currentColor" stroke="none">second</text><text x="68" y="106" font-size="12" text-anchor="end" fill="currentColor" stroke="none">die</text></svg>
<figcaption>Two dice: 36 squares, each showing the sum. Seven is the longest diagonal.</figcaption>
</figure>

Think of one red and one blue die. Then (2, 5) and (5, 2) are two different squares, but (5, 5) is only one.

```ng-fill
id: sums-fill
title: How many squares for each sum?
cols: Sum | Squares
row: 7 | [[6]]
row: 6 or 8, each | [[5]]
row: 5 or 9, each | [[4]]
row: 4 or 10, each | [[3]]
row: 3 or 11, each | [[2]]
row: 2 or 12, each | [[1]]
```

**In one breath:** Write S first, with two dice as 36 ordered pairs.

## An event is a set of outcomes

*NCERT 14.1*

“The sum is 7” is a sentence. In S it is a **set**:

A = {(1, 6), (2, 5), (3, 4), (4, 3), (5, 2), (6, 1)}

:::formula Event
Any subset of the sample space S.
:::

Every [[event]] in words has its set, and every subset of S is an event. Here is a second one: B, “at least one die shows six”. It has 11 squares: the top row and the right column, with the corner counted once.

```ng-figure
id: two-events
title: Two events on one grid
svg:
<svg viewBox="0 0 330 204" role="img" aria-label="Grid of two dice: the diagonal with sum 7 tinted, the results with a six outlined, two cells in both" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="90" y="138" width="26" height="26" stroke-opacity="0.4"/><rect x="90" y="112" width="26" height="26" stroke-opacity="0.4"/><rect x="90" y="86" width="26" height="26" stroke-opacity="0.4"/><rect x="90" y="60" width="26" height="26" stroke-opacity="0.4"/><rect x="90" y="34" width="26" height="26" stroke-opacity="0.4"/><rect x="90" y="8" width="26" height="26" stroke-opacity="0.4"/><rect x="116" y="138" width="26" height="26" stroke-opacity="0.4"/><rect x="116" y="112" width="26" height="26" stroke-opacity="0.4"/><rect x="116" y="86" width="26" height="26" stroke-opacity="0.4"/><rect x="116" y="60" width="26" height="26" stroke-opacity="0.4"/><rect x="116" y="34" width="26" height="26" stroke-opacity="0.4"/><rect x="116" y="8" width="26" height="26" stroke-opacity="0.4"/><rect x="142" y="138" width="26" height="26" stroke-opacity="0.4"/><rect x="142" y="112" width="26" height="26" stroke-opacity="0.4"/><rect x="142" y="86" width="26" height="26" stroke-opacity="0.4"/><rect x="142" y="60" width="26" height="26" stroke-opacity="0.4"/><rect x="142" y="34" width="26" height="26" stroke-opacity="0.4"/><rect x="142" y="8" width="26" height="26" stroke-opacity="0.4"/><rect x="168" y="138" width="26" height="26" stroke-opacity="0.4"/><rect x="168" y="112" width="26" height="26" stroke-opacity="0.4"/><rect x="168" y="86" width="26" height="26" stroke-opacity="0.4"/><rect x="168" y="60" width="26" height="26" stroke-opacity="0.4"/><rect x="168" y="34" width="26" height="26" stroke-opacity="0.4"/><rect x="168" y="8" width="26" height="26" stroke-opacity="0.4"/><rect x="194" y="138" width="26" height="26" stroke-opacity="0.4"/><rect x="194" y="112" width="26" height="26" stroke-opacity="0.4"/><rect x="194" y="86" width="26" height="26" stroke-opacity="0.4"/><rect x="194" y="60" width="26" height="26" stroke-opacity="0.4"/><rect x="194" y="34" width="26" height="26" stroke-opacity="0.4"/><rect x="194" y="8" width="26" height="26" stroke-opacity="0.4"/><rect x="220" y="138" width="26" height="26" stroke-opacity="0.4"/><rect x="220" y="112" width="26" height="26" stroke-opacity="0.4"/><rect x="220" y="86" width="26" height="26" stroke-opacity="0.4"/><rect x="220" y="60" width="26" height="26" stroke-opacity="0.4"/><rect x="220" y="34" width="26" height="26" stroke-opacity="0.4"/><rect x="220" y="8" width="26" height="26" stroke-opacity="0.4"/><text x="103" y="179" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">1</text><text x="81" y="155" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">1</text><text x="129" y="179" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">2</text><text x="81" y="129" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">2</text><text x="155" y="179" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">3</text><text x="81" y="103" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">3</text><text x="181" y="179" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">4</text><text x="81" y="77" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">4</text><text x="207" y="179" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">5</text><text x="81" y="51" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">5</text><text x="233" y="179" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">6</text><text x="81" y="25" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">6</text><text x="168" y="195" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">first die</text><text x="68" y="86" font-size="12" text-anchor="end" fill="currentColor" stroke="none">second</text><text x="68" y="100" font-size="12" text-anchor="end" fill="currentColor" stroke="none">die</text><rect x="90" y="8" width="26" height="26" class="uf" fill-opacity="0.18" stroke="none"/><rect x="116" y="34" width="26" height="26" class="uf" fill-opacity="0.18" stroke="none"/><rect x="142" y="60" width="26" height="26" class="uf" fill-opacity="0.18" stroke="none"/><rect x="168" y="86" width="26" height="26" class="uf" fill-opacity="0.18" stroke="none"/><rect x="194" y="112" width="26" height="26" class="uf" fill-opacity="0.18" stroke="none"/><rect x="220" y="138" width="26" height="26" class="uf" fill-opacity="0.18" stroke="none"/><rect x="90" y="8" width="26" height="26" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="220" y="138" width="26" height="26" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><path d="M90,8 H246 V164 H220 V34 H90 Z" stroke-width="2.8"/><text x="256" y="20" font-size="12" text-anchor="start" fill="currentColor" stroke="none">≥ one six</text><path d="M256,111 H222" stroke-width="1.2" stroke-dasharray="3 3" stroke-opacity="0.6"/><text x="260" y="115" font-size="12" text-anchor="start" class="uf" stroke="none" font-weight="700">sum 7</text></svg>
caption: Tinted: A, sum 7. Thick border: B, at least one six. Gold: in both.
part: 155, 73 | Event A | The sum is 7: six squares on one diagonal.
part: 233, 60 | Event B | At least one six: 11 squares, a row and a column that share the corner.
part: 103, 21 | In both | (1, 6) and (6, 1) have the sum 7 and a six.
part: 129, 138 | In neither | 21 squares have no six and another sum.
```

A and B stay with us through the whole chapter.

```ng-explain
id: check-event
prompt: Two coins are tossed. Write the sets for “exactly one head”, “at most one head” and “no head”.
lines: 3
answer: {HT, TH} · {HT, TH, TT} · {TT}. “At most one” includes none.
```

```ng-video
id: video-events
title: All about Events (overview) | Probability | Grade 11 | Math | Khan Academy
youtube: https://www.youtube.com/watch?v=y0YQKrBWM-c
channel: Khan Academy India - English
note: Then write three events of your own for two dice, first as a sentence, then as a set.
```

**In one breath:** Sentence outside, set inside.

## Did it happen?

*NCERT 14.1.1, 14.1.2*

Throw once. You get **one** outcome. The event E has **occurred** if this outcome lies in E. So with a 2 the events “even”, “[[prime|prime-number]]” and “less than 4” have all occurred, by one throw.

<figure class="fig" id="kinds">

<svg viewBox="0 0 340 152" role="img" aria-label="Four events of one die as strips of six boxes: none, one, two and all six boxes gold" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><text x="110" y="23" font-size="12" text-anchor="end" fill="currentColor" stroke="none">more than 6</text><rect x="120" y="6" width="26" height="26" stroke-opacity="0.4"/><text x="133" y="23" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">1</text><rect x="146" y="6" width="26" height="26" stroke-opacity="0.4"/><text x="159" y="23" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">2</text><rect x="172" y="6" width="26" height="26" stroke-opacity="0.4"/><text x="185" y="23" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">3</text><rect x="198" y="6" width="26" height="26" stroke-opacity="0.4"/><text x="211" y="23" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">4</text><rect x="224" y="6" width="26" height="26" stroke-opacity="0.4"/><text x="237" y="23" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">5</text><rect x="250" y="6" width="26" height="26" stroke-opacity="0.4"/><text x="263" y="23" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">6</text><text x="286" y="23" font-size="12" text-anchor="start" fill="currentColor" stroke="none">nothing</text><text x="110" y="61" font-size="12" text-anchor="end" fill="currentColor" stroke="none">less than 2</text><rect x="120" y="44" width="26" height="26" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><text x="133" y="61" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">1</text><rect x="146" y="44" width="26" height="26" stroke-opacity="0.4"/><text x="159" y="61" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">2</text><rect x="172" y="44" width="26" height="26" stroke-opacity="0.4"/><text x="185" y="61" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">3</text><rect x="198" y="44" width="26" height="26" stroke-opacity="0.4"/><text x="211" y="61" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">4</text><rect x="224" y="44" width="26" height="26" stroke-opacity="0.4"/><text x="237" y="61" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">5</text><rect x="250" y="44" width="26" height="26" stroke-opacity="0.4"/><text x="263" y="61" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">6</text><text x="286" y="61" font-size="12" text-anchor="start" fill="currentColor" stroke="none">one</text><text x="110" y="99" font-size="12" text-anchor="end" fill="currentColor" stroke="none">more than 4</text><rect x="120" y="82" width="26" height="26" stroke-opacity="0.4"/><text x="133" y="99" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">1</text><rect x="146" y="82" width="26" height="26" stroke-opacity="0.4"/><text x="159" y="99" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">2</text><rect x="172" y="82" width="26" height="26" stroke-opacity="0.4"/><text x="185" y="99" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">3</text><rect x="198" y="82" width="26" height="26" stroke-opacity="0.4"/><text x="211" y="99" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">4</text><rect x="224" y="82" width="26" height="26" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><text x="237" y="99" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">5</text><rect x="250" y="82" width="26" height="26" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><text x="263" y="99" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">6</text><text x="286" y="99" font-size="12" text-anchor="start" fill="currentColor" stroke="none">several</text><text x="110" y="137" font-size="12" text-anchor="end" fill="currentColor" stroke="none">less than 7</text><rect x="120" y="120" width="26" height="26" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><text x="133" y="137" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">1</text><rect x="146" y="120" width="26" height="26" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><text x="159" y="137" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">2</text><rect x="172" y="120" width="26" height="26" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><text x="185" y="137" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">3</text><rect x="198" y="120" width="26" height="26" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><text x="211" y="137" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">4</text><rect x="224" y="120" width="26" height="26" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><text x="237" y="137" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">5</text><rect x="250" y="120" width="26" height="26" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><text x="263" y="137" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">6</text><text x="286" y="137" font-size="12" text-anchor="start" fill="currentColor" stroke="none">all</text></svg>
<figcaption>Four events of one die, from empty to full.</figcaption>
</figure>

- **[[Impossible event|impossible-event]]:** φ, no outcome.
- **[[Simple event|simple-event]]:** exactly one outcome.
- **[[Compound event|compound-event]]:** more than one outcome.
- **[[Sure event|certain-event]]:** all of S.

With n outcomes there are n simple events and 2ⁿ events in all (Ch 1). One die has 64.

```ng-explain
id: check-kinds
prompt: Two dice. Name the kind: (a) sum 1 (b) sum 12 (c) sum 11 (d) sum below 13.
lines: 2
answer: (a) impossible (b) simple: only (6, 6) (c) compound: (5, 6) and (6, 5) (d) sure.
```

**In one breath:** An event occurs when the one outcome you got is inside it.

## Not, or, and, but not

*NCERT 14.1.3 · Example 1 · Exercise 14.1, Q 2, 6*

Events are sets, so they combine like sets. Our A (sum 7) and B (at least one six) again:

<figure class="fig" id="four">

<svg viewBox="0 0 300 308" role="img" aria-label="Four copies of the grid of two dice: not A, A or B, A and B, A but not B" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><text x="78" y="18" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">not A</text><rect x="24" y="116" width="18" height="18" stroke-opacity="0.4"/><rect x="24" y="98" width="18" height="18" stroke-opacity="0.4"/><rect x="24" y="80" width="18" height="18" stroke-opacity="0.4"/><rect x="24" y="62" width="18" height="18" stroke-opacity="0.4"/><rect x="24" y="44" width="18" height="18" stroke-opacity="0.4"/><rect x="24" y="26" width="18" height="18" stroke-opacity="0.4"/><rect x="42" y="116" width="18" height="18" stroke-opacity="0.4"/><rect x="42" y="98" width="18" height="18" stroke-opacity="0.4"/><rect x="42" y="80" width="18" height="18" stroke-opacity="0.4"/><rect x="42" y="62" width="18" height="18" stroke-opacity="0.4"/><rect x="42" y="44" width="18" height="18" stroke-opacity="0.4"/><rect x="42" y="26" width="18" height="18" stroke-opacity="0.4"/><rect x="60" y="116" width="18" height="18" stroke-opacity="0.4"/><rect x="60" y="98" width="18" height="18" stroke-opacity="0.4"/><rect x="60" y="80" width="18" height="18" stroke-opacity="0.4"/><rect x="60" y="62" width="18" height="18" stroke-opacity="0.4"/><rect x="60" y="44" width="18" height="18" stroke-opacity="0.4"/><rect x="60" y="26" width="18" height="18" stroke-opacity="0.4"/><rect x="78" y="116" width="18" height="18" stroke-opacity="0.4"/><rect x="78" y="98" width="18" height="18" stroke-opacity="0.4"/><rect x="78" y="80" width="18" height="18" stroke-opacity="0.4"/><rect x="78" y="62" width="18" height="18" stroke-opacity="0.4"/><rect x="78" y="44" width="18" height="18" stroke-opacity="0.4"/><rect x="78" y="26" width="18" height="18" stroke-opacity="0.4"/><rect x="96" y="116" width="18" height="18" stroke-opacity="0.4"/><rect x="96" y="98" width="18" height="18" stroke-opacity="0.4"/><rect x="96" y="80" width="18" height="18" stroke-opacity="0.4"/><rect x="96" y="62" width="18" height="18" stroke-opacity="0.4"/><rect x="96" y="44" width="18" height="18" stroke-opacity="0.4"/><rect x="96" y="26" width="18" height="18" stroke-opacity="0.4"/><rect x="114" y="116" width="18" height="18" stroke-opacity="0.4"/><rect x="114" y="98" width="18" height="18" stroke-opacity="0.4"/><rect x="114" y="80" width="18" height="18" stroke-opacity="0.4"/><rect x="114" y="62" width="18" height="18" stroke-opacity="0.4"/><rect x="114" y="44" width="18" height="18" stroke-opacity="0.4"/><rect x="114" y="26" width="18" height="18" stroke-opacity="0.4"/><rect x="24" y="116" width="18" height="18" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="24" y="98" width="18" height="18" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="24" y="80" width="18" height="18" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="24" y="62" width="18" height="18" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="24" y="44" width="18" height="18" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="42" y="116" width="18" height="18" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="42" y="98" width="18" height="18" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="42" y="80" width="18" height="18" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="42" y="62" width="18" height="18" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="42" y="26" width="18" height="18" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="60" y="116" width="18" height="18" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="60" y="98" width="18" height="18" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="60" y="80" width="18" height="18" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="60" y="44" width="18" height="18" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="60" y="26" width="18" height="18" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="78" y="116" width="18" height="18" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="78" y="98" width="18" height="18" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="78" y="62" width="18" height="18" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="78" y="44" width="18" height="18" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="78" y="26" width="18" height="18" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="96" y="116" width="18" height="18" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="96" y="80" width="18" height="18" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="96" y="62" width="18" height="18" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="96" y="44" width="18" height="18" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="96" y="26" width="18" height="18" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="114" y="98" width="18" height="18" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="114" y="80" width="18" height="18" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="114" y="62" width="18" height="18" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="114" y="44" width="18" height="18" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="114" y="26" width="18" height="18" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><text x="78" y="150" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">30 squares</text><text x="222" y="18" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">A or B</text><rect x="168" y="116" width="18" height="18" stroke-opacity="0.4"/><rect x="168" y="98" width="18" height="18" stroke-opacity="0.4"/><rect x="168" y="80" width="18" height="18" stroke-opacity="0.4"/><rect x="168" y="62" width="18" height="18" stroke-opacity="0.4"/><rect x="168" y="44" width="18" height="18" stroke-opacity="0.4"/><rect x="168" y="26" width="18" height="18" stroke-opacity="0.4"/><rect x="186" y="116" width="18" height="18" stroke-opacity="0.4"/><rect x="186" y="98" width="18" height="18" stroke-opacity="0.4"/><rect x="186" y="80" width="18" height="18" stroke-opacity="0.4"/><rect x="186" y="62" width="18" height="18" stroke-opacity="0.4"/><rect x="186" y="44" width="18" height="18" stroke-opacity="0.4"/><rect x="186" y="26" width="18" height="18" stroke-opacity="0.4"/><rect x="204" y="116" width="18" height="18" stroke-opacity="0.4"/><rect x="204" y="98" width="18" height="18" stroke-opacity="0.4"/><rect x="204" y="80" width="18" height="18" stroke-opacity="0.4"/><rect x="204" y="62" width="18" height="18" stroke-opacity="0.4"/><rect x="204" y="44" width="18" height="18" stroke-opacity="0.4"/><rect x="204" y="26" width="18" height="18" stroke-opacity="0.4"/><rect x="222" y="116" width="18" height="18" stroke-opacity="0.4"/><rect x="222" y="98" width="18" height="18" stroke-opacity="0.4"/><rect x="222" y="80" width="18" height="18" stroke-opacity="0.4"/><rect x="222" y="62" width="18" height="18" stroke-opacity="0.4"/><rect x="222" y="44" width="18" height="18" stroke-opacity="0.4"/><rect x="222" y="26" width="18" height="18" stroke-opacity="0.4"/><rect x="240" y="116" width="18" height="18" stroke-opacity="0.4"/><rect x="240" y="98" width="18" height="18" stroke-opacity="0.4"/><rect x="240" y="80" width="18" height="18" stroke-opacity="0.4"/><rect x="240" y="62" width="18" height="18" stroke-opacity="0.4"/><rect x="240" y="44" width="18" height="18" stroke-opacity="0.4"/><rect x="240" y="26" width="18" height="18" stroke-opacity="0.4"/><rect x="258" y="116" width="18" height="18" stroke-opacity="0.4"/><rect x="258" y="98" width="18" height="18" stroke-opacity="0.4"/><rect x="258" y="80" width="18" height="18" stroke-opacity="0.4"/><rect x="258" y="62" width="18" height="18" stroke-opacity="0.4"/><rect x="258" y="44" width="18" height="18" stroke-opacity="0.4"/><rect x="258" y="26" width="18" height="18" stroke-opacity="0.4"/><rect x="168" y="26" width="18" height="18" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="186" y="44" width="18" height="18" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="186" y="26" width="18" height="18" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="204" y="62" width="18" height="18" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="204" y="26" width="18" height="18" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="222" y="80" width="18" height="18" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="222" y="26" width="18" height="18" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="240" y="98" width="18" height="18" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="240" y="26" width="18" height="18" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="258" y="116" width="18" height="18" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="258" y="98" width="18" height="18" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="258" y="80" width="18" height="18" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="258" y="62" width="18" height="18" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="258" y="44" width="18" height="18" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="258" y="26" width="18" height="18" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><text x="222" y="150" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">15 squares</text><text x="78" y="170" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">A and B</text><rect x="24" y="268" width="18" height="18" stroke-opacity="0.4"/><rect x="24" y="250" width="18" height="18" stroke-opacity="0.4"/><rect x="24" y="232" width="18" height="18" stroke-opacity="0.4"/><rect x="24" y="214" width="18" height="18" stroke-opacity="0.4"/><rect x="24" y="196" width="18" height="18" stroke-opacity="0.4"/><rect x="24" y="178" width="18" height="18" stroke-opacity="0.4"/><rect x="42" y="268" width="18" height="18" stroke-opacity="0.4"/><rect x="42" y="250" width="18" height="18" stroke-opacity="0.4"/><rect x="42" y="232" width="18" height="18" stroke-opacity="0.4"/><rect x="42" y="214" width="18" height="18" stroke-opacity="0.4"/><rect x="42" y="196" width="18" height="18" stroke-opacity="0.4"/><rect x="42" y="178" width="18" height="18" stroke-opacity="0.4"/><rect x="60" y="268" width="18" height="18" stroke-opacity="0.4"/><rect x="60" y="250" width="18" height="18" stroke-opacity="0.4"/><rect x="60" y="232" width="18" height="18" stroke-opacity="0.4"/><rect x="60" y="214" width="18" height="18" stroke-opacity="0.4"/><rect x="60" y="196" width="18" height="18" stroke-opacity="0.4"/><rect x="60" y="178" width="18" height="18" stroke-opacity="0.4"/><rect x="78" y="268" width="18" height="18" stroke-opacity="0.4"/><rect x="78" y="250" width="18" height="18" stroke-opacity="0.4"/><rect x="78" y="232" width="18" height="18" stroke-opacity="0.4"/><rect x="78" y="214" width="18" height="18" stroke-opacity="0.4"/><rect x="78" y="196" width="18" height="18" stroke-opacity="0.4"/><rect x="78" y="178" width="18" height="18" stroke-opacity="0.4"/><rect x="96" y="268" width="18" height="18" stroke-opacity="0.4"/><rect x="96" y="250" width="18" height="18" stroke-opacity="0.4"/><rect x="96" y="232" width="18" height="18" stroke-opacity="0.4"/><rect x="96" y="214" width="18" height="18" stroke-opacity="0.4"/><rect x="96" y="196" width="18" height="18" stroke-opacity="0.4"/><rect x="96" y="178" width="18" height="18" stroke-opacity="0.4"/><rect x="114" y="268" width="18" height="18" stroke-opacity="0.4"/><rect x="114" y="250" width="18" height="18" stroke-opacity="0.4"/><rect x="114" y="232" width="18" height="18" stroke-opacity="0.4"/><rect x="114" y="214" width="18" height="18" stroke-opacity="0.4"/><rect x="114" y="196" width="18" height="18" stroke-opacity="0.4"/><rect x="114" y="178" width="18" height="18" stroke-opacity="0.4"/><rect x="24" y="178" width="18" height="18" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="114" y="268" width="18" height="18" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><text x="78" y="302" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">2 squares</text><text x="222" y="170" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">A but not B</text><rect x="168" y="268" width="18" height="18" stroke-opacity="0.4"/><rect x="168" y="250" width="18" height="18" stroke-opacity="0.4"/><rect x="168" y="232" width="18" height="18" stroke-opacity="0.4"/><rect x="168" y="214" width="18" height="18" stroke-opacity="0.4"/><rect x="168" y="196" width="18" height="18" stroke-opacity="0.4"/><rect x="168" y="178" width="18" height="18" stroke-opacity="0.4"/><rect x="186" y="268" width="18" height="18" stroke-opacity="0.4"/><rect x="186" y="250" width="18" height="18" stroke-opacity="0.4"/><rect x="186" y="232" width="18" height="18" stroke-opacity="0.4"/><rect x="186" y="214" width="18" height="18" stroke-opacity="0.4"/><rect x="186" y="196" width="18" height="18" stroke-opacity="0.4"/><rect x="186" y="178" width="18" height="18" stroke-opacity="0.4"/><rect x="204" y="268" width="18" height="18" stroke-opacity="0.4"/><rect x="204" y="250" width="18" height="18" stroke-opacity="0.4"/><rect x="204" y="232" width="18" height="18" stroke-opacity="0.4"/><rect x="204" y="214" width="18" height="18" stroke-opacity="0.4"/><rect x="204" y="196" width="18" height="18" stroke-opacity="0.4"/><rect x="204" y="178" width="18" height="18" stroke-opacity="0.4"/><rect x="222" y="268" width="18" height="18" stroke-opacity="0.4"/><rect x="222" y="250" width="18" height="18" stroke-opacity="0.4"/><rect x="222" y="232" width="18" height="18" stroke-opacity="0.4"/><rect x="222" y="214" width="18" height="18" stroke-opacity="0.4"/><rect x="222" y="196" width="18" height="18" stroke-opacity="0.4"/><rect x="222" y="178" width="18" height="18" stroke-opacity="0.4"/><rect x="240" y="268" width="18" height="18" stroke-opacity="0.4"/><rect x="240" y="250" width="18" height="18" stroke-opacity="0.4"/><rect x="240" y="232" width="18" height="18" stroke-opacity="0.4"/><rect x="240" y="214" width="18" height="18" stroke-opacity="0.4"/><rect x="240" y="196" width="18" height="18" stroke-opacity="0.4"/><rect x="240" y="178" width="18" height="18" stroke-opacity="0.4"/><rect x="258" y="268" width="18" height="18" stroke-opacity="0.4"/><rect x="258" y="250" width="18" height="18" stroke-opacity="0.4"/><rect x="258" y="232" width="18" height="18" stroke-opacity="0.4"/><rect x="258" y="214" width="18" height="18" stroke-opacity="0.4"/><rect x="258" y="196" width="18" height="18" stroke-opacity="0.4"/><rect x="258" y="178" width="18" height="18" stroke-opacity="0.4"/><rect x="186" y="196" width="18" height="18" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="204" y="214" width="18" height="18" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="222" y="232" width="18" height="18" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="240" y="250" width="18" height="18" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><text x="222" y="302" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">4 squares</text></svg>
<figcaption>The same two events, four questions. Gold is the answer.</figcaption>
</figure>

- **not A** = A′ = S − A, the [[complementary event|complementary-event]]
- **A or B** = A ∪ B, the [[union]]: in A, in B, or in both
- **A and B** = A ∩ B, the [[intersection]]
- **A but not B** = A − B = A ∩ B′

:::tip “Or” includes both
In mathematics “A or B” is also true when both happen. If only one is allowed, the question says “only one” or “exactly one”.
:::

```ng-mnemonic
id: mn-words
title: Which sign for which word?
trick: **OR** gathers, **AND** shares, **NOT** flips.
meaning: **OR** is ∪: take everything from both. **AND** is ∩: only what they share. **NOT** is the dash ′: everything else.
prompt: Which set sign belongs to “or”, and which to “and”?
```

```ng-explain
id: check-words
prompt: One die. A = prime number, B = more than 3. Write A′, A ∪ B, A ∩ B and A − B.
lines: 3
answer: A = {2, 3, 5}, B = {4, 5, 6}. A′ = {1, 4, 6} · A ∪ B = {2, 3, 4, 5, 6} · A ∩ B = {5} · A − B = {2, 3}.
```

```ng-video
id: video-algebra
title: Algebra of events | Probability | Grade 11 | Math | Khan Academy
youtube: https://www.youtube.com/watch?v=glHiLlPuezg
channel: Khan Academy India - English
note: Then draw two small grids of two dice and shade “not B” and “B but not A”.
```

**In one breath:** Or is ∪, and is ∩, not is the rest.

## From the sentence to the sign

*NCERT 14.1.3 · Example 7*

Most marks are lost here, before any calculation. Two events cut S into **four regions**:

```ng-figure
id: regions
title: Four regions of two events
svg:
<svg viewBox="0 0 320 176" role="img" aria-label="Venn diagram of two events A and B inside the sample space S, with four regions" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="8" y="8" width="304" height="160" rx="8" stroke-opacity="0.4"/><circle cx="125" cy="92" r="62"/><circle cx="195" cy="92" r="62"/><text x="66" y="44" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">A</text><text x="254" y="44" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">B</text><text x="300" y="26" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">S</text></svg>
caption: Every outcome lies in exactly one of the four regions.
part: 95, 96 | Only A | A ∩ B′, also written A − B.
part: 160, 96 | Both | A ∩ B.
part: 225, 96 | Only B | A′ ∩ B, also written B − A.
part: 36, 146 | Neither | A′ ∩ B′ = (A ∪ B)′.
```

```ng-fill
id: words-fill
title: Say it in signs
cols: In words | In signs
row: at least one of them | [[A ∪ B]]
row: both of them | [[A ∩ B]]
row: neither | [[(A ∪ B)′ = A′ ∩ B′]]
row: not both | [[(A ∩ B)′ = A′ ∪ B′]]
row: exactly one | [[(A − B) ∪ (B − A)]]
```

“Neither” and “not both” are [[De Morgan's laws|de-morgans-laws]] in daily clothes. *Neither* is one region. *Not both* is three.

```ng-draw
id: draw-regions
title: Draw and name the four regions
svg: ref: notes#regions
time: 3
```

**In one breath:** Find the region first, write the sign second.

## Never together

*NCERT 14.1.4 · Example 2 · Exercise 14.1, Q 1, 3, 5*

Two events are **[[mutually exclusive|mutually-exclusive]]** if they cannot happen in the same throw:

:::formula Mutually exclusive events
$$A\cap B=\varphi$$
:::

With two dice “sum 7” and “two equal numbers” exclude each other: twice a number is never 7. Our A and B do not: (1, 6) is in both.

To show that they are **not** exclusive, one common outcome is enough. To show that they are, give a reason or both lists.

```ng-explain
id: check-exclusive
prompt: Two dice. C = sum at least 11, D = first die shows 4, E = sum 10. Which pairs are mutually exclusive?
lines: 3
answer: C and D: 4 + 6 is only 10, so yes. C and E: two different sums, yes. D and E: (4, 6) is in both, so no.
```

**In one breath:** No common outcome, never together.

## Nothing left out

*NCERT 14.1.5 · Example 3 · Exercise 14.1, Q 4, 5, 7*

Events are **[[exhaustive|exhaustive-events]]** if together they fill S: whatever comes, at least one of them occurs.

:::formula Exhaustive events
$$E_1\cup E_2\cup\dots\cup E_n=S$$
:::

These are two different questions. All four combinations are possible:

<figure class="fig" id="pairs2">

<svg viewBox="0 0 340 216" role="img" aria-label="Four pairs of events of one die, a circle for A and a square for B" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><text x="14" y="15" font-size="12" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">odd · even</text><rect x="14" y="22" width="24" height="24" stroke-opacity="0.4"/><text x="26" y="38" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">1</text><rect x="38" y="22" width="24" height="24" stroke-opacity="0.4"/><text x="50" y="38" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">2</text><rect x="62" y="22" width="24" height="24" stroke-opacity="0.4"/><text x="74" y="38" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">3</text><rect x="86" y="22" width="24" height="24" stroke-opacity="0.4"/><text x="98" y="38" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">4</text><rect x="110" y="22" width="24" height="24" stroke-opacity="0.4"/><text x="122" y="38" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">5</text><rect x="134" y="22" width="24" height="24" stroke-opacity="0.4"/><text x="146" y="38" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">6</text><circle cx="26" cy="34" r="10" class="u" stroke-width="2"/><circle cx="74" cy="34" r="10" class="u" stroke-width="2"/><circle cx="122" cy="34" r="10" class="u" stroke-width="2"/><rect x="40" y="24" width="20" height="20" stroke-width="2"/><rect x="88" y="24" width="20" height="20" stroke-width="2"/><rect x="136" y="24" width="20" height="20" stroke-width="2"/><text x="176" y="32" font-size="12" text-anchor="start" fill="currentColor" stroke="none">never together</text><text x="176" y="47" font-size="12" text-anchor="start" fill="currentColor" stroke="none">nothing left out</text><text x="14" y="69" font-size="12" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">less than 3 · more than 4</text><rect x="14" y="76" width="24" height="24" stroke-opacity="0.4"/><text x="26" y="92" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">1</text><rect x="38" y="76" width="24" height="24" stroke-opacity="0.4"/><text x="50" y="92" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">2</text><rect x="62" y="76" width="24" height="24" stroke-opacity="0.4"/><text x="74" y="92" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">3</text><rect x="86" y="76" width="24" height="24" stroke-opacity="0.4"/><text x="98" y="92" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">4</text><rect x="110" y="76" width="24" height="24" stroke-opacity="0.4"/><text x="122" y="92" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">5</text><rect x="134" y="76" width="24" height="24" stroke-opacity="0.4"/><text x="146" y="92" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">6</text><circle cx="26" cy="88" r="10" class="u" stroke-width="2"/><circle cx="50" cy="88" r="10" class="u" stroke-width="2"/><rect x="112" y="78" width="20" height="20" stroke-width="2"/><rect x="136" y="78" width="20" height="20" stroke-width="2"/><text x="176" y="86" font-size="12" text-anchor="start" fill="currentColor" stroke="none">never together</text><text x="176" y="101" font-size="12" text-anchor="start" fill="currentColor" stroke="none">3 and 4 left out</text><text x="14" y="123" font-size="12" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">less than 5 · more than 2</text><rect x="14" y="130" width="24" height="24" stroke-opacity="0.4"/><text x="26" y="146" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">1</text><rect x="38" y="130" width="24" height="24" stroke-opacity="0.4"/><text x="50" y="146" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">2</text><rect x="62" y="130" width="24" height="24" stroke-opacity="0.4"/><text x="74" y="146" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">3</text><rect x="86" y="130" width="24" height="24" stroke-opacity="0.4"/><text x="98" y="146" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">4</text><rect x="110" y="130" width="24" height="24" stroke-opacity="0.4"/><text x="122" y="146" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">5</text><rect x="134" y="130" width="24" height="24" stroke-opacity="0.4"/><text x="146" y="146" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">6</text><circle cx="26" cy="142" r="10" class="u" stroke-width="2"/><circle cx="50" cy="142" r="10" class="u" stroke-width="2"/><circle cx="74" cy="142" r="10" class="u" stroke-width="2"/><circle cx="98" cy="142" r="10" class="u" stroke-width="2"/><rect x="64" y="132" width="20" height="20" stroke-width="2"/><rect x="88" y="132" width="20" height="20" stroke-width="2"/><rect x="112" y="132" width="20" height="20" stroke-width="2"/><rect x="136" y="132" width="20" height="20" stroke-width="2"/><text x="176" y="140" font-size="12" text-anchor="start" fill="currentColor" stroke="none">share 3 and 4</text><text x="176" y="155" font-size="12" text-anchor="start" fill="currentColor" stroke="none">nothing left out</text><text x="14" y="177" font-size="12" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">even · less than 4</text><rect x="14" y="184" width="24" height="24" stroke-opacity="0.4"/><text x="26" y="200" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">1</text><rect x="38" y="184" width="24" height="24" stroke-opacity="0.4"/><text x="50" y="200" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">2</text><rect x="62" y="184" width="24" height="24" stroke-opacity="0.4"/><text x="74" y="200" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">3</text><rect x="86" y="184" width="24" height="24" stroke-opacity="0.4"/><text x="98" y="200" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">4</text><rect x="110" y="184" width="24" height="24" stroke-opacity="0.4"/><text x="122" y="200" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">5</text><rect x="134" y="184" width="24" height="24" stroke-opacity="0.4"/><text x="146" y="200" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">6</text><circle cx="50" cy="196" r="10" class="u" stroke-width="2"/><circle cx="98" cy="196" r="10" class="u" stroke-width="2"/><circle cx="146" cy="196" r="10" class="u" stroke-width="2"/><rect x="16" y="186" width="20" height="20" stroke-width="2"/><rect x="40" y="186" width="20" height="20" stroke-width="2"/><rect x="64" y="186" width="20" height="20" stroke-width="2"/><text x="176" y="194" font-size="12" text-anchor="start" fill="currentColor" stroke="none">share 2</text><text x="176" y="209" font-size="12" text-anchor="start" fill="currentColor" stroke="none">5 left out</text></svg>
<figcaption>One die. Circle: first event. Square: second event.</figcaption>
</figure>

```ng-compare
id: exclusive-exhaustive
title: Two questions, not one
cols: Exclusive | Exhaustive
row: Asks | do they overlap? | is a gap left?
row: Sign | A ∩ B = φ | A ∪ B = S
row: Picture | sets apart | sets fill S
```

Both together make a clean cut of S: every outcome lies in exactly one piece. A and A′ always do this.

```ng-explain
id: check-cut
prompt: Three coins are tossed. Cut S into three events that are mutually exclusive and exhaustive.
lines: 2
answer: For example: no head (1 outcome), exactly one head (3), at least two heads (4). Together 8, no overlap.
```

```ng-video
id: video-cut
title: Mutually exclusive and exhaustive events | Probability | Grade 11 | Math | Khan Academy
youtube: https://www.youtube.com/watch?v=MNqTpV4tpz4
channel: Khan Academy India - English
note: Then give one pair of events for each of the four cases, using two coins.
```

**In one breath:** Exclusive: no overlap. Exhaustive: no gap.

## Give every outcome a weight

*NCERT 14.2*

In Class 10 you counted. That works only if all outcomes are alike. The new idea is wider: share out **one unit of weight** among the outcomes. The [[probability]] of an event is the weight of its outcomes.

<figure class="fig" id="bars">

<svg viewBox="0 0 340 138" role="img" aria-label="Two bars of length 1: six equal parts for a fair die, unequal parts for a loaded die" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><text x="16" y="17" font-size="12" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">fair die: every part 1/6</text><rect x="16" y="24" width="51.3" height="30" stroke-opacity="0.4"/><text x="41.7" y="43" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">1</text><rect x="67.3" y="24" width="51.3" height="30" stroke-opacity="0.4"/><text x="93" y="43" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">2</text><rect x="118.7" y="24" width="51.3" height="30" stroke-opacity="0.4"/><text x="144.3" y="43" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">3</text><rect x="170" y="24" width="51.3" height="30" stroke-opacity="0.4"/><text x="195.7" y="43" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">4</text><rect x="221.3" y="24" width="51.3" height="30" stroke-opacity="0.4"/><text x="247" y="43" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">5</text><rect x="272.7" y="24" width="51.3" height="30" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><text x="298.3" y="43" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">6</text><text x="16" y="81" font-size="12" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">loaded die: 0.1 each, the six 0.5</text><rect x="16" y="88" width="30.8" height="30" stroke-opacity="0.4"/><text x="31.4" y="107" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">1</text><rect x="46.8" y="88" width="30.8" height="30" stroke-opacity="0.4"/><text x="62.2" y="107" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">2</text><rect x="77.6" y="88" width="30.8" height="30" stroke-opacity="0.4"/><text x="93" y="107" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">3</text><rect x="108.4" y="88" width="30.8" height="30" stroke-opacity="0.4"/><text x="123.8" y="107" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">4</text><rect x="139.2" y="88" width="30.8" height="30" stroke-opacity="0.4"/><text x="154.6" y="107" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">5</text><rect x="170" y="88" width="154" height="30" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><text x="247" y="107" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">6</text><text x="16" y="134" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">0</text><text x="324" y="134" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">1</text></svg>
<figcaption>The same six outcomes, the whole weight 1, two ways to share it.</figcaption>
</figure>

Only three rules, the [[axioms|axiom]], must hold:

:::formula Three axioms of probability
1\. P(E) ≥ 0 for every event E

2\. P(S) = 1

3\. If E ∩ F = φ, then P(E ∪ F) = P(E) + P(F)
:::

No weight is negative, the total is 1, and separate pieces add up. Everything else in this chapter **follows** from these lines.

```ng-explain
id: check-weight
prompt: For the loaded die above find P(even) and P(odd).
lines: 2
answer: P(even) = 0.1 + 0.1 + 0.5 = 0.7 and P(odd) = 0.3. Counting would give ½ and ½, wrongly.
```

```ng-video
id: video-axioms
title: Axiomatic approach to Probability | Probability | Grade 11 | Math | Khan Academy
youtube: https://www.youtube.com/watch?v=F8G24I4kj9o
channel: Khan Academy India - English
note: Then write the three axioms from memory, each with one example from a die.
```

**In one breath:** One unit of weight, shared among the outcomes.

## Valid or not?

*NCERT Example 4 · Exercise 14.2, Q 1*

Somebody gives you numbers for the outcomes. Two tests decide:

1. Is every number between 0 and 1?
2. Is the sum **exactly** 1?

```ng-fill
id: valid-fill
title: Weights for S = {a, b, c, d}
cols: Weights | Valid?
row: 0.4, 0.3, 0.2, 0.1 | [[yes: sum 1]]
row: 0.5, 0.5, 0.5, −0.5 | [[no: one is negative]]
row: 0, 0, 1, 0 | [[yes: c is certain]]
row: 0.3, 0.3, 0.3, 0.3 | [[no: sum 1.2]]
```

The second row is the trap: its sum **is** 1. Valid does not mean true. It only means that the numbers do not contradict each other.

```ng-numerical
id: num-weight
title: The missing weight
question: Four outcomes have the probabilities {{a/20:2}}, {{b/20:2}}, x and 3x. Find x.
var: a | 1 | 5 | 1
var: b | 2 | 6 | 1
answer: (1-(a+b)/20)/4
dp: 4
tol: 1
step: All four add up to 1: {{(a+b)/20:2}} + 4x = 1
step: 4x = {{1-(a+b)/20:2}}, so x = **{{(1-(a+b)/20)/4:4}}**
```

**In one breath:** Each from 0 to 1, together exactly 1.

## When outcomes do not weigh the same

*NCERT 14.2.1*

:::formula Probability of an event
P(E) = the sum of the probabilities of all outcomes in E
:::

In a camp 100 people give blood: 37 have group O, 32 have B, 23 have A and 8 have AB. One donor is called [[at random|random]]. A patient with group A can take red cells from A and from O.

<figure class="fig" id="blood">

<svg viewBox="0 0 340 92" role="img" aria-label="Bar of length 1 with blood groups O 0.37, A 0.23, B 0.32, AB 0.08; O and A are gold" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><text x="16" y="17" font-size="12" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">100 donors</text><rect x="16" y="24" width="114" height="30" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><text x="73" y="43" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">O 0.37</text><rect x="130" y="24" width="70.8" height="30" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><text x="165.4" y="43" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">A 0.23</text><rect x="200.8" y="24" width="98.6" height="30" stroke-opacity="0.4"/><text x="250.1" y="43" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">B 0.32</text><rect x="299.4" y="24" width="24.6" height="30" stroke-opacity="0.4"/><text x="311.7" y="43" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">AB</text><text x="108.4" y="74" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">fits a patient with A: 0.60</text></svg>
<figcaption>Four outcomes, four different weights. Gold: the donors who fit.</figcaption>
</figure>

$$P(\text{fits})=0.37+0.23=0.60$$

“Two groups of four fit, so ½” would be wrong: the four groups are not [[equally likely|equally-likely]]. (This is the ABO part only. The laboratory also checks the Rh factor and mixes a small sample first.)

```ng-explain
id: check-blood
prompt: A patient with group B can take B and O. A patient with O can take only O. Find both probabilities.
lines: 2
answer: B: 0.32 + 0.37 = 0.69. O: 0.37.
```

```ng-video
id: video-unequal
title: Probability without equally likely events | Grade 11 | Math | NCERT | Khan Academy (IN accent)
youtube: https://www.youtube.com/watch?v=9_Mj5gZDiqY
channel: Khan Academy India - English
note: Then invent weights for a spinner with five unequal parts and find the chance of two of them together.
```

**In one breath:** Add weights, do not count names.

## When they all weigh the same

*NCERT 14.2.2 · Exercise 14.2, Q 2 to 6, 10*

If n outcomes are equally likely, each weighs 1/n. Then adding becomes counting:

:::formula Equally likely outcomes
$$P(E)=\frac{n(E)}{n(S)}$$
:::

So with two fair dice P(A) = 6/36 = 1/6 and P(B) = 11/36.

And puzzle 2: sum 9 has (3, 6), (4, 5), (5, 4), (6, 3), so **4/36**. Sum 10 has (4, 6), (5, 5), (6, 4), so **3/36**. The double (5, 5) is one square, not two.

:::tip Say why they are equal
“Fair die”, “well shuffled”, “at random”: these words allow you to count. Without them, or for sums such as 2 to 12, you must not.
:::

```ng-numerical
id: num-letter
title: A bag with fresh numbers
question: A bag holds {{r}} red, {{b}} blue and {{g}} green balls. One is drawn at random. Find the probability that it is not blue.
var: r | 2 | 9 | 1
var: b | 2 | 9 | 1
var: g | 2 | 9 | 1
answer: (r+g)/(r+b+g)
dp: 3
step: Balls in all: {{r+b+g}}. Not blue: {{r}} + {{g}} = {{r+g}}
step: {{r+g}}/{{r+b+g}} = **{{(r+g)/(r+b+g):3}}**
```

**In one breath:** Equal weights turn adding into counting.

## Not A

*NCERT 14.2.4 · Examples 5, 6 · Exercise 14.2, Q 9*

A and A′ do not overlap, and together they are S. So their weights add up to 1:

:::formula Probability of “not A”
$$P(A')=1-P(A)$$
:::

Three more things follow as quickly:

- **P(φ) = 0**, because φ is “not S”.
- **P(A) ≤ 1**, because P(A′) cannot be negative.
- **If A ⊂ B, then P(A) ≤ P(B)**: B has all the outcomes of A and perhaps more.

The last one catches many people. “Rain tomorrow” can never be less likely than “rain and wind tomorrow”.

```ng-explain
id: check-not
prompt: Two dice. Find the probability that the two numbers are different. Which way is shorter?
lines: 2
answer: Equal numbers: 6 of 36 = 1/6. Different: 1 − 1/6 = 5/6. Counting 30 squares takes longer.
```

**In one breath:** What is missing to 1 belongs to “not A”.

## A or B

*NCERT 14.2.3 · Exercise 14.2, Q 13 to 15, 17*

P(A) + P(B) would be 6 + 11 = 17 squares. But the grid shows only 15. Watch where two squares get lost:

```ng-steps
id: union-steps
title: Why we subtract once
svg:
<svg viewBox="0 0 330 204" role="img" aria-label="Counting the union of two events on the grid of two dice" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><g data-step="1"><rect x="90" y="138" width="26" height="26" stroke-opacity="0.4"/><rect x="90" y="112" width="26" height="26" stroke-opacity="0.4"/><rect x="90" y="86" width="26" height="26" stroke-opacity="0.4"/><rect x="90" y="60" width="26" height="26" stroke-opacity="0.4"/><rect x="90" y="34" width="26" height="26" stroke-opacity="0.4"/><rect x="90" y="8" width="26" height="26" stroke-opacity="0.4"/><rect x="116" y="138" width="26" height="26" stroke-opacity="0.4"/><rect x="116" y="112" width="26" height="26" stroke-opacity="0.4"/><rect x="116" y="86" width="26" height="26" stroke-opacity="0.4"/><rect x="116" y="60" width="26" height="26" stroke-opacity="0.4"/><rect x="116" y="34" width="26" height="26" stroke-opacity="0.4"/><rect x="116" y="8" width="26" height="26" stroke-opacity="0.4"/><rect x="142" y="138" width="26" height="26" stroke-opacity="0.4"/><rect x="142" y="112" width="26" height="26" stroke-opacity="0.4"/><rect x="142" y="86" width="26" height="26" stroke-opacity="0.4"/><rect x="142" y="60" width="26" height="26" stroke-opacity="0.4"/><rect x="142" y="34" width="26" height="26" stroke-opacity="0.4"/><rect x="142" y="8" width="26" height="26" stroke-opacity="0.4"/><rect x="168" y="138" width="26" height="26" stroke-opacity="0.4"/><rect x="168" y="112" width="26" height="26" stroke-opacity="0.4"/><rect x="168" y="86" width="26" height="26" stroke-opacity="0.4"/><rect x="168" y="60" width="26" height="26" stroke-opacity="0.4"/><rect x="168" y="34" width="26" height="26" stroke-opacity="0.4"/><rect x="168" y="8" width="26" height="26" stroke-opacity="0.4"/><rect x="194" y="138" width="26" height="26" stroke-opacity="0.4"/><rect x="194" y="112" width="26" height="26" stroke-opacity="0.4"/><rect x="194" y="86" width="26" height="26" stroke-opacity="0.4"/><rect x="194" y="60" width="26" height="26" stroke-opacity="0.4"/><rect x="194" y="34" width="26" height="26" stroke-opacity="0.4"/><rect x="194" y="8" width="26" height="26" stroke-opacity="0.4"/><rect x="220" y="138" width="26" height="26" stroke-opacity="0.4"/><rect x="220" y="112" width="26" height="26" stroke-opacity="0.4"/><rect x="220" y="86" width="26" height="26" stroke-opacity="0.4"/><rect x="220" y="60" width="26" height="26" stroke-opacity="0.4"/><rect x="220" y="34" width="26" height="26" stroke-opacity="0.4"/><rect x="220" y="8" width="26" height="26" stroke-opacity="0.4"/><text x="103" y="179" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">1</text><text x="81" y="155" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">1</text><text x="129" y="179" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">2</text><text x="81" y="129" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">2</text><text x="155" y="179" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">3</text><text x="81" y="103" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">3</text><text x="181" y="179" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">4</text><text x="81" y="77" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">4</text><text x="207" y="179" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">5</text><text x="81" y="51" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">5</text><text x="233" y="179" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">6</text><text x="81" y="25" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">6</text><text x="168" y="195" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">first die</text><text x="68" y="86" font-size="12" text-anchor="end" fill="currentColor" stroke="none">second</text><text x="68" y="100" font-size="12" text-anchor="end" fill="currentColor" stroke="none">die</text><rect x="90" y="8" width="26" height="26" class="uf" fill-opacity="0.18" stroke="none"/><rect x="116" y="34" width="26" height="26" class="uf" fill-opacity="0.18" stroke="none"/><rect x="142" y="60" width="26" height="26" class="uf" fill-opacity="0.18" stroke="none"/><rect x="168" y="86" width="26" height="26" class="uf" fill-opacity="0.18" stroke="none"/><rect x="194" y="112" width="26" height="26" class="uf" fill-opacity="0.18" stroke="none"/><rect x="220" y="138" width="26" height="26" class="uf" fill-opacity="0.18" stroke="none"/></g><g data-step="2"><rect x="90" y="8" width="26" height="26" class="uf" fill-opacity="0.18" stroke="none"/><rect x="116" y="8" width="26" height="26" class="uf" fill-opacity="0.18" stroke="none"/><rect x="142" y="8" width="26" height="26" class="uf" fill-opacity="0.18" stroke="none"/><rect x="168" y="8" width="26" height="26" class="uf" fill-opacity="0.18" stroke="none"/><rect x="194" y="8" width="26" height="26" class="uf" fill-opacity="0.18" stroke="none"/><rect x="220" y="138" width="26" height="26" class="uf" fill-opacity="0.18" stroke="none"/><rect x="220" y="112" width="26" height="26" class="uf" fill-opacity="0.18" stroke="none"/><rect x="220" y="86" width="26" height="26" class="uf" fill-opacity="0.18" stroke="none"/><rect x="220" y="60" width="26" height="26" class="uf" fill-opacity="0.18" stroke="none"/><rect x="220" y="34" width="26" height="26" class="uf" fill-opacity="0.18" stroke="none"/><rect x="220" y="8" width="26" height="26" class="uf" fill-opacity="0.18" stroke="none"/></g><g data-step="3"><rect x="93" y="11" width="20" height="20" stroke="#E0B400" stroke-width="2.6"/><rect x="223" y="141" width="20" height="20" stroke="#E0B400" stroke-width="2.6"/></g><g data-step="4"><rect x="90" y="8" width="26" height="26" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="116" y="34" width="26" height="26" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="116" y="8" width="26" height="26" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="142" y="60" width="26" height="26" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="142" y="8" width="26" height="26" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="168" y="86" width="26" height="26" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="168" y="8" width="26" height="26" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="194" y="112" width="26" height="26" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="194" y="8" width="26" height="26" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="220" y="138" width="26" height="26" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="220" y="112" width="26" height="26" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="220" y="86" width="26" height="26" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="220" y="60" width="26" height="26" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="220" y="34" width="26" height="26" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="220" y="8" width="26" height="26" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><text x="290" y="80" font-size="20" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">15</text><text x="290" y="98" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">squares</text></g></svg>
step: **A, sum 7:** 6 squares.
step: **B, at least one six:** 11 more marks. That makes 17 marks.
step: **Two squares are marked twice:** (1, 6) and (6, 1).
step: **Take the double marks away once:** 6 + 11 − 2 = 15 squares.
```

:::formula Addition rule
$$\begin{aligned}P(A\cup B)=\;&P(A)+P(B)\\&-P(A\cap B)\end{aligned}$$
:::

Here 6/36 + 11/36 − 2/36 = 15/36 = **5/12**. For exclusive events the last term is 0, and the [[addition rule|addition-rule]] becomes axiom 3.

```ng-derive
id: derive-addition
title: Derive the addition rule
prompt: Using only the axioms, prove the formula for P(A ∪ B).
time: 6
check: A ∪ B = A ∪ (B − A), two separate pieces | 1
check: P(A ∪ B) = P(A) + P(B − A) by axiom 3 | 1
check: B = (A ∩ B) ∪ (B − A), so P(B) = P(A ∩ B) + P(B − A) | 1
check: P(B − A) eliminated from the two lines | 1
check: Result written | 1
```

```ng-video
id: video-or
title: Probability of the event 'A or B' | Probability | Grade 11 | Math | Khan Academy
youtube: https://www.youtube.com/watch?v=Xa1RC-MZ9ws
channel: Khan Academy India - English
note: Then find P(first die 2 or sum 8) for two dice, once by the grid and once by the rule.
```

```ng-numerical
id: num-union
title: Any three give the fourth
question: P(A) = {{a/100:2}}, P(B) = {{b/100:2}} and P(A ∪ B) = {{(a+b-c)/100:2}}. Find P(A ∩ B).
var: a | 30 | 50 | 5
var: b | 25 | 45 | 5
var: c | 5 | 20 | 5
answer: c/100
dp: 2
step: P(A ∩ B) = P(A) + P(B) − P(A ∪ B)
step: {{a/100:2}} + {{b/100:2}} − {{(a+b-c)/100:2}} = **{{c/100:2}}**
```

**In one breath:** Add both, take the overlap away once.

## Only one, or neither

*NCERT Example 7 · Exercise 14.2, Q 15, 21 · Misc. Ex., Q 7*

Fill the four regions **from the middle outwards** and every question of this kind answers itself. In a clinic 200 patients are seen: 90 have a fever, 60 a cough, 30 both.

<figure class="fig" id="fever">

<svg viewBox="0 0 320 176" role="img" aria-label="Venn diagram of 200 patients: 60 fever only, 30 both, 30 cough only, 80 neither" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="8" y="8" width="304" height="160" rx="8" stroke-opacity="0.4"/><path d="M160,40.8 A62 62 0 1 0 160,143.2 A62 62 0 0 1 160,40.8 Z" fill="#E0B400" fill-opacity="0.45" stroke="none"/><path d="M160,40.8 A62 62 0 1 1 160,143.2 A62 62 0 0 0 160,40.8 Z" fill="#E0B400" fill-opacity="0.45" stroke="none"/><circle cx="125" cy="92" r="62"/><circle cx="195" cy="92" r="62"/><text x="56" y="34" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">fever</text><text x="262" y="34" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">cough</text><text x="300" y="26" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">S</text><text x="96" y="97" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">60</text><text x="160" y="97" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">30</text><text x="224" y="97" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">30</text><text x="40" y="152" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">80</text></svg>
<figcaption>First 30 in the middle, then 90 − 30, then 60 − 30, then the rest. Gold: exactly one.</figcaption>
</figure>

- only fever: 60/200 = 0.30
- exactly one of the two: (60 + 30)/200 = **0.45**
- neither: 80/200 = **0.40**

:::formula Only, exactly one, neither
only A: P(A) − P(A ∩ B)

exactly one: P(A) + P(B) − 2 P(A ∩ B)

neither: 1 − P(A ∪ B)
:::

:::tip The 90 include the 30
“90 have a fever” counts those with both. Write 90 beside the circle, never inside the left part.
:::

```ng-explain
id: check-four
prompt: P(A) = 0.5, P(B) = 0.4, P(A ∩ B) = 0.2. Draw the four regions and find P(only B), P(neither) and P(not both).
lines: 3
answer: Only A 0.3, both 0.2, only B 0.2, neither 0.3. Not both: 1 − 0.2 = 0.8.
```

**In one breath:** Start with “both”, then walk outwards.

## How much can they overlap?

*NCERT Exercise 14.2, Q 12, 16, 18 to 20*

70 % drink tea, 50 % coffee. Lay both bars on a line of length 100. They **must** overlap by at least 20, and cannot overlap by more than 50.

<figure class="fig" id="overlap">

<svg viewBox="0 0 340 196" role="img" aria-label="Bars of 70 and 50 inside 100: smallest overlap 20, largest overlap 50" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><text x="25" y="20" font-size="12" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">pushed apart as far as 100 allows</text><rect x="25" y="26" width="203" height="16" class="uf" fill-opacity="0.18" stroke="none"/><rect x="170" y="42" width="145" height="16" class="u" stroke-width="2"/><rect x="170" y="26" width="58" height="32" stroke="#E0B400" stroke-width="2.6"/><text x="199" y="76" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">both: 20</text><text x="25" y="106" font-size="12" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">one inside the other</text><rect x="25" y="112" width="203" height="16" class="uf" fill-opacity="0.18" stroke="none"/><rect x="83" y="128" width="145" height="16" class="u" stroke-width="2"/><rect x="83" y="112" width="145" height="32" stroke="#E0B400" stroke-width="2.6"/><text x="155.5" y="162" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">both: 50</text><path d="M25,178 H315" stroke-width="1.3"/><text x="25" y="193" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">0</text><text x="315" y="193" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">100</text></svg>
<figcaption>Tint: tea 70. Outline: coffee 50. Gold: both.</figcaption>
</figure>

So 120 % is no mistake: some were counted twice. The same idea tests given numbers:

- P(A ∩ B) is never larger than P(A) or P(B).
- P(A ∪ B) is never smaller than P(A) or P(B), and never above 1.

```ng-graph
id: overlap-graph
title: The overlap decides the union
x: overlap P(A and B) | 0 | 1
y: probability | 0 | 1
curve: at least one | a+b-min(max(x,max(0,a+b-1)),min(a,b))
curve: neither | 1-a-b+min(max(x,max(0,a+b-1)),min(a,b))
slider: a | P(A) | 0.1 | 0.9 | 0.1 | 0.7
slider: b | P(B) | 0.1 | 0.9 | 0.1 | 0.5
preset: tea and coffee | a=0.7, b=0.5
preset: can be exclusive | a=0.3, b=0.4
note: The sloping part shows the overlaps that are possible. On the flat parts the overlap would be too small or too large, so the lines stop there.
```

```ng-explain
id: check-consistent
prompt: Can this be? (a) P(A) = 0.6, P(B) = 0.3, P(A ∩ B) = 0.4 (b) P(A) = 0.6, P(B) = 0.7, A and B mutually exclusive.
lines: 3
answer: (a) No: the overlap is larger than P(B). (b) No: the union would be 1.3.
```

**In one breath:** Overlap at most the smaller one, union at most 1.

## Three events at once

*NCERT Example 11*

The same bookkeeping with three circles. Add the three, take away the three pairs; now the middle has been added three times and removed three times, so put it back once.

:::formula Addition rule for three events
P(A ∪ B ∪ C) = P(A) + P(B) + P(C)

− P(A ∩ B) − P(B ∩ C) − P(A ∩ C)

\+ P(A ∩ B ∩ C)
:::

<figure class="fig" id="three">

<svg viewBox="0 0 300 210" role="img" aria-label="Three overlapping circles A, B, C with the chances of the seven regions" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="6" y="6" width="288" height="198" rx="8" stroke-opacity="0.4"/><circle cx="116" cy="84" r="58"/><circle cx="184" cy="84" r="58"/><circle cx="150" cy="138" r="58"/><text x="52" y="44" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">A</text><text x="248" y="44" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">B</text><text x="220" y="186" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">C</text><text x="90" y="76" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">0.25</text><text x="210" y="76" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">0.10</text><text x="150" y="172" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">0.10</text><text x="150" y="68" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">0.15</text><text x="114" y="122" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">0.05</text><text x="186" y="122" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">0.10</text><text x="150" y="106" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">0.05</text><text x="34" y="192" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">0.20</text></svg>
<figcaption>Here P(A) = 0.5, P(B) = 0.4, P(C) = 0.3. The eight regions add up to 1.</figcaption>
</figure>

With the pairs 0.20, 0.15, 0.10 and all three 0.05:

1.2 − 0.45 + 0.05 = **0.80**

The proof is on the [Sheets page](#/11/science/maths/ch-14/sheets).

```ng-explain
id: check-three
prompt: From the drawing: find the probability of exactly one of the three events.
lines: 2
answer: 0.25 + 0.10 + 0.10 = 0.45.
```

**In one breath:** Singles in, pairs out, the middle back in.

## A pack of cards

*NCERT Example 5 · Exercise 14.2, Q 4*

52 cards: four suits of 13. Spades and clubs are black, hearts and diamonds red. Jack, queen and king are the 12 face cards.

<figure class="fig" id="pack">

<svg viewBox="0 0 340 136" role="img" aria-label="The 52 cards as 4 rows and 13 columns; the row of hearts and the column of kings are gold" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><text x="74" y="20" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">A</text><text x="94" y="20" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">2</text><text x="114" y="20" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">3</text><text x="134" y="20" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">4</text><text x="154" y="20" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">5</text><text x="174" y="20" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">6</text><text x="194" y="20" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">7</text><text x="214" y="20" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">8</text><text x="234" y="20" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">9</text><text x="254" y="20" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">10</text><text x="274" y="20" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">J</text><text x="294" y="20" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">Q</text><text x="314" y="20" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">K</text><text x="58" y="40" font-size="11.5" text-anchor="end" fill="currentColor" stroke="none">spades</text><rect x="64" y="26" width="20" height="20" stroke-opacity="0.4"/><rect x="84" y="26" width="20" height="20" stroke-opacity="0.4"/><rect x="104" y="26" width="20" height="20" stroke-opacity="0.4"/><rect x="124" y="26" width="20" height="20" stroke-opacity="0.4"/><rect x="144" y="26" width="20" height="20" stroke-opacity="0.4"/><rect x="164" y="26" width="20" height="20" stroke-opacity="0.4"/><rect x="184" y="26" width="20" height="20" stroke-opacity="0.4"/><rect x="204" y="26" width="20" height="20" stroke-opacity="0.4"/><rect x="224" y="26" width="20" height="20" stroke-opacity="0.4"/><rect x="244" y="26" width="20" height="20" stroke-opacity="0.4"/><rect x="264" y="26" width="20" height="20" stroke-opacity="0.4"/><rect x="284" y="26" width="20" height="20" stroke-opacity="0.4"/><rect x="304" y="26" width="20" height="20" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><text x="58" y="60" font-size="11.5" text-anchor="end" fill="currentColor" stroke="none">hearts</text><rect x="64" y="46" width="20" height="20" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="84" y="46" width="20" height="20" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="104" y="46" width="20" height="20" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="124" y="46" width="20" height="20" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="144" y="46" width="20" height="20" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="164" y="46" width="20" height="20" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="184" y="46" width="20" height="20" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="204" y="46" width="20" height="20" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="224" y="46" width="20" height="20" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="244" y="46" width="20" height="20" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="264" y="46" width="20" height="20" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="284" y="46" width="20" height="20" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="304" y="46" width="20" height="20" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><text x="58" y="80" font-size="11.5" text-anchor="end" fill="currentColor" stroke="none">diamonds</text><rect x="64" y="66" width="20" height="20" stroke-opacity="0.4"/><rect x="84" y="66" width="20" height="20" stroke-opacity="0.4"/><rect x="104" y="66" width="20" height="20" stroke-opacity="0.4"/><rect x="124" y="66" width="20" height="20" stroke-opacity="0.4"/><rect x="144" y="66" width="20" height="20" stroke-opacity="0.4"/><rect x="164" y="66" width="20" height="20" stroke-opacity="0.4"/><rect x="184" y="66" width="20" height="20" stroke-opacity="0.4"/><rect x="204" y="66" width="20" height="20" stroke-opacity="0.4"/><rect x="224" y="66" width="20" height="20" stroke-opacity="0.4"/><rect x="244" y="66" width="20" height="20" stroke-opacity="0.4"/><rect x="264" y="66" width="20" height="20" stroke-opacity="0.4"/><rect x="284" y="66" width="20" height="20" stroke-opacity="0.4"/><rect x="304" y="66" width="20" height="20" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><text x="58" y="100" font-size="11.5" text-anchor="end" fill="currentColor" stroke="none">clubs</text><rect x="64" y="86" width="20" height="20" stroke-opacity="0.4"/><rect x="84" y="86" width="20" height="20" stroke-opacity="0.4"/><rect x="104" y="86" width="20" height="20" stroke-opacity="0.4"/><rect x="124" y="86" width="20" height="20" stroke-opacity="0.4"/><rect x="144" y="86" width="20" height="20" stroke-opacity="0.4"/><rect x="164" y="86" width="20" height="20" stroke-opacity="0.4"/><rect x="184" y="86" width="20" height="20" stroke-opacity="0.4"/><rect x="204" y="86" width="20" height="20" stroke-opacity="0.4"/><rect x="224" y="86" width="20" height="20" stroke-opacity="0.4"/><rect x="244" y="86" width="20" height="20" stroke-opacity="0.4"/><rect x="264" y="86" width="20" height="20" stroke-opacity="0.4"/><rect x="284" y="86" width="20" height="20" stroke-opacity="0.4"/><rect x="304" y="86" width="20" height="20" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><text x="194" y="126" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">13 hearts + 4 kings − 1 = 16</text></svg>
<figcaption>“A heart or a king”: a row and a column that share one card.</figcaption>
</figure>

$$\frac{13+4-1}{52}=\frac{16}{52}=\frac4{13}$$

```ng-fill
id: cards-fill
title: One card from 52
cols: Event | Cards | Probability
row: red | [[26]] | [[1/2]]
row: ace or king | [[8]] | [[2/13]]
row: face card | [[12]] | [[3/13]]
row: black or ace | [[28]] | [[7/13]]
row: neither black nor ace | [[24]] | [[6/13]]
```

“Ace or king” has no overlap, “black or ace” has two cards.

**In one breath:** Suit is a row, value is a column, they share one card.

## Coins and money

*NCERT Exercise 14.2, Q 5, 7, 8*

Four tosses give 2⁴ = 16 equally likely rows. The number of heads is **not** equally likely: k heads appear in ⁴Cₖ rows.

<figure class="fig" id="tosses">

<svg viewBox="0 0 340 148" role="img" aria-label="Number of heads in four tosses: 1, 4, 6, 4, 1 of 16 results; 3 and 4 heads gold" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="36" y="95" width="40" height="15" stroke-opacity="0.4"/><text x="56" y="126" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">0</text><text x="56" y="89" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1/16</text><rect x="94" y="95" width="40" height="15" stroke-opacity="0.4"/><rect x="94" y="80" width="40" height="15" stroke-opacity="0.4"/><rect x="94" y="65" width="40" height="15" stroke-opacity="0.4"/><rect x="94" y="50" width="40" height="15" stroke-opacity="0.4"/><text x="114" y="126" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">1</text><text x="114" y="44" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">4/16</text><rect x="152" y="95" width="40" height="15" stroke-opacity="0.4"/><rect x="152" y="80" width="40" height="15" stroke-opacity="0.4"/><rect x="152" y="65" width="40" height="15" stroke-opacity="0.4"/><rect x="152" y="50" width="40" height="15" stroke-opacity="0.4"/><rect x="152" y="35" width="40" height="15" stroke-opacity="0.4"/><rect x="152" y="20" width="40" height="15" stroke-opacity="0.4"/><text x="172" y="126" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">2</text><text x="172" y="14" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">6/16</text><rect x="210" y="95" width="40" height="15" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="210" y="80" width="40" height="15" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="210" y="65" width="40" height="15" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="210" y="50" width="40" height="15" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><text x="230" y="126" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">3</text><text x="230" y="44" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">4/16</text><rect x="268" y="95" width="40" height="15" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><text x="288" y="126" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">4</text><text x="288" y="89" font-size="12" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">1/16</text><text x="170" y="144" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">number of heads</text></svg>
<figcaption>1, 4, 6, 4, 1: the row of Pascal's triangle. Gold: at least three heads, 5/16.</figcaption>
</figure>

A game: you win ₹3 for each head and lose ₹2 for each tail. With h heads you get 3h − 2(4 − h) = 5h − 8 rupees.

```ng-fill
id: money-fill
title: What can you end with?
cols: Heads | Rupees | Probability
row: 0 | [[−8]] | [[1/16]]
row: 1 | [[−3]] | [[4/16]]
row: 2 | [[2]] | [[6/16]]
row: 3 | [[7]] | [[4/16]]
row: 4 | [[12]] | [[1/16]]
```

Check the last column: it adds up to 1. Winning something has the chance 11/16.

**In one breath:** List the rows, or count them with ⁿCᵣ.

## Choose several at once

*NCERT Examples 8, 10 · Misc. Ex., Q 1, 2*

Two of five friends are drawn by lot. A, B, C are girls, D, E boys. Order does not matter, so an outcome is a **pair**, and there are ⁵C₂ = 10.

<figure class="fig" id="team">

<svg viewBox="0 0 340 158" role="img" aria-label="The ten pairs of five friends; the three pairs of girls AB, AC, BC are gold" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="70" y="26" width="42" height="30" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><text x="91" y="45" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">AB</text><rect x="112" y="26" width="42" height="30" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><text x="133" y="45" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">AC</text><rect x="154" y="26" width="42" height="30" stroke-opacity="0.4"/><text x="175" y="45" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">AD</text><rect x="196" y="26" width="42" height="30" stroke-opacity="0.4"/><text x="217" y="45" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">AE</text><rect x="112" y="56" width="42" height="30" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><text x="133" y="75" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">BC</text><rect x="154" y="56" width="42" height="30" stroke-opacity="0.4"/><text x="175" y="75" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">BD</text><rect x="196" y="56" width="42" height="30" stroke-opacity="0.4"/><text x="217" y="75" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">BE</text><rect x="154" y="86" width="42" height="30" stroke-opacity="0.4"/><text x="175" y="105" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">CD</text><rect x="196" y="86" width="42" height="30" stroke-opacity="0.4"/><text x="217" y="105" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">CE</text><rect x="196" y="116" width="42" height="30" stroke-opacity="0.4"/><text x="217" y="135" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">DE</text><text x="14" y="142" font-size="12" text-anchor="start" fill="currentColor" stroke="none">girls A, B, C · boys D, E</text><text x="330" y="142" font-size="12" text-anchor="end" fill="currentColor" stroke="none">gold: 3 of 10</text></svg>
<figcaption>All ten pairs. Gold: two girls.</figcaption>
</figure>

- two girls: ³C₂ = 3, so 3/10
- one of each: 3 × 2 = 6, so 6/10
- two boys: ²C₂ = 1, so 1/10

:::formula Choosing together
$$P=\frac{\text{ways that fit}}{{}^nC_r}$$
“and” between groups: multiply the ways
:::

**With larger numbers.** From 6 red and 4 blue balls three are drawn together. Exactly two red:

$$\frac{{}^6C_2\cdot{}^4C_1}{{}^{10}C_3}=\frac{15\cdot4}{120}=\frac12$$

:::tip Same style above and below
If you count with order above, do it below too. Combination over combination, or arrangement over arrangement.
:::

```ng-explain
id: check-choose
prompt: From the same 6 red and 4 blue balls three are drawn. Find P(all red) and P(all of one colour).
lines: 3
answer: All red: 20/120 = 1/6. All blue: 4/120. The two exclude each other: 24/120 = 1/5.
```

**In one breath:** ⁿCᵣ below, the fitting choices above.

## At least one

*NCERT Misc. Ex., Q 1, 4, 6*

“At least one blue” means one, or two, or three. Its opposite is a single case: **none**.

$$P(\text{at least one})=1-P(\text{none})$$

For the ten balls: 1 − 1/6 = **5/6**.

Now puzzle 6. Four throws of a die give 6⁴ = 1296 equally likely rows. In 5⁴ = 625 of them there is no six.

<figure class="fig" id="foursix">

<svg viewBox="0 0 340 74" role="img" aria-label="Bar of 1296 results of four throws: 625 without a six, 671 with at least one six" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><text x="16" y="17" font-size="12" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">four throws, 6 · 6 · 6 · 6 = 1296 results</text><rect x="16" y="24" width="148.5" height="30" stroke-opacity="0.4"/><text x="90.3" y="43" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">no six: 625</text><rect x="164.5" y="24" width="159.5" height="30" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><text x="244.3" y="43" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">at least one: 671</text></svg>
<figcaption>The smaller part has no six at all.</figcaption>
</figure>

So “at least one six” has 671/1296 ≈ **0.518**: a little more than half.

```ng-graph
id: atleast-graph
title: How fast does “at least one” grow?
x: number of tries | 0 | 30
y: P(at least one) | 0 | 1
curve: at least one | 1-(1-p)^x
curve: a half | 0.5
slider: p | chance in one try | 0.02 | 0.5 | 0.01 | 0.17
preset: a six | p=0.17
preset: a rare 3 % | p=0.03
note: Even a chance of 3 in 100 comes up at least once in 30 tries with a probability of about 0.6. That holds when one try does not influence the next.
```

```ng-mnemonic
id: mn-atleast
title: At least one?
trick: **At least one? Ask for none.**
meaning: Count the cases with **none** and take them from the whole: 1 − P(none). One short case instead of many.
prompt: What is the quickest way to “at least one”?
```

```ng-explain
id: check-atleast
prompt: Three coins are tossed. Find the probability of at least one tail.
lines: 2
answer: No tail is HHH, 1 of 8. So 1 − 1/8 = 7/8.
```

**In one breath:** At least one is everything except none.

## In a random order

*NCERT Examples 9, 12 · Misc. Ex., Q 6*

Five friends stand in a row by chance: 5! = 120 orders, all equally likely.

- **A is first:** 4! = 24 orders, so 1/5. Any of the five can be first.
- **A somewhere before B:** swap A and B and every order changes sides, so **½**. No counting needed.
- **A before B before C:** one of 3! orders of the three, so 1/6.
- **A and B side by side:** tie them together, 2 × 4! = 48, so 2/5.

**Letters and envelopes** (puzzle 4). Three letters can go in 3! = 6 ways:

<figure class="fig" id="letters">

<svg viewBox="0 0 340 158" role="img" aria-label="Six ways to put three letters a, b, c into envelopes A, B, C; right ones are gold" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="14" y="12" width="28" height="28" rx="3" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><text x="28" y="30.5" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">a</text><text x="28" y="54" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">A</text><rect x="44" y="12" width="28" height="28" rx="3" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><text x="58" y="30.5" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">b</text><text x="58" y="54" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">B</text><rect x="74" y="12" width="28" height="28" rx="3" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><text x="88" y="30.5" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">c</text><text x="88" y="54" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">C</text><text x="58" y="71" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">3 right</text><rect x="122" y="12" width="28" height="28" rx="3" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><text x="136" y="30.5" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">a</text><text x="136" y="54" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">A</text><rect x="152" y="12" width="28" height="28" rx="3" stroke-opacity="0.4"/><text x="166" y="30.5" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">c</text><text x="166" y="54" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">B</text><rect x="182" y="12" width="28" height="28" rx="3" stroke-opacity="0.4"/><text x="196" y="30.5" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">b</text><text x="196" y="54" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">C</text><text x="166" y="71" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">1 right</text><rect x="230" y="12" width="28" height="28" rx="3" stroke-opacity="0.4"/><text x="244" y="30.5" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">b</text><text x="244" y="54" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">A</text><rect x="260" y="12" width="28" height="28" rx="3" stroke-opacity="0.4"/><text x="274" y="30.5" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">a</text><text x="274" y="54" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">B</text><rect x="290" y="12" width="28" height="28" rx="3" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><text x="304" y="30.5" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">c</text><text x="304" y="54" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">C</text><text x="274" y="71" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">1 right</text><rect x="14" y="90" width="28" height="28" rx="3" stroke-opacity="0.4"/><text x="28" y="108.5" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">b</text><text x="28" y="132" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">A</text><rect x="44" y="90" width="28" height="28" rx="3" stroke-opacity="0.4"/><text x="58" y="108.5" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">c</text><text x="58" y="132" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">B</text><rect x="74" y="90" width="28" height="28" rx="3" stroke-opacity="0.4"/><text x="88" y="108.5" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">a</text><text x="88" y="132" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">C</text><text x="58" y="149" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">0 right</text><rect x="122" y="90" width="28" height="28" rx="3" stroke-opacity="0.4"/><text x="136" y="108.5" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">c</text><text x="136" y="132" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">A</text><rect x="152" y="90" width="28" height="28" rx="3" stroke-opacity="0.4"/><text x="166" y="108.5" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">a</text><text x="166" y="132" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">B</text><rect x="182" y="90" width="28" height="28" rx="3" stroke-opacity="0.4"/><text x="196" y="108.5" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">b</text><text x="196" y="132" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">C</text><text x="166" y="149" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">0 right</text><rect x="230" y="90" width="28" height="28" rx="3" stroke-opacity="0.4"/><text x="244" y="108.5" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">c</text><text x="244" y="132" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">A</text><rect x="260" y="90" width="28" height="28" rx="3" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><text x="274" y="108.5" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">b</text><text x="274" y="132" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">B</text><rect x="290" y="90" width="28" height="28" rx="3" stroke-opacity="0.4"/><text x="304" y="108.5" font-size="13" text-anchor="middle" fill="currentColor" stroke="none">a</text><text x="304" y="132" font-size="11.5" text-anchor="middle" fill="currentColor" stroke="none">C</text><text x="274" y="149" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">1 right</text></svg>
<figcaption>Gold: the letter is in its own envelope.</figcaption>
</figure>

Exactly two right never happens: the third letter has only its own envelope left. So the probability is **0**. At least one right: 4/6 = **2/3**.

```ng-explain
id: check-order
prompt: Six runners finish in random order. Find the probability that P, Q, R take the first three places (a) in this order (b) in any order.
lines: 3
answer: (a) 1 of 6 · 5 · 4 = 120 possible podiums: 1/120. (b) 3! = 6 of them: 6/120 = 1/20.
```

**In one breath:** Look for a swap or a parcel before you count.

## Random numbers and locks

*NCERT Exercise 14.2, Q 11 · Misc. Ex., Q 9, 10*

From 0, 2, 3, 5, 8 a three-digit number is formed at random without repetition. How likely is it even?

**All:** first place 4 (not 0), then 4, then 3: 48.

**Even:** the last digit is 0, 2 or 8. But 0 behaves differently, so split:

- ends in 0: 4 × 3 = 12
- ends in 2 or 8: 2 × (3 × 3) = 18, since 0 cannot be first

$$P=\frac{12+18}{48}=\frac58$$

**A lottery** draws 6 of 45 numbers: ⁴⁵C₆ = 81,45,060 tickets. 1, 2, 3, 4, 5, 6 is one of them, exactly as likely as any other. It only **looks** special.

```ng-explain
id: check-digits
prompt: The same digits, but now repetition is allowed. Find the probability of an even number.
lines: 2
answer: All: 4 · 5 · 5 = 100. Even: 4 · 5 · 3 = 60. So 3/5.
```

**In one breath:** Count the total with the same rules as the event.

## In the same group

*NCERT Misc. Ex., Q 5*

Ten students are split by lot into a group of 4 and a group of 6. You and your friend are two of them. Are you together?

Do not look at the groups, look at your **pair**. It is equally likely to be any of the ¹⁰C₂ = 45 pairs of places.

<figure class="fig" id="groups">

<svg viewBox="0 0 300 178" role="img" aria-label="The 45 pairs among ten students; the 21 pairs inside the same group are gold" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="60" y="10" width="20" height="17" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="80" y="10" width="20" height="17" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="100" y="10" width="20" height="17" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="120" y="10" width="20" height="17" stroke-opacity="0.4"/><rect x="140" y="10" width="20" height="17" stroke-opacity="0.4"/><rect x="160" y="10" width="20" height="17" stroke-opacity="0.4"/><rect x="180" y="10" width="20" height="17" stroke-opacity="0.4"/><rect x="200" y="10" width="20" height="17" stroke-opacity="0.4"/><rect x="220" y="10" width="20" height="17" stroke-opacity="0.4"/><rect x="80" y="27" width="20" height="17" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="100" y="27" width="20" height="17" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="120" y="27" width="20" height="17" stroke-opacity="0.4"/><rect x="140" y="27" width="20" height="17" stroke-opacity="0.4"/><rect x="160" y="27" width="20" height="17" stroke-opacity="0.4"/><rect x="180" y="27" width="20" height="17" stroke-opacity="0.4"/><rect x="200" y="27" width="20" height="17" stroke-opacity="0.4"/><rect x="220" y="27" width="20" height="17" stroke-opacity="0.4"/><rect x="100" y="44" width="20" height="17" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="120" y="44" width="20" height="17" stroke-opacity="0.4"/><rect x="140" y="44" width="20" height="17" stroke-opacity="0.4"/><rect x="160" y="44" width="20" height="17" stroke-opacity="0.4"/><rect x="180" y="44" width="20" height="17" stroke-opacity="0.4"/><rect x="200" y="44" width="20" height="17" stroke-opacity="0.4"/><rect x="220" y="44" width="20" height="17" stroke-opacity="0.4"/><rect x="120" y="61" width="20" height="17" stroke-opacity="0.4"/><rect x="140" y="61" width="20" height="17" stroke-opacity="0.4"/><rect x="160" y="61" width="20" height="17" stroke-opacity="0.4"/><rect x="180" y="61" width="20" height="17" stroke-opacity="0.4"/><rect x="200" y="61" width="20" height="17" stroke-opacity="0.4"/><rect x="220" y="61" width="20" height="17" stroke-opacity="0.4"/><rect x="140" y="78" width="20" height="17" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="160" y="78" width="20" height="17" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="180" y="78" width="20" height="17" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="200" y="78" width="20" height="17" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="220" y="78" width="20" height="17" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="160" y="95" width="20" height="17" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="180" y="95" width="20" height="17" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="200" y="95" width="20" height="17" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="220" y="95" width="20" height="17" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="180" y="112" width="20" height="17" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="200" y="112" width="20" height="17" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="220" y="112" width="20" height="17" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="200" y="129" width="20" height="17" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="220" y="129" width="20" height="17" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><rect x="220" y="146" width="20" height="17" fill="#E0B400" fill-opacity="0.45" stroke="#E0B400"/><text x="6" y="126" font-size="12" text-anchor="start" fill="currentColor" stroke="none">group of 4: 6 pairs</text><text x="6" y="142" font-size="12" text-anchor="start" fill="currentColor" stroke="none">group of 6: 15 pairs</text><text x="6" y="158" font-size="12" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">together 21 of 45</text></svg>
<figcaption>Every cell is a pair of places. Gold: both in the same group.</figcaption>
</figure>

$$\frac{{}^4C_2+{}^6C_2}{{}^{10}C_2}=\frac{6+15}{45}=\frac7{15}$$

Less than half, and with two groups of 5 it is smaller still: 20/45.

```ng-explain
id: check-group
prompt: Find the probability that you two are in different groups, by counting and then by “not”.
lines: 2
answer: 4 × 6 = 24 mixed pairs, 24/45 = 8/15. Check: 1 − 7/15 = 8/15.
```

**In one breath:** Follow the pair, not the groups.

## What the number promises

*Beyond the exercises: what P = 1/6 means*

P(six) = 1/6 does **not** promise one six in six throws. It speaks about the **share** in many throws. In 60 throws 5 or 15 sixes are normal. In 60,000 throws the share is almost surely very close to 1/6.

The die has no memory. After ten throws without a six the next one still has the chance 1/6.

And rain? Nobody makes two equal halves of the sky. A forecast of 70 % means: of all days with such a forecast, it rains on about 7 in 10. Weights may come from **symmetry** (dice), from **records** (weather, blood groups) or from a model. The three axioms are the same for all.

```ng-explain
id: check-promise
prompt: A medicine causes a headache in 5 of 100 people. Twenty people take it and nobody has a headache. Is the number wrong?
lines: 2
answer: No. 1 person in 20 is only what you expect on average. None among 20 is quite usual.
```

**In one breath:** A promise about many, not about the next one.

## Which way in?

*NCERT, the whole chapter*

```ng-fill
id: way-fill
title: You read … you do …
cols: You read | Your first move
row: two dice | [[36 ordered pairs]]
row: weights are given | [[add them, do not count]]
row: at least one | [[1 − P(none)]]
row: A or B | [[add, minus both]]
row: only, neither, exactly one | [[four regions, middle first]]
row: drawn together | [[ⁿCᵣ above and below]]
row: in a row, in order | [[n! or places]]
row: “can this be?” | [[overlap ≤ smaller, union ≤ 1]]
```

```ng-explain
id: check-way
prompt: Without computing, name the way in: “Of 9 lamps 3 are faulty. Two are taken. Find the probability that at least one is faulty.”
lines: 2
answer: Drawn together, at least one: 1 − ⁶C₂/⁹C₂. (It gives 1 − 15/36 = 7/12.)
```

**In one breath:** Write S, colour the event, then weigh or count.

## Six answers

*Back to the first section*

1. **No.** Two outcomes need not weigh the same.
2. **No.** Sum 9 has 4 squares, sum 10 only 3.
3. **No mistake.** At least 20 % drink both.
4. **0.** When two are right, so is the third.
5. **No.** Every ticket has the same chance.
6. **Yes, just.** The chance is 671/1296, about 0.518.

```ng-explain
id: six-final
prompt: Compare with your guesses. Then write, without looking, the three axioms and the rules for “not A”, “A or B” and “neither”.
lines: 4
answer: Check with the boxes above. A line you missed goes on your formula sheet today.
```

**In one breath:** Which outcomes are in, and how much do they weigh?
