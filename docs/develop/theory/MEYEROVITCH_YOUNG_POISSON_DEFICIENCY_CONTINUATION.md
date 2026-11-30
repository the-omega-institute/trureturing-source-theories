# Assignment bounds and coupled rotation in a primitive graph game · Poisson deficiency continuation

> This continuation uses the generic-v1 atomizer. Published chapters are append-only, with corrections and extensions placed after the final append anchor. Section numbering continues the original volume.

## 35. Joint finite-horizon Poisson deficiency below the square-root cap

This appendix continues §§31–34 of *Assignment bounds and coupled rotation in a primitive graph game*. Those sections establish the explicit finite placement and parsing formulas for the one-loop witness, and §34 computes the exact slope of the iterated first-order limit. Here we prove a joint limit at growing cap and finite physical horizon. The offline graph game of Meyerovitch and Young anchors the actual downstream Poisson experiment constructed in the theory volume through the Gibbs law of its literal payoff. [Predecessor volume](MEYEROVITCH_YOUNG_ASSIGNMENT_THRESHOLD_AND_COUPLED_ROTATION.md#34-exact-large-interval-slope-of-the-first-order-poisson-deficiency)

**Theorem 35.1 (Sharp joint finite-horizon deficiency).** Fix an integer physical return length $L\ge1$. Alice has one old loop at the base and a private directed return of length $L$ through $L-1$ distinct private vertices, with the two edges distinct when $L=1$. Bob has a single loop. Old edges have payoff $a$, private edges payoff $b<a$. Free-endpoint words of length $N$ have Gibbs weights proportional to $q^{P/L}$ with $q=t/N$ and private length $P$ (equivalently the literal payoff is $aN-(a-b)P$). At $t=0$ use the all-old word. The reference observation consists of two ordered endpoint fragments of lengths $r,s\in\{0,\ldots,L-1\}$, independently distributed with probabilities proportional to $(t/N)^{r/L}$ and $(t/N)^{s/L}$, together with an independent Poisson count of mean $t$. Let $\delta_N([0,U])$ be the infimum over parameter-independent stochastic kernels from the physical word, or equivalently the literal payoff, to this marked count observation of the supremum total variation error over $0\le t\le U$, using half-$\ell^1$ total variation. For every sequence $U=U_N\to\infty$ with $U^2/N\to0$,

$$
\lim_{N\to\infty}\frac{N}{U}\delta_N([0,U])
=6(L-\tfrac12)\phi(1),\qquad
\phi(z)=\frac{e^{-z^2/2}}{\sqrt{2\pi}}.
$$

**Proof.** Set $A=L-\tfrac12$, $B=L-1$ and $(k)_j=k(k-1)\cdots(k-j+1)$. All constants below may depend on fixed $L$. Write $x=(r,s,k)$ for a row of the count space, $m=r+s$, $c_m=B+m$, and

$$
h_N(t)=\sum_{\ell=0}^{L-1}(t/N)^{\ell/L},\qquad
w_m(t)=\frac{(t/N)^{m/L}}{h_N(t)^2},\qquad
p_t(k)=e^{-t}t^k/k!,\qquad
\pi_t(x)=w_m(t)p_t(k).
$$

At zero intensity the convention is $0^0=1$. For sufficiently large $N$ every word visits the base, and its first and last visits determine $r,s$. Between them are $k$ private tiles and $N-m-Lk$ old tiles. The number of placements is $\binom{N-m-Bk}{k}$ when $m+Lk\le N$, and zero otherwise. This is the finite placement formula of §§31–32. Each placement has the same weight $(t/N)^{m/L+k}$. Uniform sampling in a nonempty triple fibre recovers the word law by a common kernel. Uniform sampling in a payoff fibre also recovers it since the weight depends only on $P=m+Lk$. Together with the deterministic statistics these give equality of the directional deficiencies. We therefore use the parsed law $\mu_t=\pi_t D_N/\mathbb E_{\pi_t}D_N$, where

$$
D_N(m,k)=\prod_{i=0}^{k-1}\left(1-\frac{m+Bk+i}{N}\right)
$$

on feasible rows, and zero elsewhere. Both laws at $t=0$ are the atom $(0,0,0)$.

*Centered normalized exponential tilt.* Write $a_m(k)=A(k)_2+c_m k$, $\bar a=\mathbb E_{\pi_t}a_m$, and $a_c=a_m-\bar a$. Set $f=e^{\bar a/N}D_N$, so $\mu_t=\pi_t f/\mathbb E_{\pi_t}f$. Use $\|S\|_*=\sup_{0\le t\le U}\sum_x|S_t(x)|$. Poisson factorial moments $\mathbb E(K)_j=t^j$ give $\bar a=O_L(U^2)$ and $\mathbb E_{\pi_t}a_c^2=O_L(U^3)$ uniformly for $U\ge1$. Indeed the conditional variance of $(K)_2$ is $4t^3+2t^2$, that of $K$ is $t$, and the conditional mean changes by at most $2Bt$ across marks.

For $k\le 2U$, feasibility holds eventually and the deficits in the product are $O_L(U/N)$ with sum $a_m/N$ and squared sum $O_L(U^3/N^2)$. Thus $\log f=-a_c/N+O_L(U^3/N^2)$. The hypothesis $U^2/N\to0$ bounds the exponential Taylor error by

$$
|f-1+a_c/N|\le C_L(a_c^2+U^3)/N^2.
$$

For every count, the Bonferroni bounds are $0\le1-D_N\le a_m/N$ and $0\le D_N-1+a_m/N\le a_m^2/(2N^2)$. On feasible counts these follow from the first two inclusion-exclusion bounds for no success in independent Bernoulli trials of the individual deficits. On infeasible counts the last formal deficit is at least one and $a_m/N\ge1$, which gives both bounds with $D_N=0$. Expanding $e^{\bar a/N}$ and using these inequalities gives $|f-1+a_c/N|\le C_L(a_m^2+\bar a^2)/N^2$ on the remaining counts. For any fixed nonnegative integer $d$ and $K\sim\operatorname{Pois}(t)$,

$$
\mathbb E[(1+K)^d\mathbf1_{K>2U}]
\le 2^{-2U}e^t\mathbb E_{\operatorname{Pois}(2t)}(1+K)^d
=O_d((1+U)^d e^{-\gamma U}),\quad \gamma=2\log 2-1>0.
$$

Consequently $\eta=f-1+a_c/N$ satisfies $\mathbb E_{\pi_t}|\eta|=O_L(U^3/N^2)$ and $\mathbb E_{\pi_t}f=1+\mathbb E_{\pi_t}\eta$. The exact signed field $S=N(\mu-\pi)$ is $\pi[-a_c+N(\eta-\mathbb E\eta)]/(1+\mathbb E\eta)$. Retain the field on every ordered endpoint pair

$$
C_t(k)=At^2+c_m t-a_m(k),\qquad b_t^o(x)=\pi_t(x)C_t(k).
$$

The centered field $-\pi a_c$ differs from $b^o$ by $\pi t(\mathbb E m-m)$. Since $\mathbb E m=O_L((U/N)^{1/L})$, we obtain

$$
\|S-b^o\|_*=O_L(U^3/N)+O_L(U(U/N)^{1/L})=o(U).\tag{35.1}
$$

Each fixed endpoint-pair row of $b^o$ has zero count sum and the conditional variance estimate gives $\|b^o\|_*=O_L(U^{3/2})$.

*Common birth channel and flux differences.* Let $R$ preserve the ordered endpoints and increase $k$ by one with probability $\rho_m(k)/N$ for $k\le\lfloor2U\rfloor$, where $\rho_m(k)=2A(k)_2+c_m k$, and otherwise keep $k$. The probabilities are in $[0,1]$ eventually. The untruncated first-order residual after adding the birth flow to $b^o$ on a fixed mark at positive $t$ is exactly

$$
w_m(t)p_t(k)\left[(3A+c_m/t)C_2(k;t)+(2A/t)C_3(k;t)\right],
$$

where $C_2=(k)_2-2tk+t^2$ and $C_3=(k)_3-3t(k)_2+3t^2k-t^3$. Indeed the incoming flow divided by $p_t(k)$ is $k\rho_m(k-1)/t$ (zero at $k=0$), and subtracting $\rho_m(k)$ and adding $C_t(k)$ yields the displayed polynomial. The cutoff error in the total first-order flow is $O_L(U^2 e^{-\gamma U})$. The generating function $e^{-tz}(1+z)^k$ has coefficients $C_j(k;t)/j!$. The expectation of the product of two such functions is $e^{tzv}$ at arguments $z,v$, so $\mathbb E C_2^2=2t^2$ and $\mathbb E C_3^2=6t^3$. These bound the half-$\ell^1$ residual on bounded $t$. At zero intensity all fields and flows vanish.

For $Z_t=(K-t)/\sqrt t$, the characteristic function converges to the standard normal characteristic function and $\mathbb E Z_t^4=3+1/t$. Thus $C_2(K;t)/t=Z_t^2-1-Z_t/\sqrt t$ has absolute mean tending to $\mathbb E|Z^2-1|=4\phi(1)$, where the integral follows from $(z\phi(z))'=(1-z^2)\phi(z)$. By the second moments the other normalized terms vanish as $t\to\infty$. The half-$\ell^1$ residual divided by $t$ tends to $6A\phi(1)$ uniformly in the finitely many marks. Their weights sum to one, and splitting $[0,U]$ at a fixed large intensity shows that the supremum of the residual half-norm divided by $U$ has upper limit at most $6A\phi(1)$.

For the mixed transport term set $F(k)=C_t(k)\rho_m(k)$. At $t\ge1$, using $p_t(k-1)=(k/t)p_t(k)$ with incoming flux zero at $k=0$, the sum of absolute differences of the successive fluxes is at most

$$
\frac1t\mathbb E[|K-t||F(K)|]
+\mathbb E[(K/t)|F(K-1)-F(K)|]
=O_L((1+t)^3).\tag{35.2}
$$

For the first term, Cauchy–Schwarz uses $\mathbb E C_t(K)^2=O_L(t^3)$ and $\mathbb E[(K-t)^2\rho_m(K)^2]=O_L(t^5)$, the latter by Cauchy–Schwarz with the centered fourth and raw eighth Poisson moments. For the second term expand the product difference as
$C_t(k)[\rho_m(k-1)-\rho_m(k)]+\rho_m(k-1)[C_t(k-1)-C_t(k)]$.
Each polynomial difference is $O_L(1+k)$. After multiplying by $k/t$, the first term has expectation $O_L(t^{5/2})$ by Cauchy–Schwarz, and the second is bounded by the fourth raw moment divided by $t$. At $t<1$ use twice the bounded first moment of $|F|$. The cutoff changes the flux difference norm by at most twice the omitted flux mass, $O_L(U^4 e^{-\gamma U})$. Summing the weights and dividing by $N$ gives $\|b^o R-b^o\|_*=O_L(U^3/N)=o(U)$. By contraction, (35.1) and the decomposition $N(\mu R-\pi)=N(\pi R-\pi)+S R$, the upper limit is at most $6A\phi(1)$. In particular a common kernel with error $O_L(U/N)$ exists.

*Two finite posterior tests with the same actions.* Write $b_0=\lfloor U\rfloor$, $w=\lfloor U^{3/4}\rfloor$, $h=\lfloor\sqrt U\rfloor$ and let $I$ consist of the integers from $b_0-w$ through $b_0$. Use the uniform prior on $I$. Allow integer actions from $j_0=b_0-w+h$ through $j_1+1=b_0-h+1$. For each $j_0\le j\le j_1$ and tilt $\theta\in\{0,\theta_*\}$, where $\theta_*=1/(2L)$, define

$$
\begin{aligned}
c_N(t)&=e^{-t}/h_N(t)^2,& R_j&=(j+h)/(j-h),\\
\alpha_j&=\frac{c_N(j-h)(j-h)^{j+\theta}}
{c_N(j+h)(j+h)^{j+\theta}},&
a_j&=\min(1,\alpha_j),\quad b_j=\min(1,1/\alpha_j),\\
D_j(t)&=a_j\mathbf1_{t=j+h}-b_j\mathbf1_{t=j-h},&
G_t(i)&=\sum_{j<i}D_j(t),\quad g_t(i)=G_t(i)-\min_i G_t(i).
\end{aligned}
$$

The sum is over permitted steps. At any label there is at most one positive step and one negative step, with the positive first if both occur. Their magnitudes are at most one, giving $0\le g_t\le1$. Use stars on coefficients and rewards for the strict tilt. The posterior exponent of a row is $e=k+m/L$, since $\pi_t(x)=N^{-m/L}c_N(t)t^e/k!$. Its prior-weighted reward increment, before division by $|I|$, is

$$
\pi_{j-h}(x)b_j(R_j^{e-j-\theta}-1).
$$

The sign is that of $e-j-\theta$. Because $e$ lies on the lattice $(1/L)\mathbb Z$, both tests have a maximizing action $i(x)=\min(j_1+1,\max(j_0,\lceil e\rceil))$, using $\lceil e-\theta_*\rceil=\lceil e\rceil$. The strict test has no ties between adjacent actions. Every move $x\to y$ crosses steps whose expected increments (or their negatives for downward moves) are nonpositive, with strict losses adding in absolute value.

For a field $T$ define $\mathcal P(T)=|I|^{-1}\sum_{t\in I}\sum_x T_t(x)g_t(i(x))$ and use $\mathcal P_*$ for the strict reward. Both are bounded by the supremum half-norm in absolute value on zero-mass fields. For any common stochastic kernel $Q$ both reference transport pairings are nonpositive. Put $\mathcal L_*(Q)=-\mathcal P_*(\pi Q-\pi)\ge0$.

*Uniform comparison of crossed steps.* Uniformly in the permitted $j$, $\log R_j$ lies between positive fixed multiples of $U^{-1/2}$, and $a_j,b_j$ for each tilt tend to one. Indeed $j\log R_j-2h=O(U^{-1/2})$, $\theta\log R_j=O_L(U^{-1/2})$, and $h_N(t)\to1$ uniformly. The absolute strict step loss for a row before the prior factor is $\pi_{j-h}(x)b_j^*|R_j^{e-j-\theta_*}-1|$. For every physical exponent $e$, set $a=R_j^{\theta_*}$ and $z=R_j^{e-j-\theta_*}$. Then $z\le1/a$ or $z\ge a$, so $|z-1|\ge1-1/a$ and $z\le |z-1|/(1-1/a)$. For both tilts, $R_j^{e-j-\theta}$ is either $z$ or $az$, giving

$$
\begin{aligned}
|R_j^{e-j-\theta}-1|&\le C_L |R_j^{e-j-\theta_*}-1|,\\
R_j^{e-j-\theta}&\le C_L\sqrt U\,|R_j^{e-j-\theta_*}-1|.
\end{aligned}\tag{35.3}
$$

For the first inequality use $a-1\le a|z-1|$ and the triangle inequality. The second uses $1-1/a\ge c_L U^{-1/2}$. These inequalities hold on the full lattice including arbitrarily high counts.

The signed field's step contribution from row $x$ at either tilt is

$$
\pi_{j-h}(x)b_j\left[
(R_j^{e-j-\theta}-1)C_{j-h}(k)+
R_j^{e-j-\theta}(C_{j+h}(k)-C_{j-h}(k))\right].
$$

For $k\le2U$, the first polynomial is $O_L(U^2)$ and the difference is $2h(2Aj+c_m)=O_L(U^{3/2})$. By (35.3), its absolute step contribution is bounded by $C_L U^2$ times the strict step loss. Sum all crossed steps of every move, multiply by the kernel probability and average over the prior. The strict losses add with their common sign. For source counts $k>2U$, use the whole reward difference bounded by one and the uniform omitted $b^o$ mass $O_L(U^2 e^{-\gamma U})$. The result for every kernel is

$$
|\mathcal P(b^o Q-b^o)|+|\mathcal P_*(b^o Q-b^o)|
\le C_L U^2\mathcal L_*(Q)+o(U).\tag{35.4}
$$

*Exact paired tails.* Set $d_m=\lceil m/L\rceil$. For each permitted step $j$ we have $i(x)>j$ exactly when $k>n=j-d_m$. For large $U$ the indices $n$ are positive. Shifting factorial moments in the Poisson tail gives $\mathbb E[(K)_2\mathbf1_{K>n}]=t^2\Pr(K>n-2)$ and $\mathbb E[K\mathbf1_{K>n}]=t\Pr(K>n-1)$. Hence

$$
\sum_{k>n} b_t^o(r,s,k)
=-w_m(t)p_t(n)H(t,n),\qquad H(t,n)=t[A(n+t)+c_m],
$$

using $t p_t(n-1)=n p_t(n)$. The $t$-dependent constant subtracted from the reward has zero pairing with this signed field. The exact contribution of the mark and step to the negative pairing before division by $|I|$ is

$$
b_j w_m(j-h)p_{j-h}(n)
\left[H(j+h,n)-H(j-h,n)
+(R_j^{m/L-d_m-\theta}-1)H(j+h,n)\right].
$$

Here $H=O_L(U^2)$, its two-label difference is $O_L(U^{3/2})$, and the ratio differs from one by $O_L(U^{-1/2})$. Uniform Stirling bounds the mass by $O_L((U/N)^{m/L}/\sqrt U)$. Thus each pairing is $O_L(U)$, and all positive marks contribute $o(U)$.

For the unmarked pair at $\theta=0$ the ratio equals one exactly, and $H(j+h,j)-H(j-h,j)=2h(3Aj+B)$. It follows that

$$
-\frac{\mathcal P(b^o)}{U}
=\frac{2h}{U|I|}\sum_{j=j_0}^{j_1} b_j w_0(j-h)p_{j-h}(j)(3Aj+B)+o(1)
\longrightarrow 6A\phi(1).
$$

Indeed $j/U\to1$, $h/\sqrt U\to1$, $b_j,w_0(j-h)\to1$, and $\sqrt U p_{j-h}(j)\to\phi(1)$ uniformly. The last limit follows by Stirling from $\log(\sqrt{2\pi j}\,p_{j-h}(j))=j[\log(1-h/j)+h/j]+O(j^{-1})\to-1/2$. The ratio of the step count to $|I|=w+1$ tends to one. For the strict tilt the same exact formula bounds $|\mathcal P_*(b^o)|=O_L(U)$.

*Strict loss absorption.* Set $e_Q=\sup_{0\le t\le U}\operatorname{TV}(\mu_t Q,\pi_t)$ and consider any kernel with $e_Q=O_L(U/N)$, as suffices for approximate minimizers by the established upper bound. Since the strict test has range $[0,1]$,

$$
\mathcal L_*(Q)\le e_Q+N^{-1}\mathcal P_*(S Q)
\le O_L(U/N)+(C_L U^2/N)\mathcal L_*(Q).
$$

The second inequality uses (35.1), contraction, (35.4) and the strict paired-tail bound. The coefficient tends to zero, so $\mathcal L_*(Q)=O_L(U/N)$. Substitution into (35.4) bounds both transport errors by $O_L(U^3/N)+o(U)=o(U)$. The main pairing of reference transport is nonpositive, yielding

$$
N e_Q\ge-\mathcal P(N(\mu Q-\pi))\ge-\mathcal P(S Q)
=-\mathcal P(b^o)+o(U).
$$

Taking approximate minimizers with residual error $o(U/N)$ gives the matching lower limit. The finite positive-label prior is contained in the full continuum parameter interval, and the upper channel works uniformly on that interval. The argument includes all ordered endpoint pairs and arbitrary stochastic kernels on the countable observation space. $\square$

### 35.2. Provenance and proof status

The external source is Tom Meyerovitch and Aidan Young, *Rationality and computability of the covering radius for sofic shifts*, arXiv:2603.21449v1, equation (6) and Question 6.1. The physical finite placement and parsing formulas are credited to the predecessor volume, §§31–34. Theorem 35.1 is a repository-derived ordinary mathematical proof of the downstream experiment's finite-horizon deficiency, from q61-poisson-sqrt-cap-exact-slope-proof.txt. The general exact computation and field-membership questions in Question 6.1 remain outstanding. Lean formalization of Theorem 35.1 is outstanding. [Original paper](https://arxiv.org/abs/2603.21449v1) · [Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1)

The authored research note was independently reviewed by a local Codex reviewer and GPT Pro, both approving the joint limit. The local review separately replayed the finite placement, Bonferroni, shifted-tail and Charlier identities and the uniform likelihood-ratio bound. GPT Pro checked the asymptotic strengthening conditional on the supplied exact physical identities. The delivery editor used the theory-volume-template and codex-theory-ingest skills, checked the physical formulas against the predecessor and incorporated the finite counting prior explicitly. The two reviews ran independently before publication.

## 追加锚（本行以下为增补区）
