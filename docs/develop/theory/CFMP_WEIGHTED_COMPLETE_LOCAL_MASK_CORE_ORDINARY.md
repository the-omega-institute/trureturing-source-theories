# Complete six-slot angular witness packing table, half-opposite and actual new ten-cell carrier

Scope: follow actual #1861 and #1863, and the new arbitrary-complement Hamiltonian path theorem in #1877. The same local raw geometry, strict target allocation and actual topology hypotheses apply. We complete the angular witness packing problem on every possible literal owner-slot pattern for these inequalities, by adding a HALF-OPPOSITE singleton angle witness, and allow arbitrary fractional rather than only disjoint integral weight combinations. A closed local formula results; every fractional optimum is attained by disjoint witnesses. This strictly enlarges the sufficient global ordinary criterion, including the independent cone target region to 2π+1/500. It is NOT a full physical angle optimization, not general minimum-six CFMP. Actual new 10-tet carrier proves previous path-plus-opposite core fails while complete mask core succeeds. No worldwide novelty claim.

## 1. Half-opposite exact angular witness and fractional certificate

At a maximal high owner h with cosh X, a literal edge slot of h whose opposite slot is ALSO h is a singleton S witness when all four transverse labels high (equivalently all six slots high). The actual high-only opposite derivative proof #1861 and quantitative #1863 apply to EACH of the two angles separately, whether the opposite mate is counted in this witness or used in a different disjoint witness. The angle on the designated singleton exceeds π/4 at X≥sqrt(3), π/6 at X≥27/20, and π/4+δ at X≥1731/1000 with δ=1/1250. Do not count the mate's angle a second time; only one slot assigned to S.

For six-guard theorem scale angle budget by π/12 rather than π/6 and double the old weights. Witness types triangle/star T, arbitrary-high-complement path P, high-only four-cycle C, high-only opposite pair O, half-opposite singleton S have weights (8,8,12,6,3), threshold24. Each high witness at maximal high satisfies strict lower angle contribution >we·π/12 under same low-threshold hypotheses as before. For quantitative cone targets the existing T/P floor is 2π/3+δ, C π+4δ, O π/2+2δ, S π/4+δ, hence each >we·(π/12+δ/8). A weight≥24 forces total>2π+3δ>2π+1/500. Five-guard version instead use weights (3,3,4,2,1), threshold12, angular unit π/6. All guard arguments and global product obstruction remain unchanged.

A cell's set of eligible witnesses consists of designated slot subsets M_e of the h slots. For any nonnegative real coefficients λ_e with Σ_{e:slot∈M_e} λ_e≤1 for EACH literal slot, the sum of actual angles over h slots dominates Σ λ_e Σ_{M_e} angles, by nonnegativity and slot capacity1. Thus total fractional weight is a certified angular floor, strictly if any λ_e positive and the per-witness inequalities are strict. This is a finite packing LP with ≤6 capacity rows. Any nonnegative assignment of prices d_i to h slots satisfying Σ_{i∈M_e}d_i≥we for each available witness proves every fractional weight≤Σd_i directly by multiplication/ summation; no abstract solver theorem needed. The actual global criterion uses maximum local weight, sums per high and same low singleton guard test. Eligibility remains monotone as high set enlarged, so greatest-core peeling exact for this sufficient method.

## 2. Complete local closed table (all 64 slot masks)

Write n=number h slots. If all six labels high:
- n=0,1: weights0 both.
- n=2 adjacent: weights0 both; opposite: (6,2) [six/five guard].
- n=3 ANY shape: (8,3), since every three-edge K4 subgraph is triangle, star or Hamiltonian path.
- n=4 cycle: (12,4); other four-edge shape, triangle with tail (paw = complement of adjacent pair): (11,4).
- n=5: (14,5).
- n=6: (18,6).
These are EXACT OPTIMA over all fractional combinations of the specified witnesses, not merely lower bounds. Every value attained by disjoint witness packing.

Proof. For 2 opposite use O; all others before n3 empty. n3 choose T/P. For six-guard upper prices: triple triangle/star only its single triple witness, put all price8 on one slot; triple path has one opposite pair price3 each and middle unpaired price2. Four-cycle and monochrome choose slot-price3 each, which dominates every witness weight per slot. Attain via C or disjoint O pairs. Paw has exactly one opposite pair (the h edge at tail is opposite one triangle edge) and two unpaired slots. Assign price3 to each of the paired slots and 5/2 to each unpaired slot, sum11. Each triple contains at least one paired slot, so price≥8; O and S exact; no available C. Attain with its triangle T and the leftover tail S (mate in T but S only counts the tail angle). n5 has exactly two opposite pairs and one unmatched slot; assign price3 at four paired slots and2 at unmatched, sum14, every triple has price≥8 and C uses only complete opposite pairs (cycle4), so price≥12; O/S exact. Attain with one path P on one complete opposite pair plus unmatched slot (any such triple is path because it includes opposite pair and third edge connects the endpoints), and remaining opposite pair O; disjoint. Upper prices for five-guard n≥3 uniformly1 per slot, dominate every witness. For paw attain T+S, cycle4 C, n5 P+O, n6 disjoint O3. The cases n≤2 directly as above. This gives complete optimal table, including leading high-only cell arbitrary ownership of all non-h slots.

