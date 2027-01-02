# All-order spectral annihilation and Bell infima in tracial matrix ultraproducts

This extends the separately sealed all-order Bell relation-certification appendix and the density-cutoff lemma in MUB_OPERATIONAL_MATRICIAL_APPROXIMATION.md. It is not an additional count of the original public correlation question, and it makes no claim about physical generalized-visibility infima outside three settings.

Fix k,n>=2. Let mu_{m,n}(z)=(1-(1/n)d/dz)^m z^n and let the monic padded polynomial p_m(x) be exactly that of protected #2012 and #2235:

    p_m(x)=sum_{j=0}^{min(m,n)} (-1)^j binom(m,j)(n)_j n^(-j) (x+1)^(m-j),
    p_m(x)=(x+1)^(m-n) mu_{m,n}(x+1).

The polynomial formula, not a singular quotient, applies at every x. Put f_m(z)=z p_m(z-1). Its real roots in [0,m] are exactly zero and the distinct nonzero roots of mu_{m,n}, all nonnegative. Let L_{k,n} be the full-selected-string Bell functional from BELL_ALL_ORDER_ADDENDUM.md, with auxiliary spectral labels the distinct roots of mu_{k,n} together with zero. Then

**Theorem.** (i) Every complete projective algebraic k-UM tuple in an arbitrary unital C*-algebra satisfies the operator identities f_k(S_s)=0 for all selected strings, without assuming a finite characteristic polynomial or a trace. In a nonzero unital C*-algebra with a faithful normalized trace the converse holds.

(ii) The infimum of L_{k,n} over finite-dimensional quantum correlations is zero if and only if there is a unital algebraic k-UM in a tracial matrix ultraproduct; equivalently there are finite actual complete projective k-tuples whose algebraic lower and full cycle residuals tend to zero in normalized Hilbert--Schmidt norm.

This characterizes all-order Bell infimum zero by precisely matricially approximable tracial realizations, not arbitrary tracial C*-models. Exact finite attainment remains the distinct earlier theorem. In particular the rank-free tracial no-go for n=3 implies a positive finite-dimensional Bell quantum gap in that regime (not a numerical gap); the analogous four-measurement conclusion credited in #2239 remains conditional on correctness of the publicly reported Rupawalla certificate. No general 4-UM existence claim.

## 1. Actual arbitrary-C*-corner spectral annihilator

Work in the arbitrary unital C*-algebra A. For selected T of m settings, use the same actual corners as protected #2239 (MUB_ALL_ORDER_SELECTED_SUM_TRACIAL.md). Let E_T=diag(P_i), V_T=[P_i], G_T=V_T* V_T, B_T=G_T-E_T in E_T M_m(A) E_T, whose unit is E_T. The physical selected sum is S_T=V_T V_T*. Empty outcome corners are understood as zero. Let R_T(x)=(x E_T-B_T)^(-1) for sufficiently large real x. For each anchor i in T we have the actual algebraic simple-cycle relations on all subsets by heredity (sum unspecified outcomes in the defining identities). The protected #2012 exact Schur path proof works in these corners since it uses only block multiplication, inverses, scalar factors and finitely many distinct setting labels. More explicitly, the diagonal and off-diagonal Schur identities for i!=j are

    R_T(i,i)^(-1)=x P_i - sum_{a,b in T-i} B_ia R_{T-i}(a,b) B_bi,
    R_T(i,j)=R_T(i,i) sum_{a in T-i} B_ia R_{T-i}(a,j).

All inverses here are in their own unit corners. A zero corner term is zero and contributes no extra condition. These identities follow from block triangular elimination and hold for sufficiently large x.

By induction on |T|, the simple-cycle expansion of the first line has diagonal scalar factors at sizes m-1,...,m-l along a cycle with l other vertices. The factors telescope to p_{m-l-1}(x)/p_{m-1}(x). The sum of all directed cycles on any fixed choice of l other vertices is (l! / n^l) P_i by the actual hereditary algebraic relation. Summing subset choices gives

    R_T(i,i)^(-1)
      =[x-sum_{l=1}^{m-1}(m-1)_l n^(-l) p_{m-l-1}/p_{m-1}] P_i
      =(p_m/p_{m-1}) P_i,

using the exact recurrence in #2012 (also #2235 Eq.2). The base m=1 is R_i=x^(-1)P_i. Thus all diagonal blocks are (p_{m-1}/p_m) P_i.

For an off-diagonal block i,j, recursively expand the second Schur identity, removing the first vertex at each step until the destination j is reached. Each resulting simple path i→a_1→...→a_l=j with l>=1 contributes its product of l off-diagonal B blocks, multiplied by the diagonal factors at sizes m,m-1,...,m-l. They telescope to p_{m-l-1}/p_m. There is exactly one term for each such ordered path: every sequence of recursive choices reaches the destination at its unique terminal step, and no removed vertex can recur. Therefore

    Q_T(x)=p_m(x)R_T(x)

is a matrix-valued polynomial in x with degree at most m-1 (diagonal p_{m-1}P_i, off-diagonal sums of the above polynomials times path products). Since this identity holds for all sufficiently large real x, the polynomial identity

    (x E_T-B_T) Q_T(x)=p_m(x)E_T

