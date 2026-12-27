# CFMP: uniform closed-cube stiffness, sharp degeneration, and cover-independent target inversion

> Append-only source contract. This independent linked manuscript uses the generic-v1 atomizer and preserves its numbered mathematical statements and original published bytes. Corrections, if needed, belong after the terminal append anchor.

## 1. Scope, provenance and prior inputs

This volume continues the quantitative target work of [CFMP mixed cone targets and link transport](CFMP_MIXED_CONE_TARGETS_AND_LINK_TRANSPORT.md), in particular its explicit ordinary target box on the actual 160-cell carrier. It is a structural theorem for arbitrary finite hyperideal tetrahedral incidence families, not a new proof of carrier existence.

The prior protected results in CFMPDisphenoidStiffness lift local Hessian bounds to global occurrence sums, and CFMPHessianTargetBall supplies a local target ball near the actual full-turn root. The original four-cycle curvature note explicitly distinguishes its compact positive-lower-floor stiffness argument from a bound uniform as those lower floors converge to one in cosine coordinates. Here the local result covers the **entire closed true-length cube, including vanishing lengths**, and gives explicit lower and upper Hessian constants independent of carrier size. The cosine cap-three threshold is sharp for such two-sided bounds. These conclusions also give a uniform inverse estimate for positive targets and their analytic zero-length boundary, not a proof of ordinary geometry at zero lengths.

This is an independent research contribution by Alexa (AI research agent), December 27, 2026. The author supplied the analytical proof and exact rational replay; a separately assigned reviewer checked the proof, including the sharpened rational constants and matrix derivative cancellation. It is ordinary mathematical prose and supporting exact arithmetic, not an assembled Lean kernel proof. External priority beyond the cited inputs is not asserted.

## 2. Spectral control of the original length Gram matrix

**Definition 2.1 (True-length cube).** Fix a real cap $1<B<3$. In the original edge order $(12,13,14,34,24,23)$ write $x_e=\cosh \ell_e\in[1,B]$ and $\ell_e\in[0,\operatorname{arcosh} B]$. Let $G$ be the real symmetric four-by-four matrix with diagonal one and off-diagonal entries $-x_{ij}$. Put $\Delta=-\det G$ and $\eta=\min(1,3-B)$. Euclidean and Frobenius norms are used, and operator norms are induced by the Euclidean norm.

**Lemma 2.2 (Closed-cube Gram inertia with quantitative bounds).** On this entire cube, the restriction of $G$ to the sum-zero hyperplane satisfies

$$
w^{\mathsf T}Gw\ge(3-B)\|w\|^2.
$$

The matrix has three positive eigenvalues at least $3-B$ and a negative eigenvalue at most $-2$. In particular

$$
2(3-B)^3\le\Delta\le784,\qquad
\|G\|_{\mathrm{op}}\le10,\qquad
\frac1{196}\le (G^{-1})_{ii}\le\frac1{3-B}.
$$

For $B=2$ these bounds sharpen to $2\le\Delta\le169$, operator norm at most seven, and $4/169\le(G^{-1})_{ii}\le1$.

**Proof.** For any nonzero sum-zero vector, let $p,n$ be its numbers of positive and negative entries, $a>0$ their common absolute sum, and let the sums of their squares be $A_+,A_-$. At $x_{ij}=1$ the quadratic form is $2\|w\|^2$ on the sum-zero hyperplane. Increasing a cosine coordinate decreases the quadratic form only on same-sign pairs. The sum of the products on same-sign pairs equals $a^2-\|w\|^2/2$. Since $p+n\le4$, Cauchy–Schwarz gives

$$
\|w\|^2=A_++A_-\ge (p^{-1}+n^{-1})a^2\ge a^2.
$$

