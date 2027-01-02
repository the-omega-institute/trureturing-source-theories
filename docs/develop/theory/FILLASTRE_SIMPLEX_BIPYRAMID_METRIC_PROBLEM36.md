# All-dimensional simplex-bipyramid shape metric and the non-smooth ideal octahedral carrier: Fillastre–Izmestiev Problem 3.6

## Target, scope and credits

François Fillastre and Ivan Izmestiev, *Shapes of polyhedra, mixed volumes, and hyperbolic geometry*, arXiv:1310.1560 (2013), Mathematika 63 (2017), 124–183, https://arxiv.org/pdf/1310.1560, printed p.47, equation (35) and Problem 3.6, specify the 2d vectors v_i^±=u_i±e_d where u_i are normals to a regular simplex in R^{d−1}. They ask for the metric structure of M_K(V) when K consists of d−2 Euclidean unit balls (the second intrinsic-volume or (d−2)-nd quermassintegral quadratic). They suggest d=4 gives the right-angled ideal octahedron. We describe every dimension d≥3 exactly by one chamber metric formula and its labelled permutations, classify the projective support carrier and all ideal degenerations, and prove that d=4 **is not isometric to a smooth right-angled ideal octahedron**, despite its octahedral underlying projective carrier, all six boundary vertices ideal and boundary edge angles right. There is an actual internal cone angle strictly greater than 2π.

We take the u_i as outward **unit** normals of a regular (d−1)-simplex, as in the original §1.3.4 and extending its unit-normal convention to (35). Thus Σ u_i=0 and u_i·u_j=−1/(d−1) for i≠j. The v_i^± share the norm √2 and are written without normalization, equivalently using support values scaled by √2. Original §1.2 gives the general type-cone theory; the authors already identify the support cone of (35) up to Gale-coordinate isomorphism as pos(S∩−S) for the regular simplex S. We credit that combinatorial observation; here is an explicit gauge realizing it and all metric components. Original Example 2.2 and Corollary 2.9 identify the second intrinsic volume as the 2-face area sum weighted by normal-cone solid angles, giving Lorentz signature on the type quotient. We use this classical formula, not claim its discovery. In d=3 the triangular-bipyramid case of (35) is already the regular right-angled hyperbolic hexagon in §3.2.4, credited.

Protected organization search for Fillastre–Izmestiev and exact Problem 3.6 found no matching result; primary search for the title, question, and simplex-bipyramid quermassintegral metric returned the original paper and related mixed-volume work, not the explicit all-dimensional metric or d=4 cone-angle correction below. Bounded search is not proof of worldwide priority. This is one original open problem, distinct from Problems 3.8–3.10 (which use a 3-dimensional spatial carrier with ordinary surface area) and Conjecture 3.5; count no additional KPI for the d=4 correction.

## 1. Actual support gauge, cross sections, type-cone gluing

Use support coordinates h_i^± for u_i·x±z≤h_i^± on R^{d−1}×R, i=1,…,d. Translate x horizontally to make all averages (h_i^++h_i^-)/2 equal to a common p: the map x↦(u_i·x)_i has image the whole sum-zero hyperplane of R^d. Translate the vertical coordinate to make the differences q_i=(h_i^+−h_i^-)/2 have sum zero. These are genuine global linear shape coordinates p,q=(q_1,…,q_d), Σq_i=0, dimension d before scaling. The actual polytope is

            P(p,q) = {(x,z): u_i·x≤p−|z−q_i| for all i}.      (1)

Put B_i(z)=p−|z−q_i| and

                R(z)=Σ_i B_i(z)=d p−Σ_i |z−q_i|.             (2)

The slack variables y_i=B_i(z)−u_i·x satisfy y_i≥0 and Σ y_i=R(z); conversely every such slack vector gives a unique x because the u-linear map is onto the sum-zero hyperplane. Thus the horizontal cross section is a translated regular (d−1)-simplex if R(z)>0, a point if R(z)=0, empty if R(z)<0. This exact representation directly realizes the claimed support cone.

