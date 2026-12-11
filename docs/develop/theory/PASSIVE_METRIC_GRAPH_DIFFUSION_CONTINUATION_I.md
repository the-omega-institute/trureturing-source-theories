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

## 83. Arbitrarily many hidden parallel heat paths

Fix $m\ge2$, positive known lengths $b,\beta$, and named vertices

\[
B=\{p_L,p_R\},\qquad V=\{v_L,v_R\},\qquad H=\{h_1,\ldots,h_m\}.
\]

The leads $p_Lv_L,p_Rv_R$ have length $\beta$ and conductivity and
density one. The two length-$b$ edges of each path $v_Lh_jv_R$ both
have conductivity and density $a_j>0$. The four outside atoms have
known mass and ground one; the hidden atom has mass $a_j\eta_j$ and
ground $a_j\gamma_j$, where all $3m$ parameters are independent and
positive. The raw scalar $Z_{ij}(z)$ is temperature at named vertex
$i$ per unit total current at named vertex $j$, at Laplace shift
$z^2>0$, with zero initial state and zero unused currents. Ports in
this section are these named vertices.

Put

\[
F=z\coth(bz),\quad G=z\operatorname{csch}(bz),\quad
\ell=z\coth(\beta z),\quad c=z\operatorname{csch}(\beta z),\quad
P=1+z^2,\quad V_0=P+\ell,
\]
\[
A=\sum_j a_j,\qquad d_j=2F+\eta_jz^2+\gamma_j,\qquad
R=\sum_j\frac{a_j}{d_j}.
\]

**Theorem 83.1 (Full boundary fibre and supplementary self information).**
The entire boundary DtN, equivalently boundary impedance, determines
exactly the distinct pairs $(\eta_g,\gamma_g)$ and their positive
totals $A_g=\sum_{j\in g}a_j$. Globally the fibre consists of all
assignments of the named branches onto those profiles with those totals.
Near a reference with $G_0$ distinct profiles it is the local part of a
product of positive fixed-total simplices of dimension $m-G_0$.
Every off-diagonal named-vertex impedance and every self impedance
outside $H$ is constant on this local fibre. Exactly $m_g-1$ distinct
hidden self labels per group recover its weights; each chosen label
needs only one sample at any positive shift. Fewer labels cannot suffice
even with deterministic adaptive access and complete curves at the
queried labels. Under an independent smooth interior prior on the
simplices, any measurable privately randomized rule has probability zero
of exact recovery on the event that some group has two unread labels.
The entire fibre preserves the actual total heat capacity

\[
4+2\beta+2b\sum_g A_g+\sum_g A_g\eta_g.
\]

*Proof.* Exact cable elimination gives, with $J$ the two-by-two
all-ones matrix,

\[
K_v=(P+AF+\ell)I-G^2RJ,\qquad
\Lambda_B=V_0I-c^2K_v^{-1}.
\tag{83.1}
\]

For boundary self and cross $Y,C$, write $T_a=Y-C,T_s=Y+C$. Then

\[
D_\alpha=\frac{c^2}{V_0-1/T_\alpha},\quad
A=\frac{D_a-P-\ell}{F},\quad
R=\frac{D_a-D_s}{2G^2}.
\tag{83.2}
\]

The infinitely many poles of $F$ prove its transcendence over
$\mathbb R(z)$. Partial fractions in $X=2F$, treated as an
indeterminate over that field, recover exactly the distinct linear
poles $X+\eta_gz^2+\gamma_g$ and positive residues $A_g$.
Conversely these determine (83.1). If $Z_R$ is the inverse after
eliminating the hidden atoms and $e$ sums the two junction coordinates,
block inversion gives

\[
Z_{h_j,R}=\frac G{d_j}e^TZ_R,\quad
Z_{h_i,h_j}=\frac{G^2}{d_id_j}e^TZ_Re\ (i\ne j),\quad
Z_{h_j,h_j}=\frac1{a_jd_j}+\left(\frac G{d_j}\right)^2e^TZ_Re.
\tag{83.3}
\]

Only the indicated hidden self term depends on an individual weight on
the fibre. Two unread weights in a group can exchange a small positive
amount without changing a transcript. For the randomized claim fix the
seed and an ordered list of self labels. All replies and the replayed
estimate depend only on its read coordinates. If two coordinates in a
group remain unread, Fubini on the remaining simplex section makes exact
agreement null. There are finitely many such lists at finite budget;
integrate over the independent seed. The capacity formula follows from
the cable integrals and atomic masses. □

**Theorem 83.2 (Exactly $3m$ raw scalars, including measurable adaptation).**
Any two distinct positive shifts $z_1,z_2$ give a global labelled
analytic inverse from the $3m$ scalars

\[
Y(z_1),\ C(z_1),\ C(z_2),\qquad
Z_{h_jp_L}(z_1),\ Z_{h_jp_L}(z_2),\ Z_{h_jh_j}(z_1)\quad(j<m).
\tag{83.4}
\]

The inverse is locally Lipschitz at every positive point, including all
collisions. No deterministic adaptive rule with fewer scalars identifies
every point of any open positive neighborhood, even without regularity
of its query-selection rule. More strongly, for every Borel adaptive
rule and estimator with fewer than $3m$ reads and a standard Borel
private seed, any absolutely continuous parameter prior independent of
that seed gives zero
probability of exact recovery. Thus $3m$ is sharp also for measurable
randomized exact recovery on the full open class.

*Proof.* The three boundary reads give $A,R_1,R_2$: with $A$ known,
one new cross gives $T_s=T_a+2C$. Set

\[
W_i=\frac{c_i}{V_{0,i}D_{s,i}-c_i^2},\qquad
Q_i=\frac{2V_{0,i}}{V_{0,i}D_{s,i}-c_i^2}.
\]

For $j<m$, (83.3) gives

\[
d_{j,i}=\frac{G_iW_i}{Z_{h_jp_L}(z_i)},\qquad
a_j=\left\{d_{j,1}\left[Z_{h_jh_j}(z_1)
-\left(\frac{G_1}{d_{j,1}}\right)^2Q_1\right]\right\}^{-1}.
\]

Recover $a_m=A-\sum_{j<m}a_j$ and

\[
d_{m,i}=\frac{a_m}{R_i-\sum_{j<m}a_j/d_{j,i}},
\]

then solve $\eta_jz_i^2+\gamma_j=d_{j,i}-2F_i$. Every denominator is
positive at physical data and the final determinant is $z_1^2-z_2^2\ne0$.

For the deterministic lower bound, restrict successively to connected
analytic charts having one common transcript. The next query is fixed
there. Its scalar is either constant or admits a local regular level
chart, reducing dimension by at most one. Fewer than $3m$ levels leave
distinct positive parameters with the same transcript.

For randomness one needs more than the existence of these aliases.
Fix the seed. Initially the parameter law has a coordinate density.
Inductively condition on the history and an auxiliary countable chart
label. On each connected analytic chart the next fixed scalar is either
constant, retaining its coordinate density and dimension, or nonconstant.
In the latter case its critical set is analytic and null; scalar coarea
disintegrates the density into densities on regular analytic levels,
of dimension one less. This construction is measurable for arbitrary
Borel-selected shifts: treat the frozen shifts and answer values as
independent parameters in a countable implicit-function chart cover,
with a Borel partition of overlaps. In a pivot coordinate the fibre
integration weight is $1/|\partial_i f|$, jointly Borel in those
parameters. Constancy on a connected chart is the countable condition
that all first derivatives vanish at its rational coordinate points.
Retain constant components rather than dividing by their zero
Jacobians. These observations give the induction also when posterior
components have different dimensions or atomic next-answer laws.
After $n<3m$ reads every posterior component has positive dimension
and a coordinate density. It assigns zero mass to the single estimate
fixed by the history. Pad stopping rules with ignored reads, then
integrate over the independent seed. □

**Theorem 83.3 (Sharp partial-collision modulus and physical noise).**
At a positive reference with $G_0$ distinct profiles, $6G_0$ distinct
shifts in any prescribed nonempty open positive band, one boundary self
at the first shift, and crosses at all these shifts give

\[
\operatorname{dist}(\theta,\mathcal F_*)\le C\delta^{1/2}
\]

for nearby parameters, where $\delta$ is maximum raw discrepancy from
the reference. If every group is a singleton the exponent is one.
If a group is collided, the square-root exponent is sharp even with
both entire boundary operators at all positive shifts and exact total
capacity. On a positive one-sided injective contrast slice the minimax
norm error under absolute raw error $\epsilon$ is
$\Theta(\sqrt\epsilon)$. For full labelled recovery using (83.4), on a
small compact positive neighborhood it is $\Theta(\epsilon)$; the
lower bound holds for every randomized adaptive finite-budget vertex
strategy with arbitrary positive shifts.

*Proof.* For group $g$, write $a_j=A_gt_j$,
$(\eta_j,\gamma_j)=(\eta_g^*,\gamma_g^*)+\nu_g+h_j$, and
$\sum t_jh_j=0$. With $D_g=2F+\eta_g^*z^2+\gamma_g^*$, reciprocal
expansion gives

\[
R-R_*=\sum_g\left[
\frac{A_g-A_g^*}{D_g}-\frac{A_g\nu_g(z)}{D_g^2}
+\frac{A_g\sum_jt_jh_j(z)^2}{D_g^3}\right]+E,
\]

where at the chosen shifts
$|E|\le C\sum_g(|\nu_g|^2+|\nu_g|\sum_j|h_j|^2+\sum_j|h_j|^3)$.
The six functions per group

\[
D_g^{-1},\ z^2D_g^{-2},\ D_g^{-2},\quad
z^4D_g^{-3},\ z^2D_g^{-3},\ D_g^{-3}
\]

are independent: in the indeterminate $2F$, successive principal
parts at each distinct pole force their coefficients to vanish. Choose
an invertible evaluation matrix in the prescribed band. Its inverse,
the positive diagonal sums of contrast squares, and absorption of $E$
give

\[
\sum_g\left(|A_g-A_g^*|+|\nu_g|+\sum_j|h_j|^2\right)\le C\delta.
\]

Restore $A_g^*$ while retaining $t_j$, and set all profiles to their
reference values, to obtain the asserted distance bound.

For sharpness vary only two collided η's by $s\xi_j$, with
$\sum a_j\xi_j=0$. Capacity is fixed and distance to the fibre is
comparable to $|s|$. The exact identity is

\[
R(s,z)-R(0,z)=\sum_{j=1,2}
\frac{a_js^2\xi_j^2z^4}{D_g^2(D_g+s\xi_jz^2)}.
\tag{83.5}
\]

All these denominators are bounded below by $c_0(1+z^2)$. Since
$G\le1/b$, $c\le1/\beta$, $K_v\succeq(P+\ell)I$, and
$\Lambda_B\succeq PI$, two applications of the resolvent identity in
(83.1) bound both entire boundary changes uniformly by $Cs^2$.
At any fixed shift $R''(0)>0$ and
$\partial C/\partial R=G^2c^2/(V_0D_s-c^2)^2>0$.
On $s\ge0$ small, one cross therefore has a square-root inverse,
giving the slice upper rate. Its all-shift midpoint oracle at
$s=0,k\sqrt\epsilon$ gives the matching lower rate for any adaptive
or randomized boundary acquisition. For singleton groups, a short
profile variation has parameter distance of order $|s|$ and finite
raw discrepancy $O(|s|)$, so no exponent greater than one is possible.

Finally the literal nodal mass and ground matrices are uniformly
positive on a compact positive chart. The positive cable blocks give
$K_\theta(z)\succeq c(1+z^2)I$. The bounds
$z\coth(Lz)\le z+1/L$ and $z\operatorname{csch}(Lz)\le1/L$
give — by the resolvent identity —

