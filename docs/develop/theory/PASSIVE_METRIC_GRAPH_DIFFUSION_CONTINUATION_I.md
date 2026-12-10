# Passive metric-graph diffusion, continuation I

This volume continues [Finite data and static dissipation in passive metric-graph diffusion](PASSIVE_METRIC_GRAPH_DIFFUSION.md), through §81, at Theory source `03b5e9aff59a1a5c2d245633fff454dd263a74a2`. Section 82 retains the physical total-current convention of §67 and the antecedents identified below in the preceding volume. It begins a separate volume because that manuscript has 4,949 lines. Existing numbering and source bytes are preserved. This volume follows the append-only Theory source convention and ends with its terminal append anchor.

The manuscript is repository-derived ordinary analytic mathematics, with finite exact and numerical consistency checks; no external priority or Lean kernel certification is claimed. Codex authored the proof on 10 December 2026. A separate Codex review session checked the pinned physical model, all quantifiers and raw readings, replayed the finite certificates, and approved ordinary proof publication with the numbering and scope clarifications incorporated here. Author and reviewer belong to the same model family; no additional independent model consensus is asserted. Publication uses the repository's theory-volume-template and codex-theory-ingest conventions. The finite replay checks algebra and samples; the quantified conclusions rest on the written analytic proofs.

## 82. Hidden diamond branches: full boundary fibres and six physical readings

We use the physical conormal and total-current convention of §§67 and 74. The coincident-pole residue argument of §76.2, the twin redistribution of §69.4, and the star classifications and self-reading results of §§74–80, particularly Theorem 79.1, are antecedents. The following combines those mechanisms on a fixed hidden diamond and establishes its finite boundary modulus and labelled inverse. The claims are ordinary analytic proofs.

Fix known lengths $b,\beta>0$. The named vertices are the boundary tips $p_L,p_R$, junctions $v_L,v_R$, and hidden vertices $h_1,h_2$. The edges are $p_Lv_L,p_Rv_R$ of length $\beta$ and $v_Lh_j,h_jv_R$ of length $b$, for $j=1,2$. There are no other edges. At each tip and junction the known atomic mass and ground are both one. The two leads have known $\kappa=\mu=1$. On both edges of branch $j$ put $\kappa=\mu=a_j$, and at its hidden vertex put
$$
m_{h_j}=a_j\eta_j,\qquad g_{h_j}=a_j\gamma_j.
$$
The six coordinates $p=(a_1,a_2,\eta_1,\eta_2,\gamma_1,\gamma_2)$ range independently over $(0,\infty)^6$. In particular the normalized hidden ground is $\gamma_j/\eta_j$. All lengths, support and edge diffusivities are fixed.

The heat norm and closed energy form on continuous edgewise $H^1$ functions are
$$
\|u\|_H^2=\sum_e\int_e\mu_e|u_e|^2+\sum_i m_i|u_i|^2,
\qquad
\mathfrak a(u,u)=\sum_e\int_e\kappa_e|u'_e|^2+\sum_i g_i|u_i|^2.
$$
At shift $s=z^2>0$ the cable equation is $\kappa u''=s\mu u$. Summed outward conormal currents plus $(m_i z^2+g_i)u_i$ equal the applied total current. Write $K(z)u=I$ and $Z(z)=K(z)^{-1}$. Each scalar $Z_{ij}$ means current injection at $j$ and temperature observation at $i$, with zero initial state and zero currents elsewhere. A known causal pulse with nonzero Laplace transform at $s$ realizes this reading by division by that transform. A hidden cross reading requires a temperature sensor at the hidden vertex; its self reading requires current injection there as well.

Let $B=(p_L,p_R)$. The total-current boundary DtN matrix $\Lambda_B$ prescribes both tip temperatures with zero internal currents; $Z_{BB}=\Lambda_B^{-1}$. The convention excluding tip storage and ground subtracts the known $(z^2+1)I$, and satisfies the same equality and difference claims below.

### Physical reduction

