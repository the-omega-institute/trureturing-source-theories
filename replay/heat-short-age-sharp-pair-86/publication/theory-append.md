
## 86. Fixed-packet short-age exponents and randomized heat-setting tradeoffs

This append follows §85 at immutable Theory revision `6d31b66ebf679de0fd73befed7cbe80d45ced0eb`, continuation-II blob `a609227f93e92d08b41221846c724501b82f7ed8`, SHA-256 `191c3554b17c39075b98cc987676e288fc13c98aed464b0ae6f20525acdd0e76`. Its manuscript is byte-identical to the audits' pin `39dd831c3a0b1db8eb3c8801ab9e869103029c79`. All preceding bytes, numbering, authorship and The Omega Institute / CC-BY-4.0 attribution remain intact.

The [sharp-pair proof](../../../replay/heat-short-age-sharp-pair-86/supplied/sharp-pair-proof.txt) and [APPROVE audit](../../../replay/heat-short-age-sharp-pair-86/supplied/sharp-pair-audit.txt), and the [randomized proof](../../../replay/heat-short-age-sharp-pair-86/supplied/randomized-proof.txt), [scoped audit](../../../replay/heat-short-age-sharp-pair-86/supplied/randomized-audit.txt) and [inversion correction](../../../replay/heat-short-age-sharp-pair-86/supplied/inversion-correction.txt), are preserved verbatim in the [manifest](../../../replay/heat-short-age-sharp-pair-86/manifest.json). The randomized audit accepts its information inequalities, cofinal accuracy specialization, causal theorem and exact-probability proposition; its R1 qualification is imposed explicitly below. The physical distance sharpening is supplied by the separate sharp-pair proof and audit. This rendering adds no independent review seat or literature-priority claim.

### 86.1. The fixed packet and its physical separation

Keep the full Definition 84.1 graph: two unit ring arcs between $v_0,v_1$, the clean length-$\sqrt2$ pendant $p_0$ at $v_0$, and the unit pendant $p_1$ at $v_1$. Both leaves are Dirichlet; both junctions are continuous Kirchhoff, with all conductivity, density and derivative coefficients one. The potentials on the two arcs and $p_0$ are zero. Only the potential on $p_1$, in coordinate $y$ from $v_1$, varies in

$$
\mathcal C=\{U\in C([0,1]):\tfrac12\leq U\leq\tfrac32,\ U=1\text{ off }K,\ [U]_\gamma\leq M\},
\quad K=[\tfrac14,\tfrac34],\quad 0<\gamma\leq1,\ M>0.
\tag{86.1}
$$

Here $[U]_\gamma=\sup_{x\ne y}|U(x)-U(y)|/|x-y|^\gamma$ is global on $[0,1]$. Use exactly the common form $h_U$ and operator $A_U$ of (84.2), including continuity and zero leaf values in the form domain, and the original packet on $e_0$, oriented from $v_0$ to $v_1$:

$$
f(x)=\sqrt{30}\,w^{-5/2}(x-\tfrac14)(\tfrac38-x)\mathbf1_I(x),
\quad I=[\tfrac14,\tfrac38],\quad w=\tfrac18,
\quad g=(3+\sqrt2)^{-2},\quad A_0=\tfrac1{1280}.
\tag{86.2}
$$

It is zero on the other edges. Every shot is the original fresh Bernoulli observation with parameter $p_U(t)=\langle f,e^{-tA_U}f\rangle$, $0\leq t\leq A$. Fix $0<\alpha<1/2$ and retain precisely the uniform reconstruction risk (84.5). Write $N_{\rm exp}^f,N_{\rm cap}^f$ for Definition 84.1's whole-class budgets in $\mathcal F_f$. All new bounds here concern this fixed packet.

**Lemma 86.1 (Physical distance, heat contrast and variance).** The packet has $\|f\|_2=1$, $h_U(f,f)=640$ for every $U\in\mathcal C$, and $\operatorname{dist}(I,K)=d=7/8$. If $U-V$ is supported in a closed $J\subset K$ and $d_J=\operatorname{dist}(I,J)$, then

$$
|p_U(t)-p_V(t)|\leq\|U-V\|_\infty t e^{-d_J^2/t}\quad(t>0),
\qquad p_U(t)(1-p_U(t))\geq gt/4\quad(0<t\leq A_0).
\tag{86.3}
$$

