# Actual mixed two-/three-high saturation hypergraphs at minimum six

## Scope and theorem
Follow-up to overlapping private-low saturation hypernetwork theorem (CFMP_OVERLAPPING_LOW_SATURATION_HYPERNETWORK.md (#1818)), independently reviewed. The previous explicit construction realized arbitrary connected even-incidence ordinary high GRAPHS using two-high groups. Its abstract saturation theorem allowed larger high hyperedges, but no actual >2-high port group was constructed. We now construct EIGHT actual interchangeable three-high open groups with one private low star; each low cell has THREE distinct high owners and the low. They glue freely with previous two-high/two-overlapping-low groups, giving genuine hyperideal min6 carriers over arbitrary mixed 2- and3-uniform connected even-incidence hypergraphs. In particular complete mixed high hypergraphs with all pairs and triples represented, multiplicities doubled to satisfy parity. Pure three-group cases have min≥7 and known min≥7 literature credited; mixed carriers contain genuine degree-six owners, with three-high cells, outside the previously realized two-high group class. No unrestricted CFMP or claim every arbitrary high hypergraph can be realized without parity adjustment.

Let finite high vertex set H, |H|=h, and a multiset of 2-edges and3-edges, with no repeated vertex within an individual edge. Require positive even degree at each vertex (literal incident hyperedge count, parallel groups counted), connected underlying incidence hypergraph. Having at least one 2-edge gives actual min6. For each 2-edge choose prior 14-cell overlapping-low group (one example fixed in this replay); for every 3-edge order its endpoints arbitrarily and choose any of eight new 26-cell three-port groups below. Then there exists a unique genuine ordinary fullturn hyperideal metric on the actual resulting carrier. Counts (m2,m3 literal two-/three-edge group counts):
```
T = 14 m2 + 26 m3
owners = h + 2 m2 + m3
single orientable closed vertex link Euler = 2h − 24 m2 − 50 m3
low degrees: two 6 per pair group; one 24 per triple group
high degrees ≥56
strict normalized equal-share corner max ≤59/84.
```
All low-block incidence and signed edge stars proved literally. No universal high whenever underlying mixed hypergraph has no vertex incident to every hyperedge (e.g. complete pairs+triples on h≥4). Every high port ring independently can be joined.

## 1. Extend high-only protection in actual saturation theorem
Recall actual previous saturation hypernetwork criterion: blocks with g high labels EVERY cell, l private low labels (may overlap), r≥g+l cells. Complete actual low stars inside own block; high hypergraph connected; all cells contain a high. At positive generalized critical fullturn, owner cap2. Saturated high forces all cells of each incident block flat; if r>g+l, impossible total2r>2(g+l); if equal all those labels saturated, propagate along high hypergraph. Either contradiction or all cells flat, impossible from strict angle allocation. Thus high cap1.

Low cap peeling: if e saturated2, all actual cells S_e containing e flat, total2|S_e| units ≤g+sum current caps of private labels appearing there. Strict opposite inequality establishes e cap1. Given all caps1, any repeated labelled true-frame shape cannot be flat: identical six actual owner lengths under vertex reframe imply same corresponding selected opposite pair in the duplicate cell, at least two selected units on one same actual owner, contradiction. This was used within blocks. It works ALSO for high-only cells whenever their actual high-only labelled shape occurs twice, without requiring only 1 or2 high labels. Thus extend previous high-only hypothesis: each high-only cell is either mono high, balanced two-high (prior actual cross-split), OR has another actual high-only cell of same labelled true-vertex shape. All ordinary after high caps1. No dependence on numerical equality of distinct high lengths or global geometric symmetries.

Actual variational input: Luo–Yang arXiv:1404.5365v2 Thm6.3 positive generalized length vector from nonempty strict angle allocation, Thm5.1 ordinary uniqueness (https://arxiv.org/pdf/1404.5365). Actual positive generalized cell ordinary or flat selected opposite π pair and other zero; actual protected OriginalCosineDeterminantInterface dev blob5313a9497d36d1cd06d045384b201594656a0f55 and prior local geometry. Thus exclusion of flats proves existence and uniqueness, not simply consistency of nominal angles.

For pair groups previous six low cells, two highs always, two private lows degree6 each, stars four cells each, overlap two mixed cells; one-pass low cap because8>2+2+2=6. Every low labelled shape repeated twice. High-only cells in fixed pair group also repeated (verified; alternatively balanced). For triple groups here:
- Twelve actual low cells, all three high labels A0,A1,B and private low e present in EACH.
- One complete actual low star of degree24 (two slots/cell), r=12>g+l=4.
- Low saturation would require24 marks among three highs cap1 and low cap2, cap≤5, impossible.
- All low cells form four labelled shape types, multiplicities4,4,2,2. All fourteen high-only cells form seven labelled shape types each multiplicity2 (some contain 3 highs).
Thus all cells in mixed carrier ordinary by extended theorem. High saturation in fact immediately impossible in both group types since r>g+l.

## 2. Literal four-sheet three-high open groups
Use seeds from previous exact degree-six template list, the two types indexed (1,1,5) and (5,7,7), with A=0,B=1,e=2 and physical edge order(01,02,03,23,13,12). Primitive rows and records are embedded in companion replay; explicitly:
```
type(1,1,5) rows:
010010 / 101001 / 001022 / 001022 / 002012
type(5,7,7) rows:
010010 / 101001 / 002012 / 002121 / 002121
```
Common initial three face records indexed0,1,2:
```
[1,0,0,3,[3,2,0,1]]
[0,0,0,1,[1,2,3,0]]
[1,2,1,3,[1,2,3,0]]
```
Remaining records indexed3..9:
```
type(1,1,5):
[0,2,2,1,[2,3,1,0]]
[1,1,3,1,[3,1,2,0]]
[2,0,3,0,[0,1,3,2]]
[2,2,4,0,[3,2,0,1]]
[2,3,3,3,[0,2,1,3]]
[3,2,4,2,[1,0,2,3]]
[4,1,4,3,[1,3,0,2]]
type(5,7,7):
[0,2,3,3,[0,1,3,2]]
[1,1,4,3,[1,3,0,2]]
[2,0,3,1,[1,3,0,2]]
[2,1,2,3,[1,3,0,2]]
[2,2,4,1,[0,2,1,3]]
[3,0,4,0,[0,3,2,1]]
[3,2,4,2,[1,0,2,3]]
```
Take four seed sheets s=0,1,2,3, cells5s+t. For mask M, define target sheet of face record i from sheet s to be s+bit_i(M) modulo4. No shifts on i=1,2. Chosen eight exact masks:
```
type(1,1,5):
928   signed wind (-2, 1,3)
937               (-6,-1,3)
945               (-2, 1,3)
952               (-2, 1,3)
type(5,7,7):
864               (-2,-3,3)
873               (-6,-5,3)
881               (-2,-3,3)
888               (-2,-3,3).
```
Signed winds on original A,B,e base circuits directly from directed occurrence adjacency (exact replay winding). Thus original A circuit splits into two actual components since gcd(4,wind_A)=2, while B and low each merge all four sheets since their winds odd. These are nominal pre-cut circuits; actual open group verification below is independent DSU, not inferred from names. Denote two A roots A0,A1. The split high labels are genuinely distinct actual owners after port joins; not arbitrary coloring of a single owner.

Open record2 (cell1 face2 to cell1 face3) in SHEETS0 AND1 only, to attach two A mono-port pairs; open record1 (cell0 face0 to cell0 face1) in SHEET0 only for B mono-port pair. Add six cells indices20..25: L_{A0},R_{A0}, L_{A1},R_{A1}, L_B,R_B. Nominal graft rows for all four A cells (A,A,B,B,B,A), and two B cells (B,B,A,A,A,B), then derive actual split labels by actual edge-equivalence below. Exact graft face records:
for s=0,1, let L=20+2s, R=L+1,
```
[5s+1,2,R,0,[3,2,0,1]]
[5s+1,3,L,0,[2,3,1,0]]
[L,1,R,1,[2,1,0,3]]
[L,2,R,2,[1,0,2,3]]
```
and B pair:
```
[0,0,24,0,[0,1,3,2]]
[0,1,25,0,[1,0,2,3]]
[24,1,25,1,[2,1,0,3]]
[24,2,25,2,[1,0,2,3]].
```
All odd true vertex pairings. No low occurrence in the cuts/grafts. Total26 actual cells, exactly six unmatched designated face3 ports at indices20..25.

### Exact signed topology verification
The companion replay computes unordered edge-occurrence DSU and ordered-end DSU directly on each literal group with nominal rows. For each port pair L,R and slots01,02,12, it verifies matching DSU root on identical slot at both faces and endpoint transport reversed. All nine port-slot roots distinct across the three port pairs; thus three separate sets of three strands. Assign actual high labels0,1,2 to those sets respectively (no merge in the open DSU; these are their intended final joined owner labels). Derive actual row label in each cell by its port-connected DSU root. Original low occurrences have a single distinct root with two ordered-end classes. Every actual edge slot root accounted by one of these exhaustive high strands or single low circuit; all face labels rechecked with derived actual rows. For each high the three strands have exactly six ordered-end classes (no reversal anywhere); low degree24, one unreversed circuit. All 104 corner occurrences connected, 98 faces paired uniquely (4·26−6). These direct actual incidence checks hold for EACH of eight masks, no assumption actual port monochrome from the original A nominal label.

Actual high degree triples from group:
```
928 (44,38,50)   937 (38,44,50)   945 (38,44,50)   952 (44,38,50)
864 (40,34,58)   873 (34,40,58)   881 (34,40,58)   888 (40,34,58).
```
All low degree24. Actual derived rows verify each of twelve low cells contains all three high labels and exactly two low slots, and each other high-only cell only highs. True vertex canonical shape grouping yields four low types of multiplicities2,2,4,4 and seven high-only types each2, for all eight groups. For example first mask928 has low canonical types 002133 (4),013132 (4),013023 (2),013213 (2), and high types 112221,002012,012022,012112,012212,002220,000222 each2. These include genuine 3-high high-only cells. Repetition refers to actual derived owner labels, not nominal template labels (the distinction is essential). Thus section1 ordinary exclusion applies after global assembly; topology proof here doesn't use angle lengths.

## 3. Mixed arbitrary hypergraph actual gluing
For each graph pair edge group use actual previous two-overlap-low gadget type(1,1,5), mask576 (other previous sixteen likewise interface-compatible). Its two high ports labeled by its two distinct endpoints, private lows separate degree6. For each triple edge group order its three distinct endpoints and assign to the derived A0,A1,B ports above; one private low per triple group. Fresh private low labels per group, never shared across groups. Each high graph vertex v has d(v) distinct incident literal ports, even by assumption. List cyclically, pair R of each to L of next via odd permutation fixing3, transposing(01) except i=1 transposing(02). Every port face matched once by actual high label. All three strands at each port inherit same signed reversed-end transport, regardless pair or triple type.

One ring tour acts on triangle slot permutation by 3-cycle (product of even number transpositions, exactly one distinct), cycles all three slots. After three tours, vertex permutation cubed identity and 3d ordered endpoint reversals even. Therefore each high v gives ONE closed actual edge circuit with no reversal, no merge across different highs (all paired labels match). Low circuits untouched. All group corner components connected; at each high port ring connects incident group components; connected incidence hypergraph gives one full corner component. Odd gluing preserves orientability, unreversed edge circuits give manifold surface links. Actual link has4T triangles,6T edges,2(h+2m2+m3) vertices; Euler as stated. Since 2m2+3m3=sum d(v)≥2h, this Euler<0. Thus actual negative-Euler topology.

High degree sum of its incident group-side contributions, each at least28 (pair contributions44 or28, triple min34), d≥2 hence ≥56. Low degree6 or24. Each cell has at most two TOTAL low slots, so normalized equal fullturn share gives every corner ≤2/3+1/28=59/84<1. Positive exact owner totals. Therefore strict angle allocation genuine. Apply section1: pair and triple blocks satisfy high saturation or low cap inequalities and repeated labelled shapes; high-only duplicates ordinary. All ordinary unique. No geometric face-length compatibility separately assumed in angle allocation; actual common owner lengths come from proved generalized minimizer and flat exclusion.

Complete mixed family: take h≥4, include every pair and every triple TWICE as literal groups. Every high incident count2(h−1)+2 binom(h−1,2) even, connectivity obvious, no universal high because some pair excludes each vertex. At least one pair group, so true min6. Arbitrarily many actual high endpoints with complete triple relations and degree-six overlapping low stars. More generally double every edge of any connected 2/3-hypergraph to ensure parity; if originally only triples, add two pair groups on any two existing distinct highs to supply min6 without destroying even incidence. This is a mixed hypergraph family, not a claim pure triple-group case with min6 (pure triples low24 and known high min≥7 applies). It includes literal cells with all THREE highs of a triple edge plus a low and literal high-only cells with three distinct highs, so cannot reduce to earlier actual two-high-per-group family with that same partition. No claim every alternative possible global sufficient condition fails.

## 4. Exact replay and boundaries
Companion experiments/cfmp-mixed-2-3-high-hypergraph/replay.js constructs primitive seed literal tuples and fixed pair group, eight exact four-sheet voltage groups and actual three-port signed topology. Checks low/high labelled type repeat counts, distinct owner roots, exact ordered ends, corner component, face labels, strict angle allocations. Actual mixed network controls 104 carriers,54,144 tetrahedra (complete pair+triple doubled graphs on h3..6; doubled cyclic triples with attached pair groups on h4..12), no universal high. Example 4-high hypergraph with two copies each triple(0,1,2),(1,2,3), pair(0,3):132 cells, highs170,164,182,156, four distinct private low degrees24, four distinct private low degrees6, Euler−240. Exact all-graph proof uses port interface above, not finite controls as inference. This is an actual higher-high-cardinality realization family beyond the overlap-only graph family. Unrestricted min6 conjecture remains open.
