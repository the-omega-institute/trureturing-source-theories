# Unrestricted closure and global trace-positive cone: sextic spin obstruction

This is a further consequence of the exact real bivariate sextic spin theorem and its positivity/semialgebraicity companion, not a separate KPI. We work with ordinary noncommutative polynomials in two selfadjoint letters and one normalized trace, not polynomials involving products of formal trace symbols.

Let \(\mathcal R_6\subset\mathbb R^{127}\) denote normalized degree-six word vectors represented by finite probability mixtures of normalized traces of pairs of real symmetric matrices of arbitrary size and norm. Write \(\overline{\mathcal R_6}\) for its Euclidean closure. We prove \(\overline{\mathcal R_6}\) is not semialgebraic, as is the subset of \(\mathcal R_6\) whose \(15\times15\) moment matrix is positive definite. Consequently the global trace-nonnegative cone of ordinary real bivariate polynomials of degree at most six is not semialgebraic. This is an unrestricted-norm result, distinct from the contraction-closure statement.

The proof uses only the two cubic polynomials
\[
 R_X=[X,[X,Y]]-Y,\qquad R_Y=[Y,[Y,X]]-X
\]
and the first two normalized spin moments \(m_1=3\beta_{X^2}\), \(m_2=(15\beta_{X^4}+m_1)/3\). We do not assume sixth moments remain uniformly integrable in an unrestricted limit, nor claim equality of the entire represented and closed cubic loci.

## 1. Standard measurable-operator facts used

