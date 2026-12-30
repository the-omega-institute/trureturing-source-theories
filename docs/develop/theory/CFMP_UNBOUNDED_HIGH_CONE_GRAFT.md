# Arbitrarily high independent cone targets via repeated ordinary triangle-star grafts

## Scope and new theorem
Follow-up to #1767 connected high network, #1783 nonuniform high≤2π region (low targets up to 2π+2 arccos(1/5)), and exact actual even-valent network construction (double graft). We now allow high targets above 2π, with no global cap on the number of high selected π slots; the permitted high ceiling grows linearly with the number of actual protected ordinary grafts. In particular explicit carriers exist with arbitrarily large independent high cone-target boxes, even when no high owner occurs in every cell. This is a genuine scoped cone-metric existence theorem, not general CFMP, not a claim smooth manifold when cone angles≠2π.

Use the same actual carrier hypotheses and rows as #1767: a closed finite face-paired ideal pseudo-triangulation, unreversed edge stars, negative-Euler orientable vertex links. Partition owners into highs and private lows. Each private low e has exactly its three-cell complete star with rows in literal (01,02,03,23,13,12) order, up to independent true vertex reframing and consistent blockwise exchange:
```
(B,e,e,A,A,B)
(B,B,A,e,A,e)
(e,B,B,e,A,B).
```
All other cells mono high or balanced two-high-only. Call an unordered high pair {A,B} relevant if it appears in any of these low blocks OR any balanced high-only cell. Assume that for each relevant pair, and separately each of its endpoints h, there exist at least q distinct actual high-only tetrahedra having h on the three edges of one original vertex-complementary triangle and the other high g on the three edges meeting that vertex; these are the actual triangle-star grafts. Here q≥1 arbitrary integer, all counted as actual distinct tetrahedra, not projected labels or repeated slots. They may also belong to the other high-only cells above. In the even-network family each literal graph edge group supplies two such grafts for each high; repeated parallel groups add genuinely distinct cells. Connectivity assumed as before but the proof below needs no high-saturation propagation.

Put θ=arccos(1/5). Arbitrarily prescribe targets
```
0 < k_h ≤ (2+3q/4)π                        each high h
0 < k_e ≤ 2π+2θ                           each private low e
if k_e < 2π: at least one endpoint h has k_h≤π.
```
Assume a strict positive angle allocation with these exact owner totals. Then a unique genuine ordinary hyperideal metric with these prescribed cone angles exists. All choices within the box k_e∈[2π,2π+2θ] entirely independent; the endpoint condition permits further low targets below2π.

One may replace uniform q by counts q_{h,g} of actual distinct h-triangle grafts for each relevant pair, requiring k_h≤(2+3q_{h,g}/4)π for all relevant g at h. Proof uses only the specific pair of a hypothetical flat obstruction. Uniform q is convenient and explicit.

## 1. Actual source and variational input
Protected source OriginalCosineDeterminantInterface dev blob5313a9497d36d1cd06d045384b201594656a0f55 (fresh actual read in prior nonuniform proof); local raw formula
```
N(r,a,b,o,c,d) = ab+cd+r(ac+bd)−(r²−1)o,
D1(r,a,d)=r²+a²+d²+2rad−1,
D2(r,b,c)=r²+b²+c²+2rbc−1.
```
All coshes >1 for positive edge lengths; denominator sqrt(D1 D2)>0. Genuine generalized flat selected π implies N≤−sqrt(D1D2)<0. Positive generalized cell is either ordinary (six positive angles, strict vertex sums) or such flat with an opposite π pair and all others zero. No ideal-zero length limit assumed.

As verified in #1783, Luo–Yang arXiv:1404.5365v2 (https://arxiv.org/pdf/1404.5365), §2.1 and Def6.1 actually allow arbitrary prescribed cone angles on closed face-paired pseudo-triangulations when strict allocation is nonempty. Theorem6.3(a,c) gives a positive generalized length vector l∈R_{>0}^E attaining those targets; no requirement k≤2π. Generalized classification in §4. Theorem5.1 actual ordinary curvature map injective also without k≤2π. Thus to prove existence and uniqueness it suffices to exclude every flat cell of such a positive generalized metric. Literal owner multiplicity counted throughout.

## 2. Ordinary protection and quantitative graft residual
Write x=cosh l_h, y=cosh l_g. True frame of h-triangle graft is row (x,x,y,y,y,x), triangle edges 01,02,12. A triangle-edge target raw frame has r=x, a=x,b=y,o=y,c=y,d=x. Hence
```
N=(x+1)^2 y,
D1=(x+1)^2(2x−1),
D2=(x+1)(x−1+2y²).
```
A star-edge frame (r,a,b,o,c,d)=(y,x,x,x,y,y) has N=x²+y²+xy²+x>0. These two classes exhaust six edges by actual vertex permutations among the triangle's vertices fixing the apex. Both N strictly positive for every x,y>1, so no edge can be selected π. By actual positive generalized classification this graft is ORDINARY regardless of all other cells or angle totals. (Also follows from balanced bichromatic prior theorem, but this explicit numerator proof is independent.)

