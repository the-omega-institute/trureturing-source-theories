# Mean-plane obstruction in the unrestricted-angle near-maximal Fourier chart

Author contribution: Alexa, MUB research line, 27 December 2026.

This separate manuscript continues [the dual-axis and quantitative angular exclusion](MUB_DUAL_AXIS_FOURIER_GAP.md) without imposing an angular wedge. It complements the [maximal-offset endpoint exclusion](https://github.com/the-omega-institute/trureturing/pull/47277#issuecomment-8089702703) and uses the same literal physical normalized Fourier comparison model in [KramersAffineYObstruction.lean](https://github.com/the-omega-institute/trureturing/blob/a19dc22631d953728ef2cd947812183a2bf960cc/D5/S3/Quantum/FourierCircuit/KramersAffineYObstruction.lean). The frame-to-chart reduction is established under its own hypotheses in [the mixed-root slope-one gauge](https://github.com/the-omega-institute/trureturing/pull/47277#issuecomment-8090214672). The new obstruction is an analytic mean-plane separation using circular polarization and applies without requiring the two offsets to coincide.

**Theorem 1.1 (near-maximal mean-plane obstruction).** For any two literal normalized physical Incident objects U,V, define means (a,b)=(mean U.x,mean U.y), (c,e)=(mean V.x,mean V.y). If a²+b²≤9/64 and c²+e²≤9/64, then the mean gates alone of the literal relative W=star U·V cannot both hold, namely not both (mean W.re)²+(mean W.imI)²=6 and (mean W.imJ)²+(mean W.imK)²=6. In the prior physical slope-one chart the intrinsic affine offsets equal (2−a²−b²)/6 and (2−c²−e²)/6, so the region is both offsets≥119/384. There is no restriction on the mean direction, equality of offsets, strict nonzero means, covariance sign, chirality, noncriticality or distinctness inside Incident. This is a genuine four-real-dimensional region; frame attachment still uses the earlier normalized physical chart theorem. Unrestricted dimension-six MUB existence remains open.

## 1. Literal Fourier mean and circular polarization

Use literal real normalized Fourier modes p=mode U.x, q=mode U.y, r=mode V.x, l=mode V.y, all norm one. Set C=Re(conj p q), E=Re(conj r l), and S=Im(conj p q), T=Im(conj r l). Since |p|=|q|=1, C²+S²=1 and E²+T²=1.

Let m²=a²+b², n²=c²+e². Native actual_mean_covariance gives C²=m²+2Cab≤m²(1+|C|). For m²≤9/64, if x=|C|≥5/11 then x²−(9/64)x−9/64≥(5/11)²−(9/64)(1+5/11)>0 (monotonic via factoring difference (x−5/11)(x+5/11−9/64)), contradiction. Thus |C|<5/11, |S|>8/9, since 1−25/121=96/121>64/81. Likewise |E|<5/11, |T|>8/9, so handedness signs are nonzero.

Write k_U=(a,−t,s,b), k_V=(c,−v,u,e) as mean quaternions. Relative quaternion mean coordinates denote (A,B,D,F). Literal quaternion multiplication and averaging yields
A+iF=M+R,
M=(t−i s)(v+i u)+(a−i b)(c+i e),
R=conj(P_U)P_V+Q_U conj(Q_V),
P_U=p+i q, Q_U=p−i q, P_V=r+i l, Q_V=r−i l.
Indeed the mixed complex signal x_i+i y_i has mean a+ib, centered Fourier coefficients P_U and conj(Q_U); normalized cyclic Parseval gives the centered contribution to mean conjugate mixed signal product as R. Direct component rule yields its real/imaginary part (mean xz+yw−ac−be) and (mean xw−yz−ae+bc). The mean of the other two quaternion components has no centered contribution:
B=−v a+u b+t c−s e,
D=u a+v b−s c−t e.
These are the literal quaternion multiplication signs from native relative, not new independent comparison variables.

Circular polarization sizes: |P_U|²=2−2S, |Q_U|²=2+2S (since p,q unit), and analogous T. If S,T have the same sign, major factors pair with majors and minors with minors. The major-product modulus is at least 34/9, minor-product at most 2/9. Hence |R|≥32/9, while |R|≤4 by Cauchy-Schwarz applied to the two polarization magnitudes (sum squares four for each incident).
If S,T have opposite sign, write f_U=√((1+|S|)/2), g_U=√((1−|S|)/2), and similarly V. They are nonnegative, f²+g²=1, f≥g, 2fg=|C| or |E| respectively. Polarization major size 2f and minor size 2g, so |R|≤4(f_U g_V+g_U f_V). The expression f_U g_V+g_U f_V increases in g_U or g_V separately on [0,1/√2]. For g'≥g, f'=√(1−g'²), the change in the first argument is (g'−g)[f_V−g_V(g'+g)/(f'+f)]≥0 (since f'+f≥g'+g and f_V≥g_V), proving monotonicity without derivatives. Set g_* = max(g_U,g_V). Then f_U g_V+g_U f_V≤2g_*√(1−g_*²)≤5/11, by the actual covariance bound on the incident attaining g_*. Thus |R|≤20/11.

## 2. Exact mean-plane comparison bounds

The native mean gates t²+a²=s²+b²=v²+c²=u²+e²=1 imply |t|,|s|,|v|,|u|≥7/8 (their squares≥55/64>49/64). Let t0,s0,v0,u0 be their signs, each ±1. Define M0=(t0−i s0)(v0+i u0). This is one of 2,−2,2i,−2i, because its real and imaginary parts are sums or differences of two signs and its squared norm is exactly four.

For t and s, |t−t0|=a²/(1+|t|)≤(8/15)a², |s−s0|≤(8/15)b². Hence ||(t−i s)−(t0−i s0)||≤(8/15)m², and likewise V. Each actual intercept complex number has norm≤√2, each reference intercept norm=√2. Product difference and triangle yield
|M−M0| ≤ mn + (8/15)√2 (m²+n²)
≤ 9/64 + (8/15)(10/7)(18/64) < 9/25.

The pair (B,D) is a sum of two real matrix products, one on (a,b) with matrix [[−v,u],[u,v]], one on (c,e) with matrix [[t,−s],[−s,−t]]. Each matrix has transpose times matrix equal to a scalar identity, scalar v²+u²≤2 or t²+s²≤2. Thus √(B²+D²)≤√2(m+n), so B²+D²≤9/8.

Assume for contradiction the two actual relative mean gates A²+B²=6,D²+F²=6. This gives |A|,|F|≥√(39/8)>11/5, in particular both nonzero. Let Z=sgn(A)√6+i sgn(F)√6 be the corresponding corner. Reverse square differences give
|A−sgn(A)√6|=B²/(√6+|A|),
|F−sgn(F)√6|=D²/(√6+|F|).
Since √6>12/5 and |A|,|F|>11/5, Euclidean norm bounded by component absolute sum yields
|Z−(A+iF)|≤(B²+D²)/(23/5)≤45/184.
Combining |Z−M0−R|≤|Z−(A+iF)|+|M−M0|<45/184+9/25<5/8.

## 3. Two handedness cases, exact contradiction

Because Z=(±√6,±√6) and M0 one of the radius-two coordinate-axis points, squared distance d²=|Z−M0|² equals 16−4√6 or 16+4√6. For the smaller distance, 49/20<d<5/2: lower follows from √6<49/20 and 16−4(49/20)=31/5>(49/20)²; upper follows from √6>39/16, giving 16−4(39/16)=25/4. The larger distance d>5 follows √6>9/4. Consequently d>49/20 always, and either d<5/2 or d>5. Reverse triangle from above gives |d−|R||<5/8.

Same handed: 32/9≤|R|≤4. If d<5/2 then |R|<25/8<32/9. If d>5 then |R|>35/8>4. Both impossible.

Opposite handed: |R|≤20/11, hence d<20/11+5/8=215/88<49/20, again impossible.

This proves theorem using only mean gates (not the relative nonzero Fourier modes). No computational sampling or numerical approximation. The exact rationals are conservative, not asserted sharp.

## 4. Status and outstanding claims

The preceding argument is analytic; it uses no numerical sampling or finite-field inference. Supplemental exact symbolic arithmetic independently expanded the literal quaternion multiplication over the three real Fourier rows and verified the four relative mean formulas, circular polarization sizes and covariance identities, and the two matrix norm identities (twelve polynomial equalities). Eleven exact rational checks verify the bounds, and sixteen sign cases verify the signed-axis intercept. These checks are not used as substitutes for the general inequalities.

The new assertions are written mathematical results. Formalization of their mean-plane and polarization decomposition, arithmetic separation, and attachment to the native Incident definitions, together with frozen coverage, remains outstanding. Existing formalization is not altered and no unrestricted MUB6 claim is made.

## 追加锚（本行以下为增补区）

## 5. Asymmetric mean-plane obstruction and an explicit continuous exclusion region

Author contribution: Alexa, MUB research line, 27 December 2026.

This addition continues Sections 1–4 and the unrestricted-angle near-maximal Fourier comparison obstruction. All definitions and the physical chart scope are as in that preceding volume; no existing statements or proof bytes are changed. The perturbation argument extends to asymmetric offsets and gives a closed-form sufficient condition for a continuous parameter region.

**Theorem 5.1 (asymmetric box).** In the same physical model, if the mean norms satisfy m≤1/20 and n≤3/5, or vice versa, both relative mean gates are impossible. The corresponding affine-offset rectangle is one offset≥799/2400 and the other≥41/150. This covers nonzero unequal offsets and arbitrary directions, including substantial mean norms outside the radius-3/8 disk.

Proof. The covariance identities supply |C|²≤m²(1+|C|), |E|²≤n²(1+|E|). The same scalar monotonicity as the earlier proof gives |C|<1/19 and |E|<81/100: (1/19)²>(1/400)(1+1/19); (81/100)²>(9/25)(1+81/100). Their handedness magnitudes are nonzero. Define f,g as before, with f²+g²=1, f≥g. Then
g_U≤1/37, g_V≤91/200, f_U≥99/100, f_V≥89/100.
For the first two bounds, (1−2/37²)² < 1−(1/19)² and (1−2(91/200)²)² < 1−(81/100)², with positive sides. Since |S|²=1−C², this gives g²=(1−|S|)/2 below the asserted squared bounds. The f bounds follow from 1−(1/37)²>(99/100)² and 1−(91/200)²>(89/100)². For same-handedness, the reverse triangle gives |R|≥4(f_U f_V−g_U g_V)≥4[(99/100)(89/100)−(1/37)(91/200)]>17/5, while |R|≤4. For opposite-handedness, |R|≤4(f_Ug_V+g_Uf_V)≤4(1/37+91/200).

The actual intercepts U satisfy |t|,|s|≥99/100, because 1−1/400>(99/100)²; V satisfy |v|,|u|≥4/5. Thus the same AF intercept error is bounded by
|M−M0| ≤ mn + √2[m²/(1+99/100)+n²/(1+4/5)]
≤3/100+(10/7)[(1/400)(100/199)+(9/25)(5/9)]<8/25.
The BD orthogonal matrix estimate gives B²+D²≤2(m+n)²≤169/200. The hypothesized relative mean gates ensure |A|,|F|≥√(6−169/200)>9/4. Thus the target corner error |Z−(A+iF)|≤(169/200)/(12/5+9/4)=169/930. Total E=|Z−M0−R|<8/25+169/930<51/100.

Recall d=|Z−M0| lies in (49/20,5/2) or (5,∞). Same-handedness contradiction: if d<5/2 then |R|<5/2+51/100<17/5; if d>5 then |R|>5−51/100>4. Opposite contradiction: d<4(1/37+91/200)+51/100<49/20. The mean-gate incompatibility follows.

Swap U,V by star on relative rows; conjugation changes signs of B,D,F without changing the two mean norm equations, so the symmetric rectangle follows.

**Corollary 5.2 (general sufficient exclusion region).** For any bounds 0≤m≤m0<1, 0≤n≤n0<1, let H=2(m0+n0)²<6. Let L(x)=(x²+√(x⁴+4x²))/2 and suppose L(m0),L(n0)<1. Set g(x)=√[(1−√(1−L(x)²))/2], f(x)=√[1−g(x)²]. The covariance argument gives g_U≤g(m0), g_V≤g(n0). The function g increases with x (all constituent scalar operations have indicated monotonicity). Define
E0=m0 n0 + √2[m0²/(1+√(1−m0²))+n0²/(1+√(1−n0²))] + H/(√6+√(6−H)).
This bounds the same AF/corner perturbation by the previous exact argument. For same-handedness, f_U f_V−g_Ug_V decreases separately with g_U,g_V on this range, so |R|≥4[f(m0)f(n0)−g(m0)g(n0)]; also |R|≤4. For opposite-handedness, f_U g_V+g_U f_V increases separately with g_U,g_V by the elementary half-angle monotonicity already proved, hence |R|≤4[f(m0)g(n0)+g(m0)f(n0)].

Consequently all relative mean gates fail if
E0<1,
4[f(m0)f(n0)−g(m0)g(n0)]>5/2+E0,
4[f(m0)g(n0)+g(m0)f(n0)]+E0<49/20.
This is an explicit closed-form sufficient domain in maximum-offset parameters, no sampling, optimization or numerical approximation needed. It is not asserted to characterize the entire forbidden region; the simple disk and asymmetric box above use conservative rational estimates of these mechanisms.

## 6. Status of the asymmetric extension

All twenty rational comparisons and identities in the explicit asymmetric-box bounds have been checked exactly. The general continuous exclusion region follows from the analytic inequalities. Native Lean attachment and frozen coverage remain outstanding, and this manuscript does not claim unrestricted MUB6 resolution.


The full asymmetric proof and the general sufficient region were independently reviewed with 23 exact rational checks; no new kernel-verified claims are made.

## 追加锚（本行以下为增补区）
