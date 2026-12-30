# Actual maximal six-distinct-owner cells in complete mixed high hypergraphs at min6

## Scope
Previous mixed 2/3/4-high hypergraph construction gives actual cells of five distinct owner labels (four highs+one private low). Here a NEW twelve-sheet signed voltage splits the private low circuit into TWO overlapping actual low owners while retaining FOUR actual high ports. Its mixed cells have ALL SIX literal edges assigned DISTINCT actual owner labels, the maximum mathematically possible per tetrahedron. This is achieved using four highs and two private lows, NOT five highs, and does not resolve five-high port feasibility. The group is literally interchangeable with old pair/triple groups, yielding actual ordinary min6 families with maximal per-cell owner diversity and complete mixed high hypergraphs. Pure large-group cases min≥7 credited to existing literature; new min6 assertion uses pair groups with actual low degree6. No unrestricted CFMP.

Prior structural saturation-capacity hypernetwork theorem and extension to repeated high-only shapes used unchanged (CFMP_OVERLAPPING_LOW_SATURATION_HYPERNETWORK.md (#1818) and mixed2/3/4-high proofs). Actual frame shape multiplicities now permit six distinct labels within a low block; no artificial equal length constraints.

## 1. Actual open group with four highs and two private lows
Use the exact five-cell seed template (1,1,5), same as previous four-high group. Physical order (01,02,03,23,13,12). Nominal labels A=0,B=1,e=2, rows:
```
010010
101001
001022
001022
002012
```
Face pair records i=0..9 (cell, omitted vertex; other cell, omitted vertex; true vertex permutation):
```
[1,0,0,3,[3,2,0,1]]
[0,0,0,1,[1,2,3,0]]
[1,2,1,3,[1,2,3,0]]
[0,2,2,1,[2,3,1,0]]
[1,1,3,1,[3,1,2,0]]
[2,0,3,0,[0,1,3,2]]
[2,2,4,0,[3,2,0,1]]
[2,3,3,3,[0,2,1,3]]
[3,2,4,2,[1,0,2,3]]
[4,1,4,3,[1,3,0,2]]
```
Take TWELVE seed sheets s=0,...,11, cells5s+t. Use fixed voltage vector
```
u=(1,0,0,0,0,3,0,0,0,4).
```
Record i from sheet s pairs to sheet s+u_i mod12 with same marked permutation. Primitive actual base directed edge-circuit wind coefficient vectors are:
```
A (-2,-2,1,-2,2,-1,1,-2,-1,2)
B (-1,1,-2,-1,1,0,-1,0,1,0)
e (0,0,0,0,0,2,-1,-1,1,1).
```
Thus signed winds for this u exactly (3,−1,10). In pre-cut lift A circuit splits into three actual roots (gcd12,3=3), B merges all sheets (gcd12,1=1), and original e splits into TWO actual roots (gcd12,10=2). Derive actual open group labels by direct incidence after cut as below; these winds motivate the construction, not sufficient alone to prove local high/low multiplicities.

Cut record2 (cell1 face2 to cell1 face3) on sheets0,1,2 ONLY, cut record1 (cell0 face0 to cell0 face1) on sheet0 ONLY. All high-only, untouched low slots. Add eight graft cells indices60..67, three A port pairs and one B port pair. Nominal A rows (A,A,B,B,B,A), nominal B rows (B,B,A,A,A,B). For s=0,1,2, let L=60+2s,R=L+1; graft records
```
[5s+1,2,R,0,[3,2,0,1]]
[5s+1,3,L,0,[2,3,1,0]]
[L,1,R,1,[2,1,0,3]]
[L,2,R,2,[1,0,2,3]]
```
and B pair L=66,R=67:
```
[0,0,66,0,[0,1,3,2]]
[0,1,67,0,[1,0,2,3]]
[66,1,67,1,[2,1,0,3]]
[66,2,67,2,[1,0,2,3]].
```
All odd marked maps. Total 68 actual tetrahedra with exactly eight unmatched face3 ports.

### Exact actual incidence, shapes, and cap hypotheses
Companion replay directly computes unordered edge-slot DSU, ordered edge-end DSU, corner DSU on nominal marked gluing then derives actual high and low labels. For each of four port pairs (60/61,62/63,64/65,66/67), slots01,02,12 connect to the SAME corresponding slot in opposite port, each with endpoints reversed. All twelve port-slot roots distinct. Assign actual high labels0,1,2,3 to respective sets of three strands (these are intended final joined owner labels; open actual roots still separate). All original low slots yield two distinct closed roots, assign actual labels4,5 in first-occurrence order. Every literal edge occurrence root accounted by these exhaustive sets, each high exactly3 strands and6 ordered-end classes, each low one actual closed circuit and2 ordered-end classes. Recheck every face's literal actual labels after derivation. All272 corner occurrences form one component. Exactly264 faces paired uniquely by odd maps, eight designated ports unmatched. No hidden reversal or extra root. Actual high occurrence counts (70,70,76,120) for respective ports0,1,2,3; each low degree36.

Of 36 low-containing cells (3 per seed sheet), every one contains all FOUR derived highs plus two low occurrences. Exactly24 cells have both low labels4,5, one each: these have ALL SIX LABELS distinct. Remaining12 have two slots of one low and four distinct highs (five labels), six pure cells for each low. Thus each actual private low owner occurs on30 distinct cells in its complete star, overlap24 cells. The other32 cells high-only (24 seed high-only +8 graft), nominal high-only split labels retained.

Exact true-frame canonicalization over24 vertex permutations of each DERIVED row (not nominal A/B labels) yields these eighteen low shape types, each exactly2 occurrences:
```
025143 015243 014324 014523 023154 015235
013245 013425 024134 024153 014253 015325
015423 023145 014234 013254 013524 025135.
```
High-only shapes and exact multiplicities:
```
113123:4 113331:2 123133:4 222333:2 223332:2
023223:4 013033:4 003013:4 023323:4 003330:2.
```
All repeated actual owner types. Thus group satisfies prior saturation-capacity hypotheses g=4 high labels every low cell, l=2 private lows, r=36 cells >g+l=6. A high saturated2 would force full block flat with72 marks over6 owners cap2, impossible. After high cap1, each low saturation would force its30 incident cells flat, giving60>4+2+2=8 available marks; low caps1. Repetition then eliminates all flats, including high-only cells with >2 high labels (repeated high-only extension proved previously). This reads the true complete low stars and exact actual owner labels, not arbitrary combinatorial tags. It uses no length equality between different owners.

## 2. Arbitrary actual mixed hypergraph assembly and metric
Let any finite connected mixed hypergraph on h high vertices with literal hyperedges of size2,3,4, each with distinct vertices, every high vertex incident to a positive even number of groups. Parallel groups counted. Use previous actual pair groups (14 cells, overlap two private low degree6, high contributions≥28), prior triple groups (26 cells, private low24, high contributions≥34), and the new quad group (68 cells, two overlapping private lows36, high70/70/76/120). For each group order its distinct high endpoints, assign each to a respective actual high port pair. Every group has independent private low labels, never shared across groups. All group port interfaces identical (three same-slot through strands with endpoint reversal per high) and connected corners, certified literally in previous and present replay.

At high vertex v, d even, cyclically order its literal port pairs. Pair R of each to L of next via odd permutation fixing3, transposition(01) except index1 uses(02). After one ring tour, induced triangle names permuted by3-cycle, hence cycles all three unordered edge slots. Consequently its strands form one actual closed edge circuit, and three tours restore vertex names with total3d endpoint reversals even, no reversal. Separate highs never merge because joined faces mono in the designated actual high. Lows unaffected. Connected hypergraph plus connected group corners gives one vertex link; all faces odd paired and unreversed edge stars give genuine closed orientable surface link. Counts:
```
T=14m2+26m3+68m4
owners=h+2m2+m3+2m4
link Euler=2h−24m2−50m3−132m4<0
high degree≥56, lows6,24,36.
```
Euler uses link F=4T, E=6T, V=2 actual owners; negative since sum even high incidences2m2+3m3+4m4≥2h. Each high incident at least2 groups each contribution≥28. If m2>0, actual minimum degree EXACTLY6; if m4>0, at least24m4 actual cells with all six labels distinct. Every cell at most two TOTAL low slots. Equal-share strict fullturn allocation normalized angles2/actual degree gives corner ≤2/3+1/28=59/84<1, strict positivity and exact owner totals. Use prior actual saturation hypernetwork theorem with repeated high-only shapes: every block r≥g+l, private low cap peeling as verified, high cap1; all low-block and high-only shapes repeated or balanced cross-safe; thus no flat cells. Positive generalized minimizer is actual genuine ordinary hyperideal metric by Luo–Yang arXiv:1404.5365v2 Thm6.3 (https://arxiv.org/pdf/1404.5365) and actual ordinary uniqueness Thm5.1. Actual protected OriginalCosineDeterminantInterface and previous positive generalized classification, no new assumed geometric gluing from allocation.

In particular choose h≥5, double every unordered pair, triple and quadruple. Connected even-incidence high hypergraph, no universal high (each high absent some pair), m2,m4>0, exact min6 and maximal six-distinct-owner cells. Or any connected underlying mixed hypergraph doubled, add two pair groups if needed to obtain min6, retains arbitrary quadruple structure. The new maximal local owner diversity cannot occur in earlier at-most-five-label-per-cell family regardless of reclassification of owners. No claim that pure 68-cell group is degree-six or that all arbitrary min6 triangulations have ordinary metrics.

## 3. Exact replay
Companion experiments/cfmp-maximal-six-owner-hypergraph/replay.js reconstructs primitive literal voltage/group, exact signed winds (3,−1,10), all actual port roots and low circuits, two complete overlapping low stars, actual repeated canonical shape table, literal count of six-label/five-label cells. Also builds previous pair/triple groups and assembles48 actual mixed hypergraph controls spanning90,192 tetrahedra (complete doubled pairs/triples/quads on h4..7 and doubled cyclic quads with pair/triple attachments h5..12), all with no universal high. Every panel validates actual owner classes, ordered ends, single corner component, degree counts and strict integral angle allocation; exactly24m4 six-label cells and12m4 five-label low cells. Example five-high mixed hypergraph (two copies each of quads(0,1,2,3),(1,2,3,4), pair(0,4), triple(0,1,4)):352 cells, highs302,354,292,392,412, eight distinct private low degrees36, four lows6, two lows24, Euler−666. All-hypergraph proof independently in section2. Only one fixed maximal-cell template required; exploratory additional voltage choices not asserted in theorem. Paper-level proof, no unrestricted CFMP.
