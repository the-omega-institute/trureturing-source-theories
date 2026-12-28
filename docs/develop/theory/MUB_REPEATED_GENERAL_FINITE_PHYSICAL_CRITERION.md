# Complete finite physical feasibility criterion for the full-support repeated-row common-Kramers chart

<a id="generic-v1"></a>

## Scope and suppliers

Use the physical common-fixed-S dimension-six quaternion chart A=I3, B=F3, C=D_U F3, F3(i,j)=omega^(ij)/sqrt(3), omega=-1/2+I sqrt(3)/2. Actual orientations are unit imaginary quaternion lines specifying the two genuine complex rays in each quaternion column; the actual KramersBlochDeterminant.actual_bloch_balance_iff physical gate is n_left dot R_g n_right=0 for a normalized unit quaternion overlap. Current protected native dev 09eacdd0a1f71fb4433c4654e88138ad6296bfb5 and source dev 768cbe1b4f5b871c254a99a098ffca25afb9764d inspected; actual Bloch supplier blob 52647b23aa8cebf38869936ca1bbccb68e02e0b9. Relevant prior complete results: balanced-spectrum constructive sufficiency #1522, singleton-support physical classification #1526, exact intrinsic three-anchor imbalance and existential clock-bearing iff #1532, repeated-row balanced-component exclusion #1533. Books main 811d619737c42b837f1c6dd2ba9a6da68d7efe02 also inspected. We now give an exact necessary-and-sufficient finite algebraic criterion for physical feasibility of the entire full-support repeated-row abstract chart, including all orientation degeneracies. If an anchor imbalance vanishes the previous construction directly applies; otherwise the criterion removes every continuous orientation unknown by at most four conic intersection points, two signs per point, and simple finite subspace/quadratic tests. We apply it to a second explicit three-anchor-unbalanced point, yielding an actual physical exclusion and open relative neighborhood. This is a complete algorithmic iff on the repeated-row chart, not a closed-form exclusion of all three-anchor-unbalanced triples or a quartet result.

## 1. Exact repeated row parameters and three intrinsic imbalance curves

By cyclic common row shift and tracked complex left/right phases, normalize the equal rows U0=U1=q=alpha+beta J with alpha,beta positive reals and alpha²+beta²=1. The remaining row is
 r=U2=(-alpha/2+I A)+(-beta/2+I B)J, A,B real, A²+B²=3/4.
Necessity and sufficiency for abstract quaternion Fourier-flatness follow from zero scalar cyclic autocorrelations and row units: each component of (q,q,r) has nonzero repeated value, so its correlation fixes the real part of the distinct value to minus one-half the repeated value. The row normalization gives the circle constraint. Every component is fully supported, because all displayed real parts nonzero. Write Delta=alpha²-beta², T=A²-B². The scalar Fourier fraction a=(9alpha²/4+A²)/3, so its imbalance mu_A=|9Delta/4+T|/6. Using the exact H,H* dephase/rebase formula of #1532 and expanding (symbolic replay checks both complete formulas),
 mu_B=|A alpha³-B beta³|/sqrt(3),
 mu_C=|A alpha³+B beta³|/sqrt(3).
These are intrinsic to the anchor, not dependent on quaternion row/column phase choices. In particular min(mu_A,mu_B,mu_C)=0 iff at least one of the three explicitly displayed real algebraic equations holds. For this entire locus actual physical feasibility is immediate from #1532: choose an anchor with balanced scalar profile and apply the actual balanced-spectrum physical orientation construction of #1522, then rebase back with all actual complex ray representatives preserved. No assertion that every orientation on those configurations has a clock.

The remaining case in this theorem is all three mu nonzero. In particular every anchor spectrum is unequal and strictly interior for a feasible actual triple: pure spectral endpoints are already excluded by the common-complex-subfield theorem (all abstract frames in the same complex subfield, up to the pure J factor). The repeated support pattern persists under anchor rebase, as below. A feasible repeated row at any rebase cannot lose one component: this would either be a pure endpoint or the singleton-support chart; the latter physical classification of #1526 and its balanced rebase in #1532 force some anchor mu=0. Thus every rebased repeated row in the all-three-mu-nonzero physical case has both components nonzero.

## 2. Exclusion of all axial/transverse degeneracies for the all-three-mu-nonzero case

