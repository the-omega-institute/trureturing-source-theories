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
