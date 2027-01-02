# Dimension-free quantitative exclusion of every higher-rank DNN extreme ray from the CPSD closure

Jan 2, 08:00 RT. New structural result, not a claim of order-eight nonclosure. Both real symmetric and complex Hermitian factor fields. This proof gives an explicit input-dependent positive Frobenius separation radius, even when the target has zero diagonal entries. It requires no uniform operator bound after normalized trace, no ultraproduct embedding and no a priori dimension bound.

## 1. Prior and scope

Laurent–Piovesan, *Conic Approach to Quantum Graph Parameters Using Linear Optimization Over the Completely Positive Semidefinite Cone*, SIAM J. Optim. 25 (2015), https://ir.cwi.nl/pub/24065/24065A.pdf §3 Lemma 3.10 excludes finite CPSD for odd-cycle extreme rays, and Theorem 3.11 gives a particular C5 matrix outside closure. Nikpour–Rabbani, *Lineality and Extreme Rays of the Doubly Nonnegative Cone*, SSRN 7244200, July 12 2026, https://ssrn.com/abstract=7244200, explicitly announce that the only DNN extreme rays inside CPSD are rank one. Their full PDF was not accessible in bounded search, and no assertion of historical first is made for the qualitative theorem. Burgdorf–Laurent–Piovesan, ELA 32 (2017), https://ir.cwi.nl/pub/25654/EJLA6623.pdf Theorem 5.6 states a tracial-ultraproduct description of closure, from which a qualitative exclusion can also be motivated; their Lemma 5.5 inference from bounded normalized second moments to bounded operator norms is not justified by that inference alone (e.g. sqrt(k) e_1e_1^T has normalized square trace 1 but operator norm sqrt(k)). We do not assert their theorem false or claim a literature erratum. Our direct finite-dimensional estimates avoid this issue entirely. The actual new deliverable is quantitative positive separation for every extreme DNN ray, and an exact computable certificate for rational targets, rather than an unqualified historical novelty claim. Bounded searches for these quantitative estimates found none; no exact explicit independently posed public conjecture identified, hence no first-solve KPI.

Latest library-first scan confirms order-nine result #2145 source, #4775 experiment, #48611 native complex bridge; prior rational CPSD #2085, #2120/#2121, fixed-order hardness and rank separation are independent. Order-eight closure still open generally: Gao–Yu–Zhi arXiv:2612.09484v2 (29 Dec 2026) Thm1.1 proves the ordinary four-binary synchronous slice is closed, though its finite width is unbounded; neither that slice nor naïve removal of a ternary complement from #2145 settles CPSD8. No repeated order-nine KPI.

## 2. Exact statement

Let X be an n×n nonzero real symmetric matrix on an extreme ray of DNN_n (positive semidefinite and entrywise nonnegative), with ordinary rank r>1. Use the Frobenius norm, and let P be the Euclidean orthogonal projection onto ker X. Let Z={(a,b):X_ab=0}, with ordered pairs including diagonal zeros. Define the real linear map on symmetric B
  L(B)=(P B,(B_ab)_{(a,b)∈Z})
with the direct-sum Euclidean norm (Frobenius on the first block). There is a finite K>0 satisfying
  ||B−λ(B) X||_F ≤ K ||L(B)||,
  λ(B)=<X,B>/||X||_F².
Indeed ker L=span{X}: if B∈ker L, it is symmetric supported on range X, and for sufficiently small t>0 both X±tB remain PSD (X is positive definite on its range), preserve zero entries, and have nonnegative formerly positive entries by finiteness. Extremality forces B parallel X. Conversely X belongs ker L. Thus L restricted to X⊥ is injective; choose K as reciprocal smallest singular value of that restriction, or any certified upper bound. No positivity of the diagonal of X is assumed. In rational cases P is rational from a rational basis of ker X or range X, and an exact rational K is computed below.

Since r>1, there are positive diagonal positions i,j with
  c=X_ij/sqrt(X_ii X_jj)<1.