Proof. Polynomial integration gives $\|f\|_2^2=1$ and $\int|f'|^2=10/w^2=640$; the potential term vanishes on its support. The two possible simple ring routes from $x\in I$ to $y\in p_1$ have lengths $1-x+y$ and $x+1+y$. The first is shorter by $2x>0$; pendant excursions cannot shorten either route. Minimizing gives $1-3/8+1/4=7/8$.

For the actual graph, the continuous edgewise 1-Lipschitz weight $\rho=\min\{d_J,\operatorname{dist}(\cdot,I)\}$ preserves the common form domain under exponential multiplication. Nonnegative potentials give the conjugated real-form lower bound $-\xi^2\|z\|^2$. The Davies–Gaffney argument of (84.32) thus gives $\|\mathbf1_J e^{-sA_U}\mathbf1_I\|\leq e^{-d_J^2/(4s)}$. No Kirchhoff operator-domain preservation is needed. Apply this to both heat factors in bounded-perturbation Duhamel and use $1/s+1/(t-s)\geq4/t$ to obtain (86.3).

The spectral floor $A_U\geq gI$ and the form-energy identity give $p_U(t)\leq e^{-gt}$ and $1-p_U(t)\leq640t$. For $0<t\leq A_0$, $p_U(t)\geq1/2$ and $1-p_U(t)\geq1-e^{-gt}\geq gt/2$, proving the variance bound. At age zero all worlds return the same deterministic bit. The distance $7/8$ uses $I$; it does not replace the whole-arc distance $1/4$ for arbitrary packets in Proposition 84.6. $\square$

### 86.2. A fixed far tent and the exact binary exponent

**Theorem 86.2 (Known-pair expected and cap exponent).** Fix $0<\varepsilon\leq1/4$ sufficiently small that

$$
w_\varepsilon=2(2\varepsilon/M)^{1/\gamma}<\tfrac12,
\quad a_\varepsilon=\tfrac34-w_\varepsilon,\quad
\psi(y)=\max\{1-(2/w_\varepsilon)|y-(a_\varepsilon+3/4)/2|,0\},
\quad U_\pm=1\pm2\varepsilon\psi,
\quad d_\varepsilon=\tfrac58+a_\varepsilon=\tfrac{11}8-w_\varepsilon.
\tag{86.4}
$$

Only $p_1$ has these potentials. Both belong to the full $\mathcal C$, have sup-norm separation $4\varepsilon$, and are fixed before any policy, private seed or age cap. Put $\Delta(t)=p_-(t)-p_+(t)$. Then

$$
\lim_{t\downarrow0}t\log\Delta(t)=-d_\varepsilon^2.
\tag{86.5}
$$

For the known two-element experiment, let $N_{\rm exp,pair}^f(A)$ be the infimum of $\max_\pm\mathbb E_\pm N$ over private causal age/stopping policies using $f$, ages in $[0,A]$, and decisions with each conditional error at most $\alpha$. Define $N_{\rm cap,pair}^f(A)$ by a uniform almost-sure shot cap. With the pair held fixed as $A\downarrow0$,

$$
\lim_{A\downarrow0}A\log N_{\rm exp,pair}^f(A)
=\lim_{A\downarrow0}A\log N_{\rm cap,pair}^f(A)=2d_\varepsilon^2.
\tag{86.6}
$$

Proof. The zero-extended tent obeys $|\psi(x)-\psi(y)|\leq\min\{1,(2/w_\varepsilon)|x-y|\}\leq(2/w_\varepsilon)^\gamma|x-y|^\gamma$. Thus $[U_\pm]_\gamma\leq M$, and their range, support and continuity satisfy (86.1). Their actual support separation is $d_\varepsilon$ in (86.4), greater than the uniform distance to all of $K$.

Positivity and Duhamel give the exact identity

$$
\Delta(t)=4\varepsilon\int_0^t\int_{p_1}\psi(y)
[e^{-sA_-}f](y)[e^{-(t-s)A_+}f](y)\,dy\,ds,
\qquad 0\leq\Delta(t)\leq4\varepsilon t e^{-d_\varepsilon^2/t}.
\tag{86.7}
$$

For a reverse logarithmic bound, cut each of the three arms incident to $v_1$ at length $L=7/8$ and impose Dirichlet killing there, retaining Kirchhoff at the centre. This is an embedded physical star inside the unchanged graph. The original nonnegative heat kernel dominates this killed kernel by the parabolic comparison principle (equivalently, killing the original diffusion at first hit of a cut). The restricted potential is between zero and $3/2$, so its killed kernel dominates $e^{-3t/2}$ times the zero-potential killed kernel.

