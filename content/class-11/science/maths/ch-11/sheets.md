# Ch 11 · Introduction to Three Dimensional Geometry — sheets

## Derivation sheet: The distance of two points in space

*About 12 lines · 7 minutes.*

**To prove:** for ${P(x_1,y_1,z_1)}$ and ${Q(x_2,y_2,z_2)}$ the square of the distance is the sum of the squares of the three steps.

<figure class="fig">
<svg viewBox="0 0 336 232" role="img" aria-label="A box with P and Q at opposite corners; first the floor diagonal, then the space diagonal" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><g data-step="1"><path d="M96,182 L60.9,211.5 L222.9,211.5 L258,182 Z" class="uf" fill-opacity="0.14" stroke="none"/><path d="M96,57.8 L96,182" stroke-width="1.3" stroke-dasharray="4 4" stroke-opacity="0.55"/><path d="M258,182 L96,182" stroke-width="1.3" stroke-dasharray="4 4" stroke-opacity="0.55"/><path d="M258,57.8 L96,57.8" stroke-width="1.3" stroke-dasharray="4 4" stroke-opacity="0.55"/><path d="M258,57.8 L258,182" stroke-width="1.3" stroke-dasharray="4 4" stroke-opacity="0.55"/><path d="M60.9,211.5 L96,182" stroke-width="1.3" stroke-dasharray="4 4" stroke-opacity="0.55"/><path d="M60.9,87.3 L96,57.8" stroke-width="1.3" stroke-dasharray="4 4" stroke-opacity="0.55"/><path d="M60.9,87.3 L60.9,211.5" stroke-width="1.3" stroke-dasharray="4 4" stroke-opacity="0.55"/><path d="M222.9,211.5 L258,182" stroke-width="1.3" stroke-dasharray="4 4" stroke-opacity="0.55"/><path d="M222.9,211.5 L60.9,211.5" stroke-width="1.3" stroke-dasharray="4 4" stroke-opacity="0.55"/><path d="M222.9,87.3 L258,57.8" stroke-width="1.3" stroke-dasharray="4 4" stroke-opacity="0.55"/><path d="M222.9,87.3 L60.9,87.3" stroke-width="1.3" stroke-dasharray="4 4" stroke-opacity="0.55"/><path d="M222.9,87.3 L222.9,211.5" stroke-width="1.3" stroke-dasharray="4 4" stroke-opacity="0.55"/><circle cx="96" cy="182" r="4" fill="currentColor" stroke="none"/><circle cx="222.9" cy="87.3" r="4" fill="currentColor" stroke="none"/><text x="88" y="179" font-size="14" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">P</text><text x="230.9" y="91.3" font-size="14" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">Q</text></g><g data-step="2"><path d="M96,182 L60.9,211.5" stroke-width="3"/><path d="M60.9,211.5 L222.9,211.5" stroke-width="3"/><text x="54.5" y="201.7" font-size="14" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">a</text><text x="141.9" y="229.5" font-size="14" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">b</text><path d="M65.9,207.3 L74.9,207.3 L69.9,211.5" stroke-width="1.3"/></g><g data-step="3"><path d="M96,182 L222.9,211.5" stroke-width="3.2" class="u"/><text x="177.4" y="191.7" font-size="14" text-anchor="start" class="uf" stroke="none" font-weight="700">d</text><text x="230.9" y="223.5" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">M</text></g><g data-step="4"><path d="M222.9,211.5 L222.9,87.3" stroke-width="3.6" stroke="#E0B400"/><text x="230.9" y="153.4" font-size="14" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">c</text><path d="M213.3,208.9 L213.3,198.9 L222.9,201.5" stroke-width="1.3"/></g><g data-step="5"><path d="M96,182 L222.9,87.3" stroke-width="4" class="u"/><text x="151.4" y="124.6" font-size="14" text-anchor="end" class="uf" stroke="none" font-weight="700">PQ</text></g></svg>
<figcaption>P and Q are opposite corners of a box with the edges a, b, c.</figcaption>
</figure>

