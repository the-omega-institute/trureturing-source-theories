# Exact triangle obstruction for H2 mismatch (0,0,6): opposite shift and chirp rigidity

<a id="generic-v1"></a>

This completes the other two-coherent-vertices noncoherent triangle pattern, following the exact (0,0,4) no-four theorem. Every actual complex MU triangle with specified H2 partitions, equal induced matchings at two vertices and an alternating six-cycle mismatch at the third, contains a Fourier-equivalent physical pair; by established Jaming et al. arXiv:0902.0882 Theorem1.4 it cannot have any fourth complex MUB. As before, there is no claim that arbitrary triangles or quartets possess such H2 partitions; other mismatch patterns and the remaining synchronized chart are not solved.

We use established Karlsson arXiv:1003.4177, the actual library #1477/#1482, #1488 ratio collision lemma, #1573 axial pair Fourier equivalence, #1578 physical H2 determinant/antiunitary synchronization, #1579 one-sided mismatch, and the (0,0,4) composition proof. No disputed count of H2 minors is used.

## 1. Actual shift model from the three antiunitary products

If a specified H2 partition is the scalar Karlsson branch, the pair is Fourier-equivalent by #1578. Otherwise let S_AB,S_BC,S_CA be the actual skew antiunitaries for three H2 links. At A,B the induced ray matchings coincide, while at C they differ by an alternating hexagon. As in #1579 and the (0,0,4) proof define
  D_A=S_CA S_AB^{-1}, D_B=S_AB S_BC^{-1}, D_C=S_BC S_CA^{-1},
so D_A D_B D_C=Id. D_A,D_B are scalar on each of their three actual ray packets; D_C is monomial with two three-cycles on actual C rays. S_BC and S_CA each interchange these two cycle spaces, and conjugate D_C to D_C^{-1}. Since they are antiunitary, the cycle cube phases coincide by the same argument as #1579. Thus its eigenvalues are a common scalar times each of the three distinct cubic roots, each twice. If D_A or D_B is scalar, the other two antiunitaries on an appropriate link produce a one-sided matching mismatch, forcing Fourier by #1579. Exclude those cases below.

Use actual S_AB quaternion Fourier packet coordinates (bookkeeping with all physical ray orientations retained). A=Id, B=Q(F), F_ij=omega^(ij)/sqrt(3). The two spin blocks of D_C^{-1}=D_A D_B are M=D_a F D_b F* and M'=D_a conjugate(F) D_b F^T=D_a M^T D_a^{-1}, with a_i,b_p unit packet scalar phases. They have identical spectrum, each one of the three distinct cubic roots times a scalar. In particular
  0=tr(M)=(sum_i a_i)(sum_p b_p)/3.
Interchange A and B, if necessary (reverses the directed products up to inversion/conjugation, but preserves the zero trace, scalar packet status, and mismatch pattern). We may assume sum a_i=0. Three unit complex phases summing zero form an equilateral triple. By global antiunitary phases and cyclic/reversing relabelings of the Fourier packet indices, normalize a_i=omega^i and product_p b_p=1. Independent global rescalings of D_A,D_B are achieved by global phases of the three S operators; D_C is adjusted by the inverse product, preserving its actual ray action. The pair Fourier gauges from permutations only transport actual ray coordinates.

In B spin coordinates D_A acts on the plus sequence by shift v_p->v_(p-1) and on minus by v_p->v_(p+1), by direct Fourier multiplication. Thus D_C=D_B^{-1}D_A^{-1} acts by b_p^{-1} times the opposite two shifts. Choose unit phases l_0=1,l_(p+1)=b_p l_p (consistent modulo three). Put L_p=diag(l_p,conj(l_(p+1))) as a change of B packet coordinate frame. Then D_C acts in the new plus coordinates as the pure shift v_p->v_(p+1), and in the minus as v_p->v_(p-1). Also S_BC=D_B^{-1}S_AB is canonical skew conjugation in these new frames: its upper coefficient transforms to l_p^{-1} b_p^{-1} l_(p+1)=1, and the lower similarly, with the usual skew sign. This is a literal coordinate change (with actual B physical rays retained), not an operation mixing any actual rays. Since the L_p are diagonal, axial/transverse status of B orientations is preserved.

On C choose a seed ray c_0 in one D_C orbit, take c_j=D_C^j c_0, and f_j=-S_BC c_j in the other orbit. These six representatives are precisely the actual rays up to individual phases and order. The quaternion blocks of their relative B-C frame in the new B packet coordinates are
    h_pj=Q(alpha_(p+j)+beta_(p-j) J),
