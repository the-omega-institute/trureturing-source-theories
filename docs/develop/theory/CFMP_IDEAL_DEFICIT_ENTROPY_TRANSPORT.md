# Near-ideal vertex-deficit entropy and the actual minimum-six volume transport principle

## Scope and repository-first priority
This concerns genuinely geometric compact hyperideal full-turn triangulations, not all topological angle carriers. The unrestricted CFMP minimum-six conjecture is false (Feng–Lin arXiv:2610.25217v3), and the restricted valence {6,7} problem remains unresolved here. No new public-open-problem KPI or standalone notification.

Protected source precedents explicitly credited: CFMP_MultiscaleVertexGaugeCompactification.md (actual angle cofactor D_i and N_ij; exact positive-local-angle vertex-gauge compactification); CFMP_IdealEscapeEntropyAndDualExponents.md (#1480, fixed shared cosh rays, binary entropy at singular ideal limits and common-scale log correction); CFMP_CRITICAL_VALENCE_SIX_VOLUME_DEFECT.md (#2080/#48576, actual minimum-six volume Hessian defect), CFMP_ACTUAL_SIGNED_CARRIER_CERTIFICATE.md (actual signed-volume geometry). These do not provide the following global near-regular-ideal entropy–shape functional for arbitrary local deficit ratios and arbitrary actual glued carriers. Org searches for CFMP entropy volume deficit transport and hyperideal logarithmic angle deficit found these relevant donors, not the transport theorem. Bounded primary search found standard Schläfli and angle charts, not this linkwise entropy–transport functional. No worldwide-priority claim. Primary suppliers: Luo–Yang arXiv:1404.5365v2 Prop4.1 (ordinary angle domain), Prop4.2(b) (continuous volume on compact closed angle polytope) and §4.3 (Schläfli/length formula); Yang arXiv:2009.04813v3 Eq(3.1) inverse formula; standard ideal Lobachevsky formula Luo–Yang §2.2; Feng–Lin 2610.25217v3 Lemma2.4 supplies literal deficit-transfer move, here used with a new exact operator energy bound and entropy objective. Existing maximum-volume principle is credited, not re-claimed.

## 1. Unrestricted relative deficit local expansion

Write the six physical interior angles of a compact truncated hyperideal tetrahedron as α=(α_ij) over unordered pairs of four vertices. Let B be the unsigned vertex-edge incidence matrix of K4, α0=(π/3)1, η=α−α0, and δ_i=π−Σ_{j≠i}α_ij=−(Bη)_i. Let v3 denote regular ideal tetrahedron volume. Throughout, 0 log 0 is 0. For every α in the closed angle polytope P={α≥0, Bα≤π1}, V means Luo–Yang continuous extended volume; in its open domain it is literal hyperideal volume.

**Exact near-ideal statement.** In a neighborhood of α0, the function
\[
W(α)=V(α)+\frac14\sum_{i=1}^4 δ_i\log δ_i
\]
extends real analytically across all four ideal-vertex faces simultaneously. In particular, uniformly over every feasible approach to α0, including arbitrarily unequal positive deficits or zero deficits,
\[
V(α)=v_3+\frac14\sum_iδ_i(1+\log\sqrt3-\log δ_i)+O(\|η\|_2^2).
\]
If s=P_{ker B}η and n=η−s, then more precisely
\[
W(α)-v_3-\frac14(1+\log\sqrt3)\sum_iδ_i
=-\frac{\|s\|_2^2}{4\sqrt3}
+O(\|s\|_2\|δ\|_2+\|δ\|_2^2+\|s\|_2^3),
\]
with a universal neighborhood and constants. The displayed shape coefficient is exact, not a numerical approximation.

Proof. Index faces by their omitted physical vertex and put H_ii=1, H_ij=−cos α_kl for complementary edge kl. Let C=adj H. By the actual inverse angle formula,
\[
\cosh L_{ij}=C_{ij}/\sqrt{(-C_{ii})(-C_{jj})}.
\]
At vertex i with its three angles a,b,c, the protected cofactor trigonometric identity is
\[
-C_{ii}=4\cos h\cos(h-a)\cos(h-b)\cos(h-c),\quad h=(a+b+c)/2.
\]
Since h=(π−δ_i)/2, this equals δ_i F_i(α) where F_i is real analytic (fill sin(δ/2)/δ at zero by 1/2), strictly positive near α0, and F_i(α0)=3√3/4. At α0, H=(3/2)I−(1/2)J, determinant −27/16, inverse (2/3)I−(2/3)J, hence off-diagonal C_ij=9/8>0. Thus in a sufficiently small full real neighborhood (not merely the feasible quadrant), C_ij>0 and C_ij²−δ_iδ_j F_i F_j>0. The exact ordinary length identity becomes
\[
L_{ij}=-\frac12\log δ_i-\frac12\log δ_j+L^*_{ij}(α),
\]
where
\[
L^*_{ij}=\log(C_{ij}+\sqrt{C_{ij}^2-δ_iδ_jF_i F_j})-\tfrac12\log F_i-\tfrac12\log F_j
\]
is real analytic on that full neighborhood and L^*_{ij}(α0)=log√3. The arcosh identity uses positive C_ij and the principal positive square root. This resolves the actual singular length, including exact uniformity when δ_i/δ_j has no finite limit.

Schläfli dV=−(1/2)Σ L_ij dα_ij and Σ_{j≠i}dα_ij=−dδ_i give
\[
dW=-\tfrac12\sum_{ij}L^*_{ij}dα_{ij}+\tfrac14\sum_i dδ_i.
\]
The right side is a real analytic one-form on a full neighborhood. To make extension explicit without any boundary differentiability assumption, integrate its value on η along the segment α0+tη, 0≤t≤1, starting at v3. This integral is analytic in η on a sufficiently small real ball by convergent local power series (or uniform complex extension). On strictly feasible α the open part of the segment is strictly feasible; the fundamental theorem on t>0 plus continuity of V at α0 and δ logδ→0 identifies this primitive with W. By continuity it agrees also on the entire closed feasible part of the ball, including any δ_i=0. At α0 its derivative is (1+log√3)Σ dδ_i/4 because Σ dα=−Σ dδ/2. This proves the first expansion.

The matrix BB^T=2I+J has inverse (1/2)I−(1/12)J. Consequently n=−B^T(BB^T)^{-1}δ, and
\[
\|n\|^2=\tfrac12\sum_iδ_i^2-\tfrac1{12}(\sum_iδ_i)^2\le\tfrac12\|δ\|^2.
\]
On the tangent plane ker B, opposite edge deviations agree pairwise and the three representative deviations sum to zero. At δ=0, W=V is literal ideal tetrahedron volume Λ(π/3+s_1)+Λ(π/3+s_2)+Λ(π/3+s_3); Λ''(π/3)=−cot(π/3)=−1/√3, so its tangent Taylor quadratic is −Σ s_i²/(2√3)=−||s||²/(4√3). The full analytic Taylor polynomial separates this exact tangent quadratic from mixed and normal terms, which are O(||s||||δ||+||δ||²) by the formula for n, and cubic remainder O((||s||+||δ||)^3) is bounded by O(||s||³+||δ||²) on a bounded neighborhood. Done.

In particular along the regular hyperideal family δ_i=δ=π−3θ and s=0,
\[
R(θ)=v_3+δ(1+\log\sqrt3-\log δ)+O(δ^2).
\]
This independently fixes the leading coefficient 1/4 per physical truncation corner. It agrees with the uniform ray leading term of protected #1480, but now does not assume a shared scale or fixed shape ray.

## 2. Global local-cell entropy–shape comparison on the whole closed angle polytope

There exist universal finite constants c>0, C_s>0, C_d>0, independent of all carriers, such that for every α∈P,
\[
E(δ)-C_s\|s\|^2-C_d\|δ\|^2
\le V(α)-v_3
\le E(δ)-c\|s\|^2+C_d\|δ\|^2,
\tag{A}
\]
where E(δ)=Σ_i δ_i(1+log√3−logδ_i)/4. These constants are existence constants, not claimed numerically optimized. No local closeness, moment hypothesis, or relative-deficit bound is required for (A).

Proof. The local Taylor result, Young's inequality, and shrinking the universal neighborhood to absorb ||s||³ into a fraction of ||s||² give the asserted two inequalities there (possibly different c,C_s,C_d). On the compact ideal face δ=0, the standard ideal tetrahedron volume is uniquely maximized at α0: on the closed 3-angle simplex strict interior concavity and the unique equal-angle critical point give this, and any boundary flat value is zero. The quotient (v3−V(α))/||s||² is positive and continuous away from α0 and tends to 1/(4√3) as α→α0 within that face. Thus it has positive lower bound and finite upper bound. Decrease c and increase C_s strictly beyond those bounds, so the ideal-face inequalities are strict outside the local neighborhood. The functions W(α)−v3−(1+log√3)Σδ_i/4±const·||s||² are continuous on the entire compact P. By compactness and the strict inequalities on the ideal face outside a smaller neighborhood, both desired inequalities there remain valid without a normal-error term for all sufficiently small ||δ||. On the remaining compact set ||δ||≥ε>0, both left-minus-right errors are bounded and are dominated by increasing C_d||δ||². Together with the local bound this proves (A), including fully degenerate angle packets. This argument uses the actual ideal uniqueness maximum, not a supposed extension of strict Hessian to flat tetrahedra.

## 3. Actual global volume and linkwise entropy loss

Let T be a finite ideal triangulation of a compact hyperbolic 3-manifold with nonempty totally geodesic boundary, already genuinely geometric by ordinary compact truncated tetrahedra with prescribed face pairings and full angle sum 2π at each quotient edge. Let N be cell count and d_e edge valence (multiplicities). We will use minimum d_e≥6 below for the constructive trial; the maximum principle in this section does not require it. Denote by A the compact set of local closed tetrahedral angles satisfying full edge sums. On the actual geometric angle vector α^G, lengths of each owner match, so for any feasible difference the Schläfli derivative of the total volume is −(1/2)Σ_e L_e Σ_{a↦e}dα_a=0. Concavity of tetrahedral V on the actual closed angle domain (Luo–Yang, standard hyperideal volume concavity) implies the actual volume equals max_{α∈A}Σ V(α_σ); no claim that this equality holds for a nongeometric T.

Each ideal vertex link S is a connected component of the triangulated boundary, with n_S triangles (corner occurrences), and its vertex angle sums are 2π, by the full owner sum and unchanged endpoint orientation. Counting link triangle sides, 3F=2E; hence for every α∈A
\[
D_S:=\sum_{i\in S}δ_i=\pi F-2\pi V=-2\piχ(S)>0.
\]
This uses occurrences, valid also with repeated local owners, multiple pairings or self-adjacent triangles in the actual manifold. Total D=Σ D_S=4π(N−E_T), since there are 4N corner triangles, 6N sides and 2E_T link vertices. For minimum valence six one can also write
\[
D=2\sum_e m_e,\qquad m_e=d_e\pi/3-2\pi\ge0.
\]
Every deficit in A lies in [0,π] so Σ δ_i²≤πD. For α set p_S(i)=δ_i/D_S and u_S(i)=1/n_S. In natural logarithms,
\[
-\sum_{i\in S}δ_i\log δ_i=D_S\log(n_S/D_S)-D_S\,\mathrm{KL}(p_S\|u_S).
\]
This is the exact entropy chain rule for each physical boundary component, not just a global Jensen bound. Define the purely combinatorial/area baseline
\[
\mathcal B=Nv_3+\tfrac14\sum_S D_S[1+\log\sqrt3+\log(n_S/D_S)]
\]
and K(α)=Σ_S D_S KL(p_S||u_S)/4, Z(α)=Σ_σ||P_{ker B}(α_σ−α0)||². The compact feasible set A includes actual geometry and all legitimate comparison angles. Summing (A) and maximizing gives
\[
\mathcal B-C_d\pi D-\min_{α\in A}(K+C_sZ)
\le\operatorname{Vol}(M)
\le\mathcal B+C_d\pi D-\min_{α\in A}(K+cZ).
\tag{B}
\]
In particular Vol(M)≤B+C_dπD. This retains exact entropy loss from every link and an independent ordinary ideal-shape distortion penalty, unlike the earlier Jensen bound merely depending on the global mean angle. These are genuine actual volume estimates if T is geometric; for nongeometric topological carriers (B) applies only to the maximum of the formal angle-volume functional, not the actual hyperbolic volume.

## 4. Exact deficit transport and controlled lower bound

Assume now d_e≥6. The nominal comparison assignment α^0_a=2π/d_{owner(a)} is positive, with every local vertex sum≤π. Its deficits δ_i^0 are nonnegative. Its global squared angle deviation satisfies
\[
\sum_{σ}\|α^0_σ−α0\|²=\sum_e m_e²/d_e\le(\pi/3)\sum_e m_e=\pi D/6.
\]
In each vertex link dual graph (vertices are triangles, edges are paired sides, counting repetitions), choose an antisymmetric transfer t on oriented dual edges. On a side identified by lateral face ijk, let t_i,t_j,t_k be the three transfers out of the three link triangles on the first cell side; the adjacent side has their negatives. Following the exact move in Feng–Lin Lemma2.4, on that face occurrence set the angle changes:
\[
(\Delta α_{ij},\Delta α_{ik},\Delta α_{jk})
=\tfrac12(t_i+t_j-t_k,t_i+t_k-t_j,t_j+t_k-t_i).
\]
Sum changes over all face occurrences even if they belong to the same tetrahedron. Each quotient edge sum stays unchanged because changes across a paired face cancel componentwise on corresponding owners. The deficit at corner i decreases by its net outgoing flow, because the two changed incident angles in a face sum to t_i, while the transfer based at the third vertex not i contributes zero. Thus the final deficit vector is exactly δ^0−div t. For prescribed uniform deficits D_S/n_S, the requisite divergence is b_i=δ_i^0−D_S/n_S in each link, whose sum is zero. Such flows without capacity exist on each finite connected link dual graph (spanning tree). The resulting angle assignment is feasible in A whenever all its six local values are nonnegative: the designated deficits are nonnegative, so every local corner sum≤π, and edge sums already hold. This is a literal feasibility condition, not an inferred consequence merely of existence of transport.

The exact transfer operator energy is strong enough to be useful without bounding absolute cumulative path lengths. On a single face the above matrix after permuting output rows is (J_3−2I_3)/2, which has eigenvalues 1/2, −1, −1, thus squared norm≤1. Across all face occurrences, the sum of squared face-local angle changes is therefore ≤2Σ_{dual edges} t² (each paired-side transfer appears twice). Every physical local edge lies on exactly two faces, and (a+b)²≤2(a²+b²), so
\[
\sum_{σ}\|α_σ−α^0_σ\|²\le4\sum_{dual\ edges}t².
\]
No disjoint-path hypothesis or hidden owner-degree factor. Accordingly
\[
Z(α)\le\sum_σ\|α_σ−α0\|²\le\pi D/3+8\sum t².
\]
For a feasible uniform-deficit flow K=0, so (B) gives the concrete actual hyperbolic lower bound
\[
\operatorname{Vol}(M)\ge\mathcal B-C_d\pi D-C_s(\pi D/3+8\sum t²).
\tag{C}
\]
This also admits any nonuniform prescribed feasible deficit target with the explicit additional KL loss K.

There is a clean sufficient condition on the flow capacity. Each physical angle receives from each of two faces at most (3/2)||t||∞ decrease. Thus if d_max=max d_e and ||t||∞≤2π/(3d_max), all final angles are nonnegative, and strict inequality gives positivity. At d_max=7 the capacity is exactly 2π/21. Feasibility of a uniformly capped antisymmetric flow with divergence b on an undirected finite dual graph is equivalent, by max-flow/min-cut (two directed arcs of capacity u per undirected edge, cancel opposite flows), to
\[
|\sum_{i\in U} b_i|\le u\,|\partial U|
\]
for every vertex subset U of each link, with multiplicity of crossing sides and loops excluded. This is a sufficient angle-positivity test, not necessary for existence of all positive angles. A low-energy flow may be found electrically: with graph Laplacian L (counting nonloop side multiplicities), minimizing Σ t² subject only to div t=b gives t_{ij}=f_i−f_j, f=L^†b, energy b^T L^† b by orthogonality to divergence-free flows. One must check the capacity or literal angle nonnegativity separately; it is not automatically guaranteed by the L² bound. If each link has Laplacian gap at least γ>0 then this electrical energy is ≤γ^{-1}Σ b_i² ≤γ^{-1}πD, since subtracting the uniform mean reduces squared norm and δ_i^0∈[0,π]. Therefore if the electrical flow also passes literal positivity or the stated capacity, (C) has an O(D) error with universal constants depending only on γ. All transfers and feasibility checks are on the actual face-paired carrier.

As a sharp conditional asymptotic, along any sequence of such genuinely geometric minimum-six carriers with feasible uniform-deficit transfers of energy O(D), put H=Σ_S D_S log(n_S/D_S). If H/D→+∞ (sparse boundary curvature in this precise weighted sense), then
\[
\operatorname{Vol}(M)=N v_3+\tfrac14 H+O(D),\qquad
\frac{\operatorname{Vol}(M)-Nv_3}{H}\longrightarrow\frac14.
\]
The constant is exact. More generally sufficient energy o(H) gives the same leading coefficient. This is a conditional sparse-curvature theorem, not an assertion that all minimum-six carriers satisfy the needed uniform transport bound or even are geometric. No actual new counterexample/solution in the {6,7} unrestricted class is claimed. For comparison the simpler unconditional (when geometric) upper B+O(D) needs no transport. The new statement identifies the precise entropy loss, shape penalty and network-energy mechanism which must be controlled to attain the leading term.

## 5. Evidence boundaries
Analytic claims (local analytic extension, full compact-polytope estimate, literal full-turn maximum and sparse transport asymptotic) are written proofs using the cited classical volume facts; they are not claimed Lean-kernel formalized. The companion exact rational/symbolic replay checks the fixed regular angle cofactor constants, tangent/normal projection and Hessian coefficient, face-transfer incidence and squared-energy operator identities, including repeated-face/owner cancellation, and explicit graph flow energy panels. It does not replace the analytic proof. No numerical optimization or approximate digit equality is used in the stated theorem.

## 6. Exact full quadratic of the regularized volume (strengthening of §1)

The analytic regularization gives more than a tangent Hessian. Define J_*=(∂L^*_a/∂α_b)(α0) in the six physical-edge slots. Write e=ij and angles (a,b,c,d,e,f) as in the protected inverse formula, with a selected and f opposite. The cofactor is
\[
C_{ij}=\cos f\sin^2 a+\cos b\cos d+\cos c\cos e+\cos a(\cos b\cos e+\cos c\cos d).
\]
At α0 its selected derivative is zero (√3/4−√3/4), while every other derivative, adjacent or opposite, is −3√3/8. Since C_ij=9/8, d log C_ij=−Σ_{b≠a} dα_b/√3. The first derivative of the analytic factor sin(δ_i/2)/δ_i is zero at zero. In F_i the remaining three logarithmic cosine factors have angles h−a,h−b,h−c all equal π/6 at α0; the sum of their differentials is dh=−dδ_i/2. Hence d log F_i=dδ_i/(2√3). The term δ_iδ_j in the square root defining L^* has zero first differential at α0. Therefore
\[
d L^*_a=-\frac1{\sqrt3}\sum_{b\ne a}dα_b-\frac{dδ_i+dδ_j}{4\sqrt3}.
\]
The exact symmetric matrix J_* has diagonal 1/(2√3), adjacent entries −3/(4√3), and opposite entries −1/√3. This calculation is from the actual inverse geometry and uses neither a numerical Hessian nor finite difference.

Decompose the six-dimensional Euclidean space orthogonally into the constant line, the mean-zero vertex-gauge image {n_{ij}=w_i+w_j: Σw_i=0}, and ker B. The eigenvalues of J_* on these three spaces are respectively −7/(2√3), 3/(2√3), and 1/√3: row sum gives the first; on mean-zero gauges the opposite coordinate is the negative of the selected one and the adjacent sum is zero; on ker B the opposite coordinate equals the selected and the adjacent sum equals −2 times the selected (or directly use the differential with dδ=0 and Σdα=0). Since D²W=−J_*/2, the exact complete Taylor expansion with uniform cubic remainder is
\[
V(α)=v_3+E(δ)-\frac{\|s\|^2}{4\sqrt3}
-\frac{3}{16\sqrt3}\|δ-\barδ\mathbf1\|^2
+\frac7{192\sqrt3}(\sum_iδ_i)^2
+O(\|η\|^3),\qquad \barδ=\tfrac14\sum_iδ_i .
\]
Indeed the orthogonal normal gauge n has mean-zero norm squared ||δ−barδ1||²/2 and constant norm squared (Σδ_i)²/24 by the explicit inverse of BB^T. There are no mixed quadratic terms. The local regular-family specialization is
R(θ)=v3+δ(1+log√3−logδ)+7δ²/(12√3)+O(δ³), δ=π−3θ.
The coefficient also follows directly by integrating the scalar ordinary regular length arcosh(cosθ/(2cosθ−1)); this is an independent symbolic check. The positive quadratic coefficient in the total-deficit direction pertains to W after removing the singular entropy, and does not conflict with strict concavity of V in its ordinary angle domain.

### Citation-sign clarification after independent review
Luo–Yang 1404.5365v2 Proposition 4.2(a) contains a sign misprint in its Hessian wording; the volume concavity premise here is not taken from that misprinted adjective. The same primary paper's §6.8 (PDF text around lines 2275–2294) explicitly uses strict concavity together with Schläfli, and Theorem 6.10 / Corollary 6.4 give the relevant covolume and volume-maximization principle. Proposition 4.2(b) supplies the continuous extension on the closed angle domain. In ordinary angle coordinates the Schläfli sign is −L/2; the actual length-to-angle Hessian positivity gives the negative volume Hessian by inverse differentiation. This is fully consistent with the local regularized expansion above and the maximum argument in §3. No theorem scope changes.
