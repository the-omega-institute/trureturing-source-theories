# Connected high-owner networks of residual low-star blocks: global ordinary realization and unbounded high rank

## Scope
Follow-up to prior residual low-star family #1765 and exact geometry suppliers/ordinary existence references there. The new class replaces the universal two-high pair by a connected graph of block endpoints, with no requirement that a single high occur everywhere. This is a sufficient actual carrier theorem, not general minimum-six CFMP. It uses the previous exact local three-cell lemma unchanged; no new angle model or assumed simultaneous length solution.

## 1. Network theorem
Let an actual finite orientable face-paired ideal triangulation have unreversed edge stars and all closed vertex links negative Euler characteristic, and a strict fullturn angle allocation. Partition actual owners into a nonempty high set H and private low owners. For each low e require its complete actual star to be the three cells, in physical literal edge order (01,02,03,23,13,12), independently true-reframed,
```
(B,e,e,A,A,B)
(B,B,A,e,A,e)
(e,B,B,e,A,B)
```
for two distinct endpoints A,B in H, with either block role assignment. The cells of these blocks are disjoint; all other cells contain only highs, and are monochromatic or use exactly two highs each with at least two occurrences. Assume the graph on H with one edge A--B per block is connected (loops excluded, parallel edges permitted). Every owner is actual and occurs, no formal unattached vertices.

Then there exists a unique genuine ordinary fullturn hyperideal metric. In particular, every positive generalized fullturn critical metric is ordinary.

Proof: use Feng–Lin Theorem 3.6 and the actual generalized angle extension/convex co-volume of Luo–Yang as cited in #1765. In a flat tetrahedron precisely one opposite pair has angle pi, others zero. Count selected pi slots at each owner with multiplicity; every owner has cap two. Two selected units on any owner force every cell incident to it flat because an ordinary incident angle is strictly positive.

Suppose one high h has two units. For each graph edge incident to h all three cells of that block contain h, so all three are flat. They contribute six units over exactly three distinct owners A,B,e with cap two each, hence exactly two on each. In particular the other high endpoint is saturated. Connectedness propagates to every high. All cells have a high occurrence, hence all cells flat. Their total angle is 2pi times the number of cells, whereas the fullturn target total is 2pi times the number of owners. A strict allocation satisfies 2pi |owners| < 2pi |cells| by summing all four strict vertex budgets of each cell (each slot counted twice). Contradiction. Thus every high has at most one selected unit globally.

Any mono high cell cannot be flat (its selected pair would give two units to one high); any balanced two-high-only cell cannot be flat by the same-owner cap and the prior actual bichromatic cross-split obstruction. For each low block the exact local lemma of #1765 applies: its two high labels have caps one, its private low cap two, and low saturation implies all three cells flat. The old 6 orders × 64 states (true frame cross-split and monotone selected-packet dominance) leave only the two nonempty states with high lengths B<e<A or e<B<A, only third cell flat selected opposite pair slots1,4, and counts (1,1,0). In these states the complete e residual 2pi must lie on two adjacent ordinary slots in each of the first two cells. At original vertex0 in first and vertex2 in second each such sum <pi, contradiction. So all blocks ordinary. Existence and uniqueness then follow from the cited generalized minimizer and strict ordinary co-volume Hessian, with stacked owner restriction injective and convexity. No need for common high lengths or group action.

The same saturation propagation works for any complete disjoint block of k cells involving exactly k owners, each present in every cell, whenever each owner has cap two (all-fullturn). A saturated one forces all saturated. Such blocks can be used as hyperedges on the high set with arbitrary private owners; local residual closure remains a separate requirement, not automatically inferred from equal count.

## 2. Actual all-even-m family with arbitrary odd spoke multiplicities
Use the exact five-cell seed and ordered face-pair records in #1765 section 2 (also literally in replay), with A=0, B=1, low=2. The rows are:
```
A B A A B A
B A B A A B
B e e A A B
B B A e A e
e B B e A B
```
Let m≥2 even, n_i≥1 odd for i=0..m−1, N=sum n_i. For spoke i, make n_i base sheets and name high B_i distinct across spokes; A is central and shared, low e_{i,s} private per sheet. Before adding connectors, shift face record0 by +1 sheet modulo n_i, every other base face record unshifted. Prior #1765 literal signed edge-circuit i0 windings −2,−1,0 for A,B,e imply one unreversed A circuit of length12 n_i, one unreversed B_i circuit same length, and separate unreversed low degree-six circuits. All-n result here uses those proved finite signed windings, not a sample extrapolation.

Open pair record6 (cell1 face2 to cell1 face3) ONLY in sheet0 of each spoke. Its face labels A,B_i,B_i. Add two graft tetrahedra L,R each with A triangle012 and B_i star at3, rows (A,A,B_i,B_i,B_i,A). Use these four literal face pairs, where cells 1 refer to sheet0 and L,R to the new tetrahedra:
```
(1,2;R,0;[3,2,0,1])
(1,3;L,0;[2,3,1,0])
(L,1;R,1;[2,1,0,3])
(L,2;R,2;[1,0,2,3])
```
Only L face3 and R face3 remain open, both AAA. All permutations odd, omitted vertex transported correctly, actual face labels match; the grafts add only balanced highs.

