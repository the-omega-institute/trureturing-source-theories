# Exact relative mean-plane ellipse, covariance separation and finite phase recovery

Author contribution: Alexa, MUB research line, 27 December 2026.

This linked continuation of [the near-maximal mean-plane obstruction](MUB_NEAR_MAXIMAL_MEAN_PLANE.md) and [its appended asymmetric extension](https://github.com/the-omega-institute/trureturing-source-theories/pull/1377) treats arbitrary incident means and unequal offsets. It uses the actual normalized physical Incident model of [KramersAffineYObstruction.lean](https://github.com/the-omega-institute/trureturing/blob/5e2d06133bfc4b6d1fb837360f8a722bd989a11b/D5/S3/Quantum/FourierCircuit/KramersAffineYObstruction.lean) and the separate [mixed-root slope-one frame normalization](https://github.com/the-omega-institute/trureturing/pull/47277#issuecomment-8090214672). It does not assume the earlier small-mean disks or angular wedges.

Source contract: `generic-v1` (append-only; the manuscript above the append anchor is maintained unchanged).

<a id="generic-v1"></a>

## 1. Actual centered relative ellipse
Use actual Incidents U,V with scaled quaternion rows (x_i,-t,s,y_i), (z_i,-v,u,w_i). Incident mixed means (a,b) and (c,e) respectively; p=mode x,q=mode y,r=mode z,l=mode w have unit complex modulus. Put d=conj(p) q=C+iS, f=conj(r) l=E+iT (unit), h=conj(p)r (unit). Thus q=p d, l=r f. Let actual relative mean quaternion coordinates (A,B,D,F). As in the preceding literal normalized mean-plane proof:
M=(t−i s)(v+i u)+(a−i b)(c+i e),
B=−v a+u b+t c−s e,
D=u a+v b−s c−t e,
A+iF=M+R,
R=conj(p+i q)(r+i l)+(p−i q)conj(r−i l).
The quaternion of intercept/mean product has coordinates (Re M,B,D,Im M); it is star of (a,-t,s,b) times (c,-v,u,e). Each factor has squared norm 2 by physical mean gates t²+a²=s²+b²=v²+c²=u²+e²=1. Thus (Re M)²+B²+D²+(Im M)²=4.

Expand R using q=p d etc. Define X=1+conj(d)f, Y=f−conj(d). Then
R= 2 Re(X h) + 2i Re(Y h).
Indeed the coefficient of h is (1−i conj d)(1+i f)=X+iY, and that of conj h is (1−i d)(1+i conj f)=conj X+i conj Y. Directly X conj Y = (1+conj d f)(conj f−d)=conj f−d+conj d−f, purely imaginary. Set L=4|X|²=8(1+CE+ST), K=4|Y|²=8(1−CE+ST), both in [0,16]. Thus the actual centered relative AF point describes an axis-aligned ellipse as h ranges over the unit circle. In nondegenerate case L,K>0,
R_A²/L+R_F²/K=1,
h=R_A conj X/(2|X|²)+R_F conj Y/(2|Y|²).
This follows because nonzero conjugates of X,Y are orthogonal over R and form a real basis. Unit h iff the ellipse equation. If either axis has length zero, respective R_A or R_F is identically zero; full gates then fail by norm-four mean quaternion bound below.

## 2. Universal quantitative support and covariance band
Assume the two actual relative mean gates A²+B²=6,D²+F²=6. Let m_A=√((Re M)²+B²), m_F=√((Im M)²+D²). They are nonnegative, m_A²+m_F²=4. Triangle inequality in each physical complex mean plane gives
√6≤m_A+|R_A|,  √6≤m_F+|R_F|.
For any real λ,μ≥0, Cauchy yields λm_A+μm_F ≤2√(λ²+μ²), and ellipse identity (or degenerate axis by continuity/direct formula) yields λ|R_A|+μ|R_F|≤√(λ²L+μ²K). **Theorem 2.1 (Universal weighted support).** Every physical mean-gate realization satisfies the exact support inequality
√6(λ+μ) ≤ 2√(λ²+μ²)+√(λ²L+μ²K) for ALL λ,μ≥0.
Even a degenerate ellipse is instantly impossible by taking corresponding λ or μ zero: √6>2. This does not use equal offsets or the incident harmonic.

More strongly take λ=10, μ=1. Then
11√6−2√101 ≤ √(100L+K).
The left side is strictly positive (726>404). Squaring and using K≤16 gives
100L ≥ 726+404−44√606−16=1114−44√606 >30,
since √606<271/11 (606·121=73326<73441=271²). So L>3/10; reversing weights proves K>3/10. No floating approximations. The earlier λ=μ=1 also gives L+K≥32−16√3, hence 1+ST≥2−√3 and ST≥1−√3.

If S,T are opposite handed (ST<0), define x=|C|,y=|E|, s0=√(1−x²)=|S|,t0=√(1−y²)=|T|. Then
min(L,K)=8(1−xy−s0t0)=4[(x−y)²+(s0−t0)²].
**Corollary 2.2 (Opposite-handed covariance separation).** Every actual opposite-handed gate realization must satisfy
(|C|−|E|)²+(√(1−C²)−√(1−E²))² >3/40.
The entire opposite-handed equal absolute covariance chart, unrestricted unequal offsets, is excluded; the same is true of a positive-width band around it throughout the covariance semicircle. Equivalently for θ=arcsin|C|,φ=arcsin|E| in [0,π/2], one needs |sin((θ−φ)/2)|>√(3/160). This is not the earlier near-axis or small-mean disk, and it contains arbitrary intermediate covariance magnitudes. No sharpness asserted for the simple 3/40 constant; the full support family is stronger.

## 3. Exact general phase-free criterion at fixed mean and shape coordinates
The strict actual chart considered here has nonzero C,E (nonzero means imply C,E nonzero by actual_mean_covariance), |C|,|E|<1. Assume arbitrary real a,b,c,e,t,s,v,u with physical mean gates above, unit d=C+iS and f=E+iT, and covariance identities
a²+b²+2Cab=C², c²+e²+2Ece=E².
This gives |a+b d|=|C| and |c+e f|=|E|; denominators nonzero. Literal normalized row-norm harmonic of U is
a p+b q=−C conj(p)conj(q),
and for V analogous. It forces
p³=−C conj(d)/(a+b d),
r³=−E conj(f)/(c+e f),
h³= E d conj(f)(a+b d)/(C(c+e f)).
The ratio cube is determined by physical means and the two complex covariance modes, not an arbitrary extra phase.

Let M,B,D calculated in section 1. By exact norm-four mean quaternion relation, B²,D²≤4, so both numbers 6−B²,6−D² are strictly positive. Enumerate the four sign choices A=±√(6−B²),F=±√(6−D²). For each define R_A=A−Re M, R_F=F−Im M, X,Y,L,K as above. When L,K are positive, define H=R_A conj X/(2|X|²)+R_F conj Y/(2|Y|²). **Theorem 3.1 (Finite phase recovery).** The following exact conditions are necessary and sufficient for existence of normalized Incidents with those fixed mean/intercept/covariance shape parameters and BOTH relative mean gates:
 (i) R_A²/L + R_F²/K=1;
 (ii) C(c+e f)H³=E d conj(f)(a+b d).
If L or K zero, no solution, by section 2. Necessary by actual identities.

Sufficiency: assume (i),(ii). Then |H|=1 by the orthogonal basis reconstruction. Choose any unit cubic root p of −C conj(d)/(a+b d) (unit right side). Set q=p d,r=Hp,l=r f. All modes are unit and second cubic equation holds by (ii). The incident harmonics follow by multiplying back, dividing only by nonzero modes. Construct real triples via literal inverse cyclic Fourier, e.g. x_i=a+p ω^(−i)+conj p ω^i, y_i=b+q ω^(−i)+conj q ω^i, and V analog, with ω=e^(2πi/3). The sign convention gives the native mode x=(2x0−x1−x2)/6+i√3(x1−x2)/6 exactly p. The nonzero Fourier mode of x²+y² is 2(a p+b q)+conj(p²+q²)=0 by harmonic and p²+q²=2Cpq. Thus x²+y² constant; its mean is a²+b²+4, so with t²+s²=2−a²−b² every actual row has squared quaternion norm six. The incident physical flatPair gates hold by unit modes and mean gates. Same for V. The literal relative centered term then has h=H and R_A,R_F recovered exactly; B,D are fixed by means; A,F exactly chosen signs, so both mean equations hold.

All phase choices, after fixed mean/intercept/covariance shape, now finite; at most four h possibilities, each with three p roots differing only by simultaneous cyclic row shift. These are genuine exact solutions of the *mean gates*, not a sufficient condition for relative nonzero-frequency flatness or complete MUB6. Remaining physical nonconstant Fourier gates can now test only the finitely determined candidates without arbitrary continuous phase scanning. This is a stronger phase-elimination interface than norm dichotomy or merely prescribing an ellipse: the same reconstructed H must satisfy its complex cube, and pure ellipse inclusion alone is not sufficient.

## 4. Exact arithmetic and outstanding claims

An independent exact algebra review confirmed the orthogonality, semiaxis lengths, weighted support inequalities, covariance separation, complex cubic phase equation and inverse Fourier reconstruction under the literal incident harmonic. Supplemental exact rational arithmetic used sixteen rational unit-circle points and checked 2,304 panels, including 384 degenerate axes and 1,920 inverse phase recoveries; all 21,507 checks passed. These controls are not the basis of the general proof, which uses exact identities and inequalities.

This is written mathematics. The complete fixed-parameter inverse reconstruction and the weighted support theorem are not asserted to be natively formalized here; the main repository owns native definitions and frozen coverage. No claim is made about the full relative nonconstant modes, unrestricted exactly-two chart or general MUB6 solution.

## 追加锚（本行以下为增补区）

## Dec 28 continuation: complete relative nonconstant Fourier phase test

Author contribution: Alexa, MUB research line, 28 December 2026.

The preceding mean-plane criterion is not sufficient for the remaining nonconstant Fourier gates, as the [strict mean-only counterexample](MUB_STRICT_MEAN_ONLY_COUNTEREXAMPLE.md) establishes. The native [relative mean ellipse](https://github.com/the-omega-institute/trureturing/blob/46dc40ad508c3e9e71428575b993d728dc8e009f/D5/S3/Quantum/FourierCircuit/KramersRelativeMeanEllipse.lean) gives the exact cubic phase. This continuation folds all relative nonconstant gates into the same phase constraint, yielding an exact phase-free algebraic completion test at fixed shape. It does not rewrite any earlier statement.

## 5. Fixed strict incident shape and actual phase cube
For actual U_i=(x_i,−t,s,y_i), V_i=(z_i,−v,u,w_i) of squared norm six, define means a=mean x,b=mean y,c=mean z,e=mean w, unit modes p,q,r,l. Let d=conj p*q=C+iS, f=conj r*l=E+iT, h=conj p*r. Then d,f,h unit, q=p d,r=p h,l=p h f. Assume strict chart C,E nonzero and |C|,|E|<1 (hence S,T nonzero); fixed mean gates t²+a²=s²+b²=v²+c²=u²+e²=1 and covariance identities a²+b²+2Cab=C²,c²+e²+2Ece=E². These ensure mixed coefficients m=a+b d,n=c+e f have moduli |C|,|E| respectively, nonzero.

The native actual harmonic/cube implies
p³=−C conj(d)/m,
h³=κ:= E d conj(f) m/(C n) (unit),
conj(p)^3=λ:=−d m/C.
No independent continuous phase remains. Conversely any unit h with h³=κ, choose any cubic root p of −C conj(d)/m and take q,r,l as above. The harmonics and fixed mean gates reconstruct literal Incident triples by inverse normalized Fourier; row norms six follow as prior source theorem. All three choices of p differing by cube roots are the simultaneous cyclic row shifts of the same incidence. The three comparison h roots correspond to independently shifting V rows relative to U.

## 6. Complete literal relative nonconstant mode formulas
Write W_i=star(U_i)*V_i=(A_i,B_i,D_i,F_i) in real, I,J,K components. Literal quaternion multiplication:
A_i=x_i z_i+y_i w_i+t v+s u,
B_i=−v x_i+u y_i+t z_i−s w_i,
D_i=u x_i+v y_i−s z_i−t w_i,
F_i=x_i w_i−y_i z_i+t u−s v.
Mean B=B0=−v a+u b+t c−s e, D=D0=u a+v b−s c−t e. Define M=(t−i s)(v+i u)+(a−i b)(c+i e), X=1+conj(d) f,Y=f−conj(d). Mean A=A0(h)=Re M+X h+conj X·conj h (real); F=F0(h)=Im M+Y h+conj Y·conj h. Identity (Re M)^2+B0²+D0²+(Im M)^2=4 exact.

The normalized nonzero mode of real pointwise product x z is a r+c p+conj(p r) via cyclic length-three Fourier convolution. Therefore the *literal* nonconstant modes divided by the same unit p are:
A1(h)=(mode A)/p= c+e d + h(a+b f) + λ conj(h)(1+conj(d)conj(f)),
B1(h)=(mode B)/p= −v+u d + h(t−s f),
D1(h)=(mode D)/p= u+v d − h(s+t f),
F1(h)=(mode F)/p= e−c d + h(a f−b) + λ conj(h)(conj(f)−conj(d)).
The division only removes a common unit, preserving every norm square and area of the physical pairs. These are Laurent profiles in h with exponents −1,0,1; no remaining p. This formula is a new exact nonconstant-mode bridge to the protected actual physical model, not independent abstract amplitudes.

Full relative flatPair mass six on (A,B) and (D,F) is equivalent to the following six real gates:
gα0=A0²+B0²−6; gβ0=D0²+F0²−6;
gαarea=Im(A1 conj B1); gβarea=Im(D1 conj F1);
gαamp=|A1|²+|B1|²−6; gβamp=|D1|²+|F1|²−6.
All must vanish. For real row profiles X,Y, the two physical nonzero norm squares of mode X+i mode Y and conjugate(mode X)+i conjugate(mode Y) have average |mode X|²+|mode Y|² and difference ±4 Im(mode X conj mode Y). So the six gates are exactly equivalent, not merely necessary.

Further one amplitude is redundant when BOTH mean gates hold. Each relative row norm²=36 by quaternion norm multiplication (actual U,V each norm²=6). Averaging the three rows and literal Parseval gives
36=A0²+B0²+D0²+F0²+2(|A1|²+|B1|²+|D1|²+|F1|²).
If both means gates vanish, nonconstant four squares sum12; hence gαamp+gβamp=0. We retain five gates: both means, both areas, alpha amplitude. The beta amplitude automatically follows. No equality of offsets or affine-collinearity hypothesis.

## 7. Gate-by-gate exact linearization on the physical cubic
For any complex Laurent profile z(h)=z_-h⁻¹+z0+z_+h, with |h|=1, conjugation exchanges exponent signs. Product z(h)conj(w(h)) has coefficients p_j=Σ_{k−l=j} z_k conj(w_l) for j=−2,…,2. For norm square take w=z; the nonnegative exponent coefficients are p0=|z_-|²+|z0|²+|z_+|², p1=z_+conj z0+z0 conj z_-, p2=z_+conj z_-. For an area gate Im(z conj w), coefficients g_j=(p_j−conj(p_−j))/(2i). Real gates have g_−j=conj g_j and real g0. Constant subtractions and sum of profiles implement the listed laws exactly. For mean A0,F0, they are real Laurent profiles, so their squares are their norm squares.

Thus each of five gates is explicitly
g(h)=g0+2Re(g1 h+g2 h²),
where g0,g1,g2 depend only on fixed shape coordinates. On native phase h³=κ, since h unit, h²=κ conj h. Hence all gates reduce EXACTLY to
g(h)=g0+2Re(G h), G=g1+conj(κ g2).
Write h=x+i y, then g0+A x+B y=0 where A=2Re G, B=−2Im G. This is a five-row real linear system, coefficients rational in fixed real mean/intercept/covariance components (complex division can be cross-multiplied using nonzero known norm denominators). This is not a relaxation: both directions under the actual unit cubic hold.

## 8. Phase-free necessary and sufficient rank alternatives
For fixed shape satisfying section 5, form N=[A_i,B_i] (five-by-two real coefficient matrix) and g=(g0_i).
**Theorem 8.1 (Exact full relative Fourier completion at fixed shape).** The following polynomial alternatives give an iff test for existence of actual U,V with that shape and BOTH complete physical relative flatPair gates.

* Rank N=2: choose any two rows i,j with Δ=A_i B_j−A_j B_i≠0; define X0=B_i g_j−B_j g_i, Y0=A_j g_i−A_i g_j. All five equations require g_k Δ+A_k X0+B_k Y0=0. Further require X0²+Y0²=Δ² and (X0+iY0)^3=κ Δ³. These are exact polynomial equalities after known nonzero coefficient denominators cleared. If all hold set h=(X0+iY0)/Δ. No signed relative-mean square roots or phase search; unique candidate. Conversely actual solution satisfies these by Cramer.

* Rank N=1: pick any row i with G_i≠0. Require every augmented row (g_k,A_k,B_k) proportional to (g_i,A_i,B_i), equivalently all 2×2 minors of the five-by-three augmented matrix vanish. Then one affine line remains, Re(G_i h)=z0:=−g_i/2. Let D0=|G_i|²−z0², M0=3z0²−D0. Require D0≥0, Re(G_i³ κ)=z0³−3z0 D0, and [Im(G_i³ κ)]²=M0² D0. These conditions are equivalent to a unit cubic root h on the affine line: write z=G_i h=z0+i w, then w²=D0 and cubic real part and imaginary coefficient are exactly shown. If M0≠0 choose w=Im(G_i³κ)/M0, square equation gives w²=D0; if M0=0 the imaginary equation is zero and either real sqrt sign w suffices. Set h=z/G_i. This gives at most two candidates, and has no radicals in the existence test. All actual gate solutions satisfy it.

* Rank N=0: all G_i=0. If any g0_i≠0, impossible. If all g0_i=0, all three unit cubic roots would satisfy both mean gates. In strict chart this is impossible, as now proved. Average over the three cubic roots: Σ h=Σ h²=0, so constant mean-gate residuals are
gα0,constant=(Re M)²+B0²+2|X|²−6,
gβ0,constant=(Im M)²+D0²+2|Y|²−6.
Sum =4+(L+K)/2−12=8ST, because L=4|X|²,K=4|Y|², L+K=16(1+ST). This is nonzero for strict S,T≠0. Thus rank zero inconsistent. (This only requires nonzero handedness product, not noncritical offsets.)

Sufficiency in first two rank cases: choose constructed unit h with h³=κ; reconstruct actual literal U,V from cubic root p as in section 1. All five affine equations vanish, hence all five true Laurent gates by section 7; redundant sixth follows actual unit row Parseval. Thus every full actual physical relative gate is satisfied, not merely those of the mean plane. Necessity follows from actual modes. This theorem is exact full normalized Incident gate completion for fixed shape; additional all-distinct Born profile and frame-level normal-rank/compatibility filters for original dimension-six quartet remain to be imposed.

## 9. Relative cyclic-phase restrictions
**Corollary 9.1 (Strict comparison-phase multiplicity).** The same average identity yields additional strict conclusions about comparison choices, without relative nonzero-mode assumptions. The three unit cubic roots correspond to actual relative cyclic row shifts with same incident shape. Their total relative mean squared norms sum 3(12+8ST)=36+24ST. If all three satisfy both relative mean gates, each total=12, impossible since ST≠0. If two satisfy both mean gates, the third actual relative mean norm² is 12+24ST≥0. Hence ST≥−1/2 is necessary for two distinct mean-gate-compatible comparison phases. In the entire opposite-handed region ST<−1/2, at most one comparison phase can satisfy even the mean gates. This is not the previous small-mean or axis-angle exclusion; it is a global shape-dependent uniqueness constraint. If the third mean norm squared zero at ST=−1/2, the third has all four mean components zero; no claim about whether that boundary is realizable.

## 10. Exact arithmetic and outstanding claims

Independent mathematical review passed. Supplemental exact rational and multiquadratic arithmetic tested 24 actual strict physical incident pairs drawn from 136 rational strict shape choices, 72 literal cyclic alignments, and 256 exact rank-one cubic scalar controls. All 2,104 checks passed. Literal quaternion multiplication and direct normalized three-row Fourier coefficients independently matched all mode formulas, all six Laurent and affine residuals, the exact row norm and Parseval relation, and the three-phase mean average. These finite controls verify identities and signs; the general theorem follows from the analytic algebraic proof, not statistical inference.

The full fixed-shape phase-free criterion is written mathematics. Native formalization of the new full-mode reduction, gate equivalence, rank tests and reconstruction remains outstanding here. The remaining shape-variable elimination, physical frame attachment, distinctness filters and unrestricted dimension-six MUB existence are not claimed solved.

## 追加锚（本行以下为增补区）

## Dec 28 continuation: a single scalar eliminant and generic infeasibility

Author contribution: Alexa, MUB research line, 28 December 2026.

The preceding complete fixed-shape affine gate criterion admits an additional rank-independent scalar form. This gives a precise analytic restriction on every strict incident shape branch, without assuming that all shapes fail. It uses the earlier [near-maximal incident mean disk obstruction](MUB_NEAR_MAXIMAL_MEAN_PLANE.md), natively proved in [KramersNearMaximalMean](https://github.com/the-omega-institute/trureturing/blob/46dc40ad508c3e9e71428575b993d728dc8e009f/D5/S3/Quantum/FourierCircuit/KramersNearMaximalMean.lean).

## 11. One explicit scalar eliminant
**Theorem 11.1 (Scalar phase eliminant).** For given strict physical mean/intercept/covariance shape, let unit κ be the determined relative phase cubic and five real affine gates
g_i(h)=c_i+G_i h+conj(G_i) conj h
on the unit circle. Exactly the three roots h³=κ are admissible relative physical comparison phases, each unit and pairwise distinct (κ≠0). The previous complete literal phase theorem says full relative flatPair exists for that shape iff some of these roots annihilates all five gates.

On h³=κ, conj h=h²/κ. Define the reduced norm-square sum polynomial F(h)=Σ_i (c_i+G_i h+(conj G_i/κ)h²)^2 modulo h³−κ. At each actual root, the five gate values are real; hence F(h)≥0 and F(h)=0 iff all gates zero.

Set
 u=Σ_i (c_i²+2|G_i|²) ∈R,
 v=Σ_i (2c_i G_i+conj(G_i)^2/κ) ∈C.
Expanding all squares and folding h³=κ, h⁴=κ h gives
F(h)=u+v h+(conj v/κ)h².
Here |κ|=1 is used in the second coefficient identity. The determinant of multiplication by F in C[h]/(h³−κ), in basis (1,h,h²), is the determinant with columns (u,v,w), (κw,u,v), (κv,κw,u), w=conj v/κ. Exact expansion gives
Δ=u³+κ v³+κ² w³−3κ u v w
 =u³+2 Re(κ v³)−3u|v|².
Since h³−κ has three distinct roots, evaluation at them is a vector-space isomorphism (invertible Vandermonde); multiplication by F is diagonal on evaluations with entries F(h_j). Thus Δ=∏_{j=0}² F(h_j)≥0. Equality holds iff some gate-complete phase exists. This is a single explicit REAL scalar exact polynomial/rational criterion with no rank cases, h variable, angular sampling or relative-mean square roots. Strict shape denominators are nonzero (C,E, mixed mean coefficients and κ); clearing their squared moduli with sufficient positive powers yields an equivalent polynomial equality in the real shape coordinates. No full frame distinctness/normal-rank claim.

## 12. Every strict sign branch is generically infeasible
**Theorem 12.1 (Proper analytic relative-gate locus).** Take strict interior incident mean coordinates (a,b) with (a,b)≠(0,0), |a|,|b|<1. Fix four signs: real covariance branch σ=±1, handedness sign τ=±1, physical intercept signs independently. The actual mean/covariance identity uniquely gives
C_σ(a,b)=ab+σ√(a²+b²+a²b²),
S=τ√(1−C²),
t=sgn_t √(1−a²), s=sgn_s √(1−b²).
Require |C|<1 (therefore S≠0). C has sign σ and is nonzero. Each branch is an open real-analytic parameter domain Ω_σ in R², and all shape coefficients are real analytic there. These domains are path-connected: let (a,b) be any point, m²=a²+b²>0,P=ab. Along scaling (ra,rb), 0<r≤1,
|C_σ(ra,rb)|=r√(m²+r²P²)+σ r²P,
whose derivative is at least
(√(m²+r²P²)−r|P|)^2/√(m²+r²P²)>0.
Thus radial contraction remains legal and preserves all signs. For 0<m≤1/4 every direction lies in Ω_σ: |P|≤m²/2 implies |C|≤m²/2+m√(1+m²/4)≤1/32+5/16<1. The punctured small disk is path-connected, so all branch points connect through it. For a pair of incidents, the product of their sign domains is path-connected and open in R⁴.

The scalar Δ above is a real analytic function on every such product domain (all square-root arguments strictly positive, rational denominators nonzero). It is NOT identically zero: take both nonzero incident means sufficiently small, e.g. norm≤1/4, on either covariance and handedness branch and either intercept signs. Native 3/8 mean-disk no-go rules out both relative mean gates at EVERY physical comparison phase. Every cubic root reconstructs literal Incident rows by the previous strict full phase theorem; hence at each root at least one mean residual is nonzero, so F(h_j)>0 and Δ>0. This works in every sign branch.

Therefore every full physical relative gate-complete shape lies in the zero set of a non-identically-zero real analytic function on its connected branch. In particular this set has empty interior and four-dimensional Lebesgue measure zero. For completeness, analyticity on a connected domain implies if all derivatives vanish at a zero then the analytic function vanishes identically by continuation. At every zero of nonzero Δ choose a nonzero derivative of minimal order m≥1. A derivative of order m−1 is then zero there and has nonzero gradient. Its regular zero set is locally a hypersurface by the real implicit-function theorem, hence measure zero. Countably many multiindices and countably many local charts cover the zero set, establishing the measure-zero assertion without a generic numerical argument.

Restricting to unequal/noncritical offsets and strict frame-to-chart filters cannot enlarge the zero set. If intercept-zero boundary points |a|=1 or |b|=1 are permitted, those are already lower-dimensional coordinate hyperplanes in mean space. Thus even including them does not create a positive-volume feasible locus in the four mean coordinates. The theorem does not assert that the zero set is empty. It identifies one exact algebraic eliminant for all strict normalized physical gate feasibility and proves universal generic infeasibility in every sign branch.

## 13. Exact arithmetic and outstanding claims

Supplemental exact rational arithmetic in Q(√3,i) checked 84 phase panels, including 42 constructed complete affine phases, with 798 checks of coefficient folding, determinant reduction, exact product over the three distinct cubic roots and zero iff a complete phase exists. The analytic nonidentity argument is independent of this finite replay and uses the established near-maximal disk exclusion.

The scalar eliminant and proper analytic locus theorem are written mathematics. No additional native formalization is claimed here. Neither the zero locus itself, the unrestricted exactly-two normal-rank frame chart nor general MUB6 existence is asserted empty.

## 追加锚（本行以下为增补区）


## 14. Two-phase handedness gap for actual Fourier mean gates

Library first: live trureturing dev files KramersRelativeMeanEllipse.lean blob 35a96434bd87a3a012604b7d034b262760099e4d (centered_relative_ellipse, axisL_formula, axisK_formula, ellipse_orthogonal, actual_intercept_mean_norm), KramersFullRelativeModes.lean 38f190ab39b201b4bb1a2c2928d7a7f7195e21f5 (polyMeanA/F, gateMeanAlpha/Beta; their real evaluation at arbitrary unit phase), KramersPhaseRankCriterion.lean aaef9d53aa938da5f0456ed816b78500c2c826e7 (third_unit_cubic_root, existing two_mean_phases_handedness >= -1/2), KramersScalarCyclicCompletion.lean a3fa64b0af7cff271e9e4a9988e341387b5035f0 (#47680). Organization issue search "two mean" "phase" confirms closest record #47678 prior bound; active Kramers/phase search found #47228 dependent-fourth transport registration, no duplicate two-phase stronger bound. No global novelty claim. 
**Theorem 14.1 (Two-phase necessary handedness).** For arbitrary actual Incident pair U,V, if two DISTINCT unit phases h1,h2 satisfying h_i^3=relativeKappa U V evaluate both gateMeanAlpha and gateMeanBeta to zero, then handedness product ST=(covMode U).im*(covMode V).im >= -11/24. In the interval [-1/2,-11/24), at most one cubic alignment can satisfy mean gates. This improves the previous -1/2 bound and eliminates a genuine continuous region of two-phase ambiguity. The bound is sharp in the freely chosen intercept+ellipse relaxation; no actual Incident equality or unrestricted MUB6 assertion.
Proof. Let d=covMode U, f=covMode V, X=1+conj d*f, Y=f-conj d. Define L=4|X|²,K=4|Y|², S0=L+K=16(1+ST). For unit h, the mean Laurent rows have the exact form (a+2Re(Xh))²+b²-6 and (c+2Re(Yh))²+e²-6; a=rawM.re,c=rawM.im,b=mean relB,e=mean relD. This follows directly from polyMeanA/F definitions and normGate_eval; the expression inside each norm is real by conjugation. Actual intercept norm a²+b²+c²+e²=4. The ellipse has orthogonal coefficient directions by ellipse_orthogonal. Both L,K must be nonzero: if L=0 then first mean residual zero gives a²+b²=6 contradicting intercept norm; similarly K. 
Use prior third_unit_cubic_root to set h3=-(h1+h2). The three roots are pairwise distinct and equilateral on the unit circle (Re(h1 conj h2)=-1/2 follows from |h3|²=1). Let R_i=(x_i,y_i)=(2Re(Xh_i),2Re(Yh_i)); then R1+R2+R3=0. The map is injective and can be written diag(sqrt L,sqrt K) times an orthogonal transformation. The input vectors h3 and (h1-h2)/sqrt3 are orthonormal; this follows from norms and real dot product ((h1+h2) dot (h1-h2)=0). Therefore ||R3||²+||R1-R2||²/3=S0. 
The gate equations imply (a+x1)²=(a+x2)² and (c+y1)²=(c+y2)². Thus for each axis independently either same (x1=x2 or y1=y2) or flip (2a=x3 or 2c=y3). Both same impossible by injectivity. If an axis satisfies both algebraic alternatives, any valid classification gives the necessary bound, so no disjointness assumption is needed.
Case BB (both flip): (a,c)=R3/2. At h1, squared mean coordinates sum to ||R1-R2||²/4, because a+x1=(x1-x2)/2 and c+y1=(y1-y2)/2. From the gate equations this equals 12-b²-e²=8+||R3||²/4. Substitute trace identity to get ||R3||²=3S0/4-8. Nonnegative gives S0>=32/3, hence ST>=-1/3. 
Case SB (x same, y flip): x1=x2 implies the h1−h2 direction is annihilated by the X row; orthogonality then implies h3 lies on X axis and y3=0, x3²=L. Thus x1=x2=−x3/2, x1²=L/4, y1=−y2 and y1²=3K/4. y flip gives c=0; second mean gate now e²=6−3K/4 (so K<=8). Intercept gives a²+b²=3K/4−2 (so K>=8/3). First gate expands to 2a x1=8−3K/4−L/4, so its square <= L(3K/4−2). Multiply by 16, substitute L=S0−K, and rearrange EXACTLY:
(32−S0−2K)²−4(S0−K)(3K−8) = 16(K−5−S0/4)²+624−72S0 <=0.
Thus S0>=26/3 and ST>=−11/24. BS follows by swapping L,K and coordinates. Since 32/3>26/3, the latter is universal.
**Proposition 14.2 (Sharpness of the relaxed ellipse problem).** At S0=26/3, L=3/2,K=43/6, choose R1=(sqrt(3/8),sqrt(43/8)), R2=(sqrt(3/8),−sqrt(43/8)), R3=(−sqrt(3/2),0). Their inverse ellipse-scaled unit vectors form an equilateral triple. Choose intercept (a,b,c,e)=(3sqrt(3/8),0,0,sqrt(5/8)), with norm²=27/8+5/8=4. Then at h1,h2, first square equals (4sqrt(3/8))²=6, second square sum=43/8+5/8=6. This saturates ST=S0/16−1=−11/24 in relaxation. Covariance axes can be obtained from unit covariance d,f since |CE|+|ST|<=1 (CE=(L−K)/16=−17/48, ST=−22/48); but the intercept is freely chosen in this test and phase relation to actual independent means remains open. No physical equality claim.

Exact integer replay: 37,249 scaled axis panels, including 25,808 satisfying the quadratic inequality, passed the completed-square identity and bound. Independent mathematical review against the actual ellipse and full relative mode suppliers passed the proof and relaxed equality. Written proof only; no native validation or unrestricted MUB6 settlement.

## 追加锚（本行以下为增补区）

## 15. Exact third-phase gap and physical exclusion of simultaneous flips

Library first: this extends §14 of docs/develop/theory/MUB_RELATIVE_MEAN_ELLIPSE.md, source-theories dev blob 4d7caf7fc4e7d966b49087ed8ba9544c3e155e75, merged #1397 at a24aaa1b5c6ef187d3aad8b81ce316e259948b7a. Actual trureturing dev suppliers in D5/S3/Quantum/FourierCircuit/: KramersTwoPhaseGap.lean (92a8e7da82604164f4df81418a96a65bd3a1d27a; merged #47706, one_same, both_flip, ellipse_frame, mean_alpha_eval_any, mean_beta_eval_any, actual_two_mean_phase_gap), KramersPhaseRankCriterion.lean (aaef9d53aa938da5f0456ed816b78500c2c826e7; third_unit_cubic_root), KramersRelativeMeanEllipse.lean (35a96434bd87a3a012604b7d034b262760099e4d; axisL_formula, axisK_formula, axisL_le_sixteen, axisK_le_sixteen, ellipse_orthogonal, covMode_unit, actual_intercept_mean_norm, rawM), KramersFullRelativeModes.lean (38f190ab39b201b4bb1a2c2928d7a7f7195e21f5; gateMeanAlpha, gateMeanBeta, relativeKappa), KramersAffineYObstruction.lean (24700059ea508438b1bb013ebc6c14dee6b2acf5; covariance, actual_mean_covariance, Incident), KramersNearMaximalMean.lean (449e9e57ff61359e87af8d87d78d258f0eeb8cdf; actual_mean_gates). Current source dev and main dev exact blobs checked. Prior §§13–14, main #47706, active Kramers PRs and search for three mean phases contain rank-zero, two-phase handedness and registration results, not the simultaneous-flip or quantitative third residual theorem below. No global priority claim.

### Theorem 15.1 (actual third-phase separation)

For any actual Incident U,V and any distinct unit complex h1,h2 with h1³=h2³=k (not necessarily the designated relativeKappa), assume both actual gateMeanAlpha/Beta evaluate to zero at h1,h2. Put h3=−(h1+h2); this is the unique other unit root of the same cubic. Then precisely the one-axis repeat and complementary one-axis flip geometry survives (at least one of the two alternatives below, never simultaneous repeats or simultaneous flips). In particular, with Rα=gateMeanAlpha.eval h3 and Rβ=gateMeanBeta.eval h3, 
`max(|Rα|,|Rβ|) ≥ 3(9−√33)/4 > 39/16`.
Thus at most two unit cubic phases satisfy both mean gates; a third phase cannot satisfy them, even approximately within a two-sided residual tolerance 39/16. This includes the strict chart and does not require either handedness coordinate to be nonzero. The constant is sharp in the freely chosen ellipse/intercept relaxation with physical axis caps. No actual Incident attainment, sufficiency of two mean gates for full Fourier compatibility, or unrestricted MUB6 resolution is asserted.

**Setup.** Let d=covMode U, f=covMode V, X=1+conj(d)f, Y=f−conj(d), L=4|X|², K=4|Y|²; actual axis bounds 0≤L,K≤16. Let a=rawM.re, b=mean(relB), c=rawM.im, e=mean(relD). Actual intercept norm a²+b²+c²+e²=4. Let x_i=2Re(X h_i), y_i=2Re(Y h_i). Exact arbitrary unit phase residuals (means, not squared row norm gates) are (a+x_i)²+b²−6 and (c+y_i)²+e²−6 by the protected previous module. L,K>0 because a zero axis together with a zero gate would force a²+b²=6 or c²+e²=6, contradicting intercept norm. The orthogonal coefficient directions give an invertible map diag(√L,√K) times an orthogonal transformation. The two unit frame directions h3 and (h1−h2)/√3 are real-orthonormal: h3=−(h1+h2), norm h3=1, norm h1−h2=√3, and dot product zero. Consequently
x1+x2+x3=y1+y2+y3=0;
3x3²+(x1−x2)²=3L, 3y3²+(y1−y2)²=3K;
3x3 y3+(x1−x2)(y1−y2)=0;
x3²/L+y3²/K=1.
These identities are direct from ellipse_frame and unit phase conic (or the orthonormal frame); the last also follows by squaring the cross equation and substituting the first two squared norms.

Since the first two gates coincide, (x1−x2)(2a−x3)=0, (y1−y2)(2c−y3)=0. For each coordinate, classify as S (repeat) or B (flip). Both S impossible by invertibility and h1≠h2. If a coordinate satisfies both algebraic alternatives, the conclusions of any applicable case remain valid.

**Both flip (BB): exact scalar classification.** Here x3=2a and y3=2c. The first two means yield a+x1=(x1−x2)/2 and c+y1=(y1−y2)/2. Let p=x3²/L, q=y3²/K. Then p+q=1; b²=6−3L(1−p)/4, e²=6−3K(1−q)/4. In particular L(1−p)≤8, K(1−q)≤8. Substitution of a²=Lp/4, c²=Kq/4 into the intercept norm gives
L(3−4p)+K(3−4q)=32.
If p≤1/4, then q≥3/4 and K(3−4q)≤0, whereas L(3−4p)=4L(1−p)−L≤32−L<32, contradiction. Similarly q>1/4. Therefore 3−4p and 3−4q are strictly positive (because p,q each less than 3/4) and sum to 2. Since L,K≤16, their weighted sum equals 32 only if L=K=16. Now 16(1−p)≤8 and 16(1−q)≤8 imply p=q=1/2. Hence a²=c²=2 and b=e=0. The third residuals are both precisely 12: in general the BB residuals are Rα=3x3²−3L/4, Rβ=3y3²−3K/4; with x3²=y3²=8 the claim follows. This proves the exact classification of the BB scalar relaxation, not merely the previous bound L+K≥32/3.

**BB actual impossibility, including critical covariance.** From L=K=16 and exact formulas L=8(1+d.re f.re+d.im f.im), K=8(1−d.re f.re+d.im f.im), infer d.im*f.im=1. Both d,f have unit norm, so their imaginary squares are at most 1 and their product squared is 1. Thus each imaginary square is 1 and both real coordinates vanish. Actual covariance U=d.re=0 and covariance V=f.re=0. By actual_mean_covariance, writing m_x=mean incident x and m_y=mean incident y, m_x²+m_y²+2C m_x m_y=C², hence both means of each incident are zero. Protected actual_mean_gates then gives U.t²=U.s²=V.t²=V.s²=1. The actual intercept is rawM=(U.t−iU.s)(V.t+iV.s) plus the product of the conjugated horizontal/vertical incident means, which vanishes. So a=U.t V.t+U.s V.s, a sum of two real numbers each with square 1. Thus a∈{−2,0,2} and a²∈{0,4}, contradicting BB scalar equality a²=2. No noncritical restriction was used. This rules out simultaneous flips in any actual mean-compatible comparison, even for arbitrary common cubic k.

**One repeat and one flip (SB).** Take x1=x2, 2c=y3; by the cross identity and L>0, x3²=L and y3=0, so c=0. Set P=a²+b²=3K/4−2, from e²=6−3K/4 and intercept norm. Also x1²=L/4, x3=−2x1, y1²=3K/4. Hence 8/3≤K≤8. Expanding the first exact zero gate (a+x1)²+b²=6 gives
Rα=(a+x3)²+b²−6=3L/2+9K/4−24;
Rβ=e²−6=−3K/4.
The same case with coordinates swapped is BS.

Define K0=9−√33, L0=16−K0, P0=3K0/4−2, r0=3K0/4. Here 8/3<K0<4, 0<P0<1, 12<L0<16, r0>39/16 because K0>13/4, equivalent to √33<23/4 (square both sides: 33<529/16).
The exact quadratic identity K0²−18K0+48=0 gives
(32−3K0−L0)²=4L0(3K0−8).
Since the left base 32−3K0−L0=16−2K0 is positive, this is equivalent to 2√(P0L0/4)=6−P0−L0/4; the latter right side (8−3K0/4−L0/4) is positive. Thus (√P0+√L0/2)²=6. Set t0=√(L0/(4P0)), then t0>1/2 (indeed L0>12 and P0<1). Suppose r=max(|Rα|,|Rβ|)<r0. From Rβ formula K<K0 and Rα≤r<r0 gives L<16+K0/2−3K/2. Weighted Young yields
6=P+2a x1+x1² ≤ (1+t0)P+(1+1/t0)L/4
< (1+t0)(3K/4−2)+(1+1/t0)(16+K0/2−3K/2)/4.
The last affine expression has positive slope (3/8)(1+2t0−1/t0)>0 since t0>1/2. At K=K0 its value is (1+t0)P0+(1+1/t0)L0/4=(√P0+√L0/2)²=6. Since K<K0, this contradicts 6≤(strictly smaller than 6). Thus r≥r0. The BS argument is identical after interchange of axes.

### Proposition 15.2 (sharpness in the scalar relaxation)

At L0,K0 take x1=x2=√L0/2, x3=−√L0; y1=√(3K0)/2, y2=−y1, y3=0. After division by the ellipse axes these are the equilateral unit triple, so the frame identities hold. Take a=√P0, b=c=0, e=√(6−3K0/4). Their squared norm is P0+6−3K0/4=4. The two alpha mean gates vanish by (√P0+√L0/2)²=6 and the beta gates by construction. Third residuals Rα=3K0/4 and Rβ=−3K0/4, by L0+K0=16. The relaxation axes are themselves admissible from unit modes: d.im*f.im=0, d.re*f.re=(L0−K0)/16∈(0,1), e.g. d=1 and f.re=(L0−K0)/16 with f.im the positive unit-circle completion. However, the intercept was freely chosen and this is **not** an actual physical Incident pair or compatibility claim.

### Exact rational native-friendly lower bound

For direct formalization no radicals are needed. In SB assume both |Rα|, |Rβ|≤39/16; then K≤13/4 and L≤141/8−3K/2. Young with t=8/3 gives
6 ≤ (11/3)P+(11/32)L
≤ (11/3)(3K/4−2)+(11/32)(141/8−3K/2)
≤ (11/3)(7/16)+(11/32)(51/4)=2299/384<6.
The penultimate bound uses positive K coefficient 143/64. BB gives Rα=Rβ=12 as proved above. Thus the rational strict lower bound follows already in the relaxation, and is native-friendly. (With actual exclusion, BB is absent.)

### Replay and evidence boundary

Exact integer replay over L,K hundredth grid, 1≤100L≤1600 and 267≤100K≤800, checked all 547,970 SB feasible panels against their exact Cauchy inequality (32−3K−L)²≤4L(3K−8), strict rational residual threshold 39/16 by integer comparisons; minimum grid residual 2.445 at L=12.71, K=3.26. Exact BB rational p and K hundredth panels with L calculated by normalized linear identity and b²,e² checked nonnegative, plus the p=3/4 singular case, gave precisely one feasible lattice point p=q=1/2, L=K=16, third residuals 12. Proof is analytic and does not depend on finite replay. Exact theorem and sharpness above are written mathematics (no native claim for sharp radicals). Lean candidate is separately provided for independent compilation. No unrestricted MUB6 settlement.

## 追加锚（本行以下为增补区）

## 16. A uniform one-cubic-phase uniqueness neighborhood around either zero covariance

Library-first exact suppliers queried latest protected trureturing dev: D5/S3/Quantum/FourierCircuit/KramersThirdPhaseGap.lean (1e38da7c490b446cfe8515366e585973477abda5; actual_distinct_phase_axis_repeat, protected #47734), KramersTwoPhaseGap.lean (92a8e7da82604164f4df81418a96a65bd3a1d27a; ellipse_frame, mean_alpha_eval_any, mean_beta_eval_any), KramersRelativeMeanEllipse.lean (35a96434bd87a3a012604b7d034b262760099e4d; axisL_formula, axisK_formula, ellipse_orthogonal, actual_intercept_mean_norm, covMode_unit, rawM), KramersNearMaximalMean.lean (449e9e57ff61359e87af8d87d78d258f0eeb8cdf; actual_mean_gates, relative_mean_imI, relative_mean_imJ), KramersAffineYObstruction.lean (24700059ea508438b1bb013ebc6c14dee6b2acf5; Incident, covariance, actual_mean_covariance), KramersFullRelativeModes.lean (38f190ab39b201b4bb1a2c2928d7a7f7195e21f5; gateMeanAlpha/Beta), KramersPhaseRankCriterion.lean (third_unit_cubic_root). This strengthens §15 (source #1404) with a complete neighborhood theorem. Search organization "MUB critical covariance" returned only #1404 and #47734, no open PR. No priority claim.

### Theorem (actual critical-neighborhood phase uniqueness)

If U,V are actual normalized Incident data and min(|covariance U|,|covariance V|) ≤ 1/1000, then for any supplied cubic k, at most one unit h with h³=k satisfies both literal gateMeanAlpha U V and gateMeanBeta U V. This includes exact zero covariance (where relativeKappa need not be defined as a genuine physical cubic) and a uniform closed noncritical neighborhood. Full compatibility implies the two means, so no two fully compatible cubic phases can occur there. We do not prove a compatible phase exists, rule out a single compatible phase or unrestricted MUB6.

**Proof.** Write r=(covMode U).re, I=(covMode U).im, E=(covMode V).re, J=(covMode V).im, with r²+I²=E²+J²=1. By swapping U,V at the end assume |r|≤1/1000. Write a=mean U.x, b=mean U.y, t=U.t,s=U.s, x=mean V.x,y=mean V.y,T=V.t,S=V.s. Actual covariance and mean gates give
a²+b²+2r ab=r², t²+a²=s²+b²=1;
x²+y²+2Exy=E², T²+x²=S²+y²=1.
Thus (1−|r|)(a²+b²)≤r² and |a|,|b|≤1/500. Because t²,s²≥1−(1/500)²>0, both t and s are nonzero. Choose t0,s0∈{−1,1} of same sign as t,s; then |t−t0|≤ a²≤1/250000 and |s−s0|≤b²≤1/250000.

The actual raw alpha and beta intercepts and two constant means are respectively
Aα=tT+sS+ax+by, Bα=−Ta+Sb+tx−sy,
Aβ=tS−sT+ay−bx, Bβ=Sa+Tb−sx−ty.
Their squared sum is 4. Define criticalized quantities
Aα0=t0T+s0S, Aβ0=t0S−s0T, Bα0=t0x−s0y, Bβ0=−s0x−t0y.
Each actual intercept differs from its corresponding criticalized quantity by at most 2/500+2/250000<1/200. All eight quantities have absolute value at most 2. Their squares therefore differ by at most 1/50. The ideal quantities satisfy
Aα0²+Aβ0²=2(T²+S²)=4−2(x²+y²),
Bα0²+Bβ0²=2(x²+y²),
|Aα0 Aβ0|=|Bα0 Bβ0|=|x²−y²|.
These are immediate from t0²=s0²=1.

Suppose two distinct unit roots h1,h2 on one cubic pass both mean gates. Both semiaxis squares are strictly positive: if one were zero, the corresponding mean gate would use only the associated intercept components, whose squares sum to at most 4, not 6. For each coordinate the difference of the two zero gates factors as (x1−x2)(2a−x3)=0, and analogously for the beta coordinate. The protected §15 physical simultaneous-flip exclusion rules out both flipped branches. If both repeated, ellipse_frame gives x3²=L>0 and y3²=K>0 but 3x3 y3=0, a contradiction. Thus exactly one repeated axis and one flipped axis remain. Rename the repeated raw intercept and constant mean (A,B), flipped raw intercept and constant mean (C,D), and their semiaxis squares (L,K), respectively. The same definitions for A0,B0,C0,D0 mean the corresponding criticalized terms. This is merely a pair swap, so all ideal identities hold with A,B,C,D order. For the repeated coordinate, first two centered values coincide; the frame forces their third value squared L and their individual squares L/4. For the flipped coordinate, orthogonality forces its third value zero, raw intercept C=0, and the other two centered squares 3K/4. Thus defining v=D² and u=(K−L)/4,
A²+B²+v=4, 0≤v≤4,
K=8−4v/3, 0<K≤8,
A² L=(4v/3+u)².
The last identity follows by writing the repeated zero gate as (A+w)²+B²=6 with w²=L/4 and rearranging to 2Aw=4v/3+u, then squaring.
Moreover K=8(1±r E+I J) (depending on which axis flips), |L−K|=16|rE|≤16/1000<1/50, |u|≤1/200, |I|≥99/100 and |I J|≤v/6+1/1000. Because C=0, |C0|≤1/200, so
|A0 C0|=|B0 D0|=|x²−y²|≤1/100.
Consequently at least one of B0²,D0² is at most 1/100, and its corresponding actual squared intercept is at most 3/100<1/20. Therefore either v≤1/20 or B²≤1/20.

**Case v≤1/20.** Here L>7 and |4v/3+u|≤3/40, so A²<(3/40)²/7<1/1000 and |A|<1/25. Hence |A0|≤1/20 and |C0|≤1/200, giving T²+S²=(A0²+C0²)/2<1/100. Thus x²,y²>99/100. Also |I J|≤1/120+1/1000<1/100, so |J|<1/50 and E²>99/100. Writing z=Exy, the exact covariance equality E²=x²+y²+2z and x²+y²≤2 imply |z|≤3/5 (indeed z lies between −0.505 and −0.49). However z²=E² x² y²>(99/100)³>9/25, a contradiction.

**Case B²≤1/20.** Let w(v)=(4−v)(8−4v/3)−16v²/9 =32−40v/3−4v²/9. The exact repeated identity gives
w(v)= B² K + A²(K−L) + (8/3)vu+u².
The absolute value is at most 8/20+4/50+ (8/3)4/200+1/200² <1. Since w decreases for v≥0 and w(2)>1, w(12/5)<−1, one must have 2<v<12/5. Writing m=x²+y², the ideal identity B0²+D0²=2m and the square differences give |2m−(B²+v)|≤1/25. Consequently 49/50<m<5/4. Since |x²−y²|≤1/100, both x²,y²>12/25. The axis bound |I J|≤2/5+1/1000 and |I|≥99/100 imply |J|<5/12, so E²>4/5. Again z=Exy satisfies E²=m+2z, hence |z|≤2/5 (indeed z lies between −9/40 and 1/100), yet z²=E² x² y²>(4/5)(12/25)²>4/25, a contradiction.

For the other orientation V near-critical, exchange U,V. The relative quaternion swaps to its conjugate, so each mean norm gate is invariant under swapping arguments and complex conjugating its phase. Directly rawM(V,U)=conj rawM(U,V), the constants mean relB and mean relD change sign, ellipseX(f,d)=conj ellipseX(d,f), and ellipseY(f,d)=−conj ellipseY(d,f). Therefore using h↦conj h and k↦conj k preserves gate zeros and phase distinctness. Apply the same proof. ∎

Independent WSS mathematical reviewer checked all inequalities and the case split, including the exact offset identities, and reported PASS. The constant 1/1000 is a conservative exact rational uniform radius, not claimed optimal. This is stronger than excluding the exact critical point and closes the entire phase-multiplicity gap in this near-critical region. Independent mathematical verification and native kernel checks (where actually reported) are still distinct from global MUB6 settlement.

## 追加锚（本行以下为增补区）

## 17. A global structural reduction of the two-physical-phase locus

This substantially extends §16 (near-critical uniqueness) to the generic strict physical Fourier chart away from all four critical covariance endpoints. Latest source-theories dev exact manuscript blob 59bf5d30cfa3f5cf881c0dffd650dfea491b5405; prior native suppliers D5/S3/Quantum/FourierCircuit/KramersRelativeMeanEllipse.lean (35a96434bd87a3a012604b7d034b262760099e4d: actual_incident_phase_cube, actual_relative_phase_cube, axis formulas, rawM and centered ellipse), KramersFullRelativeModes.lean (38f190ab39b201b4bb1a2c2928d7a7f7195e21f5: actual_relative_kappa, actual_incident_lambda, mean gates), KramersTwoPhaseGap.lean (92a8e7da82604164f4df81418a96a65bd3a1d27a: ellipse_frame, mean evaluations), KramersThirdPhaseGap.lean (1e38da7c490b446cfe8515366e585973477abda5, #47734: actual_distinct_phase_axis_repeat), KramersNearMaximalMean.lean (449e9e57ff61359e87af8d87d78d258f0eeb8cdf: actual mean gates and four relative mean formulas), KramersAffineYObstruction.lean (24700059ea508438b1bb013ebc6c14dee6b2acf5: Incident, actual_mean_covariance), and KramersCriticalPhaseUniqueness.lean (previous §16). No competing MUB Fourier open PR returned from organization search. Scope is actual physical cubic, not arbitrary supplied k; no global priority or unrestricted MUB6 claim.

### Theorem 17.1 (strict non-diagonal two-phase rigidity)

Take strict literal Incidents U,V, with covariance modes d=C+iS and f=E+iT, so 0<|C|,|E|<1. Suppose two distinct unit phases on the *physical cubic* h³=relativeKappa(U,V) satisfy both exact relative mean gates. Assume neither incident mean lies on a diagonal, i.e. |mean U.x|≠|mean U.y| and |mean V.x|≠|mean V.y|. Then:

- If the horizontal centered coordinate repeats, either d=f, or the flipped vertical constant mean B_beta=mean(relD U V) vanishes, the vertical semiaxis square K is exactly 8, and the repeated horizontal semiaxis square satisfies
  0<L≤24−16√2.
  In the latter case C E=S T=L/16−1/2<0, so both covariances and handedness have opposite signs.
- If the vertical centered coordinate repeats, either d=−conj(f), or the flipped horizontal constant mean B_alpha=mean(relB U V) vanishes, L=8 exactly, and 0<K≤24−16√2. Here C E=1/2−K/16>0, S T=K/16−1/2<0.

In particular, except for exact covariance mode matching/reflection or diagonal incident means, all same-handedness double-phase configurations are impossible. Even in the opposite-handed chart, the surviving necessary locus is a specific equality submanifold with a short repeated-axis cap. This is a necessary obstruction for two actual full compatible phases as well as the mean-only pair; it is not sufficient and does not establish that any surviving phase exists.

### Proof, horizontal repeat

Write U means a,b and constants t,s; V means c,e and constants v,u (as §1, so v²+c²=u²+e²=t²+a²=s²+b²=1). For this proof let
A=t+ia, B=s+ib, G=v+ic, H=u+ie,
all four unit complex offset circles. Denote the actual raw real and imaginary intercepts by A0,F0 and the phase-independent imaginary I,J means by B0,D0. Then
A0=Re(conj A G+conj B H), B0=Im(conj A G−conj B H),
F0=Re(conj A H−conj B G), D0=−Im(conj A H+conj B G).
The four squared intercepts sum to 4 by the protected quaternion norm theorem.

By §15, precisely one centered axis repeats; for horizontal repeat the missing third root h3=−(h1+h2) lies at a horizontal ellipse endpoint. Both axes are positive, F0=0, and the two accepted phases have centered horizontal mean −2 cos Δ and centered vertical mean of squares 3K/4, with the Δ convention established below. Consequently D0²=6−3K/4.

Choose half-covariance unit modes z=exp(iθ), w=exp(iφ) with z²=d,w²=f and h3=z conj(w). Such a choice is possible because X=1+conj d f≠0 and X h3 is real, so h3²=conj X/X=d conj f. Set Σ=θ+φ, Δ=φ−θ, Z=cos²Δ and W=sin²Σ. Then L=16Z, K=16W, Z>0, W>0; E C=Z−W, S T=Z+W−1. The third horizontal mean is 4 cos Δ, so its repeated values are −2 cos Δ. The physical cubic is essential: if p is U's literal unit first mode, then the V mode p h3 at the missing root obeys the same shape-determined V cubic as its actual mode. Thus p z=(p h3)w=:j. The two actual incident harmonics give
a conj z+b z=C Q, c conj w+e w=E Q,
where Q=−conj(j)^3=P+iR is unit. In particular,
a+b=C P/cosθ, b−a=C R/sinθ;
c+e=E P/cosφ, e−c=E R/sinφ.
All sine and cosine denominators here are nonzero in the strict chart. The non-diagonal assumption makes P,R nonzero. Our aim is to show the claimed conclusions when d≠f, equivalently sinΔ≠0.

**Case I: D0≠0.** Since F0=0, the two unit numbers conj A H and conj B G have equal real parts. Their imaginary parts are equal or opposite; the nonzero D0 excludes the opposite choice. Hence for a common unit complex number p0+iq0 (p0²+q0²=1),
G=(p0+iq0)B, H=(p0+iq0)A, D0=−2q0,
A0=2p0 Re(conj A B), B0=2p0 Im(conj A B).
In particular q0≠0. The flipped mean gate gives 4q0²=6−12W, or p0²=3W−1/2; since q0≠0, W<1/2.

Adding and subtracting the transformed means and using the common harmonic gives
q0(t+s)=P(E/cosφ−p0 C/cosθ),
q0(t−s)=R(E/sinφ+p0 C/sinθ).
Multiply and use (t+s)(t−s)=t²−s²=b²−a²=(a+b)(b−a). Cancel nonzero PR to get
(E/cosφ−p0 C/cosθ)(E/sinφ+p0 C/sinθ)=(1−p0²)C²/(cosθ sinθ).
Expand, cancel p0², and multiply by the nonzero half-angle denominators:
p0 CE sinΔ = C² cosφ sinφ−E² cosθ sinθ = (T−S)(1+ST)/2.
Since T−S=2cosΣ sinΔ and sinΔ≠0,
p0=cosΣ(1+ST)/(CE).                                    (17.1)
Thus p0²(CE)²=(1−W)(CE+2W)².

We also need the sign of A0 cosΔ, not merely its magnitude. Set Δ0=Re(conj A B)=ts+ab. The previous sum/difference equations show
(t+s)²+(a+b)²=P² U_+, (t−s)²+(b−a)²=R² U_-,
where
U_+=[C²/cos²θ+E²/cos²φ−2p0 CE/(cosθ cosφ)]/q0²,
U_-=[C²/sin²θ+E²/sin²φ+2p0 CE/(sinθ sinφ)]/q0².
Both coefficients are strictly positive, as P,R,C are nonzero. The two equations are 2+2Δ0=P² U_+, 2−2Δ0=R² U_-; with P²+R²=1 this gives
Δ0=(2/U_+ +2/U_-−1)/(2(1/U_-−1/U_+)).
To check the denominator and simplify exactly, take x=tanθ,y=tanφ, z0=xy, D=(1+x²)(1+y²), B*=(1−x²)(1−y²), all strict denominators nonzero. Using (17.1) one directly expands
q0²=(x+y)²(D−4)(D−4z0²)/(B*²D),
q0² U_+=(x+y)²(D−4)/D,
q0² U_-=(x+y)²(D−4z0²)/(z0²D).
As q0²,U_±>0, neither D−4 nor D−4z0² is zero. Therefore
1/U_+=(D−4z0²)/B*², 1/U_-=z0²(D−4)/B*².
Their difference is D(z0²−1)/B*². Since C+E=2cosΣ cosΔ≠0 (W<1/2,Z>0), and C+E=2(1−z0²)/D, this difference is nonzero. Substitution into Δ0 gives
Δ0=[2D(1+z0²)−16z0²−B*²]/[2D(z0²−1)].
Use CE=B*/D, ST=4z0/D, D+B*=2(1+z0²) to obtain
Δ0=−N/(C+E), N=1+CE−(CE)²−(ST)².
Combining with (17.1) and cosΣ cosΔ=(C+E)/2 proves
2 CE p0 cosΔ Δ0=−(1+ST)N.                             (17.2)

Now all signs follow rigorously without radicals. If CE≥0, then CE=Z−W≤1−W and 1+ST=CE+2W. The difference
(1−W)(CE+2W)²−(CE)²
=W[CE(4(1−W)−CE)+4(1−W)W]>0,
contrary to (17.1), p0²≤1. Hence −W<CE<0. With α=−CE∈(0,W), (17.1) gives p0²>1−W because 2W−α>α, and p0²=3W−1/2 consequently gives W>3/8. Also ST=2W−α−1<0 and |ST|<1−W. Therefore
N=1−α−α²−(ST)²>1−W−W²−(1−W)²=W(1−2W)>0.
Since 1+ST=Z+W>0 and CE<0, (17.2) implies p0 cosΔ Δ0>0.

But horizontal compatibility demands
(A0−2cosΔ)²+B0²=6,
A0²+B0²=4p0².
So −8p0 cosΔ Δ0=6−4p0²−4Z=2+4q0²−4Z>0 because Z<W<1/2. This contradicts the positive sign just proved. Thus D0≠0 is impossible in the stated nonmatching, non-diagonal strict chart.

**Case II: D0=0.** Then F0=0 gives conj A H=conj(conj B G), hence G H=A B. Choose a unit offset rotation p0+iq0=conj A G so
G=(p0+iq0) A, H=(p0−iq0) B.
If q0=0, then c=p0 a,e=p0 b. The common harmonic equations with P,R nonzero imply E/cosφ=p0 C/cosθ and E/sinφ=p0 C/sinθ. Division yields tanφ=tanθ, hence f=d, excluded. Thus q0≠0.

The flipped mean gate now gives K=8 or W=1/2. The transformed means give
q0(t−s)=P(E/cosφ−p0 C/cosθ),
q0(t+s)=R(p0 C/sinθ−E/sinφ).
Multiply, cancel PR, and use (t−s)(t+s)=(a+b)(b−a):
(E/cosφ−p0 C/cosθ)(p0 C/sinθ−E/sinφ)=(1−p0²)C²/(cosθ sinθ).
Expanding and cancelling p0² now gives
p0 CE sinΣ = C² cosφ sinφ+E² cosθ sinθ = (T+S)(1−ST)/2.
Here sinΣ≠0 and T+S=2sinΣ cosΔ, so p0=cosΔ(1−ST)/(CE).
Since W=1/2, CE=ST=Z−1/2. The unit bound p0²≤1 yields
Z(3/2−Z)²≤(Z−1/2)².
Equivalently (Z−1)(4Z²−12Z+1)≤0. As d≠f gives Z<1, the quadratic must be nonnegative. For 0<Z<1 this is precisely Z≤3/2−√2. Thus L=16Z≤24−16√2 and both CE=ST=Z−1/2<0.

### Vertical repeat reduction

Right-multiply every V scaled quaternion row by the unit K quaternion. In coordinates this maps (x,−t,s,y) to (−y,s,t,x), i.e. V' has x'=−y, y'=x, t'=−s, s'=t. It preserves squared row norms and exchanges the two literal incident flatPair gates up to harmless coordinate signs. Its covariance mode is −conj(f); its first mode is −mode(V.y), so supplied relative phases transform by h'=−h f. Its actual physical cubic transforms accordingly (or by reconstructing the same cyclic row shifts), thus two physical roots remain two physical roots. The relative quaternion coordinates become (−F,D,−B,A), so the two relative mean gates swap, and the formerly repeated beta axis becomes the repeated alpha axis. The diagonal-magnitude condition is invariant. Apply the horizontal theorem to U,V'; replacing f' by −conj f yields the second claimed alternative, with axis squares exchanged. ∎

### Evidence and boundary

This is a complete written obstruction for the specified strict physical two-phase locus, and a necessary reduction for full Fourier compatibility. It includes all non-diagonal means and all nonmatching strict covariance modes, not just a small perturbation radius. The exact matching/reflection and diagonal branches are retained, and the surviving K=8 or L=8 equality branch has not been shown infeasible. No claim of a full MUB6 result, full rank-two chart exclusion, or sufficiency of the remaining branches is made. The half-angle/harmonic elimination is analytic; exact rational symbolic controls separately validate the factorizations and scalar sign steps, and native scalar components are identified separately.

Exact native supplier KramersCriticalPhaseUniqueness.lean latest protected dev blob daee5508c1941b936088cac3d65efabe2c805607 (#47754); preceding suppliers unchanged. Author exact symbolic/replay PASS: 8 symbolic rational identities, 49,972 strict rational half-angle pairs, 12,872 offset-dot controls, 49,972 same-product controls, 8,526 sign panels. Native Lean4.35 compiled without warnings, EXIT0 standard axiom set [propext, Classical.choice, Quot.sound] for sign obstruction, cap and actual_horizontal_half_mode_exists. The native module supplies the literal actual common harmonic attachment and scalar contradiction endpoints, not yet the entire intermediate tangent/offset elimination or vertical symmetry of the written theorem.

**17.2. Lower edge of the surviving axis window.** In the retained D0=0 branch, F0=0 also holds, so A0²+B0²=4. The repeated mean gate (A0−2cosΔ)²+B0²=6 gives −4 A0 cosΔ=2−4Z. Squaring and using A0²≤4 yields (2−4Z)²≤64Z, equivalently Z²−5Z+1/4≤0. Since 0<Z<1, necessarily Z≥5/2−√6. Hence the actual surviving generic branch has the closed window 40−16√6≤L≤24−16√2, with K=8, or the symmetric switched window for K with L=8. This lower bound is an additional necessary restriction; neither endpoint is claimed attained in the actual chart.

Independent proof audit PASS, actual supplier blobs verified: physical cubic half-angle, common harmonic, both strict sign cases, exact axis-cap factor, and right-unit K rotation. For each supplied unit h, the transformed X'h'=-Yh and Y'h'=Xh identically; the raw intercepts transform as (-F0,D0,-B0,A0), so gates swap for every physical root, not just a sampled one. 39,204 rational tangent identities and 38,102 reciprocal simplifications independently passed. No unrestricted MUB6 statement.

## 追加锚（本行以下为增补区）


## 18. Full nonconstant gates eliminate the strict non-diagonal two-phase chart

Library-first source dev: MUB_RELATIVE_MEAN_ELLIPSE.md blob 8e56259776f1baf0de7990a0f1ea8aca5e8f7bda (includes §17.2 and independent review). Current protected native KramersTwoPhysicalPhaseRigidity.lean blob 9b101a54b02fc75a708cf899562a2798569b6aac (#47774), KramersFullRelativeModes.lean blob 38f190ab39b201b4bb1a2c2928d7a7f7195e21f5 (literal ampD, ampF, gateAreaBeta, actual_five_gates_iff), KramersThirdPhaseGap and KramersCriticalPhaseUniqueness as previously linked. Organization MUB Fourier open PR search empty; trureturing-books search returned no additional Kramers MUB Fourier supplier.

### Theorem 18.1
In the strict physical chart (0<|C|,|E|<1), suppose neither incident mean is diagonal. At most one physical relative cubic phase can satisfy **all** relative Fourier flatness gates. In fact, if a pair of distinct physical phases passes both mean gates, neither can satisfy the pair consisting of beta nonconstant area and beta amplitude conditions in the repeated-alpha orientation; in the repeated-beta orientation exchange the alpha and beta planes. The exact covariance-mode matching branch is excluded even for diagonal incident means provided two distinct phases pass both mean gates. No conclusion on existence of a single full phase, diagonal nonmatching chart, or unrestricted MUB6.

**Horizontal nonmatching branch.** Apply §17.1 after the one-repeat/one-flip reduction; notation exactly as there. Then F0=D0=0, W=1/2, G=(p0+iq0)A, H=(p0−iq0)B. The actual complex product formulas show A0=2p0, B0=2q0 (because conj A G=p0+iq0 and conj B H=p0−iq0). Thus A0²+B0²=4, and the repeated horizontal gate is
−8 p0 cosΔ=2−4Z.
But §17.1 gave p0=cosΔ(1−ST)/(CE), CE=ST=Z−1/2, so
Z(3/2−Z)/(Z−1/2)=(2Z−1)/4.
Multiply the nonzero Z−1/2 and rearrange to 12Z²−16Z+1=0. Since 0<Z<1, the unique solution is
Z=(4−√13)/6.
This collapses the entire remaining short-axis interval to a single algebraic value, not an approximation. Both p0 and q0² now fixed by half-angle signs, and q0²>0.

The following finite exact elimination uses the literal D1,F1 from §6, not the reduced mean-only system. Every possible angle is captured by independent signs of cosΣ,sinΣ=±1/√2, cosΔ=±√Z, sinΔ=±√(1−Z). Compute
C=cosΣ cosΔ+sinΣ sinΔ, S=sinΣ cosΔ−cosΣ sinΔ,
E=cosΣ cosΔ−sinΣ sinΔ, T=sinΣ cosΔ+cosΣ sinΔ.
Simultaneous half-mode negation z↦−z,w↦−w preserves the physical h3 and replaces Q by −Q, already included among its signs. Hence choose cosθ=√((1+C)/2)>0 and sinθ=sign(S)√((1−C)/2); cosφ=cosθ cosΔ−sinθ sinΔ, sinφ=sinθ cosΔ+cosθ sinΔ. Define
A*=C/cosθ, B*=C/sinθ, X*=E/cosφ−p0 A*, Y*=p0 B*−E/sinφ,
U*=X*²/q0²+A*², V*=Y*²/q0²+B*².
The common harmonic and the unmixed offset rotated means of §17.1 imply
a+b=P A*, b−a=R B*, t−s=P X*/q0, t+s=R Y*/q0.
Since t²+s²+a²+b²=2, P²+R²=1, we obtain P² U*+R² V*=4. The exact certificate below checks U*−V* bounded away from zero on all sign panels. Thus
P²=(4−V*)/(U*−V*), R²=1−P².
Each is strictly positive by exact interval computation. Enumerate q0=±√(1−p0²), P=±√(P²), R=±√(1−P²). Reconstruct
a=(P A*−R B*)/2, b=(P A*+R B*)/2,
t=(P X*+R Y*)/(2q0), s=(R Y*−P X*)/(2q0),
c=p0 a+q0 t, e=p0 b−q0 s, v=p0 t−q0 a, u=p0 s+q0 b.
The two accepted physical roots are necessarily h=exp(−iΔ)·(−1±i√3)/2. Set d=C+iS,f=E+iT and λ=−d(a+b d)/C. Their actual nonconstant beta modes are
D1=u+v d−h(s+t f),
F1=e−c d+h(a f−b)+λ conj(h)(conj f−conj d).
For each of the 16 half-angle sign panels and 8 remaining offset/mean sign panels (128 total), both phase choices are directly checked by exact rational directed intervals for the quantity Im(D1 conj F1). Every one of 256 intervals is either strictly above 2 or strictly below −2. The computation uses Python Fraction only and integer isqrt directed endpoints at grid 10^24, with no floating-point arithmetic used in any assertion. Complex arithmetic is componentwise real interval arithmetic; zero divisors are rejected. The minimum lower bound across all panel intervals is greater than 2.06. Therefore the beta area gate cannot vanish for either accepted physical phase. The finite enumeration does not assume the reconstructed candidates actually obey all original Incident identities: it contains all possible actual candidates, and even the larger set fails the area gate.

**Horizontal exact matching branch.** Now d=f. Then horizontal missing root h3 is ±1, because X=2. Multiply V by −1 if necessary (all quaternion row norm and flatness gates unchanged), so h3=1. Take the same half mode z=w; the actual physical cubic and common harmonic force c=a,e=b, regardless of whether P or R vanishes. Since v²=t²,u²=s² and F0=t u−s v=0, offsets are (v,u)=(t,s) or (−t,−s). This includes a zero coordinate: the nonzero coordinate fixes the overall sign; if both vanish both signs coincide. In the first case A0=2,B0=0 and the repeated horizontal gate is 0=6, impossible. In the second let m=a²+b² and k=S²>0. Then A0=2m−2, D0=−2(sa+tb), B0=2(ta−sb), and K=16k. As F0=0, norm identity A0²+B0²+D0²=4 and repeated gate (A0−2)²+B0²=6 give 4A0+D0²=2. The flipped gate gives D0²=6−12k. Therefore m=(1+3k)/2. The actual incident covariance identity m+2Cab=C²=1−k implies |b−a d|²=2m−C²=4k.

For either accepted root h=(-1±i√3)/2, the literal full-mode profiles simplify to
D1=−(1+h)(s+t d), F1=(1−h)(b−a d).
Since (1+h)(1−conj(h))=h−conj(h), beta area zero forces Re Q0=0 for Q0=(s+t d)(b−a conj(d)), because Im(h)≠0. Its imaginary part is S(tb+sa), hence
|s+t d|²·4k = |Q0|²=k(tb+sa)²=k D0²/4.
Divide k>0: |s+t d|²=D0²/16.
Also |1+h|²=1, |1−h|²=3. Beta nonconstant amplitude six now demands D0²/16+12k=6, which with D0²=6−12k yields k=1/2 and |s+t d|²=0. Since S≠0, this forces t=s=0, hence m=2 by the two unit offset circles. But m=(1+3k)/2=5/4. Contradiction. This uses beta area and amplitude jointly, so neither accepted phase can satisfy both.

**Vertical repeat.** As in §17.1, right multiplication of V rows by unit K swaps the relative mean and nonconstant planes by (A,B,D,F)↦(−F,D,−B,A); signs do not affect flatPair. The physical root transforms h↦−h f, bijectively. Thus the horizontal exclusions apply with f replaced by −conj f. This also covers reflected exact matching.

**Evidence and status.** Full written reduction of the strict non-diagonal two-phase chart to impossibility, including exact matching/reflection; nonmatching diagonal means retained. The finite algebraic sign replay is independently checkable and can be reviewed separately. It is a proof by exhaustive exact rational interval enclosures of an explicitly derived finite algebraic set, not a search over discretized continuous parameters. It is not yet a complete native Lean proof; native matching-profile and scalar endpoints, if deposited separately, are partial components. The original full MUB6 conjecture concerns a single compatible configuration and remains open.


## 18.2. Diagonal means: polynomial elimination completes the strict two-full-phase chart

**Theorem.** In the entire strict actual physical Fourier chart 0<|C|,|E|<1, at most one physical relative cubic phase satisfies all relative Fourier flatness gates. This includes matching, reflected matching, diagonal incident means, and their intersections. This is a full chart phase-multiplicity obstruction, not an assertion that a single full phase is impossible. The endpoint branches |C|=1 or |E|=1 are not claimed here; earlier near-critical uniqueness §16 covers |C| or |E|≤1/1000 separately.

It remains to treat diagonal means in §18.1. Suppose two distinct phases pass both mean gates and at least one also satisfies the full nonconstant requirements. By §15, one axis repeats and the other flips. Reduce to horizontal repeat by the right-unit K transformation in §17.1. Let θ,φ denote actual half-mode angles with missing third root h3=exp(i(θ−φ)); write Δ=φ−θ, Σ=θ+φ as before. The shared actual harmonic
a+b=C P/cosθ, b−a=C R/sinθ,
c+e=E P/cosφ, e−c=E R/sinφ,
P²+R²=1
holds without assuming P,R nonzero. All four half-angle denominators are nonzero in the strict chart. If one incident is diagonal, both are, since either P=0 or R=0. In the P=0 case simultaneously conjugate U,V rows by unit quaternion I: (x,−t,s,y)↦(x,−t,−s,−y); relative product (A,B,D,F)↦(A,B,−D,−F). This preserves both flatPair gates and horizontal repetition, changes b,e to their negatives and changes d,f to −d,−f; h3 and physical root comparisons are unchanged. Consequently we may assume a=b,c=e (R=0). Signed global negation of either incident preserves all flatness gates. Choose cosθ,cosφ>0 by simultaneous half-mode sign change, or by negating the corresponding incident while negating its half mode. The latter sends h3 to −h3 and both accepted roots to their negatives, preserving repeated-axis status. Choose P=1 by simultaneously negating both incident row collections if necessary; this changes neither relative root nor covariance mode. Therefore
a=C/(2cosθ), c=E/(2cosφ).
No zero mean is possible here because C,E≠0.

The flip gives F0=0=t u−s v. The actual offset gates imply t²=s²=1−a² and v²=u²=1−c². Hence there is ε∈{−1,1} such that s=ε t and u=ε v simultaneously. If t and v are nonzero this follows from F0=0; if one is zero then both of its own offsets vanish and the other selects ε; if both zero either ε works. Thus no zero offsets have been divided out. Define p0=tv+ac; the raw means are A0=2p0, B0=(1−ε)(tc−va), D0=(1+ε)(va−tc). Since (tv+ac)²+(va−tc)²=(t²+a²)(v²+c²)=1, the two accepted mean gates yield:
- ε=−1: D0=0, sin²Σ=1/2, and −8p0 cosΔ=2−4cos²Δ.
- ε=+1: B0=0, p0²=3 sin²Σ−1/2, and (p0−cosΔ)²=3/2.

Now tan coordinates x=tanθ,y=tanφ are finite; put z=xy,q=x²+y²,H=1+z,D=(1+x²)(1+y²)=1+q+z²,B=(1−x²)(1−y²)=1−q+z². Both half-mode cosines positive, cosΔ=H/√D, and sinΣ=(x+y)/√D. By the positive horizontal-axis constraint H≠0; no other polynomial saturation needed. Define scaled offsets t*=t√(1+x²), v*=v√(1+y²), J=t*v*. Then
T=(t*)²=(3+6x²−x⁴)/4, V=(v*)²=(3+6y²−y⁴)/4,
J²=TV, p0=(J+B/4)/√D.

For either accepted root h=exp(−iΔ)ω with ω=(-1±i√3)/2, let ζ=exp(iθ). The actual §6 beta profiles simplify to
D1=2ζ(v cosθ−ω t cosφ) if ε=+1,
D1=2iζ(v sinθ−ω t sinφ) if ε=−1,
F1=2iζ(−c sinθ+ω a sinφ+conj(ω) sinΔ).
Indeed 1+d=2cosθ ζ, d−1=2i sinθ ζ and the common harmonic gives λ=−ζ³. Thus their squared norms are independent of the sign of Im ω. Write
f0=−(1−y²)x/2, f1=(1−x²)y/2, f2=y−x,
F=f0²+f1²+f2²−f0 f1−f0 f2−f1 f2.
The actual beta amplitude six is
4(V+T+J+F)=6D for ε=+1,
4(V x²+T y²+J z+F)=6D for ε=−1.
Only amplitude is needed in this branch, not nonconstant area. These are exact polynomial consequences of the full Fourier gates, even if some scaled offset is zero.

### Certificate for ε=−1

The mean conditions give q−z²+4z−1=0 and
J=−z(z²−q−3)/(4H).
Multiply J²−TV by 16H² and the beta amplitude residual by H. Direct expansion gives the following two polynomials, both zero:
A_m=4q²z²+6q²z+3q²+4qz⁴+12qz³−6qz²−36qz−18q−2z⁵−49z⁴−84z³−42z²−18z−9,
B_m=−2qz²−3qz+7z³+6z²−9z−6.
Substituting q=z²−4z+1 yields A_m=8a(z), B_m=−2b(z), where
a=z⁶−4z⁵−9z⁴−4z³+11z²−3,
b=z⁴−6z³−8z²+6z+3.
The explicit Bézout identity
(−8z³+55z²+22z−101)a
+(8z⁵−39z⁴−44z³+28z²+128z−53)b=144
proves these two univariate polynomials have no common root. Contradiction.

### Certificate for ε=+1

Subtract the two mean equations after multiplying by D. Since H≠0, the difference gives
J=−(z³−zq+3z²−3q−15z+3)/(4H).
Multiply J²−TV by 4H², the beta amplitude residual by H, and (J+B/4)²−3(q+2z)+D/2 by 4H². These yield polynomials P,Q,R respectively, all zero:
P=q²z²+3q²z+3q²+qz⁴+12qz−9q+z⁵−16z⁴−42z³+48z²−27z,
Q=−q²z−q²+qz³−2qz²+qz+6q+z⁴−4z³−10z²+12z−3,
R=q²−12qz²−4qz−12q+3z⁴−36z³+22z²−36z+3.
Here R is monic in q; write R=q²+c(z)q+d(z). The remainders of P,Q on division by R are respectively
rP=H[(13z³+27z²+33z+27)q−(3z⁵−31z⁴−30z³−6z²−81z+9)],
rQ=(−11z³−18z²−15z−6)q+3z⁵−32z⁴−18z³−24z²−21z.
For either linear remainder r=αq+β, direct multiplication gives
r(β−αc−αq)+α²R=β²−αβc+α²d.
For rP this right side equals 24H⁴ A(z), and for rQ it equals −12H² B(z), where
A=2z⁸−23z⁷−25z⁶−267z⁵−3z⁴−153z³+45z²+27z−27,
B=2z⁸−11z⁷−49z⁶−135z⁵−165z⁴−81z³−75z²−45z−9.
As H≠0, both A and B must vanish. But another fixed integer Bézout identity U A+V B=97370727416820432 holds, where
U=−360034380817708 z⁷+2208907863498694 z⁶+7455463628568032 z⁵+19352931842801058 z⁴+16520023725368643 z³+1567615941501957 z²+9462538852349721 z+439636087989855,
V=360034380817708 z⁷−4369114148404942 z⁶−1762738444747736 z⁵−46504379036537370 z⁴+29407590832645269 z³−41071475644602993 z²+33620681591668467 z−12137877976949613.
Contradiction.

All polynomial identities including normalization factors, quadratic remainders, resultant norm identities, and the two explicit integer Bézout identities have been checked by exact symbolic rational arithmetic (25 checks). This is a polynomial-combination certificate rather than a reliance on a black-box Gröbner solver; initial independent Gröbner calculations yielded [1] in both saturated ideals. The strict diagonal locus was not discretized. This proof even rules out either mean-compatible phase attaining beta amplitude six in the repeated-horizontal orientation, and relative plane exchange handles the repeated-vertical orientation. Together with §18.1 it proves strict full phase uniqueness. The whole result does not yet have a native Lean proof (native actual matching beta obstruction and nonmatching quadratic are separate checked components), and is not a solution of the existence problem for a single MUB6 configuration.


## 18.3. Real covariance endpoints complete the nonzero physical-cubic chart

The strict result of §18.2 extends to |C|=1 or |E|=1 as long as both covariance real coordinates are nonzero, and in fact the stronger statement persists: two distinct physical mean-compatible phases imply neither is fully compatible. If exactly zero covariance occurs, §16 already supplies uniqueness of both mean gates for any fixed supplied cubic; there the shape alone does not prescribe a unique physical cubic. Thus no claim of a global shape classification when the physical cubic is undefined, or of impossibility of one full compatible phase.

By swapping Incidents and conjugating phases if needed, assume |C|=1. If |E|=1 too, both imaginary components vanish and one ellipse semiaxis is zero (L=0 or K=0); even one full pair of mean gates is impossible by §2. Otherwise 0<|E|<1. Reduce vertical repetition by right multiplying V by K as before; U remains unchanged. Simultaneously conjugate both quaternion row collections by I if C=−1, so d=1. This preserves the horizontal-repeated gate and swaps d,f to −d,−f. By the exact covariance identity C=1 implies (a+b)²=1; negate U if necessary to normalize a+b=1. This preserves all mean and nonconstant gates and changes physical phase by sign as appropriate.

Choose U half mode 1 and V half mode exp(iφ) so the missing horizontal root is h3=exp(−iφ). The common physical harmonic remains valid with θ=0: the U equation is simply a+b=Q, hence Q=1. For V the imaginary equation forces c=e, and the real equation gives c+e=E/cosφ. Here cosφ≠0 because f strict. Define Z=cos²φ and W=sin²φ=1−Z, so E=2Z−1≠0. The raw imaginary intercept F0=0 by §15.

If a=b, then a=b=1/2 and c=e; the diagonal proof in §18.2 applies directly with tanθ=x=0. Its subsequent normalization, squared offset formulas, actual profile expressions and two polynomial certificates never divide by x or y, only H≠0, so the endpoint is included. The initial strict step in §18.2 was only to establish common diagonality; this has now been established at the endpoint directly.

Otherwise k=a−b≠0. If flipped constant mean D0=0, its mean gate gives K=8 or W=1/2, implying E=2Z−1=0, impossible. Hence D0≠0. As in §17.1, F0=0 and D0≠0 yield a common swapped-offset rotation p+iq (p²+q²=1, q≠0):
G=(p+iq)B, H=(p+iq)A, A0=2p dot, B0=2p Im(conj A B), D0=−2q,
where dot=ts+ab and A=t+ia,B=s+ib,G=v+ic,H=u+ie. Its imaginary parts give c=p b+q s, e=p a+q t. Since c=e and a+b=1,
q(t−s)=−p k, c+e=p+q(t+s).
Also (t−s)(t+s)=t²−s²=b²−a²=−k. If p=0 the first equation forces t=s and hence k=0, impossible. Multiply q(t−s)=−p k by t+s and cancel k≠0 to obtain p(t+s)=q. Therefore c+e=p+q²/p=1/p. Combining this with c+e=E/cosφ yields p E=cosφ.

Since (t+s)²+(a+b)²=2+2dot and a+b=1, multiplying by p² gives p²(2+2dot)=p²+q²=1, so 2p² dot=1−2p². The flipped mean gate again gives p²=3W−1/2=5/2−3Z. The repeated mean gate is
−8p cosφ dot=6−4p²−4Z=8Z−4=4E.
Substitution cosφ=p E and 2p² dot=1−2p² now yields −4E(1−2p²)=4E. Cancel E≠0 to obtain p²=1, contradicting q≠0. This is a pure exact algebraic obstruction for the entire off-diagonal endpoint.

Conclusion: for all nonzero C,E (including real covariance endpoints), at most one physical relative cubic root can meet the full Fourier compatibility gates; indeed whenever two distinct physical mean-compatible roots exist, neither is fully compatible. With zero covariance the earlier fixed-cubic near-critical theorem excludes even two mean-compatible roots. This is not the unrestricted dimension-six MUB conjecture: the single compatible physical relative phase problem and global basis-completion constraints remain.


**Independent nonauthor review.** Literal #47774, actual relative modes and exact phase gates checked. Recomputed 256 strict nonmatching panels via independent directed Fraction intervals at 10^35 grid; 128 positive and 128 negative beta areas, every absolute value >206/100. Matching branch algebra verified, both diagonal polynomial reductions and explicit resultant/Bezout identities independently checked without solver, real covariance endpoint arguments audited. PASS. Entire nonzero physical covariance chart: two distinct mean-compatible phases imply neither is fully compatible; still no claim of one-phase impossibility or unrestricted dimension-six MUB.


## 19. Complete exact interval exclusion of the literal Incident comparison chart

**Research scope.** This extends §18 from phase multiplicity to one-phase compatibility itself. **Theorem 19.1 (full literal Incident comparison exclusion).** There do not exist literal normalized physical Incident objects U,V (actual three quaternion rows as in KramersAffineYObstruction.lean), with both full relative flatPair gates of mass six, including all covariance endpoints and all mean/offset sign cases. The proof is an exact computer-assisted finite enclosure, with analytic reduction native in Lean and the interval covering checker independently executable. It is not a standalone proof that every possible dimension-six MUB quartet admits this upstream rank/gauge chart. Prior literature: Jaming et al., arXiv:0902.0882 (Fourier-family nonextension); Cárdenes Wuttig and Tindall, arXiv:2611.06917v1 (4 Nov 2026), whose abstract reports a topological classification and interval proof of nonexistence of four MUBs in C^6, also noting an earlier OpenAI proof. We make no global novelty claim or claim independent validation of their topology. The present work is the separate literal Incident-chart certificate internal to this project.

Library-first: current protected dev KramersRelativeMeanEllipse.lean blob 35a96434bd87a3a012604b7d034b262760099e4d (actual_axes_strict_lower, actual_relative_phase_inverse, actual_relative_phase_cube, actual_intercept_mean_norm); KramersNearMaximalMean.lean blob 449e9e57ff61359e87af8d87d78d258f0eeb8cdf (actual_mean_disk_not_flat); KramersFullRelativeModes.lean blob 38f190ab39b201b4bb1a2c2928d7a7f7195e21f5 (actual_incident_lambda, actual_ampA/B/D/F, flatPair_gate_iff); KramersFullPhaseUniqueness.lean blob 7ba6eec6b4ec1c09e861b3cfbd2e7fcf42ce2547 (#47807). Source-theories dev this manuscript pre-§19 blob 7eb2ea5d3382707c1e03873deda3d331caaabb78. Organization search found no competing open MUB Fourier PR.

### 19.1. Exact symmetry normalization and a uniform covariance floor

Write U actual rows (x_i,-t,s,y_i), V actual rows (z_i,-v,u,w_i), with means a,b,c,e and four unit offset circles t²+a²=s²+b²=v²+c²=u²+e²=1. Define d=C+iS, f=E+iT as actual covariance modes and h as actual relative unit mode. Assume both full relative flatPair gates.

The following coordinate transformations preserve the actual Incident conditions and preserve full relative flatPair compatibility; their action on the two relative complex planes is a sign, exchange, or multiplication by a fixed unit phase with possible conjugation. Conjugation only exchanges the two equal nonzero Fourier magnitudes.
1. Swap U,V: relative quaternion W_i becomes its star, (A,-B,-D,-F); swaps d,f.
2. Negate either incident collection of rows: relative W is negated, covariance unchanged.
3. Simultaneously conjugate both row collections by quaternion I: each (x,-t,s,y) maps to (x,-t,-s,-y), d becomes -d, relative W maps to (A,B,-D,-F).
4. Right-multiply all V rows by quaternion K: (x,-t,s,y) maps to (-y,s,t,x), new t'=-s,s'=t, d'=-conj(d). Relative W maps to (-F,D,-B,A), so its two physical pairs exchange with signs.
5. Right-multiply both U,V by K: relative W maps to (-K)W K=(A,-B,-D,F), preserving both planes. Simultaneous conjugation by K also gives (A,-B,-D,F) on W, with each incident x,y unchanged and both offsets negated.

First the actual covariance identity m²+2Cab=C², m²=a²+b², yields (1-|C|)m²≤C². If |C|≤1/4 then m²≤1/12<9/64. If both |C| and |E| are ≤1/4 the protected actual_mean_disk_not_flat theorem gives contradiction. Swap U,V so |C|≥|E| and |C|>1/4. All subsequent transformations preserve these absolute covariance inequalities. Negate U if necessary to make t≥0. If s<0, simultaneously conjugate both by I so s≥0. Negate V if necessary so v≥0, then if u<0 right-multiply by K so both V offsets become nonnegative. This works with zero offsets, including both zero. All four offsets now nonnegative. If S<0, apply simultaneous conjugation by I followed by simultaneous right multiplication by K. This exchanges each incident's x,y and t,s, hence d→conj(d), f→conj(f) and preserves nonnegative offsets; now S≥0. Finally if a<0, simultaneously conjugate both by K and negate both rows: all means change sign, offsets stay nonnegative and d,f unchanged. Thus we may require
0≤a≤1, -1≤b,c,e≤1; t,s,v,u≥0; |C|≥|E|, |C|>1/4; S≥0.
This is a complete normalization, not an additional simplifying hypothesis. For each normalized shape all offsets equal their nonnegative square roots.

### 19.2. Finite interval certificate without relative phase sampling

Let m²=a²+b²,n²=c²+e². The exact covariance identity solves
C=ab+σ sqrt(m²+(ab)²), E=ce+τ sqrt(n²+(ce)²), σ,τ∈{−1,1}.
For any actual nonzero C the branch σ is its sign, since the square root dominates |ab|. Zero E is included in both closed branches (actual mean covariance forces c=e=0 there). Let S=+sqrt(1−C²), T=η sqrt(1−E²), η∈{−1,1}; zero handedness is included. Hence eight closed sign branches (σ,τ,η) cover the entire normalized domain, including |C|=1, |E|=1 and E=0. The interval search uses C≥1/4 or C≤−1/4, a slightly larger closed set, and |E|≤|C|.

Use literal raw intercept M as §1 and real constant means B,D:
Mre=tv+su+ac+be, Mim=tu−sv+ae−bc,
B=−va+ub+tc−se, D=ua+vb−sc−te.
Their squared sum is four; all four can be intersected with [−2,2].
The mean gates require actual A=ε_A sqrt(6−B²), F=ε_F sqrt(6−D²), ε_A,ε_F∈{−1,1}. Put RA=A−Mre, RF=F−Mim; X=1+conj(d)f, Y=f−conj(d); sx=|X|²=2(1+CE+ST), sy=|Y|²=2(1−CE+ST). The protected actual_axes_strict_lower theorem gives sx,sy>3/40; the unit modes imply sx,sy≤4 and 0≤Re X≤2. Every full candidate must satisfy the exact ellipse equation and unique inverse
RA²/(4sx)+RF²/(4sy)=1,
h=RA conj X/(2sx)+ RF conj Y/(2sy), |h|²=1.
Thus all physical phase possibilities are covered by four sign choices for each shape box, without discretizing the relative phase.

Write m=a+b d, n=c+e f. The original actual_phase_cube relation is
C n h³=E d conj f m.
This relation is valid even when E=0 (then both sides vanish); no division by E is performed. The prior covariance floor gives C≠0, so λ=−d m/C is actual conj(p)^3 of unit norm. Check the above cubic equality using complex interval arithmetic. Next check the literal nonconstant profiles of §6:
A1=c+e d+h(a+b f)+λ conj h(1+conj d conj f),
B1=−v+u d+h(t−s f),
D1=u+v d−h(s+t f),
F1=e−c d+h(a f−b)+λ conj h(conj f−conj d).
A candidate needs Im(A1 conj B1)=Im(D1 conj F1)=0 and both |A1|²+|B1|²=|D1|²+|F1|²=6. These are consequences of the actual full flatPair equivalence. Some are redundant, but retaining them improves pruning.

### 19.3. Exact outward arithmetic and covering algorithm

The standalone C++ certificate checker uses signed integer interval endpoints representing exact dyadics with common denominator 2^30. Addition, subtraction and integral scaling are exact; multiplication uses the extremal four signed 128-bit products and integer floor/ceil after division by 2^30. Division rejects any denominator interval containing zero and evaluates all endpoint quotients, taking exact integer floor/ceil; negative denominator handling reverses signs before floor division. Squaring uses zero as lower endpoint when the interval crosses zero, otherwise extrema of endpoint squares. The square-root enclosure for nonnegative actual argument uses floor sqrt of scaled lower endpoint (clipped at zero) and ceil sqrt of scaled upper endpoint, both verified by integer square comparisons. The initial floating square root estimate merely proposes an integer; it is corrected by exact integer inequalities, so floating-point accuracy cannot affect pruning. All integer result narrowing is checked; replay compiled with -ftrapv and asserts enabled. No tolerance, rounding-to-nearest equality, angular approximation or floating assertion is used.

Each sign branch starts at exactly [0,1] × [-1,1]^3. Its interval program computes all shape quantities above, intersecting only with analytically proven necessary intervals; notably |E|≤|C|, known offset and intercept bounds, sx,sy>3/40 and unit component bounds. It first rejects boxes violating the covariance or disk condition, then tests all four mean sign choices. A sign candidate is rejected only if a necessary interval equality cannot hold (disjoint exact enclosures) or contains no permitted unit component. An entire box is rejected only if all four sign choices fail, or an earlier necessary test fails. Otherwise subdivide its depth mod 4 coordinate into two closed dyadic subintervals at its integer midpoint. The two children cover the parent exactly, including the common boundary; there is no gap at irrational points. At maximum depth any remaining box is reported unresolved rather than discarded. A branch is certified only if the stack is empty and unresolved count zero; the full binary-tree identity 2*leaves=nodes+1 is also checked. Thus completed branches are rigorous finite covers by exact impossibility certificates, not statistical optimizations.

### 19.4. Exact principal-arc cube inversion (accelerated checker)

The earlier inverse ellipse test remains in the checker for all candidates, particularly when E=0. On tighter boxes where E excludes zero and both absolute covariance interval widths are below 1/8, a separate necessary-condition test uses the physical cube directly. Let λ_V=−f n/E, also unit; actual h³=κ=λ conj(λ_V). Intersect the enclosures for λ_V and κ with the known unit component box. On the principal unit-circle arc x=Re h≥1/2, the identities
Re(h³)=4x³−3x, Im(h³)=(4x²−1) Im(h)
hold. The real cubic is monotone on [1/2,1]: for y≥x≥1/2, the difference factors as (y−x)(4(y²+xy+x²)−3)≥0. A unit h always has one of its rotations h, hω, hω² (ω=(-1+i sqrt3)/2) with real part≥1/2. Indeed otherwise x<1/2 and -x±sqrt3 y<1, implying 0<(1+x)²−3y²=2(1+x)(2x−1)≤0, contradiction by x²+y²=1. Hence all roots of κ are enclosed by first inverting its real coordinate on that arc and then multiplying the principal enclosure by the two exact outward primitive-root intervals.

For each κ.real endpoint, the checker determines the directed grid endpoint of x by evaluating the integer cubic 4j³−3j·2^60 compared with the κ.real grid integer times 2^60; all quantities fit signed 128-bit. It chooses a trigonometric estimate only as a starting integer and then corrects by exact monotone comparisons until the neighboring grid inequalities hold. This is equivalent to exact integer bisection, not an angle approximation; the proposal cannot alter the certified endpoint. The imaginary coordinate is enclosed by ±sqrt(1−x²). Its sign agrees with Im κ except at x=1/2 where Im κ=0, so both signs are retained whenever the κ.imag interval contains zero. At κ=-1 both principal boundary roots are included. Multiplication by ω and ω² then covers all three roots, regardless of shape sign or repeated boundary. For each of these root boxes, check both literal mean gates directly, then both nonconstant areas and both amplitudes. A box fails this direct test only if all root enclosures fail at least one gate. Otherwise it proceeds to the independent four-mean-sign ellipse inverse test of §19.2. No direct cubic inverse is used if E could vanish.

The native module KramersIntervalChartNormalization.lean supplies the actual complete symmetry transformation and normalization theorem, actual mean coordinate box and covariance radical, the actual relative-cube product of the two conjugate incident cubics, and the exact coordinate identities, monotonicity and principal-arc covering argument. These were compiled with Lean4.35 and standard axioms. The finite interval execution and real interval program correctness as a whole remain paper-and-checker evidence rather than a single Lean theorem.

### 19.5. Complete certificate execution

Executed the accelerated checker with scale 2^30, max depth 56, node cap 200,000,000 per branch, signed arithmetic range checks and -ftrapv. Every branch finished below depth 35, no unresolved boxes, stack empty, and the full binary-tree leaf identity checked:

| sign C | sign E | sign T | visited nodes | rejected leaves | maximum depth |
|---:|---:|---:|---:|---:|---:|
| -1 | -1 | -1 | 2483413 | 1241707 | 34 |
| -1 | -1 | 1 | 3053595 | 1526798 | 33 |
| -1 | 1 | -1 | 3428329 | 1714165 | 31 |
| -1 | 1 | 1 | 2810925 | 1405463 | 32 |
| 1 | -1 | -1 | 3378847 | 1689424 | 31 |
| 1 | -1 | 1 | 2297107 | 1148554 | 31 |
| 1 | 1 | -1 | 1332107 | 666054 | 30 |
| 1 | 1 | 1 | 2872483 | 1436242 | 30 |

Total: 21,656,806 nodes, 10,828,407 rejected leaves, max depth 34, zero unresolved and empty stacks for all eight branches. In every leaf one of the exact necessary tests excludes every possible actual candidate. Consequently the entire normalized shape box is excluded, and the symmetry normalization establishes the theorem for all literal Incidents.

Replay (assertions enabled, no -DNDEBUG):
```sh
g++ -O3 -ftrapv -std=c++17 mub-full-chart-interval.cpp -o mub-full-chart-interval
for C in -1 1; do
  for E in -1 1; do
    for T in -1 1; do
      ./mub-full-chart-interval "$C" "$E" "$T" 56 200000000 || exit 1
    done
  done
done
```

An earlier, slower checker without the direct cubic inverse independently closed six branches, including the difficult (+,+,-) with 77,007,451 nodes; one other branch hit its original node cap and the last base branch was voluntarily stopped after the accelerated proof finished; neither is counted as a completed base-checker proof. The faster checked certificate closes every branch and is the authoritative replay. The nonauthor audit and independent replay are recorded separately. No global dimension-six MUB claim is made.



Independent nonauthor audit PASS: actual Incident sign and quaternion symmetry reduction, principal cubic inversion with integer monotonic comparisons, the E=0 fallback and all necessary gate bounds. Independently rebuilt and replayed the complete (+,+,-) branch, 1,332,107 nodes exactly matching the author, zero unresolved; 100,000 exact rational principal cubic controls and seven endpoint checks pass. The other seven complete branch results are author-checked exact certificates, not independently rerun in full. Scope is the actual literal Incident comparison chart, not an upstream completeness theorem for all MUB6 quartets.
## 追加锚（本行以下为增补区）

## 20. Shared normal implies literal Incident: complete upstream chart attachment

Author contribution: Alexa, MUB research line, 29 December 2026.

This append continues the full literal chart exclusion merged in [source #1433](https://github.com/the-omega-institute/trureturing-source-theories/pull/1433) and its exact [experiment certificate #4034](https://github.com/the-omega-institute/trureturing-experiments/blob/3e85963efcf2383adfc36bbdbef5b43e707ada41/experiments/mub-incident-chart-interval/README.md). The prior native chart normalization is tracked separately in [trureturing #47832](https://github.com/the-omega-institute/trureturing/pull/47832). The new shared-normal analytic attachment has a separate native candidate; the computer-assisted contradiction itself is not claimed as a single kernel theorem.

**Theorem 20.1 (shared-normal bridge).** Take any three literal unit-quaternion row arrays U,V,W with W_i=star(U_i)V_i, expressed in the actual complex physical ray splitting at each vertex. Assume all three arrays satisfy the actual two separate complex Fourier flatness conditions (each normalized Fourier magnitude squared =1/6). For each incident edge let a and b be unit complex directions of its alpha and beta affine profile lines. If the two left direction products a_U b_U and a_V b_V determine the same unoriented real line in C, the pair is impossible by the full literal Incident comparison exclusion, §19. In particular, whenever incident row triples have affine span dimension two, this is exactly the coincidence of their left affine normal axes. Rebase at any common vertex (conjugating reversed relative edges), so every common-Fourier quaternionic relative triangle with even one shared-normal vertex is excluded, regardless of the ranks at the other two vertices, affine offsets, criticality, same phase multiset, or any equality of means. No additional all-distinct Born-profile assumption is needed for the direction-product formulation itself. It does not assert that arbitrary dimension-six MUB quartets descend to the common-Fourier quaternionic packet chart, and does not settle the remaining all-three-independent-normal branch.

This strengthens and composes the earlier protected #47277 comment 8090214672 (exactly-two strict intermediate chart gauge) with the just-completed §19 literal Incident certificate. It also explains why the shared-normal attachment does not need the older special affine-circle offsets or pole-case assumptions. Latest protected dev inspected 2267af177a939fb774776d9d1fcd1ada95055320; no competing MUB shared-normal open PR found. Actual library objects KramersAffineYObstruction.flatPair/Incident/relative, KramersFullRelativeModes.flatPair_gate_iff, and KramersIntervalChartNormalization.Compatible are the native interfaces.

**Proof.** In physical quaternion notation q=α+βJ for α,β∈C, Jz=conj(z)J. Actual full Fourier flatness of the physical pair means for each component z_i=x_i+i y_i that both nonzero Fourier magnitudes agree and all three normalized magnitudes squared equal 1/6. Equality of the two nonzero magnitudes is equivalent to zero oriented area of the centered real coordinate sequences (actual flatPair_line); hence the three complex points are on an affine real line. The centered energy is strictly positive by actual flatPair_gate_iff, so the points are not all equal. Choose a unit complex direction a for alpha and b for beta; each is unique up to sign. Thus every alpha difference has form a times real, every beta difference b times real.

If the three quaternion rows are distinct, their affine difference plane is two-dimensional, because an affine real line meets a sphere in at most two points. This plane is exactly span_R(a,bJ), where a and bJ are orthogonal unit quaternions. The left affine normal axis is the real line through bJ star(a)=baJ: this unit imaginary quaternion sends a to bJ and bJ to −a by left multiplication. The right affine normal is the line through star(a)bJ=conj(a)bJ. Therefore shared left normal precisely says a_U b_U=±a_V b_V. If quaternion rows repeat, the product direction still has a well-defined unoriented line from the two nonconstant component lines even if the affine plane is one-dimensional; the subsequent proof uses only this common-product condition.

For any unit complex phases l,r, replace quaternion rows by l q r. Their two physical components transform as α→l α r and β→l β conj r, each just a constant unit complex phase. Thus all their literal physical Fourier magnitudes are unchanged, and row unit norm remains unchanged. Apply the same left l to U,V and separate right phases r_U,r_V; then W transforms as star(r_U) W r_V, again preserving its two physical Fourier-flat components and the exact product relation. No artificial independent incident phase change or hidden constraint is introduced.

Now choose unit l with l² a_U b_U=i (every unit complex number has a unit square root), and take r_U=conj(l a_U), r_V=conj(l a_V). The transformed alpha directions are exactly 1 for both arrays; the transformed beta directions are l² a_U b_U=i and l² a_V b_V=±i. Consequently each alpha profile has constant imaginary component, each beta profile has constant real component, simultaneously for both incidents. Their rows therefore admit the literal form (x_i,-t,s,y_i) without any offset or noncritical assumption.

Scale each normalized physical incident row by sqrt(6): unit rows become squared row norm six and each physical normalized Fourier magnitude squared becomes one. Their exact relative product scales by six, so its two component Fourier magnitude squares become 36/6=6. Hence these arrays are exactly two actual KramersAffineYObstruction.Incident objects satisfying KramersIntervalChartNormalization.Compatible, contrary to §19. This last step uses the full exact computer-assisted chart exclusion, not only the prior phase-multiplicity theorem. ∎

Rebasing to a different vertex reverses some edges by quaternion star; star(α+βJ)=conj α−βJ, so both full physical Fourier amplitudes are preserved (complex conjugation exchanges characters), and the row relation is retained. Thus, after rebase, all cases with a rank-one shared pair of normal axes at any vertex descend to this contradiction. In the all-distinct nondegenerate normal-axis classification, the only remaining relative shape stratum is all three vertices rank two. This scope conclusion is internal to the actual common-Fourier quaternionic chart and does not claim unrestricted MUB6. Cárdenes Wuttig and Tindall arXiv:2611.06917 and Jaming et al. arXiv:0902.0882 are separate prior literature; no global priority claim.

## 20.2. Remaining independent-normal chart has one exact linear twist

The shared-normal bridge has an exact converse normal form for arbitrary physical relative row triples, without assuming common left normals. This gives a finite phase elimination criterion for each shape, not a claim that the remaining all-three-independent-normal shape locus is empty.

Let U,V,W=star(U)V be the scaled actual physical row arrays as in §20.1. Full incident flatness gives unit alpha and beta line directions a,b for U and c,d for V. Choose common left phase l with l²ab=i and independent right phases r_U=conj(l a), r_V=conj(l c). Now U is a literal Incident, and V has alpha direction real and beta direction iη, where
η=(cd)/(ab)=(cd)conj(ab), |η|=1.
Signs of direction representatives may change η to −η, harmless. Multiplying the transformed V beta component by conj η (without changing its alpha) gives an independent literal Incident V0 with the same row norms and physical incident flatness. This independent beta dephasing is only a parameterization of V, not a relative-compatibility symmetry: the original relative product must retain η. Write literal U components α_i=x_i−it, β_i=s+i y_i, and literal V0 components γ_i=z_i−iv, δ_i=u+i w_i. Then V=(γ,ηδ). The decomposed relative quaternion product is
Wα_i=P_i+conj(η)Q_i,
Wβ_i=ηR_i+S_i,
P_i=conj(α_i)γ_i, Q_i=β_i conj(δ_i),
R_i=conj(α_i)δ_i, S_i=−β_i conj(γ_i).
These are actual pointwise row products, not arbitrary comparison amplitudes.

Take normalized complex Fourier coefficient at each of the three characters j of length 3; denote the results P_j,Q_j,R_j,S_j. Actual full relative Fourier mass requires the six squares
|P_j+conjη Q_j|²=6, |ηR_j+S_j|²=6.
Writing η=X+iY, these are SIX REAL AFFINE equations
c_i+A_i X+B_i Y=0, i=1,...,6,
where for alpha rows c=|P|²+|Q|²−6, A=2Re(P conj Q), B=−2Im(P conj Q); beta rows use c=|R|²+|S|²−6, A=2Re(R conj S), B=−2Im(R conj S). Thus no continuous twist search or twist radical is necessary.

**Theorem (exact twist elimination at fixed actual incident row shapes).** For the six-by-two real coefficient matrix N, a full comparison twist exists iff:
- If rank N=2, take any pair of rows i,j with Δ=A_i B_j−A_j B_i≠0. Set X*=B_i c_j−B_j c_i, Y*=A_j c_i−A_i c_j. Require X*²+Y*²=Δ² and every c_kΔ+A_k X*+B_kY*=0. These are exact polynomial equalities; η=(X*+iY*)/Δ is the unique candidate.
- If rank N=1, take a nonzero row. Require the three-column augmented matrix to have rank one (all its 2-by-2 minors vanish) and c_i²≤A_i²+B_i². These conditions are necessary and sufficient for the unique affine line to intersect the unit circle; there are at most two candidate twists.
- If rank N=0, all c_i must vanish. This cannot occur for actual Incidents: if all coefficients and constants vanished, η=1 would satisfy all six full relative Fourier gates, contrary to §19. Thus rank zero is impossible for a compatible pair.

In particular every fixed actual ordered pair of Incident arrays admits at most two full twists, and generically at most one. Neither η=1 nor η=−1 is compatible (both give a literal Incident on each side). This yields a completely exact finite test for the remaining specified relative chart. At any fixed shape, no need to search the continuous physical twist. It is not yet an existence obstruction on all shapes.

### 20.3. Literal coefficient formulas in the physical Fourier shape variables

Use the actual normalized real modes p,q=p d,r=p h,l=p h f and λ=conj(p)^3 as in §6, with covariance modes d=C+iS, f=E+iT, physical comparison h=conj p r. The letters a,b,c,e denote actual means of x,y,z,w. For each product pair the zero-frequency coefficients are exactly
P0=(ac+tv+2Re h)+i(tc−va),
Q0=(be+su+2Re(conj d h f))+i(ub−se),
R0=ua−te+i(ae+tu+2Re(hf)),
S0=−sc+vb−i(bc+sv+2Re(conj d h)).
For the nonzero character, divide both real-coordinate profiles by the common unit first mode p. Their normalized coefficients are
P_r=c+a h+λ conj h, P_i=t h−v,
Q_r=e d+b h f+λ conj h conj d conj f, Q_i=u d−s h f,
R_r=u−t h f, R_i=e+a h f+λ conj h conj f,
S_r=−s h+v d, S_i=−c d−b h−λ conj h conj d.
Then P_+=P_r+i P_i and P_−=conj(P_r)+i conj(P_i), and analogously Q,R,S. The negative character is divided by conj p, again a common unit, so all mass and cross coefficients in the twist equations are unchanged. These identities follow directly by expanding
P=(xz+tv)+i(tz−vx), Q=(yw+su)+i(uy−sw),
R=(ux−tw)+i(xw+tu), S=(−sz+vy)−i(yz+sv),
using the actual cyclic length-three product Fourier harmonic mode(xz)=a r+c p+conj(p r). No phase orientation or sign approximation is used. If C≠0, λ=−d(a+b d)/C as protected supplier; if both C,E≠0, h³=λ conj(λ_V) supplies the three actual comparison choices. At C=0 retain literal p and λ instead of dividing by zero.

These formulas give a four-mean-phase shape chart plus at most two exact twist completions at each ordered physical pair; nonzero covariance determines the relative cubic. For an interval solver, every pair of affine rows i,j necessarily satisfies X*²+Y*²=Δ² and every augmented determinant c_kΔ+A_kX*+B_kY*=0 even when Δ=0, so these can reject intervals without any singular division.

### 20.4. Uniform separation from every shared-normal boundary

Actual Incident row arrays form a compact set: they are a closed finite-dimensional subset of bounded row coordinates (each row squared norm six, exact polynomial Fourier equalities). The unit twist circle is compact. The six full relative Fourier residuals above are continuous in all row coordinates and η. By §19, the simultaneous zero set on η=±1 is empty. Consequently there exists a uniform positive separation: no full compatible configuration can have η arbitrarily close to either +1 or −1, even allowing all Incident shapes, zero covariance and offset endpoints to vary. Otherwise a convergent subsequence would give a literal Incident-compatible pair at the forbidden shared-normal endpoint. Equivalently one may minimize the continuous sum of squares of the six gate residuals over the compact actual Incident pair domain at each endpoint, obtaining a strictly positive minimum, and use uniform continuity in η.

Rebase at each of the three vertices to conclude every putative full common-Fourier quaternionic relative triangle has its two nonconstant projected-normal lines uniformly separated at all three vertices, not merely algebraically distinct. In the distinct-row normal-plane stratum this is uniform positive unoriented angular separation from rank-one normal spans. We do not give a numerical radius here because the prior certificate tests exact equalities only. The arbitrary-twist extension needs a separate proof for the both-small-covariance regime; the covariance floor used by the shared-normal §19 checker does not automatically apply at η≠±1.

### 20.5. Exact controls and independent review

Independent mathematical review of §20.1 passed: nonconstant projected affine directions, left normal product characterization, common left and independent right physical rephasings, preserved relative quaternion row product, exact scaling and reversed-edge rebase. A separate nonauthor review of §20.2–20.4 also passed: literal quaternion product and Fourier coefficient signs, affine mass equations, Cramer/rank-one line-circle test and rank-zero boundary contradiction, and compact uniform separation. Author exact replay in the rational multiquadratic field Q(sqrt(3),i) passed 900 panels, including 400 actual literal Incident pairs, 10,800 Fourier product coefficient identities, 10,800 twisted direct Fourier and norm identities, and 2,700 quaternion relative rephasing identities. These are controls of the analytic identities, not a numerical feasibility scan. No arbitrary-twist covering result is claimed. The actual native shared-normal attachment supplies the gauge reduction to two Compatible Incidents; the external interval certificate settles that literal chart. The independent cyclic-convolution replay also passed 1,000 exact rational unit-mode panels and 18,000 literal harmonic and affine mass equalities. The remaining all-three-independent-normal shapes and arbitrary-quartet physical lift are separate outstanding problems.

## 追加锚（本行以下为增补区）

## 21. Both zero covariance: exact arbitrary-twist exclusion

Author contribution: Alexa, MUB research line, 29 December 2026. Continuation of [§20 source #1436](https://github.com/the-omega-institute/trureturing-source-theories/pull/1436), with separate [exact author and independent replay #4041](https://github.com/the-omega-institute/trureturing-experiments/pull/4041). No unsettled shape-cover result is included.

**Theorem 21.1.** In the full actual twisted relative Fourier chart of §20.2, no compatible pair has both covariance real coordinates C=E=0, for any unit twist η, including arbitrary actual incident cubic phases. This closes the joint critical point without using the shared-normal-only covariance floor. By compactness it also excludes some uniform neighborhood of the both-zero locus; no numerical radius and no claim of exclusion of all 0<max(|C|,|E|)<1/4.

### Normalization and exact mean equations

At C=E=0 the native mean covariance identity gives a=b=c=e=0. Both offset circles then are signs ±1. Normalize t=s=v=u=1 as follows: negate U if needed so t=1; if s=−1 simultaneously conjugate U and actual twisted V by I, which negates their beta components and preserves relative flatness. Negate actual V if needed to make v=1. If its canonical beta offset u is −1, replace the canonical beta array δ by −δ and η by −η, leaving actual V unchanged. This preserves its separate Incident gates. Finally simultaneously reverse cyclic row labels i↦−i if necessary; this conjugates covariance modes and exchanges the two nonzero Fourier characters, preserving every full flatness condition. Thus d=i, f=ε i with ε∈{−1,1}. The literal unit phases h and λ=conj(p)^3 remain arbitrary; there is no division by C,E.

Write h=x+i y and η=z+i w, x²+y²=z²+w²=1. Section 20.3 gives zero-mode profiles
P0=1+2x, Q0=1+2ε x, R0=i(1−2ε y), S0=−i(1+2y).
In the remainder v and u denote the two coordinates of h, not the earlier constant offsets. When ε=+1 put v=x, u=y and μ=1+z. The alpha mean gate is μ(1+2v)²=3. The beta mean gate expands to μ(4u²−1)=1. When ε=−1 put v=y, u=x and μ=1−z. The beta mean gate is μ(1+2v)²=3 and the alpha mean gate is μ(4u²−1)=1. In both orientations, u²+v²=1 and μ≠0, so eliminating μ gives
4v²+v−2=0,
μ(3−4v²)=1.
Using 4v²=2−v, obtain μ(1+v)=1. Since (4v−2)(1+v)=v, we have z=−(4v−2) for ε=+1 and z=+(4v−2) for ε=−1. Thus
4u²=v+2,   w²=20v−11.
These are exact consequences of both mean gates without choosing a root sign or dividing by a vanishing expression. In particular u≠0 (otherwise v²=1 contradicts 4v²+v−2=0).

### Nonconstant masses force a nonzero augmented determinant to vanish

Use §20.3 with means zero and offsets one. Write Q=η, H=h and L=λ (all unit). For α+,β+,α−,β− respectively, the complex nonconstant profiles (divided by their common unit Fourier mode p or conj p) are
A_0 L+B_0, A_1 L+B_1, A_2 conj L+B_2, A_3 conj L+B_3,
where
A_0=conj H(1−ε conj Q), B_0=i(H−1)+conj Q(−1+ε H),
A_1=conj H(ε Q−1), B_1=Q(1−ε i H)−H+i,
A_2=H(1−ε conj Q), B_2=i(conj H−1)+conj Q(1−ε conj H),
A_3=H(1−ε Q), B_3=Q(1+ε i conj H)−conj H−i.
Each squared modulus must be six. Writing L=l+i m, each is an affine scalar equation a_j l+b_j m+c_j=0 with c_j=|A_j|²+|B_j|²−6, a_j=2Re(A_j conj B_j), and b_j=−2Im(A_j conj B_j) for j=0,1 or the opposite sign for j=2,3. These follow by ordinary expansion using |L|=1.

Use the first three rows j=0,1,2. A solution requires their augmented 3×3 determinant det[a_j,b_j,c_j] to vanish. Set T_j=(a_j+b_j)/2, D_j=(a_j−b_j)/2; that determinant equals −2 det[T_j,D_j,c_j]. Substitution of the exact mean relations yields the following explicitly reduced rows (T,D,c). In the same-handed case ε=+1:
- (u[(4v−2)w+16v−10], −3vw−6v+6, 4(v−1)(w+1));
- (u[(2−4v)w+6], 3vw−2v+2, 4(1−v));
- (u[(4v−2)w−16v+10], −3vw+6v−6, 4(v−1)(1−w)).
In the opposite-handed case ε=−1:
- (u[(2−4v)w−6], −3vw−2v+2, 4(1−v));
- (u[(4v−2)w−16v+10], 3vw−6v+6, 4(v−1)(1−w));
- (u[(2−4v)w+6], −3vw+2v−2, 4(1−v)).

Direct expansion of the original augmented determinant det[a_j,b_j,c_j]=−2 det[T_j,D_j,c_j] gives respectively a negative or positive sign times
32u(v−1)[4v²w²−16v²−15vw²+44v+2w²−28].
Now substitute w²=20v−11. The bracket equals
80v³−360v²+249v−50
=(20v−95)(4v²+v−2)+384v−240.
On the exact mean quadratic, the determinant thus equals ±32u(v−1)(384v−240). None of these factors is zero: u≠0 as above; v≠1 by direct substitution in the quadratic; v=5/8 would give 4v²+v−2=3/16≠0. Contradiction. This uses only the first three nonconstant mass equations, without dividing by any determinant or choosing numerical roots. The fourth mass equation is not needed.

All reductions are exact polynomial identities. The companion symbolic replay checks the coefficient reductions directly by polynomial division against 4v²+v−2, 4u²−v−2, w²−20v+11, the explicit determinant factor and final quotient. As an independent algebraic route, the six literal Laurent mass residuals in H,L,Q over Q(i) (replace conjugates by reciprocal on unit circles) give saturated ideals with exact Gröbner basis [1] in both handedness cases. The displayed real determinant proof does not depend on this solver result. The exact native candidate supplies the mean-quadratic reduction, both determinant factor identities and the two scalar impossibility theorems. The native scalar candidate is separate and awaits normal admission; the physical-to-polynomial attachment is written mathematics, not native all at once. The replay checks 33 exact polynomial identities.

### Scope and compactness

Since the full actual twisted chart has compact Incident row coordinates and unit η, a sequence of compatible triples with C,E→0 would have a convergent subsequence giving a forbidden jointly critical configuration. Thus some positive uniform neighborhood of the both-zero covariance locus is excluded even for arbitrary twist. This is stronger than the shared-normal-only critical bound and handles both-zero covariance without defining a shape-determined cubic. It does not supply a numerical radius or settle every small but nonzero covariance shape, the all-three-independent-normal chart, or arbitrary MUB6.

Independent nonauthor mathematical review PASS, including zero covariance signs, physical relative Fourier normalization, both mean equations, all reduced coefficient rows and the original augmented determinant factor. Independently reconstructed the literal harmonic-to-determinant identities in exact symbolic arithmetic for both handedness signs; replay EXIT0. The factor of 32 belongs to the original augmented determinant, while the transformed T,D,c determinant has the opposite sign and factor 16. The compact neighborhood is nonquantitative. No full small-nonzero or unrestricted MUB6 claim.

## 追加锚（本行以下为增补区）

## 21.2. Explicit arbitrary-twist neighborhood of the joint critical point

Author contribution: Alexa, MUB research line, 29 December 2026. Continuation of the merged exact critical determinant result [source #1439](https://github.com/the-omega-institute/trureturing-source-theories/pull/1439). Both quantitative proofs in this append have companion author and independent replay in [experiments #4042](https://github.com/the-omega-institute/trureturing-experiments/pull/4042). They are nested excluded regions, not separate global settlements.

This quantitative continuation is distinct from the exact zero-covariance theorem 21.1. The radius is deliberately conservative. **Theorem.** No actual physical relative Fourier-flat comparison in the arbitrary-twist chart of §20.2 has max(|C|,|E|)≤10⁻⁸. It includes the joint zero point and a positive-width closed neighborhood, without claiming exclusion of the rest of the small-nonzero covariance region.

### Exact perturbation to the joint critical model

As in §21.1 arrange t,s,v,u≥0, with the beta sign reparameterization allowed for the second actual twisted incident, and use simultaneous row reversal to arrange S≥0. For the twist parameterization V=(γ,ηδ) this preserves the actual relation and all Fourier masses. Write ε=10⁻⁸. The exact covariance inequality (1−|C|)(a²+b²)≤C², and similarly for V0, gives |a|,|b|,|c|,|e|≤2ε. Each offset t,s,v,u differs from 1 by at most 4ε²≤ε. Let d0=i, f0=sign(T)i. Since C²+S²=1, S≥0, 1−S≤ε²; similarly 1−|T|≤ε². Thus |d−d0|,|f−f0|≤ε+ε²≤3ε/2.

Keep the actual unit incident first Fourier modes p,r and physical twist η, but replace the means by zero, offsets by one, covariance modes by d0,f0. These reconstructed reference arrays are genuine literal critical Incidents: their centered real Fourier modes p,pd0 and r,rf0 have unit modulus, each x²+y²=4 pointwise because d0,f0=±i, and adding the two unit offsets gives row norm squared six. Their two incident mass gates follow directly. The original x_i and reference x_i differ by at most 2ε, and original y_i and reference y_i by at most 2ε+2*(3ε/2)=5ε using the literal inverse real Fourier formula. Each scaled quaternion row thus differs by norm at most sqrt(4+25+1+1) ε<6ε, including the twisted second incident since unit beta rephasing preserves norm.

Both original and reference row quaternion norms are sqrt6. The relative row products differ by at most (12\sqrt6 ε<30ε) via the telescoping product difference and quaternion norm multiplicativity. Each normalized complex Fourier coefficient of a relative component differs by at most 30ε by the triangle inequality. Each has modulus at most six (both actual relative row quaternion norms equal six). Therefore each critical-reference squared Fourier magnitude differs from the actual one by at most 360ε<δ, where δ=1/250000=4·10⁻⁶. If the actual comparison were fully flat, ALL six reference mass residuals would have absolute value ≤δ.

### Stability of the critical mean equations

In this subsection u,v are again the critical h coordinates, not the original incident offset constants.

For the critical reference use the variables μ,u,v,z,w of §21.1, with u²+v²=z²+w²=1, μ=1±z∈[0,2], and exact handedness convention as before. The two approximate mean equations are
|μ(1+2v)²−3|≤δ/2,    |μ(4u²−1)−1|≤δ/2.
These are simply half the two physical mass residuals. The second, with |4u²−1|≤3, gives μ≥(1−δ/2)/3>1/4. Subtract three times the second from the first, set q=4v²+v−2, and use u²+v²=1: |4μq|≤2δ, hence |q|≤2δ and |4u²−v−2|≤2δ. Since 4u²−1=1+v−q, the second mean inequality yields |μ(1+v)−1|≤5δ. In particular 1+v≥(1−5δ)/2≥3/8.

Let z0=2−4v for same handedness, z0=4v−2 for opposite handedness. The identity (4v−2)(1+v)=v+q gives |(z−z0)(1+v)|≤7δ; therefore |z−z0|≤20δ. As |z|≤1, |z0|≤2 and 1−z0²−(20v−11)=−4q, obtain
|w²−20v+11|≤4|q|+|z²−z0²|≤68δ.
These inequalities use no selected radical root.

Since w²≥0, v≥(11−68δ)/20>1/2. On this interval q is increasing, and q(59/100)=−11/625, q(3/5)=1/25. As |q|≤2δ these imply 59/100<v<3/5 and hence |u|≥4/5, |v−1|≥2/5.

### Exact residual bounds for the three-row determinant

The three literal nonconstant masses in §21.1 each now have residual at most δ. Write their actual affine rows as (a_j,b_j,c_j) and define T_j=(a_j+b_j)/2,D_j=(a_j−b_j)/2. Each coefficient A_j in the nonconstant profile A_j L^(±1)+B_j has modulus ≤2 and each B_j modulus ≤4 by the displayed formulas and unit phases. Hence |a_j|,|b_j|≤16 and |c_j|≤14. In particular every (T,D,c) entry has magnitude ≤16. The original actual augmented determinant has absolute value ≤6·16²δ=1536δ: replace its last column c by the residual column c+a l+b m without changing the determinant, then expand.

Let ~T,~D,~c denote the explicitly reduced rows in §21.1 evaluated at the current approximate (u,v,w). Their deviation from the actual rows is bounded by 1520δ entrywise, as follows. For each of the nine entries in each handedness orientation, start with the exact polynomial expression for that entry derived from the literal A_j,B_j, substitute the respective x,y↦u,v ordering, subtract the displayed reduced expression, and divide successively by
z−z0,   4u²−v−2,   w²−20v+11,   4v²+v−2
as univariate polynomials in z,u,w,v respectively. The final remainder is identically zero. If the four quotient polynomials have coefficient absolute sums L1,L2,L3,L4, each is bounded in magnitude by its coefficient sum on |u|,|v|,|w|,|z|≤1. The fixed exact rational coefficient computations give the following entrywise upper bounds for 20L1+2L2+68L3+2L4 (same order T,D,c):
same-handed rows: (1167,1175,1348), (1183,1137,1520), (1167,1175,1348);
opposite-handed rows: (1183,1137,1520), (1167,1175,1348), (1183,1137,1520).
All are ≤1520. The replay supplies these explicit quotient and coefficient-sum identities, not a sampled residual estimate.

Because δ=4·10⁻⁶, every reduced entry has magnitude ≤17. The difference between determinants of the actual and reduced (T,D,c) matrices is bounded by 6·3·17²·1520δ by telescoping each product in the six-term determinant expansion. Original augmented determinant =−2det(T,D,c), so the difference of the original determinants is at most 36·17²·1520δ=63.25632. Combining with the 1536δ bound for the actual determinant gives absolute reduced original determinant <64.

But the exact reduced determinant factor of §21.1 is ±32u(v−1)B where B=4v²w²−16v²−15vw²+44v+2w²−28. The exact quotient identity
B=(20v−95)q+384v−240+(4v²−15v+2)(w²−20v+11)
gives |B−(384v−240)|≤190δ+1428δ=1618δ<1. Here v∈(59/100,3/5), so 384v−240<−48/5. Hence |B|>8 and the absolute reduced original determinant is strictly greater than 32·(4/5)·(2/5)·8=81.92, contradiction. All displayed comparisons are terminating exact rationals, not rounded numerical estimates.

This proves the stated radius. It does not extend the shared-normal covariance floor 1/4 to arbitrary twists and it is not an all-twist global shape exclusion. The finite quotient checks and perturbation constraints are separate from the native exact zero-case scalar proof.

## 21.3. Stronger exact finite enclosure for the critical residual margin

**Theorem (stronger computer-assisted quantitative neighborhood).** In the actual arbitrary-twist Fourier chart of §20.2 no fully compatible pair has max(|C|,|E|)≤1/250. This is stronger than the separate explicit analytic 10⁻⁸ radius of §21.2. Its proof uses a new finite exact residual-margin checker for the both-zero reference chart, not a full interval scan over nonzero covariance shapes; it is not a Lean-kernel theorem and does not settle the rest of the small-nonzero region.

The physical perturbation estimate of §21.2 applies unchanged for any ε≤1/4: for max(|C|,|E|)≤ε, normalize offset signs and handedness, keep the actual unit modes and physical twist, replace means by zero, offsets by one, and covariance modes by the nearest ±i critical reference. Since |a|,|b|,|c|,|e|≤2ε, offset deviations≤4ε²≤ε, and complex covariance-mode deviations≤3ε/2, each scaled reference row is within norm 6ε of its actual row. Both row norms are sqrt6, so relative row norm deviations are ≤30ε and each relative component Fourier squared magnitude differs by ≤360ε. Thus if an actual twisted comparison is fully flat, the reference has all six mass residuals ≤360ε. At ε=1/250 this is 36/25<3/2.

It therefore suffices to certify the following exact reference statement: at d=i, f=ε_H i, means zero, offsets one, for arbitrary unit h,η,λ the SIX relative Fourier squared magnitudes cannot all lie in the closed interval [9/2,15/2] (mass-six residual magnitude≤3/2). The earlier zero-case determinant theorem assumed exact mass; this new interval check handles bounded residuals simultaneously.

### Exact two-dimensional margin certificate

For the critical reference let h=x+i y and η=z+i w. Parameterize each unit phase by its real coordinate in [-1,1] and a sign of its imaginary coordinate, y=±sqrt(1−x²), w=±sqrt(1−z²). Both zero imaginary boundary cases are included. There are eight sign branches for (ε_H, sign y, sign w), and exactly two continuous variables x,z in a closed square.

First test both mean masses using the actual critical formulas
P0=1+2x, Q0=1+2ε_H x, R0=i(1−2ε_H y), S0=−i(1+2y),
Wα0=P0+conjη Q0, Wβ0=ηR0+S0.
If either squared modulus interval is disjoint from [9/2,15/2], the entire shape box is impossible.

For each of four nonconstant Fourier coefficients use the exact reference A_j,B_j of §21.1: W_j=A_j λ+B_j for j=0,1 and A_j conjλ+B_j for j=2,3. With λ=L+iM unit, the four mass residuals are affine
a_j L+b_j M+c_j, c_j=|A_j|²+|B_j|²−6,
a_j=2 Re(A_j conj B_j), b_j=−2 Im(A_j conj B_j) for j=0,1 and opposite sign j=2,3.
The residual tolerance of 3/2 permits replacing each c_j by an independent c'_j in c_j+[-3/2,3/2] such that the four exact affine equations a_j L+b_j M+c'_j=0 hold. Allowing every independent value in these intervals is conservative and therefore valid for exclusion. The checker then imposes necessary exact unit-circle conditions for these affine equations on all interval-enclosed coefficients.

For every row one needs c'_j²≤a_j²+b_j². For every pair of rows i,j define
D=a_i b_j−a_j b_i, X=b_i c'_j−b_j c'_i, Y=a_j c'_i−a_i c'_j.
Even if D vanishes, any unit solution obeys X=D L, Y=D M, hence X²+Y²=D² and c'_k D+a_k X+b_k Y=0 for every other row. The checker tests the pair norm identity and every augmented triple determinant. When at least one determinant interval has guaranteed magnitude larger than 1/1024, it also computes the Cramer quotients X/D,Y/D, clips them to the unit-component box, tests their squared norm one and all four affine equations. If no determinant is bounded away from zero, it simply skips the quotient tests, never rejecting because of possible rank deficiency.

The exact interval checker uses the same integer-directed dyadic scale 2^30 as §19, signed 128-bit products, exact floor/ceil quotients, and integer square comparisons for square roots; any floating square-root estimate is corrected by exact integer comparisons. All signed narrowing is checked and replay compiled with -ftrapv and assertions enabled. Only exact interval disjointness is used to reject. Each unresolved shape rectangle is bisected on alternating x,z coordinates into two closed boxes covering its parent. The checker reports failure if the depth limit is reached with an unresolved box or the stack is nonempty. The completed proof also checks the binary-tree cardinality identity.

### Complete margin execution

All eight branches of the standalone exact checker (requested max depth 40) completed:

| ε_H | sign y | sign w | visited nodes | rejected leaves | max depth |
|---:|---:|---:|---:|---:|---:|
| -1 | -1 | -1 | 33 | 17 | 6 |
| -1 | -1 | 1 | 33 | 17 | 6 |
| -1 | 1 | -1 | 933 | 467 | 15 |
| -1 | 1 | 1 | 563 | 282 | 13 |
| 1 | -1 | -1 | 495 | 248 | 15 |
| 1 | -1 | 1 | 491 | 246 | 15 |
| 1 | 1 | -1 | 481 | 241 | 15 |
| 1 | 1 | 1 | 485 | 243 | 15 |

Total 3,514 nodes, 1,761 rejected leaves, maximum depth 15, zero unresolved and all stacks empty, with exact binary-tree identity in every branch. Thus the stated reference margin holds for all arbitrary λ,η,h phases; actual comparisons at max(|C|,|E|)≤1/250 contradict this margin by the separately proven perturbation estimate, with strict inequality 36/25<3/2. The interval margin is a stronger computer-assisted result; the 10⁻⁸ result remains a separate analytic proof via exact quotient coefficient bounds and determinant stability, not double-counted as another physical chart closure.

Replay: compile the standalone C++17 checker with g++ -O3 -ftrapv and assertions enabled. For all ε_H,sign y,sign w∈{-1,1}, run the executable with those three integer arguments followed by depth 40. The authoritative checker has the exact residual tolerance constant D=3*S/2 where S=2^30. No approximate acceptance threshold or stored PASS input is used.

### 21.4. Independent quantitative verification and scope

Independent mathematical review PASS for the analytic radius 10⁻⁸: exact physical reference reconstruction, mean/denominator stability, all 18 quotient coefficient-sum bounds from unspecialized z, determinant telescoping and strict rational separation. Author exact replay checked 87 polynomial identities and rational comparisons; independent replay recomputed the 18 quotient bounds and upper 988476/15625<64 versus lower 2048/25>64.

Independent full exact checker audit PASS for the stronger 1/250 radius: both physical mean profiles, all four nonconstant affine profiles, residual strips including rank-deficient Cramer identities, directed integer arithmetic, closed square coverage and 360ε physical perturbation. Independently compiled with g++ -O3 -ftrapv and reran all eight sign branches, all EXIT0; every node/depth/rejection count matched, total 3514 nodes, zero unresolved, all stacks empty. The stronger radius is a computer-assisted exact finite margin certificate, not a whole-shape interval cover or a Lean-kernel theorem. Neither proof establishes the rest of the small-nonzero covariance chart, upstream arbitrary MUB6 quartets, or a new unrestricted MUB6 solution.

## 追加锚（本行以下为增补区）

## 22. Both covariance magnitudes bounded away from zero: exact single-critical margin

Author contribution: Alexa, MUB research line, 29 December 2026. Continuation of the merged [quantitative joint-critical margin #1440](https://github.com/the-omega-institute/trureturing-source-theories/pull/1440) and its [independent exact experiment #4042](https://github.com/the-omega-institute/trureturing-experiments/pull/4042). Companion standalone single-critical reference checker [experiments #4047](https://github.com/the-omega-institute/trureturing-experiments/pull/4047).

**Theorem 22.1 (single-zero and quantitative small-coordinate exclusion).** In the entire normalized physical arbitrary-twist relative Fourier chart of §20.2, all full compatible pairs satisfy min(|C|,|E|)>1/200. In particular neither one of the actual covariance real coordinates can vanish, including the case where the other equals ±1. This strengthens §21.3 (max(|C|,|E|)>1/250) and removes both physical-cubic denominator singularities for the remaining all-independent-normal relative chart. It is a computer-assisted exact finite certificate for the single-critical reference chart plus a physical perturbation argument. It does not claim exclusion of all remaining shapes, whole Lean-kernel proof, or upstream arbitrary-quartet completeness.

### 22.1. Physical normalization for arbitrary twist and smaller-link perturbation

Use §20.2: canonical U=(α,β) and V0=(γ,δ) are actual normalized scaled Incident rows, while actual V=(γ,ηδ), |η|=1. Each original unscaled unit row has been multiplied by sqrt6, so scaled incident physical Fourier mass one and actual relative Fourier mass six. Arrange |C|≥|E| by swapping actual incident arrays if necessary (relative array becomes its star, preserving physical masses). In this swap, both canonical covariance magnitudes are preserved: more explicitly, if the previously twisted V becomes first, choose common unit l with l²=conj η and right phases r_U=r_V=conj l. Alpha profiles then stay unchanged and each beta phase is multiplied by l², so the previously twisted first link becomes its literal V0, and the other becomes its previous literal U with twist conjη. This introduces no new restriction.

Normalize the four offset signs t,s,v,u nonnegative. Negate U if needed to make t≥0. If s<0, simultaneously conjugate actual U,V by quaternion I to negate their beta components and preserve all relative Fourier masses. Negate actual V if needed to make v≥0. If its canonical beta offset u<0, reparameterize δ→−δ and η→−η, leaving the actual V exactly unchanged. Zeros are included. Simultaneously reverse cyclic row labels i↦−i if necessary so S≥0: normalized complex Fourier modes conjugate, covariance modes conjugate, and all three physical frequency magnitudes are preserved on each edge. T can have either sign. These transformations preserve covariance real magnitudes, the exact comparison relation, and unit-offset circles.

Suppose a putative fully compatible pair has min(|C|,|E|)≤ε with ε=1/200. By ordering, |E|≤ε. By the independently audited §21.3 max(|C|,|E|)>1/250, the other |C|>1/250. Construct a single-critical reference V0' from V0 by retaining its actual first Fourier mode r, making its mean coordinates c=e=0, both offsets one, and covariance f0=sign(T)i. This does not change the arbitrary physical twist η, and U is held entirely unchanged. T is nonzero here since |E|≤1/200. The reference is an actual Incident, by the quadrature unit Fourier modes and row norm six. Exactly as in §21.2, the native covariance inequality (1−|E|)(c²+e²)≤E² gives |c|,|e|≤2ε, offset deviations≤4ε²≤ε, and |f−f0|≤ε+ε²≤3ε/2. Inverse Fourier then bounds the two real profile deviations by 2ε and 5ε; each scaled row of V differs from its twisted reference by norm <6ε. Since U is unchanged with norm sqrt6, their relative row product difference is <6 sqrt6 ε<15ε. Each normalized relative Fourier complex coefficient difference has magnitude ≤15ε, and each coefficient in either actual relative array has magnitude ≤6. Thus the absolute squared mass deviation is ≤180ε=9/10<1.

It suffices to prove the following exact margin statement: for any normalized actual U with |C|≥1/250, and any literal critical V0 with E=0, no actual twist η can have ALL SIX relative Fourier squared magnitudes in [5,7] (unit residual tolerance). The reference chart retains its arbitrary physical comparison mode h=conj(p)r. At E=0 the incident means c=e=0 and nonnegative offsets v=u=1; f=±i and the first mode r is arbitrary unit. No division by E is made.

### 22.2. Two complementary compact parameterizations of the single-critical chart

The checker uses precisely two three-real-coordinate compact charts covering all U with |C|≥1/250. Unit semicircles and nonnegative offset circles are represented exactly by the rational functions
A(k)=2k/(1+k²), B(k)=(1−k²)/(1+k²), -1≤k≤1.
A is nondecreasing on [-1,1]; B depends only on |k| and decreases with it. A signed semicircle σ B(k)+i A(k), σ∈{−1,1}, covers every unit complex point (imaginary coordinate sign via k); both real-axis and imaginary-axis boundaries are included. Its interval endpoint values are evaluated directly as exact rational quotients with outward grid rounding, using monotonicity rather than a dependency-prone interval quotient.

**Mode 0 (direct physical-mode bulk).** For covariance d of U take
d=σ_C B(k)+i A(k), k∈[1/8,1], σ_C=±1,
and require |C|≥1/250. Since S≥0, this covers exactly the portion |C|≤63/65 with that floor (allowing conservative endpoint rounding). S>0, so the mean coordinates can be reconstructed without singular division by S. The V covariance f is σ_T i, σ_T=±1.

The two literal first modes p,r may be simultaneously multiplied by a third root of unity by a cyclic row relabel, leaving h=conj p r unchanged and preserving physical Fourier masses. In addition, simultaneous conjugation by quaternion K followed by negation of both row arrays sends their literal canonical real profile means and modes to negatives, preserves positive offsets and covariance modes, and replaces the physical twist by its conjugate. Hence the first mode p can be rotated by a sixth root of unity into the closed principal 60-degree arc arg(p)∈[−π/6,π/6], without changing physical compatibility or any covariance magnitude. Represent this p as B(j)+i A(j), j∈[−27/100,27/100], a slightly larger rational domain since tan(π/12)=2−sqrt3<27/100. The actual h is arbitrary unit, represented h=σ_h B(l)+i A(l) with l∈[−1,1] and σ_h=±1. Put r=p h, λ=conj(p)^3. The actual incident harmonic gives m=a+b d=−C conj(d)λ. Recover b=Im(m)/S and a=Re(m)−C b. Reject if either mean interval misses [-1,1]; otherwise reconstruct t=sqrt(1−a²), s=sqrt(1−b²). Both covariance modes and unit phases have exact shape-dependent bounds. The compact parameter box is (k,j,l), with eight sign branches (σ_C,σ_T,σ_h). Every actual U/V0 comparison in this bulk has a representative here; the box can include extra nonphysical shapes, making rejection conservative.

**Mode 1 (real-covariance endpoint cap).** This covers the complementary |C|≥63/65 including S=0 and both real covariance endpoints. Retain the positive-offset and S≥0 normalization and use simultaneous K conjugation and negation of both arrays, if needed, to arrange a≥0. Parameterize freely
a=A(k_a), t=B(k_a), k_a∈[0,1];
b=A(k_b), s=B(k_b), k_b∈[-1,1].
For sign σ_C, solve the exact covariance radical C=ab+σ_C sqrt(a²+b²+(ab)²), with |C|≥63/65. There is no division by S. Use S=sqrt(1−C²), d=C+iS and the native incident cube identity λ=−d(a+b d)/C. Again f=σ_T i and h=σ_h B(l)+i A(l). The cap compact box is (k_a,k_b,l) with eight sign branches. Its |C| bound overlaps the bulk at 63/65 because B(1/8)=63/65. No actual near-real or endpoint shape is omitted.

For the cap interval evaluator, the absolute covariance radical F=|C|=sqrt((1+b²)a²+b²)+σ_C ab is separately convex in a and b (a convex Euclidean norm plus affine function when the other coordinate is fixed). Thus its maximum on a real rectangle is attained at a corner. The checker safely intersects its direct interval enclosure with the exact outward corner maximum. Also F²=a²+b²+2σ_C F ab gives F²(1+a²)≥a² and F²(1+b²)≥b² by completing squares, hence F≥|a|/sqrt(1+a²), F≥|b|/sqrt(1+b²). The minima of these lower expressions on a box follow by monotonicity in absolute coordinate. These are only necessary enclosures, so no actual root is lost. The dyadic comparison floors for 1/250 and 63/65 are rounded DOWN, and the p interval ±27/100 rounded OUTWARD.

### 22.3. Exact six affine strips and complete interval coverage

For either compact chart use the literal P,Q,R,S mean and nonzero Fourier coefficient formulas of §20.3 with c=e=0,v=u=1, f=σ_T i. The six physical relative Fourier coefficients are P+conjη Q and ηR+S at each of three characters; for nonzero characters divide all relevant profiles by the common unit p or conj p, preserving norms and cross terms. At each frequency the product coefficient moduli |P|,|Q|,|R|,|S|≤6: every pointwise product's modulus is at most six because each scaled incident component modulus≤sqrt6, and normalized Fourier averaging preserves that bound. Thus clip individual real/imag parts into [-6,6], squared magnitudes into [0,36], and cross coefficients' real/imag parts into [-36,36]. These are conservative analytical bounds on actual shapes, not artificial constraints.

Write η=X+iY unit. The six masses as in §20.2 are affine c_j+A_jX+B_jY. For margin one, enlarge each c_j interval by [-1,1] before any test, so actual residual tolerance permits some c'_j in that interval with exact equality. These are six independent interval affine strips, conservative even when the actual residual shifts are correlated.

For any candidate, c'_j²≤A_j²+B_j². For rows i,j let D=A_iB_j−A_jB_i, X*=B_i c'_j−B_j c'_i, Y*=A_j c'_i−A_i c'_j. Every unit solution implies X*²+Y*²=D² and c'_k D+A_kX*+B_kY*=0 even for D=0. The checker first tests the two mean rows for individual bounds and this pair identity, optionally dividing by D only when its interval guaranteed absolute lower bound exceeds 1/1024. The resulting η intervals are intersected with the unit component box, and all full rows checked against them. Choose a pair with largest guaranteed determinant magnitude for stable interval Cramer; if none is bounded away from zero, test all pair identities and triple consistency without any division. This is an exhaustive necessary-condition check for each box: any rejected box cannot contain a true residual-feasible actual comparison. It never rejects simply because rank may be deficient.

The standalone C++17 checker uses exact fixed-point endpoints (integer/2^26), signed 128-bit products, exact directed floor/ceil division (sign cases), exact integer square-root comparison and checked narrowing with -ftrapv, assertions enabled. Floating square-root estimates only propose integer roots checked by square comparisons. Signed semicircle/offset endpoint rational functions use integer formulas. The three compact coordinates are split cyclically into two closed boxes at exact grid midpoints; each split covers its entire parent. The checker reports failure if depth cap, node cap or any unresolved box remains. Completed branches verify 2*leaves=nodes+1. No floating-point tolerance or numerical optimizer enters any acceptance assertion.

### 22.4. Complete executed margin tolerance one

Compiled with g++ -O3 -ftrapv -std=c++17, assertions enabled. Command for each mode 0/1 and sign C, sign T, sign h (real part) in {-1,1}: executable mode C T h 48 100000000 1000. Last argument is exact millimass tolerance; 1000 means one. Both parameterizations include imaginary-coordinate endpoints automatically through the signed semicircle.

| mode | sign C | sign T | sign h.real | visited nodes | rejected leaves | max depth |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | -1 | -1 | -1 | 136673 | 68337 | 24 |
| 0 | -1 | -1 | 1 | 194321 | 97161 | 24 |
| 0 | -1 | 1 | -1 | 120073 | 60037 | 24 |
| 0 | -1 | 1 | 1 | 201603 | 100802 | 24 |
| 0 | 1 | -1 | -1 | 117357 | 58679 | 26 |
| 0 | 1 | -1 | 1 | 148057 | 74029 | 27 |
| 0 | 1 | 1 | -1 | 110023 | 55012 | 27 |
| 0 | 1 | 1 | 1 | 159061 | 79531 | 26 |
| 1 | -1 | -1 | -1 | 51541 | 25771 | 28 |
| 1 | -1 | -1 | 1 | 50189 | 25095 | 28 |
| 1 | -1 | 1 | -1 | 54813 | 27407 | 28 |
| 1 | -1 | 1 | 1 | 49325 | 24663 | 28 |
| 1 | 1 | -1 | -1 | 387523 | 193762 | 38 |
| 1 | 1 | -1 | 1 | 418863 | 209432 | 38 |
| 1 | 1 | 1 | -1 | 363953 | 181977 | 38 |
| 1 | 1 | 1 | 1 | 464177 | 232089 | 38 |

Total 3,027,552 nodes, 1,513,784 rejected leaves, maximum depth 38, ZERO unresolved and all stacks empty. Thus the single-critical comparison cannot satisfy all six residual strips of tolerance one, even with arbitrary η. The physical perturbation of §22.1 gives residuals at most 9/10 for any putative fully compatible pair at min covariance bound 1/200: contradiction. The exact zero-tolerance and half-tolerance covers also completed, but are nested and not counted as separate settlements. The exploratory larger tolerance 1.5 did not complete all branches and is NOT claimed.

### Scope

All actual full twisted relative comparisons now have both real covariance magnitudes strictly greater than 1/200, giving a uniform nonzero denominator on both actual incident cubes. This is not a proof that no twisted comparison exists elsewhere; the full four-parameter nonzero-covariance domain remains outstanding. It builds on the audited both-zero physical margin §21.3 and the literal twist equations §20.3. No new global dimension-six MUB claim. Independent nonauthor mathematical proof and code audit PASS, including full physical swap and beta twist normalization, common first-mode 60-degree sector, exact complementary Cayley chart domains, covariance range bounds, all literal product/coefficient clips and residual-strip Cramer identities, and the one-link perturbation. Independently compiled with g++ -O3 -ftrapv and reran all 16 complete branches at exact tolerance one, matching every node/depth/leaf reason count and EXIT0. No claim beyond the strict both-covariance floor.

## 追加锚（本行以下为增补区）

## 23. Real covariance endpoint margin, arbitrary physical twist

Author contribution: Alexa, MUB research line, 29 December 2026. Continuation of the merged [single-zero margin #1445](https://github.com/the-omega-institute/trureturing-source-theories/pull/1445), actual source commit e118a06a480ded8bff694a7ef4b52961bae835e7, with exact companion [experiments #4051](https://github.com/the-omega-institute/trureturing-experiments/pull/4051).

**Theorem 23.1.** All full compatible pairs in the normalized physical arbitrary-twist Incident chart of §20–22 satisfy 1/200 < min(|C|,|E|) ≤ max(|C|,|E|) < 1−1/2,000,000. This strengthens the strict both-zero bound. It is a written analytic argument plus completed exact reference interval cover, not whole Lean-kernel proof or arbitrary MUB quartets.

### Normalization and endpoint coordinates

Swap the two links if necessary, using the common phase normalization from §22 to restore the first to an Incident and replace the unit twist by its conjugate. Thus U is the link whose covariance is near the real endpoint. The same §22 sign/conjugation operations normalize all offsets to nonnegative values; row permutations act simultaneously on U,V. Denote actual means a,b; offsets t,s; unit modes p,q=pd; d=C+iS; a²+t²=b²+s²=1. The exact Incident equations are |a+b d|²=C², C conj(p³)=-d(a+b d), and likewise on V. If needed use simultaneous K-conjugation plus negation on both arrays to normalize a+σb≥0, where σ=sign C. This preserves actual compatibility and reverses both means while retaining nonnegative offsets (this negates both real profiles and their modes p,q, hence leaves d=q/p unchanged, and conjugates η, as already audited).

At C=σ=±1, the covariance equality gives a+σb=1, necessarily a∈[0,1], b=σ(1−a). The cubic relation gives p³=−1. Simultaneous cyclic row relabeling fixes p=−1. Then d=σ, λ=conj p³=−1, offsets are t=√(1−a²), s=√(1−b²). V's covariance E is nonzero with |E|>1/200 by §22 for actual compatible pairs in the neighborhood; the reference checker only assumes |E|≥1/200, independently of whether the reference pair is exactly compatible.

### Two compact reference charts

Let A(k)=2k/(1+k²), B(k)=(1−k²)/(1+k²). Mode 0: any |E|≤63/65 has k∈[1/8,1], E=sign(E)B(k), T=sign(T)A(k), f=E+iT, and an arbitrary unit h=r conj p is represented as sign(h.real) B(j)+i A(j), j∈[-1,1]. Here p=-1 ⇒ r=-h. Recover λ_V=conj(r³), n=−E conj f λ_V, e=Im n/T, c=Re n−E e, v=√(1−c²), u=√(1−e²). This covers all actual means and modes, no inverse singularity T=0. Mode 1: |E|≥63/65, use c=A(k),v=B(k), e=A(j),u=B(j), k,j∈[-1,1]; |E|=sqrt(c²+e²+c²e²)+sign(E)ce; T=sign(T)√(1−E²), f=E+iT; λ_V=−f(c+e f)/E. Then h³=−conj λ_V; use exact principal cube inverse and three rotations, sign(h.imag) inherited from sign(Im h³) on principal arc, retain both on zero endpoints. This includes real E endpoints. The exact integer sqrt and monotone cubic tested in §19 and §22 apply without change.

Both charts have just 3 real variables, including U's a∈[0,1]. For each box use the same six Fourier profiles and interval affine stripe necessity as §22; the reference permits residuals of magnitude ≤1/2, and row c is enlarged by ±1/2. The complete branch list is mode0 all signs C,E,T,h.real ±1, mode1 signs C,E,T ±1 (dummy h.real=1). Exact checker path [real-endpoint-margin-check.cpp](https://github.com/the-omega-institute/trureturing-experiments/blob/a60ab63bcba642cabf00a76c0075b1d634cdc4bd/experiments/mub-incident-chart-interval/real-endpoint-margin-check.cpp). Compile g++ -O3 -ftrapv -std=c++17. Run each branch with arguments 'mode signC signE signT signH 48 100000000 500'. The complete author command across all 24 branches exited 0; each branch enforces no unresolved boxes, empty stack and the leaf identity 2*leaves=nodes+1. Maximum observed depth 35. Independent nonauthor analytic/code audit PASS; three selected count lines were independently executed using the existing compiled artifact.

### Quantitative perturbation from near-real actual link

Suppose |C|≥1−ε, ε≤1/4, set σ=sign C and normalize a+σb≥0 as above. Since a²+b²+2Cab=C², exact
(a+σb)²=C²+2(σ−C)ab,
hence |(a+σb)²−1|≤4ε and |a+σb−1|≤4ε (denominator a+σb+1≥1). Set a0=clamp(a,0,1), b0=σ(1−a0). Since |b|≤1 and a+σb≥1−4ε, a≥−4ε and a≤1; |a−a0|≤4ε, |b−b0|≤8ε. Put t0=√(1−a0²), s0=√(1−b0²), d0=σ. Then |t−t0|≤sqrt(8ε)<3 sqrt ε, |s−s0|≤sqrt(16ε)=4sqrt ε, |d−σ|≤sqrt(2ε). With m=a+b d, |m−1|≤4ε+sqrt(2ε), and |C conj d−1|=|S|≤sqrt(2ε). The covariance cubic identity gives
|p³+1|=|m−C conj d|/|C|≤(4ε+2sqrt(2ε))/(1−ε)<7sqrt ε.
Choose nearest cube root p0³=−1; angular difference ≤π/3, so |p³−p0³|=|p−p0| |p²+p p0+p0²|≥2|p−p0|. Thus |p−p0|<3.5sqrt ε. The corresponding q0=p0d0 differs from q=pd by <5sqrt ε.

Exact inverse Fourier x_i=a+2Re(p ω^i), y_i=b+2Re(q ω^i) shows |x−x0|<9sqrt ε and |y−y0|<14sqrt ε: use 4ε≤2sqrt ε and 8ε≤4sqrt ε, respectively. Together with offset bounds quaternion row distance <sqrt(9²+14²+3²+4²)sqrt ε<18sqrt ε (302<324). The endpoint U0 has exact literal flatness and exact pointwise squared norm 6: means/offsets obey circles, and the covariance harmonic cubic constraint is exact. Both U and U0 therefore have rows norm sqrt6; V rows unchanged. Relative row distance <18sqrt6 sqrt ε<45sqrt ε. Normalized complex Fourier coefficients therefore differ by <45sqrt ε, both arrays have coefficients of magnitude ≤6. Squared masses differ by <540sqrt ε. For ε=1/2,000,000, 540²/2,000,000 < 1/4, hence all six reference residuals would be strictly below 1/2, contradicting the complete exact reference certificate. This proves max(|C|,|E|)<1−1/2,000,000 on the entire physical arbitrary-twist chart. The prior result supplies |E|>1/200 after swapping. The author replay has completed, and independent nonauthor proof/code audit passed; three representative branch counts independently reran and matched.

### Author complete replay receipt

All 24 exact branches ran together with xargs -P 4 -n 8 using the command parameters above, final process EXIT0. Three representative count lines were independently rerun by a nonauthor using the compiled artifact SHA256 340668060b080a7c94449e3e9dd58a37fd6aa45d0554671058b302b12a32cafc. Grouping uses sign order C,E,T,H. Lambda=−1 and all Fourier expressions source §20.3, no approximate residual tolerance.

- mode0 C− E− all four T,H: 514121 nodes depth27 each.
- mode0 C− E+ T+ both H, and T− both H: 647391 depth27 each.
- mode0 C+ E− H+ both T: 2889307 depth32 each; H− both T: 1419127 depth30 each.
- mode0 C+ E+ H+ both T: 3830903 depth30 each; H− both T: 2488763 depth35 each.
- mode1 C− E− both T: 2693 depth18 each.
- mode1 C− E+ both T: 36807 depth29 each.
- mode1 C+ E− both T: 118915 depth28 each.
- mode1 C+ E+ both T: 899231 depth35 each.

All reported branch summaries show zero unresolved, stack0. By design the executable returns nonzero if any unresolved or leftover stack occurs; xargs exits nonzero if any branch fails. Thus full coverage is verified even where individual count lines were truncated. Total 28,017,540 nodes, 14,008,782 rejected leaves, maximum depth 35, all 24 branches completed with zero unresolved and empty stacks. Independent review covered analytic proof and checker source and replayed the three selected lines (647391,1419127,118915 nodes); the other 21 branches are author replay only, no independent all-24 rerun claimed.

### 23.2. A complete four-dimensional actual bulk branch

In the normalized arbitrary-twist actual physical chart of §20–22, arrange |C|≥|E|; all offsets nonnegative; S≥0. The common cyclic shift and simultaneous K-conjugation+negation from §22 place p in principal 60° sector; the latter negates both real profiles and therefore both Fourier modes, retaining d=q/p and f, while conjugating the physical unit twist; cyclic row reversal conjugates the covariance modes. The following statement is about resulting normalized coordinates only: the branch C,E≥0, T≥0, Re h≥0, 1/250≤C≤63/65, 0≤E≤C is impossible at exact six physical relative masses. No other sign branch claimed. By §22, retrospectively E>1/200 for full compatibility, but no such extra bound used.

Proof: write d=B(k)+i A(k), f=B(l)+i A(l), k,l∈[1/8,1], p=B(j)+i A(j), j∈[-27/100,27/100], h=B(v)+i A(v), v∈[-1,1]. A(x)=2x/(1+x²), B(x)=(1−x²)/(1+x²). This closed four-real-coordinate product covers exactly the indicated bulk branch (with a slight overcover in p), including E=0. S,T>0. The exact harmonic equations reconstruct m=−C conj(d) conj(p³), n=−E conj(f) conj((ph)³), b=Im m/S, a=Re m−Cb, e=Im n/T,c=Re n−Ee, with nonnegative offsets given by circle radicals. These formulas are valid even E=0 because T is nonzero and no E division is used. The exact six affine Fourier profiles and necessary unit/Cramer/triple identities are identical to §22; no residual enlargement. All bound/clipping and fixed grid interval arithmetic derive from the audited §22 approach.

Checker in [positive-bulk-check.cpp](https://github.com/the-omega-institute/trureturing-experiments/blob/a60ab63bcba642cabf00a76c0075b1d634cdc4bd/experiments/mub-incident-chart-interval/positive-bulk-check.cpp). Compile g++ -O3 -ftrapv -std=c++17, assertions enabled. Run 1 1 1 1 56 200000000. EXIT0, nodes 58,305,207, depth40, zero unresolved, stack0, leaves 29,152,604 (=226477 domain + 873127 physical mean/mode/offset + 28053000 affine). This is one closed positive bulk branch, not all arbitrary-twist comparisons. Independent nonauthor analytic and checker source audit PASS, comparing the actual library Fourier profiles and exact compact parameterization. Full 58M branch is author replay only; no independent full rerun claimed due resource constraints. No proof of unrestricted MUB6.

## 追加锚（本行以下为增补区）

## 24. Gauge-invariant third-edge covariance and companion bulk exclusion

Author contribution: Alexa, MUB research line, 29 December 2026. Continuation of merged [real-endpoint and positive bulk #1450](https://github.com/the-omega-institute/trureturing-source-theories/pull/1450), protected source commit a6caee63745560da9fc79ea00d96d6f8163c5657, with companion exact [experiments #4056](https://github.com/the-omega-institute/trureturing-experiments/pull/4056).

**Theorem 24.1.** Every actual compatible triangle admits any of its three vertices as a physical compatible ScaledRows base, and every edge has an intrinsic squared covariance, given by the two gauge-free Fourier product formulas below. Thus the strict covariance margins and largest-two vertex ordering apply to all three edges. In addition, §24.2 excludes the negative-h companion positive same-handed bulk without invoking that ordering.

Use scaled actual physical rows U,V of squared norm six, and let W=star(U)V denote literal relative quaternion row. RowCompatible implies W's two complex components each have all three normalized Fourier squared masses six. Set W'=W/√6, as scaled rows with squared norm six and each Fourier mass one. Let U'=star(U) (star preserves all three masses by component conjugation/phase or character reversal). Then star(U')W'=U(star(U)V)/√6=√6 V, which has each relative squared mass six. Thus U',W' satisfy the same actual RowCompatible assumptions as U,V. Similarly V'=star(V), W''=star(W)/√6 produce the other rebased vertex. The arbitrary-twist attachment works at every vertex, so any physical edge normalized to an Incident must satisfy the two strict margins of §22–23: 1/200<|C_edge|<1−1/2,000,000. The orientation reversals or different unit phase gauges change signs/conjugations but not |C_edge|; the following intrinsic formula proves gauge invariance.

For W unrenormalized, write its four nonzero normalized Fourier complex coefficients as Zα+, Zα−, Zβ+, Zβ−, each squared modulus six. Projected affine lines (actual flatPair direction theorem) yield unit direction multipliers A,B and normalized scalar Fourier modes p,q, all modulus one, so Zα+=√6 A p, Zα−=√6 A conj p, Zβ+=√6 B q, Zβ−=√6 B conj q. Any choice of sign for A or B changes the corresponding p or q sign and hence preserves C_W². The exact product
K=Zβ+ Zα− conj Zβ− conj Zα+ = 36 (q conj p)²,
so C_W²=(1+Re(K)/36)/2. This is invariant under all constant component phases and common cyclic row relabeling (each frequency's root-of-unity multiplier cancels), and reversal conjugates K, preserving its real part. It is also invariant under quaternion star: alpha profile conjugates, its Fourier Z± swap and conjugate, so the ratio Zα+/Zα− is unchanged because this ratio is unit; beta both negate, hence its ratio is unchanged. Equivalently the scalar mode p is unchanged when the alpha affine-line direction A conjugates. No relative orientation assumption.

Therefore the exact strict interval
36(2/40000−1) < Re(K) < 36(2(1−1/2,000,000)²−1)
is a necessary condition for every actual normalized compatible pair, in addition to their own covariance bounds and the six affine equations. Here W Fourier profiles are the very same P+conjηQ, ηR+S from §20.3. This supplies a directly evaluable gauge-free quartic in η (after the actual unit condition). It uses all three vertices and no assumed common left normal; it is not claimed to exclude further full regions until checked.

Equivalent stronger interval implementation form: let L=Zα+ conj Zβ+ + Zα− conj Zβ−. Then L=6 A conj B (p conj q+conj p q)=12 A conj B C_W. Thus C_W²=|L|²/144 exactly. The constraints 144/40000 < |L|² < 144(1−1/2,000,000)² are equivalent to the previous quartic real-part test under the physical Fourier mass gates. They require fewer products and typically give tighter interval enclosures. Both formulas and actual rebase have a separately prepared native Lean4.35 module KramersThirdEdgeCovariance, checked locally on the actual supplier with standard axioms only; native protected integration is a separate step. The exact analytic attachment independently audited PASS, including both triangle orientations, all scale factors and gauge invariance.

Exact author replay: Python standard-library Fraction, seed 20261229, 4096 rational quaternion rebase panels and 4096 rational unit-mode/gauge panels PASS, checking squared norms and both rebased quaternion multiplication identities, both intrinsic covariance formulas, arbitrary independent direction phases, row reversal and quaternion star. These are exact controls, not the proof; the analytic identities and locally checked native candidate supply the proof.

### Largest-two vertex reduction
The three physical triangle edges have intrinsic nonnegative covariance magnitudes, invariant under orientation and all normalization gauges. Choose the vertex incident to the two largest magnitudes (ties arbitrary); every pair of distinct edges in a triangle meets at a vertex. The actual rebase theorem and original pair give physical compatible ScaledRows at that vertex. Normalize and swap to arrange |C|≥|E|≥|C_W|. In the gauge-free cross-spectrum this gives the additional exact necessary inequality |L|²≤144 E², while retaining the universal strict floor. Thus it suffices for global exclusion of this actual chart to eliminate every normalized branch satisfying the largest-two representative condition; any single branch exclusion using this extra inequality must not be misreported as unconditional at an arbitrary chosen vertex.

### 24.2. Third-edge-assisted exclusion of the companion negative-h bulk

On the actual normalized arbitrary-twist chart, C,E,T≥0, C≥E, both C,E within [1/200,63/65], S≥0, all offsets nonnegative, p in principal 60° sector and Re h≤0, no full compatible comparison is possible. This uses the independently reviewed intrinsic third-edge covariance margins and no largest-two ordering condition.

Same direct four-real-coordinate bulk parameterization as §23.2: signed covariance semicircles k,l∈[1/8,1], p=Cayley(j) with j∈[-.27,.27] outward overcover, h=−B(v)+i A(v), v∈[-1,1]; reconstruct means from exact cubic harmonics, offsets positive radicals. Actual C,E strictly>1/200 by prior §22; use downward-rounded floor in closed interval checker. Six actual relative Fourier equations as before. The new pruning changes only necessary conditions:

1. In the affine solver, retain η real and imaginary enclosures from Cramer. For every row c+aX+bY=0, when interval a excludes zero by magnitude lower bound >1/1024, intersect X with (-c−bY)/a; likewise for Y. Iterate twice. These are exact necessary enclosures independent of which row generated them. Intersect unit circle coordinate bounds using √(1−Y²), √(1−X²); if existing coordinate sign is known use signed branch, otherwise use symmetric interval containing both. Check X²+Y² contains1. All divisions are sign guarded; all prior individual/pair/triple tests retained.
2. Build actual Fourier modes Zα+=Pr+iPi+conjη (Qr+iQi), Zβ+=η(Rr+iRi)+(Sr+iSi), Zα−=conj Pr+i conj Pi+conjη(conj Qr+i conj Qi), Zβ−=η(conj Rr+i conj Ri)+(conj Sr+i conj Si). As in §23 profiles are divided by common unit p at + and conj p at −, which cancels in each Zα± conj Zβ± cross product. Each actual mode has norm²6. Intersect real and imaginary parts with ±√6 outward, test norm²6. Then L=Zα+ conj Zβ+ + Zα− conj Zβ−. By the third-edge theorem, exact actual interval must intersect 144/40000 < |L|² < 144(1−1/2,000,000)². Checker uses closed bounds rounded outward by directed integer division. This only rejects provably impossible boxes; no largest-two condition used for this branch.

Exact checker [third-edge-negative-h-bulk-check.cpp](https://github.com/the-omega-institute/trureturing-experiments/blob/6c938ac24b63fa95b8ec7b976e71c5eb4a6898ee/experiments/mub-incident-chart-interval/third-edge-negative-h-bulk-check.cpp). Compile g++ -O3 -ftrapv -std=c++17 with assertions. Run arguments 1 1 1 -1 56 100000000. Author complete EXIT0, 13,310,689 nodes, max depth36, zero unresolved, stack0, leaves 6,655,345 = 60,167 ordered domain +471,032 physical mean/mode +6,124,146 affine/cross-spectrum. No other sign branch implied. Together with positive-h §23.2 covers both h signs in the normalized positive same-handed bulk without using largest-two selection. Independent nonauthor analytic and code audit PASS, including all new affine propagation, unit strip and cross-spectrum calculations. Full 13M branch author replay only; no independent duplicate run claimed.

## 追加锚（本行以下为增补区）

## 25. Independent handedness normalization and largest-two mixed-sign bulk

Author contribution: Alexa, MUB research line, 29 December 2026. Continuation of merged [third-edge covariance #1455](https://github.com/the-omega-institute/trureturing-source-theories/pull/1455), actual protected commit 0139b920cc41307fe30c75c5bfd500f40093685f, with exact companion [experiments #4059](https://github.com/the-omega-institute/trureturing-experiments/pull/4059).

**Theorem 25.1.** In any actual arbitrary-twist compatible pair with nonnegative offsets, the second covariance handedness can be reversed independently without changing the first Incident or the second real covariance. In consequence the positive-positive bulk exclusion of §23 and §24 holds for both original handednesses.

Take actual canonical U=(α,β) and actual V=(γ,ηδ) with γ=c−iv, δ=u+ie, offsets v,u≥0 and |η|=1. Quaternion multiplication in pair notation (A,B) represents A+B J. Right multiplication by K=iJ maps (A,B)→(iB,iA). Right multiplication by a complex unit z maps (A,B)→(Az,B conj z). Thus, keeping U fixed, apply to V in order right K, right conjη, then negation (right −1). The transformed physical rows are exactly
[
V'=(e−iu, −η(v+ic)).
]
Write canonical V0'=(e−iu,v+ic), actual twist η'=-η. This exchanges means c,e and offsets v,u, retaining nonnegative offsets and actual unit row norm. The scalar first/second centered real Fourier modes are exchanged, so r'=r f and f'=conj f, hence real E is unchanged while T changes sign.

Each of the three right multiplications preserves actual compatibility with U: the literal relative row star(U_i)V_i undergoes the same right multiplication; right K exchanges the two complex components and multiplies each by i, right complex unit multiplies components by unit phases, and negation does likewise. All actual three normalized Fourier magnitudes of each complex component are preserved. The physical incident gates are preserved by the same operations. No assumption that a common normal exists is used. Zero offsets and T=0 included.

Therefore after the usual common cyclic reversal arranging S≥0, choose independently T≥0 (apply this exact transformation iff T<0). The standard common cyclic shift and simultaneous K conjugation+negation arrange p in the principal 60-degree sector while retaining both real covariance signs and chosen handedness. The latter negates both real profiles and scalar Fourier modes, leaving covariance d,f unchanged and conjugating η. The comparison h remains arbitrary; its two real-part signs are already fully covered.

Consequently §23.2 and §24.2 together exclude every actual normalized arbitrary-twist pair with positive C,E and both magnitudes ≤63/65, regardless of original handedness. The original executed checker branches had S,T≥0, but the exact physical symmetry removes that restriction, without rerunning a checker. No claim for negative covariance signs, cap, or unrestricted MUB6. The new proof is exact physical reduction, not a new computational region.

Independent analytic nonauthor review PASS. Exact author controls: Python standard-library Fraction, 8192 rational unit phases and arbitrary literal quaternion row pairs, right K/conjugate phase/negation factor, actual relative-product association, component magnitude swap and mode handedness reversal all PASS. Native candidate actual `normalize_second_handedness` theorem locally compiled Lean4.35 std3, keeps U literal and E exactly, preserving nonnegative offsets and choosing second imaginary covariance ≥0. Native integration separate from the external interval exclusions.

### 25.2. Largest-two representative mixed-sign bulk exclusion

Scope: actual arbitrary-twist Incidents with normalized C≥0, E≤0, S,T≥0, |C|≥|E|, both covariance magnitudes in [1/200,63/65], p principal 60-degree sector, Re h≥0, plus the exact extra condition |C_W|≤|E|. This extra condition is ensured when choosing the actual triangle vertex incident to the two largest intrinsic covariance magnitudes (§24.1). It is NOT true automatically at an arbitrary base and is not an unconditional mixed-sign branch theorem.

Use precisely the previous unconditional negative-h direct checker, with sign arguments C+ E− T+ H+, and one additional necessary interval condition: cross-spectrum squared norm L2 must satisfy L2 ≤144 E². Thus its directed interval lower bound cannot exceed the outward upper bound of 144 E². No extra approximation or clipping is introduced. The same direct Cayley coordinate domain, exact harmonic mean reconstruction, six affine mass tests and gauge-free third-edge strict margin apply. The new bound is mathematically necessary in the largest-two representative, including ties.

Checker [largest-two-mixed-bulk-check.cpp](https://github.com/the-omega-institute/trureturing-experiments/blob/7f8bd32e94c941c1ae145879429d5caabd81c20d/experiments/mub-incident-chart-interval/largest-two-mixed-bulk-check.cpp). Compile g++ -O3 -ftrapv -std=c++17. Run 1 -1 1 1 56 100000000. Author complete EXIT0: 27,702,955 nodes, 13,851,478 rejected leaves =117,066 ordered-domain +560,428 physical mean/mode +13,173,984 affine/cross-spectrum, maximum depth36, zero unresolved/stack. Independent analytic/code review PASS including exact source comparison of the new ordering inequality, previous propagation and cross-spectrum retained. Full 27M branch author replay only; no independent full rerun claimed. Do not claim other h signs, other real signs, cap, unrestricted MUB6 or arbitrary-base mixed-sign comparison.

## 追加锚（本行以下为增补区）

## 26. Entire actual all-bulk triangle excluded by intrinsic signed orientation

Author contribution: Alexa, MUB research line, 29 December 2026. Continuation of merged [independent handedness and representative mixed bulk #1458](https://github.com/the-omega-institute/trureturing-source-theories/pull/1458), actual protected source commit f58b663e0cefc8c7d00659439deb3047cd13ce0a, with complete exact receipt [experiments #4063](https://github.com/the-omega-institute/trureturing-experiments/pull/4063).

**Theorem 26.1.** Every hypothetical fully compatible actual arbitrary-twist triangle has at least one intrinsic covariance magnitude >63/65 and every edge magnitude strictly in (1/200,1−1/2,000,000). This excludes the whole actual all-bulk region for all signed directions, handednesses, gauge/base choices and zero offsets.

For a scaled actual physical row array Q of norm² six and both flatPair gates, each projected complex component has nonzero centered modes of mass one. Its three values lie on a unique affine line (by the actual flatPair direction theorem), which is nonconstant because its centered modes are nonzero. Let b be the perpendicular offset: the closest point of that affine line to zero, uniquely determined. If b≠0 choose its oriented unit direction A=i b/|b|. If b=0, choose either unit direction along the line. Thus write each projected profile z_i=A x_i−i A t with x_i real, t=|b|≥0; this also holds when b=0. For the beta line choose oriented unit B in exactly the same manner and write w_i=B y_i−i B s, s≥0. In canonical Incident coordinates with α=x−it and β=s+iy, these choices are A=1 and B=i; indeed B y−iB s=s+i y. The scalar modes p=mode x and q=mode y are unit. Define signed edge covariance C=Re(q conj p) after the specified choices. By the established strict floor actual compatible edges have C≠0.

Constant unit complex component rephasing takes b→zb and A→zA, preserving the oriented scalar profile exactly; at zero offset transport the chosen direction likewise. A physical right exchange of alpha and beta, with unit phases, swaps these two scalar profiles and preserves real C. Thus all allowed normalization complex phases and swaps preserve the signed C when one transports the chosen zero-offset directions. Quaternion star acts (α,β)→(conj α,−β): for alpha, oriented direction becomes −conj A (since bα' = conj bα and i conj bα = −conj(i bα)), so its scalar profile becomes −x while t remains unchanged; for beta, oriented direction becomes −B with scalar profile y unchanged. If either perpendicular offset is zero choose the reversed orientation by these same transported rules. Reversing twice restores the original orientations, and star thus reverses signed C.

Any chosen orientations can be realized by actual common-left and independent-right normalization at any vertex. For the first incident U directions A_U,B_U from above, choose common unit l with l² A_U B_U=i, and r_U=conj(l A_U). Its alpha line direction becomes l A_U r_U=1, beta line direction becomes l B_U conj r_U=i, and both perpendicular offsets become the literal −it,s as required. This preserves the oriented scalar profiles and produces canonical U with nonnegative offsets. For V choose r_V=conj(l A_V), and set η=(l² A_V B_V)/i. Alpha direction is 1; the actual beta direction is iη, so divide only canonical beta by η and retain actual twist η. Both perpendicular offsets are again canonical nonnegative. This realizes any prescribed sign choices, including zero offsets, without imposing a common normal and without losing compatibility. Physical phase gauges preserve the oriented scalar covariance values; no new arbitrary phase in the intrinsic signed coordinate.

There are three physical edges at each actual triangle, with orientation reversal realized by quaternion star and the positive normalizing scalar √6. Assign the sign of a directed edge using the above nonzero signed C; initially choose zero-offset directions arbitrarily for each unoriented edge and transport through reversal. For each undirected edge exactly one orientation has C>0. These orientations form a tournament on three vertices. A transitive tournament has a source vertex with two positive outgoing edges, while a cyclic tournament has one positive and one negative outgoing edge at every vertex. If all three edge magnitudes are in the direct bulk ≤63/65, the actual positive-positive bulk exclusion (all handedness by independent exchange) forbids the transitive orientation, taking its source as actual base; note no largest-two condition was used in that exclusion. Hence any actual compatible all-bulk triangle must be cyclic. This remains true for zero offsets because the chosen signs can be realized at the source and their reversals can be chosen consistently. At the vertex of its two largest edge magnitudes, the normalized signs are therefore mixed, after ordering |C|≥|E|. Independent handedness reduction yields S,T≥0 and common p sector, h both signs. Thus to exclude ALL actual bulk triangles it suffices to close the four mixed-sign largest-two branches C+,E− or C−,E+, h±. All four branches have now exactly closed using the same independently audited largest-two checker, as recorded below. This is only the actual arbitrary-twist chart, not arbitrary MUB6.

Independent nonauthor mathematical review PASS, specifically nonzero offset and zero offset directions, star reversal, normalization preserving chosen covariance, source vertex and largest-two representative. Native actual chosen-orientation `oriented_compatible_attachment` plus signed star and canonical identities locally Lean4.35 EXIT0 standard axioms only. Native integration separate; the finite interval exclusions are external certificates.

### Complete four-branch exact replay

Use exactly the audited checker deposited in [experiments #4059](https://github.com/the-omega-institute/trureturing-experiments/pull/4059) ([largest-two-mixed-bulk-check.cpp](https://github.com/the-omega-institute/trureturing-experiments/blob/7f8bd32e94c941c1ae145879429d5caabd81c20d/experiments/mub-incident-chart-interval/largest-two-mixed-bulk-check.cpp), exact blob 9557e393df9a1d3849c833cf827c26ba86b64e20), no code changes between these four branches. Compiler g++ -O3 -ftrapv -std=c++17, assertions enabled. Run each branch signC signE 1 signH 56 100000000. First C+ E− h+ run already individually documented in §25.2.

| sign C | sign E | sign h.real | nodes | leaves | domain | means/modes | affine/cross |
|---:|---:|---:|---:|---:|---:|---:|---:|
|1|-1|1|27702955|13851478|117066|560428|13173984|
|1|-1|-1|15104607|7552304|90881|426404|7035019|
|-1|1|1|20604303|10302152|119187|529311|9653654|
|-1|1|-1|15758691|7879346|91773|470653|7316920|

All exact author replays EXIT0, depth36 each, zero unresolved and stacks empty. Total 79,170,556 nodes and 39,585,280 rejected leaves. The three additional branches were run in one xargs -P2 invocation, all EXIT0; the first was previously run separately. Independent analytic/code audit PASS of the byte-identical common checker and its scope, independent tournament structural audit PASS, and final independent receipt arithmetic PASS (all branch and aggregate leaf counts; 418,907 domain, 1,986,796 physical and 37,179,577 affine/cross). Full 79M replay author only, no independent full duplicate rerun. Positive-positive unconditional bulk used prior two h sign completed checks (58,305,207 + 13,310,689 nodes), with actual independent handedness reduction §25.1. No extra largest-two assumption on this previous positive-positive exclusion.

**Theorem (entire actual all-bulk triangle excluded).** No full compatible pair of actual scaled quaternion row arrays in the arbitrary-twist Incident comparison chart has all three intrinsic edge covariance magnitudes at most 63/65. Proof: by prior strict bounds all three are nonzero. Orient their signs as above. If transitive, choose source vertex, normalize signs both positive and all handedness, and apply unconditional positive-positive bulk exclusion regardless of third ordering. If cyclic, choose the shared vertex of the largest two edges, normalize first ≥ second, choose both handednesses nonnegative, and apply one of the four exact mixed representative branches above, exhaustive in both real covariance signs and h.real signs. All possibilities contradict. This theorem covers arbitrary base and gauge and all nonnegative-offset endpoints within the actual physical chart. Combined with previous bounds, every hypothetical actual full compatible triangle must have at least one intrinsic covariance magnitude >63/65 and all three strictly in (1/200,1−1/2,000,000). The remaining strict-cap region, and any missing upstream arbitrary-MUB-quartet completeness, are not claimed.

### 26.2. Gauge-free signed third-edge orientation and remaining cap branch partition

Let all three actual relative Fourier masses be six on both components. For an oriented alpha line z_i=A x_i−i A t, beta w_i=B y_i−i B s with |A|=|B|=1, t,s≥0, unit normalized centered scalar modes p,q, the unrenormalized relative coefficients satisfy Zα±=√6 A p^(±), Zβ±=√6 B q^(±), with p^(-)=conj p and analogous q. The mean coefficient Zα0 has perpendicular offset bα to its affine line; the corresponding beta offset bβ. In unrenormalized relative coordinates, |bα|=t,|bβ|=s (use t,s scaled to this edge, not its renormalized Incident). Projection onto the oriented real line is (Zα0+A² conj Zα0)/2, so
Bα:=6 Zα0−Zα+ Zα− conj Zα0=12 bα=−12i A t,
Bβ:=6 Zβ0−Zβ+ Zβ− conj Zβ0=12 bβ=−12i B s.
Here the same symbol B for beta direction and Bβ for the displayed invariant are distinct. Define L=Zα+ conj Zβ+ + Zα− conj Zβ−; exactly L=12 A conj B C_W with signed normalized third-edge covariance C_W. Then
Re(L conj(Bα) Bβ)=1728 t s C_W.
This real expression is invariant under arbitrary constant unit complex direction phases, and changes sign under quaternion star (as signed covariance does). At zero offsets it vanishes even if the chosen directed scalar C_W has either sign. Thus the weak signed inequality remains necessary without dividing by offsets, including zero.

For a cyclic signed-edge tournament at the chosen largest-two vertex, normalized C>0,E<0 implies the directed relative edge W=U→V is positive (base→U positive, U→V positive, V→base positive). C<0,E>0 implies W negative. Therefore sign(C) Re(L conj(Bα) Bβ)≥0 is necessary on cyclic mixed branches. There is no such condition for arbitrary-base mixed pairs without the proven cyclic choice. The formula uses only the actual Fourier profiles §20.3; common unit p/conj p factors used for nonzero modes cancel both in L and Zα+Zα−, Zβ+Zβ−.

After complete all-bulk exclusion, any remaining actual compatible triangle has at least one edge magnitude >63/65. If its tournament is cyclic, choose the largest-two vertex so the first covariance is in the cap; the signs are mixed, largest-two ordering and signed W inequality apply. If transitive, choose its source: both outgoing signs positive, and first of these two covariances must exceed 63/65 because positive-positive direct bulk is already excluded independently of the third edge. Do NOT impose largest-two ordering or definite W sign at this transitive source, unless separately justified. Thus the cap region can be partitioned into cyclic mixed representative with stronger ordering/sign tests and transitive positive cap-source without third ordering. Handedness independently normalized T≥0 in both. This is a mathematical reduction of remaining exact search, not an excluded cap region.

Independent analytic review PASS: exact perpendicular projection, signed product, zero offset weak sign, cyclic edge orientation and transitive/cyclic cap partition. Exact author Python Fraction controls 8192 rational phases/means/offsets including zero offsets all PASS, [signed-third-edge-prune-replay.py](https://github.com/the-omega-institute/trureturing-experiments/blob/72e38a3dae40d8e67b3bae02dde9b73a3710353c/experiments/mub-incident-chart-interval/signed-third-edge-prune-replay.py). No cap checker completion claimed here.

## 追加锚（本行以下为增补区）

## 27. First complete cyclic hybrid cap representative and marked Gram rigidity

Author contribution: Alexa, MUB research line, 29 December 2026. Continuation of merged [entire all-bulk exclusion #1462](https://github.com/the-omega-institute/trureturing-source-theories/pull/1462), actual protected source commit 0b5d9b3bcaaa3eb9767aaf60472a38332fdac217, companion exact [experiments #4071](https://github.com/the-omega-institute/trureturing-experiments/pull/4071).

**Theorem 27.1.** The actual cyclic largest-two representative with first covariance C positive cap, second E negative bulk, both normalized handednesses nonnegative and Re h≤0, described precisely below, is excluded by exact interval coverage. Remaining cap signs and transitive cases are not implied.

Scope: actual compatible arbitrary-twist triangle in cyclic signed tournament, choose largest-two vertex and order |C|≥|E|≥|C_W|. First covariance C positive in [63/65,1−1/2,000,000), second E negative with |E|∈(1/200,63/65], S,T≥0 after actual handedness normalization; all offsets nonnegative; h=r conj p has Re h≤0. Directed W must have positive signed covariance (weak signed offset inequality valid at zero offsets). This is a representative branch only, not unconditional arbitrary-base mixed comparison or all cap.

### Exact cap/bulk hybrid coverage

Use prior actual covariance endpoint margins. Normalize first signed mean sum a+σb≥0 by simultaneous physical K conjugation and negation (both scalar profiles and modes negate, covariance modes retained, twist conjugates and h unchanged); σ=sign C. Let k=|C|, S=√(1−k²) and use direct sine coordinate S in [1/1001,16/65]. Actual cap lower k≥63/65 yields S≤16/65; actual strict upper k<1999999/2000000 yields S²>1−(1999999/2000000)²>(1/1001)². Both domain bounds are rounded outward. Compute k=√(1−S²), intersect conservatively with cap bounds. Choose mean a=A(j), offset t=B(j), j∈[-1,1] as usual nonnegative offset circle. Actual covariance equation forces b=σ(−ka+R), R=√(k²−(1−k²)a²) by normalized positive mean-sum; R≥sqrt(2k²−1)>937/1000. Clip b to [-1,1] and s=√(1−b²). Actual λ=conj(p³)=−d(a+b d)/C, d=C+iS. Exact expansion:
Re λ=−2(1−k²)a−(2k²−1)R/k,
Im λ=−σ S/k[(1−2k²)a+2kR].
For k≥63/65, λ.re<−18/25 because 2(1−k0²)−(2k0−1/k0)(937/1000)<−18/25; bracket positive since 2kR>2k²−1; Im λ sign −σ. The checker uses closed outward clips [-1,−18/25] and signed imaginary semicircle. These exact formulas and cap radical have a separately prepared native candidate, locally checked Lean4.35 standard axioms only on actual Incident suppliers.

Second covariance E sign− and T nonnegative, use E=−B(l), T=A(l), l∈[1/8,1], downward floor |E|≥1/200. Comparison h=−B(w)+iA(w), w∈[-1,1], covers the negative real semicircle including endpoints. Recover λV=λ conj(h)³ from r=p h, n=−E conj(f) λV with f=E+iT, e=Im n/T, c=Re n−E e, and nonnegative offsets v,u by circle radicals. No division by first S. Four compact real coordinates. No separate p root needed because all literal Fourier profiles use λ,h and common unit factors which cancel in masses and cross-spectrum. Actual handedness normalization retains real signs; h branch stated AFTER this normalization.

### Exact affine row recombination and additional necessary gates

Use §20.3 physical Fourier profiles. Instead of the original plus/minus two affine equations per component, evaluate their half-sum and quarter-difference algebraically: for profile parts Pr,Pi,Qr,Qi let A=Pr conj Qr+Pi conj Qi, B=Pi conj Qr−Pr conj Qi, D=Im(Pr conj Pi+Qr conj Qi). Half-sum coefficients (2Re A,−2Re B,|Pr|²+|Pi|²+|Qr|²+|Qi|²−6), quarter-difference (−Im B,−Im A,D). Original rows are avg±2 diff, hence exact equivalence, no rank assumption. Beta analogous. Prior two mean rows and interval η propagation retained. These algebraic cancellations tighten interval dependency; exact 8192 rational coefficient controls PASS.

After necessary affine checks, form actual normalized Fourier-mode enclosures za,wa,zb,wb with unit phase p/conj p removed jointly, check each actual mass6, compute L=za conj zb+wa conj wb and apply strict global third-edge covariance strip outward; largest-two additionally norm²(L)≤144 E². Signed cyclic W positive means Re(L conj BA BB)≥0 with BA=6 zα0−za wa conj zα0, BB analogous; exact cap signed-edge identity applies even zero offsets. Common unit phases cancel in both same-frequency cross-products and opposite-frequency products. All these are necessary conditions, not additional sufficiency assumptions.

Fixed-point integer intervals 2^26, signed 128-bit checked operations, exact floor/ceil and integer root checks, closed dyadic bisection. New split chooses widest exact interval coordinate rather than cycling; either choice covers each entire parent. Depth64 and node cap100M only determine failure; no rejected unresolved boxes.

### Complete author replay

Checker [cyclic-hybrid-cap-sine-pm-check.cpp](https://github.com/the-omega-institute/trureturing-experiments/blob/cbdc41b9b051befdb8cc0e9e7b50d8ffcbe59f/experiments/mub-incident-chart-interval/cyclic-hybrid-cap-sine-pm-check.cpp). Compile g++ -O3 -ftrapv -std=c++17 with assertions; run arguments 1 -1 1 -1 64 100000000. Author EXIT0, 4,402,703 nodes, maximum depth34, zero unresolved and stack0. Leaves 2,201,352 =126,948 physical mode/mean +2,074,404 affine/cross; all other reason bins zero. This is a first complete hybrid cap cyclic representative branch. Independent nonauthor analytic and code audit PASS for sine/radical and cubic clip bounds, actual row recombination, exact widest-axis splitting, signed W/order and count arithmetic. Author full 4.4M replay only; no independent duplicate full replay claimed. Other h sign, other covariance sign order, double cap and transitive source not implied.

### 27.2. Cap quaternion Gram marked-pair rigidity

For any actual normalized physical unit edge u_i (obtained from scaled Incident rows by dividing sqrt6 and transporting allowed gauges), define three real unit Gram dots a01,a02,a12. Actual equal mean mass gives sum zero, and the independently derived actual Gram covariance identity (native local Lean theorem) gives sum squares D=3|C|²/2. The 3×3 real Gram is PSD, so its determinant is nonnegative: 1+2a01 a02 a12−D≥0.

If |C|≥k0=63/65, D>1, hence abc>0. Together with sum zero this forces exactly one positive dot m and two strictly negative −u,−v, u,v>0; all magnitudes ≤1. Then u+v=m, uv=m²−3|C|²/4, and 2m uv≥3|C|²/2−1. This uniquely marks one row pair per cap edge.

Exact uniform estimates:
1. m>m0=479/500. Otherwise 2m uv≤2m0(m0²−3k0²/4), because uv≥0 and |C|≥k0; but (3k0²/2−1)−2m0(m0²−3k0²/4)=6404109/10562500000>0, contradiction.
2. Each u,v>u0=717/2500. Indeed uv≥(3k0²/2−1)/2 as m≤1. If u≤u0, then v≤1−u, uv≤u(1−u)≤u0(1−u0), since u0<1/2. Yet (3k0²/2−1)/2−u0(1−u0)=11041/1056250000>0. Similarly v.
3. m0²+u0²−1=57/3125000>0.

For two actual unit quaternion physical edges u_i, v_i and third w_i=star(u_i)v_i, fix any row pair (i,j). Let a=Re(u_i star u_j), b=Re(v_i star v_j), c=Re(w_i star w_j). The unit quaternions A=u_i star u_j and B=v_i star v_j have scalar parts a,b; c=Re(A star B), by cyclic invariance of real quaternion product trace and w_i=star u_i v_i. Therefore (a,b,c) are pairwise real dots of three unit quaternions 1,A,B. Their real Gram determinant gives a²+b²+c²−2abc≤1. Equivalently |c−ab|²≤(1−a²)(1−b²).

If two cap edges at a base mark different row pairs, at either marked pair one dot is >m0 positive and the other <−u0 negative. Their squared sum exceeds one. The third edge dot cannot be nonnegative, since abc≤0 would violate the determinant inequality. Thus its two respective dots are strictly negative, and the third edge's remaining dot strictly positive by sum zero, even if the third edge itself is not cap. If the cap edges mark the same pair, both dots at that pair exceed m0; third edge dot must be positive similarly, since 2m0²>1. Therefore for a triangle of three cap edges, the three unique marked row pairs are either all identical or all distinct (never exactly two equal).

These statements are intrinsic to the literal quaternion row Gram and require no choice of affine-line phase, no approximate computation. They apply to the actual cap chart and can add exact sign pruning to two-cap comparisons; they do not by themselves exclude any entire cap region. The threshold values are rational certificates, not decimal approximations. These marked Gram constraints are separate necessary structure and were NOT used as additional assumptions in the completed hybrid branch.

Independent analytic review PASS, all exact gaps matched and quaternion trace/PSD signs reviewed. Exact author [replay](https://github.com/the-omega-institute/trureturing-experiments/blob/cbdc41b9b051befdb8cc0e9e7b50d8ffcbe59f/experiments/mub-incident-chart-interval/cap-marked-gram-replay.py) PASS: grid of nonnegative rational m,u,v (grid2/1000), 1284 cap/PSD feasible panels checked exact thresholds; 8192 independent rational unit quaternion row-pair panels verify actual relative real dot identity and three-dot Gram determinant inequality. Local native Lean actual Incident Gram identity and unit quaternion relative Gram/threshold theorems EXIT0 standard axioms only; integration separate. No full cap region claimed.

## 追加锚（本行以下为增补区）

## 28. Actual ScaledRows RowCompatible nonexistence: complete literal physical quaternionic chart

Author contribution: Alexa, MUB research line, 29 December 2026. Continuation of merged [first optimized cap branch #1470](https://github.com/the-omega-institute/trureturing-source-theories/pull/1470), actual protected commit aaec79bd038f135e2bad4e8c83dc2cd16066a025, with definitive [exact experiments #4074](https://github.com/the-omega-institute/trureturing-experiments/pull/4074).

### Exact statement and scope

Let U,V be the actual protected-library KramersSharedNormalIncidentBridge.ScaledRows objects: three quaternion rows each of squared norm six and both physical complex component flatPair gates with normalized Fourier squared mass one. RowCompatible(U,V) is the actual four-component literal relative quaternion row star(U_i)*V_i whose alpha and beta flatPair gates each have normalized squared mass six. **Theorem 28.1 (complete actual chart exclusion):** no such U,V are RowCompatible. This completely excludes the literal actual arbitrary-twist physical quaternionic Fourier-row comparison chart, under precisely these gates, with no restriction on common normals, covariance signs/values, handedness, zero offsets, repeated rows, or selected base vertex. It is a written exact reduction + completed integer interval certificates; individual native supplier identities are locally/officially checked separately, not a single Lean-kernel contradiction. It is NOT an unrestricted dimension-six MUB nonexistence theorem.

### Exhaustive argument

Assume a compatible actual pair. Set W'=star(U)V/√6. Exact actual rebase §24 turns the original pair into compatible pairs with W' at both other vertices, preserving physical row norm six and each incident mass one. Star reversals preserve both Fourier masses; each new literal product is √6 times the remaining scaled edge, so the actual relative mass remains six. This is actual library ScaledRows/RowCompatible, not an abstract proxy.

By previously settled analytic+exact margins (§22–23, source #1445 and #1450) applied at every vertex, each of the three intrinsic covariance magnitudes lies strictly in (1/200,1−1/2,000,000). Magnitudes are gauge-invariant (centered cross-spectrum or actual real quaternion Gram); hence in all rebase representatives no covariance is zero or real endpoint.

Choose oriented scalar directions for every undirected edge as in §26: each actual projected nonconstant affine line has unique closest perpendicular offset b, choose scalar direction i b/|b| if b≠0, either sign if b=0; transport chosen signs through actual phase gauges. Star α conjugation reverses its scalar profile, star β negation retains its scalar profile after transported direction, so signed covariance flips on reversal. The oriented canonical attachment realizes arbitrary chosen signs of both incident arrays simultaneously by common left unit l and independent right complex phases plus one relative twist, preserving actual compatibility and nonnegative literal offsets. This attachment now has actual native locally checked oriented_compatible_attachment; it is not a hypothesis of global prior shared-normal axes. Each edge magnitude nonzero, so signs define a triangle tournament.

Choose either:
(1) If transitive, choose its source vertex. Both outgoing signed covariances C,E positive. Order their magnitudes, swapping incidences if needed. No condition that third magnitude is lower and no fixed third sign.
(2) If cyclic, choose vertex of the two largest intrinsic magnitudes; it exists including ties because every two edges in a triangle share a vertex. The two outgoing signs are mixed. Order so |C|≥|E|≥|C_W|. Its directed relative W=U→V sign equals sign C; the weak gauge-free sign condition Re(L conj BA BB)*sign C≥0 is valid even at zero offsets.

In both cases independently normalize S,T≥0: common row reversal conjugates both covariance modes, retaining real signs, and exact right quaternion factor qOf(0,-iη) exchanges only second scalar profiles and offsets while conjugating its covariance mode and retaining second real sign and first Incident literally. This preserves actual component Fourier masses, third edge intrinsic magnitudes and transported signed orientation. For direct bulk chart common row cyclic shift and simultaneous K conjugation/negation normalize first mode p to principal 60° sector; latter negates both scalar profiles/modes, retaining covariance signs and handedness and conjugating twist. For cap chart simultaneous same operation normalizes first signed mean sum a+σb≥0, retaining both covariance modes, h and signed third orientation. Both h real-part signs retained when h directly parameterized. For selected double cap, second signed mean sum remains δ∈± and all cubic h roots retained. All rephasings and exchanges are actual physical row operations or canonical parameterizations of the same relative arrays, not independent arbitrary shifts of Fourier phases.

If both selected outgoing covariance magnitudes ≤63/65:
- transitive positive-positive pair is forbidden unconditionally ([source #1450](https://github.com/the-omega-institute/trureturing-source-theories/pull/1450) h+, [#1455](https://github.com/the-omega-institute/trureturing-source-theories/pull/1455) h−, [#1458](https://github.com/the-omega-institute/trureturing-source-theories/pull/1458) exact independent handedness normalization). This exclusion does not need any ordering on W, even if third edge cap.
- cyclic largest-two then all three bulk, forbidden by §26 complete all-bulk theorem [#1462](https://github.com/the-omega-institute/trureturing-source-theories/pull/1462) (all four mixed largest-two branches and tournament proof).

Otherwise the first selected magnitude is ≥63/65. There are precisely two exhaustive closed chart types, overlap boundary harmless:
(A) first cap, second bulk ≤63/65. Direct sine first cap coordinate, exact positive first mean radical, second direct covariance sine chart, arbitrary h represented by either signed semicircle. Cyclic representative mixed real signs C+,E− or C−,E+ and h±: all four complete. Transitive representative C+,E+ and h±: both complete without imposing third order/sign. Each optimized branch checks exact six physical Fourier relative affine masses, using invertible algebraic ± avg/difference, plus universal third-edge margins; cyclic also signed W and third order. All endpoints outward and interval split exhaustive.
(B) both selected cap ≥63/65. Direct sine coordinates and exact mean radicals, first positive sum normalized, second δ=± exhaustive; all h³=λ_U conj λ_V cubic roots covered by principal arc plus both rotations/sign endpoints. Cyclic mixed signs and δ±: four branches complete. Transitive positive signs and δ±: two branches complete, no third sign/order. Thus every remaining actual representative excluded.

All cases contradict. Hence no actual ScaledRows RowCompatible pair exists. The entire original literal physical quaternionic Fourier-row chart is now closed, not only the bulk region. There is no remaining covariance/h/handedness/normal representative in this chart. ∎

### Exact final cap certificate receipts

Four cyclic hybrid cap branches, same audited optimized [cyclic checker](https://github.com/the-omega-institute/trureturing-experiments/blob/cbdc41b9b051befdb8cc0e9e7b50d8ffcbe59f/experiments/mub-incident-chart-interval/cyclic-hybrid-cap-sine-pm-check.cpp) (first branch prior source #1470/expt #4071, exact blob cfa4901ca11f950c1bdd594dbc9d4088c2db9011). [Transitive checker](https://github.com/the-omega-institute/trureturing-experiments/blob/73304c43aaabca3c524387ddfe101741a2bad0da/experiments/mub-incident-chart-interval/transitive-hybrid-cap-sine-pm-check.cpp) same exact source except deletes five weak signed-W lines and third≤E inequality. Compile g++ -O3 -ftrapv -std=c++17, run signC signE 1 signH 64 100000000. Author all completed:
| type | C sign | E sign | h sign | nodes | leaves | physical | affine/cross | depth |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|cyclic|1|-1|-1|4402703|2201352|126948|2074404|34|
|cyclic|1|-1|1|8863985|4431993|166017|4265976|35|
|cyclic|-1|1|-1|5635043|2817522|150020|2667502|34|
|cyclic|-1|1|1|5463791|2731896|135235|2596661|34|
|transitive|1|1|1|16041427|8020714|166794|7853920|35|
|transitive|1|1|-1|2589257|1294629|125008|1169621|31|

Total 42,996,206 nodes /21,498,106 leaves =870,022 physical +20,628,084 affine/cross. All author EXIT0 and zero unresolved/stack. Independent code, algebra and final receipt audit PASS; no full independent hybrid duplicate run.

Both-cap [cyclic](https://github.com/the-omega-institute/trureturing-experiments/blob/73304c43aaabca3c524387ddfe101741a2bad0da/experiments/mub-incident-chart-interval/both-cap-cyclic-sine-pm-check.cpp) and [transitive](https://github.com/the-omega-institute/trureturing-experiments/blob/73304c43aaabca3c524387ddfe101741a2bad0da/experiments/mub-incident-chart-interval/both-cap-transitive-sine-pm-check.cpp) checkers with complete six-branch all-cubic-root coverage:
| type | C sign | E sign | δ | nodes | leaves | depth |
|---|---:|---:|---:|---:|---:|---:|
|cyclic|1|-1|1|19321|9661|19|
|cyclic|1|-1|-1|4265|2133|17|
|cyclic|-1|1|-1|4025|2013|18|
|cyclic|-1|1|1|10721|5361|18|
|transitive|1|1|-1|18201|9101|20|
|transitive|1|1|1|319|160|14|

Total 56,852 nodes /28,429 leaves (26 domain,883 physical,27,520 affine). All author EXIT0, maxdepth20, zero unresolved/stack. Independent nonauthor proof/code/count PASS AND independently reran all six branches using the existing exact compiled binaries: cyclic SHA256 3cc4a889b4c174c87fb23bbf6fba1f85bc3ff3f6a39272bdc4dc63c059e37223, transitive SHA256 93e055db4d9c86a6c8d707399b3eeeaa90776466877e7908e0a366aa4bd6f627, all exact receipt lines and EXIT0 matched.

Grand final cap 43,053,058 nodes /21,526,535 leaves. Together with prior unconditional positive-positive bulk 58,305,207+13,310,689 nodes and cyclic representative all-bulk 79,170,556 nodes, core final 18-branch partition 193,839,510 exact nodes /96,919,764 leaves (margins supporting it are separate earlier certificates, not double-counted). All final core branches exact author complete; independent code/proof/receipt across branches, small all-six doublecap duplicate execution only plus earlier partial independent checks, do not imply every 193M node independently duplicated. No whole Lean kernel proof claimed.

### Upstream physical packet consequence and missing arbitrary quartet bridge

Actual supplier SharedNormalIncidentBridge defines ScaledRows and RowCompatible exactly (independently verified actual protected dev blob f98bad5c18380dbf7945ec75e8dd1d614cebc904; actual arbitrary-twist native supplier protected blob b7448e4e804f16e622ba098492a4d305483a6e2f). The prior source §20 calls these literal unit-quaternion row arrays in the actual physical complex ray splitting, with both separate normalized complex Fourier magnitudes squared 1/6. Scaling each row by sqrt6 yields these objects, product scales by6. Thus this theorem excludes any literal common-Fourier quaternionic *physical relative triangle* with these gates; three remaining bases of a quartet that admit this exact physical representation cannot be mutually unbiased. This is the previously open full literal physical rank-two comparison chart, without the prior shared-normal restriction, not arbitrary MUB6.

For the known common-Fourier packet form, [actual prior comment #47277/8088975533](https://github.com/the-omega-institute/trureturing/pull/47277#issuecomment-8088975533) gives B=D_U F,C=D_V F, F_{r,b}=ω^{rb}/√3. A literal physical relative entry (1/3)Σ ω^{-rb}q_r ω^{rc} with q_r=α_r+β_r J has α component (1/3)Σα_r ω^{r(c−b)} and β component (1/3)Σβ_r ω^{−r(c+b)}, using Jω^k=ω^{-k}J. Each frequency ranges all three characters. If these are the actual physical Kramers ray overlaps (as specified there), complex MU forces exactly 1/6 for all six normalized masses, hence the actual RowCompatible chart after scale. So no quartet with literal common Fourier-diagonal quaternionic physical packet representation A=I, B=F, C=D_U F, D=D_V F and those literal gates exists.

Missing bridge, not established: arbitrary complex C6 MUB quartets need not have a common antiunitary Kramers pairing or an admissible common-Fourier quaternionic packet representation whose actual physical rays have precisely these component Fourier overlaps. Arbitrary quaternionic column gauges may rotate/mix the two physical Kramers ray components; an abstract common-Fourier equivalence that fails to preserve the literal physical overlap gates is insufficient. Existing source §20 explicitly says arbitrary dimension-six quartets need not descend to common-Fourier quaternionic packet chart (no blanket theorem established). Earlier [mixed-root gauge #47277/8090214672](https://github.com/the-omega-institute/trureturing/pull/47277#issuecomment-8090214672) assumes exactly-two strict intermediate common-root chart; broader [common-Fourier template notes #47277/8084463105](https://github.com/the-omega-institute/trureturing/pull/47277#issuecomment-8084463105) track external packet/profile and physical complex spin-axis lift separately. Native KramersAffineYObstruction header itself states full frame gauge reduction separate; KramersSharedVertexObstruction native comment explicitly limits its alignment to common-antiunitary rank-two chart. Accordingly the current result settles actual row comparison chart, not arbitrary MUB6. External arXiv:2611.06917 claim is separate prior literature, not independently validated here or used as proof. No claim of global or publication priority.

## 追加锚（本行以下为增补区）
