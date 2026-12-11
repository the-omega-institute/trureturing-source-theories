
## 84. Joint precision and maximum heat age on the localized Kirchhoff class

This append extends §§82–83 by imposing a maximum age on each actual binary heat shot. Throughout, references to those sections mean the immutable Theory revision `ba770bc4521b82e020a0b5950444d17f916e9ef3`. Its continuation-II manuscript has exactly the same bytes as the audit's revision `54c867f2c750996f34b751b073f30c39212cb8a3`: Git blob `56130825dd6794bc5aa587b344bfd7cf8c913a73`, SHA-256 `9d91e6846b9c988da344b9d21bc348a18dd1e4fab38af3c5fdc818954f9d9b87`. The graph, localized Hölder class, packet and fresh-shot experiment remain literal. This batch extends the observation-count conclusion and does not revise any preceding entry or byte.

The [completed proof](../../../replay/heat-joint-maximum-age-84/supplied/appendix-ready-proof.txt) and [independent APPROVE audit](../../../replay/heat-joint-maximum-age-84/supplied/audit.txt) are preserved verbatim, with SHA-256 `064f06d6afacf5502fa48810e29aa85edb7bbac35ddd8ce71cdfbab3a289ef5e` and `271fc8361986a48e49fd111afb7d527d02be337b2b8ba78ada710c6529917c9e`, respectively. The [portability manifest](../../../replay/heat-joint-maximum-age-84/manifest.json) records their origins, the earlier supplied notes and exact antecedents. The publication renders the approved argument and makes its uniform quantifiers explicit; it adds no independent scientific review seat. The Omega Institute attribution and CC-BY-4.0 license of this volume are retained. The formalization and coverage boundary remains the existing Requests #1943.

### 84.1. The identical graph, class and two shot budgets

**Definition 84.1 (Maximum-age experiment and minimax budgets).** Fix $0<\gamma\leq1$, $M>0$ and $0<\alpha<1/2$. The vertices $v_0,v_1$ are joined by the calibrated arc $e_0$ and the other ring arc, each of length one. Pendant $p_0$ starts at $v_0$ and has length $\sqrt2$; pendant $p_1$ starts at $v_1$ and has coordinate $x\in[0,1]$. Both pendant leaves are Dirichlet. All conductivities, densities and derivative coefficients are one, and the potentials on $e_0$, the other arc and $p_0$ are zero. Only $U$ on $p_1$ varies in the exact class of Definition 83.1 and §82.1:

$$
\begin{aligned}
\mathcal C=\mathcal U_{\gamma,M}=\mathcal K_{\gamma,M}
&=\{U\in C([0,1]):\tfrac12\leq U\leq\tfrac32,\ U=1\text{ off }K,\ [U]_\gamma\leq M\},\\
K&=[\tfrac14,\tfrac34],\qquad
[U]_\gamma=\sup_{x\ne y\in[0,1]}\frac{|U(x)-U(y)|}{|x-y|^\gamma}.
\end{aligned}
\tag{84.1}
$$

On $\mathcal H=\bigoplus_e L^2(e)$, with arclength measure and inner products antilinear in the first entry, use the common form

