# Ordinary Petz marginal noise and boundary testing, continuation XVII

This volume continues the actual finite-dimensional ordinary Petz problem from [§§1025–1027](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_XVI.md#1025-schur-complement-variance-and-the-entropy-removed-by-flag-grouping). It uses natural logarithms and full trace norms. The proofs are repository-derived ordinary mathematics. The physical construction is due to the earlier repository proof in §948.5. This continuation derives its collective testing law. The numerical replay uses the actual marginal pair and is supplementary.

## 1028. Collective testing of the two-flag spectral-count witness

Let $C(d)$ denote the supremum of the squared full trace error of ordinary Petz recovery divided by the true data-processing loss for retained reference rank $d$. The explicit witness (948.41) already gives $C(d)\ge 4d-2$, hence $C(3)\ge10$. Its upper bounds and one-copy analysis appear in §§945–949. [Prior construction and one-copy optimum](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_XIII.md#948-exact-all-pole-reading-bounds-and-sharp-ordinary-petz-coefficients)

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

## 1029. Complex Schur comparison and entangled product decoding

Write $F(\rho,\sigma)=\|\sqrt\rho\sqrt\sigma\|_1$ for root fidelity. Use the two-band bridge of §§1025 and 1027, with $0<C\le c$, $T=C^{1/2}c^{-1/2}$ and $Y=\log c-\log C$. The full bridge overlap acts as $I$ on the upper band and $T$ on the lower band. A coarse source may be entangled across all retained sites. The logarithms are natural and the trace norm is unhalved. [Schur entropy split and decoder](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_XVI.md#1025-schur-complement-variance-and-the-entropy-removed-by-flag-grouping) · [Uniform finite matrix comparison](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_XVI.md#1027-sharp-finite-entropy-bound-for-the-matrix-schur-decoder)

**Theorem 1029.1 (Exact constants at a fixed spectrum).** For the distinct eigenvalues $c_i$ of $c$ form the matrices
$$
K_{ij}=\frac{r_{ij}}{\sinh r_{ij}},\qquad
S_{ij}=\frac{1}{1+e^{-r_{ij}}},\qquad
r_{ij}=\tfrac12\log(c_i/c_j).
$$
Use the continuous value one for $K_{ii}$. The exact least constant in $2(I-\operatorname{Re}T)\le\kappa(c)Y$, for all $0<C\le c$ at fixed $c$, is
$$
\kappa(c)=\mathbf1^*K^{-1}\mathbf1 .
$$
The exact least constant in
$$
|v^*(I-T)w|\le\alpha(c)\sqrt{v^*Yv}\sqrt{w^*Yw}
\tag{1029.1}
$$
for all such $C$ and all $v,w$ is $\alpha(c)=\|K^{-1/2}SK^{-1/2}\|$. In particular one eigenvalue gives $\alpha=1/2$. With two distinct eigenvalues, $\alpha(c)\le(1+\sqrt2)/2$, and this is the sharp uniform bound across two-point spectra.

*Proof.* Let $M=\sqrt c$, $D=M-\sqrt C$, and $B=c^{-1/2}(MD+DM)c^{-1/2}$. The identity $MD+DM=c-C+D^2$ implies $B\ge0$. The derivative identity $2\,\mathrm D\log_M[D]=\mathrm D\log_c[MD+DM]$ follows by differentiating $\log((M+tD)^2)=2\log(M+tD)$ at zero. The second resolvent identity yields the positive remainder
$$
Y=\mathrm D\log_c[MD+DM]
 +2\int_0^\infty(M+tI)^{-1}D(\sqrt C+tI)^{-1}D(M+tI)^{-1}\,dt.
$$
In a full eigenbasis the first term is $K\circ B$ and $I-T=S\circ B$, using each symbol at the appropriate spectral groups. In particular $B=2(I-\operatorname{Re}T)$. Since $\kappa(c)K\ge\mathbf1\mathbf1^*$, Schur multiplication gives the first bound.

For the second bound, expand $B=\sum_\ell u_\ell u_\ell^*$. On a term of this sum apply the norm inequality for $K^{-1/2}SK^{-1/2}$ to the two vectors obtained by multiplying entries of $v,w$ by $\overline{u_\ell}$. When eigenvalues repeat, sum the entries of each of these vectors within each equal-eigenvalue group before applying the inequality. Summing over $\ell$ and applying Cauchy–Schwarz gives $|v^*(S\circ B)w|\le\alpha(c)\sqrt{v^*(K\circ B)v}\sqrt{w^*(K\circ B)w}$. The matrix $K$ on distinct eigenvalues is positive definite because the functions $\sqrt{c_i}/(c_i+t)$ are linearly independent and have this Gram matrix in $L^2(dt)$.

For optimality choose one eigenvector per distinct eigenvalue and put $u_i=\sqrt{c_i}$ in these coordinates, zero in the other multiplicities. For $C=c-\varepsilon uu^*>0$ the first-order matrices on the chosen span are $Y=\varepsilon K+O(\varepsilon^2)$, $B=\varepsilon\mathbf1\mathbf1^*+O(\varepsilon^2)$ and $I-T=\varepsilon S+O(\varepsilon^2)$. Optimize the resulting quadratic or bilinear ratio, respectively. The small-loss squared full trace coefficient $4\kappa(c)$ is also reached in the physical bridge by using this rank-one perturbation in the signed two-flag model of §1026 and a real unit vector proportional to $K^{-1}\mathbf1$ on that span.

For two eigenvalues put $r=|r_{12}|>0$, $\gamma=r/\sinh r$ and $h=\tanh(r/2)/(2\sqrt{1-\gamma^2})$. In the sum and difference basis of $K$, the relative matrix has diagonal $(a,0)$ for $a=(1+\gamma)^{-1}$ and real off-diagonals $h,-h$ up to signs. Its norm is $(a+\sqrt{a^2+4h^2})/2$. Since $r\le2\sinh(r/2)$ we have $\gamma\le1/\cosh(r/2)$ and $h\le1/2$. Also $a\le1$. These bounds give the constant and become equalities in the limit $r\to\infty$. $\square$

**Proposition 1029.2 (Uniformity for every finite spectral count).** For each integer $k\ge1$, the supremum $A_k$ of $\alpha(c)$ over spectra with at most $k$ distinct eigenvalues is finite. It obeys $A_1=1/2$ and $A_2=(1+\sqrt2)/2$.

*Proof.* If the norm is unbounded, pass to a sequence with the same number of distinct ordered nodes $p_i=\tfrac12\log c_i$ and with each consecutive gap converging in $[0,\infty]$. Infinite limiting gaps split the nodes into groups. Inside each group subtract the first node and further group nodes with the same finite limit. In each coincident group apply the invertible Newton divided-difference congruence to both matrices. Its order-$a$ row acts on the first $a+1$ nodes of that group. The relative norm is invariant under simultaneous invertible congruence since it is the supremum of $|v^*Sw|$ with $v^*Kv=w^*Kw=1$.

The Hermite–Genocchi formula makes each transformed entry a weighted integral of the mixed derivative of its kernel over the two node intervals. Inside finite groups these entries converge to the corresponding derivatives divided by factorials. Across infinite gaps the $K$ entries converge to zero since every derivative of $r/\sinh r$ does so. The $S$ entries converge as well since its values have limits zero and one and all positive-order derivatives vanish at infinity. Each finite diagonal block of the limiting transformed $K$ is positive definite. Indeed the Fourier representation of $r/\sinh r$ with strictly positive logistic weight makes it the Gram matrix of the functions $(it)^a e^{ipt}/a!$ at the distinct limiting sites with their confluent orders. These exponential polynomials are linearly independent. A vanishing combination on the real line vanishes as an entire function, and restriction to an imaginary ray isolates the polynomial at each successive extreme frequency. Thus the transformed $K$ has a positive definite limit while the transformed $S$ has a finite limit. Their relative norms are bounded on the subsequence, a contradiction. $\square$

**Theorem 1029.3 (Additive entropy control for entangled coarse inputs).** Let two local decoder isometries $V_j,L_j$ have the Schur overlap $V_j^*L_j=I_h\oplus T_j$ at each site $j$, with lower penalty $Y_j$ extended by zero on the upper band. Direct sums over physical flags are permitted, with $\alpha_j$ the largest $\alpha(c)$ among the site's cells. For any joint coarse density $F$, write $y_j=\operatorname{Tr}(F Y_j)$ with $Y_j$ lifted to its site, and $u=\sum_j\alpha_j y_j$. The two joint decoded states obtained by tracing out the isometry ancillas satisfy
$$
F(\rho_V,\rho_L)\ge(1-u)_+,\qquad
\|\rho_V-\rho_L\|_1^2\le4\big(1-(1-u)_+^2\big)\le 8u .
\tag{1029.2}
$$
For physical product flag-grouping channels on fixed faithful two-band reference profiles, the true removed entropy tends to $x+\sum_j y_j$, with $x$ a joint data-processing loss for the diagonal Schur references and $x\ge0$.

*Proof.* Use $T_j$ here for the full local overlap, including its upper identity. Equation (1029.1) gives $I-T_j=Y_j^{1/2}B_jY_j^{1/2}$ with $\|B_j\|\le\alpha_j$ by inversion on the support of $Y_j$. Tensor telescoping expresses $I-\bigotimes_j T_j$ as a sum of local defects each multiplied by preceding overlap contractions on disjoint sites. Each summand pairs against $F$ with modulus at most $\alpha_j\operatorname{Tr}(FY_j)$ by moving $Y_j^{1/2}$ to both sides of $F$ and using norm duality. The overlap of two purifications made from one purification of $F$ is $\operatorname{Tr}(F\bigotimes_jT_j)$. The estimate on its real part, the pure-state trace formula, and partial trace give (1029.2).

For the entropy assertion, apply the local expansions of §1025 to the logarithms of the fine and coarse product references. The logarithm of a product is a sum of lifted logarithms. Each divergent $\log s_j$ term cancels since its local retained projection is preserved by the physical grouping. The terms with $A,S$ before grouping and $a,C$ after grouping give a single data-processing loss $x$ for the joint source, which permits correlations. These diagonal references may be normalized by the common trace before applying data processing. The remaining terms are the expectations of $\log c_j-\log C_j$ in the lower coarse blocks. This proves the stated split with arbitrary entangled sources. $\square$

**Corollary 1029.4 (Finite parameters with aggregate errors).** In the physical setting above let $d_{\mathbf s}$ be the true finite relative entropy removed by grouping. Let $\delta_j$ be the sum of operator norm errors in the two local log expansions of §1025, maximized over their cells on each side. Let $\tau_j=\|V_j^*L_{j,s_j}-V_j^*L_j\|$, where $L_{j,s_j}$ is the ordinary decoder isometry for the physical parameter and all isometries use the same flag and Kraus ancillas. Then (1029.2) holds for the exact finite ordinary decoder and the diagonal decoder with $u$ replaced by
$$
\max_j\alpha_j\left(d_{\mathbf s}+\sum_j\delta_j\right)+\sum_j\tau_j .
$$

*Proof.* The tensor log calculation gives $|d_{\mathbf s}-x-\sum y_j|\le\sum\delta_j$. Replacing each overlap by its finite-parameter counterpart costs at most $\sum\tau_j$ by telescoping contractions. Use the same purification argument. The local errors vanish for each fixed faithful profile. In a varying sequence with total positive removed loss, a loss-relative conclusion from this estimate uses $\sum_j(\delta_j+\tau_j)=o(d_{\mathbf s})$. $\square$


**Proposition 1029.5 (Perfect distinguishability at finite entropy).** A physical two-flag bridge with one upper and two lower directions can have orthogonal diagonal and ordinary outputs, including at finite positive band parameter with a faithful reference. Thus a strictly positive exponential lower bound in the bridge entropy cannot hold on the full loss range.

*Proof.* Take $c=\operatorname{diag}(1,4)$ and $G=\left(\begin{smallmatrix}1&7/5\\7/5&2\end{smallmatrix}\right)>0$. Scale $G$ by $\nu=\|c^{-1/2}G^2c^{-1/2}\|^{-1/2}$ and put $C=\nu^2G^2$. Then $0<C\le c$ and $c-C=hh^*$ has rank one. Indeed the largest eigenvalue reaches one after scaling, while the two eigenvalues differ by the nonzero off-diagonal. The real symmetric part of $G c^{-1/2}$ has both diagonal entries equal to one and off-diagonal $21/20$, hence is indefinite. It remains indefinite after scaling.

Use the faithful reference blocks
$$
B_\pm(s)=\frac{1}{2(1+s\operatorname{Tr}c)}
\begin{pmatrix}
1&\pm\sqrt s\,h^*\\
\pm\sqrt s\,h&sc
\end{pmatrix}.
$$
Their exact retained marginal is $\operatorname{diag}(1,sc)/(1+s\operatorname{Tr}c)$. On a real unit vector $v$ supported in the lower band the diagonal decoder appends the equal flag weights and leaves $v$ unchanged. The overlap of each conditionally normalized ordinary vector with $v$ is the same real quadratic form for the two flags, by upper sign symmetry. The matrix of this form converges to $\operatorname{Re}(\sqrt Cc^{-1/2})$ by the root calculation of §1025. At every sufficiently small positive $s$ the form remains indefinite. Choose a real unit lower-band vector $v_s$ on its zero level set. The two flags of the faithful reference have positive conditional weight one half under the ordinary return because their lower principal blocks are equal. Both returned pure states are orthogonal to the source on their flags. The source is supported by the faithful reference and the true loss is finite. This construction also gives zero overlap in the limiting bridge by using the zero level set of the limiting form. $\square$

## 追加锚（本行以下为增补区）
