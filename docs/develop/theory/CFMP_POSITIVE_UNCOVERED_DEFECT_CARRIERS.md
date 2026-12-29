# CFMP: positive-target singular ordinary-Hessian carriers, including negative-Euler links and a partially ordinary root (Dec30)

<a id="generic-v1"></a>

## Library-first and target
Actual protected dev 80a01398af8dae80a6ebab58716ef5c65ed5a83c; native #48038 CFMPUncoveredDefectCarrier.lean blob1cae8e44237a45764f1e600220858e12d77435a8 proves actual four-tet determinant/rank certificates. Source-theories #1618 CFMP_UNCOVERED_DEFECT_SURJECTIVITY.md blobcf57fe401b1576c60044b6be7ebceb1e275acdc2 proves exact root-local polyhedral tangent when the active determinant normals restricted to owners not covered by ordinary cells are surjective. Its actual four-tet witnesses have zero transverse target components. Source #1607 treats injective joint kernel, #1603 anchored class. Actual protected CFMPBoundaryPeeling and OriginalCosineDeterminantInterface supply original Gram, exact all-slot normal coefficient and compressed owner normal; no new scalar formula claimed. No open CFMP native PR found at initial refresh.

Predefined new question: exhibit an actual finite face-paired carrier, with positive target on every owner (including uncovered transverse owners), and nontrivial joint kernel W=ker B0∩ker A of ordinary Hessian and boundary-defect normals. Stronger: demand some ordinary cells (B0 nonzero) and negative Euler characteristic at every truncated vertex link. This is solved below with an explicit connected 24-tetrahedron carrier, W dimension5 and exact root-local tangent. Earlier torus-link and all-flat genus4 constructions included as transparent intermediate witnesses. The analytic tangent theorem is reused from #1618, not re-claimed; the novel point is its genuine nondegenerate topology, positivity and partially ordinary applicability. No general ordinary target closure or all2π realization claim.

## 1. Building actual tetrahedra by torus flip loops
Use planar lattice coordinates purely to specify face-pairing permutations. A torus triangulation with four lifted vertices p,q,u,v around an edge p-q has two old triangles {p,q,u},{p,q,v}; flipping the edge gives new triangles {p,u,v},{q,u,v}. One layered tetrahedron is indexed (p,q,u,v), old diagonal physical edge01 and new diagonal edge23. The old faces omit2,3; the new faces omit0,1. For out-and-back flip use a second tetrahedron indexed (u,v,p,q): its old/new diagonals reverse roles. Each original triangle reappears after the two flips. Different lifted coordinates identify only by a deck translation of the lattice; a face pair is the actual vertex bijection induced by that translation. This is a finite pairing construction; no assumption that a planar development is injective or that its Euclidean lengths equal hyperideal lengths.

On every such tetrahedron assign actual coshes 2 to the four transverse slots and old/base diagonals, 17 to the temporary diagonal (swap the two opposite slots on inverse tetra). For the original physical Gram, with either order of r=2,o=17,
   Δ=(1+r)(1+o)(16−(r−1)(o−1))=0,
   the two actual opposing raw cosines are −1.
Hence the flat packet has π at the two diagonals and zero at transverse slots. Every coefficient remains >1, a finite positive generalized length panel; common shifted-cosh shortening yields genuine ordinary cells approaching this boundary by known #1438, without changing owner/frame gluing. On each edge owner the target equals π times the number of diagonal occurrences. Exact actual normal in cosh coordinates for the panel with base slot r=2 and temporary o=17 is
   (−864,216,216,−54,216,216).
Reverse relabeling exchanges r/o appropriately. This follows directly from the actual all-slot identity 2 oppNum or twice offdiag cofactor of G. Compressed normal sums repeated slot occurrences, and true-length coordinates multiply every owner column by the positive sinh of its shared length. Thus rank on uncovered owners is invariant under this coordinate change.

## 2. Small positive-target torus and negative-Euler all-flat witnesses
Let U=(1,0),V=(0,1),Z=U+V. Six tetrahedron ordered vertex arrays, via bases (u,v) and row (0,u+v,u,v), use
   (U,V),(U,−V),(Z,−V),(Z,V),(Z,−U),(Z,U).