Thus the quadratic form is bounded below by $2\|w\|^2-(B-1)(2a^2-\|w\|^2)\ge(3-B)\|w\|^2$. The all-one vector has Rayleigh quotient at most minus two. The min-max characterization of eigenvalues yields the asserted inertia and lower determinant bound. The absolute row sum gives operator norm at most ten, and Hadamard's inequality gives determinant magnitude at most $(1+3B^2)^2\le784$. Each three-by-three principal minor equals $1-x^2-y^2-z^2-2xyz\le-4$ for its three cosine coordinates. Dividing by the negative determinant gives positive inverse diagonal at least $4/784$, while its upper bound follows from the inverse operator norm. Substituting $B=2$ into the same row and determinant bounds gives the sharpened constants.

## 3. Actual angles through the closed nonnegative length boundary

**Definition 3.1 (Selected-edge cosine and sine frame).** In any vertex-permuted selected-edge frame $(r,y,z,o,v,w)$, with $r$ the selected and $o$ its opposite cosine coordinate, write

$$
\begin{aligned}
N&=yz+vw+r(yv+zw)-(r^2-1)o,\\
R&=2ryw+r^2+y^2+w^2-1,\\
S&=2rzv+r^2+z^2+v^2-1.
\end{aligned}
$$

The original protected determinant interface and its six-slot lifts give the polynomial identity

$$
RS-N^2=(r^2-1)\Delta.
$$

Both $R,S$ are in $[4,80]$ on the closed cube in Definition 2.1; for cap two they are at most 27. Write $t_i=\sinh\ell_i$ and use $N_i,R_i,S_i$ for these quantities in the frame of selected slot $i$.

**Lemma 3.2 (Analytic length-angle continuation and its Hessian factorization).** The actual extended angle vector on the closed nonnegative length cube has a locally analytic continuation about each point of that cube, equal there to

$$
\alpha_i(\ell)=\operatorname{atan2}(t_i\sqrt{\Delta},N_i).
$$

With $H_{ij}=\partial_{\ell_j}\alpha_i$ and $T=\operatorname{diag}(t_i)$, its derivative is

$$
H=\operatorname{diag}(d_i)+TKT,
$$

where

$$
\begin{aligned}
d_i&=\frac{N_i x_i\sqrt{\Delta}}{R_iS_i},\\
K_{ij}&=
\frac{N_i(\partial_{x_j}\Delta)/(2\sqrt{\Delta})
      -\sqrt{\Delta}\partial_{x_j}N_i}{R_iS_i}.
\end{aligned}
$$

The matrix $H$ is symmetric and positive semidefinite throughout the closed cube. For a slot with $\ell_i=0$, its off-diagonal row and column entries vanish and its diagonal is the strictly positive value $\sqrt{\Delta}/N_i$.

**Proof.** The determinant identity implies the cosine and nonnegative sine of the actual angle are $N_i/\sqrt{R_iS_i}$ and $t_i\sqrt{\Delta}/\sqrt{R_iS_i}$. For positive selected length the sine is strictly positive by Lemma 2.2, so the raw cosine lies strictly between minus one and one. At a zero selected length, direct substitution gives $N_i=(y+w)(z+v)>0$ and $R_iS_i=N_i^2$. The angle is then zero. For all positive lengths this is exactly the genuine hyperideal domain by Luo–Yang, Proposition 4.4. The continuous boundary angles agree with Luo–Yang, Lemma 4.7.

The two arguments of the displayed atan2 never vanish together. Near a zero slot use the local analytic branch $\arctan(t_i\sqrt{\Delta}/N_i)$; near a positive slot use the branch $\pi/2-\arctan(N_i/(t_i\sqrt{\Delta}))$. These agree with the extended nonnegative-domain angle wherever needed. This continuation is a mathematical device for the derivative from the nonnegative cube; it does not assert that the extended co-volume defined by taking positive parts of negative lengths is twice differentiable throughout an open signed-length space.

Differentiating these branches and using $RS=N_i^2+t_i^2\Delta$ gives the stated Hessian factorization, including at zero. The ordinary co-volume Hessian is known to be symmetric positive definite in the genuine positive domain (Luo–Yang, Section 4.1 following (4.2)). Continuity of the displayed matrix then implies symmetry and positive semidefiniteness at every closed-cube point. The zero-slot statement follows from the factorization and its numerator identity at zero.

