# Rational descent of every Gram-Lorentz matrix, with a rank-only finite rational CPSD bound

## Theorem and scope
Write GL for Gram matrices of finite families of vectors in a real Lorentz cone: after some common Euclidean isometry the vectors are (a_i,z_i) with a_i≥||z_i||. Let M∈Sym_n(Q) be a Gram-Lorentz matrix of ordinary rank r≥1. Then M has an exact finite real-symmetric rational PSD Gram factorization, with unnormalized trace and common width at most 16·2^(r−1). At r=1 width at most4 suffices. In particular every rational matrix of real symmetric CPSD rank≤2 has a rational symmetric PSD Gram of width≤64; for complex Hermitian CPSD rank≤2 the width≤128 suffices. No assertion of same minimal width, no general rational CPSD equality, and no solution of CPSD closure for orders5–8.

Prior: Prakash–Sikora–Varvitsiotis–Wei, *Completely positive semidefinite rank*, arXiv:1604.07199 v1 (Apr25 2016), §§4.1–4.2, Theorems12,14,18 and Lemma17, proves real/complex Gram-Lorentz embedding through Clifford matrices and real-valued rank-only finite upper bound, crediting Laurent–Piovesan [12]. The trace-preserving Clifford mechanism here is credited; the new issue is rational symmetric descent for ALL rational GL matrices, including boundary cases where no rational Lorentz axis exists. Protected RT_RATIONAL_PSD_RANK_TWO_SHARP_FIELD_GAP.md concerns asymmetric PSD factors, not rational width of symmetric Gram; RT_CPSD_SPARSE_SIGN_CLIFFORD_EXACT_RANK.md is a particular correlation construction; RT_CPSD_NO_FINITE_RATIONAL_GRAM.md and compact 59-order witness establish infinite rational width on other matrices. Targeted org/default and source dev/active PR searches and primary public searches for rational Gram-Lorentz/rational rank-two CPSD found no matching general rationality theorem. No separately posed public open-problem or absolute-priority claim.

## 1. Rational Gram coordinates and a minimum-norm Lorentz axis
Omit zero Gram vectors (add zero matrices at the end). Choose a maximal independent set J of r actual Gram vectors. The rational positive definite Gram G=M_JJ supplies the rational inner-product space V=Q^r with inner product <u,v>=u^T Gv. Every x_i=G^(-1) M_{Ji} is rational; M_ij=<x_i,x_j> by the actual rank-r Gram. These vectors span V_R. The GL property supplies a unit real axis in the original Euclidean space with inner products at least ||x_i||/√2; project it onto V_R to obtain feasible e of norm≤1.

In V_R minimize ||e|| subject to <e,x_i>≥||x_i||/√2 for every i. The finite closed intersection is nonempty and the squared norm coercive and strictly convex, so a unique minimizer e* exists, nonzero, of norm≤1. If its norm<1, rescale to unit norm to get all inequalities strict. By openness and rational density a nonzero rational direction v satisfies
 <v,x_i>≥||v|| ||x_i||/√2
for all i (strict in this case).

Assume now ||e*||=1. Call an index active when equality holds. Let U be the rational span of active x_i, extended to R. Then e*∈U: otherwise subtract a sufficiently small positive multiple of its orthogonal component to U, preserving all active constraints and the finitely many strict inactive ones, while strictly decreasing norm. In a rational basis of U, the equations <e*,x_i>=√(<x_i,x_i>/2) at all active points determine e* uniquely, because their vectors span U. These equations have rational coefficients and right sides in a multiquadratic field.

Group active i by squareclass of <x_i,x_i>/2 in Q_{>0}^×/(Q^×)^2. Choose one positive rational representative d_s per occurring squareclass, including 1 if it occurs, and write <x_i,x_i>/2=d_s a_i², a_i∈Q_{>0} in its class. Rational elimination expresses
 e*=Σ_s e_s,   e_s=√d_s v_s,  v_s∈U∩V.
More explicitly choose a rational basis of active x_i and solve its square rational Gram system; the remaining active equations hold automatically for this solution. The positive square roots of distinct squareclasses are Q-linearly independent: their images form distinct sign characters of the Galois group of the finite multiquadratic field (including the trivial character). Thus, for every active i in class s,
 <e_s,x_i>=||x_i||/√2,   <e_t,x_i>=0 for t≠s.
By Cauchy–Schwarz each nonempty class gives ||e_s||²≥1/2. Apply every automorphism of the multiquadratic field to the rational identity ||e*||²=1 and average. The mixed terms disappear since their sign characters are nontrivial; the individual norms are rational, because each e_s is √d_s times a rational vector. Hence Σ_s ||e_s||²=1. There are at most TWO nonempty classes.