These correspond to flipping Z, U, V each out-and-back. Actual outgoing faces f=0,1 of tetra t pair to next t+1 mod6 incoming faces g=2,3 by exact translation-matched vertex arrays, given as [t,f,s,g, permutation] (permutation maps each vertex label of t to its label in s):
[0,0,1,3,[3,2,1,0]], [0,1,1,2,[3,2,1,0]],
[1,0,2,3,[3,1,2,0]], [1,1,2,2,[0,2,1,3]],
[2,0,3,3,[3,2,1,0]], [2,1,3,2,[3,2,1,0]],
[3,0,4,2,[2,1,0,3]], [3,1,4,3,[0,3,2,1]],
[4,0,5,3,[3,2,1,0]], [4,1,5,2,[3,2,1,0]],
[5,0,0,2,[2,1,3,0]], [5,1,0,3,[0,3,1,2]].
Reverse mates are inverse permutations. Signs of ordered tetra orientations (+,−,−,+,+,−) make each paired face orientation-reversing. Transport along faces generates exact global-edge/vertex quotients; no edge endpoint reversal since translations preserve nonzero directed edge vectors (also explicitly audited). Actual owner rows in slot (01,02,03,23,13,12):
[0,1,2,3,1,2], [3,1,2,0,1,2], [1,0,2,4,0,2], [4,0,2,1,0,2], [2,0,1,5,0,1], [5,0,1,2,0,1].
Degrees [10,10,10,2,2,2], diagonal occurrence counts [2,2,2,2,2,2]. Thus finite all-flat root at cosh[2,2,2,17,17,17] realizes positive target all2π on this torus-link carrier. Distinct 3 ordinary defect groups paired by literal vertex permutation, rank3 (each uses one unique high column), W dimension3 with B0=0. One connected orientable link with V12,E36,F24, χ0. It is not a negative-Euler hyperideal geodesic boundary carrier.

For a genuine negative-Euler example, double the six tetrahedra by sheet index h∈{0,1}; keep every face gluing as above, but interchange sheet exactly on t0 face0→t1 face3 and its inverse. The translation-derived face permutations are unchanged. The exact quotient has the following 12 rows in doubled order (2t+h):
[0,1,2,3,1,2],[4,1,2,3,1,2],[3,1,2,0,1,2],[3,1,2,4,1,2],
[1,0,2,5,0,2],[1,4,2,6,4,2],[5,0,2,1,0,2],[6,4,2,1,4,2],
[2,0,1,7,0,1],[2,4,1,8,4,1],[7,0,1,2,0,1],[8,4,1,2,4,1].
Nine owners, degrees[10,20,20,4,10,2,2,2,2], diagonal counts[2,4,4,4,2,2,2,2,2]. Connected dual, one orientable vertex link V18,E72,F48, χ−6 genus4, using actual oriented endpoint unions to check no reversal. Hence actual compact truncated tetrahedral topology with negative Euler link, not just the torus model. Cosh[2,2,2,17,2,17,17,17,17]; every target positive (2π or4π), every transverse owner has selected π occurrences somewhere. All 12 panels flat boundary. Six distinct normal rows rank6: high owners5,6,7,8 appear in unique rows, eliminate those first, then the two remaining old/base columns0 and4 distinguish the two remaining rows. Wdim=9−6=3. #1618 gives exact root-local positive-target cone of six independent normals. Exact replay small script includes face transport, oriented-edge DSU, rank and target counts. No all2π conclusion for this genus4 carrier.

## 3. Main stronger partially ordinary negative-Euler witness
Take deck lattice 2Z×Z in the plane, triangulate by four triangles
  [(s,0),(s+1,0),(s+1,1)] and [(s,0),(s+1,1),(s,1)], s=0,1.
