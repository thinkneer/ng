## Derivation sheet: the Midpoint Theorem and its converse

*About 12 lines · 8 minutes · the proof school papers ask most often in this chapter (5 marks).*

**To prove:** if P and Q are the midpoints of sides AB and AC of △ABC, then $PQ\parallel BC$ and $PQ=\tfrac12BC$.

<figure class="fig">
<svg viewBox="0 0 330 200" role="img" aria-label="Triangle ABC with P and Q the midpoints of AB and AC; the line l through C parallel to BA meets PQ extended at R" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M90,25 L30,175 L250,175 Z" class="u" stroke-width="2"/><path d="M60.0,100.0 L170.0,100.0" stroke="#E0B400" stroke-width="2.5"/><path d="M170.0,100.0 L280.0,100.0" stroke-dasharray="5 4"/><path d="M242.8,193.0 L313.0,17.5" stroke-dasharray="2 3"/><circle cx="60.0" cy="100.0" r="2.5" fill="currentColor" stroke="none"/><circle cx="170.0" cy="100.0" r="2.5" fill="currentColor" stroke="none"/><circle cx="280.0" cy="100.0" r="2.5" fill="currentColor" stroke="none"/><g fill="currentColor" stroke="none" font-size="12" text-anchor="middle"><text x="90" y="17">A</text><text x="20" y="179">B</text><text x="254" y="191">C</text><text x="48.0" y="102.0">P</text><text x="168.0" y="91.0">Q</text><text x="292.0" y="102.0">R</text><text x="321.0" y="23.5" font-size="12">l</text></g></svg>
<figcaption>Through C draw l parallel to BA; it meets PQ produced at R.</figcaption>
</figure>

1. **Construction.** Through C draw the line *l* parallel to BA, meeting PQ produced at R.
2. **Three facts about △APQ and △CRQ.** AQ = CQ (Q is the midpoint of AC); ∠AQP = ∠CQR (vertically opposite); ∠APQ = ∠CRQ (alternate angles, AP ∥ CR).
3. **Congruence.** △APQ ≅ △CRQ (AAS).
4. **Matching parts.** PQ = QR and AP = CR. Since AP = BP, we get CR = BP.
5. **A parallelogram.** BP and CR are equal and parallel, so BCRP is a parallelogram (equal and parallel pair).
6. **Conclusion.** PR ∥ BC and PR = BC, so
$$\boxed{PQ\parallel BC,\quad PQ=\tfrac12BC}$$
7. **Converse.** If instead PQ is drawn through P parallel to BC, then BCRP has both pairs of opposite sides parallel, so CR = BP = AP; △APQ ≅ △CRQ (ASA) gives AQ = QC: the line bisects AC.

**Marks examiners look for:** the construction stated in words; the three equal parts with reasons and the rule AAS; CR = BP from AP = BP; the parallelogram named with its test; both conclusions (parallel and half).

## Famous problem: Sallows' three triangles from one

In 2014 Lee Sallows, an amateur mathematician, noticed something that centuries of geometers had missed. **Cut any triangle along its three medians into six pieces. Rearrange the pieces into three congruent triangles.**

**Try it on paper first:** the six pieces have equal areas. Which two pieces share a half of side BC, and what happens if you turn one of them half a turn about P?

<details><summary>Our worked solution</summary>

<figure class="fig">
<svg viewBox="0 0 340 192" role="img" aria-label="Left: triangle ABC cut along its medians, with pieces MPB and MPC shaded. Right: MPB turned half a turn about P fits beside MPC to make triangle M C M prime" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M90,20 L20,160 L190,160 Z" class="u" stroke-width="2"/><path d="M90,20 L105.0,160.0" stroke-width="1.3"/><path d="M20,160 L140.0,90.0" stroke-width="1.3"/><path d="M190,160 L55.0,90.0" stroke-width="1.3"/><path d="M100.0,113.3 L105.0,160.0 L20,160 Z" fill="#E0B400" fill-opacity="0.3" stroke="none"/><path d="M100.0,113.3 L105.0,160.0 L190,160 Z" class="uf" fill-opacity="0.25" stroke="none"/><circle cx="100.0" cy="113.3" r="2.5" fill="currentColor" stroke="none"/><path d="M230.0,73.3 L235.0,120.0 L320,120 Z" class="uf" fill-opacity="0.25" stroke="none"/><path d="M240.0,166.7 L235.0,120.0 L320,120 Z" fill="#E0B400" fill-opacity="0.3" stroke="none"/><path d="M230.0,73.3 L320,120 L240.0,166.7 Z" stroke-width="2"/><path d="M230.0,73.3 L240.0,166.7" stroke-width="1" stroke-dasharray="3 3"/><path d="M235.0,120.0 L320,120" stroke-width="1"/><g fill="currentColor" stroke="none" font-size="12" text-anchor="middle"><text x="90" y="13">A</text><text x="11" y="164">B</text><text x="199" y="164">C</text><text x="105.0" y="176.0">P</text><text x="111.0" y="110.3" font-size="11">M</text><text x="226.0" y="65.3" font-size="11">M</text><text x="330" y="124" font-size="11">C</text><text x="236.0" y="182.7" font-size="11">M′</text><text x="223.0" y="124.0" font-size="11">P</text></g></svg>
<figcaption>Turn piece MPB half a turn about P: B lands on C, and M lands on M′.</figcaption>
</figure>

