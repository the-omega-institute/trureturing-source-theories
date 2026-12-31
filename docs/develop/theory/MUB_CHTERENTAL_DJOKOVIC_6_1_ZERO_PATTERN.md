# Chterental–Đoković Problem 6.1 (zero-pattern persistence): explicit negative answer at order six

## Primary question and scope

O. Chterental and D. Ž. Đoković, On orthostochastic, unistochastic and qustochastic matrices, arXiv:0708.4051v1 (2007), §6, Problem 6.1, page 28 (PDF index 27), asks after the general critical/singular-point classification whether the phenomenon that, for n ≤ 4, real singularity of the squared-entry map depends only on zero positions persists in higher dimensions. The authors' §2, p.5 (PDF index 4), explicitly defines real singularity by rank(dφ_r)<dim O(n)=n(n−1)/2, i.e. lack of injectivity, not lack of surjectivity onto the doubly stochastic affine space. This is the original map on O(n), not on a sign quotient or a fixed support submanifold. Source https://arxiv.org/pdf/0708.4051. We answer the expressly posed zero-pattern persistence question negatively. The general classification for all real, complex, and quaternionic matrices is a separate broader question and is not claimed.

## Exact differential and a complete dense-off-diagonal criterion

Write φ(X)=(X_ij²). For X∈O(n), the full tangent space is T_X O(n)={Y:XᵀY+YᵀX=0}. Indeed differentiation of XᵀX=I gives the condition; conversely A=XᵀY skew implies Y=XA and is tangent via X exp(tA). The differential is 2X∘Y (factor 2 is immaterial for kernel). The codomain is the affine space of row/column sums one, so its tangent embeds faithfully into all real matrices. Therefore kernel consists exactly of tangent Y supported on the zero positions of X.

Suppose n≥3 and the zero positions are precisely the main diagonal. Then Y=diag(z_1,...,z_n) and the tangent equation at (i,j) is z_i X_ij+z_j X_ji=0. If any z_i=0, every z_j vanishes because all off-diagonal entries are nonzero. Thus any nonzero kernel vector has all z_i nonzero and its entries are determined by z_1, so the kernel has dimension at most one.

There is also an exact complete criterion for this support: X is singular iff DX is skew-symmetric for some diagonal sign matrix D. To see the forward direction, let Z=diag(z_i) be a nonzero tangent kernel. The tangent equation XᵀZ+ZX=0 says ZX is skew. Since any real skew matrix is normal, (ZX)(ZX)ᵀ=(ZX)ᵀ(ZX). Orthogonality makes this Z²=Xᵀ Z² X, hence XZ²=Z²X. Every off-diagonal X_ij is nonzero, forcing z_i²=z_j² for all i,j. Thus Z=λD with λ>0 and DX skew. Conversely such D is a nonzero diagonal tangent kernel. In this support, singularity is therefore equivalent to a numerical sign-skew-symmetry condition; any singular point has rank n(n−1)/2−1. In odd dimension no such skew orthogonal DX can exist (determinant of an odd skew matrix is zero).

## Two explicit orthogonals with identical support in O(6)

Let Q=N/91, with the following literal integer numerator:

N =
[  0, -81,   4,  22,   8,  34 ]
[ 81,   0, -22,   4, -34,   8 ]
[ -4,  22,   0, -41,   4,  78 ]
[-22,  -4,  41,   0, -78,   4 ]
[ -8,  34,  -4,  78,   0,  31 ]
[-34,  -8, -78,  -4, -31,   0 ]

It is skew and NNᵀ=8281 I. For a structural derivation, set J=diag(J_2,J_2,J_2), J_2=[[0,-1],[1,0]], v=(1,2,3,4,5,6)ᵀ, w=Jv=(-2,1,-4,3,-6,5)ᵀ, H=I−2vvᵀ/91. H is symmetric orthogonal using vᵀv=91, and HJH=J+2(vwᵀ−wvᵀ)/91=Q. Thus Q is orthogonal and skew; all its off-diagonal entries are visibly nonzero. Equivalently the within-pair off-diagonal numerators are nonzero because the squared pair norms are 5,25,61 and no 2 times such norm equals 91. Cross-pair entries are nonzero because the six ratios w_i/v_i are distinct. Q is singular: Y=I is a nonzero tangent kernel since Qᵀ+Q=0, and Q∘I=0. Indeed actual path Q exp(−tQ)=Q cos t + I sin t realizes tangent I. Its kernel has precisely dimension one (all z_i equal by the displayed pair constraints), hence rank 14.

