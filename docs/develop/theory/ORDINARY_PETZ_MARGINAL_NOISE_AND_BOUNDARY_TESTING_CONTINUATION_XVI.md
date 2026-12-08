# Ordinary Petz Marginal Noise and Boundary Testing — Continuation XVI

> Machine contract: `generic-v1`; locators are computed from these bytes.
> This reference-input volume is append-only after publication: preserve
> existing text and numbering; place corrections after the final append anchor.
> Ordinary mathematical proof is asserted, not Lean/kernel verification or freezing.

## Position, conventions and provenance

Intended filename: `ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_XVI.md`.
Continues [XV §985](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_XV.md)
at merged Theory revision `ad897e5ec59591d8be4ed24e2fc0337ad6cd7ae3`.
The local canonical XV bytes agree with that revision, with SHA-256
`988c3d27c107ea0466574d1522db44c959d41181dcd943babcc6bf2e2bf89dee`.

Skill context: `theory-volume-template`, NEW-volume shape. The owner supplied the finite and von Neumann strategies; the Pro audit identified
domain, measure-transfer, root-comparison and limiting obligations, without checking
the entire finite input. The Codex editor checked those inputs and supplies the
closures below in a serial handoff, with no new independent seat or consensus vote.

Use natural logarithms and the full predual norm. For a von Neumann algebra $M$, use Haagerup $L^p(M)$, with $h_\omega\in L^1(M)_+$ representing a normal positive
functional, $\operatorname{tr}(h_\omega)=\omega(1)$, and
$\langle X,Y\rangle=\operatorname{tr}(X^*Y)$ on $L^2(M)$.
Here $\operatorname{tr}$ is the Haagerup functional, **not** the semifinite trace
of the crossed product. Sums and products of affiliated operators mean their
closures in its measurable $*$-algebra. Hölder makes every displayed product
of two $L^2$ elements an $L^1$ element; distributivity there justifies the square
expansions. Positive $L^2$ elements have nonnegative real pairing.
For positive affiliated operators, square-root order is the closed-form
Löwner–Heinz inequality: resolvent order and
$t^{1/2}=\pi^{-1}\int_0^\infty t(s+t)^{-1}s^{-1/2}\,ds$ prove it by truncated
integrals. The order of positive measurable sums agrees with this form order.
References [H1–H2] below specify the analytic framework, including corners.

## 986. Matched-marginal product sources over arbitrary von Neumann environments

**Theorem 986.1 (Uniform ordinary-Petz collapse, including type III).**
There are absolute $C<\infty$ and $q_0\in(0,1/2)$ such that, for every von Neumann
algebra $M$, the following holds. Let $\tau$ be a normal state on $M$,
$N=\mathbb M_2\overline\otimes M$, $0<q<q_0$, $h=1-q$,
$Q=\operatorname{diag}(q,h)$, and $P$ any retained density matrix. Let $B$ be
the $L^1(N)$ density of a normal state with both actual marginals

$$
 B(x\otimes1)=\operatorname{Tr}_2(Qx),\qquad B(1\otimes y)=\tau(y).
 \tag{986.1}
$$

Put $A=P\otimes h_\tau$, $D=Q\otimes h_\tau$ and

$$
 R=B^{1/2}(Q^{-1/2}PQ^{-1/2}\otimes1)B^{1/2},\quad
 \Delta=D_{\rm Araki}(A\Vert B)-D(P\Vert Q)<\infty,\quad
 e=\|R-A\|_1,\quad L=\log(1/q).
 \tag{986.2}
$$

Then $R$ is the ordinary Petz return for restriction to the retained algebra,
$\operatorname{tr}R=1$, $\Delta\ge0$, and

$$
 e\le2(1+C L^{-1/2})\sqrt\Delta.
 \tag{986.3}
$$

No environmental dimension, spectral-floor or positive-loss assumption is imposed.
Singular normal states and $\Delta=o(q)$ are included. If $\mathcal C_{\rm vN}(q)$
is the supremum of $e^2/\Delta$ over these data with $\Delta>0$, then
$\lim_{q\downarrow0}\mathcal C_{\rm vN}(q)=4$.

**Lemma 986.2 (Exact supported right-column Tomita graph).**
Assume $\tau$ and $B$ faithful, set $Z=h_\tau^{1/2}$,
$\sigma=I_2\otimes\tau$ (mass two), $\xi_\sigma=I_2\otimes Z$ and
$T_0=\Delta_{B,\sigma}$ on $\mathcal H=L^2(N)$. Then

$$
 \|\xi_\sigma\|_2^2=2,\quad \|\xi_B\|_2^2=1,\qquad
 T_0^{1/2}(x\xi_\sigma)=\xi_Bx\quad(x\in N).
 \tag{986.4}
$$

For $P=|\psi\rangle\langle\psi|$, put $r=P\otimes1$ and let $R_r$ mean
right multiplication by $r$. The **preclosed** supported relative Tomita graph is

$$
 S_{B,A,0}(x\xi_A+\eta)=r x^*\xi_B,\qquad
 x\in N,\quad\eta\in(1-R_r)\mathcal H.
 \tag{986.5}
$$

Its restriction to $R_r\mathcal H$ has core
$\mathcal K_r=\{y\xi_\sigma:y=yr\in N\}$; there $y\xi_\sigma=y\xi_A$,
$S_{B,A,0}(y\xi_\sigma)=y^*\xi_B$ and
$\Delta_{B,A}^{1/2}(y\xi_\sigma)=\xi_By$.
Consequently $\Delta_{B,A}|_{R_r\mathcal H}=T_0|_{R_r\mathcal H}$.
With $e_i=|i\rangle\langle L|\otimes1$, $z_i=e_i\xi_\sigma$ and
$T=T_0|_{\mathcal H e_{LL}}$, the vectors $z_L,z_H$ are orthonormal and

$$
 \mu_{ij}(d\lambda)=\langle z_i,E_T(d\lambda)z_j\rangle,\qquad
 \int d\mu_{ij}=\delta_{ij},\quad
 \int\lambda\,d\mu_{ij}=q_i\delta_{ij},\quad(q_L,q_H)=(q,h).
 \tag{986.6}
$$

For $z=\sum_i\psi_i z_i$,
$D_{\rm Araki}(A\Vert B)=-\langle z,\log T\,z\rangle$.

*Proof.* The faithful Tomita core sends $x\xi_\sigma$ to $x^*\xi_B$;
its closure is $JT_0^{1/2}$, with $JX=X^*$. This proves (986.4).
The retained matrix algebra lies in the centralizer of $\sigma$.
For each retained matrix $c$, $(x\xi_\sigma)c=xc\xi_\sigma$, and (986.4)
is equivariant under right $c$. Both $c$ and $c^*$ preserve this graph core;
taking closures shows strong commutation with $T_0^{1/2}$ and its spectral
projections. In particular $R_r$ reduces it and projects its core onto
$\mathcal K_r$. The supported definition [H1, §2.1, (2.1)] is exactly (986.5):
write $y=xr$ to obtain its asserted restriction. The two closed restrictions
therefore agree by closure of the common graph core, not just by agreement
on a dense set. Right multiplication by $v=|\psi\rangle\langle L|\otimes1$
is an isometry from $\mathcal H r$ onto $\mathcal H e_{LL}$, sends $\xi_A$ to
$z=v\xi_\sigma$, and intertwines the functional calculi. This proves the
entropy formula, with supported logarithms. Finally
$T^{1/2}z_i=\xi_Be_i$; its pairwise inner products are
$\operatorname{tr}(e_i^*Be_j)=q_i\delta_{ij}$ by (986.1).
Only $z_i\in\operatorname{Dom}T^{1/2}$ is used, not $\operatorname{Dom}T$. $\square$

**Lemma 986.3 (Reusable positive relative-modular integral).**
Let $T$ be positive injective selfadjoint, and let orthonormal $z_1,z_2$ in
$\operatorname{Dom}T^{1/2}$ satisfy (986.6), with any $q_1,q_2>0$.
For $\|\psi\|=1$, $z=\sum_i\psi_i z_i$, assume
$\int|\log\lambda|\,d\mu_z<\infty$. Then

