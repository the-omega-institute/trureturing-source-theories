# Conditional logarithmic stability and finite Gaussian probes for Calderón cap controls

This continuation supplies a matching upper bound for the physical cap-control lower bounds in [the frozen preceding volume, §§21–22](https://github.com/the-omega-institute/trureturing-source-theories/blob/e313dc09898a130aa37d3db74f011945fbdade93/docs/develop/theory/CALDERON_DISJOINT_BOUNDARY_ZERO_FREQUENCY.md). The initial result fixes dimension three, first frequency $\lambda_0=1$, and measurement frequency $\mu=0$. It concerns the linearized recovery of a real boundary control. The Gaussian upper bound uses predetermined real unit-norm product probes and attains the exponent of the existing adaptive lower bound. Section 9 extends the result to each fixed admissible dimension and nonzero first frequency; its terminal independent approval and Pro dependency qualifications are recorded separately in §10.

The source repository is `the-omega-institute/trureturing-source-theories`; the preceding revision is `e313dc09898a130aa37d3db74f011945fbdade93`, path `docs/develop/theory/CALDERON_DISJOINT_BOUNDARY_ZERO_FREQUENCY.md`. Its saved bytes have SHA256 `755b0019a5ae049ab1798ff9c3e04c56a7dccf2aff525a6f4d0183f0d093c4b4`. References such as (21.9) and Theorem 22.6 refer to that revision, not a moving branch. This is a separate volume because the predecessor already has 4,883 lines. The [delivery manifest](../calderon-cap-logarithmic-stability-20261204/manifest.json) records exact inputs, intended destinations, and staging status; the [reproducibility archive](../calderon-cap-logarithmic-stability-20261204/reproducibility.zip) preserves their bytes.

This is mathematical prose, without new Lean declarations or kernel verification. It is staged for later canonical delivery; ingestion and publication have not been performed. After delivery, amendments belong after the final append anchor, preserving existing text. The intended atomizer is `generic-v1`. The review history and its unresolved acceptance limitations are stated in §10; the proofs below include the explicit continuation repair rather than treating an audit as a substitute for proof.

## 1. The physical experiment and its source

Daudé, Kamran and Nicoleau, *On the hidden mechanism behind non-uniqueness for the anisotropic Calderón problem with data on disjoint sets*, [arXiv:1701.09056v2](https://arxiv.org/pdf/1701.09056v2), equations (1.4)–(1.5), define the directed scalar outward **unit-normal derivative**, with Dirichlet trace supported in the input patch and zero elsewhere. Their §5, p. 22, Q5(1) asks about a single fixed nonresonant frequency on a smooth connected manifold with connected boundary and disjoint measured patches. It does not impose exact volume, a second frequency, or a prescribed collar. Its normalized conformal gauge has $c=1$ on both measured patches. The present quantitative cap theorem is derived here from the frozen Theory construction; it is not a theorem attributed to DKN and does not resolve unrestricted Q5(1).

Use $\Delta=\operatorname{div}\nabla$, the Euclidean ball $B=B_R^3$, and its physical surface measure $dS$ on $\Sigma=\partial B$. Fix

$$
\begin{gathered}
R=1/10,\qquad D=\{R\omega:\omega_3>3/4\},\qquad
N=\{R\omega:\omega_3<-3/4\},\\
K=\{R\omega:\omega_1\ge\sqrt3/2\},\qquad A=\Sigma\setminus K,\\
\lambda_0=1,\qquad \mu=0,\qquad r_{\rm phys}=4,\qquad \kappa=4.
\tag{1.1}
\end{gathered}
$$

These are exactly (21.1)–(21.3). In particular, $\lambda_1(B)=100\pi^2>1$, the linearized Dirichlet mass has a positive gap, and (21.2) expressly allows $\mu=0$ when $\lambda_0\ne0$. The zero frequency here is the **measurement** frequency; the first frequency is nonzero.

Let $z=E_4h$ solve $(-\Delta+4)z=0$ with boundary value $h$, and let $P_0(X,x)$ be the harmonic Poisson kernel relative to physical $dS$. Set

$$
K_z(x,y)=\int_B z(X)P_0(X,x)P_0(X,y)\,dX,\qquad
Th=4K_z|_{D\times N},\qquad Y=L^2(D\times N,dS_xdS_y).
\tag{1.2}
$$

The input-first kernel $K_z$ is symmetric. Equation (21.9) identifies $T=\mathcal A_0$ with the actual scalar derivative, and separately with the actual flux-density derivative, at zero patch scale. The multiplier is $+r_{\rm phys}(\lambda_0-\mu)=+4$. Scalar measurements are paired with fixed $dS$; flux measurements use the actual density. Those are separately specified experiments. At zero patch scale both measured traces equal one, so their derivatives here agree.

For clarity, the conformal metric is $g_w=w^4g$ in this dimension. Its volume is $\int_Bw^6dx$, its boundary density is $w^4dS$, and its unit normal is $w^{-2}\nu$. In general dimension, $g_w=w^{4/(n-2)}g$, $dV_{g_w}=w^{2n/(n-2)}dx$, $dS_{g_w}=w^{2(n-1)/(n-2)}dS$, and $\nu_{g_w}=w^{-2/(n-2)}\nu$. At a nonzero spectral parameter $\lambda$, the weak flux identity is

$$
\langle F_{g_w}(\lambda)f,\psi\rangle
=\int_B\bigl(\langle\nabla_{g_w}u,\nabla_{g_w}V\rangle_{g_w}
             -\lambda uV\bigr)dV_{g_w},\qquad V|_\Sigma=\psi.
\tag{1.3}
$$

The mass term is necessary. The bare-gradient weak display in the original v2 TeX cannot replace this identity at nonzero frequency. We retain the original unit-normal definition and the corrected massive Green identity (21.6).

Write $h(R\omega)=\sum_{l,j}h_{lj}Y_{lj}(\omega)$ using unit-sphere orthonormal harmonics. For each real $s>0$ the norm is precisely

$$
\|h\|_s^2=R^2\sum_{l,j}\left(1+\frac{l(l+1)}{R^2}\right)^s|h_{lj}|^2.
\tag{1.4}
$$

Thus $\|h\|_0=\|h\|_{L^2(\Sigma,dS)}$. The smooth truth class of radius $M$ is

$$
\mathcal H_s(M)=\left\{h\in C_c^\infty(K^\circ;\mathbb R):
          \int_\Sigma h\,dS=0,\quad\|h\|_s\le M\right\}.
\tag{1.5}
$$

The unknown is $h$, not its interior extension $z$. Neither an analytic boundary-control class nor a bandlimit is imposed.

Every such smooth direction has the actual exact-volume antecedent of Proposition 21.1 and Proposition 22.4. With the same bump $\chi_R(R\omega)=\beta(\omega_1-\sqrt3/2)$, where $\beta(t)=e^{-1/t}$ for $t>0$ and zero otherwise, solve

$$
\Delta w=w^5-w,\qquad w|_\Sigma=1+th+u\chi_R.
\tag{1.6}
$$

The zero-boundary linearization is $-\Delta+4$. Its radial torsion solution satisfies $\vartheta_4=-\partial_\nu T_4>0$ and
$\int_BE_4h=\vartheta_4\int_\Sigma h=0$. Consequently the derivatives of $\int_Bw^6dx$ in $t,u$ at zero are $0$ and $6\vartheta_4\int_\Sigma\chi_R>0$. The implicit function theorem gives $u(t)=O_h(t^2)$ and exact volume. The traces on $D,N$ remain one, and $Q_w(\lambda)=(1-\lambda)(w^4-1)$ vanishes at the first frequency $\lambda=1$. Hence the entire selected first-frequency cross block stays exactly unchanged. The amplitude interval can depend on $h$; no uniform finite-amplitude conclusion follows from this tangent realization.

## 2. Matching conditional upper bound

**Theorem 2.1 (Actual low moments and logarithmic stability).** For (1.1)–(1.5) there are fixed $C_0,C_1>0$ such that, for every real smooth interior-cap mean-zero $h$ and every integer $k\ge1$,

$$
\|\Pi_kh\|_0\le C_0e^{C_1k}\|Th\|_Y+C_0e^{-k}\|h\|_0,
\tag{2.1}
$$

where $\Pi_k$ is the physical orthogonal projection onto spherical degrees $l\le k$. For every fixed real $s>0$ there are $C_s,c_s>0$ such that, for every $M>0$ and $h\in\mathcal H_s(M)$ with $0<\delta=\|Th\|_Y\le c_sM$,

$$
\|h\|_0\le C_sM\left[\log\left(\frac{C_sM}{\delta}\right)\right]^{-s}.
\tag{2.2}
$$

Zero data imply $h=0$. Both inequalities extend to the real mean-zero $L^2$ cap closure, with the Sobolev budget imposed only when using (2.2). They apply to differences with their corresponding budget. Constants depend on the fixed geometry and frequencies, and in (2.2) on $s$; they are independent of $h,k,M$, the data report, and any measurement strategy.

*Proof organization.* Sections 3–5 recover a local normal trace with a fixed positive power of the measured data. Section 6 propagates that estimate to a fixed interior ball. Section 7 proves the all-degree bound, spectral tail, and closure assertion. Every continuation path, analytic radius, and loop is fixed before the data.

**Corollary 2.2 (Sharp full-kernel adversarial rate).** For fixed $s,M>0$, the minimax worst-case $L^2$ error for truths in $\mathcal H_s(M)$ and additive $Y$ error of norm at most $\delta$ has order $M[\log(CM/\delta)]^{-s}$ as $\delta/M\to0$. The minimax expected squared error, allowing randomized reconstruction, has the squared order.

*Proof.* Minimize the residual over the closed supported mean-zero $H^s$ radius-$M$ ball; §7 proves existence, uniqueness, and measurability. Against a smooth truth the difference has $H^s$ norm at most $2M$ and data norm at most $2\delta$, giving the upper bound. Theorem 22.5 at exactly $J=\{0\}$ supplies the lower bound using $0,Mz_k$ in the same smooth truth class and the same operator $4K_{E_4h}$. Allowing outputs in the closed ball does not enlarge the lower-bound truth class. Its midpoint and randomized squared-loss arguments therefore apply directly.

## 3. The convergent three-dimensional logarithmic germ

Fix a Möbius half-space-to-ball map $F$, with its omitted boundary point at the center of $K$, and conformal scale $\Omega$. Before a fixed rotation one may use

$$
F(u,t)=\frac{R(2u_1,2u_2,|u|^2+t^2-1)}{|u|^2+(t+1)^2},\qquad
\Omega(u,t)=\frac{2R}{|u|^2+(t+1)^2}.
\tag{3.1}
$$

In this fixed chart the harmonic Poisson covariance and the product integral are

$$
\begin{aligned}
P_B(Fq,Fv)&=\Omega(q)^{-1/2}\Omega(v)^{-3/2}P_H(q,v),\\
P_H((u,t),v)&=\frac{t}{2\pi(|u-v|^2+t^2)^{3/2}},\\
\mathcal F_v(\zeta)&:=\Omega(v)^{3/2}\Omega(v+\zeta e_1)^{3/2}
                       K_z(Fv,F(v+\zeta e_1))\\
&=\int_H Z(q)P_H(q,v)P_H(q,v+\zeta e_1)\,dq,
\qquad Z(q)=\Omega(q)^2z(Fq).
\tag{3.2}
\end{aligned}
$$

This transforms harmonic measurement kernels. It does not apply harmonic Kelvin covariance to the massive solution $z$.

**Lemma 3.1 (Uniform exact germ).** There are a fixed smaller real patch $U\Subset D$ and a fixed $a_*>0$ such that, for every real $v$ in its chart and $0<\zeta<a_*$,

$$
\mathcal F_v(\zeta)=B_v(\zeta)\log\zeta+C_v(\zeta),\qquad
\sup_{|\zeta|<a_*}(|B_v|+|C_v|)\le C\|h\|_0,
\tag{3.3}
$$

with $B_v,C_v$ holomorphic and

$$
B_v(0)=-\frac{\partial_tZ(v,0)}{8\pi},\qquad
\partial_tZ(v,0)=\Omega(v)^3\partial_{\rm in}z(Fv).
\tag{3.4}
$$

Here $\partial_{\rm in}=-\partial_\nu$. For the actual normalized kernel $T=4K_z$, the logarithmic coefficient is $-\Omega(v)^3\partial_{\rm in}z(Fv)/(2\pi)$.

*Proof.* Put $m_0=\|h\|_0$. Homogeneous analytic Dirichlet regularity on collars separated from $K$, starting from $\|z\|_{L^2(B)}\le Cm_0$ as proved in §7, supplies a uniform analytic radius. Choose $r_0$ only afterwards so that, after translating $v$ to zero,

$$
Z(q)=\sum_{m\ge1}Z_m(q),\qquad
|Z_m(\omega)|\le Cm_0a^{-m},\qquad a>4r_0.
\tag{3.5}
$$

The $Z_m$ are homogeneous of degree $m$. The constant term and the boundary Taylor series vanish since $Z(u,0)=0$.

Split the integral at $|q|=r_0$. On the far region the roots in $\zeta$ of $(u_1-\zeta)^2+u_2^2+t^2$ have modulus $|q|\ge r_0$. For $|\zeta|<r_0/4$ there is a uniform branch of its complex power. Its absolute integral is controlled by the physical $L^2$ bound on $z$, as this region stays away from both local boundary sources. This also handles chart infinity at the remote cap. Hence the far integral is holomorphic with bound $Cm_0$.

For real $0<\zeta<r_0/4$, split the remaining half-ball at $|q|=2\zeta$. The inner dilation $q=\zeta W$ gives

$$
I_{\rm in}(\zeta)=\sum_{m\ge1}d_m\zeta^{m-1},\qquad
d_m=\frac1{4\pi^2}\int_{H\cap\{|W|<2\}}
 \frac{Z_m(W)W_3^2}{|W|^3|W-e_1|^3}\,dW.
\tag{3.6}
$$

The weight is integrable at both boundary singularities, and $|d_m|\le Cm_0(2/a)^m$. Thus this is a convergent holomorphic series.

On $2\zeta<r<r_0$, expand the second denominator with the convergent Gegenbauer series, whose coefficients satisfy $|C_j^{3/2}(x)|\le(j+1)(j+2)/2$ on $[-1,1]$. The result is

$$
\begin{aligned}
I_{\rm out}(\zeta)&=\frac1{4\pi^2}
  \sum_{m\ge1,j\ge0}c_{mj}\zeta^j\int_{2\zeta}^{r_0}r^{m-j-2}\,dr,\\
c_{mj}&=\int_{S^2_+}Z_m(\omega)\omega_3^2C_j^{3/2}(\omega_1)\,d\omega,
\qquad |c_{mj}|\le Cm_0a^{-m}(j+1)^2.
\tag{3.7}
\end{aligned}
$$

Only $j=m-1$ produces a logarithm, giving

$$
B_v(\zeta)=-\frac1{4\pi^2}\sum_{m\ge1}c_{m,m-1}\zeta^{m-1}.
\tag{3.8}
$$

For all other terms the radial integral is $[r_0^{m-j-1}-(2\zeta)^{m-j-1}]/(m-j-1)$, with denominator of magnitude at least one. The upper-end coefficients, grouped by $j$, are bounded by $Cm_0(j+1)^2r_0^{-j-1}\sum_m(r_0/a)^m$. The lower-end coefficients, grouped by $m$, are bounded by $Cm_0(2/a)^m\sum_j(j+1)^22^{-j}$. These are convergent power series on a smaller fixed disk. The logarithmic series and the terms involving $\log(r_0/2)$ converge there as well. This proves the exact representation (3.3), with one power of the logarithm and uniform bounds; it is not merely an asymptotic expansion.

Finally $Z_1(q)=\alpha t$, where $\alpha=\partial_tZ(v,0)$. Since $\int_{S^2_+}\omega_3^3d\omega=\pi/2$, (3.8) gives $B_v(0)=-\alpha/(8\pi)$. Conformality and the zero boundary trace give the second identity in (3.4). All endpoint factors are known and nonzero on the fixed chart.

## 4. Uniform physical continuation with a real source

Fix the source point $x$ real throughout. Symmetry and the Dirichlet Green representation give

$$
v_x=(-\Delta_D)^{-1}[zP_0(\cdot,x)],\qquad
K_z(x,y)=-\partial_{\nu_y}v_x(y).
\tag{4.1}
$$

For compact separated real pairs $(x,y)$ outside $K$, analytic zero-trace collar estimates give $|z(X)|\le Cm_0\operatorname{dist}(X,\Sigma)$ near $x$. Consequently

$$
|z(X)P_0(X,x)|\le
 Cm_0\frac{\operatorname{dist}(X,\Sigma)^2}{|X-x|^3},\qquad
\|zP_0(\cdot,x)\|_1+\|v_x\|_1\le Cm_0.
\tag{4.2}
$$

The first bound is integrable; away from $x$ use the global $L^2$ estimate. Positivity of the harmonic Dirichlet Green kernel and boundedness of its integrated kernel, the torsion function, give the second $L^1$ bound. To identify the actual boundary trace, truncate the source near $x$. The approximants agree on the separated observation collar. Their Green solutions converge in $L^1$; local homogeneous boundary estimates make their normal traces converge there. Dominated convergence in the Poisson boundary integral gives precisely (4.1).

On each observation collar separated from $x,K$, the source in (4.1) has uniform analytic factorial bounds: the explicit Poisson denominator stays away from zero, and $z$ has analytic collar estimates. Apply Lemma 22.1 with mass zero to $v_x$. On fixed smaller charts,

$$
|\partial_y^\alpha K_z(x,y)|\le C_*m_0B_*^{|\alpha|}|\alpha|!.
\tag{4.3}
$$

The two-coordinate Taylor series then converges on a common complex polydisk of coordinate radius $r$ with $2B_*r<1/2$, and is bounded by $2C_*m_0$. The multinomial identity controls each total degree. The real Taylor remainder tends to zero, so this holomorphic germ equals the physical real trace. Thus integrability supplies a solution norm; analytic elliptic regularity supplies analyticity.

Use the single Kelvin boundary chart omitting the center of $K$ for the following compact construction. Choose $v_0\in D$, $0<4b<a_*$, $I=[b,2b]$, and a compact real path $\gamma$ from a smaller rectangle in $N$ to $w_0=v_0+(3b/2)e_1$ in $A\setminus\{v_0\}$. The path has positive distance $d$ from $v_0$ and positive distance from $K$. Shrink $U$ around $v_0$ to chart radius $\epsilon<\min(d/4,b/8)$. For every real $v\in U$ and $\zeta\in I$, follow $\gamma$ and then the straight chart segment from $w_0$ to $v+\zeta e_1$. On the first segment the distance to $v$ is at least $3d/4$; on the final segment its $e_1$ separation is at least $b-\epsilon$. Choose the local strip small enough to stay away from $K$. The resulting whole family is compact and separated. It uses this one chart, so analytic transition compatibility creates no additional issue.

Take common-radius holomorphy polydisks of radius $4r$ along this family, bounded by $Cm_0$. Initially, a bounded holomorphic function small on a real interval is power-small on a smaller complex disk: slit an interior disk along that interval and apply the subharmonic maximum principle to its logarithmic absolute value. The slit has positive harmonic measure on the fixed smaller disk. Apply this in the first coordinate with the second real, then in the second with the first complex, to thicken a real square. This gives an initial exponent $a_0>0$.

For the subsequent polydisk step, three-circles on each complex line through its center bounds the maximum at radius $2r$ by the geometric mean of the maxima at $r,4r$. Space successive centers by at most $r/2$ in maximum-coordinate norm; the next radius-$r$ polydisk lies in the preceding radius-$2r$ polydisk. After $J$ steps, an initial bound $\varepsilon$ becomes

$$
C_Jm_0^{1-a}\varepsilon^a,\qquad a=a_0 2^{-J}>0.
\tag{4.4}
$$

A finite grid covers the terminal strip. Both the maximum $J$ and the constants are uniform in $v,\zeta,h$.

Let $\delta=\|Th\|_Y$. On fixed smaller measured rectangles, the real gradient bound $Cm_0$ and four-dimensional volume imply

$$
\|K_z\|_{L^\infty(D_1\times N_1)}
 \le Cm_0^{2/3}\delta^{1/3}.
\tag{4.5}
$$

Indeed, a peak of size $a$ supplies a ball of radius comparable to $a/m_0$ with amplitude at least $a/2$, so $\delta^2\ge ca^6/m_0^4$. Fixed margins handle chart edges. Known surface Jacobians and the physical factor four enter only the fixed constants. When $\delta/m_0$ is large the same later inequalities follow by enlarging constants. Combining (4.4)–(4.5) and (3.2),

$$
\sup_{v\in U,\,\zeta\in I}|\mathcal F_v(\zeta)|
 \le Cm_0^{1-\theta_0}\delta^{\theta_0},\qquad
\theta_0=a/3>0.
\tag{4.6}
$$

Only the observation coordinate of a fixed real-source solution was complexified. This inference does not change the physical measured patches and does not continue a complex point-source kernel through its diagonal.

## 5. A fixed loop extracts the normal trace

**Lemma 5.1 (Quantitative bounded monodromy).** If $F(\zeta)=B(\zeta)\log\zeta+C(\zeta)$, with $B,C$ holomorphic and bounded by $M_0$ on $|\zeta|<a_*$, then for fixed $I=[b,2b]$ with $0<4b<a_*$,

$$
|B(0)|\le CM_0^{1-\tau}\bigl(\sup_I|F|\bigr)^\tau
\tag{5.1}
$$

for fixed $C>0$ and $\tau>0$.

*Proof.* Put $\sigma=3b/2$ and use the 128 lifted successive centers $\sigma e^{2\pi ij/128}$, including the returned center on the next sheet. At each center use holomorphy radius $\sigma/4$, inner radius $\sigma/16$, and middle radius $\sigma/8$. Adjacent centers are less than $\sigma/16$ apart. These disks avoid zero and lie within the fixed germ disk; on their logarithmic lifts the argument stays in a bounded interval containing $[0,2\pi]$. Hence $|F|\le C_bM_0$ directly from its exact representation. A slit estimate starts the first small disk. Each three-circles step has exponent $1/2$, so the once-continued branch has a fixed power bound at the returned disk. Compare it with the initial branch there: their difference is exactly $2\pi iB(\zeta)$.

For $B$, now single-valued and regular at zero, use concentric disks centered at $\sigma$ with radii $\sigma/16$, $5\sigma/4$, $3\sigma/2$. The outer disk lies inside $|\zeta|<a_*$, since its farthest point has modulus $15b/4<4b$; the middle contains zero. Three-circles gives exponent $\log(6/5)/\log(24)>0$. Thus one possible total exponent is the initial slit exponent times $2^{-128}\log(6/5)/\log(24)$. Its numerical size is irrelevant to the rate; it is positive and fixed. This proves (5.1).

Apply the lemma to (3.3), using (4.6) and the identity between the physical real germ and its explicit continuation on $I$. Equations (3.4) and the known nonvanishing conformal factor give

$$
\|\partial_\nu z\|_{L^\infty(U)}
 \le Cm_0^{1-\theta_1}\delta^{\theta_1},\qquad\theta_1>0.
\tag{5.2}
$$

The loop is fixed. Its bound comes from the convergent $B\log+C$ representation. No distance to the diagonal depends on the noise, so these two continuation losses are fixed powers, rather than successive logarithmic losses.

## 6. A fixed Cauchy crossing and interior propagation

Choose $x_0\in U$ and its outward normal $\nu_0$. Choose $a<R/4$ so that $\overline{B_a(x_0)}\cap\Sigma\subset U$. In the crossing ball $W=B_a(x_0)$ the balls of radius $a/8$ centered at $x_0\pm(a/2)\nu_0$ lie on the exterior and interior sides respectively. Put $\eta=\|\partial_\nu z\|_{L^\infty(U)}$. The zero extension $w=z\mathbf1_B$ satisfies locally

$$
(-\Delta+4)w=(\partial_\nu z)\delta_\Sigma.
\tag{6.1}
$$

For a test function, Green's identity gives the positive term $\int_\Sigma\phi\partial_\nu z$; the zero boundary value removes a derivative of the surface measure. The trace theorem bounds the right side in $H^{-1}(W)$ by $C\eta$. Solve it away with zero local Dirichlet boundary conditions, obtaining $\phi\in H_0^1(W)$ with $\|\phi\|_{H^1}\le C\eta$.

Then $v=w-\phi$ solves the homogeneous equation on all of $W$, with $L^2$ norm at most $C(m_0+\eta)$ and exterior-small-ball norm at most $C\eta$. For $\delta\le Cm_0$, (5.2) gives $\eta\le Cm_0$. On the segment joining the small-ball centers, radius-$4r$ balls with $r=a/16$ stay inside $W$. Centers spaced by at most $r/2$ give a fixed finite three-ball chain to an interior radius-$r$ ball. Thus its $L^2$ norm is at most $Cm_0^{1-c}\eta^c$ for fixed $c>0$. Add back $\phi$; its $C\eta$ term is absorbed in this bound because $\eta\le Cm_0$.

The convex hull of the interior endpoint and $\overline{B_{R/2}}$ is compactly contained in $B$. Choose a fixed radius smaller than one fifth of its distance to $\Sigma$ and cover it by finitely many chains from that endpoint. The global $L^2$ bound and three-ball propagation give

$$
\|z\|_{L^2(B_{R/2})}\le Cm_0^{1-\theta}\delta^\theta,
\qquad\theta>0.
\tag{6.2}
$$

The three-ball estimate is the standard constant-coefficient elliptic one for $-\Delta+4$; a harmonic lift $v(X)\cos(2t)$ also gives it on fixed small cylinders. Only local $H^1$ regularity on the zero-trace collar is used. No global $H^{1/2}$ bound on $h$ is introduced. Zero data are included by continuity or unique continuation.

## 7. Every spherical mode, the tail, and the estimator

The regular radial factor for angular degree $l$ is

$$
q_l(r)=\left(\frac rR\right)^l\frac{S_l(r)}{S_l(R)},\qquad
S_l(r)=\sum_{j\ge0}\frac{r^{2j}}{j!(l+3/2)_j}.
\tag{7.1}
$$

Substitution in $\Delta z=4z$ gives the all-degree recurrence $a_j=a_{j-1}/[j(l+j+1/2)]$. Positivity of the series and monotonicity give, for every $l$ and $0\le r\le R$,

$$
c(r/R)^l\le q_l(r)\le(r/R)^l,\qquad c=e^{-2R^2/3}.
\tag{7.2}
$$

Orthogonality in the physical volume and (1.4) give

$$
\begin{aligned}
\|z\|_{L^2(B)}^2&\le(R/3)m_0^2,\\
\|z\|_{L^2(B_\rho)}^2&\ge c^2\sum_{l,j}|h_{lj}|^2
             R^{-2l}\frac{\rho^{2l+3}}{2l+3},\qquad \rho=R/2,\\
\|\Pi_kh\|_0&\le Rc^{-1}\rho^{-3/2}\sqrt{2k+3}(R/\rho)^k
                  \|z\|_{L^2(B_\rho)}\\
&\le Ce^{C_2k}m_0^{1-\theta}\delta^\theta.
\tag{7.3}
\end{aligned}
$$

The first line supplies the global bound used earlier. These estimates hold for every angular degree and keep the entire high-mode input. Weighted arithmetic-geometric mean applied to $e^{-k}m_0$ and $e^{(C_2+1-\theta)k/\theta}\delta$ gives (2.1). The exact physical spectral tail is

$$
\|(I-\Pi_k)h\|_0
 \le\left[1+\frac{(k+1)(k+2)}{R^2}\right]^{-s/2}\|h\|_s.
\tag{7.4}
$$

Choose $k$ to be a sufficiently small fixed positive multiple of $\log(M/\delta)$, rounded to an integer, in (2.1) and (7.4). The exponential data term and the $e^{-k}M$ term are smaller than $M[\log(M/\delta)]^{-s}$ for small $\delta/M$. This proves (2.2) for every real $s>0$. If $\delta=0$, let $k\to\infty$ in (2.1). The case $m_0=0$ is immediate; boundedness of $T$ and enlargement of constants handle the complementary noise regime.

To extend (2.1), approximate any real mean-zero $L^2$ function supported in $K$ by smooth interior-cap functions, using that $\partial K$ has surface measure zero. Subtract the mean of each approximant times one fixed smooth interior bump of integral one. This correction tends to zero in $L^2$. Boundedness of $T$ and each $\Pi_k$ passes (2.1) to the limit. This asserts only $L^2$ density; no $H^s$ density claim at critical half-integer exponents is needed. The spectral tail is then applied to the actual limiting function and its actual $H^s$ norm. Injectivity follows on this entire mean-zero cap subspace.

The closed supported mean-zero $H^s$ radius-$M$ ball is convex and compact in $L^2$ for $s>0$: Rellich gives relative compactness, and weak $H^s$ lower semicontinuity gives closedness. The squared residual is continuous and strictly convex by injectivity. It has a unique minimizer. If reports converge in $Y$, compactness and uniqueness identify every subsequential limit of their minimizers; therefore the minimizer depends continuously on the report and is Borel measurable. This completes Theorem 2.1 and the estimator justification in Corollary 2.2.

## 8. Predetermined real probes attain the Gaussian risk

**Theorem 8.1 (Matched finite-probe Gaussian exponent).** Fix (1.1), real $s>0$, and $M,\sigma>0$. A reading has mean $\langle Th,f\otimes g\rangle$ and independent error $N(0,\sigma^2)$, with real $f,g$ supported in $D,N$ and each of $L^2(dS)$ norm at most one. As the number $m$ of readings tends to infinity,

$$
\inf_{\text{allowed strategies},\widehat h}
 \sup_{h\in\mathcal H_s(M)}\mathbb E_h\|\widehat h-h\|_0^2
 \asymp_{s,M,\sigma}(\log m)^{-2s}.
\tag{8.1}
$$

The upper bound uses a deterministic nonadaptive menu at the single measurement frequency zero. The lower bound includes arbitrary predictable adaptation and a private parameter-independent seed. This is an asymptotic statement for fixed $M,\sigma$; it asserts no uniform asymptotic equivalence as their ratio varies.

*Proof.* Choose small nonempty coordinate rectangles $D'\Subset D$, $N'\Subset N$. The proof of Theorem 2.1 starts on smaller subrectangles of this measured product, fixes $U\Subset D'$, and uses the same compact separated path construction from $N'$. It therefore yields logarithmic stability with $Y'=L^2(D'\times N',dS\,dS)$ and new fixed geometry constants. Stability from a smaller norm is established this way, rather than inferred from an inequality for the larger norm.

Separate factorial bounds (4.3) hold uniformly in each variable on larger rectangles. Choose chart half-width $r$ with $2Br<1$. The multinomial Taylor estimate in either two-dimensional variable bounds its total-degree-$k$ remainder by $Cm_0(2Br)^{k+1}/(1-2Br)$. Let $P_D,P_N$ be the physical $L^2$ orthogonal projections onto coordinate polynomials of total degree at most $k$. Each has dimension $d_k=(k+1)(k+2)/2$. Best approximation, integration in the other variable, and commuting contractions give

$$
\|(I-P_DP_N)Th\|_{Y'}\le Ce^{-ck}\|h\|_0.
\tag{8.2}
$$

Only separate uniform analyticity is used. This approximates the data of the whole input, including all its high harmonics.

Choose real orthonormal bases $(f_i),(g_j)$ in these polynomial spaces with their actual surface measures and extend them by zero to $D,N$. Each probe has exactly unit $L^2$ norm. These readings belong to the $L^2$ probe class of Theorem 22.6; the separated linearized kernel defines them continuously. No boundary Sobolev trace assumption is imposed on these probes.

Write $p=d_k^2$. Whenever $p\le m$, repeat each pair $q=\lfloor m/p\rfloor\ge m/(2p)$ times and average its independent readings. Unused readings can be ignored. The estimated tensor polynomial $\widehat Y$ has exact mean $P_DP_NTh$. Orthogonality and independence yield

$$
\begin{aligned}
\mathbb E_h\|\widehat Y-Th\|_{Y'}^2
&=\|(I-P_DP_N)Th\|_{Y'}^2+\frac{p\sigma^2}{q}\\
&\le CM^2e^{-2ck}+\frac{2\sigma^2p^2}{m}=:V.
\tag{8.3}
\end{aligned}
$$

The variance cost is $p^2/m$, not $p/m$. Let $\widehat h$ minimize the residual against $\widehat Y$ over the closed radius-$M$ class. Section 7, applied with $Y'$, gives a unique measurable estimator. On $\|\widehat Y-Th\|\le t$, its data difference from truth is at most $2t$ and its Sobolev budget at most $2M$; its squared $L^2$ error is always at most $4M^2$. Hence for every feasible $k$, every $m\ge1$, and $0<t\le c_sM$,

$$
\sup_h\mathbb E_h\|\widehat h-h\|_0^2
 \le C_sM^2[\log(C_sM/t)]^{-2s}
       +4M^2\min(1,V/t^2).
\tag{8.4}
$$

For all sufficiently large $m$, take $k=\lceil A\log m\rceil$, $A\ge1/(2c)$, and $t=Mm^{-1/4}$. The feasibility $p=O((\log m)^4)\le m$ and the threshold for $t$ hold after a fixed $m_0$. Then (8.4) is at most

$$
C_sM^2(\log m)^{-2s}
 +CM^2m^{1/2}e^{-2ck}
 +C\sigma^2(\log m)^8m^{-1/2}.
\tag{8.5}
$$

The last two terms are negligible for fixed $M,\sigma,s$. Below $m_0$ use the zero estimator, whose risk is at most $M^2$; $k=0$ is also always a feasible one-pair menu. This supplies a valid small-budget convention.

For the lower bound, Lemma 22.3 and Theorem 22.6 at $J=\{0\}$ use the same smooth physical boundary controls and the same factor four. Scale their alternatives to $0,Mz_k$ and take

$$
k=\max\left\{1,\left\lceil c^{-1}\log\left(\frac{C_1M\sqrt m}{\sigma}\right)\right\rceil\right\}.
\tag{8.6}
$$

The transcript relative entropy, including the seed with its identical parameter-independent law, is at most $mM^2C^2e^{-2ck}/(2\sigma^2)$. With $C_1$ large it is at most $1/8$, including when $k=1$. The two-point testing bound gives risk at least $c_sM^2k^{-2s}$. The alternatives are fixed before the seed and work for every predictable strategy on the full original patches. They also give the lower bound for the restricted upper construction. For fixed $M,\sigma$, (8.6) has order $\log m$, proving (8.1). Here $k$ is a hard-sequence or moment index; every measurement frequency remains exactly zero.

## 9. Extension: every fixed dimension and the exact pole coefficient

This section incorporates `all-dimensions.txt` and `normal-trace-constant.txt`. The extension was held pending until terminal evidence arrived during staging. The independent audit is complete with carrier exit zero and verdict **approve with minor clarifications**; it checks the actual pinned physical construction and both minimax transfers. The terminal Pro response accepts the analytic repair and the exact constant, while retaining a conditional verdict on the full theorem because it did not certify those cited dependencies from its supplied text. The statements below use the actual dependencies, checked explicitly here and by the independent audit. This does not convert Pro's qualified verdict into unconditional approval. The archive preserves both terminal texts and their evidence.

**Theorem 9.1 (Each fixed admissible dimension and first frequency).** Fix any integer $n\ge3$, $\lambda_0\ne0$, and $R>0$ satisfying the actual condition (21.1):

$$
\lambda_1(B_R^n)>\max\{\lambda_0,-4\lambda_0/(n-2),0\},\qquad
\mu=0,\quad r_{\rm phys}=4/(n-2),\quad\kappa=r_{\rm phys}\lambda_0.
\tag{9.1}
$$

Use exactly $D=\{R\omega:\omega_n>3/4\}$, $N=\{R\omega:\omega_n<-3/4\}$, $K=\{R\omega:\omega_1\ge\sqrt3/2\}$, the same real mean-zero interior-cap controls, and the norm

$$
\|h\|_s^2=R^{n-1}\sum_{l,j}\left(1+\frac{l(l+n-2)}{R^2}\right)^s|h_{lj}|^2.
\tag{9.2}
$$

The physical operator is $Th=r_{\rm phys}\lambda_0K_{E_\kappa h}$, with a nonzero, possibly negative, measurement factor. For every such fixed instance there are $C_0,C_1>0$ such that (2.1) holds for every integer $k\ge1$ and every real smooth interior-cap mean-zero control, with $\Pi_k$ now the spherical projection in dimension $n$. For each real $s>0$ there are $C_s,c_s>0$ giving (2.2) for every $M>0$ and $0<\|Th\|_Y\le c_sM$; zero data imply zero control. The same $L^2$ closure and difference assertions hold. The full-kernel adversarial minimax error has exponent $s$, and for every fixed $M,\sigma>0$ the finite-probe Gaussian squared minimax rate has exponent $2s$, attained by predetermined real unit probes. The low-mode constants depend only on the fixed $n,R,\lambda_0$, gap and geometry; the stability constants may also depend on $s$, and the risk constants on $M,\sigma$. There is no parameter-uniform assertion.

*Proof.* The following germ calculation, Proposition 9.2 and Lemma 9.3 extend the argument of §§3–8. The source's condition is equivalently $0<\lambda_0<\lambda_1(B)$ or $-(n-2)\lambda_1(B)/4<\lambda_0<0$. Thus both signs are permitted, the first frequency is nonresonant, and the mass gap is positive. The same cap class, physical multiplier and norm occur in (22.1). Lemma 22.3 and Theorems 22.5–22.6 apply at exactly $J=\{0\}$, so their smooth pre-seed alternatives supply the matching lower bounds once the upper argument below is established.

The Kelvin covariance has interior weight $\Omega^{-(n-2)/2}$ and boundary weight $\Omega^{-n/2}$. Thus the product and volume still leave $Z=\Omega^2z\circ F$, and $\partial_tZ=\Omega(v)^3\partial_{\rm in}z(Fv)$. With

$$
a_n=\frac{\Gamma(n/2)}{\pi^{n/2}},\qquad P_H(q,v)=\frac{a_nq_n}{|q-v|^n},
\tag{9.3}
$$

the convergent germ for $n\ge4$ is

$$
\mathcal F_v(\zeta)=\zeta^{3-n}G_v(\zeta)+B_v(\zeta)\log\zeta,
\qquad \|G_v\|_\infty+\|B_v\|_\infty\le C\|h\|_0.
\tag{9.4}
$$

Here both coefficients are holomorphic on a fixed disk. To obtain it, repeat the homogeneous split in §3, with $|Z_m(\omega)|\le Cm_0a^{-m}$, choosing $r_0$ after the analytic radius so that $4r_0<a$, and a smaller disk radius $\varrho<r_0/4$. The inner term has powers $\zeta^{m+2-n}$, so factoring $\zeta^{3-n}$ leaves a convergent power series. On the annulus the radial exponent is $m-n+1-j$. Its logarithmic term occurs at $j=m+2-n\ge0$. The bound $|C_j^{n/2}(x)|\le\binom{j+n-1}{n-1}$ follows by factoring the generating function into $(1-\tau e^{i\theta})^{-n/2}(1-\tau e^{-i\theta})^{-n/2}$ and bounding absolute coefficient sums by those at $\theta=0$. In the notation of (3.7), now in dimension $n$,

$$
|c_{mj}|\le Cm_0a^{-m}(1+j)^{n-1},\qquad
B_v(\zeta)=-a_n^2\sum_{m\ge n-2}c_{m,m+2-n}\zeta^{m+2-n}.
\tag{9.4a}
$$

The upper-end absolute sum is bounded by $Cm_0r_0^{2-n}\sum_{m\ge1}(r_0/a)^m\sum_{j\ge0}(1+j)^{n-1}(\varrho/r_0)^j$. After multiplying lower-end terms by $\zeta^{n-3}$, their degree-$(m-1)$ coefficients are bounded by $Cm_0(2/a)^m\sum_{j\ge0}(1+j)^{n-1}2^{-j}$. Both sums converge normally on a fixed smaller disk. The nonlogarithmic denominators are nonzero integers. The resonant series is holomorphic with no negative logarithmic powers; the far part is holomorphic by the same physical majorant as §3. This proves exact convergence and the stated uniform bounds, rather than a formal Laurent expansion.

**Proposition 9.2 (Exact leading coefficient).** The coefficient derived in `normal-trace-constant.txt` and confirmed in both terminal extension reviews is

$$
G_v(0)=c_n\partial_tZ(v,0),\qquad
c_n=\frac{\Gamma((n-3)/2)}{16\pi^{(n-1)/2}}>0\quad(n\ge4).
\tag{9.5}
$$

In particular $c_4=1/(16\pi)$ and $c_5=1/(16\pi^2)$. This is the Kelvin-normalized moment kernel before multiplying by $r_{\rm phys}\lambda_0$. Its physical coefficient in that normalization is $r_{\rm phys}\lambda_0c_n\Omega(v)^3\partial_{\rm in}z(Fv)$, retaining its sign. Removing the endpoint normalization gives the coefficient $r_{\rm phys}\lambda_0c_n\Omega(v)^{3-n}\partial_{\rm in}z(Fv)$ for the chart separation $\zeta$.

For its integral derivation, multiply the actual real local kernel by $\zeta^{n-3}$ and dilate $q=\zeta W$. The limit is

$$
a_n^2\partial_tZ(v,0)\int_H\frac{W_n^3}{|W|^n|W-e_1|^n}\,dW.
\tag{9.6}
$$

The majorant using $|Z(\zeta W)/\zeta|\le Cm_0|W|$ is integrable at both finite singularities and at infinity for $n>3$, so dominated convergence applies. The integral is positive. To evaluate it, combine the two denominators by

$$
A^{-n/2}B^{-n/2}=\frac{\Gamma(n)}{\Gamma(n/2)^2}
 \int_0^1\frac{[u(1-u)]^{n/2-1}}{[uA+(1-u)B]^n}\,du.
\tag{9.7}
$$

This follows from two positive Gamma integrals. Tonelli is applicable. Complete the horizontal square and use

$$
\int_H\frac{V_n^3}{(|V|^2+a^2)^n}\,dV
 =\frac{\pi^{(n-1)/2}\Gamma((n-3)/2)}{2\Gamma(n)}a^{3-n}.
\tag{9.8}
$$

The angular factor is $\pi^{(n-1)/2}/\Gamma((n+3)/2)$; the radial factor is $a^{3-n}\operatorname B((n+3)/2,(n-3)/2)/2$. Substituting $a^2=u(1-u)$ leaves $\int_0^1[u(1-u)]^{1/2}du=\pi/8$, giving (9.5). The analytic coefficient formula has residue $1/(8\pi)$ at $n=3$; expansion of $\zeta^{3-n}$ predicts the coefficient $-1/(8\pi)$ of $\log\zeta$. The literal three-dimensional logarithmic coefficient was proved directly in §3 and does not depend on a dimensional continuation argument.

For extraction in $n\ge4$, monodromy on the same fixed lifted loop first gives $2\pi iB_v$. After obtaining a power bound for $B_v$ on a fixed disk near $I$, subtract $B_v\log\zeta$ and multiply by $\zeta^{n-3}$ there. The result is the bounded holomorphic $G_v$, whose constant coefficient is recovered by a fixed disk propagation to zero. Thus the pole is handled together with the logarithmic term, rather than by a noise-dependent approach to its singularity.

**Lemma 9.3 (Uniform continuation and negative-mass radial estimate).** In dimension $n$, the source $zP_0(\cdot,x)$ is bounded near its real source by $Cm_0\operatorname{dist}(X,\Sigma)^2/|X-x|^n$. Its radial integral is of order $\int r\,dr$, so the real-source $L^1$, factorial, and fixed-polydisk arguments remain available. With $d=n-1$ observation coordinates choose $dB_*r<1/2$ for the Taylor sum, and $nB_*r<1/2$ for the collar of $Z$. The equation for $z$ is $(-\Delta+\kappa)z=0$; the Green equation for $v_x$ in (4.1) still has mass zero. The initial real product dimension is $2(n-1)$, giving exponent $1/n$ in place of $1/3$ in (4.5). The initial slit thickening uses $n-1$ coordinates, and a compact path in $(\Sigma\setminus K)\setminus\{v\}$ exists for $n\ge3$. All lengths and radii stay fixed.

The spectral gap is $\lambda_1(B_R^n)+\kappa>0$, including when $\kappa<0$, and

$$
\|(-\Delta_D+\kappa)^{-1}\|_{2\to2}
 \le[\lambda_1(B_R^n)+\kappa]^{-1}.
\tag{9.9}
$$

For every angular degree the regular radial solution has

$$
q_l(r)=(r/R)^l\frac{W_l(r)}{W_l(R)},\quad W_l(0)=1,\quad
(r^{2l+n-1}W_l')'=\kappa r^{2l+n-1}W_l.
\tag{9.10}
$$

Its entire even series has coefficient ratio $\kappa/[4j(l+j+n/2-1)]$. A first zero at $R'\le R$ would give a nonzero zero-Dirichlet solution on $B_{R'}$, contradicting the gap and domain monotonicity. Hence $W_l>0$. For $\kappa\ge0$, $W_l$ increases and $0\le W_l'/W_l\le\kappa r/(2l+n)$, giving $e^{-\kappa R^2/(2n)}\le W_l(r)/W_l(R)\le1$. For $\kappa<0$, it decreases and is at most one; integration of (9.10) gives

$$
|W_l'(r)|\le\frac{|\kappa|r}{2l+n},\qquad
W_l(R)\ge1-\frac{|\kappa|R^2}{2(2l+n)}.
\tag{9.11}
$$

This is at least $1/2$ for all sufficiently high degrees. The finitely many remaining positive endpoint values have a positive minimum. Thus $c(r/R)^l\le q_l(r)\le C(r/R)^l$ for all $l$ and both signs of $\kappa$. Integrating $r^{2l+n-1}$ gives $\|z\|_{L^2(B)}^2\le C^2(R/n)m_0^2$ and the lower bound $c^2\sum_{l,j}|h_{lj}|^2R^{-2l}\rho^{2l+n}/(2l+n)$ on $\|z\|_{L^2(B_\rho)}^2$. Consequently the physical low-mode cost is at most $c^{-1}R^{(n-1)/2}\rho^{-n/2}\sqrt{2k+n}(R/\rho)^k$. Combine the fixed interior power bound with weighted arithmetic-geometric mean as in §7 to obtain (2.1). The exact tail is $[1+(k+1)(k+n-1)/R^2]^{-s/2}\|h\|_s$, giving (2.2) for every real $s>0$.

In the Cauchy crossing, choose the local ball small enough that $-\Delta+\kappa$ with zero local Dirichlet data is coercive even for $\kappa<0$. The same $H^{-1}$ correction and fixed geometry apply. A harmonic lift uses $\cos(\sqrt\kappa\,t)$ for positive $\kappa$, one for zero mass, and $e^{\sqrt{-\kappa}t}$ for negative $\kappa$, on a fixed interval with upper and lower bounds. This gives the fixed interior power bound just used. The mean-zero $L^2$ density argument and the compact residual estimator from §7 use the same constraints and norm (9.2), so they extend without an extra boundary-regularity budget.

For the actual volume antecedent, solve $\Delta w=\lambda_0(w^{1+r_{\rm phys}}-w)$ with trace $1+th+u\chi_R$ and volume $\int_Bw^\ell dx$, $\ell=2n/(n-2)$. The coercive Dirichlet linearization is $L_\kappa$ for either sign. Its radial torsion has positive constant $\vartheta_\kappa=-\partial_\nu T_\kappa$, and $\int_BE_\kappa h=\vartheta_\kappa\int_\Sigma h=0$. The volume derivatives are zero in $t$ and $\ell\vartheta_\kappa I_R>0$ in $u$, giving $u(t)=O_h(t^2)$, positivity, and exact volume. The traces on $D,N$ stay one, $Q_w(\lambda_0)=0$, and (21.9) gives precisely $Th=\kappa K_{E_\kappa h}$ at $\mu=0$. This checks the physical dependency for each sign without a uniform nonlinear amplitude claim.

For Gaussian transfer let $d=n-1$. Use the smaller-rectangle proof of stability as in §8, and choose the rectangles with $dBr<1/2$ so separate total-degree Taylor approximation is exponential. Each physical polynomial space has dimension $\binom{k+d}{d}$, so $p=\binom{k+d}{d}^2=O(k^{2d})$. Real physical orthonormal bases, extended by zero, give actual unit probes. With $q=\lfloor m/p\rfloor$ replications the variance is exactly $p\sigma^2/q\le2\sigma^2p^2/m$, and the bias is at most $CM^2e^{-2ck}$ in squared norm. Choose $k=\lceil A\log m\rceil$, $2cA\ge1$, after feasibility holds. At threshold $t=Mm^{-1/4}$ the bad-event contribution to risk is at most $CM^2m^{-1/2}+C\sigma^2(\log m)^{4d}m^{-1/2}$; below the fixed feasibility threshold use the zero estimator. The residual estimator and bound (8.4) therefore give exponent $2s$. The lower alternatives at $J=\{0\}$, their physical norms and multiplier, and the entropy calculation (8.6) are unchanged in every fixed dimension by Lemma 22.3 and Theorem 22.6. This verifies the Gaussian transfer and completes Theorem 9.1. The theorem covers neither $\lambda_0=0$ nor nonzero measurement frequency, and asserts no uniform constants while changing parameters.

## 10. Provenance, review limits, and delivery boundary

The work is `repo-derived`: the exact physical experiment and norm are (21.1)–(21.9), (21.43), (22.1); exact-volume tangents are Proposition 21.1 and Proposition 22.4; the sharp lower bounds are Theorems 22.5–22.6. The new upper argument is the convergent Kelvin germ, bounded fixed-loop extraction, real-source uniform continuation, Cauchy crossing, and all-degree radial recovery in `proof.txt` and `continuation-repair.txt`. The finite-probe transfer is `gaussian-attainment.txt`. The staged extension is `all-dimensions.txt` with `normal-trace-constant.txt`. No literature priority claim is made. DKN v2 is `literature-attested` for the operator definition, conformal mechanism, and Q5(1), not for these quantitative cap results.

The delivery used the `theory-volume-template` writing skill and `codex-theory-ingest` guidance for layout and staging only. The supplied proof and independent review are distinct local research artifacts; their model-family independence is not certified by this writing pass. The supplied Pro responses identify their model as `gpt_6_pro` in the retained receipts. This writer integrated the proofs and checked source correspondence; it did not convene a new review, run a new algebra replay, or claim a unanimous verdict.

The exact supplied audit limits are preserved in the archive:

- `independent/review.txt`: **APPROVE WITH MINOR CLARIFICATIONS**, for the fixed 3D experiment. Its finite symbolic replay supports algebra only; analytic convergence and continuation are justified in prose. It did not reauthenticate the canonical pin over the network. Its approval of the main proof did not establish a Gaussian upper bound by itself.
- `oracle-audit.txt`, the first Pro audit: conditional acceptance of the strategy, withholding certification of the upper theorem because uniform complex continuation had not been adequately established. It also requested explicit radii, normal orientation, closure, and lower-bound attribution. This limitation remains part of the historical verdict.
- `oracle-repair.txt`, the second Pro audit: accepted the mechanism of fixed-real-source, observation-variable complexification, while withholding acceptance of the whole matching theorem pending quantitative finite-chain propagation, a uniform Kelvin-disk estimate, Cauchy geometry, and the exact minimax-class comparison. Sections 4–7 here incorporate the explicit closure in `continuation-repair.txt` §5 and the independent review's loop construction. The subsequent extension Pro response, described below, accepts these analytic repairs while retaining separate dependency qualifications on the full theorem.
- `independent-gaussian/audit.txt`: **APPROVE, conditional on the main local germ and continuation argument**. Its corrections are incorporated: reduced-rectangle stability is reproved, probes are real physical unit vectors, the variance is $p^2/m$, the estimator is measurable, the finite-budget convention is valid, and the lower-bound index is a moment index. This is conditional Gaussian approval, not an independent unconditional approval of the main analytic theorem.
- `independent-all-dimensions/audit.txt`: terminal **APPROVE WITH MINOR CLARIFICATIONS**, with runner status `COMPLETE`, carrier exit `0`, sentinel `complete`, and an exact review digest in its result. It directly checks the frozen physical formulas, both signs, every angular degree, both minimax transfers, and independently derives the constant (9.5). No new finite replay was needed.
- `oracle-all-dimensions.txt`: terminal **analytic repair passes; full theorem conditionally accepted**. It accepts the finite-polydisk step, Laurent–log convergence, exact Gamma constant, monodromy, Cauchy geometry, negative-mass case and all angular modes. It retains three dependency qualifications: actual (21.1)–(21.9), (21.43) and Lemma 22.1; applicability of Theorems 22.5–22.6 at $J=\{0\}$; and the dimension-dependent Gaussian transfer. Those premises are identified and checked in §§1, 8–9 and in the independent extension audit; Pro itself did not provide an unconditional certification of them. Its stream has the terminal `[DONE]` marker. The extension status was updated only after these actual terminal artifacts were read.

The existing author replay and independent SymPy replay, together with their saved results, are reproducibility supplements. They check specified algebraic identities and finite ranges. The convergent series bounds, all-degree ODE estimates, finite fixed continuation chains, and the cited standard analytic Dirichlet and three-ball estimates carry the infinite-dimensional argument. No finite matrix or finite replay is promoted to a proof of a universal estimate.

The scope is spectral and linearized, with measurement frequency zero and fixed nonzero first frequency. Sections 2–8 prove the initial 3D instance; §9 treats each fixed $n\ge3$ under (9.1), with its distinct review qualifications above. Smooth directions have exact-volume nonlinear realizations as tangents, with possibly direction-dependent amplitude intervals. The full-kernel norm is the physical $L^2$ norm specified above, and the Gaussian experiment has normalized real readings. Unrestricted nonlinear finite-amplitude stability or identification, a nonzero measurement-frequency analogue, dimension two, and uniform parameter limits are outside these conclusions.

Canonical ingest, source registration, Git delivery, and PR work were not executed in this staging pass. The existing post-publication assembly remains pending **Q6.1 §22**; this manuscript does not mark that dependency complete. There are no new Lean claims or coverage records.

## 追加锚（本行以下为增补区）

## 11. Nonzero measurement frequency: the signed physical diagonal

This append extends the local normal-trace calculation to each fixed admissible genuinely nonzero measurement frequency. It leaves §§1–10, their atom IDs, and their zero-measurement-frequency global conclusions unchanged. The exact independently reviewed manuscript is [the companion proof](../calderon-nonzero-local-20261204/proof.txt); the [terminal SSHX audit](../calderon-nonzero-local-20261204/independent/audit.txt) and its [result envelope](../calderon-nonzero-local-20261204/independent/result.json) approve that manuscript's SHA-256 `708f96756e26e8ef617088f280a1e8472c62b884014c56b53f6b229da6316f17`. Numbered references (21.x), (22.x), and 19.5 retain the preceding volume and immutable revision identified at this volume's beginning. The companion's internal equation numbers refer to its own text.

Keep the physical ball $B=B_R^n$, $Σ=\partial B$, physical Euclidean $dS$, and the actual fixed caps

$$
D=\{R\omega:\omega_n>3/4\},\quad N=\{R\omega:\omega_n<-3/4\},\quad
K=\{R\omega:\omega_1\ge\sqrt3/2\},\quad A=\Sigma\setminus K.
$$

Retain the cutoffs of (21.3). Fix $n\ge3$, real $\lambda_0$, and $R$ satisfying exactly

$$
r=\frac4{n-2},\quad \kappa=r\lambda_0,\quad
\lambda_1(-\Delta,B)>\max\{\lambda_0,-\kappa,0\}.
\tag{11.1}
$$

Fix real $\mu\ne0$, $\mu\ne\lambda_0$, outside the Dirichlet spectrum of $-\Delta$ on this same ball. There is no restriction $\mu<\lambda_1$, and the radius is not shrunk to create one. The first frequency may have either sign or be zero. The unknown remains precisely

$$
h\in C_c^\infty(K^\circ;\mathbb R),\quad \int_\Sigma h\,dS=0,
\quad m=\|h\|_{L^2(\Sigma,dS)},\quad
(-\Delta+\kappa)z=0,\quad z|_\Sigma=h.
\tag{11.2}
$$

Write $P_\mu$ for the actual Poisson kernel of $-\Delta-\mu$ relative to $dS$. The original physical linearization, separately for the scalar unit-normal and flux-density conventions at zero patch scale, is

$$
K_{\mu,z}(x,y)=\int_B z(X)P_\mu(X,x)P_\mu(X,y)\,dX,
\qquad T_\mu h=\gamma K_{\mu,z}|_{D\times N},\qquad
\gamma=r(\lambda_0-\mu)\ne0.
\tag{11.3}
$$

This is (21.9)/(22.1), including the massive Green identity. In particular $\lambda_0=0$ gives $\gamma=-r\mu$. The interior multiplier is $z=E_\kappa h$, not a freely chosen potential.

**Theorem 11.1 (Uniform signed physical normal-trace asymptotic).** Choose a fixed smaller patch $U\Subset A$ and a sufficiently small fixed $s_*>0$. For $x\in\overline U$, any physical unit tangent $e$ at $x$, and $0<s<s_*/\mathrm e$, put

$$
y_s=\cos(s/R)x+R\sin(s/R)e,\quad L(s)=\log(s_*/s),\quad
\alpha(x)=\partial_{\rm in}z(x)=-\partial_\nu z(x).
$$

Choose $s_*$ so that all these geodesics stay in a fixed larger patch compactly inside $A$. Uniformly over the entire class (11.2),

$$
\begin{aligned}
n=3:&\quad \left|K_{\mu,z}(x,y_s)-\frac{\alpha(x)}{8\pi}L(s)\right|\le Cm,\\
n\ge4:&\quad \left|s^{n-3}K_{\mu,z}(x,y_s)-c_n\alpha(x)\right|\le Cm\eta_n(s),\\
c_n=&\ \frac{\Gamma((n-3)/2)}{16\pi^{(n-1)/2}},\qquad
\eta_4(s)=\frac{s}{s_*}L(s),\quad \eta_n(s)=\frac{s}{s_*}\ (n\ge5).
\end{aligned}
\tag{11.4}
$$

These recover the signed real trace: the physical coefficients are $\gamma\alpha/(8\pi)$ and $\gamma c_n\alpha$. Constants may depend on the fixed parameters and patches, and deteriorate near resonance; they are independent of $h$, higher Sobolev norms, angular bandwidth, $x,e,s$. This is a local linearized theorem, with no uniform parameter limit or finite-amplitude estimate. Sections 12–14 prove it with the exact Helmholtz factors, including supercritical nonresonant $\mu$.

## 12. Exact-volume tangents and the two-order Poisson remainder

**Lemma 12.1 (Physical realization and uniform local control).** Every direction (11.2) has the original exact-volume realization as a tangent, and

$$
\|z\|_{L^2(B)}\le C_\kappa m,\qquad
|z(X)|\le Cm\,d(X),\quad \|z\|_{C^2(\text{collar})}\le Cm,
\tag{12.1}
$$

on fixed collars separated from $K$, with analytic factorial bounds there as well. Here $d(X)=\operatorname{dist}(X,\Sigma)$.

*Proof.* Let $H_\kappa$ solve $(-\Delta+\kappa)H_\kappa=1$ with zero trace. The gap $\lambda_1+\kappa>0$ gives the maximum principle and Hopf lemma, also for negative $\kappa$. Radial symmetry makes $\vartheta=-\partial_\nu H_\kappa$ a positive constant. Green's identity gives $\int_BE_\kappa h=\vartheta\int_\Sigma h=0$. Solve the original equation $\Delta w=\lambda_0(w^{1+r}-w)$ with trace $1+th+u\chi_R$. Its invertible Dirichlet linearization is $-\Delta+\kappa$. For volume $\int_Bw^\ell$, $\ell=2n/(n-2)$, the derivatives in $t,u$ are $0$ and $\ell\vartheta\int_\Sigma\chi_R>0$. The two implicit function theorems give $u(t)=O_h(t^2)$ and exact volume. Positive $w$ and metric nonresonance persist for a sufficiently small direction-dependent interval. Measured traces stay one, the full first-frequency block stays unchanged because $Q_w(\lambda_0)=0$, and $\dot Q_w(\mu)=r(\lambda_0-\mu)z$. The scalar endpoint and flux factors consequently yield (11.3).

For $(-\Delta+\kappa)v=f$ with zero Dirichlet data, the $H^2$ estimate and normal trace bound, together with $\int_Bzf=-\int_\Sigma h\partial_\nu v$, prove the first bound in (12.1) by duality. Local zero-Dirichlet elliptic estimates give the remaining bounds and analytic factorial estimates. No global supremum bound on $h$ is imposed. This proves the lemma.

The actual interior spectral factors are explicit. With real unit-sphere orthonormal harmonics $Y_{l\beta}$,

$$
\begin{aligned}
F_l(v,\rho)&=\sum_{j\ge0}\frac{(-v\rho^2/4)^j}{j!(l+n/2)_j},\qquad
q_l^v(\rho)=(\rho/R)^l\frac{F_l(v,\rho)}{F_l(v,R)},\\
P_v(\rho\omega,R\eta)&=R^{1-n}\sum_{l,\beta}q_l^v(\rho)Y_{l\beta}(\omega)Y_{l\beta}(\eta),\quad \rho<R.
\end{aligned}
\tag{12.2}
$$

The radial recurrence is $-v/[4j(l+j+n/2-1)]$. Nonresonance excludes every zero denominator at $v=\mu$; $z$ uses $v=-\kappa$. The factor $R^{1-n}$ converts to physical $dS$. No harmonic radial substitution or positivity assertion is made.

**Proposition 12.2 (Actual two-order difference at every fixed nonresonant frequency).** If $R_\mu=(-\Delta_D-\mu)^{-1}$ and $G_\mu$ is its Green kernel, then

$$
\begin{gathered}
|G_\mu(X,Y)|\le C_GG_0(X,Y),\qquad
Q_\mu(X,x):=P_\mu(X,x)-P_0(X,x)
=\mu\int_B G_\mu(X,Y)P_0(Y,x)\,dY,\\
|Q_\mu(X,x)|\le C_Qd(X)|X-x|^{2-n},\quad C_Q=|\mu|C_GC_{\rm conv},\\
|P_\mu(X,x)|\le[C_0+(2R)^2C_Q]d(X)|X-x|^{-n}.
\end{gathered}
\tag{12.3}
$$

*Proof.* For any fixed $T>0$ the exact spectral identity is

$$
R_\mu=\int_0^T e^{-t(-\Delta_D-\mu)}\,dt+R_\mu e^{-T(-\Delta_D-\mu)}.
\tag{12.4}
$$

The absolute finite-time kernel is at most $e^{T\max(\mu,0)}G_0$. The second kernel $S_{\mu,T}$ is smooth on the closed ball squared and vanishes in either boundary variable, by its coefficients $e^{-T(\lambda_j-\mu)}/(\lambda_j-\mu)$. Hence $|S_{\mu,T}|\le M_{\mu,T}d(X)d(Y)$. The ball bound $G_0\ge c_{R,n}d(X)d(Y)$ gives $C_G=e^{T\max(\mu,0)}+M_{\mu,T}/c_{R,n}$. This uses no infinite-time heat integral for a noncoercive inverse.

The resolvent identity gives $Q_\mu=\mu R_\mu P_0$, with the displayed positive sign. To estimate its convolution use

$$
\begin{aligned}
P_0(Y,x)&\le Cd(Y)|Y-x|^{-n},\\
G_0(X,Y)&\le C\min\{|X-Y|^{2-n},d(X)d(Y)|X-Y|^{-n}\},\\
G_0(X,Y)&\le Cd(X)|X-Y|^{1-n}.
\end{aligned}
$$

The last inequality follows from the preceding bounds and $d(Y)\le d(X)+|X-Y|$. Put $b=|X-x|$. The source ball $|Y-x|<b/2$ contributes at most $Cd(X)b^{-n}\int_0^{b/2}\rho\,d\rho$. In $|Y-X|<b/2$, use $d(Y)\le3b/2$, $P_0\le Cb^{1-n}$, and the last Green bound, giving the same $Cd(X)b^{2-n}$. The remaining scale-$b$ region has that bound. On $|Y-x|=\rho\ge2b$ the radial integral is bounded by $Cd(X)\int_{2b}^{2R}\rho^{1-n}d\rho\le Cd(X)b^{2-n}$; this region is empty if its lower endpoint exceeds the upper. Thus

$$
\int_BG_0(X,Y)P_0(Y,x)\,dY\le C_{\rm conv}d(X)|X-x|^{2-n}
\tag{12.5}
$$

with no endpoint logarithm in any $n\ge3$. Approximation from smooth boundary data justifies the kernel identity using this integrable bound. Combining it with the Green comparison proves (12.3).

## 13. The exact dimensional integrated remainder

**Proposition 13.1 (Two-order product correction).** For nearby $x,y$ in a fixed patch compactly inside $A$, with $\sigma=|x-y|$ small and $L(\sigma)=\log(s_*/\sigma)$,

$$
\left|K_{\mu,z}(x,y)-K_{0,z}(x,y)\right|\le Cm\Phi_n(\sigma),\qquad
\Phi_n(\sigma)=\begin{cases}
1,&n=3,4,\\
1+L(\sigma),&n=5,\\
\sigma^{5-n},&n\ge6.
\end{cases}
\tag{13.1}
$$

*Proof.* Expand the product difference as $Q_{\mu,x}P_{0,y}+P_{0,x}Q_{\mu,y}+Q_{\mu,x}Q_{\mu,y}$. On the fixed collar, (12.1) and (12.3) reduce it to $Cm$ times

$$
J=\int_{\rm collar}\frac{d(X)^3}{|X-x|^{n-2}|X-y|^n}\,dX
\tag{13.2}
$$

and its transpose. The squared difference is absorbed using the bounded diameter. On $|X-x|<\sigma/2$, $J\le C\sigma^{-n}\int_0^{\sigma/2}\rho^4d\rho\le C\sigma^{5-n}$. On $|X-y|<\sigma/2$, it is at most $C\sigma^{2-n}\int_0^{\sigma/2}\rho^2d\rho$ with the same order. The remaining scale-$\sigma$ region has that order. Far annuli give $C\int_\sigma^{r_0}\rho^{4-n}d\rho$. Outside the collar both sources are separated and Cauchy–Schwarz with $\|z\|_2\le Cm$ gives $O(m)$. These estimates yield (13.1). The only logarithmic borderline here is $n=5$; the $n=3$ frequency correction is bounded and cannot change the leading logarithmic coefficient.

## 14. Physical normalization and completion of the diagonal proof

Translate $x$ to zero and the center to $Re_n$. In the local vertical graph chart write

$$
g(u)=R-\sqrt{R^2-|u|^2},\quad X=(u,g(u)+t),\quad
q=(u,t),\quad y=(u_y,g(u_y)),\quad w=(u_y,0).
$$

The volume Jacobian is one and $d(X)\asymp t$. The exact physical ball Poisson formula is

$$
P_0(X,y)=\frac{2\sqrt{R^2-|u|^2}\,t-t^2}{|S^{n-1}|R|X-y|^n}.
\tag{14.1}
$$

With $a_n=\Gamma(n/2)/\pi^{n/2}$, $r_x=|q|$, $r_y=|q-w|$, it gives

$$
P_0(X,x)=a_nt r_x^{-n}[1+O(r_x)],\quad
P_0(X,y)=a_nt r_y^{-n}[1+O(r_x+r_y)],\quad
z(X)=\alpha(x)t+O(mt r_x).
\tag{14.2}
$$

Indeed $|g(u)-g(u_y)|\le C(|u|+|u_y|)|u-u_y|$ gives relative denominator errors uniformly even close to either source. Factoring $t$ from the zero local boundary value of $z$ proves its expansion. Thus the leading integral on a fixed half-ball is

$$
\alpha(x)a_n^2\int_{H\cap\{|q|<r_0\}}\frac{t^3}{|q|^n|q-w|^n}\,dq.
\tag{14.3}
$$

The error has one additional factor $|q|+|q-w|$. Endpoint balls and far annuli, now with far radial exponent $3-n$, give $O(m)$ for $n=3$, $O(m[1+L(|w|)])$ for $n=4$, and $O(m|w|^{4-n})$ for $n\ge5$. The complement of the fixed chart contributes $O(m)$ by (12.1).

For $n=3$, split at $|q|=2|w|$. The rescaled inner integral is bounded; the outer integrand is $a_3^2r^{-1}\omega_3^3[1+O(|w|/r)]$. Since $a_3=1/(2\pi)$ and $\int_{S^2_+}\omega_3^3d\omega=\pi/2$, (14.3) equals $\alpha(x)\log(r_0/|w|)/(8\pi)+O(m)$.

For $n>3$, the full half-space integral is convergent at both sources and infinity. Dilation and tangential rotation give

$$
a_n^2\int_H\frac{t^3}{|q|^n|q-w|^n}\,dq=c_n|w|^{3-n}.
\tag{14.4}
$$

For completeness, combine $A^{-n/2}B^{-n/2}$ by the Gamma parameter integral with prefactor $\Gamma(n)/\Gamma(n/2)^2$ and weight $[u(1-u)]^{n/2-1}$. Completing the horizontal square leaves $|V|^2+u(1-u)$ and unchanged $V_n$. Hemisphere integration and the radial Beta integral yield

$$
\int_H V_n^3(|V|^2+b^2)^{-n}dV
=\frac{\pi^{(n-1)/2}\Gamma((n-3)/2)}{2\Gamma(n)}b^{3-n}.
$$

The remaining weight is $[u(1-u)]^{1/2}$, whose integral is $\pi/8$. Multiplication by the prefactor and $a_n^2$ gives exactly $c_n$ in (11.4), in particular $c_4=1/(16\pi)$ and $c_5=1/(16\pi^2)$. The omitted tail outside $r_0$ is bounded. Independently, the tangential Fourier symbol of the flat leading moment is $\alpha\int_0^\infty te^{-2t|\xi|}dt=\alpha/(4|\xi|^2)$, confirming the same signed constants in every dimension.

For the physical geodesic, $|w|=R\sin(s/R)=s[1+O(s^2)]$ and $|x-y_s|=2R\sin(s/(2R))$. No additional radius factor enters. Combining the preceding curvature/jet remainder with (13.1) proves Theorem 11.1. After multiplication by $s^{n-3}$, the frequency remainder is $O(ms)$ for $n=4$, $O(ms^2L(s))$ for $n=5$, and $O(ms^2)$ for $n\ge6$; these are below the stated curvature/jet orders. The $n=3$ mass correction stays $O(m)$.

## 15. Consequence for the original disjoint measured caps

**Corollary 15.1 (Qualitative injectivity, with the original physical data).** For (11.1)–(11.3), $T_\mu h=0$ on the original $D\times N$ implies $h=0$. This reproves the already published qualitative result 19.5; novelty is not claimed for injectivity.

*Proof.* For fixed real $x\in A$, the source $zP_\mu(\cdot,x)$ is uniformly $L^1$ on compact source families: near $x$ it is bounded by $Cm d(X)^2/|X-x|^n$, with radial integral of order $\int r\,dr$; away from $x$ use $\|z\|_2$. The Green comparison gives an $L^1$ transposition solution $v_x=R_\mu[zP_\mu(\cdot,x)]$. On observation collars separated from $x,K$, both factors have analytic zero-Dirichlet boundary estimates, so the source and then $v_x$ have uniform factorial bounds there. Green's identity gives $K_{\mu,z}(x,y)=-\partial_{\nu,y}v_x(y)$. Truncation near $x$, $L^1$ convergence, and local homogeneous boundary estimates justify passage to the normal trace. Thus the real kernel has bounded holomorphic observation germs on each fixed compact off-diagonal family. The source remains real; symmetry supplies the exchanged-variable statement.

Both $A$ and $A\setminus\{x\}$ are connected because their dimension is $n-1\ge2$. First fix $x\in D$ and continue in $y$ from $N$ to $A\setminus\{x\}$. Then fix any $y\in A$ and continue in $x$ from the nonempty open $D\setminus\{y\}$. This gives zero on all off-diagonal $A\times A$. Theorem 11.1 recovers $\alpha=0$. Together with $z|_A=0$, local zero extension and unique continuation for $-\Delta+\kappa$ imply $z=0$, hence $h=0$. No overlapping observed experiment, reverse physical measurement, or full-boundary data were substituted.

## 16. The informative flat mass logarithm

**Proposition 16.1 (A lower-order logarithmic diagnostic).** In the flat three-dimensional half-space, fix $\mu=-a^2<0$ and the diagnostic multiplier $z(u,t)=\alpha t\chi(t)$, where $\chi=1$ on $[0,b]$ and $\chi=0$ on $[2b,\infty)$. This multiplier is not asserted to be a physical $E_\kappa h$. The difference $D(s)$ between the massive and harmonic product moments at $(0,se_1)$ satisfies

$$
D(s)=D(0)+\frac{\alpha\mu}{32\pi}s^2\log s+O(s^2).
\tag{16.1}
$$

Here $D(0)$ denotes the convergent difference integral or its limit, rather than subtraction of two divergent coincident moments.

*Proof.* Reflection of $e^{-a\rho}/(4\pi\rho)$ and the boundary normal derivative give the exact flat kernel

$$
P^H_{-a^2}((u,t),v)=\frac{t(1+a\rho)e^{-a\rho}}{2\pi\rho^3},\qquad
\rho=\sqrt{|u-v|^2+t^2}.
\tag{16.2}
$$

Its ratio to the harmonic kernel is $1-a^2\rho^2/2+a^3\rho^3/3-a^4\rho^4/8+\cdots$. More generally the exact factor is expressed by $P^H_{-a^2}=2(2\pi)^{-n/2}a^{n/2}t\rho^{-n/2}K_{n/2}(a\rho)$, where this $K$ is the modified Bessel function. The horizontal semigroup multiplier is $e^{-t\sqrt{|\xi|^2+a^2}}$. Convolution at equal depths gives, now with $\rho=\sqrt{s^2+4t^2}$,

$$
D(s)=\frac\alpha\pi\int_0^\infty
\frac{t^2\chi(t)[(1+a\rho)e^{-a\rho}-1]}{\rho^3}\,dt.
\tag{16.3}
$$

The first mass term is $\alpha\mu/(2\pi)$ times $\int_0^\infty t^2\chi(t)/\sqrt{s^2+4t^2}\,dt$. On $[0,b]$ an antiderivative is

$$
\frac{t\sqrt{s^2+4t^2}}8-\frac{s^2}{16}\operatorname{arsinh}(2t/s).
$$

Its integral is $b^2/4+(s^2/16)\log s+O(s^2)$; the contribution from $t\ge b$ is analytic in $s^2$. After subtracting that mass term, the bracket divided by $\rho^3$ is analytic in $\rho$ at zero. Its second $s$ derivative has at worst a factor $C(1+1/\rho)$; multiplication by $t^2$, with $\rho\ge2t$, gives an integrable common bound. This remainder is even in $s$ and differs from its value at zero by $O(s^2)$. Equation (16.1) follows, including its sign. The independent angular check has moments $\int\omega_3^3=\pi/2$ and $\int\omega_3^3\omega_1^2=\pi/12$, so the degree-two coefficient $9\omega_1^2-2$ has weighted integral $-\pi/4$, confirming $1/(32\pi)$.

This bounded correction is not an ordinary holomorphic error. It is compatible with a convergent logarithmic germ and does not refute one. The flat computation diagnoses the omitted mass term; it does not change the ball, the cap-control class, or the theorem's measured geometry. Under a Möbius flattening with $|DF|=\Omega$, the actual Helmholtz equation becomes $[-\Delta-\mu\Omega^2]v=0$, so the harmonic Kelvin denominator series cannot simply be copied.

## 17. Scope, provenance, and terminal review

The new content is `repo-derived`: the exact physical model, norm, volume constraint and multiplier come from (21.1)–(21.9), (21.43), (22.1), and the boundary jets and qualitative injectivity from 19.1–19.5. The signed all-dimensional constant agrees with §9.2; the substantive increment is its uniform pointwise recovery for the true nonzero-frequency factors, together with the full two-order dimensional remainder. DKN [arXiv:1701.09056v2](https://arxiv.org/abs/1701.09056) supplies the original unit-normal convention, directed geometry, conformal conjugation and Q5(1), not this quantitative cap theorem. The massive weak identity retains the $-\mu\int uv$ term omitted from the external v2 bare-gradient display. No theorem from arXiv:2606.29233v2 is imported.

The exact approved author proof and the terminal SSHX audit/result are retained as byte-identical companions, with their hashes and original relative origins in the [input manifest](../calderon-nonzero-local-20261204/input-manifest.json). The author proof records a completed focused Codex CLI audit and in-memory symbolic checks; the terminal SSHX audit separately checks the exact final proof, signs, topology, every dimensional estimate, source pins and the flat logarithmic coefficient. Its verdict is **APPROVE for the uniform local theorem and qualitative physical-cap injectivity**. Those checks supplement the analytic proof; they do not constitute Lean or kernel verification. This publication pass used the Theory writing and ingest skills and convened no additional review or worker.

This increment proves no matching global logarithmic or Gaussian statistical upper at nonzero measurement frequency. At fixed $s$, (11.4) only gives an extraction inequality with an additive $Cm/L(s)$ in dimension three or $Cm\eta_n(s)$ in higher dimensions. That bias persists as measured noise tends to zero. Sending $s\to0$ changes the off-diagonal continuation radii and constants. Nor does $K_{\mu,z}-K_{0,z}=O(m)$ on a fixed interval transfer small nonzero-frequency data to small harmonic data. For the fixed-loop strategy a bounded normally convergent complex Helmholtz product germ on a fixed disk, or another uniform coefficient-observability estimate, is additional input. Neither that full physical germ nor its matching global rates is part of this append; their separate independent review is outside this delivery. A real asymptotic or formal analytic symbol expansion supplies no substitute. The physical lower and Gaussian minimax obstructions 22.5–22.6 still apply to the singleton frequency set $J=\{\mu\}$. There is no claim of mathematical impossibility for the matching upper, uniform parameter control, dimension two, or unrestricted nonlinear finite-amplitude identification.

## 追加锚（本行以下为增补区）

## 18. Fixed nonzero frequency: global cap stability

This append proves the global upper and matching minimax exponents at the original fixed nonzero measurement frequency. The physical model and signed local coefficient are supplied by [§§11–15 at revision `48087d1`](https://github.com/the-omega-institute/trureturing-source-theories/blob/48087d1ca9afb4375be44669ed1428b468c06d9d/docs/develop/theory/CALDERON_CAP_LOGARITHMIC_STABILITY.md#11-nonzero-measurement-frequency-the-signed-physical-diagonal). The Cauchy crossing and all-degree recovery are reused from [§§6–7 and Lemma 9.3 of that revision](https://github.com/the-omega-institute/trureturing-source-theories/blob/48087d1ca9afb4375be44669ed1428b468c06d9d/docs/develop/theory/CALDERON_CAP_LOGARITHMIC_STABILITY.md#6-a-fixed-cauchy-crossing-and-interior-propagation). The original norm, experiment and singleton lower bounds are [§22 at revision `e313dc0`](https://github.com/the-omega-institute/trureturing-source-theories/blob/e313dc09898a130aa37d3db74f011945fbdade93/docs/develop/theory/CALDERON_DISJOINT_BOUNDARY_ZERO_FREQUENCY.md#22-quantitative-logarithmic-obstruction-and-adaptive-gaussian-risk-for-cap-controls). These immutable suppliers fix the meaning of all earlier equation and theorem references below.

Retain exactly (11.1)–(11.3): $n\ge3$, the physical ball, caps $D,N,K$, measure $dS$, real $\lambda_0$, $r_{\rm phys}=4/(n-2)$, $\kappa=r_{\rm phys}\lambda_0$, and $\lambda_1(B)>\max\{\lambda_0,-\kappa,0\}$. Fix real $\mu\ne0,\lambda_0$ outside the Dirichlet spectrum, including nonresonant frequencies above $\lambda_1$. Write

$$
z=E_\kappa h,\quad m=\|h\|_2,\quad
T_\mu h=\gamma K_{\mu,z}|_{D\times N},\quad
\gamma=\frac{4(\lambda_0-\mu)}{n-2}\ne0,\quad
Y=L^2(D\times N,dS_xdS_y).
\tag{18.1}
$$

The truth is real $h\in C_c^\infty(K^\circ)$ with $\int_\Sigma h\,dS=0$. For a fixed Sobolev order $r>0$, use the original physical norm

$$
\|h\|_r^2=R^{n-1}\sum_{\ell,\beta}
 [1+\ell(\ell+n-2)/R^2]^r|h_{\ell,\beta}|^2.
\tag{18.2}
$$

Here $r$ is the regularity order, and $M>0$ below is the norm budget; neither changes the physical geometry.

**Theorem 18.1 (Conditional stability at the original fixed frequency).** There are a fixed $U\Subset D$, $C>0$ and $\theta>0$ such that

$$
\|\partial_{\rm in}z\|_{L^\infty(U)}
 \le C m^{1-\theta}\|T_\mu h\|_Y^\theta,
\qquad
\|\Pi_{\le k}h\|_2\le Ce^{C'k}m^{1-\theta}\|T_\mu h\|_Y^\theta
\quad(k\ge1).
\tag{18.3}
$$

The exponent can be decreased to make both inequalities hold. Consequently, for every fixed $r>0$, $\|h\|_r\le M$ and $0<\delta=\|T_\mu h\|_Y\le M$,

$$
\|h\|_2\le C_r M[\log(eM/\delta)]^{-r}.
\tag{18.4}
$$

Zero data imply $h=0$. The estimates extend to the supported mean-zero $L^2$ closure with the stated Sobolev constraint; differences use their actual budget, at most $2M$. Constants depend on the fixed physical parameters and spectral distance, and on $r$ where indicated. Sections 19–22 prove the new germ and quantitative trace step; §23 applies the pinned downstream lemmas and proves attainment. No extra analyticity, angular cutoff or collar assumption is imposed on $h$.

## 19. Exact radial transmutation of the physical factors

**Lemma 19.1 (Volterra identity with all spectral modes retained).** Put $c=n/2$ and

$$
W_\ell(a)=\sum_{j\ge0}\frac{(-\mu a^2/4)^j}{j!(\ell+c)_j},\qquad
k_a(u)=e^{-cu}\sum_{j\ge1}
 \frac{(-\mu a^2/4)^j(1-e^{-u})^{j-1}}{j!(j-1)!}.
$$

There is an entire coefficient $B_a(u)$ in $(a^2,u)$ with a fixed real-$u$ exponential bound such that, for a sufficiently large fixed $\ell_0$,

$$
\begin{aligned}
P_\mu(a\omega,x)={}&P_0(a\omega,x)
 +\sum_{\ell\le\ell_0}(a/R)^\ell
  \left[\frac{W_\ell(a)}{W_\ell(R)}-1\right]\Pi_\ell(\omega,x)\\
&+(R^2-a^2)\int_0^\infty B_a(u)
 P_{0,>\ell_0}(e^{-u}a\omega,x)\,du.
\end{aligned}
\tag{19.1}
$$

Projection kernels use physical $dS$, and $P_{0,>\ell_0}$ removes exactly the displayed low degrees from the harmonic kernel.

*Proof.* Nonresonance makes every $W_\ell(R)$ nonzero. With $\mathcal L_\ell f=\int_0^\infty e^{-\ell u}f(u)\,du$, the beta integral gives

$$
\int_0^\infty e^{-(\ell+c)u}(1-e^{-u})^{j-1}\,du
 =\frac{(j-1)!}{(\ell+c)_j},\qquad W_\ell(a)=1+\mathcal L_\ell k_a.
$$

On real $u\ge0$ and a fixed complex $a$ compact, $|k_a(u)|\le C_0e^{-cu}$. Set $D=\sum_{p\ge1}(-1)^p k_R^{*p}$, with convolution along straight complex segments. The simplex bound $C_T^p|u|^{p-1}/(p-1)!$ on each complex disk proves normal convergence and entirety. On the real ray it gives $|D(u)|\le C_0e^{(C_0-c)u}$. For all sufficiently high $\ell$, absolute Laplace convergence and a scalar geometric series give $1+\mathcal L_\ell D=1/W_\ell(R)$.

The entire convolution identity $k_R+D+k_R*D=0$ implies

$$
k_a+D+k_a*D=(k_a-k_R)+(k_a-k_R)*D=(R^2-a^2)B_a.
$$

The difference quotient is entire in $a^2$ and bounded by $Ce^{-cu}$ on the real ray. Convolution therefore gives a fixed exponential bound for $B_a$, uniformly on that complex compact. Choose $\ell_0+1$ strictly larger than its growth exponent and large enough for the Laplace identities. Modewise inversion now gives (19.1). Absolute summation with polynomial spherical multiplicities justifies its integral at every interior point. The removed low modes give an integrable common tail majorant. This proves the identity without positivity of the Helmholtz kernel or a smallness condition on $\mu$.

## 20. A branch-safe single-factor germ including the angular faces

**Lemma 20.1 (Uniform physical blow-up).** Let $d=R-a$, $l=2R^2(1-\omega\cdot x/R)$, $\rho^2=d^2+l$, and $v=d/\rho$. On a common fixed complex $\rho$ disk and a fixed complex neighborhood of the whole real interval $0\le v\le1$,

$$
P_\mu(a\omega,x)
 =d\left[\rho^{-n}A_0(\rho,v)
          +\rho^{2-n}A_1(\rho,v)+B_1(\rho,v)\log\rho\right],
\tag{20.1}
$$

initially as an exact identity for physical real points. All amplitudes are holomorphic and uniformly bounded. The right side specifies the continuation on the logarithmic cover.

*Proof.* The harmonic denominator is $\rho^2[1-\rho v(1-v^2)/R]$, proving its asserted term. In (19.1), the finite corrections vanish at $a=R$. Split the integral at a small fixed $u_0>0$. For $u\ge u_0$ the contracted source stays in a smaller interior ball. Zonal polynomial bounds on a small complex angular neighborhood, with the strict low-mode growth margin, give a common integrable majorant. This part, the harmonic low-mode subtraction and the finite correction are holomorphic in $(d,l)$, with a factor $d$.

For the short integral put $w=R-e^{-u}(R-d)$ and $x_1=w-l/(2R)$. The exact denominator is

$$
w^2+(1-w/R)l=x_1^2+a_1^2,\qquad a_1^2=l-l^2/(4R^2).
$$

After extracting $d(2R-d)$, the integral is $\int_{x_{\rm lo}}^{x_{\rm hi}}C(d,l,x_1)(x_1^2+a_1^2)^{-n/2}\,dx_1$, where $x_{\rm lo}=d-l/(2R)$. The amplitude includes the harmonic numerator $w(2R-w)$ and the exact Jacobian $du=dw/(R-w)$. It is uniformly holomorphic and contains the factor $w=x_1+l/(2R)$, so its constant Taylor coefficient in $x_1$ is divisible by $l$. Replace the upper endpoint by a fixed small $x_*>0$ at a bounded holomorphic error; the intervening segment stays away from the denominator zero set. Choose a Taylor radius $T>2x_*$ for $C$.

For positive real $\rho$ split at $2\rho$. On the inner segment put $x_1=\rho X$. At $\rho=0$, $X$ runs from $v$ to $2$ and $X^2+1-v^2\ge1$ for every $v\in[0,1]$. Compactness gives one zero-free complex neighborhood of this entire segment family and a common holomorphic power branch. The numerator after scaling is divisible by $\rho$. The integral is thus $\rho^{2-n}$ times a bounded holomorphic amplitude, including at $v=0$ and $v=1$.

For the outer segment use $C=\sum_{m\ge0}c_m(d,l)x_1^m$, $|c_m|\le CT^{-m}$, and

$$
(x_1^2+a_1^2)^{-n/2}
 =\sum_{j\ge0}b_j a_1^{2j}x_1^{-n-2j},\qquad
|b_j|\le C(1+j)^{n/2-1}.
$$

For $p=m-n-2j+1\ne0$ integrate to $x_1^p/p$; for $p=0$ use $\log x_1$. Shrink the complex domains so $|a_1^2/\rho^2|/4\le q<1$ and $|a_1^2|/x_*^2<q$. Upper-end sums converge by $x_*/T<1$ and the latter ratio. At the lower endpoint, after extracting $\rho^{2-n}$, terms have factors

$$
c_m(\rho v,\rho^2(1-v^2))\rho^{m-1}2^{m-n+1}
 [a_1^2/(4\rho^2)]^j/p.
$$

For $m\ge1$ these sum normally by $2|\rho|/T<1$ and $q<1$. For $m=0$, $c_0=O(\rho^2)$ removes the apparent negative power. Resonances $m=n+2j-1$ give an ordinary normally convergent analytic coefficient times $\log\rho$. The constants are uniform also in the amplitude parameters. Restoring $d(2R-d)$ gives (20.1); regular $d$ terms are absorbed in $A_1$ using the nonnegative power $\rho^{n-2}$. No division by an angular sine or by $v$ occurs.

## 21. The convergent product germ on one fixed disk

**Theorem 21.1 (Exact finite-logarithm germ).** For any fixed compact real source patch in $A$ and real physical unit tangents, there exist common $s_0,C>0$ such that, with the actual geodesic $y_s$ of Theorem 11.1,

$$
K_{\mu,z}(x,y_s)=s^{3-n}\sum_{j=0}^3G_j(s)(\log s)^j,
\qquad G_j\text{ holomorphic on }|s|<s_0,\quad
\sup_{|s|<s_0}\sum_j|G_j(s)|\le Cm.
\tag{21.1}
$$

A fixed reference length inside the logarithm only changes the coefficients by a fixed triangular transformation. The leading values are

$$
\begin{aligned}
n\ge4:&\quad G_0(0)=c_n\alpha(x),\quad G_1(0)=G_2(0)=G_3(0)=0,\\
n=3:&\quad G_1(0)=-\alpha(x)/(8\pi),\quad G_2(0)=G_3(0)=0.
\end{aligned}
\tag{21.2}
$$

In dimension three $G_0(0)$ is generally a free finite part; it is neither set to zero nor needed.

*Proof.* On a fixed boundary collar separated from $K$, analytic Dirichlet regularity and $\|z\|_{L^2(B)}\le Cm$ give $z=dZ(d,t)$ with a common holomorphic radius and bound $Cm$. Use actual geodesic coordinates $q=(d,t)$ and their analytic volume Jacobian. Outside a small fixed local half-ball, both sources stay separated; the physical off-source analytic kernel bounds and global $L^2$ bound on $z$ make that integral holomorphic and bounded by $Cm$ on a fixed $s$ disk.

First consider the inner region $|q|<M_{\rm split}s$ for real $s>0$, with a fixed $M_{\rm split}$ chosen below. Put $q=sQ$. The exact physical chord differences are integral averages of the derivatives of the analytic boundary coordinate map. Their squared forms on $T$ and $T-e_1$ differ relatively from the Euclidean form by $O(s)$ on this fixed $Q$ compact. Consequently

$$
\rho_x=s|Q|H_x(s,Q),\qquad \rho_y=s|Q-e_1|H_y(s,Q),
$$

where $H_x,H_y$ have uniformly bounded holomorphic roots and logarithms and equal one at $s=0$. The relative bounds persist arbitrarily close to each source. Ratios $d/\rho_x,d/\rho_y$ remain in the common $v$ neighborhood of Lemma 20.1, apart from measure-zero endpoint definitions. Substitution of (20.1), including all three normal factors from $zP_\mu P_\mu$, gives $s^{3-n}$ times a polynomial of degree at most two in $\log s$, with holomorphic coefficient integrals. Near either endpoint a common majorant is

$$
Cm\,Q_d^3|Q|^{-n}(1+|\log|Q||)^2
$$

or its translate. Its radial integral is bounded by $Cm\int_0^\epsilon u^2(1+|\log u|)^2\,du$. Dominated holomorphic integration therefore applies on a common fixed disk.

For the outer region write $q=a\Omega$, $\tau=s/a$, with $\Omega$ in the entire closed real hemisphere. At $a=0$ the second normalized squared distance is $1-2\tau\Omega_1+\tau^2$. All its roots have modulus one, including at tangential endpoints. A smaller common $\tau$ disk supplies bounded holomorphic roots and logarithms. At $\tau=0$ both ratios $d/\rho$ equal $\Omega_d\in[0,1]$; shrink this disk and then the $a$ disk so the ratios stay in the single-factor domain for every $\Omega$. Thus the actual radial integrand, including the Jacobian, is exactly

$$
a^{2-n}\sum_{k=0}^2(\log a)^k A_k(a,\tau,\Omega),
$$

where the $A_k$ are jointly holomorphic on one polydisk, bounded by $Cm$ uniformly in all real angles. Angular dependence need only be measurable. Choose closed Cauchy radii $R_1,T_1$ inside it, then $a_0<R_1$, then $M_{\rm split}>\max\{2,1/T_1\}$. Finally choose $s_0$ small enough for the inner construction and

$$
M_{\rm split}s_0/R_1<1/2,\qquad
s_0/(a_0T_1)<1/2,\qquad M_{\rm split}s_0<a_0.
$$

These choices are fixed and noncircular. For $\nu=3-n\le0$, Taylor terms have Cauchy bound $CmR_1^{-i}T_1^{-j}$ and require

$$
s^j\int_{M_{\rm split}s}^{a_0}a^{p-1}(\log a)^k\,da,
\qquad p=\nu+i-j\in\mathbb Z.
$$

For $p\ne0$ the primitive is

$$
a^p\sum_{b=0}^k\frac{(-1)^{k-b}k!}{b!p^{k-b+1}}(\log a)^b;
$$

its coefficients are uniformly bounded since $|p|\ge1$ and $k\le2$. For $p=0$ the primitive is $(\log a)^{k+1}/(k+1)$, giving at most three logarithms. The upper-end absolute series is bounded by a fixed multiple of

$$
Cm\,a_0^\nu(a_0/R_1)^i(|s|/(a_0T_1))^j.
$$

It is holomorphic, and division by $s^\nu$ multiplies it by the analytic nonnegative power $s^{n-3}$. At the lower endpoint, after extracting $s^\nu$ and each explicit logarithmic power, the majorant is

$$
Cm\,M_{\rm split}^{\nu}
 (M_{\rm split}|s|/R_1)^i(1/(M_{\rm split}T_1))^j.
$$

This also covers every resonance $p=0$, where $j=\nu+i$ and $M_{\rm split}^p=1$. Both sums converge normally, uniformly in the hemisphere. Its finite measure permits angular integration with the same disk and bounds. These are coefficient bounds after extracting logarithms, not a false uniform bound on the full moving-endpoint primitive. Combining all pieces proves the exact identity (21.1). The local real asymptotic in pinned Theorem 11.1 identifies (21.2) by comparing the polynomial in $\log s$ as $s\downarrow0$; terms divisible by $s$ vanish even after multiplication by its fixed log powers.

## 22. From the measured caps through exactly three turns

**Proposition 22.1 (Actual conditional trace extraction).** For some fixed $U\Subset D$ and $\theta>0$, the first inequality of (18.3) holds, driven by the actual physical $Y$ norm. It also holds with $Y'=L^2(D'\times N')$ for sufficiently small fixed interior observation rectangles, after choosing $U\Subset D'$ and new fixed constants.

*Proof.* The pinned real-source argument in §15 uses $v_x=R_\mu[zP_\mu(\cdot,x)]$ and $K(x,y)=-\partial_{\nu,y}v_x(y)$. Its source near $x$ is bounded by $Cm\,d(X)^2/|X-x|^n$, which is integrable. The bound $|G_\mu|\le C_\mu G_0$ gives $\|v_x\|_{L^1}\le Cm$. On separated collars the source has analytic factorial bounds. The original Lemma 22.1 applied to $-\Delta-\mu$ yields common observation holomorphy polydisks and bound $Cm$ on each compact separated pair family. This uses local ellipticity, not positivity at $\mu$. Symmetry supplies first real derivative bounds in both variables; no complex source is needed.

Put $\delta=\|T_\mu h\|_Y$. On smaller rectangles a peak of height $b$ in $|\gamma K|$ persists on a coordinate ball of radius $cb/m$. The product real dimension is $2(n-1)$, so

$$
\delta^2\ge c b^{2n}/m^{2n-2},\qquad
\sup|K|\le Cm^{1-1/n}\delta^{1/n}.
\tag{22.1}
$$

Choose real $x_0$ in the smaller $D$ rectangle and a local unit tangent field. Take a small fixed $b_0>0$ inside the common germ disk. A compact path in $A\setminus\{x_0\}$ joins the smaller $N$ rectangle to $y_{3b_0/2}(x_0)$. Such a path exists since the spherical cap complement has dimension at least two. Shrink $U$ around $x_0$ so all paths and analytic collars stay separated from $\overline U$ and $K$. A finite cover of this path and the terminal strip $y_s(x)$, $x\in U$, $s\in I=[b_0,2b_0]$, has common radii and a uniform maximum chain length.

For completeness, the initial real-to-complex power estimate follows by interpolation. For a holomorphic $f$ bounded by $B$ on a radius-$R$ disk and by $\epsilon$ on $[-a,a]$, $a<R/20$, interpolation at $k+1$ equally spaced nodes bounds the polynomial on $|s|\le a$ by $\epsilon(2e)^k$. The Cauchy remainder is bounded by $CB[2a/(R/2-a)]^{k+1}$. Choosing $k$ a small fixed multiple of $\log(B/\epsilon)$ gives $CB^{1-\eta}\epsilon^\eta$ for fixed $\eta>0$; bounded ratios use the trivial estimate. Successive coordinate applications thicken a real rectangle. Three-circles with radii $a,2a,4a$ propagates a small-disk bound with exponent $1/2$ per step. Fixed chart changes only add finitely many steps. Applying this to the preceding path and (22.1) gives

$$
\sup_{x\in U,\ s\in I}|K(x,y_s(x))|
 \le Cm^{1-\theta_0}\delta^{\theta_0},\qquad \theta_0>0.
\tag{22.2}
$$

Hereafter fix $\sigma=3b_0/2$, with $4b_0<s_0$, and the initial real logarithm on $I$. Let $F(s)=s^{n-3}K(x,y_s)=\sum_{j=0}^3G_j(s)(\log s)^j$. Interpolation gives power smallness on a fixed disk about $\sigma$. Cover the circle $|s|=\sigma$ on its logarithmic cover by 128 equally spaced centers per turn. Use holomorphy radius $\sigma/4$, small radius $\sigma/16$, and middle radius $\sigma/8$; adjacent centers are less than $\sigma/16$ apart. The germ bounds every lifted disk by $Cm$ through three turns, since both the modulus and the lifted argument of $\log s$ stay bounded. Repeated three-circles therefore makes each returned branch power-small on one common smaller base disk, with one fixed positive exponent uniform in real $x,h$.

There are exactly four values, from the initial branch and three positive turns:

$$
F_\ell(s)=\sum_{j=0}^3G_j(s)(L(s)+2\pi i\ell)^j,
\qquad \ell=0,1,2,3.
\tag{22.3}
$$

Their Vandermonde determinant is $12(2\pi i)^6\ne0$. Its inverse is uniformly bounded on the base disk because the local initial logarithm $L$ is bounded there. Each $G_j$ is thus power-small there. Each is also single-valued and bounded by $Cm$ on $|s|<s_0$. Concentric radii $\sigma/16,5\sigma/4,3\sigma/2$ about $\sigma$ lie in that disk after $4b_0<s_0$; the middle contains zero. Three-circles propagates coefficient smallness to zero with another fixed exponent $\log(6/5)/\log24$. Equation (21.2) recovers $\alpha$ from $G_0(0)$ for $n\ge4$ and $G_1(0)$ for $n=3$, retaining the signed physical scalar $\gamma$ in the constants. The free $G_0(0)$ in $n=3$ plays no role.

All paths, radii and exponents were fixed before $h$ or $\delta$. For $Y'$ repeat the construction with its own measured rectangles; this proves its stability directly. Smallness for the larger $Y$ norm is never used to infer the stronger smaller-rectangle estimate. Zero input and zero data follow by continuity or the identity principle.

## 23. Conditional modulus, closed estimator, and matching minimax rates

*Completion of Theorem 18.1.* Apply the pinned §6 crossing and Lemma 9.3 to this actual normal trace. Their equation is $-\Delta+\kappa$, independent of $\mu$. The zero extension has surface source $+(\partial_\nu z)\delta_\Sigma$; a sufficiently small locally coercive crossing ball works for either sign of $\kappa$. The fixed three-ball chains and the all-degree extension multipliers $c(a/R)^\ell\le q_\ell(a)\le C(a/R)^\ell$ therefore apply with precisely the same hypotheses. They give the second inequality of (18.3). No new Cauchy lemma is assumed. Combining it with the original exact tail

$$
\|\Pi_{>k}h\|_2\le
 [1+(k+1)(k+n-1)/R^2]^{-r/2}\|h\|_r
$$

and taking $k\ge1$ a small fixed multiple of $\log(eM/\delta)$ proves (18.4), using $m\le M$. For $\delta=0$ let $k\to\infty$. Smooth interior approximations and subtraction of the mean times one fixed unit-integral cap bump give density in the supported mean-zero $L^2$ space. The actual separated row-kernel bound of pinned Lemma 22.2 makes $T_\mu$ bounded there, so the trace and interior estimates extend. This uses $L^2$ density only, without asserting false critical-exponent $H^r$ density.

**Corollary 23.1 (Adversarial minimax attainment and its singleton lower).** On the smooth truth class $\|h\|_r\le M$, the optimal full-kernel adversarial $L^2$ error at tolerance $\delta$ has order

$$
M[\log(CM/\delta)]^{-r}\quad\text{as }\delta/M\longrightarrow0.
\tag{23.1}
$$

The optimal worst-case randomized expected squared loss has the squared order.

*Proof.* The closed real supported mean-zero $H^r$ radius-$M$ ball is convex and compact in physical $L^2$, by Rellich compactness and weak lower semicontinuity. Its continuous squared residual has a minimizer. Injectivity makes the residual strictly convex there, so the minimizer is unique. Compactness and uniqueness make the minimizer continuous as a function of the $Y$ report, hence Borel measurable. Against a smooth truth and noise at most $\delta$, its difference has budget at most $2M$ and data norm at most $2\delta$; (18.4) gives the upper and its squared-loss version.

For the lower, use the pinned Lemma 22.3 and Theorem 22.5 at the expressly allowed singleton $J=\{\mu\}$, with exactly $T_\mu=\gamma A_\mu$, the same physical norm and smooth mean-zero cap truth. Scaling their hard sequence by $M$ gives (23.1); the published midpoint and randomized squared-loss bounds keep their original quantifiers. No sub-first-eigenvalue hypothesis or post-seed choice is introduced.

**Theorem 23.2 (Fixed-frequency Gaussian minimax squared risk).** Fix $r,M,\sigma>0$. For $N$ real individually unit-$L^2$ product readings, with independent $N(0,\sigma^2)$ errors and all frequencies exactly $\mu$, the minimax squared physical $L^2$ risk over the same smooth truth class satisfies

$$
c_{r,M,\sigma}(\log N)^{-2r}
 \le \inf_{\text{strategies},\widehat h}\sup_h
  \mathbb E_h\|\widehat h-h\|_2^2
 \le C_{r,M,\sigma}(\log N)^{-2r}
\tag{23.2}
$$

for sufficiently large $N$. The upper uses predetermined probes. The lower includes every predictable adaptive strategy and a parameter-independent private seed in the original likelihood (22.14).

*Proof.* Use fixed $D'\Subset D,N'\Subset N$ for which Proposition 22.1 directly proves stability in $Y'$. The same separate factorial estimates on slightly larger rectangles give exponential polynomial approximation of the entire data, including all high harmonics of $h$. With $d=n-1$, total-degree-$k$ coordinate polynomial spaces have product dimension

$$
p_k=\binom{k+d}{d}^{\!2}=O(k^{2n-2}),\qquad
\|(I-P_D P_N)T_\mu h\|_{Y'}\le CM e^{-ck}.
$$

Take real orthonormal bases using actual surface measures and extend them by zero to $D,N$. These are permitted individually unit-$L^2$ probes in (22.14); that bounded separated-kernel model does not require their sharp extensions to be $H^{1/2}$ traces. Allocate $q=\lfloor N/p_k\rfloor$ independent readings to each product probe and ignore leftovers. When $N\ge p_k$ the reconstructed data report has mean squared error

$$
V\le CM^2e^{-2ck}+p_k\sigma^2/q
 \le CM^2e^{-2ck}+2\sigma^2p_k^2/N.
\tag{23.3}
$$

In particular the replication variance is $p_k^2/N$. Choose $k=\lceil A\log N\rceil$ with fixed sufficiently large $A$ after feasibility holds. Then $V=O_{M,\sigma}(N^{-1}(\log N)^{4n-4})$. Use the same unique closed-ball residual estimator with the $Y'$ report. On data-error event $\|\widehat g-T_\mu h\|_{Y'}\le t=M N^{-1/4}$, its fitted difference has data norm at most $2t$ and budget $2M$, so its squared loss is at most $CM^2(\log N)^{-2r}$. Off that event, loss is at most $4M^2$ and Markov bounds its contribution by $4M^2V/t^2$, negligible compared with the asserted logarithmic rate. Before the fixed feasibility and threshold range, the zero estimator has risk at most $M^2$.

The lower is the pinned Theorem 22.6 with $J=\{\mu\}$ and Lemma 22.3 scaled to $0,Mz_k$. Its conditional entropy bound is $NC^2M^2e^{-2ck}/(2\sigma^2)$ for the original likelihood, including the unchanged parameter-independent seed. The published two-point argument with $k$ of order $\log(C_1M\sqrt N/\sigma)$ proves (23.2). Those smooth alternatives are fixed before probes, histories and private seed. This checks the scaling and model match while reusing the published lower proof.

## 24. Provenance and the precise closed boundary

The byte-preserved [five principal proof inputs](../calderon-nonzero-global-20261204/input-manifest.json), [independent terminal audit](../calderon-nonzero-global-20261204/independent/audit.txt) and [result envelope](../calderon-nonzero-global-20261204/independent/result.json) document the approved scope. The independent verdict is **APPROVE** for the complete fixed physical linearized theorem. The author's single-factor proof supplied additional endpoint and branch exposition. Its earlier Pro branch audit accepted the local construction but left quantitative extraction conditional; the subsequent explicit extraction in §22 and the terminal independent audit close that step. Pro is not represented as giving unconditional global approval. The earlier Pro condition $G_0(0)=0$ in dimension three is not imported.

The contribution is repo-derived mathematical prose. It supplies the true fixed-frequency Volterra identity, common-radius finite-log germ, actual conditional trace and matching upper rates; it reuses the pinned physical model, signed leading coefficients, Cauchy and all-mode lemmas, and singleton lower bounds. No Lean or kernel verification or literature-priority certification is claimed. Every parameter, Sobolev budget and noise scale is fixed as quantified. Uniform approach to spectral resonance or $\gamma=0$, unknown-budget adaptation, dimension two, and finite-amplitude nonlinear stability or likelihoods are outside these theorems. The exact-volume realizations remain direction-dependent tangents and are not a uniform nonlinear statistical experiment.

## 追加锚（本行以下为增补区）

## 25. One isolated eigenvalue in the original physical experiment

This append extends the fixed-frequency result of [§§18–24 at revision `d6f9ea0`](https://github.com/the-omega-institute/trureturing-source-theories/blob/d6f9ea0b4a474c4a977aac2ed6147b643321a6ec/docs/develop/theory/CALDERON_CAP_LOGARITHMIC_STABILITY.md#18-fixed-nonzero-frequency-global-cap-stability). It reuses the physical definitions and lower-bound constructions in [§§21–22 at revision `e313dc0`](https://github.com/the-omega-institute/trureturing-source-theories/blob/e313dc09898a130aa37d3db74f011945fbdade93/docs/develop/theory/CALDERON_DISJOINT_BOUNDARY_ZERO_FREQUENCY.md#22-quantitative-logarithmic-obstruction-and-adaptive-gaussian-risk-for-cap-controls). References to the original Lemmas 22.1–22.3 and Theorems 22.5–22.6 below mean that pinned preceding volume; references to §§18–24 mean this volume at `d6f9ea0`. The frequency-uniform upper concerns a filtered operator; the original raw lower requires the explicitly quantified frequency gap.

Keep $n\ge3$, $B=B_R^n$, $\Sigma=\partial B$, physical $dx,dS$, $\kappa=4\lambda_0/(n-2)$, and $\lambda_1(B)>\max\{\lambda_0,-\kappa,0\}$. The actual caps remain exactly

$$
D=\{R\omega:\omega_n>3/4\},\qquad
N=\{R\omega:\omega_n<-3/4\},\qquad
K=\{R\omega:\omega_1\ge\sqrt3/2\},\qquad A=\Sigma\setminus K.
\tag{25.1}
$$

The original fixed cutoffs satisfy $\chi_D=1$ on $D$ and $\chi_N=1$ on $N$; no extra boundary weighting is introduced. The unknown is the real boundary control $h\in\mathcal H_r(M)=\{h\in C_c^\infty(K^\circ;\mathbb R):\int_\Sigma h\,dS=0,\ \|h\|_r\le M\}$, with the physical norm (18.2), and $z=E_\kappa h$. The operator and noise remain

$$
T_\mu h=\gamma(\mu)K_{\mu,z},\quad
K_{\mu,z}(x,y)=\int_B zP_\mu(\cdot,x)P_\mu(\cdot,y)\,dx,\quad
\gamma(\mu)=\frac{4(\lambda_0-\mu)}{n-2},\quad Y=L^2(D\times N,dS_xdS_y).
\tag{25.2}
$$

These are the actual scalar derivative and, in its separately specified experiment, flux derivative at zero patch scale. Each Gaussian reading has mean $\langle T_{\mu_i}h,f_i\otimes g_i\rangle_Y$, real probes supported in the original $D,N$ with each physical $L^2$ norm at most one, and independent absolute $N(0,\sigma^2)$ noise. Frequencies and probes may be predictable functions of the preceding observations and a parameter-independent private seed.

Fix one known Dirichlet eigenvalue $\Lambda$ and its entire real eigenspace $U_\Lambda$, of dimension $q$. Choose a closed complex disk $|\mu-\Lambda|\le t_0$ containing no other eigenvalue and avoiding $0,\lambda_0$. Shrink $t_0$ below as necessary, once only. Constants may depend on this disk, eigenspace, original geometry, $\lambda_0$ and indicated Sobolev order, but are independent of $|\mu-\Lambda|$, the unknown, bandwidth, observations and private seed. Risk constants may also depend on fixed $M,\sigma$. The real measurement frequency is known. There is no uniformity across different eigenvalues.

**Lemma 25.1 (Exact physical pole and its signs).** Write $\mathsf A=-\Delta_D$, $\Pi$ for the physical $L^2(B)$ projection onto $U_\Lambda$, $t=\mu-\Lambda$, and $S_\mu=(\mathsf A-\mu)^{-1}(I-\Pi)$. For an orthonormal real basis $\phi_a$, set $\psi_a=\partial_\nu\phi_a$ with outward normal. Then

$$
(\mathsf A-\mu)^{-1}=-\Pi/t+S_\mu,\qquad
P_\mu=P_{\rm res}/t+P_\mu^{\rm reg},\qquad
P_{\rm res}(X,x)=\sum_{a=1}^q\phi_a(X)\psi_a(x).
\tag{25.3}
$$

The reduced terms are holomorphic across $t=0$. In particular,

$$
P_\mu^{\rm reg}=-\partial_{\nu,x}S_\mu
 =P_0+\mu S_\mu P_0+P_{\rm res}/\Lambda,\qquad
(\mathsf A-\mu)P_\mu^{\rm reg}=P_{\rm res}\quad\text{in }B.
\tag{25.4}
$$

*Proof.* The spectral resolvent identity gives its negative residue. Green's identity for boundary data $f$ gives $t\langle u_\mu,\phi_a\rangle=\int_\Sigma f\psi_a\,dS$, hence the positive Poisson residue. Since $\Pi P_0=-P_{\rm res}/\Lambda$, substitution into $P_\mu=P_0+\mu(\mathsf A-\mu)^{-1}P_0$ gives (25.4). Its last two terms have zero boundary trace; the full regular kernel retains the Poisson boundary identity and has zero trace only away from its source. The inward recovered trace $\alpha=\partial_{\rm in}z=-\partial_\nu z$ is distinct from the outward convention for $\psi_a$.

## 26. Uniform regular kernels, observation continuation and the diagonal germ

**Lemma 26.1 (Uniform reduced estimates on one disk).** The regular Poisson factors have the original two-order real source bounds with common constants,

$$
|P_\mu^{\rm reg}(X,x)|\le C d(X)|X-x|^{-n},\qquad
|P_\mu^{\rm reg}-P_0|(X,x)\le C d(X)|X-x|^{2-n}.
\tag{26.1}
$$

For $K_\mu^{\rm reg}(x,y)=\int_B zP_\mu^{\rm reg}(\cdot,x)P_\mu^{\rm reg}(\cdot,y)$, the separated observation bounds of §22 and exact common-disk germ of Theorem 21.1 hold uniformly through $\Lambda$, with the same signed leading coefficients (21.2).

*Proof.* For fixed $T>0$, the reduced heat identity is

$$
S_\mu=\int_0^T e^{-s(\mathsf A-\mu)}(I-\Pi)\,ds
       +S_\mu e^{-T(\mathsf A-\mu)}(I-\Pi).
\tag{26.2}
$$

On the closed complex disk the finite-time heat kernel is bounded by $CG_0$ plus a smooth finite-rank kernel bounded by $Cd(X)d(Y)$. The last term is uniformly smooth up to the boundary, with zero trace in either variable: the nonresonant spectral denominators are separated from zero and the heat factor damps high modes exponentially. The ball inequality $G_0(X,Y)\ge c d(X)d(Y)$ absorbs these smooth terms. Thus $|S_\mu(X,Y)|\le CG_0(X,Y)$. Apply (25.4), the original Green–Poisson convolution bound and $P_{\rm res}=O(d)$ to get (26.1). This argument uses positivity of the harmonic Green kernel as a bound, without assuming positivity of the near-resonant resolvent.

A second useful justification of the uniform $L^1$ operator bound keeps the projected source explicit. Set $H=(\mathsf A+a)^{-1}$ for fixed $a>0$ and choose an integer $p>n/4$. Its positive torsion integral bounds $H:L^1\to L^1$. The heat representation of $H^p$ and $\|e^{-s\mathsf A}\|_{1\to2}\le Cs^{-n/4}$ near zero give $H^p:L^1\to L^2$; the integrand is $O(s^{p-1-n/4})$. The exact finite geometric identity is

$$
S_\mu=\sum_{j=0}^{p-1}(\mu+a)^jH^{j+1}(I-\Pi)
       +(\mu+a)^pS_\mu H^p(I-\Pi).
\tag{26.3}
$$

The finite smooth projection is bounded on $L^1$. The last term factors uniformly through $L^2$, so (26.3), first on $L^1\cap L^2$ and then by density, bounds $S_\mu:L^1\to L^1$ including $\mu=\Lambda$.

For real $x\in A$ put $f_x=zP_\mu^{\rm reg}(\cdot,x)$ and $v_x=S_\mu f_x$. Near $x$, $z=O(\|h\|_2d)$, so $|f_x|\le C\|h\|_2d^2/|X-x|^n$, an integrable majorant. Away from $x$ the original extension bound applies. Consequently $\|f_x\|_1+\|v_x\|_1\le C\|h\|_2$, and

$$
(\mathsf A-\mu)v_x=f_x-\Pi f_x,\quad v_x|_\Sigma=0,\qquad
K_\mu^{\rm reg}(x,y)=-\partial_{\nu,y}v_x(y).
\tag{26.4}
$$

On separated analytic collars the factors and the inhomogeneous term in (25.4) have uniform factorial bounds. Each coefficient of $\Pi f_x$ is bounded by $\|f_x\|_1\|\phi_a\|_\infty$. The inhomogeneous analytic Dirichlet estimate of the original Lemma 22.1 therefore supplies common observation polydisks with bound $C\|h\|_2$. Truncation at the real source, the $L^1$ estimate and local regularity justify the trace identity in (26.4). Symmetry gives the estimates in the other observation variable.

For the diagonal germ use the exact radial construction of §§19–21. On this compact frequency disk choose one common exponential-growth bound for the Volterra coefficients and one high-degree cutoff with a strict growth margin. The same high-mode Laplace series then converges normally on a common angular domain and has no vanishing denominator. All resonant degrees are among finitely many low modes. Their radial Sturm–Liouville zeros are simple in $\mu$; subtracting (25.3) leaves bounded holomorphic low-mode corrections whose boundary trace relative to $P_0$ is zero. Analytic division by a boundary defining function is uniform on smaller fixed domains. The branch-safe endpoint domains in Lemma 20.1 and the two-scale majorants in Theorem 21.1 are unchanged. Thus, on one fixed disk,

$$
K_\mu^{\rm reg}(x,y_s)=s^{3-n}\sum_{j=0}^3G_{\mu,j}(s)(\log s)^j,
\qquad \sup_{|s|<s_0}\sum_j|G_{\mu,j}(s)|\le C\|h\|_2.
\tag{26.5}
$$

Its leading harmonic factor is unchanged: for $n\ge4$, $G_{\mu,0}(0)=c_n\alpha(x)$ and the other leading values vanish; for $n=3$, $G_{\mu,1}(0)=-\alpha(x)/(8\pi)$, $G_{\mu,2}(0)=G_{\mu,3}(0)=0$, while $G_{\mu,0}(0)$ is free. Normal convergence and the logarithmic cover supply this continuation, without rotating an unproved real-volume integral contour.

## 27. Exact filtering and survival of the signed trace

**Proposition 27.1 (Unknown-independent physical filters).** There are fixed bounded real projections $Q_D,Q_N$ on the original measured variables, and fixed recovery and observation rectangles $U\Subset D$, $N_0\Subset N$, such that

$$
\Psi_\mu=(Q_D\otimes Q_N)K_{\mu,z}
        =(Q_D\otimes Q_N)K_\mu^{\rm reg},\qquad
F_\mu h=\gamma(\mu)\Psi_\mu|_{U\times N_0}
\tag{27.1}
$$

extend through $\mu=\Lambda$. Every pole-containing term is killed exactly, and for uniform $C,\theta>0$,

$$
\|\alpha\|_{L^\infty(U)}
 \le C\|h\|_2^{1-\theta}\|F_\mu h\|_{L^2(U\times N_0)}^\theta.
\tag{27.2}
$$

*Proof.* Choose $D_1\Subset D$ disjoint from $U$, and $N_1\Subset N$. The $\psi_a$ restricted to either patch are linearly independent: a combination of the eigenfunctions with both zero Dirichlet and zero Neumann data on an open patch vanishes by boundary uniqueness. Invert the physical Gram matrices to obtain fixed real duals $d_a,n_a$, supported in those patches, with $\int d_a\psi_b=\int n_a\psi_b=\delta_{ab}$. Define

$$
Q_D f=f-\sum_a\psi_a\int_D d_af\,dS,\qquad
Q_N g=g-\sum_a\psi_a\int_N n_ag\,dS.
\tag{27.3}
$$

They annihilate every $\psi_a$ and need not be orthogonal. Expansion of (25.3) in the two physical factors gives a double-pole term with a $\psi$ in each measured variable and two cross terms each with a $\psi$ in one variable. Equation (27.1) follows for every actual $h$, without estimating or subtracting any unknown-dependent coefficient.

Expanding the right side of (27.1) adds to $K_\mu^{\rm reg}$ only terms of the form $-\psi_a(x)A_a(y)$, $-\psi_b(y)B_b(x)$ and $\psi_a(x)\psi_b(y)C_{ab}$, where $A_a$ integrates the regular kernel over $D_1$, $B_b$ over $N_1$, and $C_{ab}$ over $D_1\times N_1$, against the duals. Near $U\times U$ these terms are jointly holomorphic and bounded by $C\|h\|_2$, by separation and the fixed finite $L^1$ norms of the duals. In the geodesic germ they contribute an ordinary holomorphic $H(s)$. For $n\ge4$, $s^{n-3}H(s)$ has zero value at zero; for $n=3$ it changes only the free finite part. The signed leading trace coefficients in (26.5) survive.

Choose $D_1$ to be a sufficiently small coordinate ball and fix a path from $N_0$ to a positive-separation point near a chosen $x_0\in U$, avoiding $K,D_1,x_0$. Such a path exists since $n-1\ge2$; one may fix the path first and place $D_1$ in a remaining part of $D$. Shrink $U$ so a common finite chain of analytic tubes stays separated for every real source in $U$. The path need not avoid $N_1$: integration there has already been performed and its moving-variable dependence is only through $\psi_b(y)$. All local diagonal loops remain separated from both integration patches.

Use the measured norm on $U\times N_0$ directly. The uniform real derivative bounds give the initial $L^2$-to-sup power $1/n$ in product dimension $2(n-1)$, as in (22.1). The fixed interpolation and observation chain, then the base branch plus exactly three turns of §22, give four power-small values with Vandermonde determinant $12(2\pi i)^6$. Its bounded inverse and fixed propagation of the single-valued coefficients to zero recover (27.2). Division by $\gamma(\mu)$ costs a fixed constant because it stays bounded away from zero on the disk. No path, radius, exponent or dual depends on the data.

## 28. Uniform upper reconstruction and actual finite probes

**Theorem 28.1 (Upper through the isolated eigenvalue in the filtered model).** For every fixed $r>0$, all $h\in\mathcal H_r(M)$, and $0<\delta_f=\|F_\mu h\|_2\le M$,

$$
\|h\|_2\le C_r M[\log(eM/\delta_f)]^{-r}.
\tag{28.1}
$$

The constants are uniform on the fixed real frequency interval including the filtered value at $\Lambda$. Zero filtered data imply $h=0$. The supported mean-zero $L^2$ closure and the closed physical $H^r$ class obey the same estimate, with actual difference budget at most $2M$. Bounded filtering gives a uniform deterministic upper for the original raw full-kernel data at every nonresonant frequency in the interval. At fixed $r,M,\sigma>0$, original finite physical probes attain the uniform squared-risk upper $C_{r,M,\sigma}(\log N)^{-2r}$ for $N$ readings at any one such known nonresonant frequency.

*Proof.* The pinned Cauchy crossing, fixed three-ball chains and all-degree radial estimate in §§6–7, Lemma 9.3 and §23 use only $L_\kappa z=0$. They are independent of the observation frequency. Applied to (27.2), they give $\|\Pi_{\le k}h\|_2\le Ce^{C'k}\|h\|_2^{1-\theta}\delta_f^\theta$. Combine with the exact spectral tail in §23 and choose $k$ a sufficiently small positive multiple of $\log(eM/\delta_f)$, using $k\ge1$ and the trivial bound for bounded ratios. The same supported mean-zero $L^2$ density argument applies; the regular row bounds below give continuity. For a noisy full raw kernel, restriction after $Q_D\otimes Q_N$ multiplies its error by at most a fixed constant, so residual fitting gives the original-data upper with (28.1).

The Gaussian implementation preserves the original absolute noise model. The real transposes are

$$
Q_D^*f=f-\sum_a d_a\int_D\psi_af\,dS,\qquad
Q_N^*g=g-\sum_a n_a\int_N\psi_ag\,dS.
\tag{28.2}
$$

They stay supported in the original caps. Let $B_D=\max(1,\|Q_D^*\|)$ and $B_N=\max(1,\|Q_N^*\|)$. Extend the real orthonormal physical polynomial bases on $U,N_0$ by zero. Query $(Q_D^*f_i)/B_D$ and $(Q_N^*g_j)/B_N$, each with norm at most one. Multiplying the reading by $B_DB_N$ gives exactly the corresponding coefficient of $F_\mu h$, with variance $(B_DB_N)^2\sigma^2$. Cancellation occurs in each physical mean before noise is added; no divergent noisy term is measured separately.

Uniform separate analyticity gives a product-polynomial projection $\mathcal P_k$ with dimension $p_k=O(k^{2n-2})$ and tail $\|(I-\mathcal P_k)F_\mu h\|_2\le CM e^{-ck}$. With $\lfloor N/p_k\rfloor$ repeats per coefficient, the averaged noise satisfies $\mathbb E\|\xi_k\|_2^2\le C\sigma^2p_k^2/N$ when feasible. Use the projected measurable fit: in a countable dense sequence of the compact closed supported mean-zero radius-$M$ class, take the first residual within $N^{-1}$ of the countable infimum. Continuity supplies existence and the countable construction supplies measurability. Both approximation tails are retained:

$$
\|F_\mu(\widehat h-h)\|_2
 \le 2\|\xi_k\|_2+N^{-1}+2CM e^{-ck}.
\tag{28.3}
$$

For $k=\lceil C_0\log N\rceil$ with fixed sufficiently large $C_0$, its expected square is $O(N^{-1}\operatorname{polylog}N)$ uniformly in $\mu$. Apply (28.1) at difference budget $2M$ on the event that (28.3) is at most $MN^{-1/4}$; on the complement use Markov and loss at most $4M^2$. This proves the asserted squared-risk upper. A zero estimate handles the common finite infeasibility range. The regular filtered model has the same proof at $\Lambda$; that extension does not define an unrestricted resonant raw Dirichlet experiment.

## 29. Uniform control rows and exact finite hard-space constraints

**Lemma 29.1 (Common analytic rows and constrained smooth alternatives).** For every fixed $r>0$ there is one real sequence $h_k\in C_c^\infty(K^\circ)$, chosen before all probes, frequencies, histories and private seeds, such that

$$
\int_\Sigma h_k\,dS=0,\qquad \|h_k\|_r\le1,\qquad
\|h_k\|_2=b_r k^{-r},\qquad
L_{ab}(h_k)=0\quad(1\le a\le b\le q),
\tag{29.1}
$$

where $L_{ab}(h)=\int_B(E_\kappa h)\phi_a\phi_b\,dx$. Uniformly through $\Lambda$, the regular-product and the two residue–regular cross kernels applied to $h_k$ have $Y$ norm at most $Ce^{-ck}$. The full filtered kernel $\widetilde F_\mu h=\gamma(\mu)(Q_D\otimes Q_N)K_\mu^{\rm reg}[h]$ on $D\times N$ has the same bound.

*Proof.* Work on a fixed sufficiently small closed coordinate cube inside $K^\circ$, separated from the whole original measured caps. For the product of two regular factors, (26.1) gives a uniform $L^1(B)$ bound: near either measured source the other factor vanishes linearly. On the control collar both factors have common analytic bounds and zero off-source Dirichlet data, with the analytic inhomogeneity in (25.4) retained. A cross product replaces one factor by a smooth zero-Dirichlet eigenfunction and improves the source integrability. The original Lemma 22.2 applies to each family using the fixed inverse $L_{\kappa,D}^{-1}$, its positive Green/torsion bound, and the inhomogeneous analytic estimate of original Lemma 22.1. Their physical control rows are $-\partial_\nu L_{\kappa,D}^{-1}$ of these products. They have common factorial bounds and degree-less-than-$k$ Taylor remainders $Ce^{-ck}$ on one smaller cube, uniformly for all real frequencies and $(x,y)\in\overline D\times\overline N$. The same statement holds for the scaled product $(tP_\mu)^2$, although the cross-product estimate will be sharper.

Use the original disjoint real bump span $\mathcal B_k$ on that cube, with dimension $(Lk)^{n-1}$. Impose the physical coordinate moments $\int h\theta^\alpha\,dS=0$, $|\alpha|<k$, and all $q(q+1)/2$ exact functionals $L_{ab}$. Choose the fixed grid factor $L$ sufficiently large that

$$
(Lk)^{n-1}>\binom{k+n-2}{n-1}+q(q+1)/2\qquad(k\ge1).
\tag{29.2}
$$

The common kernel contains a nonzero real vector. Normalize it to physical $L^2$ norm one. The constant moment gives exact boundary mean zero, including chart density. The original integer Sobolev estimate holds for every coefficient vector in the bump span, so restriction to this subspace preserves it. Interpolation gives the same $C_rk^r$ bound for every real $r>0$. Rescaling by $(C_rk^r)^{-1}$ proves (29.1), with a fixed changed $b_r>0$ if necessary. Pairing the common moment constraints with each row's Taylor polynomial leaves only its exponential remainder. Bounded filtering and bounded $\gamma$ preserve that estimate.

Choose these representatives once from the common kernels, using only the known geometry, eigenspace and index. This constructs a common sequence inside the original hard spaces; it does not assert that an arbitrary previously chosen representative already satisfied $L_{ab}=0$. Smoothness, support and exact mean zero preserve the original Proposition 22.4 exact-volume tangent realization, whose amplitude remains direction-dependent.

## 30. Matching lower bounds in the filtered-information experiment

**Theorem 30.1 (Uniform filtered minimax exponents).** The full filtered kernel $\widetilde F_\mu$ has adversarial physical $L^2$ minimax error of order $M[\log(CM/\delta)]^{-r}$ as $\delta/M\to0$, uniformly for real $|\mu-\Lambda|\le t_0$. For fixed $r,M,\sigma>0$, its finite product-reading experiment has optimal squared risk of order $(\log N)^{-2r}$ uniformly on this interval, even with predictable frequencies and private randomization. The reading convention is the actual bounded transposed-probe implementation (28.2), with unscaled noise variance $\sigma^2$ before the fixed rescaling. This theorem restricts information to the filtered kernel.

*Proof.* Use the same alternatives $0,Mh_k$ from Lemma 29.1. Their full filtered separation is at most $CM e^{-ck}$ uniformly on the interval. The common-midpoint and randomized squared-loss proofs of original Theorem 22.5 give the deterministic lower and its squared version. The conditional Gaussian chain of original Theorem 22.6 applies to any unit product probes in the filtered coordinates, implemented by their fixed bounded transposes and the constants $B_D,B_N$; the physical mean separation is at most $CM e^{-ck}$, and the actual noise is still $N(0,\sigma^2)$. Choose $k$ of order $\log(CM\sqrt N/\sigma)$ before the private seed. This gives the lower $c_rM^2k^{-2r}$. The upper in Theorem 28.1 uses the same admissible physical probes and noise, and needs only the smaller rectangle restriction of this full filtered kernel. A lower for this restricted-information experiment does not imply a lower for arbitrary original raw readings. At $\Lambda$ the experiment means the regular filtered extension.

## 31. Original raw frequency-gap lower with amplification exponent one

**Theorem 31.1 (Quantitative lower for arbitrary predictable raw strategies).** Let $J_N$ be any known nonempty subset of the fixed real isolated punctured interval, with $|\mu-\Lambda|\ge\omega_N>0$ for every $\mu\in J_N$. In the original raw experiment (25.2), allow all normalized real cap probes and all predictable choices of frequencies in $J_N$. There are fixed $C_1,c,c_r>0$ such that

$$
k_N=\max\!\left\{1,\left\lceil c^{-1}\log\!\left(
 \frac{C_1M\omega_N^{-1}\sqrt N}{\sigma}\right)\right\rceil\right\},
\qquad
\inf_{\text{strategies},\widehat h}\sup_{h\in\mathcal H_r(M)}
 \mathbb E_h\|\widehat h-h\|_2^2\ge c_rM^2k_N^{-2r}.
\tag{31.1}
$$

The amplification factor inside the logarithm has exponent one. The constants are independent of $J_N,\omega_N,N,M,\sigma$ with $r$ fixed and the physical parameters fixed as above.

*Proof.* The exact double-pole coefficient is

$$
K_{{\rm res},{\rm res}}[h](x,y)
 =\sum_{a,b}\psi_a(x)\psi_b(y)L_{ab}(h).
\tag{31.2}
$$

For the sequence (29.1) this vanishes identically. Its actual unscaled raw data are exactly

$$
\begin{aligned}
K_\mu[h_k]&=t^{-1}\bigl(K_{{\rm res},{\rm reg},\mu}[h_k]
                   +K_{{\rm reg},{\rm res},\mu}[h_k]\bigr)
                   +K_{{\rm reg},{\rm reg},\mu}[h_k],\\
\|T_\mu h_k\|_Y&\le C|t|^{-1}e^{-ck},\qquad 0<|t|\le t_0.
\end{aligned}
\tag{31.3}
$$

The regular term is absorbed by a fixed constant depending on $t_0$. The physical multiplier is retained. Without the finite constraints the scaled-product row argument would give $|t|^{-2}$; (31.2) eliminates that entire channel exactly, including multiple eigenspaces.

Choose $0,Mh_{k_N}$ before the strategy seed or any history. At each common transcript argument, a predictable strategy selects the same frequency and probes in the two conditional densities. Equation (31.3) bounds their conditional mean difference by $CM\omega_N^{-1}e^{-ck_N}$. Including the seed with its identical parameter-independent law, the exact Gaussian entropy chain gives

$$
D_{\rm KL}(P_{Mh_{k_N}}\|P_0)
 \le\frac{NC^2M^2\omega_N^{-2}e^{-2ck_N}}{2\sigma^2}
 \le\frac18
\tag{31.4}
$$

for sufficiently large fixed $C_1$, also when the maximum in (31.1) selects one. Pinsker and the original nearest-alternative testing argument give (31.1) using $\|Mh_{k_N}\|_2=b_rMk_N^{-r}$. Equality of the random history laws is not assumed. The alternatives depend on the known experiment sizes and gap, and are common to every admissible strategy; no post-seed nullspace is selected. The scaled kernels are proof devices and do not rescale the actual Gaussian noise.

**Corollary 31.2 (Original deterministic gap modulus).** For any nonempty allowed frequency set $J$ with $0<\omega\le|\mu-\Lambda|\le t_0$, give the full raw kernels the norm $\sup_{\mu\in J}\|\cdot\|_Y$. At adversarial tolerance $\delta>0$, the minimax physical $L^2$ error is at least $c_rMk_\delta^{-r}$, where

$$
k_\delta=\max\!\left\{1,\left\lceil c^{-1}\log\!\left(
             \frac{C_1M}{\omega\delta}\right)\right\rceil\right\}.
\tag{31.5}
$$

Randomized expected squared loss is at least $c_rM^2k_\delta^{-2r}$.

*Proof.* Equation (31.3) makes the data of $0,Mh_{k_\delta}$ uniformly within $2\delta$ after enlarging $C_1$. Their common midpoint is an admissible report for both truths. The triangle inequality and the identical-report squared-loss argument of original Theorem 22.5 give the claims, even if the reconstruction uses the whole allowed frequency family.

## 32. Ground-mode identity and matching original raw polynomial-gap rates

**Proposition 32.1 (Ground double pole vanishes for every actual mean-zero control).** If $\Lambda=\lambda_1(B)$, then $\int_B(E_\kappa h)\phi_1^2\,dx=0$ for every actual smooth boundary control with $\int_\Sigma h\,dS=0$. Thus the raw double pole vanishes on the entire physical mean-zero class, without the additional hard-space constraints.

*Proof.* Let $\mathcal R$ be Haar averaging over $SO(n)$ in the ball and on its boundary. Rotation invariance of $L_\kappa$, the ball and boundary restriction gives $L_\kappa(\mathcal Rz)=0$ and boundary trace $\mathcal Rh=0$, since the sphere is one rotation orbit. The strict gap $\lambda_1+\kappa>0$ gives Dirichlet uniqueness, hence $\mathcal Rz=0$ throughout the ball. In particular the angular mean of $z$ vanishes separately on every concentric sphere. Simplicity and rotational invariance make the positive ground eigenfunction radial, so

$$
\int_B z\phi_1^2\,dx=\int_B(\mathcal Rz)\phi_1^2\,dx=0.
\tag{32.1}
$$

This uses the actual boundary mean and its homogeneous PDE extension; a global volume mean alone would not establish (32.1). Averaging is an auxiliary identity and is not required to preserve the support cap. At higher eigenvalues Lemma 29.1 kills the finite channel only on the chosen hard sequence.

**Corollary 32.2 (Matching raw rates for polynomial separation).** Fix $r,M,\sigma>0$ and $A_0\ge0$. For any nonempty allowed menus as in Theorem 31.1 with $\omega_N\ge N^{-A_0}$, the optimal original raw squared risk satisfies, for sufficiently large $N$,

$$
c_{r,M,\sigma,A_0}(\log N)^{-2r}
 \le\inf_{\text{strategies},\widehat h}\sup_{h\in\mathcal H_r(M)}
       \mathbb E_h\|\widehat h-h\|_2^2
 \le C_{r,M,\sigma}(\log N)^{-2r}.
\tag{32.2}
$$

For deterministic tolerance $\delta/M\to0$, the analogous condition $\omega\ge c_0(\delta/M)^{A_0}$ gives matching original raw $L^2$ error of order $M[\log(CM/\delta)]^{-r}$ and squared randomized order.

*Proof.* The gap condition in (31.1) gives $k_N\le C_{M,\sigma,A_0}\log N$ and therefore its displayed lower. Choose one permitted known frequency and use the transposed physical probes of Theorem 28.1 for the upper; their constants are independent of that choice and gap. The full original raw lower permits every such strategy and every other predictable raw probe. The deterministic comparison follows in the same way from (31.5) and bounded filtering of a raw report. Both sides retain exactly the original truth class, measures, caps, multiplier and absolute noise, with hard truths confined to a smaller cube only for the lower proof.

For faster gap shrinkage (31.1) and (31.5) remain quantitative lower bounds, but do not establish a matching rate independent of the gap. A gap-free uniform raw rate for unrestricted arbitrarily close approach to $\Lambda$ remains outstanding; the remaining single-pole information cannot be discarded in that experiment. No unrestricted raw Dirichlet measurement is defined here exactly at resonance.

## 33. Sources, independent scope and remaining boundary

The [three byte-preserved proof inputs and their hashes](../calderon-isolated-resonance-20261204/input-manifest.json) supply this append. The [upper audit](../calderon-isolated-resonance-20261204/upper-review/audit.txt) and [terminal result](../calderon-isolated-resonance-20261204/upper-review/result.json) approve the uniform physical filtered upper. The [lower audit](../calderon-isolated-resonance-20261204/lower-review/audit.txt) and [terminal result](../calderon-isolated-resonance-20261204/lower-review/result.json) approve the supplements, including the finite exact constraints, amplification exponent one, and the rotation-plus-Dirichlet-uniqueness resolution of ground-mode cancellation. The inputs' earlier review-pending sentences describe their drafting time; these linked terminal reviews give the subsequent verdicts. The lower supplement sharpens the earlier unconstrained $\omega^{-2}$ bound to $\omega^{-1}$. Neither audit is represented as proving the unrestricted gap-free raw rate.

This is repo-derived mathematical prose using the pinned original physical model, analytic elliptic inputs, Cauchy transfer, bump spaces and conditional likelihood argument. It claims no new Lean or kernel certification and no literature-priority determination. The original exact-volume constructions remain direction-dependent tangents. Unknown frequency, uniformity across eigenspaces or changing geometry, unknown-budget adaptation, dimension two, vanishing physical multiplier, finite-amplitude nonlinear stability and nonlinear likelihoods are outside the claims. All preceding manuscript bytes and atom identities are retained; this append supplies the newly quantified resonance statements without changing the historical fixed-frequency scope of §§18–24.

## 追加锚（本行以下为增补区）

## 34. Ground resonance with unrestricted raw frequency choices

This append closes the ground-only, gap-free raw statistical question left open after §32. It uses the same physical tangent response, caps, surface measures and absolute Gaussian noise; the allowed frequency menu is now the whole punctured neighborhood of the first Dirichlet eigenvalue. The isolated-eigenvalue regular-resolvent and row estimates used below are pinned to [Theory #410, §§25–29](https://github.com/the-omega-institute/trureturing-source-theories/blob/9993323060de3dbe5dee8d78166f345db69366f9/docs/develop/theory/CALDERON_CAP_LOGARITHMIC_STABILITY.md#25-one-isolated-eigenvalue-in-the-original-physical-experiment). No assertion about general higher resonances is made here.

Put $d=n-1$, $B=B_R^n$, $\Sigma=\partial B$, and fix precisely the original admissible instance

$$
\begin{gathered}
n\ge3,\quad R>0,\quad \lambda_0\ne0,\quad
\Lambda_R=\lambda_1(B)>\max\{\lambda_0,-4\lambda_0/(n-2),0\},\qquad
\kappa=4\lambda_0/(n-2),\\
D=\{R\omega:\omega_n>3/4\},\quad
O=N=\{R\omega:\omega_n<-3/4\},\quad
K=\{R\omega:\omega_1\ge\sqrt3/2\},\quad A=\Sigma\setminus K.
\tag{34.1}
\end{gathered}
$$

Thus either $-(n-2)\Lambda_R/4<\lambda_0<0$ or $0<\lambda_0<\Lambda_R$. The control cap is fixed and proper; $A$ is connected. Let $X$ be the closed real subspace of physical $L^2(\Sigma,dS)$ consisting of functions supported in $K$ with integral zero. The physical spectral norm and original smooth truth class are

$$
\|h\|_r^2=\sum_{\ell,j}[1+\ell(\ell+n-2)/R^2]^r
             |\langle h,Y^R_{\ell j}\rangle_{L^2(dS)}|^2,
\qquad
\mathcal H_r(M)=\{h\in C_c^\infty(K^\circ;\mathbb R):\int_\Sigma h\,dS=0,\ \|h\|_r\le M\},
\tag{34.2}
$$

where the $Y^R_{\ell j}$ form a real physical orthonormal harmonic basis. The upper will also hold on $X\cap\{\|h\|_r\le M\}$.

Choose a fixed $t_0>0$ so the closed frequency disk about $\Lambda_R$ contains no other Dirichlet eigenvalue and no $\lambda_0$. At query $i$ the experiment permits any real $0<|\mu_i-\Lambda_R|<t_0$ and any real factors $f_i,g_i$ supported respectively in $D,O$, each with physical $L^2$ norm at most one. Unit normalization is possible for every nonzero factor. Its actual return is

$$
\begin{aligned}
Y_i&=\langle T_{\mu_i}h,f_i\otimes g_i\rangle_{L^2(D\times O,dS\,dS)}+\sigma\xi_i,
 &\xi_i&\stackrel{\rm iid}{\sim}N(0,1),\\
T_\mu h&=\gamma(\mu)K_\mu[h],\qquad \gamma(\mu)=\frac4{n-2}(\lambda_0-\mu),
 &K_\mu[h](x,y)&=\int_B(E_\kappa h)(Z)P_\mu(Z,x)P_\mu(Z,y)\,dZ.
\tag{34.3}
\end{aligned}
$$

Here $E_\kappa h$ solves $(-\Delta+\kappa)z=0$, $z|_\Sigma=h$, and $P_\mu$ is boundary-trace-normalized relative to physical $dS$. This is the scalar outward unit-normal tangent experiment, or separately the flux-density experiment under its original convention: at the zero patch scale both measured conformal traces are one, and their derivatives give (34.3). The massive Green identity and original conformal factors in §§1,9 are retained. No frequency-dependent noise normalization is imposed. Frequencies and factors may be measurable functions of past readings and of a parameter-independent private seed.

**Theorem 34.1 (Sharp raw ground-resonance minimax risk).** For every fixed instance (34.1) and fixed $r,M,\sigma>0$, there are $c,C,m_0>0$ such that for $m\ge m_0$,

$$
cM^2m^{-2r/(n-1)}\ \le\
\inf_{\mathcal A_m,\widehat h}\ \sup_{h\in\mathcal H_r(M)}
   \mathbb E_h\|\widehat h-h\|_{L^2(dS)}^2
\ \le\ CM^2m^{-2r/(n-1)}.
\tag{34.4}
$$

The infimum allows every predictable strategy in (34.3), including private randomization. The upper uses a deterministic design, one common permissible frequency $\mu_m$ for all its readings, and at most two normalized real product probes per recovered harmonic coefficient. All constants and $\mu_m$ may depend on the known fixed instance and budgets. There is no assertion uniform in varying dimension, spectral gap, geometry or $M/\sigma$. Sections 35–42 prove the theorem. No raw query at $\mu=\Lambda_R$ is defined.

The radius reduction used only in the injectivity proof is harmless but has definite physical factors. Under $Z=R\zeta$, set $\bar\mu=R^2\mu$, $\bar\kappa=R^2\kappa$, $\bar\lambda_0=R^2\lambda_0$ and $\bar h(\omega)=R^{d/2}h(R\omega)$, with the same unitary boundary transform for $f,g$. Then

$$
P^R_\mu(R\zeta,R\omega)=R^{1-n}P^1_{\bar\mu}(\zeta,\omega),\qquad
\langle T^R_\mu h,f\otimes g\rangle
 =R^{-(n+1)/2}\langle T^1_{\bar\mu}\bar h,\bar f\otimes\bar g\rangle.
\tag{34.5}
$$

The loss is unchanged by the unitary map and the Sobolev norms are equivalent for fixed $R$. If readings are expressed in unit-ball coordinates, their variance changes only by the fixed radius factor $R^{n+1}$. In the statistical proof below all queries and noise remain physical as in (34.3).

## 35. Physical simple residue and its operator-norm limit

**Lemma 35.1 (Ground residue on the whole physical control space).** Let $\phi>0$ be the real $L^2(B)$-unit ground eigenfunction and $\psi=\partial_\nu\phi$ its constant nonzero boundary derivative. There is a bounded map $a:X\to L^2(\Sigma)$, analytic in the observation variable off $K$, such that, for $t=\mu-\Lambda_R$,

$$
\begin{gathered}
Bh(x,y)=\psi\,[a_h(x)+a_h(y)],\qquad
a_h=-\partial_\nu R^Q_{\Lambda_R}[(E_\kappa h)\phi],\\
\|tT_{\Lambda_R+t}-\gamma(\Lambda_R)B\|_{X\to L^2(D\times O)}\le C|t|.
\tag{35.1}
\end{gathered}
$$

The same holds on any fixed nonempty smaller observation patches. The mean-zero extension has zero angular average on every concentric sphere and the entire double residue vanishes.

*Proof.* With $\mathsf A=-\Delta_D$, $\Pi=\phi\otimes\phi$ and $Q=I-\Pi$, the exact resolvent and Poisson identities are

$$
(\mathsf A-\mu)^{-1}=-\Pi/t+R^Q_\mu,\qquad
P_\mu(Z,y)=\phi(Z)\psi(y)/t+P^{\rm reg}_\mu(Z,y),\qquad
R^Q_\mu=(\mathsf A|_Q-\mu)^{-1}Q.
\tag{35.2}
$$

The sign follows from $P_\mu=-\partial_{\nu,y}G_\mu$ and $\Lambda_R-\mu=-t$. The spectral gap bounds $R^Q_\mu:L^2(B)\to L^2(B)$ on the closed disk. The Dirichlet elliptic estimate gives a uniform bound into $H^2(B)\cap H^1_0(B)$. The resolvent identity
$R^Q_\mu-R^Q_{\Lambda_R}=tR^Q_\mu R^Q_{\Lambda_R}$, with the first factor estimated in that output norm, proves analyticity there and a Lipschitz bound. The normal trace is bounded $H^2(B)\to H^{1/2}(\Sigma)\to L^2(\Sigma)$.

The coercivity gap $\Lambda_R+\kappa>0$ similarly bounds the zero-Dirichlet inverse of $-\Delta+\kappa$ into $H^2$. Its normal trace and Green duality define the bounded transposition extension $E_\kappa:L^2(\Sigma)\to L^2(B)$. For smooth data this is the usual extension, so by density it is the same operator on $X$. Consequently

$$
a_h(\mu)=-\partial_\nu R^Q_\mu[(E_\kappa h)\phi],\qquad
\|a_h(\mu)-a_h(\Lambda_R)\|_{L^2(\Sigma)}\le C|t|\|h\|_2.
\tag{35.3}
$$

Green's identity identifies this trace with $\int_B(E_\kappa h)\phi P^{\rm reg}_\mu(\cdot,y)$. This identity extends from smooth data by the displayed trace bounds. On every boundary collar disjoint from $K$, $z=E_\kappa h$ has zero boundary trace and is analytic. The equation for $R^Q_\mu[z\phi]$ is $(-\Delta-\mu)v=Q(z\phi)$, with zero trace. Both $z\phi$ and its finite removed projection are analytic on that collar. Analytic Dirichlet boundary regularity therefore proves the claimed observation analyticity of $a_h$ there, with the projected inhomogeneity included.

Full $SO(n)$ averaging commutes with the coercive extension and gives boundary value zero, since $\int h\,dS=0$. Dirichlet uniqueness gives $\mathcal Rz=0$. Radiality of $\phi$ implies $\int_B z\phi^2=0$, exactly as in Proposition 32.1. Expanding (35.2) in the actual kernel now gives

$$
K_\mu[h](x,y)
 =t^{-1}\psi[a_h(\mu)(x)+a_h(\mu)(y)]+C_\mu[h](x,y),\qquad
C_\mu[h]=\int_BzP^{\rm reg}_\mu(\cdot,x)P^{\rm reg}_\mu(\cdot,y).
\tag{35.4}
$$

For completeness the physical norm bound on the last term follows directly from the accepted uniform estimates of Lemma 26.1 and Lemma 29.1. Near a measured source $x$, separation gives $|z(Z)|\le C\|h\|_2d(Z)$, $|P^{\rm reg}_\mu(Z,x)|\le Cd(Z)|Z-x|^{-n}$ (a smooth $O(d)$ addition is absorbed), and the other factor is $O(d(Z))$. Their product is bounded by $C\|h\|_2d(Z)^3/|Z-x|^n$. Its local volume integral is bounded by a constant times $\int_0^\epsilon \rho^2d\rho$ in every dimension. The same holds near $y$; off these collars the volume $L^2$ bound for $z$ suffices. The disk constants are uniform by the reduced resolvent estimate in #410, so $\|C_\mu\|_{X\to L^2(D\times O)}\le C$. Equations (35.3)–(35.4) and analyticity of the nonzero physical multiplier give (35.1). Smooth interior mean-zero cap functions are $L^2$ dense in $X$ (approximate inside the cap and subtract the mean times one fixed interior unit-integral bump), so all identities extend to that space. This supplies the physical operator-norm premise explicitly, without separately observing or adding noise to Laurent terms.

## 36. The radial multiplier and supported-output reduction

For the injectivity proof only, use the unit ball and omit bars from (34.5). Write $\nu=(n-2)/2$, $\Lambda=j_{\nu,1}^2$, and $c=-\phi'(1)>0$.

**Lemma 36.1 (Actual multiplier and support consequence).** On the mean-zero harmonic degrees $\ell\ge1$, the whole-sphere map $h\mapsto a_h$ is the bounded real rotation-equivariant multiplier $A(\ell+\nu)$, where

$$
\begin{aligned}
U_s(v,\rho)&=\sum_{j=0}^\infty\frac{(-v\rho^2/4)^j}{j!(s+1)_j},\\
A(s)&=\frac{\displaystyle\int_0^1\rho^{2s+1}\phi(\rho)
 U_s(-\kappa,\rho)U_s(\Lambda,\rho)\,d\rho}
 {U_s(-\kappa,1)U_s(\Lambda,1)}.
\tag{36.1}
\end{aligned}
$$

The degree-zero coefficient of $a_h$ is zero for mean-zero $h$. The function $A$ is meromorphic on $\operatorname{Re}s>-1$ and bounded holomorphic on a sufficiently far right half-plane. If $Bh=0$ on $D\times O$, then both $h$ and $a_h$ are supported in $K$.

*Proof.* A boundary-trace-normalized harmonic of degree $\ell$ has radial factor $\rho^\ell U_{\ell+\nu}(v,\rho)/U_{\ell+\nu}(v,1)$ for the equation $(-\Delta-v)u=0$. In the regular Poisson factor at $\Lambda$, every degree $\ell\ge1$ has this factor because its ground projection vanishes. Angular orthogonality in $a_h$ gives the product of these two radial factors against the actual radial value $\phi(\rho)$ and volume $\rho^{n-1}d\rho$. Since $2\ell+n-1=2s+1$, this is (36.1). No normal derivative or degree multiplicity is introduced into a boundary-trace-normalized Poisson coefficient. Rotations preserve degrees, so mean-zero input gives zero degree zero. The original gap $-\kappa<\Lambda$, and the fact that $\Lambda$ is below every positive-degree Dirichlet eigenvalue, make all physical denominators nonzero. For large $\ell$ the radial quotients are uniformly bounded; the remaining finite set is bounded. This proves whole-sphere $L^2$ boundedness, also already furnished by (35.3).

On compact subsets of $\operatorname{Re}s>-1$ the series and radial integral converge locally normally, so the quotient is meromorphic. For $\operatorname{Re}s\ge S$ large, $|(s+1)_j|\ge(S+1)_j$ gives $U_s(v,\rho)=1+O(S^{-1})$, uniformly in $\rho\in[0,1]$, for each of the two fixed real $v$. Hence the boundary factors stay away from zero and $A$ is bounded holomorphic there. This holds for both admissible signs of $\kappa$.

If $Bh=0$, analyticity of $a_h$ on $A$ upgrades its almost-everywhere vanishing sum to a pointwise identity on the observation product. Fixing each observation variable shows $a_h$ is constant on $D$ and constant on $O$, with opposite constants. Analytic continuation on connected $A$ makes these constants equal, so both are zero and $a_h$ vanishes throughout $A$. The same reasoning works from any fixed nonempty open observation subpatches.

## 37. Complex zonal sampling with type strictly below pi

**Lemma 37.1 (Support forces even spectral interpolation).** Suppose $h\in X$ and $a_h$ are supported in the original proper cap. For every axis $e$ in a fixed open neighborhood of the cap center, define $H_e,G_e$ by integrating $h,a_h$ respectively against the normalized complex zonal function $Z_s(\arccos(e\cdot\omega))$ with actual sphere measure. Then these transforms are even entire of exponential type at most $\theta_*<\pi$, and

$$
G_e(s)=A(s)H_e(s)\quad(\operatorname{Re}s>-1)
\tag{37.1}
$$

as a meromorphic identity. In particular, if $A(s)-A(-s)$ is not the zero meromorphic function on $-1<\operatorname{Re}s<1$, then $h=0$.

*Proof.* The original cap lies in a cap of radius $\theta_*<\pi$ about every $e$ in a small open neighborhood of its center. This auxiliary variation moves no experimental patch. For $\nu=(n-2)/2>0$, set

$$
Z_s(\theta)=\frac{2^\nu\Gamma(\nu+1/2)}{\sqrt\pi\Gamma(\nu)}
(\sin\theta)^{1-2\nu}\int_0^\theta
 (\cos u-\cos\theta)^{\nu-1}\cos(su)\,du.
\tag{37.2}
$$

This is DLMF [14.12.1](https://dlmf.nist.gov/14.12.E1), with Ferrers degree $s-1/2$ and order $1/2-\nu$, multiplied by the appropriate power of $\sin\theta$ and normalized at zero. Directly, $Z_s(0)=1$ and it solves
$Z_s''+(n-2)\cot\theta\,Z_s'+(s^2-\nu^2)Z_s=0$.
Thus at $s=\ell+\nu$ it is $C_\ell^\nu(\cos\theta)/C_\ell^\nu(1)$. On $0\le\theta\le\theta_*$, $\cos u-\cos\theta$ is comparable to $\theta^2-u^2$; the kernel exponent $\nu-1>-1$ is integrable. The integral mass scales as $\theta^{2\nu-1}$ near zero, canceled by the displayed prefactor, and is uniformly bounded on this fixed interval. It follows that

$$
|H_e(s)|+|G_e(s)|\le C_e e^{\theta_*|\operatorname{Im}s|},\qquad
H_e(-s)=H_e(s),\quad G_e(-s)=G_e(s).
\tag{37.3}
$$

Normal convergence proves entire dependence. The addition formula gives at every real harmonic sample
$H_e(\ell+\nu)=|S^{n-1}|(\Pi_\ell h)(e)/\dim\mathcal Y_\ell$, and the same nonzero factor for $G_e$. Lemma 36.1 therefore gives $G_e(\ell+\nu)=A(\ell+\nu)H_e(\ell+\nu)$ for $\ell\ge1$.

Here are the sampling details. Choose $s_* =\ell_*+\nu$ far enough right that $A$ is bounded holomorphic on a neighborhood of $s_*+\{\operatorname{Re}z\ge0\}$. Then $F(z)=G_e(s_*+z)-A(s_*+z)H_e(s_*+z)$ is holomorphic there, vanishes at every nonnegative integer, and is bounded by $Ce^{\theta_*|\operatorname{Im}z|}$. The quotient $q(z)=F(z)/\sin\pi z$ has removable singularities at all integers in $\operatorname{Re}z>1/2$. It is bounded there: outside uniform small disks about the integers this follows from the sine bound, and on the disks from the maximum principle. On its boundary line,

$$
|q(1/2+iy)|\le Ce^{-(\pi-\theta_*)|y|}.
\tag{37.4}
$$

A nonzero bounded holomorphic function on a half-plane has finite integral of the negative part of its boundary logarithm with harmonic-measure weight comparable to $(1+y^2)^{-1}$. To see this, conformally send a nonzero interior point to the center of the disk, divide the function by an upper bound, apply Jensen's inequality to its negative logarithm on circles, and use Fatou's lemma for the boundary values. Here the function extends across the boundary line, so its boundary values cause no ambiguity. Equation (37.4) would make that integral infinite, since $\pi-\theta_*>0$. Thus $q=0$, and $F=0$. Meromorphic continuation proves (37.1).

On the common strip, evenness now gives $(A(s)-A(-s))H_e(s)=0$. If the meromorphic difference is nonzero, $H_e$ vanishes on an open set and hence identically. This argument does not divide by its degree-zero value, which is already zero. For each $\ell$, the addition formula then makes the analytic harmonic $\Pi_\ell h$ vanish on the open set of axes, hence everywhere on the connected sphere. Harmonic completeness gives $h=0$. The complex zonal functions are only proof devices; no complex physical probe has been introduced.

## 38. Non-evenness of the residue multiplier outside dimension six

**Lemma 38.1 (Odd boundary coefficient).** If $n\ne6$, then $A$ is not even on the common strip in Lemma 37.1, for either original admissible sign of $\kappa$.

*Proof.* Put $x=-\log\rho$. For imaginary $s=iu$ of large modulus define

$$
F_s(x)=e^{-2x}\phi(e^{-x})
\frac{U_s(-\kappa,e^{-x})U_s(\Lambda,e^{-x})}
     {U_s(-\kappa,1)U_s(\Lambda,1)},\qquad
A(s)=\int_0^\infty e^{-2sx}F_s(x)\,dx.
\tag{38.1}
$$

The inequality $|(s+1)_j|\ge|s|^j$ bounds the series and each fixed $x$ derivative. Uniformly on $x\ge0$, $U_s(v,e^{-x})=1+O(|s|^{-1})$ and its positive derivatives through order four are $O(|s|^{-1})$. The boundary denominators are nonzero for these $s$. The function $F_s$ and its first four derivatives are uniformly integrable and tend to zero at infinity, using the factor $e^{-2x}$ and the smooth radial ground state. The normalized $U$ product equals one at $x=0$ and its first derivative is $O(|s|^{-1})$.

The radial equation and $\phi(1)=0$, $\phi'(1)=-c$ give $\phi''(1)=(n-1)c$. Thus

$$
F_s(0)=0,\qquad F_s'(0)=c,\qquad
F_s''(0)=(n-6)c+O(|s|^{-1}).
\tag{38.2}
$$

Indeed the second derivative of $\phi(e^{-x})$ at zero is $(n-2)c$, and $e^{-2x}$ contributes $-4c$. Four integrations by parts, justified by the uniform integrable derivatives, give

$$
A(s)=\frac{c}{(2s)^2}+\frac{(n-6)c}{(2s)^3}+O(|s|^{-4}),
\qquad s=\pm iu,\quad |u|\longrightarrow\infty.
\tag{38.3}
$$

The bounded third boundary derivative and the fourth-derivative integral are both included in the last remainder. The leading even term cancels in $A(iu)-A(-iu)$; its cubic term is nonzero for $n\ne6$. These points lie in the common meromorphic strip, proving the claim without any assumption on low-order eigenvalue poles.

## 39. Exceptional dimension six by exact order reflection

**Lemma 39.1 (Non-evenness in dimension six).** For $n=6$ the same non-evenness conclusion holds for every original admissible nonzero $\kappa$.

*Proof.* Now $\nu=2$, $\Lambda=j_{2,1}^2$. Remove the artificial order poles by setting

$$
\begin{gathered}
E_s(v,\rho)=\sum_{j=0}^\infty\frac{(-v\rho^2/4)^j}{j!\Gamma(s+j+1)},\qquad
D_v(s)=E_s(v,1),\\
W(s)=\int_0^1\rho^{2s+1}\phi(\rho)E_s(-\kappa,\rho)E_s(\Lambda,\rho)\,d\rho,
\qquad H(s)=W(s)/D_{-\kappa}(s),\qquad A(s)=H(s)/D_\Lambda(s).
\tag{39.1}
\end{gathered}
$$

For $\operatorname{Re}s>-1$ this equals (36.1), since $E_s=U_s/\Gamma(s+1)$. The series is entire in $s,\rho^2$ by local normal convergence. Near $\rho=0$ write its numerator integrand without the Mellin power as
$\phi(\rho)E_s(-\kappa,\rho)E_s(\Lambda,\rho)=w_0(s)+w_1(s)\rho^2+O(\rho^4)$.
Subtract the first two terms in the integral and add $w_0(s)/(2s+2)+w_1(s)/(2s+4)$. The remainder integral is holomorphic on $\operatorname{Re}s>-3$. At $s=-1$, $w_0$ has a zero of order at least two from the two factors $1/\Gamma(s+1)$. At $s=-2$, every term of $w_1$ contains two reciprocal-Gamma zeros (from indices zero and one), so it too vanishes to order at least two. Hence both apparent Mellin poles are removable and $W$ is holomorphic on that larger half-plane. At $s=-2$ both added rational terms have value zero, as do the subtracted coefficients, so $W(-2)$ equals the ordinary convergent integral of the full integrand evaluated at $-2$.

Reindexing the entire series gives

$$
E_{-2}(v,\rho)=\frac{v^2\rho^4}{16}E_2(v,\rho),\quad
W(-2)=\frac{\kappa^2\Lambda^2}{256}W(2),\quad
D_{-\kappa}(-2)=\frac{\kappa^2}{16}D_{-\kappa}(2).
\tag{39.2}
$$

The original coercive gap $-\kappa<\Lambda$ makes $E_2(-\kappa,\rho)>0$ up to the boundary: for $-\kappa>0$ its first Bessel zero occurs beyond this radius, and for $-\kappa<0$ positivity follows from its positive series. Also $E_2(\Lambda,\rho)>0$ in the interior. Since $\phi>0$, $W(2)>0$ and $D_{-\kappa}(2)>0$. Nonzero $\kappa$ makes $D_{-\kappa}(-2)\ne0$. Consequently $H$ is holomorphic near $\pm2$ with

$$
H(2)\ne0,\qquad H(-2)=\frac{\Lambda^2}{16}H(2).
\tag{39.3}
$$

If $A$ were even on the initial common strip, its meromorphic extension would be even on $|\operatorname{Re}s|<3$. Cross multiplication gives $H(s)D_\Lambda(-s)=H(-s)D_\Lambda(s)$. Both $D_\Lambda(2)$ and $D_\Lambda(-2)$ vanish. Differentiating at $2$ and using (39.3) therefore requires

$$
-D_\Lambda'(-2)=\frac{\Lambda^2}{16}D_\Lambda'(2),
\tag{39.4}
$$

where primes denote differentiation in the order $s$. No simplicity in the order variable has been assumed. Put $k=\sqrt\Lambda=j_{2,1}$. The series for $J_s$ gives $D_\Lambda(s)=(2/k)^sJ_s(k)$, and DLMF [10.2.3](https://dlmf.nist.gov/10.2.E3) gives $J_{-s}(k)=\cos(\pi s)J_s(k)-\sin(\pi s)Y_s(k)$. Differentiation at $s=2$, using $J_2(k)=0$, yields instead

$$
-D_\Lambda'(-2)=\frac{\Lambda^2}{16}D_\Lambda'(2)
                  -\pi(k/2)^2Y_2(k).
\tag{39.5}
$$

The last term is nonzero: DLMF [10.5.2](https://dlmf.nist.gov/10.5.E2) gives the Bessel Wronskian $J_3(k)Y_2(k)-J_2(k)Y_3(k)=2/(\pi k)\ne0$. This contradicts (39.4). The proof covers negative $\kappa$ under exactly the original gap, and uses $\kappa\ne0$ at the precise division in (39.2).

**Theorem 39.2 (Injectivity of the physical ground simple residue).** For every instance (34.1), $B:X\to L^2(D\times O)$ in (35.1) is injective, as is its restriction to any fixed nonempty open observation subpatches.

*Proof.* Lemma 36.1 makes both $h$ and $a_h$ supported in $K$ when $Bh=0$. Lemma 38.1 or Lemma 39.1 supplies non-evenness, and Lemma 37.1 gives $h=0$. The physical radius is restored by (34.5). This proves injectivity of the limiting residue; injectivity of every raw fixed-frequency operator is not needed for the next argument.

## 40. Exact two-product compression of residue functionals

**Lemma 40.1 (Two actual normalized readings per approximate coordinate).** The span of the real functionals $h\mapsto\langle Bh,f\otimes g\rangle$ is dense in $X$ after Riesz representation. Every element of that span can be represented at the residue level by a linear combination of at most two real normalized product tests, with finite known reconstruction coefficients.

*Proof.* Products of real $L^2$ factors span a dense subspace of the real product $L^2$ space. If $h\in X$ annihilates all their adjoint functionals, $Bh=0$, so Theorem 39.2 gives $h=0$. Orthogonal complementation proves density.

For a finite sum of product kernels $F$, write its two marginals as $f(x)=\int_OF(x,y)dS_y$, $g(y)=\int_DF(x,y)dS_x$, and $q=\int_Df=\int_Og$. Fix real $f_0,g_0$ on the patches with integral one. Then

$$
\widetilde F(x,y)=f(x)g_0(y)+f_0(x)[g(y)-qg_0(y)]
\tag{40.1}
$$

has exactly the same two marginals as $F$. Since $Bh=\psi(a_h(x)+a_h(y))$, $\langle Bh,F\rangle=\langle Bh,\widetilde F\rangle$ for all $h\in X$. Each nonzero product in (40.1) can be written $b(f_1\otimes g_1)$ with each factor of physical $L^2$ norm one and finite known $b$; omit zero terms. These scalars are applied to recorded readings, so physical factors are never enlarged beyond their allowed norm.

If known observation cutoffs are included in a chosen presentation, first choose fixed nonempty interior subpatches on which each is bounded away from zero. Apply the same compression to the uncut residue there, divide each requested factor by its cutoff, and then normalize in the original physical measure. Keep the resulting finite norm products in $b$. Theorem 39.2 holds on these subpatches. Thus this convention neither discards a control direction nor changes the scalar query count. In (34.3) itself no extra cutoff is required; a positive smooth control parametrization on the cap interior also represents all the smooth compactly supported truths used here.

## 41. One common detuning and the polynomial upper

**Theorem 41.1 (Deterministic finite-probe attainment).** The upper bound in (34.4) holds on the closed supported radius-$M$ Sobolev ball, with one frequency $\mu_m$ and at most two normalized real products per recovered coefficient.

*Proof.* Let $\Pi_{\le L}$ be physical harmonic projection and

$$
p_L=\binom{L+n-1}{n-1}+\binom{L+n-2}{n-1}\asymp L^d,\qquad
\|(I-\Pi_{\le L})h\|_2^2\le C_R M^2L^{-2r}\quad(L\ge1).
\tag{41.1}
$$

For each physical unit harmonic $Y_k$ among these $p_L$ modes, its coefficient on $X$ is represented by the orthogonal projection $P_XY_k$. Lemma 40.1 supplies real normalized products $q_{k1},q_{k2}$ and finite real scalars $b_{k1},b_{k2}$, omitting zero terms, such that

$$
\left\|P_XY_k-\sum_{j=1}^2b_{kj}B^*q_{kj}\right\|_2\le\varepsilon_L,
\qquad \varepsilon_L=L^{-r}/\sqrt{p_L}.
\tag{41.2}
$$

All these choices precede any data and depend only on the known instance and $L$. Let $W_L^2=\sum_{k,j}b_{kj}^2<\infty$. At a single nonzero $t$ use fresh physical readings $Y_{kj}$ at the products $q_{kj}$ and frequency $\Lambda_R+t$, and define

$$
\widehat c_k=\frac{t}{\gamma(\Lambda_R)}\sum_jb_{kj}Y_{kj},\qquad
\widehat h_L=\sum_{k=1}^{p_L}\widehat c_kY_k.
\tag{41.3}
$$

If $e(t)=\|tT_{\Lambda_R+t}/\gamma(\Lambda_R)-B\|_{X\to Y}$, Lemma 35.1 gives $e(t)\le C|t|$. By Cauchy–Schwarz, $\sum_k(\sum_j|b_{kj}|)^2\le2W_L^2$. Consequently the total squared coordinate bias is at most

$$
\sum_k|\mathbb E_h\widehat c_k-\langle h,Y_k\rangle|^2
 \le2p_LM^2\varepsilon_L^2+4M^2e(t)^2W_L^2,
\qquad
\sum_k\operatorname{Var}_h\widehat c_k
 =\frac{\sigma^2t^2W_L^2}{|\gamma(\Lambda_R)|^2}.
\tag{41.4}
$$

Choose one sufficiently small $0<|t|<t_0$ so the second bias term and the variance are each at most $M^2L^{-2r}$. This is possible for this finite set, however large its finite reconstruction weights, since the frequency rule has no lower gap bound. If $W_L=0$ these constraints are automatic. The actual unprocessed errors in each $Y_{kj}$ still have variance $\sigma^2$; (41.4) concerns only the estimator after multiplying the recorded readings by $t/\gamma(\Lambda_R)$. The physical multiplier sign is retained.

Take the largest $L\ge1$ with $2p_L\le m$. Then $L\asymp m^{1/d}$ for large $m$, the number of queries is at most $m$, and orthogonality plus (41.1)–(41.4) gives $\mathbb E_h\|\widehat h_L-h\|_2^2\le CM^2m^{-2r/d}$. A zero estimate covers the finite infeasibility range after changing the constant. Projection of the output onto $X$, if desired, cannot increase loss. The finite-coordinate choices, weights and common $t=t_m$ are deterministic; no control, frequency or estimator tuning depends on the unknown truth. This existence proof gives no growth bound on $W_L$ and hence no quantitative necessary or sufficient detuning scale in terms of $m$ alone.

## 42. Pre-seed lower against arbitrary adaptive raw gain

**Lemma 42.1 (Adaptive exact-linear oracle lower).** Let a parameter be uniform on the radius-$R_*$ sphere in a real $N$-dimensional Hilbert space, independently of any private seed. After at most $m<N$ predictable exact real linear measurements, the expected squared residual uncertainty is at least $R_*^2(N-m)/N$, and so is the Bayes squared risk. The claim allows arbitrary measurable directions, zero or redundant queries, and unbounded finite gains.

*Proof.* Condition on the parameter-independent seed. Given the past exact transcript, the chosen directions are known. Disintegration of the uniform spherical measure under a known coordinate says that its conditional distribution is uniform on the residual sphere in the orthogonal complement of the measured span, centered at the known minimum-norm solution. The same induction applies to adaptive directions, because conditioned on that transcript the next direction is fixed. If the residual dimension is $q$ and squared radius is $S$, its component in any fixed residual unit direction has conditional second moment $S/q$. An independent measurement leaves conditional expected squared radius $S(q-1)/q$. A redundant or zero direction leaves the information unchanged. Pad such directions, if necessary, with independent residual directions and ignore the extra answers when simulating the original strategy; giving extra exact information only decreases optimal Bayes risk. After $m$ independent directions, iterated conditional expectation telescopes to $R_*^2(N-m)/N$. The posterior mean minimizes squared loss and its conditional risk is precisely the residual squared radius. Conditioning and then integrating over the seed proves the assertion. Scaling a queried functional changes none of these ranks.

**Theorem 42.2 (Physical smooth pre-seed lower).** The lower bound in (34.4) holds for the original smooth class and every strategy in (34.3).

*Proof.* Fix one coordinate cube compactly inside the original $K^\circ$. At grid scale $\delta\asymp m^{-1/d}$ put $N\asymp m$ disjoint smooth bumps there with $N>2m$. If the chart has surface density $J$, use $J^{-1}\partial_{u_1}\eta((u-u_a)/\delta)$, then normalize in physical $L^2$. Each has exactly zero physical integral, compact interior support and real values. Disjoint support makes their normalized versions orthonormal. For every vector in their span $V_m$, scaling and the uniform smooth chart bounds give $\|v\|_q\le C_q\delta^{-q}\|v\|_2$ at every fixed integer $q\ge0$: derivatives remain disjointly supported. Interpolation between $L^2$ and any integer order above $r$ therefore gives, with a constant independent of $m$ and of the coefficients,

$$
\|v\|_r\le C_r m^{r/d}\|v\|_2\qquad(v\in V_m).
\tag{42.1}
$$

Choose once for this $m$ the uniform physical $L^2$ sphere prior of radius $R_m=c_rMm^{-r/d}$ in $V_m$, taking $c_r>0$ small enough for (42.1). Its entire support is in $\mathcal H_r(M)$, before every private seed, history, probe and frequency choice. These are actual smooth physical tangent directions by the original exact-volume construction, whose nonlinear amplitude interval is allowed to depend on the direction.

Every nonresonant raw mean restricted to $V_m$ is one real linear functional, of finite but possibly arbitrarily large norm. Give the algorithm instead an oracle returning its exact value, and additionally allow it to choose any real linear functional on $V_m$. This oracle can simulate the full noisy adaptive experiment: generate independent Gaussian errors, add each to the exact answer and feed that value to the original policy, which then selects its next physical frequency and factors. The simulated transcript has exactly the original law. The oracle is therefore at least as informative, including when gain and frequency depend on the noisy history. Put these simulation noises into its parameter-independent private seed before applying Lemma 42.1. That lemma gives Bayes loss at least

$$
R_m^2\frac{N-m}{N}\ge\frac12R_m^2
 \ge cM^2m^{-2r/d}.
\tag{42.2}
$$

Minimax loss dominates the Bayes loss of this fixed prior. The lower thus includes every measurable predictable policy and all parameter-independent private randomization, without a bound on frequency gain and without a post-seed selection of hard truths. Theorems 41.1 and 42.2 prove Theorem 34.1.

## 43. Ground-only scope, sources and reusable proof targets

The [input manifest](../calderon-ground-raw-20261204/input-manifest.json) records byte-exact proof inputs and hashes. The [three-dimensional proof](../calderon-ground-raw-20261204/proof.txt), [all-dimensional extension](../calderon-ground-raw-20261204/dimensions.txt), and [physical resolvent bridge](../calderon-ground-raw-20261204/resolvent-bridge.txt), together with the pinned #410 regular-product/row estimates, supply this complete append. The [independent Codex audit](../calderon-ground-raw-20261204/codex-review/audit.txt) and [approved terminal result](../calderon-ground-raw-20261204/codex-review/result.json) check all dimensions, both admissible signs, the exceptional $n=6$ identity, normalized real probe realization and the adaptive pre-seed lower. Its [source excerpts](../calderon-ground-raw-20261204/codex-review/source-excerpts.txt) and [official identity evidence](../calderon-ground-raw-20261204/codex-review/public-identities.txt) are preserved from the temporary runner. The unused 404 request recorded in the latter file is not an input to any identity here. The separate [Pro three-dimensional audit](../calderon-ground-raw-20261204/oracle-audit.txt) approved the interpolation, compression and lower argument conditionally on explicit physical operator estimates; Lemma 35.1 supplies those details using the bridge and accepted #410 estimates. The proof input's initial restriction to dimension three is superseded precisely by the all-dimensional extension and its independent approval.

The external question remains pinned to Daudé–Kamran–Nicoleau, [arXiv:1701.09056v2, §5, p. 22, Q5(1)](https://arxiv.org/pdf/1701.09056v2), with its scalar unit-normal definitions (1.4)–(1.5). The present result concerns the physical tangent statistical experiment under the explicitly enlarged frequency rule; it is not attributed to DKN and is not a solution of unrestricted nonlinear Q5(1). The standard special-function inputs are DLMF 14.12.1, 10.2.3 and 10.5.2, explicitly instantiated in §§37,39.

Reusable formalization targets are the coercive boundary-$L^2$ extension and reduced-resolvent normal-trace limit (35.1)–(35.4); supported-output multiplier injectivity via even entire zonal sampling (36.1)–(39.5); the exact two-marginal, two-product identity (40.1); finite-coordinate common-frequency bias and noise control (41.2)–(41.4); and the conditional-sphere adaptive oracle lemma plus physical mean-zero Sobolev bump realization (42.1)–(42.2). These are proved mathematical prose targets for later Lean work, with no claim of new Lean declarations, kernel certification, frozen coverage or external priority.

The required detuning scale, a rate with a prescribed lower gap, quantitative bounds on the approximate inverse weights, uniform nonlinear finite-amplitude observations and likelihoods, higher resonances, $\lambda_0=0$, and instance-uniform limits remain outside this theorem. The ground unrestricted raw rate (34.4) complements the old compact-menu logarithmic rates and the filtered-information rates; it does not change their frequency classes or absolute-noise conventions. All earlier manuscript bytes, numbering and atom identities are retained. The general isolated-resonance extension is reserved for separate review and publication.

## 追加锚（本行以下为增补区）

## 44. Every fixed isolated resonance with one common raw frequency

This append extends the ground-resonance theorem in [the ground publication at `f1d2916`](https://github.com/the-omega-institute/trureturing-source-theories/blob/f1d291624c45d1b906ddc90a200492ce63981625/docs/develop/theory/CALDERON_CAP_LOGARITHMIC_STABILITY.md#34-ground-resonance-with-unrestricted-raw-frequency-choices) to every fixed isolated ball Dirichlet eigenvalue, including all angular multiplicities and radial indices. Specifically, [Lemma 37.1](https://github.com/the-omega-institute/trureturing-source-theories/blob/f1d291624c45d1b906ddc90a200492ce63981625/docs/develop/theory/CALDERON_CAP_LOGARITHMIC_STABILITY.md#37-complex-zonal-sampling-with-type-strictly-below-pi) supplies harmonic sampling, and [Lemma 42.1 and Theorem 42.2](https://github.com/the-omega-institute/trureturing-source-theories/blob/f1d291624c45d1b906ddc90a200492ce63981625/docs/develop/theory/CALDERON_CAP_LOGARITHMIC_STABILITY.md#42-pre-seed-lower-against-arbitrary-adaptive-raw-gain) supply the adaptive spherical-prior lower. Their proofs are reused, not republished here. The original physical definitions and uniform regular-cap estimates mean [§§25–29 at Theory #410, revision `9993323`](https://github.com/the-omega-institute/trureturing-source-theories/blob/9993323060de3dbe5dee8d78166f345db69366f9/docs/develop/theory/CALDERON_CAP_LOGARITHMIC_STABILITY.md#25-one-isolated-eigenvalue-in-the-original-physical-experiment).

Keep $n\ge3$, $B=B_R^n$, $\Sigma=\partial B$, physical volume $dx$ and surface measure $dS$, $\lambda_0\ne0$, $\kappa=4\lambda_0/(n-2)$, and the strict original admissibility $\lambda_1(B)>\max\{\lambda_0,-\kappa,0\}$. The control and measured caps are exactly (25.1), with the original fixed cutoffs $\chi_D=1$ on $D$ and $\chi_N=1$ on $N$. The real truth class remains $\mathcal H_r(M)$ specified in §25: smooth interior-$K$ supported controls, zero physical boundary mean, and physical $H^r$ norm at most $M$. Put $X=\{h\in L^2(\Sigma;\mathbb R):\operatorname{supp}h\subset K,\int h\,dS=0\}$ and $z=E_\kappa h$. In the scalar experiment, or the separately specified flux experiment at zero patch scale, the raw operator is $T_\mu=\gamma(\mu)K_\mu$, with $\gamma(\mu)=4(\lambda_0-\mu)/(n-2)$ and the kernel in (25.2).

Fix one Dirichlet eigenvalue $\Lambda$ and its entire real eigenspace $U_\Lambda$, of dimension $d$. Fix an isolated disk as in §25, avoiding $0,\lambda_0$; only its nonresonant real frequencies are queried. Constants may depend on this fixed model and resonance. There is no assertion uniform over all eigenvalues. Every actual reading is

$$
Y_i=\langle T_{\mu_i}h,f_i\otimes g_i\rangle_{L^2(D\times N,dS_xdS_y)}+\sigma\xi_i,
\qquad \xi_i\stackrel{\rm iid}{\sim}N(0,1),\quad
\|f_i\|_{L^2(D,dS)},\|g_i\|_{L^2(N,dS)}\le1.
$$

The noise $\sigma>0$ is fixed absolute noise before any estimator rescaling. Probes are real. Strategies in the lower bound may choose frequencies and products predictably from all past readings and a parameter-independent private seed; truths are fixed before that seed. Strategies stopping with at most $m$ readings are included by padding.

**Theorem 44.1 (Sharp raw risk at every fixed isolated resonance).** For every fixed $r,M,\sigma>0$, the original squared physical $L^2$ minimax risk satisfies, for sufficiently large $m$,

$$
cM^2m^{-2r/(n-1)}\le
\inf_{\mathcal S,\widehat h}\sup_{h\in\mathcal H_r(M)}
\mathbb E_h\|\widehat h-h\|_{L^2(\Sigma,dS)}^2
\le CM^2m^{-2r/(n-1)}.
\tag{44.1}
$$

The upper uses deterministic products and one permissible frequency $\mu_m\ne\Lambda$ for all readings at sample size $m$, chosen before outcomes or private seed. It also proves the same order for the experiment restricted to one such common frequency. Arbitrarily small nonzero frequency gaps are allowed; an explicit required-gap estimate and finite-amplitude nonlinear inference remain open.

*Proof.* The next sections prove injectivity of a single mixed simple-residue channel, physical realization with one orthogonal probe factor, and the simultaneous risk estimate. The lower is the pinned ground publication's adaptive spherical-prior lemma applied to these original raw readings; its application is specified in §49.

## 45. The physical Laurent bound and the one-sided residue

**Lemma 45.1 (Actual norm expansion and mixed filter).** Choose fixed $D_0\Subset D$, $N_0\Subset N$. For a real physical $L^2(B)$ orthonormal eigenbasis $\phi_a$, write $\psi_a=\partial_\nu\phi_a$ with outward normal. Let $P_D,P_N$ be the physical orthogonal projections onto the spans of $\psi_a|_{D_0},\psi_a|_{N_0}$ and $Q_N=I-P_N$. On $Y_0=L^2(D_0\times N_0,dS_xdS_y)$,

$$
\begin{aligned}
K_{\Lambda+t}&=t^{-2}A+t^{-1}B+R_t,
&\sup_{0<|t|<t_0}\|R_t\|_{X\to Y_0}&<\infty,\\
A(h)&=\sum_{a,b}\psi_a\otimes\psi_b\int_Bz\phi_a\phi_b\,dx,
&B(h)&=\sum_a(\psi_a\otimes a_a+a_a\otimes\psi_a),\\
a_a&=-\partial_\nu S_\Lambda[(E_\kappa h)\phi_a],
&B_1&=(P_D\otimes Q_N)B=\sum_a\psi_a\otimes Q_Na_a.
\end{aligned}
\tag{45.1}
$$

Here $S_\mu=(-\Delta_D-\mu)^{-1}(I-\Pi_{U_\Lambda})$ is the analytic reduced resolvent. If $f\in\operatorname{ran}P_D$ and $g\in\operatorname{ran}Q_N$ are normalized, then

$$
\frac{tY_{\Lambda+t}(f,g)}{\gamma(\Lambda+t)}
=\langle B_1h,f\otimes g\rangle+e_t(h;f,g)
 +\frac{t\sigma\xi}{\gamma(\Lambda+t)},\qquad
|e_t|\le C|t|\|h\|_2.
\tag{45.2}
$$

*Proof.* Green transposition and the $H^2$ Dirichlet estimate give $E_\kappa:L^2(\Sigma)\to L^2(B)$ bounded. The reduced resolvent is analytic $L^2(B)\to H^2(B)\cap H^1_0(B)$: use the $L^2$ resolvent identity and elliptic regularity, including the finite removed projection. The normal trace is bounded into $H^{1/2}(\Sigma)\subset L^2(\Sigma)$. Consequently the regular Poisson pairing gives, for every $a$,

$$
a_a(\mu)=-\partial_\nu S_\mu[(E_\kappa h)\phi_a],\qquad
\|a_a(\mu)-a_a(\Lambda)\|_{L^2(\Sigma)}\le C|t|\|h\|_2.
\tag{45.3}
$$

The regular product requires an actual cap bound as well. Here is its composition, using the estimates proved in pinned #410 Lemmas 26.1 and 29.1 and their pinned original Lemma 22.2. For $x\in D_0,y\in N_0$, put $F_{\mu,x,y}(X)=P_\mu^{\rm reg}(X,x)P_\mu^{\rm reg}(X,y)$. The two-order Poisson estimates give $\|F_{\mu,x,y}\|_{L^1(B)}\le C$ uniformly: near either boundary source the other factor vanishes linearly, and the local bound is $Cd(X)^2|X-x|^{-n}$ or its counterpart. On fixed collars covering the whole control cap $K$, the factors have uniform analytic derivative bounds and zero boundary value, with the finite analytic inhomogeneity in (25.4) retained. The fixed inverse $S_\kappa^0=(-\Delta+\kappa)_D^{-1}$ is $L^1\to L^1$ bounded by the positive Green/torsion estimate, since $-\kappa<\lambda_1$. Its local analytic Dirichlet normal-trace estimate on that finite cover gives

$$
\sup_{\mu,x,y}\| -\partial_\nu S_\kappa^0 F_{\mu,x,y}\|_{L^\infty(K)}\le C.
$$

Truncate the sources compactly in $B$ and use Green duality and the fixed separated collar, as in those lemmas. Pairing this row with $h$ proves $\|K_\mu^{\rm reg}[h]\|_{Y_0}\le C\|h\|_2$, uniformly through $\Lambda$. Thus (25.3) and (45.3), with fixed finite traces $\psi_a$, give the entire bounded remainder in (45.1). The multiplier $\gamma$ belongs to $T$, not to $K$; it is bounded away from zero here. For the indicated products $\langle A h,f\otimes g\rangle=0$ exactly, as is the simple term containing $\psi_a$ in its second factor. Multiplication of each raw reading by $t/\gamma(\Lambda+t)$ proves (45.2), with variance exactly $\sigma^2t^2/\gamma(\Lambda+t)^2$.

The adjoint is physical. For example, if $V_g(X)=\int_{N_0}P_\Lambda^{\rm reg}(X,y)g(y)\,dS_y$ and $f,g$ are in the indicated spaces, Green's identity gives

$$
B_1^*(f\otimes g)=P_XE_\kappa^*
 \left[\sum_a\langle\psi_a,f\rangle_{D_0}\phi_aV_g\right],
\qquad E_\kappa^*F=-\partial_\nu S_\kappa^0F.
\tag{45.4}
$$

All sources here are $L^2$. No derivative or distribution-valued observation has been added.

**Lemma 45.2 (Exterior correction for arbitrary multiplicity).** If $B_1h=0$, there is a finite real matrix $D_{ab}$ such that
$\widetilde a_a=a_a-\sum_bD_{ab}\psi_b$ is supported in $K$ for every $a$.

*Proof.* The restrictions of all $\psi_a$ to either open patch are independent: a vanishing combination would give an eigenfunction with both zero Dirichlet and Neumann data there, hence zero by boundary uniqueness. Physical Gram duals on $D_0$ applied to $B_1h=0$ give $Q_Na_a=0$. Thus $a_a=\sum_bD_{ab}\psi_b$ on $N_0$. On the connected exterior $\Sigma\setminus K$, the source $(E_\kappa h)\phi_a$ and its finite removed projection are analytic on boundary collars. Analytic Dirichlet regularity for $S_\Lambda$, with zero boundary value, makes $a_a$ analytic there. The equality continues over that exterior. No skew condition on $D$ is needed. Each $\psi_b$ is a finite spherical harmonic sum, even if different angular degrees share $\Lambda$.

## 46. Exact angular multiplier and the nonexceptional dimensions

For the uniqueness proof only, pass by the fixed dilation and physical unitary norm rescaling to $R=1$; replace spectral parameters by $R^2\Lambda,R^2\kappa$ in these formulas. This is a change of variables, with the fixed powers of $R$ in $dx,dS$, eigenbasis and $\gamma$ retained on returning to actual probes. Continue to denote the scaled parameters by $\Lambda,\kappa$. Put $\nu=(n-2)/2$ and $s=l+\nu$. Select any complete angular block $\mathcal H_L$ in $U_\Lambda$, with real $dS$ orthonormal basis $Y_a$ and $\phi_a(\rho,\omega)=F_L(\rho)Y_a(\omega)$. Here $F_L(1)=0$, $F_L'(1)\ne0$, and $F_L(\rho)=\rho^Lf(\rho^2)$ with $f$ entire. The addition constant is $C_L=\dim\mathcal H_L/|\Sigma|$. Contract

$$
\mathcal C_Lh=C_L^{-1}\sum_{a\in L}Y_aa_a.
$$

Replacing $a_a$ by $\widetilde a_a$ adds only finitely many angular degrees. The corrected contraction is supported in $K$.

**Lemma 46.1 (Late physical multiplier).** Let $J=\{-L,-L+2,\ldots,L\}$, and $Z_s(0)=1$ be the normalized zonal function with degree $s-\nu$. Define rational $c_j(s)$ by

$$
Z_{\nu+L}(\theta)Z_s(\theta)=\sum_{j\in J}c_j(s)Z_{s+j}(\theta),\qquad
\cos\theta Z_s=\frac{s+\nu}{2s}Z_{s+1}+\frac{s-\nu}{2s}Z_{s-1}.
\tag{46.1}
$$

For all sufficiently large physical degrees $l$, the scalar multiplier of $\mathcal C_L$ is

$$
\begin{aligned}
\mathcal A_L(s)&=\sum_{j\in J}c_j(s)I_j(s),\\
I_j(s)&=\int_0^1\rho^{2s+j+1}F_L(\rho)
 \frac{U_s(-\kappa,\rho)}{U_s(-\kappa,1)}
 \frac{U_{s+j}(\Lambda,\rho)}{U_{s+j}(\Lambda,1)}\,d\rho,\\
U_s(v,\rho)&=\sum_{a\ge0}\frac{(-v\rho^2/4)^a}{a!(s+1)_a},\qquad
E_s(v,\rho)=\sum_{a\ge0}\frac{(-v\rho^2/4)^a}{a!\Gamma(s+a+1)}.
\end{aligned}
\tag{46.2}
$$

The coefficients have finitely many poles, satisfy $\sum c_j=1$, $c_j(-s)=c_{-j}(s)$, and $c_j(s)=c_j^0+O(|s|^{-1})$ with strictly positive symmetric $c_j^0=c_{-j}^0$. The multipliers are meromorphic on $\operatorname{Re}s>-1$ and holomorphic bounded on a sufficiently far right half-plane.

*Proof.* Multiplication by a degree-$L$ harmonic couples only $q=l+j$, $j\in J$. Take $l$ beyond every resonant degree plus $L$; the outgoing solutions in these degrees are then genuinely nonresonant. By the addition theorem, the kernel of $C_L^{-1}\sum_a M(Y_a)\Pi_qM(Y_a)$ is $(\dim\mathcal H_q/|\Sigma|)Z_{\nu+L}Z_{\nu+q}$. Funk–Hecke and zonal orthogonality identify its degree-$l$ scalar with the coefficient of $Z_{\nu+q}$ in $Z_{\nu+L}Z_{\nu+l}$, exactly $c_j(s)$. The radial power from physical volume is $l+q+n-1=2s+j+1$. There is no additional multiplicity factor.

Apply the recurrence repeatedly to the fixed normalized Gegenbauer polynomial. It proves the rational assertions, their reflection symmetry, and the exact coefficient sum. At large order each recurrence weight tends to $1/2$; the limits are the Fourier coefficients of that fixed polynomial. The generating function $(1-te^{i\theta})^{-\nu}(1-te^{-i\theta})^{-\nu}$ shows each allowed coefficient is positive and symmetric. In particular $\sum_jjc_j(s)=O(|s|^{-1})$. Use $E_s=U_s/\Gamma(s+1)$ in the quotients to remove artificial coefficient poles. The small-radius power has $j+L\ge0$, giving local normal convergence for $\operatorname{Re}s>-1$. On a far right half-plane the normalized series are $1+O(1/\operatorname{Re}s)$ uniformly in radius and all finite shifts, so denominators are nonzero and integrals bounded.

**Lemma 46.2 (Nonevenness for $n\ne6$).** With $c=-F_L'(1)\ne0$, on $s=iu$, $|u|\to\infty$,

$$
I_j(s)=\frac c{(2s)^2}+\frac{(n-6-2j)c}{(2s)^3}+O(|s|^{-4}),\qquad
\mathcal A_L(s)=\frac c{(2s)^2}+\frac{(n-6)c}{(2s)^3}+O(|s|^{-4}).
\tag{46.3}
$$

*Proof.* Put $\rho=e^{-x}$. The endpoint factor multiplying $e^{-2sx}$ is $H_j(x,s)=e^{-(2+j)x}F_L(e^{-x})$ times the two normalized radial factors. It has $H_j(0,s)=0$, $\partial_xH_j(0,s)=c$, and $\partial_x^2H_j(0,s)=(n-6-2j)c+O(|s|^{-1})$. The radial ODE gives $F_L''(1)=(n-1)c$, since its angular and spectral terms multiply $F_L(1)=0$.

For completeness the fourth-derivative remainder is uniform. The $k$th $x$ derivative of the $a$th nonconstant shifted radial-series term, $0\le k\le4$, is bounded by

$$
\frac{(2a)^k(|v|/4)^a}{a!|u|^a}e^{-2ax},\qquad a\ge1,
$$

because $|iu+j+b|\ge|u|$ for integer $b$. Its sum is $O(|u|^{-1})$ uniformly; dividing by the boundary series preserves these bounds. The first four derivatives of $e^{-(2+j)x}F_L(e^{-x})$ are integrable, since $2+j+L\ge2$. Product differentiation thus bounds $\|\partial_x^4H_j\|_1$ uniformly, with lower derivatives vanishing at infinity. Four integrations by parts give the first formula, including its $O(|s|^{-4})$ remainder. The exact identity $\sum c_j=1$ and $\sum jc_j=O(1/|s|)$ give the second formula. Its odd coefficient is nonzero for $n\ne6$, so $\mathcal A_L$ is not even. The supported sampling argument in §47 therefore forces $h=0$ whenever $B_1h=0$ in these dimensions.

## 47. Supported distributions and exact finite branch selectors in dimension six

**Lemma 47.1 (Distribution version of the pinned sampling lemma).** If $u$ is a finite-order real distribution supported in a proper closed angular cap and $e$ ranges over a sufficiently small open set of containing-cap axes, its zonal transform $H_e(s)=\langle u,Z_s(e\cdot\omega)\rangle$ is even entire and obeys

$$
|H_e(s)|\le C_e(1+|s|)^J e^{\theta_2|\operatorname{Im}s|},\qquad \theta_2<\pi.
\tag{47.1}
$$

Consequently the pinned ground harmonic-sampling lemma also applies to identities with such distributions and polynomially growing meromorphic multipliers, when sufficiently late physical degrees are sampled.

*Proof.* Use a smooth cutoff equal to one near the support inside a slightly larger proper cap. In the generalized Mehler formula put $u=\theta v$, $0\le v\le1$. The kernel becomes an integral of $\cos(s\theta v)$ against $(1-v^2)^{\nu-1}M(\theta,v)$, where $M$ is even analytic on a fixed complex tube about the cutoff angles, uniformly bounded in $v$. Indeed

$$
\cos(\theta v)-\cos\theta
=\tfrac12\theta^2(1-v^2)
\operatorname{sinc}(\theta(1+v)/2)\operatorname{sinc}(\theta(1-v)/2).
$$

Together with $\sin\theta/\theta$, these factors stay away from zero on a smaller tube and admit the positive-real branches; all remaining powers of $\theta$ cancel. The weight is integrable because $\nu>0$.

In $w=\cos\theta$, take complex disks of radius $c(1+|s|)^{-2}$. Away from $w=1$ use the local inverse cosine. Near $w=1$ use the analytic inverse $w\mapsto\theta^2$; a square root with nonnegative real part differs from the unperturbed nonnegative root by at most $C\sqrt{|\delta w|}$. Evenness removes the sign ambiguity and makes the kernel analytic across $w=1$. Thus the angular perturbation is at most $C/(1+|s|)$, and the kernel on these disks is bounded by $C\exp(\theta_2|\operatorname{Im}s|)$ with $\theta_2<\pi$. Cauchy estimates give the $b$th $w$ derivative a factor $(1+|s|)^{2b}$. A finite sphere atlas and the finite distribution order prove (47.1), including at the axis. Normal holomorphy proves entire even dependence.

For a late-degree identity $G_e(s_*+k)=A(s_*+k)H_e(s_*+k)$, choose the starting degree $s_*$ far right of all poles. The sampling difference $F(z)=G_e(s_*+z)-A(s_*+z)H_e(s_*+z)$ is holomorphic near $\operatorname{Re}z\ge0$, vanishes at all nonnegative integers, and has polynomial growth times exponential type $\theta_2<\pi$. Divide by $(z+2)^J$ with $J$ large enough to absorb the polynomial; its zero is outside this half-plane and $|z+2|$ is comparable to $1+|z|$ there. Apply exactly the pinned bounded sine-quotient proof. It gives $F=0$. Meromorphic continuation and evenness then give $(A(s)-A(-s))H_e(s)=0$ on the common strip. A noneven multiplier implies $H_e=0$. Applying the addition theorem at physical degrees for all axes in the open set, then analytic uniqueness for each harmonic projection, gives $h=0$. This repeats neither the harmonic sampling proof nor its adaptive-prior companion.

Now let $n=6$, $\nu=2$, and $\mathcal L=-\Delta_\Sigma$ on the unit sphere. From the supported corrected components in Lemma 45.2 form finite-order supported distributions

$$
F_b=C_L^{-1}\sum_{a\in L}Y_a\mathcal L^b\widetilde a_a,\qquad b\ge0.
$$

The exterior corrections have only finitely many spherical degrees even after differentiation. For a polynomial $P(X,Y)=\sum_{a,b}P_{ab}X^aY^b$, the supported distribution $\sum P_{ab}\mathcal L^aF_b$ has, in every sufficiently large degree, the exact multiplier

$$
\sum_{j\in J}c_j(s)I_j(s)P(s^2-4,(s+j)^2-4).
\tag{47.2}
$$

These are local differential operators used only in uniqueness, so no extra regularity of $h$ or new observation is assumed.

**Lemma 47.2 (Exact branch separation).** Put

$$
Q_k(X,Y)=(Y-X-k^2)^2-4k^2(X+4)\quad(k\ge1),\qquad Q_0(X,Y)=Y-X.
\tag{47.3}
$$

On $X=s^2-4,Y=(s+j)^2-4$, $Q_k$ vanishes identically precisely on $j=\pm k$. If $L$ is even, $P=\prod_{k\in J,\ k>0}Q_k$ retains just $j=0$, with nonzero even rational prefactor. If $L$ is odd, $P=\prod_{k\in J,\ k>1}Q_k$ retains just $j=\pm1$. If every retained multiplier realized by $P$ and $(Y-X-1)P$ were even, it would force $I_1(s)=I_{-1}(-s)$. In the even case evenness forces $I_0(s)=I_0(-s)$. Empty products equal one.

*Proof.* On a branch, $Q_k=(2sj+j^2-k^2)^2-4k^2s^2$, whose $s^2$ coefficient is $4(j^2-k^2)$. The claimed vanishing and survival follow exactly. Nonzero prefactors follow from Lemma 46.1. For odd $L$, denote the retained weighted terms by $X_+(s),X_-(s)$. The two realized multipliers are $X_++X_-$ and $2s(X_+-X_-)$. If both are even, their sum and difference equations give $X_+(s)=X_-(-s)$. Reflected rational prefactors coincide by $c_j(-s)=c_{-j}(s)$ and the reflected branch coordinates. Cancel the nonzero meromorphic prefactor. For even $L$, the retained branch coordinates and $c_0$ are even and give the same conclusion for $j=0$.

## 48. Reflection continuation at every radial zero

**Lemma 48.1 (Nonzero dimension-six reflection defect).** For the retained $j=0$ when $L$ is even or $j=1$ when $L$ is odd, $I_j(s)\ne I_{-j}(-s)$ as meromorphic functions. This holds for every radial index of the angular block.

*Proof.* Put $a=L+2$, $p=a-j$; both are positive integers and $p\ge2$. To distinguish radial order from sample size, $a$ here denotes the outgoing Bessel order. Write $D_v(s)=E_s(v,1)$, $F_L(\rho)=\rho^Lf(\rho^2)$, and

$$
W_\epsilon(s)=\int_0^1\rho^{2s+\epsilon j+L+1}
 f(\rho^2)E_s(-\kappa,\rho)E_{s+\epsilon j}(\Lambda,\rho)\,d\rho,
\quad \epsilon\in\{+1,-1\}.
\tag{48.1}
$$

Thus $I_{\epsilon j}(s)=W_\epsilon(s)/[D_{-\kappa}(s)D_\Lambda(s+\epsilon j)]$ initially far right. The series $E$ is normally convergent on compact sets of complex order and radius. If $b_{\epsilon,k}(s)$ are the Taylor coefficients in $\rho^2$ of the three final factors, subtract the first $N$ terms inside the integral and add

$$
\sum_{k=0}^{N-1}\frac{b_{\epsilon,k}(s)}{2s+\epsilon j+L+2+2k}.
\tag{48.2}
$$

The remainder integral is holomorphic for $\operatorname{Re}s>-(\epsilon j+L+2)/2-N$, by dominated integration on compact subsets. Arbitrary $N$ gives a consistent meromorphic continuation to all orders.

For $\epsilon=-1$ at $s=-p$ the only possible singular denominator corresponds to $k_0=p+(j-L)/2-1=p/2$, a nonnegative integer with $k_0\le p-1<a$. For $k\le k_0$ every summand in $b_{-,k}$ contains both $1/\Gamma(s+b+1)$ and $1/\Gamma(s-j+c+1)$ with $0\le b,c\le k$. Both vanish at $-p$, since $b\le p-1$ and $c\le a-1$. These coefficients vanish to at least second order. The possible simple integration pole is removable with value zero. Choose $N=k_0+1$; the remainder integral is holomorphic near $-p$ and its value there equals the ordinary full-product integral, since all subtraction coefficients vanish pointwise. This justifies evaluation and subsequent differentiation at the simultaneous denominator zeros.

Shifting the entire series at negative integer order gives the exact identity

$$
E_{-b}(v,\rho)=(-v/4)^b\rho^{2b}E_b(v,\rho),\qquad b\in\mathbb Z_{\ge0}.
\tag{48.3}
$$

The incoming $D_{-\kappa}(p)$ is nonzero and its radial factor has fixed positive sign: $p\ge\nu=2$ corresponds to a nonnegative angular degree. A first radial zero at or before radius one would give a Dirichlet eigenfunction on a smaller ball at $-\kappa<\lambda_1(B)$, contradicting the first-eigenvalue variational bound and domain monotonicity. The regular factor is positive at the origin, so it remains positive. Also $D_{-\kappa}(-p)=(\kappa/4)^pD_{-\kappa}(p)\ne0$, using $\kappa\ne0$. Define $J_+(s)=W_+(s)/D_{-\kappa}(s)$ and $J_-(s)=W_-(s)/D_{-\kappa}(s)$ near the relevant points. Because $F_L=C\rho^LE_a(\Lambda,\rho)$ for fixed real $C\ne0$, $J_+(p)\ne0$: its integrand has the sign of $C$, with an incoming positive factor and the outgoing factor squared. It remains nonzero when the eigenfunction has interior radial nodes. The reflected powers match, since $-2p-j+1+2p+2a=2p+j+1$, so (48.3) gives

$$
J_-(-p)=(-\Lambda/4)^aJ_+(p),\qquad
D_\Lambda(a)=D_\Lambda(-a)=0.
\tag{48.4}
$$

If $I_j(s)=I_{-j}(-s)$, the meromorphic identity extends from the common strip by (48.2). Cross multiplication gives a holomorphic identity near $p$,
$J_+(s)D_\Lambda(-s-j)=J_-(-s)D_\Lambda(s+j)$.
Differentiating at $p$ and using (48.4) would force
$-D_\Lambda'(-a)=(-\Lambda/4)^aD_\Lambda'(a)$.
But with $q=\sqrt\Lambda>0$, $D_\Lambda(s)=(2/q)^sJ_s(q)$ and the order connection formula
$J_{-s}(q)=\cos(\pi s)J_s(q)-\sin(\pi s)Y_s(q)$ give

$$
-D_\Lambda'(-a)-(-\Lambda/4)^aD_\Lambda'(a)
=-\pi(-1)^a(q/2)^aY_a(q)\ne0.
\tag{48.5}
$$

Here $J_a(q)=0$, and $J_a(q)Y_a'(q)-J_a'(q)Y_a(q)=2/(\pi q)$ proves the asserted nonvanishing. Thus the reflected identity is impossible at every radial zero. Lemma 47.2 supplies at least one noneven realized multiplier. Lemma 47.1 then forces $h=0$ if $B_1h=0$. Together with Lemma 46.2, this proves injectivity of $B_1$ in every $n\ge3$, with the full eigenspace and all original control quantifiers.

## 49. Simultaneous recovery, one frequency, and the adaptive raw lower

**Lemma 49.1 (Finite physical recovery with one common frequency).** Every finite combination of $B_1$-adjoint product vectors can be regrouped into at most $d$ permitted products with finite known real coefficients. For each sample size one common nonzero gap can control all finite-coordinate errors simultaneously.

*Proof.* Injectivity gives density of the adjoint product span in the real Hilbert space $X$. To see that these are actual tests, use (45.4); products separate the range of $B_1$ in $\operatorname{ran}P_D\otimes\operatorname{ran}Q_N$. Fix a real physical orthonormal basis $f_1,\ldots,f_d$ of $\operatorname{ran}P_D$. Expand and regroup the first factors of any finite test combination; it becomes $\sum_{i=1}^df_i\otimes g_i$, with $g_i\in\operatorname{ran}Q_N$. Normalize each nonzero factor, retaining its finite real scalar, and omit zero terms. All factors are supported in the original measured patches and normalized in $dS$. The original cutoffs equal one there. More generally, dividing by a known nonvanishing cutoff on these fixed subpatches before normalization gives the identical effective test and a finite known scalar, rather than changing the experiment.

Take the $p_\ell\asymp\ell^{n-1}$ real physical orthonormal harmonics through degree $\ell$, and their coefficient vectors $u_j=P_XY_j$. For each $j$ choose a finite adjoint approximation within $\varepsilon=\ell^{-r}/\sqrt{p_\ell}$, then regroup as above. Use independent readings for every occurrence, at most $dp_\ell$ in all. With normalized tests $f_{ji},g_{ji}$ and their finite coefficients $b_{ji}$, define

$$
\widehat\theta_j=\sum_i b_{ji}\frac{tY_{ji}}{\gamma(\Lambda+t)},\qquad
W^2=\sum_j\left(\sum_i|b_{ji}|\right)^2<\infty.
\tag{49.1}
$$

The coordinate approximation contributes squared aggregate bias at most $p_\ell M^2\varepsilon^2=M^2\ell^{-2r}$. Lemma 45.1 bounds the squared aggregate physical remainder bias by $C^2t^2M^2W^2$ and the total variance by $C^2t^2\sigma^2W^2$, since $\sum_{j,i}|b_{ji}|^2\le W^2$. Choose one $t>0$ inside the fixed permissible punctured interval with

$$
t\max\{1,W\}\le c\frac{M}{M+\sigma}\ell^{-r}.
\tag{49.2}
$$

This deterministic choice follows the entire finite list, depends only on the known model, $m,r,M,\sigma$, and is independent of $h$, outcomes and any private seed. All terms are then at most a fixed multiple of $M^2\ell^{-2r}$. The physical Sobolev tail has the same bound. Reconstruct $\sum_j\widehat\theta_jY_j$, choose $dp_\ell\le m$ with $\ell\asymp m^{1/(n-1)}$, and ignore leftover readings at that same frequency. Small $m$ use the zero estimator. This proves the upper in Theorem 44.1. Density makes no claim about uniform fit coefficients; the unrestricted choice of $t$ is what accommodates their finite size.

*Application of the pinned adaptive spherical-prior lemma.* Fix before the seed a smooth, real, mean-zero, interior-cap bump space $V_m$ of dimension $q_m>2m$, with the lemma's inverse bound $\|v\|_r\le C_rm^{r/(n-1)}\|v\|_2$. Its uniform spherical prior of radius $\rho_m=c_rMm^{-r/(n-1)}$ lies in the original smooth truth class. At every nonresonant predictable frequency an actual raw reading restricts to a real linear functional on $V_m$, of arbitrary finite gain, plus independent absolute Gaussian noise. The lemma's adaptive exact linear oracle simulates this full noisy strategy by generating those same noises and histories, including frequency choices and private seed. Its posterior residual squared radius after at most $m$ linear readings has expectation at least $\rho_m^2(q_m-m)/q_m$. Hence the raw Bayes and minimax squared risks are at least $cM^2m^{-2r/(n-1)}$. The prior is fixed before the strategy's seed; no post-seed adversary or filtered-data lower is substituted. This proves both the frequency-adaptive and sample-adaptive lower and completes Theorem 44.1.

## 50. Review attribution and the remaining boundary

The [claim-specific input manifest](../calderon-arbitrary-raw-20261204/input-manifest.json) preserves exact proof sources, hashes and original locations. The [independent Codex audit](../calderon-arbitrary-raw-20261204/independent-audit.txt) and [result envelope](../calderon-arbitrary-raw-20261204/independent-result.json) approved the every-resonance theorem with a **two-frequency** realization: $4tY_{\Lambda+2t}/\gamma(\Lambda+2t)-tY_{\Lambda+t}/\gamma(\Lambda+t)$ cancels $A$ exactly, converges to $B$, and has variance $O(\sigma^2t^2)$. Its rank bound was at most $4d$ readings per fitted coefficient. The exact [independent algebra and numerical calculation records](../calderon-arbitrary-raw-20261204/independent-calculations.json) preserve the checks used in that audit, including second radial zeros with negative admissible $\kappa$; they support the derivation and do not replace proof.

The subsequent [Pro analysis](../calderon-arbitrary-raw-20261204/pro-analysis.txt) endorsed the exact branch selectors and the one-sided residue algebra but explicitly withheld full approval pending analytic continuation, distribution-type, physical-remainder and simultaneous-fit details. It is not represented as approving the repaired manuscript. The later [author repair](../calderon-arbitrary-raw-20261204/audit-repairs.txt) supplies those details. The publication author independently verified and incorporated them in §§45–49, together with the later [one-sided improvement](../calderon-arbitrary-raw-20261204/one-sided-residue-probes.txt). The single-frequency upper is therefore an author-verified improvement of the independently approved two-frequency theorem, not a claim that the independent reviewer read that later construction. The author's [finite calculation check](../calderon-arbitrary-raw-20261204/author-check.json) is additional evidence, not an independent review or a replacement for the proofs above.

This is repo-derived mathematical prose. No Lean declarations, kernel certification or literature-priority certification are claimed. The fixed admissible nonzero first frequency, physical cap measures, original cutoffs, smooth pre-seed truth class, normalized real product rule and fixed absolute noise are retained. There are no measurements at the eigenvalue itself. Quantitative sufficient or necessary detuning versus sample size, restrictions from finite frequency precision, and a uniform finite-amplitude nonlinear likelihood remain open. The exact-volume realizations remain direction-dependent tangents. Historical scope statements in previous appends retain their original time reference; this append extends the ground-only raw theorem without modifying its bytes or duplicating its sampling and prior lemmas.

## 追加锚（本行以下为增补区）

## 51. Zero first parameter in the same physical raw experiment

This append extends Theorem 44.1 of [Theory #412, §§44–50](https://github.com/the-omega-institute/trureturing-source-theories/blob/d8867320a92151da3844a3634298850af9fa5275/docs/develop/theory/CALDERON_CAP_LOGARITHMIC_STABILITY.md#44-every-fixed-isolated-resonance-with-one-common-raw-frequency) to $\lambda_0=0$, and supplies a necessary detuning for its sharp rate. It preserves the full earlier theorem for nonzero admissible $\lambda_0$ by reuse. The physical geometry, measures, caps, cutoffs, smooth supported mean-zero class $\mathcal H_r(M)$, scalar or separately specified zero-patch-scale flux convention, and actual linearized operator are exactly those of §44 and §§25–29. Set $\kappa=4\lambda_0/(n-2)=0$, so $E_0h$ is the harmonic extension. The original strict admissibility becomes $\lambda_1(B)>0$, which holds. Fix $n\ge3$, $r,M,\sigma>0$ and one positive isolated Dirichlet eigenvalue $\Lambda$ with its entire finite-dimensional eigenspace, including mixed angular multiplicity and every radial index. Choose the fixed isolated disk avoiding $0=\lambda_0$ and query only its nonresonant real frequencies. Constants depend on this fixed instance; no uniformity over varying eigenvalues is asserted.

The actual readings remain

$$
Y_i=\langle T_{\mu_i}h,f_i\otimes g_i\rangle_{L^2(D\times N,dS_xdS_y)}+\sigma\xi_i,
\quad T_\mu=\frac{-4\mu}{n-2}K_\mu,\quad \xi_i\stackrel{\rm iid}{\sim}N(0,1).
$$

The products are real and normalized in the original physical cap $L^2$ measures (unit norm for nonzero factors, with norm at most one allowed). The fixed absolute Gaussian noise precedes all estimator rescaling. Lower bounds allow arbitrary measurable predictable probes and frequencies and a parameter-independent private seed, with the unknown fixed before that seed; at most $m$ queries can be padded. The raw operator is never queried at $\Lambda$.

**Theorem 51.1 (Sharp raw rate including zero first parameter).** Under the hypotheses above at $\lambda_0=0$, and also under the original nonzero admissibility of Theorem 44.1, for all sufficiently large $m$ the original squared physical $L^2$ minimax risk satisfies

$$
cM^2m^{-2r/(n-1)}\le
\inf_{\mathcal S,\widehat h}\sup_{h\in\mathcal H_r(M)}
\mathbb E_h\|\widehat h-h\|_{L^2(\Sigma,dS)}^2
\le CM^2m^{-2r/(n-1)}.
\tag{51.1}
$$

One deterministic common frequency $\mu_m\ne\Lambda$ for all readings at sample size $m$, selected before outcomes and seed, attains the upper with actual real normalized product probes. The lower allows the full predictable strategies just specified. Frequencies may approach $\Lambda$ arbitrarily closely but remain nonresonant.

*Proof.* For nonzero $\lambda_0$ reuse Theorem 44.1 in full. At zero, the Laurent expansion, physical Gram duals, exterior correction and one-sided mixed filter of Lemmas 45.1–45.2 remain valid: the harmonic extension, Dirichlet inverse, trace maps and regular Laurent bounds are bounded, and $\gamma(\mu)=-4\mu/(n-2)$ is bounded away from zero on the fixed interval near positive $\Lambda$. The angular differential contractions of Lemma 47.2 are independent of $\kappa\ne0$. Lemma 46.2 for $n\ne6$ has nonzero odd coefficient $(n-6)c/(2s)^3$, independent of $\kappa$; its endpoint estimates apply unchanged at zero. Lemma 52.1 below supplies the missing dimension-six reflection defect without the nonzero negative-order normalization used in §48. Thus Lemmas 47.1–47.2 give injectivity of $B_1$ in every dimension. The physical realization and all finite-coordinate risk estimates of Lemma 49.1 now apply verbatim. In particular cutoff division and normalization retain actual probes; at most $\dim U_\Lambda$ products per fitted coordinate suffice, and one deterministic common nonzero $t_m$ controls all finite approximation weights, the $O(|t_m|)$ bias and the $t_m\sigma$ rescaled noise simultaneously. Choosing the harmonic cutoff of order $m^{1/(n-1)}$ gives the upper.

For the lower reuse [Theory #411, Lemma 42.1 and Theorem 42.2](https://github.com/the-omega-institute/trureturing-source-theories/blob/f1d291624c45d1b906ddc90a200492ce63981625/docs/develop/theory/CALDERON_CAP_LOGARITHMIC_STABILITY.md#42-pre-seed-lower-against-arbitrary-adaptive-raw-gain), as applied in §49. The supported smooth mean-zero bump space and its Sobolev inverse bound do not use $\lambda_0\ne0$. Every actual reading is a real linear functional there plus absolute Gaussian noise. The exact adaptive linear oracle simulates the noisy history, including predictable frequencies and the independent seed, regardless of finite gain. Its sphere-prior residual risk gives precisely the lower in (51.1). This retains the original truth class and fixes the prior before the seed.

## 52. Dimension-six zero-case endpoint expansion

Use unit-radius notation as in §§46–48; rescaling $B_R$ replaces the eigenvalue by $R^2\Lambda>0$ and changes only fixed constants. Keep a harmonic block of degree $L$, its actual radial eigenfunction $F_L$, $c=-F_L'(1)\ne0$ (boundary ODE uniqueness), $a=L+2$, $x=-\log\rho$, and $w(x)=e^{-2x}F_L(e^{-x})$. For $j\in\{-L,-L+2,\ldots,L\}$ set $D=2s+j$. The harmonic incoming factor at $\kappa=0$ is exactly one. In the notation of §46,

$$
I_j(s)=\int_0^\infty e^{-Dx}w(x)q(x)\,dx,\qquad
q(x)=\frac{U_{s+j}(\Lambda,e^{-x})}{U_{s+j}(\Lambda,1)}.
$$

**Lemma 52.1 (Zero-case reflection defect through order five).** On $s=iu$ as $|u|\to\infty$,

$$
\begin{aligned}
I_j(s)&=\frac{c}{D^2}+\frac{(a^2+\Lambda)c}{D^4}
 -\frac{(6+2j)\Lambda c}{D^5}+O(|D|^{-6}),\\
I_j(s)-I_{-j}(-s)&=-\frac{12\Lambda c}{D^5}+O(|D|^{-6}).
\end{aligned}
\tag{52.1}
$$

There is no $D^{-3}$ term. In particular the retained $j=0$ branch for even $L$, or pair $j=1,-1$ for odd $L$, has a nonzero reflected defect at every radial index.

*Proof.* The radial ODE gives $w''=(a^2-\Lambda e^{-2x})w$, hence

$$
(w,w',w'',w''',w'''')(0)=(0,c,0,(a^2-\Lambda)c,4\Lambda c).
$$

The first two nonconstant unnormalized outgoing radial-series terms are

$$
-\frac{\Lambda e^{-2x}}{2(D+j+2)}
+\frac{\Lambda^2e^{-4x}}{8(D+j+2)(D+j+4)}.
$$

Terms of order three and higher, in each fixed $x$ derivative through order six, are $O(|D|^{-3})$. Division by the boundary value yields

$$
q(0)=1,\quad q'(0)=\frac{\Lambda}{D}-\frac{(j+2)\Lambda}{D^2}+O(|D|^{-3}),
\quad q''(0)=-\frac{2\Lambda}{D}+O(|D|^{-2}),\quad q'''(0)=O(|D|^{-1}).
$$

In $q'$, the apparent quadratic term $-\Lambda^2/(2D^2)$ cancels the inverse-normalization contribution $+\Lambda^2/(2D^2)$. For $f=wq$ the endpoint derivatives are

$$
\begin{aligned}
f(0)&=0,& f'(0)&=c,\\
f''(0)&=2c\Lambda/D-2(j+2)c\Lambda/D^2+O(|D|^{-3}),\\
f'''(0)&=(a^2-\Lambda)c-6c\Lambda/D+O(|D|^{-2}),\\
f''''(0)&=4\Lambda c+O(|D|^{-1}),& f'''''(0)&=O(1).
\end{aligned}
$$

Six integrations by parts give the first expansion. The contributions to $D^{-5}$ are $-2(j+2)$, $-6$, and $+4$ times $\Lambda c$. For rigor on the imaginary axis, each differentiated radial-series term of index $b\ge1$ is bounded by a fixed constant times $b^6(\Lambda/4)^b/(b!|u|^b)$, and the boundary denominator is $1+O(|u|^{-1})$. The derivatives of $w$ decay as $e^{-(L+2)x}$. Thus the sixth-derivative remainder has a uniform weighted $L^1$ bound, including negative $j$: $|e^{-Dx}|=e^{-jx}$ and $L+2+j\ge2$. All infinity endpoint terms vanish. The fifth endpoint term and integrated sixth derivative contribute $O(|D|^{-6})$.

Reflection sends $(s,j,D)$ to $(-s,-j,-D)$, with $a$ fixed. The even terms cancel and the two order-five coefficients sum to $-12\Lambda c$, proving (52.1). The normalized quotient has meromorphic continuation directly at zero incoming parameter. No division by the vanishing negative-order incoming normalization of §48 is needed.

To connect this calculation to injectivity, reuse exactly the polynomials in the incoming and outgoing sphere Laplacians of Lemma 47.2. They annihilate unwanted branch pairs. For even $L$ the retained central prefactor is nonzero and even. For odd $L$, evenness of both retained combinations $X_++X_-$ and $2s(X_+-X_-)$ would force $X_+(s)=X_-(-s)$. The reflected rational prefactors agree, so this would give $I_1(s)=I_{-1}(-s)$, contrary to (52.1). The finite exterior corrections remain finite harmonic sums under these fixed differential operators. The finite-order supported-distribution bound and late-sample uniqueness of Lemma 47.1 therefore apply with no added regularity of $h$. This establishes precisely the selector needed in Theorem 51.1 for full finite multiplicity.

## 53. Necessary detuning for the sharp polynomial rate

**Theorem 53.1 (Necessary floor, including predictable strategies).** In the fixed physical experiment of Theorem 51.1, write $d_\Sigma=n-1$. Suppose a family of strategies satisfies, uniformly over all histories and its parameter-independent private seed, $|\mu_i-\Lambda|\ge\omega_m>0$ for every queried frequency. Its worst-case squared risk $R_m$ satisfies

$$
R_m\ge cM^2\left[\max\left\{1,\log\frac{CM\sqrt m}{\sigma\omega_m}\right\}\right]^{-2r},
\qquad R_m\ge c'M^2m^{-2r/d_\Sigma}.
\tag{53.1}
$$

Consequently, if $R_m\le C_*M^2m^{-2r/d_\Sigma}$ for all sufficiently large $m$, then

$$
\log(1/\omega_m)\ge c_*m^{1/d_\Sigma}-\tfrac12\log m-C_0.
\tag{53.2}
$$

Every predetermined single-frequency design attaining that rate therefore has $|\mu_m-\Lambda|\le\exp(-c_1m^{1/d_\Sigma})$ for all sufficiently large $m$. With floor $\omega_m=\exp(-m^\alpha)$, $\alpha>0$, the combined lower is at least $c_\alpha M^2m^{-2r\min(\alpha,1/d_\Sigma)}$ for large $m$.

*Proof.* Apply [Theory #410, Theorem 31.1](https://github.com/the-omega-institute/trureturing-source-theories/blob/9993323060de3dbe5dee8d78166f345db69366f9/docs/develop/theory/CALDERON_CAP_LOGARITHMIC_STABILITY.md#31-original-raw-frequency-gap-lower-with-amplification-exponent-one). Its hypotheses are the same isolated punctured interval, true cap class, actual physical multiplier, real unit product probes and fixed absolute Gaussian noise. At zero first parameter all its harmonic-extension and regular-cap estimates remain bounded, and $\gamma$ remains nonzero near $\Lambda$. Its finitely constrained alternatives kill the whole double residue and leave raw separation $CM\omega_m^{-1}e^{-ck}$, including finite eigenspace multiplicity. The known menu can be taken to be the entire allowed interval outside the floor; no finite menu or deterministic frequency policy is required. At a common transcript argument the predictable probes and frequencies coincide in the two conditional densities. With alternatives fixed before the seed, the Gaussian entropy chain is bounded by $mC^2M^2\omega_m^{-2}e^{-2ck}/(2\sigma^2)$. Thus the original proof, including its common pre-seed alternatives, gives the first inequality of (53.1), absorbing ceiling and fixed constants. The sphere-prior lower reused in Theorem 51.1 gives the second.

Combining the first bound with the asserted sharp upper forces the maximum logarithm to be at least a positive constant times $m^{1/d_\Sigma}$. For large $m$ it exceeds one; expanding that logarithm gives (53.2). In a predetermined common-frequency design take $\omega_m=|\mu_m-\Lambda|$ and absorb $\tfrac12\log m+C_0$ into half the leading term. For the exponential floor, $m^\alpha$ dominates $\log m$, giving the exponent $2r\alpha$ from the first bound; combine with the second to obtain the stated minimum. This is a restriction on a uniform floor or, for a deterministic single frequency, on its actual gap. For an adaptive policy it does not assert that every history must attain a small gap.

## 54. Sources and outstanding quantitative sufficiency

The byte-preserved [zero-parameter proof](../calderon-zero-detuning-20261205/zero-first-parameter.txt), [independent audit](../calderon-zero-detuning-20261205/independent-audit.txt), and [exact necessary-detuning supplement](../calderon-zero-detuning-20261205/required-detuning.txt) supply this append. The audit approves the physical linearized unrestricted-frequency zero-case theorem and independently recomputes the dimension-six expansion, including the negative-shift weighted remainder. The detuning supplement is a separate deduction from the pinned quantitative floor lower; it is not attributed to that audit. The full earlier theorem, supported angular uniqueness, physical one-frequency estimator and ground adaptive lower are reused with the hypotheses checked above. This is repo-derived mathematical prose, with no new Lean/kernel certification or literature-priority claim.

The unrestricted upper permits a sufficiently small gap after all finite approximation weights are known. It gives no quantitative bound on those weights and therefore does not establish sufficiency of the necessary exponential scale in (53.2). Quantitative sufficiency, finite frequency precision, and uniform finite-amplitude nonlinear inference remain outstanding. All observations here are actual linearized tangent readings; direction-dependent exact-volume realizations do not establish a nonlinear likelihood theorem. Historical scope statements in §§44–50 retain their original time reference; this append extends them without changing their bytes or atom identities.

## 追加锚（本行以下为增补区）

## 55. Ground cap normal operator and the exact supported space

This append uses [Theory #414, §§51–54](https://github.com/the-omega-institute/trureturing-source-theories/pull/414) at manuscript revision `38b4db6961f0962ca7a6c9a1b950d56fe9a1ea02` (whole-file SHA256 `028542d0c4b3f5a12a06b5b89d4f97f31832c09ab5e78ac9078308aa8a5591b9`). The necessary exponential detuning is already Theorem 53.1. The new assertions below are deterministic spectral reductions, a compact analytic obstruction, and a full-residue statistical equivalence; neither inverse-log upper estimate is proved.

Fix the physical ball $B_R^n$, $n\ge3$, $d=n-1$, original caps $D=\{R\omega:\omega_n>3/4\}$, $N=\{R\omega:\omega_n<-3/4\}$ and support $K=\{R\omega:\omega_1\ge\sqrt3/2\}$. Use physical surface measure throughout. Fix the ground eigenvalue $\Lambda=\lambda_1(B_R)$, $\kappa=4\lambda_0/(n-2)$, $\Lambda>\max(\lambda_0,-\kappa,0)$, including $\lambda_0=0$ by §§51–52. The real punctured interval $0<|t|<t_0$ is fixed sufficiently small that its closed regular disk has no other spectrum. All constants may depend on this instance, $r>0$ and fixed positive budgets $M,\sigma$; no uniformity over changing geometry, parameters, noise or budgets is asserted. Original physical cutoffs equal one on the measured caps.

Let $X$ be the real mean-zero supported subspace of $L^2(\Sigma)$, $\Sigma=\partial B_R$. Define $G$ to be exactly the $H^r(\Sigma)$ closure of real smooth interior-$K$ supported mean-zero controls, with the physical spectral norm (34.2), and $J:G\to X$ inclusion. Then $\|J\|\le1$, $J$ is compact and has dense range. The statistical truth class is the original smooth radius-$M$ class, not a purported larger supported Sobolev space. No extra density assertion at half-integral orders is used.

Write $\phi>0$ for the volume-unit ground state, $\psi=\phi'(R)<0$ for its constant outward unit normal derivative, $z=E_\kappa h$, $a_h=-\partial_\nu S_\Lambda[z\phi]$, and $Ah=a_h$ on whole-sphere mean-zero functions, with degree-zero coefficient zero. Put $b=\|\psi\|_{L^2(D)}$, $f_0=\psi/b$ on $D$, $Qv=v-|N|^{-1}\int_Nv\,dS$, and $Y=QL^2(N)$. The one-sided channel and its exact normal operator are

$$
C h=bQ(Ah)|_N,\qquad
N_C=C^*C=b^2P_X A R_N^*Q R_N A|_X,
\tag{55.1}
$$

where $R_N$ is restriction, its adjoint is zero extension and $P_Xu=1_K(u-|K|^{-1}\int_Ku\,dS)$. Thus

$$
\langle N_Ch,h\rangle=b^2\left(\int_N|Ah|^2dS-|N|^{-1}\left|\int_NAh\,dS\right|^2\right).
\tag{55.2}
$$

In physical orthonormal harmonics its matrix form is $b^2\sum_{i,j}a_i a_jh_i h_jM_{ij}$, where $M_{ij}=\int_NY_iY_j-|N|^{-1}(\int_NY_i)(\int_NY_j)$; the coefficient sequences retain the original support and mean-zero constraints. In particular this is not the whole-sphere multiplier $A^2$.

**Proposition 55.1 (Physical Bessel coefficient and inverse-image support).** Set $\nu=(n-2)/2$, $s=l+\nu$, and $U_s(v,\rho)=\sum_{j\ge0}(-v\rho^2/4)^j/[j!(s+1)_j]$. For $l\ge1$,

$$
a_l=R\int_0^1\rho^{2s+1}\phi(R\rho)
\frac{U_s(-R^2\kappa,\rho)}{U_s(-R^2\kappa,1)}
\frac{U_s(R^2\Lambda,\rho)}{U_s(R^2\Lambda,1)}\,d\rho
=\frac{R^2[-\phi'(R)]}{4s^2}+O(s^{-3})>0.
\tag{55.3}
$$

Consequently $a_l\asymp(1+l)^{-2}$ and $\|Ah\|_{H^{q+2}}\asymp\|h\|_{H^q}$ for each fixed real $q$ on whole-sphere mean-zero spaces. The exact continuation variable $a=Ah$ satisfies $A^{-1}a\in J(G)$; it is not $a$ that is required to be supported in $K$.

*Proof.* The physical harmonic boundary kernel contributes $R^{-d}$ and radial volume contributes $R^n$, giving the factor $R$. In positive degree the first radial eigenvalue exceeds $\Lambda$, while $-\kappa<\Lambda$, so both boundary-normalized radial factors and $\phi$ are positive. Their absolutely convergent series give $1+O(s^{-1})$ uniformly on $[0,1]$. Taylor expansion gives $\phi(R\rho)=R[-\phi'(R)](1-\rho)+O((1-\rho)^2)$. The leading integral is $R^2[-\phi'(R)]/[(2s+2)(2s+3)]$, and the errors are $O(s^{-3})$. Positivity handles the finitely many remaining degrees and proves the norm equivalences. These whole-sphere statements do not remove cap restriction or the inverse-image support condition.

The pinned supported sampling and non-evenness proof, including §52 at zero first parameter, makes $C$ injective: $Ch=0$ makes $a_h$ constant on $N$ and on the connected analytic exterior of $K$; subtracting that constant leaves the supported-output argument with positive degrees unchanged. This is qualitative uniqueness only. For every real unit $g\in Y$, the actual unit product $f_0\otimes g$ has raw return $Z_t(g)$ satisfying

$$
\frac{tZ_t(g)}{\gamma(\Lambda+t)}=\langle Ch,g\rangle+e_t(h,g)
+\frac{t\sigma\xi}{\gamma(\Lambda+t)},\qquad
|e_t(h,g)|\le C|t|\|h\|_2.
\tag{55.4}
$$

The ground double residue vanishes on $X$; the other simple term is killed by $\int_Ng=0$. The uniform physical Laurent bound and nonvanishing known $\gamma$ give (55.4). Raw noise remains $\sigma^2$ before estimator rescaling.

## 56. One-sided spectral equivalence and actual finite-query risk

**Theorem 56.1 (Exact one-sided inverse criteria).** Put $C_r=CJ$, $H=C_r^*C_r=J^*N_CJ$ and

$$
R_\alpha=J(H+\alpha I)^{-1}C_r^*,\quad
F_\alpha=\alpha(H+\alpha I)^{-1},\quad
\beta_r(\alpha)=\|JF_\alpha\|_{G\to X}.
\tag{56.1}
$$

The following are equivalent, with fixed constants: logarithmic stability

$$
\|Ju\|_2\le C\|u\|_r[\log(e+\|u\|_r/\|C_ru\|)]^{-r};
\tag{56.2}
$$

regularization bias $\beta_r(\alpha)\le C[\log(1/\alpha)]^{-r}$ for all sufficiently small $\alpha$; and real linear maps $V_L:Y\to\operatorname{ran}\Pi_L$ satisfying

$$
\|\Pi_LJ-V_LC_r\|\le CL^{-r},\qquad
\|V_L\|_{\mathrm{HS}}^2\le Cp_L\exp(CL),\quad p_L=\operatorname{rank}\Pi_L\asymp L^d.
\tag{56.3}
$$

The zero-data right side is interpreted as zero. Equivalently, (56.2) is the estimate for $a=Ah$ with $A^{-1}a\in J(G)$ obtained by replacing its left norm by $\|a\|_{H^2}$, source norm by $\|a\|_{H^{r+2}}$ and datum by $\|Qa|_N\|_2$.

*Proof.* Functional calculus gives $J-R_\alpha C_r=JF_\alpha$, $\|R_\alpha\|\le(2\sqrt\alpha)^{-1}$, $\|C_rF_\alpha\|\le\sqrt\alpha/2$, and $\|F_\alpha\|\le1$. Injectivity gives strong convergence $F_\alpha\to0$; compactness of $J$ and selfadjointness of $F_\alpha$ give $\beta_r(\alpha)\to0$, without a rate. To obtain the stated rate from (56.2), split into $\|F_\alpha u\|_r\le\alpha^{1/4}\|u\|_r$ and its complement. On the latter the source-to-data ratio is at least $2\alpha^{-1/4}$; on the former use $\|J\|\le1$. This avoids assuming monotonicity of the homogeneous logarithmic expression. Conversely set $q=\|C_ru\|/\|u\|_r$ and $\alpha=q$ for small $q$ in the identity: the normalized error is at most $C[\log(1/q)]^{-r}+\sqrt q/2$. Bounded $q$ are harmless. The bias criterion gives (56.3) using $V_L=\Pi_LR_{e^{-aL}}$, since $\|\Pi_LR_\alpha\|_{\mathrm{HS}}^2\le p_L/(4\alpha)$. Conversely the harmonic tail and (56.3) imply $\|Ju\|\le CL^{-r}\|u\|_r+Ce^{C'L}\|C_ru\|$; take $L$ a small fixed multiple of $\log(1/q)$. Proposition 55.1 proves the output formulation with its exact inverse-image constraint.

For physical harmonics $Y_j$ through degree $L$, take $v_j=R_\alpha^*P_XY_j$, normalize each nonzero $v_j$ to $g_j$, and collect one fresh reading of $f_0\otimes g_j$ at the same real $\Lambda+t$. Applying the known coefficient $\|v_j\|t/\gamma(\Lambda+t)$ after collection gives an estimator with

$$
\sup_{h\in\mathcal H_r(M)}\mathbb E_h\|\widehat h-h\|_2^2
\le C\left[M^2L^{-2r}+M^2\beta_r(\alpha)^2+
 t^2(M^2+\sigma^2)p_L/\alpha\right].
\tag{56.4}
$$

Indeed the simultaneous residue bias is $M\beta_r(\alpha)$, the tail is $O(ML^{-r})$, and the sum of squared physical weights is at most $p_L/(4\alpha)$. Use (55.4) for the deterministic remainder and fresh Gaussian variance; no independence of deterministic errors is needed. Under the equivalent conditions take $\alpha=e^{-aL}$ and $t=e^{-bL}$, $b>a/2$, with maximal $p_L\le m$. This yields $O(M^2m^{-2r/d})$ for every $r>0$ with one real unit product per coordinate. This sufficiency is conditional on the unproved upper (56.2).

The open bias upper is also exactly the quadratic-form inequality

$$
\alpha^2J^*J\le C[\log(1/\alpha)]^{-2r}(H+\alpha I)^2
\tag{56.5}
$$

on $G$, by congruence with $H+\alpha I$. No commutation of the Sobolev Riesz map with cap restriction is assumed.

## 57. Uniform analytic rows and the compact analytic barrier

**Lemma 57.1 (Uniform control rows on the original caps).** On every fixed small control cube compactly inside $K$, the input-boundary row of $C$ has a common complex polydisk and a bound uniform over the whole measured cap. The regular-product rows have the same property on a finite cover of $K$, uniformly for all $|t|\le t_0$.

*Proof.* This is the separated-row estimate of the pinned §§25–29,45 with its trace justification made explicit. For $y\in N$, set $F_y(X)=\phi(X)P_\Lambda^{\rm reg}(X,y)$ and $u_y=(-\Delta+\kappa)_D^{-1}F_y$. The ground state obeys $|\phi(X)|\le C\operatorname{dist}(X,\Sigma)$. The exact regular Poisson bound (26.1) therefore gives

$$
|F_y(X)|\le C\operatorname{dist}(X,\Sigma)^2|X-y|^{-n}
\le C|X-y|^{2-n}.
\tag{57.1}
$$

This is uniformly integrable. The positive-gap inverse has the uniform $L^1\to L^1$ bound from the positive Green torsion estimate in §§29,45. On a larger collar of the control cube separated from $N$, the regular Poisson solution of (25.4), retaining its finite projection source, and $\phi$ have uniform analytic factorial norms and zero trace. Truncate only near the remote pole $y$. The sources and inverse solutions converge in $L^1$, agreeing with the original source on the collar. Local homogeneous analytic estimates give convergence of normal traces on a smaller collar. For each truncation the inhomogeneous analytic Dirichlet boundary estimate of Lemma 22.1 bounds that trace using the uniform global $L^1$ norm and local analytic source norms. The same factorial bounds and smaller polydisk persist in the limit. Taylor majorization gives uniform holomorphic extension. Green transposition identifies $-\partial_\nu u_y$ with the row of $a_h(y)$. Output mean subtraction, an integral over the fixed real patch with a uniform majorant, preserves holomorphy and the bound; multiply by $b$ for $C$.

A finite cover by separated control collars applies to all of compact $K$. For the regular product use $P_{\Lambda+t}^{\rm reg}(X,x)P_{\Lambda+t}^{\rm reg}(X,y)$: near either remote source the other factor is $O(\operatorname{dist}(X,\Sigma))$ by separation, giving the same integrable majorant in two pole neighborhoods. The pinned regular resolvent estimates are uniform on the closed disk. This proves the asserted uniformity, not just pointwise analyticity.

**Proposition 57.2 (Analytic moment obstruction).** There are smooth real interior-$K$ supported mean-zero $h_k$ with $\|h_k\|_2=1$, $\|h_k\|_{H^q}\le C_qk^q$ for every fixed $q\ge0$, and $\|Ch_k\|\le Ce^{-ck}$. Consequently no finite-order elliptic lower bound $\langle N_Ch,h\rangle\ge c_s\|h\|_{H^{-s}}^2$, no positive Hölder conditional stability, and no inverse-log exponent larger than $r$ with homogeneous $H^r$ source norm hold. Moreover

$$
\beta_r(\alpha)\ge c[\log(1/\alpha)]^{-r},\qquad
\|U_L\|\ge c_Be^{c_BL}
\tag{57.2}
$$

for every bounded linear reconstruction with $\|J-U_LC_r\|\le BL^{-r}$, $B$ fixed.

*Proof.* Shrink one interior cube into a polydisk of Lemma 57.1. Taylor degree $k$ has $P_k=\binom{k+d}{d}$ monomials and uniform remainder $Ce^{-ck}$. Place $2P_k$ disjoint normalized smooth bumps at scale $k^{-1}$ there. Their span satisfies the stated inverse Sobolev bounds by disjoint-support integer differentiation and interpolation. Impose the $P_k$ moments $\int h(u)u^\beta\,dS=0$, $|\beta|\le k$, and normalize a nonzero null vector in physical $L^2$. The constant moment enforces exact mean zero; physical chart density is retained. Taylor cancellation proves the exponential data bound. Scaling by $M/(C_rk^r)$ gives alternatives in the original smooth truth class. Spectral interpolation gives $\|h_k\|_{H^{-s}}\ge ck^{-s}$, excluding finite-order lower bounds; substitution excludes Hölder stability and logarithmic exponents $p>r$. The inverse identity gives $1\le C_rk^r\beta_r(\alpha)+Ce^{-ck}/(2\sqrt\alpha)$; choose $k$ proportional to $\log(1/\alpha)$ with fixed additive allowance to make the last term at most $1/2$. For reconstruction weights take $k=\lfloor\eta L\rfloor$ with $BC_r\eta^r<1/2$. Then $\|U_LCh_k\|\ge1/2$, proving the second bound. Adding the harmonic tail applies it also to (56.3), so its squared Hilbert–Schmidt weights must grow at least exponentially. These are residue reconstruction barriers, not a new all-strategy raw lower bound.

## 58. Full-residue statistical equivalence, including the critical order

Write $\mathcal Y=L^2(D\times N;\mathbb R)$ and retain the entire ground simple residue

$$
Bh=\psi|_D\otimes a_h|_N+a_h|_D\otimes\psi|_N.
\tag{58.1}
$$

Projection to the injective $C$ proves injectivity of $B$. The actual kernel before the known multiplier has $\mathcal K_{\Lambda+t}=B/t+\mathcal R_t$, with uniformly bounded $\mathcal R_t:X\to\mathcal Y$. This follows on the original full caps from §§26–29,35, not just the smaller rectangles of §45. A strategy is exponentially admissible if some finite constant $K_*>0$, fixed uniformly in $m$, histories and parameter-independent private seed, gives $e^{-K_*m^{1/d}}\le|t_i|<t_0$ for every query. Probes and frequencies may be arbitrary predictable real physical unit products in this whole two-sided menu.

**Theorem 58.1 (Exact full-residue iff).** For $r\ge d/2$ the following are equivalent: full-residue logarithmic stability

$$
\|Ju\|_2\le C\|u\|_r[\log(e+\|u\|_r/\|BJu\|_{\mathcal Y})]^{-r};
\tag{58.2}
$$

existence of an exponentially admissible family with raw minimax squared risk $O(M^2m^{-2r/d})$ on the original smooth class, allowing all predictable probes and frequencies; and existence of such a family using deterministic real unit products and one common deterministic real frequency per sample size, with at most two products per harmonic coordinate. For every $r>0$, (58.2) implies this deterministic sufficiency. The detuning constant is existential; attainment for every prescribed $K_*$ is not claimed.

*Proof of sufficiency.* Use (56.1) with $BJ$ in place of $C_r$. The proof of Theorem 56.1 makes its bias $O(M[\log(1/\alpha)]^{-r})$ under (58.2). Let $g_0=\psi/\|\psi\|_{L^2(N)}$. The range of $B$ lies in the closed orthogonal sum

$$
\mathcal S=(\operatorname{span}\{f_0\}\otimes L^2(N))
\mathbin{\oplus}(f_0^\perp\otimes\operatorname{span}\{g_0\}).
\tag{58.3}
$$

For any coordinate weight $W$, its projection is $f_0\otimes v+u\otimes g_0$ with $u\perp f_0$ and $\|u\|^2+\|v\|^2\le\|W\|^2$. Explicitly $v=\int_DW(x,\cdot)f_0(x)dS_x$, $w=\int_NW(\cdot,y)g_0(y)dS_y$, and $u=w-\langle w,f_0\rangle f_0$. The shared constant component is retained exactly in the first summand. Normalize each nonzero $u,v$ and apply its known norm only after its fresh raw query. Thus every coordinate uses at most two actual real unit products; arbitrary nonproduct weights are not assumed measurable. Combined rescaled variance is $\sigma^2t^2(\|u\|^2+\|v\|^2)/\gamma^2$, and squared remainder is at most $Ct^2\|h\|_2^2(\|u\|+\|v\|)^2\le2Ct^2\|h\|_2^2\|W\|^2$. The bound (56.4) therefore holds for $B$. Choose $\alpha=e^{-aL}$, $t=e^{-bL}$ with $b>a/2$, and maximal $2p_L\le m$. Then $L\asymp m^{1/d}$ and a sufficiently large fixed $K_*$ admits this single positive real detuning. This proves sufficiency for all $r>0$ and also gives an upper on the whole $G$ ball.

*Proof of necessity.* If (58.2) fails, density in the defined completion, homogeneity and continuity give smooth witnesses $\|h_j\|_r=1$, $\eta_j=\|h_j\|_2$, $\delta_j=\|Bh_j\|>0$, with $\delta_j\to0$ and $\eta_j[\log(1/\delta_j)]^r\to\infty$. Strict failure survives smooth approximation; no larger supported Sobolev density is used. Fix the $K_*$ and risk constant of a hypothetical successful family. Take integers $m_j$ with $L_j=m_j^{1/d}\sim\log(1/\delta_j)/(2(K_*+1))$. For each fixed $H_*>0$, set $g_j=H_*L_j^{-r}h_j/\eta_j$. Eventually $\|g_j\|_r\le M$, $\|g_j\|_2=H_*L_j^{-r}$ and $\|Bg_j\|\le M\delta_j$. These two alternatives $0,g_j$ are fixed before histories and seed.

At a common history and seed the actions coincide. Uniformly over the permitted unit products and frequencies their conditional mean difference is at most $C[M e^{K_*L_j}\delta_j+H_*L_j^{-r}]$. Gaussian entropy chain rule therefore bounds transcript KL by $C_\sigma m_j$ times its square. The pole term decays exponentially; the regular term tends to zero when $r>d/2$. At $r=d/2$ the following stronger uniform remainder property is needed and holds:

$$
v_j\rightharpoonup0,\quad \sup_j\|v_j\|_2<\infty
\quad\Longrightarrow\quad
\sup_{|t|\le t_0}\|\mathcal R_tv_j\|_{\mathcal Y}\longrightarrow0.
\tag{58.4}
$$

Here is its proof, rather than an appeal to collective compactness alone. Write $B(\mu)$ for the two cross kernels formed with the regular reduced resolvent, so

$$
\mathcal R_t=\mathcal K_{\Lambda+t}^{\rm reg}
+[B(\Lambda+t)-B(\Lambda)]/t,
\tag{58.5}
$$

extended at zero by the derivative. For a cross factor the reduced-resolvent identity gives $[a_h(\Lambda+t)-a_h(\Lambda)]/t=-\partial_\nu S_{\Lambda+t}S_\Lambda[(E_\kappa h)\phi]$. Its pre-trace map is operator-norm continuous into $H^2(B_R)$ on the closed isolated interval. Normal trace into $H^{1/2}(\Sigma)$ followed by compact embedding into $L^2(\Sigma)$ makes each cross operator compact. A finite operator-norm cover of the interval proves uniform weak-to-strong decay, including at zero. For the regular product, Lemma 57.1 on a finite control cover, with a fixed smooth partition $\chi_a$, gives Taylor approximations with uniform operator error $Ce^{-ck}$. Crucially their input functionals are the same finite set $h\mapsto\int_Kh(z)\chi_a(z)\theta_a(z)^\beta dS_z$, $|\beta|\le k$, for every $t$; coefficient functions in $\mathcal Y$ are uniformly bounded for fixed $k$. A bounded weakly null sequence makes all these functionals vanish uniformly after applying the coefficient maps. First choose $k$ large, then $j$ large. This proves (58.4) for (58.5) on the entire frequency interval. A merely bounded remainder or collectively compact family would not suffice.

Now $v_j=h_j/\eta_j$ has unit norm and $\|Bv_j\|=\delta_j/\eta_j\to0$. Injectivity of $B$ forces every weak subsequential limit to be zero, hence $v_j\rightharpoonup0$. Put $\epsilon_j=\sup_t\|\mathcal R_tv_j\|\to0$. The actual transcript KL is bounded by

$$
C_\sigma\left[m_jM^2e^{2K_*L_j}\delta_j^2
+H_*^2L_j^{d-2r}\epsilon_j^2\right]\longrightarrow0
\tag{58.6}
$$

also at $r=d/2$. The known bounded $\gamma$ only changes constants. Conditional Gaussian variances remain exactly $\sigma^2$; private seed and action kernels cancel. The argument covers all predictable actions and at most $m_j$ queries. Midpoint testing and Pinsker give maximum squared risk at least $H_*^2L_j^{-2r}/16$ eventually. Choose a fixed $H_*$ whose square divided by 16 exceeds the hypothetical fixed upper coefficient including $M^2$, then let $j$ grow. Since $\|g_j\|_r\to0$, admissibility persists, yielding a contradiction. This proves necessity and the iff.

## 59. Attribution and the remaining analytic upper estimates

The source proof, analytic-row supplement and full-residue supplement were prepared on 2026-12-05. The byte-preserved inputs are the [source proof](../calderon-detuning-equivalence-20261205/proof.txt), [uniform analytic rows](../calderon-detuning-equivalence-20261205/analytic-control-rows.txt), [full-residue proof](../calderon-detuning-equivalence-20261205/full-residue-statistical-equivalence.txt), [independent Codex audit](../calderon-detuning-equivalence-20261205/independent-audit.txt) and [Pro audit](../calderon-detuning-equivalence-20261205/oracle-audit.txt). These are repo-derived mathematical arguments, not literature-priority or formal-certification claims. The original external source remains Daudé–Kamran–Nicoleau, arXiv:1701.09056v2, with outward unit normal and zero-extended physical inputs; its fixed-frequency Q5(1) is not this statistical tangent experiment.

ChatGPT Pro reviewed the one-sided physical normal operator, Bessel coefficient, risk bound and three-way spectral equivalence, and approved the moment obstruction conditional on a uniform analytic control-row lemma. Pro explicitly left that trace-uniformity input to be verified; the analytic-row supplement supplies the argument from the pinned §§25–29,45 recorded in Lemma 57.1. Pro is not credited with reviewing the later full-residue statistical iff. A separate independent Codex audit approved that full-residue equivalence, including $r=d/2$, the common input functionals and norm-continuous compact cross remainder, with the exact supported-space and fixed-budget qualifications incorporated above. That audit approves the equivalence, not the deterministic upper estimate.

Both full-residue (58.2) and one-sided (56.2), equivalently its upper bias or quadratic-form inequality (56.5), remain open. Lemma 57.1 closes the uniform-row input to the compact analytic barrier; it supplies neither matching inverse-log upper. Qualitative injectivity yields only vanishing bias. Whole-sphere order-two ellipticity cannot replace the missing supported cap estimate. A proof for an output supported in $K$ would change the constraint $A^{-1}a\in J(G)$ and would not settle it.

Theorem 58.1 makes no necessity claim for $r<d/2$ or for the smaller one-sided channel $C$. Its lower bound uses the entire raw experiment and full residue, whereas full queries retain information outside $C$. Theorem 53.1 already supplies necessary exponential detuning and the unrestricted $m^{-2r/d}$ lower. Conditional sufficiency at that exponential scale is now equivalent to a precise full-residue logarithmic theorem in the stated high-smoothness range; it is not unconditional sharp exponential sufficiency. All results concern the original linearized tangent experiment with fixed budgets, real physical unit products and original cutoffs. Nonlinear finite-amplitude likelihood control and finite frequency precision remain outside these claims. Existing bytes and historical scope statements are preserved.

## 追加锚（本行以下为增补区）

## 60. Joint-residue equivalence at every fixed isolated resonance

This corollary extends the ground full-residue equivalence of §§55–59 at predecessor revision `a4d1cc4fb290db7aa3800929a87f901927fcc1b2` (Theory #420), not its ground-specific Bessel formula. The original physical and zero-first-parameter results are pinned to [Theory #414](https://github.com/the-omega-institute/trureturing-source-theories/pull/414), manuscript revision `38b4db6961f0962ca7a6c9a1b950d56fe9a1ea02`, SHA256 `028542d0c4b3f5a12a06b5b89d4f97f31832c09ab5e78ac9078308aa8a5591b9`. Earlier scope statements retain their historical meaning.

Keep the physical ball, $n\ge3$, $d=n-1$, original disjoint caps, cutoffs, measures, smooth truth class $\mathcal H_r(M)$ and exact completion $G$, inclusion $J:G\to X$, of §§44,51,55. In particular $\kappa=4\lambda_0/(n-2)$ and $\lambda_1(B_R)>\max\{\lambda_0,-\kappa,0\}$; all admissible first parameters, including zero, are retained. Fix any isolated physical Dirichlet eigenvalue $\Lambda$ with its entire real volume-orthonormal eigenspace $\phi_1,\ldots,\phi_q$ (all angular multiplicities and radial indices). Choose a fixed sufficiently small closed isolated disk avoiding $0,\lambda_0$. Constants may depend on this fixed instance, $r,M,\sigma>0$. No uniformity over changing resonances is claimed. Write $\mathcal Y=L^2(D\times N;\mathbb R,dS_xdS_y)$, $z=E_\kappa h$, and $\psi_a=\partial_\nu\phi_a$ with the physical outward unit normal. The true unmultiplied Laurent coefficients are

$$
\begin{aligned}
K_{\Lambda+t}h&=t^{-2}Hh+t^{-1}Bh+R_th,\\
Hh&=\sum_{a,b=1}^q\psi_a|_D\otimes\psi_b|_N\int_{B_R}z\phi_a\phi_b\,dx,\\
Bh&=\sum_{a=1}^q(\psi_a|_D\otimes a_a|_N+a_a|_D\otimes\psi_a|_N),
\qquad a_a=-\partial_\nu S_\Lambda[z\phi_a],\\
\mathcal Dh&=(Hh,Bh)\in\mathcal Y\oplus\mathcal Y.
\end{aligned}
\tag{60.1}
$$

Here $S_\mu=(-\Delta_D-\mu)^{-1}(I-\Pi_\Lambda)$ is the analytic reduced resolvent. Both coefficients, including the double pole, are retained with their original signs and volume integrals. The measured operator remains $T_\mu=\gamma(\mu)K_\mu$, $\gamma(\mu)=4(\lambda_0-\mu)/(n-2)$, known and bounded away from zero on this interval. Every raw reading is the original real physical product pairing plus independent $N(0,\sigma^2)$ noise, before rescaling. The scalar and separately specified zero-patch-scale flux conventions are as in §44. Lemma 45.1 and §§26–29 give (60.1) with $\sup_{|t|\le t_0}\|R_t\|_{X\to\mathcal Y}<\infty$ on the whole original caps. The compact subcaps used for the injective projected channel are only a proof device: projection of $B$ there gives the injective $B_1$ of §§45–48,51–52. Hence $\mathcal D$ is bounded and injective on $X$, also at $\lambda_0=0$.

**Corollary 60.1 (Arbitrary-isolated joint iff).** For each $r\ge d/2$, the conditional estimate

$$
\|Ju\|_2\le C\|u\|_r
\left[\log\left(e+\frac{\|u\|_r}{\|\mathcal DJu\|_{\mathcal Y\oplus\mathcal Y}}\right)\right]^{-r},\qquad u\in G,
\tag{60.2}
$$

with zero-data right side zero, is equivalent to existence of a raw strategy family attaining squared minimax order $m^{-2r/d}$ on the original smooth radius-$M$ class with a fixed finite $K_*>0$ and every queried gap satisfying $e^{-K_*m^{1/d}}\le|t_i|<t_0$. Necessity allows arbitrary measurable predictable randomized physical products and frequencies, selected using the entire past and a parameter-independent private seed. Sufficiency uses predetermined real physical unit products, at most two common opposite frequencies $\Lambda\pm t_m$ per sample size, and at most $6q$ raw readings per fitted harmonic coefficient. Sufficiency holds for every $r>0$. The detuning constant is existential, not every prescribed $K_*$. Estimate (60.2) itself is not proved here.

*Proof: physical sufficiency.* The Hilbert-space proof of (56.1)–(56.4) applies to $\mathcal DJ$ with the same $G,J$. Under (60.2), at $\alpha=e^{-aL}$ its inverse weights $w_j=(u_j,v_j)$ for harmonics through degree $L$ have aggregate squared norm at most $p_L/(4\alpha)$, bias $O(ML^{-r})$, and $p_L\asymp L^d$. No ground positivity or ground coefficient asymptotic is used in that functional-calculus argument.

Let $U_D=\operatorname{span}\{\psi_a|_D\}$ and $U_N=\operatorname{span}\{\psi_a|_N\}$. Each has dimension $q$: a dependent combination would have zero Dirichlet and Neumann data on an open cap and vanish by boundary Cauchy uniqueness. The ranges in (60.1) lie respectively in

$$
\mathcal S_H=U_D\otimes U_N,\qquad
\mathcal S_B=(U_D\otimes L^2(N))\mathbin{\oplus}(U_D^\perp\otimes U_N).
\tag{60.3}
$$

Project $u_j,v_j$ onto these closed spaces; relevant pairings are unchanged and norms cannot increase. Expanding in a real orthonormal basis of $U_D$ expresses the first weight as at most $q$ products. For the second, expand its first orthogonal summand in $U_D$ and its second in $U_N$, obtaining at most $2q$ products. Parseval makes the sum of squared product scales exactly the squared projected norm, separately for each component. Normalize every nonzero factor and retain its known real scale in postprocessing. All factors have the original physical support and $dS$ norm one; the original cutoffs equal one there.

For every product occurrence $p$ take fresh independent raw readings $Z_+,Z_-$ at the same two frequencies, with $\gamma_\pm=\gamma(\Lambda\pm t)$. The exact mean identities are

$$
\begin{aligned}
\mathbb E\frac{t^2}{2}(Z_+/\gamma_++Z_-/\gamma_-)
 &=\langle Hh,p\rangle+\frac{t^2}{2}\langle(R_t+R_{-t})h,p\rangle,\\
\mathbb E\frac{t}{2}(Z_+/\gamma_+-Z_-/\gamma_-)
 &=\langle Bh,p\rangle+\frac{t}{2}\langle(R_t-R_{-t})h,p\rangle.
\end{aligned}
\tag{60.4}
$$

Their variances are exactly $\sigma^2t^4(\gamma_+^{-2}+\gamma_-^{-2})/4$ and $\sigma^2t^2(\gamma_+^{-2}+\gamma_-^{-2})/4$. The two raw variances are equal; their rescaled variances need not be. The simple poles cancel in the sum and the double poles cancel in the difference. Cauchy–Schwarz bounds deterministic product errors without any independence assumption. With fresh noise for each occurrence, the summed squared bias and variance are at most $C_qt^2(M^2+\sigma^2)p_L/\alpha$ for $|t|\le1$. Thus the total risk is bounded by

$$
C\left[M^2L^{-2r}+t^2(M^2+\sigma^2)p_Le^{aL}\right].
\tag{60.5}
$$

There are at most $2(q+2q)p_L=6qp_L$ readings. Choose maximal $L$ with $6qp_L\le m$ and $t=e^{-bL}$, $b>a/2$, for sufficiently large $m$ that both frequencies are in the fixed disk. Then $L\asymp m^{1/d}$, (60.5) gives the upper, and some fixed $K_*$ gives the required floor. Ignore unused readings; the finite initial range uses the zero estimator. The unrestricted adaptive lower of §§49,51 supplies the matching order even under this frequency restriction.

*Proof: the analytic endpoint input.* The actual remainder has the stronger property

$$
v_j\rightharpoonup0\text{ in }X,\quad\sup_j\|v_j\|_2<\infty
\quad\Longrightarrow\quad\sup_{|t|\le t_0}\|R_tv_j\|_{\mathcal Y}\longrightarrow0.
\tag{60.6}
$$

To prove it, let $C(t)$ denote the finite sum of cross kernels using $a_a(\Lambda+t)$. Then $B=C(0)$ and $R_t=K^{\rm reg}_{\Lambda+t}+[C(t)-C(0)]/t$, extended at zero. Multiplication $h\mapsto(E_\kappa h)\phi_a$ is bounded $X\to L^2(B_R)$. The cross divided-difference factor is exactly $-\partial_\nu S_{\Lambda+t}S_\Lambda[(E_\kappa h)\phi_a]$. Its pre-trace operator is norm-continuous into $H^2(B_R)$ on the closed isolated interval. The normal trace into $H^{1/2}(\Sigma)$ followed by the compact inclusion into $L^2(\Sigma)$ is compact. A finite operator-norm cover of the interval proves uniform weak-to-strong decay; tensoring with finitely many fixed $\psi_a$ preserves it. No positivity of the excited reduced resolvent is needed.

For the regular product use the separated-control-collar argument of Lemma 57.1 on a finite cover of all of $K$, with the finite analytic projection source now summed over the entire eigenspace. The exact regular Poisson estimates remain uniform over both full caps and the closed disk. Near either boundary pole the other factor vanishes to first order, so the product has the integrable majorant $C\operatorname{dist}(X,\Sigma)^2|X-x|^{-n}$ (and its $y$ counterpart). The positive-gap incoming inverse $(-\Delta+\kappa)_D^{-1}$, uniform global $L^1$ bounds, truncation and local analytic Dirichlet trace estimates therefore give common input polydisks and uniform factorial bounds, exactly as in §57. Fix a partition $\chi_a$ and charts $\theta_a$ on this finite cover. Taylor degree $k$ then approximates the operator with error $Ce^{-ck}$, uniformly in $t$, using only the common finite input functionals $h\mapsto\int_Kh\chi_a\theta_a^\beta\,dS$, $|\beta|\le k$, with uniformly bounded $\mathcal Y$ coefficient functions. For weakly null $v_j$, these finitely many pairings tend to zero. First fix large $k$, then let $j$ grow. This proves (60.6); mere collective compactness would not. The constant double coefficient contributes no additional remainder. Radial nodes and eigenfunction signs do not alter any of these estimates.

*Proof: necessity for the original adaptive experiment.* Failure of (60.2), homogeneity and the defining smooth density of $G$ give smooth admissible directions with $\|h_j\|_r=1$, $\eta_j=\|h_j\|_2$, $\delta_j=\|\mathcal Dh_j\|>0$, $\delta_j\to0$, and $\eta_j[\log(1/\delta_j)]^r\to\infty$, as in §58. Fix the constants $K_*$ and upper-risk coefficient of a hypothetical successful family. Choose integers $m_j$ so that $L_j=m_j^{1/d}\sim\log(1/\delta_j)/[2(2K_*+1)]$. For any fixed $H_*>0$ set $g_j=H_*L_j^{-r}h_j/\eta_j$. Eventually $g_j\in\mathcal H_r(M)$, $\|g_j\|_2=H_*L_j^{-r}$ and $\|\mathcal Dg_j\|\le M\delta_j$. The alternatives $0,g_j$ are fixed before seed and histories.

At each common history and seed the same predictable strategy selects the same physical query in the two conditional densities. The floor bounds its combined pole mean by $CM(e^{2K_*L_j}+e^{K_*L_j})\delta_j$. Put $v_j=h_j/\eta_j$. These have unit norm and $\|\mathcal Dv_j\|=\delta_j/\eta_j\to0$. Injectivity forces every weak subsequential limit to vanish, hence $v_j\rightharpoonup0$. By (60.6), $\epsilon_j=\sup_t\|R_tv_j\|\to0$. Thus the exact conditional Gaussian entropy formula and chain rule give

$$
\begin{aligned}
\operatorname{KL}(P_{g_j},P_0)
&=\frac1{2\sigma^2}\mathbb E_{g_j}\sum_{i\le m_j}
 |\langle T_{\Lambda+t_i}g_j,f_i\otimes g_i^{\rm probe}\rangle|^2\\
&\le C_\sigma\left[m_jM^2e^{4K_*L_j}\delta_j^2
H_*^2L_j^{d-2r}\epsilon_j^2\right]\longrightarrow0.
\end{aligned}
\tag{60.7}
$$

The first term decays exponentially by the choice of $L_j$, including polynomial $m_j$; the second tends to zero also at $r=d/2$. The known bounded $\gamma$ changes only constants. The raw conditional variance is always exactly $\sigma^2$; parameter-independent seed and action kernels cancel. Padding covers stopping before $m_j$, and no equality of history laws or independence of probes from earlier outcomes is assumed. Le Cam/Pinsker gives maximum squared risk at least $H_*^2L_j^{-2r}/16$ eventually. Choose fixed $H_*$ large enough to contradict the proposed upper constant; $\|g_j\|_r\to0$ still ensures eventual admissibility. This proves necessity and the corollary.

This is a repo-derived analytic argument based on the source supplement [source supplement](../calderon-arbitrary-resonance-equivalence-20261205/arbitrary-resonance-joint-equivalence.txt) (SHA256 `68c0ae7066f91490c69a40950b761173ddf38d643fc4bdf35b2e01fa07e42218`) and its [independent audit](../calderon-arbitrary-resonance-equivalence-20261205/audit.txt) (SHA256 `a578479c6d498139368bbc1efd852fac25416313bca49ae9b161e8db4385db06`), both dated 2026-12-05. The audit approves the conditional equivalence, the two-sign cancellation, $6q$ count and endpoint argument; it does not prove (60.2). The original external source remains DKN, arXiv:1701.09056v2, in the scope explained in §59. This append supplies no inverse-log upper estimate, necessity for $r<d/2$, or quantitative one-common-frequency upper at a general resonance. It does not replace the joint datum by the smaller projected residue in the converse. At the ground eigenvalue $H=0$ on $X$ and the joint datum reduces to the full simple residue; §58 independently permits its one-frequency construction. The displayed symmetric construction still uses two frequencies. All claims concern the original linearized experiment, with no Lean or nonlinear likelihood certification.

## 追加锚（本行以下为增补区）

## 61. Simple resonances: one common physical frequency

This two-part append starts from Theory #421, revision `b57e4827d2b5297ddfb701bb1e2061ad0460d40f`, and retains the exact model of §60. In particular $n\ge3$, $d=n-1$, $\lambda_1(B_R)>\max\{\lambda_0,-\kappa,0\}$, and $G$ is precisely the $H^r$ closure of real smooth interior-$K$ supported mean-zero controls with the original physical spectral Sobolev norm. No identification with a larger supported Sobolev space at critical trace orders is used. Its physical $L^2$ inclusion is $J:G\to X$, and $\mathcal Y=L^2(D\times N;\mathbb R,dS_xdS_y)$. Keep the entire true Laurent kernel $K_{\Lambda+t}=H/t^2+B/t+R_t$ of (60.1), the known multiplier $\gamma$, and a fixed isolated interval $0<|t|<t_0$ where $\gamma$ is bounded and bounded away from zero. Every query is a real physical unit product with independent absolute noise $N(0,\sigma^2)$, $\sigma>0$, before rescaling.

**Theorem 61.1 (Simple-resonance one-frequency conditional equivalence).** Suppose the real Dirichlet eigenspace at the chosen admissible $\Lambda$ has dimension one. Then $H=0$ on $X$, and the full simple residue $B$ is injective on $X$. For every $r>0$, the conditional inverse-log estimate

$$
\|Ju\|_2\le C\|u\|_r
\left[\log\left(e+\frac{\|u\|_r}{\|BJu\|_{\mathcal Y}}\right)\right]^{-r},\qquad u\in G,
\tag{61.1}
$$

with zero-data right side zero, implies squared minimax risk of order $m^{-2r/d}$ on the original radius-$M$ smooth truth class, using predetermined real physical unit products at one common deterministic real frequency $\Lambda+t_m$ per sample size and at most two readings per harmonic coordinate. Some finite fixed $K_*>0$ gives $e^{-K_*m^{1/d}}\le|t_m|<t_0$. For $r\ge d/2$, (61.1), existence of such a one-frequency family, and existence of any exponentially admissible predictable randomized raw family of that risk order are equivalent. The detuning constant is existential. The estimate (61.1) itself remains an assumption.

*Proof.* Every rotation in $SO(n)$ preserves the real eigenline and acts on it by a sign. The action is continuous and the group is connected, so it is trivial. A real unit eigenfunction $\phi$ is therefore radial, and $\psi=\partial_\nu\phi$ is a nonzero constant on the boundary. Indeed zero value and zero radial derivative at $R$ would force the radial ODE solution to vanish on $(0,R]$, contradicting normalization. Interior nodes are permitted.

The positive-gap auxiliary Dirichlet solution operator $E_\kappa$ is rotation-equivariant by uniqueness. The rotational average of the full boundary datum is zero, since its physical boundary mean is zero. Thus the rotational average of $E_\kappa h$ is zero on each interior sphere, initially for smooth sources and then by the bounded $L^2$ extension. Since $\phi^2$ is radial,

$$
\int_{B_R}(E_\kappa h)\phi^2\,dx=0,
\qquad Hh=(\psi|_D\otimes\psi|_N)
              \int_{B_R}(E_\kappa h)\phi^2\,dx=0.
\tag{61.2}
$$

Injectivity of the one-sided projection of $B$ in §§45–48,51–52 applies at this isolated resonance, independently of ground-state positivity, and implies injectivity of the full $B$. Put $f_0=\psi|_D/\|\psi\|_{L^2(D)}$ and $g_0=\psi|_N/\|\psi\|_{L^2(N)}$. Its range lies in the closed orthogonal sum

$$
\mathcal S=(\operatorname{span}\{f_0\}\otimes L^2(N))
\mathbin{\oplus}(f_0^\perp\otimes\operatorname{span}\{g_0\}).
\tag{61.3}
$$

The functional-calculus proof of §§56,58 for $BJ$ gives a Tikhonov map $R_\alpha:\mathcal Y\to X$ with $\|R_\alpha\|\le(2\sqrt\alpha)^{-1}$, logarithmic bias $O(M[\log(1/\alpha)]^{-r})$ under (61.1), and aggregate squared coordinate-weight norm at most $p_L/(4\alpha)$ for $p_L\asymp L^d$ harmonics through degree $L$. Project each real adjoint weight $W$ onto (61.3). The projection is $f_0\otimes v+u\otimes g_0$, with $u\perp f_0$ and $\|u\|^2+\|v\|^2\le\|W\|^2$. Normalize every nonzero factor; its known scale is applied only after taking a fresh unit-product reading. This implements the weight with at most two physical products, retaining the shared constant component once.

Use the same $t$ for every product. Multiplying each raw reading by $t/\gamma(\Lambda+t)$ gives mean equal to its $B$ pairing plus a remainder bounded by $C|t|\|h\|_2$ per unit product, and noise standard deviation at most $C|t|\sigma$. Orthogonality controls the variance, and Cauchy–Schwarz controls the deterministic errors without assuming their independence. The total risk is at most

$$
C\left[M^2L^{-2r}+M^2[\log(1/\alpha)]^{-2r}
 +(M^2+\sigma^2)t^2p_L/\alpha\right].
\tag{61.4}
$$

Take $\alpha=e^{-aL}$, $t=e^{-bL}$, $b>a/2$, and maximal $L$ with $2p_L\le m$. Then $L\asymp m^{1/d}$, the last term is exponentially small, and some fixed $K_*$ admits this detuning. This proves sufficiency for all $r>0$, including the original smooth class; unused readings can be ignored. The existing unrestricted raw lower bound gives the matching order. For $r\ge d/2$, necessity is Corollary 60.1 with joint operator $(0,B)$. Hence allowing all adaptive physical products and frequencies does not change the equivalence.

There are explicit excited simple resonances when $n=3$. In angular degree $\ell$, the regular radial solution is the spherical Bessel function $j_\ell$. At $x=k\pi$, $k\ge1$, $j_0(x)=0$ and $j_1(x)=-\cos(x)/x$. Define integer polynomials

$$
P_0(u)=0,\qquad P_1(u)=-u,\qquad
P_{\ell+1}(u)=(2\ell+1)uP_\ell(u)-P_{\ell-1}(u).
\tag{61.5}
$$

The Bessel recurrence gives $j_\ell(k\pi)=\cos(k\pi)P_\ell(1/(k\pi))$. For every $\ell\ge1$, induction gives degree $\ell$ and leading coefficient $-(2\ell-1)!!$. Since $1/(k\pi)$ is transcendental, none of these nonzero integer polynomials vanishes there. The radial zeros are simple by ODE uniqueness, and no nonradial angular degree shares them. Consequently every $\Lambda_k=(k\pi/R)^2$ is simple; all $k\ge2$ are excited examples. On a fixed ball already satisfying the stated auxiliary admissibility, these eigenvalues satisfy the resonance inequalities. Choosing a high eigenvalue does not replace that fixed-ball positive-gap assumption. The theorem also applies in any other admissible dimension whenever the chosen eigenvalue is simple.

## 62. Necessary regular-data size on every failed-modulus sequence

**Proposition 62.1 (Quantitative remainder threshold).** Fix $r>0$. Suppose a family of original raw strategies, allowing predictable randomized physical unit products and frequencies in the entire interval $0<|t|<t_0$, obeys the floor $|t_i|\ge e^{-K m^{1/d}}$ for one fixed finite $K$ and has squared risk at most $A m^{-2r/d}$ on the original smooth radius-$M$ ball for all sufficiently large $m$. Put $\mathcal D=(H,B)$ with its Hilbert direct-sum norm, or $\mathcal D=B$ if $H=0$, and set respectively $p=2$ or $p=1$. Define

$$
\mathcal R(v)=\sup_{0<|t|<t_0}\|R_tv\|_{\mathcal Y}.
\tag{62.1}
$$

For every sequence $h_j\in G$ with $\|h_j\|_r=1$, $\eta_j=\|h_j\|_2$, $\delta_j=\|\mathcal Dh_j\|\to0$, and $\eta_j[\log(1/\delta_j)]^r\to\infty$, there is a fixed $c>0$, depending only on the fixed model and risk constants, such that eventually

$$
\mathcal R(h_j/\eta_j)\ge c\eta_j^{d/(2r)-1},
\qquad\text{equivalently}\qquad
\mathcal R(h_j)\ge c\eta_j^{d/(2r)}.
\tag{62.2}
$$

Thus the estimate is necessary along every normalized sequence witnessing failure of the exponent-$r$ inverse-log modulus, rather than only one selected smooth sequence.

*Proof.* Compactness of $J:G\to X$ and injectivity of $\mathcal D$ on $X$ imply $\eta_j\to0$: every $X$ cluster point of this bounded $G$ sequence has zero datum. Injectivity also gives $\delta_j>0$. First treat smooth interior-supported mean-zero witnesses. Fix $a>0$ large enough that $32Aa^{-2r}<M^2$, and put

$$
m_j=\left\lceil(a\eta_j^{-1/r})^d\right\rceil.
\tag{62.3}
$$

Compare the two truths $0$ and $Mh_j$, fixed before any private seed or history. Their squared $L^2$ separation $M^2\eta_j^2$ exceeds $32$ times the risk upper bound at $m_j$. The nearest-alternative test and Markov's inequality give each error at most $1/8$, so transcript total variation is at least $3/4$. Pinsker therefore gives transcript KL at least $9/8$.

At a common history and seed, the same predictable strategy chooses the same query in the two conditional densities. The true Laurent expansion, physical unit-product norm and bounded known $\gamma$ bound the conditional mean difference by

$$
CM\left[e^{pK m_j^{1/d}}\delta_j
          +\eta_j\mathcal R(h_j/\eta_j)\right].
\tag{62.4}
$$

This bound holds uniformly for all allowed frequencies, including histories choosing gaps away from zero. The original conditional variances are exactly $\sigma^2$. Parameter-independent seed and action kernels cancel in the Gaussian entropy chain rule; padding covers early stopping. For the full raw transcript it gives

$$
\frac98\le\operatorname{KL}(P_{Mh_j},P_0)
\le\frac{C^2M^2m_j}{2\sigma^2}
 \left[e^{pK m_j^{1/d}}\delta_j
        +\eta_j\mathcal R(h_j/\eta_j)\right]^2.
\tag{62.5}
$$

Failure of the modulus gives $\log(1/\delta_j)/m_j^{1/d}\to\infty$. Hence $\sqrt{m_j}e^{pK m_j^{1/d}}\delta_j\to0$. The fixed positive KL lower bound forces $\sqrt{m_j}\eta_j\mathcal R(h_j/\eta_j)\ge c_0>0$ eventually. Since $\sqrt{m_j}\asymp\eta_j^{-d/(2r)}$, this proves (62.2).

To cover an arbitrary sequence in the defined $G$, write $s=d/(2r)$ and choose, by its defining density, normalized real smooth interior-supported mean-zero $u_j$ with

$$
\|u_j-h_j\|_r=o\!\left(\min\{\delta_j,\eta_j,\eta_j^s\}\right).
\tag{62.6}
$$

Boundedness of $\mathcal D$ preserves $\|\mathcal Du_j\|/\delta_j\to1$, while $\|u_j\|_2/\eta_j\to1$ and the failure condition also persist. The smooth result gives $\mathcal R(u_j)\ge c\|u_j\|_2^s$. Uniform boundedness of $R_t:X\to\mathcal Y$ implies $|\mathcal R(u_j)-\mathcal R(h_j)|\le C\|u_j-h_j\|_2=o(\eta_j^s)$. Adjusting the fixed constant proves (62.2) for the original sequence. This uses exactly the defining closure of $G$, without a new boundary-density assertion.

Finally $v_j=h_j/\eta_j$ is bounded in $X$, and $\|\mathcal Dv_j\|=\delta_j/\eta_j\to0$. Every weak cluster point is in the zero kernel, so $v_j\rightharpoonup0$. The uniform weak-to-strong remainder property (60.6), proved using common finite input functionals and the norm-continuous compact cross-resolvent family, gives $\mathcal R(v_j)\to0$. At $r=d/2$ this contradicts the positive constant in (62.2). When $r<d/2$, it gives no rate relative to the positive power $\eta_j^{d/(2r)-1}$. A subcritical converse would follow from a single failed-modulus sequence with $\mathcal R(v_j)=o(\eta_j^{d/(2r)-1})$; establishing that extra physical estimate remains open.

## 63. Provenance and exact scope of the two-part append

The repo-derived arguments above preserve the complete [reviewed source proof](../calderon-simple-resonance-remainder-20261205/simple-resonance-and-subcritical-converse.txt), SHA256 `2d004a22caaa300fb253920b9e6b4aafa279eb2f5c75888dd1eada661b22290c`, and [independent Codex audit](../calderon-simple-resonance-remainder-20261205/simple-resonance-independent-audit.json), SHA256 `c6a677eb42a6025bccecf44c0cf6e9f278d1fd9eb54703c41ea33529cb02a12e`, dated 2026-12-05. The audit passed both deductions and required no proof repair. Its two scope clarifications (the original fixed-ball positive gap and the punctured supremum in (62.1)) and its defining-density detail are incorporated explicitly. The audit records its earlier input hash; the linked source is the revised proof incorporating those clarifications. This is independently reviewed mathematical prose, without Lean/kernel certification or a claim of external priority. The public registration is [Requests #1235](https://github.com/the-omega-institute/trureturing-requests/issues/1235#issuecomment-7420528378).

The related original tangent model comes from Daudé–Kamran–Nicoleau, *On the hidden mechanism behind non-uniqueness for the anisotropic Calderón problem with data on disjoint sets*, [arXiv:1701.09056v2](https://arxiv.org/pdf/1701.09056v2), §5, p. 22, Q5(1), with the outward unit-normal convention and zero-extended physical inputs specified in §§1,59. Their question concerns one fixed nonresonant frequency on a smooth connected manifold with connected boundary and disjoint measured patches; it does not impose this statistical tangent experiment, exact volume, a second frequency, or a prescribed collar. These two deductions are not attributed to DKN and do not resolve unrestricted Q5(1).

The unconditional inverse-log bound for the physical residue or joint residue remains open. Accordingly sharp exponential-scale sufficiency here remains conditional. The subcritical converse $r<d/2$ and a quantitative one-common-frequency theorem for multiple resonances remain open. No nonlinear finite-amplitude likelihood result, finite-precision frequency result, or uniformity over changing resonances is asserted. All preceding manuscript bytes, atom identities and historical statements are retained.

## 追加锚（本行以下为增补区）

## 64. One common physical frequency: the compressed residue criterion

This append extends §§60–63 at delivered [Theory #422](https://github.com/the-omega-institute/trureturing-source-theories/pull/422), revision `0ad47b60b7c6fce6a6f9b4a7a6a6ad09ca1a5585`. In particular it supplies the conditional one-common-frequency theorem at multiple resonances left open in §63. All preceding bytes and historical statements retain their original meaning.

Keep exactly the original fixed admissible ball, first parameter $\lambda_0$ (including zero), $\kappa=4\lambda_0/(n-2)$, positive auxiliary gap, disjoint physical caps, cutoffs, interior control support and exact mean-zero constraint of §§44,51,55,60. Write $d=n-1$, $X$ for the real supported mean-zero physical $L^2$ space, and $G$ for the exact $H^r$ closure of the smooth interior-supported real mean-zero controls, with inclusion $J:G\to X$. We identify a control with its image under $J$ when writing $\|h\|_r$. The statistical truths remain the original smooth radius-$M$ class $\mathcal H_r(M)$, rather than a larger supported Sobolev class. Let $\mathcal Y=L^2(D\times N;\mathbb R,dS_xdS_y)$ with the original physical measures. At the fixed isolated eigenvalue $\Lambda$ with full real eigenspace dimension $q$, the observation at the actual frequency $\Lambda+t$, $0<|t|<t_0$, is

$$
Y_i=\gamma(\Lambda+t)\langle K_{\Lambda+t}h,f_i\otimes g_i\rangle_{\mathcal Y}+\sigma\xi_i,
\qquad \gamma(\mu)=\frac{4(\lambda_0-\mu)}{n-2},\quad \xi_i\sim N(0,1).
\tag{64.1}
$$

Here $f_i,g_i$ are real physical unit factors on the original caps, with the original cutoffs equal to one there, and every fresh raw noise has the same fixed absolute variance $\sigma^2>0$. The known multiplier is bounded and bounded away from zero on the original isolated interval. A common detuning is selected before any readings; the factors may be measurable functions of a parameter-independent private seed and all past readings.

Use the actual Laurent coefficients (60.1), with $z=E_\kappa h$, $\psi_a=\partial_\nu\phi_a$, outward unit normal, volume-orthonormal eigenfunctions and analytic reduced resolvent $S_\Lambda$:

$$
\begin{aligned}
K_{\Lambda+t}h&=t^{-2}Hh+t^{-1}Bh+R_th,\\
Hh&=\sum_{a,b=1}^q\psi_a|_D\otimes\psi_b|_N
                  \int_{B_R}z\phi_a\phi_b\,dx,\\
Bh&=\sum_{a=1}^q\bigl(\psi_a|_D\otimes a_a|_N+a_a|_D\otimes\psi_a|_N\bigr),
\qquad a_a=-\partial_\nu S_\Lambda[z\phi_a].
\end{aligned}
\tag{64.2}
$$

The product of two regular Poisson factors belongs to $R_t$, not $B$. Set $U_D=\operatorname{span}\{\psi_a|_D\}$, $U_N=\operatorname{span}\{\psi_a|_N\}$ and $E=\operatorname{ran}H\subset U_D\otimes U_N$. Let $P$ be orthogonal projection onto precisely $E$ in the original $\mathcal Y$, and define

$$
\mathcal D_1h=(Hh,(I-P)Bh)\in E\oplus E^\perp.
\tag{64.3}
$$

There is no identification of $E$ with the entire cap tensor space. Restriction to the fixed interior subcaps followed by the mixed filter of §§45–48,51–52 annihilates $E$ and takes $(I-P)B$ to the injective one-sided residue $B_1$. Consequently $\mathcal D_1$ is bounded and injective on $X$. Formula (64.2), the pre-trace $H^2$ bound and the compact normal trace into physical $L^2$ also show that $B:X\to\mathcal Y$ is compact. The actual remainder has the uniform weak-to-strong property (60.6): for every bounded weakly null $v_j\in X$,

$$
\sup_{0<|t|<t_0}\|R_tv_j\|_{\mathcal Y}\longrightarrow0.
\tag{64.4}
$$

**Theorem 64.1 (Conditional one-common-frequency characterization).** The homogeneous estimate

$$
\|h\|_2\le C\|h\|_r
 \left[\log\left(e+\frac{\|h\|_r}{\|\mathcal D_1h\|}\right)\right]^{-r},
\qquad h\in J(G),
\tag{64.5}
$$

with zero-data right side zero, implies, for every $r>0$, squared physical $L^2$ minimax risk of order $m^{-2r/d}$ on $\mathcal H_r(M)$ using one common deterministic frequency and at most $3q$ deterministic physical product readings per fitted real harmonic. For $r\ge d/2$, (64.5) is equivalent both to existence of such a deterministic family and to existence of a family allowing private-seed randomized common detunings and arbitrary measurable predictable real physical products, with squared risk at most $A m^{-2r/d}$ and

$$
e^{-K_*m^{1/d}}\le |t_m(S)|<t_0\quad\text{almost surely}
\tag{64.6}
$$

for some fixed finite $K_*,A$ uniformly over sample sizes and seeds. The constant $K_*$ is existential. No assertion is made for every prescribed floor constant or every randomized detuning distribution. Necessity, including $r=d/2$, is proved in §65.

*Proof of sufficiency.* Apply the Hilbert-space construction of §§55–58 to $\mathcal D_1J$. At $\alpha=e^{-aL}$, (64.5) gives logarithmic squared bias $O(M^2L^{-2r})$, and the first $p_L\asymp L^d$ harmonic coordinates have real adjoint weights $(w_H,w_B)$ with aggregate squared norm at most $p_L/(4\alpha)$. Project the first weight into $E$. Formula (64.2) places both $B(X)$ and $E$ in the closed orthogonal sum

$$
\mathcal S=(U_D\otimes L^2(N))\mathbin{\oplus}(U_D^\perp\otimes U_N).
\tag{64.7}
$$

Because $E\subset\mathcal S$, the second weight can be projected into $\mathcal S\cap E^\perp$, preserving its pairings with $(I-P)Bh$ and decreasing its norm. Expanding the first weight in an orthonormal basis of $U_D$ requires at most $q$ products. Expanding the two orthogonal summands of the second weight in bases of $U_D$ and $U_N$, respectively, requires at most $2q$ products. Parseval identifies each sum of squared product amplitudes with the squared weight norm. Normalize every nonzero product factor before querying; its known amplitude is used only in postprocessing.

Take fresh readings of all these products at the same $t$. Combine the first weights after multiplication by $t^2/\gamma(\Lambda+t)$, and the second by $t/\gamma(\Lambda+t)$. The first mean is its $H$ pairing with error $O(|t|\|h\|_2\|w_H\|)$ and variance $O(t^4\sigma^2\|w_H\|^2)$. For the complete second weight the double-pole mean cancels exactly because $w_B\perp E$; individual products need not cancel it. Its mean is the desired simple pairing with error $O(|t|\|h\|_2\|w_B\|)$ and variance $O(t^2\sigma^2\|w_B\|^2)$. Cauchy–Schwarz over at most $3q$ amplitudes, with fixed $q$, controls the deterministic error; the raw noises are independent. The total risk is at most

$$
C\left[M^2L^{-2r}+(M^2+\sigma^2)t^2p_L/\alpha\right].
\tag{64.8}
$$

Choose maximal $L$ with $3q p_L\le m$, and $t=e^{-bL}$ with $b>a/2$, within the original isolated interval for all sufficiently large $m$. Then $L\asymp m^{1/d}$ and some finite fixed $K_*$ gives (64.6). Unused readings may be ignored; finitely many small sample sizes can be absorbed into the risk constant. The existing unrestricted physical raw lower bound supplies the matching polynomial order.

## 65. Pre-seed smooth priors and the randomized common-frequency converse

**Proposition 65.1 (Necessity at and above the critical order).** For $r\ge d/2$, any attaining family in Theorem 64.1 with one common pre-reading detuning satisfying (64.6) implies (64.5), even with private-seed detuning and measurable predictable product choices.

*Proof.* Suppose (64.5) fails. By the defining smooth density of $G$, strict witnessing inequalities can be retained by smooth legal controls $h_j$ with

$$
\|h_j\|_r=1,\quad \eta_j=\|h_j\|_2,\quad
\delta_j=\|\mathcal D_1h_j\|\to0,\qquad
\eta_j[\log(1/\delta_j)]^r\to\infty.
\tag{65.1}
$$

Compact inclusion and injectivity imply $\eta_j\to0$, and (65.1) implies $\delta_j/\eta_j\to0$. Every weak cluster point of $v_j=h_j/\eta_j$ is in $\ker\mathcal D_1$, so $v_j\rightharpoonup0$ in $X$. By compactness of $B$ and the actual property (64.4),

$$
\epsilon_j=\|Bv_j\|_{\mathcal Y}
       +\sup_{0<|t|<t_0}\|R_tv_j\|_{\mathcal Y}\to0.
\tag{65.2}
$$

Smooth legal controls form a dense linear subspace of $X$. Their $H$ images therefore equal the finite-dimensional space $E$. Choose a fixed smooth linear right inverse $\mathcal J:E\to G$ with $H\mathcal J=I_E$, and set $W=\mathcal J(E)\subset X$. Let $Q_W$ denote orthogonal projection in the physical $X$ onto $W^\perp$. Finite dimension and weak nullity give $\|Q_Wh_j\|_2/\eta_j\to1$.

Choose a centered cube of fixed sufficiently small side $\ell$ in physical orthonormal coordinates of $E$, and let $U$ be uniform on it, independent of every strategy seed. Arrange $\|\mathcal JU\|_r\le M/4$ throughout the cube. With $c_0=M/2$, the two actual priors are

$$
\pi_{0,j}=\operatorname{Law}(\mathcal JU),\qquad
\pi_{1,j}=\operatorname{Law}(c_0h_j+\mathcal JU).
\tag{65.3}
$$

Every draw is an original smooth interior-supported mean-zero truth of norm at most $3M/4$. These priors are fixed before the seed. Their projected targets are exactly $0$ and $c_0Q_Wh_j$. If $E=\{0\}$, use $U=0$, $\mathcal J=0$ and no nuisance.

Fix a sufficiently large constant $a>0$ and take $m_j=\lceil(a\eta_j^{-1/r})^d\rceil$, $L_j=m_j^{1/d}$. Condition on a seed, which fixes the common $t$. For a fixed sufficiently small $\tau>0$ put

$$
\begin{aligned}
F_t&=P(H+tB+t^2R_t),\\
\zeta_{j,t}&=c_0(F_t\mathcal J)^{-1}F_th_j
                &&(0<|t|<\tau),\\
\zeta_{j,t}&=0 &&(\tau\le |t|<t_0).
\end{aligned}
\tag{65.4}
$$

Indeed $F_t\mathcal J=I_E+tPB\mathcal J+t^2PR_t\mathcal J$ is uniformly invertible on a fixed punctured neighborhood. In particular, explicitly retaining $h_j=\eta_jv_j$,

$$
\|F_th_j\|\le\delta_j+|t|\eta_j\|Bv_j\|
                  +t^2\eta_j\sup_u\|R_uv_j\|,
\qquad \sup_t\|\zeta_{j,t}\|=o(\eta_j).
\tag{65.5}
$$

Use $c_0h_j+\mathcal J(U-\zeta_{j,t})$ only as an auxiliary comparison law after conditioning on the seed. This does not alter the true second prior. For $k=\dim E$, cube translation gives

$$
\operatorname{TV}(U,U-\zeta)
=1-\prod_{b=1}^k(1-|\zeta_b|/\ell)_+
\le\min\{1,\sqrt{k}\|\zeta\|/\ell\}.
\tag{65.6}
$$

Thus the auxiliary law differs from the true second law by $o(\eta_j)$ in TV, uniformly in seeds, also after the conditional observation channel. It remains in the radius-$M$ smooth class for large $j$ by its $M/4$ slack and (65.5).

At small detuning the physical difference $g_{j,t}=c_0h_j-\mathcal J\zeta_{j,t}$ satisfies $F_tg_{j,t}=0$ and hence $PK_{\Lambda+t}g_{j,t}=0$ exactly. On $E^\perp$, $H$ vanishes for every source. The uncorrected part is bounded by $C[|t|^{-1}\delta_j+\eta_j\epsilon_j]$; the correction costs at most $C(|t|^{-1}+1)\|F_th_j\|$. Substituting (65.5) yields

$$
\|K_{\Lambda+t}g_{j,t}\|_{\mathcal Y}
\le C[|t|^{-1}\delta_j+\eta_j\epsilon_j].
\tag{65.7}
$$

For $|t|\ge\tau$, take $g_{j,t}=c_0h_j$ and use bounded inverse powers of $t$ to obtain the same bound with $|t|^{-1}\delta_j$ replaced by $C_\tau\delta_j$. The known $\gamma$ is absorbed into fixed constants. Combining both ranges and (64.6), the conditional raw mean difference against any physical unit product is at most

$$
\beta_j=C[e^{K_*L_j}\delta_j+\eta_j\epsilon_j].
\tag{65.8}
$$

Conditional on the same latent $U$ and seed, compare Gaussian densities at the same history. The predictable product is then identical in the two densities, regardless of the different history laws, and its $\mathcal Y$ norm is at most one. The raw variance is exactly $\sigma^2$. The Gaussian chain rule therefore gives $\operatorname{KL}\le m_j\beta_j^2/(2\sigma^2)$, uniformly over $U$ and seeds; padding handles fewer than $m_j$ readings. The two terms vanish because

$$
\frac{\log(1/\delta_j)}{L_j}\to\infty,\qquad
\sqrt{m_j}\,e^{K_*L_j}\delta_j\to0,\qquad
\sqrt{m_j}\,\eta_j\epsilon_j
\asymp a^{d/2}\eta_j^{1-d/(2r)}\epsilon_j\to0.
\tag{65.9}
$$

The last convergence includes $r=d/2$ precisely because $\epsilon_j\to0$. Pinsker, mixing over the common $U$ and seed, and the uniform translation cost (65.6) show that the two true pre-seed mixture transcript laws, including the seed available to the estimator, have TV tending to zero.

Projection of any estimator onto $W^\perp$ cannot increase its physical squared loss. Midpoint testing between the two fixed projected targets in (65.3) gives maximum Bayes risk at least $M^2\eta_j^2/64$ eventually. This is also a lower bound for worst-case risk on the original smooth class. But $m_j^{-2r/d}\sim a^{-2r}\eta_j^2$; choosing the fixed $a$ sufficiently large contradicts the assumed upper coefficient $A$. This proves necessity. Deterministic detunings and products are a subclass of the allowed randomized strategies, completing all equivalences in Theorem 64.1.

For deterministic detunings one may instead use the fixed alternatives $0$ and $(M/2)[h_j-\mathcal J(F_t\mathcal J)^{-1}F_th_j]$ at small $t$, and $0,(M/2)h_j$ away from zero. They are fixed before the private seed. For randomized detunings these seed-dependent alternatives are replaced by the true pre-seed priors (65.3); only the auxiliary comparison is translated after conditioning.

## 66. Provenance and remaining physical upper problems

The repo-derived append preserves byte-for-byte the [revised deterministic proof](../calderon-one-common-frequency-20261205/deterministic-one-frequency-criterion.txt), SHA256 `6eeb83dd0cc1baa61cb62d079c924a9b753667ce9d2e5cb1b9f951761806443e`, [randomized proof](../calderon-one-common-frequency-20261205/randomized-one-frequency-criterion.txt), SHA256 `003d28afe7d6acf2a5871ec49f20df0d520f23237b64453080752416a7093d13`, [independent Codex approval](../calderon-one-common-frequency-20261205/randomized-one-frequency-independent-audit.json), SHA256 `17b55ea7729fdf4bdfb0519338abfa3adea61c53924f6b57c921974e11dcf366`, and [deterministic Pro report](../calderon-one-common-frequency-20261205/deterministic-one-frequency-pro-audit.txt), SHA256 `a054d2a5594674f20b28a75781aa15c8c44dcf5f2d5d75abcb7d8edf39c41ccc`, dated 2026-12-05. The independent audit approved the randomized argument and deterministic sufficiency without required revisions; it records an earlier deterministic input hash. The revised deterministic source and (64.2),(65.5)–(65.9) explicitly state the physical Laurent formula and the $\eta_j$ scaling requested by Pro. Pro confirmed the central finite-dimensional cancellation and endpoint mechanism. Its quotation of a submitted remainder term as $\sup_t\|R_tv_j\|$ misreads $h_j$ as $v_j$; the factor from $h_j=\eta_jv_j$ is retained explicitly here. Pro is not credited with reviewing the randomized-prior supplement. The registration is [Requests #1235](https://github.com/the-omega-institute/trureturing-requests/issues/1235#issuecomment-7420857239). This is independently reviewed mathematical prose, without Lean/kernel certification or an external-priority claim.

The original tangent-model provenance remains Daudé–Kamran–Nicoleau, [arXiv:1701.09056v2](https://arxiv.org/pdf/1701.09056v2), §5, p. 22, Q5(1), with the conventions in §§1,59,63. The conditional statistical characterization here is repo-derived and does not resolve that unrestricted fixed-frequency question.

The actual physical exponent-$r$ inverse-log upper estimate (64.5) remains open. For multiple resonances, proving that the full joint-residue modulus for $(H,B)$ implies the compressed modulus for $(H,(I-P)B)$ remains open. Establishing the one-common-frequency converse for $r<d/2$ remains open. When $H=0$, the compressed datum is the full simple residue, recovering §61. No extension to outcome-dependent common detuning, several detunings in the converse, nonlinear finite-amplitude likelihoods, finite frequency precision, or uniformity over varying resonances is asserted. All original support, cutoffs, measures, frequency parameters and absolute noise are retained.

## 追加锚（本行以下为增补区）

## 67. Exact ground mixed-residue reflection and the supported sampling gap

**本批导航。** This append continues §66 at Theory reference `79d29999d346bd10620123527cfc1f872f3936d2`. It records the exact physical ground mixed-residue multiplier, its two-sided order-reflection bounds, the supported cap-to-transform identity, and the finite-band consequence. It does not change any preceding byte or claim. The late-tail sampling correction is built into the analytic example: its controlled samples are at the integers $2,3,\ldots$.

Keep the fixed ball, physical radius $R$, disjoint caps
$D=\{\omega_n>3/4\}$, $N=\{\omega_n<-3/4\}$, and the control cap
$K=\{\omega_1\ge\sqrt3/2\}$ from §§35--39 and 55--66. Put
$d=n-1$, $\nu=(n-2)/2$, $\Lambda=\lambda_1(B_R)$,
$\kappa=4\lambda_0/(n-2)$, and assume
$\Lambda>\max(\lambda_0,-\kappa,0)$, allowing $\lambda_0=0$.
Let $\phi>0$ be the volume-unit ground state, $c_R=-\phi'(R)>0$,
$\psi=\phi'(R)$, $b=\|\psi\|_{L^2(D)}$, and let $X$ be the real
supported mean-zero $L^2$ space. For $h\in X$, write
$$
a=Ah=-\partial_\nu S_\Lambda[(E_\kappa h)\phi],\qquad
Ch=bQ_N(a|_N),\qquad Q_Nv=v-|N|^{-1}\int_Nv\,dS.
$$
Thus the physical normal operator is still
$C^*C=b^2P_XA R_N^*Q_NR_NA|_X$. No support condition is imposed on
$Ah$; only $h$ is supported and mean zero.

For positive physical degrees $l\ge1$, put $s=l+\nu$ and
$$
U_s(v,\rho)=\sum_{j\ge0}\frac{(-v\rho^2/4)^j}{j!(s+1)_j},qquad
\mathcal A(s)=R\int_0^1\frac{\rho^{2s+1}\phi(R\rho)
U_s(-R^2\kappa,\rho)U_s(R^2\Lambda,\rho)}
{U_s(-R^2\kappa,1)U_s(R^2\Lambda,1)}\,d\rho.
$$
The degree-zero coefficient is set to zero on the supported mean-zero
spaces. The positive-degree coefficients are positive and retain the
$(1+l)^{-2}$ comparability of §55. This is the same physical Bessel
multiplier, including its boundary denominators and the factor $R$;
no complex measurement is introduced.

**定理 67.1 (sharp physical order reflection).** Fix $0<\eta<1$. There
are instance-dependent $c,C,U>0$ such that, uniformly for
$|\Re s|\le\eta$ and $|\Im s|\ge U$,
$$
c|s|^{-p}\le|\mathcal A(s)-\mathcal A(-s)|\le C|s|^{-p},
\qquad
p=\begin{cases}3,&n\ne6,\\
5,&n=6\text{ and }R^2\kappa\ne3R^2\Lambda/5,\\
7,&n=6\text{ and }R^2\kappa=3R^2\Lambda/5.
\end{cases}
$$
The exceptional ratio is admissible: in dimension six, $\kappa=\lambda_0$,
and $\lambda_0=3\Lambda/5$ satisfies all strict spectral inequalities.
The constants are fixed-instance constants and are not uniform as the
six-dimensional ratio approaches the exceptional value.

**证明。** Write $D_s=2s$, $\lambda=R^2\Lambda$, and
$k=R^2\kappa$. With $x=-\log\rho$ and
$w(x)=e^{-2x}\phi(Re^{-x})$, the exact integral is
$$
\mathcal A(s)=R\int_0^\infty e^{-D_sx}w(x)q_s(x)\,dx,
\quad q_s(x)=\frac{U_s(-k,e^{-x})U_s(\lambda,e^{-x})}
{U_s(-k,1)U_s(\lambda,1)}.
$$
For $n\ne6$, the radial equation gives the endpoint expansion
$$
\mathcal A(s)=R^2c_R\left(D_s^{-2}+(n-6)D_s^{-3}
+O(|D_s|^{-4})\right).
$$
Hence reflection changes the sign of the cubic term and its coefficient is
nonzero exactly outside dimension six.

For $n=6$, the normalized radial endpoint derivatives are
$$
(w^{(j)}(0)/R c_R)_{j=0}^6=(0,1,0,4-\lambda,4\lambda,
\lambda^2-20\lambda+16,-12\lambda^2+80\lambda).
$$
The normalized Bessel factors satisfy, with $\varepsilon=D_s^{-1}$,
$$
\begin{aligned}
q(0)&=1,\\
q'(0)&=(\lambda-k)\varepsilon-2(\lambda-k)\varepsilon^2
 +(4(\lambda-k)+\lambda^2+k^2)\varepsilon^3
 -8(\lambda-k+\lambda^2+k^2)\varepsilon^4+O(\varepsilon^5),
end{aligned}
$$
and differentiation of $q'=p_sq$ gives the remaining endpoint terms.
Eight integrations by parts, with the weighted bound
$\int_0^\infty e^{-2(1-\eta)x}dx<\infty$, give the uniform expansion
$$
\frac{\mathcal A(s)}{R^2c_R}=D_s^{-2}+B_4D_s^{-4}+B_5D_s^{-5}
+B_6D_s^{-6}+B_7D_s^{-7}+O(|D_s|^{-8}),
$$
where
$$
\begin{aligned}
B_4&=4+\lambda-2k,\\
B_5&=10k-6\lambda,\\
B_6&=2\lambda^2-2\lambda k+5k^2+32\lambda-52k+16,\\
B_7&=-4(7\lambda^2-6\lambda k+16k^2+36\lambda-56k).
\end{aligned}
$$
The exact rational endpoint calculation is preserved in
`endpoint_coefficients.py` and `endpoint_coefficients.json`. The only
zero of $B_5$ is $k=3\lambda/5$, and there
$$
B_7=-\frac{4\lambda(229\lambda+60)}{25}<0.
$$
All omitted terms are uniformly $O(|D_s|^{-8})$ on the closed vertical
strip: the Bessel series tails and their fixed derivatives are normally
summable, the boundary denominators stay separated from zero at large
imaginary height, and the radial derivatives have the required decay.
Reflection cancels the even powers and leaves the nonzero cubic, fifth,
or seventh coefficient. This proves both bounds with the real physical
factor $R^2c_R$. END PROOF.

**命题 67.2 (supported cap data and the exact transform identity).** Fix a
smooth cutoff $\chi$ equal to one near the $\omega_1$-axis and supported
in a cap strictly larger than $K$. Set
$$
H_0=\|h\|_2,\quad \delta=\|Ch\|_2,\quad
c_N=|N|^{-1}\int_Na\,dS,\quad
g=\chi(a-c_N),\quad e=(1-\chi)(a-c_N).
$$
There are fixed $q\in(0,1)$ and $C$ such that
$$
\|g\|_2\le CH_0,\qquad
\|e\|_2\le C H_0^{1-q}\delta^q.                         \tag{67.1}
$$
For every axis $v$ in a sufficiently small open cap, let $Z_s$ be the
normalized zonal kernel of §37 and define
$$
H_v(s)=\int_\Sigma h(R\omega)Z_s(\arccos(v\!\cdot\!\omega))\,dS,
\quad G_v(s)=\int_\Sigma g(R\omega)Z_s(\arccos(v\!\cdot\!\omega))\,dS,
\quad F_v=G_v-\mathcal A H_v.
$$
The transforms $H_v,G_v$ are even entire of type $\theta_*<\pi$ and
$|H_v(s)|+|G_v(s)|\le CH_0e^{\theta_*|\Im s|}$. At each physical sample
$s_l=l+\nu$, $l\ge1$, the supported mean-zero normalization gives the
exact identity
$$
F_v(s_l)=-\int_\Sigma e(R\omega)Z_{s_l}(\arccos(v\!\cdot\!\omega))\,dS,
\qquad |F_v(s_l)|\le C\|e\|_2.                         \tag{67.2}
$$
On the common meromorphic strip,
$$
F_v(s)-F_v(-s)=-[\mathcal A(s)-\mathcal A(-s)]H_v(s).   \tag{67.3}
$$
Consequently Theorem 67.1 supplies the two-sided physical division scale
and, in particular,
$$
|H_v(s)|\le C|s|^p|F_v(s)-F_v(-s)|
$$
for the same vertical bands. Formula (67.2) is conditional on the actual
supported mean-zero datum and does not assert that $a=Ah$ is supported.

**证明。** On the fixed exterior of $K$, separated analytic boundary
collars for $E_\kappa h$ and the reduced resolvent give uniform analytic
germs for $a-c_N$. A gradient bound and a peak-ball estimate on $N$ turn
$\delta/b$ into a power-small real bound; slit-disk harmonic measure and
three-circles along a finite fixed chain give (67.1). The Mehler integral
for $Z_s$ gives the even entire type bound. At $s_l$, constants disappear
from positive degrees and the physical addition formula with the actual
surface measure gives (67.2). Evenness of $H_v,G_v$ gives (67.3). END
PROOF.

**命题 67.3 (finite-band recovery and the remaining sampling assertion).** For
large integers $L$, set
$$
D_L(h)=\sup_{v,\,L\le u\le2L}|F_v(iu)-F_v(-iu)|.
$$
There are fixed $\beta\in(0,1)$ and $C$ such that
$$
\|\Pi_Lh\|_2\le C e^{CL}H_0^{1-\beta}D_L(h)^\beta,
$$
and hence, for every smooth supported mean-zero $h$ and $r>0$,
$$
\|h\|_2\le CL^{-r}\|h\|_r
 +Ce^{CL}\|h\|_r^{1-\beta}D_L(h)^\beta.                 \tag{67.4}
$$
A sufficient but currently unproved physical sampling assertion is that
for some fixed $\alpha\in(0,1]$,
$$
D_L(h)\le Ce^{CL}H_0^{1-\alpha}\|e\|_2^\alpha
\quad\text{for every }h\in X\text{ and all large }L.  \tag{SC}
$$
If (SC) held, (67.1) and (67.4), with $H_r=\|h\|_r$, would yield
$$
\|h\|_2\le CL^{-r}H_r+Ce^{C'L}H_r(\delta/H_r)^{q\alpha\beta}.
$$
Choosing $L$ proportional to $\log(H_r/\delta)$ gives the exponent-$r
logarithmic physical inverse upper, with bounded ratios handled by
$\|h\|_2\le H_r$. This implication is conditional on (SC).

**证明。** By Theorem 67.1 and (67.3), $H_v$ is bounded by
$CL^pD_L$ on the vertical slit $i[L,2L]$. On $|s|\le5L$, the type
bound gives $CH_0e^{5\theta_*L}$. The two-constants principle on the
fixed disk slit along $i[1,2]$ supplies a uniform harmonic-measure exponent
$\beta>0$ at the real interval $[1,2]$, giving the first inequality in
(67.4). The addition formula and Chebyshev continuation from the open axis
cap bound each degree-$l$ spherical harmonic by $C^l$ times its sampled
values; summing degrees and using the physical Sobolev tail gives the
second inequality. END PROOF.

The generic analytic envelope cannot prove (SC) by itself. For
$N\ge1$, define
$$
f_N(z)=N^{-2}e^{-z}\prod_{j=0}^{N-1}\frac{z-(2+j)}{z+(2+j)}.
$$
It is holomorphic on $\Re z>-2$, uniformly bounded on $\Re z\ge-1$, of
vertical type zero, and satisfies
$|f_N(2+k)|\le N^{-2}e^{-N-2}$ for every $k\ge0$; the first $N$ samples
vanish. On the imaginary axis $|f_N(iu)|=N^{-2}$ and its phase derivative
is $-2\log N+O_I(1)$ on each fixed compact positive interval $I$, so
$\sup_{u\in I}|f_N(iu)-f_N(-iu)|=2N^{-2}$ for large $N$. Hence no fixed
positive-power sampling-to-reflection estimate follows from this envelope,
even with the corrected late tail $2,3,\ldots$. This is a method
obstruction only: $f_N$ is not represented as
$G_v-\mathcal A H_v$ for an admissible physical $h$, and it is not a
counterexample to (SC), the logarithmic inverse, or exponential
sufficient detuning.

## 68. Sources, review scope, and unresolved physical questions

**文献与来源。** The exact source author is
`../calderon-ground-detuning-next-20261205/proof.txt`, SHA-256
`1d0107da181924b68bb0b7631b17099b951517acd3c65c399c63cba328461ef7`,
with the calculation aids `endpoint_coefficients.py`
(`52a75c93549a8485a25dd9fa6c78c27592e1208080609f8a4454944c51f75413`)
and `endpoint_coefficients.json`
(`7e79a94e499851b64052ec7c13b466a94897930bfd206d3389f4bd242a324023`).
The independent native review is
`../calderon-ground-reflection-audit-20261205/audit.txt`, SHA-256
`fd97265ab1c246b1b8bc7de8a6065d8246606f1abc0ba1ea590cdada06ae976b`,
with exact check data in `independent_check.py`
(`46bb7b6cfb396788ca2e5a7450161ac8fbebc0bc2a94433e206ebf401796df17`)
and `independent_coefficients.json`
(`a57ac6177ddabf14837e2089858c94b3461932116ce9c114ee3b45f20738ee5e`).
The review approved the theorem, cap reduction, and finite-band bound; its
required correction is reflected here: the generic envelope uses samples
$2,3,\ldots$ only. The analytic premises retained from §§35--39, 45,
51--52, and 55--66 are fixed physical collars, the actual Bessel
normalization, the supported mean-zero space, and positive degrees.

The physical source readback is Daudé--Kamran--Nicoleau,
arXiv:1701.09056v2, current official page hash
`200057846d49ac8741433e5bdd1940a11ed71916fb5208044ea439f418b00fca`,
and saved PDF hash
`4aafa000cdf095b69daa9137a71bdf0917d7591eaa1b19149f1e433c5a4ce075`.
Its outward unit-normal convention, supported Dirichlet input, and Q5(1)
quantifiers are retained. This append is a repo-derived tangent/residue
result; it does not make a network-priority claim.

**本批不主张的。** The original nonlinear DKN Q5(1) remains open. The
exponent-$r$ logarithmic physical inverse upper, the upper regularization
bias, aggregate exponential inverse-weight bound, and unconditional
exponential-scale sufficient detuning remain open; (SC) is only a
sufficient missing implication. The generic $f_N$ family is not a
physical counterexample. No Lean/kernel certification or formal coverage
is claimed.

**Author and source hashes.** The Theory source before this append is
`6fbbff3af185079df9b72a6ba2a3945ea48bd53a14f5b4d293d98d5573db351f` at
pin `79d29999d346bd10620123527cfc1f872f3936d2`; the exact post-append
source hash is recorded in the delivery receipt and native ingest result.
The main repository reference is exact object
`9421942dbd5dc6c552c260985ac3447ff267ed5b`.

## 追加锚（本行以下为增补区）

## 69. Exact cutoff, low-degree continuation, and reviewed source hashes

This paragraph fixes the precise reading of Proposition 67.2 and the
proof of Proposition 67.3 in [Theory #461](https://github.com/the-omega-institute/trureturing-source-theories/pull/461),
revision `38545de809b1e60d906aec63c47f16abac44260e`. It retains their
conclusions with the following reviewed conventions; the preceding bytes
and their historical meaning are preserved.

In Proposition 67.2, fix $\theta(\omega)=\arccos\omega_1$ and choose
$\chi\in C^\infty(\Sigma;\mathbb R)$ with $\chi=1$ for
$\theta\le\pi/4$ and $\operatorname{supp}\chi\subset\{\theta<\pi/3\}$.
These explicit radii replace the underspecified phrase "equal to one
near the axis": they ensure that $e$ is supported in the separated
exterior $\theta\ge\pi/4$, where the analytic collar argument applies.
Choose the axis cap $V$ small enough that both $h$ and $g$ lie in a fixed
angular radius $\theta_*<\pi$ about every $v\in V$. All norms, averages,
and zonal integrals use the physical measure $dS$ on $\Sigma$.

In the proof of Proposition 67.3, the compact real target after scaling
$s=Lz$ is $[0,2]$, including every $(l+\nu)/L$ for $1\le l\le L$ and
$L\ge\nu$. Thus the reference to the interval $[1,2]$ there must be read
as $[0,2]$. In the fixed domain $\{|z|<5\}\setminus i[1,2]$, slit harmonic
measure has a positive minimum $\beta$ on the compact interval $[0,2]$.
The two-constants principle gives
$$
|H_v(l+\nu)|\le Ce^{CL}H_0^{1-\beta}D_L(h)^\beta,
\qquad 1\le l\le L.
$$
This proves the full low-degree bound stated in (67.4). The constant
mode is absent because $h$ has physical mean zero. The addition formula
is exactly $H_v(l+\nu)=|\Sigma|(\Pi_lh)(Rv)/m_l$, with
$m_l=\dim\mathcal Y_l$; its zonal norm is $(|\Sigma|/m_l)^{1/2}$.

For clarity, the radial series in §67 is
$$
U_s(v,\rho)=\sum_{j\ge0}\frac{(-v\rho^2/4)^j}{j!(s+1)_j}.
$$
The letters `qquad` following that displayed series are a typographical
separator only. The physical mixed-residue channel uses the real unit
first factor $\psi/b$ on $D$ and real unit mean-zero second factors on
$N$, exactly as in (55.4). It is measured through those original product
readings; no Laurent coefficient is supplied as an extra observation.

The independent audit read author proof SHA-256
`f8a72ad1b38b14dd2526e30278b4c352e9c9700ec4eea1b990ee8d74b2b3bd63`.
The corrected author proof preserved in the [archive](../archive/theory/calderon-ground-reflection-20261205/author/proof.txt)
has SHA-256 `1d0107da181924b68bb0b7631b17099b951517acd3c65c399c63cba328461ef7`.
The reviewed input used the overbroad phrase "every positive integer";
the current source restricts it to the fixed late tail $2,3,\ldots$.
The recorded review-input hash and the actual corrected-byte hash are
kept separately; the audit is not credited with a fresh review of the
post-correction bytes.
The [audit](../archive/theory/calderon-ground-reflection-20261205/audit/audit.txt)
ended natively `COMPLETE / COMMENT / exit 0`: its substantive approval and
minor sampling-index comment are distinguished. The archived symbolic
checks corroborate coefficients; the uniform analytic remainders and
collar estimates remain the reviewed analytic proofs, not consequences
of a finite computation. The authoritative current DKN readback and
physical source conventions in §68 remain in force. The original
nonlinear Q5(1), physical (SC), and exponent-$r$ inverse-log upper remain
open.

## 追加锚（本行以下为增补区）

## 70. Supported physical source synthesis and the fixed ground channel

This append continues §§67–69 at the read-only Theory revision
`60ba15962911c678ef2b6df018524d27dba88bdc`. It proves simultaneous
interpolation of finite source moments and finite actual centered mixed
residues, and approximation of an entire centered cap datum while keeping
the source moments exact. Every source is real, smooth, mean zero, and
supported in one fixed compact subset of the original control cap. The
physical multiplier removes the dual obstruction needed for these
constructions. Their costs are retained explicitly; no inverse-log upper
or physical sampling assertion (SC) is inferred from dense range.

Keep the fixed admissible instance of §55:
$$
\begin{gathered}
B_R^n,\quad n\ge3,\quad \Sigma=\partial B_R,\quad d=n-1,
\quad \nu=(n-2)/2,\\
D=\{R\omega:\omega_n>3/4\},\quad
N=\{R\omega:\omega_n<-3/4\},\quad
K=\{R\omega:\omega_1\ge\sqrt3/2\},\\
\Lambda=\lambda_1(B_R),\quad \kappa=4\lambda_0/(n-2),\qquad
\Lambda>\max\{\lambda_0,-\kappa,0\}.
\tag{70.1}
\end{gathered}
$$
The case $\lambda_0=0$ is included. All boundary integrals use physical
$dS$; all interior integrals use physical volume. Constants may depend on
this fixed instance, the fixed source window below, and the indicated
Sobolev order. No uniformity over changing instances is asserted.

Let $\phi>0$ be the volume-unit ground state, $\psi=\phi'(R)<0$,
$b=\|\psi\|_{L^2(D)}$, and $f_D=\psi/b$ on $D$. Set
$$
\begin{aligned}
X&=\{h\in L^2(\Sigma;\mathbb R):\operatorname{supp}h\subset K,
                    \ \int_\Sigma h\,dS=0\},\\
Y&=\{g\in L^2(N;\mathbb R):\int_Ng\,dS=0\},\qquad
Q_Nv=v-|N|^{-1}\int_Nv\,dS,\\
Ah&=-\partial_\nu S_\Lambda[(E_\kappa h)\phi],\qquad
Ch=bQ_N((Ah)|_N).
\tag{70.2}
\end{aligned}
$$
Here $E_\kappa$ is the boundary Poisson extension for $-\Delta+\kappa$,
and $S_\Lambda$ is the reduced Dirichlet resolvent of §55. The original
measured cutoffs equal one on $D,N$. Only $h$ is required to be supported;
$Ah$ is not. The exact centered normal operator remains
$C^*C=b^2P_XAR_N^*Q_NR_NA|_X$, rather than the whole-sphere multiplier
$A^2$.

Use physical orthonormal spherical harmonics $p_{lj}$, so the physical
spectral Sobolev norm is
$$
\|h\|_r^2=\sum_{l,j}(1+\tau_l)^r|\langle h,p_{lj}\rangle|^2,
\qquad \tau_l=l(l+n-2)/R^2.
\tag{70.3}
$$
Equivalently, with unit-sphere orthonormal harmonics this is the norm
$R^{n-1}\sum_{l,j}(1+\tau_l)^r|h_{lj}|^2$ of (9.2). In particular,
$\|h\|_0=\|h\|_{L^2(\Sigma,dS)}$. The truth class remains the original
real $C_c^\infty(K^\circ)$ mean-zero radius-$M$ class in this norm; no
new assertion about supported Sobolev closures at critical orders is
used.

## 71. Analytic physical adjoint rows and distributional support rigidity

On whole-sphere mean-zero functions, $A$ is the real selfadjoint,
rotation-equivariant multiplier of Proposition 55.1. Its degree-zero
coefficient is set to zero. At each positive degree $l\ge1$, its exact
coefficient is
$$
\begin{aligned}
a_l=\mathcal A(l+\nu)
 &=R\int_0^1\rho^{2(l+\nu)+1}\phi(R\rho)
 \frac{U_{l+\nu}(-R^2\kappa,\rho)U_{l+\nu}(R^2\Lambda,\rho)}
 {U_{l+\nu}(-R^2\kappa,1)U_{l+\nu}(R^2\Lambda,1)}\,d\rho,\\
U_s(v,\rho)&=\sum_{j\ge0}\frac{(-v\rho^2/4)^j}{j!(s+1)_j}.
\tag{71.1}
\end{aligned}
$$
Both boundary denominators and the physical factor $R$ are retained.
Proposition 55.1 gives $a_l>0$ and $a_l\asymp(1+l)^{-2}$, for either
admissible sign of $\kappa$ and for zero. Hence $A:H^q\to H^{q+2}$ is
bounded for every real $q$ on mean-zero functions, and its spectral
definition acts continuously on distributions. It commutes with
$T=-\Delta_\Sigma$, whose eigenvalues are $\tau_l$ in (70.3).

For $g\in Y$, let $E_Ng$ be zero extension to $\Sigma$ and define
$$
\mathcal B g=bA(E_Ng),\qquad
\langle Ch,g\rangle_{L^2(N)}=\langle h,\mathcal B g\rangle_{L^2(\Sigma)}
\quad(h\in X).
\tag{71.2}
$$
The symbol $\mathcal B$ here denotes this adjoint row map, not the full
two-variable residue denoted $B$ in §58. Zero extension is mean zero
because $g\in Y$. Selfadjointness of $A$ proves (71.2), with the original
$Q_N$ subtraction present. Uncentered test functions would not give this
identity in the stated form.

These rows are real analytic on $\Sigma\setminus\overline N$, with
uniform factorial bounds on every fixed compact subset there for
$\|g\|_Y\le1$. To check the precise elliptic input, put
$z_g=E_\kappa(E_Ng)$ and $u_g=S_\Lambda[z_g\phi]$. The $L^2$ boundary
Poisson map is bounded into $L^2(B_R)$ by the fixed positive gap. On a
boundary collar separated from $\overline N$, $z_g$ has zero Dirichlet
trace and solves an analytic homogeneous elliptic equation. Local
analytic boundary estimates therefore give common factorial derivative
bounds controlled by $\|g\|_Y$. Multiplication by the analytic radial
$\phi$ preserves them. The reduced resolvent is bounded into
$H^2\cap H_0^1$, and
$$
(-\Delta-\Lambda)u_g=(I-\Pi_\Lambda)(z_g\phi),\qquad u_g|_\Sigma=0.
$$
The finite projection term is analytic with coefficients bounded by
$C\|g\|_Y$ (in this mean-zero ground case it also vanishes). The
inhomogeneous analytic boundary estimate applied on smaller collars
gives common factorial bounds for $-b\partial_\nu u_g=\mathcal B g$.
Thus analyticity is proved for the actual normal trace; it is not
inferred from order-two smoothing alone. The same reasoning applies to
$Ah$ away from the support of $h$.

**Lemma 71.1 (support rigidity, including distributions).** Let $P$ be a
closed spherical cap of angular radius strictly less than $\pi$. If a
mean-zero distribution $u$ satisfies
$\operatorname{supp}u\subset P$ and $\operatorname{supp}(Au)\subset P$,
then $u=0$.

*Proof for smooth $u$.* Choose axes $v$ in a small open neighborhood of
the center of $P$ so both supports lie at angles at most a fixed
$\theta_*<\pi$ about each such axis. Integrate $u$ and $Au$ against the
normalized zonal kernel $Z_s$ of (37.2), using physical $dS$, to obtain
$H_v(s),G_v(s)$. The Mehler integral proves that these are even entire
functions and
$$
|H_v(s)|+|G_v(s)|\le C_u e^{\theta_*|\operatorname{Im}s|}.
\tag{71.3}
$$
At positive-degree samples $s=l+\nu$, the physical addition formula and
(71.1) give $G_v(s)=\mathcal A(s)H_v(s)$. No degree-zero sample is used.
The radial series proves that $\mathcal A$ is meromorphic on
$\operatorname{Re}s>-1$ and bounded holomorphic on a sufficiently far
right half-plane, as in §36.

For clarity, the exact sampling step needs no quantitative version of
(SC). Choose $s_*=l_*+\nu$ sufficiently far right and set
$F(z)=G_v(s_*+z)-\mathcal A(s_*+z)H_v(s_*+z)$. It is holomorphic on a
neighborhood of $\operatorname{Re}z\ge0$, vanishes at all nonnegative
integers, and is bounded by $Ce^{\theta_*|\operatorname{Im}z|}$. The
quotient $F(z)/\sin\pi z$ has removable integer singularities and is
bounded on $\operatorname{Re}z>1/2$: use the sine lower bound off small
integer disks and the maximum principle within those disks. On the
boundary line its modulus is at most
$Ce^{-(\pi-\theta_*)|\operatorname{Im}z|}$. A nonzero bounded
holomorphic function on a half-plane has finite negative boundary-log
integral with harmonic-measure weight comparable to $(1+y^2)^{-1}$;
this follows by mapping a nonzero interior point to the disk center,
applying Jensen's inequality, and then Fatou's lemma. The displayed
exponential decay makes that integral infinite. Thus $F=0$.
Meromorphic continuation yields $G_v=\mathcal A H_v$ on
$\operatorname{Re}s>-1$.

Evenness now gives, on the common strip,
$$
[\mathcal A(s)-\mathcal A(-s)]H_v(s)=0.
\tag{71.4}
$$
The exact physical reflection theorem 67.1 proves that the bracket is
not the zero meromorphic function. It supplies order $3$ outside
$n=6$, order $5$ in dimension six except at $\kappa=3\Lambda/5$, and
order $7$ at that admissible exceptional ratio. It also covers
$\kappa=0$. Therefore $H_v$ vanishes on an open set and hence
identically. The addition formula
$H_v(l+\nu)=|\Sigma|(\Pi_lu)(Rv)/\dim\mathcal Y_l$ makes each
positive-degree harmonic projection vanish on the open axis cap, hence
globally by analyticity. The constant mode is already zero. Harmonic
completeness gives $u=0$.

For distributions, choose normalized smooth zonal approximate-identity
kernels supported within geodesic distance $\epsilon$ of the diagonal,
and denote their convolution operators by $M_\epsilon$. They preserve
integral, map distributions to smooth functions, converge to the
identity in distributions, and enlarge support by at most $\epsilon$.
Their spherical harmonic multipliers commute with $A$. For sufficiently
small $\epsilon$, both $M_\epsilon u$ and
$AM_\epsilon u=M_\epsilon Au$ are supported in a single enlarged cap
still of angular radius less than $\pi$. The smooth result gives
$M_\epsilon u=0$; convergence gives $u=0$. This proves the distributional
claim without assuming unproved Carlson bounds for distributions. ∎

## 72. No finite-harmonic dual obstruction

**Lemma 72.1.** Let $U$ be a nonempty open ball compactly contained in
$K^\circ$. If $g\in Y$ and a finite real spherical harmonic sum $p$,
possibly including a constant, satisfy $\mathcal B g=p$ on $U$, then
$g=0$ and $p=0$.

*Proof.* Analyticity from §71 and connectedness of
$\Sigma\setminus\overline N$ extend the identity throughout that
exterior. Consequently $\mathcal B g-p$ is a distribution supported in
$\overline N$. Take $L$ containing all degrees of $p$ and put
$$
P_L(t)=\prod_{l=0}^L(t-\tau_l),\quad
u=P_L(T)E_Ng,\quad
v=P_L(T)(\mathcal B g-p)=bAu.
\tag{72.1}
$$
$P_L(T)$ is a local differential operator, so both $u$ and $v$ are
supported in $\overline N$. Commutation with $A$ justifies the last
identity on distributions. Their constant modes vanish because
$P_L(0)=0$. Lemma 71.1 gives $u=0$. The spectral zeros of $P_L(T)$
are exactly degrees $0,\ldots,L$; hence $E_Ng$ is a finite harmonic
sum. It is analytic and vanishes on the nonempty exterior of
$\overline N$, so it vanishes globally. Now $g=0$, and $p=0$ follows
from its vanishing on $U$. ∎

This is the physical obstruction removal. An abstract Gram inverse
does not prove it. For a reciprocal polynomial multiplier, a supported
function can have supported image, so the same conclusion would fail
in general. Here it follows from the actual Bessel coefficient and its
non-even order reflection, with both support and the constant mode
accounted for.

The same lemma also verifies injectivity of the centered $C$ used
below. If $Ch=0$ for $h\in X$, then $Ah=c$ on $N$ and analyticity
extends that constant to the connected exterior of $K$. Thus
$Ah-c$ is supported in $K$. The distributions $u=Th$ and
$Au=T(Ah-c)$ are both supported in $K$ and have zero constant mode.
Lemma 71.1 gives $Th=0$, so $h$ is constant on the sphere; its physical
mean zero gives $h=0$. This argument handles the measured constant
subtraction without assuming that $Ah$ itself is supported.

## 73. A fixed source window and an exponential harmonic lift

Fix once and for all $w\in C_c^\infty(K^\circ;\mathbb R)$,
$w\ge0$, supported in a fixed strict ball, and positive on a smaller
nonempty ball $U$. Write
$$
H_w=L^2(\{w>0\},w\,dS),\qquad
\|wf\|_2^2\le\|w\|_\infty\|f\|_w^2.
\tag{73.1}
$$
For $L\ge0$, let $p_0,\ldots,p_q$ be a physical real orthonormal
basis of all harmonics through degree $L$, with
$p_0=|\Sigma|^{-1/2}$, and put $p=(p_0,\ldots,p_q)^T$. Define
$$
S_L=\int_\Sigma wpp^T\,dS.
\tag{73.2}
$$
This is positive definite, since a harmonic polynomial vanishing on
$U$ vanishes everywhere. In fact
$$
\lambda_{\min}(S_L)\ge c e^{-CL}.
\tag{73.3}
$$

Here is a direct proof of the exponential rate. A spherical polynomial
$P$ of degrees at most $L$ restricts on each great circle to a
trigonometric polynomial of degree at most $L$. On any fixed arc of
length $2a<\pi$, interpolate $z^LP(z)$ at $2L+1$ equally spaced nodes.
Each Lagrange numerator on the unit circle is at most $2^{2L}$; the
denominator at node $j$ is bounded below by
$(ca/L)^{2L}j!(2L-j)!$. Since
$\sum_{j=0}^{2L}1/[j!(2L-j)!]=2^{2L}/(2L)!$, the factorial bound
gives
$$
\sup_{\text{circle}}|P|\le C_a^{L+1}\sup_{\text{arc}}|P|.
\tag{73.4}
$$
Choose concentric balls $U_1\Subset U_2$ inside $\{w\ge w_0>0\}$.
Every point on the sphere lies on a great circle through their center,
whose central fixed arc lies in $U_1$. Thus
$M:=\sup_\Sigma|P|\le Ce^{CL}m$, where $m:=\sup_{U_1}|P|$.
The elementary Fourier coefficient bound along great circles gives
$|\nabla P|\le C(1+L)^2M$ in physical coordinates. If $m>0$, a
maximum point in $\overline U_1$ has a ball inside $U_2$ of radius
$ce^{-CL}(1+L)^{-2}$ on which $|P|\ge m/2$. Integrating on this ball,
using its physical $d$-dimensional volume and then the bound for $M$,
gives $\|P\|_2\le Ce^{CL}\|P\|_{L^2(U_2)}$. Fixed polynomial
factors are absorbed into the exponential. The cases $m=0$ and $L=0$
are immediate. Since $w\ge w_0$ on $U_2$, this proves (73.3).

For prescribed real moments $u=(u_0,\ldots,u_q)^T$ define
$$
h_0=wp^TS_L^{-1}u.
\tag{73.5}
$$
Then $\langle h_0,p_i\rangle=u_i$ exactly. If $u_0=0$, $h_0$ is a
real smooth mean-zero source supported in the same fixed
$\operatorname{supp}w\Subset K^\circ$. Boundedness of multiplication
by the fixed smooth $w$ on physical $H^r$, (73.3), and the harmonic
spectral norm yield, for every fixed real $r\ge0$,
$$
\|h_0\|_r\le C_r(1+L)^r e^{CL}|u|.
\tag{73.6}
$$
For any prescribed mean-zero harmonic sum $z$ of degrees at most $L$,
choose the positive-degree moments $u_{lj}=z_{lj}/a_l$ and $u_0=0$.
Then
$$
\Pi_{1:L}(Ah_0)=z,\qquad
\|h_0\|_r\le C_r(1+L)^{r+2}e^{CL}\|z\|_2.
\tag{73.7}
$$
This realizes a finite output projection through the exact physical
$a_l$. It does not identify $z$ with the supported source or the entire
output, and it does not bound the cost of suppressing the remaining
cap output.

## 74. Exact finite mixed interpolation and its minimum source cost

Let $g_1,\ldots,g_m$ be any finite physical real orthonormal family in
$Y$. Set
$$
\begin{aligned}
r_j&=\mathcal B g_j,\qquad
d_j=\int_\Sigma wpr_j\,dS,\qquad
\widetilde r_j=r_j-p^TS_L^{-1}d_j,\\
K_{L,m}&=\left(\int_\Sigma w\widetilde r_i\widetilde r_j\,dS\right)_{i,j}.
\tag{74.1}
\end{aligned}
$$
The rows are analytic near $\operatorname{supp}w$, and
$\widetilde r_j$ is $H_w$-orthogonal to every $p_i$. If
$D_{ij}=\int wr_ir_j\,dS$ and $D_\times=(d_1,\ldots,d_m)$, then
$$
K_{L,m}=D-D_\times^TS_L^{-1}D_\times.
\tag{74.2}
$$

**Theorem 74.1.** $K_{L,m}$ is positive definite. Given any $u$ with
$u_0=0$ and any $z\in\mathbb R^m$, define
$$
\begin{gathered}
\beta_j=\langle Ch_0,g_j\rangle=d_j^TS_L^{-1}u,\quad
v=z-\beta,\quad c=K_{L,m}^{-1}v,\\
h=h_0+w\sum_{j=1}^mc_j\widetilde r_j.
\tag{74.3}
\end{gathered}
$$
Then $h\in C_c^\infty(K^\circ;\mathbb R)$ has support contained in
$\operatorname{supp}w$ and satisfies
$$
\langle h,p_i\rangle=u_i\quad(0\le i\le q),\qquad
\langle Ch,g_j\rangle=z_j\quad(1\le j\le m).
\tag{74.4}
$$
Its exact weighted source energy and physical norm bound are
$$
\begin{aligned}
\int_{w>0}\frac{|h|^2}{w}\,dS
 &=u^TS_L^{-1}u+v^TK_{L,m}^{-1}v,\\
\|h\|_2^2&\le\|w\|_\infty
       \left[u^TS_L^{-1}u+v^TK_{L,m}^{-1}v\right].
\tag{74.5}
\end{aligned}
$$

*Proof.* A zero quadratic form in (74.1) gives
$\mathcal B(\sum_jc_jg_j)=p$ on $U$ for a finite harmonic sum $p$.
Lemma 72.1 forces $\sum_jc_jg_j=0$; orthonormality gives $c=0$.
Thus positivity is proved for this physical Gramian. Orthogonality of
$\widetilde r_j$ makes all correction moments zero, including the
constant moment. Equation (71.2) makes the vector of correction
readings equal to $K_{L,m}c=v$, proving (74.4). The two summands of
$h/w$ in (74.3) are orthogonal in $H_w$, which gives (74.5).
Analyticity near the fixed source support and multiplication by $w$
prove smoothness and strict support. ∎

The energy in (74.5) is the minimum among all sources $h=wf$ with
$f\in H_w$ satisfying these constraints. Indeed, the constructed $f$
is in the span of $p_i$ and $\widetilde r_j$; every other feasible
$f$ differs by a vector orthogonal to that row span. The Pythagorean
identity proves minimality. The minimum is attained by a smooth source,
although the minimization allowed nonsmooth ones.

In particular, $u=0$ allows arbitrary finite centered residue readings
while killing every source harmonic through $L$. Conversely, $z=0$
allows arbitrary finite low source moments with those finitely many
readings zero. Neither assertion makes the whole datum zero; $C$
remains injective.

There is also an exact regularized formula. Replace $c$ by
$c_\alpha=(K_{L,m}+\alpha I)^{-1}v$, $\alpha>0$, in (74.3).
All source moments stay exact and
$$
\begin{aligned}
z-(\langle Ch_\alpha,g_j\rangle)_j
 &=\alpha(K_{L,m}+\alpha I)^{-1}v,\\
\|z-(\langle Ch_\alpha,g_j\rangle)_j\|
 &\le\frac{\alpha}{\lambda_{\min}(K_{L,m})+\alpha}|v|,\\
\|h_\alpha\|_2^2
 &\le\|w\|_\infty\left[u^TS_L^{-1}u+\frac{|v|^2}{4\alpha}\right].
\tag{74.6}
\end{aligned}
$$
The last inequality is $\lambda/(\lambda+\alpha)^2\le1/(4\alpha)$
applied to the actual Gram eigenvalues, not to a surrogate norm.

## 75. Full centered-cap approximation with the source moments exact

Let $P_L^w$ be the orthogonal projection in $H_w$ onto the span of
$p_0,\ldots,p_q$, and restrict $\mathcal B$ to the fixed source
window. Define
$$
\widetilde{\mathcal B}_L=(I-P_L^w)\mathcal B:Y\longrightarrow H_w,
\qquad K_L=\widetilde{\mathcal B}_L^*\widetilde{\mathcal B}_L:Y\longrightarrow Y.
\tag{75.1}
$$
The adjoint uses $w\,dS$ on $H_w$ and physical $L^2(N,dS)$ on $Y$.
Thus $K_{L,m}$ in (74.1) is precisely the compression of $K_L$ to
$g_1,\ldots,g_m$. Uniform local $C^k$ bounds on a neighborhood of
$\operatorname{supp}w$ and compact embedding into weighted $L^2$ show
that $\widetilde{\mathcal B}_L$ is compact. If it annihilates $g$,
then $\mathcal B g$ equals a finite harmonic sum on $U$; Lemma 72.1
gives $g=0$. Hence $K_L$ is positive, compact and injective.

**Theorem 75.1.** Fix $L$, $u_0=0$, and any $y\in Y$. With $h_0$ as
in (73.5), put
$$
v=y-Ch_0,\quad q_\alpha=(K_L+\alpha I)^{-1}v,\quad
h_\alpha=h_0+w\widetilde{\mathcal B}_Lq_\alpha.
\tag{75.2}
$$
Every $h_\alpha$ is real, smooth, supported in the same
$\operatorname{supp}w\Subset K^\circ$, and has exactly the source
moments $u$. Moreover
$$
Ch_\alpha-y=-\alpha(K_L+\alpha I)^{-1}v\longrightarrow0
\quad\text{in }L^2(N,dS),
\tag{75.3}
$$
and
$$
\begin{aligned}
\int_{w>0}\frac{|h_\alpha|^2}{w}\,dS
 &=u^TS_L^{-1}u+\langle K_Lq_\alpha,q_\alpha\rangle_Y,\\
\|h_\alpha\|_2^2
 &\le\|w\|_\infty\left[u^TS_L^{-1}u+\frac{\|v\|_Y^2}{4\alpha}\right],\\
\|h_\alpha\|_r
 &\le C_r(1+L)^re^{CL}\left[|u|+\alpha^{-1}\|v\|_Y\right]
 \qquad(r\ge0).
\tag{75.4}
\end{aligned}
$$

*Proof.* For $f\perp\operatorname{span}\{p_i\}$ in $H_w$, (71.2)
gives
$$
\langle C(wf),g\rangle_Y
 =\langle f,\mathcal B g\rangle_w
 =\langle f,\widetilde{\mathcal B}_Lg\rangle_w.
$$
Therefore $C(w\widetilde{\mathcal B}_Lq)=K_Lq$, proving the residual
identity. Weighted orthogonality proves the exact moments, mean zero,
and energy identity. The analytic row estimate applies to every
$q\in Y$, so multiplication by $w$ gives a genuinely smooth compactly
supported source. Injectivity of $K_L$ means its spectral mass at zero
is zero. The factors $\alpha/(\lambda+\alpha)$ are bounded by one
and tend to zero at every $\lambda>0$; the spectral theorem and
dominated convergence give (75.3) in the full physical cap norm.

For the Sobolev bound, the analytic collars give
$\|w\mathcal Bq\|_r\le C_r\|q\|_Y$ and
$\|\mathcal Bq\|_w\le C\|q\|_Y$. The coefficients of
$P_L^w\mathcal Bq$ are $S_L^{-1}d$, where
$d_i=\langle p_i,\mathcal Bq\rangle_w$. The map
$c\mapsto p^Tc$ has $H_w$ norm at most
$\|w\|_\infty^{1/2}|c|$, because the $p_i$ are physically
orthonormal. Its adjoint thus gives $|d|\le C\|q\|_Y$ with no
dimension factor. Equations (73.3), (70.3), and bounded smooth
multiplication imply
$\|wP_L^w\mathcal Bq\|_r\le C_r(1+L)^re^{CL}\|q\|_Y$.
Combine this with (73.6), $\|q_\alpha\|_Y\le\alpha^{-1}\|v\|_Y$,
and the same scalar energy bound as in (74.6). ∎

In particular, in the product of the finite-dimensional physical
harmonic norm and the physical cap norm,
$$
\overline{\{(\Pi_{1:L}h,Ch):h\in C_c^\infty(K^\circ;\mathbb R),
 \ \operatorname{supp}h\subset\operatorname{supp}w,\ \int_\Sigma h\,dS=0\}}
 =V_L\times Y,
\tag{75.5}
$$
where $V_L$ consists of degrees $1,\ldots,L$. The first coordinate can
be held exact along the approximating sequence. For a finite low output
projection instead of source moments, divide by the exact $a_l$ as in
(73.7).

## 76. Exact conditioning boundary and a physical near-null family

Let $E_L$ be the spectral resolution of the actual $K_L$ and set
$\mu_v(S)=\|E_L(S)v\|_Y^2$. The construction gives the exact tradeoff
$$
\begin{aligned}
\|Ch_\alpha-y\|_Y^2
 &=\int\left(\frac{\alpha}{\lambda+\alpha}\right)^2\,d\mu_v(\lambda),\\
\int_{w>0}\frac{|h_\alpha|^2}{w}\,dS
 &=u^TS_L^{-1}u+
   \int\frac{\lambda}{(\lambda+\alpha)^2}\,d\mu_v(\lambda).
\tag{76.1}
\end{aligned}
$$
For each fixed target residual, every desired accuracy is attained for
some $\alpha$ with the source cost in (75.4). Without information on
$\mu_v$ near zero this is no accuracy-only or $L$-only rate. The finite
cost (74.5) likewise does not establish exponential conditioning for a
chosen growing probe family.

There is a further precise limitation on a possible uniform statement.
For fixed $L$, $Y$ is infinite dimensional and
$\widetilde{\mathcal B}_L$ is compact. Any orthonormal sequence
$g_j\in Y$ is weakly null, so
$\|\widetilde{\mathcal B}_Lg_j\|_w^2\to0$. Each scalar Gramian is
positive by Lemma 72.1, but
$$
\inf_{\|g\|_Y=1}K_{L,1}[g]
 =\inf_{\|g\|_Y=1}\|\widetilde{\mathcal B}_Lg\|_w^2=0.
\tag{76.2}
$$
Thus a positive conditioning bound depending only on $L,m$ cannot hold
uniformly over all admissible orthonormal probe families, even at
$m=1$. A useful rate must specify a probe family or additional target
spectral information. Similarly the nonzero eigenvalues of the compact
injective $K_L$ tend to zero, so
$\|\alpha(K_L+\alpha I)^{-1}\|_{Y\to Y}=1$ for every $\alpha>0$.
The convergence in (75.3) is strong for each fixed residual, not uniform
over its unit ball. These facts delimit the result; they do not decide
the structured physical inverse estimate (SC).

For an actual physical near-null family, fix $L\ge1$ and nonzero $u$
with $u_0=0$, and take $y=0$ in Theorem 75.1. Then
$$
\Pi_{1:L}h_\alpha=u_{1:q},\quad
\|Ch_\alpha\|_Y\to0,\quad
\operatorname{supp}h_\alpha\subset\operatorname{supp}w,\quad
\int_\Sigma h_\alpha\,dS=0,\quad
\|h_\alpha\|_2\to\infty.
\tag{76.3}
$$
Indeed, a bounded subsequence as $\alpha\downarrow0$ would have a
weak $L^2$ limit in the closed space $X$. Boundedness of $C$ and strong
convergence of the data imply $Ch=0$. Published injectivity of $C$
gives $h=0$, contradicting the nonzero fixed moments, which pass to the
weak limit. This proves the asserted norm divergence, rather than just
the existence of an unbounded subsequence. After normalization to unit
$L^2$ norm the fixed low moments tend to zero. It supplies no
bounded-source counterexample to (SC) or logarithmic stability.

The cutoff variables of §§67,69 must still be formed from that same
physical source:
$$
c_N=|N|^{-1}\int_NAh\,dS,\qquad
g=\chi(Ah-c_N),\qquad e=(1-\chi)(Ah-c_N).
\tag{76.4}
$$
Here $\chi=1$ for $\arccos\omega_1\le\pi/4$ and
$\operatorname{supp}\chi\subset\{\arccos\omega_1<\pi/3\}$,
exactly as in §69. No freely prescribed entire pair $(H_v,G_v)$ is
realized by the interpolation theorem, and no extra support condition
on $Ah$ is imposed. The estimate
$$
D_L(h)\le Ce^{CL}\|h\|_2^{1-a}\|e\|_2^a
\quad(h\in X,\ L\text{ large},\ a>0\text{ fixed})
$$
remains the unproved physical assertion (SC). The results above neither
prove it nor give a physical counterexample to it.

## 77. Original physical probes, absolute noise, and the truth budget

For every real unit $g_j\in Y$ used above, the probe is the actual real
unit product $f_D\otimes g_j$, with $f_D=\psi/b$ on the original
$D$. At the common physical frequency $\mu=\Lambda+t$, the raw return
of (55.4) satisfies
$$
\begin{aligned}
\frac{tZ_t(g_j)}{\gamma(\Lambda+t)}
 &=\langle Ch,g_j\rangle+e_t(h,g_j)
             +\frac{t\sigma\xi_j}{\gamma(\Lambda+t)},\\
|e_t(h,g_j)|&\le C|t|\|h\|_2,\qquad
\gamma(\mu)=\frac{4(\lambda_0-\mu)}{n-2},\quad
\xi_j\stackrel{\rm iid}{\sim}N(0,1).
\tag{77.1}
\end{aligned}
$$
The ground double residue vanishes for mean-zero sources, and the other
simple term is killed by $\int_Ng_j\,dS=0$. Thus the interpolated
$z_j$ is the centered mixed-residue mean of these genuine readings.
The exact finite-$t$ mean also retains the displayed remainder; a
Laurent coefficient is not supplied as a separate observation.

Raw noise variance is still $\sigma^2$ per fresh reading. Known
postprocessing alone changes its variance. Across $m$ readings, the
rescaled deterministic-error vector is bounded by
$C\sqrt m|t|\|h\|_2$, and the sum of noise variances is
$$
\frac{mt^2\sigma^2}{|\gamma(\Lambda+t)|^2}.
\tag{77.2}
$$
The costs in (74.5)–(74.6) can be inserted into these bounds. They give
instance-dependent finite-source detuning choices; they do not give
uniform exponential sufficient detuning over a Sobolev ball.

All constructed sources have finite physical $H^r$ norm. To enter the
original radius-$M$ smooth truth class, replace a nonzero source by
$sh$, $s=\min\{1,M/\|h\|_r\}$. Source moments, centered data, mixed
residues, and residuals relative to the correspondingly scaled targets
all scale by $s$. Absolute raw noise $\sigma$ does not. Fixed nonzero
targets at a fixed uniformly bounded source cost are not asserted.

## 78. Independent audit, source attribution, and remaining claims

The source proof is `../calderon/proof.txt`, SHA256
`6e9d787a3f92227416c397b18431b53a9d14878c88e92157876f4093057cfbf2`,
dated 2026-12-06. This packaging independently checked its analytic
adjoint-row construction, support-rigidity extension to distributions,
finite-harmonic obstruction removal, Gram positivity and minimum
energy, full-cap spectral approximation, source norm divergence, and
the physical probe/noise identities. Sections 71–72 expand the exact
sampling and elliptic arguments; (76.2) states the additional
arbitrary-probe conditioning limitation explicitly. No unresolved
mathematical gap was found in the stated source-range conclusions
relative to the pinned analytic inputs. This audit is mathematical
prose and exact-source comparison, without Lean/kernel certification.

The exact Theory input is
`docs/develop/theory/CALDERON_CAP_LOGARITHMIC_STABILITY.md` at
`60ba15962911c678ef2b6df018524d27dba88bdc`, whole-file SHA256
`f5fd06f1fc170e2ac52cd1e717fa3ff6e182b08538c9ac2900c274be53e8c838`.
Its newest preceding section is §69. The physical coefficient,
analytic collars and reflection identities are reused from §§36–39,
51–52,55,57,67–69, not claimed as new results here. The generic
analytic-envelope example in §67 remains a method obstruction only.
The preceding volume's warning at (19.40) about deriving uncontrolled
global product approximation from local Runge is respected: (75.3)
keeps the entire actual centered cap norm and (76.1) keeps the cost.

The main repository was read at exact commit
`1869731339c566e740ccccea03dabd1da4419389`, including
`D5/S3/Observer/Dynamics/ControllabilityGramianReachableRange.lean` and
`D5/S3/Observer/Hilbert/FiniteMoorePenroseInverse.lean`. Their general
range/kernel duality and finite Gram/pseudoinverse mechanisms are
reused as mathematics. They do not formalize the new physical Bessel
obstruction removal or certify this append. The finite Moore–Penrose
file retains its Kitware/upstream proof-source attribution; no new
local ownership of that general mechanism is claimed.

The original external problem is Daudé–Kamran–Nicoleau, *On the hidden
mechanism behind non-uniqueness for the anisotropic Calderón problem
with data on disjoint sets*,
[arXiv:1701.09056v2](https://arxiv.org/pdf/1701.09056v2),
definitions (1.4)–(1.5) and §5, p.22, Q5(1). The saved original TeX
`next-calderon-two-frequency-20261204/sources/dkn-source.tex`, SHA256
`4badf253383db106011915b01b67c14d95444d7555d7b264c6547abda417da3d`,
was checked against those conventions. Its partial DN map uses the
outward unit-normal derivative, with input supported in the Dirichlet
patch and zero elsewhere. The nonzero-frequency weak Green identity
retains its mass term as in §1. Q5(1) concerns nonlinear metric
uniqueness at one fixed nonresonant frequency on a smooth compact
connected manifold with connected boundary and disjoint measured
patches, modulo its stated gauges. It does not impose exact volume,
a second frequency, a prescribed collar, or this statistical tangent
experiment. The source-range theorem here is derived in the repo's
physical tangent model; it is not attributed to DKN and does not solve
their unrestricted nonlinear question. No live latest-version or
external-priority determination is asserted.

The proved advance is fixed-support physical synthesis: a quantitative
finite harmonic lift, exact simultaneous finite source/data
interpolation, and full centered-cap approximation with exact moments
and explicit energy/residual formulas. Useful conditioning or
target-tail estimates for a specified mixed family remain to be
proved. The physical (SC), exponent-$r$ logarithmic inverse upper,
its corresponding upper regularization bias and aggregate exponential
inverse-weight bound, and unconditional exponential-scale sufficient
detuning remain open. Existing exponential necessary detuning and
arbitrary-detuning existence results are unchanged. No nonlinear
finite-amplitude or nonlinear likelihood theorem is claimed.

## 追加锚（本行以下为增补区）

## 79. Reversed analytic rows in the fixed ground mixed channel

Keep exactly the fixed admissible physical instance (70.1), the spaces
$X,Y$, the multiplier $A$, the physical measures and Sobolev norms of
(70.2)–(70.3), and the fixed source window $w$ of §73. In particular,
$n\ge3$, $d=n-1$, $\Lambda=\lambda_1(B_R)$,
$\Lambda>\max\{\lambda_0,-\kappa,0\}$, and $\lambda_0=0$ is allowed.
Write
$$
H_w=L^2(\{w>0\},w\,dS),\qquad
\mathcal B g=bA(E_Ng),\qquad
T_L=(I-P_L^w)\mathcal B,\qquad K_L=T_L^*T_L,
\tag{79.1}
$$
as in §§71,75. Here $E_N$ is zero extension, and $P_L^w$ projects
onto all harmonics through degree $L$, including the constant. All
spaces and coefficients below are real. Constants may depend on this
fixed instance and window, and constants with a Sobolev subscript may
also depend on that order. The constants in the exponential estimates
are independent of $L$, the moment index $k$, and the finite family
size $m$.

For $f\in H_w$, extend
$h_f=w(I-P_L^w)f$ by zero off $\{w>0\}$. Then
$$
h_f\in X,\qquad
\|h_f\|_{L^2(\Sigma)}\le\|w\|_\infty^{1/2}\|f\|_w,
\qquad T_L^*f=bQ_N((Ah_f)|_N).
\tag{79.2}
$$
Indeed, orthogonality to the constant gives $\int_\Sigma h_f\,dS=0$,
and the norm bound uses (73.1) and orthogonal projection contraction.
Selfadjointness in (71.2) gives, for $g\in Y$,
$$
\langle T_Lg,f\rangle_w
 =b\int_Ng(Ah_f)\,dS.
\tag{79.3}
$$

**Lemma 79.1 (uniform reversed analytic rows).** There is a fixed
finite collection of analytic boundary charts covering $\overline N$
on which, after shrinking their domains once, the functions $bAh_f$
have common analytic factorial bounds controlled by $C\|f\|_w$,
uniformly for $L\ge0$. In each such chart the bounds have the form
$$
\|\partial^\alpha(bAh_f)\|_{L^\infty}
 \le C_0 C_1^{|\alpha|}|\alpha|!\,\|f\|_w.
\tag{79.4}
$$

*Proof.* This is the separated-collar argument of §71 with the roles
of the two separated boundary regions reversed. For any mean-zero
$h\in L^2(\Sigma)$ supported in $\operatorname{supp}w$, put
$z=E_\kappa h$ and $u=S_\Lambda[z\phi]$. The fixed positive gap gives
$\|z\|_{L^2(B_R)}\le C\|h\|_2$, and the reduced resolvent gives
$\|u\|_{H^2(B_R)}\le C\|h\|_2$. On a fixed collar of $\overline N$
separated from $\operatorname{supp}w$, $z$ solves its analytic
homogeneous elliptic equation with zero Dirichlet trace. Its local
analytic boundary norms are therefore controlled by $C\|h\|_2$.
Moreover,
$$
(-\Delta-\Lambda)u=(I-\Pi_\Lambda)(z\phi),\qquad u|_\Sigma=0.
$$
The product $z\phi$ has the same local analytic control. The finite
projection term is analytic with coefficients bounded by $C\|h\|_2$;
in this mean-zero ground case it vanishes by angular averaging.
The inhomogeneous analytic Dirichlet estimate on smaller collars
therefore bounds the actual normal trace $-b\partial_\nu u=bAh$.
A finite cover yields common constants. Applying (79.2) proves
(79.4), with no $L$-dependent coefficient estimate for $P_L^w$ needed.
Only the $L^2$ norm of $h_f$ enters; analyticity of $w$ is not required.
∎

## 80. Many physical probes with exponentially small Schur Gramian

**Theorem 80.1.** There are fixed $c,C>0$ and a coordinate cube
$V\Subset N^\circ$ such that, for every integer $k\ge1$, there is a
subspace $G_k\subset C_c^\infty(V;\mathbb R)\cap Y$ with
$\dim G_k\ge P'_k:=\binom{k+d}{d}$ and
$$
\begin{aligned}
\|E_Ng\|_{H^s(\Sigma)}&\le C_s k^s\|g\|_{L^2(N)}
                  &&(s\ge0),\\
\|T_Lg\|_w&\le Ce^{-ck}\|g\|_{L^2(N)}
                  &&(L\ge0)
\end{aligned}
\qquad(g\in G_k).
\tag{80.1}
$$
The space $G_k$ is independent of $L$. For every physical orthonormal
family $g_1,\ldots,g_m$ in $G_k$, $1\le m\le\dim G_k$, the actual
matrix (74.1) satisfies
$$
0<K_{L,m}\le C^2e^{-2ck}I_m\qquad(L\ge0).
\tag{80.2}
$$

*Proof.* Choose $V$ sufficiently small in one chart of Lemma 79.1,
and write $y$ for its coordinates, centered at the cube center.
The total-degree-$k$ Taylor polynomial $\mathcal T_{k,L}f$ of $bAh_f$
satisfies
$$
\sup_V|bAh_f-\mathcal T_{k,L}f|
 \le Ce^{-ck}\|f\|_w.
\tag{80.3}
$$
For completeness, (79.4) bounds a Taylor coefficient of multiindex
$\alpha$ by $C C_1^{|\alpha|}|\alpha|!/\alpha!$. Shrinking the cube
so that $dC_1\max_i|y_i|<\theta<1$ makes the summed homogeneous
terms and their tail geometric. This accounts for all multiindices
and proves a common remainder, rather than merely pointwise
analyticity.

Place $2P'_k$ disjoint translated smooth bumps of coordinate scale
$a/k$ inside $V$, with a fixed sufficiently small $a>0$. This is
possible because $P'_k=O(k^d)$, with a bound valid for all $k\ge1$.
Normalize each bump in physical $L^2(dS)$ and let $F_k$ be their
$2P'_k$-dimensional orthonormal span. The smooth chart density is
bounded above and below on this fixed cube. Rescaling and disjoint
supports consequently give, for every integer $j\ge0$,
$$
\|E_Ng\|_{H^j(\Sigma)}\le C_jk^j\|g\|_2\qquad(g\in F_k).
$$
Local derivative norms are equivalent to the physical spectral norms
(70.3). Interpolation of those spectral norms between order zero and
an integer $j\ge s$ proves the bound for every real $s\ge0$.
All zero extensions are smooth because $V\Subset N^\circ$.

Define $G_k$ by the $P'_k$ real constraints
$$
\int_Ng(y)y^\alpha\,dS(y)=0\qquad(|\alpha|\le k)
\tag{80.4}
$$
inside $F_k$. Rank-nullity gives $\dim G_k\ge2P'_k-P'_k=P'_k$;
independence of the constraints is not needed. The constant equation
gives the exact physical mean zero. In particular, the chart density
has not been omitted from the moment conditions.

The pairing of $g\in G_k$ with $\mathcal T_{k,L}f$ vanishes.
Equations (79.3), (80.3) and Cauchy–Schwarz on the fixed $V$ give
$$
|\langle T_Lg,f\rangle_w|
 \le Ce^{-ck}\|g\|_2\|f\|_w.
$$
Duality proves (80.1), with the fixed physical volume factor absorbed
into $C$. Applying this to $\sum_j a_jg_j$ gives the matrix upper
bound (80.2). Its strict positivity is precisely Theorem 74.1, whose
physical obstruction removal is retained. ∎

## 81. Exact weighted costs and a quantified probe Sobolev budget

Fix $L,k$ and a family from Theorem 80.1. Use $S_L,h_0,d_j$ and
$\beta_j=d_j^TS_L^{-1}u$ exactly as in §§73–74. Given $u_0=0$ and
$z\in\mathbb R^m$, minimize over sources $h=wf$, $f\in H_w$, extended
by zero off $\{w>0\}$, with the moments and readings in (74.4).
Then the exact identity of (74.5) and (80.2) give
$$
\begin{aligned}
\min_h\int_{w>0}\frac{|h|^2}{w}\,dS
 &=u^TS_L^{-1}u+(z-\beta)^TK_{L,m}^{-1}(z-\beta)\\
 &\ge u^TS_L^{-1}u+C^{-2}e^{2ck}|z-\beta|^2.
\tag{81.1}
\end{aligned}
$$
Indeed, positive matrix order gives
$K_{L,m}^{-1}\ge C^{-2}e^{2ck}I_m$. The minimum is attained by the
real smooth fixed-window source (74.3), so it is also the minimum
over smooth feasible sources in this weighted class. This is a lower
bound on the specified weighted window energy. The minimization
does not allow an additional source outside $\{w>0\}$ whose cost
would be absent from the integral, and it does not give an
unweighted physical $L^2$ source-norm lower bound.

In particular, $u=0$ makes $\beta=0$, and any $|z|=1$ costs at
least $C^{-2}e^{2ck}$. Conversely, if all source moments through $L$
vanish and this weighted energy is at most $E$, then the vector of
these actual centered residue readings satisfies
$$
\big\|(\langle Ch,g_j\rangle)_{j=1}^m\big\|_2
 \le Ce^{-ck}\sqrt E.
\tag{81.2}
$$
To see this directly, $f=h/w$ is orthogonal to the harmonic space
through $L$ in $H_w$. For every unit $a\in\mathbb R^m$, pair $f$
with $T_L(\sum_j a_jg_j)$ and use (80.1). Taking the supremum over
$a$ gives (81.2), without an extra factor depending on $m$.

For every fixed $s>0$ and all sufficiently large $M$,
$$
\inf_{\substack{g\in C_c^\infty(V;\mathbb R)\cap Y\\
 \|g\|_2=1,\ \|E_Ng\|_{H^s(\Sigma)}\le M}}
 \langle K_Lg,g\rangle_Y
 \le C'_s\exp(-c'_s M^{1/s})\qquad(L\ge0).
\tag{81.3}
$$
Here $M$ is a budget for the second probe factor. It is distinct from
the source truth budget in §77. Choose
$k=\lfloor(M/C_s)^{1/s}\rfloor\ge1$ and a unit vector in $G_k$.
Then (80.1) proves admissibility and the estimate, absorbing the
floor into fixed constants. This quantifies the obstruction (76.2)
using smooth physical probes with controlled Sobolev norm.

Any proposed matching positive lower bound must specify its dependence
on $L$. The harmonic spaces are dense in $H_w$, so $P_L^w\to I$
strongly and $\|T_Lg\|_w\to0$ for each fixed $g\in Y$. In fact
$\mathcal B$ is compact by the analytic row bounds, and therefore
$\|T_L\|\to0$. Thus no positive lower bound uniform over all $L$
can hold at a fixed nonempty probe Sobolev budget. Matching estimates
for fixed $L$, or with quantified joint dependence on $L$ and that
budget, are not supplied here.

## 82. The full Schur spectrum and finite-cutoff interlacing

Let $\lambda_j(K_L)$ be the positive eigenvalues in decreasing order,
counting multiplicity. Section 75 proves that $K_L$ is positive,
compact and injective on the infinite-dimensional physical space
$Y$, so there are infinitely many such eigenvalues.

**Theorem 82.1.** There are fixed $C_1,c_1>0$ such that
$$
\lambda_j(K_L)\le C_1\exp(-c_1j^{1/d})
 \qquad(j\ge1,\ L\ge0).
\tag{82.1}
$$
With $q_L=\dim\operatorname{ran}P_L^w-1$, one also has
$$
\lambda_{j+q_L}(K_0)\le\lambda_j(K_L)\le\lambda_j(K_0)
 \qquad(j\ge1,\ L\ge0).
\tag{82.2}
$$

*Proof.* Cover $\overline N$ by $J$ sufficiently small fixed chart
cubes from Lemma 79.1. Take a disjoint measurable partition of $N$
subordinate to this cover. On each piece replace $bAh_f$ by its
total-degree-$k$ Taylor polynomial in that chart, and apply $Q_N$
to the resulting piecewise polynomial. This defines a linear map
$R_{k,L}:H_w\to Y$ of rank at most $JP'_k$. Equations (79.2),
(79.4) and the same Taylor tail estimate as in (80.3) give
$$
\|T_L^*-R_{k,L}\|_{H_w\to Y}\le Ce^{-ck},\qquad
s_{JP'_k+1}(T_L^*)\le Ce^{-ck}.
\tag{82.3}
$$
The second statement is the singular-value variational principle.
The partition need only be measurable, because approximation is in
physical $L^2(N)$; applying $Q_N$ cannot increase rank or error.
Since $P'_k=\binom{k+d}{d}=O(k^d)$, monotonicity of singular values
gives $s_j(T_L^*)\le C\exp(-cj^{1/d})$ for large $j$.
The remaining finitely many indices are covered by
$\|T_L\|\le\|\mathcal B\|$, uniformly in $L$.
The nonzero singular values of $T_L^*$ and $T_L$ agree, and their
squares are the eigenvalues of $K_L$. This proves (82.1).

The weighted harmonic spaces are nested. Therefore $P_L^w-P_0^w$
is an orthogonal projection of rank $q_L$, and
$$
K_0-K_L=\mathcal B^*(P_L^w-P_0^w)\mathcal B\ge0,
\qquad \operatorname{rank}(K_0-K_L)\le q_L.
\tag{82.4}
$$
Positive order gives the upper inequality of (82.2). Intersect the
span of the first $j+q_L$ eigenvectors of $K_0$ with the kernel of
$K_0-K_L$. The intersection has dimension at least $j$. Every unit
vector in it has $K_L$ Rayleigh quotient equal to its $K_0$ quotient
and at least $\lambda_{j+q_L}(K_0)$. The max-min principle proves
the lower inequality. No lower exponential spectral rate is assumed.
∎

## 83. Prior coverage, source attribution, and the precise boundary

Section 57 already provides the forward source-row analytic moment
method and its physical Sobolev bounds. Sections 74–75 already prove
strict Gram positivity, the exact weighted minimum-energy formula,
compactness and injectivity of $K_L$. Section 76 already excludes
arbitrary-probe conditioning bounded below solely by $L,m$.
Those mechanisms and conclusions are reused. The additional results
here are the reversed, $L$-uniform analytic estimate, the simultaneous
probe spaces of dimension at least $\binom{k+d}{d}$, their quantitative
Gram and weighted-cost bounds under a growing probe Sobolev budget,
and the full Schur spectral upper rate with the cutoff interlacing.

The source is the round-eight manuscript
`crossdomain-dec06-round8/calderon/proof.txt`, supplied to this audit
as `../calderon/proof.txt`, dated 2026-12-06, SHA256
`b6cee71088b7b811cf580d6b13436a0af8aa3596f93b49fd04deee06eea7100f`.
Its construction and mathematical claims are credited to that source.
The present independent Codex audit checked the reversed actual normal
trace, all $L$-uniform constants, the moment-nullspace count and
physical Sobolev estimates, matrix inversion and the exact minimization
domain, the singular-value index count, and the interlacing argument.
The packaging makes the fixed-window energy domain explicit and
qualifies the possible matching lower bounds by their dependence on
$L$. No substantive gap was found in these stated fixed-window
conclusions relative to the pinned analytic inputs.

The exact Theory input is
`docs/develop/theory/CALDERON_CAP_LOGARITHMIC_STABILITY.md` at
`4a3f1f5480b61f40770372ee1027321aa82c5a7e`, whole-file SHA256
`31f6df5253752d0d7991ed4da356ce267873bd1957d13576e1a1ae432e1b406a`.
Its newest preceding numbered section is §78. The checked file agrees
byte for byte with that exact revision. In main at exact commit
`0da862f062a83cd7423caea6c1e6420b45310b97`, the comparison read
`D5/S3/Observer/Dynamics/ControllabilityGramianReachableRange.lean`,
`D5/S3/Observer/Hilbert/FiniteMoorePenroseInverse.lean`,
`D5/S3/Observer/Hilbert/FiniteSynthesisGramDistance.lean`, and
`D5/S3/Observer/LinearMemory/HankelGramianSingularValues.lean`.
They supply general Gram, range, projection and singular-value
mechanisms, rather than the physical analytic estimates above. The
finite Moore–Penrose file retains its Kitware/upstream authorship
and proof-source attribution chain; no new ownership of those general
mechanisms is claimed. Comparison with the pinned Theory and these
main results found no preceding statement of the additional
quantitative physical conclusions. This is a mathematical prose audit,
without a Lean/kernel-verification or external-priority claim.

Every unit $g_j$ above is still used through the original physical
product $f_D\otimes g_j$ of §77. The readings in (81.1)–(81.2) are
their centered mixed-residue coefficients; the finite-$t$ raw
measurements retain the remainder and absolute-noise convention of
(77.1)–(77.2). Sources entering a fixed physical truth ball must still
be scaled as in §77. Neither the spectral upper estimate nor the
weighted energy lower bound proves the physical (SC), a logarithmic
inverse upper estimate, an inverse-weight upper bound, or uniform
exponential sufficient detuning. Matching spectral lower rates and
useful quantitative conditioning for a specified growing family remain
unproved. No nonlinear finite-amplitude conclusion or resolution of
the unrestricted DKN question is asserted.
## 追加锚（本行以下为增补区）

## 84. Exact reciprocal Gaussian design on the physical mixed Schur operator

Use the actual ground-cap mixed-residue map of §§70–83, with the
fixed physical geometry and source window. Fix $L\ge0$
and any real orthonormal finite mean-zero physical measurement
family $g_1,\ldots,g_m$ on $N$. Let $K=K_{L,m}>0$
be the exact finite Schur Gram matrix of (74.1).
Each source intervention belongs to the fixed-window domain $h=wf$,
$f\in H_w$. It is real and smooth, compactly supported in $K^\circ$,
and kills every source harmonic through $L$.
Use energy $e(h)=\int_{w>0}|h|^2/w\,dS$.
In this section $K$ in matrix expressions denotes $K_{L,m}$,
and $K^\circ$ denotes the interior of the physical source cap.
Its physical residue vector is $z(h)_j=\langle Ch,g_j\rangle$.
Theorem 74.1 gives
$e(h)\ge z(h)^TK^{-1}z(h)$, with a smooth real supported attaining
source for every $z\in\mathbb R^m$.

Define the reciprocal finite-dimensional Gaussian calibration
experiment as follows. An unknown coefficient vector $\theta\in
\mathbb R^m$ determines the mean-zero physical second factor
$g_\theta=\sum_j\theta_jg_j$. Its centered mixed bilinear datum
against $h$ is exactly $\langle Ch,g_\theta\rangle=z(h)^T\theta$.
The experiment supplies one noisy residue scalar
$Y_i=z(h_i)^T\theta+\sigma\xi_i$, $\xi_i$ independent standard
real Gaussian, $\sigma>0$. It is the reciprocal linear experiment
for the ground residue channel. In the original raw detuned
Calderon experiment the finite-$t$ remainder in (77.1) is present;
the present theorem concerns the reciprocal residue model specified
here. The calibration coefficient vector parametrizes a linear
response and is not required to have unit norm. The individual basis
functions $g_j$ remain physical unit factors.

A measurable parameter-independent policy may select interventions
using all past returns and a private random seed independent of
$\theta,\xi$. It stops by a fixed
finite query bound, at least $m$, and has a pathwise energy budget
$\sum_i e(h_i)\le E$ with $E>0$. The unknown coefficient is fixed
before the seed. For any transcript let

$$
J=\sigma^{-2}\sum_i z(h_i)z(h_i)^T .
$$

This is the accumulated conditional Gaussian information matrix.
It is an ordinary Fisher information matrix for a fixed design.
An adaptive experiment's unconditional Fisher is the corresponding
expectation when differentiation is justified.

**Theorem 84.1 (Information-energy characterization).** Every realized $J$ is positive semidefinite and
obeys $\operatorname{tr}(K^{-1}J)\le E/\sigma^2$. Conversely,
every positive semidefinite $J$ satisfying that inequality has a
nonadaptive realization with at most $m$ smooth physical sources
and total energy $\sigma^2\operatorname{tr}(K^{-1}J)$.

Proof. Sum the individual source-energy inequalities. Conversely,
factor the matrix $\sigma^2 J$ as a sum of at most $m$ rank-one
matrices $z_i z_i^T$ using the real spectral decomposition.
Each $z_i$ has an attaining smooth source from Theorem 74.1
with exactly zero low moments and energy $z_i^TK^{-1}z_i$.
Summing proves the claim.

**Theorem 84.2 (Optimal information and trace inverse).** The optimal worst-direction information is

$$
\sup \lambda_{\min}(J)=\frac{E}{\sigma^2\operatorname{tr}K^{-1}},
$$

attained by the deterministic isotropic information matrix
$J=(E/(\sigma^2\operatorname{tr}K^{-1}))I_m$.
The same bound applies pathwise to adaptive realized information,
and to any expected matrix as it satisfies the identical trace
bound.

The optimal trace inverse information over positive definite
realizable matrices is

$$
\inf \operatorname{tr}J^{-1}
=\frac{\sigma^2}{E}(\operatorname{tr}K^{-1/2})^2.
$$

It is attained by
$J=(E/(\sigma^2\operatorname{tr}K^{-1/2}))K^{1/2}$.

Proof. Since $J\ge\lambda_{\min}(J)I$, the cost constraint
gives the first inequality and the displayed feasible choice
attains it. For the second, Hilbert–Schmidt Cauchy–Schwarz gives

$$
(\operatorname{tr}K^{-1/2})^2
\le (\operatorname{tr}J^{-1})\operatorname{tr}(K^{-1}J).
$$

Apply it to the matrices $J^{-1/2}$ and $J^{1/2}K^{-1/2}$;
their Hilbert–Schmidt product is $\operatorname{tr}K^{-1/2}$.
The specified positive definite $J$ yields equality and full
budget.

## 85. Exact adaptive reciprocal risk

**Theorem 85.1 (Unbounded coefficient class).** For loss $\|\widehat\theta-\theta\|^2$, the exact
minimax risk over all adaptive policies with the declared pathwise
energy and query bounds, and all estimators, is

$$
\inf_{\text{policies},\,\widehat\theta}\,
\sup_{\theta\in\mathbb R^m}
\mathbf E_\theta\|\widehat\theta-\theta\|^2
=\frac{\sigma^2}{E}(\operatorname{tr}K^{-1/2})^2 .
$$

The attaining policy uses the fixed information-optimal design
of Theorem 84.2, with its smooth physical sources from Theorem 84.1,
and ordinary least squares. Its Gaussian error covariance is
$J^{-1}$ independently of $\theta$.

Proof of the adaptive lower bound. Fix a policy and put the proper
prior $\theta\sim N(0,\tau^2 I_m)$ independent of the seed and noises.
Condition on the seed and full observed transcript, including the
stopping time. Given the seed and the observations up to each time,
the next chosen source and its row are fixed. The likelihood for
the realized transcript is the product of Gaussian conditional
densities. The stopping/choice indicators, if written explicitly,
are constant as functions of theta at the realized transcript.
Thus completion of the quadratic gives the exact conditional
posterior covariance

$$
V=(\tau^{-2}I_m+J)^{-1}.
$$

The posterior mean minimizes conditional squared risk, so every
estimator's Bayes risk is at least $\mathbf E\operatorname{tr}V$.
For every realization, applying the Cauchy–Schwarz inequality of
Theorem 84.2 to the positive definite $\tau^{-2}I_m+J$ gives

$$
\operatorname{tr}V
\ge
\frac{(\operatorname{tr}K^{-1/2})^2}
{\tau^{-2}\operatorname{tr}K^{-1}+E/\sigma^2}.
$$

The worst-case risk dominates the Bayes risk for every proper
prior, with the prior chosen before the private seed. Taking
$\tau\to\infty$ proves the exact lower bound uniformly over policies.
The fixed attaining design also proves that adaptation cannot
improve the unbounded-coefficient minimax value.

**Corollary 85.2 (Physical analytic degeneration).** If the probes
belong to the fixed-window smooth subspace $G_k$ proved in
§80, then $K\le C^2e^{-2ck}I_m$ and

$$
\sup\lambda_{\min}(J)\le
\frac{EC^2 e^{-2ck}}{\sigma^2 m},\qquad
\inf_{\mathrm{policy},\,\widehat\theta}\sup_\theta
\mathbf E_\theta\|\widehat\theta-\theta\|^2
\ge\frac{\sigma^2m^2 e^{2ck}}{EC^2}.
$$

For $m$ proportional to $k^d$ the quadratic dimension penalty
and exponential physical energy penalty both persist with all
basis probes smooth in one fixed strict measurement support.
This is the exact statistical design consequence of the physical
synthesis Gram. Section 87 treats a fixed-source finite-detuning model.

**Theorem 85.3 (Bounded calibration class, matching spectral rate).**
For parameters restricted by $\|\theta\|\le R$, let $\mathcal R_R$
denote the same optimal adaptive squared risk, and put
$S=\operatorname{tr}K^{-1/2}$. For every $R>0$,

$$
\frac1{16}\min\{R^2,\sigma^2 S^2/E\}
\le\mathcal R_R
\le\min\{R^2,\sigma^2 S^2/E\}.
$$

The upper bound is the smaller of the zero estimator and the fixed
attaining least-squares design above. For the lower bound, rotate
coordinates by a real orthogonal diagonalization of $K$, with
eigenvalues $\lambda_j>0$. This merely changes the physical
orthonormal basis of the same finite measurement span. Take

$$
r^2=\min\{R^2,\sigma^2S^2/(4E)\},\qquad
v_j=r^2\lambda_j^{-1/2}/S .
$$

Use the uniform prior on the $2^m$ vectors with
$\theta_j=\epsilon_j\sqrt{v_j}$, $\epsilon_j\in\{-1,1\}$ independent
uniform signs, drawn before the policy's private seed. Each vector
has squared norm $r^2$. Write $\theta^{(j)}$ for the parameter
with only bit $j$ flipped, and let $P_\theta$ be the transcript law
including the independent seed. Pad after stopping with zero rows
if desired to obtain the fixed query horizon.

For a fixed $\theta$, conditional Gaussian relative entropies and
the chain rule give the equality

$$
D(P_\theta\Vert P_{\theta^{(j)}})
 =2v_j\,\mathbf E_\theta J_{jj}.
$$

Indeed, at a fixed observed history and seed both likelihoods use
the same chosen row. Their conditional means differ by
$2\sqrt{v_j}$ times that row's $j$-th coordinate, with the same
Gaussian variance. The sum yields the identity, including any
padded zero rows. Let $\overline J_j$ be the prior average of
$\mathbf E_\theta J_{jj}$. For each matched pair, apply Pinsker in both directions. Then
$$
\operatorname{TV}(P_\theta,P_{\theta^{(j)}})
\le\sqrt{\frac{v_j}{2}
   (\mathbf E_\theta J_{jj}+\mathbf E_{\theta^{(j)}}J_{jj})}.
$$

Convexity of total variation under mixtures followed by Jensen's
inequality over one representative of each matched pair bounds
the total variation of the two mixture transcript laws for bit
$j$ by $\sqrt{v_j\overline J_j}$. The symmetrized expectation
averages each sign vector exactly once.

The two-point testing bound then implies that the prior average
probability of incorrect sign for any estimate of coordinate
$j$ is at least $(1-\sqrt{v_j\overline J_j})/2$, with any fixed
convention at zero. An incorrect sign forces the squared error
in that coordinate to be at least $v_j$. Hence the Bayes squared
risk is bounded below by

$$
\frac12\left[r^2-\sum_j v_j^{3/2}\sqrt{\overline J_j}\right].
$$

The pathwise information-energy inequality implies
$\sum_j\overline J_j/\lambda_j\le E/\sigma^2$. Consequently,

$$
\begin{aligned}
\sum_j v_j^{3/2}\sqrt{\overline J_j}
&\le
\left(\sum_j \lambda_j v_j^3\right)^{1/2}
\left(\sum_j\overline J_j/\lambda_j\right)^{1/2}\\
&\le
\frac{r^3}{S}\frac{\sqrt E}{\sigma}
\le \frac{r^2}{2}.
\end{aligned}
$$

Here $\sum_j \lambda_j v_j^3=r^6/S^2$ by the chosen amplitudes.
Thus the Bayes risk is at least $r^2/4$, which is at least
$\frac1{16}\min\{R^2,\sigma^2 S^2/E\}$. The bound is uniform over
the causal policy and the prior is entirely supported in the
declared ball. In particular for the actual analytic probe
spaces of the preceding result, the bounded-class risk is at least

$$
\frac1{16}\min\{R^2,\sigma^2 C^{-2}m^2e^{2ck}/E\}.
$$

This retains the fixed-before-seed alternatives and matches
the exact full Schur spectral rate up to an absolute factor
even when its eigenvalues have disparate sizes.

The query threshold for the unbounded parameter space is exact.
If at most $n<m$ scalar queries are permitted, the realized
$J$ has rank at most $n$. The Gaussian posterior covariance in
Theorem 85.1 then has at least $m-n$ eigenvalues equal to $\tau^2$.
Letting $\tau\to\infty$ shows that the unbounded-coefficient
minimax risk is infinite under every adaptive policy, even
before applying the weighted energy constraint. The attaining
design above uses exactly $m$ nonzero smooth source rows.

## 86. Exact fixed-query source inverse risk on physical Schur eigenmodes

The reciprocal calibration experiment in §§84–85 varies a source
intervention. The following consequence uses the original fixed
unknown source and arbitrary centered cap test factors.

Keep the physical notation of §§70–78 and the full projected row
map $T_L:Y\to H_w$. Fix $L\ge0$ and any finite orthonormal
eigenvectors $g_1,\ldots,g_m\in Y$ of $K_L=T_L^*T_L$, their
positive eigenvalues being $\lambda_1,\ldots,\lambda_m$ (repeated
eigenvalues are allowed). Put $D=\operatorname{diag}(\lambda_j)$.
These are actual cap factors, analytic on a neighborhood of the
measurement cap up to its boundary by the separated-collar
argument for $T_L^*$, since $K_Lg_j=\lambda_jg_j$.

The unknown source family is

$$
f_j=\lambda_j^{-1/2}T_Lg_j,\qquad
h_\theta=w\sum_{j=1}^m\theta_jf_j,\qquad \theta\in\mathbb R^m.
$$

Each $f_j$ lies in the projected harmonic complement and is analytic
near the window. The family is orthonormal in $H_w$ because
$\langle T_Lg_i,T_Lg_j\rangle_w=\lambda_j\delta_{ij}$.
Hence every $h_\theta$ is a real smooth source supported in the
fixed strict source window, has all source harmonic moments
through $L$ zero, and satisfies

$$
\int_{w>0}\frac{|h_\theta|^2}{w}\,dS=\|\theta\|^2,
\qquad Ch_\theta=\sum_j\sqrt{\lambda_j}\theta_jg_j.
$$

Indeed the second identity is $T_L^*f_j=\sqrt{\lambda_j}g_j$,
using the actual cap adjoint formula for projected rows.
For arbitrary real unit $g\in Y$ the centered mixed-residue
measurement with original first factor $f_D$ is a scalar
$\langle Ch_\theta,g\rangle+\sigma\xi$ in the Gaussian residue
experiment. Its row relative to $\theta$ is $z=D^{1/2}a$,
where $a_j=\langle g,g_j\rangle_Y$ and $\|a\|\le1$.
All rows with $\|a\|=1$ are attainable by the actual product
$f_D\otimes\sum_j a_jg_j$ of unit factors. Factors outside the
finite span provide no additional mean dependence because the
entire centered data lie in the span.

Let a measurable parameter-independent sequential policy use at most
$N$ such readings (the query count in §§86–87),
with independent Gaussian noises and private seed independent
of the unknown source. Use expected squared source energy
distance as loss. Orthogonal projection of an estimator's
weighted density onto $\operatorname{span}(f_j)$ gives the
coefficient estimate and can only decrease loss. Consequently
minimax source risk equals minimax coefficient risk.
The following formulas are for this exact centered-residue
experiment. Finite detuning requires the physical raw error
and noise scaling of §77.

**Theorem 86.1.** For $N\ge m$, unconstrained $\theta\in\mathbb R^m$,
the exact adaptive minimax squared source energy risk is

$$
\mathcal R_N=\frac{\sigma^2}{N}
  \left(\sum_{j=1}^m\lambda_j^{-1/2}\right)^2.
$$

For $\|\theta\|\le R$, $R>0$, the optimal risk satisfies

$$
\frac1{16}\min\{R^2,\mathcal R_N\}
\le \mathcal R_{N,R}\le\min\{R^2,\mathcal R_N\}.
$$

For $N<m$ the unbounded-coefficient risk is infinite.

Proof. The realized conditional information matrix
$J=\sigma^{-2}\sum_i z_i z_i^T$ satisfies the same pathwise
trace bound as in §85, with Gram matrix $D$
and budget $N$:

$$
\operatorname{tr}(D^{-1}J)
=\sigma^{-2}\sum_i\|a_i\|^2\le N/\sigma^2 .
$$

The Gaussian posterior proof and bounded anisotropic sign-prior
proof there apply to the full history because the row is the
same function of the seed and previous observations at each
parameter. Their lower bounds use only this pathwise trace
constraint. Below $m$ the rank bound on $J$ gives the infinite
unbounded minimax risk.

For the exact upper bound when $N\ge m$ we show that
$J_*=(N/(\sigma^2\operatorname{tr}D^{-1/2}))D^{1/2}$
is attained using exactly $N$ unit physical probes, rather
than a fractional allocation of repeated coordinate queries.
Put $Q=\sigma^2D^{-1/2}J_*D^{-1/2}$, which is positive
semidefinite of trace $N$. Any $m$-dimensional real
positive semidefinite $Q$ of trace $N$ has a decomposition
$Q=\sum_{i=1}^N a_i a_i^T$ with $\|a_i\|=1$ when $N\ge m$.
To see this, diagonalize $Q$ with eigenvalues $\mu_j$.
Let $A$ be an $m\times N$ matrix with $AA^T=Q$ and with
$A^TA$ having the $\mu_j$ and $N-m$ zero eigenvalues,
obtained by the rectangular spectral square root.
A real symmetric $N\times N$ matrix of trace $N$ has an
orthonormal basis of vectors each with quadratic form one.
Indeed its extreme eigenvalues bracket one and continuity
along a two-dimensional great circle gives such a unit vector
(the scalar case is immediate). The compression to its
orthogonal complement has trace $N-1$, and induction completes
the basis. Multiplying $A$ by the orthogonal matrix whose
columns are this basis for $A^TA$ yields columns $a_i$ of norm
one with unchanged $AA^T=Q$.

For these actual probes the deterministic information is exactly
$J_*$, and ordinary least squares achieves
$\operatorname{tr}J_*^{-1}=\mathcal R_N$ at every source.
Zero estimation provides the other bounded-ball upper.

**Corollary 86.2.** Select the eigenvectors with indices from
$m$ through $2m-1$ in the decreasing eigenvalue sequence of
the full $K_L$. The analytic Schur spectrum theorem of
§82 gives $\lambda_j\le Ce^{-c m^{1/d}}$
on this chosen finite physical subspace. Consequently every
adaptive policy using at most $N$ allowed centered product
readings, with $N\ge m$, incurs bounded-ball risk at least

$$
\frac{1}{16}\min\{R^2,\,C^{-1}\sigma^2
m^2 e^{c m^{1/d}}/N\}.
$$

The entire source family consists of smooth, mean-zero, fixed
window sources, its radius is the weighted source energy
norm, and the alternative law is chosen before the policy's
private seed. Each finite-dimensional family also has a finite
Sobolev embedding constant
$B_{r,L,G}=\sup_{\|\theta\|=1}\|h_\theta\|_{H^r(\Sigma)}$.
Thus the original physical smooth Sobolev radius-$M$ class
contains this family with $R=M/B_{r,L,G}$, with the same
energy-distance risk lower on that subfamily. No uniform bound
on $B_{r,L,G}$ as the eigenmode block moves to high index is
claimed. The matching logarithmic inverse upper remains open. Section 87
handles the actual raw risk on each fixed finite-dimensional family.

## 87. Exact finite-detuning variant of the same finite source family

Work at a fixed admissible nonzero detuning $t$ in the original
isolated ground interval. For the original normalized raw product
returns in (77.1), write $\sigma_{\rm raw}>0$ for the native raw
noise standard deviation. For a real unit centered cap factor $g$,
the rescaled observation is

$$
\frac{t Z_t(g)}{\gamma(\Lambda+t)}
=\langle C h_\theta,g\rangle+e_t(h_\theta,g)
 +\frac{t\sigma_{\rm raw}}{\gamma(\Lambda+t)}\xi .
$$

At fixed $t$ the deterministic remainder is a real bounded
bilinear form in the original source and second factor: the
deterministic raw linearized measurement is linear in both of
them and so is the centered residue. The uniform remainder
bound of (77.1), extended by homogeneity in $g$, gives a
bounded real linear map $M_t:\mathbb R^m\to Y$ with

$$
\langle M_t\theta,g\rangle
=\langle Ch_\theta,g\rangle+e_t(h_\theta,g),
\qquad \|M_t-M_0\|\le C_0|t|,
$$

where $M_0\theta=\sum_j\sqrt{\lambda_j}\theta_jg_j$.
The operator bound follows by duality from
$\|h_\theta\|_2\le \|w\|_\infty^{1/2}\|\theta\|$.
It is uniform over the choice of the finite eigenfamily and
$L$ for the fixed physical instance and window.

Set $D_t=M_t^*M_t$ on $\mathbb R^m$ and
$\sigma_t=|t|\sigma_{\rm raw}/|\gamma(\Lambda+t)|$.
The original detuned experiment is equivalent, by the known
scalar rescaling, to Gaussian rows $\langle M_t\theta,g_i\rangle$
with independent standard deviation $\sigma_t$.
For every sufficiently small nonzero $t$ satisfying

$$
C_0|t|<\min_j\sqrt{\lambda_j},
$$

$D_t$ is positive definite. More generally the following holds
at every fixed admissible $t$ for which $D_t>0$.

**Theorem 87.1.** For $N\ge m$, the minimax expected squared weighted
source energy risk over this entire physical eigenmode source
family, in the original raw fixed-detuning experiment with
arbitrary sequential real unit mean-zero second factors and
the fixed first factor $f_D$, is

$$
\mathcal R_N(t)=\frac{\sigma_t^2}{N}
       \left(\operatorname{tr}D_t^{-1/2}\right)^2 .
$$

The bounded coefficient radius-$R$ risk obeys the same constants
$\frac1{16}\min\{R^2,\mathcal R_N(t)\}$ and
$\min\{R^2,\mathcal R_N(t)\}$ from the earlier theorem.

Proof. The map $M_tD_t^{-1/2}$ is an isometry of $\mathbb R^m$
into the actual centered cap Hilbert space $Y$.
For any unit $g\in Y$, its row $z=M_t^*g$ satisfies
$z^TD_t^{-1}z\le1$ by this isometry's adjoint contraction.
Conversely every row $D_t^{1/2}a$ with $\|a\|=1$ is attained
by the real unit physical second factor $g=M_tD_t^{-1/2}a$.
The trace-information bound, arbitrary adaptive Gaussian-prior
lower, anisotropic bounded-prior lower, and unit-frame attaining
design thus apply with $D_t$ and $\sigma_t$.
No additional measurement or extracted Laurent coefficient
is assumed.

Let $s_j$ denote the singular values of $M_0$ and $s_j(t)$
those of $M_t$, both in decreasing order. The variational
characterization gives $|s_j(t)-s_j|\le C_0|t|$.
If $C_0|t|\le a\min_j s_j$ for any fixed $0<a<1$, this yields
the fully quantitative comparison

$$
\frac{\sigma_t^2}{N(1+a)^2}\!
   \left(\sum_j\lambda_j^{-1/2}\right)^2
\le\mathcal R_N(t)\le
\frac{\sigma_t^2}{N(1-a)^2}\!
   \left(\sum_j\lambda_j^{-1/2}\right)^2 .
$$

All raw noise here remains the physical absolute raw standard
deviation $\sigma_{\rm raw}$; the only scaling is the known
detuning rescaling. This theorem treats each fixed finite
physical source family and its actual finite-detuning readout
Gram. It leaves uniform detuning sufficiency on the full
Sobolev truth class and the exponent-$r$ inverse upper open.

## 88. Proof provenance and physical scope

This append continues Theory #548 at revision
`3cb7667dd6a6abeedd696c18bfe6768bebb8d68d`.
The source proofs are `../calderon-design/proof.txt`
(SHA256 `a7637c087943aefd7fc4ca16f85a6d6f3be917c943198381f295884ffc118b0d`) and
`../calderon-design/source-experiment.txt`
(SHA256 `d77826d7e973a74b90f43a5271bbca6f08cb317238b0b64ab2d0e66f2b0bc59a`), dated 2026-12-06.

The reciprocal Gaussian results were independently reviewed through
the Pro broker (task `d4532a76-036a-4da7-9ad4-4d926d9e9e82`, observed
`gpt_6_pro`, effort `pro`, terminal `stop`). The review verified
the conditional posterior, trace geometry and anisotropic prior,
and asked for explicit symmetrization of the two directed
relative entropies in the finite-prior proof. The corrected proof
above implements this suggestion. The later query-rank observation
is a direct consequence of the same posterior formula.
The initial reviewed proof bytes have SHA256 `19fc650467fa0a760e589c20c125be49fb12be8de82a53c8d900a22e2333a93a`.
The second Pro review (task `0040f42d-5e00-4599-8d44-9171e42b5985`, observed
`gpt_6_pro`, effort `pro`, terminal `stop`) verified the fixed
source synthesis, exact integer unit-frame allocation, arbitrary
predictable centered cap probes, and actual linearized detuning
Gram and noise rescaling. The physical dependencies were checked
against §§71,74–77 and the independently reviewed §§79–83.

The new statistical results concern the exact centered mixed
linear Gaussian channel on finite physical subfamilies, including
its fixed actual nonzero detuning for the linearized raw model
with the fixed first factor. The original source support,
physical weighted cost, absolute raw noise and seed-independent
parameter class persist. The Sobolev embedding constant for
each finite source family is allowed to depend on that family.
Uniform moving-family Sobolev conditioning, the full inverse-log
upper, uniform sufficient detuning and nonlinear DKN Q5(1)
remain open. Proofs are mathematical prose. Their formal
declarations are queued for kernel verification.

## 追加锚（本行以下为增补区）