Let X=C/√5 where the symmetric integer matrix is

C =
[ 0,  1,  1,  1,  1,  1 ]
[ 1,  0,  1, -1, -1,  1 ]
[ 1,  1,  0,  1, -1, -1 ]
[ 1, -1,  1,  0,  1, -1 ]
[ 1, -1, -1,  1,  0,  1 ]
[ 1,  1, -1, -1,  1,  0 ]

This standard matrix is also explicitly listed in Bailey–Craigen, On orthogonal matrices with zero diagonal, arXiv:1810.08961v2, Example 2.2 (originally Example 1.2). It is the ordinary Paley conference kernel for the field of five elements (the first index is ∞; finite off-diagonal C_ab=χ(a−b), χ=+1 on 1,4 and −1 on 2,3). Direct integer multiplication gives CCᵀ=5I, hence X∈O(6). Every off-diagonal entry is nonzero. Any tangent kernel is diagonal Y=diag(z_i). Symmetry of X and its nonzero off-diagonal entries imply z_i+z_j=0 for every i≠j. Using indices 1,2,3 forces these three z's to zero; combining 1 with the others forces every z_i=0. Thus φ has injective differential at X and rank 15.

Both squared-entry images have exactly the six diagonal zeros; all 30 off-diagonal entries are strictly positive. Both are doubly stochastic because of orthogonality. They are actual points of O(6) in the domain of the cited φ. If one wants both in SO(6), Q has determinant +1; multiplying X on the left by a single row sign if necessary makes its determinant +1 and preserves singularity via a smooth diffeomorphism leaving φ unchanged. No ambiguity about inequivalent supports or fixed-support tangent spaces arises.

Consequently identical zero-position patterns can carry singular and nonsingular real points. This refutes persistence of the zero-pattern phenomenon in Problem 6.1.

## Stronger every-even-order failure

For any even n=2m, choose integer v_{2k}=2^k, v_{2k+1}=2^{2k+1} for k=0,...,m−1 and J=diag(J_2,...,J_2), w=Jv. The same Householder formula Q=J+2(vwᵀ−wvᵀ)/(vᵀv) yields a rational skew orthogonal matrix. Since v_0=1 and every other entry is even, s=vᵀv is odd; neither within-pair numerator −s+2(v_{2k}²+v_{2k+1}²) can vanish. Across pairs, the ratios w_i/v_i are the distinct numbers −2^{k+1} and 2^{−k−1}, so every cross-pair entry is nonzero. Thus this is a singular zero-diagonal dense-off-diagonal orthogonal in every even order.

For all even n≥6, Bailey–Craigen (arXiv:1810.08961v2, Theorem 3.2) gives a real symmetric orthogonal with exactly the same zero pattern. The dense-off-diagonal criterion above, or directly the pair equations z_i+z_j=0, makes each such symmetric orthogonal nonsingular. Therefore the failure of the Chterental–Đoković zero-pattern persistence phenomenon occurs in every even order ≥6, not only at order 6. The known symmetric OMZD existence theorem is explicitly credited, and is not claimed as new. Odd dimensions with this particular diagonal-only zero pattern are always nonsingular; no general odd-order support classification is asserted.

## Exact replay and prior-work boundary

A standalone integer-only JS replay is sealed separately. Matrix Gram, symmetry, exact zero masks and tangent Jacobian ranks require no floating point, square-root approximation, or external solver.

Repository-first: inspected current accessible organization PR search “orthostochastic singular zero pattern” (no hits); adjacent protected core Chen–Dey order-four/five work concerns global lifting of prescribed squared matrices, not the differential at a lift. Literature searches on Chterental–Đoković Problem 6.1, orthostochastic singular zero pattern, conference/skew same support, SIPP/transversality, and later critical point results did not locate this specific negative example or another answer to the zero-pattern persistence subquestion. Curtis–Shader (LAA 2020), Strong Inner Product Property, is relevant nearby but concerns a different transversality problem. Tadej–Życzkowski's defect addresses unitary regularity, not this real support claim. This is a bounded search, not an absolute priority guarantee. The broad Problem 6.1 remains open beyond this explicit negative clause. No claims on H³ quartet classification, C6 MUB existence, or any other open problem are made.