Every plus facet i is genuine iff there is a z>q_i with R(z)>0; every minus facet iff there is a z<q_i with R(z)>0. Indeed then the slack y_i=0 slice has dimension d−2, and varying z gives a (d−1)-facet, while at z=q_i both inequalities coincide and do not produce such a facet without an interval. The set of positive R is an interval, by strict positivity and concavity of (2). Since Σq_i=0,

 R(q_min)=d(p+q_min), R(q_max)=d(p−q_max).

Having a positive interval extending strictly beyond all q_i is therefore precisely p>max_i |q_i|. This is the full-dimensional irredundant support domain; its closure is p≥max_i |q_i| (mix with p sufficiently larger to approximate every weakly feasible point). In the open domain R>0 on (−p,p), with R(−p)=R(p)=0 and all q_i strictly inside, because for z outside the extreme q's, R=d(p−|z|). The p=1 projective carrier is

                 Σ q_i=0,  −1≤q_i≤1.                        (3)

It is the intersection of the d-cube with the sum-zero hyperplane, equivalent to the original description S∩−S.

For distinct q_i the actual spatial polytope is simple. At z=±p the d inequalities of one sign are active and linearly independent, locating each endpoint vertex. At any interior z, the full simplex cross section permits at most d−1 distinct indices with zero slack. If none is doubled (both signs active), fewer than d spatial facets are active; a spatial vertex is impossible. If z=q_i, exactly index i can double (q distinct). At a cross-section vertex, the slack is R at one index j and zero at all others. This gives a spatial vertex exactly when j≠i, with both i-sign facets and the d−2 other distinct active indices, all linearly independent: the difference of the two i-normal vectors is vertical and the d−1 corresponding u-vectors independent. Thus there are exactly 2+d(d−1) vertices, all simple. The sign chosen at every other index at such vertex depends only on whether its q is less or greater than q_i. This list determines the literal normal fan. The d! different strict orderings of q_i give d! distinct simple fans: a reversed pair i,j changes the sign of the j facet incident to a doubled i vertex with omitted index k≠i,j, a choice always possible for d≥3. When order coordinates tie, the corresponding degenerations occur (e.g. at q_i=q_j choose remaining slack outside {i,j}, so both indices double). Therefore the entire type-cone arrangement consists of the permutation chambers q_1≤…≤q_d of (3), labelled by the d! permutations and glued on common equalities. All lower-dimensional type cones are their common boundary coarsenings. This is an explicit metric carrier with no unknown combinatorial cases.

## 2. Exact formula for the Lorentzian metric in all d

The quantity defining the metric in Problem 3.6 is, up to a universal positive dimension-dependent factor,

            Q(P) = Σ_{dim F=2} ω(N_F) area_2(F),

where ω is the spherical angular measure in the span of the outward normal cone of F (original Example 2.2, Corollary 2.9). The measure may be normalized by a positive constant without changing the hyperbolic shape metric (rescale hyperboloid coordinates). We use the unnormalized angular measure, so for a 2-dimensional normal cone it is its opening angle in radians, for a ray it is 1.

We now give the actual Q polynomial on any sorted chamber by deriving and summing every real 2-face area and solid-angle coefficient. Let m=d−2 and let k(z) be the number of indices with q_i<z, for z away from knots. The unit-normal array is constant, so angular measures depend on labels only and not on p,q. Define:

- ω_A(r) for 0≤r≤m: angular measure of the cone generated by m normals v_i^{σ_i} with distinct indices, r plus signs and m−r minus signs. By regular-simplex symmetry it depends only on r. Its Gram of unnormalized vectors has diagonal 2 and offdiagonal σ_iσ_j−1/(d−1). This is positive definite.
- For d≥4 let ω_B(r) for 0≤r≤d−4: angular measure of the cone generated by v_i^+,v_i^- together with d−4 other distinct indices, r upper and d−4−r lower signs. The doubled pair has inner product zero, the same diagonal 2, and every interaction with a distinct index as above. This is also positive definite (after taking the doubled pair difference, the other horizontal normals are independent). These angular measures can, if desired, be evaluated without any unknown polytope data: for the given positive-definite m×m Gram G, use exactly

       ω(G) = |S^{m−1}| sqrt(det G)/(2π)^{m/2}
                 × ∫_{t_a≥0} exp(−t^T G t/2) dt.

