# Joint rare signed-work feedback for two Langevin rotors

> Theory companion prepared 2026-12-01 in generic-v1 format.

The work of a boundary impulse is the instantaneous energy change,
even when a Gibbs reset immediately removes its effect on the second
window. With a separate chance budget in each arm, the best use of rare
impulses is governed by the amount of observation time left when the
controller acts. The joint limit below gives the sharp first-order gain
over the exact passive experiment and a policy that spends both chance
budgets exactly.

## 1. Hamiltonian, Gibbs reset and noisy position records

**Definition 1.1 (The physical experiment).** Two unit-inertia rotors have
angles $q_1,q_2 \in \mathbb T=\mathbb R/\mathbb Z$, momenta $p_1,p_2$ and
Hamiltonian $H=(p_1^2+p_2^2)/2$. With $\omega=-d(p_1\,dq_1+p_2\,dq_2)$,
diagonal rotations have momentum map $p_1+p_2$. Fix its value $P$ and
write $\theta=q_1-q_2$ and $y=(p_1-p_2)/2$. The canonical one-form on the
level is $(y+P/2)d\theta+P\,dq_2$, so quotienting the diagonal circle
gives $d\theta\wedge dy$ and $H_P=y^2+P^2/4$. The angular velocities are
$\dot q_i=p_i$. At inverse temperature $\beta>0$ and friction
$\gamma_j>0$, the increments of $p_1,p_2$ due to the thermostat are
opposite. Taking the increment of $p_1$ to be
$-\gamma_j y\,dt+\sqrt{\gamma_j/\beta}\,dB_t$ gives

$$
d\theta=2y\,dt\pmod 1,\qquad
dy=-\gamma_j y\,dt+\sqrt{\gamma_j/\beta}\,dB_t,\qquad
\sigma^2=\frac1{2\beta}.
$$

Each run starts with an independent Haar relative angle and a Gibbs
momentum $N(0,\sigma^2)$. There are two adjacent windows of physical
length $\ell_j=c_0/\gamma_j$, where $c_0>0$ is fixed. At the boundary, let
$Z=y_{\ell_j-}/\sigma$. The controller reads the first window and
chooses $x\in[-\sqrt b,\sqrt b]$ for a fixed $b>0$. Apply impulses
$(+\sigma x,-\sigma x)$ to $(p_1,p_2)$, then apply the arm's boundary
rule. Arm $h=0$ replaces $y$ by an independent Gibbs draw at fixed
$P$, with angle continuous. Arm $h=1$ continues the shifted trajectory.
The impulse changes $H_P$ by $\sigma^2 W_i$, where

$$
W_i=x_i^2+2x_i Z_i,\qquad
W_{\rm tot}=\sum_i W_i,\qquad Q=\sum_i x_i^2.                 \tag{1}
$$

The pre-reset energy difference is used in both arms. Since $\sigma^2>0$,
strict positivity of $W_{\rm tot}$ is strict positivity of the total
mechanical impulse work.

The stationary OU covariance is $\sigma^2e^{-\gamma_j|t-s|}$. The
unforced physical window increments are integrals of $2y$. Integrating
on a square for the variance and on the two adjacent windows for
the cross-covariance gives

$$
V_j=\frac{8\sigma^2}{\gamma_j^2}(c_0-1+e^{-c_0}),\qquad
K_j=\left[\frac{2\sigma(1-e^{-c_0})}{\gamma_j}\right]^2 .
\tag{2}
$$

Their covariance is $hK_j$. Their covariances with the pre-impulse $Z$
are $\sqrt{K_j}$ and $h\sqrt{K_j}$ by integration up to and away from
the boundary. The continued impulse contributes
$2\sigma x\int_0^{\ell_j}e^{-\gamma_j s}\,ds=\sqrt{K_j}x$ to the second
lift in arm 1. In arm 0 the Gibbs refresh removes that contribution.

Put $L=1+\sqrt2$, $L'=1-\sqrt2=-1/L$, $\Delta=L-L'$ and $g=4\pi^2$.
Fix $\kappa>0$ and choose $\gamma_j$ by $K_j=\kappa L^{-2j}$.
For a positive design parameter $r_j$ as in Definition 2.1, the
quadratic form of the reset covariance $\Sigma_j$ at a frequency
$\xi=(m,n)^{\mathsf T}$ is