For distinct arms with radial coordinates $r,s\in(0,L)$, decomposition into constant arm vectors and their orthogonal complement gives the zero-potential kernel $k_{\rm off}=(K_{ND}-K_{DD})/3$. With $G_t(z)=(4\pi t)^{-1/2}e^{-z^2/(4t)}$, the reflection formulae are

$$
\begin{aligned}
K_{ND}&=\sum_{m\in\mathbb Z}(-1)^m[G_t(r-s+2mL)+G_t(r+s+2mL)],\\
K_{DD}&=\sum_{m\in\mathbb Z}[G_t(r-s+2mL)-G_t(r+s+2mL)],\\
k_{\rm off}&=\tfrac23\left[\sum_{m\ {\rm even}}G_t(r+s+2mL)-\sum_{m\ {\rm odd}}G_t(r-s+2mL)\right].
\end{aligned}
\tag{86.8}
$$

Both parity sums run over all integers of that parity. The Gaussian series converge absolutely and locally uniformly with the required derivatives; reflection verifies both end conditions and the initial delta limit. The leading positive image is $(2/3)G_t(r+s)$. The shortest negative image has length $2L-|r-s|$, exceeding $r+s$ by $2(L-\max\{r,s\})$. On compact subsets of $(0,L)^2$ this margin is positive uniformly. The two negative image tails have step $4L$, so their ratio to the leading Gaussian tends uniformly to zero. Consequently $k_{\rm off}\geq G_t(r+s)/3$ there for sufficiently small $t$.

Fix $\nu>0$, $0<\eta<1/2$. Choose compact nondegenerate intervals $X\subset(1/4,3/8)$ near $3/8$ and $Y\subset(a_\varepsilon,3/4)$ near $a_\varepsilon$, with $1-x+y\leq d_\varepsilon+\nu$ on $X\times Y$. Their $f$ and $\psi$ integrals are positive, and the radial coordinates $r=1-x$, $s=y$ lie strictly below $L$. Restrict (86.7) to these intervals and $s/t\in[1/2-\eta,1/2+\eta]$. Each heat factor has the lower bound just obtained. The Gaussian prefactors are comparable to $t^{-1}$ in their product and the time interval has length $2\eta t$. Since $(1/s+1/(t-s))/4\leq[(1-4\eta^2)t]^{-1}$ there,

$$
\Delta(t)\geq C_{\nu,\eta,\varepsilon}
\exp\!\left[-\frac{(d_\varepsilon+\nu)^2}{(1-4\eta^2)t}\right]
\quad\text{for sufficiently small }t,
\qquad C_{\nu,\eta,\varepsilon}>0.
\tag{86.9}
$$

Take $t\downarrow0$ first and then $\nu,\eta\downarrow0$ to prove (86.5). The endpoint zeros of $f,\psi$ cause no change in this logarithmic argument; no polynomial prefactor or uniform joint $(\varepsilon,t)$ asymptotic is asserted.

Let $\kappa_\alpha=(1-2\alpha)\log((1-\alpha)/\alpha)>0$. By (86.3) and (86.7), one active reply at $0<t\leq A_0$ has conditional divergence

$$
\operatorname{KL}(\operatorname{Ber}(p_-(t))\Vert\operatorname{Ber}(p_+(t)))
\leq\frac{64\varepsilon^2}{g}\,t e^{-2d_\varepsilon^2/t}.
\tag{86.10}
$$

Include the source-independent private seed in the stopped transcript. At every common history the age, coin and stop kernels are identical under both labels and contribute zero conditional KL. Apply the chain rule to padded finite prefixes and then increase the prefix length. When both expected counts are finite, stopping is almost surely finite; entropy convergence along the increasing transcript sigma-fields and monotone convergence of nonnegative exposure sums give

$$
\kappa_\alpha\leq\operatorname{KL}(P_-^{\rm tr}\Vert P_+^{\rm tr})
\leq\frac{64\varepsilon^2}{g}\mathbb E_-\sum_{j\leq N}t_j e^{-2d_\varepsilon^2/t_j}.
\tag{86.11}
$$

The summand at zero is defined to be zero. The first inequality follows by data processing to the terminal decision, whose two errors are at most $\alpha$. Because $t e^{-2d_\varepsilon^2/t}$ increases, for $0<A\leq A_0$ the worst expected count is at least $g\kappa_\alpha e^{2d_\varepsilon^2/A}/(64\varepsilon^2 A)$. Infinite worst expectation makes this count lower bound automatic. This is a direct expected-cost argument.