\[
\sup_{z>0}\|Z_\theta(z)-Z_{\theta'}(z)\|
\le C\|\theta-\theta'\|.
\]

Two parameters separated by $k\epsilon$ thus have one common midpoint
oracle at every named pair and shift. The norm-loss triangle inequality
gives the lower rate, and (83.4) gives the upper rate. □

These are reference-fibre moduli and specified-slice minimax rates;
boundary-only labelled estimation on an aliased neighborhood has a
nonvanishing ambiguity. Cross-invisibility does not extend to arbitrary
points inside a cable, where its Dirichlet Green term scales as $1/a_j$.
Nor do these conclusions assert a support-uniform result for unknown
hidden graphs, unequal unknown lengths, or independent per-edge materials.
The exact $3m$ lower count concerns the full open class without free
capacity information. The proof extends the star and two-centre grouping,
finite-evaluation, and regular-level methods of §§79–80; the randomized
step uses the conditional coarea method of §8 with the constant-component
case included. Sources: the retained Codex proofs
`next-frontiers-dec10/heat/proof.txt`,
`next-frontiers-dec10/heat-many-branches/proof.txt`, and the independent
review `next-frontiers-dec10/heat-many-branches-review/audit.txt`.

## 追加锚（本行以下为增补区）

## 84. Unknown parallel lengths and canonical passive loads

This append extends §§82–83 at source pin `994c65af48c97001e1ddb5de5370c11f97109328`. It keeps their two known length-$\beta$ leads, unit outside masses and grounds, and total-current convention. Branch $j$ has two cables of the same unknown half-length $b_j>0$ and conductivity and density $a_j>0$. In addition to metric cables, this section permits ideal lumped conductance edges and finite lumped loads at the hidden hubs. After eliminating the load vertices with zero applied currents, the normalized hub load is

$$
 L_j(x)=\eta_jx+\gamma_j+\sum_{i=1}^{k_j}\frac{c_{ji}x}{x+\lambda_{ji}},
 \qquad x=z^2,\quad \eta_j\ge0,\quad \gamma_j,c_{ji}>0,
 \quad 0<\lambda_{j1}<\cdots<\lambda_{jk_j}.
 \tag{84.1}
$$

The empty sum is allowed; a hub with $\eta_j=0$ obeys its Robin balance. A canonical load omits invisible modes, merges equal poles, and orders the remaining poles. Exact identification below allows arbitrary finite orders and zero hub mass. Derivative and collision assertions explicitly use fixed-order open charts with $\eta_j>0$.

### 84.1. Physical realization and one symmetric scalar

One realization of a summand has conductance $a c$, leaf mass $a c/\lambda$, and zero leaf ground; the hub has mass $a\eta$ and ground $a\gamma$. An explicit realization with strictly positive grounds uses a sufficiently small $\kappa>0$ and, for every leaf,

$$
 K_i=a(1+\kappa)c_i,\qquad
 M_i=\frac{a(1+\kappa)^2c_i}{\lambda_i},\qquad
 G_i=a\kappa(1+\kappa)c_i,\qquad
 G_h=a\left(\gamma-\kappa\sum_i c_i\right)>0.
 \tag{84.2}
$$

Indeed the leaf Schur term is $K_i-K_i^2/(M_i x+G_i+K_i)=a[\kappa c_i+c_i x/(x+\lambda_i)]$. These edges carry no distributed heat capacity. Replacing them by positive-density metric cables does not preserve this rational formula. More generally, a finite load with positive internal mass matrix $M$ and grounded stiffness $K>0$ has Schur load $\eta x+d-v^T(K+xM)^{-1}v$. Diagonalizing $M^{-1/2}KM^{-1/2}$ gives $\eta x+d-\sum R_i/(x+\lambda_i)$ with $R_i\ge0$. When its static effective ground is positive, this is (84.1), with $c_i=R_i/\lambda_i$ after omitting zero residues. This is a response representation, with no inference about an arbitrary hidden network's topology.

The cable solution with endpoint temperatures $U,W$ is

$$
 u(t)=\frac{U\sinh(z(b-t))+W\sinh(zt)}{\sinh(zb)}.
$$

Its entering endpoint currents $(-a u'(0),a u'(b))$ give the conormal block $az\left(\begin{smallmatrix}\coth(bz)&-\operatorname{csch}(bz)\\-\operatorname{csch}(bz)&\coth(bz)\end{smallmatrix}\right)$. Put $F=z\coth(bz)$, $G=z\operatorname{csch}(bz)$, and $q=e^{-2bz}$. Eliminating one hub and its load gives $aFI-aG^2J/(L+2F)$ at the junctions. Its symmetric eigenvalue is $a\psi_{b,L}$, where

$$
 \psi_{b,L}=F-\frac{2G^2}{L+2F}
 =z\frac{(L+2z)+(L-2z)q}{(L+2z)-(L-2z)q},\qquad L=L(z^2).
 \tag{84.3}
$$

Its antisymmetric eigenvalue is $aF$. Zeros of $L-2z$ are removable in the physical formula. Since $F^2-G^2=z^2$ and $L>0$, the branch Schur matrix is positive.

Write $P=1+z^2$, $E=z\coth(\beta z)$, $C=z\operatorname{csch}(\beta z)$, $V=P+E$, and $S=\sum_j a_j\psi_{b_j,L_j}$. Inject unit current simultaneously at both boundary tips and read the left tip temperature. This one scalar is

$$
 T_s=\left[V-\frac{C^2}{V+S}\right]^{-1},\qquad
 S=\frac{C^2}{V-T_s^{-1}}-V,\qquad
 \frac{\partial T_s}{\partial S}=-\frac{C^2T_s^2}{(V+S)^2}<0.
 \tag{84.4}
$$

All physical inverse denominators are positive. Each finite set of readings is locally analytically equivalent to the corresponding $S$ values. The scalar counts below use this simultaneous-current experiment: if only individual impedance entries may be recorded, $T_s=Z_{p_Lp_L}+Z_{p_Rp_L}$ uses two entries.

**Theorem 84.1 (Exact canonical fibre, including massless hubs).** The symmetric curve on any nonempty open positive band determines exactly the distinct pairs $(b,L)$ in any finite model (84.1), and the positive total $A_{b,L}=\sum_{j:(b_j,L_j)=(b,L)}a_j$ of each pair. No rational independence of the lengths is required. Near a labelled fixed-order reference with $g$ distinct pairs, its fibre is the local product of positive fixed-total weight simplices, of dimension $m-g$. Globally branch assignments and permutations remain.

*Proof.* Set $K=\mathbb R(z)$ and $r_L=(L(z^2)+2z)/(L(z^2)-2z)$. It is nonzero and $r_L(0)=1$ because $\gamma>0$, whether or not $\eta=0$. Choose a rational basis of the span of the finitely many lengths in the two compared models and clear coordinate denominators. Thus $b=n_b\cdot\beta$ for integer vectors $n_b$ and rationally independent real numbers $\beta_i$. The functions $X_i=e^{-2\beta_i z}$ are algebraically independent over $K$: a cleared Laurent relation is a finite sum of distinct real exponentials with rational coefficients; extraction of its largest exponential and leading rational power as $z\to+\infty$ rules it out. Curve equality therefore becomes a rational identity in $K(X_1,\ldots,X_r)$, with

$$
 \psi_{b,L}=z+\frac{2zq}{r_L-q},\qquad q=X^{n_b}.
$$

Only after obtaining this rational identity, extend its coefficient field to $\mathbb C((z))$. We do not assert exponential independence over that larger field. Write $n_b=Nn_0$ on each primitive rational line, oriented so that its represented lengths have $N>0$. A unimodular Laurent-coordinate change makes $Y=X^{n_0}$ a coordinate. Among the currently represented exponents on this line take a largest $N$ and a load $L$ there. The denominator $Y^N-r_L$ has the simple formal root

$$
 \alpha=\zeta_N r_L^{1/N},\qquad r_L^{1/N}=1+O(z),
$$

where $\zeta_N$ is a primitive $N$th root of unity, including $\zeta_1=1$. A denominator on a different rational line cannot share $Y=\alpha$, because its transverse monomial remains nonconstant after this substitution. If $Y^M-r_H$ on the same line shares it, then $\alpha^M=r_H$. Constant terms give $\zeta_N^M=1$, hence $N\mid M$. Maximality gives $M=N$ and then $r_H=r_L$, so $H=L$ by $L=2z(r_L+1)/(r_L-1)$. This divisor is exclusive to this one pair. Its pole numerator $2zr_L$ is nonzero in the coefficient field.

Subtract the two grouped $S$ curves. The simple pole at that exclusive divisor forces the corresponding total-weight difference to be zero. Remove the group and repeat over the remaining finite set. This proves linear independence of the distinct $\psi_{b,L}$ and the exact fibre assertion. The canonical representation of $L$ is unique: $\eta$ is the slope at infinity, $\gamma=L(0)$, and $c_i=-\operatorname{Res}_{x=-\lambda_i}L/\lambda_i$. Positivity prevents cancelled visible poles. Local separated assignments give the claimed simplices. $\square$

The choice of a primitive root is necessary. For example, put

$$
 \begin{aligned}
 L_1&=x+2+\frac{x}{x+2}=\frac{(x+1)(x+4)}{x+2},\\
 L_2&=\frac x2+1+\frac{2x}{3(x+1)}+\frac{x}{2(x+2)}+\frac{4x}{3(x+4)}
     =\frac{L_1}{2}+\frac{2x}{L_1}.
 \end{aligned}
 \tag{84.5}
$$

Both have positive decorations and $r_{L_2}=r_{L_1}^2$. With lengths $b,2b$, the denominators $Y-r_{L_1}$ and $Y^2-r_{L_2}$ share $Y=r_{L_1}$. The longer branch's divisor $Y=-r_{L_1}$ has constant term $-1$ and is exclusive. Pairwise disjointness of all divisors would be false.

Canonical recovery does not recover actual capacity across unspecified load realizations. The same $L=x+2+x/(x+2)$, with hub mass one, has positive normalized tuples (hub ground, leaf conductance, leaf mass, leaf ground)

$$
 (3/2,3/2,9/8,3/4),\qquad (1,2,2,2).
$$

Their total lumped capacities are $17/8$ and $3$. If the zero-leaf-ground realization is fixed, capacity instead is

$$
 \mathcal E=4+2\beta+\sum_j a_j\left(2b_j+\eta_j+\sum_i c_{ji}/\lambda_{ji}\right).
 \tag{84.6}
$$

It is constant on the weight-split fibres, as it is for any one fixed normalized realization per type, scaled by $a_j$. No invariance of observations at added satellite ports is claimed.

**Theorem 84.2 (Optimal local scalar count on a positive chart).** Fix every $k_j$ and a labelled reference with distinct pairs $(b_j,L_j)$, positive $\eta_j,\gamma_j,c_{ji}$, and distinct ordered poles. Then $D=\sum_j(4+2k_j)$ distinct symmetric shifts can be chosen in any open positive band to give a local analytic inverse for all canonical coordinates. On a sufficiently small compact full neighbourhood its deterministic norm error under absolute sample error $\epsilon$ is $\Theta(\epsilon)$. Fewer than $D$ smooth scalars cannot have a local Lipschitz inverse. No deterministic adaptive strategy with fewer than $D$ analytic physical scalar queries identifies every parameter in any open such chart, even with irregular query selection.

*Proof.* At the reference use its length lattice only; a length variation has the literal derivative $dq=-2zq\,db$ without being constrained to that lattice. With

$$
 dL=d\eta\,z^2+d\gamma+\sum_i\left(\frac{dc_i\,z^2}{z^2+\lambda_i}
       -\frac{c_i z^2\,d\lambda_i}{(z^2+\lambda_i)^2}\right),\qquad
 dr=-\frac{4z\,dL}{(L-2z)^2},
$$

the top double pole of $d\psi=2z(r\,dq-q\,dr)/(r-q)^2$ vanishes exactly when

$$
 dr+2zr\,db=0,\qquad 2dL=db(L^2-4z^2).
 \tag{84.7}
$$

Since $dL=O(z^2)$ and $L^2$ has leading term $\eta^2z^4$, this forces $db=0,dL=0$. At $x=-\lambda_i$, the double principal part of $dL$ is $c_i\lambda_i\,d\lambda_i$ and then the simple part is $-\lambda_i\,dc_i$. All load-coordinate differentials vanish. At a maximal exclusive divisor from Theorem 84.1, a vanishing response derivative thus kills every profile direction, and the remaining simple pole kills $da$. Peeling proves injectivity of the $D$-dimensional derivative.

These derivative functions are analytic on any positive band. Their evaluation vectors span $\mathbb R^D$ there, since a linear relation annihilating all evaluations would vanish on the band. Choose $D$ independent, distinct evaluations and apply (84.4) and the inverse function theorem. Local fitting gives the Lipschitz noise upper bound. A short parameter segment and midpoint errors at these fixed readings give the matching linear lower bound. The derivative of a smooth observation map admitting a Lipschitz inverse must be injective, proving the fixed smooth lower count.

For the deterministic adaptive claim, start with a connected analytic chart in the open parameter set. On a common-transcript chart the next query is fixed. Its restriction is either constant, or has a regular local level chart of dimension one less. Retain that chart and freeze its answer. After fewer than $D$ queries a positive-dimensional common-transcript chart remains. All named-vertex impedance queries, and the symmetric queries above, are analytic on a fixed positive realization chart by conormal reduction and positive inversion. Early stopping can be padded. This proves the deterministic assertion without a randomized dimension claim. $\square$

Allowing $\eta$ to open from zero does not meet this derivative hypothesis. Section 85 treats that boundary separately; Theorem 84.1 itself has no positive-mass requirement.

**Theorem 84.3 (Sharp collided fixed-fibre modulus).** On a fixed-order positive chart as above, allow reference groups of identical pairs. Write $p_g=3+2k_g$ for each group's profile dimension, including length, and $\mathcal F_*$ for the reference fibre. At most $\sum_g(p_g+1)(p_g+2)/2$ distinct symmetric shifts in any open positive band give

$$
 \operatorname{dist}(\theta,\mathcal F_*)\le C\delta^{1/2}
 \tag{84.8}
$$

near the reference, where $\delta$ is maximum raw discrepancy. Singleton groups give exponent one. If a group is collided, the exponent $1/2$ is sharp even for both complete boundary operators uniformly over all positive shifts, at exactly fixed total physical capacity in a fixed realization. On a specified one-sided contrast slice the minimax norm error is $\Theta(\sqrt\epsilon)$. The displayed sample count is an upper bound, not an optimal collision count.

*Proof.* Write profile $t_j=t_g^*+\mu_g+h_j$, with $A_g=\sum_{j\in g}a_j$, $\sum a_jh_j=0$, and $C_g=\sum a_jh_jh_j^T\succeq0$. At finitely many shifts, Taylor expansion gives

$$
 S-S_* =\sum_g\left[u_g\psi_g+v_g\cdot\nabla\psi_g+\tfrac12\nabla^2\psi_g:C_g\right]+E,
 \quad u_g=A_g-A_g^*,\quad v_g=A_g\mu_g,
 \tag{84.9}
$$

where $|E|\le C\sum_g(|\mu_g|^2+|\mu_g|\operatorname{tr}C_g+\sum_{j\in g}a_j|h_j|^3)$. We prove the displayed linear curve has zero kernel for unrestricted $u_g,v_g$ and positive semidefinite $C_g$. At a maximal exclusive divisor, the third-pole coefficient of the second directional derivative is $4zr B[w]^2$, up to a common nonzero divisor-coordinate factor, with $B[w]=dr[w]+2zr\,db[w]$. Factor $C_g=\sum_n w_nw_n^T$. The highest pole forces $\sum_n B[w_n]^2=0$ in $\mathbb R(z)$. Although the chosen divisor can be complex, substitution $q=r$ leaves this real rational sum of squares. Evaluating at real $z$ outside its finitely many poles kills each summand. Equation (84.7) then kills every $w_n$, hence $C_g$. The double pole kills $v_g$, and the simple pole kills $u_g$. Peel all groups.

The coefficient functions in (84.9) span a space of dimension at most the asserted count; choose that many or fewer evaluations injective on their span. On the compact cone slice $\sum_g(|u_g|+|v_g|+\operatorname{tr}C_g)=1$, the evaluated linear curve has positive minimum norm by its zero-kernel property. On a chart of profile radius $\rho$, the remainder is bounded by $C\rho\sum_g(|\mu_g|+\operatorname{tr}C_g)$. Use (84.4), shrink $\rho$, and absorb it to obtain

$$
 \sum_g\left(|A_g-A_g^*|+|\mu_g|+\operatorname{tr}C_g\right)\le C\delta.
$$

Reset each profile to $t_g^*$ and rescale weights by $A_g^*/A_g$. The distance moved is bounded by $C\sum_g(|A_g-A_g^*|+|\mu_g|+\sqrt{\operatorname{tr}C_g})$, proving (84.8). Singleton covariances vanish. Subtracting two positive semidefinite covariances would destroy this cone argument: the assertion is distance to the fixed fibre.

For sharpness change only two collided hub coordinates to $\eta_j(s)=\eta^*+s\xi_j$, where $\sum a_j\xi_j=0$ and some $\xi_j\ne0$. Keep satellite data fixed. Actual capacity stays exactly fixed, and distance to $\mathcal F_*$ is comparable to $|s|$. With their common $F,G$ and $D=L^*(z^2)+2F$,

$$
 \sum_j\frac{a_j}{D+s\xi_jz^2}-\sum_j\frac{a_j}{D}
 =s^2\sum_j\frac{a_j\xi_j^2z^4}{D^2(D+s\xi_jz^2)}.
 \tag{84.10}
$$

Every denominator is bounded below by a constant times $1+z^2$, uniformly for small $s$, and $G\le1/b$. Thus the symmetric junction eigenvalue changes by $O(s^2)$ uniformly in $z>0$, and its antisymmetric eigenvalue is unchanged. The lead Schur formula $\Lambda_B=VI-C^2K_v^{-1}$ has $K_v\succeq VI$ and $\Lambda_B\succeq PI$. Since $C\le1/\beta$, two resolvent identities bound both boundary operator changes by $Cs^2$ at every positive shift. On $s\ge0$ small, any one fixed symmetric sample has derivative at least $cs$, by (84.10) and the negative derivative in (84.4); integration gives a square-root inverse. Its uniform-curve midpoint oracle gives the matching bounded-noise lower bound, including randomized adaptive boundary probing. An open collided neighbourhood still has the weight-split ambiguity and no vanishing labelled boundary-only risk. $\square$

### 84.4. Provenance, overlap, and exact replay

These are repository-derived ordinary analytic proofs. The total-current reduction and collision method extend §§82–83. Unknown-length local inverses and persistent root coincidences already occur in §§76.5 and 79 of the preceding volume in a different geometry; no claim of outside original priority is made. The additional assertions here concern this parallel placement and one symmetric boundary curve, including the maximal primitive-root argument for genuinely shared divisors and all $\eta\ge0$ with $\gamma>0$. The canonical finite-load spectral representation is a standard Schur/spectral construction. It does not identify an arbitrary load realization's topology or capacity.

The input proof and a separate Codex audit were supplied on 11 December 2026; this publication independently reconstructed the decisive arguments and extended the formal root selection to $z=0$. These reviews belong to the same model family. The [exact replay](../../../replay/passive-length-84/check_exact.py) checks the cable ODE and current signs, physical Schur formula, positive realizations and capacity counterexample, shared divisor, top derivative poles, capacity-preserving contrast, and exact rank-eight and rank-sixteen Jacobians at actual shifts. Run `python3 -B replay/passive-length-84/check_exact.py` from this repository; SymPy 1.14 is sufficient. Its finite checks supplement the quantified written proof and assert no Lean/kernel or frozen certification. Original input bytes are retained with the replay for attribution and reproducibility.

## 追加锚（本行以下为增补区）

## 85. Sharp length exponents and exact counts at a calibrated Robin reference

Use the physical geometry and symmetric experiment of §84 with a single branch, known $a,\beta>0$, unknown half-length $b$, and canonical load (84.1) having at most $k$ visible poles. Fix the reference $b=b_0>0$, $L_0(x)=\gamma_0>0$. Compare two candidate classes: $\mathcal C_+$ permits any $\eta\ge0$, whereas $\mathcal C_0$ imposes $\eta=0$ identically. Both permit $0\le m\le k$ positive passive poles and arbitrary positive residues and pole locations. There is no compactness assumption on hidden load coordinates. Write

$$
 (p,N)=\begin{cases}(4k+3,\ 2k+3),&\mathcal C_+,\\
                     (4k+1,\ 2k+2),&\mathcal C_0.
       \end{cases}
 \tag{85.1}
$$

All assertions are anchored at this one calibrated reference. A local exact count means the number of symmetric scalar reads needed to exclude every nearby *different length* with the reference transcript, not to recover every internal load parameter or to obtain a pairwise inverse on a whole neighbourhood.

**Theorem 85.1 (Sharp physical length modulus).** For any $N$ distinct positive shifts there are $s_0,\epsilon_0,C>0$ such that every candidate in the respective class with $|b-b_0|\le s_0$ and maximum raw symmetric discrepancy $\delta\le\epsilon_0$ satisfies

$$
 |b-b_0|\le C\delta^{1/p}.
 \tag{85.2}
$$

There are physically realizable candidates with $b=b_0-s$, $s\downarrow0$, and $\sup_{z>0}|T_s^{\rm candidate}(z)-T_s^{\rm ref}(z)|\le Cs^p$. Thus the exponent cannot be enlarged even with the whole positive-shift symmetric curve. The same fixed pairs give the usual two-point lower bound for bounded-error estimation, including finite adaptive randomized symmetric probes. This is a reference-centred modulus, with no assertion of a uniform pairwise parameter-estimation rate for all nearby loads.

*Proof.* We give both cases. For a fixed shift set $x=z^2$, $s=b_0-b$, and define the transported target load

$$
 H_s(x)=2z\frac{1+\rho_0 e^{-2sz}}{1-\rho_0 e^{-2sz}},\qquad
 \rho_0=\frac{\gamma_0-2z}{\gamma_0+2z}.
 \tag{85.3}
$$

At each of the finitely many shifts it is analytic for small $|s|$. Substitution in (84.3) gives exactly the reference symmetric response at length $b_0-s$, including the shift where $\rho_0=0$.

Here is the required uniform local transfer from raw errors to load errors. In the notation of (84.4), $F=z\coth(bz)$, $G=z\operatorname{csch}(bz)$, and

$$
 T=\left[V-\frac{C^2}{V+a\psi}\right]^{-1},\qquad
 \psi=F-\frac{2G^2}{L+2F},\qquad
 \psi=\frac{C^2/(V-T^{-1})-V}{a},\quad
 L=\frac{2G^2}{F-\psi}-2F.
 \tag{85.4}
$$

At the reference both inverse denominators are strictly positive. On a small joint neighbourhood of $(b_0,T^{\rm ref})$ they stay uniformly positive at every chosen shift. The inverse and its derivatives are therefore bounded there, independently of all candidate load coefficients. Consequently, with $x_i=z_i^2$,

$$
 E_s:=\max_i|L(x_i)-H_s(x_i)|\le C\delta.
 \tag{85.5}
$$

For $s<0$, differentiating (85.3) at zero gives $\partial_s H_0=2x-\gamma_0^2/2$. At two ordered shifts, $H_s(x_1)-H_s(x_0)=2s(x_1-x_0)+O(s^2)<-c|s|$. Every candidate $L$ is nondecreasing, so $E_s\ge c'|s|$. It suffices to treat $s>0$.

Put $v=\gamma_0s/2$, $q=s^2x$, and let $U_q$ solve $-U_q''+qU_q=0$ on $[0,1]$, with $U_q'(0)=vU_q(0)$ and $U_q(1)=1$. The hyperbolic solution gives $H_s(x)=(2/s)U_q'(1)$. Let $\mathcal L_v=-d^2/dy^2$ with the same Robin condition at zero and homogeneous Dirichlet condition at one. Its form $\int|f'|^2+v|f(0)|^2$ has a uniform positive gap for $v\ge0$. With $U_0(y)=(1+vy)/(1+v)$, the resolvent identity and integration by parts give

$$
 U_q=U_0-q(\mathcal L_v+q)^{-1}U_0,\qquad
 U_q'(1)-U_0'(1)=q\langle U_q,U_0\rangle.
$$

The spectral measure $\mu_v$ of $\mathcal L_v^{-1}$ at $U_0$ thus satisfies

$$
 H_s(x)=H_s(0)+2sx\int\frac{d\mu_v(u)}{1+s^2xu},\qquad
 H_s(0)=\frac{\gamma_0}{1+\gamma_0s/2}>0.
 \tag{85.6}
$$

These finite positive measures have support in one compact interval $[0,U]$. Their moments converge to those of $\mu_0$ as $v\to0$: the elementary Green solution gives $(\mathcal L_v^{-1}-\mathcal L_0^{-1})f(y)=-v(1-y)\int_0^1(1-t)f(t)\,dt/(1+v)$, hence operator norm $O(v)$, and $U_0\to1$ in $L^2$. At $v=0$ every cosine eigenfunction $\cos((j+1/2)\pi y)$ has nonzero integral. Hence $\mu_0$ has infinitely many positive support points. Every fixed finite Gram matrix for $\mu_v$ or $u\,d\mu_v$ remains positive definite for small $v$.

Write $n=N-1$, $X=\max x_i$, and $p_j=1/\lambda_j$, padded by zero to $k$ factors. Set

$$
 Q(x)=\prod_{j=1}^k\frac{1+p_jx}{1+p_jX},\qquad 0<Q(x_i)\le1.
$$

In $\mathcal C_+$, $\deg(LQ^2)\le2k+1<n=2k+2$; in $\mathcal C_0$, $\deg(LQ^2)\le2k<n=2k+1$. Also $\deg Q^2<n$. The $n$th divided difference $\mathcal D=[x_0,\ldots,x_n]$ annihilates these polynomials, so $|\mathcal D(H_sQ^2)|\le C_x E_s$.

For $h>0$, division of $xQ(x)^2$ by $1+hx$ has remainder $-Q(-1/h)^2/h$; the polynomial quotient has degree at most $2k$, including $k=0$. The identity $\mathcal D((1+hx)^{-1})=(-h)^n/\prod_i(1+hx_i)$ follows by induction. Combining these facts with (85.6), and writing $h=s^2u$, gives the sign-definite formula

$$
 |\mathcal D(H_sQ^2)|=2s\int
 \frac{h^d\displaystyle\prod_{j=1}^k\left(\frac{h-p_j}{1+p_jX}\right)^2}
      {\displaystyle\prod_{i=0}^n(1+hx_i)}\,d\mu_v(u),\qquad
 d=\begin{cases}1,&\mathcal C_+,\\0,&\mathcal C_0.\end{cases}
 \tag{85.7}
$$

The expression extends continuously at $h=0$. Set $t_j=p_j/s^2$ and factor out $s^{4k+2d+1}=s^p$. For small $s$ the denominators in the integral are uniformly bounded above, and $1+s^2Xt_j\le1+t_j$. The remaining integral is bounded below by a constant times

$$
 \int u^d\prod_j\left(\frac{u-t_j}{1+t_j}\right)^2d\mu_v(u).
$$

The normalized factors range over the compact family $Au-(1-A)$, $0\le A\le1$. Every product is a nonzero polynomial, including boundary factors $A=0$. Infinite positive support makes its squared integral against $u^d d\mu_0$ strictly positive, with positive minimum on this compact family. Convergence of the finitely many moments through degree $2k+d$ gives the same lower bound for small $v$. Thus $E_s\ge cs^p$ uniformly over arbitrary pole locations and residues. Together with (85.5) and the $s<0$ argument this proves (85.2).

For sharpness use positive Gauss–Radau quadrature for $\mu_v$, with node zero and $k$ positive nodes, exact through degree $2k$, in $\mathcal C_+$. In $\mathcal C_0$ use ordinary positive $k$-node Gauss quadrature, exact through degree $2k-1$. For completeness, take the monic degree-$k$ polynomial orthogonal for $u\,d\mu_v$ in the first case, or for $d\mu_v$ in the second. The sign-change argument gives $k$ simple positive interior roots. Interpolation at these roots (and zero for Radau) and division by the nodal polynomial prove the asserted exactness: the discarded quotient is orthogonal, of degree at most $k-1$. Weights are positive by applying exactness to squares of cardinal polynomials. Uniform finite Gram positivity makes the constructions valid for all small $v$. For $k=0$, Radau is the total mass at zero; the ordinary Gaussian rule is empty.

Replace the measure in (85.6) by that quadrature, with nodes $u_r$ and weights $w_r$. This gives an admissible load $L_s$. A zero node gives central mass $\eta_s=2sw_0>0$. Every positive node gives $\lambda_r=(s^2u_r)^{-1}$ and $c_r=2sw_r\lambda_r>0$. The constant is $H_s(0)>0$; (84.2) realizes strictly positive grounds if desired. For $\mathcal C_0$ there is no zero node and $\eta_s=0$.

A finite geometric expansion and moment exactness give, for all $x\ge0$,

$$
 |L_s(x)-H_s(x)|\le
 \begin{cases}
 C s^{4k+3}x^{2k+2},&\mathcal C_+,\\
 C s^{4k+1}x^{2k+1},&\mathcal C_0.
 \end{cases}
 \tag{85.8}
$$

For $k=0$ in the second line use $L_s=H_s(0)$ directly. Both loads are nonnegative for $s>0$. Uniform physical transfer follows from the explicit positive derivatives and bounds

$$
 0<\frac{\partial\psi}{\partial L}
   =\frac{2G^2}{(L+2F)^2}\le\frac12\operatorname{sech}^2(bz),\qquad
 \left|\frac{\partial T}{\partial\psi}\right|
   =\frac{aT^2C^2}{(V+a\psi)^2}\le\frac a{\beta^2}.
 \tag{85.9}
$$

Indeed $\psi\ge0$, $T\le1/P$, $C\le1/\beta$, and $V\ge P$. For $b\ge b_0/2$, the first bound is bounded at small $z$ and at most $2e^{-b_0z}$ at large $z$. Apply it along the positive load segment joining $L_s(x)$ to $H_s(x)$, then (85.8); the exponential bounds every resulting polynomial in $z$. The model $(b_0-s,H_s)$ has exactly the reference symmetric response, so the full raw gap is at most $Cs^p$. The all-shift midpoint oracle for this pair proves the bounded-error lower assertion. $\square$

**Theorem 85.2 (Minimal deterministic exact symmetric count).** At this reference the minimal deterministic local symmetric scalar count is $N$ in (85.1), also for arbitrary deterministic adaptive shift selection. In particular, at $k=0$ allowing central mass gives three, while imposing zero central mass gives two. The alternatives in this exact-count lower bound may depend on the deterministic protocol.

*Proof.* Theorem 85.1 gives sufficiency of any $N$ distinct shifts. For necessity fix $N-1$ distinct positive $x_i$, take $s>0$ small, and put

$$
 D_s(u)=\prod_{i=0}^{N-2}(1+s^2x_i u),\qquad d\nu_s(u)=D_s(u)^{-1}d\mu_v(u).
 \tag{85.10}
$$

The required finite moment matrices converge to those of $\mu_0$. Apply to $\nu_s$ the same positive quadrature as above: degree $2k$ Radau for $\mathcal C_+$, degree $2k-1$ Gauss for $\mathcal C_0$. With nodes $u_r$ and weights $w_r$ set $W_r=w_rD_s(u_r)>0$. For $j>0$, the target slope between $x_0$ and $x_j$ is

$$
 \frac{H_s(x_j)-H_s(x_0)}{x_j-x_0}
 =2s\int\frac{d\mu_v(u)}{(1+s^2x_0u)(1+s^2x_ju)}.
 \tag{85.11}
$$

Relative to $\nu_s$, its integrand is $D_s(u)/[(1+s^2x_0u)(1+s^2x_ju)]$, a polynomial of degree $N-3$: $2k$ or $2k-1$, respectively. Exact quadrature makes every slope equal to that of

$$
 \widetilde L_s(x)=\gamma_s+2sx\sum_r\frac{W_r}{1+s^2xu_r}.
 \tag{85.12}
$$

Choose its constant to match the base value at $x_0$. Since $\sum W_r$ stays bounded and $H_s(x_0)\to\gamma_0$, $\gamma_s\to\gamma_0>0$. Equation (85.12) is a positive admissible load with exactly $k$ positive poles and the permitted central mass. It matches every reference reading at length $b_0-s$. For $\mathcal C_0,k=0$ there is only one query; choose the constant $H_s(x_0)>0$ instead.

For fewer or repeated queries pad the list by distinct positive shifts. Run a deterministic adaptive protocol on the exact reference transcript and freeze its finite query list. The construction supplies one different length matching that entire list. Induction makes the subsequent queries and stopping decision identical. Thus no such protocol with fewer than $N$ queries can exclude every nearby different length. This argument is deterministic and does not choose an alternative after a private random seed. $\square$

**Theorem 85.3 (Gaussian testing with seed-independent alternatives).** Suppose each scalar raw symmetric observation has independent Gaussian noise of known variance $\sigma^2>0$, conditional on its chosen positive shift and history. For the fixed reference versus the respective class of alternatives with $r\le|b-b_0|\le s_0$, testing to any prescribed fixed sum of type-I and worst-case type-II errors in $(0,1)$ has sample complexity

$$
 \Theta(\sigma^2r^{-2p}),\qquad r\downarrow0,
 \tag{85.13}
$$

at fixed $\sigma$, with constants depending on the error target and calibrated reference. The lower bound permits any measurable adaptive randomized positive-shift strategy with at most $n$ observations, whose private seed is independent of the model. Thus the powers are $8k+6$ and $8k+2$.

*Proof.* Fix the $N$ shifts of Theorem 85.1. If their candidate mean vector is inside the fixed inverse neighbourhood, that theorem implies a maximum raw gap at least $c r^p$. Outside it the maximum gap is bounded below by the neighbourhood radius. Hence, uniformly over all alternatives, the maximum gap is at least $c' r^p$ for small $r$. Repeat each shift $M$ times, and reject when a sample mean differs from its reference mean by more than half that gap. Gaussian tails and a union bound give type-I error at most $2N\exp[-M(c'r^p)^2/(8\sigma^2)]$. Under any alternative, one coordinate has the requisite mean gap, and its type-II error has the same exponential bound up to a constant. Taking $M=O(\sigma^2r^{-2p})$ proves the upper bound for each fixed target error.

