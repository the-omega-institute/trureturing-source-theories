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

## 8. Exact minimum of the length Gram determinant on the closed cube

This refinement improves the conservative stiffness constants in Theorem 4.2 to their sharp orders as the upper cosine cap approaches three. It uses an exact closed-cube determinant minimum and a cancellation-safe expression for the inverse length-angle Hessian. The previously published proof and statements remain unchanged.

**Theorem 8.1 (Exact cube minimum).** For $1\le B\le3$ and the six independent cosine coordinates of Definition 2.1,

$$
\min_{x\in[1,B]^6}\Delta(x)
 =\min\{16,(B+1)^3(3-B)\},\qquad \Delta=-\det G.
$$

Thus for $1<B<3$, with $\eta=\min(1,3-B)$, one has $\Delta\ge16\eta$. In particular, the entire cap-two cube has $\Delta\ge16$.

**Proof.** In the original selected-edge frame, the coefficient of $r^2$ in $\Delta$ is exactly $1-o^2$, where $o$ is the opposite cosine coordinate. Indeed, the determinant terms containing both symmetric entries $-r$ must occupy the two associated rows and columns. The remaining two indices are either fixed or transposed, giving the coefficients $+1$ and $-o^2$ in the negative determinant. No higher power of $r$ occurs. The same argument holds for every selected edge. Hence $\Delta$ is separately concave in each of its six variables on the closed cube, since every opposite coordinate is at least one. Successively replacing each coordinate by one of its two endpoints without increasing $\Delta$ shows its minimum equals the minimum over the 64 vertices.

Write $t=B-1\in[0,2]$. Exact polynomial expansion at the vertices gives the following exhaustive table. Each coordinate is independently $1$ or $1+t$; multiplicities count the resulting six-bit patterns in the original edge order.

| Determinant polynomial in $t$ | Multiplicity |
| --- | ---: |
| $16$ | 1 |
| $16+8t$ | 6 |
| $16+16t+4t^2$ | 12 |
| $16+24t+12t^2$ | 4 |
| $16+16t-4t^3-t^4$ | 3 |
| $16+24t+8t^2-2t^3-t^4$ | 12 |
| $16+24t+12t^2+2t^3$ | 4 |
| $16+32t+20t^2+2t^3-t^4$ | 12 |
| $16+32t+16t^2$ | 3 |
| $16+40t+32t^2+8t^3$ | 6 |
| $16+48t+48t^2+20t^3+3t^4$ | 1 |

The fifth row consists precisely of the three choices of opposite high-coordinate pair, all remaining coordinates being one. Its polynomial is $(t+2)^3(2-t)=(B+1)^3(3-B)$. All other rows are at least 16 on $0\le t\le2$: for the sixth use $2t^3\le4t^2$ and $t^4\le4t^2$, and for the eighth use $t^4\le4t^2$. Every remaining row has nonnegative nonconstant coefficients. The all-one corner and an opposite-high corner attain the two candidate minima, respectively. This proves the exact minimum.

When $B\le2$ the fifth row is at least 16 because $t\le1$ gives $4t^3+t^4\le5t$. When $2\le B<3$ its value is at least $27(3-B)$, and $\min(16,27\eta)\ge16\eta$. These yield the stated uniform determinant bounds.

The finite table is a census of exact polynomials, not a sampling of continuous coordinate values. Separate concavity and the polynomial inequalities prove the entire cube statement.

## 9. Exact inverse length-angle Hessian