There are six unoriented edge orbits. Flip each out-and-back: use first encountered representative pair of incident triangles (lexical here means exact loop order in the replay: triangles in the displayed order, edges in cyclic order); translate opposite face to match the original directed endpoints (or reverse orientation), then use tetra row (a,b,c,d), inverse row (c,d,a,b). Triangle sets are keyed by translations in the actual deck lattice, not mere edge labels. Every outgoing face is paired to the next occurrence of same triangle as incoming face, with last paired to first to close the loop. Exact ordered rows (12 tetrahedra) are:
[[0,0],[1,0],[1,1],[0,-1]],
[[1,1],[0,-1],[0,0],[1,0]],
[[1,0],[1,1],[0,0],[2,1]],
[[0,0],[2,1],[1,0],[1,1]],
[[1,1],[0,0],[1,0],[0,1]],
[[1,0],[0,1],[1,1],[0,0]],
[[0,1],[0,0],[1,1],[-1,0]],
[[1,1],[-1,0],[0,1],[0,0]],
[[1,0],[2,0],[2,1],[1,-1]],
[[2,1],[1,-1],[1,0],[2,0]],
[[2,1],[1,0],[2,0],[1,1]],
[[2,0],[1,1],[2,1],[1,0]].
These specify actual face bijections by the deterministic chronological rule. For exact reproducibility, all 24 paired faces and permutations:
[0,0,1,2,[2,3,0,1]], [0,1,1,3,[2,3,0,1]], [1,1,2,3,[1,3,2,0]],
[2,0,3,2,[2,3,0,1]], [2,1,3,3,[2,3,0,1]], [1,0,4,2,[2,1,3,0]],
[3,1,4,3,[1,3,2,0]], [4,0,5,2,[2,3,0,1]], [4,1,5,3,[2,3,0,1]],
[5,0,6,3,[3,0,2,1]], [6,0,7,2,[2,3,0,1]], [6,1,7,3,[2,3,0,1]],
[3,0,8,2,[2,1,3,0]], [7,0,8,3,[3,0,2,1]], [8,0,9,2,[2,3,0,1]],
[8,1,9,3,[2,3,0,1]], [9,0,10,2,[2,1,3,0]], [9,1,10,3,[0,3,1,2]],
[10,0,11,2,[2,3,0,1]], [10,1,11,3,[2,3,0,1]], [7,1,0,2,[1,2,0,3]],
[5,1,0,3,[1,3,2,0]], [11,0,2,2,[2,1,3,0]], [11,1,6,2,[1,2,0,3]].
Signs alternate between even positive and odd negative; exact parity check. Double by h∈{0,1} again, interchange sheets solely on the pair [1,1,2,3,[1,3,2,0]] and inverse. That pair is all-low, since it joins an inverse-flip new original triangle to the next forward-flip old original triangle. Every other pair keeps sheets. This defines actual 24 tetrahedra and all 48 paired faces. Direct DSU with vertex and oriented-edge flags gives exact owner rows:
[0,1,2,3,1,4],[0,1,5,6,1,4],[3,1,4,0,1,2],[6,1,4,0,1,5],
[4,0,7,8,9,1],[4,0,10,11,12,1],[8,0,1,4,9,7],[11,0,1,4,12,10],
[1,4,0,13,2,0],[1,4,0,14,5,0],[13,4,0,1,2,0],[14,4,0,1,5,0],
[2,0,7,15,9,1],[5,0,10,16,12,1],[15,0,1,2,9,7],[16,0,1,5,12,10],
[9,7,4,17,7,2],[12,10,4,18,10,5],[17,7,2,9,7,4],[18,10,5,12,10,4],
[7,2,9,19,4,9],[10,5,12,20,4,12],[19,2,9,7,4,9],[20,5,12,10,4,12].
All rows are exactly verified by the replay.
The replay gives degrees [20,20,10,2,20,10,2,10,2,10,10,2,10,2,2,2,2,2,2,2,2]; π counts [4,4,2,2,4,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2]. The dual is connected and all global edges unreversed (direct endpoint DSU; also induced translation preserves oriented edge vector). Two connected orientable surface vertex links with (V,E,F)=(22,72,48),(20,72,48), χ−2 and χ−4, genera2 and3. Actual paired-face construction thus has the requested negative-Euler truncation topology.

