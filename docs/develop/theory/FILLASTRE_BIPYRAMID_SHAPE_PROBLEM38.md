# Shape spaces of the octahedron and every regular bipyramid: Fillastre–Izmestiev Problem 3.8

## Target and priority

François Fillastre and Ivan Izmestiev, *Shapes of polyhedra, mixed volumes, and hyperbolic geometry*, arXiv:1310.1560 (2013), Mathematika 63 (2017), 124–183, https://arxiv.org/pdf/1310.1560, printed p.48, Problem 3.8 asks for the surface-area shape space M(V) of the octahedral normal array and the corresponding space for the normals of a regular bipyramid over an n-gon. The authors suggest the octahedral form is independent of type and infer eight facets in the resulting hyperbolic 4-polyhedron. The first suggestion is correct; the asserted expected facet count is not.

We give the complete octahedral hyperbolic metric and combinatorics (12 facets, six ideal vertices, ten ordinary vertices, all dihedral angles right), and an explicit uniform piecewise hyperbolic construction for every n≥3: charts are totally geodesic hyperplane slices of the fixed-direction regular 2n-gon's shape space, described by a unique alternating cycle in a labelled bipartite graph and explicit winner inequalities. No enumeration of all spatial triangulations or unknown geometric data remains in the description. The metric does not depend on the height of the symmetric regular bipyramid. Moreover n≥5 never has a global quadratic form, whereas n=3 and n=4 do.

The original paper §3.2.4 already resolves the triangular-bipyramid shape space (regular right-angled hexagon) and §2.1.2 gives the polygon's classical area formula; §1.2 Theorem 1.38 describes the support irredundancy domain by positive/hyperbolic circuits. All are explicitly credited. Our previous result on general circuit balance (Problem 3.10) is not needed as a new premise: the local surface-area flip rule in original §3.2.4–3.4 suffices for the symmetric octa and n≥5 arguments below. Organization search for Fillastre–Izmestiev and Problem 3.8 found no matching prior implementation; targeted primary search for the octahedral metric, 12-facet answer and projection metric found the original question and slides but no later matching solution. No worldwide-first claim stronger than the bounded screening. This is one original published problem, not separate KPIs for n=4, other n, or the Coxeter example.

## 1. The octahedral shape space is one right-angled 4-polyhedron with twelve sides

The regular octahedron has normal rays N_s=(s_1,s_2,s_3), with s_i∈{−1,1}, all of common norm √3. Use support coordinates for these unnormalized normals; multiplying actual surface area by their common norm is harmless (positive constant rescaling of Lorentzian form and hyperboloid coordinates gives an isometric hyperbolic metric). Index rays lexicographically. Let J be adjacency of the eight vertices of the cube (one sign differs).

There are exactly the following minimal linearly dependent subsets of these eight rays (enumeration of subsets of size 2,3,4 via rank and their one-dimensional dependence; there is no larger circuit in R³):
- Four opposite pairs, positive relation, giving closure inequalities h_s+h_{−s}≥0.
- Two parity tetrahedra, all products s_1s_2s_3 alike, positive relation, giving sum of their four supports nonnegative.
- Eight sets consisting of a cube vertex and its three one-sign neighbors, with that vertex equal to the sum of its three neighbors. These hyperbolic circuits give sum of neighboring supports minus h_s≥0.
- Six cube-square faces, each a (2,2) circuit with coefficients (1,−1,−1,1) in a suitable square order. Their four normals have no extra ray in the positive cone; the coefficient sum is zero in unit normalization.

The exact replay verifies this full list. By original Theorem 1.38, equations (12c), precisely the positive/hyperbolic circuit inequalities describe the closed irredundancy cone. Actual interior changes of simple type cone are four-ray (2,2) flips (only such a circuit can occur as four extreme rays of a pointed 3-dimensional normal cone; all other boundary degenerations remove facets or leave full dimension). All six potential interior flips above have zero area jump by the original local flip law. The open irredundancy cone is convex, hence any two generic simple chambers are joined by a path crossing individual walls and avoiding multiple degenerations. Consequently the area form is globally one quadratic form (as the authors predicted). The existence of non-simple carriers on internal or outer boundaries causes no new expression by continuity.

Compute area on any one simple chamber, for instance at h_i=1+2^i/10000. Each vertex is the intersection of three supported planes, linear in h. The signed polygon area of face s equals N_s·Σ(p_j×p_{j+1})/(2√3), choosing the orientation by its positive area. Direct exact expansion, verified on every actual vertex and face by the replay, gives the form

        A(h) = √3 surface_area(P(h)) = (3/4) h^T (J−Id) h.        (1)

