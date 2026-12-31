# Uniform reducing-block rigidity for all triple-hierarchy outcome numbers

Let n≥5 be an arbitrary integer, c>0 the unique positive root of c³=3c/n+2/n², and η=(1+c)/3. The uniform rational certificate of the complete three-setting slice of the Designolle–Farkas conjecture proves a universal compatibility lower bound η at every n. Here we strengthen the earlier finite-parameter reducing-block theorem to the full outcome range.

**Theorem.** For every finite-dimensional triple of n-outcome POVMs, its generalized compatibility visibility is exactly η if and only if it contains a nonzero common reducing subspace on which the three measurements restrict to actual algebraic 3-UM PVMs. This is a characterization of *attainment* of the lower bound; it neither asserts such a block exists at every n nor that the physical infimum at n without 3-UMs equals η. It proves conditional dimension threshold and limiting tracial rigidity. Ganz's n=4 theorem is credited; the n=3 strict physical gap previously proved excludes equality entirely at n=3. This is a new generality of the same uniform triple dossier, not a separately counted first-open-problem KPI.

## Exact contact amplitudes and invertibility

Use the literal uniform certificate amplitude and congruence files, with the exact parameter n=32/[v⁴(v²+6)], c=v²(v²+6)/8 and 0<v<49/50. The companion verification computes all five congruence determinants exactly in Q(v):

    det S_0=v^36, det S_1=−v^116, det S_2=v^156,
    det S_3=−v^156, det S_4=−v^234.

The uniform proof already establishes strict positive definiteness of all normalized Grams M_i on the enclosing closed interval; invertibility of S_i on the open interval now ensures every actual Gram S_i M_i S_i^T is strictly positive definite. Gram zero contact therefore forces every individual amplitude contact.

Put h=c²−1/n. In the 27-dimensional parent amplitude family the first three coordinates are exactly

    f_i=h X_i+c(X_iX_j+X_iX_k)+X_iX_jX_k+X_iX_kX_j.

The marginal amplitude B[0] is n²(P−I), B[5] is n²PQP−nI, and B[6] is n²PRP−nI. Here indices are zero-based in the certificate file. These entries belong respectively to the subfamilies 00,10,01. The actual amplitudes used in the uniform proof are sums and contrasts over **all** n outcomes; hence they are respectively

    A^00_0=n⁴(P−I),
    A^10_5=n³(PQ_0P−PQ_1P),
    A^01_6=n³(PR_0P−PR_1P).

Independent finite permutations generate every ordered difference. The coefficients of each sector are strictly positive. In a positive zero-contact functional Y the vector of each amplitude is zero in its induced seminorm (positive Cauchy–Schwarz). In particular P−I and all those differences vanish there. Since ∑_b PQ_bP=P, averaging the differences gives PQ_bP−P/n, hence PQ_bP−I/n, in that same nullspace for every b; the same reasoning holds for R. No retained-label mean or omitted-label argument is needed for the all-outcome family. Certificate symmetry supplies every setting and outcome. The included exact symbolic replay checks all stated amplitude coefficients, family membership and five determinants; the rest is literal completeness.

## Finite-dimensional projective equality

Suppose a PVM triple has visibility η. Let C,Y_{a|i} be an optimal physical SDP dual, with C,Y≥0, Ψ_s=C−Σ_iY_{s_i|i}≥0 for every selected string s, Σ_{a,i}Tr(Y_{a|i}P_{a|i})=1, Tr(C)=η. The primal has a strict feasible point at zero visibility (uniform positive parent), giving existence of such dual matrices. Write positive functionals C(A)=Tr(CA), etc., on all B(H). Exact certificate normalization/marginal identities express zero objective gap as a sum of nonnegative terms. Strictly positive Gram and finite average weights then give
Ψ_s(f_i* A)=0 for all A∈B(H),
Y(XA)=Y(A)=Y(AX), Y((XQX−I/n)^*(XQX−I/n))=0
for X=P_{a|i}, Y=Y_{a|i}, Q any outcome of another setting. The contact implies each displayed identity by positive Cauchy–Schwarz; the latter uses the full-label contrast contacts just verified.

