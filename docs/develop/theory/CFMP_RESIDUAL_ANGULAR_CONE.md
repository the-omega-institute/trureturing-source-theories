# Residual angular matching cone: exact weighted capacity test and a new five-cell ordinary min6 witness

## Scope and actual prior
Following #1715 ordered flat-packet dominance, #1725 transverse switch, #1729 truncation corner dominance, repeated-side/Monge side-sum theorem, and #1746 order-free six-row side circulation (native #48152 exact local interface), use actual strict-positive generalized fullturn framework and actual owner occurrence atlas. Source-theory #1701 selective cross-safe/#1709 equitable quotient, earlier global orbit saturation, #1409 saturation and Feng–Lin arXiv:2610.25217v3 Thm3.6 positive generalized minimum/Luo–Yang convex co-volume existence credited. The protected OriginalCosineDeterminantInterface blob5313a9497d36d1cd06d045384b201594656a0f55 supplies actual local possible-flat control. New theorem is exact weighted fractional-matching capacity characterization of the residual strict ORDINARY angle allocation of a proposed flat state, not a claim that feasible angle allocation alone produces metric. Concrete actual five-cell min6 carrier requires this test beyond the previous full transport AND additive side-cone relaxation (explicit feasible exact side primal), and beyond old cross-safe/equitable/group conditions. No general CFMP/world-first claim. Standard fractional matching and convex separation reused.

## 1. Actual residual angular allocation
For a finite actual face-paired ideal triangulation with strict fullturn angle structure, positive generalized critical metric has either ordinary cells, all six angles positive with each local vertex's sum strictly below π, or nonordinary generalized flat cells with exactly opposite pair angles π and four others zero. Retain ALL literal occurrences, including repeated actual owner labels within a cell. Proposed flat state chooses one opposite pair in every flat cell. Let k_e be actual count of selected π slots for each owner e; necessarily integer 0≤k_e≤2. Let O be remaining proposed ordinary cells. In normalized π units, their required residual owner masses are y_e=2−k_e. If any actual owner has no occurrence in O, then y_e must be0. If it occurs in O, then y_e>0 by actual positive angle at each ordinary occurrence. Thus saturation forbids ordinary incidence of k_e=2, and conversely lack of ordinary incidence forbids y_e>0. These are checked explicitly, not hidden positivity assumptions. Denote E_O the set of owners actually appearing in O. For empty O, residual feasible iff all masses zero, but nonempty all-flat critical state with strict original angle structure impossible by prior saturation argument.

We characterize whether there exist literal ordinary slot allocations x_{t,s}>0 in all O cells with each local vertex's incident three slot sum<1, and exact owner totals y_e for E_O. The hyperideal ordinary angle constraints are precisely the strict positive dihedral-angle polytope at the local level (we only need their necessity). No actual globe-wide length feasibility is inferred.

For a cell t let P_t be local polytope in ℝ⁶, variables on literal K4 edges, with x_s≥0 and each local vertex incident sum≤1. This is the nonnegative fractional matching polytope of K4. Its ordinary strict allocation region is its interior in ℝ⁶, since every defining inequality can be strictly met at a small constant vector, and equality in any inequality is boundary. Let Q_t push literal slots to actual owner totals (one unit coordinate per slot, including repeat). The attainable closed ordinary residual vectors form
```
P = Σ_(t∈O) Q_t(P_t)
```
in ℝ^{E_O}. This compact convex Minkowski sum is down-closed in nonnegative orthant: to decrease one owner total, proportionally reduce that owner's present allocated slot values until the desired total is reached, preserving all vertex upper constraints and leaving other owners unchanged (zero already no reduction needed). Repeated owner occurrences do not alter this proof. The map Q on product of all P_t into ℝ^{E_O} is surjective as a LINEAR map because every owner of E_O occurs in at least one literal slot, so image full-dimensional (including one small strict local vector with neighborhood).

