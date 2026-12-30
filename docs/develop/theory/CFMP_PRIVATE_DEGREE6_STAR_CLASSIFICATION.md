# Exact sufficient classification of private degree-six low stars and four interchangeable actual port gadgets

## Scope and new theorem
This generalizes #1767 connected-high residual low-star theorem beyond its one fixed local archetype, and the actual even-degree high multigraph construction. The input still has a structural form (private degree-six lows), but all possible three-cell literal local shapes within that form are now considered. The result is an exact sufficient finite test accepting 157 of 560 unordered shape triples; 74 of the 157 require the residual-angle argument beyond rank/cross/packet-dominance closure. It is not a necessary classification of geometric realizability: the remaining403 are unresolved by this particular test, and we do not assert every accepted triple is realizable as an actual carrier. We give three NEW exact actual residual-required open-star gadgets, plus the prior shape as a control; they are mutually interchangeable in an all-graph family with actual fullturn ordinary realization. No unrestricted min6 CFMP.

Consider an actual finite closed orientable face-paired ideal triangulation, with unreversed actual edge stars, negative-Euler closed vertex links, and strict fullturn angle allocation. Partition actual owners into highs and private lows. Each low e occurs in precisely three distinct cells, exactly twice in each, and in each such cell BOTH same two distinct high owners A,B are present, no other owner. These three cells are the complete actual e star; such blocks disjoint. Remaining cells are mono high or balanced two-high-only (≥2 occurrences of each high). The graph of high endpoints of low blocks is connected. No universal high owner, no equal degrees or lengths, no global symmetry. Each block's shape triple must be accepted by the exact test in section2, after canonical true vertex reframing of each row, and in any order of the cells.

**Theorem:** every such actual carrier has a unique genuine ordinary fullturn hyperideal metric. Specifically no positive generalized metric with these fullturn targets can contain any flat cell.

## 1. Actual global cap and local angular residual
Actual protected OriginalCosineDeterminantInterface (dev blob5313a9497d36d1cd06d045384b201594656a0f55, earlier checked), previous #1715 selected packet monotonicity, #1701 balanced bichromatic cross-split, #1767 global saturation and Luo–Yang actual positive generalized variational theorem used, with no extra assumed ordinary lengths. Luo–Yang arXiv:1404.5365v2 Thm6.3 (https://arxiv.org/pdf/1404.5365) supplies positive generalized length vector from strict angle allocation, Thm5.1 ordinary curvature injectivity. Actual positive generalized tetrahedra are ordinary or flat with exactly opposite pair π and other four zero; ordinary angles positive and all local vertex sums strictly belowπ.

Each owner has total2π and cap two selected units (actual repeated slots counted). If a high h receives two units, all incident cells flat. Every low block with endpoint h has all3 cells incident, hence all3 flat, total6 units distributed over only three owners A,B,e each cap2. Thus all receive two; by connected high graph every high saturated. Every cell has some high, hence all cells flat. The total angle sum would be 2π per cell, but strict original angle allocation has total strictly less than 2π per cell by summing four local corner budgets and dividing by2. Contradiction, so highs have cap ONE. Any low with two selected units similarly forces all3 cells of its complete star flat, impossible (caps high1+1,low2 give ≤4 units, not6). Thus all lows also cap one.

Mono high cell can never flat by cap1; balanced two-high-only cell has same-owner pair excluded by cap1 and distinct-owner split excluded by actual balanced cross-split theorem. Every high-only cell ordinary. Fix a low block. All of its flat states use each high/low at most one mark, even when other blocks also use marks. This is a necessary local cap without assuming any saturation across a merely projected owner.

If proposed state is nonempty, define k_e∈{0,1} its selected low units, and O its ordinary cells. Required positive low residual is (2−k_e)π on the actual two low slots in each ordinary cell (complete star). An adjacent pair has sum strictly belowπ, an opposite pair sum strictly below2π (two ordinary angles each <π). Hence with capacity c(O)=sum of1 per adjacent pair,2 per opposite pair in O, any feasible state must satisfy
  2−k_e < c(O).
