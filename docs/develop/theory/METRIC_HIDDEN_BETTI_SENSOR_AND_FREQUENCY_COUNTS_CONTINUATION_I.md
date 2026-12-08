# Sharp sensor and frequency counts for Betti recovery on metric graphs, continuation I

> **Permanent source contract.** This volume uses the local Theory
> new-volume format and the atomizer <code>generic-v1</code>. Claim
> addresses are determined from manuscript bytes. Once published, the
> introductory text and existing claims remain unchanged; corrections
> and additions belong after the final append anchor. This manuscript
> is reference input, not a formalization ledger. Its ordinary analytic
> proofs have not been verified by the Lean kernel; formal coverage is
> determined by the main repository's verified declarations.

This volume continues [§64 of the original volume](METRIC_HIDDEN_BETTI_SENSOR_AND_FREQUENCY_COUNTS.md#64-exact-finite-age-one-port-aliases-on-a-common-physical-metric-star),
merged at Theory commit
<code>c336e667e393eeeb36774a72297f92e44f579c3c</code>.
The physical definitions and recovery boundaries of
[§63](METRIC_HIDDEN_BETTI_SENSOR_AND_FREQUENCY_COUNTS.md#63-physical-heat-recovery-on-a-fixed-metric-graph-with-finite-robin-grounds)
were checked at the antecedent pin
<code>2a7dc0efbbdac101344b051f97e7da7bd1f851d3</code>.
Numbering continues with §65; no predecessor text or attribution is
replaced.

## 65. Full finite partial-port heat aliases and complementary fixed-interval recovery

This section extends the existential one-port result of §64 to every
prescribed finite full $p\times p$ heat experiment, with a prescribed
named-port impedance target. The new ingredient is independence of
distributed-edge derivative rows, proved using distinct travel lengths
and an absolutely convergent Bromwich integral. The graph is selected
after the finite experimental design and then kept fixed. Theorem 65.7
also proves local two-age recovery on an already fixed interval.
These results refine the unresolved quantifiers in §63.7 without
changing Theorems 63.2, 63.6 or 64.1.

### 65.1. Physical normalization and the exact alias statement

Use the dynamic-mass model of (63.1)–(63.3). For a finite connected
labelled compact metric graph with positive lengths $\ell_e$,
conductivities $c_e$, densities $\rho_e$ and vertex masses $m_v$, set

$$
\begin{aligned}
\mathcal H&=\bigoplus_eL^2((0,\ell_e),\rho_e\,dx)\oplus\mathbb R^V,\\
\|u\|_{\mathcal H}^2
 &=\sum_e\int_0^{\ell_e}\rho_e|u_e|^2\,dx+\sum_vm_v|u_v|^2,\\
\mathfrak q_g[u]
 &=\sum_e\int_0^{\ell_e}c_e|u'_e|^2\,dx+\sum_vg_v|u_v|^2 .
\end{aligned}
\tag{65.1}
$$

The form domain comprises edgewise $H^1$ functions whose traces at
each vertex equal that vertex coordinate. Write $A_g$ for its
nonnegative self-adjoint generator, and $b_v$ for the vector with
vertex coordinate $1/m_v$ at $v$ and zero elsewhere. In physical,
unrenormalized current-to-temperature units,

$$
\begin{aligned}
K_g(t;v,w)&=\langle b_v,e^{-tA_g}b_w\rangle,\\
Z_g(s;v,w)&=\langle b_v,(A_g+s)^{-1}b_w\rangle
           =\int_0^\infty e^{-st}K_g(t;v,w)\,dt .
\end{aligned}
\tag{65.2}
$$

The integral holds for $\operatorname{Re}s>0$, and at $s=0$ when
there is a positive spectral gap. The finite vertex matrix used below
is an exact frequency-domain elimination of the interval equations;
its inverse is $Z_g(s)$, not a finite-dimensional heat semigroup.
Every interval mode remains present in $K_g$.

**Theorem 65.1 (Full finite heat matrices with a changing named impedance).**
For every $p,m\ge1$, every list of distinct ages
$t_1,\ldots,t_m>0$, every named port index $r_\star\in\{1,\ldots,p\}$
and every shift $s_\star\ge0$, there exist a single positive physical
tree $\mathcal G$, a base vector $h^0\in(1,2)^n$, and $\eta>0$,
where

$$
d_p=\frac{p(p+1)}2,\qquad M=md_p,\qquad n=M+1,
\tag{65.3}
$$

with the following properties. The tree has a hub $c$, observed
degree-one vertices $v_1,\ldots,v_p$, and hidden degree-one vertices
$w_1,\ldots,w_n$. Its edges $cv_r$ have length $L_r=3^{r-1}$ and
conductivity and density one. Its edges $cw_j$ have length one
and conductivity and density equal to one fixed number
$\varepsilon>0$. Every vertex mass is one. Every core ground,
at $c,v_1,\ldots,v_p$, is one. Only the hidden grounds
$h_j=g_{w_j}$ vary.
There is a real analytic curve
$h:(-\eta,\eta)\to(1,2)^n$, with $h(0)=h^0$, such that

$$
\begin{aligned}
K_{h(z)}(t_i)\big|_{P\times P}
 &=K_{h^0}(t_i)\big|_{P\times P}
 &&(i=1,\ldots,m),\\
Z_{h(z)}(s_\star;v_{r_\star},v_{r_\star})
 &=Z_{h^0}(s_\star;v_{r_\star},v_{r_\star})+z,
 &&|z|<\eta,
\end{aligned}
\qquad P=\{v_1,\ldots,v_p\}.
\tag{65.4}
$$

The upper-triangle heat map $F:(1,2)^n\to\mathbb R^M$ has rank $M$
near $h^0$, and the joint map $(F,q)$, with
$q(h)=Z_h(s_\star;v_{r_\star},v_{r_\star})$, has an invertible
Jacobian there. Shrinking $\eta$ keeps the curve in that neighborhood.
The topology, labels, lengths, conductivities, densities, dynamic
masses, core grounds and port set are literally identical along the
curve. All grounds remain finite and positive, and the total physical
heat capacity is the fixed number

$$
p+1+n+\sum_{r=1}^pL_r+n\varepsilon .
\tag{65.5}
$$

The quantifiers are
$\forall(p,m,\mathbf t,r_\star,s_\star)\ \exists(\mathcal G,h^0,\eta,h)$.
In particular $\varepsilon$ and the base grounds may depend on the
design. The theorem does not assert the alias for every preassigned
graph or for every age list on a single graph chosen in advance.

We prove the theorem in §§65.2–65.5.

### 65.2. Exact core transfers and short-support independence

For an interval of length $L$ with conductivity and density one, put

$$
H_L(s)=\sqrt s\,\coth(L\sqrt s),\qquad
J_L(s)=\sqrt s\,\operatorname{csch}(L\sqrt s),\qquad
D_L(s)=
\begin{pmatrix}H_L(s)&-J_L(s)\\-J_L(s)&H_L(s)\end{pmatrix}.
\tag{65.6}
$$

Use the square root with positive real part on $\operatorname{Re}s>0$;
at zero $H_L(0)=J_L(0)=1/L$. Solving $-u''+su=0$ with the
endpoint temperatures prescribed gives precisely this conormal
matrix. Multiplying both conductivity and density by $\varepsilon$
multiplies $D_L$ by $\varepsilon$. With unit vertex masses, exact
assembly gives

$$
N_g(s)=sI+\operatorname{diag}(g)+
             \sum_e\iota_e^*D_e(s)\iota_e,\qquad Z_g(s)=N_g(s)^{-1},
\tag{65.7}
$$

where $\iota_e$ takes the two endpoint values. For endpoint data $x$,
the edge energy identity is

$$
x^*D_e(s)x=\int_e c_e|u'_e|^2\,dx+s\int_e\rho_e|u_e|^2\,dx.
\tag{65.8}
$$

Consequently $\operatorname{Re}D_e(s)\succeq0$ and, on
$\operatorname{Re}s=\sigma>0$ with nonnegative real grounds,
$\operatorname{Re}N_g(s)\succeq\sigma I$ and
$\|N_g(s)^{-1}\|\le\sigma^{-1}$. Here real part of a matrix means
its Hermitian real part. Also $\operatorname{Re}H_L(s)\ge0$.

Take the core star $C$ consisting of $c,v_1,\ldots,v_p$ and the arms
$cv_r$ in Theorem 65.1, with every core ground one. Write $Z^C,K_C$
for its physical responses and define

$$
\begin{aligned}
P_r(s)&=s+1+H_{L_r}(s),\\
d(s)&=s+1+\sum_rH_{L_r}(s)-\sum_r\frac{J_{L_r}(s)^2}{P_r(s)},\\
Z^C(s;v_r,c)&=\frac{J_{L_r}(s)}{P_r(s)d(s)},\\
A_{rq}(s)&=J_1(s)^2 Z^C(s;v_r,c)Z^C(s;v_q,c),\quad r\le q.
\end{aligned}
\tag{65.9}
$$

The third identity is exact Schur inversion. It is strictly positive
for real $s\ge0$: $J_{L_r}>0$, $P_r>0$ and the positive definite
core current matrix has positive Schur complement $d$. As
$s\to+\infty$,

$$
\begin{aligned}
J_L(s)&=2s^{1/2}e^{-L\sqrt s}(1+o(1)),\\
P_r(s)&=s(1+O(s^{-1/2})),\qquad d(s)=s(1+O(s^{-1/2})),\\
Z^C(s;v_r,c)&=2s^{-3/2}e^{-L_r\sqrt s}(1+o(1)),\\
A_{rq}(s)&=16s^{-2}e^{-D_{rq}\sqrt s}(1+o(1)),\qquad
D_{rq}=2+L_r+L_q .
\end{aligned}
\tag{65.10}
$$

The numbers $D_{rq}$ for $r\le q$ are pairwise distinct. Indeed
$3^{r-1}+3^{q-1}$ has either two ternary digits equal to one or
one digit equal to two, with no carries. The uniqueness of ternary
expansion identifies the unordered pair.

**Lemma 65.2 (Independence on every initial time interval).**
There exist continuous integrable causal kernels $a_{rq}$ with
Laplace transforms $A_{rq}$. For every $\delta>0$, their restrictions
to $(0,\delta)$ are linearly independent, including modulo
almost-everywhere equality.

*Proof.* First realize $J_1$ by the actual interval heat equation.
Its inverse kernel is

$$
\begin{aligned}
j(t)&=2\pi^2\sum_{k=1}^\infty(-1)^{k+1}k^2e^{-\pi^2k^2t}\\
&=\sum_{\ell=0}^\infty
\left(\frac{(2\ell+1)^2}{2\sqrt\pi\,t^{5/2}}
             -\frac1{\sqrt\pi\,t^{3/2}}\right)
                    e^{-(2\ell+1)^2/(4t)},\qquad t>0 .
\end{aligned}
\tag{65.11}
$$

The first line follows by differentiating the unit-interval Dirichlet
heat kernel
$2\sum_{k\ge1}\sin(k\pi x)\sin(k\pi y)e^{-\pi^2k^2t}$
at $y=0$, then taking the opposite-end outward flux
$-\partial_x$ at $x=1$. This is the response to boundary temperature
at one end, observed as outward heat flux at the other.
The interval image formula gives the second line. Equivalently,
expand
$J_1(s)=2\sqrt s\sum_{\ell\ge0}e^{-(2\ell+1)\sqrt s}$
and differentiate in $a$ the elementary transform pair

$$
\mathcal L^{-1}[e^{-a\sqrt s}](t)
  =\frac{a}{2\sqrt\pi\,t^{3/2}}e^{-a^2/(4t)} .
\tag{65.12}
$$

Both series in (65.11) converge locally normally for $t>0$.
The image series is
$O(t^{-5/2}e^{-1/(4t)})$ near zero, whereas the eigenfunction
series decays exponentially at infinity. Thus $j$ extends
continuously by $j(0)=0$ and belongs to $L^1\cap L^\infty$.
Its Laplace transform is $J_1$: for a smooth causal boundary
temperature, Laplace transformation of the interval heat equation
solves $-u''+su=0$, $u(0)=1$, $u(1)=0$, whose opposite-end
flux is $\sqrt s/\sinh\sqrt s$. The kernel representation gives
the same transfer. This argument avoids termwise integration of
the alternating eigenfunction series at zero.

Put $R_r(t)=K_C(t;v_r,c)$. The core form has compact embedding
and zero kernel: zero gradient energy gives a common constant,
and its positive vertex grounds force that constant to vanish.
Hence $A_C\succeq\alpha I$ for some $\alpha>0$. Unit-mass
vertex vectors have norm one, so $|R_r(t)|\le e^{-\alpha t}$.
Each $R_r$ is bounded, continuous and integrable. Define causal
convolution by $(f*g)(t)=\int_0^tf(t-u)g(u)\,du$, and set

$$
a_{rq}=j*j*R_r*R_q .
\tag{65.13}
$$

These are continuous integrable kernels, and convolution and (65.2)
give $\mathcal L a_{rq}=A_{rq}$.

Suppose $a=\sum_{r\le q}\gamma_{rq}a_{rq}$ vanishes almost everywhere
on $(0,\delta)$. For real $s>0$,

$$
\left|\sum_{r\le q}\gamma_{rq}A_{rq}(s)\right|
 \le e^{-\delta s}\|a\|_1 .
\tag{65.14}
$$

If any coefficient is nonzero, take its unique smallest $D_{rq}$.
Divide the sum by $16s^{-2}e^{-D_{rq}\sqrt s}$ and use (65.10).
Its limit is that nonzero coefficient. The bound (65.14), divided
by the same quantity, tends to zero, a contradiction. This proves
short-support independence directly from exact distributed-edge
travel lengths. $\square$

### 65.3. Independent heat rows together with the prescribed target

Relabel the ages so $0<t_1<\cdots<t_m$, and keep the notation (65.3).
For a scalar hidden ground $h>0$ define

$$
\begin{aligned}
f_{i,rq}(h)&=\int_0^{t_i}(t_i-u)e^{-h(t_i-u)}a_{rq}(u)\,du,\\
\psi(h)&=\frac{A_{r_\star r_\star}(s_\star)}{(s_\star+h)^2}.
\end{aligned}
\tag{65.15}
$$

The first line is the inverse Laplace-in-$s$ transform of
$A_{rq}(s)/(s+h)^2$ at $t_i$. It defines an entire function of $h$
by integration over a finite interval.

**Lemma 65.3 (Joint functional independence and node selection).**
The $M+1$ functions $f_{i,rq},\psi$ are linearly independent
on every nonempty open interval in $(0,\infty)$. There exist
distinct rational $h_1^0,\ldots,h_n^0\in(1,2)$ such that

$$
E=\begin{pmatrix}
\bigl(f_{i,rq}(h_j^0)\bigr)_{(i,rq),j}\\
\bigl(\psi(h_j^0)\bigr)_j
\end{pmatrix}
\quad\hbox{has }\det E\ne0 .
\tag{65.16}
$$

*Proof.* A relation among the $f_{i,rq}$ on an open real interval
holds for every complex $h$ by entire continuation. After the
substitution $v=t_i-u$, it is the Laplace transform in $h$ of the
compactly supported integrable function

$$
b(v)=v\sum_{i:\,v<t_i}\ \sum_{r\le q}
             \gamma_{i,rq}a_{rq}(t_i-v),\qquad 0<v<t_m .
\tag{65.17}
$$

All its moments vanish by differentiating the entire transform at
$h=0$. Polynomial density on $[0,t_m]$ implies that the signed
measure $b(v)\,dv$ is zero. For $t_{m-1}<v<t_m$, taking $t_0=0$
if $m=1$, only the last age contributes to (65.17). Divide by
$v>0$ and put $u=t_m-v$. Lemma 65.2 on
$(0,t_m-t_{m-1})$ forces every $\gamma_{m,rq}$ to vanish.
Descending through the ages gives every coefficient zero.

By (65.9),
$A_{r_\star r_\star}(s_\star)>0$, also at $s_\star=0$.
Thus $\psi$ has a genuine double pole at $h=-s_\star$.
In a relation with the entire heat functions, continuation to
$\mathbb C\setminus\{-s_\star\}$ and comparison of the principal
part force the coefficient of $\psi$ to be zero. The heat
independence just proved removes the others.

The evaluation vectors of these $n$ independent functions span
$\mathbb R^n$ on any open positive interval; otherwise a nonzero
linear functional annihilating their span would give a forbidden
relation. Select $n$ spanning evaluations in $(1,2)$. They are
distinct, since repeated columns cannot be independent.
The determinant remains nonzero under small changes of the nodes,
so density permits rational choices. This is an exact existence
argument, not a numerical certification of an unreported matrix.
$\square$

### 65.4. Positive physical intervals and an absolutely convergent Bromwich limit

Attach the $n$ unit leaves $cw_j$ with conductivity and density
$\varepsilon>0$ to the core. Choose disjoint open intervals about
the nodes $h_j^0$, with closures in $(1,2)$, and let $Q$ be their
product. Superscripts $\varepsilon$ denote responses on this actual
physical graph. The leaf diagonal and coupling in (65.7) are

$$
C_j(s)=s+h_j+\varepsilon H_1(s),\qquad
N^\varepsilon(s;c,w_j)=-\varepsilon J_1(s);
\tag{65.18}
$$

the hub acquires $n\varepsilon H_1(s)$ on its diagonal.
For fixed $\varepsilon>0$ ground variation is a bounded perturbation
on one fixed Hilbert space. Duhamel differentiation and resolvent
differentiation give

$$
\begin{aligned}
\partial_{h_j}K_h^\varepsilon(t;v_r,v_q)
 &=-\int_0^tK_h^\varepsilon(t-u;v_r,w_j)
                   K_h^\varepsilon(u;w_j,v_q)\,du,\\
\partial_{h_j}Z_h^\varepsilon(s;v_r,v_q)
 &=-Z_h^\varepsilon(s;v_r,w_j)Z_h^\varepsilon(s;w_j,v_q).
\end{aligned}
\tag{65.19}
$$

These follow from the bounded rank-one ground operator
$b_{w_j}\langle b_{w_j},\cdot\rangle$. Iterating the bounded
perturbation formula gives locally convergent Dyson terms bounded
by $(t\|V\|)^k/k!$, and hence real analytic dependence on $h$.
This analyticity assertion concerns fixed positive $\varepsilon$.

**Lemma 65.4 (Continuum derivative limit).** For every $h\in Q$,
every prescribed age and every $r\le q$,

$$
\begin{aligned}
\varepsilon^{-2}\partial_{h_j}
 K_h^\varepsilon(t_i;v_r,v_q)&\longrightarrow-f_{i,rq}(h_j),\\
\varepsilon^{-2}\partial_{h_j}
 Z_h^\varepsilon(s_\star;v_{r_\star},v_{r_\star})
 &\longrightarrow-\psi(h_j)
\end{aligned}
\qquad(\varepsilon\downarrow0).
\tag{65.20}
$$

The first limit is an inversion of the actual interval PDE
resolvent. No analyticity of the full operator through zero edge
density is assumed.

*Proof.* The leaf row of the exact inverse gives

$$
\begin{aligned}
Z_h^\varepsilon(s;v_r,w_j)
 &=\frac{\varepsilon J_1(s)Z_h^\varepsilon(s;v_r,c)}{C_j(s)},\\
G^\varepsilon_{rq,j}(s,h)
 &:=\varepsilon^{-2}\partial_{h_j}Z_h^\varepsilon(s;v_r,v_q)\\
 &=-\frac{J_1(s)^2Z_h^\varepsilon(s;v_r,c)
                     Z_h^\varepsilon(s;v_q,c)}{C_j(s)^2}.
\end{aligned}
\tag{65.21}
$$

For each $\operatorname{Re}s>0$, the finite matrix
$N_h^\varepsilon(s)$ tends to
$N_C(s)\oplus\operatorname{diag}(s+h_j)$, an invertible matrix.
Consequently

$$
G^\varepsilon_{rq,j}(s,h)\longrightarrow
                  -\frac{A_{rq}(s)}{(s+h_j)^2}.
\tag{65.22}
$$

To justify inversion, fix $\sigma>0$ and
$h_{\min}=\min_{\overline Q,j}h_j>0$. The energy identity (65.8)
implies, uniformly for $h\in\overline Q$ and $\varepsilon>0$,

$$
|Z_h^\varepsilon(\sigma+i\tau;v_r,c)|\le\sigma^{-1},\qquad
|C_j(\sigma+i\tau)|\ge\sigma+h_{\min}.
\tag{65.23}
$$

For large $|\tau|$ the exact interval transfer satisfies

$$
|J_1(\sigma+i\tau)|
 \le C_\sigma|\sigma+i\tau|^{1/2}
             e^{-\operatorname{Re}\sqrt{\sigma+i\tau}},
\qquad
\operatorname{Re}\sqrt{\sigma+i\tau}\asymp\sqrt{|\tau|}.
\tag{65.24}
$$

On bounded $\tau$ it is continuous. In particular
$|J_1(\sigma+i\tau)|^2\in L^1(d\tau)$, and

$$
|G^\varepsilon_{rq,j}(\sigma+i\tau,h)|
 \le \frac{|J_1(\sigma+i\tau)|^2}
              {\sigma^2(\sigma+h_{\min})^2}.
\tag{65.25}
$$

For each positive $\varepsilon$, the first line of (65.19) is a
continuous time function of absolute value at most $t$, since
every vertex vector has norm one and the semigroup is contractive.
Its causal extension multiplied by $e^{-\sigma t}$ is integrable;
its Fourier transform is the corresponding resolvent derivative.
After scaling by $\varepsilon^{-2}$, that transform is exactly
$G^\varepsilon_{rq,j}$, integrable by (65.25).
Fourier inversion at every positive time therefore gives the
genuine, absolutely convergent Bromwich formula

$$
\varepsilon^{-2}\partial_{h_j}K_h^\varepsilon(t;v_r,v_q)
 =\frac{e^{\sigma t}}{2\pi}
    \int_{\mathbb R}e^{i\tau t}
                  G^\varepsilon_{rq,j}(\sigma+i\tau,h)\,d\tau .
\tag{65.26}
$$

The limit transform in (65.22) is the Laplace transform of
$-a_{rq}*(t e^{-h_jt})$, a continuous integrable causal function,
and satisfies the same integrable-line bound. Dominated convergence
in (65.26) proves the first line of (65.20), with (65.15)
identifying its value. This step retains the complete interval
transfer $J_1$ and all the physical heat modes.

For $s_\star>0$, the target limit follows directly from
(65.21)–(65.22) at the real point $s_\star$. At $s_\star=0$,
every ground in the node box is at least one and every edge
conormal matrix is positive semidefinite, so
$N_h^\varepsilon(0)\succeq I$. Its limit is
$N_C(0)\oplus\operatorname{diag}(h_j)\succeq I$.
Finite-matrix inversion is continuous there, proving the DC limit.
For each fixed positive $\varepsilon$, compactness of the physical
form embedding and the positive grounds also give a positive gap,
so this DC inverse is the actual impedance in (65.2).
The zero-density matrix has been used only as a limiting calculation;
it is never a physical member of the alias family. $\square$

### 65.5. Proof of the exact fiber and its fixed-coefficient properties

*Proof of Theorem 65.1.* On the positive graph just constructed set

$$
\begin{aligned}
F_\varepsilon(h)
  &=\bigl(K_h^\varepsilon(t_i;v_r,v_q)\bigr)_{i,\ r\le q}
       \in\mathbb R^M,\\
q_\varepsilon(h)
  &=Z_h^\varepsilon(s_\star;v_{r_\star},v_{r_\star}),\\
\Phi_\varepsilon(h)&=(F_\varepsilon(h),q_\varepsilon(h))
       \in\mathbb R^n .
\end{aligned}
\tag{65.27}
$$

At $h^0$, Lemma 65.4 gives
$\varepsilon^{-2}D\Phi_\varepsilon(h^0)\to-E$.
Thus

$$
\varepsilon^{-2n}\det D\Phi_\varepsilon(h^0)
                    \longrightarrow\det(-E)\ne0.
\tag{65.28}
$$

There is $\varepsilon_0>0$ such that this determinant is nonzero
for every $0<\varepsilon<\varepsilon_0$. Reduce $\varepsilon_0$
below $1/2$, select one such positive $\varepsilon$, and freeze
every edge and mass coefficient from this point onward.
For this fixed physical graph, (65.19) gives real analyticity in
$h$. The impedance is analytic as well, including DC on the
positive box. The analytic inverse function theorem supplies a
local inverse of $\Phi_\varepsilon$ about $h^0$. Define

$$
h(z)=\Phi_\varepsilon^{-1}
       \bigl(F_\varepsilon(h^0),q_\varepsilon(h^0)+z\bigr).
\tag{65.29}
$$

For sufficiently small $\eta>0$ this remains in $Q$.
It satisfies (65.4), and its target derivative with respect to
$z$ is exactly one. Invertibility persists on a neighborhood,
where the first $M$ rows remain independent. Symmetry of the
physical heat matrix means that fixing its upper triangle fixes
every one of its $p^2$ entries. Counting all unit vertex masses
and the distributed edge densities gives (65.5). $\square$

The proof also describes a convergent local implicit construction.
Let $J_0=D\Phi_\varepsilon(h^0)$ and choose a closed ball
$\overline B_R(h^0)\subset Q$ such that
$\|I-J_0^{-1}D\Phi_\varepsilon(h)\|\le1/2$ on the ball.
For $|z|\|J_0^{-1}e_n\|\le R/2$, the map

$$
T_z(h)=h-J_0^{-1}
  \left[\Phi_\varepsilon(h)-
       \bigl(F_\varepsilon(h^0),q_\varepsilon(h^0)+z\bigr)\right]
\tag{65.30}
$$

maps the ball into itself and contracts by at most $1/2$.
Its iterates converge to (65.29). Neither this description nor
the rational-node existence proof reports a numerically certified
$\varepsilon$, determinant or radius. Such constants can be
small for an ill-conditioned design.

This alias is not explained by a relabelling. The observed arms
have distinct lengths; the hidden edge coefficients differ from
the observed ones because $\varepsilon<1/2$. The base hidden
grounds are distinct and their node intervals disjoint, ruling
out a nonidentity hidden-leaf permutation within this local curve.
More directly, every port-preserving physical equivalence preserves
the named impedance, whereas (65.4) changes it for $z\ne0$.

The tree has ordinary cycle rank zero throughout. Every ground
remains positive, so neither ground-support count nor the grounded
flux index changes. In contrast to a ground-count discontinuity,
the ambiguity here changes a continuous physical impedance.
Nor do the complete observed heat curves agree: integrating
their named self-entry against $e^{-s_\star t}$ would contradict
the target difference. At zero shift the fixed positive gap
justifies the same argument. For $p=1$ the construction has
$m+1$ variable hidden grounds and $m+3$ vertices, with its
observed degree-one port joined to the hub by a unit core edge.
Section 64 uses a different one-port star, observed at its center;
neither one-port construction is identified with the constrained
calibrated curve of §63.5.

### 65.6. Consequences for the finite experiment

**Corollary 65.5 (Exact two-input error floor).** Fix any two distinct
parameters $z_1,z_2$ in (65.4), and reveal the common graph and this
two-input class. From the prescribed full heat matrices the minimax
expected absolute error for the named impedance is exactly
$|z_1-z_2|/2$. The minimax error probability for identifying which
input was used is exactly $1/2$. The pair is chosen before any
private seed. These statements still hold if the readings from
this prescribed finite age list are ordered adaptively, repeated
or stopped early.

*Proof.* Both inputs give precisely the same deterministic full
data vector, and hence the same transcript under any such policy.
The triangle inequality gives the absolute-loss lower bound,
attained by the midpoint of the two target values. The two
identification error probabilities sum to one; a fair guess
attains maximum error $1/2$. Private randomization does not
alter either argument. $\square$

Any larger parameter class containing the pair inherits the lower
bounds. Bounded adversarial measurement noise cannot remove them,
because zero noise is admissible. This is not a lower bound for
a freely chosen adaptive or randomized age policy whose possible
queries extend beyond the finite list. No sampling-noise law is
implicit in the statement.

### 65.7. The regular-fiber diagnostic on an already fixed graph

**Proposition 65.6 (Local target-changing fiber criterion).** On a
fixed positive physical graph let $F$ be a finite heat map and $q$
a smooth physical impedance target on an open ground domain
$U\subset\mathbb R^N$. Suppose $\operatorname{rank}DF=r$ is
constant on a neighborhood of $g\in U$. There exists a differentiable
local curve through $g$ with $F$ exactly constant and with nonzero
target derivative at $g$ if and only if

$$
Dq(g)\notin\operatorname{rowspan}DF(g),
\qquad\hbox{equivalently}\qquad
\operatorname{rank}\begin{pmatrix}DF(g)\\Dq(g)\end{pmatrix}=r+1.
\tag{65.31}
$$

If $\operatorname{rank}DF(g)=N$, a choice of $N$ independent readings
instead gives a local inverse for all grounds.

*Proof.* The tangent space of the regular level set through $g$
is $\ker DF(g)$ by the constant-rank theorem. The functional
$Dq(g)$ is nonzero on that space precisely when it is not in
the row span. A level-set chart realizes such a tangent by a
curve, proving sufficiency. Differentiating any asserted curve
proves necessity. The final assertion is the inverse function
theorem for an invertible $N$-row minor. $\square$

The nonzero-derivative qualification is essential: a target can
vary to higher order even if its first derivative vanishes at one
point. Likewise a single rank computation without regularity does
not by itself identify a level manifold. On a prescribed constrained
ground manifold, all differentials in (65.31) must first be restricted
to its allowed tangent space. Neither a dimension deficit nor the
criterion alone supplies the distributed-edge independence established
in Lemmas 65.2–65.4.

### 65.8. Complementary local recovery on one already fixed interval

**Theorem 65.7 (Two-age recovery with a discrete exceptional set).**
Fix a physical unit interval with conductivity and density one,
unit dynamic masses at its two endpoints, positive base grounds
$(a,b)$, and the proper port subset consisting of the left endpoint.
For any fixed $t_1>0$, there is a discrete exceptional set
$\mathcal E_{a,b,t_1}\subset(t_1,\infty)$ such that, for each
$t_2\notin\mathcal E_{a,b,t_1}$, the map

$$
F(a',b')=
\bigl(K_{a',b'}(t_1;1,1),K_{a',b'}(t_2;1,1)\bigr)
\tag{65.32}
$$

has an analytic local inverse at $(a,b)$. It has a Lipschitz inverse
on a sufficiently small closed positive ground ball. In particular,
finite partial-port heat data can recover all grounds locally on a
preassigned graph of this same physical model.

*Proof.* At the fixed base pair write

$$
\mathbf d(t)=
\bigl(\partial_a K_{a,b}(t;1,1),
      \partial_b K_{a,b}(t;1,1)\bigr).
\tag{65.33}
$$

Both components are real analytic for $t>0$. To see this without
assuming a finite-mode expansion, write the bounded-perturbation
derivative with complex time $\operatorname{Re}t>0$ as
$-t\int_0^1e^{-(1-\theta)tA}V e^{-\theta tA}\,d\theta$,
paired with the endpoint vectors. Holomorphy of the self-adjoint
heat semigroup on the right half-plane and its local uniform norm
bound give a dominated holomorphic integral, equal on the positive
axis to (65.19). The first component of $\mathbf d(t)$ is strictly
negative: its negative is the integral of two strictly positive
diagonal heat pairings. Such pairings are positive by the spectral
theorem for a nonzero endpoint vector.

The exact current matrix of this already fixed interval is

$$
N(s)=
\begin{pmatrix}
s+a+H_1(s)&-J_1(s)\\
-J_1(s)&s+b+H_1(s)
\end{pmatrix}.
\tag{65.34}
$$

If a fixed vector $(\gamma_1,\gamma_2)$ annihilated
$\mathbf d(t)$ for every $t>0$, Laplace transformation of (65.19)
would give, for every real $s>0$,

$$
\begin{aligned}
\gamma_1Z_{11}(s)^2+\gamma_2Z_{12}(s)^2&=0,\\
\gamma_1+\gamma_2
 \left(\frac{J_1(s)}{s+b+H_1(s)}\right)^2&=0.
\end{aligned}
\tag{65.35}
$$

Here $Z_{11}>0$ and the displayed ratio is strictly positive.
It tends to zero as $s\to\infty$. Taking that limit gives
$\gamma_1=0$, and any finite positive $s$ gives $\gamma_2=0$.
Thus the row vectors $\mathbf d(t)$ span $\mathbb R^2$.

For the specified $t_1$, the real analytic function
$\Delta(t)=\det[\mathbf d(t_1);\mathbf d(t)]$ cannot vanish
identically on $(t_1,\infty)$. If it did, analytic continuation
would make it zero for all $t>0$, contradicting the spanning result
and $\mathbf d(t_1)\ne0$. Its zeros in $(t_1,\infty)$ form a
discrete set. Outside it, the two-by-two data Jacobian is invertible.
Parameter analyticity from bounded ground perturbations then proves
the analytic inverse assertion.

For the quantitative statement put $J=DF(a,b)$ and
$\sigma_{\min}=\sigma_{\min}(J)>0$. Choose a small convex closed
ball $B$ centered at $(a,b)$, lying in the positive orthant, such
that $\|DF(u)-J\|\le\sigma_{\min}/2$ for $u\in B$.
Integrating $DF$ along the segment between $u,v\in B$ and subtracting
the frozen linear map $J(u-v)$ gives

$$
\|F(u)-F(v)\|\ge\frac{\sigma_{\min}}2\|u-v\| .
\tag{65.36}
$$

The frozen-J Newton map is a contraction for data sufficiently near
$F(a,b)$, so it also supplies a convergent local recovery procedure.
For any smooth physical impedance $q$ on $B$, put
$L=\sup_B\|Dq\|<\infty$. Then

$$
|q(u)-q(v)|
 \le\frac{2L}{\sigma_{\min}}\|F(u)-F(v)\|.
\tag{65.37}
$$

In the bounded-noise experiment $y=F(u)+e$, $\|e\|\le\delta$,
let $\widehat u$ minimize $\|F(v)-y\|$ on $B$. Such a minimizer
exists by compactness and its residual is at most $\delta$.
Equations (65.36)–(65.37) yield

$$
\|\widehat u-u\|\le\frac{4\delta}{\sigma_{\min}},
\qquad
|q(\widehat u)-q(u)|\le\frac{4L\delta}{\sigma_{\min}} .
\tag{65.38}
$$

These are bounds on this fixed physical interval, with both grounds
as unknowns and no graph degeneration. $\square$

The exceptional set depends on the base pair and the first age.
The theorem neither guarantees every prescribed second age nor
gives a uniform inverse constant near an exceptional age. It is a
local result, not global recovery on the full positive quadrant.
It nevertheless excludes a blanket assertion of target-changing
aliases for every proper port subset on every already fixed graph
and every finite distinct-age design.

### 65.9. Precise remaining scope

The graph selection in Theorem 65.1 depends on the finite design.
Its topology and observed-arm lengths depend only on $p,m$, but
the chosen hidden base grounds and sufficiently small positive
$\varepsilon$ can depend on the ages and target. There is no
claim of one positive graph working for all age lists at once,
or of a uniform curve radius or statistical constant across
designs or as $\varepsilon\downarrow0$.

On an arbitrary already fixed graph with an arbitrary proper port
subset, classification of target-changing finite-data fibers remains
open here. Proposition 65.6 describes regular local alternatives,
and Theorem 65.7 supplies a recovery example. The existential
multiport construction proves neither a universal alias theorem
for every underdetermined design nor global uniqueness on a
general graph.

The aliases do not simultaneously preserve the extra prescribed
low eigenvalues and scalar heat/resolvent calibrations of
§§61–63.5. That separate constrained rank problem is not solved
by the unrestricted hidden-ground rows here. Complete all-time
heat equality is excluded by (65.4), consistently with §63.6.
The all-vertex one-age recovery of Theorem 63.2 is also unchanged.

The target here is the single specified physical self-impedance
$Z(s_\star;v_{r_\star},v_{r_\star})$, including DC. Its base value
is generated by the construction; no arbitrary impedance value
is prescribed in advance. Neither a change of topology, ordinary
Betti number, positive-ground count or grounded flux index, nor
simultaneous independent variation of several target impedances,
is asserted. Optimal port placement, unknown edge coefficients
and unrestricted age-selection policies are outside the result.

### 65.10. Sources, attribution, and verification boundary

The owner-designated mathematical source is *Finite partial-port
heat aliases with a changed named impedance*, 9 December 2026,
<code>normal-channel-and-partial-port-20261209/heat/runner/6b18564288fd0c2952a0ba5a/attempt-1/proof.txt</code>,
SHA-256
<code>48fc1f995db8c995339a04f6e5846ebd3ec2953e8870d3cbdaa0e9e3ce88793e</code>.
Its §§2–5 supply the distributed-edge multiport construction and
joint independence; its §9 supplies the fixed-interval recovery.
The construction and those results are attributed to that source,
not to the publication editor. This continuation independently
checks their analytic arguments and makes the inversion formula,
first-order qualification and scope explicit.

The original manuscript at Theory pin
<code>2a7dc0efbbdac101344b051f97e7da7bd1f851d3</code> has Git blob
<code>191b7473e07b721e13fe78231c002a99fa8aefaa</code> and SHA-256
<code>c17a1c6a26aea5e565fbaaa0d97427b1b25fd9f6192af533211d37a90dfa5b3a</code>.
Section 63 supplies the dynamic-mass physical normalization,
bounded ground derivatives and existing recovery boundaries.
Section 64 was checked separately at the full merged commit
<code>c336e667e393eeeb36774a72297f92e44f579c3c</code>. It proves a
one-port existential alias, with its own finite-star rank argument
and positive-density transfer. The present short-support and
Bromwich argument establishes the additional multiport result;
it does not retrospectively change §64's proof or quantifiers.
The separate <code>source-evidence.json</code> records exact blob and
byte hashes, including the merged antecedent and local template.

The following source distinctions were checked against the retained
originals and pinned repository sources:

| Source and version | Exact role and limits |
| --- | --- |
| This volume, Theorem 65.1 and Lemmas 65.2–65.4 | <code>repo-derived</code>: the actual full-matrix finite-design alias, with all physical coefficients except the designated hidden Robin grounds fixed on the fiber. The proof is given here; no external priority claim is made. |
| This volume, Corollary 65.5, Proposition 65.6 and Theorem 65.7 | <code>repo-derived</code>: finite-list two-input consequence, qualified regular-fiber criterion and complementary fixed-interval recovery. Elementary inverse-function, constant-rank, Laplace-uniqueness and Fourier-inversion tools are standard. |
| [Zayn Blore, bounded-perturbation source](https://github.com/zblore/csd-lean4/blob/ca3edfd7a5576d6c4e188501f9abb7c3f38ccd7f/CsdLean4/Mathlib/Analysis/Semigroup/BoundedPerturbation.lean), commit <code>ca3edfd7a5576d6c4e188501f9abb7c3f38ccd7f</code>; main <code>D5/S3/Quantum/Analysis/DysonPhillipsPerturbation.lean</code> at <code>1f2bd0d0c5f0ac9b3bdff0ddc54c5ba1b625cfc7</code> | <code>literature-attested</code> bounded-perturbation context: a strongly continuous contraction semigroup and a bounded perturbation, with factorial Dyson bounds and Volterra uniqueness. The main adaptation attributes Blore and preserves the Apache 2.0 source header. No formal application to this graph is inferred, and no perturbation theorem through vanishing density is invoked. |
| [Olaf Post, *Spectral analysis of metric graphs and related spaces*, arXiv:0712.1507v2](https://arxiv.org/abs/0712.1507v2), §3, Example 3.10, Remark 3.11, Theorem 4.3 | <code>literature-attested</code> context for edge-only metric-graph operators and their index. The Hilbert space and vertex hypotheses differ from the positive dynamic masses in (65.1); its index theorem is not used to prove the present alias or recovery. |
| [M. Ławniczak, P. Kurasov, S. Bauch, M. Białous, V. Yunko and L. Sirko, *Hearing Euler characteristic of graphs*, arXiv:2007.10654v1](https://arxiv.org/abs/2007.10654v1), §I, PDF pp. 2–3 | <code>literature-attested</code> context: standard edge-only Kirchhoff Laplacians, a simple zero mode and ordinary Euler characteristic. These spectral observations do not imply identifiability of positive-ground dynamic-mass impulse heat from finitely many times. |
| [S. Avdonin, V. Mikhaylov and K. Nurtazina, *On inverse dynamical and spectral problems for the wave and Schrödinger equations on finite trees. The leaf peeling method*, arXiv:2505.07466v1](https://arxiv.org/html/2505.07466v1), introduction and §2, equations (2.1)–(2.12) | <code>literature-attested</code> context: edge-only spaces, internal Kirchhoff balance, Dirichlet spectral data, the prescribed-temperature-to-derivative Titchmarsh–Weyl matrix, and a full dynamical Dirichlet-to-Neumann response. Those data and hypotheses are not the finite Robin current-to-temperature heat experiment proved here. |
| [*Zero-net control and heat spectral inversion*, §6.2](ZERO_NET_CONTROL_AND_HEAT_SPECTRAL_INVERSION.md), and main <code>D5/S3/Combinatorics/SpectralGraph/BoundaryHeatFullVisibilityObstruction.lean</code> at <code>1f2bd0d0c5f0ac9b3bdff0ddc54c5ba1b625cfc7</code> | Earlier variable-edge realization context. The weighted unit-mass $K_4$ construction changes conductances; its respective maximum conductances are $11/6$ and $16/9$. Such a finite-network gauge does not establish a fixed-edge grounds-only PDE fiber. |
| [*Passive metric-graph diffusion*, §§1–2](PASSIVE_METRIC_GRAPH_DIFFUSION.md), and [§65 of the heat-inversion continuation](ZERO_NET_CONTROL_AND_HEAT_SPECTRAL_INVERSION_CONTINUATION_I.md#65-signed-heat-differences-with-sharp-directional-mode-counts), at Theory pin <code>2a7dc0efbbdac101344b051f97e7da7bd1f851d3</code> | Exact interval-transfer and finite-visible-mode comparison context. The former's Kirchhoff lift varies edge coefficients across its aliases; the latter fixes finite collocated spectral mass. Neither supplies the fixed distributed coefficients or infinitely many interval modes required here. |

No <code>suspected-novel</code> priority classification is asserted:
the new results are presented as repo-derived extensions with the
explicit proof and attribution above.

**Production and review provenance.** The local
<code>skills/theory-volume-template</code> supplied the new-volume and
append structure. The owner-supplied heat proof is the mathematical
input. One Codex publication worker performed the source comparison,
independent analytic rederivation and manuscript editing serially
within its own attempt. No additional review seat, cross-model
consensus, sshx review or separate external referee is claimed.
Independence here means checking the supplied proof's reasoning,
not a blind or model-diverse review.

**Verification boundary.** The check covers the exact transfer
asymptotics, short-support separation, entire-versus-pole
independence, physical derivative identity, integrable vertical-line
domination, DC coercivity, analytic local fiber and fixed-interval
inverse bounds. Source bytes and hashes were checked separately.
It is ordinary mathematical verification, with no reported
numerical determinant certification, Lean/kernel verification,
fresh build, ingestion result, frozen declaration or official
acceptance. Publication placement and repository checks are not
represented as completed by this draft.

## 追加锚（本行以下为增补区）
