# Opposite-chirp quaternion triple spin-2 inertia and conditional physical rigidity

Author contribution: exact Schur decomposition, one-negative-index theorem and physical zero-energy hyperplane rigidity on the entire nonabelian factorizable opposite-chirp quaternion triple family, with arbitrary actual ray orientations. Written-level mathematics and exact multiquadratic replay, not Lean kernel verification. This is a structural theorem on one central branch of the broader [common-J variable-orientation chart](MUB_COMMON_J_VARIABLE_ORIENTATION_CHART.md), beyond the [near-abelian endpoint margin](MUB_COMMON_J_NONABELIAN_MARGIN.md). The negative index is not a physical MU infeasibility certificate; no full central branch or unrestricted MUB6 exclusion is claimed.

<a id="generic-v1"></a>

## Scope and statement

Use the actual common-square-minus-one-antiunitary MUB triple quaternion-frame orientation chart A=I_3,B=F3,C=D_U F3 in H³, retaining arbitrary actual complex ray-pair orientations. Consider the full opposite-chirp factorizable abstract triple branch
U_i=ω^(r i) q ω^(ε i²+t i),  r,t∈Z3, ε=±1,
with unit quaternion q=α+βJ having both complex components nonzero. Here I,J,K quaternion units, ω=exp(2πI/3), and Fourier F3_{ij}=ω^(ij)/√3. The quaternion components of these rows are opposite quadratic chirps, so this is an actual family of abstract quaternion MU triples, not yet asserted to lift to physical complex MU triples. It spans all interior masses a=|α|², b=|β|², a+b=1 in this factorized branch. No physical clock or common complex quaternion subfield is assumed.

**Theorem.** The normalized quaternion spin-2 link matrix M of this chart has M+3Id with negative index exactly 1 (one strictly negative eigenvalue counted with multiplicity). There is an explicit codimension-one real hyperplane on which its quadratic form is positive semidefinite, with exact sum-of-squares Schur formula. For physical unit orientations, zero energy on that hyperplane forces two specified B orientations to have axial squared weights exactly 1/3, all C axial squared weights exactly 1/3, the B0 orientation magic-angle to R(q)I, and the six transported B,C directions to form a tight planar frame at each A ray, as detailed below. In particular an actual physically MU triple in this branch cannot lie on the hyperplane while violating any of those rigidity conditions. This is a full analytic inertia and conditional physical rigidity theorem for the factorized central branch; not an exclusion of the full branch or all nonabelian triples. The matrix has an actual negative direction, which is not itself a physical MU obstruction.

## 1. Normalize only frame gauges, retain physical orientations

A C column-index shift absorbs t in the Fourier factor. Common left quaternion unitary diag(ω^(−ri)) sends C to q ω^(ε i²) and merely permutes B Fourier columns, while the A diagonal frame is reset to I with actual directions transported. Simultaneous quaternion conjugation by J sends ω→ω^(-1), so after Fourier index reversal and transported gauges take ε=+1. Left and right constant complex phases make q components both positive real: solve λ α ρ=|α| and λ β conjρ=|β| using unit square roots. The left λ is applied commonly to all actual bases (A,B complex frame gauges can be absorbed); right ρ commutes with the C complex chirp/Fourier and is tracked in C's orientations. Thus take q=√a+√b J, a,b>0, a+b=1, U_i=q ω^(i²). All changes are common unitaries or abstract column-frame changes retaining actual ray orientations, not independent mixing of actual physical rays.

The normalized unit quaternion overlaps g (√3 times actual abstract quaternion overlap) from A-B, A-C, B-C are, respectively,
g_AB(ip)=ω^(ip),
g_AC(ij)=q ω^(i²+ij),
g_BC(pj)=ω^(−pj) q' ω^(−p²−j²), q'=I q*.
For B-C, quaternion Fourier split gives α I ω^(−(j−p)²)−β I ω^((j+p)²)J by the Gauss sum ±I√3; factoring its two component exponents yields the displayed expression. Each g has norm1, verifying quaternion MU for this entire family.

## 2. Spin-2 link energy and weight basis