For the upper bound use only age $A$. The spectral form identity gives $1-p_\pm(t)=640t+o(t)$ and exactly $1-p_\pm(t)\leq640t$. With $H^2=\sum_{b=0,1}(\sqrt{P_-(b)}-\sqrt{P_+(b)})^2$, the complementary outcome alone gives $H^2\geq\Delta(A)^2/(2560A)$. A threshold-one likelihood-ratio test on $N$ independent shots has each error at most the product affinity $(1-H^2/2)^N\leq e^{-NH^2/2}$, since on each error region its probability is bounded by the geometric mean of the likelihoods. Hence $N=\lceil(2/H^2)\log(1/\alpha)\rceil$ suffices. Equation (86.5), the expected lower and $N_{\rm exp,pair}^f\leq N_{\rm cap,pair}^f$ prove (86.6). Ages $A(1-A)$ give the same limit if strict interior ages are required. $\square$

**Corollary 86.3 (Whole-class causal lower only).** For each fixed $\varepsilon$ satisfying (86.4), every uniformly accurate reconstruction policy with this packet, arbitrary private causal ages in $[0,A]$ and stopping obeys, for $0<A\leq A_0$,

$$
\sup_{U\in\mathcal C}\mathbb E_U N\geq
\frac{g\kappa_\alpha}{64\varepsilon^2 A}e^{2d_\varepsilon^2/A},
\qquad
\liminf_{A\downarrow0}A\log N_{\rm exp}^f(\varepsilon,A)\geq2d_\varepsilon^2,
\qquad
\liminf_{\varepsilon\downarrow0}\liminf_{A\downarrow0}A\log N_{\rm exp}^f(\varepsilon,A)\geq\frac{121}{32}.
\tag{86.12}
$$

All three bounds hold also for hard-cap budgets. If the worst expected count is finite, the actual pair $U_\pm$ also obeys the weighted exposure lower (86.11).

Proof. Their $4\varepsilon$ separation makes the two closed $\varepsilon$-balls disjoint. Nearest-pair classification of a uniformly accurate estimate has both errors at most $\alpha$, so apply Theorem 86.2's causal lower. Take the inner limit with the pair fixed and then use $w_\varepsilon\to0$ and $2(11/8)^2=121/32$. These are necessary whole-class bounds; the matching binary upper is only for two known alternatives. No full-class equality, joint $\varepsilon(A)$ limit or arbitrary-packet exponent follows. $\square$

### 86.3. Randomized nonadaptive distinct ages and finite shots

**Theorem 86.4 (Pre-seed packing tradeoff).** A seed $S$, independent of $U$, fixes a finite list of distinct positive ages $t_i(S)\leq A$, positive integer counts $m_i(S)$, their shot order and estimator coins before observing any replies. Allow any measurable seed distribution, including uncountable support; empty lists are allowed. Combine repeated ages and omit age zero. Put $D_S=\#\{t_i(S)\}$, $N_S=\sum_i m_i(S)$ and assume $\overline D=\mathbb E D_S$, $\overline N=\mathbb E N_S$ finite. Let $0<A\leq A_0$, $n\geq1$ integer, and

$$
b=\min\{\tfrac12,M/8\},\quad a_n=bn^{-\gamma},\quad
F_n=((1-\alpha)n-1)\log2,\quad d=\tfrac78,\quad
\lambda_n=\frac{2a_n}{\sqrt g}\sqrt A\,e^{-d^2/A}.
\tag{86.13}
$$

If $\varepsilon<a_n$ and the design reconstructs the entire $\mathcal C$ with risk at most $\alpha$, then

$$
F_n\leq\lambda_n^2\overline N,\qquad
F_n\leq\overline D\log(1+\lambda_n\sqrt{\overline N/\overline D}).
\tag{86.14}
$$

The second right side is zero when $\overline D=0$, which is impossible if $F_n>0$. For $\overline D>0$ and **only when $F_n\geq0$** (in particular for every $n\geq2$), squaring the inverted inequality is valid and yields

$$
\overline N\geq\frac{g}{4a_n^2A}e^{2(7/8)^2/A}
\max\left\{F_n,\ \overline D\,[e^{F_n/\overline D}-1]^2\right\}.
\tag{86.15}
$$