The image of the product of strict interiors is exactly int P. Proof: a surjective linear map is open (choose a linear right inverse), so an interior preimage maps interior. For converse choose strict preimage x0 small constant, image c. For y∈int P, y=c already done; otherwise slight extension y'=y+ε(y−c) still belongs to P. Choose any closed preimage x' here. Then y is strict convex combination of c and y'; corresponding preimage lies in strict local interiors, because every strict inequality at x0 remains strict in combination with closed feasible x'. Thus exact strict residual allocation iff y∈int P in dimensions of E_O. Ordinary proposal's external zero-incidence owners must separately have y=0.

## 2. Exact weighted matching support criterion and certificates
For w∈ℝ^{E_O}, support functions add over cells:
```
h_P(w)=Σ_t h_t(w),   h_t(w)=max_(x∈P_t) Σ_s w_owner(t,s) x_s.
```
For positive target y, interior membership iff w·y<h_P(w) for EVERY nonzero w. It is enough to test w≥0: with w_+=max(w,0) coordinatewise, down-closure gives h_P(w)=h_P(w_+) (set negatively weighted entries zero in any maximizing vector); if some w_e<0 then w·y<w_+·y when y positive. If w_+=0, h_P=0 and w·y<0. The remaining cases are exactly nonnegative w. Necessity is also direct: actual ordinary angle allocation gives strict vertex budgets and positive literal slots; its image is interior. Conversely if these strict inequalities hold for all nonzero w≥0, they hold for all nonzero w, so y neither outside nor on boundary by finite-dimensional supporting-hyperplane separation.

**Exact local support closed form.** Put u_s=w_owner(t,s)≥0. In K4 the extreme points of fractional matching polytope comprise integral matchings and half-valued odd cycles disjoint from matching edges; for K4 the only possible odd cycle is triangle. Short elementary proof: remove all edges with weight1 (they occupy endpoints and no other positive edge meets them). Consider component of fractional support (0<x_s<1), v vertices,e edges. Perturbations preserving tight vertex sums are governed by at most number of tight vertices independent linear equations in positive fractional edge variables. If e exceeds that number, some nonzero direction yields small ± feasible motion (inactive constraints strict), contradicting extremality. For a tree, e=v−1 and at least two leaves slack (their sole fractional edge<1), so impossible. If e>v impossible. If e=v (connected unicyclic), all vertices tight; no leaves, hence simple cycle. Even cycle admits alternating ± motion; odd cycle tight equations force each edge=1/2. This proves necessity for extremes and all listed matchings/triangles are feasible, so suffice to maximize. On K4 nonnegative weights allow completion of a singleton matching by its opposite edge (even weight zero), hence
```
h_t(w)=max{ w_(01)+w_(23), w_(02)+w_(13), w_(03)+w_(12),
            (w_(01)+w_(02)+w_(12))/2,
            (w_(01)+w_(03)+w_(13))/2,
            (w_(02)+w_(03)+w_(23))/2,
            (w_(12)+w_(13)+w_(23))/2 }.
```
Every w_slot is actual owner weight, NOT distinct local label weight; repeated slots appear with multiplicity. The equality remains exact.

Thus the complete weighted strict residual criterion is y_e=0 outside E_O, y_e>0 on E_O, and for every nonzero w≥0 on E_O,
```
Σ_e w_e (2−k_e) < Σ_(t∈O) h_t(w).
```
A single weighted equality or greater left side excludes actual state exactly. For w indicator of a subset S, local capacity equals 2 if its selected slot graph contains an opposite pair, else 3/2 if it contains triangle, else1 if nonempty, else0. The reason is any pairwise adjacent set of K4 edges either shares common endpoint or forms a triangle. Subset tests are only necessary, no assertion they suffice for the full weighted criterion.

