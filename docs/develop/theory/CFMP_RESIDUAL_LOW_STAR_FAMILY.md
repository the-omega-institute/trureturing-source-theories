# Residual low-star block rigidity and an infinite non-equitable minimum-six ordinary family

## Scope and library-first relation
Follow-up to actual residual angular matching cone and five-tetrahedron witness (dec31-cfmp-residual-angular-cone.md, independently reviewed/submitted by parent), #1715 ordered packet dominance, #1701 local bichromatic cross-safe, #1709 equitable shape quotient and prior global orbit saturation. The actual protected OriginalCosineDeterminantInterface definitions N,D1,D2 and flat classification, Feng–Lin Thm3.6 positive generalized minimizer, Luo–Yang convex co-volume are as in those sources. This theorem scales the low-star obstruction to a **structural family with arbitrarily many low owners and unbounded degrees on two high owners**, and gives an explicit infinite genuinely non-equitable min6 family. It uses only the original six-coordinate monotone dominance/cross tests and residual angular capacity (not even later transverse switches/side cone); crucial high-owner common incidence makes local block proof independent of other blocks. No general CFMP or world-first claim.

## 1. Structural low-star block criterion
Consider any actual finite orientable face-paired ideal triangulation with unreversed edge stars and negative-Euler closed vertex links, strict fullturn angle structure, and actual two distinguished distinct edge owners A,B. Assume every cell has BOTH A,B. All other owners are called low (for the class below indeed degree6). Require the actual tetrahedra to partition into:
* cells using only A,B, each label appearing at least twice (balanced bichromatic, with literal occurrences, no singleton);
* for each other owner e, exactly three cells, the **complete actual e star**: the rows in physical edge order (01,02,03,23,13,12), up to independent true vertex reframings, are
```
(B,e,e,A,A,B)
(B,B,A,e,A,e)
(e,B,B,e,A,B).
```
These three rows may all exchange the roles A,B for a particular e independently of other blocks. In each block the only labels are A,B,e, and all six occurrences of e are precisely the two per listed cell. No requirement that blocks be globally equivalent, that high degrees equal, or that any global group act.

**Theorem:** every such carrier admits a unique genuine ordinary hyperideal fullturn metric. The same proof holds for a strict-positive generalized critical metric in this class (it cannot contain flat tetrahedra). This is a sufficient class, not a classification of arbitrary degree6 links.

Proof: strict fullturn allocation gives positive generalized critical minimizer by cited result. At any actual positive flat cell exactly an opposite pair contributes π, others-zero. Each actual owner has total angle2π, and all ordinary angles strictly positive. If A or B receives two selected π slots (same or different flat cells), this high owner is saturated. Every cell contains it, so no cell could be ordinary. Then all cells flat, each contributing exactly 2π total angle over six slots. Thus 2π|E|=2π|T|. But the strict fullturn allocation has local angle sum strictly below 2π in each cell (sum four strict π corner budgets, each literal edge counted twice), yielding 2π|E|<2π|T|. Contradiction. Therefore each high owner's π unit count is globally at most ONE. Any two-high-only balanced cell has no distinct-owner flat pair by the prior actual two-label cross-split theorem; same-owner selected pair would contribute2 units on a high and is impossible. Such cells are ordinary.

Fix e's 3-cell block. Whatever other cells do, the counts for A,B in this block at most1 separately, and e count at most2. If e count2, its entire actual star must be flat (ordinary angle positivity). For a nonempty block flat state, at least one owner count=1: otherwise high counts both0 and e count0 or2, nonempty implies e count2 hence all three block cells flat, contributing six selected units although only two units assigned. Contradiction. Consider all six orders of the three actual owner coshes (ties weakly respected, break arbitrarily), and four cell choices (ordinary or one of three selected opposite pairs) in each of three cells. Use only two original local necessary tests:
1. Cross pruning by actual N formula: if selected r,o satisfy ac+bd≥ro from rank order (one sorted pair componentwise ≥sorted(r,o), or both sorted pairs dominate (r,r),(o,o) respectively in either order), then N>0, no selected π. Check all true vertex frames of that selected opposite pair.
2. Actual selected flat dominance: if a source true frame's selected r,o are each ≤ target's and its four transverse coshes each ≥ target's, source π forces target π. Proof from #1715, N+√D1D2 decreases when transverse decreases or o increases, and r increase by exchange of opposite selected slots; valid on entire positive cosh domain. Thus include all ordered frame implications among the three ACTUAL block cells.

