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

## 1030. A moving profile with zero Schur budgets and a finite decoder error

**Theorem 1030.1 (A necessary finite-parameter contribution).** There is a faithful three-flag reference with actual retained marginal $Q_s=\operatorname{diag}(1,s)/(1+s)$ and a deterministic grouping into two flags, such that both Schur terms $x,y$ of §1025 vanish on every profile in the sequence. Along independent limits $s\downarrow0$ and $\varepsilon\downarrow0$ its true removed entropy $d_{s,\varepsilon}$ is positive and tends to zero. If $D_{s,\varepsilon}$ is the exact ordinary reference decoder and $F_\varepsilon$ is the compressed source, the ratio of $\|\rho_\varepsilon-D_{s,\varepsilon}(F_\varepsilon)\|_1$ to $\sqrt{d_{s,\varepsilon}}$ tends to a strictly positive finite number.

*Proof.* Write $\ell$ for the low basis vector and take $a_1=a_2=1/2$, $d_1=1/4$, $d_2=3/4$. Put
$$
 B_i=\begin{pmatrix}a_i&\varepsilon a_i\\\varepsilon a_i&d_i\end{pmatrix},
 \quad Q_g=B_1+B_2,\qquad
 S_i=d_i-\varepsilon^2a_i,\quad C=S_1+S_2,\quad
 \beta_i=S_i/C .
$$
The two tail reference blocks are $sB_i/[2(1+s)]$. The remaining reference is the pad $[\operatorname{diag}(1,s)-sQ_g/2]/(1+s)$. All are faithful for sufficiently small positive $s,\varepsilon$ by their determinants, and they sum to $Q_s$. The source has blocks $\beta_i|\ell\rangle\langle\ell|$ on the tail and zero on the pad. Merge the tail and retain the pad.

After normalizing the tail profiles by $Q_s^{-1/2}$ on both sides, the upper, off-diagonal and lower entries are respectively $sa_i/2$, $\varepsilon\sqrt{s}\,a_i/2$ and $d_i/2$. The common ratio of the off-diagonal to the upper entry gives zero Schur variance by (1025.1). The lower Schur block on flag $i$ is $S_i/2$. The diagonal-reference decoder therefore returns the original source exactly, and $x=y=0$ including the zero-source pad.

The actual ordinary decoder has conditional vectors $w_i(\varepsilon)=\sqrt{B_i}Q_g^{-1/2}\ell$, since the common tail scalar cancels. The Sylvester derivative of the square root gives
$$
 w_i(\varepsilon)=\sqrt{d_i}\,\ell+\varepsilon p_i h+O(\varepsilon^2),
 \qquad
 p_i=\frac{a_i}{\sqrt{a_i}+\sqrt{d_i}}-\frac{\sqrt{a_i}}2 ,
$$
where $h$ is the upper basis vector. Both $p_i$ are nonzero. The source flag weights are $d_i+O(\varepsilon^2)$. Thus the full trace reconstruction error is $2\varepsilon\sum_i\sqrt{d_i}|p_i|+O(\varepsilon^2)$.

By physical data processing the actual removed entropy is the difference of the fine and coarse relative entropies. Direct evaluation gives
$$
 d_{s,\varepsilon}=\sum_i\beta_i(\log\beta_i-\langle\ell,\log B_i\,\ell\rangle)
          +\langle\ell,\log Q_g\,\ell\rangle .
$$
It is independent of $s$ because the reference scalar cancels on the tail. Its value at zero is zero. At order $\varepsilon^2$ the changing weights contribute zero, since the log ratios at zero vanish and $\sum_i\beta_i=1$. The log resolvent identity gives coefficient $-a_i^2G_{a_i}(d_i,d_i)$ for the $i$th low reference log entry and $-1/2$ for the coarse one. Here $G_b(x,x)=\int_0^\infty[(b+t)(x+t)^2]^{-1}\,dt$. Consequently
$$
 \lim_{\varepsilon\downarrow0}\frac{d_{s,\varepsilon}}{\varepsilon^2}
 =\frac14G_1(1/2,1/2)+\frac34G_1(3/2,3/2)-\frac12
 =\log(27/16)-\frac12>0.
$$
For the last equality use $G_1(x,x)=(\log x-1+1/x)/(x-1)^2$. The strict inequality follows from $\log(27/16)>22/43>1/2$. Dividing the norm expansion by the square root of this loss gives the claim. All normalization cancellations are exact for finite parameters, so the two limits can be taken independently. $\square$

