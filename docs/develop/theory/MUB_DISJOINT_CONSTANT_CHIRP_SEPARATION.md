# A quantitative chirp-line separation theorem for two disjoint constant-axial links

Dec30 06:52 SGT. New exact residual condition after the constant-link matching theorem. It applies to an actual hypothetical complex MUB6 quartet sharing a skew projective antiunitary of square -I; its four induced quaternionic triples must be independent by #1629. The result does NOT exclude all disjoint links. It actually gives a stronger obstruction to an arbitrary new quaternionic ray unbiased to a third frame, valid before imposing complex physical orientation. Uses actual constant pair central-star retained-index correspondence #1586, #1579 and the exact intrinsic Fourier cube identity #1639. No disputed MUB6 general theorem.

## 1. Two canonical chirp frames at a pair

Put a quaternionic MU pair A,B in canonical I,F with F_ij=omega^(ij)/sqrt(3), i,j in Z3, omega=e^(2pi i/3). For sigma=±1 and b in Z3 define the normalized quaternionic line g_(sigma,b) with complex entries g_i=omega^(sigma i²+b i)/sqrt(3). Within one sign sigma these are a full orthonormal frame (each column multiplied by the same chirp). Each is unbiased to A and B: the source moduli are 1/sqrt(3), and each squared Fourier overlap is 1/3 by expanding the squared norm of its length-three Gauss sum, whose two nonzero cyclic autocorrelations vanish by the nonzero linear coefficient 2sigma. Both statements hold for the literal quaternionic norm as these entries are complex.

For a physical constant-axial pair the established central-star normal form has three alternative H2 matchings, with one retained source and one retained target quaternion packet, in a bijection t=f(a) between actual row and column packet labels. A permutation of Z3 is affine with nonzero linear coefficient, so f(a)=2sigma a+b for unique sign sigma and intercept b (mod3). In the explicit I,F gauge the physical quaternionic common projective involutions realizing these alternative matchings have the literal retained-index action
  (U_(a,t) v)_i = omega^(2t(i-a)) v_(2a-i).
This is the same type4 packet-swap symmetry with identity on the retained line at both ends after the compensating Fourier phases. The formula itself verifies U²=Id, fixes e_a, and sends F_j to F_(2t-j) times omega^(2a(j-t)), hence fixes F_t. No extra independent per-packet signs are asserted. The selected affine correspondence f ensures
 omega^(2t(i-a)) omega^(sigma(2a-i)²+b(2a-i)) = omega^(sigma i²+b i)
for every i,a, since 2t=4sigma a+2b. Thus the line g_(sigma,b) is fixed pointwise by these literal normalized quaternionic involutions. Conversely their common fixed space is precisely this right quaternion line: for any i,j choose a=(i+j)/2 in Z3, then the parity action links v_i to v_j by a fixed nonzero phase, so one component determines the vector, and the exhibited nonzero solution spans. This gives one distinguished invariant chirp line of the central correspondence in its actual gauge. Even if one only uses the abstract retained-index correspondence without the physical common-unitary identification, the same chirp line is well-defined algebraically by the displayed literal parity operators; the result below does not require the external physical gates or any unitary symmetry of a third or fourth frame.

## 2. None of the six chirp lines is unbiased to a third independent MU frame

Normalize a third quaternionic MU frame C simultaneously as D_p F with p_i=alpha_i+beta_i J, |alpha_i|²+|beta_i|²=1. This is the actual quaternionic Fourier normal form of #1639 (and credited MacGregor primary Lemma1), not arbitrary row data. Write the two zero-mean cyclic mode arrays
 L_m=conj(alpha_(m+1)) alpha_(m+2)=A omega^m+C0 omega^(-m),
 M_m=conj(beta_(m+1)) beta_(m+2)=B omega^m+D omega^(-m).
The established symmetric intrinsic tensor identity #1639 gives
 Im A³=Im D³= -Im B³= -Im C0³=tau,
 |V(x)|=6 sqrt(3) |tau|=:delta, x_i=|alpha_i|²,
and tau≠0 in the independent triple. This identity is about actual normalized Fourier coefficients and the intrinsic quaternionic triple determinant, not a physical projection variable.

For a fixed chirp sign and intercept let
 (a,c)=(C0,D) if sigma=+1, or (A,B) if sigma=-1,
 u=omega^(-b)a, v=omega^(-b)c, m=u+conj(v).
