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

## 307. Entropy concavity along thermal amplitude damping

Fix a finite-dimensional auxiliary system $K$, a density $\rho=\left(\begin{smallmatrix}A&B\\ B^*&C\end{smallmatrix}\right)$ on a qubit and $K$, and $\tau=A+C$. The empty-site equilibrium mass is $a\in[0,1]$, with $d_a=\operatorname{diag}(a,1-a)$. Put
$$
T_r^a(\rho)=
\begin{pmatrix}
r A+(1-r)a\tau&\sqrt r B\\
\sqrt r B^*&r C+(1-r)(1-a)\tau
\end{pmatrix},
\qquad 0\le r\le1 .
\tag{307.1}
$$
All entropies use ordinary density matrices, ordinary traces, and natural logarithms.

**Theorem 307.1 (complete thermal entropy concavity).** The function $r\mapsto S(T_r^a(\rho))$ is concave on $[0,1]$ for every $\rho,K,a$, including singular states and states with complex mode coherences.

Proof. Use the $n$-mode CAR algebra in its finite matrix representation, tensor the ordinary algebra of $K$, and let $f=n^{-1/2}(1,\ldots,1)$ in one-particle space. Place $\rho$ on the mode $f$ and $K$, and place the bath $d_a$ on each of the $n-1$ orthogonal modes. This defines the same ambient state for every choice of orthonormal basis in $f^\perp$. Indeed a passive rotation fixing $f$ acts on the bath alone when $f$ is first, and the bath density is scalar on each particle-number space. In particular the state is symmetric under passive permutations of the original $n$ modes.

For a subset $S$ of modes, write $E_S$ for the trace-preserving conditional expectation onto the CAR algebra generated by those modes and the entire matrix algebra of $K$. In an orthonormal trace basis of ordered Majorana words, $E_S$ retains exactly the words whose letters lie in $S$. It follows that $E_S E_T=E_{S\cap T}$. The entropy $s(S)$ of the restricted density is submodular. For nested subalgebras, the difference of full-matrix entropies of their conditional densities satisfies
$$
D(E_{S\cup T}\omega\Vert E_S\omega)
=S(E_S\omega)-S(E_{S\cup T}\omega).
$$
Here $\omega$ is the ambient state, and the identity follows by evaluating the logarithm of $E_S\omega$ against its own conditional expectation. Apply data processing under $E_T$ and use the commuting projections to obtain
$$
S(E_S\omega)+S(E_T\omega)
\ \ge\ S(E_{S\cup T}\omega)+S(E_{S\cap T}\omega).
$$
The full-matrix entropy on $E_S\omega$ adds $(n-|S|)\log 2$ to $s(S)$. This term cancels, giving submodularity for the restricted density. Faithful approximation gives these entropy inequalities at all ranks.

Suppose $|S|=k\in\{1,\ldots,n-1\}$. Choose normalized uniform vectors $s,t$ in the two sets $S,S^c$. For $r=k/n$ the input mode is $f=\sqrt r\,s+\sqrt{1-r}\,t$. Choose its orthogonal bath partner $g=\sqrt{1-r}\,s-\sqrt r\,t$. The two-mode passive rotation in their span sends the distinguished observed annihilator to the combination with coefficients $\sqrt r,\sqrt{1-r}$ in input coordinates. The expectation of the bath annihilator is zero, as are the cross terms in the observed number operator against a product bath diagonal in occupation. For each observable on $K$, the resulting observed empty mass is the corresponding component of $rA+(1-r)a\tau$. The observed odd matrix unit has the original auxiliary matrix element multiplied by $\sqrt r$. Together with the fixed auxiliary marginal and trace, these matrix elements give $T_r^a(\rho)$ on $s$ and $K$.

In coordinates ordered $s,t$ followed by all orthogonal spectator modes, the ambient state after this rotation is the two-mode output with $K$ tensor the remaining thermal modes. In the algebra of $S$, take occupation matrix units on its $k-1$ spectator modes. A word with an off-diagonal spectator matrix unit changes at least one spectator occupation and has zero expectation against this bath. A diagonal spectator unit is a product of number projections and contributes its independent thermal probability. The resulting restricted density is thus $T_r^a(\rho)\otimes d_a^{\otimes(k-1)}$. These statements use the physical CAR subalgebra restriction. The Majorana words can carry parity factors on omitted modes in an occupation tensor order. The occupation calculation handles those factors without requiring the input on $f$ and $K$ to be even.

At $k=0$ the restriction is $\tau$, with entropy $S(T_0^a\rho)-S(d_a)$, and at $k=n$ it is the encoded input, with entropy $S(\rho)+(n-1)S(d_a)$. Consequently for all $0\le k\le n$,
$$
s(S)=S(T_{k/n}^a\rho)+(k-1)S(d_a).
$$
For two $k$-subsets with intersection of size $k-1$ and union of size $k+1$, submodularity gives discrete concavity in $k$. The thermal spectator contributions cancel. Discrete concavity on every rational grid and continuity of entropy prove the claimed concavity on the entire interval. $\square$

## 308. Sharp complete modified log-Sobolev at arbitrary signed finite temperatures

**Theorem 308.1 (complete rate two).** For $0<a<1$, the semigroup $T^a_{\exp(-2t)}$, with any finite auxiliary system, satisfies
$$
D(T^a_{\exp(-2t)}\rho\Vert d_a\otimes\tau)
\le e^{-2t}D(\rho\Vert d_a\otimes\tau).
\tag{308.1}
$$
Its complete modified log-Sobolev constant is $2$ in physical time $t$. The same constant is sharp for the sum of any nonempty tuple of finite-temperature signed-spin mode generators in the conventions of §299.

Proof. The Gibbs field of $T_r^a\rho$ at $d_a\otimes\tau$ is affine in $r$. Restriction to the support of $\tau$ makes the reference faithful. Theorem 307.1 makes the relative entropy convex in $r$, and at $r=0$ it vanishes. This proves (308.1) and the corresponding endpoint entropy production inequality. The time and generator in (308.1) follow by differentiating (307.1). The diagonal relaxation has rate $2$, and the two coherences have rate $1$. At the stationary state take a small Hermitian coherence $\epsilon(|0\rangle\langle1|+|1\rangle\langle0|)$ with no ancillary correlations. The relative entropy has a strictly positive quadratic coefficient and the perturbation evolves by $e^{-t}$. Thus a strictly larger rate is impossible.

For the signed tuple, let $R_j$ be the Schrödinger equilibrium reset at mode $j$. Conjugation by the diagonal conditional unitary with that mode's sign string sends its jump to the elementary matrix unit on the qubit. In those coordinates $R_j\rho=d_{a_j}\otimes\tau_j$, with $\tau_j$ the remaining marginal in that gauge. Write $P_{j,0}=J_jJ_j^*$ and $P_{j,1}=J_j^*J_j$. The reset has the four Kraus matrices
$$
\sqrt{a_j}P_{j,0},\quad \sqrt{1-a_j}P_{j,1},\quad
\sqrt{a_j}J_j,\quad \sqrt{1-a_j}J_j^*.
$$
This follows by conjugating the four matrix units of qubit replacement by its diagonal mode gauge. For distinct sites the occupation projections commute with each other and with both jump matrices at the other site. Each of the four choices of $J_i$ or $J_i^*$ and $J_j$ or $J_j^*$ commutes up to the same exchange sign $\varepsilon_{ij}$ by (299.1). Reversing the order of the two resets thus changes every composed Kraus product by a scalar sign and leaves the CP map unchanged. Equivalently $R_iR_j=R_jR_i$. Applying the same Kraus formula to the adjoint map gives $R_i^*(P_{j,0})=P_{j,0}$ for $i\ne j$ and $R_j^*(P_{j,0})=a_j I$.

For any reference $\sigma$ fixed by $R_j$, decoupling in its mode gauge gives the entropy identity
$$
D(\omega\Vert\sigma)-D(R_j\omega\Vert\sigma)=D(\omega\Vert R_j\omega).
\tag{308.2}
$$
The identity follows by separating the relative entropy into the marginal and the conditional terms with the common qubit reference. It applies in particular to the product Gibbs state with the auxiliary marginal and to any state in the range of the product reset. With $R_{<j}$ the product of the earlier resets, (308.2), commutation, and data processing give
$$
\begin{aligned}
D(\rho\Vert R_{\rm all}\rho)
 &=\sum_j D(R_{<j}\rho\Vert R_jR_{<j}\rho)\\
 &\le \sum_j D(\rho\Vert R_j\rho).
\end{aligned}
\tag{308.3}
$$
The Heisenberg range of a single reset is the commutant of that mode's jump and its adjoint. The product of the commuting Heisenberg resets has range the intersection of these commutants. All occupation projections lie in the algebra generated by the jumps, so removing the diagonal sign strings recovers all elementary qubit matrix units. The intersection is therefore the ordinary auxiliary matrix algebra. Each reset preserves the product Gibbs state on the modes. These facts identify the complete Schrödinger reset as replacement by the mode product Gibbs density with the ordinary auxiliary marginal. Each individual mode entropy production is at least $2D(\rho\Vert R_j\rho)$ by (308.1), with the physical product Gibbs log differing from the local reset log by an invariant rest observable in the mode gauge. Summing and using (308.3) proves the complete constant for the signed tuple.

For sharpness of the tuple, keep all but the last mode at their product Gibbs density and put a small coherence on the last mode. In the forward gauge earlier generators act only on the earlier modes. The last signed generator acts on this family as the one-mode generator because its warm sign strings commute with the warm Gibbs density and square to one. Therefore the same quadratic saturation family rules out every rate larger than $2$. $\square$

In §299's normalization the limit of the energy of mode $j$ as $p\downarrow1$ at any fixed finite temperature is one quarter of its physical relative-entropy production. Indeed the limit of the directed cell in §301 is
$$
\frac1{2(1+e^{\beta_j})}
 (e^{\beta_j}\lambda_i-\lambda_\ell)
 (\log(e^{\beta_j}\lambda_i)-\log\lambda_\ell)
 |\langle i|J_j|\ell\rangle|^2.
$$
Expanding its four terms is one quarter of the production from the two generators $2(1+e^{\beta_j})^{-1}K_{J_j}$ and $2e^{\beta_j}(1+e^{\beta_j})^{-1}K_{J_j^*}$ in (299.3). For the warm modes of §299 with the cold system as the auxiliary system, (308.3) then gives
$$
E_{W,1}\ge \frac12 D(\rho\Vert D_W\otimes\rho_C)
=\frac12[H(\rho)+S(\rho_C)].
\tag{308.4}
$$

## 309. The cold entropy derivative and its strict comparison

For the actual cold jump $J_j$ set
$$
Q_j(\rho)=\operatorname{Tr}(\rho\log\rho\,J_jJ_j^*)
             -\operatorname{Tr}(\rho J_j\log\rho J_j^*).
\tag{309.1}
$$
For faithful $\rho$ this is the derivative of $-S(T_r^0\rho)$ at $r=1$ in that mode's signed gauge. In the untwisted coordinates the matrix derivative of $T_r^0\rho$ at $1$ has blocks $A,B/2,B^*/2,-A$, so its pairing with $\log\rho$ gives (309.1).

**Lemma 309.1 (strict conditional cold comparison).** Let $R_j^0$ be the signed reset to occupied ground. For faithful $\rho$, one has $Q_j(\rho)>S(R_j^0\rho)-S(\rho)$. If $R_C^0$ is the joint reset on the nonempty cold system in §299, and $\widetilde\rho_W$ its warm marginal, then
$$
\sum_{j\in C}Q_j(\rho)>H(\rho)+D(\widetilde\rho_W\Vert D_W).
\tag{309.2}
$$

Proof. Convexity of the negative entropy gives the endpoint secant bound. Its strictness follows from non-affinity at the other endpoint. In the untwisted coordinates, for small $r>0$, all the lower-cluster eigenvalues of $T_r^0\rho$ lie between $c r$ and $C r$ for constants $c,C>0$. The lower bound uses $\rho\ge c I$ and $T_r^0(I)=\operatorname{diag}(rI,(2-r)I)$. The upper bound uses min-max on the empty block $rA$. The upper spectral cluster tends to the faithful $\tau$ and its total entropy differs from $S(\tau)$ by $O(r)$. To see this, set $x=\sqrt r$ and use the contour trace of the analytic function $-z\log z$ around the positive cluster. It is analytic in $x$ near zero and is even since changing the sign of $x$ conjugates the matrix by the occupation parity. The low cluster therefore produces a strictly positive entropy increment of order $r\log(1/r)$ above the linear scale. A convex function with its endpoint derivative equal to its endpoint secant would be affine. This proves the strict one-mode claim.

Apply (308.3) to the cold tuple with any finite common inverse temperature. The entropy identity (308.2) expresses each conditional relative entropy as its reset entropy increment plus the Gibbs field increment. At finite inverse temperatures the product Gibbs log is a scalar minus $\sum_j\beta_j P_{j,0}$ on the modes. The marginal term on an ordinary auxiliary factor is fixed by all resets. The Gibbs increment for $R_j$ is therefore $\beta_j(w_j-a_j)$. The adjoint occupations established in §308 give precisely $\sum_{j\in C}\beta_j(w_j-a_j)$ for the joint cold reset. The two sides have the same Gibbs contribution. Subtracting those increments and taking the zero-temperature limit gives
$$
\sum_{j\in C}[S(R_j^0\rho)-S(\rho)]\ge S(R_C^0\rho)-S(\rho).
$$
The joint zero-temperature reset is supported on the occupied cold line. Its warm marginal is the sum of the cold occupation diagonal blocks conjugated by the warm sign products corresponding to the reset occupations. All these sign products commute with $D_W$. Thus $\operatorname{Tr}\widetilde\rho_W\log D_W=\operatorname{Tr}\rho_W\log D_W$, and its entropy difference above is $H(\rho)+D(\widetilde\rho_W\Vert D_W)$. The one-mode strict bounds prove (309.2). $\square$

## 310. The joint low-temperature and $p\downarrow1$ regimes

Retain the finite fixed warm tuple, arbitrary signs and nonempty equally cold tuple from §299. Write $\varepsilon=1/p'$, set $u=e^{-\beta(1-\varepsilon)}$, $v=e^{-\beta\varepsilon}$, and let $p\downarrow1$, $\beta\to\infty$. For $L\in[0,\infty)$ define
$$
A_L=\frac{1-e^{-L}}{2L},\quad A_0=\frac12,\qquad
b_L=A_L-\frac{e^{-L}}2.
$$

**Theorem 310.1 (complete positive faithful crossover).** If $\beta\varepsilon\to L<\infty$, on every nonempty compact faithful set $\mathcal K$ the actual deficit (299.2) converges uniformly to
$$
F_L(\rho)=E_{W,1}(\rho)-A_L H(\rho)+\frac{e^{-L}}2\sum_{j\in C} Q_j(\rho).
\tag{310.1}
$$
The minimum of $F_L$ on $\mathcal K$ is strictly positive, also at $L=0$. The minimum of the original deficit converges to this positive minimum. This holds for every physical sign pattern and arbitrary complex faithful states.

Proof. The expansion is obtained in (300.3) with no relation required between $\varepsilon$ and $u$. On any fixed faithful compact set, matrix powers admit uniform expansion and $M_j=1-w_j+O(\varepsilon)$ and $M'_j=w_j-\varepsilon Q_j+O(\varepsilon^2)$. The scalar part of the bracket in (300.3), after substituting $M_j=1-w_j$ and $M'_j=w_j$, is exactly
$$
(1-v)\left[
\frac{w_j(u-2uv+u^2v)}{1-u^2v^2}-\frac{(1-w_j)u}{1+uv}
\right].
$$
Its contribution multiplied by $c_p$ is $O(\beta u)$ since $1-v\le\beta\varepsilon$. The differences of the mixed traces then contribute $O(u)+vQ_j/2+o(1)$. Also $\alpha_p(\beta)\to A_L$ and the scalar logarithm term in (300.3) tends uniformly to zero. The finite-temperature warm cell limit is (308.4)'s energy, proving (310.1).

One has $0\le b_L<1/2$, with $b_L>0$ for $L>0$. Combining (308.4) and (309.2) gives
$$
F_L(\rho)>
\left(\tfrac12-b_L\right)D(\rho\Vert D_W\otimes\rho_C)
 + b_L S(\rho_C)
 + \tfrac12 e^{-L}D(\widetilde\rho_W\Vert D_W)\ge0 .
$$
The strict inequality includes $L=0$ because at least one cold mode is present. Faithful compactness and uniform convergence yield the asserted minima and the eventual sign. $\square$

**Proposition 310.2 (diverging exponent-temperature product).** If instead $\beta\varepsilon\to\infty$ and $\varepsilon\to0$, let $\mathcal Z=\mathcal K\cap\{D_W\otimes\sigma:\sigma\text{ is a cold density}\}$. When $\mathcal Z$ is nonempty,
$$
\lim (\beta\varepsilon)\min_{\rho\in\mathcal K} \Delta_{p,\beta}(\rho)
=\frac12\min_{D_W\otimes\sigma\in\mathcal Z}S(\sigma)>0.
$$
The leading coefficient is attained by each minimizing product held fixed along the path. If $\mathcal Z$ is empty, the minimum converges to $\min_{\mathcal K} E_{W,1}>0$.

Proof. The same expansion gives $(\beta\varepsilon)\mathcal B_{p,\beta}\to0$ uniformly, since $\beta\varepsilon\,v\to0$ and exponential decay of $u$ dominates the polynomial factors. Also $\beta\varepsilon\alpha_p(\beta)\to1/2$. The warm energy converges uniformly and has the same zero set at the limit, by the cell formula or (308.4). Evaluate at the dominant entropy minimizer in $\mathcal Z$. For the converse, take actual minimizing states along a subsequence. When $\mathcal Z\ne\varnothing$, their warm energies tend to zero, so each cluster point belongs to $\mathcal Z$. The warm energies are nonnegative. The rescaled entropy and remainder then give the matching lower bound. For $\mathcal Z=\varnothing$ uniform convergence suffices. $\square$

The source convention is Wu's arXiv v1, equations (3.54)–(3.55), and the same finite signed realization as §§299–306. The proof uses entropy data processing for finite matrix algebras, passive CAR rotations, and the trace orthogonality of Majorana words. The endpoint analysis concerns the joint limits specified above and fixed faithful compacta. Control on shrinking neighborhoods of the singular occupied limit remains open. [Jinsong Wu, arXiv:2610.33686v1](https://arxiv.org/abs/2610.33686v1)

## 追加锚（本行以下为增补区）

## 311. Correction to the cold-reset entropy identity and the crossover lower bound

The sign of the warm relative entropy in (309.2) is reversed. The last paragraph of that proof must use $S(\widetilde\rho_W)-S(\rho)=H(\rho)-D(\widetilde\rho_W\Vert D_W)$. The same correction is required in the derivation of the displayed lower bound in Theorem 310.1. The complete thermal entropy concavity and finite-temperature modified log-Sobolev theorem have their original proofs. The strict one-mode cold entropy comparison also retains its proof. This section gives the corrected many-mode comparison and proves the strict positivity asserted in Theorem 310.1.

The sign is visible already with one warm qubit at inverse temperature zero and one cold qubit. For $\rho=\operatorname{diag}(9/10,1/10)\otimes I/2$, both signs give $Q_1=0$. The right side of (309.2) would be $\log 2+\tfrac95\log 9-2\log 10>0$, as follows from $9^9>50^5$. This state satisfies all faithfulness hypotheses.

**Lemma 311.1 (corrected signed cold comparison).** For faithful $\rho$ let
$$
\eta_j(\rho)=Q_j(\rho)-[S(R_j^0\rho)-S(\rho)]>0,
\qquad
D_W^{\,C}(\rho)=D(\rho\Vert D_W\otimes\rho_C)=H(\rho)+S(\rho_C).
$$
Then
$$
\sum_{j\in C}Q_j(\rho)\ge
H(\rho)-D(\widetilde\rho_W\Vert D_W)+\sum_{j\in C}\eta_j(\rho),
\qquad
\sum_{j\in C}Q_j(\rho)+S(\rho_C)\ge\sum_{j\in C}\eta_j(\rho).
\tag{311.1}
$$

Proof. The proof of §309 before the final entropy substitution gives the lower bound $S(\widetilde\rho_W)-S(\rho)+\sum_j\eta_j(\rho)$. The signed reset preserves the warm Gibbs field. Therefore direct substitution gives
$$
S(\widetilde\rho_W)-S(\rho)
=H(\rho)-D(\widetilde\rho_W\Vert D_W).
$$
The actual joint reset $R_C^0$ maps the reference $D_W\otimes\rho_C$ to $D_W\otimes|1\cdots1\rangle\langle1\cdots1|$. In fact the cold occupation blocks of the reference are scalar multiples of $D_W$, and the warm sign conjugations fix $D_W$. Applying relative entropy data processing to $R_C^0$ yields $D(\widetilde\rho_W\Vert D_W)\le D_W^{\,C}(\rho)$. This proves both inequalities. $\square$

**Theorem 311.2 (the corrected positive crossover bound).** With the same $F_L$, $A_L$ and $b_L$ of Theorem 310.1, for every finite $L\ge0$ and faithful $\rho$ one has
$$
F_L(\rho)\ge
\left(\tfrac12-A_L\right)D_W^{\,C}(\rho)
+b_L S(\rho_C)+\tfrac12 e^{-L}\sum_{j\in C}\eta_j(\rho)>0.
\tag{311.2}
$$
In particular the conclusions of Theorem 310.1 about the uniformly convergent deficit and its positive attained minimum follow with lower bound (311.2).

Proof. Use (308.4) for the warm term, write $H=D_W^{\,C}(\rho)-S(\rho_C)$, and use the second bound in (311.1) for the cold term. The result is (311.2). The coefficients $\tfrac12-A_L$ and $b_L$ are nonnegative. The strictly positive last term applies also at $L=0$ since there is at least one cold site. The exact expansion in Theorem 310.1 is independent of the entropy comparison and its uniform error bound applies as stated. Compactness gives the positive minimum. $\square$

The sign correction was found in the independent Codex CLI audit of the thermal derivation. The occupied-line entropy identity, data processing under the actual signed reset and the resulting positivity bound give the corrected proof.

## 追加锚（本行以下为增补区）

## 312. Asynchronous cold temperatures and the exact occupation budget