If O empty, residual positive impossible, and the test automatically rejects. This is the exact necessary local single-owner residual capacity criterion for these angular constraints, not claiming geometry sufficiency. Integer capacity comparison is all that is required.

## 2. Finite exact shape test and census
Physical slot order (01,02,03,23,13,12); label A=0, B=1, e=2. A row has exactly two entries2; both0 and1 present. There are binom(6,2)(2^4−2)=210 labelled rows before vertex symmetry. All24 actual vertex permutations S4 act by induced slot permutations. The lexicographic minimum six-digit word in each orbit gives precisely these14 types, indexed0,...,13:
```
0  000122     1  001022     2  001122     3  001220
4  001221     5  002012     6  002112     7  002121
8  011022     9  011122    10  011212    11  012012
12 012112    13  012121
```
Exactly four types 5,6,11,12 have opposite pair of low slots; others adjacent. We do not take arbitrary permutations of the six slots not induced by vertices. Independent frame changes and order of the three cells preserve the local necessary constraints, so unordered type triples with repetition count binom(16,3)=560.

For each triple, execute the same actual prior #1715/#1765 rank/cross/dominance test as follows, not a new fitted classification:
* Enumerate all six weakly respected total orders of the three actual owner coshes (ties broken arbitrarily). Assign rank0,1,2 accordingly. For each cell and each selected opposite slot pair j,j+3, collect ranks in all true frames mapping the pair to slots0,3.
* For frame (r,a,b,o,c,d), the protected numerator N=ab+cd+r(ac+bd)−(r²−1)o is strictly positive if the sorted pair (a,c) or (b,d) rankwise dominates the sorted (r,o), since one product≥ro. Also if the two sorted transverse pairs dominate (r,r),(o,o) in either order then ac+bd≥r²+o²≥2ro. These tests imply no selected π. Reject a proposed selected pair if ANY true frame certifies this.
* Actual selected-packet dominance #1715: increasing the two selected coshes and decreasing all four transverse coshes preserves generalized selected π (denominator-aware monotonic theorem, not assuming cosh lengths ordinary). If any source and target true selected frames have target's selected ranks componentwise ≥ source and target's transverse ranks ≤ source, selected source implies selected target. Include every such implication across the three actual cells and candidate pairs. Rank ties are safe because all comparisons non-strict and actual same-label values equal.
* Enumerate 4^3 states (−1 ordinary, j=0,1,2 selected). Ignore all-ordinary (we seek flat obstruction). Check selected exclusions and dominance implications, and count unit marks of actual owner labels, require each ≤1 by section1. This gives count "before" for each triple. Check the necessary low residual condition 2−k_e<c(O), retain only such states. This gives count "surv".
* Accept a triple iff surv=0 across all six orders. Every candidate flat state was included; all pruning steps necessary for actual geometry. Accepted triples therefore forbid all block flats, while nonaccepted triples are NOT declared feasible.

Exact exhaustive result (companion pure integer JS) is 157 accepted triples, of which83 have before=0 and74 have before>0 and require the final residual test. This is the exact closure of this finite test, not an approximate optimization or list of actual all possible stars. The 403 other triple types survive at least one state and need additional geometry. The theorem uses the accepted set algorithmically, enough to reproduce every decision from these fourteen words. This generalizes the old manually identified type (7,7,12), plus any high-swapped variant automatically (the test is symmetric under relabeling highs). If every block accepted, no block flat, and section1 high-only cells also ordinary. Variational existence and global uniqueness as above.