By the repeated-row collinearity argument of #1533, the actual A0,A1 orientations coincide projectively. For clarity, at B-C p=j=0 the normalized quaternion overlap g00=(2q+r)/sqrt(3) satisfies Re(g00 q*)=sqrt(3)/2. If A0,A1 independent, the AB and AC zero gates force C0 line R_(q*) B0, and BC would require B0 dot R_(g00 q*) B0=0 up to sign, impossible since for any unit n, n dot R_h n=2Re(h)^2-1+2(n dot Im h)^2>=1/2 here. Choose a common unit orientation n for A0,A1, and let n'=R_(q*)n, m=A2.

As in #1533, use cross-normal necessary vectors b_p=n cross R_(omega^-p)n, c_j=n' cross R_(omega^-j)n', p,j=1,2. The four BC polynomials L_pj=b_p dot R_(g_pj)c_j vanish in any actual solution, even if a cross vector vanishes. Here
 g_pj=(alpha_plus if j=p else omega^(2(j-p)) alpha_minus)
       +(beta_plus if p+j=0 else omega^(-2(p+j)) beta_minus)J,
 alpha_plus=(sqrt(3)/2)alpha+I A/sqrt(3), alpha_minus=-(sqrt(3)/2)alpha+I A/sqrt(3), with corresponding beta expressions. These are literal exact Fourier overlaps.

### Plane condition

Represent n=(alpha X+beta Z,Y,-beta X+alpha Z), n'=(alpha X-beta Z,Y,beta X+alpha Z), in the I,J,K axes. These are related by R_(q*). If Y=0, put P0=X²+Z²=1, N0=alpha² Z²-beta² X² (product of the two transverse K-coordinates). Direct exact expansion yields
 L12-L11=-(N0/8)[C P0+L (X²-Z²)+M (2XZ)],
 C=18+9Delta²/2-6Delta T,
 L=(27Delta-20T)/2,
 M=16AB.
This homogeneous identity, with general P0, is checked symbolically in the replay; no orientation coordinate division. C>0 because |Delta|<1, |T|<=3/4. Also
 C²-L²-M²=(9/4)[128-(1-Delta²)(3Delta-4T)^2]>0
 (the square inside is at most 36, so bracket at least 92). Since (X²-Z²)²+(2XZ)²=P0², the square bracket in the gate identity is strictly positive for P0>0. Thus N0=0, i.e. n or n' is axial I. This is true for arbitrary q with both components positive, not just the equal-component repeated q of #1533.

### Transverse directions

Suppose n' transverse, n'=(0,y,v), n=(2alpha beta v,y,Delta v). If v=0 then both n,n' on J; B1/2,C1/2 axial by their independent rotated transverse normals, and a BC axial pair forces a=b, contradiction. If y=0, the plane condition just proved forces n or n' axial. Since n' transverse, n axial requires Delta=0 (alpha beta>0), and #1533 excludes an unequal spectrum in this balanced-component repeated row case. Otherwise yv!=0. The exact gate sum identity becomes
 L11+L12=6alpha beta y v(y²+v²)(-A beta+B alpha).
Thus A beta=B alpha, or A=lambda alpha, B=lambda beta, lambda=±sqrt(3)/2 from the circle normalization. Substituting either sign, exact symbolic difference identity is
 L12-L11=-(3/2)Delta(y²+v²)[(1+4alpha² beta²)v²+y²].
It forces Delta=0, making A²=B² and a=b. Contradiction. Thus n' cannot be transverse in any actual unequal-spectrum repeated-row full-support solution. Swapping B,C re-expresses the same physical chart by common left D_U*, A orientations transported, U_i replaced by U_i*, with repeated row normalized by complex phases; the roles of n and n' swap (up to complex axial rotations). Therefore n cannot be transverse either. All the displayed restricted polynomial identities are exact coefficient comparisons in the replay, including both lambda signs.

### Axial directions under the all-three-mu-nonzero hypothesis

If n axial and m=A2 axial, all A actual orientations are I lines, so the AB physical clock criterion (ordered with B fixed and A target) gives an actual common-S clock-bearing pair. By #1532 some anchor imbalance then vanishes, contrary to hypothesis.