By triangle vertex symmetry all three h-dihedral angles equal α. For x>2,
```
cos² α = y²(x+1)/[(2x−1)(x−1+2y²)]
       < (x+1)/(2(2x−1))
       < 1/2.
```
Here cosα>0 from N>0, so α>π/4 strictly. Thus q distinct h-triangle grafts of that same pair contain 3q actual ordinary h slots contributing strictly more than 3qπ/4 to the total k_h. They are distinct ordinary slots even if some projected owner labels or shapes repeat.

Key obstruction: if a hypothetical configuration has a relevant pair {h,g} with h length cosh>2 and at least TWO selected π occurrences at h anywhere in the whole carrier, then k_h>2π+3qπ/4, contradiction. Any further selected units and additional ordinary angles only improve the lower bound. No global integer cap at h assumed. Call this the graft residual obstruction.

Useful elementary selected bound: if both selected coshes r,o≤2, then even with arbitrary transverse coshes a,b,c,d>1,
```
N > 2+2r−2(r²−1) = 2(r+1)(2−r) ≥0.
```
Thus any selected flat opposite pair must have at least one selected cosh>2. This is not a condition on all transverse lengths.

## 3. All high-only cells ordinary
Mono high cannot be flat (for instance all equal x gives N>0 by numerator). In any balanced bichromatic high-only row a distinct-high selected pair is impossible by the established actual balanced cross-split theorem #1701/#1767 (equivalently rank/cross test prior). A same-high selected pair has two selected units on h and forces x>2 by elementary selected bound. Its relevant pair has q h-triangle grafts; contradiction by graft residual. Every high-only cell ordinary. This reasoning does not assume a high cap, and no graft ordinary premise is circular (section2 established directly).

## 4. Exact unrestricted-high local enumeration
All low targets ≤2π+2θ<3π, so low selected integer unit count≤2. Put NO caps at either high. The exact original local rank, true-frame cross pruning and monotone selected-packet dominance tests of #1715/#1765 apply without any angle-target premise. Enumerate all six weakly respected total orders of A,B,e lengths, all24 true vertex permutations, all64 states in three actual cells (−1 ordinary or j=0,1,2 selected slots j,j+3). Only cap low2. Exactly sixteen nonempty states remain:
```
order (A,B,e)    state              selected counts (A,B,e)
012              (-1,-1,0)         (0,0,2)
012              (2,0,-1)          (0,2,2)
021              (-1,-1,2)         (0,2,0)
021              (2,0,-1)          (0,2,2)
021              (2,0,2)           (0,4,2)
102              (-1,-1,0)         (0,0,2)
120              (-1,-1,0)         (0,0,2)
120              (-1,-1,1)         (1,1,0)
120              (1,2,-1)          (2,0,2)
120              (1,2,1)           (3,1,2)
201              (-1,-1,2)         (0,2,0)
201              (0,1,-1)          (2,2,0)
201              (0,1,2)           (2,4,0)
210              (-1,-1,1)         (1,1,0)
210              (0,1,-1)          (2,2,0)
210              (0,1,1)           (3,3,0).
```
Counts by order (2,3,1,4,3,3). Here order digits are label sequence from smallest to largest, allowing actual equal lengths with arbitrary tie breaking. If one imposes formal high caps2, exactly12 states remain (2,2,1,3,2,2); caps3, exactly14 (2,2,1,4,2,3); but our theorem does NOT impose either, using all sixteen. The prior cap1 five states are precisely three low-low third-cell states and two high-high third-cell states. All eleven extra states have one of these four actual witnesses, checked in replay.

Write x=cosh l_A, y=cosh l_B, z=cosh l_e.
* Three states have first cell j=2 (selected low 03 and B12), with B count≥2. In true frame targeting B12, p=[1,2,0,3], frame (r,a,b,o,c,d)=(y,y,x,z,x,z). Hence N=(y+1)[xy+z(x−y+1)]<0 implies x−y+1<0, so y>x+1>2. Graft residual at B excludes.
* Two states have first cell j=1 (selected low 02 and A13), A count≥2. True frame p=[1,3,0,2] targeting A13 has (x,y,y,z,x,z). Thus N=y²+x²y+z(x+xy−x²+1)<0 forces x²>x+xy+1, hence x>y+1>2. Graft residual at A excludes.
* Four states have first cell j=0 (selected B01 and A23), A and B both count≥2. Elementary selected bound implies x>2 or y>2, graft residual at whichever exceeds2 excludes.
* Two states have first two ordinary and third j=2 (two B opposite slots), B count2; selected bound y>2, graft residual excludes.
These are genuine literal slot witnesses, not just sorted-length assumptions. They exhaust all eleven non-old states, including both high-count4 states and both high-count3 states. No global high saturation or fullturn equality used.