Equivalent rational linear exclusion certificate can use local vertex weights p_(t,v)≥0 with p_(t,u)+p_(t,v)≥w_owner(uv) for every ordinary literal edge (fractional matching LP dual). Then h_t≤Σ_v p_(t,v). If Σ_e w_e y_e≥Σ_(t,v)p_(t,v) with nonzero w≥0, strict ordinary vertex budgets contradict. At least one p>0 because w nonzero on E_O with incidence. Conversely local fractional matching duality supplies minima attaining h_t, so every weighted obstruction admits such a certificate. This is a genuine exact residual angular capacity test, complementing earlier side-length circulation and min-cut work rather than asserting length-solution sufficiency.

## 3. Finite exact decision without any continuum LP oracle
The seven capacity pieces per cell are homogeneous rational linear in w. Multiply each by2 to get integer coefficient vector (opposite pair row has ℓ1=4 counting multiplicities, triangle row ℓ1=3). Partition nonnegative weight orthant by comparisons of these pieces for every ordinary cell. On each closed region choose a largest piece for every cell (ties any); then h_P−w·y is linear. Normalize nonzero weights by Σ_e w_e=1. Each region intersected with this simplex is a bounded rational polytope. If strict inequality fails somewhere, it fails at one of the region's vertices by linear minimization; therefore finite rational weight tests suffice. This remains true if region lower-dimensional; a vertex is still determined by d−1 linearly independent active homogeneous comparison/nonnegativity rows plus normalization, where d=|E_O|, otherwise a nonzero tangent direction gives a segment. The underlying homogeneous cone's extreme ray has a nonzero integer cofactor vector from those d−1 rows, oriented nonnegative. Unit nonnegativity rows ℓ1=1, difference of doubled pieces ℓ1≤8. By Hadamard on each (d−1)-minor, primitive ray coordinates have magnitude ≤8^(d−1) (d=1 empty minor1). Thus if full weighted strict condition fails there is a witness with nonnegative integer weights not all zero, every coordinate ≤8^(d−1). Explicit uniform finite test; no efficiency or polynomial-time claim.

Use as additional necessary pruning in actual state exclusion: combine with all previously proved order/packet/side constraints and owner cap/saturation. If all proposed nonempty flat states are eliminated, actual strict original angle structure yields positive generalized critical minimum by Feng–Lin Thm3.6; any flat metric would induce surviving actual state with strictly feasible residual ordinary angle allocation, impossible. Hence ordinary, unique by global convexity and positive ordinary local Hessian with injective stacked literal restriction (every actual owner occurs). Actual isometric lateral gluing from common lengths and 2π cone-angle closure. This is a sufficient metric theorem but residual matching cone alone is an angular relaxation.

## 4. Actual five-tetrahedron non-equitable min6 witness
Use physical local edge order (01,02,03,23,13,12), literal face pair records (t,f;s,g;p):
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
All 20 original faces matched once, odd p and p(f)=g; dual connected. Signed actual ordered-end unions unreversed and degree-two endpoint adjacencies give circular vertex-link stars. Literal owner rows:
```
0 1 0 0 1 0
1 0 1 0 0 1
1 2 2 0 0 1
1 1 0 2 0 2
2 1 1 2 0 1
```
Actual degrees (12,12,6). One closed connected orientable vertex link with20 corner triangles,30 sides,6 vertices, χ−4 genus3. Strict equal-share allocation 2π/degree, max corner10π/12=5π/6<π, exact owner totals2π.

