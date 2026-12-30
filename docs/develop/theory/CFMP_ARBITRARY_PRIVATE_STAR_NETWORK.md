# Arbitrary-size private-star networks: exact single-flat shape test and mixed-degree branched carriers

## Scope
Follow-up to the 157 of560 degree-six private-star sufficient classification and four literal port templates (CFMP_PRIVATE_DEGREE6_STAR_CLASSIFICATION.md), and earlier connected/even graph construction #1767. We remove BOTH the fixed three-cell size and the two-low-slots-per-cell restriction from the structural local test. All owner incidence remains actual, private star genuinely complete. The new key is global mark caps imply at most one flat in any block regardless its size, so a finite shape-type incidence test replaces exponential state enumeration. It accepts 444 of8436 arbitrary three-cell shape triples, including287 with low degree≥6, and applies to arbitrarily large blocks. We construct literal infinite mixed degree6/unbounded-private-degree families by a different signed voltage lift merging the low circuit across all sheets. The all-high-degree-only cases may already fall under Feng–Lin–Wu min≥7 and are not claimed new discoveries. No unrestricted CFMP.

## 1. General network theorem and single-flat reduction
An actual finite closed orientable face-paired ideal pseudo-triangulation has unreversed edge stars, negative-Euler closed vertex links, and strict fullturn angle allocation. Partition actual edge owners into highs and private lows. Every private low e occurs in a complete star of r_e≥3 distinct cells. All these cells use EXACTLY the three distinct labels A,B,e, with both same high endpoints A,B present in EACH cell; low occurs at least once, at most four slots per cell. Different low-star blocks disjoint; all remaining cells mono high or balanced two-high-only (at least two occurrences of each high). High endpoint graph of blocks connected. This is actual incidence hypothesis, no cover/symmetry assumed.

