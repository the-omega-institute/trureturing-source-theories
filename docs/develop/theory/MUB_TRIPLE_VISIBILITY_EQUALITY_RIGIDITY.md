# Exact equality rigidity of the universal three-measurement visibility bound, all outcome numbers

## Statement and scope

Let A be any three n-outcome POVMs, n>=2, on a nonzero finite-dimensional Hilbert space, and eta^g(A) their generalized compatibility visibility (Designolle--Farkas arXiv:2609.20728v1 Eq.2). Let c be the largest real root of

    c^3 - (3/n)c - 2/n^2 = 0,

lambda=1+c and eta*=lambda/3. The universal lower bound eta^g(A)>=eta* was previously established for all n: the protected uniform degree-four certificate #2039 covers n>=5, our protected n=3 certificate covers n=3, Ganz's primary four-outcome theorem covers n=4, and the standard affine binary certificate covers n=2.

**Theorem (all-outcome equality characterization).** One has eta^g(A)=eta* if and only if there is a nonzero common reducing subspace on which A restricts to an actual algebraic three-fold unbiased projective tuple (3-UM). In the affirmative case an optimal dual is of the tracial-support form described below. Conversely every optimal dual at equality has this form on its nonzero support, which is a common reducing 3-UM subspace (for arbitrary original POVMs, not only PVMs). This makes the exact universal bound an operational characterization of higher-order unbiasedness, without assuming rank, ambient dimension, irreducibility or projectivity of the original measurements.

At n=3 the result is vacuous as an equality statement since the known strict dimension-independent gap excludes equality. At n=4 Ganz already proved the reducing-subspace characterization; all credit for that primary result. The substantive new range is **every n>=5**, not a finite collection of examples; the argument includes a direct binary check. In any finite dimension where 3-UMs of outcome number n cannot exist, no triple of n-outcome POVMs attains eta*. Conversely where at least one 3-UM exists, the minimal physical dimension of exact bound attainment is exactly the minimal physical dimension of a 3-UM.

An additional consequence (necessary direction only): if the dimension-unrestricted infimum over finite-dimensional POVMs at a given n equals eta*, then there is a nonzero unital tracial C*-representation satisfying the literal 3-UM relations. No equivalence with a finite-dimensional or matricially approximable realization is claimed for arbitrary tracial models. This is a sufficient mechanism for a uniform positive physical gap whenever rank-free tracial 3-UM nonexistence is established, not a new existence result at unresolved n.

## 1. Prior dependencies and exact donor interface

