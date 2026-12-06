# Stationary edge MPS with segmented measurements: Continuation I

> This volume uses the `generic-v1` atomizer. Published text is append-only; additions and corrections belong after the final append anchor. It is reference input consisting of ordinary mathematical proofs, not Lean declarations or a claim of kernel verification. It continues the numbering of the linked base volume.

## 68. Arbitrarily collapsing pairs in the original stationary floor

This continuation extends [base §67](STATIONARY_EDGE_MPS_SEGMENTED_MEASUREMENTS.md#67-the-unpinched-floor-for-separated-frame-supports) at Theory commit `fd2b9512d8ca51461b0de77028f425d2d278c5bc`. Section 68 removes every within-pair separation condition, §69 treats separated collections of such pairs, and §70 proves matching exponents with the precise prior-mass hypothesis. The physical chart, risk comparison, original floor, and fixed-pair benchmark are those of [base §13](STATIONARY_EDGE_MPS_SEGMENTED_MEASUREMENTS.md#13-a-quadratic-gain-for-the-floored-cross-gram-energy), [§14](STATIONARY_EDGE_MPS_SEGMENTED_MEASUREMENTS.md#14-physical-risk-and-the-scope-of-the-floor-estimate), [§45](STATIONARY_EDGE_MPS_SEGMENTED_MEASUREMENTS.md#45-the-full-common-floor-band-at-sufficiently-small-fixed-contrast), and [§64](STATIONARY_EDGE_MPS_SEGMENTED_MEASUREMENTS.md#64-the-loss-persists-at-a-fixed-interior-regularization). Their statements are retained; the definitions needed here are given explicitly below.

### Physical preparations, priors, and the common floor

Use column transitions, with $M_{ij}$ the probability of moving from $j$ to $i$. Put

$$
P=\frac{\mathbf1\mathbf1^{\mathsf T}}3,\qquad Q=I-P,\qquad
r=\frac1{75},\qquad a=\frac{24}{25},\qquad b=\frac{79}{75}.
$$

Fix $h\in(0,1]$, independently of the supply size. For an ordered real orthonormal frame $W=(u,v)$ of $\mathbf1^\perp$, including both orientations, set

$$
M(W,\delta)=P+rQ+r(uv^{\mathsf T}+\delta vu^{\mathsf T}),\qquad
\delta\in\{0,h\}.
\tag{68.1}
$$

Write $\mathcal M_0,\mathcal M_h$ for these two compact sets of distinct physical matrices. They are doubly stochastic because the perturbations annihilate $\mathbf1$ on both sides. On $\mathbf1^\perp$, the operator $uv^{\mathsf T}+\delta vu^{\mathsf T}$ has norm one. Since $\|Qe_i\|=\sqrt{2/3}$, its physical entries have absolute value at most $2/3$. Combining this with $Q_{ij}\in[-1/3,2/3]$ gives the entry band $[1/3-r,\,1/3+4r/3]=[a/3,b/3]$. At $h=1$ the alternative orientation labels describe the same physical circle; push their measures forward to that circle and merge repeated physical atoms.

A deterministic supply $\mathcal S=(\ell_1,\ldots,\ell_B)$ consists of $B\ge1$ independently stationary blocks of positive integer lengths, with $T=\sum_b\ell_b$. Under each hypothesis one frame is used throughout all true blocks. The null and alternative frame priors $\pi_0,\pi_1$ are independent probability measures; neither frame is coupled to the frame in the other hypothesis. Supports and weights may depend on $\mathcal S$.

The physical tensor at edge label $(i,j)$ is $\sqrt{M_{ij}}\,|i\rangle\langle j|$. In one true block, the vector $v_{M,i,j}^{(\ell)}$ has coordinate

$$
3^{-1/2}\prod_{t=1}^{\ell}\sqrt{M_{x_tx_{t-1}}}
$$

on the legal path $x_0=j,\ldots,x_\ell=i$, and zero on other physical words. Endpoint sectors are orthogonal. For $z=((i_b,j_b))_{b=1}^B$, put

$$
\begin{aligned}
v_{M,z}&=\bigotimes_{b=1}^B v_{M,i_b,j_b}^{(\ell_b)},&
p_z(M)&=\|v_{M,z}\|^2=3^{-B}\prod_b(M^{\ell_b})_{i_bj_b},\\
\rho_{M,\mathcal S}&=\bigoplus_z|v_{M,z}\rangle\langle v_{M,z}|,&
G(M,N)_{ij}&=\sqrt{M_{ij}N_{ij}},\\
\langle v_{M,z},v_{N,z}\rangle
&=3^{-B}\prod_b(G(M,N)^{\ell_b})_{i_bj_b}.&&
\end{aligned}
\tag{68.2}
$$

Thus each true block has its original stationary factor $1/3$, and every $\rho_{M,\mathcal S}$ has trace one. Define the actual mixtures

$$
A=\bigoplus_z A_z=\int\rho_{M,\mathcal S}\,d\pi_0(M),\qquad
\mathsf B=\bigoplus_z\mathsf B_z=\int\rho_{N,\mathcal S}\,d\pi_1(N).
$$

If $(\lambda_{z,i},a_{z,i})$ and $(\mu_{z,j},b_{z,j})$ are their positive sector eigenpairs, retain exactly the original definitions

$$
\begin{aligned}
F_{\mathcal S}(q)
&=\sum_{z,i,j}\frac{q^2\lambda_{z,i}\mu_{z,j}
 |\langle a_{z,i},b_{z,j}\rangle|^2}
 {(\lambda_{z,i}+\mu_{z,j}+q)^2},\qquad q>0,\\
K_{\mathcal S}
&=\sum_{z,i,j}\frac{\lambda_{z,i}\mu_{z,j}
 |\langle a_{z,i},b_{z,j}\rangle|^2}
 {\lambda_{z,i}+\mu_{z,j}}
 =\int_0^\infty F_{\mathcal S}(q)\,\frac{dq}{q^2},\\
e(M,N)&=-2\log\rho(G(M,N)),\qquad
E=E_{\rm pair}(h)=\min_{M\in\mathcal M_0,\,N\in\mathcal M_h}e(M,N).
\end{aligned}
\tag{68.3}
$$

All logarithms are natural. The eigenvalues include the actual endpoint masses and the atom weights. The scalar $q$ is common to all sectors. Normalizing columns below is only a method for estimating support projections; it does not renormalize these mixtures, their measures, or their denominators.

For finite priors, support always means the distinct physical matrices of positive mass. Zero-weight labels are discarded, and identical matrices are merged. There is no lower bound on the remaining positive weights.

**Theorem 68.1 (Uniform pair bound and a collective support test).** Fix $h\in(0,1]$. There is a constant $C_h<\infty$ such that, for every supply having at least one true block with $\ell_b\ge3$, and every pair of independent priors each supported on one or two physical matrices, the following conclusions hold. Put

$$
D=\frac{3b}{a^2}=\frac{1975}{576},\qquad
\Lambda=9D^2=\frac{81b^2}{a^4}=\frac{3900625}{36864},\qquad
\mathcal P_T=C_h(T+1)^4\Lambda^B e^{-ET}.
\tag{68.4}
$$

For every $q>0$,

$$
F_{\mathcal S}(q)\le\frac{q^2}{4}\mathcal P_T.
\tag{68.5}
$$

In each true endpoint sector let $\Pi_{0,z},\Pi_{1,z}$ be the range projections of the actual null and alternative mixtures. The single real collective binary POVM whose null effect is $\Pi_0=\bigoplus_z\Pi_{0,z}$, extended on unused physical words, has zero error on every supported null matrix and alternative error at most $\min(1,\mathcal P_T)$ on every supported alternative matrix. It also gives $K_{\mathcal S}\le\mathcal P_T$.

The constants are uniform over all supports, all positive weights, and all pair gaps. Both orientation circles are allowed, including a pair taking one atom from each circle; at $h=1$ use the physical alternative circle. There is no lower bound on the angular or matrix separation within a pair.

Consequently, along every sequence with $B=o(T)$, for each fixed $s\ge0$,

$$
F_{\mathcal S}(e^{-sT})\le\exp[-(E+2s)T+o(T)].
\tag{68.6}
$$

The block hypothesis is then automatic eventually: if all $\ell_b\le2$, then $T\le2B$. No restriction is imposed on the other block lengths. In particular, pair gaps of size $\kappa T^{-1/2}$ for any fixed $\kappa>0$, $o(T^{-1/2})$, or $e^{-T^2}$ are allowed, as are exact repetitions after merging their masses.

**Proof.** We first obtain a quantitative chart on the physical conditional path laws, and then use exact divided differences to control the support without dividing by a vanishing ordinary Gram eigenvalue.

*Three-edge bridge injectivity, including the differential.* Let $\mathcal K$ be the compact convex set of doubly stochastic $3\times3$ matrices with entries in $[a/3,b/3]$. Fix initial and final vertices $j,k$. On the nine choices of two interior vertices $u,v$, define the positive unit vector

$$
\Phi_{kj}(M)_{uv}
=\sqrt{\frac{M_{uj}M_{vu}M_{kv}}{(M^3)_{kj}}}.
\tag{68.7}
$$

We claim that there is $\beta>0$, depending only on $a,b$, such that simultaneously for all $j,k$ and $M,N\in\mathcal K$,

$$
1-\langle\Phi_{kj}(M),\Phi_{kj}(N)\rangle
\ge\beta\|M-N\|_F^2.
\tag{68.8}
$$

First prove injectivity. If $\Phi_{kj}(M)=\Phi_{kj}(N)$, write $L_{vu}=\log(N_{vu}/M_{vu})$. Equality of all squared coordinates in (68.7) gives

$$
L_{uj}+L_{vu}+L_{kv}=C\qquad\text{for every }u,v.
\tag{68.9}
$$

Rearranging shows $L_{vu}=A_v+B_u$. Substitution in (68.9) shows $A_u+B_u=d$ independent of $u$. Hence

$$
L_{vu}=d+A_v-A_u,\qquad
N=e^d\operatorname{diag}(e^A)\,M\operatorname{diag}(e^{-A}).
$$

Both stochastic matrices have spectral radius one, so $d=0$. Their column sums imply $(e^A)^{\mathsf T}M=(e^A)^{\mathsf T}$. At a largest coordinate, the row-stochastic matrix $M^{\mathsf T}$ expresses that coordinate as a strictly positive weighted average of all coordinates. Equality forces every coordinate of $e^A$ to be the same. Thus $N=M$.

For the differential, let $X$ belong to the entire doubly stochastic tangent space, so that every row and column sum of $X$ is zero. If $d\Phi_{kj,M}(X)=0$, logarithmic differentiation of (68.7), now with $L_{vu}=X_{vu}/M_{vu}$, again gives (68.9) for a constant $C$. The same algebra yields

$$
X_{vu}=M_{vu}(d+A_v-A_u),\qquad
0=d+\sum_vM_{vu}A_v-A_u.
$$

Summing the second identity over $u$ and using both stochasticity conditions gives $3d=0$. The positive maximum principle for $M^{\mathsf T}$ then makes $A$ constant, and $X=0$. This proves differential injectivity on the whole affine tangent space, also when $M$ is a relative boundary point of $\mathcal K$.

Here is the needed uniform consequence, rather than just a pointwise inverse assertion. If there were no $L_{kj}>0$ with

$$
\|\Phi_{kj}(M)-\Phi_{kj}(N)\|\ge L_{kj}\|M-N\|_F,
$$

there would be distinct $M_n,N_n\in\mathcal K$ for which the ratio of the two sides without $L_{kj}$ tends to zero. Pass to convergent subsequences. If the limits differ, continuity and injectivity contradict this. Otherwise both limits are $M_*$. After a further subsequence, $(N_n-M_n)/\|N_n-M_n\|_F$ converges to a unit tangent $X$. The map is smooth on a positive affine neighborhood of $M_*$, so its uniformly continuous derivative, integrated along the segment from $M_n$ to $N_n$, gives

$$
\frac{\Phi_{kj}(N_n)-\Phi_{kj}(M_n)}{\|N_n-M_n\|_F}
\longrightarrow d\Phi_{kj,M_*}(X).
$$

This has nonzero norm by differential injectivity, another contradiction. Take the minimum over the nine endpoint choices and use the identity $1-\langle x,y\rangle=\|x-y\|^2/2$ for unit real vectors. This proves (68.8).

*Lifting the bridge estimate to every true endpoint sector.* Define

$$
u_z(M)=\frac{v_{M,z}}{\|v_{M,z}\|},\qquad
R_z(M,N)=\langle u_z(M),u_z(N)\rangle
=\prod_b\frac{(G(M,N)^{\ell_b})_{i_bj_b}}
 {\sqrt{(M^{\ell_b})_{i_bj_b}(N^{\ell_b})_{i_bj_b}}}.
\tag{68.10}
$$

The squared coordinates of $u_z(M)$ are the original path law conditioned on the true endpoints. Choose three consecutive edges in a true block of length at least three. Algebraically condition on all vertices outside the two interior vertices of these three edges, including vertices in the other blocks. For each exterior record $x$, the two remaining conditional square-root laws are $\Phi_{k(x)j(x)}(M)$ and $\Phi_{k(x)j(x)}(N)$. The chain rule for Hellinger affinity is the exact identity

$$
R_z(M,N)=\sum_x\sqrt{P_M^{\rm out}(x)P_N^{\rm out}(x)}
\langle\Phi_{k(x)j(x)}(M),\Phi_{k(x)j(x)}(N)\rangle.
$$

The exterior affinity is at most one by Cauchy–Schwarz. Equation (68.8) therefore gives, uniformly in $z$ and the supply,

$$
1-R_z(M,N)\ge\beta\|M-N\|_F^2.
\tag{68.11}
$$

The conditional decomposition is an identity for estimating the original columns. It introduces no physical conditioning operation, new preparation, or change in endpoint masses.

*Exact pair Gram and its retained tangent direction.* To cover all physical circles explicitly, take $e=(1,-1,0)/\sqrt2$, $f=(1,1,-2)/\sqrt6$, and

$$
S=ef^{\mathsf T}+fe^{\mathsf T},\qquad
L=ff^{\mathsf T}-ee^{\mathsf T},\qquad
K_0=ef^{\mathsf T}-fe^{\mathsf T}.
$$

These matrices are mutually Frobenius-orthogonal and have squared norm two. The full chart from base §13 is

$$
M_\delta(t,\sigma)=P+rQ+\frac r2\big[(1+\delta)(S\cos t+L\sin t)
 +\sigma(1-\delta)K_0\big],\qquad\sigma\in\{+1,-1\}.
\tag{68.12}
$$

For a same-circle pair choose a shortest oriented angular lift $t,t+\epsilon$, with $0<|\epsilon|\le\pi$. Suppress the fixed $z,\delta,\sigma$ and write

$$
u=u_z(M_\delta(t,\sigma)),\quad
u_+=u_z(M_\delta(t+\epsilon,\sigma)),\quad
k=\langle u,u_+\rangle,\quad
s_k=\sqrt{1-k^2},\quad d=\frac{u_+-u}{\epsilon}.
$$

The exact Gram matrix of the physical columns $[u,d]$ is

$$
H=\begin{pmatrix}
1&(k-1)/\epsilon\\
(k-1)/\epsilon&2(1-k)/\epsilon^2
\end{pmatrix},\qquad
\det H=\frac{1-k^2}{\epsilon^2}.
\tag{68.13}
$$

The angular chord satisfies

$$
\begin{aligned}
\|M_\delta(t+\epsilon,\sigma)-M_\delta(t,\sigma)\|_F^2
&=2r^2(1+\delta)^2\sin^2(\epsilon/2)\\
&\ge\frac{2r^2}{\pi^2}\epsilon^2.
\end{aligned}
$$

Since $1-k^2\ge1-k$, (68.11) gives

$$
s_k^2\ge\eta\epsilon^2,\qquad
\eta=\frac{2\beta r^2}{\pi^2}>0.
\tag{68.14}
$$

An exact orthonormal basis of the two-column support is

$$
\begin{aligned}
e_0&=u,\\
e_1&=\frac{u_+-ku}{s_k}
 =\frac{\epsilon}{s_k}d+\frac{1-k}{s_k}u,\\
\left|\frac{\epsilon}{s_k}\right|&\le\eta^{-1/2},\qquad
0\le\frac{1-k}{s_k}\le1.
\end{aligned}
\tag{68.15}
$$

These coefficients remain bounded for arbitrarily fast collapse. At fixed supply, differentiating $\|u(t)\|^2=1$ gives $\langle u,u'\rangle=0$ and

$$
1-k=\frac{\epsilon^2}{2}\|u'(t)\|^2+o(\epsilon^2),\qquad
e_1\longrightarrow\operatorname{sign}(\epsilon)\frac{u'(t)}{\|u'(t)\|}.
$$

The derivative is nonzero by (68.11) and the nonzero angular chord derivative. This tangent limit describes the geometry; the finite-supply bounds use the exact identity (68.15), with no Taylor remainder. At an exactly repeated physical atom the support is one-dimensional after merging, so only $u$ is used.

For a pair from opposite orientation circles at $\delta<1$, the orthogonal skew parts alone give

$$
\|M_\delta(t,+)-M_\delta(t',-)\|_F^2\ge2r^2(1-\delta)^2.
$$

Thus (68.11) bounds $s_k$ below by $\sqrt{2\beta}\,r(1-\delta)$. The expression $(u_+-ku)/s_k$ is then a point-column combination with coefficients bounded at fixed $h$. This covers $\delta=0$ and, when $h<1$, $\delta=h$. When $h=1$ the alternative labels have already been identified and the same-circle argument applies. These exhaust the orientation cases.

For later use, the cross Gram of two same-circle pairs is completely explicit. Set $f(t,u)=R_z(M_0(t,\sigma),M_h(u,\tau))$ and use gaps $\epsilon,\nu$ and within-class overlaps $k_0,k_1$, with $s_i=\sqrt{1-k_i^2}$. In the exact bases (68.15), its entries are

$$
\begin{aligned}
Q_{00}&=f(t,u),\\
Q_{10}&=\frac{f(t+\epsilon,u)-k_0f(t,u)}{s_0},\\
Q_{01}&=\frac{f(t,u+\nu)-k_1f(t,u)}{s_1},\\
Q_{11}&=\frac{f(t+\epsilon,u+\nu)-k_0f(t,u+\nu)
 -k_1f(t+\epsilon,u)+k_0k_1f(t,u)}{s_0s_1}.
\end{aligned}
\tag{68.16}
$$

Here every $f$ and $k_i$ is the endpoint-power product (68.10). In particular, for one pair in each class, $\operatorname{Tr}(\Pi_{0,z}\Pi_{1,z})=\sum_{a,b=0}^1|Q_{ab}|^2$ exactly.

*Physical derivative and divided-difference domination.* Positivity and compactness give a finite bound $K_h$ on $|\partial_t\log M_\delta(t,\sigma)_{ij}|$ over both classes and all circles. On a legal path the logarithmic derivative of the unnormalized amplitude is a sum of $T$ terms, each at most $K_h/2$ in absolute value. The logarithmic derivative of its normalizing norm is the expectation of this sum under the conditioned path law. Consequently, coordinate by coordinate,

$$
|\partial_t u_z(M_\delta(t,\sigma))_x|
\le K_hT\,u_z(M_\delta(t,\sigma))_x.
\tag{68.17}
$$

This calculation includes the derivatives of the true endpoint-power normalization. Illegal path coordinates and their derivatives are zero. For overlaps $f$ between any two circles, also within the same class when the variables are independent, positivity therefore gives

$$
|\partial_t f|,\ |\partial_u f|\le K_hT f,\qquad
|\partial_t\partial_u f|\le(K_hT)^2 f.
\tag{68.18}
$$

For completeness, the positive endpoint-power estimate retaining the Perron exponent is uniform. The entries of $G$ lie in $[a/3,b/3]$. A positive left Perron vector $w$ satisfies

$$
\rho(G)w_j=\sum_iw_iG_{ij},\qquad
\frac{\max_jw_j}{\min_jw_j}\le\frac ba.
$$

It follows from $w^{\mathsf T}G^\ell=\rho(G)^\ell w^{\mathsf T}$ that every column sum of $G^\ell$ is at most $(b/a)\rho(G)^\ell$. Each entry of $M^\ell,N^\ell$ is at least $a/3$ for $\ell\ge1$, by column stochasticity and the entry band. Equation (68.10) implies

$$
R_z(M,N)\le D^B\rho(G(M,N))^T.
\tag{68.19}
$$

Associate a carrier to each support of size at most two: for a same-circle pair, take a shortest closed angular arc between its atoms, of length at most $\pi$; for an opposite-orientation pair take its two points; for a singleton take its point. All carriers consist of actual physical matrices. Let $\mathcal C_0,\mathcal C_1$ be the two carriers and define

$$
E_{\mathcal C}=\min_{M\in\mathcal C_0,\,N\in\mathcal C_1}e(M,N)\ge E.
\tag{68.20}
$$

On their whole product, (68.19) is at most $D^B e^{-E_{\mathcal C}T/2}$. The fundamental theorem of calculus gives the physical divided difference

$$
d_0=\int_0^1\partial_tu_z(M_0(t+\theta\epsilon,\sigma))\,d\theta,
$$

with the same formula for $d_1$ and gap $\nu$. Thus (68.18), integrated once or once in each independent variable, proves

$$
\begin{aligned}
|\langle d_0,u_1\rangle|,\ |\langle u_0,d_1\rangle|
&\le K_hT D^B e^{-E_{\mathcal C}T/2},\\
|\langle d_0,d_1\rangle|
&\le(K_hT)^2D^B e^{-E_{\mathcal C}T/2}.
\end{aligned}
\tag{68.21}
$$

Negative oriented gaps obey the same identities on $[0,1]$. All integrations remain on the specified carriers. Combining (68.15), (68.19), and (68.21), or using the bounded point combinations for opposite orientations, shows that every cross entry in exact orthonormal cluster bases satisfies

$$
|Q_{ab}|\le C_h(T+1)^2D^B e^{-E_{\mathcal C}T/2}.
\tag{68.22}
$$

For a singleton or an $e_0$ column the required polynomial degree is smaller. There are at most four entries per sector and $9^B$ true endpoint tuples. Squaring and summing gives, after enlarging $C_h$ once,

$$
\sum_z\operatorname{Tr}(\Pi_{0,z}\Pi_{1,z})
\le C_h(T+1)^4\Lambda^B e^{-E_{\mathcal C}T}
\le\mathcal P_T.
\tag{68.23}
$$

*Transfer to the unchanged floor and an achievable physical test.* Every positive eigenvector of $A_z$ or $\mathsf B_z$ lies in the corresponding support just estimated. For any positive $\lambda,\mu$ and any $q>0$,

$$
\frac{\lambda\mu}{(\lambda+\mu+q)^2}\le\frac14.
$$

Using the actual eigenvalues in (68.3) therefore gives

$$
F_{\mathcal S}(q)
\le\frac{q^2}{4}\sum_z\sum_{i,j}|\langle a_{z,i},b_{z,j}\rangle|^2
=\frac{q^2}{4}\sum_z\operatorname{Tr}(\Pi_{0,z}\Pi_{1,z}).
\tag{68.24}
$$

For the test, choose the null effect $\Pi_0=\bigoplus_z\Pi_{0,z}$ on the legal-path subspace and, for example, zero on its orthogonal complement. Its complementary effect decides the alternative. This is a single real orthogonal projection and hence an allowed collective binary measurement on the original supplied edges. Every supported null state lies in its range. For each supported alternative $N$, the actual sector operator $R_{N,z}=|v_{N,z}\rangle\langle v_{N,z}|$ satisfies

$$
0\le R_{N,z}\le\Pi_{1,z},
$$

because its range is contained there and $\|R_{N,z}\|=p_z(N)\le1$. Thus its erroneous-null probability is

$$
\operatorname{Tr}(\rho_{N,\mathcal S}\Pi_0)
\le\sum_z\operatorname{Tr}(\Pi_{0,z}\Pi_{1,z})\le\mathcal P_T.
\tag{68.25}
$$

The same bound holds for the alternative mixture. Moreover,

$$
K_{\mathcal S}
\le\sum_{z,i,j}\mu_{z,j}|\langle a_{z,i},b_{z,j}\rangle|^2
=\operatorname{Tr}(\mathsf B\Pi_0)\le\mathcal P_T.
\tag{68.26}
$$

No cluster Gram eigenvalue has replaced a physical mixture eigenvalue. The support test uses the true orthogonal endpoint decomposition in one effect; no additional state pinching or physical unitary covariance is assumed. Finally, $\log\mathcal P_T=-ET+O_h(B+\log(T+1))$, proving (68.6). Every conclusion also holds with $E$ replaced by $E_{\mathcal C}$ in the bound. $\square$

## 69. Separated collections of arbitrarily collapsing pairs

Here the number of clusters may vary with the supply. Separation is imposed on different carriers within a class, and no separation is imposed between the two atoms inside one cluster. This distinction makes the derivative integrals in (68.21) compatible with a uniform estimate for the whole support.

**Theorem 69.1 (Full support bound for separated pair clusters).** Keep all physical conventions of §68, fix $h\in(0,1]$, and suppose at least one true block has length at least three. Partition the distinct physical support in class $i$ into $m_i\ge1$ nonempty clusters $S_{i,a}$, each of size at most two. Let $\mathcal C_{i,a}$ be their carriers as defined before (68.20), with the physical single-circle interpretation at $h=1$. Suppose that in either class any two different carriers have Frobenius distance at least $\gamma>0$; distance here means the infimum over all points in the two carriers. Put

$$
c=\frac{a}{8b},\qquad m_*=\max(m_0,m_1).
$$

There are constants $J_h,C_h<\infty$, independent of supports, weights, and supply, such that if

$$
(m_*-1)J_h(T+1)^2(3/a)^B
\exp[-c\gamma^2(T-B)/2]\le\frac12,
\tag{69.1}
$$

then, writing $\mathcal C_i$ for the union of class-$i$ carriers and $E_{\mathcal C}$ for the minimum of $e(M,N)$ on $\mathcal C_0\times\mathcal C_1$,

$$
\begin{aligned}
\mathcal P_{T,\mathcal C}
&=C_hm_0m_1(T+1)^4\Lambda^B e^{-E_{\mathcal C}T},\\
F_{\mathcal S}(q)&\le\frac{q^2}{4}\mathcal P_{T,\mathcal C}quad(q>0),
\qquad K_{\mathcal S}\le\mathcal P_{T,\mathcal C}.
\end{aligned}
\tag{69.2}
$$

The actual null support projection has zero error on every supported null state and alternative error at most $\min(1,\mathcal P_{T,\mathcal C})$ on every supported alternative state. Since $E_{\mathcal C}\ge E$, the bound remains valid with $E$ in place of $E_{\mathcal C}$. All these estimates are uniform over positive weights and arbitrarily small within-cluster gaps.

For bounded cluster counts and carriers converging to distinct fixed centers within each class, (69.1) holds eventually when $B=o(T)$. In this situation each cluster may contain two atoms collapsing at an arbitrary rate, including $T^{-1/2}$ with any constant or faster. Condition (69.1) is not automatic when different cluster carriers are separated by only a fixed multiple of $T^{-1/2}$.

**Proof.** We give the whole-span argument explicitly. It is necessary because estimates for individual pair spans do not alone control the span of their union.

First recall, with its proof, the within-class estimate underlying base Theorem 67.1. For any two positive doubly stochastic matrices in the entry band, set $G=\sqrt{M\circ N}$ and let $d_j=1-\sum_iG_{ij}$. Cauchy–Schwarz gives $d_j\ge0$, and

$$
\begin{aligned}
d_j&=\frac12\sum_i(\sqrt{M_{ij}}-\sqrt{N_{ij}})^2,\\
\sum_jd_j&\ge\frac{3}{8b}\|M-N\|_F^2.
\end{aligned}
$$

Because $G_{ij}\ge a/3$, every column sum of $G^2$ is at most

$$
\sum_k(1-d_k)G_{kj}
\le1-\frac a3\sum_kd_k
\le1-c\|M-N\|_F^2.
$$

The induced column-sum norm of $G$ is at most one. Taking powers yields

$$
(G^\ell)_{ij}
\le\exp[-c\|M-N\|_F^2\lfloor\ell/2\rfloor].
$$

The denominator in each block of (68.10) is at least $a/3$, and $\sum_b\lfloor\ell_b/2\rfloor\ge(T-B)/2$. Consequently, throughout any two carriers at distance at least $\gamma$,

$$
R_z(M,N)\le(3/a)^B\exp[-c\gamma^2(T-B)/2].
\tag{69.3}
$$

Choose the exact orthonormal columns (68.15) within each same-circle pair, the bounded point-column basis for an opposite-orientation pair, and the unit column for a singleton. In class $i$ concatenate them into a synthesis matrix $U_{i,z}$. Its Gram $H_{i,z}=U_{i,z}^*U_{i,z}$ has identity diagonal cluster blocks. Apply (68.18), the integral divided differences, and the bounded basis coefficients to (69.3), just as in (68.21)–(68.22). Every off-diagonal cluster block has operator norm at most

$$
J_h(T+1)^2(3/a)^B\exp[-c\gamma^2(T-B)/2].
\tag{69.4}
$$

Each block has at most two rows and two columns, so its operator norm is at most twice its largest entry in absolute value; this factor is absorbed in $J_h$. Opposite-orientation point combinations need no angular integration. For same-circle combinations all integration points stay in the carriers, which explains the carrier separation assumption.

To verify the Gram lower bound, split a coefficient vector into cluster components $x_a$. If $L_{ab}$ bounds the norm of the $(a,b)$ block, then $L_{ab}=L_{ba}$ and

$$
\left|\sum_{a\ne b}\langle x_a,(H_{i,z})_{ab}x_b\rangle\right|
\le\sum_{a\ne b}L_{ab}\|x_a\|\|x_b\|
\le\left(\max_a\sum_{b\ne a}L_{ab}\right)\sum_a\|x_a\|^2.
$$

The last step uses $2\|x_a\|\|x_b\|\le\|x_a\|^2+\|x_b\|^2$. Equations (69.1) and (69.4) give $H_{i,z}\ge I/2$. Therefore $U_{i,z}H_{i,z}^{-1/2}$ is an orthonormal frame for the full physical support, and

$$
\begin{aligned}
\operatorname{Tr}(\Pi_{0,z}\Pi_{1,z})
&=\|H_{0,z}^{-1/2}U_{0,z}^*U_{1,z}H_{1,z}^{-1/2}\|_{\rm HS}^2\\
&\le4\|U_{0,z}^*U_{1,z}\|_{\rm HS}^2.
\end{aligned}
\tag{69.5}
$$

There are at most $(2m_0)(2m_1)$ entries in the cross matrix, each bounded by (68.22) using the two carrier unions. Sum their squares and then sum the $9^B$ sectors. Increasing $C_h$ gives

$$
\sum_z\operatorname{Tr}(\Pi_{0,z}\Pi_{1,z})
\le C_hm_0m_1(T+1)^4\Lambda^B e^{-E_{\mathcal C}T}.
\tag{69.6}
$$

Equations (68.24)–(68.26) now prove every floor, energy, and physical-test assertion with the original eigenvalues and common $q$.

Finally, if the carrier counts are bounded and their limits are distinct within each class, the separation $\gamma$ can be fixed positive for all sufficiently large supplies. The logarithm of the left side of (69.1), when $m_*>1$, is at most $-c\gamma^2T/2+O_h(B+\log(T+1))$, which tends to $-\infty$ for $B=o(T)$. If $m_*=1$, (69.1) has left side zero. $\square$

## 70. Matching exponents, prior-mass scope, and the remaining gap

The lower bound must use unnormalized physical overlaps. This supplies the missing direction for an exact rate and explains why tiny weights of individual atoms inside a collapsing pair cause no problem, whereas tiny total masses of all minimizing clusters can matter.

**Corollary 70.1 (Exact rates for collapsing cluster supports).** Fix $h\in(0,1]$ and a sequence of supplies with $T\to\infty$ and $B=o(T)$. Suppose that in each class the actual finite support is partitioned into a fixed finite number of nonempty clusters $S_{i,a}$ of size at most two. The same conclusions apply after any fixed relabeling, or subsequentially when bounded cluster counts stabilize. Let their respective carriers $\mathcal C_{0,a}$ and $\mathcal C_{1,b}$ converge in Frobenius Hausdorff distance to singleton centers $\{M_a^*\}$ and $\{N_b^*\}$, distinct within each class. Thus the supremum of the distance to its indexed center over each carrier tends to zero. Assume (69.1) eventually; in the stated distinct-center setting it follows from Theorem 69.1. Define

$$
e_*=\min_{a,b}e(M_a^*,N_b^*)
=\min_{a,b}\big[-2\log\rho(G(M_a^*,N_b^*))\big].
\tag{70.1}
$$

Suppose that some pair $(a_*,b_*)$ attaining this minimum has total cluster masses $\alpha_T=\pi_0(S_{0,a_*})$ and $\beta_T=\pi_1(S_{1,b_*})$ satisfying

$$
-\log(\alpha_T\beta_T)=o(T).
\tag{70.2}
$$

Then, for every fixed $s\ge0$,

$$
\begin{aligned}
\log F_{\mathcal S}(e^{-sT})&=-(e_*+2s)T+o(T),\\
\log K_{\mathcal S}&=-e_*T+o(T),\\
\log R_{\rm Bayes}^*(\pi_0,\pi_1;\mathcal S)&=-e_*T+o(T).
\end{aligned}
\tag{70.3}
$$

Here Bayes risk uses equal hypothesis probabilities and the stated independent within-class priors. The optimal minimax maximum conditional error on these specified supports also satisfies

$$
\log R_{\rm supp}^*(\mathcal S)=-e_*T+o(T).
\tag{70.4}
$$

For one collapsing pair or singleton per class, the masses in (70.2) are both one, so no atom-weight hypothesis is needed. If the two limiting centers attain $E_{\rm pair}(h)$, the exact original floor exponent is $E_{\rm pair}(h)+2s$ for all fixed $s\ge0$, at every fixed $h\in(0,1]$. No uniformity as $h\to0$ or $h\to1$ is asserted for the constants.

**Proof.** The three-edge block condition holds eventually because $B=o(T)$. We first derive a uniform physical fixed-pair lower bound, including all stationary factors.

For any allowed real pair $M,N$, set $G=G(M,N)$ and $\rho=\rho(G)$. Its column sums are at most one by Cauchy–Schwarz, so $0<\rho\le1$. A positive left Perron vector has coordinate ratio at most $b/a$, as in the proof of (68.19). Consequently, for every $m\ge0$ the sum of column $j$ of $G^m$ is at least $(a/b)\rho^m$. This includes $m=0$. Since each entry of $G$ is at least $a/3$, for $\ell\ge1$,

$$
(G^\ell)_{ij}
\ge\frac{a^2}{3b}\rho^{\ell-1}
\ge\frac{a^2}{3b}\rho^\ell.
$$

In one true block the actual overlap is $(G^\ell)_{ij}/3$. Squaring, summing the nine endpoint entries, and multiplying over true blocks gives

$$
\begin{aligned}
\sum_z|\langle v_{M,z},v_{N,z}\rangle|^2
&=\prod_{b=1}^B\left[\frac19\sum_{i,j}(G^{\ell_b})_{ij}^2\right]\\
&\ge\left(\frac{a^4}{9b^2}\right)^B e^{-e(M,N)T},\qquad
\frac{a^4}{9b^2}=\frac{331776}{3900625}.
\end{aligned}
\tag{70.5}
$$

This is a bound for the unnormalized physical vectors. Independence of the hypothesis priors gives exactly

$$
\operatorname{Tr}(A\mathsf B)
=\iint\sum_z|\langle v_{M,z},v_{N,z}\rangle|^2
\,d\pi_0(M)\,d\pi_1(N).
\tag{70.6}
$$

The positive Perron root is continuous, and all carriers lie in compact positive matrix sets. On the minimizing cluster product, $e(M,N)=e_*+o(1)$ uniformly. Restricting (70.6) to this product and using (70.2), (70.5), and $B=o(T)$ yields

$$
\operatorname{Tr}(A\mathsf B)
\ge\alpha_T\beta_T
\left(\frac{a^4}{9b^2}\right)^B e^{-(e_*+o(1))T}
=\exp[-e_*T-o(T)].
\tag{70.7}
$$

The same continuity on all carrier products shows $E_{\mathcal C}=e_*+o(1)$. Theorem 69.1, with bounded $m_i$, therefore gives

$$
\mathcal P_{T,\mathcal C}=\exp[-e_*T+o(T)].
\tag{70.8}
$$

Every physical mixture eigenvalue is at most one because its full mixture has trace one. Hence for every $0<q\le1$ the original floor and energy obey

$$
F_{\mathcal S}(q)\ge\frac{q^2}{9}\operatorname{Tr}(A\mathsf B),\qquad
K_{\mathcal S}\ge\frac12\operatorname{Tr}(A\mathsf B).
\tag{70.9}
$$

Combine these with (69.2), (70.7), and (70.8). This proves the first two identities of (70.3). In fact the logarithmic remainder in the floor comparison can be chosen independently of $s\ge0$, since the inequalities compare $F_{\mathcal S}(q)/q^2$ uniformly for $0<q\le1$.

For completeness, the needed physical Bayes comparison from base Proposition 14.1 has a short proof. Let $P$ be any null-deciding effect. Write

$$
\langle a_i,b_j\rangle=\langle a_i,Pb_j\rangle
 +\langle a_i,(I-P)b_j\rangle.
$$

Weighted Cauchy–Schwarz gives, in each sector,

$$
\frac{\lambda_i\mu_j}{\lambda_i+\mu_j}|\langle a_i,b_j\rangle|^2
\le\mu_j|\langle a_i,Pb_j\rangle|^2
 +\lambda_i|\langle a_i,(I-P)b_j\rangle|^2.
$$

If $P$ couples sectors, use its sector compression in this identity; the error traces only depend on those compressions. Bessel's inequality, $P^2\le P$, and $(I-P)^2\le I-P$ then give

$$
K_{\mathcal S}\le\operatorname{Tr}(\mathsf B P)
 +\operatorname{Tr}(A(I-P))=2R_{\rm Bayes}(P).
\tag{70.10}
$$

The support test in Theorem 69.1 has Bayes error at most $\mathcal P_{T,\mathcal C}/2$. Thus

$$
\frac12K_{\mathcal S}\le R_{\rm Bayes}^*
\le\frac12\mathcal P_{T,\mathcal C},
$$

which proves the Bayes identity in (70.3). To specify the minimax scope explicitly, define

$$
R_{\rm supp}^*(\mathcal S)=\inf_{0\le P\le I}
\max\left\{
\sup_{M\in\operatorname{supp}\pi_0}\operatorname{Tr}(\rho_{M,\mathcal S}(I-P)),
\sup_{N\in\operatorname{supp}\pi_1}\operatorname{Tr}(\rho_{N,\mathcal S}P)
\right\}.
\tag{70.11}
$$

For every $P$, this maximum is at least its equal-prior Bayes error for the given priors. The support test bounds it above by $\mathcal P_{T,\mathcal C}$. Equations (70.3) and (70.8) give (70.4). All tests act on the original supplied states. $\square$

### Exact weight scope and unresolved extensions

Theorems 68.1 and 69.1 impose no lower bound on any positive weight. Condition (70.2) is a sufficient condition for matching the floor, energy, and Bayes exponents to the unweighted limiting geometric minimum. Only total masses of a minimizing cluster pair enter it: no lower bound on either constituent atom is required. With several clusters, if every minimizing cluster-pair product is exponentially small, that particular prior-dependent equality is not concluded by the argument. The uniform upper bounds still apply.

The specified-support minimax equality has a further weight-independent interpretation. Under the geometric hypotheses of Corollary 70.1, choose one actual atom from each of a minimizing pair of nonempty clusters. These two atoms converge to a minimizing center pair, regardless of their original weights. Apply (70.5), (70.9), and (70.10) to Dirac priors on these atoms. Their equal-prior Bayes risk is at least $\exp[-e_*T-o(T)]/4$, and it lower bounds the minimax risk on the whole specified supports. The support-test upper bound is unchanged. Thus (70.4) itself also holds without (70.2); this observation does not remove the mass hypothesis from the floor, energy, or Bayes assertions for the original mixtures.

The advance is a finite-supply estimate and an exact asymptotic theorem in its stated collapsing-support regimes at arbitrary fixed positive contrast, including uneven supplies with $B=o(T)$. Base Theorem 64.1 already handles a Dirac prior pair, and base Theorem 67.1 already handles separated finite supports and their fixed-support exact rates. The additional point is uniform control when a two-point ordinary Gram degenerates. Base Theorem 45.1 treats arbitrary Borel priors only on an existential interval of small fixed contrasts. The local-contrast results in base §§27–28 use a different scaling and supply; they are not fixed-$h$ floor theorems. Base §§63–64 explain why count pinching cannot supply the present original-floor comparison, and base Proposition 65.1 rules out assuming exact physical covariance of angle shifts.

For three or more distinct atoms collapsing to one center, higher divided differences require uniform independence of the appropriate physical jets modulo the lower-order span. The bridge differential above proves first-order injectivity, not the necessary higher-jet statement. For different carriers only $O(T^{-1/2})$ apart, the block dominance condition (69.1) can fail; a joint cluster Gram estimate is needed. For general Borel priors, the number and order of required directions may grow. Finite rank, weak convergence of priors, or a small trace-distance error does not by itself compare floors at $q=e^{-sT}$ exponentially. The arbitrary-$h$ small-$s$ Borel band left open after base §67 therefore remains open.

For two distinct atoms approaching a common frame, (68.13)–(68.16) retain a point-plus-tangent plane. An exactly merged atom has only a point line. No exact rank-one compression identity for the original floor is asserted; the positive theorem does not require a counterexample to such an identity.

### Sources, authorship context, and validation boundary

**Source and status.** This manuscript is a `repo-derived` continuation of the pinned base, prepared from the complete ordinary proof *Collapsing pairs in the actual stationary edge-MPS floor*, dated 7 December 2026, in `proof.txt` (SHA-256 `692eb07c3fe77c4091864930a0eb226fce6c4439a2f76008e9906275b2961991`). It preserves that proof's source attribution and makes no literature-priority claim. The scoped prior library search reported there found no stationary-edge MPS/secant theorem; it is not an exhaustive literature search. No external literature result is needed without a proof here.

| Pinned reference | Exact use in this continuation |
| --- | --- |
| [Base §13](STATIONARY_EDGE_MPS_SEGMENTED_MEASUREMENTS.md#13-a-quadratic-gain-for-the-floored-cross-gram-energy) | Physical circles, entry band, independent frame variables, and pair Perron rate. |
| [Base §14, Proposition 14.1](STATIONARY_EDGE_MPS_SEGMENTED_MEASUREMENTS.md#14-physical-risk-and-the-scope-of-the-floor-estimate) | Any-effect Bayes/energy comparison, reproved in (70.10); no Haar prior assumption is used here. |
| [Base §45, equations (45.1)–(45.2)](STATIONARY_EDGE_MPS_SEGMENTED_MEASUREMENTS.md#45-the-full-common-floor-band-at-sufficiently-small-fixed-contrast) | Original physical path vectors, stationary factors, trace-one mixtures, sector masses, and common-floor denominators. |
| [Base §64, Theorem 64.1](STATIONARY_EDGE_MPS_SEGMENTED_MEASUREMENTS.md#64-the-loss-persists-at-a-fixed-interior-regularization) | Fixed-pair lower-bound benchmark, made uniform and explicit in (70.5). |
| [Base §67, Theorem 67.1](STATIONARY_EDGE_MPS_SEGMENTED_MEASUREMENTS.md#67-the-unpinched-floor-for-separated-frame-supports) | Separated-support Gram estimate; the needed positive-matrix estimate is reproved in (69.3). |

The base path is `docs/develop/theory/STATIONARY_EDGE_MPS_SEGMENTED_MEASUREMENTS.md` at Theory SHA `fd2b9512d8ca51461b0de77028f425d2d278c5bc`; a fixed revision is available through the [pinned base reference](https://github.com/the-omega-institute/trureturing-source-theories/blob/fd2b9512d8ca51461b0de77028f425d2d278c5bc/docs/develop/theory/STATIONARY_EDGE_MPS_SEGMENTED_MEASUREMENTS.md). The intended path for this new volume is `docs/develop/theory/STATIONARY_EDGE_MPS_SEGMENTED_MEASUREMENTS_CONTINUATION_I.md`. A brief old-volume navigation append links here without moving or copying any existing atom.

The original source search also identified `D5.S3.Combinatorics.Graph.Pressure.MarkovAdditive.harmonic_constant` in `D5/S3/Combinatorics/Graph/Pressure/MarkovAdditiveCurvature.lean` at main SHA `742ddded4d3a421f428407c0f2f931f562c81429`. The strictly positive maximum-principle case needed here is proved directly above; no compiled reuse is claimed. The recorded Mathlib pin is `56a005855ea17e0b0958f73ec801ae140b0a1679`, verified in that main revision's `lake-manifest.json`; no Lean execution is part of this manuscript preparation.

A Codex CLI worker developed the three-edge bridge and tangent-secant proof. The rational replay checks all nine endpoint log-constraint ranks, the augmented stochastic rank at four band matrices, and the secant Gram identities, chart norms and Perron constants. The pin and verification hashes are recorded with the persistent proof.

## 追加锚（本行以下为增补区）
