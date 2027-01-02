# Higher-unbiased families yield complex orthogonal designs and the rank-linear packing bound

## Main theorem and exact scope

Let k≥3 complete finite-dimensional complex projective measurements each have n≥2 outcomes of common positive rank r. Suppose every three-setting subset is an algebraic 3-UM in Designolle–Farkas's sense (a `(k,3)`-UM). Then

    k ≤ min(2r+1, r+3).                              (A)

There is **no rank parity, real Hadamard, scalar-pair, stabilizer, or quaternionic hypothesis**. Thus this bounds every actual k-UM for k≥3 by heredity. For r≥2 the stronger bound is k≤r+3 (the two agree at r=2). Both bounds are independent of the number of outcomes, unlike ambient Hilbert–Schmidt packing. An independent transfer of the prior Wang–Xia 2003 equal-orthonormality complex design bound gives k≤1+floor(3r/2) for r≥3 (see §2), and (B) sharpens (A) for odd rank to k≤r+2. In particular (A) improves the transferred Wang–Xia bound at every even r≥6, and the odd-r refinement improves it at odd r≥5. At r3/r4 these bounds need not be new. The bound r+3 is attained by the known binary Clifford families at ranks r=2 and r=4. No claim is made that equality is attainable at other ranks or at nonbinary n.

Moreover, fix a setting and one anchor outcome a. For each ordered pair of other different settings s,t and outcomes b,c let τ_{a;b,c}^{s,t} be the integer difference of the two spectral multiplicities of the normalized triangular holonomy (positive imaginary minus negative imaginary). Then

    mean_{s≠t,b,c} (τ_{a;b,c}^{s,t})² ≤ r(r+3−k)/(k−2).     (B)

Since τ≡r mod2, odd r gives τ²≥1, and (B) implies k−2≤r(r+3−k), or k≤r+2. In particular if k=r+3, every triangle is balanced, whether or not this was known from determinant rigidity, and a real centered frame span described below is invariant under multiplication by i for every anchor input direction. The inequality controls all actual integer imbalances, not only those in balanced families.

There is also a genuine topological necessary condition: write m=n−1, p=mr, q=m(k−1), d=2p−q. The family induces q pointwise independent real sections of the real bundle underlying (L*)^{⊕p} on CP^{r−1}, where L is the complex tautological line. Consequently

    d ≥ 2⌊(r−1)/2⌋,
    d ≥ 2j for every 0≤j≤r−1 with binom(p,j) odd.       (C)

For r≥3 the full real-rate case q=2p is also excluded by the elementary complex orthogonal-design obstruction in §4; this is consistent with the stronger packing theorem (A). We do not claim to solve the general LPCOD maximal-rate conjecture, the arbitrary-rank n≥5 non-Hadamard 3-UM existence problem, or the unrestricted nonbinary 4-UM problem. The source-level connection is between actual triple-unbiased measurement families, complex orthogonal designs, real-frame compression of the complex structure, and vector bundle sections.

## Reference and priority

