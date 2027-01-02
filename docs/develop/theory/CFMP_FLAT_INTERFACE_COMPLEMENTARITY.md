# Actual ordinary–flat target interface and simultaneous-flat complementarity fan

## Scope and provenance
A local theorem about the **actual extended hyperideal cone target map at a finite positive boundary metric**. It does not assert that every minimum-six or maximum-seven carrier has such a metric, that the generic hypotheses hold at every first degeneration, or that the near-ideal branch reaches full turns. No new public-open-problem KPI. Source donors read first: actual OriginalCosineDeterminantInterface (physical determinant and sine identity), GramDomainContraction and LengthGramBody (ordinary/strict-flat covolume), CFMP_IdealEscapeEntropyAndDualExponents.md #1480 (exact truncation triangle area), CFMP_NormalConeEscape.md (ordinary-covered strict-flat root uniqueness, coercivity), CFMP_GENERAL_COINCIDENCE_DEGREE_DEFICIT_RIGIDITY.md and CFMP_CLOSED_CUBE_STIFFNESS_AND_TARGET_INVERSE.md (kernel and stiffness). Searches CFMP flat transition square root bifurcation, flat boundary target analytic interface, rank one determinant covariance found those related treatments, not the target-interface inverse and complementarity fan. Primary Luo–Yang 1404.5365v2 Props4.1–4.4, §4.3 and §6 (ordinary angle derivative positive definite, extended continuous convex covolume, clipped flat packets, variational duality; Prop4.2(a)'s Hessian-sign wording is a misprint), Feng–Lin 2610.25217v3 Props2.1–2.3 (strict-flat root analyticity when all exterior cells ordinary and cover every owner; their argument does not treat the singular determinant-zero interface), exact physical determinant identities from protected source. No historical first claim.

## 1. Actual hypotheses and local normal

Let T be a finite actual face-paired hyperideal carrier, with owner lengths l∈(0,∞)^E and all actual occurrences P_σ l. At a fixed finite positive l^0 assume every cell outside a collection F_1,…,F_r is ordinary, every F_i is determinant-zero boundary-flat (not interior strict-flat), and every quotient owner occurs in at least one exterior ordinary cell. This latter condition is essential. The local length Gram of a cell is G with diagonal1 and off −cosh L_ab; set q=−det G, so ordinary iff q>0 on positive lengths, flat boundary iff q=0, strict flat iff q<0 nearby. For each marked cell write Q_i(l)=q_i(P_i l), g_i=∇Q_i(l^0)^T as row vector, and assume the r rows g_i are linearly independent for the simultaneous-flat theorem. This independence is automatic for r=1, as shown below. No assertion for dependent normals.

At positive determinant-zero local lengths, all principal 3×3 minors are strictly negative (their entries are 1 and −x with x>1), so G has rank exactly3. Write D_a=−cofactor_aa(G)>0. The adjugate has rank1 and all its entries nonzero; in particular |cofactor_ab|=sqrt(D_a D_b). The determinant gradient is nonzero in each physical edge coordinate: ∂q/∂L_ab=2 sinh L_ab·cofactor_ab.

At the marked boundary, the extended packet β has π at one opposite pair and zero at all other slots. The clipped raw cosine remains in this same strict-flat packet on its q<0 side in a sufficiently small positive-length neighborhood, since its boundary raw values are ±1 with fixed nonzero numerator signs. In the ordinary side q>0, the physical sine identity from Jacobi gives
\[
\sin^2 \alpha_{ab}=\frac{q\sinh^2 L_{ab}}{D_c D_d}
\]
where cd is the complementary pair. Therefore the complete angle vector has exact local form
\[
\alpha(L)=\begin{cases}
\beta+\sqrt{q(L)},h(L,q(L)),&q(L)>0,\\
\beta,&q(L)\le0 ,
\end{cases}
\tag{1}
\]
with real analytic h(L,z) on a full neighborhood of (L^0,0). Indeed define each component by plus or minus arcsin(√z sinh L_ab/sqrt(D_cD_d))/√z using its ordinary even power series, choosing minus at the two π slots and plus at the other four. That power series defines real analytic values also at signed z near zero; it is not the physical angle for z<0 and is only an analytic auxiliary there.

