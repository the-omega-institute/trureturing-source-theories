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

## 71. A uniform finite-time estimate for every bounded support size

**Theorem 71.1 (A separation-free finite-time bound).** Retain the physical matrices, endpoint sectors, original mixture operators, and common floor $F_{\mathcal S}(q)$ of §§68–70. Fix $h\in(0,1]$ and an integer $m\ge1$. After identical physical matrices have been merged, let each of the two independent priors have at most $m$ positive-weight support points. Put

$$
H= B+\log(T+1),\qquad E=E_{\rm pair}(h),
$$

and let $e(M,N)=-2\log\rho(\sqrt{M\circ N})$. There are constants $\delta_{h,m}>0$ and $C_{h,m}<\infty$ such that, for every positive block supply with $T=\sum_b\ell_b$ and

$$
H\le \delta_{h,m}T,
\tag{71.1}
$$

the following estimates hold for every $q>0$:

$$
F_{\mathcal S}(q)\le \frac{q^2}{4}\exp[-ET+C_{h,m}H].
\tag{71.2}
$$

The direct sum of the actual null-support projections is a real collective binary effect. Its null error is zero, and its error on every positive-weight alternative state is at most

$$
\min\{1,\exp[-ET+C_{h,m}H]\}.
\tag{71.3}
$$

In particular, if $B=o(T)$, then (71.1) holds eventually and, for every fixed $s\ge0$,

$$
F_{\mathcal S}(e^{-sT})\le \exp[-(E+2s)T+o(T)].
\tag{71.4}
$$

No minimum separation between points in either support is assumed, and the constants are independent of all positive atom weights.

**Proof.** Choose $\delta_{h,m}$ below $1/2$ and, when $m\ge2$, below $1/[2(3(m-1)+2)]$. Since $B\le H\le\delta_{h,m}T$, one block has length at least $T/B\ge1/\delta_{h,m}$; hence it contains the fixed window of $w=3(m-1)+2$ edges. For $m=1$ no window is needed. This is the only long-block requirement.

For a positive path coordinate of a normalized endpoint column, its logarithm is one half of a sum of at most $T$ logarithms of matrix entries minus one half of the logarithm of the corresponding endpoint-power normalizer. The same formula differentiates the normalizer, which is a positive sum. Thus, in every fixed physical chart and uniformly in the endpoint tuple,

$$
\left|\partial_t^j u_z(M(t))_x\right|
 \le C_j(T+1)^j u_z(M(t))_x,
\qquad 0\le j\le m-1.
\tag{71.5}
$$

The product rule and positivity give, for independent chart variables,

$$
\left|\partial_t^j\partial_s^kR_z(M(t),N(s))\right|
 \le C_{j,k}(T+1)^{j+k}R_z(M(t),N(s)),
\qquad 0\le j,k\le m-1.
\tag{71.6}
$$

The two Perron estimates used below have the following signs. If $G=\sqrt{M\circ N}$, then

$$
R_z(M,N)\le D^B\rho(G)^T
       =D^B\exp[-e(M,N)T/2],
\qquad D=\frac{3b}{a^2}.
\tag{71.7}
$$

For two matrices in the same physical circle, the positive-matrix contraction from §69 gives

$$
R_z(M,N)\le (3/a)^B
 \exp\!\left[-c\|M-N\|_F^2(T-B)/2\right],
\qquad c=\frac{a}{8b}.
\tag{71.8}
$$

Thus a larger Perron exponent makes an overlap smaller; no estimate with the opposite sign is used.

We next give the gap-free cluster frame. The three-edge bridge column $\Phi_{kj}(M)$ and the injective differential in §68 imply that, at every physical angle, some ratio of two positive bridge coordinates has nonzero derivative. The compact physical circles therefore admit finitely many inner chart intervals on which a selected ratio

$$
g(t)=\frac{\text{amplitude of }w_1}{\text{amplitude of }w_0}
\tag{71.9}
$$

is a smooth coordinate, with its inverse derivatives through order $m-1$ uniformly bounded. The ratio is unchanged when the bridge column is normalized. At $h=1$ the two labels are first identified; at $h<1$ the two orientation circles have a fixed positive separation, and the constants and $\delta_{h,m}$ are chosen below that separation.

Consider a cluster of $r+1$ distinct support points in one such chart, with $0\le r\le m-1$, and write $x_i=g(t_i)$. In the long window choose two three-edge paths $w_0,w_1$ and, for $j=0,\ldots,r$, choose the word with the first $j$ bridges equal to $w_1$ and the remaining bridges equal to $w_0$, with both connectors and all exterior records fixed compatibly. These $r+1$ coordinate sets are disjoint. Let $b_j$ be the unit vector obtained by copying the normalized reference restriction at an anchor $t_0$ from the $j=0$ set to the $j$-th set. Then $(b_j)_{j=0}^r$ is orthonormal and

$$
\langle b_j,u_z(M(t))\rangle=S_z(t)g(t)^j,
\qquad 0<S_z(t)\le1.
\tag{71.10}
$$

The lower bound on $S_z$ is uniform in all endpoint sectors. To see this, put $A=(M(t)+M(t_0))/2$ and $d=\|M(t)-M(t_0)\|_F$. For every entry,

$$
\frac{\sqrt{M_{ij}(t)M_{ij}(t_0)}}{A_{ij}}
 =\sqrt{1-\left(\frac{M_{ij}(t)-M_{ij}(t_0)}{2A_{ij}}\right)^2}
 \ge e^{-C d^2},
\tag{71.11}
$$

because all entries lie in the compact interval $[a/3,b/3]$. Hence $G^\ell\ge e^{-C\ell d^2}A^\ell$ entrywise, and every positive power of $A$ has entries at least $a/3$. Sum one compatible exterior connector pair in the selected block and use one positive endpoint-power contribution in every other block. Empty exterior pieces are handled by their matching endpoint. The factors $3^{-B}$ cancel against the endpoint normalizers in the normalized columns. The fixed window contributes only a constant depending on $m$, and the remaining factors give

$$
S_z(t)\ge \exp[-C_{h,m}(B+Td^2)] .
\tag{71.12}
$$

The same positive-sum argument and (71.5) give

$$
|\partial_x^kS_z(x)|\le C_{h,m}(T+1)^k,
\qquad 0\le k\le m-1,
\tag{71.13}
$$

after changing from $t$ to the $g$-coordinate.

For distinct nodes define the divided-difference columns

$$
v_k=[x_0,\ldots,x_k]u_z,
\qquad 0\le k\le r,
\tag{71.14}
$$

where the divided difference is taken in the coordinate $x=g(t)$. Projecting to the $b_j$'s and using the Newton product rule gives

$$
\begin{aligned}
\langle b_j,v_k\rangle
 &= [x_0,\ldots,x_k](S_z(x)x^j)\\
 &=\sum_{\ell=0}^k [x_0,\ldots,x_\ell](x^j)\,[x_\ell,\ldots,x_k]S_z .
\end{aligned}
\tag{71.15}
$$

Let $G_{j\ell}=[x_0,\ldots,x_\ell](x^j)$ and $U_{\ell k}=[x_\ell,\ldots,x_k]S_z$. Then the projected matrix is $GU$. The matrix $G$ is lower triangular with diagonal one. Its entries and the entries of its inverse are bounded by a constant depending only on $m$: divided differences of $x^j$ are complete homogeneous polynomials, so this bound does not contain a reciprocal node gap. The matrix $U$ is upper triangular with diagonal $S_z(x_k)$. By (71.12) its diagonal inverse is at most $\exp[C_{h,m}(B+Td^2)]$, while (71.13) bounds all its off-diagonal entries by $C_{h,m}(T+1)^m$. Writing $U=D_0(I+N)$ with $D_0=\operatorname{diag}(S_z(x_0),\ldots,S_z(x_r))$ and $N$ strictly upper triangular, the finite identity

$$
U^{-1}=(I-N+N^2-\cdots+(-N)^r)D_0^{-1}
\tag{71.16}
$$

gives

$$
\sigma_{\min}([v_0,\ldots,v_r])
 \ge \exp[-C_{h,m}(B+\log(T+1)+Td^2)] .
\tag{71.17}
$$

The physical matrix has at least this smallest singular value because orthogonal projection is a contraction. This proves the finite cluster estimate without a minimum separation between the $x_i$'s. For $r=0$ it is simply the unit-column estimate.

It remains to join the clusters. Set $\varepsilon=\sqrt{H/T}$ and $R_j=K^j\varepsilon$ for $0\le j\le m$, where $K>1$ will be fixed. In each physical class form the graph on its actual support with an edge when the Frobenius distance is at most $R_j$. There are at most $m-1$ mergers as $j$ increases, so some adjacent pair $j,j+1$ has the same partition. Every cluster at scale $j$ has diameter at most $(m-1)R_j$, and distinct clusters are more than $R_{j+1}$ apart. Select the stable index independently in the null and alternative classes. The associated angular carriers remain within $(m-1)R_j$ of their support points, hence are separated by at least $R_{j+1}/2$ when $K>4m$. The choice of $\delta_{h,m}$ makes all these carriers lie in the selected charts.

For each cluster use the orthonormal frame obtained from (71.14). Its synthesis normalization costs at most

$$
\exp[C_{h,m}(H+TR_j^2)] .
\tag{71.18}
$$

Between two different clusters in one class, apply (71.6) to the divided differences and then (71.8) on their carriers. Since $T-B\ge T/2$ under (71.1), the raw off-diagonal block is bounded by

$$
\exp\!\left[C_{h,m}H-c' T R_{j+1}^2\right]
\tag{71.19}
$$

for a $c'=c'(h,m)>0$. Choose $K$ so large that the negative term in (71.19) dominates the two costs in (71.18), and then choose $\delta_{h,m}$ small enough for the preceding chart and long-block requirements. The block row sums are at most $1/2$. Consequently the full within-class Gram matrix $H_{i,z}$ satisfies

$$
H_{i,z}\ge I/2,
\qquad \|H_{i,z}^{-1/2}\|\le\sqrt2 .
\tag{71.20}
$$

For a null carrier and an alternative carrier, (71.7), (71.6), and the same normalization estimate, now with $TR_j^2\le K^{2m}H$, give every cross-cluster entry the bound

$$
\exp[-ET/2+C_{h,m}H].
\tag{71.21}
$$

There are at most $m^2$ entries per sector and $9^B$ endpoint sectors. Write the full orthonormal synthesis matrices as $U_{i,z}$ after applying the within-class inverse square roots. Their ranges are the physical mixture supports, so $\operatorname{Tr}(\Pi_{0,z}\Pi_{1,z})=\|U_{0,z}^*U_{1,z}\|_{\rm HS}^2$. Equations (71.20)–(71.21) therefore imply

$$
\sum_z\operatorname{Tr}(\Pi_{0,z}\Pi_{1,z})
 \le \exp[-ET+C_{h,m}H].
\tag{71.22}
$$

The positive eigenvectors of the original mixtures lie in these actual support spans. Since

$$
\frac{\lambda\mu}{(\lambda+\mu+q)^2}\le\frac14,
\tag{71.23}
$$

with the original endpoint masses and atom weights retained, (71.22) gives (71.2). The null effect $\Pi_0=\bigoplus_z\Pi_{0,z}$ has zero null error. An alternative state in sector $z$ is a positive rank-one operator supported in $\Pi_{1,z}$ and bounded by that projection, so its error is bounded by (71.22), proving (71.3). Finally, $\log(T+1)\le H$ and (71.1) imply (71.4) when $B=o(T)$. $\square$

## 72. Migrating minimizing frames and the attainable floor exponent

**Theorem 72.1 (The floor exponent for migrating supports).** Let the two finite supports now depend on $T$, still with at most $m$ points each, and assume $H_T=B_T+\log(T+1)=o(T)$. Write

$$
e_T=\min\{e(M,N):M\in\operatorname{supp}\pi_{0,T},\ N\in\operatorname{supp}\pi_{1,T}\}.
\tag{72.1}
$$

Choose an attaining pair $(M_T^*,N_T^*)$ and put

$$
\alpha_T=\pi_{0,T}(\{M_T^*\}),qquad
\beta_T=\pi_{1,T}(\{N_T^*\}).
\tag{72.2}
$$

The cluster carriers selected in the proof of §71 have a minimum cross-pair exponent $E_{{\rm car},T}$. The Perron root is simple and positive throughout the compact entry band. Its logarithm composed with the entrywise geometric mean is smooth with uniformly bounded first derivatives on a neighborhood of the band. The carrier diameter estimate therefore gives

$$
E_{{\rm car},T}=e_T+O_{h,m}\!\left(\sqrt{H_T/T}\right).
\tag{72.3}
$$

If

$$
-\log(\alpha_T\beta_T)=o(T),
\tag{72.4}
$$

then, for each fixed $s\ge0$,

$$
\log F_{\mathcal S_T}(e^{-sT})=-(e_T+2s)T+o(T).
\tag{72.5}
$$

If $e_T\to e_\infty$, this reads $\log F_{\mathcal S_T}(e^{-sT})=-(e_\infty+2s)T+o(T)$. The hypothesis (72.4) concerns the actual minimizing atoms; it can be replaced by the weaker condition that the total masses of clusters containing a minimizing pair have product $\exp[-o(T)]$.

**Proof.** Apply §71 with the carrier minimum in place of the global minimum. From (72.3), its upper bound at $q=e^{-sT}$ is

$$
\log F_{\mathcal S_T}(e^{-sT})
 \le -(e_T+2s)T+O_{h,m}(\sqrt{H_TT}+H_T).
\tag{72.6}
$$

For the reverse inequality use the unnormalized physical vectors at the actual pair $(M_T^*,N_T^*)$. The Perron lower estimate from §70 is

$$
\sum_z|\langle v_{M_T^*,z},v_{N_T^*,z}\rangle|^2
 \ge \kappa^B e^{-e_TT},
\qquad \kappa=\frac{a^4}{9b^2}.
\tag{72.7}
$$

This is the original stationary overlap, including one factor $1/3$ per true block; no normalized support column occurs in (72.7). Since all positive eigenvalues of the trace-one mixtures are at most one, for $0<q\le1$,

$$
F_{\mathcal S_T}(q)\ge\frac{q^2}{9}\operatorname{Tr}(A_T\mathsf B_T).
\tag{72.8}
$$

Independence of the priors and restriction to the two atoms in (72.2) give

$$
\operatorname{Tr}(A_T\mathsf B_T)
 \ge \alpha_T\beta_T\,\kappa^B e^{-e_TT}.
\tag{72.9}
$$

Equations (72.4), (72.8), and (72.9) yield the reverse of (72.6) up to $o(T)$. Because $H_T=o(T)$, also $\sqrt{H_TT}=o(T)$, proving (72.5). The cluster-mass variant follows by integrating (72.7) over the two minimizing clusters; the carrier diameter makes their pair exponent $e_T+o(1)$. $\square$

## 73. Specified-support minimax without a mass restriction and exact scope

For the specified finite supports define the classwise minimax error on the original supplied states by

$$
R_{\rm supp}^*(\mathcal S_T)=\inf_{0\le P\le I}\max\!\left\{
\sup_{M\in\operatorname{supp}\pi_{0,T}}\operatorname{Tr}\bigl(\rho_{M,\mathcal S_T}(I-P)\bigr),
\sup_{N\in\operatorname{supp}\pi_{1,T}}\operatorname{Tr}\bigl(\rho_{N,\mathcal S_T}P\bigr)
\right\}.
\tag{73.1}
$$

**Theorem 73.1 (The specified-support minimax exponent).** Under the finite-support and $H_T=o(T)$ hypotheses of §72, without (72.4) and without any lower bound on the positive prior weights,

$$
\log R_{\rm supp}^*(\mathcal S_T)=-e_TT+o(T).
\tag{73.2}
$$

**Proof.** The support projection from §71 is a single physical binary effect. Its null error is zero and its alternative error is at most $\exp[-E_{{\rm car},T}T+O_{h,m}(H_T)]$. Equation (72.3) gives

$$
R_{\rm supp}^*(\mathcal S_T)\le\exp[-e_TT+o(T)].
\tag{73.3}
$$

For the lower bound, retain only the two actual states at the minimizing pair $(M_T^*,N_T^*)$. For their rank-one sector mixtures, the original overlap estimate (72.7) and the inequality $K\ge\frac12\operatorname{Tr}(\rho_{M_T^*,\mathcal S_T}\rho_{N_T^*,\mathcal S_T})$ give an equal-prior Bayes error at least

$$
\frac14\kappa^B e^{-e_TT}.
\tag{73.4}
$$

The maximum conditional error of any test on the full specified supports is at least its equal-prior error on these two states. Hence (73.4) implies the reverse inequality in (73.2). The argument uses the supports as sets and therefore does not see their prior masses. $\square$

The finite-time constants in §71 depend only on $h$ and the fixed bound $m$. The scale condition is explicit: it is exactly $B+\log(T+1)\le\delta_{h,m}T$, and the long block needed for the $r$-th divided difference follows from this condition rather than from an unlisted regularity assumption. The Perron estimates are (71.7) and (71.8), with negative exponents; the Newton factor has diagonal $1$ in $G$ and $S_z(x_k)>0$ in $U$, so its inverse contributes a positive conditioning cost, as in (71.16), never an improved exponent.

These sections concern finite supports of uniformly bounded cardinality. They do not assert a theorem for general Borel supports, for growing support cardinality, or for several unrelated carriers whose gaps are only of order $T^{-1/2}$ without the scale selection above. All states and all tests remain on the original segmented physical path space; normalized columns and carrier arcs are proof devices only.

The continuation is pinned to Theory commit `40c1cf250875dcfee55af10d6f5efa6c0ee02cfd`, reusing the exact physical definitions and §§68–70 of `STATIONARY_EDGE_MPS_SEGMENTED_MEASUREMENTS_CONTINUATION_I.md`, together with base §§13, 14, 45, 64, and 67. The Newton identity (71.15) is the ordinary product rule for divided differences and remains valid for every ordering of distinct nodes; repeated-node limits are not needed because the support points are deduplicated, while the bounds are uniform as gaps tend to zero.

## 追加锚（本行以下为增补区）

## 74. A finite-time bound with constants uniform in support cardinality

**Theorem 74.1 (The growing-support bound).** Retain the physical preparations, independent priors, true stationary blocks, and original operators of (68.1)–(68.3). Fix $h\in(0,1]$. There are constants $A_h>1$, $C_h<\infty$, and $\delta_h>0$, independent of the integer $m\ge1$, with the following property. Suppose each prior has at most $m$ distinct physical atoms of positive weight, and put

$$
H_m=B+m\log(T+1),\qquad L_m=A_h^mH_m.
$$

The **growing-support scale condition** is

$$
\boxed{\quad A_h^m\bigl(B+m\log(T+1)\bigr)\le\delta_hT.\quad}
\tag{74.1}
$$

Under (74.1), there are physical carrier unions $\mathcal C_0,\mathcal C_1$ containing the respective supports such that, with

$$
e_T=\min_{M\in\operatorname{supp}\pi_0,\,N\in\operatorname{supp}\pi_1}e(M,N),
\qquad E_{\rm car}=\min_{\mathcal C_0\times\mathcal C_1}e(M,N),
$$

$$
E\le E_{\rm car}\le e_T,\qquad
0\le e_T-E_{\rm car}\le C_h\sqrt{L_m/T}.
\tag{74.2}
$$

For the actual sector range projections, define

$$
\mathcal P_{T,m}=\exp[-E_{\rm car}T+C_hL_m].
$$

Then

$$
\sum_z\operatorname{Tr}(\Pi_{0,z}\Pi_{1,z})\le\mathcal P_{T,m},\qquad
F_{\mathcal S}(q)\le\frac{q^2}{4}\mathcal P_{T,m}\quad(q>0),\qquad
K_{\mathcal S}\le\mathcal P_{T,m}.
\tag{74.3}
$$

The single real collective effect $\Pi_0=\bigoplus_z\Pi_{0,z}$, taken to be zero on unused physical words, has zero error on every supported null state and error at most $\min(1,\mathcal P_{T,m})$ on every supported alternative state. Every upper bound remains valid with $E$ in place of $E_{\rm car}$. There is no restriction on the positive atom weights or on within-support gaps.

**Proof.** Throughout the proof, constants denoted by $c_h,C_h$ depend only on $h$, and not on $m$, the supply, endpoints, nodes, or weights. Final constants are fixed after their finitely many required enlargements or decreases.

The physical circles in (68.12) are embedded analytic circles. At $h=1$ identify the two alternative orientation labels before forming supports. At $h<1$ different orientation components in a given class have a positive physical separation. The injective differential of the normalized three-edge $0\to0$ bridge column, proved in §68, implies that at every angle some ratio of two positive, unnormalized bridge amplitudes has nonzero derivative. Consequently there is a finite atlas of inner intervals, contained compactly in larger intervals, with coordinate

$$
x=g(t)=\frac{\operatorname{amp}_M(w_1)}{\operatorname{amp}_M(w_0)},
\qquad |x|\le X_h,
\tag{74.4}
$$

where $w_0,w_1$ are distinct three-edge $0\to0$ paths. The analytic inverse function theorem gives an analytic inverse $t=t(x)$. On a common complex neighborhood of the inner intervals, all nine functions $\log M_{ij}(x)$ have holomorphic extensions and satisfy

$$
|\log M_{ij}(\zeta)-\log M_{ij}(x)|\le C_h|\zeta-x|.
\tag{74.5}
$$

Indeed, first choose each inverse on a larger interval where $g'$ stays nonzero, then shrink its complex neighborhood; compactness of the inner intervals and finiteness of the atlas give uniform neighborhoods and bounds. Thus no bound on a derivative of increasing order is being assumed.

Here is an all-order estimate on the actual normalized path columns. In sector $z$, write $p_\omega(x)$ for the product of the $T$ transition entries on a legal path tuple and

$$
W_z(x)=\sum_\omega p_\omega(x)
=\prod_b(M(x)^{\ell_b})_{i_bj_b},\qquad
u_{z,\omega}(x)=\sqrt{p_\omega(x)/W_z(x)}.
$$

On $|\zeta-x|\le c_h/(T+1)$, (74.5) makes every $p_\omega(\zeta)/p_\omega(x)$ uniformly close to one. Positivity at real $x$ gives the same relative bound for $W_z(\zeta)/W_z(x)$. Choosing $c_h$ smaller makes the analytic square-root branches agree with the positive real columns and gives

$$
\left|\frac{u_{z,\omega}(\zeta)}{u_{z,\omega}(x)}-1\right|\le\frac14.
\tag{74.6}
$$

Illegal coordinates vanish identically. If $S(x)$ is any fixed nonzero positive linear combination of the legal coordinates, (74.6) also gives $|S(\zeta)/S(x)-1|\le1/4$. Hence $1/S$ is analytic there and bounded by $2/S(x)$. For two independent chart variables complexify the overlap bilinearly as $\sum_\omega u_{z,\omega}(\zeta)u_{z,\omega}(\eta)$; on real variables this is $R_z$. Cauchy's inequalities therefore give, for every $k,l\ge0$, with $Q_T=C_h(T+1)\ge1$,

$$
\frac{|\partial_x^ku_{z,\omega}(x)|}{k!}\le2Q_T^ku_{z,\omega}(x),\qquad
\frac{|\partial_x^k\partial_y^lR_z(x,y)|}{k!l!}\le4Q_T^{k+l}R_z(x,y).
\tag{74.7}
$$

The same argument gives $|(1/S)^{(k)}(x)|/k!\le2Q_T^k/S(x)$. The integral formula for divided differences, whose simplex has volume $1/k!$, now yields

$$
\begin{aligned}
|[x_0,\ldots,x_k](1/S)|&\le2Q_T^k\sup_I S^{-1},\\
|[x_0,\ldots,x_k]_x[y_0,\ldots,y_l]_yR_z|
&\le4Q_T^{k+l}\sup_{I\times J}R_z.
\end{aligned}
\tag{74.8}
$$

Here $I,J$ are the real coordinate intervals spanned by the corresponding nodes. These are mixed derivatives and divided differences of the actual independently varying path columns, including their endpoint normalizers.

We next establish a cluster estimate. Suppose $r+1\le m$ atoms lie on a short carrier arc of physical diameter $d$ in one inner chart. For $r\ge1$ use a window of $3r+2$ edges in one actual block: a connector into $0$, $r$ consecutive three-edge $0\to0$ bridges, and a connector out of $0$. For $j=0,\ldots,r$, prescribe $w_1$ on the first $j$ bridges and $w_0$ on the others. Leave all exterior records represented. These path sets are disjoint and canonically identified by replacing their prescribed bridges. Copy the normalized restriction of a reference column on the $j=0$ set to obtain orthonormal, nonnegative probes $b_0,\ldots,b_r$. Exactly,

$$
\langle b_j,u_z(x)\rangle=S_z(x)x^j,\qquad 0<S_z(x)\le1.
\tag{74.9}
$$

Uniformly on the carrier,

$$
S_z(x)\ge\exp[-C_h(B+r+Td^2)].
\tag{74.10}
$$

To check the stationary and length details, let $M_*$ be the reference matrix and $\overline M=(M+M_*)/2$. Entrywise,
$\sqrt{M_{ij}M_{*,ij}}\ge e^{-C_h\|M-M_*\|_F^2}\overline M_{ij}$, by the identity in (71.11). The normalizing factors $W_z\le1$ and the reference restriction norm are at most one; thus $S_z$ is at least the restricted sum of products of these geometric-mean entries. If the selected block has $p$ edges before the window and $q$ after it, its contribution for $\overline M$ is exactly

$$
(\overline M^{q+1})_{i0}
\left(\prod_{e\in w_0}\overline M_e\right)^r
(\overline M^{p+1})_{0j}\ge(a/3)^{3r+2}.
$$

Each unchanged block contributes at least $a/3$. This proves (74.10), since every positive power of $\overline M$ has all entries at least $a/3$. The formula includes $p=0$ or $q=0$ and represents all exterior records. The physical stationary factors $3^{-B}$ cancel only in the normalized columns used in this estimate.

Let $V=[v_0,\ldots,v_r]$ with $v_k=[x_0,\ldots,x_k]u_z$. These columns span the original cluster columns. Their probe matrix is $G_vU_S$, where

$$
(G_v)_{j\ell}=[x_0,\ldots,x_\ell]x^j,\qquad
(U_f)_{ij}=\begin{cases}[x_i,\ldots,x_j]f,&i\le j,\\0,&i>j.\end{cases}
$$

The Newton product rule gives the exact reciprocity

$$
U_fU_g=U_{fg},\qquad U_S^{-1}=U_{1/S}.
\tag{74.11}
$$

The lower triangular $G_v$ has diagonal one; row $j$ of $G_v^{-1}$ consists of the monomial coefficients of $\prod_{i<j}(x-x_i)$, with row sum at most $(1+X_h)^j$. By (74.8) and (74.10),

$$
\|(G_vU_S)^{-1}\|
\le2(r+1)^2(1+X_h)^rQ_T^r
\exp[C_h(B+r+Td^2)]
\le\exp[C_h(H_m+Td^2)].
\tag{74.12}
$$

Projection to the probes is a contraction, so this proves

$$
\sigma_{\min}(V)\ge e^{-C_h(H_m+Td^2)},\qquad
\|(V^*V)^{-1/2}\|\le e^{C_h(H_m+Td^2)}.
\tag{74.13}
$$

For a singleton use its unit column directly. In particular, the inverse contributes a positive conditioning cost, with no factor $m$ multiplying $Td^2$.

It remains to choose and join the clusters uniformly. Set $\varepsilon=\sqrt{H_m/T}$. In each class start with singleton clusters and merge any two clusters $A,B$ satisfying

$$
\operatorname{dist}(A,B)\le K_h\bigl(\max(d_A,d_B)+\varepsilon\bigr),
\tag{74.14}
$$

where $d_A,d_B$ are their physical support diameters. Put $Q_h=K_h+2$. A merge satisfies
$d_{A\cup B}\le Q_h\max(d_A,d_B)+K_h\varepsilon$, and consequently
$d_{A\cup B}+\varepsilon\le Q_h(\max(d_A,d_B)+\varepsilon)$. There are at most $m-1$ merges in a class. Thus every intermediate cluster satisfies

$$
d_A+\varepsilon\le Q_h^{m-1}\varepsilon.
\tag{74.15}
$$

Choose $K_h$ below as a fixed constant, then $A_h\ge\max(2,Q_h^2)$ and $\delta_h$ sufficiently small. Condition (74.1) makes every merger threshold smaller than the separation of different orientation components, and puts every cluster and its shortest containing arc in one inner chart. On these short circular arcs the carrier diameter equals the support diameter: the largest angular gap between points on the containing interval is attained at its support endpoints, and chord length is increasing on an arc shorter than a semicircle. Every carrier point is therefore within $d_A$ of a support point. At termination, distinct cluster carriers satisfy

$$
\operatorname{dist}(\mathcal C_A,\mathcal C_B)
> (K_h-2)\bigl(\max(d_A,d_B)+\varepsilon\bigr).
\tag{74.16}
$$

The required long block follows from the same condition. Take $\delta_h\le1/3$. Then $T/B\ge A_h^m/\delta_h\ge3m$, so an actual block has at least $3(m-1)+2$ edges. Also $B\le T/2$. No artificial subdivision of a true block is used.

The two overlap bounds needed to join the frames are

$$
R_z(M,N)\le D^B e^{-e(M,N)T/2},\qquad
R_z(M,N)\le(3/a)^B e^{-c\|M-N\|_F^2(T-B)/2},
\quad c=\frac a{8b}.
\tag{74.17}
$$

The first is the Perron estimate (71.7), with its negative exponent. The second follows from the two-step substochastic deficit calculation in §69 for any two matrices in the entry band; it applies also to opposite orientations.

Use (74.8) on two cluster carriers and normalize their divided-difference frames using (74.13). Their same-class off-diagonal Gram block has norm at most

$$
\exp\!\left[C_hH_m+C_hT(d_A^2+d_B^2)
-c_hT\operatorname{dist}(\mathcal C_A,\mathcal C_B)^2\right].
\tag{74.18}
$$

All dimensions and factors $Q_T^{2m}$ cost only $C_hm\log(T+1)$. The constants in (74.18) were fixed before choosing $K_h$. By (74.16) and $T\varepsilon^2=H_m$, a sufficiently large fixed $K_h$ makes (74.18) at most $e^{-3H_m}$. Block row sums are at most $m e^{-3H_m}<1/2$, since $H_m\ge m\log2$. Hence the concatenated orthonormal cluster frames $X_{i,z}$ have Grams $J_{i,z}\ge I/2$.

Across classes, the first bound in (74.17), (74.8), (74.13), and (74.15) give every cross-frame entry an upper bound
$\exp[-E_{\rm car}T/2+C_hA_h^mH_m]$. The full orthonormal frames are $O_{i,z}=X_{i,z}J_{i,z}^{-1/2}$, with $\|J_{i,z}^{-1/2}\|\le\sqrt2$. Their ranges are the actual physical mixture ranges, so

$$
\operatorname{Tr}(\Pi_{0,z}\Pi_{1,z})
=\|O_{0,z}^*O_{1,z}\|_{\rm HS}^2.
$$

There are at most $m^2$ cross entries and exactly $9^B$ endpoint tuples. Squaring and summing, and fixing a larger $C_h$, proves the first assertion of (74.3).

For clarity, the floor being bounded is still exactly

$$
F_{\mathcal S}(q)=\sum_{z,i,j}
\frac{q^2\lambda_{z,i}\mu_{z,j}|\langle a_{z,i},b_{z,j}\rangle|^2}
{(\lambda_{z,i}+\mu_{z,j}+q)^2},
\tag{74.19}
$$

with the actual mixture eigenvectors, stationary endpoint masses, positive atom weights, and one common $q$. The inequality $\lambda\mu/(\lambda+\mu+q)^2\le1/4$ proves its upper bound for every $q>0$. The null support effect has zero null error, and
$|v_{N,z}\rangle\langle v_{N,z}|\le\Pi_{1,z}$ for every supported alternative. Its error and $K_{\mathcal S}\le\operatorname{Tr}(\mathsf B\Pi_0)$ are therefore bounded by the same projection overlap. All matrices and projections are real.

Finally, (74.15) bounds the distance from every carrier point to its support by $Q_h^{m-1}\sqrt{H_m/T}\le\sqrt{L_m/T}$. The positive Perron root is simple, and $e(M,N)$ has uniformly bounded first derivatives on the compact positive entry band. Comparing a minimizing carrier pair with nearby actual support points gives (74.2). This completes the proof. $\square$

## 75. Logarithmically growing supports under power-sublinear block counts

**Corollary 75.1 (A uniform logarithmic-cardinality regime).** Fix $h\in(0,1]$, $0<\epsilon\le1$, and $C_0<\infty$. Choose any

$$
0<c_0\le\frac{\epsilon}{4\log A_h}.
$$

Uniformly over all supplies and priors with

$$
B_T\le C_0T^{1-\epsilon},\qquad
1\le m_T\le c_0\log(T+1),
\tag{75.1}
$$

condition (74.1) holds for all sufficiently large $T$, and

$$
\begin{aligned}
A_h^{m_T}&\le(T+1)^{\epsilon/4},\\
L_T:=A_h^{m_T}\bigl(B_T+m_T\log(T+1)\bigr)
&=O_{h,\epsilon,C_0}(T^{1-\epsilon/2})=o(T).
\end{aligned}
\tag{75.2}
$$

Consequently, for every $q>0$,

$$
F_{\mathcal S_T}(q)
\le\frac{q^2}{4}\exp[-ET+O_{h,\epsilon,C_0}(T^{1-\epsilon/2})],
\tag{75.3}
$$

with the same overlap correction for the real collective support test and for $K_{\mathcal S_T}$. The carrier refinement gives

$$
E_{{\rm car},T}=e_T+O_{h,\epsilon,C_0}(T^{-\epsilon/4}).
\tag{75.4}
$$

In particular, $m_T=\lfloor c_0\log(T+1)\rfloor$ is allowed and satisfies $m_T\sim c_0\log T$. The factor $A_h^{m_T}$ has the displayed polynomial growth; the full overlap correction $\exp(C_hL_T)$ is subexponential.

**Proof.** The first line of (75.2) follows by exponentiation. The second is bounded by a fixed constant times

$$
T^{1-3\epsilon/4}+T^{\epsilon/4}\log^2(T+1)
=O_\epsilon(T^{1-\epsilon/2}).
$$

Both terms obey this bound for $0<\epsilon\le1$. Thus $L_T/T\to0$ uniformly in (75.1), proving eventual (74.1). Apply (74.2)–(74.3). $\square$

## 76. Matching migrating exponents and the weight-independent minimax scope

**Theorem 76.1 (Exact rates for growing finite supports).** Fix $h\in(0,1]$. Let the supports and positive weights vary with $T$, with at most $m_T$ atoms in either class, and suppose

$$
L_T=A_h^{m_T}\bigl(B_T+m_T\log(T+1)\bigr)=o(T).
\tag{76.1}
$$

Define $e_T$ as in Theorem 74.1 and choose an actual attaining pair $(M_T^*,N_T^*)$. If its masses satisfy

$$
\alpha_T=\pi_{0,T}(\{M_T^*\}),\qquad
\beta_T=\pi_{1,T}(\{N_T^*\}),\qquad
-\log(\alpha_T\beta_T)=o(T),
\tag{76.2}
$$

then, for every fixed $s\ge0$,

$$
\begin{aligned}
\log F_{\mathcal S_T}(e^{-sT})&=-(e_T+2s)T+o(T),\\
\log K_{\mathcal S_T}&=-e_TT+o(T),\\
\log R_{\rm Bayes}^*(\pi_{0,T},\pi_{1,T};\mathcal S_T)&=-e_TT+o(T).
\end{aligned}
\tag{76.3}
$$

The remainder for $\log(F_{\mathcal S_T}(q)/q^2)$ is uniform over $0<q\le1$. Condition (76.2) may instead be imposed on the product of the total masses of the two greedy clusters containing an attaining pair. Without either mass condition, the specified-support minimax risk of (73.1) still satisfies

$$
\log R_{\rm supp}^*(\mathcal S_T)=-e_TT+o(T).
\tag{76.4}
$$

All conclusions apply, in particular, to (75.1), including $m_T\sim c_0\log T$. If $e_T\to e_\infty$, it may be replaced by $e_\infty$ in these logarithmic identities.

**Proof.** Condition (76.1) implies (74.1) eventually, $B_T=o(T)$, and shrinking carrier diameters. Equations (74.2)–(74.3) give

$$
\mathcal P_{T,m_T}
\le\exp[-e_TT+C_h\{L_T+\sqrt{TL_T}\}]
=\exp[-e_TT+o(T)].
\tag{76.5}
$$

For the reverse estimates, use the unnormalized physical vectors. The Perron lower bound (70.5), for the actual true lengths, is

$$
\sum_z|\langle v_{M,z},v_{N,z}\rangle|^2
=\prod_b\frac19\sum_{i,j}(G(M,N)^{\ell_b})_{ij}^2
\ge\kappa^{B_T}e^{-e(M,N)T},\qquad
\kappa=\frac{a^4}{9b^2}.
\tag{76.6}
$$

It retains one original stationary factor $1/3$ per block in each vector. Independence of the original priors and (76.2) yield

$$
\operatorname{Tr}(A_T\mathsf B_T)
\ge\alpha_T\beta_T\kappa^{B_T}e^{-e_TT}
=\exp[-e_TT-o(T)].
\tag{76.7}
$$

Since the original mixtures have trace one, all their positive eigenvalues are at most one. Thus, uniformly for $0<q\le1$,

$$
F_{\mathcal S_T}(q)\ge\frac{q^2}{9}\operatorname{Tr}(A_T\mathsf B_T),\qquad
K_{\mathcal S_T}\ge\frac12\operatorname{Tr}(A_T\mathsf B_T).
\tag{76.8}
$$

The any-effect inequality (70.10) and the actual support test give

$$
\frac12K_{\mathcal S_T}\le R_{\rm Bayes}^*
\le\frac12\mathcal P_{T,m_T}.
\tag{76.9}
$$

Combining (76.5)–(76.9) proves (76.3), including the uniform statement in $q$.

For the cluster-mass variant, all actual pairs in the two clusters containing $(M_T^*,N_T^*)$ have exponent $e_T+O_h(\sqrt{L_T/T})$, by their diameter bound and the Lipschitz estimate used in (74.2). Integrate (76.6) over that product of clusters. Their total mass product $\exp[-o(T)]$ gives the same (76.7). Individual constituent atom masses need not satisfy (76.2).

Finally, the support test proves the upper bound in (76.4) without any weight assumption. For its lower bound retain just the two actual states at $(M_T^*,N_T^*)$, now with Dirac within-class priors and equal hypothesis probabilities. Equations (76.6), (76.8), and the lower half of (76.9) give their Bayes error at least

$$
\frac14\kappa^{B_T}e^{-e_TT}.
\tag{76.10}
$$

The maximum conditional error of any effect on the full specified supports is at least its equal-prior error on this pair. Taking the infimum proves (76.4). This argument uses the supports as sets and is independent of their original masses. The matching floor, energy, and original-prior Bayes conclusions retain the mass hypothesis stated above; no conclusion for arbitrary Borel supports is asserted. $\square$

## 77. Larger supports in separated shrinking carriers

**Theorem 77.1 (Growth in separated carriers).** Suppose each class has at most $m$ distinct atoms and has a partition into clusters with shortest carrier arcs in the inner charts of §74. Write $d$ for the largest physical diameter of these arcs and $\gamma$ for the smallest distance between distinct carriers in the same class. If neither class has two carriers, the separation condition below is vacuous. Assume that a true block has length at least $3(m-1)+2$ and, for a sufficiently large $K_h$, that
$$
(T-B)\gamma^2\ge K_h(H_m+Td^2).
$$
The actual range projections, common floor, energy and support test satisfy (74.3) with
$$
\mathcal P_{T,m}=\exp[-E_{\rm car}T+C_h(H_m+Td^2)].
$$
The constants depend only on the fixed contrast. In particular, for finitely many shrinking carriers tending to distinct limiting centers in each class, $m=o(T/\log(T+1))$, $B=o(T)$, and one sufficiently long block, the conclusions of Theorem 76.1 hold with the same prior-mass hypotheses.

Proof. For each cluster the true window and (74.4)–(74.13) give its frame in the original sector. Between distinct same-class carriers, (74.8) and (74.17) give the normalized block estimate
$$
\exp[C_h(H_m+Td^2)-c_h(T-B)\gamma^2].
$$
The separation condition makes this at most $e^{-3H_m}$, so each full same-class Gram is bounded below by $I/2$. Across classes the first bound in (74.17) and the normalization factors give
$$
\sum_z\operatorname{Tr}(\Pi_{0,z}\Pi_{1,z})
\le\exp[-E_{\rm car}T+C_h(H_m+Td^2)].
$$
Apply (74.19) to the original eigenvalues and the same physical support effect to the supplied states. In the stated asymptotic regime the carrier diameters tend to zero, the within-class gaps are bounded below, and $H_m+Td^2=o(T)$. Consequently the finite separation condition holds eventually. Lipschitz dependence of the pair exponent gives $e_T-E_{\rm car}=O_h(d)$, and the Dirac or weighted lower estimates of §76 retain their exact mass scopes. A single true block of length $T$ meets the length condition, for example with $m=\lfloor T^\alpha\rfloor$ for any fixed $0<\alpha<1$. $\square$


## 追加锚（本行以下为增补区）

## 78. Trace-norm stability of the original spectral floor

**Lemma 78.1 (Sylvester resolvent stability).** Let $A,C,A',C'$ be positive trace-one operators on the same finite-dimensional Hilbert space, with $\|A-A'\|_1,\|C-C'\|_1\le\Delta$. For positive eigenpairs $(\lambda_i,a_i)$ of $A$ and $(\mu_j,b_j)$ of $C$, define
$$
F_{A,C}(q)=\sum_{i,j}\frac{q^2\lambda_i\mu_j|\langle a_i,b_j\rangle|^2}{(\lambda_i+\mu_j+q)^2},\qquad
K_{A,C}=\sum_{i,j}\frac{\lambda_i\mu_j|\langle a_i,b_j\rangle|^2}{\lambda_i+\mu_j}.
$$
Then, for every $q>0$,
$$
F_{A,C}(q)\le2F_{A',C'}(q)+16\Delta+16\Delta^2/q^2. \tag{78.1}
$$
**Proof.** On Hilbert–Schmidt space let $\mathcal L(X)=AX+XC$ and $c=A^{1/2}C^{1/2}$. The orthonormal matrix basis $|a_i\rangle\langle b_j|$ diagonalizes $\mathcal L$, and its coefficient in $c$ is $\sqrt{\lambda_i\mu_j}\langle a_i,b_j\rangle$. Including zero eigenvalues gives the exact identity
$$
F_{A,C}(q)=\|q(\mathcal L+qI)^{-1}c\|_2^2. \tag{78.2}
$$
For positive $H,J$, put $X=\sqrt H$, $Y=\sqrt J$, $D=X-Y$ and $S=\operatorname{sign}D$. Cyclicity gives $\operatorname{Tr}S(H-J)=\operatorname{Tr}|D|(X+Y)$. In an eigenbasis of $D$, positivity implies $\langle w,(X+Y)w\rangle\ge|\langle w,Dw\rangle|$. Hence $\|\sqrt H-\sqrt J\|_2^2\le\|H-J\|_1$ by trace-norm duality. Consequently $\|c-c'\|_2\le2\sqrt\Delta$, $\|c'\|_2\le1$ and $\|\mathcal L-\mathcal L'\|_{2\to2}\le2\Delta$. Positivity gives $\|(\mathcal L+qI)^{-1}\|\le q^{-1}$. The resolvent identity yields
$$
\|q(\mathcal L+qI)^{-1}c-q(\mathcal L'+qI)^{-1}c'\|_2\le2\sqrt\Delta+2\Delta/q.
$$
Apply $\|u+v\|^2\le2\|u\|^2+2\|v\|^2$ and $2(2\sqrt\Delta+2\Delta/q)^2\le16\Delta+16\Delta^2/q^2$. This proves (78.1), including singular operators. $\square$

Throughout §§79–82 fix $h\in(0,1]$ and the physical families
$$
M(W,\delta)=P+rQ+r(uv^{\mathsf T}+\delta vu^{\mathsf T}),\qquad
P=\mathbf1\mathbf1^{\mathsf T}/3,\quad Q=I-P,\quad r=1/75,\quad \delta\in\{0,h\},
$$
where $W=(u,v)$ ranges over the ordered orthonormal frames of $\mathbf1^\perp$. Both complete orientation circles are allowed. At $h=1$, first push the alternative prior to its single physical circle, merging the two labels before computing supports or masses. Physical angle coordinates are half-open and represent each circle once. Short arcs crossing a seam use real lifts. A finite Borel chart partition assigns overlaps and endpoints to the first chart. Closed carriers and their analytic neighborhoods serve as proof domains.

A true supply $\mathcal S=(\ell_1,\ldots,\ell_B)$ has positive integer lengths and $T=\sum_b\ell_b$. Each block is independently stationary, one frame is shared across all blocks within each hypothesis, and the two frame priors are independent. In an endpoint sector $z=((i_b,j_b))_b$, let $v_{M,z}$ have legal-path coordinates $3^{-B/2}\prod_{k=1}^T\sqrt{M_{x_kx_{k-1}}}$. Then
$$
\rho_M=\bigoplus_zv_{M,z}v_{M,z}^{\mathsf T},\qquad
\|v_{M,z}\|^2=3^{-B}\prod_b(M^{\ell_b})_{i_bj_b},\qquad
\langle v_{M,z},v_{N,z}\rangle=3^{-B}\prod_b(G(M,N)^{\ell_b})_{i_bj_b}, \tag{78.3}
$$
where $G(M,N)_{ij}=\sqrt{M_{ij}N_{ij}}$. Set
$$
e(M,N)=-2\log\rho(G(M,N)),\qquad E=\min_{\mathcal M_0\times\mathcal M_h}e(M,N)>0,\qquad
0\le e(M,N)\le\bar e=-2\log a,\quad a=24/25,\quad b=79/75.
$$
The entry band is $[a/3,b/3]$. Write $A=\int\rho_M\,d\pi_0$ and $C=\int\rho_N\,d\pi_1$. Both have trace one. Henceforth $F=F_{A,C}$ and $K=K_{A,C}$ use exactly their original positive sector eigenvalues, including the stationary masses, with one common $q$. Since the operators are block diagonal, (78.2) equals the sector sum in (45.2). Every spectral perturbation below concerns these operators.

The source for (45.1)–(45.2), Proposition 14.1 and Theorems 74.1 and 77.1 is the common pin [`896bdaec2d1514994bb59e5960af9338197662e9`](https://github.com/the-omega-institute/trureturing-source-theories/tree/896bdaec2d1514994bb59e5960af9338197662e9), in [STATIONARY_EDGE_MPS_SEGMENTED_MEASUREMENTS](https://github.com/the-omega-institute/trureturing-source-theories/blob/896bdaec2d1514994bb59e5960af9338197662e9/docs/develop/theory/STATIONARY_EDGE_MPS_SEGMENTED_MEASUREMENTS.md) and [CONTINUATION_I](https://github.com/the-omega-institute/trureturing-source-theories/blob/896bdaec2d1514994bb59e5960af9338197662e9/docs/develop/theory/STATIONARY_EDGE_MPS_SEGMENTED_MEASUREMENTS_CONTINUATION_I.md).

## 79. Positive moment transfer and a uniform physical projection

**Lemma 79.1 (Analytic density approximation and positive quadrature).** In the finite inner atlas of §74, there is $Q_T=C_h(T+1)\ge1$ such that every carrier $I=\{|x-x_c|\le d\}$ with $Q_Td\le1/2$ admits a matrix polynomial $P_{n-1}$ of degree at most $n-1$ satisfying, for every integer $n\ge1$,
$$
\sup_I\|\rho(x)-P_{n-1}(x)\|_1\le8(Q_Td)^n. \tag{79.1}
$$
For any Borel probability measure $\nu$ on that carrier there are at most $n$ genuine physical nodes $x_j$ in its compact support and weights $w_j\ge0$, $\sum_jw_j=1$, such that
$$
\int x^k\,d\nu=\sum_jw_jx_j^k\quad(0\le k<n),\qquad
\left\|\int\rho\,d\nu-\sum_jw_j\rho(x_j)\right\|_1\le16(Q_Td)^n. \tag{79.2}
$$
The same assertion applies to a conditional measure on a half-open chart cell using its support in the closed carrier. For finitely many carriers the total error stays at this bound after restoring their original masses.

**Proof.** Use the positive real square-root branches at $x_c$ to extend each path vector holomorphically and put $\rho(\zeta)=\bigoplus_zv_z(\zeta)v_z(\zeta)^{\mathsf T}$. The transpose makes this extension holomorphic. The log-entry estimate (74.5), on $|\zeta-x_c|\le R_T=c_h/(T+1)$, gives
$$
|v_{z,\omega}(\zeta)|\le e^{C_hT|\zeta-x_c|/2}v_{z,\omega}(x_c).
$$
Illegal coordinates vanish identically. Choose $c_h$ small enough that $e^{C_hTR_T}\le2$. Since $\|ww^{\mathsf T}\|_1=\|w\|^2$ even for complex $w$,
$$
\|\rho(\zeta)\|_1\le\sum_z\|v_z(\zeta)\|^2\le2\sum_z\|v_z(x_c)\|^2=2. \tag{79.3}
$$
The last equality is full trace-one stationarity with all factors $3^{-B}$. Banach-valued Cauchy estimates bound the $k$th Taylor coefficient by $2R_T^{-k}$. With $Q_T=R_T^{-1}$, enlarging it to be at least one, the Taylor tail is at most $2(Q_Td)^n/(1-Q_Td)\le8(Q_Td)^n$. This proves (79.1) uniformly in every true supply and both orientations.

For $n\ge2$, the expectation of the compact curve $(x,\ldots,x^{n-1})$ lies in its convex hull in $\mathbb R^{n-1}$. Carathéodory's theorem gives at most $n$ points and positive probability weights. For $n=1$, choose any support point. Polynomial moments cancel in (79.1), leaving two tails and proving (79.2). A cell's closed support consists of genuine physical points in the carrier. Applying this construction conditionally and summing the errors against the original carrier masses proves the last assertion. Zero-mass cells are omitted. $\square$

**Theorem 79.2 (Separated-carrier Borel transfer).** In each hypothesis let the prior be supported in a union $\mathcal C_i$ of at most $J$ closed short chart arcs. Distinct carriers within either class have physical Frobenius distance at least $\gamma>0$. Every coordinate half-width is at most $d$, and every physical diameter is at most $D$. For an integer $n\ge1$ put
$$
\begin{aligned}
 m&=Jn, & H&=B+m\log(T+1), & \theta&=2\mathrm e Q_Td, & \Delta&=16\theta^n,\\
 e_{\rm car}&=\min_{\mathcal C_0\times\mathcal C_1}e, &
 \mathcal P_T&=\exp[-e_{\rm car}T+C_h(H+TD^2)].
\end{aligned}
\tag{79.4}
$$
Assume $\theta\le1/2$, $\Delta\le1$, and the true-supply conditions
$$
\max_b\ell_b\ge3(m-1)+2,\qquad (T-B)\gamma^2\ge K_h(H+TD^2). \tag{79.5}
$$
The second condition is vacuous if neither class has two carriers. Otherwise $\gamma$ is a common lower bound over classes having two carriers. The constants depend only on $h$ and the fixed atlas. Then, for every $q>0$,
$$
F(q)\le\frac{q^2}{2}\mathcal P_T+16\Delta+16\Delta^2/q^2. \tag{79.6}
$$
There is a real physical binary POVM, independent of the within-carrier distributions, whose errors on every state of the respective carrier unions satisfy
$$
\epsilon_0\le\Delta,\qquad \epsilon_1\le\Lambda_n\mathcal P_T+\Delta,\qquad
\Lambda_1=1,\quad \Lambda_n\le(2\mathrm e)^{n-1}\ (n\ge2). \tag{79.7}
$$
In particular $K\le\Lambda_n\mathcal P_T+2\Delta$ and the test's equal-prior error is at most $(\Lambda_n\mathcal P_T+2\Delta)/2$.

**Proof.** Apply positive quadrature (79.2) separately to the independent priors and restore all original masses. Degenerate arcs use one node. Merge repeated physical nodes. The two positive trace-one approximants $A',C'$ have at most $m$ atoms per class and trace errors at most $\Delta$. The shortest arcs containing their node clusters lie in the stated carriers, so their diameters and separation satisfy (79.5). Theorem 77.1 gives $F_{A',C'}(q)\le q^2\mathcal P_T/4$. Lemma 78.1 proves (79.6) for the original spectra.

For the uniform POVM, take $n$ equally spaced coordinate nodes including both endpoints of every nondegenerate carrier when $n\ge2$. For $n=1$ take its midpoint. For a singleton take its unique node. On a carrier of coordinate half-width $d_c>0$, let $L_j$ be the Lagrange basis and $I_n\rho=\sum_jL_j\rho(x_j)$. Exact denominators and the bound $|x-x_j|\le2d_c$ give
$$
\sum_{j=0}^{n-1}|L_j(x)|\le\frac{(n-1)^{n-1}2^{n-1}}{(n-1)!}\le(2\mathrm e)^{n-1}. \tag{79.8}
$$
Indeed the $j$th denominator has absolute value $j!(n-1-j)!(2d_c/(n-1))^{n-1}$, and summing their reciprocals uses $\sum_j\binom{n-1}{j}=2^{n-1}$. The factorial bound $k!\ge(k/\mathrm e)^k$ proves the second inequality. The $n=1$ operator has norm one. Subtract $P_{n-1}$ from (79.1) before interpolating. On every carrier,
$$
\|\rho-I_n\rho\|_1\le8(1+\Lambda_n)(Q_Td)^n\le\Delta. \tag{79.9}
$$
Form auxiliary equal-positive-weight mixtures on these interpolation nodes. In each original sector let $\Pi_{0,z}^{\rm node}$ be the null mixture's range projection and put $P_0=\bigoplus_z\Pi_{0,z}^{\rm node}$, extended by zero on unused physical words. Use $\{P_0,I-P_0\}$ with $P_0$ deciding null. This is a real projection on the actual supplied edges. Theorem 77.1 gives zero error on every null node and error at most $\mathcal P_T$ on every alternative node. The null interpolant therefore has zero error expectation. The alternative interpolant has error expectation at most $\sum_j|L_j(x)|\mathcal P_T$. Equation (79.9) proves (79.7). Signed interpolation coefficients only estimate these expectations. The spectral approximation used the positive probabilities in (79.2).

Proposition 14.1 gives $K\le\operatorname{Tr}C P_0+\operatorname{Tr}A(I-P_0)$, proving the remaining claims. All windows used in Theorem 77.1 lie in one actual supplied block. Coordinate cuts introduce no additional stationary preparations. $\square$

## 80. Sharp exponents for arbitrary measures on shrinking arcs

**Theorem 80.1 (Shrinking-carrier exponents).** Fix $0<\alpha<1$, a finite $J$ and $\gamma_0>0$. For each $T$, let $K_{i,T}=\operatorname{supp}\pi_{i,T}$ lie in at most $J$ chart carriers per class, each meeting its support, with coordinate half-width at most $e^{-T^\alpha}$ and same-class separation at least $\gamma_0$. Allow arbitrary independent Borel probability measures within them. Suppose the true supplies satisfy
$$
B_T=o(T),\qquad \frac{\max_b\ell_{b,T}}{T^{1-\alpha}}\longrightarrow\infty,\qquad e_T=\min_{K_{0,T}\times K_{1,T}}e(M,N). \tag{80.1}
$$
For every fixed $S<\infty$, uniformly on $0\le s\le S$,
$$
F(e^{-sT})\le\exp[-(e_T+2s)T+o(T)],\qquad K\le\exp[-e_TT+o(T)]. \tag{80.2}
$$
A real POVM has both worst conditional errors at most $\exp[-e_TT+o(T)]$. If $R_{\rm supp}^*$ denotes the infimum over binary POVMs of the maximum of the two worst conditional errors on the specified supports, then
$$
\log R_{\rm supp}^*=-e_TT+o(T). \tag{80.3}
$$
Choose any support pair attaining $e_T$ and let $\eta_{0,T},\eta_{1,T}$ be the original prior masses of its two carriers. If
$$
-\log(\eta_{0,T}\eta_{1,T})=o(T), \tag{80.4}
$$
then the original-prior quantities satisfy
$$
\log F(e^{-sT})=-(e_T+2s)T+o(T),\qquad
\log K=\log R_{\rm Bayes}^*=-e_TT+o(T). \tag{80.5}
$$
The floor equality is uniform on every fixed bounded $s$ interval. Conditions (80.2)–(80.3) require no mass hypothesis. Condition (80.4) is automatic for one carrier per class.

**Proof.** Fix $S$ and choose $\kappa>\bar e+2S+1$. For large $T$ take
$$
n_T=\left\lceil\frac{\kappa T+\log16}{T^\alpha-\log(2\mathrm e Q_T)}\right\rceil\sim\kappa T^{1-\alpha}. \tag{80.6}
$$
The denominator is positive, $\Delta_T\le e^{-\kappa T}$, $m_T=Jn_T$, and $H_T=B_T+m_T\log(T+1)=o(T)$. The finite atlas is bi-Lipschitz on real inner charts, so $D_T\le C_hd_T$ and $TD_T^2=o(T)$. The long-block assumption in (80.1) and the fixed separation imply (79.5) eventually.

The simple Perron root of the uniformly positive matrices makes $e(M,N)$ uniformly Lipschitz on the compact physical families. Since every carrier meets the actual support,
$$
0\le e_T-e_{{\rm car},T}\le C_hD_T=o(1),\qquad
\mathcal P_T=\exp[-e_TT+o(T)],\qquad \log\Lambda_{n_T}=O(n_T)=o(T). \tag{80.7}
$$
In (79.6), the two perturbation errors have exponents $\kappa$ and $2\kappa-2s$, both exceeding $e_T+2s$ uniformly for $s\le S$. This proves the floor upper bound. Equation (79.7) and Proposition 14.1 prove the POVM and energy upper bounds. For the risk assertion the POVM can be chosen using any $\kappa>\bar e+1$, independently of $S$.

For the lower bounds, (76.6) retains every true stationary factor and gives, with $\kappa_0=a^4/(9b^2)>0$,
$$
\sum_z|\langle v_{M,z},v_{N,z}\rangle|^2
=\prod_b\frac19\sum_{i,j}(G(M,N)^{\ell_b})_{ij}^2
\ge\kappa_0^{B_T}e^{-e(M,N)T}. \tag{80.8}
$$
All pairs in the two carriers from (80.4) have $e(M,N)\le e_T+C_hD_T$. Independence permits integration over their product, whence
$$
\operatorname{Tr}(AC)\ge\eta_{0,T}\eta_{1,T}\kappa_0^{B_T}e^{-(e_T+C_hD_T)T}
=\exp[-e_TT-o(T)]. \tag{80.9}
$$
The original eigenvalues are at most one. Thus for $0<q\le1$, directly from their spectral sums and Proposition 14.1,
$$
F(q)\ge\frac{q^2}{9}\operatorname{Tr}(AC),\qquad
K\ge\frac12\operatorname{Tr}(AC),\qquad R_{\rm Bayes}^*\ge K/2. \tag{80.10}
$$
Combine (80.9)–(80.10) with the upper bounds to obtain (80.5), uniformly in $s$. For any effect its worst conditional error on the supports is at least its equal-prior error on an attaining Dirac pair. Equations (80.8)–(80.10) bound that error below by $\kappa_0^{B_T}e^{-e_TT}/4$. Together with the uniform POVM this proves (80.3). $\square$

One macroscopic true block and any other lengths with $B=o(T)$ satisfy (80.1). Also $B=O(T^\beta)$ with $\beta<\alpha$ implies its long-block condition through $\max_b\ell_b\ge T/B$. If the carriers approach a full-family minimizing pair, then $e_T=E+o(1)$. The resulting exponents are the full $E+2s$ and $E$, with (80.4) retained for the original-prior equalities.

## 81. Fixed infinite supports with sufficiently small metric entropy

**Theorem 81.1 (Fixed-support entropy transfer).** Let $K_0,K_1$ be compact physical sets and let $N_K(d)$ be their covering numbers by radius-$d$ Frobenius balls centered in $K$. Suppose, for some $0<\varepsilon\le1$,
$$
B_T\le C T^{1-\varepsilon},\qquad
N_{K_0}(e^{-u})+N_{K_1}(e^{-u})=o(\log u)\quad(u\to\infty). \tag{81.1}
$$
For any fixed independent Borel priors with supports exactly $K_0,K_1$, put $e_K=\min_{K_0\times K_1}e$. Then
$$
\log F(e^{-sT})=-(e_K+2s)T+o(T),\qquad
\log K=\log R_{\rm Bayes}^*=\log R_{\rm supp}^*=-e_KT+o(T). \tag{81.2}
$$
The first equality is uniform on every fixed bounded $s$ interval. A real physical POVM attains the uniform conditional upper rate $e_K$. No additional long-block assumption is required.

**Proof.** First, for all physical $M,N$ and every true supply,
$$
\|\rho_M-\rho_N\|_1\le\sqrt{3T/a}\,\|M-N\|_F. \tag{81.3}
$$
To prove this, purify (78.3) as $\Psi_M=\sum_zv_{M,z}\otimes|z\rangle$, of norm one. Every column deficit of $G(M,N)$ is
$$
\frac12\sum_i(\sqrt{M_{ij}}-\sqrt{N_{ij}})^2\le\frac{3}{8a}\|M-N\|_F^2=:\eta.
$$
If $\eta<1$, positivity gives column sums of $G^\ell$ at least $(1-\eta)^\ell$. Summing (78.3) over endpoints, with one factor $1/3$ per true block, yields $\langle\Psi_M,\Psi_N\rangle\ge(1-\eta)^T$. Thus $1-|\langle\Psi_M,\Psi_N\rangle|^2\le2T\eta$. Partial-trace contractivity and the pure-state trace-distance formula give $\|\rho_M-\rho_N\|_1\le2\sqrt{2T\eta}$, which is (81.3). If its right side is at least two the assertion follows from trace one. Otherwise $\eta<1$, so the argument applies.

Fix $0\le s\le S<\infty$, choose $\kappa>\bar e+2S+1$ and take the exponential cover accuracy
$$
d_T=\frac{e^{-\kappa T}}{\sqrt{3T/a}},\qquad
m_T=\max_i N_{K_i}(d_T),\qquad L_T=A_h^{m_T}\bigl(B_T+m_T\log(T+1)\bigr). \tag{81.4}
$$
Since $\log(1/d_T)=\kappa T+O(\log T)$, (81.1) gives $m_T=o(\log T)$. Hence $A_h^{m_T}=T^{o(1)}$ and $L_T=o(T)$. Assign overlapping balls to the first center to form Borel cells and push each original prior to its cell center. Equation (81.3) bounds the trace errors of these positive approximants by $e^{-\kappa T}$.

Theorem 74.1 applies eventually, since $L_T\le\delta_hT$. Every center lies in its actual $K_i$, so the minimum node-pair exponent is at least $e_K$. Equations (74.2)–(74.3) give the common upper factor
$$
\exp[-e_KT+C_h\{L_T+\sqrt{TL_T}\}]=\exp[-e_KT+o(T)]. \tag{81.5}
$$
Apply Lemma 78.1 to obtain the floor upper rate uniformly for $s\le S$. Separately form auxiliary uniform positive mixtures on all cover centers, including centers assigned zero original mass. Their null range effect from Theorem 74.1 has zero null-node error and alternative-node error at most (81.5). Every point of $K_i$ lies within $d_T$ of a center. Equation (81.3) therefore bounds both uniform conditional errors by (81.5) plus $e^{-\kappa T}$. Proposition 14.1 gives the energy upper rate and the same POVM gives both risk upper rates.

For a matching original-prior lower bound, fix $\xi>0$ and an attaining pair $(M^*,N^*)$. Continuity supplies fixed relative neighborhoods $U_i\subset K_i$ on whose product $e(M,N)\le e_K+\xi$. Exact support gives fixed masses $\pi_i(U_i)>0$. Put $c_\xi=\pi_0(U_0)\pi_1(U_1)>0$. Equations (80.8)–(80.10) imply, for every $0\le s\le S$,
$$
F(e^{-sT})\ge\frac{c_\xi\kappa_0^{B_T}}9e^{-(e_K+\xi+2s)T},\quad
K\ge\frac{c_\xi\kappa_0^{B_T}}2e^{-(e_K+\xi)T},\quad
R_{\rm Bayes}^*\ge\frac{c_\xi\kappa_0^{B_T}}4e^{-(e_K+\xi)T}. \tag{81.6}
$$
First let $T\to\infty$, using $B_T=o(T)$, and then let $\xi\downarrow0$. These bounds are uniform in $s$ and prove the matching rates without a shrinking-neighborhood mass assumption. The attaining Dirac pair gives $R_{\rm supp}^*\ge\kappa_0^{B_T}e^{-e_KT}/4$. This completes (81.2). $\square$

**Example 81.2 (Fixed non-atomic Cantor priors).** In a small chart interval of length $l_0$, retain at step $n$ the two endpoint subintervals of each preceding interval, each of length
$$
l_n=c\exp[-\exp(4^n)]\quad(n\ge1),\qquad 2l_1<l_0.
$$
Choose $c>0$ small. Then $2l_n<l_{n-1}$, and the nested intersection $K$ is an uncountable compact Cantor set. Binary cylinders have disjoint descendants of vanishing diameter. Assigning every level-$n$ cylinder mass $2^{-n}$ defines a full-support probability measure, and each singleton has mass at most $2^{-n}$ for every $n$, so the measure is non-atomic.

If $l_n\le d<l_{n-1}$, one center in $K$ from each level-$n$ interval gives $N_K(d)\le2^n$. For $n\ge2$, $d<l_{n-1}$ implies $\log\log(1/d)\ge c_0 4^{n-1}$ for a fixed $c_0>0$ and all large $n$. Consequently
$$
N_K(d)=O\bigl(\sqrt{\log\log(1/d)}\bigr),\qquad N_K(e^{-u})=O(\sqrt{\log u})=o(\log u). \tag{81.7}
$$
The chart-to-physical Lipschitz constants preserve this order. Finite unions of these copies, on either or both physical orientations, satisfy (81.1). Choose initial intervals having a full-family minimizing pair as endpoints. Their Cantor sets retain those endpoints, so $e_K=E$. Theorem 81.1 then supplies fixed infinite non-atomic independent priors with exact $E+2s$ floor and $E$ energy and risk exponents at every fixed $h$, including $h=1$ after physical orientation merging.

## 82. The exact range obstruction and its scope

**Proposition 82.1 (Infinite support fills its analytic circle span).** Fix a finite true supply and one physical orientation circle. If a Borel probability prior on that circle has infinite support, then in every endpoint sector its mixture range equals the span of the physical path vectors from the entire circle.

**Proof.** For the positive sector mixture $A_z=\int v_z(t)v_z(t)^{\mathsf T}\,d\pi(t)$,
$$
w\in\ker A_z\quad\Longleftrightarrow\quad\int|\langle w,v_z(t)\rangle|^2\,d\pi(t)=0.
$$
Continuity makes the scalar function vanish at every support point. Infinite compact support has an accumulation point on the physical circle. The positive-entry path amplitudes are real analytic. At a half-open coordinate seam lift a neighborhood across the seam, where the same analytic extension exists. The identity theorem makes $\langle w,v_z(t)\rangle$ identically zero on the connected circle. Conversely, orthogonality to every circle vector annihilates the mixture. Equality of kernels and finite-dimensional orthogonal complements proves the range assertion. $\square$

This applies to non-atomic priors on arbitrarily short nondegenerate arcs and to Example 81.2. For several orientation components, decompose the measure into its positive-mass restrictions. An infinite-support restriction contributes its full circle span, and a finite-support restriction contributes its atom spans. Positivity makes the total range the sum of these spans. At $h=1$ the alternative labels are merged first.

The proposition identifies the obstruction to replacing a finite-node range projection by the actual infinite-support range projection through weak convergence or shrinking carrier width. For each component with span dimension greater than one, priors on arbitrarily short shrinking arcs can converge to a point mass while their ranges continue to equal the full component span. The generalized Borel floor bound remains open at arbitrary fixed contrast. The projection in Theorem 79.2 has an exponentially small allowed null error, while (78.1) controls the exact original spectra. Theorems 80.1 and 81.1 apply with their stated carrier, supply and mass hypotheses.

## 追加锚（本行以下为增补区）

## 83. Fourier trace-norm transfer, weighted spectral cutoff, and full-support moving priors

This section extends Lemma 78.1 at Theory commit [`4ac33f90dc6e7f317649cd1e5aa228f3fd7e11cd`][83-pin] by an additive estimate proportional to the common floor $q$. It also gives a weighted spectral cutoff, an energy continuity modulus, and a physical application with smooth full-support priors that depend on the supply size. The existing statements and their hypotheses are retained. In particular, the intermediate-band assertion for arbitrary independent Borel priors at every prescribed fixed contrast remains open. The arguments below are ordinary finite-dimensional mathematical proofs, without a claim of Lean/kernel verification or official acceptance of that open assertion.

### 83.1. The physical experiment and its original spectra

Retain the physical families and true-supply convention of §68 and [base §§1, 13–15 and 45][83-base]. Thus

$$
\begin{gathered}
P=\frac{\mathbf1\mathbf1^{\mathsf T}}3,\qquad Q=I-P,\qquad
r=\frac1{75},\qquad a=\frac{24}{25},\qquad b=\frac{79}{75},\\
M(W,\delta)=P+rQ+r(uv^{\mathsf T}+\delta vu^{\mathsf T}),\qquad
W=(u,v)\in O(2),\qquad \delta\in\{0,h\},\qquad 0<h\le1.
\end{gathered}
\tag{83.1}
$$

Here $h$ is fixed independently of $T$, and the ordered frames of $\mathbf1^\perp$ include both orientations. Write $\mathcal M_0,\mathcal M_h$ for the sets of distinct physical matrices. All entries lie in $[a/3,b/3]$. At $h=1$, push the alternative measure to its single physical circle before computing supports or masses, merging repeated physical labels. The tensors remain $\sqrt{M_{ij}}\,|i\rangle\langle j|$ in the column-transition convention. Their length-one injectivity and parent-gap lower bound $41/81$ are inherited from base §1; they are not consequences of the spectral estimates below.

A true supply $\mathcal S=(\ell_1,\ldots,\ell_B)$ consists of independently stationary blocks with positive integer lengths and $T=\sum_b\ell_b$. Under each hypothesis one frame is shared throughout all true blocks. The null and alternative priors are independent probability measures. For an endpoint tuple $z=((i_b,j_b))_{b=1}^B$, let $v_{M,z}$ have legal-path coordinates $3^{-B/2}\prod_{\text{edges}}\sqrt{M_{x_tx_{t-1}}}$. Then

$$
\begin{aligned}
\rho_{M,\mathcal S}&=\bigoplus_z|v_{M,z}\rangle\langle v_{M,z}|,
&p_z(M)&=\|v_{M,z}\|^2=3^{-B}\prod_b(M^{\ell_b})_{i_bj_b},\\
\langle v_{M,z},v_{N,z}\rangle
&=3^{-B}\prod_b(G(M,N)^{\ell_b})_{i_bj_b},
&G(M,N)_{ij}&=\sqrt{M_{ij}N_{ij}}.
\end{aligned}
\tag{83.2}
$$

There is one stationary factor $1/3$ per true block, and $\operatorname{Tr}\rho_{M,\mathcal S}=1$. Put

$$
A=\int\rho_{M,\mathcal S}\,d\pi_0(M),\qquad
C=\int\rho_{N,\mathcal S}\,d\pi_1(N),\qquad
e(M,N)=-2\log\rho(G(M,N)),\qquad
E=E_{\rm pair}(h)=\min_{\mathcal M_0\times\mathcal M_h}e(M,N)>0.
\tag{83.3}
$$

The minimum is attained by compactness. All logarithms are natural. For the positive eigenpairs $(\lambda_{z,i},a_{z,i})$ of $A_z$ and $(\mu_{z,j},c_{z,j})$ of $C_z$, use exactly

$$
\begin{aligned}
F_{A,C}(q)&=\sum_{z,i,j}
\frac{q^2\lambda_{z,i}\mu_{z,j}|\langle a_{z,i},c_{z,j}\rangle|^2}
{(\lambda_{z,i}+\mu_{z,j}+q)^2},\qquad q>0,\\
K_{A,C}&=\sum_{z,i,j}
\frac{\lambda_{z,i}\mu_{z,j}|\langle a_{z,i},c_{z,j}\rangle|^2}
{\lambda_{z,i}+\mu_{z,j}}
=\int_0^\infty F_{A,C}(q)\,\frac{dq}{q^2}.
\end{aligned}
\tag{83.4}
$$

The eigenvalues include their actual endpoint masses and prior weights. The scalar $q$ is common to all sectors. The abstract operator lemmas below use the same formulas without $z$; orthogonality makes them identical to (83.4) for the physical direct sums. Zero eigenvalues contribute zero.

### 83.2. An exact Fourier estimate and transfer to the original floor

**Lemma 83.1 (Fourier trace-ideal estimate).** For any selfadjoint operators $X,Y$ on the same finite-dimensional Hilbert space, the function $g(x)=x e^{-|x|}$ satisfies

$$
\|g(X)-g(Y)\|_1\le\|X-Y\|_1.
\tag{83.5}
$$

Consequently, for $t>0$, $H,J\ge0$, and $f_t(H)=He^{-tH}$,

$$
\|f_t(H)-f_t(J)\|_1\le\|H-J\|_1,\qquad
\|f_t(H)\|\le\frac1{\mathrm e t}.
\tag{83.6}
$$

If also $\|H\|\le1$, then $\|f_t(H)\|\le1$. Here $\mathrm e$ is Euler's number.

**Proof.** With the convention $\widehat g(\xi)=\int_{\mathbb R}e^{-i\xi x}g(x)\,dx$, differentiate the transform $2/(1+\xi^2)$ of $e^{-|x|}$ to obtain

$$
\widehat g(\xi)=-\frac{4i\xi}{(1+\xi^2)^2},\qquad
\frac1{2\pi}\int_{\mathbb R}|\xi|\,|\widehat g(\xi)|\,d\xi
=\frac2\pi\int_{\mathbb R}\frac{\xi^2}{(1+\xi^2)^2}\,d\xi=1.
\tag{83.7}
$$

The last integral is $\pi/2$, by $\xi=\tan\theta$. Both the Fourier inversion integral and its displayed first moment are absolutely convergent. Spectral calculus therefore gives matrix-norm Fourier inversion. Duhamel's identity gives

$$
\begin{aligned}
e^{i\xi X}-e^{i\xi Y}
&=i\xi\int_0^1e^{i\xi(1-u)X}(X-Y)e^{i\xi uY}\,du,\\
\|e^{i\xi X}-e^{i\xi Y}\|_1
&\le|\xi|\,\|X-Y\|_1.
\end{aligned}
\tag{83.8}
$$

Integrate this estimate against $|\widehat g|/(2\pi)$ and use (83.7). For positive $H$, $f_t(H)=t^{-1}g(tH)$, so scaling proves the first estimate in (83.6). Maximizing $x e^{-tx}$ on $x\ge0$ proves the second, and $x e^{-tx}\le x$ proves the additional norm bound. The proof allows noncommuting and singular matrices. Its auxiliary complex Fourier integrals do not change the real physical states or effects. $\square$

**Theorem 83.2 (Dimension-free transfer of the original floor).** Let $A,C,A',C'$ be arbitrary positive operators on the same finite-dimensional Hilbert space, and set

$$
\delta=\|A-A'\|_1+\|C-C'\|_1.
$$

For every $q>0$,

$$
|F_{A,C}(q)-F_{A',C'}(q)|\le\frac q{\mathrm e}\,\delta.
\tag{83.9}
$$

If all four operators have norm at most one, the bound improves to $\min(q/\mathrm e,1)\delta$. In particular it applies to the physical trace-one mixtures, with the full trace error over all original sectors and with no endpoint-count factor.

**Proof.** Diagonalization and $\int_0^\infty t e^{-ut}\,dt=u^{-2}$ give the exact identity

$$
F_{A,C}(q)=q^2\int_0^\infty t e^{-qt}
\operatorname{Tr}\bigl(f_t(A)f_t(C)\bigr)\,dt.
\tag{83.10}
$$

Indeed the spectral summand inside the trace is $\lambda_i\mu_j e^{-t(\lambda_i+\mu_j)}|\langle a_i,c_j\rangle|^2$. Thus (83.10) recovers precisely the denominator $(\lambda_i+\mu_j+q)^2$, including the actual masses in (83.4). Split its trace difference as

$$
\operatorname{Tr}\bigl((f_t(A)-f_t(A'))f_t(C)\bigr)
+\operatorname{Tr}\bigl(f_t(A')(f_t(C)-f_t(C'))\bigr).
$$

Trace duality and (83.6) bound the absolute value by $\delta/(\mathrm e t)$. Consequently

$$
|F_{A,C}(q)-F_{A',C'}(q)|
\le\frac{q^2\delta}{\mathrm e}\int_0^\infty e^{-qt}\,dt
=\frac{q\delta}{\mathrm e}.
$$

For contractions the alternative trace bound is $\delta$, giving $q^2\delta\int_0^\infty t e^{-qt}\,dt=\delta$. Combine the two estimates. No spectral lower bound, inverse Gram matrix, or sector normalization enters the proof. $\square$

For example, suppose a positive physical approximant satisfies, along a true-supply sequence,

$$
F_{A',C'}(e^{-sT})\le e^{-(E+2s)T+o(T)},\qquad
\delta\le e^{-\alpha T+o(T)}.
$$

Then Theorem 83.2 yields

$$
F_{A,C}(e^{-sT})
\le e^{-(E+2s)T+o(T)}+e^{-(\alpha+s)T+o(T)}.
\tag{83.11}
$$

The accuracy exponent $\alpha\ge E$ suffices for the target upper exponent $E+s$ for every fixed $s\ge0$. If the input remainders are uniform on $0\le s\le S$, the conclusion is uniform there; $\alpha\ge E+S$ suffices for the stronger exponent $E+2s$ throughout that interval. This strengthens the transfer available from Lemma 78.1. It does not construct the needed well-controlled approximants for a general circle prior.

### 83.3. Weighted spectral deletion and energy continuity

**Proposition 83.3 (Cutoff with the original spectral weights).** For $\eta>0$ and positive $A,C$, put

$$
A_{\rm hi}=A\mathbf1_{[\eta,\infty)}(A),\qquad
C_{\rm hi}=C\mathbf1_{[\eta,\infty)}(C),\qquad
\tau_A=\operatorname{Tr}(A-A_{\rm hi}),\qquad
\tau_C=\operatorname{Tr}(C-C_{\rm hi}).
$$

These retained parts are unnormalized. For every $q>0$,

$$
\begin{aligned}
0\le F_{A,C}(q)-F_{A_{\rm hi},C_{\rm hi}}(q)
&\le\frac q4(\tau_A+\tau_C),\\
0\le K_{A,C}-K_{A_{\rm hi},C_{\rm hi}}
&\le\tau_A+\tau_C.
\end{aligned}
\tag{83.12}
$$

**Proof.** The retained eigenvalues and eigenvectors are unchanged, so the retained spectral sums are literally sub-sums of the original ones. For a discarded $A$ eigenvalue use

$$
\frac{q^2\lambda\mu}{(\lambda+\mu+q)^2}\le\frac{q\lambda}4,
\qquad
\frac{\lambda\mu}{\lambda+\mu}\le\lambda.
$$

The first inequality follows from $(\mu+q)^2\ge4\mu q$. Sum the overlap squares over the positive $C$ eigenvectors using Bessel, then sum the discarded $\lambda$'s. Treat the discarded $C$ eigenvalues symmetrically. Double counting their intersection only enlarges these nonnegative upper bounds. This proves (83.12). $\square$

All physical states in (83.2) have a common exact directed-count compression of dimension at most

$$
d_T=9^B\binom{T+8}{8},\qquad \log d_T=O(B+\log(T+1)).
\tag{83.13}
$$

For each true endpoint tuple group legal paths with the same nine total directed-transition counts, and take the uniform unit vector on each nonempty group. Each physical path vector is constant on each such group. These orthonormal vectors therefore give a single isometric coordinate compression valid for every frame and every prior. This retains coherence between different count vectors; it is not a count measurement or pinching.

For $B=o(T)$, fix $\zeta>0$ and choose $\eta=e^{-(E+\zeta)T}$. There are at most $d_T$ positive eigenvalues per mixture, so

$$
\tau_A+\tau_C\le2d_T\eta=e^{-(E+\zeta)T+o(T)}.
\tag{83.14}
$$

At $q=e^{-sT}$, the discarded floor is consequently at most $e^{-(E+\zeta+s)T+o(T)}$, and the discarded energy is at most $e^{-(E+\zeta)T+o(T)}$. These bounds use the original weights. The retained spectra still require a cross-hypothesis estimate: the cutoff does not imply a subexponential inverse-Gram cost or control the remaining intermediate weighted spectrum.

**Corollary 83.4 (Energy continuity).** Suppose $A,C,A',C'$ are trace-one, the span of their supports has dimension at most $d\ge1$, and $0<\delta=\|A-A'\|_1+\|C-C'\|_1\le1$. Then

$$
|K_{A,C}-K_{A',C'}|
\le\delta\left[\frac54+\frac1{\mathrm e}\log\frac d\delta\right].
\tag{83.15}
$$

At $\delta=0$ the energies are equal. In the physical compression (83.13), a trace error of order $e^{-\alpha T}$, with fixed $\alpha>0$, costs at most $O_\alpha(T+B+\log(T+1))e^{-\alpha T}$ in energy.

**Proof.** The scalar spectral factor in $F(q)$ is at most $q^2/4$. Bessel gives $\sum_{i,j}|\langle a_i,c_j\rangle|^2\le d$, hence $0\le F(q)\le dq^2/4$. Both floors being nonnegative, their absolute difference is also at most $dq^2/4$. Together with Theorem 83.2 it is bounded by

$$
\min\left\{\frac{dq^2}4,\frac{q\delta}{\mathrm e},\delta\right\}.
$$

Integrate against $dq/q^2$, using the first bound on $(0,\delta/d)$, the second on $(\delta/d,1)$, and the third on $(1,\infty)$. The three integrals are $\delta/4$, $(\delta/\mathrm e)\log(d/\delta)$, and $\delta$. Termwise integration of the nonnegative spectral sums proves the energy identity in (83.4) and the asserted modulus. The last assertion follows from (83.13); the function on the right of (83.15) is increasing in $\delta\in(0,1]$, so the same order bound holds when the trace error is only bounded above by a constant times $e^{-\alpha T}$. $\square$

### 83.4. The actual collective measurement

**Proposition 83.5 (Grouped real binary POVM).** For the actual trace-one mixtures $A,C$, let $S=A+C$, let $\Pi$ project onto $\operatorname{supp}S$, and take $S^{-1/2}$ to be zero on its kernel. The effects

$$
P_0=S^{-1/2}AS^{-1/2}+(I-\Pi),\qquad
P_1=S^{-1/2}CS^{-1/2}
\tag{83.16}
$$

form a real binary POVM on the original supplied edges, with $P_0$ deciding null. With equal hypothesis probabilities,

$$
\frac12K_{A,C}\le R_{\rm Bayes}^*(A,C)
\le R_{\rm Bayes}(P_0,P_1)
=\frac12\{\operatorname{Tr}(AP_1)+\operatorname{Tr}(CP_0)\}
\le4K_{A,C}.
\tag{83.17}
$$

This is the comparison of [base Proposition 14.1 and §60][83-base], applicable to arbitrary independent Borel priors through their finite physical spectral supports.

**Proof.** Positivity and $P_0+P_1=I$ follow immediately. The matrices are real. For any effect $D$ deciding null, split $\langle a_i,c_j\rangle$ through $D$ and $I-D$. Weighted Cauchy gives

$$
\frac{\lambda_i\mu_j}{\lambda_i+\mu_j}|\langle a_i,c_j\rangle|^2
\le\mu_j|\langle a_i,Dc_j\rangle|^2
+\lambda_i|\langle a_i,(I-D)c_j\rangle|^2.
$$

Bessel and $D^2\le D$, $(I-D)^2\le I-D$ imply $K_{A,C}\le\operatorname{Tr}(CD)+\operatorname{Tr}(A(I-D))$. This also holds for effects mixing endpoint sectors, since the partial Bessel sums are bounded by the global ones. It proves the lower bound in (83.17).

For the upper bound, let $U,V$ have columns $\sqrt{\lambda_i}a_i$, $\sqrt{\mu_j}c_j$ on the positive physical spectral supports, and put

$$
W=[U,V],\qquad H=W^*W,\qquad
D_0=\operatorname{diag}(U^*U,V^*V),\qquad H_t=(1-t)D_0+tH.
$$

Polar decomposition gives $W^*S^{-1/2}W=\sqrt H$. The two trace errors of (83.16) are the squared Hilbert–Schmidt norms of its two off-diagonal blocks; these norms are equal, and either squared norm is the equal-weight Bayes error. For $t<1$, differentiating $\sqrt{H_t}$ gives a Sylvester equation. If $\mathcal L_J$ and $\mathcal R_J$ denote left and right multiplication by $J$ on Hilbert–Schmidt space, then

$$
\begin{aligned}
\left\|\frac{d}{dt}\sqrt{H_t}\right\|_{\rm HS}^2
&\le\langle H-D_0,(\mathcal L_{H_t}+\mathcal R_{H_t})^{-1}(H-D_0)\rangle_{\rm HS}\\
&\le\frac{2K_{A,C}}{1-t}.
\end{aligned}
\tag{83.18}
$$

The first step uses $(\sqrt x+\sqrt y)^2\ge x+y$. For the second, $H_t\ge(1-t)D_0$ orders the left-plus-right multiplication operators, and their positive inverses reverse that order. In the $D_0$ eigenbasis the two off-diagonal contributions are exactly $2K_{A,C}$, with the original denominators $\lambda_i+\mu_j$. Integration gives $\|\sqrt H-\sqrt{D_0}\|_{\rm HS}^2\le8K_{A,C}$, including singular $H$ by continuity. The two off-diagonal blocks contribute equally to this squared norm, proving the factor $4$ in (83.17). This constructs the measurement from the original mixtures, rather than transferring a surrogate spectral test. $\square$

### 83.5. Fixed-pair constants and full-support moving priors

**Lemma 83.6 (Actual stationary fixed-pair bounds).** Let $(M_*,N_*)$ attain $e(M_*,N_*)=E$, and write $A_* =\rho_{M_*,\mathcal S}$, $C_* =\rho_{N_*,\mathcal S}$. Put

$$
\kappa_0=\frac{a^4}{9b^2},\qquad
\kappa_1=\frac{b^2}{a^2},\qquad
\Lambda=\frac{81b^2}{a^4},\qquad
\Upsilon=\frac{9b^2}{a^3}.
$$

For every true supply,

$$
\kappa_0^B e^{-ET}\le\operatorname{Tr}(A_*C_*)\le\kappa_1^B e^{-ET}.
\tag{83.19}
$$

For $0<q\le1$,

$$
\frac{q^2}{9}\kappa_0^B e^{-ET}
\le F_{A_*,C_*}(q)\le\frac{q^2}{4}\Lambda^B e^{-ET},\qquad
\frac12\kappa_0^B e^{-ET}
\le K_{A_*,C_*}\le\frac12\Upsilon^B e^{-ET}.
\tag{83.20}
$$

The constants are independent of the individual block lengths.

**Proof.** For any physical cross transfer $G$, its entries belong to $[a/3,b/3]$ and its column sums are at most one. Thus its Perron root $\rho$ is at most one. A positive right Perron vector has coordinate ratios at most $b/a$, and comparison with the coordinate vectors gives $(G^\ell)_{ij}\le(b/a)\rho^\ell$. A positive left Perron vector has the same ratio bound. Its eigenvector identity gives every column sum of $G^m$ at least $(a/b)\rho^m$, including $m=0$. Therefore, for every $\ell\ge1$,

$$
(G^\ell)_{ij}\ge\frac a3\sum_k(G^{\ell-1})_{kj}
\ge\frac{a^2}{3b}\rho^{\ell-1}
\ge\frac{a^2}{3b}\rho^\ell.
\tag{83.21}
$$

Using (83.2), the squared overlap summed over all true endpoint tuples is exactly

$$
\sum_z|\langle v_{M,z},v_{N,z}\rangle|^2
=\prod_b\frac19\sum_{i,j}(G(M,N)^{\ell_b})_{ij}^2.
\tag{83.22}
$$

The two Perron bounds give $\kappa_0^B e^{-e(M,N)T}$ and $\kappa_1^B e^{-e(M,N)T}$ as lower and upper bounds, uniformly over physical pairs. This proves (83.19).

Also $(M^\ell)_{ij}\ge a/3$ for $\ell\ge1$, by column stochasticity and the entry bound. Hence $p_z(M),p_z(N)\ge(a/9)^B$, while both masses are at most one. In the fixed-pair spectral sums the numerator $\lambda\mu|\langle a,c\rangle|^2$ equals $|\langle v_{M,z},v_{N,z}\rangle|^2$. Bound the floor denominator above by $9$ and below by $4(a/9)^{2B}$, and the energy denominator above by $2$ and below by $2(a/9)^B$. Equations (83.19)–(83.20) follow, retaining every original stationary factor. $\square$

**Theorem 83.7 (Smooth full-support priors at every fixed contrast).** Fix $h\in(0,1]$, $\alpha\ge E$, and any sequence of true supplies with $B=o(T)$. There are independent, non-atomic physical frame priors $\pi_{0,T},\pi_{1,T}$ with positive smooth density on every distinct physical orientation circle such that, for every fixed $s\ge0$,

$$
F_{A_T,C_T}(e^{-sT})\le\exp[-(E+s)T+o(T)].
\tag{83.23}
$$

Their actual full-mixture POVM (83.16) satisfies

$$
\log K_{A_T,C_T}
=\log R_{\rm Bayes}^*(A_T,C_T)
=\log R_{\rm Bayes}(P_{0,T},P_{1,T})
=-ET+o(T).
\tag{83.24}
$$

If $S<\infty$ and $\alpha\ge E+S$, these same priors additionally satisfy, uniformly for $0\le s\le S$,

$$
\log F_{A_T,C_T}(e^{-sT})=-(E+2s)T+o(T).
\tag{83.25}
$$

The priors depend on $T$. These conclusions concern their original-prior Bayes experiment, and do not assert a full-family minimax exponent.

**Proof.** Choose an attaining pair $(M_*,N_*)$ as in Lemma 83.6. Let $H_0,H_1$ be normalized physical Haar priors, with both orientations included and the alternative labels merged at $h=1$. Set $\varepsilon_T=e^{-\alpha T}$. In a local physical angular chart about each attaining matrix choose a smooth probability bump $\nu_{i,T}$ supported within angular distance

$$
w_T\le\frac{\varepsilon_T}{L_h\sqrt{3T/a}},
\qquad
\pi_{i,T}=(1-\varepsilon_T)\nu_{i,T}+\varepsilon_T H_i,
\tag{83.26}
$$

where $L_h\ge1$ bounds the Frobenius norms of the angular derivatives of all physical matrix curves. For large $T$ these arcs lie in their charts; arcs crossing coordinate seams use real lifts. Each $\pi_{i,T}$ has a positive smooth density on every physical component, and has no atoms. Independently sample one frame from each hypothesis prior, using that frame throughout its entire supplied state.

The needed trace estimate is (81.3), whose stationary normalization can also be checked directly:

$$
\|\rho_{M,\mathcal S}-\rho_{N,\mathcal S}\|_1
\le\sqrt{3T/a}\,\|M-N\|_F.
\tag{83.27}
$$

Indeed purify by $\Psi_M=\sum_zv_{M,z}\otimes|z\rangle$, of norm one. For each column, the deficit of $G(M,N)$ is

$$
1-\sum_i\sqrt{M_{ij}N_{ij}}
=\frac12\sum_i(\sqrt{M_{ij}}-\sqrt{N_{ij}})^2
\le\frac{3}{8a}\|M-N\|_F^2=:\eta.
$$

If $\eta<1$, positivity makes the column sums of $G^\ell$ at least $(1-\eta)^\ell$. Sum (83.2) over the actual endpoints, with exactly one factor $1/3$ per block, to get $\langle\Psi_M,\Psi_N\rangle\ge(1-\eta)^T$. The pure-state trace-distance formula and partial-trace contractivity give a bound $2\sqrt{2T\eta}$, which is (83.27). If the right side of (83.27) is at least two, trace one proves the assertion directly; otherwise $\eta<1$ and the preceding argument applies.

By (83.26)–(83.27), each bump mixture is within $\varepsilon_T$ of its central state in trace norm. Adding the Haar background costs at most $2\varepsilon_T$. Thus, for the actual mixtures,

$$
\delta_T=\|A_T-A_*\|_1+\|C_T-C_*\|_1\le6\varepsilon_T.
$$

Theorem 83.2 and Lemma 83.6 give the explicit finite bound

$$
F_{A_T,C_T}(q)
\le\frac{q^2}{4}\Lambda^B e^{-ET}
+\frac6{\mathrm e}\varepsilon_T q,\qquad 0<q\le1.
\tag{83.28}
$$

For $B=o(T)$ this proves (83.23), with uniform remainders on bounded $s$ intervals. If $\alpha\ge E+S$, it gives the stronger upper exponent $E+2s$ uniformly for $0\le s\le S$. Corollary 83.4 in the common physical compression gives

$$
K_{A_T,C_T}
\le\frac12\Upsilon^B e^{-ET}
+O_{\alpha,h}\bigl((T+B+\log(T+1))e^{-\alpha T}\bigr)
=\exp[-ET+o(T)].
\tag{83.29}
$$

The bound applies eventually since $\delta_T\le1$. Proposition 83.5 now controls an actual collective POVM formed from $A_T,C_T$.

For matching lower bounds, use the product of the two bump measures, not a fictitious atom at their centers. By uniform continuity of the physical pair exponent, every pair on the two shrinking bump arcs has $e(M,N)\le E+\omega_T$, where $\omega_T\to0$. The lower bound from (83.21)–(83.22) is uniform over all physical pairs. Independence and positivity therefore imply

$$
\operatorname{Tr}(A_TC_T)
\ge(1-\varepsilon_T)^2\kappa_0^B e^{-(E+\omega_T)T}
=\exp[-ET-o(T)].
\tag{83.30}
$$

For any trace-one mixtures their positive eigenvalues are at most one, so directly from the original sums

$$
F_{A_T,C_T}(q)\ge\frac{q^2}{9}\operatorname{Tr}(A_TC_T)
\quad(0<q\le1),\qquad
K_{A_T,C_T}\ge\frac12\operatorname{Tr}(A_TC_T).
\tag{83.31}
$$

Combine (83.29)–(83.31) with (83.17) to prove (83.24); (83.28) and (83.30)–(83.31) prove (83.25). This works at every fixed contrast, including $h=1$, and requires no additional long-block hypothesis beyond $B=o(T)$.

Although these priors have full support, their guaranteed density lower bound relative to Haar is $\varepsilon_T$, whose reciprocal is exponential in $T$. Applying the Haar Loewner comparison of base §14 with this density bound would therefore introduce an exponential cost. The Bayes conclusions above give no full-family minimax equality and no theorem for fixed Haar priors at arbitrary contrast. $\square$

### 83.6. The arbitrary-Borel intermediate band remains open

The unresolved general problem asks whether, for every prescribed fixed $h\in(0,1]$, every independent pair of allowed Borel priors, and every true-supply sequence with $B=o(T)$, the original floor obeys

$$
F_{A_T,C_T}(e^{-sT})\le\exp[-(E_{\rm pair}(h)+s)T+o(T)]
\qquad\text{for all }0<s<E_{\rm pair}(h),
\tag{83.32}
$$

with the required uniform remainder and physical attainment. Alternatively, a negative resolution must supply a strictly admissible same-gap physical counterexample. Base Theorem 45.1 already resolves the full band for sufficiently small fixed contrasts, and base §15 and the subsequent high-$s$ estimates retain their stated resolved subintervals. Sections 68–77 treat finite supports under their quantitative conditions; §§80–81 treat specified shrinking carriers and sufficiently small fixed-support entropy. Theorem 83.7 adds the full-support moving-prior regime (83.26). None of these statements resolves the remaining arbitrary-Borel band at a general prescribed contrast, including the general fixed-Haar question.

Theorem 83.2 would transfer a suitable approximating floor estimate once the total trace error is $e^{-ET+o(T)}$. What is missing for a general physical circle is the simultaneous control of that accuracy and of the approximant's weighted cross spectrum. Theorem 74.1 carries the conditioning cost

$$
L_T=A_h^{m_T}\bigl(B_T+m_T\log(T+1)\bigr),
$$

with its stated admissibility condition, and yields a subexponential cost when $L_T=o(T)$. Theorem 77.1 permits larger supports only with its shrinking-carrier, separation, and true-block conditions. Direct use of (83.27) to form an exponentially accurate angular mesh gives exponentially many nodes. Analytic quadrature may improve that approximation problem, but trace accuracy or rank alone does not establish the required Gram or weighted spectral control. No universal lower bound on the node complexity of analytic quadrature is asserted here. Proposition 83.3 deletes the sufficiently small weighted tails; it leaves the retained intermediate spectrum to be estimated. Proposition 82.1 identifies exact ranges for infinite supports, and supplies no comparison of their spectral weights.

An abstract example shows why the unweighted overlap and small rank alone do not settle the issue. On three mutually orthogonal unit vectors $e_0,e_1,e_2$, fix $E>0$, put $w=e^{-ET/2}$, and define

$$
A=w|e_0\rangle\langle e_0|+(1-w)|e_1\rangle\langle e_1|,
\qquad
C=w|e_0\rangle\langle e_0|+(1-w)|e_2\rangle\langle e_2|.
$$

Then $\operatorname{Tr}(AC)=e^{-ET}$ and the common ambient dimension is three, but at $q=e^{-ET/2}$,

$$
F_{A,C}(q)=\frac{w^2}{9}=\frac{e^{-ET}}9,
\tag{83.33}
$$

which exceeds an upper bound of rate $3E/2$. This example is an abstract spectral diagnostic, not a member of (83.1)–(83.2), and is not a counterexample to (83.32). A negative resolution still requires harmful weighted spectral mass realized by the actual stationary MPS preparations with their original supply and parent-gap constraints. No count pinching, frame resampling, assumed unitary covariance of angle shifts, or renormalization of sector spectra is used in this section.

### 83.7. Sources, attribution, and verification boundary

The physical model, gap, original denominators, risk comparison, finite-support theorems, trace estimate (81.3), and range obstruction are reused from the pinned base and continuation. The Fourier calculation, transfer (83.9), weighted deletion (83.12), energy modulus (83.15), and full-support application are the derivations recorded in the 9 December 2026 proof *The original stationary MPS floor: a uniform trace-norm transfer and weighted spectral cutoff, with the arbitrary-prior band still open*, retained at `mps/runner/f4d865d274128958d61c1c0b/attempt-1/proof.txt` in the research workspace, SHA-256 `de393ee056c195daade0d088cbbf1ff96e56e2d117cff598d576fd184970b049`. They are classified here as `repo-derived` relative to the pinned material, with no literature-priority claim.

| Original source | Exact use and limitation |
| --- | --- |
| [Pinned base volume][83-base], §§1, 13–15, 45–48 and 60–67; [pinned Continuation I][83-cont], §§68–82 | `repo-derived`: the precise physical experiment and prior conventions, parent-gap input, original spectral quantities, actual collective POVM comparison, and the existing resolved regimes and open boundary. |
| Milán Mosonyi, Zsombor Szilágyi and Mihály Weiner, *On the error exponents of binary state discrimination with composite hypotheses*, [arXiv:2011.04645v2, Theorem IV.15 and proof][83-msw], [DOI:10.1109/TIT.2021.3125683][83-msw-doi] | `literature-attested`: equality with the worst pairwise exponent for finite collections of pure states in the paper's tensor-power setting. The proof uses a fixed finite within-class Gram converging to the identity, so its least eigenvalue is eventually greater than $1/2$. This does not provide a uniform bound for refining continuous physical frame supports. |
| Ke Li, *Discriminating quantum states: the multiple Chernoff distance*, [arXiv:1508.06624, Theorem 2, equation (4)][83-li], [DOI:10.1214/16-AOS1436][83-li-doi] | `literature-attested`: a finite-dimensional positive-matrix discrimination upper bound using weighted spectral overlaps and an explicit factor depending on the number of hypotheses and distinct eigenspaces. It does not estimate those overlaps for the present continuous stationary MPS mixtures, and is not a source for (83.9). |

The originating proof records scoped read-only checks of `Library/Quantum/montanaro2007distinguishability.md`, `D5/S3/Quantum/Algebra/StationaryGramRank.lean`, `D5/S3/Combinatorics/Graph/LegalWords/ConditionalBornFisher.lean`, and `D5/S3/Estimation/ErrorExponents/ChernoffInformationZeroCriterion.lean`, together with a local continuous-functional-calculus search. These checks supplied background rather than a theorem closing (83.32); they are not an exhaustive literature or priority search. The retained original-paper excerpts support the precise finite-collection and weighted-spectral statements in the table.

The accompanying `replay.py` and `verification.json` in the originating attempt record 8,798 finite algebraic and numerical checks, including Fourier/filter identities, random-matrix perturbations, spectral cutoffs, actual stationary paths and mixtures, and the grouped physical POVM. Those reported checks are corroboration, not certified asymptotic enclosures or a replacement for the proofs. This append preparation read that record; it does not claim a new replay, build, kernel check, or independent multi-agent audit. The originating proof and this publication draft were prepared sequentially by Codex workers; no Pro or additional review seat is claimed. The publication worker directly checked the displayed constants, the source scope and author metadata, and the consistency with the pinned definitions. The writing context is the pinned `theory-volume-template` skill. Only the worker-owned append artifact and completion metadata are produced here; published manuscript bytes and repository ledgers are untouched.

[83-pin]: https://github.com/the-omega-institute/trureturing-source-theories/tree/4ac33f90dc6e7f317649cd1e5aa228f3fd7e11cd
[83-base]: https://github.com/the-omega-institute/trureturing-source-theories/blob/4ac33f90dc6e7f317649cd1e5aa228f3fd7e11cd/docs/develop/theory/STATIONARY_EDGE_MPS_SEGMENTED_MEASUREMENTS.md
[83-cont]: https://github.com/the-omega-institute/trureturing-source-theories/blob/4ac33f90dc6e7f317649cd1e5aa228f3fd7e11cd/docs/develop/theory/STATIONARY_EDGE_MPS_SEGMENTED_MEASUREMENTS_CONTINUATION_I.md
[83-msw]: https://arxiv.org/html/2011.04645v2
[83-msw-doi]: https://doi.org/10.1109/TIT.2021.3125683
[83-li]: https://arxiv.org/html/1508.06624
[83-li-doi]: https://doi.org/10.1214/16-AOS1436

## 追加锚（本行以下为增补区）

## 84. Positive physical analytic quadrature and the unavoidable full-Gram barrier

This append extends the approximation and conditioning discussion of §83.6 at Theory commit [`a7b3339f93a21346679b419a6676164d15fba675`][84-pin]. It proves quadratic complex growth with an $r^2$ constant, positive exponentially accurate physical quadrature with $O(T)$ nodes for every Borel prior, a matching linear node requirement for fixed physical Haar priors, and exponential ill-conditioning of actual linear-size node Grams. The Haar lower bound concerns unnormalized eigenvalues with their original physical weights. The obstruction concerns a method requiring the inverse of the full node Gram; it is not a physical counterexample to the original floor assertion. Existing statements retain their hypotheses. The general fixed-Borel intermediate band, including general fixed Haar at prescribed contrast, remains open. All proofs below are ordinary mathematical proofs.

### 84.1. Physical quantities and exact scope

Retain [base §1][84-base] and (83.1)–(83.4). Put

$$
\begin{gathered}
r=\frac1{75},\qquad a=\frac{24}{25},\qquad b=\frac{79}{75},\qquad
P=\frac{\mathbf1\mathbf1^{\mathsf T}}3,\qquad Q=I-P,\\
u_t=u\cos t+v\sin t,\qquad v_t=-u\sin t+v\cos t,\\
M_\delta(t)=P+rQ+r(u_tv_t^{\mathsf T}+\delta v_tu_t^{\mathsf T}),
\qquad 0\le\delta\le1.
\end{gathered}
\tag{84.1}
$$

Here $(u,v)$ is an ordered orthonormal frame of $\mathbf1^\perp$. A physical orientation circle is a circle of distinct matrices, of angular period $\pi$. Both orientations are allowed; at $\delta=1$ merge duplicate orientation labels before defining physical measures. The two hypotheses have $\delta=0,h$ for fixed $h\in(0,1]$. All entries are in $[a/3,b/3]$. The tensors remain $\sqrt{M_{ij}}\,|i\rangle\langle j|$ with column transitions. Their length-one injectivity and parent-gap lower bound $41/81$ are reused physical inputs from base §1, valid for every node below.

A true supply has positive integer lengths $\ell_1,\ldots,\ell_B$, total $T$. One frame is shared throughout all its blocks; the two hypothesis priors are independent. For the original endpoint tuple $z=((i_b,j_b))_b$, write

$$
\begin{aligned}
v_z(t)[\omega]&=3^{-B/2}\prod_{\text{edges of }\omega}
\sqrt{M_\delta(t)_{x_kx_{k-1}}},
&\rho_\delta(t)&=\bigoplus_zv_z(t)v_z(t)^{\mathsf T},\\
p_z(t)&=\|v_z(t)\|^2=3^{-B}\prod_b(M_\delta(t)^{\ell_b})_{i_bj_b},
&\sum_zp_z(t)&=1,\qquad p_z(t)\ge(a/9)^B.
\end{aligned}
\tag{84.2}
$$

Indeed every positive power of a column-stochastic matrix with entries at least $a/3$ again has entries at least $a/3$. There is exactly one stationary factor $1/3$ per true block. No artificial window boundary is a new preparation.

For $A=\int\rho_0\,d\pi_0$ and $C=\int\rho_h\,d\pi_1$, retain the original positive eigenpairs $(\lambda_{z,i},a_{z,i})$, $(\mu_{z,j},c_{z,j})$, including endpoint masses and prior weights. Thus

$$
\begin{aligned}
F_{A,C}(q)&=\sum_{z,i,j}\frac{q^2\lambda_{z,i}\mu_{z,j}
|\langle a_{z,i},c_{z,j}\rangle|^2}{(\lambda_{z,i}+\mu_{z,j}+q)^2},\\
K_{A,C}&=\sum_{z,i,j}\frac{\lambda_{z,i}\mu_{z,j}
|\langle a_{z,i},c_{z,j}\rangle|^2}{\lambda_{z,i}+\mu_{z,j}},\\
G(M,N)_{ij}&=\sqrt{M_{ij}N_{ij}},\qquad
e(M,N)=-2\log\rho(G(M,N)),\qquad
E=E_{\rm pair}(h)=\min_{\mathcal M_0\times\mathcal M_h}e(M,N)>0.
\end{aligned}
\tag{84.3}
$$

The scalar $q>0$ is common to all sectors; zero eigenvalues contribute zero. Here $\rho(G)$ denotes the Perron root. Every auxiliary atomic mixture uses the same tensors and true blocks, with one frame per entire supplied state. Logarithms are natural.

### 84.2. Quadratic complex growth with the stationary normalization

**Theorem 84.1 (Physical strip estimate).** Define

$$
k_\delta=\frac{r^2(1+\delta)^2\sinh(2)^2}{2a}.
$$

The positive-real entry square roots extend holomorphically to a neighborhood of $|\operatorname{Im}t|\le1$. In the holomorphic extension use transpose, not adjoint, in $\rho_\delta$. For real $t$ and $|y|\le1$,

$$
\sum_z\|v_z(t+iy)\|^2\le e^{k_\delta Ty^2},\qquad
\|\rho_\delta(t+iy)\|_1\le e^{k_\delta Ty^2}.
\tag{84.4}
$$

**Proof.** Set $S_t=u_tv_t^{\mathsf T}+v_tu_t^{\mathsf T}$ and $D_t=v_tv_t^{\mathsf T}-u_tu_t^{\mathsf T}$ for real $t$. Both satisfy $S_t^{\mathsf T}S_t=D_t^{\mathsf T}D_t=Q$, so their squared column norms are $2/3$. The symmetric rotating and constant skew parts give exactly

$$
\begin{aligned}
\operatorname{Re}M_\delta(t+iy)
&=M_\delta(t)+\frac{r(1+\delta)}2(\cosh(2y)-1)S_t,\\
\operatorname{Im}M_\delta(t+iy)
&=\frac{r(1+\delta)}2\sinh(2y)D_t.
\end{aligned}
\tag{84.5}
$$

Every entry of $S_t$ has absolute value at most $2/3$. Since $\cosh(2)<4$ and $\delta\le1$, the real displacement is less than $2r<a/6$. Hence $\operatorname{Re}M_{ij}\ge a/6$ on the strip. The principal entry square roots are therefore holomorphic and $\pi$-periodic, agreeing with the positive physical roots on the real line. Column sums of $M$, and hence of its real part, are one.

For $x>0$, $\sqrt{x^2+z^2}\le x+z^2/(2x)$. Consequently every column satisfies

$$
\begin{aligned}
\sum_i|M_\delta(t+iy)_{ij}|
&\le1+\frac3a\sum_i(\operatorname{Im}M_\delta(t+iy)_{ij})^2\\
&=1+\frac{r^2(1+\delta)^2\sinh(2y)^2}{2a}
\le e^{k_\delta y^2},
\end{aligned}
\tag{84.6}
$$

using $\sinh(2|y|)\le |y|\sinh(2)$ for $|y|\le1$. For the entrywise modulus $R=|M_\delta(t+iy)|$, exact summation over all legal paths and all true endpoints yields

$$
\sum_z\|v_z(t+iy)\|^2
=\prod_b\left[\frac13\mathbf1^{\mathsf T}R^{\ell_b}\mathbf1\right]
\le e^{k_\delta Ty^2}.
\tag{84.7}
$$

For a complex vector $w$, the nuclear norm of $ww^{\mathsf T}$ is $\|w\|^2$. Applying this to the direct sum proves the second inequality in (84.4). No endpoint sector was normalized. $\square$

Column stochasticity cancels the first-order complex displacement. The resulting constant is proportional to $r^2$, with no linear $|y|$ term; optimality of $k_\delta$ is not asserted.

### 84.3. Positive physical quadrature for every Borel prior

**Theorem 84.2 (Exponential trace accuracy with linearly many nodes).** Let $\pi$ be any Borel probability measure on one physical circle. For every integer $n\ge0$, there are at most $2n+1$ nodes in $\operatorname{supp}\pi$ and strictly positive weights summing to one, after deleting zero weights, whose actual physical mixture $A_n$ satisfies, simultaneously for every $0<y\le1$,

$$
\left\|\int\rho_\delta(t)\,d\pi(t)-A_n\right\|_1
\le\frac{4e^{k_\delta Ty^2-2(n+1)y}}{1-e^{-2y}}.
\tag{84.8}
$$

For both physical orientations, construct the quadratures conditionally on each component of positive mass and restore its original mass. There are at most $2(2n+1)$ nodes per hypothesis and the same error bound. At $\delta=1$ work on the merged physical circle. The estimate is uniform in every true supply: it requires no restriction on $B$, the longest block, prior density, or support entropy.

**Proof.** The operator Fourier coefficients on the period-$\pi$ circle are

$$
R_k=\frac1\pi\int_0^\pi\rho_\delta(t)e^{-2ikt}\,dt.
$$

For $k>0$ shift the contour downward, and for $k<0$ upward. Holomorphy, periodicity and (84.4) give $\|R_k\|_1\le e^{k_\delta Ty^2-2|k|y}$. Absolute convergence then gives, for $P_n(t)=\sum_{|k|\le n}R_ke^{2ikt}$,

$$
\sup_t\|\rho_\delta(t)-P_n(t)\|_1
\le\frac{2e^{k_\delta Ty^2-2(n+1)y}}{1-e^{-2y}}.
\tag{84.9}
$$

The mean of the moment curve $(\cos2t,\sin2t,\ldots,\cos2nt,\sin2nt)\in\mathbb R^{2n}$ belongs to the convex hull of its compact support image. Carathéodory's theorem gives at most $2n+1$ support nodes with nonnegative weights summing to one and matching all these moments. For $n=0$, any support point suffices. Delete zero weights. The integrals of $P_n$ cancel exactly. The original probability measure and the positive atomic probability measure each contribute one remainder (84.9), proving (84.8). Restoring the original component masses cannot increase this error. $\square$

For every fixed $\alpha>0$ and fixed $y\in(0,1]$, it suffices to take

$$
n+1\ge\frac{\alpha+k_\delta y^2}{2y}T
+\frac1{2y}\log\frac4{1-e^{-2y}}
\tag{84.10}
$$

to make the trace error at most $e^{-\alpha T}$. The choice $y=\min(1,\sqrt{\alpha/k_\delta})$ gives the following sufficient leading coefficient of $T$ in $n$:

$$
\begin{cases}
\sqrt{k_\delta\alpha},&0<\alpha\le k_\delta,\\
(\alpha+k_\delta)/2,&\alpha\ge k_\delta.
\end{cases}
\tag{84.11}
$$

The original prior is neither shrunk nor moved. Its auxiliary quadrature may depend on $T$ and can be chosen by its moment conditions independently of the individual block lengths. For independent hypothesis priors use their independent quadratures. If both trace errors are at most $e^{-\alpha T}$, Theorem 83.2 gives for the original common floor

$$
|F_{A,C}(q)-F_{A_n,C_n}(q)|\le\frac2{\mathrm e}q e^{-\alpha T}.
\tag{84.12}
$$

Thus $\alpha=E$ suffices to transfer a suitable approximating floor upper bound to the target exponent $E+s$. Theorem 84.2 supplies the accuracy, not the missing weighted cross-spectrum estimate.

### 84.4. Actual Haar-sector eigenvalues with their original weights

Use physical vertices $0,1,2$ and the genuine frame

$$
u=\frac{(1,-1,0)}{\sqrt2},\qquad v=\frac{(1,1,-2)}{\sqrt6}.
$$

The legal three-edge $0$-to-$0$ loops $w_0=(0,0,0,0)$ and $w_1=(0,1,0,0)$ have amplitude ratio

$$
g_\delta(t)=\frac{\sqrt{M_\delta(t)_{10}M_\delta(t)_{01}}}{M_\delta(t)_{00}}.
$$

At zero, $M'_{00}=-r(1+\delta)/3$ and $M'_{10}=M'_{01}=2r(1+\delta)/3$, whence

$$
(\log g_\delta)'(0)=\frac{r(1+\delta)}3
\left(\frac1{M_{10}}+\frac1{M_{01}}+\frac1{M_{00}}\right)>0.
\tag{84.13}
$$

By continuity and compactness in $\delta\in[0,1]$, choose uniform $\tau_0>0$ and $0<c_g\le L_g<\infty$ with $c_g\le g_\delta'(t)\le L_g$ on $|t|\le\tau_0$. Also $0<g_\delta(t)\le b/a$ on the real circle. For $0<\tau\le\tau_0$ write

$$
I_\tau=g_\delta([-\tau,\tau])=[x_c-d,x_c+d],\qquad
c_g\tau\le d\le L_g\tau,\qquad |x_c|\le b/a.
\tag{84.14}
$$

**Theorem 84.3 (Weighted lower bound in an original endpoint sector).** Let $H_\delta$ be uniform angular probability on this circle, or the full physical Haar prior obtained from normalized Haar on $O(2)$ and pushed to distinct matrices. Let $A_\delta=\int\rho_\delta\,dH_\delta$. In the original endpoint sector $z=((0,0),\ldots,(0,0))$, for $B\le T/12$ and integer $0\le m\le T/6$,

$$
\lambda_{m+1}(A_{\delta,z})
\ge\exp\left[-C\left\{B+(m+1)\log\frac{\mathrm eT}{m+1}+\log(T+1)\right\}\right].
\tag{84.15}
$$

Eigenvalues are in decreasing order. These are the unnormalized original sector eigenvalues, including the actual stationary and prior masses. The constant $C$ is independent of the supply, $T,B,m$, and can be uniform over $\delta\in[0,1]$. For a fixed mixture of uniform component measures with arbitrary positive component weights, the same conclusion holds with $C$ allowed to depend on those weights.

**Proof.** First allocate only actual windows. Since

$$
\sum_b\lfloor\ell_b/3\rfloor\ge(T-2B)/3\ge5T/18,
$$

choose integers $k_b\ge0$ with $3k_b\le\ell_b$ and $\sum_bk_b=m$. Place these $m$ consecutive three-edge windows at the starts of the corresponding true blocks. The remaining suffix lengths are $L_b=\ell_b-3k_b$.

Fix a global order of the selected windows. For $j=0,\ldots,m$, let $\Omega_j$ consist of paths using $w_1$ in the first $j$ windows and $w_0$ in the others; all suffix paths from $0$ to $0$ are free. These path sets are disjoint. Put

$$
M_*=M_\delta(0),\qquad Z_*=\prod_b(M_*^{L_b})_{00}>0.
$$

On $\Omega_j$, take the vector $b_j$ whose coordinates are the reference suffix amplitude products divided by $\sqrt{Z_*}$. Copy the same suffix vector between the different $\Omega_j$. Thus the $b_j$ are nonnegative orthonormal vectors in this actual endpoint sector. Direct legal-path summation gives exactly

$$
\begin{aligned}
\langle b_j,v_z(t)\rangle&=S(t)g_\delta(t)^j,\\
S(t)&=3^{-B/2}M_\delta(t)_{00}^{3m/2}
\frac{\prod_b(G(M_\delta(t),M_*)^{L_b})_{00}}{\sqrt{Z_*}}.
\end{aligned}
\tag{84.16}
$$

Zeroth powers are the identity, so the formula includes $L_b=0$ and $m=0$. In particular no stationary factor is introduced or removed at a selected window boundary.

Next bound the positive weight. For scalar entries $p,q\in[a/3,b/3]$, set $x=(p-q)/(p+q)$. Then $|x|<1/2$ and

$$
-\log\frac{2\sqrt{pq}}{p+q}
=-\tfrac12\log(1-x^2)\le x^2
\le\frac9{4a^2}(p-q)^2.
$$

Writing $C_F=9/(4a^2)$ and $\overline M=(M+M_*)/2$, we obtain entrywise

$$
G(M,M_*)\ge e^{-C_F\|M-M_*\|_F^2}\overline M.
$$

The matrix $\overline M$ is column stochastic with entries at least $a/3$. Its positive powers have $00$ entry at least $a/3$, while the zeroth power has that entry one. Also $Z_*\le1$. Positivity of multiplication and (84.16) therefore give, for $|t|\le\tau$,

$$
\begin{aligned}
S(t)^2&\ge3^{-B}(a/3)^{3m+2B}
 e^{-2C_FT\|M_\delta(t)-M_*\|_F^2}\\
&\ge3^{-B}(a/3)^{3m+2B}e^{-D_\delta T\tau^2},
\qquad D_\delta=\frac{9r^2(1+\delta)^2}{a^2}.
\end{aligned}
\tag{84.17}
$$

The last step uses $\|M_\delta'(t)\|_F=\sqrt2r(1+\delta)$. This pays $O(m)$ for selected windows, $O(B)$ for true endpoints and $O(T\tau^2)$ for displacement, without fixing every suffix path.

We need a scalar moment estimate, with its conditioning dependence. For $I=[x_c-d,x_c+d]$, $d>0$, set $H=3\max(1,(1+|x_c|)/d)$. For real or complex coefficients,

$$
\int_I\left|\sum_{j=0}^mc_jx^j\right|^2dx
\ge\frac{2d}{(m+1)(2m+1)}H^{-2m}\sum_{j=0}^m|c_j|^2.
\tag{84.18}
$$

To prove this, use Legendre polynomials $P_j$ with squared $L^2(-1,1)$ norm $2/(2j+1)$. Their recurrence bounds the sum of absolute coefficients by $3^j$: with bases $j=0,1$, the next sum is at most $2\cdot3^j+3^{j-1}\le3^{j+1}$. Thus the coefficient $\ell^1$ norm of the orthonormal polynomial

$$
q_j(x)=\sqrt{\frac{2j+1}{2d}}\,P_j((x-x_c)/d)
$$

is at most $\sqrt{(2j+1)/(2d)}H^j$. Expand the polynomial in the $q_j$ basis. Cauchy–Schwarz bounds its coefficient $\ell^2$ norm squared by its $L^2(I)$ norm squared times

$$
\sum_{j=0}^m\frac{2j+1}{2d}H^{2j}
\le\frac{(m+1)(2m+1)}{2d}H^{2m},
$$

proving (84.18). The Legendre orthogonality and norm follow from Rodrigues' formula by integration by parts; no physical Gram bound is assumed here.

Finally restore the actual prior density. The chosen chart has angular density $w/\pi$. For single-circle Haar $w=1$; for full physical Haar $w=1/2$ before merging and $w=1$ after merging at $\delta=1$. Other components add positive operators. For any unit coefficient vector $c$, let $b(c)=\sum_{j=0}^mc_jb_j$. Equations (84.14), (84.16)–(84.18) and $dt\ge dx/L_g$ give

$$
\begin{aligned}
\langle b(c),A_{\delta,z}b(c)\rangle
&\ge\frac{w}{\pi L_g}\,3^{-B}(a/3)^{3m+2B}
 e^{-D_\delta T\tau^2}
 \frac{2d}{(m+1)(2m+1)}H^{-2m}.
\end{aligned}
\tag{84.19}
$$

This bounds the least eigenvalue of an $(m+1)$-dimensional compression of the original positive operator. Min–max therefore lower-bounds $\lambda_{m+1}(A_{\delta,z})$ by the same expression.

Decrease $\tau_0$ to at most $1/4$ and choose $\tau=\tau_0\sqrt{(m+1)/T}\le\tau_0$. Then $d$ is bounded above and below by fixed positive multiples of $\sqrt{(m+1)/T}$, $H\le C_0\sqrt{T/(m+1)}$, and $T\tau^2=\tau_0^2(m+1)$. Take logarithms of (84.19) and absorb the fixed chart constants, $r$, the polynomial factors and $d$ to obtain (84.15). Uniformity follows from the uniform chart constants and $w\in\{1/2,1\}$. For arbitrary fixed $w>0$, absorb $|\log w|$ into $C$. $\square$

**Corollary 84.4 (Necessary linear complexity for physical Haar approximation).** Suppose $B=o(T)$. If operators $R_T$ have compression of rank at most $m_T=o(T)$ in the sector of Theorem 84.3, then

$$
\|A_\delta-R_T\|_1\ge e^{-o(T)}.
\tag{84.20}
$$

For each fixed $\alpha>0$, an actual positive physical atomic approximation with trace error at most $e^{-\alpha T+o(T)}$ therefore needs at least $c_\alpha T$ nodes eventually, for some $c_\alpha>0$. With Theorem 84.2 this gives matching order $\Theta_\alpha(T)$ for the fixed physical Haar prior, not optimal leading constants or the full error curve.

**Proof.** Compression is trace-norm contractive. A rank-$m$ approximation to a positive operator is at operator-norm distance at least its $(m+1)$st eigenvalue: its restriction to the top $(m+1)$-eigenspace has a nonzero kernel vector. The positive operator sends a unit such vector to a vector of norm at least $\lambda_{m+1}$. Apply (84.15), since $x\log(\mathrm e/x)\to0$ as $x\downarrow0$. This proves (84.20), where the nonnegative $o(T)$ exponent does not assert that the error tends to one. Every mixture of $m_T$ physical atoms has rank at most $m_T$ in each original sector, regardless of weights, spacing or orientation. Failure of an eventual positive linear lower bound would give a subsequence with $m_T/T\to0$, contradicting (84.20). $\square$

**Corollary 84.5 (Linearly many genuinely weighted modes survive cutoff).** For every fixed $\beta>0$ and $B=o(T)$, the same original Haar sector has at least $c_\beta T$ eigenvalues at least $e^{-\beta T}$ eventually, for some $c_\beta>0$.

**Proof.** Choose $0<c_\beta<1/6$ sufficiently small that $Cc_\beta\log(\mathrm e/c_\beta)<\beta/2$ in (84.15), and take $m$ of order $c_\beta T$. The terms $B/T$ and $\log(T+1)/T$ vanish; reducing $c_\beta$ if necessary absorbs integer rounding. $\square$

In particular the cutoff $e^{-(E+\zeta)T}$ of Proposition 83.3 cannot reduce even this actual sector to $o(T)$ rank. This assertion includes genuine lower spectral weights. It gives no cross-hypothesis overlap estimate for the retained modes.

### 84.5. Exponential upper bounds for actual node-Gram eigenvalues

**Theorem 84.6 (Full node-Gram barrier at linear node count).** Fix any original endpoint tuple $z$, a physical orientation circle, and $m\ge2$ real node angles $t_1,\ldots,t_m$ with arbitrary placement. Put

$$
u_j=\frac{v_z(t_j)}{\sqrt{p_z(t_j)}},\qquad
H_{ij}=\langle u_i,u_j\rangle,\qquad n=\lfloor(m-2)/2\rfloor.
$$

These normalizations serve only to define the node Gram. No mixture spectrum or floor denominator is renormalized. For every $0<y\le1$,

$$
\lambda_{\min}(H)\le
\frac{4m(9/a)^B}{(1-e^{-2y})^2}
\exp\{k_\delta Ty^2-4(n+1)y\}.
\tag{84.21}
$$

In particular, if $m/T\to c>0$, $m=O(T)$ and $B=o(T)$, then

$$
\lambda_{\min}(H)\le e^{-J_\delta(c)T+o(T)},\qquad
J_\delta(c)=
\begin{cases}
c^2/k_\delta,&0<c\le k_\delta,\\
2c-k_\delta,&c\ge k_\delta.
\end{cases}
\tag{84.22}
$$

A zero eigenvalue satisfies the bound and has infinite inverse-Gram cost.

**Proof.** From (84.4), the vector Fourier coefficients of $v_z$ are bounded using half the quadratic exponent. The same contour and geometric-series argument as in (84.9) gives its degree-$n$ partial sum $w_n$ with

$$
\sup_t\|v_z(t)-w_n(t)\|
\le\frac2{1-e^{-2y}}e^{k_\delta Ty^2/2-2(n+1)y}.
\tag{84.23}
$$

All $w_n(t)$ lie in a fixed span of dimension at most $2n+1<m$. This holds over the real field: write conjugate Fourier coefficients as real sine/cosine pairs.

Let $U$ have columns $u_j$ and $V$ have columns $w_n(t_j)/\sqrt{p_z(t_j)}$. Since $\operatorname{rank}V<m$, choose a real unit vector $c$ with $Vc=0$. Then

$$
\lambda_{\min}(H)\le\|Uc\|^2
\le\|U-V\|_{\rm HS}^2
\le m(9/a)^B\left(\sup_t\|v_z(t)-w_n(t)\|\right)^2.
$$

Here the last inequality is precisely the original mass lower bound (84.2). Equation (84.23) proves (84.21). Since $4(n+1)=2m+O(1)$, choose $y=\min(c/k_\delta,1)$ to obtain (84.22). If merely $\liminf m/T>0$ and $m=O(T)$, a sufficiently small fixed $y>0$ similarly gives a strictly negative exponential rate. $\square$

For total $m=\Theta(T)$ nodes on two physical orientation circles, one circle contains linearly many nodes. Its Gram is a principal submatrix, and the least eigenvalue of the full Gram is no greater. Thus the same exponential obstruction holds. Merge duplicate physical labels first at $h=1$. Superlinear node counts do not help: select a linear-size principal submatrix and apply interlacing, or use exact singularity when present.

**Corollary 84.7 (Scope of the inverse-Gram obstruction).** For fixed physical Haar, $B=o(T)$ and every fixed $\alpha>0$, no positive physical atomic approximation can simultaneously have trace error at most $e^{-\alpha T+o(T)}$ and a subexponential inverse of its full normalized path Gram in an original endpoint sector.

**Proof.** Corollary 84.4 forces a positive linear node count. Restrict to one orientation and, if necessary, a linear-size subset, and apply Theorem 84.6 and principal-submatrix interlacing. The least Gram eigenvalue is exponentially small, or zero. $\square$

The obstruction uses actual uniformly gapped physical states, shared frames and true blocks. It strengthens a rank-only abstract diagnostic by combining weighted eigenvalue lower bounds in an actual sector with a conditioning upper bound for actual path vectors. It excludes this full inverse-Gram route. A weighted or regularized argument may still work: spectral weights can compensate small Gram modes, and Corollary 84.5 alone does not identify cross-hypothesis overlap of the surviving modes. No harmful common weighted mode has been constructed.

### 84.6. Consequences for the original floor and the open fixed-Borel band

For the original quantities (84.3),

$$
F_{A,C}(q)\le\frac q4K_{A,C}.
\tag{84.24}
$$

Indeed, for $x=\lambda+\mu>0$, $(x+q)^2\ge4xq$; apply this termwise. Proposition 83.5 supplies the actual grouped real binary POVM, with $S=A+C$ and $\Pi$ the support projection of $S$,

$$
\begin{gathered}
P_0=S^{-1/2}AS^{-1/2}+(I-\Pi),\qquad P_1=S^{-1/2}CS^{-1/2},\\
\tfrac12K_{A,C}\le R_{\rm Bayes}^*(A,C)
\le R_{\rm Bayes}(P_0,P_1)\le4K_{A,C},
\end{gathered}
\tag{84.25}
$$

where the inverse is zero on the kernel. Consequently an upper bound of exponent $E$ for physical Bayes risk would imply the requested floor upper bound through $K\le2R_{\rm Bayes}^*$ and (84.24). The present approximation and Gram theorems establish neither that energy/risk estimate nor its physical attainment for a general fixed-Haar pair.

For fixed independent priors with exact compact supports $K_0,K_1$, put $e_K=\min_{K_0\times K_1}e$. The Perron lower bound of Lemma 83.6, integrated over fixed positive-mass relative neighborhoods of an attaining pair, gives, for every $\xi>0$,

$$
\operatorname{Tr}(A_TC_T)\ge c_\xi\kappa_0^B e^{-(e_K+\xi)T},
\qquad c_\xi>0,\qquad \kappa_0=\frac{a^4}{9b^2}.
\tag{84.26}
$$

Positivity and independence justify this integral of physical pair overlaps. Since the original eigenvalues are at most one, their floor denominators are at most $9$ when $q\le1$. Thus

$$
F_{A_T,C_T}(e^{-sT})\ge\frac{c_\xi\kappa_0^B}{9}
e^{-(e_K+\xi+2s)T}\qquad(s\ge0).
\tag{84.27}
$$

For $B=o(T)$ this implies the lower exponent $F\ge e^{-(e_K+2s)T-o(T)}$ in the sense of (81.6), first taking $T\to\infty$ and then $\xi\downarrow0$. It is compatible with every result above and supplies no missing upper estimate.

The original question remains whether, for every prescribed fixed $h\in(0,1]$, every pair of fixed independent allowed Borel priors and every true-supply sequence with $B=o(T)$,

$$
F_{A_T,C_T}(e^{-sT})\le
\exp[-(E_{\rm pair}(h)+s)T+o(T)],\qquad 0<s<E_{\rm pair}(h),
\tag{84.28}
$$

with the required uniform remainder and physical attainment. Theorem 84.2 resolves the positive approximation problem uniformly in the supply, while (84.12) transfers any suitable approximant bound. The remaining task is control of the retained weighted physical cross spectrum with the original denominators.

The exact compression of §83.3 has $d_T\le9^B\binom{T+8}{8}$ and $\log d_T=o(T)$ when $B=o(T)$. Its cutoff at $\eta=e^{-(E+\zeta)T}$ discards total trace at most $2d_T\eta$, with floor cost at most $q/4$ times that trace. Corollary 84.5 shows that genuinely weighted linear rank can remain; Theorem 84.6 does not estimate its cross-hypothesis overlaps. The small-contrast theorem, the other resolved subintervals, §§68–81 under their stated quantitative hypotheses, and Theorem 83.7 for $T$-dependent full-support priors retain their scopes. Neither fixed Haar in general nor the remaining fixed-Borel band is settled or refuted here. No count pinching, frame resampling, assumed unitary covariance, or sector renormalization replaces this problem.

### 84.7. Literature, attribution and verification boundary

The quantitative derivations above are recorded in the 9 December 2026 proof *Physical analytic quadrature and its unavoidable Gram barrier*, research-workspace path `mps/runner/6b184d3203cdb57e9e19f9a9/attempt-1/proof.txt`, SHA-256 `3ab5dd2ddf3d1c2f352f604400d5f9abc215946211cb04bad7409f3d8d34096b`. This section is its publication exposition. The physical model, gap and original spectral quantities are reused from the pinned volumes; Theorems 84.1–84.3 and 84.6 and their consequences are classified as `repo-derived` relative to those definitions and standard Fourier, convexity and orthogonal-polynomial facts. No worldwide novelty or literature-priority claim is made.

| Source | Precise use and application boundary |
| --- | --- |
| [Pinned base volume][84-base], especially §§1, 13–15 and 45; [pinned Continuation I][84-cont], §§74, 78–83 | `repo-derived`: physical tensors, uniform parent-gap input, shared-frame true supply, original stationary factors and floor denominators; Theorem 83.2 transfers trace error, Proposition 83.3 deletes weighted tails, and Proposition 83.5 constructs the actual collective POVM. These inputs do not supply the new Haar-sector lower bound or close (84.28). |
| Christian Bayer and Josef Teichmann, *The proof of Tchakaloff's theorem*, Proc. Amer. Math. Soc. **134** (2006), 3035–3040, [arXiv:math/0502473v2, Corollary 2 and Remark 2, pp. 3–4][84-bt], [DOI:10.1090/S0002-9939-06-08249-9][84-bt-doi] | `literature-attested`: positive finite moment representation using actual point evaluations, including mass as a constant moment. The explicit $2n+1$ support bound here follows directly from Carathéodory in $\mathbb R^{2n}$. This source does not prove physical strip growth, linear node necessity or node-Gram conditioning for this experiment. |
| Milán Mosonyi, Zsombor Szilágyi and Mihály Weiner, *On the error exponents of binary state discrimination with composite hypotheses*, [arXiv:2011.04645v2, Theorem IV.15 and proof][84-msw], [DOI:10.1109/TIT.2021.3125683][84-msw-doi] | `literature-attested`: finite collections of pure states in the tensor-power setting. Its fixed finite within-class tensor-power Gram tends to the identity, with smallest eigenvalue eventually above $1/2$. That conditioning step is not uniform for refining physical quadratures; Theorem 84.6 proves an obstruction to that extension, without contradicting the cited theorem. |
| Ke Li, *Discriminating quantum states: the multiple Chernoff distance*, [arXiv:1508.06624v2, Theorem 2, equation (4)][84-li], [DOI:10.1214/16-AOS1436][84-li-doi] | `literature-attested`: for finite positive matrices $A_i=\sum_k\lambda_{ik}Q_{ik}$, a discrimination bound involving $\sum\min(\lambda_{ik},\lambda_{jl})\operatorname{Tr}(Q_{ik}Q_{jl})$. Its prefactor is less than $10(R-1)^2T_{\rm eig}^2$, where $R$ is the number of hypotheses and $T_{\rm eig}$ the maximum number of distinct eigenvalues per hypothesis, not the supplied edge count $T$. It uses weighted overlaps and does not estimate them for these circle mixtures. |
| Chenghua Liu and Qisheng Wang, *Quantum Composite Hypothesis Testing with Small Error*, [arXiv:2611.39646v1, posted 29 November 2026, Theorem 1.1 and trigonometric-query-family discussion][84-lw] | `literature-attested` only within its stated quantum-query model: specified trigonometrically linear one-parameter unitary oracle families and measurable parameter sets, including the alternative-set measure condition. No reduction of stationary-MPS angle shifts to that oracle action was established. This is polynomial/Remez background, not evidence of a counterexample to (84.28). |

The originating attempt records read-only retrieval of these primary sources on 2026-12-09 in `literature-evidence.txt`, SHA-256 `f0798b0a79caf89a5190b3f0c2a69a74cd12c0f6417a3a67a766acfce66582d7`. That file retains URLs, retrieved-content hashes and bounded excerpts. Its limited arXiv query and relevance checks are not an exhaustive search. This publication preparation read that evidence; it does not claim fresh retrieval of those primary sources.

The originating library search inspected `D5/S3/Analytic/Convexity/MeasurableFiniteMoments.lean`: `integral_mem_convexHull` and `finite_moments_probability` supply finite positive moment representations, but their interface does not itself assert the numerical $2n+1$ bound. It also inspected `stationary_gram_rank_lower_bound` in `D5/S3/Quantum/Algebra/StationaryGramRank.lean` (a rank result under its occupation recurrence), `conditional_fisher_stationary_remainder` in `D5/S3/Combinatorics/Graph/LegalWords/ConditionalBornFisher.lean` (a two-state conditional-law Fisher decomposition), and `same_law_iff_chernoff_information_zero` in `D5/S3/Estimation/ErrorExponents/ChernoffInformationZeroCriterion.lean` (a finite classical-law criterion). None is a compiled application proving the present weighted MPS estimate. The Bayer–Teichmann and Ashley Montanaro citation notes were background; Montanaro's *On the Distinguishability of Random Quantum States*, [§2.2, equation (8)][84-mont], [DOI:10.1007/s00220-007-0221-7][84-mont-doi], concerns square-root-measurement bounds, not the Haar-sector or full-Gram theorems here.

At source intake, Theory HEAD was directly verified at the requested pin. The shared checkouts subsequently advanced during this read-only preparation; the manuscript, repository instructions and writing-skill inputs were rechecked directly against the exact pinned Git objects and remained byte-identical. No checkout change was made by this worker. The base and continuation file blobs are respectively `2e0f0df8a056cc830d4134b79f863ba555f81efd` and `3b25a016d99fae9b68243d230cbc1262838c6736`, equal to that commit. The originating `source_manifest.json`, SHA-256 `59aed151ebe77a82ee773355a8d7a85b69103f4f197580bdc2cf4cd0e60cfbaa`, separately records a main-library checkout limitation: requested main pin `aab1c2a8a9fb3dd95bdeb6813c0f3f41bd5364bf`, observed main HEAD `5cc46f8a76a46d47594d764a08d39e86d133ae53`. Its exact diff comprised five added PackingExpansion-related files, excluded from use; directly used main files had current blobs equal to the requested pin. This is pinned content evidence, not a claim that the two main HEADs matched.

The originating `verify.py` and `verification.json` report 152 small floating-point check groups for complex column bounds and stationary path trace identities, the exact legal-loop probe on two small supplies, low-degree Legendre bounds and a small physical node-Gram bound. The largest true supply had $T=6$; the largest path-coordinate count was 243, the maximum column-bound excess was zero, and the maximum loop-probe relative error was $6.205509110785911\times10^{-16}$. These corroborate algebra and normalization, without certifying asymptotic estimates or computing the continuum floor exponent. The all-$T$ conclusions rest on the proofs. This publication preparation read the record and checked the displayed constants and scopes; it does not claim a new numerical replay, Lean/kernel verification, independent multi-agent audit, Pro participation or official acceptance.

The originating proof and this exposition were prepared sequentially by Codex workers. The writing context is the pinned `theory-volume-template` skill, blob `5b5d7b02ae0065c773c58d8dc74e3e038002e88e`, with its append skeleton, blob `9a01d6cc526aa46e1fb8c01050ccd02049d08049`. Only this runner attempt's append artifact and completion metadata are written. No published manuscript or ledger is modified, and no ingestion, repository integration, build or new worktree is claimed. No worktree or download scratch was created for this publication preparation; the durable append and completion evidence are retained in its attempt directory.

[84-pin]: https://github.com/the-omega-institute/trureturing-source-theories/tree/a7b3339f93a21346679b419a6676164d15fba675
[84-base]: https://github.com/the-omega-institute/trureturing-source-theories/blob/a7b3339f93a21346679b419a6676164d15fba675/docs/develop/theory/STATIONARY_EDGE_MPS_SEGMENTED_MEASUREMENTS.md
[84-cont]: https://github.com/the-omega-institute/trureturing-source-theories/blob/a7b3339f93a21346679b419a6676164d15fba675/docs/develop/theory/STATIONARY_EDGE_MPS_SEGMENTED_MEASUREMENTS_CONTINUATION_I.md
[84-bt]: https://arxiv.org/pdf/math/0502473v2
[84-bt-doi]: https://doi.org/10.1090/S0002-9939-06-08249-9
[84-msw]: https://arxiv.org/html/2011.04645v2
[84-msw-doi]: https://doi.org/10.1109/TIT.2021.3125683
[84-li]: https://arxiv.org/html/1508.06624v2
[84-li-doi]: https://doi.org/10.1214/16-AOS1436
[84-lw]: https://arxiv.org/html/2611.39646v1
[84-mont]: https://arxiv.org/abs/quant-ph/0607011
[84-mont-doi]: https://doi.org/10.1007/s00220-007-0221-7

## 追加锚（本行以下为增补区）

## 85. Weighted physical Fourier ridge tests with squared amplitude tails

This section extends §84 at Theory commit [`2a7dc0efbbdac101344b051f97e7da7bd1f851d3`][85-pin]. It constructs a real collective effect on the original preparation and gives a sufficient, explicitly weighted criterion for attaining the pair exponent. It does not establish that criterion for general fixed priors or settle (84.28). Existing statements retain their hypotheses.

### 85.1. Physical Fourier columns with the original prior weights

Retain (84.1)–(84.3): $\delta_0=0$, $\delta_1=h\in(0,1]$, both physical orientations, and the merged alternative circle at $h=1$. The tensors are $\sqrt{M_{ij}}\,|i\rangle\langle j|$ with column transitions; the length-one injectivity and parent-gap lower bound $41/81$ remain the inputs of [base §1][85-base]. Every true block length is positive, $T=\sum_b\ell_b$, and one frame is shared throughout the true supply. Let $\nu_{i,o}$ be the restriction of the original class-$i$ prior to component $o$, with mass $w_{i,o}$ and $\sum_o w_{i,o}=1$. Atoms, singular measures and zero component masses are allowed. In the original endpoint sector $z=((i_b,j_b))_b$,

$$
\begin{aligned}
v_{i,o,z}(t)[\omega]&=3^{-B/2}\prod_{\text{edges of }\omega}
\sqrt{M_{\delta_i,o}(t)_{x_kx_{k-1}}},\\
\|v_{i,o,z}(t)\|^2&=3^{-B}\prod_b
\bigl(M_{\delta_i,o}(t)^{\ell_b}\bigr)_{i_bj_b},\\
A_i&=\bigoplus_z\sum_o\int v_{i,o,z}(t)v_{i,o,z}(t)^{\mathsf T}\,d\nu_{i,o}(t).
\end{aligned}
\tag{85.1}
$$

Thus $\operatorname{Tr}A_i=1$. No bridge or endpoint sector is normalized. For integers $n_i\ge0$, define the physical vector coefficients and their partial sums by

$$
\widehat v_{i,o,z,k}=\frac1\pi\int_0^\pi v_{i,o,z}(t)e^{-2ikt}\,dt,
\qquad
w_{i,o,z}(t)=\sum_{|k|\le n_i}\widehat v_{i,o,z,k}e^{2ikt},
\qquad
\varepsilon_i^2=\sum_{o,z}\int\|v_{i,o,z}(t)-w_{i,o,z}(t)\|^2\,d\nu_{i,o}(t).
\tag{85.2}
$$

The vectors $w(t)$ are real for real $t$. Set $\kappa_i=r^2(1+\delta_i)^2\sinh(2)^2/(2a)$, as in Theorem 84.1.

**Lemma 85.1 (Squared physical amplitude tails).** For every $0<y\le1$ and every allowed Borel prior,

$$
\varepsilon_i^2\le
\frac{4\exp\{\kappa_iTy^2-4(n_i+1)y\}}{(1-e^{-2y})^2}.
\tag{85.3}
$$

If each positive-mass component has uniform angular measure, with its original mass, then Parseval gives the exact identity and sharper bound

$$
\varepsilon_i^2
=\sum_o w_{i,o}\sum_{|k|>n_i}\sum_z\|\widehat v_{i,o,z,k}\|^2
\le\frac{2\exp\{\kappa_iTy^2-4(n_i+1)y\}}{1-e^{-4y}}.
\tag{85.4}
$$

Both bounds are uniform in the number and lengths of true blocks, without an endpoint-count factor.

**Proof.** Apply (84.4) to $V_{i,o}(t)=\bigoplus_zv_{i,o,z}(t)$, whose holomorphic norm is at most $e^{\kappa_iTy^2/2}$. For $k>0$ shift its coefficient contour downward, and for $k<0$ upward. The period-$\pi$ holomorphic roots checked in Theorem 84.1 give

$$
\sum_z\|\widehat v_{i,o,z,k}\|^2
\le e^{\kappa_iTy^2-4|k|y}.
$$

The triangle inequality and two geometric tails bound the uniform remainder norm by $2e^{\kappa_iTy^2/2-2(n_i+1)y}/(1-e^{-2y})$. Integrate its square against each original subprobability measure and sum their masses to obtain (85.3). For uniform angular measures use Parseval before summing the geometric tails, obtaining (85.4). $\square$

Use the real orthonormal trigonometric vector

$$
c_n(t)=(1,\sqrt2\cos2t,\sqrt2\sin2t,\ldots,
\sqrt2\cos2nt,\sqrt2\sin2nt)^{\mathsf T}.
$$

Let $V_{i,o,z}$ have columns $\widehat v_0$, $\sqrt2\operatorname{Re}\widehat v_k$, $-\sqrt2\operatorname{Im}\widehat v_k$ for $1\le k\le n_i$, so $w_{i,o,z}=V_{i,o,z}c_{n_i}$. Concatenate these matrices over $o$ to form $V_{i,z}$, and put

$$
S_i=\bigoplus_o\int c_{n_i}(t)c_{n_i}(t)^{\mathsf T}\,d\nu_{i,o}(t),
\qquad L_iL_i^{\mathsf T}=S_i,\qquad Q_{i,z}=V_{i,z}L_i.
\tag{85.5}
$$

Any real factor is allowed, including a rectangular factor deleting exact zero eigenvalues. No inverse moment matrix is needed. Exactly,

$$
A_i^{(n)}:=\bigoplus_zQ_{i,z}Q_{i,z}^{\mathsf T}
=\bigoplus_z\sum_o\int w_{i,o,z}(t)w_{i,o,z}(t)^{\mathsf T}\,d\nu_{i,o}(t).
\tag{85.6}
$$

For component-Haar priors $S_i=\bigoplus_o w_{i,o}I$, retaining the orientation masses $1/2$ before merging. The physical cross kernel is exactly

$$
\langle v_{0,o,z}(t),v_{1,o',z}(u)\rangle
=3^{-B}\prod_b
\bigl(G(M_{0,o}(t),M_{h,o'}(u))^{\ell_b}\bigr)_{i_bj_b},
\qquad G(M,N)_{ij}=\sqrt{M_{ij}N_{ij}}.
\tag{85.7}
$$

Integrating this kernel against the real Fourier basis, and multiplying by $L_0^{\mathsf T},L_1$, gives $Q_{0,z}^{\mathsf T}Q_{1,z}$; the same-class kernel gives $Q_{i,z}^{\mathsf T}Q_{i,z}$. These are weighted physical integrals with their endpoint masses.

### 85.2. A weighted ridge certificate and an actual collective effect

Choose in each nonempty sector a positive diagonal ridge $R_z=\operatorname{diag}(\eta_{z,k})$ on the columns of $Q_{0,z}$. Define

$$
\begin{gathered}
G_z=Q_{0,z}^{\mathsf T}Q_{0,z},\qquad
Z_z=Q_{0,z}^{\mathsf T}Q_{1,z},\qquad H_z=G_z+R_z,\\
d_{z,k}=(G_z)_{kk}+\eta_{z,k},\qquad D_z=\operatorname{diag}(d_{z,k}),\\
\rho_z=\max_k\sum_{l\ne k}
\frac{|(G_z)_{kl}|a_{z,l}}{a_{z,k}\sqrt{d_{z,k}d_{z,l}}},
\qquad a_{z,k}>0,\\
U=\sum_{z,k}\min\{(G_z)_{kk},\eta_{z,k}\},\qquad
X=\sum_z\frac1{1-\rho_z}\sum_{k,l}\frac{|(Z_z)_{kl}|^2}{d_{z,k}}.
\end{gathered}
\tag{85.8}
$$

**Theorem 85.2 (Weighted physical Fourier ridge test).** Suppose $\rho_z<1$ in every nonempty sector. On the original supplied-edge Hilbert space define

$$
\mathsf P_z=Q_{0,z}H_z^{-1}Q_{0,z}^{\mathsf T},\qquad
\mathsf P=\bigoplus_z\mathsf P_z,
\tag{85.9}
$$

with $\mathsf P=0$ on unused subspaces and empty sectors. Then $\{\mathsf P,I-\mathsf P\}$ is a real binary POVM, with $\mathsf P$ deciding the null. Let

$$
\begin{aligned}
b_0&=\sum_z\operatorname{Tr}(G_z-G_zH_z^{-1}G_z),& b_0&\le U,\\
t_1&=\sum_z\operatorname{Tr}(Z_z^{\mathsf T}H_z^{-1}Z_z),& t_1&\le X.
\end{aligned}
\tag{85.10}
$$

These are the exact errors evaluated on the auxiliary operators (85.6). The actual errors on (85.1) obey

$$
\begin{aligned}
\alpha(\mathsf P):=\operatorname{Tr}A_0(I-\mathsf P)
&\le(\sqrt{b_0}+\varepsilon_0)^2
\le(\sqrt U+\varepsilon_0)^2,\\
\beta(\mathsf P):=\operatorname{Tr}A_1\mathsf P
&\le(\sqrt{t_1}+\varepsilon_1)^2
\le(\sqrt X+\varepsilon_1)^2.
\end{aligned}
\tag{85.11}
$$

In particular, setting $\mathcal D=(\sqrt U+\varepsilon_0)^2+(\sqrt X+\varepsilon_1)^2$, the original quantities (84.3), for every common $q>0$, satisfy

$$
K_{A_0,A_1}\le\mathcal D,\qquad
F_{A_0,A_1}(q)\le\frac q4\mathcal D,\qquad
\sum_{\substack{z,i,j:\lambda_{z,i}+\mu_{z,j}\le q}}
\lambda_{z,i}\mu_{z,j}|\langle a_{z,i},c_{z,j}\rangle|^2
\le q\mathcal D.
\tag{85.12}
$$

**Proof.** Since $H_z>0$ and $H_z\ge Q_{0,z}^{\mathsf T}Q_{0,z}$, the matrix $Q_{0,z}H_z^{-1/2}$ is a contraction. Therefore $0\le\mathsf P_z\le I$. Its entries are real and the complement completes a physical binary measurement. Cyclicity of trace proves the auxiliary error identities (85.10). The positive matrix

$$
B_z=G_z-G_zH_z^{-1}G_z
=R_z-R_zH_z^{-1}R_z
$$

satisfies $0\le B_z\le G_z$ and $B_z\le R_z$. Each diagonal entry is consequently at most $\min\{(G_z)_{kk},\eta_{z,k}\}$, proving $b_0\le U$ without an unregularized Gram inverse.

For the Schur estimate let $E_z=D_z^{-1/2}(G_z-\operatorname{diag}G_z)D_z^{-1/2}$. Its entrywise absolute value $J_z$ is symmetric and $\sum_l(J_z)_{kl}a_{z,l}\le\rho_z a_{z,k}$. The inequality

$$
2|x_k||x_l|\le\frac{a_{z,l}}{a_{z,k}}|x_k|^2
+\frac{a_{z,k}}{a_{z,l}}|x_l|^2
$$

and symmetry give $|x^{\mathsf T}E_zx|\le\rho_z\|x\|^2$. Thus

$$
H_z\ge(1-\rho_z)D_z,\qquad
H_z^{-1}\le(1-\rho_z)^{-1}D_z^{-1},
$$

which gives $t_1\le X$. Finally use the triangle inequality in the Hilbert direct integral over $(o,t,z)$ with the original measures. Applying $(I-\mathsf P_z)^{1/2}$ to $v=w+(v-w)$ gives $\sqrt\alpha\le\sqrt{b_0}+\varepsilon_0$; applying $\mathsf P_z^{1/2}$ gives $\sqrt\beta\le\sqrt{t_1}+\varepsilon_1$. Both operators are contractions. This proves the squared remainder bounds (85.11) directly on the actual preparation, without a trace-approximation loss. The any-effect lower bound of [base Proposition 14.1][85-base] gives $K\le\alpha+\beta$; use (84.24) for $F$. For the last sum, each retained term with $x=\lambda+\mu\le q$ is at most $q$ times its contribution divided by $x$. $\square$

A finite certificate always exists, without implying a small $U$ or $X$. Delete exact zero columns of $Q_{0,z}$, whose cross rows vanish; on remaining columns choose $\eta_{z,k}=\sum_{l\ne k}|(G_z)_{kl}|+(G_z)_{kk}$ and $a_{z,k}=\sqrt{d_{z,k}}$. Then $\rho_z=\max_k\sum_{l\ne k}|(G_z)_{kl}|/d_{z,k}<1$. Large ridges on a selected set $J$ have the useful budget

$$
U\le\sum_{(z,k)\in J}(G_z)_{kk}
+\sum_{(z,k)\notin J}\eta_{z,k}.
\tag{85.13}
$$

For Haar priors choose the Fourier factor $L_i=\bigoplus_o\sqrt{w_{i,o}}I$. If $J$ comprises frequencies $|k|>m$ within the cutoff, its first sum is bounded by (85.4) with cutoff $m$. Thus weak high-frequency columns are charged at their actual weights, already summed over all endpoints. This observation does not control the cross quantity $X$.

### 85.3. Sufficient asymptotic criterion and the unresolved quantifiers

**Corollary 85.3 (Conditional pair-exponent attainment).** Fix $h\in(0,1]$, fixed independent allowed Borel priors, and any true-supply sequence with $B=o(T)$. If the choices in (85.5) and (85.8) satisfy

$$
\varepsilon_0^2,\ \varepsilon_1^2,\ U,\ X
\le e^{-ET+o(T)},\qquad E=E_{\rm pair}(h),
\tag{85.14}
$$

then the actual test (85.9) has equal-weight Bayes error at most $e^{-ET+o(T)}$, and

$$
F_{A_0,A_1}(e^{-sT})\le e^{-(E+s)T+o(T)}
\qquad(s\ge0),
\tag{85.15}
$$

with a remainder independent of $s$.

**Proof.** Equations (85.11)–(85.12) give both conclusions; the fixed number of summed terms costs only $O(1)$ in the logarithm. $\square$

For any fixed $\gamma>0$, either tail bound supplies $\varepsilon_i^2\le e^{-\gamma T+O(1)}$ if, eventually with fixed positive slack,

$$
\frac{n_i+1}{T}>
\min_{0<y\le1}\frac{\gamma+\kappa_i y^2}{4y}
=\begin{cases}
\frac12\sqrt{\kappa_i\gamma},&\gamma\le\kappa_i,\\
(\gamma+\kappa_i)/4,&\gamma\ge\kappa_i.
\end{cases}
\tag{85.16}
$$

Thus $\gamma=E$ ensures the amplitude conditions in (85.14). The ridge budget $U$ and weighted physical cross sum $X$, including every $(1-\rho_z)^{-1}$ penalty, remain to be controlled. The amplitude cutoff (85.16) is not a claim about the node count needed for trace-accurate positive quadrature in Theorem 84.2.

For both full physical Haar priors, if (85.14) is established, the Loewner comparison in base §14 transfers the same effect's errors to worst conditional error at most $C_h(T+1)\mathcal D$. Conversely (84.26), $K\ge\operatorname{Tr}(A_0A_1)/2$, and $R_{\rm Bayes}^*\ge K/2$ give the matching lower exponent $E$ when $B=o(T)$. Hence exact Haar Bayes and full-family minimax exponent $E$ would follow conditionally; no such general equality is proved here.

In particular, (85.14) has not been established for **every** prescribed fixed $h\in(0,1]$, **every** pair of fixed independent allowed Borel priors, and **every** positive-length true-supply sequence with $B=o(T)$. The universal band (84.28), for every $0<s<E_{\rm pair}(h)$ with its required uniform remainder and physical attainment, remains unresolved, including general fixed full Haar. A sequence-specific certificate yields only its corresponding remainder; stronger uniformity requires uniform bounds in (85.14). Singular fixed priors need not have a density lower bound. The finite theorem also allows moving priors and positive-density block counts, but supplies no universal asymptotic conclusion for them. No counterexample or harmful weighted common mode has been produced. The genuinely weighted linear-rank obstruction of Theorem 84.3 and Corollary 84.5, and the full node-Gram obstruction of Theorem 84.6, retain their force; they do not estimate $X$. Small rank, linear-size quadrature, or entrywise pair overlaps alone do not establish (85.14).

### 85.4. Exact sources, attribution and verification scope

This exposition independently checks and condenses the 9 December 2026 proof *Weighted regularized Schur certificates for the original stationary MPS*, research-workspace path `mps/runner/6b185642b1cebb2996199151/attempt-1/proof.txt`, SHA-256 `6f41322b6514b90ea8d5750873025185b00aa71dbc474069d4d1d835e405d1d0`. The tail lemma reuses Theorem 84.1; the ridge budget, Schur bound and squared amplitude transfer are elementary derivations relative to the pinned physical definitions, classified as `repo-derived`. No worldwide novelty claim is made.

| Source | Exact use and boundary |
| --- | --- |
| [Theory base][85-base], §§1, 13–15, 45–47 and 60; [Continuation I][85-cont], (83.2)–(83.4), Proposition 83.5, Theorems 84.1, 84.3 and 84.6, (84.24)–(84.28), all at `2a7dc0efbbdac101344b051f97e7da7bd1f851d3` | Original tensors, gap input, true supplies, endpoint weights, exact kernels and original spectral denominators; the any-effect inequality and Haar Loewner comparison apply to the new effect. These inputs do not prove (85.14). |
| Milán Mosonyi, Zsombor Szilágyi and Mihály Weiner, *On the error exponents of binary state discrimination with composite hypotheses*, [arXiv:2011.04645v2, Theorem IV.15 and proof][85-msw], DOI:10.1109/TIT.2021.3125683 | `literature-attested`: fixed finite pure-state collections in the tensor-power setting. Their within-class Gram converges to the identity, with least eigenvalue eventually above $1/2$. This is not a uniform conditioning theorem for growing physical Fourier or quadrature systems. |
| Ke Li, *Discriminating quantum states: the multiple Chernoff distance*, [arXiv:1508.06624v2, Theorem 2, equation (4)][85-li], DOI:10.1214/16-AOS1436 | `literature-attested`: a finite-matrix discrimination bound by spectral overlaps weighted with $\min(\lambda,\mu)$; its prefactor is less than $10(R-1)^2T_{\rm eig}^2$, where $T_{\rm eig}$ counts distinct eigenspaces, not supplied edges. It does not estimate $X$; its achievability theorem is not used in the proof above. |
| [Main library `StationaryGramRank.lean`][85-rank], `D5.S3.Quantum.Algebra.StationaryGramRank.stationary_gram_rank_lower_bound`, at `1f2bd0d0c5f0ac9b3bdff0ddc54c5ba1b625cfc7`; [ConditionalBornFisher Blueprint][85-born], Theorem 1.17, `conditional_fisher_stationary_remainder`, at the same pin | Neighboring library sources directly checked: respectively a finite-box occupation-recurrence rank theorem and a two-state conditional Born/Fisher boundary decomposition. Neither is an imported proof of the present continuous stationary-MPS weighted estimate. |
| [Pinned known-null weighted-band proof][85-known] | A different known-null singleton/long-block experiment and row-sum majorant; it does not furnish the two-unknown-prior estimate (85.14). |

The primary originals were read from the shared archived arXiv HTML (MSW) and original TeX (Li, label `thm:one-shot-achi`), without new downloads or an exhaustive literature search. The originating finite checker reports 60 physical cases and 39,480 floating-point checks, with largest positive residual $2.70\times10^{-15}$; these are corroboration, not exact integration or evidence of asymptotic separation. This publication check separately verifies the formulas and source scopes. All-$T$ claims rest on the proofs above. No angle-shift unitary covariance, query oracle, count pinching or frame resampling is assumed.

The originating proof and this exposition were prepared sequentially by Codex workers, with independent mathematical and pinned-source checking in this publication pass; no external reviewer or Pro participation is claimed. The writing context is the local `theory-volume-template` skill and `APPEND.md`, pinned blobs `5b5d7b02ae0065c773c58d8dc74e3e038002e88e` and `9a01d6cc526aa46e1fb8c01050ccd02049d08049`. The Theory base and continuation were checked against exact pinned blobs `2e0f0df8a056cc830d4134b79f863ba555f81efd` and `6a04db250f13c2c49cd602778a5323eef743f9d7`. This worker writes only its durable append and completion evidence; no repository edit, ingestion, build, checkout, external comment, Lean/kernel verification or official acceptance is claimed. No worktree or download scratch was created.

[85-pin]: https://github.com/the-omega-institute/trureturing-source-theories/tree/2a7dc0efbbdac101344b051f97e7da7bd1f851d3
[85-base]: https://github.com/the-omega-institute/trureturing-source-theories/blob/2a7dc0efbbdac101344b051f97e7da7bd1f851d3/docs/develop/theory/STATIONARY_EDGE_MPS_SEGMENTED_MEASUREMENTS.md
[85-cont]: https://github.com/the-omega-institute/trureturing-source-theories/blob/2a7dc0efbbdac101344b051f97e7da7bd1f851d3/docs/develop/theory/STATIONARY_EDGE_MPS_SEGMENTED_MEASUREMENTS_CONTINUATION_I.md
[85-msw]: https://arxiv.org/html/2011.04645v2
[85-li]: https://arxiv.org/html/1508.06624v2
[85-rank]: https://github.com/the-omega-institute/trureturing/blob/1f2bd0d0c5f0ac9b3bdff0ddc54c5ba1b625cfc7/D5/S3/Quantum/Algebra/StationaryGramRank.lean
[85-born]: https://github.com/the-omega-institute/trureturing/blob/1f2bd0d0c5f0ac9b3bdff0ddc54c5ba1b625cfc7/Blueprint/D5/S3/Combinatorics/Graph/LegalWords/ConditionalBornFisher.md
[85-known]: https://github.com/the-omega-institute/trureturing-source-theories/blob/2a7dc0efbbdac101344b051f97e7da7bd1f851d3/docs/develop/mps-null-weighted-spectral-bands-20261204/proof.txt

## 追加锚（本行以下为增补区）
## 86. An equivalent single Haar energy for the full weighted band

Use the genuine stationary edge supply in (85.1) and its original endpoint and prior masses. Let $A,C$ be the two actual mixtures. Use their positive eigenpairs and write $x_{ij}=\lambda_i+\mu_j$ and $w_{ij}=\lambda_i\mu_j|\langle a_i,c_j\rangle|^2$, with sums over all original sectors. Put
$$
K=\sum_{ij}\frac{w_{ij}}{x_{ij}},\qquad
K_p=\sum_{ij}\frac{w_{ij}}{x_{ij}+p},\qquad
F(q)=\sum_{ij}\frac{w_{ij}q^2}{(x_{ij}+q)^2}.
$$
The ridge $p$ and the floor $q$ are common to all sectors. For a frame $M$ and endpoint tuple $z=((i_b,j_b))_b$, the vector $v_{M,z}$ has one coordinate for each legal path tuple with those endpoints. Its amplitude is $3^{-B/2}$ times the product of the edge square roots. The supplied state is the direct sum of the outer products of these vectors, since original endpoint tuples are orthogonal physical sectors. For a fixed frame the squared amplitude sum is one, by column stochasticity within each truly stationary block and the initial factor $3^{-B}$ in the squared amplitudes. In particular the same trace holds after averaging over either original probability prior. Write $H$ for the pair of full physical Haar priors and $E=E_{\rm pair}(h)>0$, the fixed-contrast least-favorable pair exponent.

**Lemma 86.1 (A dimension-controlled ridge tail).** The actual states are supported in a common physical subspace of dimension at most $D_T=9^B\binom{T+8}{8}$. For arbitrary priors and $p,q>0$,
$$
0\le K-K_p\le \tfrac p4\operatorname{Tr}(P_A P_C)\le D_Tp/4,\qquad
K_p=\int_p^\infty F(q)\frac{dq}{q^2},
$$
where $P_A,P_C$ are the range projections. Also
$$
 F(q)\le \min\{qK/4,\operatorname{Tr}(AC),D_Tq^2/4\},
 \qquad \operatorname{Tr}(AC)\le (b/a)^{2B}e^{-ET},
 \quad a=24/25,\quad b=79/75 .
$$

*Proof.* In each original endpoint tuple, the amplitudes on legal words with the same aggregate nine directed-transition counts are constant. The normalized group sums form an orthonormal physical coordinate basis. The number of nonnegative count vectors of total $T$ is $\binom{T+8}{8}$ and there are $9^B$ endpoint tuples. For the ridge tail each summand is $p w_{ij}/[x_{ij}(x_{ij}+p)]\le (p/4)|\langle a_i,c_j\rangle|^2$ by $\lambda_i\mu_j\le x_{ij}^2/4$. Summing gives the trace of the two range projections. The integral follows termwise. The three bounds on $F$ use $(x+q)^2\ge4xq$, $q\le x+q$, and $\lambda_i\mu_j\le x_{ij}^2/4$, respectively.

For the final bound let $\rho$ and $v>0$ be the Perron eigenvalue and vector of the actual cross transfer $G(M,N)$. Comparing its rows gives $\max v_i/\min v_i\le b/a$. Since $e_j\le v/v_j$, its length-$\ell$ entry is at most $(b/a)\rho^\ell$. Square the actual overlap in (85.7) and sum over endpoint tuples. The factor $3^{-2B}$ cancels their number, and $\rho^{2T}\le e^{-ET}$. Integration over the original independent priors proves the bound. $\square$

**Theorem 86.2 (The full band is equivalent to one physical Haar ridge).** Fix $0<h\le1$ and any sequence of legal supplies with $B=o(T)$. The following conditions are equivalent.

1. For every fixed pair of allowed independent Borel priors and every fixed $0<s<E$, $F(e^{-sT})\le e^{-(E+s)T+o(T)}$.
2. The same pointwise statement holds for the single fixed physical Haar pair.
3. $K_{H,e^{-ET}}\le e^{-ET+o(T)}$.
4. The full-family minimax error over genuine collective binary measurements is at most $e^{-ET+o(T)}$.

If any condition holds, the minimax exponent is exactly $E$ and the bound on $F$ holds uniformly over all priors, including supply-dependent ones, and all $s\ge0$.

*Proof.* Condition 1 implies condition 2. For Haar put $J_T(s)=e^{sT}F_H(e^{-sT})$. The function $T^{-1}\log J_T(s)$ is $1$-Lipschitz because each summand of $F_H(q)/q$ has logarithmic derivative $1-2q/(x_{ij}+q)$ in $\log q$, in $[-1,1]$, and the derivative of the logarithm of the sum is a positive weighted average. The sum is positive for the actual Haar pair by the strictly positive legal-path overlaps. At $s=0$ the trace bound in Lemma 86.1 gives $J_T(0)\le e^{-ET+o(T)}$. At $s=E$ the dimension bound gives $J_T(E)\le D_Te^{-ET}/4=e^{-ET+o(T)}$. Condition 2 then yields the same upper rate uniformly for $s\in[0,E]$, by taking a finite mesh at each fixed precision and using the uniform Lipschitz constant. In the ridge identity at $p=e^{-ET}$, the integral on $[p,1]$ becomes $T\int_0^E J_T(s)\,ds\le e^{-ET+o(T)}$. The tail on $[1,\infty)$ is bounded by $\operatorname{Tr}(A_HC_H)$. This proves condition 3.

By Proposition 83.5 and base Proposition 14.1, there is a grouped real binary POVM for the Haar pair with Bayes error at most $4K_H$. The Haar domination in base §14 provides a constant $C_h$ independent of the legal block supply. It compares each state with the full Haar average of its own class as $\rho_M\le L_T A_H$ or $\rho_N\le L_T C_H$, with $1\le L_T\le C_h(T+1)$. The common bound uses the same $T$ in all sectors, and both orientations retain their actual Haar masses. Hence this same actual measurement has worst conditional error at most $8L_TK_H$. Lemma 86.1 upgrades condition 3 to $K_H\le e^{-ET+o(T)}$ and proves condition 4. For any prior pair the any-effect estimate in base Proposition 14.1 gives $K\le 2R_{\rm Bayes}^*\le 2R_{\rm minimax}^*$. Lemma 86.1 now gives condition 1 and the uniform conclusion. More explicitly, for arbitrary $p,q>0$, the finite inequalities are
$$
 R_{\rm minimax}^*\le 8L_T(K_{H,p}+D_Tp/4),
 \qquad F_{\pi}(q)\le4L_T q(K_{H,p}+D_Tp/4).
$$

For the converse exponent choose a fixed pair attaining $E$. With $\sum_i v_i=1$ its Perron vector satisfies $a/(3\rho)\le v_i\le b/(3\rho)$, so $G e_j\ge (a\rho/b)v$ and therefore $G^\ell e_j\ge(a\rho^\ell/b)v$ by applying the positive operator $G^{\ell-1}$. In particular each entry is at least $(a^2/(3b))\rho^{\ell-1}\ge(a^2/(3b))\rho^\ell$ for $\ell\ge1$. Here $\rho\le1$ by the column Cauchy--Schwarz bound. The original overlaps then give
$\operatorname{Tr}(\rho_M\rho_N)\ge (a^4/(9b^2))^B e^{-ET}$.
The pair has Bayes error at least $K/2$ and $K\ge\operatorname{Tr}(\rho_M\rho_N)/2$, since the sum of two trace-one eigenvalues is at most two. Thus the minimax error is at least $e^{-ET-o(T)}$. $\square$

**Proposition 86.3 (A physical variational certificate).** For each original endpoint tuple let $U_z,V_z$ be synthesis by the actual physical path vectors in (85.1), integrated against the two original priors. Put $J_0=U^*U$, $J_1=V^*V$, $D=U^*V$ on the sector direct sums and let $\mathcal L_p X=J_0X+XJ_1+pX$ on the sector-preserving Hilbert--Schmidt maps. Then
$$
 K_p=\langle D,\mathcal L_p^{-1}D\rangle,\qquad
 F(p)=p^2\|\mathcal L_p^{-1}D\|_{\rm HS}^2 .
$$
For every trial $X$, setting $R=D-\mathcal L_pX$, one has
$$
2\operatorname{Re}\langle D,X\rangle-\langle X,\mathcal L_pX\rangle
 \ \le K_p\ \le
 2\operatorname{Re}\langle D,X\rangle-\langle X,\mathcal L_pX\rangle+\|R\|_{\rm HS}^2/p .
$$

*Proof.* The positive singular bases of the finite-rank synthesis operators give $D_{ij}=\sqrt{\lambda_i\mu_j}\langle a_i,c_j\rangle$ and $\mathcal L_p$ acts at that coordinate by $x_{ij}+p$. For clarity the full synthesis operators are direct sums over $z$. Their summands take $L^2$ of the original prior into the physical sector $z$. Thus $U_z^*V_{z'}=0$ for $z\ne z'$ by the orthogonality of different endpoint sectors. The within-class Gram operators are block diagonal for the same reason. This makes the sector-preserving Hilbert--Schmidt space invariant for $\mathcal L_p$ and places $D$ in it. All zero label modes of $D$ vanish. The estimates follow by completing the square and using $\mathcal L_p\ge pI$. $\square$

At $p=e^{-ET}$ a Haar trial with $\langle X,\mathcal L_pX\rangle\le e^{-ET+o(T)}$ and squared residual at most $e^{-2ET+o(T)}$ proves the full band. This follows from $K_p\le2\langle X,\mathcal L_pX\rangle+2\|R\|_{\rm HS}^2/p$. Conversely, a trial with variational lower value at least $e^{-a_0 T-o(T)}$ for some $a_0<E$ on an infinite subsequence would yield a fixed failing $s\in[E-a_0,a_0]$. Indeed the integral of $J_T$ on $[0,E]$ must carry that rate, as the outside tails are bounded by Lemma 86.1. Choose maximizing $s_T$, pass to a subsequential limit, and use the Lipschitz bound from Theorem 86.2 to hold the exponent at the limiting $s$. The interval follows from $J_T(s)\le \min(e^{sT}\operatorname{Tr}(A_HC_H),D_Te^{-sT}/4)$.

This reduction and its physical certificates originate in the independent Codex CLI study *Single-ridge criteria for the actual segmented MPS weighted spectrum*, 9 December 2026. It uses the actual Haar Loewner and risk suppliers in base §14 and the allowed supplies and physical floor of §§83–85. The all-contrast estimate at the single ridge remains open.

## 追加锚（本行以下为增补区）
## 87. A physical limit on low-frequency variational obstructions

Use the actual Haar label spaces and the sector operators of §86. The Fourier degree of a label function is its degree in the period-$\pi$ angle on each distinct physical orientation circle. At $\delta=1$ the single symmetric circle is used.

**Theorem 87.1 (Physical coercivity at low Fourier degree).** Fix $\delta\in[0,1]$. There is a finite $C_\delta$ such that whenever the longest true block has length at least $11$ and $T\ge5n+9+6B$, in every original endpoint sector $z$ the Haar synthesis operator satisfies
$$
\|U_{\delta,z} f\|^2\ge
 e^{-C_\delta(n+B+\log(T+1))}\|f\|^2
$$
for every degree-at-most-$n$ function $f$. The norm uses the original Haar masses. In particular the same bound applies to the physical eigenvalue at the index equal to the dimension of that Fourier space.

*Proof.* Write $d_i(t)=M_{\delta,\sigma}(t)_{ii}$ for the three diagonal entries in the angular convention of (84.1). The sum $L=d_0+d_1+d_2$ is constant. The three diagonals span $1,\cos(2t),\sin(2t)$ since their nonconstant parts are evenly spaced at the three vertex angles, with nonzero radius. The diagonals in this parametrization are independent of orientation $\sigma$. This also follows by choosing a fixed oriented orthonormal basis of the zero-sum plane, using the standard doubled-angle parametrization of the symmetric part, and reflecting its skew sign. Multiplying their linear combinations shows that every degree-$n$ Fourier polynomial is a homogeneous polynomial of degree $n$ in the $d_i$ with coefficient $\ell^1$ norm at most $C_\delta^n\sqrt{2n+1}\|f\|_2$. A changed fixed angular origin on either circle leaves the Fourier space unchanged.

Let $c=(0,1,2,0)$ and $\bar c=(0,2,1,0)$ be legal triangle words, and write $F_c,F_{\bar c}$ for their transition products. In the actual model their difference has the form $F_{\bar c}-F_c=\sigma\Delta_\delta$ with $\Delta_\delta\ne0$ for $\delta<1$, by the physical circulation-product identity (61.4) in the base volume. On five edges insert two consecutive loops at vertex $i$ into the word $c$. The three resulting closed words have amplitudes $\sqrt{F_c}\,d_i$, before the stationary factor of the containing block. Consequently $n$ copies of this physical word set realize the degree-$n$ polynomial times $F_c^{n/2}$. Distinct choices at the fixed positions give orthogonal path coordinates.

When there are two orientation components, append a nine-edge word probe. In one linear combination of nine-edge words, insert $2a_i$ loops at vertex $i$ of $c$, with $a_0+a_1+a_2=3$. The multinomial coefficients divided by $L^3$ give amplitude $\sqrt{F_c}$. In a disjoint two-word combination, take $\bar c*\bar c*c$ and $c*c*c$ with coefficients $1/\Delta_\delta,-1/\Delta_\delta$, giving amplitude $\sigma\sqrt{F_c}$. Both coefficient vectors have bounded norm depending only on $\delta$. The even and odd Fourier polynomials of the two components now realize $F_c^{(n+1)/2}f_\sigma$. For the merged circle the five-edge probes already give the claimed form without the extra factor. The required coefficient norm is at most $C_\delta^{n+1}\sqrt{2n+1}\|f\|_2$.

Allocate the probes within the true blocks. Reserve nine edges in a block of length at least $11$, and allow a one-edge entrance to vertex zero and a positive-length suffix in every used block. The total capacity for five-edge probes is at least $(T-9-6B)/5$, so the probes fit. In an unused block the whole path is a suffix. Neither the entrance nor the suffix is sampled from a fresh stationary preparation. All their endpoint labels are the original ones.

Normalize $f$ to norm one and choose a point $M_*$ of its maximum modulus, which is at least one. Use, on each suffix, the normalized actual $M_*$ amplitude vector on those suffix endpoints. Place the same suffix vectors alongside each of the legal probe words. Taking the coefficient conjugations with the Hilbert space inner-product convention gives a physical vector $\beta$ of the above norm with $\langle\beta,v_{M,z}\rangle=S_z(M)\overline{f(M)}$, where $S_z(M)>0$ is the product of the factor $3^{-B/2}$, probe amplitude factors, entrance amplitudes, and the actual suffix overlaps. The normalizing squared suffix product is at most one. Thus $\langle\beta,U_{\delta,z} f\rangle=\int S_z|f|^2\,dH_\delta$.

All transition entries are bounded below by $a/3>0$. On the same circle as $M_*$ the suffix cross transfer dominates
$$
G(M,M_*)\ge e^{-C\|M-M_*\|_{\rm F}^2}(M+M_*)/2
$$
entrywise, by the scalar geometric-to-arithmetic mean ratio on $[a/3,b/3]$. Every positive power of the stochastic matrix $(M+M_*)/2$ has entries bounded below by $a/3$. It follows that $S_z(M)\ge e^{-C_\delta(n+B)-C T\|M-M_*\|_{\rm F}^2}$, after enlarging the constant for the fixed nine-edge probe. The frame map is Lipschitz, and the elementary trigonometric coefficient bound gives $|f|\ge1/2$ on an arc of radius $1/[16(T+1)^2]$ about its maximizer. Integrating over that arc, with its actual Haar mass, bounds the pairing from below by $e^{-C_\delta(n+B+\log(T+1))}$. Cauchy--Schwarz with the bound on $\|\beta\|$ proves the claimed quadratic estimate after changing the constant. The eigenvalue statement follows by finite-rank min-max for $U^*U$ and $UU^*$. $\square$

**Corollary 87.2 (Low-frequency and nonnegative trial bounds).** Fix $h>0$ and an arbitrary true-supply sequence with $B=o(T)$. Put $p=e^{-ET}$. Let $\Pi_{\delta,n}$ be projection onto the physical Haar Fourier label space through degree $n$. If $n=o(T)$, the supremum of the variational objective of Proposition 86.3 over trials satisfying $X=\Pi_{0,n}X$, or over trials satisfying $X=X\Pi_{h,n}$, has logarithm $-ET+o(T)$. This holds for complex trials and also for the two-sided cutoff. The same exponent holds over the separate class of all pointwise nonnegative real kernel trials without a Fourier restriction.

*Proof.* In the first two cases Theorem 87.1 lower-bounds the quadratic term by $\kappa_T\|X\|_{\rm HS}^2$ with $\log(1/\kappa_T)=o(T)$ by applying it on the restricted side. The supply inequalities in that theorem hold eventually because $\max_b\ell_b\ge T/B$ and $n,B=o(T)$. Completing the scalar square gives the upper objective bound $\|D\|_{\rm HS}^2/\kappa_T\le e^{-ET+o(T)}$ using Lemma 86.1.

For pointwise nonnegative kernels, partition each orientation circle into at most $C(T+1)$ arcs of length at most $1/(T+1)$. The physical within-class kernel for two points in one arc is bounded below by $e^{-C_h}(a/9)^B$ by the same entrywise power estimate with the original factor $3^{-B}$. For each nonnegative column of $X_z$, discarding cross-arc terms and applying Cauchy--Schwarz to its arc masses bounds the energy below by $c_h(a/9)^B/(T+1)$ times the squared total mass. Integrating and applying scalar Jensen gives the same lower bound with $m_z^2$, where $m_z$ is the full kernel mass. The cross kernel is bounded above by $3^{-B}(b/a)^B e^{-ET/2}$ entrywise. Maximizing the resulting scalar quadratic in $m_z$ and summing over $9^B$ sectors gives $e^{-ET+o(T)}$.

For a common lower bound, select a pair attaining $E$. In one fixed original endpoint sector choose the normalized positive constant functions $f,g$ on their respective orientation components, zero elsewhere. Put $d=\langle f,D_zg\rangle$, $a_0=\langle f,J_0f\rangle$ and $a_1=\langle g,J_1g\rangle$. The trial $X_z=d\,|f\rangle\langle g|/(a_0+a_1+p)$ attains objective $d^2/(a_0+a_1+p)$. The Perron lower bound in Theorem 86.2, integrated on angular arcs of radius $1/(T+1)$ about the attaining pair, gives $d\ge c_h(T+1)^{-2}(a^2/(9b))^B e^{-ET/2}$. The Perron root is smooth on the compact positive family, so varying either angle over these arcs costs a bounded factor. Since $a_0,a_1,p\le1$, this gives the lower exponent for every trial class under discussion. $\square$

The result restricts the negative variational route of Proposition 86.3 to signed or complex structure with genuinely high modes on both sides. The bound on the unrestricted minimax error at all fixed contrasts remains open. This section is derived from the independent Codex CLI note *Physical Haar ridge trials*, 9 December 2026, using the actual path and circulation identities in the cited base volume.

## 追加锚（本行以下为增补区）
## 88. Bilateral Fourier control at the physical pair exponent

Keep the actual stationary supplies and original Haar masses from §86. Write $E=E_{\rm pair}(h)$, $r=1/75$, $a=24/25$, $b=79/75$ and $R=b/a$. Let $P_i$ project onto the actual Haar Fourier label space of degree at most $n_i$ in class $i$, $Q_i=I-P_i$, and $c_0=12r^2$, $c_1=12r^2(1+h)^2$.

**Theorem 88.1 (Additive physical Fourier decay).** The actual cross synthesis $D=U^*V$ of Proposition 86.3 satisfies
$$
 \|Q_0 D Q_1\|_{\rm HS}^2
 \le4R^{2B}e^{-ET-T\Lambda_{c_0}((n_0+1)/T)-T\Lambda_{c_1}((n_1+1)/T)},
$$
where $\Lambda_c(\alpha)=2\alpha^2/c$ for $0\le\alpha\le c$ and $\Lambda_c(\alpha)=4\alpha-2c$ for $\alpha\ge c$. The estimate holds for every legal supply, with one common frame throughout the true blocks.

*Proof.* For closure $\delta$ let $M=M_\delta(t)$ be the real physical transition. On the angular strip $|y|\le1$, put $s=1+\delta$, $S_t=u_tv_t^{\mathsf T}+v_tu_t^{\mathsf T}$ and $D_t=v_tv_t^{\mathsf T}-u_tu_t^{\mathsf T}$. The physical sine and cosine formulas in (84.1) give $\operatorname{Re}M_\delta(t+iy)=M+H$ with $H=(rs/2)(\cosh(2y)-1)S_t$ and $\operatorname{Im}M_\delta(t+iy)=(rs/2)\sinh(2y)D_t$. Both matrices $S_t,D_t$ have squared row norm $2/3$ because their squares are the zero-sum-plane projection. They have zero row sums. Their entries have modulus at most $2/3$ by representing them between projected coordinate vectors in that plane. Since $\cosh(2y)-1\le3y^2$ and $|\sinh(2y)|\le(15/4)|y|$, the real part of every complex entry is at least $a_*/3$ with $a_*=a-6r=22/25$. Principal square roots therefore remain holomorphic and period $\pi$ on the strip.

Write the entrywise absolute value of the complex matrix as $M+H+Z$, $Z\ge0$. The square-root tangent inequality gives
$$
 \sum_j Z_{ij}\le r^2s^2\sinh(2y)^2/(4a_*),\qquad
 \sum_j|H_{ij}|\le(rs/\sqrt2)(\cosh(2y)-1).
$$
For a second real frame $N=M_\epsilon(u)$ use its analogous quantities with imaginary shift $v$. Let $\rho=\rho(G(M,N))$ and normalize its positive right vector $\xi$ by $\min \xi_i=1$. Each row of $G$ lies entrywise between $a/3$ and $b/3$, so comparing $(G\xi)_i$ for two rows gives $1\le\xi_i\le R$. The minimum row sum bounds $\rho$ below by $a$, and the maximum row sum is at most one by Cauchy--Schwarz on the two stochastic rows. The complex absolute cross transfer is bounded by the tangent of the scalar jointly concave geometric mean at $(M_{ij},N_{ij})$. Thus its addition on $\xi$, from the first matrix and divided by $\xi_i$, is at most the sum of
$$
 \tfrac14(R^{3/2}-R^{-1/2})\sum_j |H_{ij}|,
 \qquad \tfrac12 R^{3/2}\sum_j Z_{ij}.
$$
For the signed $H$ term subtract the midpoint of the allowed coefficient interval $[R^{-1/2},R^{3/2}]$ from $\sqrt{N_{ij}/M_{ij}}\,\xi_j$ and use the zero row sum. The second term is nonnegative. Since $R^{3/2}-R^{-1/2}\le R^2-1<16r$ and $R^{3/2}<6/5$, the sum is at most $[6\sqrt2\,s+(5/2)s^2]r^2 y^2<12a r^2s^2 y^2$. The same estimate holds for the other matrix. Thus the absolute cross transfer on the real Perron vector is bounded by $\rho\exp(c_\delta y^2+c_\epsilon v^2)$ times that vector, with $c_\delta=12r^2(1+\delta)^2$. The triangle inequality for each matrix-product entry gives $|(G_{\rm complex}^{\ell_b})_{ij}|\le (|G_{\rm complex}|^{\ell_b})_{ij}$. Starting from $e_j\le\xi/\xi_j$ and iterating on each positive-length true block bounds its complex matrix entry by $R\rho^{\ell_b}\exp(\ell_b(c_\delta y^2+c_\epsilon v^2))$.

The true sector kernel is $3^{-B}\prod_b(G_{\rm complex}^{\ell_b})_{i_bj_b}$ by legal-path summation, in the fixed genuine endpoint tuple $((i_b,j_b))_b$. There is one common frame in each class, so the same real Perron vector estimate applies in every block. Squaring and summing the $9^B$ original endpoint tuples cancels $3^{-2B}$ exactly. Accordingly the squared norm of the shifted sector kernel, integrated over the original independent Haar probability measures, is at most $R^{2B}\exp[-ET+2T(c_0 y^2+c_1 v^2)]$. On an orientation component of mass $w$ the orthonormal Fourier basis is $w^{-1/2}$ times the ordinary exponentials supported there. The shifted Parseval identity thus retains exactly those original masses. In each quadrant of the Fourier indices choose signs of the shifts to multiply its squared coefficients by $e^{4|k|y+4|\ell|v}$. Retaining only $|k|>n_0$, $|\ell|>n_1$ and summing the four quadrants gives the upper bound with exponent $-ET+2T(c_0y^2+c_1v^2)-4(n_0+1)y-4(n_1+1)v$. Optimization over $y,v\in[0,1]$ gives the claimed functions. $\square$

**Corollary 88.2 (Critical rate for the bilateral high-frequency block).** Choose $n_0=\lceil hT/4000\rceil$, $n_1=\lceil h(1+h)T/4000\rceil$ and $p=e^{-ET}$. Every trial $X=P_0 X P_1$ has
$$
 \|Q_0[D-\mathcal L_pX]Q_1\|_{\rm HS}^2
    =\|Q_0D Q_1\|_{\rm HS}^2\le4R^{2B}e^{-2ET}.
$$
For $B=o(T)$ this meets the critical residual scale of Proposition 86.3. Every trial supported wholly in $Q_0$ and $Q_1$ has variational objective at most $4R^{2B}e^{-ET}$.

*Proof.* A pair with the same genuine frame under the two classes has difference $rh\,v_tu_t^{\mathsf T}$. The row-sum deficit of its cross transfer is half the row sum of the squared root differences. Since the original entries are at least $a/3$ and each coordinate of $v_t$ has modulus at most $\sqrt{2/3}$, this deficit is at most $r^2h^2/(4a)=h^2/21600$. Therefore $E\le\bar E=-2\log(1-h^2/21600)\le2h^2/21599$. Both chosen $n_i+1$ are at least $T\sqrt{c_i\bar E}/2$, using $32{,}000{,}000<40{,}498{,}125$. The shifts $\sqrt{\bar E/(4c_i)}$ are at most one. Substituting them in the Fourier bound from Theorem 88.1 gives $4R^{2B}e^{-(E+\bar E)T}$. The bilateral residual equality follows because each of $J_0X$ and $XJ_1$ is killed on one side. For a trial lying wholly in the bilateral tail use $\mathcal L_p\ge pI$ and maximize the scalar quadratic with linear term bounded by $2\|Q_0DQ_1\|_{\rm HS}\|X\|_{\rm HS}$. $\square$

The other three residual blocks in Proposition 86.3 still require estimation. This new physical estimate comes from the independent Codex CLI proof *Actual Markov cross-transfer control of the bilateral Fourier residual*, with all endpoint sums and exact contrasts retained. The true supplies, Gram operators and variational identity are those in §§85–87.

## 追加锚（本行以下为增补区）

## 89. Physical mixed Fourier residuals and the remaining middle/middle energy

At the exact cutoffs of Corollary 88.2, the squared physical Haar amplitude tails decay faster than three copies of the true pair rate. This controls both outer mixed Sylvester residuals, including the within-class off-diagonal Gram terms, and makes the full physical ridge energy equivalent to its exact finite Fourier compression. Inside that compression, the union of two sublinear Fourier strips has the required energy bound even with their interaction included. The energy still unestimated is an explicit middle/middle Schur expression. The all-contrast full-band assertion remains open.

### 89.1. Original preparation, Haar masses and spectral quantities

Fix $h\in(0,1]$, put $\delta_0=0$, $\delta_1=h$, and retain the physical transitions of (84.1):

$$
\begin{gathered}
r=\frac1{75},\qquad a=\frac{24}{25},\qquad b=\frac{79}{75},\qquad R=\frac ba=\frac{79}{72},\\
P=\frac{\mathbf1\mathbf1^{\mathsf T}}3,\qquad Q=I-P,\\
u_t=u\cos t+v\sin t,\qquad v_t=-u\sin t+v\cos t,\\
M_\delta(t)=P+rQ+r(u_tv_t^{\mathsf T}+\delta v_tu_t^{\mathsf T}).
\end{gathered}
\tag{89.1}
$$

Here $(u,v)$ ranges over ordered orthonormal frames of $\mathbf1^\perp$. All entries lie in $[a/3,b/3]$. The tensors are $\sqrt{M_{ij}}\,|i\rangle\langle j|$ in the column-transition convention. Each distinct physical orientation circle has period $\pi$. The original probability Haar measure $H_\delta$ gives each of the two circles mass $1/2$ for $\delta<1$; at $\delta=1$ duplicate circles are merged and the single physical circle has mass one. On a component of mass $w$, the orthonormal complex Fourier functions are $w^{-1/2}e^{2ikt}$ supported on that component. The real sine/cosine basis gives the same projections.

A legal supply has positive integer block lengths $\ell_b$ and $T=\sum_{b=1}^B\ell_b$. One frame is shared across all true blocks under each hypothesis; the two hypothesis frames are independent. For every original endpoint tuple $z=((i_b,j_b))_{b=1}^B$, keep exactly

$$
\begin{aligned}
v_{i,z}(M)[\omega]
 &=3^{-B/2}\prod_{\text{edges of }\omega}\sqrt{M_{x_kx_{k-1}}},\\
\|v_{i,z}(M)\|^2
 &=3^{-B}\prod_b(M^{\ell_b})_{i_bj_b},\\
\langle v_{0,z}(M),v_{1,z}(N)\rangle
 &=3^{-B}\prod_b(G(M,N)^{\ell_b})_{i_bj_b},\qquad
G(M,N)_{ij}=\sqrt{M_{ij}N_{ij}}.
\end{aligned}
\tag{89.2}
$$

Here $\omega$ ranges over legal path tuples with those endpoints. Different original endpoint tuples are orthogonal sectors. The amplitude has one stationary factor per true block, with no bridge normalization or new preparation at an artificial boundary. Let $U_i$ be synthesis by these vectors on $\mathscr H_i=\bigoplus_z L^2(H_{\delta_i})$. Then

$$
A_i=U_iU_i^*,\qquad J_i=U_i^*U_i,\qquad D=U_0^*U_1,\qquad
\operatorname{Tr}A_i=\operatorname{Tr}J_i=\|U_i\|_{\rm HS}^2=1,
\qquad \|U_i\|_{\rm op}\le1.
\tag{89.3}
$$

All operator spaces below consist of sector-preserving Hilbert--Schmidt maps; each formula is the direct sum over the genuine $z$. Every Gram entry is its exact Haar integral of (89.2), including the original orientation and endpoint weights. The global trace-one bound in (89.3) does not normalize any individual sector.

Write $E=E_{\rm pair}(h)=\min_{M\in\mathcal M_0,N\in\mathcal M_h}-2\log\rho(G(M,N))>0$. For a common $p>0$, Proposition 86.3 gives

$$
\begin{gathered}
\mathcal L_pX=J_0X+XJ_1+pX,\qquad
K_p=\langle D,\mathcal L_p^{-1}D\rangle,
\qquad F(p)=p^2\|\mathcal L_p^{-1}D\|_{\rm HS}^2,\\
d_T:=\|D\|_{\rm HS}^2=\operatorname{Tr}(A_0A_1)
 \le R^{2B}e^{-ET}.
\end{gathered}
\tag{89.4}
$$

Thus $K_p$ is the sum of the original weights $\lambda_{z,j}\mu_{z,k}|\langle a_{z,j},c_{z,k}\rangle|^2$ divided by $\lambda_{z,j}+\mu_{z,k}+p$; $F(p)$ uses the same weights times $p^2/(\lambda_{z,j}+\mu_{z,k}+p)^2$. Zero eigenvalues contribute zero. These denominators and the common ridge are never replaced by sector-dependent ones.

### 89.2. Scalar rate margin and physical amplitude trace tails

**Lemma 89.1 (An all-contrast margin at the original cutoffs).** Define

$$
\begin{gathered}
n_0=\left\lceil\frac{hT}{4000}\right\rceil,\qquad
n_1=\left\lceil\frac{h(1+h)T}{4000}\right\rceil,\qquad
s_i=1+\delta_i,\\
y_i=\frac{48h}{125s_i},\qquad
c_{h,i}=\frac{2}{1-e^{-4y_i}},\qquad
\gamma_h=\frac{3h^2}{15625}.
\end{gathered}
\tag{89.5}
$$

Let $P_i$ be the degree-at-most-$n_i$ Haar Fourier projection on every distinct orientation in every original sector, and $Q_i=I-P_i$. Then

$$
\begin{gathered}
\tau_i:=\|U_iQ_i\|_{\rm HS}^2
 =\operatorname{Tr}(Q_iJ_iQ_i)
 \le c_{h,i}e^{-\gamma_hT},\\
E\le C_Eh^2,\qquad C_E=\frac{158}{3110321},\qquad
\eta_h:=\gamma_h-3E
 \ge\frac{1924713}{48598765625}h^2>0.
\end{gathered}
\tag{89.6}
$$

These finite bounds are uniform in the true segmentation.

*Proof.* For real physical $M,N$ set $\Delta=(M+N)/2-G(M,N)\ge0$ entrywise. If $\xi>0$ is the right Perron vector of $G$, normalized by $\sum_j\xi_j=1$, then $a\le\rho(G)\le1$ and $\xi_j\le b/(3a)$. Column stochasticity and the scalar square-root identity imply

$$
\begin{aligned}
1-\rho(G)
 &=\sum_{i,j}\Delta_{ij}\xi_j,\\
\Delta_{ij}
 &=\frac{(M_{ij}-N_{ij})^2}{2(\sqrt{M_{ij}}+\sqrt{N_{ij}})^2},\\
1-\rho(G)&\le\frac{b}{8a^2}\|M-N\|_{\rm F}^2.
\end{aligned}
\tag{89.7}
$$

This is the upper transfer estimate (15.5). Choosing the same actual ordered frame under the two hypotheses gives $M_h-M_0=rh\,v_tu_t^{\mathsf T}$ and squared Frobenius distance $r^2h^2$. Consequently, as also recorded in (47.2),

$$
E\le-2\log(1-d_0h^2)
 \le\frac{2d_0h^2}{1-d_0h^2}
 \le C_Eh^2,\qquad
 d_0=\frac{br^2}{8a^2}=\frac{79}{3110400}.
\tag{89.8}
$$

This uses a genuine pair, including at $h=1$, rather than a small-$h$ expansion or a changed least-favorable rate.

For a component $o$ of original Haar mass $w_{i,o}$, let $\widehat v_{i,o,z,k}$ be the period-$\pi$ Fourier coefficient in (85.2). Parseval and (85.4) identify the physical amplitude remainder with the trace tail exactly:

$$
\begin{aligned}
\tau_i
 &=\sum_{o,z}w_{i,o}\sum_{|k|>n_i}\|\widehat v_{i,o,z,k}\|^2\\
 &\le\frac{2}{1-e^{-4y}}
       \exp\{k_iTy^2-4(n_i+1)y\},\qquad
k_i=\frac{r^2s_i^2\sinh(2)^2}{2a},\quad 0<y\le1.
\end{aligned}
\tag{89.9}
$$

There is no endpoint-count prefactor. Since $\sinh(2)<15/4$ and $r^2/(2a)=1/10800$, we have $k_i<s_i^2/768$. The shifts in (89.5) satisfy $0<y_i\le48/125<1$, while $n_i+1\ge hs_iT/4000$. Hence

$$
k_iTy_i^2-4(n_i+1)y_i
 \le\left(\frac{3}{15625}-\frac{6}{15625}\right)h^2T
 =-\gamma_hT.
\tag{89.10}
$$

The masses sum to one, also after merging at $h=1$. Finally,
$3/15625-3C_E=1924713/48598765625>0$, proving (89.6). $\square$

Haar orthogonality also gives the exact positive deletion identity

$$
A_i=U_iP_iU_i^*+U_iQ_iU_i^*,\qquad
A_i-U_iP_iU_i^*\ge0,\qquad
\operatorname{Tr}(A_i-U_iP_iU_i^*)=\tau_i.
\tag{89.11}
$$

This assertion concerns the stated Haar label space. An unweighted Fourier projection for an arbitrary Borel prior does not supply this identity. Transfer to the original prior scope below uses Theorem 86.2.

### 89.3. Exact mixed residuals and compression error

Use the exact within-class blocks

$$
A_i^L=P_iJ_iP_i,\qquad B_i=P_iJ_iQ_i,\qquad C_i^H=Q_iJ_iQ_i,
\qquad D_{ab}=P_{0,a}DP_{1,b},\quad P_{i,0}=P_i,\ P_{i,1}=Q_i.
\tag{89.12}
$$

Here $A_i^L$ is a label Gram, not a trace-renormalized physical state. The synthesis factorization (89.3) proves

$$
\|B_i\|_{\rm op}^2\le\tau_i,\qquad
\|D_{01}\|_{\rm HS}^2\le\tau_1,\qquad
\|D_{10}\|_{\rm HS}^2\le\tau_0,\qquad
\|D_{11}\|_{\rm HS}^2\le\tau_0\tau_1.
\tag{89.13}
$$

For example $B_i=(U_iP_i)^*U_iQ_i$, with $\|U_iP_i\|_{\rm op}\le1$ and $\|U_iQ_i\|_{\rm op}^2\le\tau_i$. For the last inequality use
$\|(U_0Q_0)^*U_1Q_1\|_{\rm HS}^2\le\|U_0Q_0\|_{\rm op}^2\|U_1Q_1\|_{\rm HS}^2$. These are bounds on the whole sector direct sum, without a factor $9^B$.

**Theorem 89.2 (Mixed residuals with a strict exponential margin).** For $p>0$ solve the finite, exact compressed Sylvester equation

$$
A_0^LX_p+X_pA_1^L+pX_p=D_{00},\qquad X_p=P_0X_pP_1,
\qquad k_p=\langle D_{00},X_p\rangle,\quad f_p=p^2\|X_p\|_{\rm HS}^2.
\tag{89.14}
$$

Extend $X_p$ by zero to the full label space. With $R_p=D-\mathcal L_pX_p$, one has

$$
\begin{gathered}
(R_p)_{00}=0,\qquad
(R_p)_{01}=D_{01}-X_pB_1,\qquad
(R_p)_{10}=D_{10}-B_0^*X_p,\qquad
(R_p)_{11}=D_{11},\\
\|R_p\|_{\rm HS}^2
 \le2(\tau_0+\tau_1)(1+d_T/p^2)+\tau_0\tau_1,\\
K_p=k_p+\langle R_p,\mathcal L_p^{-1}R_p\rangle,
\qquad 0\le K_p-k_p\le\|R_p\|_{\rm HS}^2/p.
\end{gathered}
\tag{89.15}
$$

At the original common ridge $p_*=e^{-ET}$, one may take
$C_h=4(c_{h,0}+c_{h,1})+c_{h,0}c_{h,1}$ to obtain

$$
\begin{aligned}
\|R_{p_*}\|_{\rm HS}^2
 &\le C_hR^{2B}e^{-(\gamma_h-E)T}
  =C_hR^{2B}e^{-(2E+\eta_h)T},\\
0\le K_{p_*}-k_{p_*}
 &\le C_hR^{2B}e^{-(\gamma_h-2E)T}
  =C_hR^{2B}e^{-(E+\eta_h)T}.
\end{aligned}
\tag{89.16}
$$

Each mixed block separately has squared norm at most
$2\tau_i(1+d_T/p^2)$, with its high-side index $i$. The high/high block has squared norm at most $\tau_0\tau_1\le c_{h,0}c_{h,1}e^{-2\gamma_hT}$.

*Proof.* The compressed Sylvester operator is at least $pI$, so its inverse exists even with zero Gram modes, and

$$
k_p=\langle X_p,\mathcal L_pX_p\rangle\ge0,\qquad
\|X_p\|_{\rm HS}^2\le\frac{\|D_{00}\|_{\rm HS}^2}{p^2}\le\frac{d_T}{p^2}.
\tag{89.17}
$$

Direct block multiplication gives the four residuals in (89.15). In particular neither $J_0X_p$ nor $X_pJ_1$ contributes to high/high. Inequality (89.13) and $\|V-W\|^2\le2\|V\|^2+2\|W\|^2$ give the residual bound, including the terms $Q_0J_0P_0X_p$ and $X_pP_1J_1Q_1$. Since $X_p$ solves the Galerkin equation, its full variational value in Proposition 86.3 equals $k_p$. Completing the square gives the energy identity; positivity of $\mathcal L_p^{-1}\le p^{-1}I$ gives its error bound. Finally $d_T/p_*^2\le R^{2B}e^{ET}$ and (89.6) imply (89.16). The stated $C_h$ absorbs all smaller terms for $T>0$. $\square$

### 89.4. Exact energy equivalence and the original prior scope

**Corollary 89.3 (Equivalent retained energy).** Fix $h\in(0,1]$ and any sequence of legal supplies with $B=o(T)$. Then

$$
K_{H,p_*}\le e^{-ET+o(T)}
\quad\Longleftrightarrow\quad
k_{p_*}\le e^{-ET+o(T)}.
\tag{89.18}
$$

Here the subscript $H$ emphasizes the pair of full physical Haar priors. By Theorem 86.2, either side is equivalent to

$$
F_\pi(e^{-sT})\le e^{-(E+s)T+o(T)}
$$

for **every fixed pair of allowed independent Borel priors and every fixed $0<s<E$**, and also to the full-family minimax upper bound $e^{-ET+o(T)}$ for genuine collective binary measurements. If this bound is proved, the minimax exponent is exactly $E$; the resulting floor upper bound holds uniformly over all allowed priors, including supply-dependent, atomic and singular priors, and all $s\ge0$. No assertion of exact Bayes exponent for each singular prior pair follows.

*Proof.* The nonnegative error in (89.16) has an exponent strictly better than $E$ because $\eta_h>0$ and $B=o(T)$, proving (89.18). To retain the precise scope of §86, let $N_T=9^B\binom{T+8}{8}$ and let $1\le L_T\le C_h^{\rm dom}(T+1)$ be its Haar domination constant. Lemma 86.1 and Theorem 86.2 give, for every allowed prior pair $\pi$ and every common $q>0$,

$$
\begin{aligned}
R_{\rm minimax}^*
 &\le8L_T(K_{H,p_*}+N_Tp_*/4),\\
F_\pi(q)&\le4L_Tq(K_{H,p_*}+N_Tp_*/4).
\end{aligned}
\tag{89.19}
$$

Since $\log N_T=o(T)$, the proposed estimate on $k_{p_*}$ would give the claimed uniform upper bounds via (89.16). These are uniform in the priors and $s$ on the stated supply sequence. No new uniform rate over all supply sequences is assumed. Conversely §86 supplies the Haar energy bound from its fixed-prior, fixed-$s$ band. $\square$

There is also an exact comparison with the retained floor:

$$
\big|\sqrt{F(p)}-\sqrt{f_p}\big|
 \le\|R_p\|_{\rm HS},\qquad
\sup_{0\le s\le E}\|R_{e^{-sT}}\|_{\rm HS}^2
 \le C_hR^{2B}e^{-(2E+\eta_h)T}.
\tag{89.20}
$$

Indeed $\mathcal L_p^{-1}D=X_p+\mathcal L_p^{-1}R_p$ and $\|p\mathcal L_p^{-1}\|\le1$; the bound in (89.15) is no larger for $p\ge p_*$. Thus the desired floor rate on $[0,E]$ is equivalent to that for $f_{e^{-sT}}$. The compressed eigenvalues have not been relabeled as the original ones: (89.15) and (89.20) are the actual transfer statements. In particular a small residual does not bound $k_{p_*}$; its energy remains to be proved.

### 89.5. The outer Schur feedback is controlled

Split the full Hilbert--Schmidt space into the retained low/low rectangle $L$ and its orthogonal complement $N$, and write

$$
\mathcal L_p=
\begin{pmatrix}\mathcal A_p&\mathcal B_p\\\mathcal B_p^*&\mathcal C_p\end{pmatrix},
\qquad \mathcal A_p,\mathcal C_p\ge pI,
\qquad b_T=\sqrt{\tau_0}+\sqrt{\tau_1}.
\tag{89.21}
$$

Here $\mathcal A_p$ is exactly the operator in (89.14). By (89.13), $\|\mathcal B_p\|\le b_T$, whence

$$
\begin{aligned}
\big\|\mathcal A_p^{-1/2}\mathcal B_p\mathcal C_p^{-1}
\mathcal B_p^*\mathcal A_p^{-1/2}\big\|
 &\le b_T^2/p^2,\\
\frac{b_T^2}{p_*^2}
 &\le2(c_{h,0}+c_{h,1})e^{-(\gamma_h-2E)T}=o(1).
\end{aligned}
\tag{89.22}
$$

Therefore, whenever $b_T^2/p^2<1$, the exact outer Schur complement satisfies

$$
\mathcal A_p-\mathcal B_p\mathcal C_p^{-1}\mathcal B_p^*
 \ge(1-b_T^2/p^2)\mathcal A_p.
\tag{89.23}
$$

There is no remaining uncontrolled outer low/high feedback at (89.5). Theorem 88.1's additive estimate for high/high remains valid; at these cutoffs its $4R^{2B}e^{-2ET}$ bound is weaker than the physical amplitude-product bound in (89.13).

This does not bound the energy within $\mathcal A_p$. Applying Theorem 87.1 at the linear degrees $n_i$ yields only $A_i^L\ge e^{-C_i(n_i+B+\log(T+1))}P_i$, with a potentially extensive inverse loss. Its allocation hypotheses hold eventually for these cutoffs and $B=o(T)$, but the resulting $O_h(T)$ loss cannot be called $o(T)$.

### 89.6. Coercivity on the union of two sublinear Fourier strips

Fix an integer $m=m(T)=o(T)$, for example $\lfloor T^{2/3}\rfloor$, eventually smaller than both $n_i$. Let $I_i\le P_i$ project onto degrees $|k|\le m$, and put $\mathsf M_i=P_i-I_i$. The symbols $\mathsf M_i$ denote label projections, not physical transition matrices. The union of the two inner strips is the subspace

$$
W=\{X=P_0XP_1:\mathsf M_0X\mathsf M_1=0\},\qquad
X=\begin{pmatrix}X_{00}&X_{01}\\X_{10}&0\end{pmatrix}
\quad\text{in the }(I_i,\mathsf M_i)\text{ decomposition}.
\tag{89.24}
$$

**Lemma 89.4 (Union coercivity including interaction).** Suppose $I_iJ_iI_i\ge\kappa_i I_i$, with $0<\kappa_i\le1$. Put $\widehat U_i=U_iP_i$. For every $X\in W$ and every $p>0$,

$$
e_p(X):=\|\widehat U_0X\|_{\rm HS}^2+
\|X\widehat U_1^*\|_{\rm HS}^2+p\|X\|_{\rm HS}^2
 \ge\frac{\kappa_0\kappa_1}{6}\|X\|_{\rm HS}^2.
\tag{89.25}
$$

*Proof.* The middle-1 columns of $\widehat U_0X$ and the middle-0 rows of $X\widehat U_1^*$ give, as separate terms in the two squared norms,

$$
\kappa_0\|X_{01}\|_{\rm HS}^2+
\kappa_1\|X_{10}\|_{\rm HS}^2\le e_p(X).
\tag{89.26}
$$

The inner-1 columns of the first norm, together with $\|U_0\mathsf M_0\|_{\rm op}\le1$, also imply

$$
\begin{aligned}
\sqrt{\kappa_0}\|X_{00}\|_{\rm HS}
&\le\|U_0I_0X_{00}\|_{\rm HS}\\
&\le\|U_0I_0X_{00}+U_0\mathsf M_0X_{10}\|_{\rm HS}
       +\|U_0\mathsf M_0X_{10}\|_{\rm HS}\\
&\le\sqrt{e_p(X)}+\|X_{10}\|_{\rm HS}
 \le(1+\kappa_1^{-1/2})\sqrt{e_p(X)}.
\end{aligned}
$$

Hence $\|X_{00}\|^2\le4e_p(X)/(\kappa_0\kappa_1)$, while (89.26) bounds the other two blocks. Their sum is at most $6e_p(X)/(\kappa_0\kappa_1)$. This proof includes the exact coupling between the strips; it assumes no invariance or diagonal approximation of the three rectangles. $\square$

For the actual stationary supplies, Theorem 87.1 gives
$\kappa_i=e^{-C_i(m+B+\log(T+1))}$ uniformly over all original sectors, with the actual Haar masses and the merged circle when $h=1$. Its hypotheses hold eventually: $\max_b\ell_b\ge T/B\to\infty$ and $T\ge5m+9+6B$ when $m,B=o(T)$.

Let $\widehat{\mathcal L}_p$ be the exact compressed Sylvester operator of (89.14), $d=D_{00}$, $d_W$ its projection to $W$, and $\mathcal A_W=W\widehat{\mathcal L}_pW$. Define $x_W=\mathcal A_W^{-1}d_W$. Lemma 89.4 gives the physical energy bound on the entire union,

$$
e_W:=\langle d_W,\mathcal A_W^{-1}d_W\rangle=e_p(x_W)
 \le\frac{6}{\kappa_0\kappa_1}\|d_W\|_{\rm HS}^2
 \le\frac{6R^{2B}}{\kappa_0\kappa_1}e^{-ET}
 \le e^{-ET+o(T)}.
\tag{89.27}
$$

The last inequality holds for $B=o(T)$ and $m=o(T)$, in particular at $p=p_*$. It controls arbitrary interaction of the two strips rather than just a trial supported wholly in either one.

### 89.7. The exact remaining middle/middle Schur energy

The complement of $W$ inside the retained space is $\mathsf M_0\,\mathrm{HS}\,\mathsf M_1$. Define its exact same-class blocks and Sylvester operator by

$$
C_i^M=\mathsf M_iJ_i\mathsf M_i,\qquad
L_i=I_iJ_i\mathsf M_i,\qquad
\mathcal C_MY=C_0^MY+YC_1^M+pY.
\tag{89.28}
$$

The off-diagonal block $\mathcal B_M$ maps a middle/middle $Y$ to $W$ by

$$
(\mathcal B_MY)_{01}=L_0Y,\qquad
(\mathcal B_MY)_{10}=YL_1^*,\qquad
(\mathcal B_MY)_{00}=0,\qquad
\mathcal B_M^*X=L_0^*X_{01}+X_{10}L_1.
\tag{89.29}
$$

In particular, the actual feedback in the remaining source is explicit. Set

$$
\mathcal S_M=\mathcal C_M-\mathcal B_M^*\mathcal A_W^{-1}\mathcal B_M,
\qquad
r_M=\mathsf M_0D\mathsf M_1-L_0^*(x_W)_{01}-(x_W)_{10}L_1.
\tag{89.30}
$$

**Proposition 89.5 (Exact residual energy).** For every $p>0$,

$$
\mathcal S_M\ge pI,\qquad
k_p=e_W+\mathcal E_M(p),\qquad
\mathcal E_M(p):=\langle r_M,\mathcal S_M^{-1}r_M\rangle
 =\sum_z\langle r_{M,z},\mathcal S_{M,z}^{-1}r_{M,z}\rangle\ge0.
\tag{89.31}
$$

*Proof.* The retained operator has blocks $\bigl(\begin{smallmatrix}\mathcal A_W&\mathcal B_M\\\mathcal B_M^*&\mathcal C_M\end{smallmatrix}\bigr)$ on $W$ and middle/middle. Completing the square in its $W$ variable gives (89.30)--(89.31). At fixed $Y$, its quadratic form is at least $p(\|X_W\|^2+\|Y\|^2)$. Minimizing over $X_W$ therefore leaves at least $p\|Y\|^2$, proving $\mathcal S_M\ge pI$. The adjoint in (89.29) gives exactly the two displayed Gram-feedback terms. $\square$

Combining (89.16), (89.27) and (89.31), at $p_*=e^{-ET}$ one has

$$
K_{H,p_*}=e_W+\mathcal E_M(p_*)+\varepsilon_{\rm out},\qquad
0\le\varepsilon_{\rm out}\le C_hR^{2B}e^{-(E+\eta_h)T}.
\tag{89.32}
$$

Consequently, for any fixed such choice of $m=o(T)$ and any legal supply sequence with $B=o(T)$, the necessary and sufficient remaining energy condition for the full band of §86 is

$$
\boxed{\quad
\mathcal E_M(e^{-ET})
 =\sum_z\langle r_{M,z},\mathcal S_{M,z}^{-1}r_{M,z}\rangle
 \le e^{-ET+o(T)}.
\quad}
\tag{89.33}
$$

For the residual-norm route, $\mathcal S_M\ge pI$ makes the following concrete estimate sufficient:

$$
\boxed{\quad
\sum_z\big\|
 (\mathsf M_0D\mathsf M_1)_z
 -(\mathsf M_0J_0I_0)_z(x_W)_{01,z}
 -(x_W)_{10,z}(I_1J_1\mathsf M_1)_z
 \big\|_{\rm HS}^2
 \le e^{-2ET+o(T)}.
\quad}
\tag{89.34}
$$

This squared-norm estimate is not claimed necessary. It is the first unproved cancellation estimate along this residual route. Every entry comes from (89.2) with the original independent Haar measures and a shared frame throughout the true blocks; $x_W$ is the uniquely defined solve whose energy was bounded in (89.27).

An alternative sufficient Schur route would prove, for the actual kernels,

$$
\begin{gathered}
\Theta_M=\mathcal C_M^{-1/2}\mathcal B_M^*\mathcal A_W^{-1}
          \mathcal B_M\mathcal C_M^{-1/2},\\
1-\|\Theta_M\|\ge e^{-o(T)},\qquad
\|\mathcal C_M^{-1/2}r_M\|_{\rm HS}^2\le e^{-ET+o(T)}.
\end{gathered}
\tag{89.35}
$$

Indeed the inverse energy is at most $(1-\|\Theta_M\|)^{-1}\|\mathcal C_M^{-1/2}r_M\|^2$. Generic positivity gives only $1-\|\Theta_M\|\ge p/(2+p)$, since $\mathcal S_M\ge pI$ and $\mathcal C_M\le(2+p)I$ by (89.3). At $p=p_*$ that bound can lose a full factor $e^{ET}$ and does not prove (89.35).

### 89.8. Why the present estimates stop here

Apply Theorem 88.1 at the inner degree $m$ and compress its tails to the middle/middle rectangle. With $c_0=12r^2$, $c_1=12r^2(1+h)^2$ and the same $\Lambda_c$ as in §88,

$$
\begin{aligned}
\|\mathsf M_0D\mathsf M_1\|_{\rm HS}^2
 &\le4R^{2B}\exp\left\{-ET
 -T\Lambda_{c_0}\left(\frac{m+1}{T}\right)
 -T\Lambda_{c_1}\left(\frac{m+1}{T}\right)\right\},\\
T\Lambda_{c_0}\left(\frac{m+1}{T}\right)
 +T\Lambda_{c_1}\left(\frac{m+1}{T}\right)
 &=2\left(\frac1{c_0}+\frac1{c_1}\right)\frac{(m+1)^2}{T}=o(T)
 \quad\text{eventually}.
\end{aligned}
\tag{89.36}
$$

Thus this gain is nonnegative but sublinear, and gives only an upper bound $e^{-ET+o(T)}$, not a matching asymptotic value or the squared residual rate in (89.34).

The exact Gram positivity gives an equally explicit limitation for the feedback. Write $G_i^I=I_iJ_iI_i$ on the inner space and $t_i=\|C_i^M\|_{\rm op}\le1$. By its Gram Schur inequality,

$$
L_i^*(G_i^I)^{-1}L_i\le C_i^M,\qquad
\|L_0^*(x_W)_{01}+(x_W)_{10}L_1\|_{\rm HS}^2
 \le(t_0+t_1)e_W.
\tag{89.37}
$$

For the second bound, put
$a_0=\|(G_0^I)^{1/2}(x_W)_{01}\|_{\rm HS}$ and
$a_1=\|(x_W)_{10}(G_1^I)^{1/2}\|_{\rm HS}$. The first inequality bounds the two feedback norms by $\sqrt{t_0}a_0$ and $\sqrt{t_1}a_1$. The separate column and row contributions used in the proof of (89.26) give $a_0^2+a_1^2\le e_W$. Cauchy--Schwarz proves (89.37).

Equations (89.27), (89.36) and (89.37), combined by absolute values, give only $\|r_M\|_{\rm HS}^2\le e^{-ET+o(T)}$. They do not give (89.34), which needs a further $E$ in the squared residual exponent. Cancellation of the actual cross source against its two same-class Gram feedback terms, or adequate control of the weaker exact energy (89.33), remains missing. Taking an inner cutoff proportional to $T$ makes the additive Fourier gain extensive, but also makes the imported coercivity inverse loss extensive. No estimate here proves that those losses compensate.

Relative to the assigned chapters, §85 supplies the exact physical amplitude tails; (89.6) makes their exponent exceed $3E$. This settles the mixed blocks left unestimated after §88, as well as the outer Schur feedback. Section 86 supplies the exact ridge and prior-scope equivalences; (89.18) reduces its open energy to the exact retained Gram problem. Section 87 supplies sublinear-degree coercivity; Lemma 89.4 controls the interaction of its two low strips. Section 88's additive gain still does not settle the dressed middle/middle source. None of these steps removes endpoint masses, assumes Toeplitz Grams or angle-shift covariance, resamples frames, or substitutes an arbitrary positive-semidefinite pair for the stationary experiment.

The fixed-small-contrast theorem of base §§45--47 retains its exact scope: there is an unspecified $h_*>0$ such that its conclusions hold for every fixed $0<h<h_*$, with uniform original-prior upper bounds and the stated Haar/minimax conclusions. It does not resolve every prescribed $h\in(0,1]$, including $h=1$. Section 89 neither extends that interval nor asserts a full-band counterexample, a harmful common weighted physical mode, or an all-contrast minimax equality. Its unconditional results are the mixed residual estimates, exact compression error, and union-of-strips energy bound; (89.33) is the remaining physical question.

This standalone addition derives from the complete independent Codex CLI proof *Mixed Fourier residuals for the genuine stationary MPS Haar experiment*, 9 December 2026, `independent-proof.txt`. Its Theory inputs are Continuation I §§84.1--84.2, 85--88 and base (15.5), §§45--47 at commit `4ac9427cdbce5cee90e742e4b6963e0508081bf9`; read-only comparison confirmed both relevant source files agree with that pin. The new deductions are source-derived proofs, with exact rational checks of the constants in (89.6) and (89.10). No worldwide novelty, Pro review, Lean/kernel verification, or official acceptance is claimed.

## 追加锚（本行以下为增补区）

## 90. Physical count parity and exact linear-degree Haar moments

There is a genuine 64-outcome projective measurement on the original supplied paths whose full physical ridge is equivalent, at the pair exponent, to the unmeasured ridge of §86. After this measurement each orientation has exact polynomial columns of linear degree, with Haar moment matrices of bandwidth at most nine and condition number at most $(79/72)^9$. The proof controls the full Sylvester inverse, including every within-class and cross-orientation interaction. It does not prove the unrestricted Haar ridge bound. Exact positive physical quadrature and an inverse-free common compression give a second finite formulation of the remaining synthesis-Gram problem.

### 90.1. Original physical experiment and conventions

Use the real stationary transitions of (84.1) and (89.1), with $\delta_0=0$, $\delta_1=h$, fixed $0<h\le1$, and

$$
r=\frac1{75},\qquad a=\frac{24}{25},\qquad b=\frac{79}{75},\qquad
R=\frac ba=\frac{79}{72}.
\tag{90.1}
$$

Write $q_{\delta,e}(t)=M_\delta(t)_{ij}$ for $e=(i,j)$ on a fixed physical orientation. Each $q_{\delta,e}$ is a real trigonometric polynomial of degree at most one in $e^{2it}$, and $a/3\le q_{\delta,e}\le b/3$. Both real orientation circles are retained for $\delta<1$. At $\delta=1$ merge the duplicate physical labels first. Thus $c_\delta=2$ for $\delta<1$ and $c_1=1$. Physical probability Haar assigns angular probability $dt/\pi$ within each circle and component mass $1/c_\delta$.

A true supply has positive integer lengths $\ell_1,\ldots,\ell_B$ and $T=\sum_b\ell_b$. One frame is shared throughout the supply under each hypothesis. The two frame priors $\pi_0,\pi_1$ are independent Borel probabilities on the distinct physical matrices. The finite statements allow supply-dependent priors; no density is assumed. Every asymptotic statement fixes $h$ and a legal supply sequence with $B=o(T)$. Its remainder is not asserted uniform over all such sequences.

Keep all original endpoint tuples $z=((i_b,j_b))_{b=1}^B$ and their unnormalized vectors:

$$
\begin{aligned}
v_{M,z}[\omega]&=3^{-B/2}\prod_{\text{edges of }\omega}\sqrt{M_{x_kx_{k-1}}},
&\rho_{M,\mathcal S}&=\bigoplus_z v_{M,z}v_{M,z}^{\mathsf T},\\
\|v_{M,z}\|^2&=3^{-B}\prod_b(M^{\ell_b})_{i_bj_b},
&\operatorname{Tr}\rho_{M,\mathcal S}&=1,\\
H_z(M,N)&:=\langle v_{M,z},v_{N,z}\rangle
=3^{-B}\prod_b(G(M,N)^{\ell_b})_{i_bj_b},
&G(M,N)_{ij}&=\sqrt{M_{ij}N_{ij}}.
\end{aligned}
\tag{90.2}
$$

The index $(i,j)$ denotes the column transition $j\to i$. There is exactly one stationary factor $1/3$ per true block. No new preparation is made at any internal boundary. The original tensors $\sqrt{M_{ij}}\,|i\rangle\langle j|$ retain length-one injectivity and the uniform ground-state spectral-gap lower bound $41/81$ for the parent Hamiltonian of base §1, with its stated open or periodic boundary convention. The transfer gap proved below is a separate estimate. No parent-gap claim is made for a newly constructed postmeasurement Hamiltonian.

Set $A=\int\rho_{M,\mathcal S}\,d\pi_0(M)$, $C=\int\rho_{N,\mathcal S}\,d\pi_1(N)$ and

$$
E=E_{\rm pair}(h)=\min_{M\in\mathcal M_0,N\in\mathcal M_h}-2\log\rho(G(M,N))>0.
\tag{90.3}
$$

For synthesis $U_i$ on $\bigoplus_zL^2(\pi_i)$ put $J_i=U_i^*U_i$ and $D=U_0^*U_1$. On sector-preserving Hilbert--Schmidt maps use

$$
\mathcal L_pX=J_0X+XJ_1+pX,\qquad
K_p=\langle D,\mathcal L_p^{-1}D\rangle,
\qquad \|D\|_{\rm HS}\le R^B e^{-ET/2}.
\tag{90.4}
$$

These are the actual spectral quantities of Proposition 86.3: $K_p$ has weights $\lambda\mu|\langle a,c\rangle|^2$ and denominator $\lambda+\mu+p$, and $F(q)$ has the same weights times $q^2/(\lambda+\mu+q)^2$. Endpoint masses and prior weights remain in $\lambda,\mu$; $p$ and $q$ are common to every sector. The last bound is Lemma 86.1, obtained by summing over all $9^B$ endpoint tuples. All logarithms are natural.

### 90.2. Count parity, exact columns and a linear span

For a legal path tuple let $n=(n_e)_{e\in\{0,1,2\}^2}$ be its aggregate nine directed-transition counts. If $N_z(n)$ is the number of such path tuples in sector $z$, then

$$
\prod_{b=1}^B(X^{\ell_b})_{i_bj_b}=\sum_nN_z(n)x^n,
\qquad X=(x_{ij}).
\tag{90.5}
$$

The normalized sums of the physical words in each nonempty count group are orthonormal. All supplied vectors lie in their span, where their coordinates are exactly

$$
v_{\delta,z}(t)[n]=3^{-B/2}\sqrt{N_z(n)}\prod_eq_{\delta,e}(t)^{n_e/2}.
\tag{90.6}
$$

This is an isometric coordinate identification on a common physical support, not a measurement of the full count vector.

For $\epsilon\in\mathbb F_2^9$, define $\partial\epsilon\in\mathbb F_2^3$ by letting a nonloop edge $(i,j)$ contribute at both vertices and a loop contribute zero. Put $\beta_z=\sum_b(e_{i_b}+e_{j_b})$. Every legal count vector obeys

$$
\partial(n\bmod2)=\beta_z,\qquad
\sum_e(n_e\bmod2)=T\bmod2.
\tag{90.7}
$$

The incidence map has rank two, with image the even-sum vertex vectors. The total-parity functional is independent of it, since a loop changes total parity without changing incidence. Consequently

$$
\mathcal E_z(T)=\{\epsilon:\partial\epsilon=\beta_z,
\ |\epsilon|\equiv T\pmod2\},\qquad |\mathcal E_z(T)|=2^{9-3}=64.
\tag{90.8}
$$

Some masks have no legal realization for small $T$; their physical subspaces are zero. For a realizable mask write $n=2m+\epsilon$ and define

$$
b_{\delta,\epsilon}(t)=\prod_eq_{\delta,e}(t)^{\epsilon_e/2},
\qquad d_\epsilon=\frac{T-|\epsilon|}{2}.
\tag{90.9}
$$

The parity constraints make $d_\epsilon$ an integer, and $|\epsilon|\le T$ makes it nonnegative. Since $\sum_em_e=d_\epsilon$, factoring (90.6) gives the exact physical column

$$
v_{\delta,z,\epsilon}(t)
=b_{\delta,\epsilon}(t)
\sum_{k=-d_\epsilon}^{d_\epsilon}a_{\delta,z,\epsilon,k}e^{2ikt}.
\tag{90.10}
$$

The vectors $a_{\delta,z,\epsilon,k}$ include the factor $3^{-B/2}\sqrt{N_z(n)}$. Different masks have disjoint count support. Thus one orientation in one original sector has span dimension at most

$$
\sum_{\substack{\epsilon\in\mathcal E_z(T)\\|\epsilon|\le T}}
(2d_\epsilon+1)
=\sum_{\substack{\epsilon\in\mathcal E_z(T)\\|\epsilon|\le T}}
(T-|\epsilon|+1)\le64(T+1).
\tag{90.11}
$$

In particular both the original states and all their parity components lie in a common physical space of dimension at most

$$
d_T^{\rm lin}=64(c_0+c_h)9^B(T+1),\qquad c_0=2.
\tag{90.12}
$$

This includes the full circle span, independent of either prior, and is subexponential when $B=o(T)$.

### 90.3. A genuine 64-outcome measurement and the signed four-step gap

Choose a fixed bijection $s\mapsto\epsilon_z(s)$ from $\{1,\ldots,64\}$ to $\mathcal E_z(T)$ for each original endpoint tuple. Let $\Pi_s$ be the direct sum over $z$ of the projectors onto all legal physical words whose aggregate parity is $\epsilon_z(s)$. These real projectors are orthogonal and sum to the identity on the legal path space. If effects are required on the entire ambient edge space, add its unused orthogonal complement to one $\Pi_s$. There are still 64 outcomes. The measurement preserves coherence between all counts of a given parity; it does not read all counts or resample any frame.

**Lemma 90.1 (Uniform signed transfer gap).** For every actual transfer $G(M,N)$ with $M,N$ from either physical class, write $\rho=\rho(G)$ and put

$$
\kappa=(125/128)^{1/4},\qquad
\alpha=-\log\kappa=\tfrac14\log(128/125).
\tag{90.13}
$$

For any sign matrix $s\in\{\pm1\}^{3\times3}$ outside the eight matrices
$s_{ij}=\gamma\eta_i\eta_j$, $\gamma,\eta_i\in\{\pm1\}$, and every integer $\ell\ge1$,

$$
\big|((s\circ G)^\ell)_{ij}\big|
\le R\rho^\ell\kappa^{\ell-3}.
\tag{90.14}
$$

*Proof.* The entry band gives $a\le\rho\le1$: the lower bound follows from the minimum row sum, and the upper bound from column Cauchy--Schwarz. A positive right Perron vector $\xi$ satisfies $\max_i\xi_i/\min_i\xi_i\le R$ by comparing rows of $G$. Hence the auxiliary matrix

$$
P^G_{ij}=\frac{G_{ij}\xi_j}{\rho\xi_i}
\quad\hbox{is row stochastic},\qquad
P^G_{ij}\ge\frac{a}{3R}>\frac14,
\tag{90.15}
$$

where $4a^2-3b=329/625>0$. This row-stochastic conjugate is used only for the estimate; it does not alter the column-transition convention in (90.2).

We first prove the sign classification needed for cancellation. If the products $s_{ik}s_{kj}$ are independent of $k$ for every $i,j$, comparison of $k=i$ and $k=j$ makes all diagonal signs a common $\gamma$. Comparison with $k=0$ gives $s_{i0}s_{0j}=\gamma s_{ij}$. At endpoints $(0,0)$ one also gets $s_{0k}s_{k0}=1$, so $s_{0k}=s_{k0}$. Setting $\eta_i=s_{i0}$ proves $s_{ij}=\gamma\eta_i\eta_j$. There are eight distinct such matrices, since the eight choices of $\eta$ are identified in pairs by $\eta\mapsto-\eta$, for each of the two $\gamma$'s. By contraposition, every other one of the $512-8=504$ sign matrices has endpoints $i,j$ and distinct $k,k'$ with

$$
s_{ik}s_{kj}=-s_{ik'}s_{k'j}.
\tag{90.16}
$$

For every ordered outer endpoint pair $(u,v)$, append the factors $P^G_{ui}$ and $P^G_{jv}$ to these two two-step paths. The resulting four-step paths have opposite signs and each has weight at least $4^{-4}$. If positive and negative path weights are summed separately, their cancellation gives, entrywise,

$$
\big|((s\circ P^G)^4)_{uv}\big|
\le((P^G)^4)_{uv}-2\,4^{-4},\qquad
\|(s\circ P^G)^4\|_\infty\le1-6\,4^{-4}=\frac{125}{128}.
\tag{90.17}
$$

The absolute value here is taken after the signed matrix power. Powers of length at most three have row norm at most one, since $|s\circ P^G|=P^G$. Writing $\ell=4q+r_0$, $0\le r_0\le3$, submultiplicativity gives $\|(s\circ P^G)^\ell\|_\infty\le\kappa^{\ell-r_0}\le\kappa^{\ell-3}$. Finally
$s\circ G=\rho\,\operatorname{diag}(\xi)(s\circ P^G)\operatorname{diag}(\xi)^{-1}$, which proves (90.14). $\square$

**Proposition 90.2 (Exact parity filter and its physical error).** With
$H_{z,\epsilon}(M,N)=\langle\Pi_\epsilon v_{M,z},\Pi_\epsilon v_{N,z}\rangle$, for every $\epsilon\in\mathcal E_z(T)$,

$$
\left|H_{z,\epsilon}(M,N)-\frac{H_z(M,N)}{64}\right|
\le3^{-B}R^B\kappa^{T-3B}\rho(G(M,N))^T.
\tag{90.18}
$$

*Proof.* For $\chi_s(\epsilon)=\prod_es_e^{\epsilon_e}$, the exact character identity is

$$
\mathbf1_{\{n\bmod2=\epsilon\}}
=2^{-9}\sum_{s\in\{\pm1\}^9}\prod_es_e^{n_e+\epsilon_e},\qquad
H_{z,\epsilon}
=\frac{3^{-B}}{512}\sum_s\chi_s(\epsilon)
\prod_b((s\circ G)^{\ell_b})_{i_bj_b}.
\tag{90.19}
$$

The same sign matrix is used in every true block, just as the same pair of frames is used throughout. For a gauge sign $s_{ij}=\gamma\eta_i\eta_j$, the product of the signed powers equals $\gamma^T\prod_b\eta_{i_b}\eta_{j_b}$ times the unsigned product. By (90.7), $\chi_s(\epsilon)$ is that very sign. Each of the eight gauge contributions therefore becomes the original kernel, and their filtered sum is $H_z/64$. Apply (90.14) in every block to each of the other 504 contributions; $504/512\le1$ proves (90.18). No individual sector has been trace normalized. $\square$

### 90.4. The full ridge comparison and its precise exponent equivalence

Let $A^\Pi=\bigoplus_s\Pi_sA\Pi_s$ and $C^\Pi=\bigoplus_s\Pi_sC\Pi_s$ denote the actual measurement outputs, retaining their classical outcome. Identify each outcome's synthesis label space with the original $\bigoplus_zL^2(\pi_i)$, using $\epsilon_z(s)$ in sector $z$. Write $J_{i,s}$ and $D_s$ for these actual Gram operators, and put

$$
\Delta_T=R^B\kappa^{T-3B}.
\tag{90.20}
$$

Squaring (90.18), integrating against the original probability priors and summing over $9^B$ endpoint tuples cancels $3^{-2B}$. For same-class kernels use $\rho\le1$; for cross-class kernels use $\rho^T\le e^{-ET/2}$. Thus, for every $s$,

$$
\|J_{i,s}-J_i/64\|_{\rm op}
\le\|J_{i,s}-J_i/64\|_{\rm HS}\le\Delta_T,
\qquad
\|D_s-D/64\|_{\rm HS}\le\Delta_Te^{-ET/2}.
\tag{90.21}
$$

This includes all original endpoint sectors, arbitrary singular priors and the original component masses.

**Theorem 90.3 (Full physical ridge survives parity measurement).** For a common $p>0$ in every endpoint and outcome sector,

$$
\begin{aligned}
K_p^\Pi
&=\sum_{s=1}^{64}
\left\langle D_s,
\big(\mathcal L_{J_{0,s}}+\mathcal R_{J_{1,s}}+pI\big)^{-1}D_s\right\rangle,\\
|K_p^\Pi-K_{64p}|
&\le e^{-ET}\left[
\frac{2R^B\Delta_T+64\Delta_T^2}{p}
+\frac{R^{2B}\Delta_T}{32p^2}\right].
\end{aligned}
\tag{90.22}
$$

Here $\mathcal L_JX=JX$ and $\mathcal R_JX=XJ$. In particular, for $p_*=e^{-ET}$ and $B=o(T)$,

$$
|K_{p_*}^\Pi-K_{64p_*}|
\le e^{-(\alpha-E)T+o(T)}=o(e^{-ET}),
\qquad
K_{p_*}\le e^{-ET+o(T)}
\ \Longleftrightarrow\
K_{p_*}^\Pi\le e^{-ET+o(T)}.
\tag{90.23}
$$

The equivalence holds for any sequence of allowed independent prior pairs, and hence for the fixed physical Haar pair. It is an equivalence of the target upper bounds, not a proof of either bound.

*Proof.* Set $d=D/64$, $f_s=D_s-d$, and compare the actual operator in (90.22) with
$\mathcal B_p=\mathcal L_{J_0/64}+\mathcal R_{J_1/64}+pI=\mathcal L_{64p}/64$. Their difference has norm at most $2\Delta_T$ by (90.21). Both operators are at least $pI$, so their inverses have norm at most $1/p$, and the resolvent identity bounds the inverse difference by $2\Delta_T/p^2$. Changing the source in the actual inverse costs at most

$$
\frac{2\|d\|_{\rm HS}\|f_s\|_{\rm HS}+\|f_s\|_{\rm HS}^2}{p},
\qquad
\|d\|_{\rm HS}\le\frac{R^Be^{-ET/2}}{64},\quad
\|f_s\|_{\rm HS}\le\Delta_Te^{-ET/2}.
\tag{90.24}
$$

Changing the inverse at source $d$ costs at most $2\Delta_T\|d\|_{\rm HS}^2/p^2$. The 64 ideal energies sum exactly to $K_{64p}$, because each is $K_{64p}/64$. Summing these source and resolvent estimates gives (90.22). In particular, no low-mode, wide-mode, same-class or orientation block has been deleted from either inverse.

At $p_*$ the right side of (90.22) is

$$
2R^B\Delta_T+64\Delta_T^2
+\frac{R^{2B}\Delta_Te^{ET}}{32}.
\tag{90.25}
$$

Equation (89.8) supplies $E\le C_Eh^2$, $C_E=158/3110321$. Since $\log(1+x)\ge x/(1+x)$ for $x\ge0$,

$$
\alpha\ge\frac3{512}>2C_E\ge2E,
\qquad \frac3{512}-2C_E=\frac{9169171}{1592484352}>0.
\tag{90.26}
$$

Together with $\log\Delta_T=-\alpha T+B(\log R+3\alpha)$, this proves the first part of (90.23).

For the necessary ridge rescaling, keep the original physical eigenpairs and range projections $P_A,P_C$. Termwise,

$$
0\le K_p-K_{64p}
=\sum_{z,j,k}
\frac{63p\lambda_{z,j}\mu_{z,k}|\langle a_{z,j},c_{z,k}\rangle|^2}
{(\lambda_{z,j}+\mu_{z,k}+p)(\lambda_{z,j}+\mu_{z,k}+64p)}
\le\frac{63p}{4}\operatorname{Tr}(P_AP_C)
\le\frac{63p}{4}d_T^{\rm lin}.
\tag{90.27}
$$

This uses $\lambda\mu\le(\lambda+\mu)^2/4$ and (90.12). If $\varepsilon_T$ denotes the right side of (90.22), the finite implications are

$$
K_p^\Pi\le K_p+\varepsilon_T,\qquad
K_p\le K_p^\Pi+\varepsilon_T+63pd_T^{\rm lin}/4.
\tag{90.28}
$$

At $p_*$ the last term is $e^{-ET+o(T)}$ and $\varepsilon_T=o(e^{-ET})$. This proves both directions in (90.23), uniformly in the priors on the stated supply sequence. It does not claim $K_{p_*}^\Pi-K_{p_*}=o(e^{-ET})$; the comparison with that stronger accuracy is to $K_{64p_*}$. $\square$

The conclusion concerns a full weighted ridge, rather than trace-norm closeness of $A$ to its parity pinching. No such trace-norm closeness is asserted or needed.

### 90.5. Actual Haar moments at the entire linear degree

**Theorem 90.4 (Bounded-bandwidth Haar moment matrices).** Fix an original $z$, a nonempty parity component $\epsilon$, and one real physical orientation. Let $V_{\delta,z,\epsilon}$ have columns $a_{\delta,z,\epsilon,k}$ from (90.10), indexed by all $-d_\epsilon\le k\le d_\epsilon$. Its conditional-circle Haar output is exactly

$$
\begin{aligned}
\int_0^\pi v_{\delta,z,\epsilon}(t)v_{\delta,z,\epsilon}(t)^*\,\frac{dt}{\pi}
&=V_{\delta,z,\epsilon}\,T_{\delta,\epsilon}\,V_{\delta,z,\epsilon}^*,\\
(T_{\delta,\epsilon})_{kl}
&=\int_0^\pi b_{\delta,\epsilon}(t)^2e^{2i(k-l)t}\,\frac{dt}{\pi}.
\end{aligned}
\tag{90.29}
$$

These matrices are Toeplitz, with $(T_{\delta,\epsilon})_{kl}=0$ for $|k-l|>|\epsilon|$, and

$$
(a/3)^{|\epsilon|}I\le T_{\delta,\epsilon}\le(b/3)^{|\epsilon|}I,
\qquad \operatorname{cond}_2(T_{\delta,\epsilon})
\le R^{|\epsilon|}\le(79/72)^9.
\tag{90.30}
$$

The estimates hold on the entire coefficient space of dimension $2d_\epsilon+1=T-|\epsilon|+1$, including $d_\epsilon=\Theta(T)$.

*Proof.* Expanding (90.10) proves (90.29), with exactly the exponent $k-l$ from the outer product. The symbol $b_{\delta,\epsilon}^2=\prod_eq_{\delta,e}^{\epsilon_e}$ has trigonometric degree at most $|\epsilon|\le9$, proving the bandwidth. With this matrix convention the quadratic form is

$$
x^*T_{\delta,\epsilon}x
=\int_0^\pi b_{\delta,\epsilon}(t)^2
\left|\sum_{k=-d_\epsilon}^{d_\epsilon}x_ke^{-2ikt}\right|^2\frac{dt}{\pi}.
\tag{90.31}
$$

The physical entry band and Parseval give (90.30), without a degree-dependent loss. $\square$

For full physical Haar, sum the matrices $V_\sigma T_\sigma V_\sigma^*$ over the original orientation circles with weights $1/c_\delta$. Equivalently put the square roots of those weights in the respective $V_\sigma$. At $\delta=1$ use the merged circle of mass one. The orientations need not have orthogonal physical ranges; their actual interaction remains in the resulting mixture and its ridge. The same applies to all Fourier columns within a parity component.

For a general Borel prior the moment identity is still exact with its original component measure replacing $dt/\pi$ (and its component mass included). The Haar bandwidth and uniform lower bound need not survive. No unweighted Fourier projection on a singular measure is invoked. All complex exponentials here are coordinate notation for the original real experiment; conjugate Fourier pairs can be replaced by real sine/cosine columns. Neither the physical measure nor the admissible effects is changed to a complex Haar experiment.

The Toeplitz and conditioning assertions are specifically about the scalar moment matrices $T$ in (90.29). They are not assertions about $J_i$, $V_i^*V_i$, or a node Gram. Equations (90.22)--(90.30) preserve the full physical ridge while providing exact polynomial columns and uniformly conditioned full-degree Haar moments; they do not control the cross-hypothesis geometry of those columns.

### 90.6. Exact positive moment quadrature before any parity measurement

**Proposition 90.5 (Exact positive physical quadrature).** For any Borel prior on $\mathcal M_\delta$ and integer $T\ge1$, there is a positive atomic prior on its original physical support, with at most $64c_\delta(2T+1)$ nodes, which reproduces the entire original mixture exactly, simultaneously for every legal supply of total length $T$ and every original endpoint sector. Component probabilities are retained. The nodes and weights may depend on $T$ and on the prior.

*Proof.* Take two counts $n,n'$ from the same original sector, each of total $T$. Then

$$
\eta=(n+n')\bmod2,\qquad
\partial\eta=0,\quad |\eta|\equiv0\pmod2,\qquad
L_\eta=T-|\eta|/2.
\tag{90.32}
$$

There are exactly 64 masks satisfying these incidence and even-total constraints. For a realizable pair $|\eta|\le2T$ and $L_\eta$ is a nonnegative integer. Factoring the product of the two coordinates in (90.6) shows that each entry of the unpinched outer product is a real scalar multiple of

$$
b_{\delta,\eta}(t)\,P_{n,n'}(t),\qquad
\deg P_{n,n'}\le L_\eta.
\tag{90.33}
$$

Indeed $n+n'=2m+\eta$ and $\sum_em_e=L_\eta$. Notice the different degree indices: the column degree in (90.9) is $(T-|\epsilon|)/2$, whereas the outer-product degree here is $T-|\eta|/2$.

On one orientation the requisite real continuous moment functions are $b_{\delta,\eta}$ and $b_{\delta,\eta}\cos(2kt)$, $b_{\delta,\eta}\sin(2kt)$ for $1\le k\le L_\eta$. Their number is at most

$$
Q_T:=\sum_{\substack{\partial\eta=0,
\ |\eta|\ {m even}\\|\eta|\le2T}}(2L_\eta+1)
=\sum_{\substack{\partial\eta=0,
\ |\eta|\ {m even}\\|\eta|\le2T}}(2T-|\eta|+1)
\le64(2T+1).
\tag{90.34}
$$

The constant function $1$ is present for $\eta=0,k=0$. For the disjoint physical orientation circles take these functions separately, extending by zero to other components. There are at most $c_\delta Q_T$ coordinates and the sum of their component-constant coordinates is one. Their moment map is continuous on the compact physical support of the prior. Its integral lies in the convex hull of its image: approximate the map by finite sums, and use compactness of a finite-dimensional convex hull. In the affine hyperplane specified by the constant coordinate, the dimension is at most $c_\delta Q_T-1$. Linear-dependence elimination of a convex representation therefore gives at most $c_\delta Q_T$ support points with nonnegative weights summing to one. Deleting zero weights makes every retained weight positive. The component indicators ensure the original component probabilities are reproduced as well.

Matching these moments matches (90.33), hence every physical matrix entry, with its original $3^{-B}$ and count multiplicities. The functions depend on $T$ but not on $z$ or on the particular legal segmentation, so the same quadrature works simultaneously for all such supplies. At $\delta=1$ the orientation labels are merged before applying the argument. Every node is an actual real physical matrix in the prior's support, with the original parent-gap guarantee. Apply the construction separately to the two independent priors. $\square$

This is an exact finite-$T$ representation, rather than one fixed finite prior valid for all $T$. It also reproduces all parity outputs, by linearity of the physical measurement. It does not supply a subexponential inverse of a full normalized node Gram: the linear-size barrier of Theorem 84.6 remains compatible with this quadrature.

### 90.7. A common physical compression with no Gram inverse

The remaining problem can be written as a finite pair without confusing a moment matrix with a physical spectrum. In each original sector, collect all coefficient columns in (90.10), for every admissible parity and original orientation, into $V_i$. Let $\phi_i(M)$ have entries $b_{\delta_i,\epsilon}(t)e^{2ikt}$ on the component containing $M$ and zero on the other orientations. With the original prior probabilities put

$$
H_i=\int\phi_i(M)\phi_i(M)^*\,d\pi_i(M),\qquad
A_z=V_0H_0V_0^*,\qquad C_z=V_1H_1V_1^*.
\tag{90.35}
$$

Before parity measurement $H_i$ includes the moments between different parity features. They are not discarded. To retain both classes in the same physical coordinates, set

$$
\begin{gathered}
V=[V_0\ V_1],\qquad S_z=V^*V,\qquad
H_0^{\rm emb}=\operatorname{diag}(H_0,0),\quad
H_1^{\rm emb}=\operatorname{diag}(0,H_1),\\
\widehat A_z=S_z^{1/2}H_0^{\rm emb}S_z^{1/2},\qquad
\widehat C_z=S_z^{1/2}H_1^{\rm emb}S_z^{1/2}.
\end{gathered}
\tag{90.36}
$$

**Proposition 90.6 (Exact joint spectral preservation).** The pair $(\widehat A_z,\widehat C_z)$ preserves the original nonzero spectra, mutual eigenvector overlaps, $K_p$ and $F(q)$, after direct summation over the original $z$. Its size per sector is at most $64(c_0+c_h)(T+1)$; it requires no inverse of $S_z$.

*Proof.* The polar decomposition is $V=W S_z^{1/2}$, with $W$ an isometry on $\operatorname{supp}S_z$. Both matrices in (90.36) are supported there, and $W\widehat A_zW^*=A_z$, $W\widehat C_zW^*=C_z$. The same isometry acts on both classes, so it preserves their spectral overlaps as well as eigenvalues. Zero coefficient modes can be retained without effect. The dimension bound follows from (90.11). $\square$

For completeness these synthesis Grams are finite count-coefficient matrices. If $c_{i,n,\xi}$ is the coefficient of the appropriate $e^{2ikt}$ in $\prod_eq_{\delta_i,e}^{(n_e-\epsilon_e)/2}$, with $\xi=(\sigma,\epsilon,k)$ and value zero when the count parity does not match, then

$$
(V_i^*V_j)_{\xi\zeta}
=3^{-B}\sum_nN_z(n)\overline{c_{i,n,\xi}}\,c_{j,n,\zeta}.
\tag{90.37}
$$

This includes the cross-class and cross-orientation entries. Coefficient columns of distinct count parities are physically orthogonal. Formula (90.36) still keeps the off-parity moments of (90.35) in the unmeasured experiment. The same construction applied within each parity gives the exact measured states of (90.29). In all cases the eigenvalues to be cut off, if desired, are those of $\widehat A_z,\widehat C_z$, not those of an unweighted moment matrix.

### 90.8. Physical moment error and a full-ridge cutoff certificate

An optional finite certificate makes the remaining scope quantitative. Suppose positive approximate moments $\widetilde H_i$ in the exact compression (90.36) give trace-one physical mixtures $\widetilde A,\widetilde C$. Their physical trace error is exactly

$$
\delta_{\rm phys}
=\sum_z\left\{
\|S_z^{1/2}(H_0-\widetilde H_0)^{\rm emb}S_z^{1/2}\|_1
+\|S_z^{1/2}(H_1-\widetilde H_1)^{\rm emb}S_z^{1/2}\|_1
\right\}.
\tag{90.38}
$$

The equality follows from the common polar isometry. Unweighted moment error alone is not substituted for (90.38); if $S_z$ is also approximated its additional physical error must be bounded.

For $0<p\le1$, Theorem 83.2 and $K_p=\int_p^\infty F(q)\,dq/q^2$ imply

$$
|K_p(A,C)-K_p(\widetilde A,\widetilde C)|
\le\frac{2+\log(1/p)}{\mathrm e}\,\delta_{\rm phys}.
\tag{90.39}
$$

Indeed integrate $\min(q/\mathrm e,1)\delta_{\rm phys}/q^2$, splitting at $q=\mathrm e$. The two integrals sum to $(2+\log(1/p))\delta_{\rm phys}/\mathrm e$. This treats singular and noncommuting states with their actual spectral weights.

Let $\widetilde A_{\ge\eta},\widetilde C_{\ge\eta}$ keep only actual physical eigenvalues at least $\eta$, without renormalization, and let $\tau$ be their total discarded trace. Retained spectral terms form a literal subsum, and $\lambda\mu/(\lambda+\mu+p)\le\lambda$ and its symmetric version give

$$
0\le K_p(\widetilde A,\widetilde C)
-K_p(\widetilde A_{\ge\eta},\widetilde C_{\ge\eta})\le\tau.
\tag{90.40}
$$

Consequently, at $p_*=e^{-ET}$, writing $K_{\rm hi}=K_{p_*}(\widetilde A_{\ge\eta},\widetilde C_{\ge\eta})$,

$$
K_{\rm hi}-\frac{ET+2}{\mathrm e}\delta_{\rm phys}
\le K_{p_*}(A,C)
\le K_{\rm hi}+\tau+\frac{ET+2}{\mathrm e}\delta_{\rm phys},
\qquad \tau\le2d_T^{\rm lin}\eta.
\tag{90.41}
$$

Actual discarded traces give the sharper error. The same certificate holds for the parity outputs with all their sectors included. It evaluates the full finite pair, hence includes all wide-sector interactions. Exact quadrature sets the moment error to zero, but neither exactness nor (90.30) bounds $K_{\rm hi}$ at rate $E$.

### 90.9. The unrestricted bound still missing

For the full physical Haar pair, Theorem 86.2 and (90.23) identify the following equivalent targets on each stated supply sequence:

$$
K_{H,e^{-ET}}\le e^{-ET+o(T)}
\quad\Longleftrightarrow\quad
K^\Pi_{H,e^{-ET}}\le e^{-ET+o(T)}.
\tag{90.42}
$$

Either target would give the unrestricted collective minimax exponent $E$ and the original floor upper bound $F_\pi(e^{-sT})\le e^{-(E+s)T+o(T)}$, uniformly over allowed independent priors, including moving ones, and $s\ge0$, as specified in §86. Conversely the fixed-Haar intermediate band already implies this target. The Haar moment theorem is used only for Haar; this transfer does not assign angular densities to arbitrary Borel priors or claim a matching Bayes exponent for every fixed singular prior.

The projectors $\Pi_s$ followed by a real binary effect in each resulting block compose to an actual collective binary POVM on the original supply: the effect is $\sum_s\Pi_sD_s\Pi_s$. In particular Proposition 83.5 applies to the actual parity output states. The dimension-controlled ridge tail of Lemma 86.1, now also bounded by (90.12), connects a putative ridge estimate to their unregularized energy. Thus the physical measurement reduction is compatible with the original testing problem.

For direct comparison with §89, its exact identity at any admissible fixed choice $m=o(T)$ is

$$
K_{H,p_*}=e_W+\mathcal E_M(p_*)+\varepsilon_{\rm out},\qquad
e_W\le e^{-ET+o(T)},\qquad
0\le\varepsilon_{\rm out}\le C_hR^{2B}e^{-(E+\eta_h)T}.
\tag{90.43}
$$

The energy $\mathcal E_M=\langle r_M,\mathcal S_M^{-1}r_M\rangle$ includes both feedback terms
$r_M=\mathsf M_0D\mathsf M_1-L_0^*(x_W)_{01}-(x_W)_{10}L_1$ and the Schur correction in (89.30). Its rate-$E$ upper bound in (89.33) remains necessary and sufficient. The present parity/moment formulation keeps that full interaction through (90.22) and (90.36); it does not estimate the missing middle/middle energy by a strip calculation.

What is still needed is a bound on the cross-hypothesis geometry of the actual coefficient columns, with both original orientations and every endpoint mass, strong enough for the full inverse energy in (90.42). The bounded condition number of $T_{\delta,\epsilon}$ neither lower-bounds the physical synthesis Gram $V_i^*V_i$ nor controls the overlap of the two classes' surviving directions. Those Grams may have exponentially small directions or exact dependencies. Replacing a synthesis Gram by the identity, treating it as Toeplitz, or bounding a cross source while omitting its same-class feedback would not prove the target. The exact positive quadrature also makes no claim of a well-conditioned full node Gram.

The fixed-small-contrast theorem of base §§45--47 retains its original interval and hypotheses; this section does not extend it to every prescribed $h$, including $h=1$. No asymptotic physical counterexample, harmful common weighted mode, or unrestricted all-contrast ridge bound is established here.

This addition is derived from the 9 December 2026 independent proof *Physical count parity, exact wide moment matrices, and the stationary Haar ridge*, retained as `../mps/independent-proof.txt` in the research workspace. The Theory inputs are base §1 and Continuation I §§83--89 at `b4af1eba906373a6141c6fbb729091044919488b`; read-only comparison confirmed both source files agree with that pin. The new deductions are source-derived mathematical proofs. The indexing distinguishes nine directed edges, the 64 affine parity masks, eight gauge characters and 504 nongauge characters, the column degree $(T-|\epsilon|)/2$, and the outer-product degree $T-|\eta|/2$. The moment convention in (90.29) uses the negative-exponent quadratic form (90.31). Finite combinatorial or floating-point replays are corroboration, not proofs of the unrestricted target. No literature-priority claim, independent multi-agent or Pro review, Lean/kernel verification, or official acceptance is asserted. No repository write, build or GitHub operation is part of this manuscript implementation.

## 追加锚（本行以下为增补区）

## 91. Coefficient-only ridge energy and a physical phase extension

Use the stationary supplies and exact physical parity sectors of §90.
The two original frame classes have $\delta_0=0,\delta_1=h$ for
$0<h\le1$, entry bounds $[a/3,b/3]$ and $R=b/a=79/72$.
Keep both orientation weights when $\delta<1$ and the merged circle
when $\delta=1$. Let $E=E_{\rm pair}(h)$ and $p_*=\exp(-ET)$.

In an actual endpoint and count-parity sector $(z,\varepsilon)$, let
$V_{i,o}$ be the physical coefficient matrix from (90.27) for class $i$
and orientation $o$, with Haar probability weight $w_{i,o}$.
It includes the original endpoint mass and the count multiplicities.
Set
$$
 S_i=\bigoplus_{z,\varepsilon}S_{i,z,\varepsilon},\qquad
 S_{i,z,\varepsilon}=(a/3)^{|\varepsilon|}
                 \sum_o w_{i,o}V_{i,o}V_{i,o}^* .
$$

The orientation matrices are on the same physical sector. Let $A_i^\Pi$
be the actual parity output and write, on any physical pair,
$$
 K_p(A,C)=\sum_{j,k}
 \frac{\lambda_j\mu_k|\langle a_j,c_k\rangle|^2}{\lambda_j+\mu_k+p},
 \qquad K=K_0 ,
$$

using only positive eigenvalues.

**Theorem 91.1 (Uniform removal of scalar Haar moments).**
Let $c=R^9$ and $d_{\rm lin}=64(c_0+c_h)9^B(T+1)$, where $c_\delta$
counts the physical circles. Then
$$
 \begin{aligned}
 K(S_0,S_1)&\le K(A_0^\Pi,A_1^\Pi)\le cK(S_0,S_1),\\
 K_p(S_0,S_1)&\le K_p(A_0^\Pi,A_1^\Pi)
 \le cK_p(S_0,S_1)+(c-1)p d_{\rm lin}/4.
 \end{aligned}
$$

For legal supplies with $B=o(T)$ the missing original Haar ridge upper
rate is equivalent to $K(S_0,S_1)\le \exp(-ET+o(T))$. The full coefficient
pair includes every frequency and both physical synthesis Grams.

**Proof.** For fixed $C$, operator monotonicity of
$A(A+(\mu_k+p)I)^{-1}$ in $A$ gives monotonicity of $K_p$ in the
first argument. Symmetry gives the second. Scaling both arguments by
$d>0$ multiplies $K_{p/d}$ by $d$. On a common support of dimension
at most $n$,
$$
 0\le K_{p'}-K_p\le (p-p')n/4
 \qquad(0\le p'\le p).
$$

Indeed the denominator difference is bounded per eigenpair by
$(p-p')|\langle a_j,c_k\rangle|^2/4$, using
$\lambda_j\mu_k\le(\lambda_j+\mu_k)^2/4$ and summing the overlaps.
The full-degree moment bound of Theorem 90.4 sandwiches each actual
parity sector between $S_{i,z,\varepsilon}$ and
$R^{|\varepsilon|}S_{i,z,\varepsilon}$. Apply monotonicity and scaling
sector by sector and sum. There are at most $64\cdot9^B$ sectors,
each of joint rank at most $(c_0+c_h)(T+1)$. This proves the bounds.
Theorem 90.3 transfers the unchanged ridge $p_*$ between the original
Haar pair and its parity output with error $\exp(-ET+o(T))$.
Removing the ridge on the coefficient pair costs at most
$p_*d_{\rm lin}/4$. Thus these comparisons preserve the target upper
exponent in both directions. $\square$

The coefficient functional has a physical test. Measure the actual
parity and in each sector use the effect
$(S_0+S_1)^{-1/2}S_0(S_0+S_1)^{-1/2}$ on its supported range.
The square-root measurement estimate of base Proposition 14.1 bounds
the sum of its two errors on the coefficient substates by $8K(S_0,S_1)$.
Their Loewner upper comparison with the actual parity pair bounds the
actual Haar sum by $8cK(S_0,S_1)$. The pointwise Haar domination from
§86, of order $O_h(T+1)$, transfers the same test to the worst original
conditional error. The rate of this full coefficient functional
remains the analytic question.

**Theorem 91.2 (Equal parent gap and pair exponent with a smaller composite exponent).**
Enlarge each physical class by one shared onsite diagonal phase unitary
$U_\omega|ij\rangle=e^{i\omega_{ij}}|ij\rangle$ applied to all supplied
edges. The tensors remain injective with the same parent gap bound
$41/81$. On every legal sequence $B=o(T)$ the least favorable
fixed-pair exponent is still $E$. The full composite minimax exponent
is $C_{\rm edge}(h)\le (3900625/6219852)E<E$. There are fixed independent
phase-Haar priors for which the weighted floor at all sufficiently small
fixed $s>0$ has logarithmic rate $-E$ at $\exp(-sT)$.

**Proof.** The tensors are the original tensors multiplied by their
onsite phases. The transfer channel is unchanged. The physical
parent support on each neighboring pair is conjugated by the same
two-site product unitary, so the whole parent Hamiltonian is unitarily
conjugate to the original one. For fixed phases in the two classes,
the cross transfer has entries of modulus $\sqrt{M_{ij}N_{ij}}$.
Every matrix power's entry is dominated by the positive transfer
power. The original sector masses and the rank-one Helstrom formula
of §86 therefore bound the error by $\exp(-ET+O(B))$. Equal phases
and an original pair attaining $E$ attain that exponent.

Take the same phase across all true blocks and average it with Haar
measure, independently for each class. A path tuple acquires a phase
character indexed by its aggregate directed count vector $n$.
Averaging retains precisely equal aggregate counts. At fixed original
$M,N$ the two commuting mixtures have common normalized count vectors
and physical eigenvalues
$$
 \lambda_{z,n}=3^{-B}N_z(n)\prod_e M_e^{n_e},\qquad
 \mu_{z,n}=3^{-B}N_z(n)\prod_e N_e^{n_e}.
$$

Their optimal quantum test equals the classical complete-edge likelihood
test, since the likelihood is a function of the aggregate counts.
For $H_t=(M_{ij}^tN_{ij}^{1-t})_{ij}$, the classical Chernoff coefficient
is the product of the stationary block sums with transfer $H_t$.
The Perron entry comparison gives
$\exp(T\log\rho(H_t)+O(B))$ uniformly in $t$. Under the normalized
finite optimizing tilt the log likelihood has mean zero and variance
$O(T)$. The positive entry bounds give common minorization for every
tilted conditional transition, yielding the covariance bound within
each block. Thus the Chernoff upper estimate and the lower estimate
on the $O(\sqrt T)$ likelihood window give the exact exponent
$C(M,N)=-\min_{0\le t\le1}\log\rho(H_t)$.
A pair attaining its minimum gives the composite converse by phase
averaging. Conversely, complete edges are an available phase-independent
measurement. A polynomial grid of frames and the uniform $O(T)$
log-likelihood derivative give the matching composite upper bound,
as in base §24. The comparison of base Proposition 24.3 is
$C(M,N)\le(3900625/6219852)[-2\log\rho(H_{1/2})]$.
Apply it to a pair attaining $E$ to get the claimed gap.

For the weighted statement fix this last pair and let
$\psi(t)=\log\rho(H_t)$.
The half-tilt has normalization $\exp(-ET/2+O(B))$ and log likelihood
mean $T\psi'(1/2)+O(B)$ with variance $O(T)$. The mean estimate follows by
differentiating each positive block transfer sum. In its Perron
decomposition the normalized remainder and its first derivative decay
geometrically with the block length, leaving a bounded derivative
error in each block.
The rates $a_M=(E-\psi'(1/2))/2$ and
$a_N=(E+\psi'(1/2))/2$ are positive. They are the relative
entropy rates of the half-tilted Perron–Doob chain with respect to
the two positive chains. Equality with either chain would make the
two stochastic matrices diagonally similar after positive scalar
rescaling. Their Perron roots force the rescaling to be one, and
the uniqueness of the positive stochastic harmonic vector then
forces $M=N$, which is excluded.

The half-tilted likelihood window covers positive probability and
is a union of at most $9^B\binom{T+8}{8}=\exp(o(T))$ cells.
At least one actual common cell therefore has
$\lambda=\exp(-a_MT+o(T))$ and $\mu=\exp(-a_NT+o(T))$.
For $0<s<\min(a_M,a_N)$ its term
$\lambda\mu e^{-2sT}/(\lambda+\mu+e^{-sT})^2$ has rate $-E$.
The entire floor is bounded above by
$\sum\lambda\mu\le(\sum\sqrt{\lambda\mu})^2=\exp(-ET+O(B))$.
This proves the exact logarithmic rate. $\square$

The phase extension gives a fixed-parent-gap separation on physical
tensors with additional continuous parameters. The original positive-real
$O(2)$ problem is captured by the coefficient functional in Theorem 91.1.

## 追加锚（本行以下为增补区）

## 92. Shared projective tangents and an exponentially small column deletion

Keep the original positive-real physical coefficient pair $S_0,S_h$ of Theorem 91.1, with every supplied endpoint and every physical orientation. Write $r=1/75$, $a=24/25$, $b=79/75$, and let $T$ be the total length of the true blocks.

**Theorem 92.1 (Exact common directions and their weighted removal).**
In every nonempty sector of degree at least one, the two highest Laurent columns span a common complex subspace for every class and orientation. Adding their conjugates gives the common real span. The full concatenated synthesis Gram has an exact kernel. Deleting the distinct two highest and two lowest column indices in each coefficient matrix defines positive operators $R_i\preceq S_i$. For $T\ge10$,
$$
 \sum_i\operatorname{Tr}(S_i-R_i)\le
 \tau_T=4\cdot144^9(1+79^2T^2)75^{-T}.
$$
For the original spectral energy $\mathcal K$ of §91,
$$
 \mathcal K(R_0,R_h)\le\mathcal K(S_0,S_h)
       \le8\mathcal K(R_0,R_h)+\tau_T .
$$
The deletion gives a real collective POVM on the supplied blocks. Its worst conditional error over either original frame class is bounded by
$$
 L_T(79/72)^9[8\mathcal K(R_0,R_h)+\tau_T],
$$
with the original Haar domination $L_T$ from §90. The additive deletion term has exponent strictly above $E_{\rm pair}(h)$.

**Proof.**
Use $\omega=\exp(2\pi\mathrm{i}/3)$, $w_j=\sqrt{2/3}\,\omega^j=u_j-\mathrm{i}v_j$ and $K=uv^{\mathsf T}-vu^{\mathsf T}$. In an angular chart of (90.10), the physical transition entries are
$$
 C_{ij}+\varkappa B_{ij}
 +\lambda(A_{ij}z+\bar A_{ij}z^{-1}),\qquad
 C=P+rQ,\quad B=rK/2,\quad A_{ij}=r\omega^{i+j}/6 .
$$
Here $z$ is on the unit circle, $\lambda=1+\delta$ and $\varkappa=\sigma(1-\delta)$ for class parameter $\delta\in\{0,h\}$ and orientation $\sigma$. The real vectors $u,v$ are an orthonormal frame in the zero-sum plane. Computing $K_{ij}$ gives $B_{ij}/A_{ij}=\mathrm{i}(\omega^i-\omega^j)$, a difference of vertex values.

In a sector with actual endpoint tuple $\mathbf z$ and parity $\epsilon$, put $n=2m+\epsilon$ and $d=|m|$. The directed divergence of $n$ is the endpoint sum $\beta_{\mathbf z}=\sum_\ell(e_{i_\ell}-e_{j_\ell})$ with edge counts indexed from $j$ to $i$. Therefore $\sum_{ij}m_{ij} B_{ij}/A_{ij}$ is the sector constant
$$
 \gamma=\tfrac{\mathrm{i}}2\sum_j \omega^j(\beta_{\mathbf z}-\operatorname{div}\epsilon)_j .
$$
Write $H[n]=3^{-B_{\rm blk}/2}\sqrt{N_{\mathbf z}(n)}\prod_e A_e^{m_e}$ and $J[n]=H[n]\sum_e m_e C_e/A_e$, where $B_{\rm blk}$ is the number of genuine blocks and $N_{\mathbf z}(n)$ their actual count multiplicity. Laurent multiplication gives the top two columns $\lambda^dH$ and $\lambda^{d-1}(J+\varkappa\gamma H)$. The lowest two are their conjugates. The vector $H$ is nonzero in a nonempty sector, so the two classes have proportional leading columns and an exact kernel relation on the full coefficient coordinates. The correction $\varkappa\gamma H$ is along the leading ray. It disappears from the derivative of the projective curve at infinity by multiplying its normalized expansion by $1-\varkappa\gamma/(\lambda z)$.

For the trace bound, set $t_\delta=r\lambda/6$. A leading squared coordinate is $3^{-B_{\rm blk}}N_{\mathbf z}(n)t_\delta^{T-|\epsilon|}$. The coefficient-only operator weights it by $(a/3)^{|\epsilon|}$. Thus the extra factor from the parity is at most $(2a/r)^9=144^9$. Each constant transition coefficient is an angular average and has modulus at most $b/3$. The next column has absolute ratio to the leading coordinate at most $bT/r=79T$. Across all original endpoints and counts, the sum of the multiplicities is $3^{T+B_{\rm blk}}$, as each block independently has one initial vertex and then one choice per transition. The stationary factor cancels $3^{B_{\rm blk}}$. The resulting positive-frequency pair has trace at most $144^9(1+79^2 T^2)(r\lambda/2)^T$ in each class after averaging its orientations. Since $\lambda\le2$, counting both classes and conjugate pairs proves the bound, with coincident indices included once.

Monotonicity of $\mathcal K$ gives the lower bound. On the support of $R_0+R_h$ form the square-root effect $(R_0+R_h)^{-1/2}R_0(R_0+R_h)^{-1/2}$ and complete to a contraction on the complement. The homogeneous measurement bounds of §91 give sum error at most $8\mathcal K(R_0,R_h)$ on the reduced pair. Evaluating the same test on $S_i$ adds at most $\tau_T$ because both effects are contractions. The any-effect lower bound by $\mathcal K(S_0,S_h)$ gives the other direction. Conjugation-invariant deletion leaves real matrices. Applying the effect after the original parity measurement and using the physical domination of Theorem 90.4 proves the claimed frame-uniform bound. The exponent comparison follows from Lemma 89.1 and $\log75>E_{\rm pair}(h)$. $\square$

For one true length-eight block from vertex zero to zero and parity zero, the single-orientation spaces at $\delta=0,1/2$ each have dimension nine and their intersection has dimension four. The exact replay reduces the scaled algebraic coefficient matrices modulo $10009$ to certify lower ranks $9,9,14$ for the two matrices and their concatenation. The four independent common columns give the upper concatenation rank fourteen in characteristic zero. [Exact physical coefficient replay](../stationary-mps-common-tangent-92/replay.py)

The reduction retains the two linear-degree middle blocks. Their rate bound and the corresponding original small-tail testing question remain open.

## 追加锚（本行以下为增补区）

## 93. Two-sided coefficient tails beyond the true pair rate

Keep the original positive-real experiment, coefficient pair $S_0,S_h$ of §91 and positive deletion $R_0,R_h$ of §92. Fix $0<h\le1$, $r=1/75$, $a=24/25$, $R=79/72$ and the actual rate $E=E_{\rm pair}(h)$. A legal supply has positive integer lengths $\ell_1,\ldots,\ell_B$ and total $T$. One physical frame is shared throughout each supply, and the two hypothesis frames are independent. Every original endpoint tuple, realizable count parity and physical orientation retains its original mass; at $h=1$ the duplicate alternative circle is merged.

In the exact doubled-angle chart of §92, put $\omega=e^{2\pi\mathrm{i}/3}$, $C=P+rQ$, $\mathsf B=r(uv^{\mathsf T}-vu^{\mathsf T})/2$, $A_{ij}=r\omega^{i+j}/6$, and
$$
 q_{\delta,\sigma,ij}(\theta)=C_{ij}+\sigma(1-\delta)\mathsf B_{ij}
       +(1+\delta)(A_{ij}e^{\mathrm{i}\theta}+\bar A_{ij}e^{-\mathrm{i}\theta}),\qquad \delta\in\{0,h\}.
$$
Here $P=\mathbf1\mathbf1^{\mathsf T}/3$, $Q=I-P$ and $u,v$ are the frame of §92. The index convention is a transition from $j$ to $i$. The Laurent index $k$ is the same index as in (90.10), since $\theta$ is twice that formula's period-$\pi$ angle. For an original endpoint tuple $z$ and realizable mask $\epsilon$, write $n=2m+\epsilon$, $d_\epsilon=(T-|\epsilon|)/2$, $\alpha_\epsilon=(a/3)^{|\epsilon|}$, and
$$
 f_{\delta,\sigma,z,\epsilon}(\theta)[n]
 =3^{-B/2}\sqrt{N_z(n)}\prod_e q_{\delta,\sigma,e}(\theta)^{m_e}
 =\sum_{k=-d_\epsilon}^{d_\epsilon}a_{\delta,\sigma,z,\epsilon,k}[n]e^{\mathrm{i}k\theta}.
$$
The scalar parity root is accounted for by §91's full-degree moment sandwich. In particular $S_\delta=\bigoplus_{z,\epsilon}\alpha_\epsilon\sum_\sigma w_{\delta,\sigma}\sum_k a_{\delta,\sigma,z,\epsilon,k}a_{\delta,\sigma,z,\epsilon,k}^*$, with $w_{\delta,\sigma}=1/2$ for the two circles when $\delta<1$, and one merged circle of mass one when $\delta=1$. Orientations act in the same physical sector.

**Lemma 93.1 (One transfer estimate for both hypotheses and orientations).** For $\delta\in\{0,h\}$ set $b=1+\delta$. For $Y>0$ with $a_Y=a-rb(\cosh Y-1)>0$, define $g_\delta(Y)=r^2b^2\sinh^2Y/(4a_Y)$. If $D_{\delta,n}$ is the positive sum of exactly the column outer products with $|k|>n$, including their original weights, then for every legal supply and integer $n\ge0$,
$$
 \operatorname{Tr}D_{\delta,n}\le2(a/a_Y)^9
       \exp\{T\log(1+g_\delta(Y))-2(n+1)Y\}.
$$
*Proof.* In each physical column of $q(\theta+\mathrm{i}Y)$ the real parts sum to one and each is at least $a_Y/3$. The three evenly spaced phases give $\sum_i(\operatorname{Im}q_{ij})^2=r^2b^2\sinh^2Y/6$, independently of the orientation sign. The inequality $\sqrt{x^2+y^2}\le x+y^2/(2x)$ for $x>0$ therefore gives $\max_j\sum_iX_{ij}\le1+g_\delta(Y)$ for $X=|q(\theta+\mathrm{i}Y)|$. Genuine path summation yields
$$
 3^{-B}\sum_{z,n}N_z(n)\prod_eX_e^{n_e}
 =\prod_{j=1}^B\left[\tfrac13\mathbf1^{\mathsf T}X^{\ell_j}\mathbf1\right]
 \le(1+g_\delta(Y))^T.
$$
Since $X_e\ge a_Y/3$ and $|\epsilon|\le9$, the squared shifted polynomial norm, summed with weights $\alpha_\epsilon$, is at most $(a/a_Y)^9(1+g_\delta(Y))^T$. Indeed its summand equals $3^{-B}N_z(n)\prod_eX_e^{n_e}\prod_e(a/(3X_e))^{\epsilon_e}$. Integrate in $\theta$ and use shifted Parseval for the finite Laurent polynomials. The two signs of the shift bound $\sum_{\sigma,z,\epsilon,k}w_{\delta,\sigma}\alpha_\epsilon\|a_{\delta,\sigma,z,\epsilon,k}\|^2e^{\pm2kY}$ by that same quantity. Each tail then costs $e^{-2(n+1)Y}$. There is no endpoint-count or geometric-series factor, and the stationary factor is exactly one $1/3$ per true block. $\square$

**Theorem 93.2 (Simultaneous positive deletion strictly beyond rate $E$).** Let
$$
 n_\delta=\left\lceil\frac{h(1+\delta)T}{18000}\right\rceil,\qquad
 a_*=\frac{597}{625},\qquad \gamma=\frac{917}{17910000},\qquad
 \tau_*=2(200/199)^9e^{-\gamma h^2T}.
$$
From each $R_\delta$ retain just its surviving columns with $|k|\le n_\delta$, and call the resulting operator $Q_\delta$. Then $0\preceq Q_\delta\preceq R_\delta\preceq S_\delta$ and $\operatorname{Tr}(R_\delta-Q_\delta)\le\tau_*$ for both hypotheses, on every legal supply. The same bound holds when deleting $|k|>n_\delta$ directly from $S_\delta$.

*Proof.* In Lemma 93.1 take $b=1+\delta$ and $Y=4h/(5b)\le4/5$. Series bounds give $\sinh Y\le(9/8)Y$ and $\cosh Y-1\le(9/16)Y^2$: the respective majorants are $1/(1-Y^2/6)\le75/67<9/8$ and $1/[2(1-Y^2/12)]\le75/142<9/16$. Since $bY^2\le(4h/5)^2$ and $bY=4h/5$,
$$
 a_Y\ge a-\frac9{25}r=a_*,\qquad \frac a{a_*}=\frac{200}{199},\qquad
 g_\delta(Y)\le\frac{81r^2h^2}{400a_*},\qquad
 2(n_\delta+1)Y\ge\frac{h^2T}{11250}.
$$
Use $\log(1+x)\le x$ and $1/11250-81r^2/(400a_*)=\gamma$. Deleting a subset of these positive summands from $R_\delta$ cannot cost more. Lemma 89.1 compares this with the actual pair exponent:
$$
 E\le\frac{158}{3110321}h^2,\qquad
 \gamma-\frac{158}{3110321}=\frac{22384357}{55705849110000}>0.
$$
Thus both tails have the same strict margin above $E$, for each fixed $h>0$, without any assumption on $B$. The coefficient cutoffs are $2/9$ times the unrounded physical-amplitude cutoff slopes in §89. Their coordinate spaces are different because the scalar parity root mixes Fourier coefficients; the $>3E$ physical-amplitude estimate of §89 is not replaced by this $>E$ coefficient estimate. $\square$

**Lemma 93.3 (Symmetric rank-controlled energy deletion).** For finite-dimensional $A\succeq A'\succeq0$, $C\succeq0$ and every $p\ge0$, the spectral functional of §91 satisfies
$$
 0\le K_p(A,C)-K_p(A',C)\le\operatorname{rank}(C)\operatorname{Tr}(A-A').
$$
The same assertion holds with the arguments exchanged. Consequently, for $T\ge10$, with $\tau_{92}=4\cdot144^9(1+79^2T^2)75^{-T}$ exactly as in §92,
$$
 0\le K_p(S_0,S_h)-K_p(Q_0,Q_h)
 \le2(T+1)(\tau_{92}+2\tau_*)\qquad(p\ge0).
$$
*Proof.* For positive eigenpairs $(\mu_j,c_j)$ of $C$, write $A_t=A'+tD$, $D=A-A'$. Then $K_p(A_t,C)=\sum_j\mu_j\langle c_j,A_t(A_t+(\mu_j+p)I)^{-1}c_j\rangle$. Its derivative is
$$
 \sum_j\mu_j(\mu_j+p)\langle c_j,(A_t+(\mu_j+p)I)^{-1}D(A_t+(\mu_j+p)I)^{-1}c_j\rangle.
$$
Each positive rank-one coefficient paired with $D$ has norm at most $\mu_j/(\mu_j+p)\le1$. Integration proves the first claim, also at $p=0$; symmetry gives the other argument. Apply this separately in every original $(z,\epsilon)$ sector, changing one argument at a time. Every opposite operator has rank at most $c_\delta(2d_\epsilon+1)\le2(T+1)$, where $c_0=2$, $c_h=2$ for $h<1$ and $c_1=1$. Summing the actual trace deletions gives the displayed bound. More precisely the new step alone costs at most $(c_h+2)(T+1)\tau_*$. No orthogonality between orientation ranges or inverse of a synthesis Gram is assumed. All within-class and cross-orientation interactions are included in $K_p$. $\square$

**Corollary 93.4 (Physical POVM and the exact remaining energy).** Measure the original 64-outcome parity instrument. In every original sector use the effect $D=(Q_0+Q_h)^{-1/2}Q_0(Q_0+Q_h)^{-1/2}$ on its supported range, with any positive-contraction completion on the complement, and its complement $I-D$. These give a collective binary POVM on the original supplied edges. Conjugate column indices are retained together, so the operators and effects may be real. Its worst conditional error in either original frame class is at most
$$
 L_T R^9[8K(Q_0,Q_h)+\tau_{92}+2\tau_*],\qquad L_T\le C_h(T+1),\qquad K=K_0.
$$
For fixed $h$ and legal $B=o(T)$ sequences, the missing original Haar ridge upper rate of §91 is therefore equivalent to $K(Q_0,Q_h)\le e^{-ET+o(T)}$.

*Proof.* The homogeneous square-root measurement bound gives sum error at most $8K(Q_0,Q_h)$ on the coefficient substates. Both effects are contractions, so evaluation on $S_0,S_h$ adds at most $\tau_{92}+2\tau_*$. The full-degree moment sandwich bounds the actual parity outputs above by $R^9S_\delta$. Pointwise Haar domination transfers the same test to either original class and hence to all allowed independent priors. Lemma 93.3 and the strict margins imply $K(S_0,S_h)-K(Q_0,Q_h)=o(e^{-ET})$; apply Theorem 91.1. No Haar Fourier projection is applied to a singular prior. $\square$

The two remaining central coefficient intervals are $|k|\le\lceil hT/18000\rceil$ for the null and $|k|\le\lceil h(1+h)T/18000\rceil$ for the alternative, intersected with each sector's actual surviving §92 index set. For degree $d_\epsilon\ge2$ that set is $[-d_\epsilon+2,d_\epsilon-2]\cap\mathbb Z$; coincident low-degree deletions retain their §92 convention. Both central energies and their full interaction are still unevaluated. No full rate-$E$ bound or new original small-$s$ conclusion follows yet.

**Proposition 93.5 (Scope of the sublinear positive-rank obstruction).** Fix a legal sequence $B=o(T)$ and integers $n(T)\ge0$ with $n=o(T)$. In an original endpoint sector, let $S_{0,z}=\bigoplus_\epsilon S_{0,z,\epsilon}$. Every $0\preceq L_z\preceq S_{0,z}$ of rank at most $r_n=128(2n+1)$ has $\operatorname{Tr}(S_{0,z}-L_z)\ge e^{-o(T)}$. The same conclusion holds with $S_{0,z}$ replaced by $R_{0,z}$. In particular a positive null-column truncation to $|k|\le n=o(T)$ cannot have trace cost $e^{-ET+o(T)}$.

*Proof.* If $A_{0,z}$ is the actual null Haar substate and $A_{0,z}^\Pi$ its physical parity output, pinching and the full-degree moment sandwich give $A_{0,z}\preceq64A_{0,z}^\Pi\preceq64R^9S_{0,z}$. Set $m=64n+32=o(T)$. The null Haar Fourier space through degree $m$ has dimension $d_m=2(2m+1)=256n+130>r_n$. Theorem 87.1 applies eventually since $\max_j\ell_j\ge T/B\to\infty$ and $T\ge5m+9+6B$, so min-max gives
$$
 \lambda_{r_n+1}(S_{0,z})\ge(64R^9)^{-1}
       e^{-C_0(m+B+\log(T+1))}=e^{-o(T)}.
$$
Ky Fan's inequality bounds $\operatorname{Tr}L_z$ by the sum of the top $r_n$ eigenvalues, proving the trace remainder. There are at most 64 parity masks, two null orientations and $2n+1$ retained columns, so the stated truncation has that rank bound. For $L_z\preceq R_{0,z}$ subtract at most $\tau_{92}$ from the same lower bound. Endpoint masses remain unnormalized, and the bound is uniform over the original endpoint tuples. This is a positive trace-approximation obstruction only: it gives no lower bound of this size for $K_p$, a Bayes risk or a testing error. Opposite-class overlaps can still suppress the remaining energy. $\square$

The argument reuses the physical transfer, parity and energy mechanisms of §§87, 89, 91 and 92. It strengthens the deletion on both hypotheses while leaving the original positive-real small-$s$ problem open.

## 追加锚（本行以下为增补区）

## 94. Shared parity memory and a finite joint-resolvent certificate

This append develops the verified research note *Central polynomial covariances and a finite resolvent certificate* (10 December 2026), using §§86 and 90–93 of this volume at Theory pin `54cde85e6bbeea98d80cc894fffa660b81076cee`. The result is an exact reduction; the central rate estimate stated below remains open.

Fix $0<h\le1$, $r=1/75$, $a=24/25$, $R=79/72$ and $E=E_{\rm pair}(h)>0$. A legal finite supply has $B\ge1$ true blocks of positive lengths $\ell_b$, with $T=\sum_b\ell_b$, one frame shared across all blocks under each hypothesis, and independent hypothesis priors. All finite statements below allow every such supply. Asymptotic statements fix $h$ and a specified sequence $T\to\infty$, $B=o(T)$; they assume neither $B\log T=o(T)$ nor a linear longest block, and their remainders need not be uniform over all such sequences.

**Definition 94.1 (The original central covariance).** Retain every original ordered endpoint tuple $z=((i_b,j_b))_b$, with edge $(i,j)$ meaning $j\to i$, and every realizable mask $\epsilon$ from (90.8). Unrealizable masks are zero. With the actual legal-path multiplicities $N_z(n)$, put $n=2m+\epsilon$, $d_\epsilon=(T-|\epsilon|)/2$, $\alpha_\epsilon=(a/3)^{|\epsilon|}$ and

$$
\begin{aligned}
 f_{\delta,\sigma,z,\epsilon}(\theta)[n]&=3^{-B/2}\sqrt{N_z(n)}\prod_e q_{\delta,\sigma,e}(\theta)^{m_e}\\
 &=\sum_{k=-d_\epsilon}^{d_\epsilon}a_{\delta,\sigma,z,\epsilon,k}e^{\mathrm i k\theta},\qquad \delta\in\{0,h\}.
\end{aligned}
$$

Here $q(\theta)$ abbreviates $q(e^{\mathrm i\theta})$, and $\theta$ is twice the period-$\pi$ angle of §90. In the exact chart of §92,

$$
\begin{aligned}q_{\delta,\sigma,ij}(\zeta)&=C_{ij}+\sigma(1-\delta)\mathsf B_{ij}+(1+\delta)(\mathsf A_{ij}\zeta+\overline{\mathsf A}_{ij}\zeta^{-1}),\\
 C&=P+r(I-P),\quad P=\mathbf1\mathbf1^{\mathsf T}/3,\\
 \mathsf B&=r(uv^{\mathsf T}-vu^{\mathsf T})/2,\quad \mathsf A_{ij}=r\omega^{i+j}/6.\end{aligned}
$$

where $\omega=e^{2\pi\mathrm i/3}$ and $u_j-\mathrm i v_j=\sqrt{2/3}\,\omega^j$. Both physical orientations $\sigma=\pm1$ have weight $w_{\delta,\sigma}=1/2$ when $\delta<1$; at $\delta=1$ merge their duplicate labels and give the single circle weight one. They occupy the same physical sector.

Let $I_{\delta,\epsilon}$ be $|k|\le n_\delta=\lceil h(1+\delta)T/18000\rceil$ intersected with the §92 surviving indices: delete the distinct members of $\{d_\epsilon,d_\epsilon-1,-d_\epsilon,-d_\epsilon+1\}\cap[-d_\epsilon,d_\epsilon]$. Thus degrees zero and one leave nothing; degrees at least two retain $[-d_\epsilon+2,d_\epsilon-2]$ before the central cutoff. For $\nu=(z,\epsilon)$ let $W_{\delta,\nu}$ have columns $\sqrt{\alpha_\epsilon w_{\delta,\sigma}}\,a_{\delta,\sigma,z,\epsilon,k}$ over these indices, and put

$$
\begin{gathered}Q_{\delta,\nu}=W_{\delta,\nu}W_{\delta,\nu}^*,\quad G_\nu=[W_{0,\nu}\ W_{h,\nu}]^*[W_{0,\nu}\ W_{h,\nu}]
 =\begin{pmatrix}G_{0,\nu}&D_\nu\\D_\nu^*&G_{h,\nu}\end{pmatrix},\\
 \bar d_T=64(c_0+c_h)9^B(T+1),\qquad\sum_\nu\dim G_\nu\le\bar d_T.\end{gathered}
$$

where $c_0=2$ and $c_h=2$ for $h<1$, $c_1=1$. These are exactly the §93 operators $Q_\delta=\bigoplus_\nu Q_{\delta,\nu}$. The label-space class split is not a physical orthogonality assumption: every same-class and cross-class orientation interaction is present in $G_\nu$. Dependent and zero columns are allowed.

**Proposition 94.2 (One shared parity-memory transfer).** On the $512$-dimensional memory with basis $e_\eta$, $\eta\in\mathbb F_2^9$, define, for nine commuting variables $x_e$,

$$
\begin{gathered}R_e(x)e_\eta=x_e^{\eta_e}e_{\eta\mathbin\oplus e},\qquad\mathcal T(x)_{ij}=R_{(i,j)}(x),\\
 \Psi_{z,\epsilon}(x)=e_\epsilon^*\left[\prod_{b=1}^B(\mathcal T(x)^{\ell_b})_{i_bj_b}\right]e_0
 =\sum_{n\bmod2=\epsilon}N_z(n)\prod_e x_e^{(n_e-\epsilon_e)/2}.\end{gathered}
$$

For any two original orientation labels $i=(\delta,\sigma)$, $j=(\delta',\tau)$, every corresponding retained Gram entry is exactly

$$
(G_\nu)_{(i,k),(j,l)}=\alpha_\epsilon\sqrt{w_iw_j}\,3^{-B}
 [\zeta^{-k}\xi^l]\Psi_{z,\epsilon}\big((q_{i,e}(\zeta)q_{j,e}(\xi))_e\big).\tag{94.1}
$$

*Proof.* Successive uses of edge $e$ have weights $1,x_e,1,x_e,\ldots$, so a word contributes $x_e^{\lfloor n_e/2\rfloor}$ and ends with memory $n\bmod2$. The $R_e$ commute for distinct edges and $R_e^2=x_eI$. Selected matrix-power blocks enumerate precisely the legal paths with the prescribed endpoints; their product carries the same memory across every true block, proving the polynomial identity. On a realizable mask its degree is $d_\epsilon$. For real angles the transition entries and $f_i$ are real, hence

$$
\begin{aligned}\langle f_i(\theta),f_j(\phi)\rangle&=3^{-B}\Psi_{z,\epsilon}\big((q_{i,e}(e^{\mathrm i\theta})q_{j,e}(e^{\mathrm i\phi}))_e\big)\\
 &=\sum_{k,l}\langle a_{i,k},a_{j,l}\rangle e^{-\mathrm i k\theta+\mathrm i l\phi}.\end{aligned}
$$

This proves (94.1), including its negative first index and both orientation sectors. Central restriction follows extraction. The sole stationary factor is $3^{-B}$, one $1/3$ per true preparation; the memory transfer introduces no preparation, frame resampling or measurement of the full counts. $\square$

**Proposition 94.3 (Square-root error and a positive resolvent integral).** Write $P_0,P_1$ for the class-coordinate projections of $G_\nu$, $J=P_0-P_1$, and, for $t>0$, $H_\nu(t)=[(G_\nu+tI)^{-1}]_{01}$. The supported square-root effect $(Q_{0,\nu}+Q_{h,\nu})^{-1/2}Q_{0,\nu}(Q_{0,\nu}+Q_{h,\nu})^{-1/2}$, completed to a positive contraction on the complement, has homogeneous sum error $e_\nu$, where

$$
\begin{gathered}e_{\rm cen}=\sum_\nu e_\nu=2\sum_\nu\|P_0\sqrt{G_\nu}P_1\|_{\rm F}^2,\qquad K(Q_0,Q_h)\le e_{\rm cen}\le8K(Q_0,Q_h),\\
 \frac{e_{\rm cen}}2\le\mathcal I:=\sum_\nu\int_0^\infty t^2\|H_\nu(t)\|_{\rm F}^2\,dt\le2e_{\rm cen}.\end{gathered}\tag{94.2}
$$

Here and below $K_p$ is the original physical functional $\sum_{j,k}\lambda_j\mu_k|\langle a_j,c_k\rangle|^2/(\lambda_j+\mu_k+p)$ over positive physical eigenpairs, and $K=K_0$.

*Proof.* For $W=[W_0\ W_h]$, polar decomposition gives $W^*(WW^*)^{-1/2}W=\sqrt G$ with the supported inverse, even when $G$ is singular. The alternative error is $\|P_0\sqrt GP_1\|_{\rm F}^2$; the null error is the same by the $(0,0)$ block of $(\sqrt G)^2=G$. Summing proves the identity; the any-effect and homogeneous square-root inequalities used in §91 give the two $K$ bounds. To prove the integral bounds, for $a,b\ge0$ set

$$
\begin{gathered}\Phi(a,b)=(a-b)^2\int_0^\infty\frac{t^2\,dt}{(a+t)^2(b+t)^2}=a+b-\frac{2ab\log(a/b)}{a-b},\\
 (\sqrt a-\sqrt b)^2\le\Phi(a,b)\le4(\sqrt a-\sqrt b)^2.\end{gathered}\tag{94.3}
$$

Partial fractions give the displayed expression for positive unequal arguments; define $\Phi(a,a)=0$ and $\Phi(a,0)=a$ by continuity. The lower inequality follows from $ab\log(a/b)/(a-b)\le\sqrt{ab}$, equivalent to $x\le\sinh x$ for $x=|\log(a/b)|/2$. For $a\ge b$, the integral is at most $\int_0^\infty(a+t)^{-2}dt=1/a$, so $\Phi\le(a-b)^2/a\le4(\sqrt a-\sqrt b)^2$; zero cases follow directly. In an eigenbasis of $G$, $\|[J,f(G)]\|_{\rm F}^2=\sum_{u,v}|f(a_u)-f(a_v)|^2|J_{uv}|^2$, while in class blocks it is $8\|f(G)_{01}\|_{\rm F}^2$. Thus $\mathcal I$ is $1/8$ of the sum with $\Phi$, and $e_{\rm cen}$ is $1/4$ of the sum with the square-root difference. Equation (94.3) proves (94.2), including convergence at zero eigenvalues. $\square$

**Theorem 94.4 (Two-sided dyadic certificate at the original physical ridge).** For any integer $M\ge1$, put $t_j=2^{-j}$ and

$$
\Xi_T(M)=\sum_{\nu}\sum_{j=1}^M t_j^3\|H_\nu(t_j)\|_{\rm F}^2.
$$

These auxiliary resolvent scales are common to all sectors and differ from the physical ridge $p$. For every legal finite supply and every common $p\ge0$,

$$
\frac{\Xi_T(M)}{64}-\frac{p\bar d_T}{4}\le K_p(Q_0,Q_h)
 \le8\Xi_T(M)+2\bar d_T2^{-M}+2R^{2B}e^{-ET}.\tag{94.4}
$$

*Proof.* For $t\le u\le2t$, each nonzero commutator spectral summand has ratio $(u/t)^2[(a+t)(b+t)/((a+u)(b+u))]^2\in[1/4,4]$. Consequently $\Xi_T(M)/4\le\sum_\nu\int_{2^{-M}}^1t^2\|H_\nu(t)\|_{\rm F}^2dt\le4\Xi_T(M)$. The full resolvent has squared Frobenius norm at most $\dim(G_\nu)/t^2$, giving the low integral bound $\bar d_T2^{-M}$. Block multiplication gives

$$
\begin{gathered}H_\nu(t)=-(G_{0,\nu}+tI)^{-1}D_\nu[(G_\nu+tI)^{-1}]_{11},\quad\|H_\nu(t)\|_{\rm F}\le\|D_\nu\|_{\rm F}/t^2,\\
 \sum_\nu\int_1^\infty t^2\|H_\nu(t)\|_{\rm F}^2dt\le\sum_\nu\|D_\nu\|_{\rm F}^2\le R^{2B}e^{-ET}.\end{gathered}
$$

The last inequality is used only as a trace bound: $Q_i\preceq S_i\preceq A_i^\Pi$ by the full-degree Haar sandwich, so $\sum\|D_\nu\|_{\rm F}^2=\operatorname{Tr}(Q_0Q_h)\le\operatorname{Tr}(A_0^\Pi A_h^\Pi)$. For original positive-real frame vectors, the parity overlaps are nonnegative and sum to the original overlap; hence their squared sum is at most its square. Integrating with both original Haar orientation masses and summing endpoints bounds this trace by $\operatorname{Tr}(A_HC_H)\le R^{2B}e^{-ET}$ from Lemma 86.1. The lower-right resolvent above retains the full joint feedback.

Equation (94.2) now gives $K_p\le K\le e_{\rm cen}\le2\mathcal I\le8\Xi_T+2\bar d_T2^{-M}+2R^{2B}e^{-ET}$ and $\Xi_T\le4\mathcal I\le8e_{\rm cen}\le64K$. Finally $0\le K-K_p\le p\operatorname{Tr}(P_{Q_0}P_{Q_h})/4\le p\bar d_T/4$: termwise use $\lambda\mu\le(\lambda+\mu)^2/4$. This proves (94.4) without any full-rank assumption. $\square$

**Corollary 94.5 (The unchanged rate target and its physical consequence).** Keep exactly the §93 constants and errors:

$$
\begin{gathered}\gamma=\frac{917}{17910000},\quad\tau_*=2(200/199)^9e^{-\gamma h^2T},\quad\tau_{92}=4\cdot144^9(1+79^2T^2)75^{-T},\\
 \Delta_{\rm del}=2(T+1)(\tau_{92}+2\tau_*),\quad0\le K_p(S_0,S_h)-K_p(Q_0,Q_h)\le\Delta_{\rm del}\quad(T\ge10).\end{gathered}
$$

Here $E\le158h^2/3110321<\gamma h^2$ and $E<\log75$, so $\Delta_{\rm del}=o(e^{-ET})$ for fixed $h$, without any condition on $B$. Set

$$
p_*=e^{-ET},\qquad M_T=\max\left\{1,\left\lceil\frac{ET+\log\bar d_T}{\log2}\right\rceil\right\}.
$$

On each specified $B=o(T)$ sequence, the following upper-rate statements are equivalent:

$$
\begin{aligned}\Xi_T(M_T)\le e^{-ET+o(T)}&\ \Longleftrightarrow\ K_{p_*}(Q_0,Q_h)\le e^{-ET+o(T)}\\
 &\ \Longleftrightarrow\ K(Q_0,Q_h)\le e^{-ET+o(T)}\\
 &\ \Longleftrightarrow\ K_{p_*}(S_0,S_h)\le e^{-ET+o(T)}\\
 &\ \Longleftrightarrow\ K_{H,p_*}\le e^{-ET+o(T)}.\end{aligned}\tag{94.5}
$$

*Proof.* Now $\log\bar d_T=o(T)$, $M_T=O_h(T)$ and $\bar d_T2^{-M_T}\le e^{-ET}$; apply (94.4), the physical ridge tail and Lemma 93.3. Ridge removal costs $p_*\bar d_T/4=e^{-ET+o(T)}$, not an error asserted to be $o(e^{-ET})$. The last equivalence uses Theorems 90.3 and 91.1, including every same-class Gram and orientation block. More explicitly, with $\kappa=(125/128)^{1/4}$, $\alpha=-\log\kappa$ and $d_{\rm par}=R^B\kappa^{T-3B}$, (90.22) gives

$$
\begin{gathered}|K_{H,p_*}^{\Pi}-K_{H,64p_*}|\le\varepsilon_{\rm par}:=2R^Bd_{\rm par}+64d_{\rm par}^2+R^{2B}d_{\rm par}e^{ET}/32\\
 \le e^{-(\alpha-E)T+o(T)}=o(e^{-ET}),\qquad\alpha\ge3/512>2E.\end{gathered}
$$

The harmless rescaling back to $p_*$ costs at most $63p_*\bar d_T/4$. These bounds preserve the original ridge and its margins. $\square$

If the still-open first estimate in (94.5) is proved, Theorem 86.2 gives the original full-family collective minimax exponent exactly $E$ and $F_\pi(e^{-sT})\le e^{-(E+s)T+o(T)}$, uniformly over allowed independent priors, including moving, atomic and singular ones, and $s\ge0$. The §93 square-root effects after the genuine parity measurement have worst conditional error at most $L_TR^9[8K(Q_0,Q_h)+\tau_{92}+2\tau_*]$, $L_T\le C_h(T+1)$. Conjugate indices are retained together, so these are real effects on the original supply. No Haar Fourier projection is applied to a singular prior and no matching Bayes exponent for every prior pair is claimed. There are at most $64\cdot9^BM_T=e^{o(T)}$ nonnegative summands in $\Xi_T$; its target is equivalently the same upper rate for their maximum with one remainder uniform over those sectors and scales.

**Proposition 94.6 (A lower-certificate route to the original floor).** If on an infinite subsequence $\Xi_T(M_T)\ge e^{-a_0T-o(T)}$ for a fixed $a_0<E$, then the original Haar floor target fails at some fixed $s\in[E-a_0,a_0]\subset(0,E)$ on a subsequence; necessarily $a_0\ge E/2$.

*Proof.* The actual link to Proposition 86.3 is, by (94.4), coefficient monotonicity and the preceding parity comparison,

$$
\begin{aligned}K_{H,p_*}&\ge K_{H,64p_*}\ge K_{H,p_*}^{\Pi}-\varepsilon_{\rm par}\ge K_{p_*}(S_0,S_h)-\varepsilon_{\rm par}\\
 &\ge\Xi_T(M_T)/64-p_*\bar d_T/4-\varepsilon_{\rm par}.\end{aligned}
$$

Both subtraction terms are negligible relative to the assumed slower rate. On the original synthesis spaces, $X=\mathcal L_{64p_*}^{-1}D$ realizes $K_{H,64p_*}$ in Proposition 86.3, and its $p_*$-variational value is $K_{H,64p_*}+63p_*\|X\|_{\rm HS}^2$. Thus the certificate concerns that original physical inverse, not a bare coefficient overlap. Equivalently, put $J_T(s)=e^{sT}F_H(e^{-sT})$. The ridge identity gives $K_{H,p_*}=T\int_0^EJ_T(s)ds+O(e^{-ET+o(T)})$, so some maximizing $s_T$ carries the lower rate. The function $T^{-1}\log J_T$ is $1$-Lipschitz by the termwise logarithmic derivatives in §86. Passing to a subsequential limit fixes $s$. The bounds $J_T(s)\le\min\{e^{-(E-s)T+o(T)},e^{-sT+o(T)}\}$ force $E-a_0\le s\le a_0$, and give $F_H(e^{-sT})\ge e^{-(a_0+s)T-o(T)}$, contradicting the desired rate $E+s$. $\square$

No such slower lower estimate, or rate-$E$ upper estimate for $\Xi_T(M_T)$, is established here. The unresolved task is joint covariance control for the actual central polynomials in (94.1). Small bare overlaps, bounded scalar moment condition numbers and the phase-extended obstruction of Theorem 91.2 do not supply that control or a counterexample for this original positive-real experiment.

## 追加锚（本行以下为增补区）

## 95. Full-rank central covariances below the physical ridge

This section develops the 10 December 2026 note *Central MPS covariances are full rank but have positive eigenvalues below the physical ridge*, independently checked against base §1, (61.4), and Continuation I §§87, 89–94 at Theory pin `40c890084f4f2ef06300df433d8934bde7a7361e`. It concerns the original positive-real experiment. The conclusion limits single-class coercivity; the joint rate question of §94 remains open.

Fix $h=1$, $r=1/75$, $a=24/25$, $R=79/72$, and $E=E_{\rm pair}(1)>0$. Take one true block of length $T$. For its original ordered endpoints $z=(i,j)$, with transition convention $j\to i$, retain every mask
$$
 \epsilon\in\mathcal E_z(T)
 =\{\epsilon\in\mathbb F_2^9:\partial\epsilon=e_i+e_j,
                                  \ |\epsilon|\equiv T\pmod2\}.
$$
There are 64 such masks. Use precisely Definition 94.1: $q_{\delta,\sigma,e}$ is its actual transition polynomial, $\delta\in\{0,1\}$, $n=2m+\epsilon$, $d=(T-|\epsilon|)/2$, $\alpha_\epsilon=(a/3)^{|\epsilon|}$, and
$$
 f_{\delta,\sigma,z,\epsilon}(\theta)[n]
 =3^{-1/2}\sqrt{N_z(n)}\prod_e q_{\delta,\sigma,e}(\theta)^{m_e}
 =\sum_{k=-d}^d a_{\delta,\sigma,z,\epsilon,k}[n]e^{ik\theta}.
 \tag{95.1}
$$
The null retains both orientations with $w_{0,\sigma}=1/2$; the alternative has one merged circle of mass one. Their physical ranges are not made orthogonal. Write $\nu=(z,\epsilon)$ and
$$
 n_0=\lceil T/18000\rceil,\qquad n_1=\lceil T/9000\rceil,
 \qquad G_{\delta,\nu}=W_{\delta,\nu}^*W_{\delta,\nu},
 \qquad Q_{\delta,\nu}=W_{\delta,\nu}W_{\delta,\nu}^*.
$$
Here $W$ has the original columns $\sqrt{\alpha_\epsilon w_{\delta,\sigma}}\,a_{\delta,\sigma,z,\epsilon,k}$, restricted both by $|k|\le n_\delta$ and by the §92 deletion.

**Theorem 95.1 (Invertible central Grams with sub-ridge spectrum).** For every integer $T\ge32$, every original endpoint pair and all its 64 masks are realized, and all indices $|k|\le n_\delta$ survive the §92 deletion. Both class Grams are positive definite, of dimensions
$$
 m_0=2(2n_0+1),\qquad m_1=2n_1+1.
$$
Uniformly over these sectors and both classes,
$$
 \begin{gathered}
 0<\lambda_{\min}(G_{\delta,\nu})
   =\lambda_{\min}^{+}(Q_{\delta,\nu})
   \le C_*e^{-\gamma T},\qquad
 C_*=(200/199)^9,\qquad \gamma=\frac{917}{17910000},\\
 E\le C_E=\frac{158}{3110321}<\gamma,\qquad
 \eta:=\gamma-C_E=\frac{22384357}{55705849110000}>0.
 \end{gathered}\tag{95.2}
$$
Thus $Q_{\delta,\nu}$ has rank $m_\delta$; no invertibility on the entire physical sector is asserted. At the unchanged physical ridge $p_*=e^{-ET}$,
$$
 \frac1{1+C_*e^{-\eta T}}
 \le p_*\|(G_{\delta,\nu}+p_*I)^{-1}\|_{\rm op}\le1.
 \tag{95.3}
$$
Moreover, for all sufficiently large $T$, with $c=a/(2304R^9)$,
$$
 \operatorname{Tr}Q_{\delta,\nu}\ge c,\qquad
 \operatorname{cond}_2(G_{\delta,\nu})
 \ge\frac{c\,e^{\gamma T}}{C_*m_\delta}
 =e^{\gamma T-O(\log(T+1))}.
 \tag{95.4}
$$

*Proof.* We first prove rank using legal paths, including the interaction between the two null orientations. For a directed count vector let $\operatorname{div}$ mean incoming minus outgoing counts, with loops contributing zero, and put $\beta=e_i-e_j$. The parity constraint makes
$$
 b=(\beta-\operatorname{div}\epsilon)/2\in\mathbb Z^3,
 \qquad \sum_v b_v=0,\qquad b_v\in\{-1,0,1\}.
$$
Indeed a nonendpoint has even divergence in $\{-2,0,2\}$; a distinct endpoint has odd divergence in $\{-1,1\}$. For closed endpoints all divergences are even. Hence $b$ is zero or has one positive and one negative component. Correct it by at most one directed edge from the negative vertex to the positive vertex. Add the four edges of the bidirectional star centered at vertex zero, once each, to obtain a nonnegative integer vector $m^{\rm b}$ with
$$
 4\le|m^{\rm b}|\le5,\quad
 n^{\rm b}=\epsilon+2m^{\rm b},\quad
 \operatorname{div}n^{\rm b}=\beta,\quad |n^{\rm b}|\le19.
$$
The support is strongly connected, so the directed Euler-trail criterion realizes these counts from $j$ to $i$. Adding doubled loops or doubled directed triangles preserves the endpoints, connectivity and mask. In particular every mask is realized at length $T\ge32$ by filling with doubled loops.

Set $D=d-|m^{\rm b}|$ and $F_\sigma=\prod_e q_{\delta,\sigma,e}^{m^{\rm b}_e}>0$ on the real circle. Dividing the corresponding rows of (95.1) by their nonzero multiplicity constants gives all rows
$$
 F_\sigma\prod_{v=0}^2 d_v^{s_v},\qquad
 d_v=q_{\delta,\sigma,vv},\qquad \sum_v s_v=D.
$$
With $\omega=e^{2\pi i/3}$ the exact chart of §94 gives
$$
 \sum_v d_v=1+2r,\qquad
 \sum_v\omega^vd_v=\frac{(1+\delta)r}{2}e^{i\theta},\qquad
 \sum_v\omega^{-v}d_v=\frac{(1+\delta)r}{2}e^{-i\theta}.
 \tag{95.5}
$$
Consequently every Laurent polynomial of degree at most $s$ is a homogeneous degree-$s$ polynomial in the diagonals, padding lower degrees by $\sum_vd_v/(1+2r)=1$. The coefficients may be complex; no bound on their sizes is needed.

For the null, let $C_+,C_-$ be the two directed triangle products. The original circulation identity (61.4), with the cycle names chosen consistently, is
$$
 C_+-C_-=\sigma\Delta_0,\qquad
 \Delta_0=\frac{r(1-r)^2}{3\sqrt3}\ne0.
$$
A doubled triangle uses three units of $m$, hence six physical edges. Combining its rows with the loop rows therefore spans
$$
 F_\sigma(P_{\rm even}+\sigma P_{\rm odd})
 \quad\text{for arbitrary }\deg P_{\rm even},\deg P_{\rm odd}\le D-3.
 \tag{95.6}
$$
The even term is padded to diagonal degree $D$, while the odd term uses the cubic circulation difference and diagonal degree $D-3$. Both have exactly the original length $T$ and mask $\epsilon$. For the merged alternative the loop rows alone span $F P$ for $\deg P\le D$.

For $T\ge32$,
$$
 D\ge(T-19)/2\ge\lceil T/9000\rceil+3,
 \qquad D\le d-4.
$$
The second inequality in the first chain follows from $\lceil T/9000\rceil+3\le T/9000+4$ and $(1/2-1/9000)T\ge27/2$. Thus all central indices belong to the surviving interval $[-d+2,d-2]$.

Suppose $W_{\delta,\nu}x=0$, and put $X_\sigma(\theta)=\sum_{|k|\le n_\delta}x_{\sigma,k}e^{-ik\theta}$. After removing the common nonzero row factors, the synthesis equation pairs $X_\sigma$ with each legal row, summing with $\sqrt{w_{\delta,\sigma}}$. In the alternative choose $P=\overline X$. In the null, (95.6) permits the separate prescriptions $P_\sigma=\sqrt{w_{0,\sigma}}\,\overline{X_\sigma}$, by taking their half-sum and half-difference. In either case the resulting identity is
$$
 \sum_\sigma w_{\delta,\sigma}
       \int_0^{2\pi}F_\sigma(\theta)|X_\sigma(\theta)|^2
                                     \frac{d\theta}{2\pi}=0.
$$
Strict positivity of $F_\sigma$ and of the original weights gives $x=0$. This proves positive definiteness for the combined null Gram, not merely for its two orientation principal blocks.

Next use the shifted Parseval estimate in the proof of Lemma 93.1. With $b_\delta=1+\delta$, $a_Y=a-rb_\delta(\cosh Y-1)>0$ and $g_\delta(Y)=r^2b_\delta^2\sinh^2Y/(4a_Y)$, it states, before any column deletion,
$$
 \sum_{z,\epsilon,\sigma,k}\alpha_\epsilon w_{\delta,\sigma}
       \|a_{\delta,\sigma,z,\epsilon,k}\|^2e^{2kY}
 \le(a/a_Y)^9(1+g_\delta(Y))^T.
 \tag{95.7}
$$
This estimate retains $3^{-1}$ and the legal multiplicities: the complex-shift transfer $|q(\theta+iY)|$ has column sums at most $1+g_\delta(Y)$, and restoring the parity factors costs at most $(a/a_Y)^9$. Summing genuine paths and applying Parseval, with the appropriate sign of the shift, proves (95.7).

Take $Y=4/[5(1+\delta)]$. The rational bounds of Theorem 93.2 give
$$
 a_Y\ge597/625,\quad a/a_Y\le200/199,\quad
 g_\delta(Y)\le\frac{81r^2}{400(597/625)},\quad
 2n_\delta Y\ge T/11250.
$$
Since $1/11250-81r^2/[400(597/625)]=\gamma$, each individual diagonal entry of $G_{\delta,\nu}$ at $(\sigma,n_\delta)$ is at most $C_*e^{-\gamma T}$. There is no factor two: we select one signed coefficient in (95.7). Rayleigh's principle and the proved positive definiteness give (95.2). The equality of positive spectra follows from $W^*W$ and $WW^*$. Lemma 89.1 supplies the bound on the actual $E$ using a genuine same-frame pair. Dividing by $p_*$ and using the reciprocal smallest eigenvalue proves (95.3).

Finally Proposition 90.2 with $M=N$, $B=1$ and $\rho(M)=1$ gives, for the actual Haar parity substate,
$$
 \operatorname{Tr}A^\Pi_{\delta,\nu}
 \ge a/576-(R/3)\kappa^{T-3},\qquad \kappa=(125/128)^{1/4}<1,
$$
because $(M^T)_{ij}\ge a/3$ and the stationary endpoint mass is $(M^T)_{ij}/3$. The full-degree sandwich is $S_{\delta,\nu}\preceq A^\Pi_{\delta,\nu}\preceq R^9S_{\delta,\nu}$. Sections 92–93 bound $\operatorname{Tr}(S_{\delta,\nu}-Q_{\delta,\nu})$ by $\tau_{92}+2\tau_*\to0$. Eventually the parity trace is at least $a/1152$ and this deletion is at most $a/(2304R^9)$, yielding the asserted trace lower bound. Since $\lambda_{\max}(G)\ge\operatorname{Tr}(G)/m_\delta$, (95.2) gives (95.4). $\square$

**Corollary 95.2 (Positive eigenvalues before parity measurement).** Let $A_{\delta,z}=U_{\delta,z}U_{\delta,z}^*$ be the original, unpinched Haar endpoint substate for the same one-block supply, with its original stationary and orientation masses. Order eigenvalues decreasingly. Put
$$
 \begin{gathered}
 N_\delta=\lceil(1+\delta)T/4000\rceil,\quad
 r_\delta=c_\delta(2N_\delta+1),\quad c_0=2,\ c_1=1,\\
 y_\delta=\frac{48}{125(1+\delta)},\quad
 C^{\rm phys}_\delta=\frac2{1-e^{-4y_\delta}},\quad
 g_{\rm phys}=\frac3{15625}>3C_E\ge3E.
 \end{gathered}
$$
There are finite constants $C_\delta$ such that, for $T\ge32$ and every original endpoint pair,
$$
 e^{-C_\delta(N_\delta+2+\log(T+1))}
 \le\lambda_{r_\delta+1}(A_{\delta,z})
 \le C^{\rm phys}_\delta e^{-g_{\rm phys}T}.
 \tag{95.8}
$$
In particular these are genuinely positive eigenvalues exponentially below $p_*$. The index $r_\delta+1$ identifies these eigenvalues in the decreasing order.

*Proof.* Let $P_N$ project in the original Haar label space onto degree at most $N=N_\delta$, on both null components or the single alternative component. Haar orthogonality and Lemma 89.1 give the exact positive decomposition
$$
 A_{\delta,z}=U_{\delta,z}P_NU_{\delta,z}^*
              +U_{\delta,z}(I-P_N)U_{\delta,z}^*,
$$
whose first term has rank at most $r_\delta$ and whose second has trace at most $C^{\rm phys}_\delta e^{-g_{\rm phys}T}$. The global tail bound also bounds each endpoint term. Min-max proves the upper inequality in (95.8).

Apply Theorem 87.1 to this same $U_{\delta,z}$ at degree $N_\delta+1$. Its Fourier space has dimension $c_\delta(2N_\delta+3)>r_\delta$. The length hypotheses hold: $T\ge11$ and, since $N_\delta\le T/2000+1$, $5(N_\delta+1)+15\le T/400+25\le T$ for $T\ge32$. Its quadratic lower bound and min-max give the lower inequality, including strict positivity. The gap $g_{\rm phys}-3C_E=1924713/48598765625>0$ proves the ridge comparison. Both estimates use the original unpinched synthesis. $\square$

**Precise limitation and the remaining joint question.** Theorem 95.1 disproves a uniform bound $\lambda_{\min}(G_{\delta,\nu})\ge e^{-ET-o(T)}$ on the retained central class spaces, even for the allowed sequence $B=1$. It also disproves subexponential unregularized inverse norms. Equation (95.3) says exactly
$$
 \|(G_{\delta,\nu}+p_*I)^{-1}\|_{\rm op}
       =p_*^{-1}(1+o(1)),
$$
uniformly over the stated sectors: even an improvement of the elementary $p_*^{-1}$ norm bound by a factor tending to infinity is impossible. The retained degrees are proportional to $T$, where the constant in §87 permits an extensive exponential loss.

The exact cross block still is
$$
 H_\nu(t)=[(G_\nu+tI)^{-1}]_{01}
   =-(G_{0,\nu}+tI)^{-1}D_\nu[(G_\nu+tI)^{-1}]_{11},
 \qquad
 G_\nu=\begin{pmatrix}G_{0,\nu}&D_\nu\\D_\nu^*&G_{1,\nu}\end{pmatrix}.
$$
Estimating this cross block requires control of the cross source $D_\nu$ on small-eigenvalue directions and the lower-right block of the full joint resolvent.

Thus for $h=1$, on each specified legal $B=o(T)$ sequence, the §94 target remains
$$
 \begin{gathered}
 \Xi_T(M_T)=\sum_\nu\sum_{j=1}^{M_T}t_j^3\|H_\nu(t_j)\|_{\rm F}^2
                  \le e^{-ET+o(T)},\qquad t_j=2^{-j},\\
 \bar d_T=192\cdot9^B(T+1),\qquad
 M_T=\max\left\{1,\left\lceil\frac{ET+\log\bar d_T}{\log2}\right\rceil\right\}.
 \end{gathered}
$$
By Corollary 94.5 this is equivalent to the rate-$E$ upper bounds for $K_{p_*}(Q_0,Q_1)$, $K(Q_0,Q_1)$ and the original Haar ridge $K_{H,p_*}$. The rate of this joint expression remains open, including the one-block supply at $h=1$.

## 追加锚（本行以下为增补区）

## 96. Joint central injectivity, exact full intersections and the weighted rate boundary

This section develops the completed worker note `mps/proof.txt` in `self-read-and-petz-variance-20261210`, independently audited against §§91–95 at Theory pin `74def0e1d0cbdaa89f515a484df796aa7381cf80`. Every new asymptotic assertion here concerns one true block at $h=1$. The preparation remains the original positive-real stationary preparation.

Keep $r=1/75$, $a=24/25$, $R=79/72$, $E=E_{\rm pair}(1)$ and the exact physical chart
$$
\begin{gathered}
 P=\mathbf1\mathbf1^{\mathsf T}/3,\quad C=P+r(I-P),\quad
 \omega=e^{2\pi\mathrm i/3},\quad
 \mathsf A_{ij}=r\omega^{i+j}/6,\quad
 \mathsf B=r(uv^{\mathsf T}-vu^{\mathsf T})/2,\quad
 u_j-\mathrm i v_j=\sqrt{2/3}\,\omega^j,\\
 q_{\delta,\sigma,ij}(\zeta)=C_{ij}+\kappa\mathsf B_{ij}
       +\lambda(\mathsf A_{ij}\zeta+\overline{\mathsf A}_{ij}\zeta^{-1}),\quad
 \lambda=1+\delta,\quad\kappa=\sigma(1-\delta),\quad\delta\in\{0,1\}.
\end{gathered}
$$
An edge $(i,j)$ means $j\to i$. The two null circles have weights $w_+=w_-=1/2$, and the merged alternative circle has weight $w_1=1$. For every original ordered endpoint $z=(i,j)$ and all 64 masks $\epsilon\in\mathcal E_z(T)$ of §95, retain the actual multiplicities $N_z(n)$ and put
$$
\begin{gathered}
 n=2m+\epsilon,\quad d=(T-|\epsilon|)/2,\quad\alpha_\epsilon=(a/3)^{|\epsilon|},\\
 f_{\ell,\nu}(\theta)[n]=3^{-1/2}\sqrt{N_z(n)}\prod_e q_{\ell,e}(e^{\mathrm i\theta})^{m_e}
       =\sum_{k=-d}^d a_{\ell,\nu,k}[n]e^{\mathrm i k\theta},\quad
 \nu=(z,\epsilon),\quad\ell\in\{+,-,1\}.
\end{gathered}
$$
Use exactly Definition 94.1 for $W_{\delta,\nu}$, $Q_{\delta,\nu}=W_{\delta,\nu}W_{\delta,\nu}^*$, $G_{\delta,\nu}=W_{\delta,\nu}^*W_{\delta,\nu}$ and $D_\nu=W_{0,\nu}^*W_{1,\nu}$. Its columns are $\sqrt{\alpha_\epsilon w_\ell}\,a_{\ell,\nu,k}$, with the §92 deletion and cutoffs $n_0=\lceil T/18000\rceil$, $n_1=\lceil T/9000\rceil$. A superscript ${\rm full}$ instead retains every $|k|\le d$ before either deletion. Thus $S_\delta=\bigoplus_\nu W^{\rm full}_{\delta,\nu}(W^{\rm full}_{\delta,\nu})^*$ is the coefficient substate of §91. All orientation interactions remain in the same physical sector.

**Theorem 96.1 (Joint injectivity in every original central sector).** For $T\ge32$, every original endpoint and all its 64 masks have injective joint central synthesis $[W_{0,\nu}\ W_{1,\nu}]$. Its Gram is positive definite with rank $2(2n_0+1)+(2n_1+1)$, and $\operatorname{ran}Q_{0,\nu}\cap\operatorname{ran}Q_{1,\nu}=\{0\}$.

**Proof.** Put $L=1+2r$ and define the Eulerian cubic polynomials
$$
 F(q)=q_{10}q_{21}q_{02}-q_{01}q_{12}q_{20},\qquad
 \Delta=\frac{r(1-r)^2}{3\sqrt3}.
$$
The original chart gives $\operatorname{tr}q=L$, $\det q_{0,\sigma}=r^2$, $\det q_1=0$, $F(q_{0,\sigma})=\sigma\Delta$ and $F(q_1)=0$. Indeed the restriction to $\mathbf1^\perp$ has characteristic polynomial $(t-r)^2-r^2\delta$, and expansion of the two triangle products gives the circulation identity. Consequently the homogeneous cubics
$$
 R_\pm=\tfrac12\left(\frac{\det q}{r^2}\pm\frac{F(q)}\Delta\right),\qquad
 R_1=\left(\frac{\operatorname{tr}q}{L}\right)^3-\frac{\det q}{r^2}
$$
evaluate as the three coordinate indicators on the components $+,-,1$. Every monomial here has zero directed divergence.

For completeness, let $\beta=e_i-e_j$ and $b=(\beta-\operatorname{div}\epsilon)/2$. The mask constraints give integral $b_v\in\{-1,0,1\}$ with sum zero. Correct $b$ with at most one edge from its negative vertex to its positive vertex, then add the four edges of the bidirectional star centered at zero. This constructs the §95 baseline $m^{\rm b}$ with $4\le|m^{\rm b}|\le5$. The counts $\epsilon+2m^{\rm b}$ have the required divergence and connected support. Adding doubled Eulerian monomials preserves a legal Euler trail, its endpoints and its mask.

Set $D_0=d-|m^{\rm b}|$ and $F_\ell=\prod_e q_{\ell,e}^{m^{\rm b}_e}>0$ on the real circle. The diagonal identities (95.5) show that homogeneous loop polynomials of degree $s$ realize every Laurent polynomial of degree at most $s$, separately on each component. Multiplication by $R_\ell$ therefore produces a row combination equal to $F_\ell P_\ell$ on that component and zero on the others, for arbitrary $\deg P_\ell\le D_0-3$. Every term has the same original degree $d$. Removing the common positive multiplicity factor is legitimate for this row-span argument.

The §95 bound gives $D_0\ge(T-19)/2\ge n_1+3$ for $T\ge32$, and all central indices survive the §92 deletion. If the joint synthesis annihilates $x$, put $X_\ell(\theta)=\sum_k x_{\ell,k}e^{-\mathrm i k\theta}$. Divide its row equations by the common factor $\sqrt{\alpha_\epsilon/3}\sqrt{N_z(n)}$, and pair them with an isolated row combination having $P_\ell=\sqrt{w_\ell}\,\overline{X_\ell}$. This gives
$$
 w_\ell\int_0^{2\pi}F_\ell(\theta)|X_\ell(\theta)|^2\frac{d\theta}{2\pi}=0.
$$
Strict positivity gives $X_\ell=0$ on each component. This proves joint injectivity, including both null orientations. $\square$

**Theorem 96.2 (Exact full ranks in one closed all-ones sector).** Fix only the actual sector $z=(0,0)$, $\epsilon=(1,\ldots,1)$ and $T=2d+9$, with $d\ge3$. Each single-component full synthesis has rank $2d+1$. The full null synthesis has rank $4d-4$, and the full joint synthesis has rank $6d-7$. The two null-orientation ranges intersect in six complex dimensions. The null-class and alternative ranges intersect in four complex dimensions. Their conjugation-invariant real dimensions are the same.

In this sector the six common null columns have indices $\pm d,\pm(d-1),\pm(d-2)$. The four common class directions have indices $\pm d,\pm(d-1)$, with
$$
 a_{1,\pm d}=2^d a_{0,\sigma,\pm d},\qquad
 a_{1,\pm(d-1)}=2^{d-1}a_{0,\sigma,\pm(d-1)}.
$$
These spans exhaust the respective intersections. Deleting just the two highest and two lowest indices in each component leaves joint rank $6d-11$ among $6d-9$ columns.

**Proof.** Here $\operatorname{div}m=0$. Every nonnegative integral Eulerian $m$ of degree $d$ is legal, because $2m+\epsilon$ contains every edge and admits a closed Euler trail starting at zero. Thus all Eulerian degree-$d$ row monomials occur, with positive common row factors.

Write $d_v=q_{vv}$ and introduce the invertible homogeneous loop coordinates
$$
 t=\frac{d_0+d_1+d_2}{1+2r},\qquad
 x=\frac2r\sum_v\omega^vd_v,\qquad
 y=\frac2r\sum_v\omega^{-v}d_v.
$$
On a physical component, $t=1$, $x=\lambda\zeta$ and $y=\lambda/\zeta$. The loop conics are $xy=t^2$ for the null and $xy=4t^2$ for the alternative. Set $c_v=d_v-rt$ and $s=r/(2\sqrt3)$. The off-diagonal pair whose remaining vertex is $v$ has entries $c_v\pm\kappa st$, so its two-cycle product is $c_v^2-s^2\kappa^2t^2$. Across the union,
$$
 \kappa^2t^2=\frac{4t^2-xy}{3}.
$$
The average triangle product is $c_0c_1c_2+s^2\kappa^2t^2(c_0+c_1+c_2)$. Their difference $\chi$ evaluates as $\Delta t^3,-\Delta t^3,0$ on $+,-,1$ and satisfies
$$
 (xy-t^2)\chi=0,\qquad
 \chi^2=\frac{\Delta^2}{3}t^4(4t^2-xy).
$$
Every Eulerian multigraph decomposes into loops, two-cycles and directed triangles. These formulas reduce every row polynomial to a homogeneous degree-$d$ loop polynomial plus $\chi$ times a degree-$(d-3)$ loop polynomial. Conversely both types are linear combinations of actual degree-$d$ Eulerian monomials. The relation for $\chi^2$ reduces all higher powers, so this describes the entire row space.

A homogeneous loop polynomial vanishes on both conics exactly when it is divisible by $(xy-t^2)(xy-4t^2)$. Each physical circle is Zariski dense in its conic, as substitution gives a Laurent polynomial vanishing on the unit circle. The two irreducible conic equations are coprime, so intersection of their principal ideals is their product. The even space therefore has dimension
$$
 \binom{d+2}{2}-\binom{d-2}{2}=4d-2,
$$
with the second term zero at $d=3$. The odd space evaluates only on the null conic and has dimension $2(d-3)+1=2d-5$. It changes sign between the null components, whereas the even space agrees there, so the two spaces are independent. This proves joint rank $6d-7$. Restriction to the null gives $(2d+1)+(2d-5)=4d-4$, and restriction to one component gives $2d+1$. Positive row factors and the original positive column weights preserve these ranks.

To identify the intersections, put $\beta_e=\mathsf B_e/\mathsf A_e$ and $\eta_e=C_e/\mathsf A_e$. The exact identities
$$
 \beta_{ij}=\mathrm i(\omega^i-\omega^j),\qquad
 \eta_{ij}\beta_{ij}=\mathrm i\frac{2(1-r)}r(\omega^{-j}-\omega^{-i})
$$
give $\sum_e m_e\beta_e=\sum_e m_e\eta_e\beta_e=0$ for Eulerian $m$. Expansion at $\zeta=\infty$ gives leading columns $\lambda^dH$ and $\lambda^{d-1}J$, independent of $\kappa$. In the third column the part odd in $\kappa$ is
$$
 \lambda^{d-2}H\kappa\left[
   \left(\sum m_e\beta_e\right)\left(\sum m_e\eta_e\right)
                         -\sum m_e\eta_e\beta_e\right]=0.
$$
Thus the first three columns agree between null orientations. Conjugation gives the last three. A single-component matrix has independent columns, so these six directions are independent. The rank identity gives intersection dimension $2(2d+1)-(4d-4)=6$, proving exhaustion. The first two columns and their conjugates obey the displayed alternative scaling and are independent. The class-intersection dimension is $(4d-4)+(2d+1)-(6d-7)=4$, proving exhaustion there too.

The kernel basis below shows that the §92 deletion leaves precisely the relations at $\pm(d-2)$ between null orientations, giving rank $6d-11$. The two remaining relations concern the specified full sector. Theorem 96.1 gives injectivity for the actual central cutoff. $\square$

**Theorem 96.3 (The original mixed pole and its physical mass).** In the full sector of Theorem 96.2, let $e_{+,k},e_{-,k},e_{1,k}$ be the original weighted column coordinates and put $s_k=(e_{+,k}+e_{-,k})/\sqrt2$, $n_k=(e_{+,k}-e_{-,k})/\sqrt2$. An orthonormal basis of the full joint kernel consists of
$$
\begin{gathered}
 n_k,\quad k=\pm d,\pm(d-1),\pm(d-2),\\
 h_k=\frac{2^j s_k-e_{1,k}}{\sqrt{1+4^j}},\quad
 (k,j)\in\{(d,d),(-d,d),(d-1,d-1),(-d+1,d-1)\}.
\end{gathered}
$$
If $P_{\ker}$ is its orthogonal projector and $P_0,P_1$ are the original class-coordinate projections, then
$$
 \eta_d:=\|P_0P_{\ker}P_1\|_{\rm F}^2
 =\frac{2\cdot4^d}{(1+4^d)^2}+\frac{2\cdot4^{d-1}}{(1+4^{d-1})^2}
 \le10\cdot4^{-d}.
$$
For $H^{\rm full}(t)=[(G^{\rm full}+tI)^{-1}]_{01}$, one has $\lim_{t\downarrow0}t^2\|H^{\rm full}(t)\|_{\rm F}^2=\eta_d$. Its isolated kernel term has integral and infinite dyadic weight exactly $\eta_d$ on $0<t<1$. Moreover every common positive suboperator $0\preceq L_0\preceq S_{0,\nu},S_{1,\nu}$ has $\operatorname{Tr}L_0\le\tau_{92}$, with $\tau_{92}$ exactly as in §94.

**Proof.** The orientation weights give $W^{\rm full}s_k=\sqrt{\alpha_\epsilon}\,a_{0,k}$ and $W^{\rm full}e_{1,k}=2^j\sqrt{\alpha_\epsilon}\,a_{0,k}$ at the four indicated indices. This proves the mixed relations. The six $n_k$ are pure null relations. These ten coordinate vectors are orthonormal and exhaust the kernel because the full joint matrix has $6d+3$ columns and rank $6d-7$.

Only the four $h_k$ contribute to the cross block of $P_{\ker}$. Each contributes $4^j/(1+4^j)^2$, giving the exact formula and its bound. Spectral decomposition yields
$$
 H^{\rm full}(t)=U/t+H_+(t),\qquad U=P_0P_{\ker}P_1,
$$
where $H_+(t)$ stays bounded as $t\downarrow0$ for each fixed $d$. Hence the limit follows, and
$$
 \int_0^1t^2\|U/t\|_{\rm F}^2dt
 =\sum_{j\ge1}2^{-3j}\|2^jU\|_{\rm F}^2=\eta_d.
$$
The inequality $\|U/t+H_+(t)\|_{\rm F}^2\le2\|U/t\|_{\rm F}^2+2\|H_+(t)\|_{\rm F}^2$ separates this term in an upper bound. The full squared cross resolvent also contains the cross term. Since $T=2d+9$, $\eta_d=e^{-(\log2)T+O(1)}$, and $E\le158/3110321<\log2$.

The range of $L_0$ lies in the four-dimensional class intersection $J$. The alternative full synthesis $W_1^{\rm full}$ is injective, and its four extreme columns span $J$. Pulling $L_0\preceq W_1^{\rm full}(W_1^{\rm full})^*$ back through this injective map gives $L_0=W_1^{\rm full}B(W_1^{\rm full})^*$ with $0\preceq B\preceq I$ and range in the extreme-coordinate projection $P_{\rm ext}$. Thus $B\preceq P_{\rm ext}$ and
$$
 \operatorname{Tr}L_0\le\alpha_\epsilon\sum_{k=\pm d,\pm(d-1)}\|a_{1,k}\|^2\le\tau_{92}.
$$
The final inequality is the original global positive column-trace bound of §92. It preserves the physical weights. $\square$

**Theorem 96.4 (Trace truncation below and above the physical ridge).** In every original central sector, diagonalize the positive spectra of $G_0,G_1$ as $(\lambda_a,u_a)$ and $(\mu_b,v_b)$. Set $p_a=W_0u_a/\sqrt{\lambda_a}$, $q_b=W_1v_b/\sqrt{\mu_b}$ and $\mathcal C_{ab}=\langle p_a,q_b\rangle$. Then $\mathcal C$ is a contraction and, for every common $p\ge0$,
$$
 u_a^*Dv_b=\sqrt{\lambda_a\mu_b}\,\mathcal C_{ab},\qquad
 K_p(Q_0,Q_1)=\sum_{\nu,a,b}\frac{\lambda_a\mu_b}{\lambda_a+\mu_b+p}|\mathcal C_{ab}|^2.
$$
For $\xi>0$, let $Q_\delta^>$ retain only physical eigenvalues strictly above $\xi$, and let $Q_\delta^\le=Q_\delta-Q_\delta^>$. Then
$$
 0\le K_p(Q_0,Q_1)-K_p(Q_0^>,Q_1^>)
 \le\operatorname{Tr}Q_0^\le+\operatorname{Tr}Q_1^\le.
$$
Thus deleting all modes at most $C_*e^{-\gamma T}$ costs $O(T)e^{-\gamma T}$ uniformly in $p\ge0$, where $C_*=(200/199)^9$ and $\gamma=917/17910000>E$. Deleting all modes at most $p_*=e^{-ET}$ costs $O(T)e^{-ET}$.

**Proof.** The physical singular vectors are orthonormal within each class, so their overlap matrix is a contraction. Their displayed source identity gives the spectral formula. Terms with $\lambda_a\le\xi$ sum to at most $\sum_{\lambda_a\le\xi}\lambda_a$, because $\lambda_a\mu_b/(\lambda_a+\mu_b+p)\le\lambda_a$ and $\sum_b|\mathcal C_{ab}|^2\le1$. Apply the symmetric estimate to $\mu_b\le\xi$. Removing both sets gives exactly the asserted commuting spectral deletion. There are $O(T)$ central modes over the fixed nine endpoints and 64 masks, proving the two trace estimates.

The remaining modes retain the full joint feedback. With $A_t=G_0+tI$, $B_t=G_1+tI$ and $\mathcal C_t=A_t^{-1/2}DB_t^{-1/2}$, Schur inversion gives
$$
 H(t)=-A_t^{-1/2}\mathcal C_t(I-\mathcal C_t^*\mathcal C_t)^{-1}B_t^{-1/2}.
$$
Theorem 96.1 gives $\|\mathcal C_0\|<1$ in each finite central sector. A uniform gap remains open. The trace estimate is for $K_p$ under commuting spectral deletion. Corollary 94.5 transfers the rate target, including its permitted ridge-scale errors. $\square$

**Theorem 96.5 (Exact bare overlap rate and the joint-energy bracket).** For the one-block sequence $T\to\infty$, sum over every original endpoint and mask and set
$$
 Z_T=\sum_\nu\|D_\nu\|_{\rm F}^2=\operatorname{Tr}(Q_0Q_1),\qquad
 \mathcal R_T=\sum_\nu\operatorname{Tr}(\Pi_{0,\nu}\Pi_{1,\nu}),
$$
where $\Pi_{\delta,\nu}$ projects onto $\operatorname{ran}Q_{\delta,\nu}$. Then
$$
 Z_T=e^{-ET+o(T)},\qquad
 \frac{Z_T}{2}\le K(Q_0,Q_1)\le\frac12\sqrt{Z_T\mathcal R_T},\qquad
 \mathcal R_T=O(T).
$$
Use the actual §94 choice $\bar d_T=192\cdot9(T+1)$ and $M_T=\max\{1,\lceil(ET+\log\bar d_T)/\log2\rceil\}$. Its joint resolvent satisfies
$$
 \frac{2}{625}Z_T\le\Xi_T(M_T)\le64K(Q_0,Q_1).
$$
Consequently, for either $\mathcal E_T=K(Q_0,Q_1)$ or $\mathcal E_T=\Xi_T(M_T)$,
$$
 \frac E2\le\liminf_{T\to\infty}\frac{-\log\mathcal E_T}{T}
 \le\limsup_{T\to\infty}\frac{-\log\mathcal E_T}{T}\le E.
$$

**Proof.** Let $A_H,C_H$ be the original unpinched Haar substates. For fixed physical frames $M,N$, their one-block overlap trace is $3^{-2}\|G(M,N)^T\|_{\rm F}^2$, with $G(M,N)_{ij}=\sqrt{M_{ij}N_{ij}}$. Uniform positivity and compactness give upper and lower constant multiples of $\rho(G(M,N))^{2T}$. The continuous function $-2\log\rho(G(M,N))$ has minimum $E$, and every neighborhood of a minimizing physical pair has positive product Haar mass. The elementary Laplace upper and lower bounds therefore give $\operatorname{Tr}(A_HC_H)=e^{-ET+o(T)}$. No uniqueness or Hessian assumption enters.

For fixed frames and endpoints, the 64 nonnegative parity overlap contributions $c_\epsilon$ sum to the original overlap. Hence $\sum c_\epsilon^2\ge(\sum c_\epsilon)^2/64$. Haar integration and the unchanged full-degree sandwich give
$$
 \operatorname{Tr}(S_0S_1)\ge R^{-18}\operatorname{Tr}(A_H^\Pi C_H^\Pi)
 \ge\frac{\operatorname{Tr}(A_HC_H)}{64R^{18}}.
$$
The total positive trace deletion from $S_0,S_1$ to $Q_0,Q_1$ is at most $\tau_{92}+2\tau_*$, where
$$
 \tau_{92}=4\cdot144^9(1+79^2T^2)75^{-T},\qquad
 \tau_*=2(200/199)^9e^{-\gamma T}.
$$
Since $\|S_\delta\|\le\operatorname{Tr}S_\delta\le1$, this also bounds the change in the trace product. Both deletion exponents exceed $E$, so $Z_T\ge e^{-ET+o(T)}$. Theorem 94.4 gives the matching upper bound $Z_T\le R^2e^{-ET}$.

Each physical eigenvalue is at most one, so the spectral denominator gives $K\ge Z_T/2$. The inequality $\lambda\mu/(\lambda+\mu)\le\sqrt{\lambda\mu}/2$, followed by Cauchy–Schwarz over physical eigenpairs, gives $K\le\sqrt{Z_T\mathcal R_T}/2$. Also $\mathcal R_T\le\sum_\nu\min(\operatorname{rank}Q_{0,\nu},\operatorname{rank}Q_{1,\nu})=O(T)$.

For the joint lower bound retain the first dyadic scale $t=1/2$. With $S_t=B_t-D^*A_t^{-1}D$, Schur inversion gives $H=-A_t^{-1}DS_t^{-1}$ and hence $D=-A_tHS_t$. Every sector joint Gram has norm at most two, and $0\prec S_t\preceq B_t$. Therefore $\|D\|_{\rm F}\le(2+t)^2\|H\|_{\rm F}$. Multiplying its squared consequence by $t^3=1/8$ and summing gives $\Xi_T(M_T)\ge2Z_T/625$. The upper bound $\Xi_T\le64K$ is Theorem 94.4. Taking logarithms proves the bracket. $\square$

The independently rerun standard-library `mps/replay.py` has SHA-256 `63d18da12f75266cbf1f0ebd9768d8ed94cd37a01cc0315472825dcffa419968`. It passed 33 characteristic-zero identity checks in $\mathbb Q(\mathrm i,\sqrt3)$ for the determinant, circulation, selectors, loop coordinates and cycle generators. It also enumerated legal Eulerian count rows and certified modular lower ranks over the checked prime $10009$. The all-ones fixtures at $d=3,4,5,6,12$ agree with the analytic ranks, leading-column relations and deletion ranks above. Other masks, including an open endpoint, provide modular lower certificates only. The analytic arguments establish the stated all-degree results and the all-mask central theorem.

The upper endpoint of the joint-energy bracket remains open as a limit. The unresolved §94 estimate requires weighted coupling control above the physical ridge and quantitative control of the remaining positive joint spectrum.

## 追加锚（本行以下为增补区）

## 97. Weighted spectral windows and bounded physical conic selectors

This append audits and develops `moving-pole-weighted-modes-20261210/mps/proof.txt` and its exact certificate against §§89–96 at Theory pin `8c20818deaa895b12abf943b6530a199cd12a163`. Every assertion below concerns one true block at $h=1$ in the original positive-real stationary experiment. The rate-$E$ upper bound and a slower infinite subsequence both remain unproved.

Keep $r=1/75$, $a=24/25$, $R=79/72$, $E=E_{\rm pair}(1)>0$, $p_*=e^{-ET}$ and $E\le158/3110321$. Use the physical chart and Definition 94.1 exactly as in §96: an edge $(i,j)$ means $j\to i$; all nine endpoints and their 64 admissible masks are retained. For $\nu=(z,\epsilon)$,
$$
 n=2m+\epsilon,\quad d=(T-|\epsilon|)/2,\quad\alpha_\epsilon=(a/3)^{|\epsilon|},\qquad
 f_{\ell,T,\nu}(\theta)[n]=3^{-1/2}\sqrt{N_z(n)}\prod_e q_{\ell,e}(e^{\mathrm i\theta})^{m_e}
 =\sum_{k=-d}^d a_{\ell,T,\nu,k}[n]e^{\mathrm i k\theta}.
$$
Here $N_z(n)$ counts actual legal paths, $\ell\in\{+,-,1\}$, $w_+=w_-=1/2$, and $w_1=1$ after merging the alternative's duplicate circle. Each component has one angle shared by its entire path; the hypothesis frames are independent. Count coordinates are the common isometry (90.6), not a full-count measurement. Only the original parity instrument is used physically; there is no onsite phase extension or new internal preparation.

The columns of $W_{\delta,\nu}$ are $\sqrt{\alpha_\epsilon w_\ell}\,a_{\ell,T,\nu,k}$ with exactly the §92 deletion and $n_0=\lceil T/18000\rceil$, $n_1=\lceil T/9000\rceil$. Set $G_\delta=W_\delta^*W_\delta$, $D=W_0^*W_1$, $G=\begin{pmatrix}G_0&D\\D^*&G_1\end{pmatrix}$ and $Q_\delta=\bigoplus_\nu W_\delta W_\delta^*$. Sector indices are suppressed in local formulas. Orientations occupy the same physical sector, with all their interactions retained; sector masses are never normalized. All rate logarithms are natural.

**Theorem 97.1 (Exact weighted above-ridge window criterion).** Let $P_\delta^>=\mathbf1_{(p_*,1]}(G_\delta)$ and let $Q_\delta^>$ be the corresponding physical spectral deletion, synthesized by $W_\delta P_\delta^>$. Put
$$
\begin{gathered}
 J_T=\lfloor ET/\log2\rfloor,\qquad P_{\delta,\nu,j}=\mathbf1_{(2^{-j-1},2^{-j}]\cap(p_*,1]}(G_{\delta,\nu}),\quad0\le j\le J_T,\\
 Z_{\nu,j,l}=\|P_{0,\nu,j}D_\nu P_{1,\nu,l}\|_{\rm F}^2,\qquad V_T=\max_{\nu,j,l}2^{\min(j,l)}Z_{\nu,j,l},\\
 m_T=576\big[2(2n_0+1)+(2n_1+1)\big].
\end{gathered}
$$
Empty bands contribute zero, including the possible last band at an exact dyadic ridge. Then
$$
 V_T/3\le K_{p_*}(Q_0^>,Q_1^>)\le1152(J_T+1)^2V_T,\qquad
 0\le K_p(Q_0,Q_1)-K_p(Q_0^>,Q_1^>)\le m_Tp_*\quad(p\ge0).
$$
Consequently the unchanged §94 rate target is equivalent to $V_T\le e^{-ET+o(T)}$, or equivalently
$$
 Z_{\nu,j,l}\le\exp\{-ET-\min(j,l)\log2+o(T)\}
$$
with one remainder uniform over all sectors and bands. The deletion error is rate $E$, not asserted to be $o(e^{-ET})$.

**Proof.** Physical eigenvalues are at most one. In a band pair, write $m=\min(j,l)$. Its denominator satisfies $2^{-m-1}<\lambda+\mu+p_*\le3\,2^{-m}$. In the class eigenbases, $|D_{ab}|^2=\lambda_a\mu_b|\langle p_a,q_b\rangle|^2$ by Theorem 96.4. Thus its contribution lies between $2^m Z/3$ and $2^{m+1}Z$. Sum at most $576(J_T+1)^2$ nonnegative contributions. The same theorem bounds the commuting deletion by its actual discarded trace, at most $m_Tp_*$. Apply Corollary 94.5. In particular, the bare estimate $\sum_\nu\|D_\nu\|_{\rm F}^2=e^{-ET+o(T)}$ lacks the extra window weight. $\square$

**Theorem 97.2 (Frequency localization of actual spectral windows).** Let $F_{\delta,n}$ project onto surviving Fourier labels $|k|\le n$ in each orientation. For $n\ge0$ and every $Y>0$ with $a_Y=a-r(1+\delta)(\cosh Y-1)>0$,
$$
\begin{gathered}
 \sum_\nu\|(I-F_{\delta,n})P_{\delta,\nu,j}\|_{\rm F}^2\le2^{j+1}\tau_\delta(n),\\
 \tau_\delta(n)=2(a/a_Y)^9\exp\{T\log(1+g_\delta(Y))-2(n+1)Y\},\qquad
 g_\delta(Y)=\frac{r^2(1+\delta)^2\sinh^2Y}{4a_Y}.
\end{gathered}
$$
**Proof.** Pair $G_\delta\succeq2^{-j-1}P_{\delta,\nu,j}$ with the positive projection $I-F_{\delta,n}$ and sum traces. The remaining trace is a literal sum of squared weighted high Fourier columns, bounded by Lemma 93.1; deleting columns only decreases it. Leakage is exponentially small when $2(n+1)Y-T\log(1+g_\delta(Y))-(j+1)\log2$ has a positive linear margin. This neither diagonalizes the Gram nor identifies Fourier coordinates with physical eigenmodes, and alone does not prove Theorem 97.1's source bound. $\square$

**Theorem 97.3 (Bounded selectors using actual path multiplicities).** Put $d_v=q_{vv}$, $L=1+2r=77/75$, $\omega=e^{2\pi\mathrm i/3}$ and
$$
 \tau=(d_0+d_1+d_2)/L=1,\qquad x=(2/r)\sum_v\omega^vd_v=(1+\delta)\zeta,\qquad
 y=(2/r)\sum_v\omega^{-v}d_v=(1+\delta)\zeta^{-1}.
$$
The homogeneous quadratics $s_0=(4\tau^2-xy)/3$ and $s_1=(xy-\tau^2)/3$ are the class indicators on both null orientations and the merged alternative. Writing $s_\delta(q)=\sum_s c_{\delta,s}q^s$ over the six degree-two loop monomials, their exact coefficient absolute sums and comparison constant are
$$
 C_0=45000+4(75/77)^2,\qquad C_1=45000+(75/77)^2,\qquad
 c_{\rm sel}=(C_0^2+C_1^2)^{-1}=\frac{35153041}{142384824369140625}.
$$
For $T\ge4$, let $V$ restrict length-$(T-4)$ count rows to paths visiting all three vertices. On these rows define
$$
 (R_su)[n']=\sqrt{\frac{N_z(n')}{N_z(n'+2s)}}\,u[n'+2s],\qquad
 L_\delta=\sum_s c_{\delta,s}R_s.
$$
Then $\|R_s\|\le1$, $\|L_\delta\|\le C_\delta$ and
$$
 L_0f_{\pm,T}=Vf_{\pm,T-4},\quad L_0f_{1,T}=0,\qquad
 L_1f_{\pm,T}=0,\quad L_1f_{1,T}=Vf_{1,T-4}.
$$
**Proof.** The diagonal chart gives $xy=(4/r^2)(\sum_vd_v^2-\sum_{u<v}d_ud_v)$ and $\tau^2=(75/77)^2(\sum_vd_v^2+2\sum_{u<v}d_ud_v)$, proving the indicators and constants. For a fully visiting path of counts $n'$, insert $2s_v$ loops at the first occurrence of vertex $v$. Deleting those initial inserted loops recovers the path, proving the actual injection $N_z(n'+2s)\ge N_z(n')>0$. Distinct $n'$ map to distinct count coordinates, so $R_s$ is a contraction. Its multiplicity roots cancel exactly in $R_sf_{\ell,T}=q_\ell^sVf_{\ell,T-4}$, proving the identities. Both sides retain the single factor $3^{-1/2}$; coefficient extraction preserves $\sqrt{\alpha_\epsilon w_\ell}$ since the mask and masses are unchanged. Without $V$ the injection fails: a path missing a vertex cannot acquire a disconnected loop there. These operators prove inequalities and introduce no physical measurement. $\square$

**Theorem 97.4 (Four-edge-shortened Gram comparison and rate error).** For $T\ge40$ form $W_\delta^-$ at length $T-4$ using exactly the length-$T$ column labels, cutoffs and weights, with a zero column outside the shorter degree. These central labels also survive the shorter §92 deletion. Set
$$
 B_\delta=(W_\delta^-)^*W_\delta^-,\qquad B_\delta^V=(VW_\delta^-)^*(VW_\delta^-),\qquad
 \varepsilon_T=4(17/25)^{T-4}.
$$
In each original sector,
$$
 G\succeq c_{\rm sel}\operatorname{diag}(B_0^V,B_1^V),\qquad
 B_\delta-B_\delta^V\succeq0,\qquad \sum_{\delta,\nu}\operatorname{Tr}(B_\delta-B_\delta^V)\le\varepsilon_T,
$$
and hence $G\succeq c_{\rm sel}\operatorname{diag}(B_0,B_1)-c_{\rm sel}\varepsilon_TI$. With $A_\delta(t)=G_\delta+tI$, its actual Schur complements satisfy
$$
 S_1(t)=A_1(t)-D^*A_0(t)^{-1}D\succeq tI+c_{\rm sel}B_1^V,\qquad
 S_0(t)\succeq tI+c_{\rm sel}B_0^V.
$$
Put $\bar d_T=192\cdot9(T+1)$, $M_T=\max\{1,\lceil(ET+\log\bar d_T)/\log2\rceil\}$ and $t_j=2^{-j}$. For all sufficiently large $T$, uniformly for $1\le j\le M_T$,
$$
 G+t_jI\succeq c_{\rm sel}\operatorname{diag}(B_0,B_1)+(t_j/2)I,\qquad
 S_\delta(t_j)\succeq c_{\rm sel}B_\delta+(t_j/2)I.
$$
**Proof.** Apply both selectors to $W_0u_0+W_1u_1$ and sum squared norms; Theorem 97.3 gives the first inequality, including the null-orientation interaction. By Parseval, the omitted trace is bounded by the physical probability of missing a vertex, because $\alpha_\epsilon\le\prod_eq_e^{\epsilon_e}$. For a specified missing vertex the stationary start avoids it with probability $2/3$, and each later transition avoids it with probability at most $1-a/3=17/25$. Union over three vertices and sum the two classes gives $\varepsilon_T$. Each positive local error has norm at most this global trace. Minimizing the joint quadratic form over the other class proves the Schur bounds with full feedback. Finally $t_j\ge p_*/(2\bar d_T)$ and $-\log(17/25)\ge8/25>E$, so $c_{\rm sel}\varepsilon_T/t_j\to0$. The shortened cutoff remains the length-$T$ cutoff, not its rerounded length-$(T-4)$ value. $\square$

**Theorem 97.5 (Weighted source upper bound retaining Schur feedback).** Define $C_\delta(t)=tI+c_{\rm sel}B_\delta^V$ and $H(t)=[(G+tI)^{-1}]_{01}$. Then
$$
 t^3\|H(t)\|_{\rm F}^2\le\psi_\nu(t):=\min\left\{
 t^2\|A_0(t)^{-1}D C_1(t)^{-1/2}\|_{\rm F}^2,
 t^2\|C_0(t)^{-1/2}D A_1(t)^{-1}\|_{\rm F}^2\right\}.
$$
Thus $\Xi_T(M_T)\le\Psi_T:=\sum_\nu\sum_{j=1}^{M_T}\psi_\nu(t_j)$, and $\Psi_T\le e^{-ET+o(T)}$ suffices for the original rate target.

**Proof.** Schur inversion gives $H=-A_0^{-1}DS_1^{-1}$. Since $S_1\succeq C_1\succeq tI$, the matrix $U=C_1^{1/2}S_1^{-1}C_1^{1/2}$ is a positive contraction. Factor $H=-A_0^{-1}DC_1^{-1/2}UC_1^{-1/2}$ to obtain $\|H\|_{\rm F}\le t^{-1/2}\|A_0^{-1}DC_1^{-1/2}\|_{\rm F}$. The symmetric expression gives the other bound. This uses no squaring of a Loewner inequality. Sum and apply Corollary 94.5. $\square$

Theorems 97.4–97.5 also hold after above-ridge deletion: use the synthesis $W_\delta P_\delta^>$ on $\operatorname{ran}P_\delta^>$, replace $D$ by $P_0^>DP_1^>$ and compress $B_\delta^V$ by the same projections. Congruence proves the comparison. Apply Schur inversion to this new joint Gram's own resolvent, not a block of the old inverse. The proof of Theorem 94.4 applies to this pair: its dimension is no larger and its bare-overlap tail is at most $R^2e^{-ET}$. Hence a rate-$E$ bound for the resulting $\Psi_T^>$ suffices, after adding Theorem 97.1's $m_Tp_*$ error, for the full coefficient and original Haar targets.

The precise remaining issue is to prove Theorem 97.1's uniformly weighted projected-source bounds, or the sufficient estimate $\Psi_T^>\le e^{-ET+o(T)}$ (alternatively $\Psi_T\le e^{-ET+o(T)}$). The bounded selectors move positive-spectrum control to explicit visiting covariances four edges earlier; they provide no proved subexponential lower bound for $\inf_{u\ne0}u^*B_\delta^Vu/(u^*G_\delta u)$ on above-ridge labels. Even such an angle-gap bound alone would not supply the missing source weights. Full rank, Fourier localization, unweighted row-span identities and the bare overlap cannot be promoted to this estimate; no continuous unitary angle-shift covariance on count space has been established. The §96.5 exponent bracket remains $E/2$ through $E$. Conversely $V_T\ge e^{-bT-o(T)}$ infinitely often for fixed $b<E$ would give a slower certificate: the proof of Proposition 94.6 yields $K_{H,p_*}\ge K_{p_*}(Q_0,Q_1)-\varepsilon_{\rm par}$ with $\varepsilon_{\rm par}=o(e^{-ET})$. No such lower certificate is proved here.

The standard-library replay `mps/replay.py`, SHA-256 `9e6fd57c52b6d856b3c8705763fb646e110af580230038169a630dd898943515`, was independently rerun and its JSON exactly matched `mps/certificate.json`: 6 selector identities, 270 weighted row-polynomial checks, 6930 positive multiplicity comparisons at shorter lengths 4, 5 and 6, all endpoint/mask and both-parity guards, and 256 scalar window checks passed in exact arithmetic. The disconnected-loop guard also passed. These fixtures verify algebra and finite counts; the insertion and matrix arguments above establish the all-length inequalities. They certify no asymptotic exponent, Lean/kernel verification or official acceptance.

## 追加锚（本行以下为增补区）