This is also immediate from the cube symmetry and the standard polygon area law; the replay supplies a self-contained computation and checks the circuit list, not an assumption about the original conjecture.

### Hyperbolic model in useful closed coordinates

Translation directions in h are spanned by the three linear Walsh characters s_1,s_2,s_3. Write the remaining five shape coordinates, uniquely modulo translation,

       h(s) = a + b_1 s_1s_2 + b_2 s_1s_3 + b_3 s_2s_3
                   + c s_1s_2s_3 .

The cube adjacency eigenvalues on Walsh characters of degrees 0,1,2,3 are 3,1,−1,−3 respectively; orthogonality gives (1) as

                  A=12(a²−||b||²−2c²).

Put w=√2 c, and define the four vectors

      d_i∈{(1,1,1),(1,−1,−1),(−1,1,−1),(−1,−1,1)}, p_i=b·d_i.

They have sum zero, pairwise dot −1 and squared norm 3; thus Σp_i=0 and ||b||²=Σp_i²/4. Opposite-pair inequalities become a+p_i≥0, while the eight neighbor inequalities become a−p_i±2c≥0. The two positive parity tetrahedra only give a±c≥0; these are redundant because summing the latter eight inequalities in paired form gives a≥2|c|≥0, with a=0 forcing the cone origin. Consequently the actual *projective Klein model* of M(V), in the affine section a=1 of the Lorentz cone, is simply

         Σ_i p_i=0,    −1≤p_i≤1−√2|w|  (i=1,…,4).           (2)

The Klein metric is that of time-coordinate a and spatial coordinates b,w, with Lorentz norm a²−||b||²−w². Equivalently the hyperboloid a²−||b||²−w²=1, a>0, sliced by these same homogeneous halfspaces, gives the isometric standard hyperbolic model. Constant 12 in A has been removed by scaling all coordinates.

There are **twelve** distinct genuine facets: four p_i=−1 and eight p_i=1±√2w. For the first choose p_i=−1 and other p_j=1/3 with w small, so all other inequalities strict; for the second choose nonzero w with the correct sign, p_i=1−√2|w|, and the other p_j=−p_i/3, all others strict for small 0<|w|<1/√2. This directly corrects the original eight-facet expectation.

### All vertices and their types

In either half w≥0 or w≤0 put u=√2|w|. Then 0≤u≤1 (sum the four upper bounds) and (2) is −1≤p_i≤1−u, Σp_i=0. At a vertex with u>0 four independent p-bound inequalities must hold (dimension four), one for each p_i. No p_i can equal both bounds because u≤1. If k of them are at −1, summing yields

               −k+(4−k)(1−u)=0.

For u>0 only k=0,1 are possible. At u=0 the section is the regular octahedron in p-coordinates (intersection of the four-cube with sum=0), whose vertices have exactly two +1 and two −1. Every vertex of the full polytope on w=0 must be a vertex of this section and conversely its six section vertices are full vertices (their p bounds force u=0). Thus the complete vertices are:

- Six with p a permutation of (1,1,−1,−1), w=0. Their spatial Klein squared norm is 1: they are ideal.
- Eight with p a permutation of (−1,1/3,1/3,1/3), w=±√2/3. Their spatial squared norm is 1/3+2/9=5/9: finite.
- Two with p=0, w=±1/√2. Spatial squared norm 1/2: finite.

There is no other vertex, in particular none outside the closed Klein ball. Thus (2) cuts out a genuine finite-volume convex hyperbolic 4-polyhedron (finitely many vertices, all finite or ideal, with compact horospherical sections at its ideal vertices). Its complete combinatorial description is the literal inequality model and the listed sixteen vertex orbits; all faces are found by intersecting active facets.

### All ridge angles are right

Let F_i be p_i=−1; let T_i^ε be p_i=1−ε√2w, ε=±1. Use the inward covectors of their homogeneous inequalities, respectively (1,d_i,0) and (1,−d_i,−ε√2) on (a,b,w). Their dual Lorentz norms (with signature +−−−−) are −2 and −4. The exact ridge pairs in (2) are:
- F_i and T_j^ε with i≠j (24 pairs);
- T_i^ε and T_j^ε for i≠j (12 pairs);
- T_i^+ and T_i^− (4 pairs).

