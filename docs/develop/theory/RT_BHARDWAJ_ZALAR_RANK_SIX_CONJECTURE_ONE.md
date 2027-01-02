# One noncommutative atom suffices for the bivariate quartic tracial involution problem

## Theorem, primary statement, and priority

Let β be a normalized real tracial moment sequence through degree four in two selfadjoint variables X,Y, and let M₂ be its actual 7×7 tracial moment matrix indexed by (1,X,Y,X²,XY,YX,Y²). Assume the column relation Y²=1. If β has a finite representing measure of real symmetric matrix atoms of arbitrary sizes, then it has one with at most ONE noncommuting size-two atom and at most SIX scalar atoms. If β is noncommutative, the size-two atom is necessary and can be taken explicitly as ( [[a,b],[b,c]],diag(1,−1) ), b>0. If β is commutative, scalar atoms alone suffice. In the rank-six case, β is necessarily noncommutative and the new measure is of type (m,1) with 1≤m≤6. This establishes all three intended equivalences of **Bhardwaj–Zalar Conjecture 1**, not just the absence of atoms of size three or larger. No restriction on the original atom multiplicities, support sizes, ranks, or eigenvalue signs of X.

Primary: Abhishek Bhardwaj and Aljaž Zalar, *The Tracial Moment Problem on Quadratic Varieties*, J. Math. Anal. Appl. 498 (2021), article DOI 10.1016/j.jmaa.2021.124936, arXiv:2001.11614v1 https://arxiv.org/pdf/2001.11614, §1.1.2 uses finite probability densities and **normalized trace** on each matrix atom; §4 Theorem4.1 reduces atoms of size three to at most two and, for a single size-three atom, to one size-two. Immediately below it (Conjecture 1, preprint page 12) asks equivalence of arbitrary representing measure, measure of type (m₁,m₂), and measure of type (m,1) for column Y²=1. Their Remark4.6 explicitly identifies the arbitrary-size problem and need for a new construction when both sign multiplicities are at least two. Their earlier 2018 paper solved rank≤5 and other quadratic canonical relations. We credit those exact reductions and do not recount them. The present direct proof treats ALL original sizes together, in particular both-sign multiplicity ≥2, and supplies the explicit at-most-six scalar bound. If a convention insists m>0 in a lower-rank degenerate pure one-atom case, the natural statement is 'at most one size-two and at most six scalar atoms'; the actual rank-six conjecture has m≥1 without convention ambiguity, as proved below. An all-commuting measure can be given a commuting size-two atom by duplicating one scalar atom if desired, and the rank-six case cannot be commuting. No claim about the unrestricted nonsingular rank-seven quartic moment problem or higher degrees.

Library-first: protected org PR search `"tracial moment" Bhardwaj` and code query `Bhardwaj Zalar tracial quadratic varieties Conjecture` returned no matching contribution. Earlier RT source library has actual CPSD factor/rational trace and PSD Gram results, not this moment problem. Current protected source/experiments/trureturing/books org search confirms no matching proof. Targeted primary searches for Bhardwaj–Zalar Conjecture1, Y²=1 quartic tracial size-two, one noncommuting atom and follow-ups found the 2021 primary and author’s presentation/publications, not a claimed solution; the author’s current noncommutative moment publication list through 2026 lists the original 2018/2021 papers and different matricial univariate quadrature work. This is bounded priority evidence, not an exhaustive historical-first guarantee. The proof below uses only block trace expansion, Cauchy–Schwarz, elementary covariance and a finite selfadjoint extension; no numerical optimization, no interpolation theorem, and no tracial moment theorem invoked as a black box.

## 1. Literal finite measure and all independent cyclic moments

Write an original measure as Σ_s λ_s tr_s(w(X_s,Y_s)), λ_s>0, Σλ_s=1, with X_s,Y_s real symmetric d_s×d_s and tr_s=ordinary trace/d_s. The column relation Y²=1 forces β((Y²−1)²)=0; positivity of each ordinary squared Frobenius trace and λ_s>0 imply Y_s²=I_{d_s} in every atom. Simultaneously apply orthogonal congruence to diagonalize Y_s, then diagonalize the two diagonal blocks of X_s independently. Thus each atom has form

  Y_s=diag(I_p,−I_q), X_s=[[diag(a_{s,i}), B_s],[B_s^T,diag(c_{s,j})]], p+q=d_s.

Either sign block can be empty; allow rectangular B_s and zero entries. Put m_s=λ_s/d_s. Define the pure scalar marginal measures μ_+=Σ_s m_s Σ_{i=1}^p δ_{a_{s,i}}, μ_−=Σ_s m_s Σ_{j=1}^q δ_{c_{s,j}}, and their moments h_{±,k}=∫t^k dμ±, k=0,…,4. Their masses sum1. Introduce the nonnegative edge weights e_{s,ij}=m_s (B_s)_{ij}² and

  g=Σ_{s,i,j} e_{s,ij},       Q=Σ_s m_s tr[(B_s B_s^T)²].          (1)

