# Actual hyperideal fullturn realization on arbitrary finite even-valent high-owner graphs

## Scope and theorem
This is a direct structural realization extension of the connected-high residual low-star theorem #1767/#4370 and its specific two-port spoke family. The theorem there applies to an actual carrier partitioned into private complete low stars of three tetrahedra, each involving two distinct high endpoint owners and one private low, together with mono or balanced bichromatic high-only cells. Connected high endpoint graph and strict fullturn allocation imply genuine ordinary existence and uniqueness, using actual global saturation and the exact finite local residual block lemma. We now realize **any connected finite loopless multigraph of positive EVEN degrees** as such a high graph, with arbitrary positive odd multiplicities n_e on its edges. Multiplicity means the corresponding graph edge supplies n_e parallel low-star blocks. No universal high owner is required.

In particular every ordinary simple cycle of length at least three, every complete graph on an odd number ≥3 of vertices, and every complete bipartite graph with two positive even part sizes yields actual carriers with no universal high owner (a vertex is universal here only if incident to every graph edge, not if adjacent to every graph vertex). The family satisfies the analogous hypotheses of #1767 as an actual glued carrier, not merely formal row labels. No unrestricted min-six conjecture claimed.

Let graph vertex set H, |H|=h, literal graph edge multiset E, |E|=m≥1. Connectedness and positive even degree imply every vertex has degree≥2. Fix an arbitrary orientation/order of each edge, just to name its two endpoints A_e,B_e. Give it an odd positive integer n_e; put N=sum n_e. The resulting carrier has:
* T=5N+4m actual tetrahedra;
* h actual high owners, precisely one per graph vertex;
* N distinct private low owners of valence six, n_e for each edge;
* high owner at v of degree D_v=12 sum_{e incident v}(n_e+1), at least48 (parallel edges counted literally);
* one connected orientable closed truncated vertex link, Euler characteristic 2h−8N−8m<0, genus 1−h+4N+4m;
* strict fullturn allocation with every normalized corner sum ≤17/24 (2/3+1/24), genuine ordinary metric unique by #1767.

If G has no vertex incident to every edge, then no actual high owner occurs in every cell. Indeed each group has precisely its two graph endpoint highs in every local row and no other highs, and all groups nonempty. The low owners occur only in their private three-cell stars. Thus this realization genuinely leaves the earlier universal-high setting. Unequal odd n_e are allowed. For a cycle one may choose n_i=3^i, giving distinct adjacent sums and hence pairwise distinct high degrees (even for the wrap pair); an equitable quotient preserving actual degree and fullturn target cannot amalgamate distinct highs. This is not a claim that every unrelated sufficient criterion fails.

