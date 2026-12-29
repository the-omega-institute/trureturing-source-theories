# Incident constant-axial unequal-rotor algebraic exceptional curves

This result is independent of the prior equal-axial opposite-chirp gate exclusion and missing-sign Gram deficit. It uses only the literal mass-flatness necessary for an actual physical pair, making it broader. Input: actual complex MU bases A,B,C in a hypothetical common-Kramers quartet; their induced quaternionic triple is independent (as required by #1629). Both A-B and A-C links have row-constant axial magnitudes on A in (0,1), with distinct projective physical sign columns. In the all-six constant-axial chart this distinct-sign hypothesis follows from the previously proved exact alternative-H2 sign frustration. The two magnitudes need NOT be equal, and no assumption on constant axial on B-C is used in the algebra. The new conclusion is a proper algebraic restriction on the two side constants, not an unrestricted MUB6 claim.

## 1. Actual unequal rotors and minority row gauge

As in the exact equal-axial proof, make all actual A packet orientations I. Select quaternion Fourier representative gauges for B and C so that the signed axial orientations agree on rows1,2 and disagree at row0, using a simultaneous cyclic row relabel and if necessary global reversal of a target quaternion frame; these operations preserve actual rays and all literal MU gates. The already proved constant-axial central-star classification yields cubic chirps, with source chirp factors omega^(2f_i), f_i=+/-i² after compensating target column shifts remove the linear terms and common axial rotations make the reference slopes real. Let positive rotor parameters c_1,s_1,c_2,s_2 satisfy c_j²+s_j²=1 and c_j>s_j>0; the physical positive source axial components are c_j²−s_j², so their squared constants are x_j=(c_j²−s_j²)². Let R_j=c_j+s_j K. Set
 A=c_1 c_2+s_1 s_2, B=c_1 c_2−s_1 s_2,
 C=s_1 c_2+c_1 s_2, D=s_1 c_2−c_1 s_2.
Thus A²+D²=B²+C²=1, A>B>0, C>0, and D may have either sign or be zero. The literal normalized relative quaternion row h_i of B-C is
 h_i=omega^(f_i^B) R_1 D_i R_2^* omega^(−f_i^C),
where D_i=z_i on rows1,2 and D_0=z_0 J, with z_i=cos(theta_i)+i sin(theta_i). This is obtained from the actual row quaternion ratio after the two respective fixed rotors and chirps exactly as in the equal-rotor proof; no arbitrary alteration of individual physical Bloch vectors is made.

For h=alpha+beta J, direct quaternion pair multiplication gives rows1,2 before cubic phase multipliers as
 alpha=A cos(theta_i)+i B sin(theta_i), beta=C sin(theta_i)+i D cos(theta_i).
The minority raw row0, writing u=cos(theta_0), v=sin(theta_0), is
 alpha_0=−D v−i C u, beta_0=B u+i A v.
The actual alpha chirp multiplier is omega^(f_B−f_C), beta is omega^(f_B+f_C). Rows1,2 share the same multipliers because 1²=2² mod3. Removing the common unit phase from each entire component leaves its zero cyclic autocorrelation and squared masses unchanged. Consequently exactly two types remain: equal chirps multiply only minority beta by zeta=(-1+i e)/2; opposite chirps multiply only minority alpha by zeta, where e is one of the two signs of sqrt(3). Write the resulting minority values as p_alpha+i q_alpha and p_beta+i q_beta. Explicitly start at (pa,qa,pb,qb)=(−D v,−C u,B u,A v) and replace the designated pair (p,q) by ((−p−e q)/2,(e p−q)/2). All four functions are real homogeneous linear forms of u,v.

## 2. Exact elimination with no division by a possible singular determinant

The actual normalized B-C quaternion transition F*diag(h_i)F must have each quaternion entry modulus 1/sqrt(3). More explicitly each quaternion entry has complex alpha component proportional to the Fourier coefficient of alpha at column-minus-row index, and beta component proportional to the Fourier coefficient of beta at minus-column-minus-row index (since J omega=conjugate(omega) J). The transformation of the two indices is invertible over F_3, so all nine separate sums of squared alpha and beta Fourier moduli are constant. Fixing either index makes the other component's three squared Fourier moduli equal. Equivalently both component arrays separately have zero cyclic autocorrelation, by the inverse Fourier transform of their squared moduli. This is also the established actual Kramers quaternion Fourier-flatness supplier. The alpha squared profiles in rows1,2 are A² cos²(theta_i)+B² sin²(theta_i), and A²>B². Independence implies they differ (the repeated-profile equivalence and #1629 exclusion), so in the half-angle representation theta_1=psi+theta, theta_2=psi−theta, both sin(theta) and cos(theta) are nonzero; in fact both sin(psi) and cos(psi) also nonzero because the difference factors through sin(2psi)sin(2theta). Set P=cos(psi), Q=sin(psi), c=cos(theta), so P²+Q²=1, c≠0.

Expand literal cyclic correlation sum alpha_0 conjugate(alpha_1)+alpha_1 conjugate(alpha_2)+alpha_2 conjugate(alpha_0). Its imaginary part divided by 2 sin(theta) equals
 AB c−B pa P−A qa Q.
For beta the imaginary part similarly equals
 −CD c+C qb P+D pb Q.
These equations are equivalent to
 M [P,Q]^T=c [AB,CD]^T,
 M=[[B pa,A qa],[C qb,D pb]].
The real alpha cyclic sum equals
 (A²+B²)c²+(B²−A²)Q²−B²+2c(A pa P+B qa Q).
The real beta cyclic sum equals
 (C²+D²)c²+(C²−D²)Q²−C²+2c(D qb P+C pb Q).
Their sum simplifies exactly by A²+D²=B²+C²=1 to
 2c²−1+2c[(A pa+D qb)P+(B qa+C pb)Q]=0.
These formulas follow directly by the two half-angle product/sum identities; no physical gate beyond quaternion MU has been presumed.

Define T=det M and the two homogeneous degree1 forms (N_P,N_Q)^T=adj(M)[AB,CD]^T. By the adjugate identity
 T P=c N_P, T Q=c N_Q, and T²=c²(N_P²+N_Q²).
Multiply the real-sum and real-alpha equations by T², substitute these identities, and cancel the strictly positive c² (never cancel T). Since u²+v²=1, homogenize the resulting polynomials in u,v to obtain the two binary quartics
 F=(N_P²+N_Q²)(u²+v²)−2T²−2T[(A pa+D qb)N_P+(B qa+C pb)N_Q],
 G=(A²+B²)T²−(B² N_P²+A² N_Q²)(u²+v²)+2T[A pa N_P+B qa N_Q].
Both F=G=0 at the actual nonzero real direction (u:v). The proof also applies to the singular determinant T=0: the adjugate identities then force N_P=N_Q=0 since c≠0, and the same quartic conclusions hold. No division by u or v is made, and a root at projective infinity is included.

The homogeneous Sylvester resultant Res_{u:v}(F,G) is therefore zero. For binary quartics this is the determinant of the 8×8 Sylvester matrix of their degree-four homogenized coefficient lists. This implication is elementary: a nonzero common projective root annihilates all eight shifted quartic forms at that point, producing a nonzero null vector for the coefficient matrix (the full vector of degree7 monomials). The root at infinity is covered by exactly the same homogeneous-vector argument. We do not assert this resultant condition is sufficient for a quaternion or physical triple.

## 3. Both exact exceptional curve resultants are genuinely nonzero

Take the legitimate unequal rotor parameters (c_1,s_1)=(4/5,3/5), (c_2,s_2)=(12/13,5/13). Their squared axial constants are unequal and in (0,1); rotor coefficients (A,B,C,D)=(63,33,56,16)/65. To demonstrate the polynomial is not identically zero use exact reduction in F_1009 (all denominators 65,2 are units). The two reductions of e=sqrt(3) are 149 and 860, since both square to3 mod1009. With u=1, the descending degree4 coefficient lists of F(1,v),G(1,v) and the exact Sylvester determinants modulo1009 are:

 equal chirp e=149: F=[428,232,151,519,933], G=[339,727,58,201,742], determinant 119;
 equal chirp e=860: F=[428,777,151,490,933], G=[339,282,58,808,742], determinant 119;
 opposite chirp e=149: F=[194,64,956,331,183], G=[948,698,406,95,853], determinant 206;
 opposite chirp e=860: F=[194,945,956,678,183], G=[948,311,406,914,853], determinant 206.

All four leading coefficients are nonzero in this exact control. The 8×8 determinants are nonzero, so their characteristic-zero values are nonzero in Q(sqrt(3)); if such a value were zero its well-defined finite-field reduction would necessarily be zero. This is an exact nonzero witness at a valid continuous pair of rotor parameters, not a numerical investigation of MU candidates.

Introduce independent rational rotor parameters lambda_j=s_j/(1+c_j), in (0,tan(pi/8)); then c_j=(1−lambda_j²)/(1+lambda_j²), s_j=2 lambda_j/(1+lambda_j²). The resultants are rational polynomials in the two lambda parameters over Q(sqrt(3)) after clearing powers of the strictly positive denominators 1+lambda_j². Each of the four branch polynomials is nonzero by the exact witness just given (lambda_1=1/3, lambda_2=1/5). Take their product and, if needed, its field conjugate to obtain one nonzero rational polynomial R(lambda_1,lambda_2). Every actual independent incident constant-axial pair with distinct sign columns must satisfy R=0, regardless of determinant singularity, relabelled chirp sign or Cayley/root poles. Consequently the allowed two-parameter rotor domain is contained in a proper real algebraic zero set with empty interior and planar measure zero, a statement about the abstract side-parameter plane only (not a probability claim on the physical quartet space). Each side constant x_j is rational in lambda_j, so x_1,x_2 are algebraically dependent over Q. For all but finitely many fixed lambda_1 (common zeros of the finitely many coefficient polynomials of R as a polynomial in lambda_2), R(lambda_1,.) is a nonzero univariate polynomial, giving finitely many allowed lambda_2. Since c_j²−s_j²>0 in this domain, x_j determines lambda_j uniquely (positive cosine of twice the rotor angle is strictly decreasing). No uniform finite bound at exceptional vertical parameters is claimed.

## 4. Global all-six constant-axial parameter collapse

In the hypothetical all-independent complex quartet whose all six links have constant axial magnitudes, at every anchor the three projective sign columns are distinct by the proved actual matching frustration. Any two adjacent side constants therefore obey the above algebraic relation. For each unordered edge select either one endpoint's squared axial constant x_e. Its opposite endpoint's constant is (1−x_e)/(1+3x_e), a rational involution in (0,1); hence replacing either side in an adjacent algebraic dependency preserves the dependency. In the field generated over Q by the SIX real edge parameters x_e, choose a maximal algebraically independent subset of these generators. Such a subset is a transcendence basis because any omitted generator is algebraic over it by maximality. Any two adjacent edges are algebraically dependent; thus the chosen subset must be a matching in K4. A matching has at most two edges, giving
 trdeg_Q Q(x_e: e in E(K4)) <= 2.
This is a global exact restriction, down from six a priori independent link parameters. In particular if three edge parameters are independently chosen, any arrangement in K4 contains two adjacent edges and cannot occur as a physical all-six constant-axial quartet. Combined with the previous equal-side exclusion and intrinsic missing-sign endpoint deficit, the residual chart is substantially reduced, but not shown empty by this argument. No inference is made about arbitrary nonconstant links or unrestricted MUB6.

## 5. Exact reproducible control
The companion JS replay builds the literal quartet coefficient expressions in F_1009 independently of listed coefficients, computes all four 8×8 Sylvester determinants by exact modular Gaussian elimination, and tests the polynomial identities and raw quaternion component formulas in exact rational finite-field panels with explicit square-root field reductions. Hosted replay PASS 45088 assertions: 1728 literal quaternion component panels, 6912 correlation/adjugate panels, plus four coefficient/determinant controls. This validates the nonzero witness and direct algebraic derivations, not an approximation or an exhaustive search of physical quartets.