If g=0 every B_s=0 so the original atom decomposes into scalar eigenvalues and the theorem holds. By the elementary univariate construction in §5 each of the two scalar marginals can also be compressed to ≤3 atoms (zero margins discarded). Suppose henceforth g>0. Then Q>0. Let E denote the expectation on edges with probabilities e_{s,ij}/g. Write

  a=E[a_{s,i}], c=E[c_{s,j}], u=E[(a_{s,i}−a)²], v=E[(c_{s,j}−c)²], k=E[(a_{s,i}−a)(c_{s,j}−c)].

All are finite real numbers, u,v≥0 and k≥−√(uv) by weighted Cauchy–Schwarz. Define h_{±,r} as above independent of E. Direct block multiplication gives the nine nonconstant reduced cyclic moment classes (and identities reduced by Y²=1):

  β_Y=h_{+,0}−h_{−,0};
  β_X=h_{+,1}+h_{−,1};  β_XY=h_{+,1}−h_{−,1};
  β_X²=h_{+,2}+h_{−,2}+2g;  β_X²Y=h_{+,2}−h_{−,2};
  β_XYXY=h_{+,2}+h_{−,2}−2g;
  β_X³=h_{+,3}+h_{−,3}+3g(a+c);
  β_X³Y=h_{+,3}−h_{−,3}+g(a−c);
  β_X⁴=h_{+,4}+h_{−,4}+4g(a²+ac+c²+u+v+k)+2Q.              (2)

Here β_1=1; β_Y²=1, β_Y³=β_Y, β_Y⁴=1, β_XY²=β_X, β_X²Y²=β_X², β_XY³=β_XY. These exhaust every word ≤4 up to cyclic trace, including the distinct alternating word XYXY. In particular g=(β_X²Y²−β_XYXY)/4 is observable. For the quartic expansion, X_s² has diagonal A_s²+B_s B_s^T and C_s²+B_s^T B_s, offdiagonal A_s B_s+B_s C_s. Its trace square is tr A_s⁴+tr C_s⁴+4 tr A_s² B_s B_s^T+4 tr C_s² B_s^T B_s+4 tr A_s B_s C_s B_s^T+2 tr(B_s B_s^T)². The cubic trace with Y uses the sign difference of its diagonal blocks: tr A³−tr C³+tr A BB^T−tr C B^TB. These prove the exact coefficients in (2). In the real commuting case g=0, XY=YX becomes an additional independent column relation; hence rank6 is impossible. The list (2) contains nine nonconstant distinct reduced classes, no claim of their algebraic independence is needed.

## 2. A row/column Cauchy estimate on the pure Hankel matrices

For t∈R let V(t)=(1,t,t²)^T. The actual pure marginal Hankels H_±=Σ_s m_sΣ_i V(a_{s,i})V(a_{s,i})^T or Σ_s m_sΣ_j V(c_{s,j})V(c_{s,j})^T are PSD. Define w₀=g²/Q>0. For each plus row set r_{s,i}=Σ_j(B_s)_{ij}² and e_{s,i}=m_s r_{s,i}. Then

  Σ_{s,i} e_{s,i}²/m_s = Σ_s m_sΣ_i r_{s,i}² ≤ Σ_s m_s tr[(B_s B_s^T)²]=Q.      (3)

Indeed for real symmetric B_s B_s^T its squared Frobenius norm equals the sum of squares of all entries and dominates the diagonal square sum. On minus columns the identical bound uses tr[(B_s^T B_s)²]=tr[(B_s B_s^T)²], including rectangular B_s. Apply ordinary weighted Cauchy–Schwarz to arbitrary test ξ∈R³:

  [Σ_{s,i} e_{s,i}〈ξ,V(a_{s,i})〉]² ≤ [Σ e_{s,i}²/m_s] [ξ^T H_+ ξ] ≤ Q ξ^T H_+ ξ.

The bracket on the left is g〈ξ,V(a)+u e₃〉, where e₃=(0,0,1)^T. Thus both exact PSD inequalities hold:

  H_+ ≥ w₀ (V(a)+u e₃)(V(a)+u e₃)^T,
  H_- ≥ w₀ (V(c)+v e₃)(V(c)+v e₃)^T.                    (4)

We also have w₀≤the total mass of plus rows with e_{s,i}>0, and similarly for minus columns, by Cauchy on just those entries. In particular w₀≤min(h_{+,0},h_{−,0})≤1/2. These estimates apply to a finite mixture of arbitrary atom sizes directly, not only to 2×2 atoms; no matrix scaling/optimization step needed.