At L^0 let h0=h(L^0,0). Then
\[
h_0=\lambda\nabla q(L^0),\qquad
\lambda=\frac1{2\sqrt{D_1D_2D_3D_4}}>0.
\tag{2}
\]
Magnitude follows immediately from the above sine coefficient and |cofactor_ab|. To fix the sign in every coordinate without reconstructing a flat-orientation packet, differentiate (1) in the ordinary region and take a sequence tending to the simple boundary. Multiplying the physical symmetric positive definite angle derivative (ordinary covolume Hessian) by 2√q yields the limit h0(∇q)^T, hence this rank-one matrix is symmetric positive semidefinite. Both vectors are nonzero, so they are positive scalar multiples. This supplies the correct sign in (2).

Moreover global owner identification cannot make a single marked-cell normal vanish. By the exact actual truncation triangle area identity in protected #1480, at each of its four corners the ordinary deficit is
\[
δ_a(L)=2\arctan\frac{\sqrt q}{\prod_{b\ne a}\sinh L_{ab}\,[1+\sum_{pairs}\cosh h_{bc}]},
\]
where h_bc are actual positive link side lengths from the right-angled hexagon law. At finite positive boundary lengths all factors in the denominator have finite positive limits (cosh h≥1); hence each δ_a/√q tends to a strictly positive number. The flat packet has all four vertex sums equal π and total angle sum 2π. Since Σ_a δ_a=4π−2Σ_{ab}α_ab, we obtain Σ_{ab}(h0)_ab<0. Applying P_i^T, which sums literal corner slots by owner and preserves the total coordinate sum, cannot annihilate h0. By (2), the global row g_i=∇Q_i^T is nonzero. This proves the single-flat normal statement even with repeated owners, and clarifies that only independence of multiple normals is an additional assumption.

## 2. Actual exterior and local existence, no formal-only branches

Let C(l) be the actual extended cone angle sum. Near l^0 all unmarked cells stay ordinary. Define C0(l) to be the cone map with these ordinary exterior angles plus the fixed packets β_i on marked cells. Define
\[
v_i(l,z)=P_i^T h_i(P_i l,z),\qquad
C(l)=C_0(l)+\sum_{i:Q_i(l)>0}\sqrt{Q_i(l)}\,v_i(l,Q_i(l)).
\]
At the base C(l^0)=C0(l^0)=k^0. The Jacobian J0=DC0(l^0) is symmetric positive definite: its quadratic form is the sum of positive definite ordinary local angle Hessians pulled back via the exterior incidence matrices, and every nonzero owner direction occurs in an exterior cell. In particular for all l in a sufficiently small convex ball around l^0 the exterior Jacobian is uniformly bounded below by μI, μ>0. At the base v_i(l^0,0)=λ_i g_i^T.