For one class e* is a positive radical times a rational vector, so there is a rational direction v satisfying all Lorentz inequalities, including all inactive ones. For two classes each norm²=1/2, hence equality in Cauchy–Schwarz forces every normalized active vector in the same class to be EXACTLY √2 e_s. The two unit axes u_1=√2 e_1,u_2=√2 e_2 are orthogonal (distinct-class inner products above). Choose actual rational active vectors b_1,b_2 on these rays, let U_j=||b_j||>0 (U_j² rational), so u_j=b_j/U_j and e*=(u_1+u_2)/√2. Every x_i has unique rational decomposition
 x_i=c_i b_1+d_i b_2+z_i,   z_i⊥b_1,b_2,
where c_i,d_i∈Q and z_i belongs to their rational orthogonal complement. The Lorentz constraint says, writing s_i=c_i U_1,t_i=d_i U_2,
 s_i+t_i ≥ √(s_i²+t_i²+||z_i||²).
Equivalently s_i,t_i≥0 and 2 s_i t_i≥||z_i||². If z_i≠0, the inequality is STRICT because every active vector lies on one of the two anchor rays. Thus c_i,d_i>0 in that case. This is the only genuinely irrational-axis case requiring a different rational PSD construction. Indeed when the two classes are distinct, U_2/U_1 is irrational, so e* is not parallel to a rational vector: its coefficient ratio in the two rational independent anchors is irrational. Moreover e* is the unique feasible unit axis because it is the unique minimum-norm feasible point of norm1. Therefore this two-class branch really has no rational Lorentz direction and cannot be disposed of by rational approximation of a single axis.