For the lower bound choose the single quadrature candidate from Theorem 85.1 at $s=r$, before drawing the private seed. Its raw mean gap is at most $Cr^p$ at every positive shift. Include the seed and chosen shifts in the transcript. Conditional on the same numerical history under the two models, the rule's next-shift kernel is common, while the conditional Gaussian KL cost is at most $C^2r^{2p}/(2\sigma^2)$. The chain rule therefore gives

$$
 \operatorname{KL}(P_0^{(n)}\Vert P_r^{(n)})\le
 \frac{nC^2r^{2p}}{2\sigma^2}.
$$

The seed has the same independent law and contributes zero cost. Pinsker's inequality and the binary testing bound give sum of errors at least $1-\sqrt{\operatorname{KL}/2}$. With $n\le c\sigma^2r^{-2p}$ and suitably small $c$, this exceeds any specified target below one. Variable stopping bounded by $n$ can be padded. The alternative is common to all shifts and seed values, unlike the protocol-dependent exact interpolation in Theorem 85.2. $\square$

**Corollary 85.4 (One physical antisymmetric port restores linear length recovery).** In this single-branch geometry, inject currents $(1,-1)$ at the same two tips and read the left tip at any one fixed positive shift. It gives local Lipschitz recovery of $b$ in either class, regardless of all effective load coordinates. Its anchored bounded-error exponent is one and its Gaussian anchored testing cost is $\Theta(\sigma^2r^{-2})$ at fixed variance.

*Proof.* Antisymmetry sets the hidden hub and every load vertex to zero temperature. In (85.4) replace $\psi$ by $F=z\coth(bz)$. Both the lead derivative and $dF/db=-z^2\operatorname{csch}^2(bz)$ are nonzero. The scalar inverse function theorem gives length recovery with bounded nonzero derivative near $b_0$. Repeated sampling gives the testing upper bound. For lower bounds keep $L=\gamma_0$ and vary only $b$: at the fixed shift the mean gap is $O(r)$. Midpoint noise or the Gaussian two-point bound gives the matching claims for this one-shift experiment. $\square$

### 85.5. Sources and independent verification

The Robin transport, passive approximation proposal, and exact replay were supplied by the requesting research line on 11 December 2026. The Pro review, with its retained receipt identifying `chatgpt-6-pro`, checked the allowed-central-mass $4k+3$ effective-load obstruction and attainment; it did not audit the zero-mass result, exact counts, or Gaussian transfer. Its physical transfer obligations are proved here explicitly in (85.4) and (85.9). The publication audit independently checked both exact-count constructions, the zero-mass quadrature, same-history Gaussian KL calculation with a seed-independent alternative, and the actual antisymmetric port. These scopes do not assert independent-model consensus on all four results.

The spectral theorem, positive Gauss/Gauss–Radau quadrature and Gaussian KL/testing inequalities are classical tools, not priority claims of this manuscript; see W. Gautschi, *Orthogonal Polynomials: Computation and Approximation*, Oxford University Press, 2004, and A. B. Tsybakov, *Introduction to Nonparametric Estimation*, Springer, 2009, Chapter 2. All quadrature properties used here have also been proved in the text. This is repository-derived analytic work in the specified calibrated geometry; no outside original-priority claim, arbitrary hidden-graph classification, internal-parameter recovery, or Lean/kernel certification is made.

The [exact symbolic replay](../../../replay/passive-length-85/check_exact.py) includes the supplied Riccati coefficients, both divided-difference identities, positive Gaussian and Radau moment obstructions, and independent rational checks of both modified-measure interpolation rules and the physical transfer derivatives. Run `python3 -B replay/passive-length-85/check_exact.py` with SymPy 1.14. Original inputs and the scoped Pro receipt/review are retained with the replay. The interpolation checks use explicit positive rational measures, and the moment checks use the exact limiting Robin series; they supplement the all-$k$ physical proof without certifying its quantifiers.

## 追加锚（本行以下为增补区）

## 86. Unequal hidden half-lengths and finite generic designs

This section continues §§84–85, prepared from Theory pin `994c65af48c97001e1ddb5de5370c11f97109328`. The known exterior leads, four exterior atoms and total-current convention remain those of §§82–83. All conclusions concern the specified parallel placement and canonical effective loads. The exact curve theorem has no length commensurability restriction. The finite design theorem has a fixed, finite coordinate budget.

### 86.1. The physical two-port map

Branch $j$ consists of a cable of unknown length $b_j>0$ from $v_L$ to its hub and a cable of unknown length $c_j>0$ from that hub to $v_R$. Both have conductivity and density $a_j>0$. Left and right boundary tips are named and prescribed. At the hub permit a normalized load of the form (84.1), now denoted by

$$
 L(x)=\eta x+\gamma+\sum_{i=1}^k\frac{c_i x}{x+\lambda_i},
 \qquad \eta\ge0,\quad\gamma,c_i>0,\quad
 0<\lambda_1<\cdots<\lambda_k,\qquad x=z^2.
 \tag{86.1}
$$

Its finite lumped conductance/mass realizations are as in §84. In particular $L$ is rational, analytic at zero, even after substitution $x=z^2$, and $L(0)=\gamma>0$. It has no pole on the positive physical axis. A zero hub mass is allowed. Internal realizations with the same effective $L$ are identified at this stage.

Set $F_d=z\coth(dz)$ and $G_d=z\operatorname{csch}(dz)$. Eliminating the hub from its two positive cable conormal blocks gives the junction contribution

$$
 aM(b,c,L)=a\begin{pmatrix}F_b&0\\0&F_c\end{pmatrix}
 -\frac{a}{L+F_b+F_c}
 \begin{pmatrix}G_b\\G_c\end{pmatrix}
 \begin{pmatrix}G_b&G_c\end{pmatrix}.
 \tag{86.2}
$$

Here and below $L$ in a response formula means $L(z^2)$. Positivity of the full cable/load form implies $M\succ0$ for $z>0$. Write

$$
 S=\sum_j a_jM(b_j,c_j,L_j),\quad
 P=1+z^2,\quad E=z\coth(\beta z),\quad
 C=z\operatorname{csch}(\beta z),\quad V=P+E.
$$

Two experiments injecting a unit current at one named tip at a time, recording both tip temperatures, give the full symmetric impedance matrix

$$
 T=\left[VI-C^2(VI+S)^{-1}\right]^{-1},\qquad
 S=C^2(VI-T^{-1})^{-1}-VI.
 \tag{86.3}
$$

The first formula follows by eliminating the junctions after the hubs. The junction matrix is $VI+S\succ0$ and $VI-T^{-1}=C^2(VI+S)^{-1}\succ0$, so the displayed inverses are legitimate. The boundary form also gives $T^{-1}\succeq PI$. Thus raw transfer equality at a shift is equivalent to $S$ equality there. Every finite set of these transformations is analytic near physical data.

**Theorem 86.1 (Full oriented two-port fibre).** For any finite number of branches (86.1)–(86.2), the exact full matrix $T(z)$ on any nonempty open positive band identifies precisely the distinct oriented triples $(b,c,L)$ and their total weights $A_{b,c,L}=\sum a_j$. This holds for arbitrary rational relations among all half-lengths and for all $\eta\ge0$ with $\gamma>0$. Conversely these grouped data determine $T$. Individual labels, splits between identical triples, and microscopic load realizations remain unidentifiable by these boundary data.

*Proof.* Compare two finite models and combine weights of each distinct oriented triple into one real signed coefficient. All their responses are analytic on the connected positive axis, so band equality continues along that axis. Choose rationally independent real numbers $\beta_1,\ldots,\beta_r$, after clearing rational coordinate denominators, so every half-length is $d=n_d\cdot\beta$ with $n_d\in\mathbb Z^r$. Set $X_i=e^{-\beta_i z}$. Then

$$
 q_d=X^{2n_d},\qquad
 F_d=z\frac{1+q_d}{1-q_d},\qquad
 G_d=\frac{2zX^{n_d}}{1-q_d}.
 \tag{86.4}
$$

Distinct Laurent monomials give distinct real exponential rates. A finite relation between such exponentials with rational functions of $z$ as coefficients is impossible: extract its largest exponential, divide by the leading power of its nonzero rational coefficient, and let $z\to+\infty$. All smaller exponentials disappear and the leading term does not. Clearing denominators therefore promotes the comparison to a rational matrix identity over $\mathbb R(z)(X_1,\ldots,X_r)$. Only after obtaining that identity will we extend coefficient fields.

Choose a largest physical half-length $L_0$ among the remaining triples. Write $2n_{L_0}=Nn_0$ with $n_0$ primitive and $N>0$. A unimodular Laurent-coordinate change gives $q_{L_0}=Y^N$. In these coordinates $X^{n_{L_0}}=Y^{N/2}$; indeed $N$ is even because $2n_{L_0}$ has even coordinates. Let $\xi$ be a primitive $N$th root of unity and put $k_0=\mathbb C(X_2',\ldots,X_r')$ for the transverse coefficient field.

For $0<D<L_0$, specialization at $Y=\xi$ satisfies $q_D(\xi)\ne1$ in $k_0$. Otherwise its transverse exponents vanish and its $Y$ exponent is divisible by $N$, making $D$ an integer multiple of $L_0$. The same argument gives

$$
 q_{D_1}(\xi)=q_{D_2}(\xi),\quad 0<D_1,D_2<L_0
 \quad\Longrightarrow\quad D_1-D_2\in L_0\mathbb Z
 \quad\Longrightarrow\quad D_1=D_2.
 \tag{86.5}
$$

Take a triple containing $L_0$. If its other half is $D<L_0$, clearing its hub denominator gives

$$
 K=L(z^2)(1-Y^N)(1-q_D)+2z(1-Y^Nq_D).
$$

At $(z,Y)=(0,\xi)$ this vanishes and $K_Y=-\gamma J(1-q_D(\xi))\ne0$, where $J=N\xi^{N-1}$. Formal implicit coefficient recursion over $k_0$ produces $\alpha\in k_0[[z]]$, with $\alpha(0)=\xi$ and

$$
 1-q_{L_0}(\alpha)=-2z/\gamma+O(z^2).
 \tag{86.6}
$$

The factors $1-q_{L_0}(\alpha)$ and $1-q_D(\alpha)$ are nonzero elements of $k_0((z))$. Thus this is a zero of the genuine hub denominator, not an added zero from clearing factors. If both halves are $L_0$, use instead

$$
 q_{L_0}(\alpha)=\frac{L(z^2)+2z}{L(z^2)-2z},\qquad
 1-q_{L_0}(\alpha)=-4z/\gamma+O(z^2),\qquad\alpha(0)=\xi.
 \tag{86.7}
$$

There is again a unique such root with that constant term. Derivatives computed below show the hub zero is simple in both cases. The diagonal $F$ terms are regular in $Y$ at $\alpha$, since none of the factors $1-q_d(\alpha)$ vanishes. The rank-one numerator in (86.2) is nonzero, so each selected hub zero gives a genuine simple matrix pole. These are formal poles over $k_0((z))$, not poles on the positive physical axis.

We classify every remaining triple with a pole at this same $Y=\alpha$. A triple with both halves shorter than $L_0$ has $F$ terms $O(z)$ there and hub denominator with nonzero constant $\gamma$; all its entries are regular. Every pole-sharing triple therefore contains $L_0$. A symmetric triple must have $L(z^2)=-2F_{L_0}(\alpha)$, identifying its load uniquely. For two asymmetric triples with shorter halves $D_1,D_2$ their vanishing denominators give

$$
 L_1(z^2)-L_2(z^2)=F_{D_2}(\alpha)-F_{D_1}(\alpha).
$$

The left side is even in $z$. The right side is $O(z)$ and its coefficient of $z$ is the difference of $(1+q_{D_i}(\xi))/(1-q_{D_i}(\xi))$. That fractional-linear map is injective. Its equality, followed by (86.5), forces $D_1=D_2$, and substitution then gives $L_1=L_2$. There are consequently at most three distinct pole-sharing types:

$$
 (L_0,D,L_A),\quad(D,L_0,L_A),\quad(L_0,L_0,L_S).
 \tag{86.8}
$$

We do not require the symmetric type to have a disjoint pole from the asymmetric types.

For an asymmetric type, (86.6) yields

$$
 G_{L_0}(\alpha)^2=\gamma^2+O(z),\quad G_D(\alpha)=O(z),\quad
 \partial_Y(L+F_{L_0}+F_D)(\alpha)=\frac{\gamma^2J}{2z}+O(1).
$$

Here $\partial_YF_d=2z\,\partial_Yq_d/(1-q_d)^2$. For a symmetric type, (86.7) instead gives $G_{L_0}(\alpha)^2=\gamma^2/4+O(z)$ and denominator derivative $\gamma^2J/(4z)+O(1)$. Consequently the constant coefficients of the normalized residues, in the order (86.8), are

$$
 \frac1z\operatorname{Res}_{Y=\alpha}M
 =-\frac2J E_{11}+O(z),\qquad
 -\frac2J E_{22}+O(z),\qquad
 -\frac1J\begin{pmatrix}1&1\\1&1\end{pmatrix}+O(z).
 \tag{86.9}
$$

These three matrices are linearly independent, as the off-diagonal entry first forces the third coefficient to vanish, and then the two diagonals force the others. The rational comparison identity remains zero over $k_0((z))(Y)$, hence its residue at this formal algebraic point vanishes. Equation (86.9) kills the signed coefficient of every type sharing the pole. At least the initially chosen type is removed. Repeating with a largest remaining physical half-length terminates after finitely many steps and kills all coefficients. This proves the exact grouped fibre and its converse. The rational $L$ uniquely recovers its canonical coefficients as in Theorem 84.1, with no uniqueness assertion for an internal realization. $\square$

**Example 86.2 (Three actual types at one pole).** Let $H(x)=x+1$ and use symmetric halves $(2d,2d)$ with load $L_S=H/2+2x/H$, and both asymmetric orientations of $(2d,d)$ with load $L_A=H/4+3x/H$. All loads have positive ground, mass and Foster coefficients. At

$$
 r=\frac{H+2z}{H-2z},\quad q_d=-r,\quad q_{2d}=r^2,
 \qquad F_d=-2x/H,\quad F_{2d}=-H/4-x/H,
$$

all three genuine hub denominators vanish. In coordinates $Y=e^{-dz}$, one common formal root is $Y=i(z+1)/(z-1)$ with constant $-i$. Thus $N=4$, $J=4i$, and (86.9) gives respectively $(i/2)E_{11}$, $(i/2)E_{22}$ and $(i/4)\left(\begin{smallmatrix}1&1\\1&1\end{smallmatrix}\right)$. The exact replay checks these residues and their nonzero determinant. Pairwise disjointness of poles would be false.

### 86.2. A fixed dimension budget gives a common finite design

A full coordinate chart specifies a finite branch count, every visible load order, and which hub masses are fixed at zero or free and positive. Its coordinates are all branch weights, lengths and canonical load coefficients, with ordered distinct poles inside each load. Collisions of complete branch profiles are allowed. For a positive-mass branch the dimensions are $4+2k$ in the equal-half model and $5+2k$ in the unequal-half model; a mass fixed at zero removes one. A budget $D$ here bounds these full dimensions, including every freely varying weight. Compact restrictions may be imposed afterward. In particular this is not an intrinsic dimension count for an arbitrary constrained family whose common weight-scaling freedom has been removed.

