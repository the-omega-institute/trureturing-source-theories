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

## 7. Second-order separation at the Pell signed-work threshold

Use Definitions 1.1, 1.2 and 2.1 at the exact tie $r_j=L$ or the
moving tie $r_j=L\exp(\zeta/j+o(j^{-1}))$. Keep the deterministic
run cap $M_j$, the physical kick cap $b$, the equal arm prior and
the strictly positive pre-reset work event in (1) and (5). In each
row fix the tolerance $\alpha_j$ for the full probability
$\mathbb P_h(W_{\rm tot}>0)$ before drawing any policy seed. This
probability integrates over both the seed and the physical draws.
Take any $0<\alpha_j\to0$, with no lower bound relative to $j$ or
$w_j$, and assume $U_j=M_jw_j\to T=4\log(d/c)/(d-c)$.

Let $(u_k,v_k)=(L^k,(L')^k)$ for $k=0,-1$ and let $(m_k,n_k)$ be
the corresponding integer frequency under $z=(-L)^j(n-mL)$.
With $\mu=2\sqrt2$ and $w_j=e^{-g\mu j}$, retain both finite-row
characters in the rate from (6).

$$
\begin{aligned}
a_{j,k}^2&=\exp[-gj(\mathfrak q_{r_j}(L^k)-\mu)],&
\eta_{j,k}&=\exp(-gK_jm_kn_k),&
\omega_{j,k}&=2\pi\sqrt{K_j}|n_k|,\\
F_j(q)&=2\sum_{k=0,-1}a_{j,k}^2
  [1+\eta_{j,k}^2-2\eta_{j,k}\cos(\omega_{j,k}\sqrt q)],\\
c_j&=F_j(0),& d_j&=\max_{0\le q\le b}F_j(q),&
T_j&=\frac{4\log(d_j/c_j)}{d_j-c_j}.
\end{aligned}                                                    \tag{7.1}
$$

The maximization uses the same $q=x^2$ in both terms. The functions
$F_j$ converge uniformly to $F$ in (6), so $(c_j,d_j)\to(c,d)$
with $0<c<d$.
Write $\delta_j=U_j-T_j$, $G_j(u)=R(c_ju)-R(d_ju)$ and

$$
a=\frac{(d-c)\sqrt c\,e^{-cT/8}}{64\sqrt{2\pi T}}.
\tag{7.2}
$$

**Theorem 7.1 (Finite-row threshold).** Under these hypotheses the
exact risk infima satisfy

$$
0\le R_j^{\rm ind}-R_j^{\rm fb}
\le\alpha_j\big[G_j(\min\{U_j,T_j\})-G_j(U_j)+O(e^{-4j})\big].
\tag{7.3}
$$

Along any subsequence on which $\delta_j>0$ and
$e^{-4j}=o(\delta_j^2)$,

$$
R_j^{\rm ind}-R_j^{\rm fb}\sim a\alpha_j\delta_j^2.
\tag{7.4}
$$

The same conclusions hold for the infima with
$\mathbb P_0(W_{\rm tot}>0)=\mathbb P_1(W_{\rm tot}>0)=\alpha_j$
in all sufficiently large rows. For $\delta_j\le0$, (7.3) gives
only the upper order $O(\alpha_j e^{-4j})$.

### 7.1. Uniform continuation and the work converse

For $z=A+B\sqrt2$ one has
$\mathfrak q_L(z)=\mu[(A+B)^2+B^2]$. Its four nonzero points of
energy $\mu$ are $\pm1,\pm L^{-1}$ and the next energy is $2\mu$.
The shift from $j\mathfrak q_L$ to $j\mathfrak q_{r_j}$ and the
covariance corrections in (4) are $O(\mathfrak q_L(z))$ uniformly
on the lattice. Factoring off a summable Gaussian bounds the
nonconstant Fourier sum by $O(A_j)$ and the sum outside the four
points by $O(A_j^2)$, also with fixed polynomial weights. The bound
holds for the Gaussian conditional on every real $Z$, since the
conditional mean only changes phases. The two retained second
frequencies have distinct nonzero absolute values for large $j$
by the inversion formulas of Lemma 2.2. The first marginal is
$1+O(A_j^2)$. Parseval on the second circle at a fixed interim
readout yields (7.1), with the factor two from conjugate frequencies.
In (7), the conditional first and second moments of $X$ now use
$F_j(x^2)$ with errors $O(w_j A_j)$. Indeed the second moment of
$p_{1,j}^x/p_{0,j}^x-1$ under arm 0 is
$w_j[F_j(x^2)+O(A_j)]$, and its first moment vanishes. Expanding
the logarithm and tilting gives the claimed moments. Differentiating
the frozen kernel in $x$ retains the bound
$D_{\rm KL}(p_{h,j}^x\Vert p_{h,j}^0)\le Cw_jx^2$ of Lemma 2.2.

Apply the semigroup in (11)–(13) with $d_j$ and smooth by
$\epsilon=e^{-8j}$. The conditional drift is
$w_j(F_j(x^2)-d_j)\partial_s B_p$, which is nonnegative. It is
zero for a constant maximizing kick. With $c_j$ in place of $d_j$
it is zero for a passive continuation. The per-step Taylor error
is bounded by $Cw_j e^{-20j}\epsilon^{-2}$, using the two moment
bounds, $|X|\le CA_j$ and the Gaussian derivative bounds on
$s\ge\epsilon$. Summing over at most $M_j$ runs and removing the
smoothing costs $O(e^{-4j})$. These comparisons are uniform in
the posterior and in the interim readout if the first window of
the next run has already been observed.

If $u=nw_j$ is the remaining time and $l$ the prefix log odds, the
resulting conditional gain bound is $H_j(u,l)+O(e^{-4j})$ and is
attained to this accuracy by a constant maximizing kick. By (14),

$$
H_j(u,l)=\int_{c_j u}^{d_j u}
\frac{e^{-s/8-l^2/(2s)}}{4\sqrt{2\pi s}\cosh(l/2)}\,ds
\le H_j(u,0)=G_j(u).
\tag{7.5}
$$

The derivative in (15) with $(c_j,d_j)$ shows that $G_j$ increases
up to $T_j$ and decreases thereafter. In a fixed neighborhood of
$(T_j,0)$ the derivatives of $H_j$ through order two are uniformly
bounded. Evenness in $l$ and stationarity in $u$ give
$0\le G_j(T_j)-H_j(u,l)\le C[(u-T_j)^2+l^2]$. Differentiating (15)
at its zero gives $-G_j''(T_j)/2\to a$, so
$G_j(T_j)-G_j(U_j)=(a+o(1))\delta_j^2$.

For the converse, the latent density comparison (9)–(10) applies
with exactly the same physical signed work. In each arm a feasible
policy has $\mathbb P_h(Q>0)\le C\alpha_j$ and
$\mathbb P_h(Q>H)\le\alpha_j/(1-Ce^{-H/16})$ for large $H$.
Set $H=w_j^{-1/2}$. As in the proof of Theorem 3.1, the auxiliary
controller evaluates the original requests on its own records and
physically erases each request before the one that first takes
their cumulative charge above $H$. Compare the laws on the common
space of seed and wrapped readouts. Each decoder reconstructs its
own executed actions there. The first nonzero request event $E$
has common mass $p_h$ in arm $h$, since the prefix through that
request is passive in both laws. Their restrictions to $E^c$ agree.
On original transcripts the erased charge is at most
$H\mathbf1_E$. The conditional kernel bound and the KL chain rule
give $Cw_jHp_h$ on this space. Conditioning on $E$ gives KL at
most $Cw_jH$ if $p_h>0$, hence total variation at most
$Cp_h\sqrt{w_jH}=O(\alpha_jw_j^{1/4})$. At $p_h=0$ the laws agree.

The charge trigger is the event $Q>H$ on the original records. Its
auxiliary mass in each arm is at most
$\alpha_j[1+O(e^{-H/16}+w_j^{1/4})]$. Its stopped-prefix measure
through the triggering first window agrees with that of the
passive rule with the same trigger. The auxiliary and passive laws
also agree on the no-trigger event. This is the common-prefix
argument following (16). Integrating (7.5) over that common prefix
and paying the two arm TV costs gives a causal gain over
$R_j^{\rm pass}$ of at most
$\alpha_j[G_j(\min\{U_j,T_j\})+O(e^{-4j})]$.
[First-order audit, §4](../rotor-joint-feedback-independent-20261201/audit.txt)

For an independent schedule, condition on its seed. On $Q=0$ the
gain is zero. On $0<Q\le H$, KL to passive followed by Pinsker
bounds the gain per unit seed mass by $C\sqrt{w_jH}$, and that mass
is $O(\alpha_j)$. On $Q>H$, apply (7.5) at the equal prior and
use (10). To attain the resulting bound, choose any maximizing
$q_j$ of $F_j$. Uniform convergence and $d>c$ give
$\inf_{j\ \mathrm{large}}q_j>0$. Fix $Q=M_jq_j$ and
$p_Q=\Phi(\sqrt Q/2)$ before drawing the schedule coin. On an
active branch the fixed kicks and fresh $Z_i$ give work $N(Q,4Q)$
in the scaled units of (1) in either arm. A coin of probability
$\alpha_j/p_Q$ therefore gives exact equality in both budgets
for large $j$. The resulting independent optimum is

$$
R_j^{\rm pass}-R_j^{\rm ind}=\alpha_j[G_j(U_j)+O(e^{-4j})].
\tag{7.6}
$$

The inclusion of independent schedules in the causal class, the
causal bound and (7.6) give (7.3) in both constraint classes. Both
converses use the exact finite passive risk. Proposition 4.1
gives the finite-row centering counterexample (18)–(19), where
replacing it by $R(cT)$ changes the normalized gain by order $j$.

### 7.2. Attainment by a stopped physical prefix

On a subsequence as in (7.4), abbreviate $\delta=\delta_j$,
$\alpha=\alpha_j$ and $w=w_j$. With zero prefix kicks, let
$\Lambda_s$ be the exact log likelihood after $s$ completed runs.
Set $H_*=\delta(\alpha+\sqrt\delta)$, $e=\delta^{5/4}$,
$k=\lfloor\delta/w\rfloor$ and $m=\lfloor H_*/w\rfloor$.
If $\Lambda_k\in[\sqrt{H_*},2\sqrt{H_*}]$, stop at its first
crossing down to $e$ within the next $m$ runs and call this event
$B_+$. From the reflected starting interval stop at the first
crossing up to $-e$ and call this event $B_-$. A failed test
leaves the rule passive. Here $H_*=o(\delta)$,
$H_*\ge\delta^{3/2}$, $e=o(\sqrt{H_*})$ and $A_j=o(e)$ by
$e^{-4j}=o(\delta^2)$. The stopped values on $B_\pm$ lie in
$[e/2,e]$ and $[-e,-e/2]$ respectively by the increment bound.

In each arm the passive increments are independent and identically
distributed within the row, with mean $O(w)$, variance
$w(c+o(1))$ and centered third absolute moment $O(wA_j)$.
At $k$ the Berry–Esseen error is $O(A_j/\sqrt\delta)$. The matching
normal gives each starting interval mass comparable to
$\sqrt{H_*/\delta}$, with relative approximation error
$O(A_j/\sqrt{H_*})=o(1)$. The independent next $m$ increments
have mean $O(H_*)$ and variance $(c+o(1))H_*$. An increment over
this block of at least $2\sqrt{H_*}$ in the required direction
ensures a crossing. The normal approximation with error
$O(A_j/\sqrt{H_*})$ gives each such tail a positive lower bound
in either arm. Thus both candidate masses are comparable to
$\sqrt{H_*/\delta}$.

Likelihood tilting on each stopped prefix is exact with derivative
$e^{\Lambda_s}$, by summing the likelihood identity over stopping
runs $s$. Set $D_+=\mathbb P_1(B_+)-\mathbb P_0(B_+)$ and
$D_-=\mathbb P_0(B_-)-\mathbb P_1(B_-)$. Each is positive and
comparable to $e\sqrt{H_*/\delta}$. The weights
$v_+=\min(1,D_-/D_+)$ and $v_-=\min(1,D_+/D_-)$ make
$m_*=\sum_\pm v_\pm\mathbb P_h(B_\pm)$ identical for the two arms.
They are bounded below and $m_*\asymp\sqrt{\alpha+\sqrt\delta}$
implies $m_*\ge2\alpha$ for large $j$.

At a candidate prefix stopped at $s$, the planned active
continuation has $n=M_j-s$ and $Q=nq_j$. The prefix already
determines $p_Q=\Phi(\sqrt Q/2)$ before the independent acceptance
uniform is drawn. Conditional on this realized prefix and
acceptance, fixed kicks on the $n$ fresh runs give actual scaled
total work $N(Q,4Q)$ in both arms. The prefix contributes zero
work. Accept with probability $v_\pm\alpha/(m_*p_Q)\le1$ and
otherwise use zero kicks. Taking expectations over prefixes and
coins gives the full physical chance in each arm,

$$
\mathbb P_h(W_{\rm tot}>0)=
\sum_\pm\mathbb E_h\!\left[
\mathbf1_{B_\pm}\frac{v_\pm\alpha}{m_*p_Q}\,p_Q\right]=\alpha .
\tag{7.7}
$$

The probability $p_Q$ in (7.7) is evaluated at the realized
stopping run. Since $nw=T_j+O(H_*+w)$, acceptance has probability
$\alpha[1+O(e^{-C/w})]$ in each arm. The common coin factor leaves
the posterior log odds at $\Lambda_s$ on accepted prefixes. The
continuation gain there is $H_j(nw,\Lambda_s)+O(e^{-4j})$.
Using (7.3), (7.5) and (7.6) bounds the difference between the
risk gap and $\alpha[G_j(T_j)-G_j(U_j)]$ by
$C\alpha[e^{-4j}+(H_*+w)^2+e^2]=o(\alpha\delta^2)$ in absolute
value. The curvature in (7.2) gives (7.4). $\square$

### 7.3. Both parities at the rounded cap

Keep (20) and Example 5.2. Write $\nu=(-1)^jL^{-2j}$. Inverting the
lattice map gives the exact products

$$
\begin{aligned}
K_jm_kn_k&=\frac{\kappa}{\Delta^2}
   (L v_k^2-2u_kv_k\nu+L'u_k^2\nu^2),\\
\sqrt{K_j}n_k&=\frac{\sqrt\kappa}{\Delta}
   (L v_k-L'u_k\nu).
\end{aligned}                                                   \tag{7.8}
$$

Let $t=\omega_0\sqrt q$ and $\eta=2^{-L^2}$. At the limit the
two mode rates are $2(1+1/4-\cos t)$ and
$2(1+\eta^2-2\eta\cos(Lt))$, with weights
$e^{-2gz},e^{2gz}$ at tie parameter $z$. For $|z|\le10^{-4}$,
the unique maximizer is $t=\pi$. Up to $t=2\pi/L$ the first
weighted mode deficit from its cap value exceeds $.99\cdot.27$,
and the second mode can recover at most $1.01\cdot8\eta$ with
$\eta<.018$. On $(2\pi/L,\pi)$ both sine terms of the derivative
are positive, and the second is positive at $\pi$. Compactness
and derivative convergence give the same cap maximizer for all
sufficiently large rows in these designs.

Let $\mathcal B(c,d)=4\log(d/c)/(d-c)$. At the exact tie the
weights are one. Set $C(\nu)=F_j(0)$, $D(\nu)=F_j(b)$ using
(7.8) as smooth functions of $\nu$, and put
$\tau=(d/d\nu)\mathcal B(C(\nu),D(\nu))|_{\nu=0}$.
Writing $m_0=2\log(2)/L$, the attenuation derivatives at zero
are $m_0/2,-m_0\eta$. The two phase derivatives at the cap are
$\pi/L^2,-\pi/L^3$. Hence

$$
\begin{aligned}
C'(0)&=-m_0+4m_0\eta(1-\eta),\\
D'(0)&=3m_0-4m_0\eta(\eta-\cos(L\pi))
                -4\eta\sin(L\pi)\,\pi/L^3.
\end{aligned}                                                    \tag{7.9}
$$

The integral formula
$\mathcal B(c,d)=4\int_0^1[(1-u)c+ud]^{-1}du$ gives both partial
derivatives strictly negative. At this cap the enclosures
$-.168<\mathcal B_c<-.166$, $-.088<\mathcal B_d<-.086$,
$-.575<C'(0)<0$, $D'(0)>1.70$ give
$\tau<.168\cdot.575-.086\cdot1.70<0$.

At $M_j=\lfloor T/w_j\rfloor$ the rounding loss $\rho_j=T-U_j$
is in $[0,w_j)$. Taylor expansion of (7.8)–(7.9) gives

$$
T_j-T=\tau(-1)^jL^{-2j}+O(L^{-4j}),\qquad
\delta_j=-\tau(-1)^jL^{-2j}+O(L^{-4j}+w_j).
\tag{7.10}
$$

Thus $T_j<T$ and $\delta_j>0$ on sufficiently large even rows,
while $T_j>T$ and $\delta_j<0$ on sufficiently large odd rows.
Since $g\mu>4\log L$ and $4\log L<4$, both $w_j$ and $e^{-4j}$
are $o(L^{-4j})$. The even-row gap is
$a\tau^2\alpha_jL^{-4j}(1+o(1))$ with
$a\tau^2\approx1.0589845\times10^{-4}$. On odd rows only the
subcritical upper order $O(\alpha_j e^{-4j})$ follows.

For a second physical cap $b/100$, all parameters in (20) except
the kick cap are fixed. Its endpoint is $t_*=\pi/10$, with
$\sin t,\sin(Lt)>0$ for $0<t\le t_*$, so the cap is the limiting
and eventual finite maximizer. Keep $C'(0)$ from (7.9). With
$D(\nu)$ evaluated at this new cap the derivative is

$$
D'(0)=2m_0(1/2-\cos t_*)+2t_*\sin(t_*)/L^2
 -4m_0\eta(\eta-\cos(Lt_*))-4\eta\sin(Lt_*)\,t_*/L^3 .
\tag{7.11}
$$

Using $\cos t_*>.95$, $t_*<.315$, $L>2.4$,
$.573<m_0<.575$ and $\eta<.018$ gives
$D'(0)<-.9\cdot.573+2(.315)^2/(2.4)^2+4(.575)(.018)<-.43$.
Both $C'(0)$ and $D'(0)$ are negative, hence the new $\tau$ is
positive. At this cap's own rounded limiting threshold (7.10)
gives $T_j>T$ and $\delta_j<0$ on even rows, and $T_j<T$ and
$\delta_j>0$ on odd rows, eventually. The odd-row gap is
$a\tau^2\alpha_jL^{-4j}(1+o(1))$ with the new constants giving
$a\tau^2\approx5.67054\times10^{-5}$. On even rows only the
subcritical upper order $O(\alpha_j e^{-4j})$ follows.

### 7.4. Moving tie at the same limiting horizon

For $s_j=\log(r_j/L)$, set $z_j=j\sinh s_j$ and
$E_j=e^{-g\mu j(\cosh s_j-1)}$. The exact weights in (7.1) are
$E_j e^{-2gz_j}$ and $E_j e^{2gz_j}$. With the limiting products
in (7.8) and weights at $z$, denote the resulting rates by
$c(z),d(z)$ and set $\theta(z)=\mathcal B(c(z),d(z))$. By uniform
convergence of the products and homogeneity of $\mathcal B$,
$T_j=E_j^{-1}\theta(z_j)+O(L^{-2j})$. For the canonical schedule
$s_j=\zeta/j$, $z_j=\zeta+O(j^{-2})$. The maximum over a compact
cap preserves local Lipschitz continuity in $z$. Thus for any
fixed $\zeta\ne0$ and fixed positive cap, with $T=\theta(\zeta)$,

$$
T_j=T+\frac{B_0T}{j}+O(j^{-2}+L^{-2j}),\qquad
B_0=g\mu\zeta^2/2>0 .
\tag{7.12}
$$

The rounded cap then gives $\delta_j<0$ and only the subcritical
upper order. For the original Example 5.2 cap at $\zeta=10^{-4}$,
the endpoint is a smooth maximizer in a neighborhood of $\zeta$
by the strict deficit and derivative bounds in §7.3. The rate
derivatives from the two mode weights give
$-2.14470<\theta'(\zeta)<-2.14469$. If
$s_j=\zeta/j+\lambda/j^2$, the coefficient of $j^{-1}$ in $T_j-T$
is $B_0T+\lambda\theta'(\zeta)$, since
$z_j=\zeta+\lambda/j+O(j^{-2})$. Taking
$\lambda=-2B_0T/\theta'(\zeta)\approx5.041542\times10^{-7}$
yields $\delta_j=B_0T/j+O(j^{-2})$ with the same $T$ and $M_j$.
The gap is then asymptotic to $a(B_0T)^2\alpha_j/j^2$, with
$a(B_0T)^2\approx8.65554\times10^{-15}$.

### 7.5. Reproduction and endpoint scope

The interval replay certifies the original-cap endpoint for
$|\nu|\le10^{-8}$ and $|z_j|\le.00011$. The finite phase factors
relative to $t$ are $p_0=1+\nu/L^2$ and $p_1=L-\nu/L^3$.
Put $t_0=2\pi/L+10^{-6}$ and $W_0=e^{-2gz_j}$,
$W_1=e^{2gz_j}$. The interval lower bound

$$
4W_0\eta_{j,0}\big[\cos(p_0t_0)-\cos(p_0\pi)\big]
       -8W_1\eta_{j,-1}>.12
\tag{7.13}
$$

controls the deficit on $[0,t_0]$. On $[t_0,\pi-10^{-6}]$
both sine terms are positive since $p_0(\pi-10^{-6})<\pi$,
$p_1t_0>2\pi$ and $p_1\pi<3\pi$. On the final interval the
derivative is bounded below by $.15$. For the smaller cap the
replay checks $0<p_k\pi/10<\pi$ throughout the rectangle.

The finite-row endpoint counterexample at $j=12$ and
$r_j=L\exp(.1/j)$ uses the original cap. Evaluating (3) at the
two exact Pell frequencies in (7.1) gives
$F_j(b)\in(5081,5082)$ and $F_j(b/L^2)\in(5309,5310)$.
Here the cap endpoint produces a threshold strictly above $T_j$
because $\mathcal B$ decreases in its second argument. This
counterexample concerns maximizing the finite rate. Proposition
4.1 concerns the separate substitution of a limiting passive
risk for the exact finite passive risk.
[Second-order audit, §§3–5](../rotor-threshold-second-order-20261201/audit.txt)

The revised replay checks the exact integer frequencies, the
finite products and shifts, the interval signs and both caps'
leading coefficients. The risk estimates and saturation of
the two chance probabilities follow from the proof above.
[Revised proof](../rotor-threshold-second-order-20261201/proof-revised.txt) ·
[Revised replay](../rotor-threshold-second-order-20261201/replay-revised.py)

## 追加锚（本行以下为增补区）

## 8. Finite-row feedback strictly below the signed-work threshold

Consider the physical two-Pell-mode experiment of §§1–3 and 7 with equal
arm prior and fresh runs. Let $b,\kappa>0$ be fixed, let $r_j=L$ or
$r_j=L\exp(\zeta/j+o(j^{-1}))$ for fixed real $\zeta$, and suppose
$U_j=M_jw_j\to U\in(0,\infty)$. As in §7.1, write $g=4\pi^2$,
$\mu=2\sqrt2$, $A_j=\exp(-g\mu j/2)$, $w_j=A_j^2$,
$c_j=F_j(0)$ and $d_j=\max_{0\le q\le b}F_j(q)$. Here $F_j$
is the two-mode rate in (7.1), and $c_j\to c>0$, $d_j\to d>c$.
Set
$$
G_j(u)=\Phi(-\sqrt{c_j u}/2)-\Phi(-\sqrt{d_j u}/2),
\qquad T_j=\frac{4\log(d_j/c_j)}{d_j-c_j}.
$$

A kick $x_i\in[-\sqrt b,\sqrt b]$ may depend on the entire observed
history and the current first window. For the fresh normalized
boundary momentum $Z_i$, normalized total work is
$W=\sum_i(x_i^2+2x_iZ_i)$. This is the actual pre-reset work in
both arms, multiplied by $2\beta>0$. The momenta are latent.
The decoder uses all readouts and the revealed seed. Write
$R_j^{\mathrm{pass}},R_j^{\mathrm{ind}},R_j^{\mathrm{fb}}$ for the
exact passive risk and the two optimal risks at the prescribed arm
budgets $\mathbb P_h(W>0)\le\alpha_h$.

**Theorem 8.1 (Strict finite-row feedback gain).** For all sufficiently
large $j$ and all positive budgets with
$\alpha_{\min}=\min(\alpha_0,\alpha_1)\le 1/2$, there is a constant
$C_->0$, independent of the budgets, such that
$$
R_j^{\mathrm{ind}}-R_j^{\mathrm{fb}}
\ \ge\ C_-\,\alpha_{\min} A_j\exp(-bM_j/8+1/A_j)>0.
\tag{8.1}
$$
For common budgets $0<\alpha_j=\alpha_0=\alpha_1\le 1/2$, there
is a constant $C_+>0$, independent of the row and budgets, such that
$$
R_j^{\mathrm{ind}}-R_j^{\mathrm{fb}}
\ \le\ \alpha_j\bigl[G_j(\min(U_j,T_j))-G_j(U_j)
                  +C_+A_j\sqrt{1+j}\bigr].
\tag{8.2}
$$
Both bounds hold for the two optima with the common budgets imposed
as exact equalities. At a zero budget, the only feasible kicks are
zero almost surely in both arms. In particular (8.1)–(8.2) apply
at fixed $U<4\log(d/c)/(d-c)$, the canonical moving subcritical
ties of §7.4, and the subcritical parities of §7.3. On $U_j\le T_j$
the upper order is $\alpha_j\sqrt{1+j}\exp(-4\sqrt2\pi^2 j)$.
The two bounds leave the leading order of the optimal subcritical
gap open. Sections 8.1–8.2 prove the upper bound and the zero-budget
case. Section 8.4 proves strict improvement and exact saturation.

### 8.1. Conditional moments and the continuation estimate

Write $A=A_j$ and $w=A^2$ in the proof. Let $k_h(t,y\mid z,x)$
be the wrapped two-window density for arm $h$, given the boundary
momentum $Z=z$ and kick $x$. For the noise covariance
$\Sigma_j$ of §7 and $K_j=\kappa L^{-2j}$, put
$C_h=\Sigma_j+hK_jJ$, where $J$ interchanges the coordinates,
and $v_h=\sqrt{K_j}(1,h)^{\mathsf T}$. The conditional real lifts
have covariance $C_h-v_hv_h^{\mathsf T}$ and mean
$v_hz+(0,h\sqrt{K_j}x)^{\mathsf T}$. The least eigenvalue of
$\Sigma_j$ is of order $jL^{-2j}$, and the corrections have
size $O(L^{-2j})$. The current first-window marginal $f_1(t)$
is common to the two arms and does not depend on $x$.

Use the square-lattice identity of §7.1 and its independent audit
in the basis $1,L^{-1}$. If $z_{\rm lat}=(-L)^j(n-mL)
=a+b' L^{-1}$ is the transformed frequency, then
$q_L(z_{\rm lat})=\mu(a^2+(b')^2)$. In the exact and moving
designs, $j(q_{r_j}-q_L)=O(q_L)$ on the lattice and the
inverse frequency formulas give
$\sqrt{K_j}(|m|+|n|)\le C\sqrt{q_L(z_{\rm lat})}$.
The cross covariance and the correction from conditioning on $Z$
therefore change the real exponent by $O(q_L)$. The conditional
and marginal Fourier coefficients have modulus bounded by
$(CA)^{a^2+(b')^2}$, uniformly in $z,x$. With any fixed
polynomial frequency weight, the shells of squared length one and
two contribute $O(A)$ and $O(A^2)$, and the remaining shells
contribute $O(A^4)$.

For a fixed finite list of nonzero lattice points, the second
frequency is nonzero for all large $j$, since
$n=(L^{j+1}z_{\rm lat}'-L'(-L)^{-j}z_{\rm lat})/(L-L')$.
Thus $f_1=1+O(A^4)$. The marginal conditional readout density at a
frozen $x$ has the form $p_h^x(y\mid t)=1+L_h+S_h+O(A^4)$,
with $L_h,S_h$ from the length-one and length-two shells. A product
of three unit lattice vectors' characters has zero $y$-average,
because three unit vectors cannot sum to zero by parity. The
product of a unit vector's and a diagonal vector's characters also
has zero $y$-average. These cancellations hold at every fixed $t$.

Let $v=p_1^x/p_0^x-1$. The second-moment integrand in arm 0
through degree three in $A$ is
$$
(L_1-L_0)^2+2(L_1-L_0)(S_1-S_0)-L_0(L_1-L_0)^2 .
$$
Only the first term survives integration. Orthogonality gives
$wF_j(x^2)$, using the two coefficient differences
$A a_{j,k}[\eta_{j,k}e^{-2\pi i n_k\sqrt{K_j}x}-1]$, with the
common $t$-phase and the rates of (7.1).
The cubic moment has leading integrand $(L_1-L_0)^3$, which
also integrates to zero. With $\mathbb E_0v=0$, Taylor expansion
for $X=\log(1+v)$ gives
$$
\begin{aligned}
|X|&\le C_XA, &
\mathbb E_h X&=(2h-1)wF_j(x^2)/2+O(w^2),\\
\mathbb E_h X^2&=wF_j(x^2)+O(w^2), &
\mathbb E_h X^3&=O(w^2),&
\mathbb E_h |X|^4&=O(w^2).
\end{aligned}
\tag{8.3}
$$
The arm-1 formulas follow by tilting by $1+v$. These bounds are
conditional on the history and the current first window at the chosen
kick. Differentiation of the Fourier series gives $O(A)$ bounds in
$x$ for the marginal density and in $z$ for $k_h$. Positivity
bounded away from zero gives
$$
D_{\mathrm{KL}}\bigl(p_h^x(\cdot\mid t)\Vert p_h^0(\cdot\mid t)\bigr)
\le Cwx^2 .
\tag{8.4}
$$

For prior $p$ on arm 1, let
$\phi_p(l)=\min(1-p,p e^l)$ and
$B_p(s,l)=\mathbb E\phi_p(l+\sqrt{s}N-s/2)$ for standard normal
$N$. The terminal function is uniformly bounded and
$1$-Lipschitz. Gaussian convolution gives
$\|\partial_l^k B_p\|_\infty\le C_k s^{-(k-1)/2}$ for
$1\le k\le4$.
The drifted heat equation gives
$2\partial_s B_p=(\partial_{ll}-\partial_l)B_p$, with
$\partial_s B_p\le0$ by concavity in the likelihood and its
mean-one Gaussian multiplier. In particular
$\|\partial_{ss}B_p\|_\infty\le C(1+s^{-3/2})$.
Compare at time $s$ after a step and $s+d_jw$ before it,
with an extra $w$ at the terminal time. By (8.3) the
conditional expected difference after the step, relative to
$B_p(s+d_jw,l)$, is
$$
w\,[F_j(x^2)-d_j]\partial_s B_p(s,l)+O\bigl(w^2(1+s^{-3/2})\bigr).
$$
The first term is nonnegative and vanishes at a fixed maximizing
kick. The error summed over $s=w+kd_jw$ is $O(A)$ for
$n\le M_j$ runs. Removing the extra terminal $w$ costs $O(A)$
by the Lipschitz bound and the Gaussian semigroup. Thus
$B_p(nd_jw,0)-O(A)$ bounds any continuation's error below, and
a fixed maximizing kick attains it to $O(A)$. Passivity gives
$B_p(nc_jw,0)+O(A)$. These estimates include the case where the
first window of the next run has already been observed.

For posterior log odds $\ell$, differentiation of the two
weighted Gaussian decision tails shows that the approximate gain
over the passive continuation of length $u=nw$ is
$$
\int_{c_j u}^{d_j u}
\frac{\exp(-s/8-\ell^2/(2s))}{4\sqrt{2\pi s}\cosh(\ell/2)}\,ds.
$$
The integrand is largest at $\ell=0$, where the integral
equals $G_j(u)$. Differentiation in $u$ gives the unique
positive maximizer $T_j$. Hence every continuation gain is
bounded above by $G_j(\min(U_j,T_j))+O(A)$.

### 8.2. Erasing early kicks with an arm-wise probability factor

On a fixed observable transcript and seed, the requested actions
are fixed. The posterior density $D_h$ of the momenta relative to
product standard Gaussian $\nu$ is the product of the conditional
wrapped densities divided by the frozen-action marginal densities.
Each factor is $1+O(A)$ uniformly and integrates to one. Thus
$\int D_h^2\,d\nu$ and $\int D_h^{-1}\,d\nu$ are at most
$(1+Cw)^{M_j}$. A latent event of reference probability $v$ has
posterior probability between $v^2/C$ and $\sqrt{Cv}$ by
Cauchy–Schwarz. For these fixed kicks, work under $\nu$ is
$N(Q,4Q)$ for $Q=\sum_i x_i^2>0$ and is identically zero for
$Q=0$. Consequently each arm obeys
$$
\mathbb P_h(Q>0)\le C\alpha_h,\qquad
\mathbb P_h(Q>H)\le\frac{\alpha_h}{1-Ce^{-H/16}}
\tag{8.5}
$$
for large $H$. The first inequality gives passivity at a zero
budget, using equivalence of the two observable transcript laws.

On the common record space, track the original policy's virtual
requests and execute zero until the request first making their
cumulative charge exceed $H$. Execute all requests starting at
that crossing. The event $E$ of any nonzero request has common
mass $p_h$ under the two arm-$h$ transcript laws $P_h,\widetilde
P_h$, since their laws agree through the first such request and
on $E^c$. Pathwise the erased charge is at most $H1_E$.
Apply the entropy chain rule to the full transcript using (8.4)
and then disintegrate by $E$. For $p_h>0$ this gives
$$
p_hD_{\mathrm{KL}}(P_h(\cdot\mid E)\Vert\widetilde P_h(\cdot\mid E))
=D_{\mathrm{KL}}(P_h\Vert\widetilde P_h)\le CwHp_h .
\tag{8.6}
$$
Pinsker's inequality on $E$ and (8.5) now bound full total
variation by $Cp_h A\sqrt H\le C\alpha_h A\sqrt H$, also valid if
$p_h=0$. This keeps the linear dependence on each budget.

In the comparison experiment the probability of triggering is at
most $\alpha_h[1+C e^{-H/16}+CA\sqrt H]$. Through the triggering
first window its stopped-prefix law agrees with the passive
experiment using the same trigger rule. They also agree on
no-trigger records. Compare continuation risks at the common
posterior and integrate under the equal-prior mixture. Adding the
arm-wise total variation errors bounds the gain over passive by
$\alpha_j[G_j(\min(U_j,T_j))+C(A+e^{-H/16}+A\sqrt H)]$
for common budgets. A fixed maximizing kick over the row attains
gain $G_j(U_j)+O(A)$. Its exact arm-wise chance is
$p(Q)=\Phi(\sqrt Q/2)$ at positive $Q$. With a revealed
independent coin of weight $\alpha_{\min}/p(Q)$, this schedule
gives gain at least $\alpha_{\min}[G_j(U_j)-CA]$ and exactly
saturates common budgets. Take $H=32\log(1/A)$ and subtract to
obtain (8.2) for both constraint classes. For unequal budgets the
same upper bound uses $\alpha_{\mathrm{av}}=(\alpha_0+\alpha_1)/2$
on the converse and $\alpha_{\min}$ on the independent gain.

### 8.3. The exact two-price Bellman criterion

Fix a sufficiently large row of Theorem 8.1, suppress its index,
and let $R(a)$ be the Bayes risk of a deterministic schedule.
Define
$$
\gamma=\max_{a:Q(a)>0}\frac{R^{\mathrm{pass}}-R(a)}{p(Q(a))}.
\tag{8.7}
$$
The fixed maximizing kick gives a positive lower bound for
$\gamma$ uniform in the row. From (8.4) and Pinsker the risk
difference is $O(\sqrt{wQ})$. The ratio extends continuously by
zero at the zero schedule on the compact kick cube, so its maximum
is attained and each maximizing schedule has $Q\ge\rho M_j$
for some fixed $\rho>0$. For deterministic schedules the work
chance $p(Q)$ is exact in both arms by independence of the fresh
momenta. A revealed independent mixture therefore has gain at most
$\alpha_{\min}\gamma$, attained by activating a maximizing
schedule with probability $\alpha_{\min}/p(Q)$ for
$0<\alpha_{\min}\le1/2$.

For prices $\lambda_h\ge0$ let $\mu_h$ be the unnormalized
conditional law of cumulative work under arm $h$, with mass
equal to the prefix density relative to product Haar. The state
starts at $(\delta_0,\delta_0)$. With standard normal law $\nu_1$
the update on a Borel set $B$ is
$$
(K_h^{t,x,y}\mu_h)(B)=\int\mu_h(dw')\int\nu_1(dz)\,
k_h(t,y\mid z,x)\,\mathbf 1_B(w'+x^2+2xz).
\tag{8.8}
$$
This includes the current first-window density. For a finite
action grid $S$ containing zero the recursion is
$$
\begin{aligned}
V_0(\mu_0,\mu_1)
 &=\tfrac12\min\{\mu_0(\mathbb R),\mu_1(\mathbb R)\}
       +\lambda_0\mu_0((0,\infty))+\lambda_1\mu_1((0,\infty)),\\
V_m(\mu_0,\mu_1)
 &=\int_0^1\min_{x\in S}\int_0^1
       V_{m-1}(K_0^{t,x,y}\mu_0,K_1^{t,x,y}\mu_1)\,dy\,dt .
\end{aligned}
\tag{8.9}
$$
The choice is made after $t$ and before $y$. Freshness in each arm
and the terminal Bayes loss give this recursion by backward
induction. Finite minimization gives measurable choices by ordered
tie breaking. The independent Haar coordinate and revealed seed
cannot improve the penalized optimum.

Let $J(\lambda)$ be the decreasing limit of $V_M(\delta_0,\delta_0)$
over nested grids containing zero with dense union. This is the
unrestricted infimum of Bayes risk plus the two priced chance
probabilities. To see convergence, evaluate an arbitrary policy's
original requests and virtual action history on the common observed
coordinates and round the executed actions while preserving zero.
On the product observation, seed and Gaussian coordinates the
bounded joint densities converge for the fixed row. At each record
of positive original charge the work-zero set is a null affine
hyperplane in the Gaussian coordinates. At zero charge the rounded
work is exactly zero. Dominated convergence gives convergence of
both strict chance terms and $L^1$ convergence of the observed
densities, hence convergence of risk.

**Proposition 8.2 (Finite-row equality criterion).** At
$a=(\alpha_0,\alpha_1)\in(0,1)^2$ with
$0<\alpha_{\min}\le1/2$, the independent and causal risks under
chance inequalities are equal if and only if
$$
\lambda_h\ge0,\qquad \lambda_0+\lambda_1=\gamma,\qquad
\lambda_h=0\ \text{if }\alpha_h>\alpha_{\min},\qquad
J(\lambda)=R^{\mathrm{pass}}
\tag{8.10}
$$
for some pair of prices.

**Proof.** The conditions imply that any feasible policy's gain is
at most $\lambda\cdot a=\gamma\alpha_{\min}$. Conversely let
$f(a)$ be the supremal causal gain. It is bounded, concave by
revealed initial mixing, and nondecreasing in each coordinate.
At an interior $a$ there is a nonnegative supporting
supergradient $\lambda$. Mixing any policy of gain $g$ and
cost vector $H$ with policies approaching $f(a)$ gives
$g\le f(a)+\lambda\cdot(H-a)$, including boundary $H$ by using
points in the interior of the segment. It follows together with
weak duality that
$$
f(a)=\min_{\lambda\ge0}
  [R^{\mathrm{pass}}-J(\lambda)+\lambda\cdot a].
$$
If $f(a)=\gamma\alpha_{\min}$, compare the support plane with
the independent gain on both sides along $(1,1)$, obtaining
$\lambda_0+\lambda_1=\gamma$. This comparison includes
$\alpha_{\min}=1/2$, since the maximizing schedule has
$p(Q)>1/2$ and keeps the independent gain linear in a neighborhood.
Varying a strictly larger budget yields zero price on that
coordinate. Substitution gives (8.10). A unit budget imposes a
redundant constraint and can be omitted from the supporting-price
argument.

### 8.4. Decision-preserving suffix deletion and exact saturation

Sort a maximizing deterministic schedule by increasing charge.
This permutes independent runs and preserves both its risk and
work law. Write $M=M_j$, $r=\lceil B_*/A\rceil$ for a constant
$B_*$ to be chosen, and $k=M-r$. The suffix charge satisfies
$Q_s\ge\rho r$, and the prefix charge $Q_p=Q-Q_s$ is of order
$M$ since $r=o(M)$. If the completed prefix log likelihood
$\ell_k$ exceeds $C_X(B_*+1)+1$, the sign of the final log
likelihood is positive under every admissible suffix by (8.3).
Call this event $E$. On $E$ the conditional Bayes error equals
the prefix posterior probability of arm 0 because decision 1 is
optimal for every final record. Delete the suffix kicks on $E$
and use the original schedule elsewhere. The full active risk is
preserved exactly.

For $S$ the deterministic prefix or the full schedule, the
momentum vector conditional on $W_S=v$ has the Gaussian
representation
$$
Z_i^c=m_i+\xi_i-\frac{x_i}{Q_S}\sum_{l\in S}x_l\xi_l,\qquad
m_i=\frac{x_i(v-Q_S)}{2Q_S},
\tag{8.11}
$$
for independent standard normals $\xi_i$. Couple to
$Z_i^\star=m_i+\xi_i$. The expected sum of squared differences
on the prefix is $Q_p/Q_S\le1$. Given $\xi$, the prefix readouts
are products of positive conditional densities with $O(A)$
Lipschitz bound in the momentum. The joint entropy including
$\xi$ is therefore $O(w)$, and after marginalization the
prefix laws differ in total variation by $O(A)$, uniformly for
every $v$.

In the comparison product experiment evaluate the original
likelihood increments. The shifted densities and original
densities are $1+O(A)$, uniformly in $m_i$. With (8.3) the
first moments change by $O(w)$, second moments by $O(A^3)$,
and centered third absolute moments are $O(A^3)$.
The variances per run remain between positive constants times
$w$. As $kw$ stays away from zero and infinity, the sum has
bounded mean, variance bounded above and away from zero, and
Berry–Esseen error $O(A)$. The normal tail above the fixed
threshold has a uniform positive lower bound. The same argument
bounds the probability of a log likelihood interval
$[-l,l]$ by $C(l+A)$. Together with the conditional total
variation estimate this gives, in both arms,
$\mathbb P_h(E\mid W_S=v)\ge c_E>0$ and
$\mathbb P_h(|\ell_k|\le l\mid W_S=v)\le C(l+A)$.

Under the original law, the saving in the strict work chance is
$$
\Delta_h
  =\mathbb P_h(E,W_{\rm prefix}\le0)
   -\mathbb P_h(E,W_{\rm full}\le0).
\tag{8.12}
$$
Put $T(q)=\Phi(-\sqrt q/2)$. The first term is between
$c_ET(Q_p)$ and $T(Q_p)$, and the second is at most $T(Q)$.
Two-sided Mills bounds give $T(q)\asymp(1+\sqrt q)^{-1}e^{-q/8}$
and $T(Q)/T(Q_p)\le C e^{-Q_s/8}$. Therefore
$c_E T(Q_p)/2\le\Delta_h\le T(Q_p)$ for large rows. Take
$\rho B_*/8>1$. Then $Q_s/8\ge 1/A$, $Q\le bM$, and
$(1+\sqrt{Q_p})^{-1}\ge C A$, so each saving is at least
$\epsilon_j=C'A\exp(-bM/8+1/A)>0$. Mixing the deleted-suffix
policy with passivity at active probability
$\alpha_{\min}/(p(Q)-\epsilon_j)$ is feasible for large rows.
The gain over the independent optimum is at least
$\alpha_{\min}\gamma\epsilon_j/(p(Q)-\epsilon_j)$, proving
(8.1) for chance inequalities. The active policy also yields
$J(\lambda)\le R^{\mathrm{pass}}-\gamma\epsilon_j$ for every
nonnegative price pair summing to $\gamma$. This rules out
(8.10) for the physical row.

For equal savings a coin with weight $\alpha_j/(p(Q)-\Delta_0)$
saturates both common budgets. Otherwise call the two savings
$\Delta_{\rm hi}>\Delta_{\rm lo}$. Take a risk-neutral policy
that is passive through run $M-1$ and uses a fixed nonzero last
kick only when the prefix favors the high-saving arm by log odds
greater than a fixed $H_0$ in its direction. The last readout
cannot reverse the decision on the event, so the risk is exactly
$R^{\mathrm{pass}}$. Its work costs $f_{\rm hi},f_{\rm lo}$
are the respective event probabilities times the same Gaussian
chance of a positive last-kick work. The event probabilities
are bounded away from zero by (8.3) and Berry–Esseen, and
likelihood change of measure gives $f_{\rm hi}/f_{\rm lo}\ge
e^{H_0}$. Set
$$
u=\frac{\Delta_{\rm hi}-\Delta_{\rm lo}}{f_{\rm hi}-f_{\rm lo}},
\qquad \eta=\Delta_{\rm lo}-u f_{\rm lo}.
$$
Choosing $e^{H_0}-1\ge4/c_E$ gives
$u=O(T(Q_p))$ and $\eta\ge\Delta_{\rm lo}/2\ge\epsilon_j/2$.
Use the deleted-suffix policy with probability
$\alpha_j/(p(Q)-\eta)$, the risk-neutral policy with probability
$u\alpha_j/(p(Q)-\eta)$, and passivity otherwise. The first
two probabilities sum to at most one for large rows uniformly in
$\alpha_j\le1/2$, because $p(Q)\to1$ and $u,\eta\to0$.
Each arm's chance is exactly $\alpha_j$. The gain over the
exactly saturated independent optimum is at least
$\alpha_j\gamma\epsilon_j/2$. All constants and the row cutoff
were chosen independently of the budgets.

### 8.5. The single-kick equivalent and the optimal gap

For the same sorted schedule, omit just the final kick on
$\{|\ell_{M-1}|>C_X A\}$, so the decision is again fixed. The
conditional interval bound after (8.11) bounds the complement's
probability by $O(A)$ under either lower work tail in either arm.
With $q_s=x_M^2\in[\rho,b]$, (8.12) and the uniform Mills ratio
$T(Q-q_s)/T(Q)=e^{q_s/8}(1+O(1/Q))$ give
$$
\Delta_h=T(Q)(e^{q_s/8}-1)(1+O(A)).
$$
Mixing this branch at weight $\alpha_j/(p(Q)-\min_h\Delta_h)$
gives a risk improvement over the independent optimum of
$\alpha_j\gamma T(Q)(e^{q_s/8}-1)(1+O(A))$. This equivalent
concerns the single-kick policy. The saving of the longer suffix
on the same schedule is at least $c_E T(Q_p)/2$, with
$T(Q_p)/T(Q)\to\infty$. The leading term of the optimal
subcritical gap is outstanding.

Section 7.1 and its audit supply the square-lattice identity.
The new continuation estimate uses vanishing conditional cubic
terms and a summable fourth-order comparison down to time $w_j$.
The proof companion records the comparison with the earlier
physical and limiting rotor results. The manuscript includes the
audit's full-transcript entropy disintegration in (8.6) and its
interior-budget endpoint in Proposition 8.2.
[Submitted proof](../rotor-subcritical-feedback-20261202/proof.txt) ·
[Independent audit](../rotor-subcritical-feedback-audit-20261202/audit.txt) ·
[Second-order audit](../rotor-threshold-second-order-20261201/audit.txt)

## 追加锚（本行以下为增补区）

## 9. Sharp last-boundary separation at a fixed subcritical horizon

Use the exact experiment of §8 with the equally likely arms and fresh runs. Before any randomization, fix a common $0<\alpha_j\leq1/2$ and impose both inequalities

$
\mathbb P_0(W_{\rm tot}>0)\leq\alpha_j,\qquad
\mathbb P_1(W_{\rm tot}>0)\leq\alpha_j.
$

Here $W_{\rm tot}$ is the sum of the signed pre-reset increments in either arm. The controller sees the current first wrapped window before selecting a kick. The decoder uses the full wrapped record and revealed independent seed, including the second window of a zero-kick run.

At the exact Pell tie $r_j=L$, put $\mu=2\sqrt2$, $A_j=e^{-g\mu j/2}$ and $w_j=A_j^2$ in the notation of §1. Choose $\kappa=\Delta^2\log(2)/(gL)$, $B=3.27$ and $b=B^2/(L\log(2))$. A normalized kick $x\in[-\sqrt b,\sqrt b]$ has limiting phase $\theta=\sqrt{L\log(2)}|x|$. Put $\eta=2^{-L^2}$ and define

$
\begin{aligned}
a_0(\theta)&=\sqrt{5/4-\cos\theta},&
a_1(\theta)&=\sqrt{1+\eta^2-2\eta\cos(L\theta)},\\
I(\theta)&=2\bigl(a_0(\theta)^2+a_1(\theta)^2\bigr),&
c&=I(0),\qquad d=I(\theta_*),
\end{aligned}
$

where $\theta_*$ is the unique maximizer of $I$ on $[0,B]$. One has $\theta_*\in(3.22648,3.22650)$ and $T=4\log(d/c)/(d-c)\in(0.9679,0.9680)$. In particular $M_j=\lfloor(1/2)/w_j\rfloor$ gives a fixed subcritical horizon $U=1/2$ with $T-U>0.4679$. The results below hold for this design at any fixed $U\in(0,T)$ and $M_j w_j\to U$.

In both last-boundary classes the initial seed fixes the $M_j-1$ prefix kicks. The controller can use the completed prefix, the current first window and independent randomization to select the last kick. In the keep-or-omit class the seed also fixes a free scheduled last kick $a$ and the final menu is $\{0,a\}$. In the interval class the final menu is $[-\sqrt b,\sqrt b]$. Write $R_j^{\rm keep}$ and $R_j^{\rm last}$ for their respective optimal Bayes risks. Each class optimizes its own prefix and initial mixture. Write $R_j^{\rm ind}$ for the optimum over observation-independent schedules and $R_j^{\rm fb}$ for the unrestricted causal optimum, all with the same two budgets.

For independent Haar phases $u,v$ on the circle, let

$
\begin{aligned}
D_\theta&=2a_0(\theta)\cos(2\pi u)+2a_1(\theta)\cos(2\pi v),\\
r_\theta(s)&=\mathbb E[(D_\theta-|s|)_+],\qquad
f(S)=\frac{e^{-S/8}}{\sqrt{2\pi S}},\\
K&=\frac{f(dU)}2\int_{\mathbb R}
\left[\max_{0\leq\theta\leq B}r_\theta(s)-r_{\theta_*}(s)\right]\,ds .
\end{aligned}
$

**Theorem 9.1 (Leading last-boundary Bayes-risk separation).** For the exact subcritical Pell rows and policy classes above, $K>0$ and, uniformly over the common budgets,

$
\begin{aligned}
R_j^{\rm ind}-R_j^{\rm keep}&=o(\alpha_j w_j),\\
R_j^{\rm ind}-R_j^{\rm last}&=\alpha_j w_j[K+o(1)],\\
R_j^{\rm keep}-R_j^{\rm last}&=\alpha_j w_j[K+o(1)].
\end{aligned}
$

A final menu containing the scheduled last kick of a maximizing independent schedule and the cap kick $+\sqrt b$ attains a positive coefficient $K_2$. At $U=1/2$ the interval replay certifies $K_2>5\times10^{-15}$. In the unrestricted causal class the comparison gives $R_j^{\rm ind}-R_j^{\rm fb}\geq\alpha_j w_j[K+o(1)]$. The matching leading order for that class remains open.

### 9.1. Exact boundary comparison and deterministic prefix limit

The two leading sign pairs at the Pell tie have reset amplitude $A_j$. The inverse frequency formulas of §2 give limiting arm-1 attenuations $1/2,\eta$ and phases $\theta,L\theta$. The square-lattice identity of §7.1 bounds the other Fourier terms by $O(A_j^2)$ uniformly. The rate $I$ has a deficit of more than $0.1427$ against $I(\pi)$ on $[0,2\pi/L]$, is strictly increasing on $(2\pi/L,\pi)$ and satisfies $I''<-1.57$ on $[\pi,B]$. The derivative has opposite signs at the two stated endpoints for $\theta_*$. The interval replay also encloses $T$ and the support difference $S_B-S_{\theta_*}\in(0.00060,0.00061)$, where $S_\theta=2(a_0(\theta)+a_1(\theta))$. The exact row rates converge uniformly to $I$. In the $U=1/2$ design the audit bounds the finite-row gap $T_j-M_jw_j$ below by $0.4679$ for $j\geq11$.

Let $\ell$ be the prefix log likelihood and $p=e^\ell/(1+e^\ell)$. The current first-window marginal $m_j(t)$ is common to both arms and leaves $p$ unchanged. Given a frozen action $x$, the exact conditional second-window density is $p_h^x(y\mid t)=f_h^x(t,y)/m_j(t)$, with the wrapped joint density $f_h^x$ of §8. Denote the conditional error after observing $y$ by $B_j(\ell,t,x)=\int\min\{(1-p)p_0^x,p p_1^x\}\,dy$. The conditional error at the boundary before observing $y$ is $B^-(\ell)=\min(1-p,p)$. For the posterior law $\rho_h$ of prefix work, the last action has exact conditional chance cost

$
H_h(\rho_h,t,x)
=\int\rho_h(dv)\int\nu(dz)\frac{k_{\rm first}(t\mid z)}{m_j(t)}
   \mathbf 1_{\{v+x^2+2xz>0\}},
$

where $\nu$ is the standard normal law and $k_{\rm first}$ is the first-window kernel. At fixed nonnegative prices the conditional objective adds $2(1-p)\lambda_0H_0+2p\lambda_1H_1$ to $B_j$ before minimizing over the last menu. Mixture averaging gives the two separate arm prices. At $x=0$ this recursion tests the prefix work and still uses the passive second window.

Write $A=A_j,w=w_j,M=M_j$. Fixed nonzero integer combinations of the two leading frequencies eventually have nonzero second frequency. Thus Haar integration in $y$ at fixed $t$ converges to integration over independent phases, uniformly in translations and in continuous test families on compact parameter sets. The exact positive-part form of $B^--B_j$ and the uniform two-pair expansion then give

$
(B^--B_j)(As,t,x)=\frac A2 r_\theta(s)+o(A)
$

uniformly in $t,x$ and bounded $s$. The gain vanishes exactly for $|\ell|>C_XA$ since the last log likelihood increment has modulus at most $C_XA$. Each radius is at least its value at zero. Convexity in the scale of each centered symmetric cosine gives $r_\theta\geq r_0$. Symmetry and integration of the positive part give $\int_{\mathbb R}r_\theta(s)\,ds=I(\theta)/2$.

For the deterministic prefix put $S_j=w\sum_{i<M}F_j(x_i^2)$, using the exact rate $F_j$ from §8.1. Under arm 0 the independent increments have mean $-wF_j/2+O(w^2)$, second moment $wF_j+O(w^2)$ and size $O(A)$. For every continuous compactly supported $k$, uniformly over prefixes,

$
A^{-1}\mathbb E_0[k(\ell/A)]=f(S_j)\int_{\mathbb R}k(s)\,ds+o(1).
$

The characteristic function of $\ell$ approaches that of $N(-S_j/2,S_j)$ on bounded frequencies. For the scaled increments the modulus has a uniform quadratic deficit near zero. On every compact frequency band away from zero the deficit is bounded below because the leading phases are exactly independent under joint Haar on the two windows and $D_\theta$ has interval support. Fourier inversion for tests with compact Fourier support gives a Gaussian majorant near zero after rescaling and an $O(A^{-1}\rho^{M-1})$ remainder with $\rho<1$. Translating a nonnegative band-limited majorant of a unit interval yields $\sup_z\mathbb P_0(|\ell/A-z|\leq1)=O(A)$. Smoothing compactly supported tests and applying this mass bound gives the stated limit. The mixture tilt $(1+e^\ell)/2$ equals $1+O(A)$ throughout the decision band.

Consequently, for an actual nonempty compact phase menu $E_j$ and an actual fixed reference phase $\theta_{0,j}$ after the same prefix, optimization of the observation error gains

$
\frac{wf(S_j)}2\int_{\mathbb R}
  \left[\max_{\theta\in E_j}r_\theta(s)-r_{\theta_{0,j}}(s)\right]\,ds+o(w).
\tag{9.1}
$

The error is uniform because the conditional expansion is uniform in $t$, the band has mass $O(A)$ and the integrands belong to an equicontinuous family on a common compact support. Passage to a limiting menu uses Hausdorff convergence and convergence of the reference phase. For a scheduled phase versus zero, the integral relative to keeping the scheduled kick is zero.

### 9.2. Both budgets and attainment of the leading coefficient

Write $G$ for the Bayes gain over the passive row on a branch with its initial seed fixed, and $H$ for the average of its two unconditional positive-work probabilities. Initial mixing averages each arm's cost and gives $\mathbb E H\leq\alpha_j$. Given a complete transcript, the momentum law is a product tilt of independent standard normals with factors $1+O(A)$ of mean one. Its density and reciprocal have the moment bounds used in §8. Conditional on the transcript the product reference work is $N(Q,4Q)$ for total charge $Q>0$. Cauchy–Schwarz gives a uniform positive lower bound on the actual chance for $Q>0$ and an upper bound $Ce^{-Q/16}$ on its complement. For a deterministic whole-row schedule the unconditional chance in each arm is exactly $p_{\rm work}(Q)=\Phi(\sqrt Q/2)$. The gain of the independent optimum is $\alpha_j\gamma_j$, where $\gamma_j=\max_{Q>0}G/p_{\rm work}(Q)$ over deterministic schedules.

The entropy estimate in §8.1 and the chain rule bound $G$ by $C\sqrt{w(Q_p+b)}$ for prefix charge $0<Q_p<\epsilon M$. The positive hazard lower bound then excludes these branches from near-optimal ratios for small fixed $\epsilon$. At $Q_p=0$ the prefix and last first window are passive, and the branch gain is at most $CA$ times the mixture probability of a nonzero last action. The same probability times a positive constant bounds $H$ from below. Branches with $H=0$ have zero gain. At $Q_p\geq\epsilon M$, $H=1+O(e^{-\epsilon M/16})$ for every last rule. Equation (9.1) bounds the keep-or-omit ratio by $\gamma_j+o(w)$. For the interval menu the reference uses $\theta_*$ after the branch's own prefix and has gain at most $\gamma_j$. Its risk is $\Phi(-\sqrt{S_j}/2)+o(1)$ by the deterministic weak limit. Strict decrease of that risk and $\gamma_j\to\Phi(-\sqrt{cU}/2)-\Phi(-\sqrt{dU}/2)$ force $S_j\to dU$ on any sequence competing for the best ratio. Equation (9.1) bounds the interval ratio by $\gamma_j+wK+o(w)$. Integrating these bounds uses the original two costs through $\mathbb E H\leq\alpha_j$.

Every maximizing independent schedule has charge of order $M$ and $S_j\to dU$. Replacing its last kick by phase $\theta_*$ changes its work probability by an exponentially small amount, whereas (9.1) gives a gain of $wf(S_j)[d-I(\theta)]/4+o(w)$ for a scheduled phase $\theta$. Optimality and uniqueness force all phases to converge uniformly to $\theta_*$, using permutation invariance of the independent schedule. After such a prefix, a measurable last rule optimizing the exact second-window error realizes $w[K+o(1)]$ of active gain by (9.1). Activating this branch with probability $\alpha_j$ and running the passive row otherwise is feasible separately in both arms. The independent policy lies in the keep-or-omit class, giving the lower comparison for that risk.

For the two-action menu, (9.1) gives $K_2=\tfrac12 f(dU)\int_{\mathbb R}(r_B-r_{\theta_*})_+\,ds$ and $K\geq K_2$. In the range $S_{\theta_*}+0.0001<|s|<S_{\theta_*}+0.0002$ the reference payoff vanishes. On the Haar box of circle radius $0.0005$ about zero in each phase, $D_B$ is within $0.000025$ of $S_B$ and the cap payoff exceeds $0.000375$. The interval length and box probability give an integral greater than $7.5\times10^{-14}$. At $U=1/2$ the replay gives $f(d/2)>0.14$ and the independent audit certifies the sharper bound $K_2>5.5365\times10^{-15}$.

**Theorem 9.2 (Keep-or-omit signed-work logarithmic rate).** For the same exact rows, keep-or-omit class and separate common chance budgets as in Theorem 9.1, let $q_*=\theta_*^2/(L\log(2))$. The gain $R_j^{\rm ind}-R_j^{\rm keep}$ is strictly positive for sufficiently large $j$, and uniformly over the budgets

$
\lim_{j\to\infty}\frac1{M_j}
  \log\left(\frac{R_j^{\rm ind}-R_j^{\rm keep}}{\alpha_j}\right)
=-\frac{q_*}{8}.
$

The audit encloses $q_*/8$ in $(0.77762342933433452,0.77762342933433453)$.

### 9.3. Matching work-tail bounds

Near $\theta_*$ both limiting radii exceed the passive radii by a common factor $\lambda>1$. The positive-part payoff of $\lambda D_0$ exceeds $r_0$ by a uniform positive amount on a compact interval $|s|\leq S_0+\delta<\lambda S_0$. There the exact boundary comparison favors keeping the kick for large $j$. Outside that interval omission gives zero decision gain because the exact passive log likelihood increment has modulus at most $A(S_0+o(1))$. This proves weak dominance in conditional decision risk throughout the neighborhood of scheduled phases.

For any keep-or-omit branch with $G/H>\gamma_j$, the ratio bounds and weak limits force $S_j\to dU$ and hence $Q_p/M\to q_*$ by uniform rate convergence and the strict unique maximum. The scheduled last phase must approach $\theta_*$ on these branches. A fixed phase deficit loses order $w$ in (9.1) against the fixed reference $\theta_*$, whereas division by $H$ at large prefix charge changes the gain by an exponentially small amount. Thus the branch's risk gain is bounded by the gain from always keeping its scheduled kick, at most $\gamma_j$.

Pathwise the normalized signed work satisfies $W_{\rm tot}\geq W_p-2\sqrt b\,|Z_M|$ even when the last kick uses the current first window. Before that window $Z_M$ is independent of the deterministic prefix work $W_p\sim N(Q_p,4Q_p)$. Markov's inequality applied to $e^{-W_{\rm tot}/4}$ gives $1-H\leq C_b e^{-Q_p/8}$. For any fixed $\epsilon\in(0,q_*)$, integrating the branch ratio bound gives an upper gain of $C\alpha_j e^{-(q_*-\epsilon)M/8}$ for large $j$.

For the lower rate use the single-kick deletion policy of Theory #200 §8.5 on a maximizing independent schedule, with full charge $Q$ and final scheduled charge $q_s$. It omits the kick on $|\ell|>C_XA$ and preserves active Bayes risk exactly. The two actual arm-wise chance savings have equivalent $\Phi(-\sqrt Q/2)(e^{q_s/8}-1)[1+O(A)]$. Activating at $\alpha_j/[p_{\rm work}(Q)-\min_h\Delta_h]$, where $\Delta_h$ is that arm's chance saving, keeps both inequalities feasible. Since $Q/M\to q_*$ and $q_s\to q_*>0$, the Gaussian work tail yields the matching lower logarithmic rate.

### 9.4. Attribution and reproduction

Theory #200 §8.5 credits the single-kick policy with preserving active risk on decisive prefixes and saving signed-work chance in both arms. Its gain over the independent optimum is of order $\alpha_j\Phi(-\sqrt Q/2)$ for the schedules here. Theorem 9.1 obtains the order-$\alpha_j w_j$ gain from the exact posterior decision near zero log odds with a choice among nonzero final kicks. Theorem 9.2 establishes optimality of the logarithmic rate within the keep-or-omit class.
[Theory #200](https://github.com/the-omega-institute/trureturing-source-theories/pull/200)

The proof companion gives the finite-row kernels, probability disintegration, local limit and uniform budget arguments. The independent audit records the adjudicated scope and a separate interval certification. Run the supplied interval replay with Python 3 and mpmath.
[Proof](../rotor-subcritical-leading-term-20261202/proof.txt) ·
[Interval replay](../rotor-subcritical-leading-term-20261202/replay.py) ·
[Independent audit](../rotor-subcritical-leading-audit-20261202/audit.txt)

## 追加锚（本行以下为增补区）

## 10. Simultaneous signed-work expansion with a shrinking excess horizon

Use the physical experiment, observation convention and two-character finite-row rates of §§7–8. The design parameters and the positive kick cap $b$ are fixed. The Pell ratio is either the exact tie $r_j=L$ or the moving tie $r_j=L\exp(\zeta/j+o(j^{-1}))$ with fixed $\zeta$. In particular, the rate $F_j$ is the full sum over $k=0,-1$ in (7.1), with one common physical argument $q=x^2$ for both characters. Set

$$
\begin{gathered}
A_j=e^{-4\sqrt2\pi^2j},\qquad w_j=A_j^2,\qquad U_j=M_jw_j,\\
c_j=F_j(0)\longrightarrow c>0,\qquad
 d_j=\max_{0\le q\le b}F_j(q)\longrightarrow d>c,\\
T_j=\frac{4\log(d_j/c_j)}{d_j-c_j},\qquad
R(s)=\Phi(-\sqrt{s}/2),\qquad G_j(u)=R(c_ju)-R(d_ju),\\
a_j=-\frac12G_j''(T_j)
=\frac{(d_j-c_j)\sqrt{c_j}\,e^{-c_jT_j/8}}
 {64\sqrt{2\pi T_j}}.
\end{gathered}
\tag{10.1}
$$

Every action satisfies $|x_i|\le\sqrt b$. Its actual normalized mechanical work is counted before the arm-0 reset:

$$
W=\sum_{i=1}^{M_j}(x_i^2+2x_iZ_i),\qquad
\mathbb P_0(W>0)\le\alpha_j,\qquad
\mathbb P_1(W>0)\le\alpha_j.
\tag{10.2}
$$

The momenta and realized work are latent. Both readouts of every run, including passive runs, and the revealed independent seed go to the exact Bayes decoder. Write $R_j^{\mathrm{pass}},R_j^{\mathrm{ind}},R_j^{\mathrm{fb}}$ for the actual finite-row risks of §8. Feedback may use arbitrary causal memory, the current first window and independent randomization. The independent class fixes its actions using the initial seed alone.

**Theorem 10.1 (Simultaneous physical expansion).** Suppose

$$
\alpha_j\longrightarrow0,\qquad
0<\delta_j:=U_j-T_j\le D<\infty,\qquad
r_j^{\mathrm{tr}}:=A_j^{1/6}(1+j)^{1/4}
=o(\alpha_j^5\delta_j^2).
\tag{10.3}
$$

Here $r_j^{\mathrm{tr}}$ denotes a transfer error scale, not the Pell ratio. Then

$$
R_j^{\mathrm{pass}}-R_j^{\mathrm{fb}}
=\alpha_jG_j(T_j)
-\frac{\pi^4a_j}{180}e^{c_j\delta_j/2}\alpha_j^5\delta_j^2
+o(\alpha_j^5\delta_j^2),
\tag{10.4}
$$

and

$$
R_j^{\mathrm{ind}}-R_j^{\mathrm{fb}}
=\alpha_j\bigl[G_j(T_j)-G_j(U_j)\bigr]
-\frac{\pi^4a_j}{180}e^{c_j\delta_j/2}\alpha_j^5\delta_j^2
+o(\alpha_j^5\delta_j^2).
\tag{10.5}
$$

Both conclusions also hold when both inequalities in (10.2) are required to be exact equalities. The bracket in (10.5) uses the finite-row rates and the actual integer horizon, without a Taylor replacement. Within the fixed design family, the coefficient $\pi^4a_j e^{c_j\delta_j/2}/180$ is bounded above and bounded away from zero. Thus the opportunity deficit in (10.4) has matching positive constants along the joint regime (10.3); this is not an assertion uniform over arbitrarily small budgets at each fixed row.

The transfer window is nonempty even with a shrinking excess horizon. For example,

$$
\alpha_j=e^{-j},\qquad
M_j=\left\lfloor\frac{T_j+e^{-j}}{w_j}\right\rfloor,
\qquad \delta_j=e^{-j}+O(w_j)>0
\tag{10.6}
$$

satisfies (10.3), since $A_j^{1/6}=e^{-9.305152\ldots j}$. The correction resolved in (10.4) has order $e^{-7j}$. In (10.5), replacing the bracket by $a_j\delta_j^2$ would in general discard a cubic contribution of order $\alpha_j\delta_j^3=O(e^{-4j})$, larger than that correction.

### 10.1. Physical inputs and a quantitative stopping transfer

We use the conditional estimates proved in §8.1, at actual action boundaries and uniformly in the past and the current first window. For the exact second-window log-likelihood increment $X$,

$$
\begin{gathered}
|X|\le CA_j,\qquad
\mathbb E_hX=(2h-1)w_jF_j(x^2)/2+O(w_j^2),\\
\mathbb E_hX^2=w_jF_j(x^2)+O(w_j^2),\qquad
\mathbb E_h|X|^3\le CA_j^3.
\end{gathered}
\tag{10.7}
$$

The first-window marginal and action-selection kernels contribute no arm likelihood. For posterior log odds $l$ and $u=nw_j$ remaining physical time, put

$$
H_j(u,l)=\int_{c_ju}^{d_ju}
\frac{e^{-s/8-l^2/(2s)}}{4\sqrt{2\pi s}\cosh(l/2)}\,ds.
\tag{10.8}
$$

Every causal continuation improves on passive continuation by at most $H_j(u,l)+CA_j$. A constant kick at any maximizer of $F_j$ attains this comparison to $CA_j$. These estimates include boundaries at which the current first window has already been read.

For $Q=\sum_i x_i^2>0$, §8.2 gives, conditional on the complete observable transcript and seed,

$$
\mathbb P_h(W>0\mid\mathrm{record})\ge c_0>0,\qquad
\mathbb P_h(W\le0\mid\mathrm{record})\le Ce^{-Q/16}.
\tag{10.9}
$$

They follow by comparing the conditional latent-momentum product tilt with independent standard Gaussians, under which work is $N(Q,4Q)$. At $Q=0$, work is exactly zero. These are bounds on the actual signed-work event, rather than a replacement of that event by charge or activation.

Here is the required quantitative passive stopping comparison. Abbreviate $A=A_j$, $w=w_j$. Under arm 0 the exact passive log odds $\Lambda_k$ have independent identically distributed increments. Compare them with

$$
L_t=\sqrt{c_j}B_t-c_jt/2.
$$

Partition the bounded physical time interval into blocks of length $\Delta\asymp A^{2/3}$, rounded to physical runs. There are $N=O(A^{-2/3})$ blocks. The one-dimensional Wasserstein normal approximation and (10.7) give for each block

$$
W_1\bigl(\mathcal L_0(\Lambda_{\mathrm{block}}),
N(-c_j\Delta/2,c_j\Delta)\bigr)\le CA.
\tag{10.10}
$$

Indeed the centered-sum bound is $C\sum\mathbb E|X-\mathbb EX|^3/\sum\operatorname{Var}X\le CA$, and the mean and variance corrections are smaller. Backward induction for uniformly bounded Lipschitz stopping rewards accumulates error $CNA=O(A^{1/3})$. It bounds arbitrary history-dependent block rules: conditional on a completed passive block, future records are fresh, so extra past memory cannot improve the Markov upper bound.

Rounding a finer stop upward costs its Lipschitz constant times the maximum within-block modulus. Bernstein's inequality and a union bound give

$$
\mathbb E_0\max_{\mathrm{blocks}}\sup_{\mathrm{within\ block}}
|\Lambda-\Lambda_{\mathrm{block\ start}}|
\le C\{\sqrt{\Delta\log(N+1)}+A\log(N+1)+\Delta\}.
$$

The Brownian modulus has the same bound. Thus the stopping-value transfer error is

$$
\eta_j=O\bigl(A_j^{1/3}\sqrt{1+j}\bigr)
=O\bigl((r_j^{\mathrm{tr}})^2\bigr).
\tag{10.11}
$$

Completing a physical run after its first window changes log odds by at most $CA_j$ and is covered by this error. The relevant penalized payoff under arm 0 is

$$
q_{j,\lambda}(t,l)=
\left[\frac{1+e^l}{2}\{H_j(U_j-t,l)-\lambda\}\right]_+.
\tag{10.12}
$$

For $\lambda$ near $G_j(T_j)>0$, its positive support has bounded $l$ and remaining time bounded away from zero. It is uniformly bounded and Lipschitz, including as $\delta_j\downarrow0$. Negative-payoff stops can be discarded. The factor $(1+e^l)/2$ is the exact stopped-likelihood change from arm 0 to the equal-prior mixture.

### 10.2. Brownian opportunity loss on the shrinking scale

For this subsection suppress row subscripts, write $U=T+\delta$, and let $g(t,l)=H(U-t,l)$, $g_*=G(T)$. The unique maximum is $(\delta,0)$ and, uniformly over the fixed design family,

$$
g_*-g(t,l)=a(t-\delta)^2+\beta l^2
+o\bigl((t-\delta)^2+l^2\bigr),\qquad a,\beta>0.
\tag{10.13}
$$

Under the passive equal-prior mixture, the log-odds density at zero at time $\delta$ is

$$
f_\delta=\frac{e^{-c\delta/8}}{\sqrt{2\pi c\delta}},\qquad
\mathcal M_\delta=2f_\delta\sqrt{3c/\pi}
=\frac{\sqrt6}{\pi\sqrt\delta}e^{-c\delta/8}.
\tag{10.14}
$$

All local assertions below are along $h/\delta\to0$, with $0<\delta\le D$. They are not uniform for independently varying positive $\delta$ and $h$. This restriction ensures that the stopping window lies after time zero and that its starting density is asymptotically flat on the spatial scale $\sqrt{ch}$.

Activate at the first zero of $L$ in $[\delta-h/2,\delta+h]$, and never activate if there is no such zero. Reflection exchanges the two arms, so their activation probabilities agree. Integration of the first-passage density gives

$$
p(h)=\mathcal M_\delta\sqrt h\,[1+o(1)],\qquad
\mathbb E\left[\left(\frac{\sigma-\delta}{h}\right)^2
\,\middle|\,\mathrm{activation}\right]=\frac15+o(1).
\tag{10.15}
$$

For example, in the flat-density zero-drift limit the first-hit density after the left endpoint is proportional to $v^{-1/2}$ for $0<v<3/2$. Its total mass gives $2\sqrt{3c/\pi}$ in (10.14), and its normalized moment of $(v-1/2)^2$ is $1/5$. Density variation and drift are negligible when $h/\delta\to0$. Choose $p(h)=\alpha$. Continuity and (10.15) give

$$
h=(\alpha/\mathcal M_\delta)^2[1+o(1)],\qquad
\frac h\delta=O(\alpha^2)\longrightarrow0.
\tag{10.16}
$$

Since the stopping log odds are zero, (10.13) gives the attainable gain

$$
\alpha g_*-\frac{a\alpha^5}{5\mathcal M_\delta^4}
+o(\alpha^5\delta^2).
\tag{10.17}
$$

We prove the matching upper bound for all randomized stopping rules, including rules using history before the local window. Put $\lambda=g_*-\epsilon$ and

$$
K(\lambda)=\sup_\sigma\mathbb E_{\mathrm{mix}}
[g(\sigma,L_\sigma)-\lambda]_+.
\qquad \mathrm{gain}\le\alpha\lambda+K(\lambda).
\tag{10.18}
$$

Scale time about $\delta$ by $h=\sqrt{\epsilon/a}$ and space by $\sqrt{ch}$. The positive reward lies in a band $|y|\le b_h$, $b_h\to0$, and its normalized payoff is bounded above by $(1-u^2)_++e_h$, $e_h\to0$. This follows from (10.13): $|t-\delta|=O(h)$ and $|l|=O(h)$ on the positive set, hence $b_h=O(\sqrt h)$. The time support is $[-1-o(1),1+o(1)]$.

For standard Brownian motion, let $p_v(y)$ be the heat kernel and define

$$
\begin{gathered}
k(s)=\frac{8\sqrt{1-s}(2s+1)}{3\sqrt{2\pi}},\qquad -\tfrac12\le s\le1,\\
\mathcal U(u,y)=\int_{\max(u,-1/2)}^1 k(s)p_{s-u}(y)\,ds,
\qquad -2\le u<1.
\end{gathered}
\tag{10.19}
$$

Extend it by zero for $u\ge1$. It is the expected remaining integral of $k$ against local time at zero. Since $k\ge0$, the Markov property makes $\mathcal U$ a supermartingale potential. Abel integration gives

$$
\mathcal U(u,0)=1-u^2\quad(-1/2\le u\le1),\qquad
\mathcal U(u,0)\ge(1-u^2)_+\quad(u<-1/2),
$$

and

$$
\int_{\mathbb R}\mathcal U(-2,y)\,dy
=\int_{-1/2}^1 k(s)\,ds=\frac{8\sqrt3}{5\sqrt\pi}.
\tag{10.20}
$$

For the earlier inequality, $\mathcal U(u,0)$ is convex on $u<-1/2$, with value $3/4$ and left derivative $1$ at $-1/2$; its tangent $u+5/4$ majorizes $1-u^2$ on $[-1,-1/2]$. Optional sampling therefore bounds every zero-only rule by $\mathcal U$. First zero after time $-1/2$, if before time $1$, attains equality, since no weighted local time accumulates before it.

The passage from a narrow band to zero must preserve its small hit probability. Condition under arm $h_0\in\{0,1\}$ on all passive history and seed at time $\delta-2h$. Denote that arm's log-odds density there by $f_{h_0,\delta-2h}$. The scaled starting density is

$$
\rho_{h_0,h,\delta}(y)=\sqrt{ch}\,
 f_{h_0,\delta-2h}(\sqrt{ch}\,y).
$$

When $h/\delta\to0$, uniformly in the arm,

$$
\rho_{h_0,h,\delta}(y)\le C\sqrt h\,f_\delta,\qquad
\frac{\rho_{h_0,h,\delta}(y)}{\sqrt{ch}f_\delta}
\longrightarrow1
\quad\text{locally uniformly in }y.
\tag{10.21}
$$

These follow directly from the $N((2h_0-1)ct/2,ct)$ densities. Under zero drift, the chance of hitting $[-b_h,b_h]$ somewhere in scaled $[-2,2]$, for $b_h\le1$, is bounded by the integrable envelope

$$
J(y)=\min\{1,4e^{-((|y|-1)_+)^2/8}\}.
$$

Both $J$ and $\sqrt J$ are integrable. At a selected positive-payoff stop, wait at most $v_h=\sqrt{b_h}$ for zero and give up if no eligible hit occurs by time $1$. The reflection principle bounds the conditional missed-hit probability by $Cb_h/\sqrt{v_h}$. Since $(1-u^2)_+$ is globally $2$-Lipschitz, the zero-drift normalized expectation, starting at $y$, is at most

$$
\mathcal U(-2,y)
+\left(e_h+2v_h+Cb_h/\sqrt{v_h}\right)J(y).
\tag{10.22}
$$

Stops just after time $1$ have only $o(1)$ positive normalized reward and are covered by the same error. Crucially, the error is multiplied by the band-hit envelope. Integrating (10.22) against (10.21) gives replacement error $o(\sqrt h\,f_\delta)$, rather than merely $o(1)$.

The scaled arm drift is $\mu_{h_0}=(2h_0-1)\sqrt{ch}/2$. On the interval of length four its likelihood relative to zero drift has second-moment deviation $e^{4\mu_{h_0}^2}-1=O(h)$. Cauchy–Schwarz on the band-hit event bounds its effect by $C\sqrt h\sqrt{J(y)}$. Integration against (10.21) gives drift error $O(hf_\delta)=o(\sqrt h f_\delta)$. All these bounds hold after conditioning on arbitrary past history and randomization. Dominated convergence in (10.20)–(10.22), and the first-zero lower construction, now yield

$$
K(g_*-\epsilon)
=\epsilon\sqrt h\left[\frac45\mathcal M_\delta
+o(\mathcal M_\delta)\right],
\qquad h=\sqrt{\epsilon/a},\quad h/\delta\to0.
\tag{10.23}
$$

Choose $\epsilon=a(\alpha/\mathcal M_\delta)^4$ in (10.18). Then $h/\delta=O(\alpha^2)$ as required, and (10.23) gives (10.17) as an upper bound too. No assertion of (10.23) is made outside this scale restriction: always $K(g_*-\epsilon)\le\epsilon$, which already excludes unrestricted uniformity when $\delta$ is too small relative to $h$. Finally,

$$
\frac{a}{5\mathcal M_\delta^4}
=\frac{\pi^4a}{180}\delta^2e^{c\delta/2}.
\tag{10.24}
$$

### 10.3. Converse for unrestricted physical feedback

Apply the erasure construction of §8.2 with virtual-charge threshold $H=32\log(1/A_j)$. It suppresses physical requests until the virtual cumulative charge first exceeds $H$, then executes the original continuation. Its transcript distance from the original policy, in arm $h$, is at most $C\alpha_jA_j\sqrt{1+j}$; its trigger probability is at most $\alpha_j[1+O(A_j\sqrt{1+j})]$. These bounds retain each arm's budget factor. Through the trigger, the law is passive. The trigger can depend on the entire record, seed and current first window.

Bound continuation improvement by (10.8), price the trigger at the multiplier in (10.18), and apply the quantitative comparison (10.11)–(10.12). Equations (10.17) and (10.24) give

$$
\begin{aligned}
R_j^{\mathrm{pass}}-R_j^{\mathrm{fb}}
\le{}&\alpha_jG_j(T_j)
-\frac{\pi^4a_j}{180}e^{c_j\delta_j/2}\alpha_j^5\delta_j^2
+o(\alpha_j^5\delta_j^2)\\
&+O(\eta_j+\alpha_jA_j\sqrt{1+j}).
\end{aligned}
$$

Condition (10.3) absorbs the last errors. This argument has imposed no memory restriction and has used the actual work constraints only through the proven physical erasure estimates.

### 10.4. A causal reaching policy from physical trajectories

A matching policy can be built without observing work or momentum. Run passively in the blocks of §10.1. At a completed block calculate its exact passive log-likelihood increment $S$. Under arm 0, apply the randomized probability-integral transform

$$
V=F_S(S-)+V'[F_S(S)-F_S(S-)],
$$

where $V'$ is an independent uniform variable. Map $V$ through the quantile of $N(-c_j\Delta/2,c_j\Delta)$ and generate independent conditional Brownian bridges between the resulting endpoints. This is the monotone coupling in (10.10). Under arm 0 the simulated path is exactly $L$, with

$$
\mathbb E_0\max_{\mathrm{block\ endpoints}}|\Lambda-L|
\le CNA_j.
$$

The bridges are controller randomization, not additional physical observations. Condition (10.3) also implies $\Delta=o(\alpha_j^2\delta_j)$, so the block delay is smaller than the stopping-window scale $h\asymp\alpha_j^2\delta_j$. Use the first-zero rule of §10.2 on this simulated path. A hit inside a block is recognized only when that block finishes; a maximizing kick starts on the next run. Thus no action is retroactive. If $\tau$ is the resulting candidate trigger, the coupling and block modulus give

$$
\mathbb E_0[|\Lambda_\tau|;\ \mathrm{candidate\ activation}]
\le C\eta_j.
\tag{10.25}
$$

Discard a candidate when $|\Lambda_\tau|>r_j^{\mathrm{tr}}$. Its discarded arm-0 probability is $O(r_j^{\mathrm{tr}})$. On the retained stopping event $E_j$, exact stopped-likelihood tilting gives

$$
P_1(E_j)-P_0(E_j)
=\mathbb E_0[(e^{\Lambda_\tau}-1)1_{E_j}]
=O(\eta_j).
\tag{10.26}
$$

In particular, the construction assumes neither finite-row reflection symmetry nor a simulated Brownian law under arm 1. At a retained trigger apply a fixed kick $x=\sqrt{q_j^\dagger}$ maximizing $F_j$ on every remaining run; otherwise remain passive. Uniform rate convergence and $d>c$ keep every such $q_j^\dagger$ bounded away from zero, including at maximizer ties.

Starting with Brownian target probability $\alpha_j$, an independent thinning coin makes both retained activation probabilities at most $\alpha_j$. Equation (10.26) shows that this thinning loses only $O(\eta_j)$ gain. Since work is identically zero without activation,

$$
P_h(W>0)\le P_h(\mathrm{activation})\le\alpha_j
$$

holds exactly in both arms. The continuation estimate, delayed activation, coupling and discarded candidates together change Brownian gain by $O(r_j^{\mathrm{tr}})$. This bound also controls the arm-1 contribution by (10.26) and the bounded retained stopped likelihood. Hence the reaching gain is the right side of (10.4), with additional error $O(r_j^{\mathrm{tr}})$. Condition (10.3) makes that error negligible and proves (10.4) for inequality budgets. All readouts remain available to the final exact decoder.

### 10.5. Explicit exact-budget mixture and the independent benchmark

For exact equality budgets, rebuild the preceding reaching policy with Brownian target $\alpha_j+Kr_j^{\mathrm{tr}}$, for a sufficiently large fixed $K$, and do not thin it to $\alpha_j$. This target is asymptotic to $\alpha_j$ and still satisfies the transfer condition. Let $H_0,H_1$ be its actual positive-work probabilities. The preceding loss bounds give $H_h=\alpha_j+Kr_j^{\mathrm{tr}}+O(r_j^{\mathrm{tr}})$ and $|H_0-H_1|=O(\eta_j)$. To see the latter assertion for work as well as activation, retained triggers leave a scaled continuation time near $T_j$, bounded away from zero. Their charge is at least $c_*/w_j$. By (10.9), nonpositive work on activation has exponentially small probability in $1/w_j$, negligible here. Choose $K$ so that both $H_h$ exceed $\alpha_j$ with slack of order $r_j^{\mathrm{tr}}$.

If $H_\ell<H_r$, use the following auxiliary risk-neutral policy. Remain passive through the penultimate run. Make one fixed nonzero final kick only on a completed-prefix log-odds event favoring arm $\ell$ by a fixed positive amount. The bounded final increment in (10.7) cannot change the Bayes decision on that event for large $j$. On its complement the row is passive. Conditional on the prefix, both choices therefore have exactly the same decision risk, so the auxiliary branch has exactly passive full-row Bayes risk. Its actual work probabilities $F_\ell,F_r$ satisfy $F_\ell-F_r\ge c_*>0$: the trigger ignores the final first window, the kicked momentum is fresh, and its work probability is $\Phi(\sqrt q/2)$ times the arm-specific passive-prefix event probability. Exact likelihood tilting and the positive normal tails of that prefix give the asserted strictly positive difference.

Set

$$
u=\frac{H_r-H_\ell}{F_\ell-F_r},\qquad
C=H_r+uF_r=H_\ell+uF_\ell,
\tag{10.27}
$$

Use respectively the main, auxiliary and entirely passive branches with probabilities

$$
\frac{\alpha_j}{C},\qquad
\frac{u\alpha_j}{C},\qquad
1-\frac{(1+u)\alpha_j}{C}.
\tag{10.28}
$$

Here $u=O(\eta_j)$ and the initial $Kr_j^{\mathrm{tr}}$ slack ensures $C\ge(1+u)\alpha_j$, so all probabilities are nonnegative. Each arm's actual work cost is exactly

$$
\frac{\alpha_j}{C}(H_h+uF_h)=\alpha_j.
$$

If $H_0=H_1$, take $u=0$, $C=H_0$. Since the auxiliary and passive branches have zero gain, (10.28) changes the gain by $O(r_j^{\mathrm{tr}})$. This proves the same expansion for both exact budgets. The inequality-budget converse applies automatically to equality-feasible policies. Throughout, strict work ties $W=0$ remain uncharged; likelihood atoms are handled by the randomized transform, and decision and rate-maximizer ties admit measurable choices.

For clarity, the exact finite-row independent optimization of §8.3 is retained. For a deterministic schedule $\mathbf x$ with $Q(\mathbf x)>0$, let $\mathcal G_j(\mathbf x)$ be its exact gain over passive and define

$$
\gamma_j=\max_{Q(\mathbf x)>0}
\frac{\mathcal G_j(\mathbf x)}{\Phi(\sqrt{Q(\mathbf x)}/2)}.
$$

For all sufficiently large rows its maximizing schedules have charge of order $M_j$. The independent optimum, for inequalities or exact common budgets, obeys

$$
R_j^{\mathrm{pass}}-R_j^{\mathrm{ind}}
=\alpha_j\gamma_j,\qquad
\gamma_j=G_j(U_j)+O(A_j).
\tag{10.29}
$$

Thus one may first subtract the exact quantity $\alpha_j\gamma_j$ from (10.4); (10.3) then absorbs $O(\alpha_jA_j)$ and gives precisely (10.5). This subtraction keeps the entire finite-row bracket, rather than identifying it with its quadratic approximation. Theorem 10.1 follows. $\square$

### 10.6. Scope and attribution

The theorem establishes an actual simultaneous supercritical signed-work expansion in a positive transfer window, including (10.6), not merely an ordered Gaussian stopping limit. Both Pell characters, all physical readouts, arbitrary causal memory and the current first-window dependence remain in the experiment. The local stopping proof is uniform along $h/\delta\to0$, which is verified at the optimizing multiplier; it asserts no unrestricted two-parameter uniformity in $\epsilon$ and $\delta$.

Outside (10.3), the budget-uniform bounds of §8 remain available, with their original fixed-design hypotheses:

$$
C_-\alpha_jA_j e^{-bM_j/8+1/A_j}
\le R_j^{\mathrm{ind}}-R_j^{\mathrm{fb}}
\le\alpha_j\left[
G_j(\min(U_j,T_j))-G_j(U_j)+C_+A_j\sqrt{1+j}\right].
$$

The new expansion does not determine the unrestricted microscopic gap at $\delta_j\le0$, or the transition where transfer error competes with $\alpha_j^5\delta_j^2$. The constants here belong to a fixed positive-cap physical design with $c_j\to c>0$ and $d_j\to d>c$; no uniformity over degenerating designs is claimed.

The physical conditional moments, continuation comparison, erasure estimates and risk-neutral correction are inputs from §§7–8 at Theory pin `959a128a93dfa46d122d4eb9e14244df1dfcc224`. The simultaneous transfer and shrinking-horizon derivation, with the three audit qualifications made explicit above, are recorded in [proof.txt](../rotor-joint-shrinking-stop-20261204/proof.txt). This is an ordinary analytic proof relative to those physical inputs; no new Lean or kernel verification is claimed.

## 追加锚（本行以下为增补区）

## 11. Positive adaptive suffixes under physical signed-work budgets

Use Definitions 1.1–1.2 and the exact-tie design of §9. Thus
$L=1+\sqrt2$, $L'=1-\sqrt2$, $g=4\pi^2$, $\mu=2\sqrt2$,
$r_j=L$, $\kappa=(L-L')^2\log(2)/(gL)$, $B=3.27$ and
$b=B^2/(L\log(2))$. Put $A_j=e^{-g\mu j/2}$, $w_j=A_j^2$ and
$U_j=M_jw_j\to U\in(0,\infty)$. The arm prior is equal and every run
has a fresh physical preparation conditional on the arm. The two
wrapped windows of every run, including zero-kick runs, and the
revealed independent seed are available to the Bayes decoder. At an
actual boundary the controller sees the current first window before
choosing $|x_i|\le\sqrt b$. Momentum and realized work remain latent.
The constraints are the two separate unconditional probabilities

$$
W=\sum_{i=1}^{M_j}(x_i^2+2x_iZ_i),\qquad
\mathbb P_0(W>0)\le\alpha_j,\qquad
\mathbb P_1(W>0)\le\alpha_j,\qquad 0<\alpha_j\le\tfrac12.
\tag{11.1}
$$

Here $Z_i$ is the actual normalized pre-impulse momentum. Work is
counted before the arm-0 Gibbs reset, and $W=0$ is uncharged.
Probabilities in (11.1) integrate over the seed and the physical
records; no budget is imposed separately on each realized prefix.

Let $R_j^{(m)}$ be the infimum when the seed fixes the first $M_j-m$
actions and the last $m$ actions can use all available observations
and further independent randomization. Each class optimizes its own
prefix and initial mixture. Thus $R_j^{(0)}=R_j^{\mathrm{ind}}$,
$R_j^{(M_j)}=R_j^{\mathrm{fb}}$, and the classes are nested. Acquisition
continues to the deterministic cap even when kicking stops.

Retain both finite-row characters in $F_j$ from (7.1), with the same
physical argument $q=x^2$ in both terms. Write

$$
\begin{gathered}
c_j=F_j(0),\qquad d_j=\max_{0\le q\le b}F_j(q),\qquad
T_j=\frac{4\log(d_j/c_j)}{d_j-c_j},\\
R(s)=\Phi(-\sqrt{s}/2),\qquad G_j(u)=R(c_ju)-R(d_ju),\\
\mathcal B_j(t)=\max_{0\le u\le t}G_j(u)
              =G_j(\min\{t,T_j\}).
\end{gathered}
\tag{11.2}
$$

Denote their limits by $c,d,T,G,\mathcal B$. In this design
$T\in(0.9679,0.9680)$. For a deterministic schedule $a$ with
$Q(a)=\sum_i a_i^2>0$, its exact work chance in either arm is
$p_{\mathrm{work}}(Q)=\Phi(\sqrt Q/2)$. With its exact gain
$g_j(a)=R_j^{\mathrm{pass}}-R_j(a)$, §8.3 and (10.29) give

$$
\gamma_j=\max_{Q(a)>0}\frac{g_j(a)}{p_{\mathrm{work}}(Q(a))},\qquad
R_j^{\mathrm{pass}}-R_j^{\mathrm{ind}}=\alpha_j\gamma_j,\qquad
\gamma_j=G_j(U_j)+O(A_j).
\tag{11.3}
$$

The same exact independent optimum holds for equality budgets. A
maximizing deterministic schedule has charge of order $M_j$ and can
be mixed with the passive schedule with probability
$\alpha_j/p_{\mathrm{work}}(Q)$.

**Theorem 11.1 (Finite-row suffix bound).** A constant $C$, depending
on the fixed design and limiting horizon but not on the budget or
suffix length, satisfies, for all sufficiently large rows and every
$0\le m\le M_j$,

$$
R_j^{\mathrm{pass}}-R_j^{(m)}
\le\alpha_j\max\left\{\gamma_j+CA_j,
             \mathcal B_j(mw_j)+CA_j\sqrt{1+j}\right\}.
\tag{11.4}
$$

The bound also holds when both constraints are exact equalities.

**Theorem 11.2 (Proper subcritical suffixes).** If $U\le T$ and
$0<\bar v<U$ is fixed, then, uniformly over $0<\alpha_j\le1/2$ and
integers $m$ with $mw_j\le\bar v$,

$$
0\le R_j^{\mathrm{ind}}-R_j^{(m)}\le C_{\bar v}\alpha_jA_j.
\tag{11.5}
$$

If $U<T$, the uniform small-horizon bound of Theorem A in the
[joint-depth proof](../next-rotor-joint-stopping-scale-20261203/proof.txt)
also gives, for $1\le m$ in this range,

$$
0\le R_j^{\mathrm{ind}}-R_j^{(m)}
\le C_{\bar v}\alpha_j\min\{mw_j,A_j\}.
\tag{11.6}
$$

These statements include exact equality budgets. In particular,
at $U=1/2$, every fixed proper positive duration $0<v<U$ with
$m_jw_j\to v$ has gain $O(\alpha_jA_j)$, without requiring
$\alpha_j\to0$ or a lower bound on $\alpha_j$.

There is also a sufficient condition for approaching the whole row.
If $U<T$, $n_j=M_j-m_j$ and

$$
\frac{n_jw_j}{A_j\sqrt{1+j}}\longrightarrow\infty,
\tag{11.7}
$$

then $R_j^{\mathrm{ind}}-R_j^{(m_j)}=O(\alpha_jA_j)$. At $n_j=0$
the bound supplied here remains the unrestricted
$O(\alpha_jA_j\sqrt{1+j})$ bound from (8.2). Neither its improvement
to $O(\alpha_jA_j)$ at that endpoint nor a sharp transition scale is
asserted.

**Theorem 11.3 (Attained rare-budget suffix coefficient).** Let
$m_jw_j\to v$ with $0<v\le U$ and let $\alpha_j\to0$ at any rate.
For inequalities or exact equalities in (11.1),

$$
\begin{aligned}
R_j^{\mathrm{pass}}-R_j^{(m_j)}
 &=\alpha_j\left[\max\{G(U),\mathcal B(v)\}+o(1)\right],\\
R_j^{\mathrm{ind}}-R_j^{(m_j)}
 &=\alpha_j\left[(\mathcal B(v)-G(U))_++o(1)\right].
\end{aligned}
\tag{11.8}
$$

Finite-row physical policies attain the coefficients with both work
budgets exactly saturated. No relation between $\alpha_j$ and $A_j$
is required. If $U>T$, there is a unique $v_{\mathrm{crit}}(U)\in(0,T)$
such that $G(v_{\mathrm{crit}})=G(U)$. The feedback coefficient in
the second line is positive exactly when $v>v_{\mathrm{crit}}$, and
equals the unrestricted rare-budget coefficient when $v\ge T$.
For the same physical design with total horizon $U=2$,

$$
v_{\mathrm{crit}}(2)\in(0.3809,0.3811),\qquad
\mathcal B(1/2)-G(2)\in(0.00753,0.00755).
\tag{11.9}
$$

For the original total horizon $U=1/2$, the feedback coefficient in
(11.8) is zero for every $0<v\le U$.

### 11.1. Uniform physical inputs

At an actual action boundary put
$X=\log(p_{1,j}^x(Y_2\mid t)/p_{0,j}^x(Y_2\mid t))$. The first
window and the action-selection kernel contribute no arm likelihood.
The fourth-order cancellations of §8.1 give, uniformly in history,
current first window, chosen action and arm,

$$
\begin{gathered}
|X|\le CA_j,\qquad
\mathbb E_hX=(2h-1)w_jF_j(x^2)/2+O(w_j^2),\\
\mathbb E_hX^2=w_jF_j(x^2)+O(w_j^2),\qquad
\mathbb E_hX^3=O(w_j^2),\qquad
\mathbb E_h|X|^4=O(w_j^2),\\
D_{\mathrm{KL}}(p_{h,j}^x(\cdot\mid t)\Vert
                        p_{h,j}^0(\cdot\mid t))\le Cw_jx^2.
\end{gathered}
\tag{11.10}
$$

For posterior log odds $l$ and $n$ remaining runs, §8.1 bounds the
gain of every causal continuation over the same passive continuation
by $H_j(nw_j,l)+CA_j$, where

$$
H_j(u,l)=\int_{c_ju}^{d_ju}
\frac{e^{-s/8-l^2/(2s)}}{4\sqrt{2\pi s}\cosh(l/2)}\,ds
\le G_j(u).
\tag{11.11}
$$

A fixed maximizing kick attains this comparison to $CA_j$. Thus an
arbitrary continuation can improve on that fixed continuation by at
most $2CA_j$, from every common prefix history. The estimate includes
an already exposed first window. Its uniform error is essential:
with terminal smoothing time $w_j$, the drifted heat-semigroup
remainders sum to
$\sum_{k<n}Cw_j^2[1+(w_j+kd_jw_j)^{-3/2}]=O(A_j)$; removal of the
smoothing has the same order. This uses the signed third moment in
(11.10), not just a third absolute-moment bound.

On a complete observed record and seed, all requested actions are
fixed. The actual conditional momentum density relative to product
standard Gaussians is a product of mean-one factors $1+O(A_j)$.
Its second moment and reciprocal first moment are bounded by
$(1+Cw_j)^{M_j}\le C$. Reference work is $N(Q,4Q)$ for $Q>0$.
Cauchy–Schwarz therefore gives the actual conditional bounds

$$
\mathbb P_h(W>0\mid\mathrm{record})\ge c_{\mathrm{work}}>0,
\qquad
\mathbb P_h(W\le0\mid\mathrm{record})\le Ce^{-Q/16}
\quad(Q>0).
\tag{11.12}
$$

At $Q=0$ work is exactly zero. On any fixed seed branch, if its
unconditional arm-$h$ work chance is $h_h$, then
$\mathbb P_h(Q>0)\le Ch_h$ and
$\mathbb P_h(Q>K)\le h_h/(1-Ce^{-K/16})$ for sufficiently large $K$.
These statements retain action/readout/momentum dependence; they do
not identify positive work with activation or positive charge.

### 11.2. A split by the fixed prefix charge

Condition on the entire independent seed, including uniforms for
later randomization. Let $Q_p$ be the now deterministic charge of
the first $M_j-m$ actions, $g$ the branch's gain over the full passive
row, $h_h$ its actual arm-$h$ work chance and $h=(h_0+h_1)/2$.
Set $K=32\log(1/A_j)$, so $e^{-K/16}=A_j^2$.

If $Q_p>K$, every record has $Q>K$. Equation (11.12) gives
$h_h\ge1-CA_j^2$. Compare the branch with the deterministic schedule
using the same prefix and $m$ fixed maximizing kicks. By (11.11)
the branch improves on that reference by at most $2CA_j$. The
reference's gain is at most
$\gamma_jp_{\mathrm{work}}(Q_{\mathrm{ref}})\le\gamma_j$.
For nonnegative $g$, division by the lower bound on $h$ gives

$$
g\le h(\gamma_j+CA_j).
\tag{11.13}
$$

Negative gains satisfy this bound as well.

If $Q_p\le K$, erase virtual requests until the first one taking
their cumulative squared size above $2K$, and execute that request
and all later requests. Evaluate the original request functions on
the comparison experiment's own observations and virtual action
record. The comparison prefix is passive. Its trigger cannot occur
among the first $M_j-m$ runs, so at most $m$ runs remain, including
the trigger run.

Use common observation-and-seed coordinates, reconstructing each
policy's executed actions separately. Let $E$ be the first nonzero
virtual-request event. The original and erased laws in arm $h$
have common mass $p_h$ on $E$, agree on $E^c$ and agree through the
first request. The suppressed charge is at most $2K\mathbf1_E$.
The KL chain rule and disintegration on $E$ give

$$
\begin{aligned}
D_{\mathrm{KL}}(P_h\Vert P_h^{\mathrm{erase}})&\le Cw_jKp_h,\\
\|P_h-P_h^{\mathrm{erase}}\|_{\mathrm{TV}}
 &\le Cp_hA_j\sqrt K\le Ch_hA_j\sqrt K,\\
\mathbb P_h^{\mathrm{erase}}(\mathrm{trigger})
 &\le h_h[1+Ce^{-2K/16}+CA_j\sqrt K].
\end{aligned}
\tag{11.14}
$$

The last line uses that the trigger is $\{Q>2K\}$ on original
coordinates and then applies (11.12) and total variation. For $p_h=0$
the laws agree. The localization on $E$ is what preserves the factor
$h_h$; global Pinsker alone would lose it.

Through the triggering first window the erased and fully passive
experiments have identical stopped-prefix laws. On no trigger their
full laws agree. At every trigger, the posterior is therefore common,
and (11.11) bounds continuation gain by
$\mathcal B_j(mw_j)+CA_j$. Integrate under the equal-prior mixture,
use (11.14), and return to the original experiment to obtain

$$
g\le h[\mathcal B_j(mw_j)+CA_j\sqrt{1+j}].
\tag{11.15}
$$

If $h=0$, (11.12) forces zero charge almost surely and $g=0$.
For all other branches use (11.13) or (11.15). Revealing the seed
makes both risk and each arm's chance cost decompose exactly, and
$\mathbb E_{\mathrm{seed}}h\le\alpha_j$. Averaging proves (11.4).
Equality-feasible policies satisfy the same converse.

### 11.3. The subcritical gap and the rare-budget converse

The function $G$ increases strictly to $T$ and decreases strictly
after $T$. If $U\le T$ and $\bar v<U$, then
$\mathcal B(\bar v)=G(\bar v)<G(U)$. Uniform convergence of the
rates, (11.3), and $A_j\sqrt{1+j}\to0$ show that the second term in
(11.4) is below $\gamma_j$ for all $mw_j\le\bar v$ and sufficiently
large rows. Subtract (11.3) to obtain (11.5). Nesting gives its
nonnegative lower bound for both budget classes.

For $U<T$, Theorem A of the joint-depth proof supplies
$C\alpha_jmw_j$ whenever $mw_j\le\delta_0$ for a fixed
$\delta_0>0$. Apply it when $mw_j\le A_j$ and apply (11.5) otherwise;
this proves (11.6). No fixed-depth asymptotic remainder is used.

For (11.7), $G_j'$ has a uniform positive lower bound near $U<T$.
When $m_jw_j$ approaches $U_j$,
$G_j(U_j)-\mathcal B_j(m_jw_j)\ge c_*n_jw_j$; away from $U$ the
gap is bounded below by a positive constant. Condition (11.7)
therefore makes (11.15) smaller than $h\gamma_j$, and (11.13)
gives the asserted $O(\alpha_jA_j)$ bound.

For $m_jw_j\to v>0$, (11.4) and (11.3) give the converse in (11.8).
The independent optimizer already attains the coefficient $G(U)$
with both budgets exact. It remains to attain $\mathcal B(v)$ when
that number is strictly larger than $G(U)$.

### 11.4. Exact physical attainment without a shrinking-band local limit

Put $u=\min\{v,T\}$. In the remaining case $\mathcal B(v)>G(U)$,
one has $u<U$. Choose
$n_j=\min\{m_j,\lfloor T_j/w_j\rfloor\}$ and $k_j=M_j-n_j$.
Then $n_jw_j\to u>0$ and $k_jw_j\to U-u>0$. Remain passive for
the first $k_j$ completed runs. On activation use the fixed positive
kick $x=\sqrt{q_j^\dagger}$ on all $n_j$ remaining runs, where
$F_j(q_j^\dagger)=d_j$; otherwise remain passive. Uniform rate
convergence and $d>c$ imply $\inf_jq_j^\dagger>0$ for large $j$.
Since $n_j\le m_j$, this policy is in the required suffix class.
Its activation rule ignores the next first window, while the
decoder still receives that window.

Let $\Lambda_j$ be the exact completed passive-prefix log likelihood.
The independent-increment moments in (11.10) imply, under arm $h$,

$$
\Lambda_j\ \Longrightarrow\
N((2h-1)c(U-u)/2,c(U-u)).
$$

For fixed $e>0$ define $A_+=\{e/2<\Lambda_j<e\}$ and
$A_-=\{-e<\Lambda_j<-e/2\}$. Put

$$
\begin{gathered}
\Delta_+=P_1(A_+)-P_0(A_+),\qquad
\Delta_-=P_0(A_-)-P_1(A_-),\\
a_+=\min\{1,\Delta_-/\Delta_+\},\qquad
a_-=\min\{1,\Delta_+/\Delta_-\},\\
z_j(e)=a_+P_h(A_+)+a_-P_h(A_-).
\end{gathered}
\tag{11.16}
$$

Exact tilting $dP_1=e^{\Lambda_j}dP_0$ makes both imbalances positive
and the last mass independent of $h$, for all sufficiently large
rows at each fixed $e$. The fixed-radius normal limit gives a
positive lower bound on $z_j(e)$. From $1,1/2,\ldots,1/j$ take the
smallest qualifying radius $e_j$ with positive imbalances and
$z_j(e_j)\ge2\alpha_j$. Every fixed grid radius eventually qualifies,
so $e_j$ exists eventually and tends to zero at any rate of
$\alpha_j\to0$. This uses no local limit on a prescribed shrinking
band and no finite-row arm-reflection identity.

Conditional on activation and the completed prefix, fresh momenta
on the active runs are independent standard normals in either arm.
Consequently the actual work is $N(Q_j,4Q_j)$ with
$Q_j=n_jq_j^\dagger$, and
$p_j=\Phi(\sqrt{Q_j}/2)\to1$, with $p_j\ge1/2$. On $A_\pm$
activate with independent probability
$a_\pm\alpha_j/[p_jz_j(e_j)]\le1$. Thus, exactly at each sufficiently
large finite row,

$$
\mathbb P_h(\mathrm{activation})=\frac{\alpha_j}{p_j},\qquad
\mathbb P_h(W>0)=\frac{\alpha_j}{p_j}p_j=\alpha_j
\quad(h=0,1).
\tag{11.17}
$$

Without activation $W=0$. The acceptance kernel is common to the
arms and adds no likelihood conditional on the observed prefix and
seed. Every accepted prefix has $|\Lambda_j|\le e_j$. By (11.11)
its conditional continuation gain is
$H_j(n_jw_j,\Lambda_j)+O(A_j)=G(u)+o(1)$ uniformly. Averaging over
the common mixture activation mass $\alpha_j/p_j$ gives gain
$\alpha_j[\mathcal B(v)+o(1)]$. All work and all passive observations
are retained. Taking the better of this policy and the independent
optimizer proves (11.8) with exact budgets as well as inequalities.
Strict monotonicity of $G$ on $(0,T)$ proves the threshold assertion.

### 11.5. A sublinear bound for the exact finite-depth hierarchy

Use precisely the ideal action laws of the joint-depth proof. For
independent Haar phases $u_0,u_1$ and $0\le\theta\le B$, put
$\eta=2^{-L^2}$,
$a_0(\theta)=\sqrt{5/4-\cos\theta}$,
$a_1(\theta)=\sqrt{1+\eta^2-2\eta\cos(L\theta)}$ and
$D_\theta=2a_0(\theta)\cos(2\pi u_0)+2a_1(\theta)\cos(2\pi u_1)$.
These centered symmetric laws have a common finite support bound.
Write $I(\theta)=\mathbb ED_\theta^2$, $I(\theta_*)=d$ and

$$
\begin{gathered}
r_\theta(s)=\tfrac12[\mathbb E|s+D_\theta|-|s|],\qquad V_0=0,\\
V_m(s)=\max_{0\le\theta\le B}
       \{r_\theta(s)+\mathbb EV_{m-1}(s+D_\theta)\},\qquad
J_m=\int_{\mathbb R}V_m(s)\,ds-\frac{md}{2}.
\end{gathered}
\tag{11.18}
$$

**Theorem 11.4 (Sublinear ideal hierarchy).** There is a constant
$C<\infty$ such that

$$
0\le J_m\le C\sqrt{m\log(m+2)},\qquad J_m/m\longrightarrow0.
\tag{11.19}
$$

**Proof.** Let $U_m(s)=|s|+2V_m(s)$ and let
$U_m^*(s)=\mathbb E|s+D_{\theta_*,1}+\cdots+D_{\theta_*,m}|$ for
independent increments. Then
$U_m(s)=\max_\theta\mathbb EU_{m-1}(s+D_\theta)$ and
$U_m\ge U_m^*\ge|s|$. Backward conditioning identifies $U_m$ with
the supremum of $\mathbb E|s+S_m|$ for causal choices of centered
bounded increments.

For $t\ge1$ put $\psi_t(s)=\mathbb E|s+\sqrt{dt}N|$. It is convex
and $\|\psi_t^{(4)}\|_\infty\le Ct^{-3/2}$. Taylor expansion through
degree three, symmetry and $\mathbb ED_\theta^2\le d$ give

$$
\mathbb E\psi_t(s+D_\theta)
\le\psi_t(s)+\frac d2\psi_t''(s)+Ct^{-3/2}
\le\psi_{t+1}(s)+C't^{-3/2}.
$$

The last comparison follows from the same expansion for an independent
$N(0,d)$ increment. At $\theta_*$ both comparisons have two-sided
absolute error $Ct^{-3/2}$. Since
$|s|\le\psi_1(s)\le|s|+C$ and $\sum_{t\ge1}t^{-3/2}<\infty$,
monotone induction bounds the controlled and fixed recursions against
the same $\psi_{m+1}$, giving
$0\le U_m(s)-U_m^*(s)\le C_0$ uniformly in $s,m$.

Azuma–Hoeffding for each controlled bounded-increment martingale,
and the mean-zero crossing identity, also give
$U_m(s)-|s|\le C_1\sqrt m\exp[-s^2/(C_2m)]$. For $s\ge0$ the
identity is
$\mathbb E|s+S_m|-s=2\int_s^\infty\mathbb P(S_m<-z)\,dz$;
the other half-line is analogous. Therefore

$$
0\le U_m-U_m^*
\le\min\{C_0,C_1\sqrt m\,e^{-s^2/(C_2m)}\}.
$$

For the fixed policy,
$\int_{\mathbb R}(U_m^*(s)-|s|)/2\,ds
=\mathbb E(S_m^*)^2/2=md/2$. Hence
$J_m=\tfrac12\int(U_m-U_m^*)$. Split at
$|s|=\sqrt{K_0m\log(m+2)}$ with $K_0>2C_2$. The uniform bound
controls the inner integral by $C\sqrt{m\log(m+2)}$, and the
Gaussian tail makes the outer integral bounded. This proves
(11.19). $\square$

The strict increase of $J_m$ proved in the joint-depth proof is
compatible with (11.19). This theorem concerns the exact limiting
recursion. It does not insert $m_j\to\infty$ into that proof's
nonuniform fixed-depth physical expansion. The physical joint-limit
claims (11.4)–(11.8) have their separate proofs above. Boundedness of
$J_m$, and the sharp microscopic physical remainder for positive
suffix duration, remain unresolved here.

### 11.6. Sources, verification and limits

The physical conditional moments, posterior-uniform continuation
comparison, latent-work bounds and exact independent optimization
are reused from §§8.1–8.3 and (10.29). The policy class, the uniform
small-horizon estimate used in (11.6), and the exact ideal recursion
are from the [joint-depth proof](../next-rotor-joint-stopping-scale-20261203/proof.txt).
The two-band balancing construction is the exact physical method
of §3, applied here at a deterministic completed prefix with a
restricted remaining suffix.

The [proof](../next-rotor-positive-mesoscopic-feedback-20261204/proof.txt)
provides the seed-branch split, the strict-gap improvement, the
attained suffix coefficient and the sublinear hierarchy estimate.
The [independent audit](../next-rotor-positive-mesoscopic-feedback-20261204/independent-audit.txt)
checks these claims relative to this theory at pin
`59eed46b006e3b8ad57abcabc29d14ce9a168011`.
The [interval replay](../next-rotor-positive-mesoscopic-feedback-20261204/replay.py),
using Python 3.12 or newer and mpmath, certifies the rate maximum,
$T\in(0.9679,0.9680)$, $G(1/2)-G(1/4)>0.0206$ and (11.9).
It uses an explicit Taylor-integral remainder for Gaussian tails;
it is neither a simulation nor a verification of the analytic proof.

These are ordinary analytic results under the stated physical model.
No new Lean/kernel verification, literature novelty, sharp
$O(\alpha_jA_j)$ lower bound, or unrestricted higher-order expansion
outside §10's transfer window is claimed. The first-order result
(11.8) requires $\alpha_j\to0$; the finite-row bounds (11.4)–(11.6)
do not. Equality of first-order coefficients leaves room for the
strict finite-row separations established in §9 and the joint-depth
proof.

## 追加锚（本行以下为增补区）

## 12. Endogenous passive acquisition and the sharp mean-exposure limit

Retain the physical experiment of Definitions 1.1–1.2 and the exact-tie
design of §§9 and 11. Write $\lambda=1+\sqrt2$, $\lambda'=1-\sqrt2$,
$g=4\pi^2$, $\mu=2\sqrt2$, $r_j=\lambda$,
$\kappa=(\lambda-\lambda')^2\log(2)/(g\lambda)$,
$B=3.27$, $b=B^2/(\lambda\log(2))$,
$A_j=e^{-g\mu j/2}$ and $w_j=A_j^2$. Retain the actual wrapped
position records, fresh physical preparations conditional on the arm,
equal prior, and revealed random seed independent of the arm and runs.
The passive information rate is the full two-character quantity
$c_j=F_j(0)\to c>0$ from (7.1). In this design

$$
c=2\left[\frac14+(1-2^{-\lambda^2})^2\right].
\tag{12.1}
$$

This section explicitly changes the acquisition rule. Instead of giving
the decoder all observations through a fixed deterministic cap, acquire
only $\tau_j$ completed runs and give it exactly those physical records,
the seed and the acquired length. Stopping occurs between completed
runs. Every action is $x_i=0$, including on any acquired padding runs.
Consequently actual impulse work is

$$
W=\sum_{i=1}^{\tau_j}(x_i^2+2x_iZ_i)=0
\quad\hbox{pathwise},\qquad
P_h(W>0)=0\le\alpha_j\quad(h=0,1).
\tag{12.2}
$$

Momentum and realized work remain unobserved. Equation (12.2) satisfies
the chance inequalities at every positive budget; it does not saturate
positive work budgets. The first two constructions below have bounded
scaled horizons. The sharp mean-exposure theorem allows finite-mean
stopping without a prescribed deterministic cap.

### 12.1. Passive likelihoods at deterministic and stopped horizons

Let $O_i$ be the full observed record of passive run $i$ and let

$$
X_{j,i}=\log\frac{p_{1,j}^0(Y_{2,i}\mid Y_{1,i})}
                         {p_{0,j}^0(Y_{2,i}\mid Y_{1,i})},
\qquad \Lambda_{j,n}=\sum_{i=1}^n X_{j,i},\qquad \Lambda_{j,0}=0.
$$

The initial Haar readout and first-window marginal are common to the
arms. Hence this is the log likelihood of the full physical record, not
a substitute observation. Under each arm its increments are independent
and identically distributed within a row. Integrating the uniform
physical identities (8.3), equivalently (11.10), gives

$$
\begin{gathered}
|X_{j,i}|\le\varepsilon_j:=C_X A_j,\qquad
E_h X_{j,i}=(2h-1)c_jw_j/2+O(w_j^2),\\
E_h X_{j,i}^2=c_jw_j+O(w_j^2),\qquad
E_h X_{j,i}^3=O(w_j^2),\qquad
E_h|X_{j,i}|^4=O(w_j^2).
\end{gathered}
\tag{12.3}
$$

All constants are independent of the number of acquired runs. In
particular, with $d_{h,j}=D(P_{h,j}^{\rm run}\Vert
P_{1-h,j}^{\rm run})$, one has

$$
d_{h,j}=c_jw_j/2+O(w_j^2)>0
\quad\hbox{for all sufficiently large }j.
\tag{12.4}
$$

If $n_jw_j\to t>0$, the centered increments satisfy Lindeberg's
condition because their maximum absolute size tends to zero. Their
variance sum tends to $ct$, while their mean sum tends to
$(2h-1)ct/2$. Thus, under the actual physical arm $h$,

$$
\Lambda_{j,n_j}\Longrightarrow N((2h-1)ct/2,ct),\qquad
R_j^{\rm pass}(n_j)\longrightarrow
R_0(t):=\Phi(-\sqrt{ct}/2).
\tag{12.5}
$$

The risk conclusion follows from the equal-prior likelihood threshold
at zero and continuity of the limiting laws there. Disjoint blocks give
independent Gaussian limits jointly under each fixed arm. These claims
only concern deterministic block lengths.

For later use let $\mathcal F_n=\sigma(S,O_1,\ldots,O_n)$, where $S$
contains all independent policy and decision randomization. For any
common $\mathcal F_n$-stopping rule $\tau$ finite almost surely under
both arms, its stopped transcript has exactly the likelihood

$$
\frac{dP_1^\tau}{dP_0^\tau}=e^{\Lambda_{j,\tau}}.
\tag{12.6}
$$

Indeed, on each disjoint stratum $\{\tau=n\}$ the common policy
indicator and seed law cancel, leaving the product of the $n$ physical
run likelihoods. Summing these finite-prefix identities proves (12.6)
on the stopped sigma algebra. There is no additional factor equal to
the ratio of the marginal length probabilities: length is already a
function of the stopped record and seed.

### 12.2. A rare independent horizon defeats alpha-relative truncation

**Theorem 12.1.** Fix $0<U<V<\infty$ and any $0<\alpha_j\to0$.
There is a passive acquisition rule with $0\le w_j\tau_j\le V$ and
$w_j\tau_j\to U$ in every finite $L^p$, whose improvement over
$\lfloor U/w_j\rfloor$ passive runs divided by $\alpha_j$ tends to
infinity.

**Proof.** Put $n_j=\lfloor U/w_j\rfloor$,
$m_j=\lfloor V/w_j\rfloor$, and $\beta_j=\sqrt{\alpha_j}$. Use the
independent revealed seed to acquire $m_j$ runs with probability
$\beta_j$ and $n_j$ otherwise. Choose the optimal actual passive
likelihood test on each branch. The seed does not change the equal
prior, so the exact finite-row risk is

$$
R_j^{\rm mix}=(1-\beta_j)R_j^{\rm pass}(n_j)
                         +\beta_jR_j^{\rm pass}(m_j).
\tag{12.7}
$$

For each finite $p\ge1$,
$E|w_j\tau_j-U|^p\le w_j^p+\beta_j(V-U+w_j)^p\to0$.
Equation (12.5) yields

$$
\frac{R_j^{\rm pass}(n_j)-R_j^{\rm mix}}{\beta_j}
\longrightarrow R_0(U)-R_0(V)>0.
\tag{12.8}
$$

Since $\beta_j/\alpha_j\to\infty$, the assertion follows. The
finite-row subtraction in (12.7) is exact before taking limits, so no
condition relating $\alpha_j$ to $A_j$ is needed. $\square$

Thus even bounded scaled horizons and convergence in every finite
$L^p$ do not imply a negligible risk change on the $\alpha_j$ scale.
This example compares with a fixed-length baseline. It is no
obstruction to comparison with the passive baseline allowed the same
random horizon law, against which its work-control gain is zero.

### 12.3. Strict adaptive acquisition gain at the same exposure budget

**Theorem 12.2.** For every $U>0$ there is a passive two-stage physical
acquisition rule, for all sufficiently large rows, such that

$$
E_h[w_j\tau_j]\le U\quad(h=0,1),\qquad
w_j\tau_j\le U+\delta,
\tag{12.9}
$$

for a sufficiently small fixed $\delta\in(0,U/2)$, and its Bayes risk
has limit strictly below $R_0(U)$. If literal equality
$E_0[w_j\tau_j]=E_1[w_j\tau_j]=U$ is required, a balanced version with
additional passive padding retains the strict gain and has maximum
exposure at most $U+2\delta+w_j$.

**Proof of the inequality-budget assertion.** Choose a fixed $a>0$
so small that

$$
p(U,a):=P\{|N(cU/2,cU)|\le a\}<1/2.
$$

Reflection gives the same probability for mean $-cU/2$. Continuity in
the exposure implies $p(U-\delta,a)<1/2$ with a strict margin for all
sufficiently small $\delta>0$. Start with
$n_j=\lfloor(U-\delta)/w_j\rfloor$ passive runs. If the literal
completed-prefix likelihood satisfies $|\Lambda_{j,n_j}|\le a$,
acquire $m_j=\lfloor2\delta/w_j\rfloor$ additional passive runs;
otherwise stop. Use the likelihood test on the full acquired record.
The common selection rule contributes no extra likelihood by (12.6).
By (12.5), in both arms and for all large rows,
$P_h\{|\Lambda_{j,n_j}|\le a\}<1/2$. Therefore

$$
E_h[w_j\tau_j]
=n_jw_j+m_jw_jP_h\{|\Lambda_{j,n_j}|\le a\}
\le U-\delta+2\delta P_h\{|\Lambda_{j,n_j}|\le a\}<U.
\tag{12.10}
$$

The maximum exposure is $w_j(n_j+m_j)\le U+\delta$.

To compute the limiting risk, pre-generate an independent potential
second block conditional on each arm; unacquired observations are not
given to the policy or decoder. The actual two-block laws converge to
independent Gaussian likelihood increments of exposures $U-\delta$
and $2\delta$. The selection and decision maps are discontinuous only
at prefix likelihood $\pm a$, prefix likelihood zero, and total
likelihood zero. Each boundary has zero probability under the limiting
law, so bounded error indicators converge in expectation.

In that limiting experiment, acquiring the second block on every
prefix would give risk $R_0(U+\delta)$. At each fixed prefix $l$,
additional data cannot increase optimal posterior error. Its conditional
improvement is at most the probability that the optimal final sign
differs from the prefix sign. On $|l|>a$, that requires $|Y|\ge a$,
where under either conditional arm the fresh log likelihood is
$Y\sim N(\pm c\delta,2c\delta)$. When $c\delta<a/2$,

$$
P_h\{|Y|\ge a\}\le
2\exp[-a^2/(16c\delta)].
\tag{12.11}
$$

The same bound holds for every posterior mixture of the two arms.
Removing the second block only on $|l|>a$ consequently gives limiting
risk at most

$$
R_0(U+\delta)+2e^{-a^2/(16c\delta)}<R_0(U)
\tag{12.12}
$$

for sufficiently small fixed $\delta$, since

$$
-R_0'(U)=\frac{\sqrt c}{4\sqrt U}\,
\phi(\sqrt{cU}/2)>0.
\tag{12.13}
$$

The limiting gain is at least
$\delta\sqrt c\,\phi(\sqrt{cU}/2)/(4\sqrt U)
-O(\delta^2)-2e^{-a^2/(16c\delta)}$, and hence the actual physical
rows have a positive limiting separation. This is convergence of
physical testing risks, not a Gaussian sensor assumption at finite $j$.

**Exact equality of the two armwise means.** Let
$E_j=\{|\Lambda_{j,n_j}|\le a\}$ and
$\Delta_j=P_1(E_j)-P_0(E_j)\to0$. Define the prefix bands
$B_{+,j}=\{a/2<\Lambda_{j,n_j}<a\}$ and
$B_{-,j}=\{-a<\Lambda_{j,n_j}<-a/2\}$. Exact likelihood tilting
and (12.5) imply

$$
\begin{split}
D_{+,j}&=P_1(B_{+,j})-P_0(B_{+,j})\longrightarrow D_+>0,\\
D_{-,j}&=P_0(B_{-,j})-P_1(B_{-,j})\longrightarrow D_->0.
\end{split}
$$

If $\Delta_j\ge0$, suppress continuation on $B_{+,j}$ with
independent probability $\Delta_j/D_{+,j}$; if $\Delta_j<0$, suppress
it on $B_{-,j}$ with probability $-\Delta_j/D_{-,j}$. These are valid
probabilities tending to zero for all large rows. The resulting common
policy has continuation probability $p_j$ exactly equal in the two
arms, with $p_j\to p(U-\delta,a)<1/2$. Suppression changes risk by
$o(1)$, so the strict limiting gain remains.

Its common expected run count is $n_j+m_jp_j$. Put
$D_j=U/w_j-n_j-m_jp_j\ge0$. Independently choose an integer $K_j$
supported on $\lfloor D_j\rfloor,\lceil D_j\rceil$ with expectation
$D_j$, and, after this balanced stopping rule, acquire another $K_j$
passive runs. The choice is in the revealed seed. The composite count
is still a stopping time, and

$$
E_h[w_j(\tau_j+K_j)]=U\quad(h=0,1),\qquad
w_j(\tau_j+K_j)
\le U+m_jw_j(1-p_j)+w_j\le U+2\delta+w_j.
\tag{12.14}
$$

The optimal decoder can ignore padding, so its risk cannot increase.
All received observations may instead be used by their true likelihood
test. This proves exact exposure matching without any finite-row
arm-reflection assumption. $\square$

### 12.4. Sharp passive sequential risk under armwise mean exposure

Let $\mathcal R_j(U)$ be the infimum equal-prior risk over all common
randomized stopping times $\tau\in\mathbb N_0$ for the completed-run
filtration, with $E_h\tau<\infty$ and $E_h[w_j\tau]\le U$ for both
arms, using only the acquired passive physical records and seed. There
is no deterministic horizon bound in this class.

**Theorem 12.3.** For every $U>0$,

$$
\lim_{j\to\infty}\mathcal R_j(U)
=q_U:=\frac1{1+e^{\ell_U}},\qquad
\ell_U\tanh(\ell_U/2)=cU/2.
\tag{12.15}
$$

The positive root is unique because
$\ell\mapsto\ell\tanh(\ell/2)$ increases continuously from zero to
infinity. The same limit holds if both mean-exposure constraints are
required to be exact equalities. Moreover $q_U<R_0(U)$ for every $U>0$.

**Converse by stopped KL.** For any feasible stopping policy, (12.6)
and the exact summation identity give

$$
D(P_h^\tau\Vert P_{1-h}^\tau)
=E_h[(2h-1)\Lambda_{j,\tau}]
=d_{h,j}E_h\tau.
\tag{12.16}
$$

To justify the summation, the event $\{\tau\ge i\}$ is
$\mathcal F_{i-1}$-measurable and independent of the fresh $i$th run
under arm $h$. Also
$\sum_i E_h[|X_{j,i}|\mathbf1_{\{\tau\ge i\}}]
\le\varepsilon_jE_h\tau<\infty$. Thus Fubini applies without an
unproved uniform-integrability assertion. The seed may be revealed
initially and $\tau=0$ is permitted. From (12.4) the two divergences
are at most

$$
\frac{d_{h,j}}{w_j}U=cU/2+o(1),
\tag{12.17}
$$

uniformly over the feasible policies.

Write $e_0=P_0(\widehat h=1)$, $e_1=P_1(\widehat h=0)$ and
$q=(e_0+e_1)/2$. An optimal decision has $q\le1/2$; a decision with
larger risk already satisfies the claimed lower bound. Data processing
to the binary decision, with its labels reversed for the second arm,
gives

$$
\begin{split}
D(\operatorname{Ber}(e_0)\Vert\operatorname{Ber}(1-e_1))
&\le d_{0,j}E_0\tau,\\
D(\operatorname{Ber}(e_1)\Vert\operatorname{Ber}(1-e_0))
&\le d_{1,j}E_1\tau.
\end{split}
$$

Joint convexity, averaging these two inequalities, yields

$$
D(\operatorname{Ber}(q)\Vert\operatorname{Ber}(1-q))
=(1-2q)\log\frac{1-q}{q}\le cU/2+o(1).
\tag{12.18}
$$

The left side is strictly decreasing from infinity to zero on
$(0,1/2]$. Writing $\ell=\log((1-q)/q)$ gives
$1-2q=\tanh(\ell/2)$. Equations (12.18)–(12.15) prove
$\liminf_j\mathcal R_j(U)\ge q_U$.

**Attainment by actual likelihood exits and vanishing overshoot.** Fix
$0<\ell<\ell_U$. Stop at

$$
\tau_{j,\ell}=\inf\{n\ge1:\ |\Lambda_{j,n}|\ge\ell\},
\tag{12.19}
$$

and choose the sign of $\Lambda_{j,\tau_{j,\ell}}$. The likelihood
increment bound in (12.3) implies both
$|\Lambda_{j,\tau_{j,\ell}\wedge n}|\le\ell+\varepsilon_j$ and
the exit overshoot bound
$\ell\le|\Lambda_{j,\tau_{j,\ell}}|\le\ell+\varepsilon_j$
when exit occurs. At each deterministic truncation, summation gives

$$
d_{h,j}E_h(\tau_{j,\ell}\wedge n)
=E_h[(2h-1)\Lambda_{j,\tau_{j,\ell}\wedge n}]
\le\ell+\varepsilon_j.
\tag{12.20}
$$

Monotone convergence proves
$E_h\tau_{j,\ell}\le(\ell+\varepsilon_j)/d_{h,j}<\infty$ in both
arms, and hence almost-sure termination. Applying (12.6) therefore gives

$$
E_1e^{-\Lambda_{j,\tau_{j,\ell}}}=1,
\qquad E_0e^{\Lambda_{j,\tau_{j,\ell}}}=1.
\tag{12.21}
$$

Alternatively the reciprocal likelihood martingales stopped at
$\tau_{j,\ell}\wedge n$ are uniformly bounded by
$e^{\ell+\varepsilon_j}$, so bounded convergence proves (12.21).
This supplies the missing condition that an unrestricted optional
stopping assertion alone would not supply.

If $e_{h,j}$ is the arm-$h$ error of (12.19), bounded overshoot in
(12.21) yields

$$
1=(1-e_{h,j})e^{-\ell}+e_{h,j}e^{\ell}+O_\ell(A_j),
\qquad e_{h,j}\longrightarrow q(\ell):=\frac1{1+e^{\ell}}.
\tag{12.22}
$$

The signed stopped log likelihood has expectation
$\ell(1-2e_{h,j})+O(A_j)$. Using (12.16) gives, in each physical arm,

$$
w_jE_h\tau_{j,\ell}
=\frac{w_j}{d_{h,j}}
  [\ell(1-2e_{h,j})+O(A_j)]
\longrightarrow\frac2c\ell\tanh(\ell/2)<U.
\tag{12.23}
$$

For each fixed $\ell<\ell_U$, the rule is therefore exactly feasible
for both mean inequalities at every sufficiently large finite row.
Its risk tends to $q(\ell)$. First take the row limsup and then let
$\ell\uparrow\ell_U$ to obtain the upper bound in (12.15). No
interchange of the row limit with a random-time Gaussian approximation
is used. Theorem 12.2 supplies a feasible bounded-horizon policy with
limiting risk strictly below $R_0(U)$, proving the final strict
comparison as well. $\square$

**Exact mean-exposure equalities.** For a fixed $\ell<\ell_U$, let
$s_{h,j}=U-w_jE_h\tau_{j,\ell}$; both converge to the same strictly
positive slack by (12.23). On the stopped transcript put
$H_j=\{\Lambda_{j,\tau_{j,\ell}}>0\}$ and
$a_{h,j}=P_h(H_j)$. Equation (12.22) gives
$a_{1,j}-a_{0,j}\to1-2q(\ell)>0$. Set

$$
v_j=\frac{s_{1,j}-s_{0,j}}{a_{1,j}-a_{0,j}},\qquad
u_j=s_{0,j}-v_ja_{0,j}.
$$

Then $v_j\to0$ and both $u_j$ and $u_j+v_j$ are positive for large
rows. After the likelihood exit, use an independent seed uniform to
acquire a further nonnegative integer count $K_j$ with conditional mean
$(u_j+v_j\mathbf1_{H_j})/w_j$, using the two adjacent integers. This
is a common stopping policy with finite armwise means, and

$$
E_h[w_jK_j]=u_j+v_ja_{h,j}=s_{h,j}.
$$

Thus the total exposure has mean exactly $U$ in both arms, and optimal
decoding after padding cannot increase the exit test's risk. The same
limsup argument proves (12.15) for equalities; the converse follows
from their inclusion in the inequality class.

### 12.5. Attribution, source correspondence and scope

Sequential likelihood-ratio exit tests and the mean-sample-size method
are classical: Abraham Wald, *Sequential Analysis*, John Wiley & Sons,
1947; and Abraham Wald and Jacob Wolfowitz, “Optimum character of the
sequential probability ratio test,” *Annals of Mathematical Statistics*
19 (1948), 326–339. Stopped likelihoods, Wald's summation identity, KL
data processing and convexity, and overshoot control are prior methods.
Theorem 12.3 does not assert their invention or require invoking a
finite-row optimality theorem for a general experiment.

The additions here are the precise physical triangular-array claims:
the rare-horizon obstruction (12.8) for arbitrary $\alpha_j\to0$;
strict zero-impulse adaptive acquisition gain with both physical
armwise exposure budgets, including exact mean matching if requested;
and the sharp limit (12.15) for the actual wrapped-window passive
likelihoods. The constants and scaling come from this rotor's physical
two-character rate and the bounded likelihood increments. This is a
new continuation relative to the pinned manuscript, not a claim of
priority over all sequential-testing literature.

The source correspondence is as follows.

* Theory fixed pin `444aee2651634abe445811f9c7ef23bff1e2ff99`,
  `docs/develop/theory/ROTOR_JOINT_RARE_SIGNED_WORK_FEEDBACK.md`:
  Definitions 1.1–1.2 supply the actual preparations, records, work and
  fixed-cap policy class; (7.1) supplies $c_j$; §8.1, (8.3), and §11.1,
  (11.10), supply (12.3). Section 11 explicitly continues acquisition
  to its deterministic cap even after kicks stop.
* The supplied original
  `next-rotor-positive-mesoscopic-feedback-20261204/proof.txt`:
  its (11) gives these physical likelihood moments and its (21) gives
  the deterministic passive-prefix Gaussian limit. Its fixed-cap
  theorems are not extended by a change of notation.
* Main fixed pin `7b158d30298b7d438733499abd5f8163f45beabb`,
  `Library/Observer/liptser2001sequential.md`: classical stochastic
  likelihood and localization context. Its stated finite-alphabet
  formalization is not a theorem about this continuous rotor record.
* At the same main pin,
  `D5/S3/Estimation/SequentialDecisionRisk/SeededBernoulliStoppedMoment.lean`,
  `bernoulli_stopped_output_identity`, gives the corresponding exact
  stopped-law identity for a seeded Bernoulli stream, by the disjoint
  strata $\{\tau=n\}$ argument. The present (12.6) proves that argument
  for the actual physical kernels. The related
  `StoppedLikelihoodAbsorption.lean`, `stopped_likelihood_bounds`, and
  `BernoulliStoppedCoefficientBudget.lean` concern bounded local
  likelihood or coefficient budgets; their hypotheses and conclusions
  do not supply (12.15), and they are not cited as a rotor formalization.

The new results concern changing observation acquisition. They neither
change nor contradict §11's fixed-cap chance-work coefficient. Against
a passive baseline allowed the same acquisition policy, the examples
have no work-control advantage. Under a mean-exposure constraint the
appropriate unrestricted passive comparison is (12.15), whereas a
prescribed deterministic cap defines a different optimization problem.
No equality in positive chance-work budgets, deterministic cap for the
sharp sequential optimizer, or Lean/kernel verification is asserted.

## 追加锚（本行以下为增补区）

## 13. Rare signed work under adaptive completed-run mean exposure

Retain the actual rotor experiment, exact-tie design, scaling
$w_j=A_j^2$, passive rate $c_j\to c>0$, and independent revealed
seed of §12. In particular $b>0$ is fixed. This section permits
feedback as well as endogenous acquisition. Whether to purchase run
$i$ is decided from the seed and completed runs $1,\ldots,i-1$.
After its actual first window the controller chooses
$|x_i|\le\sqrt b$, receives the actual second window, and can stop
at that completed run. It receives exactly the acquired position
records and its seed. Neither momentum nor realized work is observed.
Stopping at $\tau=0$ is allowed. There is no deterministic cap.

For either physical arm $h$, require finite mean stopping and the two
separate armwise constraints

$$
E_h[w_j\tau]\le U,\qquad P_h(W>0)\le\alpha_j,
\qquad
W=\sum_{i=1}^{\tau}(x_i^2+2x_iZ_i),\quad
Q=\sum_{i=1}^{\tau}x_i^2,
\tag{13.1}
$$

where $U>0$ is fixed and $\alpha_j>0$ tends to zero at any rate.
Work is the same actual normalized pre-reset impulse work as in (1),
including every acquired run and any later signed cancellation.
Let $\mathcal R_j(U)$ be the passive sequential infimum of §12.4,
let $\mathcal F_j(U,\alpha_j)$ be the feedback infimum under (13.1),
and let $\mathcal E_j(U,\alpha_j)$ be the feedback infimum when
both chance inequalities are replaced by the exact equalities
$P_0(W>0)=P_1(W>0)=\alpha_j$. The exposure constraints remain
inequalities in all three classes.

**Theorem 13.1 (Sharp limit with rare actual signed work).** In this
physical experiment,

$$
\lim_{j\to\infty}\mathcal F_j(U,\alpha_j)
=\lim_{j\to\infty}\mathcal E_j(U,\alpha_j)
=q_U=\frac1{1+e^{\ell_U}},\qquad
\ell_U\tanh(\ell_U/2)=cU/2.
\tag{13.2}
$$

The equality class is nonempty for every sufficiently large row.
There is a constant $C>0$, independent of the row, policy, budget
and stopping length, such that for all sufficiently large rows and
every deterministic $V>0$,

$$
\mathcal R_j(U)-\left(4e^{CV}\alpha_j+\frac UV\right)
\le\mathcal F_j(U,\alpha_j)\le\mathcal R_j(U).
\tag{13.3}
$$

The same lower bound holds for $\mathcal E_j(U,\alpha_j)$.
In particular, for $0<\alpha_j<1$, the choice
$V=\log(1/\alpha_j)/(2C)$ gives the uniform comparison error

$$
B_j=4\sqrt{\alpha_j}+\frac{2CU}{\log(1/\alpha_j)}\longrightarrow0.
\tag{13.4}
$$

This is a sufficient convergence bound, without a claim of a sharp
rate or an order-$\alpha_j$ coefficient. The proof follows below.

### 13.1. Physical product densities on the stopped record

The density input here is the one proved before (8.5), rather than
an independent Gaussian model for the observed record. Write
$k_{h,j}(t,y\mid z,x)$ for the actual wrapped two-window density
given the fresh pre-impulse momentum $Z=z$ and frozen action $x$.
By (4) and §8.1, its real lift has mean and covariance

$$
v_hz+h\sqrt{K_j}x e_2,\qquad C_h-v_hv_h^{\mathsf T},\qquad
C_h=\Sigma_j+hK_jJ,\quad v_h=\sqrt{K_j}(1,h)^{\mathsf T}.
$$

Let $\nu$ be standard Gaussian measure and define the frozen-action
joint marginal

$$
m_{h,j}(t,y;x)=\int k_{h,j}(t,y\mid z,x)\,\nu(dz).
\tag{13.5}
$$

The initial Haar readout is independent and has density one. The
first-window marginal of $m_{h,j}$ is common to both arms and
independent of $x$, as shown in Definition 1.1. Thus a causal choice
of $x$ after seeing $t$ gives exactly this joint kernel evaluated
at that chosen action; it introduces no extra action likelihood.
The uniform Fourier estimate of §8.1 gives
$k_{h,j}=1+O(A_j)$ and $m_{h,j}=1+O(A_j)$, uniformly in the
windows, $z$, $|x|\le\sqrt b$ and $h$. In particular, for each
fixed tuple $(h,j,t,y,x)$,

$$
f_{h,j}(z;t,y,x):=
\frac{k_{h,j}(t,y\mid z,x)}{m_{h,j}(t,y;x)}>0,
\qquad
\int f_{h,j}\,d\nu=1,\qquad
|f_{h,j}-1|\le C_0A_j.
\tag{13.6}
$$

Normalization in (13.6) is pointwise in the actual conditioned
windows and frozen action. It is stronger than normalization only
after averaging over histories.

Fix the entire revealed seed and a finite acquired transcript
$r$ of length $n$. Its first and second windows, actions, and all
continue/stop decisions are then fixed. On the stratum $\{\tau=n\}$,
the joint density of that record and its momenta has, up to the
common seed law and Haar densities, the form

$$
\mathbf1_{\{\text{policy stops at }n\}}(r)
\prod_{i=1}^n k_{h,j}(t_i,y_i\mid z_i,x_i)\,
\nu^{\otimes n}(d\mathbf z).
\tag{13.7}
$$

All action and stopping indicators depend only on the conditioned
variables. Fresh physical preparations are independent conditional
on the arm. Integrating (13.7) over the momenta replaces each $k$
by its corresponding $m$. Consequently, for almost every actual
stopped record, the conditional momentum density relative to
$\nu^{\otimes n}$ is exactly

$$
F_{h,r}(\mathbf z)=\prod_{i=1}^n
 f_{h,j}(z_i;t_i,y_i,x_i),\qquad
\int F_{h,r}\,d\nu^{\otimes n}=1.
\tag{13.8}
$$

This proves the product formula for arbitrary adaptive completed-run
stopping by disjoint finite strata. Finite armwise mean implies that
these strata have total probability one under both arms. There is no
additional hidden-momentum factor for the chosen length. At $n=0$
the product is empty and equals one.

For large rows each factor in (13.6) is at least $1/2$. Its reciprocal
has the exact normalization-based expansion

$$
\begin{aligned}
\int f^{-1}\,d\nu
&=1+\int\frac{(f-1)^2}{f}\,d\nu\\
&\le1+2C_0^2w_j.
\end{aligned}
\tag{13.9}
$$

Indeed $f^{-1}=1-(f-1)+(f-1)^2/f$ and $\int(f-1)d\nu=0$.
Taking the finite product gives, with some fixed $C>0$,

$$
\int F_{h,r}^{-1}\,d\nu^{\otimes n}
\le(1+Cw_j)^n\le e^{Cw_jn}.
\tag{13.10}
$$

The moment in (13.10) is under the reference Gaussian product,
and its integrand is the reciprocal of the physical conditional
density. For unbounded $\tau$ it cannot be replaced by the
fixed-cap constant used in (8.5).

There is also a distinct exact reciprocal normalization for the
inter-arm likelihood. On each stopping stratum the common policy
indicator cancels from the two observed densities. Hence the full
stopped-transcript log likelihood is

$$
\Lambda_\tau=\sum_{i=1}^{\tau}
\log\frac{m_{1,j}(t_i,y_i;x_i)}{m_{0,j}(t_i,y_i;x_i)}
=\sum_{i=1}^{\tau}
\log\frac{p_{1,j}^{x_i}(y_i\mid t_i)}
              {p_{0,j}^{x_i}(y_i\mid t_i)}.
\tag{13.11}
$$

The positive kernels and almost-sure finite stopping under both arms
make the two stopped laws mutually absolutely continuous. Summing
their finite-stratum density identities gives

$$
\frac{dP_1^\tau}{dP_0^\tau}=e^{\Lambda_\tau},\qquad
E_0e^{\Lambda_\tau}=E_1e^{-\Lambda_\tau}=1.
\tag{13.12}
$$

The length is already part of the stopped record; no marginal
length-probability ratio is multiplied into (13.11). Formula (13.12)
comes from probability mass one of both stopped laws, without an
unsupported optional-stopping assertion. For a passive likelihood
exit it also follows from the bounded stopped likelihoods in §12.4.
It must not be confused with the reciprocal moment bound (13.10).

### 13.2. A chance estimate for actual work at integrable stopping

On a fixed stopped record $r$ the actions and length $n$ are fixed.
For $Q(r)>0$, work under the reference product in (13.8) has law

$$
W\sim N(Q(r),4Q(r)),\qquad
\nu^{\otimes n}\{W>0\}=\Phi(\sqrt{Q(r)}/2)\ge\tfrac12.
\tag{13.13}
$$

This is a conditional reference calculation, not an assertion that
feedback-selected physical momenta are independent unconditional
Gaussians. Cauchy–Schwarz and (13.10), with $D=\{W>0\}$, give

$$
\begin{aligned}
\bigl[\nu^{\otimes n}(D)\bigr]^2
&=\left[\int_D F_{h,r}^{1/2}F_{h,r}^{-1/2}
                      d\nu^{\otimes n}\right]^2\\
&\le\left[\int_D F_{h,r}\,d\nu^{\otimes n}\right]
       \left[\int_D F_{h,r}^{-1}\,d\nu^{\otimes n}\right].
\end{aligned}
$$

Therefore each actual arm satisfies

$$
P_h(W>0\mid r)\ge\tfrac14e^{-Cw_j\tau(r)}
\quad\hbox{on }\{Q>0\}.
\tag{13.14}
$$

If $Q=0$, all acquired actions are zero and actual work is zero.
Integrating (13.14) on $\{Q>0,w_j\tau\le V\}$ and using the
two original constraints (13.1) yields, separately for $h=0,1$,

$$
\begin{aligned}
P_h(Q>0,w_j\tau\le V)&\le4e^{CV}\alpha_j,\\
P_h(w_j\tau>V)&\le U/V,\\
P_h(Q>0)&\le4e^{CV}\alpha_j+U/V.
\end{aligned}
\tag{13.15}
$$

All constants are uniform over the permitted policies. Taking $V$
as in (13.4) proves that the probability of any nonzero kick tends
to zero under each arm, without a tail assumption at the
$\alpha_j$ scale and without any relation between $\alpha_j$ and
$A_j$. Later negative work and cancellation remain included in
$D$ throughout this argument. Charge and positive signed work
have not been identified as events. At an exactly zero budget,
(13.14) instead implies $P_h(Q>0)=0$ directly, since its lower
bound is strictly positive at every finite stopped record with
$Q>0$.

### 13.3. A passive policy that stops at the first proposed kick

Fix any feasible feedback policy, including its decision rule.
Construct a passive controller using the same revealed seed. Until
a nonzero kick is proposed, it follows that policy on its acquired
history. If the original policy stops without a nonzero proposal,
the passive controller stops at the same completed run and uses
the same decision. Otherwise, upon the first nonzero proposal on
run $T$, it sets the kick to zero, acquires that run's passive
second window, and stops at the completed run $T$. It may ignore
this second window and use any binary decision on this branch.
If the original rule stops at zero runs, so does this controller.

Under either arm the histories can be coupled identically through
the triggering first window: all earlier kicks were zero, and each
new preparation is fresh. Thus the first-proposal event has the
same probability in the passive and original procedures. In the
original procedure this event is exactly $\{Q>0\}$, since the
triggering kick belongs to an acquired run. On this coupling,

$$
\tau_{\rm passive}\le\tau_{\rm original}
\quad\hbox{pathwise},\qquad
E_h[w_j\tau_{\rm passive}]\le U.
\tag{13.16}
$$

The choice to stop at $T$ is measurable at its completed run, so
the constructed controller is admissible for $\mathcal R_j(U)$.
Its received second window on the trigger run need not coincide
with the original kicked second window. Any decision discrepancy
on that entire branch is already covered by the trigger event.
Off that event the two decisions agree. If $r_{\rm original}$ and
$r_{\rm passive}$ denote their equal-prior risks, it follows that

$$
\begin{aligned}
r_{\rm original}
&\ge r_{\rm passive}
 -\tfrac12\bigl[P_0(Q>0)+P_1(Q>0)\bigr]\\
&\ge\mathcal R_j(U)-4e^{CV}\alpha_j-U/V.
\end{aligned}
\tag{13.17}
$$

Taking the infimum over feedback policies proves the lower bound
in (13.3), and proves the same lower bound for the equality class.
Every passive sequential policy has actual $W=0$, so it belongs
to the feedback inequality class. This proves the upper bound
$\mathcal F_j\le\mathcal R_j$ and the inequality-class limit in
(13.2), by Theorem 12.3. A zero-work policy does not itself satisfy
positive chance equalities; their upper limit is established next.

### 13.4. Exact equality of both chance budgets

Fix $0<\ell<\ell_U$ and use the actual passive likelihood exit test
of (12.19). Its risk $r_{j,\ell}$ and armwise expected exposures
satisfy

$$
r_{j,\ell}\longrightarrow q(\ell)=\frac1{1+e^\ell},\qquad
E_h[w_j\tau_{j,\ell}]
\longrightarrow u(\ell):=\frac2c\ell\tanh(\ell/2)<U.
\tag{13.18}
$$

Consequently there is an $\varepsilon>0$ such that both means are
at most $U-\varepsilon$ for every sufficiently large row. This is
strict finite-row slack, obtained from the physical passive test.

Choose a fixed $x_\star$ with $0<|x_\star|\le\sqrt b$. On an
independent exceptional seed branch, purchase exactly one run,
choose $x_\star$ regardless of its first window, receive both
physical windows, and stop. Definition 1.1 starts each run with
Gibbs momentum and evolves stationarily to its first boundary,
before either arm's reset or continuation rule. Thus the actual
unconditional $Z$ on this branch is $N(0,1)$ under both arms,
independently of the seed branch. Since the action ignores the
first window, the unconditional physical work chance is exactly

$$
p_\star=P_h(x_\star^2+2x_\star Z>0)
=\Phi(|x_\star|/2)>\tfrac12\qquad(h=0,1).
\tag{13.19}
$$

This is the same fixed-schedule armwise work law used in §3 and
after (8.6). It follows from the actual stationary pre-impulse
momentum marginal, not from the conditional reference calculation
(13.13). Arm 0 resets only after the work counted here.

Use this exceptional branch with independent seed probability
$p_j=\alpha_j/p_\star$, and use the passive test of (13.18)
otherwise. For large rows $0<p_j<1$, and the resulting common
physical policy obeys the exact equalities

$$
P_0(W>0)=P_1(W>0)=p_jp_\star=\alpha_j.
\tag{13.20}
$$

Its mean exposure is, in either arm,

$$
E_h[w_j\tau]
=(1-p_j)E_h[w_j\tau_{j,\ell}]+p_jw_j
\le(1-p_j)(U-\varepsilon)+p_jw_j\le U
\tag{13.21}
$$

for every sufficiently large row, since $w_j\to0$ and $p_j\to0$.
Its means are finite. On the exceptional branch choose any binary
decision. Revealing the seed preserves the equal prior on both
branches, and the resulting risk differs from $r_{j,\ell}$ by at
most $p_j$. Hence

$$
\limsup_j\mathcal E_j(U,\alpha_j)\le q(\ell).
\tag{13.22}
$$

First take this row limsup at a fixed $\ell<\ell_U$, then let
$\ell\uparrow\ell_U$. Together with (13.17), (13.4), and Theorem
12.3, this proves the equality-class limit in (13.2) and completes
the proof of Theorem 13.1. No uniform estimate for a threshold
moving with $j$ is needed. $\square$

### 13.5. Attribution, source correspondence and limits

The sequential likelihood exit method and mean-sample-size reasoning
used in §12 are classical: Abraham Wald, *Sequential Analysis*,
1947; and Abraham Wald and Jacob Wolfowitz, “Optimum character of
the sequential probability ratio test,” *Annals of Mathematical
Statistics* 19 (1948), 326–339. Conditioning, finite product
densities, Cauchy–Schwarz, Markov's inequality, and first-trigger
coupling are also prior methods. The continuation here is the
uniform physical comparison (13.15)–(13.17) for unbounded integrable
completed-run acquisition and its exact chance-budget attainment,
with the passive physical sharp limit supplied by §12. It does not
assert priority over the full sequential-control literature.

At Theory fixed pin `444aee2651634abe445811f9c7ef23bff1e2ff99`,
`docs/develop/theory/ROTOR_JOINT_RARE_SIGNED_WORK_FEEDBACK.md`,
Definitions 1.1–1.2 and (4) specify the actual stationary momentum,
fresh preparations, wrapped observations, action timing and
pre-reset work. Section 8.1 supplies the uniform conditional
wrapped-density bounds; the proof immediately before (8.5)
supplies the normalized Gaussian-relative product factors and
their reciprocal moments. The proof of the independent-schedule
chance in §3, and the fixed-schedule construction after (8.6),
give the exact common physical work probability used in (13.19).
The entropy-erasure identity (8.6) is consistent with the shared
first-trigger construction; its fixed-cap entropy estimate is
not needed to obtain (13.17).

The supplied original
`next-rotor-positive-mesoscopic-feedback-20261204/proof.txt`,
(11), (13)–(15), and (21), records the same likelihood inputs,
fixed-cap product work estimate, exact independent-schedule chance,
and deterministic passive likelihood limit. Here (13.10) retains
the dependence on the actual acquired length instead of importing
a constant valid only when $M_jw_j$ is bounded.

At main fixed pin `7b158d30298b7d438733499abd5f8163f45beabb`,
`Library/Observer/liptser2001sequential.md` supplies classical
likelihood/localization context, with an explicitly finite-alphabet
formalization boundary. The seeded Bernoulli identity
`bernoulli_stopped_output_identity` in
`D5/S3/Estimation/SequentialDecisionRisk/SeededBernoulliStoppedMoment.lean`
likewise concerns Bernoulli sources. Neither is a formal theorem
about the present continuous physical rotor kernels. Equations
(13.7)–(13.12) supply the actual finite-stratum argument here.

The independent audit of this continuation checked the physical
factor normalization, reciprocal direction, stopping strata,
actual signed-work event, exposure-preserving trigger policy, and
the common unconditional exceptional-branch work law against the
pinned source before reading the supplied oracle response
`rotor-mean-oracle-answer.txt`. That response independently supports
the argument but conditions its conclusion on precisely the two
physical inputs made explicit in (13.6) and (13.19).

These are ordinary analytic conclusions relative to the stated
physical model and §12, not a Lean/kernel verification. The result
identifies the order-one optimum for a mean-exposure experiment.
It neither gives an order-$\alpha_j$ comparison nor changes the
fixed deterministic-cap coefficient results. A passive sequential
baseline is allowed the same acquisition freedom as feedback;
it can improve on a deterministic-exposure baseline without any
work. No equality of expected exposures, observation of latent
work, deterministic cap for the sequential optimizer, or sharp
convergence rate is asserted here.

## 追加锚（本行以下为增补区）

## 14. First rare signed-work correction under completed-run mean exposure

Retain the physical experiment, exact-tie design, revealed independent
seed, finite-mean completed-run acquisition, and separate armwise
constraints of §13. Write A=A_j, w=A^2, K=K_j, and retain the FULL
two-character finite-row rate F_j in (7.1). Set

    c_j=F_j(0), d_j=max_{0<=q<=b} F_j(q), c_j->c, d_j->d>c>0.

The two modes use the SAME charge q=x^2. In the design of §12,
with L=1+sqrt(2), eta=2^(-L^2), and theta=sqrt(L log(2) q),

    c=2[1/4+(1-eta)^2],
    d=max_{0<=theta<=3.27}
        2[5/4-cos(theta)+1+eta^2-2eta cos(L theta)].             (14.1)

Let R_j(U) and Fcal_j(U,alpha) denote the passive and unrestricted
feedback infima of §13, respectively. Define Ical_j(U,alpha) using
the same acquisition freedom and the same two mean-exposure bounds:
the independent seed prescribes an infinite action sequence before
any physical observations, while acquisition and the terminal decision
may use every acquired physical record. Thus an unacquired action is
never executed. This is an actuation restriction, and differs from
the deterministic-cap comparison in §§3–11. Use superscript '=' when
both physical work chances must equal alpha exactly; the exposure
constraints remain inequalities.

**Theorem 14.1.** Fix U>0 and suppose

                  alpha_j->0, sqrt(A_j)=o(alpha_j).              (14.2)

Then

    R_j(U)-Fcal_j(U,alpha_j)=alpha_j C(U)+o(alpha_j),
    R_j(U)-Ical_j(U,alpha_j)=alpha_j C(U)+o(alpha_j),
    Ical_j(U,alpha_j)-Fcal_j(U,alpha_j)=o(alpha_j).                (14.3)

The same three statements hold with Fcal_j^= and Ical_j^=.
The positive coefficient C(U) is given in (14.12) below. The centering
is the EXACT finite-row passive sequential optimum, not its limit.
There is no assertion here for alpha_j comparable to or below sqrt(A_j).

### 14.1. A stopped comparison preserving latent physical impulse work

The first-window variance at the exact tie is, by (3),

    s_j=(Sigma_j)11=j[L^(2j+3)+L^(-2j-3)].

By (4), the conditional first-window density given the pre-impulse
stationary momentum Z=z is

    k1_j(t|z)=wrapped N(sqrt(K)z,s_j-K),
    f1_j(t)=wrapped N(0,s_j).                                   (14.4)

These laws are common to the arms, independent of x, and independent
of the earlier runs. A circle Gaussian of variance v and arbitrary
mean has |density-1|<=2a/(1-a), a=exp(-g v/2), g=4pi^2. Indeed its
nonconstant Fourier sum is bounded using n^2>=n for n>=1.
With a=exp[-g(s_j-K)/2]<=1/4, this proves

    |k1_j(t|z)/f1_j(t)-1|<=4a/(1-3a)<=delta_j,
    delta_j=16 exp[-g(s_j-K)/2].                                (14.5)

The estimate is uniform in t,z. In particular delta_j is smaller
than every fixed power of A_j for sufficiently large j.

Here is the precise auxiliary kernel; it is used only to bound work.
For fixed arm h, let k_h(t,y|z,x) be the ORIGINAL physical joint
wrapped density conditional on Z, as in §13.1. Its first marginal is
k1_j(t|z). Define the normalized conditional kernel

    K2_h(dy|t,z,x)=[k_h(t,y|z,x)/k1_j(t|z)] dy.                  (14.6)

It is positive and integrates to one for every t,z,x. On an auxiliary
run draw U as before, draw t with density f1_j and independently draw
Z~N(0,1). Choose x by precisely the original causal function of the
seed, earlier observed records, U,t; then draw Y2 from (14.6).
The physical and auxiliary augmented one-run densities, excluding
the common U, are respectively

    nu(dz) k1_j(t|z) dt K2_h(dy|t,z,x(t)),
    nu(dz) f1_j(t)    dt K2_h(dy|t,z,x(t)).

Consequently their total variation distance is at most delta_j/2,
and in particular at most delta_j, uniformly in the incoming history.
This changes only the dependence between Z and the first readout.
It retains the physical second-window kernel conditional on both,
including its arm and action dependence. It does not declare physical
Z independent of either actual window.

Couple these augmented kernels until their first mismatch. The run
purchase decision precedes that fresh run. Histories, latent momenta,
actions, and work agree on every matched run. If tau is the physical
stop, a union bound on the matching histories gives, separately in h,

    P_h(mismatch on or before the last acquired physical run)
       <=delta_j sum_i P_h(tau>=i)=delta_j E_h tau.               (14.7)

This follows first for tau wedge n and then by monotone convergence.
The physical marginal is preserved in the coupling. On no mismatch
through its finite stop, the auxiliary policy stops there too. The
auxiliary stop may otherwise be infinite; it requires no finite-mean
or exponential-moment assumption.

In the auxiliary law enlarge a PROOF filtration to include earlier
latent momenta. Never disclose them to the controller. The current
Z is fresh standard normal independently of the past and the current
interim observation, so after x is selected

    E exp[-x Z/2-x^2/8]=1.

For Q_n=sum_{i<=n}x_i^2 and W_n=sum_{i<=n}(x_i^2+2x_i Z_i),

    M_n=exp[-W_n/4+Q_n/8]
       =exp[-sum_{i<=n}x_i Z_i/2-Q_n/8]                         (14.8)

is a nonnegative martingale at completed runs, even though each
second-window record can depend on its Z and influence later actions.
Optional sampling at the auxiliary tau wedge n and Fatou give
E[M_tau; tau<infinity]<=1. On a finite stopped path with W<=0 and
Q>H, one has M_tau>=exp(H/8). Transferring only that event through
(14.7) gives the following horizon-free PHYSICAL bounds for any
feasible feedback controller, separately in h:

    P_h(W<=0,Q>H)<=exp(-H/8)+delta_j U/w,
    P_h(Q>H)<=alpha_j+exp(-H/8)+delta_j U/w.                     (14.9)

The chance constraint used here is the original physical constraint,
not an auxiliary constraint. Work includes every later cancellation.
No momentum or work observation, deterministic horizon, exponential
stopping-time moment, or identification of {Q>0} with {W>0} is used.

### 14.2. Two explicit posterior potentials

Put h(l)=l tanh(l/2) and q(l)=1/(1+exp(l)) for l>=0. Let ell>0,
lambda>0, ell_d>ell, and u_d be determined by

    h(ell)=cU/2,             lambda=c/[4(ell+sinh ell)],
    ell_d+sinh ell_d=(d/c)(ell+sinh ell),
    u_d=2h(ell_d)/d.                                           (14.10)

For a>0 define ell_a by ell_a+sinh ell_a=a/(4lambda). For log odds
l, or posterior p=logistic(l), define the even potential

    v_a(l)=q(ell_a)+(2lambda/a)[h(ell_a)-h(|l|)], |l|<=ell_a,
    v_a(l)=q(|l|),                                  |l|>=ell_a,
    J_a(lambda)=v_a(0).                                        (14.11)

The coefficient in the theorem is

    C(U)=J_c(lambda)-J_d(lambda)
        =q(ell)+lambda U-q(ell_d)-lambda u_d>0.                  (14.12)

For verification, h''(l)+tanh(l/2)h'(l)=1. Smooth fit follows from
-q'(l)/h'(l)=1/[2(l+sinh l)] for l>0, yielding exactly the factor
4 in (14.10). In the p coordinate put z(p)=p^2(1-p)^2 and
g0(p)=min(p,1-p). Direct differentiation gives

    v_a<=g0, v_a concave and C^1,
    v_a''=-2lambda/[a z(p)] in the continuation interval,
    v_a''=0 outside that interval,
    lambda+(a/2)z(p)v_a''(p)>=0 almost everywhere.                (14.13)

There are only two jumps of v_a''; it is bounded. Also

    0<=v_c(p)-v_d(p)<=v_c(1/2)-v_d(1/2)=C(U).                   (14.14)

For 0<=l<=ell the difference is C(U)-2lambda(1/c-1/d)h(l).
For ell<=l<=ell_d its derivative is q'(l)+(2lambda/d)h'(l)<0.
Beyond ell_d it vanishes; evenness finishes the proof. Positivity
also follows by using the c-threshold at rate d:
J_d<=q(ell)+(2lambda/d)h(ell)<J_c.

In every finite row use c_j,d_j in these definitions. Write ell_j,
lambda_j,ell_dj,u_dj,C_j for their values. They converge to the
corresponding positive limiting values, and C_j->C(U). Define

    q_cj(u)=q(h^(-1)(c_j u/2)).

Its derivative at U is -lambda_j, and
J_cj(lambda_j)=q_cj(U)+lambda_j U. No rate of convergence of c_j
to c relative to alpha_j is assumed.

### 14.3. Verification on the actual stopped physical posterior

The finite-stratum likelihood identity (13.11)–(13.12) shows that
the actual posterior after run n is p_n=logistic(sum_{i<=n}X_i).
It starts at 1/2 and does not change at a new first window, whose
marginal is common to the arms and independent of the past. With
p the interim posterior and the actual chosen action x,

    p'=logistic(logit(p)+X),
    E_mix[p'-p|interim]=0,
    E_mix[(p'-p)^2|interim]=z(p)w F_j(x^2)+O(wA),
    E_mix[|p'-p|^3|interim]<=CwA.                               (14.15)

These bounds follow directly from (8.3), bounded derivatives of
logistic, and |X|<=C_X A. They are uniform over p and causal actions.
The conditional expectation uses arm probabilities p and 1-p.

The nonsmooth continuation boundaries can be handled quantitatively.
Extend each potential affinely beyond [0,1], by p on the left and
1-p on the right. Convolve with any nonnegative even smooth density
supported on [-rho,rho], rho=sqrt(A), obtaining v_a,rho. For all
large rows the extensions are globally concave and C^(1,1), with

    ||v_a,rho-v_a||_infinity<=C rho^2,
    ||v_a,rho''||_infinity<=C,
    ||v_a,rho'''||_infinity<=C/rho,
    v_a,rho<=v_a<=g0 on [0,1].                                  (14.16)

Constants may depend on the fixed U and design, but not on policy,
alpha_j, stopping length, or sufficiently large j. The final
inequality follows from concavity and the centered convolution.
Commuting the locally Lipschitz z through this convolution in
(14.13) gives lambda_j+(a/2)z v_a,rho''>=-C rho.

The positive finite-row cosine coefficients yield

    0<=F_j(q)-c_j<=K_F q, c_j<=F_j(q)<=d_j,                     (14.17)

where one can take K_F=sup_{j>=j0}2 sum_k a_{j,k}^2
eta_{j,k} omega_{j,k}^2<infinity. Concavity and Taylor expansion
using (14.15)–(14.17) now prove the actual one-run inequalities

    lambda_j w+E[Delta v_dj,rho|interim]>=-Cw(rho+A/rho),
    lambda_j w+E[Delta v_cj,rho|interim]
                                   >=-Cw(rho+A/rho+x^2).       (14.18)

Fix any feasible unrestricted physical policy. Use v_cj,rho until
the first interim proposal that would make cumulative charge exceed
H; switch to v_dj,rho BEFORE that impulse, and keep it thereafter.
This switch is measurable at that first window, at which the
posterior is still the previous completed-run posterior. Its event
is exactly {Q>H}. Before it, the sum of charged x^2 is at most H.
There is only one switch, and (14.14), preserved by convolution,
bounds its potential loss by C_j.

Sum (14.18) through tau wedge n. Bounded potentials, finite armwise
mean stopping, and sum_i P(tau>=i)=E tau justify passage to tau.
The terminal posterior Bayes error dominates either terminal
potential. Any decoder has at least that posterior Bayes risk.
Thus, under the equal-prior mixture,

    risk+lambda_j E_mix[w tau]
       >=J_cj(lambda_j)-C_j P_mix(Q>H)-CwH-C_U sqrt(A).

The two physical armwise estimates (14.9) and E_mix[w tau]<=U imply

    Fcal_j(U,alpha_j)>=q_cj(U)-alpha_j C_j
       -C_U[sqrt(A)+wH+exp(-H/8)+delta_j/w].                    (14.19)

This lower bound also applies to the exact-chance class. It covers
all the feedback and randomization of §13, without a tail condition
on tau beyond the two stated means.

### 14.4. Physical likelihood exits and the exact passive benchmark

For a fixed observation-independent x, put a_j=F_j(x^2) and use
the true full-record likelihood exit

    tau_{j,t}=inf{n>=1: |sum_{i<=n} X_i|>=t}.

Let t lie in a fixed compact subinterval of (0,infinity). The
increments are iid under either physical arm, and their signed
mean d_h=a_j w/2+O(w^2)>0. For the signed likelihood process under
arm h, stopped at tau wedge n, its expectation equals d_h E[tau
wedge n] and is at most t+C_X A. Hence E_h tau<=C/w and tau is
almost surely finite. Overshoot is at most C_X A. Summing the
finite stopping strata gives both reciprocal likelihood
normalizations. If e_h is that arm's wrong-exit probability, they
give

    1=(1-e_h)exp(-t)+e_h exp(t)+O(A),
    E_h[(2h-1)sum_{i<=tau}X_i]=t(1-2e_h)+O(A).

Wald's identity here follows by summing bounded increments over
the integrable stop. Therefore, separately under each arm,

    e_h=q(t)+O(A), E_h[w tau_{j,t}]=2h(t)/a_j+O(A).              (14.20)

These estimates are uniform for the fixed and moving thresholds
used below. They use physical wrapped likelihoods, not Gaussian
surrogate observations.

The exact passive infimum obeys

                     R_j(U)=q_cj(U)+O(A).                       (14.21)

For its upper bound take the passive exit with nominal exposure
U-K_0 A, choosing a fixed K_0 large enough that the O(A) errors
in BOTH means in (14.20) fit within the slack. For the lower bound,
the exact stopped KL identity under each arm is d_h E_h tau,
where now d_h=c_j w/2+O(w^2). Binary data processing and joint
convexity, applied to the two error probabilities and averaged
over the arms, give for risk r<=1/2

    (1-2r)log((1-r)/r)<=c_j U/2+O(w).

The inverse is smooth at fixed U>0, so r>=q_cj(U)-O(w). For
r>=1/2 the required lower bound is immediate. This proves (14.21).

### 14.5. Matching observation-independent actuation

Choose a maximizer q_j^dagger of F_j and x_j=sqrt(q_j^dagger).
Since d_j-c_j stays positive, (14.17) ensures q_j^dagger>=q0>0.
For example q0=(d-c)/(2K_F) works after increasing j0.

With independent seed probability alpha_j, prescribe x_j on every
run and stop at the actual likelihood exit ell_dj. On the other
branch prescribe all zero actions and use the passive likelihood
exit of nominal exposure

    u_pj=(U-alpha_j u_dj)/(1-alpha_j)-K_0 A.                     (14.22)

For sufficiently large fixed K_0, both actual armwise mean exposures
are <=U by (14.20); u_pj remains positive and near U. Only the rare
branch can have positive work, so its actual chance in either arm
is at most its seed probability alpha_j. These are exact finite-row
chance INEQUALITIES; no equality of the two rare-branch chances is
assumed. The controller uses no momentum or work observations.

The seed prescribes an entire infinite action sequence. Only the
completed-run acquisition rule and final decision use physical
observations, as permitted in Ical. Its risk is

    (1-alpha_j)[q_cj(u_pj)+O(A)]+alpha_j[q(ell_dj)+O(A)]
       =q_cj(U)-alpha_j C_j+O(A+alpha_j^2),                      (14.23)

using q_cj'(U)=-lambda_j. The fast threshold ell_dj is in general
different from ell_j. Its mean exposure u_dj need not be <=U;
the mixture (14.22) pays its actual cost in each arm.

### 14.6. Exact simultaneous chance equality at negligible added cost

Let p_hj be the physical positive-work chance on that fixed-kick
exit branch. There is a constant c_*>0 such that

             1-exp[-c_*/(8A)]<=p_hj<=1, h=0,1.                 (14.24)

Indeed |X|<=C_X A and ell_dj>=ell_d/2 imply tau>=ell_d/(2C_X A).
Thus Q>=c_*/A with c_*=q0 ell_d/(2C_X). Since x_j ignores the
current first window, its physical pre-run Z_i are independent
standard normals under each arm. Therefore (14.8) is now an exact
PHYSICAL martingale at completed runs, with the earlier latent
momenta in the proof filtration. Optional sampling at the integrable
physical exit and Fatou bound P_h(W<=0) by exp[-c_*/(8A)]. This
does not claim that work at a data-dependent exit is N(Q,4Q).

To balance the arms exactly, fix any V>0, a>0 and fixed nonzero
|x_star|<=sqrt(b). Acquire N_j=floor(V/w) passive runs, with exact
physical log likelihood Lambda_N. Put

    B_+={a<Lambda_N<2a}, B_-={-2a<Lambda_N<-a}.

For correction policy '+' or '-', stop at N_j off B_+ or B_-;
on that event acquire one more fresh run, apply x_star ignoring
its first window, and stop. The prescribed infinite action sequence
is zero for indices 1,...,N_j, x_star at N_j+1, and zero thereafter.
Only acquisition depends on the observed prefix. Its EXACT chance
vector and mean bounds are

    v_+,j=p_star(P_0(B_+),P_1(B_+)),
    v_-,j=p_star(P_0(B_-),P_1(B_-)),
    p_star=Phi(|x_star|/2),
    E_h[w tau_+]=w[N_j+P_h(B_+)]<=V+w,
    E_h[w tau_-]=w[N_j+P_h(B_-)]<=V+w.                          (14.25)

Fresh preparation of the possible last run makes the work factor
p_star exact under BOTH arms and independent of the prefix. By
likelihood tilting, P_1(B_+)>P_0(B_+)>0 and
P_0(B_-)>P_1(B_-)>0 for all sufficiently large rows. The
deterministic-prefix physical CLT (12.5) ensures positive limits.
Thus the two vectors have a uniformly nondegenerate cone whose
interior contains (1,1).

Use the fast exit branch with seed mass beta=alpha_j(1-A), and
define the exact positive deficits

    D_h=alpha_j-beta p_hj, h=0,1.

By (14.24), D/(alpha_j A)->(1,1). For clarity write
v_+=(a_+,b_+), v_-=(a_-,b_-), where b_+>a_+>0 and
a_->b_->0. The following explicit exact weights are nonnegative
for all sufficiently large rows:

    Delta_j=b_+ a_- - a_+ b_->0,
    r_+=(a_- D_1-b_- D_0)/Delta_j,
    r_-=(b_+ D_0-a_+ D_1)/Delta_j.                              (14.26)

They are O(alpha_j A) and satisfy r_+ v_++r_- v_-=D exactly.
All probabilities defining them are probabilities under the known
two physical hypothesis laws; the controller does not learn or use
the true arm. Draw these common seed weights, and use a passive
exit on the remaining mass s=1-beta-r_+-r_->0. Then

                    P_0(W>0)=P_1(W>0)=alpha_j                  (14.27)

holds literally at each sufficiently large finite row.

To enforce the mean bound in each arm, let m_f=max_h E_h[w tau_f]
and m_+=max_h E_h[w tau_+], m_-=max_h E_h[w tau_-]. These are
the actual finite-row means, with m_f=u_dj+O(A) and m_+,m_-<=V+w.
Choose the passive nominal exposure

    u_pj=[U-beta m_f-r_+ m_+-r_- m_-]/s-K_0 A.                  (14.28)

By (14.20), its actual passive mean in each arm is at most
u_pj+K_1 A. A fixed K_0>=K_1 therefore makes each total mixture
mean at most U, using the branch maxima in (14.28). For large j,
u_pj>0 and

    u_pj=U+alpha_j(U-u_dj)+O(A+alpha_j^2).

The correction branches have total mass O(alpha_j A), so even
arbitrary decisions there alter (14.23) only by O(A+alpha_j^2).
Every branch prescribes observation-independent actions and uses
admissible acquisition. This proves the matching upper bound for
Ical_j^= and hence for Fcal_j^=.

### 14.7. Relative errors and numerical reproduction

In (14.19) take H=16log(1/alpha_j). Then exp(-H/8)=alpha_j^2.
Under (14.2),

    sqrt(A), A, alpha_j^2, w log(1/alpha_j), delta_j/w
                         are all o(alpha_j).

For the logarithmic term, alpha_j>=sqrt(A) eventually bounds
log(1/alpha_j) by log(1/A)/2. The last term follows from (14.5)
and s_j of order jL^(2j). Combining (14.19), (14.21), (14.23),
the equality construction, and C_j->C(U) proves (14.3). The
inclusions Fcal_j<=Ical_j and Fcal_j^=<=Ical_j^= supply the
nonnegative differences in its third line. This completes the proof.

For reproduction, c=2.4302265361459763 and d approximately
6.488875759608874. The limiting rate has a unique maximum on
[0,3.27]. Its derivative is 2[sin(theta)+2eta L sin(L theta)].
It is positive on [0,pi]: on [pi/L,2pi/L], sin(theta)>=1/2>
2eta L; on the other subintervals the sine terms are nonnegative.
On [pi,3.27] its derivative is strictly decreasing since
cos(theta)+2eta L^2 cos(L theta)<=cos(3.27)+2eta L^2<0,
and it changes sign. The root is approximately 3.22648934507755,
giving maximizing charge approximately 6.22098743467468<b.

At U=1/2 the values are

    ell=1.161338967382564, lambda=0.23350415675125227,
    ell_d=2.2510540489113833, u_d=0.5616349197932373,
    C(1/2)=0.1287734793942812.

These decimals are deterministic consistency checks, not interval
certificates for physical rows. In particular the exact finite-row
balancing probabilities in (14.26) are not replaced by CLT values.

### 14.8. Attribution, verification and scope

This continuation develops the proposed analytic argument in
crossdomain-dec06-round10/rotor/proof.txt, independently audited
against Theory af0f748319efb0e7acfca23c447b906b0bf96233. That exact
file ends with §13 and an append anchor. Definitions 1.1–1.2,
(3)–(4), (7.1), (8.3), §12 and the stopped-stratum identities of
§13 are the physical inputs. Main pin
7f65599f032474631ce2be7d0be76cbc9612afd3 is retained as the supplied
main source boundary. No absent §14 or later source result is used.

Likelihood exits and mean-sample verification are classical Wald
and Wald–Wolfowitz methods; posterior verification, centered
mollification, causal coupling, and nonnegative exponential
martingales are standard tools. No global literature-priority or
Lean/kernel claim is made. The checked finite-row source remains
the actual rotor, with its stationary momentum, position-error law,
wrapped readouts, action timing, and physical signed pre-reset work.

The theorem identifies the first correction only in (14.2), for
the explicitly defined actuation-independent comparison with equal
adaptive acquisition freedom. It asserts neither a smaller-order
feedback gap nor equal expected exposures. The sqrt(A_j) scale is
a sufficient verification error bound, not a sharp physical barrier.
## 追加锚（本行以下为增补区）

## 15. Unsmoothed verification and the former square-root joint regime

Retain exactly the physical experiment and acquisition convention of
§§12–14. In particular the arm is fixed for the entire experiment,
the prior is equal, the independent seed is revealed to the decoder,
and each purchased run has fresh independent physical preparation
conditional on that arm. A purchase is decided before its run; its
kick may use that run's first window; stopping occurs after completed
runs and is finite-mean under each arm. There is no deterministic cap.
The observed data are precisely the acquired noisy positions, the seed
and acquired length. Momentum, unwrapped trajectories and realized
impulse work are latent. Stopping at zero is permitted.

The parameters are the exact-tie parameters of §12: L=1+sqrt(2),
L'=1-sqrt(2), Delta=2sqrt(2), g=4pi^2, mu=2sqrt(2), r_j=L,
kappa=Delta^2 log(2)/(gL), B=3.27, b=B^2/[L log(2)],
K_j=kappa L^(-2j), A=A_j=exp(-g mu j/2), and w=A^2.
Keep the FULL two-character rate F_j(q) in (7.1), with one common
physical charge q=x^2, and put c_j=F_j(0), d_j=max_[0,b] F_j(q).
Thus c_j->c>0 and d_j->d>c, with c,d as in (14.1).

The reduced rotor equations and impulse work remain

    H_P=y^2+P^2/4, dtheta=2y dt modulo one,
    dy=-gamma_j y dt+sqrt(gamma_j/beta)dB_t,
    sigma^2=1/(2beta), Delta H_i=sigma^2(x_i^2+2x_iZ_i).

Both arms execute this actual impulse BEFORE their boundary rule.
Arm 0 resets the shifted momentum to an independent Gibbs draw at
fixed P; arm 1 continues the shifted OU trajectory. The reset energy
is outside this impulse account. With every signed contribution,
including later cancellation, retained, the separate armwise budgets are

    E_h[w tau]<=U, P_h(W>0)<=alpha, h=0,1,
    W=sum_(i<=tau)(x_i^2+2x_iZ_i), |x_i|<=sqrt(b).             (15.1)

Write R_j(U), Ical_j(U,alpha), Fcal_j(U,alpha) for exactly the
passive, actuation-independent and unrestricted-feedback sequential
infima of §14. In Ical the seed prescribes an infinite action sequence;
acquisition and the final decision may still use the acquired records.
Unacquired actions are never executed. This class has the same
acquisition freedom as Fcal and is different from the fixed-cap
independent class of §§3–11. Superscript '=' imposes equality of BOTH
physical chance constraints in (15.1); the two exposure constraints
remain inequalities.

**Theorem 15.1 (An absolute finite-row bound).** For each fixed U>0
there are j_0, alpha_0 in (0,1), and K_U<infinity such that for every
j>=j_0 and every 0<alpha<alpha_0,

    |R_j(U)-Fcal_j(U,alpha)-alpha C_j(U)|<=K_U(A_j+alpha^2),
    |R_j(U)-Ical_j(U,alpha)-alpha C_j(U)|<=K_U(A_j+alpha^2),
    0<=Ical_j(U,alpha)-Fcal_j(U,alpha)<=K_U(A_j+alpha^2).        (15.2)

All three inequalities also hold with Ical_j^= and Fcal_j^=.
Here C_j(U) is the exact finite-row coefficient of §14.2, recalled
below, and C_j(U)->C(U)>0.

Consequently, if alpha_j->0 and A_j=o(alpha_j), the three conclusions
(14.3) hold, including their exact-chance versions. In particular they
hold whenever sqrt(A_j)/alpha_j->k in (0,infinity). In that regime
the errors in (15.2) are O_U(A_j), with the coefficient C_j retained.
Replacing C_j by C(U) gives o(alpha_j), without an asserted O(A_j)
error. No convergence rate of c_j,d_j relative to alpha_j is assumed.

### 15.1. Exact finite-row definitions and the physical likelihood

To make the finite-row coefficient unambiguous, if (m_k,n_k) is the
integer frequency determined by

    (-L)^j(n_k-m_k L)=L^k, k=0,-1,

then, at this exact tie,

    a_(j,k)=1, eta_(j,k)=exp(-gK_j m_k n_k),
    omega_(j,k)=2pi sqrt(K_j)|n_k|,
    F_j(q)=2 sum_(k=0,-1)
       [1+eta_(j,k)^2-2eta_(j,k)cos(omega_(j,k)sqrt(q))].       (15.3)

This is (7.1), without separate maximization of the two terms.
The limiting c,d are

    eta=2^(-L^2), c=2[1/4+(1-eta)^2],
    d=max_(0<=theta<=B)
       2[5/4-cos(theta)+1+eta^2-2eta cos(L theta)].

Put H(t)=t tanh(t/2), q(t)=1/(1+exp(t)), t>=0, and define

    H(ell_j)=c_j U/2, lambda_j=c_j/[4(ell_j+sinh ell_j)],
    ell_dj+sinh ell_dj=(d_j/c_j)(ell_j+sinh ell_j),
    u_dj=2H(ell_dj)/d_j.

For a=c_j,d_j let t_a+sinh t_a=a/(4lambda_j). For p in [0,1]
use the continuous endpoint values of

    v_a(p)=q(t_a)+(2lambda_j/a)[H(t_a)-H(|logit(p)|)],
                                  |logit(p)|<=t_a,
    v_a(p)=g0(p)=min(p,1-p),       |logit(p)|>=t_a,
    J_a=v_a(1/2), C_j=J_cj-J_dj
         =q(ell_j)+lambda_j U-q(ell_dj)-lambda_j u_dj.          (15.4)

All rates, thresholds and prices lie in compact subsets of
(0,infinity), uniformly over sufficiently large j. With
z(p)=p^2(1-p)^2, the properties of §14.2 read

    v_a<=g0, v_a concave, v_a in C^1,
    v_a''(p)=-2lambda_j/[a z(p)] on (q(t_a),1-q(t_a)),
    v_a''(p)=0 outside that interval, almost everywhere,
    0<=v_cj(p)-v_dj(p)<=C_j, C_j>0.                            (15.5)

In particular v_a' is Lipschitz and absolutely continuous; the
second-derivative jumps do not create atoms. These facts can be
checked without differentiating at a free boundary:
H(logit(p))=(2p-1)logit(p) has second derivative 1/z(p), since
4p(1-p)+(2p-1)^2=1. Smooth fit follows from
-q'(t)/H'(t)=1/[2(t+sinh t)] for t>0. The potential difference
on 0<=l<=ell_j is C_j-2lambda_j(1/c_j-1/d_j)H(l). On
ell_j<=l<=ell_dj its derivative is q'(l)+(2lambda_j/d_j)H'(l)<0;
beyond ell_dj it is zero. Symmetry gives its bounds on all p.
Also J_dj<=q(ell_j)+(2lambda_j/d_j)H(ell_j)<J_cj, proving
strict positivity. Finally q_cj(u)=q(H^(-1)(c_j u/2)) satisfies

    q_cj'(U)=-lambda_j, J_cj=q_cj(U)+lambda_j U,               (15.6)

and its second derivative is uniformly bounded near the fixed U.

For clarity, the physical likelihood used throughout is accessible
from the measured positions. Let Sigma_j be exactly (3),
C_h=Sigma_j+hK_j J as in (4), and for t=Y1, y=Y2 define

    m_(h,j)(t,y;x)=sum_(n in Z^2)
       exp[-r_n^T C_h^(-1)r_n/2]/[2pi sqrt(det C_h)],
    r_n=(t,y)^T+n-h sqrt(K_j)x e2.                             (15.7)

The prescribed position-error covariance is Sigma_j-V_j I, realized
by the three position errors in Definition 1.1. For all sufficiently
large rows these matrices and the conditional covariance
C_h-K_j(1,h)^T(1,h) are positive definite. Equation (15.7) is the
exact normalized wrapped Gaussian density for a frozen action.
The first marginal is common to both arms and action independent.
Thus the actual selected x is inserted in (15.7), and

    X=log[m_(1,j)(Y1,Y2;x)/m_(0,j)(Y1,Y2;x)]

is the observable one-run log likelihood, including for first-window
feedback. The Haar initial position is independent and contributes
no likelihood factor. This is an exact infinite-series statistic;
no finite Fourier truncation, momentum observation or lifted record
is substituted. Common action and stopping indicators cancel on
every finite stopping stratum, as in (13.11)–(13.12). Consequently
p_n=logistic(sum_(i<=n)X_i) is the true posterior, with no additional
length likelihood. A first window alone does not change it.

The physical inputs (8.3), (14.15), (14.17) give uniformly over
posteriors, histories, interim readouts and allowed actions

    E_mix[p'-p|interim]=0,
    E_mix[(p'-p)^2|interim]=z(p)w F_j(x^2)+O(wA),
    E_mix[|p'-p|^3|interim]<=K wA,
    |X|<=K_X A, |p'-p|<=K A,
    c_j<=F_j(q)<=d_j, 0<=F_j(q)-c_j<=K_F q.                   (15.8)

The conditional mixture uses the true interim arm probabilities.
Only the stated O(wA) moment precision is needed below.

### 15.2. A one-sided integral Taylor estimate without smoothing

Choose epsilon in (0,1/2) below every q(t_a) in the sufficiently
large rows under consideration. On [0,1] set

    T_epsilon(p)=min(1-epsilon,max(epsilon,p)),
    G(p)=1/[T_epsilon(p)^2(1-T_epsilon(p))^2].

Then G is positive, bounded and Lipschitz, and

    Lip(G)<=K_G=2/[epsilon^3(1-epsilon)^3], G(p)z(p)<=1.         (15.9)

The derivative of 1/z is -2(1-2p)/[p^3(1-p)^3]; clipping is
1-Lipschitz. The product bound is equality in the middle. On each
tail it follows because p(1-p) increases up to 1/2 and then decreases.
By (15.5), on the entire interval,

    v_a''(s)>=-(2lambda_j/a)G(s) almost everywhere.

More generally, if v is C^1 with absolutely continuous derivative
and v''>=-kG almost everywhere, then for any p,y in [0,1], D=y-p,

    v(y)-v(p)-v'(p)D
      =D^2 integral_0^1 (1-t)v''(p+tD)dt
      >=-(k/2)G(p)D^2-(k K_G/6)|D|^3.                        (15.10)

Integrate the absolutely continuous derivative twice to get the
identity, for either sign of D. The bound uses
G(p+tD)<=G(p)+K_G t|D|, with integrals 1/2 and 1/6. It holds
when a step crosses either free boundary, including a step starting
in the linear stopping region and entering continuation. It uses
no choice of v'' at its discontinuities.

Apply (15.10) conditionally with k=2lambda_j/a. The first moment
in (15.8) cancels the linear term. Bounded G, the uniform parameter
bounds and (15.9) yield

    E_mix[Delta v_a|interim]
      >=-(lambda_j/a)G(p)z(p)w F_j(x^2)-K wA
      >=-(lambda_j/a)w F_j(x^2)-K wA.

Hence the exact unsmoothed potentials satisfy

    lambda_j w+E_mix[Delta v_dj|interim]>=-K wA,
    lambda_j w+E_mix[Delta v_cj|interim]>=-K w(A+x^2).          (15.11)

There is no boundary-occupation estimate, convolution parameter,
terminal smoothing error or extra stopping-time hypothesis.

### 15.3. Stopped converse with the actual signed-work chance

Fix any feasible feedback policy and any deterministic charge level
T>0. Start with v_cj. At the first acquired run whose interim kick
proposal would make cumulative Q exceed T, switch to v_dj before
that impulse; include the crossing run in the d segment. The first
window has not changed the posterior. There is at most one switch,
on exactly {Q_tau>T}; equality Q_tau=T does not trigger it.
The switch loses at most C_j by (15.5), and the sum of x_i^2 on
runs assigned v_cj is at most T pathwise.

Sum (15.11) first through tau wedge n. Purchases are decided before
the fresh run, so conditioning at the interim readout is legitimate.
Finite armwise mean, bounded potentials and bounded switch loss
justify passage to tau: dominated convergence applies to terminal
potentials, monotone convergence to nonnegative cost sums, and
bounded convergence to the switch term. Since any decoder's risk
is at least E_mix[g0(p_tau)], this gives

    risk+lambda_j E_mix[w tau]
      >=J_cj-C_j P_mix(Q_tau>T)-K wT-K_U A.                    (15.12)

This includes tau=0. No integrability of an exponential of tau is
used; the accumulated O(wA) error is at most K_U A.

Here Q is only a proof variable. The exact physical comparison
(14.9), separately under BOTH arms, is

    P_h(Q_tau>T)<=P_h(W>0)+exp(-T/8)+delta_j U/w,
    delta_j=16 exp[-g(s_j-K_j)/2],
    s_j=j[L^(2j+3)+L^(-2j-3)].                                (15.13)

Its validity for unbounded stopping is essential. Conditional on
Z=z the first-window density is wrapped N(sqrt(K_j)z,s_j-K_j),
whose ratio to its common wrapped N(0,s_j) marginal differs from
one by at most delta_j, uniformly in z and the readout. Replace
only this first kernel by that independent marginal and retain
the original NORMALIZED conditional second-window kernel given
Z, first readout, action and arm. Causal coupling of augmented
records has mismatch probability through the physical stop at most
delta_j E_h tau. It preserves latent Z and signed work on each
matched run. On no mismatch through the finite physical stop the
auxiliary policy also stops there; otherwise its stop may be infinite.

In this comparison law alone, fresh Z is standard normal independent
of the interim history. In a proof filtration containing previous
latent momenta,

    M_n=exp(-W_n/4+Q_n/8)
       =exp[-sum_(i<=n)x_iZ_i/2-Q_n/8]

is a nonnegative martingale, because
E exp(-xZ/2-x^2/8)=1. Optional sampling at the auxiliary tau wedge n
and Fatou give E[M_tau; tau<infinity]<=1. On {tau<infinity,
W<=0,Q>T}, M_tau>=exp(T/8), giving exp(-T/8) as its probability
bound. Transfer this finite stopped event through the coupling,
then add the original physical chance P_h(W>0), to obtain (15.13).
This never identifies activation, Q>0 or a Brownian opportunity
with positive physical work. All negative work and later signed
cancellation remain included.

Using (15.1), (15.6), (15.12), (15.13),

    Fcal_j(U,alpha)>=q_cj(U)-alpha C_j
       -K_U[A+wT+exp(-T/8)+delta_j/w].                        (15.14)

The same lower bound applies to Fcal_j^=. Take T=16log(1/A).
Then exp(-T/8)=A^2, wT=16A^2 log(1/A)=o(A), and
delta_j/w=o(A), since s_j grows as jL^(2j) whereas log(1/A)
is linear in j. Thus, uniformly in the budget and stopping policy,

    Fcal_j(U,alpha), Fcal_j^=(U,alpha)
       >=q_cj(U)-alpha C_j-K_U A.                             (15.15)

In particular the comparison error was bounded absolutely by A;
no unsupported comparison with an arbitrarily small alpha was made.

### 15.4. Matching physical likelihood exits and passive centering

For a fixed observation-independent action x, set a_j=F_j(x^2)
and stop at the first completed run with |Lambda_n|>=t, where
Lambda_n=sum_(i<=n)X_i uses (15.7). Use the sign of Lambda to decide.
For t in a compact subinterval of (0,infinity), separately under
each arm,

    P_h(wrong exit)=q(t)+O(A),
    E_h[w tau_t]=2H(t)/a_j+O(A).                              (15.16)

For completeness, the signed iid increment mean is
D_h=a_jw/2+O(wA)>0 (the stronger (8.3) is also available).
The signed stopped likelihood is at most t+K_X A, so at tau wedge n
its expectation D_h E_h[tau wedge n] proves E_h tau<=K/w.
Thus stopping is almost surely finite under both arms. Overshoot
is at most K_X A. The exact finite-stratum likelihood identities
give the two reciprocal normalizations, so for each error e_h,

    1=(1-e_h)exp(-t)+e_h exp(t)+O(A).

Hence e_h=q(t)+O(A). Summing bounded increments through the
integrable stop gives Wald's identity and the mean formula in
(15.16). No Gaussian observation or Gaussian stopped-work law
is asserted.

As in (14.21), these exits give

    R_j(U)=q_cj(U)+O_U(A).                                    (15.17)

For the upper bound use a passive exit of nominal exposure U-K_0 A,
with K_0 large enough for BOTH mean errors in (15.16). For the lower
bound the stopped KL under arm h is D_h E_h tau. Binary data
processing and joint convexity, averaged across the two arms,
give for Bayes error r<=1/2

    (1-2r)log((1-r)/r)<=c_j U/2+O_U(A).

The inverse is smooth at fixed U>0; r>=1/2 is immediate. This
proves (15.17) without substituting the limiting passive risk.

Choose q_j^dagger attaining the exact maximum d_j and set
x_j=sqrt(q_j^dagger). By (15.8) and d_j-c_j bounded below,
q_j^dagger>=q0>0 for large j. With seed mass alpha prescribe
x_j on every acquired run and exit at t=ell_dj. On the remaining
seed mass prescribe zero actions and use a passive exit of nominal
exposure

    u_p=(U-alpha u_dj)/(1-alpha)-K_0 A.                        (15.18)

Choose alpha_0 small and j_0 large so that u_p stays positive in
a fixed neighborhood of U. A uniform K_0 makes each actual mixture
mean <=U, using (15.16). Only the rare branch can have W>0, so
both physical chance inequalities hold EXACTLY at finite j.
All actions are prescribed by the seed; acquisition uses positions.
Using (15.6) and the uniformly bounded q_cj'' near U, the risk is

    (1-alpha)q_cj(u_p)+alpha q(ell_dj)+O_U(A)
       =q_cj(U)-alpha C_j+O_U(A+alpha^2).                      (15.19)

This bounds Ical_j from above, with the actual two mean budgets.
The fast branch mean u_dj need not itself be <=U.

### 15.5. Exact equality of both actual chance budgets

The finite-row correction is the one in §14.6; its quantitative
cost already has the precision needed here. On the fixed-kick exit
branch let p_hj=P_h(W>0). Since |X|<=K_X A and ell_dj is bounded
below, tau>=k1/A and Q_tau>=k2/A for constants k1,k2>0.
Here the action ignores the current first window. Fresh stationary
Z is therefore independent of the selected action and past in the
PHYSICAL law, so the preceding work exponential is now an exact
physical martingale. Optional sampling and Fatou give

    1-exp[-k2/(8A)]<=p_hj<=1, h=0,1.                          (15.20)

A data-dependent exit does not make W conditionally N(Q,4Q).

Fix V>0, a0>0 and a nonzero allowed x_star. Acquire
N=floor(V/w) passive runs. On B_+={a0<Lambda_N<2a0}, or on
B_-={-2a0<Lambda_N<-a0}, acquire one further fresh run, execute
x_star ignoring its first window, and stop; otherwise stop at N.
Each correction branch has a prescribed action sequence: zero
through N, x_star at N+1, then zero. Only acquisition is adaptive.
Its exact chance vectors and actual mean bounds are

    v_+=p_star(P_0(B_+),P_1(B_+))=(a_+,b_+),
    v_-=p_star(P_0(B_-),P_1(B_-))=(a_-,b_-),
    p_star=Phi(|x_star|/2),
    E_h[w tau_+/-]=w[N+P_h(B_+/-)]<=V+w.                     (15.21)

Fresh preparation gives the exact p_star factor for the actual
single-kick work x_star^2+2x_star Z. Likelihood tilting on B_+
and B_- gives b_+>a_+>0 and a_->b_->0 for sufficiently large j.
The passive-prefix physical CLT (12.5) gives positive limits of
all components. Thus their cone is uniformly nondegenerate and
contains (1,1) in its interior, without reflection symmetry.

Use the fast branch with mass beta=alpha(1-A), and put
D_h=alpha-beta p_hj. Then D/(alpha A)->(1,1), uniformly in alpha,
by (15.20). The exact common seed weights

    Delta_j=b_+a_--a_+b_->0,
    r_+=(a_-D_1-b_-D_0)/Delta_j,
    r_-=(b_+D_0-a_+D_1)/Delta_j                              (15.22)

are nonnegative for all sufficiently large j, are O(alpha A), and
satisfy r_+v_++r_-v_-=D EXACTLY. With remaining seed mass
s=1-beta-r_+-r_->0 use a passive exit. Its work is identically
zero, so the two total actual chances are exactly alpha.

Let m_f,m_+,m_- be the maxima across the two actual armwise mean
exposures of the three specified nonpassive branches. These are
model constants, m_f=u_dj+O(A), m_+,m_-<=V+w. Choose nominal
passive exposure

    u_p=[U-beta m_f-r_+m_+-r_-m_-]/s-K_0 A.                  (15.23)

By (15.16), K_0 sufficiently large makes each total physical mean
<=U. Moreover u_p>0 and
u_p=U+alpha(U-u_dj)+O_U(A+alpha^2), uniformly for the same small
budgets and large rows. The correcting mass O(alpha A) changes
risk by at most that order; beta-alpha=O(alpha A). Taylor expansion
as in (15.19) yields

    Ical_j^=(U,alpha)<=q_cj(U)-alpha C_j+K_U(A+alpha^2).         (15.24)

All finite-row probabilities and means in (15.20)–(15.23) are
EXACT probabilities and integrals under the two known physical
hypothesis laws. The seed does not depend on the unknown true arm.
No CLT probabilities replace these constants in the finite-row
policy; the CLT only proves a uniform interior-cone margin.
Numerical evaluation with certified error is not needed for this
mathematical existence statement and is not asserted here.

### 15.6. Completion and scope

The inclusions Fcal_j<=Ical_j and Fcal_j^=<=Ical_j^=, together
with (15.15), (15.17), (15.19), (15.24), prove (15.2), after
increasing K_U. Neither feasibility class needs to attain its
infimum. Under A_j=o(alpha_j) and alpha_j->0,
(A_j+alpha_j^2)/alpha_j->0. Since C_j->C(U), (14.3) follows.
If sqrt(A_j)/alpha_j->k in (0,infinity), then
A_j/alpha_j=[sqrt(A_j)/alpha_j]sqrt(A_j)->0 and
A_j+alpha_j^2=O(A_j). This proves all assertions. □

Theorem 14.1 at Theory 09b168735ba5bf4c8f1acea50b08c367085ae315
assumed sqrt(A_j)=o(alpha_j). Its §14.8 explicitly called this a
sufficient verification error, not a physical barrier. The new
argument is (15.9)–(15.11), which controls the unsmoothed curvature
from below across its jumps. Physical inputs, stopped work comparison
and exact-chance construction are retained from §§13–14, with their
absolute finite-row errors. This extends the allowed joint scale;
it does not introduce a different rotor, observation or chance cost.

The fixed main boundary is
755641e71d26e6cc41c27e9bf8f10359c2656fb0. Its matrix Gaussian
Poisson and coordinate periodization results supply Fourier
background. Library/Observer/liptser2001sequential.md explicitly
has finite-alphabet likelihood/localization scope. Mathlib at the
main manifest pin 56a005855ea17e0b0958f73ec801ae140b0a1679
contains integral Taylor and stopped-process/optional-sampling tools.
These are background methods; no new Lean/kernel verification or
global literature-priority claim is made. Theorem 5.2 in the
symplectic predictive completion at the supplied Theory pin is a
squared-error prediction theorem for a linear Gaussian Hamiltonian
system, with a different target and experiment. The original
physical source here is Definition 1.1 and the rotor sources in §6,
not an external paper represented as posing this exact stopping task.

Remaining boundaries are the sharp coefficient at alpha=O(A),
including smaller budgets; the first nonzero Ical-Fcal term or a
strict gap with identical adaptive acquisition and budgets;
a sharp fixed-pathwise-exposure theorem; exact equality of both
mean exposures in this rare-work expansion; and the unrestricted
finite-cap microscopic gaps/depth boundedness questions in §§9,11.
None follows from this sequential-mean result. Exact numerical
certification of the balancing integrals and formalization also
remain unclaimed.

## 追加锚（本行以下为增补区）

## 16. A one-sided rare-work law at every positive joint scale

Use the physical completed-run experiment of §15, with independent revealed seeds, the two armwise mean exposure bounds and the actual signed-work chance bounds. Write $\mathcal R_j(u)$ for the exact passive infimum at exposure $u$ and use $C(U)$ from (15.4). The superscript $=$ denotes equality of both chance bounds. Acquisition and stopping retain the conventions of §15.

**Theorem 16.1 (Attainable first-order gain at arbitrary positive scales).** Fix $U>0$. For every sequence $\alpha_j>0$ with $\alpha_j\to0$,
$$
\liminf_{j\to\infty}\frac{\mathcal R_j(U)-\mathcal V_j(U,\alpha_j)}{\alpha_j}\ge C(U)
$$
for each of $\mathcal V=\mathcal I,\mathcal I^{=},\mathcal F,\mathcal F^{=}$. In particular this holds when $\alpha_j$ is of order $A_j$ or is $o(A_j)$. At $\alpha=0$ the four risks equal $\mathcal R_j(U)$ by the zero-budget implication of (13.14).

First, for each row the exact function $u\mapsto\mathcal R_j(u)$ is finite, convex and nonincreasing on $u>0$. Seed mixing at probabilities fixed before observing either arm mixes the two mean exposures separately and mixes the risk. Apply this to policies arbitrarily close to the two passive infima to get convexity. The zero-run policy gives finiteness. By (15.17), $\mathcal R_j(u)\to q_c(u)$ at every $u>0$, where $q_c(u)=q(H^{-1}(cu/2))$. This limit is differentiable at $U$, with derivative $-\lambda=\lim_j(-\lambda_j)$ by (15.6).

If $u_j\to U$, the secant of $\mathcal R_j$ between $U$ and $u_j\ne U$ is bounded between its secants from $U-\epsilon$ to $U$ and from $U$ to $U+\epsilon$, for any fixed $0<\epsilon<U$ and all sufficiently large $j$. Take the limits of these fixed secants and then let $\epsilon\downarrow0$. Thus for every such sequence,
$$
\mathcal R_j(u_j)=\mathcal R_j(U)-\lambda(u_j-U)+o(|u_j-U|),
$$
with exact equality at zero displacement.

For exact chance equality use the physical fast branch, the two correction branches and their exact common-seed weights of (15.20)–(15.22), with $\alpha=\alpha_j$. The fast mass is $\beta_j=\alpha_j(1-A_j)$ and the correction masses $r_{+,j},r_{-,j}$ are nonnegative and $O(\alpha_j A_j)$ uniformly. Let $s_j=1-\beta_j-r_{+,j}-r_{-,j}$. Let $m_{f,j},m_{+,j},m_{-,j}$ be the maxima over arms of the exact scaled mean exposures of those branches. In the notation of §15.4, $m_{f,j}=u_{d,j}+O(A_j)$, with $u_{d,j}\to u_d$, and both correction means are bounded. The Bayes risk of the fast exit is $q(\ell_{d,j})+O(A_j)$ with $\ell_{d,j}\to\ell_d$.

Use a passive policy on the remaining seed mass, at the exact exposure bound
$$
u_j=\frac{U-\beta_j m_{f,j}-r_{+,j}m_{+,j}-r_{-,j}m_{-,j}}{s_j}.
$$
It is positive for all sufficiently large $j$ and satisfies $u_j-U=\alpha_j(U-u_d)+o(\alpha_j)$. This choice meets both armwise budgets by the defining maxima. A passive policy with risk at most $\mathcal R_j(u_j)+\alpha_j^2$ exists by the definition of the infimum. Choosing this policy uses the known experiment and revealed seed. Its actuation is zero, so the two exact chance equalities supplied by the three nonpassive branch weights still hold. All four branch action schedules are prescribed by the seed.

The equal-prior risk of the resulting feasible exact-chance policy satisfies
$$
\begin{aligned}
r_j
&=s_j\mathcal R_j(u_j)+\alpha_j q(\ell_d)+o(\alpha_j)\\
&=\mathcal R_j(U)-\alpha_j\bigl[q_c(U)+\lambda(U-u_d)-q(\ell_d)\bigr]+o(\alpha_j).
\end{aligned}
$$
The correction branches contribute at most their total mass. The secant estimate applies since $u_j-U=O(\alpha_j)$. The bracket is $C(U)$ by (15.4) and (15.6). The exact-chance actuation-independent class is contained in the other three classes, which proves the four estimates. $\square$

The limiting fixed-exposure passive risk sets the slope at $U$. All baseline risks in the comparison are finite-row optima, and the chance equalities use the same actual work laws as §15.5. The matching upper bound on the gain for positive $\alpha_j=O(A_j)$ remains open.

## 追加锚（本行以下为增补区）

## 17. The matching rare-work converse at every positive joint scale

Keep the completed-run model of §§12–16. The decision to buy a new
run precedes its first window. Its kick is chosen from the causal
history and the actual current first wrapped window. Each physical
work contribution is $x_i^2+2x_iZ_i$, and the two means and two
positive-work probabilities are constrained separately. Let
$A=A_j$, $w=A^2$, and use the full two-character rates
$c_j=F_j(0)$ and $d_j=\max_{0\le q\le b}F_j(q)$ of §15.
Let $R_j(U)$ be the exact passive optimum at the two mean
exposure caps $U$. Let $V_j^{\rm risk}(U,\alpha)$ be any of the
feedback or actuation-independent optima, with either both work
chances bounded by $\alpha$ or both equal to it.

**Theorem 17.1 (Sharp rare-work gain with exact passive centering).**
For fixed $U>0$ and every positive sequence $\alpha_j\to0$,
$$
 \frac{R_j(U)-V_j^{\rm risk}(U,\alpha_j)}{\alpha_j}\longrightarrow C(U),
$$

where $C(U)$ is the limit in (15.4). The two controller classes
therefore have risk difference $o(\alpha_j)$, also for the equality
constraints. This holds for finite mean stopping in both arms.

**Proof.** For the passive problem with separate exposure bounds
$u_0,u_1$, write $R_j(u_0,u_1)$ for its value. Seed mixing makes it
convex and monotonicity makes it nonincreasing in each coordinate.
At $(U,U)$ choose a subgradient $(-\mu_{0,j},-\mu_{1,j})$.
The prices are nonnegative. The subgradient inequality and a
minimizing sequence of feasible passive policies give the exact
identity
$$
 \inf_{\rm passive}
  [r+\mu_{0,j}\mathbb E_0(w\tau)+\mu_{1,j}\mathbb E_1(w\tau)]
   =R_j(U)+U(\mu_{0,j}+\mu_{1,j}).
$$

The zero-run stop bounds the sum of the prices by $1/(2U)$.
At general prior $p$, let $V_j(p)$ denote the passive Lagrange
value with per-run scaled cost $w k_j(p)$ at posterior $p$, where
$k_j(p)=2[(1-p)\mu_{0,j}+p\mu_{1,j}]$. This value is concave as an
infimum of affine prior objectives, lies between zero and
$g_0(p)=\min(p,1-p)$, and is $1$-Lipschitz. Finite-horizon values
decrease to it by truncation of finite-mean passive policies.
Their measurable rules give arbitrarily close conditional
continuations.

The two exact prices converge to $\lambda/2$, where
$\lambda=\lim_j\lambda_j>0$ in (15.4). To see this, apply the
supporting inequality to the physical passive exits at levels
$(-a,b)$, $a,b>0$. The stopped likelihood identities and the
$O(A)$ overshoot, as in §12, give limiting conditional errors and
mean exposures
$$
 \begin{aligned}
 e_0&=(e^a-1)/(e^{a+b}-1),&
 e_1&=(e^b-1)/(e^{a+b}-1),\\
 m_0&=2[a-(a+b)e_0]/c,&
 m_1&=2[b-(a+b)e_1]/c,\qquad c=\lim_j c_j .
 \end{aligned}
$$

These bounds come from summing the conditional signed drifts
through the truncated exit, so the means are finite. For any
subsequential price limits $\mu_0,\mu_1$, Theorem 12.3 and the
supporting inequality imply that
$(e_0+e_1)/2+\mu_0(m_0-U)+\mu_1(m_1-U)$ is minimized at
$a=b=\ell$, where $\ell\tanh(\ell/2)=cU/2$. Subtract its two
stationarity equations. The derivative
$\partial_b(m_1-m_0)=(2/c)(1-\ell/\sinh\ell)>0$
at the symmetric point forces $\mu_0=\mu_1$.
The symmetric direction gives
$\mu_0+\mu_1=c/[4(\ell+\sinh\ell)]$.
Thus $k_j\ge k_*>0$ eventually and
$\epsilon_j=\sup_p|k_j(p)-\lambda_j|\to0$.

Use the unsmoothed potentials $v_{c,j},v_{d,j}$ of (15.4) and their
uniform gap $0\le v_{c,j}-v_{d,j}\le C_j$, with $C_j\to C(U)$.
The physical passive exit at absolute posterior levels
$\pm\ell_j$ yields
$$
 V_j(p)\le v_{c,j}(p)+O_U(A+\epsilon_j)
$$

uniformly in $p$. For a starting posterior inside the interval,
the bounded overshoot and reciprocal likelihood normalizations
give the two exit probabilities and the two scaled means with
error $O(A)$. The exponential endpoint separation stays bounded
below. Their constant-price objective is the solution of the
exit equation for $v_{c,j}$ in (15.4). Changing to $k_j$ costs
$O_U(\epsilon_j)$ by the uniform mean bound. Outside the interval,
the zero-run stop gives the inequality directly. At an already
purchased first window $y$, denote the exact passive continuation
marker by $e_j(p,y)=\mathbb E_{m pass}[V_j(p'_0)\mid p,Y_1=y]$, where
the expectation uses zero kick and the current posterior mixture.
The first-window law is common, and the bounded likelihood
increment changes $p$ by at most $O(A)$. Hence
$e_j(p,y)\le v_{c,j}(p)+O_U(A+\epsilon_j)$ and $e_j\le1/2$.

For an arbitrary feasible policy, stop its passive prefix at the
first proposed nonzero kick. At that interim history $s$, its
current first window and posterior are known. Let $N$ be its
remaining number of runs including the current one. Let $L_s$
be the conditional terminal Bayes loss plus the exact priced
exposure of subsequent runs, omitting the current sunk price.
Put $D_s=e_j(p,y)-L_s$. Splicing to a zero kick at this history
and then using a passive continuation gives
$$
 r+\mu_{0,j}\mathbb E_0(w\tau)+\mu_{1,j}\mathbb E_1(w\tau)
 \ge V_j(1/2)-\mathbb E_{\rm mix}[\mathbf1_{\{\text{first kick exists}\}}D_s].
$$

The laws through the interim prefix coincide and the current run's
price is common. Finite-horizon passive continuations justify the
splice and approximation. On histories with $D_s>0$, positivity
of the prices and $e_j\le1/2$ imply the uniform conditional mean
bound $\mathbb E_s[wN]\le 1+1/(2k_*)$.

Write $r_s=\mathbb P_s(W>0)$ for the actual remaining work chance.
All work before the interim history is zero. Condition on the
completed observation record of the remaining runs and on either
arm. Its conditional momentum density is the product of the
normalized factors in (13.6), including the factor for the current
run. Conditioning on its already chosen first window divides both
the joint and observed densities by the same common density.
The reciprocal product moment is at most $\exp(C_* wN)$.
Under the independent normal reference, the fixed record's work
has mean $Q$ and variance $4Q$, with $Q=\sum x_i^2>0$.
The Cauchy–Schwarz bound of (13.14) gives
$r_s\ge(1/4)\mathbb E_s e^{-C_*wN}$. Thus on $D_s>0$,
Jensen and the uniform conditional mean bound give $r_s\ge r_*>0$.

For $H_0\ge1$, the conditional version of (14.9) gives
$$
 \mathbb P_s(Q>H_0)\le r_s+e^{-H_0/8}+\delta_j\mathbb E_s N.
$$

To obtain it at the interim history, replace the current momentum's
first-window conditional law by a standard normal and retain the
physical second-window kernel. The first-window ratio in (14.5)
bounds the mismatch by $\delta_j$. Couple all later first windows
as in §14, so total mismatch is at most $\delta_j\mathbb E_s N$.
In the auxiliary law the work exponential
$\exp(-W_n/4+Q_n/8)$ is a nonnegative martingale with unit initial
value. Truncation and Fatou bound the probability of finite stops
with $W\le0$ and $Q>H_0$ by $e^{-H_0/8}$.

Starting at the interim history, verify $v_{c,j}$ until just before
the first proposed kick that would make $Q>H_0$, then verify
$v_{d,j}$. The two local inequalities (15.11) retain the current
first-window conditioning. The integrated errors are bounded by
$O_U(A\mathbb E_s(wN)+wH_0)$, since the sum of squares before the
switch is at most $H_0$. A switch costs at most $C_j$ in potential.
Terminal Bayes loss dominates either potential. Replacing the
constant price by the exact prices and omitting the current price
costs $O_U(\epsilon_j\mathbb E_s(wN)+w)$. Combining with the interim
marker and the work-tail bound gives, on $D_s>0$,
$$
 D_s\le C_j r_s+
 O_U(A+\epsilon_j+wH_0+e^{-H_0/8}+\delta_j/w).
$$

Since $r_s\ge r_*$, the error term can be multiplied by $r_s$
at a constant cost. Average over beneficial first histories.
The average of their conditional chances is at most the actual
mixture chance $\alpha$. The exact passive dual identity and
both exposure caps therefore give
$$
 R_j(U)-r\le \alpha
 [C_j+O_U(A+\epsilon_j+wH_0+e^{-H_0/8}+\delta_j/w)] .
$$

Take $H_0=16\log(1/A)$ and use the first-window error (14.5).
Every remainder in brackets tends to zero independently of
$\alpha$. Theorem 16.1 supplies the attained reverse limit
with both chances equal to $\alpha_j$. It belongs to all four
classes. This proves the joint assertion. $\square$

## 追加锚（本行以下为增补区）
