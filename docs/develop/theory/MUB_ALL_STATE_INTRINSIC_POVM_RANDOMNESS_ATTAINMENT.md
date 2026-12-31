# Exact all-state attainment of maximal intrinsic POVM randomness

## Public question and priority boundary

Kriss Gutierrez Anco, Tristan Nemoz, and Peter Brown, *How much secure randomness is in a quantum state?*, arXiv:2410.16447v2 (4 November 2024), §4.1, Question 1 after Example 4.7 (PDF p.11), explicitly ask whether the optimum of Theorem 4.6 is attained for every quantum state. Their proof established only the supremum, with an approximating sequence approaching a non-extremal limiting measurement; their exact example is d=2. We answer Question 1 affirmatively in every finite dimension, for every state, including singular states, and every entropy parameter in their Theorem 4.6. Primary source https://arxiv.org/html/2410.16447v2 (Theorem 4.6, Eq.46 and 48, Question 1). Fionnuala Curran, *Quantum randomness beyond projective measurements*, arXiv:2605.18291v1 (18 May 2026), published October 2026, DOI 10.1088/2058-9565/aeb3a9, https://arxiv.org/html/2605.18291v1, §2–3, gives the same min-entropy upper bound, exact qubits, and skewed-SIC constructions for special state classes in dimensions admitting SICs. The present argument assumes no SIC existence. The pure-state all-dimensional existence result of Carles Roch i Carceller and Rafael Chaves, https://arxiv.org/abs/2612.37114, is prior and not independently claimed here; our result is for arbitrary mixed states, not just pure states. Targeted searches for a uniform rank-one extremal POVM on arbitrary mixed states, title and question citations, and state-dependent maximal intrinsic randomness did not identify a prior full answer. This is bounded priority, not an assertion of exhaustive worldwide literature coverage.

We do not address the second, qualitative experimental robustness question after Example 4.7, or fully device-independent certification.

## Theorem

For every density operator S on C^d, d >= 1, there is a rank-one extremal POVM with exactly d^2 linearly independent effects E_(b,j) such that Tr(S E_(b,j)) = 1/d^2 for every b,j. In particular it is minimally informationally complete. For d=1 the unique scalar effect 1 suffices. Below d >= 2.

### Construction and exact normalization

Diagonalize S in an orthonormal basis, writing its eigenvalues p_i >= 0, sum_i p_i=1. Write indices b,j,i,k in {0,...,d-1}. Let L=2^(d+2), m=d(d-1)/2, and choose
    e = (4/L)^m / (2^(d+1) d! d^2).
This positive rational constant depends only on d and is smaller than 1/(2d). Define
    a_(b,i) = 1/d + e (delta_(b,i)-p_b),
    omega = exp(2 pi i / d), theta_i=2 pi 2^i/L,
    v_(b,j)[i] = sqrt(a_(b,i)) exp(i b theta_i) omega^(ij),
    E_(b,j) = v_(b,j) v_(b,j)^* / d.
All a lie in [1/d-e,1/d+e], hence positive. Each E is a nonzero rank-one PSD matrix, without any rank assumption on S.
Column sums of A=(a_(b,i)) equal one. Weighted row sums sum_i a_(b,i)p_i = 1/d, since sum_i(delta_(b,i)-p_b)p_i=0. Fourier orthogonality sum_j omega^(j(i-k)) = d delta_(i,k) gives sum_j E_(b,j)=diag(a_(b,i)). Thus sum_(b,j) E_(b,j)=I and Tr(S E_(b,j))=(1/d) sum_i a_(b,i)p_i=1/d^2. Conjugate back to the original basis if desired.

### Informational completeness and extremality

For delta mod d define N_(b,delta)=sum_j omega^(-j delta) E_(b,j). The j-to-delta Fourier transform is invertible. Matrix N_(b,delta) is supported on the cyclic diagonal i-k=delta mod d; its coefficient at that location is sqrt(a_(b,i)a_(b,k)) exp(i b(theta_i-theta_k)). Different delta have disjoint coordinate supports, each of complex dimension d. It therefore suffices that the d by d matrix of these coefficients, indexed by b and i with k=i-delta mod d, is invertible for every delta.

At delta=0 the coefficient matrix is A. Its column sums give 1^T A=1^T. If Ax=0 for x in C^d, first sum_i x_i=0, then Ax=e x, forcing x=0. The determinant is also e^(d-1): A acts as e I on the zero-sum hyperplane and as identity on the one-dimensional quotient.

For delta != 0 consider its coefficient matrix B and the reference V corresponding to e=0. Put z_i=exp(i(theta_i-theta_(i-delta mod d))). Then V_(b,i)=z_i^b/d. All ordered differences 2^i-2^k with i!=k are distinct: the sign gives the order of i,k; the 2-adic valuation of the nonzero integer gives their minimum; its odd part is 2^|i-k|-1, recovering their maximum. In particular this holds for the cyclic wrap-around pairs; all magnitudes are <2^(d-1), so distinct ordered differences remain distinct mod L. Hence the z_i are distinct L-th roots. The chord distance of distinct L-th roots is at least 2 sin(pi/L) >=4/L, by concavity of sin on [0,pi/2]. Vandermonde therefore gives
    |det V| = d^(-d) product_(i<l) |z_l-z_i| >= d^(-d)(4/L)^m.
