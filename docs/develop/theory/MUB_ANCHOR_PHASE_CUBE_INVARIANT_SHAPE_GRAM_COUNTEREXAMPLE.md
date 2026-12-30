# Character-free actual cross-mass compatibility and a quaternionic shape/Gram obstruction

Continue the actual intrinsic shape classification and minimal-anchor Gram theorem beyond source #1873/#1874. The new result is an exact invariant eliminating the three relative cube-character branches of the literal three-row cross-mass compatibility determinant, and a rigorous shape quadruple for which *all* four individual face triples really exist and one coherent oriented moment table passes every one of its twelve row Gram positivity tests, yet NO actual quaternionic MU quartet has those four shapes (any coherent skew assignment and either allowed nonminimal face scale). This separates the full quaternionic compatibility condition from the existing local face/Gram necessary gates. It does not assert that every possible quartet is excluded or solve unrestricted complex MUB6. The preceding shape-only triple existence theorem and minimal-anchor Gram formula are explicit prerequisites.

## 1. Closed-form complete realization of a minimal-shape face

Let c=2^(1/3) be the minimal shape and a,b>c the two distinct larger shapes. Put r=(a−c)/(sqrt(3)c), t=(b−c)/(sqrt(3)c), p=r t. The actual mean-square identity from the minimal μ=0 product formula says k_c²=p; full support gives p<1. This condition is also sufficient for an actual independent quaternionic MU triple with these three shapes.

Indeed assume p<1, set k_c=±sqrt(p), μ_c=0, A=3+2sqrt(3)(r+t)+3p, and let v>0 be the unique positive root of
 v²+A v−3(1−p)²/4=0.
Set the candidate squared means p_a=p+(2/3)v sqrt(3)r, p_b=p+(2/3)v sqrt(3)t. The centered profile at the chosen minimal anchor has roots 0,±sqrt(v/2) and mean (1+k_c)/2∈(0,1). Direct substitution into the two existing complementary Heron polynomials Hα,Hβ gives Hα+Hβ=(p_a+p_b)/2. Their difference d=Hβ−Hα=−k_c(1+p−2v)/2 has
 d²−p_a p_b=p[(1−p)²/4−(Av+v²)/3]=0.
Since p_a,p_b>0, both Herons nonnegative. The earlier distinct-root mixed-sign argument then ensures full positive x and 1−x supports: nonzero mixed signs or a single zero force strictly negative Heron, while the positive means exclude all-negative roots. Choose actual closed complex component triangles L,N with squared side magnitudes x_j x_l and (1−x_j)(1−x_l), respectively; multiply each by a unit phase with prescribed cube to make its cyclic product positive real, reconstruct the literal α,β component rows as in the established triple realization proof. Their triangle orientation signs can be independently chosen to make the signed mode norm differences equal (k_b−k_a)/2,(k_b+k_a)/2 for offsets with squares p_a,p_b and product d; actual quaternion Fourier frames I,F,D_(α+βJ)F then have the required three distinct normalized variances by cyclic tensor transport. This includes degenerate triangles and makes no presumption about a fourth frame.

At all-positive signed discriminant orientation, the two larger-anchor skew signs can independently be chosen by allowed even ray-label reversals: with two reversals the signed discriminant is unchanged, the skew signs at the two reversed anchors flip, and the third sign is unchanged, by the actual label-transform rule of #1639/#1647. To flip just one of the two nonminimal skew signs, also reverse the minimal anchor, whose skew remains zero. Cyclic shifts then align the actual row orders. Thus the minimal-face shape existence condition is exactly p<1, the positive face scale is the closed formula v/c, and every choice of the two larger nonzero skew signs can be realized by an actual face.

## 2. Exact global cross-mass cube invariant without character enumeration

Fix a quaternion coordinate anchor A and another line basis B normalized as Fourier F in H³. Two other individually reconstructed actual faces ABC and ABD have frames D_(α^C+β^C J)F and D_(α^D+β^D J)F. Assume the actual component supports full as in the independent case. Choose the literal common row order (positive signed discriminant gauge). For C and D let L_i^u,N_i^u (u=C,D) be ANY complex closed adjacent-product triangles with the required moduli and orientation signs for those actual oriented face moments, before the common product-phase correction. Each triangle has nonzero entries. The corrected adjacent products differ from these by one unit scalar per triangle, selected so the product is real positive. This follows from the explicit face reconstruction; no other relative component phase freedom occurs except a common phase in each component and the three cube-character choices. In particular any B cyclic label alignment, if needed, only multiplies the component product row by a cubic character; these choices are included below, while changing D ray representatives by right column phases is immaterial. The A row shift is fixed by the same strict profile order.