The exact local enumeration (64 states per order, all24 true vertex permutations) with high caps1, low cap2, saturated low closure and above checks yields just TWO nonempty states:
```
owner order       block state (−1 ordinary, j=0,1,2 selected pair j,j+3)
B<e<A             (−1,−1,1)
e<B<A             (−1,−1,1)
```
Counts in lexicographic label orders 012,021,102,120,201,210 with A=0,B=1,e=2 are (0,0,0,1,0,1). No other ordinary cells outside this block or other owner lengths used. Both states have unit counts (1,1,0) and only third cell flat selecting the two HIGH owners at slots1,4. Hence e has zero selected π count and exact residual 2π on its other four ordinary slots. In first block cell its two e occurrences are slots1,2, both incident to original vertex0; in second block cell they are slots3,5, both incident to vertex2. Each pair sum strictly belowπ by its ordinary vertex budget, so cannot reach residual2π. This is the exact special residual matching capacity w=indicator(e), demand2 equals ordinary capacity1+1. Therefore every block ordinary. Exchange of A,B in block makes no difference (same local test with renamed labels, high cap1 both). Every cell ordinary, unique global ordinary solution by prior convexity/positive ordinary Hessian and injective stacked owner restriction. Actual length gluing fullturn and totally geodesic boundary as standard.

This genuinely removes dependence on whole-carrier owner order enumeration: only fixed 3-owner local test per block; no global symmetrization or arithmetic equality between high lengths. Strict allocation required, and all-cell incidence of both highs is essential; no statement if one distinguished owner misses cells, if balanced high-only condition fails, or for arbitrary low-star topology.

## 2. Base actual five-cell port data
Use physical local edge order (01,02,03,23,13,12) and indexed face pairs i=0,...,9 (t,f;s,g;p):
```
0: [1,0,0,3,[3,2,0,1]]
1: [3,3,4,1,[0,3,2,1]]
2: [2,3,4,3,[0,2,1,3]]
3: [0,0,0,1,[1,2,3,0]]
4: [2,2,4,2,[0,3,2,1]]
5: [0,2,3,2,[3,1,2,0]]
6: [1,2,1,3,[1,2,3,0]]
7: [2,0,1,1,[1,3,0,2]]
8: [3,0,2,1,[1,3,0,2]]
9: [4,0,3,1,[1,0,2,3]]
```
Actual owner rows:
```
0 1 0 0 1 0
1 0 1 0 0 1
1 2 2 0 0 1
1 1 0 2 0 2
2 1 1 2 0 1
```
Owners0,1 are A,B respectively, owner2 is e. All 20 faces matched once, all p odd and p(f)=g. Actual ordered-end incidence unreversed; base degrees12,12,6, one link F20,E30,V6, genus3, as independently verified in prior finite witness. The base has high-only face pairs i0,i3,i6 (and others), meaning every shared face edge uses A,B, no e. We will change only these high-only ports, retaining every low-owner incident gluing.

Follow each base edge circuit in a chosen orientation of the literal edge-occurrence adjacency graph, each crossing of listed face pair forward gives +1, backward −1. Exact windings through pair i0 for high A,B and e respectively are (−2,−1,0) (sign choice per circuit immaterial). Among cut port records i3,i6, high A crosses cyclically i3,i3,i6, high B i6,i6,i3; in each case the TWO repeated record crossings are consecutive in the full literal edge circuit (no intervening edge step), same sheet when unshifted. Low e crosses neither. These exact finite facts are computed from actual face records in replay, not inferred by integer homology. Base no reversal means full circuit transport returns the original ordered endpoints.

## 3. Infinite mixed-type branched-spliced family
Let n≥3 be any odd integer. Make n normal copies of this block with cell indices5s+t for s=0,...,n−1 and one extra flipped high-label block at s=n, in which original owner0↔1 are exchanged throughout (low unique label e_n). Prescribe all normal high labels common A,B, normal low e_s distinct for each sheet; flipped block uses exchanged A/B and new low e_n. Keep every base face pair on its own sheet EXCEPT normal pair i0: pair cell5s+1 face0 to cell5((s+1) mod n)+0 face3 with original p=[3,2,0,1]. Thus a cyclic lift over normal blocks, branching high edge circuits but not low.