1. Through P and Q draw planes parallel to the coordinate planes. They enclose a box with PQ as its space diagonal.
2. The edges are parallel to the axes, so they are the steps:
$$\begin{aligned}a&=|x_2-x_1|\\b&=|y_2-y_1|\\c&=|z_2-z_1|\end{aligned}$$
3. In the base, the edges a and b meet at a right angle. For the floor diagonal ${PM=d}{:}$
$$d^2=a^2+b^2$$
4. The edge MQ is perpendicular to the base, so it is perpendicular to **every** line of the base through M, also to PM.
5. So triangle PMQ has a right angle at M:
$$PQ^2=d^2+c^2$$
6. Put step 3 into step 5. Squares do not need the bars:
$$\boxed{\begin{aligned}PQ^2={}&(x_2-x_1)^2\\&+(y_2-y_1)^2\\&+(z_2-z_1)^2\end{aligned}}$$

**If two coordinates are equal,** the box is flat. One edge is 0, and the formula still holds: it becomes the formula of the plane.

**Marks examiners look for:** the labelled box · the three edges · both right angles with reasons · the final root.

## Derivation sheet: Why a fixed sum of squares is a sphere

*About 10 lines · 7 minutes.*

**To prove:** if M is the middle of AB, then ${PA^2+PB^2=2PM^2+\frac12AB^2}$ for every point P in space.

<figure class="fig">
<svg viewBox="0 0 330 168" role="img" aria-label="Triangle ABP with the median PM to the middle of AB" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M24,136 L300,136" stroke-width="2.2"/><path d="M24,136 L206,24" stroke-width="2.6" class="u"/><path d="M300,136 L206,24" stroke-width="2.6" class="u"/><path d="M206,24 L162,136" stroke-width="3.4" stroke="#E0B400"/><circle cx="24" cy="136" r="4" fill="currentColor" stroke="none"/><circle cx="300" cy="136" r="4" fill="currentColor" stroke="none"/><circle cx="206" cy="24" r="4" fill="currentColor" stroke="none"/><circle cx="162" cy="136" r="4" fill="currentColor" stroke="none"/><text x="20" y="155" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">A</text><text x="304" y="155" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">B</text><text x="216" y="22" font-size="13" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">P</text><text x="162" y="155" font-size="13" text-anchor="middle" fill="currentColor" stroke="none" font-weight="700">M</text><text x="177" y="92" font-size="14" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">m</text></svg>
<figcaption>P may lie anywhere in space; A, B and P always lie in one plane.</figcaption>
</figure>

1. Choose the axes so that the proof becomes short: M at the origin, AB along the x-axis, ${AB=2c}.$ Then ${A(-c,0,0)}$ and ${B(c,0,0)}.$
2. For ${P(x,y,z)}{:}$
$$\begin{aligned}PA^2&=(x+c)^2+y^2+z^2\\PB^2&=(x-c)^2+y^2+z^2\end{aligned}$$
3. Add. The terms with ${2cx}$ cancel:
$$PA^2+PB^2=2(x^2+y^2+z^2)+2c^2$$
4. But ${x^2+y^2+z^2=PM^2}$ and ${2c^2=\frac12(2c)^2}{:}$
$$\boxed{PA^2+PB^2=2PM^2+\tfrac12AB^2}$$
5. Now let the sum have the fixed value S. Then
$$PM^2=\tfrac12\left(S-\tfrac12AB^2\right)$$
is fixed too: a **sphere** round M.

**Three cases:** S larger than ½AB²: a sphere. Equal: only the point M. Smaller: no point at all.

**Use it for medians:** in a triangle with the sides 7, 7 and ${\sqrt{98}}$ the median to the longest side has ${2m^2=49+49-49}{,}$ so ${m=\frac7{\sqrt2}\approx4.95}.$