This is the Gaussian probability in its simplicial cone multiplied by sphere area, by the usual linear change of variables. It specifies all constants of the metric by explicit matrices depending only on d and r. In d=4 below they reduce to elementary arccos constants.

Now set

  L_d = sqrt(2(d−1)/d),
  A_r = ω_A(r) L_d sqrt(1 + (d−1)/d * [m + (2r−m)²/2]),
  B_r = ω_B(r) sqrt(3)(d−1)/(2d)       (d≥4),
  T_k = Σ_{r=0}^m binom(k,r) binom(d−k,m−r) A_r,
  U_k = Σ_{r=0}^{d−4} binom(k,r) binom(d−1−k,d−4−r) B_r   (d≥4).

The binomial coefficient is zero when its lower index is outside 0,…,upper. In d=3 put U_k=0.

**Exact chamber metric formula.** Suppose q_1≤…≤q_d (take sorted order or an arbitrary permutation and relabel). Set q_0=−p, q_{d+1}=p. Then the quadratic form on this chamber is

    Q(p,q) = Σ_{k=0}^d T_k (q_{k+1}−q_k) [R(q_k)+R(q_{k+1})]/2
                  + Σ_{i=1}^d U_{i−1} R(q_i)².               (4)

Every R(q_i) in (4) is an explicit linear function of the ordered q_j and p by (2), and the two endpoint values equal zero. Hence (4) is an explicit homogeneous quadratic polynomial on each ordered cone; polarizing gives its full Lorentz Gram. Every chamber metric is its unit hyperboloid (on the positive sheet) with hyperbolic scalar product induced as in original §3.1; the chamber inequalities are (3) and the given order. Glue identical support vectors on shared boundaries. This is a complete piecewise hyperbolic metric structure in every d, with no unsolved gluing/deformation parameters, and includes exact angular formulas on any face by ordinary dual Gram inversion of (4). The metric construction here is not just an expression of the general mixed volume theorem; it explicitly identifies all spatial types, all coefficient matrices by dimension and sign count, and all adjacency gluing.

### Proof of (4) from actual face geometry

First note the Euclidean position of the horizontal simplex from slacks. Since Σu_i u_i^T= d/(d−1) Id_{d−1}, the inverse relation is

                  x=(d−1)/d Σ_i u_i(B_i(z)−y_i).

If only two slack coordinates may be nonzero, they trace the segment of length L_d R(z), since ||u_i−u_j||²=2d/(d−1). If only three may be nonzero, they trace an equilateral triangle with side L_d R and area sqrt(3)(d−1)R²/(2d).

In a simple d-polytope, a 2-face has exactly d−2 active facets. There are just two possibilities:

(A) m=d−2 different indices, with one sign at each. For each z in the interval where the selected signs are valid (upper i if z≥q_i, lower i if z≤q_i), these constraints leave exactly two slack coordinates free, hence the segment of length L_d R(z). The affine 2-plane of the face has vertical tangent derivative minimal horizontal component x' satisfying u_i·x'=−σ_i for its m chosen indices; the derivative is taken perpendicular to the fixed horizontal segment direction. The Gram of these m horizontal normals and its inverse are

       G_h = d/(d−1) Id − J/(d−1),
       G_h^{-1} = (d−1)/d (Id + J/2),

because d−m=2. Thus ||x'||² = σ^T G_h^{-1}σ = (d−1)/d [m+(2r−m)²/2]. The slant factor of area per dz is sqrt(1+||x'||²). Adding any along-segment horizontal derivative when parameterizing the 2-face does not change its area element, since that component is parallel to the other coordinate. Therefore the face area times exterior angular weight is A_r times the integral of R(z) over the interval where its selected signs are valid. For a z with k available upper indices, there are binom(k,r) binom(d−k,m−r) such active choices, each giving one such face when its interval has positive length; fully generic q guarantees all counted intervals nondegenerate. Summing and integrating gives ∫T_{k(z)}R(z) dz, exactly the first term of (4) because R is affine between knots.