## 3. Four actual five-cell seed carriers (three new local patterns)
All start with the same two high-only rows (0,1,0,0,1,0) and (1,0,1,0,0,1), and the three low rows given below. The actual face pairing uses record tuple (tetrahedron, omitted vertex; tetrahedron, omitted vertex; vertex permutation mapping first to second). Common first three records:
```
[1,0,0,3,[3,2,0,1]]
[0,0,0,1,[1,2,3,0]]
[1,2,1,3,[1,2,3,0]]
```
All remaining seven are fixed per template as below, not a choice of gluing left to the reader. All maps odd and actual face row labels match. The exact incidence replay verifies all20 faces paired once, three actual owner edge-equivalence classes without endpoint reversal, and one connected vertex link with six link vertices,20 triangles,30 edges, Euler−4. The four seeds all have actual strict equal-share allocation; their exact maximal normalized corner sums respectively 19/24,17/21,13/15,5/6 are verified by integer multiplication in replay. For the graph construction below we supply a uniform strict bound. Their local triple before counts1,2,2,2, all surv0: they genuinely use residual pruning. New first three type triples are neither old (7,7,12) nor its global A/B exchange (2,2,5); actual true-reframe shape words checked in replay. We use these explicit seeds, not claim these are all possible realizable accepted stars.
### Template 0: types 1,1,5, seed degrees 16,8,6
Rows: `010010 / 101001 / 001022 / 001022 / 002012`.
The seven additional face records after the common three are:
```
[0,2,2,1,[2,3,1,0]]
[1,1,3,1,[3,1,2,0]]
[2,0,3,0,[0,1,3,2]]
[2,2,4,0,[3,2,0,1]]
[2,3,3,3,[0,2,1,3]]
[3,2,4,2,[1,0,2,3]]
[4,1,4,3,[1,3,0,2]]
```

### Template 1: types 1,1,12, seed degrees 14,10,6
Rows: `010010 / 101001 / 001022 / 001022 / 012112`.
The seven additional face records after the common three are:
```
[0,2,2,1,[2,3,1,0]]
[1,1,3,1,[3,1,2,0]]
[2,0,3,0,[0,1,3,2]]
[2,2,4,2,[1,0,2,3]]
[2,3,3,3,[0,2,1,3]]
[3,2,4,3,[0,1,3,2]]
[4,0,4,1,[1,3,0,2]]
```

### Template 2: types 5,7,7, seed degrees 14,10,6
Rows: `010010 / 101001 / 002012 / 002121 / 002121`.
The seven additional face records after the common three are:
```
[0,2,3,3,[0,1,3,2]]
[1,1,4,3,[1,3,0,2]]
[2,0,3,1,[1,3,0,2]]
[2,1,2,3,[1,3,0,2]]
[2,2,4,1,[0,2,1,3]]
[3,0,4,0,[0,3,2,1]]
[3,2,4,2,[1,0,2,3]]
```

### Template 3: types 7,7,12, seed degrees 12,12,6
Rows: `010010 / 101001 / 002121 / 002121 / 012112`.
The seven additional face records after the common three are:
```
[0,2,2,3,[0,1,3,2]]
[1,1,3,3,[1,3,0,2]]
[2,0,3,0,[0,3,2,1]]
[2,1,4,2,[0,2,1,3]]
[2,2,3,2,[1,0,2,3]]
[3,1,4,3,[1,3,0,2]]
[4,0,4,1,[1,3,0,2]]
```

## 4. Four open-port types with identical signed strand transport
In each seed remove the second and third common face records (both entirely high-only, no low occurrence): pair (0,0;0,1) and pair(1,2;1,3). Add four cells L_A,R_A,L_B,R_B indexed5,6,7,8, respective rows (A,A,B,B,B,A) twice and (B,B,A,A,A,B) twice. As in previous exact even-graph construction, attach eight literal graft records:
```
(1,2;6,0;[3,2,0,1])
(1,3;5,0;[2,3,1,0])
(5,1;6,1;[2,1,0,3])
(5,2;6,2;[1,0,2,3])
(0,0;7,0;[0,1,3,2])
(0,1;8,0;[1,0,2,3])
(7,1;8,1;[2,1,0,3])
(7,2;8,2;[1,0,2,3]).
```
Each resulting actual nine-tet open group has precisely four unmatched faces, all face3 of the four new cells, the two A-only and two B-only triangle ports. Exact direct DSU on all54 literal edge slots,108 ordered endpoints,36 corners, verifies for EACH of the four templates:
- Every A occurrence lies in one of three open strands, each joining the same literal triangle slot01,02,12 between L_A and R_A. Each same-slot strand reverses the ordered endpoint marking. The strands are distinct and there are exactly six ordered endpoint classes, no internal reversal/extra component.
- Same for B ports. Low occurrences six, one closed unreversed actual circuit with two ordered endpoint classes, untouched by grafts.
- All36 corner occurrences connected. All32 paired faces match literal labels by odd maps, and every remaining face is a designated port.
These are identical signed transport interfaces for all four groups despite unequal internal owner occurrence counts. This is established on actual slot and corner relations, not on nominal labels. The two high degree contributions (including grafts) are respectively (28,20),(26,22),(26,22),(24,24), each exactly seed high counts plus12. Thus interface compatibility does not force equal degrees or identical local shape.

