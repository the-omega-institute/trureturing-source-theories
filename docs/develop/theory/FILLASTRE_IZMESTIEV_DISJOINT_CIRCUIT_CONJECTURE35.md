# Fillastre–Izmestiev Conjecture 3.5: nonlocal dihedral angles for disjoint and arbitrarily separated circuits

## Exact target, priority and scope

François Fillastre and Ivan Izmestiev, *Shapes of polyhedra, mixed volumes, and hyperbolic geometry*, arXiv:1310.1560, originally 6 October 2013; published Mathematika 63 (2017), 124–183, https://arxiv.org/pdf/1310.1560, printed p.47, Conjecture 3.5. In the setting of a polytopal fan with exactly two nonsimplicial cones (full-rank nonpositive circuits), the authors predict that the four chamber dihedral angles can be nonright even if the circuits are disjoint and far apart; changing a vector outside their union can change the angles. We prove both assertions, with arbitrarily large separation in actual primal and dual incidence graphs. The lower-dimensional metric used throughout is the authors' own surface-area shape metric (K=B, d=3), not an angle assignment on an artificial graph and not the interior dihedral angles of the Euclidean source polyhedron.

Library-first protected source search for Fillastre–Izmestiev and the exact conjecture returned no matching result; the recent CFMP work on flat-interface complementarity and angle cones is a different geometry. Primary literature search for the exact title, conjecture number and nonlocal-angle claim found the original paper, slides and published versions, but no later primary solution. Do not treat a bounded search as a certificate of global priority. This is one public problem, not separate KPIs for the explicit example, arbitrary separation, and cone-singularity companion.

Main inputs (all from original paper): Corollary 2.9 says surface area on a simple type cone has signature (+,0,0,0,−,…,−), with translations as kernel; §3.1 identifies q=1 in its translation quotient with hyperbolic space. §3.4 (p.45–47, Figs.22–23) describes the four local type cones of the two independent quadrilateral circuits and rank-one change of q across either flip; it explicitly recalls that the change is zero iff the coefficient sum of the unit-normal circuit is zero (p.47). We use these as proved classical inputs. The new proof computes actual metrics and exhibits nonlocality, including far-separated examples. For clarity, some formulas use unnormalized normals N_i and support coordinates h_i; the author's unit-normal coordinates are h_i/||N_i||, an invertible diagonal change, and circuit covectors are changed by the dual map. All metric and angle comparisons are coordinate-invariant.

## 1. Dual Gram formula

Let P(h)={x in R³ : N_i·x ≤ h_i}. At a simple polytope with a fixed labelled incidence type, each vertex is the intersection of three planes and thus linear in h. On a fixed face the cyclically ordered vertices p_1,…,p_m give its area as the absolute of

  N_i·Σ_j(p_j × p_{j+1})/(2||N_i||).

The sign is constant on the type cone. Summing the signed expressions gives a homogeneous quadratic area form h^T A h. Fix a linear translation gauge to obtain its nonsingular Lorentzian matrix B; e.g. set three support coordinates whose normals are independent to zero. At a timelike h on two circuit walls f=g=0, their normal vectors in the hyperboloid are B^{-1}f and B^{-1}g, using covectors in the gauge. They are tangent since B(B^{-1}f,h)=f(h)=0, and spacelike (negative q norm). Thus the squared cosine of the chamber angle is

  cos² Θ = (f^T B^{-1}g)² / [(f^T B^{-1}f)(g^T B^{-1}g)].   (1)

The interior versus exterior sign is immaterial after squaring. At linearly independent walls that actually meet at such a point, the denominator is positive and the ratio lies in [0,1).

## 2. Fully explicit nine-facet witness, changing one vector only

Use indices 0,…,8. In cyclic order (a,b)=(1,1),(-1,1),(-1,-1),(1,-1), set N_0,…,N_3=(a,b,1), N_4,…,N_7=(a,b,−1). In system I let N_8=(1,0,0), in system II N_8=(24/25,7/25,0). Both are unit. Supports are h_0=…=h_3=1; h_i=1+(N_i)_x/10+(N_i)_y/20 for 4≤i≤7; h_8=3/4. All are positive, giving an interior point at the origin; the first eight inequalities bound the polytope. Direct exact incidence (rank-three intersections and nonnegative slacks) gives in both cases the list of maximal active facet sets:

  0123, 015, 038, 045, 048, 126, 156, 236, 367, 378, 4567, 478.