Put
$$
\begin{gathered}
x=z^2,\quad F=z\coth(bz),\quad G=z\operatorname{csch}(bz),\quad
\ell=z\coth(\beta z),\quad c=z\operatorname{csch}(\beta z),\\
P=x+1,\quad V=P+\ell,\quad A=a_1+a_2,\quad
d_j=\eta_jx+\gamma_j+2F,\\
R=a_1/d_1+a_2/d_2,\quad U=P+AF,\quad r=G^2R.
\end{gathered}
$$
An interval contributes the exact conormal block $az\left(\begin{smallmatrix}\coth(bz)&-\operatorname{csch}(bz)\\-\operatorname{csch}(bz)&\coth(bz)\end{smallmatrix}\right)$. Its eigenvalues $az\tanh(bz/2)$ and $az\coth(bz/2)$ are positive. Adding the positive atomic terms proves $K>0$. Eliminating $h_1,h_2$ gives the junction block $UI-rJ$, with $J$ the two-by-two all-ones matrix. Consequently
$$
\Lambda_B=VI-c^2[(U+\ell)I-rJ]^{-1}.
\tag{82.1}
$$
Set
$$
D_a=U+\ell,\quad D_s=U-2r+\ell,\qquad
T_a=(V-c^2/D_a)^{-1},\quad T_s=(V-c^2/D_s)^{-1}.
$$
The boundary self and cross readings are
$$
Y=Z_{p_Lp_L}=(T_s+T_a)/2,\qquad C=Z_{p_Rp_L}=(T_s-T_a)/2>0.
\tag{82.2}
$$
All denominators are positive. Indeed $d_j>2F$ and $F^2-G^2=x$ imply $AF-2r>Ax/F>0$. Thus the junction Schur matrix is at least $PI$. Also $\Lambda_B\ge PI$: minimizing the full positive quadratic form over internal coordinates retains the fixed tip atomic contribution $P\|u_B\|^2$.

At each positive shift the full boundary matrix gives the analytic deembedding
$$
\begin{gathered}
T_a=Y-C,\quad T_s=Y+C,\qquad
D_a=\frac{c^2}{V-1/T_a},\quad D_s=\frac{c^2}{V-1/T_s},\\
A=\frac{D_a-\ell-P}{F},\qquad r=(D_a-D_s)/2,\qquad R=r/G^2.
\end{gathered}
\tag{82.3}
$$
Every denominator is strictly positive at physical data. If $A$ is already known, one raw $C$ at another shift suffices: compute $D_a,T_a$ from $A$, set $T_s=T_a+2C$, and recover $D_s,R$. These operations use raw impedance entries, not a partially inverted boundary block.

**Theorem 82.1 (Complete boundary fibre and hidden self separation).** The complete boundary curves determine the unordered branch triples $\{(a_j,\eta_j,\gamma_j):j=1,2\}$ whenever $(\eta_1,\gamma_1)\ne(\eta_2,\gamma_2)$. Only exchange of the two hidden branch labels remains. At a common pair $(\eta,\gamma)$ the entire fibre is exactly
$$
0<a_1<A,\qquad a_2=A-a_1,\qquad
\eta_1=\eta_2=\eta,\quad\gamma_1=\gamma_2=\gamma.
\tag{82.4}
$$
Every off-diagonal entry of the entire six-vertex impedance, and every self entry outside $\{h_1,h_2\}$, is constant on this interval. One self reading at $h_1$ at any prescribed positive shift recovers its labelled split with a locally Lipschitz inverse.

