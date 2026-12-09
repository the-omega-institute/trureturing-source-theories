# Ordinary Petz marginal noise and boundary testing, continuation XVII

This volume continues the actual finite-dimensional ordinary Petz problem from [§§1025–1027](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_XVI.md#1025-schur-complement-variance-and-the-entropy-removed-by-flag-grouping). It uses natural logarithms and full trace norms. The proofs are repository-derived ordinary mathematics. The physical construction is due to the earlier repository proof in §948.5. This continuation derives its collective testing law. The numerical replay uses the actual marginal pair and is supplementary.

## 1028. Collective testing of the two-flag spectral-count witness

Let $C(d)$ denote the supremum of the squared full trace error of ordinary Petz recovery divided by the true data-processing loss for retained reference rank $d$. The explicit witness (948.41) already gives $C(d)\ge 4d-2$, hence $C(3)\ge10$. Its upper bounds and one-copy analysis appear in §§945–949. [Prior construction and one-copy optimum](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_XIII.md#948-scalar-stability-and-sharp-physical-constants-for-each-fixed-spectral-count)

Fix $d\ge2$ and $r\in(0,1)$. List the eigenvalues of its normalized retained reference as $q_j=r^{d-j}/\sum_i r^{d-i}$, put $Q=\operatorname{diag}(q_j)$, $v=d^{-1/2}(1,\ldots,1)$, and let $P=vv^*$. Take the symmetric matrix $K$ with every entry of its final row and column equal to $\sqrt d$ and all other entries zero. This relabels and rescales (948.41). With $X=\sqrt Q K\sqrt Q$ the two reference blocks are $(Q\pm\varepsilon X)/2$ and the source blocks are $P/2$. Take $0<\varepsilon<\|K\|^{-1}$. Put $w_\pm=\sqrt{Q\pm\varepsilon X}Q^{-1/2}v$ and $J_{ij}=\sqrt{q_i}K_{ij}/(\sqrt{q_i}+\sqrt{q_j})$. The Sylvester derivative gives $w_\pm=v\pm\varepsilon Jv+O_r(\varepsilon^2)$. The true loss satisfies $\Delta/\varepsilon^2\to E(r)>0$ by (948.43), with
$$
E(r)=\sum_i\int_0^\infty\frac{1}{q_i+t}
\left|\sum_j\frac{X_{ij}v_j}{q_j+t}\right|^2\,dt.
$$

**Theorem 1028.1 (Collective comparison with unequal flag probabilities).** For the pure source above, put $\zeta=\langle v,Kv\rangle$ and let $\xi_{\pm}$ be the modulus of the overlap of $v$ with the normalized returned flag vector $w_\pm/\|w_\pm\|$. Under the uniform source flag law, let $\sigma_j$ be the independent signs on $N$ copies. Define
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

**Corollary 1028.2 (Separated-spectrum testing law).** Set $L=d-1/2$. After the bounded-loss limit in Theorem 1028.1, sending $r\downarrow0$ gives the same expectation with normal variance $4\lambda L/d$, normal mean $-2\lambda L/d$, and $e^{-\lambda L(1-1/d)}$ in place of $e^{-\lambda b/E(r)}$.

*Proof.* Formula (948.43) gives $E(r)\to L$ in the displayed scaling and $\|Jv\|^2\to L^2$. Direct summation gives $\zeta=(2d-1)/\sqrt d$. Substitute in Theorem 1028.1. The normal variables may be coupled by the same centered standard normal, and their lognormal likelihoods have uniformly bounded second moments at fixed $\lambda$. Thus the expectations converge. $\square$

In the retained-rank-three product-source class, the spectral-count upper bound of §949 is twelve. The exact value remains open. [Finite upper bound](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_XIII.md#949-nontracial-product-sources-and-the-sharp-spectral-count-coefficient)

## 追加锚（本行以下为增补区）