Every facet occurs, the two quadrilateral normal cones are disjoint-support circuits, every triple within each circuit independent, and the other ten points simple. Thus the literal labelled fan is unchanged combinatorially when the ninth vector is changed. All nine inequalities define genuine two-dimensional facets (each has ≥3 noncollinear consecutive vertices; also the listed cones make each normal an extreme ray). The vertex supports have exactly the two equations

  f=h_0−h_1+h_2−h_3=0, g=h_4−h_5+h_6−h_7=0.

Changing h_0 by ±t and h_4 by ±t independently gives the four simple local refinements, for sufficiently small t>0. The replay checks t=1/100, every feasible rank-three intersection has exactly three active planes, all 14 vertices per chamber, and the same feasible triples for each corresponding sign pair in the two systems. It checks the feasible sets for all sufficiently small positive t by linear slack signs at t=0. Non-simple vertex flips introduce no other wall locally; this also follows from the cited §3.4. Since the normalized circuit is balanced (both sums of two coefficients agree), q has no change through either wall, consistent with the direct four-chamber replay.

Set gauge h_0=h_1=h_4=0 (the three normals independent). Free order is (h_2,h_3,h_5,h_6,h_7,h_8); f=(1,−1,0,0,0,0)^T, g=(0,0,−1,1,−1,0)^T. In all four chambers system I has B

  [−R/4, R/4, 0, R/4,0,0]
  [R/4,−R/4,0,0,1/4,(R−1)/2]
  [0,0,−R/4,R/4,0,0]
  [R/4,0,R/4,−R/4,R/4,0]
  [0,1/4,0,R/4,−R/4,(R−1)/2]
  [0,(R−1)/2,0,0,(R−1)/2,2−2R],

where R=√3. System II differs only in entries (using one-based matrix indices) B_22=B_55=−6R/31−175/2976; B_25=B_52=7R/124+25/124; B_26=B_62=B_56=B_65=−625/1488+25R/62; B_66=15625/6324−1250R/527. Exact inversion in Q(R), verified by multiplication, gives:

  system I: f^T B^{-1}g=(4−4R)/3,
              f^T B^{-1}f=g^T B^{-1}g=−(4+4R)/3;
  system II: f^T B^{-1}g=1600/1299−5000R/3897,
               f^T B^{-1}f=g^T B^{-1}g=−1600/1299−5392R/3897.

Hence respectively (1) equals

          7−4√3,          660625/148996−93750√3/37249.

Both are strictly between 0 and 1 and the second exceeds the first. These are strict exact radical inequalities (compare rational squares), not decimal approximations. The replay independently reconstructs all eight simple refinements, sums the actual polygon areas, checks the translation kernel and inverse, and verifies these values. This proves both the ordinary disjointness and one-vector nonlocality assertions with an explicit small example.

## 3. Arbitrarily distant circuits in a square-section fan

For an integer k≥2 choose k strictly increasing real slopes s_0<…<s_{k−1}, where s_0<0<s_{k−1}. Choose a concave piecewise-linear radius function r(z)=min_i(H_i−s_i z) on a closed interval, positive inside and zero at its endpoints, using every segment and with k−1 strictly positive-radius internal breakpoints. Such an r always exists: take adjacent breakpoints at any increasing positions, assign the left and right endpoint coordinates so the integral of the piecewise slopes −s_i gives zero total change, and pick positive widths with Σ width·s_i=0 (possible because endpoints have opposite signs). Concavity and some nonzero slopes give the asserted positivity. Extend each segment as its supporting line; the lower envelope agrees with r. For each i use all four facet normals

  N_i^0=(1,0,s_i), N_i^1=(0,1,s_i),
  N_i^2=(−1,0,s_i), N_i^3=(0,−1,s_i),

with common support H_i. The actual bounded full-dimensional convex polytope has horizontal cross sections [-r(z),r(z)]² and genuine facets in every band. At the two endpoints the square shrinks to a vertex (the two apex circuits); at each of the k−1 interior knots there are four vertices each with four active planes, formed by two adjacent horizontal directions in each of the neighboring bands. All these quadruples consist of extreme rays of 3-dimensional pointed cones, with every triple independent and with (2,2) dependence. The apex circuits satisfy N_i^0+N_i^2=N_i^1+N_i^3. At an interior knot the four normals have the relation N_i^a+N_{i+1}^b=N_i^b+N_{i+1}^a for adjacent horizontal directions a,b. Since ||N_i^a||=w_i=√(1+s_i²) for all a, all circuit relations have coefficient sum zero **even after normalization**. Specifically, each norm occurs once with each sign.

