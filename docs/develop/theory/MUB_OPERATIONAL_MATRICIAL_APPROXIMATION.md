# The exact operational equivalence of optimal-visibility and zero-loss Bell infima

This is a further consequence of the independently reviewed all-n visibility equality theorem and the direct Bell relation test; it is not another count of the public self-testing question.

For a fixed integer n>=2, let c be the largest root of c^3-3c/n-2/n^2=0, lambda=1+c, eta*=lambda/3. Let chi^g_3(n) be the true dimension-unrestricted finite-dimensional generalized-visibility infimum (not the restricted polynomial SOS hierarchy), and let L_n be our explicit three-setting Bell relation functional, with pair/triple spectral settings as sealed in MUB_BELL_3UM_RELATION_CERTIFICATION.md.

**Theorem.** The following are equivalent.
1. chi^g_3(n)=eta*.
2. The infimum of L_n over all finite-dimensional quantum correlations equals zero (an attained zero is not required).
3. There is a sequence of actual three n-outcome complete PVM tuples on finite-dimensional nonzero Hilbert spaces such that all algebraic 3-UM pair and triple residuals tend to zero in the **normalized** Hilbert--Schmidt norm d^(-1/2)||.||_2.
4. There is a unital algebraic 3-UM representation in a tracial matrix ultraproduct, with its faithful normalized trace; equivalently exact relations hold in the quotient of a norm-bounded matrix sequence by its vanishing normalized Hilbert--Schmidt ideal along an ultrafilter.

The result distinguishes exact finite-dimensional attainment from arbitrary-dimension approximation. It does not assert that every tracial C*-model is matricially approximable, that finite-dimensional exact 3-UMs exist at unresolved orders, or that an approximately unbiased tuple must be close to an exact tuple in the same dimension. All implication proofs below are qualitative convergence with explicit intermediate norm inequalities. For n=2 and n=4 the four conditions already hold by actual known constructions; for n=3 they fail, by our earlier exact strict physical gap and the implications below. The new operative scope is every n>=5, where exact existence can be unresolved.

## 1. A finite density-to-normalized-trace cutoff lemma

Let the index m tend to infinity. For each m take a positive matrix D of trace one (dimensions may vary), finitely many actual PVMs with projections P_e (fixed finite number of events), and a fixed finite list of polynomial relation residuals E_l in those projections, with coefficients independent of dimension. Suppose

    ||[D,P_e]||_1 -> 0,
    Tr(D E_l^* E_l) -> 0.

The trace norms here are unnormalized Schatten norms. We prove that there are nonzero cutoff subspaces K_m and actual complete PVMs on them whose same residuals tend to zero in normalized Hilbert--Schmidt norm.

First a self-contained square-root trace inequality: for positive matrices D,F, put X=sqrt(D)-sqrt(F), Y=sqrt(D)+sqrt(F), and S=sign(X). Then D-F=(XY+YX)/2. Since ||S||<=1, S commutes with X, and Y>=X and Y>=-X, cyclic trace in an eigenbasis of X gives

    ||D-F||_1 >= Tr(S(D-F)) = Tr(|X|Y) >= Tr(X^2)
               = ||sqrt(D)-sqrt(F)||_2^2.

This is the finite positive-matrix Powers--Stormer inequality (classically Powers--Stormer, *Free states of the canonical anticommutation relations*, Comm.Math.Phys.16 (1970), Lemma 4.1). Apply it to F=UDU with U=2P-I a self-adjoint unitary. Since D-UDU=[D,U]U and sqrt(D)-U sqrt(D)U=[sqrt(D),U]U, it yields

    ||[sqrt(D),P]||_2^2 <= (1/2)||[D,P]||_1.

