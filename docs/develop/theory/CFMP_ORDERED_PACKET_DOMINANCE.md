# Ordered flat-packet dominance: a non-equitable six-cell ordinary minimum-six carrier

## Scope and prior
New general finite sufficient no-boundary criterion from actual positive six-cosh geometry, following #1701/#1709 (selective local cross-safe, equitable shape quotient) but requiring neither bichromatic local packets nor equitability nor global group symmetry. Protected dev `D5/S3/Geometry/Hyperideal/OriginalCosineDeterminantInterface.lean`, blob `5313a9497d36d1cd06d045384b201594656a0f55`, actual definitions and determinant interface fetched again. Previous positive generalized flat-packet classification and owner saturation #1409, actual cross-split witness, Feng–Lin arXiv:2610.25217v3 Theorem3.6 positive minimum and Luo–Yang arXiv:1404.5365 Prop6.12/convex co-volume are credited. Prior source `CFMP_OrbitStabilizerSaturation.md` blob811d2c6236d903099d99047197527277897a194d and the new equitable shape theorem are distinct: here propagation compares DIFFERENT local owner shapes by unknown but exhaustively ordered cosh values, without projecting the minimizer. No unrestricted CFMP result or world-first claim.

## 1. Actual monotone domination of a selected flat packet
Write the physical edge slots in actual original frame (01,02,03,23,13,12), values (r,a,b,o,c,d), all six coshes >1. The target selected slot is r, opposite slot o. Actual protected formulas:
```
N=ab+cd+r(ac+bd)−(r²−1)o,
D1=r²+a²+d²+2rad−1, D2=r²+b²+c²+2rbc−1.
```
Both denominators strictly positive. The actual raw cosine is N/√(D1D2), so generalized angle at r is π iff
```
S=N+√(D1D2)≤0.
```
Positive generalized hyperideal tetrahedra have the established packet classification: ordinary all six angles in (0,π) with strict local corner sum<π; otherwise exactly one opposite pair contributes π and the four other angles zero. Thus the same selected packet is characterized by raw cosine≤−1 at EITHER of its slots r,o. This includes determinant-zero equality boundaries, not just the strict exterior.

Fix r>1. The function S is nondecreasing separately in each transverse coordinate a,b,c,d on the positive cosh domain: all transverse terms of N are positive-coordinate products with positive coefficients, both D factors positive and each increases in the transverse coordinates it uses; square root preserves order. S decreases in o because its coefficient in N is −(r²−1)<0 and D1,D2 are independent of o. Consequently decreasing any transverse length, or increasing o, preserves a selected flat packet. To increase r with o fixed, reframe by a vertex permutation exchanging the opposite physical slots; now old o is the selected target, and old r is its opposite. The existing flat packet is π there too, by actual classification. Increasing old r therefore preserves the flat packet in that frame and hence in the old frame. Applying these six one-coordinate changes consecutively proves the following global implication, without any derivative estimate or local perturbation:
```
r'≥r, o'≥o, a'≤a, b'≤b, c'≤c, d'≤d
and all coordinates >1
⇒ if old selected pair is flat, new selected pair is flat.
```
Intermediate six-coordinate vectors need not correspond to the carrier (the implication is a local identity on all positive packets), nor be ordinary. Every step uses the generalized positive-domain packet classification, so this does not mistakenly require the intermediate tetrahedron to stay ordinary.

## 2. Exact order-sensitive domination between distinct actual incidences
Let K be any finite actual orientable face-paired ideal triangulation with negative Euler closed vertex links and unreversed edge circuits, fullturn target τ_e=2π, and strict angle allocation. Denote owner labels of the six slots in every actual cell by its row. Actual owner lengths unknown. Every assignment of positive coshes admits at least one total ordering of actual owner IDs weakly respecting their real values; equal values can be tie-broken arbitrarily. Hence it suffices to exhaust the finitely many permutations of actual owners. Comparison in the chosen order implies the corresponding weak numerical comparison; we never require strict inequality for owners at different positions in the order.

