# Euclidean Palm moment limits and explicit planar speed upper constants

Companion to `CFMP_BPP_HIGH_INTENSITY_SPEED.md` (source PR #2172, merged 1b65442ef42d6d91d48f62defca2ceda51d3fa5f). All notation, assumptions, previous-work attributions, and inequalities (1.7)–(1.8), (2.2)–(2.3) refer to that actual proof. This addendum strengthens its high-intensity endpoint, not a separate full BPP conjecture or a sharp limiting speed. The additional proof was independently audited, and the exact Jacobian replay passed.

## 4. Exact planar upper constants from Euclidean second-moment limit

We strengthen the bound in d=2 to
    limsup_{λ→∞} λ L_λ ≤ 5/(2π),
    limsup_{λ→∞} λ h_λ ≤ 5/(2π),
    limsup_{λ→∞} √λ s_λ ≤ √(5/π).                       (4.1)
The moment limit actually holds all d with the appropriate Euclidean typical edge constant. We prove local convergence and uniform integrability rather than assuming that weak local convergence alone controls degree-biased moments.

Let t=λ^{1/d}. Use normal coordinates at o scaled by t (d_H(o,x)=|y|/t). In bounded y-domains, the Poisson intensity density with respect to dy is
    j_t(y)=[sinh(|y|/t)/(|y|/t)]^(d−1) →1
uniformly. It is ≥1, so couple locally to a unit-intensity Euclidean PPP by adding an independent extra PPP of intensity j_t−1, whose probability of any point in a fixed bounded set tends to0. The scaled metric t d_H converges uniformly (and smoothly off diagonal) to ordinary Euclidean distance on bounded coordinate sets, from normal coordinate expression of the constant curvature metric. For the two fixed additional nuclei o and x_t=exp_o(u e_1/t), with fixed u>0, we claim
    P_λ(o~x_t) → P_Euclid(0~u e_1)                    (4.2)
with the same two-point Palm construction on both sides.

First truncate possible circumball centers. If an empty geodesic ball through o has scaled radius at least A, there is an empty ball with center on sphere of radius A/(2t) about o and radius A/(2t), by following its center direction along geodesic and the triangle inequality. A maximal A/(4t)-separated net on that sphere covers it and yields a deterministic empty ball of radius A/(4t). Exactly as §2, probability of ANY such large circumball (even under the additional fixed x_t, since we only ask that P_λ be absent in the smaller ball) is bounded by
    C_d exp(C_d A/t−c_d λ(A/t)^d)
        ≤ C_d exp(C_d A−c_d A^d)
uniformly in t≥1. Euclidean unit-intensity analogous bound follows by the same net (indeed its net size constant d). This tends0 as A→∞. Thus restricting to circumball centers with scaled norm≤A has uniformly vanishing error; such balls lie in scaled radial norm≤2A. The analogous restriction holds for Euclidean. The following stability argument can use the slightly enlarged fixed compact ball 2A+2 to accommodate perturbation.

In coupled finite local point configurations in that compact ball, Poisson points are in general affine/spherical position jointly with the two fixed distinct nuclei almost surely: any subset of at most d+1 points affinely independent and no d+2 points co-spherical, because the remaining continuous coordinates lie off finitely many polynomial zero loci. Consider a sequence of scaled-hyperbolic empty balls through the two fixed nuclei with centers in norm≤A. A subsequence of centers converges to c by compactness. Uniform scaled metric convergence implies c is equidistant to 0 and u e_1, and no Euclidean Poisson point strictly inside that limiting ball, since such a point would be strictly inside all sufficiently late approximating balls. Therefore these two nuclei are Euclidean Delaunay neighbors: in case other nuclei also tie on the sphere, general position gives at most d−1 such nuclei, and their vectors relative to 0 projected into (u e_1)^⊥ are linearly independent. Choose a small shift of c in that orthogonal subspace with negative scalar products against these vectors (solve the finite independent equations). This preserves equality of the two fixed distances and makes all other tied nuclei strictly farther; all strictly farther points remain so for a small shift by local finiteness. Thus an open facet exists, not merely an accidental touching. Conversely any Euclidean Delaunay adjacent pair has an empty ball whose center has strict inequalities against all other nuclei. From a small neighborhood of that center, a perturbation along e_1 realizes exact equality for the two fixed scaled-hyperbolic distances (Euclidean squared-distance difference has nonzero e_1 derivative; uniform convergence gives opposite signs on two short sides and the intermediate-value theorem). Strict inequalities persist, by the compact local coupling, and points farther outside the fixed larger ball cannot enter. Hence this adjacency persists in the approximating hyperbolic cloud. A Euclidean center used for the converse may be restricted to a large finite A with error vanishing as above; tiny adjustment may exceed that A slightly, which is immaterial for full adjacency and is accommodated by the enlarged ball. These two implications, the uniform large-center error, and the local coupling prove (4.2).

For any fixed k≥0, multiply (2.3) by λ^(k/d) and change variable r=u/t:
    λ^(k/d) E_Palm[Σ_{x~o} r(x)^k]
      = |S^{d−1}| ∫_0^∞ u^k [t sinh(u/t)]^(d−1) P_λ(o~x_t) du.
Here t sinh(u/t)≤u exp(u/t)≤u exp(u). Also (2.2) gives a single bound P_λ(o~x_t)≤C exp(Cu−c u^d) for all u>0,t≥1. The full integrand is therefore dominated by
    C u^(k+d−1) exp(C' u−c u^d),
integrable since d≥2. Dominated convergence and (4.2) identify the limit as the unit-intensity Euclidean two-point Palm radial Mecke integral, i.e.
    λ^(k/d) E_Palm[Σ_{x~o}r(x)^k] → E_Euclid,Palm[Σ_{x~0}|x|^k].   (4.3)
For k=0 the denominator tends to positive finite Euclidean mean degree. Dividing k=2 by k=0 gives the exact universal moment limit
    λ^(2/d) E_stationary[r²] → m_{2,d},
where m_{2,d} is the second moment of the typical unoriented edge length in the unit-intensity Euclidean Poisson–Delaunay graph, equivalently its degree-biased SRW next-edge moment. The equivalence follows from stationary mass transport (two endpoint incidences per undirected edge). This proof includes the needed uniform integrability and root bias; no limit interchange for the speeds themselves.

For d=2 we compute m_{2,2}=5/π exactly. Classical Miles (1970), Møller–Zuyev (1996) typical Delaunay circumdisk and angular shape laws are acknowledged; see original R. Cowan, “Some Delaunay circumdisks and related lunes”, 2007, https://www.maths.usyd.edu.au/u/richardc/circum.pdf for derivation/discussion of this standard law. We rederive the necessary moment to avoid ambiguity between typical edge, typical triangulation cell and vertex-biased sampling.

A typical Euclidean Delaunay triangle under its circumcenter Palm intensity is sampled by the Mecke formula on triples of unit-intensity nuclei: its open circumdisk of radius R is empty with probability exp(−π R²). Put p_i=c+R u(θ_i), i=1,2,3, where u(θ)=(cosθ,sinθ). Factor R³ out of the three angle derivative columns. Rotate each two-coordinate row block to radial u_i and tangent t_i=(−sinθ_i,cosθ_i), determinant +1. The radial rows then read (u_i^T,1) in the two center columns and R column, with zero angle columns; tangent rows have identity angle block (before restoring the R³ factor). Thus the exact Jacobian absolute value is
    R³ |det[(cosθ_i,sinθ_i,1)_{i=1}^3]|
       =2R³ area(unit triangle).
All multiplicity/orientation constants cancel in normalized triangle expectations. The radial factor is R³ exp(−πR²)dR, independent of angular coordinates, giving E[R²]=2/π (by elementary Gamma integrals). For the angles, mark the first labeled point, choose either cyclic ordering of the other two (two symmetric choices), and express the three oriented consecutive gaps A,B,C>0 with A+B+C=2π. The global rotation angle of the marked point ranges independently over the circle; these coordinates have unit Jacobian. The angular shape density on (A,B) simplex is proportional to
    S(A,B,C)=sin A+sin B+sin C
(twice oriented unit-triangle area, positive when cyclically ordered, even if one gap>π). Symmetric expectations may therefore be integrated directly against S over 0<A<2π, 0<B<2π−A.

The three required exact integrals are
    ∫_Δ sin A dA dB = ∫_0^(2π)(2π−A)sin A dA = 2π;
    ∫_Δ sin A cos A dA dB = π/2;
    ∫_Δ sin A cos B dA dB = −∫_0^(2π)sin² A dA = −π.
The second follows by sin A cos A=(sin 2A)/2 and integration by parts, the others as displayed. By symmetry,
    E[cos A+cos B+cos C]
       =[3(π/2)+6(−π)]/[3(2π)] = −3/4.
The triangle sum of squared edge lengths equals
    2R²(3−cos A−cos B−cos C).
Independence of R and shape gives its typical-triangle expectation
    2·(2/π)·(3+3/4)=15/π.
Every undirected Delaunay edge is incident to exactly two triangles a.s. By translation-invariant triangle-to-edge incidence transport, the typical-edge second moment is exactly one third of the typical-triangle sum-of-three second moment (triangle intensity times three equals edge intensity times two). This transport is legitimate with distinct anchoring conventions (circumcenters and edge midpoints) by invariant intensity equality; all sums finite as already shown by Euclidean net estimate or the integrals above. Therefore m_{2,2}=5/π. This classical local moment is a donor, not a novelty claim. Combining with (1.7)-(1.8) gives (4.1), which are explicit high-density upper-rate constants for the actual hyperbolic graph; not assertions that these upper constants are the sharp speeds.