For t>=0 let J_t be the spectral projection 1_(t,infty)(D). In an eigenbasis of D with eigenvalues d_i, exact integration of indicator differences gives

    integral ||[J_t,P]||_2^2 dt = sum_{i,j}|d_i-d_j| |P_ij|^2
      <= ||[sqrt(D),P]||_2
             * [sum_{i,j}(sqrt(d_i)+sqrt(d_j))^2 |P_ij|^2]^(1/2)
      <= 2 ||[sqrt(D),P]||_2.

The first inequality is finite Cauchy--Schwarz factoring |d_i-d_j|. For the last, (sqrt(d_i)+sqrt(d_j))^2<=2(d_i+d_j), and both row and column sums of squared entries of a projection equal its diagonal entries <=1; Tr D=1. Thus every such integral tends to zero. Also exact spectral integration gives

    integral ||E_l J_t||_2^2 dt = Tr(D E_l^* E_l) ->0,
    integral rank(J_t) dt = Tr D=1.

Sum the finitely many commutator and relation-error integrands to form a nonnegative total c_m(t) with integral tending to zero. There exists t_m with rank(J_t)>0 such that c_m(t_m)/rank(J_t) tends to zero: otherwise integrating the pointwise ratio against rank(J_t)dt contradicts the above integrals (one may choose a ratio <= integral c_m + 1/m). All functions are finite step functions; no measurable-choice issue arises.

