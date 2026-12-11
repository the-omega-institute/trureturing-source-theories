
## 85. A linear number of distinct heat ages at the joint shot scale

This append refines the upper design of Theorem 84.2 at the immutable Theory revision `a36fdd760dba9458bbd39c3771ded76fbad61d3f`, whose actual §84 is the antecedent throughout. The continuation-II blob is `00cd309f82add2362713dc2a7b7bf01f8ccfa8e2`, SHA-256 `a372da8134b134a19adc74afabc982e174d48a7ce0ce1772669bed564ac43860`. It keeps the joint precision/maximum-age shot scale and uses one common positive quadrature with only a linear number of distinct physical ages. The setting-count lower has the narrower deterministic nonadaptive scope stated below. No preceding bytes or entries are revised.

The [supplied proof](../../../replay/heat-linear-distinct-ages-85/supplied/proof.txt) and [independent APPROVE audit](../../../replay/heat-linear-distinct-ages-85/supplied/audit.txt) are preserved verbatim, with SHA-256 `7879ef859806f75329e36bc5c3ef95df6feb3b45e1018f2b98c2069e0855c04c` and `aad7a1ab7cb817b822049f64f7ae4f49d2bb228447b591aed1530ae3e1db9a16`. The audit read an earlier revision ending at §83 and an approved §84 proof. Its §§82–83 bytes agree with this pin (SHA-256 `f03084860de661addd4824e47cb8e20fed6bfc62af74af9e6fa1cd05308f64c9`); here the argument is reconciled directly with the published Lemma 84.3, Proposition 84.5 and Proposition 84.6. The [replay packet](../../../replay/heat-linear-distinct-ages-85/manifest.json) records these identities. The Omega Institute attribution and CC-BY-4.0 license remain in force; formalization and coverage remain with Requests #1943.

### 85.1. Literal experiment and the two resource conclusions

Retain exactly Definition 84.1. The two unit ring arcs join $v_0,v_1$; $e_0$ is the calibrated arc. The clean pendant at $v_0$ has length $\sqrt2$, and the varying pendant $p_1$ at $v_1$ has length one. Both leaves are Dirichlet; junctions are continuous Kirchhoff, and conductivities, densities and derivative coefficients are one. The other three edge potentials are zero. On $p_1$ the entire target class is

$$
\mathcal C=\{U\in C([0,1]):\tfrac12\leq U\leq\tfrac32,\quad
U=1\text{ off }K,\quad [U]_\gamma\leq M\},\qquad
K=[\tfrac14,\tfrac34],\quad 0<\gamma\leq1,\ M>0.
\tag{85.1}
$$

The seminorm is the global one in (84.1). Use the common form and operator $A_U$ of (84.2), with $A_U\geq gI$, $g=(3+\sqrt2)^{-2}$, and exactly the normalized real nonnegative packet

$$
f(x)=\sqrt{30}\,w^{-5/2}(x-\tfrac14)(\tfrac38-x)\mathbf1_I(x),
\qquad w=\tfrac18,\quad I=[\tfrac14,\tfrac38]\subset e_0,
\tag{85.2}
$$

zero on the other edges. Each actual observation is a fresh Bernoulli shot of mean $p_U(t)=\langle f,e^{-tA_U}f\rangle$ at age $t\in[0,A]$. The risk is exactly (84.5), with fixed $0<\alpha<1/2$. For the separate shot minimax comparison, keep both families $\mathcal F_f,\mathcal F_{\rm all}$ and both expected/cap budgets of Definition 84.1, including private causal packets, ages and stopping in the larger family.

**Theorem 85.1 (Common linear-age design and retained joint shot scale).** There are fixed positive $c,B,L,C,\varepsilon_0$, with $L>B>c$, such that for every $A>0$ and $0<\varepsilon<\varepsilon_0$, put

$$
R_0=\max\{\varepsilon^{-1/\gamma},A^{-1}\},\qquad m=\lceil LR_0\rceil.
\tag{85.3}
$$

A deterministic nonadaptive design using only (85.2) and a Borel estimator valued in the entire $\mathcal C$ attains (84.5) with $D\leq Cm$ distinct ages, all in the fixed-ratio interval $[c/m,B/m]\subset(0,A)$, and a deterministic total of at most $\exp(Cm)$ fresh binary shots. The same $D$ ages are reused for every required high Abel moment. Constants and the small-$\varepsilon$ threshold are independent of $A$. Consequently, with possibly changed fixed $c_s,C_s>0$, for each $\mathcal F\in\{\mathcal F_f,\mathcal F_{\rm all}\}$,

