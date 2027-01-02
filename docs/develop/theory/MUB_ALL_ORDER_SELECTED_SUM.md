# Arbitrary-rank selected-sum bound and equality rigidity for every number of measurements and outcomes

## Theorem and prior

Let k,n≥2. In a nonzero finite-dimensional complex Hilbert space let P_{a|i} (i=1,...,k, a=1,...,n) be any complete projective measurements, without any assumption that outcome ranks agree (zero outcomes allowed). For a selected outcome string s put S_s=Σ_i P_{s_i|i}. Define
```
μ_{m,n}(t)=(1−n^(-1)d/dt)^m t^n,
λ_{m,n}=largest root of μ_{m,n}.
```
Then
```
max_s ||S_s|| >= λ_{k,n}.
```
Moreover equality holds if and only if the tuple is an algebraic k-fold unbiased measurement (k-UM). In particular there is no assumption that a k-UM exists at the specified k,n; the lower bound alone does not assert its attainment.

This resolves the entire arbitrary-rank generalization of Designolle–Farkas, *k-fold unbiased measurements and maximal incompatibility*, arXiv:2609.20728v1, Theorem 9, Eq.22 and Section V.1 (https://arxiv.org/html/2609.20728v1). The primary explicitly leaves arbitrary rank beyond pairs, dichotomic measurements and triples open; their Appendix D.3 gives a harmonic reduction but not the all-order trace inequality. We credit those prior cases. Our earlier longer polynomial-correction proofs of the four- and five-setting slices and ternary/quaternary slices are subsumed, not distinct open-problem claims. The protected source [MUB_DESIGNOLLE_FARKAS_ALL_ORDER_UNBIASED_EQUIVALENCE.md](https://github.com/the-omega-institute/trureturing-source-theories/blob/17bc1b8cd6d66e199247072ed2eab1961e4ad523/docs/develop/theory/MUB_DESIGNOLLE_FARKAS_ALL_ORDER_UNBIASED_EQUIVALENCE.md), blob 983f626fcc0cc2cc30af630cc30436bcb2938422, source PR #2012, Part I, gives the formal block-Gram polynomial and scalar diagonal Schur path recurrence for actual algebraic UMs. That prior structural equivalence did not prove this lower bound for arbitrary projective tuples. We credit and rederive its simple-cycle Schur expansion in the equality proof below. The new ingredient is an averaged diagonal-block inverse trace recursion and its exact scalar Cauchy–Schwarz comparison, which needs no unbiasedness or rank assumptions.

Bounded public priority search (2 January 2027) for the precise arbitrary-rank selected-sum conjecture and later proof located the primary's explicit open statement, the separately indexed [arbitrary-rank selected-sum bound](https://www.emergentmind.com/open-problems/arbitrary-rank-selected-sum-bound), and no matching all-order solution. The protected source-theories search for all-order selected-sum/Schur trace matched the earlier algebraic-spectral structural proof and unrelated material, not this general bound. This is not a guarantee of exhaustive global priority. This theorem concerns the selected-sum upper bound used in incompatibility robustness, not a universal compatibility lower bound or an assertion of physical maximizer existence. Written analytic proof plus exact symbolic and matrix replay, not a full native Lean formalization.

## 1. Formal polynomials and two recurrences

Write α=1/n, t=x+1, and
```
p_m(x)=Σ_{j=0}^{min(m,n)} (−1)^j binom(m,j)(n)_j α^j (x+1)^(m−j).
```
Here (n)_j is falling factorial. This is a monic polynomial of degree m, with p_0=1 and p_1=x. Directly by the derivative expansion,
```
p_m(x)=(x+1)^(m−n) μ_{m,n}(x+1).
```
The polynomial definition is valid for every m,n, including m<n (where the apparent negative power cancels the known zero factor in μ) and m>n (where the extra factor is a nonnegative power). We only evaluate the rational expression at positive x+1.

The exponential generating function is
```
Σ_{m≥0} p_m(x) z^m/m! = exp((x+1)z)(1−αz)^n.
```
Differentiating in x gives p'_m=m p_{m−1}. Using the primary derivative recurrence μ_m=μ_{m−1}−α μ'_{m−1}, the above relation gives, for m≥2,
```
p_m=[x+(m−1)α]p_{m−1}−(x+1)(m−1)α p_{m−2}.     (1)
```
Indeed apply the derivative to μ_{m−1}(t)=t^(n−m+1)p_{m−1}(t−1), multiply back by t^(m−n), use nα=1 and p'_{m−1}=(m−1)p_{m−2}. Because both sides are polynomials, the identity holds even at the apparent singular point. The m=1 version is p_1=x with its second term absent.

Differentiating the generating function in z instead shows the second useful recurrence
```
p_m=x p_{m−1}−Σ_{l=1}^{m−1}(m−1)_l α^l p_{m−l−1}. (2)
```
Indeed its logarithmic derivative is x−Σ_{l≥1} α^l z^l (since nα=1); the stated coefficient follows immediately.

The μ_m polynomials are real-rooted with nonnegative roots: from a real-rooted polynomial with nonnegative roots, the operation (1−αd/dt) retains repeated roots with multiplicity lowered by one and finds the other roots by logarithmic derivative 1/α in the gaps and above the largest root. No root appears below the smallest root since the logarithmic derivative is negative there. The largest root strictly increases each step because above the previous largest root the logarithmic derivative strictly decreases from infinity to zero. Thus λ_{k,n}>1 when k≥2; set λ=λ_{k,n} and x=λ−1>0. For every m<k, λ exceeds every root of μ_{m,n}, so p_m(x)>0 (its leading coefficient is positive and x+1=λ>0). At m=k, p_k(x)=0. This includes k>n without special cases: the additional p_m zeros at x=−1 are irrelevant at x>0.

## 2. Actual block Gram matrices and positive Schur complements

Let d>0 be the physical Hilbert dimension. For every selected outcome P_i of a measurement choose an isometry V_i of its range into the physical space, P_i=V_i V_i*. Allow the zero range as an empty summand. For a subset T of selected settings, let V_T=[V_i]_{i∈T}, G_T=V_T*V_T, B_T=G_T−I on the direct sum of the selected ranges, and S_T=V_T V_T*. Nonzero spectra of G_T and S_T agree; hence if S_T≤λ I then G_T≤λ I on the direct sum (zero eigenvalues cause no problem). Each diagonal block of B_T is zero, and its offdiagonal blocks are V_i*V_j.

Under the assumption that all full S_s have norms strictly less than λ, every partial S_T also has norm strictly below λ by extending the string and adding positive projections. Thus xI−B_T=λI−G_T is positive definite, with inverse R_T. The assertion is vacuous but harmless for the zero-dimensional direct sum; its traces are zero.

For i∈T, the usual block Schur complement formula yields the actual diagonal inverse
```
D_{T,i}:=[(R_T)_{ii}]^(-1)
       =x I_i − V_i* V_{T−i} R_{T−i} V_{T−i}* V_i.       (3)
```
The empty i block has trace zero. This formula is simply block inversion in a positive definite matrix, not an approximation. When the full comparison is non-strict, proper subsets will still be positive definite; then the right side remains defined for the full subset and its Schur complement is PSD even if the full inverse does not exist. We will use that later.

## 3. Averaged scalar trace recursion: the full lower bound

All outcome averages independently select each outcome with probability α, and all setting-subset and distinguished-anchor choices are uniform. Denote
```
F_m=E_{|T|=m,outcomes} [Tr R_T/d],  F_0=0.
```
For fixed T,i and all other outcomes, average the ordinary trace of (3) over the outcome at setting i. Completeness Σ_a V_i V_i*=I and cyclic trace give
```
E_{a_i} [Tr D_{T,i}/d]
 = α x − α Tr(G_{T−i} R_{T−i})/d.
```
Here the average dimension of a selected outcome is αd regardless of the individual ranks, including zero outcomes. Since G_U=(x+1)I−(xI−B_U), one has G_U R_U=(x+1)R_U−I. The average dimension of |U| selected ranges is |U|αd, as a direct sum; it need not be the rank of their physical sum. Averaging the preceding identity over T, i∈T and remaining outcomes yields exactly
```
A_m := E [Tr D_{T,i}/d]
    = α [x+(m−1)α−(x+1) F_{m−1}].                    (4)
```
Deleting a uniformly chosen i from uniform T gives a uniform (m−1)-subset; this justifies the same F_{m−1}, not a conditioned or rank-weighted variant.

On the other hand
```
B_m:= E [Tr (R_T)_{ii}/d] = F_m/m,
E [dim ran P_i/d]=α.
```
The block (R_T)_{ii} is positive definite on any nonzero selected range and its inverse is D_{T,i}. Scalar Cauchy–Schwarz over all its eigenvalues and all finite average choices gives
```
A_m B_m >= α².
```
Explicitly apply Cauchy–Schwarz to the lists of square roots of every positive eigenvalue and its reciprocal, each multiplied by the square root of its averaging weight divided by d. Zero ranges contribute empty lists; the total mass is exactly α>0. In particular A_m>0. Combining with (4) yields the exact recursive inequality
```
F_m >= mα/[x+(m−1)α−(x+1)F_{m−1}],                  (5)
```
whose denominator is strictly positive.

For m=1 the value is F_1=α/x=α p_0/p_1. For m<k, inductively assume F_{m−1} >= (m−1)α p_{m−2}/p_{m−1} (with F_0=0). Equation (1) makes the denominator of (5) at most p_m/p_{m−1}>0. Therefore
```
F_m >= mα p_{m−1}/p_m,    1≤m<k.                    (6)
```
At m=k, (4) and (6) instead give
```
A_k/α <= x+(k−1)α−(x+1)(k−1)α p_{k−2}/p_{k−1}
        = p_k/p_{k−1} = 0,
```
contradicting A_k>0. This proves the desired bound for all k,n and arbitrary ranks. The crucial recursion (5) compares scalar expected traces rather than incorrectly asserting an operator Jensen relation for arbitrary repeated-word moments.

## 4. Equality forces scalar diagonal Schur data at every proper subset

Suppose now all full selected sums satisfy S_s<=λI. For any proper subset T of size m<k, fix its outcomes and average uniformly over all missing outcomes. The full assumed bound implies
```
S_T+(k−m)α I<=λI.
```
Thus every proper λI−G_T is positive definite on its direct sum, with R_T as before. The whole argument through (6) remains valid for all m<k.

For the full T of size k, define D_{T,i} by the right-hand side of (3), without using any full inverse R_T. Since λI−G_T>=0 and the proper complementary block is positive definite, D_{T,i}>=0 by positive Schur complement. Formula (4) still holds (it only used the right-hand side). Consequently
```
0<=A_k/α = x+(k−1)α−(x+1) F_{k−1}<=0.
```
It follows F_{k−1}=(k−1)α p_{k−2}/p_{k−1}, and every full D_{T,i}=0: a finite average of normalized traces of PSD operators is zero, so each positive summand vanishes.

For smaller m, equality in F_m's target value in (6) implies equality in the previous F_{m−1} target, since x+1>0 and the reciprocal of the positive denominator in (5) is strictly increasing in F_{m−1}. Descend from m=k−1 to obtain equality at every proper size. The Cauchy inequality at each proper size is also equality; hence all positive eigenvalues of each (R_T)_{ii} over every setting subset, anchor and outcome string at that size are the same scalar. This follows from the equality case of scalar Cauchy–Schwarz in the explicit square-root lists: ratios of the two lists are equal, so every eigenvalue is constant. Its value is F_m/(mα)=p_{m−1}/p_m. Therefore
```
(R_T)_{ii}=(p_{m−1}/p_m) I_i,   |T|=m<k,
D_{T,i}=(p_m/p_{m−1}) I_i,     |T|=m≤k.              (7)
```
The m=k statement means D=0 using p_k=0, not inversion of a singular full matrix. All statements are automatic on empty ranges. This shows full scalar Schur data at one special x; no spectral identity at other x is assumed.

## 5. Scalar Schur data at one x imply all actual algebraic cycle relations

We spell out the simple directed-cycle block expansion, credited to the protected all-order equivalence proof Part I, to establish equality rigidity without assuming spectral heredity or constant ranks.

For i∉A, A a set of l distinct other settings, define
```
C_{i,A}=Σ_{π permutation of A} B_{i,π1} B_{π1,π2} ... B_{πl,i}.
```
This operator acts on ran P_i; under inclusion isometry it is the compressed sum of all products of the l other projections (both ends P_i). Thus the required algebraic unbiasedness at order m is C_{i,T−i}=(m−1)! α^(m−1) I_i for every selected m-tuple and all anchors. We prove these simultaneously for each m.

For any proper invertible submatrix, block inverse offdiagonal identity is
```
(R_U)_{a,b}=(R_U)_{a,a} Σ_{c∈U−a} B_{a,c} (R_{U−a})_{c,b},
    a≠b.
```
This follows directly from Schur block inverse; if a has zero range the equality is vacuous. The right side of (3) can be written x I_i−Σ_{a,b∈T−i} B_{i,a}(R_{T−i})_{a,b} B_{b,i}. Repeatedly substitute the offdiagonal inverse identity until the current vertex equals b, when the diagonal factor is used. The residual set shrinks strictly each step, so this gives a finite sum of simple cycles, one term for each ordered list of distinct intermediate vertices a_1,...,a_l, ending back at i. The term has diagonal factors from residual sizes m−1,m−2,...,m−l, inserted between consecutive B factors. There is exactly one expansion path per ordered list (the last vertex is b), so no missing multiplicity. By (7) those factors are scalar p_{j−1}/p_j and telescope to p_{m−l−1}/p_{m−1}. This proves
```
D_{T,i}=x I_i − Σ_{l=1}^{m−1} (p_{m−l−1}/p_{m−1})
                          Σ_{A⊆T−i, |A|=l} C_{i,A}.       (8)
```
Only proper submatrix inverses are used, so (8) remains valid for the full singular comparison.

Induct on m≥2, with no nontrivial relation at m=1. For l≤m−2 every C_{i,A} is the corresponding literal smaller cycle relation by induction, hence equals l! α^l I_i, with sum over A giving (m−1)_l α^l I_i. Equation (7) gives D_{T,i}=(p_m/p_{m−1})I_i. Multiply (8) by p_{m−1}, compare to the formal cycle recurrence (2), and note the final l=m−1 coefficient p_0=1. The only remaining term is exactly
```
C_{i,T−i}=(m−1)! α^(m−1) I_i.
```
This holds for every choice of settings, anchor and outcomes, at every m including full k. In particular all pair compression relations P_i P_j P_i=α P_i follow (equal positive ranks are then automatic by trace and completeness, but were not used). The full m=k relation is exactly algebraic k-fold unbiasedness of the primary authors.

## 6. Converse without a prior spectral-equivalence hypothesis

Suppose the tuple is genuinely algebraic k-UM. Summing the algebraic relations over any unused outcome and using completeness gives every lower-order cycle relation C_{i,A}=|A|! α^|A| I_i (equivalently the primary heredity theorem). We show xI−B_T>=0 for all selected T by induction at the same special x, and scalar diagonal resolvents for proper T.

For m=1, xI−B_T=xI>0 with diagonal factor 1/x=p_0/p_1. Assume all proper smaller submatrices have positive inverses and the scalar diagonal factors p_{j−1}/p_j. The path expansion (8) of the Schur complement uses only those proper submatrices. Substituting the actual cycle relations and using (2) gives its value (p_m/p_{m−1}) I_i, positive definite when m<k, zero at m=k. A Hermitian block matrix with positive definite complementary block is PSD exactly when its Schur complement is PSD, and is PD if both are PD. Thus xI−B_T is PD for m<k and PSD for m=k. All its proper diagonal inverse blocks equal p_{m−1}/p_m by block inversion, completing induction. This gives G_T<=λI and hence every full selected S_s<=λI, even if some ranges were empty. Section 3 forces the maximum to equal λ. This proof of converse does not require the separate protected spectral-equivalence theorem, though it is consistent with that theorem.

## 7. Evidence and implications

The accompanying exact replay verifies both formal recurrences and derivative relation on a deterministic mixed m,n grid including m>n, and verifies the full averaged Schur trace identity, scalar Cauchy inequality and individual simple-cycle expansion on literal rational projection tuples with unequal and zero ranks. The exact replay passes 540 recurrence/derivative/zero-padding comparisons, 912 literal rational Schur-anchor checks, 2,792 simple path terms, and 96 binary Pauli equality/cycle controls. These are finite exact regression checks; the arbitrary parameter result is the analytic proof in Sections 1–6. The selected-sum lower bound and equality characterization are now both unconditional as mathematical statements (conditional only on tuple existence for attainment). No new public conjecture KPI is claimed for individual finite slices or the separate spectral-equivalence theorem already delivered. The physical existence problem for nonbinary higher-order UMs and the independent universal incompatibility hierarchy remain distinct questions.
