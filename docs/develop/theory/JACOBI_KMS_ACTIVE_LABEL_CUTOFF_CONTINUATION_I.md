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


## 90. Uniform physical triangular testing beyond the critical row

This section extends the physical experiment of §§86–89 at Theory revision `5dda60f4b1f048bcf32158c1260d9bce641bd496`. It does not revise those sections. The tied critical case is already evaluated by Theorem 89.1: (89.2) gives $G_s(x,x-kc;\lambda)$ and (89.3) gives $kc/2+x_s(\varepsilon;\lambda-kc)$ for every fixed finite $k=\lim\sqrt m\,h_m^2$. Corollary 89.2, (89.17)–(89.21), already proves its strict readout gap, compound sign gap, binary equivalence and binary-order switch. The commuting alternating-label example in §4 of the preceding volume and its closed-bracketing critical-angle mechanism in §24 are also prior results. The extension here is a quantitative comparison uniform over two independent thresholds for every $h_m\to0$, followed by exact physical entropy calibration and an explicit quartic residual after linear compensation.

Keep the connected positive-hopping Jacobi half-line, fixed reference $H_0$, inverse temperature one, erased site $1$, observation on sites $1$–$2$, fixed orbitals and ordinary Petz map. Write $\mathcal F(W)=(K_W,L_W)$ for the six-real-coordinate collar chart of §86. Fix

$$
0<p<\tfrac12,\quad \alpha=p^2,\quad\beta=(1-p)^2,\quad
V=p(1-p),\quad\delta=\beta-\alpha>0,\quad
\xi=\log(\beta/\alpha),\quad K=\operatorname{diag}(p,1-p),
\qquad P=(V,\alpha,\beta,V).
$$

At row $m$ choose occupation vectors $q_{1,m},q_{2,m}$ and real $h_m$, and prepare literally

$$
\begin{aligned}
W_{1,m}&=\mathcal F^{-1}(K,\operatorname{diag}(q_{1,m})),\\
W_{2,m}&=\mathcal F^{-1}\left(K,
\begin{pmatrix}q_{2,m,+}&h_m\\h_m&q_{2,m,-}\end{pmatrix}\right).
\end{aligned}
\tag{90.1}
$$

All pairs must remain in one compact faithful neighborhood strictly inside the original positive-bond chart. Their common uncut observed Gibbs null is $\rho=\operatorname{diag}P$. For each label separately put

$$
(u_i,A_i,B_i,v_i)=
((1-q_{i,+})(1-q_{i,-}),q_{i,+}(1-q_{i,-}),
(1-q_{i,+})q_{i,-},q_{i,+}q_{i,-}).
$$

With row subscripts suppressed and $z=h^2$, the actual ordinary Petz returns are

$$
\begin{aligned}
\tau_1&=\operatorname{diag}(u_1,A_1,B_1,v_1),\\
\tau_2&=(u_2-z)\oplus M_z\oplus(v_2-z),\qquad
M_z=\begin{pmatrix}A_2+z&h\\h&B_2+z\end{pmatrix},\\
\det M_z&=(u_2-z)(v_2-z).
\end{aligned}
\tag{90.2}
$$

These follow from the same fermionic density formula as (87.1); no density or recovery is substituted. Require a uniform positive lower bound on $B_i-A_i$ and on all state eigenvalues. In particular $\eta_1=\log(B_1/A_1)$ has a positive lower bound. This holds near the original small positive tilts with $a<\xi$ and their sufficiently small two-coordinate perturbations.

Write the limiting logit shifts as $t_i=(t_{i,+},t_{i,-})$, where
$q_{i,+}=\ell(\theta+t_{i,+})$, $q_{i,-}=\ell(-\theta+t_{i,-})$ and $\theta=\log(p/(1-p))$. Require $t_1,t_2$ to be linearly independent. The original $t_1=(a,0)$, $t_2=(s b,s b)$ satisfies this condition. Shrink the compact neighborhood so that the covariance below has spectrum in a fixed interval $[v_*,v^*]$ with $v_*>0$. Constants throughout depend on this neighborhood and $p$, not on the thresholds, copy count or row selected within it.

**Theorem 90.1 (Uniform two-budget all-collective comparison and one common cut).**

Define the true Umegaki centers and the null-basis score covariance by

$$
\begin{aligned}
f_{i,m}(w)&=\log P(w)-\langle w|\log\tau_{i,m}|w\rangle,\\
D_{i,m}&=\mathbb E_P f_{i,m}=D(\rho\Vert\tau_{i,m}),\\
\Sigma_m&=\operatorname{Cov}_P(f_{1,m},f_{2,m}),\\
\Gamma_\Sigma(x_1,x_2)&=\Pr\{Z_1\le x_1\ \text{or}\ Z_2\le x_2\},
\qquad Z\sim N(0,\Sigma).
\end{aligned}
\tag{90.3}
$$

For arbitrary real $R_1,R_2$, let

$$
\pi_m(R_1,R_2)=
\min_{\substack{0\le T\le I\\
\operatorname{Tr}(T\tau_{1,m}^{\otimes m})\le e^{-R_1}\\
\operatorname{Tr}(T\tau_{2,m}^{\otimes m})\le e^{-R_2}}}
\operatorname{Tr}((I-T)\rho^{\otimes m}).
$$

The minimization is over the full collective Fock algebra. If $z_m=h_m^2\to0$, then

$$
\sup_{R_1,R_2\in\mathbb R}
\left|\pi_m(R_1,R_2)-
\Gamma_{\Sigma_m}\left(
\frac{R_1-mD_{1,m}}{\sqrt m},
\frac{R_2-mD_{2,m}}{\sqrt m}\right)\right|
\le C\left[(z_m+m^{-1})^{1/3}+
\frac{\log(m+1)}{\sqrt m}\right].
\tag{90.4}
$$

One explicit collective projection meets both separate budgets and attains the upper comparison in the proof. No restriction on $\sqrt m\,z_m$ or on relative threshold drift is imposed. The rate is sufficient, without an optimality claim.

For a single physical cut $N_m$, shared by the reference, both preparations and, when compared, both signs and calibrations, delete the same bond $(N_m,N_m+1)$ and compute ordinary Petz with that cut reference. Let $B_{\mathrm{cut},m}$ be the maximum actual one-copy symbol error. Define $\widehat\pi_m(R_1,R_2)$ using both actual cut return budgets and objective

$$
\max_{i=1,2}\operatorname{Tr}((I-T)\rho_{i,N_m}^{\otimes m}),
$$

where $\rho_{i,N_m}$ are the two actual cut Gibbs nulls. Then (90.4) holds for $\widehat\pi_m$ with the additional error $C\sqrt m\,B_{\mathrm{cut},m}$. In particular the original window $B_{\mathrm{cut},m}=o(m^{-1/2})$ is unchanged.

*Proof.* At a diagonal limiting row, with independent occupations $X_+\sim\operatorname{Bernoulli}(p)$ and $X_-\sim\operatorname{Bernoulli}(1-p)$, the centered scores are

$$
f_i-\mathbb E_P f_i=-t_{i,+}(X_+-p)-t_{i,-}(X_--(1-p)).
$$

Consequently

$$
\Sigma_*=V\begin{pmatrix}
\|t_1\|^2&t_1\cdot t_2\\t_1\cdot t_2&\|t_2\|^2
\end{pmatrix}.
\tag{90.5}
$$

Linear independence makes this positive definite. Continuity of the faithful matrix logarithm gives the asserted uniform covariance floor, bounded scores and bounded whitened third moments. For $h\ne0$, $P(w)e^{-f_2(w)}$ is not asserted to be a normalized physical outcome law. The scores will identify block-center fluctuations only; they are not used for a physical cost change of measure.

Use the complete common sector/Schur reduction from (89.4), retaining every multiplicity. A block $C=(n_0,n_2,n,j)$ has $n_0+n_2+n=m$, $d=2j$, $k_0=n/2-j$, spin dimension $d+1$, and multiplicity

$$
D_C=\frac{m!}{n_0!n_2!n!}
\left[\binom n{k_0}-\binom n{k_0-1}\right].
\tag{90.6}
$$

Out-of-range binomial coefficients are zero. Grouping the scalar-sector patterns is a unitary identification retaining the full multinomial factor. The dimensions sum to $4^m$. All three state powers are identities on the multiplicity spaces. Pinching an arbitrary effect to these common central blocks preserves every cost and null risk. Within each block, taking its normalized partial trace over the multiplicity space and tensoring back with the multiplicity identity also preserves those traces and the effect bounds. Thus the converse may use spin effects $T_C$ with the factors $D_C$ below, without restricting the original all-effects optimization.

In the old basis $|j,-j+l\rangle$, $0\le l\le d$, define

$$
\begin{aligned}
r_C&=V^{n_0+n_2}(\alpha\beta)^{k_0}\beta^d,\\
s_{1,C}&=u_1^{n_0}v_1^{n_2}(A_1B_1)^{k_0}B_1^d,\\
W_j(t)&=\sum_{l=0}^d e^{-tl},\qquad
p_C=D_Cr_CW_j(\xi).
\end{aligned}
$$

The null and label-1 eigenvalues are $r_Ce^{-\xi l}$ and $s_{1,C}e^{-\eta_1l}$. Here $p_C$ is the actual null block mass, $\sum_Cp_C=1$, and $\sum_CD_Cr_C\le1$. Conditional on $C$, the null law of $l$ is $e^{-\xi l}/W_j(\xi)$. With $q_0=e^{-\xi}<1$,

$$
\begin{aligned}
\mathbb E(l\mid C)&\le\frac{q_0}{(1-q_0)^2},&
\mathbb E(l^2\mid C)&\le\frac{q_0(1+q_0)}{(1-q_0)^3},&
\Pr(l>L\mid C)&\le C e^{-\xi L}.
\end{aligned}
\tag{90.7}
$$

These bounds include $j=0$. For label 2 put $\Delta=B_2-A_2>0$ and

$$
\begin{aligned}
\mu_\pm&=\frac{A_2+B_2+2z\pm\sqrt{\Delta^2+4z}}2,
&\eta_2&=\log(\mu_+/\mu_-),\\
\cos\phi&=\frac\Delta{\sqrt{\Delta^2+4z}},
&\sin\phi&=\frac{2h}{\sqrt{\Delta^2+4z}},\\
s_{2,C}&=(u_2-z)^{n_0}(v_2-z)^{n_2}
[(u_2-z)(v_2-z)]^{k_0}\mu_+^d.
\end{aligned}
\tag{90.8}
$$

Let $K_1=l$ and let $K_2$ be the rotated excitation operator, so the actual label-2 eigenvalues are $s_{2,C}e^{-\eta_2r}$, $0\le r\le d$. Define

$$
\kappa_1=0,\qquad\kappa_2=j(1-\cos\phi),\qquad
Y_i(C)=\log(r_C/s_{i,C})+\eta_i\kappa_i.
\tag{90.9}
$$

In each old excitation vector, rotation of $J_z$ gives exactly

$$
\begin{aligned}
\mathbb E(K_2\mid C,l)&=\kappa_2+l\cos\phi,\\
\operatorname{Var}(K_2\mid C,l)&=
\frac{\sin^2\phi}{2}[j(j+1)-(-j+l)^2].
\end{aligned}
\tag{90.10}
$$

Indeed $\langle J_x\rangle=0$ and $\langle J_x^2\rangle=[j(j+1)-(-j+l)^2]/2$. Since the second moment about $\kappa_2$ adds $l^2\cos^2\phi$, averaging (90.10) with (90.7), using $j\le m/2$ and $\sin^2\phi\le Cz$, proves, for the normalized null spin state $\rho_C$,

$$
\operatorname{Tr}\rho_C[\eta_i(K_i-\kappa_i)]^2
\le C(1+mz),\qquad i=1,2.
\tag{90.11}
$$

This is uniform over all blocks, not a fixed-$l$ estimate with its $l$ dependence suppressed. The critical restriction $mz=O(\sqrt m)$ used in §89 is unnecessary for (90.11).

Couple $C$ with its old excitation $l$. The counts

$$
N_{00}=n_0,\quad N_{11}=n_2,\quad
N_{10}=k_0+l,\quad N_{01}=k_0+d-l
$$

have exactly law $\operatorname{Multinomial}(m,P)$. To see this, fix $n_0,n_2$ and $k=N_{10}$. Summing the spin multiplicities over $0\le k_0\le\min(k,n-k)$ telescopes to $\binom nk$; each corresponding null eigenvalue is $V^{n_0+n_2}\alpha^k\beta^{n-k}$. Multiplication by $m!/(n_0!n_2!n!)$ gives the multinomial mass.

Thus $S_i=\sum_wN_wf_{i,m}(w)$ is a sum of $m$ independent score copies, and tensor additivity of the logarithms gives the exact identities

$$
S_1=Y_1+(\eta_1-\xi)l,\qquad
S_2=Y_2+(\eta_2\cos\phi-\xi)l.
\tag{90.12}
$$

For label 2 the old-basis diagonal expectation of the block logarithm is $\log s_{2,C}-\eta_2(\kappa_2+l\cos\phi)$, whereas the log null is $\log r_C-\xi l$. This proves (90.12) without positing a joint spectral law for noncommuting log likelihoods. Its coefficients are uniformly bounded; hence for $g\ge1$,

$$
\Pr\{\max_i|S_i-Y_i|>g\}\le Ce^{-cg}.
\tag{90.13}
$$

We next give finite-row testing bounds for arbitrary $R_1,R_2$ and $g\ge\max(1,\log(m+1))$. Retain central blocks with $Y_1\ge R_1+g$. In each retained block use

$$
T_C=\mathbf1\{s_{2,C}e^{-\eta_2K_2}\le r_Ce^{-R_2-g}\},
\tag{90.14}
$$

and use zero elsewhere, with multiplicity identity throughout. This is one collective projection. Because $\eta_1>0$, the largest label-1 eigenvalue in a retained block is $s_{1,C}\le r_Ce^{-R_1-g}$; the analogous label-2 bound holds on (90.14). Separately for each budget,

$$
\operatorname{Tr}(T\tau_{i,m}^{\otimes m})
\le e^{-R_i-g}\sum_CD_Cr_C(d+1)
\le(m+1)e^{-R_i-g}\le e^{-R_i}.
\tag{90.15}
$$

If also $Y_2\ge R_2+2g$, rejection implies $\eta_2(K_2-\kappa_2)<-g$. Applying (90.11) conditionally and summing with the actual masses $p_C$ gives

$$
\pi_m(R_1,R_2)
\le\Pr\{Y_1<R_1+2g\ \text{or}\ Y_2<R_2+2g\}
+C(1+mz)/g^2.
\tag{90.16}
$$

For the converse take any feasible effect and pinch only to the common central blocks. Call a block bad when some $Y_i\le R_i-2g$, and assign one witnessing label $i(C)$, resolving ties arbitrarily. In that block set
$P_C=\mathbf1\{\eta_i(K_i-\kappa_i)\le g\}$. For the unnormalized spin restrictions $\omega_C=\rho^{\otimes m}|_C$ and $\nu_{i,C}=\tau_{i,m}^{\otimes m}|_C$,

$$
\nu_{i,C}\ge r_Ce^{-R_i+g}P_C,
\qquad P_C\omega_CP_C\le r_CP_C.
\tag{90.17}
$$

Here the first inequality follows from the actual alternative eigenvalues and the bad-block condition; the second follows from $\omega_C\le r_CI$. Include multiplicities in all traces below. Equation (90.11) bounds the omitted null mass by

$$
\vartheta=\sum_{C\,\mathrm{bad}}D_C
\operatorname{Tr}((I-P_C)\omega_C)\le C(1+mz)/g^2.
$$

For each assigned label, (90.17) and its original budget give

$$
\begin{aligned}
A&=\sum_{C\,\mathrm{bad}}D_C
\operatorname{Tr}(T_CP_C\omega_CP_C)\\
&\le\sum_{i=1}^2e^{R_i-g}
\sum_{C:i(C)=i}D_C\operatorname{Tr}(T_C\nu_{i,C})
\le2e^{-g}.
\end{aligned}
$$

No commutation of $P_C$ with $\omega_C$ was assumed. Insert $P_C+(I-P_C)$ in $\sqrt{T_C}\sqrt{\omega_C}$ and use the Hilbert–Schmidt triangle inequality in the direct sum of bad blocks. The two squared norms are $A$ and at most $\vartheta$, respectively, since $T_C\le I$. Therefore the accepted null mass in all bad blocks is at most

$$
(\sqrt{2e^{-g}}+\sqrt\vartheta)^2
\le4e^{-g}+2\vartheta.
\tag{90.18}
$$

This retains a quadratic error in discarded square-root mass; a separate gentle-measurement estimate would lose the stated rate. Acceptance elsewhere is at most its null mass. Thus for every collective effect,

$$
\pi_m(R_1,R_2)
\ge\Pr\{Y_1\le R_1-2g\ \text{or}\ Y_2\le R_2-2g\}
-4e^{-g}-C(1+mz)/g^2.
\tag{90.19}
$$

Equations (90.13), (90.16) and (90.19) replace $Y_i$ by $S_i$ with thresholds $R_i\pm3g$ and remainder $C[(1+mz)/g^2+e^{-cg}]$.

The fixed-dimensional convex-set Berry–Esseen bound applies to the whitened independent score sums, uniformly in the row: see Bentkus, “On the dependence of the Berry–Esseen bound on dimension”, *Journal of Statistical Planning and Inference* **113** (2003), 385–402. In dimension two its bound is a universal constant times
$2^{1/4}\mathbb E\|\Sigma_m^{-1/2}(f_m-D_m)\|^3/\sqrt m$.
The complement of the union of the two lower threshold halfspaces is a convex upper orthant, so the theorem applies also to that union, with either open or closed boundary conventions. All hypotheses were checked above. Each Gaussian marginal density is bounded by $(2\pi v_*)^{-1/2}$, so moving both thresholds by $3g/\sqrt m$ changes $\Gamma$ by at most $Cg/\sqrt m$, independently of their location. Consequently

$$
\sup_{R_1,R_2}|\pi_m-\Gamma_{\Sigma_m}|
\le C\left[\frac g{\sqrt m}+\frac{1+mz}{g^2}
+e^{-cg}+m^{-1/2}\right].
\tag{90.20}
$$

Here and in this display only, the Gaussian arguments are those in (90.4). Choose
$g=\max(1,2\log(m+1)+m^{1/6}(1+mz)^{1/3})$.
The first two terms are bounded by $C[(z+m^{-1})^{1/3}+\log(m+1)/\sqrt m]$; $e^{-cg}\le Cm^{-1/3}$ follows from $g\ge m^{1/6}$. This proves (90.4) for every $z_m\to0$.

For the physical cut, the uniform compact-chart estimates used in Theorem 87.5 give $B_{\mathrm{cut},m}\le C_0e^{-c_0(N_m-4)}$. Smoothness and uniform faithfulness give, for each actual cut return,

$$
e^{-CB_{\mathrm{cut},m}}\tau_{i,m}
\le\tau_{i,N_m}\le
e^{CB_{\mathrm{cut},m}}\tau_{i,m}.
$$

Tensor order supplies the separate cost inclusions with $\delta_m=C_1mB_{\mathrm{cut},m}$. Each cut null is $O(B_{\mathrm{cut},m})$ from $\rho$; relative entropy is $O(B_{\mathrm{cut},m}^2)$, since its linear term on trace-one perturbations vanishes. Tensorization and Pinsker bound the null-risk error for every effect and each cut null by $e_m=C_2\sqrt m B_{\mathrm{cut},m}$. Hence

$$
\begin{aligned}
\pi_m(R_1-\delta_m,R_2-\delta_m)-e_m
&\le\widehat\pi_m(R_1,R_2)\\
&\le\pi_m(R_1+\delta_m,R_2+\delta_m)+e_m.
\end{aligned}
\tag{90.21}
$$

The maximum over both actual cut nulls obeys these same inequalities because each null risk differs from the common uncut risk by at most $e_m$. The projection (90.14) constructed at thresholds $R_i+\delta_m$ meets both actual cut budgets at $R_i$. Gaussian marginal density bounds convert $\delta_m$ to an additional $C\delta_m/\sqrt m$ error, proving

$$
\sup_{R_1,R_2}|\widehat\pi_m-\Gamma_{\Sigma_m}|
\le C\left[(z_m+m^{-1})^{1/3}+\frac{\log(m+1)}{\sqrt m}
+\sqrt m B_{\mathrm{cut},m}\right]=:\mathcal E_m.
\tag{90.22}
$$

For example a single $N_m\ge4+(1/2+\eta)\log(m)/c_0$, $\eta>0$, suffices for the original cutoff window. There is no exact finite-cut Schur reduction or equality of cut nulls in this argument. Every spin sector, scalar weight and geometric tail was retained before applying the physical comparison. $\square$

For nonzero $h_m$, (90.2) gives commutator entries $(2p-1)h_m$ and $(A_1-B_1)h_m$, uniformly nonzero to first order. They survive the cut if additionally $B_{\mathrm{cut},m}=o(|h_m|)$. This is automatic for the supercritical powers below under the original cutoff window, but must be checked separately for arbitrarily tiny coherence. The nonzero limiting physical-site hopping expectations preserve nonproductness, and the inverse chart preserves positive pre-deletion bonds. Theorem 90.1 permits $h_m=0$ as well; a noncommutativity claim requires nonzero coherence. The diagonal first label is essential to the construction. This is not a theorem for two arbitrary coherent alternatives or a fixed nonzero limiting coherence.

**Corollary 90.2 (Exact physical calibration, coupled crossings and changing worst labels).**

In the sign subfamily fix sufficiently small $a,b>0$ with $I_1(a)=I_2(b)=I$, where

$$
\begin{aligned}
I_1(a)&=\log(1-p+pe^a)-pa,\\
Z(b)&=1+2V(\cosh b-1),\qquad I_2(b)=\log Z(b),\\
D(b,z)&=D(\rho\Vert\tau_2^s(b,\sqrt z)).
\end{aligned}
$$

For any $u_m,v_m\to0$ and any $z_m\to0$, unique nearby actual tilts satisfy

$$
I_1(a_m)=I+u_m,\qquad D(b_m,z_m)=I+v_m.
\tag{90.23}
$$

Implement these tilts through (90.1), with one common cut as above. If $\sqrt m\,u_m\to d_1$ and $\sqrt m\,v_m\to d_2$ are finite, then

$$
\begin{aligned}
\widehat\pi_{s,m}(mI+\sqrt m\,x,mI+\sqrt m\,x)
&\longrightarrow\Gamma_{\Sigma_s}(x-d_1,x-d_2),\\
\Sigma_s&=V\begin{pmatrix}a^2&s ab\\s ab&2b^2\end{pmatrix}.
\end{aligned}
\tag{90.24}
$$

The common-budget exponent $\widehat H_{s,m}(\varepsilon)$ has coefficient $x_{\varepsilon,s}(d_1,d_2)$, the unique crossing of (90.24) at $\varepsilon\in(0,1)$. Both labels contribute strictly at finite drifts, and $x_{\varepsilon,+}>x_{\varepsilon,-}$. In particular exact calibration $u_m=v_m=0$ restores the coupled law for every $h_m=o(1)$, including $h_m=H m^{-1/10}$.

*Proof.* Swapping $s$ swaps the vacuum and double masses while fixing the middle matrix, so $D(b,z)$ is exactly sign independent. The faithful matrix logarithm is analytic; conjugation by a middle diagonal sign matrix sends $h$ to $-h$, so this entropy is analytic in $(b,z)$ near $(b,0)$. Now $D(b,0)=I_2(b)$ and $\partial_bD(b,0)=I_2'(b)>0$; also $I_1'(a)>0$. The implicit function theorem gives the exact physical roots (90.23), eventually within the same chart. With $c_b=\partial_zD(b,0)$,

