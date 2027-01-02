# Sharp ordinary two-letter trace-positivity dimension threshold

This is a companion to the real bivariate sextic spin moment criterion and dimension obstruction, not a separate open-problem count. In this note "polynomial" means an ordinary free noncommutative real polynomial in two selfadjoint letters, evaluated under one normalized matrix trace—not a trace polynomial with products of formal trace variables. For any such polynomial \(f\), trace positivity means \(\tau_t(f(A,B))\ge0\) for every dimension \(t\ge1\) and every real symmetric pair \(A,B\).

**Theorem.** Degree six is exactly the first degree at which no finite dimension bound for testing this trace positivity exists. Up through degree five, testing real symmetric pairs of dimension at most two suffices. For each integer \(r\ge1\), there is a selfadjoint rational polynomial of degree at most six nonnegative in normalized trace for every pair of symmetric matrices of size at most \(r\), and strictly negative at an explicit real symmetric spin pair of size \(r+1\).

For the lower-degree assertion, [Burgdorf–Klep 2010, Theorem 3.1(i)–(ii)](https://www.numdam.org/item/CRMATH_2010__348_13-14_721_0.pdf#page=3) states directly that every ordinary real bivariate noncommutative polynomial of degree at most four is trace-positive exactly when it is trace-positive on real symmetric size-two pairs. This is the precise known dimension-two test; the new obstruction concerns degree six and its sharp transition.

Now suppose \(f=f_5+f_{\le4}\) of degree at most five passes tests on real symmetric pairs of dimension at most two, where \(f_5\) is homogeneous of degree five. Fix any real symmetric \(2\times2\) pair \(A,B\). The real polynomial \(\tau_2(f(tA,tB))\) in real \(t\) is everywhere nonnegative. Its coefficient of \(t^5\) must vanish because a nonzero leading odd-degree coefficient has negative sign on one end of the real line. Thus \(\tau_2(f_5(A,B))=0\) for every such pair. Independently scaling \(A,B\) by arbitrary real scalars and comparing coefficients gives trace vanishing separately at each bidegree.

The cyclic trace classes at binary word length five are explicit. Counts \((5,0),(4,1),(1,4),(0,5)\) each have one cyclic class. The bidegree \((3,2)\) has exactly two: \(X^3Y^2\) and \(X^2YXY\), because the two \(Y\)'s have shorter cyclic gap zero or one among the three \(X\)'s. The bidegree \((2,3)\) is their swapped counterpart. Trace of reversal also preserves these classes. For a one-class bidegree the coefficient sum must vanish by the commuting test \(A=B=I_2\). For each two-class bidegree the same test forces the two coefficient sums to be opposite; then the real symmetric test
\[
 A=\begin{pmatrix}1&0\\0&0\end{pmatrix},\qquad B=\begin{pmatrix}0&1\\1&0\end{pmatrix}
\]
gives \(\tau_2(A^3B^2)=1/2\), \(\tau_2(A^2BAB)=0\), hence both sums vanish (swap \(A,B\) for the other bidegree). Therefore the homogeneous degree-five part has identically zero trace in every dimension, not only size two: all cyclic class coefficient sums vanish. The polynomial \(f_{\le4}\) passes size-two tests, so the quartic result applies. This proves sufficiency through degree five.

For the dimension obstruction, put \(d=r+1\), \(a_t=(t^2-1)/12\), \(c=(a_r+a_d)/2\), and use the actual cubic relations
\[
 R_X=[X,[X,Y]]-Y,\qquad R_Y=[Y,[Y,X]]-X .
\]
The companion real ladder theorem gives the canonical real symmetric spin-\(d\) pair \((A_d,B_d)\), satisfying both relations with normalized trace \(\tau_d(A_d^2)=a_d\). Every real symmetric pair of dimension at most \(r\) satisfying both relations decomposes into smaller spin blocks and thus satisfies \(\tau(X^2)\le a_r<c\).

Choose rational \(\eta>0\) so small that
\[
 c-a_d+\eta\tau_d(A_d^6+B_d^6)<0 .
\]
All constants here are explicitly rational, by the spin moment formula. Consider the rational selfadjoint polynomial
\[
 p_K=c-X^2+\eta(X^6+Y^6)+K(R_X^*R_X+R_Y^*R_Y)
\]
for positive integer \(K\). It has degree at most six. At the spin-\(d\) pair its trace is strictly negative for every \(K\), since both residuals vanish.

We show that a sufficiently large finite integer \(K\) makes all size-\(\le r\) traces nonnegative, without bounding matrix norms in advance. Fix a size \(t\le r\); write \(a=\tau_t(A^2)\), \(b=\tau_t(B^2)\) and \(P=c-a+\eta\tau_t(A^6+B^6)\). The locus \(P\le0\) is closed and bounded: spectral Jensen gives \(\eta(a^3+b^3)\le a-c<a\), since \(c>0\); consequently \(a>0\), \(a<\eta^{-1/2}\) and \(b<\eta^{-1/2}\). These are normalized Frobenius norm bounds in a fixed dimension. On this compact locus the continuous residual
\[
 S=\tau_t(R_X(A,B)^TR_X(A,B)+R_Y(A,B)^TR_Y(A,B))
\]
has a strictly positive minimum if the locus is nonempty. Otherwise a zero would satisfy both cubic relations and hence \(a\le a_r<c\), contradicting \(P\le0\). The base term \(P\) is also bounded below there. Select \(K\) exceeding the maximum of \(-P/S\) over all nonempty compact loci for the finitely many sizes \(1,\ldots,r\). Off these loci \(P>0\), and the residual is always nonnegative. Therefore \(\tau_t(p_K(A,B))\ge0\) for every \(t\le r\) and all such pairs, but it is negative at size \(r+1\).

This is an effective rational polynomial construction: choose a rational \(\eta\) by the displayed explicit inequality, then test integers \(K=1,2,\ldots\) for universal nonnegativity on each of the finitely many real symmetric matrix spaces by real-closed-field quantifier elimination. The compactness argument proves termination; no quantitative degree-independent size bound or efficient complexity is claimed. The degree-five cyclic-class check is a literal finite identity, and the sixth-degree spin argument is analytic; neither uses a numerical relaxation.

Primary context: Burgdorf–Klep, *Trace-positive polynomials and the quartic tracial moment problem*, [2010](https://www.numdam.org/articles/10.1016/j.crma.2010.06.005/); Bhardwaj–Zalar [2018](https://arxiv.org/abs/1611.00494) and [2021](https://arxiv.org/abs/2001.11614), with the later rank-six completion #2205. Zalar’s IWOTA 2019 Q3 asks analysis of the sextic tracial moment matrix, but these statements do not solve unrestricted sextic representability. Known dimension-unboundedness results for trace polynomials with products of traces do not supply this exact ordinary two-letter degree threshold. Targeted prior search found no matching explicit sextic spin-polynomial family; classical spin ladder algebra itself is not claimed new.


## Semialgebraicity obstruction for the actual represented moment set

Let \(\mathcal R_6\subset\mathbb R^{127}\) be the set of all normalized degree-six word vectors represented by finite convex mixtures of normalized traces of real symmetric matrix pairs, with no size bound. This is the actual represented set, not its closure.

Intersect \(\mathcal R_6\) with \(\beta(R_X^*R_X)=\beta(R_Y^*R_Y)=0\) and the scalar moment equation \(m_2=m_1^2\), using
\[
 m_1=3\beta_{X^2},\qquad m_2=(15\beta_{X^4}+m_1)/3.
\]
These equalities are polynomial in the 127 moment coordinates. The spin decomposition in the main proof shows that \(m_1,m_2\) are the first two moments of a probability measure on \(s_d=(d^2-1)/4\), \(d\ge1\). Their variance is exactly \(m_2-m_1^2\), so zero variance forces support at a single node. Conversely every node is realized by its literal real symmetric spin pair. The projection of this intersection to \(m_1\) is thus exactly
\[
 \{(d^2-1)/4:d\in\mathbb N,\ d\ge1\}.
\]
This is an infinite discrete subset of the real line and is not semialgebraic, since a semialgebraic subset of the line is a finite union of intervals and points. Tarski–Seidenberg therefore proves \(\mathcal R_6\) is not semialgebraic, and the same applies even to its actual two-cubic-relation representable locus. In particular neither admits an exact finite-dimensional spectrahedral-shadow description or a finite real polynomial feasibility characterization with finitely many auxiliary variables.

By contrast the represented quartic set is semialgebraic: every represented quartic sequence has a measure in sizes at most two (Burgdorf–Klep positive definite case; Bhardwaj–Zalar singular cases and the completion of the involution rank-six conjecture in protected #2205). Finite-dimensional Carathéodory bounds the list by 31 atom slots, and matrix entries/weights and all 31 moment coordinates are polynomial relations (finite size choices). Lower degree represented sets are projections of the quartic represented set. Thus the obstruction occurs at the first even degree beyond four; no assertion is made about the actual represented degree-five set. This proof alone does not imply that \(\overline{\mathcal R_6}\) or its unrestricted positive-definite-only subset is nonsemialgebraic.

## A closed obstruction when both letters are contractions

In the bounded version, a stronger conclusion holds: let \(\mathcal B_6\) be the finite-mixture represented word vectors with both real symmetric matrices contractions (operator norms at most one), and \(\mathcal K_6=\overline{\mathcal B_6}\). Then \(\mathcal K_6\) is not semialgebraic. Its finite-mixture set and its positive-definite finite-mixture subset are also not semialgebraic. This argument is separate from the unrestricted closure, and never assumes all unrestricted limit moment data come from bounded operators.

First, we establish the needed bounded operator classification. Let \(A,B\) be bounded selfadjoint operators on a real Hilbert space with the two unscaled cubic identities. Put \(L=B+[A,B]\); then \([A,L]=L\), \([A,L^*]=-L^*\), \([L,L^*]=2A\), as before. Induction gives \([A,L^N]=NL^N\); the norm bound \(\|[A,L^N]\|\le2\|A\|\|L^N\|\) forces \(L^N=0\) for any integer \(N>2\|A\|\). Hence \((L^*)^N=0\) as well.

Write \(H_0=\ker L\), a closed \(A\)-invariant and therefore \(A\)-reducing space. For every \(v\in H_0\), the same commutator induction as in the finite matrix proof gives
\[
 L(L^*)^k v=k(L^*)^{k-1}(2A-(k-1)I)v,
\qquad L^k(L^*)^k v=k!\prod_{j=0}^{k-1}(2A-jI)v.
\]
The second identity follows from the first by induction because every polynomial in \(A\) preserves \(H_0\). Taking \(k=N\), the product polynomial annihilates \(H_0\). By the bounded selfadjoint spectral theorem there are finitely many highest-weight eigenspaces \(E_\lambda\subset H_0\) with \(\lambda\in\{0,1/2,\ldots,(N-1)/2\}\), and their orthogonal direct sum is \(H_0\). On \(v\in E_\lambda\), successive \((L^*)^k v\) have eigenvalues \(\lambda-k\) and squared norms given by the exact recurrence of the finite ladder. For \(0\le k\le2\lambda\) the norms are positive multiples of \(\|v\|^2\); at \(k=2\lambda+1\) they vanish.

Normalize these maps on \(E_\lambda\). Each chain image is closed, and images at different levels of one chain are orthogonal because their \(A\)-eigenvalues differ. Chains from different highest-weight spaces are also orthogonal: for \(v\in E_\lambda\), \(w\in E_\mu\), compare \(\langle (L^*)^k v,(L^*)^h w\rangle\). For \(k\ge h\), move \(L^h\) to the first vector and use the successive raising identities; if \(k>h\), the result is a multiple of \(\langle (L^*)^{k-h}v,w\rangle=0\) since \(Lw=0\), and if \(k=h\), it is a multiple of \(\langle v,w\rangle=0\) when \(\lambda\ne\mu\). The case \(h>k\) is symmetric. The finite orthogonal sum of these closed chain spaces is invariant under \(A,L,L^*\), hence reducing. Its complement, if nonzero, would carry a nilpotent \(L\) and therefore contain a nonzero vector of \(\ker L\), already exhausted by the top spaces. Thus the whole Hilbert space is the finite orthogonal direct sum of \(E_\lambda\otimes\mathbb R^{2\lambda+1}\), where \(A,B\) act as the identity on \(E_\lambda\) tensored with the canonical spin-\((2\lambda+1)\) real matrices.

The real unital operator algebra generated by \(A,B\) is the direct sum of the full matrix algebras on the nonzero spin types (with identities on multiplicity spaces). Indeed \(K=A^2+(LL^*+L^*L)/2\) acts on each spin type as \(\lambda(\lambda+1)I\), by the ladder coefficients, and polynomial interpolation in \(K\) selects its distinct types. Within a type, interpolation in \(A\) selects each weight line and \(L,L^*\) connect consecutive lines with nonzero coefficients; multiplication yields all real matrix units. Any tracial state on this finite real matrix algebra direct sum is a convex mixture of normalized real matrix traces. This follows directly by applying the trace property to matrix units: off-diagonal units have trace zero, diagonal units within a block have equal trace, and the normalized block identity weights are nonnegative and sum to one. No assumption on the dimension of multiplicity spaces is needed.

Now for \(\beta\in\mathcal K_6\), choose a sequence of finite contraction-mixture representations with sextic vectors tending to \(\beta\). Every longer normalized word trace is bounded in absolute value by 1, so a diagonal subsequence gives all word moments, a normalized tracial functional \(\tau\) on the real free algebra, positive on \(p^*p\). Its GNS real pre-Hilbert space is the quotient by vectors of zero norm, with inner product \(\tau(q^*p)\). Left multiplication by each generator is a well-defined symmetric contraction, since \(\tau(p^*X^2p)\le\tau(p^*p)\) and likewise for \(Y\), inherited from the actual contraction representations. Right multiplication by each generator is a contraction as well by traciality, and all polynomial right multiplications are bounded. Extend to the Hilbert completion; the two resulting operators have the given trace moments with cyclic unit GNS vector. The vector functional is tracial on the algebra generated by them, by the original trace identities and continuity. A polynomial \(q\) with \(\beta(q^*q)=0\) (within the given degrees) annihilates the GNS unit vector; by bounded right multiplication, \(qp\) has zero norm for every polynomial \(p\). Thus its left multiplication operator is zero on the whole space. This justifies exact lifting of the scaled cubic relations in limit data.

Introduce an auxiliary real parameter \(\alpha>0\) and scalar \(s\ge0\), and intersect \(\mathcal K_6\) times this parameter space with the following polynomial equations:
\[
\begin{gathered}
 \beta\big(([X,[X,Y]]-\alpha Y)^*([X,[X,Y]]-\alpha Y)\big)=0,\\
 \beta\big(([Y,[Y,X]]-\alpha X)^*([Y,[Y,X]]-\alpha X)\big)=0,\\
 3\beta_{X^2}=\alpha s,\qquad 15\beta_{X^4}+\alpha^2s=3\alpha^2s^2,
 \qquad \alpha(4s+1)=1 .
\end{gathered}
\]
All occurrences of \(\beta\) are evaluations of linear combinations of words of length at most six, with coefficients polynomial in \(\alpha\). In the GNS representation divide the generators by \(\sqrt\alpha\). They are still bounded (with a bound depending on this fixed positive \(\alpha\)) and now satisfy the two unscaled cubic identities exactly, so the preceding classification applies. The two scalar moment equations state precisely that the mean of the spin parameter is \(s\) and its second moment equals \(s^2\): after rescaling, \(3\beta_{X^2}/\alpha=s\) and \((15\beta_{X^4}/\alpha^2+s)/3=s^2\). Hence the spin distribution has zero variance and \(s=(d^2-1)/4\) for some positive integer \(d\). Conversely each node is realized by the canonical pair \((A_d/d,B_d/d)\) of real symmetric contractions with \(\alpha=1/d^2\). Therefore projecting the displayed semialgebraic slice to \(s\) gives exactly the same infinite discrete set. This proves \(\mathcal K_6\) is not semialgebraic.

If \(\mathcal B_6\) were semialgebraic, its closure \(\mathcal K_6\) would be semialgebraic. If the subset of \(\mathcal B_6\) with positive definite \(M_3\) were semialgebraic, its closure would likewise be semialgebraic, but this closure is the same \(\mathcal K_6\): mix any point of \(\mathcal B_6\) by a positive weight tending to zero with the rational positive-definite Fock-space donor from the main proof, divided by 2 so both matrices are contractions. This yields the asserted nonsemialgebraicity also for the positive-definite contraction-represented subset.

Finally the cone of coefficient vectors of ordinary real degree-at-most-six polynomials with nonnegative trace on all pairs of real symmetric contractions is not semialgebraic. It is dual to the closed cone generated by \(\mathcal K_6\); the latter cone is closed because all normalized vectors have constant coordinate 1 and \(\mathcal K_6\) is compact. If the dual cone were semialgebraic, its dual (described by a universal real quantifier over that set) would be semialgebraic, hence the normalized section of that dual would be semialgebraic. By bipolarity this section is exactly \(\mathcal K_6\), a contradiction. No corresponding statement for the unrestricted closure, or an exact low-degree threshold in the bounded trace-positivity problem, is inferred.

## Priority boundary

Directly read Burgdorf–Klep 2010 Theorem 3.1 (size-two testing through degree four) and Corollary 3.8 (positive definite quartic moment representation); their degree-six Motzkin-type nonsums-of-squares result is different from an unbounded test dimension at fixed degree. The companion proof credits the latter as established background, not as its own discovery. Searches for ordinary two-letter polynomial trace testing in degree five/six, fixed-degree tracial atom bounds, and semialgebraicity of represented and contractive truncated tracial moment sets found no exact matching result through 2 January 2027. Results on moment or trace polynomial optimization with products of formal trace symbols, arbitrary-degree noncommutative positivity, and nonsemialgebraicity of quantum correlation scenarios do not imply the specific two-letter, degree-six statements here. This is a bounded priority screen, not an absolute global-priority guarantee. These sharp structural corollaries belong to the same spin-locus sextic research result; they do not solve Zalar's unrestricted Q3 or count as separate public conjectures.