If n axial and m not axial, AB forces every B_p transverse and the nonzero transverse projection of A2 uniquely gives B_p line R_(omega^p)b for a fixed transverse b (row2 rotation omega^-2p=omega^p). Rebase at old B. Its normalized B-C overlaps H satisfy H_(p,0)=omega^p h for p=1,2 with h=(r-q)/sqrt(3), because the two repeated rows are q and the distinct row r. The dephase/rebase of #1532 uses l_p=H_(p,0)*, common k conjugating its cubic unit to omega; the new third row units are U'_p=k l_p=k h* omega^-p on p=1,2. Right row modulation omega^p (cyclic column shift of that third Fourier frame) makes these repeated rows both q_B=k h*. The actual old B orientations are transported by R_(k l_p), so their common repeated direction is n_B=R_(k h*)b; its counterpart R_(q_B*) n_B=b is transverse. Moving p1,p2 to indices0,1 is a cyclic row shift with complex column phases. Normalizing q_B by left/right constant complex phases only rotates this counterpart by a complex axial rotation, preserving transversality. By the prior paragraph, this rebased repeated row must have both components nonzero under the all-three-mu-nonzero assumption. The general unequal repeated-row transverse exclusion now forces the B-anchor spectrum balanced. Contradiction.

If n' axial, swap B,C and use the same reasoning, forcing the C-anchor imbalance zero (or existence of an actual clock directly). Hence in every feasible all-three-mu-nonzero repeated-row solution n,n' are mixed (neither axial nor transverse), and the plane condition gives Y!=0. These deductions treat all exceptional cross-normal ranks needed in the genuinely three-anchor-unbalanced case.

## 3. Actual order-two block decomposition and pure imaginary repeated overlaps

Because n and n' are not axial, b_1,b_2,c_1,c_2 above never vanish. Their line relations are B2=R_omega B1 and C2=R_omega C1 projectively, as R_omega(n cross R_(omega^-1)n)=(R_omega n) cross n=-(n cross R_omega n). Let the common quaternion unitary involution swap the two repeated A rows0,1 and fix row2. On B Fourier quaternion columns, it swaps F1 and F2 omega, and fixes F0; on C it acts the same way because D_U commutes with the row swap. The actual orientation relation just proved permits choosing the actual right representatives in swapped pairs identically after the displayed omega factor (independent complex phases and ray-pair swaps may be absorbed). Thus the involution preserves actual complex rays in all three bases. The + sector has quaternion dimension2, the - sector dimension1.

For each basis X, let s_X and w_X be the symmetric and antisymmetric quaternion unit columns formed as (v+Pv)/sqrt(2),(v-Pv)/sqrt(2) from its swapped pair, and f_X the fixed quaternion column. The same actual right representative occurs in the two orbit combinations, so symmetric and antisymmetric orientations are retained together. For A the minus line frame is (e0-e1)/sqrt(2). For B relative to this reference it is right t0=(1-omega)/sqrt(3)=I omega², and for C right q t0. Change the symmetric/antisymmetric right frame representatives of B by t0*, of C by (q t0)*, so their minus quaternion frames all equal A's minus frame. This is actual frame bookkeeping; multiply the physical representatives by the inverse right factor. Denote the resulting orientations in the common minus quaternion coordinate by n_A,n_B,n_C. In particular n_A=n. The physical orbit columns are (s_X+w)/sqrt(2) and (s_X-w)/sqrt(2) with the same genuine ray representative of orientation n_X, and the fixed column has independent actual orientation m_X.

Direct inner products of the new plus symmetric quaternion lines give
 sqrt(3)<s_A,s_B>=P=I,
 sqrt(3)<s_A,s_C>=Q=R_q I,
 sqrt(3)<s_B,s_C>=R=(1/sqrt(3)) I(q+2r)(-I)q*.
All P,Q,R are unit imaginary quaternions in the same real plane Pi=span(I,K). Indeed q has two real components, q+2r=2I(A+B J), and the displayed product has real component zero and J coordinate zero, with norm1. For a quick direct derivation A-B symmetric overlap before frame change is (1+omega)/sqrt(3), minus t0, hence normalized relative plus overlap I. For B-C symmetric overlap before right changes is conj(omega²)(q+2r)omega²/3 (the symmetric plus row weights are 1/6,1/6,2/3), and its minus-frame conjugations yield R. The replay independently checks the actual quaternion column expressions on exact parameter panels.