## 5. Infinite arbitrary even-graph mixed template family
Take ANY finite connected loopless multigraph G of positive even degrees, h vertices and m literal graph edges; choose arbitrary orientation per graph edge for naming A,B, and independently any of the four templates for EACH literal edge. Build that actual nine-cell open group with A,B equal to its graph endpoints and fresh private low e for that edge. At each high vertex list its d incident literal edges cyclically, d positive even. Pair right port of each to left port of next, via permutation fixing vertex3 and transposing vertices0,1 except one distinguished record transposes0,2 (index1). All odd, monochrome in that high, uses all ports once. Identical actual signed same-slot transport of section4 makes the global proof independent of template choices:
* One tour through d groups acts on triangle vertex names by a 3-cycle (product of d transpositions, exactly one distinct and d even), so cycles all three unordered slots. Thus concatenated actual high strands form one closed high edge circuit.
* After three tours, vertex names return and 3d endpoint reversals are even, so the circuit is unreversed. Different highs never merge because literal face labels match. All m private low circuits unchanged.
* Each group corner graph connected; port rings connect group components around each high, and graph G connected connects all edge groups. Thus one actual vertex link. Consistently oriented odd face pairings and unreversed edge circles give the connected closed orientable surface link. T=9m tetrahedra, actual owners h+m, link Euler 2(h+m)−2T=2h−16m<0 since m≥h, genus1−h+8m. This is genuine ideal manifold carrier with negative-Euler link, not just formal slot incidence.
* Degree of each high is the sum of its actual template-side contributions, each at least20, with at least2 incident literal graph edges, hence ≥40. Each private low exactly6.
* Equal-share fullturn angles 2π/actual degree give positive exact owner totals. Each corner has at most two low slots (each cell at most two occurrences of its single low), each π/3, high≤π/20. Thus normalized corner sum≤2/3+1/20=43/60<1. With one or no lows only smaller. Strict allocation verified analytically for every graph/template assignment.

Every low block one of four accepted actual triples, high graph G connected; theorem sections1–2 yields genuine unique ordinary fullturn hyperideal metric. In any graph without a vertex incident to all graph edges (e.g. cycles length≥3), no high is universal; each group uses exactly its two endpoint highs. Choose at least one of the new three templates to leave old archetype. Can vary every local star independently, also vary graph, so genuinely infinite mixed family not a single previously known example or relabeling. Any connected loopless underlying graph can of course be doubled to even degrees. This does not claim no other existing condition could certify some of these carriers.

## 6. Exact replay and scope
Companion dec31-cfmp-private-degree6-star-classification-replay.js exhausts all729 six-slot label rows to identify the 210 valid and14 shape orbits, exact all560 triples ×6 orders ×64 states with true24 frames, verifies 157/74 counts. It verifies the four actual seed and open port gadgets, old vs new true-frame IDs, and 93 actual mixed glued controls covering10,440 tetrahedra (cycles3..12, complete odd3/5/7/9, complete bipartite even parts2/4/6), all with zero universal high. Exact four-template 4-cycle control:36 tets, high degrees52,46,48,46, four lows6, one link Euler−56. All integer incidence, endpoint parity, strict allocation checks exact. The finite controls demonstrate literal data and algorithmic classification; the all-graph proof is sections4–5. Only sufficient residual closure, not actual feasibility classification of surviving states or all min6 CFMP.