where the first actual column has plus component alpha_(p+j), minus component -conj(beta_(p-j)); the second is the negative skew-conjugate partner. Here Q(alpha+beta J)=[[alpha,beta],[-conj(beta),conj(alpha)]]. MU of c_j to the actual two B rays in each packet gives its packet squared projection 1/3. Since (p,j)->(p+j,p-j) is bijective modulo three, this implies
    |alpha_k|²=A/3, |beta_k|²=B/3, A+B=1, A,B>=0
with both component mass profiles constant. Quaternionic unitarity of h implies, when both positive and alpha_k=sqrt(A/3) x_k, beta_k=sqrt(B/3) y_k with unit phases x,y,
    A R_x+B R_y=0, R_x=sum_k x_(k+1) conj(x_k), R_y similarly.
Indeed in the grouped-spin matrix the plus block uses reverse-circulant x_(p+j), the minus cross block circulant y_(p-j); for row difference1 both autocorrelations use forward ratios, yielding exactly the weighted equation. The cross-spin unitarity equations are not needed for the necessity proof.

## 2. Endpoint, balanced and sparse cases excluded

Assume all three actual pairs are non-Fourier. In particular the AB pair has no axial orientation and at most one transverse orientation on either side by #1573. These properties for B apply also in the new B frame since L_p are diagonal. In the normalized B-C block the Bloch direction of the projected actual first C ray, before the positive normalization factor, has axial coordinate delta=A-B and transverse coordinate -2 I sqrt(AB) x_(p+j)y_(p-j). Each actual B direction is perpendicular to these three directions as j varies. The formula follows directly from quaternion action h I h*: its transverse coordinate is -2 I alpha beta and its axial coordinate |alpha|²-|beta|², times the common scale3. It is the actual ray gate, not an assumption on abstract C orientations.

At an endpoint A=0 or B=0, those directions are all axial, so every B orientation is transverse, contradicting AB's no-Fourier status. Now A,B>0. If A=B, the directions are all transverse. For any B nonaxial line to be perpendicular to them, their three complex phases must be collinear (differ by signs). Define forward unit ratios X_k=x_(k+1)/x_k,Y_k=y_(k+1)/y_k, with products1. Adjacent phase ratio at (p,j) is X_(p+j)/Y_(p-j-1). Because the two indices range independently, collinearity for every p forces X_k/Y_l in {±1} for every k,l. Thus X_k=kappa epsilon_k,Y_l=kappa eta_l with common unit kappa and signs, and product epsilon=product eta. The two sums of three signs have the same sign-product parity and cannot be negatives of one another (possible sums are 3,-1 for product+1 and 1,-3 for product-1). Yet A=B in the trace equation would require those sums opposite. Contradiction. This balanced case includes any possible transverse B direction.

Now delta≠0. Three distinct points on a circle in a transverse plane at nonzero height delta span R³, so a nonzero perpendicular B line requires at least one equality of transverse phases for every p. In ratios, for each p there is k,l with k+l=2p-1, X_k=Y_l. Set Y'_m=Y_(-m). Then for every offset d there is equality X_k=Y'_(k+d). The actual ratio collision lemma #1488 applies: either one ratio sequence is constant cubic root and the other contains that value, or neither constant and Y'_m=X_(s-m), equivalently Y_l=X_(s+l). We handle sparse ratio-constant cases completely before the generic one.

If both X,Y constant, the coverage condition requires the same constant, and the weighted trace relation is impossible. Suppose exactly one constant, for example X_k=kappa. Then x_k=x_0 kappa^k and R_x=3 kappa. Weighted trace gives R_y≠0 and Y is nonconstant. The length-three Fourier spectrum of the ratio sequence Y is everywhere nonzero. Indeed if one Fourier coefficient of a unit complex triple vanishes, its corresponding rotated terms are an equilateral triple, and the sequence is a unit scalar times a linear cubic character (any permutation of three roots is affine on Z3). For nonconstant such a character the mean vanishes, contradicting R_y≠0. A constant character would contradict nonconstant Y.

Express the actual first C orbit projections into A spin coordinates. In the original A coordinates the B frame is Q(F), with the diagonal frame changes L_p already specified. Thus the plus amplitude at row i for ray c_j is
   P_ij = sqrt(A)/3 sum_p l_p x_(p+j) omega^(ip);