**Theorem 86.3 (Generic $2D$ shifts identify every grouped model).** Fix a finite collection of full charts of dimensions at most the positive integer $D$, in either the equal-half class of §84 or the two-port class of Theorem 86.1. Fix any nonempty open positive interval $I$. For Lebesgue almost every tuple of $K=2D$ shifts in $I^K$, all shifts are distinct and their exact readings distinguish the canonical grouped data of every pair of models in the collection, simultaneously. Use one simultaneous-tip symmetric scalar at each shift in the equal-half class, or the full labelled matrix at each shift in the unequal-half class. The latter uses two unit tip injections per shift, hence $4D$ such injections. The charts need not be compact. The conclusion is a sufficient generic design count, not an optimal scalar count.

*Proof.* Consider a pair of full chart types of dimensions $d_1,d_2\le D$. Normalize the sum of all branch weights in the two models to one by a single common positive scaling. The full charts admit this scaling freely, so the normalized pair has dimension

$$
 d=d_1+d_2-1\le2D-1.
 \tag{86.10}
$$

This reduction preserves every equality condition: deembedding makes the readings into $S$ values and the branch sum is homogeneous in the weights. We do not scale raw $T$ values as if they were homogeneous. Restrictions to bounded or otherwise specified subsets are handled inside the same full charts.

For a normalized pair with different grouped data, Theorem 84.1 or 86.1 says its discrepancy curve is nonzero. In the matrix case choose one of its three entries that is not identically zero; in the scalar case there is only one entry. Call it $f(\theta,z)$. It is jointly real analytic on the normalized chart and the positive interval. At any tuple where the complete data agree, each $z_i$ is a zero of this same selected nontrivial entry, of a finite order $m_i\ge1$.

Fix an entry and a multiplicity tuple. At such a zero tuple the equations

$$
 \partial_z^{m_i-1}f(\theta,z_i)=0,\qquad
 \partial_z^{m_i}f(\theta,z_i)\ne0
$$

give, by the implicit function theorem, local smooth graphs $z_i=g_i(\theta)$. Only the subset with that multiplicity tuple needs to lie on these graphs; no claim about the whole zero set through multiplicity changes is needed. Euclidean second countability gives a countable collection of graph neighbourhoods covering that subset. Projecting each graph to shift space gives a smooth image of a $d$-dimensional domain in $\mathbb R^K$. For $K>d$ this image has zero $K$-dimensional Lebesgue measure, by a countable cover by bounded domains with bounded derivatives. Countably many entries, multiplicity tuples and graph neighbourhoods, and finitely many chart pairs, still give a null exceptional set. It contains all bad designs for different grouped data; repeated-shift diagonals can also be added to it. Equal grouped data give identical responses by the physical formula. $\square$

The full set of branch-count, load-order and mass-status patterns with full dimension at most $D$ is finite, so the theorem applies to that entire budget class. There is no assertion of a common finite design when the dimension budget is unbounded. Changing from $z$ to the physical Laplace shift $x=z^2$ preserves these null-set conclusions.

**Corollary 86.4 (Compact stability, and a separated equal-half Lipschitz inverse).** On a compact separated canonical class admitting unique ordered coordinates, a generic design of Theorem 86.3 has a uniformly continuous inverse in those coordinates. On a compact separated fixed-order equal-half class with positive hub masses, almost every same $2D$-shift design is also immersive throughout the class and has a Lipschitz inverse. No two-port derivative theorem or labelled inverse at a collision is asserted here.

*Proof.* Grouped injectivity becomes coordinate injectivity on the chosen separated class. A continuous injective map from a compact set into finite-dimensional data space is a homeomorphism onto its image, giving uniform inverse continuity. For the second assertion Theorem 84.2 gives injectivity of the entire equal-half response derivative at every separated point. For a chart of dimension $d_0$, consider chart points and unit tangent directions, of combined dimension $2d_0-1\le2D-1$. Every such directional derivative is a nontrivial analytic scalar curve. The zero-order graph argument in Theorem 86.3, now on these point/direction charts, shows that almost every $2D$-shift tuple kills none of them, simultaneously at every point. Raw-transfer and deembedded derivatives have the same kernel at each fixed physical shift by (84.4).

At each point choose a full-rank coordinate submap of the finite design. Its local inverse function theorem gives an inverse Lipschitz bound for sufficiently close pairs. A finite compact cover gives a uniform bound for all sufficiently close pairs. The remaining compact set of pairs separated by a fixed positive parameter distance has a positive minimum data distance by injectivity, so the same type of bound holds for those pairs as well. At collisions, weight-split fibres persist; the fixed-fibre statement of Theorem 84.3 retains its stated scope. $\square$

### 86.3. One weighted Dirichlet energy at the junctions

The next observation changes the controlled ports. Prescribe the two junction temperatures in a fixed ratio $w=(u,v)$, where $uv\ne0$ and $u^2\ne v^2$, for example $w=(1,2)$. Record the single scalar $uI_L+vI_R$ of the required junction currents. If the original leads remain attached and their remote tips have zero applied current, eliminating those tips gives the known scalar loading

$$
 Q_w(z)=w^TS(z)w+\left(P+E-\frac{C^2}{V}\right)(u^2+v^2).
 \tag{86.11}
$$

Indeed the tip temperatures are $(C/V)w$, so each lead contributes $E-C^2/V$ at its junction. For an isolated branch assembly with the leads removed, the known loading is just $P(u^2+v^2)$. Subtract the appropriate known term to obtain $w^TSw$. This measurement requires Dirichlet control at the junctions and is not a single scalar at the two remote tips.

**Theorem 86.5 (A single weighted junction scalar identifies oriented profiles).** In the class of Theorem 86.1, the scalar curve $Q_w$ on any nonempty open positive band identifies exactly the same oriented grouped triples and total weights. In Theorem 86.3 the same generic $2D$ shifts also suffice if each full tip matrix is replaced by this one junction Dirichlet scalar. This asserts exact identification; no conditioning bound uniform as $u^2-v^2\to0$ is claimed.

*Proof.* The lattice identity and longest-half pole classification in Theorem 86.1 are unchanged. We must separate the projected residues at that pole using their full formal series, since their leading constants alone are scalars. If only the symmetric type occurs, its residue is nonzero because $u+v\ne0$. If asymmetric types occur, their common shorter half $D$, load and hub denominator give a common nonzero residue factor. Divide by $-G_{L_0}^2/(F'_{L_0}+F'_D)$, where primes denote $Y$ derivatives at the pole. Put $r=G_D/G_{L_0}$. It has positive formal order one and a nonzero linear coefficient: $G_D$ is $z$ times a nonzero constant at $Y=\xi$, whereas $G_{L_0}$ has nonzero constant. The two orientations project to

$$
 (u+vr)^2,\qquad(v+ur)^2.
 \tag{86.12}
$$

These polynomials are linearly independent over real constants. Their equal nonzero linear coefficients force opposite coefficients in a vanishing combination, and their different constants then force both to vanish. Evaluation at the positive-order series $r$ preserves every nonzero constant-coefficient polynomial, by looking at its lowest nonzero degree.

Suppose a symmetric type shares the pole with an asymmetric type. Their hub equations imply $L_A-L_S/2=-F_D$. The left side is even in $z$, so the coefficient of $z$ on the right vanishes. Hence $q_D(\xi)=-1$. The transverse exponents must vanish, and the $Y$ exponent of $q_D$ is congruent to $N/2$ modulo $N$. Since $0<D<L_0$, this forces $D=L_0/2$. Write $t=q_D$, so $q_{L_0}=t^2$. Direct differentiation of (86.4) gives

$$
 \frac{F_D'}{F_{L_0}'}=\frac{(1+t)^2}{2t},\qquad
 r^2=\frac{G_D^2}{G_{L_0}^2}=\frac{(1+t)^2}{t}.
$$