Primary: Sebastien Designolle and Mate Farkas, *k-fold unbiased measurements and maximal incompatibility*, [arXiv:2609.20728v1](https://arxiv.org/html/2609.20728v1), Eq.2 and 4/9, Theorem 3 and selected-sum bound Eq.16. David Ganz, *Sharp universal incompatibility of three four-outcome quantum measurements*, [Hexagon 2612.00398v1](https://hexagonmath.org/pdf/2612.00398v1), Theorems 1.2--1.3, Proposition 6.2, already proves the n=4 equality criterion. We credit its equality-summation method, as adapted to our earlier n=3 proof. The present rigorous new step extracts the necessary strict contact directions from the single uniform n>=5 certificate rather than assuming them for generic positive semidefinite Grams.

Protected prior:
- [source #2039](https://github.com/the-omega-institute/trureturing-source-theories/pull/2039), docs/develop/theory/MUB_DESIGNOLLE_FARKAS_UNIFORM_ALL_OUTCOME_TRIPLE_SOS.md, blob 0e880f2bd1 (as recorded in PR diff), supplies uniform n>=5 degree-four exact certificate.
- [experiment #4662](https://github.com/the-omega-institute/trureturing-experiments/pull/4662), experiments/designolle-farkas-uniform-triple-sos/, exact amplitudes.json blob 05887de8c7f4aacefb629efc978523ef4152067f SHA256 f2f0bf57025c9c9d73f11a8e4f77076e74084c3f00fa7e56a807e20674cff2e4, congruence.json blob 45f01d2456bcf5534bc7d03694debce7a8329b0d SHA256 aeb7d65428439362af807e33e60ea5a9b8c16ac6f49d638380ee5e59e564d3b5, gram.json.gz SHA256 fb5ce2e7dea6592d9942a882f65f2950355be5f355df5634e6eacd89ea367963. Protected exact coefficient/positivity checkers certify all 1121 original Laurent coefficient identities and 650 positive-definite Bernstein matrix coefficients with 650 positive denominator coefficients on the full parameter interval, not a mesh.
- Previous n=3 source docs/develop/theory/MUB_DESIGNOLLE_FARKAS_TRIPLES_SOS_HIERARCHY_GAP.md blob 995b72edeac55263676d3c09ec97838021fccedd, Sections 5--6. The earlier physical-gap proof already proves the general functional equality summation once the required contact directions hold; no novelty is claimed for its n=3 endpoint.

Bounded public priority search included the original arXiv v1, Ganz's primary, targeted exact phrases for equality/reducing subspace all-outcome triples, and protected PR search. No other general equality criterion was found. This is a bounded priority screen, not a claim of infallible worldwide knowledge. The companion Bell relation-certification theorem answers a different explicit operational question; do not count these as two solutions of the same public question.

## 2. Optimal dual and exact contacts at n>=5

For a projective tuple P the compatibility SDP dual is

    C >= sum_i Y_{s_i|i} for all selected strings s,
    Y_{a|i}>=0,
    sum_{a,i} Tr(Y_{a|i} P_{a|i})=1,
    objective min Tr C.

Its primal has a strictly feasible point G_s=I/n^3, eta=0 (or take small positive eta). Therefore an optimal dual exists and its value equals eta^g(P). C is positive because it dominates a sum of positive matrices. Regard C,Y as trace-linear functionals on all operator expressions. For selected s put Psi_s=C-sum_i Y_{s_i|i}, positive on the full algebra.

At eta^g(P)=eta*, apply the protected parent and residual certificate from #2039. The exact decomposition

    Tr C - eta* = sum_s Psi_s(G_s)
                        + sum_{a,i} Y_{a|i}(M_{a|i}-eta* P_{a|i}) =0

has each summand nonnegative. Within each parent/marginal SOS, each term is nonnegative, hence all terms vanish.

The donor uses positive definite matrices M(v) of dimensions 27,9,14,14,25 and actual Gram matrices T(v) M(v) T(v)^T, for rational parameter v>0 with n=32/[v^4(v^2+6)], c=v^2(v^2+6)/8, covering all integers n>=5 at v in (0,49/50). It was previously sufficient that these Grams are positive semidefinite. The additional fact needed here is that every actual Gram is **positive definite**. The exact congruence determinants, from the literal protected JSON, are respectively

    v^36, -v^116, v^156, -v^156, -v^234.

The companion checker verifies this by exact sparse matrix determinant support: every square block's bipartite support has a unique perfect matching, identified by forced degree-one row/column peeling, and the corresponding signed product is the stated nonzero monomial. Each nonzero numerator/denominator on the matching is a single exact rational monomial. This proves invertibility throughout the entire physical range, without numerical eigenvalue/rank inference or need for approximate root computation. By the protected strict positive definiteness of every M, the actual congruence Grams are all strictly positive definite.

For a positive functional phi, if a sum-of-squares form with a strictly positive definite scalar Gram on vector amplitudes p has zero phi value, then phi(p_j^*p_j)=0 for every literal component. This follows from the spectral lower bound of the Gram by a positive scalar times identity, and then phi positivity. Cauchy--Schwarz implies phi(p_j^* A)=0 for every operator A, and likewise phi(A p_j)=0. We use the following exact component indices, independently checked against the protected amplitudes file (zero-based indexing):

- The parent vector's first three entries PB[0:3] are, for each anchor X_i and U=X_j+X_k, R=X_jX_k+X_kX_j,

      f_i = X_i(h I+c U+R), h=c^2-1/n.

  The parent is a positive six-permutation average; the identity permutation is among its terms. Thus Psi_s(f_i^* A)=0 for every i,s,A, not just within the abstract selected-letter subalgebra.

- The 00 marginal block includes B[0]=n^2(P-I). Its literal sum over b,d is n^4(P-I). Hence Y=Y_{a|i} satisfies Y((P-I)^*(P-I))=0, implying Y(PA)=Y(A)=Y(AP).
- The 10 contrast block includes B[5]=n^2 P Q_b P - n I. Taking its difference over any two distinct b outcomes and summing over d yields n^3 P(Q_b-Q_b')P. All such differences occur in the finite positive permutation average. Therefore their squared Y values vanish, and each difference annihilates the Y-GNS vector. Summing over b' and using completeness yields the contact P Q_b P-P/n. Since P fixes that vector, we may equivalently use P Q_b P-I/n.
- The 01 contrast block includes B[6]=n^2 P R_d P - n I. Exactly the same argument gives the P R_d P-I/n contact. These statements hold for every outcome, with no rank or independence assumption on the amplitude family.

These are precisely the necessary contact directions of the previously studied n=3 equality summation; no further marginal directions or numerical rank computations are needed.

## 3. Equality summation, every n>=3 with these contacts

Define T_i=sum_a Y_{a|i} as a functional. Fix X_i=P_{a|i} and sum Psi_s(f_i^* A)=0 over the two independent remaining outcomes. By completeness,

    sum_{s_j,s_k} f_i^* = a0 X_i,
    a0=n^2 h+2nc+2,   a1=n h+(n+1)c+2.

The fixed i term is a0 Y_{a|i}(A) by its support contact. For Y_j, summing over s_k first yields n h X_i+c(n X_j+I)X_i+(X_j+X_j)X_i, and then Y_j(X_j B)=Y_j(B). This is exactly a1 T_j(X_i A); likewise k. Thus

    a0 C(X_i A)=a0 Y_{a|i}(A)+a1(T_j+T_k)(X_i A).

Summing a yields a0 C=a0 T_i+a1(T_j+T_k). Since a0-a1=(n-1)(nh+c)>0 (the largest positive root obeys c>sqrt(1/n)), all T_i coincide with some T. Expanding the cubic gives 2a1=c a0: indeed c a0=n^2 c^3-nc+2n c^2+2c=2+2nc+2nc^2+2c. Consequently

    C=(1+c)T=lambda T,
    Y_{a|i}(A)=T(X_i A)=T(A X_i).

The last equality follows by hermiticity. Normalization gives 3T(1)=1, hence T is nonzero. As T commutes cyclically with each projection it is tracial on their generated algebra.

In finite dimensions represent T by the density matrix D=sum_a Y_{a|i} (all i equal). The functional identity holds for every matrix A, so D X_i=X_i D. In particular the nonzero support K=supp D is common reducing for all P. On K the functional T is faithful (D>0), and trace-null elements vanish. The pair contacts imply

    T((X_i X_j X_i-X_i/n)^2)=0,

because Y_i(A)=T(X_i A). Hence pair MUM equations hold on K. Further Psi_s(A)=T((lambda I-S)A); the parent contact implies (lambda I-S) f_i^*=0 on K (choose A to be the adjoint, or use faithfulness on the support). Multiplying this relation on the left by X_i and expanding with the established pair equations gives, with U=X_j+X_k, R=X_jX_k+X_kX_j,

    0=X_i(c I-U)(h I+c U+R)X_i
     =X_i(ch I-c U-R)X_i
     =(ch-2c/n)X_i-X_i R X_i
     =(2/n^2)X_i-X_i R X_i.

Here U^2=U+R, UR=R+U/n, X_i U X_i=2X_i/n, and the final equality is the cubic. This proves the literal algebraic triple equations on K. In particular all outcome ranks on K are equal and nonzero by the pair equations and completeness. No rank assumption was made on the ambient PVM.

The same derivation applies to n=3 using the strict Grams and exact five-contact row span in the earlier source, while Ganz's n=4 result may be invoked directly (or his same contact proof used); the substantive new range follows from Section 2.

## 4. Binary endpoint without an additional donor

For n=2 let A_i=2P_{+|i}-I; write S=sum_i P_{s_i|i}, lambda=(3+sqrt3)/2, ell=(3-sqrt3)/2. The standard universal affine parent for k=3 is

    G_s=2^-4 (I+(sum_i sign_i A_i)/sqrt3)^2,

whose residual is (1-1/sqrt3)(I-P_{s_i|i})/2. At eta*=lambda/3 equality gives Y_i supported on each P_i as before and

    Psi_s(g_s B)=0,  g_s=S-ell I,

since the affine amplitude is a nonzero scalar multiple of g_s. Sum over the other two signs at fixed P=X_i:

    4 C(P B)+4(1-ell) C(B)
       =4(2-ell) Y_i(B)+2(T_j+T_k)(P B)+(3-2ell)(T_j+T_k)(B).

This is direct completeness: sum g_s on the C/fixed-Y term is 4P+4(1-ell)I, and after one other setting is summed the Y_j support reduces g_s to 2P+(3-2ell)I.

Evaluate at B=(I-P)Z and sum over the two possible P, obtaining

    4(1-ell) C=(3-2ell)(T_j+T_k).

Thus T_i=T for all i, C=lambda T, and the constant terms in the fixed-P identity cancel. The remaining coefficients give Y_i(B)=T(P B)=T(B P), just as above. Normalization and the support argument apply. On the resulting faithful reducing support,

    (lambda I-S)(S-ell I)=0,

by the g_s contact and Psi_s=T((lambda I-S) .). Since S=(3I+sum_i sign_i A_i)/2 this is (sum_i sign_i A_i)^2=3I for every sign tuple. Expanding and averaging against each sign_i sign_j extracts every anticommutator A_i A_j+A_j A_i=0. The binary characterization in the primary Theorem 3 then gives algebraic 3-UMs; directly, the pair compressions give 1/2 P and the three-generator anticommutation gives P_i(P_j P_k+P_k P_j)P_i=P_i/2, as required.

## 5. Arbitrary POVM equality, the genuine subspace descent, and converse

Let A be arbitrary finite POVMs, and suppose eta^g(A)=eta*. Take a simultaneous Naimark dilation P on a bigger space with common isometry V and A_{a|i}=V* P_{a|i} V. Its construction was recalled in the previous source; one may use a common sufficiently large target and separately extend each POVM's isometry to a unitary. A parent for P compresses to a parent for A, hence eta^g(P)<=eta^g(A); the universal lower forces equality for P.

To prove the rigidity statement for **any** original optimal dual, lift it by C'=VCV*, Y_{a|i}'=VY_{a|i}V*. The dual inequalities are preserved, its normalization equals the original one by A=V*PV, and its trace objective is unchanged. Thus it is an optimal equality dual on the PVM dilation. Sections 2--4 give its nonzero density support K in the dilated space, reducing every P and contained in V(H) because the lifted Y's vanish on V(H)^perp. Consequently K pulls back by V* to a nonzero reducing subspace of the original A: for x in that pulled-back subspace, A x=V* P Vx remains there, and A is self-adjoint. Its restriction equals the projective 3-UM restriction up to the isometry. This avoids the false inference that an arbitrary reducing subspace of an unrelated dilated optimal dual must intersect V(H).

Conversely suppose the original A has a nonzero reducing subspace H_0 with an actual 3-UM restriction. Any parent feasibility for A compresses to H_0, so eta^g(A)<=eta^g(A|H_0). The latter is <=eta* by the primary selected-sum upper bound for 3-UMs (or the explicit eigenvalue polynomial and normalized trace dual). Combined with the universal lower gives equality. More explicitly, if D>=0 is a trace density of trace 1/3 supported in a reducing 3-UM subspace and commuting with its projections, then Y_{a|i}=D A_{a|i}, C=lambda D are positive and feasible: selected sums on that support have largest eigenvalue lambda. Hence this gives all such optimal duals, while Sections 2--5 show every equality optimum is of this form.

## 6. Dimension-unrestricted limit: exact necessary tracial realization

Suppose a sequence of finite-dimensional POVMs has visibilities approaching eta*. Simultaneously dilate each tuple to PVMs; lower bound and compression squeeze their visibilities to the same eta*. Choose optimal duals and regard their trace formulas as positive functionals on the universal unital C*-free product of three copies of C^n. Their norms equal their values at 1 and are bounded uniformly: C(1)<=1, and each 0<=Y_i<=C as operators. The universal algebra is separable; bounded balls in the dual are weak-* sequentially compact. Pass to a common subsequence of the finitely many functionals. Their limits C and Y satisfy full positive functional inequalities, normalization, and C(1)=eta*. Applying the same exact certificate contact argument, with Cauchy--Schwarz for functionals on the full algebra, gives Sections 2--4 without requiring finite-rank matrices.

Here T is tracial on this C*-algebra, and 3T(1)=1. Its trace-null norm ideal is two-sided: from traciality and C*-positivity, T((AB)^*(AB))<=||A||^2T(B*B) and T((BA)^*(BA))<=||A||^2T(B*B). Quotient and take the tracial GNS representation, where null polynomial relations become operator identities. The same pair/triple or binary anticommutator derivation gives a **nonzero** unital tracial model of all algebraic 3-UM relations. This implication is enough to deduce dimension-independent physical strict gaps from genuine rank-free tracial no-go theorems, but does not assert any converse approximation of arbitrary tracial C*-models by finite-dimensional matrices. In particular the previous n=3 no-go already established such a gap; no new n=3 KPI.

## 7. Reproducibility

Run the independent exact replay with --donor pointing to the protected experiment directory designolle-farkas-uniform-triple-sos. It checks the exact original donor SHA256s, all five monomial congruence determinants by forced matching, the actual six required contact template expressions and their membership in the amplitude blocks, and exact finite algebra controls. Complete general proof above rests on these exact donor checks and analytic equality reasoning, not numerical sampling. The earlier protected coefficient and Bernstein positivity replays supply the universal lower certificate; they are not replaced by the new contact check. This is written-level plus independently checkable exact arithmetic, not a claim of complete native Lean formalization.
