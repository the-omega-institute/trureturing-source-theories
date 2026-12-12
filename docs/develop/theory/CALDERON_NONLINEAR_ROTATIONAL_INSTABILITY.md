# Real nonlinear rotational instability and finite-energy local risk for Calderón cap controls

This standalone continuation links [DISJOINT, §§19–22](https://github.com/the-omega-institute/trureturing-source-theories/blob/ce9c160be937eb57b6c55a15d1bed1418ff2aa1d/docs/develop/theory/CALDERON_DISJOINT_BOUNDARY_ZERO_FREQUENCY.md) and [CAP, §§80–88](https://github.com/the-omega-institute/trureturing-source-theories/blob/ce9c160be937eb57b6c55a15d1bed1418ff2aa1d/docs/develop/theory/CALDERON_CAP_LOGARITHMIC_STABILITY.md). It supplies full proofs in a separate volume rather than enlarging those predecessors. All boundary identifications and measures below are physical and fixed.

The intended format is `generic-v1`. Once published, the existing bytes are to be preserved and amendments appended after the terminal anchor. This is ordinary mathematical prose and finite exact algebra, without Lean declarations, ingestion, freezing, or kernel verification. It is a reference manuscript, not the formal mathematical source of trureturing.

## 1. Scope, attribution and provenance

The real oscillating pair and the weak analytic parameter construction are the owner's arguments in `calderon-rotational-hard-pair.txt` and `calderon-analytic-parameter-repair.txt`, dated 6 December 2026. The fixed-family nonlinear risk argument is in `calderon/proof.txt`, §§C–D, of the same date. This continuation was prepared by one independent Codex audit worker. The worker supplied a Sobolev kernel argument, checked the pullback and statistical identities, and reorganized the proofs. The owner incorporated a transposition and local regularity proof using $H^{-1/2}$ inputs and two symmetric Hilbert–Schmidt embeddings. The owner independently requested the Pro parameter-proof audit `ad49e749-13f7-426a-b14b-2e5f01374146`, which returned observed `gpt_6_pro`, effort `pro` and terminal `stop`. The audit checked the analytic pullback, exact volume, and finite-energy Fourier bound. The final text specifies the permitted source window, nested-collar smoothing, and the pathwise energy convention raised in that audit.

The writing skill used was `theory-volume-template`, read from the current source repository. The original proof bytes and pinned Theory snapshots were read without modification. Main revision supplied: `514281e6789cd3fdd62b2ba50ec8ce36bafc8cf3`; Theory revision supplied: `ce9c160be937eb57b6c55a15d1bed1418ff2aa1d`. The independent audit, source retrievals, exact checks, and native terminal log accompany this draft in its research directory. No Git command, build, posting, worktree, or dispatch was used by this worker.

The first main result is an exponent-$s$ nonlinear instability lower bound for a restricted real, exact-volume conformal cap class. It is stronger than the entropy lower bound in the supplied §B, whose exponent is $s(2d+1)/d$. The second is an exact leading local risk constant for a fixed finite source family and one fixed input direction. A matching infinite-dimensional nonlinear upper bound is not proved here. Accordingly, the first theorem is not called a complete sharp minimax theorem.

## 2. The physical family and exact volume

Fix $n\geq3$, $d=n-1$, $B=B_R^n$, $\Sigma=\partial B$, $x=R\omega$, and the Euclidean measures $dx,dS$. Put

$$
\begin{gathered}
r=\frac4{n-2},\qquad p=1+r,\qquad \ell=\frac{2n}{n-2}=2+r,\\
D=\{R\omega:\omega_n>3/4\},\quad
N=\{R\omega:\omega_n<-3/4\},\quad
K=\{R\omega:\omega_1\geq\sqrt3/2\},\\
\chi_R(R\omega)=\beta(\omega_1-\sqrt3/2),\quad
\beta(t)=e^{-1/t}\ (t>0),\quad \beta(t)=0\ (t\leq0).
\end{gathered}
\tag{2.1}
$$

Fix $\lambda_0>0$ below the first Euclidean Dirichlet eigenvalue and a finite list $\mathcal V$ of real Euclidean nonresonant frequencies, including $\lambda_0$ and at least one different frequency. Two distinct positive frequencies below the first eigenvalue are permitted. All constants may depend on this fixed list and its spectral distances. Put $\kappa=r\lambda_0$. Fix real $s>d/2+3$ and use rotation invariant Sobolev norms on the physical sphere. Controls are real smooth functions supported in $K$ with zero $dS$ integral and small $H^s$ norm.

**Lemma 2.1 (the local exact-volume branch).** There are $M_0>0$, a unique local scalar correction $u(h)$, and a local solution $w_h$ near one such that

$$
\begin{aligned}
\Delta w_h&=\lambda_0(w_h^p-w_h),&
w_h|_\Sigma&=\eta_h:=1+h+u(h)\chi_R,\\
\int_Bw_h^\ell dx&=|B|,&
|u(h)|&\leq C\|h\|_{H^s}^2,\qquad \tfrac12<w_h<\tfrac32.
\end{aligned}
\tag{2.2}
$$

The map has uniformly bounded derivatives of each fixed order on a sufficiently small ball. Smooth controls give smooth factors. For rotations $R_t$ in the $(e_2,e_3)$ plane, acting by $U_tf(x)=f(R_{-t}x)$, one has

$$
u(U_th)=u(h),\qquad w_{U_th}=U_tw_h.
\tag{2.3}
$$

Proof. Set $t_s=s+1/2>n/2+3$. The zero-Dirichlet linearization at one is $L_0=-\Delta+\kappa$, an isomorphism from $H^{t_s}(B)\cap H^1_0(B)$ to $H^{t_s-2}(B)$. The trace space is $H^s(\Sigma)$. The Sobolev algebra property and the analytic power series near one give the local analytic solution $W(h,u)$ for boundary value $1+h+u\chi_R$. In particular its first derivative in a boundary direction $a$ is the extension $E_\kappa a$ for $L_0$.

Let $T$ solve $L_0T=1$, $T|_\Sigma=0$. Positivity and the Hopf lemma imply $\vartheta=-\partial_\nu T>0$; radial symmetry makes it constant on $\Sigma$. Green's identity gives $\int_BE_\kappa a\,dx=\vartheta\int_\Sigma a\,dS$. Thus the derivative in mean-zero $h$ of $\int_BW(h,u)^\ell dx$ vanishes at zero, whereas its $u$ derivative is $\ell\vartheta\int_\Sigma\chi_RdS>0$. The scalar implicit function theorem gives $u(0)=Du(0)=0$, (2.2), and the asserted regularity. Shrinking $M_0$ supplies the pointwise interval and all fixed spectral gaps. Every $R_t$ fixes $\omega_1$, hence $K$ and $\chi_R$, and preserves the PDE and volume. Apply it to both equations, then use local uniqueness. This proves (2.3), including the scalar correction. The argument uses only Sobolev elliptic estimates and works for the stated fractional orders as well as integer $s$. ∎

**Lemma 2.2 (the actual measured operators).** Define $g_h=w_h^r g_E$. Its volume is exactly $|B|$. Its Helmholtz equation in Euclidean divergence coordinates and its conjugate equation are

$$
\begin{gathered}
-\operatorname{div}(w_h^2\nabla a)-\nu w_h^\ell a=0,\qquad v=w_ha,\\
(-\Delta-\nu+q_{\nu,h})v=0,\qquad
q_{\nu,h}=(\lambda_0-\nu)(w_h^r-1).
\end{gathered}
\tag{2.4}
$$

For input supported in $D$ and output tested in $N$, both the scalar unit-normal output paired against fixed $dS$ and the physical flux-density output equal the Euclidean Schrödinger DN pairing for (2.4). At $\nu=\lambda_0$ the whole cross map is independent of $h$, exactly.

Proof. The metric volume density is $w_h^\ell$ and its conductivity density is $w_h^2$, giving the first equation. Expanding $\operatorname{div}(w_h^2\nabla(v/w_h))=w_h\Delta v-v\Delta w_h$ and using (2.2) gives the second. The physical unit normal is $w_h^{-2/(n-2)}\nu$ and surface density is $w_h^{2(n-1)/(n-2)}dS$. Consequently the two outputs are, respectively,

$$
w_h^{-n/(n-2)}[\Lambda_{q_{\nu,h}}(\nu)(w_hf)-f\partial_\nu w_h],\qquad
[w_h\Lambda_{q_{\nu,h}}(\nu)(w_hf)-w_hf\partial_\nu w_h]dS.
\tag{2.5}
$$

Here $w_h=1$ on both measured patches and $f=0$ on the output patch, so all factors and local correction terms reduce as claimed. The massive weak pairing is $\int_B(w_h^2\nabla a\cdot\nabla V-\nu w_h^\ell aV)dx$; the mass term is essential. At $\lambda_0$, $q_{\lambda_0,h}=0$. This is a tied conductivity/mass family at positive frequency, not a scalar conductivity model with a separately fixed known mass. ∎

For later losses, $h$ is a physical function of the unknown boundary trace:

$$
h=P_0(\eta_h-1),\qquad
P_0a=a-\chi_R\frac{\int_\Sigma a\,dS}{\int_\Sigma\chi_RdS}.
\tag{2.6}
$$

This is a bounded $L^2$ projection. The pointwise power $\eta\mapsto\eta^r$ is uniformly bi-Lipschitz on $[1/2,3/2]$.

## 3. A real pair of exact rotates

**Lemma 3.1 (oscillating admissible controls).** Choose a nonzero real smooth $R_t$ invariant envelope $\varphi$ supported strictly inside $K$ and away from $\omega_2^2+\omega_3^2=0$. Write $Z=\omega_2+i\omega_3$. There is $c_s>0$ such that, for every $M\leq M_0$ and integer $k\geq1$,

$$
h_k=a k^{-s}\varphi\operatorname{Re}(Z/|Z|)^k,\qquad
a=c_sM,\qquad h_k^+=h_k,\quad h_k^-=-h_k
\tag{3.1}
$$

have $H^s$ norm at most $M$, zero mean, and

$$
\|h_k^+-h_k^-\|_2=\sqrt2\,a k^{-s}\|\varphi\|_2.
\tag{3.2}
$$

Moreover $U_{2\pi/k}h_k=h_k$, $U_{\pi/k}h_k=-h_k$, and $u(h_k)=u(-h_k)$. Therefore $\eta_{h_k}-\eta_{-h_k}=2h_k$ exactly.

Proof. Such an envelope exists in every dimension: in dimension three use a bump in a compact subinterval of $\sqrt3/2<\omega_1<1$, and in higher dimensions use an invariant bump around any circle orbit there with $|Z|>0$. The construction uses the original full cap $K$. If controls are restricted to a smaller permitted window, the same construction applies when that window contains the compact support of such an invariant envelope. Group averaging shows that $\varphi\cos(k\arg Z)$ has zero integral and squared norm $\|\varphi\|_2^2/2$. Each derivative of order $j$ is bounded in $L^2$ by $C_jk^j$, since the support avoids the rotation axis. Interpolating adjacent integer spectral Sobolev norms gives the same estimate with $k^s$ for fractional $s$. This proves (3.1)–(3.2). The phase identities are exact; (2.3) then proves the scalar correction identity. In particular no low nonlinear volume term is being discarded. ∎

## 4. A holomorphic parameter without analytic spatial cutoffs

Let $D_+,N_+$ be fixed smooth enlargements of the measured caps with disjoint closures, both contained in $|x_1|<Rq$ for some $q<\sqrt3/2$. Choose a real smooth scalar $\chi(x_1)$ equal to one on that band and zero on a neighborhood of $x_1\geq R\sqrt3/2$. For real $z$ define

$$
F_z(x)=R_{z\chi(x_1)}x.
\tag{4.1}
$$

**Lemma 4.1 (the pullback coefficient and semilinear factor).** The maps (4.1) are volume-preserving diffeomorphisms of the ball, inverse to $F_{-z}$, preserving $x_1$ and $\Sigma$, and fixing $K$ pointwise. Put $J_z=DF_z$ at the point $x$, not at $F_z^{-1}x$. With $T$ the generator of $R_t$, $e=e_1$, and $b_z=z\chi'(x_1)Tx$, one has

$$
\begin{aligned}
J_z&=R_{z\chi(x_1)}(I+b_ze^T),& e^Tb_z&=0,& \det J_z&=1,\\
A_z&=J_z^{-1}J_z^{-T}
=I-b_ze^T-eb_z^T+b_zb_z^T.
\end{aligned}
\tag{4.2}
$$

For a common complex disk $|z|<r_0$ and all small physical $h$, the fixed-boundary problem

$$
-\operatorname{div}(A_z\nabla W_z)+\lambda_0(W_z^p-W_z)=0,
\qquad W_z|_\Sigma=\eta_h
\tag{4.3}
$$

has a uniformly bounded holomorphic solution in $H^{t_s}(B)$ near one. At real $z$ it is $w_h\circ F_z$. The disk and its bound are independent of $k$ in (3.1).

Proof. At fixed $x_1$ the transverse map is an orthogonal rotation; the $x_1$ coordinate is unchanged. Differentiation gives (4.2). The rank-one inverse formula uses $e^Tb_z=0$, and the complex rotation remains orthogonal with transpose, giving the displayed expression for $A_z$. In particular it is polynomial in $z$, uniformly analytic in every required spatial $C^j$ norm. No complex evaluation of $\chi$ at a spatial argument is used. The group inverse and norm preservation follow directly because $x_1$ is fixed. These facts prove the real diffeomorphism and determinant assertions.

Take a fixed complexified trace extension $E:H^s(\Sigma)\to H^{t_s}(B)$, let $b=E(\eta_h-1)$, and write $W_z=1+b+v_z$ with zero trace $v_z$. The linearization of (4.3) at $(z,W)=(0,1)$ is the same isomorphism $L_0$ used in Lemma 2.1. The perturbation $-\operatorname{div}((A_z-I)\nabla)$ has norm $O(|z|)$ from $H^{t_s}$ to $H^{t_s-2}$. In the complex Sobolev algebra, define powers by their convergent series near one. The nonlinear remainder after the linear term is quadratic and has arbitrarily small Lipschitz constant on a sufficiently small ball. Applying $L_0^{-1}$ makes the equation for $v_z$ a uniform contraction, first choosing the ball and disk small and then choosing the boundary radius small. Its iterates converge uniformly on smaller complex disks and are holomorphic. This proves the uniform analytic solution and bound.

For real $z$, the usual change of variables, with determinant one, pulls the actual semilinear equation back to (4.3). Its boundary value remains $\eta_h$: the map fixes $K$ pointwise and preserves its complement, where $\eta_h=1$. Uniform composition bounds for this fixed Sobolev order show that $w_h\circ F_z$ is in the local uniqueness ball after shrinking $M_0$. Hence it equals $W_z$. The physical volume is unchanged under every real $F_z$. In fact the holomorphic function $\int_BW_z^\ell dx$ is identically $|B|$ by its real values and the identity theorem. No parameter-dependent volume correction is required. ∎

**Lemma 4.2 (the weak Dirichlet operators).** For each $\nu\in\mathcal V$, put $Q_z=(\lambda_0-\nu)(W_z^r-1)$ and use the complex bilinear form

$$
a_z(v,g)=\int_B\{A_z\nabla v\cdot\nabla g+(Q_z-\nu)vg\}\,dx.
\tag{4.4}
$$

On one smaller common disk, its zero-boundary operator $H^1_0\to H^{-1}$ has a uniformly bounded holomorphic inverse. The solution $P_zf$ for trace $f\in H^{1/2}$ and the pairing $\mathcal B_z(f,g)=a_z(P_zf,Eg)$ are holomorphic, independent of the extension of $g$, and satisfy

$$
|\mathcal B_z(f,g)|\leq C\|f\|_{H^{1/2}}\|g\|_{H^{1/2}}.
\tag{4.5}
$$

If the supports of $f,g$ lie in $|x_1|<Rq$, then, for real $z$,

$$
\mathcal B_z(f,g)=\langle\Lambda_{q_{\nu,h}}(\nu)U_zf,U_zg\rangle.
\tag{4.6}
$$

Proof. The reference zero-boundary operator is $-\Delta-\nu$. Nonresonance makes it an isomorphism $H^1_0\to H^{-1}$; coercivity at this frequency is unnecessary. Both $A_z-I$ and $Q_z$ are small in the norms required for a form perturbation. The Neumann inverse series, uniformly over the finite list, proves invertibility and holomorphy. Subtracting a fixed bounded trace extension, solving in $H^1_0$, and adding the extension back gives $P_z$. The equation on $H^1_0$ proves independence of the test extension and (4.5).

For real $z$, the change of variables $y=F_z(x)$ transforms the actual Schrödinger equation into (4.4), since $Q_z=q_{\nu,h}\circ F_z$ and $\det J_z=1$. The physical boundary traces become $f\circ F_z^{-1},g\circ F_z^{-1}$. They are exactly $U_zf,U_zg$: $F_z=R_z$ on the entire invariant support band. This establishes (4.6) without substituting a unitary change of variables on the rest of the boundary or treating complex $F_z$ as a physical diffeomorphism. ∎

## 5. The common strip and exponential cross-operator bound

**Theorem 5.1 (uniform nonlinear weak exponential bound).** There are $c,C>0$, independent of $k$, such that the two physical metrics in Lemma 3.1 satisfy, for every $\nu\in\mathcal V$,

$$
|\langle(\Lambda_{\nu,h_k}-\Lambda_{\nu,-h_k})f,g\rangle|
\leq Ce^{-ck}\|f\|_{H^{1/2}}\|g\|_{H^{1/2}},
\qquad f\in H_D,\quad g\in H_N,
\tag{5.1}
$$

where $H_D,H_N$ are the ambient $H^{1/2}(\Sigma)$ closures of real smooth compactly supported traces in the respective patches. The same estimate holds on $D_+,N_+$, with fixed constants, and for both physical output conventions.

Proof. First take smooth traces on the enlarged patches and write

$$
\mathcal F(t)=\langle\Lambda_{q_{\nu,h_k}}(\nu)U_tf,U_tg\rangle.
\tag{5.2}
$$

For every real center $t_0$, Lemma 4.2 gives its holomorphic extension on $t_0+\{|z|<r_0\}$ by $\mathcal B_z(U_{t_0}f,U_{t_0}g)$. The supports stay in the same $x_1$ band and rotation preserves their Sobolev norms. Thus the disk radius and (4.5) are common to all centers. Extensions agree on overlaps by their values on real intervals and the identity theorem. They give a bounded holomorphic function on a common strip $|\operatorname{Im}t|<\rho$ with bound $C\|f\|\|g\|$. This argument does not assert holomorphic dependence of arbitrary smooth traces under spatial complex rotation.

The whole Schrödinger problem is rotation equivariant: $\Lambda_{q_{\nu,U_th}}=U_t\Lambda_{q_{\nu,h}}U_t^{-1}$. It follows from Lemma 3.1 that $\mathcal F$ has period $2\pi/k$, and the difference in (5.1) is $\mathcal F(0)-\mathcal F(-\pi/k)$. The period identities extend to the strip. Contour shifting at any $0<\rho'<\rho$ gives $|\widehat{\mathcal F}(m)|\leq C\|f\|\|g\|e^{-\rho'|m|}$. Only $m\in k\mathbb Z$ survive. The zero mode cancels in the phase difference, so

