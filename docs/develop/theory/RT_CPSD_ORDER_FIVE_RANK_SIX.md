# A 5×5 completely positive matrix of complex and real CPSD rank exactly six

**Main theorem.** The following integer matrix has ordinary rank four, completely positive rank six, and both complex and real completely positive semidefinite rank exactly six:
```
9 0 1 5 3
0 9 2 5 2
1 2 3 0 0
5 5 0 10 0
3 2 0 0 5
```
A separate explicit large-integer witness is proved by a short purely analytic argument requiring no finite computation. More generally, for each integer q>=1, outside a finite union of proper rational linear subspaces of R^(2q), a positive weighted complete bipartite K_{2,q} signless Gram matrix of order q+2 has complex and real CPSD rank exactly 2q. In particular the rank bound n fails at every order n>=5, even for matrices which are completely positive in the classical nonnegative-vector sense.

**Public exact targets and priority.** Gribling, de Laat, and Laurent, *Lower Bounds on Matrix Factorization Ranks via Noncommutative Polynomial Optimization*, Foundations of Computational Mathematics 19 (2019), 1013–1069, DOI [10.1007/s10208-018-09410-y](https://link.springer.com/article/10.1007/s10208-018-09410-y), final discussion explicitly asks for a 5×5 CPSD matrix with complex CPSD rank at least six. [arXiv:1708.01573v2](https://arxiv.org/abs/1708.01573) contains the same question. Gribling's 2019 CWI thesis [Chapter 2, Question 2.4](https://ir.cwi.nl/pub/28887/Thesis_S_Gribling.pdf) asks whether real or complex CPSD rank of every completely positive n×n matrix is at most n. Our witness answers the first question affirmatively and the latter negatively with the same proof; do not double-count. The older work explores a K_{p,q} support family for CP-rank lower bounds, and a different balanced bipartite construction for complex-vs-real CPSD separation. We explicitly credit these graph-based motivations; our positive **arbitrary edge weights**, equality of marginal sums and rank-profile subspace obstruction are the new argument. They do not depend on any noncommutative hierarchy certificate. Targeted literature searches through December 31 2026 on exact wording, CPSD rank six/order five, weighted K_{2,3}, and the same question found the primary source and later surveys but no matching resolution. Exact Omega org PR searches for order-five CPSD rank, weighted K2,3 CPSD and Gribling CPSD rank-six did not locate any corresponding result. This is bounded priority evidence, not absolute global priority or peer-review certification.

## 1. Actual CP matrix and exact upper bound

Given q>=1 and W=(w_ij)>0 of shape 2×q, define the (q+2)×(q+2) symmetric matrix G(W) by
G(W) = sum_{i=1}^2 sum_{j=1}^q w_ij (e_i+e_{2+j})(e_i+e_{2+j})^T.
Thus the two diagonal blocks are diagonal with entries respectively the row sums and column sums of W; the cross block equals W (and W^T). The sum gives a real nonnegative Gram factor with 2q columns sqrt(w_ij)(e_i+e_{2+j}). Taking its coordinate vectors as diagonals of 2q-dimensional PSD matrices gives an actual CPSD representation (both real symmetric and complex Hermitian). Hence CPSD rank_C<=CPSD rank_R<=CP rank<=2q. In fact CP rank is exactly 2q, because every nonnegative factor column meets at most one supported vertex from each partition (the intra-part zeros forbid two), and each of the 2q positive cross entries must be covered. The ordinary rank is q+1: x^TG(W)x=sum w_ij (x_i+x_{2+j})^2 vanishes exactly on the span of (1,1,-1,...,-1).

## 2. Any CPSD representation has a common central density operator

Suppose G(W) is the trace Gram matrix of complex Hermitian PSD matrices A_1,A_2,B_1,...,B_q of size d. The argument applies to real factors as a special case. The within-part off-diagonal zeros imply A_1A_2=0 and B_j B_k=0 for j≠k: if X,Y PSD and Tr(XY)=0 then X^(1/2)Y X^(1/2) is PSD trace zero, hence zero, which gives Y^(1/2)X^(1/2)=0 and XY=YX=0. The diagonal row/column sums ensure
||A_1+A_2-sum_j B_j||_HS^2 = sum_i G_ii + sum_j G_{2+j,2+j} -2 sum_ij w_ij = 0.
Consequently the sums are the identical PSD matrix S. Each family is pairwise orthogonal in ranges. Restrict all factors to the support of S, discarding any common nullspace, so the resulting S is positive definite on a space of dimension d'<=d. (For z in ker S, the sum of nonnegative scalar quadratic values A_i and respectively B_j vanishes, so every factor annihilates z.) If P_i and Q_j are the respective support projections, then S P_i=P_i S=A_i and S Q_j=Q_j S=B_j. Both sets of projections form orthogonal resolutions of the identity on supp S, and all commute with S.

Let H_h be the distinct positive eigenspaces of S with dimensions m_h and eigenvalues s_h>0. Since the projections commute with S, they restrict to orthogonal projections P_{i,h}, Q_{j,h} on each H_h, separately resolving its identity. Write integer rank vectors a_h=(rank P_{1,h},rank P_{2,h}), b_h=(rank Q_{1,h},...,rank Q_{q,h}); each has nonnegative entries and total m_h. Thus the cross weights satisfy
W = sum_h s_h^2 Z_h,   (Z_h)_ij=Tr(P_{i,h} Q_{j,h}).
The entries of Z_h are real nonnegative; Z_h has zero rows/columns for rank zero, row sums a_h, and column sums b_h. This is a necessary condition for every real or complex PSD matrix factorization, regardless of whether the two resolutions of identity commute with each other. We have used no simultaneous diagonalization of P with Q.

## 3. Rational subspace obstruction for every q

Fix a dimension m and one possible pair of rank vectors a,b with total m. Let R and C denote the numbers of nonzero rows and columns of the rank vectors, respectively. Then R<=2 and C<=q; moreover R,C<=m. The real vector space L(a,b) of matrices supported on the indicated active rows/columns and having row sums alpha a and column sums alpha b for some real alpha has an integer spanning set:
one matrix a b^T (row sums m a, column sums m b);
and the (R-1)(C-1) elementary four-entry rectangle matrices with alternating +/-1, obtained by taking the first active row and column as anchors and each other active row and column as their opposite corners.
Indeed subtract alpha a b^T/m to get a matrix with zero row and column sums, and the indicated rectangles span exactly that translation space (their free entries in the non-anchor submatrix independently determine the other entries). The dimension is therefore 1+(R-1)(C-1), at most m: if R=1 it equals 1; if R=2 it equals C<=m.

By Section 2, W lies in a sum of L(a_h,b_h) whose spectral block dimensions sum d'. If d<=2q-1, there are only finitely many possible block-size partitions and nonnegative integer rank profiles, and each resulting sum is a rational linear subspace of dimension at most sum_h m_h=d'<=2q-1, strictly below the ambient 2q. Thus W lies in their finite union. Outside the union, no such lower-dimensional CPSD factorization exists; the diagonal upper construction in Section 1 establishes equality 2q. The complement is open and dense and full Lebesgue measure in the positive weight chamber, and includes rational weights.

**Analytic explicit integer witness, no enumeration.** Put D=2q-1, C0=D! (D^2)^D, and choose an integer square M>C0+1. In every possible sum subspace above, the integer basis generators have entries bounded in magnitude by D^2 (since the rank-vector product entries are at most m^2, and rectangle entries are +/-1). Choose a maximal independent family of r<=D generator vectors from this list. Pick r coordinate indices on which their r-by-r coefficient matrix is invertible (existence by rank), and add one more coordinate (ambient dimension is 2q>r). The signed r-by-r cofactors of the resulting r-by-(r+1) matrix produce a nonzero integer vector orthogonal to the generators, extended by zeros outside these r+1 coordinates. Each coefficient has magnitude <= r! (D^2)^r <= C0 by the Leibniz determinant formula. (If r=0, a unit coordinate vector works.) Thus every such subspace is contained in the kernel of a nonzero integer vector h with |h_i|<=C0.

Choose W's row-major weights to be (1,M,M^2,...,M^{2q-1}). For any such nonzero h, let k be its final nonzero index. The last term's absolute value is >=M^k while the earlier terms' total absolute value is <=C0 (M^k-1)/(M-1)<M^k, because M-1>C0. Hence h·W≠0. This excludes ALL lower-dimensional factorization patterns. For q=3 take M=40000^2=1,600,000,000>5!25^5+1=1,171,875,001; this is an actual explicit 5×5 integer CP matrix with integer nonnegative factor, complex and real CPSD ranks exactly 6, proved without computation. The same formula applies to every q (with any larger integer square).

## 4. The tiny integer witness, fully exact finite reduction

For q=3 we can replace huge weights with the explicit W=(1,5,3;2,5,2). Define D_m as the set of canonical rational row-space bases of all L(a,b) with sum m, using the integer generators just listed. There are (m+1)*binom(m+2,2) profiles (a_1 chosen in 0..m, and all three nonnegative b entries summing to m); distinct resulting subspaces have counts 6,18,40,75,126 for m=1,...,5 respectively.

Starting H_0={zero space}, recursively form H_d as the set of sums L+K with L in D_m, K in H_{d-m}, 1<=m<=d. Every sum arising from a dimension-d' factorization is in H_{d'}, because the factorization gives precisely a list of rank profiles and block dimensions. For d'<=5, the sum lies in an element of H_5 by extending the list with 5-d' arbitrary dimension-one profiles. The extension is only a linear-space containment; no physical block with positive weight need be added.

