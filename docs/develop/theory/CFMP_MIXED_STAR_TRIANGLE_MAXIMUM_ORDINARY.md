# Mixed triangle/star maximum-owner cap theorem with literal star-dependent min-six carrier

## Scope
This continues the sharp arbitrary-partner triangle local thresholds (CFMP_ARBITRARY_PARTNER_TRIANGLE_SHARP.md and CFMP_ARBITRARY_PARTNER_TRIANGLE_TWO_THIRDS_SHARP.md). The new maximum-owner argument removes the need for any triangle witness on some owners, and the actual new carrier below contains two such high owners. Unlike previous same-partner or arbitrary-partner triangle cap rules, the new star witnesses use ordinary truncation triangle area and compare all high-owner coshes through a single maximum, not a fixed cone, label graph, or repeated partner. Global ordinary realization is still a sufficient class, not unrestricted minimum-six CFMP. The known Feng–Lin–Wu min7 theorem and Feng–Lin min6 counterexample remain prior literature.

## 1. Genuine hyperbolic star angle floor at a locally maximum owner

Take an actual positive generalized tetrahedron and let x>1 be the common cosh length on a star of three original edges at a vertex (same actual owner h). Suppose all three opposite/complementary coshes y_i≤x. If the tetrahedron is flat, precisely one of the three star edges is selected (every opposite pair intersects this star exactly once), hence its star angle sum S=π.

If ordinary, the three actual h-star angles α_i are precisely the angles at the three corners of the genuine truncation triangle at the central vertex. Its three side coshes are, by the actual right-angled face hexagon cosine law,

  cosh L_i=(y_i+x²)/(x²−1) ≤ x/(x−1).

Thus every side length≤R=arcosh[x/(x−1)]. The hyperbolic triangle is geodesically convex and lies in the closed geodesic ball of radius R centered at each of its vertices separately, because the other two vertices lie in that ball and hyperbolic balls are geodesically convex. It also lies in the closed geodesic wedge of angle α_i determined by its two incident sides at that vertex. Its area therefore lies strictly below the area of the sector of radius R and angle α_i, equal to α_i(cosh R−1) by integrating the hyperbolic polar area density sinh r. Strictness: the opposite nondegenerate geodesic side has interior points at radius strictly below R and cuts off a nonempty open part of the sector. This holds even if both opposite endpoints have distance R, by strict convexity of the positive-radius hyperbolic ball. Thus its genuine area A>0 satisfies all three inequalities

  A<α_i(cosh R−1)=α_i/(x−1).

By Gauss–Bonnet A=π−S and summing the three inequalities gives

  3(π−S)<S/(x−1),
  S>3π(x−1)/(3x−2).

The right hand side increases in x>1 and is exactly 2π/3 at x=5/3. Hence every such star witness contributes strictly >2π/3 when x≥5/3, in either ordinary or flat chart. No assumptions on independent assignment of truncation angles, global metric realization, or equality of complementary owners are used. This bound is sufficient, not claimed sharp.

## 2. Maximum closure and arbitrary other cells

Use the same actual finite closed orientable face-paired ideal pseudo-triangulation with unreversed edge stars, negative-Euler closed vertex links, and strict fullturn angle allocation as in the previous guard theorem. Actual positive generalized existence follows from Luo–Yang arXiv:1404.5365v2 Thm6.3; ordinary uniqueness from Thm5.1. Actual generalized positive-cosh raw interface is protected OriginalCosineDeterminantInterface blob5313a9497d36d1cd06d045384b201594656a0f55.

Partition owners into high H and low L. Each high h has at least THREE DISTINCT actual witness tetrahedra, each admitting one of:
- h on all three original edges of a chosen triangle, with ANY complementary owners (the sharp arbitrary-partner triangle theorem);
- h on all three original edges of a chosen star at a vertex, with the three complementary owners ALL HIGH (they may vary freely).