$$
|\mathcal F(0)-\mathcal F(-\pi/k)|
\leq 2C\|f\|\|g\|\sum_{j\neq0}e^{-\rho'|j|k}
\leq C' e^{-\rho'k}\|f\|\|g\|.
\tag{5.3}
$$

Local uniqueness included every nonlinear harmonic and the exact-volume term in the rotation identities. No linearization or discarded remainder enters (5.3). Density proves (5.1), and Lemma 2.2 supplies the physical interpretation. ∎

## 6. A finite Sobolev route to the full kernel norm

**Lemma 6.1 (uniform separated kernel Sobolev bound).** Let $q$ range over the real potentials in (2.4) with their common $H^{t_s}$ bound and common Dirichlet inverse bound. Choose fixed real cutoffs $\zeta_D,\zeta_N$ supported in $D_+,N_+$ and equal to one on the closures of $D,N$. The kernel of $T_q=\zeta_N\Lambda_q(\nu)\zeta_D$ has a uniform $H^\epsilon(\Sigma\times\Sigma)$ norm for some $\epsilon>0$; one can use $\epsilon=1/4$.

Proof. The uniform spectral gap and ordinary Dirichlet regularity give
$R_q=(-\Delta-\nu+q)^{-1}:L^2(B)\to H^2(B)\cap H^1_0(B)$
with a uniform operator norm. The normal trace $\partial_\nu R_q$
then maps $L^2(B)$ boundedly into $H^{1/2}(\Sigma)$. Green's identity
$\langle P_q f,\phi\rangle=-\langle f,\partial_\nu R_q\phi\rangle$
extends the Poisson solution boundedly from $H^{-1/2}(\Sigma)$ to
$L^2(B)$ by transposition, with the same uniformity.