The example measures the finite reconstruction cost of the given grouping. It rules out replacing that cost by the profile-dependent limiting Schur budgets throughout moving profiles. The full uncompressed pair has a rank-one retained source and belongs to the retained-qubit product-source regime of §980. [Fixed-profile Schur split](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_XVI.md#1025-schur-complement-variance-and-the-entropy-removed-by-flag-grouping)

## 追加锚（本行以下为增补区）

## 1031. Entangled orthogonality with vanishing local entropy costs

The construction in this section was supplied by the independent Codex CLI reviewer of §1029. It gives the collective endpoint with an arbitrary entangled coarse source. The lower band has two dimensions at each site.

**Theorem 1031.1 (Bounded total loss and vanishing recovery fidelity).** There are product references and product flag groupings, with faithful finite local references, for which the maximum local removed entropy tends to zero, the true total removed entropy tends to $3\pi$, and the exact ordinary decode of the coarse source has root fidelity tending to zero with the original fine source. The full trace distance tends to two.

*Proof.* On the two-dimensional lower band set
$$
M=\begin{pmatrix}2&1\\1&1\end{pmatrix},\qquad
A_0=\begin{pmatrix}1&1\\0&2\end{pmatrix},\qquad
N_\varepsilon=(I-\varepsilon A_0)M.
$$
For $0<\varepsilon<1/2$, $N_\varepsilon$ is real symmetric with determinant $(1-\varepsilon)(1-2\varepsilon)$ and trace $3-5\varepsilon$. It is positive definite. The matrix $T_\varepsilon=I-\varepsilon A_0$ is a strict contraction. Indeed $A_0+A_0^*-\tfrac12 A_0^*A_0=\left(\begin{smallmatrix}3/2&1/2\\1/2&3/2\end{smallmatrix}\right)>0$. Thus $c=M^2$, $C=N_\varepsilon^2$ satisfy $0<C<c$ and $\sqrt Cc^{-1/2}=T_\varepsilon$.

Take a two-dimensional upper band and the two faithful signed reference flags
$$
 B_\pm(s)=\frac1{2(2+s\operatorname{Tr}c)}
 \begin{pmatrix}I_2&\pm\sqrt{s}\sqrt{c-C}\\
 \pm\sqrt{s}\sqrt{c-C}&sc\end{pmatrix}.
$$
Their Schur complements are $sC$ before normalization, and their actual retained marginal is $\operatorname{diag}(I_2,sc)/(2+s\operatorname{Tr}c)$. Erase the sign flag at each site. In the lower band the diagonal-reference decoder appends the uniform flag and preserves the input. The limiting ordinary decoder has the same flag weights and conditional isometries whose overlap with the diagonal decoder is $T_\varepsilon$ for either sign.

For $n\ge2$ sites use
$$
v_\pm=(1,\pm i)/\sqrt2,\qquad
\psi_n=(v_+^{\otimes n}+v_-^{\otimes n})/\sqrt2 .
$$
The fine source is the pure retained state $|\psi_n\rangle\langle\psi_n|$ with independent uniform environmental flags. The diagonal decoder exactly returns it. Every one-site marginal of the retained source is $I_2/2$ on the lower band. Thus the diagonal loss in §1029 is zero and each site contributes
$$
 y=-\log[(1-\varepsilon)(1-2\varepsilon)]
$$
to the limiting removed entropy, by the determinants of $M,N_\varepsilon$. The full collective root fidelity in the limiting model is $|z_n|$. Each flag string has the same weight under both states, and the conditional pure-state overlap is
$$
z_n=\langle\psi_n,T_\varepsilon^{\otimes n}\psi_n\rangle
 =\operatorname{Re}\bigl[(1-(3+i)\varepsilon/2)^n\bigr]
  +\operatorname{Re}\bigl[((1+i)\varepsilon/2)^n\bigr].
$$
The equality follows by evaluating the two diagonal and two cross matrix elements of $T_\varepsilon$ in the orthonormal pair $v_+,v_-$. Choose $\varepsilon=\pi/n$ for $n>2\pi$. Then $ny\to3\pi$, $y\to0$, and $z_n\to e^{-3\pi/2}\cos(\pi/2)=0$. The pure-state formula on each flag string gives full trace distance $2\sqrt{1-|z_n|^2}$.

At each finite $n$ choose a positive $s_n$ small enough that the physical errors in each site log expansion and decoder action are less than $n^{-2}$. Such a choice exists by the fixed-profile convergence and its finite-dimensional isometry representation. Tensor telescoping and the product log formula then make both total errors tend to zero. The true removed entropy of the finite physical experiment has the same limit. The local true losses differ from $y$ by at most the chosen log errors. The exact ordinary decode has the same limiting trace distance, hence its root fidelity tends to zero by the trace-distance and fidelity inequalities. $\square$

## 追加锚（本行以下为增补区）

## 1032. Finite ordinary reconstruction for entangled retained inputs

Use natural logarithms and full trace norm. The partial trace at site $j$ discards $E_j$ from $R_j\otimes E_j$. The faithful or supported reference is $B_j$, with actual retained reference $q_j=\operatorname{Tr}_{E_j}B_j$. All inverses use the retained support. The full reference and channel are the products of the physical local references and partial traces. The product ordinary decoder is denoted by $\mathcal R$. The source on the retained systems can be entangled, and its state is denoted by $F$ with one-site marginals $F_j$. Root fidelity is denoted by $\mathsf F$.

**Lemma 1032.1 (A conditional complex comparison at finite spectra).** For one site and an environment state $\tau$, let $\mathcal V(P)=P\otimes\tau$ and $\mathcal R_B$ be its exact ordinary decoder. For faithful $B,\tau,q$, there are fixed isometry lifts $V,L$ of these channels with overlap
$$
T=V^*L=\mathbb E_\tau[B^{1/2}(q\otimes\tau)^{-1/2}],
\qquad
Y=\mathbb E_\tau[\log(q\otimes\tau)-\log B],
\quad
\mathbb E_\tau(Z)=\operatorname{Tr}_E[(I\otimes\tau)Z].
$$
The matrix $Y$ is positive. For all complex retained vectors $v,w$,
$$
|v^*(I-T)w|\le\alpha(q)\sqrt{v^*Yv}\sqrt{w^*Yw},
\qquad
2(I-\operatorname{Re}T)\le\kappa(q)Y ,
\tag{1032.1}
$$
with the exact spectral expressions $\alpha,\kappa$ of §1029 available as constants. If the vectors are supported on a union of eigenspaces of $q$, only their distinct eigenvalues are used in the two constants. Moreover $\operatorname{Tr}(P Y)$ is the true local loss for the physical pair $P\otimes\tau,B$.

*Proof.* Diagonalize $\tau$ with eigenvectors $|\ell\rangle$ and weights $\tau_\ell$. The appending isometry uses the environment purification $\sum_\ell\sqrt{\tau_\ell}|\ell,\ell\rangle$. On the same added ancilla the ordinary recovery isometry uses Kraus matrices $B^{1/2}(q^{-1/2}\otimes|\ell\rangle)$. Summing their cross-products gives $T$ as stated. Both maps are isometries because $\operatorname{Tr}_E B=q$ and $\tau$ has trace one. Hence $\|T\|\le1$.

Write $D=q\otimes\tau$, $M=\sqrt D$, $N=\sqrt B$, and $G=M-N$. The second resolvent identity for the log difference gives
$$
\log D-\log B
= \mathrm D\log_D[MG+GM]
+2\int_0^\infty(M+tI)^{-1}G(N+tI)^{-1}G(M+tI)^{-1}\,dt .
$$
Indeed the derivative of $\log((M+tG)^2)=2\log(M+tG)$ identifies the linear term. The integral is positive even when $G$ is indefinite. Also $MG+GM=D-B+G^2$, and
$$
\mathbb E_\tau[D^{-1/2}(D-B)D^{-1/2}]
=q^{-1/2}(\operatorname{Tr}_E D-\operatorname{Tr}_E B)q^{-1/2}=0 .
$$
Consequently $X=\mathbb E_\tau[D^{-1/2}(MG+GM)D^{-1/2}]\ge0$. In the product eigenbasis of $q$ and $\tau$, the conditional expectation uses the same environment eigenvector on both sides of each entry. The eigenvalue ratios in the logarithmic and Sylvester divided differences reduce to the ratios of eigenvalues of $q$. This gives $Y\ge K(q)\circ X$ and $I-T=S(q)\circ X$ with the symbols of §1029. The positive rank-one decomposition and the complex matrix norm argument of that section yield (1032.1). For the restricted version take the principal matrices on the selected spectral groups. Finally the product logarithm and $\operatorname{Tr}_E(P\otimes\tau)=P$ give $\operatorname{Tr}(PY)=D(P\otimes\tau\Vert B)-D(P\Vert q)$. $\square$

**Theorem 1032.2 (Actual finite reconstruction with entangled retained input).** Put $\widetilde\rho=F\otimes\bigotimes_j\tau_j$ and define
$$
d_j=D(F_j\otimes\tau_j\Vert B_j)-D(F_j\Vert q_j),
\qquad u=\sum_j\alpha(q_j)d_j.
$$
Assume the local relative entropies are finite. The true loss of $\widetilde\rho$ against the product reference is exactly $\sum_j d_j$. For the ordinary return there is the bound
$$
\mathsf F(\widetilde\rho,\mathcal R(F))\ge(1-u)_+,\qquad
\|\widetilde\rho-\mathcal R(F)\|_1^2
\le4(1-(1-u)_+^2)\le8u.
\tag{1032.2}
$$
There is no assumption on the eigenvalues of the reference or on the number of sites. A common untouched quantum reference for the retained input is allowed. In one site the bound $\|\widetilde\rho-\mathcal R(F)\|_1^2\le4\kappa(q)d_1$ also holds.

*Proof.* The entropy identity follows by cancelling the entropy of $F$ in the two relative entropies and expanding the logarithms of the product references. For the overlap of purifications of the two states use $\operatorname{Tr}(F\bigotimes_jT_j)$ with the isometries of Lemma 1032.1. The bilinear estimate factors the local $I-T_j$ through $Y_j^{1/2}$ on both sides with intervening norm at most $\alpha(q_j)$. Tensor telescoping uses contractions on the remaining sites. Thus the deficit of the complex overlap has modulus at most $\sum_j\alpha(q_j)\operatorname{Tr}(F_jY_j)=u$. The pure-state trace formula and partial trace give (1032.2). The one-site real-part estimate instead gives $1-\operatorname{Re}\operatorname{Tr}(FT)\le\kappa(q)d_1/2$. The same estimates apply when an identity factor is present in the overlap. The entropy identity also cancels the joint entropy of the retained systems and untouched reference if the reference state for this factor is kept the same.

For singular data, restrict $q_j$ to its support and take a faithful environment state $\omega_j$. Smooth $B_j$ by mixing with $q_j\otimes\omega_j$ and smooth $\tau_j$ by the same proportion with $\omega_j$. This keeps $q_j$ fixed. The local fine entropies converge by joint convexity for the upper limit and lower semicontinuity for the lower limit. All ordinary decoders converge by square-root continuity and fixed retained inverse. Root fidelity and trace norm pass to the limit. $\square$

**Corollary 1032.3 (Global source correlations with product site marginals).** Let the actual fine source $\rho$ be arbitrary across all sites and suppose its one-site fine marginals obey $\rho_j=F_j\otimes\tau_j$. Here $F$ is its actual retained state. Put $b=D(\rho\Vert F\otimes\bigotimes_j\tau_j)$. Then its true loss decomposes as
$$
\Delta=b+\sum_j d_j,\qquad
\|\rho-\mathcal R(F)\|_1\le \sqrt{2b}+\sqrt{8\sum_j\alpha(q_j)d_j}.
\tag{1032.3}
$$
In particular, if each $q_j$ has at most $k$ distinct positive eigenvalues, the squared trace error is at most $(2+8A_k)\Delta$, with $A_k$ from §1029. The same conclusion holds when the local product pairs and the physical pairs have finite loss and $\sum_j\operatorname{Tr}[(\rho_j-F_j\otimes\tau_j)\log B_j]\le0$, with logs taken on the supports.

*Proof.* The product logs give the exact identity for arbitrary $\rho$
$$
\Delta=b+\sum_j d_j
-\sum_j\operatorname{Tr}[(\rho_j-F_j\otimes\tau_j)\log B_j].
$$
Indeed the relative entropy $b$ adds the entropy difference between $\rho$ and its product of the retained and separate environment marginals. The remaining terms read only the site marginals against the reference log. Under the first hypothesis the final sum vanishes, and under the second it has the sign needed to bound $b+\sum_j d_j$ by $\Delta$. Apply quantum Pinsker to $\rho$ and $\widetilde\rho$ and Theorem 1032.2 to $\widetilde\rho$ and $\mathcal R(F)$. Scalar Cauchy–Schwarz gives the squared estimate. All comparisons use the actual ordinary map for the product reference. $\square$


**Corollary 1032.4 (Sharp exponential comparison on scalar spectral sectors).** Suppose the support of each $F_j$ lies in one eigenspace of $q_j$. In the product-environment setting of Theorem 1032.2 one has
$$
\mathsf F(\widetilde\rho,\mathcal R(F))\ge \exp\!\left(-\tfrac12\sum_j d_j\right).
$$
The exponent $1/2$ is optimal, including with faithful references.

*Proof.* First use faithful $\tau,B$. Compress the local $T$ of Lemma 1032.1 to the active eigenspace of $q$ with eigenvalue $q_*>0$. This compression is $\widehat T=\sum_\ell \tau_\ell (q_*\tau_\ell)^{-1/2}P_*\langle\ell|\sqrt B|\ell\rangle P_*$ on that sector. It is positive definite there. Jensen's operator logarithm inequality for the weighted sum, then for the compression of $\sqrt B$ to the retained sector and fixed environment eigenvector, gives $\log\widehat T\ge-\widehat Y/2$ for the corresponding compression of $Y$. The source is supported on the tensor product of the sectors. Its purification overlap is $\operatorname{Tr}(F\bigotimes_j\widehat T_j)$, which is positive. Scalar Jensen for the spectral measure of the product gives a lower bound by $\exp(\sum_j\operatorname{Tr}(F_j\log\widehat T_j))\ge\exp(-\sum_j d_j/2)$. Smoothing as in Theorem 1032.2 extends the bound to the supported cases. For sharpness use a product reference $q\otimes\omega$ and an environment source pure in an eigenvector of $\omega$ of eigenvalue $\lambda>0$. The ordinary decoder appends $\omega$, the loss is $-\log\lambda$, and root fidelity is $\sqrt{\lambda}$. $\square$

The finite comparison here uses the physical marginal identity before the conditional Schur bound. It covers arbitrary changes of those spectra per site, as well as correlations across sites that obey the stated local condition. The signed interaction term identifies the remaining issue for arbitrary locally correlated states. [One-site spectral-count bound](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_XIII.md#949-nontracial-product-sources-and-the-sharp-spectral-count-coefficient) · [Complex Schur comparison](#1029-complex-schur-comparison-and-entangled-product-decoding)

## 追加锚（本行以下为增补区）
## 1033. Ordinary Petz recovery with diagonal flag references

Use natural logarithms and root fidelity $F(A,Y)=\|\sqrt A\sqrt Y\|_1$. Let $A=\bigoplus_i A_i$ be a qubit with classical environment flags and let the faithful reference be $B=\bigoplus_i\operatorname{diag}(q_0a_i,q_1b_i)$, where $(a_i)_i,(b_i)_i$ are positive probability vectors and $q_0+q_1=1$. Write $P=\sum_i A_i$, $z_i=(A_i)_{01}$, $z=P_{01}$, and let $\Delta=D(A\Vert B)-D(P\Vert\operatorname{diag}(q_0,q_1))$. The channel is the partial trace of the flag. The ordinary Petz return is $Y=\bigoplus_i Y_i$ with $Y_i=D_iPD_i$ and $D_i=\operatorname{diag}(\sqrt{a_i},\sqrt{b_i})$. The map is CPTP because $\sum_i D_i^2=I$.

**Proposition 1033.1 (A phase condition for ordinary recovery).** Assume $P>0$ and omit zero $A_i$ in the following sum. Set $f_i=F(A_i,Y_i)$ and $\theta_i=\tfrac12\log(a_i/b_i)$. Then
$$
F(A,Y)\ge e^{-\Delta/2}
+\sum_i \frac{1-\phi(\theta_i)}{f_i}\sqrt{a_i b_i}\,\operatorname{Re}(z\overline{z_i}),
\qquad \phi(x)=\frac{x}{\sinh x},\qquad \phi(0)=1.
$$
In particular, a nonnegative weighted sum suffices for the ordinary recovery inequality. Each contribution is nonnegative when the fine-block coherence has nonnegative real inner product with the retained coherence.

*Proof.* Theorem 2.1 of Junge, Renner, Sutter, Wilde and Winter and scalar Jensen give $e^{-\Delta/2}\le\int\beta_0(t)F(A,Y(t))\,dt$ for the actual rotated return at parameter $t/2$. Here $\beta_0(t)=\pi/[2(\cosh(\pi t)+1)]$. Its even Fourier transform is $\phi$ by substituting $u=e^{\pi t}$ and evaluating the resulting beta integral $\int_0^\infty u^{ix/\pi}(1+u)^{-2}\,du$. On each flag the modular phases of $\operatorname{diag}(q_0,q_1)$ cancel and the return coherence is multiplied by $e^{\pm i\theta_i t}$, with a common sign depending on the rotation convention. For positive two-by-two matrices $X,Z$, $F(X,Z)^2=\operatorname{Tr}(XZ)+2\sqrt{\det X\det Z}$ by the trace and determinant of $\sqrt X Z\sqrt X$. Rotation leaves the determinant and diagonal unchanged. Thus the squared block fidelity changes by $2\operatorname{Re}[(e^{\pm i\theta_i t}-1)\sqrt{a_i b_i}\,z\overline{z_i}]$. Faithfulness of $Y_i$ gives $f_i>0$ whenever $A_i\ne0$. Apply the upper square-root tangent at $f_i^2$, integrate using the even Fourier transform, and sum the block fidelities. [Junge–Renner–Sutter–Wilde–Winter, Theorem 2.1 and Remark 2.2](https://arxiv.org/abs/1509.07127v3)

**Theorem 1033.2 (Faithful two-flag violation with a diagonal reference).** Take $q_0=q_1=1/2$, $(a_1,b_1)=(2925,98)/10000$, $(a_2,b_2)=(1-a_1,1-b_1)$, and
$$
A_1=\frac1{100000}\begin{pmatrix}220&281\\281&359\end{pmatrix},
\qquad
A_2=\frac1{100000}\begin{pmatrix}3109&-12857\\-12857&96312\end{pmatrix}.
$$
These faithful density inputs to the actual rational partial-trace experiment satisfy
$$
0<\Delta<\frac{16403}{10^6},
\qquad F(A,Y)<\frac{991451}{10^6},
\qquad
2(1-F(A,Y))-\Delta>\frac{695}{10^6}.
$$
Consequently $F(A,Y)<e^{-\Delta/2}$ and the weighted phase sum of Proposition 1033.1 is strictly negative.

*Proof.* The source traces sum to one and the determinants of the two integer matrices are $19$ and $134131559$. The four diagonal entries of $B$ are positive and their sum is one. The physical retained reference is $I/2$. Write $(x_i,y_i,z_i)$ for the three independent entries of $A_i$ and $(p,q,z)$ for those of $P$. Cancellation of the common $\log(1/2)$ terms gives
$$
\Delta=\sum_i\operatorname{Tr}(A_i\log A_i)-\operatorname{Tr}(P\log P)
-\sum_i(x_i\log a_i+y_i\log b_i).
$$
The two exact fidelity terms are the positive roots of
$$
f_i^2=x_i p a_i+y_i q b_i+2 z_i z\sqrt{a_i b_i}
+2\sqrt{\det A_i\,\det P\,a_i b_i}.
$$
For the entropy trace of a block with entries $(x,y,z)$ use the two eigenvalues $(x+y\pm\sqrt{(x-y)^2+4z^2})/2$. All square-root bounds can be evaluated using rational bisection or integer square root on a fixed denominator. For logarithms, reduce the argument to $u$ in $[1,2]$ by powers of two. With $w=(u-1)/(u+1)$ use
$$
0\le\log u-2\sum_{j=0}^{m-1}\frac{w^{2j+1}}{2j+1}
\le\frac{2w^{2m+1}}{(2m+1)(1-w^2)}.
$$
Use $m=40$ and the same series for $\log 2$. For a nonnegative rational endpoint $a$, take $n=\lfloor\sqrt{\lfloor 2^{160}a\rfloor}\rfloor$ and bound its square root by $n/2^{80}$ and $(n+1)/2^{80}$. Round each interval operation outward on the $2^{-80}$ grid. Use the endpoint minima and maxima for interval products and use the appropriate endpoints for each monotone function. The resulting intervals, rounded outward to denominator $10^{12}$, are

| Quantity | Lower endpoint | Upper endpoint |
| --- | ---: | ---: |
| $\Delta$ | $0.016402126213$ | $0.016402126214$ |
| $F(A,Y)$ | $0.991450249510$ | $0.991450249511$ |
| $\Delta+2\log F(A,Y)$ | $-0.000770892336$ | $-0.000770892335$ |

The two one-sided bounds give the claimed rational gap. The inequality $1-\Delta/2\le e^{-\Delta/2}$ now yields the exponential violation.

**Corollary 1033.3 (A faithful conditional-mutual-information violation at arbitrarily small loss).** Use the same $A,B$, and add a classical two-valued label $L$. For every $0<\epsilon\le10^{-6}$, take the joint source
$$
\Omega_{LRE}=\epsilon |1\rangle\langle1|_L\otimes A+
(1-\epsilon)|0\rangle\langle0|_L\otimes B_\epsilon,\qquad
B_\epsilon=\frac{B-\epsilon A}{1-\epsilon}.
$$
Here $R$ is the retained qubit and $E$ is the discarded classical flag. This is a faithful three-qubit state, classical on both $L$ and $E$. Its actual ordinary Petz recovery of $E$ from $R$ satisfies
$$
2\bigl(1-F(\Omega,(\operatorname{id}_L\otimes\mathcal R_B)(\Omega_{LR}))\bigr)
> I(L:E\mid R)_\Omega>0 .
$$
In particular the ordinary exponential fidelity bound fails along a sequence with conditional mutual information tending to zero and a fixed faithful diagonal reference $B$.

*Proof.* The $RE$ marginal is exactly $B$, whose least eigenvalue is $49/10000$. Since $A\le I$, $B_\epsilon$ is a faithful density matrix in the indicated range. Expanding the relative entropy on the two labels before and after the trace gives
$$
I(L:E\mid R)_\Omega=\epsilon\Delta+(1-\epsilon)\Delta_\epsilon,
$$
where $\Delta_\epsilon$ is the genuine relative-entropy loss of the pair $(B_\epsilon,B)$. Thus it is positive. Put $Y_\epsilon=\mathcal R_B(\operatorname{Tr}_E B_\epsilon)$. The joint root fidelity is exactly $\epsilon F(A,Y)+(1-\epsilon)F(B_\epsilon,Y_\epsilon)$. Its linear deficit is bounded below by $2\epsilon(1-F(A,Y))$.

For two faithful density matrices $M,B$, scalar Jensen gives $D(M\Vert B)\le\log\operatorname{Tr}(M^2 B^{-1})$. Apply Jensen to $\log(m_i/b_j)$ with weights $m_i|\langle u_i,v_j\rangle|^2$ from the two eigenbases. Using $\log(1+x)\le x$ and expanding the trace at $M=B$, we obtain $D(M\Vert B)\le\operatorname{Tr}((M-B)^2 B^{-1})$. Therefore
$$
(1-\epsilon)\Delta_\epsilon
\le\frac{\epsilon^2}{1-\epsilon}
  \frac{\operatorname{Tr}((B-A)^2)}{\lambda_{\min}(B)}
\le\frac{2\epsilon^2}{(1-\epsilon)(49/10000)}
<\epsilon\,\frac{409}{10^6}.
$$
The first inequality also uses nonnegativity of the retained relative entropy. The second uses $\operatorname{Tr}(A^2),\operatorname{Tr}(B^2)\le1$ and $\operatorname{Tr}(AB)\ge0$. The last bound follows by substituting $\epsilon=10^{-6}$ in the increasing coefficient. Compare with the gap $695/10^6$ of Theorem 1033.2. The same estimate gives $I(L:E\mid R)\to0$.

Theorem 983.4 already gives a two-flag violation for a product source with coherent reference blocks. Theorem 1033.2 locates the loss of the phase condition when the full reference is diagonal and the fine source carries opposite phases. The conditional-mutual-information conclusion uses two classical ends and an actual fixed diagonal $RE$ marginal. Bhattacharya's general ordinary recovery counterexample in §3 of the published version uses diagonal pinching with an off-diagonal reference. [Theory §983](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_XV.md#983-source-sensitive-finite-recovery-and-a-flagged-obstruction-beyond-the-collapse-window) · [Bhattacharya, arXiv:2309.02074v4](https://arxiv.org/abs/2309.02074v4)

## 追加锚（本行以下为增补区）
## 1034. A half-area ordinary Petz guarantee for pure qubits

Bhattacharya's question following Theorem 4 asks for a lower bound on the Bloch-sphere measure of pure inputs satisfying equation (4) for computational-basis pinching and a fixed faithful qubit reference. The same question for any orthonormal pinching basis is unitarily equivalent. Use natural logarithms, root fidelity, and area normalized to one. [Bhattacharya, arXiv:2309.02074v4, §3](https://arxiv.org/abs/2309.02074v4)

**Theorem 1034.1 (At least half the pure inputs satisfy the ordinary recovery bound).** Let $B$ be any faithful qubit state and fix any orthonormal basis for diagonal pinching $\Phi$. Let $\mathcal R$ be the ordinary Petz map for $B,\Phi$. The pure qubit states $A$ with
$$
-2\log F(A,\mathcal R(\Phi(A)))\le D(A\Vert B)-D(\Phi(A)\Vert\Phi(B))
$$
have normalized Bloch-sphere area at least $1/2$. If $B$ is scalar or commutes with the pinching basis projections, the area is one. Otherwise let $u_3$ be the component of the first pinching projection's Bloch vector along the reference eigenaxis. The area is at least $1-|u_3|/2$.

*Proof.* Write $J$ for the first pinching projection, $p=\operatorname{Tr}(AJ)$ and $a=\operatorname{Tr}(BJ)$. The actual ordinary return is
$$
Y=B^{1/2}\left[\frac pa J+\frac{1-p}{1-a}(I-J)\right]B^{1/2}.
$$
The two pinched matrices commute, so the rotated return is $Y(t)=B^{\pm it/2}Y B^{\mp it/2}$ at the parameter used in the averaged recovery theorem. Let $\lambda_\pm$ denote the reference eigenvalues in decreasing order, and put $\omega=\frac12\log(\lambda_+/\lambda_-)$. For pure $A$, $F(A,Y(t))^2=\operatorname{Tr}(A Y(t))$. In the reference eigenbasis the change in the squared root fidelity is therefore
$$
F(A,Y(t))^2-F(A,Y)^2
=2\operatorname{Re}[(e^{\pm i\omega t}-1)Y_{+-}\overline{A_{+-}}].
$$
Let $\Delta=D(A\Vert B)-D(\Phi(A)\Vert\Phi(B))$. Theorem 2.1 of Junge, Renner, Sutter, Wilde and Winter and Jensen give $e^{-\Delta/2}\le\int \beta_0(t)F(A,Y(t))\,dt$. Cauchy–Schwarz bounds the last integral by $\bigl(\int\beta_0(t)F(A,Y(t))^2\,dt\bigr)^{1/2}$. The even Fourier transform $\phi(\omega)=\omega/\sinh\omega$ from Proposition 1033.1 lies in $(0,1]$. Thus $\operatorname{Re}(Y_{+-}\overline{A_{+-}})\ge0$ suffices for the ordinary bound. When $B$ is scalar, rotation is the identity. [Junge–Renner–Sutter–Wilde–Winter, arXiv:1509.07127v3, Theorem 2.1](https://arxiv.org/abs/1509.07127v3)

For the remaining references write $B=(I+r\sigma_3)/2$, $J=(I+u\cdot\sigma)/2$ and $A=(I+n\cdot\sigma)/2$ in the reference eigenbasis, with $0<r<1$, $|u|=|n|=1$, and $\sigma$ the Pauli matrices. Set $v=(u_1,u_2,0)$ and $h=r u_3$. From the formula for $Y$,
$$
Y_{+-}=\sqrt{\lambda_+\lambda_-}\frac{p-a}{a(1-a)}J_{+-},\qquad
4\operatorname{Re}(J_{+-}\overline{A_{+-}})=n\cdot v,\qquad
2(p-a)=u\cdot n-h.
$$
Thus all $n$ with $(u\cdot n-h)(v\cdot n)\ge0$ satisfy the ordinary bound. If $v=0$, the condition holds everywhere and the pinching basis diagonalizes $B$.

For $v\ne0$ let $X=u\cdot n$ and $Z=v\cdot n$ for uniform $n$ on the sphere. The coordinate $X$ is uniform on $[-1,1]$. Conditional on $X=x$, the latitude is a uniformly measured circle and
$$
Z=|v|^2x+|v|\,|u_3|\sqrt{1-x^2}\cos\vartheta,
\qquad \vartheta\ \text{uniform on }[0,2\pi).
$$
In particular at $x>0$ at least half the points have $Z\ge0$. The antipodal map reverses both $X$ and $Z$. Pair the latitudes $x,-x$ for $0<x<1$. If $x>|h|$, the two signs of $X-h$ are positive and negative, respectively, and at least half of each paired latitude qualifies. If $x<|h|$, the signs agree, so each antipodal pair contains a qualifying point. Threshold latitudes have measure zero. Integration yields area at least $1/2$.

When $x>|u_3|$, the displayed formula gives $Z>0$ at every point of the positive latitude. Since $|h|\le |u_3|$, both paired latitudes qualify everywhere. This band has area $1-|u_3|$, and the remainder contributes at least half its area. This proves $1-|u_3|/2$. $\square$

The proof uses the actual ordinary Petz return throughout and the ensemble of all pure qubits in the original question. The lower bound allows arbitrarily ill-conditioned faithful references. The optimal universal area and publication priority remain open here.

## 追加锚（本行以下为增补区）
## 1035. An ordinary Petz bound from a reversible finite Markov chain

This result transfers from pure-state pinching in §1034 to a finite reference whose logarithm has nonnegative off-diagonal entries in the pinching basis. The stochastic functional below uses the actual pure source.

**Theorem 1035.1 (A finite Markov proof and spectral remainder).** Let $B$ be a faithful density matrix and $\Phi$ the rank-one diagonal pinching in a fixed orthonormal basis. Suppose that in this basis $L=\log B$ is real with $L_{ij}\ge0$ for $i\ne j$, and $A=|\psi\rangle\langle\psi|$ with a real unit vector having coordinates $\psi_i>0$. Let
$$
p_i=\psi_i^2,\qquad a_i=B_{ii},\qquad V_i=\frac{(L\psi)_i}{\psi_i}.
$$
Define a continuous-time Markov chain with generator $K_{ij}=L_{ij}\psi_j/\psi_i$ for $i\ne j$ and $K_{ii}=-\sum_{j\ne i}K_{ij}$. It is reversible for $p$. Write $T=1/2$, $U=\int_0^T V(X_s)\,ds$, and $\delta=T(\max V-\min V)$. For the actual ordinary Petz return $Y$ and actual entropy loss $\Delta$,
$$
\Delta+2\log F(A,Y)
\ge e^{-\delta}\sum_i p_i\,\operatorname{Var}_i(U)
=e^{-\delta}\langle V,H_T(-K)V\rangle_p ,
$$
where $H_T(0)=0$ and
$$
H_T(\lambda)=\frac{2\lambda T-3+4e^{-\lambda T}-e^{-2\lambda T}}{\lambda^2}
\qquad (\lambda>0).
$$
In particular $F(A,Y)\ge e^{-\Delta/2}$. This fidelity bound extends to nonnegative real unit vectors by continuity.

*Proof.* If $D_\psi=\operatorname{diag}(\psi_i)$, then $D_\psi^{-1} L D_\psi=K+\operatorname{diag}(V)$. Detailed balance is $p_iK_{ij}=L_{ij}\psi_i\psi_j=p_jK_{ji}$. The finite-state Feynman–Kac equation, obtained from the first jump or the generator of the weighted expectation, gives
$$
u_i=\frac{(B^{1/2}\psi)_i}{\psi_i}
=\mathbb E_i \exp(U)>0.
$$
The actual ordinary recovery is $B^{1/2}\operatorname{diag}(p_i/a_i)B^{1/2}$. Since $A$ is pure, $F(A,Y)^2=\sum_i p_i (p_i/a_i)u_i^2$. On the other hand $\Delta=-\langle\psi,L\psi\rangle-\sum_i p_i\log(p_i/a_i)$. Jensen's inequality for the logarithm gives
$$
\Delta+2\log F(A,Y)
\ge 2\sum_i p_i(\log \mathbb E_i e^U-\mathbb E_i U).
$$
Here stationarity gives $\sum_i p_i\mathbb E_i U=T\sum_i p_i V_i=T\langle\psi,L\psi\rangle$. For each initial state put $g_i(s)=\log\mathbb E_i e^{sU}$. On $0\le s\le1$ the tilted probability has density at least $e^{-\delta}$ relative to the original one. Using the variational formula for variance, $g_i''(s)=\operatorname{Var}_{i,s}(U)\ge e^{-\delta}\operatorname{Var}_i(U)$. The integral Taylor formula for $g_i(1)-g_i'(0)$ proves the variance bound.

For the spectral identity, the stationary two-time moment is $\langle V,e^{|t-s|K}V\rangle_p$. The average of the product of the two initial-state conditional means equals $\langle V,e^{(t+s)K}V\rangle_p$ by reversibility. Integrate their difference over $[0,T]^2$ and apply the spectral theorem to the nonnegative self-adjoint operator $-K$. At each eigenvalue the integral is $\int_0^T\int_0^T (e^{-\lambda|t-s|}-e^{-\lambda(t+s)})\,ds\,dt$, giving the displayed $H_T$. It vanishes at zero and is positive for every $\lambda>0$ because the integrand is positive when both times are positive. Positive vectors approximate any nonnegative unit vector and both $\Delta$ and $F$ are continuous for the fixed faithful reference. $\square$

**Corollary 1035.2 (Exact equality and a graph specialization).** Under the positive-coordinate assumptions, equality $F(A,Y)=e^{-\Delta/2}$ holds precisely when $V$ is constant on each connected component of the undirected graph of positive $L_{ij}$ and $p_i e^{V_i}/a_i$ is independent of $i$. For an irreducible $L$ this means $L\psi=\lambda\psi$ and $p_i=a_i$ for every $i$. If $B=e^{\gamma M}/\operatorname{Tr}(e^{\gamma M})$, where $M$ is the adjacency matrix of a connected finite simple graph and $\gamma>0$, take $\psi$ uniform. The chain is the continuous-time walk with rate $\gamma$ along edges. A nonregular graph gives strict inequality with a quantitative remainder determined by the spectral measure of its degree vector for the graph Laplacian. For a regular graph equality also requires all diagonal entries of $e^{\gamma M}$ to coincide.

*Proof.* If equality holds, the spectral variance bound forces $V\in\ker K$ since $H_T$ is positive on the other eigenvalues. The Dirichlet form of $K$ identifies its kernel with functions constant on each component. Conversely this condition makes $U=T V_i$ deterministic at each initial state. The only remaining gap is the Jensen logarithm of a positive weighted average of $p_i e^{V_i}/a_i$, which vanishes precisely when those scalars coincide. In a connected component the equation for $V$ is $L\psi=\lambda\psi$. If there is just one component, normalization makes $p_i/a_i$ constant precisely when it is one. For the graph reference, $L=\gamma M-\log(\operatorname{Tr}e^{\gamma M})I$, so $V_i$ is $\gamma$ times the degree minus the common scalar. The specialization follows. $\square$

**Proposition 1035.3 (A direct criterion and the sharp qubit phase range).** The ordinary bound of Theorem 1035.1 holds for a nonnegative pure source if $S=B^{1/2}$ is entrywise nonnegative in the pinching basis. For a faithful qubit gauged so that $B_{01}\ge0$, it holds for every source $\psi=(\sqrt{x},e^{i\varphi}\sqrt{1-x})$ with $\cos\varphi\ge0$. For every fixed $\cos\varphi<0$ there exist a faithful qubit reference and $x=1/2$ with strict failure.

*Proof.* For $\psi_i>0$ put $D=\operatorname{diag}((S\psi)_i/\psi_i)$. For a real vector $z$ the form of $D-S$ is the sum over $i<j$ of
$$
S_{ij}\left(\sqrt{\psi_j/\psi_i}\,z_i-\sqrt{\psi_i/\psi_j}\,z_j\right)^2.
$$
Thus $D\ge S>0$ and $\log D\ge\log S$. Jensen in the same ordinary fidelity formula gives $\log F(A,Y)^2\ge D(p\Vert a)+2\langle\psi,\log D\,\psi\rangle$. Since $2\log S=\log B$, this gives the bound. Continuity permits zero coordinates.

For a qubit with $B_{01}\ge0$, $S$ is entrywise nonnegative by the explicit formula $S=(B+\sqrt{\det B}\,I)/\sqrt{1+2\sqrt{\det B}}$. At $\cos\varphi=0$, each squared coordinate of $S\psi$ is at least $p_i S_{ii}^2$, and $\log S_{ii}\ge(\log S)_{ii}$ by scalar spectral Jensen. The cross term of $\langle\psi,\log S\,\psi\rangle$ vanishes. Thus Jensen again gives $\log F^2\ge-\Delta$ at this phase. At fixed populations $F^2$ is positive affine in $\cos\varphi$ and $\Delta$ is affine because $B$ and $S$ are real. Hence the gap $\Delta+\log F^2$ is concave in $\cos\varphi$ and the two endpoint bounds imply it everywhere on $[0,1]$.

For sharpness fix $a\ne b>0$ with $a+b=1$ and let $B(c)=\left(\begin{smallmatrix}a&c\\c&b\end{smallmatrix}\right)$ for small $c\ge0$. At $x=1/2$ the gap at $c=0$ is zero. Differentiating $\log B$ at the diagonal matrix gives off-diagonal divided difference $(\log a-\log b)/(a-b)$. Differentiating $S^2=B$ gives off-diagonal derivative $1/(\sqrt a+\sqrt b)$. The actual return is $S\operatorname{diag}(1/(2a),1/(2b))S$. Its off-diagonal derivative at zero is $1/(2\sqrt{ab})$, and its diagonal derivative is zero. As $F^2=1/2$ at zero, the gap derivative is
$$
\cos\varphi\left(\frac1{\sqrt{ab}}-\frac{\log a-\log b}{a-b}\right).
$$
The coefficient in parentheses is positive since, for $q=\tfrac12\log(a/b)\ne0$, the divided difference equals $(q/\sinh q)/\sqrt{ab}$. This proves strict failure for sufficiently small positive $c$ at every phase with negative cosine. $\square$

The direct nonnegative-square-root argument and the constructive qubit phase criterion were supplied by the independent Codex CLI audit of §1034. The Markov proof gives an additional conditional-variance remainder on the subclass with nonnegative off-diagonal logarithm.

**Corollary 1035.4 (The universal area is strictly larger than one half).** The infimum of the success areas in Theorem 1034.1 over faithful qubit references is strictly greater than $1/2$.

*Proof.* At a faithful nondiagonal reference the constructive hemisphere succeeds, and the spectral Jensen step at $\cos\varphi=0$ is strict for every $0<x<1$ because neither pinching basis vector is an eigenvector. Consequently the strict success set has area greater than $1/2$ by continuity across the boundary of that hemisphere. At a diagonal reference the gap is $-x\log x-(1-x)\log(1-x)+\log(x^2+(1-x)^2)$, positive off the three population values $0,1/2,1$ by strict scalar Jensen. Thus for a sequence converging to a faithful reference, Fatou gives a lower limit of success areas greater than $1/2$.

It remains to consider a sequence of faithful references converging to a rank-one state. If both limiting diagonal entries are positive, the actual ordinary return converges to that rank-one state for each source, by the formula for $Y$ in Theorem 1034.1. The true loss diverges except on the limiting reference ray because the fine loss diverges and the pinched loss stays bounded. The limiting fidelity is positive off the orthogonal ray. Thus the lower limit of the areas is one.

For a diagonal rank-one limit, exchange pinching coordinates if needed and gauge $B_{01}\ge0$. Write $B_{11}=b\to0$ for the smaller diagonal entry in zero-based indices and let $\lambda$ be the least eigenvalue. Pass to a subsequence with $\lambda/b\to u\in[0,1]$. The eigenprojection $E_\lambda$ obeys $\|E_\lambda-|1\rangle\langle1|\|=O(\sqrt b)$ by the two-by-two spectral projection formula and $|B_{01}|\le\sqrt{b(1-b)}$. For a pure input with first population $x\in(0,1)$, this gives the exact asymptotic identity
$$
\Delta= -x\log x-(1-x)\log(1-x)
       +\langle\psi,E_\lambda\psi\rangle\log(b/\lambda)+o(1).
$$
Indeed the coefficient of $\log b$ left after regrouping the fine and pinched losses is $(1-x)-\langle\psi,E_\lambda\psi\rangle$, which is $O(\sqrt b)$. The term from the largest eigenvalue and that from the largest diagonal entry both tend to zero. If $u=0$, then the loss diverges. The explicit square-root formula shows that the normalized columns of $B^{1/2}$ converge to $|0\rangle$ and $(\sqrt{1-u},\sqrt u)^{\mathsf T}$. Thus the limiting squared fidelity is
$$
f_u^2=x^2+(1-x)\left|\sqrt{(1-u)x}+e^{i\varphi}\sqrt{u(1-x)}\right|^2.
$$
It is at least $x^2>0$. If $u>0$ and $\cos\varphi\ge0$, then $f_u^2\ge x^2+u(1-x)^2\ge x^x[u(1-x)]^{1-x}$ by weighted arithmetic–geometric mean. The final expression equals the exponential of minus the limiting loss. When $0<u<1$ an omitted positive term makes this inequality strict even at the boundary phase. This gives a strict success set of area greater than $1/2$, since it includes a patch across that boundary. If $u=1$ the limiting diagonal formula succeeds strictly almost everywhere. Fatou again gives a lower limit greater than $1/2$. If the claimed infimum were $1/2$, a sequence of references with areas converging to $1/2$ would admit a subsequence of one of the preceding types by compactness. All types contradict that limit. $\square$

The constructive phase proof and the boundary analysis are from the independent Codex CLI audit of §1034. The compactness argument supplies a strict surplus whose size is left open.

## 追加锚（本行以下为增补区）
## 1036. An explicit uniform surplus in the pure-qubit area problem

**Theorem 1036.1 (A numerical universal area bound).** In the original pure-qubit pinching problem of Theorem 1034.1 the normalized area satisfying the ordinary Petz inequality is at least $1/2+10^{-4}$ for every faithful reference. [Bhattacharya, arXiv:2309.02074v4, §3, the question following Theorem 4](https://arxiv.org/abs/2309.02074v4)

*Proof.* The commuting reference gives full area. Otherwise permute and gauge the pinching basis so that $B=\bigl(\begin{smallmatrix}a&c\\c&b\end{smallmatrix}\bigr)$ with $a\ge b>0$ and $c>0$. Write the largest eigenvalue as $\lambda_+$ and the smallest as $\lambda_-$. Its largest eigenvector is $(\sqrt{1-h^2},h)$ for $0<h\le1/\sqrt2$. The projection of the pinching axis onto the reference eigenaxis has magnitude $1-2h^2$, so Theorem 1034.1 already gives area $1/2+h^2$. This proves the claim when $h\ge1/100$.

Let $h\le1/100$ and let the pure input have first population $x\in[7/8,9/10]$, with arbitrary phase. Put $q=1-x$, let $E_-$ be the smaller-eigenvalue projection of $B$, and put $e=\langle\psi,E_-\psi\rangle$. The actual entropy loss obeys the exact identity
$$
\Delta=H(x)+x\log(a/\lambda_+)+(e-q)\log(\lambda_+/b)+e\log(b/\lambda_-),
\qquad H(x)=-x\log x-q\log q .
$$
Here $\|E_--|1\rangle\langle1|\|=h$, hence $|e-q|\le h$. Also $a\ge\lambda_+(1-h^2)$, $b\ge\lambda_+h^2$, and $\lambda_-\le b\le\lambda_+$. It follows that
$$
\Delta\ge H(x)+\log(1-h^2)+2h\log h .
$$
These estimates apply even when $\lambda_-$ is arbitrarily small.

Write $S=B^{1/2}$. The actual squared root fidelity is $\sum_i(p_i/a_i)|(S\psi)_i|^2$ where $(p_0,p_1)=(x,q)$ and $(a_0,a_1)=(a,b)$. Since $|S_{01}|\le h$ by its two-eigenvalue formula and $a\ge1/2$, we have $S_{01}/\sqrt a\le\sqrt2 h$ and $S_{00}/\sqrt a\ge\sqrt{1-2h^2}$. Retaining the first term and using the reverse triangle inequality gives
$$
F\ge x\left(\sqrt{1-2h^2}-\sqrt{2q/x}\,h\right)\ge x(1-3/500).
$$
The last step uses $q/x\le1/7$, $\sqrt{2/7}<4/7$, and $\sqrt{1-2h^2}\ge1-2h^2$.

On this population interval, $H(x)+2\log x$ is concave and both endpoints exceed $108/1000$. For a direct check use
$$
-\log(1-u)\le u+\frac{u^2}{2(1-u)},\qquad
\log2>\frac{56}{81},\qquad \log(5/4)>\frac29.
$$
The two endpoint lower bounds are $(3/8)(56/81)-(9/8)(1/8+1/112)>108/1000$ and $(3(56/81)+2/9)/10-(11/10)(1/10+1/180)>108/1000$. The logarithm bounds follow by summing the positive series in $(x-1)/(x+1)$. In the entropy and fidelity errors,
$$
-\log(1-h^2)<\frac1{9000},\qquad
-2h\log h<\frac{93}{1000},\qquad
-2\log(1-3/500)\le\frac6{497}.
$$
The middle bound uses monotonicity up to $1/100$ and $\log100<93/20$. For the latter, $\log100=6\log2+2\log(5/4)$, and the same series with the geometric remainder gives $\log2<694/1000$ and $\log(5/4)<225/1000$. The three error upper bounds sum to less than $106/1000$. Hence $\Delta+2\log F>0$ throughout the entire strip of populations.

By Proposition 1035.3 the constructive half-plane already supplies a full hemisphere. The extra half of the strip contributes normalized area $(9/10-7/8)/2=1/80$ because the population is uniform and the phase is uniform conditional on it. For $h\le1/100$ this gives area at least $1/2+1/80$. The two regimes together give the claimed uniform bound. $\square$

## 追加锚（本行以下为增补区）
## 1037. Two-sided bounds for the optimal pure-qubit area

Let $\mathcal A_*$ be the infimum, over faithful qubit density references, of the normalized pure-state area where the original ordinary Petz inequality of Theorem 1034.1 holds. Use root fidelity and natural logarithms throughout. [Bhattacharya, arXiv:2309.02074v4, §3](https://arxiv.org/abs/2309.02074v4)

**Theorem 1037.1 (A larger uniform area bound).** One has $\mathcal A_*\ge219/400=0.5475$.

*Proof.* For a nondiagonal reference use the gauge of Theorem 1036.1 with largest eigenvector $(\sqrt{1-h^2},h)$, $0<h\le1/\sqrt2$. Write its Bloch vector as $r(s,0,t)$, where $s=2h\sqrt{1-h^2}>0$, $t=1-2h^2\ge0$ and $0<r<1$. For the pure input Bloch vector $n=(n_x,n_y,z)$, the sign test in Theorem 1034.1 is
$$
 (z-rt)(s z-t n_x)\ge0 .
$$
This follows by projecting the pinching axis onto the plane perpendicular to the reference axis. The constructive hemisphere $n_x\ge0$ succeeds by Proposition 1035.3. In $n_x<0$, every point of the cap $z\ge rt$ passes the sign test. The possible failure set for the union of the two tests is therefore the intersection of $n_x<0$ with $s z-t n_x>0$, after removing that part of the cap. The two hemisphere normals meet at angle $\arccos t=2\arcsin h$. Their intersection has normalized area $1/2-\arcsin h/\pi$, by the area of a spherical lune. The removed part has normalized area $(1-rt)/4$ since $z$ is uniform and the sign of $n_x$ is split equally on each latitude. This proves the lower bound
$$
 \frac12+\frac{h^2}{2}+\frac{\arcsin h}{\pi}.
$$
For $h\ge1/8$ this is greater than $219/400$, since $\arcsin h\ge h$ and $\pi<22/7$. The case of a diagonal reference already has area one.

For $h\le1/8$, write $\psi=(\sqrt x,e^{i\varphi}\sqrt q)$ with $q=1-x$. When $\cos\varphi\le0$ the actual entropy loss satisfies $\Delta\ge H(x)=-x\log x-q\log q$. In fact
$$
 \Delta-H(x)=x[\log a-(\log B)_{00}]+q[\log b-(\log B)_{11}]
                   -2\sqrt{xq}\cos\varphi\,(\log B)_{01}.
$$
The diagonal bracket terms are nonnegative by scalar spectral Jensen, and the off-diagonal entry of $\log B$ is positive in this gauge by its two-eigenvalue formula.

For $S=B^{1/2}$, that formula gives $S_{01}\le\sqrt{\lambda_+}\,h\sqrt{1-h^2}$ and $a\ge\lambda_+(1-h^2)$. Hence $S_{01}/\sqrt a\le h$, and $S_{00}/\sqrt a\ge\sqrt{1-h^2}$ from $S_{00}^2+S_{01}^2=a$. Retaining the first term of the actual squared fidelity $\sum_i(p_i/a_i)|(S\psi)_i|^2$ yields
$$
 F\ge x\left(\sqrt{1-h^2}-h\sqrt{q/x}\right)
$$
whenever the right side is positive. Indeed the square root of the retained contribution is $\sqrt{x/a}|S_{00}\sqrt x+S_{01}e^{i\varphi}\sqrt q|$, to which the reverse triangle inequality applies. Thus the gap is positive on the entire negative half of the population strip $177/200\le x\le49/50$. Partition the strip into five intervals with endpoints $177/200,23/25,19/20,193/200,39/40,49/50$. On each interval $[a_0,a_1]$, $H(x)+2\log x$ has minimum at an endpoint by concavity, and the parenthesis is bounded below by $\sqrt{63/64}-\sqrt{(1-a_0)/a_0}/8$. Lower bounds for the resulting gap in millionths are respectively $3298,4461,6052,1950,1124$. They follow from the rational enclosure described below. In Haar population-azimuth coordinates, this strip adds $(49/50-177/200)/2$ to the constructive hemisphere. That yields $219/400$. $\square$

**Theorem 1037.2 (A faithful family below three quarters).** There exist faithful qubit references with success area at most $298367/409600<0.73$. In particular $\mathcal A_*\le298367/409600$.

*Proof.* Fix $u=17/20$ and let
$$
 B_b=\begin{pmatrix}1-b&\sqrt{(1-u)b(1-b)}\\
                     \sqrt{(1-u)b(1-b)}&b\end{pmatrix},\qquad 0<b<1/2 .
$$
These references have determinant $ub(1-b)>0$. Their small eigenvalue divided by $b$ tends to $u$ as $b\downarrow0$. By the exact loss and normalized square-root-column calculation in Corollary 1035.4, for any compact population interval inside $(0,1)$ the entropy loss tends uniformly in angle to $H(x)-(1-x)\log u$. With $q=1-x$ the actual squared fidelity tends uniformly to
$$
 A(x)+B(x)\cos\varphi,\qquad
 A=x^2+q((1-u)x+u q),\qquad
 B=2q\sqrt{u(1-u)xq}.
$$
Indeed the two normalized columns converge and the small eigenprojection differs from $|1\rangle\langle1|$ by $O(\sqrt b)$. The contribution of the latter error times $\log b$ tends to zero. The failure inequality for the limiting quantities is $A(x)+B(x)\cos\varphi<x^x(uq)^q$.

Uniform Haar measure in these coordinates is uniform in $x\in[0,1]$ and in $y\in[0,1]$ with $\cos\varphi=\cos(\pi y)$, after folding the azimuth by cosine symmetry. Use the population slabs $[i/1000,(i+1)/1000]$ for $1\le i\le998$. On a slab $[l,r]$, $A$ is at most its endpoint maximum since it is convex, and $B$ is at least the square root of the endpoint minimum of $4u(1-u)x(1-x)^3$ since this polynomial first increases and then decreases. The minimum logarithm of the right-hand side occurs at $x_0=\max(l,\min(r,u/(1+u)))$ by convexity and the explicit derivative $\log[x/(u(1-x))]$. For each slab find a phase index $j$ between $1025$ and $2047$ such that
$$
 \max(A(l),A(r))+\underline B\,\overline{\cos(31415j/(10000\cdot2048))}
       <\underline{\exp[x_0\log x_0+(1-x_0)\log(u(1-x_0))]} .
$$
Here the underlines denote lower rational enclosures and the overline an upper rational enclosure, with negative upper cosine required. The angle in the bound uses $31415/10000<\pi$ and cosine monotonicity on $[0,\pi]$. Any passing $j$ certifies the whole rectangle above $y=j/2048$. The finite enclosures described below give lower counts of these phase cells by population decile
$$
(67939,75665,83741,88789,89548,83219,61533,5731,0,0).
$$
The rectangles certify failure area $111233/409600$. All the certified inequalities are strict, and the nonempty rectangles form a finite union in a compact population range. The same rectangles fail for all sufficiently small positive $b$ by the uniform limiting estimates. This gives the stated upper bound. $\square$

The rational evaluation uses the grid $2^{-56}$ with outward rounding. A square root at a rational argument $a\ge0$ is enclosed by $m/2^{56}$ and $(m+1)/2^{56}$ for $m=\lfloor\sqrt{\lfloor2^{112}a\rfloor}\rfloor$. For logarithms write the argument as $2^e z$ with $1\le z<2$ and use $w=(z-1)/(z+1)$. The sum $2\sum_{j=0}^{23}w^{2j+1}/(2j+1)$ bounds the logarithm below, with remainder at most $2w^{49}/[49(1-w^2)]$. Use the same rule at $z=2$. In adding $e\log2$, take the smaller and larger of the two endpoint products to handle either sign of $e$. Round these sums outward. The exponentials of the lower log endpoint in $[-1,0]$ are bounded below by the odd Taylor polynomial of degree $23$, rounded down. For the phase cosine use the even-index alternating sum $\sum_{j=0}^{12}(-1)^j z^{2j}/(2j)!$, rounded up. Its first omitted term is negative and the following tail decreases. The elementary bounds on $\pi$ follow from the alternating arctangent series in Machin's formula $16\arctan(1/5)-4\arctan(1/239)$.

For a slab use the two lower log endpoints at $x_0$ and $u(1-x_0)$, with the positive weights $x_0,1-x_0$, to obtain the lower input to the exponential. Let $j_i$ be the first passing index or $2048$ if there is none. Compute the ten counts by adding $2048-j_i$ in bin $\lfloor i/100\rfloor$. The cosine bounds decrease along the grid, so binary search is valid. For example, the derivative of the truncation on $[0,31415/10000]$ differs from $-\sin z$ by at most $z^{25}/25!$, by the alternating tail. At $z\in[\pi/2,31415/10000]$ one has $\sin z\ge2(\pi-z)/\pi$ by concavity, which exceeds that remainder. On the portion below $\pi/2$ starting at the first grid index the same estimate with $z$ in place of $\pi-z$ applies. Rounding upward preserves weak decrease. Alternatively, a scan across the grid gives the same counts. Counting only the cells above each passing index keeps every rectangle strict except for immaterial shared boundaries. These operations use rational arithmetic. The uniform lower bound uses the existing constructive-phase and rotation sign suppliers. The upper certificate uses the actual limiting entropy and ordinary recovery, with the strict rectangles transferred to faithful inputs.

## 追加锚（本行以下为增补区）
## 1038. Source-inverse independence in Bhattacharya's recoverability question

The remark after Theorem 6 of Bhattacharya's paper asks whether its factor $\|A^{-1}\|$ is needed for the loss of a trace-preserving conditional expectation onto a unital matrix subalgebra. The claimed growth with $\|A^{-1}\|$ is impossible at fixed ambient dimension, even if the faithful reference and the subalgebra vary. The argument uses directly the original ordinary Petz map. [Bhattacharya, arXiv:2309.02074v4, Theorem 6 and the following Remark](https://arxiv.org/abs/2309.02074v4)

**Theorem 1038.1 (A frequency bound for the ordinary return).** Let $\Phi$ be a finite-dimensional CPTP map and $\rho,\sigma$ density matrices with $\operatorname{supp}\rho\subseteq\operatorname{supp}\sigma$. Put $P=\Phi\rho$, $Q=\Phi\sigma$, let $R=\mathcal R_{\sigma,\Phi}(P)$ be the ordinary Petz return, and write $\Delta=D(\rho\Vert\sigma)-D(P\Vert Q)$. Let $L$ be the cardinality of the union of the two sets of half log-ratios of positive eigenvalues of $\sigma$ and of $Q$, respectively. Then
$$
 \|\rho-R\|_1^2\le4L\Delta,\qquad \|\rho-R\|_1^4\le16L\Delta .
$$
For a trace-preserving conditional expectation on $M_n$ one has $L\le2n(n-1)+1$. In particular the ratio in Bhattacharya's remark stays bounded as the source loses rank for every fixed reference and every such subalgebra, with a bound uniform over all $n$-dimensional references.

*Proof.* Use reference supports. The rotated maps in Theorem 2.1 of Junge, Renner, Sutter, Wilde and Winter give, with root fidelity and $\beta_0(t)=\pi/[2(\cosh(\pi t)+1)]$,
$$
 \int_{\mathbb R}\beta_0(t)\,\|\rho-R(t)\|_1^2\,dt\le 4\Delta,
 \qquad
 R(t)=\sigma^{-it/2}\mathcal R_{\sigma,\Phi}(Q^{it/2}P Q^{-it/2})\sigma^{it/2}.
$$
Indeed the integrand in the averaged theorem is $-2\log F(\rho,R(t))$. The Fuchs--van de Graaf inequality and $1-F^2\le-2\log F$ give the displayed trace integral, including the extended-value case by continuity of the scalar inequality. [Junge–Renner–Sutter–Wilde–Winter, arXiv:1509.07127v3, Theorem 2.1](https://arxiv.org/abs/1509.07127v3)

Choose a Hermitian contraction $S$ attaining the trace norm of $\rho-R$ and put
$$
 g(t)=\operatorname{Tr}\bigl(S[\sigma^{it/2}\rho\sigma^{-it/2}
                         -\mathcal R_{\sigma,\Phi}(Q^{it/2}P Q^{-it/2})]\bigr).
$$
By the spectral decompositions and linearity, $g$ is a finite exponential polynomial with frequencies in the indicated union, including any repeated frequency only once. Also $g(0)=\|\rho-R\|_1$ and $|g(t)|\le\|\rho-R(t)\|_1$ by trace duality and unitary conjugation on the support. This handles singular $\rho$ directly. The two rotated states have support in that of $\sigma$, and the supported ordinary map is trace preserving on $Q$'s support. Indeed the defining expression for the map has trace $\operatorname{Tr}[Q^{-1/2}ZQ^{-1/2}Q]=\operatorname{Tr} Z$ on that support.

For completeness the evaluation norm on an exponential polynomial with $L$ frequencies is at most $\sqrt L$ in $L^2(\beta_0\,dt)$. Realize the Fourier transform $x/\sinh x$ of $\beta_0$ as
$$
 |\Gamma(1+ix/\pi)|^2.
$$
Thus the Gram matrix with entries $\int \beta_0(t)e^{i(\omega_i-\omega_j)t}\,dt$ is the Hilbert--Schmidt Gram of rank-one unit-vector projections onto the vectors $u^{i\omega_j/\pi}$ in $L^2((0,\infty),e^{-u}\,du)$. The coefficients of the exponential polynomial become coefficients of the corresponding sum of those projections. Evaluation at zero is the trace of that sum. Trace Cauchy--Schwarz on the span of the $L$ generating vectors bounds its squared modulus by $L$ times the squared Hilbert--Schmidt norm, which is the weighted integral of $|g|^2$. This is the same scalar evaluation argument used in the physical strip estimate of §93 and formalized as `PetzLogisticEvaluation.weighted_evaluation`. The proof here applies it to a trace functional on a conjugated rotated density. It gives $\|\rho-R\|_1^2\le4L\Delta$. The norm of a difference of density matrices is at most two, giving the fourth power estimate. Each set contributes zero and at most $n(n-1)$ other ratios for the conditional expectation. In that setting $Q=B_0$, $P=A_0$ and the conditional expectation is its own trace adjoint, so the map is exactly Bhattacharya's $R$. $\square$

This consequence gives a bound without an input inverse for every fixed finite dimension. The constant in the displayed proof depends on the number of actual frequencies. Uniformity over arbitrary dimensions remains a separate question. [Finite-frequency evaluation in Lean](https://github.com/the-omega-institute/trureturing/blob/dev/D5/S3/Analytic/PetzLogisticEvaluation.lean)

## 追加锚（本行以下为增补区）

## 1039. Exact loss decomposition for retained-classical sources

**Theorem 1039.1 (Sharp ordinary recovery with classical retained correlation).** Let $H=\mathbb C^2$, let $E$ be any finite-dimensional environment, and let $B$ be a joint density with faithful retained marginal $Q=\operatorname{Tr}_E B$. Suppose the source is supported by $B$ and has the form
$$
 \rho=\sum_{j=0}^1 \lambda_j |u_j\rangle\langle u_j|\otimes T_j
$$
in an orthonormal retained basis, with probability weights $\lambda_j$ and environmental densities $T_j$. Write $P=\operatorname{Tr}_E\rho$, $\Delta=D(\rho\Vert B)-D(P\Vert Q)$, and $R_B(Z)=\sqrt B(Q^{-1/2}ZQ^{-1/2}\otimes I)\sqrt B$. Then $\|\rho-R_B(P)\|_1^2\le c_Q\Delta\le6\Delta$, with the coefficient $c_Q$ of (980.2). The supremum over positive loss is six even within faithful, genuinely correlated sources. When the environment is a shared classical flag, the condition on $\rho$ is precisely pairwise commutativity of its retained source blocks.

*Proof.* Set $\rho_j=|u_j\rangle\langle u_j|\otimes T_j$ and $P_j=|u_j\rangle\langle u_j|$ for the positive weights. Both $\rho=\sum_j\lambda_j\rho_j$ and $P=\sum_j\lambda_jP_j$ are orthogonal mixtures. The mixing entropy appears equally in $\operatorname{Tr}\rho\log\rho$ and $\operatorname{Tr}P\log P$, and the other two entropy terms are linear. Thus
$$
 \Delta=\sum_j\lambda_j\bigl[D(\rho_j\Vert B)-D(P_j\Vert Q)\bigr]=\sum_j\lambda_j\Delta_j .
$$
Each branch is supported by $B$ and has nonnegative loss by data processing. Apply the product-source Theorem 980.1 to each branch with the same $B$. Linearity of $R_B$, the triangle inequality and weighted Cauchy–Schwarz now give
$$
 \|\rho-R_B(P)\|_1\le\sqrt{c_Q}\sum_j\lambda_j\sqrt{\Delta_j}\le\sqrt{c_Q\Delta}.
$$
For a shared classical flag, simultaneous diagonalization proves the claimed equivalence. For sharpness, in each faithful near-six reference from §951 take the pure retained projector $V$ of that example and perturb the source from $V\otimes I_E/2$ to $(1-\lambda)V\otimes I_E/2+\lambda(I-V)\otimes T_1$ with faithful $T_1\ne I_E/2$. The source is faithful and correlated for $0<\lambda<1$. At each fixed reference the positive loss and score are continuous at $\lambda=0$. Choosing a sufficiently small positive weight for each reference preserves convergence to six. $\square$

**Corollary 1039.2 (Coherence cost at fixed source marginals).** Assume $B>0$. For any source $\rho$, pinch the retained system in a rank-one basis diagonalizing its actual marginal $P$, and call the resulting source $\chi$. Put $d=D(\rho\Vert\chi)$ and $m=\operatorname{Tr}[(\rho-\chi)\log B]$. Then
$$
 \|\rho-R_B(P)\|_1
 \le \sqrt{2d}+\sqrt{c_Q(\Delta-d+m)}.
$$
The two source marginals of $\chi$ agree with those of $\rho$. Consequently $m$ is invariant under subtracting any local sum $U\otimes I+I\otimes V$ from $\log B$.

*Proof.* Pinching gives $\operatorname{Tr}\rho\log\chi=\operatorname{Tr}\chi\log\chi$ on the relevant support, so the true loss of $\chi$ is $\Delta-d+m$. The marginal $P$ and hence its ordinary return stay fixed. Apply quantum Pinsker to $\rho,\chi$ and Theorem 1039.1 to $\chi$. The invariance of $m$ follows by partial traces. $\square$

## 1040. Joint collapse with noncommuting tracial environmental perturbations

**Theorem 1040.1 (Collapse and perturbation at independent rates).** Keep the physical states and notation of Theorem 655.1. In particular $P$ is a fixed faithful coherent qubit, $\omega$ is faithful, and the four coefficient operators $U,V,W,D$ belong to the indicated tracial environmental algebra, with vanishing environmental means. Take $\tau\downarrow0$ and $t\to0$ along any joint path with $t\ne0$. For $\mathcal Q>0$, the actual squared full trace error divided by the actual Umegaki loss tends to
$$
 2(\varphi\operatorname{Tr}_R|E_1|)^2/\mathcal Q
 \le C_P=6-4\det(P)/P_{11},
$$
where $P_{11}$ is the retained population at the collapsing coordinate, indexed from zero. The difference between the score and this quadratic ratio tends to zero uniformly at bounded coefficient norms and $\mathcal Q$ bounded away from zero, including varying environmental dimensions and faithful tracial base densities. The same value $C_P$ is sharp by the faithful noncommuting directions of §658.

*Proof.* In this proof write $A=Q_\tau\otimes I$, $K=\left(\begin{smallmatrix}U&W\\W^*&V\end{smallmatrix}\right)$, $Z=A^{1/2}KA^{1/2}$ and $F=P+tD$. Commutation with $\omega$ cancels every environmental logarithm from the true relative entropy. The other reference base logarithm cancels by $\varphi(D_{ij})=0$. Thus the true loss is
$$
 \Delta=\varphi\operatorname{Tr}_R[F\log F-P\log P-F\{\log(A+tZ)-\log A\}].
$$
For $u>0$ put $R=(A+uI)^{-1}$, $C=R^{1/2}AR^{1/2}$ and $J=R^{1/2}ZR^{1/2}$. With $k=\|K\|$, one has $0\le C\le I$, $J=C^{1/2}KC^{1/2}$, and $J^2\le k^2 C$. For integers $n\ge2$, the spectral inequalities for the Hermitian $J$ give $-k^{n-2}J^2\le J^n\le k^{n-2}J^2$, and hence $-k^nC\le J^n\le k^nC$. The latter holds for $n=1$ directly. Since $\int_0^\infty RAR\,du=I$, each coefficient of the Neumann expansion of the logarithm difference has norm at most $k^n$. This gives a quadratic Taylor expansion with a uniform $O(|t|^3)$ remainder for $|t|k\le1/2$. The expansion of $F\log F$ has a uniform traced remainder since $P$ is fixed faithful, $\|D\|$ is bounded and $\varphi$ is normalized. The environmental means cancel the linear term, giving
$$
 \Delta=\frac{t^2}{2}\left[
 \langle D,\mathcal T_P D\rangle-2\varphi\operatorname{Tr}_R(D\,D\log_A[Z])
 -\varphi\operatorname{Tr}_R(P\,D^2\log_A[Z,Z])
 \right]+O(|t|^3).
$$
The first log derivative tends in norm to $\operatorname{diag}(U,V)$. For the second derivative use $-D^2\log_A[Z,Z]=2\int_0^\infty RZRZR\,du$. To see the coefficients, write $h=1-\tau$, $l=\tau$, $L=(\log h-\log l)/(h-l)$ and put $I_{hhl}=(L-1/h)/(h-l)$ and $I_{hll}=(1/l-L)/(h-l)$. These are the integrals with denominators $(h+u)^2(l+u)$ and $(h+u)(l+u)^2$. The two diagonal blocks are $U^2+2hl I_{hhl}WW^*$ and $V^2+2hl I_{hll}W^*W$. The upper cross block is $2\sqrt{hl}(h I_{hhl}UW+l I_{hll}WV)$. Thus the limit of the negative second derivative is $\operatorname{diag}(U^2,V^2+2W^*W)$, uniformly at bounded operator norms. The bracket tends to $\mathcal Q$.

For the actual return take $S(t)=\sqrt{A+tZ}\,A^{-1/2}$. Its square-root resolvent expansion is obtained from
$$
 \sqrt{A+tZ}-\sqrt A=\pi^{-1}\int_0^\infty u^{1/2}\left[(A+uI)^{-1}-(A+tZ+uI)^{-1}\right]du.
$$
After the right normalization, the $(i,j)$ block in the $n$th coefficient has integrand bounded by $u^{1/2} k^n \sqrt{a_i}/[(a_i+u)(a_j+u)]$, where $a_0=h$, $a_1=l$. Indeed the two endpoint factors are $\sqrt{a_i}/(a_i+u)$ and $1/(a_j+u)$, and each intervening $AR$ is a contraction. The scalar integral without $\sqrt{a_i}$ and $k^n$ is $\pi/(\sqrt{a_i}+\sqrt{a_j})$, also for equal arguments by continuity. Each block coefficient therefore has norm at most $k^n$, so the full coefficient has norm at most $2k^n$. For $n=1$ the block is exactly $\sqrt{a_i}K_{ij}/(\sqrt{a_i}+\sqrt{a_j})$, which tends to the $(i,j)$ block of $L$ in §655. This yields $S(t)=I+tL_\tau+O(t^2)$ uniformly in $\tau$, with $L_\tau\to L$.

The trace residual is $\varphi\operatorname{Tr}_R|F-S(t)P S(t)^*|$ because all operators inside the absolute value commute with the environmental density. The operator-norm remainder controls this trace with factor at most two. Therefore $e=|t|(\varphi\operatorname{Tr}_R|E_1|+o(1))$, while $\Delta=t^2(\mathcal Q+o(1))/2$. These errors are uniform in the stated range. Taking the ratio and applying (655.1) proves the bound. The same uniform expansions give attainment in §658 without a restriction on the relative rates. $\square$

Theorem 1039.1 uses the product-source bound of Continuation XV and the physical near-six family of Continuation XIII. Section 1040 reuses the tracial quadratic inequality of Continuation VIII. The uniform relative-log coefficient estimate comes from the independent Codex CLI derivation for classical environmental flags. The square-root resolvent bound on two retained spectral blocks extends the joint limit to the noncommuting tracial model. A 100-digit replay of the states of §658 evaluated the actual loss and return on both sides of the previous rate condition. The unrestricted retained-rank-two constant and the loss-relative regime with a degenerating quadratic coefficient remain open. [Theorem 980.1](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_XV.md) · [Proposition 951.3](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_XIII.md) · [Theorem 655.1 and §658](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_VIII.md)

## 追加锚（本行以下为增补区）

## 1041. Diagonal retained marginals with separated noncommuting environmental blocks

This section proves a finite-displacement ordinary Petz bound with a loss-relative remainder. The retained marginals are diagonal, but the environmental blocks may have unrelated eigenbases. The perturbation size and the collapsing retained eigenvalue may approach zero at arbitrary relative rates. Throughout, logarithms are natural, and the one-copy error uses the full trace norm.

Let the environment be $\mathbb C^n$. Write $\operatorname{tr}=\operatorname{Tr}_E/n$ and $\operatorname{tr}_R=\operatorname{Tr}_R\otimes\operatorname{tr}$; thus $\operatorname{tr}_R I=2$. Norms with subscripts $2,\operatorname{tr}$ and $2,\operatorname{tr}_R$ are the corresponding normalized Hilbert–Schmidt norms, and $\|X\|_{1,\operatorname{tr}_R}=\operatorname{tr}_R|X|$. Fix $p,q>0$ with $p+q=1$, and constants $0<m\le M$. Take Hermitian environmental matrices $B,F$ satisfying

$$
 mI\le B,F\le MI,\qquad \operatorname{tr}B=\operatorname{tr}F=1.
$$

There is no commutation hypothesis on $B,F,W$ or on the blocks of the source perturbation. For $0<\tau\le1/4$, put $h=1-\tau$, $l=\tau$ and define

$$
\begin{aligned}
 A&=\begin{pmatrix}hB&0\\0&lF\end{pmatrix},&
 Z&=\sqrt{hl}\begin{pmatrix}0&W\\W^*&0\end{pmatrix},&
 \Sigma&=A+Z,\\
 R_0&=\begin{pmatrix}pB&0\\0&qF\end{pmatrix},&
 R&=R_0+D,& D&=D^* .
\end{aligned}
\tag{1041.1}
$$

Require $\operatorname{tr}W=0$ and $(\operatorname{id}_R\otimes\operatorname{tr})(D)=0$. The physical states are $\sigma=\Sigma/n$ and $\rho=R/n$, and their actual retained marginals are exactly $Q=\operatorname{diag}(h,l)$ and $P=\operatorname{diag}(p,q)$. In particular $B,F$ are the actual normalized diagonal blocks of the reference, and $R_0=\operatorname{diag}(pB,qF)$ is the center used below. Set

$$
 \alpha=\max\{\|D\|,\|W\|\},\qquad
 d=\|D\|_{2,\operatorname{tr}_R},\qquad
 w=\|W\|_{2,\operatorname{tr}},\qquad
 \eta=\alpha+\sqrt l(1+|\log l|).
$$

For sufficiently small $\alpha$, depending only on $p,q,m,M$, both physical states are faithful. Define their true loss and actual ordinary Petz return by

$$
\begin{aligned}
 \Delta
 &=D(\rho\Vert\sigma)-D(P\Vert Q)\\
 &=\operatorname{tr}_R R(\log R-\log(A+Z))
       -p\log(p/h)-q\log(q/l),\\
 S&=\sqrt{A+Z}\,(Q^{-1/2}\otimes I),\qquad
 \widehat Y=S(P\otimes I)S^*,\qquad
 Y=\mathcal R_{\sigma,\operatorname{Tr}_E}(P)=\widehat Y/n,\\
 e&=\|\rho-Y\|_1=\|R-\widehat Y\|_{1,\operatorname{tr}_R}.
\end{aligned}
\tag{1041.2}
$$

The scalar $\log n$ terms cancel exactly in the loss. Both objects in (1041.2) use the same full reference $A+Z$.

For a positive matrix $U$, denote the logarithmic derivative by

$$
 \mathcal T_U(X)=\mathrm D\log_U[X]
       =\int_0^\infty(U+sI)^{-1}X(U+sI)^{-1}\,ds.
$$

Introduce the positive quadratic cost and the leading return displacement

$$
\begin{aligned}
 g_{R_0}(D)&=\operatorname{tr}_R D\mathcal T_{R_0}(D),\\
 H&=g_{R_0}(D)+2q\operatorname{tr}(W^*B^{-1}W),\\
 J_0&=\begin{pmatrix}
 0&qB^{-1/2}W\sqrt F\\
 q\sqrt F W^*B^{-1/2}&0
 \end{pmatrix},\qquad
 e_0=\|D-J_0\|_{1,\operatorname{tr}_R}.
\end{aligned}
\tag{1041.3}
$$

**Theorem 1041.1 (Uniform relative remainder and diagonal-marginal coefficient).** There are constants $C,\varepsilon>0$, depending only on $p,q,m,M$, such that the data above with $\eta\le\varepsilon$ satisfy

$$
 \left|\Delta-\frac H2\right|\le C\eta H,\qquad
 |e-e_0|\le C(\alpha+\sqrt l)\sqrt H,\qquad
 e_0^2\le(1+2q)H.
\tag{1041.4}
$$

If $H>0$, then $\Delta>0$ and

$$
 \left|\frac{e^2}{\Delta}-\frac{2e_0^2}{H}\right|\le C\eta,
 \qquad
 \frac{e^2}{\Delta}\le 2+4q+C\eta.
\tag{1041.5}
$$

If $H=0$, then $D=W=0$ and recovery is exact. All constants are independent of $n$, the eigenbases of $B,F$, and the size of $H$. Thus the conclusion is uniform along arbitrary joint paths $\tau\downarrow0$, $\alpha\to0$, even if a normalized quadratic coefficient also tends to zero or the perturbations vanish faster than every power of $\tau$. The matrices and the environmental dimension may vary along the path while the displayed spectral bounds remain fixed.

*Proof.* First, $R_0\ge c_0I$ for $c_0=\min(p,q)m$, and $R_0\le MI$. Also

$$
 V=A^{-1/2}ZA^{-1/2}
 =\begin{pmatrix}0&B^{-1/2}WF^{-1/2}\\F^{-1/2}W^*B^{-1/2}&0\end{pmatrix},
 \qquad k=\|V\|\le\alpha/m.
$$

Hence $R\ge c_0I/2$ and $\Sigma=A^{1/2}(I+V)A^{1/2}>0$ when $\alpha$ is sufficiently small. Their traces and marginals follow directly from (1041.1).

*The source entropy and the traced reference remainder.* At $D=W=0$ the loss vanishes, because

$$
 \log R_0-\log A
   =\operatorname{diag}(\log(p/h),\log(q/l))\otimes I.
$$

The exact marginal condition kills the first source variation, including its identity term. The first reference variation has zero trace against $R_0$ since $L=\mathcal T_A(Z)$ is retained-off-diagonal. Write

$$
 E_A=-\mathrm D^2\log_A[Z,Z]
       =2\int_0^\infty G_sZG_sZG_s\,ds,\qquad
 G_s=(A+sI)^{-1}.
$$

The source entropy Hessian at $R_0+uD$, $0\le u\le1$, is

$$
 \int_0^\infty
 \operatorname{tr}_R D(R_0+uD+sI)^{-1}D(R_0+uD+sI)^{-1}\,ds.
$$

Replacing either resolvent by the one at $R_0$ incurs an integrated error at most $C\alpha d^2$: the resolvent identity supplies a factor $\|uD\|$, and the remaining scalar majorant is $C(c_0/2+s)^{-3}d^2$. Taylor's formula therefore gives the quadratic source term $g_{R_0}(D)/2$ with remainder $O(\alpha d^2)$.

For the reference logarithm put

$$
 C_s=G_s^{1/2}AG_s^{1/2},\qquad
 K_s=G_s^{1/2}ZG_s^{1/2}=C_s^{1/2}VC_s^{1/2}.
$$

Since $0\le C_s\le I$ and $\|K_s\|\le k$, for every integer $j\ge2$ one has

$$
 -k^{j-2}K_s^2\le K_s^j\le k^{j-2}K_s^2,
 \qquad K_s^2\le C_s^{1/2}V^2C_s^{1/2}.
$$

For any fixed Hermitian test $X$, domination by this positive operator and trace-norm duality imply

$$
 \int_0^\infty
 \left|\operatorname{tr}_R XG_s^{1/2}K_s^jG_s^{1/2}\right|\,ds
 \le \|X\|k^{j-2}\operatorname{tr}_R V^2.
\tag{1041.6}
$$

Indeed the integral of the positive dominator's trace is $\operatorname{tr}_R V^2$, by cyclicity and $\int_0^\infty AG_s^2\,ds=I$. Furthermore $\operatorname{tr}_R V^2\le2m^{-2}w^2$. The resolvent series for $\log(A+Z)-\log A$ has first terms $L-E_A/2$. Summing (1041.6) for $j\ge3$ at $k<1/2$, with test $R_0+D$, bounds its traced remainder by $C\alpha w^2$. Testing the quadratic term on $D$ costs another $C\alpha w^2$. Consequently the actual loss satisfies

$$
 \Delta=\frac12g_{R_0}(D)-\operatorname{tr}_R DL
       +\frac12\operatorname{tr}_R R_0E_A
       +O_{p,q,m,M}\bigl(\alpha(d^2+w^2)\bigr).
\tag{1041.7}
$$

This estimate used a trace weighted by the actual source, rather than a dimension-dependent bound on the logarithm.

*The collapsing logarithmic kernels.* The upper cross block is

$$
 L_{01}=\sqrt{hl}\int_0^\infty
       (hB+sI)^{-1}W(lF+sI)^{-1}\,ds.
$$

The scalar identity

$$
 \int_0^\infty\frac{ds}{(hm+s)(lm+s)}
       =\frac{\log(h/l)}{m(h-l)}
$$

gives $\|L\|_{2,\operatorname{tr}_R}\le C\sqrt l(1+|\log l|)w$. Thus the mixed term in (1041.7) is bounded by $C\sqrt l(1+|\log l|)(d^2+w^2)$.

The second derivative has only diagonal blocks. Its upper block is

$$
 (E_A)_{00}=2hl\int_0^\infty
 (hB+sI)^{-1}W(lF+sI)^{-1}W^*(hB+sI)^{-1}\,ds.
$$

Its trace against $pB$ is $O(l(1+|\log l|)w^2)$, using the preceding scalar integral with one additional factor $(hm+s)^{-1}$. In the lower block, substitute $s=lv$ to obtain

$$
 (E_A)_{11}=2\int_0^\infty
 (F+vI)^{-1}W^*\bigl[h(hB+lvI)^{-1}\bigr]W(F+vI)^{-1}\,dv.
$$

Here $\|h(hB+lvI)^{-1}-B^{-1}\|\le C\min(lv,1)$, and

$$
 \int_0^\infty\frac{\min(lv,1)}{(m+v)^2}\,dv
       \le Cl(1+|\log l|).
$$

The error in its trace against $qF$ is therefore $O(l(1+|\log l|)w^2)$. The limiting trace is evaluated without commuting $W$ with either base block:

$$
 \operatorname{tr}\!\left(F\mathcal T_F(W^*B^{-1}W)\right)
       =\operatorname{tr}(W^*B^{-1}W),
 \qquad \int_0^\infty F(F+vI)^{-2}\,dv=I.
$$

It follows that

$$
 \Delta=\frac H2+O_{p,q,m,M}\bigl(\eta(d^2+w^2)\bigr).
\tag{1041.8}
$$

The eigenvalue bounds for $R_0$ and $B$ yield the dimension-free coercivity estimates

$$
 \frac{d^2+2qw^2}{M}\le H
       \le\frac{d^2}{c_0}+\frac{2q}{m}w^2.
\tag{1041.9}
$$

Thus (1041.8) is relative to $H$, with no lower bound on a separate profile coefficient. In particular $\Delta\ge H/4$ once $\eta$ is sufficiently small.

*The actual square root after right normalization.* Its resolvent formula is

$$
 \sqrt{A+Z}-\sqrt A
 =\frac1\pi\int_0^\infty s^{1/2}
       \bigl[(A+sI)^{-1}-(A+Z+sI)^{-1}\bigr]\,ds.
$$

Expand this expression in $V$ and multiply on the right by $Q^{-1/2}\otimes I$. For $a_0=h,a_1=l$ and $B_0=B,B_1=F$, the two endpoint factors in the $(i,j)$ block of its term of order $r\ge1$ are $G_i\sqrt{a_iB_i}$ and $G_j\sqrt{B_j}$, where $G_i=(a_iB_i+sI)^{-1}$. The intervening factors $AG_s$ have norm at most one. Bounding one occurrence of $V$ in Hilbert–Schmidt norm and the other $r-1$ occurrences in operator norm gives the block bound

$$
 \frac{\sqrt{a_i}M}{\pi}\|V\|_{2,\operatorname{tr}_R}k^{r-1}
 \int_0^\infty\frac{s^{1/2}\,ds}{(a_im+s)(a_jm+s)}
 \le\frac{M}{\sqrt m}\|V\|_{2,\operatorname{tr}_R}k^{r-1}.
\tag{1041.10}
$$

The scalar integral is $\pi/(\sqrt{a_im}+\sqrt{a_jm})$, including equal arguments by continuity. The same estimate using only operator norms also holds. Absolute summability gives, with $S_0=\operatorname{diag}(\sqrt B,\sqrt F)$,

$$
 S=S_0+S_1+O_{2,\operatorname{tr}_R}(\alpha w),\qquad
 \|S-S_0\|\le C\alpha.
$$

The diagonal blocks of $S_1$ vanish. Its upper block $X_l$ solves the Sylvester equation

$$
 \sqrt B X_l+\sqrt{l/h}\,X_l\sqrt F=W,
 \qquad
 (S_1)_{10}=\sqrt{l/h}\,X_l^*.
$$

Diagonalizing the left and right positive multipliers separately gives $\|X_l\|_{2,\operatorname{tr}}\le m^{-1/2}w$. The equation itself then gives

$$
 X_l-B^{-1/2}W=-\sqrt{l/h}\,B^{-1/2}X_l\sqrt F,
 \qquad
 \|X_l-B^{-1/2}W\|_{2,\operatorname{tr}}\le C\sqrt l\,w.
$$

The first cross block of $S(P\otimes I)S^*$ is $qX_l\sqrt F+p\sqrt{l/h}\sqrt B X_l$. Product estimates using the uniform operator bounds for $S,S_0,S_1$ therefore give

$$
 \widehat Y=R_0+J_0+\mathcal E,
 \qquad
 \|\mathcal E\|_{2,\operatorname{tr}_R}
       \le C(\alpha+\sqrt l)w,
 \qquad
 \|\widehat Y-R_0\|\le C\alpha.
\tag{1041.11}
$$

Since $\operatorname{tr}_R I=2$, the trace norm of $\mathcal E$ is at most $\sqrt2\|\mathcal E\|_{2,\operatorname{tr}_R}$. Equations (1041.9) and (1041.11) prove the error estimate in (1041.4).

*A single sign test for the whole environment.* Let $T$ be any Hermitian contraction on the joint space, and let $\Omega_{R_0}=\mathcal T_{R_0}^{-1}$. Weighted Cauchy–Schwarz for the two costs in $H$ gives

$$
 \left|\operatorname{tr}_R T(D-J_0)\right|^2
 \le H\left[
 \operatorname{tr}_R T\Omega_{R_0}(T)
       +2q\|\sqrt F T_{10}\|_{2,\operatorname{tr}}^2\right].
\tag{1041.12}
$$

For the second term, explicitly,

$$
 \operatorname{tr}_R TJ_0
       =2q\operatorname{Re}\operatorname{tr}
          (\sqrt F T_{10}B^{-1/2}W),
 \qquad
 \operatorname{tr}(W^*B^{-1}W)=\|B^{-1/2}W\|_{2,\operatorname{tr}}^2.
$$

In an eigenbasis of $R_0$, the inverse logarithmic derivative multiplies entries by the logarithmic mean of the two eigenvalues. The logarithmic mean is bounded by their arithmetic mean, so

$$
 \operatorname{tr}_R T\Omega_{R_0}(T)
       \le\operatorname{tr}_R R_0T^2\le1.
$$

Also $T_{10}T_{01}\le I$ and hence $\|\sqrt F T_{10}\|_{2,\operatorname{tr}}^2\le\operatorname{tr}F=1$. Taking in (1041.12) the sign of $D-J_0$ proves $e_0^2\le(1+2q)H$. This uses one joint physical sign and does not impose a choice of signs separately on environmental components. Combining this bound with (1041.8), (1041.9) and (1041.11) gives (1041.5). Finally (1041.9) implies $H=0$ only when $D=W=0$; then (1041.2) returns $R_0/n$ exactly. $\square$

**Corollary 1041.2 (Repeated actual experiments with a common ordinary decoder).** Fix $\delta>0$ and the bounds $m,M$. Let a family of sources $\rho_i$ share one physical reference $\sigma=(A+Z)/n$ as in (1041.1), with actual retained marginals $P_i=\operatorname{diag}(p_i,q_i)$, $p_i,q_i\ge\delta$, and centers $R_{0,i}=\operatorname{diag}(p_iB,q_iF)$. Suppose their perturbations $D_i$ have zero retained marginal and satisfy the theorem's smallness condition uniformly. Write $\Delta_i$ for their true losses and $Y_i=\mathcal R_{\sigma,\operatorname{Tr}_E}(P_i)$ for their actual ordinary returns. There is a constant $K$, depending only on $\delta,m,M$, such that

$$
 D(\rho_i\Vert Y_i)\le K\Delta_i.
\tag{1041.13}
$$

For every positive integer $N$, the actual partial trace maps the experiment $\{\rho_i^{\otimes N}\}_i$ exactly to $\{P_i^{\otimes N}\}_i$. The common reverse channel $\mathcal R_{\sigma,\operatorname{Tr}_E}^{\otimes N}$ has comparison error in half trace norm bounded by

$$
 \sup_i\frac12\|\rho_i^{\otimes N}-Y_i^{\otimes N}\|_1
       \le\sqrt{1-\exp(-KN\sup_i\Delta_i)}.
\tag{1041.14}
$$

In particular $N\sup_i\Delta_i\to0$ implies asymptotic equivalence in these two directions, including arbitrary collective tests. The family, its labels, $n,B,F$ and the shared reference may depend on $N$, provided the same spectral bounds and uniform smallness condition hold for each experiment.

*Proof.* The operator estimates above give $R_i,\widehat Y_i\ge cI$ for one $c>0$ depending only on $\delta,m,M$. Their normalized Hilbert–Schmidt difference is at most $C\sqrt{H_i}$ by (1041.9), (1041.11) and the explicit formula for $J_{0,i}$. The second-order Bregman difference for $\mathcal S(X)=\operatorname{tr}_R X\log X$ satisfies

$$
\begin{aligned}
 D(\rho_i\Vert Y_i)
 &=\mathcal S(R_i)-\mathcal S(\widehat Y_i)
    -\operatorname{tr}_R(R_i-\widehat Y_i)(\log\widehat Y_i+I)\\
 &\le\frac{1}{2c}\|R_i-\widehat Y_i\|_{2,\operatorname{tr}_R}^2
 \le C H_i\le K\Delta_i.
\end{aligned}
$$

Here equal traces remove the linear identity term, the Hessian is bounded by $c^{-1}$ along the segment, and (1041.8) controls $H_i$ by the actual loss. With root fidelity $F$, the inequality $D(\rho_i\Vert Y_i)\ge-2\log F(\rho_i,Y_i)$, tensorization of fidelity, and the trace-distance bound by $\sqrt{1-F^2}$ give (1041.14). The channel is the same for every label because the reference is common; the forward map is the physical partial trace. Thus this is a comparison of the actual repeated experiments. $\square$

**Proposition 1041.3 (Sharpness at balance along every joint rate).** At $p=q=1/2$ the limiting coefficient four in (1041.5) is attained along every path $u\to0$, $\tau\downarrow0$ with $u\ne0$.

*Proof.* For real $u$, take $n=2$, $B=F=I_2$, $J=\operatorname{diag}(1,-1)$ and

$$
 T=\begin{pmatrix}0&J\\J&0\end{pmatrix},\qquad
 D=\frac u2T,\qquad W=-uJ.
$$

The actual normalized source and reference are

$$
 R=\frac12\begin{pmatrix}I_2&uJ\\uJ&I_2\end{pmatrix},\qquad
 \Sigma=\begin{pmatrix}hI_2&-u\sqrt{hl}J\\-u\sqrt{hl}J&lI_2\end{pmatrix}.
$$

They are positive for $|u|<1$ and have the required exact marginals, since $\operatorname{tr}J=0$. Here $\alpha=|u|$, $g_{R_0}(D)=u^2$, $\operatorname{tr}(W^*B^{-1}W)=u^2$, and $H=2u^2$. Moreover $J_0=-uT/2$, so $D-J_0=uT$ and $e_0=2|u|$. The relative estimates give

$$
 \Delta=u^2\bigl[1+O(|u|+\sqrt\tau(1+|\log\tau|))\bigr],\qquad
 e=2|u|\bigl[1+O(|u|+\sqrt\tau)\bigr].
$$

Therefore $e^2/\Delta\to4$ without any relation between the two rates. Section 1042 gives the optimal population dependence. $\square$

The supplied 150-digit physical replay records the following evaluations of the actual loss and ordinary-return score. The parameter $u$ is the replay's perturbation parameter.

| $\tau$ | $u$ | $\Delta/u^2$ | $e^2/\Delta$ |
| --- | --- | --- | --- |
| $10^{-14}$ | $10^{-9}$ | $0.094461118627461326146445643$ | $2.9065276949632642739538324$ |
| $10^{-10}$ | $10^{-27}$ | $0.094474264900944808219073942$ | $2.9061137624803437242186385$ |
| $10^{-36}$ | $10^{-5}$ | $0.094460982003773549398322301$ | $2.906532917518279362666168$ |
| $10^{-18}$ | $10^{-29}$ | $1.0000000414465316738928224$ | $3.9999998342138801756883769$ |
| $10^{-27}$ | $10^{-6}$ | $1.0000000000022993149513908$ | $3.9999999999898027401944603$ |

The last two rows agree, to all displayed digits, with a separate 150-digit reevaluation of the balanced matrices in Proposition 1041.3, using the full $\Sigma=A+Z$ in both the logarithm and the ordinary return. They approach the sharp balanced limit on opposite sides of the collapsing scale. For the first three rows use $p=2/5$, $B=I+J/3$, $F=I+X/4$, with $X$ the two-dimensional swap and $J=operatorname{diag}(1,-1)$. Set $W=uW_1$, $W_1=J/7+(1+i)X/8$, and $D=uleft(egin{smallmatrix}J/9&-W_1/2\-W_1^*/2&-X/8end{smallmatrix}
ight)$. These rows use noncommuting $B,F$ and the exact retained marginals. The uniform theorem, sharpness and repeated-experiment comparison are established by the proofs above.

The distinction from [Continuation VIII §§671.2 and 682](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_VIII.md) is the finite physical displacement with a relative remainder: §671.2 controls the leading diagonal score at arbitrary fixed environmental density, while §682 treats a different coherent retained class with contrast at most three. Section 1040 expands about one common environmental base commuting with the perturbation algebra and makes its ratio limit uniform away from a zero quadratic coefficient. Here the arbitrary, possibly separated and noncommuting $B,F$ are the actual diagonal blocks used to center the calculation, and (1041.9) removes that coefficient lower bound within the present normalized spectral class. The physical conditional densities $B/n,F/n$ may have eigenvalues of order $1/n$; the full reference also carries the retained factors $h,l$. Arbitrary coherent retained sources and unbounded rescaled diagonal contrasts at vanishing loss remain outside the theorem's scope.

The mathematical source is the complete independent derivation dated 9 December 2026 in `petz/independent-proof.txt` in the assigned research directory; the numerical source is its adjacent `petz/replay.txt`, supplied as a passed 150-digit physical replay. This section transcribes that repository-derived ordinary argument with its hypotheses and relative estimates explicit. The numerical observations are supplementary and no formal verification is claimed.

## 追加锚（本行以下为增补区）

## 1042. Sharp dependence on the retained diagonal populations

**Theorem 1042.1 (Optimal diagonal coefficient with two distinct reference blocks).** Keep the finite-displacement setting of §1041. Let $M(x,y)=\int_0^1 x^s y^{1-s}\,ds$ be the logarithmic mean, with its continuous extension to the axes. The coefficient of the squared full trace error divided by the actual loss in §1041 improves to
$$
 C(p,q)=4\bigl[q+M(\min(p,q),q)\bigr]
$$
with the same error term. This is the optimal joint limiting coefficient over the class of all finite faithful $B,F$ and admissible directions. The finite-displacement estimate is uniform within each fixed normalized spectral interval.

*Proof.* In the normalized representation of §1041 write $\operatorname{tr}=\operatorname{Tr}_E/n$ and $\operatorname{tr}_R=\operatorname{tr}\operatorname{Tr}_R$. Let $T$ be a Hermitian contraction and $X=T_{01}$. Use separate orthonormal eigenbases for $B,F$, with eigenvalues $b_i,f_j$, and set $x_i=p b_i$, $y_j=q f_j$. In the dual quadratic form from §1041, the diagonal retained blocks of the term from the source have value at most
$$
 1-\frac1n\sum_{ij}(x_i+y_j)|X_{ij}|^2.
$$
Indeed the logarithmic mean is bounded by the arithmetic mean on each such block, and $T^2\le I$ gives $T_{00}^2+XX^*\le I$ and $T_{11}^2+X^*X\le I$. The exact off-diagonal source cost is $2\sum_{ij}M(x_i,y_j)|X_{ij}|^2/n$. The $W$ cost is $2\sum_{ij}y_j |X_{ij}|^2/n$. Thus the full dual quadratic expression is at most
$$
 1+2M(x,y)-x+y,\qquad
 x=\frac1n\sum_{ij}x_i|X_{ij}|^2\le p,\quad
 y=\frac1n\sum_{ij}y_j|X_{ij}|^2\le q .
$$
Here Hölder's inequality bounds $\sum_{ij}x_i^s y_j^{1-s}|X_{ij}|^2/n$ by $x^s y^{1-s}$ for $0<s<1$. Integrate to get the bound with the logarithmic mean. The right side increases in $y$, so use $y=q$. The function $x\mapsto 2M(x,q)-x$ is concave, with derivative zero at $x=q$. Its maximum on $[0,p]$ is attained at $\min(p,q)$. Twice this optimized dual bound is $C(p,q)$. The uniform loss-relative expansions of §1041 transfer the bound to the actual ordinary return with the same order of error.

For $p\le q$ take normalized $B=F=I_2$, $J=\operatorname{diag}(1,-1)$ and $T=\left(\begin{smallmatrix}0&J\\J&0\end{smallmatrix}\right)$. Use $D=u M(p,q)T$, $W=-uJ$ for real $u$. Both actual retained marginals are exact because $\operatorname{Tr}J=0$. The leading entropy energy is $2u^2(M(p,q)+q)$ and the leading full trace error is $2|u|(M(p,q)+q)$. This gives $C(p,q)$ along every joint path $u,\tau\to0$ with $u\ne0$.

For $p>q$ use a two-position environment with a further two-dimensional factor and the physical trace-one blocks
$$
 B_{\rm phys}=\operatorname{diag}(q/p,1-q/p)\otimes I_2/2,\qquad
 F_{\rm phys}=\operatorname{diag}(1-\varepsilon,\varepsilon)\otimes I_2/2,
 \qquad 0<\varepsilon<1.
$$
Scale by $n=4$ to obtain $B,F$ in the normalized representation. Let $T$ act as the retained swap tensored with $J$ at the first position and as retained identity tensored with $J$ at the second. If $\Omega_{R_0}$ is the inverse of the logarithmic differential at the source center $R_0$, take
$$
 D=u\,\Omega_{R_0}(T),\qquad W=-u\sqrt B\,T_{01}\sqrt F .
$$
All environmental traces of the direction blocks vanish by the sign factor. The physical source and reference stay faithful for small $u$ at each fixed $\varepsilon$. The exact value of the dual quadratic expression at this $T$ is
$$
 G_\varepsilon=1-q+q(1-\varepsilon)+2M(q,q(1-\varepsilon)).
$$
The second position contributes $1-q-q(1-\varepsilon)$ to the source cost. The first contributes $2M(q,q(1-\varepsilon))$ to the source cost and $2q(1-\varepsilon)$ to the reference perturbation cost. The displayed directions give energy $u^2G_\varepsilon$ and pair the signed leading error with $T$ to give $uG_\varepsilon$. The limiting squared score is therefore at least $2G_\varepsilon$. Letting $\varepsilon$ decrease after taking joint small-displacement and collapse limits gives the matching supremum $2+4q$. Each fixed $\varepsilon$ satisfies the finite-displacement assumptions with positive spectral bounds. $\square$

A 150-digit replay evaluated the actual finite loss and full trace error for noncommuting $B,F$, balanced attainment and both population regimes of Theorem 1042.1. For the collapse and displacement scales it included $\tau=10^{-10}$ with displacement parameter $10^{-27}$ and $\tau=10^{-36}$ with displacement parameter $10^{-5}$. The proof above gives the limiting constant and its attaining or approximating directions.

**Corollary 1042.2 (A strict gap at fixed normalized spectral bounds).** If $p>q$, put $x_0=(p+q)/2$ and
$$
 \eta=\min\left\{\frac{q m}{p M}(p-q),\ x_0+q-2M(x_0,q)\right\}>0 .
$$
Within the fixed normalized spectral interval of §1041, the same estimate holds with leading coefficient $2+4q-2\eta$.

*Proof.* For the dual variables $x,y$ in Theorem 1042.1,
$$
 q-y=q\,\operatorname{tr}(F(I-X^*X))
 \ \ge\ \frac{qm}{pM}(p-x).
$$
This follows from the spectral bounds and the equality of the traces of $I-X^*X$ and $I-XX^*$. If $x\le x_0$, the arithmetic mean bound gives $1+2M(x,y)-x+y\le1+2y\le1+2q-\eta$. If $x\ge x_0$, monotonicity in $y$ and concavity in $x$ bound the dual cost by $1+2M(x_0,q)-x_0+q\le1+2q-\eta$. Apply the same loss and return comparison as in the theorem. $\square$

## 追加锚（本行以下为增补区）

## 1043. The sharp all-spectral diagonal differential before reference collapse

Sections 1041–1042 prove a sharp finite-displacement estimate within each fixed normalized environmental spectral interval. Here the displacement is differentiated first. This order of limits permits arbitrary finite faithful environmental densities, with no common spectral interval, no bound on dimension or contrast, and no relation between their eigenbases. The resulting diagonal-marginal coefficient is still the sharp $C(p,q)$ of Theorem 1042.1. All logarithms are natural and all trace errors are unhalved.

**Theorem 1043.1 (All-spectral directional bound and sharp collapse coefficient).** Let $B,F>0$ be density matrices on any finite-dimensional environment, with ordinary traces $\operatorname{Tr}_E B=\operatorname{Tr}_E F=1$. Fix $p,q>0$, $p+q=1$, and put $P=\operatorname{diag}(p,q)$. For $0<\tau<1$, write $h=1-\tau$, $l=\tau$, $Q=\operatorname{diag}(h,l)$, and set

$$
\begin{aligned}
 R_0&=\begin{pmatrix}pB&0\\0&qF\end{pmatrix},&
 A&=\begin{pmatrix}hB&0\\0&lF\end{pmatrix},\\
 Z&=\sqrt{hl}\begin{pmatrix}0&W\\W^*&0\end{pmatrix},&
 \rho_u&=R_0+uD,\qquad \sigma_u=A+uZ.
\end{aligned}
\tag{1043.1}
$$

Assume $D=D^*$, $\operatorname{Tr}_E D=0$ as a retained matrix, and $\operatorname{Tr}_E W=0$. For sufficiently small real $u$ these are faithful physical states, and their actual retained marginals are exactly $P,Q$. Define the true loss and actual ordinary return by

$$
\begin{aligned}
 \Delta(u)&=D(\rho_u\Vert\sigma_u)-D(P\Vert Q),\\
 Y_u&=\sqrt{\sigma_u}\bigl(Q^{-1/2}P Q^{-1/2}\otimes I_E\bigr)
           \sqrt{\sigma_u},\qquad
 e(u)=\|\rho_u-Y_u\|_1,\\
 a&=\frac{q/l}{p/h},\qquad
 C(p,q)=4\bigl[q+M(\min(p,q),q)\bigr],\qquad
 M(x,y)=\int_0^1x^v y^{1-v}\,dv .
\end{aligned}
\tag{1043.2}
$$

There is one finite nonnegative function $\varepsilon(a)$, defined for $a>1$ and tending to zero as $a\to\infty$, such that, whenever $a>1$, every nonzero admissible direction satisfies

$$
 \mathcal S_\tau(B,F;D,W)
 :=\lim_{u\to0,\ u\ne0}\frac{e(u)^2}{\Delta(u)}
 \le C(p,q)+4\varepsilon(a).
\tag{1043.3}
$$

The limit exists, with positive loss for all sufficiently small nonzero $u$. The error term is independent of $B,F$, their dimension and the direction. For each fixed $p,q$ the coefficient is sharp:

$$
 \lim_{\tau\downarrow0}\ \sup_{B,F,D,W}\mathcal S_\tau(B,F;D,W)
       =C(p,q),
\tag{1043.4}
$$

where the supremum ranges over all finite faithful environmental densities and all nonzero admissible directions. The same upper error in (1043.3) applies when $p,q$ move, provided $a\to\infty$.

The score in (1043.3) takes $u\to0$ at each fixed finite datum before the collapse limit. Spectra, dimension, populations and directions can be chosen anew at each $\tau$ before taking that differential. This is not a uniform finite-displacement remainder over escaping spectra: a joint limit with $u=u_\tau\ne0$ is not covered without further estimates. The joint finite-displacement theorem of §§1041–1042 retains its stated spectral hypotheses.

*Proof.* We use ordinary physical traces throughout this section, rather than the normalized representation of §1041.

*The actual finite Hessian and return derivative.* At $u=0$ the loss and recovery error vanish exactly. Put $\mathcal T_U=\mathrm D\log_U$. Analyticity at each fixed faithful pair gives

$$
\begin{aligned}
 \Delta(u)&=\frac{u^2}{2}H+O(|u|^3),\qquad
 e(u)=|u|\|D-J\|_1+O(u^2),\\
 H&=\operatorname{Tr}D\mathcal T_{R_0}(D)
       -2\operatorname{Tr}D\mathcal T_A(Z)
       -\operatorname{Tr}R_0\,\mathrm D^2\log_A[Z,Z],\\
 J&=\left.\frac{d}{du}Y_u\right|_{u=0},\qquad
 \mathrm D^2\log_A[Z,Z]
       =-2\int_0^\infty(A+tI)^{-1}Z(A+tI)^{-1}Z(A+tI)^{-1}\,dt.
\end{aligned}
\tag{1043.5}
$$

These remainders are asserted for the fixed datum only. The first derivative of the loss is zero: $\log R_0-\log A=\operatorname{diag}(\log(p/h),\log(q/l))\otimes I_E$ pairs to zero with $D$, and $\mathcal T_A(Z)$ has only retained off-diagonal blocks, so its trace against $R_0$ is zero.

Use separate eigenbases for $B,F$. On a retained cross link let the source eigenvalues be $x=p b_i$, $y=q f_j$ and the reference eigenvalues be $c=h b_i$, $d=l f_j$. Thus the likelihoods $\lambda=x/c=p/h$ and $\mu=y/d=q/l$ are constant across links. For $v=D_{01,ij}$ and $z=Z_{01,ij}$ define

$$
\begin{aligned}
 L(c,d)&=\frac{\log c-\log d}{c-d}=\frac1{M(c,d)},\\
 I_{ccd}&=\int_0^\infty\frac{dt}{(c+t)^2(d+t)},\qquad
 I_{cdd}=\int_0^\infty\frac{dt}{(c+t)(d+t)^2},\\
 A_{xy;cd}&=xI_{ccd}+yI_{cdd},\qquad
 j=\frac{\lambda\sqrt c+\mu\sqrt d}{\sqrt c+\sqrt d}.
\end{aligned}
\tag{1043.6}
$$

Divided differences always have their continuous values at equal arguments. The contribution to $J_{01,ij}$ is $jz$, since the square-root derivative $K_A=\mathrm D(\sqrt{\cdot})_A[Z]$ satisfies $(K_A)_{01,ij}=z/(\sqrt c+\sqrt d)$ and both factors of the physical root sandwich must be differentiated. The diagonal retained blocks of $J$ vanish. The full Hessian is the sum of the link forms

$$
 H_{ij}=2\left[\frac{|v|^2}{M(x,y)}
             -2\operatorname{Re}(\overline v z)L(c,d)
             +A_{xy;cd}|z|^2\right]
\tag{1043.7}
$$

and the diagonal retained-block cost

$$
 H_{\rm diag}
 =\sum_{ii'}\frac{|(D_{00})_{ii'}|^2}{M(x_i,x_{i'})}
       +\sum_{jj'}\frac{|(D_{11})_{jj'}|^2}{M(y_j,y_{j'})}.
\tag{1043.8}
$$

In particular (1043.7), with its finite reference eigenvalues, is the actual Hessian, not its collapse approximation. Write $m_{xy}=M(x,y)$ and complete the square:

$$
\begin{aligned}
 H_{ij}&=2\left[\frac{|v-m_{xy}L(c,d)z|^2}{m_{xy}}
                         +V|z|^2\right],\\
 V&=A_{xy;cd}-m_{xy}L(c,d)^2,\qquad
 g_{ij}=\frac{\bigl(j-m_{xy}L(c,d)\bigr)^2}{V}.
\end{aligned}
\tag{1043.9}
$$

Once $V>0$ is proved, the squared dual norm of the real functional $2\operatorname{Re}(\overline X(v-jz))$ for this link form is exactly $2|X|^2(m_{xy}+g_{ij})$.

*Scalar reduction and positivity, including exact resonance.* Put

$$
 s=y/x,\qquad k=d/c=s/a,\qquad t=\log a,\qquad
 m=M(1,s),\qquad L(k)=\frac{\log k}{k-1},\qquad
 f=\frac{tm}{a-1}.
\tag{1043.10}
$$

After dividing source eigenvalues by $x$ and reference eigenvalues by $c$, the link is $(1,s;1,k)$. Its curvature is $\widetilde V=(c^2/x)V$, its root coefficient is $\widetilde j=(c/x)j$, and $g_{ij}=x g_a(s)$. Direct integration gives

$$
\begin{aligned}
 I_{11k}&=\frac{1-L(k)}{k-1},\qquad
 I_{1kk}=\frac{L(k)-1/k}{k-1},\\
 I_{11k}+s I_{1kk}
   &=\frac{a-1+(1-s)L(k)}{1-k},\\
 \widetilde V&=\frac{(a-1)(1-fL(k))}{1-k},\qquad
 \widetilde j-mL(k)=\frac{(a-1)(\sqrt k-f)}{1-k},\\
 g_a(s)&=\frac{(a-1)(\sqrt k-f)^2}{(1-k)(1-fL(k))}.
\end{aligned}
\tag{1043.11}
$$

For the two algebraic simplifications use $m\log s=s-1$ and $\log s=t+\log k$; both identities extend through $s=1$. The expression $1-fL(k)$ has the sign of $1-k$. Indeed

$$
 fL(k)=\frac{M(1,ak)}{M(1,a)M(1,k)}.
\tag{1043.12}
$$

Subtracting the denominator from the numerator is the covariance of $a^v$ and $k^v$ under uniform $v\in[0,1]$. Its sign follows from

$$
 \operatorname{Cov}(a^v,k^v)
 =\frac12\int_0^1\!\int_0^1
       (a^v-a^w)(k^v-k^w)\,dv\,dw.
$$

For $a>1$ it is strictly positive if $k>1$ and strictly negative if $0<k<1$. This proves $\widetilde V>0$ off resonance.

At the actual reference resonance $c=d$, equivalently $k=1$ and $s=a$, set $f_a(k)=tM(1,ak)/(a-1)$. Then

$$
\begin{aligned}
 f_a(1)&=1,\qquad
 f_a'(1)=\frac{\int_0^1v a^v\,dv}{\int_0^1a^v\,dv}
             =\frac a{a-1}-\frac1{\log a}>\frac12,\\
 L(1)&=1,\qquad L'(1)=-\frac12,\\
 \widetilde V\big|_{k=1}=g_a(a)
   &=(a-1)\left(f_a'(1)-\frac12\right)
     =\frac{a+1}{2}-\frac{a-1}{\log a}>0.
\end{aligned}
\tag{1043.13}
$$

The strict derivative inequality is the positive covariance of $v$ and $a^v$. The same value follows directly from $I_{111}=1/2$, $\widetilde j=(1+a)/2$ and $m=(a-1)/\log a$. Thus no pole or kernel is hidden at resonance. Equations (1043.8)–(1043.13) prove $H>0$ for every nonzero $(D,W)$, hence

$$
 \mathcal S_\tau(B,F;D,W)=\frac{2\|D-J\|_1^2}{H}.
\tag{1043.14}
$$

*Uniform control at both spectral ends.* We prove the scalar statement

$$
 \limsup_{a\to\infty}\ \sup_{s>0}
       \frac{g_a(s)-s}{1+s}\le0.
\tag{1043.15}
$$

First suppose $s\le\sqrt a$, so $k\le a^{-1/2}$. If $s\le1$, then $m\le1$ and $m(-\log s)=1-s\le1$. If $1\le s\le\sqrt a$, then $m\le s$ and $-\log k\le t$. Therefore, respectively,

$$
 0\le fL(k)\le\frac{t(t+1)}{(a-1)(1-a^{-1/2})},\qquad
 0\le fL(k)\le\frac{t^2\sqrt a}{(a-1)(1-a^{-1/2})}.
\tag{1043.16}
$$

Both bounds tend to zero. Thus $(1-k)(1-fL(k))=1+o(1)$ uniformly in this whole range. Also $(\sqrt k-f)^2\le k+f^2$ and $m^2/(1+s)\le\max(1,s)\le\sqrt a$, whence

$$
 (a-1)(\sqrt k-f)^2
       \le s+\frac{t^2\sqrt a}{a-1}(1+s).
\tag{1043.17}
$$

This proves $g_a(s)\le s+o(1)(1+s)$ uniformly for $s\le\sqrt a$.

For the remaining range $s\ge\sqrt a$, we have $s\to\infty$ and $\log s\ge t/2$. The exact identity

$$
 f=k\frac{1-1/s}{1-1/a}\frac{t}{\log s},\qquad
 \frac{g_a(s)}s
 =\frac{(1-1/a)(\sqrt k-f)^2}{k(1-k)(1-fL(k))}
\tag{1043.18}
$$

implies $f=O(k)$ uniformly in this range. Along every sequence we can pass to a subsequence with $k$ converging in the compactified interval $[0,\infty]$.

If $k\to0$, then $f/\sqrt k\to0$ and $fL(k)=O(k|\log k|)\to0$. Formula (1043.18) gives $g_a(s)/s\to1$. This covers the lower reference-pair scale even when the source-pair ratio $s$ itself diverges.

If $k\to k_0\in(0,\infty)$, the formula

$$
 f_a(k)=\frac{a}{a-1}\left(k-\frac1a\right)
                  \frac{t}{t+\log k}
$$

gives $f_a(k)\to k$ locally in $C^1$ on $(0,\infty)$. Away from $k_0=1$, (1043.18) consequently tends to

$$
 R(k_0)=\frac{(1-\sqrt{k_0})^2}{1-k_0+k_0\log k_0}.
\tag{1043.19}
$$

This remains true through arbitrary approaches to resonance. To see this without dividing two uncontrolled errors, divide $\sqrt k-f_a(k)$ and $1-f_a(k)L(k)$ separately by $k-1$. Both numerators vanish exactly at $1$ for every $a$, so their quotients are integrals of their first derivatives between $1$ and $k$. Local $C^1$ convergence gives limiting quotients $-1/2$ and $-1/2$ at $k_0=1$; their substitution in (1043.18) gives $R(1)=1/2$. Exact $k=1$ also gives this limit by (1043.13). For $r=\sqrt{k_0}$ the denominator in (1043.19) minus its numerator is

$$
 2r(1-r+r\log r)\ge0,
\tag{1043.20}
$$

because $1-r+r\log r$ has minimum zero at $r=1$. Thus $R(k_0)\le1$, including resonance by continuity.

Finally, if $k\to\infty$, write $w=\log k\to\infty$. Since $\log s=t+w$, (1043.18) yields

$$
 fL(k)\sim\frac{tw}{t+w}\longrightarrow\infty.
\tag{1043.21}
$$

Here both $t,w\to\infty$, and their displayed harmonic expression diverges. Since $f=O(k)$, the quantity $(\sqrt k-f)^2/[k(k-1)]$ stays bounded. The two negative factors in the denominator of (1043.18) give $g_a(s)/s\to0$. This controls the upper reference-pair scale with no restriction on its rate of escape.

These cases prove (1043.15): a violating sequence would have one of the subsequences just treated, while $(g_a(s)-s)/(1+s)=(s/(1+s))(g_a(s)/s-1)$ in the second range. For a quantitative choice define

$$
 \varepsilon(a)=\max\left\{0,\ \sup_{s>0}\frac{g_a(s)-s}{1+s}\right\}.
\tag{1043.22}
$$

For each fixed $a>1$ this is finite. The expression is continuous through $s=a$ by (1043.13), tends to zero as $s\downarrow0$, and tends to $-1$ as $s\to\infty$. The last assertion follows from (1043.11): at fixed $a$, $f=O(s/\log s)$, $fL(k)\to a\log a/(a-1)>1$, and $g_a(s)/s\to0$. Equation (1043.15) now proves $\varepsilon(a)\to0$. Returning to physical eigenvalues gives the uniform link bound

$$
 g_{ij}\le y_j+\varepsilon(a)(x_i+y_j).
\tag{1043.23}
$$

*One physical sign test over the whole environment.* Let $T$ be any Hermitian contraction on the actual joint space and put $X=T_{01}$. For (1043.8), the inverse BKM form has logarithmic-mean coefficients, bounded by the arithmetic means. Since $T^2\le I$, its diagonal retained-block dual cost is at most

$$
 1-x_*-y_*,\qquad
 x_*:=\sum_{ij}x_i|X_{ij}|^2\le p,\qquad
 y_*:=\sum_{ij}y_j|X_{ij}|^2\le q.
\tag{1043.24}
$$

Indeed $T_{00}^2+XX^*\le I$ and $T_{11}^2+X^*X\le I$, and $\sum_i x_i=p$, $\sum_j y_j=q$. The exact cross-link dual expression from (1043.9), together with (1043.23), is at most

$$
 2\sum_{ij}M(x_i,y_j)|X_{ij}|^2+2y_*
                   +2\varepsilon(a)(x_*+y_*)
 \le 2M(x_*,y_*)+2y_*+2\varepsilon(a).
\tag{1043.25}
$$

The last logarithmic-mean inequality follows by weighted Hölder at every exponent $v\in(0,1)$ and integration in $v$. The continuous extension covers $x_*=y_*=0$. Dropping the zero partial-trace constraints when computing these dual forms only enlarges the space, so weighted Cauchy–Schwarz yields

$$
 |\operatorname{Tr}T(D-J)|^2
 \le H\bigl[1+2M(x_*,y_*)-x_*+y_*+2\varepsilon(a)\bigr].
\tag{1043.26}
$$

The bracket without its error increases in $y_*$, so take $y_*=q$. The function $x\mapsto2M(x,q)-x$ is concave with derivative zero at $x=q$, and hence maximizes on $[0,p]$ at $x=\min(p,q)$. Using $p+q=1$, the resulting value of $1+2M(x,q)-x+q$ is $C(p,q)/2$. Finally take the single joint test $T=\operatorname{sign}(D-J)$. Trace-norm duality and (1043.14) prove (1043.3). This test is one physical contraction on the whole environment; independent signs on individual spectral links are not assumed.

*Sharpness from the physical witnesses of §1042.* For $p\le q$, use the faithful environmental densities $B=F=I_2/2$. With $K=\operatorname{diag}(1,-1)$ and $T=\left(\begin{smallmatrix}0&K\\K&0\end{smallmatrix}\right)$, the physical directions are $D=M(p,q)T/2$ and $W=-K/2$. Their environmental traces vanish. At fixed environment, as $\tau\downarrow0$, (1043.5) and the ordinary derivative give

$$
 H\longrightarrow2\bigl(M(p,q)+q\bigr),\qquad
 \|D-J\|_1\longrightarrow2\bigl(M(p,q)+q\bigr).
$$

Thus their directional scores tend to $C(p,q)$, consistently with the stronger joint-limit conclusion of Theorem 1042.1.

For $p>q$, keep the physical four-dimensional densities from that theorem,

$$
 B=\operatorname{diag}(q/p,1-q/p)\otimes I_2/2,\qquad
 F=\operatorname{diag}(1-\delta,\delta)\otimes I_2/2,
 \qquad 0<\delta<1.
\tag{1043.27}
$$

At the first environmental position let $T$ be the retained swap tensored with $K$; at the second let it be retained identity tensored with $K$. Put $D=\mathcal T_{R_0}^{-1}(T)$ and $W=-\sqrt B\,T_{01}\sqrt F$. These are the physical, trace-one versions of the directions in §1042. All environmental partial traces vanish by the sign factor. For fixed $\delta$ they are admissible at every sufficiently small displacement, and their limiting energy and signed residual pairing are both

$$
 G_\delta=1-q+q(1-\delta)+2M(q,q(1-\delta)).
\tag{1043.28}
$$

Consequently their collapse limit has score at least $2G_\delta$. Let $\delta\downarrow0$ after taking the displacement differential and collapse limit; this gives $2+4q=C(p,q)$. No uniform remainder in $\delta$ is needed. Together with (1043.3) this proves (1043.4).

The scalar error in (1043.23) depends only on $a$, and its total contribution in (1043.25) uses only $\operatorname{Tr}R_0=1$. Thus for moving positive populations $p_\tau,q_\tau$ with $a_\tau\to\infty$ they give, in absolute error,

$$
 \limsup\bigl[\mathcal S_\tau(B_\tau,F_\tau;D_\tau,W_\tau)
                    -C(p_\tau,q_\tau)\bigr]\le0,
\tag{1043.29}
$$

with the differential taken first for each datum. This assertion needs divergence of the likelihood ratio $a$, rather than collapse of $\tau$ alone. $\square$

The supplied replay used 210-digit working precision and recorded four physical cases at $\tau=10^{-15}$. Its reference-pair ratios include actual exact resonance and both spectral ends:

| Reference eigenvalue pair ratio | Recorded ordinary full-trace score | Recorded extra polar cost | Quadrature agreement residual |
| --- | --- | --- | --- |
| $10^{-15}$ | $2.103733675818805250674$ | $0.2999994549307376$ | $1.4558\times10^{-200}$ |
| $1$ (exact resonance) | $0.5999999999999886864927$ | $0.1414148944977364$ | $3.0894\times10^{-200}$ |
| $5\times10^{54}$ | $0.009603915864656174367566$ | $0.000536955136835366$ | $3.4737\times10^{-71}$ |
| $2\times10^{-85}$ | $0.004928161367711172249644$ | $6.353354699078737\times10^{-18}$ | $6.3123\times10^{-44}$ |

These are the supplied physical evaluations, not a numerical maximization or a uniform remainder theorem. The last column reports the replay's quadrature agreement, not a rigorous numerical error certificate. The theorem is proved by the finite Hessian, exact resonance values, endpoint estimates and physical sign test above.

The scalar identities, physical Hessian and square-root derivatives were checked by the independent Codex CLI implementation. GPT Pro confirmed the compact spectral regime. The endpoint estimates above treat both escaping reference-pair ratios. The scope is the directional score with the displacement limit taken first at each datum. Uniform finite-displacement control over escaping environmental spectra and arbitrary coherent retained marginals remain open.

### A uniform error rate in the likelihood ratio

The upper error $\varepsilon(a)$ can be taken to be $O(\log\log a/\log a)$ as $a\to\infty$. Here is a direct estimate for the scalar coefficient $g_a(s)$ of this section. Use $t=\log a$, $k=s/a$, $f=M(1,s)/M(1,a)$, and $L(k)=\log k/(k-1)$. The limiting scalar function
$$
 R(k)=\frac{(1-\sqrt{k})^2}{1-k+k\log k},\qquad R(1)=\frac12
$$
is at most one. Its denominator exceeds its numerator away from resonance by $2r(1-r+r\log r)$ with $r=\sqrt{k}$.

If $s<1$, then $k<1/a$, $f\le t/(a-1)$ and $fL\le t(t+1)/[(a-1)(1-1/a)]$. The bound follows from $M(1,s)\le1$ and $M(1,s)(-\log s)=1-s$. Since $(\sqrt{k}-f)^2\le k+f^2$, the positive part of $[g_a(s)-s]/(1+s)$ is $O(t^2/a)$ on this interval.

If $1\le s<a$, then $k\le f\le\sqrt{k}$. The first inequality follows from the integral formula of $f$ as a weighted average of $k^v$ on $[0,1]$. The other follows because $f/\sqrt{k}$ is the ratio of $M(1,s)/\sqrt{s}$ to $M(1,a)/\sqrt{a}$, and $M(1,z)/\sqrt z$ increases with $|\log z|$. The function $b\mapsto(\sqrt{k}-b)^2/(1-bL(k))$ decreases on $[k,\sqrt{k}]$, since its derivative has the sign of $-2+(\sqrt{k}+b)L(k)\le0$. The last inequality uses the logarithmic mean lower bound by the geometric mean. Evaluating at $b=k$ gives $g_a(s)/s\le R(k)$.

If $s>a$, put $w=\log k>0$. Then $\sqrt{k}\le f\le k$ by the same integral and monotonicity arguments. Also $f/k\ge t/(t+w)$. For $0<w\le2\log t$ this implies
$$
 \frac{(k-f)L(k)}{kL(k)-1}
 \le\frac{w^2}{t(w-1+e^{-w})}
 \le \frac{3\max(1,w)}{t}.
$$
For $w\le1$ use $e^{-w}\ge1-w+w^2/3$. For $w\ge1$, the inequality $w-1+e^{-w}\ge w/3$ follows from its value and derivative at and after one. Since $(f-\sqrt{k})^2\le(k-\sqrt{k})^2$, it follows that $g_a(s)/s\le R(k)[1-3\max(1,w)/t]^{-1}$ for sufficiently large $t$. The continuous resonance value obeys the same bound. For $w\ge2\log t$, the explicit formula gives $fL(k)\ge tw/(t+w)\ge\log t$ for large $t$. Then $g_a(s)/s\le k/[(k-1)(fL(k)-1)]<1$. These estimates give the stated uniform upper error.

## 追加锚（本行以下为增补区）

## 1044. Sharp root-fidelity differential of the same physical return

**Theorem 1044.1 (An all-spectral fidelity coefficient for diagonal retained marginals).** Keep the faithful reference and source directions of §1043 and let $Y_u$ denote the ordinary return from the actual reference $\sigma_u$. Use root fidelity $F(\rho,Y)=\|\sqrt\rho\sqrt Y\|_1$. Define
$$
 K_*=\max_{s>0}\frac{M(1,s)+s}{1+s},
 \qquad M(1,s)=\int_0^1 s^v\,dv .
$$
As the larger retained likelihood divided by the smaller one tends to infinity, the sharp supremum of the differential ratios
$$
 \lim_{u\to0,\ u\ne0}\frac{2[1-F(\rho_u,Y_u)]}{\Delta(u)}
$$
is $K_*$. The upper estimate before the likelihood separation is $K_*+O(\log\log a/\log a)$ as $a=(q/l)/(p/h)\to\infty$. The estimate is uniform over environmental dimensions and spectra at the level of these differential ratios. In particular $1<K_*<3/2$.

*Proof.* Let $R_0$ be the faithful common state at $u=0$. Write $D=\rho'_0$, $J=Y'_0$, and $E=D-J$. In an eigenbasis of $R_0$ with eigenvalues $\zeta_i$ put
$$
 B(E)=\sum_{i,j}\frac{|E_{ij}|^2}{\zeta_i+\zeta_j}.
$$
The root fidelity has the expansion $1-F(\rho_u,Y_u)=u^2 B(E)/4+o(u^2)$. To prove it, use the positive minimizer $H_u$ of $\operatorname{Tr}(\rho_u H+Y_u H^{-1})/2$. It is the unique positive solution of $H_u\rho_u H_u=Y_u$, explicitly $\rho_u^{-1/2}(\rho_u^{1/2}Y_u\rho_u^{1/2})^{1/2}\rho_u^{-1/2}$. At this solution both trace terms equal the root fidelity. In fact the substitution $H=H_u^{1/2} K H_u^{1/2}$ reduces the sum of the two terms to the trace against one positive matrix of $K+K^{-1}\ge2I$, which also proves minimality. Differentiate the equation to obtain $R_0 H'_0+H'_0 R_0=-E$. The expansion of the two trace terms, each state having trace one, gives
$$
 F(\rho_u,Y_u)
 =1+\frac{u^2}{2}\operatorname{Tr}[E H'_0+R_0(H'_0)^2]+o(u^2)
 =1-\frac{u^2}{4}B(E)+o(u^2).
$$

Let $\mathcal H$ be the finite-reference entropy Hessian of §1043, so $\Delta(u)=u^2\mathcal H/2+o(u^2)$. Each off-diagonal retained link between eigenvalues $x,y$ of $R_0$ contributes $2|v-jz|^2/(x+y)$ to $B(E)$. Completing its entropy square gives
$$
 \frac{2|v-jz|^2}{x+y}
 \le \frac{M(x,y)+g_{\rm link}}{x+y}\mathcal H_{\rm link}.
$$
The scalar estimate of §1043 bounds this factor by $(M(x,y)+y)/(x+y)+O(\log\log a/\log a)$. In each diagonal retained block $J=0$. Its corresponding factor is $M(x,y)/(x+y)\le1/2$, where the identical-index value is $1/2$. Summing these nonnegative energies bounds $B(E)/\mathcal H$ by $K_*+O(\log\log a/\log a)$. The maximum defining $K_*$ is attained in $(1,\infty)$ because the objective there is $1+(M(1,s)-1)/(1+s)>1$, is at most one for $s\le1$, and tends to one as $s\to\infty$. Its value is strictly below $3/2$ by the arithmetic-mean bound and finiteness of the maximizer.

The maximizer is unique. With $r=(s-1)/(s+1)\in(0,1)$ and $A=\operatorname{atanh}r$, the objective is $(1+r)/2+r/(2A)$. The second derivative of $r/A$ is $2(r-A)/[(1-r^2)^2 A^3]<0$. The unique interior stationarity equation is $A^2+A=r/(1-r^2)$. Numerical evaluation gives $s\approx10.02019932$ and $K_*\approx1.264422869$.

To attain the supremum, fix this $s$, any faithful diagonal $P$, and choose two-dimensional diagonal $B,F$ so that one cross link with distinct environmental indices has positive source eigenvalues $x,y$ with $y/x=s$. Both conditional blocks can be chosen faithful by first taking $x$ small enough. Place the perturbations on just this retained cross link. The environmental trace of the link vanishes because its indices are distinct. In the exact completed-square coordinates choose $v-M(x,y)L(c,d)z=M(x,y)$ and $z=-(j-M(x,y)L(c,d))/V$, using the notation of §1043. Then the dual inequality for this link is attained. For each finite $a>1$ sufficiently small real movement gives faithful states. Since $g_{\rm link}/x\to s$ for fixed $s$, their differential ratio tends to $K_*$. $\square$

**Corollary 1044.2 (The bounded-$N\Delta$ comparison on physical local experiments).** Consider finitely many labels with faithful diagonal retained states and a common reference path as in §1043, and let $d(u)$ be the maximum true loss over labels. For fixed physical data, if $N d(u)\to b<\infty$ as $u\to0$, the limit superior of the worst half-trace error of the common ordinary return on $N$ copies is at most
$$
 \sqrt{1-\exp(-K_a b)},\qquad
 K_a=K_*+\max_i \varepsilon(a_i).
$$
Here each $a_i$ is its likelihood ratio and $\varepsilon(a)=O(\log\log a/\log a)$ is a uniform scalar upper error from §1043 for large $a$. Taking the likelihood-separation limit after these local comparisons gives the same bound with $K_*$. The forward comparison is exact by the physical partial trace.

*Proof.* At fixed data the theorem gives $2(1-F_i)\le(K_a+o(1))\Delta_i$. A label with zero Hessian has an exact return in this chart. The maximum over finitely many labels preserves the small-error term. Since root fidelity multiplies over copies, $\liminf F_i^{2N}\ge\exp(-K_a b)$ uniformly over the label set. The Fuchs–van de Graaf inequality gives the claimed half-trace comparison. The reverse channel is the ordinary return for the same actual reference for every label. $\square$

## 追加锚（本行以下为增补区）

## 1045. Uniform finite-displacement sharp bounds for the diagonal-retained ordinary return

The all-spectral differential bounds of §§1043–1044 extend to actual
finite displacements with a uniform loss-relative remainder. The
smallness condition is relative operator smallness at the physical
source and reference centers. No fixed spectral bounds on the
environmental densities, dimension bound, or lower bound on either
retained population is imposed. All logarithms are natural. The
one-copy trace norm is unhalved; fidelity means root fidelity.

**Theorem 1045.1 (Uniform finite trace and fidelity bounds).** Let
$B,F>0$ be density matrices on any finite-dimensional environment,
and let $p,q,h,l>0$, $p+q=h+l=1$. On the retained qubit and environment
put
$$
\begin{gathered}
 P=\operatorname{diag}(p,q),\qquad Q=\operatorname{diag}(h,l),\qquad
 R_0=\operatorname{diag}(pB,qF),\qquad A=\operatorname{diag}(hB,lF),\\
 \rho=R_0+D,\qquad \sigma=A+Z,\qquad
 Z=\sqrt{hl}\begin{pmatrix}0&W\\W^*&0\end{pmatrix},\\
 D=D^*,\qquad \operatorname{Tr}_E D=0,\qquad
 \operatorname{Tr}_E W=0,\\
 \lambda=p/h,\qquad \mu=q/l,\qquad
 T=\operatorname{diag}(\lambda,\mu)\otimes I_E,\qquad
 a=\mu/\lambda\ge2,\\
 \alpha=\max\{\|R_0^{-1/2}DR_0^{-1/2}\|,
                 \|A^{-1/2}ZA^{-1/2}\|\}\le\tfrac12.
\end{gathered}
\tag{1045.1}
$$
The real displacement has been absorbed into $D,Z$. The states are
faithful and their actual retained marginals are exactly $P,Q$.
Define the true loss and the actual ordinary Petz return by
$$
\begin{gathered}
 \Delta=D(\rho\Vert\sigma)-D(P\Vert Q),\qquad
 Y=\sqrt\sigma\,T\sqrt\sigma,\qquad e=\|\rho-Y\|_1,\\
 \mathrm F(\rho,Y)=\|\sqrt\rho\sqrt Y\|_1,\qquad
 C(p,q)=4[q+M(\min(p,q),q)],\qquad
 M(x,y)=\int_0^1x^v y^{1-v}\,dv,\\
 K_*=\max_{s>0}\frac{M(1,s)+s}{1+s}
       =1.264422869\ldots .
\end{gathered}
\tag{1045.2}
$$
Let $H$ be the Hessian at zero of the true loss along
$(R_0+uD,A+uZ)$, as in (1043.5), and use exactly the scalar upper
error $\varepsilon(a)$ of (1043.22). There is a universal constant
$c$, independent of all the data in (1045.1), such that
$$
\begin{gathered}
 \frac{H}{2(1+\alpha)}\le\Delta\le\frac{H}{2(1-\alpha)},\\
 e^2\le[C(p,q)+4\varepsilon(a)+c\alpha]\Delta,\\
 2[1-\mathrm F(\rho,Y)]
       \le[K_*+\varepsilon(a)+c\alpha]\Delta.
\end{gathered}
\tag{1045.3}
$$
Enlarging the same universal constant if necessary, for
$\alpha\le1/4$ one also has
$$
 -2\log\mathrm F(\rho,Y)
       \le[K_*+\varepsilon(a)+c\alpha]\Delta.
\tag{1045.4}
$$
Here $\varepsilon(a)\ge0$ is bounded on $[2,\infty)$ and tends to
zero, with the rate $O(\log\log a/\log a)$ proved in §1043. Thus
$a\ge2$ suffices for uniform nonlinear control; a large likelihood
ratio gives the stated small spectral error. Neither collapse of
$l$ alone nor a bound on the separate populations replaces this
likelihood condition. If $H=0$, then $D=Z=0$ and $\rho=Y=R_0$.
The limiting coefficients $C(p,q)$, for every fixed positive $p,q$,
and $K_*$ are sharp as $a\to\infty$, $\alpha\to0$.

*Proof.* We retain ordinary physical traces and the full finite
Hessian throughout.

*Exact loss, including the whole resolvent integral.* On the
Hilbert–Schmidt space use $\langle X,Y\rangle=\operatorname{Tr}X^*Y$
and
$$
 \mathsf A_t(u)=L_{A+uZ}+tR_{R_0+uD},\qquad
 X_t=X_t^{\rm ret}\otimes I_E,\qquad
 X_t^{\rm ret}=(L_Q+tR_P)^{-1}P.
$$
For any faithful states $\eta,\xi$, the scalar integral for
$-\log$ applied to $L_\xi R_\eta^{-1}$ gives
$$
 D(\eta\Vert\xi)=\int_0^\infty
 \left[\langle\eta,(L_\xi+tR_\eta)^{-1}\eta\rangle
                      -\frac{\operatorname{Tr}\eta}{1+t}\right]dt.
\tag{1045.5}
$$
Indeed the test vector is $\eta^{1/2}=R_\eta^{-1/2}\eta$, and
$(L_\xi R_\eta^{-1}+tI)^{-1}
=R_\eta^{1/2}(L_\xi+tR_\eta)^{-1}R_\eta^{1/2}$.
The marginal identities imply
$$
 \langle R_0+uD,X_t\rangle
 =\langle P,X_t^{\rm ret}\rangle
 =\langle X_t,\mathsf A_t(u)X_t\rangle.
$$
For the last equality, the two terms are
$\operatorname{Tr}QX_t^{\rm ret}(X_t^{\rm ret})^*$ and
$t\operatorname{Tr}P(X_t^{\rm ret})^*X_t^{\rm ret}$;
only the actual marginals are used. Completing the Hilbert–Schmidt
square in the difference of (1045.5) and its marginal version yields
the exact identity
$$
 \Delta(u)=\int_0^\infty
   \langle b_t(u),\mathsf A_t(u)^{-1}b_t(u)\rangle\,dt,\qquad
 b_t(u)=R_0+uD-(A+uZ)X_t-tX_t(R_0+uD).
\tag{1045.6}
$$
Here $X_t^{\rm ret}=\operatorname{diag}(p/(h+tp),q/(l+tq))$.
Each central block has $b_t(0)=0$, so
$b_t(u)=u b'_t$, where $b'_t=D-ZX_t-tX_tD$. Positive superoperator
order gives, for $|u|\alpha<1$,
$$
 (1-|u|\alpha)\mathsf A_t(0)
 \le\mathsf A_t(u)\le(1+|u|\alpha)\mathsf A_t(0).
$$
Inverse order and (1045.6) therefore imply
$$
 \frac{u^2\mathcal E}{1+|u|\alpha}
 \le\Delta(u)\le\frac{u^2\mathcal E}{1-|u|\alpha},\qquad
 \mathcal E=\int_0^\infty
       \langle b'_t,\mathsf A_t(0)^{-1}b'_t\rangle\,dt.
\tag{1045.7}
$$
The lower comparison at any nonzero physical $u$ proves
$\mathcal E<\infty$ from finiteness of the exact entropy gap.
At fixed data $\Delta(u)=u^2H/2+o(u^2)$ by (1043.5); sending
$u\to0$ in (1045.7) identifies $\mathcal E=H/2$. Taking $u=1$
proves the loss sandwich. This controls the completed Hessian,
including cancellation between source and reference variations,
without a tail truncation or separate large-log estimates.

*A positive square-root defect and its weighted size.* Put
$$
 C=\sqrt A,\qquad K=\sqrt{A+Z}-C,\qquad
 K_1=(L_C+R_C)^{-1}Z,\qquad \mathcal M=K_1-K.
$$
With $R_s=(A+sI)^{-1}$, resolvent subtraction in the square-root
integral gives
$$
 \begin{aligned}
 \mathcal M&=\frac1\pi\int_0^\infty s^{1/2}
   R_s Z(A+Z+sI)^{-1}Z R_s\,ds\ge0,\\
 \mathcal M_2&=\frac1\pi\int_0^\infty s^{1/2}
                       R_s ZR_s ZR_s\,ds,\qquad
 0\le\mathcal M\le\frac{\mathcal M_2}{1-\alpha}.
 \end{aligned}
\tag{1045.8}
$$
Writing $Z=A^{1/2}VA^{1/2}$ with $\|V\|\le\alpha$ shows
$ZR_sZ\le\alpha^2A$. Consequently
$$
 \mathcal M_2\le\frac{\alpha^2}{2}C,\qquad
 C\mathcal M_2+\mathcal M_2C=K_1^2.
\tag{1045.9}
$$
The integral constant follows from
$\pi^{-1}\int_0^\infty s^{1/2}a/(a+s)^2\,ds=\sqrt a/2$.
For the second identity expand
$\sqrt{A+uZ}=C+uK_1-u^2\mathcal M_2+O(u^3)$ at the fixed
faithful $A$, square it, and compare the coefficient of $u^2$.
In particular $2\operatorname{Tr}C\mathcal M_2=\|K_1\|_2^2$.
Positivity and (1045.8)–(1045.9) give
$$
 \begin{aligned}
 \|\mathcal M\|_2^2
 &\le\frac{\alpha^2}{2(1-\alpha)}\operatorname{Tr}C\mathcal M
 \le\frac{\alpha^2}{4(1-\alpha)^2}\|K_1\|_2^2.
 \end{aligned}
\tag{1045.10}
$$
$K_1$ is entirely off diagonal between the two retained blocks.
Since $T$ has scalar blocks, if $r=\|K_1T^{1/2}\|_2$, then
$$
 r^2=\frac{\lambda+\mu}{2}\|K_1\|_2^2,\qquad
 \|\mathcal MT^{1/2}\|_2
 \le\sqrt{\max(\lambda,\mu)}\|\mathcal M\|_2
 \le\frac{\alpha}{\sqrt2(1-\alpha)}r
 \le\sqrt2\alpha r.
\tag{1045.11}
$$
Thus no block-diagonality of the full defect $\mathcal M$ is needed.
The quadratic $\mathcal M_2$ is block diagonal, whereas the full
defect can contain higher odd-order off-diagonal terms.

The column weights also give $r\le\alpha$. In a joint eigenbasis
of $A,T$, with reference eigenvalues $a_j$, one has
$$
 (K_1)_{ij}=\frac{\sqrt{a_i a_j}}{\sqrt{a_i}+\sqrt{a_j}}V_{ij},
 \qquad
 \sum_i|(K_1)_{ij}|^2\le a_j\sum_i|V_{ij}|^2\le a_j\alpha^2.
$$
Multiply by $T_j$ and sum, using $\operatorname{Tr}AT=1$.
The actual return has linear term $J=K_1TC+CTK_1$, and exactly
$$
 Y-R_0-J=-\mathcal MTC-CT\mathcal M+KTK.
$$
Schatten Cauchy–Schwarz, $\|CT^{1/2}\|_2=1$, (1045.11), and
$r\le\alpha\le1/2$ show
$$
 \|Y-R_0-J\|_1
 \le2\sqrt2\alpha r+(1+\sqrt2\alpha)^2r^2
 \le6\alpha r.
\tag{1045.12}
$$

*The Hessian pays uniformly for the root cost.* On a cross link
use the notation of (1043.6)–(1043.13): source eigenvalues $x,y$,
reference eigenvalues $c,d$, $x/c=\lambda$, $y/d=\mu$,
$k=d/c$, $s=y/x=ak$, and $z=Z_{01,ij}$. The exact completed form is
$$
 H_{ij}=2\left[\frac{|v-M(x,y)L(c,d)z|^2}{M(x,y)}+V|z|^2\right],
 \quad V=A_{xy;cd}-M(x,y)L(c,d)^2>0.
\tag{1045.13}
$$
The contribution to $r^2$ is
$w|z|^2$, where $w=(\lambda+\mu)/(\sqrt c+\sqrt d)^2$.
Put $L(k)=\log k/(k-1)$,
$f_a(k)=M(1,ak)/M(1,a)$, and $\Phi_a(k)=f_a(k)L(k)$. The exact
scalar formula for $V$ gives
$$
 \frac Vw=\mathcal R_a(k)
 :=\frac{a-1}{a+1}\frac{1+\sqrt k}{1-\sqrt k}
                      [1-\Phi_a(k)],\qquad
 \Phi_a(k)=\frac{M(1,ak)}{M(1,a)M(1,k)}.
\tag{1045.14}
$$
The ratio $\Phi_a(k)$ is $\mathbb E_a[k^v]/\mathbb E_1[k^v]$,
where $\mathbb E_a$ has density $a^v/M(1,a)$ on $[0,1]$.
Its derivative with respect to $\log a$ is
$\operatorname{Cov}_a(v,k^v)/\mathbb E_1[k^v]$. This is negative
for $k<1$ and positive for $k>1$. At $a=1$, $\Phi_1(k)=1$.
Thus the positive expression $\mathcal R_a(k)$ is nondecreasing
in $a>1$ on either side of $k=1$: both its positive prefactor and
the appropriate magnitude of $1-\Phi_a(k)$ increase. In particular
$\mathcal R_a(k)\ge\mathcal R_2(k)$ for $a\ge2$.

All three potentially singular values are explicit:
$$
 \begin{gathered}
 \Phi_2(0)=\log2,\qquad \Phi_2(\infty)=2\log2,\\
 \mathcal R_2(0)=\frac{1-\log2}{3}>0,\qquad
 \mathcal R_2(\infty)=\frac{2\log2-1}{3}>0,\\
 f'_2(1)=2-\frac1{\log2}>\frac12,\qquad
 \Phi'_2(1)=f'_2(1)-\frac12=\frac32-\frac1{\log2}>0,\\
 \mathcal R_2(1)=\frac43\left(\frac32-\frac1{\log2}\right)>0.
 \end{gathered}
\tag{1045.15}
$$
Endpoint values mean limits. The derivative identities follow
from $f_a'(1)=\mathbb E_a[v]$ and $L'(1)=-1/2$; positivity is
strict covariance with the increasing tilt. At resonance the
factor $(1+\sqrt k)/(1-\sqrt k)$ is asymptotic to $-4/(k-1)$,
giving the last limit. Away from resonance strict covariance gives
$\mathcal R_2(k)>0$. It extends continuously and positively to the
compactified interval $[0,\infty]$. Hence
$$
 r_0:=\min_{k\in[0,\infty]}\mathcal R_2(k)>0,\qquad
 r^2\le\frac{H}{2r_0}\quad(a\ge2).
\tag{1045.16}
$$
The last inequality follows by summing (1045.13); the diagonal
retained-block Hessian is nonnegative. If $H=0$, (1045.16) forces
$Z=0$, and the positive source BKM form then forces $D=0$.

*The trace bound.* Write $E=D-J$. The physical sign test of
(1043.24)–(1043.26) gives
$$
 \|E\|_1^2\le[C(p,q)/2+2\varepsilon(a)]H.
\tag{1045.17}
$$
In particular this uses one contraction $\operatorname{sign}E$ on
the whole physical environment. Recall that its cross-link dual
cost is $2\sum_{ij}[M(x_i,y_j)+g_{ij}]|X_{ij}|^2$, with
$X=(\operatorname{sign}E)_{01}$ and
$g_{ij}\le y_j+\varepsilon(a)(x_i+y_j)$. Its diagonal cost is at
most $1-x_*-y_*$, where
$x_*=\sum_{ij}x_i|X_{ij}|^2\le p$ and
$y_*=\sum_{ij}y_j|X_{ij}|^2\le q$. Weighted Hölder
under the logarithmic-mean integral bounds the total by
$1+2M(x_*,y_*)-x_*+y_*+2\varepsilon(a)$. Maximizing first in $y_*$
and then in $x_*$ gives $C(p,q)/2+2\varepsilon(a)$, as in §1043.
Thus no independent signs on links have been used.

By (1045.12), (1045.16), and (1045.17),
$$
 e\le\sqrt H\left[\sqrt{C(p,q)/2+2\varepsilon(a)}
                          +\frac{6\alpha}{\sqrt{2r_0}}\right].
\tag{1045.18}
$$
For completeness $\varepsilon$ is bounded uniformly for $a\ge2$.
Its scalar definition (1043.22) is locally bounded in $a>1$:
the resonance formula is continuous, while
$[g_a(s)-s]/(1+s)$ tends uniformly to $0$ at $s=0$ and to $-1$
at $s=\infty$ when $a$ lies in a compact subinterval of $(1,\infty)$.
These statements follow directly from (1043.11), with
$f_a(k)=M(1,ak)/M(1,a)$. Combine this with
$\varepsilon(a)\to0$ from §1043. Since $C(p,q)\le6$,
squaring (1045.18) and using $H\le2(1+\alpha)\Delta$ proves
the trace inequality with a universal coefficient of $\alpha$.

*Fidelity: a least-squares gauge with a uniform operator bound.*
Let
$$
 S=\sqrt{R_0}=CT^{1/2},\qquad
 \mathscr A=\sqrt\rho=S+L+E_A,\qquad
 \mathscr B=\sqrt\sigma\,T^{1/2}=S+G+E_B,
$$
where $L=(L_S+R_S)^{-1}D$, $G=K_1T^{1/2}$,
$E_B=-\mathcal MT^{1/2}$. These are amplitudes of $\rho,Y$:
$\mathscr A\mathscr A^*=\rho$ and
$\mathscr B\mathscr B^*=Y$. Both have Hilbert–Schmidt norm one,
since $\operatorname{Tr}Y=\operatorname{Tr}T\sigma
=\operatorname{Tr}[(Q^{-1/2}PQ^{-1/2})Q]=1$.
Applying (1045.8)–(1045.10) to the source root, and (1045.11) to
the reference root, gives
$$
 \|E_A\|_2\le\frac{\alpha}{2(1-\alpha)}\|L\|_2,
 \qquad \|E_B\|_2\le\sqrt2\alpha\|G\|_2.
\tag{1045.19}
$$
In an eigenbasis of $S$ with eigenvalues $s_i>0$, put
$\mathcal B(V)=\sum_{ij}|V_{ij}|^2/(s_i^2+s_j^2)$.
The link calculation of §1044, using the same exact
$g_{ij}\le y_j+\varepsilon(a)(x_i+y_j)$, says
$$
 \mathcal B(E)\le[K_*+\varepsilon(a)]H.
\tag{1045.20}
$$
Indeed the factor on a cross link is
$[M(x,y)+g_{ij}]/(x+y)$, and on a diagonal retained block it is
$M(x,y)/(x+y)\le1/2$. Also
$$
 \|L\|_2^2\le\mathcal B(D),\qquad
 \mathcal B(J)\le2\|G\|_2^2,\qquad
 \|L\|_2+\|G\|_2\le c_0\sqrt H.
\tag{1045.21}
$$
The first inequality uses $(s_i+s_j)^2\ge s_i^2+s_j^2$.
For the second, $J=GS+SG^*$ and scalar Cauchy–Schwarz bounds each
$|G_{ij}s_j+s_i\overline{G_{ji}}|^2/(s_i^2+s_j^2)$ by
$|G_{ij}|^2+|G_{ji}|^2$. The third follows from
$\mathcal B(D)\le2\mathcal B(E)+2\mathcal B(J)$,
(1045.16), and boundedness of $\varepsilon$.

Put $V_0=G-L$ and choose the skew-adjoint matrix
$$
 U_{ij}=-\frac{s_i(V_0)_{ij}-s_j\overline{(V_0)_{ji}}}
                       {s_i^2+s_j^2}.
\tag{1045.22}
$$
This is the orthogonal least-squares solution over the real
Hilbert space of skew-adjoint matrices:
$$
 \min_{U^*=-U}\|V_0+SU\|_2^2
       =\frac{\mathcal B(E)}2,\qquad
 \|SU\|_2\le\|V_0\|_2.
\tag{1045.23}
$$
To verify the normalization, for $i<j$ minimize
$|w+s_i u|^2+|w'-s_j\overline u|^2$; its minimum is
$|s_jw+s_i\overline{w'}|^2/(s_i^2+s_j^2)$.
Since $E=-(V_0S+SV_0^*)$, this is precisely half the two-index
contribution to $\mathcal B(E)$. On a diagonal index the residual
is $\operatorname{Re}(V_0)_{ii}$ and gives the same factor $1/2$.
Orthogonality to $SU$ proves the projection bound.

An entrywise bound would not control $\|U\|$ in moving dimensions.
Here there is instead a dimension-free Fourier multiplier bound.
For the $L$ contribution in (1045.22), the kernel on the relative
matrix $R_0^{-1/2}DR_0^{-1/2}$, up to its sign, is
$$
 \frac{s_i s_j}{s_i^2+s_j^2}\frac{s_i-s_j}{s_i+s_j}.
$$
For the $G$ contribution, write $x_i=\sqrt{a_i}$ for reference
root eigenvalues, so $s_i=\sqrt{T_i}x_i$. Its kernel on
$A^{-1/2}ZA^{-1/2}$ is, again up to sign,
$$
 \frac{s_i s_j}{s_i^2+s_j^2}\frac{x_i-x_j}{x_i+x_j}.
$$
On each of the four retained block pairs both have the form
$g_b(\log s_i-\log s_j)$, with
$$
 g_b(t)=\frac{\tanh((t-b)/2)}{2\cosh t},\qquad
 b=0\ \hbox{or}\ \tfrac12(\log T_i-\log T_j).
$$
The functions $\tanh((t-b)/2)$ and their first two derivatives
are uniformly bounded in $t,b$. The function
$(2\cosh t)^{-1}$ and its first two derivatives are integrable.
The product rule therefore proves
$\sup_b(\|g_b\|_{L^1}+\|g_b''\|_{L^1})<\infty$.
With $\widehat g(\xi)=\int g(t)e^{-i\xi t}\,dt$, the bounds
$|\widehat g_b(\xi)|\le\|g_b\|_1$ and
$|\widehat g_b(\xi)|\le\|g_b''\|_1/\xi^2$ imply
$\sup_b\|\widehat g_b\|_1<\infty$. Fourier inversion represents
the Schur map on a block as
$$
 X\longmapsto\frac1{2\pi}\int_{\mathbb R}\widehat g_b(\xi)
    \operatorname{diag}(s_i^{i\xi})X
    \operatorname{diag}(s_j^{-i\xi})\,d\xi.
$$
Each integrand preserves the operator norm. The four block
projections are contractions; summing their bounds for the two
relative perturbations proves
$$
 \|U\|\le c_1\alpha.
\tag{1045.24}
$$
In particular the bound is independent of the shift $b$, hence of
the ratio of the two populations and reference weights.

Now use the actual unitary $e^U$. Subtracting its linear part gives
$$
 \mathscr B e^U-\mathscr A
 =V_0+SU+(E_B-E_A)+S(e^U-I-U)
                         +(\mathscr B-S)(e^U-I).
$$
The power series and (1045.24) bound
$\|S(e^U-I-U)\|_2$ by
$c\|SU\|_2\|U\|$. Also $\|e^U-I\|\le\|U\|$ because $U$
is skew-adjoint. Equations (1045.19), (1045.21), and (1045.23)
therefore prove
$$
 \|\mathscr B e^U-\mathscr A\|_2
 \le\sqrt{\mathcal B(E)/2}+c_2\alpha\sqrt H.
\tag{1045.25}
$$
The amplitude variational identity gives
$2(1-\mathrm F(\rho,Y))\le\|\mathscr B e^U-\mathscr A\|_2^2$.
Use (1045.20), then $H\le2(1+\alpha)\Delta$, to obtain the
fidelity inequality in (1045.3). All constants are universal.

For (1045.4), the column argument used above, now at $R_0$,
also gives $\|L\|_2\le\alpha$, while $\|G\|_2\le\alpha$.
Equations (1045.19) imply
$\|\mathscr A-S\|_2\le2\alpha$ and
$\|\mathscr B-S\|_2\le2\alpha$. Thus the identity gauge gives
$1-\mathrm F\le8\alpha^2$. For $\alpha\le1/4$ it follows that
$$
 -2\log\mathrm F
 \le\frac{2(1-\mathrm F)}{1-8\alpha^2}
 \le\frac{K_*+\varepsilon(a)+c\alpha}{1-8\alpha^2}\Delta.
$$
Boundedness of $\varepsilon$ absorbs the extra factor into a
universal multiple of $\alpha$, proving (1045.4).

*Sharpness.* At each fixed faithful datum one may scale $(D,Z)$
by an arbitrarily small nonzero real number, making $\alpha\to0$.
The true-loss and fidelity expansions then give exactly the
differential ratios of §§1043–1044. Their physical witnesses
therefore supply lower bounds for the present finite-displacement
suprema. For $p\le q$, the trace witness has $B=F=I_2/2$ and the
signed retained-swap directions of §1043. For $p>q$, its faithful
four-dimensional witness has the limiting score $2G_\delta$ of
(1043.28), tending to $2+4q=C(p,q)$ as $\delta\downarrow0$.
Take the displacement limit at each datum, then $a\to\infty$,
and finally $\delta\downarrow0$ when needed. Equivalently choose
a diagonal sequence of nonzero finite displacements tending to
zero sufficiently fast at each datum. The upper bound (1045.3)
then proves sharpness of $C(p,q)$.

For fidelity the single cross-link witness of §1044 has
$y/x=s_*$, where $s_*=10.02019932\ldots$ maximizes
$[M(1,s)+s]/(1+s)$. Choose distinct environmental indices so
the perturbation has zero environmental trace, and choose the
completed-square coordinates
$v-M(x,y)L(c,d)z=M(x,y)$ and
$z=-(j-M(x,y)L(c,d))/V$.
Since $g_{ij}/x\to s_*$ at fixed $s_*$, these faithful physical
witnesses give limiting ratio $K_*$. The same lower coefficient
applies to $-2\log\mathrm F$, since
$-\log\mathrm F\sim1-\mathrm F$ at each fixed datum.
This proves the asserted sharpness. $\square$

**Corollary 1045.2 (One common return for moving label sets).** At
each stage $n$ let $I_n$ be any nonempty finite label set, whose
cardinality may increase. The labels share the same actual reference
$$
 \sigma_n=\operatorname{diag}(h_nB_n,l_nF_n)+Z_n
$$
and have sources
$\rho_{n,i}=\operatorname{diag}(p_{n,i}B_n,q_{n,i}F_n)+D_{n,i}$
as in (1045.1). All dimensions, densities, populations and
perturbations may move. Define
$$
 \begin{gathered}
 a_{n,i}=\frac{q_{n,i}/l_n}{p_{n,i}/h_n}\ge2,\qquad
 \alpha_{n,i}=\max\{\|R_{0,n,i}^{-1/2}D_{n,i}R_{0,n,i}^{-1/2}\|,
                         \|A_n^{-1/2}Z_nA_n^{-1/2}\|\},\\
 \alpha_n=\max_{i\in I_n}\alpha_{n,i}\le\tfrac14,\qquad
 \varepsilon_n=\max_{i\in I_n}\varepsilon(a_{n,i}),\qquad
 d_n=\max_{i\in I_n}\Delta_{n,i},\qquad
 \kappa_n=K_*+\varepsilon_n+c\alpha_n.
 \end{gathered}
$$
The single CPTP channel
$$
 \mathcal R_n(X)=\sqrt{\sigma_n}
       (Q_n^{-1/2}XQ_n^{-1/2}\otimes I_E)\sqrt{\sigma_n}
\tag{1045.26}
$$
is the ordinary return for every label. Write
$Y_{n,i}=\mathcal R_n(P_{n,i})$. Individually,
$$
 \begin{gathered}
 \|\rho_{n,i}-Y_{n,i}\|_1^2
 \le[C(p_{n,i},q_{n,i})+4\varepsilon(a_{n,i})
                                  +c\alpha_{n,i}]\Delta_{n,i},\\
 \mathrm F(\rho_{n,i},Y_{n,i})
 \ge\exp\!\left[-\tfrac12
    (K_*+\varepsilon(a_{n,i})+c\alpha_{n,i})\Delta_{n,i}\right].
 \end{gathered}
\tag{1045.27}
$$
For every positive integer $N$ the same decoder on each copy gives
$$
 \begin{aligned}
 \|\rho_{n,i}^{\otimes N}-Y_{n,i}^{\otimes N}\|_1
 &\le2\sqrt{1-\exp[-(K_*+\varepsilon(a_{n,i})
                              +c\alpha_{n,i})N\Delta_{n,i}]},\\
 \max_{i\in I_n}
       \|\rho_{n,i}^{\otimes N}-Y_{n,i}^{\otimes N}\|_1
 &\le2\sqrt{1-\exp(-\kappa_nNd_n)}.
 \end{aligned}
\tag{1045.28}
$$
Consequently, if $\alpha_n\to0$,
$\min_{i\in I_n}a_{n,i}\to\infty$, and
$\limsup_n N_nd_n\le b<\infty$, then
$$
 \limsup_n\max_{i\in I_n}
       \|\rho_{n,i}^{\otimes N_n}-Y_{n,i}^{\otimes N_n}\|_1
 \le2\sqrt{1-\exp(-K_*b)}.
\tag{1045.29}
$$
There is no cardinality factor or requirement that $d_n\to0$.
For uniform separation $a_{n,i}\ge A_0\ge2$ one can instead
use $\sup_{a\ge A_0}\varepsilon(a)$; it tends to zero as
$A_0\to\infty$. Dividing these full trace errors by two gives the
half-trace convention of Corollary 1044.2. The forward channel,
physical partial trace on every copy, has exactly zero comparison
error.

*Proof.* Complete positivity of (1045.26) is immediate from its
form. Trace preservation follows from
$\operatorname{Tr}_E\sigma_n=Q_n$:
$\operatorname{Tr}\mathcal R_n(X)=\operatorname{Tr}X$ for every
$X$. In particular it is one channel, independent of $i$.
Theorem 1045.1 gives (1045.27) with universal constants, even
when the label set changes. On products, the actual true loss is
$N\Delta_{n,i}$ by additivity of relative entropy, the ordinary
return is exactly $\mathcal R_n^{\otimes N}$, and root fidelity
is $\mathrm F(\rho_{n,i},Y_{n,i})^N$. The
Fuchs–van de Graaf inequality therefore gives (1045.28).
Uniform vanishing of $\varepsilon_n$ and $\alpha_n$ proves
(1045.29). The logarithmic one-copy bound is why bounded
$N_nd_n$ suffices without a separate small-loss expansion.
Labels of zero loss have exact returns by the positive Hessian
and loss sandwich, so need no exception in these formulas.
$\square$

The mathematical inputs are the physical finite Hessian,
completed-square scalar coefficient, whole-environment trace
test and sharp physical witnesses of §§1043–1044 at Theory
revision 5af30f80d0da3c09de237c12d40e94a3a84157c7. The finite
resolvent loss argument is supplied in `petz-affine-loss-owner.txt`;
the square-root and fidelity-gauge arguments are supplied in
`petz-root-owner.txt`, both in the parent research directory.
The weighted defect proof, explicit distinction between $f'_2(1)$
and $(f_2L)'(1)$, and logarithmic fidelity transfer are written
out here. The amplitude variational identity and
Fuchs–van de Graaf inequality are standard inputs. This is an
ordinary proof extending the diagonal-retained chart; arbitrary
coherent retained marginals are outside its hypotheses. The
separate exact symbolic replay verifies the least-squares
identity only. No Lean formalization, repository build, official
acceptance, or external publication-priority claim is made.

## 追加锚（本行以下为增补区）

## 1046. Finite loss at equality for a general physical channel

**Proposition 1046.1 (Finite relative loss with fixed channel outputs).**
Let $\Phi$ be a finite-dimensional CPTP map and let $\rho_0,\sigma_0$
be density matrices satisfying $\operatorname{supp}\rho_0\subseteq
\operatorname{supp}\sigma_0$ and equality in Umegaki data processing.
Let $D,Z$ be Hermitian directions with $\Phi(D)=\Phi(Z)=0$ and

$$
-\alpha\rho_0\le D\le\alpha\rho_0,\qquad
-\alpha\sigma_0\le Z\le\alpha\sigma_0,\qquad 0\le\alpha<1.
$$

For $\Delta(u)=D(\rho_0+uD\Vert\sigma_0+uZ)
-D(\Phi(\rho_0)\Vert\Phi(\sigma_0))$, put $H=\Delta''(0)$.
Then for $|u|\alpha<1$ one has

$$
\frac{u^2H}{2(1+|u|\alpha)}
\le \Delta(u)
\le \frac{u^2H}{2(1-|u|\alpha)}.
$$

The constants apply to every finite dimension and every spectrum,
including a singular source with fixed support.

*Proof.* Restrict to the input support of $\sigma_0$ and the output
support of $Q=\Phi(\sigma_0)$ as in Continuation II, Theorem 180.1.
Let $P=\Phi(\rho_0)$, $K_t=(L_Q+tR_P)^{-1}P$, and
$X_t=\Phi^*(K_t)$ on the restricted spaces. Both output states are
fixed along the physical path, so $X_t$ is fixed for each $t>0$.
The general-channel resolvent loss identity in that theorem has
three nonnegative terms at each $t$. The first is the quadratic
in the residual $\rho_u-(L_{\sigma_u}+tR_{\rho_u})X_t$, and the other
two are traces of positive Schwarz defects of $\Phi^*$ against
$\sigma_u$ and $t\rho_u$.

At $u=0$, continuity and equality of the total loss to zero force
every term to vanish at every $t>0$. The two Schwarz traces also
vanish for the displaced pair by the upper Loewner comparisons
against their respective initial states. Thus the actual loss is
the integral of the quadratic in the residual
$u[D-(L_Z+tR_D)X_t]$. Set $A_t=L_{\sigma_0}+tR_{\rho_0}$. The comparison

$$
(1-|u|\alpha)A_t\le L_{\sigma_u}+tR_{\rho_u}
                      \le(1+|u|\alpha)A_t
$$

gives the stated factors applied to the integral with the inverse
$A_t^{-1}$ and the factor $u^2$. The eigenvalue assumptions keep both
supports fixed. The entropy on the fixed source support and the log
of the reference on its support are analytic near $u=0$. The integral
with the initial inverse is finite by the lower comparison at any
admissible nonzero $u$. Dividing by $u^2$ and sending $u$ to zero
identifies it with $H/2$. $\square$

The proposition uses the exact physical channel identity of
[Continuation II, §180](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_II.md).
The finite ordinary-return estimates in §1045 use the stronger
structure of the diagonal-marginal chart there.

## 追加锚（本行以下为增补区）

## 1047. A positive sufficient-pair projection at arbitrary fixed faithful outputs

Fix faithful density matrices $P,Q$ on a finite retained space $R$ of
dimension $d$. They may commute, coincide, or generate a reducible
algebra. The result below is global in the physical input pair. In
particular, it requires neither a small displacement nor an input
spectral floor. Logarithms are natural, $\|\cdot\|_1$ is the full trace
norm, $\|\cdot\|_2$ is the Hilbert–Schmidt norm, and
$\mathrm F(\eta,\xi)=\|\sqrt\eta\sqrt\xi\|_1$ is root fidelity.
This section appends to Theory revision
`b4af1eba906373a6141c6fbb729091044919488b`.

**Theorem 1047.1 (Global fixed-output sufficiency and ordinary return).**
There is a finite constant $C(P,Q)$ with the following properties.
For every finite-dimensional CPTP map $\Phi$ and density matrices
$\rho,\sigma$ whose actual outputs are $\Phi(\rho)=P$ and
$\Phi(\sigma)=Q$, put

$$
\begin{gathered}
 \Delta=D(\rho\Vert\sigma)-D(P\Vert Q),\\
 \mathcal R_{\sigma,\Phi}(X)
 =\sqrt\sigma\,\Phi^*(Q^{-1/2}XQ^{-1/2})\sqrt\sigma,
 \qquad Y=\mathcal R_{\sigma,\Phi}(P).
\end{gathered}
\tag{1047.1}
$$

Then $\mathcal R_{\sigma,\Phi}$ is CPTP, $Y$ is a density matrix, and

$$
 \|\rho-Y\|_1^2\le4C(P,Q)^2\Delta,
 \qquad
 2[1-\mathrm F(\rho,Y)]\le C(P,Q)^2\Delta.
\tag{1047.2}
$$

For the physical partial trace $\Phi=\operatorname{Tr}_E$ there is,
moreover, an explicit common positive projection of the pair onto
an exactly sufficient pair $(\rho_c,\sigma_c)$ with the same actual
retained marginals $P,Q$, such that

$$
\begin{gathered}
 D(\rho_c\Vert\sigma_c)=D(P\Vert Q),\qquad
 \mathcal R_{\sigma_c,\operatorname{Tr}_E}(P)=\rho_c,\\
 \|\sqrt\rho-\sqrt{\rho_c}\|_2^2
 +\|\sqrt\sigma-\sqrt{\sigma_c}\|_2^2
 \le C(P,Q)^2\Delta.
\end{gathered}
\tag{1047.3}
$$

The construction and constant are independent of the dimension,
rank, spectrum and displacement of the inputs. Singular inputs
are included, using the extended relative entropy convention;
the estimates with infinite loss are immediate. For a general
$\Phi$, (1047.3) holds for its actual physical Stinespring dilation.
Its sufficient pair need not be supported on the original
Stinespring image.

*Proof.* We first assume that the two joint states on $R\otimes E$
are faithful. Retained operators below are lifted by $I_E$ when
they act on joint matrices. On Hilbert–Schmidt space write
$L_A(X)=AX$, $R_B(X)=XB$ and
$\langle X,Z\rangle=\operatorname{Tr}X^*Z$.

*The exact physical loss.* Define the retained matrices and the
joint residual by

$$
 K_t=(L_Q+tR_P)^{-1}P,\qquad
 \mathsf A_t=L_\sigma+tR_\rho,\qquad
 E_t=\rho-\sigma K_t-tK_t\rho.
$$

The exact partial-trace specialization of Continuation II,
[Theorem 180.1](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_II.md#180-finite-resolvent-tests-for-a-physical-channel),
is

$$
 \Delta=\int_0^\infty
       \langle E_t,\mathsf A_t^{-1}E_t\rangle\,dt.
\tag{1047.4}
$$

For completeness, the scalar resolvent formula for the logarithm
gives $D(\rho\Vert\sigma)$ as the integral of
$\langle\rho,\mathsf A_t^{-1}\rho\rangle-(1+t)^{-1}$.
Subtract its retained version. The trial matrix $K_t\otimes I_E$
has linear term $\langle\rho,K_t\rangle=\langle P,K_t\rangle$
and quadratic term
$\langle K_t,\mathsf A_tK_t\rangle
=\langle K_t,(L_Q+tR_P)K_t\rangle=\langle K_t,P\rangle$,
using the two actual marginals. Completing the square gives
(1047.4), with measure $dt$ and no additional factor. The Schwarz
defects in the general-channel theorem vanish because the
partial-trace adjoint is a unital homomorphism. This is the same
exact finite-loss mechanism used in §§1045–1046, rather than a
Hessian approximation.

*The fixed output algebra and the positive common center.* Put

$$
 S=Q^{-1/2}PQ^{-1/2},\qquad
 F_t=Q^{1/2}K_tP^{-1}Q^{1/2},\qquad
 \mathcal A=C^*(F_t,F_t^*:t\ge0).
\tag{1047.5}
$$

This is a finite output algebra. Indeed, in spectral projections
$Q_\ell,P_j$ with eigenvalues $q_\ell,p_j>0$,
$K_t=\sum_{\ell,j}(t+q_\ell/p_j)^{-1}Q_\ell P_j$.
Group coincident poles; the resulting finitely many residues,
and their adjoints after the fixed multiplication in (1047.5),
generate $\mathcal A$. Conversely they are recovered from finitely
many values of these rational functions. The defining Sylvester
equation gives

$$
\begin{gathered}
 QK_t+tK_tP=P,\qquad F_0=I,\qquad
 \lim_{t\to\infty}tF_t=S^{-1},\\
 Q^{-1/2}(I-tK_t)Q^{1/2}=F_t,\qquad
 Q^{1/2}K_tQ^{-1/2}=F_tS.
\end{gathered}
\tag{1047.6}
$$

Consequently $S,S^{1/2}$ belong to $\mathcal A$ by finite-dimensional
functional calculus. Choose a unitary Wedderburn decomposition

$$
 R=\bigoplus_a(\mathcal L_a\otimes\mathcal M_a),\qquad
 \mathcal A=\bigoplus_a
       (\mathcal B(\mathcal L_a)\otimes I_{\mathcal M_a}),\qquad
 \mathcal A'=\bigoplus_a
       (I_{\mathcal L_a}\otimes\mathcal B(\mathcal M_a)).
\tag{1047.7}
$$

Let $m_a=\dim\mathcal L_a$. The trace-preserving conditional
expectation $\mathcal E$ onto
$\mathcal A'\otimes\mathcal B(E)$ first pinches the summands and
then replaces each $\mathcal L_a$ factor by its normalized trace:

$$
 \mathcal E(B)=\bigoplus_a
    \frac{I_{\mathcal L_a}}{m_a}\otimes
       \operatorname{Tr}_{\mathcal L_a}(\Pi_aB\Pi_a).
\tag{1047.8}
$$

Normalize the physical pair and define

$$
\begin{gathered}
 U_\rho=S^{-1/2}Q^{-1/2}\rho Q^{-1/2}S^{-1/2},\qquad
 Z_\sigma=Q^{-1/2}\sigma Q^{-1/2},\\
 G=\mathcal E\bigl((U_\rho+Z_\sigma)/2\bigr)
      =\bigoplus_a I_{\mathcal L_a}\otimes G_a,\\
 \rho_c=Q^{1/2}S^{1/2}GS^{1/2}Q^{1/2},\qquad
 \sigma_c=Q^{1/2}GQ^{1/2},\\
 U=U_\rho-G,\qquad Z=Z_\sigma-G.
\end{gathered}
\tag{1047.9}
$$

Both normalized retained marginals are $I_R$, so
$\operatorname{Tr}_EG=I_R$. The centers are faithful density
matrices with retained marginals $P,Q$. Also $U,Z$ are Hermitian
and $\mathcal E(U+Z)=0$. The map taking the pair to these centers
is positive and linear on pairs of positive matrices; applying it
again leaves the centers unchanged. Thus it is an actual positive
projection, not a choice of a possibly nonpositive tangent center.

For the positive self-adjoint Hilbert–Schmidt map
$\mathsf T_0=L_{Q^{1/2}}R_{Q^{1/2}}$, (1047.6) gives the exact
normalized residual

$$
 \mathsf T_0^{-1}E_t
 =F_tS^{1/2}US^{1/2}-ZF_tS.
\tag{1047.10}
$$

The $G$ terms cancel because $G$ commutes with $\mathcal A$.
In particular the centers have identically zero residual and
zero true loss by (1047.4). Their ordinary recovery identity can
also be read off without an equality-classification assumption.
Zero residual says
$(L_{\sigma_c}+tR_{\rho_c})^{-1}\rho_c=K_t\otimes I_E$.
Integrating against $t^{-1/2}dt/\pi$ gives

$$
 \sigma_c^{-1/2}\sqrt{\rho_c}
       =(Q^{-1/2}\sqrt P)\otimes I_E.
\tag{1047.11}
$$

To check this integral, in mixed reference/source eigenbases its
scalar entry is
$\pi^{-1}\int_0^\infty t^{-1/2}r/(x+tr)\,dt=\sqrt{r/x}$.
Taking the left Gram after multiplying (1047.11) by
$\sqrt{\sigma_c}$ proves (1047.3)'s recovery identity. Thus the
global equality assertion here follows from the exact physical
loss, not from a statement about a local Hessian kernel.

*Paired fixed-size coercivity.* Diagonalize each $G_a$ on
$\mathcal M_a\otimes E$, writing its eigenvalues as $g_{a,i}>0$.
For a position $i$ in summand $a$ and $j$ in summand $b$, the
coefficients $U_{ij},Z_{ij}$ map $\mathcal L_b$ to $\mathcal L_a$.
They satisfy the adjoint relations at the reversed position.
For $a=b$, (1047.9) also says
$\operatorname{Tr}_{\mathcal L_a}(U_{ij}+Z_{ij})=0$.
Write $F_{t,a},S_a$ for the irreducible retained matrices in
(1047.7), and set

$$
 \mathcal L_{ab,t}(X,W)
 =F_{t,a}S_a^{1/2}XS_b^{1/2}-WF_{t,b}S_b.
\tag{1047.12}
$$

On all complex pairs $(X,W)$ of this size, with
$\operatorname{Tr}(X+W)=0$ when $a=b$, define the paired Gram form

$$
 \mathfrak q_{ab}(X,W)=\int_1^2
 \left[\|\mathcal L_{ab,t}(X,W)\|_2^2
       +\|\mathcal L_{ba,t}(X^*,W^*)\|_2^2\right]dt.
\tag{1047.13}
$$

Its kernel is zero. To see this, vanishing of both rational
functions on $[1,2]$ extends to $t=0$. The two equations there are

$$
 S_a^{1/2}XS_b^{1/2}=WS_b,\qquad
 S_b^{1/2}X^*S_a^{1/2}=W^*S_a.
$$

Substitute the first into the forward residual to get
$F_{t,a}W=WF_{t,b}$. Substitute the separately obtained second
equation into the reverse residual to get
$F_{t,b}W^*=W^*F_{t,a}$, and then take adjoints.
Hence $W$ intertwines both the generators and their adjoints.
The inequivalent irreducible summands in (1047.7) give $W=0$ if
$a\ne b$, and $W=zI_{\mathcal L_a}$ if $a=b$. In the latter case
the first equation gives $X=zI_{\mathcal L_a}$, and the trace
constraint gives $2m_az=0$. This proves the assertion, including
the Hermitian diagonal positions. Using only the forward equation
would not justify the adjoint intertwining.

Compactness of the finite-dimensional unit spheres, followed by
the minimum over the finitely many summand-pair types, therefore
gives $\gamma=\gamma(P,Q)>0$ such that

$$
 \mathfrak q_{ab}(X,W)
       \ge2\gamma(\|X\|_2^2+\|W\|_2^2).
\tag{1047.14}
$$

This is a finite retained Gram constant on the fixed interval
$[1,2]$. It contains no environmental eigenvalue or dimension.

*Global resolvent order after a nonunitary congruence.* If $B\ge0$
is any joint operator, then

$$
 B\le C_d\mathcal E(B),\qquad
 C_d=k\max_a m_a^2\le d^3,
\tag{1047.15}
$$

where $k$ is the number of summands. Indeed, pinching into the
$k$ summands costs at most $k$. Within a summand, pinching in an
$\mathcal L_a$ basis costs $m_a$, and each diagonal block is
bounded above by its partial trace over $\mathcal L_a$. This costs
another $m_a$ compared with (1047.8). This elementary positive
bound is uniform over $E$. Positivity in (1047.9) consequently gives
$U_\rho,Z_\sigma\le2C_dG$.

The transformed positive Hilbert–Schmidt operator is exactly

$$
 \mathsf B_t:=\mathsf T_0^{-1}\mathsf A_t\mathsf T_0^{-1}
 =L_{Z_\sigma}R_{Q^{-1}}
   +tL_{Q^{-1}}R_{S^{1/2}U_\rho S^{1/2}}.
\tag{1047.16}
$$

This is a congruence, not a unitary similarity. In particular,
the inverse quadratic is transformed by the same normalized
residual:

$$
 \langle E_t,\mathsf A_t^{-1}E_t\rangle
 =\langle\mathsf T_0^{-1}E_t,
              \mathsf B_t^{-1}\mathsf T_0^{-1}E_t\rangle.
\tag{1047.17}
$$

Put $q_- =\lambda_{\min}(Q)$, $q_+=\lambda_{\max}(Q)$,
$s_-=\lambda_{\min}(S)$ and $s_+=\|S\|$. Positive left and right
multipliers commute. Since $GS=SG$, on $1\le t\le2$ we have

$$
 \mathsf B_t\le B_0(L_G+R_G),\qquad
 B_0=\frac{2C_d}{q_-}\max\{1,2s_+\}.
\tag{1047.18}
$$

Apply inverse order in (1047.17) and restrict (1047.4) to $[1,2]$.
The inverse of $L_G+R_G$ divides the $(i,j)$ coefficient by
$g_{a,i}+g_{b,j}$. Pair each orientation with its adjoint and use
(1047.14). The weights are identical under reversal, so the factor
two in that equation cancels the double counting. It follows that

$$
 \Delta\ge\frac{\gamma}{B_0}\mathfrak E,\qquad
 \mathfrak E=\sum_{a,b}\sum_{i\in a,j\in b}
       \frac{\|U_{ij}\|_2^2+\|Z_{ij}\|_2^2}
            {g_{a,i}+g_{b,j}}.
\tag{1047.19}
$$

This is global coercivity in the weighted transverse directions.
No comparison of the actual inputs from below by their centers
has been used.

*Integrated root paths in the physical coordinates.* For a
faithful $A$ and Hermitian increment $H$, write
$h_A(H)^2=\langle H,(L_A+R_A)^{-1}H\rangle$. Applying the same
congruence as (1047.16) to the two center Sylvester operators gives

$$
\begin{aligned}
 \mathsf T_0^{-1}(L_{\rho_c}+R_{\rho_c})\mathsf T_0^{-1}
 &=L_{SG}R_{Q^{-1}}+L_{Q^{-1}}R_{SG}
       \ge\frac{s_-}{q_+}(L_G+R_G),\\
 \mathsf T_0^{-1}(L_{\sigma_c}+R_{\sigma_c})\mathsf T_0^{-1}
 &=L_GR_{Q^{-1}}+L_{Q^{-1}}R_G
       \ge\frac1{q_+}(L_G+R_G).
\end{aligned}
\tag{1047.20}
$$

The normalized increments are $S^{1/2}US^{1/2}$ and $Z$.
Multiplication by $S^{1/2}$ acts only on the $\mathcal L_a$ factors
and preserves the $G$ eigenspaces. Its two-sided Hilbert–Schmidt
cost is at most $s_+^2$. Thus, with
$a_0=q_+\max\{s_+^2/s_-,1\}$,

$$
 h_{\rho_c}(\rho-\rho_c)^2
 +h_{\sigma_c}(\sigma-\sigma_c)^2
       \le a_0\mathfrak E
       \le\frac{a_0B_0}{\gamma}\Delta.
\tag{1047.21}
$$

For any $A>0$, $T\ge0$, take $A_u=(1-u)A+uT$. The derivative
$K_u=\mathrm D\sqrt{A_u}[T-A]$ solves
$\sqrt{A_u}K_u+K_u\sqrt{A_u}=T-A$. In its eigenbasis,
$(\sqrt x+\sqrt y)^2\ge x+y$ gives

$$
 \|K_u\|_2^2
 \le h_{A_u}(T-A)^2
 \le(1-u)^{-1}h_A(T-A)^2,\qquad 0\le u<1.
$$

Integrating the norm, and using continuity at a possibly singular
endpoint, gives the weighted root-path bound

$$
 \|\sqrt T-\sqrt A\|_2\le2h_A(T-A).
\tag{1047.22}
$$

The factor two is $\int_0^1(1-u)^{-1/2}du$. Apply this to both
physical centers in (1047.21). With
$A_0^2=4a_0B_0/\gamma$, their squared root errors have sum at most
$A_0^2\Delta$. This proves the simultaneous assertion with a
constant depending only on $P,Q$, without a smallness restriction.

*The actual trace error and root fidelity.* Let

$$
 M=(Q^{-1/2}\sqrt P)\otimes I_E,\qquad
 A=\sqrt\rho,\qquad B=\sqrt\sigma\,M.
$$

Equation (1047.11) says $\sqrt{\sigma_c}M=\sqrt{\rho_c}$.
Equivalently one can match these two center amplitudes by a
unitary right gauge using their common left Gram; such a gauge
does not change $BB^*$. The physical amplitudes satisfy

$$
\begin{gathered}
 AA^*=\rho,\qquad
 BB^*=\sqrt\sigma(S\otimes I_E)\sqrt\sigma=Y,\\
 \|A\|_2^2=\|B\|_2^2=1,\\
 \|A-B\|_2
 \le\|\sqrt\rho-\sqrt{\rho_c}\|_2
       +\|M\|\,\|\sqrt\sigma-\sqrt{\sigma_c}\|_2
 \le C(P,Q)\sqrt\Delta,
\end{gathered}
\tag{1047.23}
$$

where one possible choice is
$C(P,Q)^2=(1+\|Q^{-1/2}\sqrt P\|^2)A_0^2$.
Here $\|B\|_2^2=\operatorname{Tr}\sigma(S\otimes I_E)
=\operatorname{Tr}QS=1$. Taking left Grams and using the Schatten
product inequality gives
$\|\rho-Y\|_1\le2\|A-B\|_2$. The amplitude variational formula
gives $2(1-\mathrm F(\rho,Y))\le\|A-B\|_2^2$. This proves exactly
(1047.2) for the actual returned density, and the larger constant
also covers (1047.3).

*Singular states with no loss penalty.* Fix any faithful density
$\tau$ on the same finite environment and regularize the pair
jointly by

$$
 \rho_\epsilon=(1-\epsilon)\rho+\epsilon P\otimes\tau,
 \qquad
 \sigma_\epsilon=(1-\epsilon)\sigma+\epsilon Q\otimes\tau.
\tag{1047.24}
$$

The actual outputs remain exactly $P,Q$, and both joint states
are faithful. The product pair has zero true loss. Joint convexity
of relative entropy therefore gives
$0\le\Delta_\epsilon\le(1-\epsilon)\Delta$ whenever
$\Delta<\infty$. The construction of $G$ and both centers is
linear; in particular
$G_\epsilon=(1-\epsilon)G+\epsilon I_R\otimes\tau$.
The centers converge to the positive centers in (1047.9).
Their zero-loss and recovery identities persist: for example joint
lower semicontinuity of relative entropy gives a limiting center
loss at most zero, and data processing gives at least zero.
The square root, the ordinary returned matrix with fixed $Q$,
the trace norm and root fidelity are all continuous in finite
dimension. Pass (1047.2)–(1047.3) to the limit. The same center
identities hold even for an infinite-loss original pair, since
they held for every regularized pair. Thus no original input
faithfulness or support floor is needed.

*Exact physical Stinespring transfer.* For a general CPTP map take
an actual isometry $V$ with
$\Phi(X)=\operatorname{Tr}_E(VXV^*)$. The lifted pair has the same
actual outputs $P,Q$ and the same loss, by isometric invariance of
relative entropy. It can be singular in the ambient space, so the
preceding regularization step applies there. Since
$\sqrt{V\sigma V^*}=V\sqrt\sigma V^*$,

$$
\begin{aligned}
 \widetilde Y
 &=\sqrt{V\sigma V^*}(S\otimes I_E)\sqrt{V\sigma V^*}\\
 &=V\sqrt\sigma\,\Phi^*(S)\sqrt\sigma V^*=VYV^*.
\end{aligned}
\tag{1047.25}
$$

Trace error and root fidelity are isometrically invariant, proving
(1047.2) on the original input. Complete positivity of
$\mathcal R_{\sigma,\Phi}$ follows from (1047.1), and
$\operatorname{Tr}\mathcal R_{\sigma,\Phi}(X)
=\operatorname{Tr}(Q Q^{-1/2}XQ^{-1/2})=\operatorname{Tr}X$.
This also verifies the asserted channel and normalization facts.
The simultaneous sufficient-pair conclusion is on the ambient
physical partial trace: compression of its centers to the original
image is not asserted to preserve sufficiency. $\square$

**Corollary 1047.2 (One ordinary decoder for repeated experiments).**
At stage $n$ let $\Phi_n$ be a finite CPTP map, let all labels
$i\in I_n$ share the same actual reference $\sigma_n$, and put
$P_{n,i}=\Phi_n(\rho_{n,i})>0$, $Q_n=\Phi_n(\sigma_n)>0$.
The finite label sets, input and output dimensions, and all states
may vary. Assume that constants from Theorem 1047.1 can be chosen
with the uniform output bound

$$
 \sup_n\max_{i\in I_n}C(P_{n,i},Q_n)\le C_*<\infty.
\tag{1047.26}
$$

Set $d_n=\max_i\Delta_{n,i}<\infty$, and let
$Y_{n,i}=\mathcal R_{\sigma_n,\Phi_n}(P_{n,i})$. For every positive
integer $N$, the single decoder
$\mathcal R_{\sigma_n,\Phi_n}^{\otimes N}$ obeys

$$
\begin{gathered}
 \mathrm F(\rho_{n,i},Y_{n,i})
      \ge(1-C_*^2\Delta_{n,i}/2)_+,\\
 \max_i\|\rho_{n,i}^{\otimes N}-Y_{n,i}^{\otimes N}\|_1
 \le2\sqrt{1-(1-C_*^2d_n/2)_+^{\,2N}}.
\end{gathered}
\tag{1047.27}
$$

If $N_n\to\infty$ and $\limsup_n N_nd_n\le b<\infty$, then

$$
 \limsup_n\max_i
       \|\rho_{n,i}^{\otimes N_n}-Y_{n,i}^{\otimes N_n}\|_1
       \le2\sqrt{1-e^{-C_*^2b}}.
\tag{1047.28}
$$

Dividing by two gives the half-trace comparison bound. There is
no label-cardinality factor. The forward experiment channel is
$\Phi_n^{\otimes N}$ and has exactly zero comparison error.

*Proof.* The recovery channel depends only on the common reference
and forward map. Theorem 1047.1 gives the first inequality in
(1047.27). Its actual return tensorizes, root fidelity is
multiplicative, and Fuchs–van de Graaf gives the second inequality.
In the stated limit, $d_n\to0$ and $N_nd_n^2\to0$. Consequently
$2N_n\log(1-C_*^2d_n/2)=-C_*^2N_nd_n+o(1)$, which proves
(1047.28), including zero-loss labels. $\square$

The uniform output-constant hypothesis (1047.26) is substantive.
For a moving output pair, the Gram constant can tend to zero when
the output algebra changes; inverse output spectral factors can
also diverge. Compactness inside a faithful region alone is not a
substitute for checking these constants across changing algebra
strata. Uniformity follows, for example, when the dimensions and
algebra types are fixed, the retained spectra stay uniformly
positive, and the paired Gram lower bounds stay uniformly positive.

The connected sharp local noncommuting analysis is reserved for
the subsequent §1048. For fixed faithful noncommuting qubit
outputs, its product-center chart recenters by the actual
environmental reference marginal, uses the full Hessian $H$ with
$\Delta=H/2+o(H)$, and optimizes the Bures quadratic form of the
source-minus-return derivative. The sharp leading coefficient is
the supremum of that Bures-to-Hessian quotient over one paired
environmental link and its eigenvalue ratio. Its finite local
loss-relative remainder and its sharpness require that separate
analysis; neither follows just by calling $C(P,Q)$ in (1047.2)
optimal. The present theorem supplies global control of both
transverse root errors, including every faithful commuting or
reducible output pair, at arbitrary physical displacement.

The common-center proof is supplied by the owner argument
`petz-owner-all-fixed-outputs.txt` in the parent research directory.
The exact physical loss and equality-to-ordinary-return input are
Continuation II, Theorem 180.1; §§1045–1046 supply the prior finite
resolvent and root-defect framework. The positive conditional
expectation, adjoint-paired coercivity, congruence and integrated
root paths are written out here. Ordinary recovery alone also
admits rank-only estimates through the logistic boundary argument
already used in `D5/S3/Quantum/Recovery/PetzSupportedLinearRank.lean`.
The additional conclusion here is simultaneous approximation by
an explicitly constructed exactly sufficient pair on the same
physical partial trace, with recovery as a consequence. This
fixed-output sufficient-pair constant is not a sharp universal
value of $C(2)$ or $C(3)$. A finite numerical replay of the
congruence and paired Gram form is supplementary; the argument
above is an ordinary mathematical proof, with no build or formal
verification claimed.

## 追加锚（本行以下为增补区）

## 1048. Common sufficient experiments and a separable environment

**Corollary 1048.1 (One sufficient family for fixed retained states).**
Let $\sigma$ and $\rho_1,\ldots,\rho_m$ be bipartite density matrices.
Suppose the retained states $Q,P_1,\ldots,P_m$ are fixed and faithful.
Write $\Delta_i=D(\rho_i\Vert\sigma)-D(P_i\Vert Q)$. There is a single
reference $\sigma_*$ and a family $\rho_{*,i}$ with the same retained
states and $D(\rho_{*,i}\Vert\sigma_*)=D(P_i\Vert Q)$ for every $i$.
Their squared Hilbert–Schmidt distances between the positive square
roots satisfy

$$
\|\sqrt\sigma-\sqrt{\sigma_*}\|_2^2
+\sum_i\|\sqrt{\rho_i}-\sqrt{\rho_{*,i}}\|_2^2
\le C(Q,P_1,\ldots,P_m)\sum_i\Delta_i .
$$

The construction and constant apply to every finite-dimensional
environment and to every separable type-I environment with normal
trace-class states.

*Proof.* Use the output algebra of §1047 generated jointly by the
operators $F_{i,t}$ for all labels, with $S_i=Q^{-1/2}P_iQ^{-1/2}$.
Let $Z_0=Q^{-1/2}\sigma Q^{-1/2}$ and
$U_{0,i}=S_i^{-1/2}Q^{-1/2}\rho_iQ^{-1/2}S_i^{-1/2}$.
Use the trace-preserving expectation onto the commutant to form
$G=\mathcal E((Z_0+\sum_i U_{0,i})/(m+1))$. The center formulas replace
all $m+1$ normalized inputs by this same $G$. Each retained marginal
is preserved, since the retained marginal of $G$ is the identity.
The residual of every center pair vanishes because $G$ commutes
with $F_{i,t}$ and $S_i$.

For the quantitative bound, put $Z=Z_0-G$ and $U_i=U_{0,i}-G$.
On each pair of eigenpositions of the commutant blocks of $G$, sum
the signed-adjoint paired Gram forms of §1047 over the labels.
At a null vector, the $t=0$ identities and their paired adjoints
reduce the residual equations to intertwiners for every $F_{i,t}$
and $F_{i,t}^*$. Thus $Z$ intertwines the full joint algebra on that
pair. Across distinct irreducible summands it vanishes. Within a
summand it is scalar on the irreducible factor, and every $U_i$
then equals the same scalar matrix at that pair. The conditional
expectation constraint $\mathcal E(Z+\sum_i U_i)=0$ sets it to zero.
This yields strict positivity on the finite complement for each
summand pair. The lower Gram constant depends only on the fixed
output family. There are finitely many summand pairs.

The order bound of §1047 now reads
$Z_0,U_{0,i}\le(m+1)d^3G$, with $d$ the retained dimension.
The congruence and inverse order bound the positive loss integrals
below by the sum of the Gram energies weighted by $1/(g_j+g_k)$.
These weights control the sum of the centered inverse Sylvester
energies for all $m+1$ states by the same centered lower order
comparison as in §1047. Integrating the square-root differential
proves the claimed estimate. For singular finite states, first mix
each state with a faithful product with the same retained state
and one shared environment density. Joint convexity bounds each
regularized loss by its original value times the unregularized
mixture weight. Continuity of the center formulas gives the limit.

For a separable environment choose finite-rank projections $E_n$
increasing strongly to the identity. Preserve the part in $E_n$
and send the trace outside it to one fixed unit vector in the
complement at that stage. This is an environmental CPTP map with
finite-dimensional range. Applied to each joint state, the
compression converges in trace norm and preserves the full retained
state. Data processing bounds its true loss by the original loss
for each label. The center formula is a bounded linear map on the
tuple of trace-class inputs, so the finite centers converge in trace
norm to its value on the original tuple. Lower semicontinuity of
relative entropy and data processing give exact equality of loss
for every limiting center pair. Powers–Størmer continuity gives
Hilbert–Schmidt convergence of their positive square roots and
passes the quantitative bound to the limit. $\square$

**Corollary 1048.2 (Tensor comparison by one exact sufficient experiment).**
For the family in Corollary 1048.1, set $b_N=N\sum_i\Delta_i$.
If the output family and its quantitative constants are fixed
and $b_N$ has finite limit superior $b$ along a sequence of
experiments, the limiting worst reverse half-trace deficiency
on $N$ copies is at most $\sqrt{1-e^{-Cb}}$. The forward comparison
is exact via the physical partial trace.

*Proof.* The ordinary recovery channel formed from $\sigma_*$ and
$Q$ simultaneously returns all the center states from their actual
retained marginals. It returns $\sigma_*$ from $Q$. For any true
state and its center, twice the root-fidelity loss is at most the
squared Hilbert–Schmidt distance of the positive square roots.
The bound of Corollary 1048.1 therefore applies uniformly to every
label, including the reference. Tensorization of root fidelity and
the Fuchs–van de Graaf inequality give the asserted half-trace
error for this one common decoder. $\square$

## 1049. Sharp dependence near a commuting retained pair

**Proposition 1049.1 (Inverse-square growth at a transverse crossing).**
Let $P_0=\operatorname{diag}(p_0,p_1)$ and
$Q=\operatorname{diag}(q_0,q_1)$ be faithful qubit states with
$P_0\ne Q$ and $q_0\ne q_1$. Set $P_\varepsilon=P_0+\varepsilon C$
for a fixed nonzero Hermitian off-diagonal $C$. For sufficiently
small nonzero real $\varepsilon$, consider approximation by an
exactly sufficient pair with unchanged retained states
$P_\varepsilon,Q$. The least uniform coefficient of the true loss
in the sum of squared square-root Hilbert–Schmidt distances is
$\Theta(|\varepsilon|^{-2})$. The same order holds for the sum of
squared full trace distances.

*Proof.* In the noncommuting qubit case the exact residual
commutant is scalar on the retained qubit. Indeed, for
$A_t=K_tP^{-1}Q$ the residues at the two extreme poles
$-q_{\min}/p_{\max}$ and $-q_{\max}/p_{\min}$ have ranges the two
distinct eigenspaces of $Q$. Each residue has a nonzero off-diagonal
entry in that eigenbasis. Commutation with both residues forces
a scalar. Thus a sufficient pair with these outputs is of the
form $(P_\varepsilon\otimes B,Q\otimes B)$ by the exact residual
identity, and the product construction gives the converse.

For the upper estimate set $B=(\operatorname{Tr}_R\rho+
\operatorname{Tr}_R\sigma)/2$ and use perturbations $X,W$ about
$(P_\varepsilon\otimes B,Q\otimes B)$.
On each environment matrix entry, $\operatorname{Tr}(X+W)=0$.
All order and root estimates in §1047 then have constants bounded
as $\varepsilon\to0$, apart from the least Gram eigenvalue for

$$
\mathscr E_{\varepsilon,t}(X,W)
=(I-tK_{\varepsilon,t})X-WK_{\varepsilon,t},
\qquad 1\le t\le2.
$$

At $\varepsilon=0$ its kernel on the indicated complex complement
consists of $(P_0U,QU)$, with $U$ diagonal and
$\operatorname{Tr}[(P_0+Q)U]=0$. This is one complex dimension.
Indeed the exact $t=0$ identity gives $X=WK_{0,0}$ and converts
the remaining identity to commutation of $Q^{-1}W$ with
$A_{0,t}=K_{0,t}P_0^{-1}Q$. Its diagonal entries
$q_i/(q_i+tp_i)$ are distinct at $t>0$.

If the derivative of the residual on a nonzero kernel vector
could be canceled by a first-order correction, rationality in
$t$ would give the cancellation at every $t\ge0$. The identity
at zero, followed by the commutator equations, would give
$[A_{0,t},U_1]+[\partial_\varepsilon A_{0,t},U_0]=0$ for one
constant matrix $U_1$. For $i\ne j$ direct Sylvester differentiation
yields

$$
\begin{aligned}
(\partial_\varepsilon A_{0,t})_{ij}
&=-\frac{tq_j C_{ij}}{(q_i+tp_i)(q_i+tp_j)},\\
(A_{0,t})_{ii}-(A_{0,t})_{jj}
&=\frac{t(q_i p_j-q_j p_i)}{(q_i+tp_i)(q_j+tp_j)}.
\end{aligned}
$$

Their quotient is a nonzero constant times
$(q_j+tp_j)/(q_i+tp_j)$, which varies with $t$.
Since $U_0$ is non-scalar and diagonal, this rules out cancellation.
A finite-dimensional perturbation argument gives a smallest
singular value bounded below by $c|\varepsilon|$ for the residual
map into $L^2([1,2])$. Explicitly, a sequence of unit vectors with
residual $o(|\varepsilon|)$ has an orthogonal complement to the
zero-parameter kernel of size $O(|\varepsilon|)$. A subsequence
converges to a unit kernel vector, and its complement divided by
$\varepsilon$ converges after a further subsequence. Dividing the
residual by $\varepsilon$ would give the excluded correction.
The Gram lower bound is thus $c^2\varepsilon^2$, and the weighted
root argument of §1047 gives the upper estimates.

For the lower bound, fix two different faithful environment
densities $B_0,B_1$ and an additional faithful density $B'$.
Use $\sigma=\operatorname{diag}(q_iB_i)$ and
$\rho_\varepsilon=\operatorname{diag}(p_iB_i)+\varepsilon C\otimes B'$.
Their actual outputs are $P_\varepsilon,Q$. Both are faithful for
small $|\varepsilon|$. Their loss is analytic and nonnegative, and
vanishes at zero, hence is $O(\varepsilon^2)$. The trace distance
from $\sigma$ to every sufficient reference $Q\otimes B$ is at
least $\min(q_0,q_1)\|B_0-B_1\|_1$. The square-root Hilbert–Schmidt
distance is at least half as large. This proves both lower bounds.
$\square$

The physical lower family specializes to the discontinuity in
[Continuation III, Proposition 206.1](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_III.md).
The weighted residual estimate supplies the matching rate of
deterioration of fixed-output approximate sufficiency.

## 追加锚（本行以下为增补区）

## 1050. The sharp environmental-ratio profile at fixed noncommuting qubit outputs

Fix faithful qubit densities $P,Q$ with $[P,Q]\ne0$. Traces are physical,
logarithms are natural, and $\mathrm F$ denotes root fidelity. The channel
in this section is the physical partial trace. We use the exact loss
identity of Continuation II, Theorem 180.1, the square-root defect of
§1045, and the finite equality comparison of §1046. This is an append-only
addition to Continuation XVII at revision
`626389f5459cfcad21da74083523389a33c36d7d`.

**Theorem 1050.1 (Finite remainder and an attained sharp profile).**
Let $B$ be any faithful environmental density in any finite dimension,
$\rho=P\otimes B+D$, $\sigma=Q\otimes B+Z$, with actual retained
marginals $P,Q$, and suppose
$$
 -\alpha(P\otimes B)\le D\le\alpha(P\otimes B),\qquad
 -\alpha(Q\otimes B)\le Z\le\alpha(Q\otimes B),\quad 0\le\alpha\le1/6.
$$
Put $\Delta=D(\rho\Vert\sigma)-D(P\Vert Q)$ and let
$$
 Y=\sqrt\sigma\,(Q^{-1/2}PQ^{-1/2}\otimes I)\sqrt\sigma
$$
be the actual ordinary return. There is a finite, strictly positive
constant $K(P,Q)$, independent of the environmental spectrum and dimension,
for which
$$
 -2\log\mathrm F(\rho,Y)\le[K(P,Q)+O_{P,Q}(\alpha)]\Delta
 \quad(\alpha\longrightarrow0).                                      \tag{1050.1}
$$
The remainder is uniform, including when the loss tends to zero at an
arbitrary relative rate. A precise finite version is (1050.9) below.
The coefficient is
$$
 K(P,Q)=\max_{r>0}\kappa(r),\qquad
 \kappa(r)=\max_{(X,W)\ne0,\ \operatorname{Tr}W=0}
                       \frac{B_r(X,W)}{H_r(X,W)}.                    \tag{1050.2}
$$
Here $X,W$ are arbitrary complex retained matrices; no condition
$\operatorname{Tr}X=0$ is imposed. The maximum in $r$ is attained,
$\kappa(r)=\kappa(1/r)$, and
$$
 \kappa(r)=\frac1{|\log r|}+O_{P,Q}(|\log r|^{-2})
                    \quad(r\to0\text{ or }\infty).                 \tag{1050.3}
$$
For algebraic $P,Q$, $K(P,Q)$ is computable to every prescribed absolute
accuracy by certified finite operations. It is the sharp uniform leading
coefficient in (1050.1), already attained as a displacement limit on one
physical two-position environmental link. For the rational pair in
Proposition 1050.2 the maximizing ratio is unequal to one.

*Proof.* We give the physical projections, the finite remainder and the
profile explicitly.

*Recenter the actual reference.* Set
$$
 B'=\operatorname{Tr}_R\sigma,\quad R_0=P\otimes B',\quad A_0=Q\otimes B',
 \quad X=\rho-R_0,\quad W=\sigma-A_0,\quad
 \beta=\frac{2\alpha}{1-\alpha}<1.
$$
The common retraction $(\rho,\sigma)\mapsto(R_0,A_0)$ is positive and
idempotent on the class with these fixed outputs. These are actual source
and reference projections: $W=(I-Q\otimes\operatorname{Tr}_R)\sigma$
and $X=\rho-P\otimes\operatorname{Tr}_R\sigma$. Thus
$\operatorname{Tr}_RW=0$ and $\operatorname{Tr}_EX=\operatorname{Tr}_EW=0$;
$\operatorname{Tr}_RX$ can be nonzero. In particular the source normal
coordinate must not be replaced by a separately centered source.
The inequalities $(1-\alpha)B\le B'\le(1+\alpha)B$ imply
$-\beta R_0\le X\le\beta R_0$ and $-\beta A_0\le W\le\beta A_0$.

Write $K_t=(L_Q+tR_P)^{-1}P$ and
$E_t(X,W)=(I-tK_t)X-WK_t$, with retained matrices lifted when necessary.
The product residual vanishes. The exact finite loss identity and inverse
order, with the actual fixed marginals, give
$$
 \frac H{2(1+\beta)}\le\Delta\le\frac H{2(1-\beta)},\qquad
 H=2\int_0^\infty\langle E_t(X,W),
                 (L_{A_0}+tR_{R_0})^{-1}E_t(X,W)\rangle\,dt.        \tag{1050.4}
$$
Thus $H$ is the genuine finite-reference Hessian, not a loss surrogate.

*Fixed-size coercivity.* On the complex space $\operatorname{Tr}W=0$,
the Gram form $\int_1^2\|E_t(X,W)\|_2^2dt$ is positive definite.
Indeed, zero extends rationally to every $t\ge0$. At zero,
$X=WQ^{-1}P$; setting $U=Q^{-1}W$ then gives
$[K_tP^{-1}Q,U]=0$. In terms of the actual spectral projections
$Q_s,P_j$ of the retained states,
$$
 K_tP^{-1}Q=\sum_{s,j}\frac{Q_sP_jQ}{q_s+tp_j}.
$$
The extreme ratios $q_{\min}/p_{\max}$ and $q_{\max}/p_{\min}$ are
unique. Their nonzero residues have the two distinct $Q$ eigenspaces as
ranges, and have nonzero off-diagonal entries in the $Q$ basis, since
$P,Q$ are noncommuting qubits. Commutation forces $U$ diagonal and then
scalar. The trace constraint forces $W=X=0$.
If $a_i$ are the eigenvalues of $B'$, the resolvent on its $ij$ block is
$a_iL_Q+ta_jR_P\le2(a_i+a_j)I$ for $1\le t\le2$. Consequently, for some
$\gamma=\gamma(P,Q)>0$,
$$
 H\ge\gamma\sum_{ij}\frac{\|X_{ij}\|_2^2+\|W_{ij}\|_2^2}{a_i+a_j}.
                                                                    \tag{1050.5}
$$
This includes repeated eigenvalues and arbitrarily large contrasts.

*The canonical root defect and an explicit Fourier gauge.* Put
$S_0=\sqrt{R_0}$, $C=\sqrt{A_0}$,
$M=(Q^{-1/2}\sqrt P)\otimes I$, $m=\|M\|$, so $CM=S_0$. Let
$L=(L_{S_0}+R_{S_0})^{-1}X$ and $K_1=(L_C+R_C)^{-1}W$. The two actual
amplitudes are
$$
 \mathscr A=\sqrt\rho=S_0+L+E_A,\qquad
 \mathscr G=\sqrt\sigma M=S_0+G+E_G,\qquad G=K_1M.
$$
Both have Hilbert--Schmidt norm one; $\mathscr G\mathscr G^*=Y$.
For any positive center $A$ and relative perturbation $Z$ of size $\beta$,
the defect used here is exactly
$$
 \mathfrak D_A(Z)=\frac1\pi\int_0^\infty s^{1/2}
 (A+sI)^{-1}Z(A+Z+sI)^{-1}Z(A+sI)^{-1}\,ds\ge0,
$$
$$
 \sqrt{A+Z}=\sqrt A+(L_{\sqrt A}+R_{\sqrt A})^{-1}Z-\mathfrak D_A(Z),
 \quad \|\mathfrak D_A(Z)\|_2\le
 \delta_\beta\|(L_{\sqrt A}+R_{\sqrt A})^{-1}Z\|_2,
 \quad\delta_\beta=\frac\beta{2(1-\beta)}.                           \tag{1050.6}
$$
Apply this separately at the actual centers $R_0,A_0$ to obtain
$\|E_A\|_2+\|E_G\|_2\le\delta_\beta d$, where
$d=\|L\|_2+m\|K_1\|_2$. The column bound for the two relative
perturbations gives $d\le(1+m)\beta$. If
$\chi=\min(\lambda_{\min}P,\lambda_{\min}Q)$, (1050.5) also gives
$d\le C_0\sqrt H$, with the safe choice
$C_0=(1+m)/\sqrt{\chi\gamma}$.

In an eigenbasis of $S_0$ write its eigenvalues as $s_i$, put $V=G-L$,
$J=GS_0+S_0G^*$, $E=X-J$, and choose
$$
 T_{ij}=-\frac{s_iV_{ij}-s_j\overline{V_{ji}}}{s_i^2+s_j^2},\qquad
 T^*=-T,\qquad
 \|V+S_0T\|_2^2=\frac{\mathcal B(E)}2,\quad
 \|S_0T\|_2\le\|V\|_2\le d,                                       \tag{1050.7}
$$
where $\mathcal B(E)=\langle E,(L_{R_0}+R_{R_0})^{-1}E\rangle$.
Here is the required operator-norm estimate, with all retained projections
specified. Let $e_a,f_u$ be orthonormal eigenvectors of the actual $P,Q$,
$p_a,q_u$ their eigenvalues, and $O_{au}=\langle e_a,f_u\rangle$.
For environment positions $i,j$, put $x=\sqrt{a_i}$, $y=\sqrt{a_j}$,
$t=\log(x/y)$ and $c=\tfrac12\log(p_a/p_b)$.
On the relative source $R_0^{-1/2}XR_0^{-1/2}$ the source part of $T$
is the Schur kernel
$$
 \frac{\tanh((t+c)/2)}{2\cosh(t+c)}.
$$
On the $uv$ block of the relative reference $A_0^{-1/2}WA_0^{-1/2}$,
expressed in the $f$ basis, the reference contribution to its $ab$ block is
$$
 -O_{au}\overline{O_{bv}}\,
 \frac{\sqrt{p_ap_b}\,xy}{p_ax^2+p_by^2}
 \frac{\sqrt{q_u}x-\sqrt{q_v}y}{\sqrt{q_u}x+\sqrt{q_v}y}
 =-O_{au}\overline{O_{bv}}\,
 \frac{\tanh((t+d_{uv})/2)}{2\cosh(t+c)},\quad
 d_{uv}=\tfrac12\log(q_u/q_v).
$$
For verification, the $ab,ij$ entry of $G$ itself is
$\sum_{uv}O_{au}\overline{O_{bv}}\sqrt{p_bq_u}\,
xy(\sqrt{q_u}x+\sqrt{q_v}y)^{-1}\widehat W_{uv,ij}$.
Thus these kernels follow from the actual Sylvester derivative, with no
commuting replacement of the return.
For $g_b(z)=\tanh((z-b)/2)/(2\cosh z)$,
$\|g_b\|_1\le\pi/2$ and $\|g_b''\|_1\le5\pi/4$, uniformly in $b$.
With $\widehat g(\xi)=\int g(z)e^{-i\xi z}dz$, splitting at
$|\xi|=1$ gives $\|\widehat g_b\|_1/(2\pi)\le7/4$.
Fourier inversion realizes each Schur map as an integral of left and right
unitary diagonal multipliers. Translation by $c$ does not change this bound.
The four source blocks and sixteen reference terms therefore give the
explicit dimension-independent estimate $\|T\|\le35\beta$.

Use the actual unitary $e^T$. Its integral remainder satisfies
$\|S_0(e^T-I-T)\|_2\le\|S_0T\|_2\|T\|/2$ and
$\|e^T-I\|\le\|T\|$. Expansion of $\mathscr G e^T-\mathscr A$ now gives
$$
 2(1-\mathrm F(\rho,Y))\le\|\mathscr G e^T-\mathscr A\|_2^2
 \le\left[\sqrt{\mathcal B(E)/2}+C_0\tau_\beta\sqrt H\right]^2,
 \quad \tau_\beta=\delta_\beta+35\beta(3/2+\delta_\beta).             \tag{1050.8}
$$
This is a finite, loss-relative Hellinger/Bures upper remainder.
The identity gauge gives $\mathrm F\ge1-z_\beta$, where
$z_\beta=\tfrac12[(1+\delta_\beta)(1+m)\beta]^2$. Whenever
$z_\beta<1$, it follows exactly that
$$
 -2\log\mathrm F(\rho,Y)\le
 \frac{1+\beta}{1-z_\beta}
 \left[\sqrt{\mathcal B(E)/H}+\sqrt2 C_0\tau_\beta\right]^2\Delta.
                                                                    \tag{1050.9}
$$
For $H=0$, (1050.4)--(1050.5) instead give $X=W=0$ and exact recovery.
One also has
$\|Y-R_0-J\|_1\le[2\delta_\beta+
(1+\delta_\beta)^2(1+m)\beta]d$ by expanding the same amplitude product.
None of these errors is an additive bound independent of the loss.

*The actual paired forms.* Scale an environmental eigenvalue pair to
$(r,1)$; simultaneous scaling cancels in the quotient. Put
$S=Q^{-1/2}PQ^{-1/2}$ and, for arbitrary complex $X,W$ with
$\operatorname{Tr}W=0$, define
$$
\begin{aligned}
 H_r(X,W)=2\int_0^\infty\big[&
 \langle E_t(X,W),(rL_Q+tR_P)^{-1}E_t(X,W)\rangle\\
 &+\langle E_t(X^*,W^*),(L_Q+rtR_P)^{-1}E_t(X^*,W^*)\rangle\big]dt,\\
 U_r&=(\sqrt r L_{\sqrt Q}+R_{\sqrt Q})^{-1}W,\\
 J_r&=U_rS\sqrt Q+\sqrt r\sqrt Q S U_r,\\
 B_r(X,W)&=2\langle X-J_r,(rL_P+R_P)^{-1}(X-J_r)\rangle.
\end{aligned}                                                        \tag{1050.10}
$$
The reverse return block is the adjoint, so its Bures cost equals the
forward cost; the loss requires both displayed, generally different,
integrals. These are Hermitian quadratic forms on seven complex
coordinates. By (1050.5), $H_r$ is positive definite. The global $H$ and
$\mathcal B(E)$ are sums over these physical adjoint pairs. A diagonal
environment term is bounded by the $r=1$ quotient by placing its Hermitian
$X,W$ on an off-diagonal link between two equal environmental positions;
this doubles both costs. Therefore $\mathcal B(E)\le K(P,Q)H$.
Substitution in (1050.9) proves (1050.1).

*The endpoints and attainment.* Exchanging positions gives exactly
$H_{1/r}(X^*,W^*)=rH_r(X,W)$ and
$B_{1/r}(X^*,W^*)=rB_r(X,W)$.
For $0<r\le1$ put $V=X-WQ^{-1}P$,
$N^2=\|V\|_2^2+\|W\|_2^2$, $L=\log(1/r)$, and
$A(V)=\langle V,R_P^{-1}V\rangle$.
The rational resolvent formula gives
$E_t(X,W)=V+O_{P,Q}(tN)$ on $[0,1]$ and $E_t=O_{P,Q}(N/t)$ for $t\ge1$;
the same bounds apply to the reverse block with its own value at zero.
In the actual mixed $Q$-left, $P$-right basis, the forward constant term is
$$
 \int_0^1\frac{|V_{ij}|^2}{rq_i+tp_j}\,dt
 =\frac{|V_{ij}|^2}{p_j}
       \left[L+\log\frac{rq_i+p_j}{q_i}\right].
$$
Its replacement error and the forward tail are $O_{P,Q}(N^2)$.
The whole reverse integral is $O_{P,Q}(N^2)$, since its denominator is
at least $q_{\min}$ and its numerator has the stated integrable tail.
Thus, as quadratic forms in $(V,W)$,
$$
 H_r=2LA(V)+O_{P,Q}(N^2),\qquad H_r\ge cN^2.
$$
On $V=0$ the $W$ block remains bounded below. The other bounded coefficient
blocks and Young's inequality give, for sufficiently large $L$,
$H_r\ge2(L-C)A(V)+c'\|W\|_2^2$.
The Sylvester formula yields
$U_r=WQ^{-1/2}+O_{P,Q}(\sqrt r\|W\|_2)$ and hence
$$
 B_r=2A(V)+O_{P,Q}(\sqrt r N^2).
$$
It follows that $\kappa(r)\le1/(L-C)+O_{P,Q}(\sqrt r)$.
Taking any fixed $X\ne0,W=0$ gives the matching lower bound
$1/(L+C)-O_{P,Q}(\sqrt r)$, proving (1050.3) with coefficient one.
The forms vary continuously on positive compact $r$ intervals; coincident
poles are handled by their confluent integrals. At $r=1$, $W=0,X\ne0$
gives a positive quotient. Since both endpoint limits are zero, the
maximum lies in a finite positive interval and is attained there.

To realize it physically, choose a maximizing $r,X,W$ and put
$$
 B'=\frac{\operatorname{diag}(r,1)}{1+r},\quad
 D_X=X\otimes|0\rangle\langle1|+X^*\otimes|1\rangle\langle0|,
 \quad D_W=W\otimes|0\rangle\langle1|+W^*\otimes|1\rangle\langle0|,
$$
$$
 \rho_u=P\otimes B'+\frac u{1+r}D_X,\qquad
 \sigma_u=Q\otimes B'+\frac u{1+r}D_W.                              \tag{1050.11}
$$
They have exactly the required retained marginals and
$\operatorname{Tr}_R\sigma_u=B'$. They are faithful for sufficiently
small real $u$. Their actual scores obey
$\Delta_u=u^2H_r/[2(1+r)]+O(u^3)$ and
$-2\log\mathrm F(\rho_u,Y_u)=u^2B_r/[2(1+r)]+O(u^3)$.
Thus their ratio tends to $K(P,Q)$. Attainment is of the sharp leading
coefficient; no positive-displacement equality is asserted.

For completeness the maximization is effective, rather than only compact.
For algebraic $P,Q$, certify a positive lower Gram bound on $[1,2]$ by
rational interval integration, refining until positivity is proved.
The endpoint proof supplies explicit bounds from positive retained
eigenvalue lower bounds, rational resolvent coefficients, their derivatives
on $[0,1]$, and their $1/t$ tails. Bounding those coefficient blocks and
performing the stated Young absorption computes $C,c'$ above. An explicit
positive quotient at $r=1$ then excludes both distant endpoints to any
needed tolerance. On the remaining compact interval, finite rational
integration with certified tails, or analytic partial fractions including
confluent poles, encloses the Gram entries. Positive denominator bounds
and their $r$ derivatives give a uniform modulus for both forms; the Gram
lower bound gives a modulus for their maximal generalized eigenvalue.
Finite interval grids therefore enclose the maximum with arbitrarily small
absolute error. This asserts computability for specified algebraic data,
not an elementary formula for the maximizing ratio. $\square$

**Proposition 1050.2 (An exact separated-ratio certificate).** Set
$$
 P=\frac1{65}\begin{pmatrix}64&0\\0&1\end{pmatrix},\qquad
 Q=U\frac1{29}\begin{pmatrix}25&0\\0&4\end{pmatrix}U^{\mathsf T},
 \qquad U=\frac1{41}\begin{pmatrix}9&-40\\40&9\end{pmatrix}.
$$
Then $P,Q$ are faithful and noncommuting, and their actual paired profile
satisfies
$$
 \kappa(1)<\frac34<\frac45<\kappa(1/16),\qquad
 K(P,Q)>\frac45.                                                     \tag{1050.12}
$$
In particular equal environmental eigenvalues do not maximize the profile.

*Proof and replay certificate.* In the real coordinates
$(X_{00},X_{01},X_{10},X_{11},W_{00}=-W_{11},W_{01},W_{10})$,
use exactly (1050.10). Both real matrices extend to the full complex
space by splitting real and imaginary parts into identical seven-dimensional
forms; the sign on the reverse imaginary transpose disappears in its
squared norm. Hence a seven-dimensional positive-definiteness certificate
covers every physical complex link.
The actual mixed-basis entries are
$$
 (U^{\mathsf T}K_t)_{ij}=\frac{(U^{\mathsf T})_{ij}}{t+q_i/p_j},\qquad
 [U^{\mathsf T}(I-tK_t)]_{ij}
       =\frac{(q_i/p_j)(U^{\mathsf T})_{ij}}{t+q_i/p_j}.
$$
Every Hessian entry is consequently a rational linear combination of
triple-pole integrals. For positive poles their exact values are
$$
\begin{aligned}
 I(a_1,a_2,a_3)&=-\sum_j
       \frac{\log a_j}{\prod_{k\ne j}(a_k-a_j)}&&\text{(distinct)},\\
 I(a,a,c)&=\frac1{a(c-a)}+\frac{\log(a/c)}{(c-a)^2}&& (a\ne c),\\
 I(a,a,a)&=\frac1{2a^2}.
\end{aligned}
$$
Here $\sqrt Q=T/\sqrt{29}$, where
$T=\frac1{1681}\left(\begin{smallmatrix}3605&1080\\1080&8162\end{smallmatrix}\right)$.
The irrational scalar cancels twice in $J_r$; thus $B_1,B_{1/16}$ are
exact rational matrices.

The accompanying `exact-replay.py` uses only standard-library rational
arithmetic for verification. For each positive rational argument it scales
$x=2^mz$, $1\le z<2$, and encloses $\log z$ and $\log2$ using
$$
 \log z=2\sum_{k=0}^{N-1}\frac{v^{2k+1}}{2k+1}+R_N,\quad
 v=\frac{z-1}{z+1},\quad
 0\le R_N\le\frac{2v^{2N+1}}{(2N+1)(1-v^2)}.
$$
It takes $N=100$ and rounds outward to denominator $2^{110}$.
The complete rational matrices, interval radii and exact pivots are saved
in `exact-results.json`; `exact-certificate.txt` gives a short readout.
At $r=1$ the enclosed matrix $H_1$ has midpoint $\widehat H_1$ and
$\|H_1-\widehat H_1\|\le\varepsilon=13/2^{110}$, by the symmetric
row-sum bound. Exact rational LDL factorization certifies
$$
 \tfrac34\widehat H_1-B_1-\tfrac34\varepsilon I>0;
$$
its seven pivots exceed, respectively,
$(1/2,4,4,32,1/3,5/4,5/4)$. This proves the first strict inequality
in (1050.12) for all complex directions.

At $r=1/16$ take the explicit rational vector
$$
 v=\frac1{10^6}
 (1000000,-112424,-44488,-4304,202656,318455,-27593).
$$
The same rational intervals give
$$
 v^{\mathsf T}(B_{1/16}-\tfrac45H_{1/16})v
 >\frac{202747131}{1073741824}>0,\qquad
 \frac{v^{\mathsf T}B_{1/16}v}{v^{\mathsf T}H_{1/16}v}
 >\frac{8637}{10000}.
$$
These are exact rational comparisons, with no floating-point quadrature
in the certificate. Substitution of this $X,W,r$ into (1050.11) is also an
explicit one-link physical witness for the strict separation. The
certificate does not locate the global maximizing ratio or claim its
exact value. $\square$

## 追加锚（本行以下为增补区）

## 1051. Transverse limits of the paired recovery profile

Use the paired physical partial-trace forms $H_r,B_r$ of (1050.10).
Let $Q=\operatorname{diag}(q_0,q_1)$ and $P_0=\operatorname{diag}(p_0,p_1)$
be faithful qubit densities with $q_0\ne q_1$, and set
$P_e=P_0+eC$ for a nonzero Hermitian off-diagonal matrix $C$ and
small real $e$.

**Theorem 1051.1 (Uniform transverse profile and compact optimization).**
For $e\ne0$ define normal coordinates
$$
V=X-WQ^{-1}P_e,\qquad W=W_\perp+e^{-1}W_0 .
\tag{1051.1}
$$
When $P_0\ne Q$, $W_0$ is diagonal traceless and $W_\perp$ is
off-diagonal. When $P_0=Q$, $W_0$ is arbitrary traceless and
$W_\perp=0$. The coordinates and forms are complex. In these
coordinates the paired forms extend analytically in $e$ at zero
for every $r>0$. The extended loss form is positive definite.
Throughout a fixed sufficiently small interval in $e$, including
zero, the extended Rayleigh profile satisfies
$$
\kappa_e(r)=\frac1{|\log r|}+O(|\log r|^{-2})
\quad(r\to0\text{ or }\infty)
\tag{1051.2}
$$
with uniform constants. All maximizing $r$ lie in a fixed positive
compact interval. In particular $K(P_e,Q)=K_*+O(|e|)$, where
$K_*=\max_{r>0}\kappa_0(r)$ for the extended forms. For algebraic
input, $K_*$ is computable to any prescribed absolute accuracy.

*Proof.* Set $A_t=K_tP_e^{-1}Q$ with $K_t$ from §1050. The Sylvester
equation gives $(I-tK_t)P_e=QK_t$. Consequently
$$
I-tK_t=QA_tQ^{-1}=(L_Q+tR_{P_e})^{-1}Q,\quad
E_t(X,W)=(I-tK_t)V+Q[A_t,Q^{-1}W]Q^{-1}P_e.
\tag{1051.3}
$$
For the kernel columns in (1051.1), at $e=0$ both ordered residuals
vanish. Indeed $W_0$ and $W_0Q^{-1}P_0$ are diagonal in the first
case. In the second $P_0=Q$, $K_t=(1+t)^{-1}I$, and the unscaled
kernel has $X=W_0$. The adjoint direction has the same property.

For small $e$, the inverses $(L_Q+tR_{P_e})^{-1}$ have norm
$O((1+t)^{-1})$. Their derivatives in $e$ satisfy the same estimate,
since each derivative inserts factors of
$tR_C(L_Q+tR_{P_e})^{-1}$ of bounded norm. The same decay holds
for $K_t$, $I-tK_t$, $A_t$ and their derivatives. The removed
kernel terms, divided by $e$, therefore have the same decay by
the integral of their first derivative. This proof applies to
$E_t(X,W)$ and separately to $E_t(X^*,W^*)$. In the scaled
coordinates the two residuals have norm $O(N/(1+t))$, where
$N^2=\|V\|_2^2+\|W_\perp\|_2^2+\|W_0\|_2^2$. Their first
$t$ derivatives on $[0,1]$ are uniformly bounded by $CN$.
The forward residual at zero is exactly $V$.
Dominated integration gives the extension of the loss coefficients
and their first derivatives on compact positive $r$ intervals.
Analyticity follows from the same domination for the Neumann
series in a disk about $e=0$ with convergence radius uniform in
$t$. Conjugate coefficients on the real axis are extended by
conjugating their Taylor coefficients.

To prove coercivity, suppose the extended forward residual vanishes
on $[1,2]$ at $e=0$. As a rational function of $t$ it then vanishes
at every nonnegative $t$, including zero, so $V=0$.
The remaining condition is
$$
[A_{0,t},Q^{-1}W_\perp]+[\partial_e A_{0,t},Q^{-1}W_0]=0 .
\tag{1051.4}
$$
Direct Sylvester differentiation gives off-diagonal entries
$$
(\partial_e A_{0,t})_{ij}
=-\frac{tq_j C_{ij}}{(q_i+tp_i)(q_i+tp_j)} .
\tag{1051.5}
$$
If $P_0\ne Q$, the diagonal entries of $A_{0,t}$ are
$q_i/(q_i+tp_i)$ and their differences at $t>0$ are nonzero.
For each off-diagonal pair, dividing (1051.5) by the diagonal
difference gives a nonzero constant times
$(q_j+tp_j)/(q_i+tp_j)$, which varies with $t$. Thus no fixed
off-diagonal entry of $Q^{-1}W_\perp$ can cancel the nonzero
commutator of a nonscalar diagonal $Q^{-1}W_0$. The scalar
option forces $W_0=0$ by its trace, and then $W_\perp=0$.
If $P_0=Q$, $A_{0,t}$ is scalar. The two off-diagonal entries in
(1051.5) have a varying ratio, so two such matrices span both
off-diagonal matrix units. Their common commutant consists of
scalars. Tracelessness again forces $W_0=0$. The integrated
forward Gram on $[1,2]$ is therefore positive and uniformly so
for small $e$ by continuity. For $0<r\le1$ the inverse in the
forward loss form is uniformly bounded below on this window,
yielding $H_{e,r}\ge cN^2$. For any other fixed positive $r$ the
same reasoning gives positivity.

For the numerator let
$U_r=(\sqrt r L_{\sqrt Q}+R_{\sqrt Q})^{-1}W$.
The exact rearrangement of the physical square-root derivative is
$$
X-J_r=V+\sqrt r\,(\sqrt Q\,U_r Q^{-1}P_e-P_e Q^{-1/2}U_r).
\tag{1051.6}
$$
The bracket vanishes at $e=0$ on an unscaled kernel column. For
$P_0=Q$ the two terms agree for every $W$. For $P_0\ne Q$ the
kernel column is diagonal. The bracket is linear in $P_e$, so
the scaled column has no singularity and is given by its
coefficient at $C$. The Sylvester inverse is bounded for
$0<r\le1$, giving $X-J_r=V+O(\sqrt r N)$ and analytic extension.

Put $L=\log(1/r)$ and $A_e(V)=\langle V,R_{P_e}^{-1}V\rangle$.
In the mixed $Q$-left, $P_e$-right basis, integrating the constant
forward residual $V$ on $[0,1]$ gives $2L A_e(V)+O(N^2)$.
Replacing it by the actual residual costs $O(N^2)$ because the
difference is $O(tN)$ and the forward denominators dominate a
fixed multiple of $r+t$. The forward tail and all of the reverse
integral also cost $O(N^2)$ by their residual decay and positive
denominator bounds. Thus $H=2L A_e(V)+O(N^2)$ uniformly.
On $V=0$ the remainder has a uniform positive lower bound by
the forward Gram. Absorbing the bounded cross terms by Young's
inequality gives $H\ge 2(L-C_1)A_e(V)+c_1(N^2-\|V\|_2^2)$.
By (1051.6), $B=2A_e(V)+O(\sqrt r N^2)$. These inequalities bound
the quotient by $1/(L-C_1)+O(\sqrt r)$. Fixing $V\ne0$ with the
other coordinates zero gives the matching estimate
$1/(L+C_2)-O(\sqrt r)$. Reciprocity at nonzero $e$ extends
pointwise to zero, proving (1051.2).

The $r=1$ quotient with $X=P_e,W=0$ is $1/2$ for every $e$.
The uniform tails confine every maximizer to a common compact
interval. On it, the positive loss form and bounded derivatives
give an $O(|e|)$ change in the Rayleigh quotient uniformly over
unit coordinate vectors and over $r$. This proves the assertion
for the maximum. For algebraic data the positive Gram lower
bound can be certified by convergent interval integration on
$[1,2]$. Resolvent estimates give effective upper constants for
the tails and derivative bounds on the compact interval. Finite
interval refinement as in §1050 computes the limit. $\square$

**Proposition 1051.2 (A strict jump at equal faithful outputs).**
At the exactly equal retained pair $(Q,Q)$ the sharp paired
tangent coefficient of $-2\log\mathrm F$ is $1/2$. For every
transverse family of Theorem 1051.1 with $P_0=Q$, its limit $K_*$
is strictly above $1/2$.

*Proof.* On equality the return derivative is $W$ and the loss
Hessian is the paired logarithmic divided-difference form of
$X-W$ about the product reference. In the physical eigenbasis
its weights are $2(\log(rq_i)-\log q_j)/(rq_i-q_j)$, with the
confluent values. The Bures weights are $2/(rq_i+q_j)$.
The logarithmic mean is at most the arithmetic mean, and at
$r=1$ a diagonal direction attains $1/2$.

Now fix $r=1$ and $V=P_e$, and put $W=sZ/e$ where
$Z=D\log_Q[C]-Q^{-1/2}CQ^{-1/2}$. This is a nonzero Hermitian
traceless matrix by strict inequality of the logarithmic and
geometric means of the distinct eigenvalues. In $B_1-H_1/2$
the derivative at $s=0$ of the source direction cancels, since at
$X=P_e,W=0$ both linear source terms are twice the real trace
of the source derivative. The $W$ derivatives are respectively
$-2\operatorname{Re}\operatorname{Tr}(Q^{-1/2}P_eQ^{-1/2}\,dW)$
and $-2\operatorname{Re}\operatorname{Tr}(D\log_Q[P_e]\,dW)$.
These follow from the physical paired square-root derivative and
the entropy cross Hessian. Their difference is $2\operatorname{Tr} Z^2$
for $dW=Z/e$. The constant difference is zero. The extended forms
have the same linear coefficient, hence some small $s>0$ yields
a quotient greater than $1/2$. $\square$

**Proposition 1051.3 (Exact scores and simultaneous physical realization).**
For $Q=\operatorname{diag}(4/5,1/5)$,
$C=\begin{psmallmatrix}0&1\\1&0\end{psmallmatrix}$, $P_0=Q$ and $r=1$,
take $V=P_e$ and $W_0=\omega C$. The limiting coefficients satisfy
$$
\begin{aligned}
H_*/2&=1+\left(\frac{25}2-\frac{40}3\log2\right)\omega
       +\left(\frac{6875}{48}-\frac{1750}9\log2\right)\omega^2,\\
B_*&=1+\frac52\omega+\frac{625}{144}\omega^2,\qquad
D=Q+\omega\operatorname{diag}(5/3,-5/12).
\end{aligned}
\tag{1051.7}
$$
The first two are the paired loss and Bures forms, and $D$ is the
return difference link. With $\omega=-1/10$ the root-fidelity
score $B_*/H_*$ exceeds $13/25$. With $\omega=-1/16$ the squared
full trace score $4\|D\|_1^2/H_*$ exceeds $51/25$. These are actual
partial-trace lower scores in a simultaneous two-parameter limit,
as described below. At the exactly equal retained pair the full
trace score is at most $2$ by Pinsker, with equality approached
by balanced commuting changes on the environment.

*Proof.* In (1051.3) set $u=t/(1+t)$ and
$d_i=q_i(1-u)+q_j u$ for $j=1-i$. For this direction the two
limiting residuals agree and have diagonal entries
$(1-u)[q_i+\omega u(-1/d_i+(q_i/q_j)/d_j)]$.
Inserting them into (1050.10) gives $H_*/2$ as the integral of
$2(1-u)\sum_i [q_i+\omega u(-1/d_i+(q_i/q_j)/d_j)]^2/q_i$
on $[0,1]$. Rational partial fractions give (1051.7).
Equation (1051.6) gives $D$ directly and $B_*=\sum_i D_i^2/q_i$.
The geometric-tail bound for the atanh expansion at $1/3$
encloses $\log2$ between $693147180559/10^{12}$ and
$693147180560/10^{12}$. Substitution yields the two strict rational
inequalities. At the trace witness both entries of $D$ are positive.

For any fixed $r>0$ and fixed scaled direction, introduce a second
small real parameter $\beta$ and take the physical link displacement
$u=e\beta$ of (1050.11). After cancellation of $e$ in the coordinates,
the reference and source links are
$$
\frac{\beta(W_0+eW_\perp)}{1+r},\qquad
\frac{\beta[(W_0+eW_\perp)Q^{-1}P_e+eV]}{1+r}
$$
respectively, with their physical adjoints in the reverse entries.
The diagonal products are $Q\otimes\operatorname{diag}(r,1)/(1+r)$
and $P_e\otimes\operatorname{diag}(r,1)/(1+r)$. The states are
faithful near $(e,\beta)=(0,0)$ and have precisely the required
retained outputs. Both axes give sufficient pairs. For $\beta=0$
they are products. For $e=0$ and $P_0\ne Q$, the retained diagonal
blocks are $p_i B_i$ and $q_i B_i$ with the same faithful conditional
environment $B_i$ for each $i$. For $P_0=Q$ the two states agree
on that axis.

The true loss and $-2\log\mathrm F$ are nonnegative analytic
functions in the faithful neighborhood. They vanish on both axes,
and so do their first transverse derivatives by nonnegativity
on both sides. Both functions therefore factor as $e^2\beta^2$
times analytic functions, whose leading coefficients are respectively
$H_{0,r}/[2(1+r)]$ and $B_{0,r}/[2(1+r)]$ by their physical
$\beta$ Hessians at nonzero $e$ and continuity. The matrix residual
also vanishes on both axes and factors as $e\beta$ times an
analytic matrix with leading link $D/(1+r)$ and its adjoint.
This proves simultaneous convergence along every path with both
parameters nonzero. For a nonzero scaled direction the loss has
a positive leading coefficient by Theorem 1051.1. At $r=1$ this
gives the stated full trace quotient. $\square$

**Corollary 1051.4 (An attained collective risk on the same states).**
Consider the explicit fixture of the preceding proposition, with
$r=1$, $V=P_e$, $W_0=\omega C$, and $\omega=-1/10$ or $-1/16$.
Let $\rho,Y$ be the physical source and its ordinary return along
the simultaneous two-parameter realization. Write $H_*,B_*$ for
the limiting forms on this direction. Along any sequence with
$e,\beta\to0$ and $N\Delta\to\lambda\in(0,\infty)$, the optimal
equal-prior error for distinguishing $\rho^{\otimes N}$ and
$Y^{\otimes N}$ tends to
$$
\Phi\!\left(-\sqrt{\lambda B_*/H_*}\right),
$$
where $\Phi$ is the standard normal distribution function. A
four-outcome projective measurement on each copy and a classical
likelihood test attain this limit.

*Proof.* The actual link matrices in the fixture are Hermitian,
since $CQ^{-1}C$ is real diagonal. Thus the source, reference and
return are block diagonal in the eigenbasis of the environmental
Pauli $S_x=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)$.
Put $h=e\beta$. The physical residual and loss have the expansions
$$
\rho-Y=(h/2)D\otimes S_x+o(|h|),\qquad
\Delta=(h^2/4)H_*+o(h^2),
$$
where $D$ is the diagonal return residual of the fixture. In each
environment block measure in the eigenbasis of the actual $Y$.
Each of those two bases tends to the retained $Q$ basis because the
blocks tend to $Q/2$, which has distinct eigenvalues. If $\mathcal D$
denotes dephasing in this joint measured basis, then $\mathcal D Y=Y$
and $\|\rho-\mathcal D\rho\|_2=o(|h|)$ by the leading diagonal
residual. Uniform spectral positivity gives
$\|\sqrt{\rho}-\sqrt{\mathcal D\rho}\|_2
\le C\|\rho-\mathcal D\rho\|_2$ by the square-root Sylvester formula.
The overlap of these canonical amplitudes then yields
$1-\mathrm F(\rho,\mathcal D\rho)=o(h^2)$. By multiplicativity
of root fidelity and the fidelity-to-trace bound, replacing
$\rho^{\otimes N}$ by $(\mathcal D\rho)^{\otimes N}$ costs $o(1)$
in full trace distance when $Nh^2$ is bounded. Consequently the
measured likelihood test attains the collective optimum to $o(1)$.

For the four classical outcomes the probabilities under $Y$ tend
to $q_i/2$ at both environment signs, and the differences under
$\rho$ are $\pm hD_i/2+o(|h|)$. If $J=4\lambda B_*/H_*$, expansion
of the logarithm of the probability ratio gives respective
limiting means $-J/2$ and $J/2$ and limiting variance $J$ for the
$N$-copy log likelihood. The information is
$J=\lim Nh^2\sum_i D_i^2/q_i$ because $B_*=\sum_i D_i^2/q_i$.
The exactly vanishing sum of the probability differences removes
the first-order mean term. Each log increment is $O(|h|)$ and the
sum of third absolute centered moments is $O(N|h|^3)\to0$.
The triangular-array central limit theorem at the zero threshold
gives error $\Phi(-\sqrt J/2)$ under both labels. $\square$

The paired exponential, resolvent and square-root calculations use
the physical conventions of §§1047–1050. The analytic transverse
extension reuses the Sylvester identity and the coercivity argument
behind §1049, with a separate calculation at the equal-output
pair. The rational example uses exact partial fractions and
a certified logarithm enclosure. The collective risk result uses
the same finite-state witness and its actual return.

## 追加锚（本行以下为增补区）

## 1052. A sharp approach to six with equal environmental weights

Use the balanced transverse family of §1051 with $P_0=Q$,
$Q=\operatorname{diag}(q,p)$, $q=1-p>p>0$, and
$C=\begin{psmallmatrix}0&1\\1&0\end{psmallmatrix}$. Set $r=1$.
Take $V$ real diagonal and $W_0=\omega C$ with $\omega$ real.
Both coordinates may vary when optimizing this subspace.

**Theorem 1052.1 (Exact subspace optimum and pure-output approach).**
Let
$$
\delta=q-p,\qquad a=2\sqrt{pq},\qquad
\mu=a^2\frac{\operatorname{atanh}\delta}{\delta},\qquad
\nu=\frac{a^2}{2}(1+\mu).
$$
The optimized root-fidelity and squared full trace scores on the
specified transverse subspace are
$$
K_{\mathrm{sub}}=\frac12\left(1+\frac{(a-\mu)^2}{\nu-\mu^2}\right),
\qquad
T_{\mathrm{sub}}=4K_{\mathrm{sub}}.
\tag{1052.1}
$$
The values have physical two-parameter witnesses as in §1051. For
all $0<p<1/2$ the trace score satisfies $2<T_{\mathrm{sub}}<6$.
As $p\downarrow0$,
$$
6-T_{\mathrm{sub}}\sim 8a\log(2/a)
\sim 8\sqrt p\,\log(1/p).
\tag{1052.2}
$$
Thus the score of actual full-support states can approach six
with equal environmental weights and noncommuting retained
outputs that approach one another arbitrarily rapidly.

*Proof.* Write $u=t/(1+t)$ and
$d_i=q_i(1-u)+q_j u$ for the two retained eigenvalues $q_i,q_j$.
The two ordered limiting loss residuals are equal in the present
real Hermitian directions. As in (1051.7), their diagonal entries
are $(1-u)(V_i+\omega f_i(u))$ with
$$
f_i(u)=u\left(-\frac1{d_i}+\frac{q_i/q_j}{d_j}\right).
$$
Since $f_1=-(p/q)f_0$, write $(f_0,f_1)=g(u)(q,-p)$. Direct
multiplication gives
$$
g(u)=\frac{\delta u(1-u)}{pq[pq+\delta^2u(1-u)]}
    =\frac{1-h(u)}{pq\,\delta},\qquad
h(u)=\frac{pq}{pq+\delta^2u(1-u)} .
$$
The return difference is $D=V+\omega b(q,-p)$, where the
Sylvester expression (1051.6) gives
$$
b=\frac{\sqrt q-\sqrt p}{pq(\sqrt q+\sqrt p)}
  =\frac{1-a}{pq\,\delta}.
$$

Normalize the diagonal coordinates by $v_i=V_i/\sqrt{q_i}$ and
write $l=(\sqrt q,-\sqrt p)$, a unit vector. With expectation
for the probability density $2(1-u)$ on $[0,1]$, the paired
forms become
$$
H_*/2=\mathbb E\|v+\omega g(u)l\|_2^2,\qquad
B_*=\|v+\omega b l\|_2^2 .
$$
Since $h(u)$ is symmetric under $u\mapsto1-u$, its moments
under that density are its uniform moments. Substituting
$x=2u-1$ gives $h(u)=a^2/(1-\delta^2 x^2)$. Integration gives
$\mathbb E h=\mu$ and
$\mathbb E h^2=a^4[1/(2a^2)+\operatorname{atanh}(\delta)/(2\delta)]
=\nu$. The function $h$ is nonconstant, so $\nu>\mu^2$.

Put $y=v+\omega\mathbb E(g)l$ and $s=\omega\sqrt{\operatorname{Var}g}$.
Then $H_*/2=\|y\|^2+s^2$ and the numerator is
$\|y+\gamma s l\|^2$, with
$\gamma=(\mu-a)/\sqrt{\nu-\mu^2}$. The largest Rayleigh ratio is
$(1+\gamma^2)/2$, attained by taking $y$ parallel to $l$ and
adopting the maximizing scalar relation. For every direction,
Cauchy–Schwarz with weights $q_i$ gives $\|D\|_1^2\le B_*$.
In the maximizing direction just found, $D$ is proportional
to $(q,-p)$, giving equality. The physical squared full trace
score is $4\|D\|_1^2/H_*$ at $r=1$. This proves (1052.1)
and simultaneous attainment in the two-parameter limit
from Proposition 1051.3.

For strictness put $\delta=\tanh y_0$, so $y_0>0$,
$a=\operatorname{sech}y_0$ and $\mu/a=y_0/\sinh y_0<1$.
The inequality
$$
3y_0<2\sinh y_0+\tanh y_0
$$
holds because the difference is zero at the origin and its
derivative is
$(\cosh y_0-1)^2(2\cosh y_0+1)/\cosh^2y_0>0$.
Equivalently $3\mu<2a+a^2$. Hence
$$
2-\frac{(a-\mu)^2}{\nu-\mu^2}
 =\frac{\mu(2a+a^2-3\mu)}{\nu-\mu^2}>0.
$$
This also proves the upper strict inequality in the trace score.
As $a\downarrow0$, $\mu\sim a^2\log(2/a)$ and
$\nu-\mu^2\sim a^2/2$. Inserting both asymptotics in the
last formula gives (1052.2).

For a sequence $p\downarrow0$, first choose a maximizing scaled
direction for each fixed $p$ by (1052.1). The physical realization
of §1051 for that fixed reference supplies arbitrarily small
nonzero $e,\beta$ with a score arbitrarily close to its displayed
limit. They can be chosen successively with $|e|$ smaller than
any prescribed positive function of $p$. All finite states are
faithful and the same equal environment weights $1/2,1/2$ apply.
This produces the claimed literal limiting family. $\square$

The global lower bound of six is already supplied by §948. The
construction here links that number to a rescaled equal-output
profile with explicit closed formulas for the selected physical
subspace.

## 追加锚（本行以下为增补区）

## 1053. The full balanced transverse profile and its optimal environment ratio

Consider the ordered balanced transverse limit of §1051, first
at a fixed faithful retained reference $Q=\operatorname{diag}(q,p)$
with $q=1-p>p>0$ and $C=\begin{psmallmatrix}0&1\\1&0\end{psmallmatrix}$.
The retained source is $P_e=Q+eC$, and the transverse limit is
$e\to0$. Let $\kappa_*(p,r)$ be the resulting paired profile at
environment eigenvalue ratio $r>0$. A phase and scale change in a
nonzero Hermitian off-diagonal $C$ gives the same optimization by
unitary covariance and a change of scaled normal coordinate.

**Theorem 1053.1 (Full equal-ratio optimum and exact two-block formulas).**
At $r=1$, the full seven-complex-coordinate value of
$\kappa_*(p,1)$ is exactly $K_{\rm sub}$ from (1052.1). The same
physical subspace attains the sharp full trace score $4\kappa_*(p,1)$.
For all $r>0$ there are two orthogonal sectors for the loss and
return forms. Their optima are given by (1053.4) and (1053.5) below.

*Proof.* Put $w=eW$ and use the adjoint-compatible coordinate
$M=X-W-S(w)$, where $S(w)=(wQ^{-1}C+CQ^{-1}w)/2$.
This is an invertible change from $(V,w)$ in §1051. Write
$u=t/(1+t)$, $d_{ij}=q_i(1-u)+q_j u$ with $(q_0,q_1)=(q,p)$,
and $(T_u)_{ij}=C_{ij}/d_{ij}$. The first limiting residual
divided by $1-u$ is
$$
L_u=M+S(w)-uT_uw-(1-u)wT_u .
\tag{1053.1}
$$
Indeed the first $e$ derivative of $K_t$ at equality is
$(L_Q+tR_Q)^{-1}C/(1+t)$. On the adjoint pair
$L_u(M^*,w^*)=L_{1-u}(M,w)^*$. In the second physical integral
exchange the indices and substitute $1-u$ for $u$. Its weight
$u$ adds to the forward weight $1-u$, giving the exact ordered
loss formula
$$
H_*/2=\int_0^1\sum_{i,j}
\frac{|(L_u)_{ij}|^2}{r q_i(1-u)+q_j u}\,du .
\tag{1053.2}
$$
With $k=\sqrt r$ and $U_r=(kL_{\sqrt Q}+R_{\sqrt Q})^{-1}w$, the
return form is
$$
D_r=M+S(w)-U_rQ^{-1/2}C-k C Q^{-1/2}U_r,\qquad
B_*/2=\sum_{i,j}\frac{|(D_r)_{ij}|^2}{r q_i+q_j}.
\tag{1053.3}
$$
Thus the diagonal sector has $M$ diagonal and $w$ off diagonal.
The off-diagonal sector has $M$ off diagonal and $w$ diagonal
traceless. Each produces disjoint entries in both forms.

At $r=1$, real and imaginary parts split because the forms
have real coefficients. On real coordinates transpose is a
symmetry, so each sector further separates into symmetric and
antisymmetric directions. In the diagonal symmetric sector,
$w=\omega C$ gives $M=V$ and exactly the calculation of §1052.
The diagonal antisymmetric sector has $M=0$ and $S(w)=0$.
The two terms subtracted in (1053.3) cancel, giving $D_r=0$
at $r=1$. In the off-diagonal antisymmetric sector $w=0$, and
the quotient is $1/J$, where
$J=\log(q/p)/(q-p)\ge2$.

For the remaining sector put $M=xC$ and
$w=s_0\operatorname{diag}(1,-1)$. At $r=1$ the return is $D_r=M$.
The loss entries are $x+s_0 g(u)$ and $x+s_0g(1-u)$, with
$\delta=q-p$ and $g(u)=(d_{01}^{-1}-(2pq)^{-1})/\delta$.
In the weight $1/d_{01}$, the constant moment is $J$, the
cross moment is $(2-J)/(2\delta pq)$, and the square moment is
$(J-2)/(4\delta^2p^2q^2)$. These follow by integrating the first
three powers of $d_{01}^{-1}$. Eliminating $s_0$ leaves the exact
Schur complement $J-(J-2)=2$. Hence this sector has maximum
$1/2$. Since (1052.1) exceeds $1/2$, the diagonal symmetric
sector gives the full optimum. The physical fidelity-to-trace
inequality bounds the squared full trace score by four times
the fidelity score in the tangent limit, and the direction
in §1052 attains the bound. For a uniform environmental
product center the same upper bound applies to every finite
environment dimension, by summing the equal-ratio link forms
of §1050. A diagonal environment term is half of the corresponding
equal-weight pair with a Hermitian retained link. Dimension two
already gives the attaining example.

For all $r$, set $f(u)=p/(p+\delta u)$, $g(u)=f(1-u)$
for the next calculation, $s=\sqrt{p/q}$ and
$$
d=\left(\frac{s(1+ks)}{s+k},\frac{s(k+s)}{1+ks}\right),\qquad
w_r(u)=\frac1{r+(1-r)u},\qquad J_r=\int_0^1 w_r(u)\,du .
$$
Let $m$ be the vector of means of $(f,g)$ in the probability
weight $w_r/J_r$, and let $\Sigma$ be their unnormalized
centered covariance in weight $w_r$. Directly from (1053.1)
and (1053.3), the whitened diagonal entries
$(L_{ii}/\sqrt{q_i})_i$ and $(D_{ii}/\sqrt{q_i})_i$ are
$n+l(\alpha f+\beta g)$ and $n+l(\alpha d_0+\beta d_1)$, where
$l=(\sqrt q,-\sqrt p)$, $\alpha=-w_{01}/(p\delta)$,
$\beta=-w_{10}/(p\delta)$ and $n$ is an independent constant
two-vector. For example its first component is
$[M_{00}+(w_{01}+w_{10})(1/(2p)+1/\delta)]/\sqrt q$, and its
second has the corresponding factor $1/(2q)-1/\delta$.
Absorb the weighted means into $n$ and optimize the evaluation
by Cauchy–Schwarz. Since $1,f,g$ are independent, $\Sigma>0$
and the exact diagonal maximum is
$$
K_{\rm d}(p,r)=\frac1{1+r}\left[\frac1{J_r}
             +(d-m)^{\mathsf T}\Sigma^{-1}(d-m)\right].
\tag{1053.4}
$$
The optimum lives in the direction $l$. The orthogonal constant
direction has quotient $1/[(1+r)J_r]$.

For the other sector take $z=w_{00}/(2\delta pq)$ and independent
constants $X=M_{01}-z$, $Y=M_{10}-z$. Its loss entries are
$X+zh_0$, $Y+zh_1$ with $h_i=2pq/d_{i,1-i}$.
The corresponding return entries are $X+zA_0$, $Y+zA_1$ where
$A_0=2(p+kq)/(1+k)$ and $A_1=2(q+kp)/(1+k)$.
Write $W_i(u)=[r q_i(1-u)+q_{1-i}u]^{-1}$,
$I_i=\int W_i$, $m_i=\int W_ih_i/I_i$, and
$\mathcal V=\sum_i\int W_i(h_i-m_i)^2$. Put $e_i=rq_i+q_{1-i}$.
Subtract the independent weighted means in the loss and whiten
the three remaining coordinates. The output Gram is diagonal
plus a rank-one term, giving
$$
K_{\rm o}(p,r)=\lambda_{\max}\!\left(
\operatorname{diag}\left(\frac1{e_iI_i}\right)+vv^{\mathsf T}
\right),\qquad v_i=\frac{A_i-m_i}{\sqrt{e_i\mathcal V}} .
\tag{1053.5}
$$
These real coefficient formulas optimize the complex forms as
well. The full $\kappa_*$ is the maximum of the two values.
$\square$

**Theorem 1053.2 (Exact maximizing ratio near the pure reference).**
For all sufficiently small $p>0$, the unique maximizing ratio
of the full balanced transverse profile is $r=1$. Its sharp
root-fidelity coefficient is $K_{\rm sub}$ from (1052.1) and
the sharp squared full trace coefficient is $4K_{\rm sub}<6$.
The latter tends to $6$ with the deficit (1052.2).
The coefficients describe the ordered transverse limit with
the subsequent pure-reference limit.

*Proof.* First keep $r$ in a positive compact interval. In these
ranges $w_r$ and its first two $r$ derivatives are uniformly
bounded and equicontinuous as functions of $u$. Scaling $u=pv$
for $f^2$ and $1-u=pv$ for $g^2$ proves that
$f^2\,du/p$ and $g^2\,du/p$ converge respectively to unit
point masses at $0$ and $1$. In (1053.4) the means and their
first two $r$ derivatives are $O(p\log(1/p))$. The mixed
unnormalized moment and its derivatives are
$O(p^2\log(1/p))$ by $fg=p(f+g)$. Thus
$\Sigma/p\to\operatorname{diag}(1/r,1)$ in $C^2$ on the compact
interval. The explicit $d$ gives
$(d-m)/\sqrt p\to(1/\sqrt r,\sqrt r)$ in the same norm. It follows
that
$$
K_{\rm d}(p,r)\ \longrightarrow\ 1+\frac1{(1+r)J_r}
\quad\text{in }C^2.
\tag{1053.6}
$$
For the off-diagonal block, the weights $I_i$ diverge uniformly.
Scale $1-u=pv$ in the $01$ second moment, and $u=pv$ in the
$10$ second moment. They converge respectively to
$4\mathcal I(r)$ and $4\mathcal I(1/r)/r$, where
$\mathcal I(r)=\int_0^\infty [(1+v)^2(1+rv)]^{-1}\,dv$.
The first moments are uniformly bounded by the same endpoint
scaling. Thus $m_i\to0$ and $\mathcal V\to4J_r$, by
$\mathcal I(r)=(1-r+r\log r)/(1-r)^2$ and
$\mathcal I(r)+\mathcal I(1/r)/r=J_r$ with the confluent limits.
This gives
$$
K_{\rm o}(p,r)\longrightarrow
\frac{2}{(1+\sqrt r)^2J_r}\le\frac12
\tag{1053.7}
$$
uniformly on the compact interval. The inequality is the
logarithmic mean bound
$J_r^{-1}\le(1+\sqrt r)^2/4$, which follows from
$\log x\ge 2(x-1)/(x+1)$ at $x\ge1$ and reciprocity.

It remains to control sequences with $p\to0$ and escaping $r$.
It suffices to take $r\to0$ by reciprocal symmetry. In the
diagonal sector replace $g$ by $\widetilde g=g-g(0)$, preserving
its centered covariance. Since
$0\le\widetilde g\le C p u/(1-u+p)$ and $w_r\le1/u$,
its unnormalized first moment is $O(p\log(1/p))$.
The second moment is asymptotic to $p$ by scaling at $u=1$,
with the pointwise bound $C p^2u/(1-u+p)^2$ for its weighted
square. Hence $\Sigma_{11}\sim p$ and the centered evaluation
of this coordinate is $o(\sqrt p)$ since $d_1=O(p+\sqrt{pr})$.
The raw mixed moment of $f$ and $\widetilde g$ is
$O(p^2\log(1/p))$ from the product bound
$C p^2/[(u+p)(1-u+p)]$.

If $r/p\to\infty$, scaling $u=pv$ gives
$\int w_rf^2\sim p/r$. Splitting at $p$ and $r$ gives
$\int w_r f=O((p/r)(1+\log(r/p)))$, so centering has negligible
cost and $\Sigma_{00}\sim p/r$. Its normalized evaluation tends
to one in squared magnitude since $d_0\sim\sqrt{p/r}$ and the
mean is $o(\sqrt{p/r})$. If $r/p\to c\in(0,\infty)$, the same
scaling gives
$$
\Sigma_{00}\longrightarrow
\int_0^\infty\frac{dv}{(1+v)^2(c+v)}
=\frac{c-1-\log c}{(c-1)^2},
\qquad d_0\longrightarrow\frac1{1+\sqrt c}.
$$
The mean tends to zero. The resulting quotient is at most one
because $c-1-\log c\ge(\sqrt c-1)^2$, with the confluent case
at $c=1$. If $r/p\to0$, use the two windows
$[2r,p/8]$ and $[8p,1/2]$. They have $w_r$ masses comparable to
$\log(p/r)$ and $\log(1/p)$, and $f$ differs by a fixed positive
amount between them. The weighted pairwise formula for variance
shows that $\Sigma_{00}$ grows at least as the product of these
logs divided by their sum. It diverges, so the normalized
evaluation tends to zero.

In all three cases the centered mixed moment is
$o(\sqrt{p\Sigma_{00}})$. For the last two cases the crude
bound $O(p\log(1/p))$ suffices. In the first case use the more
precise first moment of $f$ just given in the centering term
$-(\int w_r f)(\int w_r\widetilde g)/J_r$. Dividing by
$\sqrt{p\Sigma_{00}}\sim p/\sqrt r$ bounds that term by
$C(p/\sqrt r)(1+\log(r/p))\log(1/p)/J_r$, which tends to zero.
Consequently (1053.4) gives the escaping upper limit one
for the diagonal block. More precisely the three limits are
respectively $1$, $(\sqrt c-1)^2/(c-1-\log c)$, and zero,
where the middle confluent value is $1/2$.

For (1053.5), the unnormalized centered variance of $h_1$
diverges by the same two-window argument, now using
$[2rp,p/8]$ and $[8p,1/2]$ in the weight $W_1$. Their
masses are comparable to $\log(1/r)$ and $\log(1/p)$ and
the total weight is comparable to their sum. To bound the
rank-one term, note that $A_0=O(\sqrt{r+p})$ and
$A_1,m_1=O(1)$. If $r\le2p$, subtract $h_0(0)=2p$,
use $W_0\le1/(pu)$ and
$h_0-2p\le C p u/(1-u+p)$. Since $I_0\ge c_0/p$,
this gives $m_0=O(p\log(1/p))$. If $r\ge2p$, set $v=1-u$,
use $h_0\le Cp/(p+v)$, and split the first moment at
$p,p/r,1/2$. The weight denominator is at least
$c_0(p+rv)$ below $1/2$ and $c_0r$ above $1/2$.
The first moment is $O(1+\log(1/r))$, while $I_0\ge c_0/r$,
so $m_0=O(r(1+\log(1/r)))$. These estimates bound
$(A_0-m_0)^2/e_0$ uniformly. Since $\mathcal V\to\infty$,
the rank-one term vanishes. The first diagonal term tends
to zero when $r/p\to0$ or $\infty$, and to
$(c-1)/[(c+1)\log c]\le1/2$ when $r/p\to c>0$.
The second diagonal term tends to zero throughout. This
proves the escaping upper limit $1/2$ for the off-diagonal
block, with the same confluent convention. The cases exhaust
arbitrary escaping sequences after taking subsequences.

The limiting diagonal function (1053.6) has its unique global
maximum $3/2$ at $r=1$. The joint escape estimates and the
compact uniform limits imply that all maximizers approach
$1$ as $p\to0$. Near $x=\log r=0$ the limiting diagonal
function is $1+\tanh(x/2)/x$ with second derivative $-1/12$
at zero. By $C^2$ convergence it is strictly concave on a
fixed neighborhood of zero for all small $p$. The off-diagonal
block lies strictly below it there by (1053.7). Exchange of
the two environment positions with adjoints preserves the
diagonal sector, so its profile is even in $x$. Therefore
the unique global maximizer is $x=0$ for all sufficiently small
$p$. The full exact trace conclusion follows from Theorem 1053.1
and the physical dimension-two attaining witness of §1052.
$\square$

The paired resolvents and transverse scaling are those of
§§1050–1051. The equal-ratio optimal subspace and its sharp
pure-reference deficit were computed in §1052. The all-ratio
argument above provides a matching upper bound throughout this
ordered balanced tangent regime. The unrestricted ordinary
Petz value $C(2)$ still has an open upper-bound problem.

## 追加锚（本行以下为增补区）

## 1054. Uniform finite recovery in the balanced transverse limit

This append-only section continues §§1045–1046 and §§1050–1053 of
Continuation XVII at Theory commit
`0cd6f40dc043790c27854980f4bb573d8d1a5866`. The channel is the physical
partial trace over a finite environment. All traces are physical,
logarithms are natural, and the conventions are

```math
D(\eta\Vert\xi)=\operatorname{Tr}\eta(\log\eta-\log\xi),\qquad
\mathrm F(\eta,\xi)=\|\sqrt\eta\sqrt\xi\|_1.
```

Thus fidelity is root fidelity and $\|\cdot\|_1$ is the full trace norm;
$\|\cdot\|_2$ denotes the Hilbert–Schmidt norm and $\|\cdot\|$ the
operator norm.
For a positive matrix $A$, write $L_A(U)=AU$, $R_A(U)=UA$, and

```math
\langle U,V\rangle=\operatorname{Tr}U^*V,\qquad
\mathcal N_A(U)^2=\langle U,(L_A+R_A)^{-1}U\rangle.
```

The coefficient $K_\star(Q)$ below is the balanced transverse coefficient
of §1051. Fix a faithful nonscalar qubit density $Q$ and
a nonzero Hermitian matrix $C$ with zero diagonal in a $Q$ eigenbasis.
Put $P_e=Q+eC$. For $e\ne0$ sufficiently small, let
$H^{(e)}_r(x,w),B^{(e)}_r(x,w)$ be the physical paired forms (1050.10),
with retained outputs $P_e,Q$, and define

```math
\begin{aligned}
\widehat H_{e,r}(v,z)
 &=H^{(e)}_r(v+e^{-1}zQ^{-1}P_e,e^{-1}z),\\
\widehat B_{e,r}(v,z)
 &=B^{(e)}_r(v+e^{-1}zQ^{-1}P_e,e^{-1}z),\\
K_\star(Q)
 &=\max_{r>0}\ \max_{\substack{v,z\in M_2(\mathbb C),\ \operatorname{Tr}z=0,\\
                              (v,z)\ne(0,0)}}
           \frac{\widehat B_{0,r}(v,z)}{\widehat H_{0,r}(v,z)}.
\end{aligned}
```

The zero subscripts mean the analytic extensions proved in Theorem
1051.1. The denominator is positive definite, the maximum over $r$ is
attained in a positive compact interval, and
$K(P_e,Q)=K_\star(Q)+O_{Q,C}(|e|)$. These are maxima over all seven
complex coordinates: there is no trace restriction on $v$ or on the
source link $x$. Phase covariance in the $Q$ eigenbasis and rescaling
the normal coordinate $z$ show that $K_\star(Q)$ is independent of the
phase and nonzero magnitude of $C$. In particular, it depends only on
the two eigenvalues of $Q$.

**Theorem 1054.1 (Uniform finite balanced transverse recovery).**
For every fixed faithful nonscalar qubit density $Q$ and every fixed
nonzero Hermitian off-diagonal $C$ as above, there exist
$e_0>0$, $\alpha_0>0$, and $M<\infty$, depending only on $Q,C$, with
the following property. Let $0<|e|\le e_0$, $0\le\alpha\le\alpha_0$,
let $B$ be any faithful density on any finite-dimensional environment
$E$, and let $\rho,\sigma$ be densities on $\mathbb C^2\otimes E$
whose actual retained marginals and relative errors satisfy

```math
\begin{gathered}
\operatorname{Tr}_E\rho=P_e=Q+eC,\qquad
\operatorname{Tr}_E\sigma=Q,\\
-\alpha(P_e\otimes B)\le\rho-P_e\otimes B\le\alpha(P_e\otimes B),\\
-\alpha(Q\otimes B)\le\sigma-Q\otimes B\le\alpha(Q\otimes B).
\end{gathered}
```

Then $P_e,\rho,\sigma$ are faithful, the actual ordinary Petz return
and true partial-trace Umegaki loss are

```math
Y=\sqrt\sigma\,(Q^{-1/2}P_eQ^{-1/2}\otimes I_E)\sqrt\sigma,\qquad
\Delta=D(\rho\Vert\sigma)-D(P_e\Vert Q),
```

and they obey

```math
\begin{aligned}
-2\log\mathrm F(\rho,Y)
 &\le [K_\star(Q)+M(|e|+\alpha)]\Delta,\\
\|\rho-Y\|_1^2
 &\le 4[K_\star(Q)+M(|e|+\alpha)]\Delta.
\end{aligned}                                                     \tag{1054.1}
```

The constants are independent of the environmental dimension and
spectrum. In particular, (1054.1) holds jointly as $e,\alpha\to0$,
with no restriction on escaping environmental eigenvalue ratios or on
the rate at which $\Delta$ tends to zero. Zero loss implies $\rho=Y$.
For each such fixed $Q$, $K_\star(Q)$ is the sharp leading fidelity
coefficient, already on a two-dimensional environment.

If the minority eigenvalue $p$ of $Q$ is sufficiently small and fixed,
then $4K_\star(Q)$ is also the sharp leading squared full trace
coefficient, on a two-dimensional environment with equal weights.
Writing $q=1-p$, its value is specified by §§1052–1053 as

```math
\begin{gathered}
\delta=q-p,\qquad a=2\sqrt{pq},\qquad
\mu=a^2\frac{\operatorname{atanh}\delta}{\delta},\qquad
\nu=\frac{a^2}{2}(1+\mu),\\
K_\star(Q)=\frac12\left(1+\frac{(a-\mu)^2}{\nu-\mu^2}\right).
\end{gathered}                                                     \tag{1054.2}
```

The retained reference is fixed throughout this theorem. Its
smallness thresholds and remainder constants may deteriorate as
$p\downarrow0$; the theorem makes no uniform remainder assertion in
that additional limit.

*Proof.* First recenter at the actual environmental marginal of the
reference, as in §1050:

```math
\begin{gathered}
B'=\operatorname{Tr}_R\sigma,\qquad
A_0=Q\otimes B',\qquad R_0=P_e\otimes B',\\
X=\rho-R_0,\qquad W=\sigma-A_0,\qquad
\beta=\frac{2\alpha}{1-\alpha}.
\end{gathered}
```

Here $R$ denotes the retained qubit. The partial-trace inequalities
give $(1-\alpha)B\le B'\le(1+\alpha)B$. Subtracting the two product
centers, and using $B\le B'/(1-\alpha)$, gives

```math
-\beta R_0\le X\le\beta R_0,\qquad
-\beta A_0\le W\le\beta A_0,\qquad
\operatorname{Tr}_R W=0,\qquad
\operatorname{Tr}_E X=\operatorname{Tr}_E W=0.
```

There is no requirement that $\operatorname{Tr}_R X=0$. Choose
$\alpha_0$ so that $\beta\le1/2$. Define the retained resolvent and
the joint linear residual by

```math
K_t=(L_Q+tR_{P_e})^{-1}P_e,\qquad
\mathcal E_t(X,W)=(I-tK_t)X-WK_t,
```

where retained operators are lifted to the joint space. The product
pair $(R_0,A_0)$ has equality in data processing, and the actual retained
outputs remain fixed along $(R_0+uX,A_0+uW)$. Proposition 1046.1,
or equivalently (1050.4), therefore gives the exact finite comparison

```math
\begin{gathered}
H=2\int_0^\infty
 \langle\mathcal E_t(X,W),(L_{A_0}+tR_{R_0})^{-1}
                         \mathcal E_t(X,W)\rangle\,dt,\\
\frac{H}{2(1+\beta)}\le\Delta\le\frac{H}{2(1-\beta)}.
\end{gathered}                                                     \tag{1054.3}
```

In particular $H$ is the Hessian of the true loss at the product pair.

We need the forward Gram estimate before normalizing an environmental
ratio. In a $B'$ eigenbasis with eigenvalues $a_i>0$, put
$V=X-W(Q^{-1}P_e\otimes I_E)$. Each block $W_{ij}$ has retained trace
zero. The forward residual of §1051 in the scaled coordinates
$(V_{ij},eW_{ij})$ extends at $e=0$, and its integrated Gram form on
$1\le t\le2$ is positive definite there. Its smallest eigenvalue
stays positive for all sufficiently small $|e|$. This is the
$P_0=Q$ case of (1051.3)–(1051.5), applied to all complex block
coordinates. One can see its strictness directly: set
$\mathsf a_t(e)=K_tP_e^{-1}Q$. At $e=0$ the scaled forward residual
on $(v,z)$ is $v/(1+t)+Q[\partial_e\mathsf a_t(0),Q^{-1}z]$.
If it vanishes on $[1,2]$, rational continuation to $t=0$ gives $v=0$.
In the $Q$ eigenbasis, for $u\ne v$,

```math
(\partial_e\mathsf a_t(0))_{uv}
 =-\frac{tq_v C_{uv}}{(q_u+tq_u)(q_u+tq_v)}.
```

The ratio of these two off-diagonal entries varies with $t$, since
the two eigenvalues of $Q$ are distinct. Consequently their span
contains both off-diagonal matrix units. Their common commutant
consists of scalars, so $Q^{-1}z$ is scalar; $\operatorname{Tr}z=0$
then forces $z=0$. This proves positive definiteness, and continuity
gives the uniform positive Gram bound just used. On that integration
window,

```math
a_iL_Q+ta_jR_{P_e}\le2(a_i+a_j)I.
```

Restricting the nonnegative integral (1054.3) to this window thus
gives a constant $c>0$, depending only on $Q,C$, such that

```math
H\ge c\sum_{i,j}
       \frac{\|V_{ij}\|_2^2+e^2\|W_{ij}\|_2^2}{a_i+a_j}.
                                                                    \tag{1054.4}
```

This estimate uses the forward blocks directly and imposes no bounds
on the $a_i$ or their ratios.

Put $S_0=\sqrt{A_0}$ and
$L=(L_{S_0}+R_{S_0})^{-1}W$. If $q_u$ are the eigenvalues of $Q$,
the joint entries of this derivative are

```math
L_{ui,vj}=\frac{W_{ui,vj}}{\sqrt{q_u a_i}+\sqrt{q_v a_j}}.
```

With $q_{\min}=\lambda_{\min}(Q)>0$, their squared denominators
are at least $q_{\min}(a_i+a_j)$. Hence (1054.4) proves

```math
|e|\,\|L\|_2\le c_L\sqrt H,\qquad c_L=(cq_{\min})^{-1/2}.
                                                                    \tag{1054.5}
```

Write the actual root displacement and its nonlinear defect as

```math
G=\sqrt\sigma-S_0,\qquad R=G-L,\qquad
\delta_\beta=\frac{\beta}{2(1-\beta)}.
```

The positive defect argument (1045.8)–(1045.10) applies to an arbitrary
Hermitian relative perturbation $W$; the off-diagonal hypothesis used
later in (1045.11) is unnecessary here. It gives

```math
-R\ge0,\qquad \|R\|_2\le\delta_\beta\|L\|_2.
                                                                    \tag{1054.6}
```

For clarity, the general argument bounds the positive defect by
$\mathcal M_2/(1-\beta)$, where
$0\le\mathcal M_2\le(\beta^2/2)S_0$ and
$S_0\mathcal M_2+\mathcal M_2S_0=L^2$. Taking traces as in
(1045.10) yields exactly (1054.6), without a retained block restriction.

Let

```math
T=(Q^{-1/2}CQ^{-1/2})\otimes I_E,\qquad h=|e|\,\|T\|.
```

Shrink $e_0$ so that $h\le1/4$. Then
$R_0=S_0(I+eT)S_0$, and the actual return is
$Y=\sigma+e\sqrt\sigma T\sqrt\sigma$. It is positive and has trace
one because $\operatorname{Tr}_E\sigma=Q$ and $\operatorname{Tr}C=0$.
Its exact expansion is

```math
\begin{aligned}
Y&=R_0+W+e(LTS_0+S_0TL)+E,\\
E&=e(RTS_0+S_0TR+GTG).
\end{aligned}                                                     \tag{1054.7}
```

We estimate this remainder in the quadratic norm of the theorem,
without commuting $T$ past $S_0$. If $s_k$ are the eigenvalues of
$S_0$, direct entries give, for every matrix $U$,

```math
\mathcal N_{A_0}(US_0)^2
 =\sum_{k,l}\frac{s_l^2|U_{kl}|^2}{s_k^2+s_l^2}\le\|U\|_2^2,
\qquad
\mathcal N_{A_0}(S_0U)^2
 =\sum_{k,l}\frac{s_k^2|U_{kl}|^2}{s_k^2+s_l^2}\le\|U\|_2^2.
                                                                    \tag{1054.8}
```

Apply these inequalities to $U=RT$ and $U=TR$. For the quadratic
term use the positive Sylvester inverse
$\mathcal S=(L_{S_0}+R_{S_0})^{-1}$, whose positivity follows also from
$\mathcal S(U)=\int_0^\infty e^{-tS_0}Ue^{-tS_0}\,dt$.
Squaring $S_0+G$ gives

```math
S_0G+GS_0+G^2=W,\qquad \mathcal S(G^2)=L-G=-R.
```

Congruence by the Hermitian $G$ gives
$\pm GTG\le\|T\|G^2$, and therefore
$\pm\mathcal S(GTG)\le\|T\|(-R)$. For Hermitian $U,Z$ with
$-Z\le U\le Z$, positivity of $Z-U$ and $Z+U$ gives

```math
0\le\operatorname{Tr}[(Z-U)(Z+U)]
  =\operatorname{Tr}Z^2-\operatorname{Tr}U^2.
```

Consequently $\|\mathcal S(GTG)\|_2\le\|T\|\|R\|_2$.
The entrywise inequality $(s_k+s_l)^2\le2(s_k^2+s_l^2)$ also gives
$\mathcal N_{A_0}(U)\le\sqrt2\|\mathcal S(U)\|_2$.
Combining these facts with (1054.8), and transferring the norm using
$R_0\ge(1-h)A_0$ and inverse superoperator order, proves

```math
\begin{aligned}
\mathcal N_{R_0}(E)
 &\le\frac{(2+\sqrt2)|e|\,\|T\|}{\sqrt{1-h}}\|R\|_2\\
 &\le\eta_{e,\beta}\sqrt H,\qquad
\eta_{e,\beta}
   =\frac{(2+\sqrt2)\|T\|c_L\delta_\beta}{\sqrt{1-h}}
   =O_{Q,C}(\beta).
\end{aligned}                                                     \tag{1054.9}
```

The tangent return difference is
$D=X-W-e(LTS_0+S_0TL)$. This is precisely the physical difference
whose paired Bures form appears in (1050.10): the ordinary return
derivative is $W+e(LTS_0+S_0TL)$. Summing the physical adjoint pairs
in a $B'$ eigenbasis gives

```math
\mathcal N_{R_0}(D)^2\le K(P_e,Q)H,\qquad
\mathcal N_{R_0}(Y-\rho)
 \le[\sqrt{K(P_e,Q)}+\eta_{e,\beta}]\sqrt H.
                                                                    \tag{1054.10}
```

Here the forward and reverse loss integrals are both those of
(1050.10); one cannot replace them by a single ordered form. Every
off-diagonal environment link is optimized over arbitrary complex
$x,w$ with $\operatorname{Tr}w=0$, without $\operatorname{Tr}x=0$.
A diagonal environment term is controlled by the $r=1$ quotient by
putting its Hermitian retained link between two equal-weight
environment positions, doubling both forms. Thus (1054.10) includes
all blocks and all environmental spectra. Theorem 1051.1 gives
$K(P_e,Q)=K_\star(Q)+O_{Q,C}(|e|)$ uniformly over their ratios.

We now pass from this tangent norm to actual root fidelity with its
normalization intact. The endpoint comparisons are

```math
\begin{gathered}
(1-h)A_0\le R_0\le(1+h)A_0,\\
\rho\ge(1-\beta)R_0,\qquad
Y\ge(1-h)\sigma\ge(1-h)(1-\beta)A_0\ge mR_0,\\
m=\frac{(1-\beta)(1-h)}{1+h}>0.
\end{gathered}
```

In particular both endpoints dominate the same density component
$mR_0$. Put $J=Y-\rho$, $A_t=(1-t)\rho+tY$ for $0\le t\le1$, and
$M_t=(L_{A_t}+R_{A_t})^{-1}J$. Solve the linear amplitude equation

```math
Z_0=\sqrt\rho,\qquad \dot Z_t=M_tZ_t.
```

The coefficients are continuous and Hermitian. Both $Z_tZ_t^*$ and
$A_t$ solve $\dot B_t=M_tB_t+B_tM_t$ with initial value $\rho$,
because $M_tA_t+A_tM_t=J$. Uniqueness of this finite-dimensional
linear equation proves $Z_tZ_t^*=A_t$. Its squared speed is exactly

```math
\|\dot Z_t\|_2^2=\operatorname{Tr}A_tM_t^2
              =\frac12\operatorname{Tr}JM_t
              =\frac12\mathcal N_{A_t}(J)^2.
```

Since $A_t\ge mR_0$, inverse order bounds this by
$\mathcal N_{R_0}(J)^2/(2m)$. The amplitude variational identity
(equivalently, the trace-norm bound on the overlap of two amplitudes),
followed by Cauchy–Schwarz on the unit time interval, gives

```math
2(1-\mathrm F(\rho,Y))
 \le\|Z_1-Z_0\|_2^2
 \le\int_0^1\|\dot Z_t\|_2^2\,dt
 \le\frac{\mathcal N_{R_0}(J)^2}{2m}.
```

Joint concavity of root fidelity on the common density component
$mR_0$ gives $\mathrm F(\rho,Y)\ge m$. The scalar inequality
$-\log f\le(1-f)/f$ for $0<f\le1$ therefore proves

```math
-2\log\mathrm F(\rho,Y)
 \le\frac{\mathcal N_{R_0}(Y-\rho)^2}{2m^2}
 \le\frac{1+\beta}{m^2}
       [\sqrt{K(P_e,Q)}+\eta_{e,\beta}]^2\Delta.
                                                                    \tag{1054.11}
```

This is a finite loss-relative bound. Its prefactor is
$K_\star(Q)+O_{Q,C}(|e|+\alpha)$, since $h=O_{Q,C}(|e|)$,
$\beta=O(\alpha)$, and $\eta_{e,\beta}=O_{Q,C}(\beta)$.
All estimates hold on a fixed sufficiently small rectangle in
$(e,\alpha)$, so the stated single constant $M$ exists. There is
no division by $H$ or $\Delta$ in (1054.9)–(1054.11).
If $\Delta=0$, (1054.3) gives $H=0$, and (1054.4), with $e\ne0$,
forces $W=V=X=0$. Thus $\rho=Y=R_0$, including in (1054.1).
Finally, Fuchs–van de Graaf and $1-f^2\le-2\log f$ give

```math
\|\rho-Y\|_1^2\le4(1-\mathrm F(\rho,Y)^2)
                 \le4[-2\log\mathrm F(\rho,Y)],
```

which proves the trace bound with the factor four.

To verify sharpness, take any nonzero sequence $e_j\to0$. For each
$j$, choose an attaining ratio $r_j>0$ and complex links $x_j,w_j$
for $K(P_{e_j},Q)$ in (1050.2), with $\operatorname{Tr}w_j=0$.
On a two-dimensional environment set

```math
\begin{gathered}
B_j=\frac{\operatorname{diag}(r_j,1)}{1+r_j},\qquad
D_x=x_j\otimes|0\rangle\langle1|+x_j^*\otimes|1\rangle\langle0|,\\
D_w=w_j\otimes|0\rangle\langle1|+w_j^*\otimes|1\rangle\langle0|,\\
\rho_{j,u}=P_{e_j}\otimes B_j+\frac{u}{1+r_j}D_x,\qquad
\sigma_{j,u}=Q\otimes B_j+\frac{u}{1+r_j}D_w.
\end{gathered}
```

These are faithful for sufficiently small real $u$, have the exact
retained marginals, and satisfy $\operatorname{Tr}_R\sigma_{j,u}=B_j$.
At each fixed $j$, their true loss and actual return fidelity have
the physical expansions from (1050.11):

```math
\Delta_{j,u}=\frac{u^2}{2(1+r_j)}H^{(e_j)}_{r_j}(x_j,w_j)+O_j(u^3),
\qquad
-2\log\mathrm F(\rho_{j,u},Y_{j,u})
 =\frac{u^2}{2(1+r_j)}B^{(e_j)}_{r_j}(x_j,w_j)+O_j(u^3).
```

The denominator coefficient is positive. Choose a nonzero $u_j$
sufficiently small that the actual relative error $\alpha_j\to0$,
$0<\Delta_j\to0$, and the fidelity-to-loss ratio
$(-2\log\mathrm F(\rho_j,Y_j))/\Delta_j$ differs
from $K(P_{e_j},Q)$ by at most $1/j$. One may impose any additional
positive upper bound on $|u_j|$ or $\Delta_j$. The ratio consequently
tends to $K_\star(Q)$, proving the claimed joint sharpness despite
the potentially singular unscaled links as $e_j\to0$.

For sufficiently small fixed $p$, Theorem 1053.2 identifies the full
maximizer as $r=1$ and the full value as (1054.2). The physical
directions of §1052 have return link proportional to
$\operatorname{diag}(q,-p)$, for which the weighted Cauchy–Schwarz
trace comparison is an equality. Their simultaneous physical
realization in §1051 therefore gives
$\|\rho_j-Y_j\|_1^2/\Delta_j\to4K_\star(Q)$.
Phase and scale covariance extend this witness to the specified
$C$. This proves the trace sharpness in precisely the stated
fixed-reference range. $\square$

**Corollary 1054.2 (The critical product-loss window).**
Fix the same $Q,C$. For each $j$, let $\rho_j,\sigma_j,Y_j,\Delta_j$
satisfy Theorem 1054.1 on a finite environment $E_j$, with
$e_j\ne0$, $e_j\to0$, and $\alpha_j\to0$. Let $N_j$ be positive
integers and suppose
$N_j\Delta_j\to\lambda\in[0,\infty)$. Then the actual product
root fidelity satisfies

```math
\liminf_{j\to\infty}
 \mathrm F(\rho_j^{\otimes N_j},Y_j^{\otimes N_j})
 \ge \exp[-K_\star(Q)\lambda/2].                                   \tag{1054.12}
```

This bound is sharp for every $\lambda\ge0$, already with
$\dim E_j=2$. The equal-prior optimal Helstrom error $P_{\mathrm e,j}$
for distinguishing these two product states also satisfies the
guaranteed bound

```math
\liminf_{j\to\infty}P_{\mathrm e,j}
 \ge\frac{1-\sqrt{1-\exp[-K_\star(Q)\lambda]}}2.
                                                                    \tag{1054.13}
```

The sharpness assertion concerns (1054.12); (1054.13) is the
consequence of the fidelity-to-trace inequality.

*Proof.* Root fidelity is multiplicative. Applying (1054.1) without
an expansion in $N_j$ gives, for all sufficiently large $j$,

```math
\mathrm F(\rho_j^{\otimes N_j},Y_j^{\otimes N_j})
 \ge\exp\!\left[-\tfrac12
       (K_\star(Q)+M(|e_j|+\alpha_j))N_j\Delta_j\right].
```

Taking the lower limit proves (1054.12). A zero-loss row has exact
return and product fidelity one, so it requires no separate
limiting convention. Fuchs–van de Graaf and
$P_{\mathrm e,j}=(1-\|\rho_j^{\otimes N_j}-Y_j^{\otimes N_j}\|_1/2)/2$
then prove (1054.13).

For attainment when $\lambda>0$, use the dimension-two physical
witnesses in the proof of Theorem 1054.1, with positive
$\Delta_j\to0$ and $s_j=(-2\log\mathrm F(\rho_j,Y_j))/\Delta_j
\to K_\star(Q)$. Set $N_j=\lceil\lambda/\Delta_j\rceil$. Then
$\lambda\le N_j\Delta_j<\lambda+\Delta_j$, and exactly

```math
\mathrm F(\rho_j^{\otimes N_j},Y_j^{\otimes N_j})
       =\exp[-s_jN_j\Delta_j/2]
       \longrightarrow\exp[-K_\star(Q)\lambda/2].
```

For $\lambda=0$, take the same witnesses and
$N_j=\lceil\Delta_j^{-1/2}\rceil$. Then $N_j\to\infty$,
$N_j\Delta_j\to0$, and their product fidelity tends to one, as
required. $\square$

The claims and proof are repo-derived from the specified Theory
revision: §§1045–1046 supply the arbitrary-perturbation root defect
and finite true-loss comparison, §§1050–1051 supply the physical
paired forms, forward Gram estimate, transverse coefficient and
witnesses, and §§1052–1053 supply the trace-sharp fixed-small-$p$
range.

## 追加锚（本行以下为增补区）
