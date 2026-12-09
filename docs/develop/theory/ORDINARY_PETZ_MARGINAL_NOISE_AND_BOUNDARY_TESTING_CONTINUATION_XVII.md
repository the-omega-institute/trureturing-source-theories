# Ordinary Petz marginal noise and boundary testing, continuation XVII

This volume continues the actual finite-dimensional ordinary Petz problem from [§§1025–1027](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_XVI.md#1025-schur-complement-variance-and-the-entropy-removed-by-flag-grouping). It uses natural logarithms and full trace norms. The proofs are repository-derived ordinary mathematics. Codex derived the physical construction and collective consequence. The numerical replay uses the actual marginal pair and is supplementary.

## 1028. Two flags attain the retained-dimension lower bound of four times dimension minus two

Let $C(d)$ denote the supremum of the squared full trace error of ordinary Petz recovery divided by the true data-processing loss for retained reference rank $d$.

**Theorem 1028.1 (Two physical flags and $C(d)\ge 4d-2$).** For every $d\ge2$, the ordinary Petz score of the actual partial trace over a two-dimensional classical environment can approach $4d-2$. A faithful joint reference and a product source suffice, and the source can also be made faithful. Thus $C(3)\ge10$.

*Proof.* Fix $r\in(0,1)$ and let $q_j=r^{d-j}/\sum_{i=1}^d r^{d-i}$, $Q=\operatorname{diag}(q_1,\ldots,q_d)$, $v=d^{-1/2}(1,\ldots,1)$ and $P=vv^*$. Define the real symmetric matrix $K$ by taking every entry of its final row and column equal to $\sqrt d$, with all others zero. Set $X=\sqrt Q K\sqrt Q$. The reference blocks are $B_\pm=(Q\pm\varepsilon X)/2$ and the source blocks are $A_\pm=P/2$. For $0<\varepsilon<\|K\|^{-1}$ the reference blocks are faithful, with sum $Q$ and total trace one. The actual source marginal is $P$.

The conditional returned vectors before their flag factor $1/\sqrt2$ are $w_\pm=\sqrt{Q\pm\varepsilon X}\,Q^{-1/2}v$. At fixed $r$, differentiating the square root by its Sylvester equation gives $w_\pm=v\pm\varepsilon Jv+O_r(\varepsilon^2)$, with
$$
J_{ij}=\frac{\sqrt{q_i}}{\sqrt{q_i}+\sqrt{q_j}}K_{ij}.
$$
The full trace residual satisfies $e/\varepsilon\to\|Jv v^*+v(Jv)^*\|_1=2\|Jv\|_2$. The last equality follows by writing the real vector $Jv$ as $a v$ plus an orthogonal vector. On their span the Hermitian matrix has diagonal $2a,0$ and the off-diagonal is the norm of the orthogonal vector. The same norm identity holds when that vector vanishes.

The true loss is $\Delta=\langle v,[\log Q-\tfrac12(\log(Q+\varepsilon X)+\log(Q-\varepsilon X))]v\rangle$. The weights $1/2$ cancel from the joint log comparison. The exact second resolvent identity and cancellation of the two linear terms show
$$
\frac{\Delta}{\varepsilon^2}\longrightarrow
E(r)=\sum_i\int_0^\infty\frac{1}{q_i+t}
\left|\sum_j\frac{X_{ij}v_j}{q_j+t}\right|^2\,dt .
$$
For fixed positive $Q$ and small $\varepsilon$, each perturbed resolvent is bounded by a constant times the unperturbed one. Dominated convergence therefore gives the displayed limit.

Write $x_j=q_j/q_d$, so $x_d=1$. The final row of $Jv$ tends to $d-1/2$, and for $i<d$ its row value is $\sqrt{x_i}/(1+\sqrt{x_i})\to0$. The final row of the entropy integral is the sum of $\sqrt{x_jx_l}G(x_j,x_l)$ over $j,l$, with $G$ the weighted resolvent kernel of (951.1). For $j<d$, substituting $s=x_j u$ in $x_jG(x_j,x_j)$ shows that this entry tends to one by dominated convergence. The last diagonal is $G(1,1)=1/2$. The off-diagonal entries are nonnegative and bounded above by the unweighted normalized logarithmic Gram entries $\sqrt{x_jx_l}(\log x_j-\log x_l)/(x_j-x_l)$, which vanish under the geometric separation. Each other row $i<d$ contributes only $x_i\int_0^\infty (x_i+s)^{-1}(1+s)^{-2}\,ds\to0$ by dominated convergence. Hence $E(r)\to d-1/2$. The ordered limits $\varepsilon\downarrow0$ then $r\downarrow0$ give $e^2/\Delta\to4d-2$, with positive finite losses along suitable finite choices.

Keeping the chosen faithful reference fixed, replace $P$ by $(1-\delta)P+\delta Q$ in both source flags. This preserves the product form and gives a faithful source, with continuity of the actual entropies and recovery at the original finite pair. The faithful scores approximate the stated limit. $\square$

**Corollary 1028.2 (Collective comparison with unequal flag probabilities).** For the pure source of Theorem 1028.1, put $\zeta=\langle v,Kv\rangle$ and let $\xi_{\pm}$ be the modulus of the overlap of $v$ with the normalized returned flag vector $w_\pm/\|w_\pm\|$. Under the uniform source flag law, let $\sigma_j$ be the independent signs on $N$ copies. Define
$$
L_N=\prod_{j=1}^N(1+\varepsilon\zeta\sigma_j),
\qquad
S_N=\prod_{j=1}^N \xi_{\sigma_j}^2.
$$
The exact equal-prior advantage is $\tfrac14\mathbb E\sqrt{(1+L_N)^2-4L_NS_N}$. At fixed $r$ and $N\Delta\to\lambda$ as $\varepsilon\downarrow0$, this tends to
$$
\frac14\mathbb E\sqrt{(1+e^Z)^2-4e^Z e^{-\lambda b/E(r)}},
\qquad
Z\sim\mathcal N\!\left(-\frac{\lambda\zeta^2}{2E(r)},\frac{\lambda\zeta^2}{E(r)}\right),
\qquad
b=\|Jv\|_2^2-\frac{\zeta^2}{4}.
$$
The normal law is the point mass at zero for zero variance.

*Proof.* The exact returned flag probability is $(1\pm\varepsilon\zeta)/2$ since $\|w_\pm\|^2=\langle v,(I\pm\varepsilon K)v\rangle$. Each conditional source is the same pure state. The norm of the difference of two pure states of masses $p,q$ and overlap $\xi$ is $\sqrt{(p+q)^2-4pq\,\xi^2}$. Apply this on each tensor flag and average under the uniform flag law.

Normalizing the vectors in the expansion of $w_\pm$ gives $\xi_\pm^2=1-\varepsilon^2 b+O_r(\varepsilon^3)$, with $a=\langle v,Jv\rangle=\zeta/2$ because $J+J^*=K$. Thus $S_N\to e^{-\lambda b/E(r)}$ uniformly over all strings. Taylor expansion of the classical log likelihood and the central limit theorem give $\log L_N\Rightarrow Z$. The second moments $\mathbb E L_N^2=(1+\varepsilon^2\zeta^2)^N$ remain bounded and the integrand is at most $1+L_N$. Uniform integrability gives the limit. $\square$

The construction uses $d$ retained directions and two physical flags throughout. It reaches the bound while all the retained directions are occupied by the source. For the rank-three product-source problem, the general spectral-count estimate of §949 gives the upper bound twelve. The exact rank-three value remains open. [Earlier spectral-count analysis and reciprocal row identity](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_XIII.md#949-nontracial-product-sources-and-the-sharp-spectral-count-coefficient)

## 追加锚（本行以下为增补区）
