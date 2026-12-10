# Jacobi KMS testing with matched binary likelihood laws

This volume continues the physical collar preparations and shared cutoff of
[*Jacobi KMS active label cutoff*](JACOBI_KMS_ACTIVE_LABEL_CUTOFF.md).
The sign-pair construction was derived in an independent Codex CLI research
seat and checked by the Theory owner. It uses ordinary mathematical proofs.

## 86. Mixed cumulants across a physical binary label switch

Use the connected positive-hopping Jacobi half-line at inverse temperature one,
the erased site and the observed first two sites of Proposition 2.1 of the
preceding volume. Keep its interaction, observation orbitals, ordinary Petz
map and finite collar of admissible preparation perturbations. Denote the
preceding proposition's open preparation chart by $W\mapsto(K_W,L_W)$,
where $K_W$ is the observed Gibbs symbol and $L_W$ its actual ordinary
Petz-return symbol.

Fix a $p<1/2$ sufficiently near the reference symmetric-orbital occupation
and put $V=p(1-p)$ and $\theta=\log(p/(1-p))$. For a logit $y$ let
$\ell(y)=(1+e^{-y})^{-1}$. In the fixed orbitals the common observed null
is the occupation law $P=\mathrm{Bern}(p)\otimes\mathrm{Bern}(1-p)$.
For small positive $a,b$ let alternative $Q_1(a)$ have occupations
$(\ell(\theta+a),1-p)$, and define $Q_2^s(b)$ by occupations
$(\ell(\theta+s b),\ell(-\theta+s b))$, with $s=\pm1$.
Choose $a$ small and $b>0$ so that the pairwise relative entropies to
the common null coincide at $I>0$.

**Theorem 86.1 (Binary-equivalent preparations with distinct compound second orders).**
For any finite real $\lambda$, choose the unique nearby positive tilts
$a_m,b_m$ so the relative entropies from $P$ are
$I+\lambda/(2\sqrt m)$ and $I-\lambda/(2\sqrt m)$, respectively.
Both sign experiments are realizable by the same physical preparation chart.
Their uncut binary likelihood laws and optimal binary ROC curves coincide
for each label and at every copy count.

With either the exact uncut laws or the actual one-bond cuts at one
common sequence of positions, assume the uniform cutoff error is
$B_m=o(m^{-1/2})$. Optimize over every collective effect subject to each
alternative acceptance probability being at most $\exp(-mI-\sqrt m\,x)$.
The optimum worst null rejection probability converges to
$$
 F_s(x;\lambda)=
 \Phi(u)+\Phi(v)-\Phi_2(u,v;s/\sqrt2),\qquad
 u=(x-\lambda/2)/\sigma_1,\quad v=(x+\lambda/2)/\sigma_2
$$

where $\sigma_1=a\sqrt V$, $\sigma_2=b\sqrt{2V}$, and $\Phi_2$ is the
bivariate standard normal distribution function with the stated correlation.
The common-test second-order exponent at null error $\varepsilon\in(0,1)$
is the unique $x_s$ with $F_s(x_s;\lambda)=\varepsilon$. It satisfies
$x_+>x_-$ for every finite drift. At $x=\lambda=0$ the two optimum rejection
probabilities tend to $5/8$ and $7/8$.

The binary exponents switch their ordering at
$\lambda_c=(\sigma_2-\sigma_1)\Phi^{-1}(\varepsilon)$ identically for both
signs. At every finite drift, each alternative cost is tight in every
optimal compound effect at all sufficiently large copy counts.

**Proof.** The null and all alternative symbols lie in the chart for
small enough tilts. The choices use distinct collar perturbations with
the same reference and the same graph. Nonzero occupation gaps give
nonzero physical hopping covariance in the two sites, so the observed
states are nonproduct on the sites. The cut densities converge uniformly
to these uncut ones by Proposition 5.2 of the preceding volume and remain
faithful and nonproduct.

Let $Y_+=X_+-p$, $Y_-=X_--(1-p)$ under $P$. The two divergences are
$$
 I_1(a)=\log(1-p+pe^a)-pa,\qquad
 I_2(b)=\log(1+2V(\cosh b-1)).
$$

They are strictly increasing at every positive tilt, which gives the tie
and the moving parameters. The centered log likelihoods are exactly
$-a Y_+$ and $-s b(Y_++Y_-)$. The outcome permutation
$(X_+,X_-)\mapsto(1-X_-,1-X_+)$ preserves $P$ and interchanges the
two signs of alternative 2. Alternative 1 is identical in both experiments.
Tensor powers of that permutation prove equality of all binary ROC curves.
The mixed covariance, in contrast, is $s Vab$, so its correlation is
$s/\sqrt2$. More generally at fixed tilts the mixed cumulant with orders
$r,t\ge1$ is $(-a)^r(-s b)^t$ times the order-$r+t$ Bernoulli$(p)$
cumulant, by independence of $Y_+$ and $Y_-$.

For the uncut experiment each collective effect can be dephased in the
common occupation-word basis while preserving all its risks. Write $L_j$
for the $m$-copy log likelihood against alternative $j$. The common test
accepting when both $L_j\ge mI+\sqrt m\,x$ is feasible by change of measure.
Conversely at budget $e^{-R}$ an arbitrary test can accept on either event
$L_j<R-g$ with null probability at most $e^{-g}$. A union bound gives the
converse for the minimum of the scores. Taking $R=mI+\sqrt m\,x$ and
$g=m^{1/4}$, the bounded triangular-array central limit theorem gives the
displayed joint Gaussian probability. The limiting covariance is positive
definite, so the threshold boundaries have probability zero.

For the physical cuts every one-copy Fock density changes by $O(B_m)$
in norm in the fixed finite observation dimension and has a common
positive spectral floor. On the null, relative entropy from the uncut
density is $O(B_m^2)$ by the logarithmic derivative bound along their
line segment. Tensorized relative entropy and Pinsker give an
$O(\sqrt m B_m)=o(1)$ risk error for every effect. For each alternative,
the cut and uncut densities bracket each other in Loewner order by factors
$\exp(\pm C B_m)$. Tensoring gives factors $\exp(\pm C m B_m)$ for the
actual costs. The cutoff shift $C m B_m=o(\sqrt m)$ in both directions
therefore transfers the full optimal-risk limit. This comparison applies
to the two actual cut nulls even when they differ and to all actual costs,
even when their cut densities fail to commute.

The Gaussian distribution of the minimum has a positive density at each
finite threshold, so strict level crossings give the exponent expansion.
The normal quadrant identity
$\Phi_2(0,0;\rho)=1/4+\arcsin(\rho)/(2\pi)$ gives the two stated values.
At general thresholds the derivative of $\Phi_2$ with respect to
correlation is its bivariate density, strictly positive. This gives the
strict exponent comparison.

The same argument for one alternative gives coefficients
$\lambda/2+\sigma_1\Phi^{-1}(\varepsilon)$ and
$-\lambda/2+\sigma_2\Phi^{-1}(\varepsilon)$. The switch is their equality.
The divergence tie and Taylor expansion give
$\sigma_2^2-\sigma_1^2=V(1-2p)a^3/3+O(a^4)>0$ for small $a$.
The common exponent lies strictly below both binary coefficients, since
the second score contributes a positive open rectangle to rejection at
either binary threshold. If one alternative cost were slack at a finite
optimum, mix its effect with the binary optimum for the active alternative.
The worst null error remains feasible by convexity. For a sufficiently
small mixture the slack cost stays strictly below the compound optimum,
while the active cost strictly falls. The strict improvement contradicts
optimality and proves both costs are active. $\square$

