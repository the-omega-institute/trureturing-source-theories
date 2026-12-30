# Coupled high–low maximum theorem: unrestricted complementary owners, and literal min-six star dependence

## Scope

This extends the three actual certificate families CFMP_ARBITRARY_PARTNER_TRIANGLE_SHARP.md, CFMP_ARBITRARY_PARTNER_TRIANGLE_TWO_THIRDS_SHARP.md, and CFMP_MIXED_STAR_TRIANGLE_MAXIMUM_ORDINARY.md. In the latter, maximum-high star witnesses needed their complementary owners high. Here we REMOVE THAT CONDITION entirely: each high has triangle OR star witnesses with arbitrary complementary owner labels, even lows, and six (or five) singleton guards suffice for lows. The proof uses coupled high/low maxima and exact guard cosine monotonicity, not separate high caps assumed in advance. The new actual min6 carrier below has two highs with no triangle witness and exactly three star witnesses, of which only two have all-high complements. This explicitly escapes the two previous high-seed occurrence criteria under the given partition. No unrestricted CFMP claim or assertion every historical sufficient criterion fails. Known Feng–Lin–Wu min7 and Feng–Lin min6 counterexamples remain credited.

## 1. Exact star-angle bound from a side cap

For a genuine hyperbolic triangle of side lengths a,b,c≤R and area A, its area is at most the area of the equilateral triangle of side R. For completeness, hyperbolic Heron's/L'Huilier identity is
  tan²(A/4)=tanh(s/2) tanh((s−a)/2) tanh((s−b)/2) tanh((s−c)/2),