$$
\xi^{\mathsf T}\Sigma_j\xi=
j\left[r_j L^{2j}(n-mL)^2+r_j^{-1}L^{-2j}(n-mL')^2\right].
\tag{3}
$$

The vectors $(-L,1)$ and $(-L',1)$ are orthogonal. For large $j$
the lesser eigenvalue of $\Sigma_j$ is
$(1+(L')^2)j r_j^{-1}L^{-2j}$. Since $V_j=O(L^{-2j})$, the matrix
$\Gamma_j=\Sigma_j-V_j I$ is positive definite, including throughout
the specified moving tie. To realize it with actual position errors,
draw $(N_1,N_2)\sim N(0,\Gamma_j)$ independently of the rotor. Draw a
nondegenerate Gaussian $E_0$ independently of the pair and the rotor.
Add errors
$(E_0,E_0+N_1,E_0+N_1+N_2)$ to the three sampled positions, modulo one.
Write $U$ for the initial noisy position and $Y_1,Y_2$ for the
successive differences modulo one. The three positions and the
triple $(U,Y_1,Y_2)$ determine each other. The independent initial Haar
angle makes $U$ independent of all lifts, momenta and position errors.

Writing $(T_1,T_2^0)$ for the unforced noisy lifts, $J$ for the two-by-two
coordinate swap and $e_2=(0,1)^{\mathsf T}$, we have

$$
C_h=\operatorname{Cov}_h(T_1,T_2^0)=\Sigma_j+hK_jJ,\qquad
v_h=\operatorname{Cov}_h\big((T_1,T_2^0)^{\mathsf T},Z\big)
    =\sqrt{K_j}(1,h)^{\mathsf T}.
\tag{4}
$$

For fixed $x$ the observed pair is
$(T_1,T_2^0+h\sqrt{K_j}x)\bmod 1$. Its Gaussian lift, conditional on
$Z=z$, has mean $v_h z+h\sqrt{K_j}x e_2$ and covariance
$C_h-v_hv_h^{\mathsf T}$. The two arms have identical passive
single-window marginals. In particular the interim readout $(U,Y_1)$
has exactly the same law in both arms, independently of the available
history. Its first-window density is independent of the action.

**Definition 1.2 (Policies, risk and chance budgets).** A single arm
$h\in\{0,1\}$ governs the entire row, with equal prior probabilities.
Conditional on the arm, all runs have fresh independent preparations,
driving noises and position errors. A single causal policy uses any
observed history, including $(U_i,Y_{1,i})$ on the current run, and
independent randomization. It chooses $x_i$ before $Y_{2,i}$ and sees
only the wrapped position records and its own choices and
randomization. The Bayes risk is the probability of a wrong arm
decision. An observation-independent schedule fixes all actions by
a seed independent of the physical observations, with the seed
available to the decoder. The run cap is the deterministic integer
$M_j$. The two constraints are

$$
\mathbb P_0(W_{\rm tot}>0)\le\alpha_j,\qquad
\mathbb P_1(W_{\rm tot}>0)\le\alpha_j.                         \tag{5}
$$

Denote by $R_j^{\rm pass}$ the exact Bayes error of $M_j$ zero-kick
runs. Write $R_j^{\rm fb}$ and $R_j^{\rm ind}$ for the infima under
(5) for the causal policies and observation-independent schedules,
respectively. For the converse a shorter rule can be padded with zero
kicks and its decoder given the extra observations. We can also
reveal the independent seed realizing the action kernels as
measurable decision functions of the observed history and independent
uniforms. Both disclosures can only decrease risk. The attaining
controllers use an available independent Haar readout and the Bayes decoder.

## 2. Pell characters and the information rate

**Definition 2.1 (Design and rate).** For a lattice point
$z\in\mathbb Z[\sqrt 2]$ with real embeddings $(u,v)$ define
$\mathfrak q_r(z)=ru^2+r^{-1}v^2$. The designs and amplitude coefficients
are as follows.

- For fixed $r_j=r\in[1,L^2]\setminus\{L\}$ use $S=\{k\}$ with $k=0$
  for $r<L$ and $k=-1$ for $r>L$. Set $\mu=\mathfrak q_r(L^k)$ and $a_k=1$.
- For $r_j=L\exp(\zeta/j+o(j^{-1}))$ with $\zeta\in\mathbb R$ fixed,
  use $S=\{0,-1\}$, $\mu=2\sqrt2$, $a_0=e^{-g\zeta}$ and
  $a_{-1}=e^{g\zeta}$. The exact tie $r_j=L$ uses $\zeta=0$.

Set $A_j=e^{-gj\mu/2}$ and $w_j=A_j^2$, with the specified fixed
$\mu$ also used in the moving tie. Define

$$
\begin{aligned}
\eta_k&=\exp\!\left(-g\kappa L L^{-2k}/\Delta^2\right),&
\omega_k&=2\pi\sqrt\kappa\, L L^{-k}/\Delta,\\
F(q)&=2\sum_{k\in S}a_k^2
       \left[1+\eta_k^2-2\eta_k\cos(\omega_k\sqrt q)\right],
       &&0\le q\le b,\\
c&=F(0),& d&=\max_{0\le q\le b}F(q).
\end{aligned}                                                \tag{6}
$$

At the tie the same physical kick enters both phase terms. Off tie a
maximizer is $q^\dagger=\min(b,\pi^2/\omega_k^2)$. In all cases
$0<c<d$ since $0<\eta_k<1$ and the right derivative
$F'(0)=2\sum_{k\in S}a_k^2\eta_k\omega_k^2$ is positive. Any
maximizer $q^\dagger$ is positive.

**Lemma 2.2 (Uniform likelihood estimates at the interim readout).**
For an action $x$ and $Y_1=t$, let $p_{h,j}^x(\,\cdot\mid t)$ be
the conditional density of $Y_2$ on the normalized circle. There are
constants $C,\lambda>0$ and a sequence $\rho_j\to0$ such that uniformly
over $t$, $|x|\le\sqrt b$ and $h\in\{0,1\}$,

$$
\begin{aligned}
|p_{h,j}^x-1|&\le CA_j,&
|p_{h,j}^x-p_{h,j}^0|&\le CA_j|x|,&
D_{\rm KL}(p_{h,j}^x\Vert p_{h,j}^0)&\le Cw_jx^2,\\
|X|&\le C\sqrt{w_j},&
\mathbb E_h X&=(2h-1)w_jF(x^2)/2+O(w_j\rho_j),&
\mathbb E_h X^2&=w_jF(x^2)+O(w_j\rho_j),
\end{aligned}                                                \tag{7}
$$

where $X=\log(p_{1,j}^x/p_{0,j}^x)$ and the expectations condition on
the interim history and chosen action. One can take
$\rho_j=A_j+e^{-\lambda j}+L^{-2j}$ for fixed $r$, including the
exact tie. For a moving tie add
$j^{-1}+|j\log(r_j/L)-\zeta|$.

Proof. The substitution $z=(-L)^j(n-mL)$ is a bijection on
$\mathbb Z[\sqrt2]$. Set $u_{\rm old}=(-L)^{-j}u$ and $v_{\rm old}=L^j v$.
Then

$$
m=(v_{\rm old}-u_{\rm old})/\Delta,\qquad
n=(L v_{\rm old}-L' u_{\rm old})/\Delta.
$$

The reset form is $j\mathfrak q_{r_j}(z)$, and
$\sqrt{K_j}(|m|+|n|)\le C\sqrt{\mathfrak q_{r_j}(z)}$.
The covariance corrections $2hK_jmn$ and $-K_j(m+hn)^2$ are each
$O(\mathfrak q_{r_j}(z))$ uniformly. The moving design changes
$j\mathfrak q_L(z)$ by $O(\mathfrak q_L(z))$. These observations
also give positive definite conditional covariances for sufficiently
large $j$.

The nonzero integral norm $uv$ gives $\mathfrak q_r(z)\ge 2|uv|$,
at least $4$ for nonunits. For a unit, multiply by a power of $L$ and
a sign to arrange $1\le u<L$, $|v|\le1$. Writing the reduced unit as
$n-mL$ gives $m=(v-u)/\Delta\in\{-1,0\}$. If $m=0$ the unit is 1.
If $m=-1$ then $n=-1$, giving $\sqrt2$ of norm $-2$. Hence the units
are precisely $\pm L^k$, on which
$\mathfrak q_r(L^k)=2\cosh(\log r+2k\log L)$. Its minimum is at most
$2\sqrt2$ for the given range and occurs precisely at the pairs in
Definition 2.1 for the limiting fixed form. There is a positive gap
$\delta$ to all other nonzero lattice points since bounded ellipses
contain finitely many points.

For a Gaussian lift with mean $\mathbf m$ and covariance $C_0$, the
periodized density has Fourier coefficient
$\exp(-g\xi^{\mathsf T} C_0\xi/2-2\pi i\,\xi^{\mathsf T}\mathbf m)$.
This follows by partitioning Euclidean space into lattice translates
and integrating the Gaussian characteristic function. For the
unconditional and conditional covariances in (4), the sums of the
nonconstant coefficients in absolute value, also with any fixed
polynomial weight in the limiting form $\mathfrak q$, are $O(A_j)$.
Indeed, factor out $e^{-g\mathfrak q(z)}$ from the bound
$\exp[-g(j-C)\mathfrak q(z)/2]$. Sum that factor with the polynomial
weight and bound the remaining exponent at $\mu$, or at $\mu+\delta$
when the retained pairs are removed. The latter bound is
$O(A_j e^{-\lambda j})$. Both bounds hold for arbitrary mean shifts,
including every conditional $Z$ value.

For the retained pair $\pm L^k$, the scaled reset amplitude is
$a_{j,k}=\exp[-gj(\mathfrak q_{r_j}(L^k)-\mu)/2]$.
At the moving tie, with $s=\log(r_j/L)$, the two values are
$2\sqrt2\cosh(s)\pm2\sinh(s)$, with plus for $k=0$.
This yields $a_{j,k}\to a_k$ with error
$O(j^{-1}+|j s-\zeta|)$. The inverse frequency formulas give

$$
K_j mn\longrightarrow \kappa L L^{-2k}/\Delta^2,\qquad
\sqrt{K_j}|n|\longrightarrow \sqrt\kappa\,L L^{-k}/\Delta
$$

with errors $O(L^{-2j})$. In particular the retained $n$ are eventually
nonzero, with distinct absolute values at the tie.

Integrating over the second coordinate therefore makes the common
first-window density $f_1(t)=1+O(A_j e^{-\lambda j})$. The conditional
density is the frozen-action joint density divided by $f_1(t)$.
Sequential sampling gives this kernel also at $x$ chosen from the
current first window. At fixed $t$, the leading coefficients of the
conditional density difference in the $n$ modes are

$$
\frac{A_j a_{j,k}}{f_1(t)}
  \big[\exp(-gK_j mn-2\pi i n\sqrt{K_j}x)-1\big]e^{2\pi i mt}
$$

and their conjugates. Orthogonality on the second circle eliminates
all cross terms at each $t$. Squaring and integrating yields $w_jF(x^2)$
up to the errors in (7). Differentiating the action phase inserts
$2\pi |n|\sqrt{K_j}$, controlled by the weighted sum. This gives the
density difference bound to $x=0$. The relative entropy bound follows
by the integrated squared difference divided by $p_{h,j}^0$.
In arm 0 the action leaves the observation kernel equal to the passive
one exactly.

Write $u_0=p_{1,j}^x/p_{0,j}^x-1$. It has conditional mean zero under
arm 0 and second moment $w_j(F(x^2)+O(\rho_j))$. Use
$\log(1+u_0)=u_0-u_0^2/2+O(|u_0|^3)$ under arm 0 and tilt by $1+u_0$
under arm 1 to obtain the remaining estimates. $\square$

## 3. The joint first-order threshold

**Theorem 3.1 (Sharp signed-work gains).** In Definitions 1.1, 1.2 and
2.1, let $M_jw_j\to T$ for $0<T<\infty$. Take any sequence
$\alpha_j>0$ with $\alpha_j\to0$. Put

$$
R(s)=\Phi(-\sqrt{s}/2),\qquad
G(u)=R(cu)-R(du),\qquad
u_*=\frac{4\log(d/c)}{d-c},
$$

where $\Phi$ is the standard normal distribution function. Then

$$
\begin{aligned}
\lim_{j\to\infty}\frac{R_j^{\rm pass}-R_j^{\rm fb}}{\alpha_j}
 &=\max_{0\le u\le T}G(u)=G(\min\{T,u_*\}),\\
\lim_{j\to\infty}\frac{R_j^{\rm pass}-R_j^{\rm ind}}{\alpha_j}
 &=G(T).
\end{aligned}                                                \tag{8}
$$

The feedback coefficient is strictly larger exactly when $T>u_*$.
For such $T$, $R_j^{\rm ind}-R_j^{\rm fb}
=\alpha_j[G(u_*)-G(T)+o(1)]>0$ for all sufficiently large $j$.
Both coefficients are attainable by physical policies with
$\mathbb P_h(W_{\rm tot}>0)=\alpha_j$ for each $h$ in all sufficiently
large rows. At exactly zero tolerance every feasible policy has only
zero impulses almost surely in either arm for all sufficiently
large $j$. Equality of the first-order coefficients for $T\le u_*$
permits finite-row differences of order $o(\alpha_j)$.

### Proof of Theorem 3.1

Fix a policy and condition on the full wrapped transcript and the
independent seed in a fixed arm. On fixed transcript coordinates all
actions are determined numbers, although the action functions may
use the current first window. Given all latent $Z_i$, the density
factors across runs into the conditional wrapped densities from (4)
at those actions. In each run the first coordinate is drawn before
the action and its conditional density given $Z_i$ is action-independent.
This justifies the product by sequential sampling. The Haar positions
have independent constant density. Integrating against the product
standard normal measure $\nu^{M_j}$ normalizes each factor by the
corresponding frozen-action marginal. Thus the posterior density of the
latent vector relative to $\nu^{M_j}$ is $D_h=\prod_i d_{h,i}$, where
$\int d_{h,i}\,d\nu=1$. Both the conditional and unconditional wrapped
densities differ from one by at most $CA_j$ by the Fourier bound.
Their ratio satisfies $|d_{h,i}-1|\le CA_j$ uniformly over the
transcript and all real values of the latent coordinate.

For a factor $d=1+v$ with $\int v\,d\nu=0$,
$\int d^2\,d\nu\le1+Cw_j$ and $\int d^{-1}\,d\nu\le1+Cw_j$.
The second inequality uses $1/(1+v)=1-v+v^2/(1+v)$.
Since $M_jw_j$ is bounded, there is one constant $C_1$ with
$\int D_h^2\,d\nu^{M_j}\le C_1$ and
$\int D_h^{-1}\,d\nu^{M_j}\le C_1$ for every transcript and each arm.
For any latent event $B$, Cauchy–Schwarz gives

$$
\nu^{M_j}(B)^2/C_1
\le\mathbb P_h(B\mid\mathrm{transcript},\mathrm{seed})
\le\sqrt{C_1\nu^{M_j}(B)}.                                    \tag{9}
$$

For the lower bound apply the inequality to
$\sqrt{D_h}\,D_h^{-1/2}$ on $B$.

With the actions fixed under the reference product measure, (1) has
law $N(Q,4Q)$ if $Q>0$ and is exactly zero at $Q=0$. For $Q>0$ its
reference positive probability is $\Phi(\sqrt Q/2)\ge1/2$ and its
nonpositive probability is at most $e^{-Q/8}$. Applying (9) gives a
conditional chance lower bound $1/(4C_1)$ on $Q>0$ and a conditional
nonpositive probability at most $\sqrt{C_1}e^{-Q/16}$ there. Each arm
of a feasible policy therefore satisfies

$$
\mathbb P_h(Q>0)\le4C_1\alpha_j,\qquad
\mathbb P_h(Q>H)\le
\frac{\alpha_j}{1-\sqrt{C_1}e^{-H/16}}                         \tag{10}
$$

for $H$ with positive denominator. The first inequality proves the
assertion at exactly zero tolerance. The conditional comparison retains
a multiplicative bound at arbitrary $\alpha_j$, including
$\alpha_j\ll w_j$.


For a posterior $p=\mathbb P(h=1\mid\text{prefix})$, define

$$
\phi_p(l)=\min(1-p,p e^l),\qquad
B_p(s,l)=\mathbb E\phi_p(l+\sqrt{s}N-s/2),\qquad N\sim N(0,1).
$$

If $L_n$ is the exact log likelihood of $n$ continuation runs
starting at $L_0=0$, the conditional Bayes error is
$\mathbb E_0\phi_p(L_n)$. This follows by integrating the smaller
of the two posterior-weighted likelihoods. The common first-window
kernel contributes likelihood factor one. The same is true when the
current first window is already fixed at the continuation prefix,
and (7) remains uniform at that value.

The functions $\phi_p$ are uniformly bounded by one and
one-Lipschitz in $l$. The Gaussian semigroup satisfies
$\partial_s B_p=(\partial_{ll}B_p-\partial_l B_p)/2$ and
$\partial_s B_p\le0$. The latter follows by applying Jensen to
the concave map $z\mapsto\min(1-p,pz)$ and the independent
mean-one exponential likelihood increment. The same argument gives
$B_p(\epsilon,l)\le\phi_p(l)$. Independent Gaussian increments also
give

$$
|B_p(s+\epsilon,l)-B_p(s,l)|\le\sqrt\epsilon+\epsilon/2 .
\tag{11}
$$

On a bounded time interval with lower endpoint $\epsilon\in(0,1]$,
the spatial derivatives through order three are bounded by
$C\epsilon^{-3/2}$, and the mixed derivative $\partial_{sl}$ and
second time derivative are bounded by $C\epsilon^{-2}$.
These bounds follow by integrating $\phi_p$ against the corresponding
Gaussian kernel derivatives and using their $L^1$ norms.

With $s_i=\epsilon+(n-i)d w_j$ and likelihood $L_i$ after $i$ runs,
expand $B_p(s_{i+1},L_i+X)$ about $(s_i,L_i)$. Under arm 0 the
conditional change, by (7), equals

$$
w_j(F(x^2)-d)\partial_s B_p(s_i,L_i)
   +O\!\left(w_j(\rho_j+\sqrt{w_j})/\epsilon^2\right).
\tag{12}
$$

The remainder follows from $\mathbb E|X|^3=O(w_j^{3/2})$ and from
the second time and mixed terms of order $O(w_j^2+w_j^{3/2})$
before the derivative bound. Condition first on the interim
observation and action, then average when either is unrevealed.
The leading term in (12) is nonnegative. Telescoping and (11)
give a lower bound $B_p(ndw_j,0)-O(\delta_j)$ on the error of any
continuation, where
$\delta_j=(\rho_j+\sqrt{w_j})^{1/5}$ follows by choosing
$\epsilon=(\rho_j+\sqrt{w_j})^{2/5}$. The comparison holds uniformly
in $p$, histories and $n\le M_j$. For constant $x=\sqrt{q^\dagger}$
the drift term vanishes, giving equality up to $O(\delta_j)$.
For zero actions the same calculation with $c$ in place of $d$
gives equality up to $O(\delta_j)$ with $B_p(ncw_j,0)$. Thus

$$
B_p(ncw_j,0)-B_p(ndw_j,0)+O(\delta_j)
\tag{13}
$$

bounds the remaining improvement over the exact passive continuation
and gives the actual improvement up to $O(\delta_j)$ for constant
maximal-rate kicks.

To evaluate (13), put $p=e^l/(1+e^l)$. Splitting the Gaussian
likelihood integral at the posterior crossing $-l$ yields, for $s>0$,

$$
B_p(s,0)=(1-p)\Phi((l-s/2)/\sqrt{s})
          +p\Phi((-l-s/2)/\sqrt{s}).
$$

The weighted normal densities of the two terms are equal at the
crossing. Differentiating gives

$$
-\partial_sB_p(s,0)=
\frac{\exp(-s/8-l^2/(2s))}{4\sqrt{2\pi s}\cosh(l/2)}.
\tag{14}
$$

Integrating from $cu$ to $du$ shows that the gain at $u>0$ is maximized
at $l=0$, strictly against every finite $l\ne0$. The endpoint priors
$p=0,1$ have zero gain. At $p=1/2$ one has $B_{1/2}(s,0)=R(s)$, so
the maximal gain is $G(u)$. The derivative for $u>0$ is

$$
G'(u)=
\frac{\sqrt d\,e^{-du/8}-\sqrt c\,e^{-cu/8}}{4\sqrt{2\pi u}}.
\tag{15}
$$

It is positive up to $u_*$ and negative after it. Continuity at zero
gives the stated maximum on $[0,T]$.

Now take a feasible rule, with the same action and trigger functions
defined on each possible transcript and seed. Set $H_j=w_j^{-1/2}$.
An auxiliary controller evaluates the original action requests on
its own observations and stores the running sum of their squared
sizes. It uses zero physical actions before the first request that
would make the running sum exceed $H_j$. It executes that request
and all later requests. Any internal record of the requested actions
can be generated from the seed and the observations. The trigger
fires before the corresponding second-window readout. On the
original transcript the trigger event is exactly $Q>H_j$.

Let $E$ be the event of making a first nonzero request at some run.
The original and auxiliary laws have the same probability $p_h$
of $E$ in arm $h$, because the physical prefix up to that request is
passive in both. Their restrictions to $E^c$ coincide. Along each
original transcript, the erased charges total at most $H_j\mathbf1_E$.
The chain rule for relative entropy, applied to the kernels in (7)
at those transcript coordinates, then gives

$$
D_{\rm KL}(P_h^{\rm orig}\Vert P_h^{\rm aux})
    \le Cw_j H_j p_h .
$$

Here the laws include the seed and all window observations. For
$p_h>0$, disintegrate on $E$ and $E^c$ and apply Pinsker on $E$.
For $p_h=0$ the laws coincide. In either case (10) yields

$$
\|P_h^{\rm orig}-P_h^{\rm aux}\|_{\rm TV}
 \le C p_h\sqrt{w_jH_j}
 =O(\alpha_j w_j^{1/4})=o(\alpha_j).
\tag{16}
$$

The localization on the common event $E$ preserves the factor
$\alpha_j$ in the change of measure.

By (10) and (16), the auxiliary trigger has probability at most
$\alpha_j(1+o(1))$ separately under $h=0$ and $h=1$. Its stopped
prefix, including the triggering first window, has the same
measure as evaluating the trigger on a fully passive transcript.
Indeed all second-window kernels strictly before the trigger are
passive. On no trigger the two full transcript measures agree.
Thus conditional on a trigger prefix there is a common posterior,
and if $n$ runs remain including the trigger run, (13) gives conditional
gain at most $G(nw_j)+O(\delta_j)$. The mixture mass of these
prefixes is at most $\alpha_j(1+o(1))$. Integrating against it gives
auxiliary gain at most
$\alpha_j[\max_{0\le u\le T}G(u)+o(1)]$, since $M_jw_j\to T$.
The mean of the two arm TV bounds in (16) bounds the difference
of the optimal Bayes risks for the two transcript experiments,
because the decision loss lies in $[0,1]$. This proves the
unrestricted upper bound on gain, uniformly over feasible policies.

For an observation-independent schedule, condition on the seed,
which fixes all kicks and leaves the passive reference risk
$R_j^{\rm pass}$ unchanged. On $Q=0$ the gain is zero. For
$0<Q\le H_j$, the summed relative entropies to passive and Pinsker
bound the conditional gain by $C\sqrt{w_jH_j}$, and the seed mass
of these schedules is $O(\alpha_j)$ by (10). For $Q>H_j$ the seed
mass is at most $\alpha_j(1+o(1))$, again by (10). Applying (13)
from the equal prior bounds the conditional gain there by
$G(M_jw_j)+O(\delta_j)$. This proves the independent upper bound
in (8).

To attain the two bounds, use a constant $x=\sqrt{q^\dagger}$ on
each of $n_j$ activated runs and zero actions elsewhere. Use only
a record independent of their momenta to decide activation.
Conditional on activation, the $Z_i$ of those runs are independent
standard normals in either arm. Therefore for
$Q_j=n_jq^\dagger>0$ the exact positive-work probability on
activation is $p_{Q_j}=\Phi(\sqrt{Q_j}/2)$ in both arms. With
no activation the work is exactly zero. In all the constructions
$n_jw_j$ has a strictly positive limit, so $Q_j\to\infty$ and
$0<1-p_{Q_j}\le e^{-Q_j/8}$. Exact saturation requires
activation probability $\alpha_j/p_{Q_j}$ in both arms.

For $T\le u_*$ take $n_j=M_j$ and use an independent coin with
that probability, for instance a threshold on the first Haar
readout $U_1$. The coin is independent of the momenta in all runs.
The initial posterior is $1/2$, and (13) gives gain
$\alpha_j[G(T)+o(1)]$ relative to $R_j^{\rm pass}$.
For the observation-independent optimum use the same construction
for every $T>0$, with an external independent seed fixing the
schedule before any observations.

For feedback at $T>u_*$, let $t_*=T-u_*>0$ and take
$k_j=\lfloor t_*/w_j\rfloor$ completed passive runs, followed
by $n_j=M_j-k_j$ available runs. Compute the exact passive-prefix
log likelihood $\Lambda_j$ by summing
$\log(p_{1,j}^0(Y_{2,i}\mid Y_{1,i})/p_{0,j}^0(Y_{2,i}\mid Y_{1,i}))$
over the completed runs. Under each fixed arm the passive
per-run increments are independent, bounded by $C\sqrt{w_j}$,
and have the moments (7). Their means sum to $(2h-1)ct_*/2+o(1)$
and their variances sum to $ct_*+o(1)$. The Lindeberg central
limit theorem gives

$$
\Lambda_j\ \xrightarrow{\rm law}\
N\big((2h-1)ct_*/2,ct_*\big)\quad\text{in arm }h .
\tag{17}
$$

At a fixed radius $e>0$ define
$A_+=\{e/2<\Lambda_j<e\}$ and
$A_-=\{-e<\Lambda_j<-e/2\}$. Both have probability bounded
away from zero in both arms for large $j$. Exact likelihood
tilting, $dP_1/dP_0=e^{\Lambda_j}$ on the prefix, gives positive
imbalances $\Delta_+=P_1(A_+)-P_0(A_+)$ and
$\Delta_-=P_0(A_-)-P_1(A_-)$ bounded below for this fixed $e$.
Use acceptance weights

$$
a_+=\min(1,\Delta_-/\Delta_+),\qquad
a_-=\min(1,\Delta_+/\Delta_-).
$$

Because $a_+\Delta_+=a_-\Delta_-$, the weighted mass
$m_j=a_+P_h(A_+)+a_-P_h(A_-)$ is identical in both arms and
bounded below for fixed $e$. From the grid $1,1/2,\ldots,1/j$,
take the smallest radius $e_j$ for which both imbalances are
positive and the resulting mass satisfies $m_j\ge2\alpha_j$.
Every fixed grid radius qualifies eventually, so the chosen
radii exist for large $j$ and tend to zero. This selection uses
exact prefix probabilities at finite $j$, with (17) needed
only for fixed radii.

On $A_\pm$ activate with probability
$a_\pm\alpha_j/(p_{Q_j}m_j)$, using an independent Haar readout
as a uniform coin. The factor is at most one because
$p_{Q_j}\ge1/2$ and $m_j\ge2\alpha_j$. For example $U_1$ in
the passive prefix is independent of $\Lambda_j$ and of the
future momenta. This construction makes each activation
probability exactly $\alpha_j/p_{Q_j}$. The posterior on
activation is uniformly $1/2+o(1)$ since
$|\Lambda_j|\le e_j$ and the coin supplies a common likelihood
factor. Also $n_jw_j\to u_*$. Comparing exact finite-row
conditional risks after the same passive prefix gives gain
$G(u_*)+o(1)$ on activation by (13) and continuity of $B_p(s,0)$.
On the other branch the continuation is passive. The mixture
gain is $\alpha_j[G(u_*)+o(1)]$, with exact work probabilities
in both arms. Passive rules suffice for the finitely many rows
before the constructions are feasible. This proves (8),
attainment and the strict boundary. $\square$


## 4. The finite passive risk and an explicit counterexample

**Proposition 4.1 (Exact centering condition).** Under Theorem 3.1,
centering either normalized gain at $R(cT)$ gives the same limit
if and only if $R_j^{\rm pass}-R(cT)=o(\alpha_j)$. The run-cap
condition alone permits divergence in either direction after
this substitution, even in the fixed design $r=1$.

Proof. The change in the normalized gain is exactly
$(R(cT)-R_j^{\rm pass})/\alpha_j$, proving the equivalence.
For the counterexample fix $r=1$, all physical parameters, any
$T>0$, and take

$$
M_j=\left\lfloor\frac{T+1/j}{w_j}\right\rfloor,\qquad
\alpha_j=j^{-2}.
\tag{18}
$$

Here $\mu=2$ and $w_j=e^{-2gj}$. In (12) the fixed-design
$\delta_j$ is exponentially small. The passive comparison then
gives $R_j^{\rm pass}=R(cM_jw_j)+O(e^{-a j})$ for some $a>0$.
The floor changes $M_jw_j$ by at most $w_j$. Taylor expansion at
$cT>0$ gives

$$
R_j^{\rm pass}-R(cT)=\frac{cR'(cT)}j+O(j^{-2}),\qquad
R'(s)=-\frac{e^{-s/8}}{4\sqrt{2\pi s}}.
\tag{19}
$$

Thus the gain from $R(cT)$ divided by $\alpha_j$ tends to $+\infty$
for either policy class, with leading term $-cR'(cT)j$. Replacing
$T+1/j$ by $T-1/j$ for all sufficiently large $j$ makes it diverge
to $-\infty$. In both rows the work and noise laws remain those of
the physical experiment and $M_jw_j\to T$. $\square$

## 5. A physical example on both sides of the threshold

**Example 5.1 (A strict gain with realized work).** Take $P=0$,
$\beta=2$, $c_0=1$, $r=1$ and

$$
\kappa=\frac{\Delta^2\log 2}{gL},\qquad
b=\frac{\pi^2}{L\log 2},\qquad
\gamma_j=\frac{1-e^{-1}}{\sqrt\kappa}L^j .
\tag{20}
$$

Then $\sigma=1/2$, the physical windows have length $1/\gamma_j$,
and (2) gives $K_j=\kappa L^{-2j}$ and
$V_j=2e^{-1}\gamma_j^{-2}$. For this design the smaller eigenvalue
of $\Sigma_j$ is $(1+(L')^2)jL^{-2j}$ for $j\ge1$. The inequality
$2e^{-1}\kappa/(1-e^{-1})^2<1+(L')^2$ gives $\Gamma_j\succ0$
already at $j=1$. Use the position errors in Definition 1.1
with $E_0\sim N(0,1)$. The maximal-rate kick adds
$\sqrt b/2$ to $p_1$ and subtracts it from $p_2$. Its physical signed
work is $(b+2\sqrt b\,Z)/4$ in both arms.

The single off-tie harmonic has $\eta_0=1/2$ and
$\omega_0^2=L\log 2$. Thus $\omega_0\sqrt b=\pi$,
$q^\dagger=b\approx5.89791621872557$, $c=1/2$, $d=9/2$ and
$u_*=\log 9\approx2.19722457733622$. For the horizon $T=2\log9$,
take $M_j=\lfloor 2\log9/w_j\rfloor$. Feedback looks for the
balanced near-zero likelihood event after
$\lfloor\log9/w_j\rfloor$ passive runs and uses the remaining runs
for the constant kick if accepted. The observation-independent
policy draws its activation coin before the row. The two gain
coefficients are

$$
\begin{aligned}
G(\log9)  &\approx0.242163998265850,\\
G(2\log9) &\approx0.216208127589816,\\
G(\log9)-G(2\log9)&\approx0.025955870676034 .
\end{aligned}
$$

Both rules saturate the two separate budgets for all sufficiently
large rows. For the same physical parameters and $T=\log9$ the
time-zero coin attains the common coefficient $G(\log9)$.

**Example 5.2 (The two physical modes at the tie).** Keep the
parameters in (20) and set $r_j=L$. At $j=3$ the sign pairs
corresponding to $1$ and $L^{-1}$ are $\pm(5,12)$ and
$\pm(12,29)$, as follows by substituting into
$z=(-L)^j(n-mL)$. They have different second frequencies.
In the limiting rate $\eta_{-1}=2^{-L^2}$ and
$\omega_{-1}=L\omega_0$. The passive coefficient at the exact
tie is

$$
c=2\big[(1-1/2)^2+(1-2^{-L^2})^2\big]\approx2.430226536146 .
$$

At a moving tie this becomes
$2[e^{-2g\zeta}(1-1/2)^2+e^{2g\zeta}(1-2^{-L^2})^2]$.
The two phases cannot both be odd multiples of $\pi$ because
their ratio is the irrational number $L$. The cap optimization
in (6) uses the whole two-term function.

## 6. Sources and verification

The open-anchor research workspace supplies the underlying two-window
problem (Direction 8). The reduction and thermostat, the Gibbs refresh
and sampling, and the derivation of the impulse work and its units
come from the three model notes below. The derivation of work is in
§§1–2 of the actual-work note.
[Two-rotor reduction and heat memory](../noether-two-rotor-reduced-heat-memory-20261119.txt) ·
[Sampled Gaussian rotor decision](../rotor-memory-sampled-gaussian-decision.txt) ·
[Actual work feedback](../rotor-actual-work-feedback/proof.txt)

The physical lattice and its critical harmonics come from the
singular-noise decision note and §§1–2 of the unrestricted
Pell feedback note.
[Pell singular-noise decision](../rotor-pell-singular-noise-decision.txt) ·
[Unrestricted Pell chance feedback](../rotor-unrestricted-pell-chance-feedback/proof.txt)

This companion adapts the December 1 joint proof and its separately
prepared independent Codex CLI audit. The joint proof establishes
the first-order theorem through the latent density comparison and
the localized causal converse. The audit supplies sharper uniform
estimates, exact simultaneous finite-row saturation, the explicit
centering counterexample and the physical numerical replay. The
replay was rerun during this preparation and reproduced the
likelihood normalization and the coefficients of the worked example.
[Joint proof](../theory-rotor-jacobi-20261201/rotor-joint-rare-work-proof.txt) ·
[Independent audit](../rotor-joint-feedback-independent-20261201/audit.txt)

The published Theory volume *Unified predictive geometry* treats
symplectic reduction, Gibbs prediction and hidden-memory risk in
§§2 and 5. In particular Theorem 5.2 concerns conditional mean-square
risk of a positive-definite quadratic Hamiltonian system with a
linear readout. The present benchmark is binary Bayes error for
wrapped observations of an OU thermostat, including a choice between
Gibbs refresh and continuation and a signed-work chance constraint.
The volume on native long-time phase diffusion uses a conditional
Gaussian periodization in Theorem 58.2, equation (58.3), with a
different hidden height and observation law. These give published
precedents for the physical motivation and the wrapping step.
The actual rotor law and signed-work proof are derived above, giving
an independently stated companion with its own append anchor.
[Unified predictive geometry, §2](https://github.com/the-omega-institute/trureturing-source-theories/blob/2c95b12a079b115718d0e5a9f7efa491c6195e1f/docs/develop/theory/SYMPLECTIC_PREDICTIVE_COMPLETION.md#sec-predictive) ·
[Unified predictive geometry, §5](https://github.com/the-omega-institute/trureturing-source-theories/blob/2c95b12a079b115718d0e5a9f7efa491c6195e1f/docs/develop/theory/SYMPLECTIC_PREDICTIVE_COMPLETION.md#sec-correlation) ·
[Native long-time phase diffusion, §58](https://github.com/the-omega-institute/trureturing-source-theories/blob/2c95b12a079b115718d0e5a9f7efa491c6195e1f/docs/develop/theory/FIB_NATIVE_LONG_TIME_PHASE_DIFFUSION.md#58-the-finite-wrapped-sample-experiment-and-an-attained-upper-bound)

The main trureturing sources identify the matching Fourier convention.
The matrix Gaussian result is
$\mathrm{MatrixGaussian.poisson\_gaussian}$ and the coordinate
periodization result is $\mathrm{CoordinatePoisson.tsum\_eq\_tsum\_integral}$.
Theorem 3.1 and Proposition 4.1 are prose proofs derived from the
workspace research. Their scope is strict exceedance at zero work
threshold and first order in the joint tolerance. The $\alpha^5$
term in the rare-chance stopping note belongs to the Brownian
problem after taking the physical limit at fixed tolerance.
[Matrix Gaussian Poisson](https://github.com/the-omega-institute/trureturing/blob/2ff121e1d694ee5bf0fd1d60ff44ab6df916713f/D5/S3/Fourier/MatrixGaussianPoisson.lean) ·
[Coordinate Poisson](https://github.com/the-omega-institute/trureturing/blob/2ff121e1d694ee5bf0fd1d60ff44ab6df916713f/D5/S3/Fourier/CoordinatePoisson.lean) ·
[Ordered rare-chance stopping](../rotor-pell-rare-chance-sharp/proof.txt)

## 追加锚（本行以下为增补区）