Choose one witness per cell, to avoid double counting any actual h incidence. The theorem does not require every high to have any triangle witnesses at all. Suppose some generalized solution has a high cosh≥x1, where x1 is the exact sharp 2π/3 triangle threshold proved earlier and 17/10<x1<173/100<√3. Choose actual high h maximizing cosh x among all highs. Each of its star witnesses has all complementary lengths bounded by x, by the high-only assumption; §1 applies at x≥x1>5/3. Its triangle witnesses apply even when complementary slots are lows larger than x, by the prior arbitrary-partner theorem. Thus each selected witness contributes strictly >2π/3 at h, contradicting the fullturn target by three distinct cells. All highs are therefore strictly below x1<√3.

Require every low e to have six distinct singleton guards with exactly one occurrence of e and all five other slots highs. No restriction at all on remaining cells. The previous exact raw transverse monotonicity bound with C=173/100 now applies: if z=cosh l_e>3, ordinary guard cosine<(C²−1)/(C²+1)<1/2, and a flat guard has selected e since high-high opposite pairs have product (r−1)(o−1)≤4 and cannot be selected. Thus every guard gives angle>π/3; six contradict fullturn. Every low cosh≤3. All actual owner coshes≤3, and the strict actual product obstruction rules out every flat selected pair in ALL cells. Hence genuine unique ordinary fullturn geometry. In the all-high case no guard condition is needed. This is a substantive mixed-star/triangle criterion, not a local test restricted to pure high stars with one partner.

## 3. Actual star-only-high witness: distinct branched voltage assignment

Use the same explicitly literal 62-tetrahedron three-high simple-cycle base constructed from two singleton groups and one mixed guard group in CFMP_GLOBAL_LENGTH_CAP_GUARD_ORDINARY.md. The standalone replay includes full primitive rows and face permutations and reconstructs this base and input owner quotient. Number face records starting at zero, group records concatenated before the vertex port pairings, as in the previous 124-cell witness.

Form a two-sheet voltage face pairing with target sheet offset +1 modulo2 on exactly records 8,103,30 and zero elsewhere. The actual quotient is reconstructed from literal face and edge identifications; no inferred projection-based equality. In first appearance order of actual owner roots, the projected owner labels and actual degrees are

  orig=[0,1,1,3,2,2,4,5,6,3,4,5,6],
  deg =[156,130,130,6,128,128,12,12,6,6,12,12,6].

Old high0 has merged into one degree156 circuit (its original degree78 doubled), so not merely an unbranched two-fold pullback of the earlier geometric base. Actual 124 tetrahedra, 13 edge owners, all edge-end roots exactly two per owner and unreversed, all cell corners connected, every face paired once by odd permutation. Hence the single vertex link is genuine closed orientable surface with Euler 2·13−2·124=−222. Strict equal-share allocation at every actual corner is checked by exact positive integer cross multiplication. Minimum actual valence6, with12 actual mixed cells having two distinct low labels.

For actual highs in order [0,1,2,4,5], the exact per-owner counts (triangle witness in ANY cell, same-partner triangle witness in ANY cell, high-only star witness) are

  (8,8,8), (0,0,4), (0,0,4), (4,4,4), (4,4,4).

Each actual triangle or star witness has exactly three slots of that h, and the script checks that an actual cell is counted at most once per owner over BOTH witness kinds. The two high1 lifts have ZERO triangle witnesses, and exactly four actual h stars. Thus the earlier arbitrary-partner triangle-only condition fails for them under this partition; the mixed maximum closure succeeds. Every low has six exact singleton guards. This realizes the new sufficient class as an actual min-six carrier with overlapping low labels, not just hypothetical local panels. It is not asserted that every earlier historical criterion fails for this example, only that the triangle-only high-seed requirement fails for two actual owners under the given partition.

Exact standalone replay mixed-star-triangle-replay.js verifies all actual 124-cell topology, signed endpoint incidence, degree counts, actual witness/guard cells and strict allocation. Actual hosted V8 PASS with every output as above. The real star angle area proof is universal and not substituted by finite computations. No native analytic theorem.