*Proof.* Formula (82.3) recovers $A,R$. The meromorphic function $F=z\coth(bz)$ is transcendental over $\mathbb R(z)$. For a putative nonzero polynomial relation, the identity theorem extends it from a positive interval. At each of the infinitely many poles $z=n\pi i/b$, $n\ne0$, away from the finitely many coefficient poles, division by the highest power of $F$ forces its highest nonzero rational coefficient to vanish. A rational function has finitely many zeros, a contradiction. Clearing denominators therefore lifts equality of two $R$ curves to equality of rational functions in an independent variable $X$ over $\mathbb R(z)$:
$$
\sum_{j=1}^2\frac{a_j}{2X+\eta_jz^2+\gamma_j}
=\sum_{j=1}^2\frac{a'_j}{2X+\eta'_jz^2+\gamma'_j}.
$$
Distinct pairs have distinct poles, whose residues are $a_j/2$. Positivity excludes cancellation; coincident poles retain exactly their sum. This proves the complete alternatives and their converses.

For (82.4), write $d=\eta x+\gamma+2F$ and order the other vertices as $R_0=(p_L,p_R,v_L,v_R)$. Let $e=(0,0,1,1)^T$. The rest block is $C_0(A)$, the hidden diagonals are $a_jd$, and their coupling columns are $-a_jGe$. With $S=C_0(A)-AG^2ee^T/d>0$, block inversion gives
$$
\begin{aligned}
Z_{R_0R_0}&=S^{-1},& Z_{h_jR_0}&=(G/d)e^TS^{-1},\\
Z_{h_1h_2}&=(G/d)^2e^TS^{-1}e,&
Z_{h_jh_j}&=1/(a_jd)+(G/d)^2e^TS^{-1}e.
\end{aligned}
\tag{82.5}
$$
These formulas prove every stated invariance. For two splits with the same base, at a fixed shift and $H=Z_{h_1h_1}$,
$$
|a_1-a'_1|=a_1a'_1d\,|H-H'|.
$$
On a compact positive split interval this gives the Lipschitz bound and deterministic minimax norm rate $\Theta(\varepsilon)$ under absolute self-reading error $\varepsilon$, by inversion and midpoint noise. $\square$

**Example 82.2 (Full boundary aliases of identical total heat capacity).** Take $b=1$, $\beta=1/3$, $\eta_j=\gamma_j=1$, and branch scales $(a_1,a_2)=(1,3)$ or $(2,2)$. The same fixed graph has strictly positive masses, grounds, conductivities and densities in both systems. The hidden mass pairs differ even after permutation. Including distributed cable heat, the total capacity is
$$
\mathcal E(p)=4+a_1\eta_1+a_2\eta_2+2bA+2\beta,
\tag{82.6}
$$
so both capacities are exactly $50/3$. Their full boundary DtN and impedance agree at every positive shift, as do all off-diagonal vertex impulse responses at every heat age. In fact the bounded current injection $J$ into atom coordinates is $I_i\mapsto I_i/m_i$ and its Hilbert adjoint reads temperature. For the closed-form generator $L_H$, the continuous kernel $J^*e^{-tL_H}J$ has Laplace transform $K(\sqrt{s})^{-1}$. Laplace uniqueness and continuity give the time assertion, including $t=0$; convolution gives equality for locally integrable causal currents. For the two displayed systems, squared Euclidean loss on the sorted hidden mass pair has exact minimax risk $\|(1,3)-(2,2)\|^2/4=1/2$ without hidden self access. The constant midpoint attains it; identical transcript laws give the lower bound, also under adaptive or randomized invariant observations.

**Theorem 82.3 (Sharp finite boundary modulus).** Fix any positive common-pair reference $p_0$ and any interval $I\subset(0,\infty)$ with nonempty interior. There exist five distinct shifts $z_1,\ldots,z_5\in I$, a positive neighborhood $N$ of $p_0$, and $K<\infty$ such that the six raw readings
$$
\mathcal B(p)=\bigl(Y(z_1),C(z_1),C(z_2),C(z_3),C(z_4),C(z_5)\bigr)
$$
satisfy, for every $p\in N$,
$$
\operatorname{dist}(p,\mathcal F_0)\le K\|\mathcal B(p)-\mathcal B(p_0)\|^{1/2},
\tag{82.7}
$$
where $\mathcal F_0$ is the reference fibre (82.4), locally restricted to a positive chart. This is a reference-centred distance estimate, with no recovery of its split. The exponent is sharp even using both entire boundary curves, when differences are measured by
$$
d_\infty(p,q)=\sup_{z>0}\bigl(\|\Lambda_B(p,z)-\Lambda_B(q,z)\|_{\rm op}
+\|Z_{BB}(p,z)-Z_{BB}(q,z)\|_{\rm op}\bigr).
$$
It stays sharp on the exact level $\mathcal E(p)=\mathcal E(p_0)$. Parameter distances may instead use the physical conductivity, mass and ground tuple, since the displayed coordinates are locally smoothly equivalent to that tuple on this class.

*Proof.* Deembedding (82.3), including the one-cross version at subsequent shifts, controls $|A-A_0|$ and the five values of $H=R/A$ by $K\delta$, where $\delta=\|\mathcal B(p)-\mathcal B(p_0)\|$. Put $t=a_1/A$ and
$$
\bar\eta=t\eta_1+(1-t)\eta_2,\quad\bar\gamma=t\gamma_1+(1-t)\gamma_2,
\quad\nu=(\eta_1-\eta_2,\gamma_1-\gamma_2),\quad
\mu=(\bar\eta-\eta,\bar\gamma-\gamma).
$$
With $\bar d=\bar\eta x+\bar\gamma+2F$ and $h=\nu_\eta x+\nu_\gamma$, the exact identity is
$$
H=\frac1{\bar d}+\frac{t(1-t)h^2}{\bar d\,d_1d_2},
\qquad d_1=\bar d+(1-t)h,\quad d_2=\bar d-th.
\tag{82.8}
$$
For $d_*=\eta x+\gamma+2F$, at finitely many fixed shifts it yields
$$
H-d_*^{-1}=-\frac{\mu_\eta x+\mu_\gamma}{d_*^2}
+\frac{t(1-t)(\nu_\eta x+\nu_\gamma)^2}{d_*^3}
+O(|\mu|^2+|\mu||\nu|^2+|\nu|^3).
$$
The five analytic functions $x/d_*^2,1/d_*^2,x^2/d_*^3,x/d_*^3,1/d_*^3$ are independent on every open positive interval. Multiplying a relation by $d_*^3$ gives $(\alpha x+\beta)(\eta x+\gamma+2F)+q_2(x)=0$. A nonzero $\alpha x+\beta$ would make $F$ rational; otherwise all polynomial coefficients vanish. Their evaluation vectors therefore span $\mathbb R^5$ on the interior of $I$, giving five distinct points with invertible evaluation matrix.

Invert that matrix in the expansion. On a small positive chart $t(1-t)$ has a positive lower bound; the two diagonal square coefficients control $|\nu|^2$. The remainder is at most $K\rho(|\mu|+|\nu|^2)$ on a chart of radius $\rho$. Shrinking it absorbs the remainder and gives
$$
|\mu|+|\nu|^2\le K\delta.
$$
The point of $\mathcal F_0$ with the same $t$ is within $K(|A-A_0|+|\mu|+|\nu|)$, proving (82.7) for all nuisance variations as well.

For sharpness fix $A=A_0,t=t_0$, set $\gamma_j=\gamma$, and take
$$
\eta_1=\eta+(1-t)q,\qquad\eta_2=\eta-tq,\qquad 0\le q\le q_0.
\tag{82.9}
$$
For sufficiently small $q_0>0$ all parameters remain positive and (82.6) is exactly constant. Distance to $\mathcal F_0$ is comparable to $q$, whereas
$$
R(q,z)-R(0,z)=\frac{At(1-t)q^2z^4}{d_*d_1d_2}.
$$
Uniformly in $z>0$, $d_j,d_*\ge c_0(1+z^2)$ and $G\le1/b$, so $|\Delta r|\le Kq^2$. In (82.1), $c\le1/\beta$ and both loaded junction matrices are at least $PI$. Their resolvent identity gives $\|\Delta\Lambda_B\|\le Kq^2$ uniformly. Since $\Lambda_B\ge PI$, a second resolvent identity gives the same bound for $\Delta Z_{BB}$. Thus $d_\infty(p(q),p_0)\le Kq^2$, ruling out any exponent larger than $1/2$.

On this one-sided slice a single fixed positive $C(z_*)$ gives deterministic minimax norm rate $\Theta(\sqrt\varepsilon)$ for absolute raw error $\varepsilon$. Indeed $R'(q,z_*)\ge c_1q$ for small $q\ge0$, and $\partial C/\partial r=c^2/(VD_s-c^2)^2>0$. Hence $|C(q)-C(q')|\ge c_2|q-q'|^2$; clipping and inversion give the upper bound. Comparing $q=0$ with $q=k\sqrt\varepsilon$ and using the midpoint of the full curves gives the lower bound even for finite adaptive or randomized scalar acquisition under uniform additive error. This rate concerns the specified injective slice.