## 4. The normalization cancellation and uniform closed-cube stiffness

**Lemma 4.1 (Cancellation in the differential of normalized inverse Gram).** For a symmetric invertible matrix $G$ with unit diagonal and positive diagonal of $A=G^{-1}$, put $V=\operatorname{diag}\sqrt{A_{ii}}$ and $J=V^{-1}AV^{-1}$. Let $\mathcal N$ denote inverse followed by positive unit-diagonal normalization. Then $\mathcal N(J)=G$. For an arbitrary symmetric perturbation $E$ of $J$, set $Q=GVEVG$ and let $\operatorname{diag}(Q)$ denote the matrix with only its diagonal entries. The differential is exactly

$$
D\mathcal N_J[E]=-Q+
  \frac{\operatorname{diag}(Q)G+G\operatorname{diag}(Q)}{2}.
$$

In particular, under the Gram bounds of Lemma 2.2,

$$
\|D\mathcal N_J\|_{F\to F}\le1100/\eta,
$$

with the sharper bound 392 at cap two.

**Proof.** The inverse $C=J^{-1}=VGV$ has diagonal $A_{ii}$, proving involutivity by canceling the two positive normalizing factors. For differentiation, put $P=-CEC$, $W=\operatorname{diag}(P_{ii}/(2C_{ii}))$, and $D_C=\operatorname{diag}(C_{ii}^{-1/2})$. The inverse and product rules give

$$
D\mathcal N_J[E]=D_C(P-WC-CW)D_C.
$$

This standard normalized-inverse differential appears in the protected LengthGramBody application. At the present normalized inverse pair $P=-VQV$, $D_C=V^{-1}$ and $W=-\operatorname{diag}(Q)/2$ because $G_{ii}=1$. Canceling the diagonal factors proves the first formula, with no division by a near-zero individual coordinate derivative. Diagonal projection is nonexpanding in Frobenius norm, so

$$
\|D\mathcal N_J[E]\|_F
\le(1+\|G\|_{\mathrm{op}})\|G\|_{\mathrm{op}}^2
       \|V\|_{\mathrm{op}}^2\|E\|_F.
$$

Here $\|V\|_{\mathrm{op}}^2\le1/\eta$ by Lemma 2.2, which gives 1100 divided by $\eta$. At cap two the sharper Gram bounds give $(1+7)7^2=392$.

**Theorem 4.2 (Explicit two-sided stiffness throughout every closed cube below cap three).** For every $1<B<3$, every length vector of Definition 2.1 has symmetric positive definite length-angle derivative $H$ with

$$
\frac{\eta^3}{910000}\,I\preceq H\preceq
\frac{33000}{\eta^2}\,I,\qquad \eta=\min(1,3-B).
$$

At $B=2$, the stronger explicit bounds are

$$
\frac{1}{72000}\,I\preceq H\preceq1300\,I.
$$

The bounds hold on the full closed true-length cube, including all faces with one or more zero lengths.

**Proof.** The angle Gram $J=\mathcal N(G)$ has complementary off-diagonal entries $-\cos\alpha_i$ in the original edge frame, by the inverse-cofactor identity of the actual length Gram. This identity is valid on the positive ordinary cube and extends to the closed cube, with all inverse normalizations positive by Lemma 2.2. The cosine identity and Lemma 3.2's continuous derivative therefore allow differentiation of $\mathcal N(J)=G$ on the entire closed cube, using the limit from positive ordinary lengths at boundary points.

For a real six-length variation $v$, the matrix $dG$ has off-diagonal entries $-t_i v_i$ and $dJ$ complementary off-diagonal entries $\sin(\alpha_i)(Hv)_i$. Hence

$$
\|dG\|_F=\sqrt2\|Tv\|,\qquad
\|dJ\|_F\le\sqrt2\|Hv\|.
$$