Indeed two distinct F's force p_i=p_j=−1 and the other two +1, u=0; they meet only at one ideal vertex. F_i,T_i^ε never meet because it would force u=2>1. Opposite-sign T's with distinct indices force w=0 and both p=+1, meeting only one ideal vertex. The listed ridge pairs have strict relative-interior witnesses with just their two equalities: for F_i,T_j^+ choose small u>0, p_i=−1,p_j=1−u, remaining p=u/2; for same-sign T_i,T_j choose u strictly between 2/3 and 1, p_i=p_j=1−u, others =u−1; for T_i^+,T_i^− use w=0,p_i=1, remaining p=−1/3. Negative signs follow by reflection w→−w. Every listed pair has Lorentz inner product of its two inward covectors zero, since d_i·d_j=−1 for i≠j and ||d_i||²=3. Thus all 40 actual dihedral angles are π/2. The f-vector is

                    (f_0,f_1,f_2,f_3) = (16,44,40,12),

where f_1 follows from the Euler relation 16−f_1+40−12=0. The replay independently enumerates the exact 4-dimensional cone rays and facet-intersection lattice to verify this, not just the Euler consequence. This classifies the first part of Problem 3.8 completely.

## 2. Full global projection metric for every symmetric regular bipyramid

Now put n≥3 and u_i=(cos(2πi/n),sin(2πi/n)) for i modulo n. Up to positive common scaling (irrelevant for support coordinates), the outward normal array of a symmetric regular bipyramid has the form

                N_i^+=(u_i,s),   N_i^-=(u_i,−s),    s>0,

where s depends on the bipyramid height. The array includes the normals of all regular equal lateral-face bipyramids where that particular height exists; we need not impose any equilateral-triangle height convention. With 2n real supports h_i^+,h_i^−, any corresponding spatial polytope is

   P(h)={(x,z): u_i·x+s z≤h_i^+, u_i·x−s z≤h_i^- all i}.

Let its upper and lower roofs be z_+(x)=min_i(h_i^+−u_i·x)/s and z_−(x)=max_j(u_j·x−h_j^-)/s. The exact horizontal projection is the convex polygon

       D(h)={x∈R²:(u_i+u_j)·x≤h_i^++h_j^- for all i,j}.     (3)

It is bounded when nonempty (the i=j constraints bound it in the plane). Each upper facet projects to its active region of the upper envelope on D; these regions partition D up to zero-area boundaries. Similarly the lower facets. Since every roof slope has the same norm 1/s, each facet area is its horizontal projected area times √(1+s^(−2)). Thus **for every actual positive-volume P in this normal array**

           surface_area(P(h)) = 2√(1+s^(−2)) area(D(h)).      (4)

This is an exact equality of functions on the genuine support domain, uniformly for all normal fan types and all n, not a heuristic projection or approximation. By surface-area continuity it extends to the usual closed support cone, where surface area denotes the corresponding intrinsic-volume continuation (twice area for a planar body, zero for a segment). For example a straight segment of supports mixing with the all-ones interior support gives Hausdorff convergence of the polytopes and their projections to the closed-support endpoint: the Minkowski combination gives the lower containment, while boundedness and convergence of inequalities give upper containment. Thus the limiting polygon area also agrees. This is the metric originally used by Fillastre–Izmestiev.

In particular the underlying domain in h and the translation quotient (horizontal translates change both h^± by u_i·t; vertical translates change them by ±s t_z) are independent of s, as is combinatorial type (change of vertical coordinate is an invertible linear map). Equation (4) differs with s only by a positive global factor, so **the entire hyperbolic shape-space metric is independent of the bipyramid height**.

For explicit support-domain testing, a top facet i is genuine iff there is x satisfying, strictly,

     (u_j−u_i)·x < h_j^+−h_i^+  for every j≠i,
     (u_i+u_k)·x < h_i^++h_k^-  for every k.

These say i is uniquely active on the upper roof and thickness to the lower roof is positive. The same constraints with signs + and − interchanged test the lower facet. All 2n such strict systems being feasible is exactly the full-dimensional irredundant domain. Each is a finite **planar** strict linear system a_l·x<b_l. By strict linear separation it is feasible iff every nonzero nonnegative relation Σ λ_l a_l=0 has Σ λ_l b_l>0: if infeasible, separate b from the open convex set im A+R_{>0}^m, obtaining λ≥0 nonzero, λ^T A=0, λ·b≤0; the other direction follows by summation. Normalize Σλ=1. Extreme relations in this bounded polytope have at most three entries (two coordinate equations plus the normalization; otherwise there is a kernel supported on their positive entries, permitting a small two-sided split). So this is an explicit finite list of linear inequalities from at most triples of planar rows. Replacing strict by weak gives the closure since a strict common support exists and mixing by a small proportion yields all strict inequalities again. This is an alternative, height-independent low-dimensional literal domain description, not an unresolved feasibility condition on spatial shapes.