Any nearby sufficiently small generic support perturbation preserving the two endpoint circuit equations, and not the other circuit equations, resolves all non-apex singularities while keeping both apices. Existence: each interior-knot covector has some nonzero entry on a band position not eliminated by the endpoint constraints (if k=2, its restriction is still not a combination of the two apex covectors, because it involves just two adjacent directions per endpoint band rather than all four). A finite union of proper hyperplanes cannot cover the linear subspace of the two endpoint equations. Each original simple intersection or non-simple quadruple has all other slack inequalities strict, so locally every vertex belongs to a refinement of an original cone and no other degeneracy occurs. Full-dimensionality, all facets, and boundedness persist by strict witnesses. This gives an actual polytopal fan with exactly the two required nonsimplicial cones. Independently vary one support from each apex circuit to get all four local refinements.

The apices are at arbitrary graph distance: label the original horizontal levels 0,…,k (endpoints and knots). Every facet belongs to one band i and meets only vertices at levels i,i+1. Every nearby vertex of the refined polytope belongs to the refinement of a single original vertex and retains only active facets from that vertex. An edge joins vertices having two common facet labels; their levels differ by at most one. Thus the endpoint vertices are at primal graph distance at least k. In the dual face-adjacency graph each adjacency joins facet labels from the same or consecutive bands, so the distance of the two sets of circuit facets is at least k−1. The conclusions survive these small perturbations (the combinatorial incidence predicates are unchanged where all inequalities are strict).

For all chambers in a sufficiently small neighborhood of the initially symmetric base, the area quadratic form is one and the same: all wall crossings are refinements of the enumerated four-normal circuits, with normalized coefficient sum zero. The local chambers are separated by those finitely many linear walls and their adjacency graph is connected (connect two generic supports by a generic path in a sufficiently small ball). By the cited flip law the form is unchanged crossing any such wall. This also makes the common form invariant under the 90-degree rotation of the square cross-section; rotation permutes the chambers of that same neighborhood.

## 4. Exact alternating block: the two endpoint walls have nonzero coupling at any separation

Use support perturbations in the alternating rotation eigenspace: h_i^0=h_i^2=H_i+δ_i; h_i^1=h_i^3=H_i−δ_i. Define X(z)=min_i(H_i+δ_i−s_i z) and Y(z)=min_i(H_i−δ_i−s_i z). Then P(h) has rectangles [-X,X]×[-Y,Y] at z with X,Y≥0. The actual area is, after integrating the plane areas of the four families,

  A(h)/4 = ∫ [w_{i_X(z)} Y(z) + w_{i_Y(z)} X(z)] dz,

where i_X,i_Y are indices of the active planes (breakpoint ambiguity measure zero). Both sides of each orientation contribute; the side widths are 2Y or 2X, and the slant length per dz is w. This exact elementary integral remains valid when some cross-section looks degenerate at an endpoint of zero area.

Away from small neighborhoods of the knots and endpoints the active indices are the same, and the sum of X and Y equals 2r(z), independent of δ. At an interior knot between bands i and i+1 put p=s_i, q=s_{i+1}, w=w_i, z'=w_{i+1}, x=δ_i, y=δ_{i+1}, and a=(y−x)/(q−p). The two breakpoints move by a and −a, respectively. In coordinates centered at the unperturbed knot of radius r_*, if a≥0, the changed integrand across [−a,a] is

  w(r_*−q t−y)+z'(r_*−p t+x)

instead of 2w(r_*−p t) for t≤0 and 2z'(r_*−q t) for t≥0. Subtracting the two integrals gives

  2a(z'x−wy)+(z'q−wp)a².

If a<0 exchange X and Y (replace x,y by −x,−y) to get the same quadratic. At the bottom the endpoint advances by |δ_0|/|s_0|; at the top it retreats by |δ_{k−1}|/s_{k−1}. In each case we remove the baseline triangular integral, yielding −w_0 δ_0²/|s_0| and −w_{k−1}δ_{k−1}²/s_{k−1} respectively. For sufficiently small δ all changed portions are disjoint. Thus the actual area change equals exactly

   4{ −w_0 δ_0²/|s_0| − w_{k−1}δ_{k−1}²/s_{k−1}
       + Σ_{i=0}^{k−2}[ 2a_i(w_{i+1}δ_i−w_i δ_{i+1})
                     +(w_{i+1}s_{i+1}−w_i s_i) a_i² ] },      (2)

where a_i=(δ_{i+1}−δ_i)/(s_{i+1}−s_i). The symmetric base is fixed by square rotation and δ changes sign, so the mixed term in h_base and δ is zero; (2) is exactly the common area quadratic form on this alternating subspace. Write it δ^T T δ. Its Gram matrix is tridiagonal with

  T_{i,i+1}=T_{i+1,i}
      = 4(w_i s_{i+1}−w_{i+1}s_i)/(s_{i+1}−s_i)² >0,

