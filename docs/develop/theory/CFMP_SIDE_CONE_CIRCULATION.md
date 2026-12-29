# Order-free truncation-side circulation and a genuine eight-cell ordinary minimum-six carrier

## Scope and source
Following #1715 ordered flat-packet dominance, #1725 transverse switch, #1729 truncation corner dominance, and the repeated-side closure / strict Monge side-sum inequalities proof, use the actual protected OriginalCosineDeterminantInterface.lean blob5313a9497d36d1cd06d045384b201594656a0f55. Prior #1409 saturation, #1701 selective cross-safe, #1709 equitable shape quotient, earlier orbit saturation, Feng–Lin arXiv:2610.25217v3 Thm3.6 positive generalized minimum and Luo–Yang convex co-volume machinery credited. New result is a complete exact linear alternative for the side-length cone relaxation, and a concrete actual distinct-degree min6 carrier whose sole remaining state under the FULL previous rank-packet and individual/sum-side transport filters has an exact order-free six-row circulation contradiction. No unrestricted CFMP, universal min6, or word-priority claim. New certificate needs only actual ordinary/flat triangle inequalities, not the Monge rows (which can strengthen the general cone).

## 1. Actual side signature linear inequalities
For an actual corner vertex i of a marked original face ijk, the truncation side length is
```
β(a,b;o)=arcosh [(o+ab)/sqrt((a²−1)(b²−1))]>0,
```
where a,b are positive coshes of the two incident original edges and o is the opposite edge cosh. This is positive because o+ab>ab>sqrt((a²−1)(b²−1)). It depends only on unordered incident actual owner IDs and opposite owner ID, agreeing under actual face pairing, including repeated labels. Use one variable β_{ab;c} per such SIDE SIGNATURE (a,b,c now actual owner indices rather than values; incident pair unordered). Equal signatures have identical actual length everywhere. May include auxiliary hypothetical signatures for linear side inequalities if needed; all have the same positive formula.

For actual physical frame (01,02,03,23,13,12) coshes (r,a,b,o,c,d), the corner0 raw hyperbolic cosine for its edge01 is exactly
```
(cosh β(r,a;d)cosh β(r,b;c)−cosh β(a,b;o)) /
(sinh β(r,a;d)sinh β(r,b;c))
= N/sqrt(D1 D2).
```
Indeed its numerator after positive cancellation is (d+ra)(c+rb)−(r²−1)(o+ab)=N, and squared sinh factors (d+ra)²−(r²−1)(a²−1)=D1, similarly D2. These are exactly the protected positive six-cosh definitions. Reframing gives it at any local corner/edge. Thus actual generalized π at that incident edge iff its opposing side L≥S1+S2, by cosh(L)≥cosh(S1+S2) and strict monotonicity on positive reals. Actual ordinary corner iff all three triangle inequalities are strict, since two strict inequalities give L>|S1−S2| and the remaining gives L<S1+S2, so raw strictly between −1 and1. No ordinary triangle assumed to exist in the flat case. Positive generalized flat classification says exactly opposite original pair contributes π, one selected incident edge at each corner. In original cell, at corner v and selected neighboring original vertex f, the opposing long side is the side of the face omitted f (this face contains v but not original edge vf). This fixes every literal inequality's orientation.

For any proposed nonempty flat state (one opposite pair in each flat cell, remaining cells ordinary), the following finite homogeneous linear system in actual signature variables is necessary:
* all side variables strictly positive;
* each flat corner's selected long L−S1−S2≥0;
* each ordinary corner's three S1+S2−L>0 (one per chosen opposing side).
Additional rigorously proved weak comparisons may be added: monotone side-order comparisons under a fixed actual owner order, repeated-coordinate closure, exact Monge inequalities with a certified order, or the order-free diagonal inequality β_{aa;c}+β_{bb;c}−2β_{ab;c}≥0. The first three bullet types are independent of any order and suffice for the new witness.

