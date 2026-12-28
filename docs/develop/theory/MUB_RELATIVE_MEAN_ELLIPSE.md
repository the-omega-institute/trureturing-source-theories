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