## 3. Construct a single noncommutative atom, with scalar residuals

For any 0<w≤w₀ choose the new atom (X*,Y*)=( [[a,b],[b,c]],diag(1,−1) ) with b=√(g/w)>0, probability density 2w. Its pure contributions are mass w at a on plus and w at c on minus. Its noncommuting data in (1),(2) are precisely g and Q*=g²/w, with the same edge means a,c and zero variances/covariance. Thus matching all lower moments requires residual pure Hankels with leading four moments h_{+,r}−w a^r and h_{−,r}−w c^r for r=0,1,2,3. The total residual fourth moment must be the sum of h_{+,4}−w a⁴ and h_{−,4}−w c⁴ **plus** the surplus

  R(w)=4g(u+v+k)−2(g²/w−Q).                             (5)

This follows directly from the X⁴ line of (2), and no other degree-four cyclic class is missing.

If u=v=0, then all edges of positive weight have a_{s,i}=a and c_{s,j}=c; k=0. Choose w=w₀, so Q*=Q and surplus zero. Inequality (3) on the positive row/column supports proves μ_+ contains at least weight w₀ at a and μ_− at least weight w₀ at c. Removing these point masses gives genuine nonnegative residual measures, not merely PSD truncated sequences. They match (2) exactly. These residuals can be compressed by §5 to at most three scalar atoms each.

Suppose u²+v²>0. Put

  z=√[(u²+v²)/(2g²)]>0, w=1/(1/w₀+z)<w₀,
  s_+=u²/z, s_−=v²/z.                                   (6)

To make the intended residual Hankels PSD, allow fourth-moment adjustments s_± (i.e. only the bottom-right entry of each Hankel). In general, from H≥w₀(V+u e₃)(V+u e₃)^T consider

  H−w VV^T+(u²/z)e₃e₃^T.

The lower bound by (4) expands in coordinates (V,e₃) as a 2×2 coefficient matrix with entries [[w₀−w,w₀u],[w₀u,w₀u²+u²/z]]. Its first diagonal is strictly positive, second nonnegative, and determinant ZERO since 1/z=w₀ w/(w₀−w). Hence it is PSD (also when u=0), so the desired actual residual matrices are PSD for both signs. This is an exact rank-one completion inequality.

The budget for these adjustments is available. Since g²/w−Q=g²z, it suffices that

  2g²z+(u²+v²)/z =2√2 g√(u²+v²) ≤ 4g(u+v+k).            (7)

Use k≥−√(uv), and the exact identity

  (u+v−√(uv))²−(u²+v²)/2 = (u+v−2√(uv))²/2 ≥0.

Both sides before squaring are nonnegative. This proves (7), including equality when u=v and k=−u. Define L=4g(u+v+k)−2g²z−s_+−s_−≥0. Add L to the bottom-right entry of either residual Hankel whose variance is positive (such a sign exists). This preserves PSD and ensures TOTAL fourth adjustment = R(w) in (5). Do not allocate leftover to a deterministic marginal. The new pair with density 2w and the intended residual scalar moments now match all original β exactly by (2), provided the residuals really are scalar measures. The following step addresses the otherwise fatal singular Hamburger boundary.

## 4. Residual leading 2×2 rank and deterministic margins

If an original marginal μ_± has at least two distinct support values, its leading 2×2 moment matrix T is PD, since its quadratic form is a sum of positive weights times squares of a nonzero linear polynomial. Let t=(1,a)^T (or (1,c)^T). From (4) T≥w₀ tt^T. Because w<w₀, T−w tt^T is still PD: for any nonzero ξ orthogonal to t it equals the original positive quadratic; otherwise the rank-one surplus (w₀−w)(ξ·t)² is positive. Neither fourth-moment adjustment changes this block. This proves leading PD on every nondeterministic margin, even when the final 3×3 Hankel is singular.

If an original marginal has one support value, its variance in E is zero and its mean a or c is that support value (g>0 implies both marginal masses positive). Its s adjustment is zero and L was assigned to a positive-variance sign, never here. The residual is literally the original mass at that value minus w>0, because w<w₀≤the mass. Thus no spurious positive fourth moment is placed on a deterministic or empty margin. This covers the entire singular boundary; in the u=v=0 branch §3 already constructed genuine measures including possible zero residual masses.

## 5. Elementary finite scalar representing measure for each residual

