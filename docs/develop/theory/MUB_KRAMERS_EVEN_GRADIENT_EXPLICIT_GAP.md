# Explicit even-gradient spectral gap from one anchor profile gap

Actual setting: all-independent quaternionic H³ MU quartet A,B,C,D, q a D ray. Let Π be the orthogonal direct sum of the three centered traceless quaternionic Hermitian Cartans for A,B,C, with real Frobenius norm, so dim_R Π=6. The even derivative map is F:T_q HP²→Π* with F(ξ)(H)=2 Re⟨ξ,Hq⟩, using unit q, horizontal metric and the Riesz Frobenius norm on Π*. The previous rank theorem admitted a qualitative proof by projection saturation. Here is an explicit smallest nonzero singular value bound.

Work in D coordinates q=e₀; every H∈Π has diagonal zero. Let E consist of Hermitian matrices supported on the sole offdiagonal pair r=1,s=2, and J its orthogonal complement inside the zero-diagonal Hermitian matrices (the two offdiagonal pairs incident to zero). For K∈E nonzero, write X its rs entry and x=X/|X|. For U=A,B,C let L_U=p^U_r C conj(p^U_s) be the actual phase plane. Then the equilateral projection computation gives
 ||P_Π K||² / ||K||² = (1/3) Σ_U ||P_{L_U}x||².
For any chosen distinct U,V let
 Δ=|ν(p^U_r)·ν(p^V_r)−ν(p^U_s)·ν(p^V_s)|>0
be their actual D-anchor face profile gap (all-independence ensures positivity).
The unit-quaternion deviation identity
 ||x a conj(x)−b||=2||P_{L⊥}x||
for a=ν(p_s), b=ν(p_r), L={y:y a=b y}, follows by the orthogonal splitting into positive and negative intertwining planes. Therefore the rotation-invariant dot difference satisfies
 Δ≤2(||P_{L_U⊥}x||+||P_{L_V⊥}x||).
Squaring and using (a+b)²≤2(a²+b²) gives
 Σ_U ||P_{L_U⊥}x||² ≥Δ²/8.
Consequently
 ||P_Π|_E||² ≤1−Δ²/24.

Orthogonal projections are self-adjoint, so the operator norm of P_E restricted to Π equals that of P_Π restricted to E: the two are adjoints between their actual Euclidean domains. For H∈Π we get
 ||P_E H||²≤(1−Δ²/24)||H||²,
 ||P_J H||²=||H||²−||P_E H||²≥(Δ²/24)||H||².
Since H has zero diagonal, ||P_J H||²=2||Hq||², and Hq is already horizontal. Hence the adjoint of the actual derivative satisfies
                      ||F*H||²=4||Hq||²≥(Δ²/12)||H||².
All six nonzero singular values of F are thus at least Δ/√12. One may maximize Δ over all pairs U,V. This is a pointwise explicit spectral gap, not just nonvanishing; global compactness supplies uniform positivity but not a numeric universal Δ yet. The argument does not establish rank or gap for the final two-dimensional odd alignment derivative.