# Independent audit: Chterental–Đoković Problem 6.1 zero-pattern persistence

PASS, 2026-12-31. Primary https://arxiv.org/pdf/0708.4051 p28 (PDF index27) explicitly asks whether real singularity depending solely on zeros persists above dimension four, alongside the broader characterization. p5 (index4) defines real singularity as rank less than dim O(n), i.e. noninjectivity, while the complex/quaternionic definition is nonsurjectivity. Thus two actual real O(6) matrices with equal support and differing derivative ranks fully answer the separately posed persistence clause negatively, not the entire Problem 6.1. The physical map is entrywise squares on full Lie group.

Proof audit: differentiating XᵀX=I gives XᵀY+YᵀX=0; XᵀY is skew and exponential produces every tangent. Kernel of 2X∘Y is literal support in zeros. Dense off-diagonal means Y=Z diagonal, with z_i X_ij+z_j X_ji=0. Any nonzero Z has every diagonal nonzero and all determined by z_1. Skew ZX normal, so ZX Xᵀ Z = Xᵀ Z² X. This implies Z² commutes with X, every off-diagonal nonzero gives all squares equal, Z=λD. Thus sign-skew characterization and nullity exactly one valid in this support. Odd order impossible because invertible skew odd-dimensional matrix impossible. For skew Q, tangent I; for symmetric C/sqrt5, all z_i+z_j=0 forces zero via triangle. No fixed-support or sign quotient tangent is used.

Independent exact calculation in V8: literal N,C matrix Gram equal 8281I,5I; skew/symmetric identities, masks exactly diagonal, reflection formula N = 91J + 2(vwᵀ−wvᵀ), w=Jv all PASS. Separate right-tangent columns M_i,j (M_i,a δ_j,b − M_i,b δ_j,a) with gcd-normalized BigInt row elimination yield ranks 14,15. This differs from supplier's left-tangent columns and matches. Executed untouched supplier replay the accompanying dossier {"matrixAndRankChecks":218,"rankSkew":14,"rankSymmetric":15}. Both rank tests and matrix identities exact. Normalization irrelevant to ranks because denominator squared is nonzero.

Priority check: independent searches on Chterental Djokovic real singular orthostochastic zero patterns, conference/skew support rank differential, explicit Problem 6.1 persistence found primary plus adjacent work on support realizability over different fields, not this subquestion. This is bounded indexed search, not worldwide priority guarantee; no prior solution located. Note primary article's formula (2.1) omits factor 2 after its preceding correct Jacobian sentence; factor irrelevant to rank. No minimum-dimensionality claim (n=5 other supports not addressed), no full general critical/singular classification, no MUB6/H³ assertion.

Verdict: complete written negative answer of publicly posed persistence clause and general exact diagonal-zero criterion, independently replayed. No Lean status inferred. Candidate one scoped public problem KPI if normal delivery/priority gates pass.

## Supplement PASS: every even order n≥6
Primary Bailey–Craigen arXiv:1810.08961 https://arxiv.org/pdf/1810.08961 p5 Theorem 3.2 indeed guarantees symmetric OMZD(n) iff n even and n≠4. Their explicit A=J−I, B=αI+βJ, α=√(m²−1), β=(−α+√(2m−1))/m produce M=[[A,B],[B,−A]] with MMᵀ=m²I. For m≥3, β≠0 and α+β>0; M/m is orthogonal with exactly diagonal zeros. Symmetric dense-off-diagonal supports imply nonsingular by previous tangent proof. Example 2.2 is literal six-dimensional conference witness. Independent priority caveat: their work is existence of OMZD, not singularity persistence; credit retained.
The added skew family v_{2k}=2^k,v_{2k+1}=2^{2k+1} has only v0 odd, so denominator s odd. All within-block entries are ±(−s+2(v_i²+v_j²)) / s nonzero. Ratios (Jv)_i/v_i=−2^{k+1},2^{−k−1} are pairwise different, ensuring nonzero cross-block entries. Exact Householder skew+orthogonal derives as before; tangent I. Independent V8 BigInt replay dimensions 2..48 (24 even panels) verified 19,600 Gram identities, 39,200 symmetry+literal zero-mask identities. This proves same support differs in singularity in every even order ≥6, reserving n=4 excluded and odd-order only diagonal-zero nonsingular. No minimum-dimension claim. Supplemental proof PASS.