**Marks examiners look for:** a clever choice of axes, said in words · both squares · the cancelling term · the meaning of the result.

## Famous problem: The spider and the fly

Henry Dudeney asked this in 1903. A room is 30 feet long, 12 wide and 12 high. A spider sits in the middle of an end wall, **1 foot below the ceiling**. A fly sits in the middle of the opposite wall, **1 foot above the floor**. The spider can only crawl. How long is its shortest way?

Straight down, along the floor and up is ${11+30+1=42}$ feet. Can you do better?

**Try on paper:** draw the walls laid flat, in more than one way, and use a ruler.

<details><summary>Our worked solution</summary>

Lay the room flat so that the way runs over **five** of the six faces: end wall, ceiling, side wall, floor, other end wall.

<figure class="fig">
<svg viewBox="0 0 330 262" role="img" aria-label="Room 30 by 12 by 12 with two end walls, ceiling and side wall laid flat; the straight line is 32 across and 24 down" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M47.6,10 L245.6,10 L245.6,89.2 L47.6,89.2 Z" class="uf" fill-opacity="0.1" stroke="none"/><path d="M47.6,10 L245.6,10 L245.6,89.2 L47.6,89.2 Z" stroke-width="1.3"/><path d="M47.6,89.2 L245.6,89.2 L245.6,168.4 L47.6,168.4 Z" class="uf" fill-opacity="0.18" stroke="none"/><path d="M47.6,89.2 L245.6,89.2 L245.6,168.4 L47.6,168.4 Z" stroke-width="1.3"/><path d="M47.6,168.4 L245.6,168.4 L245.6,247.6 L47.6,247.6 Z" class="uf" fill-opacity="0.1" stroke="none"/><path d="M47.6,168.4 L245.6,168.4 L245.6,247.6 L47.6,247.6 Z" stroke-width="1.3"/><path d="M8,10 L47.6,10 L47.6,89.2 L8,89.2 Z" class="uf" fill-opacity="0.04" stroke="none"/><path d="M8,10 L47.6,10 L47.6,89.2 L8,89.2 Z" stroke-width="1.3"/><path d="M245.6,168.4 L285.2,168.4 L285.2,247.6 L245.6,247.6 Z" class="uf" fill-opacity="0.04" stroke="none"/><path d="M245.6,168.4 L285.2,168.4 L285.2,247.6 L245.6,247.6 Z" stroke-width="1.3"/><path d="M41,49.6 L252.2,208" stroke-width="3.2" stroke="#E0B400"/><circle cx="41" cy="49.6" r="4" fill="currentColor" stroke="none"/><circle cx="252.2" cy="208" r="4" fill="currentColor" stroke="none"/><text x="37" y="40.6" font-size="14" text-anchor="end" fill="currentColor" stroke="none" font-weight="700">S</text><text x="258.2" y="226" font-size="14" text-anchor="start" fill="currentColor" stroke="none" font-weight="700">F</text><text x="166.4" y="36.4" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">ceiling</text><text x="93.8" y="151.9" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">side wall</text><text x="100.4" y="214.6" font-size="12.5" text-anchor="middle" fill="currentColor" stroke="none">floor</text><text x="27.8" y="104.2" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">end</text><text x="265.4" y="162.4" font-size="12" text-anchor="middle" fill="currentColor" stroke="none">end</text></svg>
<figcaption>S is the spider, F the fly. Only the needed half of each end wall is drawn.</figcaption>
</figure>

Along the room: 1 foot to the ceiling, 30 feet, 1 foot up the other wall: 32 in all.

Across the room: 6 feet of ceiling, 12 feet of side wall, 6 feet of floor: 24 in all.

On the flat paper the shortest way is straight:

$$\sqrt{32^2+24^2}=\sqrt{1600}$$

$$\boxed{40\text{ feet}}$$

**Compare:** the fly, straight through the air, needs ${\sqrt{30^2+0^2+10^2}\approx31.6}$ feet.

