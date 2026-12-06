# Wu cubic signed cold spectral transfer — continuation V: compact cold tails and sharp entropy minima

> **Permanent source contract.** This volume uses `generic-v1`. Once published, its header and existing chapters are append-only: revisions and corrections begin after the final append anchor and retain the earlier numbering and bytes. This is ordinary mathematical reference material; the results below have not been verified by the Lean kernel, and formal status belongs to the main repository's ledger.

## 290. Scope, predecessor and attribution

This volume continues [continuation IV, §289](WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_IV.md#289-the-saturated-comparison-at-every-colder-bias), at exact Theory revision `e5a079936c402e9bc5a6bb1a949848ee81435ec3`. IV has 4,928 lines, so this contribution starts a linked volume without changing its source identity or existing atoms. We prove a cold-tail sign on every fixed compact set of faithful densities, for any fixed finite tuple of warm temperatures and any exchange signs, and determine the attained leading coefficient of its minimum. The two-mode root-box specialization and the whole-half-line near-saturation corollary are separate consequences.

The original functional, coefficient and problem are Jinsong Wu's, *Sharp Logarithmic Sobolev Inequalities for q-Araki-Woods Ornstein-Uhlenbeck Semigroups*, [arXiv:2610.33686v1, Remark 3.15, (3.54)–(3.55)](https://arxiv.org/html/2610.33686v1#S3.E54). We retain the original ordinary trace, complete entropy and cubic energy. This does not settle the general signed-spin inequality or Conjecture 3.14.

The research input is the supplied `cold-limit-full-frames.txt` proof. This runner's `consensus-rnd:sshx` implementation worker independently checked its algebra and arguments and prepared this manuscript using `theory-volume-template`. This is a sequential supplied-proof/checker contribution; no additional reviewer seats or Pro verdict are asserted. Publication and ingestion belong to the owner.

## 291. The literal signed generator and the unhalved physical functional

Fix $m\ge0$ warm qubits, a last cold qubit, and arbitrary fixed symmetric exchange signs $\varepsilon_{ij}\in\{-1,1\}$. Fix finite warm root odds $t_1,\ldots,t_m\ge1$, and let

$$
 R\ge\max(16,t_1,\ldots,t_m),\qquad
 d_t=\frac{\operatorname{diag}(1,t^3)}{1+t^3},\quad
 D_W=\bigotimes_{j=1}^m d_{t_j},\quad D_R=D_W\otimes d_R.
 \tag{291.1}
$$

The empty tuple has $D_W=1$. Use increasing occupation order and the forward-string gauge

$$
 e=|0\rangle\langle1|,\quad Z=\operatorname{diag}(1,-1),\qquad
 J_j=\left(\prod_{k<j:\,\varepsilon_{kj}=-1}Z_k\right)e_j.
 \tag{291.2}
$$

Here the first $m$ jumps act on the warm factors alone. The last is $J_c=P_W\otimes e$ for a diagonal warm sign product $P_W$. In particular $J_cJ_c^\ast=I_W\otimes|0\rangle\langle0|$ and $\|J_j\|=1$.

The identification of these literal normalized jumps with Wu's generator is inherited from [continuation III, Theorem 80.2 and §§81,142](WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_III.md#80-signed-wick-generator-and-the-two-occupation-gauges). Its diagonal gauge commutes with $D_R$ and transports the state and generator together. The two-mode physical normalization is also [occupation-transfer §45](WU_CUBIC_DIMENSION_FREE_OCCUPATION_TRANSFER.md#45-cold-marginal-spectral-sectors-for-wus-cubic-car-deficit); the arbitrary-mode directed-cell convention is the one used in [IV §249](WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_IV.md#249-exact-interpolation-on-partitions-of-the-occupation-cube). Neither a commuting replacement for a signed jump nor invariance of partial traces under the gauge change is assumed.

For a trace-one density $\rho$, define

$$
\begin{aligned}
 \gamma_t&=\frac9{4(1+t^3)},\\
 E_t(\rho;J)&=\gamma_t\left[\operatorname{Tr}\rho(t^3JJ^\ast+J^\ast J)
 -t^2\operatorname{Tr}(\rho^{2/3}J\rho^{1/3}J^\ast)
 -t\operatorname{Tr}(\rho^{1/3}J\rho^{2/3}J^\ast)\right],\\
 E_W(\rho)&=\sum_{j=1}^m E_{t_j}(\rho;J_j),\qquad
 g(R)=\frac{R^2-1}{R^2+R+1},\qquad
 \alpha_R=\frac{3g(R)}{4\log R},\\
 \Delta_R(\rho)&=E_W(\rho)+E_R(\rho;J_c)
 -\alpha_R\left[\operatorname{Tr}\rho\log\rho-\operatorname{Tr}\rho\log D_R\right].
 \tag{291.3}
\end{aligned}
$$

All logarithms are natural; $S(\sigma)=-\operatorname{Tr}\sigma\log\sigma$, with $0\log0=0$. The coefficient is precisely $\alpha_3^\ast(3\log R)$ at the actual cap. To specify the original scale, put $K_J(X)=\tfrac12\{J^\ast J,X\}-J^\ast XJ$ and $L=\sum_j[2(1+t_j^3)^{-1}K_{J_j}+2t_j^3(1+t_j^3)^{-1}K_{J_j^\ast}]$, including $t_c=R$. For $G=D_R^{1/6}$, $Y=GXG$, $T=\operatorname{Tr}Y^3>0$, and $\rho=Y^3/T$, the inherited sandwich calculation gives

$$
\begin{aligned}
 &\frac98\operatorname{Tr}(Y^2G L(X)G)\\
 &\quad-\alpha_R\left[\operatorname{Tr}(Y^3\log Y^3)-T\log T
                    -\operatorname{Tr}(Y^3\log D_R)\right]
 =T\Delta_R(\rho).
 \tag{291.4}
\end{aligned}
$$

Thus neither the energy nor entropy is halved. Every faithful density occurs at $T=1$ with $X=D_R^{-1/6}\rho^{1/3}D_R^{-1/6}$.

## 292. Exact cold cancellation and a dimension-independent remainder

**lemma 292.1 (uniform tail expansion).** Let $\rho_W=\operatorname{Tr}_c\rho$, and set

$$
\begin{aligned}
 w&=\operatorname{Tr}\rho(I_W\otimes|0\rangle\langle0|),\qquad
 H(\rho)=\operatorname{Tr}\rho\log\rho-\operatorname{Tr}\rho_W\log D_W,\\
 M_{23}&=\operatorname{Tr}(\rho^{2/3}J_c\rho^{1/3}J_c^\ast),\qquad
 M_{13}=\operatorname{Tr}(\rho^{1/3}J_c\rho^{2/3}J_c^\ast).
\end{aligned}
$$

For every density, including singular ones, the exact identity is

$$
\begin{aligned}
 \Delta_R(\rho)&=E_W(\rho)-\alpha_R H(\rho)+B_R(\rho),\\
 B_R(\rho)&=\frac94\left[\frac{R^3}{1+R^3}-g(R)\right]w
       +\frac94\frac{1-w}{1+R^3}
       -\gamma_R(R^2M_{23}+RM_{13})
       -\alpha_R\log(1+R^{-3}),\\
 \sup_\rho|B_R(\rho)|&\le\frac{12}{R},\qquad
 \sup_\rho\frac{|B_R(\rho)|}{\alpha_R}\longrightarrow0.
 \tag{292.1}
\end{aligned}
$$

Proof. The actual cold Gibbs field gives

$$
 D_{\rm rel}(\rho\Vert D_R)=H(\rho)+3(\log R)w+\log(1+R^{-3}).
$$

Subtracting $3\alpha_R(\log R)w=\tfrac94g(R)w$ from the affine cold energy proves the identity. Each mixed trace is a squared Hilbert–Schmidt norm. Schatten Hölder and $\|J_c\|\le1$ bound it above by one: for example use exponents $3/2,3$ on $\rho^{2/3}$ and $J_c\rho^{1/3}J_c^\ast$. Hence $0\le M_{23},M_{13}\le1$. Direct algebra gives

$$
 0\le\frac{R^3}{1+R^3}-g(R)\le1-g(R)=\frac{R+2}{R^2+R+1}<\frac2R.
$$

Using $\alpha_R\le1/2$ and $\log(1+R^{-3})\le R^{-3}$, we obtain

$$
 |B_R|\le\frac94\left(\frac3R+\frac1{R^2}+\frac1{R^3}\right)+\frac1{2R^3}<\frac{12}{R}
 \quad(R\ge16).
$$

Finally $\alpha_R\log R\to3/4$, so $R^{-1}=o(\alpha_R)$. No spectral lower bound or restriction on complex frames was used for this remainder. $\square$

## 293. The simultaneous warm zero set in the signed matrix algebra

**lemma 293.1 (exact faithful zero set).** For every faithful density on the fixed signed system,

$$
 E_W(\rho)=0
 \quad\Longleftrightarrow\quad
 \rho=D_W\otimes\sigma
 \quad\text{for a faithful cold qubit density }\sigma.
 \tag{293.1}
$$

At such a state $H(\rho)=-S(\sigma)<0$.

Proof. Put $A=\rho^{1/3}$, with eigenvalues $a_i>0$ in an arbitrary complex orthonormal eigenbasis. The inherited directed cubic cell is

$$
 E_{t_j}(\rho;J_j)=\gamma_{t_j}\sum_{i,k}
 |\langle\psi_i,J_j\psi_k\rangle|^2
 (t_ja_i-a_k)^2(t_ja_i+a_k)\ge0.
 \tag{293.2}
$$

Its vanishing is equivalent to $t_jAJ_j=J_jA$. Taking adjoints also gives $t_jJ_j^\ast A=AJ_j^\ast$. The positive invertible $D_0=D_W^{1/3}\otimes I_c$ satisfies these same two equations, hence

$$
 D_0^{-1}J_j=t_jJ_jD_0^{-1},\qquad
 D_0^{-1}J_j^\ast=t_j^{-1}J_j^\ast D_0^{-1}.
$$

Combining them with the equations for $A$ shows that $C=D_0^{-1}A$ commutes with every warm $J_j$ and $J_j^\ast$.

Let $\mathcal A$ be the unital algebra generated by the warm jumps and their adjoints. It contains $N_j=J_j^\ast J_j$ and therefore every diagonal warm occupation projection and every warm sign string. Multiplying $J_j$ by its own sign string recovers the unsigned $e_j$. Thus $\mathcal A$ contains the single-site matrix units and their products, so

$$
 \mathcal A=M_{2^m}(\mathbb C)\otimes I_c,\qquad
 \mathcal A'=I_W\otimes M_2(\mathbb C).
 \tag{293.3}
$$

This applies to arbitrary exchange signs, not just CAR. Hence $C=I_W\otimes B$, and $A=D_W^{1/3}\otimes B$. Positivity of $A$ implies $B>0$; cubing and taking trace gives $\operatorname{Tr}B^3=1$. With $\sigma=B^3$ this proves necessity. Conversely each displayed product satisfies all warm equations. The empty warm tuple gives the same assertion directly. The product logarithm yields $H=\operatorname{Tr}\sigma\log\sigma=-S(\sigma)$, which is strictly negative for a faithful qubit density. $\square$

## 294. Compact full-frame positivity and the attained sharp minimum

**theorem 294.1 (fixed finite warm tuple, arbitrary complex frames).** Fix the data of §291 and any nonempty compact set $\mathcal K$ of faithful trace-one densities. There exists a finite $R_0$ such that $\Delta_R(\rho)>0$ for all $\rho\in\mathcal K$ and all $R\ge R_0$. Define

$$
 \mathcal Z=\mathcal K\cap\{D_W\otimes\sigma:\ \sigma>0,\ \operatorname{Tr}\sigma=1\}.
$$

If $\mathcal Z\ne\varnothing$, then

$$
 \lim_{R\to\infty}(\log R)\min_{\rho\in\mathcal K}\Delta_R(\rho)
 =\frac34\min_{D_W\otimes\sigma\in\mathcal Z}S(\sigma)>0.
 \tag{294.1}
$$

The entropy minimum is attained, and each minimizing product state, held fixed as $R$ varies, attains this leading coefficient. If $\mathcal Z=\varnothing$, then

$$
 \min_{\rho\in\mathcal K}\Delta_R(\rho)\longrightarrow
 \min_{\rho\in\mathcal K}E_W(\rho)>0.
 \tag{294.2}
$$

Proof. The functions $E_W,H$ are continuous on $\mathcal K$, and $H$ is bounded. Lemma 292.1 gives uniform convergence $\Delta_R\to E_W$. Lemma 293.1 identifies its zero set, which is closed and compact. If it is empty, uniform convergence proves (294.2).

Otherwise compactness and faithfulness give an attained positive minimum of $S(\sigma)$ on $\mathcal Z$. Evaluate $\Delta_R$ at a minimizing product $\rho_*$: its warm energy is zero and its $H$ equals the negative minimizing entropy. Since $(\log R)B_R\to0$ uniformly, this gives the required limsup in (294.1).

Choose actual minimizers $\rho_R\in\mathcal K$. The preceding comparison and (292.1) force $E_W(\rho_R)\to0$. Along a sequence realizing the liminf, extract a convergent subsequence with limit $\rho_\infty\in\mathcal Z$. On it,

$$
 (\log R)\Delta_R(\rho_R)
 =(\log R)E_W(\rho_R)-\tfrac34g(R)H(\rho_R)+o(1).
$$

The first term is nonnegative. The remaining limit is $\tfrac34S(\sigma_\infty)$, at least the displayed entropy minimum. This proves the liminf and the limit. In either case the minimum is eventually strictly positive, proving the uniform sign. The constant family $\rho_*$ proves attainment at the leading order; no exact finite-$R$ minimizer is asserted. In the original observable, it is realized by $X_R=D_R^{-1/6}\rho_*^{1/3}D_R^{-1/6}$ with $T=1$. $\square$

**corollary 294.2 (necessary singular escape).** In a fixed signed system with a fixed finite warm tuple, if $R_k\to\infty$ and $\Delta_{R_k}(\rho_k)\le0$, then $\lambda_{\min}(\rho_k)\to0$.

Proof. Otherwise a subsequence lies in the compact faithful sector $\{\rho:\rho\ge\delta I,\ \operatorname{Tr}\rho=1\}$ for some $\delta>0$, contradicting Theorem 294.1. $\square$

## 295. Exact coefficient on the original two-mode root box

Set $m=1$, $t_1=2$, $J_w=e\otimes I$, and $J_c=V\otimes e$ with either $V=I$ or $V=Z$. The fixed compactum is the entire complex spectral box

$$
\begin{gathered}
 \mathcal B=[49/25,51/25]\times[7/100,1/5]\times[4/25,41/50],\\
 x=(r,1,c,cu),\qquad T=\sum_{i=0}^3x_i^3,\qquad
 \rho=T^{-1}\sum_{i=0}^3x_i^3|\psi_i\rangle\langle\psi_i|,\qquad
 (r,c,u)\in\mathcal B,\quad (\psi_i)\in U(4).
 \tag{295.1}
\end{gathered}
$$

Its densities have a common positive lower spectral bound. Here $r,c,u$ are spectral coordinates, distinct from the physical root odds $(2,R)$.

**theorem 295.1 (sharp box asymptotic, for both signs).** On the whole box (295.1),

$$
 \lim_{R\to\infty}(\log R)\min_\rho\Delta_R(\rho)
 =\frac34h\!\left(\frac{343}{8000343}\right),\qquad
 h(s)=-s\log s-(1-s)\log(1-s).
 \tag{295.2}
$$

This coefficient is approximately $0.0003555442291434343$ and is attained at leading order by every

$$
 \rho_*=d_2\otimes U\operatorname{diag}(s_0,1-s_0)U^\ast,\qquad
 U\in U(2),\qquad s_0=\frac{343}{8000343}.
 \tag{295.3}
$$

Proof. At a warm zero, the product roots are the union of two pairs, each with ratio $2$. In (295.1) the largest root divided by either of the two small roots exceeds $2$, so its partner must be the second root. Thus $r=2$, and pairing the remaining two roots forces $u=1/2$. Conversely the spectrum $(2,1,c,c/2)$ is realized by a warm product for every $c\in[7/100,1/5]$. The smaller-to-larger cold root ratio is $c/2$, giving smaller cold eigenvalue

$$
 s(c)=\frac{(c/2)^3}{1+(c/2)^3}.
$$

This increases with $c$, and $h$ strictly increases on $(0,1/2)$. The minimum is therefore at $c=7/100$, with $s(c)=(7/200)^3/[1+(7/200)^3]=343/8000343$. Theorem 294.1 proves (295.2) and the claimed attaining families. $\square$

## 296. Exact comparison with the earlier warm-tracial theorem

[Theorem 21.1 of the cubic rank-two and unequal-temperature volume](WU_CUBIC_RANK_TWO_AND_UNEQUAL_TEMPERATURES.md#21-the-full-physical-inequality-at-sufficiently-large-finite-ratios) concerns the negative-sign two-mode system with one exactly tracial mode, root odds $(R,1)$ in its ordering, and actual cap $3\log R$. It proves the original inequality for every complex positive definite observable at every sufficiently large finite $R$, with equality exactly for positive scalars; it extends to all positive semidefinite observables and is strict on the nonzero singular face. Either placement of the tracial mode is allowed. Its Corollary 23.2 supplies the sufficient bound $\log R\ge10^{21}$.

For one tracial warm mode and the negative sign, that theorem is stronger than our compact sign statement: it allows spectra, rank and scale to vary with $R$, including approach to the moving Gibbs state. Theorem 294.1 fixes a faithful compactum, while permitting any fixed finite warm tuple and all signs, and additionally identifies its sharp logarithmic minimum. It supplies no cutoff uniform over all densities or over varying warm tuples. There is no conflict with Gibbs equality: $D_R$ approaches a singular density and eventually leaves every fixed faithful compactum.

## 297. Whole-half-line near-saturation from the compact-interval input

**corollary 297.1 (one width for every $R\ge16$, CAR box).** In (295.1), take the negative sign $J_c=Z\otimes e$ and target-first warm transition $W_{10}=|\langle\psi_1,J_w\psi_0\rangle|^2$. There exists $\epsilon>0$ such that, simultaneously for every $R\ge16$, every root triple in $\mathcal B$ and every complex frame with $W_{10}\ge1-\epsilon$,

$$
 \Delta_R(\rho)\ge0,\qquad
 \Delta_R(\rho)=0\ \Longleftrightarrow\ \rho=d_2\otimes d_R.
 \tag{297.1}
$$

In particular the part with $1-\epsilon\le W_{10}<1$ has strictly positive deficit.

Proof. Theorem 294.1 applies to the full box, so choose its tail threshold $R_0>200/7$. The exact Gibbs state belongs to this box only when $16\le R\le200/7$, since its root coordinates are $(2,2/R,1/2)$. The full box therefore has strict sign for $R\ge R_0$. On $[16,R_0]$, use precisely the compact-interval near-saturation conclusion of [Theory #520, Theorem 289.1](https://github.com/the-omega-institute/trureturing-source-theories/pull/520), at the pinned revision of §290. That theorem supplies one positive width on this entire compact interval and the stated Gibbs equality. The same width works on the tail, where no frame restriction is needed. At the actual Gibbs state $W_{10}=1$, so the asserted interior strictness follows. $\square$

This corollary inherits #520's compact-interval sign and local Gibbs input; the cold-tail argument alone does not establish that interval. No explicit numerical width is asserted.

## 298. Sources, verification and remaining boundary

The source dependencies are Wu v1 (3.54)–(3.55); the literal signed-generator proof and normalized mode sum in continuation III §§80–81,142; occupation-transfer §45 for the two-mode normalization; IV §249 for the signed occupation-cell convention; and #520 §289 for Corollary 297.1 alone. All Theory comparisons used exact revision `e5a079936c402e9bc5a6bb1a949848ee81435ec3`. At read-only main revision `0da1b39ca35429c3fc870afa4b4a848ad0a7095f`, `WuTwoTemperatureCubicPhysicalBridge.energy_eq_operator` and `WuTwoTemperatureCubicDeficit.deficit_eq_operator` already identify the physical unhalved trace and complete entropy with the two-mode spectral deficit. Those inherited formal bridges do not formalize the tail theorems here.

The checker independently verified the exact symbolic cancellation in (292.1), and the signed matrix-unit generation and product zero equations for all $74$ sign systems with two, three or four total modes. These comprised $840$ single-site matrix-unit identities and $420$ product intertwining identities. Direct complex-matrix diagnostics checked $296$ tail expansions, as well as the original $9/8$ generator trace and mass-corrected entropy in all $74$ systems; the largest numerical residual was below $3\cdot10^{-15}$. These finite diagnostics check implementation and normalization. The continuum results rest on the proofs of §§292–295, and the inherited compact-interval theorem supplies §297; numerical sampling proves neither.

The tail expansion, simultaneous zero set, compact minimum and box coefficient are repository-derived deductions from these explicit inputs, with attribution retained for the supplied cold-tail proof. No literature-wide novelty assertion, independent referee consensus, Lean/kernel acceptance or official solution of Wu's conjecture is claimed. The arbitrary signed inequality outside the established regions, including possible singular escape as the cold odds grow, remains outstanding.

## 追加锚（本行以下为增补区）