$$
 \begin{aligned}
 \mathcal D_T&:=\sum_i|\psi_i|^2\log q_i-\langle z,\log T\,z\rangle\\
 &=\int_0^\infty\left[\langle z,(s+T)^{-1}z\rangle
                    -\sum_i\frac{|\psi_i|^2}{s+q_i}\right]ds\\
 &=\int_0^\infty\sum_{ij}\bar\psi_i\psi_j
       \int\frac{(\lambda-q_i)(\lambda-q_j)}
       {(s+\lambda)(s+q_i)(s+q_j)}\,d\mu_{ij}(\lambda)\,ds\ \ge0.
 \end{aligned}\tag{986.7}
$$

Both $s$-integrands agree and are nonnegative. In Lemma 986.2, finite true loss
gives log-integrability and $\mathcal D_T=\Delta$.

*Proof.* Set $\nu_0=\mu_{11}+\mu_{22}$. Radon–Nikodym gives
$d\mu_{ij}=m_{ij}\,d\nu_0$, with $m\succeq0$ and $\operatorname{Tr}_2m=1$
almost everywhere. Indeed every scalar quadratic measure is positive;
apply this on a countable dense set of coefficient vectors. The kernel in
the last line of (986.7) is a real outer product divided by $s+\lambda$.
Thus its contraction with $m$ and $\psi$ is nonnegative. Its entries grow
at most $C_s(1+\lambda)$; (986.6) and PSD Cauchy–Schwarz ensure integrability.
The exact scalar identity

$$
 \frac{(\lambda-q_i)(\lambda-q_j)}{(s+\lambda)(s+q_i)(s+q_j)}
 =\frac1{s+\lambda}+\frac{\lambda-s-q_i-q_j}{(s+q_i)(s+q_j)}
 \tag{986.8}
$$

and the two moments prove equality of the integrands. Integrate first over
$[a,b]\subset(0,\infty)$. Subtracting the reference $(s+1)^{-1}$ within each
probability measure makes the logarithmic primitive have absolute value
at most $|\log\lambda|$. Dominated convergence as $a\downarrow0,b\uparrow\infty$
gives the first line of (986.7); monotone convergence applies to its positive
remainder. In the physical application $\log^+\lambda\le\lambda$ is integrable
by the first moment; finite Araki entropy then gives $\log^-$ integrability.
Also $D(P\Vert Q)=-\sum_i|\psi_i|^2\log q_i$ for pure $P$.
No environmental entropy is subtracted. $\square$

**Lemma 986.4 (Second root inequality in Haagerup $L^2$).**
If $S_0,H_0\in L^2(M)_+$, $Y_0=Y_0^*\in L^2(M)$ and
$H_0^2=S_0^2+S_0Y_0+Y_0S_0$ in $L^1(M)$, then
$\|H_0-S_0\|_2\le2\|Y_0\|_2$.

*Proof.* Put $A_0=|S_0+Y_0|$. In the measurable algebra,
$A_0^2=H_0^2+Y_0^2$, so $A_0\ge H_0$; also $A_0\ge S_0+Y_0$.
These elements belong to $L^2$ by homogeneity and their $L^1$ squares.
The positive $L^2$ pairing gives
$\operatorname{tr}(S_0A_0)\ge\operatorname{tr}(S_0(S_0+Y_0))$ and
$\operatorname{tr}(H_0A_0)\ge\operatorname{tr}(H_0^2)$. Hence

$$
 \begin{aligned}
 \|A_0-S_0\|_2^2
 &=\operatorname{tr}(A_0^2+S_0^2)-2\operatorname{tr}(S_0A_0)
 \le\operatorname{tr}(Y_0^2),\\
 \|A_0-H_0\|_2^2
 &\le\operatorname{tr}(A_0^2-H_0^2)=\operatorname{tr}(Y_0^2).
 \end{aligned}\tag{986.9}
$$

Triangle inequality proves the claim using finite Haagerup pairings, without
a core trace, inverse Sylvester map or modulus-Lipschitz assertion. $\square$

### 986.1 Proof of Theorem 986.1: normalization and scalar-to-measure transfer

First assume $\tau,B$ faithful and $P=|\psi\rangle\langle\psi|$.
Identify the first right column with $L^2(M)^2$ and set

$$
 \begin{gathered}
 B^{1/2}=\begin{pmatrix}S&K\\K^*&H\end{pmatrix},\quad
 E_0=S-\sqrt q Z,\quad F_0=H-\sqrt h Z,\quad
 p=|\psi_L|^2,\ a=\psi_L/\sqrt q,\ b=\psi_H/\sqrt h,\\
 U=\binom{\psi_LZ}{\psi_HZ},\quad
 V=B^{1/2}\binom{a1}{b1},\quad
 C_L=a\binom{E_0}{K^*},\quad C_H=b\binom K{F_0},\quad C=C_L+C_H=V-U,\\
 UU^*=A,\quad VV^*=R,\quad
 \|U\|_2^2=\|V\|_2^2=\operatorname{tr}R
 =\operatorname{tr}\bigl(B(Q^{-1/2}PQ^{-1/2}\otimes1)\bigr)=1.
 \end{gathered}\tag{986.10}
$$

The last equality uses the first marginal and **unnormalized** retained trace;
the same formula normalizes $R$ for arbitrary $P$.
Pairing with a bounded joint observable identifies its adjoint as the
$B$-Petz transpose of the retained inclusion; thus (986.2) is the ordinary
return. Data processing for this inclusion gives $\Delta\ge0$ [H1, Thm. 4.1(iv)].
Hölder gives $e\le2\|C\|_2$ and also
$R-A=CU^*+UC^*+CC^*$ in $L^1(N)$.

By (986.4), $C_i=\psi_i(q_i^{-1/2}T^{1/2}-1)z_i$.
Let $d\eta_{ij}=\langle C_i,E_T(d\lambda)C_j\rangle$, $\nu=\eta_{LL}+\eta_{HH}$
and $d\eta_{ij}=n_{ij}\,d\nu$; $\nu$ is finite and
$n\succeq0$, $\operatorname{Tr}_2n=1$ almost everywhere (the zero measure is harmless).
Define $\ell(t)=\log t/(t-1)$, continuously at $1$, and

$$
 \begin{gathered}
 F(s,t)=\frac{\ell(s)-\ell(t)}{t-s}
       =\int_0^\infty\frac{dw}{(1+w)(w+s)(w+t)},\quad J(r,t)=rtF(r,t),\\
 I(t)=\frac{t}{1-t}+\frac{t^2\log t}{(1-t)^2},\quad I(1)=\tfrac12,\quad
 J(t,t)=I(t),\quad h_c(w)=c/(w+c),\quad\mathcal K=L^2(dw/(1+w)),\\
 r=\sqrt{q/\lambda},\quad t=\sqrt{h/\lambda},\quad
 \gamma=\frac{2rt\log(t/r)}{t^2-r^2}
        =\frac{x}{\sinh x},\quad x=\tfrac12\log(h/q),\\
 G(\lambda)=\begin{pmatrix}1+2I(r)&\gamma+2J(r,t)\\
                            \gamma+2J(r,t)&1+2I(t)\end{pmatrix},\qquad
 \Delta=\int\bigl(G_{LL}n_{LL}+G_{HH}n_{HH}
                       +2G_{LH}\operatorname{Re}n_{LH}\bigr)\,d\nu.
 \end{gathered}\tag{986.11}
$$

Every coefficient follows from (986.7): use
$(\lambda-q_i)\psi_i z_i=\sqrt{q_i}(\sqrt\lambda+\sqrt{q_i})C_i$
in spectral calculus, without dividing at $\lambda=q_i$.
After $s=\lambda w$, the coefficient is
$rt(1+r)(1+t)F(r^2,t^2)=\gamma+2J(r,t)$; its diagonal limit is $1+2I(r)$.
This is exactly XV (980.5), its following coefficient calculation, and (980.7),
with relative spectral variable $\lambda$ and all removable values continuous.
Factor each PSD $n$ into at most two scalar Gram rows $(u,v)$.
Their energies are
$E=|u|^2+|v|^2+2\gamma\operatorname{Re}(\bar uv)+2\|u h_r+v h_t\|_{\mathcal K}^2$.
Thus each scalar quadratic inequality transfers pointwise and then by integration.
Tonelli applies to the positive resolvent remainder and Gram term; (986.7)
proves their finite total. In particular, writing $u_2=\|C_L\|_2$, $v_2=\|C_H\|_2$,

