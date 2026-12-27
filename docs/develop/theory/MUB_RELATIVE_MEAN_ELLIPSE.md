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
