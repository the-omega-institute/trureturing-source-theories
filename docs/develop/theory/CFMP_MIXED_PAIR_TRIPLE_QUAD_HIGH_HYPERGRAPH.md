# Four-high port realization and mixed 2/3/4-uniform actual min-six hypergraphs

## Scope
Previous actual mixed two-/three-high hypergraph theorem (CFMP_MIXED_PAIR_TRIPLE_HIGH_HYPERGRAPH.md (#1825)) realized arbitrary connected even high incidence by two and three ports, using overlapping private lows for true min6. Abstract saturation hypernetwork theorem allowed arbitrary high hyperedges, but explicit construction stopped at three highs. We now realize actual FOUR-high hyperedges with private low stars in which EVERY low cell has FIVE distinct actual owner labels, by ternary voltage splitting one original high into THREE actual high circuits. All 26 chosen four-port templates verified literal signed topology and repeated actual labelled shapes. They can mix with previous pair/triple groups on arbitrary connected 2/3/4-uniform even-incidence hypergraphs, including complete hypergraphs on all subsets of sizes2,3,4 doubled. This is a genuine scoped broader local/global incidence family; no claim five-high/six-distinct-label case or unrestricted min6. Pure quad/triple groups have min≥7, prior Feng–Lin–Wu credited; actual mixed family has min6 from pair group's two low owners.

## 1. Actual theorem and prior saturation mechanism
Take a finite connected multihypergraph on h vertices, edges of size2,3,4 (distinct vertices per edge), with each vertex positive EVEN incidence degree, m2,m3,m4 literal edge counts. For each pair use previous 14-cell overlap-low group, each triple previous 26-cell three-high group, each quadruple any of the new 38-cell four-high groups below, with any chosen order of its distinct high endpoints. Assume m2≥1 to attain genuine min actual owner degree6. Then resulting actual ideal face-paired triangulation admits unique genuine ordinary fullturn hyperideal metric. Explicit counts:
```
T=14m2+26m3+38m4
actual owners=h+2m2+m3+m4
single link Euler=2h−24m2−50m3−74m4
private lows: degree6 twice per pair,24 per triple,36 per quadruple
high degrees≥56
strict normalized corner bound59/84.
```
Each quadruple supplies 18 actual low cells of five DISTINCT actual owners, namely four highs and one low; each low occurs in two slots, so actual private valence36. New hyperedge cannot be recast under previous at-most-four-owner-per-cell actual class merely relabeling.

Use previously proved actual saturation-capacity hypernetwork theorem and repeated high-only extension (overlapping-low and mixed2/3 proofs): each block has all its g highs in EVERY low cell, its l lows private (overlap possible), r≥g+l, high hypergraph connected. At positive generalized fullturn (from strict angle allocation by Luo–Yang arXiv:1404.5365v2 Thm6.3, https://arxiv.org/pdf/1404.5365), each owner max2 selected π units. Saturated high forces whole incident block flat; when r>g+l contradiction 2r>2(g+l), when equal others saturate and propagation ultimately all-flat contradicts strict total angle. High cap1. Low saturation impossible if its complete incident cell set S_e satisfies 2|S_e| > g+sum private low caps appearing there; cap peeling valid. All caps1 then any repeated ACTUAL labelled true-vertex shape within low block OR among high-only cells cannot flat, because corresponding identical selected pair in duplicate gives two marks to same actual owner. Actual positive generalized flat classification and OriginalCosineDeterminantInterface previous protected source, not assumed ordinary. Global ordinary uniqueness from Luo–Yang Thm5.1.

Pair groups: g2,l2,r6>4, each low occurs in four cells, overload8>2+4, repeated shape pairs. Triple groups g3,l1,r12>4, low overload24>3+2, repeated actual labelled low and high-only shapes. Quad groups below g4,l1,r18>5, low overload36>4+2, repeated shapes. In this explicit family every block strict r>g+l so no long saturation propagation actually needed, though connected theorem applies.

## 2. Primitive six-sheet four-high port group
Use actual previous five-cell seed template canonical low triple (1,1,5) from prior classification. Physical slot order (01,02,03,23,13,12), nominal labels A=0,B=1,e=2. Rows:
```
010010
101001
001022
001022
002012
```
Literal indexed face pairs0..9:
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
Take six seed sheets s=0..5, cells5s+t. Voltage shift vector u∈{0,1,2}^10 with u_1=u_2=0. Pair each face record i from source sheet s to target sheet s+u_i mod6 (same vertex permutation). Exact directed signed base edge-circuit wind coefficients by record for A,B,e:
```
A (-2,-2,1,-2,2,-1,1,-2,-1,2)
B (-1,1,-2,-1,1,0,-1,0,1,0)
e (0,0,0,0,0,2,-1,-1,1,1)
```
Thus signed winds dot u. We choose gcd(6,w_A)=3, gcd(6,w_B)=gcd(6,w_e)=1, so original A circuit splits into three actual components, B and low each merges all six sheets. To certify low cells contain all A roots, independently form THREE-sheet version with same shifts mod3, and verify actual owner equivalence gives3 A components, one B, one low; each low cell contains all three A actual roots. This suffices as parity/congruence diagnostic for candidate generation; final six-sheet open group labels and all five owner rows verified directly, not inferred solely from three-sheet test.

Enumerate all ternary vectors on indices I=(0,3,4,5,6,7,8,9), 3^8=6561 choices. Index m encodes u_{I_j}=floor(m/3^j) mod3, j=0..7. Exactly96 meet stated signed-wind prefilter, 26 pass actual three-sheet all-A-roots occurrence check. Every one of those26 passes final six-sheet signed topology and actual repeated shape checks. Explicit indices:
```
4463,4473,4811,4813,4823,5273,5283,5643,5653,5655,5663,5665,5667,
6103,6105,6113,6115,6117,6125,6127,6453,6463,6465,6473,6475,6477.
```
These are actual exact choices, no claim other voltage families impossible. Example4463 gives u=(2,0,0,2,0,0,1,0,0,2), signed winds(−3,−5,1).

Open record2 (cell1 face2 to cell1 face3) in sheets0,1,2 ONLY; open record1 (cell0 face0 to cell0 face1) in sheet0 only. Add eight graft cells indices30..37: three A port pairs, one B port pair. Nominal A graft rows (A,A,B,B,B,A), nominal B graft rows swapped. For s=0,1,2, L=30+2s,R=L+1, glue:
```
[5s+1,2,R,0,[3,2,0,1]]
[5s+1,3,L,0,[2,3,1,0]]
[L,1,R,1,[2,1,0,3]]
[L,2,R,2,[1,0,2,3]]
```
B pair L=36,R=37:
```
[0,0,36,0,[0,1,3,2]]
[0,1,37,0,[1,0,2,3]]
[36,1,37,1,[2,1,0,3]]
[36,2,37,2,[1,0,2,3]].
```
All true vertex maps odd, exact nominal label match. All cuts high-only. Total38 cells, exactly eight unmatched face3 ports (indices30..37).

### Actual open group certificates (all26)
Using direct literal occurrence DSU as previous, for each of four port pairs independently verify identical triangle slots01,02,12 connect L to R, ordered endpoints reversed. All twelve port-slot roots distinct, exhaustive actual high edge occurrence strands. Assign derived high labels0,1,2,3 according to which of the four port pairs its root belongs to; this is an intentional grouping of THREE open strands per future actual high, not a claim split root labels already identified in open complex. The distinct low root gives label4. Every actual edge occurrence accounted, no additional closed high component. Re-check all literal face labels with derived rows. Each high three strand roots, six ordered-end classes; low one closed root, two ordered-end classes, degree36. All152 corners connected; 144 faces paired once, eight designated ports unmatched.

Actual derived high contributions respectively (38,38,44) in some order for A0,A1,A2 and72 for B, all verified. All 18 low-containing cells derived rows have exactly five distinct ACTUAL labels0,1,2,3,4 with2 low slots. Their labelled true-vertex canonical shapes form NINE types each exactly twice. All20 high-only cells form TEN labelled true-vertex canonical shape types each exactly twice, some with multiple distinct A-root labels. This follows from direct actual row canonicalization over24 true vertex permutations and exact finite group construction for all26 candidates; no numerical equal lengths or nominal label swap proof. The six-sheet construction is fixed finite group size, so no need unbounded voltage-cover inference. All candidate topology/shape checks part of exact standalone replay.

## 3. Arbitrary actual mixed hypergraph assembly
Reuse actual pair group (14 cells, two low degree6, high contribution44/28) and any earlier eight triple groups (26 cells, low24, high contributions each≥34), and any new quad group (38 cells, low36, high each≥38). Every group's interface is identical for each high, three same-slot through strands, reversed ordered ends, connected corner graph. At high vertex v with positive even actual hyperedge incidence d, order its literal port pairs cyclically. Pair R_i to L_{i+1} by odd permutation fixing3, transposition(01) except i=1 uses(02). Product on triangle names after full even tour is3-cycle, induces 3-cycle of edge slots. Thus the three strands per incident group all form ONE actual high edge circuit. Three tours restore names and total3d endpoint reversals even, so unreversed. Distinct highs cannot merge because every joined face monochromatic actual assigned high. Lows unchanged, no other port identifications.

All groups' corner components connected; high port joins connect incident groups, incidence hypergraph connected means full corner component one. Every actual face paired once preserving consistent orientation, unreversed actual edge circles imply closed orientable surface link (literal triangle links, vertex circles from edge-end circuits). Counts above: link F=4T,E=6T,V=2(h+2m2+m3+m4), Euler=2h−24m2−50m3−74m4<0 from 2h≤2m2+3m3+4m4. High degree at least28 per incident edge and d≥2 ⇒ ≥56. Each low min6, all literal cells at most TWO total low slots so normalized equal-share assignment has all positive owner totals2, vertex sum≤2/3+1/28=59/84<1. Actual strict fullturn. All pair/triple/quad low blocks and high-only shapes satisfy theorem section1, all ordinary uniquely.

Complete mixed realization: h≥5 (so all four-high subsets available and no vertex universal) take two distinct group copies for every unordered pair, triple and quadruple. Vertex incidence even, connected, no vertex incident to all pair groups, hence no universal high. Literal min6 from pairs, and five-distinct-owner cells from every quadruple. Or start with any connected mixed 2/3/4 hypergraph and double each edge, add two pair groups if no pairs existed to ensure min6. All choices independent. This is actual complete up-to-four high relation family, not all abstract primitive triangulations.

## 4. Exact replay and scope
Companion experiments/cfmp-mixed-2-3-4-high-hypergraph/replay.js constructs literal previous pair/eight triple groups, enumerates all6561 ternary shift vectors with96 winding candidates,26 actual three-sheet/all-A-root candidates, all26 six-sheet four-port topology and repeated shape passes. Assembles48 actual mixed carriers (complete doubled pairs/triples/quads on h4..7 and doubled cyclic quadruples attached pairs/triples on h5..12) spanning60,432 tetrahedra, every panel actual literal high/low degree, signed owner-end equivalence, one corner component, strict integer angle bounds, absence of universal high. Example five-vertex connected hypergraph with two copies of each quad(0,1,2,3),(1,2,3,4), pair(0,4), triple(0,1,4):232 cells, high degrees244,232,158,226,316; four private lows36, four lows6, two lows24; one link Euler−434. All-graph proof section3 independent of finite graph controls.

Six-distinct-owner cells with five highs and one low are NOT solved here. A restricted exploratory five-cell scaffold with low singleton per cell and A3/B2 counts yielded 16 unreversed valid seed pairings but no B parity-split voltage under the fixed cut conditions; this is only a diagnostic, not an obstruction to other carriers. Unrestricted CFMP remains open. No remote changes.