(B) One doubled index i, fixing z=q_i, and d−4 additional distinct indices, with signs determined by their relative q order. This is possible only if d≥4. No other index can double at a strictly ordered point. The remaining three slack coordinates give the actual horizontal equilateral triangle of area sqrt(3)(d−1)R(q_i)²/(2d). At knot q_i there are i−1 available upper and d−i lower indices among the other indices, so binom(i−1,r) binom(d−i,d−4−r) faces of sign count r. Their normal-cone weight is ω_B(r). Sum gives the second term of (4).

There are no other types of 2-face, by the exact simple-polytope incidence count d−2 and the slack representation. Endpoints z=±p are single vertices and contribute no extra face term. This completes the formula proof. At tied q or degenerate boundary supports it gives the limiting quadratic value by continuity of the second intrinsic volume on compact convex bodies (using the closure approach by an interior support direction); neighboring chamber expressions agree on the common support face, as required for metric gluing. Original Corollary 2.9 supplies the Lorentz signature, so every positive-time normalized chart is a true hyperbolic polyhedron, not an indefinite expression without geometry.

## 3. Ideal versus finite projective carriers in every d

The projective polytope (3) has vertices at least d−1 of whose q entries are fixed at ±1 (these are its basis nondegenerate or degenerate bound intersections). For even d all vertices have exactly d/2 entries +1 and d/2 entries −1, because the one remaining entry must also be ±1. There are binom(d,d/2) vertices. For odd d all vertices have one entry zero and the remaining entries equally split between +1 and −1 (d binom(d−1,(d−1)/2) vertices). This rank/bound argument is complete in both cases.

For an even-d vertex all |q_i|=1 and Σq_i=0, so R(z)=0 for |z|≤1; the spatial polytope degenerates to a nontrivial line segment (one horizontal point at each z, whose coordinates vary affinely). Its second intrinsic volume is zero. Conversely for any point of (3) with some |q_i|<1, R(0)=d−Σ|q_i|>0 and hence a full (d−1)-simplex persists over a nontrivial interval, giving a full-dimensional spatial polytope and strictly positive second intrinsic volume. This proves the only lightlike or ideal points of the compact projective carrier are exactly the even-d vertices described above; d odd has no ideal points and its entire metric carrier is compact. It also identifies all additional subdivision vertices of the permutation chambers as finite except at those already listed ideal points. For d=4 the projective carrier is an octahedron with six ideal vertices, subdivided into 24 order chambers.

## 4. Dimension four: exact metric and the actual failure of the smooth ideal-right-octahedron prediction

For d=4, m=2. Unnormalized distinct same-sign normal Gram entries are 2/3 and opposite signs −4/3, normalized dot products respectively 1/3 and −2/3. A doubled pair is orthogonal. Put

          A = √6 arccos(1/3),
          B = (√15/2) arccos(−2/3),
          C = 3√3 π/16.

These are precisely A_0=A_2=A, A_1=B, and B_0=C from the formula of §2 (a ray segment L=√(3/2); same-sign slant factor 2, opposite-sign slant sqrt(5/2); doubled triangle area 3√3 R²/8 multiplied by π/2). Then T_k=A[binom(k,2)+binom(4−k,2)]+B k(4−k), and U_k=C. Use ordered gaps a=q_2−q_1, b=q_3−q_2, c=q_4−q_3, all ≥0, with q sum zero. To avoid any collision with constants, the upper-case C is the fixed coefficient and lower-case c the third variable gap. The actual support quadrant is

   4p−3a−2b−c ≥0,  4p−a−2b−3c ≥0,  a,b,c≥0.

The sorted q coordinates follow from q_1=−(3a+2b+c)/4 and successive gaps. Substitution into (4), polarization in order (p,a,b,c), yields the exact symmetric Lorentz matrix

  [24A+64C,        −6A+6B−24C,    −8A+8B−32C,    −6A+6B−24C]
  [−6A+6B−24C,     3A/2−6B+12C,   2A−5B+12C,     3A/2−3B+8C]
  [−8A+8B−32C,     2A−5B+12C,     2A−8B+16C,     2A−5B+12C]
  [−6A+6B−24C,     3A/2−3B+8C,    2A−5B+12C,     3A/2−6B+12C]. (5)

