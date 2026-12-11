
## 23. Singular continuation of the positivity-face four-read solution

This append retains the experiment, literal graph, target and positive metric
lift of §§16–22, at $q=\sqrt3/1024$, $\epsilon_0=\rho=1/20$ and
$\epsilon_1=\epsilon=1/10000$. The known label below is **plus**; the
unknown-label problem retains both native nonnegative cones. Every mass
window is $[m_0(T),1]$, $0\le m_0(T)\le1$. A complete physical input and
one bounded Borel error curve are fixed before the independent private
seed; repeats return the same value. Write $X^*=\sqrt{14}X$ and multiply
risks by $\sqrt{14}$ when using starred units. All horizons are existential.

Use $a_1,a_3,r$ from (18.5) and its residual row, and put

$$
\begin{aligned}
B_0&=\frac{2009552547934699}{2009613929280000},&
b&=32a_3=\frac{104857600}{2093347843},\\
k_4&=-\frac{4456982046460854859959799}{17262452207687313653760000},&
K&=-a_3k_4=\frac{4456982046460854859959799}{11027928800614265764026777600}.
\end{aligned}
\tag{23.1}
$$

**Theorem 23.1 (Uniform vanishing-cubic continuation).** There are
$T_0,\eta_0>0$ such that, for $0<T<T_0$, $0<c=\delta/T^3\le1/10000$
and $\eta=T/c\le\eta_0$, four fixed contact ages attain

$$
R_N^+=R_\infty^+=R_N^?=R_\infty^?=r(T,c),\qquad N\ge4,
\qquad
\sqrt{14}\,r(T,c)=B_0+bc+KT+O(cT+T^2/c).
\tag{23.2}
$$

The constants and remainders are uniform in $c,m_0(T)$ in this region.
For $T^4\ll\delta\ll T^3$ the last remainder is $o(T)$. Moreover, for
either label convention,

$$
R_3-r(T,c)\ge\frac{262144}{52333696075\sqrt{14}}-C\sqrt T.
\tag{23.3}
$$

Thus four is the minimum hard cap attaining this exact value for all
sufficiently small $T$ in the displayed region.

Proof. Continue (18.4) to $c=0$; the three used spatial coordinates,
offset and quadratic margins remain strictly positive on
$[0,1/10000]$, and at $c'=1/5000$. Denote its $c=0$ signal by
$g_{\rm ref}$; its lower four jets vanish and $\ell_4(g_{\rm ref})=k_4$.
Let $A$ be (18.3), and $H_j$ its tangent signals with lower jets $e_j$,
$0\le j\le3$. In particular $H_0=1$, $H_2=t^2$ and
$H_j=t^j+O(t^4)$. Instead of dividing an uncontrolled remainder by $c$,
use the smooth functions

$$
Q(T,\eta,s)=\frac\eta2\frac{g_{\rm ref}(Ts)}{T^4},\qquad
G_j(T,s)=T^{-j}H_j(Ts).
\tag{23.4}
$$

At $T=0$, these are $\eta k_4s^4/2$ and $s^j$. Impose contact values
$(-1,1,-1,1)$ at $0,s_1,s_2,1$ and zero derivatives at $s_1,s_2$ on
$Q+\sum q_jG_j$. At $(T,\eta)=(0,0)$ the solution is
$C_3(2s-1)=32s^3-48s^2+18s-1$, with $s_1=1/4,s_2=3/4$.
The value block is Vandermonde, its node block is zero, and the
derivative/node diagonal is $(-48,48)$; the full determinant is $-81/2$.
The implicit function theorem gives a single smooth branch on a fixed
rectangle, with $q-q^0,s_i-s_i^0=O(T+\eta)$. Uniform $C^2$ proximity
excludes other stationary points: the derivative is bounded away from
zero outside two neighborhoods and strictly monotone inside each.
Consequently the entire interval norm is one, with exactly four contacts.