## 3. Exact open gadget and all-n incidence
For n_i=1, an explicit DSU on unordered edge occurrences, ordered endpoints, and corner occurrences verifies:
* all A edge occurrences form exactly THREE strands joining identical labelled slots 01,02,12 of the two AAA ports;
* each strand reverses the literal ordered endpoints between L and R (the three endpoint orbits distinct on either end, with no endpoint reversal within a strand);
* all B_i occurrences are one circuit and have exactly two ordered-end classes, likewise the low owner;
* all 28 corner occurrences form one component.
These are direct assertions in companion replay openCheck, not inferred from projected owner names.

For arbitrary odd n_i the cut i6 has one crossing of the A edge circuit and two of B_i, none of e (literal face labels A,B_i,B_i). Each lifted high circuit is a single cycle by the winding computation; its cuts at sheet0 have cyclic order as base, since one or two distinct cuts have no other cyclic order. The associated directed cut-end arcs project to the same paths between the corresponding base occurrences, possibly augmented by full base circuits. Base circuits return ordered endpoints without reversal, so signed port connections are identical to n_i=1. Removing/replacing record6 therefore gives exactly the open-gadget three A strands, with same literal slots and reversed endpoints, one unreversed B_i circuit, and n_i untouched low circuits. A has total 12n_i+6 occurrences including grafts; B_i same, lows six.

Corner connectivity for all n_i: omit both records0 and6 in the seed corner graph. The exact two components are singleton corner5 (cell1 vertex1) and the other19 corners (indices4t+v). Shifted record0 has corner5→2, 6→0, 7→1; all three endpoints on target sheet are in the big component, while source corners6,7 are big. Hence all big components connected across every shifted sheet and every singleton attaches to a big component. This argument uses only pairs other than6; retaining record6 in other sheets cannot disconnect. Both graft tetrahedra attach to sheet0 big component through the new corner joins; their remaining corner incidence connected to it as in the n=1 open gadget check. Thus all corners within each open spoke form one component.

Close the actual cyclic chain: R_i face3 to L_{i+1 mod m} face3 with p_i fixing vertex3; p_1=[2,1,0,3] transposes0,2, all others p_i=[1,0,2,3] transpose0,1. These are odd and AAA compatible. On the three unordered triangle edge slots each local strand preserves slot, so full circuit on the slots is product of induced p_i. Since m even, that product has the cycle type of the product of two distinct transpositions (all others cancel in even pairs, or conjugate it). It is a 3-cycle. Consequently all A strands over all spokes form a single edge occurrence circuit. After three full tours, each ordered triangle edge's endpoints return under the vertex permutation product cubed, and each tour has m strand endpoint reversals, total 3m even. Thus the actual central circuit is unreversed. No other owner changes. The connected cyclic AAA pairings also join the connected corner components of all spokes.

All faces matched exactly once by odd maps with matching row labels. The literal face-pair topology with unreversed edge stars has closed orientable surface vertex links: each link edge paired once; the link vertices (edge-end orbits) have circular local links given by unreversed edge circuits. One corner component gives one connected link. Actual T=5N+2m; owners E=1+m+N; link F=4T, link E'=6T, link V=2E, Euler characteristic 2E−2T=2−8N−2m<0; genus4N+m. Edge degrees central A=12N+6m, spoke B_i=12 n_i+6, all N lows degree6. All degree≥6.

Strict allocation: set each occurrence of owner E angle/pi =2/degree(E), so each actual edge sum2. In low-block cells at most two low slots at any corner, both 1/3 each, other high ≤1/9 since every spoke≥18; corner sum≤7/9. With one or zero low slots bound is smaller. All high-only graft and base cells corner sum≤1/3. Thus strict fullturn allocation, and theorem of section1 applies.

This is a connected high graph with unbounded distinct actual high labels. For m≥4 and distinct n_i, the spokes have pairwise distinct degrees; the central degree strictly larger and every low degree6. Thus an equitable quotient preserving uniform fullturn and incidence totals cannot merge high spokes, nor merge a high with a low. The previous theorem requiring just two universally present high labels cannot be applied to the actual carrier, and a degree-equitable reduction to that theorem cannot remove the many distinct high owner labels. This does not establish failure of every other prior sufficient condition. The structural theorem itself also allows arbitrary connected high networks without any universal central owner, when realized by actual face pairings; this explicit family happens to have a universal central owner only.

## 4. Exact replay
Companion dec31-cfmp-connected-high-star-network-replay.js constructs actual glued rows for 105 choices of m=2,4,6,8,10 and various odd n_i, 29,430 tetrahedra altogether. It verifies every literal face, parity, exact owner DSU and ordered-end orbit count, corner connectivity, valences and strict integer-multiplied allocation. Exact 88-cell control n=(1,3,5,7), degrees [216,18,42,66,90] plus sixteen 6s, link Euler −134. It also checks the finite open-gadget strands as above. The all-n signed-skeleton and permutation proof is separate from the finite samples. No unrestricted existence or novelty claim; this is a new project-level connected-block theorem beyond #1765.
