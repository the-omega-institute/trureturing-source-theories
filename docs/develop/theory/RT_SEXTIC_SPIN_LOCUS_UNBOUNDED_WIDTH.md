# Sextic real bivariate tracial moments: exact two-cubic-relation locus and unbounded atom dimension

## 1. Statements and boundary

Let \(\beta=(\beta_w)_{|w|\le6}\) be a normalized real bivariate tracial sequence, with words in selfadjoint letters \(X,Y\), and \(M_3(\beta)=(\beta_{u^*v})_{|u|,|v|\le3}\) its literal \(15\times15\) tracial moment matrix. A representing measure is a finite convex combination of normalized traces of word evaluations on pairs of real symmetric matrices; an atom's size is its matrix dimension. This is exactly the convention of Bhardwaj–Zalar, not ordinary scalar Hankel rank.

The following are established.

* For every integer \(d\ge2\), there is a rational represented sextic sequence \(\beta^{[d]}\) whose minimum possible maximal atom size is **exactly \(d\)**. For every \(d\ge4\), its ordinary moment matrix rank is exactly **13**, independent of \(d\). Thus no bound on atom dimension can depend solely on the order, the number of variables, or even the ordinary rank here.
* There is no such bound even for rational **positive definite** \(15\times15\) sextic moment matrices. For each \(d\) one can construct a rational represented positive definite sequence lying outside the closure of the set representable by atoms of size at most \(d-1\). This remains true using witness pairs of real symmetric contractions.
* The complete representability problem on the two fixed cubic column relations
\[
 R_X=[X,[X,Y]]-Y=0,\qquad R_Y=[Y,[Y,X]]-X=0
\]
is reduced to three explicit scalar moment conditions on a discrete unbounded node set. All 127 word entries have explicit formulas and feasible data admit a constructive representation with at most four spin types (one atom per nonzero type weight). This is a full criterion on this actual cubic locus, not a claim to solve unrestricted \(M_3\).