First full witness: x=[2,2,2,17,2,2,17,2,17,2,2,17,2,17,17,17,17,17,17,17,17]. All 24 cells boundary-flat, 12 distinct defect functions grouped in the out/back pairs within each sheet. Equality of each pair's ACTUAL defect function is exact: row of second tetra is row of first under vertex relabeling [2,3,0,1], replay checks all six slots. Distinct groups have distinct high owner (12 high owners, each confined to its two tetra occurrences); hence their normal projections to these high columns are diagonal with coefficient −54 (cosh coordinates), and rank12. All target components positive from π counts; B0=0, Wdim=21−12=9. #1618 gives exact root-local cone generated by 12 independent actual normals.

Main partially ordinary witness: change ONLY owner3 from17 to2. Its two tetrahedra cells0 and2 become ordinary regular cosh2 with Δ135, all other cells remain boundary-flat. Ordinary covered F owners {0,1,2,3,4} dimension5; actual B0 supported on F, SPD restricted F, hence nonzero and singular (ker dimension16). All other owners except3 remain selected π at least twice. Let α=acos(2/3), the ordinary regular angle. Exact actual cone sums by occurrences:
    k0=2π+2α, k1=4π+4α, k2=2π+2α, k3=2α, k4=4π+2α,
    k_e=2π for e=5,...,20.
In particular every coordinate is strictly positive. The uncovered transverse low owners 5,7,9,10,12 (cosh2) still receive π elsewhere. Moreover an actual nonzero *transverse tangent direction* is achievable, not merely a positive base value: choose the single active defect group containing cell1 (row [0,1,5,6,1,4], with high owner6), set its sqrt-defect parameter s_g=1 and every other s=0, and set the covered variation z=0. The #1618 implicit-function construction tunes D_g=δ²(1+δ), all other active defects δ³, with all genuine cells for δ>0. Its target derivative is C_g a_g. Owner5 is transverse slot03 in that row, occurs once there, is uncovered, and its true-length normal coefficient is 216 sinh(arcosh2)=216√3>0. Thus the achieved first-order target direction has strictly positive owner5 component (and it is outside the covered-coordinate space F). This is a real ordinary approaching path, not independent abstract defect assignment. The remaining 11 active distinct defect groups are independent when restricted to the 16 uncovered owners because each retains its unique high column, still uncovered (none of them appears in ordinary cells). Thus A_U surjective rank11, Wdim=16−11=5. The actual root-local ordinary-target tangent by #1618 is F plus the nonnegative cone of the 11 boundary normals, dimension16 in 21-dimensional target space, with B0 nonzero and genuinely singular. This is a finite positive generalized root approachable by genuine ordinary shared-length metrics via common shortening; no ordinary metric at this exact target claimed. This carrier has low degree-two owners, and target is not all2π. No minimum-six/seven or global CFMP implication.

## 4. Exact controls and scope
Two standalone BigInt/finite-integer exact scripts: smaller six-tet and doubled genus4, and larger two-site torus plus 24-tet double and partial root. The latter reconstructs all 72 base and 144 doubled face transports, actual oriented endpoint and vertex quotients, link tuples, original determinant and compressed cofactors, group identity under actual vertex permutation, unique high normal columns, ordinary coverage and exact positivity of all21 targets. Target formula follows by exact selected π counts and regular α; nothing relies on sampled numerical angle approximation. Repeated owners in each row are retained. The replay prints actual arrays and is the finite certificate. Analytic tangent proof is the independently reviewed #1618, not a new proof. Exact local scope root-local: global target tangent could be larger via other roots/escape; we do not assert convergence without a separate pinning theorem. No native proof or unrestricted CFMP claim yet.

Independent nonauthor review reconstructed the exact 24-cell face transport, directed edge endpoint parity, 21 quotient owner rows, both orientable closed vertex links (Euler −2,−4), exact Gram cofactor tables, ordinary covered rank 5 and 11 unique uncovered high columns. It checked every target strictly positive and the #1618 actual IFT path with nonzero transverse owner5 coefficient 216√3 times the positive group weight. Both exact companion scripts independently passed. This is an actual root-local nonzero transverse tangent with nonzero joint kernel, not unrestricted CFMP or ordinary realization of the boundary target.
