# Exact equal-constant-axial no-go for an independent physical triangle inside a common-Kramers quartet

Dec30 continuation of the actual physical sign-frustration theorem (distinct projective axial sign columns on triangles of constant-magnitude links in an all-independent hypothetical common-Kramers quartet), the exact constant-axial central-star pair theorem, #1639 intrinsic ordered Hopf profiles and #1647 fixed-moment inverse. The new theorem excludes a continuous equal-side axial chart, not merely a particular numerical point. It also constructs an exact quaternionic mass-only triple on the sole nonbalanced opposite-chirp root, then excludes its actual complex lift by a literal pair orientation gate. No unrestricted MUB6 or all-independent chart settlement is asserted.

## 1. Precise physical input and sign gauge

Suppose A,B,C are three actual complex MU bases in a hypothetical full common-Kramers quartet, whose quaternionic packet triple is independent (already required by #1629). Assume the two actual physical pair links A-B and A-C have constant axial MAGNITUDES on the A side and these two squared constants EQUAL k. Assume their two actual projective sign columns on the A packets are distinct. This sign hypothesis automatically holds if the third link B-C also has constant axial magnitudes, by the just-proved exact alternative-H2 matching sign-frustration theorem. No constant-magnitude condition on B-C is needed in the algebra below.

In either constant-magnitude pair, the exact central-star theorem gives k in (0,1), and each direction in the opposite pair's normalized Fourier row gauge has positive-axial orientation slope of magnitude p=sqrt((1-k)/k), with cubic chirp phases. Because their projective sign columns are distinct, select the three source physical ray orders so the signs relative to B are positive, then independently reverse the global chirp orientation of C if necessary so the signs relative to C agree on two rows and disagree on the remaining one. Such a global reversal is just replacing the quaternion phase vector by its product with J on the right (J F=conj(F) J and conjugate Fourier columns are a permutation); it reverses the Hopf axial sign in every row of that link and reflects its transverse row chirp. It changes only the quaternion ray labels and phase representatives, with actual orientation transport retained. Put the unique disagreement row at index0 by simultaneous cyclic row relabeling. Independent target column cyclic shifts compensate the corresponding Fourier phases and remove the linear coefficients of both source chirps. A common right complex phase on each respective target frame then makes the reference positive source transverse slope real. These are all legitimate quaternionic frame gauges, not replacements of physical complex directions.

Let t=sqrt(k)>0, C0=sqrt(1-k)>0; use the same fixed unit quaternion rotor R=c0+s0 K (positive c0,s0, c0²+s0²=1, c0²-s0²=t, 2c0s0=C0), so R I conj(R)=t I+C0 J. In the physical A coordinates choose the quaternion packet representatives so its actual orientations are all I. In each normalized Fourier pair, a cubic chirp of the source slope has transverse factors omega^(2 f_i), with f_i=epsilon i² and epsilon=+/-1 after the above phase resets. Thus the normalized row phase vector for each target is of the form
 p_i^B=U_i R* omega^(-f_i^B),   p_i^C=V_i R* omega^(-f_i^C),
where U_i,V_i are unit quaternions normalizing reference I, and the conjugation signs give the actual signed axial projections. This is necessary: multiplying p_i by omega^(f_i) R gives a unit quaternion normalizing I, whose exact form is complex unit or complex unit times J according to the sign. Conversely these formulas retain the literal physical source and target orientation geometry. The ratio D_i=U_i^* V_i is complex unit for i=1,2 and complex unit times J for i=0 (two agreeing source signs, one disagreement). Write
 D_0=z0 J, D_1=z1, D_2=z2, z_i=cos(theta_i)+i sin(theta_i).
Then the exact relative B-C quaternion phase row is
 h_i=omega^(f_i^B) R D_i R* omega^(-f_i^C).
The source positive slope chirps have coefficients opposite to the rotor f coefficients because 2=-1 mod3. Both possibilities f^B=f^C and f^B=-f^C will be handled.

## 2. Literal equal-rotor component formulas

Write h=alpha+beta J. For complex unit z=cos(theta)+i sin(theta), straightforward quaternion multiplication with R=c0+i s0 J gives
 R z R*:
   alpha=cos(theta)+i t sin(theta), beta=C0 sin(theta) (real);
 R (z J) R*:
   alpha= -i C0 cos(theta), beta=t cos(theta)+i sin(theta).
Multiplication on left by omega^(f_B) and right by omega^(-f_C) multiplies alpha by omega^(f_B-f_C) and beta by omega^(f_B+f_C). Since rows1,2 have index squares equal1 mod3, each component gets identical factors on those two rows. Multiplying either entire component array by a common complex unit scalar leaves its cyclic autocorrelation and squared masses unchanged. Hence for mass-flatness calculations we may take rows1,2 in the raw component form above and row0 multiplied in one component by1, in the other by a primitive cubic root zeta=omega^epsilon, according as the two source chirps have equal or opposite coefficients.

The actual B-C quaternion MUST be Fourier MU, so both adjacent cyclic autocorrelations of alpha and beta vanish. Independence of the actual quaternionic A,B,C triple means the three alpha squared masses, equivalently the three beta squared masses, are distinct (credited MacGregor dependent/repeated-profile equivalence and actual prior #1629). In particular beta_1^2!=beta_2^2 for the displayed real beta rows. Put theta_1=psi+theta, theta_2=psi-theta; the difference of their sine squares is sin(2psi) sin(2theta), nonzero. Thus sin(theta),cos(theta),sin(psi),cos(psi) are all nonzero, and beta_1!=beta_2. These justify every division by those quantities below. Write c=cos(theta), Q=sin(psi), and use the standard real/imaginary adjacent sums.

## 3. Equal chirps (alpha unchirped) force balanced D0

Suppose f^B=f^C. Then row0 alpha remains -i C0 cos(theta0), while row0 beta is zeta(t cos(theta0)+i sin(theta0)). The imaginary part of beta's cyclic autocorrelation is (beta_2-beta_1)*Im(beta_0)=0, so Im(beta_0)=0. As Re(zeta)=-1/2, Im(zeta)=epsilon sqrt(3)/2, this gives
 sin(theta0)=epsilon sqrt(3) t cos(theta0), beta_0=-2 t cos(theta0),
 cos(theta0)^2=1/(1+3k).
Let d=-C0 cos(theta0). The alpha imaginary cyclic equation is
 t sin(theta_2-theta_1)+d(cos(theta_2)-cos(theta_1))=0.
Since sin(theta)!=0, substitute the half-angle expressions to obtain
 t c=d Q=-C0 cos(theta0) Q.
Adding the real alpha and beta cyclic equations gives
 cos(2theta)-3t C0 cos(theta0)(sin(theta_1)+sin(theta_2))=0.
Using the preceding imaginary relation and sin(theta_1)+sin(theta_2)=2Qc, this becomes
 (2+6k)c^2=1.                                               (1)
The separate real beta closure is
 C0^2 sin(theta_1)sin(theta_2) -2t C0 cos(theta0)(sin(theta_1)+sin(theta_2))=0.
Since sin(theta_1)sin(theta_2)=Q^2-1+c^2 and the imaginary equation gives C0^2 Q^2=k c^2(1+3k), this simplifies to
 (1+4k+3k^2)c^2=1-k.
Using (1) and factor 1+4k+3k²=(1+k)(1+3k) gives (1+k)/2=1-k, i.e. k=1/3. This is exactly the p=q=sqrt(2) central-star balanced pair, already transformed by an exact 36-entry fourth-root monomial equivalence to Brierley–Weigert D0 in the preceding constant-axial note. Their exact restricted D0 no-four theorem arXiv:0901.4051 §4.1 excludes any hypothetical quartet containing it. No unrestricted claim is made for the equal-chirp branch at the triple level.

## 4. Opposite chirps (beta unchirped): sole possible mass-only algebraic root

Suppose f^B=-f^C. By exchanging the two targets if necessary, take f_i^B=i², f_i^C=-i², so the raw alpha multipliers on rows1,2 are omega² and the mass-normalized alpha multiplier at row0 is zeta=omega; beta remains unchirped. The imaginary beta closure now forces sin(theta0)=0. Changing all z_i to -z_i multiplies all h_i by the same real -1 and leaves the actual quaternionic C frame lines and physical relative gates unchanged (it is a common scalar representative change). Choose cos(theta0)=1. Thus normalized alpha_0=omega*(-i C0)=sqrt(3) C0/2+i C0/2; beta_0=t. Put P=cos(psi), Q=sin(psi), c=cos(theta), so P²+Q²=1.

The alpha imaginary closure, using sin(theta)!=0, gives
 2t c/C0=Q+sqrt(3) t P.                                    (2)
The sum of real alpha and beta closures is
 2c²-1+C0 c(sqrt(3)P+3t Q)=0.                              (3)
The separate beta real closure is
 C0²(Q²-1+c²)+2t C0 Q c=0.                                 (4)
To check (2), expand the row1/row2 alpha product imaginary part -2t sin(theta)c and the row0 interactions 2sin(theta)[(C0/2)Q+(sqrt(3) C0/2)tP]. For (3), use cos(theta_1-theta_2)=2c²-1 and the row0 interactions sqrt(3) C0 c P+3t C0 cQ. Equation(4) is direct from the three real beta values. No orientation gate beyond quaternionic masses has been used here.

Define q=Q/c and r=q C0/t, denominators nonzero. Equation(4) gives
 1/c²=q²+1+2tq/C0.
Substitute (2) into (3), divide by c², and use that expression. It yields
 q²-3+q(2t/C0-3tC0+C0/t)=0.
Multiplying by C0² and substituting q=t r/C0 gives
       k r²+(3k²-2k+1)r-3+3k=0.                            (5)
Also using (2) to express P/c and P²+Q²=1, comparing again to (4), gives
 (2-r)²=3C0²+6kr, equivalently
       r²-(4+6k)r+1+3k=0.                                 (6)
Subtract k times (6) from (5) to obtain
 r=R0/S0, R0=3k²-2k+3, S0=9k²+2k+1>0.
Substitution into (6) gives the exact polynomial factorization
 R0²-(4+6k)R0 S0+(1+3k)S0²
       =(9k²+18k+1)(9k³-3k-2)=0.
Thus necessarily 9k³-3k-2=0. Since k>0, for k<=1/2 its left side is at most (9/4)k-3k-2<0. Hence k>1/2 (and k<1). This polynomial is strictly increasing on [1/2,1] and changes sign, so there is exactly one possible root there. We will now exclude its ACTUAL physical B-C lift.

## 5. Canonical opposite-chirp representative and literal B0-C0 physical gate

The remaining half-angle choices do not introduce untested branches. Replacing (psi,theta) by (psi+pi,theta+pi) leaves both z1,z2 unchanged, so choose c>0. The formula r=R0/S0 gives r>0 and r<2 for k>1/2 (2S0-R0=15k²+6k-1>0). Thus q=t r/C0>0 and Q=q c>0. From (2), P=c(2-r)/(sqrt(3)C0)>0. Therefore psi is fixed in the first quadrant. The sign of sin(theta) merely exchanges rows1 and2, which share the same chirp factors. We need only the 00 B-C overlap; it depends on their sums and is unchanged by this exchange. In particular all possible relative phases consistent with the equal-magnitude opposite-chirp mass equations have the following required raw 00 overlap.

In the actual quaternion Fourier pair gauge F with slope gate Re(p_i conj(q_j) omega^(ij))=-1, a source chirp p_i=p omega^(sigma i²) yields the unique target slope q_j=(2/p) omega^(-sigma j²-sigma). This follows by completing the square modulo3; the two distinct source phases at each column are v and v omega^sigma, for which v conj(q_j)=2 omega^sigma. In our chosen f^B=i²,f^C=-i² the source positive-slope exponents are sigma_B=-1, sigma_C=+1, so the literal target B0 and C0 Bloch orientations are, up to positive normalization and ray sign,
 n_B=(1,-q_t/2,+sqrt(3)q_t/2), n_C=(1,-q_t/2,-sqrt(3)q_t/2),
 q_t=2t/C0. These are forced by the actual A-to-B and A-to-C pair gates; independently flipping one packet ray pair changes only the overall sign and cannot fix a nonzero dot gate.

The raw B0-C0 quaternion (sum of the three relative phase rows h_i; normalizing by sqrt(3) gives the actual unit overlap) has complex components
 alpha=-i C0+2 omega² c(P+i t Q), beta=t+2 C0 Q c (real).
Writing it as g=A+iB+bJ, and using Z=c², r=Q C0/(c t), equations above give
 A=Z [r(1+3k)-2]/(sqrt(3) C0),
 B=-[(1-k)+Z(2-r(1-k))]/C0,
 b=t(1+2 Z r).
The sign of the actual physical B0-C0 gate is governed by the unnormalized quaternion dot f=n_B dot (g n_C conj(g)), where n_B,n_C are regarded as imaginary quaternions. Positive normalization factors do not change its vanishing. Direct quaternion multiplication gives
 f=A²(1-q_t²/2)+B²(1+q_t²/2)-sqrt(3) A B q_t²
      -2sqrt(3) A b q_t-2 B b q_t+b²(q_t²-1).                (7)

Here is an explicit division-free positive certificate for this required gate. By (4),
 Z=(1-k)/(1-k+k r(r+2)).
Set
 T0=(1-k) S0²+k R0(R0+2S0),
 U1=(1-k) S0 [R0(1+3k)-2 S0],
 V0=(1-k)[T0+S0(2 S0-R0(1-k))],
 W0=T0+2(1-k) S0 R0.
Then Z=(1-k)S0²/T0, A=U1/(sqrt(3) C0 T0), B=-V0/(C0 T0), b=t W0/T0. Here T0>0 because k∈(1/2,1) and every summand in its original formula is positive. Substituting into (7) and multiplying by the positive factor 3(1-k)² T0² gives the polynomial
 N=(1-3k)U1²+3(1+k)V0²+12k U1 V0
      -12k(1-k)U1 W0+12k(1-k)V0 W0+3k(1-k)(5k-1)W0².
Exact polynomial reduction modulo 9k³-3k-2 gives
 N ≡ (452787 k²+361126 k+19003)/27.
Every coefficient is strictly positive and k>1/2, so N>0 and f>0. The explicit polynomial identity is independently reproducible by reducing the displayed small polynomials in the rational quotient ring; the companion replay does precisely this, not a floating root evaluation or an unverified numerical resultant. Hence this literal B0-C0 orientation gate cannot vanish. This rules out the entire opposite-chirp case at the actual complex physical level, including the only possible algebraic mass root. No untested phase/rotor sign branches remain under the fixed-label shifts and physical sign equivalences of Section1.

## 6. Nonvacuity: the opposite-chirp mass boundary really exists

To delimit the obstruction rather than imply that the mass equations themselves were inconsistent, let k be the unique root of 9k³-3k-2 in (1/2,1), t=sqrt(k), C0=sqrt(1-k), r=R0/S0>0, q=t r/C0. Define
 c=(1+q²+2tq/C0)^(-1/2), Q=q c, P=c(2-r)/(sqrt(3) C0).
We have 0<c<1, P,Q>0 (r<2), and equation(6) implies P²+Q²=1 exactly. Choose psi with cos=P,sin=Q, theta with cos=c and positive sin=sqrt(1-c²); define z1=e^(i(psi+theta)),z2=e^(i(psi-theta)), z0=1. Construct
 p_i^B=R* omega^(-i²), p_i^C=D_i R* omega^(+i²),
 D_0=J,D_1=z1,D_2=z2.
Then p_i^B,p_i^C are actual unit quaternion rows, so I,F-normalized frames I,D_(p^B)F,D_(p^C)F are individually orthonormal and MU to the anchor I. Equations(2)-(4) hold by the construction and (5)-(6) (reverse the nonzero-denominator substitutions). The imaginary beta closure is identically zero (all beta real); remaining imaginary alpha and real alpha,beta closures hold by (2)-(4). Therefore the relative Fourier quaternion frame is MU too. The row0 beta squared norm is k>1/2, while rows1,2 are at most 1-k<1/2 and are distinct since P,Q,c,sin(theta)>0 gives sin(2psi)sin(2theta)!=0. Thus this is a genuine independent quaternionic MU triple. Moreover the two incident I-to-target physical links can each be lifted with the same literal anchor orientation I, since their source slope chirps have equal magnitude and the corresponding target slopes in Section5 give every Fourier dot gate. The full common complex triple does NOT exist because the B0-C0 orientation gate is strictly nonzero. This exact construction is a mass-level witness distinguishing the remaining physical condition from the quaternionic mass geometry.

## 7. Consequences and exact scope

In an all-independent hypothetical common-Kramers quartet triangle with all three constant axial links, Section1's distinct projective sign hypothesis follows from the exact physical alternative-H2 sign-frustration theorem. If at any shared anchor the two constant squared axial magnitudes were equal, equal chirps force a D0 pair (credited arbitrary-four exclusion), and opposite chirps now force an incompatible literal physical pair gate. Therefore those two constant magnitudes MUST differ at every such triangle's anchors. In particular, in the all-six constant-magnitude chart of a prospective common-Kramers quartet, at EACH of the four anchors all three side-specific squared axial constants are pairwise distinct. This excludes every continuous equality subchart (one duplicated or three isotropic magnitudes), not merely common middle-row coincidences or all-four global equality. The middle-minority quantitative gap and retained correspondence restrictions from the preceding theorem still apply to the residual distinct chart.

The present result does NOT exclude arbitrary unequal-magnitude constant links, arbitrary source slopes, or unrestricted MUB6. The only prior external no-four applied here is the exact D0 result at the balanced equal-chirp point; the opposite-chirp physical gate exclusion is a self-contained exact computation. No prior incorrectly generalized BH(6,12) numerical-search claim is used.

## 8. Exact independent-testable replay

Companion dec30-mub-equal-axial-physical-no-go-replay.js uses BigInt rational arithmetic in an exact complex number field for the quaternion controls, and separately exact rational polynomial arithmetic. Hosted result: {"status":"PASS","assertions":4562,"rotorPanels":264,"closurePanels":432,"gatePanels":432,"denominatorPanels":24,"exactEliminant":true,"positiveGatePolynomialRemainder":true}. It verifies 264 equal-rotor actual quaternion component formulas, 432 literal cyclic closure expression panels, 432 actual unnormalized quaternion physical gate algebra panels, 24 exact cleared-denominator controls, the full cubic eliminant factorization and the explicit positive remainder of N upon polynomial reduction modulo the actual cubic. These supplement the analytic proof and do not constitute a numerical search for the root or quartet. The nonvacuous independent quaternionic mass triple in Section6 is an analytic algebraic-root construction; no physical B-C lift is claimed.