$$
e^{c_sR_0}\leq N_{\rm exp}^{\mathcal F}(\varepsilon,A)
\leq N_{\rm cap}^{\mathcal F}(\varepsilon,A)\leq e^{C_sR_0}.
\tag{85.4}
$$

**Proposition 85.2 (Distinct-setting lower at fixed maximum age).** Fix $A>0$. For every integer $D\geq0$ and every deterministic list of $D$ distinct ages in $[0,A]$, chosen independently of $U$ and used nonadaptively with the single packet (85.2), uniform accuracy at risk $\alpha<1/2$ requires

$$
D+1\geq(b/\varepsilon)^{1/\gamma},\qquad
D\geq b^{1/\gamma}\varepsilon^{-1/\gamma}-1,
\tag{85.5}
$$

for a fixed class constant $b>0$. This holds even for exact noiseless readings of the $D$ probabilities and hence for arbitrarily many repetitions and privately randomized estimators at those fixed settings. Thus for each fixed $A>0$ the optimal order within this design class is $\Theta(\varepsilon^{-1/\gamma})$ as $\varepsilon\downarrow0$. No $A^{-1}$ lower on distinct ages, randomized age-design lower, adaptive new-age lower, or multiple-packet age-only lower is asserted. These restrictions do not narrow the separate causal shot-count lower (85.4).

### 85.2. The physical comparator and a common truncated Abel interval

Proof of Theorem 85.1. Fix the single physical reference $U_*=1$ on $p_1$, with zero potentials on the other three edges. It belongs to $\mathcal C$. Its forward probabilities and full Abel coordinates are known reference numbers computable offline, with no reference shots. Put $F_U(t)=p_U(t)-p_*(t)$ and retain the true coordinates

$$
Q_U(k)=k^2\langle f,(A_U+k^2)^{-1}f\rangle,\qquad
Q_U(k)-Q_*(k)=\int_0^\infty k^2e^{-k^2t}F_U(t)\,dt.
\tag{85.6}
$$

The same-graph Davies–Gaffney/Duhamel proof (84.32)–(84.33), applied to $U,U_*$, gives

$$
|F_U(t)|\leq\|U-1\|_\infty t e^{-d^2/t}
\leq\tfrac12t e^{-d^2/t},\qquad d=\tfrac14,\quad t>0.
\tag{85.7}
$$

Both heat factors cross the fixed separation from $K$ to the whole calibrated arc. Spectral calculus also gives holomorphy on $\Re t>0$ and $|p_U(t)|\leq1$, hence $|F_U(t)|\leq2$ there. Centering is a numerical subtraction after observing the original binary effect, not a new physical effect or a resolvent oracle.

Use exactly the moments of Proposition 84.5: $k=k_0+j$, $K_m=\lfloor y_*m/4\rfloor\leq j\leq3m$. Above a fixed threshold, $hm\leq k\leq Hm$ for fixed $h,H>0$. Lemma 84.3 supplies

$$
\|U-V\|_\infty\leq C_0\left[m^{-\gamma}
+m e^{\beta m}\max_k|Q_U(k)-Q_V(k)|\right].
\tag{85.8}
$$

Fix $C_2>\beta+3$. Choose fixed $c>0$ small and $B>c$ large so that $d^2/c\geq C_2+2$ and $h^2B\geq C_2+2$. Positivity and mass at most one of the Abel weight, together with the monotonicity of $t e^{-d^2/t}$, give

$$
\begin{aligned}
\left|\int_0^{c/m}k^2e^{-k^2t}F_U(t)\,dt\right|
&\leq\frac{c}{2m}e^{-d^2m/c},\\
\left|\int_{B/m}^\infty k^2e^{-k^2t}F_U(t)\,dt\right|
&\leq2e^{-k^2B/m}\leq2e^{-h^2Bm}.
\end{aligned}
\tag{85.9}
$$

Both tails are $O(e^{-(C_2+2)m})$ uniformly. The early tail is discarded only after comparison with the fixed physical baseline; the full $Q_*(k)$ will be restored. No uncentered early-tail estimate is used.

### 85.3. One positive Gaussian rule for all high moments

Set

$$
a_m=\frac{B+c}{2m},\qquad r_m=\frac{B-c}{2m},\qquad
\rho=\frac{B}{B-c}>1.
\tag{85.10}
$$

The disk $t=a_m+r_m z$, $|z|\leq\rho$, has $\Re t\geq c/(2m)>0$. For every useful $k$, the function $F_U(a_m+r_m z)e^{-k^2(a_m+r_m z)}$ is holomorphic on a neighborhood of this disk and bounded by two. Its degree-$(2D-1)$ Taylor polynomial has error on $[-1,1]$ at most