Alternatively replace $F_n$ by $F_n^+=\max\{F_n,0\}$ in both terms of (86.15) for an all-$n$ statement. Finite deterministic caps can replace either or both means in (86.14)–(86.15). This is a necessary finite-shot tradeoff, without an optimality assertion or a causal distinct-age conclusion.

Proof. On the actual pendant take

$$
c_j=\tfrac14+\frac{j-1/2}{2n},\quad
\psi_{j,n}(y)=\max\{1-8n|y-c_j|,0\},\quad
U_\theta=1+a_n\sum_{j=1}^n\theta_j\psi_{j,n},\qquad \theta\in\{-1,1\}^n.
\tag{86.16}
$$

These are disjoint tents in the central halves of the $n$ cells of $K$. Every signed sum $h$ has $\|h\|_\infty\leq1$, global Lipschitz constant $8n$, and $|h(x)-h(y)|\leq\min\{8n|x-y|,2\}\leq(8n|x-y|)^\gamma2^{1-\gamma}$. Therefore $[U_\theta]_\gamma\leq b8^\gamma2^{1-\gamma}\leq8b\leq M$, and all pointwise and support conditions in the full class hold, including $\gamma=1$. Distinct vertices have sup distance $2a_n$. Fix this physical packing and its uniform prior $\Theta$ before drawing $S$; no adversary depends on the seed.

Let $U_*=1$ on $p_1$ and zero on the other edges. Lemma 86.1 gives $|p_\theta(t)-p_*(t)|\leq a_n t e^{-d^2/t}$ with the sharpened physical $d=7/8$. The nearest tent support is actually another $1/(8n)$ away, but this uniform $d$ requires no change to the packing. The interval

$$
J_t=[p_*(t)-a_nt e^{-d^2/t},p_*(t)+a_nt e^{-d^2/t}]
\cap[1/2,e^{-gt}]
\tag{86.17}
$$

contains all its probabilities and $p_*(t)$, is compact inside $(0,1)$, has length at most $2a_nt e^{-d^2/t}$, and every parameter in it has variance at least $gt/4$.

Here is the binomial information bound without an additive cost per age. For $m$ Bernoulli replies with parameter in $J=[l,u]\subset(0,1)$, let $B_k(p)=\binom{m}{k}p^k(1-p)^{m-k}$ and $Z=\sum_{k=0}^m\sup_J B_k$. Since $\sum_k B'_k=0$ and $\sum_k|B'_k(p)|=\mathbb E_p|K-mp|/[p(1-p)]\leq\sqrt{m/[p(1-p)]}$, integrate each positive derivative from $l$ to its maximizing point to get

$$
Z\leq1+\frac{\sqrt m}{2}\int_l^u\frac{dp}{\sqrt{p(1-p)}}.
\tag{86.18}
$$

The comparison law $Q(k)=\sup_J B_k/Z$ obeys $\operatorname{KL}(\operatorname{Bin}(m,p)\Vert Q)\leq\log Z$. The information-radius identity then bounds the information about any latent world by $\log Z$. This includes singleton intervals. For (86.17), $(1/2)\int_{J_t}[p(1-p)]^{-1/2}\,dp\leq(2a_n/\sqrt g)\sqrt t\,e^{-d^2/t}$, so the contribution of age $t$ with $m$ shots is at most $\log(1+(2a_n/\sqrt g)\sqrt{mt}\,e^{-d^2/t})$. The comparison distribution is solely a proof device; reference subtraction changes no observation.

Conditional on $S=s$, the per-age success counts are sufficient and independent given $\Theta$. The product comparison laws therefore bound information by the sum of these logarithms. The heat factor increases with $t$; concavity of $x\mapsto\log(1+\lambda_n\sqrt x)$ then gives $D_s\log(1+\lambda_n\sqrt{N_s/D_s})$. Its perspective is concave and increasing in both resources, with continuous value zero at $D=0$ for finite $N$. Jensen over $S$ bounds $I(\Theta;S,\mathrm{data})$ by the second right side in (86.14). This uses $I(\Theta;S)=0$ and does not require unconditional independence of the counts. Finite seed means suffice.