The prior Luo–Yang arXiv:1404.5365v2 Thm6.3 positive generalized length from strict allocation and Thm5.1 ordinary uniqueness apply (https://arxiv.org/pdf/1404.5365). Actual OriginalCosineDeterminantInterface (dev blob5313a9497d36d1cd06d045384b201594656a0f55), #1715 rank/cross/selected dominance, #1701 balanced cross-split and prior residual fractional matching cone used as established. Every positive generalized cell ordinary or flat with exactly opposite π pair and remaining zero.

If a high has two selected units, all cells at that owner flat. Any incident block of r>3 then gives2r>6 units over exactly three owners, each cap2 from fullturn; impossible. A block of r=3 instead gives exactly6, so both endpoints and low saturated. Propagate through connected high graph; encountering large block contradiction, otherwise every high saturated and every cell flat, contradiction to strict original total angle sum as in #1767. Hence each high cap1. For low e receiving two units, its entire complete star flat, giving≥6 units among A,B,e with caps1,1,2 (total4), impossible. All lows cap1. Every mono or balanced high-only cell ordinary (same-owner selected violates cap1, distinct-owner split impossible by actual cross-split theorem). A block can have at MOST ONE flat cell because two flat cells would give four selected units among three owners each cap1. This holds independently of r_e or multiplicities.

### General exact sufficient star test
For a row with all three labels A=0,B=1,e=2 present, canonical true vertex-frame orbit is smallest lexicographic word over24 actual vertex permutations. There are 540 rows with all3 labels (3^6−3·2^6+3), exactly36 orbit types. Any number r≥3 rows now supports only one-flat candidate states. For each of six weakly respected total orders of the three owner coshes (tie-break arbitrarily), each actual cell and each opposite pair j,j+3, do:
1. Reject same-owner selected pair (cap1); use actual cross-packet rank tests as previous classification (protected N=ab+cd+r(ac+bd)−(r²−1)o positive under transverse pair-product dominance). Collect all true frames of selected pair.
2. Apply exact selected dominance #1715: if any other candidate pair has in some true frame both selected ranks ≥ source and four transverse ranks ≤ source in some source true frame, then source flat forces that pair selected. Reject if ANY such forced pair differs from the source literal pair, whether another pair in same cell (impossible two selected) or different actual cell (at most one flat). No arbitrary permutations or projected owner repetitions. In particular if some other cell has the same labelled shape canonical word as source, flat necessarily transfers there, and source rejected.
3. If still possible, low selected k_e is0 or1. Exact required low residual normalized2−k_e is entirely on other ordinary cells. For an ordinary row t, let L_t be its subset of literal low slots. Define c_t=max( max over three opposite pairs |L_t∩pair|, max over four triangles (|L_t∩triangle|/2) ). This is the prior actual fractional matching support function at indicator of the low owner: vertices of fractional matching K4 polytope are matchings and half triangles, so closed capacity exactly c_t. For strict ordinary angle data the low sum strictly below c_t: all literal angles positive and each corner sum<1, so uniformly scale them slightly upward retaining weak constraints, strictly increasing the positive low sum. Every owner appears, hence positive low sum. Reject if 2−k_e≥sum of c_t over ordinary cells. This necessary test involves only low residual, no assumption angles independently geometrically achieved.

Accept a block if no candidate survives. Every actual flat would induce a tested order and one literal candidate, each rejection necessary, so accepted block entirely ordinary. If all private blocks accepted, global genuine ordinary metric exists uniquely by above variational input. This is an exact mathematical sufficient condition, not a necessary classification of feasibility.

For fixed r it costs only O(r) candidate pairs after finite relation preprocessing (checking against type presence and own multiplicity), not 4^r states. For r≥4 the residual step never excludes further (at least r−1≥3 ordinary cells each c_t≥1, residual≤2). Thus acceptance depends only on whether each of the 36 types is absent, unique or repeated: any repeated type candidate rejected by flat transfer, singleton type candidates tested against all present types with actual multiplicity. The relation is fixed for six orders and 36×3=108 framed candidate types; same-cell different pair is always checked, but source's own identical pair does not cause self-rejection. This finite multiplicity-0/1/≥2 model covers arbitrary r without an unbounded history. In particular every block with ALL its present labelled shape types repeated at least twice automatically accepted (no singleton candidates). This holds for any private low valence and no equality assumptions between distinct owner lengths.

## 2. Exact three-cell census (now arbitrary low cardinalities)
For r=3, all36 orbit types. Enumerated in lex order by the exact companion script; types
```
000012 000112 000122 001002 001012 001021 001022 001112 001120
001121 001122 001220 001221 001222 002012 002111 002112 002121
002122 002221 011012 011022 011112 011122 011211 011212 011222
012012 012022 012112 012121 012122 012212 012221 012222 022122
```
There are8436=binom(38,3) unordered triples with repetitions. Exact all-six-order single-flat test (precompute true frame cross safety and dominance, then necessary residual) accepts444, of which213 need the residual step (had some cap1/cross/dominance candidate prior to capacity). Restrict to minimum low valence≥6: 5096 triples,287 accepted,133 residual-required. Restrict to exactly two low slots in EACH cell: reproduces previous560/157/74 exactly. The precise count by total low valence d, table (all,accepted,residual-required):
```
3   364  12   0
4  1092 121  72
5  1884  24   8
6  2060 173  86
7  1608  32  16
8   906  60  27
9   380  10   2
10  114  10   2
11   24   0   0
12    4   2   0
```
No assertion each accepted triple has actual topological realization. This is exact census of this sufficient test. The previous actual four-template graph families already realize some accepted triples. The new construction below addresses arbitrary larger r, not just more enumerated triples. Exact replay also checks all666 pairs of shape types doubled in 4-cell blocks, no candidates, and old seed replicated n=2..20, no candidates.

## 3. Literal branched lift merging ALL THREE edge circuits
Use original actual five-cell seed face pair records i=0..9 and rows (from earlier even-high graph proof):
```
rows:
010010
101001
122001
110202
211201
pairs:
[1,0,0,3,[3,2,0,1]]
[3,3,4,1,[0,3,2,1]]
[2,3,4,3,[0,2,1,3]]
[0,0,0,1,[1,2,3,0]]
[2,2,4,2,[0,3,2,1]]
[0,2,3,2,[3,1,2,0]]
[1,2,1,3,[1,2,3,0]]
[2,0,1,1,[1,3,0,2]]
[3,0,2,1,[1,3,0,2]]
[4,0,3,1,[1,0,2,3]]
```
Here0=A,1=B,2=e, literal edge order (01,02,03,23,13,12). The earlier cyclic sheet lift shifted high-only record0, leaving low circuits disconnected. NEW lift shifts ONLY record4 (t2 face2 to t4 face2), which actually meets low e. Make n seed sheets, ALL use same A,B,e actual labels within group (in particular one common e, not n low labels). Pair record4 from sheet s to s+1 mod n, others unshifted. Exact base signed literal edge circuit trace for chosen direction has net record4 shifts (+1,+1,−1) on A,B,e respectively; all base circuits unreversed. Verified from literal pairs in companion baseCheck. Thus for EVERY positive integer n (even allowed), the voltage permutation on sheets after one base owner circuit is a single n-cycle, so all high and low occurrences merge into one actual unreversed circuit each, degrees12n,12n,6n. Low no longer splits. This is actual branched circuit lift, not necessarily an unbranched manifold cover.

Open high-only records i3,i6 in sheet0 only. As in prior exact signed cut-skeleton proof, A circuit has two i3 crossings consecutive in full base circuit and one i6 crossing; B has two i6 crossings consecutive and one i3; both repeated crossings unshifted, hence occur consecutively in same sheet0 in the lift. Third cut appears once in sheet0. Low meets neither. Therefore the signed cut-end skeleton exactly matches n=1: paths between cuts project to same base paths with possibly complete unreversed base tours, so same endpoint flag transport. Add four graft cells and eight face records exactly as previous even graph construction:
```
(1,2;R_A,0;[3,2,0,1])
(1,3;L_A,0;[2,3,1,0])
(L_A,1;R_A,1;[2,1,0,3])
(L_A,2;R_A,2;[1,0,2,3])
(0,0;L_B,0;[0,1,3,2])
(0,1;R_B,0;[1,0,2,3])
(L_B,1;R_B,1;[2,1,0,3])
(L_B,2;R_B,2;[1,0,2,3]).
```
Graft rows (A,A,B,B,B,A) for A ports and swapped for B. Each high now exactly three exhaustive same-slot through strands (01,02,12) between its two face3 ports with ordered ends reversed, as checked directly in n=1 openCheck and extended by signed cut skeleton. Low stays one complete unreversed circuit degree6n. Each high group occurrence count12n+12. No repeated projected owner assumption unrelated to actual DSU.

Corner connectivity: deleting record4 in a normal sheet leaves all20 corners connected. In sheet0 deleting4,3,6 leaves big18 and small connected pair {2,5}, indices4t+v. These exact component facts replayed. The shifted record4 connects big corners (source8,9,11; target16,19,17); hence big components of all sheets connected around the cycle. Small component in sheet0 attaches via grafts to big: in the n=1 open group all corners connected, and the record4 connections lie wholly within big, so any path from small to big after graft addition can use grafts and fixed seed links, with no need for the record4 internal big connections (stop on first arrival at big). That same path exists at sheet0 for all n. Every graft component attaches as in n=1, so full open group corners connected. This argument also covers n=1 directly.

## 4. Actual mixed-degree network family
For ANY connected loopless positive-even-degree graph on h vertices, m literal edges, give each literal edge independent n_e≥1, and make corresponding open group above with distinct low owner for EACH graph edge (NOT for each sheet), highs its ordered endpoints. At each graph vertex cyclically pair right port to next left port with odd permutations fixing face3, transposition(01) except one (02). Identical signed strands imply same actual global result as previous even graph construction: product after even degree tour is3-cycle on triangle vertex/slot names, three tours restore ordered endpoints because total strand reversals3d even. Thus exactly one actual closed unreversed high circuit per graph vertex, one actual low circuit per graph edge. Port joins connect all open corner components along connected graph, one closed orientable vertex link. Every face paired once by odd maps, all actual edge owner classes respected. With N=sum n_e:
- T=5N+4m cells, h+m owners, one link Euler2(h+m)−2T=2h−10N−6m<0 (m≥h,N≥m).
- high v degree12 sum_{e incident v}(n_e+1)≥48; low e degree6n_e.
- exact fullturn equal-share angles positive and normalized corner at most 2/3+1/24=17/24<1 (at most two low slots; actual lows degree≥6).
- For n_e=1 the private low has the old complete three-cell accepted block. For n_e≥2, the same private low owner occurs in 3n_e cells, every labelled local shape repeated at least n_e times; hence accepted by section1. All other cells balanced high-only. High graph connected. Therefore unique genuine ordinary fullturn metric.

Choose graph cycle length≥3, at least one n_e=1 and another n_e arbitrarily large. Then min actual owner degree is EXACTLY6, private-low valence unbounded, no universal high, and no reduction to old complete three-cell private low archetype on same actual owners (a merged low appears 3n_e>3 cells; if reclassified high those three-label cells no longer permitted balanced two-high-only cells). This is new mixed degree6/unbounded private-star family; the all n≥2 region has min degree≥12 already covered by known min≥7 literature, not novelty. No claim every prior criterion fails on some examples. 

## 5. Exact companion replays
- experiments/cfmp-arbitrary-private-star-network/shape-replay.js exact single-flat shape relation and all8436 triples, exact count profile above, old560 match, 666 doubled shape pairs and repeated old seed n2..20.
- experiments/cfmp-arbitrary-private-star-network/lift-replay.js actual signed wind, three-cut consecutiveness, exact open strands and corner components, 189 actual glued controls spanning57,386 tetrahedra (cycles3..10, odd complete graphs3/5/7/9, complete bipartite even part sizes2/4/6), all with no universal high, n values1..7 including even. Four-cycle n=(1,2,3,4) exact example T66, high degrees84,60,84,108, private low degrees6,12,18,24, link Euler−116. All integer actual owner/endpoint/corner DSU and strict allocation checks; all-n/all-graph proof separately above. Paper-level proof and exact replay; not a Lean formalization.