Finally in normal sheet0 remove pairs i3,i6 and in flipped block remove pairs i3,i6. Replace them with these four cross pairs (all p=[3,0,1,2]):
```
(0,0;5n+1,3;p)
(1,2;5n,1;p)
(5n,0;1,3;p)
(5n+1,2;0,1;p).
```
These use exactly the eight cut faces once, with matching omitted vertices and all permutations odd. Check direct owner labels across each crossed face in actual rows; all high-only ports, and the exchanged high types make them compatible. Other pairs unchanged. This defines an actual literal face pairing, not a true unbranched cover of base (high edge degrees multiply, low remain six).

### All-n actual edge orbit and sign proof
First consider normal cyclic lift before flipped attachment. Along a base edge circuit the sheet shift is signed winding of i0 mod n. Since n odd, gcd(n,2)=gcd(n,1)=1, so each high circuit yields one lifted circuit of length12n. Low has winding0 and none of its faces changed, preserving a separate length6 circuit in each normal sheet. Every ordered-end sign transport follows original base vertex markings, and a whole base circuit is unreversed, so all lift circuits unreversed.

Now cut the two high-only pairs i3,i6 of sheet0. For each high, exactly THREE edge-occurrence adjacency edges are cut. The two repeated crossings of that high's repeated record are consecutive unshifted steps, hence both in sheet0 in the same traversal order as base. The third crossing occurs once in sheet0 somewhere in the lifted circuit; thus cyclic order of the three cut edges is exactly that in base. Their forward/backward orientations are the original ones. Removing three edges of a simple cycle leaves paths joining the corresponding cut endpoints in cyclic order. Any ordered-end transport along these paths projects to the base path between the same literal cut endpoint occurrences, possibly followed by complete base edge circuits. Since complete circuits have no endpoint reversal, the transport sign along each cut path is identical to the sign in the n=1 base cut skeleton. This establishes an isomorphism of the **signed cut-end path skeleton**, not merely homology, even though interior path lengths grow n.

Flipped block is itself one unreversed base high circuit per exchanged high label, cut at the same two ports. Attach the four crossed face pairings above: all connections of edge-end flags at cut ports and their signs depend only on the literal vertex markings, independent of n. Thus for each high the resulting reduced signed skeleton is exactly that of n=1 double-splice. The finite n=1 actual incidence replay verifies directly that the two old high circuits merge into one per common high label with NO reversal. Replacing a cut-path by a longer path of the same end pairing and sign preserves this connectivity and ordered-end monodromy. Therefore for every odd n each high owner is a single actual orbit of degree12(n+1), unreversed. All low owners keep separate original length6 unreversed circuits, because no low-containing face pair modified. No hidden split of high owners or merging low labels. Actual E count n+3. This all-n proof uses exact cyclic order and signed path transport; finite samples below are controls, not induction by example.

### All-n vertex links and actual topology
Corner incidence graph in base uses vertices 4t+v for tetra corner v in t and an edge for each retained corner across each face pairing. Delete record i0 only: still one connected component of size20 (exact finite replay). Delete i0,i3,i6: one component of size18 plus singleton corners2,5. Delete i3,i6: one component of size18 plus component {2,5}. These are actual corner graph statements on base.

In normal sheets s≠0, internal graph minus i0 connected. In sheet0 remove i0,i3,i6 as above, two isolated corners2,5 plus main component. Shifted i0 retained vertices map corner5→2,6→0,7→1 from source sheet s to sheet s+1. The latter two connect the main components in all normal sheets cyclically. Sheet0's isolated corner5 connects to sheet1 corner2 in fully connected main component (n≥3); isolated corner2 receives from sheet n−1 corner5 in its main component. Thus all normal corners in one component even after cutting i3,i6 in sheet0. In flipped block, deleting i3,i6 leaves main and {2,5}. The cross-marking pairs above connect both components to normal: for example original normal corner1 connects to flipped block corner4, and normal corner2 connects to flipped corner5 under first cross face. Hence all corners one connected vertex link. It also implies connected cell dual adjacency. All face permutations odd with each face used once, so orientable; all ordered original edge stars unreversed circular circuits as proved. Paired link edges and circular link-vertex stars therefore make this a genuine closed orientable connected link, with
```
T_link=20(n+1), E_link=30(n+1), V_link=2(n+3),
χ_link=−8n−4, genus=4n+3.
```
Each original edge orbit gives exactly two link vertices because no endpoint reversal, as even when both endpoints lie on the same link. This is negative Euler. Truncating yields actual compact orientable 3-manifold triangulation.