The primary antecedent is Zalar, [IWOTA 2019 talk, Open questions, Q3](https://zalara.github.io/Predavanja/IWOTA_2019_BQTMP.pdf#page=89): analysis of \(M_3\), with examples requiring size 3 rather than at most 2. The later [ECM 2020/2021 talk, p.9](https://zalara.github.io/Predavanja/ECM_2020_BQTMP.pdf#page=9) records that under \(Y^2=1\) size-two atoms do not suffice at order 3. Those are credited; our locus has two cubic relations and does **not** impose \(Y^2=1\). The general quartic atom-size-two theorem follows from the established quartic rank cases (Burgdorf–Klep for positive definite, Bhardwaj–Zalar for singular cases, and the protected Conjecture 1 completion #2205 for the former unresolved involution case). The nonsingular one-pair/six-scalar strengthening is recorded separately in #2223. This makes degree six the first **even** degree with unbounded necessary atom dimension for two real symmetric letters; no degree-five optimality assertion is made. Targeted protected organization and primary-literature searches through 2 January 2027 found no matching unbounded sextic dimension or this explicit cubic-locus criterion. The broad Q3 remains only partially addressed; no claim of a complete unrestricted sextic theorem or a categorical global first-solve is needed for the mathematical statements here.

## 2. Cubic vanishing and elementary real orthogonal spin decomposition

Assume a represented sequence satisfies \(\beta(R_X^*R_X)=\beta(R_Y^*R_Y)=0\). Both are literal degree-at-most-six polynomials. Every summand in their representing trace averages is nonnegative (normalized Frobenius norm squared); every positive-weight atom \((A,B)\) therefore satisfies
\[
 [A,[A,B]]=B,\qquad [B,[B,A]]=A .
\]
Thus the column relations are actual matrix identities in every possible representing atom; no recurrence beyond the given sextic entries is assumed.

For a real symmetric pair satisfying these identities, set \(T=AB-BA\), so \(T^T=-T\), and \(L=B+T\), \(L^T=B-T\). Direct expansion gives
\[
 [A,L]=L,\quad [A,L^T]=-L^T,\quad [L,L^T]=2A.
\]
Indeed \([A,T]=B,\ [B,T]=-A\), so the signs in all three identities follow. This is a real ladder presentation of the compact spin algebra; no complex representation-theoretic assumption is necessary.

Choose a real unit eigenvector \(v_0\) for the largest eigenvalue \(\lambda\) of \(A\). Since \(Lv_0\) would be an eigenvector of eigenvalue \(\lambda+1\), it vanishes. Put \(v_k=(L^T)^kv_0\). The commutator gives \(Av_k=(\lambda-k)v_k\), and induction from \([L,L^T]=2A\) gives
\[
 Lv_k=k(2\lambda-k+1)v_{k-1},\qquad
 \|v_k\|^2=k(2\lambda-k+1)\|v_{k-1}\|^2.
\]
For the induction, \(Lv_{k+1}=L^TLv_k+2Av_k\), and the coefficient is \(k(2\lambda-k+1)+2(\lambda-k)=(k+1)(2\lambda-k)\). The distinct eigenvalues and finite dimension imply a first \(d\ge1\) with \(v_d=0\); then \(v_{d-1}\ne0\) and the norm identity yields \(2\lambda=d-1\). Normalizing \(v_k\) for \(0\le k<d\) gives a real orthonormal basis of one invariant block, where
\[
 A_d=\operatorname{diag}(a_0,\ldots,a_{d-1}),\quad a_k=(d-1)/2-k,\qquad
 (B_d)_{k,k+1}=(B_d)_{k+1,k}=\tfrac12\sqrt{(k+1)(d-1-k)}
\]
and every other \(B_d\) entry is zero. This follows from the lowering norm identity and \(B=(L+L^T)/2\). The block is invariant under \(A,L,L^T\), so its orthogonal complement is also invariant by adjointness. Repeating exhausts the space, with multiplicities and \(d=1\) (the zero pair) allowed. Every real atom thus decomposes orthogonally into these real symmetric spin blocks. Conversely the displayed blocks satisfy the three ladder relations and hence the two cubic relations: \([A,B]=(L-L^T)/2\), \([A,[A,B]]=B\), and \([B,[B,A]]=A\).

A normalized trace on a direct sum of blocks is the convex mixture of their normalized traces with weights proportional to their dimensions. An arbitrary measure supported on such atoms therefore becomes a measure on these canonical spin types. Conversely any finite mixture of spin types is a literal real symmetric representing measure.

## 3. All word moments as polynomials of the squared spin radius

Write \(s_d=(d^2-1)/4\) and \(\tau_d=d^{-1}\operatorname{tr}\). Conjugation by the alternating diagonal signs fixes \(A_d\) and negates \(B_d\); conjugation by the reversed-order permutation negates \(A_d\) and fixes \(B_d\). Every word with an odd count of either letter hence has zero trace. To interchange the letters, \(T=[A_d,B_d]\) is real skew and satisfies \([T,A_d]=-B_d,\ [T,B_d]=A_d\). The orthogonal conjugation by \(\exp(tT)\) therefore rotates these two matrices by the ordinary angle \(t\) (differentiate using the two commutator identities). At \(t=\pi/2\) it sends \(A_d\) to \(-B_d\) and \(B_d\) to \(A_d\). Thus traces of even-count words are invariant under letter interchange. They are also cyclic and reversal invariant by trace and transpose.

Put
\[
 P_0(s)=1,\quad P_2(s)=s/3,\quad
 P_4(s)=s(3s-1)/15,\quad
 P_6(s)=s(3s^2-3s+1)/21.
\]
The pure even word trace \(\tau_d(A_d^e)\) is \(P_e(s_d)\) for \(e=0,2,4,6\). One direct verification is to sum \(a_k^e\) using the arithmetic progression above; the identities
\(\sum_{k=0}^{d-1} ((d-1)/2-k)^2=d(d^2-1)/12\),
\(\sum a_k^4=d(d^2-1)(3d^2-7)/240\), and
\(\sum a_k^6=d(d^2-1)(3d^4-18d^2+31)/1344\)
are polynomial identities in \(d\) (e.g. from finite differences in \(d\) with step 2 and initial \(d=1,2\)). These give exactly the displayed \(P_e\).

For the remaining even words, up to cyclic shift, reversal, and letter interchange, the word is \(A^m BA^p B\), with \((m,p)=(2,0),(1,1),(4,0),(3,1),(2,2)\). On an eigenvalue \(a\) the squared neighboring \(B\) entries are \((s-a(a+1))/4\) and \((s-a(a-1))/4\); nonexistent edge terms at either endpoint have coefficient zero. Therefore
\[
 \tau_d(A^m BA^p B)=\frac1{4d}\sum_a a^m\left((a+1)^p(s-a(a+1))+(a-1)^p(s-a(a-1))\right).
\]
Combining terms yields the complete additional word table below, evaluated at \(s=s_d\).

| Word | Polynomial |
|---|---|
| \(X^2Y^2\) | \((sP_2-P_4)/2\) |
| \(XYXY\) | \(((s-1)P_2-P_4)/2\) |
| \(X^4Y^2\) | \((sP_4-P_6)/2\) |
| \(X^3YXY\) | \(((s-1)P_4-P_6)/2\) |
| \(X^2YX^2Y\) | \(((s-3)P_4-P_6+sP_2)/2\) |

Indeed the sums of the two neighbor weights times \((a\pm1)^p\) for \(p=0,1,2\) are respectively \((s-a^2)/2\), \(a(s-1-a^2)/2\), and \((-a^4+(s-3)a^2+s)/2\). The table, odd-count zero rule, and pure even powers cover every word of lengths zero through six: at degree four mixed even counts are \(2,2\); at degree six they are \(4,2\) or \(2,4\), with two minority letters separated by 0, 1, or 2 majority letters after selecting the shorter cyclic gap. No hidden higher-word moments are used. Every listed polynomial has degree at most three in \(s\) and rational coefficients. In particular the entire 127-word spin moment vector is rational for every integer \(d\).

## 4. Exact finite criterion on the cubic locus

Let \(\beta\) be any normalized real tracial sequence of degree at most six satisfying \(\beta(R_X^*R_X)=\beta(R_Y^*R_Y)=0\). Define
\[
 m_1=3\beta_{X^2},\quad m_2=(15\beta_{X^4}+m_1)/3,\quad
 m_3=(21\beta_{X^6}+3m_2-m_1)/3,\quad m_0=1.
\]
Let \(E\) be the linear functional on scalar polynomials in \(s\) of degree at most 3 taking \(s^j\) to \(m_j\). First require all 127 literal \(\beta_w\) to equal \(E\) applied to the precise polynomial in §3 (including cyclic shifts, reverse words, swaps and zeros). This is a finite exact check, not an assertion that the two cubic relations alone imply all of it.

The remaining criterion is the existence of a finite probability measure on
\[
 u_0=0,\qquad u_i=\frac{i(i+2)}4\quad (i\ge1),
\]
with first three moments \(m_1,m_2,m_3\). Here \(u_i=s_{i+1}\) corresponds to a spin atom of size \(i+1\). The following explicit conditions solve it completely.

1. If \(m_1<0\), reject. If \(m_1=0\), accept exactly when \(m_2=m_3=0\), with the size-one zero atom.
2. If \(m_1>0\), let \(r=m_2/m_1\). Require \(r\ge u_1=3/4\). Locate adjacent positive nodes \(u_i\le r\le u_{i+1}\), put \(\theta=(r-u_i)/(u_{i+1}-u_i)\), and define
\[
 a=(1-\theta)/u_i+\theta/u_{i+1},\qquad
 b=(1-\theta)u_i^2+\theta u_{i+1}^2 .
\]
At a node, either adjacent interval containing it gives the same two quantities. Require
\[
 m_1 a\le1,\qquad m_3/m_1\ge b.
\]
If **either** \(r=u_1\) or \(m_1a=1\), require the second inequality to be an equality. Otherwise there is no further condition.

Proof of the scalar criterion: for a probability measure \(\mu\) on the nodes with \(m_1>0\), its size-biased probability on positive nodes is \(\nu_i=u_i\mu_i/m_1\). Its mean is \(r\), its second moment is \(m_3/m_1\), and \(\sum_i\nu_i/u_i\le1/m_1\). Conversely these conditions on any finite positive-node probability give \(\mu_i=m_1\nu_i/u_i\) and \(\mu_0=1-\sum_{i\ge1}\mu_i\ge0\), recovering all moments exactly.

For any fixed feasible \(r\), the two-node probability \(\nu_0=(1-\theta)\delta_{u_i}+\theta\delta_{u_{i+1}}\) minimizes both \(u^2\) and \(1/u\) expectations with that mean. For each strictly convex function, its chord through the two consecutive nodes lies below its graph at every other node (strictly except the endpoints), and the chord expectation is the stated interpolation at \(r\). This proves both lower bounds and the equality support condition. If \(m_1a=1\), the inverse constraint must be tight, forcing support on those nodes and thus \(m_3/m_1=b\). If \(r=u_1\), the mean alone forces the single lowest positive node. These arguments also handle exactly a higher node \(r=u_i\) (the minimizing measure is then the point mass). If equality \(m_3/m_1=b\) holds, \(\nu_0\) works directly.

It remains to show that when \(r>u_1\), \(m_1a<1\), and the desired \(z=m_3/m_1>b\), all larger \(z\) are possible. For any node \(U>r\), take \(\nu_U\) on \(\{u_1,U\}\) with mean \(r\), assigning mass \((r-u_1)/(U-u_1)\) to \(U\). Its second moment \(b_U=u_1^2+(r-u_1)(U+u_1)\) tends to infinity; its inverse expectation is at most \(1/u_1\). For sufficiently large \(U\), \(0<\lambda=(z-b)/(b_U-b)<1\) and \(\lambda/u_1<1/m_1-a\). The finite probability \((1-\lambda)\nu_0+\lambda\nu_U\) has mean \(r\), second moment \(z\), and inverse expectation at most \(a+\lambda/u_1<1/m_1\). Converting back gives the desired \(\mu\). Its support has at most five nodes including 0, and affine dependence among the vectors \((1,u,u^2,u^3)\) reduces any five positive weights to at most four nonnegative weights without altering moments: choose a nonzero dependence, vary the weights along it to the first zero, and discard the zero weight. This is constructive and terminates. For rational data all weights and integer-node choices can be made exact by rational arithmetic.

By §2 any actual representing measure must pass the word check and induce this scalar probability; conversely the constructed probability corresponds to a finite mixture of the canonical real symmetric spin matrices (§2–3), which reproduces every \(\beta_w\). Thus the criterion is necessary and sufficient on the stated cubic locus, including all zero, singular inverse-boundary, and interior cases. For rational input, the minimum possible maximal atom size on this locus can additionally be computed by testing finite linear feasibility on the first \(k\) nodes in increasing \(k\) until feasible: equivalence with spin decompositions proves minimality, and the explicit finite construction proves termination on feasible input. This final minimum is not asserted to be the smallest number of separate atoms.

## 5. Arbitrary necessary atom size at fixed ordinary rank 13

Take the single spin-\(d\) sequence \(\beta^{[d]}_w=\tau_d(w(A_d,B_d))\). It is normalized, rational, and represented by one size-\(d\) atom. If a representing measure used only dimensions at most \(d-1\), §2 would decompose every atom into spin blocks of dimensions at most \(d-1\). Consequently
\[
 \beta_{X^2}^{[d]}\le\frac{(d-1)^2-1}{12}<\frac{d^2-1}{12}=\beta_{X^2}^{[d]},
\]
a contradiction. Hence the indicated minimum maximal atom size equals \(d\). This proof is valid for arbitrary finite numbers of positive-weight atoms, including nonirreducible ones and arbitrary real weights. One could also read the conclusion directly from the scalar criterion, since \(m_2=m_1^2\) forces the unique spin type by variance zero.

The ordinary rank of \(M_3(\beta^{[d]})\) is the linear dimension of the 15 word matrices of length at most three, since it is their Frobenius Gram matrix. The two cubic relations are independent (distinct mixed-letter counts in their cubic terms), so rank is at most 13. For \(d\ge4\), these 13 word matrices are independent:
\[
 I,A,A^2,A^3;\quad B,AB,BA,A^2B,BA^2;\quad B^2,AB^2,B^2A;\quad B^3.
\]
To check, a linear dependence's distance-three diagonal comes exclusively from \(B^3\). That diagonal has nonzero entry for \(d\ge4\), hence its coefficient vanishes. At distance two the entries from \(B^2,AB^2,B^2A\) are a common nonzero \(B^2_{ij}\) times \(c_0+c_1 a_i+c_2 a_j\). On both upper and lower distance-two diagonals \(a_j=a_i\pm2\), and each has at least two distinct \(a_i\), forcing \(c_1+c_2=0\), \(c_0\pm2c_2=0\), hence all zero. At distance one the remaining five band terms give common nonzero \(B_{ij}\) times \(c_0+c_1a_i+c_2a_j+c_3a_i^2+c_4a_j^2\). On each of the two diagonals \(a_j=a_i\pm1\) and at least three distinct \(a_i\) occur. The polynomial in \(a_i\) must vanish identically for both signs, so \(c_3+c_4=0\), \(c_1+c_2\pm2c_4=0\), \(c_0\pm c_2+c_4=0\), yielding all five zero. Finally diagonal independence of \(I,A,A^2,A^3\) follows from the \(d\ge4\) distinct eigenvalues. This proves rank exactly 13 uniformly, not merely a rank upper bound.

## 6. Robust obstruction under perturbation to positive definite sextic data

Fix \(d\ge2\), and let \(\mathcal C_{\le d-1}\) be the set of normalized sextic word vectors represented by real symmetric atoms of dimensions at most \(d-1\). We prove
\[
 \beta^{[d]}\notin\overline{\mathcal C_{\le d-1}}
\]
in the ordinary finite-dimensional topology of the 127 real word entries. Finite atom dimension bound alone need not make the moment set closed because atom norms can escape; the argument accounts for this.

Suppose \(\beta^{(j)}\in\mathcal C_{\le d-1}\) converges to \(\beta^{[d]}\). By finite-dimensional Carathéodory, each can be expressed using at most 127 atoms: the normalized vectors all lie in the \(\beta_1=1\) affine hyperplane of dimension at most 126. Pad lists by zero weights to this length; by finite dimension choices pass to a subsequence with each slot's size fixed. For an atom of weight \(\omega\) and dimension \(t\), put
\[
 z=(1+\tau_t(A^2)+\tau_t(B^2))^{-1/2},\quad
 A'=zA,\ B'=zB,\quad \lambda=\omega/z^6.
\]
Then \(z^2+\tau_t(A'^2)+\tau_t(B'^2)=1\), so all \(z,A',B'\) lie in a compact finite-dimensional set. The weights \(\lambda\) are uniformly bounded: for nonnegative \(a,b\), \((1+a+b)^3\le9(1+a^3+b^3)\), and spectral convexity gives \(\tau_t(A^2)^3\le\tau_t(A^6)\) and similarly for \(B\). Thus
\[
 \sum\lambda\le9(1+\beta^{(j)}_{X^6}+\beta^{(j)}_{Y^6})
\]
is bounded along the converging sequence. A further subsequence gives limiting \(z,A',B',\lambda\) in every slot. Every word of length \(k\le6\) is represented in the limit by the homogeneous formula
\[
 \beta^{[d]}_w=\sum \lambda z^{6-k}\tau_t(w(A',B')) .
\]
For \(k<6\), slots with \(z=0\) vanish; \(k=6\) may have nonzero contributions at infinity and we do not discard those.

For each cubic \(R\) in §2, put \(R^h=[A',[A',B']]-z^2B'\) or its swapped expression. The homogeneous formula gives \(\beta^{[d]}(R^*R)=\sum\lambda\tau_t((R^h)^T R^h)=0\). Every summand is nonnegative, so every positive-weight finite slot (\(z>0,\lambda>0\)) gives an actual atom \((A'/z,B'/z)\) satisfying both cubic relations. Its dimension \(t\le d-1\) is unchanged. All finite-slot weights \(\lambda z^6\) sum to 1 because \(\beta^{[d]}_1=1\) and infinity has zero mass. Infinity also contributes zero to \(\beta_{X^2}^{[d]}\). The same trace-square bound as in §5 therefore gives the same contradiction. This establishes the claimed exclusion from closure, independently of any unbounded degree-six contributions.

To make the moment matrix nonsingular, let \(H\) be the real space with basis all binary words of length at most 3, dimension 15, including the empty word \(e\). Define creation \(S_X u=Xu\) if \(|u|<3\), else zero, and analogously \(S_Y\). Use integer symmetric matrices \(C=S_X+S_X^T,\ D'=S_Y+S_Y^T\). Their normalized trace sequence \(\gamma_w=\tau_{15}(w(C,D'))\) is rational. For every nonzero polynomial \(p\) of degree at most 3, take its highest degree \(k\). The length-\(k\) component of \(p(C,D')e\) has exactly the nonzero top coefficients of \(p\): only all-creation terms in degree \(k\) can reach length \(k\), and distinct words give distinct labels. Hence \(p(C,D')\ne0\), giving \(\gamma(p^*p)>0\). Thus \(M_3(\gamma)\) is positive definite.