## 2. Exact finite conic alternative and circulation
Write every weak/strict row as A_i·β≥0 or >0, with integer coefficients determined by actual side signatures including all repeated occurrences. Let b_i=0 for weak and b_i=1 for strict. Since finitely many rows, strict feasibility equivalent to existence of a real vector with A_i·β≥b_i (scale all β by sufficiently large positive factor). No need actual β scaled to still be geometric: used only a necessary relaxation. Rows include positivity, so can treat β as free real variables in the linear alternative. By the standard finite-dimensional Farkas alternative, infeasibility is equivalent to existence of λ_i≥0 with
```
Σ_i λ_i A_i=0,  Σ_i λ_i b_i>0.
```
One can take all λ rational: normalize the latter sum to1 and restrict to the positive support of a real witness; the exact rational affine equations have a rational particular solution and rational basis by elimination, hence rational points dense in their real affine set, so a small rational perturbation remains positive on that support. Clear denominators to get nonnegative integral multiples. This makes every impossible linear side cone carry a finite exact integer circulation certificate, independently checkable without a trusted numerical LP solver. It is complete for this linear relaxation, not for actual global geometric feasibility.

A particularly simple order-free circulation takes flat long-minus-short rows and ordinary short-minus-long rows in integer multiplicities, with cancellations in the FREE abelian group on ACTUAL owner side signatures, at least one ordinary row positive multiplier. Their sum is identically zero yet strictly positive on any corresponding geometry. This works with repeated signatures and winding across cells; need not be a pairwise corner implication, and can combine one flat cell's several corners with several distinct ordinary cells. For these rows alone each ordinary row coefficient sum is +1 and flat row sum −1; a zero overall row requires equal weighted counts, as in the six-row witness below. Monge and monotone comparison rows have coefficient sum0, can be included in more general circulations.

Global ordinary existence sufficient test: enumerate actual states and owner orders as before (or use any proven order-free reductions). Impose actual packet uniqueness, local cross rank prune, all proven six-slot and corner-side/pair-sum implications, owner π cap k_e≤2 and saturated owner's every incident cell flat, and k_e=1 for some selected owner in nonempty flat set by strict allocation saturation argument. For any remaining state, an order-free circulation or a full side-cone Farkas certificate contradicts actual β as in §1. If every remaining state excluded, strict angle allocation and cited generalized positive minimizer theorem guarantee actual ordinary metric, unique by global convexity and local ordinary positive Hessian (the stacked actual owner restriction injective), isometric face pairs and fullturn. No inference from linear cone feasibility to geometry.

## 3. Actual eight-tetrahedron non-equitable min6 carrier
Physical local edge order (01,02,03,23,13,12), face pair records (t,f;s,g;p):
```
[4,2,5,0,[3,2,0,1]]
[6,0,7,2,[2,1,0,3]]
[5,3,0,1,[0,3,2,1]]
[3,3,4,1,[3,2,0,1]]
[2,1,2,2,[3,2,0,1]]
[3,1,5,2,[3,2,0,1]]
[6,3,4,0,[2,3,1,0]]
[0,3,3,0,[1,2,3,0]]
[0,2,1,0,[3,2,0,1]]
[3,2,7,3,[1,2,3,0]]
[7,0,7,1,[1,2,3,0]]
[6,2,1,2,[0,3,2,1]]
[1,3,2,0,[1,2,3,0]]
[4,3,2,3,[2,1,0,3]]
[0,0,6,1,[1,2,3,0]]
[1,1,5,1,[0,1,3,2]]
```
All 32 original faces matched once, all p odd with p(f)=g, dual graph connected. Signed ordered-end union and degree-two endpoint adjacencies yield unreversed edge circuits and circular link vertex stars. Literal owner rows:
```
0 1 1 0 2 1
0 0 1 0 1 2
2 0 0 2 0 0
1 0 0 1 1 0
0 0 0 1 0 2
1 1 0 0 0 0
1 2 0 1 1 0
0 1 1 1 1 1
```
Degrees (23,19,6) all distinct. One closed connected orientable vertex link with32 corner triangles,48 sides,6 vertices, Euler −10 genus6. Strict equal-share allocation 2π/degree gives max corner 1378π/2622<π, actual owner totals2π.
Canonical actual owner-labelled K4 shape classes under all24 vertex permutations:
```
011012,001012,002002,001011,000012,000011,011012,011111.
```
Distinct owner degrees imply only singleton equitable partition, since equality across every shape-slot orbit entails equal degrees. The eventual sole candidate below, cell4 selected pair2 (opposite slots2,5, actual owners0,2), lies in unique shape000012. It can genuinely be flat locally: use actual true frame indices [2,0,1,5,3,4], labels (0,0,0,2,1,0), coshes owner0=3, owner1=2, owner2=100, so r=3,a=b=d=3,o=100,c=2. Raw N=−740,D1=80,D2=57, N²−D1D2=543040>0. Actual local selected π possible; this is NOT a global metric. Therefore previous universal cross-safe and singleton shape saturation tests cannot certify this pair. Distinct degree owners also fixed by global automorphisms, so unique shape cell fixed and prior orbit budget only π per selected owner; does not satisfy old orbit saturation. No claim all unrelated known methods fail.