The geometric mean sqrt(a_(b,i)a_(b,k)) belongs to [1/d-e,1/d+e]; hence |B_(b,i)-V_(b,i)| <= e, and all entries of B and V have modulus <=2/d. Expanding determinant via permutations and telescoping each product yields
    |det B-det V| <= d! d e (2/d)^(d-1)
                      = (1/4) d^(-d)(4/L)^m < |det V|.
Thus B is nonsingular for every nonzero delta. All d^2 matrices N, and therefore all d^2 E, are complex-linearly independent. As E are Hermitian, they are real-linearly independent, a basis of the d^2-real-dimensional Hermitian space. This proves minimal informational completeness.

For extremality, suppose E_x=t F_x+(1-t)G_x for two POVMs with 0<t<1 and the same outcomes. For each x, positivity implies ker(E_x) is contained in ker(F_x) and ker(G_x): the zero expectation of a positive matrix implies membership in its kernel. Since E_x has rank one, F_x=c_x E_x and G_x=c'_x E_x for nonnegative scalars. Completeness and linear independence imply c_x=c'_x=1 for all x. The decomposition is trivial, proving extremality directly.

## Exact attainment

Theorem 4.6 of Anco–Nemoz–Brown gives the optimal supremum over POVMs in their source-and-measurement quantum side-information model, with equality for rank-one extremal measurements precisely when their outcomes are uniform on the normalized power state S. Their dictated powers are:
- for H_alpha^up, alpha>1, S=rho^(alpha/(2alpha-1))/Tr rho^(alpha/(2alpha-1));
- for H_alpha^down, alpha in [1/2,1) union (1,infinity), S=rho^(1/alpha)/Tr rho^(1/alpha).
Every such power is well-defined even for zero eigenvalues, since the exponent is strictly positive and the density matrix has at least one positive eigenvalue. Applying the theorem to this S provides an actual optimum, not only a limiting sequence. The optimum values are respectively 2 log d-H_(alpha/(2alpha-1))(rho) and 2 log d-H_(1/alpha)(rho). This answers their Question 1 for all parameter ranges in Theorem 4.6. Their reduction to rank-one extremal POVMs (Lemma 4.5 and Appendix B) is essential: the measurement is itself extremal, so its purification-based conditional entropy accounts for the stipulated measurement-device side information.

At von Neumann order 1, use S=rho. Each nonzero conditional Eve state given an outcome is pure for a rank-one effect on a purification; the entropy-independent reduction Lemma 4.5 gives precisely H(outcome)-H(rho)=2 log d-H(rho). For a global upper bound without extending Lemma 4.4 beyond its stated orders: pointwise H_1 <= H_alpha^down for every dilation and every alpha in [1/2,1). Infimum over dilations and supremum over POVMs preserve the inequality, and the upper bound from Theorem 4.6 tends to 2 log d-H(rho) as alpha increases to 1; no interchange of limits and extrema is required.

For min-entropy an explicit check independently handles singular rho: put T=Tr sqrt(rho), S=sqrt(rho)/T, use the construction in the diagonal basis of rho. Eve's unnormalized conditional states on a purification are F_x=sqrt(rho) E_x^T sqrt(rho). Guessing dual Z=(T/d^2)sqrt(rho) is feasible because on the support of rho,
    Z^(-1/2) F_x Z^(-1/2)
       =(d^2/T) rho^(1/4) E_x^T rho^(1/4)
is positive of rank at most one and trace (d^2/T)Tr(sqrt(rho)E_x)=1. Thus it is <= support identity, and Z >= F_x also holds on the full space (all operators vanish off the support). The guessing probability is at most Tr Z=T^2/d^2. Conversely the POVM E_x^T on Eve's space achieves sum_x Tr(E_x^T sqrt(rho) E_x^T sqrt(rho)) = sum_x (Tr(sqrt(rho)E_x))^2 = T^2/d^2, using rank-one effects. Therefore it is exactly T^2/d^2. Global optimality in the original side-information model also follows by pointwise H_min <= H_alpha^up for alpha>1, preserved by infimum and supremum; apply Theorem 4.6 and let alpha tend to infinity, again without exchanging limits and extrema. This establishes H_min=2log d-H_(1/2)(rho), consistent with Curran's general bound (Eq.5,13 and surrounding discussion).

The optimum is state/entropy-dependent: uniformity on rho itself is not normally optimal for other Renyi exponents. No claim of a universal fixed optimal measurement for all states, no fixed-trace or SIC constraint on the effects, and no dimension-independent robustness claim.
