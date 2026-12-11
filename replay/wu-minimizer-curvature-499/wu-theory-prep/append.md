
## 499. Native minimizer stationarity and curvature, with a faithful two-CAR exclusion

This append continues §498 at Theory revision
[`88a0f6fefcc0336b510499074308610a5435762b`][wu499-pin]. It renders the
supplied December 11 `wu-minimal-sign/proof.txt`, Theorems 1–3, together
with the limited independent approval in `wu-curvature-audit/audit.txt`.
Theorem 499.1 is the native spectral second-variation formula; Theorem
499.2 transfers the exact global minimum to faithful full-matrix
stationary points with nonnegative constrained Hessian; Theorem 499.3
excludes a specified faithful two-CAR region by an explicit negative
second variation. Existing text and claims, including §498, are not
revised. Global sign and equality remain outstanding.

### 499.A. Original quantifiers, physical normalization and inherited credit

Jinsong Wu's [arXiv:2610.33686v1, Conjecture 3.14][wu499-wu] concerns a
$q$-Araki–Woods Ornstein–Uhlenbeck semigroup with $\|A\|<\infty$ and asserts,
for every $1<p\le r<\infty$, the sharp equivalence

$$
\|\Phi_t\|_{p\to r}\le1
\quad\Longleftrightarrow\quad
e^{-2t}\le\frac{B_p(\beta)}{B_r(\beta)}.
$$

Remark 3.15 proposes the sufficient inequality (3.54), with coefficient
(3.55), for every finite signed-spin system, every choice of commutation
signs, every real $s>1$, and every positive invertible input with
$1\le\mu_j^4\le e^\beta$. Wu already establishes the crossing range
$p\le2\le r$ and the tracial case. Those results and the original model
and conjecture retain Wu's credit. The statements below do not discharge
the remaining quantifiers of Remark 3.15 or Conjecture 3.14.

Use $m\ge1$, $d=2^m$, arbitrary
$\varepsilon_{ij}=\varepsilon_{ji}\in\{-1,1\}$ for $i\ne j$, and the full
finite-field range $0\le\beta_j\le\beta\le B<\infty$, with
$z_j=e^{\beta_j}=\mu_j^4$. Trace is ordinary trace and logarithms are
natural. On occupation coordinates put

$$
\begin{aligned}
e&=|0\rangle\langle1|,\qquad N=e^*e,\qquad Z=I-2N,\\
J_j&=\left(\prod_{i<j:\,\varepsilon_{ij}=-1}Z_i\right)e_j,
\qquad N_j=J_j^*J_j,\qquad Q_j=I-N_j,\\
D&=\bigotimes_{j=1}^m\frac{\operatorname{diag}(1,z_j)}{1+z_j},\\
\mathcal K_V(X)&=\tfrac12\{V^*V,X\}-V^*XV,\qquad
L=\sum_j\frac{2}{1+z_j}(\mathcal K_{J_j}+z_j\mathcal K_{J_j^*}).
\end{aligned}
\tag{499.1}
$$

This is the native degree generator in §498's forward gauge, with
rate-one coherence and rate-two population normalization. Wu's backward
Wick jumps $A_j=e_j\prod_{k>j:\,\varepsilon_{jk}=-1}Z_k$ are conjugate
to these jumps by

$$
C|x\rangle=(-1)^{\sum_{i<j:\,\varepsilon_{ij}=-1}x_ix_j}|x\rangle.
$$

Here $C=C^*=C^{-1}$ commutes with $D$. Simultaneously conjugating
$\rho$ and $X$ by $C$ transports every assertion to the original Wick
frame. No signed jump is replaced by an unsigned one at fixed input.

For every real $s>1$, write $s'=s/(s-1)$, $\theta=1/s$,
$K=s^2/(s-1)=ss'$, and set