This follows by Gram representation: every nonzero row vector cannot be positively collinear with every other such vector, else rank one; all correlations are nonnegative. Set
  m=min(X_ii,X_jj)>0, γ=1−c∈(0,1],
  M=max_a X_aa, T=Tr X,
  C=K sqrt((n−r)(||X||_op+1)+|Z|(M+1)),
  D=(T+n)/||X||_F.
Then the positive radius
  ρ=min{1,m/2,γ m/4,(γ m/[8(C+D)])²}
satisfies
  ||Y−X||_F > ρ
for any Y∈CPSD_n (real or complex). Consequently dist_F(X,cl(CPSD_n))≥ρ and the only nonzero extreme DNN rays meeting the CPSD closure are the rank-one rays (these already lie in CP). A closed or open ball distinction is explicit: the theorem excludes every genuine finite Gram Y at distance ≤ρ; taking closure gives infimum≥ρ.

## 3. Tangent probes and uniform approximate zero-contact bound

Suppose Y_ab=Tr(A_a A_b), A_a actual finite PSD matrices (real symmetric or complex Hermitian, arbitrary dimension), with ||Y−X||_F≤ε≤1. The trace of each product is real nonnegative. For any Hermitian contraction H (||H||_op≤1; real symmetric in the real case) define real symmetric
  B_ab=Re Tr(H A_a A_b).
In the complex case conjugation and cyclic trace give symmetry; for real coefficient vector x, x^T B x=Tr(H(Σ x_a A_a)^2). Since I±H≥0, this proves −Y≤B≤Y in Löwner order. In particular ||B||_F≤Tr Y: entrywise |B_ab|≤sqrt(Y_aa Y_bb) by trace Cauchy–Schwarz and ||A_b H||_2≤||A_b||_2.

Crucial contact estimate, stronger near zero:
  |B_ab| ≤ (Y_aa Y_bb)^(1/4) sqrt(Y_ab).
Here all norms are unnormalized Schatten norms. One derivation is Schatten Hölder with exponents 4,2,4 on A_a A_b=A_a^(1/2)(A_a^(1/2)A_b^(1/2))A_b^(1/2), followed by ||H||≤1. To avoid external norm facts, direct twice-HS-Cauchy also proves it:
  |Tr(H A_a A_b)|
   = |Tr((A_b^(1/2) H A_a^(1/2))(A_a^(1/2) A_b^(1/2)))|
   ≤ ||A_b^(1/2) H A_a^(1/2)||_2 sqrt(Tr(A_a A_b)).
The first square norm equals Tr(A_a H A_b H), nonnegative, and is ≤||A_a||_2 ||H A_b H||_2≤||A_a||_2||A_b||_2= sqrt(Y_aa Y_bb). This proves the displayed estimate with all exponents exact, allowing zero diagonals without division. Therefore if (a,b)∈Z, then 0≤Y_ab≤ε, and |B_ab|²≤(M+1)ε.

For the range defect, −Y≤B≤Y implies B=Y^(1/2) J Y^(1/2) for a real symmetric contraction J: each kernel vector of Y is annihilated by Y±B (PSD and zero quadratic), hence by B; conjugate on the support by the inverse square root, where −I≤J≤I, and extend by zero. Because PXP=0 and ||Y−X||_op≤ε, 0≤PYP≤ε P. Thus
  ||P B||_F² ≤ ||P Y^(1/2)||_F² ||J Y^(1/2)||_op²
             ≤ (n−r) ε (||X||_op+1).
Combining ordered zero entries and this bound,
  ||B−λX||_F ≤ C sqrt(ε).
Moreover |λ|≤||B||_F/||X||_F≤(Tr X+n ε)/||X||_F≤D. All bounds hold uniformly over factor dimension, H, and both fields.

## 4. Recover square roots from all tangent probes

