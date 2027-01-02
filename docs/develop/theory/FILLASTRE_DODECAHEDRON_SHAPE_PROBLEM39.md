# The regular dodecahedron's eight-dimensional hyperbolic shape polyhedron: Fillastre–Izmestiev Problem 3.9

## Target, scope and prior priority

François Fillastre and Ivan Izmestiev, *Shapes of polyhedra, mixed volumes, and hyperbolic geometry*, arXiv:1310.1560 (original 2013), Mathematika 63 (2017), pp.124–183, https://arxiv.org/pdf/1310.1560, printed p.48, Problem 3.9, ask for the hyperbolic 8-dimensional shape polyhedron of the normal fan of the dodecahedron and its dihedral angles, in their surface-area metric K=B, d=3. Here the dodecahedron is the Euclidean regular dodecahedron; its 12 outward normal rays are the vertices of the regular icosahedron. A general distorted combinatorial dodecahedron has different normals and is not the single regular normal fan intended in that question.

We give the full literal face lattice up to isomorphism by eight explicit symmetry orbits of vertices in the dual face incidence, the complete f-vector, compactness, an explicit Lorentzian halfspace description, and all seven exact classes of actual dihedral angles. This is not a claim that every distorted dodecahedral fan gives the same geometry. The sibling conjecture 3.5 on separated circuits is an independent problem; do not duplicate its KPI here. Library-first organization search for Fillastre–Izmestiev and the precise question gave no matching earlier branch. Targeted search of primary literature for the original title, Problem 3.9 and dodecahedral shape-space metric found the original question and surveys, not the formula/classification below. Bounded search is not a proof of worldwide priority.

## 1. Exact geometry of the shape carrier

Let R=√5 and φ=(1+R)/2. Order the twelve unnormalized normal vectors by a,b∈{−1,1}, lexicographic order, with three consecutive entries for each pair:

  (0,a,bφ), (bφ,0,a), (a,bφ,0).

Let I be the icosahedral adjacency matrix: i and j are adjacent iff their distinct normal vectors N_i,N_j have inner product φ. The ordered 30 edges (zero-based indices used throughout) are

  (0,1),(0,2),(0,4),(0,6),(0,8),(1,2),(1,5),(1,6),(1,7),(2,3),
  (2,7),(2,8),(3,7),(3,8),(3,9),(3,10),(4,6),(4,8),(4,10),(4,11),
  (5,6),(5,7),(5,9),(5,11),(6,11),(7,9),(8,10),(9,10),(9,11),(10,11).

Each normal has five neighbors. The 20 triangles are exactly the 3-cliques of I. At support h_i=1 for every normal, the intersection P={x:N_i·x≤1} has one vertex for every such triangle and none others. Indeed for each independent triple J the candidate vertex is x_J=N_J^{-1}1; its slacks are all nonnegative exactly for the 20 triangles, and in those cases exactly its three supporting planes are active. The replay verifies every one of the 220 triple choices, skipping rank-deficient matrices, using exact algebra in Q(R). Thus this is the actual regular dodecahedron's simplicial normal fan Δ.