For completeness, any real 3×3 Hankel H=(h_{i+j})_{0≤i,j≤2} which is PSD and whose leading 2×2 block is PD has a positive scalar representing measure through degree4 with at most rank H≤3 atoms. Construct the finite real Hilbert space of formal vectors v₀,v₁,v₂ with Gram H (quotient any nullspace). v₀,v₁ are independent. Define a partial linear map T v₀=v₁, T v₁=v₂ on their span. It is symmetric there since 〈v₁,v₁〉=h₂=〈v₀,v₂〉; the diagonal pairings are real, and this is the only off-diagonal condition. Extend to a self-adjoint operator on the whole at-most-three-dimensional space: choose its block on the orthogonal complement arbitrarily symmetric, and set the cross block by the adjoint of the known cross block. This works also when rank H=2 and no complement. The spectral theorem gives real eigenvalues t and nonnegative weights ||Proj_t v₀||², dropping zero weights. They have total mass h₀, first two moments from T v₀=v₁ and T²v₀=v₂, and third and fourth from self-adjointness 〈v₁,v₂〉=h₃ and 〈v₂,v₂〉=h₄. Thus the desired genuine finite scalar measure exists, with no nonsingular-Hankel assumption. Literal deterministic and zero-mass cases were handled separately. This elementary argument is also applicable to the original commutative case.

Each residual now supplies scalar atoms (t,+1) or (t,−1) with positive weights. Their masses plus 2w sum1 by the zeroth moments. Every cyclic word ≤4 matches by (2), including Y²=1 on all new atoms. All atoms are real symmetric. There are at most three scalars of each sign, total≤6, plus ONE noncommuting size-two atom. In rank6, g>0 and the residual scalar measure cannot be completely absent: a single actual atom of size2 produces an M₂ with rank≤4 because all word matrices lie in the four-dimensional real matrix space, contrary to rank6. Thus m≥1 in the actual rank-six statement regardless of whether N includes zero. The implications from (3) to (2) and (2) to (1) in the original Conjecture are immediate. This resolves the intended problem for all admissible M₂, without supposing positivity of a moment matrix alone guarantees representability.

## 6. Useful exact semialgebraic criterion (same theorem, not a separate KPI)

For a tracial β with actual Y²=1 column relation, the identities β_w reduce cyclically as above. In rank6 a necessary condition for representability is g=(β_X²−β_XYXY)/4>0. For g>0, by the theorem existence is equivalent to existence of real a,c and w>0 and a fourth-moment split t with these two scalar residual sequences:

  r_{±,0}=(1±β_Y)/2−w;
  r_{+,1}=(β_X+β_XY)/2−wa,    r_{−,1}=(β_X−β_XY)/2−wc;
  r_{+,2}=(β_X²+β_X²Y)/2−g−wa²,    r_{−,2}=(β_X²−β_X²Y)/2−g−wc²;
  r_{+,3}=(β_X³+β_X³Y)/2−g(2a+c)−wa³,
  r_{−,3}=(β_X³−β_X³Y)/2−g(a+2c)−wc³;
  r_{+,4}=t,
  r_{−,4}=β_X⁴−w(a⁴+c⁴)−4g(a²+ac+c²)−2g²/w−t.

For each sign require the exact scalar Hankel condition: PSD with leading 2×2 PD, OR a deterministic measure m₀≥0 supported at one real x with every r_j=m₀x^j through j=4 (including all moments zero when m₀=0). This is necessary by scalar measure geometry and sufficient by §5. Require 2w≤1 (also follows from zeroth masses). Multiplying inequalities by positive w and removing deterministic x by existential quantification gives a finite exact semialgebraic test; for rational input real closed field QE decides it. In lower-rank g=0 case replace the pair by none and use the same test with pure marginals and an unknown fourth split, provided the cyclic relations hold. This is not advertised as an LMI in the original moments, and does not assert rational atoms or solve the nonsingular rank-seven case.

## 7. Verification scope

The accompanying exact replay checks literally every word of degree≤4 on independently generated finite original atoms, including rectangular sign blocks, zero entries, commuting branch, one-point margins, zero variance, strict nonzero variance and the equality anticorrelated case. It computes g,Q and Hankels exactly, uses a positive real quadratic field for z when necessary, verifies every PSD/rank condition and actual self-adjoint scalar moment extension, and evaluates the new size-two atom by a trace-preserving similarity (avoiding numerical radicals). The universal proof is the explicit argument above, not inference from finite tests. No Lean claim and no remote writes.
Untouched local replay EXIT0: 131 arbitrary-size finite-measure panels, 1005 total original atom dimensions, all 4061 literal words through degree four; 95 actual rank-six moment matrices, 79 multi-atom panels, 123 rectangular atoms, 30 commuting branches, 5 zero-variance noncommuting, 96 positive-variance (2 exact covariance-budget equalities, 94 strict), 37 deterministic residuals, 19 flat singular and 182 PD selfadjoint scalar extensions, 24 zero residual margins. No tolerance or float arithmetic.