The replay derives all its entries symbolically from the actual weighted-face formula and verifies the following adjugate identities. The four-dimensional quadratic signature is (+,−,−,−), so det G<0 for the matrix G in (5). At any timelike point of a sorting-wall intersection the dual covectors e_a or e_b give tangent normal directions of the hyperbolic boundary. For inward linear inequalities a≥0,b≥0, the interior angle Θ has cosine (e_a^T G^{-1}e_b)/sqrt((-e_a^T G^{-1}e_a)(-e_b^T G^{-1}e_b)). The adjugate entries (a,b) and their diagonals are

   adj_{ab} = −8(A+2B)(3B−4C)²,
   adj_{aa} = 16(A+2B)²(3B−4C),
   adj_{bb} =  8(3B−4C)²(3A+3B+4C).

Thus the cosine is positive and

              cos² Θ = (3B−4C) / [2(3A+3B+4C)].               (6)

This is the actual dihedral angle between consecutive internal order walls of one chamber, not the ambient original polytope's dihedral angle. It is exact. To prove the strict comparison needed here without numerical angle evaluation, note β:=arccos(−2/3)>π/2 implies 3B>3√15π/4>4C=3√3π/4. Also α:=arccos(1/3)>π/3 and β<π give

    A+4C > π(√6/3+3√3/4) > 2π > π√15/2 > B.

The middle radical comparison uses √6>12/5, √3>17/10, √15<4, giving 4/5+51/40=83/40>2. Hence the value (6) is strictly between 0 and 1/4, equivalently π/3<Θ<π/2.

Choose a point with q_1=q_2=q_3<q_4 and all |q_i|<p, so it is an interior codimension-two stratum of the actual support carrier. Exactly six order chambers surround it (the permutations of the three equal indices), and they are isometric via the regular-simplex permutations of facet labels. The total intrinsic transverse angle there is therefore 6Θ>2π. This is a genuine singularity of the hyperbolic cone-manifold metric: a smooth convex domain in hyperbolic 3-space has total angle 2π around any interior line or local edge. Thus M(V) cannot be isometric to the smooth ideal right-angled octahedron suggested in the original question, despite the projective and ideal-vertex combinatorics matching it.

For an additional check of the distinction, adj_{ac}=0, so disjoint adjacent-pair sorting degenerations have four right-angle chambers and transverse angle 2π. Moreover writing f=(4,−3,−2,−1)^T and g=(4,−1,−2,−3)^T for the two boundary planes q_min=−p and q_max=p, direct multiplication gives f^T adj(G)g=0. In the octahedral projective carrier the only boundary ridge pairs are one minimum-index facet and one maximum-index facet with distinct indices; same-sign pairs meet only at ideal vertices. Each boundary edge portion in a sorted chamber thus has interior dihedral angle π/2. The failure of the author's prediction is specifically the **interior cone singularity**, not a failure of the six-ideal-vertex combinatorics or of boundary right angles. Formula (4) supplies the whole metric, gluing, and actual interior angle correction for all d; no conjectural numerical angle comparison is required.

## Reproducibility

Accompanying replay `fillastre-simplex-bipyramid-metric-replay.py` performs exact rank/intersection enumeration in d=3,4,5,6, using coordinates l_i=u_i·x with Σl_i=0 and actual horizontal Euclidean metric (d−1)/d times Σ dl_i², independently reconstructing all real vertices and all real 2-faces. It verifies respective actual vertex counts 8,14,22,32 and exact 2-face areas (distinct-index vs doubled): 6+0,18+4,40+20,75+60. It derives and checks symbolic d=4 chamber Gram (5), exact cofactor angle identity (6), the strict analytic comparison by rational-square bounds, and the boundary/disjoint angle controls. No floating-point fitting or approximate angle is used in the proof. All d statements are deduced from the direct geometry and exact weighted face sum, not inferred by finite tests. No claim on unrestricted CFMP geometricity, higher intrinsic-volume degrees, nonregular u arrays, or the earlier 3-dimensional octahedral-normal question (Problem 3.8) is being repeated.