We retain the ordinary trace, complete relative entropy, literal forward signed jumps and unhalved energy of §§299–305. Jinsong Wu supplies the original functional and problem: [Sharp Logarithmic Sobolev Inequalities for q-Araki-Woods Ornstein-Uhlenbeck Semigroups, arXiv:2610.33686v1, Remark 3.15, (3.54)–(3.55)](https://arxiv.org/html/2610.33686v1#S3.E54). The equal-temperature warm-kernel and square-root arguments are those of §§301,303–305. The bounded-offset case below reuses the owner's supplied `cold-temperature-offsets.txt`; we give its exact normalization and proof together with the larger offset regimes. Theory was read at revision `24128d5cd50dddc39e0b7507890bd1aef336feed`.

Fix a finite warm tuple with physical inverse temperatures $\beta_i^W\ge0$, a nonempty cold tuple of size $k$, and arbitrary fixed exchange signs. All cold physical inverse temperatures $t_j$ tend to infinity. Set
$$
 \beta=\max_{1\le j\le k}t_j,\qquad b_j=\beta-t_j\ge0,
 \qquad \min_j b_j=0,\qquad
 D_{\boldsymbol t}=D_W\otimes\bigotimes_{j=1}^k d_{t_j}.
 \tag{312.1}
$$
For large $\beta$, this is also the cap of the whole physical tuple. It is the actual cap, not an independently chosen upper bound. A site attaining it may vary. Here $d_t=\operatorname{diag}(e^{-t},1)/(1+e^{-t})$. Use the same forward-string gauge as (299.1): $e=|0\rangle\langle1|$, $Z=\operatorname{diag}(1,-1)$, and each jump is $e_i$ times its diagonal sign string on earlier sites. Warm jumps act only on warm factors. Write the actual cold jumps as
$$
 J_{m+j}=P_j\otimes L_j,\qquad [P_j,D_W]=0,\qquad
 L_jL_j^*=Q_j^C,quad L_j^*L_j=I-Q_j^C,
 \quad Q_j^C=|0\rangle\langle0|_j.
 \tag{312.2}
$$
The cold operator $L_j$ retains all its earlier cold sign factors. It is not replaced by an unsigned commuting jump.

Throughout, $p$ belongs to a fixed compact interval $I=[p_-,p_+]\subset(1,\infty)$, unless a single $p>1$ is explicitly fixed. Put
$$
 r=1/p,\quad s=1/p'=1-r,\quad c_p=pp'/2,\quad
 u=e^{-r\beta},\quad v=e^{-s\beta},\quad a_\star=u+v,
 \quad g=\frac{(1-u)(1-v)}{1-uv},\quad
 \alpha=\alpha_p(\beta)=\frac{c_pg}{\beta}.
 \tag{312.3}
$$
Thus $0<g<1$, $g\to1$ uniformly on $I$, and $\alpha\asymp\beta^{-1}$. For each site put
$$
 q_j=e^{-t_j},\quad u_j=e^{-rt_j}=u e^{rb_j},\quad
 v_j=e^{-st_j}=v e^{sb_j},\quad
 w_j=\operatorname{Tr}\rho(I_W\otimes Q_j^C),
$$
$$
 M_j=\operatorname{Tr}(\rho^sJ_{m+j}\rho^rJ_{m+j}^*),\qquad
 M'_j=\operatorname{Tr}(\rho^rJ_{m+j}\rho^sJ_{m+j}^*),
 \qquad H=\operatorname{Tr}\rho\log\rho-
       \operatorname{Tr}\rho_W\log D_W.
$$
All formulas include singular densities, using $0\log0=0$. The deficit is exactly the physical one in (299.2), with each cold energy evaluated at its own $t_j$ and with reference $D_{\boldsymbol t}$ and coefficient at the actual cap $\beta$.

**Proposition 312.1 (exact budget).** Define the nonnegative offset occupation budget
$$
 A_\beta(\rho)=\sum_j b_jw_j.
$$
Then, at every rank,
$$
 D(\rho\Vert D_{\boldsymbol t})=H+\sum_j[t_jw_j+\log(1+q_j)],
 \qquad
 \Delta=E_{W,p}-\alpha H+\alpha A_\beta+\sum_j\mathcal B_j,
 \tag{312.4}
$$
where the two actual mixed traces occur with the following coefficients:
$$
 \mathcal B_j=c_p\left[
    \left(\frac1{1+q_j}-g\right)w_j
    +\frac{q_j}{1+q_j}(1-w_j)
    -\frac{u_j}{1+q_j}M_j-\frac{v_j}{1+q_j}M'_j
                   \right]-\alpha\log(1+q_j).
 \tag{312.5}
$$
Equivalently, the complete cold remainder after removing only the warm entropy is
$$
 R_j:=\alpha b_jw_j+\mathcal B_j
     =E_{p,t_j}(\rho;J_{m+j})
         -\alpha[t_jw_j+\log(1+q_j)].
 \tag{312.6}
$$

Proof. Dividing the cold energy in (299.2) by $e^{t_j}$ gives
$$
 E_{p,t_j}=\frac{c_p}{1+q_j}
       [w_j+q_j(1-w_j)-u_jM_j-v_jM'_j].
$$
Subtract the exact Gibbs field and use $\alpha t_j=c_pg-\alpha b_j$. This proves all three identities. In particular the offset field has a positive sign. $\square$

Let $\delta=\min_{p\in I}\min(r,s)>0$. Positivity and Schatten Hölder give $0\le M_j,M'_j\le1$. Since $1-g=O(a_\star)$, (312.5) gives, uniformly over all densities and $p\in I$,
$$
 \left|\sum_j\mathcal B_j\right|
 \le C_I\left(a_\star+\sum_j e^{-\delta t_j}\right)=o(1).
 \tag{312.7}
$$
Constants also depend on the fixed finite system. If every offset is bounded by a fixed $L$, then $q_j=O_L(e^{-\beta})$, $e^{-\beta}\le a_\star^2/4$, and
$$
 \frac{\mathcal B_j}{c_pa_\star}
   =w_j-\omega e^{rb_j}M_j-(1-\omega)e^{sb_j}M'_j+O_{I,L}(a_\star),
 \qquad \omega=\frac{u}{a_\star}.
 \tag{312.8}
$$
Indeed $(1+q_j)^{-1}-g=a_\star+O_L(a_\star^2)$. Both expansions are uniform at boundary rank. Matrix powers are jointly continuous in $(p,\rho)$ there because $r,s\in[\delta,1-\delta]$.

## 313. Sharp faithful compact variational limits at three scales

Fix a nonempty compact set $\mathcal K$ of faithful densities, in the same physical gauge, and define
$$
 \mathcal Z=\mathcal K\cap\{D_W\otimes\sigma:
                    \sigma\ge0,\ \operatorname{Tr}\sigma=1\}.
 \tag{313.1}
$$
This is the exact common warm zero set for every $p>1$. To recall why, the scalar inequality (301.3) gives
$$
 E_{W,p}(\rho)\ge
 \sum_i\frac2{1+e^{\beta_i^W}}
   \|e^{\beta_i^W/2}\sqrt\rho J_i-J_i\sqrt\rho\|_2^2.
 \tag{313.2}
$$
The quadratic form is independent of $p$. On Hermitian matrices its kernel is
$\{\sqrt{D_W}\otimes T:T=T^*\}$: the warm occupation projections recover all diagonal sign strings, so the jumps and adjoints generate the full warm matrix algebra. Their commutant is the arbitrary cold algebra. Positivity and normalization give exactly $\rho=D_W\otimes\sigma$. Conversely, these products satisfy every warm intertwining equation and have zero warm energy. The same argument works at zero eigenvalues and when the warm tuple is empty.

**Theorem 313.1.** The following limits hold uniformly for $p\in I$.

(i) Suppose $b_j\to b_j^*<\infty$ for every site. Set
$$
 F_b=\sum_j b_j^*Q_j^C.
$$
If $\mathcal Z\ne\varnothing$, then
$$
 \sup_{p\in I}\left|
   \beta\min_{\rho\in\mathcal K}\Delta_{p,\boldsymbol t}(\rho)
    -c_p\min_{D_W\otimes\sigma\in\mathcal Z}
                  [S(\sigma)+\operatorname{Tr}\sigma F_b]
                         \right|\longrightarrow0.
 \tag{313.3}
$$
Every minimizing product in the right side, held fixed as the temperatures vary, attains this coefficient at leading order. The coefficient is strictly positive.

(ii) Suppose $B=\max_j b_j\to\infty$, $B=o(\beta)$, and
$b_j/B\to\ell_j$. Then $\ell_j\ge0$, $\max_j\ell_j=1$, $\min_j\ell_j=0$. Set $F_\ell=\sum_j\ell_j Q_j^C$. If $\mathcal Z\ne\varnothing$, then
$$
 \sup_{p\in I}\left|
   \frac\beta B\min_{\rho\in\mathcal K}\Delta_{p,\boldsymbol t}(\rho)
    -c_p\min_{D_W\otimes\sigma\in\mathcal Z}
                       \operatorname{Tr}\sigma F_\ell
                         \right|\longrightarrow0.
 \tag{313.4}
$$
This coefficient is attained at leading order by every minimizing product, and is strictly positive. Entropy contributes only at the smaller scale $\beta^{-1}$ in this limit.

In either (i) or (ii), if $\mathcal Z=\varnothing$, the unscaled minimum converges uniformly to $\min_{\mathcal K}E_{W,p}$, which has a common strictly positive lower bound for $p\in I$.

(iii) Suppose $t_j/\beta\to\vartheta_j\in[0,1]$, with at least one $\vartheta_j<1$, while still $t_j\to\infty$ for every site. Necessarily $\max_j\vartheta_j=1$. Put
$$
 F_\vartheta=\sum_j(1-\vartheta_j)Q_j^C,\qquad
 \mathcal V_{p,\vartheta}(\rho)=E_{W,p}(\rho)
                  +c_p\operatorname{Tr}\rho(I_W\otimes F_\vartheta).
$$
On the full density space, uniformly for $p\in I$,
$$
 \Delta_{p,\boldsymbol t}\longrightarrow\mathcal V_{p,\vartheta},
 \qquad
 \sup_{p\in I}\left|
     \min_{\mathcal K}\Delta_{p,\boldsymbol t}
       -\min_{\mathcal K}\mathcal V_{p,\vartheta}\right|
            \longrightarrow0.
 \tag{313.5}
$$
The minimum on the right is attained and has a strictly positive lower bound on $I$. At each fixed $p$, every minimizer of $\mathcal V_{p,\vartheta}$ held fixed attains the limiting value. This last variational problem keeps the warm energy; an order-one occupation field does not in general justify restricting the minimization to $\mathcal Z$.

Consequently each of the three regimes has eventual strict positivity on every fixed faithful compactum, uniformly on compact exponent intervals. These are variational asymptotics for the exact finite-state functional, with attainment at the stated scale.

Proof. In (i), (312.8) gives $\beta\sum_j\mathcal B_j\to0$ uniformly and $\Delta\to E_{W,p}$. At any warm product, $H=-S(\sigma)$, and $A_\beta\to\operatorname{Tr}\sigma F_b$. Evaluation at an attained minimizer of entropy plus field proves the upper bound in (313.3). For a lower bound take actual minimizers with $\beta_n\to\infty$ and $p_n\in I$, and extract a convergent subsequence $p_n\to p_*$, $\rho_n\to\rho_*$. The upper bound and boundedness of $H,A_\beta$ give $E_{W,p_n}(\rho_n)=O(\beta_n^{-1})$, so $\rho_*\in\mathcal Z$. In
$$
 \beta\Delta=\beta E_{W,p}+c_pg[-H+A_\beta]
                          +\beta\sum_j\mathcal B_j
$$
the first term is nonnegative, and the remaining limit is at least the asserted entropy-plus-field minimum. Compactness in $p$ proves the uniform statement by the same subsequence argument. Entropy of a faithful cold density in fixed dimension $2^k\ge2$ has a strictly positive minimum on $\mathcal Z$; the field is nonnegative.

In (ii), $t_j\ge\beta-B=(1-o(1))\beta$, so
$$
 \frac\beta B\sum_j\mathcal B_j\to0,\qquad
 \frac\beta B\alpha H=O(B^{-1})\to0,\qquad
 \frac\beta B\alpha A_\beta
       =c_pg\sum_j\frac{b_j}{B}w_j.
$$
A minimizing product gives an $O(B/\beta)$ upper bound. Actual minimizers have $E_{W,p}=O(B/\beta)\to0$ and hence cluster in $\mathcal Z$. Dropping their nonnegative rescaled warm energies proves the matching lower bound. The field $F_\ell$ is a nonzero positive matrix, so its expectation on the compact faithful cold factors of $\mathcal Z$ has a positive minimum. If $\mathcal Z$ is empty in either case, uniform convergence to $E_{W,p}$ and its common zero set prove the asserted positive limit.

Finally, in (iii), $H$ is bounded on the whole state space, (312.7) tends to zero, and
$$
 \alpha A_\beta=c_pg\sum_j(1-t_j/\beta)w_j
       \longrightarrow c_p\operatorname{Tr}\rho(I_W\otimes F_\vartheta)
$$
uniformly. This proves (313.5) and attainment by compactness. Faithful compactness supplies $\lambda>0$ with $\rho\ge\lambda I$ on $\mathcal K$. Because $F_\vartheta\ne0$,
$\operatorname{Tr}\rho(I_W\otimes F_\vartheta)\ge
\lambda\operatorname{Tr}(I_W\otimes F_\vartheta)>0$. Together with $E_{W,p}\ge0$ this proves uniform strict positivity. This argument allows $\vartheta_j=0$, since each actual $t_j$ still diverges. $\square$

## 314. Explicit minima on a faithful spectral floor

For completeness, the faithful-floor calculation used in the bounded-offset draft gives exact coefficients in both small-field regimes. Let $d_W=2^m$, $d_C=2^k$, and
$$
 \mathcal K_\lambda=\{\rho:\operatorname{Tr}\rho=1,\ \rho\ge\lambda I\},
 \quad 0<\lambda\le(d_Wd_C)^{-1},\qquad
 l=\frac{\lambda}{\lambda_{\min}(D_W)}.
$$
Its warm zero set is nonempty exactly when $l\le1/d_C$. In that case a product is feasible precisely when $\sigma\ge lI_C$, so every feasible cold factor is
$$
 \sigma=lI_C+(1-d_Cl)\tau,\qquad \tau\text{ a density}.
$$
For any of the fields $F_b,F_\ell$, the occupied vector is in its kernel. Decompose $\tau$ into pure states. Concavity of entropy plus linearity of the field shows that the minimum of $S(\sigma)+\operatorname{Tr}\sigma F_b$ is achieved by a pure $\tau$. All resulting $\sigma$ have the same eigenvalues
$$
 1-(d_C-1)l,\ l,\ldots,l.
$$
Taking its distinguished eigenvector in $\ker F_b$ minimizes the field. Thus the coefficient in (313.3) is exactly
$$
 c_p\left[
  S\bigl(\operatorname{diag}(1-(d_C-1)l,l,\ldots,l)\bigr)
       +l\operatorname{Tr}F_b\right].
 \tag{314.1}
$$
The coefficient in (313.4) is exactly
$$
 c_p l\operatorname{Tr}F_\ell
       =c_p l\frac{d_C}{2}\sum_j\ell_j.
 \tag{314.2}
$$
The formulas also hold when $l=1/d_C$, where the cold density is uniquely $I_C/d_C$. If $l>1/d_C$, the empty-zero-set alternative applies. Formula (313.5) remains the exact variational description for a linear-size offset field; (314.1) is not asserted for that different problem.

## 315. Occupation-sensitive bounds for both physical mixed traces

**Lemma 315.1.** For every density, every $0<r<1$, every actual cold jump $J$, and $w=\operatorname{Tr}\rho JJ^*$, one has
$$
 0\le\operatorname{Tr}(\rho^{1-r}J\rho^rJ^*)
                   \le w^{1-r}(1-w)^r,
 \qquad
 0\le\operatorname{Tr}(\rho^rJ\rho^{1-r}J^*)
                   \le w^r(1-w)^{1-r}.
 \tag{315.1}
$$
No commutativity of $\rho$ with occupation or sign strings is required.

Proof. Put $Q=JJ^*$ and $P=J^*J=I-Q$. The jump is a unitary from $P\mathcal H$ to $Q\mathcal H$. Cyclicity and $J=QJP$ express the first mixed trace as
$$
 \operatorname{Tr}_{Q\mathcal H}
    (Q\rho^{1-r}Q)J(P\rho^rP)J^*.
$$
Both factors are positive. Schatten Hölder, with exponents $1/(1-r)$ and $1/r$, bounds this by
$$
 \left[\operatorname{Tr}_{Q\mathcal H}(Q\rho^{1-r}Q)^{1/(1-r)}\right]^{1-r}
 \left[\operatorname{Tr}_{P\mathcal H}(P\rho^rP)^{1/r}\right]^r.
$$
The compression form of Hansen's inequality for the operator-concave function $x^a$, $0<a<1$, says
$$
 Q\rho^aQ\le(Q\rho Q)^a\quad\hbox{on }Q\mathcal H.
$$
Eigenvalue monotonicity for positive matrices then gives
$\operatorname{Tr}(Q\rho^aQ)^{1/a}\le\operatorname{Tr}Q\rho Q$.
Only trace monotonicity of positive powers is used here; no operator-monotonicity claim for $x^{1/a}$ is needed. The two bracketed traces are therefore at most $w$ and $1-w$. Exchanging $r$ and $1-r$ proves the other bound. This proof includes singular compressions and $w=0,1$. $\square$

## 316. Half-field Young bounds and quantitative singular localization

Write $d(p)=\min(1/p,1/p')=\min(r,s)$. Impose the following fixed-margin regime:
$$
 t_{\min}\ge(d(p)+\eta)\beta,\qquad \eta>0\text{ fixed}.
 \tag{316.1}
$$
The assertion is conditional on admissible temperatures; in particular $d(p)+\eta\le1$. The offsets may grow linearly in $\beta$. No fixed cap-attaining site, bounded-offset hypothesis, or restriction on the rate of rank loss is imposed.

**Lemma 316.1 (retain half the offset field).** If $b_j>0$, then for large $\beta$, uniformly on $I$,
$$
 R_j\ge\frac\alpha2 b_jw_j
       -C_I e^{-t_j}\left[
          1+(\beta/b_j)^{p-1}+(\beta/b_j)^{1/(p-1)}\right].
 \tag{316.2}
$$

Proof. Since $(1+q_j)^{-1}-g=(1-g)-q_j/(1+q_j)\ge-q_j$, and the other affine occupation term is nonnegative, (312.5) and (315.1) imply
$$
 R_j\ge\alpha b_jw_j-c_pu_jw_j^s-c_pv_jw_j^r-C_Iq_j.
$$
Here we used $(1-w_j)^r,(1-w_j)^s\le1$, the denominators $1+q_j\ge1$, and $\log(1+q_j)\le q_j$. For $0<\gamma<1$, $A,\lambda>0$, exact scalar maximization gives the Young bound
$$
 \lambda x-Ax^\gamma\ge
  -(1-\gamma)A^{1/(1-\gamma)}
                   (\gamma/\lambda)^{\gamma/(1-\gamma)},\qquad x\ge0.
$$
Use it twice, with $\lambda=\alpha b_j/4$, once for $(A,\gamma)=(c_pu_j,s)$ and once for $(c_pv_j,r)$. Since $u_j^{1/r}=v_j^{1/s}=e^{-t_j}$, the errors are respectively bounded by
$C_I e^{-t_j}(\beta/b_j)^{p-1}$ and
$C_I e^{-t_j}(\beta/b_j)^{1/(p-1)}$.
The two quarter-fields use only half of $\alpha b_jw_j$, leaving the displayed positive half. Constants are uniform because $p\in I$, $c_p\asymp1$, and $g\ge1/2$ eventually. $\square$

Choose $N=\max\{1,p_+-1,(p_--1)^{-1}\}$. For any set of sites with $b_j\ge1$, the sum of errors in (316.2) is at most
$$
 \varepsilon_\beta=C_I(1+\beta^N)e^{-(d(p)+\eta)\beta}
                    =o(a_\star),
 \tag{316.3}
$$
uniformly for all temperatures satisfying (316.1), since
$e^{-d(p)\beta}\le a_\star\le2e^{-d(p)\beta}$.
In particular this is the required
$-C e^{-t_j}(1+(\beta/b_j)^C)=o(a_\star)$ lower-error bound for every divergent-offset site. This is an error estimate with its sign specified, not a claim that $R_j$ itself is small or nonnegative.

**Theorem 316.2 (localization and retained budget).** Under (316.1), every nonpositive state $\Delta_{p,\boldsymbol t}(\rho)\le0$ satisfies, uniformly for $p\in I$ and all admissible temperature tuples,
$$
 E_{W,p}(\rho)=O(a_\star),\qquad
 h=O(a_\star),\qquad S(\sigma)=O(\beta a_\star),\qquad
 1-\lambda_{\max}(\sigma)=O(a_\star),
 \tag{316.4}
$$
$$
 \sum_j b_jw_j=O(\beta a_\star),\qquad
 \|\rho-D_W\otimes|\xi\rangle\langle\xi|\|_1=O(\sqrt{a_\star}).
 \tag{316.5}
$$
The definitions of $h,\sigma,\xi$ are the square-root projection below. Constants do not require a bound on the offsets.

Proof. Let $X=\sqrt\rho$, $G=\sqrt{D_W}$, and let
$$
 T=\operatorname{Tr}_W[(G\otimes I)X]\ge0,\quad Y=G\otimes T,\quad
 h=\|X-Y\|_2^2,\quad \nu=\operatorname{Tr}T^2=1-h>0,
 \quad \sigma=T^2/\nu.
$$
This is the Hilbert–Schmidt orthogonal projection onto the warm kernel. By (313.2), $h\le K_WE_{W,p}$, with $K_W$ independent of $p$. The positivity of $T$ follows by writing the weighted partial trace as the partial trace of
$(G^{1/2}\otimes I)X(G^{1/2}\otimes I)$. The entropy estimate of §303 is
$$
 H(\rho)\le\nu\log\nu-\nu S(\sigma)+C_Wh,
 \qquad C_W=3+\|\log D_W\|.
 \tag{316.6}
$$
Recall its boundary-rank justification: for $f(x)=x^2\log x^2$, $f(0)=f'(0)=0$, the function $3x^2-f(x)$ is convex on $[0,1]$. Its trace tangent inequality at the positive contraction $Y$, followed by expansion of the warm field, leaves a quadratic error $C_Wh$. The linear gradient is
$2G\otimes\kappa(T)$, where $\kappa(x)=x(\log x^2+1)$ and $\kappa(0)=0$. It lies in the warm kernel and pairs to zero with $X-Y$. The remaining value is $\nu\log\nu-\nu S(\sigma)$. Thus (316.6) uses the valid square-root entropy bound, independently of the reset identity corrected in §311.

Partition the sites at each temperature into $\mathcal S=\{j:b_j\le1\}$ and $\mathcal L=\{j:b_j>1\}$. For $\mathcal S$, (312.8) yields $|\mathcal B_j|\le C_Ia_\star$. For $\mathcal L$, use (316.2)–(316.3). Substitution of (316.6) into (312.4), and dropping $-\alpha\nu\log\nu\ge0$, gives
$$
 \Delta\ge(1-\alpha C_WK_W)E_{W,p}+\alpha\nu S(\sigma)
       +\alpha\sum_{\mathcal S}b_jw_j
       +\frac\alpha2\sum_{\mathcal L}b_jw_j
       +\sum_{\mathcal S}\mathcal B_j-\varepsilon_\beta.
 \tag{316.7}
$$
For large $\beta$, the first coefficient is at least $1/2$. Nonpositivity, nonnegativity of every retained field, and $\varepsilon_\beta=o(a_\star)$ prove
$E_{W,p}=O(a_\star)$, $h=O(a_\star)$, $\nu\ge1/2$, and the entropy and budget bounds in (316.4)–(316.5).

For the last spectral assertion in (316.4), put $z=1-\lambda_{\max}(\sigma)$. First $S(\sigma)\ge-\log\lambda_{\max}(\sigma)$ gives $z\to0$. Then
$S(\sigma)\ge h_2(z)\ge z\log(1/z)$, and
$\log(1/a_\star)\ge\delta\beta-\log2$, invert this increasing function near zero to obtain $z=O(a_\star)$, exactly as in §304. For a unit largest-eigenvalue vector $\xi$ of $\sigma$,
$$
 \|\rho-D_W\otimes|\xi\rangle\langle\xi|\|_1
   \le2\sqrt h+h+2z=O(\sqrt{a_\star}).
$$
The estimate follows from
$\|X^2-Y^2\|_1\le(\|X\|_2+\|Y\|_2)\|X-Y\|_2$, normalization of $Y^2$, and the trace distance $2z$ to the largest eigenline. The proof includes an empty warm tuple, with $h=0$. $\square$

## 317. Singular selection with linearly growing and varying offsets

**Theorem 317.1.** Under (316.1), every family of nonpositive deficits converges to the single physical state
$$
 \rho_\infty=D_W\otimes|1\cdots1\rangle\langle1\cdots1|.
 \tag{317.1}
$$
The conclusion is uniform for $p\in I$ and all admissible temperature tuples as $\beta\to\infty$. It allows different cold temperature ratios, offsets growing linearly, offsets tending to zero at arbitrary rates, and a varying set of exactly zero offsets.

Proof. Consider any such sequence. Extract a subsequence on which $p\to p_*$, $\omega\to\omega_*$, and every $b_j$ converges in $[0,\infty]$. Denote by $\mathcal F$ the finite-limit sites, with limits $b_j^*$, and by $\mathcal D$ the divergent sites. Since $\min_j b_j=0$ at each step and there are finitely many sites, at least one finite-limit site has limit zero. No site need have offset identically zero along the original sequence.

Theorem 316.2 and compactness of the largest cold eigenlines give a further subsequence with
$\rho\to D_W\otimes|\xi\rangle\langle\xi|$.
The retained budget gives $b_jw_j\le C\beta a_\star\to0$. Thus the limiting $w_j$ vanishes at every divergent site and every site with $b_j^*>0$. This uses the actual positive half-field for the divergent sites; their signed remainders have not been discarded without cost.

For the remaining selection step, keep the exact remainders on $\mathcal F$ and apply (316.2) only on $\mathcal D$. The entropy lower bound gives
$$
 \Delta\ge(1-\alpha C_WK_W)E_{W,p}+\alpha\nu S(\sigma)
       +\alpha\sum_{\mathcal F}b_jw_j
       +\frac\alpha2\sum_{\mathcal D}b_jw_j
       +\sum_{\mathcal F}\mathcal B_j-o(a_\star).
$$
Consequently nonpositivity implies
$$
 \sum_{\mathcal F}\mathcal B_j\le o(a_\star).
 \tag{317.2}
$$
Every offset in $\mathcal F$ is bounded on this subsequence. At its pure cold product limit the actual mixed traces are both
$$
 M_j=M'_j=
 \operatorname{Tr}(D_W^{s_*}P_jD_W^{r_*}P_j^*)
           |\langle\xi,L_j\xi\rangle|^2
           =|\langle\xi,L_j\xi\rangle|^2=:m_j.
 \tag{317.3}
$$
Here the first equality uses powers of a rank-one projection, the second uses $[P_j,D_W]=0$. The signed partial isometry and Cauchy–Schwarz imply
$$
 m_j\le w_j(1-w_j),\qquad
 w_j=\langle\xi,Q_j^C\xi\rangle.
 \tag{317.4}
$$
This allows entanglement and arbitrary phases in $\xi$. In particular $w_j=0$ implies $m_j=0$.

Divide (317.2) by $c_pa_\star$ and use (312.8), joint continuity at singular rank, and (317.3). The finite-limit sites with positive limiting offset have $w_j=m_j=0$, so their limits contribute zero even though their exponential coefficients need not equal one. At every other finite-limit site $b_j^*=0$, so both exponential coefficients tend to one. We obtain
$$
 0\ge\sum_{j\in\mathcal F:\,b_j^*=0}
      [w_j-\omega_*m_j-(1-\omega_*)m_j]
    =\sum_{j\in\mathcal F:\,b_j^*=0}(w_j-m_j)
    \ge\sum_{j\in\mathcal F:\,b_j^*=0}w_j^2\ge0.
 \tag{317.5}
$$
All these $w_j$ therefore vanish as well. Together with the retained-budget conclusion, every cold-empty projection kills $\xi$. Their joint kernel is exactly the occupied line $\mathbb C|1\cdots1\rangle$, proving (317.1) for every cluster state. The argument includes $p_*=2$, $\omega_*=0$ or $1$, and varying $p$. If the stated uniform convergence failed, a violating sequence would have just such a subsequence and the same unique cluster state, a contradiction. $\square$

Bounded offsets and sublinear offsets automatically satisfy (316.1), eventually and uniformly on $I$, for any fixed $0<\eta<1/2$. Thus Theorem 317.1 also proves singular selection in regimes (i) and (ii). In regime (iii) it proves selection whenever the actual temperatures satisfy (316.1); in particular, for a fixed $p$, limiting temperature ratios all strictly above $d(p)$ suffice. No selection assertion for all possible ratios $\vartheta_j$ is inferred from the faithful compact theorem alone.

## 318. Exact Gibbs cancellation, the entropy-free error obstruction, and scope

The moving physical product Gibbs state $D_{\boldsymbol t}$ has every mode energy and its full relative entropy equal to zero, for every sign pattern. Its deficit is exactly zero and it converges to (317.1). This proves attainment of the selected escape limit.

There is also an exact obstruction to extending an entropy-free remainder estimate to arbitrary slower temperatures. At the physical product Gibbs state, a site's empty mass is $w_j=q_j/(1+q_j)$, and direct substitution or (312.6) gives
$$
 R_j(D_{\boldsymbol t})
   =-\alpha\left[t_j\frac{e^{-t_j}}{1+e^{-t_j}}
                         +\log(1+e^{-t_j})\right]
   =-\alpha S(d_{t_j}).
 \tag{318.1}
$$
In particular, as $t_j\to\infty$,
$$
 R_j(D_{\boldsymbol t})
       =-c_p(1+o(1))\frac{t_j}{\beta}e^{-t_j}.
 \tag{318.2}
$$
Take one slow mode at $t_j=\vartheta\beta$, $0<\vartheta<1$, and another cold mode at $\beta$ to ensure the actual cap; keep the other modes at their own Gibbs states. For a fixed $p$, if $\vartheta<d(p)$, the magnitude in (318.2) is much larger than $a_\star$; at $\vartheta=d(p)$ it is of the same order. Thus a uniform lower bound $R_j\ge-o(a_\star)$ cannot hold in those regimes even on exact Gibbs products. The term $-\alpha H=\alpha\sum_jS(d_{t_j})$ restores entropy and cancels these negative remainders exactly. This is an obstruction to improving the entropy-free Young-error argument, not a counterexample to the signed inequality or to a possible stronger selection theorem using entropy. The margin in (316.1) is a sufficient condition proved here, not a claimed necessary threshold for the original problem.

All signs used above have specific sources: $\alpha b_jw_j\ge0$ comes from subtraction at the actual cap; the two mixed traces are subtracted with their distinct positive coefficients; half of each divergent site's offset field is retained after the two Young estimates; $-\alpha\nu\log\nu\ge0$ is dropped only in a lower bound; and the bounded-site limiting remainder is nonnegative by (317.4). The argument never uses the incorrect plus sign in (309.2). The correction in §311 was inspected; the warm projection estimate (303.3), used here, is independent of that reset comparison.

These deductions extend the supplied bounded-offset proof and reuse the warm-kernel, faithful-minimum, projection-entropy and pure-limit inputs with their attribution retained. They do not prove positivity in an arbitrary shrinking neighborhood of the singular occupied state, or the unrestricted finite-temperature signed-spin inequality or Wu's Conjecture 3.14. The original finite problem remains open outside the established regions. The proof is an analytic append: no build, Git mutation, worktree creation, new Lean/kernel verification or official acceptance is asserted. [Jinsong Wu, arXiv:2610.33686v1](https://arxiv.org/abs/2610.33686v1).

## 追加锚（本行以下为增补区）

## 319. Critical cold separation and the asynchronous exponent crossover: conventions

The numbering 319–326 is provisional, following the separately prepared asynchronous cold append; the owner may adjust it at append time. The present two advances are the critical-separation singular selection theorem and the asynchronous p-to-one faithful crossover. We do not repeat the preceding fixed-p ordinary variational theorem.

Jinsong Wu is the author of the signed-spin problem, physical functional and coefficient in [arXiv:2610.33686v1, Remark 3.15, (3.54)–(3.55)](https://arxiv.org/html/2610.33686v1#S3.E54). We use the actual signed occupation algebra of [continuation III §§80–81,142](WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_III.md#80-signed-wick-generator-and-the-two-occupation-gauges) and §§299–305 of this volume, read at Theory revision `24128d5cd50dddc39e0b7507890bd1aef336feed`. The corrected entropy comparison is §311, with its negative sign in front of the reset warm relative entropy. The supplied drafts `wu-async-critical-rank-proof.txt` and `wu-async-p-one-proof.txt` propose the two advances; the proofs below independently check and expand their arguments.

Fix $m\ge0$ warm sites at finite physical inverse temperatures $\beta_i^W\ge0$, followed by $k\ge1$ cold sites at $t_j\to\infty$. The actual cap is $\beta=\max_jt_j$, eventually exceeding all warm temperatures. Exchange signs are arbitrary and fixed. In §299's forward-string gauge,
$$
e=|0\rangle\langle1|,\quad Z=\operatorname{diag}(1,-1),\quad
J_i=\left(\prod_{\ell<i:\,\varepsilon_{\ell i}=-1}Z_\ell\right)e_i,
\quad P_{i,0}=J_iJ_i^*,\quad P_{i,1}=J_i^*J_i.
\tag{319.1}
$$
Thus $P_{i,0}$ is the empty occupation projection. Warm jumps act on the warm factors only. Write each cold jump as $J_{m+j}=P_j^W\otimes L_j$; its diagonal warm sign unitary commutes with
$$
d_t=\frac{\operatorname{diag}(e^{-t},1)}{1+e^{-t}},\qquad
D_W=\bigotimes_i d_{\beta_i^W},\qquad
D_{\boldsymbol t}=D_W\otimes\bigotimes_jd_{t_j}.
$$
The empty warm product is $D_W=1$. All states, compacta and marginals are in this gauge; a different source gauge requires simultaneous transport of the state, jumps and compactum.

For $p>1$, set
$$
\theta=1/p,\quad c_p=pp'/2=\frac1{2\theta(1-\theta)},\quad
U=e^{-\theta\beta},\quad V=e^{-(1-\theta)\beta},\quad a=U+V,
\quad g=\frac{(1-U)(1-V)}{1-UV}.
$$
In particular $\beta\alpha_p(\beta)=c_pg$, with $\alpha_p$ exactly Wu's (3.55). Define
$$
\begin{gathered}
b_j=\beta-t_j,\quad s_j=t_j/\beta,\quad q_j=e^{-t_j},
\quad u_j=q_j^\theta,\quad v_j=q_j^{1-\theta},\\
w_j=\operatorname{Tr}\rho P_{m+j,0},\quad
M_j=\operatorname{Tr}(\rho^{1-\theta}J_{m+j}\rho^\theta J_{m+j}^*),
\quad M'_j=\operatorname{Tr}(\rho^\theta J_{m+j}\rho^{1-\theta}J_{m+j}^*),\\
H(\rho)=\operatorname{Tr}\rho\log\rho-
\operatorname{Tr}\rho(\log D_W\otimes I_C).
\end{gathered}
$$
Here the cold powers are exactly $u_j=q_j^\theta$, $v_j=q_j^{1-\theta}$, and $u_jv_j=q_j$. Substitution in the directed energy (299.2), with its ordinary unhalved trace, gives the exact identities
$$
\begin{split}
D(\rho\Vert D_{\boldsymbol t})&=H(\rho)+\sum_j[t_jw_j+\log(1+q_j)],\\
\Delta_{p,\boldsymbol t}(\rho)&=E_{W,p}(\rho)-\alpha_p(\beta)H(\rho)+\sum_j B_j(\rho),\\
B_j&=c_p\left\{\frac{w_j+q_j(1-w_j)-u_jM_j-v_jM'_j}{1+q_j}
-g s_jw_j\right\}-\alpha_p(\beta)\log(1+q_j).
\end{split}
\tag{319.2}
$$
These formulas hold at every rank, with $0\log0=0$. They retain the physical temperatures in the powers and the coefficient at the actual cap. The warm energy, its square-root gap, and its exact zero set are those of §301.

## 320. Occupation and spectral budgets down to critical separation

**Theorem 320.1.** Let $I\Subset(1,\infty)$ be a compact exponent interval and $C_0<\infty$ be fixed. Put $\mu_p=\min(1/p,1/p')$. For arbitrary-rank densities, if
$$
p\in I,\qquad \Delta_{p,\boldsymbol t}(\rho)\le0,
\qquad t_j\ge\mu_p\beta-C_0\quad\text{for every }j,
\tag{320.1}
$$
then every such family converges in trace norm to
$$
D_W\otimes|1\cdots1\rangle\langle1\cdots1|.
\tag{320.2}
$$
The conclusion is uniform over the states, exponents and schedules satisfying (320.1), as $\beta\to\infty$. In particular it allows sites at critical separation $t_j=\mu_p\beta+O(1)$, with faster sites supplying the actual cap. The proof occupies §§320–322.

First, compression followed by operator concavity of $x^r$, $0<r<1$, and Schatten Hölder gives the actual-occupation bounds
$$
0\le M_j\le w_j^{1-\theta}(1-w_j)^\theta,
\qquad 0\le M'_j\le w_j^\theta(1-w_j)^{1-\theta}.
\tag{320.3}
$$
Indeed compress the first density power to $P_{m+j,0}$, the second to $P_{m+j,1}$, and identify these spaces by the actual signed partial isometry. Jensen's compression inequality bounds each compressed power by the power of the compressed density; Hölder then uses their traces $w_j$ and $1-w_j$. No commutation of $\rho$ with occupation projections is required. The exponents stay in a fixed compact subinterval of $(0,1)$.

For bounded $b_j$, (319.2) has the form
$$
B_j=c_pg(b_j/\beta)w_j+O(a).
\tag{320.4}
$$
For $b_j>0$, put $d=b_j/\beta$. Since $(1+q_j)^{-1}-g\ge-q_j$ and $g\to1$ uniformly on $I$, retain half of the field and apply Young twice to obtain constants $c,C,A>0$, uniform on $I$, such that
$$
B_j\ge c d w_j-Cq_j(1+d^{-A}).
\tag{320.5}
$$
For completeness, absorbing $u_jw^{1-\theta}$ against a coefficient proportional to $d w$ costs
$C u_j^{1/\theta}d^{-(1-\theta)/\theta}
=Cq_jd^{-(p-1)}$.
Absorbing $v_jw^\theta$ costs
$C v_j^{1/(1-\theta)}d^{-\theta/(1-\theta)}
=Cq_jd^{-1/(p-1)}$.
Choose $A$ to dominate both exponents on $I$. The normalization and logarithmic errors are bounded by $Cq_j$. Both Young remainders therefore have the exact cold scale $q_j=e^{-t_j}$.

The total error is $O(a)$ under (320.1). One can see this uniformly without a limiting temperature ratio: use (320.4) for $b_j\le1$; for $1\le b_j\le\beta/4$, (320.5)'s error is at most $C e^{-3\beta/4}(1+\beta^A)=o(a)$; for $b_j\ge\beta/4$, it is $O(q_j)=O(a)$, since $q_j\le e^{C_0}e^{-\mu_p\beta}\le e^{C_0}a$. Also $a\ge e^{-\beta/2}$.

Use §303's square-root projection, writing $X=\sqrt\rho$, $G=\sqrt{D_W}$, $Y=G\otimes B$, $h=\|X-Y\|_{\rm HS}^2$, $b_0=1-h$, and $\sigma=B^2/b_0$. Its bounds are
$$
h\le K E_{W,p},\qquad
H(\rho)\le b_0\log b_0-b_0S(\sigma)+C_Wh.
$$
Substitution in (319.2), with (320.4)–(320.5), gives
$$
E_{W,p}=O(a),\quad h=O(a),\quad S(\sigma)=O(\beta a),
\qquad \sum_j(b_j/\beta)w_j=O(a).
\tag{320.6}
$$
Here $1-\alpha_p C_WK\ge1/2$ for large $\beta$, and $\alpha_p\asymp1/\beta$. The entropy inversion in §304 yields $1-\lambda_{\max}(\sigma)=O(a)$. More precisely, for its largest eigenline $P$,
$$
\|\sqrt\rho-G\otimes P\|_{\rm HS}=O(\sqrt a),
\tag{320.7}
$$
because $\|\sqrt\sigma-P\|_{\rm HS}^2\le2(1-\lambda_{\max}(\sigma))$, while $B=\sqrt{b_0}\sqrt\sigma$. This square-root estimate, stronger than just a trace-distance estimate for the densities, is needed below.

Take any subsequence and refine it so that $p\to p_*$, each $b_j$ has a finite limit or tends to infinity, each $s_j$ converges, and
$\rho\to D_W\otimes|\xi\rangle\langle\xi|$.
Every site with positive limiting offset, including infinite offset, has $w_j\to0$ by (320.6): for such a site eventually $w_j\le C\beta a/b_j$. Let $\mu_*=\mu_{p_*}$ and call
$$
\mathcal C=\{j:s_j\to\mu_*\}
\tag{320.8}
$$
the critical sites. Each has $b_j/\beta\to1-\mu_*\ge1/2$, so $w_j=O(a)$, and its bit in $\xi$ is occupied. Sites in $\mathcal C$ need not satisfy $q_j/a\to c>0$; the proof also covers $q_j=o(a)$.

## 321. The actual low spectral entropy and orthogonal flipped subspaces

Let $d_W=\dim W$, and split the actual spectrum as
$\rho=\rho_H+\rho_L$, with $\rho_H$ the top $d_W$ eigenvalues and $\rho_H\rho_L=0$. Put $\ell=\operatorname{Tr}\rho_L$. The rank-$d_W$ approximation (320.7) and the Hilbert–Schmidt best-rank approximation theorem give
$$
\ell=O(a).
\tag{321.1}
$$
Indeed the best squared rank-$d_W$ approximation error of $\sqrt\rho$ is the sum of its remaining squared eigenvalues, namely $\ell$. The high eigenvalues are bounded below by a fixed positive constant, because their limit is the faithful warm spectrum of $D_W$.

Extend $H$ to subnormalized positive matrices by the same trace formula. For $\widehat\rho_H=\rho_H/(1-\ell)$, removing $\sqrt{\rho_L}$ and normalizing changes the distance to the warm square-root subspace by $O(\sqrt a)$. Lemma 303.1 applied to $\widehat\rho_H$, with its nonpositive projection term $b\log b-bS$, therefore gives $H(\widehat\rho_H)\le O(a)$. Consequently
$$
H(\rho_H)=(1-\ell)H(\widehat\rho_H)+(1-\ell)\log(1-\ell)\le O(a).
$$
Every eigenvalue of $\rho_L$ is at most $\ell$, whence
$$
H(\rho_L)\le\ell\log\ell+\|\log D_W\|\ell
\le\ell\log a+O(a).
$$
Spectral orthogonality gives exact additivity $H(\rho)=H(\rho_H)+H(\rho_L)$. Since
$\log(1/a)=\mu_p\beta+O(1)$ uniformly, it follows that
$$
-\alpha_p(\beta)H(\rho)\ge c_p\mu_p\ell-o(a).
\tag{321.2}
$$
In deriving this, the error in replacing $g$ by one is $O(a\ell)$, and the $O(a)$ entropy error is multiplied by $O(1/\beta)$. All formulas include $\ell=0$ by continuity. This is the entropy of the actual low spectral matrix; an entropy of an unrelated approximate cold marginal would not justify (321.2).

For $j\in\mathcal C$, define the unit cold vector
$\zeta_j=L_j\xi$, and let
$$
S_j=I_W\otimes|\zeta_j\rangle\langle\zeta_j|,
\qquad \ell_j=\operatorname{Tr}\rho_L S_j.
$$
Its norm is one since bit $j$ of $\xi$ is occupied. For distinct critical sites $j,l$, $\zeta_j$ is empty at $j$, whereas $\zeta_l$ remains occupied there. All sign strings are diagonal and preserve those bits. Hence the $S_j$ are mutually orthogonal even for arbitrary complex coherence or entanglement on the other cold sites. Moreover $S_j\le P_{m+j,0}$ and $\rho_L\le\rho$, so
$$
\sum_{j\in\mathcal C}\ell_j\le\ell,\qquad 0\le\ell_j\le w_j.
\tag{321.3}
$$

The two actual mixed traces satisfy, along the subsequence,
$$
M_j\le\ell_j^{1-\theta}+o(a^{1-\theta}),\qquad
M'_j\le\ell_j^\theta+o(a^\theta),\qquad j\in\mathcal C.
\tag{321.4}
$$
Here is the power estimate including all spectral pieces. Put $r=1-\theta$, $s=\theta$. Terms of $\operatorname{Tr}(\rho^rJ\rho^sJ^*)$ with $\rho_H^r$ on the empty side are $O(w_j)=O(a)$: the high spectral floor gives $\rho_H^r\le C\rho_H$, while $\|\rho^s\|\le1$. The low-low term is at most $\ell$ by Hölder. The remaining term is
$\operatorname{Tr}(\rho_L^rJ\rho_H^sJ^*)$.
Joint continuity of positive powers and $P_j^WD_W=D_WP_j^W$ give
$$
J\rho_H^sJ^*\longrightarrow D_W^s\otimes|\zeta_j\rangle\langle\zeta_j|
$$
in operator norm. Since $\operatorname{Tr}\rho_L^r=O(a^r)$ in fixed dimension, the replacement error is $o(a^r)$. Compress $\rho_L^r$ to $S_j$, use $S_j\rho_L^rS_j\le(S_j\rho_LS_j)^r$ on its range, and apply Hölder against $D_W^s$, of trace one after taking its $1/s$ power. The result is $\ell_j^r$. Interchanging $r,s$ proves the second bound. All estimates remain valid for varying $p\in I$: $r,s$ are bounded away from zero and one, and $O(a)=o(a^r)=o(a^s)$.

For a critical site, $q_j=O(a)$, $w_j=O(a)$ and $s_j-\mu_p=o(1)$. The compression bounds show both mixed gains in (319.2) are $O(a)$. Thus (321.4), including its errors multiplied by $u_j,v_j$, yields
$$
\frac{B_j}{c_p}\ge(1-\mu_p)w_j+q_j
-q_j^\theta\ell_j^{1-\theta}-q_j^{1-\theta}\ell_j^\theta-o(a).
\tag{321.5}
$$
The denominators and logarithmic constant contribute $o(a)$. Use (321.2) only once, distributing $c_p\mu_p\ell_j$ to site $j$ according to (321.3). Since $w_j\ge\ell_j$, the adjusted scalar expression is bounded below by
$$
\ell_j+q_j-q_j^\theta\ell_j^{1-\theta}-q_j^{1-\theta}\ell_j^\theta
=(\ell_j^\theta-q_j^\theta)(\ell_j^{1-\theta}-q_j^{1-\theta})\ge0.
\tag{321.6}
$$
Both factors compare the same two nonnegative numbers. This exact identity works for every real $p>1$, including $p=2$ and either side of it. The orthogonality in (321.3) prevents double use of the entropy payment.

## 322. Completion of critical singular selection

For a divergent-offset site outside $\mathcal C$, (320.5)'s negative remainder is $o(a)$. If the limiting ratio $s_*<1$, then $s_*>\mu_*$, $b_j/\beta$ stays bounded below, and $q_j/a\to0$ exponentially. If $s_*=1$, use $t_j\ge3\beta/4$ and $b_j\ge1$ eventually to dominate $q_j(\beta/b_j)^A$ by $e^{-3\beta/4}\beta^A=o(a)$.

For bounded offsets it is useful to keep the exact nonnegative field separate:
$$
B_j=c_pg(b_j/\beta)w_j+R_j.
$$
After division by $c_pa$, the coefficient of $w_j$ in $R_j$ tends to one, its $q_j$ and logarithmic terms vanish, and its two mixed weights are
$$
\frac{u_j}{a}=\frac U a e^{\theta b_j},\qquad
\frac{v_j}{a}=\frac V a e^{(1-\theta)b_j}.
\tag{322.1}
$$
For a positive finite limiting offset, $w_j\to0$, and both mixed traces tend to zero, so $R_j/(c_pa)\to0$. For $b_j\to0$, choose a further subsequence with $U/a\to\omega_*$. On the limiting warm product state, the actual signed traces both equal
$$
|\langle\xi,L_j\xi\rangle|^2\le w_j^\infty(1-w_j^\infty),
\qquad w_j^\infty=\langle\xi,P_{j,0}^C\xi\rangle.
\tag{322.2}
$$
The warm factor is $\operatorname{Tr}(D_W^{1-\theta_*}P_j^WD_W^{\theta_*}(P_j^W)^*)=1$. The cold inequality is Cauchy–Schwarz between the empty and occupied subspaces; no real-vector or product-vector restriction is made. As the weights in (322.1) now sum to one in the limit,
$$
\lim R_j/(c_pa)=w_j^\infty-|\langle\xi,L_j\xi\rangle|^2
\ge(w_j^\infty)^2.
$$
Combine these bounds with the critical entropy compensation (321.2)–(321.6). Drop the nonnegative warm energy, retained fields and unused entropy payment in (319.2). Nonpositivity implies
$$
0\ge\sum_{j:\,b_j\to0}(w_j^\infty)^2.
$$
All other sites were already occupied by (320.6). Thus every cold bit of $\xi$ is occupied, proving (320.2). Every possible cluster point is the same, which also proves the asserted uniform convergence. The exact moving Gibbs family $D_{\boldsymbol t}$ has $\Delta=0$ at every finite temperature and converges to (320.2); the limit is therefore attained. A one-site Young remainder alone is merely $O(a)$ at critical separation; the actual spectral entropy payment is essential to this proof.

## 323. A uniform p-to-one expansion at arbitrary cold rates

The rest of the append uses a different exponent regime: $p\downarrow1$, with no critical-separation hypothesis. Fix any nonempty compact set $\mathcal K$ of faithful densities. All cold $t_j\to\infty$ at arbitrary rates. Put
$$
\varepsilon=1/p'=1-1/p,\quad L_\beta=\varepsilon\beta,
\quad x_j=\varepsilon t_j,\quad f(x)=1-e^{-x},
\qquad
K_j=\frac{f(x_j)-s_jf(L_\beta)}{2\varepsilon(1-\varepsilon)}.
\tag{323.1}
$$
The quantities $K_j$ are nonnegative by concavity of $f$ and $f(0)=0$. Let $Q_j$ denote exactly §309.1's signed logarithmic derivative,
$$
Q_j(\rho)=\operatorname{Tr}(\rho\log\rho\,P_{m+j,0})
-\operatorname{Tr}(\rho J_{m+j}\log\rho J_{m+j}^*).
$$
Then, uniformly on $\mathcal K$,
$$
\Delta_{p,\boldsymbol t}=E_{W,p}-\alpha_p(\beta)H
+\sum_jK_jw_j+\frac12\sum_je^{-x_j}Q_j+\mathcal R,
\tag{323.2}
$$
with the refined bound, for $0<\varepsilon\le1/2$ and sufficiently large temperatures,
$$
|\mathcal R|\le C_{\mathcal K}\left[
\varepsilon\sum_j e^{-x_j}+\beta u+\sum_j(1+t_j)u_j\right],
\quad u=e^{-(1-\varepsilon)\beta},\quad u_j=e^{-(1-\varepsilon)t_j}.
\tag{323.3}
$$
Replacing $E_{W,p}$ by $E_{W,1}$ adds $O_{\mathcal K}(\varepsilon)$. Thus the coarser error is $O_{\mathcal K}(\varepsilon+\beta u+\sum_j(1+t_j)u_j)=o(1)$ for every schedule under consideration.

To verify the expansion, put $v=e^{-L_\beta}$, $v_j=e^{-x_j}$, so $c_p=[2\varepsilon(1-\varepsilon)]^{-1}$. Uniform matrix-power expansion on the faithful compactum gives
$$
M_j=1-w_j+O_{\mathcal K}(\varepsilon),\qquad
M'_j=w_j-\varepsilon Q_j+O_{\mathcal K}(\varepsilon^2).
$$
The zero-order scalar substitution in the exact energy is exactly
$$
c_p(1-v_j)\frac{w_j-u_j(1-w_j)}{1+u_jv_j}.
\tag{323.4}
$$
Its difference from $c_p(1-v_j)w_j$ is bounded by $C t_ju_j$, since $1-v_j\le\varepsilon t_j$. No assumption $u_j/\varepsilon\to0$ is used. The remaining mixed terms give $v_jQ_j/2+O_{\mathcal K}(\varepsilon v_j+u_j)$, including the denominator error. At the cap,
$$
g=f(L_\beta)\frac{1-u}{1-uv},\qquad
\alpha_p(\beta)=\frac{c_p f(L_\beta)}\beta+O(u),
\tag{323.5}
$$
because $g-f(L_\beta)=-u f(L_\beta)^2/(1-uv)$ and $f(L_\beta)\le\varepsilon\beta$. In particular $\alpha_p$ is uniformly bounded. Subtracting its exact cold field in (319.2) gives $K_jw_j$ with error $O(\beta u)$; the Gibbs logarithmic constants are $O(\sum_jq_j)$, included in (323.3). Smooth expansion of the fixed finite-temperature warm cells gives $E_{W,p}=E_{W,1}+O_{\mathcal K}(\varepsilon)$, proving all assertions.

The limiting warm energy is nonnegative and satisfies (308.4),
$$
E_{W,1}\ge\tfrac12 D(\rho\Vert D_W\otimes\rho_C).
\tag{323.6}
$$
It vanishes exactly on $D_W\otimes\sigma$: necessity follows from (323.6), and sufficiency from the exact warm zero set for every $p>1$.

## 324. All finite crossover windows, including L=0

Recall
$$
A_L=\frac{1-e^{-L}}{2L},\quad A_0=\tfrac12,\qquad
\kappa_L=A_L-\tfrac12e^{-L},\qquad
F_L=E_{W,1}-A_LH+\tfrac12e^{-L}\sum_jQ_j.
$$
The coefficient $\kappa_L$ is §310's $b_L$, renamed here to distinguish it from the offsets. By corrected §311,
$$
F_L\ge(\tfrac12-A_L)D(\rho\Vert D_W\otimes\rho_C)
+\kappa_LS(\rho_C)+\tfrac12e^{-L}\sum_j\eta_j(\rho)>0,
\quad 0\le L<\infty,
\tag{324.1}
$$
where $\eta_j=Q_j-[S(R_j^0\rho)-S(\rho)]>0$ uses the actual signed reset. In particular the strict term remains at $L=0$, when both preceding coefficients vanish. Only the corrected entropy comparison is used.

**Finite positive L.** Suppose $L_\beta\to L\in(0,\infty)$. If every $b_j\to b_j^*<\infty$, then uniformly on $\mathcal K$,
$$
\Delta_{p,\boldsymbol t}\longrightarrow F_L+\kappa_L\sum_jb_j^*w_j.
\tag{324.2}
$$
Its attained minimum is strictly positive. If some $b_j\to\infty$, then $\min_{\mathcal K}\Delta_{p,\boldsymbol t}\to+\infty$.

Here are the endpoint ratio checks for the latter assertion. For $s_j\to1$, the mean value theorem gives $K_j/b_j\to\kappa_L>0$ whenever $b_j>0$, and $K_j=0$ exactly for $b_j=0$. For $s_j\to s\in(0,1)$, strict concavity makes $f(sL)-sf(L)>0$, hence $K_j\to\infty$. If $s_j\to0$, use the exact identity
$$
\frac{K_j}{t_j}=\frac1{2(1-\varepsilon)}
\left(\frac{f(x_j)}{x_j}-\frac{f(L_\beta)}{L_\beta}\right)
\longrightarrow\frac12\left(1-\frac{f(L)}L\right)>0.
\tag{324.3}
$$
As $t_j\to\infty$, this again forces divergence. These cases exhaust subsequences of every temperature ratio. All terms of (323.2) other than the occupation costs are uniformly bounded, and $w_j$ has a positive floor on $\mathcal K$. This proves the claimed divergence and the finite-offset limit.

**The L=0 window.** Suppose $L_\beta\to0$. Uniformly for $0\le s\le1$, the interpolation error for $f$, whose negative second derivative lies between $e^{-L_\beta}$ and one, gives
$$
\frac{e^{-L_\beta}}{4(1-\varepsilon)}\varepsilon t_jb_j
\le K_j\le
\frac1{4(1-\varepsilon)}\varepsilon t_jb_j.
\tag{324.4}
$$
Thus $K_j=(\varepsilon t_jb_j/4)(1+o(1))$ with a relative error uniform over all ratios, including ratios tending to zero or one. A zero coefficient at an endpoint is exactly zero. If
$\varepsilon t_jb_j\to\gamma_j\in[0,\infty)$ for every $j$, then
$$
\Delta_{p,\boldsymbol t}\longrightarrow F_0+\tfrac14\sum_j\gamma_jw_j
\tag{324.5}
$$
uniformly, with strictly positive attained minimum. If one such product tends to infinity, the minimum tends to infinity. Indeed $x_j\le L_\beta\to0$, so all derivative weights tend to one, and $\alpha_p\to1/2$.

These results also imply eventual strict positivity for nonconvergent schedules with bounded $L_\beta$. A hypothetical nonpositive sequence has a subsequence with $L_\beta\to L<\infty$. Unbounded occupation cost contradicts the uniformly bounded remaining terms and the positive occupation floor. Otherwise take convergent cost subsequences: for $L>0$ the preceding ratio checks force bounded offsets; for $L=0$, (324.4) bounds the products. Equations (324.1)–(324.5) then contradict nonpositivity.

## 325. Large L, exact cold scales and attained secondary minima

Suppose $L_\beta\to\infty$ while $\varepsilon\to0$. First, a site with $t_j\le\beta/2$ forces $K_j\to\infty$ along that subsequence. If $x_j\ge1$, its numerator in (323.1) is at least $1-e^{-1}-1/2>0$. If $x_j<1$, use
$f(x_j)\ge(1-e^{-1})x_j$ and $s_jf(L_\beta)\le x_j/L_\beta$; division by $2\varepsilon(1-\varepsilon)$ bounds $K_j$ below by a positive constant times $t_j$. Both bounds diverge under the standing assumptions.

For $t_j\ge\beta/2$, the exact secant identity gives, when $b_j>0$,
$$
K_j=\frac{b_j}{2L_\beta(1-\varepsilon)}
\left[f(L_\beta)-L_\beta\,
\frac{f(L_\beta)-f(x_j)}{L_\beta-x_j}\right].
\tag{325.1}
$$
The secant slope lies between $e^{-L_\beta}$ and $e^{-L_\beta/2}$. Consequently
$$
K_j=\frac{b_j}{2L_\beta}(1+o(1))
\tag{325.2}
$$
uniformly throughout the half-cap interval, with $K_j=0$ exactly when $b_j=0$. This is a relative estimate, so it also applies to arbitrarily small positive offsets.

If $b_j/L_\beta\to d_j<\infty$ for all sites, (323.2) gives the uniform unscaled limit
$$
\Delta_{p,\boldsymbol t}\longrightarrow E_{W,1}+\tfrac12\sum_jd_jw_j.
\tag{325.3}
$$
If any $d_j>0$, its minimum is strictly positive. If some $b_j/L_\beta\to\infty$, the minimum tends to infinity, by the below-half-cap check or (325.2). These statements cover all temperature ratios, not just ratios bounded away from zero.

It remains to resolve the secondary scale when
$B=\max_jb_j=o(L_\beta)$.
All $t_j\ge\beta/2$ eventually. Crucially, (323.2)–(323.3), retaining the exact $E_{W,p}$, give
$$
\Delta_{p,\boldsymbol t}=E_{W,p}-\alpha_p(\beta)H+\sum_jK_jw_j
+o_{\mathcal K}(1/L_\beta),
\qquad L_\beta\alpha_p(\beta)\longrightarrow\tfrac12.
\tag{325.4}
$$
To verify the smaller error, put the bounded $Q_j$ terms into the remainder as well. Multiplying their bound and (323.3) by $L_\beta$ gives at most constants times
$$
L_\beta e^{-L_\beta/2}
+L_\beta\beta e^{-(1-\varepsilon)\beta}
+L_\beta(1+\beta)e^{-(1-\varepsilon)\beta/2}\longrightarrow0.
$$
Here $L_\beta\le\beta/2$ for small $\varepsilon$. There is no bare $O(\varepsilon)$ term in this estimate. In general $L_\beta\varepsilon$ need not tend to zero, so replacing $E_{W,p}$ by $E_{W,1}$ before this rescaling would be unjustified.

Let
$$
\mathcal Z=\mathcal K\cap\{D_W\otimes\sigma:\sigma\text{ is a cold density}\}.
$$
The unscaled uniform limit in this small-offset case is $E_{W,1}$. If $\mathcal Z=\varnothing$, the minimum converges to $\min_{\mathcal K}E_{W,1}>0$. If $\mathcal Z\ne\varnothing$, all cold factors in $\mathcal Z$ are faithful and the following sharp limits hold.

If $b_j\to b_j^*<\infty$ for all $j$, then
$$
L_\beta\min_{\rho\in\mathcal K}\Delta_{p,\boldsymbol t}(\rho)
\longrightarrow
\frac12\min_{D_W\otimes\sigma\in\mathcal Z}
\left[S(\sigma)+\sum_j b_j^*\operatorname{Tr}\sigma P_{j,0}^C\right]>0.
\tag{325.5}
$$
If instead $B\to\infty$, $B=o(L_\beta)$, and $b_j/B\to\lambda_j$, then
$$
\frac{L_\beta}{B}\min_{\rho\in\mathcal K}\Delta_{p,\boldsymbol t}(\rho)
\longrightarrow
\frac12\min_{D_W\otimes\sigma\in\mathcal Z}
\sum_j\lambda_j\operatorname{Tr}\sigma P_{j,0}^C>0.
\tag{325.6}
$$
The minima on the right are attained. In (325.5), faithfulness and $k\ge1$ make the cold entropy minimum positive. In (325.6), $\lambda_j\ge0$, $\max_j\lambda_j=1$, and all occupations have a positive uniform floor on $\mathcal Z$.

For both formulas, evaluate (325.4) at a minimizing product in $\mathcal Z$ for the upper bound; its warm energy vanishes for every $p$. Actual minimizing states have $E_{W,p}\to0$, by this upper bound and the vanishing other unscaled terms, so every cluster point belongs to $\mathcal Z$ by (323.6). For the lower bound retain the nonnegative, exactly scaled warm energy. In (325.5), $L_\beta K_j\to b_j^*/2$ and $H(D_W\otimes\sigma)=-S(\sigma)$. In (325.6), $(L_\beta/B)K_j\to\lambda_j/2$ and the entropy term vanishes after this rescaling. Continuity on $\mathcal K$ gives the matching lower bounds. A fixed minimizing product attains each leading coefficient; no exact finite-parameter product minimizer is asserted.

Together §§324–325 imply eventual strict positivity on every fixed faithful compactum for every joint schedule $p\downarrow1$, $\min_jt_j\to\infty$. To spell out the remaining subsequence argument: at $L_\beta\to\infty$, unbounded $\max_jK_j$ contradicts any nonpositive sequence. With bounded costs, the half-cap tests force bounded $b_j/L_\beta$; extract limits $d_j$. A positive $d_j$ invokes (325.3). If all are zero, then $B=o(L_\beta)$; pass either to bounded convergent offsets and (325.5), or to $B\to\infty$, extract $b_j/B$, and apply (325.6). The empty-$\mathcal Z$ case was already positive. This also handles oscillating schedules without imposing convergence of their ratios in the theorem's overall conclusion.

## 326. Audit outcome, attribution and precise boundary

Both supplied claims survive this audit. The critical proof requires the squared square-root rank approximation to obtain $\operatorname{Tr}\rho_L=O(a)$, the actual additive spectral entropy estimate, the orthogonal signed flipped subspaces, and the exact factorization (321.6). The p-to-one proof requires the uniform secant-gap estimate at $L=0$, the endpoint ratio checks, and the refined error with $E_{W,p}$ retained. These justifications are supplied above; no mathematical claim has been retracted.

The first result concerns arbitrary-rank nonpositive states for exponents in compact subsets of $(1,\infty)$, under the critical lower bound on all cold temperatures. It is a singular-selection statement. The second concerns fixed faithful compacta for $p\downarrow1$, at completely arbitrary diverging cold rates; its small $1/L_\beta$ and $B/L_\beta$ scales describe attained leading minima there. The two quantifiers are distinct. Neither result proves finite-parameter positivity in a shrinking neighborhood of the singular occupied state, nor the unrestricted signed-spin inequality in Wu's Remark 3.15 or Conjecture 3.14.

Wu v1 supplies the problem, physical normalization and coefficient. The signed realization, warm square-root gap and projection entropy estimate are the inherited inputs §§299–305; the finite-window positivity uses the corrected §311. The two retained draft files supply the proposed extensions, and the present append supplies their independent analytic audit and expanded proofs. This is ordinary mathematical verification, without a new Lean proof, build, official acceptance, literature-wide novelty claim, or additional referee consensus. Source files were read at the pinned revision; source publication and final numbering belong to the owner.

## 327. First-order rigidity of the actual low spectral tail

**Theorem 327.1.** Under the critical-separation hypothesis, let $a=e^{-\beta/p}+e^{-\beta/p'}$ and $\rho_L$ be the spectral part below the largest $d_W$ eigenvalues. For every family with nonpositive deficit,
$$
E_{W,p}=o(a),\qquad
\left\|\rho_L-D_W\otimes
  \sum_{j\in C}e^{-t_j}|e_j\rangle\langle e_j|\right\|_1=o(a),
$$
where $|e_j\rangle$ has only the $j$th cold site empty. The cap is $\beta=\max_jt_j$.

Proof. The square-root projection estimates at the critical separation give a Hilbert–Schmidt distance $O(\sqrt a)$ from the square root of a rank-$d_W$ warm Gibbs product. The minimum squared Hilbert–Schmidt approximation error by a matrix of rank at most $d_W$ gives $\ell=\operatorname{Tr}\rho_L=O(a)$. Thus $\rho_L/a$ ranges over a compact set in fixed dimension. The already determined cold limit is the fully occupied line. Its flipped projections from the critical-site argument are exactly $P_j=I_W\otimes|e_j\rangle\langle e_j|$.

On any converging subsequence used in that argument, the bounded-offset mixed remainder divided by $a$ tends to zero at the fully occupied limit. Its remaining occupation field is nonnegative. Each other noncritical contribution is bounded below by $-o(a)$ and has $q_j=e^{-t_j}=o(a)$. Write $\theta=1/p$, $m=\min(\theta,1-\theta)$, $u_j=q_j^\theta$, and $v_j=q_j^{1-\theta}$. At each critical site put $\ell_j=\operatorname{Tr}\rho_LP_j$ and identify the range of $P_j$ with the warm space. Keeping the two nonnegative mixed-trace gaps in the critical compensation gives
$$
\begin{aligned}
\Delta \ge E_{W,p}+c_p m\left(\ell-\sum_j\ell_j\right)
+c_p\sum_j\Big[(1-m)(w_j-\ell_j)
  +(\ell_j^\theta-u_j)(\ell_j^{1-\theta}-v_j)+G_j\Big]-o(a),\\
G_j=u_j\left[\ell_j^{1-\theta}
 -\operatorname{Tr}(P_j\rho_L^{1-\theta}P_j D_W^\theta)\right]
 +v_j\left[\ell_j^\theta
 -\operatorname{Tr}(P_j\rho_L^\theta P_j D_W^{1-\theta})\right].
\end{aligned}
$$
The sums run over critical sites. To obtain this inequality, use the actual leading high-low mixed terms before bounding them by powers of $\ell_j$. Their approximations have error $o(a)$ after multiplication by $u_j,v_j$, as in the critical proof. Operator concavity under compression and Schatten Hölder against the trace-one $D_W$ make each bracket in $G_j$ nonnegative. Every retained term is nonnegative, so nonpositivity forces each to be $o(a)$.

Along a subsequence let $q_j/a\to r_j$, $\rho_L/a\to T$, and $p\to p_*$. The critical-separation bound makes the $q_j/a$ bounded. Dividing the scalar product of differences by $a$ gives
$(x_j^{\theta_*}-r_j^{\theta_*})(x_j^{1-\theta_*}-r_j^{1-\theta_*})=0$,
where $x_j=\operatorname{Tr}TP_j$. Hence $x_j=r_j$, including $r_j=0$. For $r_j>0$, the normalized multipliers $u_j/a^\theta$ and $v_j/a^{1-\theta}$ converge to $r_j^{\theta_*}$ and $r_j^{1-\theta_*}$. Both are positive, so $G_j/a\to0$ gives equality in
$$
\operatorname{Tr}(P_jT^sP_j D_W^{1-s})
 \le \operatorname{Tr}((P_jTP_j)^s D_W^{1-s})
 \le (\operatorname{Tr}P_jT)^s
$$
for $s=1-\theta_*\in(0,1)$. In the first equality, faithfulness of $D_W^{1-s}$ makes the positive compression defect zero. The resolvent representation of $x^s$ writes that defect as a positively weighted integral of
$P_j(T+\lambda I)^{-1}P_j-(P_jTP_j+\lambda I)^{-1}$ on the range of $P_j$. This gap is positive by the Schur complement formula. Vanishing for any $\lambda>0$ forces the cross block of $T$ to be zero. Thus $P_j$ reduces $T$. The second equality is the equality case of Schatten Hölder for positive matrices and gives $P_jTP_j=r_j D_W$ on that range. For $r_j=0$, positivity and the zero compressed trace give $TP_j=0$. Finally $\ell-\sum_j\ell_j=o(a)$ leaves no positive mass on the orthogonal complement. Every such subsequential limit equals the stated sum of Gibbs blocks, proving the trace-norm expansion. $\square$

The true moving Gibbs family has the same leading low spectrum. The retained single-empty probabilities are $e^{-t_j}/\prod_i(1+e^{-t_i})$, with denominator $1+O(a)$. The sum of all multiple-empty probabilities is $O(a^2)$ because the number of modes is fixed and every $e^{-t_j}=O(a)$. This gives the same first-order comparison directly on the moving minimizer.

## 追加锚（本行以下为增补区）

## 328. Zero finite-p conditional constant with a qubit auxiliary system

We use Wu's physical time, ordinary trace, natural logarithms and unhalved energy: [arXiv:2610.33686v1, (2.1), (2.4), (3.54)–(3.55)](https://arxiv.org/html/2610.33686v1#S3.E54). The normalization is that of §§299,312, and the modified endpoint is that of §§307–308. These sections and III §80 were read at Theory revision `60ba15962911c678ef2b6df018524d27dba88bdc`; the main-repository comparisons below use `1869731339c566e740ccccea03dabd1da4419389`.

Write $p'=p/(p-1)$, $r=1/p$, $s=1/p'=1-r$ and $c_p=pp'/2=1/(2rs)$. For a normalized density and a physical jump $J$, put $Q=JJ^*$ and $q=e^{-t}$. The exact energy is
$$
E_{p,t}(\rho;J)=\frac{c_p}{1+q}\left[
\operatorname{Tr}\rho\{Q+q(I-Q)\}
-q^r\operatorname{Tr}(\rho^sJ\rho^rJ^*)
-q^s\operatorname{Tr}(\rho^rJ\rho^sJ^*)\right].
\tag{328.1}
$$
In particular the coefficient $q^r$ multiplies the trace with $\rho^s$ first. To check the connection with Wu directly, let $\Sigma$ be the faithful reference, $\Sigma J=qJ\Sigma$, $F=\Sigma^{1/(2p)}$, and $X=F^{-1}\rho^{1/p}F^{-1}$. With $K_J(X)=\{J^*J,X\}/2-J^*XJ$, the positive generator is
$$
\mathcal L_J=\frac{2q}{1+q}K_J+\frac{2}{1+q}K_{J^*}.
$$
Substitution into $(pp'/4)\operatorname{Tr}(\rho^sF\mathcal L_J(X)F)$ gives (328.1), while Wu's entropy is $D(\rho\Vert\Sigma)$. Thus no factor of two or Gibbs logarithm has been removed. More generally the original homogeneous deficit is $T$ times the normalized deficit when $T=\operatorname{Tr}(FXF)^p$ and $\rho=(FXF)^p/T$.

Every energy in (328.1) is nonnegative. Indeed, in an eigenbasis of $\rho$ it equals
$$
\frac{c_p}{1+q}\sum_{i,\ell}
(\lambda_i^r-q^r\lambda_\ell^r)
(\lambda_i^s-q^s\lambda_\ell^s)
|\langle i|J|\ell\rangle|^2\ge0.
\tag{328.2}
$$
The two scalar differences always have the same sign.

**Theorem 328.1.** Fix any $0\le t<\infty$, any $1<p<\infty$, and any $0<\kappa<1$. A two-dimensional ordinary auxiliary system already gives
$$
\inf_{\substack{\rho>0,\ \operatorname{Tr}\rho=1\\
 D(\rho\Vert d_t\otimes\rho_K)>0}}
\frac{E_{p,t}(\rho;e\otimes I_K)}
{D(\rho\Vert d_t\otimes\rho_K)}=0,
\qquad e=|0\rangle\langle1|.
\tag{328.3}
$$
The infimum remains zero if the system marginal is required to equal $d_t$. Here the auxiliary marginal is allowed to vary; no uniform positive lower spectral bound is imposed on it.

Proof. Put $a=q/(1+q)$, $b=1/(1+q)$, $d_t=\operatorname{diag}(a,b)$, and
$$
\begin{gathered}
\tau_\epsilon=\operatorname{diag}(\epsilon,1-\epsilon),\qquad
\Sigma_\epsilon=d_t\otimes\tau_\epsilon,\qquad
A=a(1-\epsilon),\quad B=b\epsilon,\quad
C=b(1-\epsilon),\quad D=a\epsilon,\\
\rho_\epsilon=
\begin{pmatrix}
D&0&0&0\\
0&A&\sqrt{\kappa AB}\,e^{i\phi}&0\\
0&\sqrt{\kappa AB}\,e^{-i\phi}&B&0\\
0&0&0&C
\end{pmatrix},\qquad 0<\epsilon<1.
\tag{328.4}
\end{gathered}
$$
The basis is $00,01,10,11$, with empty before occupied. The coupled determinant is $(1-\kappa)AB>0$, so the state is faithful. Its actual marginals are $d_t$ and $\tau_\epsilon$; the phase $\phi$ is arbitrary.

Both exchange signs and both occupation gauges can be checked on this same state. For $\eta\in\{0,1\}$ the forward jumps are $J_1=e\otimes I$, $J_2=Z^\eta\otimes e$, and the backward jumps are $\widehat J_1=e\otimes Z^\eta$, $\widehat J_2=I\otimes e$, where $Z=\operatorname{diag}(1,-1)$. The gauge unitary is $W_\eta=\operatorname{diag}(1,1,1,(-1)^\eta)$. It conjugates the two pairs and fixes both $\rho_\epsilon$ and $\Sigma_\epsilon$. For a jump at equilibrium empty mass $h$, its actual reset is
$$
\mathsf R(\omega)=hQ\omega Q+(1-h)(I-Q)\omega(I-Q)
+hJ\omega J^*+(1-h)J^*\omega J.
\tag{328.5}
$$
At the first site take $h=a$; at the second take $h=\epsilon$. Direct substitution gives $\mathsf R_1\rho_\epsilon=\mathsf R_2\rho_\epsilon=\Sigma_\epsilon$ in either gauge. All same-site compressions of powers of (328.4) are diagonal on the other site, so the sign strings cancel in the mixed traces. These are properties of this family; general partial traces need not be invariant under a signed gauge change.

Let $\lambda_+>\lambda_->0$ be the eigenvalues of the $A,B$ block, and let $m$ be the squared projection of its upper eigenline onto $|10\rangle$. Define
$$
f_u=\frac{[\rho_\epsilon^u]_{01,01}}{A^u}
=(1-m)(\lambda_+/A)^u+m(\lambda_-/A)^u,
\quad
g_u=\frac{[\rho_\epsilon^u]_{10,10}}{B^u}
=m(\lambda_+/B)^u+(1-m)(\lambda_-/B)^u.
\tag{328.6}
$$
In particular $f_0=f_1=g_0=g_1=1$. If $U=2-f_r-f_s$ and $V=2-g_r-g_s$, (328.1) gives the exact identities
$$
E_1=c_pb(AU+DV),\qquad
E_2=c_p(1-\epsilon)(DU+BV).
\tag{328.7}
$$
Here $E_1=E_{p,t}(\rho_\epsilon;J_1)$ and $E_2=E_{p,\beta}(\rho_\epsilon;J_2)$ with $\beta=\log((1-\epsilon)/\epsilon)$. For example $q^rA^sC^r=A$ and $q^rD^sB^r=D$ give the two first-site baseline products. At the second site the corresponding products are $D$ and $B$. This verifies all temperature weights in (328.7).

Set $T=\log(1/\epsilon)$ and $G_p(\kappa)=2-(1-\kappa)^r-(1-\kappa)^s$. Elementary diagonalization gives
$$
\lambda_+=A+\kappa B+O(B^2/A),\quad
\lambda_-=(1-\kappa)B+O(B^2/A),\quad
m=\kappa B/A+O(B^2/A^2).
$$
Consequently $f_u=1-(1-u)\kappa B/A+o(\epsilon)$ and $g_u=(1-\kappa)^u+o(1)$, uniformly for $u$ in a compact subset of $(0,1)$. The reference is diagonal and the diagonals agree, so its full relative entropy is exactly
$$
\begin{aligned}
\mathcal D_\epsilon
&:=D(\rho_\epsilon\Vert\Sigma_\epsilon)
=\lambda_+\log\lambda_++\lambda_-\log\lambda_-
-A\log A-B\log B\\
&=\kappa b\epsilon T+O(\epsilon).
\end{aligned}
\tag{328.8}
$$
Indeed the high-mass shift is $\kappa B+O(\epsilon^2)$, while the low-mass change contributes $-\kappa B\log B+O(\epsilon)$. Substituting the power expansions into (328.7) proves
$$
\begin{aligned}
E_1&=c_pb[\kappa b+aG_p(\kappa)]\epsilon+o(\epsilon),\\
\frac{E_1}{\mathcal D_\epsilon}
&=\frac{c_p}{T}\left[b+\frac{aG_p(\kappa)}\kappa\right](1+o(1)).
\end{aligned}
\tag{328.9}
$$
The entropy is positive since $\rho_\epsilon\ne\Sigma_\epsilon$. Equations (328.2) and (328.9) prove the infimum assertion. All fixed-$p$ errors above are uniform on compact subsets of $(1,\infty)$, with $t,\kappa$ fixed. A scalar auxiliary system instead has Wu's strictly positive sharp one-qubit coefficient $\alpha_p(t)$. $\square$

## 329. The second physical mode pays the entropy cost

For $\epsilon\downarrow0$, $\beta=\log((1-\epsilon)/\epsilon)\ge t$ eventually. Thus $\Sigma_\epsilon=d_t\otimes d_\beta$ is the actual two-mode Gibbs state and $\beta$ is the actual cap. Wu's exact coefficient is
$$
\alpha_p(\beta)=\frac{c_p}{\beta}
\frac{(1-e^{-r\beta})(1-e^{-s\beta})}{1-e^{-\beta}},
\qquad \alpha_p(0)=\tfrac12.
\tag{329.1}
$$
In particular $\beta\alpha_p(\beta)/c_p\to1$ for fixed $p$. Equations (328.7)–(328.8) give
$$
\begin{aligned}
E_2&=c_pbG_p(\kappa)\epsilon+o(\epsilon),\\
\alpha_p(\beta)\mathcal D_\epsilon
&=c_p\kappa b\epsilon+o(\epsilon),\\
\Delta_p&:=E_1+E_2-\alpha_p(\beta)\mathcal D_\epsilon\\
&=c_pb[(1+a)G_p(\kappa)-a\kappa]\epsilon+o(\epsilon).
\end{aligned}
\tag{329.2}
$$
For $x=1-\kappa\in(0,1)$, strict concavity gives $x^r<1-r\kappa$ and $x^s<1-s\kappa$. Hence $G_p(\kappa)>\kappa$. The cold energy alone therefore exceeds the leading full entropy cost by $c_pb(G_p(\kappa)-\kappa)\epsilon$, and the total leading deficit in (329.2) is strictly positive. This holds for both exchange signs and both gauges, on the very states proving (328.3).

For clarity, the energy payment is different from the remainder in §312. Let
$$
H_W=\operatorname{Tr}\rho_\epsilon\log\rho_\epsilon
-\operatorname{Tr}d_t\log d_t
=\mathcal D_\epsilon-S(\tau_\epsilon).
$$
The exact entropy and remainder identities are
$$
\begin{gathered}
\mathcal D_\epsilon=H_W+\beta\epsilon+\log(1+e^{-\beta}),\qquad
\beta\epsilon+\log(1+e^{-\beta})=S(\tau_\epsilon),\\
\mathcal R_2=E_2-\alpha_p(\beta)
[\beta\epsilon+\log(1+e^{-\beta})],\qquad
\Delta_p=E_1-\alpha_p(\beta)H_W+\mathcal R_2.
\tag{329.3}
\end{gathered}
$$
Indeed these are precisely (312.4)–(312.6), with zero cold offset. At fixed $p$,
$\mathcal R_2/\epsilon\to c_p[bG_p(\kappa)-1]$, which can be negative. No positivity of this differently subtracted remainder is asserted; the full Gibbs and normalization terms are retained.

## 330. Uniform crossover at the modified endpoint

**Theorem 330.1.** Keep $t,\kappa,\phi$ fixed. Along every joint path $\epsilon\downarrow0$, $p\downarrow1$, put $s=1/p'$ and $T=\log(1/\epsilon)$. Without requiring $sT$ to converge,
$$
\frac{E_1}{\mathcal D_\epsilon}
\sim\frac{E_2}{\mathcal D_\epsilon}
\sim\alpha_p(\beta)
\sim\frac{1-e^{-sT}}{2sT},
\qquad
\Delta_p\sim\alpha_p(\beta)\mathcal D_\epsilon.
\tag{330.1}
$$
Every equivalence is relative, including paths with $sT\to\infty$ where the ratios tend to zero. If $sT\to L\in[0,\infty]$, each individual energy ratio and $\alpha_p(\beta)$ converge to
$$
A_L=\frac{1-e^{-L}}{2L},\qquad A_0=\tfrac12,\quad A_\infty=0.
\tag{330.2}
$$

Proof. Fixed-$p$ remainders in §328 are insufficient at this endpoint. Instead use the exact spectral expressions (328.6), for $0<s\le1/2$, and write $h=1-e^{-sT}$. The eigenvalue estimates give
$$
\log(\lambda_+/A)=O(\epsilon),\quad
\log(A/\lambda_-)=T+O(1),\quad
\log(\lambda_+/B)=T+O(1),\quad
\log(\lambda_-/B)=O(1),\quad
m\lambda_+/B=\kappa+O(\epsilon).
$$
In $1-f_s$, separate the high term, bounded by $O(\epsilon s)$, and the low term $m[1-(\lambda_-/A)^s]$. This gives
$$
A(1-f_s)=\kappa B h+O(\epsilon s+\epsilon^2h).
\tag{330.3}
$$
To estimate $g_{1-s}$, use the exact identity $g_1=1$ and extract the eigenvalue factors at exponent one:
$$
1-g_{1-s}=\frac{m\lambda_+}{B}
[1-(\lambda_+/B)^{-s}]
+\frac{(1-m)\lambda_-}{B}
[1-(\lambda_-/B)^{-s}]
=\kappa h+O(s+\epsilon h).
\tag{330.4}
$$
The other two terms satisfy $1-f_{1-s}=O(\epsilon s)$ and $1-g_s=O(s)$. For the first bound differentiate $f_u$ on $1/2\le u\le1$: its high derivative is $O(\epsilon)$ and its low derivative is $O(\epsilon^{3/2}T)=O(\epsilon)$. For the second differentiate $g_u$ on $0\le u\le1/2$: its high derivative is $O(\sqrt\epsilon T)$ and its low derivative is bounded. Compare with $f_1=g_0=1$. All constants depend only on the fixed $t,\kappa$ once $\epsilon$ is small.

It follows that
$$
\begin{aligned}
AU+DV&=\kappa(B+D)h+O(\epsilon s+\epsilon^2h),\\
DU+BV&=\kappa B h+O(\epsilon s+\epsilon^2h).
\end{aligned}
\tag{330.5}
$$
Here $B+D=\epsilon$. Thus both energies are asymptotic to $c_p\kappa b\epsilon h$. The relative error is $O(s/h+\epsilon)$, which tends to zero on every joint path: for $sT\le1$, $h\ge sT/2$, while for $sT\ge1$, $h\ge1-e^{-1}$. Dividing by (328.8) and using $c_p=1/(2s(1-s))$ proves the two energy equivalences, with relative error
$$
O\left(s+\frac{s}{h}+\epsilon+\frac1T\right)=o(1).
$$
Finally $\beta=T+\log(1-\epsilon)=T+O(\epsilon)$. In (329.1), $1-e^{-(1-s)\beta}\to1$, $1-e^{-\beta}\to1$, and
$1-e^{-s\beta}=h+O(s\epsilon)\sim h$. This proves the coefficient equivalence. Each energy is therefore asymptotic to $\alpha_p(\beta)\mathcal D_\epsilon$, so their sum minus that entropy cost has the last equivalent in (330.1). $\square$

At fixed $\epsilon>0$ all temperatures are finite, and (329.1) tends to $1/2$ as $p\downarrow1$. In these conventions the limiting energy is one quarter of the physical entropy production, and §§307–308 give $E_{1,t}\ge\tfrac12D(\rho\Vert\mathsf R_1\rho)$. There is also an exact endpoint check on this family. Each positive Schrödinger generator satisfies $\mathcal L_i^*\rho_\epsilon=\rho_\epsilon-\Sigma_\epsilon$, because the diagonal is at equilibrium and the crossed coherence has decay rate one. Functional calculus on its two-by-two block therefore gives
$$
E_{1,t}(\rho_\epsilon;J_1)
=E_{1,\beta}(\rho_\epsilon;J_2)
=\frac{\kappa AB}{2(\lambda_+-\lambda_-)}
\log\frac{\lambda_+}{\lambda_-}
\sim\frac{\kappa b\epsilon T}{2}.
$$
Thus this family approaches the sharp modified constant. In particular
$$
\lim_{p\downarrow1}\lim_{\epsilon\downarrow0}\frac{E_1}{\mathcal D_\epsilon}=0,
\qquad
\lim_{\epsilon\downarrow0}\lim_{p\downarrow1}\frac{E_1}{\mathcal D_\epsilon}=\tfrac12.
\tag{330.6}
$$
There is no conflict between the zero finite-$p$ conditional constant and complete modified entropy decay at rate two. Symmetry under $p\leftrightarrow p'$ also gives the analogous $p\to\infty$ crossover, with $1/p$ replacing $1/p'$.

## 331. Scope, norm conventions and checked literature status

This disproves a uniform positive comparison between the full conditional Umegaki entropy and just one site's finite-$p$ Wu energy, even with a qubit auxiliary system and an equilibrium system marginal. It invalidates an unrestricted one-site conditional peeling inequality. Estimates retaining the other sites' energies, or allowing dependence on the auxiliary spectrum, remain possible. No claim is made that every possible tensorization argument must use this comparison.

The conclusion is distinct from Wu's original signed-spin problem, where every physical site's energy is present. For this same physical two-mode family the total deficit is eventually strictly positive, by (329.2) and (330.1). Consequently the family neither refutes nor proves Remark 3.15's unrestricted (3.54), or Conjecture 3.14's exact hypercontractive curve. The auxiliary marginal becomes singular as $\epsilon\downarrow0$, so these quantifiers also differ from uniform statements on a fixed faithful compactum.

The [current arXiv record](https://arxiv.org/abs/2610.33686), checked on 6 December 2026, lists v1 only. That text proves the sharp one-qubit finite-$p$ inequality in Theorem 3.1, the sharp crossing-$2$ hypercontractive range and the tracial curve, and complete modified inequalities in §4 and the signed finite models of §5. Its introduction and Remark 3.15 explicitly retain the same-side-of-$2$ exact-time problem as Conjecture 3.14. The modified endpoint is therefore established prior literature, not a new consequence claimed here. This is a checked statement about those sources, without an exhaustive claim about all later literature or priority.

The rotating ancillary family in [Continuation IV §191](WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_IV.md#191-exact-faithful-collapsing-optimum-and-stable-logarithmic-residual) gives a prior passive logarithmic obstruction and cites the sparse-passive generator setting in [Bardet–Rouzé, Theorem 5.1](https://arxiv.org/abs/1803.05379v3). The crossed family here keeps the exact thermal diagonal throughout the variation.

There are also inherited repository counterexamples: at the pinned main revision, [WuCompleteCubicRefutation](https://github.com/the-omega-institute/trureturing/blob/1869731339c566e740ccccea03dabd1da4419389/Blueprint/D5/S3/Quantum/Semigroups/WuCompleteCubicRefutation.md) treats a fixed-marginal tracial cubic extension, and [WuConditionalPowerRefutation](https://github.com/the-omega-institute/trureturing/blob/1869731339c566e740ccccea03dabd1da4419389/Blueprint/D5/S3/Quantum/Semigroups/WuConditionalPowerRefutation.md) treats a two-physical-mode conditional extension at exponent two. The present calculation supplies the zero-constant family for every fixed real $p>1$ and finite $t$, its actual second-mode energy, and its uniform endpoint crossover. It does not claim to be the first ancillary obstruction. The inherited cubic physical bridge `WuTwoTemperatureCubicPhysicalBridge.energy_eq_operator` agrees with the normalization used here; it does not constitute a formal proof of these all-real asymptotics.

Throughout, Wu's symmetric weighted norm is
$$
\|X\|_{p,\Sigma}
=\|\Sigma^{1/(2p)}X\Sigma^{1/(2p)}\|_{S_p},
\qquad \operatorname{Tr}\Sigma=1,
$$
with ordinary unnormalized matrix trace. The conditional comparison uses $\Sigma=d_t\otimes\rho_K$ and the same density $\rho=(\Sigma^{1/(2p)}X\Sigma^{1/(2p)})^p/T$ in both energy and entropy. No completely bounded hypercontractive norm, amalgamated auxiliary norm, right embedding, or dimension-normalized trace is substituted. Those notions require their own definitions and cannot be identified with (328.3) merely by calling an inequality complete.

Wu supplies the problem, physical functional, sharp one-mode coefficient and established modified endpoint. The supplied `wu-complete-gross-obstruction.txt` proposes the family and both asymptotic regimes; §§328–330 independently derive the physical traces, gauge identities and uniform errors. No sign, factor or endpoint error was found in that proof. The distinction between cold energy and cold remainder is made explicit in (329.3). This append is an analytic verification, with no new Lean proof or acceptance claim.

## 追加锚（本行以下为增补区）

## 332. Two physical occupation scales and the exact coherence debit

We continue §§328–330 with their ordinary trace, natural logarithms, exact signed states and unhalved physical energy. In this section the first temperature may also vary. Set
$$
0\le t\le\beta<\infty,\quad
a=\frac1{1+e^t},\quad b=1-a,\quad
\epsilon=\frac1{1+e^\beta},\quad
\Sigma=d_t\otimes d_\beta,
\qquad r=\frac1p,\quad s=1-r,\quad c_p=\frac1{2rs}.
$$
Thus the four diagonal masses in §328 are still $D=a\epsilon$, $A=a(1-\epsilon)$, $B=b\epsilon$, $C=b(1-\epsilon)$. The sole corner is $\sqrt{\kappa AB}\,e^{i\phi}$ between $01$ and $10$, with its conjugate in the reverse position; $\phi$ is arbitrary. Write $\mathcal D=D(\rho\Vert\Sigma)$, $E_1=E_{p,t}(\rho;J_1)$, $E_2=E_{p,\beta}(\rho;J_2)$ and $\Delta=E_1+E_2-\alpha_p(\beta)\mathcal D$. The actual cap is $\beta$. In particular we retain, exactly,
$$
\alpha_p(\beta)=\frac{c_p}{\beta}g_p(\beta),\qquad
g_p(v)=\frac{(1-e^{-rv})(1-e^{-sv})}{1-e^{-v}},
\qquad \alpha_p(0)=\frac12.
\tag{332.1}
$$
This is Wu's (3.55), including its finite-$p$ normalization, and agrees with §§299,312. Put $f_u=[\rho^u]_{01,01}/A^u$, $g_u=[\rho^u]_{10,10}/B^u$, $U=2-f_r-f_s$, $V=2-g_r-g_s$. The exact identities from §328 become
$$
\begin{aligned}
E_1&=c_pb(AU+DV),& E_2&=c_p(1-\epsilon)(DU+BV),\\
\frac{E_1+E_2}{c_p}&=(b+\epsilon)AU+(1+a-\epsilon)BV.
\end{aligned}
\tag{332.2}
$$
Indeed $(1-\epsilon)D=\epsilon A$ and $bD=aB$. All these formulas retain the actual signed jumps: $J_1=e\otimes I$, $J_2=Z^\eta\otimes e$, $\eta\in\{0,1\}$. The backward pair is $e\otimes Z^\eta,I\otimes e$. The diagonal gauge $\operatorname{diag}(1,1,1,(-1)^\eta)$ fixes the state and reference and exchanges the pairs. The compressions of every positive power onto a fixed occupation of either site are diagonal, so every sign string cancels in each mixed trace. No unsigned replacement of a general input is being used.

**Theorem 332.1 (separated Gibbs scales).** Fix $0<\kappa<1$, and let
$$
T=\beta-t\longrightarrow\infty,\qquad x=\frac BA=e^{-T}.
$$
Uniformly for arbitrary $t\ge0$, including $A\to0$,
$$
\mathcal D=\kappa BT+O(B)+O(BxT),\qquad
\|\rho-\Sigma\|_1=2\sqrt{\kappa AB}.
\tag{332.3}
$$
For $p$ in a compact subset of $(1,\infty)$, put $G_p(\kappa)=2-(1-\kappa)^r-(1-\kappa)^s$. Then
$$
\begin{aligned}
\frac{E_1}{c_pB}&=b\kappa+aG_p(\kappa)+o(1),&
\frac{E_2}{c_pB}&=G_p(\kappa)+o(1),\\
\frac{\Delta}{c_pB}
&=(1+a)G_p(\kappa)-a\kappa+\kappa\frac t\beta+o(1).
\end{aligned}
\tag{332.4}
$$
Consequently, when $t\to\infty$ this last expression is $G_p(\kappa)+\kappa t/\beta+o(1)$, with a strictly positive lower limit even if $t=o(\beta)$. The longer expression in (332.4) also covers bounded $t$; its $a$-terms must then be retained.

Proof. After division by $A$, the coupled block is exactly
$$
Y=\begin{pmatrix}1&\sqrt{\kappa x}\,e^{i\phi}\\
\sqrt{\kappa x}\,e^{-i\phi}&x\end{pmatrix}.
$$
Its eigenvalues are $\ell_+=1+\kappa x+O(x^2)$ and $\ell_-=(1-\kappa)x+O(x^2)$; the upper eigenline's weight on the second basis vector is $m=\kappa x+O(x^2)$. All constants depend on $\kappa$, not $A$. Conservation of the block trace cancels the entire affine $\log A$ contribution, giving the exact formula
$$
\mathcal D=A[\ell_+\log\ell_++\ell_-\log\ell_--x\log x].
$$
Expansion proves (332.3); the trace norm follows by diagonalizing the off-diagonal difference. In particular this difference is $o(A)$ and is not $O(B)$, whereas its entropy debit is of order $BT$.

The spectral formulas (328.6), now expressed through $Y$, give $U=\kappa x+o(x)$ and $V=G_p(\kappa)+o(1)$ uniformly on the stated exponent compacta. Substitution in (332.2), using $D/B=a/b$ and $D/A=\epsilon/(1-\epsilon)\le x$, gives the first two limits in (332.4). Also $\beta\to\infty$, $0\le T/\beta\le1$ and $g_p(\beta)\to1$ uniformly, so
$$
\frac{\alpha_p(\beta)\mathcal D}{c_pB}
=\kappa\frac T\beta+o(1).
$$
This proves the deficit formula. Strict concavity gives $G_p(\kappa)>\kappa$, as in §329, hence the displayed coefficient is positive throughout these regimes. $\square$

## 333. Endpoint transfer with two unrelated temperature products

**Theorem 333.1 (uniform two-rate crossover).** Keep $0<\kappa<1$ fixed. Along every path $T=\beta-t\to\infty$, $t\ge0$, $p\downarrow1$, put
$$
s=1/p',\qquad h=1-e^{-sT},\qquad h_\beta=1-e^{-s\beta}.
$$
Without assuming any limits or comparability for $sT$ and $s\beta$,
$$
\begin{gathered}
E_1\sim c_p\kappa Bh,\qquad E_2\sim c_p\kappa Bh,\\
\alpha_p(\beta)\mathcal D\sim c_p\kappa B\frac T\beta h_\beta,\\
\Delta\sim c_p\kappa B\left[2h-\frac T\beta h_\beta\right],
\qquad h\le 2h-\frac T\beta h_\beta\le2h.
\tag{333.1}
\end{gathered}
$$
Every equivalence is relative, including when either exponent-temperature product tends to zero or infinity. The symmetry $p\leftrightarrow p'$ gives the corresponding $p\to\infty$ assertion with $1/p$ in place of $1/p'$.

Proof. The normalized spectral formulas give, for $0<s\le1/2$ and sufficiently small $x=e^{-T}$,
$$
\begin{aligned}
1-f_s&=\kappa xh+O(xs+x^2h),&
1-f_{1-s}&=O(xs),\\
1-g_{1-s}&=\kappa h+O(s+xh),&
1-g_s&=O(s).
\end{aligned}
\tag{333.2}
$$
Here the constants depend only on the fixed $\kappa$. To verify uniformity, write
$$
f_u=(1-m)\ell_+^u+m\ell_-^u,\qquad
g_u=m(\ell_+/x)^u+(1-m)(\ell_-/x)^u.
$$
In $1-f_s$, $\log\ell_+=O(x)$, $\log\ell_-=-T+O(1)$ and $m=\kappa x+O(x^2)$ give the first estimate. In $1-g_{1-s}$, extract the eigenvalue factors at exponent one and use $g_1=1$, $m\ell_+/x=\kappa+O(x)$ and $\log(\ell_-/x)=O(1)$; the second low-eigenvalue contribution is $O(s)$. For the remaining estimates differentiate $f_u$ on $[1/2,1]$ and $g_u$ on $[0,1/2]$. Their derivatives are respectively $O(x)+O(x^{3/2}T)=O(x)$ and $O(\sqrt x\,T)+O(1)=O(1)$, and $f_1=g_0=1$.

Thus $U=\kappa xh+O(xs+x^2h)$ and $V=\kappa h+O(s+xh)$. In (332.2) the leading first-site coefficient simplifies by the exact identity $b(B+D)=B$. At the second site $D/A\le x$ and $1-\epsilon=1+O(x)$. Each energy divided by $c_p\kappa Bh$ is therefore $1+O(s/h+x)$. This error tends to zero: if $sT\le1$ then $h\ge sT/2$, and otherwise $h\ge1-e^{-1}$.

Equation (332.3) gives $\mathcal D\sim\kappa BT$. In (332.1), $r=1-s\to1$, $\beta\to\infty$ and
$$
g_p(\beta)=h_\beta\frac{1-e^{-(1-s)\beta}}{1-e^{-\beta}}
\sim h_\beta.
$$
This proves the entropy-cost equivalent with its exact cap. Concavity of $v\mapsto1-e^{-sv}$, which vanishes at zero, gives $(T/\beta)h_\beta\le h$ because $0<T\le\beta$. The errors in the two energies are $o(c_pBh)$, and the error in the entropy cost is also of that order. The bracket in (333.1) is at least $h$, so subtraction preserves a relative equivalent. $\square$

## 334. Strict positivity at every finite parameter

**Theorem 334.1 (the full crossed Gibbs coherence family).** For every real $p>1$, $0\le t\le\beta<\infty$, $0\le\kappa\le1$ and every phase $\phi$, the state of §332 satisfies
$$
E_1+E_2\ge\alpha_p(\beta)D(\rho\Vert d_t\otimes d_\beta),
\tag{334.1}
$$
with equality exactly when $\kappa=0$. In particular the inequality is strict for the rank-three endpoint $\kappa=1$, as well as for every faithful member with $0<\kappa<1$. It holds for both exchange signs and both occupation gauges.

Proof. Let $\mu_A,\mu_B$ be the spectral probability measures of the coupled block $X$ on its two coordinate vectors. For the respective reference mass $M=A,B$, set $z=\lambda/M$. Its mean is one. Define
$$
F(z)=z+1-z^r-z^s,\qquad G(z)=z\log z-z+1.
$$
Use $0^u=0$ for $u>0$ and $0\log0=0$. Then exactly
$$
U=\mathbb E_A F,\qquad V=\mathbb E_B F,\qquad
\mathcal D=A\mathbb E_A G+B\mathbb E_B G.
\tag{334.2}
$$
The supports of $z$ lie in $[0,1+x]$ and $[0,1+1/x]$, respectively, since $\lambda\le A+B$.

For $z>0$,
$$
\frac{F''(z)}{G''(z)}=rs(z^{-r}+z^{-s})\ge\frac{2rs}{\sqrt z}.
\tag{334.3}
$$
Both functions and their first derivatives vanish at one. Integrating twice, in the appropriate direction from one, proves $F\ge2rsG$ on $[0,1]$ and $F\ge(2rs/\sqrt L)G$ on $[1,L]$. Moreover $F/G$ is nonincreasing on $(1,\infty)$: $F'/G'$ is a weighted average of the decreasing function $F''/G''$ with positive weights $G''$ on $[1,z]$, and $F/G$ is the corresponding weighted average of $F'/G'$ with positive weights $G'$.

For $\beta>0$, the exact cap satisfies
$$
\frac1{g_p(\beta)}
=\frac12\left[\coth\frac{r\beta}{2}+\coth\frac{s\beta}{2}\right]
>\frac1{rs\beta},
\qquad \frac{g_p(\beta)}\beta<rs.
\tag{334.4}
$$
Also $g_p$ is strictly increasing. At $\beta=0$, interpret $g_p(\beta)/\beta$ as $rs$, so $c_prs=1/2$.

For the $A$-measure put $y=e^{-t}\in(0,1]$, so $\epsilon=xy/(1+xy)$. At fixed $x\in(0,1]$ the function
$$
b+\epsilon=\frac1{1+y}+\frac{xy}{1+xy}
$$
decreases in $y$: the derivative has the required sign precisely because $\sqrt x(1+y)\le1+xy$, or $(1-\sqrt x)(1-y\sqrt x)\ge0$. Hence
$$
b+\epsilon\ge\frac12+\frac{x}{1+x}>\frac{\sqrt{1+x}}2.
$$
Together with (334.3) on $[0,1+x]$, this proves $(b+\epsilon)F(z)>rsG(z)$ for every $z\ne1$ in this support.

For the $B$-measure the multiplier is $1+a-\epsilon\ge1$. If $0\le\beta\le1$, its upper support is at most $1+e^\beta\le1+e<4$, so (334.3) gives $F(z)>rsG(z)$ for $z\ne1$. If $\beta\ge1$, put $\xi=\log(1+e^\beta)>\beta$. Monotonicity of $F/G$ on $[1,1+e^\beta]$ and direct substitution give
$$
\frac{F(1+e^\beta)}{G(1+e^\beta)}
=\frac{g_p(\xi)}{\xi/(1-e^{-\xi})-1}
>\frac{g_p(\beta)}\beta.
\tag{334.5}
$$
Indeed the denominator is positive and smaller than $\beta$, since
$$
\beta e^{-\beta}+(1+e^{-\beta})\log(1+e^{-\beta})
\le\frac2e+\frac1{e^2}<1.
$$
Here $\beta e^{-\beta}\le1/e$ for $\beta\ge1$ and $\log(1+u)\le u$ were used. The part $z\le1$ is already covered by (334.3)–(334.4). Thus, on both spectral measures, the corresponding multiplier times $F$ strictly dominates $[g_p(\beta)/\beta]G$ away from one, including the continuous value at zero.

Integrate and use (332.2) and (334.2) to obtain (334.1). When $\kappa>0$, the variance of each spectral variable is positive, since $\langle e_A,X^2e_A\rangle-A^2=\kappa AB>0$ and likewise for $B$; the strict comparison therefore has positive measure. When $\kappa=0$, $\rho=\Sigma$ and both energies and entropy vanish. This also proves the asserted rank-drop case without a faithful approximation. $\square$

The same result holds after adjoining any fixed finite tuple of modes, at temperatures at most $\beta$, in their actual product Gibbs state. Order these spectator modes before the two active modes in the forward gauge, with arbitrary exchange signs. Their energies vanish. The active jumps acquire diagonal spectator parity strings commuting with the spectator Gibbs state, and every mixed trace factors with $\operatorname{Tr}(\tau^r\tau^s)=\operatorname{Tr}\tau=1$. The entropy likewise factors. Other occupation gauges follow by transporting this exact state with the physical diagonal gauge unitary; an arbitrary unchanged tensor representation is not asserted.

## 335. The collective binary phase window

Let $\rho_+$ and $\rho_-$ be the exact states of §332 with corners $z=\sqrt{\kappa AB}\,e^{i\phi}$ and $-z$, respectively. Their diagonals, actual marginals, spectra and both physical mode energies coincide. Fix $0<\kappa\le1$, let $x=B/A\to0$, and allow the common scale $A$ to vary, with $A+B\le1$. No lower bound on $A$ is required. For $N=N(x)$ independent copies define their optimal equal-prior risk
$$
R_N=\frac{1-\|\rho_+^{\otimes N}-\rho_-^{\otimes N}\|_1/2}{2}.
$$

**Theorem 335.1 (exact finite window).** If $NB\to\lambda\in[0,\infty)$, then
$$
R_N\longrightarrow\frac{1-\sqrt{1-e^{-4\kappa\lambda}}}{2}.
\tag{335.1}
$$
This includes $\lambda=0$ without a condition on $NA$, and includes the singular endpoint $\kappa=1$.

Proof. Put $H=A+B$. Measuring whether each copy lies in the active plane $\operatorname{span}\{01,10\}$ preserves both states exactly when the outcomes and conditional states are retained: both densities are already block diagonal, and forgetting the flags recovers the original densities. The inactive conditional state is common to both labels. The number $M$ of active copies is therefore $\operatorname{Bin}(N,H)$ under either label; conditional on the full flags, the only label information lies in $R_\pm^{\otimes M}$, where $R_\pm=X_\pm/H$.

The common active eigenvalues are $u=1-v\ge v\ge0$, with $v=O(x)$. In the qubit Schur–Weyl decomposition, the block indexed by $0\le j\le\lfloor M/2\rfloor$ is
$$
(\det R_\pm)^j\operatorname{Sym}^{M-2j}(R_\pm)
\otimes I_{m_{M,j}},\qquad
m_{M,j}=\binom Mj-\binom M{j-1}.
\tag{335.2}
$$
The convention is $\binom M{-1}=0$. To see the form of the block, the $GL_2$ representation with highest weight $(M-j,j)$ is $(\det)^j\operatorname{Sym}^{M-2j}$, while the permutation multiplicity space carries the identity. Evaluation on eigenvalues $u,v$ gives unnormalized eigenvalues
$$
(uv)^j u^{d-k}v^k,\qquad d=M-2j,\quad 0\le k\le d.
$$
Thus both labels have exactly the same block weights; their normalized block spectra are proportional to $1,\zeta,\ldots,\zeta^d$, where $\zeta=v/u=O(x)$. The multiplicity density is maximally mixed and common. These conclusions extend to $v=0$ by continuity, in which case only $j=0$ has positive weight.

Replacing each normalized representation block by its top eigenline changes the trace norm of either label by at most
$$
2\left(1-\frac1{1+\zeta+\cdots+\zeta^d}\right)
\le\frac{2\zeta}{1-\zeta}.
\tag{335.3}
$$
This bound is uniform in $M,j$. The replacement is only a comparison of states in the Helstrom formula; it does not prescribe a label-dependent physical operation. The actual optimal test can first read the common flags and representation blocks, and then use the Helstrom test of the original two block densities.

The upper eigenvectors of $X_+,X_-$ have squared overlap
$$
w=1-\frac{4\kappa AB}{(A-B)^2+4\kappa AB}
=1-4\kappa x+O(x^2).
\tag{335.4}
$$
For example their spectral Bloch unit vectors have equal longitudinal and opposite transverse components, which gives this identity. The two top representation lines in (335.2) are their $d$-fold symmetric tensors, with squared overlap $w^d$. If $J$ denotes the random block index under the common block law, (335.3) gives the quantitative risk comparison
$$
\left|R_N-\mathbb E\,\frac{1-\sqrt{1-w^{M-2J}}}{2}\right|
\le\frac{\zeta}{1-\zeta}=O(x).
\tag{335.5}
$$
The empty active product has risk $1/2$, in agreement with this formula at $M=J=0$.

For completeness the required control of $J$ is independent of the size of $M$. In the plus eigenbasis, count occurrences of its small eigenvector. This count $K$ has law $\operatorname{Bin}(M,v)$ and commutes with the representation projections. Its value on the $k$th line of (335.2) is $j+k$: $j$ comes from the determinant factor and $k$ from the symmetric power. Consequently $J\le K$ in this joint spectral law and $\mathbb E[J\mid M]\le Mv$. Also
$$
\mathbb E[Mx]=NB(1+x),\qquad
\operatorname{Var}(Mx)\le NB(1+x)x,\qquad
\mathbb E[Jx]\le NB(1+x)v.
$$
When $NB\to\lambda<\infty$, these estimates imply $Mx\to\lambda$ in mean square and $Jx\to0$ in probability. Since $\log w/x\to-4\kappa$, $w^{M-2J}\to e^{-4\kappa\lambda}$ in probability. The pure-state risk is a bounded continuous function of this squared overlap. Taking expectations in (335.5) proves (335.1). At $\kappa=1$, $v=\zeta=0$ and $J=0$ exactly, so the same argument applies directly. $\square$

## 336. The divergent window, phase information and relative entropy

**Theorem 336.1 (simultaneous exponent and one-copy phase statistics).** For the same fixed $0<\kappa\le1$ and $x\to0$, if $NB\to\infty$, then
$$
\frac{-\log R_N}{NB}\longrightarrow4\kappa.
\tag{336.1}
$$
The SLD Fisher information for the continuously varying corner phase is exactly
$$
I_\phi=\frac{4\kappa AB}{A+B}.
\tag{336.2}
$$
For fixed $0<\kappa<1$, the opposite-phase relative entropy is
$$
D(\rho_+\Vert\rho_-)
=\frac{4\kappa AB}{\lambda_+-\lambda_-}
\log\frac{\lambda_+}{\lambda_-}
\sim4\kappa B\log(A/B),
\tag{336.3}
$$
where $\lambda_\pm$ are the eigenvalues of $X_+$. At $\kappa=1$ this relative entropy is infinite because the distinct active rank-one supports are not contained in each other.

Proof. The full-state root fidelity and ordinary affinity are exactly
$$
\begin{aligned}
f&=\|\sqrt{\rho_+}\sqrt{\rho_-}\|_1
=1-H+\sqrt{H^2-4\kappa AB}
=1-2\kappa B+o(B),\\
Q&=\operatorname{Tr}(\sqrt{\rho_+}\sqrt{\rho_-})
=1-\frac{4\kappa AB}{H+2\sqrt{(1-\kappa)AB}}
=1-4\kappa B+o(B).
\end{aligned}
\tag{336.4}
$$
The inactive blocks contribute $1-H$. On the active plane the square-root identity $\sqrt X=(X+\sqrt{\det X}\,I)/\sqrt{H+2\sqrt{\det X}}$ gives the affinity. For fidelity use $(\operatorname{Tr}\sqrt Y)^2=\operatorname{Tr}Y+2\sqrt{\det Y}$ for a positive two-dimensional matrix. Both calculations remain valid at rank drop. The remainders in (336.4) are relative to $B$, even if $H\to0$, by division by $H$ and expansion in $x$.

The finite-copy Chernoff bound at exponent $1/2$, fidelity multiplicativity and Fuchs–van de Graaf give
$$
\frac{f^{2N}}4
\le\frac{1-\sqrt{1-f^{2N}}}{2}
\le R_N\le\frac{Q^N}{2}.
\tag{336.5}
$$
Now $-\log Q/B\to4\kappa$ and $-2\log f/B\to4\kappa$. Dividing the logarithms of (336.5) by $NB\to\infty$ proves (336.1), without interchanging any fixed-state large-copy limit with a moving-state limit.

For (336.2), the phase derivative on the active plane has corners $iz,-i\overline z$. The Hermitian matrix with zero diagonal and corners $2iz/H,-2i\overline z/H$, extended by zero on the inactive plane, satisfies $(\rho L+L\rho)/2=\partial_\phi\rho$. Its squared expectation is $4|z|^2/H$, including at rank drop.

For (336.3), the off-diagonal entry of $\log X_-$ is $-z[\log\lambda_+-\log\lambda_-]/(\lambda_+-\lambda_-)$. The two logarithms have equal diagonals, so their diagonal contributions cancel and the two corner contributions give exactly (336.3). Finally $\lambda_+-\lambda_-=A(1+O(x))$ and $\log(\lambda_+/\lambda_-)=\log(1/x)+O(1)$ for fixed $\kappa<1$. $\square$

All phase origins $\phi$ are allowed. More generally, for a fixed phase separation $\delta\notin2\pi\mathbb Z$, the same proofs replace $\kappa$ in the binary limits (335.1), (336.1) by $\kappa\sin^2(\delta/2)$. In the exact fidelity, affinity, overlap and relative-entropy numerators, $4\kappa AB$ acquires the factor $\sin^2(\delta/2)$; the common eigenvalues and their determinants remain those at $\kappa$. This follows from the corresponding Bloch-vector overlap and the same logarithmic divided difference. The one-copy phase Fisher information remains (336.2).

## 337. Antecedents and boundary of the conclusions

Wu supplies the physical signed-spin problem, time convention, energy and sharp one-mode coefficient: [arXiv:2610.33686v1, (2.4), Remark 3.15, (3.54)–(3.55)](https://arxiv.org/html/2610.33686v1#S3.E54). The cap in every comparison above is the actual physical $\beta$; neither a half-energy convention nor a dimension-normalized trace has been substituted. The $p\downarrow1$ claims in §333 concern faithful $\kappa<1$ and do not assert a uniform endpoint extension through $\kappa=1$.

The sparse passive logarithmic obstruction has antecedents in [IV §191](WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_IV.md#191-exact-faithful-collapsing-optimum-and-stable-logarithmic-residual) and [Bardet–Rouzé, arXiv:1803.05379v3, Theorem 5.1](https://arxiv.org/abs/1803.05379v3). The latter proves vanishing strong decoherence-free LSI constant in its specified nontrivial conditional-expectation setting; its amalgamated and completely bounded norm conventions are not identified here with an ordinary weighted Schatten comparison. IV §191 treats a passively rotated product spectrum and its measurement entropy optimum. We do not reassert either result as new. The additions here are the exact Gibbs-diagonal coherence family at two possibly moving scales, its all-finite-parameter physical energy payment, and its exact moving-state collective phase window and exponent. The Schur–Weyl decomposition, Helstrom formula, Chernoff bound, fidelity inequalities and SLD construction are standard inputs, with the needed uniform estimates supplied in §§335–336.

The fixed read-only Theory reference is `60ba15962911c678ef2b6df018524d27dba88bdc`; §§299,307–308,312,327 and IV §191 were checked there. The main reference is `1869731339c566e740ccccea03dabd1da4419389`, whose `WuCompleteCubicRefutation` and `WuConditionalPowerRefutation` already supply ancillary counterexamples, and whose `WuTwoTemperatureCubicPhysicalBridge` supplies a cubic physical normalization bridge. Those results are antecedents, not formal certificates of the all-real or moving-state theorems here. The three supplied notes `wu-two-cold-coherence-transfer.txt`, `wu-crossed-gibbs-finite-positivity.txt` and `wu-crossed-gibbs-collective-phase.txt` supply the proposed extensions; the proofs above independently check their cap, signed traces, scalar comparison and uniform representation-block argument.

For each faithful member the physical diagonal and both marginals are exactly Gibbs, not merely first-order approximations. Yet the scale $B\log(A/B)$ in (336.3) differs from the actual collective testing scale $B$ in §§335–336. At every finite temperature the total original deficit on this family is strictly positive. These statements do not settle the unrestricted arbitrary-state, arbitrary-mode signed-spin inequality (3.54), Conjecture 3.14, or any universal peeling method. The present verification is analytic; no new Lean/kernel verification or official acceptance is claimed.

## 追加锚（本行以下为增补区）

## 338. Subcritical cold temperatures: scope, normalization and actual spectral-tail theorem

Jinsong Wu supplies the original signed-spin problem, physical functional and coefficient: [arXiv:2610.33686v1, Remark 3.15, (3.54)–(3.55)](https://arxiv.org/html/2610.33686v1#S3.E54). We use the ordinary, unhalved energy of §§299–305. The independent audit read Theory at `60ba15962911c678ef2b6df018524d27dba88bdc` and main at `1869731339c566e740ccccea03dabd1da4419389`, without checkout or ref mutation. The library was searched before completing the proof. At these exact revisions the relevant published predecessor is §§312–327: §318 gives the entropy-free slow-error obstruction, §§320–322 prove critical-separation selection, and §327 gives its actual spectral tail. No duplicate of the subcritical theorem or the reset counterfamily below was found in the pinned published sources. This is a bounded source comparison, not a literature-wide novelty claim or an audit of later unpublished appends.

The supplied `wu-async-critical-rank-proof.txt` and `wu-async-critical-tail-refinement.txt` are inherited arguments, not new work claimed here. In particular, the latter already announces a fixed positive subcritical-ratio slow-tail extension in its final paragraph. The supplied `../wu-slowest/proof.txt` develops that extension. The present append independently checks it, supplies the full proof and records the precise reset terminology and estimate boundaries. The warm square-root gap and entropy control are §§301,303; the occupation and Young estimates are §§315–316,320; the actual spectral-entropy compensation and compression-equality arguments are §§321,327.

The pinned main-library entry `Library/SpinModels/wu2026sharp.md` and the blueprints `WuUnequalTemperatureCoherence`, `WuConditionalPowerRefutation`, `WuCompleteCubicRefutation` and `WuCubicConditionalTensorization` were also inspected. A sharp conditional or ancillary extension is not an available general theorem, and single-mode gain domination is false. These refutations do not refute the original unrestricted physical finite problem. Below, Lieb concavity means only the standard joint concavity of
$(X,Y)\mapsto\operatorname{Tr}(X^{1-\theta}K Y^\theta K^*)$
for fixed $K$, positive $X,Y$, and $0<\theta<1$.

Fix a finite warm tuple at inverse temperatures $\beta_i^W\ge0$, followed by $k\ge1$ cold sites with $t_j\to\infty$. The warm tuple may be empty; the physical dimension is fixed. Fix arbitrary exchange signs and retain the forward-string gauge
$$
e=|0\rangle\langle1|,\qquad Z=\operatorname{diag}(1,-1),\qquad
J_i=\left(\prod_{\ell<i:\,\varepsilon_{\ell i}=-1}Z_\ell\right)e_i,
\qquad Q_i=J_iJ_i^*=|0\rangle\langle0|_i.
$$
Set
$$
\begin{gathered}
d_t=\frac{\operatorname{diag}(e^{-t},1)}{1+e^{-t}},\qquad
D_W=\bigotimes_i d_{\beta_i^W},\qquad
D_{\boldsymbol t}=D_W\otimes\bigotimes_jd_{t_j},\\
\beta=\max_jt_j,\quad \tau=\min_jt_j,\quad A=e^{-\tau},\quad
\theta=1/p,\quad \mu_p=\min(\theta,1-\theta),\\
a=e^{-\theta\beta}+e^{-(1-\theta)\beta},\qquad
c_p=\frac1{2\theta(1-\theta)},\qquad
g=\frac{(1-e^{-\theta\beta})(1-e^{-(1-\theta)\beta})}{1-e^{-\beta}},
\qquad \alpha=\frac{c_pg}{\beta}.
\end{gathered}
\tag{338.1}
$$
Here $\beta$ is the actual cap, eventually also that of the full tuple. Each cold jump factors as $J_{m+j}=P_j^W\otimes L_j$, where the diagonal warm sign unitary $P_j^W$ commutes with $D_W$, and $L_j$ retains every cold sign factor.

For any density $\rho\ge0$ of ordinary trace one, define
$$
\begin{gathered}
E_{p,t}(\rho;J)=\frac{c_p}{1+q}
\left[w+q(1-w)-q^\theta M-q^{1-\theta}M'\right],\qquad q=e^{-t},\\
w=\operatorname{Tr}\rho JJ^*,\quad
M=\operatorname{Tr}(\rho^{1-\theta}J\rho^\theta J^*),\quad
M'=\operatorname{Tr}(\rho^\theta J\rho^{1-\theta}J^*),\\
E_W=\sum_{i\ {
m warm}}E_{p,\beta_i^W}(\rho;J_i),\qquad
\Delta=E_W+\sum_jE_{p,t_j}(\rho;J_{m+j})-\alpha D(\rho\Vert D_{\boldsymbol t}).
\end{gathered}
\tag{338.2}
$$
This is exactly the homogeneous physical deficit divided by the positive normalization $T$ in (299.3); every density is obtained by the Gibbs embedding there. All powers and entropies include singular densities, with $0^r=0$ for $r>0$ and $0\log0=0$.

**Theorem 338.1 (positive-ratio subcritical physical spectral tail).** Let $I\Subset(1,\infty)$, $s_0>0$ and $\eta>0$ be fixed. Suppose
$$
p\in I,\qquad s_0\le\tau/\beta\le\mu_p-\eta,\qquad \Delta(\rho)\le0.
\tag{338.3}
$$
Let $\rho_H$ be the top $d_W=\dim W$ spectral part of $\rho$, let $\rho_L=\rho-\rho_H$, and let $\ell=\operatorname{Tr}\rho_L$. Write
$$
X=\sqrt\rho,\quad G=\sqrt{D_W},\quad
B=\operatorname{Tr}_W[(G\otimes I)X],\quad
h=\|X-G\otimes B\|_2^2,\quad b=\operatorname{Tr}B^2=1-h,\quad
\sigma=B^2/b.
$$
Eventually $\sigma$ has a unique largest eigenline; choose a unit vector $\xi_\beta$ on it. Uniformly over the nonpositive states, compact interior exponents and schedules in (338.3),
$$
\begin{gathered}
E_W=o(A),\qquad h=o(A),\\
\left\|\rho_L-D_W\otimes\sum_j e^{-t_j}
 |L_j\xi_\beta\rangle\langle L_j\xi_\beta|\right\|_1=o(A),\qquad
\ell=\sum_j e^{-t_j}+o(A).
\end{gathered}
\tag{338.4}
$$
The literal vectors $L_j\xi_\beta$ need not be normalized; their relevant slow-mode limits have norm one. For every fixed $\kappa>0$,
$$
t_j/\beta\le1-\kappa\quad\Longrightarrow\quad w_j=e^{-t_j}+o(A).
\tag{338.5}
$$
Every cluster state is $D_W\otimes|\xi\rangle\langle\xi|$. Along a subsequence on which each offset $\beta-t_j$ has a limit in $[0,\infty]$, the bit of $\xi$ is occupied whenever this limit is strictly positive, including infinity. Only sites whose offsets tend to zero can retain nonoccupied limiting bits.

The same conclusions hold sequentially under the more general assumptions
$$
p\in I,\qquad \liminf\tau/\beta>0,\qquad
\mu_p\beta-\tau\longrightarrow+\infty,\qquad \Delta(\rho)\le0.
\tag{338.6}
$$
Thus sublinear downward separation from criticality is allowed. These are sequential conclusions for every such schedule; a fixed-gap uniform rate is not asserted under (338.6). No result at $\tau/\beta\to0$ is claimed. The high cold line is not identified on the fastest sites by this theorem.

## 339. Initial occupation, square-root and spectral budgets

Put $q_j=e^{-t_j}$, $b_j=\beta-t_j$, $d_j=b_j/\beta$, and
$H(\rho)=\operatorname{Tr}\rho\log\rho-\operatorname{Tr}\rho(\log D_W\otimes I)$.
The exact identities are
$$
\begin{split}
D(\rho\Vert D_{\boldsymbol t})&=H(\rho)+\sum_j[t_jw_j+\log(1+q_j)],\\
\Delta&=E_W-\alpha H(\rho)+\sum_jR_j,\\
\frac{R_j}{c_p}&=\frac{w_j+q_j(1-w_j)-q_j^\theta M_j-q_j^{1-\theta}M'_j}{1+q_j}
-g(t_j/\beta)w_j-\frac g\beta\log(1+q_j).
\end{split}
\tag{339.1}
$$
At every rank, compression, Hansen's inequality and Schatten Hölder give
$$
0\le M_j\le w_j^{1-\theta}(1-w_j)^\theta,\qquad
0\le M'_j\le w_j^\theta(1-w_j)^{1-\theta}.
$$
Retaining half the positive offset field and applying scalar Young twice yields, for $b_j\ge1$,
$$
R_j\ge c d_jw_j-Cq_j(1+d_j^{-N}),
\tag{339.2}
$$
with $c,C>0$ and finite $N$ uniform on $I$. In detail, absorption of $q_j^\theta w^{1-\theta}$ against a constant multiple of $d_jw$ costs $Cq_jd_j^{-(1-\theta)/\theta}$; absorption of $q_j^{1-\theta}w^\theta$ costs $Cq_jd_j^{-\theta/(1-\theta)}$. Choose $N$ to dominate both exponents. The remaining normalization and logarithmic errors are bounded by $Cq_j$. For $b_j\le1$, the exact formula gives
$$
R_j=c_pgd_jw_j+O(a).
\tag{339.3}
$$
The total error is $O(A)$. Under (338.3), $a/A\le2e^{-\eta\beta}$. If $1\le b_j\le\beta/4$, the error in (339.2) is at most $Ce^{-3\beta/4}(1+\beta^N)=o(A)$, since $\tau/\beta<1/2$. If $b_j\ge\beta/4$, $d_j^{-N}$ is bounded and $q_j\le A$. Under (338.6), the same estimates apply with $a/A\to0$; indeed
$e^{\tau-\mu_p\beta}\le a/A\le2e^{\tau-\mu_p\beta}$.

The inherited singular-rank projection and entropy bounds are
$$
h\le K E_W,\qquad
H(\rho)\le b\log b-bS(\sigma)+C_Wh.
\tag{339.4}
$$
Inserting them in (339.1), the coefficient of $E_W$ is eventually at least $1/2$. The retained fields have a positive uniform coefficient times $d_jw_j$, and $\alpha\asymp1/\beta$. Nonpositivity gives
$$
E_W=O(A),\qquad h=O(A),\qquad S(\sigma)=O(\beta A),\qquad
\sum_jd_jw_j=O(A).
\tag{339.5}
$$
First $S(\sigma)\ge-\log\lambda_{\max}(\sigma)$ shows $z=1-\lambda_{\max}(\sigma)\to0$. Then
$S(\sigma)\ge z\log(1/z)$, together with $\tau\ge s_0\beta$, gives $z=O(A)$: for sufficiently large fixed $L$, $LA\log(1/(LA))$ exceeds the bound $C\beta A$, and the scalar function is increasing near zero. Thus the top line is eventually unique. Moreover
$$
\|\sqrt\rho-G\otimes|\xi_\beta\rangle\langle\xi_\beta|\|_2=O(\sqrt A),
\tag{339.6}
$$
because $B=\sqrt b\sqrt\sigma$ and
$\|\sqrt\sigma-|\xi_\beta\rangle\langle\xi_\beta|\|_2^2\le2z$.
This proves the claimed cluster form. Also $b_jw_j\le C\beta A\to0$, forcing occupation at every strictly positive limiting offset.

The minimum squared Hilbert–Schmidt rank-$d_W$ approximation error to $\sqrt\rho$ is $\operatorname{Tr}\rho_L$, so (339.6) gives
$$
\ell=O(A).
\tag{339.7}
$$
The top $d_W$ eigenvalues stay above a fixed positive floor, since their limits are the faithful eigenvalues of $D_W$; all remaining eigenvalues tend to zero. Hence this spectral cut is unambiguous eventually and $\rho_L/A$ ranges over a compact set in fixed dimension.

## 340. The actual low spectral entropy pays for the slowest signed flips

Analyze any converging subsequence, refined so that
$p\to p_*$, $\tau/\beta\to s>0$, every $t_j/\beta$ converges, every $b_j$ converges in $[0,\infty]$, and $\xi_\beta\to\xi$. Under (338.3), $s\le\mu_{p_*}-\eta$; under (338.6), $s\le\mu_{p_*}$. Put
$$
C=\{j:t_j/\beta\to s\},\qquad
\zeta_j=L_j\xi,\qquad S_j=I_W\otimes|\zeta_j\rangle\langle\zeta_j|,
\qquad \ell_j=\operatorname{Tr}\rho_LS_j.
$$
Every bit in $C$ is occupied in $\xi$. Thus $\zeta_j$ is a unit vector. The $\zeta_j$ are pairwise orthogonal: $\zeta_j$ is empty at $j$, while $\zeta_l$, $l\ne j$, is occupied there. All literal sign strings are diagonal and preserve these bits, including when they act on a coherent fastest factor. Consequently
$$
\sum_{j\in C}\ell_j\le\ell,\qquad \ell_j\le w_j,\qquad w_j=O(A)\quad(j\in C).
\tag{340.1}
$$

Extend $H$ to subnormalized positive matrices by its trace formula. Actual spectral orthogonality gives the exact additive identity
$H(\rho)=H(\rho_H)+H(\rho_L)$.
The square root of $\rho_H/(1-\ell)$ is at distance $O(\sqrt A)$ from the same normalized warm-product square-root subspace: remove $\sqrt{\rho_L}$ in (339.6), then normalize. Apply (339.4) to this normalized high part, dropping its nonpositive projection entropy. Rescaling back gives $H(\rho_H)\le O(A)$; the additional $(1-\ell)\log(1-\ell)$ term is nonpositive. Since every low eigenvalue is at most $\ell=O(A)$,
$$
H(\rho_L)\le\ell\log A+O(A),\qquad
-\alpha H(\rho)\ge c_ps\ell-o(A).
\tag{340.2}
$$
This uses the actual spectral entropy. The entropy error $O(A)$ is multiplied by $O(1/\beta)$; replacing $g$ by one costs $O(aA)$; replacing $\tau/\beta$ by $s$ costs $o(A)$. These errors are legitimate at scale $A$, without being claimed small at scale $a$.

For $j\in C$, expand both powers over the orthogonal spectral parts. The actual leading mixed traces are
$$
\begin{split}
M_j&=\operatorname{Tr}(\rho_L^{1-\theta}J_{m+j}\rho_H^\theta J_{m+j}^*)+o(A^{1-\theta}),\\
M'_j&=\operatorname{Tr}(\rho_L^\theta J_{m+j}\rho_H^{1-\theta}J_{m+j}^*)+o(A^\theta).
\end{split}
\tag{340.3}
$$
Terms with a high spectral power on the empty side are $O(w_j)=O(A)$, since the high spectral floor implies $\rho_H^r\le C\rho_H$, uniformly for the powers here. The low-low term is $O(\ell)=O(A)$ by Hölder. These errors are smaller than both fractional powers of $A$, uniformly on the compact exponent interval. Continuity of the high powers gives
$$
J_{m+j}\rho_H^rJ_{m+j}^*\longrightarrow D_W^r\otimes|\zeta_j\rangle\langle\zeta_j|
$$
in operator norm. The replacement error times $\operatorname{Tr}\rho_L^{1-r}=O(A^{1-r})$ is $o(A^{1-r})$.

On the range of $S_j$, identify the warm matrix $D_W$ in the usual way. Compression and Hölder imply
$$
T_{j,r}:=\operatorname{Tr}(S_j\rho_L^rS_jD_W^{1-r})\le\ell_j^r,
\qquad r\in\{\theta,1-\theta\}.
$$
Retain the nonnegative gaps
$$
\begin{split}
G_j={}&q_j^\theta[\ell_j^{1-\theta}-T_{j,1-\theta}]
+q_j^{1-\theta}[\ell_j^\theta-T_{j,\theta}]\ge0,\\
F_j(x)={}&(x^\theta-q_j^\theta)(x^{1-\theta}-q_j^{1-\theta})\ge0.
\end{split}
\tag{340.4}
$$
Since $q_j,w_j=O(A)$ on $C$, (339.1) and (340.3) give
$$
R_j/c_p\ge(1-s)w_j+q_j-q_j^\theta\ell_j^{1-\theta}
-q_j^{1-\theta}\ell_j^\theta+G_j-o(A).
$$
For example $q_j^\theta o(A^{1-\theta})=o(A)$ because $q_j\le A$; the other power is identical. Denominator and logarithmic errors are also $o(A)$. Distribute the entropy payment (340.2) only once, using (340.1):
$$
\begin{split}
\Delta\ge {}& E_W+c_ps\left(\ell-\sum_{j\in C}\ell_j\right)\\
&+c_p\sum_{j\in C}\left[(1-s)(w_j-\ell_j)+F_j(\ell_j)+G_j\right]
+\text{nonnegative retained fields outside }C-o(A).
\end{split}
\tag{340.5}
$$
Outside $C$, the error is $o(A)$, not merely $O(A)$. A limiting ratio below one but greater than $s$ gives a positive limiting $d_j$ and exponentially vanishing $q_j/A$. At limiting ratio one with $b_j\ge1$, use $t_j\ge3\beta/4$ and the polynomial bound (339.2). If $b_j\le1$, use (339.3) and $a=o(A)$. These cases exhaust the finite set.

Every retained term in (340.5) is nonnegative. Thus $\Delta\le0$ forces each to be $o(A)$: in particular
$E_W=o(A)$, $h=o(A)$, $\ell-\sum_C\ell_j=o(A)$, and $w_j-\ell_j=o(A)$ on $C$. The retained fields outside $C$ also give $w_j=o(A)$ whenever their limiting ratio is less than one.

## 341. Equality identifies the actual low matrices and their Gibbs masses

Refine again so that $q_j/A\to r_j$ and $\rho_L/A\to T$ in trace norm. All $r_j\in[0,1]$; at least one is one, because some site attains the minimum temperature. Outside $C$ they vanish. Set $x_j=\operatorname{Tr}TS_j$. Dividing $F_j(\ell_j)=o(A)$ by $A$ gives
$$
(x_j^{\theta_*}-r_j^{\theta_*})
(x_j^{1-\theta_*}-r_j^{1-\theta_*})=0,
\qquad \theta_*=1/p_*.
$$
Both powers are strictly increasing, so $x_j=r_j$, also when $r_j=0$. For $r_j>0$, the normalized coefficients of $G_j/A$ have positive limits; hence its vanishing forces equality in
$$
\operatorname{Tr}(S_jT^rS_jD_W^{1-r})
\le\operatorname{Tr}((S_jTS_j)^rD_W^{1-r})
\le(\operatorname{Tr}TS_j)^r,
\qquad r\in\{\theta_*,1-\theta_*\}.
\tag{341.1}
$$
The first compression defect is positive. Faithfulness of $D_W^{1-r}$ makes zero weighted trace imply zero matrix defect. The resolvent representation of $x^r$ expresses that defect as a positive integral, with weight a positive constant times $\lambda^r$, of
$$
S_j(T+\lambda I)^{-1}S_j-(S_jTS_j+\lambda I)^{-1}
$$
on the range of $S_j$. The gap is positive by the Schur complement formula. A zero integral and continuity make the gap vanish at every $\lambda>0$; the Schur complement then forces the off-diagonal block of $T$ to be zero. Thus $S_j$ reduces $T$. Equality in positive Schatten Hölder in the second step gives
$S_jTS_j=r_jD_W$ on its range. If $r_j=0$, positivity and zero compressed trace give $TS_j=0$ directly. Finally $\ell-\sum_C\ell_j=o(A)$ leaves no mass on the complementary space. Therefore
$$
T=D_W\otimes\sum_{j\in C}r_j|\zeta_j\rangle\langle\zeta_j|.
\tag{341.2}
$$
Equivalently, along this subsequence,
$$
\left\|\rho_L-D_W\otimes\sum_{j\in C}q_j
 |\zeta_j\rangle\langle\zeta_j|\right\|_1=o(A),\qquad
\ell=\sum_jq_j+o(A).
$$
Since $\xi_\beta\to\xi$, replacing $\zeta_j$ by $L_j\xi_\beta$ changes its rank-one matrix by $o(1)$. Multiplication by $q_j\le A$ and summation over finitely many sites costs $o(A)$. Outside $C$, $q_j=o(A)$. This proves (338.4). On $C$, $w_j-\ell_j=o(A)$ and $x_j=r_j$; outside $C$ at limiting ratio less than one, both $w_j$ and $q_j$ are $o(A)$. This proves (338.5).

A sequence violating the uniform conclusions under (338.3) would admit the refinements just used and hence (341.2), a contradiction. Under (338.6), take any positive eventual lower bound for $\tau/\beta$, use $a/A\to0$, and allow $s\le\mu_{p_*}$ in the same argument. Nothing requires an exponential rate for $a/A\to0$. This proves the sequential extension and completes Theorem 338.1. $\square$

## 342. Fast jump coefficients are safe multipliers; unweighted slow errors remain

Put $Q=e^{-\beta}$. In the subcritical regime $A/a\to\infty$, so a bare $o(A)$ is not an $o(a)$. For a bounded-offset fast site $t_j=\beta-O(1)$, however, low-power terms contribute at most
$$
C Q^\theta A^{1-\theta}+C Q^{1-\theta}A^\theta=o(a).
\tag{342.1}
$$
Each $Q$ power is at most $a$, and both powers of $A$ tend to zero uniformly for compact interior $p$. If a trace-norm tail replacement has error $o(A)$, Hölder continuity of positive powers in fixed dimension gives errors $o(A^{1-\theta})$ and $o(A^\theta)$; their products with the corresponding fast coefficients are again $o(a)$. Replacing a high part by its limiting warm-pure product costs $Q^\theta o(1)+Q^{1-\theta}o(1)=o(a)$.

At a zero-offset site, the field-subtracted bracket has the limit
$$
\frac{R_j-c_pgd_jw_j}{c_pa}
\longrightarrow w_j^\infty-|\langle\xi,L_j\xi\rangle|^2
\ge(w_j^\infty)^2.
\tag{342.2}
$$
Indeed the scalar logarithmic and $Q$ terms vanish at this scale, the two mixed traces have the same pure-cold limit, and their normalized coefficients sum to one asymptotically. The overlap inequality is Cauchy–Schwarz between the two occupation sectors.

The unresolved comparison is with the unweighted slow compensation error in (340.5). Its entropy error $O(A)/\beta$, its scalar slow remainders and possible multiple-flip masses carry no fast coefficient. Even $A^2$ can exceed $a$ by an unbounded factor when $2\tau/\beta<\mu_p$. With two slow sites, the exact Gibbs product itself has a two-empty probability of order $A^2$. Its first-order truncation is insufficient at scale $a$. Thus (342.1) does not justify replacing the full deficit by its fast-mode part.

## 343. Exact physical thermal replacement and the signed energy deficit remainder

Let $S$ be a subset of the cold sites whose complement $R$ retains at least one cap-attaining site. The warm sites belong to $R$. Regroup tensor factors for notation only, preserving every literal sign string. Set
$$
D_S=\bigotimes_{i\in S}d_{t_i},\quad D_R=\text{remaining reference product},\quad
\rho_R=\operatorname{Tr}_S\rho,\quad T_S\rho=D_S\otimes\rho_R,\quad
K_S(\rho)=D(\rho\Vert D_S\otimes\rho_R).
$$
Here $T_S$ is ordinary physical tensor thermal replacement. For interspersed sites it need not equal the signed generator's equilibrium reset from §308, which can transport sign conjugations into the remaining marginal. If the removed sites form an initial segment of the full physical ordering, their jumps act on the removed subsystem alone and their joint equilibrium reset does equal $T_S$. The counterfamily in §344 has no warm sites and removes the first physical mode, so it also tests the genuine signed reset, for either exchange sign. This distinction is necessary when interpreting the following identities.

At every rank, the exact chain rule is
$$
D(\rho\Vert D_S\otimes D_R)=K_S(\rho)+D(\rho_R\Vert D_R).
\tag{343.1}
$$
The support inclusion $\operatorname{supp}\rho\subseteq\mathcal H_S\otimes\operatorname{supp}\rho_R$ makes each logarithm legitimate on the needed support. Expanding the tensor logarithm and taking partial traces cancels the $\rho_R\log\rho_R$ terms exactly. For $S_1\subseteq S_2$,
$$
K_{S_2}(\rho)=K_{S_1}(\rho)
+D\!\left(\rho_{S_1^c}\middle\Vert
 D_{S_2\setminus S_1}\otimes\rho_{S_2^c}\right).
\tag{343.2}
$$
These are physical marginals and full relative entropies; there is no $o(A)$ error, including at singular rank.

For $j\in R$, factor its literal jump as $P_j^S\otimes J_j^R$, with $P_j^S$ a diagonal sign unitary. It commutes with $D_S$, so
$$
E_j(T_S\rho)=E_j^R(\rho_R),\qquad
H_{j,S}:=E_j(\rho)-E_j(T_S\rho)\ge0.
\tag{343.3}
$$
For the inequality, average $\rho$ over the finite tensor Pauli conjugations on $S$. Each sends $P_j^S$ to $\pm P_j^S$; hence $E_j$ is invariant under it and its occupation field is fixed. Lieb joint concavity makes both mixed traces concave in $\rho$, so $E_j$ is convex. Averaging decreases the energy and produces $I_S/\dim\mathcal H_S\otimes\rho_R$. Its energy is exactly $E_j^R(\rho_R)$: the $S$-factor of each mixed trace is one, both for $I_S/\dim\mathcal H_S$ and for $D_S$. This proves (343.3) for arbitrary signs and ranks, without a complete logarithmic Sobolev inequality.

Use the same $\alpha=c_pg/\beta$, at the retained actual cap, in
$$
\Delta_R(\rho_R)=\sum_{j\in R}E_j^R(\rho_R)-\alpha D(\rho_R\Vert D_R).
$$
The exact deficit identity is
$$
\begin{split}
\Delta(\rho)&=\Delta_R(\rho_R)+\mathfrak R_S(\rho),\\
\mathfrak R_S(\rho)&=\sum_{i\in S}E_i(\rho)-\alpha K_S(\rho)
+\sum_{j\in R}H_{j,S}.
\end{split}
\tag{343.4}
$$
Only the last sum has the proved nonnegative sign. The conditional difference
$\sum_{i\in S}E_i(\rho)-\alpha K_S(\rho)$
has no established nonnegative sign. For interspersed removed sites, $E_i(T_S\rho)$ for $i\in S$ need not vanish: an earlier remaining sign string can act on coherent $\rho_R$. For an initial segment of the full physical ordering it does vanish, but nonnegativity of the full remainder is still false, as §344 shows.

Successive removals telescope (343.4), using the actual marginal at each step and the same $\alpha(\beta)$. To deduce fastest-mode singular selection this way, the remaining estimate is
$$
\sum_{\text{successive removals}}\mathfrak R_S\ge-o(a)
\quad\text{along the pertinent nonpositive families}.
\tag{343.5}
$$
Stepwise bounds suffice, since there are finitely many sites. If the final retained subsystem satisfies the critical lower-temperature bound (320.1), then (343.5) and $\Delta\le0$ imply $\Delta_{\rm final}\le o(a)$. The proofs in §§320–322 still apply with this approximate upper bound: the initial budgets remain $O(a)$, and division by $a$ again forces their nonnegative limiting terms to vanish. The estimates of §§339–341 close at scale $A$; they do not establish (343.5). This is the precise unproved fast-scale remainder estimate.

## 344. A physical two-mode counterfamily to nonnegative exact signed-reset peeling

Take the slow mode first at $t=s\beta$, with $0<s<\mu_p$, and the fast mode at $\beta$. Either exchange sign is allowed. Put
$$
\begin{gathered}
A=e^{-s\beta},\quad Q=e^{-\beta},\quad b=(1+A)^{-1},\quad a_s=A/(1+A),\\
r=1-s/2,\quad z=e^{-r\beta},\quad \epsilon=z/b,\\
|\psi\rangle=\sqrt\epsilon\,|00\rangle+\sqrt{1-\epsilon}\,|11\rangle,\qquad
\rho=b|\psi\rangle\langle\psi|+a_s|01\rangle\langle01|.
\end{gathered}
\tag{344.1}
$$
Eventually $0<\epsilon<1$. This is an actual rank-two density with orthogonal eigenvectors $\psi,|01\rangle$, eigenvalues $b,a_s$, and fast marginal $\rho_F=\operatorname{diag}(z,1-z)$. Its actual low spectral part is $a_s|01\rangle\langle01|$, so it has the leading order-$A$ Gibbs tail and its high eigenvector tends to $|11\rangle$.

Remove the slow prefix $S=\{s\}$. This physical replacement is also its genuine equilibrium reset. Direct evaluation gives the exact identities
$$
E_s(\rho)=c_pz,\qquad K_S(\rho)=tz+h_2(z),
\qquad h_2(z)=-z\log z-(1-z)\log(1-z).
\tag{344.2}
$$
For the entropy identity, $S(\rho)=h_2(a_s)$, the slow empty occupation is $a_s+z$, and $S(\rho_F)=h_2(z)$. Thus
$-h_2(a_s)+t(a_s+z)+\log(1+A)+h_2(z)=tz+h_2(z)$.
For the energy identity, the actual mixed traces are
$$
M_s=a_s^{1-\theta}b^\theta(1-\epsilon),\qquad
M'_s=a_s^\theta b^{1-\theta}(1-\epsilon).
$$
Their Gibbs background cancels in (338.2); the remaining numerator is $\epsilon$, and division by $1+A$ gives $z$.

The fast jump is $I\otimes e$ or $Z\otimes e$. Both yield the same actual mixed traces and hence
$$
\begin{split}
E_f(\rho)&=\frac{c_p}{1+Q}
\left[z+Q(1-z)-z\big((AQ)^\theta+(AQ)^{1-\theta}\big)\right],\\
E_f^R(\rho_F)&=\frac{c_p}{1+Q}
\left[z+Q(1-z)-Q^\theta z^{1-\theta}(1-z)^\theta
-Q^{1-\theta}z^\theta(1-z)^{1-\theta}\right].
\end{split}
\tag{344.3}
$$
Thus $H_{f,S}\ge0$, but $H_{f,S}=o(z)$: after division by $z$, its positive terms are powers of $Q/z\to0$, and the subtracted $(AQ)$ powers also vanish. Since $h_2(z)/z=r\beta+1+o(1)$, (343.4) gives
$$
\mathfrak R_S(\rho)=c_p(1-s-r)z+o(z)
=-\frac{c_ps}{2}z+o(z)<0.
\tag{344.4}
$$
This refutes pointwise nonnegativity of the **full exact** reset remainder, including the nonnegative remaining-mode energy contraction defect, for either exchange sign and every fixed interior exponent. The asymptotic calculation is uniform on compact exponent sets for an admissible fixed $s$.

It does not refute (343.5): $r=1-s/2>\mu_p$, so $z=o(a)$. Nor is it a counterexample to Wu's inequality, or itself a nonpositive family. In fact
$$
D(\rho\Vert d_t\otimes d_\beta)=(t+\beta)z+\log(1+Q),\qquad
\Delta(\rho)=c_p(1-s)z+o(z)>0.
\tag{344.5}
$$
Equivalently $\Delta_R=c_prz+o(z)$, which combines with (344.4) to give the same answer. The exact entropy and energies, rather than a surrogate or unphysical ancilla, establish all these signs.

## 345. Explicit obstructions to replacing the deficit from bare first-order tail data

First, take one slow mode at $t=s\beta<\mu_p\beta$, one fast mode at $\beta$, and any fixed pure fast vector $\phi$ with empty probability $w>0$. Set
$\rho=d_t\otimes|\phi\rangle\langle\phi|$.
The slow energy and its marginal relative entropy vanish. The actual low spectrum is exactly
$[A/(1+A)]|0,\phi\rangle\langle0,\phi|$.
Either sign gives the same fast energy, since the slow Gibbs factor commutes with its possible sign string. Direct evaluation yields
$$
\frac{\Delta}{c_pa}\longrightarrow
w-|\langle\phi,e\phi\rangle|^2=w^2>0,\qquad \Delta=o(A).
\tag{345.1}
$$
Thus even the correct leading slow tail together with $\Delta/A\to0$ allows arbitrary pure fast vectors. Exact nonpositivity is stronger; this example does not refute possible fast selection under $\Delta\le0$.

Second, fix $p$, put $x=1+\epsilon$, and use the rank-full diagonal physical density
$$
\rho=d_{t-\log x}\otimes d_\beta,\qquad
 d_{t-\log x}=\frac{\operatorname{diag}(Ax,1)}{1+Ax}.
$$
The slow reference remains $d_t$. Its exact energy and relative entropy are
$$
\begin{split}
E_s&=\frac{c_pA(x^\theta-1)(x^{1-\theta}-1)}{(1+A)(1+Ax)},\\
D_s&=\frac{Ax}{1+Ax}\log x+\log\frac{1+A}{1+Ax}.
\end{split}
\tag{345.2}
$$
The fast energy and entropy contribution vanish. Taylor expansion at $\epsilon=0$, uniformly for small $A$, gives the relative asymptotic
$$
\Delta=c_pA\epsilon^2[\theta(1-\theta)+o(1)]
\quad(\beta\to\infty,\ \epsilon\to0).
\tag{345.3}
$$
For clarity, the quadratic coefficient of $D_s$ is $A/[2(1+A)^2]$, while that of $E_s/c_p$ is $A\theta(1-\theta)/(1+A)^2$. Higher Taylor terms are $O(A|\epsilon|^3)$ for fixed compact interior exponents. Multiplication by $\alpha=O(1/\beta)$ makes the entropy correction $O(A\epsilon^2/\beta)$. Thus the error in (345.3) is relative; it requires no comparison between $\epsilon$ and $A$.

Choose $\epsilon=(a/A)^{1/4}$. Then
$$
\Delta\sim c_p\theta(1-\theta)\sqrt{Aa},\qquad
\Delta/A\longrightarrow0,\qquad \Delta/a\longrightarrow+\infty.
\tag{345.4}
$$
The low spectral tail differs from the leading slow Gibbs block by at most
$O(A\epsilon+A^2+Q)=o(A)$.
This is a physical, faithful, diagonal family with first-order spectral agreement, but no unweighted $o(a)$ deficit replacement. Its positive deficit obstructs that approximation argument, without refuting the original inequality. Fixed faithful warm Gibbs factors may be added to both product examples, with arbitrary fixed signs, without changing the energy or entropy calculations.

## 346. Independent audit, proof clarifications and remaining boundary

The positive-ratio subcritical theorem, its sequential extension (338.6), the safe fast-coefficient products, exact physical entropy/energy decomposition, negative prefix signed-reset remainder, and diagonal deficit-error obstruction survive independent analytic verification. In addition to the proofs, the explicit rank-two density was evaluated directly through its two spectral projectors at 450 decimal digits, with $\beta=600$, $s=1/5$, $p=3/2,2,3$, and both exchange signs. The relative residuals in the exact energy and entropy formulas were below $4\times10^{-267}$. The observed values of $\mathfrak R_S/(c_pz)$ were approximately $-0.1016666646,-0.1016666667,-0.1016666646$; the full deficit ratios $\Delta/(c_pz)$ were $0.8$. The diagonal perturbation ratios to (345.4)'s leading expression were approximately $0.99625,0.9966667,0.99625$, consistent with the retained $O(1/\beta)$ entropy correction. These checks support the explicit calculations; the proofs above establish the asymptotic statements.

The supplied proof needs no retraction of its displayed theorem or counterfamily formulas. The substantive terminology clarification is that $T_S$ is a physical tensor thermal replacement, not in general an interspersed signed generator reset. The counterfamily uses a prefix where they coincide, so its signed-reset conclusion is intact. The entropy inversion now explicitly proves $z\to0$ before using monotonicity near zero. The sequential hypothesis (338.6) is distinguished from the fixed-gap uniform theorem. We also avoid inferring an unproved general reset-remainder bound at scale $A$ from first-order tail data: the proved compensation closes at scale $A$, while the exact fast-scale estimate (343.5) remains open. The pre-existing slow-scale observation in the supplied round-3 tail draft is expressly attributed.

The comparison with the pinned published library found related predecessor estimates, not a published duplicate: §318's negative single-site field-subtracted remainder already shows an entropy-free obstruction, but it is a different object from the full exact reset remainder (343.4); §327 assumes critical separation, whereas (338.3) is subcritical and leaves the fastest line undetermined.

Still needed for fastest-mode singular selection by exact entropy peeling is (343.5), on the actual nonpositive families. Neither pointwise reset-remainder nonnegativity nor an unweighted conversion of $o(A)$ to $o(a)$ is available. No full finite-parameter positivity, resolution of Wu's unrestricted inequality, result at the zero-ratio endpoint, Lean/kernel verification, build, official acceptance or referee consensus is claimed.

## 追加锚（本行以下为增补区）

## 347. Occupation-decreasing physical lifts: scope and exact class

We prove the fast-scale reset estimate (343.5) for a specified class of coherent physical densities and its orthogonal physical block mixtures. The estimate holds for every member of the class, and hence for its actual nonpositive-deficit members. The unrestricted assertion (343.5) remains open.

The physical functional and sharp one-qubit input are Jinsong Wu's, *Sharp Logarithmic Sobolev Inequalities for q-Araki-Woods Ornstein-Uhlenbeck Semigroups*, [arXiv:2610.33686v1](https://arxiv.org/abs/2610.33686v1), equations labelled `qubit:energy`, `qubit:lsi-convention`, `qubit:alpha` and Remark 3.15. We retain (338.1)–(338.2) and the exact physical replacement and contraction identities of §343. The two-mode construction in §354 is inherited from §344; the amplitude optimization and the general labelled-lift estimate are the present deductions. The supplied round-nine `wu/proof.txt` contains the argument audited here. The independent audit used main `c920f4f2289d2a880b40a23cd9d50e5419afa61e` and Theory `d7a48df80784cf71d816318ab25a4ad7bf816ed2`. All conclusions below are analytic; no Lean/kernel or official acceptance is asserted.

Fix the physical ordering $W,S,F$. The warm tuple $W$ is fixed and may be empty; its state is exactly its faithful product Gibbs density $D_W$. The removed cold prefix $S$ has $k\ge1$ modes. The retained physical tuple $F$ is nonempty and contains a mode at the actual cap $\beta>0$. The number of physical modes is fixed. All exchange signs are arbitrary, including genuine CAR signs. The literal jumps remain
$$
J_i=\left(\prod_{h<i:\,\varepsilon_{hi}=-1} Z_h\right)e_i,
\qquad e=|0\rangle\langle1|,\quad Z=\operatorname{diag}(1,-1).
\tag{347.1}
$$
Use ordinary traces and $d_t=\operatorname{diag}(e^{-t},1)/(1+e^{-t})$. For $p>1$ put
$$
\theta=1/p,\quad \mu_p=\min(\theta,1-\theta),\quad
c_p=\frac1{2\theta(1-\theta)},\quad
g_p(u)=\frac{(1-e^{-\theta u})(1-e^{-(1-\theta)u})}{1-e^{-u}},
\quad g=g_p(\beta),\quad \alpha=\frac{c_pg}{\beta},\quad
a=e^{-\theta\beta}+e^{-(1-\theta)\beta}.
\tag{347.2}
$$
Every deficit, including a marginal deficit, uses this same actual cap and coefficient. In particular the retained modes keep their actual temperatures, reference density and mode energies.

Let $\pi=(\pi_x)_{x\in\{0,1\}^k}$ be an arbitrary probability distribution, with zero weights allowed. Choose orthonormal vectors $\phi_0,\ldots,\phi_N$ in the actual Hilbert space of $F$, so $N\le\dim\mathcal H_F-1$. A branch $\ell$ has a source $x(\ell)$ with $\pi_{x(\ell)}>0$ and a nonempty subset $B_\ell$ of the occupied bits of that source. Its target $y(\ell)$ changes exactly those bits from $1$ to $0$. Targets belonging to a common source are distinct. Each branch has its own globally distinct retained label $\phi_\ell$, a phase $u_\ell$ of modulus one, and a weight $z_\ell\ge0$. Require
$$
Z_x:=\sum_{\ell:x(\ell)=x}z_\ell\le\pi_x,\qquad
s_x=1-Z_x/\pi_x\quad(\pi_x>0).
$$
Define
$$
\begin{split}
|\psi_x\rangle&=\sqrt{s_x}\,|x\rangle\phi_0
 +\sum_{\ell:x(\ell)=x}u_\ell\sqrt{z_\ell/\pi_x}\,
 |y(\ell)\rangle\phi_\ell,\\
\rho_{SF}&=\sum_{x:\pi_x>0}\pi_x|\psi_x\rangle\langle\psi_x|,
\qquad \rho=D_W\otimes\rho_{SF},\\
z_0&=1-\sum_\ell z_\ell,\qquad
\boldsymbol z=(z_0,z_1,\ldots,z_N),\qquad
W_i=\sum_{\ell:i\in B_\ell}z_\ell.
\end{split}
\tag{347.3}
$$
Set $s_x=1$ at zero spectral weights when a formula includes all $x$. The vectors $\psi_x$ are orthonormal: their anchor terms have distinct occupation vectors, and each nonanchor retained label belongs to only one source. This includes $Z_x=\pi_x$. Consequently (347.3) is an actual positive trace-one density, with nonzero spectrum $\{d_w\pi_x:\pi_x>0\}$. All data may vary with $\beta$, without lower bounds on positive spectral or branch weights. Thermal choices $\pi=D_S:=\bigotimes_{i\in S}d_{t_i}$ include their complete multiple-flip probabilities.

Every such density is a physical powered Gibbs density: for the full reference $D$, the positive observable $X=D^{-1/(2p)}\rho^{1/p}D^{-1/(2p)}$ has $(D^{1/(2p)}XD^{1/(2p)})^p=\rho$. The retained labels are physical vectors, with their actual energized modes.

## 348. The arbitrary diagonal spectral cloud pays its relative entropy

Let $E_i(\pi)$ be the literal $S$-mode energy of $\operatorname{diag}\pi$ in (338.2), and put
$$
\delta_\pi=\sum_{i\in S}E_i(\pi)-\alpha D(\pi\Vert D_S).
$$
The finite-parameter scalar condition used below is
$$
\alpha\le\min_{i\in S}\frac{c_pg_p(t_i)}{t_i}.
\tag{348.1}
$$
It implies $\delta_\pi\ge0$ for every $\pi$.

Indeed signs disappear as squared moduli on each diagonal occupation edge. Conditioning on all bits except $i$ gives the scalar two-point energy, multiplied by the conditioning mass. Wu's proved one-qubit inequality yields
$$
E_i(\pi)\ge\frac{c_pg_p(t_i)}{t_i}
\sum_{x_{-i}}\pi_{-i}(x_{-i})
D\bigl(\pi_{i|-i}(\cdot\mid x_{-i})\Vert d_{t_i}\bigr).
\tag{348.2}
$$
This coefficient has the original normalization: substituting $h=t_i/2$ in Wu's formula and using
$g_p(t_i)=2\sinh(\theta t_i/2)\sinh((1-\theta)t_i/2)/\sinh(t_i/2)$
gives exactly $c_pg_p(t_i)/t_i$. Interchange the qubit basis vectors to put its smaller Gibbs weight first. The positive Gibbs embedding and continuity extend the input to singular conditional distributions; zero conditioning masses contribute zero.

Classical entropy tensorization follows directly from
$\sum_iH(X_i\mid X_{-i})\le\sum_iH(X_i\mid X_1,\ldots,X_{i-1})=H(X)$.
Adding the product-reference field gives
$$
D(\pi\Vert D_S)\le\sum_i\sum_{x_{-i}}\pi_{-i}(x_{-i})
D\bigl(\pi_{i|-i}(\cdot\mid x_{-i})\Vert d_{t_i}\bigr).
\tag{348.3}
$$
Equations (348.1)–(348.3) prove the claim. This step uses scalar conditional distributions; it invokes no quantum ancillary logarithmic Sobolev inequality.

## 349. Exact conditional entropy, including all flip subsets

For one source, the anchor and all branch targets are different occupation vectors. Tracing out $S$ therefore removes every within-source cross term. Different sources already occur as a spectral mixture. Thus
$$
\rho_F=z_0|\phi_0\rangle\langle\phi_0|
 +\sum_\ell z_\ell|\phi_\ell\rangle\langle\phi_\ell|,
\qquad S(\rho_{SF})=H(\pi),\quad S(\rho_F)=H(\boldsymbol z).
\tag{349.1}
$$
The empty occupation at $i$ increases by exactly $W_i$. The full Gibbs field, including every normalization constant, then gives
$$
\begin{split}
K_S(\rho)&=D\bigl(\rho\Vert D_W\otimes D_S\otimes\rho_F\bigr)\\
&=-H(\pi)+H(\boldsymbol z)
 +\sum_{i\in S}\bigl[t_i(w_i(\pi)+W_i)+\log(1+e^{-t_i})\bigr]\\
&=D(\pi\Vert D_S)+\sum_{i\in S}t_iW_i+H(\boldsymbol z).
\end{split}
\tag{349.2}
$$
The warm entropy cancels exactly. The support inclusion used in (343.1) legitimizes the marginal logarithm even when $z_0$ or branch weights vanish. No tail expansion or first-order Gibbs truncation occurs in this identity.

## 350. Exact signed removed-mode energy losses

For a removed mode write $J_i=P_i^W\otimes L_i\otimes I_F$. The warm factor in each mixed trace is one because $P_i^W$ commutes with $D_W$. Orthogonality and uniqueness of the retained labels give
$$
\langle\psi_x,(L_i\otimes I_F)\psi_y\rangle
=\sqrt{s_xs_y}\,\langle x,L_i y\rangle.
\tag{350.1}
$$
A nonanchor label can pair only with itself in the same source; its possible contribution contains $\langle y(\ell),L_i y(\ell)\rangle=0$. All exchange signs are still present in $\langle x,L_i y\rangle$. Exact spectral powers consequently give
$$
\begin{split}
M_i(\rho)&=\sum_{x,y}\pi_x^{1-\theta}\pi_y^\theta
 s_xs_y|\langle x,L_i y\rangle|^2\le M_i(\pi),\\
M_i'(\rho)&=\sum_{x,y}\pi_x^\theta\pi_y^{1-\theta}
 s_xs_y|\langle x,L_i y\rangle|^2\le M_i'(\pi).
\end{split}
\tag{350.2}
$$
Let $B_i=M_i(\pi)-M_i(\rho)\ge0$ and $B_i'=M_i'(\pi)-M_i'(\rho)\ge0$. With $q_i=e^{-t_i}$ and $v_i=(1-q_i)/(1+q_i)=\tanh(t_i/2)$, the exact physical energy is
$$
E_i(\rho)=E_i(\pi)+c_pv_iW_i
 +\frac{c_p}{1+q_i}\bigl(q_i^\theta B_i+q_i^{1-\theta}B_i'\bigr).
\tag{350.3}
$$
In particular all non-field mixed-trace losses have a nonnegative sign, also for multiple-bit branches and singular spectral clouds.

## 351. Finite Gibbs variational bound for the full reset remainder

For a retained mode $j\in R=W\cup F$, its literal jump factors on $S$ as a diagonal sign unitary times $J_j^R$. As in (343.3), every tensor Pauli conjugation on $S$ preserves its energy: it changes that sign unitary by at most a scalar sign and fixes the occupation field. Lieb joint concavity of the two mixed traces makes $E_j$ convex. Pauli averaging gives
$$
E_j(\rho)\ge E_j(I_S/\dim\mathcal H_S\otimes\rho_R)
=E_j^R(\rho_R)=E_j(D_S\otimes\rho_R).
\tag{351.1}
$$
The last equalities follow because the $S$-factor of each mixed trace is one. Let $H_R=\sum_{j\in R}(E_j(\rho)-E_j^R(\rho_R))\ge0$, and set
$$
\lambda_\ell=\sum_{i\in B_\ell}\left[\frac\beta g v_i-t_i\right],
\qquad L=1+\sum_{\ell=1}^N e^{-\lambda_\ell}.
\tag{351.2}
$$
Combining (343.4), (349.2) and (350.3), without discarding any term, yields
$$
\begin{split}
\mathfrak R_S(\rho)&=\delta_\pi
 +\sum_{i\in S}\frac{c_p}{1+q_i}
   \bigl(q_i^\theta B_i+q_i^{1-\theta}B_i'\bigr)+H_R\\
&\quad+\alpha\left[\sum_\ell\lambda_\ell z_\ell-H(\boldsymbol z)\right].
\end{split}
\tag{351.3}
$$
Define the strictly positive finite probability vector $r_0=L^{-1}$, $r_\ell=e^{-\lambda_\ell}/L$. The exact Gibbs variational identity is
$$
\sum_\ell\lambda_\ell z_\ell-H(\boldsymbol z)
=D(\boldsymbol z\Vert\boldsymbol r)-\log L\ge-\log L.
\tag{351.4}
$$
The constraints $Z_x\le\pi_x$ only shrink the admissible simplex, so this unrestricted minimum is a valid lower bound.

**Theorem 351.1 (finite-parameter physical subcase).** For every state (347.3), every $p>1$, all phases and all exchange signs,
$$
\mathfrak R_S(\rho)\ge\delta_\pi-\alpha\log L.
\tag{351.5}
$$
If (348.1) holds, then $\mathfrak R_S(\rho)\ge-\alpha\log L$. The proof is exactly (351.3)–(351.4); in particular retained-mode contraction contributes positively. For $N=0$ the bound gives $\mathfrak R_S\ge\delta_\pi\ge0$ under (348.1). $\square$

## 352. Orthogonal physical block mixtures

Let $\mathcal H_{F_r}$ be mutually orthogonal subspaces of the actual retained physical Hilbert space. For each $r$ take a normalized lift $\sigma_r$ on $S\otimes F_r$ of the form $\rho_{SF}$ in (347.3), and write $\widehat\rho_r=D_W\otimes\sigma_r$. For probabilities $\omega_r$ consider
$\rho=D_W\otimes\sum_r\omega_r\sigma_r=\sum_r\omega_r\widehat\rho_r$.
The actual retained jumps may mix the subspaces $F_r$.

The removed jumps act trivially on $F$ and preserve these blocks. Exact powers of the direct sum show
$$
E_i(\rho)=\sum_r\omega_r E_i(\widehat\rho_r),\qquad
K_S(\rho)=\sum_r\omega_r K_S(\widehat\rho_r).
\tag{352.1}
$$
For the second equality, the $H(\boldsymbol\omega)$ entropy terms in the state and its retained marginal cancel. For the first, mixed-power factors have total exponent one. The retained contraction (351.1) applies directly to the mixture; no block-preservation assumption for retained jumps is needed. Therefore
$$
\mathfrak R_S(\rho)\ge
\sum_r\omega_r\delta_{\pi_r}-\alpha\sum_r\omega_r\log L_r.
\tag{352.2}
$$
Finite physical dimension bounds the number and size of nonempty blocks. Rank-one blocks with no branches allow faithful examples. Taking $\pi_r=D_S$ and the eigenvectors and weights of the actual $D_F$ gives the exact physical Gibbs density $D_W\otimes D_S\otimes D_F$, with $\Delta=0$ and $\mathfrak R_S=0$. Thus the nonpositive corollary below has an actual equality family. No non-Gibbs nonpositive witness is supplied by this observation.

## 353. Uniform fast scale and the actual nonpositive consequence

**Corollary 353.1.** Fix $I\Subset(1,\infty)$, $s_0>0$ and the finite physical dimensions. Suppose
$$
p\in I,\qquad s_0\beta\le t_i\le\mu_p\beta
\quad\text{for every removed mode }i,\qquad \beta\longrightarrow\infty.
\tag{353.1}
$$
All spectral weights, branch amplitudes, phases and retained vectors may vary at arbitrary relative rates. Uniformly over these data and all signs,
$$
\mathfrak R_S(\rho)\ge-\epsilon_\beta,\qquad
\epsilon_\beta=\alpha\log L
=O\!\left(\frac{e^{-(\beta-t_{\max})}}\beta\right)=o(a).
\tag{353.2}
$$
For the mixtures of §352 take $\epsilon_\beta=\alpha\sum_r\omega_r\log L_r$; the same estimate holds. If the original full physical density actually satisfies $\Delta(\rho)\le0$, its actual retained marginal satisfies
$$
\Delta_R(\rho_R)=\Delta(\rho)-\mathfrak R_S(\rho)
\le\epsilon_\beta=o(a).
\tag{353.3}
$$

Proof. Uniformly on $I$, $g_p(t_i)\to1$ and $g_p(\beta)\to1$. Eventually $g_p(t_i)\ge1/2$ and $t_i\le\beta/2$, giving
$g_p(t_i)/t_i\ge1/\beta\ge g_p(\beta)/\beta$.
Thus (348.1) holds. Also $0<g\le1$: for $u=e^{-\theta\beta}$ and $v=e^{-(1-\theta)\beta}$, the difference $(1-uv)-(1-u)(1-v)=u+v-2uv$ is nonnegative. Hence
$$
\lambda_\ell\ge |B_\ell|
\bigl[(1-\mu_p)\beta-2\beta e^{-s_0\beta}\bigr]
\ge(1-\mu_p)\beta-o(1).
\tag{353.4}
$$
Here $B_\ell$ is nonempty and has bounded size; the bracket is eventually positive. Hence
$$
\epsilon_\beta\le\frac{c_pgN}\beta
e^{-(1-\mu_p)\beta+o(1)},\qquad
\frac{\epsilon_\beta}{a}\le\frac{C_I N}\beta
e^{-(1-2\mu_p)\beta+o(1)}\longrightarrow0.
\tag{353.5}
$$
Since $\mu_p\le1/2$, the convergence is uniform when $p$ approaches or crosses $2$ at any rate, including $t_i=\mu_p\beta$.

More precisely,
$$
d_*:=\min_i\left[\frac\beta g\tanh(t_i/2)-t_i\right]
=\beta-t_{\max}+o(1)
\tag{353.6}
$$
uniformly under (353.1). This follows from $\beta(1/g-1)\to0$ and $\beta e^{-s_0\beta}\to0$. Eventually $d_*>0$, so $\log L\le N e^{-d_*}$. This proves the first order bound in (353.2); (351.5) and (352.2) prove the remainder bounds and (353.3). $\square$

Finite successive removals of the same $S$ sites telescope (343.4), using their actual intermediate marginals and the same $\alpha(\beta)$. Their total remainder is exactly $\mathfrak R_S$, so no representation or separate nonpositive hypothesis for each intermediate marginal is required. Thus (353.2) proves the total estimate in (343.5) for this class. If all retained cold temperatures additionally satisfy $t_j\ge\mu_p\beta-C_0$, the existing proof in §§320–322, with upper bound $o(a)$ as explained in §343, selects the occupied limiting retained cold line.

For this class the successive genuine signed equilibrium resets also equal physical thermal replacement when $S$ is reset in physical order. Before the first removed site, the state is exactly $D_W$; before later sites, the previously reset sites are diagonal Gibbs factors. All preceding sign conjugations fix those factors. The signed Kraus reset of §308 therefore reduces to ordinary qubit thermal replacement at each step. This identification uses the ordering and exact product structure stated in §347. The estimate above is not a theorem for arbitrary interspersed signed resets.

## 354. Sharp optimized rank-two negative remainder and its positive full deficit

Take no warm sites, one removed mode at $t=s\beta$ and one retained mode at $\beta$, where $s_0\le s\le\mu_p-\eta$ for fixed $s_0,\eta>0$. Either exchange sign is allowed. Set
$$
A=e^{-t},\quad Q=e^{-\beta},\quad b=(1+A)^{-1},\quad
L_0=\beta/g-t.
$$
For the entire feasible amplitude interval $0\le z\le b$, put
$$
|\psi_z\rangle=\sqrt{z/b}\,|00\rangle+
\sqrt{1-z/b}\,|11\rangle,\qquad
\rho_z=b|\psi_z\rangle\langle\psi_z|+(1-b)|01\rangle\langle01|.
\tag{354.1}
$$
This is the physical family of §344 and a lift of the exact thermal cloud $\pi=(1-b,b)$, with $\phi_0=|1\rangle$, $\phi_1=|0\rangle$, source $1$ and target $0$. Its retained marginal is $\operatorname{diag}(z,1-z)$. Exact spectral evaluation gives, for both signs,
$$
\begin{split}
E_s(\rho_z)&=c_pz,\qquad K_S(\rho_z)=tz+h_2(z),\\
H_f(z)&=\frac{c_p}{1+Q}\left[
Q^\theta z^{1-\theta}(1-z)^\theta
+Q^{1-\theta}z^\theta(1-z)^{1-\theta}
-z\bigl((AQ)^\theta+(AQ)^{1-\theta}\bigr)\right]\ge0.
\end{split}
\tag{354.2}
$$
In particular the conditional difference on this whole interval is
$\alpha[L_0z-h_2(z)]$. Its unique unconstrained minimum occurs at
$$
z_*=\frac1{1+e^{L_0}},\qquad
E_s(\rho_{z_*})-\alpha K_S(\rho_{z_*})
=-\alpha\log(1+e^{-L_0}).
\tag{354.3}
$$
Eventually $z_*<b$, so this is also the constrained conditional minimum. The logistic amplitude exactly optimizes this conditional difference. The full reset remainder includes $H_f(z)$ and is only asymptotically minimized by this choice.

To see the latter assertion precisely, let $\mu_I=\min_{p\in I}\mu_p>0$. At $z=z_*$,
$Q/z_*=e^{-t+o(1)}$ uniformly on the stated schedules. From (354.2),
$$
0\le H_f(z_*)/z_*\le C_I e^{-\mu_I t+o(1)},\qquad
\frac{H_f(z_*)}{\alpha e^{-L_0}}
\le C_I\beta e^{-\mu_I s_0\beta+o(1)}\longrightarrow0.
\tag{354.4}
$$
Thus the full exact remainder is strictly negative eventually and satisfies
$$
\mathfrak R_S(\rho_{z_*})
=-\alpha e^{t-\beta/g}(1+o(1)).
\tag{354.5}
$$
Since $H_f(z)\ge0$ for every feasible $z$, one also has
$$
-\alpha\log(1+e^{-L_0})
\le\inf_{0\le z\le b}\mathfrak R_S(\rho_z)
\le\mathfrak R_S(\rho_{z_*})
=-\alpha e^{-L_0}(1+o(1)).
\tag{354.6}
$$
This proves the sharp asymptotic minimum within the whole rank-two amplitude family. For its one branch,
$\lambda=(\beta/g)\tanh(t/2)-t=L_0-O(\beta e^{-t})=L_0+o(1)$.
Consequently the general lower bound (351.5) is attained to relative leading order here, including its $1/\beta$ prefactor. Pointwise nonnegativity of the full physical remainder is unavailable even in this class.

The full deficit has the opposite sign. The exact full relative entropy and retained-mode energy are
$$
\begin{split}
D(\rho_z\Vert d_t\otimes d_\beta)
&=(t+\beta)z+\log(1+Q),\\
E_f(\rho_z)&=\frac{c_p}{1+Q}
\left[z+Q(1-z)-z\bigl((AQ)^\theta+(AQ)^{1-\theta}\bigr)\right].
\end{split}
\tag{354.7}
$$
Since $Q/z_*=e^{-t+o(1)}$, these formulas imply
$$
\frac{\Delta(\rho_{z_*})}{c_pz_*}=1-s+o(1)>0.
\tag{354.8}
$$
The example proves sharpness on the stated physical class and retains a positive full deficit. Its negative reset remainder is $o(a)$; it gives no nonpositive counterfamily to (343.5).

## 355. Independent reproduction and the first remaining gap

The supplied checker passes in the native terminal. An independent implementation, without importing it, verifies 6,144 direct matrix cases, including genuinely multiple-bit branches, nonthermal and singular clouds, exhausted sources, zero anchor mass, orthogonal physical mixtures and the exact physical Gibbs baseline. These include every four-mode sign system and all 1,024 five-mode sign systems for a warm multiple-flip case. It also checks the original Gibbs-sandwiched physical generator energy in 162 mode cases and the actual signed Kraus resets. Entropy, mixed-trace, individual energy, contraction and deficit identities agree within floating-point error. A separate 450-decimal-digit spectral-projector calculation at $\beta=600$, $t=\beta/5$, $p=3/2,2,3$ and both signs reproduces (354.2)–(354.8). The maximum relative residual in the fragile exact identities is below $2\times10^{-243}$. These arithmetic diagnostics accompany the proofs; they do not prove their quantifiers.

The indispensable additional structure is (350.1). Distinct targets within a source make (349.1) exact; globally distinct orthogonal retained labels make the removed mixed traces decrease. Orthogonal block mixtures preserve the conditional entropy identity because their block entropies cancel. General nonpositive families have not been shown to possess any of these representations.

The first remaining mechanism is an $o(a)$ compensation estimate for the actual conditional entropy and signed removed-mode energy changes outside this labelled class. The slow-scale theorem supplies $o(A)$ spectral and warm errors, with $A=e^{-\tau}$, and compression equalities at that scale. It supplies neither (350.1) nor a quantitative replacement for (351.3)–(351.4) on general nonorthogonal branches, within-sector coherences or perturbations across spectral blocks. Unweighted $o(A)$ errors, even exact leading slow Gibbs masses, do not give $o(a)$ control. The uniform result here assumes a positive removed-temperature ratio and compact interior exponents in fixed dimension; it establishes no general zero-ratio result or dimension-uniform extension. The unrestricted physical finite-spin inequality and same-side hypercontractivity programme remain open.

## 追加锚（本行以下为增补区）

## 356. A nonorthogonal spectral-pair class beyond the single-mode thermal lifts

The source problem, physical functional, and coefficient remain Jinsong
Wu's [arXiv:2610.33686v1, Theorem 3.1 and Remark 3.15,
(3.54)--(3.55)](https://arxiv.org/html/2610.33686v1#S3.E54).
We use the original ordinary, unhalved energy and complete entropy.
The exact signed generator and its two occupation gauges are continuation
III §§80--81; the physical replacement decomposition is §343; the
orthogonal labelled predecessor is §§347--355. These inputs were read at
Theory `ce9c160be937eb57b6c55a15d1bed1418ff2aa1d` and main
`514281e6789cd3fdd62b2ba50ec8ce36bafc8cf3`. The independently retrieved
current arXiv abstract lists only v1. This is a bounded source comparison,
not a claim of literature-wide priority or a settlement of the original
conjecture. The supplied round-11 proof is the source of the extension;
the independent audit rederives the estimates below.

Fix the physical order $W,S,F$, with $W$ an exactly independent warm Gibbs
tuple, $S$ one removed mode at $t>0$, and $F$ actual retained physical
qubits at their actual temperatures in $[0,\beta]$. At least one retained
mode attains the actual cap $\beta>0$. In the forward gauge retain every
sign string:
$$
e=|0\rangle\langle1|,\quad Z=\operatorname{diag}(1,-1),\quad
J_i=\left(\prod_{h<i:\varepsilon_{hi}=-1}Z_h\right)e_i,\quad
d_u=\frac{\operatorname{diag}(e^{-u},1)}{1+e^{-u}}.
\tag{356.1}
$$
The full reference is $D=D_W\otimes d_t\otimes D_F$, where $D_F$ is
the product of the actual retained Gibbs densities.
All commutation signs, including CAR, are allowed. The diagonal gauge of
III (80.3) commutes with $D$ and transports the backward source jumps,
state and generator simultaneously. Partial traces throughout are those
in the declared gauge; their gauge invariance is not asserted.

For $p>1$ use $\theta=1/p$, $\mu_p=\min(\theta,1-\theta)$,
$$
c_p=\frac1{2\theta(1-\theta)},\quad
g_p(u)=\frac{(1-e^{-\theta u})(1-e^{-(1-\theta)u})}{1-e^{-u}},\quad
g=g_p(\beta),\quad \alpha=\frac{c_pg}{\beta},\quad
a=e^{-\theta\beta}+e^{-(1-\theta)\beta}.
\tag{356.2}
$$
For $q_i=e^{-t_i}$ the literal mode energy is
$$
\begin{split}
E_i(\rho)&=\frac{c_p}{1+q_i}
 [w_i+q_i(1-w_i)-q_i^\theta M_i-q_i^{1-\theta}M_i'],\\
w_i&=\operatorname{Tr}\rho J_iJ_i^*,\quad
M_i=\operatorname{Tr}(\rho^{1-\theta}J_i\rho^\theta J_i^*),\quad
M_i'=\operatorname{Tr}(\rho^\theta J_i\rho^{1-\theta}J_i^*).
\end{split}\tag{356.3}
$$
Indeed $L=\sum_i[2q_iK_{J_i}+2K_{J_i^*}]/(1+q_i)$ and
$K_C(X)=\{C^*C,X\}/2-C^*XC$. With $G=D^{\theta/2}$,
$T=\operatorname{Tr}(GXG)^p$, and $\rho=(GXG)^p/T$, the original
homogeneous deficit is exactly
$T\Delta(\rho)$, where $\Delta=\sum_iE_i-\alpha D(\rho\Vert D)$.
The modular relation $DJ_i=q_iJ_iD$ and $pp'/2=c_p$ give (356.3).
Conversely $X=D^{-\theta/2}\rho^\theta D^{-\theta/2}$ realizes every
density at $T=1$, with singular densities interpreted continuously.

Let $R=W,F$, $\rho_R=\operatorname{Tr}_S\rho$, and define the general
chain-rule quantity with its actual retained marginal:
$$
K_S=D(\rho\Vert d_t\otimes\rho_R),\quad
H_R=\sum_{j\in R}(E_j(\rho)-E_j^R(\rho_R))\ge0,\quad
\mathfrak R_S=E_S-\alpha K_S+H_R,\quad
\Delta=\Delta_R+\mathfrak R_S.
\tag{356.4}
$$
Here $\Delta_R$ uses the same $\alpha$ at the retained actual cap.
Tensor factors in the first expression are regrouped only for notation.
For $\rho=D_W\otimes\sigma$, it equals
$D(\rho\Vert D_W\otimes d_t\otimes\sigma_F)$.
The warm product assumption, not merely a Gibbs warm marginal, justifies
this specialization. The entropy chain rule holds on the appropriate
supports at every rank. The inequality $H_R\ge0$ follows by Pauli
averaging on $S$: each retained jump has removed factor $I$ or $Z$,
its energy is invariant under these conjugations, and Lieb concavity
makes its energy convex. The averaged energy equals the retained energy
because its removed mixed-trace factor is one. No ancillary LSI is used.

For the states considered here this replacement is also the genuine
signed equilibrium reset. In density (Schrödinger) convention its exact
projection, with $J=P_W\otimes e_S\otimes I_F$, $Q_0=JJ^*$,
$Q_1=J^*J$, and $q=e^{-t}$, is
$$
\Gamma_S(\rho)=\frac{q(Q_0\rho Q_0+J\rho J^*)
 +J^*\rho J+Q_1\rho Q_1}{1+q}.
$$
For $\rho=D_W\otimes\sigma$, $P_WD_WP_W=D_W$ makes this exactly
$D_W\otimes d_t\otimes B$, with $B=\operatorname{Tr}_S\sigma$.
The off-diagonal removed blocks decay at
rate one and the diagonal differences at rate two. This identification
uses the exact warm product and ordering; general interspersed signed
resets need not be physical tensor replacement.

Choose a probability pair $\pi=(\pi_0,\pi_1)$ and actual retained vectors
$u,v,w$ satisfying
$$
0\le\pi_0\le2q\pi_1,\quad q=e^{-t},\quad
\|u\|=1,\quad \langle u,w\rangle=0,\quad
\|v\|^2+\|w\|^2=1.
\tag{356.5}
$$
There is no restriction on $\langle u,v\rangle$ or $\langle w,v\rangle$.
Put
$$
\begin{split}
\psi_0&=|0\rangle u,\qquad \psi_1=|0\rangle w+|1\rangle v,\\
\sigma&=\pi_0|\psi_0\rangle\langle\psi_0|
       +\pi_1|\psi_1\rangle\langle\psi_1|,\qquad
\rho=D_W\otimes\sigma,\\
B&=\operatorname{Tr}_S\sigma
 =\pi_0uu^*+\pi_1(ww^*+vv^*),\qquad z=\pi_1\|w\|^2.
\end{split}\tag{356.6}
$$
The spectral vectors are exactly orthonormal. Thus these are exact
positive trace-one physical densities with spectrum $d_w\pi_i$ on their
support. Zero low eigenvalue and exhausted high anchor $v=0$ are allowed.
Both retained anchors and the decreasing branch may overlap, and
$(\sigma_S)_{01}=\pi_1\langle v,w\rangle$ may be nonzero.

## 357. Finite quantitative field/conditional-entropy compensation

Let $E_t(\pi)$ be the one-mode energy of $\operatorname{diag}\pi$, and set
$$
\begin{gathered}
\delta_\pi=E_t(\pi)-\alpha D(\pi\Vert d_t),\quad
b_t=q^\theta+q^{1-\theta},\quad
\kappa_t=\frac{1-q-b_t}{1+q},\\
\lambda=\frac\beta g\kappa_t-t,\quad
\nu=\frac{3\beta}{4g},\quad
\epsilon=\alpha\log(1+e^{-\lambda}+e^{-\nu}).
\end{gathered}\tag{357.1}
$$

**Theorem 357.1.** If $q\le1/8$ and $\lambda\ge4\log3$, every state
(356.6) satisfies
$$
E_S(\rho)-\alpha K_S(\rho)\ge\delta_\pi-\epsilon,
\qquad \mathfrak R_S(\rho)\ge\delta_\pi-\epsilon.
\tag{357.2}
$$
If also $\alpha\le c_pg_p(t)/t$, then $\delta_\pi\ge0$.

Proof. The warm mixed-trace factor is one, since its sign unitary
commutes with $D_W$. The four compressed entries of $e\otimes I_F$ are
$0,\langle u,v\rangle,0,\langle w,v\rangle$. Therefore, exactly,
$$
M=\pi_0^{1-\theta}\pi_1^\theta|\langle u,v\rangle|^2
 +\pi_1|\langle w,v\rangle|^2,\quad
M'=\pi_0^\theta\pi_1^{1-\theta}|\langle u,v\rangle|^2
 +\pi_1|\langle w,v\rangle|^2.
\tag{357.3}
$$
The last self-jump term is retained with its negative energy sign. Define
$$
C_\pi=\frac{q^\theta\pi_0^{1-\theta}\pi_1^\theta
 +q^{1-\theta}\pi_0^\theta\pi_1^{1-\theta}}{1+q},\quad
v_t=\frac{1-q}{1+q}.
$$
The empty occupation is $\pi_0+z$, giving the exact energy identity
$$
E_S=E_t(\pi)+c_p\left[
v_tz+C_\pi(1-|\langle u,v\rangle|^2)
-\frac{b_t}{1+q}\pi_1|\langle w,v\rangle|^2\right].
\tag{357.4}
$$
For $v\ne0$ put $x=\pi_0(1-|\langle u,v/\|v\|\rangle|^2)$, and for
$v=0$ put $x=0$. Then $x,z\ge0$, $x+z\le1$,
$\pi_1|\langle w,v\rangle|^2\le z(1-z/\pi_1)\le z$. For positive
$\pi_0$ and nonzero $v$,
$$
1-|\langle u,v\rangle|^2
=z/\pi_1+(1-z/\pi_1)x/\pi_0,
$$
so
$$
E_S\ge E_t(\pi)+c_p\kappa_tz
 +c_p(C_\pi/\pi_0)(1-z/\pi_1)x.
\tag{357.5}
$$
The endpoint cases follow directly from (357.4), with zero $x$ term.
For $z\le1/4$, (356.5) gives $\pi_1\ge4/5$ and
$$
\frac{C_\pi}{\pi_0}
=\frac{(q\pi_1/\pi_0)^\theta+(q\pi_1/\pi_0)^{1-\theta}}{1+q}
\ge\frac{8\sqrt2}{9},\qquad 1-z/\pi_1\ge11/16.
$$
Since $11\sqrt2/18>3/4$, this proves
$$
E_S\ge E_t(\pi)+c_p\kappa_tz+(3c_p/4)x
\quad(z\le1/4).
\tag{357.6}
$$

There is also an exact entropy identity, including all Gibbs constants:
$$
K_S=-H(\pi)+S(B)+t(\pi_0+z)+\log(1+q)
   =D(\pi\Vert d_t)+tz+S(B).
\tag{357.7}
$$
For $v\ne0$, split
$B=A+\pi_1ww^*$, $A=\pi_0uu^*+(\pi_1-z)\widehat v\widehat v^*$.
The trace of $A$ is $1-z$. Pinching its normalization in the plane of
$u,v$, with first basis vector $\widehat v$, gives diagonal probabilities
$(1-z-x)/(1-z),x/(1-z)$. Pinching increases entropy, and the
entropy-of-mixing upper bound then gives
$$
S(B)\le h_2(z)+(1-z)h_2(x/(1-z))=H(1-z-x,z,x).
\tag{357.8}
$$
At $v=0$ or $\pi_0=0$ the anchor is pure and $x=0$; mixing proves the
same bound. Zero-weight cases are continuous. Always $\operatorname{rank}B
\le3$, hence $S(B)\le\log3$.

For $z\le1/4$, (357.6)--(357.8) give
$$
E_S-\alpha K_S\ge\delta_\pi+\alpha
[\lambda z+\nu x-H(1-z-x,z,x)]\ge\delta_\pi-\epsilon.
\tag{357.9}
$$
The last inequality is the exact Gibbs variational identity with
$r=(1,e^{-\lambda},e^{-\nu})/(1+e^{-\lambda}+e^{-\nu})$; the bracket
equals $D((1-z-x,z,x)\Vert r)-\log(1+e^{-\lambda}+e^{-\nu})$.
For $z>1/4$, (357.5), (357.7) and $S(B)\le\log3$ instead give
$E_S-\alpha K_S\ge\delta_\pi+\alpha(\lambda z-\log3)\ge\delta_\pi$.
Add $H_R\ge0$ to prove the remainder estimate. Wu's proved qubit theorem
with $h=t/2$, interchanging the qubit basis, gives
$E_t(\pi)\ge(c_pg_p(t)/t)D(\pi\Vert d_t)$. Indeed
$g_p(t)=2\sinh(\theta t/2)\sinh((1-\theta)t/2)/\sinh(t/2)$, so this
is the original coefficient. Continuity covers $\pi_0=0$. $\square$

## 358. Uniform fast scale and the thermal refinement

Fix $I\Subset(1,\infty)$, $s_0>0$ and physical dimensions. Suppose
$$
p\in I,\qquad s_0\beta\le t\le\mu_p\beta,\qquad\beta\longrightarrow\infty.
\tag{358.1}
$$
All spectral odds, branch amplitudes, vector overlaps, phases and retained
temperatures may vary at arbitrary relative rates, including zero
weights. No fixed gap below $\mu_p$ is required. With
$\mu_I=\min_{p\in I}\mu_p>0$, we have
$q\le e^{-s_0\beta}$, $b_t\le2e^{-\mu_I s_0\beta}$,
$\beta(1-g)\to0$. Consequently
$$
\lambda=\beta-t+o(1),\quad \nu\ge3\beta/4,\quad
\alpha\le C_I/\beta.
\tag{358.2}
$$
For example $1-\kappa_t=(2q+b_t)/(1+q)$ and
$1-g=(a-2e^{-\beta})/(1-e^{-\beta})$ prove uniformity explicitly.
Eventually the finite hypotheses hold. Also $g_p(t)\ge1/2$ and
$t\le\beta/2$, hence $g_p(t)/t\ge1/\beta\ge g/\beta$.
Theorem 357.1 therefore yields
$$
\mathfrak R_S\ge-\epsilon,\quad
\epsilon\le\frac{C_I}{\beta}
[e^{-(\beta-t)+o(1)}+e^{-3\beta/4}]=o(a).
\tag{358.3}
$$
Indeed $a\ge e^{-\mu_p\beta}$ bounds $\epsilon/a$ by
$$
\frac{C_I}{\beta}
[e^{-(1-2\mu_p)\beta+o(1)}+e^{-(3/4-\mu_p)\beta}]
\longrightarrow0.
\tag{358.4}
$$
This remains uniform for $p$ approaching or crossing $2$ at any rate.
At $p=2$, the first exponential is not required to decay; $1/\beta$
supplies convergence. No slow unweighted error is upgraded to $o(a)$.

For the exact thermal pair $\pi=d_t$, $C_\pi=2\pi_0\pi_1$ and
$E_t(\pi)=D(\pi\Vert d_t)=0$. Keeping the positive $C_\pi z/\pi_1$
term in (357.4) gives the sharper estimate
$$
E_S\ge c_p[1-b_t/(1+q)]z+2c_p(\pi_1-z)x.
\tag{358.5}
$$
If $q\le1/3$, $z\le1/4$ implies $2(\pi_1-z)\ge1$. The same proof
therefore gives, when $\lambda_{\rm th}\ge4\log3$,
$$
\begin{gathered}
\lambda_{\rm th}=\frac\beta g[1-b_t/(1+q)]-t,\quad
\epsilon_{\rm th}=\alpha\log(1+e^{-\lambda_{\rm th}}+e^{-\beta/g}),\\
E_S-\alpha K_S\ge-\epsilon_{\rm th},\quad
\mathfrak R_S\ge-\epsilon_{\rm th},\qquad
\epsilon_{\rm th}=O(e^{-(\beta-t)}/\beta)=o(a)
\quad\text{under (358.1).}
\end{gathered}\tag{358.6}
$$
For large $z$ use (358.5) without its nonnegative $x$ term and the same
rank-three entropy bound. This improved exponential order is asserted
for the thermal pair, not for all bounded spectral odds.

## 359. Physical block mixtures, strict class comparison, and nonpositive consequence

Let $F_r$ be mutually orthogonal subspaces of the actual retained Hilbert
space and let $\sigma_r$ be normalized states (356.6) on $S\otimes F_r$,
with possibly different $\pi_r$. For probabilities $\omega_r$, put
$\rho=D_W\otimes\sum_r\omega_r\sigma_r$. Removed jumps preserve these
blocks. Exact direct-sum powers and cancellation of the common block
entropy $H(\omega)$ give
$$
E_S(\rho)=\sum_r\omega_r E_S(D_W\otimes\sigma_r),\quad
K_S(\rho)=\sum_r\omega_r K_S(D_W\otimes\sigma_r),\quad
\mathfrak R_S(\rho)\ge\sum_r\omega_r\delta_{\pi_r}-\epsilon.
\tag{359.1}
$$
Retained jumps need not preserve these blocks: their contraction is
applied to the whole mixture. Under the scalar coefficient condition
the right side is at least $-\epsilon$; if every pair is thermal use
$-\epsilon_{\rm th}$. The actual Gibbs product is included by taking
rank-one retained blocks at its own eigenvectors and weights, $v=u$,
$w=0$, and $\pi=d_t$. It has $\Delta=\mathfrak R_S=0$.

For one removed mode, every thermal lift in §347 is included by taking
$v$ parallel to $u$ and combining its orthogonal decreasing branches
into $w$. Every such old lift has diagonal removed marginal, as does
every orthogonal physical mixture. A strict new physical example uses
one retained qubit, all CAR signs, $\pi=d_t$, and
$$
u=|1\rangle,\quad w=\sqrt r|0\rangle,\quad
v=\sqrt{1-r}[\cos\phi|1\rangle+e^{i\chi}\sin\phi|0\rangle],
\quad 0<r<1,\quad0<\phi<\pi/2.
\tag{359.2}
$$
Its removed coherence $\pi_1\langle v,w\rangle$ is nonzero, so it
cannot belong to that old class or its mixtures in this same physical
gauge. For example $p=3$, $t=\beta/5$ is exactly positive and strictly
subcritical. All three parameters may vary arbitrarily with $\beta$.
This establishes strict enlargement of the single-removed-mode thermal
subclass. It does not assert inclusion of the old arbitrary-odds or
multiple-removed-mode classes, or a nonpositive full deficit for (359.2).

If a state in this new class or its mixtures ACTUALLY has $\Delta\le0$,
then under (358.1), using the same actual cap and coefficient,
$$
\Delta_R(D_W\otimes B)=\Delta-\mathfrak R_S\le\epsilon=o(a)
\tag{359.3}
$$
(or the weighted retained marginal for mixtures). This is the class
version of (343.5). A fixed finite sequence of removals telescopes if
each actual intermediate marginal has this representation and the
stated positive-ratio hypotheses. Their errors sum to $o(a)$; the
representation is not inferred from the slow $o(A)$ spectral-tail
theorem. Selection of the occupied retained cold line additionally
requires the retained critical lower-temperature assumption of
§§320--322. General retained schedules are not settled here.

## 360. Positive invertible physical inputs with an explicit modulus

For a state above and its actual full Gibbs reference $D$, let
$\rho_\delta=(1-\delta)\rho+\delta D$, $0<\delta\le1/2$.
It is faithful, still has its exact warm product, and
$X_\delta=D^{-\theta/2}\rho_\delta^\theta D^{-\theta/2}>0$
is an original input with $T=1$. Put $d=2\dim\mathcal H_F$ and
$$
\eta_\delta=c_p[\delta+4d\delta^{\mu_p}]
 +\alpha[2h_2(\delta)+2\delta\log d+t\delta].
\tag{360.1}
$$
Then
$$
\mathfrak R_S(\rho_\delta)\ge\delta_\pi-\epsilon-\eta_\delta,
\tag{360.2}
$$
with weighted $\delta_\pi$ for block mixtures and $\epsilon_{\rm th}$
when the thermal refinement applies.

Proof. For positive contractions $A,B$ and $0<r<1$,
$\|A^r-B^r\|_{\rm op}\le\|A-B\|_{\rm op}^r$: if
$A\le B+hI$, operator monotonicity and scalar subadditivity imply
$A^r\le(B+hI)^r\le B^r+h^rI$, and interchange $A,B$.
The $S,F$ factors differ in operator norm by at most $\delta$.
Adding and subtracting one factor in each mixed trace of (356.3), using
$|\operatorname{Tr}C|\le d\|C\|_{\rm op}$ and
$q^\theta+q^{1-\theta}\le2$, gives
$|E_S(\rho_\delta)-E_S(\rho)|\le c_p[\delta+4d\delta^{\mu_p}]$.
The occupation changes by at most $\delta$. Concavity and the mixing
upper bound imply
$|S((1-\delta)A+\delta B)-S(A)|\le h_2(\delta)+\delta\log d$.
Applying this to both state and retained marginal in the conditional
entropy formula gives the remaining bracket in (360.1). Subtract
these two moduli from (357.2), and use $H_R(\rho_\delta)\ge0$ directly.
No convexity of the conditional difference is assumed. $\square$

Under (358.1), the additional sufficient smoothing condition
$\delta^{\mu_I}=o(a)$ implies $\eta_\delta=o(a)$; for example take
$\delta=a^{2/\mu_I}$ eventually. Indeed
$\delta\log(1/\delta)=o(\delta^{\mu_I})$, $\alpha=O(1/\beta)$ and
$t\le\beta$. Thus the same actual-nonpositive implication holds for
these faithful inputs with error $\epsilon+\eta_\delta=o(a)$.
This extra rate concerns the optional smoothing only. The original
branch parameters still have arbitrary relative rates. The Gibbs
marginal has zero removed coherence, so smoothing multiplies the
coherence in (359.2) by $1-\delta$ and preserves its strict comparison.

## 361. Independent arithmetic replay and exact remaining scope

The captured supplied checker exits zero natively: 367 physical cases,
1,056 original generator-mode comparisons, four block mixtures, eight
faithful smoothing cases and nine 450-digit cases. An independent
implementation imports none of it and verifies 1,204 physical class
cases including all 64 four-mode sign systems, 4,712 original
Gibbs-sandwiched per-mode traces at a nonunit homogeneous mass, 512
ordered Wick words for every three-mode sign system, 1,204 genuine
signed equilibrium projections, 144 arbitrary-state
retained contractions with all removed positions, three rotated physical
block mixtures, and 12 smoothing moduli. Its maximum scaled double
identity residual is below $2.1\times10^{-15}$, with no finite-bound
violation. Twelve further 550-digit spectral-projector cases at
$\beta=600$ include zero and vanishing spectral odds, branch masses
$e^{-1.7\beta}$, nearly exhausted anchors, critical ratios,
$p=7$, and $p=2\pm e^{-\beta/10}$. At $p=2,t=\beta/2$,
$\epsilon/a\approx1/600$, consistent with the essential prefactor.
These finite diagnostics accompany the analytic proof. No Lean/kernel
or official acceptance is claimed.

The new result controls an actual signed physical conditional remainder
outside the orthogonal-label mechanism: nonorthogonal anchors and a
nonzero self-jump coherence are explicitly compensated. It does not
prove that arbitrary nonpositive states have this spectral-pair,
block-mixture, or controlled smoothing representation. In particular,
low spectral vectors with both occupations, general cross-block
coherences, and unrestricted multiple-removed-mode perturbations remain
uncontrolled at scale $a$. No positive-definite physical counterexample
to Wu, no non-Gibbs nonpositive witness in the enlarged class, and no
general zero-ratio $t/\beta\to0$ result is supplied.

The original quantifiers remain broader: Remark 3.15 supposes (3.54)
at every finite cap $\beta\ge0$ (with $\alpha_s^*(0)=1/2$),
for every finite signed-spin system, every allowed tuple
$1\le\mu_j^4\le e^\beta$, every commutation-sign system, every
$1<s<\infty$, and every positive invertible observable, with the
original full entropy and energized generator. This is its stated
sufficient condition for Conjecture 3.14, which asks for
$\|\Phi_\tau\|_{p\to r}\le1$ exactly when
$e^{-2\tau}\le B_p(\beta)/B_r(\beta)$ for a $q$-Araki--Woods system
with $-1<q<1$ and bounded $A$,
$\beta=\log\|A\|$, and $1<p\le r<\infty$. The paper already proves
crossing $2$, the tracial case, the sharp $2$-LSI/Gross curve and the
one-qubit sharp $p$-inequality. The outstanding positive-temperature
same-side sufficiency, $1<p<r<2$ or $2<p<r<\infty$, is not proved by
this restricted asymptotic continuation. Main-library ancillary and
conditional refutations do not refute these original quantifiers.

## 追加锚（本行以下为增补区）

## 362. Exact Bloch certificate on a lower closed two-mode slab

**theorem 362.1 (Strict cubic deficit for every complex eigenframe).**
Let $\Delta$ denote the normalized two-mode cubic Wu deficit of
Continuation IV, Theorem 273.1. Every faithful trace-one two-mode density
whose ordered cubic roots, divided by its second root, are $(r,1,c,cu)$ with
$$
(r,c,u)\in[49/25,51/25]\times[69/500,71/500]\times[4/25,41/50]
$$
satisfies $\Delta(\rho)>10^{-6}$. Its actual complex joint eigenframe,
marginals, occupations and coherences are unrestricted.

Use the $170$ upper rows in Continuation IV §271 and all $51$ of the
published rational spectator Bloch cuts from that section. The latter are
valid on every such frame by Theorem 270.1 and (271.1), with no reality
condition on its vectors or amplitudes. Apply the balance shift (272.1)
and the two repaired column inequalities of (272.3)–(272.6). Each of the
$82,989$ families has eight equality multipliers and $221$ upper
multipliers. The exact integer Bernstein checker verifies the repaired
strict inequality on each of the $95,131$ leaf boxes, whose maximal
depth is $25$. Its verification includes binary paths, distinct leaves,
prefix freedom and Kraft sum one. Bisection by relative width gives a
closed cover by the argument in §272. Thus $T\Delta>T/10^6$ on the
entire slab, where $T=r^3+1+c^3+(cu)^3>0$. Division proves the theorem.

The minimum of the recomputed second expression in (272.6) is
$$
\frac{118137896508607456764007496867369445364390347624259976862731}
{739948372863383731132996550744535879786025747218432000000000000000000}>0.
$$
It measures the certified excess above $T/10^6$ in the checker.

## 363. Actual observable, adjacent slabs and reproducibility

For the original observable use $Y=D^{1/6}XD^{1/6}$ and
$\rho=Y^3/\operatorname{Tr}Y^3$ as in Continuation IV §274. The normalized
result gives homogeneous deficit greater than $\operatorname{Tr}Y^3/10^6$.
Conversely $X=D^{-1/6}\rho^{1/3}D^{-1/6}$ realizes each faithful density
of Theorem 362.1 with $\operatorname{Tr}Y^3=1$. Together with Continuation
IV Theorems 269.1 and 273.1 this certifies the contiguous interval
$69/500\le c\le73/500$ with margin $10^{-6}$ on the stated $r,u$ rectangle.
The general coherent sign below $69/500$ and the original unrestricted
time equivalence remain open. The cubic functional and proposed coefficient
are Wu's. [arXiv:2610.33686v1, Remark 3.15 and (3.54)–(3.55)](https://arxiv.org/html/2610.33686v1#S3.E54)

The compressed certificate has 7,826,346 bytes and SHA-256
`5983024669533eac3bcaf1b0978907bb479ddb1a1d8ed7b1b1032056f998ab7a`.
Its decoded 98,075,348 bytes have SHA-256
`c4f704adcff349b8eb3ec9f36bb300f34c1b0d8d0a9d02f9ed5ee2c1294a5d8f`.
The recorded exact replay completed every leaf and returned `PASS`.
Run `python3 -B replay_bloch_slab.py` from the evidence directory to
check the same decoded certificate with the existing cuts and exact checker.
[Compressed certificate](../wu-warm-coherence-evidence/sharp/bloch-certificate.json.gz) · [Exact replay entry point](../wu-warm-coherence-evidence/sharp/replay_bloch_slab.py)

## 追加锚（本行以下为增补区）

## 364. A one-sided spectral derivative for every complex frame

Use the same two-mode cubic Wu functional as in Theorem 362.1. In
warm-first occupation order, the jumps are
$J_w=|0\rangle\langle1|\otimes I$ and
$J_c=Z\otimes|0\rangle\langle1|$, where $Z=\operatorname{diag}(1,-1)$.
The reference remains
$D=\operatorname{diag}(1,8)/9\otimes\operatorname{diag}(1,4096)/4097$.
Let $\Delta$ denote the complete normalized deficit with the original
coefficient $\alpha_0=255/(1456\log2)$.

Fix any common complex orthonormal frame $U$, and fix
$r\in[49/25,51/25]$, $u\in[4/25,41/50]$. Write
$x=(r,1,c,cu)$, $m_i=x_i^3$, $T=\sum_i m_i$, and
$\rho(c)=U\operatorname{diag}(m_i/T)U^*$. Put $c_0=69/500$.

**lemma 364.1.** For every such frame and every $137/1000\le c\le c_0$,
the function $F(c)=T\Delta(\rho(c))$ satisfies $F'(c)<3/10$.

For one jump let $V_{ij}=|\langle\psi_i,J\psi_j\rangle|^2$ in
target-first order. The two jump parameters $(\theta,g,f)$ are
$(2,1/4,765/1456)$ and $(16,9/16388,765/364)$. By Continuation IV
(272.3), the corresponding costs are
$$
k(v,w)=A_\theta v^3+gw^3-g\theta^2v^2w-g\theta vw^2,qquad
A_\theta=g\theta^3-f,
$$
and $F$ is the sum over both jumps of $k(x_i,x_j)V_{ij}$ plus
$\alpha_0 H$, where
$H=T\log T-\sum_i m_i\log m_i-T\log K$ and
$K=(9/8)(4097/4096)$. In particular the Gibbs field remains in the
actual full deficit.

For $L=\{2,3\}$, summing the balances
$\sum_j(V_{ij}+V_{ji})=1$ over $i\in L$ gives twice the internal
sum $\sum_{i,j\in L}V_{ij}$ plus the two nonnegative cross-block
sums. Thus the internal sum is at most one, with diagonal entries
counted twice in the balance. A cost with both indices outside $L$
is constant. If only $j\in L$, its derivative has sign at most
zero because the derivative factor is
$3x_j^2-\theta^2 x_i^2-2\theta x_ix_j$ and $3c_0^2<\theta^2$.
If only $i\in L$, its derivative has sign at most zero because
$3A_\theta c_0^2<g\theta$, for each mode, and $x_j\ge1$.
If both are in $L$, homogeneity gives
$k'(x_i,x_j)\le3c_0^2(A_\theta+g)$, since
$(x_i/c,x_j/c)$ has entries at most one and $A_\theta>0$.
Summing gives an upper bound $38949741/364000000$ on the derivative
of the sum of the two transition terms.

The entropy derivative is
$$
H'=3c^2\{(1+u^3)\log(T/(Kc^3))-u^3\log(u^3)\}.
$$
Here $T\le T_{\max}=148339704793789/15625000000000<10$,
$\log(T_{\max}/(137/1000)^3)<33/4$, and $\alpha_0<253/1000$.
The logarithm tangent bound at $3/8$, together with
$\log(8/3)<1$, gives $-v\log v\le3/8$ for positive $v$.
The rational logarithm comparisons follow from the forty-term
atanh brackets of Continuation IV §272 with binary range reduction.
If $\log(T/(Kc^3))$ is nonnegative, replace $1+u^3$ by
$1+(41/50)^3$ before using the logarithm bound. A negative logarithm
instead contributes a nonpositive term. In either case
$H'\le94080592719/125000000000$ and
$$
 F'\le\frac{3383196892419537}{11375000000000000}<\frac3{10}.
$$
Only the physical shared-frame balances were used on the transition
terms. The estimate is uniform on the closed $r,u$ rectangle.

## 365. Strict deficits below the certified endpoint

**theorem 365.1.** In the same closed $r,u$ rectangle, with its unrestricted
physical complex frame, one has
$$
\begin{aligned}
\Delta(\rho(c))&>10^{-7}
&&\text{for } 5519/40000\le c\le69/500,\\
\Delta(\rho(c))&>10^{-8}
&&\text{for } 34493/250000\le c\le69/500.
\end{aligned}
$$

Theorem 362.1 gives $F(c_0)>T(c_0)/10^6$ for the very same frame.
Integrating Lemma 364.1 along its faithful spectral path yields
$$
 F(c)>\frac{1+(49/25)^3}{10^6}-\frac3{10}(c_0-c).
$$
For the first lower endpoint the right side is
$32173/31250000000>10/10^7$. For the second it is
$253/1953125000>10/10^8$. Since $T<10$ and these quantities are
positive, division proves both strict margins on the stated closed
boxes. This argument uses the previous exact certificate at $c_0$
and a uniform one-sided derivative below it.

For the original observable $X>0$ put
$Y=D^{1/6}XD^{1/6}$ and $\rho=Y^3/\operatorname{Tr}Y^3$.
The homogeneous deficit in the two strips exceeds
$10^{-7}\operatorname{Tr}Y^3$ and
$10^{-8}\operatorname{Tr}Y^3$, respectively. The inverse
$X=D^{-1/6}\rho^{1/3}D^{-1/6}$ realizes every faithful state in
the strips. The adjoining proof in Theorem 362.1 retains its
$10^{-6}$ margin. The general coherent sign at smaller $c$ and
the full original time equivalence remain open.
[Wu v1, Remark 3.15 and (3.54)–(3.55)](https://arxiv.org/html/2610.33686v1#S3.E54)

## 366. Rational arithmetic and physical scope

The small exact replay checks the four derivative cases for all
$32$ costs, the logarithmic brackets, the one-sided derivative
constant and the strict rational excesses. It also checks the actual
complex CAR transition balances in a Gaussian-rational frame. The
endpoint uses the exact published $95,131$-leaf certificate of
Theorem 362.1. Main's existing cubic occupation bounds use specified
occupation hypotheses. Here the balance argument transports the
endpoint over a spectral interval for every complex frame at the
same reference.

## 追加锚（本行以下为增补区）

## 367. A closed unequal-temperature no-vacuum spectral strip

This appendix continues the immutable text through §366 of
`docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_V.md`
at Theory commit `3a44535509d3b7ad2d0be56b0c04f4940c7d7b47`.
The complete pinned file has SHA-256
`3c15255d19cf6c5537c93fb6defe6ebb936298c97313bbcad2a0d38d4858c948`.
The numbering below begins after its actual last numbered section,
“366. Rational arithmetic and physical scope,” and its final append anchor.

Use warm-first occupation order $00,01,10,11$, ordinary unnormalized
trace, natural logarithms and the physical CAR jumps
$$
 J_w=e\otimes I,\qquad J_c=Z\otimes e,\qquad
 e=|0\rangle\langle1|,\quad Z=\operatorname{diag}(1,-1).
$$
Fix $p=3$ and the genuinely unequal inverse temperatures
$$
 \beta_w=3\log2,\qquad \beta_c=12\log2,
$$
whose cube-root Gibbs odds are $t_w=2$ and $t_c=16$. Throughout,
$$
 D=\frac{\operatorname{diag}(1,8)}9\otimes
       \frac{\operatorname{diag}(1,4096)}{4097},\qquad
 \alpha=\alpha_3^*(12\log2)=\frac{255}{1456\log2},\qquad
 \gamma_w=\frac14,\quad \gamma_c=\frac9{16388}.
$$
For the specified jump at odds $t$, put
$$
\begin{split}
 E_t(\rho)=\gamma_t\big[&\operatorname{Tr}\rho(t^3JJ^*+J^*J)\\
 &-t^2\operatorname{Tr}(\rho^{2/3}J\rho^{1/3}J^*)
 -t\operatorname{Tr}(\rho^{1/3}J\rho^{2/3}J^*)\big],\\
 D_{\rm rel}(\rho\Vert D)&=\operatorname{Tr}\rho\log\rho-
                                 \operatorname{Tr}\rho\log D,\\
 \Delta(\rho)&=E_2(\rho)+E_{16}(\rho)-\alpha D_{\rm rel}(\rho\Vert D).
\end{split}                                                    \tag{367.1}
$$
Zero eigenvalues use continuous positive powers and $0\log0=0$.
This is the full Gibbs entropy in the original four-dimensional algebra.

**Theorem 367.1 (Closed spectral strip, every complex eigenframe).**
Let $\rho$ be any trace-one complex positive semidefinite density supported
on
$$
 H_{\rm nv}=\operatorname{span}\{u_1=|01\rangle,u_2=|10\rangle,g=|11\rangle\}.
$$
Suppose its three eigenvalues on this space, in the indicated spectral
labeling, are
$$
 \frac{(s^3,1,h^3)}{T},\qquad T=1+s^3+h^3,\qquad
 (h,s)\in[49/25,51/25]\times[0,1].                         \tag{367.2}
$$
Then
$$
                         \Delta(\rho)>\frac1{10000}.     \tag{367.3}
$$
Every $U(3)$ eigenframe on $H_{\rm nv}$ is allowed: phases, occupations
and all positivity-allowed coherences are unrestricted. The theorem
includes rank two at $s=0$, rank three for $s>0$, the repeated wall $s=1$
and the entire distinct-spectrum interior $0<s<1$. The parameter $h$ is
a spectral root ratio; the physical temperatures remain fixed above.

To state the same result in the original observable normalization, set
$G=D^{1/6}$, $Y=GXG$, $T_X=\operatorname{Tr}Y^3$, and define
$$
 K_V(X)=\tfrac12\{V^*V,X\}-V^*XV,\qquad
 L=\sum_{t=2,16}\left[\frac2{1+t^3}K_J+
                          \frac{2t^3}{1+t^3}K_{J^*}\right].
$$
For every nonzero $X\ge0$ such that $\ker Y$ contains $|00\rangle$ and
its three roots on $H_{\rm nv}$, up to common positive scale, are $(s,1,h)$
in (367.2), the unhalved homogeneous original deficit is
$$
\begin{split}
 &\frac98\operatorname{Tr}(Y^2G L(X)G)\\
 &\quad-\alpha\left[\operatorname{Tr}(Y^3\log Y^3)
       -T_X\log T_X-\operatorname{Tr}(Y^3\log D)\right]\\
 &=T_X\Delta(Y^3/T_X)>\frac{T_X}{10000}.                  \tag{367.4}
\end{split}
$$
Indeed the per-mode Gibbs sandwich identity gives
$(9/8)\operatorname{Tr}(Y^2GL_t(X)G)=T_XE_t(Y^3/T_X)$;
scaling the logarithm gives the displayed entropy identity. These are
the existing physical normalization identities, extended to singular
inputs by continuity. Conversely
$X=D^{-1/6}\rho^{1/3}D^{-1/6}$ realizes every state in Theorem 367.1 with
$T_X=1$. The zero observable has deficit zero. An explicit faithful
extension, including positive definite original observables, is proved
in §371.

## 368. Exact complex compression and the two Hermitian signs

We reuse the attained no-vacuum compression of Continuation IV,
Theorem 227.1, giving its required formulas here. Set
$z=(s,1,h)$, $m_i=z_i^3$ for $i=0,1,2$, and choose an arbitrary
orthonormal spectral frame $v_i$ on $H_{\rm nv}$. Write
$$
\begin{gathered}
 x_i=|\langle g,v_i\rangle|^2,\qquad
 y_i=|\langle u_1,v_i\rangle|^2,\qquad
 |\langle u_2,v_i\rangle|^2=1-x_i-y_i,\\
 a=\sum_i z_ix_i,\quad c=\sum_i z_i^2x_i,\quad q=\sum_i m_ix_i,
 \qquad S_1=s+1+h,\quad S_2=s^2+1+h^2.
\end{gathered}
$$
Let $\kappa=\alpha\log2=255/1456$ and, for $j=w,c$, put
$$
 A_j=\gamma_jt_j^2,\qquad B_j=\gamma_jt_j,\qquad
 H_j=\gamma_j(t_j^3-1)-3\alpha\log t_j.
$$
All these constants are rational. Explicitly,
$$
\begin{gathered}
 A_w=1,\quad B_w=1/2,\quad
 A_c=576/4097,\quad B_c=36/4097,\\
 H_w=7/4-3\kappa,\qquad H_c=36855/16388-12\kappa,\qquad
 Z_0=\frac98\frac{4097}{4096}=\frac{36873}{32768}.
\end{gathered}
$$
Define
$$
\begin{split}
 C(h,s)&=(\gamma_w+\gamma_c)T+\alpha\big[T\log T
                 -s^3\log(s^3)-h^3\log(h^3)-T\log Z_0\big],\\
 F&=C+H_c(T-q)-A_ca(S_2-c)-B_cc(S_1-a),\\
 d_i&=(H_w-H_c)m_i-(A_w-A_c)a z_i^2-(B_w-B_c)c z_i.
\end{split}                                                    \tag{368.1}
$$
Direct substitution into the full physical deficit gives the exact identity
$$
                      T\Delta(\rho)=F+\sum_i d_iy_i.     \tag{368.2}
$$
The compressed jumps are $|u_1\rangle\langle g|$ and
$-|u_2\rangle\langle g|$. Each mixed trace is a $g$ diagonal of one
power times a $u_j$ diagonal of the other power; the cold minus sign
cancels with its adjoint. The affine terms are computed before compression
using $JJ^*+J^*J=I$ in the four-dimensional algebra. The zero vacuum
contributes no density or powers. Also
$D_{u_1u_1}=D_{gg}/8$, $D_{u_2u_2}=D_{gg}/4096$ and $D_{gg}=1/Z_0$,
which give exactly the fields $H_w,H_c$ and the constant in (368.1).
Replacing the original generator by a compressed Lindblad generator
without these full affine terms would not yield (368.2).

Rephase the spectral columns so that the $g$ row is $\sqrt{x}$.
For every $x$ in the full closed simplex $x_i\ge0$, $\sum_i x_i=1$,
every unit vector in $\sqrt{x}^{\perp}\subset\mathbb C^3$ can be the
$u_1$ row, and extends to a unitary frame. Let $M_x$ be the compression
of $\operatorname{diag}(d_i)$ to this two-dimensional plane. Then
$$
 b_x=\operatorname{Tr}M_x=\sum_i(1-x_i)d_i,\qquad
 e_x=\det M_x=\sum_i x_id_jd_k,\quad\{i,j,k\}=\{0,1,2\}. \tag{368.3}
$$
The trace removes the $\sqrt{x}$ Rayleigh quotient. The determinant
follows from Cauchy--Binet: the squared complementary minors of an
orthonormal basis of $\sqrt{x}^{\perp}$ are precisely $x_i$.
In particular the minimum over all complex frames with this $g$ row is
exactly $F+\lambda_{\min}(M_x)$. This argument applies also when some
$x_i$ vanish and when the spectrum repeats.

Set $\delta=1/10000$. It therefore suffices to show that
$(F-\delta T)I+M_x$ is positive definite everywhere. For a two-dimensional
Hermitian matrix this is equivalent to its trace and determinant both
being strictly positive. The following certificate checks both signs;
it imposes no presumed location or reality condition on a minimizer.

## 369. Rational lower interpolation in the spectral masses

Writing $u=h^3$, $v=s^3$, the function
$$
                 (1+u+v)\log(1+u+v)-u\log u-v\log v
$$
is concave jointly in $(u,v)$. Its interior Hessian has quadratic form
$$
 \frac{(a+b)^2}{1+u+v}-\frac{a^2}{u}-\frac{b^2}{v}\le0
$$
by Cauchy--Schwarz; continuity includes $v=0$. Thus $C$ of (368.1)
is separately concave in the two masses. For any closed root rectangle
$R=[h_0,h_1]\times[s_0,s_1]$, define nonnegative weights
$$
\begin{gathered}
 w_0(h)=\frac{h_1^3-h^3}{h_1^3-h_0^3},\quad
 w_1(h)=\frac{h^3-h_0^3}{h_1^3-h_0^3},\\
 v_0(s)=\frac{s_1^3-s^3}{s_1^3-s_0^3},\quad
 v_1(s)=\frac{s^3-s_0^3}{s_1^3-s_0^3}.
\end{gathered}
$$
If $C^-_{ij}\le C(h_i,s_j)$ are rational corner bounds, successive
one-coordinate concavity gives
$$
 C(h,s)\ge C_-(h,s):=\sum_{i,j=0}^1w_i(h)v_j(s)C^-_{ij}. \tag{369.1}
$$
This is interpolation in the masses, not interpolation in the roots.
The polynomial $C_-$ has degree at most three in each root variable.

Here is the exact corner calculation. For $1\le y\le2$ set
$z=(y-1)/(y+1)$ and
$$
 L_{50}(y)=2\sum_{j=0}^{49}\frac{z^{2j+1}}{2j+1},\qquad
 L_{50}(y)\le\log y\le
 L_{50}(y)+\frac{2z^{101}}{101(1-z^2)}.                  \tag{369.2}
$$
The series is the positive atanh series; replacing all tail denominators
by $101$ proves the upper bound. Binary range reduction writes any
positive rational $x=2^k y$ with $1\le y<2$. Compute $\log2$ by (369.2)
at $y=2$ and combine with $k\log2$, reversing endpoints of that product
when $k<0$. If $[l_2,u_2]$ is the resulting interval for $\log2$, use
$[\kappa/u_2,\kappa/l_2]$ for $\alpha$.

At each corner, bound
$T\log T-h^3\log(h^3)-s^3\log(s^3)-T\log Z_0$
by interval addition and positive-mass multiplication. Its $s=0$ term is
exactly zero. Multiply its interval by the interval for $\alpha$ using
all four endpoint products, then add the exact $(\gamma_w+\gamma_c)T$.
If $L$ is the resulting lower endpoint, take
$$
                    C^-_{ij}=2^{-72}\lfloor2^{72}L\rfloor.\tag{369.3}
$$
Every step is rational arithmetic, including the downward rounding for
negative numbers. The executable calculation in §370 implements exactly
these choices, so corner constants need not be separately tabulated.

## 370. The complete 22-leaf closed cover and replay calculation

Use formal simplex coordinates $x_0,x_1,x_2$, set $S=x_0+x_1+x_2$,
and homogenize $a,c,q$ as their linear moment polynomials. For each
rectangle use its own $C_-$ and put
$$
\begin{split}
 F_h&=(C_--\delta T)S^2+H_c(TS-q)S
                  -A_ca(S_2S-c)-B_cc(S_1S-a),\\
 D_i&=(H_w-H_c)m_iS-(A_w-A_c)a z_i^2-(B_w-B_c)c z_i,\\
 B_h&=\sum_i(S-x_i)D_i,\\
 P_{\rm tr}&=2F_h+B_h,\\
 P_{\rm det}&=F_h^2+F_hB_h+S\sum_i x_iD_jD_k,
                          \qquad\{i,j,k\}=\{0,1,2\}.
\end{split}                                                    \tag{370.1}
$$
On $S=1$ these are the trace and determinant of the comparison matrix
formed with $C_-$ instead of $C$. Its simplex degrees are two and four;
its degrees in each of $h,s$ are at most three and six, respectively.
The true comparison matrix is this lower matrix plus the nonnegative
scalar $(C-C_-)I$.

For completeness the full coefficient calculation is as follows.
For any monomial coefficient $p_{ijkef}$ of
$x_0^ix_1^jx_2^kh^es^f$, substitute
$h=h_0+(h_1-h_0)t$, $s=s_0+(s_1-s_0)v$. Its contribution to the
coefficient $c_{ab}$ at $x_0^ix_1^jx_2^kt^av^b$ is
$$
 p_{ijkef}\binom ea h_0^{e-a}(h_1-h_0)^a
                \binom fb s_0^{f-b}(s_1-s_0)^b,
 \qquad a\le e,\ b\le f,                                \tag{370.2}
$$
with contributions summed over $e,f$. For fixed $(i,j,k)$ with
$i+j+k=n$, the tensor Bernstein coefficient at $(A,B)$ is
$$
 \frac1{\binom n{i,j,k}}
 \sum_{a\le A,\ b\le B} c_{ab}
       \frac{\binom Aa}{\binom ma}
       \frac{\binom Bb}{\binom mb}.                     \tag{370.3}
$$
Use $(n,m)=(2,3)$ for the trace and $(4,6)$ for the determinant.
The simplex basis is $\binom n{i,j,k}x_0^ix_1^jx_2^k$;
the interval bases are $\binom mA t^A(1-t)^{m-A}$ and its $v$ analogue.
Each basis is nonnegative and sums to one on its closed domain.
Thus every polynomial value is a convex combination of its coefficients.

The following single Python block is the complete executable certificate.
It has no file, package, repository, network or external-certificate
inputs. Save the block as a Python script, or execute it directly, using
Python 3; standard-library rational arithmetic suffices. The code's
internal variable `r` denotes the manuscript's spectral variable $h$.
The `LEAVES` rows give, in order,
`h0 h1 s0 s1 depth trace_min determinant_min`.
All endpoints and per-leaf minima are exact; depth records the source
bisection depth and is not needed for the closed-cover argument.
The 22 rows constitute the complete cover data, without listing the
18,282 individual coefficients.

```python
from fractions import Fraction as Q
from math import comb, factorial
from functools import lru_cache
ZERO=(0,0,0,0,0)
def const(v):return {ZERO:Q(v)} if v else {}
def add(*ps):
 d={}
 for p in ps:
  for k,v in p.items():d[k]=d.get(k,Q(0))+v
 return {k:v for k,v in d.items() if v}
def scale(p,c):return {k:v*c for k,v in p.items() if v*c}
def mul(p,q):
 d={}
 for k,v in p.items():
  for l,w in q.items():
   m=tuple(a+b for a,b in zip(k,l));d[m]=d.get(m,Q(0))+v*w
 return {k:v for k,v in d.items() if v}
def sub(p,q):return add(p,scale(q,-1))
def power(p,n):
 r=const(1)
 for _ in range(n):r=mul(r,p)
 return r
vs=[{tuple(int(i==j) for i in range(5)):Q(1)} for j in range(5)]
xs=vs[:3];r,s=vs[3:];S=add(*xs)
v=[s,const(1),r];l=[power(t,3) for t in v]
T=add(*l);a=add(*(mul(v[i],xs[i]) for i in range(3)))
c=add(*(mul(power(v[i],2),xs[i]) for i in range(3)))
q=add(*(mul(l[i],xs[i]) for i in range(3)))
SR=add(*v);SB=add(*(power(t,2) for t in v))
g=[Q(1,4),Q(9,16388)];al=Q(255,1456)
A=[g[0]*4,g[1]*256];B=[g[0]*2,g[1]*16]
H=[g[0]*7-3*al,g[1]*4095-12*al]
Z=Q(36873,32768);MARGIN=Q(1,10**4)
@lru_cache(None)
def log_bounds(x,n=50):
 x=Q(x);assert x>0;k=0
 while x>=2:x/=2;k+=1
 while x<1:x*=2;k-=1
 def unit(y):
  z=(y-1)/(y+1);z2=z*z;sm=Q(0);term=z
  for j in range(n):sm+=2*term/Q(2*j+1);term*=z2
  err=2*z**(2*n+1)/(Q(2*n+1)*(1-z2))
  return sm,sm+err
 lo,hi=unit(x);l2,h2=unit(Q(2))
 return (lo+k*l2,hi+k*h2) if k>=0 else (lo+k*h2,hi+k*l2)
L2,U2=log_bounds(Q(2))
def imul(a,b):
 v=[x*y for x in a for y in b];return min(v),max(v)
@lru_cache(None)
def endpoint_C(rr,ss):
 u=ss**3;v=rr**3;tt=1+u+v
 lt,ut=log_bounds(tt);lz,uz=log_bounds(Z);le,ue=log_bounds(v)
 lo=tt*lt-v*ue-tt*uz;hi=tt*ut-v*le-tt*lz
 if u:
  lu,uu=log_bounds(u);lo-=u*uu;hi-=u*lu
 zl,zu=imul((lo,hi),(al/U2,al/L2))
 exact_lower=sum(g)*tt+zl;den=2**72
 rounded=Q(exact_lower.numerator*den//exact_lower.denominator,den)
 assert rounded<=exact_lower
 return rounded

def polys(rl,rh,sl,sh):
 rw=[scale(sub(const(rh**3),power(r,3)),1/(rh**3-rl**3)),scale(sub(power(r,3),const(rl**3)),1/(rh**3-rl**3))]
 sw=[scale(sub(const(sh**3),power(s,3)),1/(sh**3-sl**3)),scale(sub(power(s,3),const(sl**3)),1/(sh**3-sl**3))]
 C=add(*(scale(mul(rw[i],sw[j]),endpoint_C(rr,ss)) for i,rr in enumerate([rl,rh]) for j,ss in enumerate([sl,sh])))
 C=sub(C,scale(T,MARGIN))
 F=add(mul(C,power(S,2)),scale(mul(sub(mul(T,S),q),S),H[1]),
       scale(mul(a,sub(mul(SB,S),c)),-A[1]),scale(mul(c,sub(mul(SR,S),a)),-B[1]))
 D=[add(scale(mul(l[i],S),H[0]-H[1]),scale(mul(a,power(v[i],2)),-(A[0]-A[1])),
        scale(mul(c,v[i]),-(B[0]-B[1]))) for i in range(3)]
 st=add(*(mul(sub(S,xs[i]),D[i]) for i in range(3)))
 trace=add(scale(F,2),st)
 det=add(power(F,2),mul(F,st),mul(S,add(*(mul(xs[i],mul(D[(i+1)%3],D[(i+2)%3])) for i in range(3)))))
 return trace,det

def bernstein(poly,rl,rh,sl,sh,n,m):
 groups={}
 for (i,j,k,e,f),co in poly.items():
  assert i+j+k==n and e<=m and f<=m
  groups.setdefault((i,j,k),{})[(e,f)]=co
 vals=[]
 rm=[[Q(comb(e,h))*rl**(e-h)*(rh-rl)**h for h in range(e+1)] for e in range(m+1)]
 sm=[[Q(comb(f,h))*sl**(f-h)*(sh-sl)**h for h in range(f+1)] for f in range(m+1)]
 weights=[[Q(comb(h,e),comb(m,e)) for e in range(h+1)] for h in range(m+1)]
 for i in range(n+1):
  for j in range(n+1-i):
   k=n-i-j;mon=[[Q(0) for _ in range(m+1)] for _ in range(m+1)]
   for (e,f),co in groups.get((i,j,k),{}).items():
    for h in range(e+1):
     cc=co*rm[e][h]
     for t in range(f+1):mon[h][t]+=cc*sm[f][t]
   multi=Q(factorial(n),factorial(i)*factorial(j)*factorial(k))
   intermediate=[[sum((mon[e][t]*weights[h][e] for e in range(h+1)),Q(0)) for t in range(m+1)] for h in range(m+1)]
   for h in range(m+1):
    for t in range(m+1):vals.append(sum((intermediate[h][f]*weights[t][f] for f in range(t+1)),Q(0))/multi)
 return vals

# Complete closed-cover data: h0 h1 s0 s1 depth trace_min determinant_min.
LEAVES = """
49/25 51/25 0 1/16 4 20409570656429765507732402772877487/8596805315961138750423040000000000 63653557865689101954261255717809482929449038847976799170915972409451/96113821355166305258433795789694904399654126249574400000000000000000000
49/25 2 1/16 3/32 6 708006867737768232135738378440379/307028761284326383943680000000000 51349485342797878631495313434543973757789196688784140235010227/222525893885785126281672252943591918120980134235587215360000000000
49/25 99/50 3/32 1/8 7 9614127943122365034063211616243431/4298402657980569375211520000000000 17521518278987310516135647193478585786886468952557191250633261636741/28907436967398886854976579568994019724943828608614400000000000000000000
99/50 199/100 3/32 7/64 9 2494266061638994477449568522301583/1074600664495142343802880000000000 15906322654625982097340167125482882775564348277340098417956144841/73905061640537694662102285238479962773778962841600000000000000000000
199/100 2 3/32 7/64 9 10086264878951038802122472125311779/4298402657980569375211520000000000 79002666968860332060539719706015716238873020645617121774354761/3614448953320178188431226863517591975998251803545551503360000000000
99/50 199/100 7/64 1/8 9 9824610738797967094807762446409457/4298402657980569375211520000000000 8879818423012990253910475383719392572604296501512891600442253071891/49959821669003481591581144821212454835074578880921600000000000000000000
199/100 399/200 7/64 15/128 11 769952004177527314122314822867733/330646358306197644247040000000000 1056158047500517697082588000747567393789436457144622752783845130764669/18108377383297310181142958764823643358751141922445721600000000000000000000
399/200 2 7/64 15/128 11 774170407626023568264504052128101/330646358306197644247040000000000 24959493540144095276350711235832587053935258678629245027611863908031/4439198310144069330965212057372838535072463617847774181274419200000000000
199/100 2 15/128 1/8 10 19864587968380620145696700503889183/8596805315961138750423040000000000 1588785196465107642871960517467702286703393975066643266745961/56475764895627784194237919742462374624972684430399242240000000000
2 51/25 1/16 3/32 6 189286839299173146857372461507/78599362888787554289582080000 8443183698915809832370868166326309945099153539319248513442389/33086763980024914028821625964813762278088870455651860480000000000
2 201/100 3/32 7/64 9 1305230920535713322200933423453/550195540221512880027074560000 5227418490579566415431372118099908303848058035758699717418653/280828828401364252008580259904462280561601510720111902720000000000
201/100 101/50 3/32 7/64 9 10309631502264979948611321423829671/4298402657980569375211520000000000 14799126066988758208513156406948880095395361901912242372019968241/73905061640537694662102285238479962773778962841600000000000000000000
2 401/200 7/64 15/128 11 12454729809756849337725974873/5290341732899162307952640000 282381338993843506915250121422719873657720375259579416330353270031/91049997638217654402363276022511302612891775939634193550540800000000000
401/200 201/100 7/64 15/128 11 1565405475719058484372705357302123/661292716612395288494080000000000 99041972538476535946893976577952967411168520267668250586838953987843/2263547172912163772642869845602955419843892740305715200000000000000000000
2 201/100 15/128 1/8 10 75607502218225752692542662623/32364443542441934119239680000 94863073139541011390458979458974395753751735611282891740453/4387950443771316437634066561007223133775023605001748480000000000
201/100 101/50 7/64 1/8 9 74651508411074308735616639354561/31605901896915951288320000000000 686407583565427311745159826617456227491561824426907746359454851/4619066352533605916381392827404997673361185177600000000000000000000
101/50 51/25 3/32 1/8 7 10265257441052428370502445360125093/4298402657980569375211520000000000 175800234498561084853479443585688732292785550321848760101924628596443/303528088157688311977254085474437207111910200390451200000000000000000000
49/25 2 1/8 3/16 5 1287803439098808564453117615240133/614057522568652767887360000000000 1363573389190573946127462255629333717264680313999224104536537/39269275391609139932059809342986809080172964865103626240000000000
2 51/25 1/8 3/16 5 43049951840063842019200592191/19649840722196888572395520000 17371089226585597901942750643275428017310425199254200376259/5838840702357337769792051640849487460839212433350328320000000000
49/25 51/25 3/16 1/4 4 1296635275746204951095915168161249/661292716612395288494080000000000 504858203057258942332685226818615235635516483844706694254913828659451/96113821355166305258433795789694904399654126249574400000000000000000000
49/25 51/25 1/4 1/2 2 13101323847735350601348914776252487/8596805315961138750423040000000000 42101082239701279126769051249307132014313816487244987059836616314359/1847891572965026878666119804146515876631040072089600000000000000000000
49/25 51/25 1/2 1 1 7558707260631185928058264756029209/6447603986970854062817280000000000 53532112711560356900188818056846242975750537066379737066159573685169/295620246562150778648409140953919851095115851366400000000000000000000
"""

def verify():
    rows = [row.split() for row in LEAVES.splitlines() if row.strip()]
    assert len(rows) == 22 and max(int(row[4]) for row in rows) == 11
    bounds = []
    area = Q(0)
    trace_min = det_min = None
    nt = nd = 0
    for row in rows:
        rl, rh, sl, sh = map(Q, row[:4])
        assert Q(49,25) <= rl < rh <= Q(51,25)
        assert Q(0) <= sl < sh <= Q(1)
        tr, de = polys(rl, rh, sl, sh)
        bt = bernstein(tr, rl, rh, sl, sh, 2, 3)
        bd = bernstein(de, rl, rh, sl, sh, 4, 6)
        assert len(bt) == 96 and len(bd) == 735
        mt, md = min(bt), min(bd)
        assert mt == Q(row[5]) and md == Q(row[6])
        assert mt > 1 and md > Q(1,400000)
        trace_min = mt if trace_min is None else min(trace_min,mt)
        det_min = md if det_min is None else min(det_min,md)
        nt += len(bt)
        nd += len(bd)
        area += (rh-rl)*(sh-sl)
        bounds.append((rl,rh,sl,sh))
    assert area == Q(2,25)
    for i, (rl,rh,sl,sh) in enumerate(bounds):
        for al,ah,bl,bh in bounds[:i]:
            assert min(rh,ah) <= max(rl,al) or min(sh,bh) <= max(sl,bl)
    assert nt == 2112 and nd == 16170
    assert trace_min == Q(
        7558707260631185928058264756029209,
        6447603986970854062817280000000000)
    assert det_min == Q(
        17371089226585597901942750643275428017310425199254200376259,
        5838840702357337769792051640849487460839212433350328320000000000)
    eta = Q(1,10**18)
    assert 12*eta+8*(Q(1,10**6)+Q(1,10**12))+2*Q(1,10**9) < Q(1,10**5)
    print('PASS: 22 closed leaves; 2112 trace and 16170 determinant coefficients')
    print('trace coefficients > 1; determinant coefficients > 1/400000')
    print('Delta > 1/10000; trace-radius 1/10^18 extension > 9/100000')

verify()
```

The sparse polynomial dictionaries in this code have keys
$(i,j,k,e,f)$ for the powers of $(x_0,x_1,x_2,h,s)$; missing terms are
zero. Thus the script specifies both the polynomial arithmetic and the
conversion (370.2)–(370.3), rather than relying on an unavailable
coefficient file. There are $6\cdot4^2=96$ trace coefficients and
$15\cdot7^2=735$ determinant coefficients per rectangle. All 2,112 trace
coefficients exceed $1$, and all 16,170 determinant coefficients exceed
$1/400000$. The exact global minima are
$$
 \frac{7558707260631185928058264756029209}
 {6447603986970854062817280000000000},
 \qquad
 \frac{17371089226585597901942750643275428017310425199254200376259}
 {5838840702357337769792051640849487460839212433350328320000000000},
                                                               \tag{370.4}
$$
respectively. These are coefficient minima; they are not asserted to be
the optimal statewise deficit.

The checker verifies containment of every closed rectangle in (367.2),
pairwise disjoint interiors, and exact total area $2/25$, the area of
the root domain. Their finite union is closed. An uncovered point of
the root rectangle would have a relative open neighborhood of positive
area, including when it lies on a domain edge or corner, contradicting
the area equality. Hence the rectangles cover every boundary point as
well as the interior; this is a closed-cover proof, not node sampling.

Positivity of the Bernstein coefficients gives positive trace and
determinant of the lower comparison matrix throughout each closed
rectangle and the entire closed simplex. This two-dimensional Hermitian
matrix is positive definite. Adding $(C-C_-)I$ preserves positive
definiteness. Equation (368.2), minimized over the complete complex
row plane, therefore gives $T\Delta>\delta T$. Since $T>0$, this proves
Theorem 367.1. $\square$

## 371. An explicit full-density and faithful extension

**Corollary 371.1.** If $\sigma$ is any complex $4\times4$ density and
$\rho$ is a density in Theorem 367.1 with
$$
                    \|\sigma-\rho\|_1\le10^{-18},
$$
then
$$
                         \Delta(\sigma)>\frac9{100000}. \tag{371.1}
$$
There is no vacuum-kernel or phase restriction on $\sigma$.
In particular every $0<\epsilon\le10^{-18}/2$ gives the actual faithful
state $\sigma=(1-\epsilon)\rho+\epsilon D$ in this neighborhood.
Its original observable $X=D^{-1/6}\sigma^{1/3}D^{-1/6}$ is positive
definite. More generally each positive multiple of this $X$ has original
unhalved homogeneous deficit greater than
$9\operatorname{Tr}((GXG)^3)/100000$.

Proof. Set $\eta=\|\sigma-\rho\|_1$. For positive contractions $A,B$
and $0<a<1$,
$$
                \|A^a-B^a\|_{\rm op}\le\|A-B\|_{\rm op}^a.\tag{371.2}
$$
Indeed, with $d=\|A-B\|_{\rm op}$ one has $A\le B+dI$.
Operator monotonicity and scalar subadditivity in the spectral resolution
of $B$ give $A^a\le(B+dI)^a\le B^a+d^aI$; interchange $A,B$.
Here both states are contractions and $d\le\eta$.

Telescope the two power factors in each mixed trace in (367.1).
Every other factor has operator norm at most one, and for a $4\times4$
product $|\operatorname{Tr}C|\le4\|C\|_{\rm op}$. Each directed mixed
trace therefore changes by at most
$4(\eta^{1/3}+\eta^{2/3})$. The sum of the mixed coefficients is
$$
       (A_w+B_w)+(A_c+B_c)=\frac32+\frac{612}{4097}<2.
$$
The CAR identity $J^*J=I-JJ^*$ gives $t^3JJ^*+J^*J=I+(t^3-1)JJ^*$. Since the difference of the two densities has trace zero, the identity term drops out. The sum of the two affine variations is at most
$(2+9216/4097)\eta<(9/2)\eta$. Thus
$$
 |E_2(\sigma)+E_{16}(\sigma)-E_2(\rho)-E_{16}(\rho)|
 \le\tfrac92\eta+8(\eta^{1/3}+\eta^{2/3}).               \tag{371.3}
$$

The ordered eigenvalue distributions have total variation
$q\le\eta/2$ by the Hermitian eigenvalue trace-norm inequality. Maximal
coupling on four outcomes gives, for $S(A)=-\operatorname{Tr}A\log A$,
$$
 |S(\sigma)-S(\rho)|\le h_2(q)+q\log3\le4\sqrt\eta.    \tag{371.4}
$$
For an elementary last bound, $-q\log q\le\sqrt q$, since the maximum
of $-2x\log x$ is $2/e<1$, and
$-(1-q)\log(1-q)\le q\le\sqrt q$. Hence $h_2(q)\le2\sqrt q$;
use also $\log3<2$, $q\le\eta/2$ and $\eta\le1$.
The case $q=0$ follows by continuity.

The least eigenvalue of $D$ is $1/36873$, so
$\|\log D\|_{\rm op}<12$: indeed $36873<2^{16}$ and $\log2<3/4$,
the latter following from $1+3/4+(3/4)^2/2>2$. Also $\alpha<1/2$,
for example from the first term $\log2\ge2/3$ of (369.2).
Combining (371.3)–(371.4) and the Gibbs linear term yields
$$
\begin{split}
 |\Delta(\sigma)-\Delta(\rho)|
 &\le12\eta+8(\eta^{1/3}+\eta^{2/3})+2\sqrt\eta\\
 &\le\frac{12}{10^{18}}+\frac8{10^6}+\frac8{10^{12}}
                                     +\frac2{10^9}
 <\frac1{100000}.                                      \tag{371.5}
\end{split}
$$
The last comparison is exact rational arithmetic and is included in the
checker. Subtracting it from the strict margin of Theorem 367.1 proves
(371.1). Finally $\|\sigma-\rho\|_1\le2\epsilon$ and
$\sigma\ge\epsilon D>0$ for the indicated mixture. Applying (367.4)
to the faithful density and its inverse observable proves the homogeneous
claim with the original full entropy and unhalved normalization. $\square$

## 372. Attribution, relation to the pinned library and remaining scope

Wu's original functional, sharp one-qubit coefficient and motivating
finite signed-spin question are those of Jinsong Wu, *Sharp Logarithmic
Sobolev Inequalities for q-Araki-Woods Ornstein-Uhlenbeck Semigroups*,
[arXiv:2610.33686v1, Theorem 3.1, Remark 3.15 and (3.54)–(3.55)](https://arxiv.org/html/2610.33686v1#S3.E54).
The strip certificate above is a repository-derived restricted extension.

At the stated Theory pin, the equal-odds complex cubic result is already
proved in `WU_CUBIC_RANK_TWO_AND_UNEQUAL_TEMPERATURES.md`, Theorem 33.1;
its §34.7 gives finite-band near-diagonal continuation. Here the odds
are the fixed separated pair $(2,16)$. Continuation IV, Theorem 227.1,
Corollary 229.4 and §§229–232 supply the attained no-vacuum compression,
repeated-spectrum and boundary margins, local neighborhoods, and the hot
inverse-temperature-sum sector. Proposition 228.1 already obstructs
extending boundary-only minimization to unequal temperatures; no such
minimization is used here.

The most recent spectral-strip theorem before this appendix is Theorem
365.1, following Theorem 362.1: it controls faithful four-root boxes with
roots $(h,1,c,cu)$, $u\in[4/25,41/50]$, and small extensions below
$c=69/500$. The fixed vacuum kernel and roots $(h,1,s,0)$ of Theorem
367.1 are outside those faithful boxes. The present theorem supplies an
entire two-parameter distinct-spectrum no-vacuum region, every interior
spectral row, and an explicit full-density neighborhood. Some individual
states can satisfy older occupation or conditioning hypotheses as well;
there is no claim of disjointness from every prior sufficient sector or
of literature-wide priority.

The main normalization antecedents are
`WuTwoTemperatureCubicPhysicalBridge.energy_eq_operator` and
`WuTwoTemperatureCubicDeficit.deficit_eq_operator`, at main commit
`54f3b48baa40b152267bc3b98a2394c79a16af90`, with Mathlib pin
`56a005855ea17e0b0958f73ec801ae140b0a1679`. Their formal status is inherited;
this appendix claims no new Lean/kernel verification or official acceptance.

The result resolves the no-vacuum trace/determinant signs on (367.2).
It does not settle all no-vacuum spectra, the unrestricted unequal-
temperature two-mode inequality, arbitrary exponents or signed-spin
systems, or Wu's Conjecture 3.14 and its positive-temperature same-side
sufficiency. No negative original deficit or general time equivalence
is claimed. The self-contained rational certificate proves the stated
closed continuum domain and its quantitative faithful extension.

## 追加锚（本行以下为增补区）

## 373. A closed normalized spectral cone at the original temperatures

This append continues §§367–372 of
`WU_CUBIC_SIGNED_COLD_SPECTRAL_TRANSFER_CONTINUATION_V.md` at Theory
`9d9fd3af08229436e7dd1f978dc4870832b8a458`. The shared normalization
sources are main `8ec9d308d732c0a05e77de302dd3a39139443d17` and Mathlib
`56a005855ea17e0b0958f73ec801ae140b0a1679`.

Use ordinary unnormalized trace, natural logarithms, $p=3$, occupation
order $00,01,10,11$, and the actual signed CAR representation
$$
 J_w=e\otimes I,\quad J_c=Z\otimes e,\quad
 e=|0\rangle\langle1|,\quad Z=\operatorname{diag}(1,-1),\quad
 \Pi=Z\otimes Z.
$$
Thus $J_j^2=0$, $J_jJ_j^*+J_j^*J_j=I$,
$\{J_w,J_c\}=\{J_w,J_c^*\}=0$ and $\{\Pi,J_j\}=0$.
The original inverse temperatures and cube-root Gibbs odds are
$$
 \beta_w=3\log2,\quad\beta_c=12\log2,\qquad(t_w,t_c)=(2,16),
$$
with
$$
 D=\frac{\operatorname{diag}(1,8)}9\otimes
   \frac{\operatorname{diag}(1,4096)}{4097},\quad
 \alpha=\alpha_3^*(12\log2)=\frac{255}{1456\log2},\quad
 (\gamma_w,\gamma_c)=\left(\frac14,\frac9{16388}\right).
$$
For a density $\rho\ge0$, retain the complete physical functional
$$
\begin{aligned}
 E_t(\rho)&=\gamma_t\left[\operatorname{Tr}\rho(t^3JJ^*+J^*J)
 -t^2\operatorname{Tr}(\rho^{2/3}J\rho^{1/3}J^*)
 -t\operatorname{Tr}(\rho^{1/3}J\rho^{2/3}J^*)\right],\\
 \Delta(\rho)&=E_2(\rho)+E_{16}(\rho)
 -\alpha\left[\operatorname{Tr}\rho\log\rho
                         -\operatorname{Tr}\rho\log D\right].
 \tag{373.1}
\end{aligned}
$$
Continuous powers and $0\log0=0$ cover singular inputs.

**Theorem 373.1 (Closed cone, every complex eigenframe).** On
$H_{\rm nv}=\operatorname{span}\{u_1=|01\rangle,u_2=|10\rangle,g=|11\rangle\}$,
every density with sorted eigenvalues satisfying
$$
 0\le\lambda_0\le\lambda_1\le\lambda_2,\qquad
 \lambda_0+\lambda_1+\lambda_2=1,\qquad
 \lambda_2\ge\frac{343}{8}\lambda_1                         \tag{373.2}
$$
has $\Delta(\rho)>1/50$. This is a compact closed domain in normalized
spectral masses, including rank two, the repeated small-eigenvalue wall,
and every rank-one density on $H_{\rm nv}$. All $U(3)$ frames are allowed.
For $\lambda_1>0$ its exact root parametrization is
$$
 (\lambda_0,\lambda_1,\lambda_2)=\frac{(s^3,1,h^3)}T,
 \quad T=1+s^3+h^3,\quad0\le s\le1,\quad h\ge7/2.         \tag{373.3}
$$
Here $h$ changes the spectrum, not either physical temperature.

## 374. Exact elimination of the complex frame phases

**Lemma 374.1 (Attained two-dimensional compression).** Put
$z=(s,1,h)$, $m_i=z_i^3$, and, for an orthonormal eigenframe $v_i$,
$$
 x_i=|\langle g,v_i\rangle|^2,\quad
 y_i=|\langle u_1,v_i\rangle|^2,\quad
 a=\sum_i z_ix_i,\quad c=\sum_i z_i^2x_i,\quad q=\sum_i m_ix_i,
 \quad S_1=\sum_i z_i,\quad S_2=\sum_i z_i^2.
$$
With $\kappa=255/1456$, use the exact rational constants
$$
\begin{gathered}
 (A_w,B_w,A_c,B_c)=(1,1/2,576/4097,36/4097),\\
 H_w=7/4-3\kappa,\quad H_c=36855/16388-12\kappa,\quad
 Z_0=36873/32768,\\
 C=(\gamma_w+\gamma_c)T+
 \alpha[T\log T-s^3\log(s^3)-h^3\log(h^3)-T\log Z_0],\\
 F=C+H_c(T-q)-A_ca(S_2-c)-B_cc(S_1-a),\\
 d_i=(H_w-H_c)m_i-(A_w-A_c)a z_i^2-(B_w-B_c)c z_i.
 \tag{374.1}
\end{gathered}
$$
Then, exactly,
$$
 T\Delta(\rho)=F+\sum_i d_iy_i,\qquad
 \min_{\text{frames at }x}T\Delta=F+\lambda_{\min}(M_x),  \tag{374.2}
$$
where $M_x$ compresses $\operatorname{diag}(d_i)$ to
$\sqrt{x}^{\perp}\subset\mathbb C^3$. Its trace and determinant are
$$
 b=\sum_i(1-x_i)d_i,\qquad e=\sum_i x_id_jd_k,
 \quad\{i,j,k\}=\{0,1,2\}.                               \tag{374.3}
$$
Proof. The compressed jumps are $|u_1\rangle\langle g|$ and
$-|u_2\rangle\langle g|$; the cold sign cancels with its adjoint in
each directed mixed trace. The affine terms still use the original
four-dimensional $J^*J=I-JJ^*$, including jumps leaving $H_{\rm nv}$.
Since $D_{gg}=1/Z_0$, $D_{u_1u_1}=D_{gg}/8$ and
$D_{u_2u_2}=D_{gg}/4096$, the full relative entropy, with
$S(\rho)=-\operatorname{Tr}\rho\log\rho$, is
$$
 -S(\rho)+\log Z_0+\beta_w\langle u_1,\rho u_1\rangle
                         +\beta_c\langle u_2,\rho u_2\rangle.
$$
This proves the first identity with both original Gibbs fields
$\alpha\beta_w=3\kappa$, $\alpha\beta_c=12\kappa$ intact.
Every $x_i\ge0$, $\sum_i x_i=1$ occurs. Rephase columns to make the
$g$ row $\sqrt{x}$. Every complex unit row
in $\sqrt{x}^{\perp}$ occurs as the $u_1$ row and extends to a unitary.
Rayleigh minimization proves attainment; Cauchy–Binet gives (374.3)
because the squared complementary minors are $x_i$. This includes all
simplex faces and repeated spectra. No boundary-minimizer assumption,
parity twirl or parity-even restriction is imposed. ∎

## 375. A rational entropy envelope uniform in spectral scale

**Lemma 375.1 (Strict scalar reserve).** For all (373.3),
$$
 C\ge(11/50+\epsilon_0)T,\qquad
 \epsilon_0=\frac{186858749995084240683}
                  {293836119197890484633600}>0.           \tag{375.1}
$$
Proof. $C/T=\gamma_w+\gamma_c+\alpha S(\rho)-\alpha\log Z_0$,
and $S(\rho)\ge0$. The positive atanh series gives
$\log2\ge2(1/3+(1/3)^3/3)=56/81$. For $u=Z_0-1>0$,
integrating $1/(1+t)=1-t+t^2-t^3/(1+t)$ gives
$\log Z_0\le u-u^2/2+u^3/3$. Consequently
$$
 \gamma_w+\gamma_c-\kappa\frac{81}{56}(u-u^2/2+u^3/3)
                 -\frac{11}{50}=\epsilon_0.
$$
This uses the full entropy identity; only its nonnegative intrinsic
spectral entropy is bounded below. ∎

## 376. The complete 903-coefficient calculation

**Lemma 376.1 (Positive trace and determinant on the unbounded cone).**
Set $C_0=11/50$, $\delta=1/50$. Introduce formal simplex variables
$x_0,x_1,x_2$, $S=x_0+x_1+x_2$, keeping $a,c,q$ as their linear
moment polynomials. Form, entirely over $\mathbb Q$,
$$
\begin{aligned}
 F_h&=(C_0-\delta)TS^2+H_c(TS-q)S
              -A_ca(S_2S-c)-B_cc(S_1S-a),\\
 D_i&=(H_w-H_c)m_iS-(A_w-A_c)a z_i^2-(B_w-B_c)c z_i,\\
 B_h&=\sum_i(S-x_i)D_i,\\
 P_{\rm tr}&=2F_h+B_h,\\
 P_{\rm det}&=F_h^2+F_hB_h+S\sum_i x_iD_jD_k,
                         \quad\{i,j,k\}=\{0,1,2\}.        \tag{376.1}
\end{aligned}
$$
At $S=1$ these are the trace and determinant of
$(F_0-\delta T)I+M_x$, where $F_0$ replaces $C$ by $C_0T$ in $F$.

Here is a reproducible specification of every coefficient, including
zeros before conversion. Expand (376.1) in powers of
$(x_0,x_1,x_2,h,s)$, with coefficient $p_{ijkef}$, and put $h=7/2+t$.
For each $i+j+k=n$ define
$$
 c_{ijkvf}=\sum_{e\ge v}p_{ijkef}\binom ev(7/2)^{e-v},
 \qquad
 \beta_{ijkvb}=\frac1{\binom n{i,j,k}}
       \sum_{f=0}^{b}c_{ijkvf}\frac{\binom bf}{\binom6f}. \tag{376.2}
$$
Missing monomials are zero. The resulting basis is
$\binom n{i,j,k}x_0^ix_1^jx_2^k t^v B_b^6(s)$, where
$B_b^6(s)=\binom6b s^b(1-s)^{6-b}$. Enumerate all $i,j,k\ge0$ with
sum $n$, all $0\le v\le d$, and all $0\le b\le6$:

| Polynomial | $n$ | $d$ | Count | Exact minimum | Minimizing $(i,j,k,v,b)$ |
|---|---:|---:|---:|---|---|
| $P_{\rm tr}$ | 2 | 3 | 168 | $3642791/14913080$ | $(0,0,2,0,6)$ |
| $P_{\rm det}$ | 4 | 6 | 735 | $13269926269681/889599820345600$ | $(0,0,4,0,6)$ |

These are all $6\cdot4\cdot7+15\cdot7\cdot7=903$ coefficients;
every one is strictly positive. To verify completeness, expand each
$B_b^6$ back into powers: its contribution at $s^{b+r}$ is
$\beta_{ijkvb}\binom n{i,j,k}\binom6b\binom{6-b}r(-1)^r$,
$0\le r\le6-b$. Summing reproduces every shifted monomial exactly.

The rational replay implements (376.1)–(376.2)
using Python 3 standard-library `Fraction`, with no external inputs.
Running `python3 ../wu/replay.py` from the delivery directory reproduces
the two minima, all 903 strict signs and exact reverse reconstruction;
it also checks the signed four-dimensional CAR/parity, twelve exact
physical-compression fixtures (four complex), and the modulus below.
For a deterministic fingerprint, sort coefficient keys lexicographically,
serialize rows `[i,j,k,v,b,str(Fraction)]` using
`json.dumps(rows,separators=(',',':')).encode()`, and take SHA-256:

```text
trace:       40c39dace0f669d4384cc0d36173e565a95bc6eca750739357836dc462783c62
determinant: 47f78e95a3ae8bfa04225849f368968bf6143c83e03f2d7e8d6c05f902e7fa56
```

Proof of the continuum sign. For $t\ge0$, $0\le s\le1$ and the closed
simplex, all basis factors are nonnegative. The simplex and Bernstein
bases each sum to one. The $v=0$ contribution is at least the tabulated
positive minimum and all $v>0$ contributions are nonnegative. Thus both
polynomials are strictly positive on the entire unbounded domain.
A two-dimensional Hermitian matrix with positive trace and determinant
is positive definite. The true shifted matrix adds
$(C-C_0T)I\ge\epsilon_0TI$, so (374.2) yields
$\Delta(\rho)>1/50+\epsilon_0$ when $\lambda_1>0$.
For rank one, approximate in its own frame by
$(\varepsilon,\varepsilon,1-2\varepsilon)$ satisfying (373.2).
Continuity gives $\Delta\ge1/50+\epsilon_0>1/50$ at every endpoint,
proving Theorem 373.1. No finite $h$ cap or sampled sign inference is
used. ∎

## 377. Full-density neighborhood and positive homogeneous deficit

**Corollary 377.1 (Uniform faithful extension).** For any complex
$4\times4$ density $\sigma$ within trace norm $10^{-9}$ of a density
$\rho$ in (373.2), one has $\Delta(\sigma)>1/100$.
There is no vacuum-kernel, frame or phase restriction on $\sigma$.

Proof. Put $\eta=\|\sigma-\rho\|_1\le1$. For positive contractions,
operator monotonicity gives
$\|A^a-B^a\|_{\rm op}\le\|A-B\|_{\rm op}^a$ for $0<a<1$:
set $d=\|A-B\|_{\rm op}$, use $A\le B+dI$ and
$(B+dI)^a\le B^a+d^aI$, and interchange $A,B$.
Telescoping each directed mixed trace costs at most
$4(\eta^{1/3}+\eta^{2/3})$; their total coefficient is
$3/2+612/4097<2$. The affine variation is at most $(9/2)\eta$.
The eigenvalue distributions have total variation $q\le\eta/2$;
maximal coupling gives $|S(\sigma)-S(\rho)|\le h_2(q)+q\log3
\le4\sqrt\eta$, where $h_2(q)=-q\log q-(1-q)\log(1-q)$.
Here $-q\log q\le\sqrt q$,
$-(1-q)\log(1-q)\le q$, and $\log3<2$ suffice.
Since $\|\log D\|_{\rm op}<12$ and $\alpha<1/2$, altogether
$$
 |\Delta(\sigma)-\Delta(\rho)|
 \le12\eta+8(\eta^{1/3}+\eta^{2/3})+2\sqrt\eta
 \le\frac{2052003}{250000000}<\frac1{100}                 \tag{377.1}
$$
at $\eta\le10^{-9}$, using $\sqrt\eta\le10^{-4}$ for the last rational
bound. Subtract from Theorem 373.1. In particular
$\sigma=(1-\epsilon)\rho+\epsilon D$ is faithful and qualifies for
$0<\epsilon\le1/(2\cdot10^9)$, since
$\sigma\ge\epsilon D>0$ and $\|\sigma-\rho\|_1\le2\epsilon$. ∎

**Proposition 377.2 (Literal original observable).** For $X\ge0$,
put $G=D^{1/6}$, $Y=GXG$, $T_X=\operatorname{Tr}Y^3$, and
$$
 K_V(X)=\tfrac12\{V^*V,X\}-V^*XV,\qquad
 L=\sum_{t=2,16}\left[\frac2{1+t^3}K_J+
                         \frac{2t^3}{1+t^3}K_{J^*}\right].
$$
For $X\ne0$, the full unhalved homogeneous original deficit is exactly
$$
\begin{aligned}
 \mathcal D(X)&=\frac98\operatorname{Tr}(Y^2GL(X)G)\\
 &\quad-\alpha\left[\operatorname{Tr}(Y^3\log Y^3)-T_X\log T_X
                              -\operatorname{Tr}(Y^3\log D)\right]\\
 &=T_X\Delta(Y^3/T_X).                                   \tag{377.2}
\end{aligned}
$$
Indeed $GJG^{-1}=t^{-1/2}J$ gives
$$
 GL_t(X)G=\frac2{1+t^3}\left[
 \tfrac12\{J^*J,Y\}+\tfrac{t^3}2\{JJ^*,Y\}
                             -tJ^*YJ-t^2JYJ^*\right].
$$
Multiply by $Y^2$, take $9/8$ times the trace and use cyclicity;
$\gamma_t=9/[4(1+t^3)]$ gives $T_XE_t$. Scaling the logarithm proves
the entropy identity. Therefore $\mathcal D(X)>T_X/50$ on the cone,
and $\mathcal D(X)>T_X/100$ on the neighborhood of Corollary 377.1.
Every faithful $\sigma$ there yields the positive invertible observable
$X=D^{-1/6}\sigma^{1/3}D^{-1/6}$ and all its positive scalar multiples.
The zero observable has deficit zero.

## 378. An additional complex fixture, attribution and exact scope

**Proposition 378.1 (Distinct spectrum with an interior spectral row).**
Take spectrum $(1,8,343)/352$ and Fourier frame
$U_{jk}=\omega^{jk}/\sqrt3$, $\omega=e^{2\pi i/3}$, with occupation
rows $(u_1,u_2,g)$. Then
$\rho_*=0\oplus U\operatorname{diag}(1,8,343)U^*/352$ is an
admissible complex density in (373.2), at $s=1/2,h=7/2$, and
$x=(1/3,1/3,1/3)$ is strictly interior. Its inverse observable in
(377.2) has positive original deficit; its faithful mixtures above
give positive invertible examples as well.

This spectrum is outside §367's $h\in[49/25,51/25]$ strip and has no
repetition. Its smallest gap is $7/352>1/1000$, whereas IV §229's
common margin satisfies $m\le\gamma_c/2<1/1000$.
For every spectral pair, the IV §230.2 sufficient modulus already
contains a term at least
$(A_w+B_w+A_c+B_c)2^{2/3}(7/352)^{1/3}>3/20$.
Thus that test fails. The face test of IV §230.1 also fails:
its $K\ge H_w+H_c>1$ and $\sqrt{2x_k}=\sqrt{2/3}>1/2$.
The hot sector $\beta_w+\beta_c\le4/5$ and equal-temperature theorem
do not apply, since $15\log2\ge10$ and $\beta_w\ne\beta_c$.
The vacuum kernel also excludes the preceding faithful four-root boxes.
This establishes an extension beyond these specific preceding criteria;
no disjointness from every earlier sufficient sector is claimed.

## 379. The spectral purity contribution

**Theorem 379.1 (Expanded spectral cone).** Under the physical assumptions
of Theorem 373.1, every density on the same three-dimensional subspace
with $\lambda_2\ge(6859/216)\lambda_1$ satisfies $\Delta(\rho)>1/50$.
The explicit full-density neighborhood and homogeneous deficit in §377
hold with the same margins for this enlarged cone.

Proof. The root domain is now $0\le s\le1$ and $h\ge19/6$ when
$\lambda_1>0$. Jensen's inequality for $-\log$ with weights $\lambda_i$
gives $S(\rho)\ge-\log\sum_i\lambda_i^2\ge1-\sum_i\lambda_i^2$.
The atanh series gives
$$
 \log2\le\frac23+\frac2{81}+\frac{2}{5\cdot3^5}\frac98<\frac{25}{36}.
$$
Set $a_*=(36/25)(255/1456)$. In (375.1), the lower envelope for $C$
keeps its scalar reserve and gains $a_*(T^2-\sum_i m_i^2)/T$.
Using $F_h,B_h,D_i,S$ of (376.1), multiply the improved lower matrix
by the positive scalar $T$. Its trace and determinant at $S=1$ are
$$
\begin{aligned}
 F_+&=TF_h+a_*(T^2-\sum_i m_i^2)S^2,& B_+&=TB_h,\\
 P_{+,\rm tr}&=2F_++B_+,&
 P_{+,\rm det}&=F_+^2+F_+B_++T^2S\sum_i x_iD_jD_k .
\end{aligned}
$$
Here the two indices $j,k$ complement $i$ in each summand.
Substitute $h=19/6+t$, retaining all powers of $t$. In the same simplex
basis and with Bernstein degree 12 in $s$, formula (376.2) with 12
in place of 6 gives the following exact rational minima.

| Polynomial | Simplex degree | Degree in $t$ | Coefficient count | Minimum |
| --- | ---: | ---: | ---: | ---: |
| Trace | 2 | 6 | 546 | $15583083/59652320$ |
| Determinant | 4 | 12 | 2535 | $15583083/596523200$ |

The computation ranges over every simplex triple, every $t$ power
through the indicated degree, and every $b=0,\dots,12$. Expanding each
Bernstein basis term into powers of $s$ reconstructs both shifted
polynomials exactly. In each polynomial the $t^0$ terms alone are
strictly positive on the closed simplex and $[0,1]$. Thus the shifted
Hermitian matrix is positive definite. Its separate scalar reserve
$\epsilon_0T$ gives the strict margin, including at rank one by the
approximation of §376. The same uniform modulus (377.1) proves the
claimed full-density extension. A complex fixture on the expanded
boundary uses spectrum $(27,216,6859)/7102$ and the Fourier frame of §378.

The two Gibbs fields and the full entropy are those of the original
physical functional (373.1). This cone is a sufficient domain at the
specified unequal temperatures. [Wu, arXiv:2610.33686v1, Conjecture 3.14 and (3.54)–(3.55)](https://arxiv.org/abs/2610.33686v1)

## 追加锚（本行以下为增补区）

## 380. Zero relative temperature ratio: the actual tail of a fixed slow prefix

Wu's proved one-qubit inequality is Theorem 3.1/(3.4) of
[arXiv:2610.33686v1](https://arxiv.org/abs/2610.33686v1); the general problem
is Wu's Remark 3.15/(3.54)–(3.55).
Retain exactly (338.1)–(338.2), ordinary trace and unhalved energy.
There are $k\ge1$ initial slow sites, followed by exactly one cap qubit,
and no warm modes; $k$ is fixed. All exchange signs are arbitrary.
Write $e=|0\rangle\langle1|$, $Z=\operatorname{diag}(1,-1)$ and
$J_i=(\prod_{j<i:\varepsilon_{ji}=-1}Z_j)e_i$, $Q_i=J_iJ_i^*$.
Set $S=\{1,\ldots,k\}$, $F=\{k+1\}$ and

$$
\begin{gathered}
t_i\longrightarrow\infty,\quad T=\max_{i\in S}t_i=o(\beta),\quad t_F=\beta,
\quad\tau=\min_{i\in S}t_i,\quad A=e^{-\tau},\quad q_i=e^{-t_i},\\
D_S=\bigotimes_{i\in S}d_{t_i},\quad G=\sqrt{D_S},\quad
\theta=1/p,\quad c_p=[2\theta(1-\theta)]^{-1},\\
g=\frac{(1-e^{-\theta\beta})(1-e^{-(1-\theta)\beta})}{1-e^{-\beta}},
\quad\alpha=c_pg/\beta,\quad a=e^{-\theta\beta}+e^{-(1-\theta)\beta}.
\end{gathered}
\tag{380.1}
$$

**Theorem 380.1 (one-cap zero-ratio prefix tail).** Let $p$ range over
any fixed compact $I\Subset(1,\infty)$. For every complex density
$\rho\ge0$ of any rank with $\Delta(\rho)\le0$, let $\rho_H$ be its
largest spectral component and $\rho_L=\rho-\rho_H$. Eventually that
component is simple. There is a unit cap vector $\phi_\beta$ such that,
with $|b_i\rangle$ the prefix word having its only empty bit at $i$,

$$
\begin{gathered}
\left\|\rho_L-\sum_{i\in S}q_i
 |b_i,\phi_\beta\rangle\langle b_i,\phi_\beta|\right\|_1=o(A),
\qquad\ell:=\operatorname{Tr}\rho_L=\sum_iq_i+o(A),\\
w_i:=\operatorname{Tr}\rho Q_i=q_i+o(A),\qquad
S(\rho)=\tau\sum_iq_i+o(\tau A),\qquad
\operatorname{Tr}(\rho_HQ_i)=o(A)\quad(i\in S).
\end{gathered}
\tag{380.2}
$$

Equivalently the model tail is $\sum_iq_i|J_i\xi_\beta\rangle
\langle J_i\xi_\beta|+o_1(A)$, where $\xi_\beta$ is a unit top
spectral vector of the actual state. Assertions are uniform sequentially
over the stated schedules, signs, ranks and compact exponents. No
condition is imposed on $\beta A$ or on the relative slow rates.

**Proof: uniform signed projection.** Put
$\mathcal L_iX=XJ_i-\sqrt{q_i}J_iX$. For every Hermitian $X$ on
prefix tensor an arbitrary finite auxiliary space, its Hilbert–Schmidt
projection is $PX=G\otimes V$, where
$V=\operatorname{Tr}_S[(G\otimes I)X]$, and

$$
\|X-PX\|_2^2\le C_k\sum_{i\in S}\|\mathcal L_iX\|_2^2,
\qquad 0\le q_i\le1.
\tag{380.3}
$$

Here $C_k$ is independent of temperatures, signs and auxiliary dimension.
For one site write $X=\begin{pmatrix}U&W\\W^*&V_0\end{pmatrix}$,
$s=\sqrt q$, $g_q=\operatorname{diag}(s,1)/\sqrt{1+q}$. Directly,

$$
\|\mathcal LX\|_2^2=\|U-sV_0\|_2^2+(1+q)\|W\|_2^2,
\quad \|X-PX\|_2^2=\frac{\|U-sV_0\|_2^2}{1+q}+2\|W\|_2^2.
$$

Thus $C_1=2$ works. For the induction first project onto
$g_{q_1}\otimes V_1$, with error $r_1\le\sqrt2\|\mathcal L_1X\|_2$.
For $i>1$ write $J_i=Z_1^{\eta_i}\otimes J_i'$. Since $g_{q_1}$
commutes with $Z_1$, its projected gradient has norm exactly
$\|V_1J_i'-\sqrt{q_i}J_i'V_1\|_2$, bounded by
$\|\mathcal L_iX\|_2+2r_1$. Orthogonality and induction prove
(380.3), for example with $C_k=2+16kC_{k-1}$. Successive projections
are precisely $P$. If $X\ge0$, weighted partial trace gives $V\ge0$.

For real $0<r<1$ and $x,y\ge0$, integral Cauchy–Schwarz gives

$$
(x^r-y^r)(x^{1-r}-y^{1-r})\ge4r(1-r)(\sqrt x-\sqrt y)^2.
$$

Indeed for $x>y>0$ apply it to $t^{(r-1)/2}$ and $t^{-r/2}$ on
$[y,x]$; symmetry and limits cover equality and zero endpoints.
In an eigenbasis of $\rho$, the exact energy (338.2) is
$c_p/(1+q_i)$ times the sum of the left side with
$x=\lambda_u$, $y=q_i\lambda_v$, weighted by $|(J_i)_{uv}|^2$.
Consequently, with $X=\sqrt\rho$ and $E_S=\sum_{i\in S}E_i$,

$$
E_i\ge\frac2{1+q_i}\|XJ_i-\sqrt{q_i}J_iX\|_2^2\ge0,
\qquad h:=\|X-G\otimes V\|_2^2\le C_kE_S.
\tag{380.4}
$$

This is an exact square-root intertwining estimate, valid at singular
rank, rather than a linearized or unsigned commutator replacement.

**A weak entropy comparison with controlled constants.** For densities
$R$ and $D>0$, put $M=1/\lambda_{\min}(D)$. The scalar function
$f(x)=x\log x-x+1$ satisfies, for $0\le x\le M$,

$$
f(x)\le4(1+\log M)(\sqrt x-1)^2.
\tag{380.5}
$$

On $[0,1]$, $\log x\le x-1$ gives $f(x)\le(x-1)^2$, whose ratio
to $(\sqrt x-1)^2$ is at most four. On $[1,4]$ put $y=\sqrt x$:
$[f(y^2)]'=4y\log y\le8(y-1)$, and integrate from one. For $x\ge4$,
$(\sqrt x-1)^2\ge x/4$ and $f(x)\le x\log x$. Continuity covers zero.

For eigenpairs $(\lambda_u,u)$ of $R$ and $(\mu_v,v)$ of $D$, the
Nussbaum–Szkoła overlap laws are $P_{uv}=\lambda_u|\langle u,v\rangle|^2$
and $Q_{uv}=\mu_v|\langle u,v\rangle|^2$. Omit common zero cells.
Then $P/Q=\lambda_u/\mu_v\le M$, and direct summation gives

$$
D(R\Vert D)=\sum Qf(P/Q),\qquad
\sum(\sqrt P-\sqrt Q)^2=\|\sqrt R-\sqrt D\|_2^2.
$$

Apply this to $R=\rho_S$, $D=D_S$. Its scalar projection coefficient
$s=\operatorname{Tr}(G\sqrt{\rho_S})$ lies in $[0,1]$. By (380.3)–(380.4),
$2(1-s)\le2(1-s^2)\le2C_kE_S(\rho_S)$. Hence

$$
D_s:=D(\rho_S\Vert D_S)\le L_SE_S(\rho_S),\qquad
L_S=8C_k\left[1+\sum_i(t_i+\log(1+q_i))\right]=O_k(1+T).
\tag{380.6}
$$

The reference is faithful at each finite temperature; no lower spectral
bound on $\rho_S$ is assumed. Constants are valid for faithful and
singular states alike. A singular reference would require support
restriction and its smallest positive eigenvalue; none is used here.

**Marginal contraction and initial budgets.** Let $\sigma=\rho_F$ and
$\mathcal I=S(\rho_S)+S(\sigma)-S(\rho)$. Pauli twirling the whole
prefix changes its factor in $J_F$ only by a sign. Lieb concavity of
each mixed trace therefore gives $E_F(\rho)\ge E_F^{(1)}(\sigma)$,
exactly as (343.3). Twirling the cap likewise gives
$E_S(\rho)\ge E_S(\rho_S)$, since every prefix jump is trivial on it.
The proved one-qubit Wu v1 Theorem 3.1/(3.4) inequality, extended by continuity to all ranks,
gives $\Delta_F(\sigma):=E_F^{(1)}(\sigma)-\alpha D(\sigma\Vert d_\beta)\ge0$.
The exact chain rule (343.1), now split once more, yields

$$
0\ge\Delta\ge\Delta_F+E_S-\alpha D_s-\alpha\mathcal I.
\tag{380.7}
$$

Since $\alpha L_S=o(1)$, (380.6) implies
$E_S-\alpha D_s\ge(1-\alpha L_S)E_S\ge0$ eventually. In particular
$0\le\Delta_F\le\alpha\mathcal I$; this absorbs only the marginal
relative entropy, not the unproved conditional LSI remainder of §343.

For clarity the required initial occupation estimate does not use an
entropy inversion. In (339.1) there is no warm block and $H=-S(\rho)$.
For each slow site $1-t_i/\beta\ge1/2$ eventually, so Young absorption
as in (339.2) gives $R_i\ge c w_i-Cq_i$. The single cap term is
$O(a)$ by (339.3), and $\alpha S(\rho)\ge0$. Thus $w_i=O(A)$.
Subadditivity and dephasing give $S(\rho_S)\le\sum_i h_2(w_i)=O(\tau A)$,
so $\mathcal I\le2S(\rho_S)=O(\tau A)$ by Araki–Lieb. Also
$D_s\le\sum_i t_iw_i+\sum_i\log(1+q_i)=O(TA)$. Equation (380.7) gives
$E_S\le\alpha(D_s+\mathcal I)=o(A)$, and hence $h=o(A)$.
The cap formula itself, uniformly over all cap states, reads

$$
\Delta_F(\sigma)=\alpha S(\sigma)+O_I(a),\qquad
S(\sigma)\le\mathcal I+O_I(\beta a)=O(\tau A).
\tag{380.8}
$$

Here $\beta a=o(\tau A)$ because $T=o(\beta)$ and exponents are compact
interior. First $S(\sigma)\ge-\log\lambda_{\max}(\sigma)$ gives its
smaller eigenvalue $\ell_F\to0$. Then $S(\sigma)\ge h_2(\ell_F)$ and
$h_2(LA)\sim L\tau A$ give $\ell_F=O(A)$ for a sufficiently large
fixed $L$. This supplies the entropy inversion missing from (339.5)
when its positive lower ratio is removed.

**Conditional entropy cancellation.** Write $X=G\otimes V+R$.
Projection orthogonality and partial-trace cyclicity give exactly

$$
\sigma=V^2+\operatorname{Tr}_S R^2,\qquad
\|\sigma-V^2\|_1=\operatorname{Tr}R^2=h=o(A).
\tag{380.9}
$$

All cross terms vanish since $\operatorname{Tr}_S[(G\otimes I)R]=0$.
The root model $Y=G\otimes V$ has one eigenvalue tending to one and
all others $O(\sqrt A)$, since $\ell_F=O(A)$. Weyl's inequality and
$\|X-Y\|_2=o(\sqrt A)$ show that corresponding small squared
eigenvalues differ by $o(A)$. With $m=\sum_iq_i$, the low mass of
$D_S$ is $m+O_k(A^2)$; (380.9) therefore gives
$\ell=m+\ell_F+o(A)$. All low eigenvalues are $O(A)$, whence

$$
S(\rho)=\tau\ell+O_k(A),\qquad S(\sigma)=\tau\ell_F+O(A).
\tag{380.10}
$$

Indeed $-Ax\log(Ax)=\tau Ax-Ax\log x$ with $x\log x$ bounded on
$[0,C]$; the high entropy is $O(A)$. Furthermore
$\|Q_iY\|_2^2=q_i\operatorname{Tr}V^2/(1+q_i)$ and
$\|Q_i(X-Y)\|_2=o(\sqrt A)$ give $w_i=q_i+o(A)$.
The binary Gibbs variational bound $h_2(w)\le\tau w+\log(1+A)$ now
implies $S(\rho_S)\le\tau m+o(\tau A)$, without comparing $T$ to $\tau$.
Substitution into $\mathcal I$ using (380.10) cancels both leading
masses and yields $0\le\mathcal I=o(\tau A)$. Returning to (380.8)
and repeating the binary inversion gives $\ell_F=o(A)$.

**The actual spectral cut.** Both positive roots $X,Y$ now have one
high eigenvalue tending to one, separated by a fixed gap from their
$O(\sqrt A)$ spectra. The function equal to $x$ on the low spectral
neighborhood and zero on the high one has a fixed-contour resolvent
representation. The resolvent identity gives
$\|X_{\rm low}-Y_{\rm low}\|_2\le C\|X-Y\|_2=o(\sqrt A)$.
Since both low roots have Hilbert–Schmidt norm $O(\sqrt A)$, squaring
costs $o(A)$ in trace norm. The low matrix of $D_S$ is
$\sum_iq_i|b_i\rangle\langle b_i|+O_1(A^2)$; the low matrix of $V^2$
has trace $o(A)$ by (380.9). Choosing its top unit vector $\phi_\beta$
proves the tail formula. The same fixed-gap spectral projection estimate
puts the actual top vector within $o(\sqrt A)$, up to phase, of
$|1\cdots1,\phi_\beta\rangle$. This proves the high-occupation assertion
and the literal-jump formulation: each prefix sign string is just a
phase on that occupied prefix. Equations (380.10) finish (380.2). $\square$

Provenance and scope: independently audited against read-only Theory
`f31e3ba13fba399785bd2e1133aaa88805ed43ab`, especially §§301,303,338–339,343,358,
and main `b67090f0c5a79c78b06f35b87160321fd1c22337` (main's cold-log Hessian was checked for library comparison).
The supplied `wu-zero-ratio-two-site-proof-brief.txt`, especially its
MULTISLOW PREFIX argument, supplies the proposed extension; the separate
`wu-zero-ratio-slow-tail-research.txt` supplies complementary two-site
slope and finite-sign evidence. No new numerical evidence is presumed.
The overlap representation is standard Nussbaum–Szkoła mathematics;
(380.5)–(380.6) are a weak comparison, not a sharp conditional constant.
The fixed-temperature gap of §301 and entropy-gradient cancellation of
§303 are antecedents; (380.3) supplies the needed temperature-uniform gap.
§338 assumes a positive lower ratio; §358 concerns its specified labelled
class. Neither directly proves this zero-ratio arbitrary-rank conclusion.
The arXiv submission history lists v1, and the v1 HTML contains both equation anchors.
There is one cap qubit, no warm factor, and no unrestricted Wu claim,
fast-scale peeling estimate (343.5), Lean certificate or official acceptance.
Only this append artifact was written; no repository writes, worktrees,
builds, network calls or nested workers were used, and no temporary tree remains.

## 追加锚（本行以下为增补区）
