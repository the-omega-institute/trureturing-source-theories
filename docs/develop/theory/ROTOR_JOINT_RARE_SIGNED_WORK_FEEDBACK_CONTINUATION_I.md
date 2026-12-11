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


## 20. Exact-price cancellation and a microscopic no-feedback window

This section continues [§19 at Theory pin `5dda60f4b1f048bcf32158c1260d9bce641bd496`](https://github.com/the-omega-institute/trureturing-source-theories/blob/5dda60f4b1f048bcf32158c1260d9bce641bd496/docs/develop/theory/ROTOR_JOINT_RARE_SIGNED_WORK_FEEDBACK_CONTINUATION_I.md#19-smooth-fit-passive-calibration-and-the-larger-quadratic-window). The estimates (19.1)–(19.2), exact duality (19.10), and exact passive splice (19.13) remain inputs. We sharpen the common exact-passive envelope and both feedback gaps from $O_U(\alpha A_j)$ to $O_U(\alpha A_j^2[1+\log(1/A_j)])$. This resolves the feedback part of the residual in (19.22) when $A_j^2\log(1/A_j)=o(\alpha_j)$, including $\alpha_j\sim kA_j$ for fixed $k>0$. A common passive secant remains explicit; the argument does not identify its quadratic limit. Existing manuscript bytes and earlier statements are left unchanged.

### 20.1. Physical constraints, exact finite rates and the repriced envelope

Retain exactly the parameters in (18.1), the two finite harmonics in (18.3), and the physical classes in (18.2). In particular, with $L=1+\sqrt2$, $g=4\pi^2$, $\mu=2\sqrt2$, $\kappa=(2\sqrt2)^2\log2/(gL)$, $B=3.27$, $b=B^2/(L\log2)$ and $K_j=\kappa L^{-2j}$, put

$$
\begin{aligned}
A&=A_j=e^{-g\mu j/2},\qquad w=A^2,\qquad L_A=1+\log(1/A),\\
(-L)^j(n_k-m_kL)&=L^k,\qquad k=0,-1,\\
\eta_{j,k}&=e^{-gK_jm_kn_k},\qquad
\omega_{j,k}=2\pi\sqrt{K_j}|n_k|,\\
F_j(q)&=2\sum_{k=0,-1}
[1+\eta_{j,k}^2-2\eta_{j,k}\cos(\omega_{j,k}\sqrt q)],\\
c_j&=F_j(0),\qquad d_j=\max_{0\le q\le b}F_j(q).
\end{aligned}
\tag{20.1}
$$

One physical charge $q=x^2$ enters both harmonics. No limiting rate replaces $c_j$ or $d_j$. Uniformly for large $j$, there are fixed positive constants such that $c_*\le c_j<d_j\le d_*$, $d_j-c_j\ge k_*$ and $F_j(q)-c_j\le Kq$.

For each original arm $h=0,1$, every admissible policy satisfies

$$
\begin{aligned}
\mathbb E_h(w\tau)&\le U,\qquad \mathbb E_h\tau<\infty,\\
\mathbb P_h(W>0)&\le\alpha,\qquad
W=\sum_{i=1}^{\tau}(x_i^2+2x_iZ_i),\qquad |x_i|\le\sqrt b.
\end{aligned}
\tag{20.2}
$$

A superscript $=$ imposes both actual chance equalities, leaving both mean exposure constraints as inequalities. The unknown arm is fixed with equal prior; purchased runs are fresh physical preparations under it. Both arms execute each impulse before the boundary rule; arm $0$ resets the shifted momentum and arm $1$ continues it. Reset energy is outside this impulse account. Momentum and realized work are latent, all later negative work and signed cancellations are retained, and the available data are wrapped positions, seed and acquired length. Purchase precedes the fresh run; a purchased run's kick may use its actual first window; stopping follows completed runs and allows $\tau=0$. In $\mathcal I_j$, the seed prescribes the whole infinite action schedule, while acquisition and decoding remain adaptive. There is no deterministic run cap or exponential stopping-moment requirement.

Use $H(t)=t\tanh(t/2)$, $q_0(t)=(1+e^t)^{-1}$ and $f_a(s)=q_0(H^{-1}(as/2))$. As in (18.4)–(18.5), let

$$
\begin{aligned}
\ell&=H^{-1}(c_js/2),\qquad
\lambda_j(s)=\frac{c_j}{4(\ell+\sinh\ell)},\\
t_{d,j}(s)+\sinh t_{d,j}(s)&=\frac{d_j}{4\lambda_j(s)},\qquad
v_j(s)=\frac{2H(t_{d,j}(s))}{d_j},\\
C_j(s)&=f_{c,j}(s)+\lambda_j(s)s
-f_{d,j}(v_j(s))-\lambda_j(s)v_j(s).
\end{aligned}
\tag{20.3}
$$

Here $R_j(s)=R_j(s,s)$ is the exact physical passive two-cap value. For fixed $U>0$, define the nearby solution and envelope by

$$
\begin{aligned}
(1-\alpha)u+\alpha v_j(u)&=U,\qquad u=u_j(U,\alpha),\\
B_j(U,\alpha)&=(1-\alpha)R_j(u)+\alpha f_{d,j}(v_j(u)).
\end{aligned}
\tag{20.4}
$$

The implicit function theorem applies uniformly on a fixed compact positive exposure neighborhood: the derivative in $u$ is $1+O_U(\alpha)$. Choose $\alpha_0>0$ and a uniform row threshold so that every $u$ stays in the smaller interval of Theorem 19.1. All constants below are independent of $j$, $0<\alpha\le\alpha_0$, the reference exposure in that interval, the exact supporting subgradient and the policy or beneficial intervention history. They may depend on $U$ and on the fixed physical and correction parameters. Thresholds, rates and prices lie in fixed compact positive sets; a single choice of the smooth cutoff below suffices for all of them.

**Theorem 20.1 (Exact-passive common envelope).** There are $j_0$, $\alpha_0>0$ and $K_U<\infty$ such that, for every $j\ge j_0$ and $0<\alpha\le\alpha_0$, simultaneously for $\mathcal V_j\in\{\mathcal F_j,\mathcal I_j,\mathcal F_j^{=},\mathcal I_j^{=}\}$,

$$
B_j-K_U\alpha A_j^2L_{A_j}
\le\mathcal V_j(U,\alpha)
\le B_j+K_U\alpha A_j^2.
\tag{20.5}
$$

Consequently,

$$
\begin{aligned}
0\le\mathcal I_j-\mathcal F_j&\le K_U\alpha A_j^2L_{A_j},\\
0\le\mathcal I_j^{=}-\mathcal F_j^{=}&\le K_U\alpha A_j^2L_{A_j},\\
R_j(U)-\mathcal V_j(U,\alpha)
&=R_j(U)-B_j(U,\alpha)+O_U(\alpha A_j^2L_{A_j}).
\end{aligned}
\tag{20.6}
$$

The upper construction has seven top-level physical seed branches: four calibrated constant-maximizing-kick exits, two actual passive-prefix single-kick chance corrections, and one passive branch approaching its exact infimum. Each branch has finite mean separately under each arm. The construction belongs to $\mathcal I_j^{=}$ and solves both actual chance equalities exactly. There is no row-dependent lower bound on $\alpha$ in (20.5).

### 20.2. Signed posterior moments and boundary-valid curvature comparison

We first prove the sharper verification input used in the converse. Let $X$ be the exact observable one-run log-likelihood increment from the normalized wrapped density (15.7), at the actual chosen action. The strong conditional moment input (8.3), conditional on the past and the current first window, is

$$
\begin{aligned}
|X|&\le K A,\\
\mathbb E_hX&=(2h-1)wF_j(x^2)/2+O(w^2),\\
\mathbb E_hX^2&=wF_j(x^2)+O(w^2),\\
\mathbb E_hX^3&=O(w^2),\qquad
\mathbb E_h|X|^4=O(w^2).
\end{aligned}
\tag{20.7}
$$

These retain the exact finite rates. The cubic cancellation comes from the exact-tie square-lattice Fourier shells, as in the discussion after (19.3). It is a signed third-moment assertion; replacing it with the absolute cubic estimate $O(wA)$ loses the improvement.

At interim posterior $p$, let $D=\operatorname{logistic}(\operatorname{logit}p+X)-p$ and $z(p)=p^2(1-p)^2$. The first window has a common law and adds no likelihood. Exact posterior martingality and Taylor expansion of the logistic function, whose fixed-order derivatives are uniformly bounded, give

$$
\begin{aligned}
\mathbb E_{\mathrm{mix}}D&=0,\qquad |D|\le KA,\\
\mathbb E_{\mathrm{mix}}D^2&=z(p)wF_j(x^2)+O(w^2),\\
\mathbb E_{\mathrm{mix}}D^3&=O(w^2),\qquad
\mathbb E_{\mathrm{mix}}D^4=O(w^2).
\end{aligned}
\tag{20.8}
$$

For example, $D^2=z(p)X^2+p(1-p)\operatorname{logistic}''(\operatorname{logit}p)X^3+O(X^4)$ and $D^3=p^3(1-p)^3X^3+O(X^4)$. First apply (20.7) under each arm and then average with the true interim posterior weights. Endpoint values follow by continuity; all error bounds are uniform in $p$ and the interim history.

Suppose $k(p)>0$ is affine and uniformly bounded above and below. Let $\phi$ be a concave $C^1$ stopping potential with absolutely continuous derivative, equal to $g_0(p)=\min(p,1-p)$ outside its compact continuation interval, and satisfying $\phi''=-2k/(az)$ inside. Choose a fixed smooth cutoff $0\le\chi\le1$, equal to one on all continuation intervals considered here and supported in $(0,1)$. Set

$$
G(p)=16+\chi(p)[1/z(p)-16],\qquad G(0)=G(1)=16,
\qquad V''(p)=-2k(p)G(p)/a.
$$

The function $G$ is smooth and bounded, $G\ge0$, and $zG\le1$. The residual $\phi-V$ is convex: its almost-everywhere second derivative is zero in continuation and nonnegative outside. Smooth fit excludes derivative atoms. Jensen's inequality therefore gives the exact comparison

$$
\mathbb E_{\mathrm{mix}}[\phi(p+D)-\phi(p)]
\ge\mathbb E_{\mathrm{mix}}[V(p+D)-V(p)].
$$

Taylor-expand the smooth $V$ through degree three. Its fourth derivative is uniformly bounded. Equation (20.8) yields

$$
\mathbb E_{\mathrm{mix}}\Delta\phi
\ge-\frac{k(p)}aG(p)z(p)wF_j(x^2)-Kw^2
\ge-\frac{k(p)}a wF_j(x^2)-Kw^2.
\tag{20.9}
$$

This holds through crossings of either free boundary. It neither smooths the physical stopping rule nor assumes any boundary-occupation estimate.

### 20.3. Asymmetric potentials at the exact two supporting prices

Fix a reference $s$ and any $(-\mu_0,-\mu_1)\in\partial R_j(s,s)$. By (19.1) and (19.10),

$$
\begin{aligned}
S&=\mu_0+\mu_1,\qquad \mu_h>0,\qquad
|2\mu_h-\lambda_j(s)|\le K_UA,\\
\inf_{\mathrm{passive}}[r+\mu_0m_0+\mu_1m_1]
&=R_j(s)+sS,\qquad m_h=\mathbb E_h(w\tau).
\end{aligned}
\tag{20.10}
$$

Put $k(p)=2[(1-p)\mu_0+p\mu_1]$. For every $a\in[c_j,d_j]$, define local endpoints $l_a<1/2<r_a$ by

$$
\int_{l_a}^{r_a}\frac{k(p)}{z(p)}\,dp=a,
\qquad
\int_{l_a}^{r_a}\frac{p\,k(p)}{z(p)}\,dp=\frac a2.
\tag{20.11}
$$

At symmetric prices $\mu_0=\mu_1=\lambda/2$, where $\lambda=\lambda_j(s)$, these endpoints are $l_a=q_0(t_a)$ and $r_a=1-l_a$, with $t_a+\sinh t_a=a/(4\lambda)$. For $Q(p)=k(p)/z(p)$, the endpoint Jacobian is

$$
\begin{pmatrix}-Q(l)&Q(r)\\-lQ(l)&rQ(r)\end{pmatrix},
\qquad \det=-(r-l)Q(l)Q(r)\ne0.
\tag{20.12}
$$

The implicit function theorem and compactness give smooth endpoints with uniformly bounded fixed-order derivatives on one fixed neighborhood of the entire symmetric parameter set, uniformly for $a\in[c_j,d_j]$. Define

$$
\phi_a^\mu(p)=
\begin{cases}
p-\dfrac2a\displaystyle\int_{l_a}^{p}(p-t)\dfrac{k(t)}{z(t)}\,dt,
&l_a\le p\le r_a,\\
g_0(p),&p\notin[l_a,r_a].
\end{cases}
\tag{20.13}
$$

The two endpoint equations give matching values and derivatives at $r_a$; matching at $l_a$ is immediate. Thus $\phi_a^\mu$ is concave, $C^1$, uniformly $C^{1,1}$, and at most $g_0$, with curvature $-2k/(az)$ in continuation.

Differentiating (20.11) at fixed $\mu$ gives

$$
l_a'=\frac{1/2-r_a}{(r_a-l_a)Q(l_a)}<0,
\qquad
r_a'=\frac{1/2-l_a}{(r_a-l_a)Q(r_a)}>0.
$$

Hence the $d_j$ continuation interval strictly contains the $c_j$ interval. The difference $\Delta_\mu=\phi_{c_j}^\mu-\phi_{d_j}^\mu$ is nonnegative, rises on the left strip and falls on the right strip. In the $c_j$ interval,

$$
\Delta_\mu''(p)
=-\frac{2k(p)}{z(p)}\left(\frac1{c_j}-\frac1{d_j}\right)
\le-k_\Delta<0.
$$

There is a unique maximizer $p_*$, equal to $1/2$ at symmetric prices. Smooth dependence and uniform strict concavity give

$$
\begin{aligned}
|p_*-1/2|&\le K_U|\mu_1-\mu_0|,\\
0\le C(\mu)-\Delta_\mu(1/2)&\le K_U|\mu_1-\mu_0|^2\le K_Uw,
\qquad C(\mu)=\max_p\Delta_\mu(p).
\end{aligned}
\tag{20.14}
$$

These are statements about explicit comparison potentials, not replacements of the physical observation kernel by a diffusion.

### 20.4. The exact passive priced marker to order $w$

Let $V_\mu(p)$ be the exact physical passive Lagrange value at prior $p$, over rules of finite mean under each arm, with per-run posterior price $wk(p)$. Its prior-$p$ objective is the terminal Bayes loss plus $2(1-p)\mu_0\mathbb E_0(w\tau)+2p\mu_1\mathbb E_1(w\tau)$. In particular,

$$
V_\mu(1/2)=R_j(s)+sS.
$$

For an already purchased first window $t$, omit its sunk price and put $e_\mu(p,t)=\mathbb E_{\mathrm{passive}}[V_\mu(p'_0)\mid p,Y_1=t]$. We claim

$$
|V_\mu(p)-\phi_{c_j}^\mu(p)|\le K_Uw,
\qquad
|e_\mu(p,t)-\phi_{c_j}^\mu(p)|\le K_Uw
\tag{20.15}
$$

uniformly in $p,t$ and all the exact prices in (20.10).

For the lower bound, sum (20.9) for $x=0$ through the rule truncated at $n$. Terminal $g_0$ dominates $\phi_{c_j}^\mu$. Bounded potentials and finite means justify passage to the actual stop. Near-minimizers may be restricted to total priced cost at most $g_0(p)+\varepsilon\le1$, since immediate stopping is admissible. Nonnegative terminal risk and $k\ge k_{\min}>0$ then give $\mathbb E_{\mathrm{mix}}(w\tau)\le1/k_{\min}$. The accumulated defect $Kw^2\mathbb E_{\mathrm{mix}}\tau$ is $O_U(w)$. No restriction is imposed on other admissible policies.

For the upper bound, stop the actual passive posterior upon exit from $(l_{c_j},r_{c_j})$, immediately if already outside. Extend the continuation formula smoothly to a fixed compact neighborhood of this interval. Before exit, (20.8) and the exact continuation curvature imply

$$
wk(p)+\mathbb E_{\mathrm{mix}}\Delta\phi_{\mathrm{ext}}=O_U(w^2).
\tag{20.16}
$$

This physical exit has $\mathbb E_h\tau\le K_U/w$ separately for both arms. Indeed, the signed log-likelihood drift is $c_jw/2+O(w^2)>0$, and the stopped signed log odds are bounded above by a fixed threshold span plus $K_XA$. Truncated Wald summation bounds $\mathbb E_h(\tau\wedge n)$ uniformly and then gives the finite mean. Its posterior overshoot is at most $K_UA$; smooth fit gives $|g_0(p_\tau)-\phi_{\mathrm{ext}}(p_\tau)|\le K_UA^2$. Summing (20.16) proves the upper bound, uniformly even when the start approaches a boundary.

Finally, the derivative of $\phi_{c_j}^\mu$ is uniformly Lipschitz. Conditional on the purchased first window, $\mathbb E(p'_0-p)=0$ and $\mathbb E(p'_0-p)^2=O(w)$. Thus $\mathbb E\phi_{c_j}^\mu(p'_0)=\phi_{c_j}^\mu(p)+O_U(w)$, proving the interim assertion in (20.15). No equilibrium excess distribution, renewal limit or differentiability of a physical overshoot law has been assumed.

### 20.5. Price sensitivity and exact cancellation in the converse

At $\mu^*=(\lambda/2,\lambda/2)$, $\lambda=\lambda_j(s)$, the central potential values are

$$
\phi_{c_j}^{\mu^*}(1/2)=f_{c,j}(s)+\lambda s,
\qquad
\phi_{d_j}^{\mu^*}(1/2)=f_{d,j}(v_j(s))+\lambda v_j(s).
$$

Each partial derivative in $\mu_0,\mu_1$ of the first value is $s$, and of the second is $v_j(s)$. To see this, reflection equates the partial derivatives at symmetric prices. On the symmetric path the value at rate $a$ is

$$
J_a(\lambda)=q_0(t_a)+\frac{2\lambda}{a}H(t_a),
\qquad t_a+\sinh t_a=\frac a{4\lambda}.
$$

Threshold stationarity cancels the $t_a$ derivative, so $J_a'(\lambda)=2H(t_a)/a$. Differentiation on this path is $(\partial_{\mu_0}+\partial_{\mu_1})/2$, proving the assertions. Uniform Taylor expansion, (20.10) and (20.14) yield

$$
C(\mu)=C_j(s)+(s-v_j(s))[S-\lambda_j(s)]+O_U(w).
\tag{20.17}
$$

The linear price term is essential. We neither strengthen $S-\lambda=O_U(A)$ nor assume differentiability of $R_j$ or physical arm-reflection symmetry.

Use the exact first-intervention splice (19.13). At the first proposed nonzero kick, the history $\xi$ contains seed, passive prefix, purchased first window and posterior. Let $N$ count remaining acquired runs including the current one, and let $D_\xi$ be the exact interim passive marker minus the proposed continuation's expected terminal Bayes loss and future running prices. Both omit the already sunk current acquisition price. Then

$$
r+\mu_0\mathbb E_0(w\tau)+\mu_1\mathbb E_1(w\tau)
\ge R_j(s)+sS
-\mathbb E_{\mathrm{mix}}[\mathbf1_{\{\text{first intervention},D_\xi>0\}}D_\xi].
\tag{20.18}
$$

The inherited conditional physical arguments (18.18)–(18.20), recalled in (19.14)–(19.15), give on $D_\xi>0$

$$
\begin{aligned}
\mathbb E_\xi(wN)&\le K_*,\qquad
r_\xi:=\mathbb P_\xi(W>0)\ge r_*>0,\\
\mathbb P_\xi(Q>H_0)&\le r_\xi+e^{-H_0/8}+\delta_j\mathbb E_\xi N,
\qquad Q=\sum x_i^2,\\
\delta_j&=16e^{-g(\mathfrak s_j-K_j)/2},\qquad
\mathfrak s_j=j[L^{2j+3}+L^{-2j-3}].
\end{aligned}
\tag{20.19}
$$

These bounds concern the original conditional physical law. For the positive lower bound, condition on a finite transcript and the arm: latent momentum has a normalized product tilt of standard Gaussians, with factors $1+O(A)$ and reciprocal product moment at most $e^{CwN}$. The fixed first-window marginal cancels. Under the reference product, $W$ is $N(Q,4Q)$ and $Q>0$, so its positive-work probability is at least $1/2$. Cauchy–Schwarz and then Jensen with the finite-mean bound give $r_*>0$. This does not assert a Gaussian law for actual stopped work. The charge-tail coupling changes only first-window dependence and retains the normalized physical second-window kernel. Its mismatch probability is at most $\delta_j\mathbb E_\xi N$; on matched paths momenta, actions and all signed work terms coincide. A nonnegative auxiliary work martingale, truncation and Fatou prove the tail bound even when auxiliary paths do not stop. No exponential stopping moment is required.

Apply (20.9) to the actual controlled posterior. Since $c_j\le F_j(x^2)\le d_j$ and $F_j(x^2)-c_j\le Kx^2$,

$$
\begin{aligned}
wk(p)+\mathbb E\Delta\phi_{d_j}^\mu&\ge-K_Uw^2,\\
wk(p)+\mathbb E\Delta\phi_{c_j}^\mu&\ge-K_Uw(w+x^2).
\end{aligned}
\tag{20.20}
$$

Switch from $\phi_{c_j}^\mu$ to $\phi_{d_j}^\mu$ just before the first proposed charge that would make $Q$ exceed $H_0$. There is at most one switch, with loss at most $C(\mu)$ on $\{Q>H_0\}$; charge assigned to the $c_j$ potential is at most $H_0$ pathwise. Summing through the actual remaining stop accumulates at most $K_U[w\mathbb E_\xi(wN)+wH_0]$ in defects. The sunk current price is $O_U(w)$, and (20.15) costs $O_U(w)$. Bounded potentials and finite means justify all truncation limits. Equations (20.19)–(20.20) imply

$$
D_\xi\le C(\mu)r_\xi
+K_U[w+wH_0+e^{-H_0/8}+\delta_j/w].
\tag{20.21}
$$

Choose $H_0=16\log(1/A)\ge1$. Then $e^{-H_0/8}=w$ and $\delta_j/w=o(A^m)$ for every fixed $m>0$. With $r_\xi\ge r_*$,

$$
D_\xi\le[C(\mu)+K_UwL_A]r_\xi.
$$

Before this unique intervention all work is zero. Thus the average of $r_\xi$ over its beneficial histories is at most $[\mathbb P_0(W>0)+\mathbb P_1(W>0)]/2\le\alpha$, with every later signed cancellation included in final $W$. Insert this bound in (20.18), then use both separate mean caps and $\mu_h\ge0$:

$$
r\ge R_j(s)+(s-U)S-\alpha C(\mu)-K_U\alpha wL_A.
\tag{20.22}
$$

Take $s=u$ from (20.4). Its exact exposure identity gives $u-U=\alpha[u-v_j(u)]$. Keeping the linear term of (20.17) produces the exact cancellation

$$
(u-U)S-\alpha(u-v_j(u))(S-\lambda_j(u))
=\alpha(u-v_j(u))\lambda_j(u).
\tag{20.23}
$$

Substitute (20.3) into (20.22):

$$
\begin{aligned}
r&\ge R_j(u)-\alpha f_{c,j}(u)
+\alpha f_{d,j}(v_j(u))-K_U\alpha wL_A\\
&\ge B_j(U,\alpha)-K_U\alpha wL_A.
\end{aligned}
\tag{20.24}
$$

Only in the final line do we use $|R_j(u)-f_{c,j}(u)|\le K_Uw$, already multiplied by $\alpha$. No unmultiplied passive-baseline error enters, even for arbitrarily small positive $\alpha\ll w$. This is the lower half of Theorem 20.1 for every class.

### 20.6. Seven physical branches and the matching upper bound

Choose a maximizer $q_j^\dagger$ of the joint function $F_j$ and prescribe $x_j=\sqrt{q_j^\dagger}$ on every acquired fast run. The uniform gap $d_j-c_j\ge k_*$ and bound $F_j(q)-c_j\le Kq$ ensure $q_j^\dagger\ge q_*>0$. The actual fixed-action likelihood increments are independent and identically distributed under each arm, with (20.7) at rate $d_j$.

First calibrate both exact fast mean exposures to $(v,v)$, where $v=v_j(u)$. The proof of Theorem 19.1 applies to this fixed-action experiment with $c_j$ replaced by $d_j$. To spell out the calibration, let $t=t_{d,j}(u)$, $\lambda=\lambda_j(u)$, and $D_0=-\mathbb E_0X$, $D_1=\mathbb E_1X$. For any finite-armwise-mean rule in this iid experiment, its exact terminal likelihood satisfies

$$
\mathbb E_{\mathrm{mix}}H(|\Lambda|)
=\frac{D_0m_0+D_1m_1}{2w},\qquad
D_h=d_jw/2+O(w^2).
$$

The scalar function $q_0(t')+(2\lambda/d_j)H(t')$ has derivative zero at $t$. Consequently every actual likelihood exit from $(-a,b)$ with $(a,b)=(t,t)+O_U(A)$ has

$$
r_{a,b}+\frac\lambda2(m_{a,b,0}+m_{a,b,1})
=f_{d,j}(v)+\lambda v+O_U(w).
\tag{20.25}
$$

This uses smooth fit and bounded overshoot, not neglect of overshoot. The exact physical mean vector is $M_d(a,b)+O_U(A)$, where

$$
\begin{aligned}
e_0&=\frac{e^a-1}{e^{a+b}-1},\qquad
e_1=\frac{e^b-1}{e^{a+b}-1},\\
M_{d,0}(a,b)&=\frac2{d_j}[a-(a+b)e_0],\\
M_{d,1}(a,b)&=\frac2{d_j}[b-(a+b)e_1].
\end{aligned}
$$

At $(t,t)$ it equals $(v,v)$. Its Jacobian is

$$
J_d=\frac1{d_j}
\begin{pmatrix}
H'(t)+z_t&H'(t)-z_t\\
H'(t)-z_t&H'(t)+z_t
\end{pmatrix},\qquad z_t=1-t/\sinh t>0.
\tag{20.26}
$$

The eigenvalues $2H'(t)/d_j$ and $2z_t/d_j$ are uniformly bounded away from zero. For $\varepsilon\in\{-1,1\}^2$, take four threshold pairs

$$
(a_\varepsilon,b_\varepsilon)=(t,t)+TAJ_d^{-1}\varepsilon.
$$

Their exact mean displacements from $(v,v)$ are $TA\varepsilon+e_\varepsilon$, with $\|e_\varepsilon\|_\infty\le K_0A+K_1T^2A^2$ uniformly. Choose $T=4(K_0+1)$ once, and then $j_0$ so that $K_1T^2A\le1$. With $\rho=T-K_0-1>0$, the support-function argument in (19.8) puts $[-\rho A,\rho A]^2$ inside their exact convex hull. Common nonnegative seed weights $\theta_\varepsilon$ therefore make both means exactly $v$. They depend on the two known physical laws, not on which unknown arm is true. Mixing (20.25) gives

$$
m_{\mathrm{fast},0}=m_{\mathrm{fast},1}=v,
\qquad r_{\mathrm{fast}}=f_{d,j}(v)+O_U(w).
\tag{20.27}
$$

Each exit has finite armwise mean at most $K_U/w$ by the truncated signed-drift argument. Its positive thresholds stay bounded away from zero and $|X|\le K_XA$, so every path takes at least $k_1/A$ runs. Hence $Q\ge k_2/A$. Each kick ignores its current first window, so the fresh physical $Z$ is standard normal and independent of the past before its run. The nonnegative physical martingale $\exp(-W_n/4+Q_n/8)$ and Fatou at the actual likelihood stop imply, for the four-exit mixture as well,

$$
1-e^{-k_3/A}\le p_h:=\mathbb P_h(W_{\mathrm{fast}}>0)\le1,
\qquad h=0,1.
\tag{20.28}
$$

No Gaussian stopped-work law has been used.

For the two correction branches fix $V_*>0$, $a_*>0$ and an allowed nonzero $x_*$. Acquire $N=\lfloor V_*/w\rfloor$ actual passive runs. On the completed-prefix event $B_+=\{a_*<\Lambda_N<2a_*\}$, respectively $B_-=\{-2a_*<\Lambda_N<-a_*\}$, purchase one additional run, apply the prescribed kick $x_*$ ignoring its first window, and stop; otherwise stop at $N$. Each branch's infinite schedule is zero through $N$, $x_*$ at $N+1$, and zero thereafter. Only acquisition is adaptive. Their exact chance vectors are

$$
\begin{aligned}
\mathbf v_+=(a_+,b_+)&=\Phi(|x_*|/2)(\mathbb P_0(B_+),\mathbb P_1(B_+)),\\
\mathbf v_-=(a_-,b_-)&=\Phi(|x_*|/2)(\mathbb P_0(B_-),\mathbb P_1(B_-)),\\
\mathbb E_h(w\tau_\pm)&=w[N+\mathbb P_h(B_\pm)]\le V_*+w.
\end{aligned}
\tag{20.29}
$$

The normal factor is exact for this one fresh kick. Likelihood tilting and the deterministic-prefix physical CLT, as proved in (15.21) and (18.27), give $b_+>a_+>0$, $a_->b_->0$, and a uniform nondegenerate chance cone with $(1,1)$ strictly in its interior. No physical arm-reflection symmetry is assumed. In particular, after enlarging the row threshold, $D_{\mathrm{cone}}=b_+a_--a_+b_-$ is bounded below by a fixed positive constant and the interior margin can be chosen uniformly.

Assign total fast mass $\beta=\alpha(1-A^3)$ and put $z_h=\alpha-\beta p_h$. Equation (20.28) gives, uniformly over arbitrary positive $\alpha$,

$$
\frac{(z_0,z_1)}{\alpha A^3}
=(1,1)+O(e^{-k_3/A}/A^3).
$$

Use the exact correction masses

$$
r_+=\frac{a_-z_1-b_-z_0}{D_{\mathrm{cone}}},
\qquad
r_-=\frac{b_+z_0-a_+z_1}{D_{\mathrm{cone}}}.
\tag{20.30}
$$

The uniform cone margin makes these nonnegative for all sufficiently large $j$, and $r_++r_-=O_U(\alpha A^3)$. They solve

$$
\beta(p_0,p_1)+r_+\mathbf v_++r_-\mathbf v_-=(\alpha,\alpha)
\tag{20.31}
$$

under the two original physical laws. This changes only the numerical reserve mass from the earlier $\alpha(1-A)$ construction; it does not change the work event.

Let $m_\pm=\max_{h=0,1}\mathbb E_h(w\tau_\pm)$ be the exact maximum correction means, and define

$$
\pi=1-\beta-r_+-r_->0,
\qquad
u_{\mathrm{phys}}=\frac{U-\beta v-r_+m_+-r_-m_-}{\pi}.
\tag{20.32}
$$

From (20.4), (20.27) and (20.30), $u_{\mathrm{phys}}-u=O_U(\alpha A^3)$; it stays positive in the same fixed exposure neighborhood. On the final passive branch use a policy feasible at both caps $u_{\mathrm{phys}}$ with risk approaching $R_j(u_{\mathrm{phys}})$. For each original arm the total scaled mean is at most

$$
\pi u_{\mathrm{phys}}+\beta v+r_+m_++r_-m_-=U.
$$

Passive work is identically zero, so (20.31) enforces both actual chance equalities exactly. All seven top-level branches have finite mean separately under both arms. Their schedules are seed prescribed, and the seed is disclosed to the decoder.

The passive infimum need not be attained. If desired it can be approached by finite-horizon policies with finite seed support: truncate an integrable passive policy, so its means decrease and its risk converges; approximate its seed mixture in the risk and two finite mean coordinates by a finite mixture; then use an arbitrarily small $\tau=0$ seed mass to remove any cap excess. The risk still converges to the same infimum. This approximation of a feasible passive branch neither restricts the original classes to bounded horizons nor adds physical charged branches.

By §19 the exact passive value is uniformly Lipschitz on this neighborhood. Correction risks are at most $1/2$ with their Bayes decoders. Letting the passive approximation error vanish, the mixture risk is at most

$$
\begin{aligned}
\pi R_j(u_{\mathrm{phys}})+\beta r_{\mathrm{fast}}+(r_++r_-)/2
&\le(1-\alpha)R_j(u)+\alpha f_{d,j}(v)+K_U\alpha w\\
&=B_j(U,\alpha)+K_U\alpha w.
\end{aligned}
\tag{20.33}
$$

This proves the upper half of (20.5) in $\mathcal I_j^{=}$. Its construction is feasible in every other class. The converse (20.24) applies to every class, and the inclusions $\mathcal F_j\le\mathcal I_j$ and $\mathcal F_j^{=}\le\mathcal I_j^{=}$ prove (20.6), enlarging $K_U$ once if necessary. This completes the proof of Theorem 20.1. $\square$

### 20.7. Vanishing quadratic feedback and the residual common passive secant

**Corollary 20.2 (Microscopic no-feedback window).** For every positive sequence $\alpha_j\to0$ satisfying

$$
A_j^2\log(1/A_j)=o(\alpha_j),
\tag{20.34}
$$

both actual feedback gaps obey

$$
\mathcal I_j(U,\alpha_j)-\mathcal F_j(U,\alpha_j)=o(\alpha_j^2),
\qquad
\mathcal I_j^{=}(U,\alpha_j)-\mathcal F_j^{=}(U,\alpha_j)=o(\alpha_j^2).
\tag{20.35}
$$

This includes $\alpha_j\sim kA_j$ for every fixed $k>0$, every power $\alpha_j=A_j^r$ with $0<r<2$, and the portion of $\alpha_j=O(A_j)$ with $A_j^2\log(1/A_j)\ll\alpha_j$. At $\alpha=kA_j$, the common-envelope error in (20.6) is $O_U(A_j^3\log(1/A_j))=o(\alpha^2)$.

**Proof.** Divide either gap bound in (20.6) by $\alpha_j^2$. The result is at most $K_UA_j^2L_{A_j}/\alpha_j$, which tends to zero under (20.34). For $\alpha_j\sim kA_j$ it is $O_U(A_j\log(1/A_j))$, and for $\alpha_j=A_j^r$ it is $O_U(A_j^{2-r}\log(1/A_j))$. $\square$

These compare unrestricted and seed-prescribed optimal values, including both exact-chance classes, rather than merely two selected policies or activation/unsigned-charge surrogates. They exclude a positive quadratic feedback coefficient in the stated window. They do not identify a common quadratic correction to the passive-centered value.

To isolate that remaining question, set

$$
e_j(s)=R_j(s)-f_{c,j}(s),\qquad
G_j=f_{c,j}(U)-(1-\alpha)f_{c,j}(u)-\alpha f_{d,j}(v_j(u)).
$$

Theorem 19.1 gives

$$
|e_j(s)|\le K_UA_j^2,
\qquad |e_j(t)-e_j(s)|\le K_UA_j|t-s|.
\tag{20.36}
$$

The exact centering identity is

$$
R_j(U)-B_j=G_j+e_j(U)-e_j(u)+\alpha e_j(u).
\tag{20.37}
$$

The smooth calculation (18.31) gives

$$
G_j=\alpha C_j(U)-\alpha^2D_j(U)+O_U(\alpha^3),
\qquad D_j(U)=\frac12 f_{c,j}''(U)[U-v_j(U)]^2\ge0.
$$

It is strictly positive when $U\ne v_j(U)$; no positivity at a possible degeneracy is presumed. Combining (20.6), (20.36) and (20.37) proves, uniformly for all four classes,

$$
\begin{aligned}
R_j(U)-\mathcal V_j(U,\alpha)
={}&\alpha C_j(U)-\alpha^2D_j(U)\\
&+e_j(U)-e_j(u)
+O_U(\alpha^3+\alpha A_j^2L_{A_j}).
\end{aligned}
\tag{20.38}
$$

When $\alpha_j\sim kA_j$, both displayed remainder terms are $o(\alpha_j^2)$, but the common passive secant $e_j(U)-e_j(u)$ is bounded only by $O_U(\alpha_jA_j)=O_U(\alpha_j^2)$. Its normalized value or sign is not asserted. An actual passive-value derivative estimate or smooth asymptotic expansion would be needed to eliminate it. Thus (20.38) does not extend the old smooth-coefficient quadratic formula throughout $\alpha=O(A_j)$; it identifies the obstruction as passive and common to all four classes. No physical renewal law has been posited to remove it.

The inner feedback scale $\alpha=O(A_j^2\log(1/A_j))$ remains unresolved, as do sharpness of the logarithm and any positive feedback lower bound. Replacing finite-row $C_j,D_j$ by limiting coefficients introduces the separate inherited Pell error $O_U(\alpha E_j)$ with $E_j=L^{-2j}$, as in (18.35)–(18.37). It cannot be absorbed into $A_j$ or $w_j$; any limiting-coefficient quadratic assertion additionally requires $E_j=o(\alpha_j)$. The exact-rate envelope and gap claims (20.4)–(20.6), (20.34)–(20.35) need no such assumption and no comparison between $\alpha_j$ and the first-window decoupling error.

### 20.8. Sources, provenance and verification boundary

The result is `repo-derived`, continuing [Theorems 19.1–19.2 and the residual (19.22) at the stated pin](https://github.com/the-omega-institute/trureturing-source-theories/blob/5dda60f4b1f048bcf32158c1260d9bce641bd496/docs/develop/theory/ROTOR_JOINT_RARE_SIGNED_WORK_FEEDBACK_CONTINUATION_I.md). The physical inputs are the [strong conditional moments (8.3), stopped likelihood and latent-product comparison (13.11)–(13.14), first-window decoupling and work tail (14.5), (14.9), exact finite-row density (15.3)–(15.7), and physical correction branches (15.20)–(15.21)](https://github.com/the-omega-institute/trureturing-source-theories/blob/e37d731e8449a505792a125e4c0d7a7f3ddb88c5/docs/develop/theory/ROTOR_JOINT_RARE_SIGNED_WORK_FEEDBACK.md). The exact duality, physical mean map, first-intervention splice, conditional chance proof, exposure equation and Taylor calculation are inherited from §18, and the improved passive values and every-subgradient estimates from §19.

This section is adapted from the local analytic research checkpoint `complex-phase-mps-20261210/pell-rotor/proof.txt`, read in full together with its standard-library `replay.py`. The new steps are the signed posterior moment upgrade, convex curvature decomposition, asymmetric endpoint system, $O_U(w)$ exact priced marker, retained linear-price term and its cancellation, fast two-mean calibration, and smaller exact chance reserve. The accompanying replay checks endpoint equations and Jacobian, curvature and maximal-gap behavior, price derivatives and cancellation, scalar smooth fit, chance-cone algebra, exact passive centering and asymptotic orders. Its numerical transcendental checks are consistency evidence, not interval certificates or physical simulations; it does not numerically evaluate the exact $R_j$, supporting prices, overshoot laws or physical chance probabilities.

The research checkpoint reports a read-only Lean source audit: nearby Pell arithmetic, reset-clock and divergence identities do not formalize this stopping experiment or supply the new arguments. This contribution makes no new Lean/kernel, frozen-declaration or official-acceptance claim. The extension preserves latent signed work, the two separate original-arm mean inequalities, the two chance conditions, finite-armwise-mean admissibility and the physical observation boundary. It proves no positive feedback lower bound, no common normalized passive-secant limit, and no result for the other model extensions excluded in §18. It requires no build, oracle, publication, ledger operation or shared-source modification to prepare this append block.

## 追加锚（本行以下为增补区）

## 21. Uniform passive correction and the common quadratic value at the likelihood scale

This section continues §§18–20 at [Theory revision 4856f0c93b931641177010912fe0220803a16759](https://github.com/the-omega-institute/trureturing-source-theories/blob/4856f0c93b931641177010912fe0220803a16759/docs/develop/theory/ROTOR_JOINT_RARE_SIGNED_WORK_FEEDBACK_CONTINUATION_I.md). We prove a uniform second-order expansion of the exact passive value. It identifies the common passive secant left open in (20.38) when $\alpha_j\sim kA_j$. Earlier statements retain their original scope and bytes.

### 21.1. Physical scope and result

Retain exactly (20.1)–(20.4), including the finite-row rates $c_j,d_j$, the exposure allocation $u_j(U,\alpha)$ and the four classes
$\mathcal F_j,\mathcal I_j,\mathcal F_j^{=},\mathcal I_j^{=}$. In particular, for each original arm $h=0,1$,

$$
\begin{aligned}
\mathbb E_h(w_j\tau)&\le U,\qquad \mathbb E_h\tau<\infty,\\
\mathbb P_h(W>0)&\le\alpha,\qquad
W=\sum_{i=1}^{\tau}(x_i^2+2x_iZ_i),\qquad |x_i|\le\sqrt b.
\end{aligned}
\tag{21.1}
$$

The superscript $=$ imposes both actual chance equalities and retains both exposure inequalities. Every later negative work contribution and signed cancellation is included. The unknown arm remains fixed with equal prior, and each purchased run has a fresh preparation under that arm. Both arms execute the impulse before their boundary rule. Arm $0$ resets the shifted momentum, arm $1$ continues it, and reset energy stays outside the impulse-work account.

Purchases precede fresh runs. A purchased run's action may use its actual first wrapped window. Stopping follows completed runs and allows $\tau=0$. The decoder sees the wrapped positions, seed and acquired length. Momentum, lifted trajectories and realized work remain latent. In $\mathcal I_j$, the seed prescribes the entire infinite action schedule, with adaptive acquisition and decoding. No deterministic run cap or exponential stopping-moment condition is added.

Write $A=A_j$, $w=A^2$, $e_j(s)=R_j(s)-f_{c,j}(s)$,
$\ell_j(s)=H^{-1}(c_js/2)$ and $\lambda_j(s)$ as in (20.3). Throughout this section, uniformity in exposure means uniformity on an arbitrary fixed compact interval $I\subset(0,\infty)$, enlarged slightly when secants are taken.

**Theorem 21.1 (Uniform correction and common likelihood-scale coefficient).** There is an explicit smooth function $E:(0,\infty)\to\mathbb R$, given in (21.33), such that

$$
\sup_{s\in I}\left|\frac{R_j(s)-f_{c,j}(s)}{A_j^2}-E(s)\right|
\longrightarrow0.
\tag{21.2}
$$

For every fixed $U>0$, $k>0$ and positive sequence $\alpha_j/A_j\to k$, let $u_j=u_j(U,\alpha_j)$ solve (20.4). Then

$$
\begin{aligned}
\frac{e_j(U)-e_j(u_j)}{\alpha_j^2}&\longrightarrow0,\\
R_j(U)-\mathcal V_j(U,\alpha_j)
&=\alpha_jC_j(U)-\alpha_j^2D_j(U)+o(\alpha_j^2),
\end{aligned}
\tag{21.3}
$$

simultaneously for all four physical classes. Here $C_j$ is exactly (20.3) and
$D_j(U)=\tfrac12 f_{c,j}''(U)[U-v_j(U)]^2$ is exactly (18.31).

The proof uses the exact passive duality (18.7), (19.10), the ideal two-mean map (18.10), its Jacobian (19.7), the value and every-price estimates (19.1), the boundary-valid verification (20.9), the endpoint system (20.11)–(20.13), and the physical envelope (20.38). We establish the additional renewal and optimizer facts below.

### 21.2. Exact passive kernel and a continuous score component

Use $L,L',\Delta,g,\mu,\kappa,K_j$ from (18.1). Label an integer frequency $(m,n)$ by
$z=(-L)^j(n-mL)=a+bL^{-1}$, with $a,b\in\mathbb Z$. Multiplication by this algebraic unit and the integral basis change to $(1,L^{-1})$ are unimodular. Consequently the frequencies corresponding to $(a,b)=(1,0),(0,1)$ form an integer unimodular basis of the measured two-torus. Their phase coordinates $\theta,\varphi$ preserve normalized Haar measure.

With $z'=a-bL$, direct expansion gives $q_L(z)=Lz^2+L^{-1}(z')^2=\mu(a^2+b^2)$. The covariance formula (3) of the preceding manuscript, at the exact tie $r_j=L$ in (18.1), is $(m,n)\Sigma_j(m,n)^{\mathsf T}=jq_L(z)$. Fourier transformation of its exact wrapped Gaussian (15.7) gives the complete passive densities

$$
\begin{aligned}
p_{0,j}(\theta,\varphi)
&=\sum_{a,b\in\mathbb Z}A^{a^2+b^2}e^{i(a\theta+b\varphi)},\\
p_{1,j}(\theta,\varphi)
&=\sum_{a,b\in\mathbb Z}A^{a^2+b^2}t_j(a,b)e^{i(a\theta+b\varphi)},\\
t_j(a,b)&=\exp[-gK_jm(a,b)n(a,b)].
\end{aligned}
\tag{21.4}
$$

Indeed the reset coefficient is $\exp[-2\pi^2(m,n)\Sigma_j(m,n)^{\mathsf T}]$, and the covariance addition $K_jJ$ contributes exactly $\exp[-gK_jmn]$. Passive action is zero. The independent Haar initial position has a common law and adds no likelihood.

For completeness, conjugation gives $z'=a-bL$ and

$$
m=\frac{L^jz'-(-L)^{-j}z}{\Delta},
\qquad
n=\frac{L^{j+1}z'-L'(-L)^{-j}z}{\Delta}.
\tag{21.5}
$$

Put $E_j=L^{-2j}$ and $\sigma_j=(-1)^j$. Direct multiplication yields, for every row and frequency,

$$
gK_jmn=\log2\left[(z')^2-\frac2L\sigma_jE_jzz'
-\frac{E_j^2}{L^2}z^2\right].
\tag{21.6}
$$

In particular $t_j(a,b)\le \exp[C(a^2+b^2)]$ uniformly in $j$. If the row in $t_j$ is held fixed, (21.4) is analytic in $A$ in a common neighborhood of zero, with uniformly convergent fixed-order phase derivatives. The densities stay uniformly close to one there. These facts justify the uniform Taylor remainders used below.

Define the four exact attenuation factors
$\mathsf u_j=t_j(1,0)$, $\mathsf v_j=t_j(0,1)$,
$\mathsf r_j=t_j(1,1)$ and $\mathsf t_j=t_j(1,-1)$. Their limits are

$$
u=\frac12,\qquad v=2^{-L^2},\qquad r=\frac14,\qquad
t=2^{-(6+4\sqrt2)}.
\tag{21.7}
$$

The letters $u,v,r,t$ in the Fourier calculations denote these attenuation limits. The exposure allocation remains $u_j(U,\alpha)$ and $v_j(s)$.

Let $C_\theta=e^{i\theta}+e^{-i\theta}$ and $C_\varphi=e^{i\varphi}+e^{-i\varphi}$. For arbitrary attenuation symbols define
$P=C_\theta+C_\varphi$, $Q=C_\theta C_\varphi$,
$T=uC_\theta+vC_\varphi$ and
$V=r(e^{i(\theta+\varphi)}+e^{-i(\theta+\varphi)})
+t(e^{i(\theta-\varphi)}+e^{-i(\theta-\varphi)})$.
Subscripts $j$ on $T,V$ mean insertion of the exact row factors. The absence of a squared-length-three shell gives

$$
\begin{aligned}
p_{0,j}&=1+AP+A^2Q+O(A^4),\\
p_{1,j}&=1+AT_j+A^2V_j+O(A^4),\\
X_j/A&\longrightarrow
Z=2(u-1)\cos\theta+2(v-1)\cos\varphi,\\
c:=\mathbb E Z^2&=2[(1-u)^2+(1-v)^2]=\lim_jc_j.
\end{aligned}
\tag{21.8}
$$

The convergence of $X_j/A$, where $X_j=\log(p_{1,j}/p_{0,j})$, holds in every fixed $C^q$ norm. Under either arm the phase density converges uniformly to one. Thus $X_j/A$ under arm $1$ and $-X_j/A$ under arm $0$ converge in law to the symmetric, centered, continuous nondegenerate law $\nu$ of $Z$. Since $|Z|\le3-2v<3$, eventually $|X_j/A|\le4$.

There are fixed $d>0$ and $j_0$ such that each of these two scaled increment laws dominates $d\,dy$ on $[3/4,1]$. To verify this directly, at $\varphi=2\pi/3$ the score is $-\cos\theta+1-v$. On $\theta\in[\pi/3,2\pi/3]$ its derivative lies between $\sqrt3/2$ and $1$, and its endpoint values straddle $[3/4,1]$ with a fixed margin. This persists on a small fixed interval of $\varphi$. The $C^1$ convergence and $p_{h,j}\ge1/2$ give a uniform lower density after changing the $\theta$ variable. Translation by $(\pi,\pi)$ gives the same conclusion for the negative score. Decrease $d$ so that $d\le1$.

### 21.3. Fourth-order relative entropies with both arms retained

Let $\operatorname{CT}$ mean the constant Fourier coefficient, or equivalently normalized Haar integration. Set $D=T-P$ and $B=V-Q$. Define

$$
\begin{aligned}
\beta_0(u,v,r,t)=\operatorname{CT}\bigl[
&B^2/2-PDB+(P^2-Q)D^2/2-D^2B\\
&+(2/3)PD^3+D^4/4\bigr],\\
\beta_1(u,v,r,t)
&=\beta_0\text{ with }(P,Q)\text{ and }(T,V)\text{ interchanged}.
\end{aligned}
\tag{21.9}
$$

The resulting exact polynomials are

$$
\begin{aligned}
2\beta_0={}&2r^2-8ruv+4ru+4rv-4r
+2t^2-8tuv+4tu+4tv-4t\\
&+3u^4-4u^3+12u^2v^2-8u^2v-8uv^2+8uv
+3v^4-4v^3+2,\\
2\beta_1={}&2r^2-4ruv+2t^2-4tuv
+u^4+4u^2v^2-4u+v^4-4v+6.
\end{aligned}
\tag{21.10}
$$

Let $\beta_{h,j}$ insert the exact row factors, and let $\beta_h$ insert (21.7). With $D_{0,j}=-\mathbb E_0X_j$ and $D_{1,j}=\mathbb E_1X_j$,

$$
D_{h,j}=\frac{c_jA^2}{2}+\beta_{h,j}A^4+O(A^6),
\qquad \beta_{h,j}\longrightarrow\beta_h.
\tag{21.11}
$$

Here and below these one-run expectations use the original physical arms. To prove the expansion, write
$\delta=p_{1,j}-p_{0,j}=AD+A^2B+O(A^4)$ with exact row factors. Since $\int\delta=0$,

$$
D_{0,j}=\int\left[
\frac{\delta^2}{2p_{0,j}}-\frac{\delta^3}{3p_{0,j}^2}
+\frac{\delta^4}{4p_{0,j}^3}+\cdots\right].
$$

Expanding the denominators through the required orders gives (21.9). The quadratic coefficient is $\operatorname{CT}(D^2)/2=c_j/2$. The fourth shell has zero mean and makes no contribution at order four. Swapping the two densities proves the arm-$1$ formula. Finally the simultaneous translation $(\theta,\varphi)\mapsto(\theta+\pi,\varphi+\pi)$ replaces $A$ by $-A$, because $a^2+b^2$ and $a+b$ have the same parity. Each integrated relative entropy is therefore even analytic in $A$. The common analytic radius following (21.6) gives the uniform $O(A^6)$ remainder.

The arm asymmetry is nonzero. At $u=1/2$, $r=1/4$,

$$
\begin{aligned}
\beta_1-\beta_0
&=t(1-v)-v^4+2v^3+v^2-\frac{13}4v+\frac{23}{16}\\
&>\frac{23}{16}-\frac{13}{128}-2^{-20}>\frac43,
\end{aligned}
\tag{21.12}
$$

using $0<v<1/32$ and $t>0$. The exact diagonal attenuations $r,t$ both enter (21.10).

### 21.4. Uniform renewal and the exact centered excess variance

Let $H_j^+$ be the first strict ascending ladder height of the walk with increments $X_j/A$ under arm $1$. Let $H_j^-$ be the corresponding height for increments $-X_j/A$ under arm $0$. Their positive drifts follow from (21.11), so both ladder epochs are almost surely finite. Each height belongs to $(0,4]$, and each height law dominates $d\,dy$ on $[3/4,1]$, by the event that the first increment is in that interval.

Let $H$ be the first strict ascending ladder height for the centered increment law $\nu$. Its epoch is also almost surely finite. Indeed the iid CLT gives $\mathbb P(S_n>M)\to1/2$ for each fixed $M$. Thus $\mathbb P(\sup_nS_n=\infty)\ge1/2$, and this event has probability one by the tail zero-one law. Apply the same argument to $-S_n$. Each nonempty partial sum has a continuous law.

For a fixed epoch cutoff $N$, finite-dimensional increment convergence therefore gives convergence of the ladder-height law restricted to epochs at most $N$. The limiting epoch is finite almost surely, so letting $N\to\infty$ proves tightness of these restricted laws and then

$$
H_j^+\Rightarrow H,\qquad H_j^-\Rightarrow H,\qquad
\mathbb E(H_j^\pm)^q\longrightarrow\mathbb EH^q
\quad(q>0).
\tag{21.13}
$$

The moment conclusion uses the height bound $4$. It requires no bound on the ladder-epoch means.

Here is a uniform renewal estimate for all height distributions $F$ supported in $(0,4]$ and dominating $d\,dy$ on $[3/4,1]$. In the level variable, the residual life $R_x$ decreases at unit speed and resets to an independent height upon reaching zero. Consider its transition over $30$ level units, starting at residual $z\in[0,4]$. For final residual $y\in J=[3/16,3/8]$, restrict the final height $h$ to $[3/4,1]$ and the intervening $32$ heights to that same interval. Their sum must be $30-z+y-h$, which lies in $[403/16,237/8]\subset(24,32)$.

The convolution of $32$ copies of $\mathbf1_{[3/4,1]}$ is at least $1024^{-31}$ throughout this sum interval. For a prescribed sum $s$, restrict the first $31$ coordinates to within $1/2048$ of $s/32$. The last coordinate differs from $s/32$ by at most $31/2048$. Since
$s/32\in[403/512,237/256]$, all coordinates remain in $[3/4,1]$. The integration box has volume $1024^{-31}$. Their total is less than $30-z$ because $y<h$, so all these renewals precede the final crossing. Integration over the final height gives

$$
\begin{aligned}
P_{30}(z,dy)
&\ge\frac{d^{33}}{4\cdot1024^{31}}\mathbf1_J(y)\,dy
=\varepsilon\,\operatorname{Uniform}(J)(dy),\\
\varepsilon&=\frac{3d^{33}}{64\cdot1024^{31}}>0.
\end{aligned}
\tag{21.14}
$$

This is independent of $F$ and $z$. Coupling its common component every $30$ level units gives a contraction factor $1-\varepsilon$. The invariant residual law and resulting bound are

$$
\pi_F(dy)=\frac{\mathbb P_F(H>y)}{\mathbb E_FH}\,dy,
\qquad
\|\mathcal L(R_x)-\pi_F\|_{\mathrm{TV}}
\le2(1-\varepsilon)^{\lfloor x/30\rfloor}.
\tag{21.15}
$$

One construction of the invariant law chooses a length-biased renewal interval and a uniform point inside it, then attaches independent renewal intervals. Translation of the level origin preserves this stationary renewal construction and gives the displayed residual density. Its normalization follows from $\int_0^\infty\mathbb P(H>y)\,dy=\mathbb EH$. The contraction proves uniqueness and (21.15). The same density follows from renewal reward, since the integral of a test function over a height interval is $\int_0^Hg(y)\,dy$. Positivity of the mean and absence of finite-level accumulation follow from iid positive heights.

Successive strict record-height increments of a walk are iid ladder heights. Its first excess above a positive level is therefore this residual process, initially with residual distributed as its first height. Thus (21.15) applies to both physical walks. By (21.13), the first two stationary excess moments tend to

$$
\rho=\frac{\mathbb EH^2}{2\mathbb EH},
\qquad M_2=\frac{\mathbb EH^3}{3\mathbb EH},
\qquad \chi=M_2-\rho^2.
\tag{21.16}
$$

The variance $\chi$ has an exact expression. We give the factorization argument to fix its normalization. Write $\phi_Z(t)=\mathbb Ee^{itZ}$. For $0<z<1$, every finite path has a unique global minimum almost surely, because every nonempty consecutive sum is continuous. Split at that minimum and reverse the prefix. The prefix is then a strictly negative meander, and the suffix is a strictly positive meander, meaning that every noninitial partial sum has the indicated sign. Independence and summation over their lengths factor the discounted Green transform.

Reversal of a positive meander makes its terminal point a strict ascending record. Hence its Green measure is the renewal measure of strict ascending ladder time-height pairs. The negative side has the corresponding description. With ladder epochs $T_\pm$ and positive height magnitudes $H_\pm$, put
$F_\pm(z,t)=\mathbb E[z^{T_\pm}e^{\pm itH_\pm}]$. The factorization reads

$$
\frac1{1-z\phi_Z(t)}
=\frac1{[1-F_+(z,t)][1-F_-(z,t)]}.
\tag{21.17}
$$

All sums are absolutely convergent for $z<1$. Invert this identity and let $z\uparrow1$. Almost-sure finiteness of the ladder epochs justifies bounded convergence. Symmetry gives $H_+\stackrel d=H_-\stackrel d=H$. With $h(t)=\mathbb Ee^{itH}$, $h_q=\mathbb EH^q$ and $m_4=\mathbb EZ^4$, comparison of the second and fourth coefficients gives

$$
\begin{aligned}
1-\phi_Z(t)&=[1-h(t)][1-h(-t)],\\
h_1^2&=c/2,\qquad
h_1h_3/3-h_2^2/4=m_4/24.
\end{aligned}
\tag{21.18}
$$

All these moments exist because heights and increments are bounded. Dividing the second coefficient identity into the fourth yields

$$
\begin{aligned}
\chi
&=\frac{h_3}{3h_1}-\frac{h_2^2}{4h_1^2}
=\frac{m_4}{12c}\\
&=\frac{1/16+(1-v)^4+(1-v)^2}{1+4(1-v)^2},
\qquad v=2^{-L^2}.
\end{aligned}
\tag{21.19}
$$

Indeed independent Haar cosines give
$m_4=6[(u-1)^4+(v-1)^4]+24(u-1)^2(v-1)^2$.
The exact value is approximately $0.40306054994$. The stationary law has a nontrivial density, so $\chi>0$.

### 21.5. The exact two-cap optimizer is an attained likelihood exit

We next prove that the renewal estimate applies to the passive value itself. Fix an exposure compact interval and a sufficiently large row. For positive prices $\mu=(\mu_0,\mu_1)$ in a fixed small neighborhood of the symmetric prices $(\lambda_j(s)/2,\lambda_j(s)/2)$, put
$k_\mu(p)=2[(1-p)\mu_0+p\mu_1]$. These functions have fixed positive lower and upper bounds. Let $T$ denote the exact passive posterior transition operator and $V_\mu$ the passive Lagrange value at prior $p$. Its Bellman equation is

$$
V_\mu(p)=\min\{g_0(p),wk_\mu(p)+TV_\mu(p)\},
\qquad 0\le V_\mu\le g_0.
\tag{21.20}
$$

To justify both the equation and attainment, start with terminal value $g_0$ and iterate the finite-horizon recursion downward. The bounded limit obeys (21.20) by bounded convergence. Up to the first time this limit equals $g_0$, its Bellman equality gives
$wk_{\min}\mathbb E_p(\tau\wedge n)\le V_\mu(p)$.
For every interior prior the resulting exit time has finite mean under the mixture and separately under both arms. Passing to its stop in the bounded value term proves that it attains the limit. Conversely, summing the Bellman inequality through any admissible rule truncated at $n$ and then passing to its finite-armwise-mean stop bounds its objective below by the limit. Thus the limit is $V_\mu$.

A fixed policy's prior objective is affine, so $V_\mu$ is concave. On the left half of the prior interval, $p-V_\mu(p)$ is nonnegative convex and zero at $0$, and on the right the same holds for $1-p-V_\mu(p)$ with zero at $1$. If $g_0(p)<wk_{\min}$, immediate stopping is strictly preferable to a purchase. The midpoint is in continuation for these prices and large rows by the comparison below. Consequently continuation is one interval $(l_\mu,r_\mu)$ containing $1/2$, and its first exit attains $V_\mu$.

We need the uniform comparison (20.15) on the whole stated price neighborhood. This extension follows from its proof: the smooth endpoint construction (20.11)–(20.13) holds throughout that neighborhood. Summing (20.9) with $x=0$ gives the lower bound for near-minimizers, whose mixture scaled means are bounded by $1/k_{\min}$. For the upper bound, the physical exit at the comparison endpoints has $\mathbb E_h\tau=O(1/w)$ separately under each arm by truncated signed Wald summation using (21.11). The smooth continuation extension satisfies (20.16), and its terminal smooth-fit error is $O(A^2)$. All constants use only the same compact positive price and endpoint bounds. Therefore, with $\phi^\mu=\phi_{c_j}^\mu$,

$$
\sup_{p\in[0,1]}|V_\mu(p)-\phi^\mu(p)|\le Kw.
\tag{21.21}
$$

Both exact boundaries are within $KA$ of their comparison boundaries. If an exact boundary lies inside comparison continuation, strict curvature and smooth fit give a lower bound proportional to its squared distance for $g_0-\phi^\mu$ there. Equation (21.21) bounds that distance by $KA$.

For the other direction, suppose a left overhang $(l_\mu,l_\phi)$ has length $\delta>0$. On it set $d(p)=p-V_\mu(p)$. There $0\le d\le Kw$ and the Bellman equality and posterior martingality give
$\mathbb E[d(p')-d(p)]=wk_\mu(p)$.
Start at its midpoint and stop on exit from this overhang. At an exit below $l_\mu$, $d=0$. An exit above $l_\phi$ overshoots by at most $KA$, so smooth fit and (21.21) give $d\le K'w$. The entire one-step neighborhood stays below $1/2$. The same bound holds before exit. Summing through truncated exits gives $\mathbb E\tau_{\mathrm{overhang}}\le K'/k_{\min}$. Every path needs at least $\delta/(2KA)$ steps to leave from the midpoint. Thus $\delta\le K''A$. Apply the same argument on the right to $d(p)=1-p-V_\mu(p)$.

Now choose any supporting prices at $(s,s)$. By (19.1) they are interior positive prices and differ from the symmetric ones by $O(A)$. Smooth dependence in (20.11) and the boundary localization just proved give

$$
a_\mu=-\operatorname{logit}(l_\mu)=\ell_j(s)+O(A),
\qquad
b_\mu=\operatorname{logit}(r_\mu)=\ell_j(s)+O(A).
\tag{21.22}
$$

The constants are uniform in $s$ and in every choice of supporting prices.

It remains to show that the attained priced exit meets both exact exposure caps. This requires a price differentiability argument. First, stopping is strict inside either stopping interval. On the left set
$G_\mu(p)=p-wk_\mu(p)-TV_\mu(p)$.
The Bayesian expectation of a concave posterior value is concave in the prior, as follows by integrating its concave perspective against the two arm densities. Thus $G_\mu$ is convex. It is nonpositive on $[0,l_\mu]$, and $G_\mu(0)=-2\mu_0w<0$. Its chord to $l_\mu$ proves $G_\mu(p)<0$ for $p<l_\mu$. The right side follows from $1-p$ and $\mu_1$.

Near-minimizers at positive prices have uniformly bounded mixture scaled means, so comparison of their affine price objectives makes $V_\mu$ locally uniformly Lipschitz in $\mu$. The same continuity holds for $G_\mu$. Strict stopping outside and strict continuation inside imply continuity of $l_\mu,r_\mu$ in $\mu$.

For the fixed row, $X_j$ is a nonconstant real analytic function of the two phase coordinates with positive analytic density. Its level sets have Haar measure zero. Each nontrivial partial sum is therefore atomless. As prices converge, their exit times from prior $1/2$ converge pathwise. All nearby intervals are contained in a fixed larger bounded likelihood interval. Its exit has finite mean separately under both arms: the stopped signed likelihood is bounded above by its fixed outer level plus $4A$, and truncated Wald summation with signed drift $D_{h,j}>0$ bounds its mean. This integrable outer exit dominates all the nearby exit times. Their exact scaled means $m_h(\mu)$ are consequently continuous in $\mu$.

Set $J(\mu)=V_\mu(1/2)$. Comparing the attained optimal exits at two nearby prices gives

$$
(\mu'-\mu)\cdot m(\mu')
\le J(\mu')-J(\mu)
\le(\mu'-\mu)\cdot m(\mu).
\tag{21.23}
$$

Continuity of $m$ proves $\nabla J(\mu)=m(\mu)$. At supporting prices, exact duality (19.10) gives
$J(\mu)=R_j(s)+s(\mu_0+\mu_1)$.
For every positive $\mu'$, a feasible minimizing sequence at the two caps $(s,s)$ gives
$J(\mu')\le R_j(s)+s(\mu'_0+\mu'_1)$.
The difference has an interior maximum at $\mu$, so

$$
m_0(\mu)=m_1(\mu)=s,\qquad r(\mu)=R_j(s).
\tag{21.24}
$$

This proves attainment in the original passive two-cap class. Equal means have been derived for its optimal exit.

### 21.6. Two-boundary renewal and calibrated localization

Consider a passive likelihood exit from $(-a,b)$ with thresholds in fixed compact positive intervals. On upper exit put $Y_+=(\Lambda_\tau-b)/A$, and on lower exit put $Y_-=(-\Lambda_\tau-a)/A$. These excesses lie in $[0,4]$.

Under arm $1$, first ignore the lower boundary and cross $b/A$. By (21.15), the unrestricted excess expectation of any bounded test function $g$ equals $\pi_j^+(g)+O(\|g\|_\infty e^{-\gamma b/A})$, where $\pi_j^+=\pi_{\mathcal L(H_j^+)}$. On a lower exit, the auxiliary unrestricted walk continues with fresh increments from $-a-AY_-$, at distance $(a+b)/A+Y_-$ in level units from the upper boundary. The actual experiment stops at the lower exit. By the strong Markov property the auxiliary excess expectation on this event is its probability times $\pi_j^+(g)$, up to the same uniform exponential error. Subtracting this contribution gives

$$
\begin{aligned}
\mathbb E_1[g(Y_+)\mathbf1_{\mathrm{upper}}]
&=\mathbb P_1(\mathrm{upper})\pi_j^+(g)
+O(\|g\|_\infty e^{-\gamma_*/A}),\\
\mathbb E_0[g(Y_-)\mathbf1_{\mathrm{lower}}]
&=\mathbb P_0(\mathrm{lower})\pi_j^-(g)
+O(\|g\|_\infty e^{-\gamma_*/A}).
\end{aligned}
\tag{21.25}
$$

The second identity uses $-\Lambda$ under arm $0$. The constants are uniform on the threshold compact set.

The exact stopped-transcript identity (13.12) transfers each side to the other arm. For example
$\mathbb E_0[g(Y_+)\mathbf1_{\mathrm{upper}}]
=e^{-b}\mathbb E_1[g(Y_+)e^{-AY_+}\mathbf1_{\mathrm{upper}}]$.
The tilting factor is $1+O(A)$. The two reciprocal normalizations, or (18.10) with bounded overshoot, bound all four exit probabilities away from zero on this compact set. Equations (21.13), (21.15) therefore imply, under either arm and conditional on either side,

$$
\mathbb E_h[Y_{\mathrm{side}}\mid\mathrm{side}]=\rho+o(1),
\qquad
\mathbb E_h[Y_{\mathrm{side}}^2\mid\mathrm{side}]=M_2+o(1),
\tag{21.26}
$$

uniformly in the two thresholds. The finite-row excess laws under the two arms may differ.

Apply this result to the exact optimizer of (21.24). By (21.22) its thresholds lie in the required compact set. The mean terminal likelihood on each side has its signed boundary shifted outward by $\rho A+o(A)$. Bounded excesses also give conditional exponential moments $1\pm\rho A+o(A)$. Insert these in the two reciprocal likelihood normalizations. With $M_{c_j}$ denoting exactly the ideal vector in (18.10), signed Wald summation gives

$$
(m_0,m_1)=M_{c_j}(a+\rho A,b+\rho A)+o(A).
\tag{21.27}
$$

To see the normalization explicitly, put $\bar a=a+\rho A$, $\bar b=b+\rho A$. The arm-$0$ upper-exit probability is
$(e^{\bar a}-1)/(e^{\bar a+\bar b}-1)+o(A)$, and the arm-$1$ lower-exit probability is
$(e^{\bar b}-1)/(e^{\bar a+\bar b}-1)+o(A)$.
Under arm $0$,
$-\mathbb E_0\Lambda_\tau=\bar a-(\bar a+\bar b)\mathbb P_0(\mathrm{upper})+o(A)$.
The arm-$1$ identity is analogous. Division by $D_{h,j}/w=c_j/2+O(A^2)$ proves (21.27).

Both exact means are $s$. At $(\ell_j(s),\ell_j(s))$, the Jacobian (19.7) has eigenvalues
$2H'(\ell_j(s))/c_j$ and
$2[1-\ell_j(s)/\sinh\ell_j(s)]/c_j$.
They are bounded away from zero uniformly in $s$. The $O(A)$ localization (21.22) selects this local inverse. Applying it to (21.27) proves

$$
a=\ell_j(s)-\rho A+o(A),
\qquad b=\ell_j(s)-\rho A+o(A),
\tag{21.28}
$$

uniformly in exposure and supporting price. The same first boundary correction follows for both arms from their two exact means.

On either exit side, (21.28) gives
$(|\Lambda_\tau|-\ell_j(s))/A=Y_{\mathrm{side}}-\rho+o(1)$.
Together with (21.26) this yields

$$
\sup_{s\in I}\left|
\frac{\mathbb E_{\mathrm{mix}}(|\Lambda_\tau|-\ell_j(s))^2}{A^2}
-\chi\right|\longrightarrow0.
\tag{21.29}
$$

All scaled deviations here are uniformly bounded. Exact two-mean calibration has centered the excess and produces the variance in (21.19).

### 21.7. Uniform value correction

Fix $s$ and abbreviate $\ell=\ell_j(s)$, $\lambda=\lambda_j(s)$. Use the scalar function from (19.5),
$B_{j,s}(x)=q_0(x)+(2\lambda/c_j)H(x)$, with minimum
$J_{j,s}=f_{c,j}(s)+\lambda s$ at $x=\ell$. Holding this reference price fixed when differentiating,

$$
B_{j,s}'(\ell)=0,\qquad
B_{j,s}''(\ell)
=\frac{H'(\ell)(1+\cosh\ell)}
{2(\ell+\sinh\ell)^2}>0.
\tag{21.30}
$$

The derivative identity follows by differentiating
$-q_0'(x)/H'(x)=1/[2(x+\sinh x)]$ and then evaluating at $\ell$.

For the exact optimizer with both means equal to $s$, (19.5) is exactly

$$
e_j(s)=
\mathbb E_{\mathrm{mix}}[B_{j,s}(|\Lambda_\tau|)-J_{j,s}]
+\lambda s\left[1-\frac{D_{0,j}+D_{1,j}}{c_jw}\right].
\tag{21.31}
$$

Taylor expansion at $\ell$, uniform pathwise $O(A)$ localization and (21.29) evaluate the first term as
$\tfrac12 A^2B_{j,s}''(\ell)\chi+o(A^2)$.
The third-order Taylor remainder is uniformly $O(A^3)$. Equation (21.11) evaluates the second term. Thus

$$
\frac{e_j(s)}{A^2}
=
\frac{H'(\ell_j(s))(1+\cosh\ell_j(s))}
{4(\ell_j(s)+\sinh\ell_j(s))^2}\chi
-\frac{\lambda_j(s)s}{c_j}(\beta_{0,j}+\beta_{1,j})
+o(1),
\tag{21.32}
$$

uniformly for $s\in I$. This intermediate formula retains the exact row rate and both quartic arm coefficients.

Let $\ell(s)=H^{-1}(cs/2)$ and $\lambda(s)=c/[4(\ell(s)+\sinh\ell(s))]$, where $c=2[1/4+(1-2^{-L^2})^2]$. Define

$$
E(s)=
\frac{H'(\ell(s))(1+\cosh\ell(s))}
{4(\ell(s)+\sinh\ell(s))^2}\chi
-\frac{\lambda(s)s}{c}(\beta_0+\beta_1).
\tag{21.33}
$$

All constants have the exact definitions (21.7), (21.10), (21.19). This is smooth on $(0,\infty)$. Since $c_j\to c$ and $\beta_{h,j}\to\beta_h$, (21.32) proves (21.2). No comparison between the rate of $c_j\to c$ and $A_j$ has been used.

For completeness the expansion also improves the actual passive slopes. On a slightly larger interval write
$R_j=f_{c,j}+A^2E+A^2\epsilon_j$ and let
$\eta_j=\sup|\epsilon_j|\to0$.
For $h_j=A(A+\sqrt{\eta_j})$, convexity bounds every scalar subgradient by the two secants of length $h_j$. The smooth function $f_{c,j}+A^2E$ has uniformly bounded second derivative, so
$|g-f_{c,j}'(s)-A^2E'(s)|
\le Kh_j+2\eta_jA^2/h_j=o(A)$.
Local absolute continuity of the finite convex value gives

$$
\sup_{\substack{s\in I\\g\in\partial R_j(s)}}
|g-f_{c,j}'(s)|=o(A_j),
\qquad
|e_j(t)-e_j(s)|\le o(A_j)|t-s|
\quad(s,t\in I).
\tag{21.34}
$$

The little-o bounds are uniform. They have no specified quantitative rate.

### 21.8. The common passive secant and all four physical classes

Equation (20.4) gives $u_j-U=O_U(\alpha_j)$, hence $u_j\to U$. Take a fixed positive compact interval containing these exposures. Equation (21.2) and continuity of $E$ give

$$
\frac{e_j(U)-e_j(u_j)}{A_j^2}
=E(U)-E(u_j)+o(1)\longrightarrow0.
\tag{21.35}
$$

Since $\alpha_j^2/A_j^2\to k^2>0$, this proves the first assertion in (21.3). The slope estimate (21.34) supplies a second proof using $|u_j-U|=O(\alpha_j)$.

The exact physical envelope (20.38) now applies unchanged to each of the four classes. Its remainder satisfies
$\alpha_j^3+\alpha_jA_j^2[1+\log(1/A_j)]=o(\alpha_j^2)$.
Inserting (21.35) in that equation proves the second assertion of (21.3), and in particular

$$
\frac{R_j(U)-\mathcal V_j(U,\alpha_j)-\alpha_jC_j(U)}
{\alpha_j^2}
=-D_j(U)+o(1)\longrightarrow-D(U),
\tag{21.36}
$$

where $D(U)$ replaces $c_j,d_j$ by their limits in (18.31).

This application retains the causal physical converse (20.24) and the seven-branch construction (20.25)–(20.33). The four fast exits are calibrated under the two original arms. The two passive-prefix single-kick correction branches use the exact physical chance vectors (20.29). Their common nonnegative seed weights solve (20.31) exactly, and (20.32) enforces each separate mean inequality. The seventh branch is passive. Thus the matching construction belongs to $\mathcal I_j^{=}$, with both actual probabilities $\mathbb P_h(W>0)=\alpha_j$. The class inclusions and the converse establish the same expansion in $\mathcal F_j,\mathcal I_j,\mathcal F_j^{=}$ as well. Every branch has finite mean under each arm and uses the original observations.

The linear centering in (21.36) remains $\alpha_jC_j(U)$. By (18.35)–(18.37), replacement by $\alpha_jC(U)$ carries the separate error $O_U(\alpha_jL^{-2j})$. Its existing bound does not yield $o(\alpha_j^2)$ at this scale. A limiting linear coefficient requires the additional comparison stated there. The coefficient $D_j(U)$ may vanish at a degeneracy $U=v_j(U)$.

### 21.9. Provenance, audit and remaining boundary

This is a repo-derived analytic continuation of the pinned §§18–20. The exact wrapped likelihood and stopped-transcript change of measure are (15.7) and (13.11)–(13.12) of the [preceding manuscript read at the same Theory revision](https://github.com/the-omega-institute/trureturing-source-theories/blob/4856f0c93b931641177010912fe0220803a16759/docs/develop/theory/ROTOR_JOINT_RARE_SIGNED_WORK_FEEDBACK.md). The inherited optimization and physical envelope inputs were identified after Theorem 21.1. The new work is the explicit score-law minorization, uniform renewal estimate, path-minimum evaluation of $\chi$, fourth-order arm coefficients, attained two-cap passive exit, calibrated boundary shift and uniform correction.

The local research source is pell-passive-secant/proof.txt with replay-output.txt and its exact-algebra replay.py. The independent audit read the Theory sources at the fixed revision named above and reproduced the replay successfully. Its exact checks cover both KL expansions and the arm swap, the rational renewal box, score fourth moment, factorization coefficients and scalar curvature identity. The finite-row quadratic-field checks through row $12$ supplement the all-row algebra (21.5)–(21.6). Decimal evaluations provide consistency evidence. The analytic proofs above establish the renewal law and physical optimizer.

The audit makes explicit the extension of the priced comparison to a whole positive price neighborhood, localization on both sides of each comparison boundary, strict stopping, continuous price-dependent exits and differentiability needed to attain both caps. It also retains the distinct diagonal attenuation factors and both quartic entropy coefficients. These steps complete the arguments required for (21.2)–(21.3). No unresolved gap in those analytic claims is identified by this audit.

The source checkpoint reports nearby generic Lean stopping and drift results, together with Pell arithmetic and divergence identities. This append makes no new Lean/kernel, frozen-declaration or official-acceptance claim. A separate GPT Pro review checked the auxiliary unrestricted-walk comparison, the positive-price exact two-cap calibration, and the compact-exposure Taylor and secant estimates.

The inner feedback window $\alpha=O(A_j^2\log(1/A_j))$, sharpness of the logarithm and positive feedback lower bounds remain open. Equation (21.35) alone gives a vanishing $A_j^2$-normalized secant for coalescing exposures. An $\alpha_j^2$ normalization at $\alpha_j=o(A_j)$ requires further control. The present theorem resolves the common quadratic value at $\alpha_j\sim kA_j$ with exact finite-row centering and all physical constraints.

## 追加锚（本行以下为增补区）

## 22. Exact renewal calibration, passive derivatives and the common cubic coefficient

This section continues §§19–21 at Theory revision `877b20837965dd2edb045f4fc2e008fae88ac0ea`. Their physical experiment, original-arm constraints and source attributions are retained. The relevant inherited feedback bound is (20.5)–(20.6), of order $\alpha A_j^2[1+\log(1/A_j)]$; the earlier $\alpha\sqrt{A_j}$ bound is already superseded.

### 22.1. Scope and exact passive statement

Use exactly the parameters, both finite-row harmonics and common physical charge $q=x^2$ of (20.1). Put $A=A_j$, $w=A^2$, $L_A=1+\log(1/A)$, $c=c_j$ and $d=d_j$. All $f_{c,j},f_{d,j},\ell_j,\lambda_j,v_j,C_j,u_j,B_j$ retain (20.3)–(20.4); $R_j(s)=R_j(s,s)$ is the exact passive two-cap value. For each original arm $h=0,1$, admissibility means

$$
\mathbb E_h(w\tau)\le U,\qquad \mathbb E_h\tau<\infty,\qquad
\mathbb P_h(W>0)\le\alpha,\qquad
W=\sum_{i\le\tau}(x_i^2+2x_iZ_i),\qquad |x_i|\le\sqrt b.
\tag{22.1}
$$

A superscript $=$ imposes both actual chance equalities, retaining both mean inequalities. Purchases precede fresh runs; kicks may use the purchased run's actual first wrapped window; stopping follows completed runs and allows $\tau=0$. Only wrapped positions, the independent seed and acquired length are observed. The arm is fixed, momentum and work remain latent, every later signed cancellation is included, and reset energy stays outside the impulse account. In $\mathcal I_j$ the seed prescribes the whole infinite action schedule; acquisition and decoding remain adaptive. No deterministic cap or exponential stopping moment is imposed.

Let $\pi_j^+$ be the stationary excess law of the walk $X_j/A$ under arm $1$, and $\pi_j^-$ that of $-X_j/A$ under arm $0$, as constructed in (21.13)–(21.15). Set $\chi_{\pm,j}=\operatorname{Var}_{\pi_j^\pm}Y$. Retain the distinct exact-row coefficients $\beta_{h,j}$ of (21.9)–(21.11), including both diagonal attenuations, and define

$$
\mathcal E_j(s)=\frac{\lambda_j(s)}{2c_j}(\chi_{+,j}+\chi_{-,j})
-\frac{\lambda_j(s)s}{c_j}(\beta_{0,j}+\beta_{1,j}).
\tag{22.2}
$$

**Theorem 22.1 (Every-price calibration and passive derivative correction).** For every compact interval $I\subset(0,\infty)$, there are $j_I,K_I$ such that, for every $j\ge j_I$, $s,t\in I$, every $(-\mu_0,-\mu_1)\in\partial R_j(s,s)$ and every scalar $g\in\partial R_j(s)$,

$$
\begin{aligned}
\max_{h=0,1}|2\mu_h-\lambda_j(s)|&\le K_I A^2,\\
|R_j(s)-f_{c,j}(s)-w\mathcal E_j(s)|&\le K_I A^3,\\
|g-f_{c,j}'(s)-w\mathcal E_j'(s)|&\le K_I A^3,\\
|e_j(t)-e_j(s)-w[\mathcal E_j(t)-\mathcal E_j(s)]|
&\le K_I A^3|t-s|,\qquad e_j=R_j-f_{c,j}.
\end{aligned}
\tag{22.3}
$$

In particular $|g-f_{c,j}'(s)|\le K_I A^2$ and $|e_j(t)-e_j(s)|\le K_I A^2|t-s|$, without a row-dependent lower bound on $|t-s|$. Moreover $\mathcal E_j\to E$ in every fixed compact $C^m$ norm, where $E$ is (21.33). Thus $(g-f_{c,j}')/w\to E'$ uniformly over all the displayed scalar subgradients.

### 22.2. A smooth proxy for actual physical exits

We prove Theorem 22.1 using the full exact-row excess laws. For each sign put

$$
L_\pm=\pi_j^\pm(e^{-AY}),\quad h_\pm=-\log L_\pm,\quad
m_\pm=\pi_j^\pm(Y),\quad n_\pm=\frac{\pi_j^\pm(Ye^{-AY})}{L_\pm},\quad
\delta_h=\frac{D_{h,j}}w=\frac c2+\beta_{h,j}w+O(w^2).
\tag{22.4}
$$

For an actual passive exit from $(-a,b)$ in a compact positive threshold set, write $Y_+,Y_-$ for the upper and lower scaled excesses. Equation (21.25) approximates their favorable-arm side expectations by the corresponding $\pi_j^\pm$ expectations with error $O(\|g\|_\infty\varepsilon_A)$, where $\varepsilon_A=e^{-\gamma_I/A}$. Stopped likelihood change of measure gives the exact identities

$$
\begin{aligned}
\mathbb E_0[g(Y_+);\mathrm{upper}]&=e^{-b}\mathbb E_1[g(Y_+)e^{-AY_+};\mathrm{upper}],\\
\mathbb E_1[g(Y_-);\mathrm{lower}]&=e^{-a}\mathbb E_0[g(Y_-)e^{-AY_-};\mathrm{lower}].
\end{aligned}
\tag{22.5}
$$

Define effective thresholds $\bar a=a+h_-$, $\bar b=b+h_+$, and set

$$
k_-=e^{-\bar a},\quad k_+=e^{-\bar b},\quad
l=\frac{1-k_+}{1-k_+k_-},\quad u_*=\frac{1-k_-}{1-k_+k_-},\quad
e_0=k_+u_*,\quad e_1=k_-l,\quad \bar r=\frac{e_0+e_1}2.
\tag{22.6}
$$

The two likelihood normalizations give the actual four side probabilities as these expressions plus $O(\varepsilon_A)$. Signed Wald summation and (22.5) give the smooth proxy means

$$
\begin{aligned}
\bar M_0&=\frac{(a+Am_-)l-(b+An_+)e_0}{\delta_0},\\
\bar M_1&=\frac{(b+Am_+)u_*-(a+An_-)e_1}{\delta_1}.
\end{aligned}
\tag{22.7}
$$

The actual scaled means and risk differ from $(\bar M_0,\bar M_1)$ and $\bar r$ by $O_I(\varepsilon_A)$, uniformly over all these thresholds. This uses bounded test functions on $[0,4]$, not derivatives of a physical overshoot law. Both $\delta_h$ stay bounded below.

For any probability law on $[0,4]$, with mean $m$ and variance $\chi$,

$$
-\log\mathbb Ee^{-AY}=Am-\tfrac12A^2\chi+O(A^3),\qquad
\frac{\mathbb EYe^{-AY}}{\mathbb Ee^{-AY}}=m-A\chi+O(A^2).
\tag{22.8}
$$

Consequently $Am_\pm-h_\pm=w\chi_{\pm,j}/2+O(A^3)$ and $An_\pm-h_\pm=-w\chi_{\pm,j}/2+O(A^3)$, separately for each exact law. Let $M_c$ be the ideal two-mean map (18.10), in effective thresholds. For every fixed $m$,
$\|\bar M-M_c\|_{C^m}\le K_{I,m}w$. Here all rowwise excess constants are fixed; derivatives are only in the two thresholds. This establishes the cancellation without assuming physical arm reflection or equality of the two KL drifts.

The uniformly invertible Jacobian (19.7) gives a local smooth inverse $\bar z_j$ near the diagonal exposure set. Put $\bar R_j(u_0,u_1)=\bar r(\bar z_j(u_0,u_1))$. The exact optimal exit of (21.22)–(21.24) has both means exactly $s$ and thresholds $\ell_j(s)+O(A)$. Its effective thresholds $z^*$ therefore obey

$$
z^*=\bar z_j(s,s)+O_I(\varepsilon_A),\qquad
R_j(s)=\bar R_j(s,s)+O_I(\varepsilon_A).
\tag{22.9}
$$

Take any exact supporting pair $\mu$. By exact duality, this optimal exit minimizes the priced objective. Comparison with every neighboring physical exit shows that $\bar r+\mu\cdot\bar M$ is minimized at $z^*$ up to $O_I(\varepsilon_A)$. Its second derivatives are uniformly bounded, using the inherited price-sum bound. Two-sided differences at displacement $\sqrt{\varepsilon_A}$ bound its gradient by $K_I\sqrt{\varepsilon_A}$. Inversion of $D\bar M$ yields
$\mu_h=-\partial_{u_h}\bar R_j(s,s)+O_I(\sqrt{\varepsilon_A})$ for every supporting pair. The ideal partial derivatives are $-\lambda_j(s)/2$, and the proxy differs in $C^1$ by $O(w)$, proving the first line of (22.3).

On a slightly enlarged exposure interval, (22.9) and convexity similarly trap every scalar subgradient between secants at displacement $\sqrt{\varepsilon_A}$. Hence
$g=\frac d{ds}\bar R_j(s,s)+O_I(\sqrt{\varepsilon_A})$. No differentiability of the exact value is assumed.

At effective thresholds $(\ell,\ell)$, let $q_*=q_0(\ell)$. The order-$w$ corrections to the ideal means are

$$
B_0=\frac{(1-q_*)\chi_{-,j}+q_*\chi_{+,j}-2s\beta_{0,j}}c,\qquad
B_1=\frac{(1-q_*)\chi_{+,j}+q_*\chi_{-,j}-2s\beta_{1,j}}c.
\tag{22.10}
$$

The ideal risk differential is $d\bar r=-(\lambda_j/2)(dM_{c,0}+dM_{c,1})$. Restoring both means to $s$ therefore changes risk by $w\lambda_j(B_0+B_1)/2=w\mathcal E_j(s)$. The remainder is $O_{C^m}(A^3)$ in effective thresholds and, by smooth inversion, in exposure. Equations (22.9) and the subgradient comparison prove the value and derivative lines of (22.3); exponential errors are smaller than every fixed power of $A$. Local absolute continuity of the finite convex value proves the last line by integration, even for arbitrarily small displacements.

Finally (21.13)–(21.16) give $\chi_{+,j},\chi_{-,j}\to\chi$, and $\beta_{h,j}\to\beta_h$. Since $H'(\ell)(1+\cosh\ell)=\ell+\sinh\ell$, (22.2) converges in compact $C^m$ norms to exactly (21.33). This completes the proof. $\square$

### 22.3. Uniform physical values and the cubic coefficient

**Theorem 22.2 (Common cubic value with exact finite-row centering).** For every fixed $U>0$ there exist $j_0(U)$, $\alpha_0(U)>0$ and $K_U<\infty$ such that, for every $j\ge j_0(U)$ and every $0<\alpha\le\alpha_0(U)$, simultaneously for $\mathcal V_j\in\{\mathcal F_j,\mathcal I_j,\mathcal F_j^{=},\mathcal I_j^{=}\}$,

$$
\left|R_j(U)-\mathcal V_j(U,\alpha)-\alpha C_j(U)+\alpha^2D_j(U)-\alpha^3T_j(U)\right|
\le K_U[\alpha^4+\alpha A_j^2L_{A_j}],
\tag{22.11}
$$

where $D_j=\tfrac12 f_{c,j}''(U)[U-v_j(U)]^2$ and

$$
T_j(U)=-\frac16 f_{c,j}'''(U)[U-v_j(U)]^3
-\frac12 f_{c,j}''(U)[U-v_j(U)]^2[1-v_j'(U)].
\tag{22.12}
$$

Dropping the bounded cubic term gives the quadratic remainder $K_U[\alpha^3+\alpha A_j^2L_{A_j}]$. All constants can be chosen locally uniformly in $U$. No lower bound on $\alpha/A_j$ or on $\alpha/A_j^2$ is required for these inequalities.

**Proof.** The exact identity (20.37) and Theorem 22.1 give
$R_j(U)-B_j=G_j+O_U(\alpha w)$, since $|u_j-U|\le K_U\alpha$ and $|e_j|\le K_Uw$. Applying (20.5) gives, for all four classes,
$R_j(U)-\mathcal V_j=G_j+O_U(\alpha wL_A)$. There is no unmultiplied passive-baseline error.

Keep the exact row rates fixed. Write $a(s)=s-v_j(s)$ and $k(s)=f_{c,j}''(s)$. Equal marginal prices and the exposure equation imply

$$
C_j'(s)=-k(s)a(s),\quad
(u_j)_\alpha=\frac{a(u_j)}{1-\alpha+\alpha v_j'(u_j)},\quad
(G_j)_\alpha=C_j(u_j),\quad
(G_j)_{\alpha\alpha}=-\frac{k(u_j)a(u_j)^2}{1-\alpha+\alpha v_j'(u_j)}.
\tag{22.13}
$$

At $\alpha=0$ the third derivative is
$-f_{c,j}'''(U)a(U)^3-3f_{c,j}''(U)a(U)^2[1-v_j'(U)]$.
The implicit allocation and all needed derivatives stay uniformly bounded on the fixed small-$\alpha$ interval. Taylor's theorem with a uniform fourth derivative bound proves (22.11)–(22.12). The physical converse and exact-chance attainment are precisely those of (20.24)–(20.33): four two-mean-calibrated fast exits, two passive-prefix single-kick corrections, and one passive branch. Their common seed weights solve both original-arm work chances exactly; each branch has finite armwise mean. Nothing in the present argument changes that construction or restricts the causal converse. $\square$

For every positive sequence $\alpha_j\to0$, the quadratic asymptotic follows if $A_j^2L_{A_j}=o(\alpha_j)$, including powers $\alpha_j=A_j^r$ with $0<r<2$ and scales smaller than $A_j$. The cubic asymptotic with remainder $o(\alpha_j^3)$ follows if $A_j^2L_{A_j}=o(\alpha_j^2)$, including powers $0<r<1$. In the latter window both actual feedback gaps are $o(\alpha_j^3)$ by the inherited (20.6). These are sufficient windows. The uniform inequality still holds below them, where its error need not resolve a quadratic or cubic coefficient. The result is a joint asymptotic; it does not assert a cubic Taylor expansion of a physical optimum at each fixed row as $\alpha\downarrow0$.

Replacing $C_j,D_j,T_j$ by their limiting coefficients costs the separate $O_U(\alpha L^{-2j})$ error of (18.35)–(18.37). For a limiting-coefficient cubic law it suffices additionally that $L^{-2j}=o(\alpha_j^2)$. The finite-row assertion needs no such comparison.

### 22.4. A nonzero coefficient and verification scope

For $t=H^{-1}(as/2)$ and $Q=t+\sinh t$, direct differentiation gives

$$
f_a''(s)=\frac{a^2(1+\cosh t)^2}{8Q^3},\qquad
f_a'''(s)=\frac{af_a''(s)}{2H'(t)}
\left[2\tanh(t/2)-\frac{3(1+\cosh t)}Q\right],\qquad
v_j'(s)=\frac{d_j}{c_j}\left[\frac{1+\cosh\ell_j(s)}{1+\cosh t_{d,j}(s)}\right]^2.
\tag{22.14}
$$

At $U=1/2$, the exact rational series certificate in the research replay encloses the limiting quantities by
$2.42<c<2.44$, $6.428<d<6.573$, $1.15<\ell<1.18$, $2.2<t_d<2.31$, $v>0.535$, $f_c''>1/4$, $v'<7/10$ and $f_c'''<0$. Both harmonics enter these bounds: with $\eta=2^{-L^2}\in(0.017,0.018)$, $c=1/2+2(1-\eta)^2$, while evaluation at $\sqrt{L\log2}\,x=\pi<3.27$ gives $d\ge13/2-4\eta$, and $|\cos|\le1$ gives $d\le13/2+4\eta+2\eta^2$. Positive exponential and logarithmic series with explicit geometric tails certify the stated rational enclosures. Both terms in (22.12) are negative, so

$$
T(1/2)<-\frac12\frac14\left(\frac7{200}\right)^2\frac3{10}
=-\frac{147}{3200000}<-\frac1{25000}.
\tag{22.15}
$$

Continuity in the exact row rates gives $T_j(1/2)<-1/25000$ eventually. Its numerical limit is approximately $-0.000274475234784700277$. Thus the common cubic coefficient can be nonzero; this is not a positive feedback-gap example, nor a general sign assertion for $T_j(U)$.

The result is repo-derived from the local research packet `rotor-feedback-opportunity-scale/proof.txt`, with its `replay.py` and `terminal.txt`, independently audited against the immutable Theory pin above. The rotor model and its source credit remain those of the preceding manuscript's §6 and §§12–17. The new steps here are the exact-row exponential-tilt proxy, individual-law cancellation, transfer to every supporting price and passive derivative, and the common cubic coefficient. The optimizer and exponential renewal estimates are inherited from §21, not new existence claims.

The equilibrium excess formula $\pi_F(dy)=\mathbb P(H>y)\,dy/\mathbb EH$ and, for $q>0$, its moment formula $\pi_F(Y^q)=\mathbb EH^{q+1}/[(q+1)\mathbb EH]$ are classical renewal results, applied here to bounded positive nonarithmetic heights; see W. Feller, *An Introduction to Probability Theory and Its Applications*, vol. II, second edition, Wiley (1971), Chapter XI, on renewal theory. D. Blackwell, “A renewal theorem,” *Duke Mathematical Journal* **15** (1948), 145–150, [doi:10.1215/S0012-7094-48-01517-8](https://doi.org/10.1215/S0012-7094-48-01517-8), supplies the classical renewal-increment limit $U(x+h)-U(x)\to h/\mathbb EH$ for each fixed $h>0$ when the positive heights are nonarithmetic and have finite mean. These classical qualitative limits alone do not give row-uniform exponential error. The latter is supplied here by the explicit common residual-life minorization and contraction (21.14)–(21.15); strong Markov subtraction gives (21.25). In particular no uniform positive lower bound on the scaled increment drift is assumed: that drift tends to zero. No new renewal theorem or literature-priority claim is made.

The original standard-library replay was run independently and passed. Its exact rational sign certificate and formal polynomial cubic identity are exact checks; its 72-digit two-mode envelope and asymmetric test-law checks are numerical consistency evidence. It neither computes the physical stationary excess laws or exact supporting prices nor simulates stopped-work chances. The analytic proof supplies that transfer. The independent audit also checks the fourth-order entropy polynomials and tilt algebra by rational Fourier and power-series arithmetic. No new Lean/kernel or official-acceptance claim is made.

The feedback upper bound remains (20.6). The inner scale $\alpha=O(A_j^2L_{A_j})$, sharpness of its logarithm, and any positive feedback lower bound remain open. Both mean constraints remain inequalities for the four charged classes; the exact passive optimizer's equal means do not assert equality of both charged mean budgets. No deterministic-cap or pathwise-exposure result follows from this section.

## 追加锚（本行以下为增补区）

## 23. Exact vanishing-opportunity risks and signed-work equality feasibility

This section continues the original physical work track at Theory revision `0fda9b61434d7c9fd95b88c2aa70e87eb6427fdf`. It treats the different joint corner $U=mA_j^2$, $0\le m\le1$. The exact physical experiment, source authorship and separate armwise constraints of §§13–22 are retained. The previous fixed-positive-$U$ results are inputs, not new claims here.

### 23.1. Exact physical quantities and preserved policy classes

Use the exact tie (18.1)/(20.1): $L=1+\sqrt2$, $g=4\pi^2$, $\mu=2\sqrt2$, $\kappa=8\log2/(gL)$, $B=327/100$, $b=B^2/(L\log2)$, $K_j=\kappa L^{-2j}$, $A=A_j=\exp(-g\mu j/2)$ and $w=A^2$. A physically admissible row means that the noise and conditional covariance matrices in Definition 1.1 and (15.7) are positive definite. All sufficiently large rows are admissible. Under each fixed unknown arm $h=0,1$, require separately

$$
\mathbb E_h\tau\le m,\qquad \mathbb E_h\tau<\infty,\qquad
\mathbb P_h(W>0)\le\alpha,\qquad
W=\sum_{i=1}^{\tau}(x_i^2+2x_iZ_i),\qquad |x_i|\le\sqrt b.
\tag{23.1}
$$

The opportunity cap is exactly $U=mw$ in both arms. Purchase precedes the fresh run. A purchased run's kick may use its actual current first wrapped window; stopping follows completed runs and permits $\tau=0$. Only acquired wrapped positions, the independent disclosed seed, actions and acquired length are available. Momentum, work, real lifts and future observations remain latent. In $\mathcal I_j$ the seed prescribes the entire action sequence, while acquisition and decoding remain adaptive. In $\mathcal F_j$ the action can also depend on the observed history and current first window. The superscript $=$ replaces both chance inequalities by equalities, retaining both mean inequalities. No deterministic cap or exponential moment is imposed.

Let $M_h(t,y;x)$ be the normalized full wrapped density (15.7):

$$
M_h(t,y;x)=\sum_{n\in\mathbb Z^2}
\frac{\exp(-r_n^{\mathsf T}C_h^{-1}r_n/2)}{2\pi\sqrt{\det C_h}},\quad
r_n=(t,y)^{\mathsf T}+n-h\sqrt{K_j}x e_2,\quad
C_h=\Sigma_j+hK_jJ.
\tag{23.2}
$$

Its first marginal $f_j(t)>0$ is common to the arms and independent of $x$. Put $P_h^x(y\mid t)=M_h(t,y;x)/f_j(t)$ and define

$$
\begin{aligned}
\rho_j(t,x)&=\frac14\int_{\mathbb T}|P_1^x(y\mid t)-P_0^0(y\mid t)|\,dy,\\
\rho_{0j}&=\int_{\mathbb T}f_j(t)\rho_j(t,0)\,dt,\\
\rho_{Ij}&=\max_{|x|\le\sqrt b}\int_{\mathbb T}f_j(t)\rho_j(t,x)\,dt,\\
\rho_{Fj}&=\int_{\mathbb T}f_j(t)\max_{|x|\le\sqrt b}\rho_j(t,x)\,dt.
\end{aligned}
\tag{23.3}
$$

These are physical total-variation coefficients, not the squared-information-rate maximum $d_j$ in (20.1). Positivity and continuity of the convergent Gaussian/Fourier series and compactness give the constant maximum and a Borel maximizing selector $x_F(t)$; the measurable maximum theorem applies, for example to the least point of each compact argmax. The common independent initial Haar readout may be ignored or used as extra randomization. Conditional randomization cannot improve (23.3), since the seed/action is observed and improvements then average.

For the exact work law put $a=\sqrt b/2$ and $p_I=\Phi(a)$. To avoid collision with the rate maximum $d_j$, use $\mathfrak d_j(t)$ for a signed tail density:

$$
\begin{aligned}
s_j&=j[L^{2j+3}+L^{-2j-3}],\\
k_j(t\mid z)&=\operatorname{wrapped}N(\sqrt{K_j}z,s_j-K_j)(t),\\
u_+(t)&=\mathbb P(Z>-a\mid Y_1=t),\qquad
u_-(t)=\mathbb P(Z<a\mid Y_1=t),\\
\mathfrak d_j(t)&=\int_{\mathbb R}[\mathbf1_{z\ge a}-\mathbf1_{z\le-a}]
                  \phi(z)k_j(t\mid z)\,dz,\\
p_{Fj}&=\int_{\mathbb T}f_j(t)\max(u_+(t),u_-(t))\,dt
       =p_I+\frac12\int_{\mathbb T}|\mathfrak d_j(t)|\,dt.
\end{aligned}
\tag{23.4}
$$

Here $\phi$ is the standard Gaussian density. The joint density $\phi(z)k_j(t\mid z)$ is exactly (14.4), common to both arms and fresh at each purchase. No Haar replacement is made.

### 23.2. Exact risks over all integrable stopping rules

**Theorem 23.1 (Matched one-acquisition risk with unrestricted stopping converse).** For every physically admissible row, every $0\le m\le1$ and every $\alpha\in[0,1]$,

$$
\begin{aligned}
R_j(mw)&=\frac12-m\rho_{0j},\\
\mathcal I_j(mw,\alpha)&=\frac12-m\rho_{Ij}
              &&\text{if }\alpha\ge mp_I,\\
\mathcal F_j(mw,\alpha)&=\frac12-m\rho_{Fj}
              &&\text{if }\alpha\ge mp_{Fj}.
\end{aligned}
\tag{23.5}
$$

The infima are attained by a disclosed seed mixture of zero and one acquisition, while the lower bounds range over every policy with both finite armwise means satisfying (23.1).

Proof. For any two probability densities $q_0,q_1$, prior $p\in[0,1]$ and $g(p)=\min(p,1-p)$, write

$$
\delta(p)=g(p)-\int\min((1-p)q_0,pq_1).
$$

For $p\le1/2$, this equals $\int[pq_1-(1-p)q_0]_+\le p\int(q_1-q_0)_+$. For $p\ge1/2$ exchange the arms. Thus

$$
0\le\delta(p)\le\min(p,1-p)\operatorname{TV}(q_0,q_1)
                   \le\tfrac12\operatorname{TV}(q_0,q_1),
\tag{23.6}
$$

with equality in the last bound at $p=1/2$. The finite-stratum identity (13.11)–(13.12) supplies the true stopped-record posterior, including the disclosed seed and length. No extra length likelihood is appended. The fresh first window is arm independent and leaves this posterior unchanged. Conditional on the history before purchase, (23.6), averaged over that window, bounds the expected decrement by $\rho_{Fj}$ in feedback, $\rho_{Ij}$ for a seed-prescribed current action, and $\rho_{0j}$ for passive acquisition. The purchase decision itself can be arbitrary and history dependent.

For precision, let $\mathscr G_i$ contain the seed and the first $i$ completed records, $\pi_i=\mathbb P(h=1\mid\mathscr G_i)$ and $B_i=g(\pi_i)$. Extend the physical experiment after stopping with unused fresh runs. The seed-prescribed sequence in $I$ extends unchanged to unused runs; in $F$ extend its measurable action kernel by $x=0$ after stopping. Set $\Delta_i=B_{i-1}-\mathbb E[B_i\mid\mathscr G_{i-1}]$. These conditional expected decrements are nonnegative and at most $\rho_{Cj}$; a realized $B_{i-1}-B_i$ need not be nonnegative. Since $\{\tau\ge i\}\in\mathscr G_{i-1}$, finite telescoping gives

$$
\frac12-\mathbb E_{\rm mix}B_{\tau\wedge n}
 =\sum_{i=1}^n\mathbb E_{\rm mix}[\mathbf1_{\tau\ge i}\Delta_i]
 \le\rho_{Cj}\mathbb E_{\rm mix}(\tau\wedge n).
$$

Both armwise means are finite, so $\tau<\infty$ almost surely. Bounded convergence on $B_{\tau\wedge n}$ and monotone convergence on the nonnegative conditional sums and counts give, for any decoder risk $r$,

$$
\frac12-r\le\frac12-\mathbb E_{\rm mix}B_\tau
\le\rho_{Cj}\frac{\mathbb E_0\tau+\mathbb E_1\tau}{2}
\le m\rho_{Cj}.
\tag{23.7}
$$

On an independent disclosed seed coin of probability $m$, acquire one run and otherwise stop at zero. Use $x=0$, a constant maximizer or the Borel selector in (23.3), respectively, followed by the physical Bayes decoder. The risk is exactly $1/2-m\rho_{Cj}$ and both means equal $m$. The work bound proved next makes this policy chance feasible in the stated sectors. For $m=0$ stop immediately. This proves all assertions. $\square$

### 23.3. Actual signed-work chance maximum and strict equality width

**Theorem 23.2 (Common-policy exact rare chance frontier).** For every physically admissible row and $0\le m\le1$, every integrable stopped policy in class $C=I,F$ with both means at most $m$ satisfies

$$
\mathbb P_h(W>0)\le p_C\mathbb E_h\tau\le mp_C\quad(h=0,1),
\qquad p_C=p_I\text{ or }p_{Fj}.
\tag{23.8}
$$

A single admissible policy attains the upper bound simultaneously in both arms. Both exact common chance equalities at level $\alpha$ are feasible if and only if $0\le\alpha\le mp_C$.

Proof. For $x>0$ a single contribution is positive precisely when $Z>-x/2$, and for $x<0$ precisely when $Z<|x|/2$. Each probability increases with the action magnitude; at $x=0$ it is zero. The best feedback action has magnitude $\sqrt b$ and chooses its sign according to $u_+(t)\ge u_-(t)$, equivalently $\mathfrak d_j(t)\ge0$. This is Borel and uses only the purchased run's actual first window. Since $u_+-u_-=\mathfrak d_j/f_j$ and both constant cap signs have unconditional chance $p_I$, (23.4) follows. The sign rule is the same in both arms. A seed-prescribed current action has chance at most $\Phi(|x|/2)\le p_I$ conditional on purchase, since its fresh $Z$ is standard normal.

For every finite physical path, with all negative work and later cancellations included,

$$
\mathbf1_{W>0}\le\sum_{i=1}^{\tau}\mathbf1_{x_i^2+2x_iZ_i>0}.
\tag{23.9}
$$

Condition at purchase, before the fresh pair $(Z_i,Y_{1,i})$, and use the preceding one-run bounds. Tonelli yields (23.8) separately in each original arm. We do not identify the two sides of (23.9) on general multirun paths.

A zero/one-run seed mixture with probability $m$, constant cap action in $I$ or the sign rule in $F$, makes (23.8) equality under both arms. For any $0\le\alpha\le mp_C$, use instead the common seed probability $\alpha/p_C$; both chances are exactly $\alpha$ and both means equal $\alpha/p_C\le m$. Necessity is (23.8). $\square$

**Theorem 23.3 (Strict full-kernel equality-class interval).** For $j\ge1$ whenever the physical covariances are admissible, put $k=2\pi\sqrt{K_j}$, $v=2\pi^2(s_j-K_j)$ and $\varepsilon_j=\exp(-v)$. Then

$$
p_{Fj}-p_I\ge\frac34 k\phi(a)\varepsilon_j>0.
\tag{23.10}
$$

As $j\to\infty$ through admissible rows,

$$
p_{Fj}-p_I=\frac4\pi k\phi(a)\varepsilon_j[1+O(K_j+\varepsilon_j^3)].
\tag{23.11}
$$

In particular, for every such row, $0<m\le1$ and $mp_I<\alpha\le mp_{Fj}$, a single original feedback policy attains both chance equalities within both original mean caps, while no independent schedule with arbitrary adaptive acquisition and finite armwise means can attain them at that same $m$ and $\alpha$.

Proof. With $\widehat{\mathfrak d_j}(n)=\int_{\mathbb T}\mathfrak d_j(t)e^{-2\pi int}\,dt$, exact Gaussian periodization and oddness give

$$
\widehat{\mathfrak d_j}(0)=0,\qquad
\widehat{\mathfrak d_j}(n)=-2i e^{-n^2v}I(nk),\qquad
I(k)=\int_a^\infty\sin(kz)\phi(z)\,dz,\quad n\ge1.
\tag{23.12}
$$

For $k\ge0$, $\sin(kz)\ge kz-(kz)^3/6$ and $|\sin(kz)|\le kz$ on $z\ge a>0$. Gaussian tail integration gives $\int_a^\infty z\phi(z)dz=\phi(a)$ and $\int_a^\infty z^3\phi(z)dz=(a^2+2)\phi(a)$. Consequently

$$
I(k)\ge k\phi(a)[1-k^2(a^2+2)/6],\qquad |I(k)|\le k\phi(a).
$$

Since $\|\mathfrak d_j\|_1\ge|\widehat{\mathfrak d_j}(1)|$, (23.4) implies

$$
p_{Fj}-p_I\ge e^{-v}k\phi(a)[1-k^2(a^2+2)/6].
\tag{23.13}
$$

Here $k^2=8\log2\,L^{-2j-1}$. The exact bounds $L>12/5$ and $2/3<\log2<7/10$ imply for $j\ge1$

$$
k^2<\frac{175}{432},\qquad a^2<\frac{106929}{64000},\qquad
\frac{175}{432}\left(\frac{106929}{64000}+2\right)<\frac32.
$$

Thus the bracket in (23.13) exceeds $3/4$. This proves strictness analytically, even when ordinary floating point underflows on $e^{-v}$.

The $n=1$ Fourier pair is $4e^{-v}I(k)\sin(2\pi t)$, with $L^1$ norm $8e^{-v}I(k)/\pi$. The full $n\ge2$ tail has absolute norm at most $4k\phi(a)\sum_{n\ge2}ne^{-n^2v}=O(k\phi(a)e^{-4v})$ for $v\ge1$. For example $n^2\ge4+(n-2)$ reduces it to a geometric derivative series. Reverse triangle inequality and $I(k)=k\phi(a)[1+O(K_j)]$ now prove (23.11). Constants depend only on fixed $b$.

For a concrete interior pair take $\alpha=m(p_I+p_{Fj})/2$. The feedback sign policy with seed probability $\alpha/p_{Fj}<m$ attains both chances. Equation (23.8) excludes every independent schedule at the exact same rare opportunity $U=mw$; adaptive acquisition cannot evade it. The endpoint $\alpha=mp_{Fj}$ is also attained. $\square$

### 23.4. Uniform two-character evaluation before feedback maximization

**Theorem 23.4 (Uniform physical risk evaluation at arbitrarily rare opportunity).** For the two exact frequencies $\xi_k=(m_k,n_k)$, $k=0,-1$, in (20.1), define

$$
\begin{aligned}
a_{j,k}(x)&=\eta_{j,k}e^{-2\pi in_k\sqrt{K_j}x}-1,
& r_{j,k}(x)&=|a_{j,k}(x)|,\\
Z_j(x)&=\frac12\int_{\mathbb T^2}
 |r_{j,0}(x)\cos(2\pi u)+r_{j,-1}(x)\cos(2\pi v)|\,du\,dv,
& J_j&=\max_{|x|\le\sqrt b}Z_j(x)-Z_j(0).
\end{aligned}
\tag{23.14}
$$

One common physical action $x$ enters both harmonics. There are $\lambda>0$, $K<\infty$ and a row threshold, independent of $m$ and $\alpha$, such that uniformly for $0<m\le1$, $\alpha\ge mp_{Fj}$ and $\mathcal V_j\in\{\mathcal I_j,\mathcal F_j\}$,

$$
\begin{aligned}
R_j(mw)-\mathcal V_j(mw,\alpha)
 &=mA_j[J_j+O(e^{-\lambda j}+(j+1)L^{-j})],\\
0\le\mathcal I_j(mw,\alpha)-\mathcal F_j(mw,\alpha)
 &\le KmA_j[e^{-\lambda j}+(j+1)L^{-j}],\\
R_j(mw)-\mathcal V_j(mw,\alpha)&\ge mA_j/16.
\end{aligned}
\tag{23.15}
$$

Proof. Multiplication by the unit $(-L)^j$ is integral unimodular, and $\{1,L^{-1}\}=\{1,L-2\}$ is an integral basis of $\mathbb Z[\sqrt2]$. Thus $\det(\xi_0,\xi_{-1})=\pm1$, $\gcd(n_0,n_{-1})=1$, and the exact inverse formulas in Lemma 2.2 imply $N_j=\min(|n_0|,|n_{-1}|)\asymp L^j$. The signed frequencies, not just their magnitudes, are retained in the phases.

The full physical Fourier remainder proof of Lemma 2.2, at the exact tie with the exact finite-row coefficients retained, gives uniformly in $t,y,x$

$$
M_1(t,y;x)-M_0(t,y;0)
 =2A_j\operatorname{Re}\sum_{k=0,-1}a_{j,k}(x)e^{2\pi i(m_kt+n_ky)}
    +O(A_je^{-\lambda j}).
\tag{23.16}
$$

All covariance corrections and other lattice points are in the displayed bound. Division by $f_j(t)=1+o(1)$ preserves it, reducing $\lambda$ if needed. The unimodular map makes both leading phases exactly independent Haar after integrating over $(t,y)$. The absolute-value Lipschitz inequality gives

$$
\rho_{0j}=A_jZ_j(0)+O(A_je^{-\lambda j}),\qquad
\rho_{Ij}=A_j\max_x Z_j(x)+O(A_je^{-\lambda j}).
\tag{23.17}
$$

To justify maximizing before integrating in feedback, a bound uniform in the current $t$ is essential. For $0\le r_0,r_1\le2$, the functions $G_r(u,v)=|r_0\cos(2\pi u)+r_1\cos(2\pi v)|$ have a common coordinatewise Lipschitz constant. Convolution with the product of normalized Fejer kernels of degree $N-1$ preserves their means and yields polynomials $P_{N,r}$ with

$$
\|P_{N,r}-G_r\|_\infty\le K\log(2N)/N,\quad N\ge2.
\tag{23.18}
$$

Indeed $F_N(t)\le\min(N,1/(4N\|t\|^2))$; split its first distance moment at $1/N$ to obtain $O(\log(2N)/N)$, then use the common Lipschitz bound in each coordinate. This also covers vanishing $r_k$.

Take $N=N_j$. Every nonzero integer resonance $q_0n_0+q_1n_{-1}=0$ is a multiple of $(n_{-1},-n_0)$, with at least one coordinate of magnitude $\ge N_j$. None occurs in a polynomial of coordinate degree at most $N_j-1$. Consequently for every phase pair $\theta_0,\theta_1$,

$$
\int_{\mathbb T}P_{N_j,r}(\theta_0+n_0y,\theta_1+n_{-1}y)dy
 =\int_{\mathbb T^2}G_r.
$$

Combining this identity with (23.16)–(23.18), including the factor $1/2$ in (23.14), gives

$$
\sup_{t,x}|\rho_j(t,x)/A_j-Z_j(x)|
 \le K[e^{-\lambda j}+(j+1)L^{-j}].
\tag{23.19}
$$

Offsets may depend arbitrarily on $t,x$. Thus measurable maximization and integration are now justified, and $\rho_{Fj}=A_j\max_x Z_j(x)+O(A_j[e^{-\lambda j}+(j+1)L^{-j}])$. The exact risks (23.5) multiply every error by $m$, including for $m$ tending to zero faster than any power of $A_j$.

Finally use the admissible large-row action $x_{\pi,j}=1/(2\sqrt{K_j}|n_0|)$, whose limiting first-mode phase $\pi$ is below $B=3.27$. It gives $r_{j,0}=1+\eta_{j,0}$, and Jensen in the other Haar phase gives $Z_j(x_{\pi,j})\ge(1+\eta_{j,0})/\pi$. Cauchy–Schwarz with both modes yields $Z_j(0)\le\sqrt{c_j}/4$, where $c_j=2\sum_k(1-\eta_{j,k})^2$. The exact frequencies give $\eta_{j,0}\to1/2$ and $c_j\to1/2+2(1-2^{-L^2})^2<5/2$. Eventually $\eta_{j,0}>49/100$ and $c_j<5/2<(8/5)^2$. Since $\pi<22/7$,

$$
J_j>\frac{149}{100}\frac7{22}-\frac25
 =\frac{163}{2200}>\frac1{16},\qquad
\frac{163}{2200}-\frac1{16}=\frac{51}{4400}>0.
$$

The uniform error is eventually smaller than that fixed slack. This proves the final bound for $I$; $F$ is at least as good. It is a gain over passive risk, not a positive feedback-versus-independent risk gap. $\square$

### 23.5. Nonuniformity of the fixed-exposure law and limitations

**Corollary 23.5 (Original-budget countercheck at coalescing opportunity).** For every positive sequence $m_j\to0$, put $U_j=m_jA_j^2$ and $\alpha_j=m_jp_{Fj}$. For both original chance-inequality values $\mathcal V_j=\mathcal I_j,\mathcal F_j$,

$$
\frac{R_j(U_j)-\mathcal V_j(U_j,\alpha_j)}{\alpha_j C_j(U_j)}\longrightarrow\infty,
\tag{23.20}
$$

where $C_j$ is exactly (20.3), evaluated at the same $U_j$.

Proof. Write $c=c_j,d=d_j$, which stay in fixed compact positive sets with $d-c$ bounded below. The definitions in (20.3) and $H(t)=t^2/2+O(t^4)$, $q_0(t)=1/2-t/4+O(t^3)$ give, uniformly for small $s>0$,

$$
\begin{aligned}
\ell&=\sqrt{cs}[1+O(s)],&
\lambda&=\frac{\sqrt c}{8\sqrt s}[1+O(s)],\\
t_d&=\frac d{\sqrt c}\sqrt s[1+O(s)],&
v_j(s)&=\frac dc s[1+O(s)],\\
C_j(s)&=\frac{d-c}{8\sqrt c}\sqrt s+O(s^{3/2}).
\end{aligned}
$$

Therefore $0<\alpha_j C_j(U_j)\le KA_jm_j^{3/2}$, while (23.15) gives numerator at least $m_jA_j/16$. Their ratio is at least $1/(16K\sqrt{m_j})\to\infty$. No relative decay condition on $m_j$ and $A_j$ is used. $\square$

The equality-feasibility separation in Theorem 23.3 compares the exact same opportunity cap $U=mw$ and chance level in both classes. It does not claim a positive optimal-risk gap for chance inequalities, nor does it require equality of the mean caps. In its interior example feedback uses strictly less than $m$ mean runs, as permitted. The risk identities are not asserted for $\alpha<mp_C$ or $m>1$; the converse bounds (23.7) and (23.8) still hold, but the matching mixture need not. This is not a solution of every $U\to0$ regime.

Replacing the actual first window by independent Haar would make $\mathfrak d_j=0$ and erase the strict width. Work is summed before its sign is tested; (23.9) does not discard negative contributions or identify one positive contribution with final positive total work. Adaptive acquisition never receives free previews. At $\alpha=0$ the positive conditional momentum density on each finite stopping stratum remains consistent with the prior zero-work theorem; there is no free nonzero kick.

Sections 17–22 concern fixed positive exposure, with constants controlled on compact positive exposure sets. Corollary 23.5 identifies their nonuniform boundary rather than contradicting them. The fixed-$U$ inner feedback scale $\alpha=O(A_j^2[1+\log(1/A_j)])$, removal or sharpness of that logarithm, and a positive fixed-$U$ optimal feedback gap remain outstanding.

### 23.6. Attribution, exact replay and evidence boundary

This is a repo-derived continuation. The original model, covariance, authorship and physical Fourier estimates remain those of Definition 1.1, §6, (13.11)–(13.12), (14.4), (15.7) and (20.1)–(20.3). The [original derivation](../../../replay/rotor-opportunity-23/author/proof.txt), [original checker](../../../replay/rotor-opportunity-23/author/replay.py) and [bounded literature checks](../../../replay/rotor-opportunity-23/author/literature-check.txt) retain their exact bytes. The stopped-risk argument above explicitly telescopes conditional expected decrements, not necessarily nonnegative realized loss differences.

The equal-prior TV/Bayes-risk identity is classical: M. D. Reid and R. C. Williamson, “Information, Divergence and Risk for Binary Experiments,” JMLR 12(22) (2011), 731–817, [publisher paper](https://www.jmlr.org/papers/v12/reid11a.html), including Figure 1, printed p. 734. Adaptive versus open-loop sensing has established antecedents in S. Nitinawarat, G. K. Atia and V. V. Veeravalli, “Controlled Sensing for Multihypothesis Testing,” IEEE TAC 58(10) (2013), 2451–2464, [author manuscript](https://arxiv.org/abs/1205.0858), including its sequential expected-sample-size/error setting. Those principles are not claimed as new.

Feedback thermodynamics is established in T. Sagawa and M. Ueda, “Generalized Jarzynski Equality under Nonequilibrium Feedback Control,” PRL 104 (2010), 090602, [doi:10.1103/PhysRevLett.104.090602](https://doi.org/10.1103/PhysRevLett.104.090602), and D. Abreu and U. Seifert, “Extracting work from a single heat bath through feedback,” EPL 94 (2011), 10001, [doi:10.1209/0295-5075/94/10001](https://doi.org/10.1209/0295-5075/94/10001). Abstract/metadata checks do not establish a literature-priority claim. The recorded anti-bot responses from Project Euclid are failed access, not readings. The specific contribution here is the full-kernel rotor opportunity solution, uniform current-window control before maximization and exact signed-work equality-feasibility width under the original two caps.

Run `python3 replay/rotor-opportunity-23/check_exact.py` from any directory. The portable standard-library checker reads bundled exact input bytes at the stated pin, checks their hashes and the preserved author artifacts, and verifies rational all-prior decrement cases, 7,204 finite fully adaptive stopping trees, seed attainment down to probability $10^{-40}$, signed-work cancellation implications, a common-arm finite chance illustration, exact Pell nonresonance, the Gaussian sine certificate, the two-mode gain slack and coalescing-opportunity algebra. The arbitrary stopping, measurable-selection and full Fourier-tail conclusions are proved above, not inferred from those finite checks. No physical TV maximizer computation, uncontrolled work simulation, Lean/kernel check, frozen coverage or official mathematical acceptance is claimed.

## 追加锚（本行以下为增补区）

## 24. A strict physical feedback risk gap at one finite rotor row

This section continues §23 at the fixed Theory revision
`128731aaafb1d3cf8100a0767498d4d5475dc534`. It gives a positive gap
between the original chance-inequality risks at the exact physical row
$j=1$. The comparison retains both separate mean constraints and ranges
over every integrable independent stopping policy. The attaining feedback
policy uses the purchased run's actual first wrapped window. Its decoder
has finitely many bins. The proof controls the full wrapped density;
the two leading characters are used with an explicit remainder.

### 24.1. Statement, original constraints and a physical realization

Use exactly (18.1), (18.2), (20.2) and (23.1). In particular, put

$$
L=1+\sqrt2,\quad g=4\pi^2,\quad
\kappa=\frac{8\log2}{gL},\quad B=\frac{327}{100},\quad
b=\frac{B^2}{L\log2},\quad
K=K_1=\kappa L^{-2},\quad
A=A_1=e^{-4\pi^2\sqrt2},\quad w=A^2,
\quad c=\sqrt b,\quad p_I=\Phi(c/2).
\tag{24.1}
$$

Here $c$ denotes the kick cap, not the limiting passive information rate
of earlier sections. The unknown arm has equal prior. A purchase precedes
the fresh run; a kick may use its current first wrapped window; stopping
follows completed runs and permits zero acquisitions. The disclosed seed,
acquired wrapped positions, actions and acquired length are observed.
Momentum, real lifts, realized work and future observations remain latent.
The classes $\mathcal I_1$ and $\mathcal F_1$ are precisely the original
infima with, separately for $h=0,1$,

$$
\mathbb E_h[w\tau]\le U,\qquad \mathbb E_h\tau<\infty,
\qquad \mathbb P_h(W>0)\le\alpha,\qquad
W=\sum_{i=1}^{\tau}(x_i^2+2x_iZ_i).
\tag{24.2}
$$

In $\mathcal I_1$ the independent seed prescribes the entire infinite
action sequence. Its acquisition and decoding can still adapt arbitrarily
to completed observations. In $\mathcal F_1$ actions may also use all
available history and the actual current first window. There is no
deterministic horizon or exponential stopping-moment assumption.

**Theorem 24.1 (A strict gap under the original four constraints).**
At the physical row (24.1), for every $0<m\le1$ and

$$
\frac{99999}{100000}mp_I\le\alpha\le mp_I,
\tag{24.3}
$$

there exists one causal feedback policy $P=P_{m,\alpha}$ with

$$
\mathbb E_0[w\tau]=\mathbb E_1[w\tau]=mw,\qquad
\mathbb P_0(W>0)=\mathbb P_1(W>0)=\alpha,
\qquad
\mathcal I_1(mw,\alpha)-r(P)>\frac{mA}{25000}.
\tag{24.4}
$$

Consequently,

$$
\mathcal I_1(mw,\alpha)-\mathcal F_1(mw,\alpha)
>\frac{mA_1}{25000}>0.
\tag{24.5}
$$

Both infima are finite: the passive zero-run policy is feasible. At the
endpoint $\alpha=mp_I$ there is also the exact independent value

$$
\mathcal I_1(mw,mp_I)=\frac12-m\rho_I,
\tag{24.6}
$$

where $\rho_I=\rho_{I1}$ is the best full physical constant-action
one-run improvement in (23.3). The converse in (24.4) allows rare,
arbitrarily long acquisition branches and all later signed cancellations.

The row is physically realizable, rather than merely a positive formal
wrapped kernel. At $r_1=L$ the eigenvalues of the exact covariance (3) are

$$
(1+L^2)L^3,\qquad \lambda_{\min}=(1+L^{-2})L^{-3}>\frac8{100}.
$$

Choose $c_0=\log2$, $\sigma=1$, inverse temperature $\beta=1/2$ and
$\gamma=1/\sqrt K$. The OU formulas (2) then give exactly $K$ and

$$
\frac VK=8\log2-4<\frac85,\qquad K<\frac{11}{1000}.
$$

Thus $\Gamma=\Sigma-VI$ has minimum eigenvalue greater than $6/100$.
Use the three position errors and independent initial Haar angle of
Definition 1.1, with any independent nondegenerate Gaussian $E_0$.
The conditional covariance matrices given the pre-impulse momentum are

$$
C_0-v_0v_0^{\mathsf T}=\Sigma-K\operatorname{diag}(1,0),\qquad
C_1-v_1v_1^{\mathsf T}=\Sigma-KI,
$$

and both have minimum eigenvalue greater than $6/100$. All resets,
continued impulses and pre-reset mechanical work retain their original
meaning. Since the proof uses the resulting wrapped and momentum laws,
it also applies to any admissible realization with those same laws.

### 24.2. Full physical Fourier law and a uniform remainder

Let $M_h(t,y;x)$ be the exact normalized Gaussian periodization (23.2),
equivalently (15.7), with $C_h=\Sigma+hKJ$. Its first marginal $f(t)>0$
is common to both arms and action independent. For a measurable feedback
action $x(t)$ the actual density is $M_h(t,y;x(t))$: integrating in $y$
gives $f(t)$, so this selected density is normalized. There is no extra
likelihood for a deterministic function of an already observed window.
The independent initial Haar readout adds no likelihood.

At row 1 the exact integer change of coordinates is

$$
(m,n)=(a-2d,\,2a-5d),\qquad (a,d)\in\mathbb Z^2.
\tag{24.7}
$$

Its determinant is $-1$. The covariance form (3), or (21.4)–(21.6),
gives the complete Fourier coefficients

$$
\widehat M_0(m,n)=A^{a^2+d^2},\qquad
\widehat M_1(m,n;x)=A^{a^2+d^2}
 e^{-gKmn}e^{-2\pi i n\sqrt Kx}.
\tag{24.8}
$$

The leading frequencies are $(1,2)$ and $(-2,-5)$. Put

$$
\begin{aligned}
u&=e^{-2gK}=e^{-16\log2/L^3},&v&=e^{-10gK}=u^5,\\
a_0(x)&=u e^{-4\pi i\sqrt Kx}-1,&
a_1(x)&=v e^{10\pi i\sqrt Kx}-1,\\
G_x(t,y)&=\operatorname{Re}\{a_0(x)e^{2\pi i(t+2y)}
                         +a_1(x)e^{2\pi i(-2t-5y)}\}.
\end{aligned}
$$

Then exactly

$$
M_1(t,y;x)-M_0(t,y;0)=2A G_x(t,y)+R_x(t,y).
\tag{24.9}
$$

Here is a bound for every omitted lattice point and every allowed action.
Writing $q=a^2+d^2$, one has

$$
|mn|\le2a^2+9|ad|+10d^2\le15q,\qquad gK<\frac25,
\qquad e^{-gKmn}<1024^q\quad(q>0).
$$

For $0<r\le1/100$,

$$
\sum_{a^2+d^2\ge2}r^{a^2+d^2}<10r^2.
\tag{24.10}
$$

Indeed $\sum_a r^{a^2}\le1+2r+2r^4/(1-r)$, since
$a^2\ge4+(a-2)$ for integers $a\ge2$. Square this bound and subtract
$1+4r$. After division by $r^2$ the resulting positive-power expression
is increasing and is strictly less than $10$ at $r=1/100$.
A positive partial sum of $e^{4\pi^2\sqrt2}$ certifies $A<10^{-24}$.
Applying (24.10) to $A$ and $1024A$ gives

$$
\|R_x\|_\infty\le10(1+1024^2)A^2,
\qquad \frac{\|R_x\|_\infty}{4A}<\epsilon:=10^{-16}.
\tag{24.11}
$$

The bound is uniform in $t,y,x$, hence remains valid at $x=x(t)$.
For equal priors, a fixed decoder's improvement is one quarter of
the integral of its signed decision times the density difference.
The Bayes improvement is one quarter of its absolute integral.
Thus either improvement differs from its leading calculation, after
division by $A$, by less than $\epsilon$. Normalized Haar integration
here is the integration coordinate for the full density, not a
replacement of the actual first-window law by independent Haar.

### 24.3. An upper bound over every independent physical action

For a constant action define $r_k(x)=|a_k(x)|$ and

$$
Z(r,s)=\frac12\mathbb E|r\cos\theta+s\cos\varphi|,
\tag{24.12}
$$

where the two phases are independent uniform phases. Unimodularity in
(24.7) makes the leading full-torus improvement exactly
$AZ(r_0(x),r_1(x))$. The expectation is convex and even separately in
each coefficient, so $Z$ is nondecreasing in each nonnegative argument.
This integral identity does not give the controller two separate actions.

Let $\lambda=|x|/c$ and

$$
h=\frac{4B\sqrt2}{L^2}=4\pi\sqrt Kc,\qquad
\widetilde h=\frac52h=10\pi\sqrt Kc.
$$

The exact squared magnitudes are

$$
r_0(x)^2=1+u^2-2u\cos(h\lambda),\qquad
r_1(x)^2=1+v^2-2v\cos(\widetilde h\lambda).
$$

For $0\le\lambda\le9/10$, $9h/10<\pi$, giving
$r_0(x)\le r_0(9c/10)$ and $r_1(x)\le1+v$.
For $9/10\le\lambda\le1$,
$2\pi<9\widetilde h/10\le\widetilde h\lambda<3\pi$, so
$r_1(x)\le r_1(c)$ and $r_0(x)\le1+u$. Therefore

$$
\sup_{|x|\le c}Z(r_0(x),r_1(x))
\le\max\{Z(r_0(9c/10),1+v),\ Z(1+u,r_1(c))\}
<\frac{519802}{10^6}.
\tag{24.13}
$$

For clarity the last strict bound has an exact scalar certificate, rather
than a numerical optimization. For $r>s>0$, set $t=(s/r)^2<1$. Integration
over the first phase gives

$$
Z(r,s)=\frac r\pi\left[1+\sum_{j\ge1}c_jm_jt^j\right],\quad
c_j=\frac{\binom{2j-2}{j-1}}{4^{j-1}(2j)(2j-1)},\quad
m_j=\frac{\binom{2j}{j}}{4^j}.
\tag{24.14}
$$

This follows by expanding $H(z)=\sqrt{1-z^2}+z\arcsin z$:
$H(0)=1$, $H'(0)=0$, $H''(z)=(1-z^2)^{-1/2}$, and
$\mathbb E\cos^{2j}\varphi=m_j$. All coefficients are positive and
$c_jm_j\le1$, so the bracket tail after 60 terms is at most
$t^{61}/(1-t)$. The replay evaluates both pairs in (24.13) with rational
upper endpoints for their magnitudes and a rational lower endpoint for
$\pi$, verifies $r>s>0$, and includes this tail. From (24.11),

$$
\rho_I<A\left(\frac{519802}{10^6}+\epsilon\right).
\tag{24.15}
$$

### 24.4. An actual first-window controller and a finite decoder

Use the physical controller

$$
x(t)=c\,s(t),\qquad s(t)=\operatorname{sign}(\sin(4\pi t)).
\tag{24.16}
$$

Its values at the four torus zeros are immaterial. It uses no momentum,
real lift, work measurement or future window. Partition $t$ into $T=1024$
equal bins and $y$ into $Y=4096$ equal bins. Each action boundary is a bin
boundary. At cell midpoint $(t_i,y_j)$ the two phases divided by $2\pi$ are

$$
\frac{8i+4j+6}{8192},\qquad\frac{-16i-10j-13}{8192}.
\tag{24.17}
$$

For the $+c$ action the coefficients are

$$
a_0=(u\cos h-1)-iu\sin h,\qquad
a_1=(v\cos\widetilde h-1)+iv\sin\widetilde h;
$$

for $-c$ they are conjugated. The preserved exact checker constructs
directed integer intervals at scale $S=2^{110}$. For each interval use the
integer midpoint $\lfloor(\mathrm{lo}+\mathrm{hi})/2\rfloor$.
Denote the four coefficient midpoints by $R_0,I_0,R_1,I_1$ and the
sine/cosine table midpoints at phase index $k$ by $S_k,C_k$, with indices
reduced modulo 8192. Define

$$
\begin{aligned}
k_0&=8i+4j+6,& k_1&=-16i-10j-13,\\
D_{ij}&=R_0C_{k_0}-s(t_i)I_0S_{k_0}
       +R_1C_{k_1}-s(t_i)I_1S_{k_1}.
\end{aligned}
\tag{24.18}
$$

Decode arm 1 on that entire cell if $D_{ij}\ge0$, and arm 0 otherwise.
Equations (24.17)–(24.18) and the exact interval recipes in the replay
specify a finite decoder; exact Bayes decoding is not needed for this
branch.

The cell average of $e^{2\pi i(mt+ny)}$ is its midpoint value times
$\operatorname{sinc}(\pi m/T)\operatorname{sinc}(\pi n/Y)$.
The bounds $|1-\operatorname{sinc}z|\le z^2/6$ and
$|\operatorname{sinc}z|\le1$ control its error. The replay verifies
$r_0(c)<3/2$ and $r_1(c)<11/10$. Since the action is constant in each
cell, the leading achieved improvement divided by $A$ is at least

$$
\begin{aligned}
&\frac{\sum_{i,j}|D_{ij}|}{2TYS^2}-10^{-22}\\
&\quad-\frac{\pi_{\rm upper}^2}{12}
 \left[\frac{3/2+4(11/10)}{T^2}
       +\frac{4(3/2)+25(11/10)}{Y^2}\right]
>\frac{519850}{10^6}.
\end{aligned}
\tag{24.19}
$$

To justify the sign even near a zero, the true signed midpoint value is
at least $|D_{ij}|/S^2$ minus its interval error, whether $D_{ij}$ is
positive, negative or zero. Each of the four coefficient intervals and
each used trigonometric interval has width less than $10^{-25}$.
Their factors have magnitude less than 2, so $10^{-22}$ strictly bounds
the resulting normalized gain error. The displayed sinc correction is
less than $7/10^6$. All $4,194,304$ integer summands are evaluated; there
is no sampling or floating-point quadrature. If $\gamma_s$ is this
decoder's full physical improvement, (24.11) and (24.19) give

$$
\gamma_s>A\left(\frac{519850}{10^6}-\epsilon\right).
\tag{24.20}
$$

### 24.5. Exact signed mechanical work for this same controller

Write $a=c/2$, $k=2\pi\sqrt K$, $s_1=L^5+L^{-5}$,
$v_{\rm work}=2\pi^2(s_1-K)$ and
$I(\zeta)=\int_a^\infty\sin(\zeta z)\phi(z)\,dz$.
The original common-arm law (14.4)/(23.4) is exactly

$$
(Z,t)\ \text{has density}\quad
\phi(z)\operatorname{wrapped}N(\sqrt Kz,s_1-K)(t).
\tag{24.21}
$$

For $x=+c$ the impulse work is positive exactly when $Z>-a$;
for $x=-c$ it is positive exactly when $Z<a$. Let $q_s$ be that
strict-positive-work probability under (24.16). In the notation of
(23.4), exact Fourier transformation gives

$$
\mathfrak d_1(t)=4\sum_{n\ge1}e^{-n^2v_{\rm work}}I(nk)\sin(2\pi nt).
$$

The series is absolutely convergent. Moreover,
$\int s(t)\sin(2\pi nt)\,dt=2/(\pi\ell)$ for $n=2\ell$ with
$\ell$ odd, and is zero otherwise. Consequently

$$
q_s=p_I+\frac12\int s(t)\mathfrak d_1(t)\,dt
   =p_I+\frac4\pi\sum_{\substack{\ell\ge1\\\ell\ {\rm odd}}}
          \frac{e^{-4\ell^2v_{\rm work}}I(2\ell k)}{\ell}.
\tag{24.22}
$$

The following strict inequality is analytic, not a subtraction of nearly
equal floating-point probabilities:

$$
0<q_s-p_I<10^{-20},\qquad \frac{p_I}{q_s}>1-2\cdot10^{-20}.
\tag{24.23}
$$

For $z\ge a>0$, $\sin(\zeta z)\ge\zeta z-(\zeta z)^3/6$ and
$|\sin(\zeta z)|\le\zeta z$ when $\zeta\ge0$. Gaussian tail
integration gives

$$
I(2k)\ge2k\phi(a)\left[1-\frac{4k^2(a^2+2)}6\right],\qquad
|I(2\ell k)|\le2\ell k\phi(a).
$$

The exact row bounds $k^2<175/432$ and $a^2<106929/64000$, proved in
§23 and checked independently here against (24.1), give

$$
1-\frac{4(175/432)(106929/64000+2)}6
=\frac{14377}{1658880}>\frac1{128}.
$$

For $v=v_{\rm work}>1$, the later odd harmonics relative to the first
exponential satisfy

$$
\sum_{\substack{\ell\ge3\\\ell\ {\rm odd}}}e^{-4(\ell^2-1)v}
\le\frac{e^{-32v}}{1-e^{-4v}}
<\frac{2^{-32}}{1-2^{-4}}<\frac1{128}.
$$

This proves positivity. In fact $v_{\rm work}>20$, $k<1$, $\phi(a)<1$
and $\pi>3$. Summing a larger geometric series in (24.22) gives

$$
|q_s-p_I|\le\frac83\frac{e^{-4v_{\rm work}}}{1-e^{-4v_{\rm work}}}
<\frac83\frac{2^{-80}}{1-2^{-80}}<10^{-20}.
$$

Since $p_I>1/2$, this also proves the ratio in (24.23). The exact
first-window/momentum correlation has been retained. The event is
$W>0$ for the physical impulse, not positive charge or an independent
Gaussian proxy. The attaining policy has at most one impulse, so this
is its actual total-work event. No such restriction is made on a
competitor.

### 24.6. All integrable independent schedules and simultaneous attainment

We give the unrestricted stopping argument explicitly. For any probability
densities $q_0,q_1$, prior $p$ and $g(p)=\min(p,1-p)$,

$$
0\le g(p)-\int\min((1-p)q_0,pq_1)
\le\min(p,1-p)\operatorname{TV}(q_0,q_1)
\le\tfrac12\operatorname{TV}(q_0,q_1).
\tag{24.24}
$$

For $p\le1/2$, the decrement equals
$\int[pq_1-(1-p)q_0]_+$, which is at most
$p\int(q_1-q_0)_+$. Exchange arms for $p\ge1/2$.

Fix any independent policy, including its entire infinite seed-prescribed
action sequence. Extend the experiment with unused fresh runs after its
stop; keep that same sequence on the extension. Conditional on the seed
and the completed history before purchase, the next action is fixed and
the next physical preparation is fresh. Thus the one-run version of
(24.24) bounds the conditional expected decrement of posterior Bayes
loss by $\rho_I$, uniformly in the posterior and the run index. The common
first window leaves the posterior unchanged, so the same assertion follows
by conditioning first on that window. An observed independent Haar readout
cannot increase this bound.

Let $\mathscr G_i$ contain the seed and $i$ completed records in the extended
experiment, $\pi_i=\mathbb P(h=1\mid\mathscr G_i)$ and $B_i=g(\pi_i)$.
The true finite-stratum likelihood is (13.11)–(13.12). The acquired length
is already in the record: common stopping/action indicators cancel, and
there is no additional marginal length likelihood. Put

$$
\Delta_i=B_{i-1}-\mathbb E[B_i\mid\mathscr G_{i-1}],
\qquad 0\le\Delta_i\le\rho_I.
$$

Only the conditional expected decrement is nonnegative; realized loss
differences can have either sign. Purchase-before-preparation gives
$\{\tau\ge i\}\in\mathscr G_{i-1}$. Finite telescoping therefore yields

$$
\frac12-\mathbb E_{\rm mix} B_{\tau\wedge n}
=\sum_{i\le n}\mathbb E_{\rm mix}
 [\mathbf1_{\tau\ge i}\Delta_i]
\le\rho_I\mathbb E_{\rm mix}(\tau\wedge n).
$$

Both original armwise means are finite, so $\tau<\infty$ almost surely
under both arms. Bounded convergence for $0\le B_i\le1/2$ and monotone
convergence for the counts give, for any terminal decoder of risk $r$,

$$
\frac12-r\le\frac12-\mathbb E_{\rm mix}B_\tau
\le\rho_I\frac{\mathbb E_0\tau+\mathbb E_1\tau}{2}
\le m\rho_I.
\tag{24.25}
$$

This is a deduction from both separate mean caps, not a replacement of
them by a new mixture constraint. It does not truncate a competitor at
its first kick or first positive contribution; it never uses or modifies
its work. The bound actually holds without chance restrictions and
therefore includes every original chance-feasible independent competitor,
with arbitrary adaptive acquisition, unbounded integrable stopping and
arbitrary infinite prescribed sequences. No uniform likelihood bound,
deterministic cap or exponential stopping moment is used in taking the
limit.

Now disclose an independent seed with three outcomes, of probabilities

$$
\theta=\frac{\alpha}{q_s},\qquad m-\theta,\qquad1-m.
\tag{24.26}
$$

These are exact real probabilities using the integral (24.22), not
rounded chance estimates. The first branch purchases one run, uses
(24.16) and the finite decoder (24.18), then stops. The second purchases
one passive run, uses its physical Bayes decoder, then stops. The third
stops at zero and guesses. Since $\alpha\le mp_I<mq_s$, the masses
are nonnegative. Each purchase is made before that fresh run. Thus
$\mathbb E_h\tau=m$ separately in both arms. Passive work is zero;
the common-arm law (24.21) gives the two exact total-work chances
$\theta q_s=\alpha$. This proves the four equalities in (24.4).

Let $\rho_0\ge0$ be the passive one-run improvement. Equations (24.3),
(24.20) and (24.23) imply

$$
\frac12-r(P)=\theta\gamma_s+(m-\theta)\rho_0
\ge\theta\gamma_s
>mA\frac{99999}{100000}(1-2\cdot10^{-20})
                    \left(\frac{519850}{10^6}-10^{-16}\right).
$$

Combining with (24.15) and (24.25),

$$
\begin{aligned}
\mathcal I_1(mw,\alpha)-r(P)
&>mA\left\{\frac{99999}{100000}(1-2\cdot10^{-20})
       \left(\frac{519850}{10^6}-10^{-16}\right)
       -\left(\frac{519802}{10^6}+10^{-16}\right)\right\}\\
&>mA\frac{4280149}{10^{11}}>\frac{mA}{25000}.
\end{aligned}
\tag{24.27}
$$

The last two inequalities are exact rational comparisons. Since
$\mathcal F_1\le r(P)$, they prove (24.4)–(24.5).
At $\alpha=mp_I$, continuity and compactness give a constant maximizer
of $\rho_I$. Use it for one run with seed probability $m$, otherwise stop
at zero, and decode by the physical Bayes rule. A nonzero constant action
$x$ has positive-work probability $\Phi(|x|/2)\le p_I$; at $x=0$ the
probability is zero. Hence both chances are at most $mp_I$, both means
are $m$, and its risk attains the lower bound (24.25). This proves
(24.6). $\square$

### 24.7. Provenance, exact replay and the open asymptotic

This is a repo-derived continuation. Its pending formalization is scoped through
[trureturing-requests #1121](https://github.com/the-omega-institute/trureturing-requests/issues/1121),
separately from this prose and replay certificate.
The model, OU covariance, reset convention, source authorship and
physical likelihood remain those of Definition 1.1, §6,
(13.11)–(13.12), (14.4), (15.7), (18.1)–(18.3), (21.4)–(21.6) and §23.
The exact main and continuation input blobs at the stated pin have
SHA256, respectively,
`7a50409297df96e9097609f2e858666c8291cec61c14ff5a5366e50920619a91` and
`abfa621b8919cefa5ce445710aa7382d9baa58539d4bceb2d75870ae9e2fa857`.
The earlier opportunity derivation incorporated in §23 has SHA256
`9965f2cdb03024fc6ab0f6298737c0b036e28ee68d93992203fad35c20fde262`;
its pinned published copy was checked byte for byte against the supplied
antecedent. The full author proof of this finite-row result, its exact
checker and its supplied output are preserved unchanged in
[the replay bundle](../../../replay/rotor-physical-gap-24/provenance.json).

The equal-prior TV identity and posterior-decrement principle are standard;
see the Reid–Williamson and controlled-sensing antecedents recorded in
§23.6. The thermodynamic antecedents of Sagawa–Ueda and Abreu–Seifert
recorded there also remain attributed. No new general principle or
literature-priority claim follows from this certificate. The specific
addition relative to the pinned manuscripts is the row-1 common-action
upper envelope, the explicit period-half controller with finite decoder,
its exact signed-work chance band and the strict original-risk comparison.

Run `python3 -B replay/rotor-physical-gap-24/check_exact.py` from the repository
root, or invoke that script by absolute path from any working directory.
Assertions must remain enabled. This portable adapter changes only source
acquisition, using bundled exact pinned bytes instead of local absolute
paths. It executes the preserved author's arithmetic and verifies the
input and author hashes. That arithmetic uses directed intervals at scale
$2^{110}$, exact rational operations, Machin's formula for $\pi$, the
$2\operatorname{atanh}(1/3)$ series for $\log2$, integer square roots,
alternating exponential bounds and sine/cosine Taylor bounds with explicit
remainders. It evaluates all decoder cells, the two scalar envelopes,
the full wrapped remainder and the final strict rational margin.

The original checker was independently executed with assertions enabled;
its output matched the supplied output byte for byte and its exit status
was zero. The separate
[independent replay](../../../replay/rotor-physical-gap-24/independent_replay.py)
uses fresh rational enclosures and exact $\mathbb Q(\sqrt2)$ arithmetic to
check the covariance/lattice identities, decoder phases, signed Fourier
projection, the actual constants behind the chance estimate and the final
margin. It also checks rational posterior decrements, finite adaptive
purchase trees and an exactly summable unbounded adaptive stop with an
infinite prescribed alternating schedule. Those probability illustrations
supplement the analytic proof (24.24)–(24.25); they do not enumerate all
physical policies. No Lean/kernel or official acceptance claim is made.

The result is at one finite admissible row, with
$A_1\approx5.66\cdot10^{-25}$. Letting $m\downarrow0$ gives a joint
vanishing-opportunity/chance family at that fixed row. It gives no
uniform-in-$j$ positive gap coefficient and no positive gap at fixed
$U>0$ as $j\to\infty$. The fixed-positive-$U$ inner scale
$\alpha=O(A_j^2[1+\log(1/A_j)])$, removal or sharpness of its logarithm,
and a positive large-$j$ fixed-$U$ optimal feedback gap remain open.
The explicit policy saturates all four original constraints; this does
not prove that an optimal multiplier for each saturated constraint is
positive or identify the optimal feedback policy.

## 追加锚（本行以下为增补区）

## 25. An explicit physical design interval and wider finite-row chance budgets

This section continues the actual row-1 experiment of §24 at fixed Theory
revision `013b719c03379627d4afb6152c666f40ed6ed67f`. It widens the
chance-budget region and proves stability on an explicit interval of the
original noise-design parameter. The physical experiment, authorship,
signed impulse work and observation boundary remain those of Definition
1.1 in the preceding manuscript and (18.2), (20.2), (23.1), (24.1)–(24.2).
Earlier manuscript bytes, numbering and claims are unchanged.

### 25.1. Original physical parameters, policies and the statement

Keep exactly

$$
L=1+\sqrt2,\quad L'=1-\sqrt2=-L^{-1},\quad g=4\pi^2,
\quad B=\frac{327}{100},\quad
b=\frac{B^2}{L\log2},\quad c=\sqrt b,\quad p=\Phi(c/2),
$$

$$
\kappa=\frac{8\log2}{gL},\quad K=\kappa L^{-2},\quad
A=e^{-4\pi^2\sqrt2},\quad w=A^2,\quad \delta=10^{-9}.
\tag{25.1}
$$

The row index is $j=1$. For each real $|s|\le\delta$, choose
$r_1=L e^s$ in the original covariance (3). Writing a lattice frequency
as $\xi=(m_{\rm lat},n)^{\mathsf T}$ avoids confusing it with the
opportunity parameter $m$ below. With
$z=-L(n-m_{\rm lat}L)$ and $z'=L^{-1}(n-m_{\rm lat}L')$, its covariance is

$$
\xi^{\mathsf T}\Sigma_s\xi
=e^sLz^2+e^{-s}L^{-1}(z')^2.
\tag{25.2}
$$

This is a design interval at row 1, not an interval of integer indices.
It embeds in the allowed moving-tie family by setting $r_j=L$ for $j\ge2$.
$A,w,K,b$ remain fixed throughout; the perturbed rows are not asserted to
remain exact two-mode ties. In particular the original scaled mean cap
$mw$ is exactly the unscaled mean cap $m$ under both arms.

Let $\mathcal I_s,\mathcal F_s$ denote the original independent and
feedback infima for this design. The unknown arm is fixed for the whole
experiment, with equal prior. Purchase precedes fresh preparation; a
purchased kick can use the actual first wrapped window. Stopping follows
completed runs and permits zero acquisitions. The independent disclosed
seed prescribes the entire infinite action sequence in $\mathcal I_s$;
acquisition and decoding remain arbitrarily adaptive. In $\mathcal F_s$
actions may also use past records and the actual current first window.
Under each $h=0,1$ separately require

$$
\mathbb E_h[w\tau]\le mw,\qquad \mathbb E_h\tau<\infty,
\qquad \mathbb P_h(W>0)\le\alpha,\qquad
W=\sum_{i\le\tau}(x_i^2+2x_iZ_i),\quad |x_i|\le c.
\tag{25.3}
$$

Momentum, realized work, real lifts and future windows remain latent.
The impulse is executed before either reset or continuation, and reset
energy is outside this impulse-work account. Every negative contribution
and later signed cancellation remains in $W$. Competitors have no
deterministic run cap, exponential stopping moment or first-activation
restriction.

**Theorem 25.1 (A uniform finite-row physical feedback gap).** For every
real $|s|\le10^{-9}$, every real $0<m\le1$, and every real

$$
\frac{2499}{2500}mp\le\alpha\le1,
\tag{25.4}
$$

there is one policy $P=P_{s,m,\alpha}$, common to both original arms,
with

$$
\begin{aligned}
\mathbb E_0\tau&=\mathbb E_1\tau=m,\\
\mathbb P_0(W>0)&=\mathbb P_1(W>0)=\min(\alpha,mq_s),\\
\mathcal I_s(mw,\alpha)-r(P)&>\frac{mA}{60000}.
\end{aligned}
\tag{25.5}
$$

Here $q_s$ is the exact physical chance (25.18), satisfying
$0<q_s-p<10^{-20}$. Consequently
$\mathcal I_s(mw,\alpha)-\mathcal F_s(mw,\alpha)>mA/60000>0$.
All four constraints in (25.3) are equalities throughout
$(2499/2500)mp\le\alpha\le mq_s$; above $mq_s$ the displayed policy
has chance slack. For every $\alpha\in[0,1]$,

$$
\mathcal I_s(mw,\alpha)\ge\frac12-m\rho_I(s),
\qquad
\mathcal I_s(mw,\alpha)=\frac12-m\rho_I(s)
\quad\hbox{if }\alpha\ge mp,
\tag{25.6}
$$

where $\rho_I(s)$ is the best full physical constant-action one-run
improvement, as in (23.3). The converse ranges over every integrable
independent stopping policy in (25.3), including rare arbitrarily long
branches. At $m=0$ both inequality risks are $1/2$. There is no positive
lower cutoff on $m$ in the strict result. The proof occupies §§25.2–25.7.

### 25.2. Actual Gaussian realization on the whole closed interval

Equation (25.2) implies the Loewner bounds

$$
e^{-\delta}\Sigma_0\preceq\Sigma_s\preceq e^\delta\Sigma_0.
\tag{25.7}
$$

Section 24 gives $\lambda_{\min}(\Sigma_0)>.08$ and $K<.011$.
Since $e^{-\delta}\ge1-\delta>.99$, the least eigenvalue of $\Sigma_s$
exceeds $.0792$. Choose $c_0=\log2$, $\sigma=1$, $\beta=1/2$ and
$\gamma=1/\sqrt K$. The actual OU integrals (2) give precisely $K$ and
$V/K=8\log2-4<1.6$. Therefore

$$
\lambda_{\min}(\Gamma_s)>.0792-1.6(.011)=.0616>.06,
\qquad \Gamma_s=\Sigma_s-VI.
$$

The two conditional covariance matrices given the pre-impulse momentum,
$\Sigma_s-K\operatorname{diag}(1,0)$ and $\Sigma_s-KI$, each have
least eigenvalue greater than $.0792-.011>.06$. The independent position
errors, nondegenerate $E_0$ and initial Haar angle in Definition 1.1
realize these matrices. Thus both physical arms and the exact regression
on $Z$ are retained, not merely a positive formal Fourier series.

Let $M_h^s(t,y;x)$ be the full normalized wrapped densities. Their
first marginal $f_s(t)>0$ is common to both arms and independent of $x$.
For a Borel selector $x(t)$ the selected density is exactly
$M_h^s(t,y;x(t))$: its $y$ integral is $f_s(t)$. No action likelihood is
appended. The independent initial Haar readout adds no arm information.

### 25.3. Refined common-action envelopes and useful passive information

At $s=0$ use precisely the unimodular map of (24.7),

$$
(m_{\rm lat},n)=(a-2d,2a-5d),\qquad q=a^2+d^2.
$$

Equations (24.8)–(24.11) give the full density difference
$2AG_x+R_x$, uniformly in every allowed $x,t,y$, with
$\|R_x\|_\infty/(4A)<\epsilon=10^{-16}$. Hence both a Bayes
improvement and a fixed signed-decoder improvement, after division by
$A$, differ from their leading calculations by less than $\epsilon$.
This bound remains valid after substituting a first-window selector.

Put $u=e^{-2gK}$, $v=u^5$, $h=4B\sqrt2/L^2$ and
$\widetilde h=5h/2$. For the common argument $\lambda=|x|/c$, let

$$
r(\lambda)^2=1+u^2-2u\cos(h\lambda),\qquad
z(\lambda)^2=1+v^2-2v\cos(\widetilde h\lambda).
$$

Unimodularity makes the leading constant-action improvement
$A Z(r,z)$, where

$$
Z(R,S)=\frac12\mathbb E|R\cos\theta+S\cos\phi|
\tag{25.8}
$$

for two independent uniform phases. It is nondecreasing in each
nonnegative coefficient, since the expectation is convex and even in
each coefficient. The following 102 envelopes cover every
$\lambda\in[0,1]$:

$$
\begin{array}{c|c}
[0,.9]&Z(r(.9),1+v)\\
[.9,.99]&Z(1+u,z(.99))\\
[i/10000,(i+1)/10000],\ 9900\le i\le9999
 &Z(r(i/10000),z((i+1)/10000)).
\end{array}
\tag{25.9}
$$

Indeed $.9h<\pi$, so $r$ increases on $[0,.9]$.
On $[.9,1]$, $2\pi<.9\widetilde h\le\lambda\widetilde h<3\pi$,
so $z$ increases. Finally $\pi<.99h\le\lambda h<2\pi$ on $[.99,1]$,
so $r$ decreases there. Directed intervals verify all these strict
endpoint inequalities. No separate action is chosen for either mode.

For $R>S>0$, integrating the first phase and expanding
$\sqrt{1-\zeta^2}+\zeta\arcsin\zeta$ gives

$$
Z(R,S)=\frac R\pi\left[1+\sum_{k\ge1}c_k m_k(S/R)^{2k}\right],
\quad
c_k=\frac{\binom{2k-2}{k-1}}{4^{k-1}(2k)(2k-1)},\quad
m_k=\frac{\binom{2k}{k}}{4^k}.
\tag{25.10}
$$

All coefficients are positive and at most one. With $t=(S/R)^2<1$,
the tail after term 60 is at most $t^{61}/(1-t)$. The exact checker
uses upper magnitude endpoints and a lower $\pi$ endpoint. Each
envelope is strictly less than $519758/10^6$, proving

$$
\frac{\rho_I(0)}A<\frac{519758}{10^6}+\epsilon.
\tag{25.11}
$$

For the passive action the leading magnitudes are $R=1-v>S=1-u>0$.
Retaining the first 12 positive terms of (25.10), using lower magnitude
endpoints and an upper $\pi$ endpoint, gives a value greater than
$3367/10000$. Monotonicity and the full wrapped error yield

$$
\frac{\rho_0(0)}A>\frac{3367}{10000}-\epsilon.
\tag{25.12}
$$

Keep the same controller $x(t)=c\operatorname{sign}(\sin(4\pi t))$
and the same $1024\times4096$ finite decoder (24.17)–(24.18), with
the exact coefficient recipes at scale $2^{110}$. Values at the finitely
many action zeros are immaterial. The unchanged §24 replay evaluates
all $4,194,304$ integer cells and its exact cell correction. Thus, with
$\gamma(0)$ this fixed decoder's full physical improvement,

$$
\frac{\gamma(0)}A>\frac{519850}{10^6}-\epsilon.
\tag{25.13}
$$

This is an attained finite-decoder improvement, not a claim that the
full-feedback optimizer is known.

### 25.4. A full wrapped-profile perturbation before maximization

In the same coordinates $z=a+d/L$, $z'=a-dL$. Set
$\mu=2\sqrt2$ and $C=g\mu/2=4\pi^2\sqrt2$, so $55<C<60$ and
$A=e^{-C}<10^{-24}$. The entire lattice satisfies

$$
Q_s=e^sLz^2+e^{-s}L^{-1}(z')^2,\quad Q_0=\mu q,
\quad |\partial_sQ_s|\le e^\delta\mu q,
\quad Q_s\ge e^{-\delta}\mu q.
$$

The exact Fourier coefficient in arm $h_{\rm arm}\in\{0,1\}$ is

$$
e^{-gQ_s/2}e^{-h_{\rm arm}gKm_{\rm lat}n}
e^{-2\pi i h_{\rm arm}n\sqrt Kx}.
\tag{25.14}
$$

The shift and arm attenuation are independent of $s$. At each of the
four $q=1$ frequencies, $m_{\rm lat}n=2$ or $10$, so attenuation is
at most one. Each coefficient derivative has magnitude at most
$Ce^\delta A e^{C(1-e^{-\delta})}<120A$, because
$1-e^{-\delta}\le\delta$ and $e^{61\delta}<2$.

For every point, $|m_{\rm lat}n|\le15q$ and $gK<2/5$, whence
$e^{-h_{\rm arm}gKm_{\rm lat}n}\le e^{6q}<1024^q$.
Using $e^{C(1-e^{-\delta})}<2$ and $e^\delta<2$ bounds the
sum of the $q\ge2$ derivatives by

$$
120\sum_{a^2+d^2\ge2}q(2048A)^q
<2400(2048A)^2<A.
$$

Multiplicity is included in this lattice sum. To justify the middle
inequality, (24.10) and $q\le2^{q-1}$ imply

$$
\sum_{a^2+d^2\ge2}qt^q
\le\frac12\sum_{a^2+d^2\ge2}(2t)^q<20t^2
\quad(2t\le.01).
$$

The same bound proves normal convergence of the derivative series.
The full derivative is $<480A+A<500A$, uniformly in $x,t,y$. Integrating
in $s$ gives on the whole closed interval

$$
\|M_h^s(\cdot,\cdot;x)-M_h^0(\cdot,\cdot;x)\|_\infty
\le500A|s|.
\tag{25.15}
$$

It is strict for $s\ne0$ and equals zero at $s=0$. Since the bound
already holds for every action and first window, it remains valid at
the same discontinuous Borel selector $x(t)$. The $L^1$ triangle
inequality and the factor $1/4$ in an improvement bound the displacement
of $\gamma,\rho_0,\rho_I$ by $250A|s|$. For $\rho_I$ take the
supremum after the action-uniform bound. There is no coupling of an
adaptive multirun work law in this step.

Combining with (25.11)–(25.13), throughout the closed design interval,

$$
\begin{aligned}
\rho_I(s)/A&<D:=519758/10^6+10^{-16}+250\delta,\\
\gamma(s)/A&>G:=519850/10^6-10^{-16}-250\delta,\\
\rho_0(s)/A&>P:=3367/10000-10^{-16}-250\delta.
\end{aligned}
\tag{25.16}
$$

In particular $G>D>P>0$. The fixed feedback decoder is not retuned.

### 25.5. Exact correlated first-window and signed-work law

Put $a=c/2$, $k=2\pi\sqrt K$ and

$$
S_s=(\Sigma_s)_{11}=e^sL^5+e^{-s}L^{-5},\qquad
v_s=2\pi^2(S_s-K),\qquad
I(\zeta)=\int_a^\infty\sin(\zeta z)\phi(z)\,dz.
$$

The actual common-arm joint law is exactly

$$
\phi(z)\operatorname{wrapped}N(\sqrt Kz,S_s-K)(t)\,dz\,dt.
\tag{25.17}
$$

For $+c$ the mechanical impulse has positive work iff $Z>-a$; for
$-c$ it has positive work iff $Z<a$. The signed joint tail density
$\mathfrak d_s(t)$ has Fourier coefficients
$-2i e^{-n^2v_s}I(nk)$, $n\ge1$, and hence the absolutely convergent
sine expansion $4\sum_{n\ge1}e^{-n^2v_s}I(nk)\sin(2\pi nt)$.
The integral of $\operatorname{sign}(\sin(4\pi t))\sin(2\pi nt)$
is $2/(\pi\ell)$ when $n=2\ell$ with positive odd $\ell$, and zero
otherwise. Both constant cap signs have unconditional chance $p$.
Consequently this same feedback controller has exact actual chance

$$
q_s=p+\frac12\int_{\mathbb T}
\operatorname{sign}(\sin(4\pi t))\mathfrak d_s(t)\,dt
=p+\frac4\pi\sum_{\substack{\ell\ge1\\\ell\ {\rm odd}}}
\frac{e^{-4\ell^2v_s}I(2\ell k)}\ell.
\tag{25.18}
$$

The correlation between first window and momentum is retained. For the
single-impulse attaining branch this is also its TOTAL-work event in
both arms; competitors are not restricted to one impulse.

Since $S_0=L^5+L^{-5}>80$, (25.7) gives $S_s>.99(80)$ and $v_s>20$.
The unchanged parameter bounds $k^2<175/432$, $a^2<106929/64000$
and Gaussian tail integration give

$$
I(2k)\ge2k\phi(a)\left[1-\frac{4k^2(a^2+2)}6\right],
\qquad |I(2\ell k)|\le2\ell k\phi(a).
$$

Here $\sin u\ge u-u^3/6$ for $u\ge0$ and
$\int_a^\infty z^3\phi(z)\,dz=(a^2+2)\phi(a)$. The bracket exceeds

$$
1-\frac{4(175/432)(106929/64000+2)}6
=\frac{14377}{1658880}>\frac1{128}.
$$

All later odd harmonics relative to the first exponential have absolute
sum bounded by
$e^{-32v_s}/(1-e^{-4v_s})<2^{-32}/(1-2^{-4})<1/128$.
This proves $q_s>p$ analytically. Using $k<1$, $\phi(a)<1$ and
$\pi>3$ gives the additional exact bound

$$
0<q_s-p<\frac83\frac{2^{-80}}{1-2^{-80}}<10^{-20},
\qquad \frac p{q_s}>1-2\cdot10^{-20}.
\tag{25.19}
$$

The latter follows from $p>1/2$. No nearby floating-point probabilities
are subtracted, and the seed denominator below is the exact real $q_s$.

### 25.6. Independent converse over all adaptive integrable acquisition

For densities $Q_0,Q_1$, prior $\pi$ and $b(\pi)=\min(\pi,1-\pi)$,
the conditional expected Bayes-loss decrement satisfies

$$
0\le b(\pi)-\int\min((1-\pi)Q_0,\pi Q_1)
\le\min(\pi,1-\pi)\operatorname{TV}(Q_0,Q_1)
\le\frac12\operatorname{TV}(Q_0,Q_1).
\tag{25.20}
$$

For $\pi\le1/2$, write the decrement as
$\int[\pi Q_1-(1-\pi)Q_0]_+\le\pi\int(Q_1-Q_0)_+$;
exchange arms otherwise. Condition on the disclosed independent seed,
fixing its entire infinite action sequence, and extend after stopping
by unused fresh runs with that sequence. Before each purchase, the
next action is fixed. Its full fresh two-window experiment has
$\operatorname{TV}/2\le\rho_I(s)$, so (25.20) applies directly to
every history and prior. No unconditional bound is applied after a
selected first window. The initial Haar readout only supplies independent
randomization; the common first marginal cannot update the arm posterior.

Let $\mathscr G_i$ contain the seed and $i$ completed extended records,
$\pi_i$ their true arm posterior, and $B_i=b(\pi_i)$. Common action
and stopping indicators cancel in the original stopped-transcript
likelihood (13.11)–(13.12). Length is already in the stopped record,
so no extra marginal-length likelihood is added. Set
$\Delta_i=B_{i-1}-\mathbb E_{\rm mix}(B_i\mid\mathscr G_{i-1})$.
Then $0\le\Delta_i\le\rho_I(s)$ and
$\{\tau\ge i\}\in\mathscr G_{i-1}$. Finite telescoping gives

$$
\frac12-\mathbb E_{\rm mix}B_{\tau\wedge n}
=\sum_{i\le n}\mathbb E_{\rm mix}
[\mathbf1_{\{\tau\ge i\}}\Delta_i]
\le\rho_I(s)\mathbb E_{\rm mix}(\tau\wedge n).
$$

Both armwise means are finite, so $\tau<\infty$ almost surely under
both arms. Bounded convergence of $B_{\tau\wedge n}$ and monotone
convergence of counts yield, for every decoder risk $r$,

$$
\frac12-r\le\rho_I(s)\frac{\mathbb E_0\tau+\mathbb E_1\tau}{2}
\le m\rho_I(s).
\tag{25.21}
$$

The final inequality is deduced from both original means, not a new
averaged constraint. Realized loss increments need not be nonnegative.
No unbounded-likelihood optional stopping, deterministic competitor
truncation or exponential moment is used. Work does not enter this
bound, so all later signed cancellations are allowed.

Uniform Fourier convergence gives continuity in a constant action on
$[-c,c]$, hence a maximizer of $\rho_I(s)$ exists. A disclosed seed
buys one run there with probability $m$ and otherwise stops at zero.
Both means are $m$ and risk is $1/2-m\rho_I(s)$. A nonzero constant
action has positive-work chance $\Phi(|x|/2)\le p$; at $x=0$ this
chance is zero. The policy is feasible for $\alpha\ge mp$, proving
the equality in (25.6). The passive value is likewise exactly
$1/2-m\rho_0(s)$ for every $0\le m\le1$.

### 25.7. A common feasible policy and the exact strict margin

Set $\theta=\min(\alpha/q_s,m)$. A disclosed three-outcome seed has
masses $\theta$, $m-\theta$, $1-m$. On the first branch purchase one
run, use the unchanged §24 feedback controller and finite decoder,
then stop. On the second purchase one passive run and use its actual
Bayes decoder. On the third stop at zero and guess with error $1/2$.
All masses are nonnegative and purchases precede fresh preparation.
In each arm the mean is $m$. The latter two branches have $W=0$;
(25.18) gives the exact two work chances
$\theta q_s=\min(\alpha,mq_s)$.

For $t=\theta/m$, (25.4) and (25.19) imply

$$
t\ge t_{\min}:=\frac{2499}{2500}(1-2\cdot10^{-20}).
$$

The attained improvement is exactly
$\theta\gamma(s)+(m-\theta)\rho_0(s)$. Equations (25.16),
(25.21) and $G>P$ give

$$
\begin{aligned}
\mathcal I_s(mw,\alpha)-r(P)
&\ge m[t\gamma(s)+(1-t)\rho_0(s)-\rho_I(s)]\\
&>mA[tG+(1-t)P-D]\\
&\ge mA[t_{\min}G+(1-t_{\min})P-D]
>\frac{mA}{60000}.
\end{aligned}
\tag{25.22}
$$

The last comparison is exact rational arithmetic:

$$
t_{\min}G+(1-t_{\min})P-D
=\frac{45599999999499990846163}{2500000000000000000000000000}
>\frac1{60000}.
\tag{25.23}
$$

Every $m>0$ preserves strictness. Since $\mathcal F_s\le r(P)$,
this completes Theorem 25.1. At $s=0$, the downward strip width from
$mp$ is $.0004mp$, forty times the $.00001mp$ certified in §24.
This wider-region bound does not supersede §24's stronger numerical
gap on its narrower original region. $\square$

### 25.8. Exact feasibility frontiers and remaining scope

For this three-branch family before capping $\theta$ at $m$, its
improvement exceeds the universal independent opportunity envelope iff

$$
\frac{\alpha}{mq_s}>t_{\rm crit}(s)
:=\frac{\rho_I(s)-\rho_0(s)}{\gamma(s)-\rho_0(s)}.
\tag{25.24}
$$

The denominator is positive because
$\gamma(s)>\rho_I(s)\ge\rho_0(s)$. The certified bounds give
$t_{\rm crit}(s)<(D-P)/(G-P)<t_{\min}<1$. This is a threshold for
this mixture versus the envelope, not a characterization of optimal
feedback risk below it.

There is separately a sharp equality-feasibility obstruction for the
independent class. For every finite physical path,
$\mathbf1_{\{W>0\}}\le\sum_{i\le\tau}
\mathbf1_{\{x_i^2+2x_iZ_i>0\}}$, with cancellations retained.
Conditional at purchase, the independent action is fixed before fresh
momentum, with positive-contribution chance at most $p$. Tonelli gives,
separately in each arm,

$$
\mathbb P_h(W>0)\le p\mathbb E_h\tau\le mp.
\tag{25.25}
$$

Constant cap zero/one mixtures of probability $\alpha/p$ attain both
chances exactly for $0\le\alpha\le mp$. Thus the independent exact
chance equalities are feasible iff $\alpha\le mp$. Our feedback policy
also attains both means and both chances on the nonempty additional
interval $mp<\alpha\le mq_s$, where independent exact equality is
impossible. The risk theorem compares the original nonempty
chance-INEQUALITY classes, rather than an empty equality class.

The full feedback equality frontier from §23 remains exact for the
perturbed physical law:
$p_F(s)=p+(1/2)\int|\mathfrak d_s(t)|\,dt$.
The cap-sign selector maximizing that signed joint tail proves
attainability, and the same pathwise union bound gives necessity under
all integrable stopping. Here only $q_s\le p_F(s)$ is needed; our
controller need not maximize work chance.

Letting $m\to0$ gives an arbitrary joint vanishing-opportunity/chance
family in this finite-row region, including $m$ smaller than every
power of $A$. The result proves no interval of integer rows, no optimal
full-feedback policy, and no macroscopic gap. The fixed-positive-$U$,
large-$j$ inner scale $\alpha=O(A_j^2[1+\log(1/A_j)])$, logarithmic
sharpness and a positive fixed-$U$ asymptotic feedback gap remain open.

### 25.9. Attribution, independent audit and portable exact replay

This is a repo-derived continuation of the original physical rotor
model. Definition 1.1 and the source discussion in §6 of the preceding
manuscript retain their original authorship and attribution. Classical
Gaussian periodization, Bayes-risk decrements, controlled sensing and
feedback thermodynamics remain antecedents, rather than sources of
this new finite-row constant certificate. No global priority claim or
settlement of a separately stated external conjecture is made.

The [original derivation](../../../replay/rotor-design-chance-25/author/proof.txt)
and [original extension checker](../../../replay/rotor-design-chance-25/author/check_extension.py)
retain their audited bytes. The [independent audit](../../../replay/rotor-design-chance-25/audit.txt)
identified one endpoint display correction: the original derivation's
(18) must use a non-strict inequality when $s=0$. Equation (25.15)
incorporates that correction; it changes no theorem or constant.
The [exact correction](../../../replay/rotor-design-chance-25/proof-correction.diff)
is retained alongside the original. The independent calculation uses
fresh rational directed intervals and imports no author code.

Run with Python 3, assertions enabled and no numerical dependencies:

```sh
python3 -B replay/rotor-design-chance-25/check_exact.py
python3 -B replay/rotor-design-chance-25/independent_check.py
```

The first checks the pinned input hashes, runs the unchanged portable
§24 replay, and executes the extension's unchanged arithmetic with only
its input locations adapted. It verifies the 102 common-action envelopes,
12-term passive lower bound, physical design/chance constants and final
rational margin. The accepted §24 bundle is reused by relative path;
its older pre-§24 source pin is distinguished from the new frozen
through-§24 input. All $4,194,304$ decoder cells were replayed natively
in the independent audit with one computational thread. The original
§24 independent replay was also executed successfully. Their stdout
matched their references byte for byte. The fresh extension check
independently verified the scalar intervals and exact margins.

The analytic arguments (25.14)–(25.21) and (25.25) carry the continuum
and arbitrary integrable-stopping quantifiers. Finite arithmetic examples
do not enumerate all physical policies. Native source intake registers
this prose as outstanding claims; it supplies no Lean/kernel proof,
frozen coverage or new official mathematical acceptance.

## 追加锚（本行以下为增补区）

## 26. Finite total feedback mass and a physical growing-depth coefficient

This append uses Theory revision `69a89706fff14ae184c2e42d11af1789b3400ea7`.
It resolves the ideal boundedness question left in main §11.5 and transfers
the limiting mass to a genuinely growing physical suffix. It returns to
the deterministic-cap experiment of main §§9–11. The row-1 completed-run
mean-acquisition theorem in §25, published in Theory PR #1226, is a
different result. Its hypotheses, constants and equality frontiers remain
unchanged. No earlier manuscript bytes or claim numbers are replaced.

### 26.1. The original experiment and the finite-mass theorem

Use main Definitions 1.1–1.2 with the exact-tie design of §9. Fix
$0<U<T$ (in particular $U=1/2$), independently of the row index, and put

$$
L=1+\sqrt2,\quad B=3.27,\quad \eta=2^{-L^2},\quad
A_j=e^{-4\sqrt2\pi^2j},\quad w_j=A_j^2,\quad
M_j=\lfloor U/w_j\rfloor,\quad b=B^2/(L\log2).
\tag{26.1}
$$

Every policy executes exactly $M_j$ fresh physical runs. Both wrapped
windows of every run, including passive second windows, reach the decoder.
The current first window is read before selecting $|x_i|\le\sqrt b$.
Momentum and realized work are latent; work is counted before the arm-0
reset. The disclosed independent seed and all observations are available.
For each arm separately the original constraint is

$$
W=\sum_{i=1}^{M_j}(x_i^2+2x_iZ_i),\qquad
\mathbb P_h(W>0)\le\alpha,\quad h=0,1,\quad 0<\alpha\le\tfrac12.
\tag{26.2}
$$

Here $Z_i$ is the actual normalized pre-impulse momentum. All signed
cancellations remain in $W$; $W=0$ is uncharged. Write $R_j^{(m)}$ for
the class whose seed fixes its first $M_j-m$ actions and whose last $m$
actions are causal, optimizing its own prefix and initial mixture, as in
§11. Thus $R_j^{(0)}=R_j^{\mathrm{ind}}$ and
$R_j^{(M_j)}=R_j^{\mathrm{fb}}$. Equality variants require both separate
probabilities in (26.2) to equal $\alpha$.

For independent Haar $u,v$, retain the *single common action* in both modes:

$$
\begin{gathered}
a(\theta)^2=5/4-\cos\theta,\qquad
a_1(\theta)^2=1+\eta^2-2\eta\cos(L\theta),\\
D_\theta=2a(\theta)\cos(2\pi u)+2a_1(\theta)\cos(2\pi v),\qquad
I(\theta)=\mathbb E D_\theta^2,\quad d=I(\theta_*),\\
r_\theta(s)=\tfrac12(\mathbb E|s+D_\theta|-|s|),\quad V_0=0,\quad
V_n(s)=\max_{0\le\theta\le B}\{r_\theta(s)+\mathbb EV_{n-1}(s+D_\theta)\},\\
J_n=\int_{\mathbb R}V_n(s)\,ds-nd/2,\qquad
V_n^*(s)=\tfrac12\left(\mathbb E\left|s+\sum_{i=1}^nD_{\theta_*,i}\right|-|s|\right),\\
\phi_d(z)=\frac{e^{-z^2/(2d)}}{\sqrt{2\pi d}},\qquad
f(S)=\frac{e^{-S/8}}{\sqrt{2\pi S}}.
\end{gathered}
\tag{26.3}
$$

The starred increments are iid; $\theta_*$ is the unique variance
maximizer certified in §9. These are exactly the quantities in (11.18).

**theorem 26.1 (Finite mass and its scaled profile).** For the original
action family (26.3),

$$
0<J_1<J_2<\cdots<J_\infty<\infty,\qquad
\sqrt n\,[V_n(\sqrt n\,z)-V_n^*(\sqrt n\,z)]
\longrightarrow J_\infty\phi_d(z)\quad\hbox{in }L^1(\mathbb R,dz).
\tag{26.4}
$$

Proof. Strict increase is the earlier fixed-depth hierarchy theorem;
boundedness is the additional assertion proved here. The common laws are
centered, symmetric and supported in $[-H,H]$, with $H<5.04$. The §9
interval certificate and the exact Haar moments give, for finite constants
$c_0>0,C_0$, throughout $[0,B]$,

$$
\begin{gathered}
d-I(\theta)\ge c_0|\theta-\theta_*|^2,\qquad
|m_4(\theta)-m_4(\theta_*)|\le C_0|\theta-\theta_*|,\\
I=2(a^2+a_1^2),\quad m_4=6(a^4+a_1^4)+24a^2a_1^2,\quad
\kappa_4=m_4(\theta_*)-3d^2=-6(a_*^4+a_{1,*}^4).
\end{gathered}
\tag{26.5}
$$

For example $c_0=1/2000,C_0=60$ work. On $[\pi,B]$, $I''<-1.57$;
the maximizer lies in $(3.22648,3.22650)$. For $\theta\le\pi$ the
global deficit exceeds $.00565660>B^2/2000$: use the certified gap on
$[0,2\pi/L]$ and increase on $(2\pi/L,\pi)$. Direct differentiation
bounds $|m_4'|<57.497<60$. These are uniform action estimates.

Take the even probability density $h_0(s)=2/[\pi(1+s^2)^2]$, of variance
one, and set $h_t=h_0*\phi_{dt}$ and
$\psi_t(s)=\mathbb E|s+Y+\sqrt{dt}N|$, with independent $Y\sim h_0$,
$N\sim N(0,1)$. Here $\phi_{dt}$ denotes the centered Gaussian density
of variance $dt$. Then

$$
\psi_t''=2h_t,\qquad \partial_t\psi_t=(d/2)\psi_t'',\qquad
\int_{\mathbb R}(\psi_t-|s|)\,ds=1+dt.
\tag{26.6}
$$

Put $L_t=\log(t+2)$ and $\rho_t=\sqrt{L_t/t}$. For $t\ge2$ and
$0\le k\le8$, the following *relative* estimate holds on the whole line:

$$
|h_t^{(k)}(s)|\le C_k\rho_t^k h_t(s).
\tag{26.7}
$$

Indeed $1+s^2\le2[1+(s-z)^2](1+z^2)$ yields
$h_0(s-z)\le4(1+z^2)^2h_0(s)$ and, by the reverse inequality integrated
over $|z|\le1$, $h_t(s)\ge c t^{-1/2}h_0(s)$. Differentiate the
Gaussian in the convolution and split at $|z|=R\sqrt{tL_t}$.
Inside, its Hermite polynomial is bounded by $C_kL_t^{k/2}$. Outside,
the ratio of the unscaled integral to $h_t(s)$ is bounded by

$$
Ct^{5/2}\int_{|v|>(R/\sqrt d)\sqrt{L_t}}
(1+|v|)^{k+4}\phi_1(v)\,dv.
$$

A fixed sufficiently large $R$ makes this bounded for every $k\le8$.
Multiplication by $(dt)^{-k/2}$ proves (26.7). Integrating the logarithmic
derivative compares $h_t(s+u)$ with $h_t(s)$ for bounded $u$. The heat
equation similarly compares $h_{t+v}$ and $h_t$ for bounded $v$ at large
$t$. Thus all ensuing Taylor estimates are relative and uniform even in
the far tails. The smoothing density has finite variance.

For sufficiently large $t$ define the fourth-cumulant correction

$$
F_t=\psi_t+\frac{\kappa_4}{24}t\psi_t^{(4)}.
\tag{26.8}
$$

Since $F_t''=2h_t+(\kappa_4/12)t h_t^{(4)}$ and
$t\rho_t^4=L_t^2/t\to0$, we have $F_t''\ge h_t>0$. Its slopes at the
two infinities are $\pm1$ and $F_t-|s|\to0$. Integration by parts shows
that $F_t''/2$ is an even probability density of variance $1+dt$; the
correction has zero mass and second moment. Consequently

$$
F_t\ge|s|,\quad \int(F_t-|s|)=1+dt,\quad
|F_t^{(k)}|\le Ch_t\rho_t^{k-2}\quad(k=2,4,6).
\tag{26.9}
$$

The polynomial tails justify those integrations. The heat equation gives
$\partial_tF_t=(d/2)F_t''+(\kappa_4/24)\psi_t^{(4)}$,
$\partial_{tt}F_t=(d^2/4)F_t^{(4)}+(\kappa_4d/24)\psi_t^{(6)}$, and
$\partial_{ttt}F_t=O(h_t\rho_t^4)$. Time Taylor expansion therefore gives

$$
F_{t+1}=F_t+\frac d2F_t''+\frac{m_4(\theta_*)}{24}F_t^{(4)}
+O(h_tL_t^3/t^2).
\tag{26.10}
$$

Here replacing $\psi_t^{(4)}$ by $F_t^{(4)}$ costs
$O(h_t t\rho_t^6)$, and $(\kappa_4+3d^2)/24=m_4(\theta_*)/24$.
This cancellation removes the nonsummable fourth-order relative error.
For $Tg(s)=\max_\theta\mathbb Eg(s+D_\theta)$, spatial Taylor expansion
through degree five, symmetry and bounded support give uniformly

$$
\mathbb EF_t(s+D_\theta)
=F_t+\frac{I(\theta)}2F_t''+\frac{m_4(\theta)}{24}F_t^{(4)}
+O(h_t\rho_t^4).
$$

Writing $\delta=|\theta-\theta_*|$, its possible advantage over (26.10)
is bounded, before the remainders, by

$$
-\frac{c_0}2\delta^2F_t''+\frac{C_0}{24}\delta|F_t^{(4)}|
\le C\frac{(F_t^{(4)})^2}{F_t''}\le Ch_t\rho_t^4.
$$

Also $\partial_tF_t\ge c_1h_t>0$ for large $t$. Time comparability now
absorbs the error into a summable increment: for a fixed finite $C_1$,

$$
TF_t\le F_{t+1+\epsilon(t)},\qquad
\epsilon(t)=C_1\log(t+2)^3/t^2\le1.
\tag{26.11}
$$

Choose $t_0$ large enough that this holds and $\epsilon$ decreases.
Let $t_{n+1}=t_n+1+\epsilon(t_n)$. Then $t_n\ge t_0+n$ and
$t_n-n\le t_0+\sum_{k\ge0}\epsilon(t_0+k)=:C_2<\infty$.
Since $|s|+2V_n=T^n|s|$, monotonicity and (26.9) imply

$$
|s|+2V_n(s)\le F_{t_n}(s),\qquad
J_n\le[1+d(t_n-n)]/2\le(1+dC_2)/2.
\tag{26.12}
$$

Together with the previously proved strict hierarchy this gives finite
$J_\infty$. Strictness can also be seen from support endpoints: if
$S_*=2(a_*+a_{1,*})$ and $S_{\max}=\max_\theta2(a+a_1)$, the cap has
$S_B>S_*$. On $S_*+(n-1)S_{\max}<|s|<S_B+(n-1)S_{\max}$ it gives
strict advantage over the fixed $\theta_*$ continuation; for $n=1$ the
same assertion uses $r_B>r_*$. Hence every mass increment is positive.

For the profile, let $P_*g(s)=\mathbb Eg(s+D_{\theta_*})$ and
$e_k=V_k-r_{\theta_*}-P_*V_{k-1}\ge0$. These functions are continuous,
integrable and compactly supported. Translation invariance gives exactly

$$
\int e_k=J_k-J_{k-1},\quad J_0=0,\qquad
V_n-V_n^*=\sum_{k=1}^nP_*^{n-k}e_k,\qquad
\sum_{k\ge1}\|e_k\|_1=J_\infty.
\tag{26.13}
$$

The fixed increment has an absolutely continuous nonlattice law with
characteristic function $\chi(t)=J_0^{\mathrm{Bes}}(2a_*t)
J_0^{\mathrm{Bes}}(2a_{1,*}t)=O((1+|t|)^{-1})$. Splitting each cosine
integral near its stationary points proves this decay. Near zero,
$\chi(t)=1-dt^2/2+O(t^4)$, and $|\chi(t)|<1$ off zero. Fourier inversion
for sufficiently many convolutions proves the density CLT: in the scaled
Fourier integral use an integrable Gaussian bound near zero, an
$O(\sqrt n\,\rho^n)$ compact-annulus bound, and an
$O(\sqrt n\,R(C/R)^n/(n-1))$ bound beyond a fixed large $R>C$.
Thus scaled densities converge uniformly; tightness upgrades this to
$L^1$. Translation continuity then yields, for each fixed $k$,
$\sqrt n(P_*^{n-k}e_k)(\sqrt n\,z)\to(\int e_k)\phi_d(z)$ in $L^1$.
The scaled tail $k>K$ has norm at most $J_\infty-J_K$; the omitted
Gaussian mass has the same bound. First let $n\to\infty$, then
$K\to\infty$, proving (26.4), including convergence of total mass.
This is a profile of the value difference, not a controlled-trajectory CLT.

### 26.2. A diagonal with actual signed-work attainment

**theorem 26.2 (Budget-uniform physical growing depth).** There is a
deterministic integer sequence $m_j\to\infty$, independent of $\alpha$,
with $m_j\le j=o(M_j)$ eventually, such that, for inequalities or both
exact equalities in (26.2),

$$
\sup_{0<\alpha\le1/2}\left|
\frac{R_j^{\mathrm{ind}}-R_j^{(m_j)}}{\alpha w_j}-K_\infty(U)
\right|\longrightarrow0,\qquad K_\infty(U)=\tfrac12 f(dU)J_\infty>0.
\tag{26.14}
$$

Finite-menu causal physical policies attain this coefficient. It strictly
exceeds $f(dU)J_r/2$ for every fixed $r$. For every diverging integer
$q_j\le M_j$, including $q_j=M_j$,

$$
\liminf_{j\to\infty}\inf_{0<\alpha\le1/2}
\frac{R_j^{\mathrm{ind}}-R_j^{(q_j)}}{\alpha w_j}\ge K_\infty(U).
\tag{26.15}
$$

Proof. The credited fixed-depth Theorem B in the preserved
[joint-depth proof](../../../replay/rotor-growing-depth-26/inputs/fixed-depth-proof.txt)
states, for every fixed $r$, both budget versions satisfy uniformly in
$0<\alpha\le1/2$ the expansion
$(R_j^{\mathrm{ind}}-R_j^{(r)})/(\alpha w_j)=k_r+o_r(1)$, where
$k_r=f(dU)J_r/2$, with finite-menu attainment. Its local kernel is the
actual conditional wrapped Gaussian density, divided by its common first
marginal. Conditional Bellman induction gives
$b_{j,r}(A_js)=A_jV_r(s)/2+o_r(A_j)$ on a fixed decision band. The
deterministic-prefix local limit and its uniform $O(A_j)$ band-mass bound
give $o_r(w_j)$ after integration. The limiting prefix density at zero
is $f(dU)$; there is no extra mixture factor. Its branchwise converse
handles large prefix charge, small positive charge, and a first rare
nonzero request separately before averaging the two real work budgets.
Those fixed-$r$ bounds are not asserted uniformly at unrestricted depth.

For each positive $r$ choose deterministic thresholds $N_r$, strictly
increasing and at least $r$, so for every $j\ge N_r$: both normalized
optima differ from $k_r$ by at most $1/r$, uniformly over all budgets;
a finite-menu attaining policy differs by at most $2/r$; $M_j\ge j$;
and its deterministic prefix has charge at least $\rho M_j/2$ for fixed
$\rho>0$. These are eventual fixed-$r$ properties. Choose thresholds,
prefixes and menus before $\alpha$, and set

$$
m_j=\max\{r\le j:N_r\le j\},\quad\max\varnothing=0.
\tag{26.16}
$$

Then $m_j\to\infty$ and the left side of (26.14) is at most
$1/m_j+|k_{m_j}-K_\infty|$. Every slower diverging depth $r_j\le m_j$
also has $N_{r_j}\le j$. Taking $r_j=\min(q_j,m_j)$ and using nesting
proves (26.15). This is an actual diagonal, with no effective polynomial
growth modulus and no insertion of a growing depth into a fixed-depth
remainder. No law for every $m_j=o(M_j)$ follows.

For clarity, the attaining controller starts from an exact independent
maximizing schedule and replaces its last $r$ actions by the exact
conditional observation recursion. At log odds $\ell$ and the observed
first window $t$, a finite-menu argmax selects $x$ to maximize

$$
D_j(\ell,t,x)+\mathbb E_{\mathrm{pred}}b_{j,r-1}(\ell+X),\quad
D_j=\min(1-p,p)-\int\min((1-p)p_0^x,p p_1^x),\quad
p=\frac{e^\ell}{1+e^\ell},\quad X=\log(p_1^x(Y_2\mid t)/p_0^x(Y_2\mid t)).
\tag{26.17}
$$

The densities are the exact physical conditional densities. Menus contain
zero and the reference suffix actions and refine the compact kick range;
continuity gives a finite mesh with the required integrated accuracy.
Ordered tie-breaking is measurable. The Haar phases in (26.3) enter only
in a limit; no window is added or independently resampled. Activate the
entire modified branch with disclosed seed probability $\alpha$, passive
otherwise. Its actual arm costs are $\alpha H_h\le\alpha$ separately.

On a complete transcript, actions are fixed and main (11.12) compares
latent momentum with product standard Gaussians by a product of mean-one
tilts $1+O(A_j)$. Second and reciprocal moments stay bounded because
$M_jw_j$ stays bounded. Reference work is $N(Q,4Q)$ for $Q>0$; at $Q=0$
it is exactly zero. Cauchy–Schwarz and $Q\ge\rho M_j/2$ yield, in each
actual arm, $1-Ce^{-cM_j}\le H_h\le1$, uniformly over the adapted
suffix. This retains all work signs and first-window/momentum dependence.

For exact saturation label $H_{\rm lo}\le H_{\rm hi}$. An auxiliary
branch is passive until its last kick, a fixed nonzero $x_0$ triggered by
completed passive-prefix odds favoring arm lo by a fixed positive margin.
The trigger ignores the last first window but that window is recorded.
Since $|X|\le C_XA_j$, the terminal decision is fixed there for large $j$;
the auxiliary branch has exactly the passive risk. Fresh last momentum
gives actual costs $F_h=\mathbb P_h(\mathrm{trigger})\Phi(|x_0|/2)$.
Exact likelihood tilting and the passive prefix normal limit give
$F_{\rm lo}-F_{\rm hi}\ge c_*>0$. Set

$$
u=\frac{H_{\rm hi}-H_{\rm lo}}{F_{\rm lo}-F_{\rm hi}},\qquad
H'=H_{\rm hi}+uF_{\rm hi}=H_{\rm lo}+uF_{\rm lo}.
\tag{26.18}
$$

Use seed probabilities $\alpha/H'$, $u\alpha/H'$ and the remainder for
main, auxiliary and passive branches. They are probabilities for every
$\alpha\le1/2$ at large $j$, since $u=O(e^{-cM_j})$ and
$H'=1+O(e^{-cM_j})$. Both actual arm chances equal $\alpha$ exactly.
Risk changes by $O(\alpha e^{-cM_j})=o(\alpha w_j)$, uniformly even
below every power of $A_j$. The auxiliary branch uses only one controlled
final boundary and stays in the same suffix class. Every branch still
executes $M_j$ runs. No mean-acquisition budget from §25 is imported.

### 26.3. The unrestricted upper remains outstanding

Put $\Delta_j(\alpha)=R_j^{\mathrm{ind}}-R_j^{\mathrm{fb}}$. Main (8.2)
gives $\Delta_j\le\alpha[G_j(\min(U_j,T_j))-G_j(U_j)
+C_+A_j\sqrt{1+j}]$. Since $U<T$, eventually $U_j\le T_j$, so

$$
0\le\Delta_j(\alpha)\le C_+\alpha A_j\sqrt{1+j},\qquad
\liminf_j\inf_{0<\alpha\le1/2}\frac{\Delta_j(\alpha)}{\alpha w_j}
\ge K_\infty(U).
\tag{26.19}
$$

A uniform $O(\alpha w_j)$ unrestricted upper, a matching $K_\infty$
upper and a limit of $\Delta_j/(\alpha w_j)$ remain open. Small-prefix
charge and rare intervention branches require a new microscopic physical
converse. Finite ideal mass alone supplies none of these upper statements.

**proposition 26.3 (Strict obstruction to the raw full-depth substitution).**
At $\ell=0$, the full active physical continuation satisfies
$b_{j,M_j}(0)\to\Phi(z)-1/2$, $z=\sqrt{dU}/2$, by main §8.1; a fixed
maximal-rate schedule already attains this limit. In contrast §11.5 gives
$(A_j/2)V_{M_j}(0)\to z/\sqrt{2\pi}$. Their limiting discrepancy is

$$
\delta(U)=\frac1{\sqrt{2\pi}}\int_0^z(1-e^{-t^2/2})\,dt>0.
\tag{26.20}
$$

Proof. Use $|s|+2V_m(s)=\sqrt{2dm/\pi}+O(1)$ at $s=0$ and the exact
physical normal limit. Subtract the two limits and integrate the Gaussian
density. At $U=1/2$, $6.4888<d<6.4890$ implies $.9<z<1$;
$1-e^{-t^2/2}\ge t^2/4$ on $[0,1]$ and $\sqrt{2\pi}<3$ give
$\delta(1/2)>.9^3/36=81/4000>1/50$. Disclosed activation with probability
$\alpha$, passivity otherwise, satisfies both actual work inequalities
and multiplies the discrepancy by $\alpha$. Eventually the raw error
exceeds $.02\alpha$, uniformly over positive budgets. Thus the uncentered
local expansion cannot be extended uniformly to full depth. This does
not exclude a future correctly centered unrestricted coefficient.

### 26.4. Provenance, replay and formalization scope

This is repo-derived research, with original physical-model attribution
retained in main §6. The earlier last/two-boundary comparison and the
fixed-depth hierarchy retain their separate authorship; literal PR #1226
is §25's row-1 mean-acquisition theorem. No matrix holonomy is identified
with a scalar rotor readout, and no new literature-priority claim is made.

The [author proof](../../../replay/rotor-growing-depth-26/author/proof.txt)
and [independent analytic approval](../../../replay/rotor-growing-depth-26/audit/review.txt)
are preserved unchanged from separate supplied author and audit attempts.
The preparation is one subsequent source-editing attempt, with no new
oracle, delegation or additional review vote. The ordinary analytic proof
is relative to the explicitly credited physical Fourier/local-limit inputs.
Run `python3 -B replay/rotor-growing-depth-26/check_exact.py` from the
published repository. Its pinned-source adapter and receipts preserve
the exact moments, heat cancellation, summable envelope, interval constants,
physical covariance/phase mapping and two-arm correction algebra.

These small replays do not simulate huge rows, enumerate policies or prove
the analytic supremum estimates by a grid. No numerical $J_\infty$,
convergence rate, effective $N_r$, Lean/kernel verification, frozen coverage
or new official mathematical acceptance is claimed. The formalization
target remains [Requests #1121](https://github.com/the-omega-institute/trureturing-requests/issues/1121).
Native `generic-v1` ingestion must register the new statements as outstanding;
source preparation and independent analytic approval do not settle them.

## 追加锚（本行以下为增补区）

## Continuation to finite-row physical centers

The deterministic-cap rotor analysis following §26 continues in
[Continuation II, §27](ROTOR_JOINT_RARE_SIGNED_WORK_FEEDBACK_CONTINUATION_II.md#27-cost-relative-localization-and-a-finite-row-physical-center).
It retains the signed-work localization, corrects the limiting-kick center,
and leaves the adaptive microscopic upper outstanding.

## 追加锚（本行以下为增补区）