Length-angle Jacobians and their duals have a substantial prior literature. In particular, Ren Guo, [Calculus of generalized hyperbolic tetrahedron](https://arxiv.org/abs/1007.0453), Theorem 1, computes the angle-length Jacobian, while Alexander Kolpakov and Jun Murakami, [The dual Jacobian of a generalised hyperbolic tetrahedron, and volumes of prisms](https://arxiv.org/abs/1409.3355v5), Theorem 6, derives a Jacobian formula for generalized tetrahedra. We use the existing original hyperideal angle formula and produce an independent normalized-inverse derivation specialized to all-hyperideal tetrahedra. We do not claim first discovery of the length-angle derivative. The new quantitative contribution is its cancellation-safe use on the entire closed cosine cube together with Theorem 8.1.

**Theorem 9.1 (Exact inverse entries continued to zero lengths).** Let $H=D_\ell\alpha$ be the actual length-angle derivative in Lemma 3.2 and put $t_{ij}=\sinh \ell_{ij}$. On the entire closed cube with $1<B<3$, the symmetric inverse matrix satisfies the following exact formulas. For a row edge $ab$ and complementary vertices $c,d$,

$$
\begin{aligned}
\sqrt{\Delta}(H^{-1})_{ab,ab}
 &=
 x_{ac}x_{bd}+x_{ad}x_{bc}
 +x_{ab}(x_{ac}x_{ad}+x_{bc}x_{bd}),\\
\sqrt{\Delta}(H^{-1})_{ab,cd}
 &=-t_{ab}t_{cd},\\
\sqrt{\Delta}(H^{-1})_{ab,bd}
 &=t_{ab}t_{bd}x_{bc}.
\end{aligned}
$$

The final formula represents any adjacent pair: the cosine factor joins their common physical vertex to the unique vertex outside their union. All six diagonal, six ordered opposite and 24 ordered adjacent positions are determined by the displayed formulas and actual vertex relabeling. They remain valid at zero edge lengths without division by those lengths or their hyperbolic sines.

**Proof.** First take all lengths positive. Retain the normalized inverse Gram pair of Lemma 4.1, $A=G^{-1}$, $V=\operatorname{diag}\sqrt{A_{ii}}$, $J=V^{-1}AV^{-1}$. For a length variation $v$ write $w=Hv$ for its angle variation. At complementary matrix position $kl$ for physical edge $j$,

$$
(dJ)_{kl}=\sin(\alpha_j)w_j.
$$

The two diagonal cofactors of $G$ in this position give $A_{kk}=R_j/\Delta$, $A_{ll}=S_j/\Delta$, in either order. Using the actual sine identity of Definition 3.1 gives

$$
(V(dJ)V)_{kl}=
 \frac{\sqrt{R_jS_j}}{\Delta}\,
 \frac{t_j\sqrt{\Delta}}{\sqrt{R_jS_j}}\,w_j
 =\frac{t_jw_j}{\sqrt{\Delta}}.
$$

Hence if $Z$ is the symmetric matrix with zero diagonal and complementary entries $Z_{kl}=t_jw_j$, the matrix denoted $Q$ in Lemma 4.1 is $GZG/\sqrt{\Delta}$. That differential identity gives

$$
dG=\frac1{\sqrt{\Delta}}\left(
 -GZG+\frac{\operatorname{diag}(GZG)G+G\operatorname{diag}(GZG)}2
 \right).
$$

Fix a row physical edge $i=ab$ and consider the coefficient of one symmetric variable $Z_{kl}=Z_{lk}$ in the numerator of the $ab$ entry. It is exactly

$$
L_{ab,kl}=
 -(G_{ak}G_{lb}+G_{al}G_{kb})
 +G_{ab}(G_{ak}G_{al}+G_{bk}G_{bl}).
$$

Since $dG_{ab}=-t_i v_i$, and the ordinary Hessian is invertible, the coefficient of $w_j$ in $v_i$ is $-L_{ab,kl}t_j/(t_i\sqrt{\Delta})$. There are three cases.

- If $kl=cd$ is disjoint from $ab$, its complementary physical edge is $j=i$. The ratio cancels and substitution of the off-diagonal entries $G_{uv}=-x_{uv}$ gives the diagonal formula.
- If $kl=ab$, its complementary physical edge is the opposite $cd$. The unit diagonal gives $L_{ab,ab}=G_{ab}^2-1=t_i^2$, with one factor canceling the $t_i$ denominator.
- If $kl=ac$ shares one endpoint, its complementary physical edge is $j=bd$. The unit diagonal gives $L_{ab,ac}=(G_{ab}^2-1)G_{bc}=t_i^2G_{bc}$. Again one sine factor cancels and $G_{bc}=-x_{bc}$ gives the stated adjacent formula.

This proves the original inverse Hessian formulas for all positive lengths. Their right-hand sides are continuous on the entire closed cube, as $\Delta$ remains positive by Theorem 8.1 and no denominator $t_i$ remains. Lemma 3.2 gives a continuous boundary extension of the length-angle derivative itself. Taking limits of the matrix inverse identity from ordinary positive length vectors gives the identity at every zero-length boundary point as well. Its symmetric positive semidefiniteness, also proved in Lemma 3.2, and invertibility now give positive definiteness throughout the closed cube. This is an alternative direct proof of that part of Theorem 4.2.

## 10. Sharp-order two-sided stiffness

**Theorem 10.1 (Improved uniform stiffness with optimal degeneration orders).** For every $1<B<3$ and $\eta=\min(1,3-B)$, the local length-angle derivative throughout the closed true-length cube satisfies

$$
\frac{\sqrt{\eta}}{44}I\preceq H
 \preceq\frac{9500}{\sqrt{\eta}}I.
$$

For $B=2$ the sharper explicit bounds are

$$
\frac{4}{51}I\preceq H\preceq440I.
$$

The orders $\sqrt{3-B}$ for a uniform lower bound and $(3-B)^{-1/2}$ for a uniform upper bound are optimal as $B$ approaches three. The numerical constants are conservative.

**Proof.** Theorem 9.1 bounds each row of the symmetric matrix $\sqrt{\Delta}H^{-1}$. Its diagonal is at most $2B^2+2B^3\le72$, the absolute value of its opposite entry is at most $B^2-1\le8$, and those of the four adjacent entries are at most $B(B^2-1)\le24$. Thus its operator norm is at most its maximum absolute row sum, bounded by 176. Theorem 8.1 gives $\Delta\ge16\eta$, so

$$
\lambda_{\min}(H)\ge\frac{\sqrt{\Delta}}{176}
 \ge\frac{\sqrt{\eta}}{44}.
$$

For cap two the same row sum is at most $2\cdot4+2\cdot8+3+4\cdot2\cdot3=51$, and $\Delta\ge16$, yielding $4/51$.

For the upper bound retain the actual factorization $H=\operatorname{diag}(d_i)+TKT$ of Lemma 3.2. The numerator and determinant derivative estimates in the proof of Theorem 4.2 give

$$
|d_i|\le378,\qquad
|K_{ij}|\le\frac{72\cdot281}{32\sqrt{\Delta}}
+\frac{28\cdot18}{16}
=\frac{632.25}{\sqrt{\Delta}}+31.5.
$$

Since there are six entries in a row and $\|T\|_{\mathrm{op}}^2\le8$,

$$
\|H\|_{\mathrm{op}}\le1890+\frac{30348}{\sqrt{\Delta}}
\le\frac{9477}{\sqrt{\eta}}<\frac{9500}{\sqrt{\eta}}.
$$

For cap two use $\sqrt{\Delta}\ge4$ in the sharper numerator and cofactor estimates of Theorem 4.2, giving $|K_{ij}|\le(24\cdot84/8+13\cdot8)/16=22.25$. Thus $\|H\|_{\mathrm{op}}\le39+3\cdot6\cdot22.25=439.5<440$.

Finally, at the exact closed analytic ray of Theorem 5.1 choose opposite-pair cosine coordinate $s=B$, with the other four coordinates equal to one. The extreme eigenvalues there are $\sqrt{(3-B)/(B+1)}$ and $\sqrt{(B+1)/(3-B)}$. They realize the asserted asymptotic orders as $B$ tends to three. Continuity allows approximation by ordinary strictly positive lengths on the same cube, so the orders are sharp also for the ordinary part of the cube.

**Corollary 10.2 (Improved actual target conditioning and flow rate).** The actual-incidence, closed-target and cover-independent flow conclusions of Theorem 6.2 and Corollaries 6.3–6.4 hold with the improved constants of Theorem 10.1. In particular the positive and analytic zero-boundary target vectors in the actual cap-two box of the linked mixed-cone-target volume have weighted inverse-angle Lipschitz constant at most $51/4$, and the degree-normalized curvature flow in that invariant box has contraction rate at least $4/51$ in the same degree norm.

**Proof.** Substitute the new explicit local matrix inequalities into the actual occurrence sum $\sum_\sigma R_\sigma^{\mathsf T}H_\sigma R_\sigma$. The elementary weighted segment and flow estimates proved in Section 6 require nothing else about the local constants. The analytic zero-coordinate boundary is not an ordinary positive-length geometry. No ordinary existence for an arbitrary unsupported triangulation is asserted.

## 11. Exact supporting checks and contribution boundary

The owner-independent determinant expansion and cosine identity use the same protected OriginalCosineDeterminantInterface and OriginalCosineAllEdges suppliers as Section 7. The normalized inverse identities use the actual LengthGramBody expression, with the prior length-angle Jacobian literature credited in Section 9. The exact cap determinant minimum, closed-cube inverse cancellation, improved sharp-order two-sided estimates and their quantitative target consequences are the derived content of this addition. Earlier weaker constants remain unchanged in the published volume.

An exact rational author replay verifies all six separate concavity coefficients, all 64 symbolic corner polynomials grouped into the 11 listed types, and 4103 rational coordinate panels by direct matrix multiplication of the two scaled expressions:

$$
 (H\sqrt{\Delta})(H^{-1}\sqrt{\Delta})=\Delta I.
$$

All 147708 entry comparisons pass, including panels with zero coordinates. It also repeats the 147708 symmetry comparisons, 24618 positive exact LDL pivots, 6172 exact zero-row checks, 1536 normalization cancellation comparisons, 17 rational intermediate constant checks and seven exact ray spectra of the earlier proof. An independent nonauthor review derived the determinant polynomials separately and independently verified 36000 inverse-product entries over 1000 rational panels. The finite computation establishes exact supporting algebra; the continuous separate-concavity, inverse and spectral arguments are the proof of the universal result.

The sharp scaling exponent and the conservative numerical constants have different meanings: the former is optimal by the explicit degenerating ray, while the latter are merely stated valid constants. The manuscript does not claim an optimal numerical condition bound for a particular cap below three. It also does not claim new general CFMP ordinary existence or first discovery of the dual Jacobian. No assembled Lean proof of these new full analytic inequalities is asserted by this source addition.

## 追加锚（本行以下为增补区）
# Exact anisotropic ordinary Gram boxes, opposition budgets and a true-length nonconvexity witness

Append following the closed-cube stiffness source (protected source-theories dev blob c5064d2c5617726e4b9b974455dc51c1fe185768). Scope preregistered to parent before exact enumeration: classify all coordinatewise downward six-cosh boxes starting at 1, then transfer the criterion to literal owner incidence, not claim arbitrary ordinary realization.

## 12. Exact anisotropic box classification

Write the six original true cosh edge coordinates in order (12,13,14,34,24,23). Let G have diagonal 1 and off-diagonal minus these coordinates. Denote Δ=−det G. Fix six independently chosen finite ceilings B_e≥1 and consider the closed rectangle 1≤x_e≤B_e. For each of three opposite pairs define its endpoint excesses u_i=B_e−1 and v_i=B_op(e)−1. The following equivalence and exact minimum hold:

* The whole rectangle has Δ>0 if and only if u_i v_i<4 for each i.
* For arbitrary nonnegative ceilings, including invalid boxes, the attained exact minimum is
  min(16, (u_1+2)(v_1+2)(4−u_1v_1), (u_2+2)(v_2+2)(4−u_2v_2), (u_3+2)(v_3+2)(4−u_3v_3)).
* If any product exceeds 4, the rectangle contains a strictly negative determinant reading Δ<0. If all B_e>1, this strict obstruction also occurs at an all-positive-length point of the rectangle by continuity. Equality cases concern the closed rectangle: when products equal 4, a zero determinant corner is attained; this statement alone does not assert a negative all-positive point.

This is a classification of boxes, not a pointwise necessary condition for arbitrary ordinary tetrahedra.

**Proof.** Put x=(1+a,1+b,1+c,1+d,1+e,1+f) with nonnegative excesses. Let p=(ad,be,cf), S=(a+d,b+e,c+f), and T=abf+ace+bcd+def. Direct expansion of the actual four-by-four determinant gives

Δ = 16 + Σ_i[(8−2p_i)S_i−p_i²] + 4Σ_{i<j} S_iS_j + 2Σ_{i<j}(p_iS_j+p_jS_i+p_ip_j) + 2T.

This is the same original six-coordinate determinant expansion as the private radial algebra in protected trureturing D5/S3/Geometry/Hyperideal/GramDomainContraction.lean (blob 556c9e05214b097c2165c6d36eac20d87f5e9d19); here it is regrouped by opposite pairs rather than powers on a single radial direction. The earlier contraction theorem proves a radial lower bound and contractibility; it is not the present anisotropic rectangle classification. Actual gram supplier OriginalCosineDeterminantInterface.lean blob 5313a9497d36d1cd06d045384b201594656a0f55 uses the same slot order.

Choose i with maximal p_i, without restricting any product. For each j≠i, the mixed cubic and quartic terms in the displayed expansion supply 2p_i S_j+2p_i p_j. Absorb the entire other pair contribution into them:
(8−2p_j)S_j−p_j²+2p_i S_j+2p_i p_j
=8S_j+2(p_i−p_j)S_j+p_j²+2(p_i−p_j)p_j≥0.
All remaining mixed terms are nonnegative. Hence Δ≥16+(8−2p_i)S_i−p_i²=(a_i+2)(d_i+2)(4−a_id_i) for the chosen opposite pair. This comparison is valid regardless of the size of the pair products, including in the nonordinary portion of raw-coordinate space.

For each isolated pair, the final polynomial D(u,v)=(u+2)(v+2)(4−uv) is separately concave on u,v≥0: the coefficients of u² and v² are respectively −v(v+2), −u(u+2). Thus on 0≤u≤U,0≤v≤V its minimum is attained at one of four endpoints. Values at (0,0),(U,0),(0,V) are 16,16+8U,16+8V; hence its minimum is min(16,D(U,V)). The previous inequality proves the asserted lower bound. The all-ones point attains16; each isolated opposite pair of upper endpoints (other four coordinates 1) attains its claimed D. Necessity in the strict or negative case follows from the same isolated pair corner. All formulas are real polynomial identities and the endpoint minimization is continuous, not a sample-based argument. □

By Luo–Yang arXiv:1404.5365v2 Proposition 4.4 and the original cofactor identities in the preceding sections, when all six lengths are strictly positive this determinant-positive region gives ordinary nondegenerate hyperideal tetrahedra. Indeed all principal 3×3 minors are ≤−4; Δ>0 gives invertibility and the required Lorentzian Gram signature (a principal 3×3 submatrix has inertia (2,1), since it has negative determinant and positive trace, and interlacing plus negative full determinant gives full (3,1)). The normalized complementary cosine identity RS−N²=(x_e²−1)Δ gives strict dihedral angles in (0,π). At zero length the closed analytic continuation of the previous theorem applies instead; zero edges themselves are not ordinary tetrahedra.

The box theorem includes exactly the previous uniform B<3 condition and recovers the previous uniform exact minimum, but permits arbitrary finite large coordinate ceilings when their opposites are correspondingly small. It does not assert first discovery of the length-angle Jacobian or global CFMP existence.

## 13. Quantitative inverse on all strict anisotropic boxes

Let B=max_e B_e and δ be the positive exact minimum in Section 12. The preceding inverse Hessian formula is local at every ordinary point and its continuation through zero works on the new box as well (the actual radicands R,S≥4 and Δ≥δ). The closed length rectangle is convex because the coordinate transformation is increasing: 0≤ell_e≤arcosh B_e. Its interior is dense if all B_e>1; even a zero ceiling face extends by nearby strict-product ceilings. Thus H is symmetric positive semidefinite by continuity from ordinary points; the explicit inverse identity extends continuously there, making H symmetric positive definite.

Each row of sqrt(Δ) H^{-1} satisfies the absolute row sum bound
C(B)=2B²+2B³+4B(B²−1)+(B²−1)=6B³+3B²−4B−1.
Therefore the smallest H eigenvalue is at least sqrt(δ)/C(B).

For a companion upper bound use the exact H=diag(d)+diag(t)Kdiag(t) formula from Section 3 with t=sinh ell. By the four-by-four row Hadamard bound sqrt(Δ)≤1+3B²≤4B²; each determinant derivative is a signed sum of two three-by-three cofactors, each ≤6B³ by six Leibniz terms, so absolute derivative ≤12B³. The original selected numerator has absolute value ≤2B²+3B³≤5B³, each selected derivative ≤4B² (selected r derivative is yv+zw−2ro; adjacent derivatives are at most B+B², opposite at most B²−1). Since RS≥16,
|d_i|≤(5/4)B^6, |K_ij|≤(15/8)B^6/sqrt(δ)+B^4.
With six coordinates and t_i²≤B² this gives ||H||≤(29/4)B^6+(45/4)B^8/sqrt(δ), and in particular ≤8B^6+12B^8/sqrt(δ). These conservative constants are not claimed optimal.

For a glued finite carrier, apply one local bound per tetrahedron and take minima/maxima; with incidence degree matrix D the pulled-back derivative obeys μD≤DF≤MD. Integrate along the ordinary convex length box to obtain (F(l)−F(m))·(l−m)≥μ||l−m||_D² and ||l−m||_D≤μ^{-1}||F(l)−F(m)||_{D^{-1}}. The same constants transfer to finite covers preserving the local cap recipes. This controls an inverse wherever the box image is reached; it does not establish a proposed cone target lies in that image unless separate inward conditions are proved.

## 14. Literal owner geometry: exact opposition graph constraints

The protected actual 160-tetrahedron carrier uses CFMPMixedSplice.orbitRows, perm, and pairs in D5/S3/Geometry/Hyperideal/CFMPConnectedMixedCapObstruction.lean (blob 131f1d035e49f42c714f49a240193784d2c10c29). In D5/S3/Geometry/Hyperideal/ProjectiveVolume/CFMPSharedLengthImbalance.lean (blob 806ab72106a4a325176625bf3e9087476da23206), ownerFiber reconstructs 960 literal slots: a row (a,b,r) contributes slots 6t+k and 6(80+perm a t)+k for each t in r, where k is the index of (a,b) in [(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]. OppositeSlot is 5−k. The protected actual_owner_color_types and literal_opposition_spanning_edges certify the corresponding owner colors and spanning trees. This order is the complementary face-pair order, not the fixed order of Section 12; taking local opposites is invariant under that relabeling.

The exact reconstruction has 25 owner fibers, 960 distinct covered slots, and exactly six distinct owner indices per tetrahedron (each owner belongs to a unique face pair). Form an undirected graph on owners, with one weighted edge for each distinct unordered opposition: its weight m_ij counts the literal occurrence in one of 160×3 opposite pairs. The 31 edges and weights are:

| Owner pair | Multiplicity | Owner pair | Multiplicity |
|---|---:|---|---:|
|0,20|1|0,21|5|
|1,20|5|1,21|59|
|1,22|10|1,23|6|
|1,24|74|2,15|35|
|2,16|18|2,17|17|
|2,18|44|2,19|16|
|3,15|7|3,16|2|
|3,17|1|4,18|8|
|4,19|2|5,18|8|
|5,19|2|6,11|1|
|6,12|5|7,11|10|
|7,12|50|7,13|10|
|7,14|50|8,11|1|
|8,12|13|9,13|1|
|9,14|5|10,13|1|
|10,14|13|||

The three connected bipartite components have opposite sides {0,1}/{20,…,24}, {2,…,5}/{15,…,19}, {6,…,10}/{11,…,14}, in agreement with the actual supplied spanning trees. Let B_i≥1 be the owner cap and b_i=B_i−1. The global shared-owner downward box is determinant-positive in every cell if and only if the 31 inequalities b_i b_j<4 hold. Sufficiency is Section 12 cellwise. Necessity uses the actual six distinct owners in a cell: select the two offending opposite owner ceilings, set all remaining owners to 1, and the chosen local cell has the isolated-pair value D. When all owner ceilings exceed 1, strict violations yield all-positive nearby failures. When all inequalities hold and all owner lengths are positive, local ordinary tetrahedra have one common true length per owner, so the prescribed paired faces have identical three corresponding lengths and are isometric; the actual face metric transport argument of CFMPPhysicalCarrierTransport.lean (blob 5ebfdae7bc742879c10938c0b4d4f59be1517fa7b) applies. This does not assert an independently new topological quotient assembly or first existence of all-full-turn metrics.

**Sharp number of large owner ceilings.** An independent set in the opposition graph can be given arbitrarily large common ceiling L>3, the other owners any positive excess below min(2,4/(L−1)). Conversely owners with B_i>3 are necessarily independent because their excesses exceed2. The displayed graph admits independent set {6,7,8,9,10,15,16,17,18,19,20,21,22,23,24} of size15. It also has ten disjoint graph edges (0,20),(1,24),(2,17),(3,15),(4,18),(5,19),(6,11),(7,12),(9,13),(10,14), so an independent set has size at most 25−10=15. Thus precisely 15 is the maximum number of simultaneous owner ceilings beyond cosh 3 for these robust downward ordinary boxes, and the largest admissible ceiling itself has no uniform finite bound. This is not a bound on the number of large coordinates in an individual ordinary assignment outside such a box.

**Exact log-cap budget.** When all b_i>0 put z_i=log(b_i/2). The 31 strict constraints are exactly z_i+z_j<0. Sum with multiplicity m_ij; each owner appears in exactly d_i opposite slots, its actual incidence degree, so
Σ_i d_i z_i = Σ_{ij} m_ij(z_i+z_j)<0
and ∏_i b_i^{d_i}<2^{960}. This invariant is independent of how anisotropic the original box is. With nonstrict constraints, equality occurs precisely when all edge sums vanish (all multiplicities positive), equivalently z is constant on one side and its negative on the other side of each of the three connected components. Thus the exact closed budget-maximizing boundary family has three real parameters. It is a boundary of the closed Gram-box test; its equality boxes have zero-determinant corners and are not the strictly ordinary analytic boxes.

## 15. Actual nonconvexity in the true length coordinate space

The new robust box region does not exhaust the ordinary pointwise region (for example the ordinary all-equal large regular assignment lies outside it). Moreover even the actual positive shared-owner ordinary domain is not convex in lengths. Consider opposite owners 0 and 20, which co-occur opposite in one cell by Section14. Put low length ell_0=log(9/8), high length ell_1=log(512/9). Let two global assignments respectively raise only owner0 or only owner20 to ell_1, all other owners fixed at ell_0. Their exact raw cosh values are c=145/144 and h=262225/9216. Since (h−1)(c−1)<1<4, and (c−1)²<4, both downward rectangles satisfy the strict criterion; the assignments themselves are strictly positive and ordinary in every cell.

The midpoint in actual true lengths raises both selected owners to (ell_0+ell_1)/2=log8, whose cosh is s=65/16. In their common opposite cell it gives two opposite cosh coordinates s, four adjacent c. On the symmetric/antisymmetric subspaces of the two vertex pairs the Gram decomposes into eigenvalues s+1, s+1, and the two-by-two matrix with diagonal 1−s and offdiagonal −2c. Thus Δ=(s+1)²(4c²−(s−1)²)<0 because s−1=49/16>290/144=2c. This exact rational witness uses only two varying actual owner lengths and does not rely on the nonlinearity of arcosh to infer length nonconvexity from a raw-cosh midpoint. It is compatible with radial contraction of the local raw domain already proved in GramDomainContraction. The global ordinary angle map may still be injective by convex extension theory; the result only obstructs unrestricted straight-segment ordinary inverse arguments.

## 16. Reproducibility and limits

The companion exact replay reconstructs the four face permutation arrays and orbit row list of blob131f1d0… using the actual ownerFiber rule, checks all 960 slots and 480 oppositions, verifies the 31 weighted constraints, exact degree counts, the size-ten matching and size-fifteen independent set. It enumerates 117649 six-edge excess panels on the rational grid {0,1/4,1/2,1,2,4,8} and compares the grouped determinant polynomial to the direct signed 24-term Leibniz expansion (all integers scaled by denominator to the fourth power). For every such six-ceiling profile, it compares the minimum over all 64 corners; all 117649 profiles match the exact four-candidate minimum formula, including the 59319 profiles satisfying nonstrict opposite constraints and the 58330 violating profiles with negative obstruction corners. The actual true-length midpoint witness is checked directly and symbolically by its block determinant. This finite replay corroborates supporting exact algebra, while the preceding continuous proof, not the grid, establishes the arbitrary-real theorem.

No unrestricted CFMP claim, novel first full-turn existence claim, or fully native assembled Lean analytic theorem is made here. The numerical angle bounds in Section13 are conservative and not sharp. The primary geometric literature and prior repository theorem attribution from Sections1–11 remain applicable.

## 追加锚（本行以下为增补区）


## 17. Exact anisotropic angle corner maximum and enlarged ordinary target box

Source-first: protected source-theories dev CFMP_CLOSED_CUBE_STIFFNESS_AND_TARGET_INVERSE.md Sections 12–14 (source #1393), and CFMP_MIXED_CONE_TARGETS_AND_LINK_TRANSPORT.md Definition14.1–Lemma14.2 (previous certified 6.512 rad owner uniform floor in cap-two box). Protected CFMPConnectedMixedCapObstruction.lean blob 131f1d035e49f42c714f49a240193784d2c10c29 supplies p, perm, orbitRows. OriginalCosineDeterminantInterface.lean blob 5313a9497d36d1cd06d045384b201594656a0f55 supplies frame. Search open CFMP issues found #47670 anisotropic determinant only, #47632 earlier cap-two evidence. New result extends cap-two comparison to arbitrary strict anisotropic boxes. Not an external priority claim; not unrestricted CFMP.

**Theorem 17.1 (Exact anisotropic angle extremum).** In arbitrary closed downward raw-cosh rectangle [1,B_e] with strict opposite excess products (B_e−1)(B_op−1)<4, fix selected r>1. The least extended selected angle occurs among the sixteen corners of the four adjacent coordinates and opposite coordinate o=1. All other hypotheses are those of the preceding source's analytic anisotropic rectangle. If r=1 the angle is identically zero.

Proof: use original cosine N/sqrt(RS), N=yz+vw+r(yv+zw)−(r²−1)o, R=2ryw+r²+y²+w²−1, S=2rzv+r²+z²+v²−1. Original radicands R,S positive. Opposite decreases cosine linearly with negative slope, so o=1 maximizes. With all but y fixed, omit constant positive sqrt S. Write f(y)=(Ay+B)/sqrt(y²+2rw y+C), A=z+rv, B=vw+rzw−(r²−1)o, C=r²+w²−1. Differentiate:
f'(y)=[(Arw−B)y+AC−Brw]/(y²+2rw y+C)^(3/2)
and Arw−B=(r²−1)(wv+o)>0. Thus numerator is strictly increasing; if it vanishes it changes from negative to positive. There is no interior maximum; endpoint maximum follows by monotonicity on either side of its only possible zero. Same for each adjacent coordinate by permuting vertices of physical tetrahedron preserving the selected edge as a set, under which these four adjacent coordinates form one orbit and the cosine formula is covariant. Successively replace adjacent coordinates by endpoints without decreasing selected cosine. The finite 16 set lies in the given box, hence exact maximum attained. arccos decreasing gives exact minimum. Does not require global adjacent monotonicity (indeed generally false outside cap-two).

**Corollary 17.2 (Enlarged actual ordinary target box).** For literal complete 160-cell carrier, choose owner ceilings B_i=b_i/10^6 with
b = [2932084,1001656,1002421,1394505,1448979,1393805,3344779,1002717,1198686,2835352,1194444,1417278,1008434,1330777,1008056,1024302,1108584,1127182,1010740,1097702,3062879,1009562,1430666,2884000,1007115].
All 480 local opposite pairs have excess product at most 3985655509836/10^12 <4, so all cells are strictly in closed analytic domain by Sections 12–13. On each selected upper face, set opposite to 1 and use the exact 16 corner test. For each selected occurrence, with integer coordinates r',y',z',o'=D,v',w', let N',R',S' be D³ times original polynomials. Put H=10^5, Q=14! H^14 and P(h)=sum_{k=0}^7 (-1)^k (14!/(2k)!) h^(2k) H^(14−2k). For 0≤h≤314159, cos(h/H)≥P(h)/Q by alternating Taylor remainder (tail terms after degree14 decrease since x<π<22/7). h/H<π (e.g. π>3.14159), so arccos strict monotonic. The candidate floor h is valid iff on each of sixteen corners N'/sqrt(R'S')<P(h)/Q. Signed rational comparison: if P>0 then N≤0 or N²Q²<R'S'P²; if P=0 then N<0; if P<0 then N<0 and N²Q²>R'S'P². No algebraic sign loss. To compute lower bound find integer h by bisection keeping a known tested feasible lower endpoint and re-check final h. Monotonicity of the polynomial need not be assumed, only floor's exact acceptance, and its bound remains valid. All final floors positive. The exact sums of h over owner incidences are
[824997,824819,824906,824998,824998,824996,824997,824932,824996,824995,824992,824995,824972,824996,824988,824986,824990,824990,824977,824997,824997,824966,824995,824996,824959].
Hence every upper face has F_i>824819/100000=8.24819 radians, including >5π/2 via π<22/7. All lower faces have F_i=0. Strict anisotropic determinant minimum and local analytic inverse Hessian from previous Section 13 supply positivity and degree-normalized coercivity on the convex true-length rectangle. Compact minimization of co-volume minus targets proves every 0<τ_i≤8.24819 has one positive ordinary realization in interior; uniqueness of ordinary realization (global convex extended co-volume and its strictly positive Hessian in neighborhood of ordinary critical point), local inverse weighted Lipschitz and box-invariant normalized Ricci flow as previous Sections 6/13. Face metric transport via actual shared owner lengths. This is stronger than 6.512 rad previously and enlarges the target box past 5π/2. It is not new full-turn existence already known, nor general CFMP/cross-carrier result.


All final floors h range from 241 to 164084, so the final tested rational arguments are less than 2 radians. The exact author JS and Python replays both passed all 960 slots, 318 distinct frames, 5,088 corners and 63,633 signed comparisons. Independent mathematical review and independent BigInt replay from the live actual p/orbitRows passed the same full certificate, including all 25 owner sums and maximal excess product. These are written mathematical proof and exact rational evidence; native analytic theorem not claimed.

## 追加锚（本行以下为增补区）

# CFMP ordinary owner-coordinate calibration theorem (Dec28)
## Library-first
Actual dev `D5/S3/Geometry/Hyperideal/OriginalCosineDeterminantInterface.lean` (blob5313a9497d36d1cd06d045384b201594656a0f55) gives original Gram and D1,D2,N and determinant discriminant. `CFMPAnisotropicAngleCorners.lean` merged #47707 proves maximum over adjacent corners but does not characterize full variable-selected-edge ordinary fiber. `GramDomainContraction.lean` proves radial contraction and `CFMPAnisotropicGramBox` proves exact downward box; neither is this owner-coordinate inverse result. Organization issue search CFMP + cosine monotonic returned nothing; coordinate-interval grep in existing Hyperideal returned only unrelated CapTraceHull. No world priority claim; positive diagonal of co-volume Hessian connects to standard hyperideal geometry.
## Statement
Fix five cosh lengths a,b,o,c,d>1, use actual gram(r,a,b,o,c,d), N,D1,D2 (actual selected-edge raw cosine f=N/sqrt(D1*D2)). Put k=o²−1, M=ad+bc+o(ac+bd), D=D1(o,a,b)D2(o,d,c). Then r>1 is ordinary exactly when max(1,(M−sqrt D)/k)<r<(M+sqrt D)/k. This interval is nonempty; f strictly decreases from +1 to −1 on it, and arccos f strictly increases continuously bijectively to (0,π). All five fixed lengths >1; no uncontrolled limiting lengths, and statement is about actual ordinary single selected edge. For any finite nonempty star of incident tetrahedra with exactly one occurrence of this owner per tetrahedron and otherwise frozen ordinary lengths, intersection equals open interval from max lower endpoint to min upper endpoint; nonemptiness equivalent to pairwise overlap (finite interval Helly). On common interval total angle sum strictly increases continuously, so target angle sum is attained uniquely iff strictly between sums of continuous endpoint limits; curvature 2π−sum strictly decreases. This gives exact coordinate calibration/obstruction; not joint convergence nor general CFMP.
## Proof
Direct determinant expansion gives k det G=(kr−M)^2−D. Each D factor positive by actual formulas. Original cosine identity makes det<0 equivalent to |f|<1 for r>1. At r=1 f=1 and as r→∞ f→−o<−1; continuous f has at least one zero, hence ordinary interval nonempty. The ordinary interval endpoints necessarily have f=±1, left +1 by continuity and no earlier ordinary values, right −1 analogous with limit −o.
For monotonicity write t=r−1, u=(a+d)^2,v=(b+c)^2,x=2(1+ad),y=2(1+bc), n0=(a+d)(b+c), n1=ac+bd−2o. N=n0+n1t−ot²; Q=D1D2=(u+xt+t²)(v+yt+t²), qi coefficients q0=uv,q1=uy+vx,q2=u+v+xy,q3=x+y,q4=1. Derivative f' has sign −P where P=NQ'−2N'Q. Expansion P0=n0q1−2n1q0; P1=2n0q2−n1q1+4o q0; P2=3(n0q3+o q1)>0; P3=4n0+(ac+bd)q3+2o(q2−q3)>0 since x,y≥4 and u,v≥4; P4=2(ac+bd)+2o(ad+bc)>0.
If P0<0, P(t) strictly convex on t≥0 (P2,P3,P4>0), tends to +∞, hence has a unique positive zero; negative before, positive after. f increases from 1 until this unique critical point, hence that initial interval cannot be ordinary; f decreases strictly thereafter.
If P0≥0 show P1≥0: A=a/(a+d), C=c/(b+c), X=A+C−1, p=(1+ad)/u, q=(1+bc)/v, S=1/u+1/v+2o/n0. Algebra n1/n0−(p+q)=X²−S, and P0=2 n0uv(S−X²), P1/(2n0uv)=S−(p−q)^2+(S−X²)(p+q). Indeed p=A(1−A)+1/u and q=C(1−C)+1/v; 0≤p,q≤1/2 because a²+d²,b²+c²≥2. |A−C|≤1−|X|, p−q=−(A−C)X+(1/u−1/v). Thus |p−q|≤|X|(1−|X|)+S. As X²≤S, if S≤1/4 function z(1−z) increases on [0,1/2], and |p−q|≤sqrt(S)(1−sqrt(S))+S=sqrt(S). If S≥1/4 use |p−q|≤1/2≤sqrt(S). Then P1≥0 as desired; positive higher coefficients give P(t)>0 for all t>0. In both cases f strictly decreases on the ordinary interval. 
Finite star intersection and intermediate value theorem prove exact calibration.
## Exact replay result
40,000 deterministic rational panels, seed3971, each of six parameters drawn as 1+randrange(1,175)/randrange(1,20). Integer/Fraction arithmetic checked Q expansion, P expansion, Schur and original determinant discriminant, normalization identities, positive high P terms, P0≥0⇒P1≥0 for 18,217 panels; 21,783 P0<0; 22,388 ordinary panels all P>0. No numerical floating comparisons. 
## Native status
Portable source at /agent_notes/dec28c-exact-CFMPOrdinaryOwnerSlice.lean covers determinant square, exact interval, coordinate fiber convexity, derivative polynomial, positive-coefficient criterion. Not compiled by this child: attached execution filesystem read-only. Full monotonicity/IVT/finite-star assembly is written proof; no false native claim.
## 追加锚（本行以下为增补区）

## 20. Exact mixed-coordinate calibration and repeated-opposite flat exclusion
## Library-first and literature check
Protected dev at `f3cb248c5cc4aefa41fdbecd1a3e9f123e7e8b6b` as observed in isolated native checkout. Actual owner incidence `D5/S3/Geometry/Hyperideal/ActualCornerTransport.lean` blob 14d2b01d4f8737e8598b801f53dfcc444a1c25a8, definitions P, M, Q; endpoint order 12,13,14,34,24,23 and opposite slots (0,3),(1,4),(2,5). Existing `D5/S3/Geometry/Hyperideal/ProjectiveVolume/CFMPGlobalAngleSupport.lean` blob a65b4d053b83a0d98374d097b78c98c5fc5c9e5d (#47455) supplies local_support_exact, actual_owner_support_exact, actual_degree_seven_angle_box. Prior #47730 exact one-coordinate ordinary fiber; this extends simultaneous selected-coordinate inverse and genuine nonflat existence on a structural class including valence six, and a weaker activated-pair condition. Search of org PR titles/text CFMP partial covolume, frozen angle, flat packet projection, ordinary fiber and arXiv 2612.24869 did not find equivalent mixed-coordinate or saturated opposite-owner proof; not claiming world-first.
**Important external advance:** Feng–Lin–Wu, *The sharp valence bound for geometric ideal triangulations*, arXiv:2612.24869v1, submitted Dec15 2026, https://arxiv.org/abs/2612.24869 and https://arxiv.org/pdf/2612.24869, Theorem 1.1 explicitly claims arbitrary finite ideal triangulations of compact connected 3-manifolds with nonempty boundary and min valence≥7 are nondegenerate geometric, unique lengths including nonorientable case. Corollary1.2 claims min6 cannot suffice even orientable connected boundary and strict angle structure (175-tet counterexample valences6,20,83). Author repo https://github.com/Xiyou-Wu/SharpValence README claims 27 numbered results, Showcase_WithProofs.lean prints axiom dependencies; Lean4.28.0 and recorded kernel build. Not independently replayed; do not count as our contribution. This supersedes prior literature bounds 9/10 if validated; our alternate theorem below is an incidence-level criterion with strict angle structure, potentially even valence6 or lower. Existing Uemura local bichromatic criterion min7 is arXiv:2609.34108; not our same opposite-pair criterion.
Analytic inputs Luo–Yang *Volume and rigidity of hyperbolic polyhedral 3-manifolds* (https://archive.ymsc.tsinghua.edu.cn/pacm_download/472/11359-Feng_Luo_53.pdf), Proposition4.1 (strict angle polytope), the explicit co-volume Hessian statement immediately after (4.2) and Corollary4.12 (ordinary positive Hessian and extended convex C¹ co-volume), Lemma4.6/Corollary4.9 (for positive lengths nonordinary generalized tetra has exactly two opposite π and others zero; ordinary has all angles strict), Proposition6.13 (strict global allocation gives positive generalized metric), Theorem1.2(b) (rigidity). These are established external inputs; analytic assembly not native Lean claim.
## A. Exact simultaneous partial ordinary angle inverse
For a single cell with six positive length coordinates, select nonempty subset S; fix every complementary length to arbitrary positive numbers y. The ordinary fiber in x=(l_e)_{e∈S} maps real-analytically and bijectively, with real-analytic inverse, onto the open polytope of selected angles α_e>0 and at each vertex ∑_{e∈S incident v} α_e<π. In particular a pair of selected adjacent edges has exactly the open triangle (α,β)>0, α+β<π; two opposite selected edges give the full square (0,π)^2, regardless of frozen unequal complementary lengths. The entire selected-coordinate fiber is contractible (diffeomorphic to convex open polytope), not necessarily convex in length coordinates.
Proof: closed angle body B, physical units, as in Prop4.1. Its projection to S is exactly weak selected inequalities by filling unselected angles zero, and its interior exactly strict inequalities (nonempty). For k in that interior, F_y(x)=extended cov(x,y), define f=F_y−k·x. For any a∈B, F_y(x)≥a·(x,y)+2vol(a), by tangent inequality of globally convex extension at the ordinary length corresponding to each strict a and continuity to B. Since y>0,a≥0,vol≥0, F_y(x)≥h_{proj_S B}(x). Let Euclidean r>0 with k+r unit ball included in projection. Then f(x)≥r||x|| and it has minimizer x*. ∂_i F=generalized angle, zero if x_i≤0, but k_i>0, hence x_i>0. Its selected angles equal k, each strictly between0,π. Every positive nonordinary cell is flat 0/π on every slot; since S nonempty, all six lengths ordinary. Convex F and ordinary positive definite Hessian restricted to S imply unique critical point: if two minima, f constant on connecting segment, contradict strict local Hessian at ordinary one. Ordinary partial angle map derivative positive definite, analytic local inverse; global uniqueness+existence implies global real-analytic diffeomorphism. Explicit norm bound ||x*||≤F_y(0)/r. Other direction strict inequalities from honest tetra. This is genuine nonflat inverse for full finite-coordinate subset; not merely combinatorial feasibility.
## B. Frozen-owner global partial calibration and flat-lock certificate
Finite actual owner map P from T×Fin6 to E. Choose S⊂E nonempty (actual owner quotient surjective), freeze complementary positive y. Let K_S be projection of aggregate local B^T under exact occurrence sum M. For any k in interior K_S, same co-volume minimization proof F_y(x)=∑cell cov(P_l(x,y)), f≥r||x||, gives finite positive selected lengths with exact selected angle sums. Positive because each selected owner's derivative sum is identically0 when that owner length nonpositive; k_e>0 follows interior and K_S≥0. All coordinates positive, so each cell either ordinary or flat opposite π packet. Interior is nonempty since images of small equal positive independent slot perturbations span selected owner coordinates (owner surjectivity). Need not be ordinary when multiple cells share owner. Cell t with any of 3 candidate flat packets p (π at pair, zero elsewhere) forces k−proj_S M_t(p)∈K_{S,-t}, Minkowski sum of other cell projections. If for every candidate (t,p) membership fails, all cells ordinary. Moreover exact exclusion oracle via signed w on selected owner space: strict inequality w·(k−proj M_t(p)) > ∑_{u≠t} localSupport(w∘P_u), with w=0 off S. Existing local support 14 packets gives exact residual support, so for each fixed candidate this is necessary and sufficient for **angle allocation infeasibility with that fixed flat packet**, not sufficient/necessary for actual generalized flat realization; one may use a finite rational certificate via separating hyperplane for rational k/π. When every flat packet excluded, all cells genuine, strict Hessian sum on selected coordinates (every selected owner occurs), unique minimizer, analytic map and inverse on open flat-excluded target regions. Even no flat oracle needed when one cell and S nonempty: selected strictly between0,π excludes all flat packets.
## C. Opposite-owner repeated flat exclusion, no minimum valence if strict allocation
Theorem: any finite owner incidence with valid hyperideal geometric interpretation and strict normalized angle allocation satisfying M b(e)=2, with **each of the 3 opposite pairs in every cell sharing a global owner**, admits a genuine ordinary zero-curvature metric, uniquely on actual face paired triangulation. In fact only the opposite pair activated by any flat cell need be repeated; no valence condition beyond strict allocation. The structural version covers valence six when strict allocation exists; the weaker activated-pair condition may apply at lower valence (strict allocation guaranteed for min≥7 by #47455); not full general CFMP and no global novelty claim.
Proof using Luo–Yang Prop6.13: strict allocation gives positive generalized l and a normalized dihedral vector a (divide by π). Let F be its flat cell set; each t∈F chooses one opposite pair carrying 1, others0. By hypothesis these two slots have same owner e(t); owner sum2 plus nonnegative angles forces all other occurrences of e(t) to angle0. Every ordinary cell has all positive angles, so every occurrence of any e(t) lies within F. Distinct flat cells activate distinct owners (otherwise two flat cells give sum≥4), hence A={e(t):t∈F} has |A|=|F|. Take supplied strict allocation b with owner sum2 and each cell vertex budget<1. Since the four local vertex sums count every edge twice, each cell total strictly<2. All occurrences of A lie in F, so 2|A|=∑_{o:P(o)∈A} b_o≤∑_{t∈F}∑_j b_(t,j)<2|F| if F nonempty. Contradiction. Thus ordinary. Rigidity and local co-volume Hessian given by Luo–Yang. This direct proof does not need new sharp-valence geometricization literature.
## D. General split-flat leakage inequality
For arbitrary flat pair owners, define unit count per owner p_e=#{unit slots in flat cells}=0,1,2, since total normalized2. Let t=#owners with p_e=2, s=#with p_e=1, f=#flat cells. Then 2f=2t+s. Every saturated owner p_e=2 has entire star inside F; every unsaturated owner counted by at least its one unit slot inside F. Disjoint occurrence count ∑_{sat}deg(e)+s≤6f. If all degree≥d>6, dt+s≤6f and hence (d−6)f≤(d/2−1)s. Each unsaturated owner has one unit slot necessarily belonging to a split-owner flat cell (same-owner pair immediately saturates), so s≤2g where g=#flat cells whose active opposite pair has distinct owners. Thus (d−6)f≤(d−2)g. At d=7, f≤5g, d=8 ⇒ f≤3g; exact quantitative necessary condition for degeneration. If g=0, no flat; stronger C already applies with strict allocation regardless of d. For a specified pairing one can precompute potential split-capable cells and obtain unconditional f≤5 times their count when d≥7.
## Evidence scope
Written analytic A/B use established external convex extension and tangent inequality; C is direct finite combinatorial argument plus established generalized realization and rigidity. Native attempt formalizes finite saturation exclusion with arbitrary owner function exactly, then wrapper uses P, M, Q. No claim native geometric gluing/analytic theorem. Exact controls and Lean status appended separately.

## Explicit actual three-tetrahedron min-six witness
Use vertices 0,1,2,3 and local edge order 01,02,03,23,13,12. Pair these six faces (t,f;s,g;p), p full source vertex permutation:
(2,2;1,1;[2,3,1,0]); (2,3;0,3;[0,1,2,3]); (1,2;0,0;[3,2,0,1]); (0,2;1,3;[1,0,3,2]); (0,1;2,0;[1,0,2,3]); (1,0;2,1;[1,0,2,3]). Every face is used exactly once, p(f)=g. Signed edge DSU exact (orientation consistency along each edge cycle) no reversed edge; edge degree multiset [6,12] and all tetra local owner order B,A,A,B,A,A. Link triangle DSU exact one vertex link with 12 triangles,18 edges,4 vertex-link vertices, Euler −2. No reversed edge ensures each link vertex has circular link; all triangle edges glued, so genuine compact boundary surface. Nonorientability follows face signs: 2↔1 odd requires same tetra orientation, 2↔0 identity requires opposite, 1↔0 odd requires same, contradiction. Strict allocation b=(1/3,1/6,1/6,1/3,1/6,1/6) repeated all cells. Owner sums exact2 and all four vertex budgets2/3. Thus theorem C constructs genuine ordinary metric in actual min-six triangulation beyond general min7 threshold. No claim this particular triangulation is new in literature.
Structural caveat: if every local opposite pair shares a global owner and dual graph connected, the multiset of 3 owner labels is invariant across all faces (each face has exactly one occurrence from each opposite pair); hence every global owner degree equals 2N times its multiplicity among 3 labels, where N cells. A strict allocation forces E<N because total owner mass 2E and total cell mass<2N. Thus this full structural class cannot have min valence below6 in connected components; valence6 case only N=3,E=2. The theorem itself assumes only **activated flat pair owner equality**, and the proof works for any incidence and potentially lower valence under this weaker condition. No mistaken claim structural class has examples below6.
## Exact replay and native status
Deterministic seed394773, 60,000 finite incidence candidate panels, 30,112 capacity-size feasible candidates, of which 23,653 have compatible residual capacity, 16,302 have exact strict ordinary cells in the generalized allocation; all satisfy 2f=2t+s, occupied slot inequality and s≤2g. 1,881 cases degree≥7 satisfy f≤5g and 1,522 degree≥8 satisfy f≤3g. 4,850 repeated-only flat valid cases, none has strict equal-share allocation; 2,595 split cases overall do have strict equal-share despite flat candidate. Exact rational comparisons via BigInt cross products, no floating-point. Code the separate candidate. Actual 3-tet face-pairing independently DSU replay therein. Native generic candidate: actual Lean4.35 (mathlib cache read-only stdin) paired_flat_impossible and split_flat_leakage both EXIT0 standard 3 axioms [propext, Classical.choice, Quot.sound]; unused hypotheses removed in final portable version. Attached candidate the separate candidate imports literal support and actual face-pairing, adds actual_paired_flat_impossible wrapper using packets7/8/9 and Q<1, the attached wrapper is separate from the checked generic theorem; its kernel-status must be verified independently. No analytic assembly native claim.
External paper author Scope.md https://github.com/Xiyou-Wu/SharpValence/blob/main/docs/Scope.md explicitly describes no-reversal manifold interface, marked truncated blocks, local metric charts and angles; Showcase_WithProofs.lean imports proof and theorem main uses CFMPA.main and measured_iff. This supports their stated formalization coverage (not independently replayed). It is external prior art, not our work; our native finite theorem and partial calibration are separate.

Independent second reader checked the Luo–Yang primary inputs, mixed-coordinate proof, owner saturation and leakage inequality, and independently reconstructed the actual three-tetrahedron edge cycles and vertex-link topology (one closed link with Euler characteristic −2, no reversed edge); PASS. Direct external paper verification confirms the stated new general min-seven claim, not attributed to this work.

## 追加锚（本行以下为增补区）

## 21. CFMP follow-up: mixed two-color flat split obstruction and sharp singleton 17 barrier
Independent from sealed Dec28d #1409 source. Native supplier actual `D5/S3/Geometry/Hyperideal/OriginalCosineDeterminantInterface.lean` blob5313a9497d36d1cd06d045384b201594656a0f55 and `CFMPAnisotropicAngleCorners.lean` (actual rawCos). The literal selected edge cosh r, opposite o, four adjacent a,b,c,d use N=ab+cd+r(ac+bd)−(r²−1)o, D1=r²+a²+d²+2rad−1, D2=r²+b²+c²+2rbc−1. Positive lengths have r,a,b,o,c,d>1, positive denominator sqrt(D1D2).
## Exact split exclusion criterion
If ac+bd≥ro, then N=ab+cd+r(ac+bd−ro)+o>0. Thus raw cosine>0, extended angle cannot be π. For each opposite pair with distinct global owners, if the other four slots use only its two labels and both labels are represented, the inequality automatically holds: if ac or bd is the cross product ro, the other is positive; otherwise both pairs are homogeneous and since both labels occur, ac+bd=r²+o²≥2ro. This does not require lengths ordered or close.
**Global ordinary theorem:** for any finite legitimate hyperideal face pairing with strict positive angle structure (sum2π per owner, vertex cap π strict), assume each tetra is monochromatic (one owner label) or bichromatic with both owner multiplicities at least2 (2+4 or 3+3). Then every positive generalized full-turn metric is ordinary. Indeed any nonordinary cell has flat angles π at one opposite pair, rest zero. In a monochromatic cell pair shares an owner. If bichromatic split pair has distinct owners, both colors occur among remaining four by multiplicity condition, so exact split cosine sign excludes that pair. Thus any activated flat pair must share an owner. The exact closed saturated star argument of #1409 proves no flat cells, then Luo–Yang generalized existence+rigidity gives a unique ordinary zero-curvature metric. This is not the weaker structural assumption that all opposite pairs have same owner: actual mixed 2+4 adjacent patterns and 3+3 allowed. No min degree assumed beyond strict angle structure; no unrestricted global CFMP claim. In particular a 3+3 cell with all three opposite pairs split is automatically ordinary for **any** positive shared lengths; since each possible flat packet would be split, no nonflat failure. This clause is about literal two-label charts.
Generalize to any number of owner labels: for every opposite candidate with distinct owners, it is sufficient that one of its two adjacent cross products (ac or bd) is exactly ro, or both cross products are r²,o². Those are explicit combinatorial equality witnesses independent of other owner lengths. More generally any certified inequality ac+bd≥ro suffices. Combine with previous exact residual flat-lock support oracle to exclude remaining split candidates.
## Sharp singleton obstruction (1+5 chart)
A two-label cell with one singleton cosh y, other five equal x>1 has only one possible flat active pair, the singleton and its opposite majority edge. Each other candidate opposite pair has both selected r=o=x and three of the four adjacent x; one cross term is x², so N>0, excludes them. For the only split candidate, read selected majority r=x, opposite y, all adjacent x. Factor N=(x+1)(2x²−(x−1)y), D1=D2=(x+1)(x−1+2x²). Therefore raw majority cosine is (2x²−(x−1)y)/(x−1+2x²), and it is ≤−1 exactly when y≥(4x²+x−1)/(x−1)=4x+5+4/(x−1). Since 4(x−1)+4/(x−1)≥8, threshold≥17, sharp at x=2,y=17. By positive generalized tetra flat alphabet (Luo–Yang Lemma4.6), this is the exact entire 1+5 chart flatness condition. Thus all bichromatic cells, including singleton labels, have no split flat unless a singleton cosh≥17. If every singleton owner independently certified <17, ordinary realization follows from strict angle structure and saturation proof. No claim bound <17 on arbitrary global metrics.
## Literal non-opposite mixed valence-six witness
3 tetra, local edges as before 01,02,03,23,13,12. Pairings (t,f;s,g;p): (0,0;1,0;[0,3,1,2]), (2,1;1,1;[3,1,2,0]), (0,1;2,2;[0,2,1,3]), (0,2;2,0;[3,2,0,1]), (1,2;2,3;[0,1,3,2]), (0,3;1,3;[0,1,2,3]). Exact quotient yields local owner array [A,A,B,B,B,B] on t0/t1 and [A,B,B,A,B,B] on t2; A degree6, B degree12. Every face paired once, no reversed edges (signed edge DSU), vertex link 12 triangles18 edges4 vertices χ−2, connected nonorientable dual. The strict normalized allocation is 1/3 on A, 1/6 on B, max vertex sum5/6. Opposite condition fails in first two cells, so original #1409 same-opposite hypothesis does not directly apply. The new criterion rules out every split flat and yields unique genuine metric. No literature novelty claim for example.
## Literature boundary
Feng–Lin–Wu arXiv:2612.24869v1 claims general min≥7, not min6, and prior Uemura arXiv:2609.34108 local bichromatic min7 includes singleton patterns under a priori box. This follow-up uses exact Gram sign and strict angle structure rather than a priori valence bound or fixed cube; covers a real min6 subcase and any strict-allocation triangulation with these local cross witnesses. The singleton sharp local threshold 17 is a precise algebraic boundary, not asserted prior-art-free. Analytic global assembly remains written; native cross sign uses literal original cosine supplier only. Separate result from #1409; no changes to sealed source.

Native exact module the separate evidence artifact imports actual CFMPAnisotropicAngleCorners (which imports original determinant) and compiled actual Lean4.35 stdin against actual cached oleans EXIT0; all 8 endpoints printed standard3 [propext, Classical.choice, Quot.sound]. Exact BigInt replay the separate evidence artifact 70,000 mixed-label panels over all 14 nonconstant binary patterns, 5,000 singleton threshold comparisons raw cosine squared sign vs exact rational inequality, 523 flat, 20,000 non-split other-candidate positives, boundary x2/y17 exact. Actual mixed 3-tet DSU and vertex-link/strict budget 5/6, no orientations, all PASS. No floating arithmetic in comparisons. Global mixed ordinary theorem written using prior #1409 saturation; native only local eight exact geometry/algebra endpoints.
Independent review re-derived all local Gram signs and the sharp threshold on the actual pinned suppliers, 3,150 mixed rational panels and 8,490 threshold probes, 900 non-split positives and six exact boundary cases PASS. Independent reconstruction of the actual three-tetrahedron witness verifies valid compact nonorientable manifold with valences 6,12 and strict vertex budgets. Uemura arXiv:2609.34108v2 prior local bichromatic and distinct min-six box tests are not claimed novel; this argument uses strict structure and flat exclusion.

## 追加锚（本行以下为增补区）

## 22. Exact simultaneous flat-packet realization by opposite-pair log inequalities

### Library-first and scope

Observed protected origin/dev 8d50721bbbbf96ed0c59902787d34d9a533bb45f (14:20 SGT), where #47755 and #47757 are merged. Actual supplier `D5/S3/Geometry/Hyperideal/OriginalCosineDeterminantInterface.lean` blob 5313a9497d36d1cd06d045384b201594656a0f55, `CFMPAnisotropicAngleCorners.lean` blob e784fe5be47b009b2f34742887465202336516f3, prior `ProjectiveVolume/CFMPFlatSplitCrossWitness.lean` blob b2d3598f6989d7fee6f300f310b91d403848a1f0 and `ProjectiveVolume/CFMPFlatPacketSaturation.lean` blob d4538843c36eb5ca1df7973213f1fc0db35f420d. Actual owner map is `ActualCornerTransport.P`, and local opposite slots are (0,3),(1,4),(2,5). Organization source-theory default indexed commit 2822c680a26074c69215570c90602c2f43fbc5ec contains earlier CFMP_CLOSED_CUBE_STIFFNESS_AND_TARGET_INVERSE and CFMP_MIXED_CONE_TARGETS_AND_LINK_TRANSPORT (scalar owner calibration, mixed co-volume boxes and curvature); search for co-volume/flat log in the organization and local library did not identify the present general exact prescribed-packet criterion. Recent Feng–Lin–Wu arXiv:2612.24869 settles general min-valence seven (not our result). The exact native dichotomy supplier is `D5/S3/Geometry/Hyperideal/PositiveFlatClassification.lean` blob 7440640cc8c7dd5dbc3d07fb03e4ed7389dcef2e: `positive_classification` proves `Sector x k ↔ rawCos x (k.natAdd 3) ≤ -1 ↔` exact opposite pi pair. `FourCycleCurvature.frame` sends selected slot to first and opposite to fourth, preserving the three opposite pairs; its `FourCycleEnvelopes.cosine` uses the same numerator and two positive split square roots (their product equals sqrt(D1*D2)). The present result is independent of the minimum degree and classifies possible simultaneous flat packets on a SPECIFIED subset of actual cells. Other cells are unrestricted; it does not prescribe them to be ordinary, nor prescribe global cone angles, nor prove unrestricted CFMP/min-six realization. No world first claim.

### Exact theorem

Let a finite tetrahedral incidence have any quotient owner set E and actual occurrence owner map P. Let F be any specified subset of cells; in each t in F choose one of its three opposite slot pairs. Renumber its selected pair r,o, and the other opposite pairs a,c and b,d, using the actual original-cosine convention. Define two integer row vectors B_t,1 = e_r+e_o−e_a−e_c and B_t,2=e_r+e_o−e_b−e_d, where owner multiplicities are preserved. Then the following are equivalent:

1. There exist positive shared owner lengths such that every specified cell is a flat positive-length extended hyperideal tetrahedron, with its chosen pair having angle pi (remaining four zero).
2. The strict homogeneous real system B X>0 is feasible.
3. There does not exist a nonzero nonnegative vector lambda on the two rows per specified cell with B^T lambda=0. Equivalently one may use B^T lambda<=0; each row sums zero. It suffices to search for nonnegative rational certificates, then clear denominators to integers.
4. There exist integer exponents n_e >=1 such that choosing actual shared owner cosh lengths 10^n_e simultaneously realizes all requested flat packets strictly (raw cosine of the selected edge < −1). More explicitly, starting from any feasible integer strict row solution, let D=max X−min X and set n_e=X_e−min X+2D+1; then n_e lies in [2D+1,3D+1]. For empty F all are vacuous (take uniform 10).

Proof. Actual numerator N=ab+cd+r ac+r bd−(r²−1)o, factors D1=r²+a²+d²+2rad−1 and D2=r²+b²+c²+2rbc−1, strictly positive for six cosh lengths >1. A selected pi-angle means raw N/sqrt(D1D2)<=−1, hence N<0 and ro>ac+bd, since N=ab+cd+r(ac+bd−ro)+o. In particular ro>ac and ro>bd, so setting X_e=log cosh L_e gives B X>0. Conversely rational density in the finite strict open system and clearing denominators gives integral X. Common shift preserves B X, and the specified n has all triple exponents >=6D+3 and all degree-two exponents <=6D+2; linear exponents are also smaller. Active pair sum beats either other opposite sum by at least one integer. Thus each of the five positive N terms ab,cd,r ac,r bd,o is <=r²o/10. Consequently N<=−r²o/2. Each square in D1 is <=rad/10 and each square in D2 is <=rbc/10, hence D1<=3rad and D2<=3rbc. Furthermore ac<=ro/10 and bd<=ro/10; multiplying gives sqrt(abcd)<=ro/10. Hence sqrt(D1D2)<=3r sqrt(abcd)<=3r²o/10. Raw cosine <=−5/3<−1. Actual positive-length flat classification makes this precisely the chosen opposite pi pair; it is not an arbitrary cosine assignment. The elementary Gordan alternative (separate the linear subspace im B from the open positive orthant) gives 2 iff 3: if feasible then lambda^T B X>0 for each nonzero nonnegative lambda; if not, separation yields such lambda with B^T lambda=0. To see rational witnesses, replace lambda positivity by sum lambda=1, choose nonempty support, solve rational linear equations inside open positive support by rational Gaussian-elimination parameterization and density, then scale. This proves the exact if-and-only-if; the integer construction uses no numerical transcendental approximation. For F empty trivial.

### Quantitative gap and geometric corollaries

Each flat row satisfies stronger (ro)^2>4abcd by AM-GM from ro>ac+bd. Thus log4+log a+log b+log c+log d<2(log r+log o). For F with nonnegative weights w_t not all zero, let weighted owner active multiplicity p_e and total incidence d_F(e). Summation gives log4 sum_t w_t < sum_e (3p_e−d_F(e)) log cosh L_e. So at least one owner has positive deficiency; if cosh lengths <=R, then sum of positive deficiencies times log R strictly exceeds log4 sum weights. For unweighted full-turn target all angles normalized by pi, p_e<=2; whenever p_e=2 that owner is saturated and all incidents belong to F. At min degree six such owners have 3p_e−d_F(e)<=0. Hence every nonempty flat cluster in any generalized full-turn solution has some owner with exactly one active pi slot and at most two total incidences in F. If there are s such singly active low-incidence owners, each coefficient <=2, giving max cosh > 2^(|F|/s). The result applies equally to any nonempty selected subset with appropriate induced incidence and weights, but saturation deductions use the complete actual flat set. Under strict angle feasibility, generalized positive lengths exist by Luo–Yang; if every combinatorially admissible nonempty flat pattern fails B X>0 by a certificate, no actual flat cell can occur and the metric is ordinary, uniquely by classical ordinary rigidity. This is a sufficient finite global criterion, not a converse for ordinary realizability.

### Actual orientable min-six example and nonlocal distinction

Use 12 tetrahedra, 6 positive identifiers 0..5 and 6 negative identifiers 6..11. For face f opposite vertex f, identify face f of tetra i to face f of tetra 6+p_f(i) by identity vertex map. The four p_f arrays are [0,1,2,3,4,5], [2,5,4,1,0,3], [4,3,5,2,1,0], [1,4,0,5,3,2]. Face pairings are exhaustive, orientation signs alternate bipartite, no edge reversal, and the connected tetra graph and connected vertex links certify a compact orientable 3-manifold with four truncated boundary surfaces. Each link has 12 triangles,18 edges,4 vertices, chi−2, genus2. In slot order (01,02,03,23,13,12), literal owners and degrees are:
[0,2,3,4,6,7]; [0,2,3,5,6,7]; [1,2,3,4,6,7]; [1,2,3,5,6,7]; [0,2,3,4,6,7]; [1,2,3,5,6,7]; [1,2,3,4,6,7]; [0,2,3,5,6,7]; [1,2,3,4,6,7]; [0,2,3,5,6,7]; [0,2,3,4,6,7]; [1,2,3,5,6,7].
Degrees [6,6,12,12,6,6,12,12]. Equal shares 2/degree are strictly feasible, each corner sum 2/3. Consider prescribed flat cell0 active pair (1,4) owners (2,6) and cell1 active pair (2,5) owners (3,7). Each owner active once, no saturated owner; all six owners distinct in both cells. Assign remaining ordinary cell occurrences owner shares [1/2,1/3,1/10,1/10,2/5,2/5,1/10,1/10], yielding exact full-turn owner sums 2 and strict ordinary corner sums at most 7/10. Each flat selected packet alone is genuinely realizable by positive length choices: active cosh 10, four others 2 give N=−902,D1=D2=187. But simultaneous required rows include X2+X6>X3+X7 and X3+X7>X2+X6. Their sum zero is an integral Gordan certificate. This refutes the exact global angle-feasible specified-pattern realization subproblem although both packets individually realizable, and neither earlier repeated-owner nor binary local criterion applies. This example does not assert its carrier lacks an ordinary metric; indeed uniform equal-share angles are realizable by the same ordinary tetrahedron across all cells (local opposite low pair angle pi/3, other four pi/6), by classical angle-length bijection and opposite symmetry.

### Native boundary

Native candidate `dec28f-CFMPFlatLogCertificate.lean` imports actual compiled anisotropic rawCos supplier and checks the strict cross inequalities, quantitative log gap, owner weighted evaluation and no balanced flat, two independent cross-row weighted certificates, and algebraic sufficient flat dominance. The explicit decade integer construction `decade_power_flat` is additionally checked by Lean 4.35 against the actual compiled anisotropic supplier. Exact final source has 269 lines, 13,178 bytes, ten public theorem endpoints (`flat_cross_products`, `flat_log_gap`, `row_eval`, `weighted_flat_log_gap`, `no_balanced_flat`, `flat_one_cross_log`, `pairRow_eval`, `no_cross_pair_certificate`, `power_dominance_flat`, `decade_power_flat`); all standard three axioms only, no warnings, EXIT0. Gordan alternative, common shift construction globally, flat-classification supplier transport and global geometric application remain written proof, not a native total theorem yet. Exact replay `dec28f-cfmp-flat-log-replay.py` (96 lines, 3880 bytes) EXIT0: 50,000 integer panels, 15,676 strict feasible and exact strict raw flat, 15,676 exact gap checks; 7,194 nonempty owner-shared panels with 16,797 simultaneous specified-packet checks; actual 12-tet degrees/link/full-turn/certificate PASS.

Independent PASS: exact supplier classification and determinant verified; alternative direct proof uses opposite-slot permutation and positivity of all four adjacent numerators. 3,108 strict feasible cases of all 4^6 exponent panels with all three selected pairs, 3,000 arbitrary integer cosh panels with 2,272 pi cases, and 852 specified packets on shared-owner panels. Independent DSU reconstructs literal 12-tetrahedron edge links, four vertex link surfaces and contradictory rows, full-turn values exactly. No unselected-cell ordinary assumption.

## 追加锚（本行以下为增补区）