For smooth inputs supported in $D_+$, the Poisson solution has zero
Dirichlet trace on a boundary neighborhood of $\operatorname{supp}\zeta_N$.
On successively smaller fixed collars there, ordinary local Dirichlet
regularity for $-\Delta v=(\nu-q)v$ bootstraps its initial $L^2$
bound to $H^{s+3/2}$. In detail, choose a finite chain of nested collars
whose closures remain separated from $D_+$. At a known order $a\ge0$,
Sobolev multiplication by $q\in H^{t_s}$ is bounded on $H^a$ for
$a\le t_s=s+1/2$. The interior and homogeneous Dirichlet estimates on
the next smaller collar give order $a+2$, with a bound by the order-$a$
source and the preceding solution norm. Starting at $a=0$, use integer
steps and, at the last step, any necessary smaller fractional order
$a\le s-1/2$. This gives the stated order and bound with finitely many
fixed constants. The normal trace lies in $H^s$ on the smaller collar.
Multiplying by the cutoffs extends $T_q:L^2(\Sigma)\to H^s(\Sigma)$
with a uniform bound, first on smooth inputs and then by density.
Real symmetry gives the same bound for $T_q^*$ with the collars swapped.

Let $0<\epsilon<s-d/2$, for instance $\epsilon=1/4$. The embedding
$H^s(\Sigma)\hookrightarrow H^\epsilon(\Sigma)$ is Hilbert–Schmidt,
since degree-$l$ spherical harmonics have multiplicity
$O((1+l)^{d-1})$ and $\sum_l (1+l)^{d-1-2(s-\epsilon)}<\infty$.
Consequently $T_q$ and $T_q^*$ are uniformly Hilbert–Schmidt into
$H^\epsilon$. In the physical product harmonic basis this bounds
both the output and the input weighted sums of squared kernel
coefficients. The sum of their weights is comparable to the joint
$H^\epsilon(\Sigma\times\Sigma)$ weight, which proves the lemma. ∎

**Theorem 6.2 (exponential full cross kernel bound).** Let $K_{\nu,h}$ be the Euclidean DN kernel, restricted to $N\times D$, relative to physical $dS$ in both variables. Then

$$
\max_{\nu\in\mathcal V}\|K_{\nu,h_k}-K_{\nu,-h_k}\|_{L^2(N\times D)}
\leq Ce^{-c_Kk}
\tag{6.4}
$$

for some $c_K>0$. Transposing the input/output naming gives the same norm on $D\times N$.

Proof. Let $\widetilde K$ be the kernel difference multiplied by $\zeta_N,\zeta_D$. Lemma 6.1 bounds its $H^\epsilon$ norm uniformly. By (5.1), each product harmonic coefficient with degrees $l,m$ has absolute value at most $Ce^{-ck}(1+l)^{1/2}(1+m)^{1/2}$; smooth cutoff multiplication is bounded in $H^{1/2}$. Retaining degrees at most $J$ in both variables gives

$$
\|\widetilde K_{\leq J,\leq J}\|_2\leq Ce^{-ck}J^{d+1},\qquad
\|\widetilde K-\widetilde K_{\leq J,\leq J}\|_2\leq CJ^{-\epsilon}.
\tag{6.5}
$$

Choose $J=\lfloor e^{\alpha k}\rfloor$ with $0<\alpha<c/(d+1)$. Both terms decay exponentially, possibly at a smaller exponent. On the measured caps the cutoffs are one. This proves (6.4) without an analytic boundary Green-kernel theorem. ∎

## 7. Deterministic modulus and predictable Gaussian lower bound

**Theorem 7.1 (nonlinear exponent-$s$ instability).** For every fixed $0<M\leq M_0$ and all sufficiently small $\delta>0$ there are two real smooth exact-volume metrics in the same radius-$M$ control class with identical first-frequency maps and

$$
\max_{\nu\in\mathcal V}\|K_{\nu,h_+}-K_{\nu,h_-}\|_2\leq\delta,
\qquad
\|h_+-h_-\|_2\geq cM[\log(C/\delta)]^{-s}.
\tag{7.1}
$$

The same separation holds up to fixed constants for the actual boundary trace and its conformal metric scalar. The discrepancy can instead be measured in the finite-energy cross-operator norm.

Proof. Choose $k\asymp\log(C/\delta)$ in Lemma 3.1 and Theorem 6.2, or Theorem 5.1 for the operator discrepancy. The physical trace difference is exactly $2h_k$; its conformal power has a uniformly positive divided difference. All other assertions follow from §2. A midpoint data report lies within error $\delta/2$ of both means, so every deterministic reconstruction makes error at least half the parameter separation in one environment. The parallelogram identity gives the corresponding randomized squared-loss conclusion. ∎

**Theorem 7.2 (all predictable finite-energy bilinear protocols).** A protocol may select $\nu_i\in\mathcal V$, $f_i\in H_D$, $g_i\in H_N$ predictably from previous data and an independent private seed, and observe

$$
Y_i=\langle\Lambda_{\nu_i,h}f_i,g_i\rangle+\sigma\xi_i,
\qquad \sum_i\|f_i\|_{H_D}^2\|g_i\|_{H_N}^2\leq E
\quad\hbox{pathwise},
\tag{7.2}
$$

where $\xi_i$ are independent standard real Gaussians and $\sigma>0$. Finite almost surely stopping is permitted. For $E>0$, uniformly over these protocols and estimators,

$$
\sup_{\substack{h\ {
m smooth,real,mean\ zero}\\
\operatorname{supp}h\subset K,\ \|h\|_{H^s}\leq M}}
\mathbb E_h\|\widehat h-h\|_2^2
\geq cM^2[\log(2+\sqrt E/\sigma)]^{-2s}.
\tag{7.3}
$$

The constant is not an exact leading infinite-class risk coefficient. The same lower order holds for boundary trace or metric loss.

Proof. Use the two deterministic environments $\pm h_k$ before generating the private seed. At any common history the policy selects the same probes under either environment. By (5.1), the conditional mean difference is at most $Ce^{-ck}\|f_i\|\|g_i\|$. Gaussian conditional relative entropy and the chain rule give

$$
\operatorname{KL}(P_+,P_-)
\leq \frac{C^2e^{-2ck}}{2\sigma^2}
\mathbb E_+\sum_i\|f_i\|^2\|g_i\|^2
\leq \frac{C^2E}{2\sigma^2}e^{-2ck}.
\tag{7.4}
$$

The seed has zero relative entropy. For unbounded finite stopping, pad a stopped run by parameter-independent observations, apply the formula to the first $j$ terms, and pass to the increasing transcript sigma fields. Relative entropy is the limit of these finite restrictions, and the energy sum is bounded pathwise. Choose $k=\lceil C_0\log(2+\sqrt E/\sigma)\rceil$ with a sufficiently large fixed $C_0$, making (7.4) at most $1/8$. Pinsker gives total variation at most $1/4$. Nearest-parameter testing then bounds maximum squared risk below by $\|2h_k\|_2^2(1-\operatorname{TV})/8$. Equation (3.2) proves (7.3). The chosen pair does not depend on the policy, seed, or observations.

