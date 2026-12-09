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