For any two bases X,Y, put p=P,Q,R for their symmetric overlap axis in the common minus coordinate. Let r_X,r_Y be unit genuine ray representatives of repeated orientations n_X,n_Y in that coordinate. Relative minus quaternion h=r_X* r_Y, relative normalized plus quaternion g=r_X* p r_Y. The original swapped-pair relative complex block entries are those of Q(h ± g/sqrt(3))/2 (the overall sign of h is immaterial), where Q(alpha+beta J)=[[alpha,beta],[-conj(beta),conj(alpha)]]. All repeated-ray squared overlap gates 1/6 are equivalent to
 |alpha(h)|²+|alpha(g)|²/3=2/3 and Re(alpha(g) conj(alpha(h)))=0,
 with the beta identities then automatic from quaternion norm and Re(h*g)=Re(p)=0. For any p unit imaginary, R_p is rotation by pi, so the axial component formulas give exactly
 n_X dot n_Y+(p dot n_X)(p dot n_Y)=0.
For the cross-real identity consider r_X* exp(t p) r_Y=h cos t+g sin t. Differentiating its alpha squared modulus at t=0, equivalently differentiating (1+n_X dot R_exp(tp)n_Y)/2, gives 2 Re(alpha(g)conj(alpha(h)))= n_X dot(p cross n_Y). Thus the second equation is
 det(n_X,p,n_Y)=0.
This is exact physical gate equivalence for the orbit block, not just necessary; by elementary polarization both signs and both quaternion components have the required squared modulus. The homogeneous versions hold for arbitrary nonzero projective representatives.

## 4. Mixed orientations reduce to at most eight exact real candidates

n_A is outside Pi by Section 2. Its projections on P and Q are nonzero, since n and n' not transverse, and both not axial. The determinant equation for AB puts n_B in span(n_A,P). If n_B were in Pi, then n_B would be parallel P (as n_A outside Pi), and the weighted dot equation would force n_A dot P=0, contradiction. Similarly n_C outside Pi. Therefore normalize each projective repeated orientation to the unique representative with J coordinate 1, and write n_X=(u_X,1) with planar coordinate u_X in Pi. (Coordinate notation means the Pi components and one J component, irrespective of axis order.) The exact equations in Section 3 become
 u_Y-u_X parallel p,
 1+u_X dot u_Y+(p dot u_X)(p dot u_Y)=0.
No edge difference can vanish since 1+|u|²+(p dot u)²>0. The P,Q lines are distinct as alpha beta>0. If R parallel either P or Q, the three nonzero edge differences cannot close a triangle (the other distinct line would have zero edge), so reject immediately. Otherwise all three unit axis lines are distinct. Choose the oriented plane determinant [.,.], e=[Q,R]P and d=[P,R]Q. Then e,d,d-e nonzero and parallel respectively P,Q,R, by the planar linear dependence identity. Every closed triangle of the indicated edges is a common nonzero scale times this fixed shape plus translation. Hence write
 u_A=h v, u_B=h(v+e), u_C=h(v+d), h real nonzero, v planar.
For v_A=v, v_B=v+e, v_C=v+d define quadratic polynomials
 K_XY(v)=v_X dot v_Y+(p_XY dot v_X)(p_XY dot v_Y).
The repeated orbit block is feasible exactly when
 K_AB-K_AC=0, K_AB-K_BC=0, K_AB<0,
 and h=±1/sqrt(-K_AB). Here the repeated-block equations are equivalent in both directions, with no discarded sign.

The two displayed equations are two conics with at most four complex intersection points. Proof of finite bound: their leading homogeneous polynomials are (P dot v)^2-(Q dot v)^2 and (P dot v)^2-(R dot v)^2, independent of the translations e,d. These factor into the linear forms with vectors P±Q and P±R. None of these linear factors is common: a proportional pair would mean the line through the unit vector P and the distinct unit vector ±Q also contains the distinct unit vector ±R, impossible because a line meets the unit circle in at most two points, with neither ±Q nor ±R equal P since axes lines distinct. This excludes all choices of signs and tangent degeneracy. The same holds over C because the factors have nonzero real coefficient vectors, and complex proportionality of real vectors implies real proportionality. Any common positive-degree factor of the conics would have a nonconstant leading factor common to both leading forms, contradiction. Thus by the elementary degree-two intersection bound (Bezout) they have at most four complex affine intersection points (including multiplicity bound), even if either conic splits into lines or some points lie at infinity. For each real point satisfying K_AB<0 the two h signs give at most two repeated orientation triples. Consequently at most eight exact real candidates in total, and none if the conic/inequality test fails. No continuous repeated orientation variables remain.