Let R(q) be the real rotation of the imaginary quaternion space by unit quaternion conjugation. For real unit physical orientations n_u on each of the nine quaternion rays, the actual gate on a cross-basis edge is d_uv=n_u·R(g_uv)n_v. Define ξ_u=n_u n_u^T−Id_3/3, a real traceless symmetric tensor of squared Frobenius norm2/3. Write ρ(q) for the orthogonal action T↦R(q) T R(q)^T on this 5D real space. The real symmetric block matrix M is zero on same-basis blocks and has 5×5 cross blocks ρ(g_uv), transposed for reverse edges. Then d_uv²=1/3+⟨ξ_u,ρ(g_uv)ξ_v⟩. Summing all 27 cross-basis edges,
E=Σ d_uv²=9+(1/2) ξ^T M ξ=(1/2) ξ^T(M+3Id)ξ,
since total ||ξ||²=9·2/3=6. This is exact physical energy with arbitrary orientations.

Complexify the real spin-2 space, using Hermitian inner product on tensor entries. Let e_I,e_J,e_K be real standard unit axes, u_+=(e_J−i e_K)/√2,u_−=(e_J+i e_K)/√2 (i denotes scalar imaginary unit on the complexification). Use weight tensors
E_0=(2e_I e_I^T−e_J e_J^T−e_K e_K^T)/√6,
E_±1=(e_I u_±^T+u_± e_I^T)/√2, E_±2=u_± u_±^T.
They are orthonormal, symmetric, traceless, and ρ(ω)E_m=ω^(2m)E_m, ρ(I)E_m=(−1)^m E_m, with m=−2,−1,0,1,2. Identify scalar ω as the corresponding primitive complex root. Write D=ρ(q) in this basis, D unitary, and D'=ρ(q'). Because I q I*=q* for q along J, D'=ρ(I)D*=Dρ(I). Thus D'_{mn}=s_n D_{mn}, where s_n=(−1)^n. Complexification does not change the negative inertia of the original real symmetric matrix.

## 3. Literal Schur complement of A block

Let K_AB,K_AC,K_BC be the 15×15 cross-link spin-2 matrices in weight coordinates. For A index i, B p, C j, and weights m,n:
(K_AB)_{im,pn}=δ_mn ω^(2m ip),
(K_AC)_{im,jn}=D_mn ω^(2n(i²+ij)),
(K_BC)_{pm,jn}=D_mn s_n ω^(−2m p j−2n(p²+j²)).
Since A diagonal block of M+3Id is 3Id positive, its remaining Schur form on B,C has
P_B=3Id−K_AB* K_AB/3,
P_C=3Id−K_AC* K_AC/3,
L=K_BC−K_AB* K_AC/3 as off-diagonal B-C block.
On each nonzero weight m (the four weights ±1,±2), P_B=P_C=2Id on the three index coordinates, because the unnormalized weight Fourier matrix has squared singular values3. On the zero weight they are 3Id−J_3 (J_3 all-ones); indeed its Fourier matrix is J_3, and J_3*J_3=3J_3. In AC the rowwise D cancels in K_AC* K_AC by unitarity.

Directly
L_{pm,jn}=D_mn [s_n ω^(−2m p j−2n(p²+j²))−(1/3)Σ_i ω^(2n i²+2(nj−mp)i)].

For n≠0 define c_n=G_{2n}/3 with G_{2n}=Σ_i ω^(2n i²)=±i√3, and ell_n=s_n−c_n. Thus c_n purely imaginary, |c_n|=1/√3, |ell_n|=2/√3, and G_{−2n}=−G_{2n}. If m,n both nonzero (mod3 they are ±1), complete square in the Gauss sum:
(1/3)Σ_i ω^(2n i²+2(nj−mp)i)=c_n ω^(−2n j²+m pj−2m² p²/n).
Since m²=n²=1 mod3, this phase equals the first phase in L. Hence L=D_mn ell_n ω^(m pj−2n(p²+j²)).
For m≠0,n=0 the sum is the character sum, so L=D_m0(ω^(mpj)−δ_{p0}).
For m=0,n≠0, L=D_0n(s_n ω^(−2n p²)−c_n)ω^(−2n j²).
For both zero, L=0. These are exact, including p,j=0.

## 4. Unitary index changes and exact sector split