$$
e_D=\frac{2\rho^{-2D}}{1-1/\rho}.
\tag{85.11}
$$

Use the $D$-node Gauss–Legendre rule with distinct $z_i\in(-1,1)$, weights $w_i>0$ and $\sum_iw_i=2$. It integrates that polynomial exactly. For completeness, orthogonality gives the simple interior roots of the degree-$D$ Legendre polynomial, and division by it proves exactness through degree $2D-1$. If $l_i$ is the cardinal polynomial, exactness for $l_i^2$ gives $w_i=\int_{-1}^1l_i(x)^2dx>0$. The integral and quadrature residuals are each at most $2e_D$. Thus the physical truncated Abel error is at most

$$
4k^2r_me_D\leq\frac{4H^2(B-c)}{1-1/\rho}\,m\rho^{-2D}.
\tag{85.12}
$$

Take $D=\lceil C_3m\rceil$, $C_3=(C_2+2)/(2\log\rho)$. Equation (85.12) is $O(m e^{-(C_2+2)m})=O(e^{-(C_2+1)m})$. Combined with (85.9), this is the uniform bias order for every coordinate in (85.6). The same nodes

$$
t_i=a_m+r_mz_i\in(c/m,B/m),\qquad i=1,\ldots,D,
\tag{85.13}
$$

serve all $k$ and all $U$. The ratio $B/c$ and $\rho$ are fixed class constants, however large they may be. Only right-half-plane holomorphy was used; no complex-time off-diagonal estimate or approximate heat kernel is assumed.

### 85.4. Shots, uniform age cap and Borel reconstruction

Set $\eta=e^{-(C_2+2)m}$. At each of these $D$ ages take

$$
n=\left\lceil\frac{\log(2D/\alpha)}{2\eta^2}\right\rceil
\tag{85.14}
$$

fresh independent binary shots, with empirical mean $\widehat p_i$. Hoeffding and a union bound give $\max_i|\widehat p_i-p_U(t_i)|\leq\eta$ with probability at least $1-\alpha$, uniformly over $U$. Evaluate $\widetilde p_*(t_i)$ and $\widetilde Q_*(k)$ offline with absolute errors at most $\eta$, and use

$$
\begin{aligned}
z_k&=\widetilde Q_*(k)+\sum_{i=1}^D a_{ki}
       (\widehat p_i-\widetilde p_*(t_i)),\\
a_{ki}&=k^2r_mw_i e^{-k^2t_i}\geq0,\qquad
\sum_i a_{ki}\leq2k^2r_m\leq H^2(B-c)m.
\end{aligned}
\tag{85.15}
$$

All moments reuse the same observed means. Their errors may be correlated; the simultaneous bound over ages already controls them. Equations (85.9), (85.12) and (85.15) give, on this event and above a fixed threshold,

$$
\max_k|z_k-Q_U(k)|\leq C e^{-(C_2+1)m}\leq\delta:=e^{-C_2m}.
\tag{85.16}
$$

The factor $m$ in the weight sum is absorbed by the stated exponent margin. Use the dense-sequence first-index Borel fit of Proposition 84.5: with a fixed dense sequence $(U_s)$ in the compact $\mathcal C$, choose the first $s$ satisfying $\|\mathcal Q_m(U_s)-z\|_\infty<\operatorname{dist}_\infty(z,\mathcal Q_m(\mathcal C))+\delta$. Continuity of the true moment map gives existence and Borel measurability. On (85.16), the discrepancy from $\mathcal Q_m(U)$ is less than $3\delta$, so (85.8) yields

$$
\|\widehat U-U\|_\infty\leq C_0m^{-\gamma}
+3C_0m e^{-(C_2-\beta)m}\leq4C_0m^{-\gamma}.
\tag{85.17}
$$

Here $\gamma\leq1$, $C_2-\beta>3$ and $m^{\gamma+1}e^{-3m}\leq1$ for $m\geq1$. Choose $L>B$, $L\geq1$ and $4C_0L^{-\gamma}\leq1$ before $A,\varepsilon$. Then (85.3) makes (85.17) at most $\varepsilon$, and $mA\geq L>B$ makes the whole interval $[c/m,B/m]$ strictly contained in $(0,A)$. One $A$-independent small-$\varepsilon$ threshold ensures all fixed lower bounds on $m$. Finally