A literal possible flat packet is a cell and one of its three opposite pairs. Its admissible frames are all actual K4 vertex permutations taking that pair to positions (r,o). From the chosen order, say packet X dominates toward Y if there exists a source frame X and target frame Y such that the two target selected owner ranks are at least the source selected ranks, coordinatewise, and the four target transverse ranks are at most source transverse ranks, coordinatewise. This is a finite directed comparison, over FULL vertex frames, not arbitrary six-slot permutations. By §1, the actual occurrence of X as flat forces Y flat at the specified pair. This is true even if some labels are repeated, X and Y use different owner sets, or they belong to the same cell (distinct forced pairs then contradict packet uniqueness). Using all source/target frames avoids frame orientation ambiguity and counts each actual cell only once in downstream angle sums.

Additionally prune a packet if in some admissible frame the order alone yields ac+bd≥ro. Concrete sufficient comparisons used in replay: sorted pair (a,c) or (b,d) componentwise dominates sorted pair (r,o), or the two sorted transverse pairs dominate (r,r) and (o,o) respectively (in either order). Positivity makes products monotone. In second case ac+bd≥r²+o²≥2ro. Then N≥ab+cd+o>0 by protected formula, so selected π impossible. These are only sufficient tests; unpruned pair is not asserted realizable. Earlier exact cross-witness is a special case, requiring equalities independent of length order. Other rigorously established local prunings can be added.

## 3. Finite no-flat criterion and proof
For each owner order consider a state choosing for every actual cell either ordinary or exactly one of its three flat packets. Reject all-ordinary only when counting nonempty flat models. Every actual positive generalized fullturn critical metric with at least one flat induces such a state. For each selected flat pair accumulate one unit (π) at each of its two actual owner slots, counting two when same owner, and denote k_e. Necessary conditions:
1. Every selected flat candidate was not pruned in §2; every dominance implication from a selected packet is satisfied by the state, even if another candidate in same cell would be forced.
2. k_e≤2 for every actual owner.
3. If k_e=2, every actual cell containing e is flat, because an ordinary cell has strictly positive angle at every occurrence and the total owner target is already reached.
4. Some e satisfies k_e=1. Indeed, if all k_e∈{0,2}, every selected owner S={e:k_e=2} saturated and all its occurrences lie in the flat cell set F by (3). Then Σ_(e∈S)2π=2π|F| by counting active flat occurrences. The strict allocation over those same actual owner occurrences equals this sum, but is bounded by the total allocation over F, strictly below2π|F| by the per-cell double-counted vertex inequalities. Contradiction for nonempty F.

If no nonempty state satisfies these four finite necessary conditions for any order, the triangulation has a unique genuine ordinary fullturn metric. Proof: prescribed strict allocation gives positive generalized global minimizer by Feng–Lin Theorem3.6 (citing Luo–Yang). Its gradient gives the actual owner total angles. If any flat exists its actual owner order and packet state satisfies all four conditions by above, contradiction. Thus ordinary; convex co-volume and ordinary local positive-definite Hessian imply uniqueness as earlier. Every local restriction uses literal slot multiplicities, and the stacked owner restriction is injective since every owner occurs. Isometric face gluing follows from shared lengths and actual markings; fullturn removes edge cone defect. This is a finite sufficient global metric criterion, not a converse: a surviving state need not satisfy actual length inequalities or angle equations.

The finite test strengthens old cross/capacity and identical packet group tests. For actual few-owner carriers exhaustive state count is small; the conceptual implication is independent of complexity. No algorithmic complexity bound asserted. Could use SAT for larger finite state spaces; not needed here.