## 5. All remaining fixed ray gates: complete finite rank and quadratic test

For each repeated orientation candidate, the fixed quaternion lines in the + sector give three remaining projective orientation variables m_A,m_B,m_C; we now eliminate them exactly, including every rank degeneracy.

Choose a common quaternion orthonormal coordinate in + sector with s_A=e1 and a fixed-line representative f_A=e2; adjust the right frame representative of f_A so that the second coordinate of s_B is the positive real sqrt(2/3) (carry its actual orientation accordingly). The normalized symmetric overlap formulas imply
 s_A=e1, f_A=e2,
 s_B=(P/sqrt(3),sqrt(2/3)), f_B=(sqrt(2/3),P/sqrt(3)),
 s_C=(Q/sqrt(3),sqrt(2/3)V), f_C=(sqrt(2/3),VQ/sqrt(3)),
 where V=(sqrt(3)R+PQ)/2 is unit. Indeed the s_B-s_C inner product determines the second component, and since axes coplanar Re(R* P Q)=0, V unit. The f_B,f_C are the actual fixed quaternion lines because they are unique orthogonal complements of s_B,s_C in the + sector, and any choice of their frame representatives can be compensated in their physical orientations. Define unit quaternions
 W=(sqrt(3)Q-PR)/2, Z=(sqrt(3)P+QR)/2, M=(sqrt(3)-PRQ)/2.
Direct products of the six two-coordinate columns give all normalized fixed-symmetric overlaps: f_A-s_B is identity, f_A-s_C is V, f_B-s_A identity, f_B-s_C W, f_C-s_A identity, f_C-s_B Z; each unnormalized quaternion overlap has norm sqrt(2/3). The normalized fixed-fixed overlaps are P (A,B), VQ (A,C), M (B,C), each unnormalized norm 1/sqrt(3). These unit statements and the product formulas are replayed exactly; M is unit because PRQ is pure imaginary for coplanar unit axes. The physical fixed vs original orbit ray overlap has additional factor 1/sqrt(2), so balance is exactly the same quaternion Bloch gate as for any 1/sqrt(3) normalized overlap. Thus full physical feasibility of the fixed directions requires and is equivalent to
 m_A in S_A=span(n_B,R_V n_C)^perp,
 m_B in S_B=span(n_A,R_W n_C)^perp,
 m_C in S_C=span(n_A,R_Z n_B)^perp,
 and
 m_A dot R_P m_B=0, m_A dot R_(VQ) m_C=0, m_B dot R_M m_C=0.
Each real S has dimension one or two, since both defining vectors nonzero. The following exhausts all finite cases:

* If any S has dimension one, choose its unique projective line and intersect each of the remaining S spaces with the perpendicular to its transported known line via the corresponding required rotation (use inverse rotation if reversing the edge). If either intersection zero, reject. Otherwise if both intersections lines test their required final dot exactly. If at least one intersection is a plane, choose any nonzero vector in the other space, and a nonzero vector in that plane perpendicular to its transported image; this is always possible because a plane intersects a perpendicular hyperplane in dimension at least one. Hence feasible. This includes cases with more than one original S line.
* If all three S are planes, choose any nonzero planar normals N_A,N_B,N_C. The two edges from A impose candidate directions proportional to b(m_A)=N_B cross R_(P*)m_A and c(m_A)=N_C cross R_((VQ)*)m_A. A zero cross means the corresponding entire plane is available. If there is some nonzero m_A in S_A where either cross vanishes (test whether R_P N_B lies in S_A, or R_(VQ) N_C lies in S_A), then feasible: the other intersection is always nonzero, and choose its vector and a perpendicular vector in the free plane as above.
* Otherwise both cross vectors are nonzero for every nonzero m_A. The remaining gate is the real homogeneous binary quadratic b(m_A) dot R_M c(m_A)=0 on S_A. In any real basis of that plane write it as A0 x²+2 B0 xy+C0 y². A nonzero real projective zero exists iff A0 C0-B0²<=0: for a symmetric 2x2 matrix definite iff positive determinant, otherwise it is indefinite or has a nonzero kernel; this includes identically zero and linear/semidefinite cases. Equivalently the ordinary discriminant criterion together with the possible projective infinity point. The sign of determinant is independent of the real basis by congruence. If the determinant criterion passes, choose such m_A and use the nonzero cross vectors for m_B,m_C, otherwise reject.