Set $g_T=g_{\rm ref}+2c\sum_{j=0}^3T^{3-j}q_jH_j$. Its native
coordinate is $z(c)+O(T)$, since $c\eta=T$; hence the original physical
lift remains feasible uniformly. The four unique dual weights of (19.2)
have norm $O(T^{-3})$ and signs $(-,+,-,+)$. Subtracting the tangent-jet
expansion of any full native signal leaves $O(t^4)$; integrating gives
$O(T^4)O(T^{-3})=O(T)$ in the full finite-dimensional dual, uniformly
even as $\eta\to0$. Thus $\mu_0=\mu_2=0$ exactly,
$\mu_1=a_1+O(T)<0$, and the residual spatial row is
$(r_T,s_T,r_T,r_T)=(r,-3r,r,r)+O(T)$. Its exact native range is
$[s_T,r_T-\epsilon\mu_1]$, at mass one. Formula (19.3), its nonnegative
native multipliers, and the contact signs give an exact upper radius
equal to $(2-5(z_T)_0-(z_T)_2)/(2\sqrt{14})$. Opposite entire errors
$\mp g_T/2$ give identical records and the same lower half-gap, before
the seed, for all causal procedures and whole-record access.

For unknown labels, the three other component bounds (20.1), continued
to $c=0$, lie below $B_0+bc$ by at least

$$
\gamma_0=\frac{22351293003317541}{200324514789859609280000}>0.
\tag{23.5}
$$

At the perturbed nodes cubic interpolation gives lower-jet defects
$O(cT^3+T^4),O(cT^2+T^3),O(cT+T^2)$ and
$|\ell_3|\le64c+O(T)$. The extraction norm is $32+O(T+\eta)$,
and $c\eta=T$. Applying the native component duals therefore adds only
$O(T)$; the strict gap persists. The midpoint of the compatible target
range over the two compact native sets is Borel and gives the exact
unknown-label upper bound. No reflected positive cone is substituted.