If instead unit output tests are charged and $E$ is actual positive interior Dirichlet energy, the same conclusion holds with changed constants. At fixed spectral gap, trace norms bound solution $H^1$ norms. Conversely, zero boundary values on a fixed complementary open patch imply a uniform Poincaré inequality; together with the trace theorem and uniform metric ellipticity, this bounds $\|f_i\|_{H^{1/2}}^2$ by physical gradient energy. Uncharged amplification of both factors is excluded by (7.2). ∎

## 8. Repairing the fixed probe and its energy Gram

CAP §87 uses an $L^2$ normalized constant input on $D$, extended by zero. It has a nonzero jump at the cap edge and is not in ambient $H^{1/2}(\Sigma)$. In an edge chart its critical seminorm bounds below a constant times $\int_0^a\int_0^a(s+t)^{-2}dsdt=\infty$. Thus its Gram cannot be reused unchanged under (7.2).

Fix instead a finite real smooth physical source family $h_1,\ldots,h_m$ from CAP §86 with zero means and weighted normalization $\int_{\omega>0}|\sum_j\theta_jh_j|^2/\omega\,dS=\|\theta\|^2$. Here $\omega$ is its source window weight, not a conformal factor. Fix an actual nonzero detuning from §87 for which its raw derivative has full rank; for instance take $C_0|t|<\min_j\sqrt{\lambda_j}$ there. Frequencies and the finite family stay fixed in all limits below.

Approximate the original first factor in $L^2(D)$ by real $C_c^\infty(D)$ inputs, and its finitely many left singular vectors by real mean-zero $C_c^\infty(N)$ tests. Mean-zero correction uses one fixed interior bump. The derivative cross kernels are smooth off the diagonal, so the finite derivative matrix converges to a full-rank matrix. Choose the approximation once sufficiently accurate to retain rank. Normalize the input in $H_D$ and the tests in $H_N$; finite nonzero normalizations retain rank. These costs can depend on the family and detuning, and no uniform moving-family cost is asserted.

Let $f_0$ be that fixed unit-energy input and let $H\subset H_N$ be the closed mean-zero subspace. For small coefficients $\theta$, put $h_\theta=\sum_j\theta_jh_j$ and use the same exact-volume branch. Define the real $H$ valued nonlinear map by Riesz representation:

$$
\langle F(\theta),g\rangle_H
=\langle[\Lambda_{\mu,h_\theta}-\Lambda_{\mu,0}]f_0,g\rangle,
\qquad A=DF(0),\quad D=A^*A>0.
\tag{8.1}
$$

Smooth implicit and resolvent dependence make $F$ at least $C^2$ on a fixed neighborhood. The retained finite matrix rank proves $D>0$. This is the raw energy Gram for this input, frequency, and output Hilbert norm. If a known scalar $\alpha$ rescales observations, then $D$ becomes $\alpha^2D$ and noise becomes $|\alpha|\sigma$; the risk constant below is invariant under this simultaneous change.

## 9. The exact local nonlinear risk constant

**Theorem 9.1 (fixed-input local efficiency with an adaptive lower bound).** Observe

$$
Y_i=c_i\langle F(\theta),g_i\rangle_H+\sigma\xi_i,
\qquad \|g_i\|_H\leq1,\qquad\sum_i c_i^2\leq E
\quad\hbox{pathwise}.
\tag{9.1}
$$

Policies may be predictable, privately randomized, and stop after finitely many observations almost surely. Put $T=E/\sigma^2$ and $S=\operatorname{tr}D^{-1/2}$. If $\rho\to0$ and $T\rho^2\to\infty$, the minimax coefficient squared risk on $\|\theta\|\leq\rho$ is

$$
R(E,\rho)=\frac{S^2}{T}(1+o(1)).
\tag{9.2}
$$

This is the physical weighted source loss fixed in §8. Its lower bound concerns this fixed input and second frequency experiment. It is not a lower bound for a richer finite-family experiment with arbitrary first input directions.

Proof. Write $\varepsilon_\rho=\sup_{\|\theta\|\leq\rho}\|(DF(\theta)-A)D^{-1/2}\|=O(\rho)$. For every unit output test its derivative row $z=DF(\theta)^*g$ obeys $z^TD^{-1}z\leq(1+\varepsilon_\rho)^2$, because $AD^{-1/2}$ is an isometry. The conditional Gaussian score at a fixed history has row $c_iz_i/\sigma$; the predictable policy contributes no parameter derivative. Martingale orthogonality and the pathwise budget give

$$
\operatorname{tr}(D^{-1}\mathbb E_\pi I(\theta))
\leq(1+\varepsilon_\rho)^2T.
\tag{9.3}
$$

Use the product prior on $|\theta_j|\leq a=\rho/\sqrt m$ with density $a^{-1}\cos^2(\pi\theta_j/(2a))$. It is normalized, vanishes at endpoints, is supported in the physical parameter ball, and is chosen independently of the policy seed. Its information matrix is $I_\pi=(\pi^2m/\rho^2)I$. Put $J=\mathbb E_\pi I(\theta)+I_\pi$. Integration by parts in the joint prior/transcript law gives $\mathbb E[(\widehat\theta-\theta)\,\mathrm{score}^T]=I$. The covariance Cauchy–Schwarz inequality yields Bayes squared risk at least $\operatorname{tr}J^{-1}$. These identities extend from finite transcripts to finite stopping by the bounded score quadratic variation supplied by the energy budget, or by conditional expectations on increasing finite transcripts. Parameter-independent seeds have zero score. Finite-risk estimators follow by truncation.

Hilbert–Schmidt Cauchy–Schwarz gives $S^2\leq\operatorname{tr}J^{-1}\operatorname{tr}(D^{-1}J)$, without a commutation assumption. Consequently

$$
R(E,\rho)\geq
\frac{S^2}{(1+\varepsilon_\rho)^2T+
(\pi^2m/\rho^2)\operatorname{tr}D^{-1}}.
\tag{9.4}
$$

This proves the lower in (9.2).

For attainment diagonalize $D e_j=s_j^2e_j$, with a real orthonormal basis and $s_j>0$. The actual output tests $v_j=Ae_j/s_j$ are orthonormal in $H$. Use exactly $m$ queries with $g_j=v_j$ and $c_j^2=E/(Ss_j)$. Their total energy is $E$. The transformed readings $x_j=Y_j/(c_js_j)$ have exact mean

$$
G_j(\theta)=\langle F(\theta),v_j\rangle_H/s_j,
\qquad DG(0)=I,qquad
\operatorname{Cov}(x-G(\theta))=
\operatorname{diag}\{S/(Ts_j)\}.
\tag{9.5}
$$