Degrees are 12(n+1),12(n+1) on two global highs and 6 on each of n+1 low owners. Equal-share strict allocation 2π/degree per literal slot gives every owner fullturn. Every cell corner sees at most two low slots (and exactly two possible in adjacent-low rows); hence max local sum in π units
```
2/3 + 1/[6(n+1)] ≤ 3/4 <1.
```
All high-only cells balanced (4/2 or3/3, exchanged in flip), all low stars exactly block in §1 (flipped roles permitted). Thus §1 proves ordinary unique genuine fullturn metric for every odd n≥3, with arbitrary n+1 distinct degree-six owners and unbounded high degrees. This is not geometry pulled back from a true cover: the high fullturn degrees multiply, and mixed-type cross marking is specifically not the original base covering along high edges.

## 4. Why this family is genuinely outside previous equitable/group/local criteria
There are two high owners of equal degree12(n+1), all lows degree6. Equitable owner blocks may only group equal-degree owners (sum all equitable slot-orbit counts ⇒ equal degree), so highs either merged together or kept separate. If merged, consider block-labelled ALL-MONO shape class (no low label), consisting exactly high-only first two cells of each sheet. Normal block has total high label A/B occurrences7/5; flipped has5/7. Aggregate (7n+5,5n+7) unequal for n≥3. Even a refined equitable class partition would imply equality on aggregate. Thus merging highs impossible.

With highs separate, compare low blocks, abstracting their common low label as 2. Under lex canonical words with actual highs 0,1 fixed, normal low star cell shapes (002121,002121,012112), flipped low star (001122,001122,002012). A partition merging flipped low e_n with ANY normal low e_s would have some shape class (e.g. flipped 001122 type using that low block) with positive e_n occurrences but zero e_s, contradicting equitability after summing slot-orbits. Thus flipped low block singleton. Flipped third cell has unique owner-block canonical shape (002012 with single e_n). Its selected distinct-high opposite pair is a genuinely locally possible flat: swap A/B in base third-cell positive panel (normal owner coshes A=100,B=3,e=2, selected slot1 gives true frame r=3,a=2,b=3,o=100,c=2,d=3; N=−749,D1=D2=57; swap actual high values for flip). Hence prior universal local cross-safe/at-most-two-label criterion cannot exclude it. With singleton cell shape, its equitable per-owner contribution only π to each selected high, so no saturation and no above-target budget; previous whole-shape equitable criterion fails on this actual potential pair. A global automorphism cannot exchange A,B because high-only aggregate incidence counts unequal, nor exchange flip low with normal low since their high-labelled shape words differ; thus this singleton shape also a singleton actual cell orbit. Previous global orbit saturation fails likewise. No claim every unrelated literature sufficient criterion fails, nor that finite full side transport tests cannot independently certify some family members. This construction provides a uniform structural proof valid for all n without whole-carrier order enumeration.

For n=1 analogue also actual and ordinary by same theorem, exact control below, but high counts equal so non-equitable novelty statement restricted odd n≥3.

## 5. Exact replay
Standalone `dec31-cfmp-residual-low-star-family-replay.js` (hosted actual PASS) checks base face incidence, no reversal, degrees/link; exact signed windings −2,−1,0 and consecutive cut record sequence (3,3,6)/(6,6,3); exact corner components after deleting indicated ports; six local owner orders and all64 local states, precisely two before residual and zero after; exact family literal complete gluing, unreversed owner equality/degrees, connected dual and link, Euler and strict rational corner max for odd n=1,3,...,31. This supports but does not replace the written all-odd proof by signed reduced cut skeleton and corner connectivity. The mathematical existence conclusion remains written using cited analytic co-volume supplier; no compiler or remote mutation here.