The joint coefficient above uses realizable commuting uncut labels and their
identity-preserving common cuts. The full transverse critical-cutoff law in
the preceding volume remains open. The physical comparison uses the
ordinary quasi-free recovery chart from that volume and its
[fermionic Gaussian Petz formula](https://arxiv.org/abs/1811.04956).

## 追加锚（本行以下为增补区）

## 87. Noncommuting physical preparations and an exact robustness radius

This section extends the sign-pair construction of §86 within the same physical preparation chart. The source baseline is Theory commit `e37d731e8449a505792a125e4c0d7a7f3ddb88c5`. The ordinary Petz formula, physical inverse chart and uniform cutoff estimates are inherited from the preceding volume, as used in §86.

Keep the connected positive-hopping Jacobi half-line, reference Hamiltonian $H_0$, inverse temperature one, erased site, observed first two sites and fixed orbitals $u_+,u_-$. Write
$$
\mathcal F:W\longmapsto(K_W,L_W)
$$
for the same six-parameter physical preparation chart: four onsite coordinates and changes to the first two bonds. Here $K_W$ is the observed Gibbs symbol and $L_W$ is its actual ordinary Petz-return symbol. Work in a compact neighborhood strictly inside the faithful, positive-bond inverse-chart domain.

Use the notation of §86:
$$
V=p(1-p),\qquad
\theta=\log\frac p{1-p},\qquad
\ell(y)=\frac1{1+e^{-y}},
\qquad p<\frac12.
$$
Choose sufficiently small positive $a,b$ with
$$
\begin{aligned}
I_1(a)&=\log(1-p+pe^a)-pa=I,\\
I_2(b)&=\log\!\bigl(1+2V(\cosh b-1)\bigr)=I>0.
\end{aligned}
$$
For a fixed finite $\lambda\in\mathbb R$, choose the nearby positive parameters $a_m,b_m$ by
$$
I_1(a_m)=I+\frac{\lambda}{2\sqrt m},
\qquad
I_2(b_m)=I-\frac{\lambda}{2\sqrt m}.
$$
All statements involving these moving parameters concern sufficiently large $m$.

**Theorem 87.1 (Physical noncommuting preparations with exact binary equivalence).**

In orbital order $(+,-)$, put
$$
\begin{aligned}
K&=\operatorname{diag}(p,1-p),\\
L_{1,m}&=\operatorname{diag}\bigl(\ell(\theta+a_m),1-p\bigr),\\
q_{1,m}^s&=\ell(\theta+s b_m),\qquad
q_{2,m}^s=\ell(-\theta+s b_m),\\
L_{2,m}^s(h)&=
\begin{pmatrix}
q_{1,m}^s&h\\
h&q_{2,m}^s
\end{pmatrix},
\qquad s\in\{+1,-1\}.
\end{aligned}
$$
For all sufficiently small real $h$, these pairs are realized by the same physical inverse chart:
$$
W_{1,m}=\mathcal F^{-1}(K,L_{1,m}),
\qquad
W_{2,m}^s(h)=\mathcal F^{-1}(K,L_{2,m}^s(h)).
$$
Their uncut observed Gibbs nulls are exactly the common state $\rho=\rho_K$, and their alternatives are the actual ordinary Petz returns
$$
\tau_{1,m}=\rho_{L_{1,m}},
\qquad
\tau_{2,m}^s(h)=\rho_{L_{2,m}^s(h)}.
$$

In Fock order $(00,10,01,11)$,
$$
\rho=\operatorname{diag}\bigl(V,p^2,(1-p)^2,V\bigr).
$$
For $q=(q_1,q_2)\in(0,1)^2$, define
$$
u=(1-q_1)(1-q_2),\quad
v=q_1q_2,\quad
A=q_1(1-q_2),\quad
B=(1-q_1)q_2,\quad z=h^2.
$$
The exact quasi-free density associated with
$\left(\begin{smallmatrix}q_1&h\\h&q_2\end{smallmatrix}\right)$ is
$$
\tau_q(h)
=(u-z)\ \oplus\
\begin{pmatrix}
A+z&h\\
h&B+z
\end{pmatrix}
\ \oplus\ (v-z).
\tag{87.1}
$$
It is strictly positive precisely when
$$
0\le z<\min(u,v).
\tag{87.2}
$$
The inverse chart may impose a smaller neighborhood.

For every sufficiently small $h\ne0$, label 2 fails to commute with the common null and with label 1. The states remain nonproduct on the physical sites. Nevertheless, for each label separately, the uncut binary experiments under the two signs have identical optimal ROC curves at every copy count.

**Proof.** The pairs $(K,L_{1,m})$ and $(K,L_{2,m}^s(h))$ remain in the fixed open chart when the tilts and $h$ are sufficiently small. Applying its inverse gives actual preparation parameters with the prescribed Gibbs and recovered symbols. The reference and recovery map are those already fixed in §86.

For a faithful two-mode symbol $L$, the quasi-free density is
$$
\rho_L=\det(I-L)\,\Gamma\!\bigl(L(I-L)^{-1}\bigr),
$$
where $\Gamma$ denotes fermionic second quantization. Its one-particle block is $L-\det(L)I$. This gives (87.1). Since $AB=uv$,
$$
\det
\begin{pmatrix}
A+z&h\\
h&B+z
\end{pmatrix}
=(u-z)(v-z).
$$
Together with the two scalar blocks and the positive trace of the middle block, this proves (87.2). The density has trace one.

The relevant commutator entry is
$$
[\rho,\tau_q(h)]_{10,01}
=\bigl(p^2-(1-p)^2\bigr)h
=(2p-1)h\ne0.
$$
Writing $A_{1,m},B_{1,m}$ for the one-particle Fock masses of $\tau_{1,m}$ gives
$$
[\tau_{1,m},\tau_q(h)]_{10,01}
=(A_{1,m}-B_{1,m})h
=\bigl(\ell(\theta+a_m)-(1-p)\bigr)h\ne0
$$
for the chosen small tilts.

In physical-site coordinates, the off-diagonal entry of $L_{2,m}^s(h)$ is
$$
\frac{q_{1,m}^s-q_{2,m}^s}{2},
$$
independently of real $h$, and is nonzero. The corresponding entries for $K$ and $L_{1,m}$ are also nonzero. Their nonzero physical-site hopping expectations imply nonproductness. Faithfulness and strictly positive pre-deletion bonds persist inside the chart.

For binary equivalence, observe that
$$
(q_{1,m}^-,q_{2,m}^-)
=(1-q_{2,m}^+,1-q_{1,m}^+).
$$
This swaps $u,v$ and leaves $A,B$ unchanged. Let $U$ exchange $00$ and $11$ while fixing $10$ and $01$. Then
$$
U\rho U^\dagger=\rho,
\qquad
U\tau_{2,m}^+(h)U^\dagger=\tau_{2,m}^-(h).
$$
Tensor powers of $U$ establish exact equality of the binary ROC curves for label 2. Label 1 is identical under the two signs. This is a statistical unitary equivalence; $U$ need not be a physical Gaussian operation and does not simultaneously preserve label 1. The physical experiments themselves were constructed through $\mathcal F^{-1}$. $\square$

**Theorem 87.2 (Exact finite-copy comparison for every collective effect).**

Let $P$ be the diagonal law of $\rho$, and let $Q_{1,m}$ and $Q_{2,m}^s$ be the diagonal alternative laws at $h=0$. For an occupation word $w^m$, define the base scores
$$
L_{j,m}^s(w^m)
=\sum_{n=1}^m
\log\frac{P(w_n)}{Q_{j,m}^s(w_n)},
$$
with $Q_{1,m}^s=Q_{1,m}$.

For a fixed row, abbreviate the masses of $Q_{2,m}^s$ by $u,v,A,B$, and define
$$
\begin{aligned}
d(z)&=\log\left(1+\frac z{\min(A,B)}\right),\\
r(z)&=\log\frac{uv+\max(A,B)z}{(u-z)(v-z)}\\
&=d(z)-\log(1-z/u)-\log(1-z/v).
\end{aligned}
\tag{87.3}
$$
On the faithful domain (87.2), these constants satisfy $0\le d(z)\le r(z)$ and are identical under the two signs.

Let $T$ denote acceptance of the null, and define
$$
\pi_{s,h,m}(R)=
\min_{\substack{0\le T\le I\\
\operatorname{Tr}(T\tau_{1,m}^{\otimes m})\le e^{-R}\\
\operatorname{Tr}(T(\tau_{2,m}^s(h))^{\otimes m})\le e^{-R}}}
\operatorname{Tr}\bigl((I-T)\rho^{\otimes m}\bigr).
$$
The minimization is over the full $m$-copy Fock matrix algebra. For every real $R$ and every $g>0$,
$$
\begin{aligned}
&P^{\otimes m}\!\left\{
L_{1,m}\le R-g
\ \text{or}\
L_{2,m}^s\le R-mr(z)-g
\right\}
-2e^{-g/2}\\
&\hspace{2cm}\le \pi_{s,h,m}(R)\\
&\hspace{2cm}\le
P^{\otimes m}\!\left\{
L_{1,m}<R
\ \text{or}\
L_{2,m}^s<R+md(z)
\right\}.
\end{aligned}
\tag{87.4}
$$

**Proof.** Formula (87.1) gives the exact one-copy identities
$$
\begin{aligned}
e^{d(z)}
&=\max_w\frac{(\tau_{2,m}^s(h))_{ww}}{Q_{2,m}^s(w)},\\
e^{r(z)}
&=\max_w Q_{2,m}^s(w)
\bigl((\tau_{2,m}^s(h))^{-1}\bigr)_{ww}.
\end{aligned}
\tag{87.5}
$$
For the second identity, the middle inverse block has diagonal entries
$$
\frac{B+z}{(u-z)(v-z)},
\qquad
\frac{A+z}{(u-z)(v-z)}.
$$
After multiplication by $A$ and $B$, their maximum is
$$
\frac{uv+\max(A,B)z}{(u-z)(v-z)}.
$$
It dominates the vacuum and double-occupation ratios. The first identity follows directly from the diagonal entries in (87.1). Both constants are sign invariant because only $u,v$ interchange.

For achievability, take the diagonal projection accepting exactly on
$$
L_{1,m}\ge R,\qquad
L_{2,m}^s\ge R+md(z).
$$
Change of measure bounds its base costs by $e^{-R}$ and $e^{-R-md(z)}$, respectively. The diagonal entries of a tensor power tensorize in the fixed occupation basis. The first identity in (87.5) therefore bounds its actual label-2 cost by $e^{-R}$. Its null rejection is the probability on the right of (87.4).

For the converse, let $T$ be any feasible collective effect. Let $B_1,B_2$ be the diagonal projections onto
$$
L_{1,m}\le R-g,
\qquad
L_{2,m}^s\le R-mr(z)-g,
$$
respectively, and put $Y_j=B_j\rho^{\otimes m}B_j$. Hilbert–Schmidt Cauchy–Schwarz gives, with $\tau_j^{\otimes m}$ denoting the corresponding actual alternative,
$$
\begin{aligned}
\bigl(\operatorname{Tr}(TY_j)\bigr)^2
&\le
\operatorname{Tr}(T\tau_j^{\otimes m})\,
\operatorname{Tr}\!\left(
T Y_j(\tau_j^{\otimes m})^{-1}Y_j
\right)\\
&\le e^{-R}
\operatorname{Tr}\!\left(
Y_j(\tau_j^{\otimes m})^{-1}Y_j
\right).
\end{aligned}
$$
For label 2, the second identity in (87.5) yields
$$
\begin{aligned}
\operatorname{Tr}\!\left(
Y_2((\tau_{2,m}^s(h))^{\otimes m})^{-1}Y_2
\right)
&\le e^{mr(z)}
\sum_{w^m\in B_2}
\frac{P^{\otimes m}(w^m)^2}
{(Q_{2,m}^s)^{\otimes m}(w^m)}\\
&\le e^{R-g}.
\end{aligned}
$$
For label 1 the same estimate holds with $r=0$. Hence
$\operatorname{Tr}(TY_j)\le e^{-g/2}$ for both labels.

Let $B$ be the union projection of $B_1,B_2$. Since $\rho^{\otimes m}$ and these projections are diagonal,
$$
B\rho^{\otimes m}B
\le B_1\rho^{\otimes m}B_1+B_2\rho^{\otimes m}B_2.
$$
There are no cross-block terms in the null acceptance. Acceptance off $B$ is at most $1-P^{\otimes m}(B)$, so
$$
\operatorname{Tr}(T\rho^{\otimes m})
\le 1-P^{\otimes m}(B)+2e^{-g/2}.
$$
This proves the lower bound. No dephasing or commuting assumption was imposed on $T$ or on the actual label-2 alternative. $\square$

**Theorem 87.3 (Full transfer below the transverse critical scale).**

Put $\sigma_1=a\sqrt V$ and $\sigma_2=b\sqrt{2V}$, and define
$$
\begin{aligned}
G_s(x_1,x_2;\lambda)
&=\Phi\!\left(\frac{x_1-\lambda/2}{\sigma_1}\right)
+\Phi\!\left(\frac{x_2+\lambda/2}{\sigma_2}\right)\\
&\quad-
\Phi_2\!\left(
\frac{x_1-\lambda/2}{\sigma_1},
\frac{x_2+\lambda/2}{\sigma_2};
\frac{s}{\sqrt2}
\right).
\end{aligned}
\tag{87.6}
$$
Thus $G_s(x,x;\lambda)=F_s(x;\lambda)$ from §86. For $\varepsilon\in(0,1)$, let $x_s=x_s(\varepsilon;\lambda)$ be its unique crossing
$F_s(x_s;\lambda)=\varepsilon$, and define
$$
H_{s,h,m}(\varepsilon)
=\sup\{R:\pi_{s,h,m}(R)\le\varepsilon\}.
$$

If $h_m=o(m^{-1/4})$, then for every finite $x$,
$$
\begin{aligned}
\pi_{s,h_m,m}(mI+\sqrt m\,x)
&\longrightarrow F_s(x;\lambda),\\
H_{s,h_m,m}(\varepsilon)
&=mI+\sqrt m\,x_s(\varepsilon;\lambda)+o(\sqrt m).
\end{aligned}
\tag{87.7}
$$
The optimization remains over every collective effect. Exact uncut binary ROC equivalence across signs holds simultaneously.

**Proof.** On the fixed compact faithful neighborhood, (87.3) gives
$d(z)=O(z)$ and $r(z)=O(z)$ uniformly. Hence
$$
\sqrt m\,d(h_m^2)\longrightarrow0,
\qquad
\sqrt m\,r(h_m^2)\longrightarrow0.
$$
Choose $g_m\to\infty$ with $g_m=o(\sqrt m)$ and apply (87.4) at
$R=mI+\sqrt m\,x$.

The bounded triangular-array central limit theorem for the base scores gives
$$
\left(
\frac{L_{1,m}-mI}{\sqrt m},
\frac{L_{2,m}^s-mI}{\sqrt m}
\right)
\ \Longrightarrow\
\left(\frac\lambda2+Z_1,-\frac\lambda2+Z_2\right),
$$
where $(Z_1,Z_2)$ is centered Gaussian with standard deviations
$\sigma_1,\sigma_2$ and correlation $s/\sqrt2$. This is the classical base-score limit established in §86. Its covariance is positive definite, so threshold boundaries have zero limiting mass. Both sides of (87.4) converge to $F_s(x;\lambda)$.

Continuity and strict monotonicity of $F_s$ give the exponent expansion by testing thresholds on either side of $x_s$. The binary equivalence follows from Theorem 87.1. For example, $h_m=m^{-3/8}$ eventually lies in the chart, gives noncommuting uncut alternatives at every sufficiently large row, and satisfies (87.7). $\square$

**Theorem 87.4 (Exact certified radius and persistence of strict separation).**

Fix $\eta>0$. At each admissible row, use the masses $u_m,v_m,A_m,B_m$ of $Q_{2,m}^+$ and set
$$
E_m=e^{\eta/\sqrt m},
\qquad
M_m=\max(A_m,B_m),
\qquad
\alpha_m=E_m(u_m+v_m)+M_m.
$$
Define
$$
z_m(\eta)=
\frac{2(E_m-1)u_mv_m}
{\alpha_m+
\sqrt{\alpha_m^2-4E_m(E_m-1)u_mv_m}}.
\tag{87.8}
$$
This is the unique solution in $(0,\min(u_m,v_m))$ of
$r_m(z)=\eta/\sqrt m$. Consequently, within the faithful density domain,
$$
|h_m|\le\sqrt{z_m(\eta)}
\quad\Longleftrightarrow\quad
\sqrt m\,r_m(h_m^2)\le\eta.
\tag{87.9}
$$
The same radius applies to both signs.

Let stars denote the limiting masses at $b$, and put
$$
C=\frac1{\min(A_*,B_*)}+\frac1{u_*}+\frac1{v_*}.
$$
Then
$$
\sqrt{z_m(\eta)}
=\sqrt{\frac{\eta}{C}}\,
m^{-1/4}(1+o(1)).
\tag{87.10}
$$
Every row sequence satisfying (87.9) and lying in the physical chart obeys
$$
x_s-\eta
\le
\liminf_m\frac{H_{s,h_m,m}(\varepsilon)-mI}{\sqrt m}
\le
\limsup_m\frac{H_{s,h_m,m}(\varepsilon)-mI}{\sqrt m}
\le x_s+\eta.
\tag{87.11}
$$

In particular, let
$$
\Delta=x_+(\varepsilon;\lambda)-x_-(\varepsilon;\lambda)>0
$$
be the strict gap of §86. For $0<\eta<\Delta/2$, using the same nonzero $h_m$ under both signs gives
$$
\liminf_m
\frac{H_{+,h_m,m}(\varepsilon)-H_{-,h_m,m}(\varepsilon)}
{\sqrt m}
\ge\Delta-2\eta>0.
\tag{87.12}
$$
Thus the strict compound separation survives for an explicit positive multiple of $m^{-1/4}$ while the uncut binary ROC curves still agree exactly across signs.

**Proof.** The equation $e^{r_m(z)}=E_m$ is
$$
E_m z^2-\alpha_m z+(E_m-1)u_mv_m=0.
$$
Its polynomial is positive at zero and negative at $\min(u_m,v_m)$, so it has a simple root in that interval and a positive discriminant. Formula (87.8) is the smaller root, written in rationalized form.

Moreover,
$$
r_m'(z)=
\frac1{\min(A_m,B_m)+z}
+\frac1{u_m-z}+\frac1{v_m-z}>0.
$$
The function increases from zero to infinity on its domain. This proves uniqueness and (87.9). Its derivative at zero converges to $C$, giving (87.10). Since the radius tends to zero, the original chart restriction holds automatically for all sufficiently large rows.

By $d_m\le r_m$, (87.9) implies
$$
\sqrt m\,d_m(h_m^2)\le\eta,
\qquad
\sqrt m\,r_m(h_m^2)\le\eta.
$$
If $x<x_s-\eta$, the upper bound in (87.4), the base-score CLT and monotonicity give a limiting upper bound at most
$F_s(x+\eta;\lambda)<\varepsilon$. If $x>x_s+\eta$, the lower bound gives a limiting lower bound at least
$F_s(x-\eta;\lambda)>\varepsilon$. Letting these thresholds approach
$x_s-\eta$ and $x_s+\eta$ proves (87.11) without assuming that a perturbed second-order coefficient exists.

Subtracting the upper bound for the minus sign from the lower bound for the plus sign proves (87.12). One may, for example, choose $\eta=\Delta/4$ and $h_m=\sqrt{z_m(\eta)}$. The radius is a certified operational radius; no optimal-radius assertion is needed. $\square$

**Theorem 87.5 (Transfer through one common physical cutoff).**

At each row choose one cutoff position $N_m$ for the reference and every preparation under both signs. Delete the same bond $(N_m,N_m+1)$, and compute ordinary Petz recovery using that cut reference. Assume the uniform cutoff error satisfies
$$
B_m=o(m^{-1/2}).
$$
Let $\rho_{j,N_m}$ and $\tau_{j,N_m}$ denote the actual cut Gibbs nulls and their actual cut Petz returns, with sign and coherence dependence understood. Define $\widehat\pi_{s,h,m}(R)$ by imposing the actual cut alternative costs and minimizing
$$
\max_{j=1,2}
\operatorname{Tr}\bigl((I-T)\rho_{j,N_m}^{\otimes m}\bigr)
$$
over every collective effect. Define $\widehat H_{s,h,m}(\varepsilon)$ from this risk as above.

There are constants $C_0,C_1$, uniform on the compact chart, such that, with
$$
\delta_m=C_0mB_m=o(\sqrt m),
\qquad
e_m=C_1\sqrt m\,B_m=o(1),
$$
one has
$$
\pi_{s,h,m}(R-\delta_m)-e_m
\le
\widehat\pi_{s,h,m}(R)
\le
\pi_{s,h,m}(R+\delta_m)+e_m.
\tag{87.13}
$$
Consequently (87.7), (87.11) and (87.12) hold for the actual common cuts.

For $h_m=m^{-3/8}$, or for nonzero $h_m$ comparable to the radius in (87.10), the actual cut alternatives remain noncommuting with each other, and label 2 remains noncommuting with each actual cut null, at every sufficiently large row.

**Proof.** The inherited uniform cutoff estimates apply to all preparations in the fixed compact chart. Smoothness of the finite-dimensional faithful Fock map gives one-copy norm errors $O(B_m)$.

For each cut null, relative entropy from the common uncut null is $O(B_m^2)$. The linear term vanishes on trace-one perturbations, and faithfulness gives a uniform quadratic remainder. Tensorization and Pinsker therefore bound every null-risk difference by $C_1\sqrt m\,B_m$.

Uniform faithfulness also gives
$$
e^{-C_0B_m}\tau_{j,m}
\le\tau_{j,N_m}
\le e^{C_0B_m}\tau_{j,m}.
$$
Tensoring shifts every alternative cost threshold by at most $\delta_m$. A cut-feasible effect at threshold $R$ is uncut-feasible at $R-\delta_m$; an uncut-feasible effect at $R+\delta_m$ is cut-feasible at $R$. Combining these inclusions with the uniform null-risk comparison proves (87.13).

The risk limit in (87.7) transfers because $\delta_m=o(\sqrt m)$ and $e_m=o(1)$. For fixed $\varepsilon$, use levels $\varepsilon\pm\zeta$ and then let $\zeta\downarrow0$. Continuity of the Gaussian crossings transfers the exponent expansion and the bounds in (87.11), hence also the separation in (87.12). The same sufficiently deep shared logarithmic cutoff supplied by the preceding uniform estimates can be used throughout.

The commutator entries in Theorem 87.1 change by $O(B_m)$ under cutting. In the stated examples $B_m=o(|h_m|)$, so their nonzero leading terms persist. The physical-site hopping expectations have nonzero limits, preserving nonproductness; faithfulness and positive pre-deletion bonds persist as well.

This construction uses actual cut preparations and actual recovery. Exact finite-copy binary ROC equivalence was proved for the uncut experiments. The cut experiments have the operational comparisons above; no exact cut symmetry is asserted. $\square$

**Theorem 87.6 (Critical transverse window bounds).**

Suppose
$$
\sqrt m\,h_m^2\longrightarrow k>0.
$$
Set
$$
D_0=\frac1{\min(A_*,B_*)},
\qquad
C=D_0+\frac1{u_*}+\frac1{v_*}.
$$
For every finite $x$,
$$
\begin{aligned}
G_s(x,x-Ck;\lambda)
&\le
\liminf_m\pi_{s,h_m,m}(mI+\sqrt m\,x)\\
&\le
\limsup_m\pi_{s,h_m,m}(mI+\sqrt m\,x)\\
&\le
G_s(x,x+D_0k;\lambda).
\end{aligned}
\tag{87.14}
$$
The same bounds hold for $\widehat\pi$ under the common-cut hypothesis of Theorem 87.5.

**Proof.** Uniform Taylor expansion of the exact constants gives
$$
\sqrt m\,d_m(h_m^2)\longrightarrow D_0k,
\qquad
\sqrt m\,r_m(h_m^2)\longrightarrow Ck.
$$
Apply (87.4) with $R=mI+\sqrt m\,x$ and
$g_m\to\infty$, $g_m=o(\sqrt m)$. The base-score CLT gives the two Gaussian union probabilities in (87.14). Equation (87.13) transfers them to the actual cuts. $\square$

For $k>0$, the two comparison functions in (87.14) are distinct. These bounds therefore retain a nonzero critical-width interval. They do not evaluate the full critical optimal compound coefficient or supply a joint quantum likelihood law.

**Theorem 87.7 (Strict quantum-versus-readout entropy correction).**

Let $\Pi$ denote pinching in the fixed occupation basis. At fixed $q$, as $z=h^2\downarrow0$,
$$
\begin{aligned}
D(\rho\Vert\Pi\tau_q(h))
&=D(P\Vert Q_q)+z\,t_{\mathrm{diag}}(q)+O(z^2),\\
D(\rho\Vert\tau_q(h))
&=D(P\Vert Q_q)
+z\bigl(t_{\mathrm{diag}}(q)+J(q)\bigr)+O(z^2),
\end{aligned}
\tag{87.15}
$$
uniformly on the compact faithful neighborhood, where
$$
t_{\mathrm{diag}}(q)
=\frac Vu+\frac Vv-\frac{p^2}{A}-\frac{(1-p)^2}{B}
$$
and
$$
\begin{aligned}
J(q)
&=
p^2\frac{(B-A)/A-\log(B/A)}{(B-A)^2}\\
&\quad+
(1-p)^2\frac{(A-B)/B-\log(A/B)}{(A-B)^2}>0.
\end{aligned}
\tag{87.16}
$$
At $A=B$, the continuous value is
$$
J(q)=\frac{p^2+(1-p)^2}{2A^2}.
$$

Let $q_*=(\ell(\theta+b),\ell(-\theta+b))$, and abbreviate
$$
t_{\mathrm{diag}}=t_{\mathrm{diag}}(q_*),
\qquad
t_{\mathrm{quant}}=t_{\mathrm{diag}}+J(q_*).
$$
If $\sqrt m\,h_m^2\to k>0$, then, under either sign,
$$
\begin{aligned}
\sqrt m\left[D(\rho\Vert\tau_{2,m}^s(h_m))-I\right]
&\longrightarrow-\frac\lambda2+k\,t_{\mathrm{quant}},\\
\sqrt m\left[D(\rho\Vert\Pi\tau_{2,m}^s(h_m))-I\right]
&\longrightarrow-\frac\lambda2+k\,t_{\mathrm{diag}}.
\end{aligned}
\tag{87.17}
$$
Thus their $m$-copy relative-entropy centers differ by
$$
m\left[
D(\rho\Vert\tau_{2,m}^s(h_m))
-D(\rho\Vert\Pi\tau_{2,m}^s(h_m))
\right]
=kJ(q_*)\sqrt m+o(\sqrt m),
\qquad J(q_*)>0.
\tag{87.18}
$$
These limits also hold for the actual common cuts, using the actual cut null and return for the quantum divergence and their pinched states for the readout divergence.

**Proof.** The scalar vacuum and double-occupation blocks contribute $zV/u$ and $zV/v$ to either relative entropy. Pinching leaves middle diagonal entries $A+z,B+z$, whose contributions are
$-zp^2/A$ and $-z(1-p)^2/B$. This proves the first expansion.

For the quantum middle block, the second-order diagonal coefficients of its logarithm arising from the off-diagonal entries $h$ are
$$
c_A=\frac{\log(B/A)-(B-A)/A}{(B-A)^2},
\qquad
c_B=\frac{\log(A/B)-(A-B)/B}{(A-B)^2}.
$$
They follow by expanding the inverse in
$$
\log M=\int_0^\infty
\left(\frac1{1+t}I-(M+tI)^{-1}\right)\,dt
$$
through order $h^2$. The additional relative-entropy coefficient is
$-p^2c_A-(1-p)^2c_B=J(q)$. Equivalently,
$$
J(q)=\int_0^\infty
\left[
\frac{p^2}{(A+t)^2(B+t)}
+\frac{(1-p)^2}{(B+t)^2(A+t)}
\right]\,dt>0.
\tag{87.19}
$$
This integral also gives the continuous value at $A=B$.

Conjugation by the diagonal unitary that changes the sign of one middle-block basis vector sends $h$ to $-h$ and preserves $\rho$. Both relative entropies are therefore even analytic functions of $h$. Uniform faithfulness makes the remainders $O(h^4)=O(z^2)$ uniformly on the compact neighborhood, proving (87.15).

Apply these expansions at $q_m^s$. Their coefficients are the same under the two signs, since $u,v$ interchange and $A,B$ remain fixed. Since
$$
D(P\Vert Q_{2,m}^s)=I-\frac{\lambda}{2\sqrt m},
$$
the scaling hypothesis gives (87.17) and (87.18).

Under the common cuts, smoothness of relative entropy on uniformly faithful states changes each one-copy divergence by $O(B_m)$. Pinching preserves the corresponding norm bound. Hence the normalized centers change by
$O(\sqrt m\,B_m)=o(1)$, proving the cut versions. $\square$

At $b=0$, one has $u=v=V$, $A=p^2$, $B=(1-p)^2$, and
$$
t_{\mathrm{diag}}=0,
\qquad
t_{\mathrm{quant}}=J
=\frac{\log(p^2/(1-p)^2)}{p^2-(1-p)^2}
=\frac{2\theta}{2p-1}>0.
\tag{87.20}
$$
By continuity, $t_{\mathrm{quant}}>0$ for sufficiently small positive tied tilts. Label 1 has relative entropy
$I+\lambda/(2\sqrt m)$, so at the level of the $m^{-1/2}$ relative-entropy expansions the quantum columns tie at
$$
\lambda=k\,t_{\mathrm{quant}}.
$$
The corresponding readout tie is at $\lambda=k\,t_{\mathrm{diag}}$. The positive difference in (87.18) shows that the measured entropy center cannot replace the quantum center at the critical scale. These entropy ties do not identify the finite-$\varepsilon$ compound testing switch; the critical compound risk remains bounded by (87.14).

### 87.8. Source, replay and outstanding scope

The additional derivations come from the supplied 10 December 2026 research proof. The physical realization and half-line cutoff control use the existing chart and estimates; this section does not reconstruct those inputs.

The accompanying [exact rational replay](../jacobi-noncommuting-radius-87/replay.py) checks the Fock density and positivity identities, the direct and inverse-diagonal maxima, sign-unitary binary equivalence, nonzero commutators, selected two-copy inequalities on rational non-diagonal effects, and a 90-step rational enclosure of the algebraic radius root. Its sample tilts do not certify the physical inverse-chart neighborhood or the entropy tie. The universal all-effects statement follows from Theorem 87.2, and the asymptotic statements follow from the proofs above.

The resulting robustness statement concerns the operational scale $\sqrt m\,h_m^2$. It does not claim trace-norm convergence of entire alternative tensor powers, whose usual sufficient smallness condition $\sqrt m\,|h_m|\to0$ is stronger. Nor does it identify the largest possible robustness radius, evaluate the unrestricted critical transverse compound law, or transfer the §86 coefficient to larger or fixed coherence. No formal or official verification is asserted.

## 追加锚（本行以下为增补区）

## 88. A narrower critical window for the compound test

**Theorem 88.1 (strictly narrower two-sided critical window for the physical KMS-Jacobi compound test).**

Keep the connected positive-hopping Jacobi half-line, the reference $H_0$, $eta=1$, erased site $1$, observation on sites $1$--$2$, the ordinary Petz map, and the six-coordinate faithful inverse chart of §§86--87. Let $p<1/2$, $V=p(1-p)$, $	heta=\log(p/(1-p))$, and $\ell(y)=(1+e^{-y})^{-1}$. Choose $a,b>0$ with $I_1(a)=I_2(b)=I>0$, and choose $a_m,b_m$ so that

$$
I_1(a_m)=I+\frac{\lambda}{2\sqrt m},\qquad I_2(b_m)=I-\frac{\lambda}{2\sqrt m}.
$$

For $s\in\{+1,-1\}$ use the actual returned symbols

$$
L_{1,m}=\operatorname{diag}(\ell(\theta+a_m),1-p),\qquad
L_{2,m}^{s}(h)=\begin{pmatrix}\ell(\theta+s b_m)&h\\ h&\ell(-\theta+s b_m)\end{pmatrix}.
$$

Let $\pi_m(R)$ be the minimum null rejection probability over effects $0\le T\le I$ with $\operatorname{Tr}(T\tau_j^{\otimes m})\le e^{-R}$ for both labelled alternatives. The common null symbol is $K=\operatorname{diag}(p,1-p)$. Suppose $\sqrt m\,h_m^2\to k>0$. Put

$$
G_s(x_1,x_2;\lambda)=\Phi\!\left(\frac{x_1-\lambda/2}{\sigma_1}\right)+\Phi\!\left(\frac{x_2+\lambda/2}{\sigma_2}\right)-\Phi_2\!\left(\frac{x_1-\lambda/2}{\sigma_1},\frac{x_2+\lambda/2}{\sigma_2};\frac{s}{\sqrt2}\right),
$$

where $\sigma_1=a\sqrt V$ and $\sigma_2=b\sqrt{2V}$. For the limiting sign pair, let $u,v$ denote the plus-sign entries and set

$$
r=e^b>1,\qquad Z=e^I=1+V(r+r^{-1}-2),
$$

$$
u=\frac{V}{rZ},\quad v=\frac{Vr}{Z},\quad A=\frac{p^2}{Z},\quad B=\frac{(1-p)^2}{Z},
$$

and

$$
t=Z(r+r^{-1}-2)=\frac{Z(Z-1)}V>0,\qquad \gamma=t+\frac{p^2+(1-p)^2}{uv}.
$$

Then, for every finite $x$ and $k>0$,

$$
G_s(x,x-k\gamma;\lambda)\le \liminf_{m\to\infty}\pi_m(mI+\sqrt m\,x)\le \limsup_{m\to\infty}\pi_m(mI+\sqrt m\,x)\le G_s(x,x-kt;\lambda).
$$

If $D_0=1/\min(A,B)$ and $C=D_0+1/u+1/v$ is the former bound from (87.14), then $\gamma<C$ and $t>0$. Thus both endpoints are strictly improved. Moreover, among all effects diagonal in the fixed occupation-word basis, the exact second-order coefficient is $t$; the unrestricted quantum coefficient remains open.

*Proof.* In Fock order $(00,10,01,11)$ the null law is

$$
P=(V,p^2,(1-p)^2,V),
$$

and the actual label-$2$ return density at the finite row has the form

$$
\tau_2=(u-z)\oplus\begin{pmatrix}A+z&h\\ h&B+z\end{pmatrix}\oplus(v-z),\qquad z=h^2,
$$

Here $u,v,A,B$ denote the row-specific entries, obtained from the actual diagonal symbols with $b_m$ in place of $b$. The negative sign interchanges $u,v$ and leaves $A,B$ unchanged. In particular $AB=uv$ and $0\le z<\min(u,v)$. Powers on density matrices and probability laws in the testing proof denote tensor products. Its diagonal law and inverse-diagonal score vector are

$$
D_z=(u-z,A+z,B+z,v-z),
$$

$$
E_z=\left(u-z,\frac{(u-z)(v-z)}{B+z},\frac{(u-z)(v-z)}{A+z},v-z\right).
$$

The vector $E_z$ is a positive subprobability vector used with its original mass. Indeed $E_z\le D_z$, with differences $z/(B+z)$ and $z/(A+z)$ in the two middle coordinates. For a word of length $m$, let

$$
L_1=\sum\log(P/Q_1),\qquad S_D=\sum\log(P/D_z),\qquad S_E=\sum\log(P/E_z).
$$

The exact identity

$$
S_E-S_D=N_{\rm one}\log\!\left(1+\frac{z}{(u-z)(v-z)}\right)
$$

shows that the correction comes from the one-particle-sector count. Under $P$, divided by $\sqrt m$, it converges in probability to $k(p^2+(1-p)^2)/(uv)$.

For every real $R$ and $g>0$, the optimal risk satisfies

$$
P^m\{L_1\le R-g\ \text{or}\ S_E\le R-g\}-2e^{-g/2}\le \pi_m(R)\le P^m\{L_1<R\ \text{or}\ S_D<R\}.
$$

For the upper bound, measure both occupations on every copy and accept exactly when $L_1\ge R$ and $S_D\ge R$. Change of measure gives both actual alternative costs at most $e^{-R}$. For the lower bound, let $B_j$ be the diagonal projections of the two events on the left and $Y_j=B_j\rho^mB_j$. For every effect $T$, Hilbert--Schmidt Cauchy--Schwarz gives

$$
(\operatorname{Tr}TY_j)^2\le e^{-R}\operatorname{Tr}\bigl(Y_j(\tau_j^m)^{-1}Y_j\bigr).
$$

For $j=2$ the last trace is exactly $\sum_{w\in B_2}P^m(w)^2/E_z^m(w)\le e^{R-g}$. For $j=1$ replace $E_z$ by $Q_1$. Since $\rho$ and the $B_j$ are diagonal, the null mass on the union is bounded by $Y_1+Y_2$, proving the converse for every collective effect.

At $z=0$, differentiation gives

$$
t(q)=\left.\frac d{dz}E_P\log(P/D_z)\right|_{0}=\frac Vu+\frac Vv-\frac{p^2}A-\frac{(1-p)^2}B,
$$

and

$$
\gamma(q)=\left.\frac d{dz}E_P\log(P/E_z)\right|_{0}=t(q)+\frac{p^2+(1-p)^2}{uv}.
$$

The identity uses $AB=uv$ and $u+A+B+v=1$. Uniformly on the faithful compact chart, the score means have $O(z^2)$ remainders. Hence

$$
\sqrt m\bigl(E_P\log(P/D_z)-I\bigr)\to-\lambda/2+kt,
$$

$$
\sqrt m\bigl(E_P\log(P/E_z)-I\bigr)\to-\lambda/2+k\gamma.
$$

The bounded triangular-array CLT gives the displayed $G_s$ with correlation $s/\sqrt2$. Taking $R=mI+\sqrt m\,x$ and $g\to\infty$, $g=o(\sqrt m)$ proves the window. The four derivatives of $\log(Q/E_z)$ are $1/u$, $1/B+1/u+1/v$, $1/A+1/u+1/v$, and $1/v$; each is at most $C$, with one strict, so $\gamma<C$. Also $t>0$ for the sign pair, while $-D_0<t$ follows from averaging a strict bound. Since $G_s$ is strictly increasing in each finite threshold, both endpoint improvements are strict.

For the exact diagonal optimum, every diagonal collective effect is precisely a classical effect for $(P^m,Q_1^m,D_z^m)$. Its intersection test and converse use $S_D$, and the same CLT yields

$$
\pi_m^{\rm diag}(mI+\sqrt m\,x)\to G_s(x,x-kt;\lambda).
$$

If $x_s(\varepsilon;\lambda)$ is the unique solution of $G_s(x,x;\lambda)=\varepsilon$, define

$$
X_s(c)=\frac{kc}{2}+x_s(\varepsilon;\lambda-kc).
$$

Then $X_s$ is strictly increasing with derivative in $(0,k)$, and the critical crossing obeys

$$
X_s(t)\le\liminf\frac{H_m(\varepsilon)-mI}{\sqrt m}\le\limsup\frac{H_m(\varepsilon)-mI}{\sqrt m}\le X_s(\gamma).
$$

The width is at most $k(\gamma-t)$. A sufficient sign-separation condition is $X_+(t)>X_-(\gamma)$; the simpler condition $k\gamma<\Delta(\varepsilon;\lambda)$, where $\Delta=x_+-x_->0$, improves the former $2Ck<\Delta$.

The genuine quantum entropy correction is

$$
t_{\rm quant}=t+J,\qquad J=\int_0^\infty\left[\frac{p^2}{(A+y)^2(B+y)}+\frac{(1-p)^2}{(B+y)^2(A+y)}\right]dy,
$$

with $0<J<(p^2+(1-p)^2)/(uv)$, hence $t<t_{\rm quant}<\gamma$. Substituting $t_{\rm quant}$ into a diagonal Gaussian law would contradict the exact diagonal limit, so this is an obstruction for that readout only, not for arbitrary quantum tests.

Finally, apply the same physical inverse chart and one common cutoff $N_m$ to both preparations, both signs, and the reference. Delete the bond $(N_m,N_m+1)$ and use the cut reference in the ordinary Petz map. With $B_m=o(m^{-1/2})$, the inherited cutoff comparison gives

$$
\pi_m(R-\delta_m)-e_m\le\widehat\pi_m(R)\le\pi_m(R+\delta_m)+e_m,
$$

where $\delta_m=o(\sqrt m)$ and $e_m=o(1)$. Therefore the same bounds and diagonal limit hold for the actual cut Gibbs nulls and alternatives. Since $|h_m|\asymp m^{-1/4}$, the commutators remain nonzero after cutting. The common physical cutoff is thus preserved throughout.

## 追加锚（本行以下为增补区）

## 89. The exact critical law for the physical sign pair

Keep the physical preparations of §§87–88. The connected positive-hopping Jacobi half-line, reference $H_0$, inverse temperature one, erased site $1$, observation on sites $1$–$2$, fixed orbitals and ordinary Petz map stay fixed. Write $\mathcal F(W)=(K_W,L_W)$ for their six-coordinate inverse chart. Choose the tied positive tilts $a,b$ sufficiently small inside a compact faithful chart, with

$$
\alpha=p^2,\quad \beta=(1-p)^2,\quad V=p(1-p),\quad
\xi=\log(\beta/\alpha)>0,\quad 0<a<\xi,
\qquad I_1(a)=I_2(b)=I>0.
$$

For fixed finite $\lambda$, use the same moving tilts $I_1(a_m)=I+\lambda/(2\sqrt m)$ and $I_2(b_m)=I-\lambda/(2\sqrt m)$. For both signs use the same real $h_m$, and put $z_m=h_m^2$. The actual preparations are

$$
W_{1,m}=\mathcal F^{-1}(K,L_{1,m}),\qquad
W_{2,m}^s=\mathcal F^{-1}(K,L_{2,m}^s(h_m)),\qquad s=\pm1,
$$

with the symbols in Theorem 87.1. Thus their common uncut Gibbs null is $\rho=\operatorname{diag}(V,\alpha,\beta,V)$. Their actual ordinary Petz returns in Fock order $(00,10,01,11)$ are exactly

$$
\begin{aligned}
\tau_{1,m}&=\operatorname{diag}(u_1,A_1,B_1,v_1),\\
(u_1,A_1,B_1,v_1)&=(p(1-q),pq,(1-p)(1-q),(1-p)q),
\qquad q=\ell(\theta+a_m),\\
\tau_{2,m}^s(h_m)&=(u-z_m)\oplus M_{z_m}\oplus(v-z_m),\\
M_z&=\begin{pmatrix}A+z&h_m\\h_m&B+z\end{pmatrix},\qquad
Z_m=e^{I_2(b_m)},\\
u&=V e^{-s b_m}/Z_m,\quad v=V e^{s b_m}/Z_m,\quad
A=\alpha/Z_m,\quad B=\beta/Z_m.
\end{aligned}
\tag{89.1}
$$

Here $u,v,A,B$ are row dependent, $AB=uv$, and $0\le z_m<\min(u,v)$ eventually. The inverse chart imposes its original neighborhood restriction as well. All one-copy states have a uniform positive spectral floor. In formulas involving $M_z$, $z=z_m=h_m^2$.

**Theorem 89.1 (Unrestricted critical compound law with the same physical cutoff).**

Suppose $\sqrt m\,z_m\to k$ for a fixed $0\le k<\infty$. Let $\pi_{s,m}(R)$ minimize $\operatorname{Tr}((I-T)\rho^{\otimes m})$ over every collective effect $0\le T\le I$, subject to the two separate constraints

$$
\operatorname{Tr}(T\tau_{1,m}^{\otimes m})\le e^{-R},\qquad
\operatorname{Tr}(T(\tau_{2,m}^s(h_m))^{\otimes m})\le e^{-R}.
$$

Set $Z=e^I$, $\delta=\beta-\alpha$, and use $G_s$ and $\sigma_1,\sigma_2$ from (87.6). Then

$$
\begin{aligned}
t&=\frac{Z(Z-1)}V,\qquad
J=\frac{Z^2\log(\beta/\alpha)}{\beta-\alpha}>0,\\
c&=t+J=t_{\rm quant},\qquad
\gamma=t+\frac{(\alpha+\beta)Z^2}{\alpha\beta},\qquad
t<c<\gamma,\\
\pi_{s,m}(mI+\sqrt m\,x)&\longrightarrow
G_s(x,x-kc;\lambda)
\end{aligned}
\tag{89.2}
$$

for every finite $x$. For $0<\varepsilon<1$, define $H_{s,m}(\varepsilon)=\sup\{R:\pi_{s,m}(R)\le\varepsilon\}$ and let $x_s(\varepsilon;d)$ be the unique solution of $G_s(y,y;d)=\varepsilon$. Then

$$
H_{s,m}(\varepsilon)=mI+\sqrt m\,X_s(c)+o(\sqrt m),\qquad
X_s(c)=\frac{kc}{2}+x_s(\varepsilon;\lambda-kc).
\tag{89.3}
$$

Choose one $N_m$ for the reference, both preparations and both signs. Delete exactly the bond $(N_m,N_m+1)$ and compute ordinary Petz recovery with the cut reference, as in Theorem 87.5. If its uniform error satisfies $B_m=o(m^{-1/2})$, (89.2) and (89.3) hold for $\widehat\pi_{s,m}$ and $\widehat H_{s,m}$, where the objective is the worst rejection over both actual cut Gibbs nulls and the constraints use both actual cut returns.

*Proof.* Use the common sector and spin decomposition of §§18–20 of the preceding volume. On each copy retain the vacuum, double-occupation and one-particle sectors. Group patterns with counts $n_0,n_2,n$, where $n_0+n_2+n=m$. On the $n$ one-particle slots take spin $j=n/2,n/2-1,\ldots$. A common reducing block $C=(n_0,n_2,n,j)$ has spin dimension $2j+1$ and multiplicity

$$
D_C=\frac{m!}{n_0!n_2!n!}
\left[\binom n{n/2-j}-\binom n{n/2-j-1}\right].
\tag{89.4}
$$

A binomial coefficient outside its range is zero. Grouping patterns identifies equivalent blocks and retains every multiplicity. The full sum has dimension $4^m$. Each state acts as the identity on its multiplicity space. A positive middle matrix $M$ acts on the spin space as $(\det M)^{n/2-j}\operatorname{Sym}^{2j}M$. These projections commute with all three state powers, so compression of an arbitrary effect to these blocks preserves every risk and cost. This is the same Schur decomposition cited there from [Keyl and Werner, arXiv:quant-ph/0102027v1](https://arxiv.org/abs/quant-ph/0102027v1).

Write $|j,-j+l\rangle$, $0\le l\le2j$, for the old magnetic basis with high-$B$ direction at $l=0$. Define the top eigenvalues per multiplicity

$$
\begin{aligned}
r_C&=V^{n_0+n_2}(\alpha\beta)^{n/2-j}\beta^{2j},\\
s_{1,C}&=u_1^{n_0}v_1^{n_2}(A_1B_1)^{n/2-j}B_1^{2j},\qquad
\eta_1=\xi-a_m>0.
\end{aligned}
$$

The null and label-1 eigenvalues are $r_Ce^{-\xi l}$ and $s_{1,C}e^{-\eta_1l}$. Let $\Delta=B-A>0$ and

$$
\begin{aligned}
\mu_\pm&=\frac{A+B+2z\pm\sqrt{\Delta^2+4z}}2,\qquad
\eta_2=\log(\mu_+/\mu_-),\\
\cos\phi&=\frac\Delta{\sqrt{\Delta^2+4z}},\qquad
\sin\phi=\frac{2h_m}{\sqrt{\Delta^2+4z}},\\
s_{2,C}&=(u-z)^{n_0}(v-z)^{n_2}
[(u-z)(v-z)]^{n/2-j}\mu_+^{2j}.
\end{aligned}
\tag{89.5}
$$

In the rotated magnetic basis, the label-2 eigenvalues are $s_{2,C}e^{-\eta_2 r}$ for $r=0,\ldots,2j$. The ratios $e^{-\xi},e^{-\eta_1},e^{-\eta_2}$ stay uniformly below one, and $\eta_1,\eta_2$ are uniformly bounded above. Put

$$
\kappa_1(C)=0,\quad \kappa_2(C)=j(1-\cos\phi),\qquad
Y_1(C)=\log(r_C/s_{1,C}),\quad
Y_2(C)=\log(r_C/s_{2,C})+\eta_2\kappa_2(C).
\tag{89.6}
$$

Under the null, the block mass is $p_C=D_Cr_CW_j(\xi)$, where $W_j(\xi)=\sum_{l=0}^{2j}e^{-\xi l}$. Conditional on $C$, the old excitation has law $e^{-\xi l}/W_j(\xi)$. With $q_0=e^{-\xi}<1$,

$$
\mathbb E(l\mid C)\le\frac{q_0}{(1-q_0)^2},\qquad
\mathbb E(l^2\mid C)\le\frac{q_0(1+q_0)}{(1-q_0)^3},\qquad
\Pr(l\ge L\mid C)\le\frac{q_0^L}{1-q_0}.
\tag{89.7}
$$

These bounds include $j=0$ and are uniform over every block and row. In a fixed old vector, rotation of $J_z$ gives

$$
\begin{aligned}
\mathbb E(r\mid C,l)&=\kappa_2(C)+l\cos\phi,\\
\operatorname{Var}(r\mid C,l)&=\frac{\sin^2\phi}{2}
[j(j+1)-(-j+l)^2].
\end{aligned}
\tag{89.8}
$$

Indeed $\langle J_x\rangle=0$ and $\langle J_x^2\rangle=[j(j+1)-(-j+l)^2]/2$ in that vector. The second moment about $\kappa_2$ includes $l^2\cos^2\phi$ and a term bounded by $\sin^2\phi\,j(1+2l)/2$. Average these terms using (89.7). Since $j\le m/2$ and $\sin^2\phi=O(z_m)$, the normalized null block $\rho_C$ satisfies

$$
\operatorname{Tr}(\rho_C l^2)\le C_0,\qquad
\operatorname{Tr}(\rho_C(K_2-\kappa_2)^2)\le C_0(1+mz_m).
\tag{89.9}
$$

Here $K_2$ is the rotated excitation operator. The constant is independent of $C,m,s$. This is an average over the geometric $l$ law. At fixed $l$, (89.8) retains its $l$ dependence.

Take $g_m=m^{3/8}$. Since $mz_m=O(\sqrt m)$, Chebyshev and (89.9) bound each conditional spectral probability $\Pr(|\eta_i(K_i-\kappa_i)|>g_m/2\mid C)$ by $O(m^{-1/4})$, uniformly in $C$, with $K_1=l$. Summing with the actual masses $p_C$ preserves the bound.

For the converse, let $B_i$ be the central projection onto $Y_i(C)\le R-g_m$. Within these blocks let $P_i$ project onto actual alternative-$i$ eigenvalues at least $r_Ce^{-R+g_m/2}$. The omitted null mass in $B_i-P_i$ is $o(1)$ by the uniform bound just proved. Set $\omega_i=B_i\rho^{\otimes m}B_i$. The gentle measurement inequality gives

$$
\|\omega_i-P_i\omega_iP_i\|_1
\le2\sqrt{\operatorname{Tr}((B_i-P_i)\omega_i)}=o(1).
$$

On each such block, $P_i\omega_iP_i\le r_CP_i$, while the alternative dominates $r_Ce^{-R+g_m/2}P_i$. Therefore, for every feasible effect,

$$
\operatorname{Tr}(T\omega_i)
\le e^{R-g_m/2}\operatorname{Tr}(T\tau_{i,m}^{\otimes m})+o(1)
\le e^{-g_m/2}+o(1).
$$

For $i=2$ the sign and $h_m$ are understood. The central union satisfies $(B_1\vee B_2)\rho^{\otimes m}\le\omega_1+\omega_2$. Acceptance outside it is at most its null mass. Hence

$$
\pi_{s,m}(R)\ge
\Pr_\rho\{Y_1(C)\le R-g_m\ \text{or}\ Y_2(C)\le R-g_m\}-o(1).
\tag{89.10}
$$

The compression and operator inequalities apply to every collective effect. They do not require $P_2$ to commute with the null.

For a direct test, retain blocks with $Y_1(C)\ge R+g_m$. In each retained block accept the actual label-2 spectral subspace with eigenvalue at most $r_Ce^{-R-g_m}$. Take zero on other blocks. This defines one projection $T$. Every label-1 eigenvalue in a retained block is at most $s_{1,C}\le r_Ce^{-R-g_m}$, since $\eta_1>0$. Label 2 has the same bound on the accepted subspace by construction. Since $2j+1\le m+1$ and $\sum_CD_Cr_C\le\sum_Cp_C=1$, both separate costs satisfy

$$
\operatorname{Tr}(T\tau_{i,m}^{\otimes m})
\le e^{-R-g_m}\sum_CD_Cr_C(2j+1)
\le(m+1)e^{-R-g_m}\le e^{-R}
\tag{89.11}
$$

for all sufficiently large $m$. On a retained block with $Y_2(C)\ge R+2g_m$, rejection requires $\eta_2(K_2-\kappa_2)<-g_m$. Equation (89.9) bounds its conditional null probability uniformly by $o(1)$. Thus

$$
\pi_{s,m}(R)\le
\Pr_\rho\{Y_1(C)<R+g_m\ \text{or}\ Y_2(C)<R+2g_m\}+o(1).
\tag{89.12}
$$

To identify the joint center law, couple $C$ with the old excitation $l$. The counts

$$
N_{00}=n_0,\quad N_{11}=n_2,\quad
N_{10}=n/2-j+l,\quad N_{01}=n/2+j-l
$$

have exactly the multinomial law of $m$ independent draws from $P=(V,\alpha,\beta,V)$. One can verify this by summing the multiplicities in (89.4) at each fixed magnetic weight. Define the one-copy classical scores in this fixed null basis by

$$
f_{i,m}(w)=\log P(w)-\langle w|\log\tau_{i,m}|w\rangle,
\qquad \mathbb E_P f_{i,m}=D(\rho\Vert\tau_{i,m}).
$$

The count sums $S_i=\sum_wN_wf_{i,m}(w)$ satisfy the exact identities

$$
S_1=Y_1-a_ml,\qquad
S_2=Y_2+(\eta_2\cos\phi-\xi)l.
\tag{89.13}
$$

For the second identity, the old-basis diagonal expectation of the block log alternative is $\log s_{2,C}-\eta_2[\kappa_2+l\cos\phi]$, whereas the log null is $\log r_C-\xi l$. The diagonal of the additive tensor log alternative depends only on these same occupation counts. Thus (89.13) concerns two classical scores on one common null probability space. It asserts no joint spectral measurement of noncommuting log likelihood operators.

Uniform faithfulness bounds the one-copy scores and their third moments. To compute the covariance explicitly, set $h=0$ at a fixed row. In order $(00,10,01,11)$ the centered score vectors are exactly

$$
\begin{aligned}
f_{1,m}-\mathbb E_P f_{1,m}
&=a_m(p,-(1-p),p,-(1-p)),\\
f_{2,m}^s-\mathbb E_P f_{2,m}^s
&=s b_m(1,0,0,-1),\qquad s\in\{+1,-1\}.
\end{aligned}
$$

Indeed the uncentered second vector is $(\log Z_m+s b_m,\log Z_m,\log Z_m,\log Z_m-s b_m)$. The sign changes $u,v$ in (89.1), while the middle block and $h_m$ are the same under both signs. The covariance is therefore

$$
V(a_mp)(s b_m)+V[-a_m(1-p)](-s b_m)=s a_mb_mV.
$$

The first variance is $a_m^2V$, since the first score depends on a Bernoulli$(p)$ occupation, and the second is $2b_m^2V$. Continuity of the one-copy matrix logarithm as $h_m\to0$ gives the limiting covariance

$$
\Sigma_s=V\begin{pmatrix}a^2&s ab\\s ab&2b^2\end{pmatrix}.
\tag{89.14}
$$

In particular $\Sigma_{11}=a^2V>0$, $\Sigma_{22}=2b^2V>0$, and $\det\Sigma_s=a^2b^2V^2>0$. The bounded triangular-array CLT applies jointly. Equation (89.7) makes both corrections in (89.13) $O_{\Pr}(1)$.

The uniform entropy expansion (87.15) gives

$$
D(\rho\Vert\tau_{1,m})=I+\frac\lambda{2\sqrt m},\qquad
D(\rho\Vert\tau_{2,m}^s(h_m))
=I-\frac\lambda{2\sqrt m}+z_m c_m+O(z_m^2),\quad c_m\to c.
$$

At the limiting row, $A=\alpha/Z$, $B=\beta/Z$, and $\Delta=\delta/Z$. In (87.16) the two terms involving $\Delta/A$ and $-\Delta/B$ cancel after weighting by $\alpha,\beta$. The remaining term is $\delta\xi/\Delta^2=Z^2\xi/\delta=J$. The diagonal contribution is $t=Z(Z-1)/V$ by §88. This proves the constant in (89.2). Its strict upper bound follows also from $\log(\beta/\alpha)<\delta/\alpha$, which implies $\alpha\beta\xi<(\alpha+\beta)\delta$. Consequently $0<J<(\alpha+\beta)Z^2/(\alpha\beta)$.

Because $mz_m^2=O(1)=o(\sqrt m)$, the joint limit is

$$
\left(\frac{Y_1-mI}{\sqrt m},\frac{Y_2-mI}{\sqrt m}\right)
\Longrightarrow
\left(Z_1+\frac\lambda2,Z_2-\frac\lambda2+kc\right),
\qquad (Z_1,Z_2)\sim N(0,\Sigma_s).
\tag{89.15}
$$

Both boundary lines have zero Gaussian mass by the positive marginal variances. Apply (89.15) to (89.10) and (89.12), using $g_m=o(\sqrt m)$, to obtain (89.2). The identity

$$
G_s(x,x-kc;\lambda)
=G_s(x-kc/2,x-kc/2;\lambda-kc)
$$

and strict continuous crossings give (89.3).

For the actual common cuts, Theorem 87.5 supplies uniform $\delta_m=C_0mB_m=o(\sqrt m)$ and $e_m=C_1\sqrt m B_m=o(1)$ with

$$
\pi_{s,m}(R-\delta_m)-e_m
\le\widehat\pi_{s,m}(R)
\le\pi_{s,m}(R+\delta_m)+e_m.
\tag{89.16}
$$

In particular the direct projection above at $R+\delta_m$ satisfies both actual cut costs at threshold $R$. Its rejection for each of the two actual cut nulls differs from the uncut rejection by at most $e_m$. Conversely, every cut-feasible effect gives the lower comparison, regardless of its relation to the uncut blocks. Equation (89.16) transfers the risk limit, and levels $\varepsilon\pm\eta$ followed by $\eta\downarrow0$ transfer the exponent. This uses the original cutoff and actual cut recovery throughout. $\square$

**Corollary 89.2 (Strict readout gap, quantum shift and both sign crossings).**

For each fixed finite $k>0$ and finite $x$, the evaluated risk lies strictly inside §88's window:

$$
G_s(x,x-k\gamma;\lambda)
<G_s(x,x-kc;\lambda)
<G_s(x,x-kt;\lambda).
\tag{89.17}
$$

Let $\pi^{\rm diag}_{s,m}$ optimize over all effects diagonal in the fixed occupation-word basis, including randomized collective rules. Then

$$
\lim_m\bigl[\pi^{\rm diag}_{s,m}(mI+\sqrt m\,x)
-\pi_{s,m}(mI+\sqrt m\,x)\bigr]
=G_s(x,x-kt;\lambda)-G_s(x,x-kc;\lambda)>0.
\tag{89.18}
$$

Thus a single sequence of physical collective tests achieves a strict limiting improvement over the best rule in that entire readout class. At every $0<\varepsilon<1$, the quantum and diagonal exponents have the strict relation

$$
X_s(t)<X_s(c)<X_s(\gamma),\qquad
\lim_m\frac{H_{+,m}(\varepsilon)-H_{-,m}(\varepsilon)}{\sqrt m}
=x_+(\varepsilon;\lambda-kc)-x_-(\varepsilon;\lambda-kc)>0.
\tag{89.19}
$$

These risk gaps and exponent statements also hold for the same common cuts, optimizing the worst rejection over both actual cut nulls.

For each admissible row and each label separately, the two uncut binary experiments have exactly identical optimal ROC curves across signs at every tensor power and every null-error level. If only one labelled alternative constraint is retained, the two binary second-order coefficients are

$$
B_1=\frac\lambda2+\sigma_1\Phi^{-1}(\varepsilon),\qquad
B_2=-\frac\lambda2+kc+\sigma_2\Phi^{-1}(\varepsilon).
\tag{89.20}
$$

Their ordering switches, identically for both signs, at

$$
\lambda=kc+(\sigma_2-\sigma_1)\Phi^{-1}(\varepsilon).
\tag{89.21}
$$

For either sign the compound crossing $X_s(c)$ lies strictly below both $B_1$ and $B_2$. The quantum shift relative to the diagonal readout shifts the binary switch by $kJ$ and shifts the compound law through the same $c=t+J$.

*Proof.* The Gaussian union function has strictly positive coordinate derivatives at finite thresholds, because $|s/\sqrt2|<1$. Equations (89.2), $t<c<\gamma$ and the exact diagonal limit in §88 give (89.17) and (89.18). Applying the same cutoff comparisons to the diagonal class transfers its limit as well. For any sequence of diagonal feasible effects, its rejection is at least the diagonal optimum. The direct projections in (89.11) attain the quantum limit by (89.10)–(89.15), which proves the achievability assertion.

For a variable coefficient $d$, the crossing solves $G_s(X_s(d),X_s(d)-kd;\lambda)=\varepsilon$. Implicit differentiation gives

$$
\frac{dX_s(d)}{dd}
=k\frac{\partial_2G_s}{\partial_1G_s+\partial_2G_s}\in(0,k).
$$

This proves the first comparison in (89.19). The derivative of $\Phi_2(u,v;\rho)$ in $\rho$ is its strictly positive bivariate density. Therefore $G_+(y,y;d)<G_-(y,y;d)$ for finite $y,d$, so their level crossings satisfy $x_+(\varepsilon;d)>x_-(\varepsilon;d)$. Take $d=\lambda-kc$ to obtain the sign gap for every fixed finite $k$, without a small-$k$ restriction.

For binary ROC equivalence, the same unitary as in Theorem 87.1 exchanges $00$ and $11$ and fixes the middle states. It preserves $\rho$ and conjugates $\tau_{2,m}^+(h_m)$ to $\tau_{2,m}^-(h_m)$. Its tensor powers preserve the entire binary risk set. Label 1 is identical under the signs. This statement concerns each labelled binary test separately, with arbitrary effects. The unitary need not preserve label 1 simultaneously, so it does not equate the compound experiments. No exact finite-cut ROC symmetry is asserted.

Keeping just one coordinate in (89.10)–(89.15) gives the binary converse. For label 2 alone use the same spectral test in every block. For label 1 alone use the usual diagonal likelihood threshold. These direct tests give (89.20), and equality gives (89.21). At either marginal crossing, the other Gaussian coordinate contributes a positive open rectangle to the union rejection probability. Its compound crossing is therefore strictly smaller. The cutoff comparison transfers these binary coefficients too.

When $k=0$, (89.2) reduces to $G_s(x,x;\lambda)$ and (89.3) reduces to $x_s(\varepsilon;\lambda)$. The strict compound sign gap persists, while the quantum and diagonal limits coincide and the strict inequalities in (89.17)–(89.18) become equalities. The $kJ$ shift vanishes. Noncommutativity at $k=0$ requires nonzero $h_m$, and its survival under cutting requires an additional comparison such as $B_m=o(|h_m|)$. For $k>0$, $|h_m|\asymp m^{-1/4}$ and the inherited $B_m=o(m^{-1/2})$ already supplies that comparison. The uncut commutator entries $(2p-1)h_m$ and $(q-(1-p))h_m$ then remain nonzero under the cut perturbations. Nonzero limiting physical-site hopping expectations preserve nonproductness, and the chart preserves positive pre-deletion bonds. $\square$

The spin argument specializes §§18–20 of the preceding volume to this sign pair, where label 1 can be controlled on the common reducing blocks before the rotated label-2 projection. The physical chart, half-line estimates and ordinary fermionic Gaussian Petz formula retain their predecessor provenance, including [Swingle and Wang, Eq. (7) and §III](https://arxiv.org/html/1811.04956v3#S1.E7). The supplied 10 December 2026 research proof and the owner's converse give the derivation. Formalization and official acceptance remain outstanding. This result evaluates this physical family for fixed finite $k$. It does not resolve the general two-coherent-label problem or general composite quantum Stein asymptotics.

## 追加锚（本行以下为增补区）