A hidden cross reading behaves differently. Set $\Delta=VD_s-c^2$ and $W=c/\Delta>0$. Block inversion gives $X=Z_{h_1p_L}=GW/d_1$. Along (82.9), $R'(0)=W'(0)=0$ and
$$
X'(0)=-GW(0)(1-t)z_*^2/d_*^2<0.
$$
It therefore gives Lipschitz recovery on a sufficiently small slice. It still cannot recover the common-pair scale split, by (82.5). $\square$

**Theorem 82.4 (Globally identifying six-reading analytic inverse).** For any two fixed distinct positive shifts $z_1,z_2$, the six raw scalars
$$
Y_1=Z_{p_Lp_L}(z_1),\quad C_i=Z_{p_Rp_L}(z_i)\ (i=1,2),\quad
X_i=Z_{h_1p_L}(z_i)\ (i=1,2),\quad H_1=Z_{h_1h_1}(z_1)
\tag{82.10}
$$
determine all six labelled positive parameters globally. Their inverse is analytic near every physical datum, including coincident branch profiles. It is locally Lipschitz, with deterministic minimax norm rate $\Theta(\varepsilon)$ on a sufficiently small compact neighborhood with nonempty interior, for error at most $\varepsilon$ in each reading. Six is minimal among fixed smooth scalar observation maps admitting local Lipschitz recovery on the open six-parameter class; this is a total scalar count, not a count of additional sensors or an adaptive lower bound.