$$
\begin{aligned}
h_U(\phi,u)&=\sum_e\int_e\bigl(\overline{\phi'}u'+V_{U,e}\overline\phi u\bigr),\\
\mathcal D&=\{u\in\bigoplus_e H^1(e):u\text{ is continuous at }v_0,v_1
\text{ and zero at both leaves}\}.
\end{aligned}
\tag{84.2}
$$

Its operator $A_U$ has the original continuous Kirchhoff conditions, with no vertex masses, additional loads or other couplings. As in (83.2), $A_U\geq gI$ with $g=(3+\sqrt2)^{-2}$. Potential continuity is edgewise. Let $P$ project onto the whole calibrated-arc space $L^2(e_0)$. The fixed packet is literally

$$
f(x)=\sqrt{30}\,w^{-5/2}(x-\tfrac14)(\tfrac38-x)\mathbf1_I(x),
\qquad w=\tfrac18,\quad I=[\tfrac14,\tfrac38],
\tag{84.3}
$$

on $e_0$, and zero elsewhere. It has $\|f\|_2=1$. In particular $I$ denotes this smaller support interval; $P$ always denotes the whole arc.

For $A>0$, each active shot chooses a unit complex packet $u\in P\mathcal H$ and an age $t\in[0,A]$ and obtains a fresh Bernoulli reply of parameter

$$
p_U(t,u)=\langle u,e^{-tA_U}u\rangle\in[0,1].
\tag{84.4}
$$

Packets, ages and stopping decisions may be measurable functions of a private seed and preceding replies. All later private coins may be included in the seed. Let $\mathcal F_{\rm all}$ allow all such packets and let $\mathcal F_f$ allow only $u=f$. For either family $\mathcal F$, admissibility of a policy and estimator means

$$
\sup_{U\in\mathcal C}\mathbb P_U\{\|\widehat U-U\|_\infty>\varepsilon\}\leq\alpha.
\tag{84.5}
$$

Define $N_{\rm exp}^{\mathcal F}(\varepsilon,A)$ as the infimum of $\sup_{U\in\mathcal C}\mathbb E_U N$ over admissible policies in $\mathcal F$. Define $N_{\rm cap}^{\mathcal F}(\varepsilon,A)$ as the infimum of integers $n$ for which such a policy has $N\leq n$ almost surely for every $U\in\mathcal C$. Expectations include the private seed and replies. There is no survival conditioning, heat-trace normalization or total-evolution-time budget.

**Theorem 84.2 (Joint maximum-age and precision minimax scale).** There are $c,C_*,\varepsilon_0>0$, depending only on the fixed $\gamma,M,\alpha$, graph and packet, such that for every $A>0$, every $0<\varepsilon<\varepsilon_0$ and each $\mathcal F\in\{\mathcal F_{\rm all},\mathcal F_f\}$,

$$
\begin{aligned}
\exp(cR)&\leq N_{\rm exp}^{\mathcal F}(\varepsilon,A)
\leq N_{\rm cap}^{\mathcal F}(\varepsilon,A)\leq\exp(C_*R),\\
R&=\max\{\varepsilon^{-1/\gamma},A^{-1}\}.
\end{aligned}
\tag{84.6}
$$

The same constants and small-accuracy threshold work for all $A$. The upper bound uses only the single packet (84.3), a deterministic nonadaptive sequence of ages strictly in $(0,A)$, a deterministic number of shots, and a Borel estimator valued in the entire class $\mathcal C$. The lower bound allows every unit complex packet on the whole calibrated arc, arbitrary private causal choices and private stopping, and directly bounds worst expected count. Thus the logarithm of either minimax shot budget is $\Theta(R)$ in both policy families.

Proof. Lemma 84.3 establishes the high-moment-only stability estimate for the actual signed reflection measure. Lemma 84.4 supplies its moments to the required precision using deterministic physical ages below $A$. Proposition 84.5 combines them into the stated single-packet cap. Proposition 84.6 supplies the age obstruction on the same graph for full causal expected cost. The final combination with Theorem 82.1 and Proposition 82.8, including an $A$-independent accuracy threshold, is given in §84.7.

### 84.2. A linear moment cutoff for the actual reflection measure

**Lemma 84.3 (Uniform high-moment-only modulus).** There are fixed $k_0\in\mathbb N$, $C_0\geq1$, $\beta>0$, $y_*\in(0,1)$ and $m_0$ such that, for every integer $m\geq m_0$, every integer $1\leq K_m\leq my_*/2$ and every $U,V\in\mathcal C$,

$$
\|U-V\|_\infty\leq C_0\left[m^{-\gamma}
+m e^{\beta m}\max_{K_m\leq j\leq3m}|Q_U(k_0+j)-Q_V(k_0+j)|\right],
\qquad Q_U(k)=k^2\langle f,(A_U+k^2)^{-1}f\rangle.
\tag{84.7}
$$

The constants do not depend on the admissible cutoff. In particular the lemma permits a cutoff proportional to $m$.

Proof. Fix the same $k_0$ as Lemma 83.4, once for the whole class; $k_0=3$ is permitted there. Let $\nu_U$ be its genuine signed reflection measure, including the finite Dirichlet leaf, and put

$$
G_U(k)=\int_0^\infty e^{-2kt}\,d\nu_U(t).
$$

Lemmas 83.3–83.4 give fixed $C_a,a>0$ such that

$$
|G_U(k)-G_V(k)|\leq4C_a e^{ak}|Q_U(k)-Q_V(k)|,\qquad k\geq k_0.
\tag{84.8}
$$

Weight $\nu_U$ by $e^{-2k_0t}$ and push it forward by $y=e^{-2t}$ to obtain $\rho_U$ on $[0,1]$, with no assigned mass at zero. Its even angular lift $\eta_U$ splits each mass equally between $\phi=\arccos(2y-1)$ and $-\phi$. For a fixed $W$,

$$
\|\rho_U\|_{\rm TV},\ \|\eta_U\|_{\rm TV}\leq W,
\qquad \int y^j\,d\rho_U(y)=G_U(k_0+j),\quad j\geq0.
\tag{84.9}
$$

By Lemma 83.5 and (83.35), on the positive pre-reflection arc the density is

$$
\begin{aligned}
b_U(\phi)&=\lambda(\phi)B_U(t(\phi)),\\
t(\phi)&=-\log\cos(\phi/2),\qquad
\lambda(\phi)=\tfrac12 e^{-2k_0t(\phi)}t'(\phi).
\end{aligned}
\tag{84.10}
$$

Here $\lambda$ is the smooth factor denoted $a_0$ in (83.35). On a fixed neighborhood $O$ of $E=\{\phi\in(0,\pi):t(\phi)\in K\}$, with closure inside the arc for $t\in(1/8,7/8)$, these densities have a uniform supremum and $\gamma$-Hölder bound. The factor $\lambda$ is strictly positive on $E$, and the triangular inverse (83.22) gives

$$
\|U-V\|_\infty\leq C_K\|B_U-B_V\|_{L^\infty(K)}.
\tag{84.11}
$$

Fix $r>0$ such that every circular ball of radius $r$ around $E$ lies in $O$. Choose $y_*>0$ such that $y(\phi)=(1+\cos\phi)/2\geq y_*$ on those balls. Define

$$
P_m(y)=\sum_{h=K_m}^m\binom mh y^h(1-y)^{m-h}.
\tag{84.12}
$$

Its coefficient at $y^q$, for $K_m\leq q\leq m$, is exactly

$$
[y^q]P_m=(-1)^{q-K_m}\binom mq\binom{q-1}{K_m-1}.
\tag{84.13}
$$

Indeed expansion gives $\binom mq\sum_{h=K_m}^q(-1)^{q-h}\binom qh$, whose alternating partial sum is the displayed expression. Thus the degree is exactly $m$, the least monomial degree is exactly $K_m$, and

$$
\|P_m\|_{{\rm coef},1}
\leq\sum_{h=K_m}^m\binom mh2^{m-h}\leq3^m.
\tag{84.14}
$$

These are ordinary monomial coefficients. As a binomial tail, $0\leq P_m\leq1$ on $[0,1]$. For $y\geq y_*$, let $X\sim\operatorname{Bin}(m,y)$ and $\mu=my$. The hypothesis on $K_m$ implies $\{X<K_m\}\subset\{X\leq\mu/2\}$. Exponential Markov at $s=\log2$ gives

$$
\mathbb P(X\leq\mu/2)
\leq\exp\bigl(-\mu(1-\log2)/2\bigr)\leq e^{-my_*/8}.
\tag{84.15}
$$

Use the positive normalized degree-$2m$ Jackson kernel $J_m$ of Lemma 83.6 and set

$$
F_{m,U}(\theta)=\int J_m(\theta-\phi)P_m(y(\phi))\,d\eta_U(\phi),\qquad\theta\in E.
$$

Compare it with $J_m*\eta_U$. On the radius-$r$ ball the density has supremum at most a fixed $H$, so positivity, normalization and (84.15) bound the difference by $He^{-my_*/8}$. Outside that ball, $J_m\leq C_rm^{-3}$ and $|1-P_m|\leq1$, so the difference is at most $C_rWm^{-3}$. Lemma 83.6 therefore yields, uniformly in the admissible cutoff,

$$
\sup_{\theta\in E}|F_{m,U}(\theta)-b_U(\theta)|\leq C m^{-\gamma}.
\tag{84.16}
$$

This uses the unmodified global measure, which may have signed or singular mass outside $O$. It requires no global density or derivative bound on the filter.

In the convention $\widehat J_m(\ell)=\int e^{-i\ell\phi}J_m(\phi)\,d\phi$, one has $|\widehat J_m(\ell)|\leq1$. Evenness eliminates the integrated sine terms. Hence $F_{m,U}(\theta)$ is the integral against $\rho_U$ of

$$
R_{m,\theta}(y)=\frac{P_m(y)}{2\pi}
\left[\widehat J_m(0)+2\sum_{\ell=1}^{2m}\widehat J_m(\ell)
\cos(\ell\theta)T_\ell(2y-1)\right].
\tag{84.17}
$$

The recurrence $T_{\ell+1}(2y-1)=(4y-2)T_\ell(2y-1)-T_{\ell-1}(2y-1)$ gives coefficient norms $a_{\ell+1}\leq6a_\ell+a_{\ell-1}$, with $a_0=1,a_1=3$, and thus $a_\ell\leq7^\ell$. Consequently

$$
\deg R_{m,\theta}\leq3m,\qquad
[y^j]R_{m,\theta}=0\ (j<K_m),\qquad
\|R_{m,\theta}\|_{{\rm coef},1}\leq C m3^m7^{2m}.
\tag{84.18}
$$

Writing $d_Q$ for the maximum in (84.7), equations (84.8)–(84.9) now give

$$
|F_{m,U}(\theta)-F_{m,V}(\theta)|
\leq C m3^m7^{2m}e^{a(k_0+3m)}d_Q.
$$

Combine this with (84.16), divide by the positive minimum of $\lambda$ on $E$, and use (84.11). This proves (84.7), for example with $\beta=\log3+2\log7+3a$, after increasing $C_0$. The fixed $k_0$ has never moved with $m$, $A$ or $\varepsilon$; its density factor and inverse remain uniformly bounded on the target. No condition $K_m/m\to0$ was used. $\square$

### 84.3. Deterministic binary access strictly below the age limit

**Lemma 84.4 (Weighted conditional-exponential quantiles).** For any $A>0$, $k\geq k_0$ and integer $n\geq1$, put

$$
\begin{aligned}
w_k&=1-e^{-k^2A},\qquad u_i=(i-\tfrac12)/n,\\
t_{k,i}&=-k^{-2}\log(1-w_ku_i),\qquad i=1,\ldots,n.
\end{aligned}
\tag{84.19}
$$

Every $t_{k,i}$ lies strictly in $(0,A)$. Take one fresh binary shot with packet $f$ at each of these deterministic ages, and let

$$
z_k=\frac{w_k}{n}\sum_{i=1}^nX_{k,i}.
$$

Uniformly over $U\in\mathcal C$,

$$
\begin{aligned}
|\mathbb E_Uz_k-Q_U(k)|&\leq n^{-1}+e^{-k^2A},\\
\mathbb P_U\{|z_k-\mathbb E_Uz_k|>\delta\}&\leq2e^{-2n\delta^2},\qquad\delta>0.
\end{aligned}
\tag{84.20}
$$

Proof. The ages are midpoint quantiles of $\operatorname{Exp}(k^2)$ conditioned on $T\leq A$, whose distribution function is $(1-e^{-k^2t})/w_k$. Since $e^{-k^2A}<1-w_ku_i<1$, the strict age assertion follows. Spectral calculus for $A_U\geq0$ shows that $p_U(t,f)$ is nonincreasing and lies in $[0,1]$. Its composition with the conditional quantile has total variation at most one. Its integral on $(0,1)$ and midpoint average lie between the left and right uniform sums, whose difference is at most $1/n$. After multiplication by $w_k$, the quadrature bias is still at most $1/n$.

The full Abel mean is exactly

$$
Q_U(k)=\int_0^\infty k^2e^{-k^2t}p_U(t,f)\,dt.
\tag{84.21}
$$

The unobserved part after $A$ has absolute value at most $e^{-k^2A}$, proving the bias bound. Fresh outcomes are independent, though their means need not agree. Hoeffding for independent bounded variables, together with $w_k\leq1$, proves the second inequality. Only actual binary observations at (84.19) are supplied to the statistic; the resolvent in $Q_U$ is an analytic identity. $\square$

### 84.4. Uniform parameter choice and a Borel reconstruction

**Proposition 84.5 (Deterministic single-packet upper bound).** With constants depending only on the fixed parameters of Theorem 84.2, for every $A>0$ and every sufficiently small $\varepsilon>0$ there is a Borel estimator satisfying (84.5) on the whole class $\mathcal C$, using only $f$, deterministic ages in $(0,A)$ and a deterministic shot count at most $\exp(C_*R)$. The small-accuracy threshold is independent of $A$.

Proof. All constants in Lemma 84.3 are fixed first. Put $q=y_*/8$ and increase $m_0$ so that, for all $m\geq m_0$,

$$
K_m=\lfloor y_*m/4\rfloor\quad\text{satisfies}\quad
1\leq K_m\leq my_*/2,\qquad K_m\geq qm.
$$

Set $D=\beta+3$ and $B=8C_0$. Choose a fixed $L\geq1$ with

$$
q^2L\geq D,\qquad BL^{-\gamma}\leq1.
\tag{84.22}
$$

For $\varepsilon$ sufficiently small that $E_\varepsilon=\varepsilon^{-1/\gamma}\geq1$ and $LE_\varepsilon\geq m_0$, define

$$
R=\max\{E_\varepsilon,A^{-1}\},\qquad
m=\lceil LR\rceil,\qquad \delta=e^{-Dm}.
\tag{84.23}
$$

These threshold conditions are independent of $A$. Since $mA\geq L$, every used $k=k_0+j$, $K_m\leq j\leq3m$, obeys

$$
k^2A\geq q^2m^2A\geq q^2Lm\geq Dm.
\tag{84.24}
$$

There are $\ell=3m-K_m+1\leq3m+1$ groups. In each group use the ages of Lemma 84.4 with

$$
n=\left\lceil\delta^{-2}\log\frac{2(3m+1)}{\alpha}\right\rceil.
\tag{84.25}
$$

Then $1/n\leq\delta$, and all omitted Abel tails are at most $\delta$. By (84.20) and a union bound, with probability at least $1-\alpha$,

$$
\max_{K_m\leq j\leq3m}|z_{k_0+j}-Q_U(k_0+j)|\leq3\delta.
\tag{84.26}
$$

Indeed the union probability is at most $2\ell e^{-2n\delta^2}\leq2\ell[\alpha/(2(3m+1))]^2\leq\alpha$.

The class $\mathcal C$ is compact by Arzelà–Ascoli and closedness of every condition in (84.1). Choose a fixed dense sequence $(U_s)_{s\geq1}$ in it. For the current finite vector, write $\mathcal Q_m(U)=(Q_U(k))_k$. The resolvent identity and common operator floor imply

$$
|Q_U(k)-Q_V(k)|\leq k^2(g+k^2)^{-2}\|U-V\|_\infty.
$$

Thus $\mathcal Q_m$ is continuous, $S_m=\mathcal Q_m(\mathcal C)$ is compact, and $d_m(z)=\operatorname{dist}_\infty(z,S_m)$ is continuous. For every data vector $z$, return the first $U_s$ such that

$$
\|\mathcal Q_m(U_s)-z\|_\infty<d_m(z)+\delta.
\tag{84.27}
$$

Density guarantees existence; the inequalities define Borel sets, so the first-index rule is Borel. On (84.26), $d_m(z)\leq3\delta$ and $\|\mathcal Q_m(U_s)-\mathcal Q_m(U)\|_\infty<7\delta$. Lemma 84.3 gives

$$
\begin{aligned}
\|U_s-U\|_\infty
&\leq C_0m^{-\gamma}+7C_0m e^{-(D-\beta)m}\\
&\leq8C_0m^{-\gamma}=Bm^{-\gamma}\leq\varepsilon.
\end{aligned}
\tag{84.28}
$$

Here $m^{\gamma+1}e^{-3m}\leq m^2e^{-3m}\leq1$ for $m\geq1$, and (84.22)–(84.23) give the last inequality. This proves the uniform risk bound. The total shot count is the deterministic integer $\ell n$, with

$$
\ell n\leq C_\alpha m e^{2Dm}\log(C_\alpha m)\leq e^{C'_\alpha m},
\qquad m\leq2LR.
\tag{84.29}
$$

This proves the required cap, with constants independent of $A$ and $\varepsilon$. Every age was fixed before observations and lies strictly below $A$. The unrestricted fitting rule and exact ages are used only to establish shot complexity. $\square$

### 84.5. The age obstruction on the whole original calibrated arc

**Proposition 84.6 (Same-graph maximum-age lower bound with private stopping).** There is a fixed $h>0$, depending only on $\gamma,M$, such that for every $A>0$ and $0<\varepsilon<h/3$, every policy in $\mathcal F_{\rm all}$ satisfying (84.5) obeys

$$
\sup_{U\in\mathcal C}\mathbb E_UN
\geq\frac{1-2\alpha}{hA}\exp\!\left(\frac{d^2}{A}\right),
\qquad d=\operatorname{dist}(K,\overline{e_0})=\tfrac14.
\tag{84.30}
$$

The same necessary lower bound holds for every deterministic uniform cap and for the single-packet family.

Proof. First derive a heat off-diagonal bound on the actual Kirchhoff graph. Let $\rho=\min\{d,\operatorname{dist}(\cdot,\overline{e_0})\}$. It is globally continuous and edgewise Lipschitz, with $|\rho'|\leq1$, zero on $e_0$ and equal to $d$ on $K$. Multiplication by $M_\xi=e^{\xi\rho}$ and its inverse preserve the common form domain (84.2): continuity at junctions and zero leaf traces persist. We use only form-domain preservation.

For real $\xi$ and $z\in\mathcal D$, the conjugated form is

$$
\begin{aligned}
h_U(M_\xi z,M_\xi^{-1}z)
=\sum_e\int_e\bigl[|z'|^2+V_{U,e}|z|^2
-\xi^2(\rho')^2|z|^2
+\xi\rho'(\overline z z'-\overline{z'}z)\bigr].
\end{aligned}
\tag{84.31}
$$

Its real part is at least $-\xi^2\|z\|_2^2$, because all actual potentials are nonnegative and the last term is purely imaginary. The differential norm inequality on the generator domain, followed by density, gives

$$
\|M_\xi e^{-sA_U}M_\xi^{-1}\|\leq e^{\xi^2s},\qquad s\geq0.
$$

Since $\rho=0$ on $e_0$ and $\rho=d$ on $K$, optimization over $\xi\geq0$ at $\xi=d/(2s)$ yields

$$
\|\mathbf1_K e^{-sA_U}P\|
\leq e^{-\xi d+\xi^2s}\leq e^{-d^2/(4s)},\qquad s>0.
\tag{84.32}
$$

Self-adjointness gives the reverse-direction estimate. This proves the required form of the Davies–Gaffney bound on the connected graph with its original vertex conditions.

Choose a fixed smooth real bump $\psi$, supported strictly inside $K$ and extended by zero to $[0,1]$, with $0\leq\psi\leq1$ and $\max\psi=1$. Fix $h>0$ so that $h\leq1/2$ and $h[\psi]_\gamma\leq M$, and set $U_0=1$, $U_1=1+h\psi$ on $p_1$. Both belong to the exact class $\mathcal C$ and have separation $h$. The other three edge potentials remain zero. Their operator difference is bounded multiplication of norm $h$ supported in $K$. Bounded-perturbation Duhamel and (84.32) give, for $t>0$,

$$
\begin{aligned}
\|P(e^{-tA_{U_1}}-e^{-tA_{U_0}})P\|
&\leq h\int_0^t
\exp\!\left[-\frac{d^2}{4(t-s)}-\frac{d^2}{4s}\right]ds\\
&\leq ht e^{-d^2/t}.
\end{aligned}
\tag{84.33}
$$

The last step uses $1/s+1/(t-s)\geq4/t$. At $t=0$ the difference is zero. Since $te^{-d^2/t}$ increases on $(0,\infty)$, every unit complex packet on the whole calibrated arc and every allowed age satisfy

$$
|p_{U_1}(t,u)-p_{U_0}(t,u)|\leq q_A:=hA e^{-d^2/A},
\qquad u\in P\mathcal H,\quad\|u\|_2=1,\quad 0\leq t\leq A.
\tag{84.34}
$$

Fix this pair before drawing any private seed. Couple the seeds identically and maximally couple the Bernoulli replies as long as active histories match. Queries and stopping decisions then agree until the first mismatch. In the coupling, let $N_0$ be the count in the $U_0$ marginal. For every $j\geq1$,

$$
\begin{aligned}
\mathbb P(\text{first mismatch at shot }j)
&\leq q_A\mathbb P(\text{histories match before }j,\ N_0\geq j)\\
&\leq q_A\mathbb P_{U_0}(N\geq j).
\end{aligned}
$$

If the worst expected count is infinite, (84.30) is immediate. Otherwise both counts are almost surely finite. Without a mismatch the entire stopped transcripts, including the terminal estimates and seed if recorded, agree. The coupling inequality and monotone tail summation therefore imply

$$
\operatorname{TV}(\mathbb P_0,\mathbb P_1)
\leq q_A\sum_{j\geq1}\mathbb P_{U_0}(N\geq j)
=q_A\mathbb E_{U_0}N.
\tag{84.35}
$$

This treats private stopping and expected cost directly. For $\varepsilon<h/3$, assign each reported estimate to the nearer member of the fixed pair, with a fixed tie rule. The two $\varepsilon$-balls are disjoint; uniform accuracy makes both testing errors at most $\alpha$. Thus $\operatorname{TV}(\mathbb P_0,\mathbb P_1)\geq1-2\alpha$. Combining with (84.35) proves (84.30). A deterministic cap bounds worst expected count, and restricting packets to $f$ restricts the policy family, so the other stated lower bounds follow. $\square$

### 84.6. Precision obstruction retained from the exact antecedent

Theorem 82.1 and Proposition 82.8 give fixed $c_p,\varepsilon_p>0$ such that every uniformly accurate policy on $\mathcal C$ in the unrestricted-age experiment has

$$
\sup_{U\in\mathcal C}\mathbb E_UN
\geq\exp(c_p\varepsilon^{-1/\gamma}),\qquad0<\varepsilon<\varepsilon_p.
\tag{84.36}
$$

The class in (84.1) is exactly that antecedent's localized class. Every policy with ages in $[0,A]$ is a permitted unrestricted-age policy. Consequently (84.36) holds for every $A>0$, with the same constants, including arbitrary private causal packet selection and private stopping. The smooth pair used for (84.30) is only a subexperiment for a lower bound; it does not replace or shrink the class in Theorem 84.2.

### 84.7. Completion of the joint theorem with uniform quantifiers

Proof of Theorem 84.2, completed. Let

$$
A_0=\min\{1,(1-2\alpha)/h\}>0,
\qquad c=\min\{c_p,d^2\}>0.
\tag{84.37}
$$

For $0<A\leq A_0$, the prefactor in (84.30) is at least one. Combining (84.30) and (84.36) gives

$$
\sup_{U\in\mathcal C}\mathbb E_UN
\geq\max\{e^{c_p\varepsilon^{-1/\gamma}},e^{d^2/A}\}
\geq e^{c\max\{\varepsilon^{-1/\gamma},A^{-1}\}}.
$$

Choose $\varepsilon_0>0$ once, independently of $A$, small enough that for all $0<\varepsilon<\varepsilon_0$ the requirements of Proposition 84.5 hold, $\varepsilon<h/3$, $\varepsilon<\varepsilon_p$, and $\varepsilon^{-1/\gamma}\geq A_0^{-1}$. For $A>A_0$, the last condition gives $R=\varepsilon^{-1/\gamma}$, so (84.36) alone proves the same lower bound. Taking the infimum over all full-packet policies proves the lower for $N_{\rm exp}^{\mathcal F_{\rm all}}$. It therefore also holds for restricted-packet expected count and for both caps. Proposition 84.5 supplies one policy in the smallest family with deterministic cap $e^{C_*R}$, establishing all the upper bounds. Finally $N_{\rm exp}^{\mathcal F}\leq N_{\rm cap}^{\mathcal F}$ for either family. This proves (84.6) and its logarithmic formulation. $\square$

### 84.8. Sources, attribution and verification boundary

This is a `repo-derived` extension. Its published antecedents are Theorem 82.1 and Proposition 82.8 for causal expected-shot precision cost, Lemmas 83.3–83.5 for scalar access and the genuine finite-leaf reflection representation with local triangular inversion, and Lemma 83.6 for local Jackson approximation with globally signed data. The high-moment filter, deterministic bounded-age access, uniform constant selection and same-graph maximum-age testing proof are supplied explicitly above. No external literature priority or historical novelty claim is made.

The earlier joint note `heat-joint-maximum-age-minimax.txt` supplied the joint scale and linear cutoff; the companion `heat-fixed-maximum-age-upper.txt` supplied a fixed-$A$ upper construction. Both are preserved in the packet for attribution. The completed proof and supplied independent audit settle the whole-arc projection notation, the actual quantile weight, the first-index Borel fit and the uniform parameter order. The companion's sublinear cutoff is sufficient for its stated fixed-$A$ scope; it is not a restriction on Lemma 84.3 or on the joint result.

Production context: preparation was requested through the `consensus-rnd:sshx` implementation carrier and carried out serially by one Codex worker using `theory-volume-template` and `codex-theory-ingest` append framing. The supplied completed proof and its ordinary independent audit were the scientific inputs. This worker checked the exact local Git-object antecedent and rendered the append; no new review seat, Pro answer, delegated proof, blind-vote count or model-diversity claim is added. The supplied audit says APPROVE; this preparation is not a further independent mathematical verdict.

The untouched clean arc and $p_0$ retain their disjoint Dirichlet–Dirichlet spectra $\{\pi^2k^2:k\geq1\}$ and $\{\pi^2m^2/2:m\geq1\}$. Thus the exact labelled uniqueness setting is unchanged, with no additional exclusion for collisions involving the varying pendant. The physical signed reflection measure, including remote and singular reflected mass, is retained throughout; only its strict pre-reflection density is used locally.

Uniformity is in every $A>0$ and $0<\varepsilon<\varepsilon_0$ at fixed $\gamma,M,\alpha$, geometry and packet. The result counts fresh binary observations under a maximum age per shot. It makes no assertion about total evolution time, computational effort, numerical representation length, confidence tending to zero, varying geometry, or a larger unlocalized potential class. It is ordinary mathematical proof using the named antecedents, with no new Lean/kernel or experimental verification. The portability verifier checks byte identities, append preservation and line capacity; it does not certify the analytic or statistical theorems. Preparation has not performed source ingestion, ledger mutation, publication or official acceptance.

## 追加锚（本行以下为增补区）