$$
 \begin{gathered}
 E\ge(1-\gamma)(|u|^2+|v|^2),\qquad
 E\ge|v+\gamma u|^2+(1-\gamma^2)|u|^2,\\
 u_2^2+v_2^2\le\Delta/(1-\gamma),\quad
 u_2^2\le\Delta/(1-\gamma^2),\quad \|C\|_2^2\le2\Delta/(1-\gamma).
 \end{gathered}\tag{986.12}
$$

### 986.2 Screened rows and the physical test column

On $\lambda\le\sqrt q$, put $s_0=\max(1,r)$; then
$t/s_0\ge\sqrt h\,q^{-1/4}$. For small absolute $q_0$,
$\log((1+t)/(1+s_0))\ge L/8$, and on $[s_0,t]$ one has $h_t\ge1/2$ and
$\int_{s_0}^\infty h_r^2\,dw/(1+w)\le r^2/(2s_0^2)\le1/2$.
The triangle inequality squared gives the second row estimate

$$
 \frac{|v|^2}{4}\log\frac{1+t}{1+s_0}
 \le2\|u h_r+v h_t\|_{\mathcal K}^2+|u|^2
 \le(1+(1-\gamma)^{-1})E.
 \tag{986.13}
$$

The PSD transfer therefore gives $\|\Pi C_H\|_2^2\le c\Delta/L$ for
$\Pi=\mathbf1_{(0,\sqrt q]}(T)$. For a single contraction $W_0\in M$,
take the physical column $W=(W_0Z,0)^{\mathsf T}$. It is in the Tomita core and

$$
 \|W\|_2\le1,\quad \|T^{1/2}W\|_2^2
 =\operatorname{tr}(B_{LL}W_0W_0^*)\le q,\quad
 \|(1-\Pi)W\|_2^2\le\sqrt q,\quad
 \langle W,C_H\rangle=\operatorname{tr}(W_0^*bKZ).
 \tag{986.14}
$$

Cauchy–Schwarz on $\Pi,1-\Pi$, (986.12), and $L^1/M$ duality give
$\|bKZ\|_1\le c(L^{-1/2}+q^{1/4})\sqrt\Delta$.
With $D_H=(bK,0)^{\mathsf T}$ and output columns $U_L,U_H$ of $U$,
the off-diagonal $L^1$ block identity and Hölder give

$$
 \delta_H:=\|D_HU^*+UD_H^*\|_1
 \le2|\psi_H|\|bKZ\|_1+2\sqrt p\,\|D_H\|_2
 \le c(L^{-1/2}+q^{1/4}+\sqrt p)\sqrt\Delta.
 \tag{986.15}
$$

### 986.3 Both near-high branches, with the diagonal symmetrization

Suppose $p\le qL$ and $\Delta\le\sqrt q$; then $|b|\ge1/2$ for small $q$.
The actual marginals give $\|S\|_2,\|K\|_2\le\sqrt q$ and the $L^1$ identities

$$
 \begin{gathered}
 Z^2=S^2+KK^*+K^*K+H^2,\quad N_0=S^2+KK^*+K^*K,\\
 \sqrt h(F_0Z+ZF_0)=qZ^2-N_0-F_0^2,\qquad
 \|N_0-qZ^2\|_1\le2\sqrt q(\|E_0\|_2+\|K\|_2).
 \end{gathered}\tag{986.16}
$$

Indeed $S^2-qZ^2=E_0S+\sqrt q ZE_0$, and the two $K$ squares have total
$L^1$ norm $2\|K\|_2^2$. This establishes (986.16) by Hölder without commutation.
If $|a|>q^{1/4}$, use
$\|E_0\|_2+\|K\|_2\le\sqrt2 u_2/|a|$ and $\|F_0\|_2\le v_2/|b|$ to get
$\|F_0Z+ZF_0\|_1\le c(q^{1/4}\sqrt\Delta+\Delta)$.
For $G_H=(0,bF_0)^{\mathsf T}$ the exact high diagonal is

$$
 G_HU_H^*+U_HG_H^*
 =\begin{pmatrix}0&0\\0&(|\psi_H|^2/\sqrt h)(F_0Z+ZF_0)\end{pmatrix}.
 \tag{986.17}
$$

The coefficient is real for complex $\psi$. Split $C_H=D_H+G_H$, use (986.15),
and bound the remaining $G_H,U_L$ pairing by $2\sqrt p\,v_2$.
Keep the full quadratic remainder $CC^*$; this yields
$e\le2u_2+c(L^{-1/2}+q^{1/4}+\sqrt p+\sqrt\Delta)\sqrt\Delta$.
If $|a|\le q^{1/4}$, instead retain $C'=C_L+G_H$ in the linear term only.
The remaining cross term is in the lower output coordinate, between $aK^*$
and $bF_0$, so

$$
 \begin{aligned}
 \|C'\|_2^2&\le u_2^2+v_2^2+2|ab|\|K\|_2\|F_0\|_2
 \le u_2^2+v_2^2+2(|a|/|b|)v_2^2
 \le\frac{1+4q^{1/4}}{1-\gamma}\Delta,\\
 e&\le2\|C'\|_2+\delta_H+\|C\|_2^2.
 \end{aligned}\tag{986.18}
$$

The remainder is still $CC^*$, not $C'C'^*$. Since
$\gamma=O(L\sqrt q)$, $\sqrt p\le\sqrt{qL}$ and $\sqrt\Delta\le q^{1/4}$,
both branches prove (986.3), with absolute constants, also at $a=0$.
No division by $\Delta$ or lower loss cutoff occurs.

### 986.4 Large loss and large low-source mass: the actual $L^1$ squares

Write $k=\|K\|_2$ and $e_0=\|E_0\|_2$. First $H^2\le Z^2$ implies
$H\le Z$, whence $\operatorname{tr}(HZ)\ge\operatorname{tr}(H^2)=h-k^2$.
Consequently

$$
 k^2+\|F_0\|_2^2=2h-2\sqrt h\operatorname{tr}(HZ)
 \le2h(1-\sqrt h)+2\sqrt h k^2\le3q,
 \qquad e\le2\left[\sqrt{\frac\Delta{1-\gamma^2}}
                         +\sqrt{\frac{3(1-p)q}{h}}\right].
 \tag{986.19}
$$

Here $k^2\le q$ and (986.12) were used. For $\Delta>\sqrt q$ its relative
error over $2\sqrt\Delta$ is $O(\gamma^2+q^{1/4})=O(L^{-1/2})$.
For the remaining large-$p$ branch put $\eta=\sqrt{q/h}$ and

$$
 \begin{gathered}
 S_0=\sqrt h Z,\quad Y_0=-\eta E_0,\qquad
 H_0=(H^2+KK^*+K^*K+E_0^2)^{1/2},\\
 H_0^2=Z^2-S^2+E_0^2
       =hZ^2-\sqrt q(ZE_0+E_0Z)
       =S_0^2+S_0Y_0+Y_0S_0.
 \end{gathered}\tag{986.20}
$$

Each square and mixed product here is in $L^1(M)$, and every root is in
$L^2(M)$ with the stated homogeneity. Thus Lemma 986.4 applies:
$\|H_0-S_0\|_2\le2\eta e_0$. Also $H_0\ge H$, and the positive pairing gives
$\|H_0-H\|_2^2\le\operatorname{tr}(H_0^2-H^2)=e_0^2+2k^2$. Therefore
$\|F_0\|_2\le(1+2\eta)e_0+\sqrt2 k$.
The largest eigenvalue of
$\left(\begin{smallmatrix}(1+2\eta)^2&\sqrt2(1+2\eta)\\
\sqrt2(1+2\eta)&3\end{smallmatrix}\right)$ is $K_\eta^2\le6+3\sqrt3$
(the exact formula is XV (983.2)). For $0<p<1$ this proves
$v_2\le K_\eta\eta\sqrt{(1-p)/p}\,u_2$.
Let $c_0=\operatorname{Re}\langle C_L,C_H\rangle$. The bare transferred energy
gives $\Delta\ge u_2^2+v_2^2+2\gamma c_0$. If $c_0\le0$, then
$\|C\|_2^2\le\Delta$; otherwise use $c_0\le u_2v_2$ and
$r/(1+r^2)$ increasing for $0\le r\le1$ to obtain, with
$\beta=\min(1,K_\eta\eta\sqrt{(1-p)/p})$,