For every sufficiently small rational \(\varepsilon>0\), the convex mixture
\[
 \beta_\varepsilon=(1-\varepsilon)\beta^{[d]}+\varepsilon\gamma
\]
is rational, represented by a finite two-type measure, and its moment matrix is positive definite. It lies outside \(\overline{\mathcal C_{\le d-1}}\) because the target \(\beta^{[d]}\) lies outside this closed set and \(\beta_\varepsilon\to\beta^{[d]}\). This proves the nonsingular dimension obstruction, not just a singular-boundary phenomenon. An effective construction of such a rational \(\varepsilon\) is to test \(\varepsilon=1/j\), \(j=2,3,\ldots\), for exclusion from the **closure** of the capped set by real-closed-field quantifier elimination. Specifically test whether there exists \(\rho>0\) such that for every valid parameter tuple in every finite size choice of at most 127 capped atoms, the sum of the 127 squared differences between their normalized trace vector and \(\beta_\varepsilon\) is at least \(\rho^2\). Valid parameters are nonnegative weights summing to one and real symmetric entries, and each trace coordinate is polynomial in the entries and weights with rational coefficients. This is a finite first-order sentence over the reals, and its truth exactly gives positive Euclidean distance from the capped set (hence its closure). The open-neighborhood argument guarantees a true test for all sufficiently large \(j\), so the enumeration terminates. Testing actual infeasibility alone would only certify nonmembership, not exclusion from the closure. No numerical \(\varepsilon\) bound or complexity claim is made.

