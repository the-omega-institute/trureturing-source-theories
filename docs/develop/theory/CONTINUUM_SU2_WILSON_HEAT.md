# Continuum SU(2) Wilson heat on the original nested graphs

The two smooth connections of the finite Wilson companion give different covariant diffusion on the same six-edge mask and on its thirteen-edge ambient graph. Each original edge is a unit interval of unit conductivity and constant capacity density $\tau>0$. The full graph adds the seven original exterior loops with those same coefficients. Both the vertex impulse heat trace and the full operator heat trace distinguish the two arms at every positive time. [Finite SU(2) Wilson companion](FINITE_SU2_WILSON_AMBIGUITY_AND_HEAT.md)

## 1. The physical pair and the continuum gap

Use the three vertices $0,1,2$ and the two cyclically oriented edges $r_\ell,f_\ell$ on each side $\ell=1,2,3$. Write $E$ for these six edges. The full graph has in addition the loops $a_\ell,b_\ell$ and $u$ at $0$. The physical restriction to $E$ keeps the original parametrizations, fixed vertex frames and smooth profiles. In the two arms the transports of $r_\ell$ and $u$ are identity. The marked transports are $U_{\ell,\pm}=\cos\theta+n_{\ell,\pm}\sin\theta$ for $(n_{1,\pm},n_{2,\pm},n_{3,\pm})=(i,j,\pm k)$, with $ij=k$ and $0<\theta<\pi/4$. Each exterior transport on $a_\ell,b_\ell$ in either arm has the same angle $\eta$ as in the finite construction.

For an oriented edge $e:v\to v'$ write $T_e'=T_e A_e$, $T_e(0)=I_2$, and $U_e=T_e(1)$. Here $A_e$ is the original skew-Hermitian generator. Take the diffusion form on edgewise $H^1$ sections with common vertex values $a_v\in\mathbb C^2$. Its energy is $\sum_e\int_0^1\|(\partial_x+A_e)u_e\|^2\,dx$, and the edge Hilbert measure is $\tau\,dx$. Denote its operator by $\mathcal A_\pm$. For vertex evaluation $C$ define the vertex impulse heat matrix by $H_\pm(t)=W_\pm(\mathcal A_\pm+1)e^{-t\mathcal A_\pm}W_\pm^\dagger$, with $W_\pm=C(\mathcal A_\pm+1)^{-1/2}$. The traces of $H_\pm(t)$ use all three vertex fibres in their physical frames.

**Theorem 1.1 (Strict continuum heat separation on both original graphs).** On each of the six-edge and thirteen-edge unit-conductance graphs the ground energy of $\mathcal A_-$ is strictly smaller than that of $\mathcal A_+$. For every $t>0$ one has $\operatorname{Tr}H_-(t)>\operatorname{Tr}H_+(t)$ and $\operatorname{Tr}e^{-t\mathcal A_-}>\operatorname{Tr}e^{-t\mathcal A_+}$. The two-dimensional diagonal block at each vertex of $H_-(t)-H_+(t)$ is a strictly positive scalar times $I_2$.

Write $\Delta$ for the value in arm $-$ minus that in arm $+$, and set $q=e^{-\tau/(4t)}$. At fixed $\theta>0$ and $\tau>0$, the first terms of the vertex and full trace gaps respectively are

$$
\bigl(\Delta\operatorname{Tr}H(t),\ \Delta\operatorname{Tr}e^{-t\mathcal A}\bigr)
=\frac{\sin^3\theta\, q^9}{\sqrt{\pi\tau t}}
\begin{cases}
(3/4,\ 3\tau/2) & \text{on the six-edge mask},\\
(10/81,\ \tau/3) & \text{on the thirteen-edge full graph}
\end{cases}
+O(q^{16}/\sqrt t).
$$

The expansion is as $t\downarrow0$. The exact heat formulas are in §2 and the exact relative traces are in §3.

All framed linear Weyl readings prescribed in advance as in the finite companion vanish exactly in both arms, and the homogeneous log-transport coefficients of degrees $1,\ldots,d-1$ vanish on paths delimited by its declared cuts and vertices for the prescribed order $d\ge2$. Every Wilson character of a word on at most two completed marked windows agrees, with powers, inverses, pair commutators and the reference loop allowed. The ordered triple has normalized character $\cos^3\theta\mp\sin^3\theta$ in the two arms. These facts use the original smooth generator profiles in their fixed edge frames and the original edge transports. The continuum change of variables below is internal to the edge equation.

