# Overlapping private-low saturation hypernetworks and actual four-owner minimum-six families

## Scope and new result
Previous #1767 and later arbitrary private-star theorem assumed EACH block has exactly one private low owner and each cell uses three labels (two high endpoints plus that low). We now remove that assumption. A saturation-capacity peeling condition on actual block owner incidence permits MULTIPLE overlapping private low stars in one block and arbitrarily many high endpoints. We construct actual minimum-six carriers with literal four-distinct-owner tetrahedra (two highs, two lows), genuinely outside any previous three-label-per-cell class regardless of relabeling actual owners. Each graph edge can independently choose one of sixteen exact interchangeable two-low port gadgets, one negative-Euler link, strict allocation, unique ordinary metric. No unrestricted CFMP. Prior global orbit/shape repetition criteria reused where applicable, novelty claimed here as project-level multi-private incidence saturation plus actual overlapping-star construction, not failure of every prior sufficient theorem.

## 1. General saturation-capacity hypernetwork theorem
Consider actual finite closed orientable face-paired ideal pseudo-triangulation with unreversed actual edge stars, negative-Euler closed vertex links, strict fullturn angle allocation. Partition actual owners into a high set H and private low sets for pairwise disjoint blocks of cells. For each block B:
* a nonempty set H_B of g_B high owners occurs in EVERY cell of B; no outside high label appears there;
* a private low set L_B of l_B≥1 actual owners, every low in L_B appears in at least one cell of B and ONLY in B. Each block cell contains some low (possibly several); not every low must occur in every cell, and edge stars within B may overlap;
* r_B=#actual cells in B satisfies r_B≥g_B+l_B.
The high hypergraph of H_B is connected (ordinary graph obtained by joining any two highs in same block connected, singleton one-high case allowed). Every cell not in a block is high-only, mono or balanced two-high (each appears≥2); in particular every cell has a high.

For every low e in B let S_e be the set of actual cells in B containing e (a complete actual star set, not counted with slot multiplicity). Let L(S_e)= union of private low labels appearing anywhere in these cells. Define a finite cap peeling:
- high caps start1 (proved below), private low caps start2;
- if an unresolved low e satisfies
```
2 |S_e| > g_B + sum_{f in L(S_e)} c_f,
```
where c_f is current cap1 or2, replace its cap2 by cap1;
- continue until no new replacement possible. This process terminates and is independent of update order at the least closed peeled set, since decreasing caps can only enable more replacements.

Require all private lows eventually cap1. A simpler sufficient condition is one pass with 2|S_e|>g_B+2|L(S_e)| for each e. Finally suppose every actual labelled tetrahedron shape type within each block occurs at least twice (same literal owner labels up to true vertex permutation, NOT abstract names or global swaps). Alternatively a block with all caps1 may use any earlier verified local no-flat sufficient criterion (e.g. accepted single-low stars). Then the actual carrier has a unique genuine ordinary fullturn hyperideal metric.