because s/√(1+s²) is strictly increasing. The alternating subspace is q-orthogonal to the fixed symmetric base, which has positive area. It contains no translation directions (horizontal translations rotate by ±90 degrees and vertical translations are fixed). Hence the translation quotient has a negative definite T by the signature theorem. The two apex circuit covectors transform by sign under square rotation, take values 4δ_0 and 4δ_{k−1} on the alternating subspace, and vanish on all other rotation eigenspaces (use the orthogonal decomposition for this finite-order invariant form). Consequently the wall cosine squared (1) is exactly

             ρ_k = (T^{-1}_{0,k−1})² /
                     (T^{-1}_{0,0} T^{-1}_{k−1,k−1}).         (3)

No other modes contribute to the dual form. Cramer's rule gives T^{-1}_{0,k−1}=(-1)^{k−1}Π_i T_{i,i+1}/det T: remove row k−1 and column 0, leaving a triangular minor whose diagonal is the successive bonds. Every factor is nonzero. Thus all four hyperbolic chamber angles are nonright at arbitrary graph separation. These are not merely formal walls: use the actual perturbed support fan from §3 and the common area form proved there.

## 5. Nonlocality by a single remote vector even at arbitrary separation

For k≥3 fix endpoint slopes −1 and +1. The ρ_k in (3) is real analytic on the connected open ordered simplex of intermediate slopes because each gap is nonzero, all w_i analytic, and T is negative definite. We now show it nonconstant for EVERY k≥3. Compare two different collapse limits, never assigning a coincident normal to an actual example.

If all intermediate slopes approach −1 in order with successively spaced gaps c_i ε (c_i>0 fixed), then the internal bonds of this cluster in (2) have leading quadratic term

       −4(δ_{i+1}−δ_i)² / (w_* c_i ε) + O(||δ||²),

where w_*=√(1+(-1)²). To see this, let q=p+d, w(q)=w(p)+(p/w(p))d+O(d²); inserting into the bracket of (2) gives the leading factor 4[−2w+(w+p²/w)](y−x)²/d=−4(y−x)²/(w d). All coefficients in the remainder are bounded for slopes tending to a fixed finite p. The same argument works for any fixed cluster group. Let U consist of δ constant on each collapsed cluster, and W be its Euclidean perpendicular complement (other uncollapsed coordinates lie in U). Then on W the cluster penalty matrix is uniformly negative definite times 1/ε, and on U the penalty vanishes exactly. The mixed U,W block is O(1), while the UU block converges to the stiffness matrix of the reduced bands: on U every within-cluster bracket is exactly zero for each ε, and remaining terms converge in (2) since their slope gaps stay nonzero. Therefore Schur complement inversion gives inverse convergence on U, cross block O(ε) and W block O(ε). These statements also hold in coordinates using one actual common value per cluster (not necessarily normalized); applying a coordinate covector to a constant cluster simply evaluates that common value. Since the reduced matrix is negative definite, the endpoint pairings converge to the pairings for the reduced system. This proves convergence of (3) to the smaller-band value.

Collapse all internal slopes toward −1 to obtain the two-band limit with matrix

   T_2 = [−6√2, 2√2; 2√2,−6√2],

so ρ approaches 1/9. Instead hold one intermediate band at slope 0 (the last intermediate band, say), and collapse all the others near −1 (empty collapse allowed when k=3). The resulting three-band limit is

   T_3 = [−8,4,0; 4,−8√2,4; 0,4,−8],

giving ρ=(33+8√2)/961 <49/961 <1/9. The last strict bound uses √2<2 and 49·9<961. These exact formulas follow from (2) and elementary inversion, and are independently replayed. Thus for every k≥3 there is an interior ordered slope tuple and one intermediate slope direction in which a real derivative of ρ_k is nonzero. Endpoint circuit normals and relative positions are fixed throughout.

At this tuple choose once the generic nearby support as in §3, keeping the two endpoint wall equations. At fixed support the non-apex vertices are simple with strict other inequalities, so their combinatorial incidence and the four apex-vertex resolutions persist under a sufficiently small independent variation of the interior facet normals. Since the endpoint normals and supports are not changed, the concurrent apex equations remain true and their other inequalities remain strict. Thus the literal labelled fan with exactly two non-simple vertices is constant in this neighborhood, as are the corresponding four resolved simple labelled fans. In each refinement the Gram of area depends real analytically on the normals there, by the rank-three vertex formula and the polygon area formulas in §1 (norms are nonzero, vertex triple determinants nonzero, area orientations fixed). The original symmetric base and local support region of §3 can likewise be chosen continuously when slopes vary slightly (keep the base supports, whose positive band widths persist). Therefore the directional derivative of the chamber angle squared when changing simultaneously the four normals of that intermediate band by varying its slope is exactly the nonzero derivative of (3).