Designolle–Farkas [arXiv:2609.20728v1](https://arxiv.org/html/2609.20728v1), Eq.9, defines the algebraic identities; their Proposition 6/Eq.10 gives ambient trace packing (nr)²−1≥k(n−1) for spectral/algebraic k-UM. Their Theorem 7 gives higher-rank triple families and §VI leaves structural existence beyond known regimes open. The present bound (A) is not that trace packing. Their binary construction is standard Clifford, used only to demonstrate sharpness at two ranks. Protected source #2157 established balanced triangle spectra for actual 3-UMs at n≥5 via determinant phases, and #2047 established balance from fourfold local Clifford rigidity; here no balance is assumed. Protected dev 8f33c27cc5e30445599d2a54fa109cadc5fe2e6f checked, source #2157 merge e0b939c3a79dfaa68d7b3f5609c6a4302c39c58e, companion native #48618 then pending. Bounded protected and public searches for higher-unbiased rank packing, setting count 2r+1 or r+3, and triple measurement orthogonal-design reduction found no matching theorem. This is not a global first-priority assertion.

The general linear-processing complex orthogonal-design framework is classical in space-time coding. See Su–Xia, [On Space-Time Block Codes from Complex Orthogonal Designs](https://www.eng.buffalo.edu/~weifeng/cod.pdf), §4, and Liang–Xia 2003, [On the Nonexistence of Rate-One Generalized Complex Orthogonal Designs](https://repository.lsu.edu/eecs_pubs/842/), which already proves the rate-one obstruction for more than two transmit antennas. Wang–Xia, [Upper Bounds of Rates of Complex Orthogonal Space-Time Block Codes](https://www.eecis.udel.edu/~xxia/Wang_Xia_IT.pdf), IEEE Trans. Inf. Theory 49(10), 2003, DOI 10.1109/TIT.2003.817830, p2789 definition and Theorem 1 p2791, already gives R≤3/4 for the equal-orthonormality complex design class with arbitrary linear processing and at least three columns; their weaker R≤4/5 bound is for unequal diagonal weights and is not the strongest applicable prior. The bridge from the actual measurement equations to that framework, the transfer of these prior constraints and the additional group-unitary packing estimate in §3 are the focus here. Liang's sharper combinatorial COD maximal-rate result cannot simply be applied to arbitrary linear-processing designs; Momenaee Kermani–Mirmokhalesooni 2022, DOI 10.1007/s41980-021-00625-4, explicitly treats the broader conjecture as open. The characteristic-class facts used in §5 are standard and are stated precisely there. No separate public-open-problem KPI claimed.

## 1. Actual normalized overlap and centered contrast frames

Choose one rank-r anchor outcome A with isometry V:C^r→H. For each other setting s and outcome b write V_sb:C^r→H for its isometric frame. Pair MUM makes √n V* V_sb a unitary; use its adjoint for the right gauge of V_sb to obtain V*V_sb=I/√n. In particular V_sb*V=I/√n. Completeness of each setting gives Σ_b V_sb=√n V by applying Σ_b V_sb V_sb*=I_H to V. Let C_sb=V_sb−V/√n, which maps into E=(ran V)^⊥ of complex dimension p=(n−1)r. Then Σ_b C_sb=0 and

    C_sb* C_sc = (δ_bc−1/n)I.                        (1)

For different settings s,t, the actual triple relation compressed at anchor A is

    V*(P_sb P_tc+P_tc P_sb)V=2I/n².

Substitute P_sb=V_sb V_sb* and gauge V*V_sb=I/√n. The result is (V_sb*V_tc)+(V_tc*V_sb)=2I/n. Thus

    C_sb* C_tc = V_sb*V_tc−I/n

is skew-Hermitian. This is an operator equality for each pair of outcomes, not a trace equality. It follows that the centered contrasts within different settings pairwise have skew-Hermitian matrix overlaps.

Choose any real n×m contrast basis D, D^TD=I_m and DD^T=I_n−J_n/n. Define rectangular complex matrices

    A_si = Σ_b D_bi C_sb, i=1,...,m.

Then A_si*A_sj=δ_ij I, and across different settings A_si*A_tj is skew-Hermitian. The former follows directly from (1); the latter uses real coefficients. In addition A_si:C^r→E are actual isometries and their ranges are mutually orthogonal within setting. There are m of rank r, exhausting the dimension p, so Σ_i A_si A_si*=I_E for each s. These grouped completeness identities are important; an abstract orthogonal design need not possess them.

The inverse C_sb=Σ_i D_bi A_si follows from Σ_b C_sb=0. This retains actual physical outcomes, so no gauge-dependent contrast assumptions have been introduced.

## 2. Orthogonal design and elementary rank bound

For real variables x=(x_si) with q=(k−1)m, define

    A(x)=Σ_{s,i} x_si A_si : C^r→E.

The skew-Hermitian mixed overlaps cancel in every distinct cross term of A(x)*A(x), while same-setting mixed overlaps vanish. The result is exactly

    A(x)*A(x)=||x||² I_r.                             (2)

This is an equal-orthonormality complex orthogonal design in Wang–Xia’s definition (arbitrary linear processing). If q is even, pair real variables into q/2 complex variables z_l=x_{2l−1}+i x_{2l}; each real variable is a complex-linear combination of z_l and its conjugate, and (2) has norm Σ_l|z_l|². If q is odd, stack two independent copies A(x),A(y) vertically to obtain a 2p×r matrix in 2q real variables with the same orthonormality; pairing then gives q complex variables. In both cases the design rate is R=q/(2p)=(k−1)/(2r). Thus their Theorem 1 R≤3/4 for r≥3 transfers directly to k≤1+floor(3r/2), with no assumption of combinatorial matrix entries. For r≥6 the new grouped-completeness bound below is strictly stronger, while at r3/r4 and some smaller odd ranks the known/odd-refined bounds must be compared as stated. For every unit ξ∈C^r, the q vectors w_si=A_si ξ are real-orthonormal in the real inner product Re⟨·,·⟩ on E. Hence q≤2p, proving k≤2r+1. The stronger theorem below uses extra grouped completeness from actual measurements rather than a conjectural upper bound for all designs.

## 3. Exact Haar average of the compressed complex structure

Let J:E_R→E_R be multiplication by i, a real orthogonal skew-adjoint operator. For fixed unit ξ, let T_ξ:R^q→E_R send the standard basis to the vectors w_si. It is a real isometry by (2). Set K_ξ=T_ξ^T J T_ξ, a real skew-symmetric contraction. Every column has Euclidean squared norm at most one, so

    ||K_ξ||_F² ≤ q.                                  (3)

Use the complex inner product conjugate-linear in the first slot. For distinct settings define Hermitian H_si,tj=−i A_si* A_tj. Then

    (K_ξ)_{si,tj} = Re(w_si* i w_tj) = −ξ* H_si,tj ξ.

The sign is immaterial in the square but fixed here. Same-setting entries vanish, including the diagonal, because A_si*A_sj=δ_ijI is real scalar. For fixed s,i and any different t, grouped completeness gives

    Σ_j H_si,tj²=Σ_j A_si* A_tj A_tj* A_si=I_r,        (4)

where H²=(A_si*A_tj)(A_tj*A_si) uses skew-adjointness of the cross overlap. Taking trace, the sum is r. Thus the sum of Tr(H²) over all ordered cross-setting contrast pairs is q(k−2)r.

For Haar-uniform unit ξ and any Hermitian H, the exact identity is

    E(ξ*Hξ)² = [Tr(H²)+(Tr H)²]/[r(r+1)].             (5)

For completeness, diagonalize H using unitary invariance. At r≥2 phase symmetry and invariance under a two-coordinate unitary mixing imply E|ξ_i|⁴=2 E|ξ_i|²|ξ_j|² (i≠j): expand E| (ξ_i+ξ_j)/√2 |⁴, discard unbalanced phase terms and compare to E|ξ_i|⁴. Since (Σ_i |ξ_i|²)²=1, the mixed moment is 1/[r(r+1)] and the diagonal moment twice that. The stated identity follows by expanding the squared diagonal quadratic form. At r=1 it holds directly.

Write Δ=Σ_{ordered cross pairs}(Tr H)²≥0. From (3)–(5),

    q ≥ E||K_ξ||_F² = q(k−2)/(r+1) + Δ/[r(r+1)].

Therefore

    k ≤ r+3,  Δ ≤ q r(r+3−k).                         (6)

No triangle balance was needed: nonzero traces only make the bound stronger. If k=r+3 then Δ=0 and E||K||²=q. The continuous nonnegative deficit q−||K_ξ||² vanishes everywhere because Haar measure has full support on the unit sphere. Equality in the norm contraction means J w_si lies in the real span of all w_tj for every i,s (orthogonal projection onto that span preserves its norm); hence the span is J-invariant for every ξ. In particular q is even. This is a physical frame-span conclusion, not a global quaternionic-gauge conclusion at arbitrary rank.

For the physical imbalance inequality, define H^phys_sb,tc=−i(V_sb*V_tc−I/n), also Hermitian. The inverse contrast expansion in §1 makes its trace array an isometric real basis transform of the matrix of Tr(H_si,tj). Thus for each ordered distinct s,t, Σ_{bc}(Tr H^phys)²=Σ_{ij}(Tr H)². In the anchor gauge the normalized triangular holonomy is √n V_sb* V_tc, a unitary with Hermitian part I/√n. Its eigenvalues are u±iv, u=1/√n, v=√(n−1)/√n, with integer signed multiplicity difference τ; therefore Tr H^phys=(√(n−1)/n)τ. Substituting in Δ and dividing (6) by (n−1)(k−1)(k−2) gives

    (1/[(k−1)(k−2)n²]) Σ_{s≠t,b,c} τ² ≤ r(r+3−k)/(k−2),

as asserted. Choosing each anchor outcome in each setting yields balance of every triangle at equality. For example, if n4 and r is odd, #2157's divisibility 3|τ gives τ²≥9, so any such family must satisfy k≤floor((r(r+3)+18)/(r+9)). This combines independent phase and packing constraints; earlier r3,5,7 exclusions are separate and not re-counted. For n≥5 odd rank was already excluded by #2157.

## 4. Rate-one obstruction, credited and independently elementary

Assume q=2p. For ξ∈C^r let F_ξ:R^{2p}→E_R be the real-linear map x↦A(x) ξ. For each unit ξ it is a real square orthogonal map by (2), and F_{iξ}=J F_ξ by complex linearity in ξ. Identify domain and codomain with F_{e1} (orthogonal), so F_{e1}=I. For real-orthogonal unit ξ,η in C^r, polarization of F_ξ^T F_ξ=||ξ||²I gives F_ξ^T F_η+F_η^T F_ξ=0. Thus Q_j=F_{e_j} for j≥2 and J=F_{i e1} are skew-adjoint orthogonal maps; distinct Q_j anticommute and each anticommutes with J. Also F_{i e_j}=J Q_j. If r≥3, the real-orthogonal input pair e2,i e3 forces Q_2 and J Q_3 to anticommute, since both maps are skew-adjoint. But

    Q_2(J Q_3)+(J Q_3)Q_2 = −2J Q_2 Q_3 ≠0,

contradiction. Thus q=2p requires r≤2. This is an elementary proof of the special rate-one obstruction already known in generalized complex orthogonal designs (Liang–Xia); the new fact is its applicability via (2). It does not claim the general maximal-rate LPCOD conjecture.

## 5. Topological bundle consequence

Over CP^{r−1}, let L be the tautological complex line, h=c_1(L*) the integral generator in degree two. Each rectangular A_si restricts to a complex-linear map on the line L_[ξ], so is a globally defined section of Hom_C(L,C^p)= (L*)^{⊕p}; no choice of phase is required. Equip this complex bundle with the fiber metric induced by evaluating at any unit ξ in the line. Changing the unit representative multiplies all evaluations by a common unit scalar, preserving the real inner product. By (2) these q sections form a pointwise real orthonormal frame. They split off a trivial real subbundle of rank q; its real orthogonal complement F has rank d=2p−q.

The cohomology ring of CP^{r−1} is Z[h]/(h^r); modulo two the reduction of h generates H^*(CP^{r−1};F₂). For the real underlying bundle of a complex line, the total Pontryagin class is 1+c_1² and the total Stiefel–Whitney class is 1+reduction(c_1). Whitney multiplication and the trivial summand give

    p(F)=(1+h²)^p,    w(F)=(1+bar(h))^p.

For j≤floor((r−1)/2), p_j(F)=binom(p,j)h^{2j} is nonzero integrally. A real rank-d bundle has p_j=0 when 2j>d, since p_j=(-1)^j c_{2j}(F⊗_R C) and the complexification has rank d. This proves d≥2floor((r−1)/2). Likewise if j≤r−1 and binom(p,j) odd, the degree-2j Stiefel–Whitney class is nonzero, forcing d≥2j. This proves (C). These are exact necessary topology constraints; they do not assert sufficiency, and can be weaker than (A) on balanced/nonbinary regimes.

## 6. Sharp known binary examples

For n=2 take mutually anticommuting Hermitian involutions Γ_1,...,Γ_k on C^{2r}, and P_{s,±}=(I±Γ_s)/2. Each Γ_s has trace zero by conjugation with another, so each outcome rank r. For distinct settings Γ_s,Γ_t anticommute; compressing to one outcome of Γ_s makes the other Γ_t term vanish, giving pair MUM. More generally for any choice of ℓ distinct signed involutions the selected sum is (ℓ I+Σ Γ_sgn)/2, with (Σ Γ_sgn)^2=ℓI. These are the known binary higher-order Clifford measurements. Alternatively their direct triple compression follows by expanding the symmetric product of the other two signed projections: the mixed Γ_tΓ_u anticommutator vanishes and each linear term compresses to zero. Clifford modules in complex dimension 4 have k=5 and in dimension 8 have k=7, yielding r=2,4 and equality k=r+3. The replay uses literal such constructions; no new claim of binary existence is made.