$$
 e^2\le4\frac{1+\beta^2+2\beta}{1+\beta^2+2\gamma\beta}\Delta
 \le4(1+2\beta)\Delta.
 \tag{986.21}
$$

For $qL<p<1$, $\beta\le\sqrt{6+3\sqrt3}/\sqrt{hL}$, proving (986.3).
For $p=1$, $C_H=0$ and the row bound gives $e\le2\sqrt\Delta$.
These branches exhaust pure sources and finite losses; at zero loss, (986.12)
gives $C_L=C_H=0$ and $R=A$.

### 986.5 Donald splitting, supported limit and sharpness

For a mixed retained $P=\sum_jw_jP_j$ use its positive eigenvalues and
orthogonal pure projectors. Put $A_j=P_j\otimes h_\tau$. The exact Donald identity is

$$
 \sum_jw_jD_{\rm Araki}(A_j\Vert B)
 =D_{\rm Araki}(A\Vert B)+\sum_jw_jD_{\rm Araki}(A_j\Vert A),\qquad
 D_{\rm Araki}(A_j\Vert A)=-\log w_j.
 \tag{986.22}
$$

Here is a direct supported-graph verification for this use, so no finite entropy
of $\tau$ is presumed. On the $j$th right column $\xi_A=\sqrt{w_j}\xi_{A_j}$;
the graph (986.5) therefore gives
$\Delta_{B,A}|_{\mathcal H P_j}=w_j^{-1}T_0|_{\mathcal H P_j}$.
The columns reduce these operators, so the logarithmic expectation is
$D(A\Vert B)=\sum_jw_j[D(A_j\Vert B)+\log w_j]$.
Their positive logarithmic parts are finite by (986.6); finiteness of the
left side forces every positively weighted component entropy finite.
This proves (986.22) without an infinity cancellation. The retained Donald
identity has exactly the same $-\log w_j$ terms. Subtracting gives
$\Delta(P)=\sum_jw_j\Delta(P_j)$. Linearity of $R$ and scalar Jensen then give
$e(P)\le\sum_jw_je(P_j)\le2(1+CL^{-1/2})\sqrt{\Delta(P)}$.

For arbitrary $\tau$, let $s=s(\tau)$. Positivity and the second marginal give
$B=(I_2\otimes s)B(I_2\otimes s)$, so first pass to $sMs$, on which $\tau$
is faithful; this corner is $\sigma$-finite even if $M$ is not.
For singular $B$ of finite loss take $B_\varepsilon=(1-\varepsilon)B+\varepsilon D$.
It is faithful there, preserves both exact marginals, and convexity in the
second argument, data processing and lower semicontinuity [H1, Thm. 4.1] give

$$
 0\le\Delta_\varepsilon\le(1-\varepsilon)\Delta,\qquad
 \Delta_\varepsilon\longrightarrow\Delta,
 \quad D_{\rm Araki}(A\Vert D)=D(P\Vert Q).
 \tag{986.23}
$$

The standard-cone Powers–Størmer estimate [H2, Thm. 3.12, Lem. 3.15] gives
$\|B_\varepsilon^{1/2}-B^{1/2}\|_2^2\le\|B_\varepsilon-B\|_1\to0$.
For fixed $q$, $X=Q^{-1/2}PQ^{-1/2}\otimes1$ is bounded, and Hölder gives
$\|R_\varepsilon-R\|_1\le2\|X\|\|B_\varepsilon^{1/2}-B^{1/2}\|_2\to0$.
Thus (986.3) passes with unchanged constants. No continuity of modular logarithms or approximation of type III by matrices is used.
Finally the exact two-flag family XV (985.19), equivalently (983.19)–(983.21),
has both marginals, $q=\delta/(1+\delta)$, $t^2=\delta^r$ for any fixed $r>0$,
$\Delta\sim\delta^r$ and $e^2/\Delta\to4$. It belongs to the present class;
together with the uniform upper bound this proves the supremum limit. $\square$

### 986.6 Literature, scope and verification boundary

