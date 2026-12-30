# Ch 18 · Neural Control and Coordination — sheets

## Famous problem: How fast is a thought?

Around 1840 many scientists believed the speed of a nerve impulse could never be measured. It seemed as quick as light. In 1850 **Hermann von Helmholtz** in Königsberg took a calf muscle of a frog with its nerve. He stimulated the nerve at one point, then at another, and measured the time until the muscle pulled.

Take these rounded values, made up in the spirit of his experiment:

| Point on the nerve | Distance from the muscle | Time until the pull |
|---|---|---|
| near | 10 mm | 10.4 ms |
| far | 60 mm | 12.2 ms |

(a) A classmate divides 60 mm by 12.2 ms. What speed do they get, and what is wrong with it?

(b) Find the speed from both points.

(c) How long does the impulse travel in the case of the near point? What fills the rest of the 10.4 ms?

(d) The big toe of a tall person is 1.8 m from the brain. How long would the message take at the speed of the frog’s nerve?

(e) A human fibre with thick myelin conducts at 60 m/s. How long now?

<details><summary>Our worked solution</summary>

**(a)** $60\div12.2\approx4.9$ m/s. The 12.2 ms also hold the time at the neuromuscular junction and the time the muscle needs to start. This part is no travel.

**(b)** The part that is no travel is the same in both rows. In the difference it cancels:

$$v=\dfrac{60-10}{12.2-10.4}=\dfrac{50\text{ mm}}{1.8\text{ ms}}$$

$$\boxed{v\approx28\text{ m/s}}$$

About 100 km in an hour: an express train, not light.

**(c)** $10\div27.8\approx0.4$ ms. The other **10 ms** are the junction and the muscle.

**(d)** $1.8\div27.8$

$$\boxed{\approx0.065\text{ s}}$$

**(e)** $1.8\div60=0.03$ s.

**Remember:** measure twice and subtract. What is the same in both cases falls out.

</details>

## Famous problem: What if the sea had no salt?

The giant axon of the squid is up to a millimetre thick, so an electrode fits inside. In 1949 **Alan Hodgkin and Bernard Katz** in England tested the idea that the impulse is caused by Na⁺ rushing in. They replaced part of the sodium in the sea water around the axon.

If Na⁺ makes the peak, the peak should fall with the sodium outside in a way that can be worked out beforehand:

$$\Delta V=58\times\log_{10}(\text{fraction of Na}^+\text{ left})$$

Here $\Delta V$ is in millivolts. These are rounded results from their paper:

| Sodium left | Change of the peak | Change of the resting potential |
|---|---|---|
| 0.7 | −9 mV | 0 mV |
| 0.5 | −21 mV | −2 mV |
| 0.2 | −59 mV | −4 mV |

(a) Work out the predicted change for 0.7 and for 0.5. Compare with the measured one.

(b) The peak lies normally about 40 mV above zero. What does a change of −59 mV mean for the axon?

(c) Why does the resting potential hardly change?

(d) Which ion would you change outside to move the resting potential?

(e) Explain in two lines the role of Na⁺ in the action potential, using the table as evidence.

<details><summary>Our worked solution</summary>

**(a)** For 0.7: $58\times\log 0.7=58\times(-0.155)$

$$\boxed{\approx-9\text{ mV}}$$

For 0.5: $58\times(-0.301)$

$$\boxed{\approx-17\text{ mV}}$$

Measured: −9 and −21. The first fits exactly, the second closely.

**(b)** $40-59=-19$ mV. The inside no longer turns positive. There is no full reversal, and a message is hardly possible.

**(c)** At rest the membrane is nearly impermeable to Na⁺. What it cannot pass cannot change it much.

**(d)** **K⁺**, for which the resting membrane is rather permeable.

**(e)** The less Na⁺ outside, the smaller the peak, while the rest stays the same. So the reversal of polarity comes from **Na⁺ that flows in** from outside.

**Remember:** a good idea says beforehand which number should come out.

</details>

## Famous problem: The man who met everybody for the first time

In 1953 a 27-year-old American, Henry Molaison, had an operation against severe epilepsy. The surgeon removed parts of both temporal lobes, with most of the **hippocampus** and the **amygdala** on both sides. The fits became fewer. But something else had gone. For over fifty years he helped scientists, among them **Brenda Milner**, to find out what.

| What was tested | Result |
|---|---|
| repeating a short row of numbers at once | normal |
| memories of childhood | present |
| the name of a person met an hour ago | gone |
| drawing a star seen only in a mirror, day after day | better each day |
| does he remember having done the star before? | no |

(a) Which rows show that attention and speech were in order?

(b) Which kind of memory needs the hippocampus? Name the rows that prove it.

(c) Old memories were still there. What does this say about the place where they are stored?

(d) Row 4 and row 5 seem to contradict each other. How can both be true?

(e) You want to learn the steps at a synapse and also how to swim. What does this case tell you about the two kinds of learning?

<details><summary>Our worked solution</summary>

**(a)** The **first**: he listened, understood and repeated.

**(b)** **Forming new lasting memories of facts and events**. Row 3 fails, while rows 1 and 2 are in order.

**(c)** They are **not kept in the hippocampus**, or not for ever. It is needed to lay them down; in the end the cortex holds them.

**(d)** There is **more than one memory**. A skill of the hand is learnt elsewhere, with the help of cerebellum and other deep parts. He had the skill, but no memory of the lessons.

**(e)** Facts have to pass through the hippocampus: understand, recall, repeat, sleep. Skills come from doing. That is why reading about a diagram does not teach you to draw it.

**Remember:** one word, *memory*, stood for several things. An injury showed where to cut the word.

</details>