Use reduced row echelon forms over the rationals (standard-library Python Fraction only) to compare subspaces exactly. The counts of distinct subspaces H_d for d=1,...,5 are 6,33,123,440,1352; dimension distributions:
```
d=1: dim1=6
d=2: dim1=15 dim2=18
d=3: dim1=26 dim2=63 dim3=34
d=4: dim1=39 dim2=192 dim3=164 dim4=45
d=5: dim1=54 dim2=423 dim3=590 dim4=258 dim5=27
```
The replay checks directly that the tiny W is outside all 1352 subspaces. As a redundant exact certificate, all 1352 subspaces are contained in one of 27 maximal dimension-five hyperplanes, whose primitive integer normals evaluate as follows on W:
```
(0,0,0,0,0,1) : 2
(0,0,0,0,1,0) : 5
(0,0,0,1,0,0) : 2
(0,0,1,-1,-1,0) : -4
(0,0,1,-1,0,0) : 1
(0,0,1,0,-1,0) : -2
(0,0,1,0,0,0) : 3
(0,0,2,-1,-1,1) : 1
(0,1,-1,0,1,-1) : 5
(0,1,0,-1,0,-1) : 1
(0,1,0,-1,0,0) : 3
(0,1,0,0,0,-1) : 3
(0,1,0,0,0,0) : 5
(0,1,1,-1,0,0) : 6
(0,2,0,-1,1,-1) : 11
(1,-1,-1,2,0,0) : -3
(1,-1,0,1,-1,0) : -7
(1,-1,1,0,-2,0) : -11
(1,0,-1,1,0,-1) : -2
(1,0,0,0,-1,-1) : -6
(1,0,0,0,-1,0) : -4
(1,0,0,0,0,-1) : -1
(1,0,0,0,0,0) : 1
(1,0,1,0,-1,0) : -1
(1,1,-1,0,0,-2) : -1
(1,1,0,0,0,-1) : 4
(2,0,0,1,-1,-1) : -3
```
The untouched replay verifies the rank counts, subspace exclusion, covering by these 27 hyperplanes, and the exact weighted Gram identity for the literal matrix. It has no numerical optimizer or tolerance. Therefore the small witness has both CPSD ranks exactly 6.