Set
 R_i=conj(L_i^C N_i^C) L_i^D N_i^D.
For the actual relative mass multiplier M_i=conj(α_i^C β_i^C) α_i^D β_i^D, its adjacent products satisfy
 conj(M_(i+1)) M_(i+2)=η R_i
for some common unit η. Multiplying all three equations gives η³=K=conj(Π R_i)/|Π R_i|. Conversely any of these three unit cube-root corrections corresponds to the possible product character, up to a global multiplier phase. Write m0=|M0|>0. A common phase in M may be absorbed into the unknown relative pair gauge, so take M0=m0 positive, giving exactly
 M1=η R2/m0, M2=conj(η R1)/m0.
Also |R_i|²=|M_(i+1)|²|M_(i+2)|² follows directly from the triangle moduli.

In the actual C-D relative quaternion first component, the common left unit complex phase of the labeled pair stabilizer contributes its square z with |z|=1. The quaternion multiplication convention q=α+βJ and Jl=conj(l)J gives
 2 x_CD,i−1 = k_C,i k_D,i +4 Re(z M_i),
where k_C,i=2x_C,i−1 and k_D,i=2x_D,i−1. (This is the actual #1647 cross-mass equation expressed in actual Bloch-dot offsets.) For target ACD profile define w_i=k_CD,i−k_C,i k_D,i. Existence of a common z necessitates that the three real affine equations 4 Re(z M_i)=w_i have vanishing augmented determinant, up to an immaterial column sign. Take the determinant with rows (Re M_i, Im M_i, w_i). Expanding along row0 gives
 det = Im(η(R2 w2+R1 w1)) + (w0/m0²) Im(conj(η)^2 conj(R2 R1)).
Because η³=K and |η|=1, conj(η)^2=η/K. Moreover
 conj(R2 R1)/K = R0 |R1|²|R2|²/|ΠR| = R0 m0²
by the exact product moduli (|Π R|=Π |M_i|²). Thus the complete determinant simplifies to
                det=Im(η Q),   Q=Σ_i w_i R_i.
Since η³=K, a necessary character-independent condition is
                 Im(conj(Π R_i) Q³)=0.                          (I)
In fact (I) is equivalent to determinant zero for at least one cubic character. If Q=0 all three determinants vanish. Otherwise K Q³ is real nonzero, its real cube root yields η=(real cube root of K Q³)/Q of unit norm and η³=K, uniquely making ηQ real. Equivalently this unique character is η=K Q/conj(Q), a rational expression without an explicit cube root (direct cubing verifies it using KQ³ real). Changing arbitrary initial triangle rotations just multiplies all R_i by a common unit and Q likewise; (I) is invariant. This is a true determinant compatibility iff, not a sufficient condition for the full unit-circle mass equations or the remaining actual cyclic unbiasedness/physical orientation gates. In particular an exact nonzero imaginary invariant proves impossible all three character branches and all relative pair phases.

## 3. Exact shape quadruple with no actual joint quaternionic realization

Take one minimal anchor c0=2^(1/3) and three distinct larger shape constants
                  C_i=c0(1+sqrt(3) r_i),   r=(1/1000, 1/250, 10).
All three pair products r_i r_j<1. Hence the three faces containing the minimal anchor individually really are independent quaternionic MU triples by Section1, for every choice of their coherent nonminimal skew signs. Their scales and exact ordered component profiles at A are fixed:
 p_ij=r_i r_j,
 A_ij=3+2sqrt(3)(r_i+r_j)+3p_ij,
 v_ij=3(1−p_ij)²/[2(A_ij+sqrt(A_ij²+3(1−p_ij)²))],
 k_ij=−ε_i ε_j sqrt(p_ij),
 x_ij,m=(1+k_ij+ t_m sqrt(2v_ij))/2,  t_m∈{−1,0,1} in the common increasing row order.
The other two anchor means on that face have squared magnitudes p_ij+(2/3)v_ij sqrt(3) r_i or r_j and signs opposite ε_i,ε_j.

Let B be the smallest nonminimal shape, C,D the middle and largest. For each face A B_i B_j with r_i<r_j the two desired signed mode norm differences Δα=(k_j−k_i)/2 and Δβ=(k_j+k_i)/2 have the same sign −ε_j, because the magnitude of k_j is strictly larger. Thus the correct orientation of both complementary triangles is fixed by the larger-anchor skew sign. For the exact certificate choose their uncorrected triangles explicitly: for given masses x, let y_i=x_(i+1)x_(i+2), L0=sqrt(y0)>0, real(L1)=(y2−y0−y1)/(2 L0), imag(L1)=desired_sign sqrt(y1−real(L1)²), L2=−L0−L1. The exact mode difference formula is Δ=(2sqrt(3)/3) Im(conj(L0) L1), so this sign choice is correct even if a triangle is degenerate. Use identical construction for the complement.

For all eight coherent sign triples ε∈{−1,+1}³ construct R and w by Section2 using the two faces A B C,A B D and the target profile from A C D. The companion exact rational interval certificate proves
                    |Im(conj(Π R_i) (Σ w_i R_i)^3)| > 1/10^11
for EACH of the eight choices. The signs in lexicographic order with − before + are +,−,−,−,+,+,+,−. The inequalities are strict outward-rounded rational interval bounds, not rounded floating values. Thus no actual quaternionic quartet can realize the specified four shape constants, regardless of its coherent skew signs or the scale of the remaining nonminimal face. This obstruction uses actual full oriented individual face data and their relative mass gate, not arbitrary independent complex numbers.

## 4. Nevertheless all four face triples and the twelve actual row Gram gates are feasible as necessary data

For the nonminimal face B C D, use its three shape constants (above) in the exact shape quartic. The companion interval certificate proves opposite strict signs at the rational endpoints 64.808156594 and 64.808156595, both inside the physical interval R>8 max C_i/3. Hence one actual quaternionic independent face exists with R in that interval by the exact shape-only realization theorem. The coherent nonminimal skew sign product for this root is negative: with its smallest skew provisionally positive, the Heron difference d0 is strictly negative under the same exact interval certificate. The face's three actual skew signs can therefore be made all negative by even ray-label reversals preserving positive signed discriminant. Choose ε=(-1,-1,-1) globally. By Section1 all three minimal faces individually admit these larger-anchor skew signs; their minimal means are forced. Each face thus has actual oriented moment data, and independent cyclic shifts place its strict profile row orders consistently at every shared anchor. This coherent table of face data does not assume joint frame existence.

At every anchor, form its three prescribed row Hopf Gram matrices from these face profiles as required by #1639. Each centered root is obtained from v and its chosen signed μ by the actual depressed cubic; the minimal anchor roots are exact 0,±sqrt(v/2). For every other profile, the certificate verifies opposite cubic signs at two rational endpoints for each of three pairwise disjoint, increasing intervals. Hence these are actual rigorous enclosures of its three real centered roots, not unverified approximate roots. Taking the three consistent centered row values plus their signed means gives twelve real symmetric candidate row Grams. The interval certificate verifies EVERY off-diagonal absolute value strictly below one and EVERY determinant strictly greater than 1/1000, so all twelve are strictly PD (Sylvester criterion with positive leading principal minors).

Thus the individual face realization conditions, coherent sign/order data, common normalized shapes and every local row Gram positivity condition are simultaneously feasible for this shape-only quadruple. Yet Section3 proves no actual joint quaternionic quartet can realize them or any alternative coherent sign table at those shapes. This is a concrete exact separation of local geometric feasibility from global cross-frame compatibility, not a counterexample to quaternionic MU theory nor a claim about unrestricted complex MUB6.

## 5. Exact replay method

The standalone companion Python verifier uses only standard-library Fraction, integer isqrt and integer cube-root bisection. Nested interval endpoints are integer multiples of 10^(-30), rounded outward after all arithmetic; square roots enclose via integer square root of the appropriately scaled integer, cube roots by exact integer brackets. Strict inequality tests use exact fractions. The nonminimal-face scale bracket is certified by the actual shape quartic signs, and the proposed rational cubic brackets are verified by opposite signs and pairwise disjointness, so no approximations are assumed. Every phase branch and every row Gram is explicitly evaluated. The analytical prior face realization theorem supplies the actual line-frame existence individually; the invariant supplies their joint obstruction.