For every k in a neighborhood of k^0 the **actual extended** cone equation C(l)=k has a unique positive root near l^0, and it is Lipschitz in k. To prove existence, use Luo–Yang continuous differentiable extended convex covolume whose gradient is C. Its exterior part has the above lower Hessian bound. The marked local parts are convex even through the boundary. Thus C is strongly monotone with coefficient μ over the small convex ball. For l on its radius-R sphere,
\[
(C(l)-k)\cdot(l-l^0)\ge μR^2-R\|k-k^0\|>0
\]
when k is sufficiently close. The convex energy cov(l)−k·l therefore attains an interior minimum on that closed ball (a boundary minimizer contradicts the strict inward descent). This yields actual root and strong monotonicity gives
\[
\|l(k)-l(k')\|\le μ^{-1}\|k-k'\|.
\]
Uniqueness among all positive generalized roots follows also from exterior coverage: if another existed, the convex energy would be constant on the segment joining them, contrary to strictly positive exterior Hessian on a sufficiently short initial segment. Thus we do not use a formal analytic branch to infer existence without verifying its actual packet signs; existence and local coverage are independent.

All subsequent volume statements refer to the generalized angle-volume maximum (or sum of ordinary tetrahedral volumes and zero for flat cells) when flat cells occur. Where all cells are ordinary, matching owner lengths gives face isometric gluing and the actual hyperideal cone metric; at full turns it is actual smooth geometric volume. No identification of generalized flat-cell volume with the actual manifold's hyperbolic volume is made.

## 3. Single-flat analytic hypersurface and exact contact orders

First r=1, now no extra row-rank assumption. By exterior inverse function theorem, C0(l)+s v(l,s²)=k has a unique real analytic solution l=ell(k,s) near (k^0,0). Put
\[
F(k,s)=Q(\ell(k,s))-s^2.
\]
At the base ∂_s ell=−J0^{-1}v0, hence F_s=−g J0^{-1}v0<0 because v0=λg^T. The analytic IFT gives s=s(k) with F(k,s(k))=0. Define the exterior metric l_flat(k)=ell(k,0) and H(k)=Q(l_flat(k)). Then H(k^0)=0, DH=gJ0^{-1}≠0. On a sufficiently small neighborhood F is strictly decreasing in s, so s(k)>0 iff H(k)>0, s=0 iff H=0, and s<0 iff H<0.

If H>0 then l_ord(k)=ell(k,s(k)) satisfies Q=s²>0 and uses the positive physical square root in (1); consequently it is the actual root, and all cells ordinary. If H<0 the actual root is l_flat(k) with Q=H<0 and the fixed packet (the analytic solution with negative s is not an actual ordinary root). At H=0 both formulas agree at a boundary-flat cell and give the actual root. In particular the target-space interface H=0 is a smooth real analytic hypersurface. By analytic factorization in coordinates (H,other variables), s(k)=H(k) a(k), with a(k^0)=1/(gJ0^{-1}v0)>0 (also direct integrate F_s along segment in s). Hence the actual determinant gap has exact quadratic contact Q=H² a² on the ordinary side, and exact linear contact Q=H on the flat side. This includes arbitrary transverse path, not just a chosen one-dimensional target ray.

The limiting inverse length derivatives at k^0 are
\[
D l_{flat}=J0^{-1},\qquad
D l_{ord}=J0^{-1}-\frac{J0^{-1}v_0 g J0^{-1}}{gJ0^{-1}v_0}
=J0^{-1}-\frac{J0^{-1}g^TgJ0^{-1}}{gJ0^{-1}g^T}.
\tag{3}
\]
The latter is symmetric PSD of corank1, the rank-one projection in the weighted stiffness metric. It annihilates the normal derivative of Q and has kernel span(g^T). The jump is nonzero. The true map is continuous and Lipschitz but not differentiable across a generic transverse direction; tangent derivatives match.

## 4. Simultaneous independent-flat theorem and the exact active tests

Let G be the r×E matrix with rows g_i, assumed full row rank. Set M=GJ0^{-1}G^T, a symmetric positive definite matrix. For every subset I of the marked cells define an analytic trial branch by the equations
\[
C_0(l)+\sum_{i\in I}s_i v_i(l,s_i^2)=k,\qquad
Q_i(l)=s_i^2\ (i\in I).
\tag{4}
\]
For I empty just solve C0(l)=k. Otherwise first uniquely solve the first equation for l=ell_I(k,s) using invertible J0. The derivative of its determinant compatibility equations in s at the base is −M_{II}Λ_I, where Λ_I is diag(λ_i). This is invertible by positivity of M and λ_i. Thus each I defines unique analytic functions l_I(k),s_I(k) near k^0.

The **exact** active tests for this trial branch to be the actual root are
\[
s_i(k)\ge0\quad(i\in I),\qquad Q_j(l_I(k))\le0\quad(j\notin I).
\tag{5}
\]
These are sufficient by the actual local formula (1) and uniqueness of the extended root. Conversely take the actual root from §2, and choose I to consist of all Q_i>0. Its positive square roots tend to zero near the base, so it satisfies (4),(5) and lies on this IFT branch. At zero determinants membership of a zero cell in I is optional and leaves the actual root unchanged. There are finitely many I, so shrinking to a common neighborhood is possible. This proves piecewise analytic inverse with exact semianalytic tests, not merely separate formal solutions with unverified signs.

The first-order geometry is a genuine SPD linear complementarity fan. For target direction w define b=GJ0^{-1}w. For a branch I the derivatives y_i=λ_i D s_i(w) for i∈I and y_j=0 otherwise solve
\[
y_I=M_{II}^{-1} b_I,\qquad p=b-My,
\]
with p_i=0 for i∈I (active Q has zero first derivative) and p_j=DQ_j(w) on inactive cells. Exact branch inequalities imply in the tangent limit y≥0,p≤0,y_jp_j=0. Conversely for every b there is a unique solution of this complementarity system: it is the KKT condition for the strictly convex coercive quadratic min_{y≥0} (1/2)y^TM y−b^T y. For strict signs y_i>0 for desired active cells and p_j<0 for inactive, the first-order conditions already ensure the exact inequalities (5) along k=k^0+εw for small ε>0. Every active set has such a nonempty open cone of directions: prescribe any positive y_I, negative p_J and zero complementary coordinates, set b=My+p, and use surjectivity of GJ0^{-1}. This gives the genuine tangent fan; along directions with zero first-order signs higher analytic orders determine the exact sector, so no claim that curved sectors are globally linear.

For a branch I its inverse length derivative at the base is
\[
D l_I=J0^{-1}-J0^{-1}G_I^T(M_{II})^{-1}G_IJ0^{-1}.
\tag{6}
\]
The matrix is symmetric PSD of rank E−|I| (empty I gives J0^{-1}), by conjugating the ordinary orthogonal projection off the span of J0^{-1/2}G_I^T. Every active determinant vanishes to at least second order on its branch; for any strict direction it has positive exact quadratic leading coefficient (D s_i(w))². Inactive determinants with strict first-order test have negative linear leading coefficient. Equations (4)–(6) are local and rely essentially on independent normals and complete exterior coverage.

## 5. Exact volume regularity and continuation consequence

Let cov denote Luo–Yang actual extended covolume summed over cells. Its dual relation at each actual ordinary or generalized root is
\[
V_*(k)=\tfrac12[\inf_l(\operatorname{cov}(l)-k\cdot l)]
=\sum_\sigma V_\sigma(l(k)),
\]
using the standard normalization cov=2V+Σα_a L_a in ordinary cells, extended by continuity with packet-fixed flat volumes zero and the convex variational duality (Luo–Yang §6, Thm6.10/Coro6.4). Thus V_* is the generalized angle-volume maximum, not hyperbolic manifold volume for a nongeometric carrier. For targets with all ordinary cells it is the actual cone volume and if smooth full-turn the manifold volume.

For nearby k,k+u, unique minimizers give the two inequalities
\[
-u\cdot l(k+u)\le 2[V_*(k+u)-V_*(k)]\le-u\cdot l(k).
\]
The actual Lipschitz estimate in §2 therefore proves V_* differentiable with ∇V_*=−l(k)/2, in fact C^{1,1} on this neighborhood. On strictly active-sign regions it is analytic, since l_I is analytic and is its gradient. For a single-flat interface and transverse direction w with gJ0^{-1}w≠0, the limiting second directional derivatives on flat and ordinary sides differ by the strictly positive quantity
\[
\frac{(gJ0^{-1}w)^2}{2gJ0^{-1}g^T}
\]
(ordinary minus flat) from (3). Thus V_* is C¹ but not C² at that interface and the ordinary side loses exactly one curvature direction in the Hessian limit. Formula (6) gives the corresponding rank-|I| Hessian projections in simultaneous independent-flat sectors. This is consistent with concavity: the Hessian on each side is negative semidefinite, and the ordinary side has a zero limiting direction rather than violating concavity.

Applied to a near-ideal opening branch, this fully describes a first finite boundary event if it satisfies the stated exterior coverage and simple/independent marked determinant hypotheses. It neither proves that such a first event exists nor rules out nongeneric dependent or all-flat-covered obstructions; in particular does not solve the minimum-six restricted valence6–7 problem or arbitrary full-turn realization. The exact determinant-order, active-sign, and derivative statements pertain to the actual extended cone map, not an arbitrary polynomial surrogate.

## Replay boundary
Exact rational replay will check a finite positive length Gram with determinant zero, physical sine/gradient coefficient, repeated-owner normal noncancellation and SPD linear complementarity blocks/contact derivatives, including all active subsets. It supports the algebraic parts and is not a substitute for the analytic IFT, local existence, positivity of actual metric branch or convex duality proof.

## 6. Genuine geometric carrier nonvacuity and unbounded number of simultaneous interfaces

The hypotheses above are not just local abstract panels. Take the actual 175-tetrahedron face-paired compact orientable carrier of Feng–Lin 2610.25217v3 Theorem1.1, whose ordinary critical point after removing one flat cell F is rigorously certified by their Appendix C / Proposition2.3: all lengths finite positive, exactly F strictly flat at the full-turn generalized root l*, and every quotient edge appears in at least one exterior ordinary tetrahedron. The two marked diagonal owners of F are distinct and each has exactly one occurrence in F (and five exterior sectors). Use the actual protected radial critical-radius/no-reentry theorem #1471 (attribution correction #1476; manuscript CFMP_GlobalRadialTopologyYangConnectedness.md) on the literal shared translated-cosh ray
\[
x_e(s)=1+s(\cosh l_e^*-1),\quad l_e(s)=\arcosh x_e(s),\quad 0<s\le1.
\]
Every cell is genuine for all small positive s; any cell ordinary at s=1 remains ordinary for all 0<s≤1 (the positive-coefficient translated Gram polynomial has either no positive root or a unique first root with no reentry). The marked F lies in the strict-flat sector at s=1, hence has a unique threshold s0∈(0,1) with determinant exactly zero and ordinary before/strict flat after. At s0 every exterior cell remains ordinary, every owner retains exterior coverage, and lengths are finite positive. Its extended target vector k0=C(l(s0)) is positive because every owner has an exterior ordinary angle. Section 1 ensures its global determinant normal is nonzero. This is an actual single-flat interface on the exact nongeometric-at-full-turn carrier, with genuinely geometric compact hyperideal **cone** metrics for s<s0. We do not identify this radial target curve with the straight full-turn interpolation of the earlier near-ideal opening theorem.

More strongly, Feng–Lin Theorem1.2 gives for every integer r≥1 a connected unbranched cyclic cover of degree r with connected boundary of genus 28r+1 and 175r lifted tetrahedra. Lift l* and the entire translated-cosh ray to the quotient owners of the cover. At the same threshold s0 exactly the r lifts of F are boundary-flat and all other cells ordinary. Exterior coverage lifts. The marked determinant gradients of these r cells are independent: choose one of the two diagonal owners of the base F, which has exactly one marked local occurrence in the full base carrier. Every lift of this owner has exactly one marked occurrence among all the F lifts (ordinary unbranched covering preserves the incident edge-cycle sector multiplicities). Thus each lifted F possesses a private marked-axis owner not present in any other marked F, and its relevant local determinant derivative is nonzero by §1. Evaluating any proposed linear dependence on those distinct private coordinates gives each coefficient zero. This verifies all hypotheses of §4 on actual connected compact carriers for arbitrarily large r, not merely abstract dependent-edge graphs or synthetic SPD fan matrices. In a neighborhood of their actual critical target, every strict active subset of those r cells is attained as the genuine ordinary/strict-flat pattern of a unique positive generalized cone root; for the all-ordinary sector its metric is genuine with prescribed cell gluing. These are new finite-codimension interface descriptions on the prior exact FL examples, not a new construction of full-turn nongeometricity and not a separate KPI.