Finally the same proof yields bounded-norm witnesses: divide the spin pair by \(d\) (norm at most \((d-1)/(2d)<1/2\), since the rotation in §3 sends \(A\) to \(B\)); the forced cubic relations become \([X,[X,Y]]=d^{-2}Y\) and its swap. Every finite represented atom rescales back by \(d\) and the trace-square obstruction scales by \(d^{-2}\). Divide the Fock matrices by 2 (each creation has norm at most 1), preserving rationality and positive definiteness. Mix these rational contraction-generated sequences by small rational \(\varepsilon\). The lower bound excludes all capped representing measures, even those not a priori norm bounded; hence imposing contraction witnesses does not remove the dimension obstruction.

## 7. Exact replay and scope of verification

The accompanying exact Python replay checks the actual spin matrices using a rational similarity that removes radicals, literal all 127 word traces, both cubic matrix identities, the literal rank by rational elimination, the scalar inverse/mean/second-moment reconstruction and equality rejections, and the integer Fock full-rank witness. The unbounded necessary size, closure exclusion and rational perturbation proof are analytic, not inferred from finite samples or flat-extension heuristics. No claim of full Lean formalization, unrestricted sextic representability, or a sharp quantitative perturbation radius is made.

Exact replay result: PASS, 24,500 literal cubic/ladder matrix entries, 3,048 literal 127-word spin traces, 5,400 actual moment-matrix entries, 23 strict width caps, 2,921 scaled word entries, 21 rank-13 band-basis cases, 1,374 exact affine weight reductions, 1,500 random finite rational spin mixtures, 56 inverse-boundary panels, 165 arbitrarily large third-moment constructions, and all 225 literal Fock moment entries with 15 positive Schur pivots. The spin replay uses a rational diagonal similarity of the literal real symmetric tridiagonal pair; normalized traces and linear independence are similarity-invariant, and Gram entries are evaluated by reversed-word concatenation, not transpose of the nonsymmetric similar representatives.