where s is the semiperimeter (Á. G. Horváth, Addendum to “Hyperbolic plane-geometry revisited”, §1.1 (5), https://math.bme.hu/~ghorvath/hyperbolicproofs.pdf). The function log(tanh t) on t>0 is strictly increasing and concave: derivative 2/sinh(2t)>0 and second derivative −4 cosh(2t)/sinh²(2t)<0. Jensen on the three positive slack halves, whose sum is s/2, bounds the product by tanh(s/6)^3. Since s≤3R/2, each remaining factor is increasing, and the full expression is bounded by tanh(3R/4) tanh(R/4)^3, exactly the equilateral side R expression. Area A∈(0,π), so tan²(A/4) is strictly increasing in A, proving the claim.

In an actual ordinary tetrahedron, if owner h has a star of three equal coshes x, and other three star-complement coshes≤Y, the central truncation triangle has side coshes≤(x²+Y)/(x²−1) by the actual right-angled hexagon law. Hence when this last ratio≤D, its angle sum S=π−A is at least the equilateral angle sum
  3 arccos(D/(D+1)).
The equilateral cosine follows by actual hyperbolic side cosine law with each side R=arcosh D. If the tetrahedron is generalized flat, the star intersects its selected opposite pair in exactly one π edge, so S=π; this is safely above both target floors used below. In particular D=3 gives S>2π/3 because cos(2π/9)>3/4 (elementary exact cos t≥1−t²/2 and t=2π/9<44/63, where 2·44²<63²). D=6 gives S>π/2 because (6/7)²=36/49<3/4. No angle is inferred from a fictitious ordinary truncation triangle in the flat case.

## 2. Three-plus-six theorem: unrestricted high triangle/star complements

Actual input is the finite orientable closed face-paired ideal pseudo-triangulation with unreversed edge stars, negative-Euler closed links and strict fullturn angle allocation, just as in the preceding theorem. Actual positive generalized existence/ordinary uniqueness: Luo–Yang arXiv:1404.5365v2 Thm6.3, Thm5.1. Actual raw interface: OriginalCosineDeterminantInterface protected blob5313a9497d36d1cd06d045384b201594656a0f55.

Partition actual owners into high/low. For EACH high require THREE DISTINCT actual tetrahedra, each with h on all three edges of some literal triangle OR on all three edges of some literal star. Choose one such witness per cell for that owner to avoid overlap. There is now NO restriction on any complementary slot, which may contain high, low, or h itself. For EACH low require six distinct singleton guard cells, each with exactly one low slot e and all five other slots high. No restrictions on ANY remaining cells, labels, overlaps, or owner valences beyond actual guards and target hypotheses. Then a unique genuine ordinary fullturn geometry exists.

To prove, take any positive generalized fullturn assignment. Write X for max high cosh, Z for max low cosh if lows exist. Suppose X≥√3, and choose maximal high h. Every triangle witness contributes >2π/3 by the previous sharp arbitrary-star triangle floor (threshold x1<173/100<√3). In any star witness, all complementary coshes≤Y=max(X,Z). If lows absent take Y=X. If Z≤2X²−3 (or absent), then Y≤2X²−3 as X≥√3 ensures X≤2X²−3. The side bound in §1 is ≤3, so every star witness contributes >2π/3 as well. Three actual distinct witnesses then exceed2π. Thus lows must exist and
  Z>2X²−3.

Choose low e attaining Z. In each of its guards, if a flat selects two highs r,o≤X, the low Z is one of the transverse coordinates. The exact numerator
  N=ab+cd+r(ac+bd)−(r²−1)o
then strictly exceeds (r+1)(Z+1)−(r²−1)o, since every other transverse>1. But Z+1>2X²−2>X(X−1)≥(r−1)o, so N>0, incompatible with a selected angle π. Thus any flat guard must select low e and contributes π.

For an ordinary guard at e, its four transverse coshes≤X and opposite cosh>1. The ordinary-case crude bound from preceding proofs is either angle>π/2 if N<0, or
  cos α < (2X²−Z+1)/(Z+1)
when N≥0, because N<(Z+1)[2X²−(Z−1)] and denominator>(Z+1)². Since Z>2X²−3, this last quotient is strictly <2/(X²−1). If X²≥5 then every one of six guards would contribute >π/3, contradiction. Consequently √3≤X<√5.

Now sharpen the guard bound without assuming the high cap we seek. For target r=Z and four transverse coshes in (1,X], we know the raw cosine derivative in a has sign
  (r²−1)[b(1−d²)+rc+adc+oa+ord].
As r=Z>2X²−3, the bracket is strictly larger than
  −X(X²−1)+2Z+2 > (4−X)(X²−1)>0,
since X<√5<4. Thus all four derivatives strictly positive by symmetry. The raw cosine decreases in opposite o as before. Maximize transverses at X and take opposite o→1 to find
  raw cos < (2X²−Z+1)/(2X²+Z−1) < 1/(X²−1) ≤1/2.
The middle inequality uses Z>2X²−3 and strict decreasing quotient. This directly covers the ordinary guard, and flat guards already contribute π. Six guards exceed2π, final contradiction. Therefore each high cosh<X_upper=√3.

Finally if any low z>3, every other slot in one of its guards is high<√3≤2. The earlier raw monotonicity for r≥2 and transverses≤2 gives the exact bound
  raw cos < (2 C²−z+1)/(2 C²+z−1) <1/2
with C=√3, z>3. Flat high-high selection impossible by actual product condition because both coshes≤3; or use the same clamped cosine bound directly for e. Six guards contradict fullturn. Thus all owners have coshes≤3. The strict raw selected-pair product obstruction N+sqrt(D1D2)>(r+1)[4−(r−1)(o−1)] forbids ANY flat anywhere. Variational existence and ordinary uniqueness give the theorem. There is no assumption any high's complementary star labels are high.

## 3. Four-plus-five theorem, same arbitrary complements

Replace the high witness count by FOUR and the low singleton guard count by FIVE. Then the same conclusion holds, with all high coshes strictly below C=27/20 and all low≤3. If desired min6 is a separate topological assumption, since five guard slots alone do not force six degrees.

Suppose X≥27/20>x0, where x0=(1+√17)/4<13/10 is the exact sharp π/2 triangle threshold. All triangle witnesses give >π/2. If Z absent or Z≤5X²−6, then Y=max(X,Z)≤5X²−6 (check for X≥27/20), so star side cosh≤6 and §1 gives >π/2. Four witnesses contradiction. Thus lows exist and Z>5X²−6. A flat guard cannot select two highs for same numerator bound, since Z+1>5(X²−1)>X(X−1), so contributes π at low.

Let u=X². If N≥0, crude ordinary guard bound gives
  cos α < (2u−Z+1)/(Z+1) < (7−3u)/(5u−5).
If u≥17/9, the last is ≤3/10, with strictness from Z. Since 3/10<cos(2π/5)=(√5−1)/4 (√5>11/5), all five guards would exceed fullturn. Therefore X<√(17/9)<2. Also Z>5(27/20)²−6>3. Now exact transverse monotonicity for target Z≥2 and transverses≤2 applies. Thus ordinary guard cosine
  < (2u−Z+1)/(2u+Z−1) < (7−3u)/(7u−7)
  ≤613/2303<3/10
(the rational function decreases in u>1, evaluated at u=(27/20)²). Again all five guards contradict. Hence highs<C=27/20.

If a low z>3, the same exact guard cosine bound at C=27/20 gives
  raw cos < (C²−1)/(C²+1)=329/1129<3/10<cos(2π/5),
contradicting five distinct guards (flat guards safe as above). Thus all owner coshes≤3, all cells ordinary. No restriction anywhere on complementary labels of high witnesses. These two theorems are exact coupled sufficient conditions, not consequences of an assumed high-only star geometry.

## 4. Actual min-six witness needing non-high-only star companions

Construct a new literal five-cell singleton-guard seed, retaining the same two high-only scaffold cells and three initial face records as earlier signed-port groups, but replacing the three low cells. Physical edge order(01,02,03,23,13,12). Labels0=A,1=B,2=e.
Rows:
  010010
  101001
  210000
  100002
  012011

Face pair records [source tetra, source opposite vertex, target tetra, target opposite vertex, vertex permutation]:
  [1,0,0,3,[3,2,0,1]]
  [0,0,0,1,[1,2,3,0]]
  [1,2,1,3,[1,2,3,0]]
  [0,2,2,1,[3,0,1,2]]
  [1,1,3,2,[1,2,3,0]]
  [2,0,3,1,[1,2,3,0]]
  [2,2,3,0,[2,1,0,3]]
  [2,3,4,1,[0,3,2,1]]
  [3,3,4,2,[1,3,0,2]]
  [4,0,4,3,[3,2,0,1]]

Take two seed sheets, shift record7 only (mask128); actual signed circuit winds (−1,−1,−1). Cut records1,2 in sheet0 and insert the same prior four literal triangle/mono-port graft cells (all records in standalone replay). Exact actual open group has high degree46,32 and low6 with six singleton guards, signed three same-slot through strands at each high port (each reversed endpoint), all remaining faces closed, unreversed actual low circuit and connected corners. Thus it can replace the earlier singleton group with high44,34 in the same signed-port cycle construction. Exact primitive group and topology are directly checked in replay; no assumption low rows have only repeated shapes.

Now form the 62-cell simple cycle with actual pairs (0,1),(1,2),(2,0), assigning the new singleton, prior mixed group (seed mask609, degree96,84,12,12), new singleton, in that order. Close high port rings with the same two odd transpositions (three-cycle slot transport, even reversals). Actual base degrees [78,128,130,6,12,12,6]. Its 124 literal face records are ordered exactly by group records followed by vertex rings, as in standalone replay.

Take a two-sheet face voltage assignment shifting target sheet by +1 mod2 on exactly face records 106,113,84,95, all others unshifted. Direct actual DSU gives first-appearance actual owner projection and degree arrays:

  orig=[0,1,3,2,4,5,2,0,6,3,4,5],
  deg =[78,256,6,130,12,12,130,78,12,6,12,12].

Old high1 merges to degree256, so not merely an unbranched double cover/pullback of the previous base. Actual T=124, owner count12, one connected closed orientable vertex link, Euler 24−248=−224. Every edge has precisely two distinct endpoint classes, no reversal, every actual face paired once by an odd map, all actual corner angle allocations strict by integer cross-multiplication. Actual min valence6, 12 mixed cells of distinct low owners.

For every actual high owner we count DISTINCT cells (not number of triangle/star subframes), across ALL actual tetrahedra, with a per-cell owner set. Count columns: (triangle cells anywhere, cells eligible under previous high-only-star or unrestricted-triangle condition, star cells anywhere, union of ALL triangle/star witness cells). Actual high indices 0,1,3,6,7 give exact counts:

  (8,10,6,10),
  (8,16,8,16),
  (0,2,3,3),
  (0,2,3,3),
  (8,10,6,10).

In particular two actual highs (the two lifts of old high2) have ZERO triangle witness cells, exactly three star cells, just TWO with high-only complements. Their third star cell necessarily has low complementary incidence. Thus they fail both preceding triangle-only and high-only-star witness criteria under this partition. All low owners have at least six singleton guard cells; in actual order their counts are6,6,6,12,6,6,6. The new unrestricted three-plus-six theorem applies and gives unique ordinary realization of this genuine min-six carrier, independently of arbitrary mixed cells.

Standalone exact replay coupled-unrestricted-star-replay.js reconstructs new primitive group, previous mixed group, actual 62-cell base and all 124 lifted tetrahedra, verifying arrays, actual root and endpoint classes, one link, strict angles, mixed low incidence and both old/new witness counts. Hosted actual PASS. The analytic coupled argument covers all real positive lengths; this finite replay establishes literal topology and hypothesis audit, not numerical geometry. No native analytic theorem.