$$
Dn\leq C_\alpha m e^{2(C_2+2)m}\log(C_\alpha m)
\leq e^{C_\alpha' m},\qquad m\asymp R_0.
\tag{85.18}
$$

This proves the design and the cap upper. Theorem 84.2 retains the lower for full calibrated-arc private causal policies with stopping and worst expected cost, hence also for the restricted family and both caps. Together these prove (85.4), with the same uniformity in $A$. $\square$

### 85.5. A topological lower for deterministic fixed age settings

Proof of Proposition 85.2. Fix $A>0$ and the deterministic list before selecting alternatives. Put $n_0=D+1$ and use the disjoint height-one scaled smooth bumps of Proposition 82.7, with one fixed $b>0$ satisfying $b\leq1/2$ and $bC_{\psi,\gamma}\leq M$:

$$
U_x=1+b n_0^{-\gamma}\sum_{j=1}^{n_0}x_j\psi_{j,n_0},
\qquad x\in[-1,1]^{n_0}.
\tag{85.19}
$$

The within-support, zero-extension and between-support estimates there apply to signed coefficients, including $\gamma=1$, for every $n_0\geq1$. Every $U_x$ belongs to the full literal class (85.1). Duhamel and the common operator floor give, for every finite $t$,

$$
|p_U(t)-p_V(t)|\leq t e^{-gt}\|U-V\|_\infty,
\tag{85.20}
$$

with zero difference at $t=0$. For $D\geq1$, the continuous map $x\mapsto(p_{U_x}(t_i))_{i=1}^D$ on the cube boundary, composed with the odd homeomorphism $v\mapsto v/\|v\|_\infty$ from $S^D$, has an antipodal coincidence by Borsuk–Ulam. The resulting $x,-x$ have identical exact probability vectors and

$$
\|U_x-U_{-x}\|_\infty=2b(D+1)^{-\gamma}.
\tag{85.21}
$$

The pair may depend on the deterministic age list, but is fixed before drawing any estimator seed or replies. Every repetition experiment at those settings, and every privately randomized estimator thereof, has the same law under the pair; even exact noiseless readings coincide. If $\varepsilon<b(D+1)^{-\gamma}$, the two closed $\varepsilon$-balls are disjoint. Under the common output law their success probabilities sum to at most one, so at least one failure probability is at least $1/2$. This contradicts the prescribed risk and proves (85.5). For $D=0$ the two endpoints of the one-bump cube have the same empty data and give the identical argument. The strict-separation proof makes no assertion at equality beyond the necessary weak inequality (85.5).

The bound is uniform over finite deterministic lists within each fixed $[0,A]$. At fixed $A$, $R_0\asymp\varepsilon^{-1/\gamma}$ for small $\varepsilon$, so Theorem 85.1 matches its order. The proof does not supply a pair fixed before a randomized age design, does not treat adaptive selection of new ages, and does not count additional independent packet coordinates as a single scalar reading. It gives no distinct-age lower proportional to $A^{-1}$. $\square$

### 85.6. Sources, replay and verification boundary

This is a `repo-derived` refinement of §§82–84, using the supplied proof and independent audit identified above. The physical reference subtraction, centered tails and common positive quadrature are rendered explicitly; no external literature-priority claim is made. Borsuk–Ulam is used in the same antipodal form and with the antecedents attributed in §82.9. The clean arc and $p_0$, including their disjoint Dirichlet–Dirichlet spectra, the labelled geometry and the finite-leaf signed reflection measure underlying Lemma 84.3 are unchanged.

Production context: one serial Codex worker prepared this append through the `consensus-rnd:sshx` implementation carrier, following `theory-volume-template` append framing. The supplied APPROVE is the independent mathematical review; this preparation adds no independent review seat, delegated proof, Pro consultation or diversity claim. The [portable verifier](../../../replay/heat-linear-distinct-ages-85/verify.py) checks pinned bytes, the audit's antecedent identity, append preservation, numbering, line capacity and the supplied finite rational certificates. Those certificates corroborate the packet and Gaussian algebra; they do not prove the analytic, topological or statistical conclusions in place of the arguments above.

Uniformity is over all $U\in\mathcal C$, every $A>0$ and sufficiently small $\varepsilon$ at fixed $\gamma,M,\alpha$, graph and packet. The setting-count comparison is at each fixed $A$ in its explicitly narrower design class. Counts refer to fresh physical binary observations with a maximum age per shot; no computational, arithmetic-precision, wall-clock or total-evolution-time bound is claimed. This is ordinary mathematical proof and exact finite replay, not Lean/kernel verification, frozen coverage or official acceptance. Preparation performs no ingestion, ledger mutation or remote publication; those remain the publication owner's actions under Requests #1943.

## 追加锚（本行以下为增补区）