In particular the noise $\zeta$ has $\mathbb E\|\zeta\|^2=S^2/T$. On $B_{2\rho}$, $\|DG-I\|\leq C\rho$, so $G$ is injective there with inverse Lipschitz constant at most $(1-C\rho)^{-1}$. If $\|\theta\|\leq\rho$ and $\|\zeta\|\leq\rho/4$, contraction on a ball around $\theta$ solves $G(\theta')=G(\theta)+\zeta$ inside $B_{2\rho}$. Estimate by that inverse on $G(B_{2\rho})$ and zero outside. It is measurable; inverse function regularity makes the image open. On the good event the squared error is bounded by $(1-C\rho)^{-2}\|\zeta\|^2$. On its complement both the selected inverse, when selected, and the truth have norm at most $2\rho$ and $\rho$, so squared error is at most $9\rho^2$. Fixed-dimensional Gaussian tails give

$$
\sup_{\|\theta\|\leq\rho}\mathbb E\|\widehat\theta-\theta\|^2
\leq(1-C\rho)^{-2}S^2/T+C\rho^2e^{-cT\rho^2}.
\tag{9.6}
$$

The final term is $o(T^{-1})$. This proves attainment. The inversion uses the exact nonlinear mean; no additional condition $T\rho^4\to0$ is needed. If smooth output traces are required, approximate the fixed $v_j$ in $H$ by smooth supported mean-zero traces, normalize them, and let the approximation improve with $T$; the derivative matrices, constants, and local inverses converge, preserving (9.2). ∎

**Corollary 9.2 (local deterministic modulus and actual boundary loss).** If $s_*$ is the least singular value of $A$, then on the radius-$\rho$ ball

$$
(s_*-C\rho)\|\theta-\theta'\|
\leq\|F(\theta)-F(\theta')\|_H
\leq(\|A\|+C\rho)\|\theta-\theta'\|.
\tag{9.7}
$$

The limiting worst local inverse Lipschitz constant is $1/s_*$. For squared $L^2$ loss in the actual boundary trace, let $W_{ij}=\int_\Sigma h_ih_jdS$ and $D_b=W^{-1/2}DW^{-1/2}$. The local minimax risk is

$$
\frac{\sigma^2}{E}(\operatorname{tr}D_b^{-1/2})^2(1+o(1)).
\tag{9.8}
$$

For the boundary metric scalar $\eta^r$ the constant is multiplied by $r^2$.

Proof. Integrate $DF-A$ along a line segment to get (9.7); the least singular direction at zero supplies the limiting inverse constant. Reparameterize by $\beta=W^{1/2}\theta$. The derivative at zero of $\beta\mapsto\eta_\beta$ is the $L^2$ isometry $H_0\beta=\sum_j(W^{-1/2}\beta)_jh_j$. The volume correction has derivative zero at zero and $O(\rho)$ derivative on the shrinking ball. The estimator in Theorem 9.1 gives the upper in (9.8). Ellipsoidal and Euclidean shrinking neighborhoods contain each other with fixed radius factors, leaving the limit unchanged.

For the lower allow arbitrary $L^2$ valued estimates, rather than requiring estimates on the model manifold. The same prior and integration by parts give cross covariance $B_\rho=\mathbb E_\pi D_\beta\eta_\beta=H_0+O(\rho)$ between estimation error and score. Hilbert-valued covariance Cauchy–Schwarz bounds the Bayes loss below by $\operatorname{tr}(B_\rho^*B_\rho J^{-1})\geq(1-O(\rho))\operatorname{tr}J^{-1}$. Apply (9.3)–(9.4) with $D_b$. For $\eta^r$ the base derivative is $rH_0$, proving the last assertion. A tensor norm convention inserts its corresponding fixed tangent Gram. ∎

If $E$ instead measures actual positive interior Dirichlet energy, normalize $f_0$ to have reference solution energy one and recompute $A,D$ in those units. Smooth dependence gives unit-input energy $1+O(\rho)$ uniformly. The safe upper allocation $E/(1+C\rho)$ and the lower comparison $E/(1-C\rho)$ prove the same leading formula with that recomputed Gram.

If inputs additionally have norm at most one and $E=N$ is an integer at least $m$, an exact real unit-frame design attains the same limit. A positive $m\times m$ matrix $Q=(N/S)D^{-1/2}$ has trace $N$ and can be written $\sum_{i=1}^Na_ia_i^T$ with unit $a_i$. To prove this, embed its spectral square root in an $m\times N$ matrix. Its $N\times N$ Gram has trace $N$. Choose a unit vector with quadratic form one between its extreme eigenvectors, compress to the orthogonal complement, whose trace is $N-1$, and induct. The resulting orthogonal basis makes all column norms one. Tests $AD^{-1/2}a_i$ then have information $(N/S)D^{1/2}$ before dividing by $\sigma^2$. Generalized least squares has exact nonlinear mean with identity derivative, $O(\rho)$ derivative error, and covariance trace $\sigma^2S^2/N$; the same local inverse proof applies.

## 10. What remains open

The supplied proof §E correctly identifies that tangent suppression alone leaves a quadratic nonlinear remainder. The real rotational construction avoids that inference and now supplies its previously missing hard pair (E.4). Its even and zero angular terms cancel between exact rotates. It does not establish the pairwise nonlinear inverse estimate (E.2). A matching exponent-$s$ nonlinear upper, hence a complete matching infinite-class minimax law, remains open.

This volume also leaves moving-family energy conditioning, uniform detuning sufficiency as mode blocks move, arbitrary unknown traces on the measured patches, and the unrestricted nonlinear disjoint-data classification open. The class here is normalized to trace one on both measured patches. Its nonzero-frequency divergence equation has the tied mass in (2.4). The first-frequency gauge is the published antecedent; adding a second frequency is not being claimed as a new nonuniqueness theorem. The fixed-input efficient theorem makes no lower-bound claim against additional first-factor probes or additional informative frequencies.

## 11. Original literature, dated search and verification boundary

The independent search was performed on 6 December 2026, Asia/Singapore. Raw arXiv searches, original record pages, Crossref responses and retrieval metadata are retained. The unaccented angular query produced mostly unrelated physics hits; it is not evidence of mathematical priority. A separate accented disjoint/instability query and direct known-original checks were used. This bounded search found no direct equivalent for the exact real semilinear volume-correct pair proved here; it does not establish publication priority.

| Original source and date | Exact use and boundary |
| --- | --- |
| Daudé–Kamran–Nicoleau, [arXiv:1701.09056v2](https://arxiv.org/pdf/1701.09056v2), submitted 31 January 2017, v2 26 June 2017 | `literature-attested`: equations (1.4)–(1.5), conformal gauge, §5 Q5(1). Original saved PDF read. Its bare-gradient weak display omits the Helmholtz mass term; (2.5) uses the corrected massive identity. No two-frequency or exact-volume result is attributed to this paper. |
| Mandache, [DOI 10.1088/0266-5611/17/5/313](https://doi.org/10.1088/0266-5611/17/5/313), online 30 August 2001, print October 2001, *Inverse Problems* 17, 1435–1444 | `literature-attested`: exponential instability and angular examples are antecedents, also examined through Isaev's original proof and KRS. The publisher PDF URL returned article HTML, not a verified original PDF; direct full-PDF reading is not asserted. |
| Isaev, [arXiv:1012.2193v1](https://arxiv.org/pdf/1012.2193v1), 10 December 2010, journal 2011 | `literature-attested`: original Theorems 2.3–2.4 and their proofs were read. The real-potential energy-interval entropy result has exponent $1/(2m)$; the explicit stronger angular example is complex and compared with zero. Page 4 explicitly remarks on the real-valued difficulty. Our real plus/minus pair uses exact conjugate phases, not that complex-to-zero assertion. |
| Koch–Ruland–Salo, [arXiv:2012.01855v4](https://arxiv.org/pdf/2012.01855v4), first 3 December 2020, v4 23 June 2025 | `literature-attested`: original §§1,3,4 and Theorems 1.1–1.2 give published nonlinear analytic-smoothing/entropy mechanisms. Their interior-supported potential result does not impose the semilinear cap and volume constraint here. |
| Abraham–Nickl, [arXiv:1906.03486v4](https://arxiv.org/pdf/1906.03486v4), first 8 June 2019, v4 20 April 2020 | `literature-attested`: original Theorems 1–2 and statistical model give nonlinear statistical logarithmic Calderón rates. The full-boundary model and reference collar differ from this finite-energy cross experiment. |
| Bohr, [arXiv:2206.08177v1](https://arxiv.org/pdf/2206.08177v1), 16 June 2022 | `literature-attested`: original finite-parametric nonlinear efficiency for piecewise constant conductivities. Theorem 9.1 is an explicit fixed-input energy-design adaptation, not an invention of nonlinear parametric efficiency or the van Trees method. |
| DISJOINT §§19–22; CAP §§80–88 at the linked revision; the three owner proof files named in §1 | `repo-derived`: the exact physical branch, finite source synthesis and detuned rank antecedents; §§2–9 give the complete nonlinear proofs and the explicit kernel summation repair. No Lean certification or new literature priority is inferred. |

The supplied original 2026 texts by Daudé–Enciso–Helffer–Kamran–Nicoleau ([2606.29233v2](https://arxiv.org/pdf/2606.29233v2), 16 July 2026), Busch–Liimatainen–Uhlmann ([2610.19288v1](https://arxiv.org/pdf/2610.19288v1), 13 October 2026), and Cârstea–Oksanen ([2611.10537v1](https://arxiv.org/pdf/2611.10537v1), 7 November 2026) were checked for their stated scope: common-collar/spectral local-to-global assumptions, analytic-background linearized data, and a special full-boundary formalized result, respectively. None supplies the missing quantitative nonlinear upper in §10. These particular dates are from the supplied primary-source archive; the independent live version checks covered the five older arXiv records in the table.

The trureturing and Mathlib search found no PDE Calderón theorem implementing this transfer. The locally named Calderon files concern arithmetic congruences. The supplied finite Moore–Penrose and controllability Gramian modules supply linear Hilbert algebra with their existing upstream attribution; their local bytes match the supplied snapshots. The reviewer used those files and direct local Mathlib searches, without a Git operation or a build. The supplied owner evidence records the pinned Mathlib revision as `56a005855ea17e0b0958f73ec801ae140b0a1679`; the reviewer checked snapshot byte integrity and did not independently resolve that revision with Git.

The companion `exact_checks.py` checks the cut-off rotation Jacobian, its pointwise inverse and determinant, the pulled-back form, physical powers, finite optimal allocation, a noncommuting trace inequality, prior information, harmonic summability exponents, and source hashes. These finite exact identities supplement the infinite-dimensional proofs. They are not a numerical PDE validation or a Lean certificate. Standard finite-order Dirichlet regularity and Sobolev multiplication are used explicitly in §§2,4,6; the new paired theorem does not require Morrey's quantitative analytic boundary theorem. No original scanned Morrey proof was available in the supplied archive, and none is claimed to have been read here.

## 追加锚（本行以下为增补区）

## 12. Quadratic-drift Calderón acquisition and cross-boundary heat control

**theorem 12.1 (bounded-noise observation and energy transfer).** For the fixed nonlinear Calderón experiment of Theorem 9.1, independent additive quadratic acquisition drift leaves the leading minimax risk constant unchanged under signed-amplitude balance. Four queries per mode attain it. For the separate physical zero-net-mass heat experiment on a product cylinder, the cross-boundary impulse response is flat at zero. Its moment-constrained energy and observation risks below have exact variational constants and sharp short-time asymptotics.

**Proof.**

```text
DRIFT-ROBUST CALDERON ACQUISITION AND A STATICALLY MATCHED PDE/PORT SEPARATION
13 December 2026 (Asia/Singapore)

Author: Codex research worker. Ordinary proofs; no Lean or kernel claim.
Authoritative Theory pin: fdd18786774cd911508d2fc8365ad83199965346.
All original Theory files were read without modification. Source comparison
and the exact scope resolved are in Part V. Independent audits are audit.txt
and audit-drift.txt. replay.py checks finite identities and the asymptotics.

I. THE ORIGINAL NONLINEAR BOUNDARY EXPERIMENT WITH UNKNOWN QUADRATIC DRIFT

Retain the entire physical setup of CALDERON_NONLINEAR_ROTATIONAL_INSTABILITY
(NRI), Sections 2 and 8. In particular n>=3, d=n-1, B=B_R^n, Euclidean physical
boundary measure, the disjoint measured caps D,N and unmeasured cap K of (2.1),
r=4/(n-2), s>d/2+3, and the exact-volume local branch
  Delta w=lambda_0(w^(1+r)-w),
  w|boundary=1+h+u(h)chi_R, integral_B w^(2+r)=|B|,
with h real smooth, mean zero, supported in K, and small in H^s. The
coefficients of the physical divergence equation remain w^2 and w^(2+r).
No replacement by a conductivity with independently fixed mass is made.

Choose ONCE the finite real smooth independent controls h_1,...,h_m,
their weighted source normalization from NRI Section 8, the fixed genuine
nonzero detuning mu and smooth fixed unit-energy input f_0 supported in D,
and the output Hilbert space H of mean-zero H^(1/2) traces supported in N.
All are fixed as precision increases. With h_theta=sum theta_j h_j, define
  <F(theta),g>_H=<[Lambda_{mu,h_theta}-Lambda_{mu,0}]f_0,g>.
Then F is C^2 locally, F(0)=0, A=DF(0), and D_0=A^*A is positive definite,
by the retained full-rank construction of NRI Section 8. Write
  S=tr(D_0^(-1/2)), Q=E/sigma^2.
The coefficient loss is ||theta_hat-theta||^2 in the original normalization.

Theorem A (exact local constant with independent additive quadratic drift).
At completed quasistatic acquisition labels tau_i in a fixed lab interval,
observe
  Y_i=c_i<F(theta),g_i>_H+b_0+b_1 tau_i+b_2 tau_i^2+sigma xi_i,       (A1)
where the known background has been subtracted, ||g_i||_H<=1, xi_i are fresh
independent standard real Gaussians, and sum c_i^2<=E pathwise. The additive
drift is independent of the chosen signed amplitude and output test. The
unknown theta and the single drift polynomial are fixed before any private
seed. Allow arbitrary predictable, privately randomized finite protocols
and almost surely finite stopping, with increasing acquisition labels.
One may additionally require sum c_i=0 on every completed run.

If rho->0 and Q rho^2->infinity, the minimax squared coefficient risk over
||theta||<=rho and all real b_0,b_1,b_2 is
             (sigma^2/E) S^2 (1+o(1)).                             (A2)
Exactly 4m deterministic acquisitions attain this asymptotic formula.

Proof. Diagonalize D_0 e_j=s_j^2 e_j in an orthonormal coefficient basis,
s_j>0. Put v_j=Ae_j/s_j; these are actual orthonormal output tests in H.
Set E_j=E/(S s_j), so sum E_j=E. In the j-th block choose four equally
spaced labels, with different blocks disjoint and chronologically ordered.
Use the same output v_j in its block and amplitudes sqrt(E_j) times
       lambda=(-1,3,-3,1)/sqrt(20).
The vector lambda has squared norm one and annihilates any quadratic on
these four labels, including a nonzero block offset. It also sums to zero.
The contrast Z_j=sum_l lambda_l Y_{jl} therefore has EXACT law
       Z_j=sqrt(E_j)<F(theta),v_j>+sigma z_j,                        (A3)
where z_j are independent standard Gaussians. Both total energy and signed
amplitude balance hold exactly. No Taylor approximation removed the drift.

In coordinates theta_j=<theta,e_j>, form X_j=Z_j/(sqrt(E_j)s_j).
Its exact mean G_j(theta)=<F(theta),v_j>/s_j satisfies DG(0)=I, and its noise
covariance is diagonal with entries S/(Q s_j). Its trace is S^2/Q. On B_2rho,
||DG-I||<=C rho. Thus G is one-to-one there with inverse Lipschitz constant
at most (1-C rho)^(-1). If theta in B_rho and ||noise||<=rho/4, contraction
solves G(theta')=X inside B_2rho. Use that inverse when X is in the open set
G(B_2rho), and zero otherwise. The good-event squared error is at most
(1-C rho)^(-2)||noise||^2. Else it is at most 9rho^2. Fixed-dimensional
Gaussian tails give an upper bound
       (1-C rho)^(-2)S^2/Q+C rho^2 exp(-c Q rho^2)=S^2/Q(1+o(1)).
This is uniform in the unrestricted drift, which vanished in (A3).

For completeness, the lower bound retains the original adaptive argument.
Restrict to the valid zero-drift subexperiment b=0. For a unit output g,
z=DF(theta)^*g satisfies z^T D_0^(-1)z<= (1+O(rho))^2. Conditional Gaussian
scores, martingale orthogonality and the energy budget imply
 tr(D_0^(-1) E_pi I(theta)) <= (1+O(rho))^2 Q.
Choose a product cosine-squared prior in the cube |theta_j|<=rho/sqrt(m),
independent of the seed. Its information is (pi^2 m/rho^2)I. Integration by
parts and covariance Cauchy--Schwarz give risk>=tr J^(-1), where
J=E_pi I+I_pi. Hilbert--Schmidt Cauchy--Schwarz gives
 S^2 <= tr J^(-1) tr(D_0^(-1)J).
Consequently the risk is at least
 S^2/[(1+O(rho))^2 Q+(pi^2 m/rho^2)tr D_0^(-1)] = S^2/Q(1+o(1)).
For finite stopping use increasing finite transcript sigma fields and the
bounded score quadratic variation. Parameter-independent seeds have zero
score. This lower bound holds for the larger unbalanced zero-drift class,
hence for the balanced drift class as well. All priors are pre-seed. QED.

For actual boundary-trace L2 loss let W_ij=integral h_i h_j dS and
D_b=W^(-1/2)D_0 W^(-1/2). Reparameterize by beta=W^(1/2)theta and REOPTIMIZE
the preceding design for D_b. The leading risk is
 (sigma^2/E)(tr D_b^(-1/2))^2; for the metric scalar eta^r multiply by r^2.
Indeed D_beta eta at zero is an L2 isometry, while its derivative error is
O(rho). The Hilbert-valued score covariance lower bound has cross matrix
E_pi D_beta eta=H_0+O(rho), giving (1-O(rho))tr J^(-1). This covers arbitrary
boundary-valued estimators, not just estimators constrained to the branch.

If energy is actual positive interior Dirichlet energy, normalize f_0 at
the reference solution and recompute D_0 in those units. The true input
energy is c_i^2(1+O(rho)) uniformly. The safe allocation E/(1+C rho) and
the corresponding lower comparison leave (A2) unchanged at leading order.
Smooth approximations to v_j in H retain the same limit as in NRI Section 9.

The times in A1 label settled elliptic acquisitions: no transient settling
time, slew bound or cap |c_i|<=1 has been assumed. Sum c_i=0 is signed
Dirichlet source balance; it is NOT a proof of zero physical injected heat
mass. The latter issue is addressed with genuine flux controls below.

II. TRUE BOUNDARY HEAT CONTROL, WITH FIXED COEFFICIENTS

Let X be a smooth closed connected (n-1)-manifold of volume one, n>=3,
and Omega=[0,L] x X with its smooth product metric. Fix L,kappa,c>0 once
and for all. The conductivity is kappa, heat capacity density is c, and
the measured boundary components are {0}xX and {L}xX. Constant transverse
flux and temperature profiles are real physical boundary modes. From rest,
  c u_t=kappa Delta u,
  -kappa u_x(0,t)=q(t),  kappa u_x(L,t)=0.                          (B1)
These signs give positive inward influx q at the left end. Transverse
constancy reduces (B1) exactly to an interval; no dimension limit is taken.
Let the output be u(L,t). Write a=kappa/c and A_0=c L^2/(4kappa).

The causal input-output kernel is
 k(t)=1/(cL)[1+2 sum_{j>=1}(-1)^j exp(-a(j pi/L)^2 t)]
     =1/sqrt(pi kappa c t) sum_{z in Z} exp(-(z+1/2)^2 L^2/(a t)).  (B2)
In particular, with C_0=2/sqrt(pi kappa c),
 k(t)=C_0 t^(-1/2) exp(-A_0/t)[1+O(exp(-8A_0/t))].                 (B3)
The error and its fixed finite derivatives have the analogous exponential
bounds. Extend k by k(0)=0; it is smooth and flat at zero and positive
for t>0.

Proof of (B2). In the state inner product integral_0^L c uv, the normalized
Neumann modes are phi_0=1/sqrt(cL), phi_j=sqrt(2/(cL))cos(j pi x/L).
Testing B1 gives alpha_j'+a(j pi/L)^2 alpha_j=q phi_j(0). Products
phi_j(0)phi_j(L) give the first sum. Poisson summation for the Gaussian
gives the second. Its two shortest terms z=0,-1 give (B3); the next squared
distance differs by 2L^2/a=8A_0. This also proves flatness and positivity.
For smooth q the expansion gives u(L,T)=integral_0^T k(T-t)q(t)dt.
Since k is smooth at zero, this terminal functional extends boundedly to
L2(0,T). The usual weak boundary-flux solution has this same extension;
one can also construct it from the modes, since sum_{j>=1}1/j^2<infinity.

For a fixed integer p>=0 let P_{p,T} be L2(0,T) orthogonal projection onto
polynomials of degree at most p, and set
       psi=(I-P_{p,T})k,   W_p(T)=integral_0^T psi(t)^2 dt.          (B4)

Theorem B (attained minimum effort and its sharp small-time coefficient).
For controls satisfying
 integral_0^T (T-t)^j q(t)dt=0, j=0,...,p,                         (B5)
the minimum L2 boundary-flux effort for terminal output u(L,T)=y is
          E_min(y,T)=y^2/W_p(T),                                 (B6)
attained by q(t)=y psi(T-t)/W_p(T). For fixed p and fixed physical
coefficients, as T decreases to zero,
 W_p(T)= [8T/(pi c^2 L^2)] exp(-c L^2/(2kappa T))
   x [1-(1/2+2(p+1)^2)T/A_0+O(T^2)].                            (B7)
In particular quadratic drift projection p=2 gives correction
          1-74kappa T/(c L^2)+O(T^2).

Proof. On the closed subspace B5, reversal in time identifies the terminal
functional with inner product against psi. It has squared norm W_p>0:
k cannot be a polynomial because it is flat at zero and positive elsewhere.
Cauchy--Schwarz proves (B6), and the displayed q is in the subspace and
attains equality. Integrating B1 gives
 c integral_Omega [u(T)-u(0)]=integral_0^T q(t)dt=0.
Thus B5 includes exact zero NET PHYSICAL MASS injection, not just an
algebraic constraint on a Dirichlet trace. For linear temperature
perturbations this is exact. For any fixed horizon, sufficiently small
scaled controls about a positive equilibrium keep absolute temperature
positive; the linear effort coefficient remains the same.

Here is a proof including the first correction in B7. Put z=A_0/T,
K_T=C_0 T^(-1/2)e^(-z), and work on s in [0,1]. Up to errors smaller than
any fixed power of 1/z, k(Ts)/K_T=s^(-1/2)e^(-z(1/s-1)). Define
 H_{ij}=1/(i+j+1), i,j=0,...,p,
 v_j=integral_0^1 s^j k(Ts)/K_T ds.
Substitute x=z(1/s-1) to obtain
 v_j=z^(-1) integral_0^infinity e^(-x)(1+x/z)^(-j-3/2)dx
     =z^(-1)[1-(j+3/2)/z+O(z^(-2))].
The unprojected squared norm is
 integral_0^1 [k(Ts)/K_T]^2ds
  =(2z)^(-1) integral_0^infinity e^(-x)(1+x/(2z))^(-1)dx
  =(2z)^(-1)[1-1/(2z)+O(z^(-2))].
Projection subtracts v^T H^(-1)v. The identity
             1^T H^(-1)1=(p+1)^2                                (B8)
follows by evaluating the reproducing kernel of polynomials at s=1:
the orthonormal shifted Legendre polynomials have squared endpoint values
2j+1, whose sum is (p+1)^2. Alternatively, inversion of the rational Hilbert
matrix proves each fixed-p instance. Therefore
 W_p=T K_T^2/(2z)[1-(1/2+2(p+1)^2)/z+O(z^(-2))].
Since C_0^2/(2A_0)=8/(pi c^2 L^2), this is B7. All remainders follow by
Taylor expansion under the exponentially decaying x integrals, splitting
at x=z/2 if needed. Fixed p, not a growing degree, is essential. QED.

III. PHYSICAL FINITE-ENERGY SOURCE DATA, UNKNOWN DRIFT AND CAUSAL SAMPLING

An impulse response by itself should not be described as a finite-L2 flux
experiment. Instead prescribe the literal balanced step
 a_T(t)=1 on (0,T/2), -1 on (T/2,T),
 q_theta(t)=theta a_T(t).                                        (C1)
The source effort is exactly theta^2 T and the injected net mass is zero.
The physical coefficients remain the fixed L,kappa,c. Theta is a source
amplitude, not an unknown conductivity or conformal metric. Put
 H(t)=integral_0^t k(r)dr, H(t)=0 for t<=0,
 g_T(t)=H(t)-2H(t-T/2), 0<=t<=T.                                 (C2)
Then the actual right-boundary temperature is theta g_T(t).

Fix p>=0. Add a single independent, unrestricted polynomial calibration
drift b(t) of degree at most p, fixed jointly with theta before the seed.
Define
 r_p(T)=inf_{b in polynomials_<=p}||g_T-b||_infinity,
 V_p(T)=||(I-P_{p,T})g_T||_2^2.                                 (C3)

Theorem C (two exact observation risks and a matched short-time law).
(i) In the whole-record experiment Y(t)=theta g_T(t)+b(t)+e(t),
|theta|<=rho, e one Borel curve with ||e||_infinity<=delta fixed before
the private seed, the minimax expected absolute error is exactly
                  min(rho, delta/r_p(T)).                        (C4)
It is attained by at most p+2 deterministic distinct ages, and is a lower
bound for every privately randomized causal sampling protocol, even one
allowed the whole record. Repeating an age reads the same error value.

(ii) In the different, continuous Gaussian experiment
 dY(t)=[theta g_T(t)+b(t)]dt+sigma dB(t),                          (C5)
with theta,b unrestricted real, exact whole-record minimax MSE is
                  sigma^2/V_p(T).                              (C6)
With |theta|<=rho this remains asymptotically the minimax risk whenever
rho^2 V_p(T)/sigma^2 tends to infinity. This is white noise in physical
time; it is not arbitrarily many independent fixed-variance point samples.

(iii) For fixed p, as T decreases to zero,
 H(T)=(C_0/A_0)T^(3/2)e^(-A_0/T)[1-3T/(2A_0)+O(T^2)],
 g_T(T)=H(T)[1+O(e^(-A_0/T))],
 r_p(T)=(1/2+o(1))g_T(T),                                      (C7)
 V_p(T)=[128kappa^2 T^5/(pi c^4 L^6)]e^(-cL^2/(2kappa T))
   x [1-(11/2+2(p+1)^2)T/A_0+O(T^2)].                           (C8)
For p=2 the correction is 1-94kappa T/(cL^2)+O(T^2).

Proof of (i). A best uniform polynomial b_* exists by finite-dimensional
compactness of bounded minimizing sequences. For any continuous nonpolynomial
f, its residual f-b_* has p+2 alternating extremal points. To see necessity,
if the compact extremal sets have at most p sign changes in order, put one
simple root in each gap. A polynomial with those roots, of degree<=p,
has the sign of the residual on its extremal sets; a sufficiently small
multiple decreases the uniform error, a contradiction. Sufficiency follows
from the p+1 forced zeros of the difference of two purported better
approximants. Thus choose ordered t_0<...<t_{p+1} with alternating residual
values +/-r_p. Barycentric weights proportional to
1/product_{l!=i}(t_i-t_l), with sign chosen and absolute sum normalized to
one, annihilate t^j for j<=p and have sum_i lambda_i g_T(t_i)=r_p.
The estimate sum lambda_i Y(t_i)/r_p has absolute error<=delta/r_p.
Clip to [-rho,rho]; the zero estimate also has error<=rho. Choose the better.

For the lower set h=min(rho,delta/r_p). The two deterministic environments
 theta_+=h, b_+=-h b_*, e_+=-h(g_T-b_*),
 theta_-=-h,b_-= h b_*, e_-= h(g_T-b_*)
are admissible and give the identical zero curve at EVERY age. They are
chosen before the seed. Coupling that seed gives identical entire causal
transcripts, including stopping. The triangle inequality gives worst-case
expected error>=h. This proves C4 with all the claimed quantifiers.

For small T, g_T is nonpolynomial. For other T it is also nonpolynomial:
near zero it agrees with flat, strictly positive H, which a polynomial
cannot do. Thus r_p,V_p are strictly positive.

Proof of (ii). Let psi_T=(I-P)g_T. The statistic
 theta_hat=integral psi_T dY/V_p
is drift-free and has variance sigma^2/V_p. For the lower restrict to the
valid nuisance subfamily b_theta=-theta P g_T, fixed before the noise and
seed. The whole experiment is then the scalar Gaussian shift with signal
theta psi_T. A Gaussian prior with variance v gives posterior variance
(v^(-1)+V_p/sigma^2)^(-1). Let v tend to infinity. Data processing covers
every causal use of the record. On [-rho,rho] a cosine-squared prior gives
the lower bound [V_p/sigma^2+pi^2/rho^2]^(-1), while clipping the displayed
estimator gives the upper. This proves the asymptotic statement too.

Proof of (iii). The substitution used in B7 gives
 H(t)=(C_0/A_0)t^(3/2)e^(-A_0/t)[1-3t/(2A_0)+O(t^2)].
The balanced-source correction is uniformly bounded by 2H(T/2), which is
O(e^(-A_0/T))H(T). Hence it affects no algebraic term in the expansions
of the norm or its finite-dimensional projection.

For completeness the uniform-error limit C7 does not assume a formula for
the best polynomial. For small T, k(t)>0 and k(t) is increasing; this
follows directly from B3 and its derivative bound. Then
g_T'(t)=k(t)-2k(t-T/2)>0: the ratio of the subtracted term to the first is
uniformly O(e^(-A_0/T)) for T/2<=t<=T. Thus the constant g_T(T)/2 gives
r_p<=g_T(T)/2. Normalize f_T(s)=g_T(Ts)/g_T(T). For z=A_0/T set
s_z=1-z^(-1/2). Then f_T(1)=1 and f_T(s_z)->0. A normalized best polynomial
q_T has sup norm<=3/2 by the preceding upper bound. For fixed p, norm
equivalence on this polynomial space bounds ||q_T'||_infinity by a constant
depending only on p. Therefore q_T(1)-q_T(s_z)=o(1). Comparing the errors at
these two points yields 1<=2r_p/g_T(T)+o(1), which proves C7.

The raw squared norm of H follows from integrating its expansion:
 integral_0^T H(t)^2dt
 =C_0^2 T^5/(2A_0^3)e^(-2A_0/T)[1-11T/(2A_0)+O(T^2)].
The same normalized moment calculation as B8 subtracts relative
2(p+1)^2 T/A_0 at first order. Since C_0^2/(2A_0^3)=
128kappa^2/(pi c^4 L^6), this gives C8. QED.

For |theta| bounded, a fixed positive initial equilibrium makes this source
family positive for all sufficiently small T. Indeed the absolute
perturbation is bounded by rho integral_0^T k_00(t)dt=O(rho sqrt(T)), where
k_00(t)~1/sqrt(pi kappa c t). The drift is a recorder error and does not
enter the physical heat state. Mass balance applies to the perturbation.

IV. AN EXACT STATIC MATCH WITH A TWO-NODE POSITIVE NETWORK

Use two vertices with equal capacities m=cL/2 and one conductance
gamma=kappa/L. Both are strictly positive and independent of T. Apply a
flux q at vertex zero and observe temperature at vertex one. This network
has total capacity cL, exactly the cylinder's capacity (|X|=1). For static
boundary potentials (v_0,v_1), both its energy and the cylinder's energy
on the transversely constant boundary subspace equal
                  (kappa/L)(v_1-v_0)^2.
Their static two-port DN maps are therefore IDENTICAL:
        (kappa/L) [[1,-1],[-1,1]].                                (D1)
The PDE extension is literally linear in x, so D1 is an exact boundary
calculation, not a fitted response. This is an exact two-port restriction
of the PDE DN map, not equality of its infinite-dimensional full map.

The network's nonzero relaxation rate and cross kernel are
 lambda=4kappa/(c L^2)=1/A_0,
 K_G(t)=(1/(cL))(1-e^(-lambda t)).                                (D2)
Both kernels have the SAME stationary limit 1/(cL). Nevertheless for
quadratic projection,
 W_2^G(T)=||(I-P_{2,T})K_G||_2^2
         =lambda^6 T^7/(100800 c^2 L^2)(1+O(T)).                  (D3)
Indeed its first surviving Taylor coefficient is lambda^3/(6cL), and
the squared distance of s^3 from degree<=2 polynomials on [0,1] is 1/2800.
By B7,
             W_2^PDE(T)/W_2^G(T) ->0
faster than every fixed positive power of T. The minimum efforts for the
same nonzero target have the inverse ratio. Static port DN, total capacity,
stationary residue, positivity and fixed coefficients do NOT determine
the drift-projected short-time boundary control energy.

The actual balanced source C1 also separates physically from the network.
By D2 its network output satisfies uniformly on s in [0,1]
 g_T^G(Ts)=lambda T^2/(2cL)
       x [s^2-2(s-1/2)_+^2]+O(T^3).                              (D4)
The bracket is not any global polynomial: its second derivative jumps at
1/2. Consequently its L2 and uniform distances from every fixed-degree
polynomial space are strictly positive. For p=2 its squared L2 distance is
1/1280. Hence
 V_2^G(T)=lambda^2 T^5/(5120 c^2 L^2)(1+O(T)),                     (D5)
while C8 has an additional exponential loss. C4--C6 apply to both physical
experiments, so this is also a separation of attainable unknown-drift
source-estimation risks; it is not merely a difference of formal Taylor
jets. For the bounded-error comparison take delta small enough relative
to rho r_p^PDE to avoid the explicitly stated saturation in C4.

More generally a fixed finite network has an analytic heat kernel at zero.
If n_0>p is the first surviving Taylor degree of a nonconstant scalar
kernel, its projected Gram is a positive constant times T^(2n_0+1).
It cannot equal the flat positive k in B2 on any open positive-time
interval: real analytic continuation would give equality down to zero,
forcing every Taylor coefficient and then the network kernel to vanish.
This makes no claim against a growing discretization with resolution
depending on T, or the prepared invariant-subspace PDE realizations in
the published four-vertex manuscript. Those are different quantifiers.

V. SOURCE COMPARISON, ATTRIBUTION, AND THE RESOLVED QUESTION

1. NRI Sections 8--9 already prove nonlinear finite-family efficiency and
the raw energy Gram. Theorem A retains that Gram and the physical metric,
frequency, source family and smooth input; its addition is exact rejection
of an unrestricted independent quadratic recorder drift with four signed
acquisitions per mode, including its all-adaptive lower bound and the same
leading coefficient. The nulling weights are the classical third finite
difference; van Trees, singular-value allocation, and nonlinear inversion
are antecedents, not inventions claimed here. This does not solve a
mass-coupled drift constraint from the four-vertex model.

2. ZERO_NET_CONTROL_AND_HEAT_SPECTRAL_INVERSION Section 2 already proves
the centered collocated bounded-port Gramian and exact spectral inversion;
its Section 8 explicitly notes the missing admissibility for continuum
boundary distributions. Theorem B supplies a direct cross-boundary PDE
calculation, not an application of the positive collocated square-root
inversion. Its moment projection/duality algebra is standard. B7, C7--C8
and the statically matched D1--D5 resolve the concrete time/energy/noise
separation with fixed physical coefficients and physical mass balance.
The two kernels W_p and V_p are intentionally distinct: one is a terminal
control functional and the other a finite-source observation. No false
identification of their units or source energy is made.

3. FOUR_VERTEX_BOUNDARY_CONTROL_MASS_WINDOWS Sections 2--5 concern actual
positive native endpoints, bounded single-curve errors, quadratic drift
and T^3/T^4 regimes. Section 6 embeds its PREPARED initial-state family in
a positive metric graph and adds a known subtractable smooth zero-mass
drive. It explicitly disclaims arbitrary PDE initial data and interval
null-control costs. D1--D5 do not refute that exact prepared-family lift;
they show why a static two-port reduction cannot preserve unrestricted
true boundary transient energies. No new finite-T four-vertex optimum or
mass-window theorem is claimed.

4. Original Calderon anchor read: Daude--Kamran--Nicoleau,
Non-uniqueness results for the anisotropic Calderon problem with data
measured on disjoint sets, arXiv:1701.09056v2, especially (1.1), the
conformal gauge in Section 2 and Section 5, Q5(1)--(2), original PDF pages
2,9--13,22. The cylinder is within its smooth compact disconnected-boundary
geometric setting. Our PDE/network comparison is not two smooth metrics
with identical full DN maps and is NOT a resolution of connected-boundary
Q5(1), or a new cylinder nonuniqueness theorem. Theorem A uses the existing
ball branch and preserves its actual tied conductivity/mass equation.

5. Relevant finite-measurement sources were checked locally against their
primary text. Alberti--Sanna--Santacesaria, Inverse Problems with a Single
Random Experiment, arXiv:2612.13517v1 (8 December 2026), Sections 1.1/1.4,
Theorems 3.1--3.2, 5.4--5.5, Proposition 6.7 and Theorem A.4 already give
one random current/heat input and finite recorder uniqueness and compact
stability for their finite-dimensional smooth conductivity classes.
Section 1.4 explicitly describes stability constants as qualitative.
Theorem A neither claims one-current recovery as new nor transfers their
full-boundary coefficient theorem to disjoint caps. D1--D5 concern a fixed
source-amplitude experiment and a quantitative small-time obstruction,
not absence of qualitative uniqueness at fixed T. Bastian Harrach,
arXiv:2612.09272v1, Lemmas 1/3 and Theorem 1/Corollary 1 already supply
the generic-one-current rank principle and piecewise-polynomial local
access results. APSS arXiv:2608.14324v2's older single-current question
is historical context, not a currently unsolved qualitative target.

6. Exponential off-diagonal heat propagation, Gaussian projection,
Chebyshev alternation and polynomial moment nulling are classical tools.
No global publication-priority claim is made for their combination here.
The bounded local source comparison checks nonduplication against the
pinned named volumes; it is not an exhaustive literature search. Exact
primary files/hashes and read locators are recorded by replay.py in
verification.json. No live source-version update is asserted.

Resolved: the original fixed-family nonlinear leading risk survives unknown
independent quadratic drift at finite acquisition cost; and a literal
fixed-coefficient smooth boundary PDE with exact zero-net flux has matched
attainable short-time effort/noise constants physically separated from a
positive finite port model with the same static two-port DN, total capacity
and stationary residue. The global nonlinear Calderon upper bound, moving
families, original mass-coupled drift risk and Q5 remain open.
```

$\square$

## 13. Scope of this addition

The dynamic comparison concerns a separate product-cylinder experiment. A statically matched finite port model and the cylinder have different short-time response orders.

## 追加锚（本行以下为增补区）