**The pieces.** The medians meet at the centroid M. Each median splits the triangle into two halves of equal area, and the six small pieces all have equal area (each is $\tfrac16$ of △ABC).

**One new triangle.** Take the two pieces at side BC: △MPB and △MPC, where P is the midpoint of BC. Turn △MPB half a turn about P. Since PB = PC, B lands exactly on C; M lands on M′, with P the midpoint of MM′. The two angles at P were on a straight line, so M, P, M′ are collinear and the two pieces make one **triangle MCM′**.

**Its sides.** $MC=\tfrac23$ of the median from C; $CM'=MB=\tfrac23$ of the median from B; $MM'=2MP=\tfrac23$ of the median from A (since $MP=\tfrac13AP$).

**Three congruent triangles.** Do the same with the pairs at sides CA and AB. Each new triangle has sides equal to $\tfrac23$ of the three medians, so all three are congruent (SSS), each with a third of the area.

**What it teaches:** the centroid's 2 : 1 split and a half-turn about a midpoint, two ideas from this chapter, were enough for a discovery made only in 2014. Geometry is not finished.
</details>

## Famous problem: Why can any quadrilateral tile a floor?

Draw any quadrilateral, as lopsided as you like (even with a dent). **Show that copies of it cover the floor with no gaps and no overlaps, and explain why a regular pentagon cannot.**

**Try it on paper first:** what must the angles at one corner of a tiling add up to, and what do the four angles of your tile add up to?

<details><summary>Our worked solution</summary>