For B nonzero weights m, relabel output index p'=mp mod3 (invertible, p²=p'^2), and denote the resulting variables x_m(p'). For C nonzero weights n, use the unitary index transform
y_n(p')=(ell_n/2) ω^(−2n p'^2) Σ_j ω^(p'j−2n j²) original_C_n(j),
which is normalized Fourier between diagonal unit phases, since |ell_n|=2/√3. For C zero weight use ordinary normalized Fourier y_0=F3 original_C_0. Then all the nonzero-weight diagonal forms remain 2Id, and C weight0 diagonal becomes diag(0,3,3) indexed p'=0,1,2. B weight0 remains in original p coordinate as x_0(p).

The formulas above transform the NN coupling to 2D_NN independently at every p', where N={−2,−1,1,2}. The N0 coupling is √3 D_N0 y_0(p') for p'=1,2 and zero at p'=0. The 00 coupling is zero. The 0N coupling depends only on y_n(0), since
Σ_j ω^(−2n j²) original_C_n(j)=2y_n(0)/ell_n.
Its vector in B zero-weight index p is D_0n μ_n(p) y_n(0) with
μ_n(p)=2(s_n ω^(−2n p²)−c_n)/ell_n.

Decompose B zero weight in the orthonormal index basis e_u=(1,1,1)/√3, e_c=(2,−1,−1)/√6, e_a=(0,1,−1)/√2, with coefficients z_u,z_c,z_a. Its diagonal form is 0·|z_u|²+3|z_c|²+3|z_a|². The last antisymmetric vector has zero coupling since μ_n(1)=μ_n(2). From mean G_{−2n}/3=−c_n, the uniform coupling coefficient is
u_n=−2√3 c_n(s_n+1)/ell_n.
The contrast coupling coefficient is √6 e_n, where e_n=s_n(1+c_n)/ell_n has modulus1. In particular u_n=−2√3(e_n−1), exactly (this identity also holds for odd n where both e_n=1 and u_n=0). This common relation is the key rank-one defect.

## 5. Exact PSD hyperplane and single negative inertia

Write D_NN=A_N and c=D_N0 a 4-vector. By D unitary, A_N A_N*=Id_4−c c*. For p'=1,2 set x=(x_m(p'))_{m∈N}, y=(y_n(p'))_{n∈N}, z=y0(p'). Their uncoupled Schur sector is exactly
2||x||²+2||y||²+3|z|²+2Re⟨x,2 A_N y+√3 c z⟩
=2||y+A_N* x||²+3|z+c* x/√3|²+|c* x|².
Thus both sectors PSD without any restriction.

For p'=0 the zero C variable y0(0) is a decoupled null coordinate. Consider the single hyperplane z_c=√2 z_u in B zero-weight coordinates, equivalent to x0(1)+x0(2)=0. Then the coefficient of y_n(0) from B zero weight is D_0n(ar z_u u_n+ar z_c √6 e_n)=2√3 ar z_u D_0n. Put x00=√3 z_u=x0(0) on this hyperplane and let ~x be the five-vector of the four x_m(0) and x00 inserted in the weight0 slot. The zero-weight diagonal contribution is 6|z_u|²+3|z_a|²=2|x00|²+3|z_a|². With y=(y_n(0))_{n∈N}, the p0 Schur sector thus equals exactly
2||~x||²+2||y||²+4Re⟨~x,D_:N y⟩+3|z_a|²
=2||~x+D_:N y||²+3|z_a|²,
since D_:N has orthonormal columns. This proves the whole Schur form is PSD on this codimension-one complex hyperplane (and in particular its corresponding real hyperplane). By the positive A completion square, M+3Id has at most one negative eigenvalue counted with multiplicity.

There is also an explicit strictly negative direction for every a,b>0. Take B uniform zero-weight coordinate z_u=1 and all other B coordinates zero. Its diagonal form is zero. For even weight n=±2, u_n≠0, and D_0n≠0: for q=√a+√b J, R(q) rotates I with transverse sine magnitude 2√(ab). The normalized E0 tensor gives D_0,±2=√(3/2)(e_I·R(q)u_±)^2, hence |D_0,±2|²=6 a² b². Also |u_±2|²=12 (either c_n=±i/√3, compute |e_n−1|=1). Thus v=u_n D_0n has |v|²=72 a² b²>0. Choose solely C transformed nonzero weight y_n(0)=−conj(v)/2; its diagonal and coupling contribution together are 2|v|²/4−|v|²=−|v|²/2=−36 a²b²<0. This witness is in the Schur form; the A completion chooses the corresponding minimizing A coordinate. Complexification of a real symmetric quadratic form preserves its inertia (a negative complex witness implies a negative real or imaginary part). Thus negative index is exactly ONE throughout the full nonabelian opposite-chirp factorized branch, analytically, not sampled eigenvalues.

## 6. Actual physical rigidity consequence on the hyperplane

For real physical tensors ξ_Bp=n_Bp n_Bp^T−Id/3, weight0 coefficient x0(p)=⟨E0,ξ_Bp⟩=(3 t_Bp²−1)/√6, t_Bp the I-axis component of its actual unit orientation. The PSD hyperplane is therefore exactly t_B1²+t_B2²=2/3 in the normalized branch coordinates, not a clock condition. Suppose an actual physically MU triple of this chart satisfies this equality. Its orientation energy E=0, so the A completion square and every nonnegative Schur square above must vanish.

For p'=1,2 the three squares require c*x=0, hence y0(p')=0. Therefore C original zero-weight index coordinates are a constant (inverse Fourier of support p'=0): the three C axial squared magnitudes are all equal. In the p0 sector z_a=0, which together with x0(1)+x0(2)=0 forces both x0(1)=x0(2)=0, that is, both B axial squares individually equal1/3. These conditions are stronger than the single hyperplane assumption.

In fact the equality norms give the stronger exact C value. For p'=1,2, the vanishing squares force y=−A_N* x and c*x=0, so ||y||²=||x||² by A_N A_N*=Id−c c*. For p'=0, x-tilde=−D_:N y implies ||x-tilde||²=||y||² by orthonormal columns. Summing these equalities across p', the right-hand collection of B coordinates covers all B nonzero weights and its zero weight at p=0, with the two remaining zero-weight coordinates already forced zero. Thus the total squared norm of the C nonzero-weight coordinates is exactly ||ξ_B||²=2. But the total squared norm of all three C physical tensors is also 2 (each 2/3); all transformed C zero-weight coordinates must vanish. Unitary inverse Fourier then forces each original C zero-weight coefficient zero, i.e. every C axial square is exactly 1/3, not just equal.

Furthermore the p0 vector x-tilde is exactly the full actual B0 tensor in the original weight basis (all reindexed m≠0 coordinates at p'=0 come from p=0, and x00=x0(0)). Its equality equation x-tilde=−D_:N y makes it orthogonal to D E0, the rotated axial quadrupole along R(q)I. Since x-tilde is n_B0 n_B0^T−Id/3 and D E0=(3 R(q)I (R(q)I)^T−Id)/√6, this orthogonality is exactly (n_B0·R(q)I)^2=1/3. Hence B0 is at the same magic angle to the rotated axis, without claiming its axial square relative to I is 1/3.

Moreover zero A completion means
3 ξ_Ai+Σ_p ρ(g_AB(ip)) ξ_Bp+Σ_j ρ(g_AC(ij)) ξ_Cj=0
at every i. Substituting ξ=n n^T−Id/3 yields precisely
Σ_p (R(g_AB(ip))n_Bp)(...)^T+Σ_j(R(g_AC(ij))n_Cj)(...)^T=3(Id−n_Ai n_Ai^T).
All six directions lie in the plane perpendicular to n_Ai by the actual physical gate, so this is the exact tight planar frame identity for those six transported directions. Thus no actual physical orientation assignment on the hyperplane can violate any of the three derived rigid equalities. Outside the hyperplane, the quadratic form has one negative index, and the existence of that index is **not** an incompatibility proof for actual rank-one orientation tensors. The full branch still requires further physical constraints.

## 7. Exact replay and scope

Companion replay uses Q(sqrt2,sqrt3,i) exact rational coefficients for the spin-2 weight tensors and rational unit quaternions q chosen by stereographic parameters. It checks orthonormal weight basis, actual rotation action on ω,I, D'=Dρ(I), exact 1800 Schur entry identities, exact nonzero ±2 coupling and negative witness value −36 a²b², and16 full transformed Schur hyperplane SOS equalities on arbitrary exact coefficient vectors. Author replay EXIT0, independent final proof and replay audit pending. The proof above covers every continuous interior a,b analytically; the finite samples verify the exact formulas, not numerical eigenvalue estimates. No assertion this factorized branch exhausts central noncommuting quaternion rows, or a general common-S MUB nonexistence.

## 追加锚（本行以下为增补区）
