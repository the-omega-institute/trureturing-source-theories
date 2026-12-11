# Finite-row Hellinger centers and physical rotor feedback sources

This second continuation follows [Continuation I, §26](https://github.com/the-omega-institute/trureturing-source-theories/blob/d5ef7edc52fdf894dd1efe387d4a63070d76acb4/docs/develop/theory/ROTOR_JOINT_RARE_SIGNED_WORK_FEEDBACK_CONTINUATION_I.md#26-finite-total-feedback-mass-and-a-physical-growing-depth-coefficient).
All main-manuscript and Continuation I inputs are fixed at Theory revision
`d5ef7edc52fdf894dd1efe387d4a63070d76acb4`. Earlier numbering, authorship,
source licenses and manuscript bytes are preserved. New mathematical
claims have ordinary analytic proofs; their formalization remains outstanding.
This volume uses `generic-v1` and retains its final append anchor.

## 27. Cost-relative localization and a finite-row physical center

The finite ideal mass and growing-depth physical lower in §26 remain the
inputs. This section retains the audited signed-work localization,
exhibits the exact deterministic obstruction to centering at the limiting
kick, and removes that obstruction by minimizing actual finite-row
Hellinger mass. A uniform first Edgeworth correction then compares this
center with the exact independent signed-work benchmark to order $w_j^2$.
The remaining adaptive source-tail and microscopic work-transfer questions
are stated separately in §27.7.

### 27.1. The unchanged experiment and benchmark

Use main Definitions 1.1–1.2 and exactly Continuation I (26.1)–(26.3).
Write $L=1+\sqrt2$, $L'=1-\sqrt2$, $\Delta=L-L'$, $g=4\pi^2$,
$\mu=2\sqrt2$, $r_j=L$, $\kappa=\Delta^2\log2/(gL)$,
$K_j=\kappa L^{-2j}$, $B=3.27$, $b=B^2/(L\log2)$, and

$$
A=A_j=e^{-4\sqrt2\pi^2j},\quad w=A^2,\quad
M=\lfloor U/w\rfloor,\quad U_j=Mw,\quad 0<U<T.
\tag{27.1}
$$

The horizon $U$ is fixed independently of $j$. Every branch executes all
$M$ fresh physical runs. Both actual wrapped windows, including passive
second windows, reach the decoder. The current first window is read before
choosing $|x_i|\le\sqrt b$. The independent seed is disclosed. Momentum,
unwrapped trajectories and realized work stay latent. In both arms work
is counted before the reset, with all signs and cancellations:

$$
W=\sum_{i=1}^M(x_i^2+2x_iZ_i),\quad Q=\sum_{i=1}^Mx_i^2,\qquad
\mathbb P_0(W>0)\le\alpha,\quad\mathbb P_1(W>0)\le\alpha,
\quad 0<\alpha\le\tfrac12.
\tag{27.2}
$$

At $Q=0$, $W=0$ is uncharged. Equality variants require both chances to
equal $\alpha$. These are deterministic-cap policies, distinct from the
completed-run mean-acquisition class of §§23–25.

Let $R_{\rm pass}$ be the exact passive risk. For a deterministic schedule
$a=(x_1,\ldots,x_M)$, the momenta are unconditionally fresh standard normals
in each arm, so $W\sim N(Q(a),4Q(a))$ if $Q(a)>0$. Put

$$
p(Q)=\Phi(\sqrt Q/2)\quad(Q>0),\qquad
\gamma_j=\max_{Q(a)>0}\frac{R_{\rm pass}-R(a)}{p(Q(a))}.
\tag{27.3}
$$

Main (11.3) gives the exact independent optimum
$R_j^{\rm ind}=R_{\rm pass}-\alpha\gamma_j$ in both budget classes,
and $\gamma_j=G_j(U_j)+O(A)$, bounded above and away from zero. Gaussian
work after fixing an adaptive transcript will be used only as a reference
law, never as the true conditional latent law.

### 27.2. Retained signed-work localization with the audit corrections

**theorem 27.1 (Cost-relative localization).** Use the Bayes decoder for
any full causal policy $\pi$. Define on its actual records

$$
\begin{gathered}
g_\pi=R_{\rm pass}-R(\pi),\quad h_h=\mathbb P_h(W>0),\quad
h=(h_0+h_1)/2,\quad Q_i=\sum_{k\le i}x_k^2,\quad Q=Q_M,\\
E=\{Q>0\},\quad C_H=\{Q>H\},\quad
\tau=\min\{i:Q_i>H\}\text{ on }C_H,\quad
p_H=\mathbb P_{\rm mix}(0<Q\le H),\\
\mathcal L_H=\mathbb E_{\rm mix}\mathbf1_{C_H}
 [ (\tau-1)w+\min(\ell_\tau^2,1)],\qquad
\epsilon_j(H)=A\sqrt H+e^{-H/16}.
\end{gathered}
\tag{27.4}
$$

Here $\mathbb P_{\rm mix}=(\mathbb P_0+\mathbb P_1)/2$, and $\ell_\tau$
is actual arm-1/arm-0 log odds just before the crossing second window,
including its already read first window. There are positive constants
$H_0,a_0,b_0,C,j_0$, depending only on the fixed design and $U<T$, such that
for $j\ge j_0$ and $H_0\le H\le bM$,

$$
g_\pi-\gamma_j h+a_0\mathcal L_H+b_0p_H
 \le Ch\epsilon_j(H).
\tag{27.5}
$$

There is no positive lower bound on $h$, $\alpha$ or seed-branch mass.

Proof. Conditional on the complete record and seed, the true latent
momentum density relative to product standard Gaussians $\nu$ is the
product of the physical mean-one ratios
$k_h(t_i,y_i\mid z_i,x_i)/f_h^{x_i}(t_i,y_i)$.
Main §§8.2 and 11.2 give second and reciprocal first moments at most
$C_*$: each factor is $1+O(A)$ and $Mw$ stays bounded. This includes
first-window dependence; normalization cancels the common first marginal.
Only under $\nu$ is work $N(Q,4Q)$ after fixing this record. Cauchy–Schwarz
therefore gives, in the true conditional law on $Q>0$,

$$
\mathbb P_h(W>0\mid\text{record})\ge c_{\rm work}=1/(4C_*),\qquad
\mathbb P_h(W\le0\mid\text{record})\le C_{\rm tail}e^{-Q/16}.
\tag{27.6}
$$

In particular $\mathbb P_h(E)\le h_h/c_{\rm work}$.
On common raw record and seed coordinates reconstruct the original
virtual requests. Erase requests strictly before the first one crossing
virtual charge $H$, but execute the crossing request. Suppressed squared
actions total at most $H\mathbf1_E$. The event $E$ is decided before any
altered second-window kernel; the two laws have the same armwise mass
$p_h$ on $E$ and coincide on $E^c$. Physical entropy and Pinsker conditional
on $E$ give

$$
\operatorname{KL}(P_h\Vert\widetilde P_h)\le CwHp_h,\qquad
\operatorname{TV}(P_h,\widetilde P_h)
 \le Cp_hA\sqrt H\le Ch_hA\sqrt H.
\tag{27.7}
$$

The case $p_h=0$ is exact. Stopping and restricting records preserve this
bound. Global Pinsker would lose the necessary linear rare factor.
If $q=P_{\rm mix}(C_H)$, $p=p_H$, $r_H=C_{\rm tail}e^{-H/16}\le1/2$,
then (27.6) gives

$$
h\ge(1-r_H)q+c_{\rm work}p,\qquad
\widetilde q\le h-c_{\rm work}p+Ch(e^{-H/16}+A\sqrt H).
\tag{27.8}
$$

Retain the negative small-charge term. The posterior-uniform physical
continuation input, main (11.11), includes an already read first window:

$$
\mathcal H_j(u,\ell)=\int_{c_ju}^{d_ju}
 \frac{e^{-s/8-\ell^2/(2s)}}{4\sqrt{2\pi s}\cosh(\ell/2)}\,ds,
\qquad
G_j(U_j)-\mathcal H_j(u,\ell)
 \ge k_1(U_j-u)+k_2\min(\ell^2,1).
\tag{27.9}
$$

For fixed $U<T$, $G_j'$ has a uniformly positive infimum on $(0,U_j]$
and tends positively to infinity at zero. Also
$\mathcal H_j(u,\ell)\le G_j(U_j)e^{-\ell^2/(2d_jU_j)}/\cosh(\ell/2)$.
Half the sum of these two deficits proves (27.9). Constants need not
remain uniform as $U$ approaches $T$.
The erased policy is passive through the triggering first window;
$M-\tau+1$ runs remain, including the crossing run. Splicing passive
continuation, (27.9) and (27.3) yield
$g_\pi\le\gamma_j\widetilde q-k\widetilde{\mathcal L}_H+ChA\sqrt H$.
The continuation error $CA$ is weighted by $\widetilde q\le Ch$.
To return to actual odds use the stopped arm densities $a,b$ and
$F(a,b)=(a-b)^2/[2(a+b)]$, continuously extended at zero.
Its derivatives are bounded by $3/2$, and
$F=(a+b)\tanh(\log(b/a)/2)^2/2$, comparable to the odds penalty.
Its integral and the bounded delay loss transport in total variation,
so $\mathcal L_H\le C\widetilde{\mathcal L}_H+ChA\sqrt H$.
Combining this with (27.8) proves (27.5). At $h=0$, (27.6) makes $E$
null, and all terms vanish. This reuses the credited physical erasure,
latent-work and continuation machinery; it retains its audited scope.

**corollary 27.2 (Armwise saturation and adapted prefixes).** If both
$h_h\le\alpha$ and $g_\pi\ge\alpha\gamma_j-\alpha r$, $r\ge0$, then
uniformly over $0<\alpha\le1/2$, with $\epsilon=\epsilon_j(H)$,

$$
\begin{gathered}
(\alpha-h)+\mathcal L_H+p_H\le C\alpha(\epsilon+r),\\
|\mathbb P_h(C_H)-\alpha|+|\mathbb P_h(E)-\alpha|+|h_h-\alpha|
 \le C\alpha(\epsilon+r),\qquad
\mathbb P_h(E,W\le0)\le C\alpha(\epsilon+r),\quad h=0,1,\\
\mathbb P_{\rm mix}(C_H,(\tau-1)w>t\text{ or }|\ell_\tau|>z)
 \le C\alpha(\epsilon+r)(1/t+1/z^2),\quad t>0,\ 0<z\le1,\\
\mathbb P_{\rm mix}(E,Q_n\le H)
 \le C\alpha(\epsilon+r)(1+1/(nw)),\qquad 1\le n\le M.
\end{gathered}
\tag{27.10}
$$

Proof. Substitute the gain lower bound into (27.5), using the positive
lower bound on $\gamma_j$. Both arm constraints give
$\alpha-h_h\le2(\alpha-h)$. Apply
$(1-r_H)P_h(C_H)\le h_h\le P_h(C_H)+P_h(0<Q\le H)$ and
$P_h(0<Q\le H)\le2p_H$. Subtract $h_h$ from $P_h(E)$ for the latent-work
exception. Markov gives the next line. In the last line, either total
$Q\le H$ or $\tau>n$, in which case $(\tau-1)w\ge nw$.
The displayed range $1\le n\le M$ is the audit correction; no charge
beyond the cap is used. Choosing $H=32\log(1/A)$ gives
$\epsilon=O(A\sqrt{\log(1/A)})$. For $r=0$, the exposure cutoff
$\sqrt{\bar\epsilon}$ and odds cutoff $\bar\epsilon^{1/4}$ leave
$O(\alpha\sqrt{\bar\epsilon})$ exceptional mass, where
$\bar\epsilon=A\sqrt{\log(1/A)}$. The §26 growing-depth lower makes the
near-optimal class nonempty. These errors are much larger than $\alpha w$;
activation closeness is a conclusion, not a substituted work constraint.

### 27.3. Exact fixed-kick detuning and the actual mass minimizer

For the actual joint wrapped density $f_h^x(t,y)$, with common first
marginal $m_{1,j}(t)$, put $p_h^x(y\mid t)=f_h^x(t,y)/m_{1,j}(t)$ and

$$
m_j(x)=\int_{\mathbb T^2}\sqrt{f_0^xf_1^x}\,dt\,dy.
\tag{27.11}
$$

This mass is positive, continuous and even on the compact action interval.
Choose its smallest nonnegative actual minimizer $\widehat x_j$ and set
$\widehat\theta_j=\sqrt{L\log2}\,\widehat x_j$,
$\widehat m_j=m_j(\widehat x_j)$. The choice is made before the first
window, rather than as a function of it. Reflection $(t,y)\mapsto(-t,-y)$
also preserves the whole normalized Hellinger increment law for $x$ and
$-x$. Below $\theta=\sqrt{L\log2}|x|\in[0,B]$.

**proposition 27.3 (The limiting constant kick has a deterministic defect).**
Keep the original integer frequencies, for $k=0,-1$,

$$
u_k=(-L)^{-j}L^k,\quad v_k=L^j(L')^k,\quad
m_k=(v_k-u_k)/\Delta,\quad n_k=(Lv_k-L'u_k)/\Delta.
\tag{27.12}
$$

Let $I_j(\theta)=F_j(\theta^2/(L\log2))$, $d_j=\max I_j$,
and let $\theta_j$ maximize $I_j$ on $[0,B]$ for large $j$. With
$\varepsilon_j=(-1)^jL^{-2j}$, $\eta=2^{-L^2}$, the exact attenuations
and phase magnitudes from main (7.1) are

$$
\begin{aligned}
\eta_{j,0}&=\tfrac12 e^{(2\log2/L)\varepsilon_j+(\log2/L^2)\varepsilon_j^2},&
\varphi_{j,0}&=\theta(1+\varepsilon_j/L^2),\\
\eta_{j,-1}&=\eta e^{-(2\log2/L)\varepsilon_j+(\log2/L^4)\varepsilon_j^2},&
\varphi_{j,-1}&=L\theta(1-\varepsilon_j/L^4).
\end{aligned}
\tag{27.13}
$$

The reset amplitudes are one for both pairs, and
$I_j=2\sum_{k=0,-1}(1+\eta_{j,k}^2-2\eta_{j,k}\cos\varphi_{j,k})$.
If $I=\lim I_j$ and $\theta_*$ is its certified maximizer, then

$$
\begin{gathered}
\theta_j=\theta_*-\varepsilon_j\beta'(\theta_*)/I''(\theta_*)+O(\varepsilon_j^2),\\
d_j-I_j(\theta_*)=C_{\rm det}\varepsilon_j^2+O(|\varepsilon_j|^3),\qquad
C_{\rm det}=-\frac{\beta'(\theta_*)^2}{2I''(\theta_*)}>0,\\
\beta'(\theta_*)=4\left[\frac{\log2}{L}\sin\theta_*
 +\frac{\sin\theta_*+\theta_*\cos\theta_*}{2L^2}
 -2\log2\,\eta\sin(L\theta_*)
 -\frac\eta{L^3}(\sin(L\theta_*)+L\theta_*\cos(L\theta_*))\right].
\end{gathered}
\tag{27.14}
$$

Proof. Expand the exact expressions (27.13) as
$I_j=I+\varepsilon_j\beta+O_{C^2}(\varepsilon_j^2)$ and use the strict
interior maximum. The enclosure $3.22648<\theta_*<3.22650$ puts
$\theta_*\in(\pi,3\pi/2)$ and $L\theta_*\in(2\pi,5\pi/2)$.
Each of the four terms in brackets is negative; $I''(\theta_*)<-1.57$.
This proves the sign analytically. Diagnostics give
$C_{\rm det}=0.452869580025549451\ldots$.
For $P_{\rm old}$, the physical constant-action Hellinger operator at
$\theta_*$, and $P_{\theta_j}$ at $\theta_j$, convolution and
$\int e^{-|\ell|/2}\,d\ell=4$ give

$$
\int (P_{\rm old}^M-P_{\theta_j}^M)\rho_0
 =\frac U2e^{-dU/8}C_{\rm det}L^{-4j}+o(L^{-4j}),
\qquad \frac{L^{-4j}}w\longrightarrow\infty.
\tag{27.15}
$$

Indeed $m_j(\theta)=1-wI_j(\theta)/8+O(w^2)$; after $M$ steps the
remainder is $O(w)=o(L^{-4j})$. The observation-optimal risk is no larger
than the competing constant-action risk, so the old centered integrated
difference divided by $w$ diverges. Every fixed finite source block has
a finite limit, hence every fixed-$r$ old discounted tail diverges as
well. At the equal prior the deterministic risk defect is also at least
$cL^{-4j}$: the physical continuation error $O(A)$ is negligible relative
to this rate deficit. Thus the old tail condition is false for that
center. This preserves the preceding audit's material finding.

**theorem 27.4 (Finite-row mass recentering).** Uniformly on $[0,B]$,

$$
\begin{gathered}
m_j(\theta)=1-wI_j(\theta)/8+O_{C^2}(w^2),\qquad
c|\theta-\theta_j|^2\le d_j-I_j(\theta)\le C|\theta-\theta_j|^2,\\
\widehat\theta_j-\theta_j=O(w),\quad
d_j-I_j(\widehat\theta_j)=O(w^2),\quad
0\le m_j(\theta_j)-\widehat m_j\le Cw^3.
\end{gathered}
\tag{27.16}
$$

The nonnegative mass minimizer is unique and interior for all sufficiently
large $j$. If $\widehat P$ is its exact physical operator, then

$$
\begin{aligned}
\int(P_{\rm old}^M-\widehat P^M)\rho_0
 &=4(m_{\rm old}^M-\widehat m_j^M)
 =\tfrac U2e^{-dU/8}C_{\rm det}L^{-4j}+o(L^{-4j}),\\
\int P_{x_1}\cdots P_{x_M}\rho_0
 &=4\prod_i m_j(x_i)\ge4\widehat m_j^M
 \quad\text{for every deterministic schedule.}
\end{aligned}
\tag{27.17}
$$

Disclosed independent mixtures preserve the last inequality. It is an
integrated observation-only statement, not pointwise risk optimality.

Proof. In the original lattice map $z=(-L)^j(n-mL)$ write
$z=a+b'L^{-1}$, $r=a^2+(b')^2$. At the exact tie $q_L(z)=\mu r$,
and the frozen-action Fourier coefficient is exactly
$A^r\exp[-ghK_jmn-2\pi i h\sqrt{K_j}nx]$.
The inverse map bounds $\sqrt{K_j}(|m|+|n|)\le C\sqrt r$.
Every fixed number of action and transformed torus derivatives therefore
adds only polynomial weights in $r$; the covariance correction is at
most $e^{Cr}$. Summing the weighted shells gives
$f_h=1+AL_h+A^2S_h+O_{C^k}(A^4)$: unit vectors, diagonals, and no
squared-length-three shell. The densities are uniformly bounded away
from zero. In the square-root expansion all integrated linear terms
vanish by normalization; the quadratic term is
$-A^2\int(L_1-L_0)^2/8=-wI_j/8$. Three unit vectors cannot sum to zero,
nor can a unit and a diagonal. Thus the cubic integrals vanish, also
after action differentiation, and the remainder is $O_{C^2}(A^4)$.
The limiting global gap and strict curvature give the quadratic gap in
(27.16), first locally and then by compactness away from the maximum.
The mass expansion localizes every minimizer near $\theta_*$; there
$m_j''\ge cw$. Since $m_j'(\theta_j)=O(w^2)$, strong convexity gives
the displacement and Taylor gives the other estimates. Finally
$w=o(L^{-4j})$ and convolution prove (27.17). This removes exactly the
deterministic term (27.15), without asserting anything about the new
adaptive tail. The mass argmin and rate argmax remain different definitions.

### 27.4. Exact all-horizon physical sources

For bounded $f$ define the original conditional and averaged operators

$$
\begin{aligned}
H_j^{t,x}f(\ell)&=\int\sqrt{p_0^xp_1^x}\,
 f(\ell+X)\,dy,\quad X=\log(p_1^x/p_0^x),\\
T_jf(\ell)&=\int m_{1,j}(t)\inf_{|x|\le\sqrt b}H_j^{t,x}f(\ell)\,dt,
&\widehat P f(\ell)&=\int m_{1,j}(t)H_j^{t,\widehat x_j}f(\ell)\,dt.
\end{aligned}
\tag{27.18}
$$

The infimum is after $t$ and before $y$. The translation-invariant
$\widehat P$ has mass $\widehat m_j$, not one. It is the exact physical
subprobability operator; it adds no observation or Gaussian replacement.

**proposition 27.5 (Conjugation and positive physical source equation).**
Set $\rho_0(\ell)=e^{-|\ell|/2}$, $\rho_n=T_j\rho_{n-1}$,
$\widehat\rho_n=\widehat P^n\rho_0$,
$\delta_n=\widehat\rho_n-\rho_n$ and
$e_{j,k}=\widehat P\rho_{k-1}-T_j\rho_{k-1}\ge0$. Then the exact
observation-only Bayes risk with $n$ runs left is
$\rho_n(\ell)/[2\cosh(\ell/2)]$, and at every finite row and horizon

$$
\delta_M=\sum_{k=1}^M\widehat P^{M-k}e_{j,k},\qquad
\int\delta_M\,d\ell=
 \sum_{k=1}^M\widehat m_j^{M-k}\|e_{j,k}\|_1.
\tag{27.19}
$$

Proof. With $q_\ell=(p_0+e^\ell p_1)/(1+e^\ell)$, the exact predictive
identity, including the audit's factor of two, is

$$
\frac{q_\ell(y)}{2\cosh((\ell+X)/2)}
 =\frac{\sqrt{p_0(y)p_1(y)}}{2\cosh(\ell/2)}.
\tag{27.20}
$$

Freshness reduces this observation-only problem to posterior odds; it
does not reduce the priced-work state to odds alone. Compact continuous
kernels give measurable minimizers or dense-menu limits. The action
selection graph introduces no likelihood factor. Every conditional $H$
preserves $e^{\ell/2}$ and $e^{-\ell/2}$. Since $|X|\le C_XA$, beyond
$|\ell|\le nC_XA$ no $n$-step path changes decision sign, and the harmonics
make every action give $\rho_0$ there. Thus $\delta_n$ and $e_{j,n}$ are
continuous, integrable, supported in this band. Subtraction gives
$\delta_n=\widehat P\delta_{n-1}+e_{j,n}$; iterate and apply Tonelli and
the mass identity. No fixed-depth approximation enters (27.19).

### 27.5. Fixed-source limits and the conditional tail equivalence

Keep exactly $D_\theta,r_\theta,V_k,V_k^*,P_*,J_k,J_\infty$ from
Continuation I (26.3), with $P_*f(s)=\mathbb Ef(s+D_{\theta_*})$.
Set $e_k=V_k-r_{\theta_*}-P_*V_{k-1}\ge0$; then
$\int e_k=J_k-J_{k-1}$ and $J_0=0$.

**theorem 27.6 (Physical finite-source limit and exact tail iff).** For
each fixed $r$, as $j\to\infty$,

$$
\nu_{j,r}(d\ell):=\frac1w\sum_{k=1}^r\widehat P^{M-k}e_{j,k}(\ell)d\ell
 \ \Longrightarrow\ e^{-dU/8}J_r\phi_{dU}(\ell)d\ell.
\tag{27.21}
$$

The convergence is finite-measure narrow convergence on $C_b(\mathbb R)$,
including the test $1$. Define the nonnegative discounted source tail

$$
\mathcal T_{j,r}=\frac1w\sum_{k=r+1}^M
 \widehat m_j^{M-k}\|e_{j,k}\|_1.
\tag{27.22}
$$

The following are equivalent, without asserting that they hold:

$$
\begin{aligned}
&\lim_{r\to\infty}\limsup_{j\to\infty}\mathcal T_{j,r}=0;\\
&\int\delta_M/w\longrightarrow e^{-dU/8}J_\infty;\\
&\delta_M(\ell)d\ell/w\Longrightarrow
 e^{-dU/8}J_\infty\phi_{dU}(\ell)d\ell\quad\text{on }C_b(\mathbb R).
\end{aligned}
\tag{27.23}
$$

Unconditionally, for every bounded nonnegative continuous $\psi$,

$$
\liminf_j\int\psi\,\delta_M/w
 \ge e^{-dU/8}J_\infty\int\psi\phi_{dU}.
\tag{27.24}
$$

Proof. At a fixed first window the actual second frequencies obey
$n_{-1}/n_0\to-L$. Every fixed nonzero integer combination
$a n_0+b n_{-1}$ is eventually nonzero. Finite Fourier approximation
makes the leading two phases asymptotically Haar, uniformly in the
first-window translation and compact continuous test families. Divide
the joint density by its common first marginal; omitted scaled terms
tend uniformly to zero. This is the conditional fixed-depth argument,
distinct from a joint torus change of variables. With
$\widehat\theta_j\to\theta_*$ it yields for each fixed $k$

$$
\rho_0(As)-\rho_k(As)=AV_k(s)+o_k(A),\quad
e_{j,k}(As)/A\to e_k(s),\quad
\|e_{j,k}\|_1/w\to J_k-J_{k-1}.
\tag{27.25}
$$

The errors are uniform on common compact scaled supports for fixed $k$.
The factor is $A$, not $A/2$; the half belongs to risk in (27.20).
Under normalized $\widehat P$, the signed physical moment expansion gives

$$
\widehat m_j=1-wI_j(\widehat\theta_j)/8+O(w^2),\quad
\mathbb EX=O(w^2),\quad
\mathbb EX^2=wI_j(\widehat\theta_j)+O(w^2),\quad |X|\le C_XA.
\tag{27.26}
$$

Tilting by $e^{X/2}$ cancels the leading drift; this uses the signed
third-moment cancellation. The finite-row law need not be symmetric or
exactly centered. Bounded triangular-array increments give the actual
$(M-k)$-step normalized sum limit $N(0,dU)$ and
$\widehat m_j^{M-k}\to e^{-dU/8}$. Propagating densities as measures
reflects increments; the centered Gaussian is unchanged. The scaled
source concentrates at zero, proving (27.21) with the actual physical
long propagator. No ideal operator has been iterated for $M$ steps.
By (27.19), total mass is exactly first-$r$ mass plus $\mathcal T_{j,r}$.
The first part converges to $e^{-dU/8}J_r$. This proves the equivalence
of tail vanishing and total mass convergence. Omitted test integrals
are bounded by $\|\psi\|_\infty\mathcal T_{j,r}$, proving narrow
convergence; conversely use test $1$. Vague convergence alone would not
suffice. Positivity proves (27.24), taking $j\to\infty$ at fixed $r$
and only then $r\to\infty$.

The accepted ideal comparator
$C_j(\ell)=Ae^{-dMw/8}[V_M(\ell/A)-V_M^*(\ell/A)]$ still satisfies
$C_j/w\to e^{-dU/8}J_\infty\phi_{dU}$ in $L^1(d\ell)$, by setting
$\ell=A\sqrt M z$ in (26.4). It remains an analytic comparator.
Even (27.23) cannot evaluate a density at zero: a continuous bump can
have vanishing mass and nonvanishing height. A separate physical local
limit would convert by (27.20) to
$K_\infty(U)=e^{-dU/8}J_\infty/[2\sqrt{2\pi dU}]$ at the equal prior.

### 27.6. An auditable independent comparison through the first correction

Let $a_H$ repeat $\widehat x_j$, and write $Q_H=M\widehat x_j^2$,
$R_H=R(a_H)$ and $\gamma_H=(R_{\rm pass}-R_H)/p(Q_H)$.
The disclosed mixture of $a_H$ and passivity with mass $\alpha/p(Q_H)$
is physically feasible and saturates both actual work chances exactly.

**theorem 27.7 (Independent benchmark error).** For fixed $0<U<T$,
there are constants $C,c,j_0>0$ such that for $j\ge j_0$,

$$
\inf_{a\ {\rm deterministic}}R(a)\ge R_H-Cw^2,\qquad
0\le\gamma_j-\gamma_H\le Cw^2+Ce^{-c/w}\le C'w^2.
\tag{27.27}
$$

Thus the center/passive mixture is within $C\alpha w^2=o(\alpha w)$
of the exact independent optimum in both budget classes, uniformly in
$0<\alpha\le1/2$. This comparison is at the equal prior, for independent
schedules, and does not assert literal finite-row optimality of the center.

Proof. We give the uniform Fourier and Edgeworth details because the
published $O(A)$ continuation estimate cannot yield (27.27).
The two integer vectors in (27.12) have determinant $\pm1$: the elements
$1,L^{-1}$ form a $\mathbb Z$-basis and multiplication by $(-L)^j$ is
unimodular. Hence $(u,v)=(m_0t+n_0y,m_{-1}t+n_{-1}y)\bmod1$ is an exact
Haar-preserving change in the physical joint integral. It is not
independent Haar resampling conditional on $t$. All nonretained Fourier
terms stay in that integral.
Under normalized frozen-action Hellinger probability, $Y=X/A$ satisfies

$$
Y=2a_{j,0}(\theta)\cos(2\pi u+\zeta_0)
 +2a_{j,1}(\theta)\cos(2\pi v+\zeta_1)+O_{C^k}(A),\qquad
\text{density}=1+O_{C^k}(A),
\tag{27.28}
$$

where $a_{j,k}^2=1+\eta_{j,k}^2-2\eta_{j,k}\cos\varphi_{j,k}$.
The weighted shell proof of (27.16) gives every fixed required $C^k$
bound in the transformed coordinates, without treating the large original
frequencies as bounded. Both amplitudes are bounded away from zero,
uniformly over the entire action interval, including zero: their limiting
attenuations are $1/2$ and $\eta<1$. Thus $\min_\theta I_j(\theta)>c>0$.
Small charge is not small per-run information here.
The leading phase function has exactly four nondegenerate critical
points with uniformly invertible Hessians. A small $C^k$ perturbation
preserves this. A partition into Morse neighborhoods and the region of
nonzero gradient, stationary phase in the former and integration by parts
in the latter, yields $|\mathbb E e^{isY}|\le C/(1+|s|)$ uniformly.
Saddles, even with coincident critical values, remain nondegenerate.
For any $\delta>0$, compactness on $\delta\le|s|\le K$ gives a strict
modulus bound below one: equality would force $e^{isY}$ constant on an
interval of values. Choose $K$ large by the decay estimate. Positive
uniform variance and bounded $Y$ give the small-frequency bound. Therefore

$$
\sup_{\theta,|s|\ge\delta}|\mathbb E e^{isY}|\le\rho_\delta<1,\qquad
|\mathbb E e^{itX}|\le e^{-cw t^2}\quad(|At|\le\delta\text{ small}).
\tag{27.29}
$$

These statements concern independent frozen-action increments only.
They exclude a missing lattice continuity correction; moment estimates
alone would not do so. No symmetry of the finite-row law is assumed.

Let $\kappa_q(\theta)$ be the cumulants of normalized Hellinger $X$.
Define exact coefficient functions, with notation distinct from the
source's minimum/maximum rates and from $e_{j,k}$,

$$
\begin{aligned}
\mathfrak a&=(\log m_j+wI_j/8)/w^2,&
\mathfrak b&=\kappa_1/w^2,&
\mathfrak c&=(\kappa_2-wI_j)/w^2,\\
\mathfrak d&=\kappa_3/w^2,&
\mathfrak e&=\kappa_4/w^2,&
|\kappa_5|+|\mathbb EX^5|&\le Cw^3,\quad\mathbb E|X|^6\le Cw^3.
\end{aligned}
\tag{27.30}
$$

All five functions and their first action derivatives are bounded
uniformly. The shell cancellations above, the signed moment estimates
in main (8.3) and the tilt $e^{X/2}$ prove this. In particular the possible
$A^5$ term of the fifth signed moment is $\int(L_1-L_0)^5=0$: five unit
vectors cannot sum to zero. The remaining terms, normalization, tilt and
cumulant products are $O(A^6)=O(w^3)$. The absolute sixth moment follows
from $|X|\le CA$. This improvement, also valid after differentiation,
is essential; an absolute fifth-moment bound would not give the remainder.

For an arbitrary deterministic schedule put $V=w\sum_iI_j(\theta_i)$,
and bar the arithmetic averages of these exact coefficients. Uniformly
over all such schedules $V$ lies in a fixed compact subset of $(0,\infty)$,
since $Mw\to U>0$ and $\min I_j>0$. For
$k(s)=e^{-|s|/2}$, $G(V)=\mathbb Ek(\sqrt V N)$ and $S=\sum_iX_i$,
the exact risk is $(\prod_i m_j(\theta_i))\mathbb Ek(S)/2$. Fourier inversion
$k(s)=(2\pi)^{-1}\int e^{its}(t^2+1/4)^{-1}\,dt$ gives the uniform expansion

$$
\begin{gathered}
R(a)=\mathcal R(V)+w\Psi_j(V,\overline{\mathfrak a},
 \overline{\mathfrak c},\overline{\mathfrak e})+O(w^2),\qquad
\mathcal R(V)=\Phi(-\sqrt V/2),\\
\Psi_j=\frac{U_je^{-V/8}}2
 [\overline{\mathfrak a}G(V)+\overline{\mathfrak c}G'(V)
       +(\overline{\mathfrak e}/6)G''(V)].
\end{gathered}
\tag{27.31}
$$

To justify the remainder despite the kink of $k$ at zero, on
$|t|\le w^{-1/20}$ the cumulant exponent is

$$
\log\mathbb Ee^{itS}=-Vt^2/2+wU_j[
 i\overline{\mathfrak b}t-\overline{\mathfrak c}t^2/2
 -i\overline{\mathfrak d}t^3/6+\overline{\mathfrak e}t^4/24]
 +O(w^2\operatorname{poly}(|t|)).
\tag{27.32}
$$

Use (27.30) through the fifth cumulant and the absolute sixth remainder.
Expand the exponential once; (27.29) bounds the integrated error by
$Cw^2\operatorname{poly}(|t|)e^{-c_Ut^2}$. The odd imaginary terms integrate
to zero at the equal prior. The mass product is
$e^{-V/8}[1+wU_j\overline{\mathfrak a}+O(w^2)]$.
From $w^{-1/20}$ to $\delta/A$, (27.29) makes the tails smaller than
every power of $w$. Beyond $\delta/A$, the physical Fourier integral is
at most $CA\rho_\delta^M$ because $(t^2+1/4)^{-1}$ is integrable; the
Gaussian comparison tail is negligible. This proves (27.31) with a
schedule-uniform $O(w^2)$ error. The coefficient $1/6$ follows because
two $V$ derivatives insert $t^4/4$, whereas the fourth cumulant inserts
$t^4/24$. The mass term contributes $\overline{\mathfrak a}G$.
All needed derivatives of $G$ and $\Psi_j$ are bounded on the positive
variance interval. Constants depend on fixed $U$; no uniformity as
$U\downarrow0$ is asserted.

Put $z^2=M^{-1}\sum_i|\theta_i-\theta_j|^2$ after reflecting negative
actions. By (27.16), $U_jd_j-V$ is comparable to $z^2$, while
$U_jd_j-V_H=O(w^2)$. Since $\mathcal R'$ is negative and bounded away
from zero there, and the coefficient functions are uniformly $C^1$,

$$
R(a)-R_H\ge cz^2-Cwz-Cw^2\ge-C'w^2.
\tag{27.33}
$$

Cauchy–Schwarz bounds coefficient-average differences by $C(z+w)$;
variance differences contribute $O(z^2+w^2)$, absorbed because $z$ is
bounded. This permits heterogeneous schedules and exceptional actions,
rather than assuming every action close to the center.
For the ratio, product KL to passivity and Pinsker give
$|R_{\rm pass}-R(a)|\le C\sqrt{wQ(a)}$. The center has positive limiting
gain and $Q_H\ge c/w$, so every schedule with ratio at least $\gamma_H$
also has $Q\ge c/w$, using $p(Q)\ge1/2$. Thus small or zero actions
create no omitted maximizing regime. The ratio extends continuously
by zero at $Q=0$ and has a positive maximizer on the compact schedule set.
For both that maximizer and the center,
$1-p(Q)\le Ce^{-c/w}$. Combine with (27.33) to obtain (27.27).
Since $\alpha/p(Q_H)\le1$, the feasible mixture saturates both chances
with no $\alpha$-independent additive error.

Minimizing mass alone would not prove this comparison. For example,
the auxiliary three-outcome channels
$p_0^A=(81,9,10)/100$, $p_1^A=(9,81,10)/100$ and
$p_0^B=(64,1,35)/100$, $p_1^B=(1,64,35)/100$ have masses $.64,.51$ but
equal-prior risks $.14,.185$. Give both actions $Q=1$ and independent
latent work $1+2Z$; their work denominators coincide. This is a finite
positive-channel warning, not a rotor counterexample or a strict rotor
gap coefficient. The physical estimate (27.27) supplies the required link.

### 27.7. Remaining question, provenance and replay boundary

The exact question is whether the recentered physical tails (27.22)
vanish in the order in (27.23). Recentring removes the deterministic
obstruction and (27.27) controls the independent benchmark mismatch at
$o(\alpha w)$. Neither proves adaptive tail vanishing. A separate local
density smoothing theorem is needed to evaluate the full physical
difference at $\ell=0$. A microscopic transfer through arbitrary latent
signed-work feedback must also retain exceptional mass at order
$\alpha w$; the localization error in (27.10) is too large to discard.
The unrestricted $O(\alpha w)$ upper, matching $K_\infty$ upper and
limit remain open exactly as in (26.19). The original limit order is
$j\to\infty$ at fixed source depth, then depth to infinity; the growing
physical diagonal in Theorem 26.2 remains existential and independent
of $\alpha$. No new effective rate or arbitrary full-depth substitution
is introduced. Proposition 26.3's raw ideal obstruction is unchanged.

This is repo-derived analysis. The original physical-model attribution
remains main §6; the fixed-depth hierarchy, ideal finite mass, ideal
$L^1$ profile and physical growing-depth lower retain their §26 sources.
Conditional Pinsker, latent-work comparison and posterior continuation
are credited inputs; Hellinger conjugation and positive convolution
bookkeeping are standard identities. The added center and quantitative
independent comparison are the separately supplied recentering author's
work, checked by the separately supplied independent audit. The retained
localization and deterministic obstruction have the preceding author's
and auditor's distinct provenance.

The [unchanged recentering proof](../../../replay/rotor-finite-row-recenter-27/author/proof.txt)
and [unchanged independent APPROVE recommendation](../../../replay/rotor-finite-row-recenter-27/audit/review.txt)
are preserved with the [preceding localization proof](../../../replay/rotor-finite-row-recenter-27/attributed/localization-proof.txt)
and [its COMMENT audit and corrections](../../../replay/rotor-finite-row-recenter-27/attributed/localization-audit.txt).
The prior COMMENT is not represented as blanket approval. The present
implementation is one subsequent preparation of those supplied sources,
with no new review vote, Pro call or delegation. The independent audit
recommends approval of the recentering, exact source identities, conditional
tail equivalence and fixed-positive-horizon independent comparison; it
does not approve an adaptive microscopic upper.

Run `python3 -B replay/rotor-finite-row-recenter-27/check_exact.py` from the
published repository. During preparation supply `--repository` pointing
to the existing common Theory checkout. The compact adapter verifies
immutable source and evidence hashes and reruns the preserved author and
independent finite algebra, detuning and Fourier/quadrature diagnostics.
It leaves their original programs unchanged and identifies its transport
adaptations explicitly. Analytic uniformity and all-policy assertions
are proved above and in the preserved proofs; finite diagnostics do not
certify an exact physical argmin, astronomical horizon or policy supremum.

Formalization follows the existing [Requests #1121](https://github.com/the-omega-institute/trureturing-requests/issues/1121).
All new claims remain outstanding. Native scoped ingestion and ordinary
required checks belong to publication; this preparation assigns no new
atom IDs, coverage, settlement, Lean/kernel verification, official
acceptance or numerical $J_\infty$. No literature-priority determination,
new cross-domain physical implication, matrix-holonomy identification or
extension of the completed-run acquisition class is claimed.

## 追加锚（本行以下为增补区）