We use the standard finite tracial noncommutative \(L^p\) and measurable-operator framework. Explicit primary references are Fack–Kosaki, [Generalized \(s\)-numbers of \(\tau\)-measurable operators, Pacific J. Math. 123 (1986), pp.269–300](https://msp.org/pjm/1986/123-2/pjm-v123-n2-p03-s.pdf): §1.1 defines \(L^p\) of affiliated operators and recalls completeness for \(p\ge1\); §1.2 notes that in finite trace all closed densely defined affiliated operators are measurable; §§1.4–1.5 give the strong-sum/strong-product unital \(*\)-algebra and continuity of multiplication and adjoint in its complete measure topology; Lemma 3.1 and Theorem 3.5 give measure convergence and positive trace Fatou/monotone convergence; §4 gives noncommutative Hölder inequalities. These facts are rooted in Nelson, [Notes on non-commutative integration, J. Functional Analysis 15 (1974), 103–116](https://doi.org/10.1016/0022-1236(74)90014-7). Products and commutators below are taken in this measurable \(*\)-algebra (closures of strong sums/products), never formal unbounded composition on unspecified domains. We also use the elementary bounded tracial GNS construction and normal spectral calculus. For the finite matrix spin classification and its bounded-Hilbert-space extension, see the explicit ladder proofs in the main and combined companion.

## 2. Unrestricted approximating moments give measurable generators and exact cubic identities

Take \(\beta\in\overline{\mathcal R_6}\) satisfying
\[
 \beta(R_X^*R_X)=\beta(R_Y^*R_Y)=0 .
\]
Choose approximating represented vectors \(\beta^{(j)}\to\beta\). Realize each finite mixture as \(A_j,B_j\) in a finite-dimensional direct sum of complex matrix algebras with faithful weighted normalized tracial state \(\tau_j\); the matrices themselves have their original real symmetric entries. Discard zero-weight slots. This is just notation for the same convex mixtures, not a new complex representation assumption on the target.

Since the sixth moments converge, there is a finite constant \(C\ge1\) with
\[
 \tau_j(|A_j|^6),\ \tau_j(|B_j|^6)\le C
\]
for all \(j\). For each positive integer \(R\), define the actual bounded hard spectral cuts
\[
 A_{j,R}=A_j1_{[0,R]}(|A_j|),\qquad
 B_{j,R}=B_j1_{[0,R]}(|B_j|).
\]
Every joint word trace in the countably many bounded cut letters has a uniform bound (product of their cut norms). By a diagonal subsequence all these joint word traces converge simultaneously. Their limits define a positive normalized tracial functional on the complex free \(*\)-algebra of countably many selfadjoint cut letters; positivity holds by taking limits of normalized Frobenius norm squares.

In its GNS Hilbert space both left and right multiplication by the cut letter of radius \(R\) have norm at most \(R\), by the actual matrix inequality \(A_{j,R}^2,B_{j,R}^2\le R^2 I\) and traciality. They descend through the null space and extend boundedly. The left representation has cyclic unit vector \(\Omega\); the commuting right polynomial multiplication vectors are also dense. The generated von Neumann algebra \(\mathcal M\) has a faithful normal tracial vector state \(\tau=\langle\,\cdot\,\Omega,\Omega\rangle\): faithfulness follows since if a bounded operator in \(\mathcal M\) kills \(\Omega\), it kills all dense right polynomial vectors and is zero; traciality on the polynomial algebra extends to its von Neumann closure by separate normality and bounded strong density. Denote the bounded left cut operators by \(a_R,b_R\in\mathcal M\). For every fixed finite collection of cut radii, their joint polynomial traces are exactly the subsequential limits.

For \(R'\ge R\), the hard cuts of each original generator commute, and
\[
 \|A_{j,R'}-A_{j,R}\|_{4,\tau_j}^{\,4}
 \le R^{-2}\tau_j(|A_j|^6)\le C/R^2
\]
(and similarly for \(B\)). This passes exactly to \(\tau(|a_{R'}-a_R|^4)\), since the difference is bounded selfadjoint and the fourth power is a polynomial in the cut letters. Hence the sequences are Cauchy in noncommutative \(L^4(\mathcal M,\tau)\). They converge to measurable selfadjoint operators \(A,B\in L^4\); selfadjointness follows from isometry and continuity of adjoint. In particular the convergence is also in \(L^3\), \(L^2\) and in measure on this probability trace. Fatou for positive sixth powers even gives \(A,B\in L^6\), since \(\tau(a_R^6),\tau(b_R^6)\le C\) and multiplication is continuous in measure. We do not claim convergence in \(L^6\).

For any word \(w\) of length at most four, replacing the original generators by their cut versions changes its trace by a quantity tending uniformly to zero as \(R\to\infty\). Indeed expand the difference as the sum of at most four terms with one generator replaced by its truncation tail; each other generator or cut has uniform \(L^4\) norm at most \(C^{1/6}\); the tail has \(L^4\) norm at most \(C^{1/4}R^{-1/2}\). Noncommutative Hölder (and inserting an identity for shorter words) bounds each trace error by the product of these norms. For fixed \(R\) the cut word trace converges to \(\tau(w(a_R,b_R))\); \(L^4\) convergence gives its further limit \(\tau(w(A,B))\). Consequently
\[
 \tau(w(A,B))=\beta_w \qquad (|w|\le4).
\]
Only these lower moments are needed.

The cubic residuals satisfy \(\|R_X(A_j,B_j)\|_{2,\tau_j}^2=\beta^{(j)}(R_X^*R_X)\to0\) and similarly for \(R_Y\), so their \(L^1\) norms also tend to zero. Replacing originals by hard cuts changes either cubic residual in \(L^1\) by a quantity tending uniformly to zero, using the same expansion but Hölder with three factors in \(L^3\); the linear terms have smaller tail bounds. For a fixed \(R\), each cut cubic residual is a bounded selfadjoint polynomial in the two cut letters, with a uniform bound depending only on \(R\). Its \(L^1\) norm passes to the joint-trace limit by uniform polynomial approximation of absolute value on its bounded spectral interval. Therefore
\[
 \lim_{R\to\infty}\|R_X(a_R,b_R)\|_{1,\tau}
 =\lim_{R\to\infty}\|R_Y(a_R,b_R)\|_{1,\tau}=0.
\]
Since \(a_R,b_R\to A,B\) in \(L^3\), the degree-three polynomials themselves converge in \(L^1\) by Hölder. Thus \(R_X(A,B)=R_Y(A,B)=0\) in the measurable algebra. This transfers the exact relations from the given sixth-moment norm-zero information without assuming that all degree-six word moments survive the limit.

## 3. Positive Casimir cuts reduce the measurable spin relations to bounded spin blocks

Set in the measurable algebra
\[
 T=[A,B],\qquad L=B+T,\qquad L^*=B-T,\qquad
 K=A^2+\tfrac12(LL^*+L^*L).
\]
The algebraic identities \([A,L]=L\), \([A,L^*]=-L^*\), \([L,L^*]=2A\) follow from the exact cubic relations. The positive selfadjoint measurable operator \(K\) commutes algebraically with \(A,L,L^*\). For example
\[
 [A^2,L]=AL+LA,\quad [LL^*,L]=-2LA,\quad [L^*L,L]=-2AL,
\]
so their indicated combination cancels, and the remaining commutations follow directly or by adjoint. Positivity and the inequalities \(A^2\le K\), \(L^*L\le2K\) hold in the measurable order: all three summands of \(K\) are positive and the strong sums are their positive selfadjoint closures.

For \(R>0\), let \(e_R=1_{[0,R]}(K)\in\mathcal M\). We justify that this spectral projection genuinely reduces the unbounded generators. The bounded positive resolvent \(S=(1+K)^{-1}\in\mathcal M\) is an inverse in the measurable algebra of \(1+K\), hence commutes there with \(A,L,L^*\) by algebraic multiplication of the commutation relation for \(K\). Any continuous function of \(S\) also commutes there: uniform polynomial approximation on \([0,1]\) gives convergence in measure, and multiplication by a fixed measurable operator is continuous in measure. The projection \(e_R=1_{[1/(1+R),1]}(S)\) is the limit in measure of uniformly bounded continuous functions of \(S\) (choose continuous ramps increasing from below the indicated endpoint to value 1 at it; bounded convergence against \(\tau\)'s spectral probability of \(S\) gives convergence in \(L^2\)). Therefore it too commutes with \(A,L,L^*\) in the measurable algebra. This makes the cut operators and their adjoints block-diagonal; equivalently for \(A\) and \(K\) it commutes with the usual spectral resolvents.

In the corner \(e_R\mathcal M e_R\), \(K e_R\le R e_R\). Since the projection commutes with the measurable products, \((A e_R)^*(A e_R)=A^2e_R\le R e_R\) and \((Le_R)^*(Le_R)=L^*Le_R\le2R e_R\); an affiliated operator whose positive modulus square is bounded is bounded by its spectral calculus. Hence \(Ae_R,Le_R\), and \(Be_R=(Le_R+L^*e_R)/2\) are bounded operators in this corner. The exact ladder identities hold there by multiplying all terms by the reducing \(e_R\). With the normalized corner trace if \(\tau(e_R)>0\), the bounded spin theorem from the combined companion applies: the algebra generated by the cut pair is a finite direct sum of spin types, and the trace is a convex mixture of their normalized matrix traces. The same bounded proof works on a complex Hilbert space, because it builds the same real coefficient spin matrices, with the identity on any multiplicity space; a tracial state on each complex matrix block is its normalized trace. On type \(d\), the Casimir acts as the scalar \(s_d=(d^2-1)/4\) by the explicit ladder coefficients.

Since \(K\) is a measurable positive operator, \(e_R\uparrow I\) strongly. Its global spectral probability \(\mu(E)=\tau(1_E(K))\) is therefore supported on the discrete nodes \(s_d\), \(d\ge1\): on every bounded interval \([0,R]\) its restriction is the finite combination of spin masses specified by the cut trace. This conclusion does not assume the unbounded operators originally integrate to a group representation on an arbitrary common domain; the resolvent cuts provide the exact bounded decompositions directly.

On the cuts, the spin trace formulas for \(A^2,A^4\) yield
\[
 3\tau(e_R A^2)=\int_{[0,R]}s\,d\mu(s),\qquad
 15\tau(e_R A^4)=\int_{[0,R]}s(3s-1)\,d\mu(s).
\]
The projections increase to 1 and commute with \(A\), so these positive even-power traces converge monotonically to the full traces. The integrands are nonnegative on the support (zero node or \(s\ge3/4\)); in particular
\[
 m_1=3\beta_{X^2}=\int s\,d\mu(s),\qquad
 m_2=(15\beta_{X^4}+m_1)/3=\int s^2\,d\mu(s).
\]
Both integrals are finite by the retained lower moments from §2. This establishes precisely the spin-parameter moment property on the unrestricted **closed** cubic locus, even when degree-six moment mass has escaped to infinity.

## 4. Nonsemialgebraicity consequences on exact domains

The subset of \(\overline{\mathcal R_6}\) given by the two cubic square vanishings and the polynomial equality \(m_2=m_1^2\) projects, through the linear coordinate \(m_1=3\beta_{X^2}\), onto exactly
\[
 \{(d^2-1)/4:d\in\mathbb N,\ d\ge1\}.
\]
Indeed §3 gives a probability on these nodes and zero variance forces a single node. Conversely the literal finite real spin-\(d\) pair realizes each node, hence lies already in \(\mathcal R_6\). The projection is an infinite discrete set and not semialgebraic. If \(\overline{\mathcal R_6}\) were semialgebraic, its intersection with these polynomial equalities and its linear projection would be semialgebraic by Tarski–Seidenberg, contradiction.

The same conclusion holds for the represented positive-definite-only subset \(\mathcal R_6^{\rm PD}\): its closure equals \(\overline{\mathcal R_6}\), because every represented vector can be mixed with arbitrarily small positive weight of the explicit rational positive-definite Fock-space tracial donor of the main proof, and the resulting vector is represented and has positive definite moment matrix. If \(\mathcal R_6^{\rm PD}\) were semialgebraic its closure would be semialgebraic, which is impossible. Earlier companion results already prove nonsemialgebraicity of the actual represented set without using this closure argument.

Let \(\mathcal P_6\) be the closed cone of ordinary real two-letter degree-at-most-six coefficient vectors giving nonnegative normalized trace on every finite real symmetric pair. By definition \(\mathcal P_6=\operatorname{cone}(\mathcal R_6)^*\) under the word coefficient/moment pairing. Bipolarity gives
\[
 \mathcal P_6^*=\overline{\operatorname{cone}(\mathcal R_6)}.
\]
The normalized constant-word coordinate 1 section of this conic closure is exactly \(\overline{\mathcal R_6}\): any convergent sequence \(c_j\beta_j\) in the cone approaching a normalized vector has \(c_j\to1\), since every \(\beta_j\) has constant coordinate 1; hence also \(\beta_j\) converges to that vector. The converse is immediate. If \(\mathcal P_6\) were semialgebraic, its dual would be semialgebraic by a universal real quantifier over the given cone; intersecting with the normalized hyperplane would give the impossible semialgebraic description of \(\overline{\mathcal R_6}\). Thus \(\mathcal P_6\) is not semialgebraic, and cannot be a finite spectrahedral shadow.

Together with the preceding companion, this gives a sharp threshold for the global ordinary two-letter trace-nonnegative cone: through degree 4 the size-two universal test from Burgdorf–Klep 2010 Theorem 3.1 is semialgebraic by real quantifier elimination; through degree 5 the top homogeneous trace must vanish identically and reduces to the quartic test, also semialgebraic. At degree 6 there is not even an exact finite semialgebraic description of the positivity cone. This does not replace the distinct theorem that the first even-order semialgebraic obstruction for represented real bivariate moments is degree six; represented degree-five semialgebraicity itself is not asserted here.

The proof is analytic and uses the primary measurable-operator theory listed above; no new finite replay, Lean completion, or numerical certificate is claimed for this unrestricted closure upgrade. No claim is made that all degree-six moment entries of a general closure point agree with the reconstructed spin distribution, since the argument intentionally retains only lower moments and the two forced cubic norm identities. The broad unrestricted sextic representability problem remains open.