holds coefficientwise in the matrix corner (finite vector Vandermonde inversion, valid even for infinite-dimensional A). Although the coefficients of Q_T need not commute with B_T, **left evaluation** at B_T gives p_m(B_T)=0: if Q_T=sum_j x^j Q_j, the left evaluation of xQ_T-B_T Q_T is exactly sum_j B_T^(j+1)Q_j-sum_j B_T^(j+1)Q_j=0. Thus no noncommutative polynomial substitution assumption is hidden here.

Since S_T V_T=V_T G_T and G_T-E_T=B_T, polynomial expansion gives the actual operator identity

    S_T p_m(S_T-I)=V_T p_m(B_T) V_T*=0,

where the constant coefficient of p_m is multiplied by S_T=V_T E_T V_T*. In particular f_k(S_s)=0. There is no finite-rank characteristic-polynomial assumption in this argument.

For the converse in a faithful tracial C*-algebra, f_k(S_s)=0 with S_s positive implies spectrum(S_s) lies in the finite root set. Since the maximal root is lambda_{k,n}, all S_s<=lambda I. The actual faithful tracial selected-sum equality rigidity from protected #2239 then gives algebraic k-UMs. This is a spectral **annihilation** criterion, weaker in hypotheses than prescribed characteristic multiplicities but equivalent to the algebraic conditions in the faithful trace setting.

## 2. Near-zero all-order Bell loss yields matricially approximable tracial k-UMs

For a sequence of finite strategies with L_{k,n}->0, use common local projective dilations and purification. The same Bell SOS gives every event synchrony error <=sqrt(L) and every full-selected relation error <=sqrt(2L). For each selected S_s and its opposite auxiliary spectral operator H_s^A, they commute and ||S_s||,||H_s^A||<=k. Their vector discrepancy is O_{k,n}(sqrt(L)), by synchronization of the auxiliary labels and the fixed finite sum of squared labels. The known polynomial f_k vanishes on the labels, so the commuting difference-of-powers identity gives

    ||f_k(S_s)psi|| <= sum_{j>=1}|a_j| j k^(j-1) * ||(S_s-H_s^A)psi|| ->0

if f_k(z)=sum_j a_j z^j. There is no need to derive all cycle words approximately in the original weighted state. As in the sealed cutoff proof, Bob reduced density D has Tr D=1, ||[D,P_e]||_1<=2sqrt(L), and every residual f_k(S_s) has Tr(D f_k(S_s)^* f_k(S_s))->0. Apply the finite density cutoff and orthogonal rounding lemma to the actual k distinguished complete projective families and these finitely many polynomial residuals. Its proof holds for any fixed finite number of PVMs and words. The resulting actual finite-dimensional PVM tuples have ||f_k(S_s)||_{2,d}->0 in normalized Hilbert--Schmidt norm.

Passing to a tracial matrix ultraproduct therefore gives actual PVMs satisfying f_k(S_s)=0. Its normalized trace is faithful and the unit nonzero (by definition of the vanishing-2-norm quotient). Section 1's converse (via protected #2239) forces every literal algebraic k-UM relation. This is an actual tracial matrix-ultraproduct model. Equivalently the same rounded finite sequences have their algebraic cycle residuals vanishing along the ultrafilter, and for finitely many cycle relations one can choose a subsequence with ordinary convergence.

## 3. Converse from the matricial model

In any tracial matrix ultraproduct algebraic k-UM, the projections can be lifted to actual finite complete projective families up to vanishing normalized Hilbert--Schmidt differences and subsequence extraction, by finite threshold and orthogonal rounding as in the separately sealed density-cutoff theorem. From Section 1 the actual operator polynomial f_k(S_s) vanishes in the quotient. Therefore the lifted complete PVMs satisfy ||f_k(S_s)||_{2,d}->0 for the finitely many full selected strings along a subsequence. The nearest-root spectral rounding argument from MATRICIAL_APPROXIMATION_EQUIVALENCE.md applies for the fixed polynomial f_k and spectra in [0,k], with no dimension assumption. Use each PVM tuple on Bob, transposes on Alice, maximally entangled state, and auxiliary grouped spectral projectors at the nearest allowed f_k roots. All events synchronize exactly and each tested relation norm tends to zero. Hence L_{k,n}->0.

Conversely a sequence of actual finite k-tuples with normalized HS algebraic cycle errors tending to zero directly gives a unital algebraic k-UM in the tracial matrix ultraproduct and vice versa via the lifting/rounding argument; fixed finite lower-order cycle identities can be included and also follow by outcome summation from the full relations.

This completes both asserted equivalences. The finite polynomial/path proof is analytic algebra and extends the preexisting exact simple-path/telescoping argument, with its already sealed #2235 companion replay. The density cutoff and finite matrix control replay is the independently sealed matricial-replay.py. No new complete native Lean claim or global 4-UM no-go is asserted. The result also does not prove that the tracial matrix ultraproduct can be replaced by an arbitrary tracial model (a finite approximation assumption is essential).

Independent mathematical audit PASS; no new open problem KPI.