The same algebra as main proof §6, with n retained as variable, applies to all matrices A, not just the generated algebra. Put T_i=Σ_a Y_{a|i}, a0=n²h+2nc+2, a1=nh+(n+1)c+2. Sum Ψ_s(f_i* A)=0 over the other two outcomes, using completeness and Y(XA)=Y(A). This gives
a0 C(XA)=a0 Y_{a|i}(A)+a1(T_j+T_k)(XA).
Sum over a to obtain a0 C=a0 T_i+a1(T_j+T_k). Since a0−a1=(n−1)(nh+c)>0 and 2a1=c a0 by the cubic relation, all T_i equal T and C=(1+c)T, Y_{a|i}(A)=T(XA)=T(AX). Since these identities hold for every A∈B(H), the matrix T is positive and commutes with every X, and Y_{a|i}=TX. Also 3Tr(T)=1, so L=ran T=ran C is nonzero and reduces all projections.

On L, T is strictly positive. The contact condition Tr(Y(XQX−I/n)^2)=0 implies Tr(T (XQX−X/n)^2)=0 and hence XQX=X/n on L. All pairs satisfy it. For a selected triple S=X_i+X_j+X_k, Ψ_s(A)=Tr(T((1+c)I−S)A). The equality Ψ_s(f_i* A)=0 for all A implies ((1+c)I−S)f_i*=0 on L (T commutes with the generators and is invertible on L). Writing X=X_i, U=X_j+X_k, R=X_jX_k+X_kX_j, pair MUM identities give U²=U+R, UR=R+U/n, XUX=2X/n. Multiplying the annihilation identity by X on the left gives
0=X(cI−U)(hI+cU+R)X
 =X(chI−cU−R)X
 =(ch−2c/n)X−XRX
 =2X/n²−XRX,
where h=c²−1/n and the cubic relation gives the last identity. Thus L carries literal algebraic 3-UM relations and is nonzero. All identities hold for every optimal dual, not just a chosen one.

## POVMs and sufficiency

For arbitrary POVMs A, take a simultaneous Naimark dilation with common isometry V and PVMs P such that A_{a|i}=V*P_{a|i}V. Lift an optimal physical dual by C'=VCV*, Y'=VYV*. The dual positivity and normalization hold on the dilation space and the objective remains η. The universal lower certificate there gives equality, so the projective result applies. Crucially the reducing space is L'=ran C'=V ran C⊆VH, not an arbitrary block in the dilation. Its inverse image L=V*L' reduces all A and V restricts to a unitary intertwiner from A|L to P|L'. This is exactly the desired actual PVM 3-UM block.

Conversely if A has such a block, compressing any feasible parent to it gives η^g(A)≤η^g(A|L). The prior Designolle–Farkas selected-sum bound Eq.16 for 3-UMs gives η^g(A|L)≤η; our universal lower gives equality. This proves both directions.

Since all PVM outcome ranks on a 3-UM block are equal r by the two-sided pair MUM identities, and the rank-one n≥3 case is excluded by the original Designolle–Farkas theorem, an attaining block has dimension nr≥2n. Every fixed smaller dimension has strict gap by compactness/continuity; no unrestricted dimension-independent gap follows solely from this rank threshold. Where actual 3-UMs are known, the physical bound is attained and the theorem classifies all finite-dimensional minimizers.

## Infinite-dimensional conditional rigidity

For a sequence of physical triples with visibility approaching η, their normalized dual functionals on the universal C*-free product have uniformly bounded norms. Pass to a common weak-* limit as in main proof §6. The exact certificate and positive limits imply exactly the same uniform contact and summation identities on this algebra, giving a nonzero tracial T. Its tracial GNS kernel is two-sided, so all pair and triple identities above hold literally on the resulting nonzero unital C*-representation. Thus nonexistence of a tracial 3-UM implies a strict dimension-independent physical gap. This resumes the n=3 argument with no extra assertion of nonexistence for n≥5. No blanket equivalence between an arbitrary infinite-dimensional representation and approximability by finite-dimensional matrices is claimed.

Independent mathematical audit verified exact congruence invertibility, all contact identities and common Naimark pullback, including the conditional tracial limiting argument. Untouched checker EXIT0.