## 1. Literal seed and double graft
Use local physical edge order (01,02,03,23,13,12). The five seed rows in A,B,e labels are
```
(A,B,A,A,B,A)
(B,A,B,A,A,B)
(B,e,e,A,A,B)
(B,B,A,e,A,e)
(e,B,B,e,A,B).
```
Face pair records indexed0..9, each (tetrahedron, omitted vertex; other tetrahedron, omitted vertex; vertex permutation), are:
```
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
For graph edge e make n=n_e seed sheets. Within the group high labels are A_e,B_e, low labels distinct per sheet and group. Pair record0 across sheet s to sheet s+1 mod n as in #1767; every other pair within sheet. Open precisely record3 and record6 in sheet0; their face labels A,A,B and A,B,B, respectively.

Add four actual high-only tetrahedra named L_A,R_A,L_B,R_B (for n=1 indexed5,6,7,8). Rows for A ports are (A,A,B,B,B,A), and B ports (B,B,A,A,A,B). In each tetrahedron the triangle012 (face3) is monochromatic in the corresponding port high. Pair the remaining faces with these eight exact records, with 0,1 referring to sheet0:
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
All maps are odd permutations with correct omitted vertex and actual owner match. Four open faces remain, the two A-only and the two B-only triangles. The low-star pairings are not touched. Both pairs of grafts are balanced 3+3 high-only rows.

## 2. Exact open-gadget transport for all odd n
For n=1 the companion replay openCheck computes actual unordered edge-occurrence equivalence, ordered edge-end equivalence, and corner equivalence from the literal records. It proves:
1. For each X=A,B, all X occurrences consist of exactly three open strands, each connecting the same literal slot 01,02,12 from L_X face3 to R_X face3. At each strand the endpoint transport reverses the ordered endpoints relative to the same literal slot. These three strands exhaust the X occurrences and each has two distinct endpoint classes; thus there is no internal reversal or additional closed X component.
2. The low owner has one closed edge circuit and exactly two distinct endpoint classes.
3. All 36 corner occurrences are connected before joining the four ports.

For all odd n≥1 the signed cut-end skeleton is the same as n=1, exactly as in #1765. Here are the finite facts and details to avoid any inference from sample n. The seed edge-occurrence circuits are single unreversed cycles of length12,12,6. Their directed windings through record0 have absolute values2,1,0 respectively; low does not meet records3,6. Along the A circuit the two record3 crossings and one record6 crossing have the repeated crossings consecutive in the full literal circuit; along B the two record6 and one record3 crossings likewise. These are checked directly from the primitive records by replay baseCheck. Shift record0 by +1; gcd(n,2)=gcd(n,1)=1 implies each high is one lifted cycle (degree12n), every whole base tour unreversed in endpoint transport. Low circuits remain separate. Cut records3 and6 in sheet0 only. The two repeated cut crossings are consecutive unshifted steps, so the two cuts in sheet0 appear consecutively in the same cyclic order. The third cut occurs once in the sheet0 lifted cycle; hence the three-cut cyclic order and directed cut ports are exactly those of the base. Paths between the three cuts project to the original paths with possibly extra complete base circuits, each of which returns endpoint flags unchanged. Therefore the signed cut-end path matching is exactly the original. Reattaching the eight fixed graft records gives the same three signed open strands for A and for B as n=1, now with total 12n+12 occurrences per high (both pairs of grafts add six of each). No hidden additional components, since all pre-cut occurrences lie in the three known strands after opening the cycle, and every new graft slot was checked in n=1. Every low remains its own unreversed degree-six circuit.

Corner connectivity: for n=1 directly verified openCheck. For n>1, in sheet0 deleting records0,3,6 leaves one big component of 18 corners and singletons at indices2,5 (index4t+v). In every other sheet deleting only record0 leaves one connected 20-corner component. Shifted record0 joins source corner5 to target2, source6 to target0, source7 to target1. Thus big components around all sheets connected by the latter two joins, and sheet0 singleton5 joins sheet1 big, sheet0 singleton2 joins sheet n−1 big. Before grafts the seed corners of all sheets already connected. Every graft corner component attaches to these seed corners as seen in n=1 openCheck: any corner path there that meets seed corners for the first time consists only of graft-graft and graft-seed records, identical for all n. Hence all corners in each open group connected.

## 3. Glue independently at EVERY high vertex of the graph
For high graph vertex v list its d=d(v) distinct incident literal edges cyclically in any order. Each contributes its own v-port pair L_{v,i},R_{v,i}; d positive even. Close R_{v,i} face3 to L_{v,i+1 mod d} face3 with permutation fixing3 and transposing triangle vertices0,1, except i=1 where it transposes0,2. These maps are odd, match monochromatic v faces, and use every open face once. This construction is independent across high vertices because their open ports are distinct actual faces; no identification of other labels is made.

Follow an unordered edge slot around this ring. Within each group the same slot persists between L and R, so after one whole ring tour the slot permutation is induced by the product of the chosen vertex transpositions. With d even and just one exceptional transposition at index1, it has the cycle type of product of two distinct transpositions (the remaining d−2 identical transpositions cancel in consecutive pairs); thus a three-cycle on triangle vertices, and a three-cycle on its unordered edge slots. Consequently all three open strands from all d incident groups form ONE actual closed edge circuit for v. Transport ordered endpoints around three full tours: three-cycle of vertex names cubed is identity, and the accumulated strand reversals count 3d, even. Thus no endpoint reversal. This explicitly constructs one unoriented edge orbit and two ordered-end orbits per high owner. Distinct vertex rings cannot merge owners because each glued face is monochromatic in precisely its designated high and interior pairings preserve actual row labels. No low is involved in these joins.

Each graph-edge group has a connected corner component. For each high v its ring of port gluings connects the corner components of all groups incident to v. The graph is connected, so its graph of incidences between edge groups and high vertices is connected; all edge groups joined by these port adjacencies. Hence every corner of the full ideal triangulation lies in one component. All tetrahedron faces paired once by odd permutations, preserving orientation in the usual consistently oriented-tetrahedra convention. Unreversed edge circuits guarantee closed surface links (the truncated triangles' sides pair, and neighborhoods of their link vertices are circles from the actual edge circuits). Thus the single link is connected orientable closed surface. It has 4T triangles and 6T edges, and exactly twice the number of actual owners in vertices because each actual edge has two distinct endpoint orbits. Euler characteristic as stated. Negativity follows from positive even graph degrees: 2m=sum d(v)≥2h, so m≥h and N≥m, giving 2h−8N−8m<0. This is a genuine topological carrier in the hypotheses of #1767, not a nonembedded formal angle packet.

## 4. Strict allocation and ordinary realization
There are N low stars (the private low e in the three seed cells of each sheet, exactly six occurrences), and every such star has the same actual two endpoint highs as its graph edge. All remaining cells are balanced bichromatic high-only (the two seed cells per sheet and four graft cells per group). The low-star block endpoint graph therefore is exactly the original connected graph with each literal edge repeated n_e times; still connected. Each actual high v has total occurrence count D_v=12 sum_{e incident v}(n_e+1). Every incident group contributes 12n_e from its seed and twelve from its four grafts. Hence D_v≥48 since n_e≥1 and degree≥2.

Give each actual owner j angle/pi=2/D_j at every occurrence. Its total is2, exact. Values strictly positive. Each low occurrence is1/3, each high≤1/24. There are at most two low occurrences at any corner (only one low owner per low-containing tetrahedron, exactly two slots), so every local strict corner sum≤2/3+1/24=17/24<1. This verifies the required strict fullturn allocation with a uniform strict margin. Then connected-high residual theorem #1767 yields a genuine ordinary fullturn hyperideal metric, unique as previously proved. No metric compatibility is simply assumed from angle allocations; the actual generalized minimizer plus flat exclusion does the work.

## 5. Exact replay and scope
Companion dec31-cfmp-even-high-graph-realization-replay.js uses exact integer incidence/DSU and BigInt strict allocation. It checks both open port sets and signed through-strands, base winding and consecutive cut flags, corner component facts, and 189 actual glued controls spanning 93,226 tetrahedra across cycles length3..10, complete graphs of odd orders3,5,7,9, complete bipartite graphs with both parts in {2,4,6}, varying odd n_e. Every panel has explicitly zero universally occurring highs, actual single link, correct owner orbit and degree, and unreversed endpoint. Example cycle length4 with n=(1,3,5,7): 96 tetrahedra, high degrees120,72,120,168, sixteen private low degrees6, link Euler−152, no universal high. All signs and strict corners checked on literal paired faces. These finite controls are not the all-parameter proof; sections2–4 establish that independently. This is a realization family for all finite connected positive-even-degree high multigraphs, not a necessity restriction on which other high graphs or general CFMP carriers admit ordinary metrics.