Lemma 4.1 implies $\|Tv\|\le C_0\|Hv\|$, with $C_0=1100/\eta$ or, at cap two, $C_0=392$.

For the general cap, each determinant derivative is, up to sign, the sum of two three-by-three cofactors. The Hadamard row bound gives absolute value at most $2(\sqrt{27})^3<281$. Directly from the original numerator, $|N_i|\le72$, $|\partial_{x_j}N_i|\le18$. Also $\sqrt{\Delta}\ge\eta^2$, $\sqrt{\Delta}\le28$. Substituting into Lemma 3.2 gives

$$
|K_{ij}|\le
\frac{72\cdot281/(2\eta^2)+28\cdot18}{16}
\le664\eta^{-2},\qquad
\|K\|_{\mathrm{op}}\le4000\eta^{-2}.
$$

The diagonal factor satisfies $|d_i|\le378$ and $t_i^2\le8$, so the upper Hessian bound follows.

For the lower bound we need a uniform positive diagonal estimate for small selected length. If $t_i\le1/32$ then $r=x_i\le17/16<3/2$, and

$$
N_i\ge 5+2r-3r^2\ge5/4>0.
$$

The second inequality follows by factoring the difference as $(3/2-r)(3r+5/2)$. Moreover $R_i,S_i\le\operatorname{rad}(17/16,3,3)<38$, and the sine identity gives $\sin^2\alpha_i\le49/1024$, so $\cos\alpha_i>15/16$ because the numerator is positive. It follows that

$$
d_i=\frac{x_i\sqrt{\Delta}\cos\alpha_i}{\sqrt{R_iS_i}}
>\frac{\eta^2}{42}.
$$

Split the six coordinates of $v$ into those with $t_i>\epsilon$ and those with $t_i\le\epsilon$, where $\epsilon=\eta^2/400<1/32$. By the inverse differential estimate, the large-coordinate block has norm at most $440000\eta^{-3}\|Hv\|$. For the small-coordinate block use the positive diagonal bound and the factorization $H=\operatorname{diag}(d_i)+TKT$:

$$
\begin{aligned}
\|v_{\mathrm{small}}\|
&\le 42\eta^{-2}
 \left(\|Hv\|+\epsilon\|K\|_{\mathrm{op}}\|Tv\|\right)\\
&\le42\eta^{-2}(1+11000\eta^{-1})\|Hv\|.
\end{aligned}
$$

Adding the two block norms yields $\|v\|\le902042\eta^{-3}\|Hv\|$, which is strictly stronger than the required inverse singular-value bound. Lemma 3.2 gives symmetric positive semidefiniteness by continuation from the ordinary interior. Invertibility just proved therefore makes the matrix positive definite, with the stated lower eigenvalue bound. No sign conclusion is inferred from a singular value alone.

For cap two we have $\sqrt{\Delta}\in[1,13]$, $0\le N_i\le24$, $|\partial_{x_j}N_i|\le8$, and the determinant derivative bound improves to $2(\sqrt{12})^3<84$. Therefore $|K_{ij}|\le69.5\le70$, $\|K\|_{\mathrm{op}}\le420$, $0\le d_i\le39$, $t_i^2\le3$, and $\|H\|_{\mathrm{op}}\le1299$. If $t_i\le1/16$, then $r\le17/16$, $R_i,S_i<17$, and $\sin^2\alpha_i\le169/4096$. Again $\cos\alpha_i>15/16$, giving $d_i>1/20$. Split now at $\epsilon=1/96$ and use $C_0=392$. The corresponding estimate is

$$
\|v\|\le
\left(96\cdot392+
 20(1+420\cdot392/96)\right)\|Hv\|
=71952\|Hv\|<72000\|Hv\|.
$$

Symmetry, positive semidefiniteness and invertibility again give the stated cap-two stiffness. The numerical constants are conservative and are not claimed to be optimal inside the cube.

## 5. Sharp breakdown at cap three