The five attaching words remain $x_0$, $x_1[a_1,b_1]^{-1}u^{-p}$, $x_2[a_2,b_2]^{-1}$, $x_3[a_3,b_3]^{-1}$ and $u^{p^{e+1}}$, where $x_0=r_1r_2r_3$ and $x_\ell=f_\ell r_\ell^{-1}$ is based at $0$ along the reference tree. Here $p$ is a prime and $e\ge1$. The primitive cycle $p^{e-1}x_1+x_2+x_3$ has the same rational filling and fills modulo $p^j$ exactly for $1\le j\le e$, with nonzero integral class $p^e[u]$. The six edges $E$ give the same correctable CSS erasure of the seven encoded $\mathbb F_p$ qudits. Indeed, the cells, the edge support and both boundary maps are exactly those of the finite companion's Proposition 3. The diffusion uses only the metric edges of this complex, with no vertex atoms or balancing loops. [Finite construction and topology, Theorems 1–2 and Proposition 3](FINITE_SU2_WILSON_AMBIGUITY_AND_HEAT.md)

## 2. Exact covariant heat and spectrum

Let $L=L_\pm$ be the finite connection Laplacian in the original frames. Its energy on vertex vectors is $\sum_e\|a_v-U_ea_{v'}\|^2$, with the same formula on loops. Write $G=\operatorname{diag}(g_v I_2)$ for the degree matrix counting both endpoints of each loop. In vertex order $0,1,2$ the degrees are $(4,4,4)$ and $(18,4,4)$ on the mask and full graph respectively. Use

$$
B=I-G^{-1/2}LG^{-1/2},\qquad
\Psi_t(\xi)=1+2\sum_{n\ge1}q^{n^2}T_n(\xi),
$$

where $T_n$ is the Chebyshev polynomial of the first kind. The conjugates by $G^{1/2}$ of $I-B$ and $I+B$ have energies $\sum_e\|a_v-U_ea_{v'}\|^2$ and $\sum_e\|a_v+U_ea_{v'}\|^2$. In either kernel, the two parallel edges of a side impose the same signed relation with transports $I_2$ and $U_{\ell,\pm}$. Since $U_{\ell,\pm}$ has eigenvalues $e^{\pm i\theta}$, the endpoint values vanish, and connectivity gives the third zero. Thus $I\pm B$ are positive definite and $\operatorname{spec}B\subset(-1,1)$.

**Proposition 2.1 (Heat and ground energy from the normalized connection matrix).** In either arm on either graph,

$$
\begin{aligned}
H(t)&=\frac{G^{-1/2}\Psi_t(B)G^{-1/2}}{\sqrt{\pi\tau t}},\\
\operatorname{Tr}e^{-t\mathcal A}
 &=\frac{\tau}{2\sqrt{\pi\tau t}}\operatorname{Tr}\Psi_t(B)
   +(2|E_\Gamma|-6)\sum_{k\ge1}\exp\!\left(-t(k\pi)^2/\tau\right),\\
\inf\operatorname{spec}\mathcal A
 &=\frac{\arccos(\lambda_{\max}(B))^2}{\tau},
\end{aligned}
$$

where $E_\Gamma$ is the edge set of the chosen graph. Each positive Dirichlet level $(k\pi)^2/\tau$ has multiplicity $6$ on the mask and $20$ on the full graph. These eigenspaces have zero vertex trace.

*Proof.* The form is dense by interior test sections. The smooth unitary gauges $u_e\mapsto y_e=T_eu_e$ reduce the form norms to interval $H^1$ norms, and the endpoint constraints are closed by the interval trace inequality. Integration by parts yields $\mathcal A=-\tau^{-1}(\partial_x+A_e)^2$ in each interior and zero sum of outward conormals at every vertex. The form domain embeds compactly into the edge Hilbert space.

For a positive Laplace shift $s$, put $z=\sqrt{\tau s}$ and $f(s)=z/\sinh z$. The solution on $e$ in its tail frame satisfies $y_e''=z^2y_e$ with values $a_v$ and $U_ea_{v'}$. Its outward conormals in the physical endpoint frames are $-y_e'(0)$ and $U_e^\dagger y_e'(1)$. The two diagonal blocks are $z\coth z\,I_2$ and the off-diagonal blocks are $-f(s)U_e$ and $-f(s)U_e^\dagger$. Summing the blocks at a loop gives $2z\coth z\,I_2-f(s)(U_e+U_e^\dagger)$. The loaded conormal matrix therefore equals

$$
K(s)=f(s)[L+(\cosh z-1)G]
    =f(s)G^{1/2}(\cosh z\,I-B)G^{1/2}.
$$

In particular $K(0)=L$ by continuity. The trace inequality makes $W=C(\mathcal A+1)^{-1/2}$ bounded. A vertex current is a load on the form domain paired with $C$. The Laplace transform of $H(t)$ is $W(\mathcal A+1)(\mathcal A+s)^{-1}W^\dagger=K(s)^{-1}$ by the spectral theorem and this loaded form equation. For a scalar $\xi=\cos\alpha\in(-1,1)$, periodizing the resolvent kernel gives

$$
\sum_{m\in\mathbb Z}\frac{1}{z^2+(\alpha+2\pi m)^2}
 =\frac{\sinh z}{2z(\cosh z-\cos\alpha)}.
$$

Its Fourier coefficients are $e^{-z|n|}/(2z)$. The inverse transform of $\sinh z/[z(\cosh z-\xi)]$ is consequently $(2/\tau)\sum_m e^{-t(\alpha+2\pi m)^2/\tau}$. Gaussian Poisson summation gives $\Psi_t(\xi)/\sqrt{\pi\tau t}$ for this series. Applying it to $B$ proves the vertex formula. This is the scalar periodization of the passive companion, with the degree matrix accounted for by congruence. [Scalar metric-graph diffusion, Theorem 1.1](PASSIVE_METRIC_GRAPH_DIFFUSION.md)

For an energy $\sigma>0$ away from $(k\pi)^2/\tau$, the interval solution is uniquely determined by its endpoints. Substituting $s=-\sigma$ into the conormal calculation gives the Kirchhoff equation $B G^{1/2}a=\cos(\sqrt{\tau\sigma})G^{1/2}a$. Each eigenvalue $\xi=\cos\alpha$ of $B$ therefore gives the energies $(\alpha+2\pi m)^2/\tau$, $m\in\mathbb Z$, with the multiplicity of $\xi$. They are distinct within each family because $0<\alpha<\pi$, and different values of $\xi$ give disjoint families by the cosine equation. Zero energy would force parallel compatibility along all edges, excluded by the parallel pair. The least of the positive Dirichlet energies exceeds the principal energy of each family.

At $\sigma=(k\pi)^2/\tau$, write $\epsilon_k=(-1)^k$. In the tail frame the interval solution is $a_v\cos(k\pi x)+b_e\sin(k\pi x)$ and $a_v=\epsilon_k U_e a_{v'}$. The parallel identity and marked transports force all $a_v=0$ for either parity. The conormal column for $b_e\in\mathbb C^2$ is $k\pi(-b_e,\epsilon_k U_e^\dagger b_e)$, with entries added at a loop. Its adjoint incidence equation is precisely the same twisted endpoint relation. The adjoint kernel is zero, so the incidence map from the $2|E_\Gamma|$ complex sine coefficients has rank $6$. This proves the multiplicities. The complete spectrum follows from compactness and the interval solution in every case. Summing the visible families by the Gaussian identity and adding the exceptional levels proves the full trace formula.

## 3. Strictness and the first short-time coefficients

The diagonal blocks of $B_\pm$ are common real scalars $d_v I_2$. They vanish at every vertex of the mask and at vertices $1,2$ of the full graph. At vertex $0$ of the full graph the scalar is $(12\cos\eta+2)/18$. On cyclic side $\ell$ from $v$ to $v'$ the block is the quaternion matrix

$$
M_{\ell,\pm}=\frac{I_2+U_{\ell,\pm}}{\sqrt{g_vg_{v'}}}.
$$

Each such block is a positive scalar $\rho_\ell$ times a unit quaternion, with common $\rho_\ell$ in the two arms. Vertex gauges along the two tree sides make their blocks $\rho_1I_2$ and $\rho_2I_2$. Diagonalizing the remaining unit quaternion splits the matrix into two Hermitian scalar sectors of size three. The sectors are complex conjugates, so real spectral functions have identical real diagonal entries in both sectors. In the physical frames each vertex block of such a function is therefore scalar.

Let $p_\pm(z)$ denote the characteristic polynomial in either sector and $Q_v(z)$ the diagonal cofactor of $zI-B_\pm$ in that sector. The cofactor is $(z-d_{v'})(z-d_{v''})-\rho_\ell^2$ for the side $\ell$ between the other two vertices. It is the same in both arms. Expanding the determinant gives $\prod_v(z-d_v)-\sum_\ell \rho_\ell^2(z-d_{\mathrm{opp}(\ell)})$ and the two cyclic terms $-2\operatorname{Re}(M_{1,\pm}M_{2,\pm}M_{3,\pm})$, where $\mathrm{opp}(\ell)$ is the vertex opposite side $\ell$. The cyclic product has real part $[(1+\cos\theta)^3\mp\sin^3\theta]/(g_0g_1g_2)$, since the imaginary axes are orthogonal and $ij=k$. Set $w=\sin^3\theta/(g_0g_1g_2)$. Thus $p_+(z)-p_-(z)=4w>0$. At the largest root of $p_+$ the polynomial $p_-$ is negative and tends to positive infinity at the right. Hence the largest root in arm $-$ is strictly larger. Proposition 2.1 and the strict decrease of $\arccos(\xi)^2$ on $(-1,1)$ give the ground gap.

The Jacobi triple product for $0<q<1$ gives

$$
\Psi_t(\xi)=
\prod_{m\ge1}(1-q^{2m})(1+2q^{2m-1}\xi+q^{4m-2}).
$$

For $\xi\in[-1,1]$ each affine factor has positive slope and is bounded below by $(1-q^{2m-1})^2>0$. A third derivative of a partial product is a sum of nonnegative terms. The term differentiating precisely the first three affine factors has a strictly positive limit, since the remaining factors have a positive product by summability. Local uniform convergence on compact complex sets follows from the same geometric bounds and gives convergence of the derivatives. Therefore $\Psi_t'''(\xi)>0$ throughout the spectral interval at every $t>0$.

In either sector the difference of the diagonal resolvents is

$$
\frac{Q_v(z)}{p_-(z)}-\frac{Q_v(z)}{p_+(z)}
 =4w\,\frac{Q_v(z)}{p_-(z)}\frac{1}{p_+(z)} .
$$

Write $\mu_j^\pm$, $j=1,2,3$, for the sector roots counted with multiplicity. The diagonal spectral measure in arm $-$ gives $Q_v(z)/p_-(z)=\sum_j\omega_{vj}/(z-\mu_j^-)$, where $\omega_{vj}\ge0$ and $\sum_j\omega_{vj}=1$. The contour formula for $\Psi_t$ applied to this resolvent difference yields the exact scalar diagonal gap

$$
D_v(t)=4w\sum_j\omega_{vj}[\mu_j^-,\mu_1^+,\mu_2^+,\mu_3^+]\Psi_t.
$$

The bracket is the third divided difference, obtained by integrating $\Psi_t(z)$ over the product of the four corresponding linear factors with the usual factor $1/(2\pi i)$. Repeated nodes use the Hermite limit. All nodes lie in $(-1,1)$. The divided difference is positive by $\Psi_t'''>0$, including repeated nodes by the integral formula over the simplex. Thus $D_v(t)>0$ and the vertex block gap of $H(t)$ is $D_v(t)I_2/(g_v\sqrt{\pi\tau t})$. The exact relative traces are

$$
\Delta\operatorname{Tr}H(t)=\frac{2}{\sqrt{\pi\tau t}}\sum_v\frac{D_v(t)}{g_v},
\qquad
\Delta\operatorname{Tr}e^{-t\mathcal A}
 =\frac{\tau}{\sqrt{\pi\tau t}}\sum_v D_v(t).
$$

The common Dirichlet terms cancel from the second expression.

The diagonal block moments in the two arms agree through degree two because the diagonal and the squared side magnitudes agree. In degree three all closed walks other than the two cyclic triangles use only scalar diagonals and backtracking pairs. The triangles contribute twice the real part of their product at each vertex. Cyclic invariance of the real part thus gives $(B_-^3-B_+^3)_{vv}=4wI_2$. Since $T_3(\xi)=4\xi^3-3\xi$, the first term of $D_v(t)$ is $32w q^9$. For $n\ge4$, $|T_n(\xi)|\le1$ on both spectra, so the remaining series contributes $O(q^{16})$ as $t\downarrow0$. The vertex coefficient before $q^9/\sqrt{\pi\tau t}$ is $64w\sum_v g_v^{-1}$ and the full coefficient is $96\tau w$. Substitution of $(4,4,4)$ and $(18,4,4)$ proves the coefficients in Theorem 1.1.

## 4. Provenance

The December 1, 2026 manuscript *The same masked Wilson ambiguity in a covariant metric-graph diffusion* is archived as `continuum-su2-wilson-heat-transfer.txt` with SHA-256 `392b854ad09b33f576f79fd081f6d51f344a8a07551bb9cc23858960dba38e09`. The independent review *Independent audit of continuum-su2-wilson-heat-transfer.txt* is archived as `continuum-su2-wilson-audit-20261201/audit.txt` with SHA-256 `9990d51bbd21bb5acdcfdd2a28666e63409cdace69b8319ead680e923eec1cec`. The review identifies its earlier input by SHA-256 `e46d8630315306ba53d56628f909e5953c105db120e6164e43e5f35c02cf17d9`. Its §§5–6 derive the normalized formulas on the original nested graphs and the final section of the transfer records that derivation. The finite transport and scalar periodization come from the two previously published companions. [Finite SU(2) Wilson companion](FINITE_SU2_WILSON_AMBIGUITY_AND_HEAT.md) · [Passive metric-graph diffusion](PASSIVE_METRIC_GRAPH_DIFFUSION.md)

## 5. Positive conductances on the same nested graphs

**Theorem 5.1 (Weighted extension).** Give the reference edge and marked edge on side $\ell$ arbitrary fixed positive conductances $\alpha_\ell,\beta_\ell$ respectively. Give each exterior loop an arbitrary positive conductance. Use the same weights in the two arms and keep each of the six conductances when passing to the full graph. Each edge of conductance $c_e$ has length one, conductivity $c_e$ and capacity density $\tau c_e$. Then the strict ground gap, the strict diagonal vertex heat gaps and the strict full heat trace gap of Theorem 1.1 hold on both graphs. Define $g_v$ as the weighted degree of vertex $v$ counting both ends of a loop and put

$$
w=\frac{\beta_1\beta_2\beta_3\sin^3\theta}{g_0g_1g_2}.
$$

The first coefficients before $q^9/\sqrt{\pi\tau t}$ are $64w\sum_v g_v^{-1}$ for the vertex trace and $96\tau w$ for the full trace, with the same $O(q^{16}/\sqrt t)$ remainder at fixed weights, $\theta$ and $\tau$.

*Proof.* Use the weighted form $\sum_e c_e\int_0^1\|(\partial_x+A_e)u_e\|^2\,dx$ and Hilbert measure $\tau c_e\,dx$ on edge $e$. The interior equation and the endpoint interpolation are the same as in §2 since the ratio of conductivity to density is $1/\tau$. Multiplying each conormal by $c_e$ gives the formula for $K(s)$ with the weighted $L$ and $G$. The two sign energies for $I\pm B$ are weighted by the same positive $c_e$, so their kernels are again zero by the parallel relations. The form still has compact embedding and bounded vertex evaluation. At the exceptional levels each incidence column is scaled by $c_e>0$, preserving rank and zero vertex trace. Thus the three formulas of Proposition 2.1 apply with weighted $B$ and $G$.

On side $\ell:v\to v'$ replace the numerator of $M_{\ell,\pm}$ by $\alpha_\ell I_2+\beta_\ell U_{\ell,\pm}$. Its modulus is positive and independent of the arm, as its square before degree normalization is $\alpha_\ell^2+\beta_\ell^2+2\alpha_\ell\beta_\ell\cos\theta$. The diagonal block at any vertex is the sum of $c_e(U_e+U_e^\dagger)/g_v$ over its loops, which is scalar and common since each loop in the finite pair has the same angle in both arms. The tree gauges and the common cofactor calculation thus apply. The cyclic product has real part

$$
\frac{\prod_\ell(\alpha_\ell+\beta_\ell\cos\theta)\mp\beta_1\beta_2\beta_3\sin^3\theta}{g_0g_1g_2},
$$

because pairwise products of distinct imaginary axes contribute zero real part. Therefore $p_+-p_-=4w>0$, giving the strict ground inequality by the largest-root argument. The same resolvent calculation yields $D_v(t)$ of §3 with the weighted sector roots and weights. Its strict positivity and the two exact relative trace formulas follow with the corresponding degrees. The cyclic moment computation still gives $(B_-^3-B_+^3)_{vv}=4wI_2$, so the Chebyshev expansion yields the asserted coefficients. This extension uses the same transports, edge cuts, cellular attachments and designated erasure.

## 追加锚（本行以下为增补区）