Set J=J_{t_m}, K=ran J, d'=rank J>0. Then every commutator [J,P_e] and every E_l J has normalized norm ||.||_2/sqrt(d') tending to zero. Compress each P_e to A_e=J P_e J on K. Each compressed family is a positive complete POVM. The projectivity defect is A_e^2-A_e=-J P_e(I-J)P_e J, whose normalized norm is bounded by ||[J,P_e]||_2/sqrt(d'). Every polynomial relation residual in the compressed effects has normalized norm tending to zero: for each word insert the intermediate J factors one at a time in J P_1...P_k J. Each difference contains some off-diagonal block J P_e(I-J) or (I-J)P_e J, of norm <=||[J,P_e]||_2, surrounded by norm-one contractions. Sum the finitely many errors; the original compressed word residual J E_l J is bounded by ||E_l J||_2.

To round a fixed n-outcome compressed POVM to an actual PVM on K, first let Q_a=1_[1/2,1](A_a). For x in [0,1], |x-1_[1/2,1](x)|<=2|x-x^2|. Functional calculus thus gives ||Q_a-A_a||_{2,norm}->0. Moreover for a!=b, ||A_a A_b||_{2,norm}->0 by the same compression error and exact original orthogonality; hence ||Q_aQ_b||_{2,norm}->0. Construct a mutually orthogonal family Q'_a inductively. Start Q'_1=Q_1. If Q'_b are already chosen for b<a with ||Q'_b-Q_b||_{2,norm}->0, put R=I-sum_{b<a}Q'_b and Q'_a=1_[1/2,1](R Q_a R) on ran R, zero on its complement. Since (I-R)Q_a has normalized norm tending to zero (sum the approximate orthogonality products), RQ_aR-Q_a tends to zero in that norm. All these operators are contractions, so (RQ_aR)^2-RQ_aR tends to zero too; the scalar cutoff inequality proves Q'_a-Q_a tends to zero. Use this for a<n, and define Q'_n=I-sum_{a<n}Q'_a. Because sum A_a=I and every Q_a-A_a is small, Q'_n-Q_n also tends to zero. These are literal complete PVMs. Polynomial telescoping for finitely many bounded words preserves each vanishing normalized residual. This proves the cutoff lemma without keeping any rank or dimension fixed.

## 2. Near-zero Bell loss implies normalized tracial approximation (2 implies 3)

For a sequence of finite quantum strategies with L_n->0, simultaneously dilate local POVMs to projectors and purify as in the sealed Bell theorem. Let psi be the joint unit vector and D the Bob reduced density, trace one. From the unconditioned Bell SOS every synchronized event has norm error

    ||(P_e-M_e)psi|| <= sqrt(L_n),

where P_e and M_e are Bob and Alice mirrors respectively. Partial trace on Alice proves

    ||[D,P_e]||_1 <= 2 sqrt(L_n).

Indeed writing Pi=|psi><psi|, the difference between Tr_A((I tensor P_e)Pi) and Tr_A(Pi(I tensor P_e)) equals the same expression with the matching Alice operator removed by partial-trace cyclicity. Each remaining rank-one term has trace norm bounded by the corresponding vector synchronization error; partial trace is trace-norm contractive (dual to the operator-norm isometric embedding X->I tensor X). The two terms give the bound.

For the distinguished three measurements, the independently sealed robust relation proof BELL_ROBUST_RELATIONS_ADDENDUM.md gives

    ||(PQP-P/n)psi|| <=87 sqrt(L_n),
    ||(P(QR+RQ)P-2P/n^2)psi|| <=6800 sqrt(L_n)

on the actual dilated PVMs (the larger constants for compressed original POVMs are unnecessary here). For every such residual E, ||E psi||^2=Tr(D E*E), so the density cutoff lemma applies to these projectors and residuals. This establishes condition 3 on actual rounded finite projective tuples.

## 3. Near-optimal physical visibility implies normalized tracial approximation (1 implies 3)

The binary and four-outcome orders already have exact actual 3-UMs, and the three-outcome antecedent is false by the previous uniform strict gap. It suffices to prove this implication for fixed n>=5. By the earlier universal lower bound and common finite Naimark dilation/compression, near-minimizing POVM triples may be replaced by PVM triples with the same limiting visibility eta*. Choose optimal finite SDP dual matrices C,Y_{a|i} with normalization sum Tr(YP)=1 and Tr C=eta_m->eta*. Put epsilon_m=eta_m-eta*>=0 and T_i=sum_a Y_{a|i}; use notation C(A)=Tr(C A), Y(A)=Tr(Y A) for functionals on the **full** finite matrix algebra at stage m.

The exact uniform positive Gram certificate from protected #2039/#4662 and its independently proved strict actual congruence determinants in TRIPLE_VISIBILITY_RIGIDITY.md imply approximate contacts uniformly over every matrix A of norm at most one. In detail, the total dual gap epsilon is a sum of nonnegative parent and marginal SOS evaluations. Every strictly positive definite actual Gram is bounded below by a positive constant times identity, for this fixed n (the parameter does not vary with dimension). Every finite permutation weight in the certificate is also positive. As shown in that sealed source, the specific parent amplitudes f_i and marginal P-I amplitude are among these strict contact components. Therefore

    Y_{a|i}((P-I)^2)=O_n(epsilon),
    Psi_s(f_i^*f_i)=O_n(epsilon),

where Psi_s=C-sum_i Y_{s_i|i} is positive on the full matrix algebra. Since each Y<=C, each Psi<=C and Tr C<=1, the positive-functional Cauchy--Schwarz inequalities give

    |Y_{a|i}(P A)-Y_{a|i}(A)|=O_n(sqrt(epsilon)),
    |Y_{a|i}(A P)-Y_{a|i}(A)|=O_n(sqrt(epsilon)),
    |Psi_s(f_i^* A)|=O_n(sqrt(epsilon))

uniformly on ||A||<=1. The second follows either by Cauchy--Schwarz or by adjoint conjugation of the first. Constants depend on the fixed number of outcomes and donor Gram eigenvalue lower bounds, never on physical dimension. The same uniform bounds hold for A multiplied by finitely many projections and fixed coefficients, since its norm stays bounded by the corresponding fixed product/sum bound.

Now perform the same equality summation as in the exact theorem, retaining these errors. Write X=P_{a|i}, h=c^2-1/n, a0=n^2h+2nc+2, a1=nh+(n+1)c+2. Summing the Psi_s parent contact over the other two outcomes and using the approximate support contacts for the Y functionals gives, uniformly on ||A||<=1,

    a0 C(XA)-a0 Y_{a|i}(A)-a1(T_j+T_k)(XA)=O_n(sqrt(epsilon)).

All replacements are precisely the finite coefficient summation of the exact proof; e.g. the Y_j term after summing the last setting consists of (nh+c)Y_j(XA)+(nc+2)Y_j(X_j X A) and approximate support reduces these to a1Y_j(XA). The exact identity 2a1=c a0 and a0-a1>0 then allow the same linear elimination: sum over a, subtract the equations for different i, and put T=T_1. It follows uniformly on the unit operator-norm ball that

    T_i-T=o(1),  C-lambda T=o(1),
    Y_{a|i}(A)-T(XA)=o(1).

Here functionals in the first line are measured in their dual norm, equivalently trace norm of their matrix representatives. By hermiticity of T and Y, the third statement also holds with T(AX). Consequently ||[T,X]||_1->0 for every distinguished outcome. Tr T->1/3 since Tr C->lambda/3 and ||C-lambda T||_1->0. Discarding finitely many initial terms, D=T/Tr T is a positive trace-one density with ||[D,X]||_1->0.

It remains to show that the weighted actual pair/triple residuals tend to zero along a subsequence. Regard the C,Y functionals as positive functionals on the separable universal unital C*-free product of three copies of C^n, via each actual PVM representation. Their norms are bounded by one. Extract a common weak-* convergent subsequence. The limits retain positivity of every C-sum Y, exact normalization and objective eta*. The sealed exact visibility rigidity proof (its Section 6, which explicitly treats all-level full positive functionals) proves that the limit T is tracial and every pair/triple residual vanishes in its faithful tracial GNS representation. Thus for every fixed residual E, the limit of Tr(D E*E) on this subsequence is zero: D is the normalized T functional and its limiting tracial functional annihilates E*E. Apply the cutoff lemma to this subsequence and conclude condition 3. This argument does not infer trace-norm centrality from weak-* convergence alone; it was established first on the full finite matrices by uniform operator-norm contact bounds.

## 4. Normalized trace approximation gives both operational infima (3 implies 1 and 2)

Write d for each original dimension in condition 3 and ||.||_{2,d}=||.||_2/sqrt(d). As usual set t=1/n. With S=P+Q, the polynomial f_2(S)=S[(S-I)^2-tI] is exactly the sum of the two pair residuals, hence ||f_2(S)||_{2,d}->0.

For every selected triple write T: direct sum of selected ranges -> H, G=T*T=I+K_0, S=TT*. Let mu_3(1+x)=x^3-3tx-2t^2. As in the exact and robust proofs, mu_3(G) has diagonal blocks equal to the three actual triple residuals on their respective ranges and off-diagonal blocks equal to the sum of three pair-residual products with norm-one projectors, by the three length-three walk expansion. These vanish in HS norm normalized by the original d (even when some selected ranges vanish). Since there are only 9 blocks and finitely many outcomes, ||mu_3(G)||_{2,d}->0. The exact operator identity

    f_3(S):=S mu_3(S)=T mu_3(G) T*

follows from T G = S T. Since ||T||^2=||S||<=3, each ||f_3(S)||_{2,d}->0. This is an actual matrix estimate and does not require diagonalizing or inverting an ill-conditioned selected frame Gram.

A simple spectral compactness consequence: if self-adjoint S has spectrum in [0,m] and ||f(S)||_{2,d}->0 for a fixed real polynomial with finite root set Lambda in that interval, then normalized HS distance from S to its nearest-root spectral rounding H tends to zero. Indeed for every delta>0, the minimum |f(x)| over the compact subset of [0,m] at distance >=delta from Lambda is strictly positive if that subset is nonempty. Thus its spectral proportion tends to zero by Markov's bound on ||f(S)||_{2,d}^2. On the remainder squared distance is <=delta^2. Bound the discarded distance by m^2 and let delta->0. For f_2 and f_3 the root sets are exactly the corresponding auxiliary spectral labels of the Bell test.

For condition 2, use the actual PVM tuple on Bob and its transpose on Alice, with the normalized maximally entangled state. For each selected pair/triple choose auxiliary PVMs as the spectral projections of the corresponding S grouped by a nearest root of f_2 or f_3, with any deterministic tie-breaking. Their weighted sums are exactly H. All events synchronize, and each tested relation vector has squared norm ||S-H||_{2,d}^2->0. Hence the Bell score equals the sum of these finitely many squared relation norms and tends to zero.

For condition 1, the same compactness argument for each triple polynomial f_3 implies Tr((S_s-lambda I)_+)/d->0, since lambda is its largest root. Explicitly the portion above lambda+delta is controlled by the squared polynomial norm, and the remaining positive part is bounded by delta I. Define feasible compatibility dual matrices

    Y_{a|i}=P_{a|i}/(3d),
    C=[lambda I + sum_s (S_s-lambda I)_+]/(3d).

Normalization is exact: sum Tr(Y P)=sum_i Tr I/(3d)=1. Positivity is immediate. For each s one has lambda I+(S_s-lambda I)_+>=S_s, so C>=sum_i Y_{s_i|i}. The dual value is lambda/3+(1/(3d))sum_s Tr((S_s-lambda I)_+)->eta*. Weak duality gives the required upper limit for actual generalized visibility; the proven universal lower bound gives equality of the infimum.

## 5. Tracial matrix ultraproduct equivalence, and precise boundary

Condition 3 gives condition 4 by the tracial ultraproduct of the finite matrix algebras: bounded sequences of the actual projectors define projections and satisfy all the relations in the ideal of normalized Hilbert--Schmidt norm tending to zero along any free ultrafilter. The unit has trace one, hence the model is nonzero.

Conversely in a tracial matrix ultraproduct take bounded matrix representatives of each of the finitely many exact projectors. Replacing each by its Hermitian part changes nothing in the quotient; because it is idempotent modulo the vanishing-2-norm ideal, the representatives can be made actual projections by spectral rounding (first clip the uniformly bounded real spectrum to [0,1], then use the cutoff 1/2; the scalar distance is controlled by a constant times |x^2-x|). Orthogonality, completeness and polynomial relations then hold up to vanishing normalized 2-norm along the ultrafilter. For each successive tolerance 1/m choose an index at which all finitely many such defects are below it; this gives an ordinary sequence of approximate tuples. Apply the finite iterative orthogonal rounding argument of Section 1 directly to each approximate family (the projections are already approximately orthogonal and complete). The last outcome is the complement of the preceding rounded projections; all defects and polynomial relations remain vanishing. Thus condition 3. This step uses no Connes embedding assertion for general tracial algebras.

The equivalence is exact as an infimum theorem. A rank-free tracial nonexistence theorem implies no approximate tuple and therefore both a strict dimension-independent visibility gap and a strictly positive Bell quantum gap. Conversely a hypothetical tracial model not admitting matricial approximation need not determine either finite-dimensional operational infimum. No finite-dimensional exact existence, general approximation stability, or cardinality of inequivalent models has been established by this addendum.

## 6. Exact evidence and scope

The companion standard-library Fraction replay matricial-replay.py independently checks 440 rational cutoff layer-cake/Cauchy panels (including zero density eigenvalues and exact weighted residual integration) and 72 literal rational rectangular-frame polynomial identities. No numerical approximation or optimizer accepts a conclusion. These finite controls support the analytic identities but do not replace the universal proofs or give an existence certificate at any unresolved n. The Powers--Stormer finite inequality is proved directly above. The exact lower certificate, earlier contact matrices and robust Bell proof are the cited protected/written dependencies; no complete native formalization of this limit/cutoff theorem is asserted.

Two independent full mathematical audits PASS, separate root exact replay PASS.