$$
\begin{aligned}
G&=D^{1/(2s)},\quad M=GXG,\quad T=\operatorname{Tr}M^s,
\quad \rho=M^s/T,\\
\alpha=\alpha_s=A_s(\beta)
&=\frac{K\sinh(\beta/(2s))\sinh(\beta/(2s'))}
{\beta\sinh(\beta/2)},\qquad A_s(0)=\tfrac12,\\
E_s(X)&=\frac K4\operatorname{Tr}[M^{s-1}G L(X)G],\\
H_D(X)&=\operatorname{Tr}(M^s\log M^s)-T\log T
-\operatorname{Tr}(M^s\log D),\\
\Phi_s(\rho)&=\frac{E_s(X)-\alpha H_D(X)}{T}.
\end{aligned}
\tag{499.2}
$$

The two entropy subtractions and the factor $ss'/4$ are retained.
Every density is realized by $X=G^{-1}\rho^{1/s}G^{-1}$, with $T=1$;
faithful densities give actual positive invertible inputs. The functional
extends continuously to all densities, and $\Phi_s(D)=0$.

In any complex eigenframe $\rho=U\operatorname{diag}(p_i)U^*$, with
$\sum_i p_i=1$, use target index first and define

$$
\begin{aligned}
w^j_{il}&=|(U^*J_jU)_{il}|^2,\qquad
\gamma_j=\frac{K}{2(1+z_j)},\\
U_j&=\gamma_jz_j^{1-\theta},\quad V_j=\gamma_jz_j^\theta,
\quad q_j=\gamma_j(z_j-1)-\alpha\beta_j,\\
c&=\sum_j\gamma_jz_j-\alpha\sum_j\log(1+z_j),
\qquad S=-\sum_i p_i\log p_i,\\
R&=\sum_{j,i,l}
\left[U_jp_i^{1-\theta}p_l^\theta
+V_jp_i^\theta p_l^{1-\theta}+q_jp_l\right]w^j_{il},\\
\Phi_s&=c+\alpha S-R.
\end{aligned}
\tag{499.3}
$$

$U_j$ is a scalar; $U$ is the eigenframe. The exact reward identity and
nonnegativity of its coefficients are inherited from Lemma 498.1,
using the coefficient ordering of all-real Lemmas 3.1–3.2. In particular
the weights come from one common complex frame and the literal jumps;
they are never treated as independently attainable transition tables.
For clarity, the actual transformed generator for mode $j$ is

$$
\begin{aligned}
\mathcal B_j(M)
&=a_j\{N_j,M\}+b_j\{Q_j,M\}
-2a_jt_jJ_j^*MJ_j-2a_jt_j^{s-1}J_jMJ_j^*,\\
a_j&=(1+z_j)^{-1},\quad b_j=z_j/(1+z_j),\quad t_j=z_j^\theta.
\end{aligned}
$$

Indeed $GJ_jG^{-1}=t_j^{-1/2}J_j$. Contracting
$(K/4)\operatorname{Tr}M^{s-1}\mathcal B_j(M)$ gives the directed cell
$\gamma_j[z_jp_i+p_l-z_j^{1-\theta}p_i^{1-\theta}p_l^\theta
-z_j^\theta p_i^\theta p_l^{1-\theta}]w^j_{il}$.
The row and column sums of $w^j$ are respectively the empty occupation
of label $i$ and occupied occupation of label $l$. Combining them with
$\log D=\sum_j[\beta_jN_j-\log(1+z_j)I]$ proves (499.3).

Theorem 498.2 supplies existence, faithfulness and the quantitative
spectral floor for every global minimizer, without assuming its sign.
Its paired derivative/Markov argument and whole-kernel descent are prior
results, not contributions of this append. All-real (15.2) and
III.Theorem 80.2 supply native signed-Wick identification; IX.Theorem
474.4 supplies the same-jump tracial gap. The local Gibbs theorem
(all-real Theorem 15.1) is not used as a global theorem. Equal-actual-odds
two-CAR cubic Theorem 33.1 retains its existing positivity scope, which
does not include the unequal fields and entire real interval below.
The §497 obstruction to lossless cubic transport and the IX.§475
obstruction to unrestricted conditional induction remain in force.

### 499.B. All eigenlabel variations and the exact global-minimum reduction

**Theorem 499.1 (native entropy–spectral-cut curvature filter).**
For every system in (499.1), every real $s>1$, every faithful complex
density, every complex eigenframe, and every real vector $f$ satisfying
$\sum_i p_if_i=0$, the trace-one affine density path

$$
\rho(t)=U\operatorname{diag}(p_i(1+tf_i))U^*
$$

is positive for sufficiently small $|t|$, and

$$
\begin{aligned}
\left.\frac{d^2}{dt^2}\Phi_s(\rho(t))\right|_{t=0}
&=\sum_{j,i,l}c^j_{il}(f_i-f_l)^2-\alpha\sum_i p_if_i^2,\\
c^j_{il}
&=\frac{z_j^{1-\theta}p_i^{1-\theta}p_l^\theta
+z_j^\theta p_i^\theta p_l^{1-\theta}}{2(1+z_j)}w^j_{il}.
\end{aligned}
\tag{499.4}
$$

Every faithful local minimum must have this form nonnegative for all
such $f$ and all eigenframes. Equivalently, for each frame,

$$
\begin{aligned}
C_{il}&=\sum_j(c^j_{il}+c^j_{li})\ (i\ne l),\quad C_{ii}=0,\\
\mathsf H&=\operatorname{diag}(C\mathbf1)-C
-\alpha[\operatorname{diag}(p)-pp^\top]\succeq0,
\qquad \mathsf H\mathbf1=0.
\end{aligned}
$$

For every spectral subset $A$, writing $a=\sum_{i\in A}p_i$, a local
minimum therefore satisfies the cut inequality

$$
\sum_{j,\,i\in A,\,l\notin A}(c^j_{il}+c^j_{li})
\ge\alpha a(1-a).
\tag{499.5}
$$

Loops, all eigenlabel directions, either orientation, and repeated
eigenvalues are included; within any repeated eigenspace the frame can
be chosen arbitrarily.

Proof. For positive $u,v$ and $0<\tau<1$, direct differentiation gives

$$
\left.\frac{d^2}{dt^2}
[(u(1+tf))^{1-\tau}(v(1+tg))^\tau]\right|_{t=0}
=-\tau(1-\tau)u^{1-\tau}v^\tau(f-g)^2.
$$

The constant and $q_jp_l$ terms have zero second derivative. The entropy
term contributes $-\alpha\sum_i p_if_i^2$. Since
$K\theta(1-\theta)=1$, (499.3) gives (499.4), with no extra factor of
two or change of clock. No eigenvector differentiation is involved.
Subtracting the $p$-mean from any $f$ leaves the energy form invariant
and makes its entropy part
$f^\top[\operatorname{diag}(p)-pp^\top]f$. Symmetrizing the directed
coefficients gives $\mathsf H$, and $f=\mathbf1_A-a\mathbf1$ gives
(499.5). A local minimum on a two-sided admissible affine path has
nonnegative second derivative. At a tie, a fixed frame still defines
such a path. Loops contribute zero because $f_i-f_i=0$. $\square$

Cut tests are necessary subtests of spectral Hessian positivity.
Spectral positivity is itself a necessary subtest of the full matrix
Hessian condition; neither implication is reversed here.

**Theorem 499.2 (stationarity/curvature reduction of the exact global minimum).**
Fix any original finite system and any closed exponent band
$1<a\le s\le b<\infty$, with $0\le\beta_j\le\beta\le B<\infty$.
Use exactly the floor of Theorem 498.2:

$$
\begin{aligned}
K_*&=\max\{a^2/(a-1),b^2/(b-1)\},\qquad g_*=(\cosh(B/2))^{-1},\\
M_*&=m[K_*(1+\tanh(B/2))/4+\tanh(B/2)]+\tfrac12\log d,\\
t_*&=\lceil2m\log(2d)\rceil,\qquad A_*=2t_*,\\
B_0&=1+\frac{M_*+1}{2mg_*},\qquad
E=2A_*\log(2eA_*B_0),\qquad q=e^{-E}.
\end{aligned}
\tag{499.6}
$$

Here $e$ inside the logarithm is Euler's number. Put

$$
\mathcal C_q=\{\rho\succeq0:\operatorname{Tr}\rho=1,\
\lambda_{\min}(\rho)/\lambda_{\max}(\rho)\ge q\}.
$$

Define $\mathcal K_q\subseteq\mathcal C_q$ by the two full constrained
conditions

$$
\begin{gathered}
D\Phi_s(\rho)[H]=0
\quad\text{for every }H=H^*,\ \operatorname{Tr}H=0,\\
D^2\Phi_s(\rho)[H,H]\ge0
\quad\text{for every }H=H^*,\ \operatorname{Tr}H=0.
\end{gathered}
\tag{499.7}
$$

Then $\mathcal K_q$ is nonempty and compact, and exactly

$$
\min_{\rho\succeq0,\,\operatorname{Tr}\rho=1}\Phi_s(\rho)
=\min_{\rho\in\mathcal K_q}\Phi_s(\rho).
\tag{499.8}
$$

Every member satisfies (499.4)–(499.5) in every eigenframe. Global
nonnegativity is equivalent to nonnegativity on $\mathcal K_q$.
If the latter has equality only at $D$, the same holds globally;
the only nonzero equality inputs are $X=cI$, $c>0$, and all nonzero
singular inputs have strictly positive deficit. These sign and equality
premises are conditional and are not established here.

Proof. By Theorem 498.2, every global minimum exists, is faithful, and
has the floor (499.6). It is an interior constrained critical point
with nonnegative full constrained Hessian. Thus every global minimizer
belongs to $\mathcal K_q$, proving nonemptiness and one inequality of
(499.8); the inclusion $\mathcal K_q\subseteq\{\text{all densities}\}$
proves the other. This does not assert that every member is a minimum.

On $\mathcal C_q$, $\rho\succeq(q/d)I$, so full first and second
derivatives are continuous. The scalar-gradient condition and full
Hessian positive semidefiniteness are closed conditions in a fixed real
basis of Hermitian trace-zero matrices. Hence $\mathcal K_q$ is compact,
including ties, without continuously choosing eigenframes. Restriction
to commuting variations gives Theorem 499.1 in every frame. Under
nonnegativity, any zero is a global minimum and hence belongs to
$\mathcal K_q$; inherited whole-kernel descent excludes singular zeros.
$\rho=D$ corresponds to $X=I$ at $T=1$ and to its positive scalar ray
under homogeneous rescaling. The zero input is a separate trivial
homogeneous equality. $\square$

The first condition in (499.7) keeps all off-diagonal, including
imaginary, matrix variations. Explicitly, let
$\mathcal P_{r,\rho}(A)=D(\rho^r)[A]$ for $0<r<1$.
In a $\rho$-eigenframe it is the Schur multiplier

$$
\frac{p_i^r-p_l^r}{p_i-p_l},\qquad
\text{with tie limit }rp_i^{r-1}.
$$

It is self-adjoint for the real trace pairing. Put
$C_0=\sum_j\gamma_j(z_jQ_j+N_j)+\alpha\log D$. A representative
matrix gradient on the trace-one affine space is

$$
\begin{aligned}
\nabla\Phi_s={}&C_0-\alpha(\log\rho+I)\\
&-\sum_jU_j\bigl\{
\mathcal P_{1-\theta,\rho}(J_j\rho^\theta J_j^*)
+\mathcal P_{\theta,\rho}(J_j^*\rho^{1-\theta}J_j)\bigr\}\\
&-\sum_jV_j\bigl\{
\mathcal P_{\theta,\rho}(J_j\rho^{1-\theta}J_j^*)
+\mathcal P_{1-\theta,\rho}(J_j^*\rho^\theta J_j)\bigr\}.
\end{aligned}
\tag{499.9}
$$

The chain rule, cyclic trace and self-adjointness of $\mathcal P$ give
this formula directly; changing an ambient extension can add a scalar
multiple of $I$, immaterial to the condition
$\nabla\Phi_s=\lambda I$. The diagonal equation is §498's spectral
stationarity equation, while off-diagonal entries impose eigenframe
stationarity. Differentiating (499.9) computes the full Hessian.
Neither condition in (499.7) is replaced by a fixed-frame test.

### 499.C. A negative second variation at the actual unequal two-CAR fields

Use exactly two CAR modes in order $00,01,10,11$, warm coordinate first:

$$
\begin{gathered}
J_w=e\otimes I,\qquad J_c=Z\otimes e,\qquad
(\beta_w,\beta_c)=(3\log2,12\log2),\qquad\beta=12\log2,\\
(z_w,z_c)=(8,4096),\qquad
D=\operatorname{diag}(1,4096,8,32768)/36873,\\
P_0=I\otimes\frac{I+e+e^*}{2}.
\end{gathered}
\tag{499.10}
$$

The cold jump retains its minus sign on the warm-occupied block.
The backward Wick jumps $e\otimes Z,I\otimes e$ are transported to
(499.10) by $C=\operatorname{diag}(1,1,1,-1)$, which commutes with $D$.
These are physical fields, not auxiliary temperatures or root odds.

**Theorem 499.3 (faithful complex cold-coherence-cut exclusion).**
For every real $s\in[3,6]$, every faithful complex density $\rho$ with
$\lambda_{\min}(\rho)/\lambda_{\max}(\rho)\ge1/2$, and every rank-two
spectral projection $P$ of $\rho$ such that

$$
\|P-P_0\|_{\mathrm{HS}}\le\frac1{100},
\tag{499.11}
$$

put $a=\operatorname{Tr}(\rho P)$ and $H_\rho=\rho(P-aI)$. Then
$H_\rho=H_\rho^*$, $\operatorname{Tr}H_\rho=0$,
$[\rho,H_\rho]=0$, and the full native deficit has the strict second
variation

$$
\left.\frac{d^2}{dt^2}\Phi_s(\rho+tH_\rho)\right|_{t=0}
<-\frac1{400}.
\tag{499.12}
$$

Consequently no such density is a local or global minimum. No
stationarity assumption is needed. Repeated spectra are allowed: at
a tie, $P$ means any commuting rank-two projection satisfying (499.11),
including a subprojection within a repeated eigenspace. The endpoints
$s=3,6$, ratio $1/2$, and distance $1/100$ are included.

Proof. Choose any common complex eigenframe for $\rho$ and $P$ and
take $f=\mathbf1_A-a\mathbf1$ in (499.4). Put
$h_j(s)=(z_j^\theta+z_j^{1-\theta})/[2(1+z_j)]$. Both weighted
geometric means in $c^j_{il}$ are at most $p_{\max}$, so

$$
\sum_{j,i,l}c^j_{il}(f_i-f_l)^2
\le p_{\max}\sum_jh_j(s)\|[P,J_j]\|_{\mathrm{HS}}^2.
\tag{499.13}
$$

The identity
$\sum_{i,l}|(U^*JU)_{il}|^2(\mathbf1_A(i)-\mathbf1_A(l))^2
=\|[P,J]\|_{\mathrm{HS}}^2$ is exact in every complex frame.
Thus the bound uses physically attained weights.

There are four positive masses, each at least $p_{\max}/2$. Hence
$p_{\max}\le2/5$. Each side of a rank-two cut has mass at least $1/3$:
if $p_{\max}\ge1/3$, each side contains two masses at least
$p_{\max}/2$; if $p_{\max}\le1/3$, its complement has mass at most
$2p_{\max}\le2/3$. Therefore $a(1-a)\ge2/9$.

For $\theta\in[1/6,1/3]$, convexity and symmetry of
$z^\theta+z^{1-\theta}$ put its maximum at $\theta=1/6$ for $z>1$.
Consequently

$$
h_c(s)\le\frac{4+1024}{2\cdot4097}=\frac{514}{4097},
\qquad h_w(s)\le\frac12.
$$

Direct multiplication of the signed matrices gives
$[P_0,J_w]=0$ and $\|[P_0,J_c]\|_{\mathrm{HS}}=1$.
For $F=P-P_0$, $\|[F,J_j]\|_{\mathrm{HS}}\le2\|F\|_{\mathrm{HS}}$
because $\|J_j\|_{\mathrm{op}}=1$. Thus

$$
\|[P,J_w]\|_{\mathrm{HS}}\le\frac1{50},\qquad
\|[P,J_c]\|_{\mathrm{HS}}\le\frac{51}{50}.
$$

To bound $\alpha_s$ on the entire real interval, put $b_0=\beta/2$.
Then

$$
\alpha(\theta)=
\frac{[\sinh(b_0\theta)/\theta]
[\sinh(b_0(1-\theta))/(1-\theta)]}{\beta\sinh b_0}.
$$

For $g(u)=b_0\coth(b_0u)-1/u$,
$g'(u)=1/u^2-b_0^2/\sinh^2(b_0u)>0$. Hence
$\partial_\theta\log\alpha=g(\theta)-g(1-\theta)<0$ below $1/2$,
so $\alpha_s\ge\alpha_3$. At the exact cap in (499.10),

$$
\alpha_3=\frac{255}{1456\log2}>rac{1275}{5096}>\frac14,
$$

using $\log2<7/10$. Combining these estimates with (499.4) and
(499.13) gives

$$
\begin{aligned}
\Phi_s''
&\le\frac25\left[\frac{514}{4097}
\left(\frac{51}{50}\right)^2+\frac1{5000}\right]
-\alpha_s\frac29\\
&<-\frac{3541}{1084500}<-\frac1{400},\\
\frac1{18}-\frac25\left[\frac{514}{4097}
\left(\frac{51}{50}\right)^2+\frac1{5000}\right]
&=\frac{3541}{1084500},\qquad
\frac{3541}{1084500}-\frac1{400}=\frac{3319}{4338000}>0.
\end{aligned}
\tag{499.14}
$$

This proves the strict bound and excludes minima on the full stated
continuum, including all weak hypothesis boundaries. $\square$

No unaccounted equality can occur in (499.12). The mass-bound extremizers
are permutations of $(2/5,1/5,1/5,1/5)$ and, for cut variance, of
$(1/3,1/3,1/6,1/6)$ with the low or high pair in the cut; these do not
coincide. The cold coefficient maximum is at $s=6$, while the lower
bound for $\alpha_s$ occurs at $s=3$. The conservative strict margin
already suffices without simultaneous saturation. General nonconstant
zero directions of (499.4) are not classified: constant $f$ is the
unavoidable null direction, and an empty or full cut gives $0=0$.

### 499.D. Exact fixtures, replay and descent at the unchanged clock

The first-order fixed-frame equation used for §498's floor alone does
not imply the new cut condition. Let
$H_2=2^{-1/2}\begin{pmatrix}1&1\\1&-1\end{pmatrix}$ and
$U_0=H_2\otimes H_2$. At $\rho=I/4$ in this frame, every jump has
row and column squared norms $1/2$ and every diagonal occupation is
$1/2$. All mixed-reward partial derivatives and occupation contributions
are therefore constant across labels, giving the exact first-order
spectral equation for every $s>1$. The cold Hadamard-zero columns
give $P_0$, and Theorem 499.3 gives a negative Hessian direction on
$[3,6]$. This point fails full matrix stationarity (499.9); no
strictness relative to that full condition alone is claimed.

For completeness, its cold occupation coefficient at every $s>1$ is
strictly negative. With $z=4096$, $x=z^\theta$, $y=z^{1-\theta}$,
$A_\theta=1+\theta(z-1)$, $B_\theta=z-\theta(z-1)$, and
$\gamma=K/[2(1+z)]$, that coefficient is

$$
-\gamma(z-1)+(1-2\theta)\gamma(y-x)+\alpha\beta
=\gamma\frac{2z}{z-1}
\left(2-\frac{A_\theta}{x}-\frac{B_\theta}{y}\right)<0.
$$

Indeed $xy=z$ and
$A_\theta B_\theta=z+\theta(1-\theta)(z-1)^2>z$; AM–GM proves the
strict sign. Thus spectral stationarity has not been promoted to
matrix stationarity.

A genuinely complex, noncommuting, four-distinct-root fixture is

$$
\begin{aligned}
v&=\tfrac12(1,1,1,i)^\top,\qquad
\zeta=\frac{999999-2000i}{1000001},\\
V&=I+(\zeta-1)vv^*,\qquad U=VU_0,\\
T_0&=40^6+39^6+38^6+37^6=13191406554,\\
p&=(40^6,39^6,38^6,37^6)/T_0,\\
\rho&=U\operatorname{diag}(p)U^*,\qquad
P=U\operatorname{diag}(1,0,1,0)U^*.
\end{aligned}
\tag{499.15}
$$

$U_0$ has rational entries $\pm1/2$, and $|\zeta|=1$ makes $V,U$
exactly unitary. The masses are positive and distinct, with ratio
$(37/40)^6>1/2$. Since
$U_0\operatorname{diag}(1,0,1,0)U_0^*=P_0$,

$$
\|P-P_0\|_{\mathrm{HS}}^2
\le8|\zeta-1|^2=\frac{32}{1000001}<\frac1{10000}.
$$

Exact matrix calculation gives the sharper value $3/2000002$, a nonzero
imaginary entry of $\rho$, and $[\rho,D]\ne0$. Positivity and physical
attainability follow from the displayed diagonalization and Gibbs
congruence. For the band $[3,6]$, the inherited constants give
$E>\log2$, so $q<1/2$. Thus this fixture belongs to $\mathcal C_q$,
and an actual neighborhood, continuing the separated spectral cut,
has distinct complex roots and satisfies the strict hypotheses. The
excluded region is far from the Gibbs ratio $1/32768$. Some points may
already lie in earlier positivity sectors; no disjointness or new
all-state positivity assertion is made.

The unchanged author `replay.py` has 35 exact checks; the supplied
independent `independent_replay.py` has 57. The audit reran the author
code from a byte-identical copy and obtained exactly the saved JSON.
The independent calculation uses the literal signed generator and
Gibbs sandwich at $s=3$, where $G$ up to its cancelling scalar is
$\operatorname{diag}(1,4,\sqrt2,4\sqrt2)$, and compares (499.9)'s energy
gradient in all 15 trace-zero Hermitian directions, including all six
imaginary off-diagonal directions. Both calculations give the exact
fixture energy curvature and cut variance

$$
\frac{1770083648601058235871971}{216181202968709394674606952},
\qquad
\frac{10810485607133916320}{43503301718228538729},
$$

and, using $\alpha_3>1/4$, the strict upper bound for $\Phi_3''$

$$
-\frac{76906349705539904883756909393177113}
{1425867068846518682915991421993381704}<-\frac1{400}.
$$

The replay arithmetic is rational, Gaussian-rational and exact radical
algebra, with rational logarithm enclosures; no floating-point assertion
certifies these signs. For $y=(u-1)/(u+1)$, $u\ge1$, the enclosure used is

$$
L_n=2\sum_{k=0}^{n-1}\frac{y^{2k+1}}{2k+1}
\le\log u\le
L_n+\frac{2y^{2n+1}}{(2n+1)(1-y^2)}.
$$

At $u=2$, the author's $n=16$ enclosure is exactly

$$
\frac{10222343103897452720952704}{14747723702258348925112275}
\le\log2\le
\frac{122668117246769434822000523}{176972684427100187101347300}
<\frac7{10}.
$$

The finite checks support the analytic continuum proof; replay at
$s=3$ is not a replacement for that proof. To reproduce without changing
the preserved evidence, run byte-identical copies of `replay.py` and
`independent_replay.py` using `python3 -B` in a writable replay directory.
The independent script expects the preserved `wu-minimal-sign/proof.txt`
and `replay.py` in its sibling directory; retain that layout or provide
those exact bytes when replaying. The publication envelope records the
original paths, hashes, and the layout to preserve, including both
saved outputs. This rendering stage does not rerun or modify them.

Negative curvature does not assert a negative value of the deficit.
At the same fields, $s=3$, $\rho=I/4$, $P=P_0$, direct evaluation gives

$$
\begin{aligned}
E_3/T&=\frac38+\frac98\frac{3825}{4097},\\
H_D/T&=2\log3+\frac52\log2+\log(4097/4096),\\
\Phi_3''&=\frac{34}{4097}-\frac{\alpha_3}{4}<-\frac1{20},
\qquad \Phi_3>\frac{43}{100}>0.
\end{aligned}
$$

The independent replay certifies both strict inequalities by rational
logarithm enclosures. This is an actual positive native deficit with a
negative second variation, not a counterexample to (3.54).

There is nevertheless an exact descent transfer. For every state of
Theorem 499.3, $\rho(t)=\rho+t\rho(P-aI)$ has trace one and remains
positive for $|t|<1$, since its mass factors are $1+t(1-a)$ on $P$
and $1-ta$ on $I-P$. By (499.12) and Taylor's theorem, for sufficiently
small positive $t$,

$$
\frac{\Phi_s(\rho(t))+\Phi_s(\rho(-t))}{2}<\Phi_s(\rho).
$$

At least one endpoint descends; if the central value is negative, that
endpoint is also negative. Both endpoints are physically realized by
$X(t)=G^{-1}\rho(t)^{1/s}G^{-1}$ with the same fields, signs, exponent
and generator. This is an affine density path and generally a nonlinear
observable path. No uniform step size or invariance of the cut tube is
asserted, and the existence of a negative central value is not proved.

The original norm and clock remain exactly

$$
\begin{aligned}
N_s(X)&=\|D^{1/(2s)}XD^{1/(2s)}\|_s,\\
B_s(\beta)&=\frac{\sinh((1-1/s)\beta/2)}{\sinh(\beta/(2s))},
\quad B_s(0)=s-1,\\
\tau(s,r,\beta)&=\tfrac12\log[B_r(\beta)/B_s(\beta)],\\
\left.\frac{d}{d\eta}\log
N_{s+\eta}(e^{-\tau(s,s+\eta,\beta)L}X)\right|_{\eta=0}
&=-\frac{\Phi_s(\rho)}{s^2\alpha_s}.
\end{aligned}
\tag{499.16}
$$

The differential identity concerns the value of the deficit, not its
curvature. Nonnegativity on $\mathcal K_q$ for every intervening exponent
would, by (499.8), recover the all-state inequalities and the original
positive-input norm integration at this unchanged clock.

### 499.E. Reviewed bytes, attribution and the remaining global inequality

The supplied proof and independent audit used Theory revision
`18c7dafc4c75c5f2d8b3f353e89c9a69581ed6a5`. At the present source pin
`88a0f6fefcc0336b510499074308610a5435762b`, the four manuscripts used
there—continuation X, the all-real volume, the rank-two/unequal-temperature
volume, and continuation IX—are byte-identical to their reviewed source
receipts. In particular continuation X has SHA-256
`1c07e0794c2b0385c9d74ae01c97468ee5ca031c0017040df73d397408ba2ceb`.
The current source ID is
`wu-cubic-signed-cold-spectral-transfer-continuation-x`; its atomizer is
`generic-v1`. These facts identify this append's source, not an ingestion
or freezing receipt.

The exact reviewed proof SHA-256 is
`6a6f6257ee8e2d0ad68205248c77f44cb1e11cbc4c941adf9e6852ff189f8374`;
the audit's `candidate-proof.txt` has those same bytes. The reviewed
author replay SHA-256 is
`5059b1301ff77e2d7d166b9030f1e308188fbab91bd75784556bcab23502aa0b`,
also matching the audit copy. The independent audit SHA-256 is
`5954fa25938927ff4e564e06e262083268b77f25e0594b8531faf85efbedde02`.
Its verdict is “APPROVE within the explicitly limited scope of Theorems
1–3”; those are rendered here as Theorems 499.1–499.3. It is ordinary
independent analytic review, with no formal/kernel or official acceptance
claim. The new rendered bytes have not themselves received a further
independent review. The publication envelope retains the full evidence
manifest and original source receipts, without replacing their recorded
pin by the present one.

The author and auditor independently recorded the original
[Wu v1 HTML][wu499-wu] as 1000582 bytes, SHA-256
`c768edadc718c7dfeb924329388d0e4998c4abb45e113db4ca398b6ea13b1892`.
Their December 11 source check recorded only v1, submitted October 24,
2026; that is a dated source receipt, not a fresh literature check by
this rendering stage. No exhaustive literature-priority conclusion is
drawn from their local searches.

The supplied `wu-minimal-sign` author contributes the native curvature
formula, full-Hessian minimum reduction and quantified exclusion; the
separate `wu-curvature-audit` auditor supplies the analytic review and
independent exact replay. This Codex implementation renders those
approved statements using `theory-volume-template` and
`codex-theory-ingest`, preserving their scope and evidence, without
delegation or Pro consultation. The contribution is repo-derived;
second-order necessary conditions are standard optimization. The native
formula, explicit physical exclusion and its constants are the derived
content, with §498 retaining its prior faithful-floor/reward/clock
credit. Existing authorship, numbering, source license and receipts are
preserved; this append makes no new license grant for Wu's source.

The precise remaining obligation is

$$
\Phi_s(\rho)\ge0\qquad(\rho\in\mathcal K_q)
$$

for the unrestricted original finite systems, signs, real exponents
$s>1$, physical fields $0\le\beta_j\le\beta$ below each finite cap,
and complex densities outside already established positive sectors,
together with the scalar-only equality classification if sought.
At (499.10) and $s\in[3,6]$, Theorem 499.3 removes precisely the
ratio-$\ge1/2$ cold-coherence-cut tube (499.11) from possible minima.
States with smaller ratio, different cut orientation, or no such cut
remain. Even for two CAR modes this gives no complete global sign or
equality certificate. It proves neither a negative global minimum nor
unrestricted four-root positivity, nor Wu's global iff. Negative second
variation is the exclusion mechanism, not a determination of the sign
of the original deficit.

[wu499-pin]: https://github.com/the-omega-institute/trureturing-source-theories/blob/88a0f6fefcc0336b510499074308610a5435762b/docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_X.md
[wu499-wu]: https://arxiv.org/html/2610.33686v1

## 追加锚（本行以下为增补区）