## 5. Further consequences and boundaries

This is already a counterexample to the stronger CP-specific question posed in Gribling's thesis (not merely a CPSD outside CP). Since CP_n=DNN_n and CP rank<=n for n<=4 are classical, order five is also the smallest possible order for a CPSD-rank-greater-than-order counterexample. Moreover the rank-<=5 CPSD subset in order five is closed: a convergent sequence of trace Gram matrices bounds each 5×5 PSD factor in Hilbert–Schmidt norm by its diagonal entry, and compactness in the fixed factor dimension yields a limit representation. Thus small positive rational perturbations G(W)+epsilon (I+J) of the tiny witness remain outside this closed subset, and are strictly positive entrywise, positive definite, and CP. The classical maximum CP-rank six at order five then also gives both CPSD ranks exactly six for them. This last strict-positive perturbation is existential; the sparse integer witness and the analytic large integer witness above are explicit.

No conclusion is drawn about closure of the entire order-five CPSD cone, nor the exact maximal CPSD rank of arbitrary order-five matrices (it could exceed six). The generic weighted K_{2,q} result is not a statement about every weight matrix; balanced families can have much smaller CPSD rank. These limits prevent overclaiming beyond the original existence and counterexample questions.

Exact replay: /agent_notes/dec31-cpsd-order5-rank6-replay.py, standard-library Python Fraction, untouched read-back EXIT0. Written proof and exact finite certificate; no kernel Lean claim. Independent audit requested.