Alternatively compare to the actual reference product Bernoulli law: $\operatorname{KL}(\operatorname{Ber}(p_\theta(t))\Vert\operatorname{Ber}(p_*(t)))\leq(4a_n^2/g)t e^{-2d^2/t}$ by (86.3). Conditional summation and averaging give $I(\Theta;S,\mathrm{data})\leq\lambda_n^2\overline N$. Since $\varepsilon<a_n$, nearest-packing decoding has error at most $\alpha$. Fano gives $I\geq(1-\alpha)n\log2-\log2=F_n$, proving (86.14). For $F_n\geq0$ exponentiate, subtract one and then square nonnegative sides to obtain (86.15). For $n=1$, $F_1=-\alpha\log2<0$: that squaring is invalid unless the positive-part replacement is made. Monotonicity justifies replacing means by caps. $\square$

For the cofinal choice $n=\lfloor(b/(2\varepsilon))^{1/\gamma}\rfloor$, sufficiently small $\varepsilon$ gives $n\geq2$, $2\varepsilon\leq a_n\leq4\varepsilon$ and $F_n\asymp\varepsilon^{-1/\gamma}$. Thus for fixed class and risk constants $c>0$ and $\overline D>0$, (86.15) implies

$$
\overline N\geq\frac{c}{\varepsilon^2A}e^{49/(32A)}
\max\left\{\varepsilon^{-1/\gamma},\ \overline D\,[e^{c\varepsilon^{-1/\gamma}/\overline D}-1]^2\right\}.
\tag{86.19}
$$

The exact formula (86.15) is primary. The separate full-class precision lower of §82 still applies; no claim that (86.19) captures its optimal dependence or improves its precision exponent is made.

### 86.4. Exact probabilities on a known finite packing

**Proposition 86.5 (One random exact reading separates each finite packing).** For every finite $n$ and every $A>0$, the entire known family (86.16) can be identified with zero error using one randomized nonadaptive age $T$ uniform on $(0,A)$ if the actual scalar probability $p_U(T)$ is supplied with infinite precision. There is one common exceptional null set for all members of this finite family.

Proof. Spectral calculus makes $p_U(z)$ holomorphic on $\Re z>0$. If two curves agree on an open real interval, the identity theorem gives equality at all positive ages, and the true Abel identity (85.6) gives equality of all $Q_U(k)$. Apply Lemma 84.3 with arbitrarily large $m$ and admissible cutoff $\lfloor y_*m/4\rfloor$; zero moment discrepancy forces $\|U-V\|_\infty\leq C_0m^{-\gamma}$, hence $U=V$. Thus the distinct physical packing members have nonidentical analytic heat curves. Each pair's coincidence times in $(0,A)$ form a discrete, countable set. Their finite union is a common null set. Outside it the one value together with its age identifies the unique matching family member. This rule is Borel because the finite candidate heat functions are continuous; default to $U_*$ elsewhere. It succeeds for every member with probability one. $\square$

The proposition concerns a known finite family and an exact probability, not a binary reply. It limits any attempted randomized exact-oracle age lower based only on one fixed finite packing. It does not settle uniform recovery over the uncountable $\mathcal C$; an uncountable union of exceptional null sets need not be null. For $\overline D>0$ the finite-shot information bound diverges as $\overline N\to\infty$. Proposition 85.2 remains a deterministic fixed-list theorem whose coincident pair can depend on that list; it supplies no pair fixed before a randomized design. No randomized full-class exact-probability lower, causal new-age lower or optimal randomized setting count is asserted here.

### 86.5. Replay, attribution and Requests #1943

This is a repo-derived application of the attributed §§77, 82–85 heat, Abel and testing framework, the supplied sharp-pair derivation and the corrected randomized derivation. The [offline replay](../../../replay/heat-short-age-sharp-pair-86/verify.py) checks exact input/manuscript bytes, append framing and the current 5,000-line cap, packet integrals, tent and distance algebra, binomial certificates, the R1 sign boundary and finite killed-star reflection comparisons. Finite corroboration does not replace the analytic, stopped-limit, information or identifiability proofs above.

The exact additive formalization targets for existing [Requests #1943](https://github.com/the-omega-institute/trureturing-requests/issues/1943) are Lemma 86.1, Theorem 86.2 including (86.5)–(86.11), Corollary 86.3, Theorem 86.4 including the nonnegative-$F_n$ restriction and pre-seed quantifiers, and Proposition 86.5 with its finite-family exact-probability scope. Preserve the original graph, full class and packet in every target. Earlier request targets remain in force. This serial preparation used no Pro or delegation and performed no ingestion, repository change, Lean/kernel verification, freezing or remote publication; publication and canonical atom references remain the owner's decision. The supplied audits are ordinary mathematical review, not official acceptance.

## 追加锚（本行以下为增补区）