## 2. Explicit rational Clifford panels
For a rational positive definite inner product space W of dimension d, rational Gram–Schmidt gives an orthogonal rational basis with squared norms q_1,...,q_d∈Q_{>0}. On a rational vector space of dimension m=2^d indexed by subsets I⊆[d], define L_j acting on basis vector I by toggling membership of j, with sign (-1)^(#{i∈I:i<j}), multiplied by q_j if j∈I and by1 otherwise. Direct toggling shows L_j²=q_j I_m and L_j L_k+L_k L_j=0 for j≠k (the sign flips in exactly one order). Each L_j has trace0, and L_j L_k for j≠k also trace0 by the nontrivial subset toggle. On the positive rational diagonal metric H_I=∏_{j∈I}q_j, each L_j is self-adjoint: paired subsets differ in metric by factor q_j. For d=0 use m=1,H=(1), no generators.

Embed this positive metric in Euclidean space by rational R with R^T R=H, with at most4m rows: for H_I=a/b>0 use Lagrange four-squares on ab to express H_I as sum of four rational squares and choose four disjoint coordinates per column. Let
 P=R H^(-1) R^T,   Gamma_j=R L_j H^(-1) R^T.
P is a rational orthogonal projection of rank m, and Gamma_j rational symmetric by H L_j=L_j^T H. The embedding preserves multiplication on support P and trace (cyclicity, R^T R=H). Thus, for z=Σ_j z_j e_j with rational basis coordinates, Gamma(z)=Σ_j z_j Gamma_j satisfies
 P Gamma(z)=Gamma(z) P=Gamma(z), Gamma(z)^2=||z||² P,
 Tr Gamma(z)=0, Tr Gamma(z)Gamma(w)=m<z,w>.
This is a finite rational symmetric panel using at most4·2^d rows. Its restriction to P's range has eigenvalues of absolute value ||z|| (or is zero). All statements hold for arbitrary real z,w by linear extension as well.

## 3. Rational Lorentz axis branch
Take the nonzero rational direction v from §1, q=||v||²>0 rational. Write x_i=a_i v+y_i where a_i=<x_i,v>/q rational and y_i⊥v rational; Lorentz condition equivalent to a_i≥0 and a_i²≥||y_i||²/q. Apply §2 to the rational residual space v^⊥ with metric <y,y'>/q, dimension d=r−1. Define A_i=a_i P+Gamma(y_i). It is rational symmetric PSD (on support eigenvalues a_i±||y_i||/√q, outside zero). Its actual trace Gram is
 Tr A_i A_j=m(a_i a_j+<y_i,y_j>/q)=(m/q) M_ij.
Choose four nonnegative rational scalars lambda_h with Σ_h lambda_h²=q/m by four-square theorem as above, and replace A_i by block diagonal lambda_h A_i. Exact Gram now M, no square root of q or dimension left in entries. Width≤16·2^(r−1). In dimension r=1 one directly gives four rank-one diagonal rational scalars: x_i=a_i v all a_i≥0 and q rational.

## 4. Two squareclass branch
Use rational orthogonal anchors b_1,b_2 and residual space W=(span(b_1,b_2))^⊥ of dimension d=r−2 with its ORIGINAL rational metric. Apply §2; m=2^d. Choose three positive rational 4-vectors (alpha_h),(beta_h),(gamma_h), h=1,...,4, with exact constraints
 Σ alpha_h²=U_1²/m,   Σ beta_h²=U_2²/m,   Σ gamma_h²=1/(2m).
Each rational 4-sphere contains a rational point by four-squares and its rational points are dense: stereographic parametrization from that rational point onto the complement of itself is by rational coefficients on its rational tangent affine plane (equivalently intersect the line through pole with the sphere), with rational parameters dense; the pole also approached. Thus we can choose such vectors arbitrarily close to the strictly positive uniform real vectors alpha_h=U_1/√(4m), beta_h=U_2/√(4m), gamma_h=1/√(8m). At these uniform values the block determinant requirement
 c_i d_i alpha_h beta_h ≥ gamma_h² ||z_i||²
is exactly 2c_i d_i U_1U_2≥||z_i||², after multiplying by8m. It is strict whenever z_i≠0 by §1. Since there are finitely many constraints, choose all rational vectors sufficiently close to uniform for every required inequality. If z_i=0 the requirement is automatic, including zero c_i or d_i. All three spheres have positive radii; density ensures positive coordinates. This is exact existence and also an effective search (enumerate rational sphere points near uniform, check rational inequalities), not numerical inference.

Define the actual rational symmetric factor F_i as direct sum over h=1,...,4 of the two-by-two block matrices
 [[c_i alpha_h P, gamma_h Gamma(z_i)],
  [gamma_h Gamma(z_i), d_i beta_h P]].
Each block is PSD: on support of P use orthogonal diagonalization of Gamma(z_i), whose square is ||z_i||² identity there. The two scalar diagonal terms are nonnegative and the above determinant inequality applies to every paired eigenvector; outside support zero. Thus all F_i PSD. Exact trace, using Tr P=m and Clifford trace identities, is
 Tr F_i F_j
 = m c_i c_j Σ alpha_h² + m d_i d_j Σ beta_h²
   + 2m <z_i,z_j> Σ gamma_h²
 = U_1² c_i c_j + U_2² d_i d_j+<z_i,z_j>=M_ij.
Width≤4·2·4m=32·2^(r−2)=16·2^(r−1). This branch does not try to irrationally normalize both anchor axes to identity; independent rational-sphere blocks are essential.

## 5. Low CPSD rank and constructive consequences
Real symmetric 2×2 or complex Hermitian 2×2 PSD matrices are literally Lorentz vectors in the Frobenius inner product: use I/√2 as unit axis, traceless orthogonal complement, where both eigenvalues of any traceless Hermitian 2×2 matrix are opposite and have magnitude ||traceless||_F/√2. Hence PSD iff axis component≥traceless norm. Real dimension3 and complex real dimension4 give ordinary Gram rank≤3 or4 respectively. Width bounds 64 and128 follow. Thus no rational Gram-Lorentz matrix can have infinite rational CPSD rank; any cone-level separation must be outside this entire class and must have real and complex CPSD rank≥3. This is separate from finite rational width inflation and asymmetric PSD rank. No minimal separating rank attained at3 is asserted.

The minimum-norm axis feasibility is itself decidable by finite algebraic arithmetic: choose active subsets spanning candidate axis, solve the rational Gram equations with square-root right sides and check feasibility and norm≤1. A true minimizer belongs to active span (by the perturbation argument even if norm<1). Enumerate all basis subsets of active constraints; any feasible candidate norm≤1 suffices for classification by its minimum norm among candidates. Strict branch rational-direction search and two-sphere rational searches terminate by established openness/density; positive rational four squares computable by exhaustive integer search. Thus this gives a constructive rank-only explicit rational width bound independent of bit length and number of labels, not just finite but non-effective existence. No claim of optimal width or complexity.

## 6. Exact replay boundary
Companion exact replay materializes rational positive-metric Clifford matrices, verifies projection and adjoint/trace/anticommutator identities with literal products, builds actual rational PSD panels in rational-axis and genuinely irrational two-class boundary branches, checks every Gram pairing with exact fractions and PSD via block determinant certificates. The universal Galois norm/active class argument and rational sphere density are analytical, not numerical.

Untouched local replay EXIT0: 36 literal rational Clifford generator pairs, 61 rational-axis exact Gram entries, 72 two-squareclass exact Gram entries, 24 strict determinant panels. Includes the six-label rational regular-hexagon Gram-Lorentz example and two independent residual dimensions with a nearly tight determinant (97/100). Exact rational stereographic lines and square-normalizations, not floating approximation.