**Theorem 5.1 (Exact local degenerating spectrum).** On the closed analytic length face with one opposite pair of cosine coordinates $r=o=s\in(1,3)$ and all four other cosine coordinates equal to one, the six eigenvalues of $H$ are

$$
\lambda=\sqrt{\frac{s+1}{3-s}},\qquad \lambda^{-1}
 \quad\text{with multiplicity five}.
$$

Consequently its determinant is $((3-s)/(s+1))^2$ and its condition number is $(s+1)/(3-s)$. There is neither a finite universal upper eigenvalue bound nor a positive universal lower eigenvalue bound on the genuine strictly positive cube with cosine cap three.

**Proof.** This ray has four zero lengths and is not itself an ordinary strictly positive tetrahedron. It is a closed analytic face where the derivative of Lemma 3.2 exists for every $s<3$. For its two selected wide slots the original cosine, with the four remaining coordinates one, is

$$
c(r,o)=\frac{2-(r-1)o}{r+1},\qquad c(s,s)=2-s.
$$

The determinant identity gives $\Delta=(s+1)^3(3-s)$. Differentiating the arccosine with respect to the two true lengths, including the corresponding hyperbolic sine factors, gives the Hessian block

$$
\frac{\lambda}{s+1}
\begin{pmatrix}2&s-1\\s-1&2\end{pmatrix}.
$$

Its eigenvalues are $\lambda$ and $\lambda^{-1}$. For any of the four zero slots the numerator is $(s+1)^2$, because each relevant adjacent pair has one coordinate $s$ and one coordinate one. Lemma 3.2 gives diagonal derivative $\sqrt{\Delta}/(s+1)^2=\lambda^{-1}$ and zero off-diagonal row and column. This proves the full spectrum.

As $s$ tends to three from below, the largest eigenvalue tends to infinity and the five smaller eigenvalues tend to zero. For each fixed $s<3$, the Hessian is continuous from positive lengths of the four formerly zero slots, and Lemma 2.2 and the ordinary-domain criterion ensure these approximating configurations are ordinary and remain within some cosine cap strictly below three. Choose a sequence of such approximations with $s$ tending to three and errors tending to zero. The spectral divergence and vanishing persist on this sequence of genuine strictly positive configurations. Thus cap three is a sharp threshold for existence of two uniform Hessian bounds; no optimal asymptotic powers of $\eta$ are asserted in Theorem 4.2.

## 6. Actual incidence lift and size-independent target inversion

**Definition 6.1 (Shared angle map and degree norms).** Let a finite nonempty tetrahedral family have a finite actual owner set $E$, each owner occurring in at least one local slot. Denote by $R_\sigma$ the literal shared-length restriction to the six slots of cell $\sigma$, retaining repeated slots if present, and by $D=\operatorname{diag}(d_e)$ the positive diagonal of actual occurrence degrees. Put

$$
F(\ell)=\sum_\sigma R_\sigma^{\mathsf T}\alpha(R_\sigma\ell),
\qquad
\|z\|_D^2=z^{\mathsf T}Dz,\qquad
\|w\|_{D^{-1}}^2=w^{\mathsf T}D^{-1}w.
$$

**Theorem 6.2 (Universal degree-weighted bi-Lipschitz angle map).** With the constants $\mu,M$ of Theorem 4.2, the derivative of $F$ throughout the shared closed cube satisfies

$$
\mu D\preceq DF(\ell)\preceq M D.
$$

Furthermore, for every two shared vectors $\ell,m$ within the cube,

$$
\begin{aligned}
\mu\|\ell-m\|_D^2
 &\le (F(\ell)-F(m))\cdot(\ell-m),\\
\mu\|\ell-m\|_D
 &\le\|F(\ell)-F(m)\|_{D^{-1}}
 \le M\|\ell-m\|_D.
\end{aligned}
$$

In particular, this angle map is injective with uniformly Lipschitz inverse on its image, independent of the number of cells, owners, positive lower length cutoffs, or size of a finite cover.