Identify translations by setting the support coordinates h_0=h_1=h_2=0 (the three normals are independent); let t=(h_3,…,h_11)∈R^9 be the gauge coordinates. In formulas with all twelve coordinates one may restore zero entries for those first three. For triangle J, x_J(h)=N_J^{-1}h_J depends linearly on supports. For each edge e=(i,j) of I let J,J' be its two adjacent triangles and define the linear form

  L_e(h) = [ (x_J(h)−x_J'(h)) · (N_i×N_j) ] /
           [ (x_J(1)−x_J'(1)) · (N_i×N_j) ].                       (1)

Numerator and denominator change sign together if the adjacent triangles are exchanged. The denominator is nonzero, and L_e(1)=1, giving consistent inward inequalities; translations cancel from the differences. These are normalized edge lengths on the actual type cone (positive scaling of the ordinary edge lengths). Put r_e as the row of L_e on t and use the 30×9 matrix M of all these rows.

The closure of the type cone in this gauge is exactly C={t: M t≥0}. To see this without assuming any additional inequalities, extend the values h_i linearly on the cones of the fixed complete simplicial normal fan. This gives a continuous positively homogeneous PL function: the pieces on neighboring cones coincide on their common facet, and their slopes differ by the prescribed vector x_J−x_J' perpendicular to that facet. Nonnegative L_e is precisely the local convex bending sign between these cones (fixed by the strictly convex h_i=1). Convexity across every cone facet implies global convexity: along a generic line segment the piecewise-affine slopes are nondecreasing; general lines follow by continuity. Hence the function is the support function of a convex polytope (maximum of the finitely many linear pieces), and its normal fan coarsens Δ. Strict L_e>0 is exactly the original fan; any weakly feasible h is in its closure by adding a small positive multiple of h=1. This proves the exact closed cone, including boundary. It is also the specialization of the original paper's support-function convexity criterion.

The original paper Appendix A.2, Example A.2 (printed p.54), already supplies the regular-dodecahedron area Gram proportional to adjacency−√5Id. We explicitly credit this formula; our contribution is the literal shape-cone inequalities and their full geometric, face-lattice and angular classification, not discovery of the Gram itself. For self-contained reproduction, on this cone surface area is quadratic in h. For each face i, list the five triangle-vertices x_J cyclically (adjacent vertices share two facet labels). Its oriented area magnitude is

  |N_i · Σ_c x_{J_c}(h)×x_{J_{c+1}}(h)|/(2||N_i||).

The orientations are fixed by h=1. All N_i have the same positive norm, so multiplying area by that common norm produces the quadratic h^T A h; direct polygon expansion gives

              A = (5/2−√5)( I−√5 Id_{12} ).

Here I is adjacency (not the identity). Its translation kernel is exactly the column span of N=(N_i^T)_i (also checked by A N=0). The Lorentz signature on the gauge follows from the original paper Corollary 2.9 (one positive and eight negative), since the common positive scaling of area is immaterial. Equivalently B=A restricted to the last nine coordinates is its nonsingular 9×9 Gram. Original §3.1 identifies shape space with hyperbolic polyhedron

             H(Δ) = {t: t^T B t=1, Mt≥0, time sheet containing [1]}.   (2)

In this expression [1] means the h=1 translation-gauge vector, positively rescaled to unit norm. Equation (1) and the explicit normal list are one closed-form finite description of every hyperplane and its orientation; (2) is the actual asked hyperbolic metric, not merely a combinatorial analog.

## 2. Dual face-lattice certificate and compactness

The normalized edge covectors r_e all satisfy r_e(t_*)=1 for t_* the h=1 gauge vector. They span R^9 (checked by exact rank), so their convex hull Q=conv{r_e} in this affine 8-space is full-dimensional, and the cone C is its homogenized dual under nonnegative pairing. The cone has no line because M has rank9. Its extreme rays correspond bijectively to the facets of Q. The full face lattice of Q is recorded by the following eight facet representatives (each row gives the literal vertex indices r_e, in the edge order of §1), with orbit size, facet-ridge count, and q value on the corresponding primal ray normalized by h_3=1.

  0,1,2,3,4,6,9,12,13,14,15,20,21,22,23     |20|30| (105−45R)/4
  0,1,2,3,4,6,9,14,19,23,24,28,29            |60|22| (65−25R)/4
  0,1,2,3,4,6,9,14,22,24,25,26,27,28         |30|31| 10−3R
  0,1,2,3,4,6,9,15,23,29                     |60|10| (215−93R)/4
  0,1,2,3,4,6,9,24,26,29                     |60|10| (95−37R)/4
  0,1,2,3,4,6,10,19,20,21,22,23              |30|12| (35−11R)/2
  0,1,2,3,4,12,15,21,23,29                   |12|10| 30−25R/2
  0,2,6,10,11,19,23,25,26,27                  |6|25| 15+5R

All orbits are for the full 120-element icosahedral symmetry group. It can be generated without any group-theory software by extending each of 20 target triangular face choices times six orderings of a reference triangle to its neighbors. The exact replay checks the 120 permutations distinct, bijective, and preserving ALL inner products among the twelve normals. Because the normals span R³, each such permutation is induced by a genuine orthogonal transformation. It acts on the thirty edge covectors by the corresponding symmetry (normalization by h=1 is invariant), preserving the area form and the full generalized cone.

For completeness the finite certificate is not an inference from a numerical hull finder. Here is its exact algorithm. Twice the gauge matrix M has entries {0,−φ,1+φ}, in Z[φ] with φ²=φ+1. For each representative row-set f, find eight rows and eight columns giving a nonzero 8×8 determinant in this ring. The cofactor vector of the corresponding 8×9 rows spans their orthogonal complement. Its pairings with all 30 rows have one sign or zero, and zero exactly at the indices f (explicit exact verification). Therefore f is a genuine facet of Q: the rows span an affine 7-plane and every other row lies strictly on one side. The same holds throughout its orbit by true symmetry. Different representative orbits are disjoint as checked; their union gives 278 actual facets.

To prove exhaustiveness, enumerate all ridges of each verified representative facet. Project onto its eight independent columns; this is an injective linear map on its span, separating every affine subspace and preserving all facet/ridge tests. The affine dimension is seven. A ridge is determined by seven linearly independent rows (affinely independent because the original rows lie in r(t_*)=1), so choose every 7-subset J of its vertex list. For each additional row j, the sign of the oriented 8×8 determinant of [J,j] tests which side of the corresponding candidate affine hyperplane that row lies. At least one determinant nonzero is equivalent to rank seven for the rows of J here. If the nonzero determinants have the same sign, collect every row where the determinant vanishes; this is exactly one supporting ridge. Otherwise no ridge arises from that basis. Precomputing determinants of all increasing 8-subsets gives exactly 11,400 exact determinants across the eight representatives; permutations recover their signs. The test discovers every actual ridge because every affine 6-dimensional ridge contains seven independent rows. The algorithm verifies that each such ridge belongs to another distinct certified facet of Q (exactly two in our list). Their distinctness follows also from their different complete zero index lists. Since a ridge of a convex polytope lies in exactly two facets, and the facet adjacency graph of any convex polytope is connected, a nonempty collection of actual facets closed under all ridge adjacencies is the entire collection. This proves there are no missing facets of Q. Every determinant uses exact fraction-free Bareiss arithmetic in Z[φ], with ring division checked and signs checked by comparison of rational squares. No floating-point inputs or oracle are used by the sealed replay.

Every one of the 278 primal extreme rays is timelike, because the eight listed orbit-representative area values are strictly positive. They are on the same time sheet as the h=1 interior point: along a segment from the interior cone to a ray the surface area is always positive away from the endpoint, so timelike orientation cannot change. Since there are finitely many timelike rays, their positive hull projectivizes to a compact hyperbolic polyhedron. In particular no ideal or hyperideal vertices occur. This is a substantive geometric part of the classification, not something one can infer solely from the original dodecahedron being compact.

## 3. Full combinatorics

Every face of a finite convex hull is the intersection of the facets containing it. Generate all intersections of the 278 literal facet vertex sets, starting at the full set of 30 indices; the empty set occurs. All 30 singleton sets occur, so each row r_e is indeed a vertex and each inequality (1) is a genuine facet of H(Δ). This gives the entire face lattice, not only a vertex/facet count. The exact replay calculates dimensions via longest proper-inclusion chain starting at the empty face (equivalently intersect a facet that strictly decreases the current face and recurse), valid because every face interval in a convex polytope face lattice is graded by dimension +1. Output:

  dimension       0      1      2      3      4      5      6      7
  Q             30    375   2192   6105   8812   6616   2340    278
  H(Δ)         278   2340   6616   8812   6105   2192    375     30

There are 26,750 faces including the empty and full faces. The incidence is reversed by cone polarity. The eight symmetry rows in §2, together with their explicit group action and intersections, specify the labelled combinatorial type completely.

## 4. All seven classes of dihedral angles

For two genuine wall facets sharing a ridge, let f_i,f_j be their covectors r_i,r_j. The gradient inward to f_i≥0 in the hyperbolic tangent metric at a common boundary point is −B^{-1}f_i^T (because the Riemannian tangent form is −B). The interior angle is supplementary to the angle between the inward gradients. Thus, letting G=M B^{-1} M^T,

           cos Θ_ij = G_ij / sqrt((-G_ii)(-G_jj)).             (3)

The exact Gram has diagonal D=−(91+41√5)/40 for every facet; consequently (3) is −G_ij/D. The 435 unordered facet pairs decompose under the same symmetry group into eight orbits. The pair (0,1) has orbit size 60, is not a ridge incidence (dual two-point set is not a face; the smallest containing dual face has five vertices), and so its formal normal-angle value is not a dihedral angle of (2). Every other orbit consists entirely of actual ridge-adjacent pairs, exactly 375 such pairs as above. The complete angular list, representatives in zero-based edge labels, is

  pair     multiplicity   interior cos Θ
  (0,2)       60         −(39+9√5)/124
  (0,9)       60          (13+3√5)/62
  (0,10)      60          (8+9√5)/62
  (0,12)      60         −(7+4√5)/62
  (0,14)      60          (1+5√5)/124
  (0,18)      60          (11−7√5)/124
  (0,27)      15          (√5−6)/31.

All values lie strictly in (−1,1) (exact radical inequalities). The angles are their arccos; the signs are important here, not just squared cosines. The replay obtains the actual Gram from the area formula, verifies its invariance over all 120 symmetries, checks the complete eight pair orbits partition all 435 pairs, and certifies the table and each incidence from the complete face lattice. No right angle appears; it is neither the all-right hyperbolic polyhedron obtained from an unrelated Euclidean fan nor a Coxeter-angle assumption.

## Evidence and boundary

Accompanying standalone exact replay `fillastre-dodecahedron-shape-replay.py`: standard Python + SymPy, no numerical computation or external data. It reconstructs the actual twelve normals, twenty triangles, thirty edges, polygon-area quadratic form and literal wall forms; certifies actual three-dimensional incidence; verifies group action and all 278 dual facets, 11,400 determinant support/ridge tests, eight timelike representative vertices, every one of the 26,750 face intersections and all seven angular orbits. The proof of completeness uses exact ridge closure and convex-polytope connectivity, not an assumption that a search found every facet. This gives a complete geometric and metric answer to the stated regular-dodecahedron problem. It is one public open question, independent of Conjecture 3.5, not a claim of unrestricted CFMP geometricity, global mixed-volume metric classification, or numerical volume of this 8-polyhedron (not asked in Problem 3.9).
