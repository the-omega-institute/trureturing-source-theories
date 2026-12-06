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

## 299. All real exponents and a finite group of equally cold sites

We extend [Theorem 294.1](#294-compact-full-frame-positivity-and-the-attained-sharp-minimum) from the cubic, one-cold-site case to every real $p>1$ and every fixed finite number of cold sites, and prove quantitative singular escape with a unique limiting state. The supplied author draft `cold-tail-publish/manuscript.txt` contains §§290–298, based on the supplied `cold-limit-full-frames.txt`; the square-root projection and entropy-gradient argument is inherited from the owner's retained `cold-square-root-localization.txt`. The arguments below independently rederive these inputs and prove the stated extensions. This is one sequential CLI checking and writing flight, not multicandidate consensus.

Jinsong Wu retains authorship of the signed-spin problem, physical functional and coefficient in [arXiv:2610.33686v1, Remark 3.15, (3.54)–(3.55)](https://arxiv.org/html/2610.33686v1#S3.E54). The occupation realization and real-power normalization are [continuation III, §§80–81,142](WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_III.md#80-signed-wick-generator-and-the-two-occupation-gauges); its directed-cell formula is also [the all-real repeated-middle volume, Lemma 3.2](WU_ALL_REAL_REPEATED_MIDDLE_AND_FOUR_ROOT_THICKENING.md#3-coefficient-order-and-directed-real-power-energy). Theory inputs are read at `e5a079936c402e9bc5a6bb1a949848ee81435ec3`.

Fix $m\ge0$ warm sites with physical inverse temperatures $0\le\beta_j<\infty$, followed by $k\ge1$ cold sites, all at inverse temperature $\beta\to\infty$. Take $\beta>0$ at least as large as every warm $\beta_j$, so it is the actual physical cap. Fix arbitrary exchange signs $\varepsilon_{ij}\in\{-1,1\}$. Use the forward-string gauge

$$
\begin{gathered}
e=|0\rangle\langle1|,\quad Z=\operatorname{diag}(1,-1),\qquad
J_i=\left(\prod_{\ell<i:\,\varepsilon_{\ell i}=-1}Z_\ell\right)e_i,
\quad Q_i=J_iJ_i^*=|0\rangle\langle0|_i,\\
d_t=\frac{\operatorname{diag}(e^{-t},1)}{1+e^{-t}},\qquad
D_W=\bigotimes_{j=1}^m d_{\beta_j},\qquad
D_\beta=D_W\otimes d_\beta^{\otimes k},\qquad
p'=\frac p{p-1},\quad\theta=\frac1p,\quad c_p=\frac{pp'}2.
\tag{299.1}
\end{gathered}
$$

The empty warm product is $D_W=1$. States, compacta and partial traces below are in this gauge; another source gauge requires transporting the state and compactum with III §80's diagonal unitary. Warm jumps act on the warm factors alone. Each cold jump factors as $J_{m+j}=P_j\otimes L_j$, where $P_j$ is a diagonal warm sign unitary commuting with $D_W$, and $L_j$ is the actual signed cold lowering partial isometry.

For any density $\rho\ge0$, with ordinary trace one, define

$$
\begin{aligned}
M_{r,s}(\rho;J)&=\operatorname{Tr}(\rho^rJ\rho^sJ^*),\qquad r,s>0,\quad r+s=1,\\
E_{p,t}(\rho;J)&=\frac{c_p}{1+e^t}\left[\operatorname{Tr}\rho(e^tJJ^*+J^*J)
-e^{t/p'}M_{1-\theta,\theta}(\rho;J)
-e^{t/p}M_{\theta,1-\theta}(\rho;J)\right],\\
E_{W,p}(\rho)&=\sum_{j=1}^m E_{p,\beta_j}(\rho;J_j),\\
\alpha_p(\beta)&=\frac{pp'\sinh(\beta/(2p))\sinh(\beta/(2p'))}
{\beta\sinh(\beta/2)},\\
\Delta_{p,\beta}(\rho)&=E_{W,p}(\rho)+\sum_{j=1}^k E_{p,\beta}(\rho;J_{m+j})
-\alpha_p(\beta)D_{\rm rel}(\rho\Vert D_\beta).
\tag{299.2}
\end{aligned}
$$