If there is any LOW slot in the cell, only T options are eligible. Value (8,3) if h mask contains at least one triangle/star, otherwise0. Such masks have n≤5. For n3 only one T possible; n4 paw has two T sharing the two unpaired slots, cycle none; n5 all possible T contain the slot opposite the unique missing h slot, since every triangle/star selects exactly one of each opposite pair. Hence there is ALWAYS one common slot of all eligible T. Assign all price8/3 (respectively) to that slot for the upper bound, attain by one T. This proves all cases without enumeration assumptions. In particular allowing fractional packing introduces no further improvement beyond the stated disjoint packing, and no subset of the given witness family can beat the closed form.

## 3. Actual distinct ten-tetrahedron witness

Literal physical slots (01,02,03,23,13,12), rows:
```
[0,1,1,0,0,0]
[1,0,0,1,1,1]
[0,0,1,1,1,0]
[0,1,1,0,1,1]
[2,1,1,0,1,0]
[2,1,0,0,1,1]
[2,0,0,1,1,1]
[2,0,1,1,0,1]
[2,1,1,1,1,0]
[2,1,1,1,0,1]
```
Face records literal (tet,face,tet,face,p):
```
[4,2,5,3,[0,1,3,2]]
[5,2,6,3,[0,1,3,2]]
[6,2,7,3,[0,1,3,2]]
[7,2,8,3,[0,1,3,2]]
[8,2,9,3,[0,1,3,2]]
[9,2,4,3,[0,1,3,2]]
[9,1,6,0,[3,0,1,2]]
[8,1,1,0,[1,0,2,3]]
[2,3,0,0,[1,2,3,0]]
[9,0,4,1,[1,3,0,2]]
[8,0,1,2,[2,0,3,1]]
[7,1,3,1,[3,1,2,0]]
[7,0,5,0,[0,2,1,3]]
[3,3,3,0,[2,3,1,0]]
[3,2,2,1,[0,2,1,3]]
[2,2,0,1,[2,3,1,0]]
[2,0,1,3,[3,2,0,1]]
[6,1,0,2,[1,2,3,0]]
[5,1,4,0,[3,0,1,2]]
[1,1,0,3,[1,3,0,2]]
```
All twenty maps odd, each forty faces paired once, actual labels preserved, dual connected. First six records glue a genuine six-cell low star around edge01 with p=(23), unreversed. Exact independent edge/end DSU checks all60 literal edge occurrences: exactly three roots of degrees (21,33,6), six directed endpoint components, two distinct per root, forty vertex corners one connected class. Thus one closed orientable link χ=2·3−2·10=−14, min degree6. Actual singleton guards low2 exactly six. Strict independent target allocation follows equal-share at every corner, at most one low slot and other highs of degree≥21, normalized sum <(2+1/1500)(1/6+2/21)<1 at all τ in full positive box (π>3).

For high set {0,1}, no T at owner0 in any guard. The four high-only rows give owner0 paw4, adjacent pair, triangle3, opposite pair. Its exact old best disjoint weights (in π/12 units) are 8+0+8+6=22<24 even with arbitrary P allowed; every old valid high set must exclude low2 (one occurrence per cell, no old or new witness), so no qualifying partition by monotone deletion. New mask table gives total 11+0+8+6=25≥24. Owner1 old/new totals52/55, already above threshold. All eight masks exact original/extended checks respectively no valid partition and unique mask3. Thus new geometric ordinary existence applies every positive prescribed target≤2π+1/500, including fullturn. This is a genuine new literal carrier outside immediate preceding weighted-disjoint criterion, not an inference about all other historical sufficient tests.

Hosted exact replay `experiments/cfmp-weighted-complete-local-mask-core/replay.js` checks all 254 possible local mask/high-status/weight cases (all64 masks×two flags×two weights, impossible all-h mask with low flag excluded), computes exact disjoint integral optimum and a dual slot-price assignment at each (denominator2), verifies every witness inequality and equality of objective; exact topology, owner incidence/end and corner counts, old/new all8 masks and weights. Actual PASS local254, tets10, degrees21/33/6, Euler−14, old[] new[3], before22/52 after25/55. The symbolic geometric lower bounds and local table proof above are universal; replay exact topology and combinatorial arithmetic. Independent symbolic math audit and untouched replay passed.