For the correction coefficient, $\ell_4(H_3)=h_{43}$, where
$h_{43}=-3269107463694429/274379288477696$. The first-order forcing is
$vs^4$, $v=k_4\eta/2+32h_{43}T$. The polynomial
$P=s(s-1/4)(s-3/4)(s-1)=s^4-2s^3+19s^2/16-3s/16$ vanishes at all
four contacts. The linearized value equations give $dq_3=-2v$, and
the derivative equations give both node shifts $v/512$. Thus
$q_3=32-k_4\eta-64h_{43}T+O((T+\eta)^2)$. The exact starred half-target
$B_0+c(a_1T^2q_1+a_3q_3)$ is
$B_0+bc-a_3k_4T-64a_3h_{43}cT+O(T^2/c)$, proving (23.2).
At fixed positive $c$, the $cT$ term also contributes to the first
time correction; the isolated coefficient $K$ applies to the stated
vanishing-cubic regime. Finally §21's $c'=1/5000$ pre-seed mass-one
prior gives $R_3\ge(B_0+bc')/\sqrt{14}-C\sqrt T$. Subtract (23.2)
and use $b(c'-1/10000)=262144/52333696075$ to obtain (23.3).

## 24. Explicit quartic threshold and the pre-seed cap-four gap

**Theorem 24.1 (Quartic saturation, including limiting equality).** Let
$F$ be the closed four-dimensional face (18.2), with fixed slope
difference $\epsilon$, and let $\delta_F(T)=\tfrac12\min_{g\in F}\|g\|_\infty$.
Then

$$
\delta_F(T)=d_4T^4+O(T^5),\qquad
d_4=\frac{|k_4|}{256}
=\frac{4456982046460854859959799}{4419187765167952295362560000}.
\tag{24.1}
$$

For a fixed mass interval, define $W_4(d)$ as the largest starred
half-target over its actual ordered native chord components with
$\ell_0=\cdots=\ell_3=0$, $|\ell_4|\le256d$. For known plus retain
only $++$. For every fixed $d>0$, this is the whole-record and
cap-$N$, $N\ge5$, leading value. In both label conventions,
$W_4(d)=B_0$ if and only if $d\ge d_4$. The minimum leading cap is
five for $0<d<d_4$ and four for $d\ge d_4$.

Proof. Since $g_{\rm ref}\in\operatorname{relint}F$, change its lower
four jets by $O(T)$ native corrections to match
$k_4T^4 C_4(2s-1)/128$. Its fourth jet changes by $O(T)$, giving the
upper bound in (24.1). For a minimizing signal, fixed-node interpolation
forces $\ell_j=O(T^{4-j})$, $j<4$; invertibility of $A$ then gives
$z=z_{\rm ref}+O(T)$ and $\ell_4=k_4+O(T)$. Leading-coefficient
extraction at the five quartic extrema has weights
$(16,-32,32,-32,16)$, of absolute sum $128$. The fifth-order remainder
gives the matching lower norm bound; the two-error band supplies the
additional factor two in $256$.

The leading LP identification is the existing finite-jet/Chebyshev
argument of the parent volume §§28–29. Explicitly, five-node interpolation
gives its upper bound by compactness. For the lower bound contract an
optimizing pair a fixed small fraction toward a common admissible state
with interior temperatures and gains, then use the existing zero-mass six-jet
right inverse to set the lower four Chebyshev jets, preserving the fourth
and fifth. This costs $O(T)$ and fits inside the contraction slack and
strict band margin for fixed $d>0$. Opposite analytic errors agree on
the whole record before the seed. First let $T\to0$, then let the
contraction fraction tend to zero. This also works at mass exactly one.

On the four-jet kernel the $++$ normal bounds the half-target by $B_0$;
equality forces $F$. Its only zero-lower-jet signal is $g_{\rm ref}$.
Other label components are at most $B_0-\gamma_0$. Therefore equality
in the LP occurs precisely when $|k_4|\le256d$. At $d=d_4$, contract
the mass-one $g_{\rm ref}$ pair first to create a strict band margin
before the $O(T)$ repair. This proves limiting equality, irrespective
of the unknown sign of the $O(T^5)$ term in (24.1). No finite-time
endpoint attainment follows. Four-node upper bounds tend to $B_0$ at
fixed $d$, and the cap-three prior of §23 supplies their strict gap.
The next proposition supplies the strict cap-four gap below threshold.

**Proposition 24.2 (Uniform deficit and causal separation).** Put

$$
\begin{aligned}
h&=\frac{1146391813892147697399799}{1726245220768731365376}>0,&
r_4&=-\frac{3448531492259069961}{71926884198697140224},\\
s_4&=-3r_4,& C_F&=\frac{h}{-a_1}
=\frac{1146391813892147697399799}{212113912588838895616},\\
\mathfrak h(d)&=\min\!\left\{\gamma_0,
\frac{|k_4|-256d}{2C_F}\right\},&&0\le d\le d_4.
\end{aligned}
\tag{24.2}
$$

For known plus the minimum with $\gamma_0$ may be omitted. Uniformly
over this $d$ interval and every $m_0(T)$,

$$
\begin{aligned}
\sqrt{14}R_5(T,dT^4)&\le B_0-\mathfrak h(d)+CT,\\
\sqrt{14}R_4(T,\delta)&\ge B_0-C\sqrt T\quad(\delta\ge0),\\
R_4-R_\infty&\ge\mathfrak h(d)/\sqrt{14}-C\sqrt T,\\
R_4-R_5&\ge\mathfrak h(d)/\sqrt{14}-C\sqrt T.
\end{aligned}
\tag{24.3}
$$

Here $\mathfrak h(d)=\gamma_0$ for unknown label on $[0,d_4/2]$.
At $d=0$ these are separations from a particular five-read estimator;
five-read equality with the whole record is not asserted.

Proof. The residual row of $\ell_4-h\ell_1-h_{43}\ell_3$ is
$(r_4,s_4,r_4,r_4)$ with slope coefficient $-h$. For a $++$ chord
let $m,n$ be its masses, $a,b_-$ its slopes,
$S=\epsilon m-a\ge0$, $Z=p_{H,1}+p_{L,0}+p_{L,2}+p_{L,3}\ge0$.
The exact identities are

$$
\begin{aligned}
L_0&=2B_0-X^*+a_1\ell_1+a_3\ell_3\\
&=(r-\epsilon a_1)(1-m)+3r(1-n)-a_1(S+b_-)+4rZ,\\
E_4&=k_4-\ell_4+h\ell_1+h_{43}\ell_3\\
&=(r_4-\epsilon h)(1-m)-s_4(1-n)-h(S+b_-)+(r_4-s_4)Z.
\end{aligned}
\tag{24.4}
$$

The largest ratio of absolute coefficients of $E_4$ to coefficients
of $L_0$ is exactly $C_F$, attained by the slope-slack coefficient.
Thus $|E_4|\le C_FL_0$. The first-four-jet kernel and
$|\ell_4|\le256d$ give a $++$ half-gap deficit at least
$(|k_4|-256d)/(2C_F)$; apply (23.5) to the other components.
At the five fixed quartic extrema, interpolation gives
$\ell_j=O(T^{4-j})$, $j<4$, and $|\ell_4|\le256d+O(T)$ uniformly
even at $d=0$. Apply (24.4) and the component duals, and take the Borel
compatible-range midpoint. This proves the first bound. Exact arithmetic
also gives $|k_4|/(4C_F)>\gamma_0$.

For the second bound use the rank-four prior method already proved in
**this volume §§5 and 9 for the distinct earlier fixture**
($q=\sqrt3/512$, $\epsilon_0=\epsilon_1=10^{-6}$). Its numerical
constants are not transferred. Here start from $g_{\rm ref}$'s mass-one
pair, contract both complete parameters by $\eta_p$ toward the common
uniform mass-one state and midpoint gains, and perturb each with
$\sum_{j=0}^3Z_jH_j$, where $Z\sim N(0,b_p^2I_4)$ conditioned on
$\|Z\|\le b_p$, $b_p=k\eta_p$. The temperature directions have zero
mass; small fixed $k$ keeps every draw native. Set the entire error to
zero. These two complete input laws are fixed before and independently
of the seed; symmetry preserves their mean target half-gap
$(1-\eta_p)B_0/\sqrt{14}$.

For clarity, the statistical comparison does not choose an adversary
after the ages. Newton divided differences bound the minimum-norm shift
interpolating the $O(T^4)$ base contrast at any at-most-four ages by
$CT$, uniformly for clustered nodes; repeats add no equation. At a
frozen seed and numerical prefix the unconditioned Gaussian conditional
law has mean $A^\dagger(y-f_i)$ and covariance $b_p^2P_{\ker A}$.
All prefix shifts are projections of the terminal shift. Normalized
innovation rows are orthonormal, so the conditional entropy-chain sum
is at most $C T^2/b_p^2$; dependent rows predict identical point masses.
Stopping is padded by dummy symbols. Pinsker gives transcript variation
$O(T/b_p)$. Append an independent Gaussian and reconstruct coefficients
using their posterior mean and null-space covariance. At a common
augmented transcript the reconstructions differ by $O(T)$; their cutoff
indicators differ only in a radial shell of probability $O(T/b_p)$.
Division by the same fixed positive cutoff probability preserves this
variation bound for the physical conditioned priors. Clip estimates to
the physical target interval and average the two signed lower bounds
on absolute loss. The result is
$(1-\eta_p)B_0/\sqrt{14}-CT/\eta_p$. Taking $\eta_p=\sqrt T$ proves
the bound for every private randomized Borel policy, including repeats
and stopping. All masses are one and zero error is admissible for
every $\delta$. Subtraction proves the remaining inequalities.

## 25. Five exact contacts on the first quartic face

**Theorem 25.1 (Interior finite-time five-read attainment).** Define

$$
\begin{aligned}
u_*&=\frac{24914603}{3525946030000},&
d_*&=\frac{|k_4|-hu_*}{256}
=\frac{2303346771004751875}{2326091195337374957568},\\
u_{\rm mix}&=\frac{2\gamma_0}{-a_1}
=\frac{67053879009952623}{36922578647848898470000},&
d_{\rm mix}&=\frac{|k_4|-hu_{\rm mix}}{256}.
\end{aligned}
\tag{25.1}
$$

Then $0<d_*<d_{\rm mix}<d_4$. For every compact interval
$J\subset(d_*,d_4)$ there is $T_0(J)>0$ such that, uniformly in
$d\in J$, $m_0(T)\in[0,1]$ and $0<T<T_0(J)$, five fixed ages attain
the **known-plus** exact finite-time whole-record minimax value at
$\delta=dT^4$. Five is the minimum hard cap attaining it. The same
assertions hold for **unknown label only on compact intervals**
$J\subset(d_{\rm mix},d_4)$. In either applicable window, for $N\ge5$,

$$
R_N=R_\infty=r_5(T,d),\qquad
\sqrt{14}\,r_5(T,d)=W_4(d)+O(T),\qquad
W_4(d)=B_0+\frac{a_1}{2h}(|k_4|-256d).
\tag{25.2}
$$

The leading formula holds also on $[d_*,d_4]$ for known plus and
$[d_{\rm mix},d_4]$ for unknown label. These closed-endpoint statements
concern leading values only. No exact finite-time assertion is made
at $d_*$, $d_{\rm mix}$ or $d_4$.

Proof. Enlarge (18.2) by freeing the slope difference $D_1$ and write
$u=\epsilon-D_1$. Solving the lower four zero-jet equations gives

$$
\begin{aligned}
z_0&=\frac{224231427}{669871309760000}
     -\frac{3173351427}{66987130976}u,\\
z_2&=\frac{119399219197}{2009613929280000}
     +\frac{72293580803}{200961392928}u,\qquad D_0=-z_0,\\
D_2&=-\frac{84609066084987}{54875857695539200}
     +\frac{1086730885404675}{137189644238848}u,\qquad
\ell_4=k_4+hu.
\end{aligned}
\tag{25.3}
$$

Here $z_0>0$ for $0\le u<u_*$ and vanishes at $u_*$. At both ends
of $[0,u_*]$, $z_2,1-z_0-z_2>0$, $|D_0|<1/20$, $|D_2|<1/10$;
affinity proves these inequalities throughout. Also $0<u_*<\epsilon$.
Take $p_H=(z_0,0,z_2,1-z_0-z_2)$, $p_L=e_1$ and
$\alpha_0^{H,L}=1/40\pm D_0/2$,
$\alpha_1^{H,L}=\epsilon/2\pm D_1/2$,
$\alpha_2^{H,L}=\pm D_2/2$. These are native mass-one endpoints,
with all gains strictly interior for $0<u\le u_*$. Their half-target
is $B_0+a_1u/2$. With $u=(|k_4|-256d)/h$, (24.4) gives the matching
global $++$ upper bound since $C_F=h/(-a_1)$. Other components are
bounded by $B_0-\gamma_0$; thus the same leading formula holds for
$u\le u_{\rm mix}<u_*$. This establishes the claimed closed LP formulas.

In coordinates $(z_0,z_2,D_0,D_1,D_2)$ the lower-five-jet tangent matrix
$A_5$ has rows
$((b_j)_0-(b_j)_3,(b_j)_2-(b_j)_3,\mathbf1_{j=0},
\mathbf1_{j=1},\mathbf1_{j=2})$, where $b_j=e_0^\top(-L_+)^j/j!$.
Direct calculation gives

$$
\det A_5=-\frac{1146391813892147697399799}{108086391056891904}\ne0.
\tag{25.4}
$$

Let $\widetilde H_j$, $0\le j\le4$, be the tangent signals with
these five jets $e_j$. They satisfy $\widetilde H_j=t^j+O(t^5)$;
the first three are exactly $1,t,t^2$. Let $g_{\rm base}$ be the
unique affine signal with its first five jets zero, without imposing
physical inequalities. The expression

$$
F(T,d,s)=\frac{g_{\rm base}(Ts)}{2dT^4}
       +\sum_{j=0}^4q_jT^{-j}\widetilde H_j(Ts)
\tag{25.5}
$$

is smooth at $T=0$ in every fixed $C^k$ norm, uniformly for $d\in J$.
Impose values $(-1,1,-1,1,-1)$ at the two endpoints and three interior
nodes, and zero derivatives at the latter. At $T=0$ the solution is
$-C_4(2s-1)=-128s^4+256s^3-160s^2+32s-1$, with nodes
$0,(1-1/\sqrt2)/2,1/2,(1+1/\sqrt2)/2,1$.
The value block is Vandermonde, its node block vanishes, and the
derivative/node diagonal is $(-128,64,-128)$. In this row/variable
ordering the full determinant is $256\sqrt2\ne0$. The implicit
function theorem gives uniform $O(T)$ perturbations on $J$; local
branches agree by uniqueness. Uniform $C^2$ control proves there are
exactly three interior stationary points and the entire norm is one.

The actual signal
$g_T=g_{\rm base}+2d\sum_{j=0}^4T^{4-j}q_j\widetilde H_j$
has jets $(0,0,0,0,-256d)+O(T)$. Inverting $A_5$ puts its native
coordinates within $O(T)$ of (25.3). A compact $J\subset(d_*,d_4)$
keeps $0<u<u_*$, giving uniform strict spatial and gain reserves.
The prescribed zero spatial coordinates and exact endpoint masses are
unchanged. Hence it is a physical chord of norm $2dT^4$ whose opposite
analytic errors give identical whole records before any private seed.

It remains to prove a matching finite-time upper bound, rather than
infer it from leading interpolation. On the enlarged tangent, the
starred target differential is exactly

$$
\beta_4\ell_4+\beta_3\ell_3,
\qquad\beta_4=\frac{a_1}{h}<0,\quad
\beta_3=a_3-\frac{a_1h_{43}}h.
\tag{25.6}
$$

For the original fixed-slope tangent this follows from
$\ell_4=h\ell_1+h_{43}\ell_3$; both sides also vanish on pure slope
calibration. Define the unique weights $\nu_i$ at the five exact ages
to represent (25.6) on every $\widetilde H_j$. Vandermonde scaling gives

$$
T^4\nu\longrightarrow\frac{a_1}{h}(16,-32,32,-32,16),
\qquad \|\nu\|_1=O(T^{-4}).
\tag{25.7}
$$

Every limiting weight is nonzero and its sign is the contact sign.
All three calibration moments vanish **exactly**, since $1,t,t^2$
are tangent signals with zero target differential. The residual target
has spatial row $(r_T,s_T,r_T,r_T)$ by the two spatial tangent directions.
For any full native row, subtract $\sum_{j=0}^4\ell_j\widetilde H_j$.
Its signal remainder is $O(t^5)$ times the row norm, so integration
against $\nu$ is $O(T^5)O(T^{-4})=O(T)$ in the full dual. Consequently

$$
r_T\to r'=r-\frac{a_1r_4}{h}
=\frac{573164707946037315623963}{1146391813892147697399799}>0,
\qquad s_T=-3r_T<0.
\tag{25.8}
$$

The identity for $s_T$ is exact: the residual annihilates the constant
spatial vector because $\sum\nu_i=0$. Its exact native support range
on every mass window is $[s_T,r_T]$, attained by the constructed
mass-one endpoints. The affine known-plus estimator is
$[\sum\nu_iY(t_i)+(r_T+s_T)/2]/\sqrt{14}$. Its radius is

$$
r_5(T,d)=\frac{dT^4\|\nu\|_1+(r_T-s_T)/2}{\sqrt{14}}
=\frac{2-5(z_T)_0-(z_T)_2}{2\sqrt{14}}.
\tag{25.9}
$$

Indeed the contact signs give equality with the physical chord
half-gap. The residual support certificate may also be written using
positive native multipliers: high $r_T\nabla(m-1)+(r_T-s_T)\nabla(-p_1)$,
low $(-s_T)\nabla(m-1)+(r_T-s_T)\sum_{j=0,2,3}\nabla(-p_j)$.
No gain-bound multiplier is needed. This proves exact known-plus
equality with whole-record access, including randomized causal policies.

For unknown label restrict $J\subset(d_{\rm mix},d_4)$. Any compatible
chord of other ordered labels at these five ages has
$\ell_j=O(T^{4-j})$, $j<4$, by bounded fifth-order heat remainder
and uniformly separated normalized nodes. The native component duals
of §20 therefore bound its starred half-target by
$B_0-\gamma_0+O(T)$. The plus value is
$B_0+a_1u/2+O(T)$, larger by a uniform positive amount since
$u<u_{\rm mix}$. The midpoint of the compatible target range over
both compact native label sets is Borel: the feasible data set is
closed and its extrema are semicontinuous. This gives the same exact
unknown-label value. The plus affine estimator alone is not asserted
to work for both labels. Every upper bound used the largest window
$[0,1]$, and every lower pair used mass one, proving uniformity in
arbitrary $m_0(T)$ for these particular formulas.

Finally $B_0-W_4(d)$ has a strictly positive infimum on each applicable
$J$. The pre-seed cap-four bound (24.3) and (25.2) imply a strict
$R_4-r_5$ gap for small $T$, uniformly on $J$. Hence five is the
minimum hard cap attaining the exact whole-record value there.

## 26. Attribution, replay and precise formalization targets

The four-read singular continuation, exact $K$, explicit $d_4$ and
quantified native cap-four application were authored on 12 December
2026 in the supplied `four-vertex-mass-windows/proof.txt` and approved
by its separate independent mathematical audit. The five-contact
extension was supplied in `four-vertex-finite-quartic/proof.txt` and
independently checked in this preparation. Repository priors were
exposed. This is ordinary repository-derived mathematics, without
Pro consensus, Lean/kernel verification or a numerical certified horizon.
The physical lift, all-scale leading LP and Gaussian conditional-fibre
method remain attributed to their antecedents; in particular §§5,9
already contain the rank-four prior method for the earlier fixture.

The companion preparation artifacts are `audit.txt` and `replay.py`, proposed
for `docs/develop/four-vertex-quartic-continuation-20261212/`.
With Python and SymPy installed, `python3 -B replay.py` performs offline
exact arithmetic without source reads or writes: literal Taylor rows,
both tangent determinants, the five-jet target differential, affine
endpoints and gain reserves, $u_*,u_{\rm mix},d_*,d_{\rm mix},d_4$,
native slack identities and coefficient ratios, all four component
supports, both contact Jacobians, polynomial variations, extraction
weights and dual signs. Its optional `--source-root` mode checks the
six specified immutable prior files and virtual append capacity.
The continuum norm, uniformity, exact minimax and causal assertions
follow from the analytic proofs, not from finite arithmetic tests.

For owner-approved continuation of the same open
[Requests #1246](https://github.com/the-omega-institute/trureturing-requests/issues/1246)
cited by [Theory PR #1224](https://github.com/the-omega-institute/trureturing-source-theories/pull/1224),
the exact additional formalization targets are Theorem 23.1
((23.2)–(23.3), including the $K$ coefficient), Theorem 24.1
((24.1), the native quartic LP and its saturation including leading
threshold equality), Proposition 24.2 ((24.2)–(24.4), full pre-seed
randomized/stopped cap-four scope), and Theorem 25.1
((25.1)–(25.9), known-plus interior $J\subset(d_*,d_4)$ and
unknown-label interior $J\subset(d_{\rm mix},d_4)$). These are proposed
additional targets, not claims that the original reserve-restricted
request or its existing formal coverage already includes this extension.

General quartic LP limits away from the explicit branch still use fixed
mass intervals; an arbitrary oscillating lower mass bound need not give
one common LP limit. The explicit branch and all finite-time inequalities
here are uniform for arbitrary $m_0(T)$. Known-minus equality, finite-time
endpoint attainment, the boundary layers at the displayed thresholds,
other native faces and graph/gain variation remain unproved here. No
global novelty claim, acceptance or publication decision is made.

## 追加锚（本行以下为增补区）