**What it shows.** Every way of unfolding gives another straight line, and each has to be tried. Another one, over ceiling and side wall only, gives ${\sqrt{37^2+17^2}\approx40.7}$ feet.

</details>

## Famous problem: The ball that leaves its box

Four circles of radius 1 sit in a square of side 4. In the gap in the middle there is room for a small circle.

<figure class="fig">
<svg viewBox="0 0 300 176" role="img" aria-label="Four unit circles in a square of side 4 with a small circle in the middle" font-family="sans-serif" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M78,16 L222,16 L222,160 L78,160 Z" stroke-width="2"/><circle cx="114" cy="52" r="36" class="uf" fill-opacity="0.14" stroke="none"/><circle cx="114" cy="52" r="36" class="u" stroke-width="2"/><circle cx="114" cy="124" r="36" class="uf" fill-opacity="0.14" stroke="none"/><circle cx="114" cy="124" r="36" class="u" stroke-width="2"/><circle cx="186" cy="52" r="36" class="uf" fill-opacity="0.14" stroke="none"/><circle cx="186" cy="52" r="36" class="u" stroke-width="2"/><circle cx="186" cy="124" r="36" class="uf" fill-opacity="0.14" stroke="none"/><circle cx="186" cy="124" r="36" class="u" stroke-width="2"/><circle cx="150" cy="88" r="14.9" fill="#E0B400" stroke="currentColor" stroke-width="1.2"/></svg>
<figcaption>In the plane the golden circle has a radius of about 0.41.</figcaption>
</figure>

Now do it in space: eight balls of radius 1 in a box of side 4, and one small ball in the middle. And then go on: nothing stops you from writing four, five or ten coordinates for a point, and the distance formula simply gets more terms. What happens to the ball in the middle?

**Try on paper:** find the radius in the plane and in space. Then guess the radius with ten coordinates.

<details><summary>Our worked solution</summary>

Put the origin in the middle. In the plane the circles have their centres at ${(\pm1,\pm1)}{,}$ at the distance ${\sqrt2}.$ The circle itself takes 1 of it:

$$r_2=\sqrt2-1\approx0.41$$

In space the centres are ${(\pm1,\pm1,\pm1)}{:}$

$$r_3=\sqrt3-1\approx0.73$$

With n coordinates the distance is ${\sqrt{1+1+\dots+1}=\sqrt n}{:}$

$$\boxed{r_n=\sqrt n-1}$$

The walls of the box are always 2 away from the middle. For ${n=9}$ the radius is ${3-1=2}{:}$ the ball touches the walls. For ${n=10}$ it is about 2.16: the ball in the “gap” **sticks out of the box**.

**What it shows.** Nobody can picture ten dimensions. But the formula keeps working, and it corrects our feeling. In high dimensions corners are very far away. Computers that compare pictures or texts work with hundreds of coordinates, and meet this every day.

</details>

## Famous problem: The triangle that squared paper refuses

On squared paper, mark three grid points that form an **equilateral** triangle. You may use as much paper as you like.

**Try on paper:** give it five minutes. Then try the same with the grid points of space.

<details><summary>Our worked solution</summary>

**In the plane it is impossible.** Suppose it worked with the side s. Then ${s^2}$ is a sum of two squares of whole numbers, so it is whole. The area would be

$$\frac{\sqrt3}4\,s^2$$

which is irrational. But the area from the coordinates is always a whole number or half of one:

$$\tfrac12\,|x_1(y_2-y_3)+\dots|$$

Both cannot be true. So no such triangle exists, on any sheet.

**In space it is easy:** ${(1,0,0)}{,}$ ${(0,1,0)}{,}$ ${(0,0,1)}.$ All three sides are ${\sqrt2}.$

$$\boxed{\text{plane: never; space: at once}}$$

**What it shows.** The third coordinate is more than a bit of extra room. It makes things possible that are impossible on the flat.

</details>