Proof: use actual positive generalized length vector from strict allocation by Luo–Yang arXiv:1404.5365v2 Thm6.3, and genuine ordinary curvature injectivity Thm5.1 (https://arxiv.org/pdf/1404.5365). Actual positive generalized flat cell has one opposite π pair, four zero, ordinary cell all positive; protected OriginalCosineDeterminantInterface dev blob5313a9497d36d1cd06d045384b201594656a0f55 and previous actual geometry classification. Global fullturn gives each actual owner at most2 selected π units (literal slot multiplicity). If any high h gets2, all incident cells flat. For any block whose H_B contains h, all r_B cells flat contribute2r_B units over just g_B+l_B owners. If r_B>g_B+l_B contradiction to cap2; if equal, every owner in that block receives2, in particular all its highs. Propagate via connected high hypergraph; encountering larger block contradiction, else every high saturated. Every cell has high, so every cell flat. Then actual total angle sum2π times cell count contradicts strict allocation (four corner sums<π per cell, each slot counted twice). Hence initial high cap1 justified.

For low e hypothesized to receive2 units, all cells of S_e flat, contribute2|S_e| selected units. They involve only highs H_B and lows L(S_e), whose global bounds at this stage are at most g_B+sum c_f; if stated strict inequality holds, impossible. Thus every cap replacement mathematically valid using previous replacements, no artificial angle assumption. At fixed point all caps1 by hypothesis.

If any block cell flat, its same labelled shape in another actual cell has same edge lengths under true vertex reframe and same corresponding opposite π pair. Both selected pairs therefore give ≥2 units to at least one same actual owner, contradiction cap1. This is valid regardless of other low memberships and requires real duplicate shape, not numerical equality across distinct labels. Mono high-only flat violates cap1; balanced two-high-only distinct selected pair excluded by prior actual balanced cross-split theorem #1701/#1767, same-owner cap1. Thus all ordinary, positive generalized minimizer is actual hyperideal metric, unique by cited injectivity. Nothing asserts arbitrary closed angle allocation already produces geometry without this elimination.

## 2. Specific two-overlapping-low block
Use g=2 highs A,B always present, l=2 private lows e,f. Six actual cells, each exactly TWO total low slots, e and/or f, and each low actual owner degree6 within this group. Require two mixed cells containing one e and one f, and four pure cells (two each with two e or two f). Both low stars therefore consist of four distinct cells, overlapping precisely the two mixed cells. Literal mixed cells have all four owner labels distinct. r=6>4=g+l, so saturation at either high already contradicts 12>8. After high cap1, each low e has |S_e|=4 and L(S_e)={e,f}, giving 8>2+2+2=6, hence one-pass low cap1. The same holds f. If six rows form three labelled true-shape pairs, all ordinary by theorem. This is NOT a one-low complete-star block nor equivalent to it: mixed cells themselves have four distinct actual owner labels, while earlier class permits at mostthree.

For completeness, even without exactly-two mixed-cell count, two lows each total6 and each cell exactlytwo total low slots imply the same low-cap argument: |S_e|≥3; if exactly3 then all two slots each e and no other low in those cells gives6>2+2=4; if≥4 then8>6. Our actual construction has exactly two mixed cells and paired shape types.

## 3. Literal two-sheet construction: sixteen open gadgets
Start from any of four actual five-cell seed templates sealed previously (CFMP_PRIVATE_DEGREE6_STAR_CLASSIFICATION.md and literal replay). Seed common high-only rows 010010 and101001, low-star canonical type triples respectively (1,1,5),(1,1,12),(5,7,7),(7,7,12) in earlier fourteen-type indexing. Common first three face records, indexed0,1,2 in that order:
```
[1,0,0,3,[3,2,0,1]]
[0,0,0,1,[1,2,3,0]]
[1,2,1,3,[1,2,3,0]]
```
The remaining seven face records per template, exact same as earlier and explicitly embedded in companion replay. Physical slots (01,02,03,23,13,12). Literal base seed degrees respectively (16,8,6),(14,10,6),(14,10,6),(12,12,6).

Make two sheets, indices5s+t for s=0,1. Choose ten-bit voltage mask M (bit i means pair record i to opposite sheet). Bits1 and2 always zero (preserve common high-only graft cuts). For s, source pair goes to sheet s XOR bit_i(M). This is actual literal face pairing before cut; owner circuits computed by actual edge-occurrence DSU, not assumed from original high/low names. Keep masks where A and B each one merged actual owner, original low splits into two distinct actual owners degree6 each. Relabel the two low roots e,f using the first encountered root as e (arbitrary consistent assignment). Keep patterns with a mixed low cell. Deduplicate identical full marked row sequences; this dedup is ONLY for counting candidate row patterns, not a claim all underlying topologies equivalent. Chosen representatives explicit masks below. For each representative verify all six low rows canonical true vertex shape each repeated twice and exactly two mixed cells, and actual open-port conditions after graft.

Exact enumeration: 4 templates ×256 masks (bits1,2 fixed0), 1024 literal voltage controls. For each template there are exactly8 distinct marked mixed-low row patterns with one high owner each and two low roots in this filter. Four of those patterns per template have all low shapes repeated. The retained representative masks:
```
(1,1,5)  576,673,768,993
(1,1,12) 576,673,768,993
(5,7,7)   96,192,833,993
(7,7,12) 576,673,768,993
```
All sixteen actual groups pass open signed-port verification below. Others are not asserted geometrically impossible; not needed. The finite row census is only under these specific two-sheet voltage and shape filters.

An example (template1,1,5, mask576=bits6 and9) has ten literal rows in two-sheet order:
```
010010
101001
001022
001022
002013
010010
101001
001033
001033
003012
```
Here 0=A,1=B,2=e,3=f. The two mixed rows 002013 and003012 are actually true-vertex equivalent with same owner labels (canonical002013), as replay confirms; not merely exchanging e,f. Two pure A/B/e rows coincide and two A/B/f coincide. Thus each low degree6, four incident cells, and two overlapping mixed cells. All retained patterns satisfy the exact three paired-shape conditions.

### Double-graft opening
Cut common records1,2 in sheet0 ONLY, leaving their counterparts in sheet1. Add four cells L_A,R_A,L_B,R_B indices10,11,12,13, rows (A,A,B,B,B,A) twice and swapped twice. The eight exact graft records:
```
[1,2,11,0,[3,2,0,1]]
[1,3,10,0,[2,3,1,0]]
[10,1,11,1,[2,1,0,3]]
[10,2,11,2,[1,0,2,3]]
[0,0,12,0,[0,1,3,2]]
[0,1,13,0,[1,0,2,3]]
[12,1,13,1,[2,1,0,3]]
[12,2,13,2,[1,0,2,3]]
```
Now each actual open group has fourteen cells, only four unmatched faces (face3 of graft cells), two AAA ports and two BBB ports. All gluings odd with matching literal actual owner labels, no low slots touched by graft cuts. Exact direct DSU on each of16 groups verifies:
- For each high X, all its occurrences form exactly THREE open strands, same literal triangle slot01,02,12 from L_X to R_X. These have six ordered-end classes and reverse endpoints between equal slots. Each port's three slots distinct. No additional closed high component, no internal reversal.
- Actual lows e,f distinct, each six occurrences one unreversed circle with two ordered-end classes. Overlapping star pattern maintained.
- All56 corners connected. Exactly52 faces paired with no duplicates, four designated ports open.
- Degree contributions to final high circuit from a group are each twice base seed degree plus12 graft slots: (44,28),(40,32),(40,32),(36,36) for respective templates. Every actual high strand length accounted by these totals. Lows degree6 each. Thus all sixteen interchangeable, though internal marked rows differ.

These are finite primitive incidence certificates, independently replayable directly from literal face tuple data. No extrapolation of signed topology from mere owner counts.

## 4. All-graph actual min6 overlapping-star family
For any connected finite loopless multigraph with positive EVEN degrees, h vertices and m literal edges, choose for each edge an orientation naming A/B and independently one of the sixteen open groups above. Its highs identified only with respective graph endpoints, its TWO lows fresh actual owners private to group. At each high cyclically list d incident literal groups (d even). Pair R port of group i to L of group i+1 via odd vertex permutation fixing3, transposing0,1 except i=1 transposes0,2. Same-slot through strands and endpoint reversals verified for every group. As in earlier even graph proof, one whole ring tour acts on triangle vertex names by a3-cycle (two distinct effective transpositions, other pairs cancel); hence induced permutation cycles all three edge slots. All high strands form one actual closed edge circle per high. Three tours restore ordered endpoints because 3d strand reversals even and vertex permutation cubed identity. Thus no reversal. Lows untouched by port gluings. No other owner identifications since all new paired faces monochromatic in their designated high.

Each group's corner component connected; high vertex port rings join incident group components, graph connected implies one link. All faces paired by odd maps, unreversed edge circles give closed orientable surface link. There are T=14m cells and actual owners h+2m, link triangles4T, edges6T, vertices2(h+2m), Euler 2h−24m<0 (m≥h), genus1−h+12m. Each high degree sum of ≥28 per incident group, ≥56; every low exactly6. Hence min actual valence EXACTLY6 for every graph.

Strict fullturn allocation: each occurrence angle/pi=2/actual degree. At most two TOTAL low slots per cell/corner, each1/3; high≤1/28. All corner sums≤2/3+1/28=59/84<1 (one/no low smaller). Positive exact owner totals; each high-only cell balanced, each six-cell block satisfies section2 saturation-cap inequality and repeated actual shape. Hypergraph high graph connected. Therefore genuine unique ordinary fullturn hyperideal metric for every such actual graph/group assignment.

Graph with no vertex incident to all edges (e.g. simple cycle length≥3) has no universal high, since each group contains exactly its own two high endpoints and no others. Each literal group contains two four-distinct-owner cells, so no reassignment of which owners are high/low can put it in previous at-most-three-owner-per-cell class. Underlying simple graph arbitrary (doubling edges achieves even graph), and group choice independent. Can also mix these groups with old accepted single-low open groups because port interface identical and saturation proof global, though pure new family already min6. No blanket statement for arbitrary higher-valence or incomplete CFMP carriers.

## 5. Exact replay
Companion experiments/cfmp-overlapping-low-saturation-hypernetwork/replay.js constructs all four exact seed tables, 1024 two-sheet masks, deduplicates marked row patterns, verifies 16 retained repeated overlapping-low groups all actual signed ports and corner components. Actual all-graph finite controls:240 carriers,27,328 tetrahedra across cycles3..10, odd complete3/5/7, even complete bipartite part sizes2/4, varying independently among16 group types. Every panel exactly2m literal four-owner cells, actual low degree6, high degree≥56, one unreversed link, strict corner allocation and no universal high. Four-cycle example56 cells, highs72,72,72,72, eight distinct low owners degree6, link Euler−88. Exact all-graph proof separately section4; finite controls not used as unbounded inference. Paper-level proof, no general CFMP claim.