## 3. Every simple spatial carrier projects to a polygon with exactly 2n sides

For n fixed, every nonzero pair sum u_i+u_j is a positive multiple of one of the 2n evenly spaced unit directions

    w_l=(cos(πl/n),sin(πl/n)),  l modulo 2n.

Indeed u_i+u_j=2 cos(π(i−j)/n) w_{i+j}; a negative cosine adds π to its direction, and a zero cosine gives the zero vector. Every direction occurs (i=j for the even l and adjacent i,j for the odd l). Hence D has at most 2n sides.

Assume P is simple and in the genuine irredundant domain. Each upper facet appears as one of the roofs uniquely on a positive-area planar region inside D (use its strict witness). From such a point follow the ray +u_i. For each competitor j≠i the difference (u_j−u_i)·u_i= u_j·u_i−1<0, so i remains uniquely active for the entire ray; the ray exits bounded D at a point of its boundary. Choose the starting point generically in its open projected region so the exit is not one of finitely many D vertices. The same argument holds for each lower facet using its lower strict system above. Thus every roof label appears on at least one actual silhouette side.

At a relative interior point of a D side the height width is zero. Its unique lift lies in P on a top and a bottom plane. On an open relative side interior these two planes are the only active planes: were an additional plane equality forced along the open side, its lifted 3D edge would be contained in three facets, impossible for a convex 3-polytope with genuine facets. Along one D side label changes cannot occur at a single interior point either. On each boundary piece the active lift is intersection of one top and one bottom plane. If such labels changed at an interior point, by simplicity there could only be a common bottom or common top label (otherwise four facets concur); but for fixed j the direction of nonzero u_i+u_j determines i uniquely. To see this, u_i lies on the unit circle along the ray of the pair sum starting at −u_j; the only nontrivial circle intersection of that ray is unique. Thus the pair change would change boundary direction, contradicting interior of a D side. Equivalently at any side point a rival pair constraint tight there must be parallel to that side (otherwise it would violate the D inequality nearby on the same side), and a change with the common label is impossible by the same fixed-j uniqueness.

At a vertex between consecutive D sides the upper-bottom thickness is again zero and a different pair is active. Precisely one label changes because the lifted point, a vertex in a simple P, has at most three active facets. Two labels cannot both change, and keeping both labels would not change direction. Consequently going once around the boundary gives exactly one upper-index change or one lower-index change at each D vertex. All n upper and all n lower labels must occur; hence there must be at least n upper transitions and n lower transitions. There are at most 2n sides, hence exactly 2n transitions. Each of the 2n possible directions occurs, and each upper and each lower label appears in exactly one contiguous cyclic block. (Their cyclic order is the ordinary order of the u_i: extend disjoint strict-active rays +u_i from the D boundary to a common sufficiently large surrounding circle, inside their unbounded, pairwise disjoint active interiors. The endpoints have angular order of u_i, and disjoint arcs in the annulus preserve circular order. This is optional for the atlas below, which can test the labelled words without assuming the order.)

Thus **every simple carrier projects to a genuine regular-directions 2n-gon, never a polygon with fewer sides**, even though on chamber closures some sides may shrink to zero. This fact also gives the rank reason for why the projection metric in (4) does not lose a shape dimension on a simple chart.

## 4. Exact uniform hyperbolic atlas, as explicit cyclic-pair data

We give a complete, directly usable finite construction of M(V) for any n, without solving spatial normal fan realization for each candidate. Every chart is specified by one cyclic word L=((i_l,j_l):l∈Z/(2n)), with the following finite checks:

1. The nonzero vector u_{i_l}+u_{j_l} is a **positive** multiple k_l w_l, k_l>0.
2. Every upper index and every lower index occurs, and consecutive labels (including last/first) share exactly one index. These conditions automatically force each upper/lower index to occur in exactly one contiguous block, by counting the 2n transitions as in §3. One may also use the increasing cyclic order just proved to reduce the finite word list.