Canonical actual owner-labelled shapes under all24 true vertex permutations:
```
001001,001011,002121,002121,012112.
```
Any equitable owner partition can group only equal-degree owners (summing equitable orbit counts gives equal total degree), so sole possible nontrivial block is {0,1}. It is NOT equitable: the first two cells are exactly the two all-mono shape cells of the block containing 0,1, while each other cell contains owner2. Across their only six-slot stabilizer orbit the actual total counts of 0 and1 are 7 and5. No refinement into multiple equitable classes can repair unequal aggregate counts. Thus previous equitable shape criterion only singleton blocks. The eventual sole candidate below, cell4 pair1 (actual distinct owners1,0), lies in unique shape012112 and can genuinely be flat locally: true reframe [1,0,2,4,3,5] at owner coshes x0=100,x1=3,x2=2 gives (r,a,b,o,c,d)=(3,2,3,100,2,3), N=−749,D1=D2=57,N²−D1D2=557752>0. Thus earlier universal cross-safe/singleton shape saturation do not rule out this split. Any global automorphism preserves owner2 by degree and cannot swap 0 and1 since mono shape count7≠5. It fixes owner labels and this unique shape cell; old group orbit saturation only π per selected owner, also fails. No claim every other sufficient theorem fails.

### Full previous state and side-cone relaxation actually survive
Exact exhaustive replay over six owner orders with all earlier actual rank/cross/π-cap/saturation conditions, fully interleaved six-slot switch+monotone closure, complete repeated-coordinate side reachability, and entire common-opposite Monge pair-sum descending closure gives exactly ONE nonempty state: order2<1<0, cell4 flat pair1 (owners1,0 selected), all other cells ordinary, k=(1,1,0). Counts in lex orders012,021,102,120,201,210: 0,0,0,0,0,1.

Crucially the **entire previous additive truncation side cone** for this state is feasible, not merely lacking an attempted circulation. Use 18 rank signature variables indexed by lexicographic triples (a,b;o), 0≤a≤b≤2, o=0,1,2. Take the exact rational vector (integer numerator/4):
```
12 15 28 10 12 20 7 7 9 8 9 12 5 7 9 4 6 6
```
It satisfies all 288 linear inequalities: side positivity≥1; every certified weak side-order comparison from the full repeated-coordinate rank triple closure; all common-opposite Monge pairing inequalities; every strict ordinary side triangle row normalized≥1; every flat side row weak≥0. The replay verifies every row via integer multiplication by4, not any LP oracle. Consequently no rational Farkas circulation of these earlier linear cone constraints can exclude this state. This vector is only a feasible side-cone model, not actual geometric side lengths.

### Exact new angular certificate
Selected flat cell4 contributes one π to owners1,0, none to owner2. Owner2's actual residual normalized target is2. Its literal ordinary occurrences are EXACTLY four:
* cell2 slots1,2 = edges02,03, adjacent at local vertex0;
* cell3 slots3,5 = edges23,12, adjacent at local vertex2.
Cells0 and1 have no owner2 occurrences, other two owner2 slots are transverse in flat cell4. In each ordinary listed cell, the two owner2 angles sum STRICTLY belowπ by actual local vertex budget (and third angle positive), so all its residual ordinary occurrence sum strictly below2π. Contradiction. In weighted criterion w=(0,0,1) (actual owner IDs), h_t=1 in each of the two ordinary cells,0 in other two, target w·y=2 equals total capacity2, forbidden strict. This is also a direct local dual certificate p=1 at the indicated corner of each cell, all other p=0. No lengths, weights or owner order needed for this final obstruction. Thus the sole prior state cannot occur; all other states already eliminated; genuine ordinary unique fullturn metric follows. This explicitly advances beyond the previous entire additive side cone, not just the local transport implementation.

## 5. Exact replay
Standalone `dec31-cfmp-residual-angular-cone-replay.js` (hosted actual PASS) verifies all 20 pairings and60 signed endpoint adjacency degrees, actual connected link/dual and unreversed owner rows, Euler−4 strict integer allocation10/12, canonical shapes, all six owner order prior state tests and residual capacity count, all288 prior side-cone inequalities on exact integer/4 primal, equitable mono counts7/5, exact actual residual owner2 occurrences, and BigInt possible local flat N−749,D1=D2=57. No numerical LP used in final proof or replay, no compiler/remote. Exploratory log-cosh cone search did not produce a new carrier; its separate potential invariants are not needed or claimed here.