and the conjugate of its minus spin amplitude is
   conj(N_ij) = -sqrt(B)/3 omega^(-i) sum_q l_q y_(q-j-1) omega^(iq).
The second equality uses the change q=p+1 and the exact minus block conj(l_(p+1)); notably the negative sign comes from Q's first column. Their squared moduli must sum to 1/3 for every i,j, as c_j is MU to both actual A rays in packet i. When x is geometric, |P_ij| is independent of j. Hence the three Fourier masses in q of l_q y_(q-j-1) are independent of j. By the scalar autocorrelation identity, their forward cyclic autocorrelation
   sum_q Lratio_q Y_(q-j-1), Lratio_q=l_(q+1)/l_q=b_q
is independent of j. Taking the three-point Fourier transform in j, or equivalently using the invertibility of cyclic convolution because all Fourier coefficients of Y are nonzero, shows that both nonzero-frequency coefficients of Lratio vanish. So b_q is constant, contrary to D_B nonscalar. If only Y is constant, |N_ij| is independent of j and the same argument applied to l_p x_(p+j) uses nonconstant X with R_x≠0 and forces b constant. All sparse cases are thereby excluded without assuming any linear orientation patterns or discarding exceptional relative phases.

## 3. Generic case gives exactly two matching scalar chirps

Now neither ratio array is constant. By the collision lemma in Section2, Y_l=X_(s+l) for a fixed s modulo three. Integration gives y_l=gamma x_(l+s), unit gamma. Then R_x=R_y, which with A+B=1 in the exact weighted trace equation forces R_x=R_y=0. By the unit scalar Fourier chirp fact (proved in the (0,0,4) theorem), the phase arrays can be written
    x_k=x_0 omega^(epsilon k²+r k),
    y_k=y_0 omega^(epsilon k²+s' k)
where epsilon in {±1}, r,s' modulo3, and x_0,y_0 unit phases. Their quadratic exponent is the same, not opposite, because the collision equalities here have fixed index sum rather than fixed index difference before reflection. Put Gamma=x_0 y_0.

In the spin amplitudes P,N of Section2, let u_k=l_k x_k. Since y is a shifted scalar multiple of x, the magnitudes of the two sums there are proportional to the scalar Fourier moduli of u at frequencies i+2 epsilon j and i+2 epsilon(-j-1+s), respectively. (The letter s here is the shift in y_l=gamma x_(l+s); it satisfies the corresponding relation between r,s'.) The two-frequency map (i,j) to these frequencies is bijective over Z3, because epsilon is nonzero and the determinant of [[1,2epsilon],[1,-2epsilon]] is -4epsilon nonzero modulo3. Since both A,B>0, the exact packet mass condition forces all three Fourier moduli of u equal. As each u_k is a unit phase, this makes u a scalar quadratic chirp with a nonzero quadratic coefficient. Therefore l=u/x is a common scalar times a cubic phase polynomial. By l_0=1 its common scalar can be taken one. Its quadratic coefficient cannot be zero: that would give b_p=l_(p+1)/l_p constant, already forbidden. And the sum of its quadratic coefficient and epsilon is nonzero (u is genuinely quadratic). Over Z3 these two conditions force l's quadratic coefficient to equal epsilon. We have proved the exact expression
    l_p=omega^(epsilon p²+t p), t modulo3.
There is no remaining arbitrary phase array, in particular b_p is now a linear nonconstant cubic character.

## 4. The physical AB and AC slope phases necessarily oppose

We compare actual slopes, not just quaternionic abstract frame data. Both A,B are positive and delta nonzero. In the new B packet frame the transverse unit phases of normalized projected C first rays at p are
   z_pj = -I Gamma omega^(2epsilon p²+(r+s')p+2epsilon j²+(r-s')j).
For each p, as j varies the nonconstant quadratic takes exactly two different cubic-root values. The third cubic root is missing. Each present root has real inner product -1/2 with the missing root. The two mixed direction vectors with nonzero axial delta are independent and their unique perpendicular line has a finite nonzero axial-normalized transverse slope
   q'_p = (delta/sqrt(AB)) (-I Gamma) omega^(2epsilon p²+(r+s')p+K)