## 4. Actual six-tetrahedron non-equitable minimum-six witness
Pair records (t,f;s,g;p) as usual full p on vertex labels0..3, p(f)=g:
```
[0,2,2,2,[1,0,2,3]]
[4,2,4,0,[1,3,0,2]]
[1,0,0,3,[3,1,2,0]]
[5,1,1,3,[0,3,2,1]]
[0,1,3,3,[0,3,2,1]]
[3,1,4,1,[0,1,3,2]]
[2,1,5,3,[1,3,0,2]]
[5,0,3,2,[2,0,3,1]]
[3,0,2,0,[0,1,3,2]]
[0,0,1,2,[2,0,3,1]]
[4,3,5,2,[1,3,0,2]]
[1,1,2,3,[1,3,0,2]]
```
All 24 faces matched once, all p odd, dual graph connected, so orientable. Signed edge-end identifications and exact degree-two endpoint adjacency yield unreversed edge circuits. Actual owner rows in physical order (01,02,03,23,13,12):
```
0 1 0 0 1 2
1 0 2 1 0 2
0 1 1 0 0 2
0 1 1 0 2 0
0 1 1 0 0 1
1 0 1 2 0 1
```
Degrees (16,14,6). The 24 local corner triangles give one connected link, 36 paired sides and six link vertices (two ordered endpoint classes per owner). Endpoint stars are 2-regular circuits, hence genuine orientable closed surface, χ=6−36+24=−6, genus4. No new singular link issue. Uniform allocation 2π/degree on every literal edge slot gives all owner totals exactly 2π and all local vertex sums ≤(202/336)π<π, exact integer denominator336. Therefore strict allocation verified.

Canonical actual owner-labelled shapes, obtained by taking lexicographic minimum under all24 vertex permutations, in cell order:
```
001021, 012012, 001012, 001012, 001011, 011012.
```
All degrees distinct, so no equitable owner partition merging two actual owners: in an equitable partition equality of counts across every shape-slot orbit implies equal degrees by summing. Thus only singleton blocks. Shape classes include four singleton types, and not all singleton types cross-safe: last cell (row 1,0,1,2,0,1), pair r=1-label, o=2-label, is a distinct-owner flat candidate possible locally. For example assign owner coshes x0=2,x1=3,x2=100. Then r=3,a=2,b=3,o=100,c=2,d=3, actual N=−749,D1=D2=57, N²−D1D2=557752>0; raw strictly below−1. This is an explicit local flat countercheck (not a global metric). Thus earlier selective cross-safe and singleton-shape saturation conditions do not certify it. Any global carrier automorphism fixes owner labels because degrees distinct, hence preserves canonical shapes; the singleton last cell must be fixed, and the earlier group orbit saturation budget for this possible split gives only π on each of its distinct owners. No global-group orbit condition alone certifies this pair. No claim every other known method fails.

For each of the six length orders (lexicographic permutations of 0,1,2), the exact count of nonempty flat states satisfying the cross rank prunings and all angle conditions (2)–(4), WITHOUT dominance implications, is
```
order                  012  021  102  120  201  210
baseline model count     4    2    4    0    2    0
with dominance           0    0    0    0    0    0
```
A representative baseline surviving state at order012 is only cell5 flat at its local opposite pair slots0,3 (actual owners1,2 selected), all others ordinary, k=(0,1,1). It is not asserted numerically realizable; dominance eliminates all twelve baseline states. The companion performs exact full state traversal, with optional safe pruning of owner counts exceeding2 and full check of every active implication, not a heuristic iterative closure. It retains only one of four choices per actual cell and checks all literal actual owner occurrences. No finite metric sampling.

Theorem §3 proves actual unique ordinary hyperideal fullturn geometry for this six-cell min6 triangulation. The new method closes a concrete carrier not certified by the prior project equitable/cross-safe/orbit saturation conditions; no world-first novelty or unrestricted min6 claim. The published Feng–Lin min6 counterexample remains.

## 5. Author replay
Standalone `dec31-cfmp-ordered-packet-dominance-replay.js` (hosted V8 exact PASS) computes literal complete faces/end adjacency, dual and vertex-link components, no endpoint reversal, actual owner labels, integer corner max202/336, canonical class words, six total owner orders, all possible states in each with/without dominance, exact 12→0 model counts and BigInt local possible-flat N,D checks. No compiler or native certification asserted. The evidence is finite exhaustive combinatorial certification of the sufficient theorem, not formalization of its global analytic convex existence supplier.