Multiplication of the third-frame quaternion row by conj(omega^(sigma i²+b i)) multiplies both cyclic product arrays by omega^(sigma m_index-b). Thus their sums are exactly 3u,3v respectively. In the quaternionic overlap with C_j, the alpha Fourier phase is omega^(ij), the beta phase omega^(-ij); their squared magnitudes add, because the two complex components of a quaternion are orthogonal real coordinates. With the two factors 1/sqrt(3) from the normalized lines this gives the literal measurement probabilities
 p_j=|<g_(sigma,b),C_j>|²=1/3+(2/3) Re(m omega^j).             (1)
No orientation-dependent phase is omitted: b factors occur with conjugate signs in m. The zero sum of the three roots gives sum p_j=1, and their real frame identity gives
 sum_j (p_j-1/3)²=(2/3)|m|².                                (2)
Uniformity is therefore equivalent to m=0.

But the cube of each omega factor equals1, hence
 Im(u³+conj(v)³)= -2sigma tau ≠0.
If m=0 then u=-conj(v), contradicting this exact nonzero imaginary part. Thus **all six canonical chirp lines are nonuniform against every independent third quaternionic MU frame**. The obstruction uses only one new line's measurement profile, not all three lines of a new basis, so is stronger than merely saying the entire chirp basis cannot be appended.

## 3. Exact quantitative separation from every ray unbiased to the third frame

The algebraic factorization
 u³+conj(v)³ = m (u²-u conj(v)+conj(v)²)
and triangle inequality imply
 |m| >= 2 |tau| / (|a|²+|a||c|+|c|²).                       (3)
The denominator is nonzero from tau≠0. Put T=|A|²+|B|²+|C0|²+|D|². Parseval on L,M gives
 T=(sum_i x_i x_(i+1)+(1-x_i)(1-x_(i+1)))/3 <=1,
since each bracket is 1-x_i(1-x_(i+1))-(1-x_i)x_(i+1) <=1. Thus the denominator in (3) is at most 3T/2<=3/2. In particular |m|>=4|tau|/3. This completely exact uniform in chirp intercept bound can retain the sharper mode denominator for known triple data.

Let h be ANY unit quaternionic ray unbiased to all three C_j, not assumed MU to A or B. Set r=|<g,h>|². In C coordinates the three diagonal entries of the Hermitian projector difference P_g-P_h are p_j-1/3. Their squared sum is at most the full squared Frobenius norm, since all off-diagonal quaternionic norm squares are nonnegative. The latter equals
 ||P_g-P_h||_F²=2-2 ReTr(P_g P_h)=2(1-r).
The real quaternionic trace identity is immediate from the two rank-one outer products; it does not assume quaternionic multiplication commutes. Combining with (2)-(3) gives
 1-r >= |m|²/3 >= 4 tau² / [3 (|a|²+|a||c|+|c|²)²]
       >= 16 tau²/27 = 4 delta²/729.                        (4)
This is a rigorous positive squared-chordal separation, vanishing only as the intrinsic triple approaches a dependent boundary. It applies to any of the six chirp lines. There is no shape-independent positive uniform separation claimed.

## 4. Actual two-disjoint-constant-link consequence

Suppose AB and CD are two disjoint physical constant-axial links in a hypothetical common-Kramers complex quartet. Their distinguished chirp lines L,L' from Section1 are quaternionic rays unbiased to their own two frames. By independence of each of the four actual quaternionic triples, apply (4) with pair AB and third C, then D, using h=L'; and with pair CD and third A, then B, using h=L. The intrinsic magnitude delta of each face is anchor independent by #1639, so all four inequalities hold simultaneously:
  1-|<L,L'>|² >= (4/729) max(delta_ABC², delta_ABD², delta_CDA², delta_CDB²)>0.
The same bound even applies to ANY of the six canonical chirp lines from AB against ANY of the six from CD, as each such line is quaternion-unbiased to its corresponding pair. In particular neither distinguished line, nor any other canonical chirp line of one pair, can coincide with a chirp line of the other. It is a new exact global cross-pair condition, independent of physical lift angles and combining all four positive intrinsic face weights in a geometric exclusion. It does not exclude separated distinct chirp lines or assert that each allowable separated pair gives a physical quartet.

## 5. Exact replay

Companion dec30-mub-disjoint-constant-chirp-separation-replay.js uses exact BigInt arithmetic in the same algebraic field as the nonvacuous independent quaternionic triple of #1639. Actual Node stdin result: {"status":"PASS","assertions":131,"lines":6,"measurements":18,"phaseActs":54}. It independently constructs all six actual complex chirp vectors, checks literal quaternionic overlap probabilities and Fourier unbiasedness against the actual first pair, the norm-square measurement identity, cube obstruction sign and nonzero m for all six; and checks every component of the 18 parity fixed-vector instances. This exact representative verification is not a statistical or exhaustive search. The global lower bound follows by the analytic Parseval and projector identities above.