for a constant exponent K depending only on epsilon,r-s' (the missing phase of the j-dependent quadratic). Explicitly the gate is delta+2sqrt(AB) Re(q'_p conj(z_pj))=0; the proposed missing-root slope satisfies it, and independence proves uniqueness. It includes no division by a vanishing B axial component because the unique perpendicular has axial coordinate 1. The actual B orientation in the original common-S_AB packet coordinates is conjugated by L_p, multiplying its slope by l_p l_(p+1). Consequently
   q_p = (delta/sqrt(AB)) (-I Gamma) omega^(epsilon p²+u p+v)
for some residues u,v, since the sum of quadratic coefficients 2epsilon+2epsilon=epsilon modulo3.

The AB relative spin block has entry ratio omega^(2 i p). Thus each A physical orientation must be perpendicular to the transported B directions. The three mixed B slopes have equal magnitude and their transverse phase factors q_p omega^(2ip) have the two distinct values of a genuine quadratic chirp. They are noncollinear, so a transverse A line is impossible; pure axial is also impossible. Writing p_i for A's axial-normalized slope, the actual AB gate is
   Re(p_i conj(q_p) omega^(i p))=-1.
For the two phase values at each i, the real products with the missing root are -1/2; hence solving these two independent real equations yields
   p_i=(2 sqrt(AB)/delta) (-I Gamma) omega^(g_i)
for some g_i modulo3. This sign and magnitude statement follows also by letting Q=(delta/sqrt(AB))(-I Gamma) and observing p_i times conj(Q) must be twice a cubic root. In particular no A orientation has a missing axial coordinate.

Now evaluate the A projections of actual c_j from Section2, using the exact three arrays from Section3. The two spin components are P_ij and N_ij, and with their chosen phases the relevant transverse complex component of their Bloch direction is 2 I P_ij conj(N_ij). Completing the squares in the scalar Fourier sums gives G_(2epsilon)=sum_p omega^(2epsilon p²)=-epsilon I sqrt(3), so its square is -3. In detail,
  P_ij = sqrt(A) x_0 G_(2epsilon)/3 *
     omega^(epsilon j²+r j+epsilon(t+r+i+2epsilon j)^2),
  conj(N_ij) = -sqrt(B) y_0 G_(2epsilon)/3 *
     omega^(-i+epsilon(j+1)^2-s'(j+1)+epsilon(t+s'+i-2epsilon(j+1))^2).
All exponents are in Z3. Thus their product is positive sqrt(AB)/3 times Gamma and a cubic root, because the initial negative sign and G_(2epsilon)^2=-3 cancel. Also |P_ij|²=A/3, |N_ij|²=B/3. The transverse unit phase for the normalized projected A direction is therefore +I Gamma times a cubic root (opposite to the factor -I Gamma on B). Its exponent as a polynomial in j has quadratic coefficient 4epsilon=epsilon modulo3, nonzero: the two explicit square terms contribute 2epsilon and the two external quadratics contribute 2epsilon. So for each i the phases again take exactly two distinct cubic-root values. The actual MU gates with A and delta≠0 determine the unique mixed A orientation slope
   p_i=(delta/sqrt(AB)) (+I Gamma) omega^(h_i)
for some h_i modulo3, using their missing-root phase just as above. This uses only first C orbit actual rays and no assumption on their other partner assignments to A. Comparing with the AB gate slope requires
   omega^(g_i-h_i) = -delta²/(2AB).
The right side is strictly negative real, whereas no cubic root of unity is negative real. Contradiction. In particular a possible equality of the slope magnitudes alone does not evade the phase obstruction.

**Conclusion.** Every actual H2 MU triangle with mismatch pattern (0,0,6) contains a Fourier-equivalent pair and cannot extend to any fourth complex MUB by the established Fourier exclusion. Together with the (0,0,4) theorem, no non-Fourier candidate triangle may have exactly one mismatched vertex. This is an actual analytic composition constraint for the finite matching partial correspondences, not a guarantee of global coherence for an arbitrary quartet: triangles where two or three vertices mismatch remain open.

## Evidence

The exact replay checks opposite-shift gauge identities for arbitrary unit packet phases satisfying product1, balanced sign parity controls, the ratio matching reflection convention, scalar sparse convolution rank, all generic cubic exponent signs and the actual spin projection Gauss products, the two-point missing-phase slopes and their negative-real contradiction. All controls use exact rational multiquadratic arithmetic and cube roots; the proof covers continuous phases, endpoints and transverse possibilities independently of these finite tests. No full native Lean result or unrestricted MUB6 claim is made.

## 追加锚（本行以下为增补区）