Assume also ε≤m/2. Y_ii,Y_jj ≥m−ε>0. Put U=A_i²/Y_ii and V=A_j²/Y_jj (each PSD trace 1). Choose the Hermitian contraction H=sign(U−V), with zero eigenspaces assigned 0. This is real symmetric if factors real. Then
  ||U−V||_1=Tr(H(U−V))=B_ii/Y_ii−B_jj/Y_jj.
Write B=λX+E, with ||E||_F≤C√ε. Since |X_aa/Y_aa−1|≤ε/(m−ε) for a=i,j,
  ||U−V||_1 ≤ [2 C sqrt(ε)+2 D ε]/(m−ε)
             ≤ 4(C+D)sqrt(ε)/m, using ε≤1.

For completeness the necessary Powers–Størmer square-root inequality in its elementary form is proved here, not used as black-box. For PSD P0,Q0 let Δ=P0−Q0, J0=sign Δ. Then
  Tr(J0(P0²−Q0²))=Tr(|Δ|(P0+Q0)) ≥ Tr(Δ²).
Indeed P0²−Q0²=P0Δ+ΔQ0 and cyclic trace gives equality; Δ=Δ_+−Δ_−, Δ_+Δ_−=0, and positivity of Tr(Δ_+ Q0) and Tr(Δ_− P0) gives the inequality term by term. Since J0 is a contraction, trace duality gives ||P0²−Q0²||_1≥Tr(Δ²)=||P0−Q0||_2². Set P0=A_i/sqrt(Y_ii), Q0=A_j/sqrt(Y_jj), to obtain
  2(1−Y_ij/sqrt(Y_ii Y_jj)) ≤ ||U−V||_1.

But if ε≤γ m/4, then x=ε/m≤γ/4 and
  Y_ij/sqrt(Y_ii Y_jj) ≤ (c+x)/(1−x),
using X_ii,X_jj≥m and |Y_ab−X_ab|≤ε. Hence 1−ratio≥(γ−2x)/(1−x)≥γ/2, so the left side is at least γ. For ε≤(γ m/[8(C+D)])², the right side is at most γ/2. Contradiction, including ε=0. This proves the dimension-free radius.

## 5. Exact rational computation and replay

For rational X choose any rational basis of ker X or range X to construct P by rational Gram inverse. On symmetric upper-triangle coordinates b, form M_L representing L and append the last row representing <X,B>; call the resulting rectangular matrix M_*. Extremality gives full column rank. Its rational left inverse C_*=(M_*^T M_*)^(-1) M_*^T certifies exact reconstruction. For E=B−λX, the last coordinate is zero and L(E)=L(B). Since ||E||_F≤sqrt(2)||b_E||_2, any rational K≥2 Σ_ab |(C_*)_ab| certifies the displayed inverse-defect estimate (the absolute sum bounds operator norm). Replace ||X||_op by Tr X, take certified rational upper bound on sqrt expression and lower bounds on ||X||_F and γ from rational squared comparisons. Thus a positive rational ρ can be produced using finite rational linear algebra only; no PSD factor search and no deciding CPSD membership needed. γ positive from a rational nonzero 2×2 principal determinant; choose a rational lower bound by squared comparisons.

The standalone replay jan02-dnn-extreme-cpsd-closure-separation-replay.py supplies an exact rank-three rational C5 example with V rows (1,0,0),(1,1,−1),(0,1,0),(0,1,1),(1,0,1), X=VV^T. It checks rank(X)=3, nonnegative cycle support, P exact projection, ker L dimension one and exact rational inverse left identity, and computes explicit positive radius using m=γ=1 (nonedge 13), T=9,M=3 and ||X||_F≥1. It also checks actual real and Gaussian-integer Hermitian PSD factor examples with contraction probes, including both exact trace bounds and PSD order certificates, and noncommuting square-root inequality controls. Analytic proof above is universal; finite replay does not extrapolate dimensions. This is a strong structural separation result, not a claim that the full eight-order or smaller CPSD cone is closed/nonclosed. No new open-problem KPI without original exact question and further priority verification.
