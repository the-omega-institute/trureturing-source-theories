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