Form the bipartite graph with n upper and n lower labels as vertices and with one edge for each side pair (i_l,j_l). Edges are distinct because their directions are distinct. Consecutive edges share one endpoint; all labels occur. Therefore the graph is connected, has 2n vertices and 2n edges, and has exactly one cycle, which has even length. This is a concrete cycle extracted from actual silhouette incidence, not an abstract unrelated graph.

Let t_l be the planar support numbers of the regular-directions polygon with all 2n side lengths positive. By (3), for this word its support map is

                    k_l t_l = h_{i_l}^+ + h_{j_l}^- .          (5)

The map from h to the 2n edge sums has rank 2n−1, since the graph is connected and its kernel consists exactly of constant upper shift plus the opposite lower shift (vertical translation). Its image is the single alternating relation on the unique even cycle:

                     Σ_{cycle l} (−1)^{position(l)} k_l t_l=0. (6)

Necessity follows by telescoping around the cycle; sufficiency follows by taking an arbitrary support for one graph vertex, solving along a spanning tree, and using (6) for the one remaining edge. Equation (5) thus reconstructs *all* spatial supports uniquely modulo vertical translation, by an explicit linear map on (6). Horizontal translations act as t_l→t_l+w_l·x and are annihilated by the relation because the signed cycle sums of the endpoint labels cancel.

For such a t, retain the chart exactly when the reconstructed supports satisfy the following *linear winner inequalities*:

- for every pair (i,j) whose nonzero sum equals k w_l with k>0, require h_i^+ + h_j^- ≥ k t_l;
- for every zero sum (even n opposite pairs), require h_i^+ + h_j^->0.

The linear map reconstructing h makes these explicit finite linear inequalities in t, independent of the choice of vertical gauge. All 2n planar side lengths must be positive (also explicit linear inequalities below). There is no additional nonlinear or spatial realization check.

Why the reverse construction really works: with these inequalities the polygon D computed by (3) is exactly {w_l·x≤t_l}; the selected constraints attain each line, all other constraints are weaker, and zero pairs place no restriction. In its interior all nonzero pair bounds are strict and all zero pairs strict, so height thickness is positive. At a relative interior point of a selected side, its top and bottom labels are active simultaneously. No other top label can tie there: its cross pair with the selected bottom would then be tight, so either a zero pair contradicts its strict inequality, or its direction must be the same as that side (otherwise a linear constraint could not be tight at an interior side point while remaining valid at both endpoints of the side). For fixed bottom label, direction determines the top uniquely, as above, so such tie is impossible. Similarly no other bottom label ties. On a small inward move the selected top and bottom remain uniquely active and positive thickness holds. As every label occurs, every facet has a genuine strict witness in the interior, and P is a full-dimensional carrier in the irredundant domain. Thus each feasible chart point is actual spatial geometry. A resulting P may be nonsimple away from the silhouette; that does not matter, and a full-dimensional chart consists generically of simple supports. Conversely §3 proves every simple carrier lies in a chart of this construction.

Finally the literal metric in each chart is the planar area form. Put β=π/n. The edge lengths of the polygon with evenly spaced directions and positive sides are

          ℓ_l=(t_{l−1}+t_{l+1}−2 cosβ·t_l)/sinβ,

as follows by intersecting the previous and next supporting lines with line l. The quadratic area is (original §2.1.2)

                Q(t)= (1/2) Σ_l t_l ℓ_l
                    = [Σ_l t_l t_{l+1}−cosβ Σ_l t_l²]/sinβ.   (7)

After horizontal translations the planar area form has signature (+,−,…,−) (classical polygon area theorem in the original paper, also directly diagonalizable by Fourier). Relation (6) descends to its translation quotient and cuts a genuine codimension-one linear subspace. For a nonempty chart it contains a timelike support vector (polygon positive area), so its Lorentz restriction is nondegenerate with one positive direction and one fewer negative direction: this follows by decomposing into a timelike line and its negative-definite orthogonal complement. The quotient space has dimension 2n−3, and its normalized hyperboloid Q=1 has dimension 2n−4, exactly the original M(V) dimension. It is a totally geodesic hyperplane section of the regular 2n-gon hyperbolic shape space (dimension 2n−3), cut by the explicit linear winner inequalities and side-length conditions. Formula (4) multiplies the metric by one harmless positive constant.