*Proof.* Use $Y_1,C_1$ to recover $A,R_1$, then $A,C_2$ to recover $R_2$, by (82.3). All modal quantities are now known at both shifts. Define
$$
\Delta_i=V_iD_{si}-c_i^2>0,\qquad W_i=c_i/\Delta_i,\qquad Q_i=2V_i/\Delta_i.
$$
The sum of junction temperatures from unit tip current is $W_i$: it equals $(c_i/D_{si})T_{si}$. Also $Q_i=e^TZ_{R_0R_0}e$, since eliminating the tips gives junction symmetric eigenvalue $D_{si}-c_i^2/V_i$. For arbitrary branch profiles, block inversion gives
$$
X_i=\frac{G_iW_i}{d_{1i}},\qquad
H_1=\frac1{a_1d_{11}}+\left(\frac{G_1}{d_{11}}\right)^2Q_1.
$$
Consequently recover successively
$$
\begin{gathered}
d_{1i}=G_iW_i/X_i,\qquad
a_1=\{d_{11}[H_1-(G_1/d_{11})^2Q_1]\}^{-1},\qquad a_2=A-a_1,\\
d_{2i}=\frac{a_2}{R_i-a_1/d_{1i}},\qquad
\eta_jz_i^2+\gamma_j=d_{ji}-2F_i\quad(i=1,2).
\end{gathered}
\tag{82.11}
$$
The brackets equal $1/(a_1d_{11})>0$, and $R_i-a_1/d_{1i}=a_2/d_{2i}>0$. Every other division is positive at physical data; the last two-by-two determinant is $z_1^2-z_2^2\ne0$. These formulas recover $\eta_j,\gamma_j$, hence $m_{h_j}=a_j\eta_j$ and $g_{h_j}=a_j\gamma_j$. The measured vertex $h_1$ fixes the branch numbering, with no root-order convention.

The formulas extend analytically to an open neighborhood of each physical datum with denominators bounded away from zero. They define a local left inverse and hence give local Lipschitz bounds. On a sufficiently small compact parameter neighborhood, minimum-distance fitting gives the $O(\varepsilon)$ noise bound. Varying $a_1$ alone changes physical parameters linearly and the six fixed analytic readings by at most that order; midpoint noise at separation proportional to $\varepsilon$ gives the matching lower bound. Finally, if a smooth map into $\mathbb R^m$ has a local Lipschitz inverse, applying its inverse inequality to $p_0+th$ and letting $t\to0$ forces an injective derivative. Thus $m\ge6$, and (82.10) attains the count. $\square$

The scope is this fixed six-edge positive class with absolutely calibrated total-current readings. The boundary estimate is distance to one exact fibre; full labelled pairwise recovery uses the hidden cross and self experiments. No time-domain noise rate, arbitrary hidden-graph classification, or formal kernel certification is inferred from the formulas or from numerical replay.

## 追加锚（本行以下为增补区）
