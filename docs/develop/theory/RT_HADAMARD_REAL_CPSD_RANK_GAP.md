# Exact real CPSD rank dichotomy for the balanced Hadamard matrix family

**Theorem.** For every integer k>=1, let
M_k = [[I_k, J_k/k], [J_k/k, I_k]],
a completely positive matrix of order 2k. Its complex CPSD rank is k and its real CPSD rank is
[
\operatorname{cpsd-rank}_{\mathbb R}(M_k)=
\begin{cases}
k,&\text{if a real Hadamard matrix of order }k\text{ exists},\\
2k,&\text{otherwise}.
\end{cases}
]
More structurally, in every real or complex CPSD factorization of M_k, after restriction to common support, either the factor dimension is k and all 2k factors are rank-one orthogonal projections, or every factor has rank at least two and the dimension is at least 2k. Thus no intermediate dimension is possible. This proves the exact public question without presuming the unresolved Hadamard existence conjecture.

**Primary target.** S. Gribling, D. de Laat and M. Laurent, *Matrices with high completely positive semidefinite rank*, Linear Algebra and its Applications 513 (2017), 122–148, [DOI 10.1016/j.laa.2016.10.015](https://www.sciencedirect.com/science/article/pii/S0024379516304888), [full author manuscript, page 6, Question 2.4](https://optimization-online.org/wp-content/uploads/2016/05/5448.pdf), asks explicitly whether the real CPSD rank of M_k is 2k if no real Hadamard matrix of size k exists. The authors' Proposition 2.3 proves the known complex rank k, real rank between k and 2k, and the equivalence real rank=k iff a real Hadamard exists. They give numerical evidence at k=3,5,6,7 but leave nonexistence of intermediate ranks open. Sander Gribling's [2019 thesis, Chapter 2, p23, Question 2.3](https://ir.cwi.nl/pub/28887/Thesis_S_Gribling.pdf) repeats the question. We credit those known endpoints and prove the missing gap. This is not the different question about whether completely positive n×n matrices always have CPSD rank ≤n (thesis Question 2.4), which was addressed by our separate weighted two-row construction. One distinct KPI for this exact Hadamard-rank question only.

## 1. Definitions and elementary orthogonality

The real (respectively complex) CPSD rank is the smallest d for which there are real symmetric (respectively complex Hermitian) positive semidefinite d×d factors whose Gram matrix under trace inner product equals M_k. A CPSD factorization of M_k consists of X_1,...,X_k,Y_1,...,Y_k, all PSD, such that
Tr(X_i X_j)=Tr(Y_iY_j)=delta_ij, Tr(X_i Y_j)=1/k.
Every factor is nonzero and has squared Hilbert–Schmidt norm 1. Distinct X's have orthogonal ranges, as do distinct Y's: for PSD A,B, Tr(AB)=0 implies A^(1/2) B A^(1/2)=0 by its trace and PSD property, hence B^(1/2) A^(1/2)=0, which implies AB=BA=0.

The sums of the two families are equal because
||sum_i X_i - sum_j Y_j||_HS^2=k+k-2*k²/k=0.
Let S denote this common PSD sum. Restrict all operators to its support (any vector in its kernel must be annihilated by every nonnegative summand). Write d' for the dimension of that support. The support projections P_i,Q_j of X_i,Y_j respectively resolve the identity in either family, and because of pairwise orthogonal ranges we have X_i=S P_i=P_i S, Y_j=S Q_j=Q_j S. This elementary equality is the crucial common-operator constraint; it does not assert that P and Q commute across the two families.

## 2. New rank-one rigidity and the dimension gap

Suppose ANY factor has rank one; exchanging the two partitions and relabeling if necessary, call it X_1. Its sole positive eigenvalue is 1 because Tr(X_1²)=1, so X_1=u u* for a unit vector u. Since the other X_i annihilate u and S=sum_i X_i, we have S u=u.

Let E=ker(S-I) be the eigenspace of S for eigenvalue 1 within its support. Each Q_j commutes with S, and hence restricts to an orthogonal projection on E. The cross trace identity now gives
1/k = Tr(X_1 Y_j) = <u, Y_j u> = <u, Q_j u> >0.
Therefore the projection Q_j|E is nonzero, with integer rank at least 1. On E the factor Y_j=S Q_j agrees with this projection. It follows that the contribution to Tr(Y_j²) from E is its rank, at least 1. But the entire Tr(Y_j²) is exactly 1 and other eigenspace contributions are nonnegative; consequently the rank on E is exactly one, and Y_j vanishes on E^perp. Thus EVERY Y_j is a rank-one projection supported on E. Since these projections have pairwise orthogonal ranges, their sum S is itself a rank-k orthogonal projection. After common-support restriction, S=I_k and d'=k. Every X_i=S P_i=P_i is then an orthogonal projection and Tr(X_i²)=1 forces rank one.

This proves the claimed dichotomy: whenever some factor has rank one, the common support has precisely dimension k and all factors are rank one. Conversely if none has rank one, then each of the k mutually orthogonal X_i has rank at least two, hence their range sum has dimension d'>=2k. In particular every factorization of any original dimension d<2k must be the k-dimensional rank-one structure with possible irrelevant zero padding.

In the real case the rank-one structure gives two real orthonormal bases (u_i) and (v_j) of R^k, with |<u_i,v_j>|²=1/k. In the u-basis, the matrix with entries sqrt(k)<u_i,v_j> has entries ±1 and orthogonal columns of length sqrt(k); it is a real Hadamard matrix. Therefore if no real Hadamard exists at order k, there is no real CPSD factorization in any dimension less than 2k. This is the missing lower bound in the primary question, and holds for all k, not just the numerical cases.

## 3. Known endpoint constructions, restated exactly

For each k>=1, take in C^k the coordinate orthonormal basis and the normalized Fourier basis v_j with entries omega^{a j}/sqrt(k) for a,j in {0,...,k-1}, omega=exp(2 pi i/k). Orthogonality follows exactly from the geometric character sum. Their rank-one orthogonal projection families have cross squared overlaps 1/k, hence trace Gram M_k. Any CPSD representation has d>=k because the k nonzero X_i have mutually orthogonal ranges, giving complex rank exactly k.

For a complex Hermitian matrix H, let R(H) be the real 2k×2k block matrix [[Re H,-Im H],[Im H,Re H]]. This represents H on the underlying real vector space; R is real-linear, multiplicative, symmetric on Hermitian matrices, and maps positive semidefinite matrices to positive semidefinite ones (the real quadratic form equals the complex Hermitian quadratic form on the corresponding complex vector). Also Tr(R(H)R(K))=2 Re Tr(HK); for Hermitian H,K the trace inner product is real. Thus the map H→R(H)/sqrt(2) preserves these Gram values, proving a real PSD representation of M_k in dimension 2k. If a real Hadamard exists, its normalized columns and the coordinate basis instead directly give a real rank-one projection representation in dimension k, which is minimal by the same orthogonality bound.

The k=1 case is included: M_1 is the 2×2 all-ones matrix, Hadamard [1] exists, and both ranks equal one. For k=2 the real Hadamard exists as well. For every odd k>=3 or k≡2 mod4 with k>=6, classical Hadamard parity obstruction gives no real Hadamard, so the real CPSD rank is exactly 2k. At unresolved multiples of four the theorem is an exact equivalence with Hadamard existence, NOT an existence theorem for those matrices.

## 4. Scope and verification

The results of Proposition 2.3 of GdLL are explicitly credited (complex rank, Hadamard equivalence at real rank k and doubled upper bound). The new part is the no-intermediate-dimension theorem derived from the shared positive operator and a single rank-one factor; it is independent of any numerical heuristic. Targeted public searches for the exact 2017 question, the 2019 thesis question, CPSD rank Hadamard 2k, and rank-one/dimension-gap variants found the two primary questions and older/later references but no published exact general solution. Exact Omega org PR searches on Gribling Hadamard rank, CPSD rank 2k, and thesis Question 2.3 returned no matching PR. This is bounded priority evidence; independent mathematical review requested.

Replay /agent_notes/dec31-hadamard-cpsd-gap-replay.py verifies complex Fourier orthogonality over exact cyclotomic polynomial rings (k=1,...,8), all actual doubled realification trace Gram entries in those dimensions, and exact rational real rank-one projection Gram entries for Sylvester Hadamards at k=1,2,4,8,16. The general rank gap is proved by Section 2, not inferred from finite checks. Written mathematical proof + exact replay, no Lean claim.