By the chain rule at least one of the four individual vector variations already has nonzero partial derivative of that chamber angle squared. Vary just that one vector by a sufficiently small amount and keep every other vector fixed. It is outside both endpoint circuits. Its unit normalization changes direction as well (the coordinate variation is not parallel to the vector), so this is a bona fide change of a vector in the authors' normalization. The nonzero coupling of all four chambers persists by continuity. The incidence graph(s), support circuit conditions, and lower bounds on separation are unchanged. This proves the full two-part conjecture in the stronger arbitrarily-large-distance interpretation.

## 6. Optional geometric companion: actual singular cone angle, not just nonright chamber angles

In the balanced examples above the four geometric chamber angles sum to 2π, because all four use the same area metric. This does NOT detract from Conjecture 3.5, which asks whether individual angles can be nonright/nonlocal. We can also exhibit a genuine singular cone angle at arbitrary separation, using the same actual fans. In a fixed example of §5 perturb one of the four unit normals at each apex slightly away from the affine plane of its other three unit normals. Adjust only its support to the scalar product with the original apex position, so all four plane equations still hold at exactly that apex. The other active cones, positive facet areas and strict inequalities persist by openness of the finite rank-three intersection list. The four normals still span a pointed quadrilateral cone and give a (2,2) circuit. Their affine dependence has been destroyed: the unique linear dependence among the four unit normals now has nonzero coefficient sum. Thus the two nonzero rank-one jump coefficients c1,c2 follow from the original rule (on each flip q changes by a nonzero multiple of its own circuit covector squared); local independence gives the four q forms as in Fig.22. The former nonzero dual angle coupling persists for small perturbations, and the nonzero derivative with respect to the remote vector from §5 persists as well.

Here is the direct metric proof that the total angle really departs from 2π, strengthening the figure-based discussion in §3.4. At a timelike shape point h on the stratum f_1=f_2=0, all forms induce the same hyperplane h^⊥ (because f_1(h)=f_2(h)=0), and the tangent to the stratum T={f_1=f_2=0}∩h^⊥ has the same orthogonal complement N for all four forms: rank-one changes evaluate to zero on T and on h; hence these subspaces and their direct orthogonal decomposition remain unchanged. On N use the actual coordinates x=f_1,y=f_2. The four positive tangent metrics −q have common offdiagonal b, nonzero by the original angle coupling (equivalently its 2×2 inverse offdiagonal is nonzero), with diagonals independently switching between a_0,a_1 and d_0,d_1, both switches nontrivial. Each corner (matrix) of this diagonal rectangle is positive definite, so every matrix inside it is positive definite as a convex combination. The quadrant angle between coordinate rays has cosine sign adjusted by the signs of x,y and magnitude |b|/√(ad). Thus with F(a,d)=arcsin(b/√(ad)), the total angle minus 2π is, up to overall sign depending on label convention,

      F(a_1,d_1)−F(a_1,d_0)−F(a_0,d_1)+F(a_0,d_0).

Its mixed derivative throughout that rectangle is

      F_ad = b/[4(ad)^(3/2)(1−b²/(ad))^(3/2)],

strictly of the fixed nonzero sign of b. The double integral of this derivative over the nontrivial rectangle therefore cannot vanish (reverse integration signs merely change the sign). This proves an actual singular cone angle, not just nonorthogonal subdivisions of a smooth shape space. The perturbations preserve all earlier combinatorial distance conclusions, and continuity preserves at least one nonlocal variation. This is a companion to the same conjecture, not a separate solved-open KPI.

## Reproducibility

Accompanying replay: `fillastre-disjoint-circuit-replay.py`. It uses only exact rational and real quadratic algebraic-field computation for the nine-facet witness, explicit incidence/translation quotient and every one of the eight genuine refinements. It separately verifies the symbolic coefficient of the alternating stiffness and cofactor endpoint formula, the two smaller exact collapse values and the leading cluster stiffness. The all-k proof, analytic limit, and local fan/metric argument above are mathematical proofs, not conclusions inferred from finite numerical sampling. No decimal comparison is used. No global CFMP unrestricted geometricity or other Fillastre–Izmestiev conjecture is claimed.
