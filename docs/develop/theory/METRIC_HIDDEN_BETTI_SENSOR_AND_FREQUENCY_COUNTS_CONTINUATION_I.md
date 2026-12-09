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

## 66. Exactly n early one-port heat ages on a fixed graph, with sharp inverse cost

This batch appends to this continuation at Theory commit
<code>d42439ed92d0bada49df62728e95d8b5a697595a</code>.
It keeps the physical model of
[§63](METRIC_HIDDEN_BETTI_SENSOR_AND_FREQUENCY_COUNTS.md#63-physical-heat-recovery-on-a-fixed-metric-graph-with-finite-robin-grounds)
and adds global recovery of finitely many unknown grounds from one
physical port. The graph is fixed before choosing the early ages.
The main result is an exact dimension-optimal deterministic design,
for both instantaneous and cumulative heat, with a sharp logarithmic
inverse constant. The generic finite-age consequence of complete-curve
identifiability is included in §66.7 as a companion.

Theorem 63.2 uses all vertex self-responses at one age; Theorem 63.6
uses one endpoint on its particular one-dimensional calibrated path.
Theorem 64.1 and Theorem 65.1 instead select a graph after a prescribed
finite design and construct target-changing aliases. Theorem 65.7 is
local two-age recovery on a fixed interval, for a first age and a
nonexceptional later age. The result below gives global compact-box
recovery on every fixed graph satisfying an explicit distance-and-hop
condition. These different quantifiers are compatible; none of the
antecedent statements is replaced.

### 66.1. Physical experiment and the sharp deterministic design

Fix a finite connected labelled compact metric graph, allowing loops
and parallel edges. Every edge has fixed length $\ell_e>0$,
conductivity $c_e>0$ and density $\rho_e>0$, and every vertex has a
fixed positive dynamic mass $m_v$. Use the Hilbert space, matching
form domain and generator of (63.1)–(63.3), equivalently (65.1).
Only the grounds at a specified set $U=\{v_1,\ldots,v_n\}$ of $n\ge1$
distinct vertices are unknown. All other grounds are fixed, finite
and nonnegative. Choose one observed vertex $o$, which may belong
to $U$. With $b_v$ having vertex coordinate $1/m_v$ and zero
elsewhere, the physical readings are

$$
\begin{aligned}
f_g(t)&=K_g(t;o,o)=\langle b_o,e^{-tA_g}b_o\rangle,\
W_g(t)&=\int_0^t f_g(u)\,du,\
Z_g(s;v,w)&=\langle b_v,(A_g+s)^{-1}b_w\rangle
             =(N_g(s)^{-1})_{vw}.
\end{aligned}
\tag{66.1}
$$

No mass normalization or finite-network heat replacement is made.
In particular $K_g(0;v,w)=\delta_{vw}/m_v$, and every distributed
interval mode remains in the experiment.

Put $L_e=\ell_e\sqrt{\rho_e/c_e}$ and $\gamma_e=\sqrt{c_e\rho_e}$.
For each vertex $v$, let $d_v$ be the minimum of $\sum_{e\in P}L_e$
over paths from $o$ to $v$, and let $k_v$ be the fewest edges in
any path attaining that minimum. Set $(d_o,k_o)=(0,0)$. Positive
edge lengths imply that a shortest nontrivial path has no loop or
repeated vertex, although there may be several such paths and
parallel-edge choices.

**Theorem 66.1 (Exactly n deterministic early readings and their sharp inverse exponent).**
Suppose the pairs $(d_v,k_v)$, $v\in U$, are pairwise distinct.
Index $U$ in increasing lexicographic order, so $d_1\le\cdots\le d_n$,
and, within each distance tie, $k_j$ strictly increases. Fix any
numbers $0<a_1<\cdots<a_n$ and any full-dimensional compact box
$C=\prod_{j=1}^n[\underline g_j,\overline g_j]\subset[0,\infty)^n$,
with finite bounds and $\underline g_j<\overline g_j$.
There exists $\varepsilon_0>0$, depending on this graph, box and
chosen $a_i$, such that, for every $0<\varepsilon<\varepsilon_0$,
each of the two maps

$$
F^{\mathrm I}_\varepsilon(g)
   =(f_g(a_i\varepsilon))_{i=1}^n,
\qquad
F^{\mathrm C}_\varepsilon(g)
   =(W_g(a_i\varepsilon))_{i=1}^n
\tag{66.2}
$$

is a global bi-Lipschitz embedding of $C$ into $\mathbb R^n$.
The ages are deterministic and independent of the unknown $g$.
No numerical formula for $\varepsilon_0$ is asserted.
For either modality $\nu\in\{\mathrm I,\mathrm C\}$, define the
sharp inverse Euclidean Lipschitz constant by

$$
\mathcal L^\nu_\varepsilon
 =\sup_{\substack{g,h\in C\\g\ne h}}
 \frac{\|g-h\|_2}
      {\|F^\nu_\varepsilon(g)-F^\nu_\varepsilon(h)\|_2}.
\tag{66.3}
$$

Then both constants obey the exact limit

$$
\lim_{\varepsilon\downarrow0}
 \varepsilon\log\mathcal L^\nu_\varepsilon
 =\frac{d_1^2}{a_1}
   +\sum_{j=2}^n\frac{d_j^2-d_{j-1}^2}{a_j}.
\tag{66.4}
$$

Fewer than $n$ continuous real scalar coordinates cannot identify
all grounds on $C$. Thus each separate design in (66.2) attains
the minimal continuous scalar information count. The assertion
does not require $2n$ readings by combining the modalities.

We prove the theorem in §§66.2–66.5. Repeated distances are permitted;
the hop condition supplies the additional polynomial separation.
The limit describes small-age ill-conditioning on the fixed graph,
not a uniform inverse constant across graphs or a small-noise
minimax exponent of the kind in (63.17).

### 66.2. A uniform complex walk expansion with dynamic masses

We use the complexified physical space. The square root is principal:
for $\operatorname{Re}s>0$, write $z=\sqrt s$, so
$|\arg z|<\pi/4$ and $\operatorname{Re}z\ge |s|^{1/2}/\sqrt2$.
The estimates below are uniform throughout
$\operatorname{Re}s\ge1$, $|s|\to\infty$, including vertical lines
arbitrarily close in angle to the imaginary axis. No continuation
to a larger resolvent sector is assumed.

**Lemma 66.2 (Shortest distance, minimal hop count and positive coefficient).**
For each vertex $v$ and each compact ground set,

$$
Z_g(s;o,v)=C_v s^{-1-k_v/2}e^{-d_v\sqrt s}
                 \bigl(1+O(|s|^{-1/2})\bigr),
\qquad \operatorname{Re}s\ge1,
\tag{66.5}
$$

uniformly in the ground vector as $|s|\to\infty$.
For signed grounds the same assertion concerns sufficiently large
$|s|$ in this region. The coefficient is independent of all grounds:

$$
C_v=\sum_{\substack{P=(w_0=o,e_1,w_1,\ldots,e_{k_v},w_{k_v}=v)\\
                L(P)=d_v}}
       \frac{\prod_{r=1}^{k_v}2\gamma_{e_r}}
            {\prod_{r=0}^{k_v}m_{w_r}}>0.
\tag{66.6}
$$

The sum is over shortest paths with exactly $k_v$ edges,
distinguishing parallel edges. For $v=o$ it is the zero-edge path,
giving $C_o=1/m_o$.

*Proof.* Exact interval elimination, as in (63.3), gives an edge
matrix $\gamma_e z\left(\begin{smallmatrix}\coth(L_ez)&-\operatorname{csch}(L_ez)\\-\operatorname{csch}(L_ez)&\coth(L_ez)\end{smallmatrix}\right)$.
For a non-loop edge its off-diagonal algebraic magnitude is

$$
J_e(s)=\gamma_e z\operatorname{csch}(L_ez)
 =2\gamma_e z e^{-L_ez}
       \bigl(1+O(e^{-2L_e\operatorname{Re}z})\bigr).
\tag{66.7}
$$

Here “magnitude” names the negative off-diagonal coefficient before
taking an absolute value; $J_e(s)$ itself is complex. A loop has
both ends at the same vertex and contributes only the diagonal
$2\gamma_e z\tanh(L_ez/2)$. Assemble $N_g=D_g-J$, taking all
diagonal terms into $D_g$ and summing the non-loop off-diagonal
coefficients in $J$. Uniformly on the stated region and compact
ground sets,

$$
D_{g,v}(s)=m_vs+O(|s|^{1/2}+1),\qquad
D_{g,v}(s)^{-1}=(m_vs)^{-1}\bigl(1+O(|s|^{-1/2})\bigr).
\tag{66.8}
$$

The expansions of the hyperbolic functions follow directly from
their convergent geometric series since $\operatorname{Re}z$
grows uniformly. Thus $\|D_g^{-1}J\|=O(|s|^{-1/2})$, and

$$
N_g^{-1}=\sum_{q=0}^\infty(D_g^{-1}J)^qD_g^{-1}
\tag{66.9}
$$

converges absolutely. Each entry is a sum over walks using
individual non-loop edges. A fixed $q$-edge walk of thermal length
$L(P)$ has leading term

$$
\frac{\prod_{e\in P}2\gamma_e}
     {\prod_{w\text{ visited in }P}m_w}
 s^{-1-q/2}e^{-L(P)\sqrt s},
\tag{66.10}
$$

with vertex visits counted with multiplicity. Its relative error is
$O(|s|^{-1/2})$ for each fixed walk. For all walks, bounds from
(66.7)–(66.8) give
$C|s|^{-1}(C|s|^{-1/2})^q e^{-L(P)\operatorname{Re}\sqrt s}$,
and their number is at most exponential in $q$.
Every $o$–$v$ walk has $L(P)\ge d_v$. Summing all $q>k_v$
therefore gives

$$
O\!\left(|s|^{-1-(k_v+1)/2}
             e^{-d_v\operatorname{Re}\sqrt s}\right).
\tag{66.11}
$$

Among the finitely many walks with $q\le k_v$, every walk other
than those in (66.6) has a strictly greater thermal length.
Their exponential gap absorbs any fixed difference of powers of
$|s|$, uniformly in this right half-plane. The leading paths have
the identical complex factor $s^{-1-k_v/2}e^{-d_v\sqrt s}$;
their positive real coefficients add. The error bound (66.11)
is relative to the absolute value of this nonzero factor, which
justifies the complex relative estimate in (66.5). There is no
cancellation assumption about complex paths. $\square$

### 66.3. Actual instantaneous derivatives and their Bromwich saddle

**Lemma 66.3 (Uniform physical small-age derivative laws).**
Define $D_v(t;g)=-\partial_{g_v}f_g(t)$ and
$H_v(t;g)=-\partial_{g_v}W_g(t)$. For $d_v>0$, put

$$
p_v=\frac52+2k_v,\qquad
B_v=\frac{C_v^2}{\sqrt{\pi d_v}\,d_v^{p_v}}.
\tag{66.12}
$$

Then, uniformly on every compact ground box,

$$
\begin{aligned}
D_v(t;g)&=B_vt^{p_v}e^{-d_v^2/t}(1+o(1)),\
H_v(t;g)&=\frac{B_v}{d_v^2}t^{p_v+2}e^{-d_v^2/t}(1+o(1)),
                         &&t\downarrow0.
\end{aligned}
\tag{66.13}
$$

At the observed vertex the corresponding laws are
$D_o(t;g)=t/m_o^2\,(1+o(1))$ and
$H_o(t;g)=t^2/(2m_o^2)\,(1+o(1))$.

*Proof.* The bounded ground perturbation is
$V_h=\sum_{v\in U}h_v\langle b_v,\,\cdot\,\rangle b_v$.
Duhamel differentiation, with the physical normalization of
(63.7)–(63.8), gives

$$
\begin{aligned}
D_v(t;g)&=\int_0^t K_g(t-u;o,v)K_g(u;v,o)\,du,\
\int_0^\infty e^{-st}D_v(t;g)\,dt&=Z_g(s;o,v)^2,\
H_v(t;g)&=\int_0^tD_v(u;g)\,du.
\end{aligned}
\tag{66.14}
$$

These are derivatives in a ground parameter, not time derivatives.
The first integral is continuous and of at most exponential order,
uniformly on compact ground sets, including signed ones. For
nonnegative grounds the generator is nonnegative; a compact signed
family has a common finite lower bound by bounded perturbation.
For real $g$ the spectral semigroup is holomorphic in the actual
time sector $|\arg t|<\pi/2$, with the usual uniform bounds on
compact subsets or closed smaller sectors after a common shift.
Only positive real time is needed in the saddle calculation.

Fix $d=d_v>0$, $k=k_v$ and let $x=d/t$, $s_0=x^2$.
For sufficiently small $t$, this line lies to the right of the
common spectral growth bound. By (66.5), the Fourier transform of
the continuous causal function $e^{-s_0t}D_v(t;g)$ is integrable.
Fourier inversion gives the genuine absolutely convergent Bromwich
integral

$$
D_v(t;g)=\frac1{2\pi}\int_{\mathbb R}
          e^{(x^2+iy)t}Z_g(x^2+iy;o,v)^2\,dy.
\tag{66.15}
$$

It inverts the actual distributed-edge heat derivative. Set
$y=x^{3/2}u$. For each fixed $u$,

$$
\sqrt{x^2+ix^{3/2}u}
 =x+\frac{i\sqrt x\,u}{2}+\frac{u^2}{8}
       +O(x^{-1/2}|u|^3).
\tag{66.16}
$$

The imaginary linear term in $-2d\sqrt s$ cancels $iyt$.
After taking out $C_v^2x^{-5/2-2k}e^{-d^2/t}$, including
the factor $dy=x^{3/2}du$, the integrand tends to
$e^{-du^2/4}/(2\pi)$, uniformly in $g$ for each bounded $u$.

For a global domination, set
$r=|y|/x^2$ and
$\Phi(r)=\sqrt{(\sqrt{1+r^2}+1)/2}-1$.
There is a constant $c>0$ such that
$\Phi(r)\ge cr^2$ on $[0,1]$ and
$\Phi(r)\ge c\sqrt r$ on $[1,\infty)$: the quotient limits
at zero and infinity are positive, and the intervening quotients
are continuous and positive. Since
$\operatorname{Re}\sqrt{x^2+iy}-x=x\Phi(r)$, for $x\ge1$ this yields

$$
\operatorname{Re}\sqrt{x^2+ix^{3/2}u}-x
 \ge\begin{cases}
 c u^2,& |y|\le x^2,\\
 c\sqrt{|u|},& |y|\ge x^2.
 \end{cases}
\tag{66.17}
$$

In the second case the direct bound is
$cx^{3/4}\sqrt{|u|}$, which is stronger. The normalized
polynomial factor has modulus
$|(s/x^2)^{-2-k}|\le1$. The complex relative error in (66.5)
is bounded uniformly on the entire line, tending to zero as
$x\to\infty$. Thus a constant times
$e^{-c_d u^2}+e^{-c_d\sqrt{|u|}}$ is an integrable majorant,
independent of $g$ and large $x$. Uniform dominated convergence
in (66.15) proves

$$
D_v(t;g)\sim C_v^2x^{-5/2-2k}e^{-d^2/t}
       \frac1{2\pi}\int_{\mathbb R}e^{-du^2/4}\,du
 =\frac{C_v^2}{\sqrt{\pi d}}
       (t/d)^{5/2+2k}e^{-d^2/t}.
\tag{66.18}
$$

This supplies both the actual density law and its constant;
a logarithmic Tauberian law for a cumulative reading alone would
not supply this step.

Integration of the uniform equivalent uses
$\int_0^t u^p e^{-d^2/u}\,du\sim t^{p+2}e^{-d^2/t}/d^2$,
obtained by substituting $y=d^2/u$ in the exponential tail.
It proves the second line of (66.13). For $v=o$, strong continuity
on the finite-dimensional vertex range gives
$K_g(u;o,o)\to1/m_o$ uniformly in $g$ as $u\downarrow0$.
Uniformity follows from a compact parameter covering and the
bounded-perturbation norm estimate, with a common exponential
factor for signed grounds. Substitute $u=t\theta$ in (66.14)
and integrate; this gives both asserted root laws. $\square$

### 66.4. All sorted minors and all segment averages at once

For a fixed modality, define positive constants $\beta_j$ and powers
$q_j$ by

$$
\begin{array}{c|cc|cc}
 &\beta_j^{\mathrm I}&q_j^{\mathrm I}
 &\beta_j^{\mathrm C}&q_j^{\mathrm C}\\ \hline
 d_j>0&B_j&5/2+2k_j&B_j/d_j^2&9/2+2k_j\\
 v_j=o&m_o^{-2}&1&(2m_o^2)^{-1}&2
\end{array}
\tag{66.19}
$$

The second row occurs at most once, since only $o$ has distance
zero. Within every positive-distance tie block the powers $q_j$
are strictly increasing. For either modality the sign-reversed
sample Jacobian $J_\varepsilon(g)=-DF_\varepsilon(g)$ satisfies

$$
(J_\varepsilon(g))_{ij}
 =\beta_j a_i^{q_j}\varepsilon^{q_j}
       e^{-d_j^2/(a_i\varepsilon)}(1+o(1)),
\tag{66.20}
$$

with the error uniform in $g\in C$.

**Lemma 66.4 (Noncancelling tie blocks, uniformly over segments).**
Let

$$
\overline J_\varepsilon(g,h)
  =\int_0^1J_\varepsilon(h+\theta(g-h))\,d\theta,
\qquad g,h\in C.
\tag{66.21}
$$

Every square minor of $J_\varepsilon(g)$ and of every matrix
(66.21), with retained rows and columns in their original orders,
has a nonzero leading term, simultaneously for sufficiently small
$\varepsilon$. More precisely, retain rows
$i_1<\cdots<i_r$ and columns $j_1<\cdots<j_r$, and put

$$
T=\sum_{\ell=1}^r\frac{d_{j_\ell}^2}{a_{i_\ell}}.
\tag{66.22}
$$

Then the minor is

$$
\left(\prod_{\ell=1}^r\beta_{j_\ell}
                    \varepsilon^{q_{j_\ell}}\right)
 e^{-T/\varepsilon}\bigl(V+o(1)\bigr),
\qquad V\ne0,
\tag{66.23}
$$

where $V$ depends only on the retained rows, columns and modality.
The error is uniform over all $g,h\in C$. The same statement holds
for the actual Jacobians.

*Proof.* Averaging (66.20) preserves its relative error bound,
since its leading factor is independent of the ground vector and
the integration interval has mass one. Write $x_\ell=d_{j_\ell}^2$
and $b_\ell=1/a_{i_\ell}$; the $x_\ell$ are nondecreasing and the
$b_\ell$ strictly decreasing. If a permutation places $x'>x$ in
an earlier row and $x$ in a later row, exchanging them decreases
the cost by $(x'-x)(b_{\mathrm{earlier}}-b_{\mathrm{later}})>0$.
Consequently the minimum cost is the sorted pairing (66.22).
Its only ties are permutations within equal-distance column
blocks. Each such block is assigned the corresponding consecutive
list of retained rows.

Expand the determinant and factor the product and exponential in
(66.23). Every nonminimal permutation has a fixed strictly positive
cost gap, so its normalized contribution tends to zero, uniformly.
The sum over the minimum-cost permutations is the product, over
the equal-distance blocks, of the generalized Vandermonde factors

$$
\det\bigl(a_{i_\ell}^{\,q_{j_m}}\bigr)_{\ell,m\text{ in that block}}.
\tag{66.24}
$$

A singleton contributes its one positive entry. In a larger block
both its positive nodes and its powers are distinct and ordered.
Such a determinant cannot vanish. Indeed a nontrivial combination
of $r$ distinct real powers has at most $r-1$ distinct positive
zeros: divide by the smallest power, differentiate, apply induction
to the at most $r-1$ remaining distinct powers, and use Rolle's
theorem. If the derivative vanishes identically, the divided
combination is a nonzero constant and has no zeros. Singularity
of (66.24) would give $r$ distinct positive zeros, a contradiction.

Thus the finite sum of minimal permutations has the nonzero
coefficient $V$, even when no single permutation dominates it.
The entrywise uniform relative errors perturb this coefficient by
$o(1)$; they cannot cancel it for sufficiently small $\varepsilon$.
There are only finitely many minors and two modalities. Take a
common threshold for all of them and all segments. $\square$

### 66.5. Global recovery, the cofactor cost and the dimension bound

*Proof of Theorem 66.1.* Lemma 66.4 makes every matrix (66.21)
invertible, with one threshold valid for all ground segments in
the box. Exact line integration gives

$$
F_\varepsilon(g)-F_\varepsilon(h)
 =-\overline J_\varepsilon(g,h)(g-h).
\tag{66.25}
$$

Hence the map is injective. The same estimates, or continuity
and compactness of $C\times C$, bound the inverse norms uniformly
for each fixed small $\varepsilon$. The forward Lipschitz bound
follows by bounding $DF_\varepsilon$ on the box. This proves the
global bi-Lipschitz assertion; invertibility of individual
Jacobians alone would not have established (66.25)'s lower bound.

To compute its sharp logarithmic inverse constant, set

$$
x_j=d_j^2,\qquad b_i=1/a_i,\qquad
S=\sum_{i=1}^n x_i b_i,
\tag{66.26}
$$

and let $S_{ij}$ be the sorted cost after deleting row $i$ and
column $j$. For $n=1$ the empty cost is zero and the empty
determinant is one. By (66.23), the determinant and each cofactor
have logarithmic costs $S$ and $S_{ij}$ respectively, uniformly
over all segments. Polynomial powers of $\varepsilon$ and fixed
nonzero factors contribute zero after multiplying their logarithms
by $\varepsilon$. Since the cofactor deleting row $i$ and column
$j$ gives inverse entry $(j,i)$,

$$
\varepsilon\log
 \bigl|(\overline J_\varepsilon(g,h)^{-1})_{ji}\bigr|
 \longrightarrow E_{ij}:=S-S_{ij}.
\tag{66.27}
$$

The finite-dimensional norm has exponent $\max_{i,j}E_{ij}$,
since its largest entry bounds it above and below up to fixed
dimension constants. Direct cancellation of the retained sorted
terms gives the exact formulas

$$
E_{ij}=\begin{cases}
 x_i b_i+\displaystyle\sum_{k=i+1}^{j}(x_k-x_{k-1})b_k,
                                      &i\le j,\\[4pt]
 x_i b_i+\displaystyle\sum_{k=j}^{i-1}(x_k-x_{k+1})b_k,
                                      &i>j.
\end{cases}
\tag{66.28}
$$

For example, when $i\le j$, deleting the row and column shifts
the columns $i,\ldots,j-1$ to rows $i+1,\ldots,j$;
subtracting those terms from $S$ gives the first line. When
$i>j$ the columns $j+1,\ldots,i$ shift to the preceding rows,
giving the second line. This derivation allows $x$ ties.

For fixed $i$, $E_{ij}$ is nondecreasing as $j$ increases:
before $j=i$ the successive increment is
$(x_{j+1}-x_j)b_j$, and from $j=i$ onwards it is
$(x_{j+1}-x_j)b_{j+1}$. Thus a maximum occurs at $j=n$.
For $i\ge2$,

$$
E_{i-1,n}-E_{i,n}=x_{i-1}(b_{i-1}-b_i)\ge0.
\tag{66.29}
$$

A maximum therefore occurs at $(i,j)=(1,n)$ and equals
$x_1b_1+\sum_{j=2}^n(x_j-x_{j-1})b_j$, exactly the right
side of (66.4). Ties may give further maximizers but do not change
the maximum.

Equations (66.25)–(66.27), uniformly over segments, give the upper
bound for $\varepsilon\log\mathcal L_\varepsilon$ with this
exponent. For the matching lower bound, fix any interior ground
vector. An arbitrarily short displacement in a smallest singular
direction of its actual derivative stays inside $C$ and gives,
in the limit of its length, inverse ratio
$\|DF_\varepsilon(g)^{-1}\|_2$. Lemma 66.4 and the same cofactor
calculation give precisely the exponent above for this derivative.
Thus the sharp constant has the limit (66.4), for each modality.

Finally suppose a continuous injection from $C$ into
$\mathbb R^r$, $r<n$, existed. Restrict to its nonempty open
interior and pad the observation map by $n-r$ zero coordinates.
Invariance of domain would make its image open in $\mathbb R^n$,
while that image lies in a proper coordinate subspace. This is
impossible. The dimension claim is about continuous scalar
observation maps, with no assertion about discontinuous encodings
or arbitrary adaptive information policies. $\square$

If $n=1$ and the only unknown is $o$, the exponent in (66.4) is
zero. The inverse constants still have polynomial costs, of orders
$\varepsilon^{-1}$ and $\varepsilon^{-2}$ in the two modalities,
by Lemma 66.3. If at least one unknown is remote, the displayed
exponent is strictly positive. A positive-distance tie contributes
no new increment to $d_j^2-d_{j-1}^2$, while its different hop
count affects the nonzero polynomial prefactor. The theorem
specifies the logarithmic exponent, not that prefactor.

### 66.6. Complete-curve identification and immersion

**Proposition 66.5 (Fixed-graph all-time uniqueness).**
Under the distance-and-hop hypothesis of Theorem 66.1, the full
scalar curve $f_g(t)$, $t>0$, identifies $g$ globally and its
parameter differential has zero kernel at every $g$. Both statements
hold on all of $\mathbb R^n$ if signed grounds are admitted as
bounded perturbations. Equality on any nonempty open positive-age
interval already implies equality of the grounds.

*Proof.* For signed grounds the operator remains self-adjoint and
bounded below. For every fixed pair of ground vectors and sufficiently
large real $s$, inverse-matrix differentiation and the resolvent
identity give

$$
\begin{aligned}
Z_g(s;o,o)-Z_h(s;o,o)
 &=\sum_{v\in U}(h_v-g_v)Z_g(s;o,v)Z_h(s;v,o),\
\partial_{g_v}Z_g(s;o,o)&=-Z_g(s;o,v)^2.
\end{aligned}
\tag{66.30}
$$

If $g\ne h$, choose the unique lexicographically smallest
$(d_v,k_v)$ with $h_v-g_v\ne0$. By Lemma 66.2 its term has
leading factor
$(h_v-g_v)C_v^2s^{-2-k_v}e^{-2d_v\sqrt s}$.
Any term with greater distance is exponentially smaller, and any
term with the same distance and larger hop count is smaller by a
power of $s$. The combination is therefore nonzero. The identical
argument applied to $\sum_v\xi_vZ_g(s;o,v)^2$ proves that it
cannot vanish identically for any nonzero real $\xi$.

The physical Laplace identity and (66.14), justified to the right
of the relevant common lower spectral bound, transfer these two
conclusions to the full heat curve and its parameter differential.
Finally, $f_g$ is real analytic for $t>0$, by spectral semigroup
holomorphy. Equality on an open age interval extends to all positive
ages by the identity theorem, and then (66.30) applies. $\square$

### 66.7. Generic ages in an arbitrary positive interval: a companion

**Theorem 66.6 (Generic finite instantaneous observations).**
Assume the same fixed graph and distinct pairs $(d_v,k_v)$.
Let $I\subset(0,\infty)$ be a nonempty bounded open interval.
For Lebesgue almost every tuple of $2n+1$ ages in $I$, the map

$$
g\longmapsto(f_g(t_1),\ldots,f_g(t_{2n+1}))
\tag{66.31}
$$

is injective and immersive simultaneously for all $g\in\mathbb R^n$.
On every compact ground box it is bi-Lipschitz onto its image.
At any fixed ground vector, almost every tuple of $n$ ages in $I$
has invertible sample derivative and hence gives local recovery.
The exceptional set in this last assertion may depend on that vector.

*Proof.* First the response is jointly real analytic in $(g,t)$
for $t>0$. To see this directly, complexify $g$ near a real base
point, shift its base generator to be nonnegative, and write the
Dyson series over the normalized time simplex. Its $r$th term is
bounded on compact subsets of $\operatorname{Re}t>0$ by a common
constant times $|t|^r\|V\|^r/r!$. On the interior of the simplex
the semigroup factors are holomorphic in $t$; its boundary has
measure zero, and dominated integration gives weak holomorphy.
The normal convergence and local bounds give joint holomorphy
of the scalar pairing. Real restrictions prove the assertion.

Here is an explicit incidence proof of the finite-age assertion.
Let $P$ be a second-countable finite-dimensional parameter manifold
of dimension $q$, and let $G(z,t)$ be real analytic with no
identically zero time section. At any incident zero $G(z,t)=0$
the order in $t$ is a finite integer $r\ge1$:
$\partial_t^{r-1}G(z,t)=0$ and
$\partial_t^rG(z,t)\ne0$. For $m$ simultaneous zero ages,
partition the incidence set by their $m$ orders. For a fixed
order tuple, at any point in this set the equations
$\partial_{t_i}^{r_i-1}G(z,t_i)=0$, $1\le i\le m$,
have an invertible diagonal time derivative matrix. The implicit
function theorem represents their solution set locally as a
$C^1$ graph of the $m$ ages over the $z$ variables.
All incidence points of that order stratum in this neighborhood
belong to that graph; lower derivative conditions need not be
solved to obtain this inclusion. Second countability supplies a
countable subcover for each stratum, and there are countably many
order tuples. Thus the projection of the incidence set into $I^m$
is contained in a countable union of local $C^1$ images of
$q$-dimensional charts. Such images are Lebesgue null when $m>q$,
by locally Lipschitz chart bounds.

For injectivity take
$P=\{(g,h)\in\mathbb R^{2n}:g\ne h\}$ and
$G((g,h),t)=f_g(t)-f_h(t)$. Proposition 66.5 and analyticity
ensure that no section vanishes identically on $I$; here $q=2n$.
For immersion take $P=\mathbb R^n\times S^{n-1}$ and
$G((g,\xi),t)=D_gf_g(t)\xi$; now $q=2n-1$, and again
Proposition 66.5 excludes identically zero sections. For $n=1$
the sphere is the two-point zero-dimensional manifold. With
$m=2n+1$ both bad projections are null. Repeated ages also lie
in a null set. This proves the simultaneous global assertions.

For a fixed $g$, the $n$ scalar functions
$t\mapsto\partial_{g_{v_j}}f_g(t)$ are linearly independent
on $I$. Their evaluation vectors therefore span $\mathbb R^n$;
otherwise a fixed nonzero vector orthogonal to their span would
give a vanishing time section. Some $n$-age evaluation determinant
is nonzero. That determinant is analytic on the connected open
set $I^n$, so its zero set is null. The inverse function theorem
gives the last local assertion.

For the compact inverse estimate in (66.31), immersion makes
the smallest singular value uniformly positive on the compact
box. Uniform continuity of the derivative gives a common lower
Lipschitz bound for sufficiently close ground pairs by Taylor
expansion along their straight segments. For pairs separated by
a fixed positive distance, the ratio of data distance to ground
distance has a positive minimum by compactness and injectivity.
A bounded derivative gives the forward Lipschitz bound. $\square$

This generic design permits any prescribed positive interval,
including intervals far from zero. Its $2n+1$ sufficient count
is not an optimal count theorem for this graph family. Theorem
66.1 proves the optimal count $n$ when sufficiently early ages
are allowed, and adds their exact logarithmic stability cost.
The general analytic finite-experiment mechanism in this companion
is established prior art, as specified in §66.9.

### 66.8. An exact symmetry obstruction when pairs coincide

**Proposition 66.7 (Labelled all-time aliases on identical arms).**
There is a fixed positive physical metric graph with two unknown
grounds at vertices with the same $(d_v,k_v)$ such that distinct
labelled ground vectors have identical observed heat at every
positive age, and identical cumulative heat and self-impedance.

*Proof.* Take a star observed at its center $o$, with two identical
arms ending at $u$ and $v$. Give the arms equal positive length,
conductivity and density, and their leaves equal positive dynamic
masses. Fix the center mass and ground, and make any additional
arms and grounds invariant under exchanging these two arms.
The unitary $T$ that exchanges their edge functions and leaf
coordinates preserves the physical Hilbert norm and matching
form domain, fixes $b_o$, and satisfies

$$
T A_{(g_u,g_v)}T^{-1}=A_{(g_v,g_u)}.
\tag{66.32}
$$

For any distinct finite nonnegative $g_u,g_v$, functional calculus
therefore gives

$$
\begin{aligned}
K_{(g_u,g_v)}(t;o,o)&=K_{(g_v,g_u)}(t;o,o),&&t>0,\
W_{(g_u,g_v)}(t)&=W_{(g_v,g_u)}(t),&&t>0,\
Z_{(g_u,g_v)}(s;o,o)&=Z_{(g_v,g_u)}(s;o,o),&&s>0.
\end{aligned}
\tag{66.33}
$$

The two unknown leaves both have $(d,k)=(L,1)$. The graph,
every edge coefficient and every mass are unchanged; only the
two labelled grounds are swapped. All grounds may be chosen
strictly positive, and both vectors can lie in a common
swap-invariant full-dimensional compact box. $\square$

This is an actual all-time symmetry, not just a cancellation of
the leading asymptotic determinant. Conversely, coincidence of
some pairs does not by itself prove an alias: subleading path
data can separate nonsymmetric configurations. The distance-and-hop
condition is sufficient, and this section does not classify all
graphs failing it. Unknown edges, unknown masses, changing topology,
optimal port placement, constrained low-spectrum manifolds, and
statistical precision for estimating the individual readings are
separate problems.

### 66.9. Sources, prior art and the verification boundary

The owner-designated mathematical inputs, both dated 9 December
2026, are <code>instantaneous-sharp-heat-design-owner-proof.txt</code>
and <code>fixed-graph-heat-recovery-owner-proof.txt</code>, in
<code>fixed-graph-finite-recovery-and-petz-20261209</code>.
Their respective SHA-256 values are
<code>195055c23f4f8754d04cb67356e2062e38dfcb885d32c886c84cb64e648efa03</code>
and
<code>2538e0f17224c0d12995766ede44b324f2d6407078553719eb5f9a4d9e843588</code>.
The first supplies the exact-$n$ instantaneous and cumulative
design, uniform complex walk estimate, saddle constant and tie-block
argument; the second, parts A–B, supplies all-time and generic-age
recovery, and part C supplies the cofactor identities used here.
These contributions are attributed to those owner sources. The
publication worker independently rederived their arguments and
expanded the proofs; editorial verification is not a separate
priority claim.

At the requested Theory pin
<code>d42439ed92d0bada49df62728e95d8b5a697595a</code>, the original
volume containing §§63–64 has Git blob
<code>f29ff7aaced16ca77c92128e62f776fc53571883</code> and SHA-256
<code>f5547502aa6cddd089549781635467e0119a96701da78c29b7e177f391102773</code>.
The present continuation containing §65 has blob
<code>225c05c6c653ac5e61dbfe291034d8e97cf955fe</code> and SHA-256
<code>2eab578ccb22fe163a7297c4771edeb608e16bcd4a9c4c5264cd93a51cf629d3</code>.
The citations above refer to those exact versions. In particular,
(63.1)–(63.3) supply the dynamic-mass physical normalization,
(63.7)–(63.8) the actual heat derivative, Theorem 63.2 the
all-vertex scalar-count benchmark, Theorem 63.6 its calibrated-path
one-port result, and Proposition 63.8 its all-time endpoint boundary.
Theorem 64.1 is the existential one-port finite-design alias;
Theorem 65.1 extends that existential result to full partial-port
matrices. Its short-support and absolutely convergent Bromwich
methods are antecedents for the analytic setting, while Theorem
65.7 gives the complementary local fixed-interval example.

The primary-source comparisons are as follows. A checked abstract
is identified as such; conclusions from an unexamined full text
are not attributed to it.

| Source and checked version | Exact role and limits |
| --- | --- |
| [E. D. Sontag, *For differential equations with r parameters, 2r+1 experiments are enough for identification*, arXiv:math/0111135v2](https://arxiv.org/abs/math/0111135v2), §§1.1–1.2, Theorems 1–2, Remark 1.2 and §2 | <code>literature-attested</code>: for analytic response maps on a finite-dimensional parameter space, generic full-measure sets of $2r+1$ experiments distinguish all distinguishable parameter pairs. The no-input example explicitly treats experiments differing only in the final observation time; Remark 1.2 includes that time as an experiment coordinate. Thus identification by finitely many sampled times and its generic $2n+1$ mechanism are prior art. This is finite-time sampling of continuous evolution, not a theorem about an arbitrary discrete-time recurrence. The abstract-response Theorem 2 is the relevant comparison for an infinite-dimensional PDE with finitely many parameters; no finite-dimensional state assumption is imposed on this heat operator by analogy. Theorem 66.6 also proves immersion and compact inverse bounds directly. Sontag's general-class sharpness of $2r+1$ does not assert sharpness for this graph family. |
| [S. Avdonin and J. Bell, *Determining a distributed conductance parameter for a neuronal cable model defined on a tree graph*, Inverse Problems and Imaging 9 (2015), 645–659](https://doi.org/10.3934/ipi.2015.9.645), official publisher abstract | <code>literature-attested</code>: a pre-existing metric-tree diffusion inverse problem, with unique reconstruction of a spatially distributed conductance parameter by the boundary control method. The checked abstract establishes this PDE identification context; it is not evidence for the exact-$n$ one-port dynamic-mass Robin heat-age theorem or its sharp cost here. |
| [S. Avdonin, P. Kurasov and M. Nowaczyk, *Inverse problems for quantum trees II: Recovering matching conditions for star graphs*, Inverse Problems and Imaging 4 (2010), 579–598](https://doi.org/10.3934/ipi.2010.4.579), official publisher abstract | <code>literature-attested</code>: recovery of a star-graph Schrödinger operator, including its central matching conditions, from the Titchmarsh–Weyl matrix or dynamical response, even a specified reduced principal block. Such full response data differ from $n$ scalar heat ages and from the positive dynamic vertex masses used here. |
| [S. Avdonin, V. Mikhaylov and K. Nurtazina, *On inverse dynamical and spectral problems for the wave and Schrödinger equations on finite trees. The leaf peeling method*, arXiv:2505.07466v1](https://arxiv.org/html/2505.07466v1), introduction and §2, (2.1)–(2.12) | <code>literature-attested</code>: tree inverse PDE context with edge-only Hilbert space, continuity and internal Kirchhoff conditions, Dirichlet spectral data and a prescribed-value-to-derivative dynamical response. These hypotheses and observations are kept distinct from this fixed-coefficient Robin current-to-temperature heat experiment. |
| [O. Post, *Spectral analysis of metric graphs and related spaces*, arXiv:0712.1507v2](https://arxiv.org/abs/0712.1507v2), §3, Example 3.10, Remark 3.11 and §4 | <code>literature-attested</code>: metric-graph operators and exact edge/discrete spectral correspondence in their specified edge-only setting. The vertex space in that construction is not a substitute for the positive dynamic masses in (63.1). Its spectral and index results do not supply this finite-age inverse theorem. |
| Theorems 66.1 and 66.6, Lemmas 66.2–66.4 and Propositions 66.5 and 66.7 | <code>repo-derived</code>: the owner-source fixed-graph recovery results and their proofs as given in this section, with the generic identification framework credited to Sontag. Bounded perturbation calculus, Fourier inversion, Rolle's theorem, rearrangement, cofactor inversion and invariance of domain are standard tools. No <code>suspected-novel</code> priority classification or exhaustive literature claim is made. |

**Production and review provenance.** The local writing context is
<code>skills/theory-volume-template/SKILL.md</code> with its
<code>APPEND.md</code> append discipline. One Codex publication
worker read the owner sources and exact pinned Theory objects,
checked retained primary originals and official publisher pages,
rederived the analytic proofs, and prepared this append serially.
There was no delegated proof or review seat, blind cross-model
comparison, sshx review, or external referee. Independence means
checking the supplied reasoning, not independent authorship of its
results or model-diverse consensus. The separate source-evidence
artifact records the exact bytes, hashes and retrieval references.

**Verification boundary.** The mathematical check covers the
right-half-plane relative error, loop and parallel-edge handling,
addition of shortest-path ties, actual-time saddle inversion and
its Gaussian constant, uniform integration to cumulative heat,
all simultaneous segment averages and their sorted tie-block
minors, the sharp cofactor maximization, the dimension obstruction,
complete-curve separation, the generic incidence argument and the
exact branch-permutation alias. A separate finite exact-rational
cross-check covers 840 cofactor and sorted-assignment cases for
$1\le n\le7$, including ties; the general identities are proved
in (66.28)–(66.29), rather than inferred from these cases.
The arguments in this section are ordinary analytic proofs.

## 追加锚（本行以下为增补区）

## 67. Sharp finite-noise recovery on the same early heat design

**Theorem 67.1 (Deterministic and Gaussian minimax scales).** Take either
of the two physical $n$-reading designs of §66. Let $\mathcal K$ be its
fixed full-dimensional compact ground box and let $L_\epsilon$ be the
sharp Euclidean inverse Lipschitz constant. In the experiment
$Y=F_\epsilon(g)+Z$, measure error by the expected Euclidean distance
to $g$. With $Z$ an adversarial vector of norm at most $\delta$, or
a single isotropic Gaussian vector of standard deviation $\delta$,
the minimax risk satisfies, for all sufficiently small $\epsilon>0$
and every $\delta>0$,

$$
 c\min(1,\delta L_\epsilon)
 \le \mathfrak R_\epsilon(\delta)
 \le C\min(1,\delta L_\epsilon).
\tag{67.1}
$$

The constants are positive and independent of $\delta,\epsilon$.
Writing $B=d_1^2/a_1+\sum_{j=2}^n(d_j^2-d_{j-1}^2)/a_j$, if
$\epsilon\log\delta_\epsilon\to-R$ with $R\in[0,\infty]$, then

$$
 \lim_{\epsilon\downarrow0}\epsilon\log \mathfrak R_\epsilon(\delta_\epsilon)
 =-(R-B)_+.
\tag{67.2}
$$

*Proof.* Each Jacobian minor and each segment-average minor in §66 has
the same leading coefficient, sign and scale as the corresponding
minor at any one interior point $g_0$. This follows from the sorted
permutation expansion, including its nonzero determinants within
equal-distance groups. Cofactor inversion therefore gives entrywise
uniform relative convergence of the inverse segment-average and local
Jacobian matrices to $J_\epsilon(g_0)^{-1}$, meaning that their
entries are the corresponding entries of $J_\epsilon(g_0)^{-1}$
times $1+o(1)$. All entries are nonzero for small $\epsilon$.
In fixed dimension the operator-norm difference is
$o(\|J_\epsilon(g_0)^{-1}\|)$, uniformly. Line integration and the
actual directional derivative at $g_0$ give
$L_\epsilon\sim\|J_\epsilon(g_0)^{-1}\|$.

For the upper bound take a measurable least-residual fit in
$\mathcal K$, which exists by compactness and the measurable maximum
theorem. The data distance between the fit and $g$ is at most
$2\|Z\|$, by the optimality of the fit and the triangle inequality.
Thus the error is bounded by $2L_\epsilon\|Z\|$ and by the fixed
diameter of $\mathcal K$. In the Gaussian case,
$\mathbb E\|Z\|=\delta\mathbb E\|G\|$ for a standard $n$-dimensional
Gaussian vector $G$.

Put $r=\operatorname{dist}(g_0,\partial\mathcal K)>0$. Every point in
the open data ball of radius $r/L_\epsilon$ about $F_\epsilon(g_0)$
lies in the image of the interior. Indeed the image is compact, its
interior-parameter image is open, and boundary-parameter images are
at data distance at least $r/L_\epsilon$. A radial segment inside the
ball cannot meet a first exit point. Pick a maximal absolute entry of
$J_\epsilon(g_0)^{-1}$, which is at least
$\|J_\epsilon(g_0)^{-1}\|/n$. Move along its data-coordinate direction
for a distance $b=\min(\delta,r/(2L_\epsilon))$. The local inverse
derivative of the corresponding parameter coordinate keeps the same
sign and at least a fixed fraction of that entry along the entire
segment, by the uniform cofactor comparisons. Integrating gives two
parameters with separation at least $cL_\epsilon b$.

Their midpoint data reply is admissible in the bounded-noise
experiment, so the triangle inequality gives at least half their
parameter separation for worst-case expected error. In the Gaussian
experiment their observation laws have KL divergence
$b^2/(2\delta^2)\le1/2$. Pinsker's inequality bounds total variation
by $1/2$. The two-point loss bound, obtained by integrating the
triangle inequality against the smaller of the two densities, gives
at least one quarter of their separation as the maximum risk. This
also holds for randomized estimates. The two physical parameters are
fixed before any noise or private seed. Combining the bounds gives
(67.1), and the inverse exponent of §66 then gives (67.2). $\square$

## 追加锚（本行以下为增补区）

## 68. Optimal Gaussian recovery within a shrinking heat window

**Theorem 68.1 (Sharp causal risk on a fixed physical graph).** Use the graph, ground box and distinct pairs $(d_j,k_j)$ of §66. Choose either the instantaneous or cumulative self-heat throughout, writing its value as $F_g(t)$. A policy makes $q\ge n$ queries at ages $0<t\le T$. Each reply is $F_g(t)+\delta G$, where $G$ is a fresh independent standard normal. The policy may choose the age as a Borel function of a private seed and of the past replies. Repetitions mean independent replies at the same age. Measure risk by worst-case expected Euclidean ground error, and take its infimum $R(T,q,\delta)$ over policies and estimators.

Write $D=\max_jd_j$ and let $p_*$ be the largest instantaneous or cumulative derivative power from §66 among the vertices at distance $D$. If the distances are pairwise distinct, for all sufficiently small $T>0$ and all $q\ge n,\delta>0$,
$$
R(T,q,\delta)\asymp
\min\!\left(1,\frac{\delta}{\sqrt q}\,T^{-p_*}e^{D^2/T}\right),
\tag{68.1}
$$
with constants independent of $T,q,\delta$. A deterministic design uses $n$ distinct ages with reciprocals $1/T+b_i$ for any fixed distinct nonnegative $b_i$, followed by equal replication up to rounding. In both modalities $p_*=1$ or $2$ at the observed vertex if $D=0$. For $D>0$, $p_*=\tfrac52+2k_*$ for instantaneous heat and $p_*=\tfrac92+2k_*$ for cumulative heat, with $k_*$ the associated number of edges.

For arbitrary distinct pairs $(d_j,k_j)$, including repeated distances, let $q_T\ge n$ and $\delta_T>0$ satisfy $T\log(\delta_T/\sqrt{q_T})\to-r$ for $r\in[0,\infty]$. Then
$$
\lim_{T\downarrow0}T\log R(T,q_T,\delta_T)=-(r-D^2)_+.
\tag{68.2}
$$
A deterministic design with $n$ distinct ages also attains this limit.

*Proof.* Choose a deepest vertex with derivative power $p_*$ and vary only its ground from a fixed interior point. The uniform derivative asymptotic of §66 and monotonicity of $t^{p_*}e^{-D^2/t}$ imply
$$
\sup_{g,\ 0<t\le T}|\partial_{g_*}F_g(t)|\le C\,T^{p_*}e^{-D^2/T}=:C\,S_*(T).
$$
Choose two parameters before the seed is drawn with separation $h=c\min(1,\delta/(\sqrt q S_*(T)))$ in this coordinate. Choose the positive constant $c$ below the distance from the fixed interior point to either endpoint of its coordinate interval. At every history and seed both conditional observation laws use exactly the same policy-selected age. Their conditional KL divergence is bounded by $C^2 h^2 S_*(T)^2/(2\delta^2)$. The chain rule, with the seed included in the transcript and having the same law under both parameters, bounds its KL divergence by $1/2$ after decreasing $c$ if needed. Pinsker and the two-point loss bound in §67 give $R\gtrsim h$. The argument also applies to stopping in at most $q$ queries by using a shared dummy reply after stopping. For the upper bounds below, let each of the $n$ distinct ages be repeated $\lfloor q/n\rfloor$ times. The mean noise vector has independent components with standard deviation at most $\sqrt{2n}\delta/\sqrt q$. A measurable least-residual fit on the box has expected error at most a constant times $\min(1,\delta L_T/\sqrt q)$, where $L_T$ is the inverse Lipschitz constant of the $n$-age design.

For distinct distances, take $t_i=(T^{-1}+b_i)^{-1}$ and set $S_j(T)=T^{p_j}e^{-d_j^2/T}$. The sign-reversed Jacobian, and every segment average, multiplied on the right by $\operatorname{diag}(S_j(T)^{-1})$ converges uniformly to the matrix $(C_j e^{-b_i d_j^2})_{ij}$, with $C_j$ the positive constants of §66. The limit is invertible. Indeed, a nonzero linear combination of $n$ exponentials with distinct real rates has at most $n-1$ distinct real zeros. Divide by its least-rate exponential and apply Rolle's theorem and induction to its derivative, with a nonzero constant as the one-term case. Therefore every averaged Jacobian is invertible for small $T$, with its inverse norm bounded by $C'/\min_j S_j(T)=C'/S_*(T)$. Segment integration then gives the desired global inverse estimate and the upper bound in (68.1).

For distinct pairs with repeated distances, for each integer $m\ge2$ choose fixed multipliers $a_{m,i}=1-(n-i)/(mn)$ for $1\le i\le n$. They are increasing, positive, and at most one. For this fixed $m$, §66 gives injectivity for all sufficiently small $T$ and
$$
T\log L_T^{(m)}\longrightarrow
B_m=d_1^2/a_{m,1}+\sum_{j=2}^n(d_j^2-d_{j-1}^2)/a_{m,j}.
$$
Choose a strictly decreasing sequence $\tau_m\downarrow0$ such that for all $0<T\le \tau_m$ that design is injective and $T\log L_T^{(m)}\le B_m+1/m$. For $\tau_{m+1}<T\le\tau_m$ use its ages $a_{m,i}T$. The choices depend only on the known graph, box and window. Since $B_m\to D^2$, this deterministic design has $\limsup T\log L_T\le D^2$. The preceding two-point bound and least-residual fit now give (68.2), with the extended-real value when $r=\infty$. $\square$

## 69. Exact one-port fibres on a fixed equal-length metric star

**Theorem 69.1 (Ground identification on equal thermal arms).** Take a finite star with one observed centre $o$, no other edges, common positive thermal edge length $\ell$, and fixed positive conductivities, densities and vertex masses. Fix the ground at the centre. Write $a_i=\sqrt{c_i\rho_i}$, $b_i=a_i/m_i$, $w_i=a_i^2/m_i$, and $p_i=g_i/m_i$ for each leaf. For a nonnegative labelled leaf ground vector $g$ form the finite atomic measures
$$
\mu_b(g)=\sum_{i:\ b_i=b}w_i\delta_{p_i}.
$$
Any two such ground vectors have identical one-port heat curves exactly when all their $\mu_b$ are equal. The same criterion holds for cumulative heat curves and one-port positive-shift impedance curves. On the entire nonnegative orthant this experiment is injective on labelled grounds exactly when each group $\{i:b_i=b\}$ has distinct subset sums of its known weights, including the empty subset. At a given ground vector the full curve has injective ground differential exactly when the $p_i$ in each group are pairwise distinct. Thus distinct relaxation coefficients $b_i$ give exact identification and immersion even when every distance and edge count agrees.

*Proof.* Write $z=\sqrt s>0$. The diagonal entry for leaf $i$ in the exact vertex current matrix is $m_i z^2+g_i+a_i z\coth(\ell z)$ and its off-diagonal coupling to $o$ is $-a_i z\operatorname{csch}(\ell z)$. At the centre put $N_{oo}=m_o z^2+g_o+\sum_i a_i z\coth(\ell z)$. Exact elimination of the leaves gives
$$
Z_g(s;o,o)^{-1}
=N_{oo}-(z\operatorname{csch}(\ell z))^2
   \sum_i \frac{w_i}{z^2+b_i z\coth(\ell z)+p_i}.
\tag{69.1}
$$
The two functions $z^2$ and $z\coth(\ell z)$ satisfy no nonzero polynomial identity with real coefficients on $z>0$. In fact substitution of $X=z^2$, $Y=zC$ in a nonzero $P(X,Y)$ gives a nonzero polynomial in $z,C$ by collecting powers of $C$. Substitute $C=(1+u)/(1-u)$ and clear the denominator to get a nonzero polynomial $Q(z,u)$, since the rational substitution is invertible. If $Q(z,e^{-2\ell z})$ vanished on $z>0$, divide by the lowest exponential with nonzero polynomial coefficient. Its coefficient would be exponentially small as $z\to\infty$ while being a nonzero polynomial, which is impossible.

Equality of the measured curves gives equality of their resolvents by the Laplace transform. Conversely, the positive-shift resolvent determines the continuous heat curve by uniqueness of the Laplace transform, and integrating or differentiating gives the cumulative version. By (69.1) and polynomial independence, equality of the resolvents is equivalent to an identity of rational functions in independent variables $X,Y$:
$$
\sum_i \frac{w_i}{X+b_iY+p_i}
=\sum_i \frac{w_i}{X+b_iY+\widetilde p_i}.
$$
Group identical linear factors. On clearing denominators and restricting to the line $X+bY+p=0$, the other distinct factors restrict to nonzero polynomials. Hence the coefficient of $(X+bY+p)^{-1}$ agrees on the two sides for every pair $(b,p)$. This is exactly equality of the weighted measures and it suffices for equality of the curves. If all subset sums in a group are distinct, each mass at each location identifies its labelled subset. If two distinct subset sums coincide, delete the intersection to obtain disjoint nonempty equal-weight subsets. Assign two different positive ground rates to those two sets and exchange their rates to get an identical curve from different labelled grounds on the same graph.

A directional derivative of the sum in (69.1) is a sum with denominators $(X+b_iY+p_i)^2$ and coefficients $-w_i\,\dot g_i/m_i$. The same argument after clearing squared denominators shows that its kernel consists exactly of directions whose coefficients sum to zero within each set of identical $(b_i,p_i)$. Multiplication by the nonvanishing factors when differentiating (69.1) preserves this kernel. Analyticity in the grounds and the Laplace transform transfer the derivative criterion to heat and cumulative heat. $\square$

Take three arms with physical length one, $c_i=\rho_i=m_i=i$ for $i=1,2,3$, and any fixed positive centre mass and ground. The thermal lengths are all one, the $b_i$ all equal one, and the weights are $1,2,3$. The labelled ground vectors $(1,2,6)$ and $(2,4,3)$ both give $\mu_1=3\delta_1+3\delta_2$. The three arms have distinct conductivities and masses, so every physical automorphism fixing the centre also fixes each leaf. This all-time alias arises from equality of subset weights.

**Theorem 69.2 (Two early heat ages with completely tied paths).** In Theorem 69.1 take exactly two leaves with $b_1\ne b_2$. Fix any full-dimensional compact box of leaf grounds and any $0<a'_1<a'_2$. For either instantaneous or cumulative heat, the two readings at $a'_1T,a'_2T$ give a global bi-Lipschitz map on the box for sufficiently small $T>0$. The number of readings is minimal among continuous scalar observations. For the sharp Euclidean inverse Lipschitz constant of either design,
$$
\lim_{T\downarrow0}T\log L_T=\ell^2/a'_1.
$$

*Proof.* Put $b_o=\sum_i a_i/m_o$ and $C_i=2a_i/(m_o m_i)$. In the half-plane of §66, the exact leaf elimination gives the transfer
$$
Z_g(s;o,i)=Z_g(s;o,o)\frac{a_i z\,\operatorname{csch}(\ell z)}
                                  {m_i z^2+g_i+a_i z\coth(\ell z)}
=C_i z^{-3} e^{-\ell z}
   \left(1-\frac{b_o+b_i}{z}+O(|z|^{-2})\right).
$$
Here the leaf corrections to $N_{oo}$ are exponentially small relative to its leading term, and all error estimates are uniform in the box. Squaring and dividing by $C_i^2$, the instantaneous derivative transform is
$$
e^{-2\ell z}\left(s^{-3}-2(b_o+b_i)s^{-7/2}+O(|s|^{-4})\right),
$$
where the error after multiplication has absolute bound $C|s|^{-4}e^{-2\ell\operatorname{Re}z}$. For cumulative heat divide the whole transform by $s$. Let $A(t),B(t)$ be the inverses of $e^{-2\ell\sqrt s}s^{-\alpha}$ and $e^{-2\ell\sqrt s}s^{-\alpha-1/2}$ with $\alpha=3$ or $4$, respectively. The saddle from §66 applies with either exponent in place of $2+k_v$. It gives
$$
A(t)\sim\frac{(t/\ell)^{2\alpha-3/2}}{\sqrt{\pi\ell}}\,e^{-\ell^2/t},
\qquad
\frac{B(t)}{A(t)}\sim t/\ell.
$$
For the error bound on the contour $s=x^2+ix^{3/2}u$ with $x=\ell/t$, its absolute integrand including $dy$ is bounded by a constant times
$$
x^{-2(\alpha+1)+3/2}e^{-\ell^2/t}
\left(e^{-c_\ell u^2}+e^{-c_\ell\sqrt{|u|}}\right)\,du .
$$
This uses $|s|\ge x^2$ and the real-part gap (66.17), uniformly in the grounds. Integration gives $O(t^2 A(t))$. Thus, after dividing its row at age $t$ by $A(t)$ and its column $i$ by $C_i^2$, each local or segment-average sign-reversed Jacobian has entries
$$
1-2(b_o+b_i)\frac{B(t)}{A(t)}+O(t^2).
$$
At $a'_1T,a'_2T$ the determinant is $-2(b_2-b_1)(a'_2-a'_1)T/\ell+o(T)$, uniformly in all segments. Restoring the factors gives global injectivity and the inverse Lipschitz upper bound by segment integration. The largest cofactor is of order $A(a'_2T)$, and the determinant of the physical Jacobian is of order $T A(a'_1T)A(a'_2T)$. This bounds the average inverse norm by a constant times $1/(T A(a'_1T))$, and gives the same order for the actual inverse derivative at any interior ground. The latter bounds the sharp global constant below. Invariance of domain gives minimality as in §66. $\square$

**Corollary 69.3 (Exact recovery criterion for the grounded flux index).** Suppose the centre in Theorem 69.1 has fixed positive ground. Its complete one-port heat curve determines the grounded flux index on the full nonnegative leaf-ground orthant if and only if, in every equal-$b_i$ group, any two subsets of equal weight have equal cardinality. There is an all-time ambiguous pair with every positive ground at least one and with no physical automorphism interchanging any arms.

*Proof.* By Theorem 69.1 the data determine the mass at zero in each $\mu_b$. It is the sum of the weights of exactly the ungrounded leaves in that group. It determines the number of ungrounded leaves if the stipulated equal-cardinality property holds. Hence the data determine the number $G$ of positive grounds, including the centre. The corollary uses the actual ground-current complex of [Theorem 54.1](METRIC_HIDDEN_BETTI_SENSOR_AND_FREQUENCY_COUNTS.md#54-physical-grounded-flux-hodge-pairing-and-the-hard-clamp-boundary). Since the graph is a tree and $G>0$, its grounded flux kernel has dimension $G-1$ and its paired heat supertrace is $1-G$ at every positive age.

If a group has equal-weight subsets of unequal cardinality, delete the common part and assign rates $0$ and $1$ to the two remaining subsets, then interchange these rates. The two configurations produce the same $\mu_b$ in every group but different $G$. In the physical three-arm example following Theorem 69.1, fix the centre ground at one and take leaf grounds $(0,0,3)$ and $(1,2,0)$. Both have $\mu_1=3\delta_0+3\delta_1$, while their total ground counts are $2$ and $3$, their flux kernel dimensions are $1$ and $2$, and their heat supertraces are $-1$ and $-2$. The two means coincide for every instantaneous or cumulative one-port query, so any causal observation policy with the same added noise law under both models has identical transcript laws. Its maximum binary error is at least $1/2$, attained by an independent fair guess. The noiseless complete curve gives the same lower bound. $\square$

Three leaves are minimal for this ambiguity in the star model. After removing the common part of two equal-weight subsets, positivity makes both disjoint subsets nonempty. Unequal cardinalities then require at least three leaves.

These results use the dynamic-mass physical operator of §65 and the walk and contour estimates of §66. The perturbation and statistical arguments in Theorems 68.1, 69.1 and 69.2 received independent ordinary proof review. Corollary 69.3 uses the established grounded flux pairing on the same exact physical fibre.

## 追加锚（本行以下为增补区）
## 70. Three equal thermal arms need four early ages

Use the physical finite-mass metric star of Theorem 69.1 with three length-one edges, $c_i=\rho_i=i$, leaf masses $m_i=1$ for $i=1,2,3$, and centre mass $m_o=6$ and ground $g_o=1$. Its common thermal length is one and its leaf relaxation coefficients are $b=(1,2,3)$. Write $p_i=g_i$ and take the fixed box
$$
\mathcal B=(1,1,4)+[-1/100,1/100]^3.
$$
The complete centre curve determines $p$ by Theorem 69.1. Let $G(p,t)$ denote either the instantaneous centre heat or its integral over ages from zero to $t$. The convention for the centre input and output is that of §66.

**Theorem 70.1 (Three ages fail and four attain on the same physical star).** For every fixed positive triple of distinct age ratios, the map from $\mathcal B$ to the three readings at those ratios times $T$ fails injectivity for all sufficiently small $T$. It has a fold in the interior, with two distinct positive ground vectors giving exactly the same readings. For every fixed $0<a_1<a_2<a_3<a_4$, the four readings at $a_jT$ are globally bi-Lipschitz on $\mathcal B$ for sufficiently small $T$. If $L_T$ is the best Euclidean inverse Lipschitz constant of the four-reading map and $\alpha=3$ for instantaneous or $\alpha=4$ for integrated heat, then
$$
 L_T\asymp \frac{1}{T^3 A_\alpha(a_1T)},\qquad
 A_\alpha(t)=\mathcal L^{-1}[e^{-2\sqrt s}s^{-\alpha}](t)
 \sim \frac{t^{2\alpha-3/2}e^{-1/t}}{\sqrt\pi}.
$$
Constants may depend on the fixed ratios and the observation convention. In particular $\lim_{T\downarrow0}T\log L_T=1/a_1$.

*Proof.* Set $z=\sqrt{s}$ and normalize column $i$ of the sign-reversed Jacobian by the positive constant $C_i^2$, with $C_i=2i/6$. The exact transfer in §69 and the derivative identity of §66 show that the Laplace transform of this column is
$$
 e^{-2z}s^{-\alpha}\left[
 (1+b_o/z+p_o/z^2)^{-2}(1+b_i/z+p_i/z^2)^{-2}
 +O(|z|^{-4})\right],
$$
where $b_o=\sum_i a_i/m_o=1$ and $p_o=g_o/m_o=1/6$. In this formula $a_i=\sqrt{c_i\rho_i}$ denotes arm admittance as in §69 and $b_i=i$. The age ratios will only be used to evaluate the inverse transform. Indeed $\coth z=1+O(e^{-2\operatorname{Re}z})$ and $\operatorname{csch}z=2e^{-z}(1+O(e^{-2\operatorname{Re}z}))$, and the corrections to the centre diagonal inverse from leaf elimination are exponentially small in $\operatorname{Re}z$. These terms are $O(|z|^{-4})$ in the right half-plane used in §66. The algebraic remainders and their first ground derivatives have the same bound uniformly on a fixed neighborhood of the box. This follows by differentiating the rational factors, or by the identical large-\(z\) expansions on a small complex neighborhood of the box and Cauchy's estimate. The derivative transform uses a square rather than a modulus square because both ordered transfers agree as holomorphic functions by symmetry of the vertex current matrix.

For any fixed list of $m=3$ or $4$ distinct ages $r_jT$, define the matrix $U_T$ with entries $A_{\alpha+k/2}(r_jT)/A_\alpha(r_jT)$ for $0\le k<m$. Along the saddle contour from §66, a remainder bounded by $C|z|^{-m}|e^{-2z}s^{-\alpha}|$ inverts to $O(t^m A_\alpha(t))$. In detail, choose $s=t^{-2}+it^{-3/2}u$. The absolute inverse integral, including $|ds|$, is bounded by a constant times $t^{2\alpha+m-3/2}e^{-1/t}$ times the integral of $e^{-c u^2}+e^{-c\sqrt{|u|}}$. This uses $|s|\ge t^{-2}$ and (66.17), with the two majorants controlling the inner contour and its tails respectively. The same bound applies after one ground derivative. Comparing with the positive saddle equivalent for $A_\alpha$ gives the stated estimate uniformly on the box. Moreover $U_T\operatorname{diag}(1,T^{-1},\ldots,T^{-(m-1)})$ tends to the Vandermonde matrix $(r_j^k)_{j,k}$. Divide the heat readings by $A_\alpha(r_jT)$, multiply by $U_T^{-1}$, and remove the common centre series by left-multiplying by the inverse of the lower triangular matrix with entry $[w^{k-j}](1+b_o w+p_o w^2)^{-2}$ at row $k$, column $j\le k$, and zero otherwise. This is an invertible fixed matrix because the diagonal entries are one. A fixed reference reading may be subtracted first to fix the additive constants. With the sign reversed, the resulting maps converge in $C^2$ on the box to maps with Jacobian rows
$$
 \left(C_i^2 h_k(b_i,p_i)\right)_{i=1}^3,\quad
 h_0=1,\quad h_1=-2b_i,\quad h_2=3b_i^2-2p_i,\quad
 h_3=-4b_i^3+6b_i p_i .
$$
For $m=3$ truncate the expansion at $h_2$. The stated convergence is uniform, since after multiplication by $U_T^{-1}$ the row-$k$ error is $O(T^{m-k})$ and the centre transformation has bounded coefficients.

The first two limiting rows are constant and linearly independent. Their common null line is spanned by $h=(1/C_1^2,-2/C_2^2,1/C_3^2)$. The third row evaluated on $h$ vanishes at $p^*=(1,1,4)$, and the derivative along $h$ of that evaluation is $-2\sum_i C_i^2h_i^2<0$. To pass this to the actual map, take local domain coordinates given by its first two transformed readings relative to $p^*$ and a fixed linear coordinate along $h$ with origin at $p^*$. The coordinate map is locally invertible for all small $T$ with uniformly bounded inverses on a common neighborhood by the inverse function theorem with $C^2$ convergence. In those coordinates the third reading as a function of the last coordinate at the first two fixed readings has a nondegenerate interior local maximum. Indeed its derivative at zero tends to zero and its second derivative stays strictly negative on a fixed small interval. The derivative is positive and negative at the two endpoints, respectively, for all sufficiently small $T$. The intermediate value theorem and strict concavity give its unique critical point there, and two nearby distinct coordinates on opposite sides attain the same values below the maximum. The transformed readings are related to the physical readings by an invertible affine map, so this is a true fold of the three-age experiment.

For four ages retain transformed rows $0,1,3$. At $p^*$ the last of these rows evaluated on $h$ is
$$
(-4+6)-2(-32+12)+(-108+72)=6 .
$$
Its variation on the box is at most $6(1+4+3)/100<1$. The limiting segment-averaged Jacobian for these rows is still invertible with a uniform inverse bound because its first two rows are constant and its last evaluation on $h$ remains positive. The same follows for the actual transformed matrix by uniform convergence. Integrating the Jacobian along each segment proves injectivity and a uniform transformed inverse Lipschitz bound. Restoring the physical scale bounds $L_T$ by $C/[T^3 A_\alpha(a_1T)]$, using the fixed ratios and the saddle asymptotics.

For the matching bound take the fold point of the last three ages. A unit tangent to the level set of their first two transformed readings at that point is in the kernel of all three raw derivative rows. The earliest age row after division by $A_\alpha(a_1 T)$ is within $O(T^3)$, in Euclidean operator norm, of a bounded linear combination of the last three likewise normalized rows. For each $T$ solve the exact three-by-three system matching $A_{\alpha+k/2}(a_1T)/A_\alpha(a_1T)$ for $k=0,1,2$ by the corresponding rows of the last three ages. Dividing each profile column by $T^k$ shows that the solution is uniformly bounded by the convergent nonsingular Vandermonde matrix. The first three profiles therefore cancel exactly and the uniform remainder is $O(T^3)$. Thus the four-reading derivative along the unit tangent has norm at most $C T^3 A_\alpha(a_1T)$. Taking the difference quotient of the sharp inverse inequality gives the claimed lower bound. $\square$

**Corollary 70.2 (Sharp noise transition for the four fixed ages).** Add independent real centered Gaussian noise of standard deviation $\delta$ to each of the four readings of Theorem 70.1. For Euclidean ground-vector loss the minimax expected risk on $\mathcal B$ has order
$$
 \min\{1,\delta/[T^3 A_\alpha(a_1T)]\}.
$$

*Proof.* Nearest-point fitting to the compact model image and the inverse inequality give the upper bound, with the diameter of the box as a cap. For the lower bound use the one-dimensional level curve at the fold for the last three ages. In the local coordinates of the theorem, the third transformed reading has uniformly negative second derivative and its maximum stays uniformly away from the ends of the coordinate interval. Choose points on the two sides with equal last-three readings and with displacement of order $d$ for any sufficiently small $d$, uniformly in $T$. This follows by choosing a deficit of order $d^2$ below the maximum and using Taylor's formula and the bounded local coordinate derivatives and inverses. For such a pair, the earliest raw means differ by at most $C d T^3 A_\alpha(a_1T)$ by the same three-profile matching and the uniform remainder for the segment-averaged Jacobian. Choose $d$ proportional to $\min\{1,\delta/[T^3 A_\alpha(a_1T)]\}$ with a sufficiently small constant. The transcript law for the chosen four fixed ages has covariance $\delta^2 I_4$. For $\delta>0$ the pair has relative entropy $\|G_T(p)-G_T(p')\|_2^2/(2\delta^2)$, which is uniformly small for the chosen proportionality constant. Pinsker's inequality and the testing reduction give a fixed positive lower bound on error. Noiseless recovery gives zero risk at $\delta=0$. The two-point reduction to parameter risk proves the bound. $\square$

**Corollary 70.3 (Three deterministic causal ages).** Fix a compact interval of positive age ratios and a positive minimum separation. Consider any deterministic protocol choosing each of its three age ratios from the earlier noiseless readings. Assume all three chosen ratios lie in the interval and have pairwise separation at least the specified minimum. For all sufficiently small $T$, with the threshold uniform across such protocols, two distinct points of $\mathcal B$ give the same complete transcript.

*Proof.* Run the protocol at $p^*=(1,1,4)$ and freeze the three ratios it chooses there. Restrict the model to the physical level set of the first two frozen readings equal to their values at $p^*$. On this set the same first two ratios and readings occur and the protocol chooses the same third ratio. Use the two-age transformation to make the first two readings into domain coordinates. Their leading Jacobian rows are the first two rows in Theorem 70.1. For the third reading, subtract the unique bounded combination of the first two normalized readings matching the profiles $k=0,1$. Divide the residual by its coefficient on profile $k=2$, which has order $T^2$ by the separated Vandermonde limit. Remove the remaining common centre coefficients by a bounded row operation. On the pinned level set, this transformed third coordinate differs from the third physical reading by an invertible affine change. The resulting three-coordinate map converges in $C^2$ to the same coefficient map as before. The convergence and the coordinate chart in the fold proof are uniform over the compact separated triples. Holding the first two coordinates at their values at $p^*$, the third coordinate has a strict interior maximum with equal-value points on either side. These points produce the same three readings and all the same causal query times. $\square$

## 追加锚（本行以下为增补区）
## 71. Complete cancellation of the first heat return

**Theorem 71.1 (An exact first-return alias with distinct centre curves).** In the physical star of Theorem 69.1 take common unit thermal lengths, relaxation coefficients $(b_1,b_2,b_3)=(5,6,7)$, and weights $(w_1,w_2,w_3)=(1/2,2/3,1/2)$. For example take length-one edges with $c_i=\rho_i=w_i/b_i$, leaf masses $m_i=w_i/b_i^2$, centre mass one and centre ground one. Let the two leaf vectors of ground divided by mass be $p^+=(4,8,10)$ and $p^-=(6,5,12)$. They have different complete one-port curves, yet the two first-return expansions agree to every algebraic order. In terms of the actual instantaneous kernels, as $t\downarrow0$,
$$
K_+(t;o,o)-K_-(t;o,o)\sim
  \frac{96}{\sqrt{2\pi}}(t/2)^{13/2}e^{-4/t}.
$$
For cumulative heat the equivalent is $96(t/2)^{17/2}e^{-4/t}/\sqrt{2\pi}$.

*Proof.* Write $Z_\pm$ for the centre resolvents. Put
$$
H(z,Y)=\sum_i w_i\left[
\frac1{z^2+b_iY+p_i^+}-\frac1{z^2+b_iY+p_i^-}
\right].
$$
At $Y=z$, the three summands factor over the positive roots $1,\dots,5$ with respective four-element denominator sets $\{1,2,3,4\}$, $\{1,2,4,5\}$ and $\{2,3,4,5\}$ in factors $z+j$. Their numerators are $1,-2,1$. With common denominator $\prod_{j=1}^5(z+j)$ the numerator is $(z+5)-2(z+3)+(z+1)=0$. Thus $H(z,z)$ vanishes identically. Since the physical first-return coefficients in the centre resolvent are obtained by replacing $\coth z$ by one in the leaf sum, its full algebraic series agrees. More explicitly, the exact identity in §69 gives
$$
Z_+-Z_-=Z_+Z_-z^2\operatorname{csch}^2 z\,H(z,z\coth z).
$$
The derivative $\partial_Y H(z,z)$, for large $z$ on the contours of §66, has expansion
$$
\sum_{i=1}^3 c_i'\big[-2b_i z^{-6}+6 b_i^2 z^{-7}+O(|z|^{-8})\big]
     =12z^{-7}+O(|z|^{-8}),\qquad c'=(1,-2,1).
$$
This is obtained by differentiating each two-factor denominator, and uses $\sum c_i'b_i=0$ and $\sum c_i'b_i^2=2$. The second $Y$ derivative is uniformly $O(|z|^{-8})$ on the segment between $z$ and $z\coth z$. Since $z\coth z-z=2z e^{-2z}(1+O(e^{-2\operatorname{Re}z}))$, substitution gives $H(z,z\coth z)=24z^{-6}e^{-2z}+O(|z|^{-7}e^{-2\operatorname{Re}z})$. Use $Z_+Z_-=z^{-4}(1+O(|z|^{-1}))$ and $z^2\operatorname{csch}^2z=4z^2e^{-2z}(1+O(e^{-2\operatorname{Re}z}))$. Thus the actual resolvent difference is
$$
96\,s^{-4}e^{-4\sqrt{s}}+O(|s|^{-9/2}e^{-4\operatorname{Re}\sqrt{s}}).
$$
The large positive-shift estimates are uniform in the right half-plane for large $|s|$. The saddle in §66 with distance two inverts the leading term and bounds the remainder by $O(t)$ relative to its equivalent, just as in the weighted estimate of Theorem 70.1. An extra division by $s$ gives the cumulative case. All coefficients and masses are positive in the physical model. The nonzero equivalent proves that the full curves differ, in agreement with distinct $b_i$ in Theorem 69.1. $\square$

**Corollary 71.2 (The statistical cost of the next return).** For the two models of Theorem 71.1 suppose one has $N$ queries at ages in $(0,T]$ with independent real Gaussian noises of standard deviation $\delta>0$. The ages may be chosen using earlier responses and private randomness. The smallest possible equal-prior error equals $\mathsf\Phi(-\sqrt{N}\,M_T/(2\delta))$, where $\mathsf\Phi$ is the standard normal distribution function and $M_T$ is the supremum of the absolute difference of the noiseless means in this age interval. In either observation convention $M_T$ is asymptotic to the corresponding equivalent in Theorem 71.1 evaluated at $T$.

*Proof.* Let $\mu_+(t),\mu_-(t)$ be the known pair and write $m(t)$ and $d(t)$ for their midpoint and signed difference. The absolute difference extends continuously to zero at age zero and is nonzero for sufficiently small positive ages, so its maximum is attained at some $t_*\in(0,T]$. An independent observation $Z$ at that age can simulate a query at any age $t$ by returning
$$
m(t)+\frac{d(t)}{d(t_*)}\big(Z-m(t_*)\big)
    +\sqrt{1-\big(d(t)/d(t_*)\big)^2}\,\delta W,
$$
with an independent standard normal $W$. Under each label this has the correct mean and variance. Apply the same transformation to each fresh $Z$ in order, conditioning on the past simulated responses and the private seed. The resulting entire transcript has the required law under both labels. Thus the fixed repeated age weakly dominates every causal policy, and its equal-prior error has the stated standard Gaussian formula. Finally, for either equivalent $C t^a e^{-4/t}$ from Theorem 71.1 the comparison is uniform for all $0<t\le T$ as $T\downarrow0$ by the definition of asymptotic equivalence. That function is increasing, giving the claim about $M_T$. $\square$

## 追加锚（本行以下为增补区）
## 72. Arbitrarily delayed heat separation on physical stars

**Theorem 72.1 (Prescribing the number of equal heat returns).** For every integer $k\ge1$ there are a fixed finite labelled star with common unit thermal lengths, positive masses, conductivities and densities, and two strictly positive leaf-ground vectors on that star with the same fixed positive centre ground. Their complete centre heat curves are different. In a large positive-shift right half-plane their actual centre resolvent difference has an equivalent
$$
 Z_+(s;o,o)-Z_-(s;o,o)
 = C s^{-\alpha}e^{-2d\sqrt{s}}
   +O\!\left(|s|^{-\alpha-1/2}e^{-2d\operatorname{Re}\sqrt{s}}\right),
 \qquad d\in\mathbb N,\quad d\ge k+1,\quad C\ne0 .
$$
In particular the first $k$ return powers in $e^{-2\sqrt s}$ agree with their entire algebraic coefficients. The actual instantaneous heat difference satisfies
$$
 K_+(t;o,o)-K_-(t;o,o)
 \sim \frac{C}{\sqrt{\pi d}}(t/d)^{2\alpha-3/2}e^{-d^2/t}.
$$
For cumulative heat replace $\alpha$ by $\alpha+1$.

*Proof.* Put $q=k(k+1)+5$, and for $1\le u<v\le q$ put $b_{uv}=u+v$ and $p_{uv}=uv$. For each pair define the physical leaf response in the independent variables $z,Y$ by $f_{uv}(z,Y)=(z^2+b_{uv}Y+p_{uv})^{-1}$. We find rational coefficients $c_{uv}$, not all zero, such that
$$
 \sum_{u+v=b}c_{uv}=0 \quad\text{for every }b,\qquad
 H_j(z):=\sum_{u<v}\frac{c_{uv}(-b_{uv})^j}{((z+u)(z+v))^{j+1}}=0
 \quad(0\le j<k).
$$
There are at most $2q-3$ first constraints. For fixed $j$, multiply by $\prod_{i=1}^q(z+i)^{j+1}$ and set the coefficients of the resulting polynomial to zero. Its degree is at most $(q-2)(j+1)$, so imposing the second constraints costs at most $(q-2)k(k+1)/2+k$ equations. The difference between the number $\binom q2$ of unknowns and the total bound is $k^2+3>0$. Rational linear algebra produces a nonzero vector.

Within each $b$, couple the positive and negative coefficient masses to each other. More explicitly, if their common total is $m_b>0$, a pairing of a positive coefficient $c_i$ and a negative coefficient $c_j$ has mass $w_{ij}=c_i(-c_j)/m_b$. The row sums of this coupling are the positive coefficients and its column sums are the absolute values of the negative coefficients. Use one physical unit-length leaf for each positive entry of the coupling. Give it relaxation coefficient $b$, weight $w=w_{ij}$, admittance $w/b$, conductivity and density both equal to $w/b$, and dynamic mass $w/b^2$. Its two ground-to-mass ratios are respectively the products $p_i,p_j$. These are strictly positive, as are the leaf masses and admittances. Take centre mass and centre ground one. Denote the two reduced leaf-sum difference by $H(z,Y)=\sum c_{uv} f_{uv}(z,Y)$. Distinct pairs have distinct $(b,p)$, so this rational function is nonzero. Indeed in variables $X,Y$ multiply the sum $\sum c_{uv}/(X+b_{uv}Y+p_{uv})$ by the product of its distinct linear denominators and restrict to the zero line of any one denominator. Its residue coefficient is then isolated. Substituting $X=z^2$ is an injective substitution of rational-function fields.

The Taylor coefficients of $H(z,z+w)$ in $w$ are $H_j(z)$ for $j\ge0$. Since $H$ is a nonzero rational function, the first nonzero coefficient occurs at some finite $m\ge k$. Its rational Laurent expansion at infinity has a nonzero leading coefficient $a$, with $H_m(z)=az^{-\nu}+O(|z|^{-\nu-1})$ and integer $\nu\ge2m+2$. For the physical substitution, $w=z(\coth z-1)=2ze^{-2z}(1+O(e^{-2\operatorname{Re}z}))$. The exact finite geometric expansion of each leaf denominator gives
$$
 H(z,z+w)= w^m H_m(z)+O(|w|^{m+1}|z|^{-2m-4}).
$$
The bound is uniform for large $|s|$ in $\operatorname{Re}s>0$ with $z=\sqrt s$ on the principal branch, since the denominators at $Y=z$ are uniformly of order $|z|^2$ there. The remainder after the physical substitution is exponentially smaller than $z^{m-\nu}e^{-2mz}$, uniformly on that half-plane for large $|s|$, since $\operatorname{Re}z\ge |z|/\sqrt2$. The same formulas give a convergent expansion in the exponential variable near zero with rational coefficients in $z$ at each exponential order.

By the exact current-to-temperature resolvent of Theorem 69.1,
$$
 Z_+-Z_-=Z_+ Z_- z^2\operatorname{csch}^2 z\,H(z,z\coth z).
$$
Here $Z_+Z_-=z^{-4}(1+O(|z|^{-1}))$. The double cosecant gives $4e^{-2z}(1+O(e^{-2\operatorname{Re}z}))$. Thus $d=m+1$, $2\alpha=\nu-m+2$ and $C=2^{m+2}a$ give the asserted resolvent asymptotics, and the expansion has zero coefficients at all exponential orders below $d$. Equivalently the genuine heat curves are different by the nonzero leading term. The homogeneous contour estimates of Theorem 70.1 apply on $s=(d/t)^2+i(d/t)^{3/2}u$ with the real-part bound (66.17). The leading term has the stated saddle constant, and the uniform absolute remainder inverts to $O(t)$ of that scale. In detail, including the contour measure, its inverse absolute integral is bounded by a constant times $(t/d)^{2\alpha-1/2}e^{-d^2/t}$ times the integral of $e^{-c u^2}+e^{-c\sqrt{|u|}}$, by $|s|\ge(d/t)^2$ and (66.17). The exponent of $t/d$ comes from the additional half power of $s$ and the contour Jacobian. The two integrable terms bound the inner region and its tails. Division by $s$ gives the stated cumulative equivalent. $\square$

**Corollary 72.2 (An arbitrary exponential scale in causal decisions).** For the pair in Theorem 72.1, let every query at a chosen age in $(0,T]$ have independent real Gaussian noise of standard deviation $\delta>0$. With $N$ queries, the optimal equal-prior testing error over causal policies with a private seed is $\mathsf\Phi(-\sqrt N\,M_T/(2\delta))$, where $M_T$ is the supremum of the absolute heat difference over the age window. It satisfies
$$
 M_T\sim \frac{|C|}{\sqrt{\pi d}}(T/d)^{2\alpha-3/2}e^{-d^2/T}
$$
for instantaneous heat, and the analogous equivalent with $\alpha+1$ for cumulative heat. Thus at fixed noise, keeping the error below any fixed number in $(0,1/2)$ requires and suffices to have $N$ of order $T^{3-4\alpha}e^{2d^2/T}$ for instantaneous heat.

*Proof.* The affine Gaussian simulation of Corollary 71.2 applies to these two fixed response functions. In detail, write $m(t)$ and $d(t)$ for their mean midpoint and difference, and choose a maximizing age $t_*$ with $|d(t_*)|=M_T$. From a fresh independent observation $Z$ at $t_*$ and an independent standard normal $W$, generate the value
$$
 m(t)+\frac{d(t)}{d(t_*)}(Z-m(t_*))
       +\delta\sqrt{1-\bigl(d(t)/d(t_*)\bigr)^2}\,W.
$$
It has the correct Gaussian variance and conditional mean under both labels. Simulating with fresh independent draws at each step reproduces the full causal transcript, including conditioning on the original private seed. Repeating the best age is itself allowed and its equal-prior error gives the claimed optimum. For small $T$ their maximal absolute difference is asymptotic to its equivalent at $T$ since the leading function is increasing on the interval and the relative asymptotic bounds are uniform on $(0,T]$. Substitution into the exact Gaussian error expression gives the result. $\square$

The construction works on one fixed star for each prescribed $k$. Both ground vectors are chosen before the observation window or the private seed. It uses the physical heat supplier of §§65–66 and the same equal-thermal-length current matrix as §§69 and 71.

**Example 72.3 (A third-return separation).** Take $q=8$ and the following coefficients in order of increasing $v$ within each row $u$. They give $H_0=H_1=0$ and $H_2(z)=-2073600z^{-10}+O(|z|^{-11})$. Hence $d=3$, $\alpha=5$ and $C=-33177600$ for the physical stars built in Theorem 72.1.

| $u$ | $c_{u,u+1},\ldots,c_{u,8}$ |
| ---: | --- |
| 1 | $0,0,-27,1024,-5250,8640,-4459$ |
| 2 | $27,-1024,4914,-3072,-9125,8640$ |
| 3 | $336,-5568,12879,-3072,-5250$ |
| 4 | $705,-5568,4914,1024$ |
| 5 | $336,-1024,-27$ |
| 6 | $27,0$ |
| 7 | $0$ |

To check the coefficient residue identities, multiply $H_j$ by $\prod_{i=1}^8(z+i)^{j+1}$ for $j=0,1$. The polynomials vanish, and all sums over $u+v=b$ are zero. For $j=2$, cancellation of common factors gives
$$
H_2(z)=-\frac{414720 z^2(5z^4+90z^3+515z^2+990z+616)}{\prod_{i=1}^8(z+i)^2}.
$$

## 追加锚（本行以下为增补区）

## 73. Finite completeness of the physical return filtration

This section closes the complete-return hierarchy on each already fixed
equal-thermal-length star. The number of distinct relaxation coefficients,
rather than the number of arms, bounds the return order needed to recover
the full one-port fibre. The bound includes zero leaf grounds. Section 74
then treats finite noisy heat measurements with an arbitrary fixed sensor
intercept and drift, and with any fixed degree of polynomial sensor nuisance.

### 73.1. The physical star and complete exponential returns

Fix a labelled star with centre $o$ and $n\ge1$ leaves. Its
conductivities $c_i$, densities $\rho_i$, leaf masses $m_i$, centre
mass $m_o$, centre ground $g_o$, and common thermal length $\ell$
are strictly positive and fixed. The physical length of arm $i$ is
$\ell\sqrt{c_i/\rho_i}$. Only its leaf grounds may vary. Set

$$
a_i=\sqrt{c_i\rho_i},\qquad
b_i=\frac{a_i}{m_i},\qquad
w_i=\frac{a_i^2}{m_i},\qquad
p_i=\frac{g_i}{m_i}\ge0,\qquad
B=\#\{b_i:1\le i\le n\}.
\tag{73.1}
$$

Use exactly the distributed-edge dynamic-mass operator $A_g$ of
(65.1), on the Hilbert space with edge densities and vertex masses
specified there. The input vector $b_o$ has centre coordinate
$1/m_o$, and the physical observations are

$$
K_p(t)=\langle b_o,e^{-tA_g}b_o\rangle,\qquad
Z_p(s)=\langle b_o,(A_g+s)^{-1}b_o\rangle.
\tag{73.2}
$$

In particular, finite vertex elimination in the following resolvent
formula retains every interval mode of the actual heat kernel.
For $z=\sqrt{s}>0$, let $q=e^{-2\ell z}$ and $A=\sum_i a_i$.
With $q$ also allowed to be an independent variable, put

$$
\begin{aligned}
L_{i,p}(z,q)&=z^2+b_i z\frac{1+q}{1-q}+p_i,\\
N_o(z,q)&=m_o z^2+g_o+A z\frac{1+q}{1-q},\\
Z_p(z^2;q)&=
\left[
N_o(z,q)-\frac{4z^2q}{(1-q)^2}
                 \sum_i\frac{w_i}{L_{i,p}(z,q)}
\right]^{-1}
=\sum_{r\ge0}R_{p,r}(z)q^r .
\end{aligned}
\tag{73.3}
$$

This is the exact physical resolvent after the substitution
$q=e^{-2\ell z}$; its power-series coefficients belong to
$\mathbb R(z)$. The known coefficient

$$
R_{p,0}(z)=(m_o z^2+g_o+A z)^{-1}
\tag{73.4}
$$

does not depend on the leaf grounds. A *complete return of order $r$*
means the entire rational function $R_{p,r}$, equivalently its entire
Laurent series at infinity. The first $k$ returns mean the nontrivial
orders $1,\ldots,k$.

These are exact limiting observations of the physical positive-shift
impedance. From its noiseless values at arbitrarily large positive $z$,
the Laurent coefficients of $R_{p,1}$ are successively recovered from
$e^{2\ell z}[Z_p(z^2)-R_{p,0}(z)]$. Later returns are exponentially
smaller than every Laurent term. A rational function is uniquely
determined by its Laurent series, so its exact recovered value can be
subtracted. The same procedure then extracts $R_{p,2}$, and so on.
Formula (73.3) ensures convergence of the return expansion after the
physical substitution for sufficiently large $z$. A full heat curve
also supplies this resolvent by Laplace transform. This ideal limiting
experiment does not identify one return with one scalar measurement or
assert stability of return extraction under finite noise.

### 73.2. Exact filtration and a uniform bound on the first unequal return

For two assignments $p,p'$ on this same fixed star, combine and cancel
identical atoms in the signed measure

$$
\sum_i w_i\delta_{(b_i,p_i)}
   -\sum_i w_i\delta_{(b_i,p_i')}
   =\sum_{a\in\mathcal A}\gamma_a\delta_{(b_a,p_a)} .
\tag{73.5}
$$

Thus the surviving $(b_a,p_a)$ are distinct and
$\gamma_a\ne0$. Define

$$
\begin{aligned}
H(X,Y)&=\sum_{a\in\mathcal A}
                         \frac{\gamma_a}{X+b_aY+p_a},\\
D(X,Y)&=\prod_{a\in\mathcal A}(X+b_aY+p_a),\qquad
P(X,Y)=D(X,Y)H(X,Y),\\
Q(X,Y)&=X-Y^2,\\
H_j(z)&=\sum_{a\in\mathcal A}
       \frac{\gamma_a(-b_a)^j}{(z^2+b_a z+p_a)^{j+1}}
       \quad(j\ge0).
\end{aligned}
\tag{73.6}
$$

Empty sums give $H=P=0$ and $D=1$.

**Theorem 73.1 (Exact return filtration and finite completeness).**
For every integer $k\ge1$, the following conditions are equivalent:

1. $R_{p,r}=R_{p',r}$ for $1\le r\le k$.
2. $H_0=\cdots=H_{k-1}=0$ as rational functions.
3. $Q^k$ divides $P$ in $\mathbb R[X,Y]$, allowing $P=0$.

Let

$$
K_B=\max\{1,B-1\},\qquad
\mu_{b,p}=\sum_{i:b_i=b}w_i\delta_{p_i}.
\tag{73.7}
$$

For every pair $p,p'\in[0,\infty)^n$, the following are equivalent:
agreement of the first $K_B$ complete returns; agreement of all
complete returns; equality $\mu_{b,p}=\mu_{b,p'}$ for every $b$;
equality of the complete physical centre resolvents; and equality of the
complete physical centre heat curves. The same equivalence holds with
cumulative heat curves. In particular a nonalias pair first differs at
some return $r\le K_B$, without genericity assumptions on any parameters.

*Proof of the exact filtration.* Subtract the two exact formulas (73.3):

$$
Z_p(z^2;q)-Z_{p'}(z^2;q)
=Z_p(z^2;q)Z_{p'}(z^2;q)
 \frac{4z^2q}{(1-q)^2}
 H\!\left(z^2,z\frac{1+q}{1-q}\right).
\tag{73.8}
$$

After removal of the displayed $q$, the prefactor is a unit in
$\mathbb R(z)[[q]]$, with constant term
$4z^2/(m_o z^2+g_o+A z)^2$. Moreover

$$
H(z^2,z+v)=\sum_{j\ge0}H_j(z)v^j,\qquad
v=\frac{2zq}{1-q}.
\tag{73.9}
$$

The change of variable has nonzero linear coefficient $2z$, so it
preserves order of vanishing. Equality of returns $1,\ldots,k$
is therefore exactly the vanishing of $H_0,\ldots,H_{k-1}$.

To identify this order algebraically, $D(z^2,z)\ne0$, and hence the
denominator is a Taylor unit over $\mathbb R(z)$ at $Y=z$.
If $P\ne0$, write $P=Q^\kappa U$, where $Q\nmid U$.
Polynomial division in $X$ shows that the kernel of
$U(X,Y)\mapsto U(Y^2,Y)$ is $(Q)$; consequently
$U(z^2,z)\ne0$. Since
$Q(z^2,Y)=-(Y-z)(Y+z)$ has order one at $Y=z$, the Taylor order in
(73.9) is precisely $\kappa$. If $P=0$, every coefficient vanishes.
This proves the three-way equivalence, including its indexing: a
nonzero $P$ of $Q$-multiplicity $\kappa$ gives $\kappa$
equal nontrivial returns and first disagreement at return $\kappa+1$.

For later use, distinct linear denominators in (73.6) are independent.
Indeed multiply by $D$ and restrict to the zero line of any one
factor. All terms except its own vanish; the product of the other
distinct linear factors restricts to a nonzero polynomial on that line.
Thus $P=0$ forces every surviving coefficient $\gamma_a$ to be
zero. In particular a nonempty surviving set gives a nonzero $P$.

*Proof of finite completeness.* Suppose a nonempty surviving set has
$H_j=0$ for $0\le j<K_B$, and let $B'\le B$ be its number of
active relaxation groups. If $B'=1$, then

$$
H_0(z)=F(z^2+bz),\qquad
F(u)=\sum_{a:b_a=b}\frac{\gamma_a}{u+p_a}.
\tag{73.10}
$$

The distinct simple fractions make $F\ne0$, and substitution of the
nonconstant polynomial $z^2+bz$ preserves nonzeroness. This
contradicts $H_0=0$.

Suppose now $B'\ge2$. The assumptions include $H_j=0$ for
$0\le j\le B'-2$. Write $q_a(z)=z^2+b_a z+p_a$.
No $q_a$ has a repeated root: its order-two pole in $H_0$
could only be canceled by another monic quadratic with that same
double root, which would be the identical, already combined atom.
Simple poles from other quadratics cannot cancel it.

Let $r\ne0$ be a root of a surviving quadratic, and let $I_r$
be the atoms with $q_a(r)=0$. At most one atom in each relaxation
group lies in $I_r$, since $p_a=-r^2-b_a r$. Put $s=|I_r|\le B'$.
The coefficient of $(z-r)^{-j-1}$ in the identity $H_j=0$ is

$$
\sum_{a\in I_r}\frac{\gamma_a}{2r+b_a}
          \left(\frac{-b_a}{2r+b_a}\right)^j=0.
\tag{73.11}
$$

Every denominator is nonzero by simplicity of the roots. The nodes
$-b_a/(2r+b_a)$ are distinct: equality of two of them implies
$2r(b_a-b_{a'})=0$. If $s\le B'-1$, the equations
$j=0,\ldots,s-1$ form an invertible Vandermonde system and force
all $\gamma_a/(2r+b_a)$ to vanish. Therefore every nonzero root
occurs in all $B'$ active relaxation groups.

If all surviving $p_a>0$, zero is not a root. The finite nonempty
root set is invariant under each reflection $r\mapsto-b-r$, because
the other root in a group-$b$ quadratic must belong to it. Two
distinct active $b$'s compose to a nonzero translation, which cannot
preserve a finite nonempty subset of $\mathbb C$.

The zero-ground boundary requires one additional step. Choose two
distinct active groups $b,b'$. On the finite set of all roots, join
the two roots of every group-$b$ or group-$b'$ quadratic by an edge
of the corresponding colour. There are no loops, by the simple-root
conclusion, and at each vertex there is at most one edge of either
colour. Every nonzero vertex has one of each colour, hence degree two.
Zero is the only possible exceptional vertex and has degree zero,
one or two. The handshake lemma excludes degree one there. Discard
zero if it is isolated. The remaining graph is nonempty, since a
quadratic with $b>0$ has a nonzero root, and every vertex has degree
two. Its components are alternating cycles. Two consecutive coloured
edges apply the translation $r\mapsto r+b-b'$, or its inverse,
consistently around a cycle. Closing the cycle would make a positive
integer multiple of $b-b'$ equal to zero, a contradiction.

Thus the assumed prefix cannot vanish for a nonzero signed
$H$. Equality of the first $K_B$ returns forces $P=0$,
equivalently equality of all the weighted measures in (73.7). This
identity gives equal resolvents directly in (73.3), hence equal heat
curves by Laplace uniqueness. Conversely equal physical resolvents
have equal recursively extracted returns, so the argument just given
again identifies the measures. Laplace transformation gives the
converse from heat, and integration and differentiation give the
equivalence for cumulative heat. $\square$

### 73.3. Weighted fibres, labelled recovery and the grounded flux index

**Corollary 73.2 (Transfer of the full-curve fibre and index criterion).**
The first $K_B$ complete returns identify the labelled leaf grounds
on the entire nonnegative orthant if and only if, within each equal-$b$
group, all subset sums of the known weights $w_i$, including the empty
sum, are distinct. They determine the grounded flux index on that
orthant if and only if, within each such group, any two subsets with
equal total weight have equal cardinality. Under the latter condition
they determine the number $G$ of positive vertex grounds, the flux
kernel dimension $G-1$, and the paired heat supertrace $1-G$.

*Proof.* Theorem 73.1 identifies exactly the weighted measures of
Theorem 69.1. Each atomic mass in $\mu_{b,p}$ is a subset sum of
the known weights, so distinct subset sums identify the labels carrying
that rate. If distinct subsets have equal weight, remove their common
part. The remaining disjoint nonempty subsets can be assigned two
distinct positive rates and then have their rates exchanged, preserving
the weighted measure while changing labelled grounds. This gives the
necessity of the first criterion.

For the second criterion, the mass at zero in each $\mu_{b,p}$
is the total weight of the ungrounded leaves in that group. The
equal-cardinality property determines how many leaves it represents.
The centre has positive ground, so this determines $G>0$. By the
actual grounded-flux complex of Theorem 54.1 and Corollary 69.3, the
tree's flux kernel dimension is $G-1$ and its paired heat supertrace
is $1-G$ at every positive age. Conversely, disjoint equal-weight
subsets of unequal cardinality can be given rates zero and one and then
have those rates exchanged. The weighted measures and complete heat
curves agree, but $G$, the flux kernel dimension and the supertrace
differ. These are all-time aliases and remain obstructions with every
return available. $\square$

Thus every full-curve-identifiable quantity transfers to this finite
return prefix. The index assertion concerns the physical grounded-flux
complex, rather than the ordinary Betti number of the underlying tree.

### 73.4. The first unequal physical return and sharpness at three groups

The algebraic order in Theorem 73.1 also specifies the actual
short-age separation. For a nonalias pair let
$\kappa=\operatorname{ord}_Q P$, and write

$$
\begin{gathered}
H_\kappa(z)=a z^{-\nu}+O(|z|^{-\nu-1}),\qquad a\ne0,\\
r=\kappa+1\le K_B,\qquad D_*=r\ell,\qquad
\alpha=\frac{\nu-\kappa+2}{2},\qquad
C=\frac{2^{\kappa+2}a}{m_o^2}.
\end{gathered}
\tag{73.12}
$$

The total signed mass in every $b$ group in (73.5) is zero.
Consequently the leading two Laurent powers of $H_\kappa$
cancel, and $\nu\ge2\kappa+4$. On the principal square-root branch,
uniformly for large $|s|$ in $\operatorname{Re}s>0$, the physical
resolvent difference satisfies

$$
Z_p(s)-Z_{p'}(s)
=C s^{-\alpha}e^{-2D_*\sqrt{s}}
 +O\!\left(|s|^{-\alpha-1/2}
                e^{-2D_*\operatorname{Re}\sqrt{s}}\right).
\tag{73.13}
$$

Indeed (73.9) has its first nonzero term at $\kappa$, while

$$
z\bigl(\coth(\ell z)-1\bigr)
 =2z e^{-2\ell z}\bigl(1+O(e^{-2\ell\operatorname{Re}z})\bigr).
$$

In (73.8) the remaining leading factors are
$Z_pZ_{p'}=m_o^{-2}z^{-4}(1+O(|z|^{-1}))$ and
$4z^2e^{-2\ell z}(1+O(e^{-2\ell\operatorname{Re}z}))$.
The finite geometric expansion of each leaf denominator bounds the
Taylor remainder in (73.9) by
$O(|v|^{\kappa+1}|z|^{-2\kappa-4})$. The denominators are uniformly
of order $|z|^2$, and
$\operatorname{Re}z\ge |z|/\sqrt2$ on this half-plane. Hence the
later exponential terms are smaller than every fixed additional
inverse power relative to the displayed leading term. These facts
prove the uniform error in (73.13).

The physical Bromwich estimate of §§66 and 72 now gives

$$
K_p(t)-K_{p'}(t)
\sim \frac{C}{\sqrt{\pi D_*}}
       \left(\frac{t}{D_*}\right)^{2\alpha-3/2}
       e^{-D_*^2/t}.
\tag{73.14}
$$

For completeness, take the contour
$s=x^2+i x^{3/2}u$, with $x=D_*/t$. The absolute inverse integral
of the remainder in (73.13), including the contour measure, is bounded
by a constant times

$$
\left(\frac{t}{D_*}\right)^{2\alpha-1/2} e^{-D_*^2/t}
\int_{\mathbb R}
       \bigl(e^{-c u^2}+e^{-c\sqrt{|u|}}\bigr)\,du .
\tag{73.15}
$$

Here the homogeneous real-part gap (66.17) controls the central contour
and its tails, and $|s|\ge x^2$. This is $O(t)$ of the nonzero
leading saddle scale. The inverse of
$s^{-\alpha}e^{-2D_*\sqrt{s}}$ has the constant
$1/\sqrt{\pi D_*}$ in (73.14). Dividing the actual resolvent
difference by $s$ gives cumulative heat with $\alpha$ replaced
by $\alpha+1$. Thus this conclusion uses the physical inverse
transform, not a finite-dimensional heat surrogate.

**Example 73.3 (Sharp completeness for $B=3$).** Use exactly the
strictly positive fixture of Theorem 71.1:

$$
\begin{gathered}
\ell=1,\quad (b_1,b_2,b_3)=(5,6,7),\quad
(w_1,w_2,w_3)=(1/2,2/3,1/2),\\
c_i=\rho_i=w_i/b_i,\qquad m_i=w_i/b_i^2,\qquad
m_o=g_o=1,\\
p^+=(4,8,10),\qquad p^-=(6,5,12),\qquad
g_i^\pm=m_i p_i^\pm .
\end{gathered}
\tag{73.16}
$$

Every physical edge has length one. Its signed first normal coefficient is

$$
\begin{aligned}
H_0(z)
={}&\frac{1}{(z+1)(z+2)(z+3)(z+4)}
 -\frac{2}{(z+1)(z+2)(z+4)(z+5)}\\
&+\frac{1}{(z+2)(z+3)(z+4)(z+5)}
=0.
\end{aligned}
\tag{73.17}
$$

Over the common denominator $\prod_{j=1}^5(z+j)$, its numerator is
$(z+5)-2(z+3)+(z+1)=0$. The surviving signed atoms are nonzero.
Theorem 73.1 therefore forces disagreement at the second return, and
the calculation of Theorem 71.1 gives

$$
\begin{aligned}
H_1(z)&=12z^{-7}+O(|z|^{-8}),\\
Z_+(s)-Z_-(s)
 &=96s^{-4}e^{-4\sqrt{s}}
       +O(|s|^{-9/2}e^{-4\operatorname{Re}\sqrt{s}}),\\
K_+(t)-K_-(t)
 &\sim\frac{96}{\sqrt{2\pi}}(t/2)^{13/2}e^{-4/t}.
\end{aligned}
\tag{73.18}
$$

For cumulative heat the power is $17/2$. Thus two complete returns
suffice for every nonnegative assignment on this fixed star, and one
can fail even at strictly positive grounds.

For $B=1,2$, one complete return suffices, whereas the ground-independent
zeroth return does not. The bound $K_B$ is therefore sharp for
$B\le3$. No optimality claim for every larger $B$ is needed or made.
In particular, two different curves agreeing through $k\ge1$ complete
returns require $B\ge k+2$. Adding arms within a fixed set of
relaxation classes cannot produce arbitrarily delayed first
disagreement. The fixtures of Theorem 72.1 increase the physical star
with the requested delay and are consistent with this bound.

## 追加锚（本行以下为增补区）
## 74. Sharp causal heat testing with fixed sensor nuisance

### 74.1. The actual composite experiment

Fix once and for all either the positive pair in Theorem 71.1 or a
particular positive pair furnished by Theorem 72.1, including Example
72.3. More generally, any fixed nonalias pair of §73 has the required
physical equivalent. Fix either instantaneous heat or cumulative heat
as the observation convention. Let $\mu_+(t),\mu_-(t)$ be its two
known physical mean functions. Relabel them if necessary so that
$h(t)=\mu_+(t)-\mu_-(t)>0$ for sufficiently small positive $t$.
The physical inverse-transform result gives constants
$A_*>0$, $D_*>0$ and $\beta\in\mathbb R$, fixed independently
of the observation window, such that

$$
h(t)\sim A_*t^\beta e^{-D_*^2/t},\qquad
M_T=\max_{0<t\le T}h(t)
   \sim h(T)\sim A_*T^\beta e^{-D_*^2/T}.
\tag{74.1}
$$

For small $T$, this maximum exists: $h$ extends continuously by
$h(0)=0$ and is positive away from zero. The second equivalence
does not require monotonicity of the actual heat difference. The
relative asymptotic bounds for $h$ hold uniformly on $0<t\le T$,
and $t^\beta e^{-D_*^2/t}$ is increasing there when $T$ is small.

Given $T>0$, an integer budget $N\ge1$, and $\delta>0$, nature
chooses one deterministic triple
$(\theta,a,b)\in\{+,-\}\times\mathbb R^2$. It is fixed before the
private random seed and all observations. A policy makes at most $N$
queries. Its $j$-th age $t_j\in(0,T]$ is measurable from its private
seed $U$ and previous replies, and its observation is

$$
Y_j=\mu_\theta(t_j)+a+b t_j+\delta G_j,
\qquad G_j\ \text{independent standard real normals}.
\tag{74.2}
$$

The seed is independent of nature and of the noises. The policy may
randomize, stop early, and repeat ages. These are repeated physical
impulse experiments on the same graph and ground assignment, with
independent readout noise. The nuisance is a single arbitrary affine
function of heat age, with no calibration data; its coefficients do
not change in response to the realized queries. Define maximum binary
error by

$$
\mathcal R_N^{\mathrm{aff}}(T,\delta)
=\inf_{\pi,\psi}\
  \sup_{\theta\in\{+,-\},\,a,b\in\mathbb R}
       \mathbb P_{\theta,a,b}^{\pi}\{\psi\ne\theta\}.
\tag{74.3}
$$

The infimum is over such causal policies and terminal tests. Nature
knows the policy but not its realized private seed. Its two hypothetical
parameter points may have different nuisance coefficients, as is
required by the stated composite parameter space. The nuisance values
may depend on the known window when taking the supremum for each
experiment; the physical star and its two ground vectors remain fixed
as $T\downarrow0$.

### 74.2. Finite affine-nuisance bounds and the sharp minimax limit

Write $\Phi$ for the standard normal distribution function.

**Theorem 74.1 (Sharp causal minimax risk with fixed affine nuisance).**
For all sufficiently small $T$, every $N\ge1$, and every
$\delta>0$,

$$
\mathcal R_N^{\mathrm{aff}}(T,\delta)
\ge \Phi\!\left(-\frac{\sqrt N\,M_T}{4\delta}\right).
\tag{74.4}
$$

For $0<T<1/4$, define the three ages and contrast coefficients

$$
\begin{gathered}
t_0=T/2,\qquad t_1=T-T^{3/2},\qquad t_2=T,\\
c_2=1,\qquad
c_1=-\frac{t_2-t_0}{t_1-t_0}
    =-\frac{1}{1-2\sqrt T},\qquad
c_0=\frac{t_2-t_1}{t_1-t_0}
    =\frac{2\sqrt T}{1-2\sqrt T},\\
L_T=\sum_{j=0}^2|c_j|=\frac{2}{1-2\sqrt T},\qquad
H_T=\sum_{j=0}^2c_jh(t_j).
\end{gathered}
\tag{74.5}
$$

For every $N\ge4$, an explicit fixed design gives the finite bound

$$
\mathcal R_N^{\mathrm{aff}}(T,\delta)
\le \Phi\!\left(
 -\frac{\sqrt{N-3}\,|H_T|}{2\delta L_T}
\right).
\tag{74.6}
$$

Furthermore $H_T/M_T\to1$ and $L_T\to2$. Hence for every sequence
$T\downarrow0$, $N=N(T)\to\infty$, $\delta_T>0$ such that
$\sqrt N\,M_T/\delta_T\to\lambda\in[0,\infty]$,

$$
\mathcal R_N^{\mathrm{aff}}(T,\delta_T)
\longrightarrow \Phi(-\lambda/4),
\qquad \Phi(-\infty)=0.
\tag{74.7}
$$

This includes all private randomized causal policies and stopping rules
with at most $N$ observations. No condition on $N\sqrt T$ is imposed.

*Proof of the lower bound.* Restrict nature to the two deterministic
parameter points

$$
(\theta,a,b)=(+,-M_T/4,0),\qquad
(\theta,a,b)=(-,+M_T/4,0).
\tag{74.8}
$$

Their mean difference is $d(t)=h(t)-M_T/2$. Since
$0<h(t)\le M_T$ for small $T$,
$\sup_{0<t\le T}|d(t)|=M_T/2$, with positive equality at a
maximizing age $t_*$. Their mean midpoint is the known physical
midpoint $m_0(t)=(\mu_+(t)+\mu_-(t))/2$.

The exact Gaussian comparison of Corollary 71.2 applies to this
two-point subexperiment, including causal designs. Explicitly, from
a fresh observation $Z$ at $t_*$, and a fresh independent
standard normal $W$, simulate a query at the chosen age $t$ by

$$
m_0(t)+\frac{d(t)}{d(t_*)}\bigl[Z-m_0(t_*)\bigr]
 +\delta\sqrt{1-\bigl(d(t)/d(t_*)\bigr)^2}\,W.
\tag{74.9}
$$

Under each label this has the correct mean and variance. Condition
successively on the policy's private seed and its preceding simulated
replies, using a new independent $Z,W$ at each step. This reproduces
the entire causal transcript under both fixed parameter points,
including a stopped transcript. Thus $N$ independent observations
at $t_*$ dominate any permitted transcript. Their optimal
equal-prior error is
$\Phi(-\sqrt N\,M_T/(4\delta))$. Maximum error in the composite
problem is at least equal-prior average error on this subexperiment,
which proves (74.4). The two intercepts in (74.8) were chosen before
the seed and observations; no nuisance has been adapted to a realized
query.

*Proof of the upper bound.* The contrast coefficients obey the exact
identities

$$
\sum_{j=0}^2c_j=0,\qquad \sum_{j=0}^2c_jt_j=0.
\tag{74.10}
$$

For $N\ge4$, make

$$
n_j=\left\lfloor
       \frac{(N-3)|c_j|}{L_T}
     \right\rfloor+1,\qquad j=0,1,2,
\tag{74.11}
$$

independent queries at age $t_j$. Each allocation is at least one,
and $\sum_j n_j\le N$; any unused budget may be ignored. Let
$\overline Y_j$ be its sample mean and set

$$
S=\sum_{j=0}^2c_j[\overline Y_j-m_0(t_j)],\qquad
V=\delta^2\sum_{j=0}^2\frac{c_j^2}{n_j}
 \le\frac{\delta^2L_T^2}{N-3}.
\tag{74.12}
$$

The inequality follows from
$n_j\ge (N-3)|c_j|/L_T$, term by term. The intercept and drift
cancel exactly by (74.10), so $S$ has means $H_T/2$ and
$-H_T/2$ and the same variance $V$, for every fixed $a,b$.
Deciding by the sign of $H_TS$ has the exact common error

$$
\Phi\!\left(
 -\frac{|H_T|}
        {2\delta\sqrt{\sum_{j=0}^2c_j^2/n_j}}
\right)
\le
\Phi\!\left(-\frac{\sqrt{N-3}|H_T|}{2\delta L_T}\right).
\tag{74.13}
$$

If $H_T=0$, use a fair guess. This proves the nuisance-uniform
upper bound. All repeats can be made in nondecreasing age order.

Finally, $c_0\to0$, $c_1\to-1$, $c_2=1$, and $L_T\to2$.
The actual physical equivalent (74.1) yields

$$
\frac{h(T/2)}{h(T)}\longrightarrow0,\qquad
\frac{h(T-T^{3/2})}{h(T)}\longrightarrow0.
\tag{74.14}
$$

For the second ratio the exponential logarithm is exactly

$$
-D_*^2\left(\frac1{T-T^{3/2}}-\frac1T\right)
=-\frac{D_*^2}{\sqrt T(1-\sqrt T)}
\longrightarrow-\infty,
\tag{74.15}
$$

while its polynomial factor tends to one. The first ratio has an
exponential factor $e^{-D_*^2/T}$. Relative errors from the actual
heat equivalent tend to zero at both ages. Consequently
$H_T\sim h(T)\sim M_T$. Combining the two finite bounds and
$N\to\infty$ proves (74.7), also at $\lambda=0,\infty$.
The allocation (74.11) remains valid even when $N|c_0|$ is small;
this explains the absence of any condition such as $N\sqrt T\to\infty$.
$\square$

The close control age differs from $T$ by a vanishing fraction of
$T$, but by much more than the $T^2$ scale on which the physical
exponential changes by a fixed factor. Its signal is therefore
negligible, although its interpolation weight tends to one. The
remaining control has vanishing weight. This yields total absolute
contrast weight two while canceling an arbitrarily large fixed
intercept and drift exactly.

### 74.3. Fixed-degree polynomial nuisance

**Corollary 74.2 (The same sharp constant for every fixed degree).**
Fix an integer $m\ge0$. Replace the sensor term in (74.2) by one
arbitrary deterministic polynomial
$q_{\boldsymbol a}(t)=\sum_{r=0}^m a_rt^r$, chosen before the
private seed and all observations, and take the supremum over
$\boldsymbol a\in\mathbb R^{m+1}$. Denote the resulting minimax
maximum error by $\mathcal R_N^{(m)}(T,\delta)$.
For all sufficiently small $T$ and every $N\ge1$,

$$
\mathcal R_N^{(m)}(T,\delta)
\ge\Phi\!\left(-\frac{\sqrt N\,M_T}{4\delta}\right).
\tag{74.16}
$$

For $m\ge1$, choose $m$ distinct fixed normalized ages
$0<\xi_0<\cdots<\xi_{m-1}\le1/2$. Define the $m+1$ controls
and final measurement location by

$$
\tau_j=\xi_jT\ (0\le j<m),\qquad
\tau_m=T-T^{3/2},\qquad \tau_{m+1}=T.
\tag{74.17}
$$

Let the weights for evaluating the degree-$m$ Lagrange interpolant
through the controls at $T$ be

$$
\omega_j(T)=
\prod_{\substack{0\le k\le m\\k\ne j}}
      \frac{T-\tau_k}{\tau_j-\tau_k}
\quad(0\le j\le m),
\qquad
c_j=-\omega_j\ (j\le m),\quad c_{m+1}=1.
\tag{74.18}
$$

Set $L_{m,T}=\sum_{j=0}^{m+1}|c_j|$ and
$H_{m,T}=\sum_{j=0}^{m+1}c_jh(\tau_j)$.
For $m=0$, use only the close control
$\tau_0=T-T^{3/2}$, the final location $\tau_1=T$, and
$(c_0,c_1)=(-1,1)$, so $L_{0,T}=2$.
For every $m\ge0$ and $N\ge m+3$, the explicit allocation

$$
n_j=\left\lfloor
       \frac{(N-m-2)|c_j|}{\sum_{k=0}^{m+1}|c_k|}
     \right\rfloor+1,\qquad 0\le j\le m+1,
\tag{74.19}
$$

uses at most $N$ observations and yields

$$
\mathcal R_N^{(m)}(T,\delta)
\le\Phi\!\left(
 -\frac{\sqrt{N-m-2}\,|H_{m,T}|}{2\delta L_{m,T}}
\right).
\tag{74.20}
$$

For fixed $m$, $L_{m,T}\to2$ and $H_{m,T}/M_T\to1$.
Thus the limit (74.7) and its sample constant hold unchanged for
$\mathcal R_N^{(m)}$. The assertion is for fixed degree, not for
a degree increasing with the observation budget or shrinking window.

*Proof.* The lower bound uses exactly the same two intercept choices
(74.8), with all higher polynomial coefficients zero.
For the upper bound, Lagrange interpolation gives the exact identities

$$
\sum_{j=0}^{m+1}c_j\tau_j^r=0,\qquad 0\le r\le m.
\tag{74.21}
$$

Subtract the interpolated control means from the final mean, centering
each at $m_0$ as in (74.12). The resulting Gaussian statistic has
means $\pm H_{m,T}/2$, independently of all nuisance coefficients,
and variance

$$
\delta^2\sum_{j=0}^{m+1}\frac{c_j^2}{n_j}
\le\frac{\delta^2L_{m,T}^2}{N-m-2}.
\tag{74.22}
$$

Formula (74.19) ensures $n_j\ge1$ and $\sum_jn_j\le N$;
the variance bound follows term by term exactly as in (74.12).
Thresholding the centered contrast gives (74.20), with a fair guess
if its mean contrast is zero.

For $j<m$, the factor corresponding to the close control in
(74.18) is
$\sqrt T/(\xi_j-1+\sqrt T)$. The remaining factors are fixed,
so $\omega_j=O(\sqrt T)$. The close-control weight satisfies

$$
\omega_m(T)=
\prod_{k=0}^{m-1}
       \frac{1-\xi_k}{1-\sqrt T-\xi_k}
\longrightarrow1.
\tag{74.23}
$$

Hence the full contrast coefficients have absolute sum tending to
two. Every fixed-age control has exponentially negligible signal,
since

$$
\frac{h(\xi_jT)}{h(T)}
\sim \xi_j^\beta
       \exp\!\left[-\frac{D_*^2(\xi_j^{-1}-1)}{T}\right]
\longrightarrow0,
\tag{74.24}
$$

and the close control has negligible signal by (74.15). The finitely
many control weights are bounded. Therefore
$H_{m,T}\sim h(T)\sim M_T$. For degree zero the same conclusion
follows directly from (74.15). Squeezing between (74.16) and (74.20)
proves the claimed limit. $\square$

### 74.4. Exact leading sample counts for the physical pairs

Fix $\delta>0$, $\varepsilon\in(0,1/2)$, and
$z_\varepsilon=\Phi^{-1}(1-\varepsilon)>0$. Let
$N_\varepsilon^{\mathrm{aff}}(T)$ be the smallest integer budget
whose minimax risk (74.3) is at most $\varepsilon$. For all
sufficiently small $T$, the finite inequalities give

$$
\left\lceil
 \frac{16\delta^2z_\varepsilon^2}{M_T^2}
\right\rceil
\le N_\varepsilon^{\mathrm{aff}}(T)
\le
3+\left\lceil
 \frac{4\delta^2L_T^2z_\varepsilon^2}{H_T^2}
\right\rceil.
\tag{74.25}
$$

For fixed polynomial degree $m\ge0$, the same lower bound holds for
$N_\varepsilon^{(m)}(T)$, and its corresponding upper bound is

$$
N_\varepsilon^{(m)}(T)
\le m+2+
\left\lceil
 \frac{4\delta^2L_{m,T}^2z_\varepsilon^2}{H_{m,T}^2}
\right\rceil.
\tag{74.26}
$$

The contrasts in these expressions are nonzero for small $T$.
Since $M_T\to0$, integer rounding and the fixed additive budget
are negligible. Both brackets yield the sharp equivalence

$$
N_\varepsilon^{\mathrm{aff}}(T)
\sim N_\varepsilon^{(m)}(T)
\sim \frac{16\delta^2z_\varepsilon^2}{M_T^2}
\sim \frac{16\delta^2z_\varepsilon^2}{A_*^2}
       T^{-2\beta}e^{2D_*^2/T}.
\tag{74.27}
$$

For the corresponding known pair without sensor nuisance, Corollaries
71.2 and 72.2 give leading constant $4\delta^2z_\varepsilon^2$
instead of $16\delta^2z_\varepsilon^2$. An arbitrary fixed
intercept therefore already forces a factor four in the leading
sample budget; any fixed additional polynomial degree costs no
further leading factor.

For the strictly positive three-arm pair (73.16), the instantaneous
heat formulas are

$$
\begin{aligned}
M_T&\sim\frac{96}{\sqrt{2\pi}}(T/2)^{13/2}e^{-4/T},\\
N_\varepsilon^{(m)}(T)
&\sim N_\varepsilon^{\mathrm{aff}}(T)
\sim
\frac{\pi\delta^2z_\varepsilon^2}{288}
      (2/T)^{13}e^{8/T}.
\end{aligned}
\tag{74.28}
$$

For its cumulative heat, replace $13/2$ by $17/2$ in the first
line and $13$ by $17$ in the second; the other constants are
unchanged.

For a fixed pair from Theorem 72.1, with its inherited constants
$C\ne0$, integer $d\ge1$ and $\alpha$, instantaneous heat gives

$$
\begin{aligned}
M_T&\sim
\frac{|C|}{\sqrt{\pi d}}(T/d)^{2\alpha-3/2}e^{-d^2/T},\\
N_\varepsilon^{(m)}(T)
&\sim N_\varepsilon^{\mathrm{aff}}(T)
\sim
\frac{16\pi d\,\delta^2z_\varepsilon^2}{C^2}
       (d/T)^{4\alpha-3}e^{2d^2/T}.
\end{aligned}
\tag{74.29}
$$

Cumulative heat replaces $\alpha$ by $\alpha+1$. In particular,
Example 72.3 has $C=-33177600$, $d=3$, $\alpha=5$, so its
instantaneous sample equivalent is

$$
\frac{48\pi\delta^2z_\varepsilon^2}{33177600^2}
       (3/T)^{17}e^{18/T}.
\tag{74.30}
$$

The positive physical coefficients and the two ground vectors in
every one of these formulas are fixed before the window, policy and
private seed are chosen.

### 74.5. A finite-window characterization by uniform approximation

**Proposition 74.3 (Uniform approximation determines the Gaussian testing scale).** In the polynomial-nuisance experiment, fix $T>0$, independent Gaussian noise of standard deviation $\delta>0$, and nuisance degree $m\ge0$. Suppose the known physical mean difference $h$ extends continuously to $[0,T]$. Let $\mathcal P_m$ be the polynomials of degree at most $m$ and set
$$
 d_m(T)=\inf_{p\in\mathcal P_m}\|h-p\|_{C([0,T])}.
$$
The causal minimax maximum error satisfies
$$
 \Phi\!\left(-\frac{\sqrt{N}\,d_m(T)}{2\delta}\right)
 \le R_{N,m}(T,\delta)
 \le
 \Phi\!\left(-\frac{\sqrt{N-m-2}\,d_m(T)}{2\delta}\right)
$$
for $N>m+2$. The upper bound uses deterministic repeated ages. In particular the asymptotic statement applies whenever $m$ is fixed, $N\to\infty$, and $\sqrt N\,d_m(T)/\delta$ has a limit, even when $T$ and $\delta$ vary.

*Proof.* The best approximating polynomial $p_*$ exists by finite dimensionality. If $d_m(T)=0$, choose opposing nuisance shifts to make the two means identical, which gives error $1/2$. For positive distance, use the two fixed parameter points with nuisance polynomials $-p_*/2$ for the plus label and $p_*/2$ for the minus label. Their difference is $h-p_*$, with magnitude bounded by $d_m(T)$ on every legal age. From an independent scalar Gaussian of variance $\delta^2$ and means $\pm d_m(T)/2$ simulate any query at the conditional chosen age by multiplying its centered observation by $(h-p_*)/d_m(T)$ and adding independent Gaussian noise of the remaining variance and the common midpoint. Iterating this kernel produces the entire causal transcript, including the private seed and stopped trials. The two parameter points are fixed before the seed. Their Gaussian comparison gives the displayed lower bound.

For the upper bound use the Chebyshev alternation theorem for polynomials. At $m+2$ ordered distinct ages $t_0,\ldots,t_{m+1}$ in $[0,T]$, the values of $h-p_*$ alternate between $\pm d_m(T)$. Take the weights $c_j=1/\prod_{k\ne j}(t_j-t_k)$. They alternate in sign and annihilate every polynomial of degree at most $m$, by the Lagrange formula for the coefficient of degree $m+1$. Therefore
$$
 \left|\sum_j c_j h(t_j)\right|=d_m(T)\sum_j|c_j|.
$$
If the first age is zero, approach it by positive ages and recompute the weights, maintaining exact moment cancellation and taking the limit of the displayed ratio. For any such legal ages let $L=\sum_j|c_j|$ and allocate $\lfloor (N-m-2)|c_j|/L\rfloor+1$ repetitions to age $t_j$. The total count is at most $N$. In the weighted contrast of the sample means, the nuisance polynomial cancels and the noise variance is at most $\delta^2L^2/(N-m-2)$. Subtract the known midpoint and use the sign matching the physical contrast. This gives the same error at every fixed nuisance under both labels. Taking the infimum over designs also allows the approximation of a zero age described above. $\square$

For the early heat pairs of §74, $d_m(T)\sim M_T/2$ for each fixed $m$. The constant polynomial $M_T/2$ gives the upper estimate once the physical contrast is positive at all sufficiently short ages. The interpolation contrast of the polynomial-nuisance construction gives the lower estimate by pairing it with $h-p$ for any $p\in\mathcal P_m$. Its absolute coefficient sum tends to two and its signal is asymptotic to $M_T$. This gives the same factor four in the sharp sample count.

### 74.6. Attribution and verification boundary

The full-curve weighted-measure classification and its grounded-flux
criterion are inherited from Theorem 69.1 and Corollary 69.3. The
strictly positive cancellation fixtures, their physical short-age
equivalents, and the known-pair causal Gaussian comparison are inherited
from §§71–72. The physical normalization and contour estimates are
those of §§65–66. The new implications proved here are finite
completeness of the return filtration, including the zero-ground
boundary, and matching nuisance-uniform composite minimax bounds with
their sharp sampling constant. The fixed-degree corollary uses the
explicit Lagrange-control construction and integer allocation above.
These proofs develop the supplied independent ordinary proof without
replacing the inherited results or their attribution.

The complete-return data are exact limiting data. Finite-noise stability for extracting those coefficients remains open. The statistical statements concern the separate finite experiment with independent Gaussian readouts and one fixed nuisance polynomial.

## 追加锚（本行以下为增补区）

## 75. The sharp return count and grounded-flux index obstruction

This append-only section sharpens the sufficient count in Theorem 73.1.
It uses the notation and the exact physical return filtration of §73,
and the known-pair composite experiment of §74. All new results here
are **repo-derived**: they follow from those repository results and
the ordinary algebraic arguments below. The sharper count is

$$
K_B^\sharp=\left\lfloor\frac{B+1}{4}\right\rfloor+1,\qquad B\ge1.
\tag{75.1}
$$

### 75.1. The uniform statement and its quantifiers

**Theorem 75.1 (Sharp uniform completeness, repo-derived).**
Fix one physical star as in §73.1, with positive fixed edge
conductivities, densities, vertex masses, centre ground, and common
thermal length $\ell>0$. Let $B$ be the total number of distinct
positive leaf relaxation coefficients $b_i=a_i/m_i$ on this star.
The first $K_B^\sharp$ complete nontrivial returns determine precisely
the full one-port fibre on the entire nonnegative leaf-ground orthant:
their equality is equivalent to equality of every weighted measure
$\mu_{b,p}$, of all complete returns, and of the full centre impedance,
instantaneous heat, or cumulative heat curve.

More precisely, for every $k\ge1$, two assignments which have different
full curves but equal returns $1,\ldots,k$ have at least $4k-1$
active relaxation classes after cancellation of identical signed
atoms in (73.5). For every $k\ge1$ there exists a single fixed physical
star with exactly $4k-1$ classes and a pair of strictly positive
leaf-ground assignments whose first unequal return is $k+1$.
There also exists such a star and a nonnegative pair whose grounded
flux indices differ, even though that star's full curve determines
the index on its whole nonnegative orthant.

Consequently (75.1) is the smallest sufficient count uniformly over
all physical stars having $B$ distinct relaxation classes. For every
$B$ some fixed star attains this worst case. For an individual star, the masses and weights may permit an earlier
complete prefix. The statement concerns recovery of the full fibre;
labelled recovery and index recovery additionally have exactly the
weight criteria of Corollary 73.2.

*Proof.* Lemmas 75.2 and 75.3 below give $B'\ge4k-1$ for any
nonalias pair with $k$ equal returns, where $B'\le B$ counts its
active classes. If $K_B^\sharp$ returns agree for a nonalias pair,
they would require
$B\ge4K_B^\sharp-1>B$, a contradiction. The full-fibre equivalences
then follow from Theorem 73.1. The constructions in §§75.4–75.5
attain first disagreement $k+1$ with $B'=4k-1$. For arbitrary
$B\ge3$ take $k=\lfloor(B+1)/4\rfloor$ and add identical positive
leaves at $B-(4k-1)$ new relaxation values, as described below.
For $B=1,2$, one return suffices by the same bound. Zero nontrivial
returns never suffice uniformly: $R_{p,0}$ is ground independent,
whereas changing one leaf from rate zero to a positive rate changes
its weighted measure and full curve. With one leaf in each class
and the fixed positive centre this also changes the grounded flux
index. Thus the count one is sharp for $B=1,2$. $\square$

### 75.2. Normal coordinates and all principal parts, including zero

Retain $H,D,P,Q$ and the physical coefficients $H_j$ of (73.6).
Here $H_j$ denotes the coefficient of $v^j$ in $H(z^2,z+v)$,
so it includes the factor $(-b_a)^j$. Introduce a different,
normal-to-$Q$ coordinate system

$$
X=z^2+t,\qquad Y=z,\qquad
H(z^2+t,z)=\sum_{j\ge0}F_j(z)t^j.
\tag{75.2}
$$

This distinction is necessary: $F_j$ and $H_j$ are generally
different rational functions. Since $D(z^2,z)\ne0$ in
$\mathbb R(z)$, it is a unit in $\mathbb R(z)[[t]]$.
Moreover $Q(z^2+t,z)=t$. Polynomial division by the monic
polynomial $Q=X-Y^2$ shows that

$$
Q^k\mid P
\quad\Longleftrightarrow\quad
F_0=\cdots=F_{k-1}=0.
\tag{75.3}
$$

Indeed, writing $P=Q^\kappa U$ with $Q\nmid U$ gives
$U(z^2,z)\ne0$, and hence order exactly $\kappa$ in $t$.
The zero polynomial case has all coefficients zero. This is an
equivalence of formal series over a rational-function field; no
pointwise nonvanishing at $z=0$ is being assumed. By Theorem 73.1,
(75.3) is also equivalent to equality of physical returns $1,\ldots,k$.

**Lemma 75.2 (Exact inverse-power moment criterion, repo-derived).**
Let $k\ge1$. If a nonempty surviving signed atom set has $k$ equal
returns, every surviving quadratic factors uniquely as

$$
z^2+bz+p=(z+u)(z+v),\qquad
0\le u<v,\qquad b=u+v>0,\qquad p=uv.
\tag{75.4}
$$

Write its nonzero signed coefficient as $c_{uv}$, and set it to zero
for absent unordered pairs. At each active root $u$, let $N(u)$
be the distinct neighbors joined to it by surviving pairs. Then
equality of the first $k$ returns is equivalent to

$$
\sum_{v\in N(u)}\frac{c_{\{u,v\}}}{(v-u)^m}=0,
\qquad m=1,\ldots,2k-1,\quad\text{for every active }u,
\tag{75.5}
$$

where $c_{\{u,v\}}$ is the same coefficient at either endpoint.
The difference $v-u$ is negative when $v<u$. Equivalently, equality
of the first $k$ returns is characterized by the factorization (75.4)
and the moment equations (75.5).

*Proof.* By §73 and (75.3), the zeroth coefficient is zero:
$F_0=H_0=\sum_a\gamma_a/(z^2+b_a z+p_a)=0$.
A repeated quadratic root would give a double pole that no other
distinct monic quadratic can cancel: another quadratic with that
double root would be the same already combined atom, and all
other terms have at most simple poles there. A nonreal root
likewise belongs to only one distinct real monic quadratic, since
its conjugate must be the other root. Its simple pole could not
cancel. Thus all quadratic roots are real and simple. Since
$b>0$ and $p\ge0$, both roots are nonpositive, giving (75.4).
There is only one atom for each unordered pair.

The first $k$ coefficients in the normal coordinates are now

$$
F_j(z)=(-1)^j\sum_{\{u,v\}}
          \frac{c_{uv}}{[(z+u)(z+v)]^{j+1}},
\qquad 0\le j<k.
\tag{75.6}
$$

Fix an active $u$ and put $x=z+u$, $d=v-u\ne0$ at an incident
edge. The local expansion is

$$
\frac{1}{[x(x+d)]^{j+1}}
=\sum_{r\ge0}(-1)^r\binom{j+r}{r}
              \frac{x^{r-j-1}}{d^{j+r+1}}.
\tag{75.7}
$$

For $0\le r\le j$ its contribution to the coefficient of
$x^{-(j+1-r)}$ in $F_j$ is therefore

$$
(-1)^{j+r}\binom{j+r}{r}
\sum_{v\in N(u)}\frac{c_{\{u,v\}}}{(v-u)^{j+1+r}}.
\tag{75.8}
$$

The binomial constants are nonzero. Thus the principal parts for
this $j$ give precisely exponents $m=j+1,\ldots,2j+1$.
Their union over $0\le j<k$ is exactly
$m=1,\ldots,2k-1$. Necessity of (75.5) follows. Conversely these
moments annihilate all principal parts of every $F_j$, $j<k$.
Those rational functions have no other poles and decay at infinity,
so they vanish identically. Equations (75.3) and Theorem 73.1
give sufficiency. No translation of roots is needed anywhere in
this proof, including at $u=0$. $\square$

### 75.3. Endpoint counting and rigidity at equality

**Lemma 75.3 (Active-class lower bound and extremal moments, repo-derived).**
In Lemma 75.2 every active root has at least $2k$ distinct neighbors.
The number $B'$ of active relaxation classes is at least $4k-1$.
If $B'=4k-1$, the smallest and largest active roots each have
exactly $2k$ neighbors and are joined to each other. At the
smallest root $u_-$ one has

$$
S_0=\sum_{v\in N(u_-)}c_{\{u_-,v\}}\ne0.
\tag{75.9}
$$

*Proof.* At a root of degree $s\le2k-1$, use the first $s$
equations in (75.5). The nodes $x_v=1/(v-u)$ are nonzero and
distinct. The matrix $(x_v^m)_{1\le m\le s}$ is an ordinary
Vandermonde matrix times an invertible diagonal matrix. It forces
all incident $c_{\{u,v\}}$ to be zero, a contradiction. Hence
every active degree is at least $2k$.

Let $u_-,u_+$ be the extreme active roots, with degrees $d_-,d_+$.
The $d_-$ sums $u_-+v$ are distinct and at most $u_-+u_+$;
the $d_+$ sums $u_++v$ are distinct and at least $u_-+u_+$.
Their only possible shared class is that one sum, and sharing it
requires the edge $\{u_-,u_+\}$. Consequently

$$
B'\ge d_-+d_+-1\ge4k-1.
\tag{75.10}
$$

When $B'=4k-1$, equality holds throughout: both degrees equal
$2k$, the extreme edge is present, and every active class belongs
to the union just counted. If (75.9) were zero, the $2k$ incident
coefficients at $u_-$ would annihilate powers $m=0,\ldots,2k-1$
at $2k$ distinct nodes $x_v$. The invertible Vandermonde matrix
would force every one to vanish. This contradiction proves
$S_0\ne0$. The same assertion holds at the largest root. $\square$

### 75.4. A rational construction attaining the bound

**Theorem 75.4 (Matching positive physical fixtures, repo-derived).**
For every $k\ge1$, a finite rational construction realizes exactly
$4k-1$ active classes, equal complete returns $1,\ldots,k$,
and unequal return $k+1$, with strictly positive grounds on both
assignments of one fixed star.

*Proof.* Set

$$
n=4k^2+10k-2,\qquad
\mathcal E=\{\{u,v\}:1\le u<v\le n,\
                    u+v=n+1+h,\ |h|\le2k-1\}.
\tag{75.11}
$$

There are $4k-1$ possible sums. For each $h$ their number of
unordered distinct pairs is $\lfloor(n-|h|)/2\rfloor$.
For a half-integer or integer $x$, $\lfloor x\rfloor\ge x-1/2$.
It follows that

$$
\begin{aligned}
|\mathcal E|
&=\sum_{h=-(2k-1)}^{2k-1}
                 \left\lfloor\frac{n-|h|}{2}\right\rfloor\\
&\ge \frac{(4k-1)(n-1)}2-k(2k-1)\\
&=(2k-1)n+(4k-1)+\frac12
 >(2k-1)n+(4k-1).
\end{aligned}
\tag{75.12}
$$

Use a variable $c_{uv}$ for every pair in $\mathcal E$.
Impose all $(2k-1)n$ equations (75.5), counting even the
redundant ones, and one zero-total-mass equation per possible class:

$$
\sum_{\{u,v\}\in\mathcal E:\ u+v=b}c_{uv}=0.
\tag{75.13}
$$

This homogeneous rational system has fewer rows than columns by
(75.12), so has a nonzero rational null vector. Discard its zero
edges and isolated roots. Lemma 75.2 gives $k$ equal returns.
The signed rational function is nonzero: its distinct linear
denominators $X+(u+v)Y+uv$ are independent by the line-restriction
argument in §73.2. Equivalently its nonempty signed weighted
measure has not canceled. Thus it is a nonalias candidate.
Lemma 75.3 forces at least $4k-1$ active sums, and there were only
that many possible sums: every class is active. An additional equal
return would require at least $4(k+1)-1=4k+3$ active classes.
Therefore its first difference is exactly $k+1$; both $F_k$ and
the physical $H_k$ are nonzero.

For physical realization fix a class $b$. Its positive coefficients
and absolute negative coefficients have a common total $M_b>0$
by (75.13). Couple each positive atom $e$ to each negative atom $f$
with positive weight

$$
w_{ef}=\frac{c_e(-c_f)}{M_b}.
\tag{75.14}
$$

Its row sums are $c_e$ and its column sums are $-c_f$.
Use one labelled leaf for each such coupling, with the same
parameters in the two assignments:

$$
m=\frac{w_{ef}}{b^2},\qquad
a=\frac{w_{ef}}b,\qquad
c=\rho=a,\qquad
\text{physical length}=\ell.
\tag{75.15}
$$

Then $\sqrt{c\rho}=a$, $a/m=b$, $a^2/m=w_{ef}$ and the
thermal length is $\ell$. The two grounds on that leaf are
$g^+=m u_e v_e$ and $g^-=m u_f v_f$. They are strictly positive,
since the original roots lie in $\{1,\ldots,n\}$.
Take independently $m_o=g_o=1$ at the centre.
All physical parameters except leaf grounds are fixed, and the
signed leaf measure is exactly the constructed vector. Hence the
physical return conclusions follow from §73.

For any larger specified total class count $B$, append one leaf
at each required new positive $b$, avoiding the existing finite
class set. Give it any positive weight, use (75.15), and give it
the same positive rate on both assignments. These neutral leaves
contribute no signed atom; the changed common centre denominator
is still a unit in the exact filtration. Thus they preserve the
first unequal return while bringing the total class count to $B$.
$\square$

### 75.5. The same sharpness for a full-curve-identifiable flux index

**Corollary 75.5 (Finite returns can miss the grounded-flux index,
repo-derived).** For every $k\ge1$ a fixed star with exactly
$4k-1$ relaxation classes satisfies the full-curve index criterion
of Corollary 73.2 on its whole nonnegative orthant, yet has two
assignments with equal first $k$ returns and different numbers $G$
of positive vertex grounds. Their actual grounded flux kernel
dimensions $G-1$ and paired heat supertraces $1-G$ differ.
Their first unequal return is $k+1$.

*Proof.* Start with the rational vector of Theorem 75.4 and let
$u_-$ be its smallest active root. By Lemma 75.3 it has exactly
$2k$ neighbors and the nonzero zeroth moment $S_0$ in (75.9).
Translate every active root by $-u_-$. This preserves all
differences, all equations (75.5), and all class mass equations;
each class sum becomes $b-2u_-$, still strictly positive because
every edge has distinct nonnegative translated endpoints.
Classes stay distinct. Products are now nonnegative, and an edge
has product zero if and only if it is incident to the translated
minimum zero. The signed total at those zero-product atoms is
still $S_0\ne0$. This translation is for the index construction,
not for proving Lemma 75.2.

Multiply all coefficients by a common positive denominator and
if desired divide by their common integer gcd. Thus all signed
coefficients are integers, and $S_0$ remains nonzero. In each
class match the individual positive units to the negative units
in any order. Use one leaf of weight $w=1$ per matched unit,
with (75.15) at its translated $b$, and use the products of the
two matched atoms as its two ground-to-mass ratios. Multiplicity
blocks are merely a compact description of these finitely many
unit leaves, not a replacement by heavier leaves.

The star is common to both assignments; its centre again has
$m_o=g_o=1$. Every class consists entirely of weight-one leaves.
Consequently any two subsets of equal total weight have equal
cardinality, so Corollary 73.2 makes the grounded-flux index
recoverable from the full curve on the whole orthant.
Let $U_+,U_-$ denote the counts of zero-ground leaves on the
two assignments, and let $L$ be their common total leaf count.
The signed zero mass equals the difference in counts:

$$
U_+-U_-=S_0\ne0,\qquad
G_+-G_-=(1+L-U_+)-(1+L-U_-)=-S_0\ne0.
\tag{75.16}
$$

Since the centre has positive ground, $G_\pm>0$. The physical
ground-current complex cited in Corollary 73.2 therefore has
kernel dimensions $G_\pm-1$ and supertraces $1-G_\pm$.
They differ, while (75.5), (75.13), and the exact filtration give
the same first $k$ returns and first difference $k+1$.

Neutral padding can preserve this stronger example too: take
one weight-one leaf in each new class and choose an identical
positive ground on both assignments. It increases both $G$'s
equally and leaves their difference nonzero; every class still
has the full-curve equal-cardinality property. Combined with the
$B=1,2$ observation in Theorem 75.1, this proves worst-case
sharpness of (75.1) also for index recovery within the class of
stars on which the index is full-curve identifiable. Arbitrary
weights which violate that criterion can instead have all-time
index aliases, as already described in Corollary 73.2. $\square$

### 75.6. Physical short-age and composite-statistical transfer

**Corollary 75.6 (The first unequal return fixes the testing
exponent, repo-derived).** Fix any one of the nonalias pairs
above, with $\ell$ fixed before the observation window. For
instantaneous or cumulative physical heat, fixed nonzero Gaussian
noise $\delta$, fixed maximum binary error
$\varepsilon\in(0,1/2)$, and one arbitrary fixed-degree polynomial
sensor nuisance as in §74, the least known-pair composite budget
satisfies

$$
\log N_\varepsilon^{(m)}(T)
\sim \frac{2((k+1)\ell)^2}{T}
\qquad(T\downarrow0,\ m\ge0\text{ fixed}).
\tag{75.17}
$$

*Proof.* The exact filtration gives
$\kappa=\operatorname{ord}_Q P=k$. Section 73.4 therefore applies
with $D_*=(k+1)\ell$ and a nonzero leading physical coefficient.
Its contour estimate gives
$|h(t)|\sim A_*t^\beta e^{-D_*^2/t}$ after orienting the pair,
with $A_*>0$ and fixed $\beta$. Corollary 74.2 and (74.27) give

$$
N_\varepsilon^{(m)}(T)
\sim \frac{16\delta^2[\Phi^{-1}(1-\varepsilon)]^2}{A_*^2}
          T^{-2\beta}e^{2D_*^2/T}.
\tag{75.18}
$$

Taking logarithms proves (75.17); changing from instantaneous to
cumulative heat changes the power $\beta$ and not this exponent.
All nuisance coefficients are selected before the private random
seed, exactly as in §74. $\square$

This transfer is a statement about testing a fixed known pair in
the specified composite experiment. It does not assert a method
for generally extracting complete-return coefficients from noisy
data, nor stability of that limiting extraction.

### 75.7. Exact replay and attribution boundary

The exact rational replay builds the rational
moment-and-class-mass matrix in (75.11)–(75.13), with roots and
edges in increasing order, and computes its exact nullspace using
SymPy DomainMatrix. It chooses the first basis row, clears
denominators, divides by the integer gcd, and fixes the first
nonzero coefficient to be positive. Python Fraction arithmetic
independently checks every root moment, class mass, unit-leaf
physical normalization, and signed-atom reconstruction.

For each of the positive and translated fixtures it also directly
checks every principal-part coefficient of the actual physical
$H_j(z)=\sum c_{uv}[-(u+v)]^j/[(z+u)(z+v)]^{j+1}$ for $j<k$,
and exhibits a nonzero principal part of $H_k$. The normal-coordinate
$F_j$ checks are separate. Thus the replay tests the physical
filtration, not just the normal-coordinate equations. The
individual rational functions decay at infinity, so checking all
their possible principal parts is an exact identity certificate.
For $k=1,2$, it obtained respectively $3,7$ active classes with
$7,30$ signed atoms. The differences in positive-ground count
$G_+-G_-$ were $4$ and $702$, respectively.

Actual replays with Python 3.9.6 and SymPy 1.14.0 gave the following
results. The matrix includes every imposed row, including dependent
ones; nullity is computed exactly, not inferred from row count.

| $k$ | $n$ | Matrix rows by columns | Nullity | Active atoms | Active roots | Active classes | Extreme degrees | $S_0$ | First unequal return |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 12 | $15\times16$ | 4 | 7 | 6 | 3 | $(2,2)$ | $-4$ | 2 |
| 2 | 34 | $109\times111$ | 13 | 30 | 12 | 7 | $(4,4)$ | $-702$ | 3 |

In both replays the smallest original active root is one, and the
index construction translates by minus one. Direct physical
evaluations, independently of the nonzero principal-part witnesses,
were

$$
\begin{array}{c|cc}
k&H_k(1)\text{ before translation}&H_k(1)\text{ after translation}\\ \hline
1&9335/2944656&221/7260\\
2&-179712507/870958144000&-6915537447/2494850716160 .
\end{array}
\tag{75.19}
$$

The translated class sums for $k=1$ are $10,11,12$, with common
positive/negative coefficient masses $40,44,40$. For $k=2$ the
class sums are $30,\ldots,36$, with common masses
$5707520,17253516,34113408,45921232,34113408,17253516,5707520$.
Unit matching gives, respectively,

| $k$ | $(G_+,G_-)$ | Flux kernel dimensions | Heat supertraces |
| --- | --- | --- | --- |
| 1 | $(85,81)$ | $(84,80)$ | $(-84,-80)$ |
| 2 | $(145409553,145408851)$ | $(145409552,145408850)$ | $(-145409552,-145408850)$ |

All assertions passed, including the vanishing physical principal
parts for every $j<k$ and the nonzero minimum-root zeroth moment.
The large leaf count in the second fixture is represented by exact
integer multiplicities; no claim of a minimal arm count is made.

The mathematical inputs and their attribution are those of §§73–74:
the exact dynamic-mass star resolvent and filtration, weighted
full-curve fibre, grounded-flux index criterion and physical
inverse-transform estimates, and fixed-polynomial-nuisance
known-pair Gaussian experiment. The sharper active-class bound,
matching rational construction, and downstream index sharpness
proved here are repo-derived. No external novelty, Lean
formalization, repository build, or official acceptance is claimed
by this prose and rational replay.

## 追加锚（本行以下为增补区）

## 76. Exact adaptive classification on a calibrated grounded-flux path

Use the connected physical star and ground path $\gamma(x)$ of
[Theorem 63.6](METRIC_HIDDEN_BETTI_SENSOR_AND_FREQUENCY_COUNTS.md#63-physical-heat-recovery-on-a-fixed-metric-graph-with-finite-robin-grounds),
with the path shortened to $0\le x\le a$ as needed. All physical masses,
edges and the specified low spectrum and scalar calibration readings
are common. The missing endpoint ground is $\gamma_1(x)=x$.
The actual grounded flux index differs by one between $x=0$ and $x>0$,
as in Corollary 63.7 of that volume.

Let $A_x$ be the scalar generator and let $B$ include the
finite-dimensional unit-mass vertex space. Allow full vertex heat
matrix readings $B^*e^{-tA_x}B$ at $t>0$ and full vertex impedance
matrix readings $B^*(A_x+s)^{-1}B$ at $s\ge0$. Each query returns one
matrix with independent additive Gaussian noise of standard deviation
$\sigma_H>0$ or $\sigma_R>0$ in its listed entries. The variance and
entry convention are held fixed under both labels. Equivalently the
mean $f_x(q)$ is the vectorized matrix divided by that standard
deviation and the observation has identity noise covariance. The same
conclusions hold if queries are restricted to individual entries
and the allowed heat entries include $(1,1)$.

**Theorem 76.1 (The nearest grounded alternative is least favorable).**
There is a fixed $a>0$ such that for each $0<\eta\le a$ and each
integer $N\ge0$, testing $x=0$ against all $x\in[\eta,a]$ has exact
minimax worst error
$$
 R_N(\eta)=\Phi\!\left(-\frac{\sqrt N\,M(\eta)}2\right),\qquad
 M(\eta)=\max_q\|f_\eta(q)-f_0(q)\|_2 .
$$

The minimax infimum includes randomized causal query selection,
early stopping and arbitrary measurable decisions. Nature fixes
$x$ before the private seed. Repeating a best query for the pair
$(0,\eta)$ attains the risk for the whole composite alternative.
If the alternative includes all $x\in(0,a]$, the minimax error is
$1/2$ for every finite $N$. As $\eta\downarrow0$,
$$
 M(\eta)=\eta M_0+O(\eta^2),\qquad
 M_0=\max_q\|\partial_x f_0(q)\|_2>0.
$$

Thus $N\eta^2\to\rho\in[0,\infty]$ gives limit
$\Phi(-M_0\sqrt{\rho}/2)$, with the limiting conventions at zero
and infinity.

**Proof.** The physical potential derivative $V_x=\partial_xA_x$
is bounded and supported on the vertices. Its derivative is bounded
on a closed interval by the analytic calibration construction.
The entire scalar family has common positive spectral floor $\lambda$.
For heat the derivative is
$$
 \partial_x B^*e^{-tA_x}B
 =-\int_0^t B^*e^{-(t-u)A_x}V_x e^{-uA_x}B\,du .
$$

It is bounded by $C t e^{-\lambda t}$ in the finite matrix norm.
Differentiating again gives norm at most $C(t+t^2)e^{-\lambda t}$.
For impedance the derivative is
$-B^*(A_x+s)^{-1}V_x(A_x+s)^{-1}B$. Its first and second
derivatives are bounded by
$C[(\lambda+s)^{-2}+(\lambda+s)^{-3}]$.
These estimates use the bounded vertices-only perturbation and
uniform spectral floor, and survive all the stated entry conventions.
The differences and first derivatives extend continuously to the
compactified age and shift ranges. At the added heat endpoints
and the infinite impedance shift their values vanish.
The $(1,1)$ heat derivative divided by $t$ tends to
$-\gamma_1'(0)=-1$ before standardization as $t\downarrow0$,
by strong semigroup continuity on the vertex subspace. Hence
$M_0>0$. Uniform Taylor bounds give the expansion of $M(\eta)$.
After shortening $a$, both maxima occur at actual queries.

For fixed $\eta$ choose a maximizing query $q_\eta$ and put
$u_\eta=(f_\eta(q_\eta)-f_0(q_\eta))/M(\eta)$.
Uniform Taylor bounds give
$$
 u_\eta^{\mathsf T}\partial_x f_0(q_\eta)\ge M_0-O(\eta).
$$

The uniform second-derivative bound then makes
$u_\eta^{\mathsf T}\partial_x f_x(q_\eta)>0$
for every $0\le x\le a$ and every $0<\eta\le a$, by one choice
of smaller positive $a$. Consequently the projected mean
displacement from the null is at least $M(\eta)$ for the entire
alternative. The midpoint Gaussian test using $N$ copies
of this projection has maximum error at most the formula.

For the matching lower bound restrict to the pair $(0,\eta)$.
At a query $q$ center its observation at the pair midpoint and put
$d(q)=f_\eta(q)-f_0(q)$. Starting with independent scalar master
observations $X_k\sim N(\pm M(\eta)/2,1)$, simulate the centered
response at the selected query by
$$
 \frac{d(q_k)}{M(\eta)}X_k+U_k,\qquad
 U_k\sim N\!\left(0,I-\frac{d(q_k)d(q_k)^{\mathsf T}}{M(\eta)^2}\right).
$$

The positive covariance is allowed to be singular. The auxiliary
normal is conditionally independent of the current master reading
and all past noises. This model-independent simulation has the
right Gaussian mean and covariance at every step, so it reproduces
any adaptive transcript including its private seed and stop.
The symmetric likelihood test of the scalar master experiment
has error $\Phi(-\sqrt N M(\eta)/2)$, and data processing gives
the lower bound. This is the vector-response extension of the
known-pair argument in §59 of the preceding volume. Both fixed
parameters are chosen before any randomization. Letting
$\eta\downarrow0$ proves the no-gap result and the scale limit.
$\square$

**Corollary 76.2 (Exact bounded-noise threshold).** On the same
calibrated path suppose each standardized vector has error in the
Euclidean ball of radius $\delta$. For $N\ge1$ and $\eta>0$
there is exact worst-case classification if $2\delta<M(\eta)$,
and the minimax randomized error is $1/2$ if $2\delta\ge M(\eta)$.
For the unrestricted positive stratum the latter holds at
every $\delta>0$.

**Proof.** The projected midpoint test at $q_\eta$ succeeds below
the threshold because the projected means are separated by
at least $M(\eta)$. At and above the threshold, the midpoint
response map for the pair $(0,\eta)$ is admissible at every query.
The two underlying error maps can be fixed before the private seed.
Both models then have identical transcripts even under adaptive
queries and repetition. A fair guess attains the lower bound.
For the unrestricted stratum choose $\eta$ small enough that its
pair meets the threshold. $\square$

The exact scalar calibration is the one in Theorem 63.6, including
arbitrary prescribed finite families of scalar ages and shifts from
its hypotheses. The new minimax statement uses one physical
ground-presence stratum on that same calibration path and permits
all adaptive queries in the stated vertex instruments. The full
two-arm model away from the path is a larger composite experiment.

## 追加锚（本行以下为增补区）