$$
b_m=b+\frac{v_m-c_bz_m}{I_2'(b)}
+O((|v_m|+z_m)^2).
\tag{90.25}
$$

This expansion describes the roots; it does not replace their exact definition. Equation (90.5) yields $\Sigma_m\to\Sigma_s$, and (90.22) proves (90.24). Positive definiteness gives strictly positive coordinate derivatives of $\Gamma$ at finite thresholds. Its diagonal crossing is unique, continuous and strict, with limits zero and one at the two infinities. Thresholds just below and above this crossing bracket the exponent; equivalently use error levels $\varepsilon\pm\eta$ then let $\eta\downarrow0$. The derivative of $\Phi_2$ in correlation is its positive bivariate density. Since the correlations are $s/\sqrt2$, the plus union probability is strictly smaller, and its crossing strictly larger.

For finite drift perturbations $e=(e_1,e_2)$, monotonicity, translation covariance and implicit differentiation give

$$
\begin{aligned}
\min_i e_i&\le x_{\varepsilon,s}(d+e)-x_{\varepsilon,s}(d)
\le\max_i e_i,\\
\partial_{d_i}x_{\varepsilon,s}
&=\frac{\partial_i\Gamma_{\Sigma_s}}
{\partial_1\Gamma_{\Sigma_s}+\partial_2\Gamma_{\Sigma_s}}\in(0,1),
\end{aligned}
\tag{90.26}
$$

where derivatives are evaluated at the crossing. Thus one-copy entropy errors $o(m^{-1/2})$ preserve the coefficient. On compact drift sets the crossing density has a positive lower bound; local smooth dependence on positive definite covariance then bounds the normalized finite-row exponent error by $C(\mathcal E_m+\|\Sigma_m-\Sigma_s\|)$ plus the normalized calibration error.

For an explicit changing-label construction put $q_\varepsilon=\Phi^{-1}(\varepsilon)$, $r_m=m^{-1/4}$, $h_m=H m^{-1/10}$ with $H>0$, and $\sigma_1=a\sqrt V$, $\sigma_2=b\sqrt{2V}$. In (90.23) use

$$
(u_m,v_m)=
\begin{cases}
(-\sigma_1q_\varepsilon/\sqrt m,r_m),&m\text{ even},\\
(r_m,-\sigma_2q_\varepsilon/\sqrt m),&m\text{ odd}.
\end{cases}
\tag{90.27}
$$

On each parity the inactive normalized center tends to $+\infty$. Theorem 90.1 is uniform at these diverging thresholds, so the risk at $mI+\sqrt m\,x$ tends on that parity to the active marginal with unique crossing $x=0$. Bracketing on both parities yields

$$
\widehat H_{s,m}(\varepsilon)=mI+o(\sqrt m).
\tag{90.28}
$$

The marginal testing comparisons used here also hold with one constraint alone: for label 2 use (90.14) in every block and the one-label version of (90.17)–(90.19); for label 1 use its diagonal likelihood test and the same converse. The cut comparison remains valid. Hence the unique asymptotically worst marginal label is 1 on even rows and 2 on odd rows. If either fixed label is deleted, then on the parity where that deleted label was worst the retained binary risk at $mI+A\sqrt m$ tends to zero for each fixed $A$, so its normalized exponent correction diverges positively. This is the preceding commuting switching idea realized in the actual noncommuting supercritical physical family; it asserts no exact finite-row redundancy of the other constraint. $\square$

**Proposition 90.3 (Unretuned supercritical drift collapses the compound sign gap).**

Retain the source tilts $I_1(a_m)=I+\lambda/(2\sqrt m)$ and $I_2(b_m)=I-\lambda/(2\sqrt m)$, but suppose $z_m\to0$ and $\sqrt m\,z_m\to\infty$. Then the compound exponent for either sign has the label-1 binary coefficient
$\lambda/2+\sigma_1\Phi^{-1}(\varepsilon)$; the difference of the sign exponents divided by $\sqrt m$ tends to zero.

*Proof.* The already computed coefficient in (89.2) is

$$
c_b=\frac{Z(Z-1)}V+\frac{Z^2\xi}\delta>0,\qquad
D(b_m,z_m)=I_2(b_m)+c_{b_m}z_m+O(z_m^2),\quad Z=Z(b).
$$

Uniform analyticity near fixed $b>0$ gives the exact relative center separation

$$
\Delta_m=\sqrt m(D_{2,m}-D_{1,m})
=-\lambda+c_b\sqrt m\,z_m(1+o(1))\longrightarrow+\infty.
\tag{90.29}
$$

At $R=mD_{1,m}+\sqrt m\,x$, the Gaussian union differs from its first marginal by a quantity between zero and
$\Phi((x-\Delta_m)/\sigma_{2,m})$, where $\sigma_{i,m}^2=(\Sigma_m)_{ii}$. Thus (90.22) gives

$$
\left|\widehat\pi_{s,m}(R,R)-\Phi(x/\sigma_{1,m})\right|
\le\mathcal E_m+\Phi((x-\Delta_m)/\sigma_{2,m}).
\tag{90.30}
$$

The marginal variances are uniformly positive and bounded. They are the same under both signs: label 1 is unchanged and the second score merely exchanges its scalar outcomes. Both sign Gaussian risks lie in the same interval of length at most the displayed tail, so

$$
|\widehat\pi_{+,m}(R,R)-\widehat\pi_{-,m}(R,R)|
\le2\mathcal E_m+\Phi((x-\Delta_m)/\sigma_{2,m})\longrightarrow0.
\tag{90.31}
$$

The first marginal converges to its nondegenerate Gaussian, and strict crossing brackets give the claimed common exponent coefficient and vanishing normalized sign gap. This does not contradict (89.19), which concerns each fixed finite effective drift and supplies no uniform positive gap as that drift diverges. The failure follows from actual testing comparisons, not a virtual likelihood. $\square$

**Theorem 90.4 (The quartic crossover after linear physical compensation).**

Fix sufficiently small positive $b$ and its tied $a$. Expand the actual entropy as

$$
\begin{aligned}
D(b,z)&=I_2(b)+c_bz+d_bz^2+O_b(z^3),\\
A_b&=c_b/I_2'(b),\qquad b_{\mathrm{lin}}(z)=b-A_bz,\\
E_b&=d_b-c_b'A_b+\tfrac12I_2''(b)A_b^2.
\end{aligned}
\tag{90.32}
$$

For all sufficiently small fixed $b>0$, $E_b>0$. Use actual preparations at $a$ and $b_{\mathrm{lin}}(z_m)$, with $z_m=h_m^2\to0$ and the same common physical cutoff. At $R=mI+\sqrt m\,x$ their risks have the following limits:

$$
\widehat\pi_{s,m}(R,R)\longrightarrow
\begin{cases}
\Gamma_{\Sigma_s}(x,x),&\sqrt m\,z_m^2\to0,\\
\Gamma_{\Sigma_s}(x,x-E_bH^4),&h_m=H m^{-1/8},\ H>0,\\
\Phi(x/\sigma_1),&\sqrt m\,z_m^2\to\infty.
\end{cases}
\tag{90.33}
$$

At the middle boundary the exponent crossing obeys

$$
0<x_{\varepsilon,s}(0,E_bH^4)-x_{\varepsilon,s}(0,0)<E_bH^4.
\tag{90.34}
$$

In the last regime the normalized compound sign gap again collapses. Exact physical compensation removes this residual for every $z_m\to0$.

*Proof.* The coefficients can be evaluated without an unresolved operator covariance. At fixed $b$ put

$$
\begin{aligned}
u&=Ve^{-b}/Z,&v&=Ve^b/Z,& A&=\alpha/Z,&B&=\beta/Z,\\
\Delta&=B-A,&Q(z)&=\sqrt{\Delta^2+4z},&
\mu_\pm(z)&=(A+B+2z\pm Q(z))/2,\\
H_P&=2V\log V+\alpha\log\alpha+\beta\log\beta.
\end{aligned}
$$

The exact entropy is

$$
D(b,z)=H_P-\tfrac12\log[(u-z)(v-z)]
-\frac{\delta\Delta}{2Q(z)}\log\frac{\mu_+(z)}{\mu_-(z)}.
\tag{90.35}
$$

Indeed the middle diagonal log entries are half the log determinant plus or minus $\Delta/(2Q)$ times the log eigenvalue ratio. After weighting them by $\alpha,\beta$, the scalar contributions combine with the determinant term because $V+(\alpha+\beta)/2=1/2$. This proves (90.35), for either sign, directly from the actual return.

For explicit second-order evaluation define

$$
\begin{aligned}
F_1&=\frac{1+1/\Delta}{B}-\frac{1-1/\Delta}{A},\\
F_2&=-\frac{1/B+1/A}{\Delta^3}
-\frac{(1+1/\Delta)^2}{2B^2}
+\frac{(1-1/\Delta)^2}{2A^2}.
\end{aligned}
$$

Here $F_1,F_2$ are respectively the $z$ and $z^2$ coefficients of $\log(\mu_+/\mu_-)$, whose constant is $\xi$. Expanding $\Delta/Q=1-2z/\Delta^2+6z^2/\Delta^4+O(z^3)$ in (90.35) gives

$$
d_b=\frac{1/u^2+1/v^2}{4}
-\frac\delta2\left[F_2-\frac{2F_1}{\Delta^2}
+\frac{6\xi}{\Delta^4}\right].
\tag{90.36}
$$

Together with the explicit $c_b$ in Proposition 90.3, this specifies every coefficient in (90.32). Taylor expansion in the physical parameter $b$ now yields

$$
D(b_{\mathrm{lin}}(z),z)=I+E_bz^2+O_b(z^3).
\tag{90.37}
$$

To prove its positive sign, let $c_0=\xi/\delta>0$. Analyticity at $b=0$ and the explicit $c_b$ give

$$
\begin{aligned}
c_b&=c_0+O(b^2),&c_b'&=O(b),&d_b&=O(1),\\
I_2'(b)&=2Vb+O(b^3),&I_2''(b)&=2V+O(b^2).
\end{aligned}
$$

Substitution in (90.32) gives

$$
E_b=\frac{c_0^2}{4Vb^2}+O(1)>0
\tag{90.38}
$$

for all sufficiently small positive $b$. Fix such a $b$ before $m\to\infty$. Uniformity as $b\downarrow0$ is not claimed; the limiting Gaussian would degenerate there. Although $A_b$ grows as $b\downarrow0$, for fixed $b$ the actual displacement $A_bz_m$ tends to zero and eventually stays inside the faithful positive-bond chart.

The exact centers are $D_{1,m}=I$ and $D_{2,m}=I+E_bz_m^2+O_b(z_m^3)$. Also $\Sigma_m\to\Sigma_s$. Applying (90.22) proves the first two limits in (90.33). At the boundary, the second threshold is strictly lower than $x$, and its Gaussian coordinate derivative is positive. Integrating the derivative in (90.26), which lies strictly between zero and one along the finite segment, gives (90.34). This is a strict observable shift, not just an upper Taylor remainder.

In the last regime, even when higher normalized Taylor terms diverge, their ratio to $E_bz_m^2$ is $O_b(z_m)\to0$. The center separation therefore tends positively to infinity. The tail argument (90.30)–(90.31) proves the singleton limit and collapse of the sign gap.

Finally the exact implicit root in (90.23) with target $I$ has expansion

$$
b_{\mathrm{exact}}(z)=b-A_bz-
\frac{E_b}{I_2'(b)}z^2+O_b(z^3).
\tag{90.39}
$$

Its exact, rather than truncated, definition sets $D(b_{\mathrm{exact}}(z),z)=I$ throughout a neighborhood of zero, so Corollary 90.2 applies to every $z_m\to0$. For example $h_m=m^{-1/10}$ has $\sqrt m\,h_m^4=m^{1/10}\to\infty$: linear compensation loses the second label, whereas exact physical calibration retains the coupled law. The graph, reference, recovery, common cut and collective cost constraints remain the same. $\square$

The derivation is from the supplied 10 December 2026 research `proof.txt`; this section reviews and expands its conditional block estimates. The physical inverse chart, ordinary half-line Petz identification and uniform cutoff estimates retain the provenance of §§86–89 and the preceding volume, including [Swingle and Wang, Eq. (7) and §III](https://arxiv.org/html/1811.04956v3#S1.E7). The Schur reduction is the one already used in §§18–24 of that volume and §89, with [Keyl and Werner, arXiv:quant-ph/0102027v1](https://arxiv.org/abs/quant-ph/0102027v1). The additional probabilistic input is the dimension-two convex-set Berry–Esseen theorem cited in the proof. The quantitative triangular extension and nonlinear compensation mechanism are research-derived here; no worldwide priority claim is made.

The accompanying research replay output reports complete sector dimensions and trace sums through $m=8$, the generic two-coordinate score/block coupling, independent spin rotation moments, actual unequal-budget projection costs through $m=48$, a dense-effect compression check, and independent 75-digit differentiation through $z^2$. The $m=16$ cost example uses the zero projection; the $m=32,48$ examples have nonzero null acceptance. These are algebraic checks, not finite-row optimal-risk computations or physical-chart radius certificates. At the illustrative algebraic point $p=2/5$, $e^b=11/10$, the reported coefficients are $c_b=4.0814741492620885385$, $A_b=89.274148852113619143$, $E_b=1867.1807600693598751$. For $H=.05$ the predicted residual is $.01166987975043349922$, approached by direct exact-entropy evaluations. Positivity for sufficiently small fixed physical $b$ is proved by (90.38), independently of these samples.

The supplied proof also records a limited read-only Lean overlap check at main-repository revision `daf04fa13a62a9074156964c869efd5ed44e1406`: `ReferencePetzChannel.lean`, `PetzCoreTraceStability.lean` and `SupportAwareRelativeEntropy.lean` provide nearby finite channel or trace-log ingredients, not a formal verification of this physical triangular theorem. That prior inspection is not an exhaustive non-overlap certificate. This section claims no Lean formalization, freezing, official acceptance, optimal error rate, fixed-coherence limit, theorem for two arbitrary coherent labels, or enlarged cutoff window. Exact finite-copy binary ROC equivalence across signs remains the uncut statement of Theorem 87.1 and Corollary 89.2; the cut statements use (90.21), not an asserted exact cut symmetry.

## 追加锚（本行以下为增补区）

## 91. Two coherent returns with an exact-center supercritical compound loss

This section continues §90 at Theory revision `7d5db07d93915abc55faa0bcd920ad5dcbac8893`. It treats a specified nonbracketing geometry in which **both** actual ordinary Petz returns have nonzero transverse angles of the same order. It supplies a strict physical incompatibility with a two-score Gaussian crossing throughout $h_m\to0$, $\sqrt m\,h_m^2\to\infty$, including exact physical entropy calibration. The diagonal-first-return hypothesis of Theorem 90.1 does not cover this family. The preceding volume's §§23–26 already give the angular geometric-mean coefficient and a strict converse at the critical scale; those results and all existing manuscript bytes are retained.

The geometric-mean testing comparison is attributed to [Mosonyi–Szilágyi–Weiner, §IV.A, (IV.95)–(IV.97) and Lemma IV.1](https://arxiv.org/html/2011.04645v2#S4.SS1), and its weighted Kubo–Ando framework to [Frenkel–Mosonyi–Vrana–Weiner, arXiv:2503.13379v5, §§II, IV–V](https://arxiv.org/html/2503.13379v5). The mean and its abstract composite-testing use are not new claims here. The result below applies them to exactly calibrated, moving, two-coherent preparations in the original connected collar and on the original four-dimensional observed carrier. In particular the original null $\rho$ is preserved; no doubled or symmetrized null is substituted.

### 91.1. Literal physical preparations and a positive angular defect

Keep the reference and inverse branch of Proposition 2.1 of the [preceding volume](JACOBI_KMS_ACTIVE_LABEL_CUTOFF.md): inverse temperature one, a real zero-onsite connected Jacobi half-line with positive hopping $t$ except for $0<s<t$ on $(4,5)$, erasure of site $1$, observation on sites $1,2$, and four onsite plus first-two-bond preparation coordinates $W$. Write $E$ for retained inclusion, $O$ for observed inclusion, and

$$
\begin{aligned}
D_0&=f(H_0),& C_W&=f(H_0+W),& B_0&=E^*D_0E,\\
A_0&=g(D_0)E\,g(B_0)^{-1},&
R_W&=D_0+A_0(E^*C_WE-B_0)A_0^*,\\
f(x)&=(1+e^x)^{-1},&g(x)&=\sqrt{x(1-x)},&
\mathcal F(W)&=(O^*C_WO,O^*R_WO).
\end{aligned}
\tag{91.1}
$$

Here $W$ is understood as its collar-supported embedding. The same reference and retained space occur for both labels. Proposition 2.1 identifies (91.1) with the ordinary normal half-line Petz return, and gives the local analytic inverse of $\mathcal F$. Its finite fermionic formula retains the attribution to [Swingle–Wang, Eq. (7) and §III](https://arxiv.org/html/1811.04956v3#S1.E7). Work in one compact faithful neighborhood strictly inside this positive-bond inverse chart.

Choose $p<1/2$ sufficiently near, and distinct from, the reference symmetric-orbital occupation. Put

$$
\begin{gathered}
V=p(1-p),\quad \alpha=p^2,\quad\beta=(1-p)^2,
\quad\delta=\beta-\alpha>0,\\
\xi=\log(\beta/\alpha),\quad\theta=\log(p/(1-p)),
\quad\ell(y)=(1+e^{-y})^{-1}.
\end{gathered}
$$

Order the orbitals as $(H,L)=(u_-,u_+)$. Use the explicit Fock basis vacuum, $a_-^*|0\rangle$, $a_+^*|0\rangle$, $a_-^*a_+^*|0\rangle$, rather than assigning occupation digits from two different orbital orders. Then

$$
K=\operatorname{diag}(1-p,p),\qquad
\rho=\rho_K=\operatorname{diag}(V,\beta,\alpha,V).
\tag{91.2}
$$

This is the fixed basis reordering of the original $\operatorname{diag}(V,\alpha,\beta,V)$, not a change of null state. All operators and effects use that same reordering.

Choose sufficiently small fixed $a,b>0$, with $a<\xi$, so that both diagonal target pairs lie in the chart and

$$
I_1(a)=\log(1-p+pe^a)-pa
=I_2(b)=\log\!\bigl(1+2V(\cosh b-1)\bigr)=I>0.
\tag{91.3}
$$

For spectral occupation pairs in $(H,L)$ order set

$$
q_1(t)=(1-p,\ell(\theta+t)),\qquad
q_2(t)=(\ell(-\theta+t),\ell(\theta+t)).
$$

If $q=(q_H,q_L)$, write

$$
s_0=(1-q_H)(1-q_L),\quad s_2=q_Hq_L,\quad
B=q_H(1-q_L),\quad A=q_L(1-q_H).
$$

The middle log gaps of the two families are respectively $g_1(t)=\xi-t$ and $g_2(t)=\xi$. Define constants at the fixed limiting tilts by

$$
\begin{aligned}
u_1&=(\xi-a)/2,&u_2&=\xi/2,&H&=(u_1+u_2)/2,\\
w&=\frac{\sinh u_2}{\sinh u_1+\sinh u_2},&
w_0&=\frac{u_2}{u_1+u_2},&P&=4H(w-w_0),\\
Q&=2H(w_0-w^2)-2w(1-w)\sinh H\cosh H,\\
c&=3+\frac{2|Q|}{P},&\kappa&=\delta(Pc+Q).
\end{aligned}
\tag{91.4}
$$

Both $P$ and $\kappa$ are strictly positive. Indeed $u_2>u_1>0$ and $\sinh(u)/u$ strictly increases, so $w>w_0$. Also $Pc+Q=3P+2|Q|+Q\ge3P+|Q|>0$. The possibly large constant $c$ is fixed before taking the copy limit.

**Theorem 91.1 (Two physical coherent returns with exact entropy calibration).** Let $h_m\to0$ and $v_{j,m}\to0$. There are unique nearby positive tilts $t_{1,m}\to a$, $t_{2,m}\to b$ such that the actual preparations

$$
\begin{aligned}
\phi_{1,m}&=-ch_m,&\phi_{2,m}&=-(c-1)h_m,\\
L_{j,m}&=\operatorname{Rot}(\phi_{j,m})
               \operatorname{diag}q_j(t_{j,m})
               \operatorname{Rot}(\phi_{j,m})^{\mathsf T},\\
W_{j,m}&=\mathcal F^{-1}(K,L_{j,m}),&
\tau_{j,m}&=\rho_{L_{j,m}}
\end{aligned}
\tag{91.5}
$$

have common uncut Gibbs null $\rho$, ordinary Petz alternatives $\tau_{j,m}$, and exact centers $D_{j,m}=D(\rho\Vert\tau_{j,m})=I+v_{j,m}$. For the unnormalized midpoint mean $G_m=\tau_{1,m}\#\tau_{2,m}$,

$$
J_m:=\frac{D_{1,m}+D_{2,m}}2-D(\rho\Vert G_m)
=\kappa h_m^2(1+o(1)).
\tag{91.6}
$$

For all sufficiently small nonzero $h_m$, both alternatives fail to commute with $\rho$ and with one another. Both null-to-return angles are nonzero fixed multiples of $h_m$. The physical-site hopping expectations have nonzero limits, and all pre-deletion bonds are positive.

*Proof.* The actual quasi-free density of any two-mode symbol is

$$
\rho_L=\det(I-L)\ \oplus\ [L-\det(L)I_2]\ \oplus\ \det L.
\tag{91.7}
$$

Thus each density in (91.5) is $s_{0,j}\oplus M_j\oplus s_{2,j}$ with
$M_j=\operatorname{Rot}(\phi_j)\operatorname{diag}(B_j,A_j)\operatorname{Rot}(\phi_j)^{\mathsf T}$. It has trace one, and no scalar sector is omitted. Since $t_j\to(a,b)$ and $h\to0$, both targets eventually lie in the same compact chart. Applying its inverse realizes the prescribed pair of Gibbs and returned symbols with one actual initial Hamiltonian per label; prescribing $L_j$ does not change the recovery map.

Rotation invariance of the eigenvalues and scalar sectors gives the exact full-density entropies

$$
\begin{aligned}
E_1(t,h)&=I_1(t)+\delta(\xi-t)\sin^2(ch),\\
E_2(t,h)&=I_2(t)+\delta\xi\sin^2((c-1)h).
\end{aligned}
\tag{91.8}
$$

The log expectation changes by $-\delta g_j\sin^2\phi_j$. Both $I_j'$ are positive at $a,b$, and $\partial_tE_1=I_1'(t)-\delta\sin^2(ch)$ stays positive nearby. The implicit function theorem gives the exact equations $E_j(t_{j,m},h_m)=I+v_{j,m}$ and displacement

$$
\max_j|t_{j,m}-t_{j,*}|=O(h_m^2+\max_j|v_{j,m}|),
\qquad(t_{1,*},t_{2,*})=(a,b).
\tag{91.9}
$$

These equations, not a finite Taylor compensation, define the preparations.

For completeness the coefficient in (91.6) is the coefficient already derived in preceding-volume §25. Scalar logs of $G$ average exactly, and $\det(M_1\#M_2)=\sqrt{\det M_1\det M_2}$, so the middle log defect is traceless and

$$
J=\operatorname{Tr}\rho\!\left(\log G-rac{\log\tau_1+\log\tau_2}{2}\right)
=\delta\left(\log(M_1\#M_2)-\frac{\log M_1+\log M_2}{2}\right)_{HH}.
$$

Divide $M_j$ by $\sqrt{\det M_j}$. For determinant-one positive $2\times2$ matrices $X,Y$, Cayley–Hamilton gives

$$
X\#Y=\frac{X+Y}{\sqrt{\det(X+Y)}}.
\tag{91.10}
$$

Indeed for $C=X^{-1/2}YX^{-1/2}$, $\det C=1$ and $C^{1/2}=(I+C)/\sqrt{2+\operatorname{Tr}C}$. The removed scalar factors cancel in the log defect.

Rotate the first high orbital to zero; put $\omega=\phi_2-\phi_1$ and $\zeta=-\phi_1$. The traceless vectors of the determinant-one summands have lengths $\sinh u_1,\sinh u_2$ and doubled angles $0,2\omega$. Their sum has doubled angle $2w\omega+O(\omega^3)$. Its determinant-normalized mean has positive log eigenvalue

$$
H-2w(1-w)\sinh H\cosh H\,\omega^2+O(\omega^4).
$$

Taking its high-null expectation and subtracting $[u_1\cos(2\zeta)+u_2\cos(2\zeta-2\omega)]/2$ gives

$$
P\zeta\omega+Q\omega^2+O((|\zeta|+|\omega|)^4).
\tag{91.11}
$$

The pure $\zeta^2$ term cancels. Analyticity and simultaneous angle reversal give the uniform fourth-order remainder near the positive limiting gaps. In (91.5), $\zeta=ch$, $\omega=h$, hence

$$
J_m=\kappa h_m^2+
O\!\left(h_m^4+\max_j|t_{j,m}-t_{j,*}|h_m^2\right),
$$

which proves (91.6). The null angle zero lies outside the interval between the two leading returned angles. This nonbracketing position and the unequal positive gaps produce the positive sign; no such sign is asserted for every geometry.

The operator norms of the commutators are

$$
\begin{aligned}
\|[\tau_1,\tau_2]\|&=	frac12(B_1-A_1)(B_2-A_2)|\sin(2h)|,\\
\|[\rho,\tau_j]\|&=	frac12\delta(B_j-A_j)|\sin(2\phi_j)|.
\end{aligned}
\tag{91.12}
$$

Their leading coefficients are nonzero. The limiting orbital gaps are nonzero, so the site hopping covariances in the original two sites are nonzero. Gauge-invariant product states have zero such hopping expectation. Positive bonds and faithfulness persist inside the fixed inverse neighborhood. $\square$

### 91.2. Separate budgets and a converse for all collective effects

For positive definite $r,S$ with $\operatorname{Tr}r=1$, use $D(r\Vert S)=\operatorname{Tr}r(\log r-\log S)$ even when $S$ has trace below one. Set $V(r,S)=\operatorname{Tr}r(\log r-\log S-D(r\Vert S)I)^2$. No normalization of $G_m$ is made.

**Lemma 91.2 (Weighted comparison and finite-row spectral converse).** Suppose $0\le T\le I$ on the full $4^m$-dimensional carrier and

$$
\operatorname{Tr}T\tau_{j,m}^{\otimes m}\le e^{-R_j},\qquad j=1,2.
\tag{91.13}
$$

Then $\operatorname{Tr}TG_m^{\otimes m}\le e^{-\bar R}$, where $\bar R=(R_1+R_2)/2$. If $V_*$ bounds $V(\rho,G_m)$ and $d=\bar R-mD(\rho\Vert G_m)>0$, every such effect has rejection $\alpha=\operatorname{Tr}\rho^{\otimes m}(I-T)$ satisfying

$$
\alpha\ge
\left[\sqrt{\left(1-\frac{4mV_*}{d^2}\right)_+}-e^{-d/4}\right]_+^2.
\tag{91.14}
$$

At every fixed $0<\varepsilon<1$, the necessary halfspace for $\alpha\le\varepsilon$ is

$$
\bar R\le mD(\rho\Vert G_m)
+\sqrt{mV(\rho,G_m)}\,q_\varepsilon
+O_\varepsilon(\log(m+1)),\qquad q_\varepsilon=\Phi^{-1}(\varepsilon).
\tag{91.15}
$$

*Proof.* The literature-attested weighted mean $A\#_\lambda B=A^{1/2}(A^{-1/2}BA^{-1/2})^\lambda A^{1/2}$ is tensor multiplicative, positively homogeneous with weights $(1-\lambda,\lambda)$ and bounded by $(1-\lambda)A+\lambda B$. Consequently the two original inequalities imply, for every $0\le\lambda\le1$,

$$
\operatorname{Tr}T(\tau_{1,m}\#_\lambda\tau_{2,m})^{\otimes m}
\le e^{-[(1-\lambda)R_1+\lambda R_2]}.
\tag{91.16}
$$

Apply the arithmetic bound to $e^{R_1}\tau_1^{\otimes m}$ and $e^{R_2}\tau_2^{\otimes m}$; taking its trace against $T$ gives at most one. The case $\lambda=1/2$ is the claimed midpoint cost. This retains the separate exponential weights exactly. It neither restricts $T$ to commute with a state nor replaces the physical budgets by a single assumed mixture constraint.

Let $(r_a,|a\rangle)$ and $(s_b,|b\rangle)$ be spectral pairs of $r,S$. The masses $r_a|\langle a,b\rangle|^2$ form a probability law on $\log(r_a/s_b)$ even if $\operatorname{Tr}S<1$. Its mean and variance are exactly $D(r\Vert S)$ and $V(r,S)$, by expanding both moments. Under tensor powers its variable $L_m$ is an independent sum within each row.

If $\operatorname{Tr}S^{\otimes m}T\le e^{-R}$, split each overlap on $\{L_m\le R-g\}$ into its $I-T$ and $T$ parts. The weighted $\ell^2$ triangle inequality, $(I-T)^2\le I-T$, $T^2\le T$, and $r_a\le e^{R-g}s_b$ there give

$$
\sqrt{\Pr\{L_m\le R-g\}}
\le\sqrt{\operatorname{Tr}r^{\otimes m}(I-T)}+e^{-g/2}.
\tag{91.17}
$$

Using $r=\rho$, $S=G_m$, $R=\bar R$, $g=d/2$ and Chebyshev proves (91.14). Uniform faithfulness bounds all log-eigenvalue ratios and third centered moments. The variance has the positive limit computed below. Berry–Esseen in (91.17), with $g=2\log(m+1)$, and inversion near the fixed interior Gaussian quantile prove (91.15). $\square$

**Theorem 91.3 (Exact-center risk one under the original common cutoff).** Suppose

$$
h_m\to0,\qquad \sqrt m\,h_m^2\to\infty.
\tag{91.18}
$$

For any bounded threshold displacements $x_{1,m},x_{2,m}$, the infimum rejection under (91.13) with $R_j=mD_{j,m}+\sqrt m\,x_{j,m}$ tends to one. This infimum is over every collective effect. Each binary optimum at its own threshold, in contrast, tends to $\Phi(x_j/\sigma_j)$ whenever $x_{j,m}\to x_j$, where

$$
\Sigma=V\begin{pmatrix}a^2&ab\\ab&2b^2\end{pmatrix},\qquad
\sigma_1=a\sqrt V,\quad\sigma_2=b\sqrt{2V},\qquad
\sigma_G^2=\frac{\Sigma_{11}+2\Sigma_{12}+\Sigma_{22}}4>0.
\tag{91.19}
$$

Delete exactly the same bond $(N_m,N_m+1)$ in the reference and both actual input Hamiltonians (91.5), and form ordinary Petz from that cut reference and its actual retained compression. Let $\widehat\rho_{k,m}$ be both actual cut Gibbs nulls and $\widehat\tau_{j,m}$ both actual cut returns. If the original uniform cutoff error satisfies

$$
B_m=B_{\mathrm{cut},m}=o(m^{-1/2}),
\tag{91.20}
$$

the same risk-one conclusion holds for

$$
\widehat\pi_m(R_1,R_2)=
\inf_{\substack{0\le T\le I\\
\operatorname{Tr}T\widehat\tau_{j,m}^{\otimes m}\le e^{-R_j},\ j=1,2}}
\max_{k=1,2}\operatorname{Tr}\widehat\rho_{k,m}^{\otimes m}(I-T).
\tag{91.21}
$$

It also holds with each threshold centered at any selected exact cut entropy $U_{kj,m}=D(\widehat\rho_{k,m}\Vert\widehat\tau_{j,m})$, including $U_{jj,m}$ and $\min_kU_{kj,m}$. Every actual cut null separately has rejection tending to one uniformly over feasible effects.

*Proof.* In the uncut problem the exact deficit in Lemma 91.2 is

$$
d=mJ_m+\frac{\sqrt m}{2}(x_{1,m}+x_{2,m}).
\tag{91.22}
$$

By (91.6) and (91.18), $d/\sqrt m\to\infty$, so (91.14) forces rejection to one, uniformly on bounded displacement sets. The zero effect is feasible, giving the matching upper bound one. In particular the acceptance is at most $O((mh_m^4)^{-1})+2e^{-c_0mh_m^2}$ for a fixed $c_0>0$ on these sets.

At zero angle the centered eigenvalue scores are $-a(X_+-p)$ and $-b(X_++X_--1)$ under the independent original orbital occupations. This gives (91.19), and continuity yields $V(\rho,G_m)\to\sigma_G^2$ and $V(\rho,\tau_{j,m})\to\sigma_j^2$.

The binary direct construction is the one of [Ke Li, §3.2 and Theorem 5](https://arxiv.org/abs/1208.1400v3), already used in preceding-volume §12. Explicitly, for the tensor null eigenpairs $(r_a,|a\rangle)$ put $P_a=\mathbf1\{S^{\otimes m}\le r_ae^{-R}\}$ and let $T$ project onto the span of $P_a|a\rangle$. Ordering $r_a$ increasingly makes the ranges nested. Gram–Schmidt adds at most one vector of $S^{\otimes m}$ expectation $r_ae^{-R}$ for each $a$, so the total cost is at most $e^{-R}$. Since the span contains each $P_a|a\rangle$, rejection is at most $\Pr\{L_m<R\}$. Together with (91.17) and uniform Berry–Esseen this gives the rowwise binary limit and

$$
H_{j,\mathrm{bin},m}(\varepsilon)
=mD_{j,m}+\sqrt m\,\sigma_jq_\varepsilon+o(\sqrt m).
\tag{91.23}
$$

For cutting, the uniform estimates of preceding-volume §§5,13 and Theorem 87.5 give one-copy density errors $O(B_m)$ on our compact chart, with $B_m\le C_0e^{-c_0(N_m-4)}$. The cut matrices are the actual outputs of (91.1) with its cut reference factors. Define at their exact values

$$
\widehat G_m=\widehat\tau_{1,m}\#\widehat\tau_{2,m},\qquad
\widehat J_{k,m}=rac{U_{k1,m}+U_{k2,m}}2
-D(\widehat\rho_{k,m}\Vert\widehat G_m).
\tag{91.24}
$$

Faithful log and mean calculus is locally Lipschitz, so uniformly in $k,j$,

$$
\begin{aligned}
U_{kj,m}&=D_{j,m}+O(B_m),\\
D(\widehat\rho_{k,m}\Vert\widehat G_m)&=D(\rho\Vert G_m)+O(B_m),\\
\widehat J_{k,m}&=J_m+O(B_m)=\kappa h_m^2(1+o(1)).
\end{aligned}
\tag{91.25}
$$

The last equality uses $B_m/h_m^2=(\sqrt m B_m)/(\sqrt m h_m^2)\to0$. Apply the weighted comparison and spectral converse directly to these actual cut matrices, once for each actual null. Its deficit is (91.22) plus $O(mB_m)=o(\sqrt m)$. The variances stay bounded and tend to (91.19). This proves the stated conclusion for both actual nulls and for all listed exact cut centers. A necessary cut halfspace at worst rejection at most $\varepsilon$ is, for each $k$,

$$
\bar R\le mD(\widehat\rho_{k,m}\Vert\widehat G_m)
+\sqrt{mV(\widehat\rho_{k,m},\widehat G_m)}\,q_\varepsilon
+O_\varepsilon(\log(m+1)).
\tag{91.26}
$$

For the binary achievable coefficient, positivity and the density errors imply the one-copy orders $e^{-CB_m}\tau_{j,m}\le\widehat\tau_{j,m}\le e^{CB_m}\tau_{j,m}$. Tensoring gives threshold shifts $CmB_m=o(\sqrt m)$. Each cut null has relative entropy $D(\widehat\rho_{k,m}\Vert\rho)=O(B_m^2)$: its linear variation vanishes on trace-one perturbations. Tensorization and Pinsker bound the risk change for every effect, for each $k$, by $C\sqrt m B_m=o(1)$. Bracketing the target level by $\varepsilon\pm\eta$ and then $\eta\downarrow0$ gives

$$
\widehat H_{j,\mathrm{bin},m}(\varepsilon)
=mD_{j,m}+\sqrt m\,\sigma_jq_\varepsilon+o(\sqrt m),
\tag{91.27}
$$

where the binary problem retains both actual cut nulls and only alternative $j$. Any listed exact cut center can replace $D_{j,m}$ here. This argument uses $\sqrt m B_m=o(1)$, not $mB_m=o(1)$. Neither equal cut nulls nor exact cut Schur symmetry is assumed. Also $B_m=o(|h_m|)$ under (91.18)–(91.20), so all order-$h_m$ commutators in (91.12) survive cutting, for either actual null. Nonproductness and positive pre-deletion bonds persist. $\square$

For exact zero displacements, each marginal risk tends to $1/2$. A putative two-score Gaussian union law with covariance (91.19) would give $3/4-\arcsin(1/\sqrt2)/(2\pi)=5/8$; the actual compound risk tends to one. This is an existence obstruction for the specified nonbracketing family, not a claim about all two-coherent or bracketing families.

### 91.3. An actual occupation PVM and the order of the exponent loss

Let $\widehat H_{\mathrm{comp},m}(\varepsilon)=\sup\{R:\widehat\pi_m(R,R)\le\varepsilon\}$, and use the analogous one-alternative definition in (91.27).

**Proposition 91.4 (A feasible physical PVM and loss of order $mh_m^2$).** Measure the occupations of the fixed physical orbitals $u_-,u_+$ on each actual observed copy. Let $P_{k,m}(w)=(\widehat\rho_{k,m})_{ww}$, $Q_{j,m}(w)=(\widehat\tau_{j,m})_{ww}$ on all four outcomes of (91.7), and put

$$
\mu_{kj,m}=D(P_{k,m}\Vert Q_{j,m}),\qquad
\mu_{*,m}=\min_{k,j}\mu_{kj,m}.
$$

For a common variance bound $V_{\mathrm{diag}}$ on the four classical scores, the single diagonal projection accepting on

$$
\bigcup_{k=1,2}\ \bigcap_{j=1,2}
\left\{\sum_{\nu=1}^m\log\frac{P_{k,m}(w_\nu)}{Q_{j,m}(w_\nu)}
\ge R+\log2\right\}
\tag{91.28}
$$

has both actual quantum alternative costs at most $e^{-R}$, and worst actual null rejection at most $\varepsilon$ at

$$
R=m\mu_{*,m}-\sqrt{2mV_{\mathrm{diag}}/\varepsilon}-\log2.
\tag{91.29}
$$

If the exact roots have $v_{j,m}=O(m^{-1/2})$, then for a finite constant $C$,

$$
\begin{aligned}
mI-Cmh_m^2-O_\varepsilon(\sqrt m)
&\le\widehat H_{\mathrm{comp},m}(\varepsilon)\\
&\le m\left(\frac{D_{1,m}+D_{2,m}}2-J_m\right)
+\sqrt m\,\sigma_Gq_\varepsilon+o(\sqrt m),
\end{aligned}
\tag{91.30}
$$

and consequently

$$
0<\kappa\le\liminf_m
\frac{mI-\widehat H_{\mathrm{comp},m}(\varepsilon)}{mh_m^2}
\le\limsup_m
\frac{mI-\widehat H_{\mathrm{comp},m}(\varepsilon)}{mh_m^2}
\le C<\infty.
\tag{91.31}
$$

Deleting either alternative constraint, while retaining both actual cut nulls, improves the exponent by $\Theta(mh_m^2)$.

*Proof.* On branch $k$, each accepted word satisfies $P_{k,m}^{\otimes m}\ge e^{R+\log2}Q_{j,m}^{\otimes m}$. Change of measure bounds that branch's $Q_j^{\otimes m}$ mass by $e^{-R}/2$ for each $j$. The union of two branches costs at most $e^{-R}$ against either actual alternative. A diagonal projection has these exact quantum traces even for nondiagonal densities. This is a physical PVM on the original two observed modes, not a measurement of simultaneous quantum log likelihoods.

Under actual null $k$, failure of its own branch lies in the union of the two score lower tails. At (91.29) each is at least $\sqrt{2mV_{\mathrm{diag}}/\varepsilon}$ below its mean. Chebyshev and the union bound give worst rejection at most $\varepsilon$. All four probabilities have a uniform positive floor, so the common variance bound exists.

For the uncut diagonal law $P=\operatorname{diag}\rho$, pinching data processing and faithful even-angle calculus give, uniformly on the chart,

$$
0\le D_{j,m}-D(P\Vert\operatorname{diag}\tau_{j,m})\le Ch_m^2.
$$

The upper bound follows from bounded second derivatives; the difference vanishes with its first angle derivative at zero. Smooth classical entropy and the actual cut errors imply

$$
\mu_{*,m}\ge\min_jD_{j,m}-Ch_m^2-CB_m.
$$

This and (91.29) prove the lower bound in (91.30). For the upper bound use (91.26), (91.25) and convergence of the actual comparison variance. The exact $D_{j,m}$ and exact $J_m$ remain inside the term multiplied by $m$. In particular replacing $J_m$ by $\kappa h_m^2$ is justified only with relative $o(1)$ error on the $mh_m^2$ scale; it need not have $o(\sqrt m)$ error when $\sqrt m h_m^4$ diverges. Equations (91.6), (91.18) and $v_j=O(m^{-1/2})$ give (91.31). Both binary exponents in (91.27) equal $mI+O(\sqrt m)$; comparison with both sides of (91.30) proves the stated deletion gains. No sharp equality of the constants in (91.31) is claimed. $\square$

**Corollary 91.5 (Alternating unique worst binary label).** Fix $0<\varepsilon<1$ and $\eta>0$. Put $(d_{1,m},d_{2,m})=(-\eta,\eta)$ on even rows and $(\eta,-\eta)$ on odd rows. In the exact equations (91.8) use

$$
v_{j,m}=\frac{d_{j,m}-\sigma_jq_\varepsilon}{\sqrt m}.
\tag{91.32}
$$

For every sequence (91.18), with the same common cutoff (91.20),

$$
\widehat H_{j,\mathrm{bin},m}(\varepsilon)
=mI+\sqrt m\,d_{j,m}+o(\sqrt m),\qquad
\frac{\widehat H_{\mathrm{comp},m}(\varepsilon)-mI}{\sqrt m}
\longrightarrow-\infty.
\tag{91.33}
$$

Thus eventually the unique worse binary label is $1$ on even rows and $2$ on odd rows, with normalized gap $2\eta$. Following this marginal label does not remove the compound loss; both constraints remain essential.

*Proof.* Equation (91.27) with the exact roots (91.32) gives the binary expansions. Proposition 91.4 gives the divergent negative compound correction because $\sqrt m h_m^2\to\infty$. For example $h_m=H_0m^{-1/10}$ works for every fixed $H_0>0$, eventually in the chart. At common threshold $mI+\sqrt m\,x$, on each parity the binary risk tends to

$$
\Phi\!\left(\frac{x-d_{j,m}}{\sigma_j}+q_\varepsilon\right),
\tag{91.34}
$$

with $d_{j,m}$ interpreted as its value on that parity. The standardized divisor $\sigma_j$ is necessary. The compound risk tends to one since these common thresholds differ from both exact individual centers by bounded normalized displacements. $\square$

**Corollary 91.6 (Switching with a diverging marginal gap).** Put $r_m=|h_m|m^{-1/4}$. On even rows take $(s_{1,m},s_{2,m})=(-1,1)$ and on odd rows take $(1,-1)$. In (91.8) take $v_{j,m}=s_{j,m}r_m-\sigma_jq_\varepsilon/\sqrt m$. Under (91.18) and (91.20), the binary exponents are $m(I+s_{j,m}r_m)+o(\sqrt m)$. On each parity, at common threshold $m(I-r_m)+\sqrt m\,x$, the active binary rejection tends to $\Phi(q_\varepsilon+x/\sigma_{\mathrm{active}})$ and the other binary rejection tends to zero. The compound rejection tends to one. Removing either constraint increases the exponent at level $\varepsilon$ by order $mh_m^2$.

*Proof.* We have $\sqrt m\,r_m=(\sqrt m\,h_m^2)^{1/2}\to\infty$ and $r_m=o(h_m^2)$. Equation (91.27) gives the two binary exponents. The active binary probability has a bounded displacement from its exact entropy center, so (91.19) and the same-cut comparison give the stated limit. The inactive displacement tends to $-\infty$ in units of $\sqrt m$. Monotonicity of optimal rejection and the binary limit at every fixed displacement give convergence to zero. The geometric-mean deficit for the compound test is $m(J_m-r_m)+O(\sqrt m)$, with cutoff perturbation $O(mB_m)=o(\sqrt m)$. Equations (91.6) and (91.16) give compound rejection tending to one. At fixed level $\varepsilon$, the comparison bound (91.26) puts the compound exponent below $mI-mJ_m+O(\sqrt m)$. The attainable bound (91.29) gives the lower bound $mI-O(mh_m^2)$, using $r_m=o(h_m^2)$. Either surviving binary exponent is $mI+o(mh_m^2)$, proving the deletion gains. $\square$

### 91.4. Attribution, supersession check, replay and scope

The connected collar, physical inverse, ordinary half-line Petz identification, scalar-sector Fock map and uniform common-cut estimates come from preceding-volume Proposition 2.1 and §§5,12–13,23–26, and this continuation's §§87,89–90. The middle mean/log coefficient (91.11) is specifically the inherited coefficient of preceding-volume §25, also developed for weighted means in [adaptive-shell §§91–95](JACOBI_KMS_ADAPTIVE_SPIN_SHELLS.md). The numerical and analytic extension here is the exact-entropy-calibrated two-coherent triangular physical family, its risk-one consequence under separate budgets, its actual occupation-PVM bound, and its alternating marginal comparison. It does not replace the older critical-angle theorem or claim to discover noncommutative composite-testing gaps.

The independent 10 December 2026 literature check read the primary records and relevant text of Mosonyi–Szilágyi–Weiner arXiv:2011.04645v2 (IEEE Transactions on Information Theory 68(2), 1032–1067, 2022, DOI `10.1109/TIT.2021.3125683`) and Frenkel–Mosonyi–Vrana–Weiner arXiv:2503.13379v5, revised 6 October 2026. The latter develops comparison operators, weighted Kubo–Ando means and their maximality, strengthening the abstract framework. These ingredients are fully attributed. Theorem IV.3 of the former uses a doubled, symmetrized construction to enforce a tie; (91.8) instead realizes the exact tie on the unchanged original $\rho$ with literal collar preparations. Neither general result by itself specifies the physical chart, the moving $mh_m^2$ loss, or the original two-actual-null cutoff conclusion proved here.

The same check revisited [Gao, arXiv:2610.02134v1, Assumption 1.1 and Theorem 1.2](https://arxiv.org/html/2610.02134v1), whose primary record listed only v1. It is a regularized first-order theorem with ordered tensor-product stability. Even for fixed distinct alternatives $A,B$, the whole-power hulls fail that stability: $A\otimes B$ has different marginals, whereas every element of $\operatorname{conv}\{A^{\otimes2},B^{\otimes2}\}$ has equal marginals. Convexifying one-copy labels and allowing their products would change this experiment. [Berta–Brandão–Hirche, Theorem 1.1](https://arxiv.org/html/1709.07268v2) concerns its fixed closed convex families and first-order regularization. [Tomamichel–Hayashi, Theorem 12 and Axiom 5](https://arxiv.org/html/1511.04874v3) is classical and assumes the specified unique interior minimizing parameter near order one, unlike the tied limiting labels here. [Datta–Pautrat–Rouzé](https://arxiv.org/html/1510.04682v4) and [Pautrat–Wang](https://arxiv.org/html/2010.02177v3) supply binary analytic or modular bounds, rather than a joint law for the present alternatives.

A bounded recent arXiv composite-testing search also surfaced [A Quantum Method of Types, arXiv:2606.27442v3](https://arxiv.org/html/2606.27442v3) and [Generalized quantum Stein's lemma for mixed sources, arXiv:2605.20776v1](https://arxiv.org/html/2605.20776v1). Their checked empirical-operator/large-deviation and fixed mixed-source first-order statements do not assert the present physical triangular result. A fixed mixture of nulls is also a different risk from the maximum over both actual cut nulls in (91.21). This is a scoped supersession check, not an exhaustive novelty certificate or a worldwide priority claim.

The packed/local object overlap search used the pinned Theory blobs, including all three Jacobi manuscripts, and main-library quantum blobs at observed revision `49f651c846c06167d4104b1534a027e254ff5d7d`, with lazy fetching and optional Git locks disabled. Nearby inspected interfaces include `ReferencePetzChannel`, `PetzCoreTraceStability`, `PetzModularFrequencyQuantization`, `SupportAwareRelativeEntropy`, Hiai `GeometricMeanOrder` and `PsiMeanTraceConcavity`, together with Mathlib's scalar CLT and Gaussian-distribution modules at manifest Mathlib revision `56a005855ea17e0b0958f73ec801ae140b0a1679`. The located results supply finite-channel, trace-log, spectral-mass and genuine mean ingredients; the bounded search located no formal theorem of the calibrated JC conclusion. Existing library overlap is retained as provenance, not counted as a new formalization.

The supplied `proof.txt` and `replay.py` were independently reviewed without changing them. The replay was rerun with existing Python 3.12.13, NumPy 2.5.4, SciPy and mpmath 1.3.0, one BLAS thread, and exited zero; its rerun output is byte-identical to the supplied output. It checks the full-Fock exact roots and mean defect, nonzero commutators, spectral-law moments, tensor identities and dense complex effects through dimension $4^3$, and a finite connected same-reference Jacobi Gibbs/Petz example. Its actual $m=48$ common-cut occupation PVM has null acceptances about $1.84\cdot10^{-7}$ and $6.71\cdot10^{-7}$; that checks feasibility and all multinomial weights, not useful finite-sample power. The illustrative $p=2/5,a=1/5$ algebra point is not a certified physical-chart radius.

An additional independent 90-digit audit computes the full $4\times4$ mean by spectral functional calculus rather than the determinant-one shortcut. At three illustrative occupations it verifies exact entropy roots, the positive $J/h^2$ coefficient, trace normalization, the zero-angle control, and the explicit CAR occupation expectations in the reordered basis. A separate dense-pair check verifies the Li span construction and the spectral converse with a subnormalized comparator. The physical inverse-chart existence and all asymptotic conclusions rest on the analytic arguments above, not those finite samples. The draft makes explicit the Fock basis and the standardized Gaussian argument (91.34), resolving the supplied proof's abbreviated notation without changing its mathematical target.

The coefficient inside (91.31), the mixture spectral law for general nonbracketing pairs, and the limit at fixed positive coherence remain open. The proofs above and the accompanying replays are the basis for the statements in this section.

## 追加锚（本行以下为增补区）

## 92. Sharp causal single-copy loss and a strict collective improvement

Continue §91 at Theory revision `acf968f672cecf7b679d27e54b9b0148b909a307`. For its two-coherent physical family, with the constant specified below fixed before the array, the exact causal single-copy coefficient can be evaluated. One explicit collective particle-pattern/Schur/number PVM has a strictly smaller loss coefficient. This evaluates the entire causal class, while providing an attainable bound for unrestricted collective measurements.

### 92.1. Physical family and coefficients

Keep the connected real half-line reference, erasure of site $1$, observation on sites $1,2$, six preparation coordinates, ordinary Petz map and compact faithful inverse chart $\mathcal F$ of (91.1). Use exactly the reordered original null and full Fock carrier of (91.2), (91.7):

$$
\rho=\operatorname{diag}(V,\beta,\alpha,V),\quad
V=p(1-p),\quad\alpha=p^2,\quad\beta=(1-p)^2,\quad
\delta=\beta-\alpha>0,\quad\xi=\log(\beta/\alpha).
$$

The basis is vacuum, high single, low single, double. Fix the sufficiently small positive $a,b$ of (91.3), with $a<\xi$ and $I_1(a)=I_2(b)=I$. Define

$$
\begin{aligned}
K_1&=\beta+\alpha-\alpha e^a-\beta e^{-a},&
A&=\delta(\xi-a)-K_1,&r_*&=\sqrt{A/(\delta\xi)}.
\end{aligned}
\tag{92.1}
$$

Here $0<A<\delta\xi$, as proved below. Fix once and for all

$$
c>\max\{2,(1-r_*)^{-1},3+2|Q|/P\},
\tag{92.2}
$$

where $P,Q$ are (91.4). This retains §91's positive geometric-mean defect. It is a choice of family before taking limits; no conclusion for an arbitrary previously fixed smaller $c$ is implicit.

Let $h=h_m\to0$, $K_m=\sqrt m\,h_m^2\to\infty$, and $v_{j,m}=o(h_m^2)$. Set $s_1=c$, $s_2=c-1$, $\phi_j=-s_jh$, and choose the actual tilts by the exact equations

$$
\begin{aligned}
D(\rho\Vert\tau_{1,m})&=I_1(t_{1,m})+\delta(\xi-t_{1,m})\sin^2(ch)=I+v_{1,m},\\
D(\rho\Vert\tau_{2,m})&=I_2(t_{2,m})+\delta\xi\sin^2((c-1)h)=I+v_{2,m}.
\end{aligned}
\tag{92.3}
$$

As in (91.5), with $\theta=\log(p/(1-p))$ and $\ell(x)=(1+e^{-x})^{-1}$, these are literal collar preparations

$$
q_1(t)=(1-p,\ell(\theta+t)),\quad
q_2(t)=(\ell(-\theta+t),\ell(\theta+t)),\quad
L_j=\operatorname{Rot}(\phi_j)\operatorname{diag}q_j(t_j)\operatorname{Rot}(\phi_j)^{\mathsf T},
\quad W_j=\mathcal F^{-1}(K,L_j),\quad K=\operatorname{diag}(1-p,p).
$$

Write $\tau_j=u_j\oplus M_j\oplus w_j$, $M_j=\operatorname{Rot}(\phi_j)\operatorname{diag}(B_j,A_j)\operatorname{Rot}(\phi_j)^{\mathsf T}$. With $Z_1(t)=1-p+pe^t$, $Z_2(t)=1+2V(\cosh t-1)$, their unrotated full Fock masses are

$$
(u_1,B_1,A_1,w_1)=(V,\beta,\alpha e^{t_1},Ve^{t_1})/Z_1(t_1),\quad
(u_2,B_2,A_2,w_2)=(Ve^{-t_2},\beta,\alpha,Ve^{t_2})/Z_2(t_2).
\tag{92.4}
$$

In particular $g_1(t)=\log(B_1/A_1)=\xi-t$ and $g_2(t)=\xi$ identically, including at the moving tilts. The implicit function theorem in (92.3) gives $t_j-t_{j,*}=O(h^2+|v_j|)$, $(t_{1,*},t_{2,*})=(a,b)$, since $I_j'(t_{j,*})>0$. The family remains in the original compact chart. Both null-return commutators and the mutual return commutator have nonzero order-$|h|$ terms, as in (91.12); positive pre-cut bonds and physical-site nonproductness persist.

A causal single-copy protocol chooses any POVM on the next copy from the previous classical record and private randomness, and retains no quantum system across copies. Classical memory, ancillary systems local to one copy, outcome cardinalities, stopping and final randomized decisions are unrestricted. Assume measurable conditional probability kernels; standard Borel outcome spaces suffice. Let $H_m^{\rm causal}(\varepsilon)$ be the supremum common $R$ attainable with null rejection at most $\varepsilon$ and each alternative acceptance at most $e^{-R}$; define $H_m^{\rm all}$ by allowing all collective effects. For a cut use the maximum rejection over both actual cut Gibbs nulls and both actual cut Petz costs.

**Theorem 92.1.** For every fixed $0<\varepsilon<1$, both uncut and under the original common cut with $B_m=o(m^{-1/2})$,

$$
\begin{aligned}
H_m^{\rm causal}(\varepsilon)&=mI-\kappa_2mh_m^2+o(mh_m^2),&
\kappa_2&=\delta\xi(c-1)^2,\\
H_m^{\rm all}(\varepsilon)&\ge mI-\kappa_{\rm spin}mh_m^2+o(mh_m^2),&
0&<\kappa_{\rm spin}<\kappa_2,\\
\kappa_{\rm spin}&=\max_{j=1,2}\delta(g_j-1+e^{-g_j})s_j^2,&
(g_1,g_2)&=(\xi-a,\xi).
\end{aligned}
\tag{92.5}
$$

The lower bound is realized by one sequence of common collective accepting projections. It does not identify the optimal unrestricted collective coefficient. Exact tuning with $v_j=0$, bounded $\sqrt m$-scale center drifts, and §91's switching drifts $o(h_m^2)$ all satisfy the hypotheses. Arbitrary drifts merely tending to zero need not permit the center $mI$ in (92.5).

### 92.2. Uniform inequalities for arbitrary one-copy POVMs

All states are gauge invariant. Refining any POVM by particle sector reproduces the original outcome statistics on forgetting the sector, and therefore reproduces any causal protocol. Dominate a refined POVM by its trace measure. In the middle sector its positive matrix density is

$$
E_y=\begin{pmatrix}a_y&z_y\\\overline z_y&b_y\end{pmatrix},\quad
|z_y|^2\le a_yb_y,\quad
\int a_y=\int b_y=1,\quad\int z_y=0,\qquad
M(E)=\int\frac{a_yb_y}{a_y+b_y}\in[0,1/2],
\tag{92.6}
$$

with $0/0=0$. Integrals include general outcome spaces and complex effects. Write $d_j(E)=D(P_\rho^E\Vert P_{\tau_j}^E)$ including both scalar sectors. Uniform constants $k>0,C$ give

$$
\begin{aligned}
d_1(E)&\le I+v_1-kM(E)+C|h|,\\
d_2(E)&\le I+v_2-\delta\xi\sin^2((c-1)h)
                  +C\{h^2M(E)+h^4\}.
\end{aligned}
\tag{92.7}
$$

For the first inequality, first set the rotation to zero at the actual $t=t_1$. Put $p_y=\beta a_y+\alpha b_y$, $\lambda_y=\beta a_y/p_y$, $u=1/Z_1(t)$ and $v=e^t/Z_1(t)$. The exact entropy lost by merging the two middle coordinates is

$$
p_y[\log(\lambda_yu+(1-\lambda_y)v)-\lambda_y\log u-(1-\lambda_y)\log v]
\ge\frac{\alpha}{2}(1-e^{-t})^2\frac{a_yb_y}{a_y+b_y}.
\tag{92.8}
$$

Indeed $(-\log)''\ge1/v^2$ on $[u,v]$ and $p_y\lambda_y(1-\lambda_y)=\alpha\beta a_yb_y/p_y\ge\alpha a_yb_y/(a_y+b_y)$. Thus $d_1(E;t,0)\le I_1(t)-kM(E)$ with $k=\alpha(1-e^{-a/2})^2/2$ eventually. A uniform eigenvalue floor makes the change of every nonzero effect's log denominator $O(|h|)$ under rotation, uniformly over its size and direction. Integrate against its null probability and use (92.3) to prove the first line of (92.7).

For the second, (92.4) gives $M_2=Z_2(t_2)^{-1}\operatorname{Rot}(\phi_2)\operatorname{diag}(\beta,\alpha)\operatorname{Rot}(\phi_2)^{\mathsf T}$ for every actual $t_2$. Set

$$
\Delta_y=\delta[(b_y-a_y)\sin^2\phi_2+2\operatorname{Re}z_y\sin\phi_2\cos\phi_2].
$$

Then $\int\Delta_y=0$, $|\Delta_y/p_y|\le C|h|$, and exactly

$$
d_2(E)-I_2(t_2)=-\int p_y\log(1+\Delta_y/p_y)
\le C\int\frac{\Delta_y^2}{p_y}
\le C(h^4+h^2M(E)).
\tag{92.9}
$$

The last bound uses $p_y\ge\alpha(a_y+b_y)$ and $|z_y|^2\le a_yb_y$; the linear term cancels using both diagonal normalizations and $\int z_y=0$. Equation (92.3) proves the second line of (92.7). The $O(h^4)$ gain can be present even when $M=0$.

### 92.3. Causal converse and matching occupation rule

Include the private randomness and the final decision coin in the transcript. One may condition on a complete independent private seed realizing the policy kernels, so that each $E_n$ is predictable; equivalently reveal each fresh draw before its measurement. Seed kernels are hypothesis independent and have likelihood ratio one. Work with the joint seed/outcome laws $\mathbb P,\mathbb Q_j$. Feasibility is required for these joint laws, with no claim that rejection or cost bounds hold separately for each seed. Conditional martingale bounds are uniform in the seed and integrate to the joint law.

For acceptance event $\mathcal A$, the exact transcript likelihoods under the null are

$$
L_j=\log\frac{d\mathbb P}{d\mathbb Q_j}
=\sum_{n=1}^m\log\frac{\operatorname{Tr}\rho E_n(Y_n)}{\operatorname{Tr}\tau_jE_n(Y_n)},\qquad
\mathbb E_{\mathbb P}[\ell_{j,n}\mid\text{past, seed}]=d_j(E_n).
\tag{92.10}
$$

The policy is identical at the same history under every hypothesis. Uniform faithfulness bounds $|\ell_{j,n}|\le L$ independently of protocol and outcomes. Hence $\mathbb E|L_j-\sum_nd_j(E_n)|^2\le4L^2m$. Put $w_m=\sqrt m\sqrt{K_m}$, so $w_m=o(mh_m^2)$ and $w_m/\sqrt m\to\infty$. The union of the two martingale exceptional events has probability at most $8L^2/K_m$. Also, if $\mathbb Q_j(\mathcal A)\le e^{-R}$,

$$
\mathbb P(\mathcal A\cap\{L_j<R-w_m\})\le e^{-w_m}.
\tag{92.11}
$$

Thus if $\mathbb P(\mathcal A)\ge1-\varepsilon$, an event of probability at least $1-\varepsilon-2e^{-w_m}-8L^2/K_m>0$ satisfies, simultaneously along the same realized history,

$$
R-2w_m\le\sum_nd_1(E_n),\qquad R-2w_m\le\sum_nd_2(E_n).
\tag{92.12}
$$

Fix $C_0>\kappa_2+1$. Values $R<mI-C_0mh^2$ already obey the desired converse. Otherwise the first inequality (92.7) on (92.12) forces

$$
\frac{k}{m}\sum_nM(E_n)\le C|h|+|v_1|+C_0h^2+2w_m/m=O(|h|).
$$

The second inequality on that same history now gives

$$
R\le2w_m+m(I+v_2)-m\delta\xi\sin^2((c-1)h)
       +Ch^2\sum_nM(E_n)+Cmh^4
=mI-\kappa_2mh^2+o(mh^2).
\tag{92.13}
$$

Errors are deterministic and uniform over every feasible protocol. This proves the upper bound on the supremum; replacing pathwise scores by unconditional mean scores would not establish it.

For equality, measure the fixed four orbital occupations on every copy, and put $\mu_j=D((V,\beta,\alpha,V)\Vert\operatorname{diag}\tau_j)$. With $x=\sin^2\phi_j$,

$$
\mu_j-I_j(t_j)=-\beta\log(1-(1-A_j/B_j)x)
                         -\alpha\log(1+(B_j/A_j-1)x).
\tag{92.14}
$$

Its linear coefficient is $(\beta-\alpha e^{t_1})(1-e^{-t_1})$ for label $1$ and exactly zero for label $2$, at every $t_2$. Equations (92.3)–(92.4) imply

$$
\mu_1=I-c^2Ah^2+o(h^2),\qquad
\mu_2=I-\kappa_2h^2+o(h^2),\qquad c^2A<\kappa_2.
\tag{92.15}
$$

To check the signs, $K_1=(\beta-\alpha e^a)(1-e^{-a})>0$. For $f(t)=\delta(\xi-t)-[\beta+\alpha-\alpha e^t-\beta e^{-t}]$, $f(\xi)=f'(\xi)=0$ and $f''(t)=\alpha e^t+\beta e^{-t}>0$. Hence $A=f(a)>0$, while $A<\delta\xi$; (92.2) proves the final inequality in (92.15).

Accept the single diagonal projection on words for which both classical log scores are at least $R$. Exact classical change of measure gives both costs at most $e^{-R}$. Uniform one-copy variance bound $V_*$ and Chebyshev give rejection at most $\varepsilon$ at $R=m\min_j\mu_j-\sqrt{2mV_*/\varepsilon}$. Since $\sqrt m=o(mh^2)$, this proves the causal equality. In particular causal optimal rejection at $mI-\gamma mh^2$ tends to one for $\gamma<\kappa_2$ and to zero for $\gamma>\kappa_2$; no boundary law is asserted.

### 92.4. An actual collective PVM and its coefficient

Measure the vacuum/single/double pattern, then Schur spin on its $l$ single slots. In the block $d=l-2r$, $0\le r\le\lfloor l/2\rfloor$, the carrier is $\operatorname{Sym}^d(\mathbb C^2)$ with multiplicity $v_{l,r}=\binom lr-\binom l{r-1}$. A middle matrix $M$ acts as $(\det M)^r\operatorname{Sym}^dM$ tensored with the multiplicity identity. Measure null-axis excitation $k=0,\ldots,d$ on that carrier. All these projections form one label-independent PVM. It includes entangled projections (for example the two-single-slot singlet); it acts on the original tensor carrier.

For each individual pattern with counts $n_0,n_2,l$, its exact probabilities are

$$
\begin{aligned}
p_C&=V^{n_0+n_2}v_{l,r}(\beta\alpha)^r\beta^{d-k}\alpha^k,\\
q_{j,C}&=u_j^{n_0}w_j^{n_2}v_{l,r}(B_jA_j)^rF_{d,k}(M_j),\\
F_{d,k}\!\begin{pmatrix}b'&x\\\bar x&a'\end{pmatrix}
&=\sum_{v=0}^{\min(k,d-k)}\binom{d-k}{v}\binom{k}{v}
(b')^{d-k-v}(a')^{k-v}|x|^{2v}.
\end{aligned}
\tag{92.16}
$$

The symmetric $k$ vector is the sum of all $\binom dk$ words with $k$ low letters, divided by $\sqrt{\binom dk}$. For each word, choosing $v$ swaps in each direction gives $\binom{d-k}{v}\binom{k}{v}$ words paired with it. Summing over the starting words and dividing by $\binom dk$ proves (92.16), with no further normalization factor. Complex off-diagonals contribute $|x|^{2v}$. Pattern aggregation only multiplies both probabilities by the same multinomial factor.

For fixed integer $L$ and $k\le\min(L,d)$, uniform positive diagonal floors and (92.16) give

$$
\log F_{d,k}(M_j)=d\log b'_j+O_L(1+\log(m+1)),\qquad
b'_j=B_j[1-(1-e^{-g_j(t_j)})\sin^2\phi_j].
\tag{92.17}
$$

The $v=0$ term bounds $F/(b')^d$ below by a positive fixed-$L$ constant; the at most $L+1$ terms bound it above by $C_L(d+1)^L$.

Under the null, conditional on the pattern and $d$, $k$ has the exact truncated geometric law with ratio $q=\alpha/\beta<1$. Thus $\mathbb P\{k>L\}\le q^{L+1}/(1-q)$ uniformly. The PVM refines the four occupation-count projections, with

$$
N_H=r+d-k,\quad N_L=r+k,\quad d=N_H-N_L+2k.
$$

Their marginal is exactly the multinomial law with masses $(V,\beta,\alpha,V)$, so $d=m\delta+O_{\mathbb P}(\sqrt m)+O_{\mathbb P}(1)$. Let $L_j^0$ be the zero-rotation score on these same counts; then $L_j^0=mI_j(t_j)+O_{\mathbb P}(\sqrt m)$ jointly for both labels. For the actual rotated PVM scores $L_j^{\rm spin}=\log(p_C/q_{j,C})$, (92.16)–(92.17) give on $k\le L$

$$
\begin{aligned}
L_j^{\rm spin}
&=L_j^0-d\log[1-(1-e^{-g_j(t_j)})\sin^2\phi_j]
          +O_L(1+\log(m+1))\\
&=mI-\delta(g_j-1+e^{-g_j})s_j^2mh^2+o_{\mathbb P}(mh^2).
\end{aligned}
\tag{92.18}
$$

The second line means that the probability of a deviation greater than $\eta mh^2$, intersected with $\{k\le L\}$, tends to zero for every $\eta>0$. Errors are $O(mh^4)$, $O(m|t_j-t_{j,*}|h^2)$, $O_{\mathbb P}(\sqrt m)$, $O_{\mathbb P}(\sqrt m h^2)$ and $O_L(\log m)$, all $o(mh^2)$; $mv_j=o(mh^2)$. No condition on $\sqrt m h^4$ is used.

Choose fixed $L$ with geometric tail below $\varepsilon/4$. Accept on the PVM outcomes with $k\le L$ and both exact scores at least $R=mI-(\kappa_{\rm spin}+\eta)mh^2$. Each alternative cost is at most $e^{-R}$ by change of measure on this single PVM, and rejection is below $\varepsilon$ eventually. A deterministic decreasing choice $\eta_m\downarrow0$, chosen along sufficiently late rows, proves the collective lower bound in (92.5).

Strictness follows from $0<g-1+e^{-g}<g$ for $g>0$, and the exact identity

$$
\delta(1-e^{-(\xi-a)})-K_1
=\frac{(\beta-\alpha e^a)^2}{\beta e^a}>0.
\tag{92.19}
$$

Indeed $\kappa_1^{\rm spin}<c^2A<\kappa_2$, while $0<\kappa_2^{\rm spin}<\kappa_2$. The actual collective projection therefore improves the optimal causal exponent by at least $(\kappa_2-\kappa_{\rm spin})mh^2+o(mh^2)$.

### 92.5. The original common cut, both actual nulls, and provenance

Delete the same bond $(N_m,N_m+1)$ in the reference and both actual input Hamiltonians, and compute ordinary Petz using that cut reference. For both actual cut nulls $\widehat\rho_k$ and returns $\widehat\tau_j$, the inherited uniform compact-chart estimates give

$$
\|\widehat\rho_k-\rho\|+\|\widehat\tau_j-\tau_j\|\le CB_m,
\qquad B_m=o(m^{-1/2}),\qquad B_m=o(h_m^2).
\tag{92.20}
$$

For every positive effect density $e$, faithfulness bounds the changes in its outcome probabilities by $CB_m\operatorname{Tr}e$, its log likelihood by $CB_m$, and the unperturbed log likelihood absolutely by $C$. Since $\int\operatorname{Tr}e=4$, uniformly over all POVMs and $k,j$,

$$
|D(P_{\widehat\rho_k}^E\Vert P_{\widehat\tau_j}^E)-d_j(E)|\le CB_m.
\tag{92.21}
$$

The cut states remain gauge invariant. Apply (92.10)–(92.13) directly to their actual conditional likelihoods under either cut null. The bounds (92.7) gain $CB_m$, the history mixing bound gains $CB_m$, and the final exponent gains only $O(mB_m)=o(\sqrt m)=o(mh^2)$. Thus the causal converse holds under each actual null separately, with no tensor-total-variation estimate of order $mB_m$.

For causal attainment put $P_k=\operatorname{diag}\widehat\rho_k$, $Q_j=\operatorname{diag}\widehat\tau_j$ and $\mu_{kj}=D(P_k\Vert Q_j)=\mu_j+O(B_m)$. Accept the one diagonal projection on

$$
\bigcup_{k=1,2}\ \bigcap_{j=1,2}
\left\{\sum_{n=1}^m\log\frac{P_k(w_n)}{Q_j(w_n)}\ge R+\log2\right\}.
\tag{92.22}
$$

Each branch costs at most $e^{-R}/2$ under either actual alternative. Under null $k$ its own branch has rejection at most $\varepsilon$ at $R=m\min_{k,j}\mu_{kj}-\sqrt{2mV_*/\varepsilon}-\log2$. This proves the cut causal equality with both nulls.

For the collective construction, faithfulness gives

$$
e^{-CB_m}\tau_j\le\widehat\tau_j\le e^{CB_m}\tau_j,\qquad
D(\widehat\rho_k\Vert\rho)=O(B_m^2),\qquad
\sup_{0\le T\le I}|\operatorname{Tr}(\widehat\rho_k^{\otimes m}-\rho^{\otimes m})T|
\le C\sqrt m B_m=o(1).
\tag{92.23}
$$

The entropy estimate follows from smoothness and the vanishing trace-one first variation; tensorization and Pinsker prove the final bound. Run the uncut collective projection with rejection at most $\varepsilon/2$ and lower its announced exponent by $CmB_m$. Tensor Loewner order gives both actual cut budgets, and (92.23) gives rejection at most $\varepsilon$ under each cut null eventually. The coefficient is unchanged. Equal cut nulls, exact cut Schur symmetry and $mB_m=o(1)$ are unnecessary. Exact cut entropies $U_{kj}=I+v_j+O(B_m)$ may replace the corresponding centers at this scale. Since $B_m=o(|h|)$, all leading order-$|h|$ commutators also survive the cut.

The physical inverse, full Fock formula and uniform cut estimates retain the provenance of preceding-volume Proposition 2.1, §§5,13,23 and this continuation's §§87,89–91, including [Swingle–Wang, Eq. (7) and §III](https://arxiv.org/html/1811.04956v3#S1.E7). The Schur decomposition and geometric null excitation law are inherited from preceding-volume §23, with [Keyl–Werner](https://arxiv.org/abs/quant-ph/0102027v1); preceding-volume §46 already exhibits collective spin improvement over repeated orbital measurement in a different scaling. The geometric-mean framework remains attributed to [Mosonyi–Szilágyi–Weiner](https://arxiv.org/html/2011.04645v2#S4.SS1) and [Frenkel–Mosonyi–Vrana–Weiner](https://arxiv.org/html/2503.13379v5), with the earlier vanishing-angle model in [Ordinary Petz continuation X, §§783–788](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_X.md). The scoped literature and source searches recorded in §91.4 are reused; no new exhaustive novelty search is claimed. The additions here are the uniform general-POVM estimates, the seed-aware adaptive converse, the sharp causal coefficient, and the evaluated collective PVM bound for this exactly tuned supercritical family with both actual cut nulls. No arithmetic-mixture variance or mixture spectral theorem enters this section.

The research proof was independently audited. Exact finite tensor-word checks verify the normalization in (92.16), and rational full-sector checks verify Schur probability normalization and multinomial count marginals. Those checks support the finite identities; the analytic arguments establish the asymptotic and physical conclusions. The unrestricted collective optimum and the boundary causal risk at $\gamma=\kappa_2$ remain outside the result.

## 追加锚（本行以下为增补区）

## 93. Whole-power mixtures: relative local oscillation and finite testing

For the exactly calibrated two-coherent family of §91, the simultaneous testing exponent differs by only $O_\varepsilon(\sqrt m)$ from the relative entropy against the **arithmetic mixture of whole tensor powers**. This identifies their losses on the supercritical $mh_m^2$ scale, including both actual same-cut nulls. It does not evaluate that entropy loss or identify its coefficient with the optimized power-mean coefficient.

The variance ingredient is the product quantum Efron–Stein inequality and its complex GNS decomposition, already given by [De Palma–Fanizza–Mowry–O'Donnell, arXiv:2510.06147v1, Theorems 6.6 and 6.9](https://arxiv.org/html/2510.06147v1#S6); see also the earlier product variance bound in [De Palma–Marvian–Rouzé–Stilck França, arXiv:2204.03455v3, Lemma F.1](https://arxiv.org/html/2204.03455v3). The finite testing construction is [Ke Li's, §3.2 and Theorem 5](https://arxiv.org/html/1208.1400v3), as used in §91. We apply these established ingredients through a relative leave-one-copy logarithmic estimate. All logarithms are natural.

### 93.1. A dimension-free finite theorem

**Theorem 93.1 (Relative local oscillation, variance and testing).** Let $R=\bigotimes_{i=1}^m\rho_i$ be a faithful state on arbitrary finite-dimensional factors, and let $S>0$, not necessarily normalized. Suppose that, for each $i$, some $S_{-i}>0$ and $L_i\ge0$ satisfy

$$
e^{-L_i}(\rho_i\otimes S_{-i})\le S\le e^{L_i}(\rho_i\otimes S_{-i}).
\tag{93.1}
$$

No consistency among the $S_{-i}$ is required. Set

$$
\begin{gathered}
X=\log R-\log S,\qquad D=\operatorname{Tr}RX,\\
V=\operatorname{Tr}R(X-DI)^2,\qquad v=\sum_iL_i^2,\\
D_H^\varepsilon(R\Vert S)=-\log\min_{\substack{0\le T\le I\\\operatorname{Tr}RT\ge1-\varepsilon}}\operatorname{Tr}ST,\\
c_\varepsilon=\sqrt{(1+\varepsilon)/2}-\sqrt\varepsilon,
\qquad C_\varepsilon=-2\log c_\varepsilon,\qquad 0<\varepsilon<1.
\end{gathered}
$$

Then

$$
\begin{gathered}
V\le v,\\
D-\sqrt{v/\varepsilon}
\le D_H^\varepsilon(R\Vert S)
\le D+\sqrt{2v/(1-\varepsilon)}+C_\varepsilon.
\end{gathered}
\tag{93.2}
$$

Both testing inequalities also hold with $v$ replaced by the actual $V$. The coefficient $1$ in the variance bound is optimal as a universal constant.

In particular, (93.1) holds for

$$
S=\sum_{j=1}^Jw_jS_j,\qquad S_j=\bigotimes_i\tau_{ji},\qquad
e^{-L_i}\rho_i\le\tau_{ji}\le e^{L_i}\rho_i,
\tag{93.3}
$$

where the $\tau_{ji}$ are states, $w_j>0$ and $\sum_jw_j=1$: take $S_{-i}=\sum_jw_j\bigotimes_{k\ne i}\tau_{jk}$ with the **same weights**. For the simultaneous exponent

$$
H^\varepsilon=-\log\min_{\substack{0\le T\le I\\\operatorname{Tr}RT\ge1-\varepsilon}}
\max_j\operatorname{Tr}S_jT,\qquad w_{\min}=\min_jw_j,
$$

one has the exact comparisons

$$
\begin{aligned}
D_H^\varepsilon(R\Vert S)-\log(1/w_{\min})
&\le H^\varepsilon\le D_H^\varepsilon(R\Vert S),\\
D-\sqrt{v/\varepsilon}-\log(1/w_{\min})
&\le H^\varepsilon\le D+\sqrt{2v/(1-\varepsilon)}+C_\varepsilon.
\end{aligned}
\tag{93.4}
$$

The binary constants are independent of dimension and $J$; the simultaneous bound retains the displayed weight cost. These are finite bounds, without a claimed Gaussian second-order coefficient.

*Proof.* On the full complex operator space use $\langle A,B\rangle_R=\operatorname{Tr}RA^*B$. With the identity reinserted at site $i$, define

$$
E_iA=I_i\otimes\operatorname{Tr}_i[(\rho_i\otimes I)A]
=I_i\otimes\operatorname{Tr}_i[(\sqrt{\rho_i}\otimes I)A(\sqrt{\rho_i}\otimes I)].
\tag{93.5}
$$

Locally, $a\mapsto\operatorname{Tr}(\rho_i a)I_i$ is the complex orthogonal projection onto $\mathbb CI_i$. Factorization of the inner product proves that the $E_i$ are commuting orthogonal projections, preserve adjoints, and satisfy $\prod_iE_iA=(\operatorname{Tr}RA)I$. Their orthogonal subset projections
$P_U=\prod_{i\in U}(I-E_i)\prod_{i\notin U}E_i$ give

$$
\|A-(\operatorname{Tr}RA)I\|_R^2
=\sum_{U\ne\varnothing}\|P_UA\|_R^2
\le\sum_{U\ne\varnothing}|U|\|P_UA\|_R^2
=\sum_i\|A-E_iA\|_R^2.
\tag{93.6}
$$

This is the credited product Efron–Stein argument; it needs neither a tracial state nor a restriction to real operators.

Write $R_{-i}=\bigotimes_{k\ne i}\rho_k$. Log monotonicity in (93.1), and the tensor-sum identity for the logarithm of a tensor product, imply

$$
Y_i=I_i\otimes(\log R_{-i}-\log S_{-i})\in\operatorname{ran}E_i,
\qquad \|X-Y_i\|_\infty\le L_i.
\tag{93.7}
$$

Indeed $X-Y_i=\log(\rho_i\otimes S_{-i})-\log S$ lies between $\pm L_iI$. No commutation with $S$ is assumed. Best approximation by $E_i$ gives $\|X-E_iX\|_R^2\le\|X-Y_i\|_R^2\le L_i^2$, proving the variance claim. Sharpness follows already for $m=1$: $\rho=\operatorname{diag}(q,1-q)$, $\tau=\operatorname{diag}(1-q,q)$, $q=e^L/(1+e^L)$, have $V/L^2=\operatorname{sech}^2(L/2)\to1$ as $L\downarrow0$.

For completeness, the finite spectral tests work for an arbitrary positive pair. Choose eigenpairs $(r_a,|a\rangle)$ of $R$ and $(s_b,|b\rangle)$ of $S$, and let

$$
p(a,b)=r_a|\langle b|a\rangle|^2,\qquad Z(a,b)=\log r_a-\log s_b.
$$

Expansion and cyclicity, using $[R,\log R]=0$, give $\mathbb EZ=D$ and $\operatorname{Var}Z=V$. This identifies only two moments, not the law of a spectral measurement of $X$.

For a real threshold $t$, Li's projection $T_t$ onto $\operatorname{span}\{Q_a|a\rangle\}_a$, where $Q_a=\mathbf1\{S\le r_ae^{-t}\}$, satisfies

$$
\operatorname{Tr}ST_t\le e^{-t},\qquad
\operatorname{Tr}R(I-T_t)\le\Pr\{Z<t\}.
\tag{93.8}
$$

To see the dimension-free cost, order the $r_a$ increasingly. The ranges of $Q_a$ are nested, so Gram–Schmidt adds at most one unit vector in $\operatorname{ran}Q_a$ at step $a$, of $S$-expectation at most $r_ae^{-t}$. Summing uses $\sum_ar_a=1$. The span contains each $Q_a|a\rangle$, which gives the rejection bound by squared distances.

Conversely, for every effect $T$, with $\alpha=\operatorname{Tr}R(I-T)$ and $\beta=\operatorname{Tr}ST$,

$$
\sqrt{\Pr\{Z\le t\}}\le\sqrt\alpha+e^{t/2}\sqrt\beta.
\tag{93.9}
$$

Split $\langle b|a\rangle$ into its $I-T$ and $T$ parts on $\{r_a\le e^ts_b\}$. Their weighted squared norms are at most $\operatorname{Tr}R(I-T)^2\le\alpha$ and $e^t\operatorname{Tr}ST^2\le e^t\beta$; the triangle inequality proves (93.9). Neither test requires a product comparator.

For $V>0$, Chebyshev in (93.8) at $t=D-\sqrt{V/\varepsilon}$ proves the lower bound. At $t=D+\sqrt{2V/(1-\varepsilon)}$, Chebyshev gives $\Pr\{Z\le t\}\ge(1+\varepsilon)/2$, so (93.9) gives $\beta\ge e^{-t}c_\varepsilon^2$ for every feasible effect. If $V=0$, take $t=D$ in both arguments. The optimum is attained and positive since the feasible set is compact and $S\ge aR$ for some $a>0$. Finally, for each effect,
$\sum_jw_j\operatorname{Tr}S_jT\le\max_j\operatorname{Tr}S_jT\le w_{\min}^{-1}\sum_jw_j\operatorname{Tr}S_jT$; minimizing on the common feasible set proves (93.4). $\square$

### 93.2. Exact-center Jacobi states and both actual cut nulls

Retain the literal preparations, ordinary half-line Petz map, positive-bond chart and common Fock order of (91.1)–(91.9). Thus the original null is $\rho=\operatorname{diag}(V,\beta,\alpha,V)$, with $V=p(1-p)$, $\alpha=p^2$, $\beta=(1-p)^2$; each return has all four Fock sectors in (91.7). Use the exact nearby roots $E_j(t_j(h),h)=I$ of (91.8), with angles $-ch$ and $-(c-1)h$, rather than a truncated compensation. One tensor site below is a complete observed two-mode copy of dimension four.

Set

$$
R_m=\rho^{\otimes m},\qquad
\Omega_m(h)=\tfrac12\bigl(\tau_1(h)^{\otimes m}+\tau_2(h)^{\otimes m}\bigr),
\qquad D_m(h)=D(R_m\Vert\Omega_m(h)).
\tag{93.10}
$$

On the compact faithful chart, $\rho,\tau_j(h)\ge\gamma I$ for some fixed $0<\gamma<1$. Since states are bounded above by $I$, (93.3) holds with $L=\log(1/\gamma)$ at every copy. Writing $H_m^\varepsilon(h)$ for the maximum-cost exponent against the two whole-power alternatives, Theorem 93.1 yields

$$
\begin{gathered}
V(R_m,\Omega_m(h))\le mL^2,\\
D_m(h)-L\sqrt{m/\varepsilon}-\log2
\le H_m^\varepsilon(h)
\le D_m(h)+L\sqrt{2m/(1-\varepsilon)}+C_\varepsilon.
\end{gathered}
\tag{93.11}
$$

The binary exponent against $\Omega_m(h)$ satisfies the same bounds with the lower $\log2$ removed. These statements use the exact whole-power mixture in (93.10); replacing it by $((\tau_1+\tau_2)/2)^{\otimes m}$ changes the experiment.

**Corollary 93.2 (Actual same-cut transfer).** Delete the same bond in the reference and both preparation Hamiltonians, and form ordinary Petz with that cut reference as in Theorem 91.3. Let $\widehat\rho_{k,m}$ and $\widehat\tau_{j,m}$ be the two actual cut nulls and returns, and let $\widehat H_m^\varepsilon$ require acceptance at least $1-\varepsilon$ under **both** $\widehat\rho_{k,m}^{\otimes m}$ while minimizing the maximum of the two costs $\operatorname{Tr}\widehat\tau_{j,m}^{\otimes m}T$. If $B_m=o(m^{-1/2})$ is the inherited uniform one-copy cut error, then

$$
\begin{gathered}
\widehat\Omega_m=\tfrac12\bigl(\widehat\tau_{1,m}^{\otimes m}+\widehat\tau_{2,m}^{\otimes m}\bigr),
\qquad \widehat D_{k,m}=D(\widehat\rho_{k,m}^{\otimes m}\Vert\widehat\Omega_m),\\
|\widehat D_{k,m}-D_m(h_m)|=O(mB_m),\\
\widehat H_m^\varepsilon=D_m(h_m)+O_\varepsilon(\sqrt m)
=\widehat D_{k,m}+O_\varepsilon(\sqrt m),\qquad k=1,2.
\end{gathered}
\tag{93.12}
$$

In particular, if $h_m\to0$ and $\sqrt m\,h_m^2\to\infty$, then

$$
\frac{mI-\widehat H_m^\varepsilon}{mh_m^2}
=\frac{mI-D_m(h_m)}{mh_m^2}+o(1)
=\frac{mI-\widehat D_{k,m}}{mh_m^2}+o(1).
\tag{93.13}
$$

*Proof.* The density errors and common faithful floor from §91 imply
$e^{-CB_m}\tau_j\le\widehat\tau_j\le e^{CB_m}\tau_j$, hence the corresponding whole-power and mixture orders with exponent $CmB_m$. Also $D(\widehat\rho_k\Vert\rho)=O(B_m^2)$ by faithful second-order entropy calculus on trace-zero perturbations. Tensorization and Pinsker therefore change every effect's acceptance under each null by at most $\eta_m=C\sqrt m B_m=o(1)$. For all sufficiently large $m$,

$$
H_m^{\varepsilon-\eta_m}(h_m)-CmB_m
\le\widehat H_m^\varepsilon
\le H_m^{\varepsilon+\eta_m}(h_m)+CmB_m.
\tag{93.14}
$$

The lower bound uses a single uncut test accepting both cut nulls; the upper bound uses either cut-null constraint. Apply (93.11), uniformly for error levels in a compact subinterval of $(0,1)$, and use $mB_m=o(\sqrt m)$.

For the entropy estimate, (93.1) gives
$\|\log\Omega_m-I_i\otimes\log\Omega_{m-1}\|_\infty\le\|\log\rho\|_\infty+L$.
Replace one factor of $\rho^{\otimes m}$ at a time by $\widehat\rho_k$. Its trace-zero difference pairs to zero with the site-independent term, leaving $O(B_m)$ per replacement. The additive null entropy changes by $O(mB_m)$ as well. Finally, the mixture orders give $\|\log\widehat\Omega_m-\log\Omega_m\|_\infty\le CmB_m$. This proves (93.12); division by $mh_m^2$ proves (93.13). Equal cut nulls, exact cut Schur symmetry and $mB_m\to0$ are unnecessary. $\square$

### 93.3. Exact entropy comparisons and the remaining coefficient

Two elementary consequences retain the direction and weight cost of the inherited mean comparison. First, at **fixed** $h$, $\Omega_{n+k}(h)\le2\Omega_n(h)\otimes\Omega_k(h)$, so

$$
\begin{gathered}
D_{n+k}(h)\ge D_n(h)+D_k(h)-\log2,\\
d_\infty(h):=\lim_{n\to\infty}D_n(h)/n
=\sup_{k\ge1}\frac{D_k(h)-\log2}{k}\in[0,I],\\
m=qk+r,\quad 0\le r<k:
\qquad mI-D_m(h)\le q\bigl(kI-D_k(h)+\log2\bigr)+rI.
\end{gathered}
\tag{93.15}
$$

Here $D_n\ge0$ and log concavity gives $D_n\le nI$; Fekete applies to $D_n-\log2$. No exchange of this fixed-$h$ limit with $h=h_m$ is implied.

Second, let $G_\lambda(h)=\tau_1(h)\#_\lambda\tau_2(h)$, $d_\lambda(h)=D(\rho\Vert G_\lambda(h))$, and
$b(\lambda)=(1-\lambda)\log(2(1-\lambda))+\lambda\log(2\lambda)$, with $0\log0=0$. Tensor multiplicativity and weighted operator AM–GM give

$$
\Omega_m(h)\ge e^{-b(\lambda)}G_\lambda(h)^{\otimes m},\qquad
D_m(h)\le m d_\lambda(h)+b(\lambda),\qquad 0\le\lambda\le1.
\tag{93.16}
$$

Indeed apply AM–GM to $\tau_1^{\otimes m}/(2(1-\lambda))$ and $\tau_2^{\otimes m}/(2\lambda)$, then use log monotonicity; endpoints follow by continuity. For unequal weights the correction is $D((1-\lambda,\lambda)\Vert(w_1,w_2))$. At $\lambda=1/2$ it vanishes and $D_m\le m(I-J(h))$ exactly. These are applications of the comparison-operator machinery credited in §91 to [Mosonyi–Szilágyi–Weiner, §IV.A](https://arxiv.org/html/2011.04645v2#S4.SS1) and [Frenkel–Mosonyi–Vrana–Weiner, Theorems V.1–V.2](https://arxiv.org/html/2503.13379v5#S5), not new general mean inequalities.

The faithful exact roots and angle-reversal symmetry give, uniformly for $\lambda\in[0,1]$,
$I-d_\lambda(h)=C(\lambda)h^2+O(h^4)$. Thus $C_{\rm PM}=\max_\lambda C(\lambda)$ exists, with $C(1/2)=\kappa>0$ from §91. Equations (93.13) and (93.16), together with the occupation-PVM upper bound on loss in Proposition 91.4, imply

$$
0<C_{\rm PM}\le\liminf_m\frac{mI-\widehat H_m^\varepsilon}{mh_m^2}
\le\limsup_m\frac{mI-\widehat H_m^\varepsilon}{mh_m^2}<\infty.
\tag{93.17}
$$

The same bounds hold for the normalized loss of $D_m(h_m)$ and of each $\widehat D_{k,m}$. Equality with $C_{\rm PM}$, convergence of the loss, and a strict gap above $C_{\rm PM}$ remain unproved. The mean converse bounds the exponent above and therefore the loss **below**; a strict gap would require a larger loss, not a smaller one.

The supplied 10 December 2026 `mixture-variance-proof.txt` is the derivation for this application. Its bounded source comparison already identifies the exact Efron–Stein and Li antecedents; no new literature search or worldwide novelty claim is made here. Its saved independent replay reports checks of complex GNS projections, local logarithms, spectral-pair moments and tests, whole-power mixtures and exact four-sector roots. Those finite numerical checks are supplementary: the proofs above establish the finite theorem and triangular cut transfer, while the physical realization and uniform cut estimates retain the verified provenance of §91. No new replay run, Lean formalization or formal acceptance is claimed by this append.

## 追加锚（本行以下为增补区）

## 94. Every fixed coherent-block bound has the same sharp loss

Continue §92 at Theory revision `6401ac3a685d891fc0a6f8ce2d85c33e02db996f`. Keep exactly its physical states (92.3)–(92.4), compact faithful collar chart, fixed constant $c$ from (92.2), and coefficients $\kappa_2,\kappa_{\rm spin}$ from (92.5). In particular $h_m\to0$, $K_m=\sqrt m\,h_m^2\to\infty$ and $v_{j,m}=o(h_m^2)$. No preparation, reference, recovery map or measurement carrier is changed.

Fix an integer $K\ge1$, independently of $m$. A protocol accesses the independent inputs in successive fresh blocks of at most $K$ copies. It may choose each block instrument from its entire preceding classical record and hypothesis-independent private randomness. Arbitrary joint operations and fresh ancillas are allowed inside a block. Between blocks only classical information survives: no quantum output, persistent ancillary memory or shared entangled ancillary state connects blocks. Measurable kernels, standard Borel outcomes, unrestricted classical memory, early termination and randomized final decisions are allowed.

The block may also stop internally at a random $1\le N\le K$, provided it is a causal instrument: the decision to access input $i$ occurs before that access. Accessing an input counts it, even if its outcome is later ignored. Thus an inspected input cannot be declared unused. The cap $K$ here is fixed; §92's scale $K_m$ diverges.

Let $H_m^{\le K}(\varepsilon)$ denote the optimum common exponent in this class, with the same risks as in §92. For the original common cut, rejection is maximized over its two actual cut Gibbs nulls and the two budgets concern its actual ordinary Petz returns.

**Theorem 94.1.** For every fixed $K\ge1$ and $0<\varepsilon<1$, uncut and under the original common cut with $B_m=o(m^{-1/2})$,

$$
H_m^{\le K}(\varepsilon)
=mI-\kappa_2mh_m^2+o(mh_m^2).
\tag{94.1}
$$

The upper error is uniform over this entire protocol class for the fixed family and $K$. The unchanged occupation PVM of §92.3 attains (94.1). The unchanged physical collective PVM of §92.4 still attains $mI-\kappa_{\rm spin}mh_m^2+o(mh_m^2)$, with $0<\kappa_{\rm spin}<\kappa_2$. Consequently every fixed block cap has the same strict separation from that actual collective benchmark.

### 94.1. Charge grouping for a bounded, possibly stopped block

Condition on the past and the block's private seed. Refine by each accessed input's vacuum/single/double sector just before access, retaining the extra record but letting the controller ignore it. Every input state commutes with these projectors, so all original risks are preserved. Write $E_{n,\sigma,y}$ for positive leaf-effect densities on the $n$ used copies, including their complete internal classical record. A trace-dominating measure handles arbitrary outcomes; integrals below include all leaves. Causality gives the padded effect identity

$$
\sum_{n=1}^K\sum_\sigma\int
 E_{n,\sigma,y}\otimes I_{4^{K-n}}=I_{4^K},\qquad
\sum_{n,\sigma}\int\operatorname{Tr}E_{n,\sigma,y}\le4^K.
\tag{94.2}
$$

The padding is an identity on unaccessed inputs, not a physical enlargement of the block. Individual stopping lengths or patterns need not be complete.

For a pattern $\sigma$ with $n_0$ vacuum, $n_2$ double and $l$ single slots, put

$$
F_\sigma=V^{n_0+n_2}D^{\otimes l},\quad D=\operatorname{diag}(\beta,\alpha).
$$

Let $P_q$ project onto total low charge $q$ in the single slots. Its null eigenvalue is $f_q=V^{n_0+n_2}\beta^{l-q}\alpha^q\ge\alpha^K$. For a leaf effect $E$ set $a_q=\operatorname{Tr}(P_qEP_q)$, $T=\operatorname{Tr}E=\sum_q a_q$, and

$$
M=\sum_{n,\sigma}\int\sum_{q<r}\frac{a_qa_r}{T},\qquad 0/0=0.
\tag{94.3}
$$

Then $0\le M\le4^K/2$. Coherence within a degenerate charge eigenspace incurs no penalty. Write $d_j$ for the relative entropy of the full block record under $\rho$ against $\tau_j$, and $\bar n=\mathbb E_\rho N$. Uniform constants $k_K>0,C_K<\infty$ give

$$
\begin{aligned}
d_1&\le I_1(t_1)\bar n-k_KM+C_K|h|,\\
d_2&\le I_2(t_2)\bar n+C_K(h^2M+h^4).
\end{aligned}
\tag{94.4}
$$

For the first bound, initially set the rotation to zero at the actual $t=t_1$. On charge $q$ the alternative/null ratio is exactly

$$
r_q=Z_1(t)^{-n}e^{t(n_2+q)}.
$$

For $p_q=f_qa_q$, $p_E=\sum_qp_q$ and $w_q=p_q/p_E$, merging charges loses

$$
p_E\left[\log\sum_qw_qr_q-\sum_qw_q\log r_q\right]
\ge\frac{1}{2U_K^2p_E}\sum_{q<r}p_qp_r(r_q-r_r)^2
\ge k_K\sum_{q<r}\frac{a_qa_r}{T}.
\tag{94.5}
$$

Indeed, on a compact positive tilt interval about $a$, all $r_q\le U_K$, and the minimum $\eta_K$ of their distinct-charge gaps over $n\le K$ and all patterns is positive. Strong Jensen for $-\log$, $p_E\le T$ and $f_q\ge\alpha^K$ allow $k_K=\alpha^{2K}\eta_K^2/(2U_K^2)$. Zero effects and patterns with only one charge contribute zero.

To evaluate the fully charge-resolved entropy for stopped blocks, expose the null's independent latent occupation words $W_i$. The aligned label-1 score on each used input is $\log Z_1(t)-tX$, where $X$ is low-orbital occupation and $\mathbb E_\rho X=p$. The diagonal leaf factor cancels between hypotheses, and the leaf score depends only on $n,\sigma,q$. Because $\{N\ge i\}$ is decided without input $i$, the bounded stopping identity, for any one-copy score $\zeta$, is

$$
\mathbb E_\rho\sum_{i=1}^N\zeta(W_i)
=\sum_{i=1}^K\mathbb E_\rho[1_{\{N\ge i\}}\zeta(W_i)]
=\mathbb E_\rho\zeta(W_1)\,\bar n.
\tag{94.6}
$$

It remains valid when earlier inputs remain quantum inside the block: conditional on the earlier hidden words and instrument outcomes, the next input is still independent. This gives $I_1(t)\bar n$. Equation (94.5) subtracts $k_KM$. Uniform tensor eigenvalue floors for $n\le K$ make every nonzero leaf's log denominator change by $O_K(|h|)$ under rotation. Integrating against its null probability proves the first bound in (94.4).

### 94.2. The derivative bound and stopping cancellation

At every actual $t=t_2$, the aligned alternative on $\sigma$ is $s_{n,\sigma}F_\sigma$, where

$$
s_{n,\sigma}=Z_2(t)^{-n}e^{t(n_2-n_0)}.
$$

Its aligned score is a sum of particle-pattern scores of mean $I_2(t)$ under $\rho$; (94.6) gives baseline $I_2(t)\bar n$. With $J=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$, $G_l=\sum_iJ_i$, $U_l(\phi)=\operatorname{Rot}(\phi)^{\otimes l}$ and $\phi=\phi_2$, write

$$
U_lF_\sigma U_l^*-F_\sigma
=\phi A_\sigma+B_\sigma,\qquad
A_\sigma=[G_l,F_\sigma],\quad\|B_\sigma\|\le C_Kh^2.
\tag{94.7}
$$

The Hermitian derivative $A_\sigma$ has no charge blocks except $|q-r|=1$. Positivity of $E$ gives

$$
\|P_qEP_r\|_1\le\sqrt{a_qa_r},\qquad
|\operatorname{Tr}(EA_\sigma)|^2\le C_K\sum_{q<r}a_qa_r.
\tag{94.8}
$$

For the first inequality factor $E=X^*X$ and apply the Schatten product inequality to $(XP_q)^*(XP_r)$; the second follows by summing charge blocks and finite Cauchy–Schwarz. Thus intra-charge coherence does not create a first-order derivative term.

Put $p_y=\operatorname{Tr}(F_\sigma E)$ and $\Delta_y=\operatorname{Tr}[(U_lF_\sigma U_l^*-F_\sigma)E]$. Then $p_y\ge\alpha^KT$ and $|\Delta_y/p_y|\le C_K|h|$. Crucially,

$$
\sum_{n,\sigma}\int\Delta_y=0.
\tag{94.9}
$$

To see this for internal stopping, use (94.2) on the trace-one rotated null
$\widetilde\rho=V\oplus\operatorname{Rot}(\phi)D\operatorname{Rot}(\phi)^*\oplus V$
and on $\rho$. Their full stopped leaf probabilities each sum to one. This proves the unweighted cancellation in (94.9); normalization of the alternatives alone would give only a weighted cancellation and would not suffice.

Since the alternative leaf probability is $s_{n,\sigma}(p_y+\Delta_y)$, exactly

$$
\begin{aligned}
d_2-I_2(t_2)\bar n
&=-\sum_{n,\sigma}\int p_y\log(1+\Delta_y/p_y)\\
&\le C_K\sum_{n,\sigma}\int\frac{\Delta_y^2}{p_y}
\le C_K(h^2M+h^4).
\end{aligned}
\tag{94.10}
$$

Here $-\log(1+x)\le-x+Cx^2$ for $|x|\le1/2$, (94.9) removes the linear term, and (94.7)–(94.8) and (94.2) give the last bound. This proves (94.4). The $h^4$ remainder is retained: even a two-single-slot Schur measurement with $M=0$ can have positive quartic gain.

### 94.3. The actual adaptive transcript

Include private seeds, all refined block records and the final decision coin in the transcript; their policy kernels are identical at the same history under all hypotheses. After final termination discard remaining inputs in trivial one-copy blocks, whose extra records are ignored. There are at most $m$ nonempty blocks. Append zero-input empty slots only to obtain $m$ indices; pathwise $\sum_bN_b=m$.

For joint transcript laws $\mathbb P,\mathbb Q_j$, let $\ell_{j,b}$ be the conditional log likelihood of block $b$ and $d_{j,b}=\mathbb E_\mathbb P(\ell_{j,b}\mid\mathscr F_{b-1})$. Uniform faithfulness gives $|\ell_{j,b}|\le C_K$, also for stopped leaves. Set $a_j=I_j(t_j)$ and define the centered martingale sum

$$
Z_j=\sum_b\left\{\ell_{j,b}-a_jN_b
-\mathbb E_\mathbb P[\ell_{j,b}-a_jN_b\mid\mathscr F_{b-1}]\right\},
\qquad\mathbb E_\mathbb P Z_j^2\le C_Km.
\tag{94.11}
$$

This compensates the random used-copy count inside a block; one cannot replace $\sum_b\mathbb E(N_b\mid\mathscr F_{b-1})$ by $m$ pathwise. With $S=\sum_bM_b$, (94.4), (92.3) and the realized count give

$$
\begin{aligned}
L_1=\log\frac{d\mathbb P}{d\mathbb Q_1}
&\le m(I+v_1)-k_KS+C_Km|h|+Z_1,\\
L_2=\log\frac{d\mathbb P}{d\mathbb Q_2}
&\le mI_2(t_2)+C_Kh^2S+C_Kmh^4+Z_2.
\end{aligned}
\tag{94.12}
$$

Use §92's $w_m=\sqrt m\sqrt{K_m}$, so $w_m=o(mh^2)$ and $w_m/\sqrt m\to\infty$. Chebyshev bounds the probability of either $|Z_j|>w_m$ by $C_K/K_m=o(1)$. For an accepting event $\mathcal A$ with $\mathbb Q_j(\mathcal A)\le e^{-R}$, exact change of measure gives

$$
\mathbb P(\mathcal A\cap\{L_j<R-w_m\})\le e^{-w_m}.
\tag{94.13}
$$

If $\mathbb P(\mathcal A)\ge1-\varepsilon$, a set of probability at least $1-\varepsilon-2e^{-w_m}-C_K/K_m>0$ therefore satisfies both likelihood lower bounds and both martingale bounds on the same history. Fix $C_0>\kappa_2+1$. If $R<mI-C_0mh^2$ the converse already holds. Otherwise the first line of (94.12) on that set forces

$$
\frac Sm\le k_K^{-1}\{C_K|h|+|v_1|+C_0h^2+2w_m/m\}=O_K(|h|).
$$

Substitution in its second line and the exact label-2 tuning give

$$
\begin{aligned}
R&\le m[I+v_2-\delta\xi\sin^2((c-1)h)]
       +O_K(m|h|^3+mh^4)+2w_m\\
 &=mI-\kappa_2mh^2+o(mh^2).
\end{aligned}
\tag{94.14}
$$

All errors are deterministic and uniform in the protocol, seed law and outcome spaces. This proves the upper bound for the supremum. No separate feasibility for individual seeds, unconditional average-score converse, or condition $\sqrt m\,h_m^4\to0$ is used.

### 94.4. Attainment, both actual cut nulls, and scope

The four-outcome occupation PVM repeated one copy at a time belongs to every class $K\ge1$. Its exact scores, common accepting projection and bounded-variance argument are already proved in (92.14)–(92.15): $\mu_1=I-c^2Ah^2+o(h^2)$, $\mu_2=I-\kappa_2h^2+o(h^2)$, with $c^2A<\kappa_2$. Accepting when both scores exceed $m\min_j\mu_j-O_\varepsilon(\sqrt m)$ gives the matching exponent, since $\sqrt m=o(mh^2)$.

For the common physical cut, use the whole-effect estimates (92.20), (92.23). Uniformly in either actual cut null and in every accepting effect $T$,

$$
\begin{gathered}
e^{-CB_m}\tau_j\le\widehat\tau_j\le e^{CB_m}\tau_j,\\
\left|\operatorname{Tr}T(\widehat\rho_k^{\otimes m}-\rho^{\otimes m})\right|
\le C\sqrt m B_m=o(1),\qquad k=1,2.
\end{gathered}
\tag{94.15}
$$

Every stopped adaptive protocol is such an effect, and applying the same instrument to the other experiment preserves its block cap and causality. Thus a cut-feasible exponent $R$ at level $\varepsilon$ gives an uncut-feasible exponent $R-CmB_m$ at any fixed level $\varepsilon'$ with $\varepsilon<\varepsilon'<1$, eventually. Conversely run the uncut occupation rule at level $\varepsilon/2$ and lower its reported exponent by $CmB_m$; it meets both actual cut null constraints and both actual alternative budgets eventually. Since $mB_m=o(\sqrt m)=o(mh^2)$, the cut coefficient is unchanged. This uses both actual nulls without assuming they coincide, and requires neither exact cut Schur symmetry nor $mB_m=o(1)$.

Finally §92.4's same particle-pattern/Schur/null-axis-number PVM and §92.5's transfer already prove the stated collective benchmark and its strict inequality. Its physical realization, exact probabilities, constants and provenance are inherited, rather than asserted anew. The new ingredients here are (94.3)–(94.10) for bounded coherent blocks and the used-count-compensated adaptive transcript. Exact finite checks include a stopped block retaining quantum input and measuring a complex entangled PVM; its perturbations cancel over all leaves while failing to cancel at individual stopping lengths. These checks support the finite identities, while the analytic proof supplies the quantifiers. No mixture-variance result is used. Constants and late-row thresholds may depend on the fixed $K$; growing block caps, persistent coherent memory, the unrestricted collective optimum and a boundary risk law remain outside this result.

## 追加锚（本行以下为增补区）

## 95. Exact loss for a rotated Schur occupation axis

Keep the four-sector physical states, the exact entropy roots (92.3)–(92.4), and both actual common-cut nulls. In particular $\sqrt m\,h_m^2\to\infty$. Fix $v\in\mathbb R$ before the copy limit. Measure the particle sectors and Schur labels as in §92, then measure occupation in the basis rotated by $v h_m$ in every spin carrier. Write $s_1=c$, $s_2=c-1$, $g_1=\xi-a$, $g_2=\xi$, $A_g=1-e^{-g}$, and $Z_g=e^g+e^{-g}-2$.

**Theorem 95.1 (Sharp coefficient for the fixed readout).** Define $H(x)=-x\log x-(1-x)\log(1-x)$ on $[0,1]$, with its continuous endpoint values. For $u,z>0$, put
$$
\Phi(u,z)=\max_{0\le x\le u}\{x(1+\log(z/x))+uH(x/u)\}.
\tag{95.1}
$$
The term at zero is zero. Put $\Phi(0,z)=\Phi(u,0)=0$. Define
$$
C_j(v)=\delta\{g_j(s_j^2-v^2)-A_{g_j}(s_j+v)^2+
                      \Phi(v^2,Z_{g_j}(s_j+v)^2)\},\qquad C(v)=\max_j C_j(v).
\tag{95.2}
$$
For every fixed $0<\varepsilon<1$, the optimum common exponent achievable by classical postprocessing of this one physical PVM is
$$
mI-C(v)mh_m^2+o(mh_m^2).
\tag{95.3}
$$
The formula holds under the original common cut with $B_m=o(m^{-1/2})$ and worst rejection over both actual cut nulls.

*Proof.* Condition on the unchanged particle pattern and on the symmetric spin degree $d$. The unrotated null number $N=d/2-J_z$ has the truncated geometric law of §92. Its first two moments are uniformly bounded. The number in the rotated basis is $d/2-\cos(2vh)J_z\pm\sin(2vh)J_x$. The off-diagonal operator $J_x$ has zero mean and zero symmetrized covariance with $J_z$ in the null. Its squared mean is $\frac12\mathbb E[d/2+dN-N^2]$. Thus the rotated occupation $k$ has mean $d\sin^2(vh)+O(1)$ and variance $O(1+dh^2)$. The unrotated coupling of §92 still gives $d=m\delta+O_{\mathbb P}(\sqrt m)+O_{\mathbb P}(1)$ because the Schur label precedes the occupation measurement. For $T=dh^2$ it follows that $T\to\infty$ in probability and $k/T\to v^2$ in probability.

For a middle block of positive eigenvalues $B>A$, write $g=\log(B/A)$. After a relative rotation through angle $wh$, put $b',a'$ for the two diagonal entries and $b_{\rm off}$ for its off-diagonal entry. Then
$$
b'/B=1-A_g\sin^2(wh),\qquad
a'/b'\to e^{-g},\qquad
\frac{|b_{\rm off}|^2}{h^2 b'a'}\to Z_g w^2.
\tag{95.4}
$$
Use the exact sum (92.16) after factoring out $(b')^{d-k}(a')^k$. Consider a deterministic sequence with $T\to\infty$, $k/T\to u<\infty$, $h\to0$, and $\log(d+1)=o(T)$. For $w\ne0$ and a positive limiting gap, uniformly over integers $0\le i\le k$, the logarithm of the $i$-th term divided by $T$ equals
$$
x(1+\log(z/x))+(k/T)H(i/k)+o(1),
\qquad x=i/T,\quad z=Z_g w^2.
\tag{95.5}
$$
Indeed the falling-factor error in $\binom{d-k}{i}$ is $O(k^2/d)=O(Th^2)$, the factorial estimates have error $O(\log(d+1))$, and the $z$-approximation has bounded $i/T$. The $i=0$ term is one. The logarithm of the number of terms is $o(T)$, so the sum tends on this scale to (95.1). At $u=0$ the same upper bound tends to zero. At $w=0$ the entire inner sum is one. Hence $\log(F/B^d)/T$ tends to $-gu-A_g w^2+\Phi(u,Z_g w^2)$. On the physical rows $\log(d+1)=o(T)$ holds in probability because $mh^2/\sqrt m\to\infty$. Applying the deterministic result along typical subsequences proves the probability version.

For $u,z>0$, differentiating the expression in (95.1) gives $x^2=z(u-x)$, with a unique interior root. Substitution yields $\Phi=x+u\log(u/(u-x))$. In the null $u=v^2,\ w=v,\ g=\xi$, the root is $u(1-e^{-\xi})$, so the entire null correction $-\xi u-A_\xi v^2+\Phi(u,Z_\xi v^2)$ is zero, also at $v=0$. For label $j$ the relative angle is $-(s_j+v)h$. Keep all determinant, multiplicity and scalar sector factors from (92.16). The log score using the aligned $k=0$ middle factors is $mI_j(t_j)+O_{\mathbb P}(\sqrt m)$, by coupling the unchanged block law to the tight null-axis occupation and its multinomial counts. Exact entropy calibration gives $I_j(t_j)=I-\delta g_j s_j^2 h^2+o(h^2)$. This proves convergence of both exact measured scores to $mI-C_j(v)mh^2+o_{\mathbb P}(mh^2)$.

Accept when both measured log scores exceed the common threshold. Classical change of measure bounds both costs and gives attainment at (95.3) by thresholds with arbitrarily small positive slack on the $mh^2$ scale. Conversely, for a binding label, let $L$ be its log likelihood and $t\in[0,1]$ the conditional probability of accepting given the measured outcome. Every test of cost at most $e^{-R}$ satisfies $\mathbb E_P[t\,1_{\{L<R-\gamma\}}]\le e^{-\gamma}$. Take $R$ above the claimed value by $\eta mh^2$ and $\gamma=\eta mh^2/2$. The complementary event has vanishing null probability. This proves the upper exponent bound.

For the common cut the faithful Loewner comparison (92.20) bounds every outcome probability ratio between the cut and uncut alternatives by $\exp(\pm CmB_m)$. Both actual null laws are $o(1)$ from the uncut law in total variation by tensor Pinsker. An uncut score threshold with margin $CmB_m=o(mh^2)$ meets both actual costs. The same comparisons transfer the converse while taking the worst rejection over the actual nulls. $\square$

**Corollary 95.2 (Strict improvement and linear loss for large $c$).** The optimum attained among these rotated axes is strictly better than the null-axis coefficient in §92. For fixed gaps and sufficiently large $c$, the axis $v=-c$ alone gives an $O(c)$ coefficient, with label-one loss zero and label-two loss $2\delta c(2\sinh(\xi/2)-\xi)+O(1)$.

*Proof.* For $v>0$ small, $\Phi(v^2,Z_g(s+v)^2)=O(v^2\log(1/v))$ by (95.1) uniformly over $0\le x\le v^2$ at a fixed $s>0$. Both $C_j$ therefore decrease by $2\delta A_{g_j}s_j v+o(v)$ from their values at $v=0$. At $v=-c$, (95.2) gives $C_1=0$ and $C_2=\delta[\xi(1-2c)-A_\xi+\Phi(c^2,Z_\xi)]$. The saddle root divided by $c$ tends to $\sqrt{Z_\xi}$, and the closed formula for $\Phi$ gives $\Phi(c^2,Z_\xi)=2c\sqrt{Z_\xi}+O(1)$. This proves the large-$c$ bound in the successive limit with $c$ fixed on each copy sequence. Through §93 it is an upper bound on the normalized whole-power entropy loss. $\square$

The Schur representation and the original cutoff comparison are inherited from §§91–93. The accompanying rotated-axis proof and replay check the finite binomial coefficients, saddle limits and faithful cutoff comparisons. The entropy coefficient for arbitrary collective measurements remains open.

## 追加锚（本行以下为增补区）

## 96. Optimal large-shift coefficient among fixed Schur occupation axes

Continue §§91–94 at Theory pin `45b1d91f8dd9cb2052605a3bb2564d8b20841425` and use §95's fixed-axis score theorem and its transfer to both actual cut nulls. Keep the physical parameter $p$, put $\delta=\beta-\alpha>0$, $g_1=\xi-a>0$, $g_2=\xi$, and use the same exact entropy calibration. Here $c>1$ may be any sufficiently large fixed family parameter. The copy limit is always taken first, with the common measurement axis $-qh_m$ and both $c,q$ fixed; only subsequently is $c\to\infty$ considered. Axes depending on the copy index are outside this optimization.

Write $K_g=1-e^{-g}$, $Z_g=e^g+e^{-g}-2$ and $k_g=\sqrt{Z_g}=2\sinh(g/2)>g$. In the notation of §95, its exact loss coefficient divided by $\delta$ is

$$
\ell_g(q;s)=(g-K_g)(s-q)^2+2gq(s-q)
                  +F(q^2,Z_g(s-q)^2),\qquad s_1=c,\quad s_2=c-1.
\tag{96.1}
$$

Here $F(0,z)=F(A,0)=0$ and, for $A,z>0$,
$F(A,z)=x+A\log(A/(A-x))$, where $x^2=z(A-x)$ and $0<x<A$; $F$ is homogeneous of degree one. This also follows directly by maximizing $x(1+\log(z/x))+A\mathcal H(x/A)$, where $\mathcal H(t)=-t\log t-(1-t)\log(1-t)$.

**Theorem 96.1.** Set

$$
A_+=2(g_1+k_{g_1}),\qquad B_-=2(k_{g_2}-g_2)>0,\qquad
L_*={A_+B_-\over A_++B_-},\qquad y_*={B_-\over A_++B_-}.
$$

Then

$$
\kappa_{\rm axes}(c):=\delta\inf_{q\in\mathbb R}
 \max_{j=1,2}\ell_{g_j}(q;s_j)
 =\delta cL_*+O(1).
\tag{96.2}
$$

Every sequence whose maximum cost is within $o(c)$ of this infimum satisfies $c-q\to y_*$. In particular the leading optimizing displacement is unique and lies strictly between the two alternative axes. The null axis $q=0$ instead has loss of order $c^2$. These are statements about this fixed-axis PVM family and its optimal classical decision rule, inherited from §95, rather than the unrestricted collective optimum.

*Proof.* Put $f_g(r)=F(1,Z_gr^2)$ and
$H_g(r)=(g-K_g)r^2-2gr+f_g(r)$. For $r>0$ let $x=x(r)$ solve $x^2=Z_gr^2(1-x)$. Implicit differentiation gives

$$
f_g'(r)={2x\over r},\qquad
f_g''(r)=-{2Z_g(1-x)\over2-x},\qquad
f_g'''(r)={2Z_gx'(r)\over(2-x)^2}>0.
\tag{96.3}
$$

The endpoint identities, including their signs, are

$$
\begin{gathered}
x(1)=K_g,\quad f_g(1)=K_g+g,\quad f_g'(1)=2K_g,\\
H_g(0)=H_g(1)=H_g'(1)=0,\qquad H_g'(0+)=2(k_g-g)>0,\\
H_g''(0+)=2(g-\sinh g)<0,\qquad
H_g''(1)=2\{g-2\tanh(g/2)\}>0.
\end{gathered}
\tag{96.4}
$$

Thus $H_g''$ strictly increases, with one zero in $(0,1)$. Consequently $H_g'$ first decreases and then increases; it is negative just left of $1$ and has precisely one zero inside $(0,1)$. It follows that $H_g>0$ on $(0,1)$. The quotient by $r(1-r)^2$ has positive continuous endpoint limits $H_g'(0+)$ and $H_g''(1)/2$. Hence some $d_g>0$ satisfies

$$
H_g(r)\ge d_gr(1-r)^2\quad(0\le r\le1),\qquad
H_g(r)\ge\tfrac12H_g''(1)(r-1)^2\quad(r\ge1).
\tag{96.5}
$$

For every $s>0$, (96.1) is nonnegative and vanishes exactly at $q=s$. Indeed, for $0\le q\le s$ it is at least $(g-K_g)(s^2-q^2)$. For $q>s$, set $r=(q-s)/q\in(0,1)$; for $q<0$, set $Q=-q$ and $r=(s+Q)/Q>1$. Homogeneity and (96.5) give, respectively,

$$
\ell_g(q;s)=q^2H_g(r)\ge d_g{s^2(q-s)\over q},\qquad
\ell_g(q;s)=Q^2H_g(r)\ge\tfrac12H_g''(1)s^2.
\tag{96.6}
$$

These estimates control both unbounded tails without claiming coercivity. The trial $q=c$ has maximum cost $O(c)$. Any axis with maximum cost at most $Cc$ must therefore obey $|q-c|\le C'$: use the first alternative alone, exclude $q<0$ and $q\ge2c$ by their quadratic lower bounds, and on $[0,c]$ and $[c,2c]$ use lower bounds $(g_1-K_{g_1})c(c-q)$ and $d_{g_1}c(q-c)/2$. For sufficiently large $c$ this also confines the infimum to a compact interval where it is attained.

Finally $f_g(r)=2k_gr-Z_gr^2/2+O(r^3)$ as $r\downarrow0$. Write $y=c-q$, $w_1=y$, $w_2=y-1$. On every fixed bounded $y$ interval, homogeneity yields uniformly

$$
{\ell_{g_j}(c-y;s_j)\over c}
=2g_jw_j+2k_{g_j}|w_j|+O(c^{-1}).
\tag{96.7}
$$

The maximum of the two limiting functions strictly decreases on $(-\infty,0]$ and strictly increases on $[1,\infty)$. On $[0,1]$ it equals $\max\{A_+y,B_-(1-y)\}$, with unique minimum $L_*$ at $y_*$. Localization and the uniform error prove (96.2) and convergence of every $o(c)$ near-minimizer. $\square$

### 96.1. Comparison with the optimized weighted geometric-mean converse

Let $C_{\rm PM}(c)$ denote §93.3's optimized weighted Kubo–Ando geometric-mean lower bound on the loss, for this same exactly centered family. Remove the common rotation $R(-ch)$ and the scalar determinants of the two middle blocks. With $u_j=g_j/2$, put $X=\operatorname{diag}(e^{u_1},e^{-u_1})$, $Y(h)=R(h)\operatorname{diag}(e^{u_2},e^{-u_2})R(h)^{\mathsf T}$ and

$$
E_\lambda(h)=\log(X\#_\lambda Y(h))-(1-\lambda)\log X-\lambda\log Y(h).
$$

This traceless real symmetric matrix is jointly analytic in $h$, the positive gaps and $\lambda$ in a neighborhood of $[0,1]$. Indeed all matrix functions are analytic on uniformly positive spectra, including $C^\lambda=\exp(\lambda\log C)$; repeated eigenvalues and endpoint weights introduce no singularity. Reflection parity gives, uniformly for $\lambda\in[0,1]$ and gaps in a compact positive set,

$$
(E_\lambda)_{HL}=\gamma_\lambda h+O(h^3),\qquad
(E_\lambda)_{HH}=\eta_\lambda h^2+O(h^4),
\tag{96.8}
$$

where $\gamma_\lambda,\eta_\lambda$ are continuous and bounded. Set $d=u_2-u_1=a/2$ and $u_\lambda=(1-\lambda)u_1+\lambda u_2$. Divided differences in the defining congruence give explicitly

$$
\gamma_\lambda=2\left\{
 {u_\lambda\sinh u_2\over\sinh u_\lambda}
 {\sinh(\lambda d)\over\sinh d}-\lambda u_2\right\}.
\tag{96.9}
$$

For example, the congruence core at $h=0$ is $\operatorname{diag}(e^d,e^{-d})$ and its off-diagonal derivative is $2\sinh u_2$; the power and logarithm divided differences are $\sinh(\lambda d)/\sinh d$ and $u_\lambda/\sinh u_\lambda$. The quotient at $d=0$ is $\lambda$. Thus $\gamma_\lambda=0$ for equal gaps and at $\lambda=0,1$, uniformly and without excluding any weight. For $d>0$ it is strictly positive at interior weights: write $S(t)=\sinh(t)/t$, $S(0)=1$. The derivative of $\log S$ strictly increases, and the equal-length intervals $[u_\lambda,u_2]$ and $[\lambda d,d]$ differ by the positive translation $u_1$. Formula (96.9) consequently gives the useful uniform bound

$$
0\le\gamma_\lambda\le2u_2\{S(u_2)/S(u_1)-1\}\longrightarrow0
\quad(a\downarrow0).
\tag{96.10}
$$

Conjugating back, its $HH$ entry is
$(E_\lambda)_{HH}\cos(2ch)+(E_\lambda)_{HL}\sin(2ch)$. Scalar sectors and removed determinants have zero log defect. Therefore the entropy deficit coefficient and its optimized value are

$$
C_\lambda(c)=\delta(2c\gamma_\lambda+\eta_\lambda),\qquad
{C_{\rm PM}(c)\over c}=2\delta\max_{0\le\lambda\le1}\gamma_\lambda+O(c^{-1}).
\tag{96.11}
$$

The $h$ remainder is uniform in $\lambda$ for each fixed $c$; no remainder uniform in unbounded $c$ is needed or asserted. The exactly calibrated tilt displacements $O_c(h^2+\max_j|v_j|)$ change the defect by $O_c((h^2+\max_j|v_j|)h^2)$, uniformly in $\lambda$, and so preserve this coefficient when $v_j=o(h^2)$. The same actual-cut transfer as in §§93,95 applies.

As $a\downarrow0$ with $\xi$ fixed,
$L_*\to(k_\xi^2-\xi^2)/k_\xi>0$, whereas $\max_\lambda\gamma_\lambda\to0$. Choose sufficiently small **positive** physical $a$, its tied $b$, and then sufficiently large fixed $c$ (also satisfying the earlier family lower bounds). Equations (96.2), (96.10)–(96.11) prove

$$
0<C_{\rm PM}(c)<\kappa_{\rm axes}(c).
\tag{96.12}
$$

Positivity follows already from $\gamma_{1/2}>0$ for large $c$. The mean converse bounds loss from below; the optimized fixed-axis PVM gives an attainable loss above that bound. Their strict separation does not prove a gap for the unrestricted collective optimum or evaluate the whole-power mixture entropy coefficient. The weighted-mean framework retains the attribution in §§91,93 to Mosonyi–Szilágyi–Weiner and Frenkel–Mosonyi–Vrana–Weiner; the addition here is the scalar global optimization and this scoped comparison.

The independent bounded replay `replay.py` checks the saddle against its concave entropy maximization, symbolic derivatives and the small-$r$ expansion, both axis tails, finite-$c$ localization, and direct high-precision $2\times2$ weighted means including endpoint weights and equal gaps. It also supplies a rational Taylor-bound certificate of the strict slope comparison for the scalar example $(g_1,g_2)=(9/10,1)$. Its saved `replay.json` supplements the proof; sampled grids do not establish its global or uniform quantifiers. No build, formal acceptance or new literature-priority claim is made.

## 追加锚（本行以下为增补区）

## 97. A quadratic loss obstruction for exact simultaneous spectral supports

Continue the physical family (92.3)–(92.4) at Theory pin `45b1d91f8dd9cb2052605a3bb2564d8b20841425`. Keep the original four-dimensional null, both literal ordinary Petz returns, exact entropy roots, and all scalar sectors. Thus $\rho=\operatorname{diag}(V,\beta,\alpha,V)$, $\delta=\beta-\alpha>0$, $\xi=\log(\beta/\alpha)$, $g_1=\xi-a>0$, $g_2=\xi>0$, $s_1=c$, $s_2=c-1$, $h_m\to0$, $\sqrt m h_m^2\to\infty$, and $v_{j,m}=o(h_m^2)$. The admissible $c>2$ is fixed before the copy limit. Increasing $c$ below means a successive limit of such physical families, with $p,a,b$ fixed.

We study a specified hard-support construction. It differs from both an arbitrary effect satisfying two global costs and the common rotated-axis readout in §§95–96. Write $C=(\sigma,r)$ for an individual vacuum/single/double pattern with counts $(n_0,l,n_2)$ and Schur label $d=l-2r$. Its spin multiplicity is $v_{l,r}=\binom lr-\binom l{r-1}$. Including that multiplicity, define

$$
\begin{aligned}
p_{C,0}&=V^{n_0+n_2}v_{l,r}(\alpha\beta)^r\beta^d,\\
q_{j,C,0}&=u_j^{n_0}w_j^{n_2}v_{l,r}(A_jB_j)^r B_j^d,
& q_{j,C,k}&=q_{j,C,0}e^{-g_j(t_j)k}.
\end{aligned}
\tag{97.1}
$$

Here $(u_j,B_j,A_j,w_j)$ are exactly (92.4); $q_{j,C,k}$ is a block eigenvalue multiplied by the spin multiplicity, in alternative $j$'s own axis. In particular it is not the probability of its null-axis number outcome in (92.16).

Let $L_j(C,R)$ be the span of the alternative-$j$ number vectors satisfying $q_{j,C,k}/p_{C,0}\le e^{-R}/(m+1)$, and put

$$
\Pi_{\mathrm{hard},m}(R)=\bigoplus_C
\operatorname{proj}\bigl(L_1(C,R)\cap L_2(C,R)\bigr)\otimes I_{v_{l,r}}.
\tag{97.2}
$$

This is an orthogonal intersection projection, not a product of the two spectral projections. Each block costs at most $(d+1)p_{C,0}e^{-R}/(m+1)$ under either alternative. Since $d+1\le m+1$ and $\sum_Cp_{C,0}\le1$, both original costs are at most $e^{-R}$. The same holds for every effect between zero and this projection.

**Theorem 97.1 (Hard-support obstruction).** Define the sufficient obstruction threshold

$$
\Gamma_{\mathrm{hard}}(c)=
\frac{c^2-1}{g_1^{-1}+(c+1)((c-1)g_2)^{-1}}.
\tag{97.3}
$$

For every fixed $\zeta<\Gamma_{\mathrm{hard}}(c)$, the null acceptance of (97.2) at $R=mI-\delta\zeta mh_m^2$ tends to zero. This remains true after any deterministic $o(mh_m^2)$ perturbation of its defining log cutoff. Consequently, for each fixed $0\le\lambda_{\mathrm{hard}}<g_1g_2/(g_1+g_2)$, acceptance tends to zero at $\zeta=\lambda_{\mathrm{hard}}c^2$ for all sufficiently large fixed $c$. It also tends to zero for every $\zeta(c)=O(c)$ whose implied constant is fixed before increasing $c$.

*Proof.* The exact block baseline scores, with no scalar factor suppressed, are

$$
\ell_{1,C}:=\log(p_{C,0}/q_{1,C,0})=m\log Z_1(t_1)-t_1(n_2+r),\qquad
\ell_{2,C}=m\log Z_2(t_2)-t_2(n_2-n_0).
\tag{97.4}
$$

Couple the null block marginal to its number $k$. By (92.16)–(92.18), $k$ is uniformly tight, $N_H=r+d-k$, $N_L=r+k$, and their full occupation-count marginal is multinomial with masses $(V,\beta,\alpha,V)$. Thus $d=m\delta+O_{\mathbb P}(\sqrt m)+O_{\mathbb P}(1)$ and $\ell_{j,C}=mI_j(t_j)+O_{\mathbb P}(\sqrt m)+O_{\mathbb P}(1)$ under this unconditioned block marginal. These are not claims about a distribution conditioned on acceptance. Exact calibration gives $I_j(t_j)=I-\delta g_js_j^2h_m^2+o(h_m^2)$.

The actual integer lower occupation cutoff is

$$
K_j(C,R)=\max\left\{0,\left\lceil
\frac{R+\log(m+1)-\ell_{j,C}}{g_j(t_j)}\right\rceil\right\},
\qquad
\frac{K_j}{dh_m^2}\xrightarrow{\mathbb P}
\vartheta_j:=\left(s_j^2-\frac{\zeta}{g_j}\right)_+.
\tag{97.5}
$$

If $K_j>d$ the span is empty. At the thresholds (97.3), both $\vartheta_j$ are strictly positive; typical blocks eventually have $K_1+K_2\le d$. The errors in (97.5), the ceiling and $\log(m+1)$ are negligible because $\sqrt m=o(mh_m^2)$.

Rotate the first alternative axis to zero. The two high coherent centers and the null center are $z_1=0$, $z_2=\tan h_m$, $z_0=\tan(ch_m)$. Simultaneous reflection handles $h_m<0$. In the spin-polynomial model $f(z)=\sum_{k=0}^d a_kz^k$ has norm $\sum_k|a_k|^2/\binom dk$. A vector in the intersection has zeros of multiplicity at least $K_j$ at $z_j$, by the rotated monomial basis. Cauchy–Schwarz gives $|f(z)|\le(1+|z|^2)^{d/2}$ for unit $f$.

Fix $R_*>c$ and put $\varrho=R_*|h_m|$. For $b_j(z)=\varrho(z-z_j)/(\varrho^2-\overline z_jz)$, the quotient $f/\prod_jb_j^{K_j}$ is analytic in the disk: its apparent poles at $z_j$ are removable. Each $b_j$ has modulus one on the boundary. The maximum modulus principle therefore gives

$$
\frac{|f(z)|^2}{(1+|z|^2)^d}
\le\left(\frac{1+\varrho^2}{1+|z|^2}\right)^d
\prod_j|b_j(z)|^{2K_j}.
\tag{97.6}
$$

The supremum over unit $f$ in the intersection is the squared norm of the coherent vector's projection there. At $z=z_0$, the log of the right side divided by $dh_m^2$ converges in probability to

$$
E(R_*,c)=R_*^2-c^2+
2\vartheta_1\log(c/R_*)+
2\vartheta_2\log\frac{R_*(c-1)}{R_*^2-c}.
\tag{97.7}
$$

This limit is uniform in every fixed $O(d^{-1/2})$ neighborhood of $z_0$, since $\sqrt d|h_m|\to\infty$, and is stable under the $o(1)$ threshold errors in (97.5).

With the positive thresholds in question, $E(c,c)=0$ and

$$
\left.\partial_{R_*}E(R_*,c)\right|_{R_*=c}
=\frac2c\left[g_1^{-1}+\frac{c+1}{(c-1)g_2}\right]
\bigl(\zeta-\Gamma_{\mathrm{hard}}(c)\bigr).
\tag{97.8}
$$

It is strictly negative under (97.3), so a fixed $R_*>c$ sufficiently close to $c$ makes (97.7) negative. Notice $\Gamma_{\mathrm{hard}}(c)<\min\{g_1c^2,g_2(c-1)^2\}$, as needed above. Also

$$
\frac{\Gamma_{\mathrm{hard}}(c)}{c^2}\longrightarrow
\frac{g_1g_2}{g_1+g_2}.
\tag{97.9}
$$

Equivalently, at $\zeta=\lambda_{\mathrm{hard}}c^2$ and $R_*=tc$, the successive large-$c$ limit of $E/c^2$ is $t^2-1-2A\log t$, with $A=2-\lambda_{\mathrm{hard}}(g_1^{-1}+g_2^{-1})$. If $A>1$, its minimum for $t>1$ is $A-1-A\log A<0$ at $t=\sqrt A$. For $\zeta=O(c)$ this gives $1-2\log2<0$ at $t=\sqrt2$. All disk, axis and family constants are chosen before $m\to\infty$. At $\lambda_{\mathrm{hard}}=g_1g_2/(g_1+g_2)$ this limiting disk expression is nonnegative; no boundary acceptance law or necessity of the threshold is asserted.

It remains to treat the mixed null. Rotate the polynomial to the null center, using local coordinate $w$. The circle $|w|=d^{-1/2}$ maps into the uniform neighborhood used in (97.7). For typical blocks, (97.6) bounds the squared normalized modulus there by $e^{-\eta dh_m^2}$ for some fixed $\eta>0$. Cauchy's coefficient bound and $(1+1/d)^d\le e$ give, for each fixed $k\le L$, uniformly over unit $f$ in the rotated intersection,

$$
\frac{|a_k|^2}{\binom dk}
\le e\,\frac{d^k}{\binom dk}e^{-\eta dh_m^2}
\le C_L e^{-\eta dh_m^2}.
\tag{97.10}
$$

Taking the supremum bounds the projected null $k$-number state's squared norm. Conditional on $C$, the actual null is the truncated geometric mixture with ratio $\alpha/\beta<1$, tensored with the normalized multiplicity identity. Its tail above $L$ is at most $(\alpha/\beta)^{L+1}/(1-\alpha/\beta)$, uniformly in $C$. First let $m\to\infty$ on typical blocks, whose marginal probability tends to one; then let $L\to\infty$. This proves vanishing acceptance for the full mixed physical null. Subordinate effects and deterministic $o(mh_m^2)$ log-cutoff perturbations obey the same bound. $\square$

For precision about bound direction, let $H_{\mathrm{hard},m}^\varepsilon$ be the best reported exponent obtainable from (97.2) and its subordinate effects at rejection at most $\varepsilon$. Nesting in $R$ and Theorem 97.1 imply

$$
\liminf_{c\to\infty}\frac1{c^2}\liminf_{m\to\infty}
\frac{mI-H_{\mathrm{hard},m}^\varepsilon}{\delta mh_m^2}
\ge\frac{g_1g_2}{g_1+g_2}.
\tag{97.11}
$$

This is an upper bound on the hard construction's exponent, equivalently a lower bound on its loss. The attained rotated-axis exponents in §§95–96 give an upper bound $O(c)$ on the unrestricted collective loss. The hard-support obstruction is therefore a restriction of this construction, and supplies no new lower bound on unrestricted loss or on the whole-power-mixture entropy loss of §93. It does not determine an optimal quadratic coefficient for hard supports.

For the original common cut, run the uncut-defined projection at internal threshold $R+CmB_m$, with $B_m=o(m^{-1/2})$. The tensor Loewner comparisons (92.23) give both actual cut costs at most $e^{-R}$. The acceptance under either actual cut null differs from the uncut acceptance by at most $C\sqrt m B_m=o(1)$. Since $mB_m=o(mh_m^2)$, the same obstruction and restricted-loss bound hold for this transferred construction. This statement concerns that uncut-defined test in the actual cut experiment; it does not assert that the cut states have the same exact spectral intersections. A signed cutoff perturbation preserves the obstruction, but a negative tightening must be accounted for in the reported budget. Equal cut nulls, exact cut Schur symmetry and $mB_m=o(1)$ are unnecessary.

The physical realization, Schur law and same-cut estimates retain the provenance of §§91–94. The additional argument is the two-zero disk bound and its transfer from coherent vectors to the actual thermal spin mixture. The accompanying `replay.py` checks full-sector block normalization and count marginals with rational arithmetic, exact finite polynomial Gram projections against (97.6), and symbolic identities (97.8)–(97.9). These bounded checks support the finite identities; the proof establishes the limits. No new literature priority, kernel verification or unrestricted optimality is claimed.

## 追加锚（本行以下为增补区）

## 98. Optimal deterministic splitting between aligned Schur axes

Continue §§95–97 at Theory revision `7bcf7ed028b84c161f9a8ee2f097b3fabea9a026`. Keep the original four-sector physical states, exact entropy roots, and common cut. Thus $\delta=\beta-\alpha>0$, $g_1=\xi-a>0$, $g_2=\xi>0$, $s_1=c$, $s_2=c-1$, $v_{j,m}=o(h_m^2)$, $h_m\to0$, and $\sqrt m\,h_m^2\to\infty$. Fix the physical parameters and sufficiently large $c$ before the copy limit; the large-$c$ limit below is successive.

Consider a finite deterministic partition of the $m$ copies into batches of sizes $n_b$, with $n_b/m\to p_b>0$ and $\sum_b p_b=1$. Batch $b$ uses §95's Schur occupation PVM at axis $-q_bh_m$, where every $q_b$ is fixed before $m\to\infty$. Classical postprocessing may use all batch outcomes. The same $h_m$ and exact moving tilts $t_{j,m}$ are used in every batch. Write $\ell_g(q;s)$ for (96.1), so losses below are divided by $\delta$, and put

$$
\ell_1(y)=\ell_{g_1}(c-y;c),\qquad
\ell_2(y)=\ell_{g_2}(c-y;c-1),\qquad
L_1=\ell_1(1)>0,\quad L_2=\ell_2(0)>0.
\tag{98.1}
$$

**Theorem 98.1 (Exact optimum within finite fixed-axis splits).** For all sufficiently large fixed $c$, the exact supporting inequality is

$$
\frac{\ell_{g_1}(c-y;c)}{L_1}
+\frac{\ell_{g_2}(c-y;c-1)}{L_2}\ge1
\qquad(y\in\mathbb R),
\tag{98.2}
$$

with equality precisely at $y=0,1$. For any specified partition and axes, its optimum common exponent at fixed rejection $0<\varepsilon<1$ is

$$
H_{\mathbf p,\mathbf q,m}^{\varepsilon}
=mI-\delta\max_{j=1,2}\left\{\sum_b p_b\ell_{g_j}(q_b;s_j)\right\}mh_m^2
+o(mh_m^2).
\tag{98.3}
$$

The smallest loss coefficient among all such finite splits is

$$
\kappa_{\rm split}(c)=\delta S_c,\qquad
S_c=\frac{L_1L_2}{L_1+L_2}.
\tag{98.4}
$$

It is attained by exactly two aligned axes, with the following fractions fixed at this $c$:

$$
\begin{array}{c|c|c}
q&\text{limiting copy fraction}&(\ell_{g_1}(q;c),\ell_{g_2}(q;c-1))\\ \hline
c&\displaystyle p_0=\frac{L_1}{L_1+L_2}&(0,L_2)\\[2pt]
c-1&\displaystyle p_1=\frac{L_2}{L_1+L_2}&(L_1,0).
\end{array}
\tag{98.5}
$$

For example take $n_0=\lfloor mp_0\rfloor$, $n_1=m-n_0$. Both label losses then converge to $S_c$. Any optimal split uses only these two axes, with total fractions (98.5), allowing repetition of an identical axis. Moreover $\kappa_{\rm split}(c)<\kappa_{\rm axes}(c)$, the best single-axis coefficient of §96. These statements also hold for the transferred readouts under the original common cut, with worst rejection over both actual cut nulls.

*Proof.* Recall $k_g=\sqrt{Z_g}=2\sinh(g/2)$ and $f_g(r)=F(1,Z_gr^2)$. The saddle equation $x^2=Z_gr^2(1-x)$ gives the one-sided analytic solution

$$
x=\frac r2\bigl(\sqrt{4Z_g+Z_g^2r^2}-Z_gr\bigr),\qquad
f_g(r)=2k_gr-\frac{Z_g}2r^2+R_g(r),\qquad
R_g^{(i)}(r)=O(r^{3-i})\quad(i=0,1,2).
\tag{98.6}
$$

For bounded $y$, put $q=c-y$ and $w=s-q$. Homogeneity of $F$ yields, on each fixed-sign side of $w=0$, up to that endpoint,

$$
\ell_g(q;s)=2gqw+2k_gq|w|+(g-\sinh g)w^2+O_{C^2}(c^{-1}).
\tag{98.7}
$$

Indeed the remainder is $q^2R_g(|w|/q)$; differentiating twice in $y$ preserves the $O(c^{-1})$ bound on every fixed bounded interval. In §96's notation set

$$
\begin{aligned}
A_+&=2(g_1+k_{g_1}),& B_-&=2(k_{g_2}-g_2),\\
D_1&=A_+-g_1+\sinh g_1>0,&
D_2&=\sinh g_2-g_2-B_->0.
\end{aligned}
\tag{98.8}
$$

For the last sign, $\sinh g+g>4\sinh(g/2)$ for $g>0$: the difference vanishes at zero and has derivative $2\cosh(g/2)(\cosh(g/2)-1)>0$. On $[0,1]$, (98.7) becomes

$$
\ell_1(y)=A_+cy-D_1y^2+O_{C^2}(c^{-1}),\qquad
\ell_2(y)=B_-(c-1)(1-y)-D_2(1-y)^2+O_{C^2}(c^{-1}).
\tag{98.9}
$$

Both functions are strictly concave for large $c$. Their exact endpoint values are $(\ell_1(0),\ell_1(1))=(0,L_1)$ and $(\ell_2(0),\ell_2(1))=(L_2,0)$. They therefore lie strictly above their respective endpoint chords in the interior, proving (98.2) on $[0,1]$ and its stated equality cases there.

For the global step, the nonnegativity and tail bounds (96.5)–(96.6) imply that any point with the left side of (98.2) at most one has $\ell_j(y)\le L_j=O(c)$ and hence lies in a fixed bounded $y$ interval, independently of large $c$. On its part with $y<0$, (98.7) gives $\ell_2'(y)=-B_-c+O(1)<0$, so $\ell_2(y)>L_2$. On its part with $y>1$, it gives $\ell_1'(y)=A_+c+O(1)>0$, so $\ell_1(y)>L_1$. Both contradict the assumed bound. This establishes the exact global inequality.

To prove (98.3), let $P_{b,m}$ and $Q_{j,b,m}$ be the exact full-outcome laws of batch $b$ under the uncut null and alternative $j$. Independence makes the full log likelihood

$$
\mathcal L_{j,m}=\sum_b\log\frac{P_{b,m}(\omega_b)}{Q_{j,b,m}(\omega_b)}
=mI-\delta\sum_b p_b\ell_{g_j}(q_b;s_j)mh_m^2
+o_{\mathbb P}(mh_m^2).
\tag{98.10}
$$

Here §95 applies to every batch because $\sqrt{n_b}\,h_m^2\to\infty$; its exact scalar, determinant and multiplicity factors are retained. Accepting when both scores exceed an internal threshold gives both original alternative costs by change of measure and attains (98.3). Conversely a binding label and §95's likelihood converse bound every classical postprocessing rule, proving the matching exponent.

For $a_j=\sum_b p_b\ell_{g_j}(q_b;s_j)$, (98.2) gives $a_1/L_1+a_2/L_2\ge1$. Thus $\max_j a_j\ge S_c$, and (98.5) attains equality. Equality forces every positive-fraction axis into the equality set of (98.2) and then forces $a_1=a_2=S_c$, giving precisely the stated fractions. Every single axis has strictly larger maximum loss, including either endpoint. The compact localization of the $O(c)$ sublevels in §96 ensures that the single-axis infimum is attained, so the strict inequality persists after optimization. $\square$

**Corollary 98.2 (A strictly positive constant correction).** With $y_*=B_-/(A_++B_-)$ as in §96,

$$
\begin{aligned}
\lim_{c\to\infty}\frac{\kappa_{\rm axes}(c)-\kappa_{\rm split}(c)}{\delta}
&=G_*:=y_*(1-y_*)\frac{B_-D_1+A_+D_2}{A_++B_-}\\
&=\frac{A_+B_-(B_-D_1+A_+D_2)}{(A_++B_-)^3}>0.
\end{aligned}
\tag{98.11}
$$

In particular $\kappa_{\rm split}(c)=\delta cA_+B_-/(A_++B_-)+O(1)$: splitting preserves the leading linear term and reduces the next, constant term by $\delta G_*$.

*Proof.* For large $c$, (98.9) makes $\ell_1$ strictly increasing and $\ell_2$ strictly decreasing on $[0,1]$. The exterior estimates above and §96's localization put the single-axis minimizer at their unique crossing $y_c\in(0,1)$, and §96 gives $y_c\to y_*$. Subtracting the exact endpoint chords in (98.9) gives uniformly on $[0,1]$

$$
\ell_1(y)-yL_1=D_1y(1-y)+O(c^{-1}),\qquad
\ell_2(y)-(1-y)L_2=D_2y(1-y)+O(c^{-1}).
\tag{98.12}
$$

At the crossing let $M_c=\ell_1(y_c)=\ell_2(y_c)=\kappa_{\rm axes}(c)/\delta$. Taking the supporting functional yields

$$
M_c-S_c=\frac{L_2D_1+L_1D_2}{L_1+L_2}\,y_c(1-y_c)+O(c^{-1}).
\tag{98.13}
$$

Since $L_1/c\to A_+$ and $L_2/c\to B_-$, this proves (98.11). $\square$

For the original common cut, retain the two uncut-defined PVMs and their fixed fractions (98.5), and accept when both full scores in (98.10) exceed $R+CmB_m$. The one-copy Loewner comparisons (92.23), tensored over all $m$ copies, give both actual cut costs at most $e^{-R}$. Under each actual cut null the rejection changes by at most $C\sqrt m B_m=o(1)$. The reverse Loewner comparison transfers the likelihood converse with exponent shift $CmB_m$. Since $B_m=o(m^{-1/2})$ and $\sqrt m\,h_m^2\to\infty$, this shift is $o(mh_m^2)$. Bracketing a fixed $\varepsilon$ by nearby rejection levels proves the same coefficient for the transferred cut readout, with worst rejection over the two actual nulls. All these comparisons act on the single full product-readout effect and retain the actual cut states.

The physical realization, Schur score theorem and cutoff estimates are inherited from §§91–96. The added result is the global supporting inequality and the resulting optimum within finite deterministic fixed-axis splits with positive limiting fractions. Adaptive readouts, growing collections of vanishing-fraction batches and the unrestricted collective coefficient remain outside this theorem. The independent `axis-splitting-audit.txt` checks the analytic argument; the checked `replay-axis-splitting.json` records the one-sided symbolic expansion and 65-digit specimens at $(g_1,g_2)=(1/2,1)$, $c=20,80,320$, including 843 supporting-grid and 24 far-axis cases. Its positive loss improvements approach $G_*\simeq0.006532985218873432$. These bounded specimens supplement the proof of the global statement; no new formal verification or literature-priority claim is made.

## 追加锚（本行以下为增补区）

## 99. A direct hard-support bound and its sharp large-shift terms

Continue §§91–98 at Theory pin `8f3882e78f341127857b37ffde30572b94f546d6`. Keep the original null, both literal collar preparations, exact entropy roots (92.3), all four Fock masses (92.4), and the exact intersection projection (97.2). In particular,

$$
g_1=\xi-a>0,\quad g_2=\xi,\quad \delta=\beta-\alpha>0,
\quad s_1=c,\quad s_2=c-1,
\quad h_m\to0,\quad \sqrt m h_m^2\to\infty,
\quad v_{j,m}=o(h_m^2).
$$

The physical parameters and an admissible sufficiently large $c$ are fixed before $m\to\infty$. Only subsequently is $c\to\infty$ taken, with $p,a,b$ fixed. No joint limit with $c=c_m$ is asserted.

Let $T_m(R)=\Pi_{\mathrm{hard},m}(R)$ of (97.2), and define its threshold exponent by

$$
H_{\mathrm{hard},m}^\varepsilon
=\sup\{R:\operatorname{Tr}\rho^{\otimes m}T_m(R)\ge1-\varepsilon\},
\qquad 0<\varepsilon<1.
\tag{99.1}
$$

Effects $0\le T\le T_m(R)$ at the same defining threshold $R$ cannot increase acceptance, so allowing them gives the same supremum. The restriction in (99.1) concerns the defining spectral cutoff; it does not optimize the actual cost exponent of an effect chosen from an unrelated, looser cutoff. Each $T_m(R)$ meets both original alternative budgets by §97.

**Theorem 99.1 (Direct bound within the original hard supports).** Put

$$
\begin{gathered}
A_c=g_1c^2,\qquad B_c=g_2(c-1)^2,\qquad
U_c=\frac{A_cB_c}{A_c+B_c},\\
L_c=\frac{c^2-1}{g_1^{-1}+(c+1)((c-1)g_2)^{-1}},\\
\ell_c^-:=\liminf_{m\to\infty}
\frac{mI-H_{\mathrm{hard},m}^\varepsilon}{\delta mh_m^2},\qquad
\ell_c^+:=\limsup_{m\to\infty}
\frac{mI-H_{\mathrm{hard},m}^\varepsilon}{\delta mh_m^2}.
\end{gathered}
\tag{99.2}
$$

Then

$$
L_c\le\ell_c^-\le\ell_c^+\le U_c.
\tag{99.3}
$$

The same bounds hold for the transferred hard construction in the original common-cut experiment, with worst rejection over both actual cut nulls and both actual cut alternative budgets. Moreover,

$$
\begin{aligned}
U_c-L_c
&=\frac{g_1g_2^2(c-1)^3}
{[g_2(c-1)+g_1(c+1)][g_2(c-1)^2+g_1c^2]},\\
0<U_c-L_c&<\frac{g_1g_2^2}{(g_1+g_2)^2},\qquad c>1,\\
U_c-L_c&\longrightarrow\frac{g_1g_2^2}{(g_1+g_2)^2}.
\end{aligned}
\tag{99.4}
$$

Consequently both envelopes have the same first two large-$c$ terms:

$$
\ell_c^\pm
=\frac{g_1g_2}{g_1+g_2}c^2
-\frac{2g_1^2g_2}{(g_1+g_2)^2}c+O(1).
\tag{99.5}
$$

No existence of a fixed-$c$ loss limit, finite-$c$ optimal coefficient, or boundary acceptance law is asserted.

### 99.1. An exact finite polynomial inside both supports

Use the null-centered spin-polynomial representation

$$
f(z)=\sum_{k=0}^d a_kz^k,\qquad
\|f\|_d^2=\sum_{k=0}^d\frac{|a_k|^2}{\binom dk}
=\frac{d+1}{\pi}\int_{\mathbb C}
\frac{|f(z)|^2}{(1+|z|^2)^{d+2}}\,d^2z.
\tag{99.6}
$$

The normalized null number vector is $\sqrt{\binom dk}z^k$. The alternative high centers in this coordinate are exactly
$z_1=-\tan(ch)$ and $z_2=-\tan((c-1)h)$. The rotated number-$k$ polynomial is proportional to
$(1+z_jz)^{d-k}(z-z_j)^k$. It follows that membership in the alternative-$j$ tail $k\ge K_j$ is equivalent to a zero of multiplicity at least $K_j$ at $z_j$. Hence the intersection in (97.2) is exactly the degree-at-most-$d$ polynomial space divisible by $(z-z_1)^{K_1}(z-z_2)^{K_2}$. These are the original two same-side centers; no reflected alternative is introduced.

Consider any deterministic block sequence with

$$
h\to0,\qquad dh^2\to\infty,\qquad
\frac{K_j}{dh^2}\to\alpha_j\ge0,\qquad
S:=\frac{\alpha_1}{c^2}+\frac{\alpha_2}{(c-1)^2}<1.
\tag{99.7}
$$

Fix an integer $J\ge0$, independently of the sequence. Eventually $N=d-K_1-K_2-J>0$. Set

$$
\begin{gathered}
b_1=\cot(ch),\qquad b_2=\cot((c-1)h),\qquad
b_0=-\frac{K_1b_1+K_2b_2}{N},\\
F_{d,J}(z)=(1+b_1z)^{K_1}(1+b_2z)^{K_2}(1+b_0z)^N,\\
\eta_d=\frac{K_1b_1^2+K_2b_2^2+Nb_0^2}{d-J}\longrightarrow S.
\end{gathered}
\tag{99.8}
$$

Every $F_{d,J}(z)P(\sqrt d z)$ with $\deg P\le J$ lies in the exact intersection. The additional factor selects trial vectors inside that intersection; it changes no physical state or spectral cutoff. We have $F_{d,J}(0)=1$ and $F'_{d,J}(0)=0$ exactly. Weighted scalar AM–GM, applied to $|1+b_iz|^2$ with weights $K_1,K_2,N$ divided by $d-J$, gives the global estimate

$$
|F_{d,J}(z)|^2\le(1+\eta_d|z|^2)^{d-J}.
\tag{99.9}
$$

Indeed the weighted linear term vanishes by $K_1b_1+K_2b_2+Nb_0=0$. This estimate holds on the whole complex plane, including its large-$|z|$ region in the spin-sphere integral. We omit zero weights when a cutoff is zero.

### 99.2. Finite Gram limits and exhaustion of the mixed null

Since $b_j=O(h^{-1})$, $K_j=O(dh^2)$, and $b_0=O(h)$, exact linear cancellation and Taylor expansion give, locally uniformly in $u\in\mathbb C$,

$$
F_{d,J}(u/\sqrt d)\longrightarrow e^{-Su^2/2}.
\tag{99.10}
$$

The quadratic coefficient tends to $-S/2$; the summed absolute cubic remainder is bounded by
$O((dh^2)^{-1/2})+O(|h|^3/\sqrt d)$ on each bounded $u$ set. Both signs of $h$ are allowed.

For each fixed $J$, the Gram matrix of
$F_{d,J}(z)(\sqrt d z)^r$, $0\le r\le J$, converges to that of $e^{-Su^2/2}u^r$ in the Bargmann–Fock norm

$$
\|f\|_{\mathcal B}^2=\pi^{-1}\int_{\mathbb C}|f(u)|^2e^{-|u|^2}\,d^2u.
\tag{99.11}
$$

To justify the integral limit globally, fix $\eta<1$ with $\eta_d\le\eta$ eventually. For $x\ge0$,

$$
\log\frac{1+\eta x}{1+x}
\le-\frac{(1-\eta)x}{1+x}.
\tag{99.12}
$$

On $|z|\le r_0$, use $u=\sqrt d z$ in (99.6). Equations (99.9)–(99.12) bound each diagonal Gram integrand by a fixed integrable Gaussian times $|u|^{2r}$. On $|z|>r_0$ the ratio $(1+\eta|z|^2)/(1+|z|^2)$ is bounded by a fixed $q<1$. Since $r\le J$,
$d^r|z|^{2r}/(1+|z|^2)^J\le d^J$; the remaining integrable factor $(1+|z|^2)^{-2}$ makes this region $O(d^{J+1}q^{d-J})$. Mixed entries follow by Cauchy–Schwarz. Locally uniform coefficient convergence and $\binom dk/d^k\to1/k!$ also give the overlaps with every fixed null number vector.

For $0\le S<1$, the increasing spaces $e^{-Su^2/2}\mathbb C[u]_{\le J}$ have dense union in $\mathcal B$. This is a standard squeezing fact: under the unitary Bargmann transform, the unitary dilation $f(x)\mapsto e^{r/2}f(e^rx)$, $\tanh r=S$, sends the Hermite basis to a complete basis whose $k$th member is $e^{-Su^2/2}$ times a degree-$k$ polynomial with nonzero leading coefficient. Thus its first $J+1$ members span precisely the displayed space.

The limiting finite Gram matrix is positive definite. The distance from any fixed null number vector to the full exact intersection is at most its distance to the trial span in (99.8). First take the block limit with $J$ fixed, using Gram and overlap convergence; then let $J\to\infty$. Density proves that the intersection projection has expectation tending to one in every fixed null number vector. No degree $J$ growing with $m$ is needed.

The actual conditional null in each block is the truncated thermal mixture
$e^{-\xi k}/Z_d$, not just its $k=0$ vector. Its mass above $k=L$ is at most $e^{-\xi(L+1)}/(1-e^{-\xi})$, uniformly in $d$. Taking the block limit for the finitely many $k\le L$ and then $L\to\infty$ proves conditional acceptance tending to one under (99.7).

### 99.3. The physical block law, threshold bounds, and the successive limit

At $R=mI-\delta\zeta mh_m^2$, use the exact $p_{C,0},q_{j,C,0}$ and cutoffs (97.1), (97.5), including every scalar, determinant and multiplicity factor. Their original null block law gives jointly

$$
d=m\delta+O_{\mathbb P}(\sqrt m)+O_{\mathbb P}(1),\qquad
\frac{K_j}{dh_m^2}\xrightarrow{\mathbb P}
\alpha_j=(s_j^2-\zeta/g_j)_+.
\tag{99.13}
$$

The exact roots give $I_j(t_j)=I-\delta g_js_j^2h_m^2+o(h_m^2)$. The count errors $O_{\mathbb P}(\sqrt m)$, ceilings and $\log(m+1)$ are negligible because $\sqrt m=o(mh_m^2)$. This uses no condition $\sqrt m h_m^4\to0$.

For $U_c<\zeta<\min(A_c,B_c)$, both $\alpha_j$ are positive and

$$
S=2-\zeta\left(\frac1{A_c}+\frac1{B_c}\right)<1.
\tag{99.14}
$$

The deterministic block argument applies uniformly on a probability-tending-to-one neighborhood of these limits: otherwise a sequence of bad blocks converging to the same parameters would contradict that argument. Acceptance is bounded by one elsewhere. Reinstating the full block probabilities proves
$\operatorname{Tr}\rho^{\otimes m}T_m(R)\to1$. Such a $\zeta$ is therefore feasible at every fixed positive rejection level eventually. Letting $\zeta\downarrow U_c$ proves $\ell_c^+\le U_c$.

The lower bound $\ell_c^-\ge L_c$ is Theorem 97.1, not a new converse. Its same-axis Blaschke exponent (97.7) satisfies

$$
E(c,c)=0,\qquad
\partial_{R_*}E(c,c)=\frac2c
\left[g_1^{-1}+\frac{c+1}{(c-1)g_2}\right](\zeta-L_c).
\tag{99.15}
$$

For $\zeta<L_c$ the derivative is negative, and a fixed radius $R_*>c$ sufficiently close to $c$ yields vanishing acceptance. The positive cutoff regime is valid since $L_c<\min(A_c,B_c)$. Threshold nesting then gives (99.3).

Algebra gives the first identity in (99.4). Each denominator factor strictly exceeds $(g_1+g_2)(c-1)$ and $(g_1+g_2)(c-1)^2$, respectively, proving its uniform constant bound. Division by the appropriate powers of $c$ gives its limit. Finally,

$$
U_c=\frac{g_1g_2}{g_1+g_2}c^2
-\frac{2g_1^2g_2}{(g_1+g_2)^2}c+O(1),
$$

so (99.3)–(99.4) imply (99.5) for both envelopes. All block limits, trial-space limits and testing bounds above are taken at fixed $c$.

### 99.4. Both actual cut nulls and the original ordinary Petz map

Delete the same remote bond in the reference and both preparation Hamiltonians, and form ordinary Petz from that cut reference and its actual retained compression, exactly as in §§91–92. The faithful compact-chart estimates (92.23) give, for every $k,j$,

$$
e^{-CB_m}\tau_j\le\widehat\tau_j\le e^{CB_m}\tau_j,
\qquad
\sup_{0\le T\le I}
|\operatorname{Tr}T(\widehat\rho_k^{\otimes m}-\rho^{\otimes m})|
\le C\sqrt m B_m=o(1).
\tag{99.16}
$$

Here $B_m=o(m^{-1/2})$. The second inequality uses $D(\widehat\rho_k\Vert\rho)=O(B_m^2)$, tensorization and Pinsker; it does not require $mB_m\to0$.

For reported threshold $R$, run the original uncut-defined projection $T_m(R+CmB_m)$. Its two uncut costs are at most $e^{-R-CmB_m}$, so tensor Loewner comparison gives each actual cut cost at most $e^{-R}$. Equation (99.16) transfers its acceptance, or its vanishing acceptance, separately to both actual nulls. The internal cutoff shift satisfies
$mB_m=o(\sqrt m)=o(mh_m^2)$ and is covered by (99.13) and §97's stable obstruction. Hence (99.3)–(99.5) hold for this transferred class at worst cut-null rejection. All exact cut entropy centers differ from $I$ by $o(h_m^2)$ and may replace it at this scale.

This implementation retains exact support in the original defining spaces of §97. It does not assert exact support in intersections reconstructed from the cut densities; small density error alone would not imply that claim. Equal cut nulls and exact cut Schur symmetry are unnecessary. The inherited exponential collar bound permits one common logarithmic cutoff.

### 99.5. Placement and attribution

The addition to the pinned manuscript is the exact cancellation polynomial (99.8), its global norm control, and its exhaustion of the actual mixed null inside the original same-side supports. Sections 23–26 of the preceding volume already treat closed bracketing and geometric-mean converses; §§77–80 give exact Gram formulations and the disjoint-cap region. Those results are retained. They do not supply this direct bound where both forbidden caps overlap. Section 97 supplies $L_c$; §§95–98 already supply attainable loss $O(c)$ through other readouts. Thus (99.5) sharpens the obstruction for this specified hard construction. It gives no quadratic converse for arbitrary effects and no improved bound on the unrestricted whole-power mixture-entropy loss.

The spin/Bargmann representation, Hermite completeness, squeezing, weighted scalar AM–GM, physical inverse chart, ordinary fermionic Petz formula, Schur decomposition and common-cut estimates retain their existing attribution. For squeezed spin semiclassics specifically, see Rousseva–Uribe, [arXiv:2008.04406](https://arxiv.org/html/2008.04406); neither squeezing nor its local Gaussian form is claimed as new.

A bounded primary-source comparison on 10 December 2026 read Mosonyi–Szilágyi–Weiner [arXiv:2011.04645v2](https://arxiv.org/html/2011.04645v2), Frenkel–Mosonyi–Vrana–Weiner [arXiv:2503.13379v5](https://arxiv.org/html/2503.13379v5), Grootveld [arXiv:2606.27442v3](https://arxiv.org/html/2606.27442v3), and Kanazawa–Yamasaki [arXiv:2605.20776v1](https://arxiv.org/html/2605.20776v1). The first two provide the inherited comparison-operator and mean framework; the latter two concern empirical-operator tests and fixed mixed-source Stein exponents. They do not evaluate the cutoff-constrained moving family in (99.1). The recent Liu–Wang [arXiv:2611.39646](https://arxiv.org/html/2611.39646) concerns unitary-query complexity with small error, and Nuradha et al. [arXiv:2611.30038](https://arxiv.org/html/2611.30038) concerns the noncommutative minimum and binary testing. Neither supplies the exact two-zero support construction here. This establishes a distinct ordinary Theory addition relative to the checked library and sources, not a worldwide priority claim.

Independent symbolic checks verify (99.4), (99.5), (99.14) and (99.15). Exact rational spin fixtures verify both same-side forbidden eigenspaces and the finite projection identities; a full four-sector exact-root diagnostic and bounded three-vector Gram quadratures supplement the analytic proof. These are research checks, not Lean/kernel verification or official acceptance. A fixed-$c$ optimal hard coefficient and boundary law, soft spectral leakage, and the unrestricted mixture coefficient remain open.

## 追加锚（本行以下为增补区）

## 100. The exact two-node hard-support loss coefficient

**Theorem 100.1 (Sharp contact for the defining hard threshold).** Continue §§91–99 at Theory pin `d7fee14d9398c4d1ecf3157c2051ba201190b762`, where §99 is merged. Use the following literal physical calibrated chart.

(i) Keep preceding-volume Proposition 2.1 and (91.1): inverse temperature one, the connected real zero-onsite Jacobi half-line with hopping $t_{\rm ref}>0$ except for $0<s_{\rm ref}<t_{\rm ref}$ on $(4,5)$, choosing $t_{\rm ref}$ sufficiently small and then $s_{\rm ref}$ sufficiently small as there. Erase site $1$, observe sites $1,2$, use four onsite and first-two-bond preparation coordinates, and form ordinary Petz from this same reference and retained compression. Work inside one compact faithful neighborhood strictly interior to its positive-bond analytic inverse chart $\mathcal F$.

(ii) In the fixed $(H,L)$ orbital order choose $0<p<1/2$ sufficiently near, and distinct from, the reference occupation, and small fixed $a,b>0$, with $a<\xi$, such that the two limiting diagonal target pairs lie in that chart and

$$
\begin{gathered}
V=p(1-p),\quad \alpha=p^2,\quad \beta=(1-p)^2,\quad
\delta=\beta-\alpha>0,\quad \xi=\log(\beta/\alpha),\quad
K=\operatorname{diag}(1-p,p),\\
\rho=\operatorname{diag}(V,\beta,\alpha,V),\quad
I_1(a)=\log(1-p+pe^a)-pa
=I_2(b)=\log[1+2V(\cosh b-1)]=I>0,\\
g_1=\xi-a>0,\qquad g_2=\xi>g_1.
\end{gathered}
\tag{100.1}
$$

The four Fock entries are vacuum, high single, low single, double. Fix **any** $c>1$, put $t=c-1$, $(s_1,s_2)=(c,t)$, and fix $0<\varepsilon<1$, all before the copy limit. Let $h_m\to0$, $\sqrt m\,h_m^2\to\infty$, and $v_{j,m}=o(h_m^2)$, allowing either sign of $h_m$.

(iii) With $\theta=\log[p/(1-p)]$ and $\ell(x)=(1+e^{-x})^{-1}$, use the literal preparations

$$
\begin{gathered}
q_1(x)=(1-p,\ell(\theta+x)),\qquad
q_2(x)=(\ell(-\theta+x),\ell(\theta+x)),\\
L_{j,m}=\operatorname{Rot}(-s_jh_m)\operatorname{diag}q_j(t_{j,m})
\operatorname{Rot}(-s_jh_m)^{\mathsf T},\qquad
W_{j,m}=\mathcal F^{-1}(K,L_{j,m}),\quad \tau_{j,m}=\rho_{L_{j,m}},\\
I_1(t_{1,m})+\delta(\xi-t_{1,m})\sin^2(ch_m)=I+v_{1,m},\\
I_2(t_{2,m})+\delta\xi\sin^2(th_m)=I+v_{2,m}.
\end{gathered}
\tag{100.2}
$$

These exact equations define the nearby roots $t_{1,m}\to a$, $t_{2,m}\to b$. Retain all scalar sectors: with $Z_1(x)=1-p+pe^x$ and $Z_2(x)=1+2V(\cosh x-1)$,

$$
\begin{aligned}
(u_1,B_1,A_1,w_1)&=(V,\beta,\alpha e^{t_1},Ve^{t_1})/Z_1(t_1),\\
(u_2,B_2,A_2,w_2)&=(Ve^{-t_2},\beta,\alpha,Ve^{t_2})/Z_2(t_2),\\
\tau_j&=u_j\oplus\bigl[\operatorname{Rot}(-s_jh)
\operatorname{diag}(B_j,A_j)\operatorname{Rot}(-s_jh)^{\mathsf T}\bigr]\oplus w_j,
\quad g_1(t_1)=\xi-t_1,\quad g_2(t_2)=\xi.
\end{aligned}
\tag{100.3}
$$

(iv) Keep exactly (97.1)–(97.5). For an individual particle pattern and Schur label $C=(\sigma,r)$ with counts $(n_0,l,n_2)$ and $d=l-2r$, use the multiplicity-inclusive baselines $p_{C,0},q_{j,C,0}$ of (97.1), and

$$
\begin{gathered}
\ell_{1,C}=m\log Z_1(t_1)-t_1(n_2+r),\qquad
\ell_{2,C}=m\log Z_2(t_2)-t_2(n_2-n_0),\\
K_j(C,R)=\max\left\{0,\left\lceil
\frac{R+\log(m+1)-\ell_{j,C}}{g_j(t_j)}\right\rceil\right\},\\
T_m(R)=\bigoplus_C\operatorname{proj}
\bigl(L_1(C,R)\cap L_2(C,R)\bigr)\otimes I_{v_{l,r}},\qquad
L_j(C,R)=\operatorname{span}\{|k;j\rangle:K_j\le k\le d\},\\
H_{\mathrm{hard},m}^{\varepsilon}
=\sup\{R:\operatorname{Tr}\rho^{\otimes m}T_m(R)\ge1-\varepsilon\}.
\end{gathered}
\tag{100.4}
$$

Equivalently the defining inequality is $q_{j,C,k}/p_{C,0}\le e^{-R}/(m+1)$, including equality; $K_j>d$ gives the zero space. This is the orthogonal intersection projection. Effects $0\le T\le T_m(R)$ at this same defining threshold have the same optimal exponent. The reported $R$ is not an optimized cost of an effect selected from another, looser cutoff.

For $0\le\zeta<\min\{g_1c^2,g_2t^2\}$ on the initial merged interval define

$$
\begin{gathered}
\alpha_1=c^2-\zeta/g_1,\quad \alpha_2=t^2-\zeta/g_2,\quad
\sqrt{\alpha_1}+\sqrt{\alpha_2}>1,\quad A=\alpha_1+\alpha_2,\quad\Delta=\alpha_1-\alpha_2,\\
A=y^2-\tfrac12+\frac{\Delta^2}{2y^4},\qquad
y>1,\quad |\Delta|<y^2,\quad
\mu=\Delta/y^2,\quad \varrho=y+(1-\mu)/2.
\end{gathered}
\tag{100.5}
$$

There is a unique contact $J_c$ on this interval with $\varrho(J_c)=c$. Equivalently $\sigma_c$ is the unique root in $0<\sigma<\min\{1,t\}$ of the cubic equation

$$
g_1\sigma(c+1-\sigma)^2=g_2(1-\sigma)(t-\sigma)^2,
\qquad J_c=g_1\sigma_c(c+1-\sigma_c)^2.
\tag{100.6}
$$

With the bounds of Theorems 97.1 and 99.1, now evaluated at this fixed $c>1$,

$$
\begin{gathered}
L_c=\frac{c^2-1}{g_1^{-1}+(c+1)/(tg_2)},\qquad
U_c=\left[\frac1{g_1c^2}+\frac1{g_2t^2}\right]^{-1},\\
L_c<J_c<U_c,\qquad
\lim_{m\to\infty}\frac{mI-H_{\mathrm{hard},m}^{\varepsilon}}
{\delta mh_m^2}=J_c.
\end{gathered}
\tag{100.7}
$$

More precisely, for every fixed real $\zeta$ and every deterministic $o(mh_m^2)$ threshold perturbation,

$$
R_m(\zeta)=mI-\delta\zeta mh_m^2+o(mh_m^2),\qquad
\operatorname{Tr}\rho^{\otimes m}T_m(R_m(\zeta))\longrightarrow
\begin{cases}0,&\zeta<J_c,\\1,&\zeta>J_c.\end{cases}
\tag{100.8}
$$

Both original alternative costs are at most $e^{-R}$. The same coefficient and strict-side laws hold for the transferred uncut-defined projection in the actual common-cut experiment, with both actual alternative budgets and maximum rejection over both actual cut nulls, as specified in (100.27) below. Acceptance at equality $\zeta=J_c$ is unresolved.

*Proof.* The physical inverse and ordinary Petz identification are preceding-volume Proposition 2.1 and (91.1). The exact-root proof (91.8)–(91.9) applies to every fixed $c>1$: $I_j'(t_{j,*})>0$, $\sin^2(s_jh)=O_c(h^2)$, and $t_j-t_{j,*}=O_c(h^2+\max|v_j|)$. Thus all targets converge to the same interior chart points and remain literal positive-bond preparations. The extra large-$c$ conditions (92.2) concern the separate positive-mean-defect and readout comparisons; those conclusions are not extended here.

### 100.1. The actual Jordan domain and its signed comparison function

For any positive merged masses in (100.5), the right side defining $y$ is strictly increasing on $y>\max\{1,\sqrt{|\Delta|}\}$. Its lower endpoint is $|\Delta|$ if $|\Delta|\ge1$, and $(1+\Delta^2)/2$ otherwise. Positivity and strict overlap give $A$ strictly above that endpoint (square $2\sqrt{\alpha_1\alpha_2}>1-A$ when $A<1$). This proves existence, uniqueness and smooth dependence. Put

$$
\eta=1/y,\quad R_0=(y+\Delta/y)/2,\quad Y_0=(y-\Delta/y)/2,
\quad V_0=(1-\eta^2)Y_0,\qquad
f(v)=-c+R_0v+\frac{V_0v}{1-\eta v},\quad\Omega=f(\mathbb D).
\tag{100.9}
$$

Here $R_0,Y_0,V_0>0$ and $0<\eta<1$. The divided difference is $R_0+V_0/[(1-\eta v)(1-\eta u)]$. Both denominator factors have positive real part on a neighborhood of the closed disk, so their product cannot be negative real. The divided difference and its diagonal limit never vanish. Thus $f$ is univalent near $\overline{\mathbb D}$, with nonzero derivative and analytic Jordan image boundary. Direct calculation gives

$$
\begin{gathered}
f(0)=-c,\quad f(\eta)=-t,\quad
S(f(v))=f(1/v)=-c+R_0/v+V_0/(v-\eta),\\
\operatorname{Res}_{-c}S=R_0f'(0)=\alpha_1,\qquad
\operatorname{Res}_{-t}S=V_0f'(\eta)=\alpha_2,\qquad
\int_\Omega H\,dA=\pi\sum_j\alpha_jH(-s_j).
\end{gathered}
\tag{100.10}
$$

The quadrature identity follows first for holomorphic functions from Cauchy–Green and residues. It holds for every harmonic function continuous on the closure: pull back to the disk, approximate continuous boundary data uniformly by trigonometric polynomials, extend harmonically, and push forward by $f^{-1}$. These approximants extend across the analytic boundary; the maximum principle gives uniform convergence, which passes both the integral and the node values to the limit.

Use Euclidean area and Laplacian, $\partial_w=(\partial_x-i\partial_y)/2$. Let $H_\Omega$ denote the harmonic extension of boundary data $|w|^2$, and set

$$
\begin{gathered}
b_1=f^{-1},\qquad b_2=\frac{f^{-1}-\eta}{1-\eta f^{-1}},\qquad
\mathfrak u=H_\Omega-|w|^2+2\sum_j\alpha_j\log|b_j|,\\
\Delta_w\mathfrak u=-4+4\pi\sum_j\alpha_j\delta_{-s_j},\qquad
\mathfrak u|_{\partial\Omega}=0,\quad
\partial_n\mathfrak u|_{\partial\Omega}=0,\quad
\partial_w\mathfrak u=S(w)-\bar w.
\end{gathered}
\tag{100.11}
$$

For the normal derivative, Green's identity, with small circles excised at the logarithmic poles, and (100.10) give $\int_{\partial\Omega}H\partial_n\mathfrak u=0$ for every harmonic extension of smooth boundary data. Taking boundary data $\partial_n\mathfrak u$ makes this the integral of its square. The tangential derivative also vanishes. Consequently $\partial_w\mathfrak u+\bar w-S(w)$ has removable poles with zero boundary values; maximum modulus proves the last identity.

We need the sign on the whole domain. An interior critical point $w=f(v)$ away from $v=0,\eta$ satisfies

$$
(1-\eta/v)(1-\eta\bar v)=-V_0/R_0,\qquad
\operatorname{Im}[(1-\eta/v)(1-\eta\bar v)]
=\frac{\eta\operatorname{Im}v}{|v|^2}
(1+|v|^2-2\eta\operatorname{Re}v).
\tag{100.12}
$$

The last parenthesis is $|v-\eta|^2+1-\eta^2>0$, so $v$ is real. The product is positive on $(-1,0)$ and $(\eta,1)$, and increases strictly from $-\infty$ to $0$ on $(0,\eta)$. There is exactly one critical point. At it write $E=1-\eta/v<0$, $F=1-\eta v>0$, so $V_0=-R_0EF$. Then

$$
S'(f(v))=\frac{F}{v^2E}<-1,\qquad
\mathfrak u_{xx}=2(S'-1)<0,\quad
\mathfrak u_{yy}=-2(S'+1)>0,\quad \mathfrak u_{xy}=0.
\tag{100.13}
$$

Indeed $F+v^2E=1-2\eta v+v^2>0$. Thus the sole critical point is a saddle. Zero boundary values and negative-infinite node limits would force an interior maximum if $\mathfrak u$ were positive anywhere, or if it had an interior zero after positivity was excluded. Hence $\mathfrak u<0$ throughout $\Omega$ off the nodes. Extending it by zero gives a $C^1$, locally $C^{1,1}$ function away from those nodes, with no interface measure in its Laplacian. The positive Taylor coefficients of $f(v)+c$ show that the rightmost real part is $f(1)=-c+\varrho$.

### 100.2. Unique contact and strict comparison for every $c>1$

Differentiation of (100.5) gives

$$
d\varrho=\frac{dA-d\Delta/y}{2(y-\mu)},\qquad
\partial_{\alpha_1}\varrho=\frac{1-1/y}{2(y-\mu)}>0,\qquad
\partial_{\alpha_2}\varrho=\frac{1+1/y}{2(y-\mu)}>0.
\tag{100.14}
$$

Therefore $\varrho$ decreases strictly with $\zeta$. At zero, $y^2=A+(1-\mu^2)/2>c^2+t^2$, so $\varrho>c$. At the first positive endpoint of the positive merged interval there are just three possibilities. If both masses stay positive and their square-root sum reaches one, $y\to1$ and $\varrho\to1+\sqrt{\alpha_2}<1+t=c$. If $\alpha_2\to0$ first, $\alpha_1\ge1$ there and $\varrho\to\sqrt{\alpha_1}<c$. If $\alpha_1\to0$ first, $\alpha_2\ge1$ and $\varrho\to1+\sqrt{\alpha_2}<c$. The inequalities use the positive endpoint parameter, hence $\alpha_j<s_j^2$; coincident touching/zero endpoints have the same limits. Thus contact is unique and strictly inside the positive merged regime, without an assumption about geometry at $U_c$.

At contact put $\sigma=c-y=(1-\mu)/2$ and $\mathfrak b=\sigma(1-\sigma)>0$. Then $0<\sigma<\min\{1,t\}$ and

$$
\begin{gathered}
\alpha_1=(1-\sigma)(y^2-\sigma),\qquad
\alpha_2=\sigma(y^2-1+\sigma),\\
c^2-\alpha_1=\sigma(y+1)^2,\qquad
t^2-\alpha_2=(1-\sigma)(y-1)^2,\\
\left[g_1^{-1}+\frac{c+1}{tg_2}\right](J_c-L_c)
=\frac{\sigma^2(y+1-\sigma)}t>0,\\
\frac{\alpha_1}{c^2}+\frac{\alpha_2}{t^2}-1
=\frac{\mathfrak b(y^2-1+\mathfrak b)}{c^2t^2}
=1-J_c\left[\frac1{g_1c^2}+\frac1{g_2t^2}\right]>0.
\end{gathered}
\tag{100.15}
$$

This proves both strict bounds in (100.7). Equality of the two gap-weighted deficits gives (100.6). Conversely any root in its stated interval gives these positive contact masses with $y=c-\sigma>1$. The ratio $(1-\sigma)(t-\sigma)^2/[\sigma(c+1-\sigma)^2]$ decreases strictly from infinity to zero on that interval: its logarithmic derivative is $-1/(1-\sigma)-1/\sigma-4/[(c-\sigma)^2-1]<0$. Thus (100.6) selects precisely this contact for all $c>1$.

For an exact auxiliary finite-spin/planar coefficient example,

$$
\begin{gathered}
c=3,\quad g_1=9/49,\quad g_2=1,\quad \sigma_c=1/2,\quad
J_c=9/8,\quad\alpha_1=\alpha_2=23/8,\\
y=5/2,\quad\eta=2/5,\quad R_0=Y_0=5/4,\quad V_0=21/20,
\qquad L_c=72/67<9/8<324/277=U_c.
\end{gathered}
\tag{100.16}
$$

Its equal-charge quadrature domain is the classical Neumann oval. This is an exact scalar model example; no verified inverse-chart radius places these particular gap values in the literal collar. The physical theorem uses (i)–(iii), rather than inferring physical admissibility from this example.

### 100.3. Finite charges, a global metric, and polynomial sufficiency

Fix $\zeta>J_c$ close enough that the masses remain positive and merged. The domain lies strictly left of zero. By smooth dependence choose a fixed $0<\lambda<1$ sufficiently close to one that replacing its masses by $\alpha_j/\lambda$ retains that strict spatial margin. Consider any deterministic sequence $h\to0$, $n=dh^2\to\infty$, $K_j/n\to\alpha_j$. Set

$$
\begin{gathered}
z_j=-\tan(s_jh),\quad\omega_j=z_j/h,\quad
\ell_h=\omega_2-\omega_1=1+O_c(h^2)>0,\quad
\gamma_j=\frac{K_j}{n\lambda\ell_h^2},\\
\Omega_{d,h}=\omega_1+\ell_h\Omega^\gamma,\qquad
u_{d,h}(w)=\lambda\ell_h^2\mathfrak u^\gamma((w-\omega_1)/\ell_h),\\
\Delta_wu_{d,h}=-4\lambda\mathbf1_{\Omega_{d,h}}
+4\pi\sum_j(K_j/n)\delta_{\omega_j}.
\end{gathered}
\tag{100.17}
$$

Here $\Omega^\gamma,\mathfrak u^\gamma$ are (100.9)–(100.13) translated to nodes $0,1$, with masses $\gamma_j$, and extended by zero. These exact domains are uniformly bounded, uniformly separated to the left of zero, and $u_{d,h}\le0$ with zero boundary value and gradient. Its node singularity is exactly $2(K_j/n)\log|w-\omega_j|$. Both factors $\lambda$ and $\ell_h^2$ in the charges are necessary.

For $K_\Sigma=K_1+K_2<d$ and $P(z)=\prod_j(z-z_j)^{K_j}$ define

$$
\begin{gathered}
\phi_0=(d+2)\log(1+|z|^2)-2\log|P(z)|,\qquad
\phi=\phi_0+n u_{d,h}(z/h),\\
\phi_{z\bar z}=\frac{d+2}{(1+|z|^2)^2}
-d\lambda\mathbf1_{h\Omega_{d,h}},\qquad
\phi\le\phi_0,\quad\phi=\phi_0\ \text{off }h\Omega_{d,h},\\
\phi(z)=2(d+2-K_\Sigma)\log|z|+O(1)\quad(|z|\to\infty).
\end{gathered}
\tag{100.18}
$$

The logarithms cancel exactly, since $n(K_j/n)\log|z/h-\omega_j|=K_j\log|z-z_j|-K_j\log|h|$. Define the remaining smooth expression at each node. Boundary value and gradient matching give a global real $C^1$, locally $C^{1,1}$ weight, with no residual Dirac or interface measures. On its modified region $|z|=O(|h|)$, curvature is at least $d(1-\lambda)/2$ eventually; elsewhere it is $(d+2)/(1+|z|^2)^2>0$.

For clarity, the precise weighted $L^2$ estimate used here is

$$
\bar\partial F=f,\qquad
\int_{\mathbb C}|F|^2e^{-\psi}\,dA
\le\int_{\mathbb C}\frac{|f|^2}{\psi_{z\bar z}}e^{-\psi}\,dA,
\qquad\bar\partial=\partial/\partial\bar z.
\tag{100.19}
$$

For smooth strictly subharmonic $\psi$ and compactly supported $f$, this is the planar Hörmander estimate. Its normalization and hypotheses follow directly from weighted integration by parts on compactly supported forms $a\,d\bar z$:
$\|\bar\partial_\psi^*(a\,d\bar z)\|_\psi^2=\|\bar\partial a\|_\psi^2+\int\psi_{z\bar z}|a|^2e^{-\psi}$.
Inverse-curvature Cauchy–Schwarz bounds the functional $\bar\partial_\psi^*a\mapsto\langle f,a\rangle_\psi$; Hahn–Banach and Riesz give $F$ and its distributional equation. No global curvature infimum is required. For the present $\phi$, convolve with a nonnegative compactly supported smooth mollifier. The smooth weights remain strictly subharmonic. For each finite block let the smoothing scale tend to zero: on the support used below weights and curvatures converge smoothly with a common positive lower bound. Local weak $L^2$ compactness on an exhaustion and lower semicontinuity give (100.19) for $\phi$. No quadratic term altering growth at infinity is added.

Use the exact spin norm (99.6), also for measurable functions when taking its integral. Its polynomial model and exact divisor characterization were proved in §99.1:

$$
\|p\|_d^2=\frac{d+1}{\pi}\int_{\mathbb C}|p|^2(1+|z|^2)^{-d-2}\,dA,
\quad e_{d,k}(z)=\sqrt{\binom dk}z^k,\quad
\mathcal M_d=P\mathbb C[z]_{\le d-K_\Sigma}.
\tag{100.20}
$$

Fix $k$. Choose $\chi\in C_c^\infty(\mathbb C)$ equal to one on $|w|\le r_0$, supported in $|w|<r_1$, $0\le\chi\le1$, with the closed $r_1$-disk uniformly disjoint from $\Omega_{d,h}$. The smooth compactly supported $q_{\rm loc}=\chi(z/h)e_{d,k}/P$ has no node singularities. Its $\bar\partial$ is supported on $A_h=\{r_0|h|\le|z|\le r_1|h|\}$. There $\phi=\phi_0$, curvature is comparable to $d$, and $|\bar\partial\chi(z/h)|\le C/|h|$. Equation (100.19) gives

$$
\bar\partial F=\bar\partial q_{\rm loc},\qquad
\int|F|^2e^{-\phi}\,dA
\le\frac Cn\int_{A_h}|e_{d,k}|^2(1+|z|^2)^{-d-2}\,dA.
\tag{100.21}
$$

All $P$ factors cancel exactly on this annulus. The function $q=q_{\rm loc}-F$ has finite $L^2(e^{-\phi}dA)$ norm and is entire by the distributional Cauchy–Riemann equation: local mollifications are holomorphic on smaller disks, converge in $L^2_{\rm loc}$, and the holomorphic mean-value bound gives their locally uniform holomorphic limit. For each finite block (100.18) compares this weight at infinity to $|z|^{-2(d+2-K_\Sigma)}$, with positive block-dependent constants. Circle orthogonality and Tonelli applied to $q=\sum a_lz^l$ require convergence of $\int_{r_*}^\infty r^{2l-2(d+2-K_\Sigma)+1}\,dr$ for every nonzero $a_l$. It diverges for $l\ge d+1-K_\Sigma$, including logarithmically at equality. Therefore

$$
\deg q\le d-K_\Sigma,\qquad p_{d,k}=Pq\in\mathcal M_d,\qquad
\|PF\|_d^2\le\frac Cn\frac{d+1}{\pi}
\int_{A_h}|e_{d,k}|^2(1+|z|^2)^{-d-2}\,dA.
\tag{100.22}
$$

The integral norm of $PF$ makes no holomorphic assertion about $F$. For $x=|z|^2$, the exact normalized radial law of $e_{d,k}$ is

$$
(d+1)\binom dk x^k(1+x)^{-d-2}\,dx,\qquad
\mathbb E x=\frac{k+1}{d-k},\qquad
\|e_{d,k}-p_{d,k}\|_d^2=O_k(n^{-1})\longrightarrow0.
\tag{100.23}
$$

Indeed the radial mean follows from the beta integral. Markov bounds the mass outside $r_0|h|$ by $(k+1)/[(d-k)r_0^2h^2]=O_k(n^{-1})$. Thus the cutoff tail is $O_k(n^{-1})$ in squared norm and (100.22) is $O_k(n^{-2})$; use $p_{d,k}=\chi e_{d,k}-PF$. This proves fixed-number projection tending to one with only $dh^2\to\infty$, without a power-of-$d$ loss or an additional $dh^2/\log d$ hypothesis. For larger $\zeta>J_c$, nesting from a fixed nearby $\zeta'\in(J_c,\zeta)$ extends sufficiency even after topology changes or a charge vanishes.

### 100.4. The opposite strict side and restoration of the experiment

Fix $0\le\zeta<J_c$. Form the exact-charge domains (100.17) with $\lambda=1$. They converge to the domain (100.9), whose real interval $(f(\eta),f(1))$ contains zero. Pulling the Dirichlet data back by the convergent rational maps to the fixed unit circle, the Poisson formula gives convergence of their harmonic extensions on compact sets. Thus the strict sign above gives $u_{d,h}\le-\epsilon_0<0$ on a fixed small disk about zero. Let $H_{d,h}$ be the harmonic extension of $|w|^2$ and let $G_{d,h}$ be a holomorphic function with real part $H_{d,h}$; simple connectedness ensures its existence. Let $b_{j,d,h}$ be the exact-node Blaschke factors. For every unit $p\in\mathcal M_d$, the spin evaluation bound $|p(hw)|^2\le(1+h^2|w|^2)^d\le e^{n|w|^2}$ makes
$p(hw)e^{-nG_{d,h}(w)/2}/\prod_j b_{j,d,h}(w)^{K_j}$ analytic with boundary modulus at most one. Its node singularities are removable. Maximum modulus gives

$$
|p(hw)|^2\le e^{n(|w|^2+u_{d,h}(w))},\qquad
\frac{|[z^k]p|^2}{\binom dk}
\le C\frac{d^k}{\binom dk}e^{-\epsilon_0 n}
\longrightarrow0\quad(k\text{ fixed}).
\tag{100.24}
$$

For the second inequality use Cauchy's estimate on $|z|=d^{-1/2}$, where $|w|=n^{-1/2}$, and $d^k/\binom dk\to k!$. Taking the supremum over unit $p$ gives fixed-number projection tending to zero. Negative $\zeta$ follows from nesting at $\zeta=0$. Smooth dependence also proves stability under $o(1)$ charge errors. All formulas use $\omega_j=-\tan(s_jh)/h$, even in $h$; $z=hw$ is holomorphic for either sign and all estimates use $h^2$ or $|h|$.

We reuse, without duplicating, the full physical block-law proof (97.4)–(97.5), its coupling (92.16)–(92.18), and (99.13). Under the original **unconditioned** null marginal $p_{C,0}Z_d$, $Z_d=\sum_{k=0}^de^{-\xi k}$, they give

$$
\begin{gathered}
d=m\delta+O_{\mathbb P}(\sqrt m)+O_{\mathbb P}(1),\qquad
\ell_{j,C}=mI-\delta g_js_j^2mh_m^2+o_{\mathbb P}(mh_m^2),\\
\frac{K_j}{dh_m^2}\xrightarrow{\mathbb P}(s_j^2-\zeta/g_j)_+,\qquad
\Pr\{k>L\mid C\}\le\frac{e^{-\xi(L+1)}}{1-e^{-\xi}}.
\end{gathered}
\tag{100.25}
$$

These identities retain every vacuum/double factor and spin multiplicity. Count errors, ceilings and $\log(m+1)$ are negligible because $\sqrt m=o(mh_m^2)$; higher Taylor terms are $o(mh_m^2)$ since $h_m\to0$. There is no assumption $\sqrt m\,h_m^4\to0$. The deterministic arguments apply on probability-tending-to-one parameter neighborhoods: otherwise choose a contradicting sequence of bad blocks converging to the asserted limits. First apply (100.23) or (100.24) for finitely many $k\le L$, then exhaust the thermal tail in (100.25), exactly as in §99.2. Bounded conditional acceptance permits averaging and proves (100.8) for the actual mixed null.

The finite budget proof following (97.2) applies unchanged: each block costs at most $(d+1)p_{C,0}e^{-R}/(m+1)$, $d+1\le m+1$, and $\sum_Cp_{C,0}\le1$. Positivity makes the projection maximize acceptance over $0\le T\le T_m(R)$. Nesting brackets (100.4) between thresholds at any $\zeta_-<J_c<\zeta_+$; then $\zeta_\pm\to J_c$ proves (100.7) for every fixed $0<\varepsilon<1$, without a boundary law.

For the actual cut delete the same remote bond $(N_m,N_m+1)$ in the reference and both preparation Hamiltonians, and recompute ordinary Petz with the cut reference and its actual retained compression. Let $\widehat\rho_{k,m}$, $\widehat\tau_{j,m}$, $k,j=1,2$, be the resulting actual nulls and alternatives. Take the inherited uniform collar bound $B_m\le C_0e^{-c_0(N_m-4)}=o(m^{-1/2})$. Equations (92.23), (99.16), and the proof of §99.4 give

$$
e^{-CB_m}\tau_{j,m}\le\widehat\tau_{j,m}\le e^{CB_m}\tau_{j,m},\qquad
\sup_{0\le T\le I}|\operatorname{Tr}T(\widehat\rho_{k,m}^{\otimes m}-\rho^{\otimes m})|
\le C\sqrt m B_m=o(1).
\tag{100.26}
$$

The second estimate uses the faithful-chart bound $D(\widehat\rho_{k,m}\Vert\rho)=O(B_m^2)$, tensorization and Pinsker, as proved there. Choose the same sufficiently large $C$ for both labels and run

$$
\begin{gathered}
\widehat T_m(R)=T_m(R+CmB_m),\qquad
\operatorname{Tr}\widehat\tau_{j,m}^{\otimes m}\widehat T_m(R)\le e^{-R}
\quad(j=1,2),\\
\max_{k=1,2}\operatorname{Tr}\widehat\rho_{k,m}^{\otimes m}
(I-\widehat T_m(R_m(\zeta)))\longrightarrow
\begin{cases}1,&\zeta<J_c,\\0,&\zeta>J_c.\end{cases}
\end{gathered}
\tag{100.27}
$$

Tensor Loewner order gives both actual costs, and (100.26) transfers acceptance separately to both actual nulls. Since $mB_m=o(mh_m^2)$, the internal positive shift is covered by (100.25). Monotonicity under each actual null makes $\widehat T_m(R)$ minimize worst rejection among its subordinate effects; the same bracketing gives coefficient $J_c$. Each actual cut entropy center differs from $I$ by $O(B_m)=o(h_m^2)$, so it may replace $I$ at this scale. No equality of the cut nulls, exact cut Schur symmetry, or condition $mB_m\to0$ is used. This is the transferred construction; no intersection rebuilt from cut densities is asserted. $\square$

### 100.5. Placement and attribution

The evaluated candidate in this paper is precisely §97's defining-threshold hard intersection projection, together with its subordinate effects. Sections 95–98 already give other readouts with attainable loss $O(c)$; (100.7) evaluates the quadratic-loss candidate, not the unrestricted collective optimum or the whole-power-mixture entropy coefficient of §93. Acceptance at critical contact remains unresolved. For this original moving experiment, finite-threshold equality between the full unrestricted operator-spectral acceptance and the comparison-envelope prediction also remains unresolved. Theorem 100.1 closes the fixed-$c$ coefficient question left open in §99 while retaining Theorems 97.1 and 99.1 and their successive large-$c$ consequences. Preceding-volume §§23–26 and §§77–80 retain their earlier bracketing, mean-converse and finite-Gram results; their proofs are not repeated.

The physical inverse and ordinary fermionic Petz formula retain the attribution of preceding-volume Proposition 2.1 and (91.1), including Swingle–Wang, [arXiv:1811.04956v3, Eq. (7), §III](https://arxiv.org/html/1811.04956v3). The geometric-mean comparison is Mosonyi–Szilágyi–Weiner, *On the error exponents of binary state discrimination with composite hypotheses*, IEEE Trans. Inf. Theory 68 (2022), 1032–1067, [Lemma IV.1 and (IV.95)–(IV.97)](https://arxiv.org/html/2011.04645v2); its geometric mean is a generally unnormalized positive comparison operator for a converse. Their Theorem IV.3 uses a doubled, symmetrized state construction. The weighted comparison-operator framework is further developed by Frenkel–Mosonyi–Vrana–Weiner, [arXiv:2503.13379v5, §§II, IV–V](https://arxiv.org/html/2503.13379v5). These results do not evaluate (100.4).

Rational quadrature domains, Schwarz residues and the equal-charge Neumann oval are classical: Aharonov–Shapiro, *Domains on which analytic functions satisfy quadrature identities*, J. Analyse Math. 30 (1976), 39–73; Gustafsson, *Quadrature identities and the Schottky double*, Acta Appl. Math. 1 (1983), 209–240. The inspected primary exposition Gustafsson–Tkachev, [arXiv:1101.0799v1, §4, Proposition 1, §7.2, (21)–(24)](https://arxiv.org/html/1101.0799v1), supplies that attribution and the two-disk/Neumann-oval comparison. Equations (100.9)–(100.13) prove the particular univalence, harmonic extension and global sign needed here; harmonic quadrature alone is not used to select an obstacle solution.

The weighted method is Hörmander, *$L^2$-estimates and existence theorems for the $\bar\partial$ operator*, Acta Math. 113 (1965), 89–152, [doi:10.1007/BF02391775](https://doi.org/10.1007/BF02391775). The exact planar estimate is derived in (100.19). Close primary precedents are Berman, [arXiv:math/0702357v2, proof of Theorem 3.7, (3.17), Theorem 3.9](https://arxiv.org/html/math/0702357v2); Ross–Singer, [arXiv:1312.1145v3, Theorem 3.3, (3.6)–(3.7)](https://arxiv.org/html/1312.1145v3); and Hedenmalm–Wennman, [arXiv:1805.00854v2, §3.5](https://arxiv.org/html/1805.00854v2). They use cutoff correction, inverse local curvature and growth forcing polynomial degree. Ross–Singer's Proposition 2.13 uses the normalized logarithm of a holomorphic section as a singular plurisubharmonic potential with a prescribed lower bound on its Lelong number. Our $\mathfrak u$ is the signed comparison function (100.11). Their fixed-potential/divisor asymptotics are not invoked for this moving finite-spin array.

Derivation provenance is the owner's `two-node-owner-proof.txt` and `two-node-matching-owner-proof.txt` in `jacobi-weighted-bargmann`; consolidation uses the independently approved `jacobi-two-node-matching-review/section-100-matching-proof.txt` and its `terminal.txt`, and the publication-style converse in `jacobi-two-node-review/theory-append.txt`. The mathematical proof is given above, including the all-$c$ endpoint argument and finite-degree construction. The scoped addition is the exact contact coefficient and its literal testing transfer, with classical geometry and $L^2$ methods fully attributed; no worldwide priority, formal verification or official acceptance is claimed.

## 追加锚（本行以下为增补区）

## 101. The exact spherical-contact Gaussian law for the hard threshold

**Theorem 101.1 (Gaussian refinement of the defining hard cutoff).** Continue the literal physical chart and preparations (i)–(iv) of Theorem 100.1, with all four Fock masses, ordinary Petz from the same reference and retained compression, and the exact intersection projection and threshold supremum (100.4). The original family satisfies (92.2); the extension to another fixed $c>1$ has precisely Theorem 100.1's physical admissibility hypotheses. Fix $c$ before taking limits. Retain the full regime

$$
h_m\to0,\qquad L_m:=\sqrt m\,h_m^2\to\infty,\qquad
v_{j,m}=o(h_m^2).
\tag{101.1}
$$

Either sign of $h_m$ is allowed. Use the **actual roots** $t_{j,m}$ of (100.2), $g_{1,m}=\xi-t_{1,m}$, $g_{2,m}=\xi$, and $s_1=c,s_2=c-1$. Let $J_c,y,\mu$ be the planar contact of (100.5)–(100.6), put $\gamma_j^*=s_j^2-J_c/g_j$, and write

$$
\nu_1=\frac{1-1/y}{2(y-\mu)}>0,\qquad
\nu_2=\frac{1+1/y}{2(y-\mu)}>0,\qquad
q_j=\frac{\nu_j/g_j}{\nu_1/g_1+\nu_2/g_2}.
\tag{101.2}
$$

Here $g_1=\xi-a$, $g_2=\xi$. Define the smooth local spherical tip $\eta_e(\omega_1,\omega_2;\gamma_1,\gamma_2)$ by the construction below, for background $p_e(w)=e^{-1}\log(1+e|w|^2)$, $p_0(w)=|w|^2$. Set

$$
\begin{gathered}
\omega_{j,m}=-\frac{\tan(s_jh_m)}{h_m},\qquad
\bar\gamma_{j,m}(R)=\frac{R-mI_j(t_{j,m})}{m\delta h_m^2g_{j,m}},\\
\eta_{h_m^2}(\omega_{1,m},\omega_{2,m};
\bar\gamma_{1,m}(\bar R_m),\bar\gamma_{2,m}(\bar R_m))=0,\\
\bar R_m=mI-\delta J_cmh_m^2+o(mh_m^2).
\end{gathered}
\tag{101.3}
$$

There is a unique local solution $\bar R_m$ for all sufficiently large $m$. This is a deterministic, exact finite-$m$ geometric centering convention; it retains the full entropy roots and angles. It omits only the cutoff's $\log(m+1)$ and bounded thermal correction, both negligible at the scale $\sqrt m$. With $\Phi$ the standard normal distribution function, put

$$
\begin{gathered}
Q=(y-1)g_2+(y+1)g_1,\qquad
q_1=\frac{(y-1)g_2}{Q},\quad q_2=\frac{(y+1)g_1}{Q},\\
\sigma_{\mathrm{hard},c}^2
=V\big[(q_1a+q_2b)^2+(q_2b)^2\big]>0.
\end{gathered}
\tag{101.4}
$$

Then for every fixed $s\in\mathbb R$ and $0<\varepsilon<1$,

$$
\begin{aligned}
\operatorname{Tr}\rho^{\otimes m}
 [I-T_m(\bar R_m+\sqrt m\,s)]
&\longrightarrow\Phi(s/\sigma_{\mathrm{hard},c}),\\
H_{\mathrm{hard},m}^{\varepsilon}
&=\bar R_m+\sqrt m\,\sigma_{\mathrm{hard},c}\Phi^{-1}(\varepsilon)
+o(\sqrt m).
\end{aligned}
\tag{101.5}
$$

For the original common cut of §100.4 with $B_m=o(m^{-1/2})$, choose one sufficient constant $C$ for both actual cut alternatives and use $\widehat T_m(R)=T_m(R+CmB_m)$. Both actual costs are at most $e^{-R}$ at every finite $m$; (101.5) holds under each actual cut null and for their maximum rejection, and for the corresponding transferred threshold supremum. The standard deviation in (101.4) is distinct from the contact parameter $\sigma_c$ in (100.6).

### 101.1. Exact spherical nodes, residues and sign

*Proof.* Near the positive merged planar contact of §100 use

$$
\begin{gathered}
f(v)=B+Rv+\frac{Uv}{1-qv},\quad R,U>0,\quad0<q<1,\\
B=-c,\quad q=1/y,\quad
R=(y+\Delta/y)/2,\quad U=(1-q^2)(y-\Delta/y)/2,
\quad\Delta=\gamma_1^*-\gamma_2^*,\\
N(v)=Bv(v-q)+R(v-q)+Uv,\qquad
D_e(v)=v(v-q)+e f(v)N(v),\qquad M_e(v)=\frac{N(v)}{D_e(v)}.
\end{gathered}
\tag{101.6}
$$

The divided difference $R+U/[(1-qv)(1-qu)]$ cannot vanish on the closed disk: the product in its denominator cannot be a negative real number, since each factor has argument of magnitude strictly below $\pi/2$. The same argument gives $f'\ne0$. These properties persist on a slightly larger disk and a small parameter chart. Fix $1<r<1/q$ uniformly there. The denominator $D_e$ is holomorphic on $|v|\le r$. On $|v|=r$, uniformly on a compact chart, $|efN|<|v(v-q)|$ for small $e$. Rouché gives exactly two zeros in that disk. At $e=0$ they are the simple zeros $0,q$, with $N(0)=-qR\ne0$, $N(q)=qU\ne0$. Real IFT supplies two distinct simple real roots $v_1,v_2$ inside the unit disk; $N(v_j)f'(v_j)\ne0$. Thus these, and only these, give genuine poles in the domain. Clearing $1-qv$ can give a quartic equation; any other zeros lie outside $|v|\le r$.

Prescribe the two nodes and residues by the square real map

$$
(B,R,U,q)\longmapsto
\left(f(v_1),f(v_2),
\frac{N(v_1)f'(v_1)}{D_e'(v_1)},
\frac{N(v_2)f'(v_2)}{D_e'(v_2)}\right).
\tag{101.7}
$$

At $e=0$ it has an explicit smooth right inverse: for nodes $x_1<x_2$, let $\ell=x_2-x_1$, apply §100.1's scalar inverse to charges $\gamma_j/\ell^2$ at nodes $0,1$, then multiply the resulting map by $\ell$ and translate by $x_1$. Values scale by $\ell$, residues by $\ell^2$. Differentiating this right inverse proves that the square Jacobian is invertible. Parametric IFT therefore gives the unique nearby map for every small $e$ and nearby prescribed $(\omega_1,\omega_2,\gamma_1,\gamma_2)$, smoothly and uniformly on a compact chart. Define $\Omega=f(\mathbb D)$ and $\eta_e=f(1)$.

On the unit circle $M_e(v)=\overline{f(v)}/(1+e|f(v)|^2)$. Hence $S_e=M_e\circ f^{-1}$ is meromorphic on $\Omega$, with precisely the prescribed nodes and residues. Write $a_e(w)=(1+e|w|^2)^{-2}$. Cauchy–Green and residues give

$$
\partial_w p_e=\frac{\bar w}{1+e|w|^2},\qquad
\int_\Omega H a_e\,dA
=\frac1{2i}\int_{\partial\Omega}HS_e\,dw
=\pi\sum_j\gamma_jH(\omega_j).
\tag{101.8}
$$

This holds first for analytic $H$ across the closure and then for all harmonic extensions of continuous boundary data: approximate their disk boundary values uniformly by trigonometric polynomials and transport their harmonic extensions through $f^{-1}$. Taking real and imaginary parts gives the rule for the approximants, and uniform convergence gives the claim. In particular $\pi^{-1}\int_\Omega a_e=\gamma_1+\gamma_2$. For exact spin charges $\gamma_j=K_j/(dh^2)$, the normalized spherical area is

$$
\frac1\pi\int_{h\Omega}\frac{dA(z)}{(1+|z|^2)^2}
=h^2\sum_j\gamma_j=\frac{K_1+K_2}{d}<1.
\tag{101.9}
$$

This fixes the residue and capacity normalization, including the factors $\pi,h^2,d$.

Let $H_\Omega[p_e]$ be harmonic extension and $\mathcal B_j$ the transported disk Blaschke factors with zeros $\omega_j$. Define

$$
u=H_\Omega[p_e]-p_e+2\sum_j\gamma_j\log|\mathcal B_j|,
\qquad \Delta u=-4a_e+4\pi\sum_j\gamma_j\delta_{\omega_j}.
\tag{101.10}
$$

Here $u=0$ on the boundary. Green's identity with harmonic extensions of arbitrary continuous boundary data, using (101.8) and the source terms, gives $\int_{\partial\Omega}H\partial_nu=0$, hence $\partial_nu=0$ pointwise. Thus $\nabla u=0$ there. Equivalently $\partial_wu+\partial_wp_e-S_e$ is holomorphic with zero boundary data, so it vanishes: there is no omitted holomorphic term.

At $e=0$, §100.1 proves $u<0$ off the nodes. This sign persists uniformly: on a compact core away from nodes and boundary it follows by smooth dependence; near node $j$ the expression is $2\gamma_j\log|w-\omega_j|$ plus a uniformly bounded smooth part, with $\gamma_j$ bounded below. In a source-free boundary collar all derivatives through order three are uniform. Differentiating $\nabla u=0$ tangentially annihilates the tangent column of its Hessian, so its trace yields $\partial_{nn}u=-4a_e$. Consequently

$$
u(\zeta-t n(\zeta))=-2a_e(\zeta)t^2+O(t^3),\qquad t\downarrow0,
\tag{101.11}
$$

uniformly in the chart. This is negative on a uniform interior collar, completing the sign proof. Extend $u$ by zero outside $\Omega$; the matching value and gradient introduce no interface measure, and the extension is locally $C^{1,1}$ away from the sources.

All nonconstant Taylor coefficients of $f$ are positive, so its unique rightmost point is $\eta_e=f(1)$, with outward normal $+1$. The compact family has a uniform tubular radius. If $\eta_e>0$ tends to zero, the origin is at interior normal distance $\eta_e$ and $u\le-c_0\eta_e^2$ on every disk about zero of radius $o(\eta_e)$. If $\eta_e<0$, the disk $|w|<|\eta_e|/2$ misses the entire domain, since $\operatorname{Re}w\le\eta_e$ on $\overline\Omega$. No convexity assumption is used.

### 101.2. Uniform transition in the exact finite-degree spaces

Put $n=dh^2$ and take the **exact charges** $\gamma_j=K_j/n$, with integer orders $K_j$, in that chart. By §99.1 the actual two tail spaces intersect in

$$
\mathcal M_d=P\mathbb C[z]_{\le d-K},\quad
P=\prod_j(z+\tan(s_jh))^{K_j},\quad K=K_1+K_2,
\qquad
\|p\|_d^2=\frac{d+1}{\pi}\int|p|^2(1+|z|^2)^{-d-2}dA.
\tag{101.12}
$$

Indeed the rotated number-$k$ polynomial has the factors $(1+z_jz)^{d-k}(z-z_j)^k$, $z_j=-\tan(s_jh)$; tail membership is exactly vanishing to order $K_j$ at that same node. Eventually $K<d$. Let $e_{d,k}=\sqrt{\binom dk}z^k$ and $\Pi_d$ be projection onto $\mathcal M_d$.

If $\eta:=\eta_{h^2}>0$ and $n\eta^2\to\infty$, the exact evaluation bound for a unit spin polynomial is $|p(hw)|^2\le\exp(np_{h^2}(w))$. Apply maximum modulus to $p(hw)e^{-nG(w)/2}/\prod_j\mathcal B_j(w)^{K_j}$, where $\operatorname{Re}G=H_\Omega[p_{h^2}]$. The node singularities are removable and the boundary modulus is at most one. Thus $|p(hw)|^2\le\exp(n[p_{h^2}+u])$. On $|w|=n^{-1/2}=o(\eta)$ use (101.11); Cauchy's coefficient bound at $|z|=d^{-1/2}$ gives, for fixed $k$,

$$
\langle e_{d,k},\Pi_de_{d,k}\rangle\le C_k e^{-c_0n\eta^2}.
\tag{101.13}
$$

The prefactor is bounded because $d^k/\binom dk\to k!$.

For $\eta<0$ put $t=|\eta|$ and suppose $nt^2\to\infty$. Use the global weight with **$\lambda=1$**,

$$
\begin{gathered}
\phi_0=(d+2)\log(1+|z|^2)-2\log|P|,\qquad
\phi=\phi_0+n u(z/h)\le\phi_0,\\
\phi_{z\bar z}=\frac{d+2-d\mathbf1_{h\Omega}}{(1+|z|^2)^2}>0,\qquad
\phi(z)=2(d+2-K)\log|z|+O(1)\quad(|z|\to\infty).
\end{gathered}
\tag{101.14}
$$

The source logarithms cancel exactly, and zero extension gives a global real $C^1$, locally $C^{1,1}$ weight. Its inside curvature numerator is $2$ (Laplacian numerator $8$); on the cutoff derivative support outside the hole it remains $d+2$.

Choose one smooth radial $\chi$ equal to one on $|w|\le1/4$, zero for $|w|\ge1/2$, and set $q_{\rm loc}=\chi(z/(ht))e_{d,k}/P$, extended by zero. Its support misses $h\Omega$ and all nodes. The support-local weighted estimate (100.19) gives $\bar\partial F=\bar\partial q_{\rm loc}$ and

$$
\frac{d+1}{\pi}\int |F|^2e^{-\phi}dA
\le\frac C{nt^2}\Pr_{d,k}\{|z|\ge |h|t/4\}
\le\frac{C_k}{(nt^2)^2}.
\tag{101.15}
$$

Here $\Pr_{d,k}$ is the exact radial spin law; its $x=|z|^2$ density is $(d+1)\binom dk x^k(1+x)^{-d-2}dx$, and $\mathbb Ex=(k+1)/(d-k)$. Markov proves the second inequality. For completeness the estimate used is $\int|F|^2e^{-\phi}\le\int|\bar\partial q_{\rm loc}|^2e^{-\phi}/\phi_{z\bar z}$. The integration-by-parts, Hahn–Banach and Riesz proof in (100.19) needs no global curvature lower bound. Convolution by a positive mollifier and local weak compactness recover it for this $C^{1,1}$ weight; on the derivative support weights and curvatures converge smoothly, staying comparable to $d$. No extra quadratic term at infinity is added.

The entire function $q=q_{\rm loc}-F$ is in $L^2(e^{-\phi})$. By (101.14), circle orthogonality and Tonelli, a nonzero coefficient of degree $l$ requires convergence of $\int^\infty r^{2l-2(d+2-K)+1}dr$. This diverges for $l\ge d+1-K$, logarithmically at equality. Therefore $\deg q\le d-K$ exactly. The trial $Pq=\chi e_{d,k}-PF$ belongs to the actual space (101.12); $\phi\le\phi_0$ bounds $\|PF\|_d^2$ by (101.15). Hence

$$
1-\langle e_{d,k},\Pi_de_{d,k}\rangle
\le C_k\big[(nt^2)^{-1}+(nt^2)^{-2}\big].
\tag{101.16}
$$

These estimates are uniform on the compact chart for bounded $k$. For $d/m\to\delta$ and $|\eta|\ge b_0/L_m$ with fixed $b_0>0$,
$n\eta^2\ge(\delta/2)b_0^2/h_m^2\to\infty$ and $n^{-1/2}/(b_0/L_m)=O(|h_m|/b_0)\to0$. They therefore prove a uniform step on this shrinking band: acceptance tends to zero on its positive side and to one on its negative side. The actual null number law is $e^{-\xi k}/\sum_{r=0}^de^{-\xi r}$, with tail at $k>L$ at most $e^{-\xi(L+1)}/(1-e^{-\xi})$. First truncate $k$, then exhaust this uniform tail. This proves the same statement for the actual conditional thermal acceptance. All scalings hold for either sign of $h$.

### 101.3. Exact centering, joint scores and both cut nulls

Write $R=mI-\delta\zeta mh_m^2$. The exact entropy equations give

$$
\bar\gamma_{j,m}(R)=\frac{\sin^2(s_jh_m)}{h_m^2}
-\frac\zeta{g_{j,m}}-\frac{v_{j,m}}{\delta h_m^2g_{j,m}}.
\tag{101.17}
$$

Near $J_c$ this converges in $C^1$ in $\zeta$ to $s_j^2-\zeta/g_j$. The limiting tip derivative is $-\sum_j\nu_j/g_j<0$ by (100.14). The local zero exists uniquely and satisfies (101.3); its charges converge to $\gamma_j^*>0$ and its charge derivatives converge to $\nu_j$. Formula (101.3), rather than its leading expansion, is needed: omitted corrections can be of order $mh_m^4$, which need not be $o(\sqrt m)$ under (101.1).

Under the unconditioned block marginal $p_{C,0}Z_d$, couple the actual thermal number $k$ as in (92.16)–(92.18). Exactly,

$$
\begin{gathered}
(N_0,N_H,N_L,N_2)\sim\operatorname{Mult}_m(V,\beta,\alpha,V),\qquad
N_H=r+d-k,\quad N_L=r+k,\\
d=m\delta+O_{\mathbb P}(\sqrt m)+O_{\mathbb P}(1),\\
\ell_{1,C}-mI_1(t_{1,m})
=-t_{1,m}(N_2+N_L-mp)+t_{1,m}k,\\
\ell_{2,C}-mI_2(t_{2,m})=-t_{2,m}(N_2-N_0).
\end{gathered}
\tag{101.18}
$$

The $+t_1k$ term is tight, not an independence assumption. Set $X_{j,C}=(\ell_{j,C}-mI_j(t_{j,m}))/\sqrt m$. Contracting $\operatorname{diag}\pi-\pi\pi^{\mathsf T}$, $\pi=(V,\beta,\alpha,V)$, with rows $-t_1(0,0,1,1)$ and $-t_2(-1,0,0,1)$ gives raw single-copy covariance

$$
\begin{pmatrix}
t_1^2(V+\alpha)(1-V-\alpha)&t_1t_2V\\
t_1t_2V&2t_2^2V
\end{pmatrix}.
\qquad
(X_{1,C},X_{2,C})\Rightarrow(X_1,X_2)\sim N(0,\Sigma),\quad
\Sigma=V\begin{pmatrix}a^2&ab\\ab&2b^2\end{pmatrix}.
\tag{101.19}
$$

The simplification uses $V+\alpha=p$. Both vacuum/double sectors and the positive cross covariance are essential.

At $R=\bar R_m+\sqrt m\,s$, the exact ceiling formula (100.4) has positive cutoffs with probability tending to one. With $\bar\gamma_j=\bar\gamma_{j,m}(\bar R_m)$,

$$
\begin{aligned}
L_m\left[\frac{K_j}{dh_m^2}-\bar\gamma_j\right]
&=L_m\left(\frac{m\delta}d-1\right)\bar\gamma_j
+\frac m d\frac{s-X_{j,C}}{g_{j,m}}+o_{\mathbb P}(1)\\
&=\frac{s-X_{j,C}}{\delta g_j}+o_{\mathbb P}(1),\\
L_m\eta_C&\Rightarrow A_0(s-Z),\qquad
A_0=\frac{\nu_1/g_1+\nu_2/g_2}{\delta}>0,\qquad
Z=q_1X_1+q_2X_2.
\end{aligned}
\tag{101.20}
$$

The $d$ fluctuation term is $O_{\mathbb P}(h_m^2)$, the log term is $O(\log m/\sqrt m)$, and the ceiling term is $O(m^{-1/2})$. The tip's uniform quadratic remainder multiplied by $L_m$ is $O_{\mathbb P}(L_m^{-1})$. Thus this expansion retains all larger deterministic terms while controlling the shrinking random gap.

Contracting the full $\Sigma$ proves $\operatorname{Var}Z=\sigma_{\mathrm{hard},c}^2$. Equivalently the single-copy projected score is $-(q_1a+q_2b)(Q_L-p)-q_2b(Q_H-(1-p))$ for independent $Q_L\sim\operatorname{Bern}(p)$, $Q_H\sim\operatorname{Bern}(1-p)$. In particular the variance exceeds the independent-*score* formula $q_1^2Va^2+2q_2^2Vb^2$ by $2q_1q_2Vab>0$.

Apply the uniform spin step outside $|L_m\eta_C|\le b_0$ on the probability-tending-to-one compact chart. The remaining accepted mass lies between zero and the probability of this strip. By (101.20), its limiting upper bound tends to zero as $b_0\downarrow0$, since $Z$ is nondegenerate Gaussian. Acceptance tends to $\Pr(Z>s)$, proving the first line of (101.5). The decreasing nesting of $T_m(R)$ brackets the threshold supremum between any two fixed displacements around $\sigma_{\mathrm{hard},c}\Phi^{-1}(\varepsilon)$, proving the second line even with finite cutoff jumps. Positivity makes the full projection maximize acceptance among $0\le T\le T_m(R)$ at that same defining threshold.

The original finite-budget argument of §97 applies unchanged. For the actual cut, (100.26) gives both tensor Loewner cost comparisons and, separately for $k=1,2$,
$\sup_{0\le T\le I}|\operatorname{Tr}T(\widehat\rho_{k,m}^{\otimes m}-\rho^{\otimes m})|\le C\sqrt m B_m=o(1)$. The internal positive shift $CmB_m$ pays both actual costs and is $o(\sqrt m)$. Monotone bracketing transfers (101.5) to that shift, then the separate null bounds transfer the same law to each actual cut null and their maximum. The same quantile argument gives the transferred supremum. This requires neither equality of the cut nulls nor $mB_m\to0$. $\square$

### 101.4. Placement, attribution and replay

The source audit at Theory `f488576b6892ac45b47d90e82a8ba20a05af94d5` found the two Jacobi manuscripts byte-identical to the earlier `d7fee14d9398c4d1ecf3157c2051ba201190b762` inputs. The raw covariance already appears in preceding-volume §23, and §§89.14 and 91.19. Those results, §80's distinct cutoff-contact problem, and §100's fixed-gap theorem do not give (101.5) for this supercritical same-side hard intersection. The new conclusion here is the explicit projected-variance Gaussian law at its exact spherical center, including the original common-cut transfer.

Spherical residue quadrature is classical: Gustafsson–Tkachev, [arXiv:1101.0799v1, §4, (12)–(14)](https://arxiv.org/html/1101.0799v1). The weighted method and growth-forced polynomial degree retain §100.5's attribution to Hörmander, [Acta Math. 113 (1965), 89–152](https://doi.org/10.1007/BF02391775), Berman [math/0702357v2](https://arxiv.org/html/math/0702357v2), Ross–Singer [1312.1145v3](https://arxiv.org/html/1312.1145v3), and Hedenmalm–Wennman [1805.00854v2, §3.5](https://arxiv.org/html/1805.00854v2). The latter also treats spherical area and Gaussian interfaces. The bounded collected comparison corpus additionally includes Coman–Marinescu [1601.00241v2](https://arxiv.org/html/1601.00241v2), Hedenmalm–Makarov [1106.2971v3](https://arxiv.org/html/1106.2971v3), and Gustafsson–Roos [1605.03102v1](https://arxiv.org/html/1605.03102v1). Their general kernel/obstacle methods are antecedents; no general new interface theorem or worldwide priority is claimed.

The accompanying `replay.py` checks exact residue, covariance, radial-degree and divisor identities, and small numerical spherical/contact and discrete score fixtures. These supplement the proof. Numerical scalar fixtures do not certify an inverse-chart radius or physical admissibility. The result evaluates precisely (100.4) and its transferred class. It supplies neither the unrestricted testing optimum, a whole-power-mixture coefficient, a spectral intersection rebuilt from cut states, nor a conditional edge kernel on $|\eta|=O(n^{-1/2})$. A merely leading planar centering need not have the law (101.5) throughout (101.1). This is ordinary mathematics, with no Lean/kernel or official-acceptance claim.

## 追加锚（本行以下为增补区）

## 102. Exponentially small positive spectrum at the spherical contact

**Theorem 102.1 (Gaussian mass in the small positive spectrum).**
Use the original physical family, exact entropy roots, and two aligned-axis
split of Theorems 98.1, 100.1 and 101.1. Fix an admissible $c$ for which
Theorem 98.1 applies and $S_c<J_c$. This includes all sufficiently large
fixed $c$, since $S_c=O(c)$ by (98.4) and Corollary 98.2, and $J_c$ has positive
quadratic leading coefficient by (100.7). Put $M_m=mh_m^2$. For each fixed
$s\in\mathbb R$, use $R'_m=\bar R_m+\sqrt m\,s$ with the exact centering
(101.3). In every original Schur block let $P_{j,m}$ project onto the
alternative-$j$ occupation numbers below $K_j(C,R'_m)$ of (100.4).
Include the original multiplicities and take the direct sums over all
blocks. For
$$
 A_m=P_{1,m}+P_{2,m},\qquad
 0<\lambda<\delta(J_c-S_c),
$$
the three spectral masses have limits
$$
\begin{aligned}
 \operatorname{Tr}\rho^{\otimes m}1_{\{0\}}(A_m)
   &\longrightarrow 1-\Phi(s/\sigma_{\mathrm{hard},c}),\\
 \operatorname{Tr}\rho^{\otimes m}1_{(0,\exp(-\lambda M_m)]}(A_m)
   &\longrightarrow \Phi(s/\sigma_{\mathrm{hard},c}),\\
 \operatorname{Tr}\rho^{\otimes m}1_{(\exp(-\lambda M_m),\infty)}(A_m)
   &\longrightarrow 0 .
\end{aligned}
\tag{102.1}
$$
Here $\sigma_{\mathrm{hard},c}$ is exactly (101.4). Both actual cut nulls
from (100.26) have the same three limits. For them the forbidden
projections can also use $R'_m+CmB_m$, the defining transfer shift of
Theorem 101.1. Within any block the small positive spectrum in (102.1) consists
of eigenvalues $1-\sigma$ with $\sigma\in[1-\exp(-\lambda M_m),1)$ a
nontrivial singular value between the two forbidden subspaces.

**Proof.** Set $\rho_m=\rho^{\otimes m}$ and let $W_m$ be the block-scalar
operator with eigenvalue $p_{C,0}/v_{l,r}$ on the whole block, as in
(97.1). Its tensor multiplicity is the original one, so that
$\rho_m\preceq W_m$. In the forbidden subspace of alternative $j$, each
individual eigenvalue of $\tau_{j,m}^{\otimes m}$ is at least the
corresponding scalar $e^{-R'_m}W_m/(m+1)$, by (97.1) and (100.4). Thus
$$
 \tau_{j,m}^{\otimes m}\succeq
 \frac{e^{-R'_m}}{m+1}W_mP_{j,m},\qquad j=1,2.
\tag{102.2}
$$
All factors on the right commute, since $W_m$ is central in this block
decomposition. If the integer cutoff exceeds the block degree, the
same inequality holds on the whole block. An empty forbidden subspace
gives zero on that block.

Choose $\zeta$ with $S_c<\zeta<J_c-\lambda/\delta$ and put
$R_m=mI-\delta\zeta M_m$. The actual two-batch occupation test of §98,
accepting on both score inequalities at $R_m$, gives an effect $U_m$ with
$$
 0\preceq U_m\preceq I,\quad
 \operatorname{Tr}\tau_{j,m}^{\otimes m}U_m\le e^{-R_m}
 \quad(j=1,2),\qquad
 \operatorname{Tr}\rho_m U_m\longrightarrow 1.
\tag{102.3}
$$
Indeed both likelihood scores equal
$mI-\delta S_cM_m+o_{\mathbb P}(M_m)$ by (98.10) and (98.5). Their
difference from $R_m$ is asymptotically a positive multiple of $M_m$
in probability.
The likelihood threshold guarantees the cost separately for each
original alternative. The same split with its threshold shifted by a
sufficient $CmB_m$ satisfies both actual cut costs and has the same
acceptance under both actual cut nulls by (100.26).

For any feasible effect at $R_m$, (102.2) implies
$$
 \operatorname{Tr} W_m A_m U_m\le
 2(m+1)e^{-(R_m-R'_m)}.
\tag{102.4}
$$
Write $D_m=1_{(\exp(-\lambda M_m),\infty)}(A_m)$. Spectral calculus
gives $D_m\preceq e^{\lambda M_m}A_m$. Centrality of $W_m$ and
$\rho_m\preceq W_m$ therefore imply
$$
 \operatorname{Tr}\rho_mD_mU_mD_m
 \le \operatorname{Tr}W_mD_m U_m
 \le 2(m+1)e^{\lambda M_m-(R_m-R'_m)}
 \longrightarrow0 .
\tag{102.5}
$$
Here $R_m-R'_m=\delta(J_c-\zeta)M_m+o(M_m)$ by (101.3) and
$\sqrt m=o(M_m)$, so the strict difference absorbs the prefactor.
Splitting $\sqrt{U_m}\sqrt{\rho_m}$ through $D_m$ and $I-D_m$ and
applying the Hilbert–Schmidt triangle inequality yields
$$
 \sqrt{\operatorname{Tr}\rho_mU_m}
 \le \sqrt{\operatorname{Tr}\rho_mD_mU_mD_m}
      +\sqrt{\operatorname{Tr}\rho_m(I-D_m)} .
$$
Equations (102.3) and (102.5) thus prove the third limit in (102.1).
The kernel projection of $A_m$ is exactly the hard intersection
$T_m(R'_m)$ in (100.4). Theorem 101.1 gives its stated Gaussian limit.
Subtracting both spectral masses from one gives the remaining line.

The same argument permits a deterministic $O(mB_m)$ shift in $R'_m$:
it is $o(\sqrt m)$ by (100.26), so the hard rejection limit follows by
nesting between any fixed neighboring Gaussian thresholds. The
exponential margin in (102.5) persists. Each spectral projector is
an effect. The trace-distance estimate (100.26) transfers every
uncut null spectral mass to each actual cut null separately.

For the last claim, choose orthonormal columns in the two forbidden
subspaces and take their concatenation $C$. The nonzero eigenvalues
of $CC^*=A_m$ are those of $C^*C$. The latter has identity diagonal
blocks and off-diagonal block equal to the overlap matrix. Singular
value decomposition gives $1+\sigma$ and $1-\sigma$ for each paired
singular value, with additional eigenvalues one in any excess
dimension. Hence a positive eigenvalue below one comes from
$0<\sigma<1$. This uses the true finite-spin overlap, including all
physical scalar sectors through (102.2). $\square$

**Corollary 102.2 (A feasible spectral test of the arithmetic mixture).**
Let $S_m=(\tau_{1,m}^{\otimes m}+\tau_{2,m}^{\otimes m})/2$ and
$G_m=W_m^{-1/2}S_m W_m^{-1/2}$. At the same threshold $R'_m$, the
projection
$$
 V_m=1_{\{G_m\le e^{-R'_m}/[2(m+1)]\}}
\tag{102.6}
$$
costs at most $e^{-R'_m}$ under each original alternative at every
finite $m$, and its null acceptance tends to one. Use internal
threshold $R'_m+CmB_m$ in (102.6) for the actual cut experiment.
Both actual cost bounds hold at the announced threshold $R'_m$, and
acceptance tends to one under each of its two actual cut nulls.

**Proof.** The weight $W_m$ commutes with $S_m$ and has trace at most
$m+1$. Indeed a block contributes $(d+1)p_{C,0}$, and
$\sum_C p_{C,0}\le1$ by (97.1). On $V_m$ the compression of $S_m$ is
bounded above by $e^{-R'_m}W_m/[2(m+1)]$. Its cost under the mixture
is therefore at most $e^{-R'_m}/2$, and each individual cost is at
most twice the mixture cost. On the orthogonal complement $D_m=I-V_m$
the spectral inequality is the opposite. It gives
$$
 \operatorname{Tr}\rho_m D_m U_m D_m
 \le 2(m+1)e^{R'_m}\operatorname{Tr}S_m U_m
 \le 2(m+1)e^{-(R_m-R'_m)} .
$$
Use (102.3) and the same Hilbert–Schmidt split to obtain
$\operatorname{Tr}\rho_m V_m\to1$. Both estimates permit the indicated
shift, and (100.26) transfers the shifted test to the two full cut
alternatives and nulls. $\square$

The rank-one principal-angle formula in preceding-volume §77 gives a
smallest-angle extremum. The present proof gives the spectral mass
under each actual null, using the split testing attainment in §98 and
the hard contact law in §101. The same comparison attains unit
arithmetic-mixture spectral acceptance at the hard contact thresholds.
The spectrum near the unrestricted transition and the unrestricted
testing coefficient remain open.

## 追加锚（本行以下为增补区）

## 103. A physical continuum with complete hard rejection and vanishing soft rejection

This append continues §§91–102 at Theory pin `0fda9b61434d7c9fd95b88c2aa70e87eb6427fdf`. It preserves §102 and all preceding bytes. Its main conclusion is rejection $1$ versus $0$ for a positive-width continuum at the **exact** two-node spherical contact, with every original family cost and worst rejection over its actual cut nulls. The hard object is the uncut-defined simultaneous spectral intersection transferred to the common-cut experiment; exact intersections rebuilt from the cut densities are outside the claim. The unrestricted optimal $mh_m^2$ coefficient remains open.

### 103.1. The literal calibrated family and one physical cut

Retain preceding-volume Proposition 2.1, (91.1), and Theorem 100.1(i)–(iii): inverse temperature one; a connected zero-onsite Jacobi reference with sufficiently small hopping $t_{\rm ref}>0$ except $0<s_{\rm ref}<t_{\rm ref}$ on $(4,5)$; erasure of site $1$; observation on physical sites $1,2$; and the analytic inverse chart $\mathcal F$ on four onsite and first-two-bond preparation coordinates. Work in one compact faithful interior subchart with positive preparation bonds. Use natural logarithms and the fixed $(H,L)$ order of (91.2). Put

$$
\begin{gathered}
V=p(1-p),\quad\alpha=p^2,\quad\beta=(1-p)^2,\quad\delta=\beta-\alpha>0,
\quad\xi=\log(\beta/\alpha),\quad\theta=\log[p/(1-p)],\\
K=\operatorname{diag}(1-p,p),\qquad\rho=\operatorname{diag}(V,\beta,\alpha,V),\\
I_1(x)=\log(1-p+pe^x)-px,\quad I_2(x)=\log[1+2V(\cosh x-1)],\\
I_1(a)=I_2(b)=I>0,\qquad0<a<\xi,\quad b>0,\quad g_1=\xi-a,\quad g_2=\xi.
\end{gathered}
\tag{103.1}
$$

Here $p<1/2$, $a,b$ satisfy the inherited smallness and chart hypotheses. Fix admissible $C>2$ sufficiently large and finite $D\ge0$ **before** $m\to\infty$. Let $\Lambda=\{1,2\}\times[C,C+D]$, $h_m\to0$, $\sqrt m\,h_m^2\to\infty$, and $M_m=mh_m^2$. Either sign of $h_m$ is allowed. Set $s_1(c)=c$, $s_2(c)=c-1$. For every $c$ take the unique nearby exact roots

$$
I_1(t_1)+\delta(\xi-t_1)\sin^2(ch_m)=I,\qquad
I_2(t_2)+\delta\xi\sin^2((c-1)h_m)=I.
\tag{103.2}
$$

With $\ell(x)=(1+e^{-x})^{-1}$, let $q_1(x)=(1-p,\ell(\theta+x))$, $q_2(x)=(\ell(-\theta+x),\ell(\theta+x))$, and

$$
\begin{gathered}
L_{j,c,m}=\operatorname{Rot}(-s_j(c)h_m)\operatorname{diag}q_j(t_j(c,m))
\operatorname{Rot}(-s_j(c)h_m)^{\mathsf T},\\
W_{j,c,m}=\mathcal F^{-1}(K,L_{j,c,m}),\qquad
\tau_{j,c,m}=\operatorname{Dens}(L_{j,c,m}),\\
\operatorname{Dens}(X)=\det(I-X)\oplus[X-\det(X)I_2]\oplus\det X.
\end{gathered}
\tag{103.3}
$$

All vacuum, single and double sectors are retained. In the return's own axis its four masses are exactly $(V,\beta,\alpha e^{t_1},Ve^{t_1})/Z_1(t_1)$ or $(Ve^{-t_2},\beta,\alpha,Ve^{t_2})/Z_2(t_2)$, where $Z_j$ are the partition functions in (103.1). Hence $D(\rho\Vert\tau_{j,c,m})=I_j(t_j)+\delta g_j(t_j)\sin^2(s_jh_m)=I$, with $g_1(t)=\xi-t$, $g_2(t)=\xi$. Equation (103.2), rather than a finite Taylor compensation, is used throughout.

Every uncut preparation has observed Gibbs state $\rho$ and its **own actual ordinary Petz return** $\tau_{j,c,m}$. To cut, delete $(N_m,N_m+1)$ in the reference and **every** preparation, and recompute ordinary Petz using that cut reference and its retained compression. Denote the actual observed densities by $\widehat\rho_{\lambda,m}$ and $\widehat\tau_{\lambda,m}$. The cut nulls need not coincide. Compactness and the implicit function theorem give $t_1\to a$, $t_2\to b$ uniformly and one common physical chart for all sufficiently large $m$. In physical sites $`\langle a_1^*a_2\rangle=p-1/2<0`$ for the uncut input, and the return covariance is $-(q_{j,H}(t_j)-q_{j,L}(t_j))\cos(2s_j(c)h_m)/2$, nonzero uniformly for large $m$; a gauge-invariant product on the physical sites has zero such covariance. Thus these states are spatially correlated. Positive middle gaps and the axis difference $h_m$ give noncommutation of $\rho$ with either return and of the two returns at the same $c$ for large $m$.

The uniform same-bond contour and faithful-collar estimates of preceding-volume §§5,52 and (92.23),(100.26) give constants $K_0,\kappa,C_0>0$, depending on fixed $C,D$, with

$$
\begin{gathered}
\sup_\lambda\|\widehat\rho_{\lambda,m}-\rho\|\le K_0B_m,\qquad
 e^{-K_0B_m}\tau_{\lambda,m}\preceq\widehat\tau_{\lambda,m}
 \preceq e^{K_0B_m}\tau_{\lambda,m},\\
\eta_m:=\sup_\lambda D_{\rm tr}(\widehat\rho_{\lambda,m}^{\otimes m},\rho^{\otimes m})
\le\min(1,K_0\sqrt m B_m),\qquad B_m\le C_0e^{-\kappa(N_m-4)}.
\end{gathered}
\tag{103.4}
$$

Here $D_{\rm tr}=\frac12\|\cdot\|_1$. The square-root tensor estimate follows from the faithful quadratic relative-entropy bound and Pinsker. Assume $B_m=o(m^{-1/2})$; a sufficient condition is $N_m-4-(\log m)/(2\kappa)\to+\infty$. This sufficient contour rate is not asserted necessary for this family, which omits the reference label of §52's sharper criterion. In particular $mB_m=o(\sqrt m)=o(M_m)$ and $B_m=o(|h_m|)$, so the leading commutators survive the cut. The constants and $c$ derivatives are uniform on the compact chart.

### 103.2. An all-effects spectral criterion with every family cost

**Theorem 103.1 (Finite spectral bounds and slack-exact criterion).** Let $\pi_m(R)$ be the infimum over **all** effects $0\preceq T\preceq I$ on the full physical Fock tensor power satisfying $\operatorname{Tr}\widehat\tau_{\lambda,m}^{\otimes m}T\le e^{-R}$ for **every** $\lambda\in\Lambda$, of $\sup_\lambda\operatorname{Tr}\widehat\rho_{\lambda,m}^{\otimes m}(I-T)$. One label is chosen for the entire row, not separately on each copy. Use the common pattern/Schur blocks $B=(\sigma,r)$ of (97.1), with degree $d=l-2r$, multiplicity $v_B$, and multiplicity-inclusive null top weight $p_{B,0}$. Define

$$
Z_m|_B=(p_{B,0}/v_B)I_B,\qquad\rho^{\otimes m}\preceq Z_m,\qquad z_m=\operatorname{Tr}Z_m\le m+1.
\tag{103.5}
$$

Choose a mesh of $[C,C+D]$ with spacing at most $m^{-2}$ containing its endpoints, with $J_m$ total branch/mesh labels; $J_m=O_{C,D}(m^2)$ and $J_m=2$ at $D=0$. For suitable finite $L$ and a common density floor $\gamma>0$, put $e_m=L/(\gamma m)$, and

$$
\begin{gathered}
\Omega_m=J_m^{-1}\sum_{j,r}\widehat\tau_{j,c_r,m}^{\otimes m},\quad
G_m=Z_m^{-1/2}\Omega_mZ_m^{-1/2},\quad b_m=\log(J_mz_m)+e_m=O(\log(m+1)),\\
F_m(t)=\operatorname{Tr}\rho^{\otimes m}1_{(e^{-t},\infty)}(G_m),\qquad
V_m(R)=1_{[0,e^{-(R+b_m)}]}(G_m).
\end{gathered}
\tag{103.6}
$$

For every real $R$ and $v>0$,

$$
F_m(R-v)-2e^{-v/2}-e^{-v}-\eta_m\le\pi_m(R)
\le F_m(R+b_m)+\eta_m.
\tag{103.7}
$$

The displayed $V_m(R)$ meets every actual family cost at finite $m$. If $a_m/\log(m+1)\to\infty$, $R_m$ is any real sequence, and $\varepsilon\in[0,1]$, the following are equivalent: there exist $d_m=o(a_m)$ and family-feasible effects at threshold $R_m+d_m$ with limsup worst rejection at most $\varepsilon$; there exist $u_m=o(a_m)$ with $\limsup F_m(R_m+u_m)\le\varepsilon$. Both $a_m=\sqrt m$ and $a_m=M_m$ qualify. If $F_m(R_m+a_mx)\to F(x)$ for every $x$ with continuous $F$, then $\pi_m(R_m+a_mx)\to F(x)$; a unique exponent coefficient at level $\varepsilon$ further requires a unique strict crossing, not a plateau.

*Proof.* A gauge-invariant two-mode density is $1\oplus2\oplus1$. On a pattern, its tensor power decomposes as $(\det M)^r\operatorname{Sym}^d(M)\otimes I_{v_B}$, including the vacuum/double scalars. Thus $Z_m$ is positive and commutes with every actual cut return power and their mixture, while (103.5) follows from the null geometric spin weights and $\sum_Bp_{B,0}\le1$. Uniform bounded derivatives imply $\|\widehat\tau_j(c)-\widehat\tau_j(c_r)\|\le Lm^{-2}$. The density floor then gives $\widehat\tau_j(c)^{\otimes m}\preceq e^{e_m}\widehat\tau_j(c_r)^{\otimes m}$, in both directions. Therefore every family power is bounded by $e^{e_m}J_m\Omega_m$. Centrality and spectral compression give

$$
\operatorname{Tr}\widehat\tau_\lambda^{\otimes m}V_m(R)
\le e^{e_m}J_me^{-(R+b_m)}\operatorname{Tr}Z_mV_m(R)\le e^{-R}.
$$

Its ideal rejection is $F_m(R+b_m)$; (103.4) gives the upper bound. Conversely, any feasible $T$ has $\operatorname{Tr}\Omega_mT\le e^{-R}$. For $E=1_{(e^{-R+v},\infty)}(G_m)$, centrality implies $\Omega_m\succeq e^{-R+v}Z_mE$ and hence $\operatorname{Tr}\rho^{\otimes m}ETE\le\operatorname{Tr}Z_mETE\le e^{-v}$. Splitting $\sqrt T\sqrt{\rho^{\otimes m}}$ through $E$ and $I-E$, the Hilbert–Schmidt triangle inequality gives

$$
\sqrt{\operatorname{Tr}\rho^{\otimes m}T}\le e^{-v/2}+\sqrt{1-F_m(R-v)}.
$$

Squaring and transporting every null proves the lower bound without requiring $T$ to commute with any hypothesis. For the equivalence, use $V_m$ at threshold $R_m+u_m-b_m$ in one direction; in the other take any $v_m\to\infty$ with $v_m=o(a_m)$ and set $u_m=d_m-v_m$. For the profile limit bracket shifted arguments between $x\pm\epsilon$, use (103.7), monotonicity and continuity, then let $\epsilon\downarrow0$. The mixture is of whole powers on the true quantum carrier; replacing it by a power of a one-copy average or by joint classical likelihoods changes the experiment. $\square$

### 103.3. An actual collective readout, uniformly over the continuum

**Theorem 103.2 (Sharp coefficient for the stated PVM).** Fix $q\in\mathbb R$ before the copy limit. Measure particle patterns, Schur labels, and occupation in the axis at angle $-qh_m$ on every spin carrier, with all scalar and multiplicity factors. This is a collective physical PVM. Define $K_g=1-e^{-g}$, $Z_g=e^g+e^{-g}-2$, $k_g=\sqrt{Z_g}=2\sinh(g/2)$ and

$$
\begin{gathered}
\Phi(A,z)=\max_{0\le x\le A}\{x(1+\log(z/x))+AH(x/A)\},\quad
H(t)=-t\log t-(1-t)\log(1-t),\\
\Phi(A,0)=\Phi(0,z)=0,\qquad
\ell_g(q;s)=(g-K_g)(s-q)^2+2gq(s-q)+\Phi(q^2,Z_g(s-q)^2),\\
L_D(C,q)=\sup_{j=1,2,\ c\in[C,C+D]}\ell_{g_j}(q;s_j(c)).
\end{gathered}
\tag{103.8}
$$

For every fixed $0<\varepsilon<1$, the optimal exponent over all classical postprocessings of this PVM with every actual family cost and worst actual cut-null rejection at most $\varepsilon$ is

$$
H_{\rm PVM,m}^{\varepsilon}(C,D,q)=mI-\delta L_D(C,q)M_m+o(M_m).
\tag{103.9}
$$

It is an attainable lower bound on the unrestricted exponent.

*Proof.* In a spin block, if $b',a'$ are the rotated middle diagonal entries and $\zeta=|b_{\rm off}|^2/(b'a')$, the exact number diagonal is

$$
(b')^{d-k}(a')^k\sum_{i=0}^{\min(k,d-k)}\binom{d-k}{i}\binom ki\zeta^i.
\tag{103.10}
$$

The unchanged null law gives $d=m\delta+O_{\mathbb P}(\sqrt m)+O_{\mathbb P}(1)$, and $k/(dh_m^2)\to q^2$ in probability by the occupation mean and variance in §95; for $q=0$, $k=O_{\mathbb P}(1)$. Uniformly in $c$, $\zeta/h_m^2\to Z_{g_j}(s_j(c)-q)^2$. For deterministic typical blocks with $T=dh_m^2$, $k/T\to A$, and $\log(d+1)=o(T)$, the positive sum's logarithm divided by $T$ converges to $\Phi(A,z)$. Indeed, uniformly over $0\le i\le k$, Stirling and falling-factor errors are $O(\log(d+1))+O(k^2/d)=o(T)$, giving the variational expression in (103.8). On compact $z$ sets away from zero these errors are uniform. At zero the normalized log sum is zero; both it and the continuous limiting $\Phi$ increase with $z$. A finite $z$ grid and continuity at zero prove uniform convergence including every alignment $s_j(c)=q$. At $A=0$ the same upper variational bound tends to zero. Thus one common typical event controls all labels; no union of polynomially many exceptional events is needed.

Include the full pattern scalar and determinant baseline scores from (97.4). They are uniformly $mI_j(t_j)+O_{\mathbb P}(\sqrt m)+O_{\mathbb P}(1)$ under the unconditioned null block law. Exact calibration gives $I_j(t_j)=I-\delta g_js_j(c)^2h_m^2+o(h_m^2)$ uniformly. The null's own rotated correction is zero: the saddle equation $x^2=z(A-x)$ at $A=q^2,z=Z_\xi q^2$ has $x=A(1-e^{-\xi})$, giving $-\xi A-K_\xi A+\Phi(A,Z_\xi A)=0$. Equation (103.10) now gives, for the exact measured laws $P_m,Q_{j,c,m}$,

$$
\sup_{j,c}\left|\frac{\log(P_m/Q_{j,c,m})-mI}{M_m}
+\delta\ell_{g_j}(q;s_j(c))\right|\xrightarrow{P_m}0.
\tag{103.11}
$$

Only $\sqrt m=o(M_m)$ is needed, with no extra $\sqrt{\log m}$ condition. Accept when $\inf_{j,c}\log(P_m/Q_{j,c,m})\ge R$; continuity on the compact interval makes this measurable, and change of measure bounds each cost by $e^{-R}$. Equation (103.11) gives acceptance tending to one below (103.9) by any fixed positive multiple of $M_m$. Conversely, choose a maximizing label in (103.8). For any postprocessing $t\in[0,1]$ at cost $e^{-R}$, its accepted $P_m$ mass on $\{\log(P_m/Q)<R-\gamma\}$ is at most $e^{-\gamma}$. Taking $\gamma$ proportional to $M_m$ excludes every larger coefficient for any $\varepsilon<1$. Tensor Loewner comparison shifts the internal threshold by $K_0mB_m=o(M_m)$; uniform null transport is $o(1)$. These comparisons transfer both bounds to every actual cut alternative and the worst actual cut null. $\square$

**Corollary 103.3 (Successive large-displacement endpoint switch within this readout class).** Hold $D$ fixed, take the copy limit at fixed $C,D,q$, and only then let $C\to\infty$. Put

$$
\begin{gathered}
A_1=2(g_1+k_{g_1}),\quad A_2=2(g_2+k_{g_2}),\quad B_2=2(k_{g_2}-g_2)>0,\\
L_A(D)=\frac{A_1B_2(D+1)}{A_1+B_2},\quad
L_B(D)=\frac{A_2B_2D}{A_2+B_2},\quad
D_* =\frac{A_1(A_2+B_2)}{B_2(A_2-A_1)}.
\end{gathered}
$$

Then $\inf_q\delta L_D(C,q)=\delta C\max\{L_A(D),L_B(D)\}+O_D(1)$. Every $o(C)$ near-minimizing sequence satisfies

$$
q-C\longrightarrow y_D=\max\left\{\frac{A_1D-B_2}{A_1+B_2},\frac{A_2(D-1)-B_2}{A_2+B_2}\right\}.
\tag{103.12}
$$

The leading binding endpoint labels are $(2,C),(1,C+D)$ for $D<D_*$, and $(2,C),(2,C+D)$ for $D>D_*$; all three bind at equality. These are leading endpoint identities, without finite-row active-set uniqueness or unrestricted optimality.

*Proof.* The trial $q=C$ has $L_D(C,C)=O_D(C)$. The single label $(1,C)$ and the tail bounds (96.5)–(96.6) confine all $O(C)$ competitors to $q=C+O_D(1)$. For bounded $y,v$, homogeneity and the saddle expansion $\Phi(1,Z_gr^2)=2k_gr-Z_gr^2/2+O(r^3)$ give, uniformly including $v=y$,

$$
\ell_g(C+y;C+v)/C=2g(v-y)+2k_g|v-y|+O_D(C^{-1}).
$$

Each limiting branch is convex in $v$, so its interval supremum is at an endpoint. Positive and negative slopes both grow strictly with $g$. An optimum lies in $[-1,D]$, where the four-endpoint maximum reduces to $\max\{B_2(1+y),A_1(D-y),A_2(D-1-y)\}$. The omitted branch-one left endpoint is dominated by the branch-two left if $y\ge0$, and by its own right if $y<0$; the negative branch-two right value when $y>D-1$ is dominated by its own left. The increasing line crosses the maximum of the two decreasing lines uniquely, at (103.12), with height $\max(L_A,L_B)$. The sign of $L_A-L_B$ is the sign of $D_*-D$. Localization and the uniform $O(C^{-1})$ error prove the assertion. At $D=0$ this recovers §96's single-axis coefficient; it does not improve §98's two-axis split. $\square$

### 103.4. Exact hard collapse and the contact comparison

**Theorem 103.4 (Whole-interval hard cutoff and hard-versus-soft separation).** Use the continuum version of (97.2), with every original pattern, multiplicity and scalar weight. In block $B$ put

$$
\ell_{j,B}(c)=\log[p_{B,0}/q_{j,B,0}(c)],\qquad
K_{j,B}(c,R)=\max\left(0,\left\lceil\frac{R+\log(m+1)-\ell_{j,B}(c)}{g_j(t_j(c,m))}\right\rceil\right).
$$

The permitted subspace is the span of own-axis numbers $k\ge K$, or zero if $K>d$. If $D>0$ and $h_m\ne0$, its exact simultaneous intersection in that block is

$$
\begin{cases}
I_B,&\displaystyle\min_{j,c}\ell_{j,B}(c)\ge R+\log(m+1),\\
0,&\text{otherwise}.
\end{cases}
\tag{103.13}
$$

Thus it is a central block selector, with equality assigned to the full block. Let $T_{\rm int,m}(R)$ be this defining projection and $\widehat T_{\rm int,m}(R)=T_{\rm int,m}(R+K_0mB_m)$ with a sufficient uniform constant in (103.4). It meets every actual cut cost at threshold $R$. For $0<\varepsilon<1$, its best defining threshold, including effects subordinate at that threshold, satisfies

$$
H_{\rm int,m}^\varepsilon=mI-\delta Q_D(C)M_m+o(M_m),\qquad
Q_D(C)=\max\{g_1(C+D)^2,g_2(C+D-1)^2\}.
\tag{103.14}
$$

Let $\bar R_{C,m}$ be **exactly** the spherical centering (101.3) for the two labels at $c=C$, with the actual roots (103.2) and $v_{1,m}=v_{2,m}=0$. It obeys $\bar R_{C,m}=mI-\delta J_CM_m+o(M_m)$, but this expansion does not replace the centering. For every fixed finite $D>0$, all sufficiently large admissible fixed $C$, and every fixed real $s$, at $R'_m=\bar R_{C,m}+\sqrt m\,s$,

$$
\inf_{\lambda\in\Lambda}\operatorname{Tr}\widehat\rho_{\lambda,m}^{\otimes m}
 (I-\widehat T_{\rm int,m}(R'_m))\longrightarrow1,\qquad
\pi_m(R'_m)\longrightarrow0.
\tag{103.15}
$$

The explicit soft projection $V_m(R'_m)$ of (103.6) meets every actual family cost and has worst rejection tending to zero. At $D=0$ the two-node hard coefficient is $J_C$ and its contact rejection is instead $\Phi_{\rm N}(s/\sigma_{\rm hard,C})$ by §101, while the soft rejection still tends to zero for large $C$. Here $\Phi_{\rm N}$ is the standard normal CDF, distinct from the saddle function in (103.8).

*Proof.* If all $K$ are zero there is no restriction. Otherwise continuity supplies a relative open $c$ interval, also from an endpoint witness, on which some branch has $K\ge1$. A vector in the intersection is orthogonal to the highest coherent spin vector at every angle $-s_j(c)h_m$ there. After dividing its overlap by a nonzero cosine factor on a sufficiently small subinterval, the overlap is a polynomial of degree at most $d$ in the tangent of that angle. The tangent varies injectively there. Vanishing on the interval forces this polynomial and the vector to be zero; equivalently $d+1$ distinct angles give a nonsingular Vandermonde system. For $d=0$, any positive $K$ already kills the block. This proves the exact rule (103.13), without a conditioning estimate or an asymptotic approximation to the intersection.

The per-label cost proof after (97.2) applies to any intersection: each block costs at most $(d+1)p_{B,0}e^{-R}/(m+1)$ and $\sum_Bp_{B,0}\le1$. Hence every uncut family cost is at most $e^{-R}$; (103.4) proves all cut costs after tightening. The complete baseline identities are

$$
\ell_{1,B}(c)=m\log Z_1(t_1)-t_1(n_2+r),\qquad
\ell_{2,B}(c)=m\log Z_2(t_2)-t_2(n_2-n_0).
$$

Under the original unconditioned null block marginal $p_{B,0}\sum_{k=0}^de^{-\xi k}$, occupation coupling gives these scores uniformly as $mI_j(t_j)+O_{\mathbb P}(\sqrt m)+O_{\mathbb P}(1)$. The same null counts work for every $c$. Using (103.2),

$$
\min_{j,c}\ell_{j,B}(c)=mI-\delta Q_D(C)M_m+o_{\mathbb P}(M_m).
$$

Both $s_j(c)>0$ increase with $c$, giving the displayed right-endpoint maximum. Since $\log(m+1)=o(M_m)$, (103.13) has acceptance tending to one below (103.14) by any fixed positive multiple of $M_m$, and to zero above it. Nesting and any fixed $\varepsilon\in(0,1)$ prove the threshold formula. A subordinate effect cannot increase acceptance. Uniform trace transport and $mB_m=o(M_m)$ prove both bounds for the actual experiment and its worst null.

The positive contact residues of (100.5)–(100.6) give $J_C<\min\{g_1C^2,g_2(C-1)^2\}\le Q_D(C)$. Thus the exact $R'_m$, even after the $o(\sqrt m)$ cut tightening, is above (103.14) by a positive multiple of $M_m$, proving uniform hard rejection one. For the soft side, $L_D(C,C)=O_D(C)$ by Theorem 103.2, whereas (100.7) gives $J_C/C^2\to g_1g_2/(g_1+g_2)>0$. Choose large fixed $C$ and $L_D(C,C)<\zeta<J_C$. The PVM construction gives effects at $R_{\rm strong,m}=mI-\delta\zeta M_m$ with every actual family cost and worst rejection tending to zero. This proves $\pi_m(R'_m)\to0$ since $R_{\rm strong,m}-R'_m=\delta(J_C-\zeta)M_m+o(M_m)>0$ eventually. To obtain the particular $V_m(R'_m)$, apply the lower bound (103.7) at $R_{\rm strong,m}$ with $v_m\to\infty$, $v_m=o(M_m)$. It forces $F_m(R_{\rm strong,m}-v_m)\to0$; monotonicity and $b_m=o(M_m)$ give $F_m(R'_m+b_m)\to0$. The upper bound and the exact finite cost proof for $V_m$ finish (103.15). $\square$

For clarity about the width limit, the hard coefficient at zero width is $J_C$, whereas $\lim_{D\downarrow0}Q_D(C)=Q_0(C)=\max\{g_1C^2,g_2(C-1)^2\}>J_C$. This is a strict discontinuity for the defining **exact spectral intersection**. The finite-row collapse holds even for any sequence $D_m>0$ tending to zero; uniform estimates on one fixed enclosing interval give the coefficient $Q_0(C)$ with no lower bound on its rate of decay. Taking the width to zero first instead restores the two-node construction and its Gaussian contact law. No continuity or discontinuity of the unrestricted optimal coefficient follows. The finite mesh belongs only to the soft mixture; substituting a mesh for the hard continuum would change (103.13).

### 103.5. Attribution, verification and open boundary

The inverse physical realization and same-cut control belong to preceding-volume Proposition 2.1 and §§5,52, and §§91–92,100 here. Gaussian ordinary Petz retains [Swingle–Wang, Eq. (7), §III](https://arxiv.org/abs/1811.04956). The envelope and spectral triangle mechanism retain §§75,97,102 and the published universal Schur antecedent [Hayashi, §II](https://arxiv.org/abs/0806.1091). Whole-power composite mixtures are established in [Berta–Brandão–Hirche, Theorem 1.1](https://arxiv.org/abs/1709.07268); noncommuting compound-testing phenomena in [Mosonyi–Szilágyi–Weiner, §IV.A](https://arxiv.org/abs/2011.04645). The spin polynomial/Vandermonde argument is classical algebra, not a new coherent-state spanning theorem; the coherent-state antecedent is Radcliffe, J. Phys. A 4 (1971), 313–323, DOI [10.1088/0305-4470/4/3/009](https://doi.org/10.1088/0305-4470/4/3/009). The addition is the uniform exactly calibrated physical continuum, its slack-exact all-effects criterion, the evaluated specified-readout switch, and the exact continuum hard collapse and contact separation. No exhaustive worldwide priority claim is made.

The author proof and 72-check exact SymPy replay were independently inspected and the replay rerun. A separate exact audit checks the full Fock mass normalizations, entropy rotation penalty, multiplicity-inclusive envelope and baseline identities, and finite coherent spanning. Portable scripts are [author replay](../../../replay/jacobi-103/replay.py) and [independent audit](../../../replay/jacobi-103/independent_check.py). The author's two-site positive-hopping Gibbs/Petz example checks finite physical algebra, not the calibrated half-line chart or the continuous/asymptotic quantifiers; those follow from the proofs and inherited analytic chart. The reported checks are supporting exact algebra, not Lean/kernel verification.

The copy limit always precedes the displayed large-$C$ optimization, with $D$ fixed there; the separate zero-width order distinction is stated above. No exchange of $m,C$ limits, growing $D$, fixed nonvanishing $h_m$, arbitrary unbounded preparation set, or unrestricted least-favorable label is evaluated. The all-effects theorem retains the genuine quantum mixture spectrum and its necessary $o(a_m)$ slack. Neither the restricted PVM coefficient nor $J_C$ or $Q_D(C)$ is identified with the unrestricted optimal loss or entropy coefficient. These remain outstanding mathematical targets.

## 追加锚（本行以下为增补区）
## 104. Optimized cross-endpoint obstruction for the physical Jacobi continuum

This section continues §§91–103 at Theory revision `128731aaafb1d3cf8100a0767498d4d5475dc534`. It evaluates the strongest **single two-label weighted-geometric-mean converse** on the original continuum. It does not evaluate the unrestricted collective coefficient. All statements below use the same physical preparation chart, ordinary Petz map, full Fock carrier and common cut as §103.

### 104.1. Exact preparations and the order of limits

Retain preceding-volume Proposition 2.1's smallness and inverse-chart hypotheses. At inverse temperature one, let $H_0$ be its connected zero-onsite Jacobi half-line, with positive hopping $t_{\rm ref}$ except for $0<s_{\rm ref}<t_{\rm ref}$ on $(4,5)$. Let $E$ retain sites $2,3,\ldots$ and $O$ observe physical sites $1,2$. With $f_0(x)=(1+e^x)^{-1}$ and $g_0(x)=\sqrt{x(1-x)}$, the fixed reference and actual ordinary Petz map are

$$
\begin{gathered}
D_0=f_0(H_0),\quad B_0=E^*D_0E,\quad A_0=g_0(D_0)E g_0(B_0)^{-1},\quad C_W=f_0(H_0+W),\\
R_W=D_0+A_0(E^*C_WE-B_0)A_0^*,\qquad
\mathcal F(W)=(O^*C_WO,O^*R_WO).
\end{gathered}\tag{104.1}
$$

Use the common $(H,L)$ orbital order of (91.2). Put $V=p(1-p)$, $\delta=1-2p>0$, $\xi=2\log((1-p)/p)$, $\theta=\log(p/(1-p))$, $K=\operatorname{diag}(1-p,p)$ and $\rho=\operatorname{diag}(V,(1-p)^2,p^2,V)$. Let $I_1(t)=\log(1-p+pe^t)-pt$, $I_2(t)=\log(1+2V(\cosh t-1))$, and choose the sufficiently small positive tilts with $I_1(a)=I_2(b)=I>0$, $a<\xi$. Write $u=(\xi-a)/2$, $v=\xi/2$, so $0<u<v$.

Fix finite $D\ge0$ and sufficiently large admissible $C>2$ **before** $m\to\infty$. Assume $h_m\to0$, $\sqrt m\,h_m^2\to\infty$, and put $M_m=mh_m^2$, $\Lambda=\{1,2\}\times[C,C+D]$, $s_1(c)=c$, $s_2(c)=c-1$. The exact roots and returned symbols are

$$
\begin{gathered}
I_1(t_1)+\delta(\xi-t_1)\sin^2(ch_m)=I,\qquad
I_2(t_2)+\delta\xi\sin^2((c-1)h_m)=I,\\
q_1(t)=(1-p,(1+e^{-\theta-t})^{-1}),\quad
q_2(t)=((1+e^{\theta-t})^{-1},(1+e^{-\theta-t})^{-1}),\\
L_{j,c,m}=\operatorname{Rot}(-s_j(c)h_m)\operatorname{diag}q_j(t_j(c,m))\operatorname{Rot}(-s_j(c)h_m)^{\mathsf T},\\
W_{j,c,m}=\mathcal F^{-1}(K,L_{j,c,m}),\quad
\tau_{j,c,m}=\operatorname{Dens}(L_{j,c,m}),\quad
\operatorname{Dens}(L)=\det(I-L)\oplus[L-\det(L)I_2]\oplus\det L.
\end{gathered}\tag{104.2}
$$

The implicit function theorem is uniform in $c$ on this compact interval: $t_1=a+O_{C,D}(h_m^2)$ and $t_2=b+O_{C,D}(h_m^2)$. Each uncut Gibbs null is exactly $\rho$, and each full-density entropy is exactly $D(\rho\Vert\tau_{j,c,m})=I$. These are actual preparations in one compact faithful interior subchart, not densities fitted by changing a recovery channel. Positive preparation bonds and nonzero physical-site hopping persist. Every null-return pair and the two returns at the same $c$ have nonzero leading commutators. No assertion that every pair of distinct continuum returns fails to commute is needed.

Delete the same physical bond $(N_m,N_m+1)$ in $H_0$ and in **every** $H_0+W_{j,c,m}$, and recompute (104.1) with that cut reference and its retained compression. Denote the resulting observed densities by $\widehat\rho_{\lambda,m},\widehat\tau_{\lambda,m}$. By (103.4), uniformly in $\lambda$, for a fixed $K_0'>0$,

$$
e^{-K_0'B_m}\tau_{\lambda,m}\preceq\widehat\tau_{\lambda,m}\preceq e^{K_0'B_m}\tau_{\lambda,m},\quad
\eta_m:=\sup_\lambda D_{\rm tr}(\widehat\rho_{\lambda,m}^{\otimes m},\rho^{\otimes m})\le K_0'\sqrt m B_m=o(1),\quad B_m=o(m^{-1/2}).\tag{104.3}
$$

In particular $mB_m=o(\sqrt m)=o(M_m)$ and $B_m=o(|h_m|)$. A sufficient common cut is $N_m-4-(\log m)/(2\kappa)\to\infty$ for the uniform contour exponent in (103.4); necessity is not asserted. The actual cut nulls need not be identical. Define $H_m^\varepsilon(C,D)$ as in §103: maximize $R$ over all physical effects $0\preceq T\preceq I$ with $\operatorname{Tr}\widehat\tau_\lambda^{\otimes m}T\le e^{-R}$ for every label and $\sup_\lambda\operatorname{Tr}\widehat\rho_\lambda^{\otimes m}(I-T)\le\varepsilon$. A label is fixed for an entire tensor row.

### 104.2. The optimized weighted-mean theorem

Put $d=v-u$, $\mathcal R=\sinh u\sinh v/\sinh d$, $H_w=u+wd$, and $f(x)=x\coth x$. For $0\le w\le1$ define

$$
\begin{gathered}
a_w=\frac{\sinh((1-w)d)}{\sinh d},\quad b_w=\frac{\sinh(wd)}{\sinh d},\quad
\dot a_w=\frac{(1-w)\cosh((1-w)d)-a_w\cosh d}{\sinh d},\quad
\dot b_w=\frac{w\cosh(wd)-b_w\cosh d}{\sinh d},\\
z_w=\frac{b_w\sinh v}{\sinh H_w},\quad
T_w=-\frac{2\mathcal R(\dot a_w\cosh u+\dot b_w\cosh v)}{\sinh H_w},\\
P_w=4(H_wz_w-wv)=4\mathcal R[(1-w)f(u)+wf(v)-f(H_w)],\qquad
Q_w=2wv-2H_wz_w^2-T_w.
\end{gathered}\tag{104.4}
$$

The dots differentiate the hyperbolic interpolation functions with respect to $d$ holding $w$ fixed; they do not differentiate the entire expression while varying $u,v$. These functions are analytic near $[0,1]$, and $P_0=P_1=Q_0=Q_1=0$.

**Theorem 104.1 (Sharp two-label mean envelope and an all-effects obstruction).** For every fixed $D\ge0$ and sufficiently large admissible fixed $C$, the maximum $M_m$-scale loss over all original label pairs and all single weighted-geometric-mean converses is $\delta K_{\rm pair}(C,D)$, where

$$
K_{\rm pair}(C,D)=\max_{0\le w\le1}\{(C+D)(D+1)P_w+(D+1)^2Q_w\}.\tag{104.5}
$$

Its maximizing pair is uniquely $(1,C+D),(2,C)$, up to exchanging the pair and replacing $w$ by $1-w$. Its weight $w_{C,D}$ is unique for sufficiently large $C$. There is a unique $w_*\in(0,1/2)$ such that

$$
f'(u+w_*d)=\frac{f(v)-f(u)}d,\quad
w_{C,D}=w_*-\frac{D+1}{C+D}\frac{Q'_{w_*}}{P''_{w_*}}+O_D(C^{-2}),\quad
K_{\rm pair}=C(D+1)P_*+D(D+1)P_*+(D+1)^2Q_*+O_D(C^{-1}),\tag{104.6}
$$

where $P_*=P_{w_*}>P_{1/2}>0$, $Q_*=Q_{w_*}$. For every $0<\varepsilon<1$,

$$
H_m^\varepsilon(C,D)\le mI-\delta K_{\rm pair}(C,D)M_m+o(M_m).\tag{104.7}
$$

More strongly, if $R_m=mI-kM_m+o(M_m)$ with $k<\delta K_{\rm pair}$, then $\inf_{T\ {\rm family\ feasible}}\inf_{\lambda\in\Lambda}\operatorname{Tr}\widehat\rho_{\lambda,m}^{\otimes m}(I-T)\to1$. Thus the conclusion applies uniformly to every actual cut null and every feasible coherent effect. This is sharpness within the stated mean-converse class, not unrestricted attainability.

### 104.3. Full-density angular calculation

For positive $A,B$, write $A\#_w B=A^{1/2}(A^{-1/2}BA^{-1/2})^wA^{1/2}$. If $X,Y$ are positive determinant-one $2\times2$ matrices and $\ell=\operatorname{arcosh}(\operatorname{tr}(X^{-1}Y)/2)$, Cayley–Hamilton gives

$$
X\#_wY=\frac{\sinh((1-w)\ell)}{\sinh\ell}X+\frac{\sinh(w\ell)}{\sinh\ell}Y.\tag{104.8}
$$

Indeed the inner matrix has eigenvalues $e^{\pm\ell}$, and its power is the corresponding affine interpolation. The formula has its continuous value at $\ell=0$. Remove the scalar square roots of the determinants of the middle blocks of the two densities. Weighted homogeneity cancels their scalar logarithms; the vacuum and double sectors cancel separately. The remaining logarithmic defect is traceless, so the **full Fock** defect is exactly $\delta$ times its $HH$ entry. No Fock mass is discarded or renormalized.

For a cross-branch pair put $s=c_1$, $t=c_2-1$, $\Delta=s-t$. Rotate the first high axis to zero. Then $X=\operatorname{diag}(e^u,e^{-u})$, $Y=\operatorname{Rot}(\omega)\operatorname{diag}(e^v,e^{-v})\operatorname{Rot}(\omega)^{\mathsf T}$, the null high axis is $\zeta$, and eventually $\zeta=sh_m$, $\omega=\Delta h_m$. First use the actual half-gaps, before replacing them by $u,v$. Direct expansion gives $\cosh\ell=\cosh d+2\sinh u\sinh v\sin^2\omega$, hence $\ell=d+2\mathcal R\omega^2+O(\omega^4)$. Formula (104.8) has positive log eigenvalue $H_w-T_w\omega^2+O(\omega^4)$ and high-axis angle $z_w\omega+O(\omega^3)$. Its high-null log expectation minus that of the weighted original logs is

$$
(H_w-T_w\omega^2)\cos(2\zeta-2z_w\omega)-(1-w)u\cos(2\zeta)-wv\cos(2\zeta-2\omega)
=P_w\zeta\omega+Q_w\omega^2+O((|\zeta|+|\omega|)^4).\tag{104.9}
$$

The pure $\zeta^2$ coefficient cancels. Analytic matrix functional calculus and simultaneous angle reversal give the fourth-order remainder uniformly in both labels and $w\in[0,1]$. Exact entropy calibration and the $O(h_m^2)$ half-gap changes therefore give

$$
I-D(\rho\Vert\tau_{1,c_1,m}\#_w\tau_{2,c_2,m})
=\delta h_m^2[P_ws(s-t)+Q_w(s-t)^2]+O_{C,D}(h_m^4).\tag{104.10}
$$

For two labels from the same branch with limiting half-gap $x=u$ or $v$, the coefficient divided by $\delta$ is $2w(1-w)(x-\sinh x\cosh x)(s-t)^2\le0$. This follows by taking the continuous equal-gap expansion: $z_w=w$, $T_w=2w(1-w)\sinh x\cosh x$. Its validity when the actual half-gaps differ by $O(h_m^2)$ follows from analyticity of the mean at coincident matrices. The apparent $\ell=0$ singularity in (104.8) is removable. Consequently same-branch pairs cannot yield a positive loss through this single-mean converse.

### 104.4. Global optimization and strict improvement

The Jensen identity in (104.4) follows from $\sinh(wd)=\sinh(H_w-u)$ and $\mathcal R^{-1}=\coth u-\coth v$. For $x>0$,

$$
f''(x)=2\operatorname{csch}^2x(x\coth x-1)>0,\qquad
f'''(x)=2\operatorname{csch}^2x[3\coth x-x(2+3\operatorname{csch}^2x)]<0.\tag{104.11}
$$

For the second sign, the negative bracket multiplied by $\sinh^2x$ is $G(x)=x(\cosh(2x)+2)-\tfrac32\sinh(2x)$; $G(0)=0$ and $G'(x)=4\sinh x(x\cosh x-\sinh x)>0$. Thus $P_w>0$ inside $(0,1)$ and $P''_w=-4\mathcal R d^2f''(H_w)<0$. The unique stationary equation is the first equation of (104.6). Since $f'$ is strictly concave, its integral average on $[u,v]$ is strictly below its midpoint value. Since $f'$ is increasing, $w_*<1/2$. This proves $P_*>P_{1/2}>0$ for every $0<u<v$, including the original zero-width pair.

To optimize both label coordinates, set $F_w(s,t)=P_ws(s-t)+Q_w(s-t)^2$ on $[C,C+D]\times[C-1,C+D-1]$. The ratio $Q_w/P_w$ extends continuously to both weight endpoints: $Q$ is analytic and vanishes there, while strict convexity gives $P'_0>0$, $P'_1<0$. Let $K_0=\max_{[0,1]}|Q_w/P_w|$ using these extensions. If $C>D+1+2K_0(D+1)$, then, for every interior weight and every point of the rectangle,

$$
\partial_sF_w=P_w(2s-t)+2Q_w(s-t)>0,\qquad
\partial_tF_w=-P_ws-2Q_w(s-t)<0.\tag{104.12}
$$

Here $|s-t|\le D+1$, $2s-t\ge C-D+1$, $s\ge C$. This proves the unique cross-endpoint pair uniformly in $w$, even when other pairs have negative separation. For large $C$ its maximum is positive, excluding the same-branch pairs and the zero-weight endpoints. The objective in (104.5) has strictly negative second derivative for sufficiently large $C$, because $\max P''<0$ and $Q''$ is bounded. Its unique interior stationary equation is $(C+D)(D+1)P'_w+(D+1)^2Q'_w=0$. The implicit function theorem at $w_*$ proves (104.6); the change of maximum caused by the weight correction is $O_D(C^{-1})$. In particular the optimized loss exceeds the midpoint envelope by $C(D+1)(P_*-P_{1/2})+O_D(1)>0$ eventually. All large-$C$ statements follow the copy limit and hold $D$ fixed.

### 104.5. Separate budgets, uniformity and actual cut nulls

For any positive $A,B$, any collective effect $T$, and possibly unequal original budgets $\operatorname{Tr}A^{\otimes m}T\le e^{-R_1}$, $\operatorname{Tr}B^{\otimes m}T\le e^{-R_2}$, one has

$$
\operatorname{Tr}(A\#_wB)^{\otimes m}T\le e^{-[(1-w)R_1+wR_2]}.\tag{104.13}
$$

Apply the weighted arithmetic bound to $e^{R_1}A^{\otimes m}$ and $e^{R_2}B^{\otimes m}$ and trace against $T$; its right side is at most one. Weighted homogeneity and tensor multiplicativity identify the left side. These properties hold by functional calculus, including $w=0,1$. No commutation of the effect with either state, no normalization of the synthetic mean, and no replacement of the original family constraints is involved.

For a density $r$ and any $S>0$, the spectral masses $r_a|\langle a,b\rangle|^2$ define a probability law on $L=\log(r_a/s_b)$, even if $S$ is unnormalized. Its mean is $D(r\Vert S)$ and its variance is $V(r,S)=\operatorname{Tr}r(\log r-\log S-D(r\Vert S))^2$. Splitting each overlap through $I-T$ and $T$, then using the weighted $\ell^2$ triangle inequality and $T^2\preceq T$, gives at cost $e^{-R}$

$$
\sqrt{\Pr\{L_m\le R-g\}}\le\sqrt{\operatorname{Tr}r^{\otimes m}(I-T)}+e^{-g/2},\qquad g>0.\tag{104.14}
$$

For $S=\tau_1\#_w\tau_2$, faithfulness is uniform over the compact label-pair/weight set: if the original densities are bounded below by $\gamma I$, monotonicity gives $S\succeq\gamma I$. Their upper bounds and weighted arithmetic give uniform upper bounds as well. Thus all spectral log ratios and third moments are bounded, without choosing continuous eigenvectors. The limiting cross-branch variance is $V[(1-w)^2a^2+2w(1-w)ab+2w^2b^2]>0$, uniformly bounded away from zero on $[0,1]$; it retains the covariance $Vab$ of the original two scores. Same-branch variances have their positive single-branch limits. Berry–Esseen and (104.14) therefore give uniformly a necessary threshold $mD(\rho\Vert S)+O_\varepsilon(\sqrt m)$ for rejection at most fixed $\varepsilon<1$. For rejection one, Chebyshev already suffices, since $m/M_m^2=1/(mh_m^4)\to0$.

An actual-cut feasible effect has the two corresponding uncut costs at threshold $R-K_0'mB_m$ by (104.3). Equations (104.13)–(104.14) apply to the uncut mean. Every actual null differs from the ideal null by at most $\eta_m$ in rejection probability. Since $mB_m=o(\sqrt m)$, this transfers the converse to all cut nulls and proves (104.7) and the uniform rejection-one assertion. The remainder $O(mh_m^4)$ in (104.10) is $o(M_m)$. Compactness and the uniform remainders also show that labels or weights depending on $m$ cannot improve this mean class's leading coefficient beyond (104.5). If retaining the finer $\sqrt m$ correction, its center must remain the **exact** $mD(\rho\Vert S)$; replacing it by the second-order expansion can discard terms larger than $\sqrt m$.

### 104.6. Comparison, continuum activity and the open boundary

The actual all-label readout of Theorem 103.2 supplies the independent attainable upper side of the loss bracket

$$
\delta K_{\rm pair}(C,D)\le\liminf_m\frac{mI-H_m^\varepsilon}{M_m}
\le\limsup_m\frac{mI-H_m^\varepsilon}{M_m}\le\delta\inf_q L_D(C,q).\tag{104.15}
$$

By Corollary 103.3 its right side is $\delta C\max\{L_A(D),L_B(D)\}+O_D(1)$, whereas the left side is $\delta C(D+1)P_*+O_D(1)$. For $D>D_*$ that specified readout has two branch-2 leading endpoints. The mean envelope instead always uses the cross-branch endpoints above. Neither competition identifies the active set of an unrestricted least-favorable whole-power mixture. The genuine quantum mixture of Theorem 103.1 remains the all-effects spectral object.

At every finite row, each alternative cost and each cut-null rejection is continuous in $c$. Imposing them on a dense subset of each branch is exactly equivalent to imposing them on the whole continuum. If $D>0$, deleting finitely many individual labels, including the maximizing endpoints, leaves the feasible set and exponent unchanged. Endpoint witnesses are therefore not individually essential preparations in the point-deletion sense. At $D=0$ there are two discrete labels, and this dense-set deletion argument does not apply.

The inverse physical realization and same-cut bounds are inherited from preceding-volume Proposition 2.1 and §§5,52, and §§91–103 here. Ordinary Gaussian Petz retains [Swingle–Wang, Eq. (7), §III](https://arxiv.org/abs/1811.04956). Weighted-mean comparison and its compound-testing use retain [Mosonyi–Szilágyi–Weiner, §IV.A, (IV.95)–(IV.97)](https://arxiv.org/abs/2011.04645) and [Frenkel–Mosonyi–Vrana–Weiner, §§II, IV–V](https://arxiv.org/abs/2503.13379). Whole-power mixture context retains [Berta–Brandão–Hirche, Theorem 1.1](https://arxiv.org/abs/1709.07268); the Schur envelope provenance remains that in §103. The addition here is the explicit all-weight angular coefficient, its strictly concave Jensen-gap reduction and nonmidpoint maximizer, the sharp two-coordinate continuum envelope, its constant term, and the uniform actual-cut consequence. No new general operator mean, Gaussian recovery theorem or composite Stein theorem is claimed.

The author replay was rerun without changing its audited bytes; all 774 checks passed. Portable [author replay](../../../replay/jacobi-104/replay.py), [independent replay](../../../replay/jacobi-104/independent_check.py), [audit](../../../replay/jacobi-104/audit.txt) and [provenance](../../../replay/jacobi-104/provenance.json) accompany this section. The publication copy changes only repository/output plumbing, source-hash assertions and compact reporting. The separate independent replay passed 765 checks: exact derivative identities, a different trace-invariant derivation of the angular coefficient, full-density exact calibration and fourth-order remainders, same-branch signs, the four-outcome variance, complex noncommuting budget/tensor comparisons, the spectral triangle inequality, and the actual ordinary Petz sandwich on complete finite Fock matrices before and after the same cut. These finite computations support the proofs; they do not certify an infinite-half-line inverse radius. The inherited analytic chart and contour estimates remain explicit hypotheses.

The sharp unrestricted coefficient, its existence for every fixed $C,D$, the support of unrestricted least-favorable whole-power mixtures, and equality of the two sides of (104.15) remain open. No unrestricted label switch, exchanged $m,C$ limits, growing width, independently refitted recovery, Lean/kernel verification or official acceptance is asserted.

## 追加锚（本行以下为增补区）