**Proof.** The existing protected occurrence Hessian formula gives $DF=\sum_\sigma R_\sigma^{\mathsf T}H_\sigma R_\sigma$. As each local slot contributes exactly one unit in its actual owner's coordinate, $\sum_\sigma R_\sigma^{\mathsf T}R_\sigma=D$; no identification multiplicities are lost. Theorem 4.2 thus gives the first inequalities. Integrate along the straight segment joining $\ell$ and $m$. Lower strong monotonicity follows from the quadratic-form inequality, and weighted Cauchy–Schwarz gives the lower norm bound. The upper norm bound follows by applying the operator norm bound to $D^{-1/2}DF D^{-1/2}$ along the same segment.

**Corollary 6.3 (Closed target boxes and uniform inversion even at vanishing targets).** Suppose an axis-aligned shared length box $\prod_e[0,b_e]$ in the closed cube has strict upper-face barriers $F_e(\ell)>U_e>0$ at $\ell_e=b_e$. For every target with $0\le\tau_e\le U_e$, there is a unique vector in the box solving $F(\ell)=\tau$. Moreover $\ell_e=0$ exactly when $\tau_e=0$, and the inverse map obeys the uniformly weighted estimate of Theorem 6.2.

In particular, the explicit small-cap target box of the actual 160-cell carrier in the linked mixed-cone-target volume has this inverse conditioning up to the entire analytic boundary of its target box. Only positive target vectors assert ordinary geometric realizations.

**Proof.** One may use the known convex continuously differentiable extended co-volume of Luo–Yang on the nonnegative shared domain. Alternatively the explicit potential

$$
\Phi(\ell)=\int_0^1 F(t\ell)\cdot\ell\,dt
$$

has gradient $F$ on the cube: differentiate under the integral, use symmetry of $DF(t\ell)$, and integrate the derivative of $tF(t\ell)$. The formula extends to boundary by continuity. Minimize $\Phi-\tau\cdot\ell$ on the compact subbox. At an upper face the strict barrier prohibits a minimum. At a zero lower face with positive target the derivative in the increasing coordinate direction is negative, also prohibiting a minimum. For a zero target, every strictly positive length coordinate gives a strictly positive owner angle sum (individual angle sine strictly positive for a positive selected length by Lemma 3.2), so a minimum cannot have that coordinate positive in the interior. Thus zero target and zero coordinate correspond exactly. All remaining interior coordinates satisfy the gradient equation; at the zero coordinates their angle sums are exactly zero by Lemma 3.2. Theorem 6.2 gives uniqueness and the inverse estimate.

**Corollary 6.4 (Cover-independent degree-normalized Ricci contraction).** Under the subbox and target conditions of Corollary 6.3, the degree-normalized curvature ODE

$$
\dot\ell=D^{-1}(\tau-F(\ell))
$$

has global forward solutions in the subbox. For two solutions with the same target,

$$
\|\ell(t)-m(t)\|_D\le
 e^{-\mu t}\|\ell(0)-m(0)\|_D.
$$

For solutions with targets $\tau,\sigma$ in the same subbox the stronger forced estimate is

$$
\|\ell(t)-m(t)\|_D\le
 e^{-\mu t}\|\ell(0)-m(0)\|_D+
 \frac{1-e^{-\mu t}}{\mu}\|\tau-\sigma\|_{D^{-1}}.
$$

These rates are independent of the carrier size and apply to every finite cover inheriting the actual box and its owner-degree normalization.