After division by the common nonzero factor $-G_{L_0}^2/[F_{L_0}'(1+r^2/2)]$, the three possible residues are the two polynomials (86.12) and

$$
 \frac{(u+v)^2}{2}\left(1+\frac{r^2}{2}\right).
 \tag{86.13}
$$

Their coefficient matrix in $1,r,r^2$ has determinant $3uv(u-v)(u+v)^3/2\ne0$. Thus all signed type coefficients vanish, even in the genuine three-way collision. Longest-half peeling proves the scalar fibre theorem. Subtracting the known term in (86.11) leaves a branch sum homogeneous in weights, so the normalized pair and finite-zero graph proof of Theorem 86.3 applies to this scalar without further changes. $\square$

### 86.4. Sources, attribution and replay

S. A. Avdonin and J. K. Edward, *An inverse problem on a metric graph with cycle*, [arXiv:2508.10121v1](https://arxiv.org/abs/2508.10121v1), Definition 1.1 and Theorem 1, pp. 1–2, recover the four edge lengths and bounded continuous edge potentials of a ring with two attached edges from eigenvalues and the normalized-eigenfunction derivative data $\{\omega_n^2,\partial\phi_1^n(v_1),\partial\phi_3^n(v_2)\}$. The last derivative is at an internal vertex in a specified cycle-edge direction. Their theorem has no edge-length restriction, but its data include this internal observation and its operator has a different potential/vertex model. It does not supply the present boundary-only two-port rational-load theorem. The present result also makes no claim to recover their arbitrary edge potentials or to classify unknown graph topology.

The input proof, finite generic-design proposal, junction-scalar strengthening and exact residue replay were supplied by the requesting research line on 11 December 2026. The retained Pro review/receipt identifies `chatgpt-6-pro` and checks the two-port pole argument, conditional on the regular positive ground, analytic continuation and effective-load scope made explicit above. That review did not check Theorem 86.3, Corollary 86.4 or Theorem 86.5. This ordinary Codex audit independently reconstructed all those proofs and the same-pole orientation separation, and corrected the known term when the original leads remain attached at the junction Dirichlet experiment. Same-family review is not independent-model consensus on the whole section. No outside original-priority or Lean/kernel claim is made.

The [ordinary exact replay](../../../replay/passive-length-86/check_exact.py), run with `python3 -B replay/passive-length-86/check_exact.py` and SymPy 1.14, retains the supplied three-type pole calculation and adds the full positive seven-vertex physical reduction, both unit-current columns, matrix inversion, orientation distinction, common-weight deembedding normalization, finite primitive-root separation and exact projected-residue polynomials with their nonzero determinant. Original input bytes and the scoped Pro review/receipt accompany it. These finite checks supplement the quantified ordinary proof; they do not prove its arbitrary-length or generic-design quantifiers.

## 追加锚（本行以下为增补区）

## 87. Pairwise capacity-mixture recovery in a common physical geometry

The unknown-length and load-realization conclusions of §§84–86 concern canonical response data. This section instead fixes one physical realization class and proves a pairwise result across its grouped capacity mixtures, including collisions. Its Wasserstein loss is specified below; it is distinct from labelled parameter loss and from loss on the scalar total heat capacity.

### 87.1. The slice and its physical observations

Fix an integer $m\ge1$, known $b,\beta,\gamma,A>0$, and a nondegenerate interval $J=[u,v]$ with $0<u<v<\infty$. Use the two known length-$\beta$ leads and four unit exterior masses and grounds from §83. Every hidden branch has two cables of common length $b$ and conductivity and density $a_j>0$, hub mass $a_j\eta_j$, hub ground $a_j\gamma$, and no extra load vertices. Assume $\sum a_j=A$ and $\eta_j\in J$. The observable parameter is the grouped finite measure

$$
 \mu=\sum_j a_j\delta_{\eta_j},\qquad
 \mathcal M_m=\{\mu\ge0:\mu(J)=A,\ \#\operatorname{supp}\mu\le m\}.
 \tag{87.1}
$$

All these measures can be realized on one fixed graph with exactly $m$ named hubs and $2m$ hidden cables: a measure with fewer atoms is realized by splitting its positive weights between repeated-profile branches until there are $m$ positive branches. Thus compactness arguments involving merged or zero-coordinate weights do not require a change of the underlying physical graph. Labels and within-profile splits remain invisible.

For equal-mass measures use the unnormalized transport distance

$$
 W_1(\mu,\nu)=\inf_{\pi\in\Pi(\mu,\nu)}\int|s-t|\,d\pi(s,t)
 =\int_{\mathbb R}|\mu(({-\infty},t])-\nu(({-\infty},t])|\,dt.
 \tag{87.2}
$$

Equivalently it is $A$ times the usual probability Wasserstein distance between $\mu/A$ and $\nu/A$. Inject unit currents simultaneously at both tips and read the left tip. With $F=z\coth(bz)$, $G=z\operatorname{csch}(bz)$, $P=1+z^2$, $E=z\coth(\beta z)$, $C=z\operatorname{csch}(\beta z)$ and $V=P+E$, its raw scalar mean is

$$
 \begin{aligned}
 T_\mu(z)&=\left[V-\frac{C^2}{V+S_\mu(z)}\right]^{-1},\\
 S_\mu(z)&=AF-\frac{2G^2}{x}f_\mu(r(z)),\qquad
 f_\mu(r)=\int_J\frac{d\mu(\eta)}{r+\eta},\\
 r(z)&=\frac{\gamma+2F}{x}=\frac{\gamma}{z^2}+\frac{2\coth(bz)}{z},\qquad x=z^2.
 \end{aligned}
 \tag{87.3}
$$

This follows directly from hub elimination, not from a fitted mixing model. The function $r$ is positive and strictly decreasing because

$$
 r'(z)=-\frac{2\gamma}{z^3}-\frac{2\coth(bz)}{z^2}
       -\frac{2b\operatorname{csch}^2(bz)}z<0.
$$

Thus distinct positive physical shifts give distinct positive Stieltjes arguments. At any finite set of shifts the raw and Stieltjes coordinates are uniformly bi-Lipschitz on $\mathcal M_m$: invert the scalar lead formula, then solve (87.3) for $f$. All denominators and the nonzero derivatives have uniform positive lower bounds on this compact physical class, at those fixed shifts. One symmetric simultaneous-current experiment is one scalar query here. If only individual impedance entries are allowed, $T_\mu=Z_{LL}+Z_{RL}$ uses two entries.

**Theorem 87.1 (Uniform pairwise finite-data modulus).** At any $p=2m-1$ distinct positive shifts $z_1,\ldots,z_p$, there is a constant $K$ depending only on this design and the fixed class such that for every $\mu,\nu\in\mathcal M_m$,

$$
 W_1(\mu,\nu)\le K\left(\max_i|T_\mu(z_i)-T_\nu(z_i)|\right)^{1/(2m-1)}.
 \tag{87.4}
$$

In particular these readings identify every grouped measure exactly. Both measures may vary, their atoms may collide, their positive weights may tend to zero, and their support counts may differ.

*Proof.* Put $\sigma=\mu-\nu$. After cancelling common atoms, write its $n\le2m$ distinct net atoms as $\eta_j$ with nonzero signed weights $w_j$. Its mass is zero. If $n\le1$ it vanishes. For $n\ge2$,

$$
 f_\sigma(r)=\frac{N(r)}{P_\sigma(r)},\qquad
 P_\sigma(r)=\prod_{j=1}^n(r+\eta_j),\qquad \deg N\le n-2.
 \tag{87.5}
$$

The degree drops because the leading numerator coefficient is $\sum w_j=0$. Let $\epsilon=\max_i|f_\sigma(r(z_i))|$. The factors $P_\sigma(r(z_i))$ are uniformly bounded above using $\eta_j\in J$ and $n\le2m$. Interpolate $N$ from any $n-1$ of these fixed distinct arguments. The corresponding finite interpolation matrices, one for each possible $n$, are fixed and invertible. Every coefficient of $N$ is therefore bounded by $K\epsilon$, uniformly in the unknown supports and their gaps.

Write $P_\sigma=r^n+p_1r^{n-1}+\cdots+p_n$ and $M_\ell=\int\eta^\ell\,d\sigma$. Its coefficients $p_j$ are uniformly bounded. In the formal expansion at infinity,

$$
 f_\sigma(r)=\sum_{\ell\ge0}(-1)^\ell M_\ell r^{-\ell-1},
$$

the coefficient of $r^{n-1-\ell}$ in $P_\sigma f_\sigma=N$ is

$$
 \sum_{j=0}^{\min(n,\ell)}p_j(-1)^{\ell-j}M_{\ell-j},\qquad p_0=1.
 \tag{87.6}
$$

Treat missing numerator coefficients, including negative powers, as zero. Starting with $M_0=0$, this triangular recursion proves $|M_\ell|\le K\epsilon$ for $0\le\ell\le2m-1$. Only finitely many uniformly bounded steps are used.

Here is a direct moment-to-transport estimate. Order the net atoms, and let $H(t)=\sigma(({-\infty},t])$. It is zero outside $J$, constant on its $n-1$ atom gaps, and $|H|\le A$. Ignore gaps on which it is zero. There are $d\le n-2$ sign changes between the remaining gaps. Choose one root in the closed interval between each pair of successive nonzero gaps with opposite signs, at their common atom if they meet. Form the degree-$d$ monic polynomial with those roots, adjusting its overall sign so that

$$
 p_0(t)H(t)=|p_0(t)H(t)|\quad\hbox{almost everywhere}.
$$

The roots lie in $J$, so all coefficients are uniformly bounded. Integration by parts for this finite atomic measure gives

$$
 \int t^jH(t)\,dt=-\frac{M_{j+1}}{j+1},\qquad
 \int|p_0H|=\int p_0H\le K\epsilon.
 \tag{87.7}
$$

For $d=0$ this already bounds $W=\int|H|$. If $d\ge1$ and $W>0$, put $h=W/(4Ad)$. Removing the radius-$h$ neighbourhood of each root removes at most $2dhA=W/2$ of the integral of $|H|$. On the remainder $|p_0|\ge h^d$. Hence

$$
 K\epsilon\ge\frac W2\left(\frac{W}{4Ad}\right)^d,
 \qquad W^{d+1}\le K'\epsilon.
 \tag{87.8}
$$

Since $d+1\le2m-1$, this implies $W\le K\epsilon^{1/(2m-1)}$ for $\epsilon\le1$. The bound $W\le A(v-u)$ handles larger errors. Uniform fixed-shift deembedding in (87.3) now gives (87.4). $\square$

The same proof yields a linear bound for $|\int\eta\,d(\mu-\nu)|$ in the finite data discrepancy. Thus (87.4) concerns the whole grouped capacity measure. It does not assign its slower exponent to the scalar physical total capacity

$$
 \mathcal E(\mu)=4+2\beta+2bA+\int\eta\,d\mu,
 \tag{87.9}
$$

nor to a vector of named hub masses, which boundary data need not determine.

### 87.2. Sharpness inside the same graph and capacity level

**Theorem 87.2 (Sharp deterministic pairwise exponent).** The exponent $1/(2m-1)$ in Theorem 87.1 cannot be increased, even with access to the complete symmetric response on every positive shift. Under uniform additive raw error at most $\epsilon$, its minimax $W_1$ error has order $\epsilon^{1/(2m-1)}$ for small $\epsilon$. The lower bound applies to adaptive or privately randomized symmetric queries. For $m\ge2$ the lower pairs can lie on one fixed total physical capacity level in the common fixed $m$-branch graph.

*Proof.* Let $p=2m-1$ and choose $\eta_*\in(u,v)$. For sufficiently small $s>0$ put

$$
 \eta_j(s)=\eta_*+(j-p/2)s,\quad 0\le j\le p,\qquad
 \sigma_s=\frac{A}{2^{p-1}}\sum_{j=0}^p(-1)^j\binom pj\delta_{\eta_j(s)}.
 \tag{87.10}
$$

Its positive and negative parts $\mu_s,\nu_s$ each have mass $A$ and exactly $m$ atoms. They are two physical models with the same $m$ hubs, cable lengths and normalized ground, each branch having strictly positive coefficients. Finite differences annihilate polynomials of degree below $p$, so their moments agree through degree $p-1=2m-2$. The partial-binomial identity $\sum_{j=0}^k(-1)^j\binom pj=(-1)^k\binom{p-1}k$ and (87.2) give exactly

$$
 W_1(\mu_s,\nu_s)=As.
 \tag{87.11}
$$

For $m\ge2$, each measure's first moment is exactly $A\eta_*$, by the even/odd binomial first-moment sums and the centred grid. Equation (87.9) is therefore the same constant $4+2\beta+2bA+A\eta_*$ for both models and for every $s$. For $m=1$ this extra invariance is not asserted.

For the uniform physical mean bound write

$$
 h(\eta,z)=F-\frac{2G^2}{\eta z^2+\gamma+2F}.
$$

Its $p$th derivative in $\eta$ is

$$
 \partial_\eta^ph=(-1)^{p+1}\frac{2p!G^2x^p}{(\eta x+\gamma+2F)^{p+1}}.
 \tag{87.12}
$$

Uniformly for $z>0$ and $\eta\in J$, $G\le1/b$ and the denominator is at least $\min(u,\gamma)(1+x)$. Thus this derivative is uniformly bounded. The iterated integral formula for the $p$th finite difference in (87.10) proves

$$
 \sup_{z>0}|S_{\mu_s}(z)-S_{\nu_s}(z)|\le K s^p.
$$

On the segment between these positive branch sums, the lead map satisfies

$$
 \left|\frac{\partial T}{\partial S}\right|
 =\frac{C^2T^2}{(V+S)^2}\le\beta^{-2},
$$

because $C\le1/\beta$, $T\le1/P$, $V+S\ge P$ and $P\ge1$. Consequently

$$
 \sup_{z>0}|T_{\mu_s}(z)-T_{\nu_s}(z)|\le K s^p.
 \tag{87.13}
$$

The alternative pair is fixed before any seed or queries. Its midpoint response on every positive shift is a common bounded-error oracle for errors of size $Ks^p/2$. All adaptive rules, with their private seeds coupled, then receive the same history. The loss triangle inequality and (87.11), taking $s$ proportional to $\epsilon^{1/p}$, give the lower bound. This also rules out any larger inverse exponent for the full positive-shift curve. Theorem 87.1 and minimum-distance fitting to the compact fixed-design image give the matching upper bound. $\square$

**Theorem 87.3 (Exact deterministic adaptive scalar count).** With $A,b,\beta,\gamma$ and $J$ known as above, exactly $2m-1$ symmetric scalar queries are necessary and sufficient for deterministic exact identification of every grouped measure in $\mathcal M_m$. Any $2m-1$ distinct positive shifts suffice. The lower count is for this class without giving the scalar $\mathcal E$ as an additional exact datum.

*Proof.* Sufficiency is Theorem 87.1 at zero error. For necessity restrict to the ordered, separated $m$-atom chart

$$
 u<\eta_1<\cdots<\eta_m<v,\qquad a_j>0,\qquad\sum a_j=A.
$$

It has dimension $m+(m-1)=2m-1$ and its points represent distinct measures. Each raw scalar at a fixed positive shift is analytic on this chart. Start with a connected analytic subchart in any nonempty open part. Along a common answer history the next query of a deterministic rule is fixed, irrespective of irregular dependence of the rule on other histories. Its restriction is either constant, losing no dimension, or nonconstant, in which case it has a regular local level subchart of codimension one. Keep such a subchart and freeze that answer. Fewer than $2m-1$ steps leave a positive-dimensional common-transcript subchart, hence two distinct measures with identical transcripts. Early stopping can be padded. No randomized exact-identification dimension theorem is inferred. $\square$

The equal-capacity hard pair in Theorem 87.2 strengthens the noise lower bound. It does not assert that the dimension count in Theorem 87.3 stays unchanged if a new exact capacity datum is supplied.

### 87.3. Gaussian measurement noise and sequential policies

**Theorem 87.4 (Minimax Wasserstein risk for Gaussian scalar readings).** Suppose each selected symmetric reading is

$$
 Y_i=T_\mu(z_i)+\sigma\xi_i,\qquad\xi_i\stackrel{\mathrm{iid}}\sim N(0,1),
 \tag{87.14}
$$

where the fixed variance $\sigma^2>0$ is known, shifts may be selected adaptively with a private independent seed, and there are at most $N$ readings. With all physical class constants and $m$ fixed, the minimax expected $W_1$ risk satisfies

$$
 \inf_{\text{policies, estimators}}\sup_{\mu\in\mathcal M_m}
 \mathbb E_\mu W_1(\widehat\mu,\mu)
 \asymp \left(\frac{\sigma}{\sqrt N}\right)^{1/(2m-1)}
 \asymp N^{-1/(4m-2)}\qquad(N\longrightarrow\infty).
 \tag{87.15}
$$

The constants may depend on the fixed class, $m$ and the chosen upper-bound design. For $m\ge2$ the lower bound remains valid when restricting to the fixed capacity level through any interior $\eta_*$ in Theorem 87.2.

*Proof.* For an upper bound distribute the $N$ queries as evenly as possible among any fixed $2m-1$ distinct shifts and form their sample means. For $N$ sufficiently large their vector error $e$ has $\mathbb E\|e\|^2\le K\sigma^2/N$. The space $\mathcal M_m$ is compact, as the image of the compact nonnegative weight simplex of mass $A$ times $J^m$. Its raw design image is compact. Choose a measurable minimum-distance fit, or select the first member of a countable dense physical list whose residual is within $\sigma/N$ of the measurable infimum of that list's residuals. Then the fitted and true mean vectors differ by at most $2\|e\|+\sigma/N$. Theorem 87.1 and Jensen's inequality give expected loss at most $K(\sigma/\sqrt N)^{1/(2m-1)}$.

For the lower bound take the single pair (87.10), chosen before drawing the private seed. Include that seed and the selected shifts in the transcript. At the same numerical history the next-shift selection rule has the same kernel under both models. Conditional on the shift, the Gaussian means differ by at most $Ks^p$ uniformly over all positive shifts by (87.13), while the variances agree. Thus the per-reading conditional Gaussian KL is at most $K^2s^{2p}/(2\sigma^2)$. The seed and common selection kernels contribute zero KL. The chain rule gives

$$
 \operatorname{KL}(P_{\mu_s}^{(N)}\Vert P_{\nu_s}^{(N)})
 \le\frac{NK^2s^{2p}}{2\sigma^2}.
 \tag{87.16}
$$

Policies stopped within budget may be padded. Set $s=c(\sigma/\sqrt N)^{1/p}$ with $c>0$ small enough. The KL bound is a fixed small constant, so Pinsker's inequality and the two-point testing/loss bound force minimax expected loss at least a positive constant times $W_1(\mu_s,\nu_s)=As$. The same pair has the exact fixed capacity when $m\ge2$. This proves (87.15) for every measurable randomized adaptive policy. $\square$

### 87.4. Established overlap, attribution and exact replay

Y. Wu and P. Yang, *Optimal estimation of Gaussian mixtures via denoised method of moments*, [arXiv:1807.07237v2](https://arxiv.org/abs/1807.07237v2), Proposition 1 and Remark 1, p. 14, already give the $1/(2m-1)$ moment-to-$W_1$ comparison for two $m$-atomic probability measures and its sharpness by moment matching. The sign-polynomial proof in (87.7)–(87.8) is included to make that established ingredient explicit in the present normalization. Their Theorem 1, p. 6, and Proposition 7, p. 24, give the matching $N^{-1/(4m-2)}$ rate for iid samples from a Gaussian location mixture with known component variance; the unknown-component-variance case has a different rate. Their Theorem 2 concerns adaptation to cluster separation, rather than adaptive choice of physical measurement shifts.

Here the observations (87.14) are additive Gaussian errors on chosen heat-transfer means, not iid samples from $\mu/A$ convolved with a Gaussian. The new work verified for this section is the exact physical Stieltjes reduction, uniform control from any $2m-1$ distinct physical samples, the common-geometry and fixed-capacity hard pair, the deterministic exact query count, and the same-history KL argument against sequential policies. The abstract exponent and the general moment-matching mechanism have the stated external antecedents. This is a repository-derived transfer to the calibrated model, with no outside original-priority, arbitrary-load-capacity, or Lean/kernel claim.

The proof and original exact finite-difference replay were supplied by the requesting research line on 11 December 2026. The present ordinary Codex audit independently checked all quantified steps and centred the lower pair to keep one capacity level fixed as $s$ varies. The supplied Pro review of the two-port argument did not cover this section, its exact counts or its Gaussian lower bound. No broader independent-model consensus is asserted.

The [ordinary exact replay](../../../replay/passive-length-87/check_exact.py), run with `python3 -B replay/passive-length-87/check_exact.py` and SymPy 1.14, retains the supplied $m=1,\ldots,5$ exact rational moment, Wasserstein and Stieltjes-gap checks. Independent additions check numerator interpolation and the triangular moment recurrence, sign polynomials including zero CDF gaps, centred equal-capacity pairs, the physical response identities, and exact ranks $1,3,5,7$ at actual heat shifts for separated count charts. Original inputs are preserved with it. Finite checks illustrate the ordinary proofs; the uniform, minimax and adaptive quantifiers rest on the written arguments.

## 追加锚（本行以下为增补区）

## 88. Boundary heat, copy multiplicities, and visible passive order

This section continues the same finite passive cable graph and physical total-current convention. It distinguishes the canonical grouped boundary data from the complete spectrum of a physical realization. The unequal-half grouped classification used below is precisely the dependency on Theorem 86.1; the operator decomposition, spectral example, and finite-load rank proof do not require that inverse theorem. These are ordinary analytic proofs supplied as Theory reference input; Lean formalization remains open. No existing statement or source byte is changed.

**Lemma 88.1 (Conductive form domains and a finite positive-time heat trace).**

Take finitely many finite cables $e=[0,l_e]$, with real conductivity and density satisfying $0<\kappa_{e,-}\le\kappa_e\le\kappa_{e,+}<\infty$ and $0<\rho_{e,-}\le\rho_e\le\rho_{e,+}<\infty$. Include one coordinate for each physical atom of mass $m_v>0$, and no coordinate for a massless vertex. Shared exterior junction and tip atoms are counted once. Thus

$$
 H=\bigoplus_e L^2((0,l_e),\rho_e\,dy)\ \oplus\!\bigoplus_{v:m_v>0}\!\mathbb C_{m_v},
 \qquad
 \|u\|_H^2=\sum_e\int_0^{l_e}\rho_e|u_e|^2\,dy+\sum_{v:m_v>0}m_v|u_v|^2.
 \tag{88.1}
$$

The form domain $V$ consists of edgewise $H^1$ functions and the atomic coordinates, with all cable traces at an ideal junction equal to one common temperature. If that junction has positive mass, the common trace equals its atomic coordinate. A massless hub still has this common trace. A finite lumped conductance $c_{vw}>0$ contributes $c_{vw}|u_v-u_w|^2$ and imposes no equality of temperatures. Purely lumped internal nodes have their own positive-mass coordinates. With nonnegative finite grounds $g_v$, including grounds at massless cable vertices, set

$$
 q[u]=\sum_e\int_0^{l_e}\kappa_e|u'_e|^2\,dy
       +\sum_v g_v|u_v|^2+\sum_{vw\text{ finite conductance}}c_{vw}|u_v-u_w|^2,
 \qquad D(q)=V.
 \tag{88.2}
$$

This is a densely defined closed nonnegative form and defines a self-adjoint generator $L\ge0$. It has compact resolvent. If $N_a$ is the number of positive-mass atoms, $N_e$ the number of cables, and $d_e=\kappa_{e,-}/\rho_{e,+}$, then, for every $t>0$,

$$
 \operatorname{Tr}e^{-tL}
 \le N_a+\sum_e\sum_{n=0}^{\infty}
        \exp\!\left[-t d_e\left(\frac{\pi n}{l_e}\right)^2\right]
 \le N_a+N_e+\sum_e\frac{l_e}{2\sqrt{\pi d_e t}}<\infty.
 \tag{88.3}
$$

*Proof.* The norm $(q[u]+\|u\|_H^2)^{1/2}$ is equivalent on $V$ to the product of the cable $H^1$ norms and the finite atomic norms. All trace constraints are closed in that product norm; all the remaining finite energy terms are continuous in it. This proves closure. To prove density in $H$, approximate the edge $L^2$ data by smooth functions, prescribe the desired finitely many atomic values, and lift their required endpoint and hub traces in intervals of arbitrarily small length. Those lifts have arbitrarily small $L^2$ norm; density does not require their energies to remain bounded. Internal finite conductances impose no additional trace constraint. Compactness follows from the compact interval $H^1\hookrightarrow L^2$ embeddings and the finite atomic summand.

For the quantitative bound, enlarge $V$ to the unconstrained product of cable $H^1$ domains and atomic spaces, discard all ground and lumped-conductance terms, and put the zero form on its atomic summand. The resulting direct sum has Neumann cable generators and $N_a$ zero eigenvalues. Domain inclusion and form domination give the min-max comparison with $L$. On cable $e$, the Rayleigh quotient is bounded below by $d_e\int|u'|^2/\int|u|^2$, so its $n$th Neumann eigenvalue is at least $d_e(\pi n/l_e)^2$, starting at $n=0$. Finally, $\sum_{n\ge1}e^{-a n^2}\le\int_0^{\infty}e^{-a r^2}\,dr$. This proves (88.3); compact resolvent alone would not have supplied that heat-trace assertion. Anchoring every connected component by a positive ground gives strict positivity; the nonnegative version already suffices for all positive-shift statements below.

**Proposition 88.2 (Exact positive-time and positive-shift boundary data are equivalent).**

Assume the two tip atoms have positive masses. Let $r_i$ be the total-current Riesz vector: its only nonzero coordinate is $1/m_i$ at tip $i$, so $\langle r_i,u\rangle_H=u_i$. For unit tip masses write $r_i=e_i$. Define the physical impulse heat matrix and raw impedance by

$$
 H_{ij}(t)=\langle r_i,e^{-tL}r_j\rangle_H,\qquad
 T_{ij}(s)=\langle r_i,(L+s)^{-1}r_j\rangle_H,
 \qquad t,s>0.
 \tag{88.4}
$$

For two models with the same observation convention, equality of their full matrices $H$ on any nonempty open interval in $(0,\infty)$ is equivalent to equality of $T$ on any nonempty open interval in $(0,\infty)$, and either equality implies equality for every positive time and every positive shift. The earlier notation $T(z)$ means $T(s)$ at $s=z^2$.

*Proof.* The spectral theorem defines each entry of $H(t)$ holomorphically for $\Re t>0$. On every compact positive-time band, the bounds on $\lambda^n e^{-t\lambda}$ justify differentiation under its finite spectral measure. Hence equality on an open real time interval extends throughout that half-plane and in particular to all $t>0$. The norm-convergent resolvent identity gives

$$
 T_{ij}(s)=\int_0^{\infty}e^{-st}H_{ij}(t)\,dt,\qquad s>0.
 \tag{88.5}
$$

Conversely, a resolvent entry is holomorphic for $\Re s>0$. Equality on an open positive-shift interval therefore extends first to that half-plane, before applying uniqueness of the Laplace transform. The heat entries are bounded and continuous for $t\ge0$, so this uniqueness gives equality for every $t>0$, not just almost everywhere. Neither $r_i\in V$ nor observation of invisible eigenvectors is required. These are equivalences for exact data, with no assertion of stable analytic continuation from noisy data.

Under the physical geometry and canonical passive-load hypotheses of Theorem 86.1, the common exact heat data therefore identify exactly its distinct oriented triples $(b,c,\ell)$ and grouped weights $A_{b,c,\ell}$. Indeed apply (88.5) and then that theorem; its converse returns the heat data by the preceding uniqueness argument. This unequal-half inverse conclusion depends on §86, not on the equal-half result at the reviewed §84 pin. The proof above establishes the time/shift equivalence itself without any inverse-classification assumption.

**Theorem 88.3 (An onto weighted copy unitary on the entire form domains).**

Fix a normalized physical branch realization $g$, including its oriented cable coefficients, lengths, internal vertices, positive internal masses, grounds, finite conductances, and the precise placement of every attachment. Its ambient space is

$$
 H_g=L^2((0,b_g),\rho_g^-dy)\oplus L^2((0,c_g),\rho_g^+dy)
       \oplus\!\bigoplus_{v\text{ internal}:m_v>0}\mathbb C_{m_v}.
$$

Let $V_g$ impose edgewise $H^1$ regularity and the internal ideal-junction constraints of Lemma 88.1, with the exterior endpoint traces free, and let $q_g$ be its normalized form. Write $\Gamma_g:V_g\to\mathbb C^2$ for those two traces. Define

$$
 V_g^D=\ker\Gamma_g,\qquad L_g^D\text{ as the operator of }q_g|_{V_g^D}\text{ on }H_g.
 \tag{88.6}
$$

There are no extra independent atomic coordinates at these two endpoints; their shared physical atoms belong to the exterior once. A zero-mass hub is a trace, not an additional coordinate. In particular $V_g^D$ is dense in $H_g$.

Suppose group $g$ has $n_g$ copies with weights $a_{gj}>0$. A copy has Hilbert norm $a_{gj}\|\cdot\|_{H_g}^2$ and form $a_{gj}q_g$: every branch-owned conductivity, distributed density, atomic mass, ground, and finite internal conductance is scaled by this same factor. Copies have no shared internal atoms or inter-copy conductances. They meet the same two exterior junctions by equality of endpoint traces, without separate finite contact resistances. For a fixed exterior space, form, and trace map $(H_{\rm ext},V_{\rm ext},q_{\rm ext},\gamma_{\rm ext})$, the full domain is exactly

$$
 \begin{aligned}
 H_{\rm full}&=H_{\rm ext}\oplus\bigoplus_{g,j}a_{gj}H_g,\\
 V_{\rm full}&=\{(u,(f_{gj})):\ u\in V_{\rm ext},\ f_{gj}\in V_g,
                 \ \Gamma_g f_{gj}=\gamma_{\rm ext}u\text{ for every }g,j\},\\
 q_{\rm full}[u,f]&=q_{\rm ext}[u]+\sum_{g,j}a_{gj}q_g[f_{gj}].
 \end{aligned}
 \tag{88.7}
$$

Here $aH_g$ denotes the same vector space with inner product multiplied by $a$. Let $A_g=\sum_j a_{gj}$ and form the grouped system by retaining one branch $g$ of weight $A_g$, with the exterior unchanged. There is a unitary $U$ from the full ambient space onto

$$
 H_{\rm grouped}\oplus\bigoplus_g H_g^{\oplus(n_g-1)}
$$

that fixes the exterior, maps $V_{\rm full}$ onto $V_{\rm grouped}\oplus\bigoplus_g(V_g^D)^{\oplus(n_g-1)}$, and satisfies

$$
 UL_{\rm full}U^{-1}
   =L_{\rm grouped}\ \oplus\!\bigoplus_g (L_g^D)^{\oplus(n_g-1)}.
 \tag{88.8}
$$

*Proof.* Treat a group at a time and temporarily omit $g$. On $\mathbb C^n$ use $\langle x,y\rangle_a=\sum_j a_j\overline{x_j}y_j$. Choose an orthonormal basis $e_\alpha$, $1\le\alpha\le n-1$, of $\{x:\sum_j a_jx_j=0\}$. On all of $\bigoplus_j a_jH_g$ define

$$
 \bar f=\frac{1}{A}\sum_j a_jf_j,\qquad
 w_\alpha=\sum_j a_j\overline{e_{\alpha j}}f_j,
 \qquad
 f_j=\bar f+\sum_{\alpha=1}^{n-1}e_{\alpha j}w_\alpha.
 \tag{88.9}
$$

The displayed inverse is defined for arbitrary $\bar f\in H_g$ and $w_\alpha\in H_g$. The weighted orthogonal-basis identity gives

$$
 \sum_j a_j\|f_j\|_{H_g}^2
       =A\|\bar f\|_{H_g}^2+\sum_\alpha\|w_\alpha\|_{H_g}^2,
 \qquad
 \sum_j a_jq_g[f_j]=Aq_g[\bar f]+\sum_\alpha q_g[w_\alpha].
 \tag{88.10}
$$

The first identity proves an onto ambient Hilbert isometry, with the average in $AH_g$, rather than an unweighted average channel. The second follows from the same polarized identity applied to each cable gradient, ground value, and finite-conductance difference.

For a full-domain vector all $\Gamma_gf_j$ equal $\gamma_{\rm ext}u$. Thus $\Gamma_g\bar f=\gamma_{\rm ext}u$ and $\Gamma_gw_\alpha=0$. Conversely, any grouped-domain average and arbitrary $w_\alpha\in V_g^D$ reconstruct by (88.9) full-domain copies with exactly the required common endpoint traces and internal constraints. This proves both domain inclusions. Extend by the identity on the exterior and apply the construction to every group. The forms, including their entire domains, now agree under $U$. The representation theorem for closed forms proves (88.8); no assertion about differential expressions alone is being used.

**Corollary 88.4 (Exact spectral multiplicities and boundary-invisible summands).**

For every numerical eigenvalue $\lambda$, denote its multiplicity in a specified operator by $m(\lambda;\cdot)$, assigning zero when it is absent. Under Theorem 88.3,

$$
 \begin{aligned}
 m(\lambda;L_{\rm full})
  &=m(\lambda;L_{\rm grouped})
       +\sum_g(n_g-1)m(\lambda;L_g^D),\\
 \operatorname{Tr}e^{-tL_{\rm full}}
  &=\operatorname{Tr}e^{-tL_{\rm grouped}}
       +\sum_g(n_g-1)\operatorname{Tr}e^{-tL_g^D},\qquad t>0.
 \end{aligned}
 \tag{88.11}
$$

Every boundary vector maps to $(r_i,0)$, so all compressed bounded spectral functions agree with those of the grouped system. In particular the entire physical boundary heat and resolvent matrices are unchanged. The physical total capacity is $C_{\rm ext}+\sum_g A_gC_g$, where $C_g$ includes all normalized cable and internal atomic capacities. For two systems with this same grouped physical operator, their complete spectral multisets coincide if and only if their added Dirichlet multisets coincide at every $\lambda$, with the multiplicities in (88.11).

*Proof.* These are direct consequences of (88.8), the spectral theorem, and the finite trace bound (88.3). The dimension of the specified boundary-invisible deviation eigenspace is exactly $\sum_g(n_g-1)m(\lambda;L_g^D)$. This need not be the whole boundary-invisible eigenspace: the grouped operator can itself have invisible eigenvectors, and grouped or other Dirichlet eigenvalues may coincide at the same $\lambda$. Formula (88.11) adds those occurrences rather than assuming spectral disjointness. Likewise, the number of extra operator copies is $n_g-1$, even when a normalized Dirichlet eigenvalue has multiplicity greater than one.

**Theorem 88.5 (A physical pair with identical full spectrum and boundary heat).**

Use two leads of length $\beta=1/3$ and conductivity and density one, and four exterior atoms $p_L,p_R,v_L,v_R$, each of mass and ground one. A normalized branch $(b,c,\gamma)$ has two cables of lengths $b,c$, conductivity and density one, meeting at a massless hub with Robin ground $\gamma$. Take

$$
 P=(1,2,3),\qquad Q=(2,1,3),\qquad X=(3,1,5).
$$

A branch of weight $a$ scales both cable coefficients and its ground by $a$. Define the two physical models by the following actual copies:

| Model | $P$ weights | $Q$ weights | $X$ weights |
| --- | --- | --- | --- |
| $\mathcal G_1$ | $1/2,1/2$ | $4$ | $2$ |
| $\mathcal G_2$ | $1$ | $2,2$ | $2$ |

They are not isomorphic as metric/material graphs, even allowing exchange of the two terminals. Nevertheless they have identical full boundary heat matrices for every $t>0$, identical complete spectral multisets with all multiplicities, identical finite heat traces, and physical total capacity $83/3$.

The common boundary data are explicitly as follows. For $s=z^2>0$, put $F_d=z\coth(dz)$, $G_d=z\operatorname{csch}(dz)$, and

$$
 \begin{aligned}
 B(b,c,\gamma;s)
  &=\begin{pmatrix}F_b&0\\0&F_c\end{pmatrix}
       -\frac{1}{\gamma+F_b+F_c}
        \begin{pmatrix}G_b^2&G_bG_c\\G_bG_c&G_c^2\end{pmatrix},\\
 S(s)&=B(1,2,3;s)+4B(2,1,3;s)+2B(3,1,5;s),\\
 V(s)&=1+s+F_{1/3},\qquad C(s)=G_{1/3},\\
 T_1(s)&=T_2(s)=\left[V(s)I-C(s)^2\big(V(s)I+S(s)\big)^{-1}\right]^{-1}.
 \end{aligned}
 \tag{88.12}
$$

The common $H(t)$ is the unique bounded continuous matrix whose Laplace transform is (88.12). Thus these are the full physical transfer data, not a scalar surrogate or a finite list of matched samples.

The actual extra continuous spectrum is also explicit. Let $D$ be $-d^2/dy^2$ on $(0,3)$, with $u(0)=u(3)=0$, continuous $u$ at $y=1$, and

$$
 u'(1+)-u'(1-)=3u(1).
$$

Its eigenvalues are the simple positive numbers $k^2$ satisfying

$$
 k\sin(3k)+3\sin k\sin(2k)=0,\qquad k>0.
 \tag{88.13}
$$

There is no eigenvalue at zero: the normalized characteristic $\sin(3k)/k+3\sin k\sin(2k)/k^2$ has limit $9$ there. In particular every $(n\pi)^2$, $n\ge1$, occurs once in $D$, alongside the other positive roots of (88.13). With $L_G$ the single grouped graph of weights $(1,4,2)$,

$$
 \operatorname{Spec}_{\rm mult}(L_1)
   =\operatorname{Spec}_{\rm mult}(L_2)
   =\operatorname{Spec}_{\rm mult}(L_G)\uplus\operatorname{Spec}_{\rm mult}(D),
 \qquad
 m(\lambda;L_i)=m(\lambda;L_G)+\mathbf1_{\{\lambda\in\operatorname{Spec}(D)\}}.
 \tag{88.14}
$$

For an entirely explicit specification of the common grouped spectrum, use its seven vertices $p_L,p_R,v_L,v_R,h_P,h_Q,h_X$ and eight cables. The two leads have lengths $1/3$ and weight one; the $P,Q,X$ cable pairs have lengths $(1,2),(2,1),(3,1)$ and weights $1,4,2$, respectively. Orient every cable from its first listed endpoint to its second. For each edge $e:v\to w$, with length $l$ and weight $a$, introduce the initial derivative $d_e$. At $\lambda=k^2$, its matching equations are

$$
 \begin{aligned}
 u_w&=\cos(kl)u_v+\frac{\sin(kl)}{k}d_e,\\
 j_{e,v}&=-a d_e,\qquad
 j_{e,w}=a\big[-k\sin(kl)u_v+\cos(kl)d_e\big],\\
 0&=\sum_{e\ni v}j_{e,v}+(g_v-\lambda m_v)u_v.
 \end{aligned}
 \tag{88.15}
$$

The four exterior pairs are $(m_v,g_v)=(1,1)$; the hub pairs are $(0,3),(0,12),(0,10)$. Thus (88.15) is a specified $15$-unknown entire matching system (seven temperatures and eight derivatives). The grouped eigenvalues are exactly the positive $\lambda$ where it has a nonzero solution, with multiplicity equal to its kernel dimension. This specification includes cable resonances and loses no modes through a Schur denominator. Equivalently, form the seven-vertex matrix $J_G(k)$ by adding each cable block $ak\left(\begin{smallmatrix}\cot(kl)&-\csc(kl)\\-\csc(kl)&\cot(kl)\end{smallmatrix}\right)$ and the vertex diagonal $g_v-k^2m_v$. An entire characteristic, interpreted by removing its apparent cable poles, is

$$
 \Delta_G(k^2)=
 \left(\frac{\sin(k/3)}k\right)^2
 \left(\frac{\sin k}k\right)^3
 \left(\frac{\sin(2k)}k\right)^2
 \frac{\sin(3k)}k\det J_G(k).
 \tag{88.16}
$$

At every zero, use the full matching system (88.15) for the multiplicity. Equations (88.13)–(88.16) specify the continuous spectrum and its addition rule independently of a Galerkin replay.

*Proof.* Hub elimination gives $B$, and elimination of the two junctions gives (88.12), with all inverses justified by positive-shift form positivity. Both models have grouped weights $(1,4,2)$. Theorem 88.3 gives $L_1\simeq L_G\oplus L_P^D$ and $L_2\simeq L_G\oplus L_Q^D$, with the tip vectors in the first summand. Reflection $y\mapsto3-y$ maps the entire normalized $P$ realization to $Q$ and is a unitary between their Dirichlet spaces, forms, and domains. Composing the two copy unitaries with this reflection gives a unitary between $L_1$ and $L_2$ that fixes both tip vectors. This proves the all-time and complete-spectrum assertions, including coincidences.

For (88.13), propagate the initial state $(u(0),u'(0))=(0,1)$ across the length-one cable, the jump matrix $\left(\begin{smallmatrix}1&0\\3&1\end{smallmatrix}\right)$, and the length-two cable. Its final value is $\sin(3k)/k+3\sin k\sin(2k)/k^2$. A Dirichlet eigenfunction has nonzero initial derivative, and the scalar shooting solution is unique; each eigenspace is one-dimensional. Positivity excludes $k=0$. Formula (88.15) follows from $u_e(y)=u_v\cos(ky)+d_e\sin(ky)/k$ and the physical conormal signs. Its kernel is in bijection with the eigenspace for every $k$, including $\sin(kl)=0$. Eliminating the eight derivatives when their sine factors are nonzero gives (88.16), up to a constant nonzero sign; the original entire matching determinant removes all apparent poles.

The capacity is

$$
 4+\frac23+1(1+2)+4(2+1)+2(3+1)=\frac{83}{3}.
$$

For physical nonisomorphism, the junctions are the degree-five vertices with the two terminal leads. The unique hidden path of total length four is $X$. Its marked grounded hub lies at distances $(3,1)$ from the ordered junctions. A junction exchange would require the absent reflected path $(1,3,5)$, so it cannot be a metric/material isomorphism. With junctions fixed, the counts of oriented $P,Q,X$ paths are $(2,1,1)$ and $(1,2,1)$, respectively, which also forbids an isomorphism. This obstruction already works at the level of marked lengths and does not rely on a comparison of abstract Hilbert spaces.

One can instead give every normalized hub mass one, retaining the same grounds and copy weights. The same proof then gives positive hub masses, capacity $104/3$, the load $s+\gamma$ in (88.12), and the extra Dirichlet equation $k\sin(3k)+(3-k^2)\sin k\sin(2k)=0$. Both the hub coordinate and its mass are reflected. The massless and positive-mass examples each compare two actual physical models within that chosen realization.

**Proposition 88.6 (Visible passive poles are precisely an internal Krylov rank).**

For a finite internal lumped attachment to one hub, let $M>0$ be its internal mass matrix, $K>0$ its stiffness block with the hub clamped, and $b$ the hub coupling vector. Write the full shifted block as $\left(\begin{smallmatrix}\eta s+d&-b^*\\-b&K+sM\end{smallmatrix}\right)$, with $\eta\ge0$, and set

$$
 A=M^{-1/2}KM^{-1/2}>0,\qquad v=M^{-1/2}b,\qquad
 \ell(s)=\eta s+d-\langle v,(s+A)^{-1}v\rangle.
 \tag{88.17}
$$

The assumption $K>0$ holds, for example, if every internal conductance component is connected to the clamped hub or to a positive ground. To be in the canonical positive-ground load class also require $\gamma=\ell(0)>0$. Let $P_\lambda$ be the spectral projections of $A$ and let $k$ be the number of distinct eigenvalues $\lambda>0$ with $P_\lambda v\ne0$. Then

$$
 \begin{aligned}
 \ell(s)&=\eta s+\gamma+
   \sum_{\lambda:P_\lambda v\ne0}\frac{c_\lambda s}{s+\lambda},
       &c_\lambda&=\frac{\|P_\lambda v\|^2}{\lambda}>0,\\
 k&=\dim\mathcal K(A,v),
       &\mathcal K(A,v)&=\operatorname{span}\{v,Av,A^2v,\ldots\}.
 \end{aligned}
 \tag{88.18}
$$

The distinct poles are at $s=-\lambda$, not at positive shifts. The moment Hankel sections $H_{ij}=\langle v,A^{i+j}v\rangle$, $0\le i<p$, $0\le j<q$, have rank $k$ whenever $p,q\ge k$. Square sections are positive semidefinite; the leading $k$ by $k$ section is positive definite for $k>0$, and all larger square sections are singular. If the internal dimension is $m$, the clamped internal subspace invisible to the hub has dimension $m-k$ and is reducing for $A$.

*Proof.* The spectral expansion gives $\langle v,A^rv\rangle=\sum_\lambda\lambda^r\|P_\lambda v\|^2$ and the Schur expansion in (88.17). Subtract its value at zero to obtain the first line of (88.18). The vectors $P_\lambda v$ for visible $\lambda$ are mutually orthogonal and nonzero. The first $k$ powers $A^jv$ span them by the invertible Vandermonde matrix on the $k$ distinct eigenvalues, proving the dimension formula, including eigenvalues of repeated multiplicity. The Hankel factorization is $V_p\operatorname{diag}(\|P_\lambda v\|^2)V_q^T$, where $(V_p)_{i\lambda}=\lambda^i$. Equivalently a square section is the Gram matrix of the corresponding Krylov vectors. This proves all rank and definiteness statements. When $k=0$, $v=0$ and every section is zero.

The cyclic space is $A$-invariant, and self-adjointness makes its orthogonal complement invariant as well. That complement has zero hub coupling and dimension $m-k$. These statements concern the finite internal attachment, not the cyclic space of the entire cable generator. Consequently a bound on the number of canonical visible poles is exactly a bound on this internal Krylov rank. Identifying that budget does not by itself prove a length-recovery exponent or a new threshold theorem.

**Proposition 88.7 (Isoadmittant physical loads can carry arbitrarily many extra eigenvalues).**

For every integer $n\ge1$, take a hub of mass and ground one, and $n$ leaves. Each leaf has mass $1/n$, ground $1/n$, and a finite conductance $3/n$ to the hub. All these physical parameters are strictly positive. The hub load, total capacity, and hub impulse heat are independent of $n$, but the complete spectrum is not:

$$
 \begin{aligned}
 \ell_n(s)&=s+4-\frac9{s+4},\qquad C_n=2,\qquad k_n=1,\\
 T_{hh,n}(s)&=\frac1{\ell_n(s)}
     =\frac12\left(\frac1{s+1}+\frac1{s+7}\right),\\
 H_{hh,n}(t)&=\frac12(e^{-t}+e^{-7t}),\\
 \operatorname{Spec}_{\rm mult}(L_n)&=\{1,7\}\uplus\{4\}^{\uplus(n-1)},\\
 \operatorname{Tr}e^{-tL_n}&=e^{-t}+e^{-7t}+(n-1)e^{-4t}.
 \end{aligned}
 \tag{88.19}
$$

*Proof.* The clamped internal blocks and coupling are $M=I_n/n$, $K=4I_n/n$, $b=3\mathbf1/n$. Hence $A=4I_n$, $v=3\mathbf1/\sqrt n$, and $\|v\|^2=9$, so elimination gives the first line of (88.19) and visible rank one. In the mass-normalized full space, the hub and the normalized constant leaf vector have matrix $\left(\begin{smallmatrix}4&-3\\-3&4\end{smallmatrix}\right)$, with eigenvalues $1,7$ and equal squared hub weights $1/2$. The orthogonal leaf complement has dimension $n-1$ and matrix $4I$. This proves the spectral and boundary formulas exactly. The static effective ground is $\ell_n(0)=7/4>0$, and the total capacity is $1+n/n=2$.

In particular $n=1$ and $n=2$ have the same physical boundary heat and capacity, while their total heat traces differ by exactly $e^{-4t}$. Attaching either load to the same cable hub leaves all exterior boundary transfers identical and adds the same $n-1$ uncoupled eigenvalues $4$; their zero-mean leaf modes have zero hub temperature. This is a delimiter on the fixed-realization hypothesis, not an extension of it: grouping arbitrary isoadmittant internal networks may discard genuine internal spectral multiplicity. Theorem 88.3 groups copies of a specified normalized realization; it does not infer that realization from $\ell$.

### 88.8. Sources, proof scope, and exact finite replay

The author inputs are `cable-length/boundary-and-dark-spectrum.txt` and `boundary-spectrum-review/form-domain-clarification.txt` in the persistent research directory `finite-petz-breadth-dec11`. Codex synthesized this append on 11 December 2026 from those proofs and the conclusion fields of the independent architecture, GPT Pro oracle, and tests returns. The reviews shared Theory pin `38099afa641af9bd3919fc3a08e6e0b467909298`, whose continuation-I snapshot ends at §84. The locally pinned published continuation subsequently ends at §85, at `a735a947e4fb2beb47b57d7f437612dea5886486`; §§86–87 are the preceding delivery line. The only unequal-half classification dependency in this append is explicitly on Theorem 86.1. Its source review does not amount to a proof of that theorem here.

The published [portable exact replay](../../../replay/passive-length-88/check_exact.py) runs byte-identical copies of the two supplied scripts in an isolated disposable directory. Original proofs, audit, and draft are retained with their hashes in that replay bundle. The implementation-owned directory `boundary-spectrum-review/implementation88-replay` preserves a byte-identical copy of the independent `tests_dark_replay.py` (SHA-256 `c817d2c42a0b641ee5b9f4c57ab60622004e648c661f09c23265ea0cdb15f359`). Running `python3 -B tests_dark_replay.py` from that evidence directory reproduces 82 exact assertions with Python 3.12 and SymPy 1.14. It checks the consistent cable integral mass and stiffness on a conforming piecewise-linear subspace, onto finite splitting matrices, complete 16-dimensional generalized characteristic polynomials, full boundary transfer matrices at three rational shifts, seven boundary heat Taylor coefficients, unequal positive weights, positive hub mass, and a negative check with an unscaled copy ground. The simultaneous exact mass and energy congruences fixing the physical sources establish all-time finite-system equality; the sampled shifts alone are not such a certificate. The Galerkin source injection is its mass-matrix Riesz vector, as required for total current.

The separate implementation-owned `independent_physical_check.py` recomputes the positive leaves directly from masses, grounds and conductance edges for $n=1,2,3,7$, including their complete characteristic polynomials and exact hub resolvents. It also checks the actual hyperbolic cable boundary matrices at $s=1$ and derives the reflected continuous Dirichlet shooting characteristic. This independently supports use of (88.19) as the fixed-realization limitation. All-$n$ and continuous conclusions rest on the analytic proofs above. Finite Galerkin spectra are not substituted for the continuous spectra (88.13)–(88.16). This is repository-derived mathematics; no external original-problem priority, Lean/kernel certification, publication, or additional model consensus is asserted.

## 追加锚（本行以下为增补区）

## 89. Fixed DC calibration and a zero-ground reference

This section continues the calibrated Robin-reference geometry of §85. It uses the single-branch symmetric observation and notation (85.3)–(85.5), with known $a,\beta,b_0$ and reference load $L_0=\gamma_0$. The two results below have different candidate-ground hypotheses.

**Theorem 89.1 (Fixed positive DC ground gives linear two-shift length recovery).** Fix $\gamma_0>0$ and require every candidate to satisfy

$$
 L(x)=\gamma_0+\eta x+\sum_j c_jx/(x+\lambda_j),\qquad
 \eta\ge0,\quad c_j,\lambda_j>0,
$$

with any finite number of terms, without coefficient compactness or a pole-count bound. At any two fixed distinct positive symmetric shifts, all sufficiently nearby lengths satisfy $|b-b_0|\le C\delta$, for sufficiently small maximum raw discrepancy $\delta$. The constants are independent of the number, positions and residues of the passive poles. Two is the exact deterministic scalar count for distinguishing the reference length in a two-sided neighbourhood when hub mass may open. The exponent one is sharp even with the full positive-shift symmetric curve. Anchored Gaussian testing at fixed known positive variance has cost $\Theta(\sigma^2r^{-2})$ to a fixed target error, with the lower bound against randomized adaptive symmetric policies.

*Proof.* Order the two physical squared shifts as $0<x_0<x_1$ and set $s=b_0-b$. Uniform local raw-to-load inversion (85.5) applies at the same candidate length and gives $|L(x_i)-H_s(x_i)|\le C\delta$. At these fixed shifts,

$$
 H_s(x)=\gamma_0+s(2x-\gamma_0^2/2)+O(s^2),
$$

with a uniform remainder. If $s<0$, then $H_s(x_1)-H_s(x_0)=2s(x_1-x_0)+O(s^2)\le-c|s|$, whereas $L$ is nondecreasing. This forces $\delta\ge c'|s|$. If $s>0$, the candidate ratio

$$
 R_L(x)=\frac{L(x)-\gamma_0}{x}
 =\eta+\sum_j\frac{c_j}{x+\lambda_j}
$$

is nonincreasing. The target ratio instead satisfies

$$
 \frac{H_s(x_1)-\gamma_0}{x_1}-\frac{H_s(x_0)-\gamma_0}{x_0}
 =\frac{s\gamma_0^2}{2}\left(\frac1{x_0}-\frac1{x_1}\right)+O(s^2)\ge cs.
$$

The two ratio errors are bounded by $C\delta/x_i$, giving the other sign of the linear bound. The strict positivity of $\gamma_0$ is essential here.

For one fixed query at $x>0$, if $2x-\gamma_0^2/2\ne0$, choose the sign of a small nonzero $s$ making $H_s(x)>\gamma_0$. Then the affine load $L=\gamma_0+\eta x$ with $\eta=[H_s(x)-\gamma_0]/x>0$ matches that query exactly at the different length. At the exceptional shift $x=\gamma_0^2/4$ the reference reflection coefficient is zero and $H_s(x)=\gamma_0$ for every $s$; the constant candidate load matches at every length. A deterministic one-query rule chooses a fixed shift before receiving data, so the lower count follows, including such policies. The two-sided length neighbourhood matters to this assertion.

For sharpness retain $L=\gamma_0$ and vary only $b$ near $b_0$. Its branch response is smoothly extendible in $z$ down to zero for $z\in[0,1]$, with uniformly bounded $b$ derivative. For $z\ge1$ the reflection formula has $|\rho_0|\le1$, $q=e^{-2bz}\le e^{-b_0z}$ for $b\ge b_0/2$, and a denominator bounded away from zero, so $|\partial_b\psi|\le Cz^2e^{-b_0z}$ there. The lead derivative bound (85.9) gives $\sup_{z>0}|T_b-T_{b_0}|\le C|b-b_0|$. The midpoint oracle proves the full-curve linear lower bound. For any alternative with $r\le|b-b_0|\le s_0$, either its raw discrepancy is within the fixed inversion ball and is at least $cr$, or it exceeds that ball's fixed radius and is again at least $c'r$. Repeating the two fixed shifts and thresholding their sample-mean discrepancy at half this gap gives the Gaussian upper testing cost. This single load-fixed alternative has uniform mean gap $Cr$ before any seed; the conditional Gaussian KL chain bound is $Cn r^2/\sigma^2$. The two-point test proves the lower cost for arbitrary adaptive randomized policies. $\square$

**Theorem 89.2 (Optional nonnegative-ground reference extension of §85).** Permit a massless, ungrounded reference hub with $L_0=0$, while retaining the positive outside grounds. Candidates have $\gamma\ge0$ free, at most $k$ positive passive poles, and either $\eta\ge0$ or $\eta=0$ identically. Then the reference-centred length exponents, deterministic anchored exact counts, and adaptive Gaussian testing powers in (85.1)–(85.3) remain respectively

$$
 (p,N)=(4k+3,2k+3)\quad\hbox{or}\quad(4k+1,2k+2).
$$

The lower competitors can even have strictly positive ground. This does not impose the fixed-zero-ground constraint on every candidate and does not extend the positive-ground oriented grouping theorem to zero ground.

*Proof.* At $\gamma_0=0$, the exact transported target is $H_s(x)=2\sqrt{x}\tanh(s\sqrt{x})$. For $s>0$ it is nonnegative, $H_s(0)=0$, and the spectral representation (85.6) holds with Robin parameter $v=0$ and the same fixed infinite-support positive measure $\mu_0$. Positive-axis physical inverses remain valid: each cable conormal block is positive at $z>0$, and the outside atoms retain their positive masses and grounds. Fixed-shift inverse neighbourhoods therefore remain uniform at this reference. For $s<0$, $H_s(x)<0$ at every fixed positive $x$ and $|H_s(x)|\ge c_x|s|$ for small $|s|$, while every candidate load is nonnegative. This gives a stronger linear obstruction on that side.

For $s>0$, the divided-difference lower estimate (85.7), normalized pole compactification and positive squared-polynomial integrals apply literally with $\mu_v=\mu_0$; no positivity of $H_s(0)$ was needed in that estimate. Positive Radau or Gauss quadrature gives the same attaining load with ground zero and uniform full-curve error $O(s^p)$. Add a positive constant $s^p$ to that load if strictly positive ground is required. Formula (85.9) bounds the additional full-curve error by $Cs^p$, so the bounded-error and seed-independent Gaussian lower arguments are unchanged.

It remains to prove a strictly positive free ground for exact interpolation at $N-1$ shifts, since its previous proof used $\gamma_0>0$. Take $D_s(u)=\prod_{i=0}^{N-2}(1+s^2x_iu)$ and $d\nu_s=d\mu_0/D_s$. Apply degree-$2k$ Radau or degree-$(2k-1)$ Gauss quadrature with positive weights $w_r$ and nodes $u_r$, respectively. The slope identities (85.11) still hold exactly after setting $W_r=w_rD_s(u_r)$. Matching the base shift needs the constant

$$
 \gamma_s=2s x_0\left[\int P_0(u)\,d\nu_s(u)-\sum_rw_rP_0(u_r)\right],\qquad
 P_0(u)=\prod_{i\ne0}(1+s^2x_i u).
$$

The degree of $P_0$ is exactly one more than the quadrature exactness, and its leading coefficient is positive. For Radau the monic polynomial $u\pi_k(u)^2$ of that degree vanishes at every node, is nonnegative for $u\ge0$ and has a strictly positive integral. For Gauss use $\pi_k(u)^2$. Subtracting an appropriate multiple of this polynomial from $P_0$ lowers the degree to the exactness range. Thus the displayed quadrature error is strictly positive and $\gamma_s>0$. This includes $k=0$: Radau has its single zero node and positive degree-one error, whereas the empty Gaussian rule has positive degree-zero integral. Every slope and the base shift are then matched exactly by an admissible positive-ground load at a different length. Following a deterministic reference transcript gives the same anchored exact-count lower bound. The fixed-shift upper count and the Gaussian upper and lower tests follow as in §85. $\square$

### 89.3. Sources and exact replay

The two input proofs were supplied in one-dirichlet-scalar.txt and fixed-ground-calibration.txt on 11 December 2026. The independent Codex audit reconstructed the arguments, corrected the retained-lead term for the junction scalar in Theorem 86.5, and checked the free positive-ground interpolation in CG2. The supplied Pro review did not audit these additions. Exact finite calculations in check_secondary.py verify the projected pole determinant, a genuine three-way scalar series, transported derivatives, the known lead correction, and positive-ground exact interpolation identities for both quadrature types. These are ordinary proof checks; they do not assert formal certification or outside priority.

The [portable secondary exact replay](../../../replay/passive-length-89/check_exact.py) preserves `check_secondary.py` byte-for-byte and includes its checks for the preceding junction-scalar result as well as these calibration claims. The finite quadrature checks supplement the all-order analytic proof; their finite spectral stand-in is not the continuous Robin spectral measure. The positive fixed ground in Theorem 89.1 and the free nonnegative candidate ground in Theorem 89.2 are separate hypotheses.

## 追加锚（本行以下为增补区）

## 90. Fixed physical capacity and sharp visible-pole length obstructions

This append uses the physical passive graph, conductive form, atomic masses and total-current observations of §§84–89, at read-only research pin `334b046c5e1e16858903e8624921d4f1c949d094`. It imposes an additional exact total-capacity datum. It does not change the earlier unconstrained experiments. A visible pole counts one distinct clamped internal eigenvalue with nonzero hub coupling; it need not count a physical internal state. Until §91, the attachment can contain ideal finite conductance edges as well as genuine positive-density cables in the main graph.

### 90.1. Physical capacity of a prescribed rational load

**Theorem 90.1 (Exact physical mass range with one extra state).** Fix

$$
 \ell(x)=\eta x+\gamma+\sum_{j=1}^k\frac{c_jx}{x+\lambda_j},
 \qquad \gamma>0,\quad\eta\ge0,\quad c_j,\lambda_j>0,
 \qquad M_*:=\ell'(0)=\eta+\sum_jc_j/\lambda_j,
 \tag{90.1}
$$

with distinct $\lambda_j$. Realizations are finite positive conductance networks attached to the hub, connected to it, with positive diagonal internal masses, strictly positive internal and hub grounds, and hub mass exactly $\eta$. For $k\ge1$, their exact possible total attachment capacities are $(M_*,\infty)$. Every such capacity is realized by a star with $k+1$ positive-mass leaves, exactly $k$ visible poles and one invisible clamped mode. The extra state is necessary as a uniform guarantee already at $k=1$. For $k=0$, no connected positive-mass internal state is possible and the capacity is exactly $\eta$.

*Proof.* Write the physical shifted block as

$$
 \begin{pmatrix}\eta x+d_0&-b^T\\-b&K+xM\end{pmatrix},
 \qquad M=\operatorname{diag}(m_i)>0.
$$

Here $b\ge0$ and $K\mathbf1=b+h$, with $h_i>0$. The inverse of each internal grounded conductance component is positive; connection to the hub gives $w=K^{-1}b>0$, and $w=\mathbf1-K^{-1}h<\mathbf1$. Differentiating the hub Schur complement gives

$$
 \ell'(0)=\eta+b^TK^{-1}MK^{-1}b
 =\eta+\sum_i m_iw_i^2<\eta+\sum_i m_i.
 \tag{90.2}
$$

This necessity concerns every allowed finite realization. To attain the range, a leaf with allocated $c,\lambda,d>0$ has

$$
 g=c+d,\qquad h=(c+d)d/c,\qquad m=(c+d)^2/(c\lambda),
 \qquad g-\frac{g^2}{xm+g+h}=d+\frac{cx}{x+\lambda}.
 \tag{90.3}
$$

Let $C=\sum c_j$, $B=\sum c_j/\lambda_j$ and prescribe $M>M_*$. Choose $t>0$ with $tC<\gamma$ and $M_0=\eta+(1+t)^2B<M$. Put $\Delta=M-M_0>0$. Split $c_1$ into $r,c_1-r$ at the same $\lambda_1$. Allocate $d_1=tr+d$, $d_2=t(c_1-r)$ and $d_j=tc_j$ otherwise, where $d>0$ is so small that

$$
 d<\gamma-tC,\qquad 2(1+t)d<\lambda_1\Delta,\qquad
 r=\frac{d^2}{\lambda_1\Delta-2(1+t)d}<c_1.
 \tag{90.4}
$$

These strict choices exist since $r\to0$ as $d\to0$. Use (90.3) and hub ground $\gamma-tC-d>0$. The mass is exactly

$$
 \eta+(1+t)^2B+\frac{2(1+t)d+d^2/r}{\lambda_1}=M.
 \tag{90.5}
$$

The clamped mass-normalized generator is diagonal with $\lambda_1$ twice and the other $\lambda_j$ once; the coupling at a residue-$c$ leaf is $g/\sqrt m=\sqrt{c\lambda}$. Thus exactly one direction in the repeated eigenspace is orthogonal to hub coupling. With zero hub and exterior temperatures it remains a full eigenmode after any cable attachment. At $k=1$, one internal state necessarily has (90.3) with $0<d<\gamma$, so its total mass is restricted to

$$
 \eta+c/\lambda<M<\eta+(c+\gamma)^2/(c\lambda).
$$

Two states realize even the excluded upper endpoint and every larger mass. Finally, a nonzero coupling vector has at least one nonzero projection in the positive spectral decomposition of $M^{-1/2}KM^{-1/2}$, giving a nonzero resolvent residue. A pole-free connected attachment therefore has no internal states. $\square$

If internal grounds are allowed to be nonnegative, as also permitted by §84 and the form in §88, the exact range is instead $[M_*,\infty)$. Indeed $0<w_i\le1$ gives $M\ge M_*$; the endpoint is attained with $k$ leaves $g_j=c_j$, $h_j=0$, $m_j=c_j/\lambda_j$, and hub ground $\gamma$. Equality forces every $w_i=1$, hence every internal ground to vanish. The strict interior is already realized above. The sharp inverse and testing results below continue to hold in this larger class: the upper obstruction only uses the canonical load, while all attaining competitors already have strictly positive grounds.

**Proposition 90.2 (An exact equal-capacity physical heat witness).** The load $\ell(x)=x+2+x/(x+2)$ has the following two realizations. In A the hub mass and ground are one, and its one leaf has mass, ground and hub conductance all two. In B the hub mass is one and hub ground is $9/5$, and the two leaves have respectively

$$
 (m,h,g)=\left(\frac{8978}{6425},\frac{17286}{6425},\frac{134}{1285}\right),
 \qquad
 \left(\frac{3872}{6425},\frac{704}{6425},\frac{1408}{1285}\right).
$$

Both capacities are three. Their physical generators have spectra $\{1,4\}$ and $\{1,2,4\}$, and in both

$$
 T_{hh}(x)=\frac{x+2}{(x+1)(x+4)},\qquad
 H_{hh}(t)=\tfrac13e^{-t}+\tfrac23e^{-4t}.
 \tag{90.6}
$$

*Proof.* In B use (90.4) with $t=d=1/10$, $r=1/257$, $c_1=1$, $\lambda_1=2$. Direct physical stiffness/mass determinants give the spectra and inverse hub entry (90.6); its partial fractions give the heat weights in the physical mass inner product. The extra mode is zero at the hub. In mass-normalized coordinates the hub and its normalized coupled leaf direction have the same matrix $\left(\begin{smallmatrix}3&-\sqrt2\\-\sqrt2&2\end{smallmatrix}\right)$ in A and B, while B has the orthogonal eigenvalue two. Thus their bright-space unitary fixes the hub and extends by the identity over any common cable assembly, preserving its trace constraints and form. Adding the same cables preserves all exterior resolvents and heat entries, and the total heat traces still differ by $e^{-2t}$. The equal-capacity invisible-mode phenomenon itself is already Proposition 88.7; the new assertion here is the full range and uniform constructive bound in Theorem 90.1. $\square$

### 90.2. Actual heat experiment and exact capacity datum

Use the §85 single branch. The two known leads have length $\beta>0$, density and conductivity one. Their tip and junction atoms all have mass and ground one. The two hidden cables have the same unknown length $b>0$, density and conductivity $a>0$, and meet at the hub. All normalized attachment masses, grounds and conductances are multiplied by $a$. At positive shift $x=z^2$ put

$$
 F=z\coth(bz),\ G=z\operatorname{csch}(bz),\quad
 E=z\coth(\beta z),\ C=z\operatorname{csch}(\beta z),\quad
 P=x+1,\ V=P+E,
$$

$$
 \psi=F-\frac{2G^2}{\ell(x)+2F},\qquad
 T_{b,\ell}(z)=\left[V-\frac{C^2}{V+a\psi}\right]^{-1}.
 \tag{90.7}
$$

Each cable satisfies $\rho u_t=\kappa u''$, with trace continuity and physical conormal balance. An atom satisfies $m_v\dot u_v+g_vu_v+$ outward cable and finite-conductance currents equal the total input current. A unit-diffusivity cable's conormal block is $\kappa z\left(\begin{smallmatrix}\coth(lz)&-\operatorname{csch}(lz)\\-\operatorname{csch}(lz)&\coth(lz)\end{smallmatrix}\right)$. Hub and junction elimination proves (90.7), including its factor two. This is the left tip temperature under simultaneous unit currents at the two tips.

The conductive form and Hilbert space are exactly (88.1)–(88.2): an ideal edge contributes $g|u-v|^2$ and does not equate endpoint temperatures. In particular, if $L$ is its self-adjoint generator and $r_i$ has atomic coordinate $1/m_i$ at tip $i$, then

$$
 T_{b,\ell}(z)=\langle r_L,(L+z^2)^{-1}(r_L+r_R)\rangle_H
 =\int_0^\infty e^{-z^2t}\langle r_L,e^{-tL}(r_L+r_R)\rangle_H\,dt.
 \tag{90.8}
$$

Here $r_i=e_i$ since the tip masses are one. A raw matrix inverse entry is a total-current temperature response, not a mass-normalized diagonal coordinate without its Riesz factors. Finite shifts below are finite Laplace data, not point-time heat samples.

Fix reference $b=b_0>0$, $\ell_0=\gamma_0>0$, with no hub mass or internal states. Its physical capacity is $C_{\rm ref}=4+2\beta+2ab_0$. If $s=b_0-b$ and $M$ is the normalized attachment capacity, equality to this same capacity is exactly

$$
 M=2s,\qquad s\ge0.
 \tag{90.9}
$$

Let $\mathcal C_+$ allow hub mass $\eta\ge0$ and let $\mathcal C_0$ impose $\eta=0$. Candidate grounds are strictly positive and free; prescribing the effective DC ground is the different experiment of Theorem 89.1.

**Theorem 90.3 (Sharp fixed-capacity hybrid experiment).** At this reference, with at most $k\ge1$ visible poles, the sharp local anchored length bound and minimal deterministic exact symmetric scalar count are

$$
 |b-b_0|\le C\delta^{1/p},\qquad
 (p,N)=\begin{cases}(4k+3,2k+3),&\mathcal C_+,\\(4k+1,2k+2),&\mathcal C_0.\end{cases}
 \tag{90.10}
$$

Here $\delta$ is the maximum raw error at any $N$ fixed distinct positive shifts. Constants are local in length and reference data, uniformly in all hidden coefficients. Full-positive-shift sharpness families have exactly the reference capacity, $k+1$ internal leaves and $k$ visible poles. Every deterministic adaptive protocol with fewer than $N$ queries has an exact different-length alias. Under independent conditional Gaussian reading noise of fixed known variance $\sigma^2>0$, anchored testing against $r\le s\le s_0$ to any fixed target sum of errors in $(0,1)$ costs $\Theta(\sigma^2r^{-2p})$. The lower bound allows measurable randomized adaptive shift selection, with one alternative fixed before its private seed.

*Proof.* For $b=b_0-s$, the exact load transporting the reference reading is

$$
 H_s(x)=2z\frac{1+\rho_0e^{-2sz}}{1-\rho_0e^{-2sz}},\qquad
 \rho_0=\frac{\gamma_0-2z}{\gamma_0+2z}.
 \tag{90.11}
$$

At each fixed positive shift, the successive inverses

$$
 \psi=[C^2/(V-T^{-1})-V]/a,\qquad
 \ell=2G^2/(F-\psi)-2F
 \tag{90.12}
$$

have denominators separated from zero near the raw reference and $b_0$. They give $\max_i|\ell(x_i)-H_s(x_i)|\le C\delta$ uniformly in attachment coefficients.

We recall the §85 continuous-measure obstruction to specify the underlying bound. Set $v=\gamma_0s/2$. On $[0,1]$ let $A_v=-d^2/dy^2$ with $f'(0)=vf(0)$, $f(1)=0$, and $U_0(y)=(1+vy)/(1+v)$. The spectral measure $\mu_v$ of $A_v^{-1}$ at $U_0$ gives

$$
 H_s(x)=\frac{\gamma_0}{1+v}+2sx\int\frac{d\mu_v(u)}{1+s^2xu}.
 \tag{90.13}
$$

Indeed the Robin solution $U_q(1)=1$ of $-U_q''+qU_q=0$ satisfies $U_q=U_0-q(A_v+q)^{-1}U_0$ and $U_q'(1)-U_0'(1)=q\langle U_q,U_0\rangle$; use $q=s^2x$. The measures have common compact support $[0,U]$, moments continuous at $v=0$, and $\mu_0$ has infinite positive support because every half-integer cosine mode has nonzero integral. The explicit inverse difference is

$$
 (A_v^{-1}-A_0^{-1})f(y)
 =-\frac{v(1-y)}{1+v}\int_0^1(1-t)f(t)\,dt,
$$

which also proves the needed moment continuity.

Pad $p_j=1/\lambda_j$ by zeros to $k$ factors, put $X=\max x_i$, $Q(x)=\prod_j(1+p_jx)/(1+p_jX)$ and let $D$ be the divided difference of order $n=N-1$. Both $\ell Q^2$ and $H_s(0)Q^2$ have degree below $n$. Polynomial division and $D[(1+hx)^{-1}]=(-h)^n/\prod_i(1+hx_i)$ imply

$$
 |D[H_sQ^2]|=2s\int
 \frac{h^d\prod_j((h-p_j)/(1+p_jX))^2}{\prod_i(1+hx_i)}\,d\mu_v(u),
 \qquad h=s^2u,
 \tag{90.14}
$$

where $d=1$ in $\mathcal C_+$ and $d=0$ in $\mathcal C_0$. The formula extends at $h=0$. As $0<Q(x_i)\le1$, the load error bounds its left side. Factoring $s^{4k+2d+1}$ from the right leaves a lower bound by a constant times

$$
 \int u^d\prod_j\left(\frac{u-t_j}{1+t_j}\right)^2d\mu_v(u),
 \qquad t_j=p_j/s^2.
$$

The factors are $Au-(1-A)$ for $0\le A\le1$. Their products form a compact family of nonzero polynomials. Infinite positive support gives a uniformly positive squared integral at $v=0$, and finite-moment continuity gives it for small $v$. This proves (90.10). The capacity restriction cannot invalidate an inverse bound, and (90.9) excludes $s<0$.

For sharpness use positive $k$-node Gaussian quadrature for $\mu_v$ in $\mathcal C_0$ (degree $2k-1$ exactness), or positive Radau quadrature with zero and $k$ positive nodes in $\mathcal C_+$ (degree $2k$ exactness). These follow from degree-$k$ orthogonal polynomials for $d\mu_v$ or $u\,d\mu_v$: their roots are simple positive interior nodes by sign changes, polynomial division proves exactness, and cardinal squares prove positive weights. The finite moment Gram matrices stay positive near $v=0$. Replacing the integral in (90.13) by the quadrature gives $\lambda_j=1/(s^2u_j)$, $c_j=2sw_j\lambda_j$ and, at the zero node, $\eta=2sw_0$. Its ground is $H_s(0)>0$.

Crucially, both quadratures integrate constants exactly for $k\ge1$, so

$$
 \ell_s'(0)=2s\|U_0\|_2^2
 =2s\frac{1+v+v^2/3}{(1+v)^2}<2s,
 \qquad
 2s-\ell_s'(0)=\frac{2sv(1+2v/3)}{(1+v)^2}
 =\gamma_0s^2+O(s^3).
 \tag{90.15}
$$

Theorem 90.1 realizes this very load with physical mass exactly $2s$ using $k+1$ leaves, without changing any reading or visible pole. A finite geometric expansion through quadrature exactness gives, for every $x\ge0$,

$$
 |\ell_s(x)-H_s(x)|\le
 \begin{cases}Cs^{4k+3}x^{2k+2},&\mathcal C_+,\\Cs^{4k+1}x^{2k+1},&\mathcal C_0.\end{cases}
$$

For any nonnegative load in (90.7),

$$
 0<\partial_\ell\psi\le\tfrac12\operatorname{sech}^2(bz),\qquad
 |\partial_\psi T|\le a/\beta^2.
 \tag{90.16}
$$

Here $\psi\ge0$ follows from $F^2-G^2=z^2$, $T\le1/P$, and $C\le1/\beta$. Along the positive segment of loads, (90.16) exponentially suppresses every polynomial in $z$ uniformly for $b\ge b_0/2$. Hence $\sup_{z>0}|T_s-T_0|\le Cs^p$, proving sharpness even with the full raw curve.

For exact aliases fix $q=N-1$ distinct squared shifts $x_i$ and put $D_s(u)=\prod_i(1+s^2x_iu)$, $d\nu_s=d\mu_v/D_s$. Apply the same Gaussian or Radau rule to $\nu_s$, and set $W_j=w_jD_s(u_j)$. The load

$$
 \ell_s(x)=\gamma_s+2sx\sum_j\frac{W_j}{1+s^2xu_j}
 \tag{90.17}
$$

has exactly the transported secant slopes between $x_0$ and each $x_i$, because $D_s$ divided by those two factors has degree $q-2$, within exactness. Choose $\gamma_s$ to match at $x_0$; it tends to $\gamma_0>0$. Exactness through degree $q-2$ and bounded nodes and weights give

$$
 \sum_jW_j=\mu_v([0,U])+O(s^{2(q-1)}),\qquad
 \ell_s'(0)=2s-\gamma_0s^2+O(s^3)<2s,
 \tag{90.18}
$$

since $q\ge3$. Again impose exact mass with Theorem 90.1. Pad a smaller query set by distinct positive shifts. For a deterministic adaptive protocol freeze its queries on the reference transcript; a single alias matching that list reproduces the choices and replies by induction. This proves necessity of $N$. This exact-count statement does not claim randomized transcript equality.

For Gaussian upper testing, (90.10) separates every $r\le s\le s_0$ alternative by $cr^p$ in some fixed coordinate, or by the fixed radius of the raw inverse ball. Repeating the $N$ shifts and thresholding sample means at half that gap costs $O(\sigma^2r^{-2p})$ by Gaussian tails. For the lower bound fix the full-curve mass-calibrated alternative at $s=r$ before any seed. At the same numerical history, the next-shift kernel is common to both hypotheses and each conditional Gaussian KL cost is at most $C^2r^{2p}/(2\sigma^2)$. The chain rule gives $\mathrm{KL}\le nC^2r^{2p}/(2\sigma^2)$ even with measurable private randomization; the seed contributes zero. The testing bound $1-\mathrm{TV}$ and $\mathrm{TV}\le\sqrt{\mathrm{KL}/2}$ prove necessity. Bounded stopping is padded. $\square$

**Theorem 90.4 (The pole-free and zero-reference exceptions).** At $k=0$ and $\gamma_0>0$, $\mathcal C_+$ has sharp $(p,N)=(2,2)$ and Gaussian cost $\Theta(\sigma^2r^{-4})$. At the optional reference $\gamma_0=0$ of Theorem 89.2, keeping strictly positive free candidate grounds, $k\ge1$ retains (90.10) and its Gaussian powers, whereas $k=0$ in $\mathcal C_+$ has sharp $(p,N)=(3,1)$ and Gaussian cost $\Theta(\sigma^2r^{-6})$. In either reference, $\mathcal C_0,k=0$ has length fixed by capacity alone.

*Proof.* For $k=0$, Theorem 90.1 forces $\eta=2s$ and $\ell(x)=\gamma+2sx$. At positive $\gamma_0$,

$$
 H_s(x)=\gamma_0+s(2x-\gamma_0^2/2)
 -\tfrac12s^2\gamma_0(2x-\gamma_0^2/2)+O(s^3).
$$

Its secant slope at two distinct fixed $x_i$ is $2s-\gamma_0s^2+O(s^3)$; the candidate slope is exactly $2s$. Equation (90.12) gives $s^2\le C\delta$. Choosing $\gamma=H_s(0)$ and $\eta=2s$, (90.13)–(90.15) give $|\ell-H_s|\le C(s^2x+s^3x^2)$ for all $x\ge0$, hence a full raw gap $O(s^2)$ by (90.16). At one fixed query choose instead $\gamma=H_s(x)-2sx>0$ for sufficiently small $s$, obtaining an exact alias of the same mass. Thus two is minimal.

At $\gamma_0=0$, $H_s(x)=2\sqrt x\tanh(s\sqrt x)$, (90.13) uses the fixed mass-one measure $\mu_0$, and (90.14) is unchanged. The fixed-shift inverse still works since $F-\psi=G^2/F>0$ at the zero-load reference. For $k\ge1$, use the same quadrature but the load

$$
 \ell_s(x)=s^p+2sx(1-s^{p-1})\sum_j\frac{w_j}{1+s^2xu_j}.
$$

For $0<s<1$ it has positive ground, positive residues and the permitted mass, with $\ell_s'(0)=2s(1-s^{p-1})<2s$. Its extra load error is at most $s^p(1+2x)$. Theorem 90.1 and (90.16) give exact capacity and full raw error $O(s^p)$.

For finite interpolation use (90.17) with $v=0$. Let $E$ mean integral minus quadrature with respect to $\nu_s$, and $P_0=D_s/(1+s^2x_0u)$. Matching at $x_0$ needs

$$
 \gamma_s=2sx_0E[P_0],\qquad
 \ell_s'(0)=2s(1-E[D_s]).
$$

Both errors are strictly positive. For Gaussian quadrature, the Hermite remainder is $\pi_k(u)^2 f^{(2k)}(\xi)/(2k)!$; for Radau it is $u\pi_k(u)^2 f^{(2k+1)}(\xi)/(2k+1)!$. For $f=P_0$ its degree is one above exactness with positive leading coefficient; for $f=D_s$ it is two above with positive coefficients. The required derivatives are strictly positive on $[0,U]$, so the remainder is positive on positive $u$ away from the nodes. Infinite positive support makes each integrated error positive. Thus the interpolating load has strictly positive ground and $\ell_s'(0)<2s$, and Theorem 90.1 applies. This proves the same exact-count lower bound for $k\ge1$.

For $k=0$, any one fixed positive shift instead satisfies

$$
 \ell(x)-H_s(x)\ge2sx-2\sqrt x\tanh(s\sqrt x)
 =\tfrac23s^3x^2+O(s^5).
$$

It gives $s^3\le C\delta$ and excludes every exact different-length alias at that shift. Zero queries cannot do so. Choose $\eta=2s$, $\gamma=s^3$ for sharpness. Integrating $\tanh^2y\le y^2$ gives $0\le y-\tanh y\le y^3/3$, hence a full load error bounded by $s^3+(2/3)s^3x^2$ and full raw gap $O(s^3)$. All Gaussian claims follow by the preceding fixed-shift and full-curve testing argument. If $\eta=0,k=0$, (90.9) forces $s=0$. $\square$

### 90.3. A three-shift alias and attribution

An explicit physical $\mathcal C_0,k=1$ alias has $a=1$, $\beta=\log2$, $b_0=2\log2$, $\gamma_0=1$, $b=\log2$, and

$$
 \gamma=\frac{35596}{43573},\quad c=\frac{595690744}{47625289},\quad
 \lambda=\frac{43573}{3279},\qquad
 \ell(x)=\frac{44(993x+809)}{3279x+43573}.
$$

It matches $H_s$ at $x=1,4,9$. For exact mass use (90.4) with $t=1/100$, $d=1/10$, $B=(1+t)^2c/\lambda$, $D=\lambda(2\log2-B)-2(1+t)d$, $r=d^2/D$. The leaf residues are $r,c-r$, allocations $tr+d,t(c-r)$ and hub ground $\gamma-tc-d$. The bound $\log2>2/3$ proves

$$
 D>\frac{5097163472521}{1071569002500}>0,\qquad
 0<r<\frac{10715690025}{5097163472521}<c,\qquad
 \gamma-tc-d=\frac{1409349583}{2381264450}>0.
$$

The exact mass is $2\log2$, so the whole capacity is $4+6\log2$ in both models. The symmetric temperatures at $z=1,2,3$ are $85/279$, $178157/1272711$, $807683/10547669$. The antisymmetric temperatures differ at all three shifts. More generally §85.4's antisymmetric probe sets the hub and its attachment to zero, and still recovers length linearly; the new constraints do not alter that local inverse.

The Schur representation, Robin spectral measure, quadrature obstruction, physical lead transfer and Gaussian conditional-KL argument are antecedents from §§84–85 and 88–89. The exact all-mass realization range and one-extra-state construction, strict mass deficit and corrections for both quadrature and finite interpolation, and changed pole-free laws are the contributions of this append. The original source related to the broader anchor is S. Avdonin and J. Edward, [An inverse problem on a metric graph with cycle](https://arxiv.org/html/2508.10121v1), arXiv:2508.10121v1 (13 August 2025), Theorem 1. Its data include Schrödinger eigenvalues and eigenfunction normal derivatives at a boundary vertex and an adjacent internal vertex along a specified ring edge; its recovery of four lengths and potentials is a different experiment. No resolution of that external inverse problem or outside priority is claimed.

## 91. Positive-density cable replacement at exactly fixed total capacity

This section converts the lower-bound competitors in §90 into genuine cable graphs with dynamic atomic capacities. The budget is now $k+1$ additional leaf cables. It is not a budget of $k$ rational visible poles: each added cable has distributed modes. Densities and conductivities are strictly positive in every constructed graph, but their lower bounds are not uniform as $s\to0$. Cable lengths may be fixed arbitrary positive numbers; the coefficients and atomic masses are free to vary. All original outside atoms and leads remain as in §90.

**Lemma 91.1 (Mass-preserving cable approximation at all positive shifts).** Replace an ideal hub-leaf conductance $g>0$ by a length $L>0$ cable of normalized conductivity $gL$ and density $C/L$, $C>0$, while subtracting $C$ from that leaf's atomic capacity. For finitely many such leaves and $C_i<m_i$, the total capacity is unchanged, all atoms remain positive, and their effective hub loads satisfy

$$
 |\ell_{\rm cable}(x)-\ell_{\rm ideal}(x)|\le x\sum_i C_i,
 \qquad x\ge0.
 \tag{91.1}
$$

Physical attachment coefficients are obtained by multiplying all these normalized quantities by $a$.

*Proof.* Set $t=\sqrt{xC/g}$. The exact cable conormal block is

$$
 g\begin{pmatrix}t\coth t&-t\operatorname{csch}t\\-t\operatorname{csch}t&t\coth t\end{pmatrix}.
$$

At $C=0$ it extends to the ideal conductance block. The increments in its symmetric and antisymmetric eigenvalues are $gt\tanh(t/2)$ and $g[t\coth(t/2)-2]$. Both belong to $[0,xC/2]$. For the second use $t\coth(t/2)\ge2$ and $t\coth(t/2)-t\tanh(t/2)=2t/\sinh t\le2$; for the first use $\tanh u\le u$.

At hub temperature one the effective hub load is the minimum of the shifted quadratic form over the leaf temperatures. Both original and replacement minimizers satisfy $0\le w_i\le1$: their vertex matrices have nonpositive off-diagonals and nonnegative row sums, with positive shifted leaf grounds, so the maximum principle applies. For any such $w$, the edge increment at $(1,w)$ lies in $[0,xC(1+w^2)/2]$. Atomic subtraction contributes $-xCw^2$. The total variation therefore has absolute value at most $xC$. Test each minimized quadratic form at the other form's minimizing leaf temperatures and sum over leaves. This gives (91.1). Cable capacity $\rho L=C$ exactly cancels the removed atomic capacity; multiplication by $a$ preserves the physical statement. $\square$

**Theorem 91.2 (Distributed cable full-curve and sampling lower bounds).** For every $k\ge1$, both §90 full-curve sharpness families admit replacements with $k+1$ strictly positive-density leaf cables, positive residual atoms and strictly positive candidate grounds, at exactly the reference total capacity. Their full raw symmetric gaps remain $O(s^{4k+3})$ in the opening class and $O(s^{4k+1})$ in the massless-hub class. Thus the corresponding Gaussian lower costs hold for this cable-count experiment, including randomized adaptive symmetric shifts. This theorem claims lower bounds, not matching inverse upper bounds under a cable-count budget.

*Proof.* For each $s>0$ choose $0<C_i<m_i$ with $\sum C_i\le s^p$, where $p$ is its hybrid exponent. Equation (91.1) and (90.16) give

$$
 |T_{\rm cable}(z)-T_{\rm ideal}(z)|
 \le \frac{a}{2\beta^2}\operatorname{sech}^2(bz)\,z^2\sum_iC_i
 \le C'\sum_iC_i
$$

uniformly in $z>0$ and $b\ge b_0/2$. Combine this with the original full-curve gap. Every individual graph has positive finite cable coefficients and positive residual atomic capacities. The same capacity identity is exact, not asymptotic. Choose the replaced alternative at $s=r$ before the private seed and apply the same-history conditional Gaussian KL chain bound from Theorem 90.3. $\square$

**Theorem 91.3 (Exact finite-data cable aliases).** Fix $k\ge1$ and any $q=2k+2$ distinct positive symmetric shifts in the opening class, or $q=2k+1$ in the massless-hub class. For every sufficiently small fixed shortening $s>0$, there is a graph with $k+1$ strictly positive-density leaf cables, positive atomic leaf capacities, strictly positive grounds and exact capacity $C_{\rm ref}$ whose raw readings equal the reference at all those shifts. This holds at both the positive-ground and optional zero-ground references of §90. It implies the corresponding deterministic adaptive undersampling obstruction in this cable-count class.

*Proof.* The finite interpolation in Theorems 90.3–90.4 gives an ideal canonical load with distinct positive $\lambda_j$, positive $c_j$, $\gamma>0$, $\eta>0$ in the opening class, and strict $M=2s>\ell'(0)$. Select the $t,d$ in (90.4) strictly at this load, and hold them fixed. In a neighborhood of the canonical parameters

$$
 \theta=(\gamma,\eta,c_1,\lambda_1,\ldots,c_k,\lambda_k)
 \quad\hbox{or}\quad
 \theta=(\gamma,c_1,\lambda_1,\ldots,c_k,\lambda_k),
$$

formulae (90.3)–(90.5), with

$$
 \Delta(\theta)=M-\eta-(1+t)^2\sum_jc_j/\lambda_j,
 \qquad
 r(\theta)=\frac{d^2}{\lambda_1\Delta(\theta)-2(1+t)d},
$$

give a smooth positive physical realization with the same exact total $M$. The inequalities $\Delta>0$, $0<r<c_1$ and $\gamma-t\sum c_j-d>0$ are strict and persist; in the massless class $\eta$ stays zero. This supplies actual physical coordinates, rather than treating a residue as a mass.

The load-evaluation Jacobian at the $q$ nodes is invertible. Its columns are evaluations of

$$
 1,\quad x\ \hbox{(opening class)},\quad
 \frac{x}{x+\lambda_j},\quad -\frac{c_jx}{(x+\lambda_j)^2}.
 \tag{91.2}
$$

A linear combination vanishing at all nodes, multiplied by $\prod_j(x+\lambda_j)^2$, is a polynomial of degree at most $q-1$ and has $q$ distinct roots. It is identically zero. Its double-pole coefficients first remove all $\lambda_j$ variations since $c_j\lambda_j>0$; its simple poles remove the $c_j$ variations since $\lambda_j>0$; the remaining affine or constant part removes the other variations. Thus the square matrix is invertible.

Replace every ideal edge by a cable of fixed length $L_i>0$, conductivity $g_i(\theta)L_i$ and common capacity $\varepsilon$, subtracting $\varepsilon$ from its leaf atom. At every fixed positive shift, $t\coth t$ and $t\operatorname{csch}t$ are even analytic functions near $t=0$, hence analytic in $\varepsilon$ through $t^2=x\varepsilon/g_i(\theta)$. The finite conormal matrix and its leaf Schur complement are analytic in $(\theta,\varepsilon)$ near the ideal load; the leaf block is positive definite there. This analytic continuation is used only for the implicit function theorem; final cables have $\varepsilon>0$.

Let $\Phi(\theta,\varepsilon)$ be the $q$ new effective-load values minus the target $H_s(x_i)$. At the ideal solution $\Phi(\theta_0,0)=0$, and its $\theta$ derivative is exactly the invertible matrix above because the mass-constrained physical realization has canonical load $\ell_\theta$ at $\varepsilon=0$. The finite-dimensional implicit function theorem supplies $\theta(\varepsilon)$ with $\Phi=0$ for every sufficiently small positive $\varepsilon$. Strict positivity, pole separation, $M>\ell_\theta'(0)$ and positive residual atoms persist. Total mass remains exactly $M$ at every parameter value, since each added cable capacity is subtracted from its own atom. Equation (90.7) therefore gives precisely the reference raw temperatures and (90.9) gives $C_{\rm ref}$. The allowed $\varepsilon$ neighborhood can depend on this fixed $s$; no uniform neighborhood as $s\to0$ is asserted.

For fewer nodes, pad by distinct positive shifts. Freeze a deterministic adaptive protocol on its reference transcript and apply the construction to that finite list; induction reproduces its choices and replies. These are actual metric-edge diffusion operators with the form and physical Riesz observations of §88, not merely interpolation of arbitrary functions. $\square$

### 91.4. Proof scope, authorship and reproducible checks

The input heat proof is `heat/proof.txt`; the separately supplied companion conversion is `heat/positive-density-transfer.txt`, in the persistent `continued-frontiers-dec11` research directory. The heat proof author checked the companion argument without claiming its authorship. Their exact text and original `replay.py` are retained in the [portable replay bundle](../../../replay/passive-fixed-capacity-90-91/replay.py). A separate Codex publication audit independently reconstructed the all-mass range, divided-difference normalization, continuous Robin deficit, both interpolation signs, physical dynamic-mass heat weights, cable conormal bound and mass-constrained implicit-function argument, and wrote this append on 11 December 2026. No GPT Pro review of these additions is claimed. Earlier Pro review of §85 does not extend to the new capacity or cable results.

The original exact replay checks 78 assertions, including the physical stiffness/mass matrices, both complete generalized spectra, exact heat weights, actual hyperbolic cable elimination, the continuous Robin norm and moments, the three-shift alias and zero-reference Hermite signs. The [separate independent exact checker](../../../replay/passive-fixed-capacity-90-91/independent_check.py) checks the nonnegative-ground endpoint, zero-capacity cable series, smooth fixed-mass coordinate map, confluent evaluation determinants and physical current/mass scaling. These finite symbolic checks supplement the quantified analytic proofs; they are not Lean/kernel certification.

The §90 upper bounds and sharp counts concern the hybrid visible-pole budget. Section 91 proves distributed-cable lower bounds and exact aliases under an additional-leaf-cable count; it does not import the rational upper bounds into that larger class. Neither section determines separately prescribed microscopic masses, imposes a uniform lower bound on all cable densities, proves a noisy analytic continuation to point-time data, or transfers the result to higher-dimensional boundary PDE. The full external Avdonin–Edward inverse problem remains distinct.

## 追加锚（本行以下为增补区）
