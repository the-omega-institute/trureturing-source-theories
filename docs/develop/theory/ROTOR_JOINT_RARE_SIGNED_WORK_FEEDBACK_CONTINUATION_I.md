# Higher-order rare signed-work envelopes for two Langevin rotors

This volume continues §§1–17 of [ROTOR_JOINT_RARE_SIGNED_WORK_FEEDBACK.md](https://github.com/the-omega-institute/trureturing-source-theories/blob/e37d731e8449a505792a125e4c0d7a7f3ddb88c5/docs/develop/theory/ROTOR_JOINT_RARE_SIGNED_WORK_FEEDBACK.md), fixed at Theory commit `e37d731e8449a505792a125e4c0d7a7f3ddb88c5`. References to earlier sections and equations use that manuscript.

## 18. Repriced rare-work envelopes and the common quadratic coefficient

Theorem 17.1 identifies the common first-order rare-work gain at every positive joint scale. This section quantifies the finite-row passive supporting prices and passive secants, then reprices the comparison at a nearby exposure. The resulting envelope approximates all four physical policy classes with error $O_U(\alpha\sqrt{A_j})$. Its Taylor expansion gives a common quadratic coefficient and excludes a quadratic feedback advantage when $\sqrt{A_j}=o(\alpha_j)$.

### 18.1. Physical experiment, constraints and notation

Use precisely the physical rotor experiment, noisy wrapped position records and completed-run acquisition convention of §§12–17. The exact-tie parameters are

$$
\begin{aligned}
L&=1+\sqrt2,&
L'&=1-\sqrt2=-L^{-1},&
\Delta&=L-L'=2\sqrt2,\\
g&=4\pi^2,&
\mu&=2\sqrt2,&
\kappa&=\frac{\Delta^2\log2}{gL},\\
B&=3.27,&
b&=\frac{B^2}{L\log2},&
K_j&=\kappa L^{-2j},\\
A_j&=\exp(-g\mu j/2),&
w_j&=A_j^2,&
r_j&=L.
\end{aligned}
\tag{18.1}
$$

The reduced Hamiltonian and stationary momentum scale remain

$$
H_P=y^2+\frac{P^2}{4},
\qquad
d\theta=2y\,dt\pmod1,
\qquad
dy=-\gamma_jy\,dt+\sqrt{\gamma_j/\beta}\,dB_t,
\qquad
\sigma^2=\frac1{2\beta}.
$$

A single unknown arm governs the entire experiment, with equal prior probabilities. Each acquired run has a fresh physical preparation conditional on that arm. Both arms execute the boundary impulse before their boundary rule. Arm $0$ then resets the shifted momentum to an independent Gibbs draw at fixed $P$; arm $1$ continues the shifted trajectory. The reset energy is outside the impulse-work account.

An independent seed is available to the controller and decoder. The decision to purchase run $i$ precedes that run and uses only the seed and completed earlier records. Once purchased, its kick may depend on its actual first wrapped window. Stopping occurs after completed runs, and stopping at $\tau=0$ is allowed. The decoder receives the acquired wrapped positions, the seed and acquired length. Momentum, unwrapped trajectories and realized work remain latent.

The actual normalized impulse work and the four separate physical constraints are

$$
\begin{aligned}
W&=\sum_{i=1}^{\tau}(x_i^2+2x_iZ_i),
& |x_i|&\le\sqrt b,\\
\mathbb E_0[w_j\tau]&\le U,
&\mathbb E_1[w_j\tau]&\le U,\\
\mathbb P_0(W>0)&\le\alpha,
&\mathbb P_1(W>0)&\le\alpha.
\end{aligned}
\tag{18.2}
$$

Require $\mathbb E_h\tau<\infty$ separately for $h=0,1$. Every signed work contribution, including later cancellation, is retained. There is no deterministic run cap or exponential stopping-time moment assumption.

Write $R_j(u_0,u_1)$ for the exact passive infimum with the two scaled mean exposure bounds $u_0,u_1$, and abbreviate

$$
R_j(u)=R_j(u,u).
$$

Let $\mathcal F_j(U,\alpha)$ be the unrestricted causal feedback infimum under (18.2). Let $\mathcal I_j(U,\alpha)$ impose the additional requirement that the seed prescribe the entire infinite action sequence before physical observations. Acquisition and decoding remain unrestricted within the completed-run convention in both classes; unacquired actions are never executed.

A superscript $=$ replaces both chance inequalities in (18.2) by

$$
\mathbb P_0(W>0)=\mathbb P_1(W>0)=\alpha.
$$

The two mean exposure constraints remain inequalities. In particular, the actuation-independent class here retains adaptive acquisition and differs from the deterministic-cap independent class of §§3–11.

For $k=0,-1$, let $(m_k,n_k)$ be the integer frequency determined by

$$
(-L)^j(n_k-m_kL)=L^k.
$$

Retain both finite-row harmonics:

$$
\begin{aligned}
\eta_{j,k}&=\exp(-gK_jm_kn_k),\\
\omega_{j,k}&=2\pi\sqrt{K_j}\,|n_k|,\\
F_j(q)&=
2\sum_{k=0,-1}
\left[
1+\eta_{j,k}^2
-2\eta_{j,k}\cos(\omega_{j,k}\sqrt q)
\right],
\qquad 0\le q\le b,\\
c_j&=F_j(0),
\qquad
d_j=\max_{0\le q\le b}F_j(q).
\end{aligned}
\tag{18.3}
$$

The maximization uses one common physical charge $q=x^2$ in both modes. From the pinned manuscript, $c_j\to c>0$ and $d_j\to d>c$.

Put

$$
H(t)=t\tanh(t/2),
\qquad
q_0(t)=\frac1{1+e^t},
\qquad t\ge0.
$$

With the row fixed, define for $a>0$

$$
f_a(s)=q_0\!\left(H^{-1}(as/2)\right),
\qquad s>0.
$$

We write $f_{c,j}=f_{c_j}$ and $f_{d,j}=f_{d_j}$. For a reference exposure $s>0$, define

$$
\begin{aligned}
t_{c,j}(s)&=H^{-1}(c_js/2),\\
\lambda_j(s)&=
\frac{c_j}
{4[t_{c,j}(s)+\sinh t_{c,j}(s)]},\\
t_{d,j}(s)+\sinh t_{d,j}(s)
&=\frac{d_j}{4\lambda_j(s)},\\
v_j(s)&=\frac{2H(t_{d,j}(s))}{d_j}.
\end{aligned}
\tag{18.4}
$$

Thus

$$
f_{c,j}'(s)=f_{d,j}'(v_j(s))=-\lambda_j(s).
$$

At $s=U$, abbreviate

$$
\ell_j=t_{c,j}(U),
\qquad
\ell_{d,j}=t_{d,j}(U),
\qquad
u_{d,j}=v_j(U).
$$

The exact finite-row linear coefficient is precisely (15.4):

$$
\begin{aligned}
C_j(s)
&=f_{c,j}(s)+\lambda_j(s)s
-f_{d,j}(v_j(s))-\lambda_j(s)v_j(s),\\
C_j(U)
&=q_0(\ell_j)+\lambda_j(U)U
-q_0(\ell_{d,j})-\lambda_j(U)u_{d,j}.
\end{aligned}
\tag{18.5}
$$

All constants below may be chosen locally uniformly for $U$ in compact subsets of $(0,\infty)$. We suppress the row subscript in $A=A_j$ and $w=A^2$ during proofs.

**Theorem 18.1 (Quantitative exact passive prices and secants).**

Fix $U>0$. On a sufficiently small fixed compact neighborhood of $U$, for all sufficiently large $j$,

$$
|R_j(s)-f_{c,j}(s)|\le K_UA_j.
\tag{18.6}
$$

For each such $s$, choose any subgradient
$(-\mu_{0,j}(s),-\mu_{1,j}(s))$ of $R_j(u_0,u_1)$ at $(s,s)$. These prices satisfy

$$
\begin{aligned}
\mu_{h,j}(s)&\ge0,
\qquad
S_j(s):=\mu_{0,j}(s)+\mu_{1,j}(s)\le\frac1{2s},\\
\inf_{\mathrm{passive}}
\left[
r+\mu_{0,j}(s)\mathbb E_0(w\tau)
+\mu_{1,j}(s)\mathbb E_1(w\tau)
\right]
&=R_j(s)+sS_j(s),\\
\epsilon_j(s):=
\max_{h=0,1}|2\mu_{h,j}(s)-\lambda_j(s)|
&\le K_U\sqrt{A_j}.
\end{aligned}
\tag{18.7}
$$

In particular, both prices are uniformly positive eventually.

On a possibly smaller neighborhood, every scalar subgradient
$g\in\partial R_j(s)$ obeys

$$
|g-f_{c,j}'(s)|\le K_U\sqrt{A_j}.
$$

Consequently, for any $s,t$ in that neighborhood,

$$
\left|
[R_j(t)-R_j(s)]
-[f_{c,j}(t)-f_{c,j}(s)]
\right|
\le K_U|t-s|\sqrt{A_j},
\tag{18.8}
$$

and, in particular,

$$
\left|
R_j(t)-R_j(U)+\lambda_j(U)(t-U)
\right|
\le K_U|t-U|\bigl[\sqrt{A_j}+|t-U|\bigr].
\tag{18.9}
$$

**Proof.** We first recall why the physical exit estimates used here are uniform on compact positive exposure intervals.

For a passive likelihood exit from $(-a,b)$, with $a,b$ in a compact subset of $(0,\infty)$, the physical increment bound is $|X|\le K_XA$, and the signed drift under either arm is $c_jw/2+O(wA)$. Summing through the truncated exit bounds the two expected lengths by $K/w$. The exit is therefore almost surely finite under both arms, and its overshoot is $O(A)$.

The two reciprocal stopped-likelihood normalizations determine the conditional errors up to $O(A)$. Summing the signed likelihood drifts then determines the separate scaled means. Explicitly, put

$$
\begin{aligned}
e_0(a,b)&=\frac{e^a-1}{e^{a+b}-1},
&
e_1(a,b)&=\frac{e^b-1}{e^{a+b}-1},\\
r(a,b)&=\frac{e_0(a,b)+e_1(a,b)}2,\\
m_0(a,b)&=\frac2{c_j}[a-(a+b)e_0(a,b)],\\
m_1(a,b)&=\frac2{c_j}[b-(a+b)e_1(a,b)].
\end{aligned}
\tag{18.10}
$$

The actual physical risk is $r(a,b)+O(A)$ and the actual scaled mean under arm $h$ is $m_h(a,b)+O(A)$, separately for $h=0,1$. For example,

$$
1=e_0e^b+(1-e_0)e^{-a}+O(A)
$$

is the arm-$0$ stopped-likelihood normalization. The other normalization gives $e_1$. All constants are uniform on the stated compact threshold sets.

At symmetric thresholds, these formulas give risk
$q_0(a)+O(A)$ and each scaled mean $2H(a)/c_j+O(A)$. A passive exit of nominal exposure $s-K_0A$, with $K_0$ sufficiently large, therefore meets both actual exposure caps $s$ and gives the upper bound in (18.6).

For the lower bound, the stopped relative entropy under arm $h$ is its one-run relative entropy times $\mathbb E_h\tau$. Binary data processing and joint convexity, averaged over the two arms, give for Bayes risk $r\le1/2$

$$
(1-2r)\log\frac{1-r}{r}
\le \frac{c_js}{2}+O_U(A).
$$

The inverse map is smooth on the compact positive exposure interval. This proves the lower bound in (18.6); $r\ge1/2$ causes no difficulty. This is also the compact-uniform form of (15.17).

Seed mixing makes $R_j(u_0,u_1)$ convex: the same seed probabilities mix each arm's mean separately and mix the equal-prior risk. The function is finite and nonincreasing in each coordinate on the open positive quadrant. It therefore has a subgradient at $(s,s)$, with the displayed nonnegative prices.

For any passive policy of risk $r$ and means $m_0,m_1$, apply the subgradient inequality at exposure bounds $(m_0+\eta,m_1+\eta)$ and let $\eta\downarrow0$. It gives

$$
r+\mu_{0,j}(s)m_0+\mu_{1,j}(s)m_1
\ge R_j(s)+sS_j(s).
$$

Conversely, a feasible minimizing sequence at $(s,s)$ gives the reverse inequality at the infimum. This proves the exact dual identity in (18.7) without assuming attainment. The zero-run stop gives

$$
R_j(s)+sS_j(s)\le\frac12,
$$

hence the price-sum bound.

Hold $j,s$ fixed and define

$$
\begin{aligned}
G_{j,s}(a,b)
={}&r(a,b)
+\mu_{0,j}(s)[m_0(a,b)-s]\\
&+\mu_{1,j}(s)[m_1(a,b)-s]
-f_{c,j}(s).
\end{aligned}
$$

Apply the exact dual identity to the physical exits just described. Equation (18.6), the $O(A)$ exit errors and the bounded price sum imply

$$
G_{j,s}(a,b)\ge-K_UA
\tag{18.11}
$$

uniformly near
$(t_{c,j}(s),t_{c,j}(s))$. At that center,

$$
G_{j,s}(t_{c,j}(s),t_{c,j}(s))=0
$$

exactly, because $r=q_0(t_{c,j}(s))$ and $m_0=m_1=s$ there.

The explicit functions in (18.10) have uniformly bounded second derivatives in this neighborhood. The same is true of $G_{j,s}$, by the price-sum bound. For either direction $(1,1)$ or $(-1,1)$, Taylor expansion at displacements $\pm t$ in (18.11) gives

$$
|\partial_{\mathrm{direction}}G_{j,s}|
\le K_U(A/t+t).
$$

Choose $t=\sqrt A$. Write $\ell=t_{c,j}(s)$. In the symmetric direction the derivative is

$$
q_0'(\ell)+S_j(s)\frac2{c_j}H'(\ell).
$$

Since

$$
-\frac{c_jq_0'(\ell)}{2H'(\ell)}
=\frac{c_j}{4(\ell+\sinh\ell)}
=\lambda_j(s),
$$

we obtain

$$
|S_j(s)-\lambda_j(s)|\le K_U\sqrt A.
$$

In the antisymmetric direction the derivative is

$$
[\mu_{1,j}(s)-\mu_{0,j}(s)]
\frac2{c_j}
\left(1-\frac{\ell}{\sinh\ell}\right).
$$

The factor in parentheses is positive and bounded away from zero on the compact positive threshold interval. Hence

$$
|\mu_{1,j}(s)-\mu_{0,j}(s)|\le K_U\sqrt A.
$$

Together these bounds prove the estimate for $\epsilon_j(s)$. Since $\lambda_j(s)$ is uniformly positive, both exact prices are uniformly positive eventually.

Finally, take nested compact exposure intervals around $U$ on which (18.6) holds. Convexity bounds each scalar subgradient $g\in\partial R_j(s)$ between the left and right secants of length $h$. Taylor expansion of $f_{c,j}$, whose second derivative is uniformly bounded, gives

$$
|g-f_{c,j}'(s)|\le K_U(h+A/h).
$$

Set $h=\sqrt A$, keeping the secant endpoints in the larger interval. A finite convex function is locally absolutely continuous, so integration proves (18.8). Taylor expansion of $f_{c,j}$ at $U$, with $f_{c,j}'(U)=-\lambda_j(U)$, gives (18.9). These estimates remain valid for displacements arbitrarily smaller than $A$; neither contains an additive row error. $\square$

**Theorem 18.2 (Quantitative converse with exact supporting prices).**

Fix $U>0$. There are a neighborhood of $U$, $j_0$ and $K_U<\infty$ such that, for every reference exposure $s$ in that neighborhood, every $j\ge j_0$ and every feasible causal policy with risk $r$ and constraints (18.2),

$$
\begin{aligned}
&r+\mu_{0,j}(s)\mathbb E_0(w\tau)
+\mu_{1,j}(s)\mathbb E_1(w\tau)\\
&\hspace{2em}\ge
R_j(s)+sS_j(s)
-\alpha[C_j(s)+K_U\sqrt A].
\end{aligned}
\tag{18.12}
$$

Consequently,

$$
r\ge
R_j(s)+(s-U)S_j(s)
-\alpha C_j(s)-K_U\alpha\sqrt A.
\tag{18.13}
$$

The policy's means need only be bounded by $U$, even when $s\ne U$. In particular,

$$
R_j(U)-r\le\alpha C_j(U)+K_U\alpha\sqrt A.
$$

The same conclusions hold for either exact-chance class.

**Proof.** Fix the reference exposure $s$ and suppress it in the prices. Put

$$
k_j(p)=2[(1-p)\mu_{0,j}+p\mu_{1,j}],
\qquad
\lambda=\lambda_j(s),
\qquad
\epsilon=\epsilon_j(s).
$$

Theorem 18.1 gives, uniformly in $p\in[0,1]$,

$$
k_j(p)\ge k_*>0,
\qquad
|k_j(p)-\lambda|\le\epsilon\le K_U\sqrt A.
$$

Let $\mathscr V_j(p)$ be the exact passive Lagrange value at prior $p$, with running price $wk_j(p)$ in the posterior filtration. Equivalently, its objective for a passive rule is

$$
(1-p)e_0+pe_1
+2(1-p)\mu_{0,j}\mathbb E_0(w\tau)
+2p\mu_{1,j}\mathbb E_1(w\tau).
$$

Thus

$$
\mathscr V_j(1/2)=R_j(s)+sS_j(s).
$$

The value is concave as an infimum of affine prior objectives, and

$$
0\le\mathscr V_j(p)\le g_0(p):=\min(p,1-p).
$$

These bounds and concavity imply that $\mathscr V_j$ is $1$-Lipschitz. Finite-horizon passive values decrease to it: truncate any finite-mean passive rule, using bounded terminal loss and convergence of its running cost. Measurable finite-horizon rules therefore provide arbitrarily close conditional passive continuations.

For $a=c_j,d_j$, let $t_a+\sinh t_a=a/(4\lambda)$ and define

$$
\phi_a(p)=
\begin{cases}
q_0(t_a)+\dfrac{2\lambda}{a}
[H(t_a)-H(|\operatorname{logit}p|)],
&|\operatorname{logit}p|\le t_a,\\[1ex]
g_0(p),
&|\operatorname{logit}p|\ge t_a.
\end{cases}
\tag{18.14}
$$

Use continuous endpoint values. These are the unsmoothed potentials of (15.4), now evaluated at the reference exposure $s$. They satisfy

$$
\phi_a\le g_0,
\qquad
0\le\phi_{c_j}-\phi_{d_j}\le C_j(s),
$$

are concave and $C^1$, and have absolutely continuous first derivatives. Their second derivatives are

$$
\phi_a''(p)
=-\frac{2\lambda}{a\,p^2(1-p)^2}
$$

in continuation and zero outside, almost everywhere. Smooth fit follows from

$$
-\frac{q_0'(t)}{H'(t)}
=\frac1{2(t+\sinh t)}.
$$

The potential difference decreases from $C_j(s)$ at $p=1/2$ to zero at the outer stopping boundaries. Also $C_j(s)>0$: using the $c_j$ threshold at rate $d_j$ gives a strictly smaller priced value than at rate $c_j$.

For completeness, the physical posterior inputs used in the verification are those of (15.8). With $z(p)=p^2(1-p)^2$, they give at every interim history

$$
\begin{aligned}
\mathbb E[p'-p\mid\mathrm{interim}]&=0,\\
\mathbb E[(p'-p)^2\mid\mathrm{interim}]
&=z(p)wF_j(x^2)+O(wA),\\
\mathbb E[|p'-p|^3\mid\mathrm{interim}]&\le KwA,\\
|p'-p|&\le KA,\\
c_j\le F_j(x^2)&\le d_j,
\qquad
F_j(x^2)-c_j\le Kx^2.
\end{aligned}
$$

These are estimates for the actual physical wrapped-position kernel, including current-first-window feedback.

To verify across the free boundaries, choose a fixed clipping interval containing all continuation intervals and let $G$ be the bounded Lipschitz clipping of $1/z$. Then $G(p)z(p)\le1$ and

$$
\phi_a''\ge-\frac{2\lambda}{a}G
$$

almost everywhere. Twice integrating the absolutely continuous derivative gives, for $D=p'-p$,

$$
\begin{aligned}
\phi_a(p')-\phi_a(p)-\phi_a'(p)D
&=D^2\int_0^1(1-t)\phi_a''(p+tD)\,dt\\
&\ge-\frac{\lambda}{a}G(p)D^2-K|D|^3.
\end{aligned}
$$

Conditional expectation therefore yields the unsmoothed physical inequalities

$$
\begin{aligned}
\lambda w+\mathbb E[\Delta\phi_{d_j}\mid\mathrm{interim}]
&\ge-KwA,\\
\lambda w+\mathbb E[\Delta\phi_{c_j}\mid\mathrm{interim}]
&\ge-Kw(A+x^2).
\end{aligned}
\tag{18.15}
$$

No smoothing or boundary-occupation hypothesis is introduced.

A passive physical exit at absolute posterior log levels
$\pm t_{c,j}(s)$ gives

$$
\mathscr V_j(p)\le\phi_{c_j}(p)+K_U(A+\epsilon)
$$

uniformly in $p$. Indeed, inside the continuation interval its mixture mean exposure is

$$
\frac2{c_j}
[H(t_{c,j}(s))-H(|\operatorname{logit}p|)]+O(A),
$$

and its terminal Bayes loss is $q_0(t_{c,j}(s))+O(A)$, by bounded overshoot and the two reciprocal likelihood normalizations. The denominator separating the endpoints stays bounded away from zero, so the estimate is uniform even near a boundary. Replacing the constant price $\lambda$ by $k_j$ costs $O_U(\epsilon)$. Outside the interval, immediate stopping gives the bound.

At an already purchased first window $t$, define the exact interim passive marker

$$
e_j(p,t)=
\mathbb E_{\mathrm{passive}}
[\mathscr V_j(p'_0)\mid p,Y_1=t].
$$

The first-window law is common to the arms, so it does not change $p$. The bounded likelihood increment, the Lipschitz property and the preceding estimate give

$$
0\le e_j(p,t)\le\frac12,
\qquad
e_j(p,t)\le\phi_{c_j}(p)+K_U(A+\epsilon).
\tag{18.16}
$$

The current run's price is already sunk.

Now take any feasible causal policy and use its posterior Bayes decoder, which can only decrease risk. Let $\sigma$ be its first acquired run with a proposed nonzero kick. At the interim history $\xi$ of this run, the prefix, seed, current first window and posterior $p$ are known. On $\{\sigma<\infty\}$ put $N=\tau-\sigma+1$ and

$$
\begin{aligned}
L_\xi
&=\mathbb E_\xi\!\left[
g_0(p_\tau)
+w\sum_{i=\sigma+1}^{\tau}k_j(p_{i-1})
\right],\\
D_\xi&=e_j(p,Y_{1,\sigma})-L_\xi.
\end{aligned}
$$

Both competing continuations omit the current sunk price. Splice the policy at this first proposal to zero action for the current purchased run, followed by a passive value continuation. Before that history the laws coincide exactly. The passive infimum and the finite-horizon approximation just described imply

$$
\begin{aligned}
&r+\mu_{0,j}\mathbb E_0(w\tau)
+\mu_{1,j}\mathbb E_1(w\tau)\\
&\hspace{2em}\ge
\mathscr V_j(1/2)
-\mathbb E_{\mathrm{mix}}
[\mathbf1_{\{\sigma<\infty\}}D_\xi].
\end{aligned}
\tag{18.17}
$$

Positive prices bound the replacement's mean cost, ensuring admissibility under both arms. This splice does not assert Bellman optimality conditional on an arbitrarily selected first window.

Only histories with $D_\xi>0$ can contribute positively to the gain. On them, $L_\xi<1/2$ and $k_j\ge k_*$ give

$$
\mathbb E_\xi[wN]
\le w+\frac1{2k_*}
\le K_0.
\tag{18.18}
$$

This is a consequence of positive advantage, rather than an additional constraint on the original policy.

Let $r_\xi=\mathbb P_\xi(W>0)$ be the actual remaining work chance. All work before $\xi$ is zero. We next establish a uniform positive lower bound on $r_\xi$.

Fix either arm and a finite completed continuation transcript of length $n$. By (13.5)–(13.8), the conditional momentum density against independent standard normals is the product of normalized factors

$$
\rho_{h,j}(z;t,y,x)
=\frac{k_{h,j}(t,y\mid z,x)}
{m_{h,j}(t,y;x)},
\qquad
\int\rho_{h,j}\,d\nu=1,
\qquad
|\rho_{h,j}-1|\le CA.
$$

The current run has the same factor even with its first window fixed: the common first-window marginal divides both its joint and observed conditional densities and cancels in their ratio. Action and stopping indicators depend only on the fixed transcript and seed, so they add no momentum factor.

Normalization gives

$$
\int\rho_{h,j}^{-1}\,d\nu
=
1+\int\frac{(\rho_{h,j}-1)^2}{\rho_{h,j}}\,d\nu
\le1+Cw.
$$

Thus the reciprocal product moment is at most $e^{C_*wn}$. On the fixed transcript, $Q=\sum x_i^2>0$ because the first proposed action is nonzero. Under the reference Gaussian product only, $W$ has law $N(Q,4Q)$, whose positive probability is at least $1/2$. Cauchy–Schwarz therefore bounds the actual conditional positive-work probability below by $\frac14e^{-C_*wn}$. Average over physical transcripts and the conditional arm mixture, then use Jensen and (18.18):

$$
r_\xi
\ge\frac14\mathbb E_\xi e^{-C_*wN}
\ge\frac14e^{-C_*K_0}
=:r_*>0.
\tag{18.19}
$$

This argument does not give a Gaussian law for physical stopped work.

We also need a conditional work-tail estimate. Write

$$
\mathfrak s_j=j[L^{2j+3}+L^{-2j-3}],
\qquad
\delta_j=16\exp[-g(\mathfrak s_j-K_j)/2].
$$

The first-window conditional-to-marginal density ratio differs from one by at most $\delta_j$, uniformly in momentum and readout, by (14.5). After fixing the current first window, replace only its conditional momentum distribution by a fresh standard normal and retain the original normalized second-window kernel given momentum, first window, action and arm. On later runs use the same first-window decoupling.

A causal coupling preserves all observed records, latent momenta and work until its first mismatch. Through the physical remaining stop its mismatch probability is at most $\delta_j\mathbb E_\xi N$.

In the auxiliary law, the proof process

$$
M_n=\exp(-W_n/4+Q_n/8)
$$

is a nonnegative martingale starting at one, since each selected action satisfies

$$
\mathbb E\exp(-xZ/2-x^2/8)=1.
$$

Truncation and Fatou give expected stopped mass at most one on finite auxiliary stops, even if the auxiliary stop is infinite on other paths. Hence, for every $H_0\ge1$, transfer of the event
$\{W\le0,Q>H_0\}$ gives

$$
\mathbb P_\xi(Q>H_0)
\le r_\xi+e^{-H_0/8}+\delta_j\mathbb E_\xi N.
\tag{18.20}
$$

The retained second-window kernel and matched latent momenta ensure that all signed cancellation remains in this comparison.

Starting at $\xi$, verify $\phi_{c_j}$ until immediately before the first proposed kick that would make the remaining cumulative $Q$ exceed $H_0$, then verify $\phi_{d_j}$. The crossing run belongs to the second segment. There is at most one switch, whose potential loss is at most $C_j(s)$. The sum of $x_i^2$ assigned to the first segment is at most $H_0$ pathwise.

Sum (18.15) through the remaining stop truncated at $n$, then let $n\to\infty$. Bounded potentials, (18.18) and terminal loss dominating either potential justify the limit. It yields

$$
\begin{aligned}
\mathbb E_\xi[g_0(p_\tau)+\lambda wN]
\ge{}&\phi_{c_j}(p)
-C_j(s)\mathbb P_\xi(Q>H_0)\\
&-K_U[wH_0+A\mathbb E_\xi(wN)].
\end{aligned}
$$

Compare this cost to $L_\xi$. Replacing constant prices by the exact prices costs at most $\epsilon\mathbb E_\xi[w(N-1)]$; omitting the current price costs $\lambda w$. Equations (18.16), (18.18) and (18.20) therefore give, on $D_\xi>0$,

$$
D_\xi\le
C_j(s)r_\xi+
K_U[A+\epsilon+wH_0+e^{-H_0/8}+\delta_j/w].
$$

By (18.19), the entire remainder may be multiplied by $r_\xi$ at a constant cost. Choose

$$
H_0=16\log(1/A).
$$

Then

$$
wH_0=16A^2\log(1/A),
\qquad
e^{-H_0/8}=A^2,
\qquad
\delta_j/w=o(A^m)
$$

for every fixed $m>0$. Together with Theorem 18.1, this proves

$$
D_\xi\le[C_j(s)+K_U\sqrt A]r_\xi
\qquad\text{on }D_\xi>0.
$$

Finally,

$$
\mathbb E_{\mathrm{mix}}
[\mathbf1_{\{\sigma<\infty,D_\xi>0\}}r_\xi]
\le
\frac{\mathbb P_0(W>0)+\mathbb P_1(W>0)}2
\le\alpha,
$$

because no work precedes the unique first intervention. Insert this bound into (18.17) and use the exact passive dual identity. This proves (18.12). Nonnegative prices and the two separate mean caps give (18.13). Every accumulated error is proportional to $\alpha$; no passive baseline error is divided by the chance budget. $\square$

**Theorem 18.3 (Repriced envelope and exact physical attainment).**

Fix $U>0$. For all sufficiently large $j$ and all sufficiently small fixed $0\le\alpha\le\alpha_0$, there is a unique nearby positive solution $u=u_j(U,\alpha)$ of

$$
(1-\alpha)u+\alpha v_j(u)=U.
\tag{18.21}
$$

It satisfies $u_j(U,0)=U$ and $|u-U|\le K_U\alpha$. Define

$$
\begin{aligned}
\mathscr P_j(U,\alpha)
&=(1-\alpha)f_{c,j}(u)
+\alpha f_{d,j}(v_j(u)),\\
\mathscr G_j(U,\alpha)
&=f_{c,j}(U)-\mathscr P_j(U,\alpha).
\end{aligned}
\tag{18.22}
$$

There are $j_0,\alpha_0>0$ and $K_U<\infty$ such that, simultaneously for

$$
\mathcal V_j\in
\{\mathcal F_j,\mathcal I_j,
\mathcal F_j^{=},\mathcal I_j^{=}\},
$$

every $j\ge j_0$ and $0<\alpha\le\alpha_0$ satisfy

$$
\left|
R_j(U)-\mathcal V_j(U,\alpha)
-\mathscr G_j(U,\alpha)
\right|
\le K_U\alpha\sqrt{A_j}.
\tag{18.23}
$$

Moreover,

$$
\begin{aligned}
0\le\mathcal I_j(U,\alpha)-\mathcal F_j(U,\alpha)
&\le K_U\alpha\sqrt{A_j},\\
0\le\mathcal I_j^{=}(U,\alpha)-\mathcal F_j^{=}(U,\alpha)
&\le K_U\alpha\sqrt{A_j}.
\end{aligned}
\tag{18.24}
$$

The attaining approximation belongs to $\mathcal I_j^{=}$: both actual chance equalities hold exactly, and both actual mean exposure bounds hold separately.

**Proof.** For $t=H^{-1}(as/2)$, direct differentiation gives

$$
f_a'(s)=-\frac{a}{4(t+\sinh t)},
\qquad
f_a''(s)=
\frac{a^2(1+\cosh t)}
{8H'(t)(t+\sinh t)^2}>0.
$$

Differentiating the equality of marginal prices in (18.4) yields

$$
v_j'(s)=
\frac{f_{c,j}''(s)}
{f_{d,j}''(v_j(s))}>0.
$$

The implicit function theorem at $\alpha=0,u=U$ proves existence and smoothness of the nearby solution of (18.21), uniformly for large rows. Its exposure derivative is

$$
(1-\alpha)+\alpha v_j'(u)>0,
$$

which gives uniqueness in the neighborhood. Compactness of the parameters gives $|u-U|\le K_U\alpha$ and keeps $u,v_j(u)$ in fixed compact positive intervals.

Define the exact-passive anchored mixture

$$
B_j(U,\alpha)
=(1-\alpha)R_j(u)+\alpha f_{d,j}(v_j(u)).
$$

We first prove a lower bound on every feasible risk. Apply Theorem 18.2 with reference exposure $s=u$. By Theorem 18.1,

$$
S_j(u)=\lambda_j(u)+O_U(\sqrt A).
$$

Since $|u-U|=O_U(\alpha)$, equation (18.13) gives

$$
r\ge
R_j(u)+(u-U)\lambda_j(u)
-\alpha C_j(u)-K_U\alpha\sqrt A.
$$

The exposure equation says

$$
u-U=\alpha[u-v_j(u)].
$$

Substitute the definition (18.5) of $C_j(u)$. The entire constant-price exposure term cancels:

$$
r\ge
R_j(u)-\alpha f_{c,j}(u)
+\alpha f_{d,j}(v_j(u))
-K_U\alpha\sqrt A.
$$

Use (18.6) only in the term multiplied by $\alpha$. We obtain

$$
r\ge B_j(U,\alpha)-K_U\alpha\sqrt A.
\tag{18.25}
$$

This step uses the actual caps $U$, not hypothetical caps $u$.

We now construct the matching exact-chance policy. Choose any maximizer $q_j^\dagger$ of the common-argument rate $F_j$ and prescribe
$x_j=\sqrt{q_j^\dagger}$ on every acquired run of a fast branch. Stop this branch at the physical likelihood exit
$\pm t_{d,j}(u)$. The physical exit estimates give its equal-prior risk $r_f$ and separate scaled means $m_{f,h}$:

$$
r_f=f_{d,j}(v_j(u))+O_U(A),
\qquad
m_f:=\max_hm_{f,h}=v_j(u)+O_U(A).
$$

The maximizer is bounded away from zero: $d_j-c_j$ is bounded below and $F_j(q)-c_j\le Kq$. Since the likelihood increment is bounded by $K_XA$ and the threshold stays bounded away from zero, every fast exit path has at least $k/A$ runs and

$$
Q\ge k'/A.
$$

The fast action ignores the current first window. Fresh physical $Z$ is therefore independent of the prescribed action and past, and the work exponential is an exact physical nonnegative martingale. Optional sampling and Fatou give, separately under the two arms,

$$
1-e^{-k''/A}\le
p_{h,j}:=\mathbb P_h(W_f>0)
\le1.
\tag{18.26}
$$

No Gaussian stopped-work distribution is inferred.

Fix $V>0$, $a_0>0$ and a nonzero allowed $x_\star$. Let
$N=\lfloor V/w\rfloor$ and acquire $N$ passive runs. Define

$$
B_+=\{a_0<\Lambda_N<2a_0\},
\qquad
B_-=\{-2a_0<\Lambda_N<-a_0\}.
$$

The plus correction branch purchases one further fresh run exactly on $B_+$, applies the prescribed kick $x_\star$ ignoring its first window, and stops; otherwise it stops at $N$. Define the minus branch similarly with $B_-$. Their seed-prescribed action schedules are zero through $N$, then $x_\star$, then zero.

With $p_\star=\Phi(|x_\star|/2)$, their exact physical chance vectors are

$$
\begin{aligned}
v_+&=p_\star
(\mathbb P_0(B_+),\mathbb P_1(B_+))
=(a_+,b_+),\\
v_-&=p_\star
(\mathbb P_0(B_-),\mathbb P_1(B_-))
=(a_-,b_-).
\end{aligned}
$$

The fresh single-kick work supplies the exact factor $p_\star$. Each branch has separate scaled mean exposures at most $V+w$.

Likelihood tilting gives $b_+>a_+>0$ and $a_->b_->0$. The physical passive-prefix central limit theorem of §12 gives positive limiting probabilities of both intervals. Hence the cone generated by $v_+,v_-$ contains $(1,1)$ in its interior with a uniform margin.

Assign fast seed mass

$$
\beta_f=\alpha(1-A)
$$

and let

$$
d_h^{\mathrm{res}}=\alpha-\beta_fp_{h,j}.
$$

By (18.26),

$$
\frac{(d_0^{\mathrm{res}},d_1^{\mathrm{res}})}
{\alpha A}\longrightarrow(1,1)
$$

uniformly over positive $\alpha$. Put

$$
\begin{aligned}
\mathfrak D_j&=b_+a_--a_+b_->0,\\
r_+&=\frac{a_-d_1^{\mathrm{res}}
-b_-d_0^{\mathrm{res}}}{\mathfrak D_j},\\
r_-&=\frac{b_+d_0^{\mathrm{res}}
-a_+d_1^{\mathrm{res}}}{\mathfrak D_j}.
\end{aligned}
\tag{18.27}
$$

For all sufficiently large $j$, these exact common seed weights are nonnegative, satisfy $r_++r_-=O_U(\alpha A)$, and solve

$$
\beta_f(p_{0,j},p_{1,j})+r_+v_++r_-v_-=(\alpha,\alpha)
$$

exactly.

Let

$$
\pi_p=1-\beta_f-r_+-r_->0,
$$

and let $m_+,m_-$ be the maxima over arms of the exact scaled mean exposures of the correction branches. Define the actual passive exposure bound

$$
u_{\mathrm{phys}}=
\frac{U-\beta_fm_f-r_+m_+-r_-m_-}{\pi_p}.
\tag{18.28}
$$

All probabilities and means here are integrals under the two known original physical laws. Their common seed weights do not depend on the unknown true arm.

The exposure equation (18.21), the fast mean estimate and the correction mass bound imply

$$
u_{\mathrm{phys}}-u=O_U(\alpha A).
\tag{18.29}
$$

Indeed, subtract $\pi_pu$ from the numerator in (18.28), use
$U=(1-\alpha)u+\alpha v_j(u)$, and note that
$\alpha-\beta_f$, $r_+$ and $r_-$ are all $O_U(\alpha A)$. For small fixed $\alpha_0$ and large $j$, $\pi_p$ stays bounded away from zero and $u_{\mathrm{phys}}$ is positive.

On seed mass $\pi_p$, use a passive policy feasible at both caps $u_{\mathrm{phys}}$ with risk arbitrarily close to $R_j(u_{\mathrm{phys}})$. For each arm separately, its total mean obeys

$$
\begin{aligned}
\mathbb E_h(w\tau)
&\le
\pi_pu_{\mathrm{phys}}
+\beta_fm_f+r_+m_++r_-m_-\\
&=U.
\end{aligned}
$$

The passive branch has work identically zero. Equation (18.27) therefore gives both actual chance equalities exactly. All four branch action schedules are prescribed by the seed; only acquisition and decoding use physical records. Each branch has finite mean under both arms, so the mixture does too.

The exact passive value is uniformly Lipschitz on the compact interval by Theorem 18.1. Letting the passive approximation error tend to zero, the constructed risk is at most

$$
\begin{aligned}
&\pi_pR_j(u_{\mathrm{phys}})
+\beta_fr_f+\frac{r_++r_-}{2}\\
&\hspace{2em}\le
(1-\alpha)R_j(u)
+\alpha f_{d,j}(v_j(u))
+K_U\alpha A\\
&\hspace{2em}=B_j(U,\alpha)+K_U\alpha A.
\end{aligned}
\tag{18.30}
$$

The class $\mathcal I_j^{=}$ is contained in each of the other three classes. Equations (18.25) and (18.30) therefore sandwich all four infima around the same $B_j$ with error $K_U\alpha\sqrt A$. They also prove both gap bounds (18.24).

It remains to identify the explicit gain envelope while retaining the exact passive baseline. Exactly,

$$
R_j(U)-B_j
=
[R_j(U)-R_j(u)]
+\alpha R_j(u)
-\alpha f_{d,j}(v_j(u)).
$$

Apply (18.8) to the difference and (18.6) only to
$\alpha R_j(u)$. Since $|u-U|=O_U(\alpha)$,

$$
R_j(U)-B_j
=
[f_{c,j}(U)-f_{c,j}(u)]
+\alpha f_{c,j}(u)
-\alpha f_{d,j}(v_j(u))
+O_U(\alpha\sqrt A).
$$

The displayed smooth expression is exactly $\mathscr G_j(U,\alpha)$. This proves (18.23). No approximation has replaced an unmultiplied exact passive baseline. $\square$

**Theorem 18.4 (Common quadratic coefficient and all positive joint scales).**

Define

$$
\begin{aligned}
D_j(U)
&=\frac12f_{c,j}''(U)(U-u_{d,j})^2\\
&=
\frac{
c_j^2(1+\cosh\ell_j)(U-u_{d,j})^2
}{
16H'(\ell_j)(\ell_j+\sinh\ell_j)^2
}
\ge0.
\end{aligned}
\tag{18.31}
$$

For the same four choices of $\mathcal V_j$, uniformly for all sufficiently large $j$ and $0<\alpha\le\alpha_0$,

$$
\left|
R_j(U)-\mathcal V_j(U,\alpha)
-\alpha C_j(U)+\alpha^2D_j(U)
\right|
\le K_U[\alpha^3+\alpha\sqrt{A_j}].
\tag{18.32}
$$

In particular,

$$
\left|
R_j(U)-\mathcal V_j(U,\alpha)-\alpha C_j(U)
\right|
\le K_U\alpha[\sqrt{A_j}+\alpha].
\tag{18.33}
$$

There is no restriction on $\alpha/A_j$. For every positive sequence $\alpha_j\to0$ satisfying $\sqrt{A_j}=o(\alpha_j)$,

$$
\begin{aligned}
R_j(U)-\mathcal V_j(U,\alpha_j)
&=\alpha_jC_j(U)-\alpha_j^2D_j(U)+o(\alpha_j^2),\\
\mathcal I_j(U,\alpha_j)-\mathcal F_j(U,\alpha_j)
&=o(\alpha_j^2),\\
\mathcal I_j^{=}(U,\alpha_j)-\mathcal F_j^{=}(U,\alpha_j)
&=o(\alpha_j^2).
\end{aligned}
\tag{18.34}
$$

Thus all four classes have the same finite-row quadratic expansion in this window. The coefficient $D_j(U)$ is strictly positive exactly when $U\ne u_{d,j}$.

**Proof.** The functions in (18.4) and the solution of (18.21) have uniformly bounded derivatives through order three on the compact region under consideration. Put

$$
v_0=v_j(U)=u_{d,j},
\qquad
a=U-v_0.
$$

Expanding the exposure equation gives

$$
u=U+\alpha a
+\alpha^2a[1-v_j'(U)]
+O_U(\alpha^3).
$$

The repriced objective is

$$
\mathscr P_j(U,\alpha)
=(1-\alpha)f_{c,j}(u)
+\alpha f_{d,j}(v_j(u)).
$$

Its two component risks have equal marginal price:

$$
f_{d,j}'(v_j(u))=f_{c,j}'(u).
$$

Together with strict convexity, this is the minimizing condition for the smooth two-rate allocation problem

$$
\min\left\{
(1-\alpha)f_{c,j}(s)+\alpha f_{d,j}(t):
(1-\alpha)s+\alpha t=U,\ s,t>0
\right\}
$$

in the positive region containing the constructed solution.

Direct Taylor expansion yields

$$
\begin{aligned}
\mathscr P_j(U,\alpha)
={}&f_{c,j}(U)\\
&+\alpha\left[
f_{d,j}(v_0)-f_{c,j}(U)
+f_{c,j}'(U)(U-v_0)
\right]\\
&+\frac{\alpha^2}{2}
f_{c,j}''(U)(U-v_0)^2
+O_U(\alpha^3).
\end{aligned}
$$

Every quadratic term involving $v_j'(U)$ cancels because
$f_{d,j}'(v_0)=f_{c,j}'(U)$. The linear bracket is $-C_j(U)$ by (18.5). The remaining quadratic coefficient is precisely $D_j(U)$, using the second derivative computed in Theorem 18.3. Hence

$$
\mathscr G_j(U,\alpha)
=\alpha C_j(U)-\alpha^2D_j(U)+O_U(\alpha^3).
$$

Combining with (18.23) proves (18.32). The coefficients are uniformly bounded on compact positive exposure intervals, so (18.33) follows.

If $\alpha_j\to0$ and $\sqrt{A_j}=o(\alpha_j)$, then

$$
\alpha_j^3+\alpha_j\sqrt{A_j}=o(\alpha_j^2).
$$

Equation (18.32) gives the four common expansions, while (18.24) gives the two $o(\alpha_j^2)$ gaps. Finally $f_{c,j}''(U)>0$, proving the assertion about the sign of $D_j(U)$. $\square$

For $\alpha\ge\sqrt{A_j}$, (18.33) gives an $O_U(\alpha^2)$ linear-envelope error; for $\alpha\le\sqrt{A_j}$ it gives $O_U(\alpha\sqrt{A_j})$. The repriced estimate (18.23) and the gap bound (18.24) retain their stated precision throughout both regions, including $\alpha=o(A_j^m)$ for every fixed $m>0$.

At $\alpha=0$, all four values equal $R_j(U)$ for sufficiently large rows. Indeed, the positive conditional lower bound (13.14) forces every feasible zero-budget rule to have $Q=0$ almost surely, hence only zero kicks.

**Theorem 18.5 (Explicit Pell error and replacement by limiting coefficients).**

Let

$$
E_j=L^{-2j}.
$$

There is a constant $K$ such that

$$
\sup_{0\le q\le b}|F_j(q)-F(q)|\le KE_j,
\qquad
|c_j-c|+|d_j-d|\le KE_j.
\tag{18.35}
$$

Let $C(U)$ and $D(U)$ be obtained from (18.5) and (18.31) by replacing $c_j,d_j$ with $c,d$. Then

$$
|C_j(U)-C(U)|+|D_j(U)-D(U)|
\le K_UE_j,
$$

and all four physical classes satisfy

$$
\left|
R_j(U)-\mathcal V_j(U,\alpha)
-\alpha C(U)+\alpha^2D(U)
\right|
\le
K_U[\alpha^3+\alpha\sqrt{A_j}+\alpha E_j].
\tag{18.36}
$$

Exactly,

$$
E_j=A_j^\nu,
\qquad
\nu=\frac{4\log L}{g\mu}>0.
\tag{18.37}
$$

For $\alpha_j=A_j^r$, $r>0$, the feedback gaps are
$O_U(A_j^{r+1/2})$. The finite-row quadratic expansion (18.34) holds for $0<r<1/2$. The same expansion with limiting coefficients $C(U),D(U)$ holds for

$$
0<r<\min(1/2,\nu).
$$

**Proof.** The frequency equation and its algebraic conjugate give

$$
u_k:=n_k-m_kL=(-1)^jL^{k-j},
\qquad
v_k:=n_k-m_kL'=(-1)^kL^{j-k}.
$$

Therefore

$$
m_k=\frac{v_k-u_k}{\Delta},
\qquad
n_k=\frac{Lv_k-L'u_k}{\Delta}.
$$

For $k=0,-1$, direct multiplication gives the exact identity

$$
K_jm_kn_k
=
\frac{\kappa}{\Delta^2}
\left[
L^{1-2k}
-2(-1)^{j+k}E_j
+L'L^{2k}E_j^2
\right].
$$

For all sufficiently large $j$, the sign of $n_k$ is $(-1)^k$, so also

$$
\omega_{j,k}
=
\frac{2\pi\sqrt\kappa}{\Delta}
\left[
L^{1-k}
-L'(-1)^{j+k}L^kE_j
\right].
$$

Consequently,

$$
\eta_{j,k}
=
\exp\!\left(-\frac{g\kappa L^{1-2k}}{\Delta^2}\right)
+O(E_j),
\qquad
\omega_{j,k}
=
\frac{2\pi\sqrt\kappa}{\Delta}L^{1-k}
+O(E_j).
$$

The exponential and cosine functions are uniformly Lipschitz on these compact parameter ranges, and $\sqrt q\le\sqrt b$. Summing both modes gives the uniform rate bound in (18.35). Evaluation at zero gives the bound on $c_j$, while

$$
\left|\max_{[0,b]}F_j-\max_{[0,b]}F\right|
\le\sup_{[0,b]}|F_j-F|
$$

gives the bound on $d_j$. No uniqueness of a maximizing kick is needed, and no separate maximization of the two harmonics occurs.

The maps from positive rates $(c,d)$ to the thresholds, prices and coefficients in (18.4), (18.5) and (18.31) are smooth near the limiting pair. Their defining scalar equations have positive derivatives. Compactness therefore proves the coefficient bound.

Insert that bound in (18.32). The additional error is at most

$$
K_U(\alpha E_j+\alpha^2E_j)
\le K_U'\alpha E_j,
$$

which proves (18.36).

Finally, $\log A_j=-g\mu j/2$ and $\log E_j=-2j\log L$, proving (18.37). For $\alpha_j=A_j^r$,

$$
\frac{\alpha_j\sqrt{A_j}}{\alpha_j^2}
=A_j^{1/2-r},
\qquad
\frac{\alpha_jE_j}{\alpha_j^2}
=A_j^{\nu-r}.
$$

These tend to zero under the stated conditions, while
$\alpha_j^3=o(\alpha_j^2)$. The gap estimate follows directly from (18.24). $\square$

The Pell error $E_j$ is separate from the much smaller physical error $A_j$. It cannot be absorbed into the latter. Retaining $C_j,D_j$ avoids this additional restriction; replacing them by $C,D$ requires controlling the extra $\alpha E_j$ term. More generally, $\sqrt{A_j}=o(\alpha_j)$ suffices for the finite-row second-order expansion, and the additional condition $E_j=o(\alpha_j)$ suffices for the limiting-coefficient version.

### 18.2. Sources, proof boundary and remaining questions

The substantive inputs to this continuation are exactly:

- `docs/develop/theory/ROTOR_JOINT_RARE_SIGNED_WORK_FEEDBACK.md` at Theory commit `e37d731e8449a505792a125e4c0d7a7f3ddb88c5`, especially the finite-row definition (7.1), the physical product and reciprocal-moment estimates in §§13.1–13.2, the first-window comparison in §14.1, the unsmoothed verification and exact correction construction in §15, and §§16–17.
- `/Users/macstudio/omega/research/crossdomain-open-anchor-01a1da1d/q61-smith-rotor-jacobi-20261210/rotor/proof.txt`, dated 2026-12-10, supplying the quantitative price identification, exact-passive secants, repricing, common quadratic coefficient and explicit Pell error.
- Its indicated base proof, `/Users/macstudio/omega/research/crossdomain-open-anchor-01a1da1d/petz-wu-smith-rotor-20261209/rotor/proof.txt`, dated 2026-12-09, supplying the exact-passive, beneficial-first-intervention argument underlying the established §17.

The literature status of the present results is `repo-derived`. All manuscript references use the single pinned Theory revision above; historical revision references inside the supplied base proof do not change that boundary. The drafting context used the Theory volume writing skill. The present preparation involved one sequential drafting pass over these inputs, without an additional reviewer or a claim of independent consensus.

The new conclusions are analytic upper bounds and common expansions for the stated completed-run mean-exposure experiment. They do not prove that the feedback gap is positive, that its upper order $\alpha\sqrt{A_j}$ is optimal, or that a later nonzero feedback coefficient exists. They do not impose or establish equality of the two expected exposures. Moving-tie extensions, sharp fixed-pathwise-exposure statements and the finite-cap microscopic depth questions remain outside this result.

The exact-chance construction uses actual finite-row probabilities and means under both original physical laws. Its existence proof does not numerically certify those integrals or the unknown exact passive optimum. No additional data are disclosed, and neither the auxiliary charge $Q$ nor an auxiliary Gaussian calculation replaces the physical signed-work constraint.

The [Pell and numerical consistency replay](../rotor-repriced-rare-work-18/replay.py) verifies the exact frequency identities and the rational interval witness that the quadratic coefficient is positive at the stated exposure.

## 追加锚（本行以下为增补区）

## 19. Smooth-fit passive calibration and the larger quadratic window

This section sharpens the error in §18 from $O_U(\alpha\sqrt{A_j})$ to $O_U(\alpha A_j)$. It uses the exact-tie experiment (18.1), both finite-row harmonics (18.3), the functions and prices (18.4)–(18.5), and the repriced envelope (18.21)–(18.22). All references to §18 use the [pinned continuation and its proofs](https://github.com/the-omega-institute/trureturing-source-theories/blob/668cfaf27bab02226195811d4a6873e345b6fe26/docs/develop/theory/ROTOR_JOINT_RARE_SIGNED_WORK_FEEDBACK_CONTINUATION_I.md#18-repriced-rare-work-envelopes-and-the-common-quadratic-coefficient). The stronger physical drift estimate comes from (8.3), also recorded in (12.3)–(12.4), of the [preceding manuscript](https://github.com/the-omega-institute/trureturing-source-theories/blob/e37d731e8449a505792a125e4c0d7a7f3ddb88c5/docs/develop/theory/ROTOR_JOINT_RARE_SIGNED_WORK_FEEDBACK.md).

We retain every physical quantifier in (18.2). For each $h=0,1$, policies satisfy

$$
\mathbb E_h[w_j\tau]\le U,
\qquad \mathbb E_h\tau<\infty,
\qquad \mathbb P_h(W>0)\le\alpha,
\qquad
W=\sum_{i=1}^{\tau}(x_i^2+2x_iZ_i),
\qquad |x_i|\le\sqrt b.
$$

A superscript $=$ replaces both chance inequalities by exact equalities and keeps both mean inequalities. Purchases precede fresh runs, actions may use the purchased run's first wrapped window, and stopping follows completed runs, including $\tau=0$. The seed, wrapped positions and acquired length are the only disclosed data. Both arms execute the impulse before their boundary rule, and reset energy stays outside the work account. We retain all later negative work and cancellation. The class $\mathcal I_j$ requires the seed to prescribe the infinite action schedule and permits adaptive acquisition and decoding. We impose no deterministic run cap or exponential stopping moment.

### 19.1. Exact passive value, supporting prices and relative secants

**Theorem 19.1 (Smooth-fit calibration).** Fix $U>0$. On nested fixed compact exposure intervals about $U$, for all sufficiently large $j$,

$$
\begin{aligned}
|R_j(s)-f_{c,j}(s)|&\le K_U A_j^2,\\
\sup_{(-\mu_0,-\mu_1)\in\partial R_j(s,s)}
\max_{h=0,1}|2\mu_h-\lambda_j(s)|&\le K_U A_j.
\end{aligned}
\tag{19.1}
$$

On the smaller interval, for every $s,t$,

$$
\left|[R_j(t)-R_j(s)]-[f_{c,j}(t)-f_{c,j}(s)]\right|
\le K_U A_j|t-s|.
\tag{19.2}
$$

The constants and row threshold are uniform in $s,t$ and in the choice of subgradient.

**Proof.** Put $A=A_j$, $w=A^2$, $c=c_j$, $\ell=H^{-1}(cs/2)$ and $\lambda=\lambda_j(s)$. Choose the outer exposure interval inside $(0,\infty)$. Then $c$, $\ell$ and $\lambda$ range over fixed compact positive intervals. All constants below are uniform there.

For the exact passive one-run log likelihood $X$, (8.3) and (12.3) of the preceding manuscript give

$$
|X|\le K_XA,
\qquad D_0:=-\mathbb E_0X=\frac{cw}{2}+O(w^2),
\qquad D_1:=\mathbb E_1X=\frac{cw}{2}+O(w^2).
\tag{19.3}
$$

This precision retains both exact finite-row harmonics. The square-lattice Fourier proof cancels the cubic unit-character terms and the unit-diagonal terms at each fixed first window. Its $O(w^2)$ drift error is stronger than the $O(wA)$ estimate used in §18.

Take any passive finite-armwise-mean rule with its Bayes decoder. Write $m_h=\mathbb E_h(w\tau)$ and $\Lambda=\sum_{i\le\tau}X_i$. The stopped-stratum likelihood identities (13.11)–(13.12) identify its exact posterior as $p=(1+e^{-\Lambda})^{-1}$, including the seed and acquired length. Bounded increments and finite means justify Wald summation. Thus, under the equal-prior physical mixture,

$$
\begin{aligned}
\mathbb E_{\mathrm{mix}}H(|\Lambda|)
&=\mathbb E_{\mathrm{mix}}[(2p-1)\Lambda]\\
&=\frac{\mathbb E_1\Lambda-\mathbb E_0\Lambda}{2}
=\frac{D_0m_0+D_1m_1}{2w}.
\end{aligned}
\tag{19.4}
$$

Define

$$
B_s(t)=q_0(t)+\frac{2\lambda}{c}H(t),
\qquad J_s=f_{c,j}(s)+\lambda s.
$$

The identity $-q_0'(t)/H'(t)=1/[2(t+\sinh t)]$ shows that $B_s$ has its unique minimum $J_s$ at $t=\ell$. Smooth fit gives $B_s'(\ell)=0$ and $B_s(t)-J_s=O((t-\ell)^2)$ near $\ell$, uniformly in $s,j$. If $r$ is the rule's exact Bayes risk, (19.4) gives the exact identity

$$
r+\frac\lambda2(m_0+m_1)
=\mathbb E_{\mathrm{mix}}B_s(|\Lambda|)
+\sum_{h=0,1}\gamma_hm_h,
\qquad
\gamma_h=\frac\lambda2-\frac{\lambda D_h}{cw}=O(w).
\tag{19.5}
$$

For $m_h\le s$, the global minimum of $B_s$ yields $r\ge f_{c,j}(s)-K_Uw$. This proves the passive lower bound. A different decoder only increases risk.

We construct the matching upper bound using four actual passive exits. Let $M(a,b)$ denote the ideal two-mean vector in (18.10). The physical exit from $(-a,b)$ has exact mean vector

$$
m^{\mathrm{phys}}(a,b)=M(a,b)+O(A)
\tag{19.6}
$$

uniformly on a fixed compact positive threshold neighborhood. Each exit has $\mathbb E_h\tau\le K_U/w$ and overshoot at most $K_XA$. Truncated signed-likelihood summation proves the mean bound directly from (19.3).

At $(a,b)=(\ell,\ell)$, $M=(s,s)$. Put $h_\ell=H'(\ell)$ and $z_\ell=1-\ell/\sinh\ell$. Its Jacobian is

$$
J=\frac1c
\begin{pmatrix}
h_\ell+z_\ell&h_\ell-z_\ell\\
h_\ell-z_\ell&h_\ell+z_\ell
\end{pmatrix}.
\tag{19.7}
$$

Its eigenvalues $2h_\ell/c$ and $2z_\ell/c$ stay uniformly positive. In particular, $J^{-1}$ is uniformly bounded. For $v\in\{-1,1\}^2$, take

$$
(a_v,b_v)=(\ell,\ell)+TAJ^{-1}v,
\qquad
d_v=m^{\mathrm{phys}}(a_v,b_v)-(s,s).
$$

Uniform Taylor expansion and (19.6) give

$$
d_v=TAv+e_v,
\qquad \|e_v\|_\infty\le K_0A+K_1T^2A^2.
\tag{19.8}
$$

Choose $T=4(K_0+1)$ once, independently of $s,j$, and then choose a uniform row threshold so that $K_1T^2A\le1$. Set $\rho=T-K_0-1>0$. For every $n\in\mathbb R^2$,

$$
\max_v n\cdot d_v\ge\rho A\|n\|_1.
$$

The support-function criterion therefore places $[-\rho A,\rho A]^2$ inside the convex hull of the four exact $d_v$. Choose common seed weights $\theta_v\ge0$ with $\sum_v\theta_v=1$ and $\sum_v\theta_vd_v=0$. Their physical mixture has both means exactly $s$. The weights use the two known physical laws and do not depend on the unknown true arm.

Every terminal path of each exit obeys $||\Lambda|-\ell|\le K_UA$. Apply smooth fit in (19.5), retaining the exact means $m_{v,h}$ and risk $r_v$:

$$
r_v+\frac\lambda2(m_{v,0}+m_{v,1})=J_s+O_U(w).
\tag{19.9}
$$

Mix with $\theta_v$. The calibrated means cancel the price term exactly and give risk $f_{c,j}(s)+O_U(w)$. This proves the first bound in (19.1). We have imposed equal means only on this auxiliary passive construction.

Seed mixing makes the exact passive value finite, convex and nonincreasing on the positive quadrant. Let $(-\mu_0,-\mu_1)$ be any exact two-price subgradient. Identity (18.7) gives, without assuming attainment,

$$
\inf_{\mathrm{passive}}[r+\mu_0m_0+\mu_1m_1]
=R_j(s)+s(\mu_0+\mu_1),
\qquad \mu_h\ge0.
\tag{19.10}
$$

Put $\delta_h=\mu_h-\lambda/2$. Apply (19.10) to each exit and subtract (19.9). The already proved value bound gives

$$
\delta\cdot d_v\ge-K_Uw.
$$

The inequality holds on their convex hull. Evaluate it at the point with coordinates $-\rho A\operatorname{sgn}(\delta_h)$ to obtain

$$
\rho A(|\delta_0|+|\delta_1|)\le K_Uw.
$$

This proves the price bound for every subgradient, uniformly throughout the outer exposure interval. Both prices are uniformly positive eventually.

Finally, on a smaller interval, convexity traps every scalar subgradient of $R_j(s)=R_j(s,s)$ between secants of length $h$. The uniform value bound and bounded $f_{c,j}''$ give

$$
|g-f_{c,j}'(s)|\le K_U(h+w/h).
$$

Set $h=A$, keeping both endpoints in the outer interval. Local absolute continuity of finite convex functions lets us integrate this $O_U(A)$ slope bound and proves (19.2), even when $|t-s|$ is arbitrarily smaller than $w$. $\square$

### 19.2. Uniform physical envelope from an exact passive splice

**Theorem 19.2 (Sharper envelope and feedback bounds).** Fix $U>0$. There are $j_0$, $\alpha_0>0$ and $K_U<\infty$ such that for every $j\ge j_0$, every $0<\alpha\le\alpha_0$, and simultaneously for

$$
\mathcal V_j\in\{\mathcal F_j,\mathcal I_j,
\mathcal F_j^{=},\mathcal I_j^{=}\},
$$

we have

$$
\left|R_j(U)-\mathcal V_j(U,\alpha)-\mathscr G_j(U,\alpha)\right|
\le K_U\alpha A_j,
\tag{19.11}
$$

and

$$
\begin{aligned}
0\le\mathcal I_j(U,\alpha)-\mathcal F_j(U,\alpha)&\le K_U\alpha A_j,\\
0\le\mathcal I_j^{=}(U,\alpha)-\mathcal F_j^{=}(U,\alpha)&\le K_U\alpha A_j.
\end{aligned}
\tag{19.12}
$$

The attaining approximation belongs to $\mathcal I_j^{=}$ under both original physical laws. These bounds require no lower bound on $\alpha$ depending on $A_j$.

**Proof.** First fix a reference $s$ in the interval of Theorem 19.1 and any exact supporting prices. Write $S=\mu_0+\mu_1$, $\lambda=\lambda_j(s)$,

$$
k(p)=2[(1-p)\mu_0+p\mu_1],
\qquad \epsilon=\max_h|2\mu_h-\lambda|\le K_UA.
$$

Thus $k(p)\ge k_*>0$ uniformly. Let $\mathscr V_s(p)$ be the exact physical passive Lagrange value at prior $p$ with running cost $wk(p)$. Exact duality gives

$$
\mathscr V_s(1/2)=R_j(s)+sS.
$$

At the first proposed nonzero kick, let $\xi$ include the seed, passive prefix, current purchased first window and posterior $p$. Put $\sigma$ for its run index and $N=\tau-\sigma+1$. Define the exact interim passive marker and continuation cost by

$$
\begin{aligned}
e_s(p,t)&=\mathbb E_{\mathrm{passive}}
[\mathscr V_s(p'_0)\mid p,Y_1=t],\\
L_\xi&=\mathbb E_\xi\left[g_0(p_\tau)
+w\sum_{i=\sigma+1}^{\tau}k(p_{i-1})\right],\\
D_\xi&=e_s(p,Y_{1,\sigma})-L_\xi,
\qquad g_0(p)=\min(p,1-p).
\end{aligned}
$$

Both continuations omit the already sunk current acquisition price. Splice to zero action in that run and then to a finite-horizon passive continuation approaching $\mathscr V_s$. The laws coincide exactly before the first proposal. The spliced policy is passive, and positive prices ensure finite means under both arms. Letting its approximation error vanish proves precisely the inherited (18.17), instantiated at $s$:

$$
\begin{aligned}
r+\mu_0\mathbb E_0(w\tau)+\mu_1\mathbb E_1(w\tau)
&\ge R_j(s)+sS
-\mathbb E_{\mathrm{mix}}
[\mathbf1_{\{\sigma<\infty\}}D_\xi]\\
&\ge R_j(s)+sS
-\mathbb E_{\mathrm{mix}}
[\mathbf1_{\{\sigma<\infty,D_\xi>0\}}D_\xi].
\end{aligned}
\tag{19.13}
$$

This comparison keeps the physical passive baseline exact before any approximation. It uses neither the entropy estimate (19.5) nor a pointwise replacement of $R_j(s)$.

On $D_\xi>0$, (18.16)–(18.19) give

$$
\mathbb E_\xi(wN)\le K_*,
\qquad
r_\xi:=\mathbb P_\xi(W>0)
\ge\frac14\mathbb E_\xi e^{-CwN}\ge r_*>0.
\tag{19.14}
$$

These constants are uniform in $s$, the history and the original policy. The first bound follows from $L_\xi<1/2$ and $k\ge k_*$. For the second, condition on a finite physical transcript and the arm. The normalized latent momentum factors obey $|\rho_i-1|\le CA$ and $\int\rho_i^{-1}\,d\nu\le1+Cw$. The fixed current first-window marginal cancels from this ratio. The reciprocal product bound and Cauchy–Schwarz compare the actual work event with its Gaussian reference probability, which is at least $1/2$ when $Q=\sum x_i^2>0$. Average under the same physical conditional mixture and apply Jensen. The Gaussian product serves only as a conditional reference.

For every $H_0\ge1$, (18.20) gives

$$
\mathbb P_\xi(Q>H_0)
\le r_\xi+e^{-H_0/8}+\delta_j\mathbb E_\xi N,
\qquad
\delta_j=16e^{-g(\mathfrak s_j-K_j)/2},
\quad
\mathfrak s_j=j[L^{2j+3}+L^{-2j-3}].
$$

Its coupling changes only first-window dependence and retains the physical normalized second-window kernel and latent momenta on matched paths. The auxiliary nonnegative work martingale and Fatou justify the bound without an exponential stopping moment, including infinite auxiliary stops on unmatched paths.

Use the unsmoothed verification (18.15) with $\phi_{c_j}$ before the first proposed charge crossing of $H_0$ and $\phi_{d_j}$ thereafter. There is at most one switch with loss $C_j(s)$, and pre-switch charge is at most $H_0$. Compare to the exact marker using (18.16). On beneficial histories the inherited proof, before substituting its old price estimate, yields

$$
D_\xi\le C_j(s)r_\xi
+K_U[A+\epsilon+wH_0+e^{-H_0/8}+\delta_j/w].
\tag{19.15}
$$

The sunk current price costs only $O(w)$. Bounded potentials and (19.14) justify truncation limits. Choose $H_0=16\log(1/A)$. Then $wH_0=O(A)$, $e^{-H_0/8}=A^2$ and $\delta_j/w=o(A^m)$ for every fixed $m>0$. Theorem 19.1 and $r_\xi\ge r_*$ turn (19.15) into

$$
D_\xi\le[C_j(s)+K_UA]r_\xi
\quad\hbox{on }D_\xi>0.
$$

The leading coefficient remains $C_j(s)$. Only the remainder gains the factor $A$. Under the same physical mixture used in (19.13),

$$
\mathbb E_{\mathrm{mix}}
[\mathbf1_{\{\sigma<\infty,D_\xi>0\}}r_\xi]
\le\frac{\mathbb P_0(W>0)+\mathbb P_1(W>0)}2
\le\alpha.
$$

Before this unique first intervention work is zero, so the event includes every later signed cancellation. Insert the inequality in the exact splice (19.13) and apply both mean caps with nonnegative prices:

$$
\begin{aligned}
r+\mu_0\mathbb E_0(w\tau)+\mu_1\mathbb E_1(w\tau)
&\ge R_j(s)+sS-\alpha[C_j(s)+K_UA],\\
r&\ge R_j(s)+(s-U)S-\alpha C_j(s)-K_U\alpha A.
\end{aligned}
\tag{19.16}
$$

The original policy need only satisfy the caps at $U$.

Now take $s=u=u_j(U,\alpha)$ from (18.21). Choose $\alpha_0$ once so that every such $u$ lies in the smaller fixed exposure interval. Theorem 19.1 then gives $S=\lambda_j(u)+O_U(A)$ uniformly in $u$ and $\alpha$. Since $u-U=\alpha[u-v_j(u)]=O_U(\alpha)$, substitution of (18.5) into (19.16) gives

$$
\begin{aligned}
r&\ge R_j(u)-\alpha f_{c,j}(u)
+\alpha f_{d,j}(v_j(u))-K_U\alpha A\\
&\ge B_j(U,\alpha)-K_U\alpha A,\\
B_j(U,\alpha)&=(1-\alpha)R_j(u)+\alpha f_{d,j}(v_j(u)).
\end{aligned}
\tag{19.17}
$$

Here we use the value approximation only on $\alpha R_j(u)$, at cost $O_U(\alpha A^2)$.

For the matching upper bound, reuse exactly the physical seed mixture (18.26)–(18.30). Its fast branch prescribes a common-argument maximizing kick and stops at the actual likelihood exit $\pm t_{d,j}(u)$. Its risk is $f_{d,j}(v_j(u))+O_U(A)$, its maximum armwise mean is $v_j(u)+O_U(A)$, and its actual work probabilities satisfy $p_h\ge1-e^{-k/A}$. Assign mass $\beta_f=\alpha(1-A)$. The residual vector obeys

$$
\frac{(\alpha-\beta_fp_0,\alpha-\beta_fp_1)}{\alpha A}
=(1,1)+O(e^{-k/A}/A),
$$

uniformly over all positive $\alpha$. The two passive-prefix, single-kick correction branches in (18.27) have bounded separate means and chance vectors spanning a cone with a uniform interior margin about $(1,1)$. Their exact nonnegative common seed masses $r_+,r_-=O_U(\alpha A)$ solve

$$
\beta_f(p_0,p_1)+r_+v_++r_-v_-=(\alpha,\alpha)
$$

under the original two physical laws. Set $\pi_p=1-\beta_f-r_+-r_-$ and use (18.28) for $u_{\mathrm{phys}}$, taking each branch mean as its maximum over arms. Then $u_{\mathrm{phys}}-u=O_U(\alpha A)$, and a passive minimizing sequence at both caps $u_{\mathrm{phys}}$ gives each total mean at most $U$. The mixture belongs to $\mathcal I_j^{=}$ and has finite means under both arms. Equation (18.30), whose error already has the sharper order, gives

$$
\mathcal I_j^{=}(U,\alpha)
\le B_j(U,\alpha)+K_U\alpha A.
\tag{19.18}
$$

The constants in these branch estimates are uniform on the compact threshold sets containing all $u$ and $v_j(u)$. Class inclusions and (19.17)–(19.18) prove (19.12) and sandwich all four values around $B_j$.

Finally, retain the exact difference

$$
R_j(U)-B_j
=[R_j(U)-R_j(u)]+\alpha R_j(u)
-\alpha f_{d,j}(v_j(u)).
$$

Apply the relative secant (19.2) to the bracket, costing $K_UA|U-u|=O_U(\alpha A)$. Apply (19.1) only to $\alpha R_j(u)$, costing $O_U(\alpha A^2)$. The remaining smooth expression is exactly $\mathscr G_j(U,\alpha)$. This proves (19.11). No unmultiplied $O(A^2)$ baseline error enters the converse or this subtraction, even for $\alpha\ll A$. $\square$

### 19.3. Quadratic window and the remaining microscopic residual

**Corollary 19.3 (Finite-row quadratic law).** With $D_j(U)$ as in (18.31), the same four classes satisfy, uniformly for every $j\ge j_0$ and $0<\alpha\le\alpha_0$,

$$
\left|R_j(U)-\mathcal V_j(U,\alpha)
-\alpha C_j(U)+\alpha^2D_j(U)\right|
\le K_U(\alpha^3+\alpha A_j).
\tag{19.19}
$$

For every positive sequence $\alpha_j\to0$ with $A_j=o(\alpha_j)$,

$$
\begin{aligned}
R_j(U)-\mathcal V_j(U,\alpha_j)
&=\alpha_jC_j(U)-\alpha_j^2D_j(U)+o(\alpha_j^2),\\
\mathcal I_j(U,\alpha_j)-\mathcal F_j(U,\alpha_j)
&=o(\alpha_j^2),\\
\mathcal I_j^{=}(U,\alpha_j)-\mathcal F_j^{=}(U,\alpha_j)
&=o(\alpha_j^2).
\end{aligned}
\tag{19.20}
$$

In particular,

$$
R_j(U)-\mathcal V_j(U,\sqrt{A_j})
=\sqrt{A_j}C_j(U)-A_jD_j(U)+O_U(A_j^{3/2}),
\tag{19.21}
$$

and both feedback gaps at this scale are $O_U(A_j^{3/2})$.

For any fixed $M<\infty$ and all $0<\alpha\le M A_j$ in the theorem's range, the precise remaining estimates are

$$
\begin{aligned}
\left|R_j(U)-\mathcal V_j(U,\alpha)
-\alpha C_j(U)+\alpha^2D_j(U)\right|
&\le K_U(1+M^2A_j)\alpha A_j,\\
\left|R_j(U)-\mathcal V_j(U,\alpha)-\alpha C_j(U)\right|
&\le K_{U,M}\alpha A_j.
\end{aligned}
\tag{19.22}
$$

Thus the residual is $O_{U,M}(\alpha A_j)$ at $\alpha=O(A_j)$. At $\alpha\asymp A_j$ it has the quadratic order, and at $\alpha=o(A_j)$ its bound exceeds $\alpha^2$. These estimates leave the microscopic quadratic coefficient and any positive feedback separation unresolved.

**Proof.** The smooth envelope calculation in Theorem 18.4 gives

$$
\mathscr G_j(U,\alpha)
=\alpha C_j(U)-\alpha^2D_j(U)+O_U(\alpha^3).
$$

Combine it with (19.11) to prove (19.19). Divide its error by $\alpha_j^2$ to get $O_U(\alpha_j+A_j/\alpha_j)$, which tends to zero in (19.20). Equation (19.12) proves the two gap assertions. Substitution gives (19.21). For (19.22), use $\alpha^3\le M^2A_j\alpha A_j$ and the uniform bound on $D_j(U)$. $\square$

Every power $\alpha_j=A_j^r$ with $0<r<1$ therefore has the common quadratic law. For arbitrary $0<\alpha\le\alpha_0$, (19.12) also makes either feedback gap divided by $\alpha\sqrt{A_j}$ at most $K_U\sqrt{A_j}$, which tends to zero.

The finite-row qualification remains essential. With $E_j=L^{-2j}$, the inherited coefficient comparison (18.35)–(18.37) adds $O_U(\alpha E_j)$ when $C_j,D_j$ are replaced by their limits. The resulting residual is $O_U(\alpha^3+\alpha A_j+\alpha E_j)$, so the limiting-coefficient quadratic law additionally requires $E_j=o(\alpha_j)$.

### 19.4. Sources and inherited boundaries

The result is `repo-derived`. Its physical inputs are the [likelihood and Fourier proofs in (8.3), §12 and §§13–15](https://github.com/the-omega-institute/trureturing-source-theories/blob/e37d731e8449a505792a125e4c0d7a7f3ddb88c5/docs/develop/theory/ROTOR_JOINT_RARE_SIGNED_WORK_FEEDBACK.md), together with the [exact duality, first-intervention splice, correction construction and Taylor proofs in §18](https://github.com/the-omega-institute/trureturing-source-theories/blob/668cfaf27bab02226195811d4a6873e345b6fe26/docs/develop/theory/ROTOR_JOINT_RARE_SIGNED_WORK_FEEDBACK_CONTINUATION_I.md#18-repriced-rare-work-envelopes-and-the-common-quadratic-coefficient). The new steps calibrate four exact physical exit means, cancel their first-order overshoot cost by smooth fit, localize every supporting price to $O_U(A_j)$ and propagate that bound through the exact passive comparison.

The §18 notes on the physical observation boundary, exact chance correction, finite-mean stopping, and the separate Pell error remain inherited. The earlier positivity witness for $D(1/2)$ also remains inherited. The new argument proves neither a positive feedback gap nor optimality of the remaining $O_U(\alpha A_j)$ order, and it adds no equality requirement on the original mean caps. It leaves the other model extensions listed in §18.2 outside its scope.

## 追加锚（本行以下为增补区）