## 5. Remaining five states and permitted low targets
After section4 every low block either all ordinary, or one of the old five states of #1783 with first two ordinary and only third selected. In particular every high incident to a low block has ordinary incidence there (both first cells). If k_h≤π it cannot receive even one π selected anywhere, because either k_h<π or exactly π and the positive ordinary incidence would make total strictly larger. For high with no incident block, every incident high-only cell ordinary by section3 anyway.

For high-high third-cell selection (two old states), low count0. If k_e≥2π, its only possible residual occurs on adjacent two low edges at original vertex0 of first ordinary cell and vertex2 of second. Each pair sum strictly belowπ, total below2π, contradiction. If k_e<2π, the stated endpoint condition gives at least one high h with target≤π, so that selected high-high pair impossible by prior paragraph.

For low-low third-cell selection (three old states), low count2. If k_e<2π impossible directly. Otherwise #1783 established exact residual >2θ, where θ=arccos(1/5): third r=o=z numerator N=(1+z)y(x+y)−z(z²−1)<0 gives z>y, x<z(z−1)−1. In first ordinary cell at vertex0, truncation side L opposite high angle γ has cosh L=(x+z²)/(z²−1)<2; one low opposite side longer because replacing incident z by y decreases cosh length argument and increases side, so γ≤S=α+β of the two low angles. If S≤θ, hyperbolic cosine law for angles gives cosh L=1+(cosγ+cos S)/(sinα sinβ)≥1+4 cos S/(1−cos S)≥2, contradiction. Second ordinary cell is true-reframed first by p=[1,2,0,3] and low incident corner2 maps to0. Total residual >2θ, contradicting k_e−2π≤2θ. This repeats the actual metric lower bound, not merely angular matching feasibility. Thus all cells ordinary, and section1 establishes claimed unique metric for all targets.

## 6. Actual graph constructions and strict positive allocations
Use exact previous even-degree multigraph double-port realization, with each literal graph edge group having odd n_e≥1 sheets and four graft tetrahedra, two distinct h triangles for EACH endpoint h. High degree D_v=12 sum_{e incident v}(n_e+1), low degree6. Actual topology (one negative-Euler link, unreversed actual owner circuits, balanced glue) already proved by signed port skeleton and cyclic even vertex rings. Every relevant pair is an actual graph edge pair, and no others appear in rows.

For any such family q=2 gives high targets 0<k_h≤7π/2 inclusive, with low targets in [2π,2π+2θ] (or weak-low extension). Automatic strict allocation for full sharper low endpoint if every n_e≥3: every high degree≥96, so equal per-occurrence normalized high angle≤7/192. As in #1783, θ<7π/16 (cos(7π/16)=sin(π/16)<1/5), so normalized low angle <23/48. Each actual corner has at most two low occurrences. Thus corner sum <2(23/48)+7/192=191/192<1 when two lows; otherwise even smaller. For arbitrary n_e≥1 (D_H≥48), guaranteed simpler rational box k_L≤11π/4, with normalized corner max≤2(11/24)+7/96=95/96<1. Either allocation freely varies each owner target independently, since each literal occurrence receives its owner's target divided by its actual degree.

Unbounded ceiling construction: starting from ANY finite connected loopless graph with at least one edge (parallel originals allowed), replace each literal edge by p distinct parallel copies for even integer p≥2. This is a connected positive-even-degree multigraph. Choose arbitrary odd n_e≥5 on all groups. Then q=2p (at least p groups per relevant unordered pair, each two actual h triangle cells), and every high degree D_h≥72p because at least p groups with n_e+1≥6 meet each high. Prescribe 0<k_h≤(2+3p/2)π, together with the full sharper low region. Each normalized high angle under equal allocation is ≤(2+3p/2)/(72p)≤5/144<1/24. Thus with two low occurrences <23/48 each, corner sum strictly below1. All other corners smaller. These are actual independently variable high cone-target boxes with NO finite high ceiling independent of p. On any underlying graph without a vertex incident to every edge (cycles length≥3, complete odd graphs, etc) no high owner is universal; doubling/multiplying preserves that fact. No inference every arbitrary triangulation or fixed carrier permits unbounded k_h; valence grows as actual p grows.

## 7. Exact replay
Companion dec31-cfmp-unbounded-high-cone-graft-replay.js checks full local 16-state enumeration with low cap2 only, exact cap2/3/1 subsets, all eleven witness class counts (3,2,4,2), actual frame permutations, and 59,319 integer cosh triples testing literal mixed numerator identities and lower bound for all 10,435 negative-B and 10,317 negative-A cases. Checks 6,241 exact integer graft star/triangle identities and 6,162 triangle cos²<1/2 inequalities, and450 exact allocation panels. The actual even-graph topology has separate prior complete all-n proof and 189 literal incidence replays. Analytical identities above establish all positive real coshes and arbitrary integer q,p, not finite-size approximations. This result is new target-region amplification on this actual carrier class, not a maximality claim or unrestricted CFMP.