<figure class="fig">
<svg viewBox="0 0 300 190" role="img" aria-label="The plane tiled by copies of one irregular quadrilateral; every second copy is turned half a turn, and four corners meet at every vertex" fill="none" stroke="currentColor" stroke-width="1.5"><g><path d="M22.6,1 L39.5,1 L22,3 Z" stroke-width="1.2"/><path d="M1,8.7 L22,3 L30,43 L1,46.3 Z" stroke-width="1.2"/><path d="M22.6,1 L22.0,3.0 L1,8.7 L1.0,1 Z" stroke-width="1.2" class="uf" fill-opacity="0.22"/><path d="M90.2,1 L148.0,1 L152,21 L82,29 Z" stroke-width="1.2"/><path d="M30,43 L82,29 L90,69 L20,77 Z" stroke-width="1.2"/><path d="M90.2,1 L82.0,29.0 L30.0,43.0 L22.0,3.0 L39.5,1 Z" stroke-width="1.2" class="uf" fill-opacity="0.22"/><path d="M1,82.1 L20,77 L28,117 L1,120.1 Z" stroke-width="1.2"/><path d="M20.0,77.0 L1,82.1 L1,46.3 L30.0,43.0 Z" stroke-width="1.2" class="uf" fill-opacity="0.22"/><path d="M205.8,1 L256.5,1 L204,7 Z" stroke-width="1.2"/><path d="M152,21 L204,7 L212,47 L142,55 Z" stroke-width="1.2"/><path d="M205.8,1 L204.0,7.0 L152.0,21.0 L148.0,1 Z" stroke-width="1.2" class="uf" fill-opacity="0.22"/><path d="M90,69 L142,55 L150,95 L80,103 Z" stroke-width="1.2"/><path d="M142.0,55.0 L90.0,69.0 L82.0,29.0 L152.0,21.0 Z" stroke-width="1.2" class="uf" fill-opacity="0.22"/><path d="M28,117 L80,103 L88,143 L18,151 Z" stroke-width="1.2"/><path d="M80.0,103.0 L28.0,117.0 L20.0,77.0 L90.0,69.0 Z" stroke-width="1.2" class="uf" fill-opacity="0.22"/><path d="M1.0,189 L1,155.6 L18,151 L25.6,189 Z" stroke-width="1.2"/><path d="M18.0,151.0 L1,155.6 L1,120.1 L28.0,117.0 Z" stroke-width="1.2" class="uf" fill-opacity="0.22"/><path d="M273.4,1 L299.0,1 L299,29.0 L264,33 Z" stroke-width="1.2"/><path d="M212,47 L264,33 L272,73 L202,81 Z" stroke-width="1.2"/><path d="M273.4,1 L264.0,33.0 L212.0,47.0 L204.0,7.0 L256.5,1 Z" stroke-width="1.2" class="uf" fill-opacity="0.22"/><path d="M150,95 L202,81 L210,121 L140,129 Z" stroke="#E0B400" stroke-width="2.5"/><path d="M202.0,81.0 L150.0,95.0 L142.0,55.0 L212.0,47.0 Z" class="uf" fill-opacity="0.22" stroke="#E0B400" stroke-width="2.5"/><path d="M88,143 L140,129 L148,169 L78,177 Z" stroke-width="1.2"/><path d="M140.0,129.0 L88.0,143.0 L80.0,103.0 L150.0,95.0 Z" stroke-width="1.2" class="uf" fill-opacity="0.22"/><path d="M33.4,189 L78,177 L80.4,189 Z" stroke-width="1.2"/><path d="M78.0,177.0 L33.4,189 L25.6,189 L18.0,151.0 L88.0,143.0 Z" stroke-width="1.2" class="uf" fill-opacity="0.22"/><path d="M272,73 L299,65.7 L299,102.8 L262,107 Z" stroke-width="1.2"/><path d="M299,65.7 L272.0,73.0 L264.0,33.0 L299,29.0 Z" stroke-width="1.2" class="uf" fill-opacity="0.22"/><path d="M210,121 L262,107 L270,147 L200,155 Z" stroke-width="1.2"/><path d="M262.0,107.0 L210.0,121.0 L202.0,81.0 L272.0,73.0 Z" stroke-width="1.2" class="uf" fill-opacity="0.22"/><path d="M142.1,189 L148,169 L200,155 L206.8,189 Z" stroke-width="1.2"/><path d="M200.0,155.0 L148.0,169.0 L140.0,129.0 L210.0,121.0 Z" stroke-width="1.2" class="uf" fill-opacity="0.22"/><path d="M142.1,189 L80.4,189 L78.0,177.0 L148.0,169.0 Z" stroke-width="1.2" class="uf" fill-opacity="0.22"/><path d="M270,147 L299,139.2 L299,176.5 L260,181 Z" stroke-width="1.2"/><path d="M299,139.2 L270.0,147.0 L262.0,107.0 L299,102.8 Z" stroke-width="1.2" class="uf" fill-opacity="0.22"/><path d="M230.3,189 L260,181 L261.6,189 Z" stroke-width="1.2"/><path d="M260.0,181.0 L230.3,189 L206.8,189 L200.0,155.0 L270.0,147.0 Z" stroke-width="1.2" class="uf" fill-opacity="0.22"/><path d="M299.0,189 L261.6,189 L260.0,181.0 L299,176.5 Z" stroke-width="1.2" class="uf" fill-opacity="0.22"/><circle cx="210" cy="121" r="3" fill="currentColor" stroke="none"/></g><g fill="currentColor" stroke="none" font-size="12" text-anchor="middle"></g></svg>
<figcaption>Half-turns about the midpoints of the sides; the four different corners meet at every vertex.</figcaption>
</figure>

**The half-turn.** Turn a copy of the tile half a turn about the midpoint of one side. That side's two halves swap places, so the copy fits along the whole side with no gap and no overlap.

**Repeat.** Do this at every side of every tile. Two half-turns about the midpoints of neighbouring sides AB and BC together shift the tile along the diagonal AC, and in the same way along BD. So the pattern is a grid: the tile and its turned copy, repeated by these two shifts.

**The corners.** At each vertex the four different angles of the tile meet, one from each of four copies, and they add to 360°: exactly a full turn, so nothing is left over.

**The pentagon.** A regular pentagon has angles of 108°. Three at a corner give 324° (a gap), four give 432° (an overlap). Since 360 ÷ 108 is not a whole number, regular pentagons cannot tile.

**What it teaches:** an angle-sum fact (360°) and a half-turn about a midpoint are enough to tile with any quadrilateral; the same idea with a parallelogram (the Varignon grid) gives a second method.
</details>