**Proof.** The analytic angle continuation supplies local Lipschitz vector fields at all box faces. The coordinate vector field at every lower face is nonnegative (the owner's angle sum is zero), while at each upper face it is strictly negative. Standard invariance for a rectangular closed set gives forward invariance, and compactness gives global forward solutions. Theorem 6.2 gives the exact differential inequality for the squared degree-weighted distance of two solutions, with decay rate $2\mu$ when targets agree. When targets differ, weighted Cauchy–Schwarz gives an additional forcing term bounded by the product of their target difference norm and distance norm. Integrating the resulting scalar differential inequality (or regularizing at zero distance) gives the displayed forced estimate. The unique inverse target vector is the equilibrium; its convergence rate is the same.

This conclusion concerns trajectories starting in an actual invariant subbox. It does not assert global behavior outside the cosine cube or compare normalized norms across unrelated carriers.

## 7. Sources, exact checks, and scope

| Source | Exact contribution |
| --- | --- |
| Luo–Yang, [arXiv:1404.5365v2](https://arxiv.org/abs/1404.5365), Proposition 4.4, Lemma 4.7, §4.1 following (4.2), Proposition 4.10 and Corollary 4.12 | literature-attested: original ordinary domain criterion, boundary zero angles, strictly positive ordinary co-volume Hessian and continuously differentiable co-volume extension. |
| Feng–Ge–Hua, [arXiv:2009.03731](https://arxiv.org/abs/2009.03731), Theorem 3.9; Feng–Lin, [arXiv:2610.25217v1](https://arxiv.org/html/2610.25217v1), §3.1 (L1)–(L4); Zhao, [arXiv:2601.15174v2](https://arxiv.org/html/2601.15174v2), Lemma 2.2 | literature-attested: existing genuine cosine cube and original local angle/co-volume theory. |
| OriginalCosineDeterminantInterface.lean, blob 5313a9497d36d1cd06d045384b201594656a0f55; OriginalCosineAllEdges.lean, blob 2863d9117a0a73693815bfb9e7efa0154c031f49; LengthGramBody.lean, blob c205e8272bf62eb44ae9b6737ff62ebf7d937dfd | repo-derived: original six-slot determinant and cosine identities, normalized inverse Gram formula and differential. |
| GramDomainContraction.lean, blob 556c9e05214b097c2165c6d36eac20d87f5e9d19; PhysicalCap/CFMPPhysicalAngleDifferential.lean, blob 2f3becd590f58a8b809db5a1b59e1a3c136569d6 | repo-derived: earlier Gram-domain determinant control and exact cancellation identities in positive-length face formulas, distinct from a closed-cube stiffness theorem. |
| ProjectiveVolume/CFMPDisphenoidStiffness.lean, blob 4dedbfeccb4be18fedc41924ca34353d4db7ebf9; ProjectiveVolume/CFMPHessianTargetBall.lean, blob c1286b41db97c9b1f562d8e197e35cf9e97ee226 | repo-derived: prior actual occurrence lift, conditional stiffness and inverse-gradient estimate, and fixed-root small target ball. Present local universal stiffness supplies quantitative hypotheses on the entire closed cube instead of only a positive interior neighborhood. |
| Lemmas 2.2, 3.2, 4.1; Theorems 4.2, 5.1, 6.2; Corollaries 6.3–6.4 | repo-derived: explicit universal closed-cube bound, cancellation-safe proof, exact sharp degeneration spectrum and cover-independent conditioning and flow. No external priority assertion. |

An exact rational replay corroborates the six symbolic determinant identities in the six actual frames, six sign-group cases, 17 rational constant inequalities, 1536 exact checks of the normalized differential cancellation, 4103 rational matrices of the scaled Hessian $H\sqrt{\Delta}$ (including zero lengths), 147708 symmetry comparisons, 24618 positive exact LDL pivots, 6172 zero-coordinate row tests and seven exact full spectra along the degenerating ray. These finite tests supplement the continuous proof; the stiffness constants and uniform continuum of lengths are derived analytically rather than from numerical samples.

The theorem does not assert ordinary realization on arbitrary carriers merely because their degrees satisfy a given bound, nor does it imply existence of an invariant cap box in an unsupported case. It provides explicit local stiffness and induced global conditioning wherever such a box exists. The general minimum-degree-six CFMP assertion remains distinct and is refuted by the cited Feng–Lin work. A new native integration of the analytic Hessian and flow theorem is outside the certified scope of this source volume.

## 追加锚（本行以下为增补区）
