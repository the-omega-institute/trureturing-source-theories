# Actual analytic opening of any positive decorated ideal cone metric into compact hyperideal cells

## Scope and priority
This is a separate companion to the sealed vertex-deficit entropy–transport theorem (proof final SHA df9ad712637c6a563e6cad706f6f96ee70870ba64bf299d9ec62cedbce26be54). It does not alter that source. It proves a genuine ordinary shared-length metric along sufficiently small cone-target deformations out of the ideal stratum of **any fixed finite actual face-paired carrier with a positive geometrically decorated ideal metric**, not only the regular one. In the regular case every CFMP carrier has the starting ideal cone metric from regular ideal tetrahedra. For min6 and negative boundary links it applies to the start of the straight line to full-turn targets; no claim it continues to t=1, no solution of unrestricted min6 or restricted {6,7}, no new public KPI.

Repository-first prior: CFMP_MultiscaleVertexGaugeCompactification.md contains exact inverse angle cofactors, global decoration compactification and ordinary shared-cosh perturbations with mixed boundary limits, not prescribed target-ray inversion. CFMP_IdealEscapeEntropyAndDualExponents.md (#1480) is fixed shared cosh ray, CRITICAL_VALENCE_SIX_VOLUME_DEFECT and signed actual carrier theorems are credited. Searches "CFMP regular ideal cone opening angle target" and "CFMP ideal regular target deformation" returned no matching prescribed near-ideal opening; related GlobalRadialTopologyYangConnectedness and high-valence low-core continuation are distinct. Primary Luo–Yang 1404.5365v2 Prop4.1, Prop4.2(b), §4.3 length laws, §6.8 strict concavity/Schläfli (Prop4.2(a) has Hessian-sign misprint), Thm6.10/Coro6.4 max and rigidity; §2.2 ideal angle/decorated lengths; Feng–Ge 2502.06497v1 Lemma2.1 mixed realization/decoration and global rigidity; Feng–Lin 2610.25217v3 Lemma2.4 exact literal corner deficit transfers. Luo–Yang small-cone-angle existence (Prop6.14) concerns targets ≤π, not the near-ideal targets d_eπ/3 (d_e≥6 start ≥2π). Choi-type ideal cone deformation literature concerns ideal tetrahedra, not compactifying every vertex with prescribed target derivatives. Bounded primary searches found these standard facts, not the exact all-link opening law or the cusp-area leading allocation. No worldwide-first claim.

## 1. Statement

Let T be a finite actual ideal tetrahedral face-paired carrier whose truncation is a compact manifold; edge links are circles and endpoint identifications preserve ends on a complete lifted edge circuit. Count literal slot occurrences. Each face-generated ideal vertex link S is a connected triangulated closed surface; allow repeated edge labels, self-pairings and multiple adjacencies. No orientability assumption is needed.

Suppose α* is a strictly positive ideal angle vector in every tetrahedron (three incident angles at every local vertex sum π) with an actual decorated ideal realization: each local ideal tetrahedron is equipped with horospheres and the signed ideal edge lengths l_e^0 agree at every occurrence of the same quotient edge. Equivalently these are actual isometric ideal face pairings matching the decorations. This defines its actual ideal cone metric and truncation corner Euclidean horosphere areas A_i>0, where i runs over individual tetrahedral corners. Put A_S=Σ_{i in S}A_i, and let k*_e be the sum of α* about owner e. Fix any real target derivative m_e, with
\[
D_S^0:=\sum_{e\;ends\;in\;S}m_e>0
\]
for EVERY link S (an edge loop counts twice). Let D=Σ_S D_S^0=2Σ_e m_e. Negative individual m_e are allowed. Prescribe k_e(t)=k_e^*−t m_e.

**Theorem.** For all sufficiently small t>0 there is a unique ordinary compact hyperideal shared-length metric on the same actual face-paired carrier with these exact cone angles, converging in local angles to α*. Set δ_i(t)=π−sum of the three incident angles at corner i. There are real analytic (in t through zero) functions ζ(t), r_i(t) with
\[
α(t)=α^*+tζ(t),\qquad δ_i(t)=t r_i(t),\qquad
r_i(0)=D_S^0 A_i/A_S\quad(i\in S).
\]
The initial deficit allocation is proportional to the actual decorated Euclidean corner areas, invariant under simultaneous rescaling of each link's horospheres. The unique physical edge lengths satisfy
\[
L_e(t)=\log(1/t)+ l_e^0+
\tfrac12\log(4 A_S/D_S^0)+\tfrac12\log(4 A_{S'}/D_{S'}^0)+O(t),
\tag{1}
\]
where S,S' are endpoint links, repeated if applicable. In particular L_e(t)−log(1/t) is analytic through t=0; errors are uniform on the fixed finite carrier.

The total literal (sum of ordinary truncated cell) volume has exact two-term correction
\[
V(t)=V^*+\tfrac14 tD\log(1/t)
+t\left[\tfrac12\sum_e l_e^0 m_e+
\tfrac14\sum_S D_S^0(1+\log(4A_S/D_S^0))\right]
+t^2 Q(ζ_0)+O(t^3),
\tag{2}
\]
where V* is the initial ideal volume sum. Here Q is the quadratic Taylor homogeneous term of the total analytic regularized volume W at α*, and ζ_0 is uniquely characterized by the linear constraints
\[
Aζ_0=-m,\qquad -Bζ_0=r(0)
\]
and maximizing Q on that affine space. A is the literal owner-sum matrix and B is block-diagonal unsigned vertex-edge incidence in the cells. The maximization is a strictly concave finite quadratic problem on ker A∩ker B; its normal coordinates are fixed. This is an exact characterization, not a numerical optimization claim.

In particular for regular α*=(π/3)1, choose the equal canonical area-one decorations. This gives actual shared signed lengths l_e^0=log(√3/4), k_e^*=d_eπ/3, and A_S=n_S. For minimum valence six and all links of negative Euler characteristic take m_e=d_eπ/3−2π; then D_S^0=−2πχ(S)>0. The branch realizes all targets on the initial small segment from regular ideal cone angles to full turns, including carriers known not geometric at the endpoint. The actual angles remain ordinary, the face pairings are unchanged, cone singularities have the prescribed edge sums, and boundary truncation planes are geodesic with the induced endpoint cone angles. No conclusion about large t or full-turn existence.

## 2. Local analytic regularization at arbitrary positive ideal shape

The proof of the sealed entropy theorem §1 extends unchanged to any strictly positive ideal angle triple. More explicitly, local angle Gram H with diag1 and off −cos complementary angle has cofactor −C_ii=δ_i F_i(α) via the trigonometric factorization. At a positive ideal vertex the three incident angles a,b,c sum π and
\[
F_i(α^*)=2\sin a\sin b\sin c>0.
\]
In an ideal tetrahedron opposite edge angles agree, so all four F_i(α*) equal the same F. The actual off-diagonal cofactor at selected edge with angle a and other distinct angles b,c is
\[
C_{ij}(α^*)=\cos a\sin^2a+2\cos b\cos c+\cos a(\cos^2 b+\cos^2 c)
=2\sin^2a\sin b\sin c=F\sin a.
\]
For the equality use cos²a+cos²b+cos²c+2cos a cos b cos c=1 and cos a+cos b cos c=sin b sin c. Thus all C_ij>0. Near α*, as in sealed source, the actual lengths have exact form
\[
L_{ij}=-\tfrac12\log δ_i-\tfrac12\log δ_j+L^*_{ij}(α)
\]
with analytic L^*_{ij}=log(C_ij+sqrt(C_ij²−δ_iδ_j F_iF_j))−(logF_i+logF_j)/2. Therefore W=V+(1/4)Σδ logδ extends analytically through α*, via the same radial integral of the differential
dW=−(1/2)Σ L^*dα+(1/4)Σdδ. At α* the tangent Hessian on ker B is the ordinary ideal tetrahedron volume Hessian, negative definite: the three angle variations x,y,z have sum0, and ideal volume Λ(a)+Λ(b)+Λ(c) has strictly negative Hessian on that two-dimensional plane. This is the classical strict ideal concavity, including obtuse ideal angles. Analytic extension is exact across independent δ_i, even vanishing at arbitrarily different rates; no numerical boundary extrapolation.

We now calculate the geometric normalization of its linear term. Take canonical local future null ideal vectors u_i with Lorentz Gram −c^*_{ij}, where c^*_{ij}=C_ij(α*)/sqrt(F_iF_j)=sin α_ij. The ideal null Gram is a nondegenerate Gram of the actual ideal tetrahedron (equivalently from inverse angular Gram as in protected multiscale compactification). With horosphere <x,u_i>=−1 the link triangle corner has intrinsic Euclidean side length squared between its ij and ik edge feet equal to 2 c^*_{jk}/(c^*_{ij}c^*_{ik}): the relevant points on the hyperboloid are u_j/c^*_{ij}+u_i/2 and u_k/c^*_{ik}+u_i/2, their difference lies in u_i^perp, and intrinsic Euclidean horosphere distance is its Lorentz norm. This last equality follows from the standard null affine parametrization of a horosphere, or by projecting the difference to the positive-definite quotient u_i^perp/span(u_i); induced horosphere metric is that quotient's Euclidean metric. Thus if α_ij=a with other incident angles b,c, the two sides adjacent to the ij corner have squared lengths 2sin b/(sin a sin c) and 2sin c/(sin a sin b), with included angle a. Their product of lengths is exactly 2/sin a, hence the Euclidean area is 1. This holds at every positive ideal shape, not only regular.

Now use the given actual decorated ideal vectors v_i with horospheres <x,v_i>=−1, in the same geometric simplex, so u_i=s_i v_i, s_i>0. The side-length formula above shows area scales inversely by s_i² when replacing v_i by u_i. Since canonical area1, s_i²=A_i. The ideal signed length of the given decorations is l_e^0=log(c_{ij}/2) for c_{ij}=−<v_i,v_j>. This is the actual ideal length formula (two future null vectors). Therefore
\[
L^*_{ij}(α^*)=\log(2c^*_{ij})=l_e^0+κ_i+κ_j,
\qquad κ_i=\log(2s_i)=\tfrac12\log(4A_i).
\]
All constants are literal Euclidean horosphere areas and signed ideal lengths. The factor4 is important: at regular area1, c^*=√3/2, l^0=log(√3/4), L^*=log√3 as in the previous proof. On any perturbation η of ideal angles with local deficits δ=−Bη and owner target change Aη=−t m, the total linear term of W is consequently
\[
\tfrac12 t\sum_e l_e^0 m_e+\tfrac14\sum_iδ_i(1+2κ_i).
\]
Under a common rescaling of horospheres at a link, the changes in l_e^0 and κ_i cancel exactly as demanded by the original L^*.

## 3. Surjectivity of the actual corner-deficit transport

Use A for owner-sum linear map on all six slots of all tetrahedra, and B for the global block-diagonal corner-incidence map. For ζ with Aζ=−m, put r=−Bζ. Summing r over all triangle corners of a link gives exactly D_S^0 by the actual incidence multiplicities at each endpoint. Conversely every real r with those link sums occurs. Indeed choose a linear baseline ζ^0_a=−m_e/d_e in each owner slot, giving some initial r^0. On each connected link dual graph use transfers with divergence r^0−r (spanning tree gives a linear right inverse). The precise face move in Feng–Lin Lemma2.4, and independently the sealed transport proof §4, preserves all owner sums and changes each corner deficit by minus its outgoing divergence, simultaneously across all links. Thus produce ζ satisfying Aζ=−m and −Bζ=r. No positivity of ζ is needed, no finite perturbation capacity is asserted: for fixed finite ζ, α*+tζ is automatically strictly positive for t small and has δ=t r, which is strictly positive whenever r_i>0. This handles repeated owners/face maps because moves are occurrence-wise. The target link-sum condition is necessary and sufficient for these infinitesimal linear allocations.

Fix an affine section ℓ(r) from that product of affine link-sum spaces into {ζ:Aζ=−m}, −Bℓ(r)=r by the linear tree construction. All feasible scaled deviations are uniquely ζ=ℓ(r)+z with z∈K=ker A∩ker B. Use Euclidean coordinates on the linear tangent spaces of the r-link-sum space and K. Dimension-zero blocks are allowed and the corresponding derivative equations are empty.

## 4. Analytic normalized critical point and actual geometric opening

Let Q(ζ)=½ D²W_total(α*)[ζ,ζ], with W_total=sum of cell analytic regularizations. For each fixed r, Q(ℓ(r)+z) is strictly concave quadratic in z∈K because K⊂ker B and the ideal volume Hessian is negative definite there cellwise. Hence it has a unique maximizing z(r), obtained by solving a nonsingular linear system (or no unknowns if K=0).

For t>0, r_i>0, and bounded ζ near a finite base point, exact Taylor expansion yields the normalized objective
\[
f(t,r,z)=\frac{V(α^*+tζ)-V^*-(tD/4)\log(1/t)}t-\tfrac12\sum_e l_e^0 m_e
=F(r)+t Q(ℓ(r)+z)+O(t^2),
\]
where
\[
F(r)=\tfrac14\sum_i r_i(1+2κ_i-\log r_i).
\]
The left-hand expression has an analytic extension in t through zero, r_i>0, and z: this follows directly by substituting δ=t r into the analytic W expansion, since sum r=D is fixed and all singular t log t terms have been subtracted exactly. No extension of physical volume to negative t is implied. Strict entropy concavity gives unique maximizer r* on the link-sum product with
\[
r_i^*=D_S^0\exp(2κ_i)/\sum_{j\in S}\exp(2κ_j)=D_S^0A_i/A_S>0.
\]
At r=r* let z*=z(r*), ζ_0=ℓ(r*)+z*. The scaled critical equations are
\[
\partial_r f(t,r,z)=0,\qquad t^{-1}\partial_z f(t,r,z)=0.
\]
The second expression extends analytically through t=0, because F(r) is independent of z. At t=0 the equations reduce to ∂_r F=0 and ∂_z Q=0. Their derivative in (r,z) at (r*,z*) is block lower triangular: upper r block is the negative definite entropy Hessian −diag(1/(4r_i*)) restricted to link zero-sum directions; upper right is zero; lower z block is the negative definite tangent Hessian of W_total on K. Thus the whole derivative is invertible. The real analytic implicit function theorem gives r(t),z(t) analytic for all t close to zero, with their initial values r*,z*. Put ζ(t)=ℓ(r(t))+z(t). For small positive t all α(t)=α*+tζ(t) are strictly positive with all δ=t r(t)>0, so each cell realizes an actual compact hyperideal tetrahedron (Luo–Yang ordinary angle realization). Full prescribed owner sums hold by construction.

At t>0 the scaled critical equations are exactly stationarity in every direction of ker A: the r,z coordinates parametrize the entire feasible affine space, and multiplication by t is invertible. By Schläfli, total derivative is −(1/2)Σ_a L_a dα_a, so the ordinary local length vector is orthogonal to ker A. Since A is the literal slot-owner sum matrix, (ker A)^perp=im A^T is exactly the space of owner-constant lengths; hence the actual local lengths agree around each owner. The lateral hexagon face is uniquely determined by its three alternating shared lengths (right-angled hexagon law), and prescribed face pairings therefore become actual isometries. The metric on the truncated topological carrier is a genuine hyperideal cone metric, with edge cone angles exactly k_e(t)>0 for small t and geodesic truncation boundary; quotient edge stars are the prescribed cyclic rings and no endpoint exchange. No use of a nongeometric flat generalized root. Strict concavity of total ordinary V and its continuous concave extension implies this stationary interior point is the unique angle-volume maximizer; any other genuine compact solution would be another interior critical point, impossible. Equivalently Luo–Yang rigidity supplies uniqueness. This proves actual existence, local analytic opening, and uniqueness, not just a formal angle maximum.

## 5. Length and volume formula, regular specialization

Insert δ_i=t r_i(t) into the actual length formula. Since r_i(t) analytic and initially positive, L_e−log(1/t)=L^*_{ij}(α(t))−(1/2)log(r_i(t)r_j(t)) is analytic at zero. At ζ(0), κ_i−(1/2)log r_i*= (1/2)log(4A_S/D_S^0), giving (1). This is the actual shared length expansion; different occurrences of an edge necessarily yield the same analytic function by existence already proved.

At r*, the entropy maximum is explicitly F(r*)=(1/4)Σ_S D_S^0[1+log(4A_S/D_S^0)]. Since derivative of F on its affine constraint space is zero, F(r(t))−F(r*)=O(t²); Q(ζ(t))−Q(ζ_0)=O(t). The Taylor expansion of the analytic W has uniform remainder O(t³) along analytic bounded ζ(t). Substituting proves the exact volume expansion (2), including t² term with no unproved replacement of maximizing sequence. Starting decorated areas and lengths may vary by link decoration; the expression in the square brackets is invariant (scale A_S by factor λ, l_e^0 decreases by (1/2)logλ per endpoint, canceling the stated coefficients).

For regular α*, canonical areas1 and l_e^0=log(√3/4) give square-bracket coefficient Σ_S D_S^0[1+log√3+log(n_S/D_S^0)]/4. The exact Q(ζ_0) is the full regular quadratic from the sealed entropy proof: −||shape||²/(4√3)−3||r−mean r||²/(16√3)+7(Σr)²/(192√3) summed cellwise. Geometry at t=1 is not inferred from this initial analytic branch. The theorem applies equally to nonorientable carriers by occurrence formulas and genuine face gluings, without using an oriented volume degree argument.

## Evidence
Analytic proof uses the actual inverse angle Gram, Schläfli/concavity, exact finite face transfers, and the analytic finite-dimensional IFT; not Lean-kernel formalized. Companion replay checks literal regular/nonregular canonical area normalization, arbitrary decorator scaling, actual face-pairing linear map surjectivity and exact reduced block-Hessian controls. It is not an algorithmic substitute for the IFT or geometric gluing proof.