Everything is projective, so normalize each chosen nonzero line only at the end. This is an exact finite rank/quadratic decision for every remaining fixed orientation case; no continuous optimization or approximate solver is required.

Conversely any candidate passing Sections 4 and 5 gives all genuine physical ray axes in the plus/minus coordinate model. Choose a unit quaternion representative carrying I to each orientation line (the usual quaternion rotation, or 1-nI normalized when n!=-I and J otherwise). For each basis, use the same representative for its symmetric and minus line and their (s+w)/sqrt(2),(s-w)/sqrt(2) orbit columns, and use the chosen independent representative for its fixed line. The quaternion frames are orthonormal by the + and - sector construction. Their literal complex Q matrices are unitary, and the repeated, fixed-orbit, fixed-fixed gates just proved give every actual pairwise squared complex magnitude 1/6. Reversing the tracked common quaternion unitary and rephasing/permuting orbit frame representatives recovers actual physical bases for the original abstract frame lines. No arbitrary mixing of actual rays is assumed in this inverse construction. Thus the criterion for all-three-mu-nonzero is IF AND ONLY IF: at least one of the at most eight conic candidates passes the fixed rank/quadratic conditions. Together with the direct balanced-anchor sufficiency in Section 1, this classifies physical feasibility algorithmically on the full-support repeated-row chart, not by a closed-form scalar feasibility locus.

## 6. Complete mixed finite test on a second exact all-three-unbalanced point

Take alpha=sqrt(3)/2,beta=1/2, A=0,B=-sqrt(3)/2. The full-support abstract row model has all intrinsic mu=1/16 by Section 1. Its pure axes in the I,K plane are
 P=(1,0), Q=(1/2,-sqrt(3)/2), R=(1/2,sqrt(3)/2).
Choose the shape e=P,d=Q, since d-e=-R, an allowed nonzero rescaling of the shape above. Write v=(x,z). The common function K_AB=2x²+2x+z². The two conic differences, multiplied by 4, are
 3x²+2sqrt(3)xz+4x-3z²+4sqrt(3)z,
 3x²-2sqrt(3)xz+2x-3z²+2sqrt(3)z-1.
Their difference factors as (2x+1)(2sqrt(3)z+1). Substituting either factor zero gives exactly the four points
 (-3/2,-sqrt(3)/6), (-1/2,sqrt(3)/6), (-1/2,5sqrt(3)/6), (1/2,-sqrt(3)/6).
At only the second point K<0 (K=-5/12; the other three have 19/12), so there are exactly two mixed repeated-block candidates h=±sqrt(12/5). In both candidates the three fixed cross normals
 n_B cross R_V n_C, n_A cross R_W n_C, n_A cross R_Z n_B
 have squared norms exactly 243/100. Thus all fixed spaces are lines. Their three fixed gate dot products using these raw representatives are respectively -243/100,+243/100,-243/100 for both signs of h, verified by exact quaternion arithmetic in the replay. They cannot vanish after normalization or sign changes. By the all-degeneracy analysis and complete finite iff, this second fully supported all-three-unbalanced point is physically infeasible. Its repeated component masses are unequal (alpha²=3/4), so it lies beyond the equal-component repeated-row slice no-go of #1533. Physical infeasibility persists in a relative open neighborhood in the full admissible abstract chart by compactness of the nine genuine orientation spheres and continuity of all physical gates, exactly as in #1533. Shrink to retain full support and strictly positive three imbalances by continuity of their exact rebase formulas. No explicit radius is asserted.

## Evidence and frontier

The exact replay verifies general intrinsic spectral identities, in-plane and transverse symbolic polynomial formulas, 16 exact repeated parameter panels and all normalized plus/minus overlap identities, repeated physical component/cross identities on exact raw representatives, all four equilateral conic points and both exact candidate failures, binary quadratic determinant/discriminant cases, and literal complex Gram and relative overlaps for a feasible balanced endpoint reconstructed by the involution orbit model. Author and independent mathematical proof/replay review accompany this theorem.

The finite criterion is now exact for all full-support repeated-row parameters; in particular it can decide any exactly specified algebraic parameters without an orientation search. We have not established that its mixed candidates always fail for every all-three-unbalanced point; a universal simple locus such as min(mu)=0 remains unproved. Nor is the general non-repeated all-support chart classified.

## 追加锚（本行以下为增补区）