## 4. Exact complete previous model and the six-corner circulation
For all six owner orders, exhaust actual ordinary/one-of-three flat choices per cell. Previous complete necessary relaxation includes:
* actual order cross prune and π capacity/saturation;
* FULL interleaved six-slot selected-pair rank reachability under true reframes, monotone coordinate steps and #1725 switches;
* FULL individual-side reachability under rank changes and repeated-coordinate monotone moves;
* FULL previous Monge short-pair sum descent: decrease individual side signatures or use common opposite more-antialigned rearrangement; target long ≥ source, target shorts sum ≤ source shorts.
The replay enumerates each finite closure then enforces every resulting implication. These include all previously proved directed transport moves, not only direct componentwise comparisons. Exactly ONE surviving nonempty state in this relaxation across all owner orders:
```
actual owner order 1<0<2; only cell4 selected pair2 flat; all other cells ordinary;
π counts (1,0,1).
```
Counts in lexicographic owner orders012,021,102,120,201,210: (0,0,1,0,0,0). Not asserted realizable.

Now no owner order is needed. In the following table t is actual cell, v actual corner vertex, f omitted face index selecting the opposing side. In flat cell4 all listed f give its selected incident original edge. For ordinary cells use the chosen strict triangle inequality. Each row uses actual β_{ab;c} signature and is oriented nonnegative:
```
ordinary (0,1,3):  β12;0 + β02;1 − β01;1 > 0
ordinary (2,0,1): 2β02;0 − β00;2 > 0
ordinary (3,0,3):  β00;1 + β01;1 − β01;0 > 0
flat     (4,0,3):  β00;2 − β00;1 − β00;0 ≥ 0
flat     (4,1,2):  β00;0 − β02;1 − β02;0 ≥ 0
flat     (4,2,1):  β01;0 − β12;0 − β02;0 ≥ 0
```
All six literal rows verified from face-corner incidence and actual owner rows. Summing with each multiplier1 cancels every signature exactly (β02;0 appears twice positively and twice negatively; every other side once each), resulting 0>0 since three ordinary rows strict. Thus the sole previous model is impossible. No numerical LP certificate invoked: this exact integer six-row identity suffices universally independent of order or actual values. In normalized Farkas form b=1 for three ordinary rows, λ=1 yields Σλ A=0 and Σλ b=3>0. This is a concrete geometry-derived linear circulation across THREE corners of one flat cell and THREE distinct ordinary cells, rather than any single corner implication.

By §2 the actual min6 carrier admits unique genuine ordinary fullturn metric. This is a new carrier outside previous fully implemented transport/equitable/shape criteria, showing genuine additional power of the global truncation linear cone. It does not require Monge inequalities in the final circulation; no claim a distinct example specifically requiring them was found. The general cone can include such inequalities soundly.

## 5. Exact standalone replay
Companion `dec31-cfmp-side-cone-circulation-replay.js` (hosted exact PASS) checks all 32 face pairings, all96 local ordered endpoint adjacency degrees2, actual connected dual/link and unreversed owner rows, Euler−10, strict corner1378/2622, canonical shape signatures, full prior finite interleaved packet / repeated-side / Monge pair-sum model, exact sole survivor over six owner orders, all six actual corner inequality rows and their integer zero sum with three strict rows, and the exact local possible flat panel N−740,D1=80,D2=57. No LP solver in final replay, no numerical tolerance; the final rational circulation is the complete proof of last-model exclusion. No compiler, remote mutation or unverified general CFMP claim.