These are exactly Wu's unhalved energy and complete entropy. Explicitly, let $K_J(A)=\tfrac12\{J^*J,A\}-J^*AJ$, and let $\mathcal L$ be the sum of $2(1+e^t)^{-1}K_J+2e^t(1+e^t)^{-1}K_{J^*}$ over all sites at their physical $t$. For $A\ge0$, put $F=D_\beta^{1/(2p)}$, $M=FAF$, $T=\operatorname{Tr}M^p>0$, $\rho=M^p/T$. The actual homogeneous deficit in (3.54) is

$$
\frac{pp'}4\operatorname{Tr}(M^{p-1}F\mathcal L(A)F)
-\alpha_p(\beta)\left[\operatorname{Tr}(M^p\log M^p)-T\log T
-\operatorname{Tr}(M^p\log D_\beta)\right]
=T\Delta_{p,\beta}(\rho).
\tag{299.3}
$$

Every density occurs at $T=1$ with $A=D_\beta^{-1/(2p)}\rho^{1/p}D_\beta^{-1/(2p)}$. We use natural logarithms and $0\log0=0$. All subsequent estimates are uniform for $p$ in any fixed compact interval $I\subset(1,\infty)$, with the warm physical temperatures, dimensions and signs fixed. In particular the warm root odds $e^{\beta_j/p}$ vary with $p$.

## 300. Exact cold-field cancellation, with both mixed traces

Set

$$
u=e^{-\beta/p},\quad v=e^{-\beta/p'},\quad q=uv=e^{-\beta},\quad
a=u+v,\quad g=\frac{(1-u)(1-v)}{1-uv},\quad \omega=\frac u a.
\tag{300.1}
$$

Expanding the three hyperbolic sines in (299.2) gives exactly

$$
\beta\alpha_p(\beta)=c_pg,\qquad 0<g<1.
\tag{300.2}
$$

Put $\rho_W=\operatorname{Tr}_C\rho$, $H(\rho)=\operatorname{Tr}\rho\log\rho-\operatorname{Tr}\rho_W\log D_W$, $w_j=\operatorname{Tr}\rho Q_{m+j}$, and abbreviate $M_j=M_{1-\theta,\theta}(\rho;J_{m+j})$, $M'_j=M_{\theta,1-\theta}(\rho;J_{m+j})$. The exact Gibbs field is

$$
D_{\rm rel}(\rho\Vert D_\beta)=H(\rho)+\beta\sum_{j=1}^k w_j+k\log(1+q).
$$

Consequently

$$
\begin{aligned}
\Delta_{p,\beta}(\rho)&=E_{W,p}(\rho)-\alpha_p(\beta)H(\rho)+\mathcal B_{p,\beta}(\rho),\\
\mathcal B_{p,\beta}(\rho)
&=\sum_{j=1}^k\left\{
c_p\left[\left(\frac1{1+uv}-g\right)w_j
+\frac{uv}{1+uv}(1-w_j)
-\frac{u}{1+uv}M_j-\frac{v}{1+uv}M'_j\right]
-\alpha_p(\beta)\log(1+uv)\right\}.
\tag{300.3}
\end{aligned}
$$

This identity holds at every rank. Both mixed traces are nonnegative squared Hilbert–Schmidt norms and are at most one by Schatten Hölder, since $\|J_i\|\le1$ and $\operatorname{Tr}\rho=1$. Since $q\le a^2/4$,

$$
\frac1{1+q}-g=\frac{a(1+q)-3q-q^2}{1-q^2}=a+O(a^2),\qquad
\mathcal B_{p,\beta}=O(a),\qquad
\frac{\mathcal B_{p,\beta}}{c_pa}
=\sum_{j=1}^k\bigl[w_j-\omega M_j-(1-\omega)M'_j\bigr]+O(a).
\tag{300.4}
$$

The errors are uniform over all densities and $p\in I$: the logarithmic term divided by $c_pa$ is at most $q/(\beta a)=O(a/\beta)$, and $c_p$ is bounded on $I$. If $\delta=\min_{p\in I}\min(1/p,1/p')>0$, then $a\le2e^{-\delta\beta}$, $g\to1$ uniformly, and $\beta\mathcal B_{p,\beta}\to0$ uniformly. On the compact exponent domain $\theta,1-\theta\in[\delta,1-\delta]$, the scalar functions $x^\theta$ are jointly continuous even at $x=0$. Finite-dimensional continuous functional calculus therefore gives joint continuity of the mixed traces in $(p,\rho)$ at singular densities. No eigenframe or spectral lower bound enters these assertions.

## 301. A common square-root gap and the exact signed warm kernel

**Lemma 301.1.** Let $X=\sqrt\rho$ and $G=\sqrt{D_W}$. There is a fixed $K<\infty$ such that

$$
\operatorname{dist}_{\rm HS}\bigl(X,\mathcal N\bigr)^2\le K E_{W,p}(\rho),
\qquad \mathcal N=\{G\otimes B:B=B^*\}.
\tag{301.1}
$$

Moreover, at every rank and for every $p>1$,

$$
E_{W,p}(\rho)=0\quad\Longleftrightarrow\quad
\rho=D_W\otimes\sigma\quad\text{for a cold density }\sigma.
\tag{301.2}
$$

Proof. For scalar $x\ge y\ge0$, Cauchy–Schwarz applied to $\frac p2\int_y^x t^{(p-2)/2}\,dt$ gives

$$
(x^{p/2}-y^{p/2})^2
\le\frac{p^2}{4(p-1)}(x-y)(x^{p-1}-y^{p-1}).
\tag{301.3}
$$

The integral is valid also at $y=0$ because $p>1$; symmetry gives the inequality for all $x,y\ge0$. In a complex eigenbasis of $\rho$, with eigenvalues $\lambda_r$, the actual directed energy is

$$
E_{p,t}(\rho;J)=\frac{c_p}{1+e^t}\sum_{r,s}|J_{rs}|^2
(e^{t/p}\lambda_r^{1/p}-\lambda_s^{1/p})
\bigl((e^{t/p}\lambda_r^{1/p})^{p-1}-\lambda_s^{(p-1)/p}\bigr).
$$

Applying (301.3) cell by cell yields

$$
E_{W,p}(\rho)\ge\mathcal Q(X):=
\sum_{j=1}^m\frac2{1+e^{\beta_j}}
\|e^{\beta_j/2}XJ_j-J_jX\|_{\rm HS}^2.
\tag{301.4}
$$

The entire finite quadratic form $\mathcal Q$, not just its kernel, is independent of $p$. If it vanishes on a Hermitian $X$, the intertwining equations and their adjoints, together with the same equations for $G\otimes I$, show that $(G^{-1}\otimes I)X$ commutes with all warm $J_j,J_j^*$. These generate the full warm matrix algebra: $J_j^*J_j$ supplies each occupation projection, hence all warm sign strings, and multiplying by the string recovers $e_j$. Their commutant is $I_W\otimes M_{2^k}(\mathbb C)$. Thus the real Hermitian kernel is exactly $\mathcal N$. The least positive eigenvalue on $\mathcal N^\perp$ gives (301.1). For $m=0$, $\mathcal N$ is the full Hermitian space and we take $K=0$.

If $E_{W,p}=0$, (301.4) and positivity give $X=G\otimes B$ with $B\ge0$ and $\operatorname{Tr}B^2=1$, proving necessity in (301.2). Conversely, at any displayed product, $\rho^{1/p}=D_W^{1/p}\otimes\sigma^{1/p}$ satisfies every warm intertwining equation, so every directed warm cell vanishes. This also proves sufficiency for singular $\sigma$. $\square$

## 302. Compact positivity and the attained sharp entropy coefficient

**Theorem 302.1.** Fix any nonempty compact set $\mathcal K$ of faithful densities on the fixed system. For all sufficiently large $\beta$,
$\Delta_{p,\beta}>0$ throughout $\mathcal K$, uniformly for $p\in I$. Define the common warm zero set

$$
\mathcal Z=\mathcal K\cap\{D_W\otimes\sigma:\operatorname{Tr}\sigma=1,\ \sigma\ge0\}.
$$

If $\mathcal Z\ne\varnothing$, its cold factors are faithful and

$$
s_{\mathcal K}:=\min_{D_W\otimes\sigma\in\mathcal Z}S(\sigma)>0,
\qquad
\sup_{p\in I}\left|\beta\min_{\rho\in\mathcal K}\Delta_{p,\beta}(\rho)
-c_p s_{\mathcal K}\right|\longrightarrow0.
\tag{302.1}
$$

The entropy minimum is attained. Every minimizing product, held fixed as $\beta$ varies, attains this leading coefficient. If $\mathcal Z=\varnothing$, then

$$
\sup_{p\in I}\left|\min_{\mathcal K}\Delta_{p,\beta}-\min_{\mathcal K}E_{W,p}\right|\longrightarrow0,
\qquad \min_{p\in I,\,\rho\in\mathcal K}E_{W,p}(\rho)>0.
\tag{302.2}
$$

Proof. All relevant functions are continuous on $I\times\mathcal K$, and (300.3) gives uniform convergence $\Delta_{p,\beta}\to E_{W,p}$. Lemma 301.1 identifies the same zero set for every $p$. This proves (302.2). If $\mathcal Z$ is nonempty, compactness and faithfulness give its attained positive entropy minimum, since the cold dimension is $2^k\ge2$. At a minimizing product $\rho_*$, $E_{W,p}=0$ and $H(\rho_*)=-s_{\mathcal K}$. Hence
$\beta\Delta_{p,\beta}(\rho_*)=c_p g s_{\mathcal K}+o(1)$ uniformly, proving the upper bound.

For the lower bound, choose actual minimizers along any sequence $\beta_n\to\infty$, $p_n\in I$. The upper bound and (300.3) give $E_{W,p_n}(\rho_n)=O(1/\beta_n)$. Pass to a subsequence with $p_n\to p_*$ and $\rho_n\to\rho_\infty\in\mathcal Z$. Then

$$
\beta_n\Delta_{p_n,\beta_n}(\rho_n)
=\beta_n E_{W,p_n}(\rho_n)-c_{p_n}g_n H(\rho_n)+o(1),
$$

whose first term is nonnegative and whose remaining limit is at least $c_{p_*}s_{\mathcal K}$. A hypothetical failure of uniform convergence would supply just such a subsequence, so (302.1) follows. The positive limits in both cases give the claimed uniform sign. Attainment is at leading order; no exact finite-$\beta$ minimizing product is asserted. At $p=3$, $k=1$, $\beta=3\log R$, (302.1) reduces precisely to Theorem 294.1's coefficient $3s_{\mathcal K}/4$ in the $\log R$ scale. $\square$

## 303. Projection entropy control, including singular cold factors

Keep $X=\sqrt\rho$, and let

$$
B=\operatorname{Tr}_W[(G\otimes I)X],\quad Y=G\otimes B,\quad
Z_0=X-Y,\quad h=\|Z_0\|_{\rm HS}^2,\quad b=\operatorname{Tr}B^2=1-h.
\tag{303.1}
$$

Here $B$ is a cold matrix, distinct from the scalar remainder $\mathcal B_{p,\beta}$. The weighted partial trace equals the partial trace of $(G^{1/2}\otimes I)X(G^{1/2}\otimes I)$, so $B\ge0$. Since $G>0$ and $X\ge0$ is nonzero, $b>0$. As $\operatorname{Tr}G^2=1$, $Y$ is the real Hilbert–Schmidt orthogonal projection onto $\mathcal N$; thus $h\le K E_{W,p}$ and $\sigma=B^2/b$ is a cold density. Partial-trace cyclicity on warm factors and $\operatorname{Tr}_W[(G\otimes I)Z_0]=0$ also give the exact identity

$$
\rho_C=B^2+\operatorname{Tr}_W Z_0^2.
\tag{303.2}
$$

**Lemma 303.1 (entropy bound).** With $C_W=3+\|\log D_W\|$,

$$
H(\rho)\le b\log b-bS(\sigma)+C_Wh.
\tag{303.3}
$$

Proof. Write $L=(\log D_W)\otimes I$ and $f(x)=x^2\log x^2$, with $f(0)=f'(0)=0$. Both $X,Y$ are positive contractions. The scalar function $3x^2-f(x)$ is convex on $[0,1]$, since $f''(x)=2\log x^2+6\le6$. Applying its scalar tangent inequality in the two spectral bases, weighted by squared overlaps, gives

$$
\operatorname{Tr}f(X)\le\operatorname{Tr}f(Y)
+\operatorname{Tr}(f'(Y)Z_0)+3h.
$$

Expanding the field $\operatorname{Tr}X^2L$ exactly and bounding $-\operatorname{Tr}Z_0^2L$ by $\|L\|h$ yields

$$
H(\rho)\le\operatorname{Tr}f(Y)-\operatorname{Tr}Y^2L
+\operatorname{Tr}[(f'(Y)-YL-LY)Z_0]+C_Wh.
$$

The gradient cancellation is explicit. In a product eigenbasis of $G$ and $B$,

$$
f'(Y)-YL-LY=2G\otimes\kappa(B),\qquad
\kappa(x)=x(\log x^2+1),\quad\kappa(0)=0.
$$

Indeed $\log Y^2=\log D_W\otimes I+I\otimes\log B^2$ on the positive support, and the two field terms cancel its warm summand. The displayed continuous formula remains valid on the kernel of $B$. The resulting gradient lies in $\mathcal N$, so its pairing with $Z_0\perp\mathcal N$ vanishes. Finally
$\operatorname{Tr}f(Y)-\operatorname{Tr}Y^2L=\operatorname{Tr}B^2\log B^2=b\log b-bS(\sigma)$, proving (303.3) at every rank. $\square$

## 304. Quantitative singular escape, uniformly on compact exponent intervals

**Theorem 304.1.** For any family $\beta\to\infty$, $p=p_\beta\in I$, $\Delta_{p,\beta}(\rho_\beta)\le0$, the projection above satisfies

$$
E_{W,p}(\rho_\beta)=O(a),\quad h=O(a),\quad
S(\sigma)=O(\beta a),\quad 1-\lambda_{\max}(\sigma)=O(a).
\tag{304.1}
$$

For a unit eigenvector $\xi_\beta$ belonging to $\lambda_{\max}(\sigma)$,

$$
\|\rho_\beta-D_W\otimes|\xi_\beta\rangle\langle\xi_\beta|\|_1=O(\sqrt a).
\tag{304.2}
$$

These constants are uniform in the family and in $p\in I$; no relation between rank loss and temperature is imposed.

Proof. Substituting (303.3) into (300.3), dropping $-\alpha_p b\log b\ge0$, gives

$$
\Delta_{p,\beta}\ge
(1-\alpha_p C_WK)E_{W,p}+\alpha_p bS(\sigma)+\mathcal B_{p,\beta}.
\tag{304.3}
$$

For large $\beta$, uniformly on $I$, the first coefficient is at least $1/2$ and $\alpha_p\asymp1/\beta$. Nonpositivity and (300.4) give $E_{W,p}=O(a)$, hence $h=O(a)$, $b\ge1/2$ and $S(\sigma)=O(\beta a)$. They also imply

$$
\mathcal B_{p,\beta}(\rho_\beta)\le0.
\tag{304.4}
$$

For completeness, the entropy inversion works in any fixed cold dimension. Put $s=1-\lambda_{\max}(\sigma)$. Since $S(\sigma)\ge-\log\lambda_{\max}(\sigma)$, first $s\to0$. Grouping the largest eigenvalue against the remainder gives $S(\sigma)\ge h_2(s)\ge s\log(1/s)$. Also $\log(1/a)\ge\delta\beta-\log2$. On $(0,e^{-1})$, $s\log(1/s)$ is increasing, and for a sufficiently large fixed $A$, $Aa\log(1/(Aa))$ exceeds the bound $C\beta a$. Thus $s\le Aa$ eventually, uniformly. Finally Schatten Cauchy–Schwarz gives

$$
\|X^2-Y^2\|_1\le(\|X\|_{\rm HS}+\|Y\|_{\rm HS})\|Z_0\|_{\rm HS}
\le2\sqrt h.
$$

Normalizing $Y^2=bD_W\otimes\sigma$ costs $h$ in trace norm, and replacing $\sigma$ by its largest eigenline costs $2s$. Therefore the left side of (304.2) is at most $2\sqrt h+h+2s=O(\sqrt a)$. In particular every such family approaches a singular density and $\lambda_{\min}(\rho_\beta)\to0$. $\square$

## 305. The unique simultaneous cold ground state

**Theorem 305.1.** Every nonpositive family in Theorem 304.1 converges to

$$
\rho_\infty=D_W\otimes|1\cdots1\rangle\langle1\cdots1|.
\tag{305.1}
$$

This conclusion is uniform for $p\in I$: the supremum of the distance to $\rho_\infty$ over all nonpositive states and $p\in I$ tends to zero as $\beta\to\infty$.

Proof. Along any sequence, use compactness of $I$, the state space and $[0,1]$ to pass to a subsequence with $p\to p_*$, $\omega\to\omega_*$ and, by (304.2), $\rho\to D_W\otimes|\xi\rangle\langle\xi|$. No product assumption is made on the cold vector $\xi$. For the actual $J_{m+j}=P_j\otimes L_j$, the commutation of $P_j$ with $D_W$ gives, for either mixed trace at this limiting state,

$$
M_j=M'_j=\operatorname{Tr}(D_W^{1-\theta_*}P_jD_W^{\theta_*}P_j^*)
\,|\langle\xi,L_j\xi\rangle|^2
=|\langle\xi,L_j\xi\rangle|^2.
\tag{305.2}
$$

Let $Q_j^C=|0\rangle\langle0|_j$ on the cold group and $w_j=\langle\xi,Q_j^C\xi\rangle$. The signed partial isometry has $L_jL_j^*=Q_j^C$, $L_j^*L_j=I-Q_j^C$. Cauchy–Schwarz applied to $Q_j^C\xi$ and $L_j(I-Q_j^C)\xi$ proves

$$
|\langle\xi,L_j\xi\rangle|^2\le w_j(1-w_j).
\tag{305.3}
$$

This is valid for entangled cold vectors and complex phases. Use the joint continuity at boundary rank proved in §300, divide (304.4) by $c_pa>0$, and pass to the limit in (300.4). Both weights now multiply the same quantity, so

$$
0\ge\sum_{j=1}^k\left[w_j-\omega_*|\langle\xi,L_j\xi\rangle|^2
-(1-\omega_*)|\langle\xi,L_j\xi\rangle|^2\right]
\ge\sum_{j=1}^k w_j^2\ge0.
$$

Thus every $w_j=0$, so all $Q_j^C$ kill $\xi$. Their common kernel is exactly the line $\mathbb C|1\cdots1\rangle$. This argument includes $p=2$, $\omega_*=0$ or $1$, and varying $p$ without choosing a dominant mixed trace. Every cluster state is (305.1), which proves convergence. Failure of the stated uniform conclusion would yield a sequence with a different cluster state, already excluded. $\square$

The moving Gibbs family $\rho=D_\beta$ has every mode energy and relative entropy equal to zero, so $\Delta_{p,\beta}(D_\beta)=0$ for every $p>1$ and finite $\beta$. It converges to (305.1), proving attainment of the escape limit. This fixed limit is unchanged by the diagonal gauge of III §80. Neither (304.2) nor (305.1) asserts positivity throughout any shrinking neighborhood of that limit; the unrestricted signed inequality there remains open.

## 306. Verification and attribution boundary

The compact theorem links directly to the earlier cubic Theorem 294.1, and §§303–305 explicitly extend the supplied retained cubic square-root proof. Wu v1 supplies (3.54)–(3.55), not the compact-tail and singular-escape conclusions proved here. At the specified read-only main revision `450f36a1b729d372818198480fa763c56077ce92`, `WuTwoTemperatureCubicPhysicalBridge.energy_eq_operator` and `WuTwoTemperatureCubicDeficit.deficit_eq_operator` remain the inherited two-mode cubic normalization bridges; they do not formalize this all-real, multiple-cold-site extension. No compilation, new Lean/kernel verification, official acceptance or additional independent referee verdict is claimed. The present contribution is the independently checked mathematical derivation above, with supplied proof attribution retained; Git, publication and ingestion belong to the owner.

## 追加锚（本行以下为增补区）