| Source | Precise use and status |
| --- | --- |
| [H1] F. Hiai, *Quantum f-divergences in von Neumann algebras I. Standard f-divergences*, [arXiv:1805.02050v1](https://arxiv.org/abs/1805.02050v1), §2.1 (2.1)–(2.2), §2.2, Thm. 4.1(i),(ii),(iv), App. A.1 | `literature-attested`: supported relative Tomita convention, entropy functional calculus, lower semicontinuity, convexity, data processing and Haagerup realization. |
| [H2] F. Hiai, *Lectures on Selected Topics in von Neumann Algebras*, [arXiv:2004.02383](https://arxiv.org/abs/2004.02383), Thm. 3.12/Lem. 3.15; Prop. 4.10/Thm. 4.12; Def. 11.6, Prop. 11.20, Thm. 11.22, Prop. 11.24/11.29, Thm. 11.30, Rem. 11.31 | `literature-attested`: standard-cone continuity, measurable closed-product algebra, Haagerup functional/cyclicity/Hölder/duality/positive pairing/standard form/corners, respectively. |
| H. Araki, *Relative entropy for states of von Neumann algebras II*, Publ. RIMS **13** (1977), 173–192, [DOI:10.2977/prims/1195190105](https://doi.org/10.2977/prims/1195190105), §2 | `literature-attested`: original nonfaithful relative-modular construction underlying [H1, §2.1]. |
| XV at the displayed merged revision, (980.5)–(980.7), (981.4)–(981.9), (983.2)–(983.13), §985 | `repo-derived`: scalar coefficients and finite strategy; the actual measure transfer and Haagerup square arguments are proved here. |
| Yang, *Quantum data processing equality*, [arXiv:2609.33815v2 §V.3](https://arxiv.org/html/2609.33815v2#S5.SS3) | `literature-attested`: explicitly raises general von Neumann boundary-identity extension; supplies motivation, not this quantitative theorem. |

This is a matched-marginal **product-source** theorem for the retained inclusion
$\mathbb M_2\hookrightarrow\mathbb M_2\overline\otimes M$. It proves neither Yang's
entire boundary equality nor an assertion for arbitrary normal maps or correlated
sources. The exact coefficient four away from retained collapse remains open here.
The upper theorem uses both physical marginals: (986.14) uses the retained one,
and (986.16),(986.20) use the environmental one. The proof claims no broad priority.

Owner inputs: `petz-arbitrary-von-neumann-collapse-owner-proof.txt`
(SHA-256 `65584e0e64aa5ba573d23dae1dd457254ea9e384f287beb300bf8cf74ba696c9`),
`petz-uniform-quantum-collapse-owner-proof.txt`
(`eef43da5ed6ada39d2bb1799eacfab695c12a8cd8fb06d8847cc17699cc4ce83`), and supplied
`oracle/von-neumann-audit.txt` (`afb08e63740010ae83971585697794034cd96461f64224c855bcef8c669f0340`).
The audit did not verify the finite row package; this manuscript supplies that
transfer and all listed analytic closures. Its core-trace language is corrected
here. No new independent full-proof review, formalization or official acceptance
is claimed; finite computations do not replace the infinite-dimensional proof.

## 追加锚（本行以下为增补区）

## 987. Positive normal-channel resolvent loss and common spectral truncations

This batch extends the relative-modular integral method of §986 to a normal
unital Schwarz map, and specifies which common scalar truncations have a
canonical limit when both Araki entropies are infinite. It appends to
*ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_XVI.md* at
Theory revision 2a7dc0efbbdac101344b051f97e7da7bd1f851d3, after its existing
anchor. It does not alter §986 or extend its quantitative product-source
estimate to arbitrary channels. All logarithms are natural.

### 987.1 Supported normal maps and the form-domain comparison

**Lemma 987.1 (Supported Schwarz contraction).**
Let $M,N$ be von Neumann algebras in standard form, let $\rho,\sigma$ be
normal states on $M$, and let $\Phi:N\to M$ be normal, unital and Schwarz:

$$
 \Phi(x)^\ast\Phi(x)\le\Phi(x^\ast x)\qquad(x\in N).
 \tag{987.1}
$$

Write $\rho'=\rho\circ\Phi$, $\sigma'=\sigma\circ\Phi$,
$a=\xi_\rho$, $b=\xi_{\rho'}$, $p=s_M(\rho)$ and $p'=s_N(\rho')$.
Let $P=J_MpJ_M$ and $P'=J_Np'J_N$ be the projections onto
$\overline{Ma}$ and $\overline{Nb}$, respectively. Use the supported
relative modular operators

$$
 A=\Delta_{\sigma,\rho},\qquad B=\Delta_{\sigma',\rho'},
 \tag{987.2}
$$

on the full standard Hilbert spaces, with zero extension on
$(1-P)\mathcal H_M$ and $(1-P')\mathcal H_N$. In particular, zero
eigenvalues inside these right supports are retained. Then

$$
 V(xb)=\Phi(x)a\quad(x\in N),\qquad
 V|_{(1-P')\mathcal H_N}=0
 \tag{987.3}
$$

defines a contraction $\mathcal H_N\to\mathcal H_M$, and

$$
 \begin{gathered}
 Vb=a,\qquad V^\ast a=b,\\
 V\operatorname{Dom}B^{1/2}\subseteq\operatorname{Dom}A^{1/2},\qquad
 q_A(V\eta)\le q_B(\eta)\quad(\eta\in\operatorname{Dom}B^{1/2}),
 \quad q_T(\eta)=\|T^{1/2}\eta\|^2.
 \end{gathered}
 \tag{987.4}
$$

No faithfulness or relation between the supports of $\rho$ and $\sigma$
is required.

*Proof.* Schwarz gives
$\|\Phi(x)a\|^2\le\rho(\Phi(x^\ast x))=\|xb\|^2$.
This proves well-definedness even when $xb$ has more than one
representative, and permits the asserted extension. Unitality gives
$Vb=a$. Since $a,b$ are unit vectors,
$\langle b,(1-V^\ast V)b\rangle=0$; positivity of $1-V^\ast V$
therefore gives $V^\ast Vb=b$.

For completeness, the preclosed graph defining $A$ is

$$
 S_{\sigma,\rho,0}(ya+\zeta)=p\,y^\ast\xi_\sigma,\qquad
 y\in M,\quad \zeta\in(1-P)\mathcal H_M,\qquad
 \overline S_{\sigma,\rho,0}=J_M A^{1/2}.
 \tag{987.5}
$$

Use the corresponding graph for $B$. These are the supported conventions
of [H1, §2.1, (2.1)–(2.2)]. In the Haagerup realization, they give
$A^{1/2}(ya)=\xi_\sigma yp$, and likewise for $B$.
Every vector $xb$ can be represented with $x=xp'$. On this form core,

$$
 \begin{aligned}
 q_A(V(xb))
 &=\|\xi_\sigma\Phi(x)p\|_2^2\\
 &\le \sigma(\Phi(x)\Phi(x)^\ast)
 \le \sigma(\Phi(xx^\ast))
 =\sigma'(xx^\ast)
 =\|\xi_{\sigma'}xp'\|_2^2
 =q_B(xb).
 \end{aligned}
 \tag{987.6}
$$

The second inequality is Schwarz applied to $x^\ast$. The equality
with the $B$ form uses $x=xp'$; dropping this qualification would
not give that equality in the nonfaithful case. The complement of
$P'$ has zero $B$ form and is killed by $V$.

For $\eta\in\operatorname{Dom}B^{1/2}$ take a sequence from this graph
core converging in the $B$ form norm. Inequality (987.6), also applied
to differences, makes its image Cauchy in the $A$ form norm.
Boundedness of $V$ identifies the Hilbert-space limit with $V\eta$,
and closedness of $A^{1/2}$ proves (987.4). This argument uses the
closed form domain, and makes no assertion that
$V\operatorname{Dom}B\subseteq\operatorname{Dom}A$. $\square$

### 987.2 Exact positive loss and its finite predecessor

**Theorem 987.2 (Three nonnegative resolvent terms).**
For the data of Lemma 987.1 and $t>0$, put

$$
 \begin{gathered}
 x_t=(A+t)^{-1}a,\qquad y_t=(B+t)^{-1}b,\qquad w_t=x_t-Vy_t,\\
 g(t)=\langle a,(A+t)^{-1}a\rangle
       -\langle b,(B+t)^{-1}b\rangle.
 \end{gathered}
 \tag{987.7}
$$

Then the exact identity, with its stated domains, is

$$
 \begin{aligned}
 g(t)
 &=\|(A+t)^{1/2}w_t\|^2\\
 &\quad+\bigl(\|B^{1/2}y_t\|^2-\|A^{1/2}Vy_t\|^2\bigr)\\
 &\quad+t\bigl(\|y_t\|^2-\|Vy_t\|^2\bigr)
 \ \ge\ t\|w_t\|^2\ \ge0.
 \end{aligned}
 \tag{987.8}
$$

Let $\mu(E)=\langle a,E_A(E)a\rangle$ and
$\nu(E)=\langle b,E_B(E)b\rangle$ on $[0,\infty)$. These are
probability measures, including their atoms at zero, and

$$
 \int\lambda\,d\mu=\sigma(p)\le1,\qquad
 \int\lambda\,d\nu=\sigma'(p')\le1.
 \tag{987.9}
$$

The matched-resolvent loss

$$
 \mathcal L_\Phi(\rho,\sigma)=\int_0^\infty g(t)\,dt\in[0,\infty]
 \tag{987.10}
$$

is well defined. If $D_{\rm Araki}(\rho\Vert\sigma)<\infty$, it equals
$D_{\rm Araki}(\rho\Vert\sigma)-D_{\rm Araki}(\rho'\Vert\sigma')$.
If the input entropy is infinite and the output entropy finite, it is
infinite. When both entropies are infinite, (987.10) defines a matched
extension, without assigning a value to their formal subtraction.
Moreover,

$$
 \mathcal L_\Phi=0
 \quad\Longleftrightarrow\quad x_t=Vy_t\text{ for every }t>0
 \quad\Longleftrightarrow\quad \mu=\nu.
 \tag{987.11}
$$

For consecutive normal unital Schwarz maps, $\mathcal L$ is additive
in $[0,\infty]$.

*Proof.* The resolvents give $x_t\in\operatorname{Dom}A$ and
$y_t\in\operatorname{Dom}B$. Lemma 987.1 supplies
$Vy_t\in\operatorname{Dom}A^{1/2}$. With the inner product linear in
its second variable, the cross term is

$$
 \operatorname{Re}\langle(A+t)^{1/2}x_t,(A+t)^{1/2}Vy_t\rangle
 =\operatorname{Re}\langle a,Vy_t\rangle
 =\langle b,y_t\rangle.
 \tag{987.12}
$$

Expanding the square gives (987.8). Its last two terms are
nonnegative by form domination and contraction, respectively.
In particular no undefined unbounded operator $B-V^\ast AV$ is used.
The graph at $a,b$ proves (987.9). Since the measures have equal
mass, subtracting $1/t$ from each resolvent and using
$\lambda/[t(t+\lambda)]\le\lambda/t^2$ gives
$g(t)=O(t^{-2})$ at infinity.

The negative part of $-\log\lambda$ is integrable by (987.9).
Thus the extended spectral integral
$D_{\rm Araki}(\rho\Vert\sigma)=-\int\log\lambda\,d\mu$ is
unambiguous, with $-\log0=+\infty$, and similarly for $\nu$
[H1, §2.2 and transpose symmetry]. The soft-floor calculation in
Proposition 987.3 below identifies (987.10) with the stated entropy
differences whenever that subtraction is defined.

If $\mathcal L=0$, continuity and nonnegativity of $g$ imply
$g(t)=0$ for every $t>0$, and (987.8) gives $w_t=0$. Conversely,
$x_t=Vy_t$ implies
$\langle a,x_t\rangle=\langle V^\ast a,y_t\rangle
=\langle b,y_t\rangle$. Equality $\mu=\nu$ plainly implies $g=0$.
For the reverse implication, equality of all Stieltjes transforms
determines these finite measures: products of distinct resolvents
are their divided differences, repeated factors follow by uniform
limits, and their algebra is dense in $C_0([0,\infty))$ by
Stone–Weierstrass. Finally the scalar gaps for two successive maps
telescope at each $t$; both are nonnegative, so their integrals add
by Tonelli, including infinite values. $\square$

The exact finite predecessor is the declaration
*D5.S3.Quantum.Divergence.ResolventDefectRigidity.resolvent_defect_identity_and_bound*
in the main repository file
*D5/S3/Quantum/Divergence/ResolventDefectRigidity.lean*, read at
1f2bd0d0c5f0ac9b3bdff0ddc54c5ba1b625cfc7. Its hypotheses are finite
complex matrices $A,B\succeq0$, $V^\ast V\le I$, $V^\ast AV\le B$,
a vector $b$ with $\|Vb\|=\|b\|$, and $t>0$. With
$H=A+tI$, $K=B+tI$, $a=Vb$, $x=H^{-1}a$, $y=K^{-1}b$,
$w=x-Vy$, $C=K-V^\ast HV$, and
$g=\operatorname{Re}\langle a,x\rangle-\operatorname{Re}\langle b,y\rangle$,
its statement is exactly

$$
 \begin{gathered}
 g=\operatorname{Re}\langle w,Hw\rangle+
       \operatorname{Re}\langle y,Cy\rangle,\qquad
 t\|w\|^2\le g,\\
 g=0\quad\Longleftrightarrow\quad (w=0\text{ and }Cy=0).
 \end{gathered}
 \tag{987.13}
$$

Equation (987.8) separates the finite comparison term in (987.13)
into the form defect and the norm defect. The finite file explicitly
does not establish the entropy integral, Petz equality or singular
support reduction; those are not imported as formalized conclusions.
Hiai's Theorem 4.1(iv) already supplies monotonicity for these normal
unital Schwarz maps. Here the supported-domain proof and the exact
positive decomposition are written out; general data processing is
not a priority claim.

### 987.3 Common soft and hard floors, including zero spectral mass

**Proposition 987.3 (Matched floor independence).**
For $\varepsilon>0$, define finite scalar quantities

$$
 \begin{aligned}
 S_\varepsilon&=\int-\log(\lambda+\varepsilon)\,d\mu
                 -\int-\log(\lambda+\varepsilon)\,d\nu,\\
 K_\varepsilon&=\int-\log\max(\lambda,\varepsilon)\,d\mu
                 -\int-\log\max(\lambda,\varepsilon)\,d\nu.
 \end{aligned}
 \tag{987.14}
$$

Then $S_\varepsilon=\int_\varepsilon^\infty g(t)\,dt$ increases
to $\mathcal L$ as $\varepsilon\downarrow0$, and
$K_\varepsilon\to\mathcal L$ in $[0,\infty]$ as well. The hard
difference itself is not asserted to be monotone.

More generally, let $f_\varepsilon$ be common real Borel functions
such that

$$
 \sup_{\varepsilon,\lambda\ge0}
  |f_\varepsilon(\lambda)+\log(\lambda+\varepsilon)|<\infty,\qquad
 f_\varepsilon(\lambda)+\log(\lambda+\varepsilon)\longrightarrow0
 \quad(\lambda>0).
 \tag{987.15}
$$

The differences $\int f_\varepsilon\,d\mu-\int f_\varepsilon\,d\nu$
also converge to $\mathcal L$. A fixed positive spectral lower bound
is unnecessary, and no equality of the zero atoms is assumed.

*Proof.* First integrate the resolvents over $[\varepsilon,T]$.
The mass terms cancel. The contribution
$\int\log(1+\lambda/T)\,d\mu$ tends to zero, bounded by
$T^{-1}\int\lambda\,d\mu$, and likewise for $\nu$. This proves the
formula for $S_\varepsilon$; all logarithms at positive
$\varepsilon$ are absolutely integrable by (987.9).
Monotone convergence of the nonnegative $g$ gives its limit.

The scalar difference between the soft and hard functions has
absolute value at most $\log2$ and tends to zero for every
$\lambda\ge0$. At $\lambda=0$ the two functions are identical.
Dominated convergence on each probability measure therefore gives
$K_\varepsilon-S_\varepsilon\to0$, including support mismatch and
double-infinite entropies.

For (987.15), set
$\delta_\varepsilon=f_\varepsilon+\log(\lambda+\varepsilon)$.
Dominated convergence makes its signed integral over $(0,\infty)$
tend to zero. At zero its contribution is
$\delta_\varepsilon(0)(\mu\{0\}-\nu\{0\})$. Physical positivity gives

$$
 0\le\lim_{t\downarrow0}t\,g(t)=\mu\{0\}-\nu\{0\}.
 \tag{987.16}
$$

Indeed $t/(\lambda+t)\to\mathbf1_{\{0\}}(\lambda)$ boundedly.
If the atoms agree, their contribution cancels exactly.
If their difference is positive, $g(t)$ is bounded below by a
positive multiple of $1/t$ near zero, so $\mathcal L=\infty$.
The uniformly bounded regulator difference cannot change that
infinite limit. These alternatives prove the assertion. $\square$

### 987.4 An exact criterion for all common Borel tail profiles

**Theorem 987.4 (Necessary and sufficient tail condition).**
Push $\mu,\nu$ forward by $X=-\log\lambda$, with $X=+\infty$ at
$\lambda=0$. Write $X_+=\max(X,0)$ and $X_-=\max(-X,0)$, and set

$$
 \begin{gathered}
 H(u)=\mu\{X>u\}-\nu\{X>u\}
     =\mu([0,e^{-u}))-\nu([0,e^{-u})),\quad u\ge0,\\
 C_-=-\int X_-\,d\mu+\int X_-\,d\nu.
 \end{gathered}
 \tag{987.17}
$$

Here the notation for $X$ in integrals denotes its spectral scalar
function, and $C_-$ is finite by (987.9). For each $R>0$ allow any
Borel $w_R:[0,\infty)\to[0,1]$ of bounded support, equal to one on
$[0,R]$. Define the common increasing 1-Lipschitz truncation

$$
 \begin{aligned}
 h_R(x)&=\int_0^x w_R(u)\,du\quad(0\le x<\infty),&
 h_R(+\infty)&=\int_0^\infty w_R(u)\,du,\\
 F_R(X)&=-X_-+h_R(X_+),&
 D_R&=\int F_R(X)\,d\mu-\int F_R(X)\,d\nu .
 \end{aligned}
 \tag{987.18}
$$

This is a specified class of common scalar regulators: the same
$w_R$ acts on both measures, and it may be selected using the
given pair of measures. For every sequence $R\to\infty$ and every
choice of such profiles, the following equivalences hold:

$$
 \begin{array}{ll}
 \mathcal L<\infty:
 &D_R\to\mathcal L\ \hbox{for all profiles}
   \quad\Longleftrightarrow\quad
   \displaystyle\int_0^\infty |H(u)|\,du<\infty,\\[2mm]
 \mathcal L=\infty:
 &D_R\to+\infty\ \hbox{for all profiles}
   \quad\Longleftrightarrow\quad
   \displaystyle\int_0^\infty H_-(u)\,du<\infty .
 \end{array}
 \tag{987.19}
$$

There is no assertion about arbitrary unrelated approximations of
the two physical states or of the channel.

*Proof.* Each positive truncation is bounded and the negative
parts are integrable. Layer cake and Fubini give the exact identity

$$
 D_R=C_-+\int_0^\infty w_R(u)H(u)\,du.
 \tag{987.20}
$$

For $w_R=\mathbf1_{[0,R]}$, this is the common hard floor
$\varepsilon=e^{-R}$, so
$C_-+\int_0^R H\to\mathcal L$ by Proposition 987.3.

If $\mathcal L$ is finite and $|H|$ is integrable, every allowed
profile satisfies

$$
 \left|D_R-\left(C_-+\int_0^R H\right)\right|
 \le\int_R^\infty |H|\longrightarrow0.
 \tag{987.21}
$$

Conversely, finite convergence of the hard integral and
$\int|H|=\infty$ force both $\int H_+$ and $\int H_-$ to be infinite.
For any fixed $\delta>0$ and any integer $R$, select a finite
$S>R$ with $\int_R^S H_+=\delta$. Such an $S$ exists because the
integral is a continuous function of its upper endpoint, starts
at zero, and tends to infinity. Adjoin to $[0,R]$ just the Borel
set $(R,S)\cap\{H>0\}$. Its indicator is an allowed $w_R$ whose
value (987.20) is the hard value plus $\delta$. Using $\{H<0\}$
instead gives a shift of $-\delta$. Thus universal convergence to
the hard value fails. In fact any prescribed fixed real shift is
obtainable; the profiles in this necessity argument are permitted
to depend on $H$.

If $\mathcal L=\infty$ and $\int H_-<\infty$, every profile obeys

$$
 D_R\ge C_-+\int_0^R H-\int_R^\infty H_-\longrightarrow+\infty.
 \tag{987.22}
$$

If instead $\int H_-=\infty$, its mass beyond every finite $R$
is infinite. The same continuous-endpoint selection on
$\{H<0\}$ supplies a bounded extra tail of any requested negative
area. For all sufficiently large integers $R$, it can cancel the
finite hard value down to any chosen real constant, or down to
$-R$. These are allowed profiles, proving necessity. $\square$

### 987.5 The classical finite-loss constraint

**Proposition 987.5 (Classical finite loss automatically has absolute tails).**
Suppose $\rho(n,z),\sigma(n,z)$ are strictly positive probability
laws on a countable space and the channel observes $n$. For their
actual relative-modular spectral laws, if $\mathcal L<\infty$ then

$$
 \int_0^\infty |H(u)|\,du\le \mathcal L+2<\infty.
 \tag{987.23}
$$

This conclusion includes the case where both global relative
entropies are infinite.

*Proof.* Put $p_n=\rho_N(n)$, $q_n=\sigma_N(n)$,
$\alpha_n(z)=\rho(z\mid n)$, $\beta_n(z)=\sigma(z\mid n)$,
$\ell_n=q_n/p_n$ and $r_n(z)=\beta_n(z)/\alpha_n(z)$.
Under $\rho$, couple

$$
 X_{\rm out}=-\log\ell_n,\qquad
 X_{\rm in}=X_{\rm out}-\log r_n(z),\qquad
 \mathbb E_{\alpha_n}r_n=1.
 \tag{987.24}
$$

The function $r\mapsto(\ell_n r+t)^{-1}$ is convex, so each
conditional resolvent gap is nonnegative by Jensen. Its integral
is $D(\alpha_n\Vert\beta_n)$ by the scalar log formula, with
$\mathbb E_{\alpha_n}\log^+r_n\le1$ making the negative logarithmic
part integrable. Summing those gaps and applying Tonelli gives

$$
 \mathcal L=\sum_n p_n D(\alpha_n\Vert\beta_n),
 \tag{987.25}
$$

without subtracting global infinite entropies. When this is finite,
$\mathbb E_\rho\log^+r_n\le1$ implies

$$
 \mathbb E_\rho|\log r_n|
 =\mathcal L+2\mathbb E_\rho\log^+r_n\le\mathcal L+2.
 \tag{987.26}
$$

For the coupled variables, integrate
$|\mathbb E(\mathbf1_{\{X_{\rm in}>u\}}-
\mathbf1_{\{X_{\rm out}>u\}})|$ over $u\ge0$ and use Tonelli.
This is at most
$\mathbb E|(X_{\rm in})_+-(X_{\rm out})_+|
\le\mathbb E|X_{\rm in}-X_{\rm out}|$, proving (987.23).
Here $H$ uses the actual input and output marginals of this coupling.
$\square$

Thus the necessity part of Theorem 987.4 is a characterization for
the stated profile class, not a construction of a physical
finite-loss channel with divergent absolute tails. In particular,
no such finite-loss classical counterexample is asserted. The
normal-map form argument in Lemma 987.1 applies also to
noncommutative algebras; the coupling proof (987.24)–(987.26) is
specifically classical. Arbitrary spectral probability laws with
bounded first moments do not by themselves supply the contraction,
saturation and form domination of a physical map.

### 987.6 Faithful double-infinite states and independent cutoff separation

**Proposition 987.6 (Fixed physical data, arbitrary independent-cutoff limits).**
Let $c=1/\zeta(2)$ and, for $n\ge1$, set

$$
 p_n=\frac{c}{n^2},\qquad
 Z=\sum_{n\ge1}p_ne^{-n},\qquad q_n=\frac{p_ne^{-n}}Z.
 \tag{987.27}
$$

Choose strictly positive Bernoulli laws $\alpha,\beta$ and put

$$
 \rho(n,z)=p_n\alpha_z,\qquad \sigma(n,z)=q_n\beta_z,\qquad
 d=D(\alpha\Vert\beta)\in[0,\infty).
 \tag{987.28}
$$

The observation forgetting $z$ is the predual channel of the normal
unital inclusion
$\Phi:\ell^\infty(\mathbb N)\to\ell^\infty(\mathbb N\times\{0,1\})$,
$\Phi(f)(n,z)=f(n)$. Both states are faithful normal states, as are
their output states. The channel is UCP, and

$$
 D(\rho\Vert\sigma)=D(p\Vert q)=+\infty,\qquad
 \mathcal L_\Phi=d.
 \tag{987.29}
$$

Common soft and hard floors converge to $d$, as do all profiles in
Theorem 987.4. In contrast, for every fixed $k>0$,

$$
 \lim_{T\to\infty}
 \left[\mathbb E_\rho\min(X_{\rm in},T)
       -\mathbb E_p\min(X_{\rm out},kT)\right]
 =d-c\log k.
 \tag{987.30}
$$

Consequently independent spectral floors $e^{-T}$ and $e^{-kT}$
give every real limiting difference for these same states and
channel. Replacing the output log threshold by $T^\theta$, with
$0<\theta\ne1$, gives $+\infty$ if $\theta<1$ and $-\infty$ if
$\theta>1$.

*Proof.* Normalization and strict positivity in (987.27)–(987.28)
are immediate, with $0<Z<1$. The actual spectral random variables
are

$$
 X_{\rm out}=n+\log Z,\qquad
 X_{\rm in}=X_{\rm out}+Y_z,\qquad
 Y_z=\log(\alpha_z/\beta_z).
 \tag{987.31}
$$

The shift $Y$ is bounded. Since $\mathbb E_p n=\infty$, both
entropies in (987.29) are infinite. Formula (987.25) gives
$\mathcal L=d$. Equivalently,
$x\mapsto\min(x,T)$ is 1-Lipschitz, and the difference of its
values at $X_{\rm out}+Y$ and $X_{\rm out}$ converges pointwise to
$Y$, bounded by $|Y|$. Dominated convergence proves the common
hard limit $d$. Proposition 987.5 and Theorem 987.4 give all the
common Borel profile limits.

To compute independent cutoffs, first note, for real $T\to\infty$,

$$
 \begin{aligned}
 \mathbb E_p\min(n,T)
 &=c\sum_{n\le T}\frac1n+cT\sum_{n>T}\frac1{n^2}\\
 &=c\log T+c(\gamma_{\rm Euler}+1)+o(1).
 \end{aligned}
 \tag{987.32}
$$

The harmonic-sum asymptotic and $T\sum_{n>T}n^{-2}\to1$ give the
last line. Adding the fixed shift $\log Z$ changes the expectation
by $\log Z+o(1)$, again by the Lipschitz bound and dominated
convergence. The same bounded-shift argument for $Y$ changes the
input expectation by $d+o(1)$. Subtract (987.32) at $T$ and $kT$
to obtain (987.30). At $T$ and $T^\theta$, the difference is
$d+c(1-\theta)\log T+o(1)$, with the stated infinite limits.

Every prescribed finite $d\ge0$ is realized: take
$\alpha=(1/2,1/2)$ and vary $\beta=(b,1-b)$ with $0<b\le1/2$;
then $d=-\tfrac12\log(4b(1-b))$ ranges continuously from zero to
infinity. At $d=0$, use $\alpha=\beta$. The recovery operation
which appends an independent bit of law $\alpha$ recovers both
states exactly. Thus independent-cutoff ambiguity occurs even
for a reversible pair. These independent cutoffs are outside the
common-profile class in Theorem 987.4.

If a type I realization is desired, take the faithful diagonal
trace-class densities $\operatorname{diag}(p_n)\otimes
\operatorname{diag}(\alpha)$ and
$\operatorname{diag}(q_n)\otimes\operatorname{diag}(\beta)$ on
$\ell^2(\mathbb N)\otimes\mathbb C^2$, and the partial trace over
$\mathbb C^2$. Their relative-modular spectral measures on the
square-root density vectors are exactly those in (987.31).
The construction is therefore an actual state/channel example,
with the abelian version already proving the claimed separation.
$\square$

### 987.7 Attribution, source pin and outstanding scope

| Source | Exact use and verification boundary |
| --- | --- |
| [H1] F. Hiai, *Quantum f-divergences in von Neumann algebras I. Standard f-divergences*, [arXiv:1805.02050v1](https://arxiv.org/html/1805.02050v1), §2.1 (2.1)–(2.2), §2.2, Proposition 2.4 and Theorem 4.1(iv) | Literature-attested supported Tomita operators, spectral entropy conventions, transpose symmetry and monotonicity for normal unital Schwarz maps. The supplied full text was inspected at these statements. |
| Main repository, *ResolventDefectRigidity.lean*, revision 1f2bd0d0c5f0ac9b3bdff0ddc54c5ba1b625cfc7, declaration named above | Repo-derived finite comparison identity (987.13), including norm saturation and the precise zero-defect statement. Source inspected; no new build or formalization is asserted. |
| Theory XVI §986, revision 2a7dc0efbbdac101344b051f97e7da7bd1f851d3 | Repo-derived relative-modular integral context. Its special product-source theorem and its existing bytes are preserved. |
| T. Faulkner and S. Hollands, *Approximate recoverability and relative entropy II: 2-positive channels of general v. Neumann algebras*, [arXiv:2010.05513](https://arxiv.org/abs/2010.05513) | The supplied abstract attests prior general von Neumann approximate-recovery bounds. No detailed theorem from that paper is used as a missing proof here. |
| L. Gao and M. M. Wilde, *Recoverability for optimized quantum f-divergences*, J. Phys. A 54 (2021), 385302, [arXiv:2008.01668](https://arxiv.org/abs/2008.01668) | Related prior recoverability literature, identified in Yang v2 reference [15]. Its full text was not supplied or independently checked in this attempt; no theorem from it is invoked. |
| Yang, *Quantum data processing equality*, [arXiv:2609.33815v2, §V.3](https://arxiv.org/html/2609.33815v2#S5.SS3), with Theorem II.1 for the distinction | The full supplied v2 text explicitly leaves extension of its strip boundary identity to general von Neumann algebras open. This section proves a resolvent identity and scalar regulator results; it does not establish that strip boundary/surface equality. |

Owner input: *normal-channel-cutoff-owner-proof.txt*, SHA-256
8cab559bed606839e15c1cef7f642d1e5d152f9cbc8afc551ef173e3afec0948.
Skill context: *theory-volume-template*, APPEND shape, using the exact
anchor printed below. The publication-preparation worker independently
checked the supplied argument, the pinned Theory context, the prior
finite declaration and the indicated primary-source passages. The
closed-form extension, regulator proofs and examples above are ordinary
mathematical arguments, not claims of Lean/kernel verification, frozen
coverage, official acceptance, or a new external-review consensus.

The matched quantity (987.10) is a specific extension of entropy loss
in the double-infinite case. Equality of two infinite Araki entropies
alone implies neither its vanishing nor recovery. Equation (987.11)
concerns resolvent vectors and their spectral measures; no additional
general recoverability equivalence is claimed. The Borel criterion
addresses exactly (987.18), not unrestricted choices of two separate
cutoffs. Hiai's monotonicity, the finite Lean identity and the cited
recovery literature are antecedents. No broad priority claim is made.
Yang v2 §V.3's full general von Neumann strip equality remains open here.

## 追加锚（本行以下为增补区）

## 988. Log-spectral tails and common truncation

**Theorem 988.1 (Universal common log-tail truncation).** Use the supported
normal Schwarz comparison of §987. Let $\mu,\nu$ be the spectral probability
measures of the input and output relative modular operators on their physical
vectors. Put $X=-\log\lambda$ on either measure, with $X=+\infty$ at $\lambda=0$.
For $u\in\mathbb R$ let $F_\mu(u)=\mu\{X>u\}$, $F_\nu(u)=\nu\{X>u\}$ and
$H=F_\mu-F_\nu$. If $\mathcal L=\int_0^\infty g(s)\,ds$, then

$$
\int_{\mathbb R} H_-(u)\,du\le 2\log 2,\qquad
\int_{\mathbb R}H(u)\,du=\mathcal L,\qquad
\int_{\mathbb R}|H(u)|\,du\le\mathcal L+4\log 2 .
\tag{988.1}
$$

Use the extended signed integral in the middle equality. On the
positive-log half-line, let $w_R:[0,\infty)\to[0,1]$ be any family of
measurable profiles with bounded support for each $R$, converging almost
everywhere to one. Apply the same truncation
$h_R(x)=\int_0^x w_R(u)\,du$ to the positive part of each $X$, and keep
each negative part. The difference of the truncated spectral expectations
converges to $\mathcal L$, including when the individual entropies are both
infinite or when $\mathcal L=+\infty$.

*Proof.* Let $Z$ have the symmetric logistic density
$k(v)=e^v/(1+e^v)^2$ on $\mathbb R$. It has mean zero and
$\mathbb E|Z|=2\log 2$, by integrating its upper tail. For $s=e^{-u}$,

$$
\mathbb P(X+Z>u\mid\lambda)=\frac{s}{s+\lambda},
\qquad
(H*k)(u)=s\,g(s)\ge0,\qquad
\int_{\mathbb R}(H*k)(u)\,du=\mathcal L.
\tag{988.2}
$$

The formula at $\lambda=0$ uses $+\infty+Z=+\infty$. For any survival
function $F$ of such a law, the translation difference
$F(u-v)-F(u)$ has constant sign in $u$. Its integral is $v$ times the mass
of the law on $\mathbb R$, by integrating the difference of threshold
indicators for each finite $X$. Its $L^1$ norm is at most $|v|$.
Fubini and the zero mean of $Z$ give

$$
D_F=F-F*k\in L^1(\mathbb R),\qquad
\int_{\mathbb R}D_F=0,\qquad
\|D_F\|_1\le 2\log 2.
\tag{988.3}
$$

Each signed part of $D_F$ has mass at most $\log 2$. Thus
$D_{F_\mu}-D_{F_\nu}$ has integral zero and negative part of mass at most
$2\log 2$. Since $H*k\ge0$, this proves (988.1). The first spectral moments
bound the negative logarithmic parts separately via $\log^+\lambda\le\lambda$.
Layer cake writes the difference of truncated expectations as
$\int_{u<0}H+\int_{u\ge0}w_R H$. Dominated convergence handles the negative
part of $H$. Fatou's lemma and $w_R\le1$ handle the positive part, with
dominated convergence when that part is finite. $\square$

**Corollary 988.2 (Optimal coupling and unmatched thresholds).** If
$\mathcal L<\infty$, there is a coupling of the log-spectral laws with
$\mathbb E|X_\mu-X_\nu|\le\mathcal L+4\log 2$ and
$\mathbb E(X_\mu-X_\nu)=\mathcal L$. Its absolute cost is minimal among all
couplings. Use cost zero for a matched pair of infinite atoms.
For independent hard thresholds $R,S\to\infty$ on the input and output
positive logarithms, the truncated difference tends to $\mathcal L$
exactly when the oriented unmatched tail integral
$\int_S^R F_\nu(u)\,du$ tends to zero.

*Proof.* If $\mathcal L$ is finite, (988.1) makes $H$ integrable, so the
two atoms at $+\infty$ agree. The increasing quantile coupling pairs them.
At each threshold $u$ its two exceedance events are nested intervals in
the common uniform quantile coordinate. Their symmetric difference has
mass $|H(u)|$. Layer cake gives the absolute-cost identity
$\mathbb E|X_\mu-X_\nu|=\int_{\mathbb R}|H|$ and the corresponding signed
identity. In any other coupling the mass of the symmetric difference
is at least $|H(u)|$, giving minimality by Tonelli. The bound concerns
these two physical spectral laws. For the cutoff criterion, subtract
the common-at-$R$ difference from the independent difference. By layer
cake the result is precisely $\int_S^R F_\nu(u)\,du$.
Theorem 988.1 supplies the common limit. $\square$

The positive resolvent gap in (988.2) is the physical hypothesis that
makes the signed-tail integrability test in §987 automatic. The bound
$4\log 2$ is a uniform additive bound. The optimal constant remains
open here.

## 追加锚（本行以下为增补区）