This is the promised full metric description: list the finite words satisfying 1–2, use the unique alternating cycle relation and the linear tests to retain the nonempty full-dimensional charts, take their closures on the positive-area hyperboloid, identify boundary points exactly when their reconstructed h agree modulo translations and common positive scaling. All quantities are explicit trigonometric constants of n and finite linear algebra; there is no missing spatial type-cone solution. Every point of the original positive-area closed carrier is a limit of simple supports by convexity/open irredundancy and generic perturbation; the finite chart list ensures it lies in a chart closure. On any original simple chamber the chosen pair word is constant on a sufficiently small neighborhood and (4) identifies its entire quadratic expression with (7) pulled back by (5). Conversely on each full-dimensional chart this one quadratic form holds across any internal spatial flips. Taking the common refinement, both resulting decompositions give identical Lorentz forms and identical identifications of every shared support boundary, hence the same piecewise hyperbolic metric and path lengths as the original M(V). Subdivision or merging along equal metric patches changes no geometry. The atlas is not merely a numerical procedure; it describes each chart as a specified totally geodesic hyperbolic polyhedron and its gluing, uniformly for every n. A separate closed table of the number of all possible words for all n is not needed for this metric description.

## 5. Every n≥5 has genuine unequal area chambers

In n=3 the original paper explicitly proves a global form and regular right-angled hexagon. This holds for any height by (4). In n=4 the array becomes (up to horizontal rotation/scaling and height) the cube normal array of §1, so the result is exactly the twelve-facet right-angled H⁴ just described.

For every n≥5 put θ=2π/n, c=cosθ>0 and d=sinθ>0. In the array of §2 take the four rays

        (1,0,s), (c,d,s), (c,−d,−s), (1,0,−s),

equivalently top indices 0,1 and bottom indices −1,0. They are rank three with every triple independent, and their unique relation has coefficients proportional to (−c,1,1,−c). The norm of every ray is the same, and its sum 2(1−c) is nonzero, so it is an unbalanced (2,2) circuit after normalization.

It is empty. All four have positive horizontal first coordinate; slice their positive cone by x_1=1. In the remaining two coordinates its four extreme points are (0,s),(d/c,s/c),(−d/c,−s/c),(0,−s), a genuine convex parallelogram. Any other normal with positive first coordinate in that cone must have horizontal angular direction in [−θ,θ], by its second-coordinate bounds ±d/c. The regular n-gon then permits only horizontal labels −1,0,1. The two omitted rays at the extreme labels are outside: at maximal y=d/c the cone slice only contains z=s/c and at minimal y=−d/c only z=−s/c, not the opposite top/bottom choice. Any ray with nonpositive first coordinate is outside automatically. Therefore no other V ray lies in the closed cone. Such an empty quadrilateral circuit is an actual possible vertex of a polytope using every V facet: one can use the finite strict support-witness construction of Problem 3.10 (or the following elementary description). Choose for each outside normal three independent vectors in the strict polar cone pairing positively with it, let f(v) be the Euclidean norm of all positive parts of these pairings, and h(v)=f(v). Each outside normal has strict exposing point Σ positive_part(u_a·v)u_a/f(v) by strict Cauchy–Schwarz, while the four extreme cone rays have supports zero and genuine facet witnesses close to origin. Thus all facets genuine and exactly those four meet at origin; a generic small perturbation of other supports resolves any other nonsimple vertex, and either side of the circuit equation produces the two actual simple refinements. The original surface-area flip law gives nonzero rank-one jump because the unit coefficient sum is nonzero. Hence n≥5 never has one global quadratic form. This is consistent with, and demonstrates the necessity of, the separate metric charts in §4.

## Reproducibility and scope

The standalone exact replay `fillastre-bipyramid-shape-replay.py` verifies the full octa circuit list (six balanced flips, eight hyperbolic and six positive circuits), actual polygon area on a simple spatial chamber, exact Walsh Lorentz form, all twelve genuine facet inequalities with redundancy of the parity-tetrahedron pair, exact sixteen vertices including their ideal/ordinary norms, full intersection lattice and 40 right angles. It also verifies the uniform n≥5 circuit relation symbolically and replays literal three-dimensional vertex/facet geometry and exact polygon projection, area and winner-pair graph identities in representative n=3,4,6,8 charts using rational and real quadratic algebraic arithmetic. The all-n atlas and nonconstant-form conclusion are mathematical proofs, not inferred from these finite examples. Original n=3 result and polygon formulas credited. No general higher-dimensional shape-space question, all mixed-volume choices, or unrestricted CFMP geometricity claim.
