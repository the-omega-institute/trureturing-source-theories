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

## 989. Finite Petz–Rényi gaps and reversible supported pairs, including infinite entropies

This continuation uses the supported normal-map comparison and positive
resolvent identity of §987 and the common-cutoff theorem of §988, delivered
by Theory #883. Those results, including the logistic argument, are not
reproved. The new point is an exact finite-quantity test for reversibility
when both Araki entropies can be infinite. The recovery argument below
checks the upper edge against the actual Faulkner–Hollands v1 text and
supplies a sign-consistent proof of the needed domination. It does not
identify this resolvent loss with Yang's full two-boundary expression.
All logarithms are natural.

### 989.1 Conventions and the finite Rényi limit

Use a normal unital Schwarz map $T:N\to M$, normal states $\rho,\sigma$
on $M$, and the actual pullbacks $\rho_0=\rho\circ T$,
$\sigma_0=\sigma\circ T$. Write

$$
\begin{gathered}
p=s(\rho),\quad q=s(\sigma),\quad
p_0=s(\rho_0),\quad q_0=s(\sigma_0),\qquad p\le q,\\
a=\xi_\rho,\quad b=\xi_{\rho_0},\quad
H_\rho=J_MpJ_M H_M,\quad H_0=J_Np_0J_N H_N,\\
A=\Delta_{\sigma,\rho}|_{H_\rho},\quad
B=\Delta_{\sigma_0,\rho_0}|_{H_0},\quad V(xb)=T(x)a.
\end{gathered}
\tag{989.1}
$$

The carriers are right supports, not left-and-right corners. Inner products
are linear in the second variable. The relative Tomita core is
$S_A(xa)=p x^\ast\xi_\sigma$, with closure $J_M A^{1/2}$, and likewise
for $B$; see §987 and Hiai [H, §2.1]. In particular $V$ is a contraction,
$Vb=a$, $V^\ast a=b$, and the comparison is an inequality of closed
square-root forms. No product of unbounded operators is implicit in it.
Let $\mu,\nu$ denote the scalar spectral laws of $A,a$ and $B,b$.
They are probability measures with

$$
\int\lambda\,d\mu=\sigma(p)\le1,\qquad
\int\lambda\,d\nu=\sigma_0(p_0)\le1,
\qquad \mu(\{0\})=\nu(\{0\})=0.
\tag{989.2}
$$

Indeed $p\le q$ implies $p_0\le q_0$ by absolute continuity of the
normal functionals on positive elements. The modular support is
$qJ_MpJ_M$, so $\mu(\{0\})=0$ is precisely $p\le q$.
The operators can still have kernels orthogonal to their distinguished
vectors; invertibility on a whole carrier is not asserted here.
Set, as in §987,

$$
g(s)=\langle a,(A+s)^{-1}a\rangle-
      \langle b,(B+s)^{-1}b\rangle,\qquad
\mathcal L_T=\int_0^\infty g(s)\,ds.
\tag{989.3}
$$

We use the already proved facts that $g$ is continuous and
$0\le g(s)\le\min(s^{-1},s^{-2})$, and the exact nonnegative
decomposition (987.8).

**Theorem 989.1 (Limit of finite Petz–Rényi gaps).** For $0<\alpha<1$ put

$$
m_A(\alpha)=\langle a,A^\alpha a\rangle,\qquad
m_B(\alpha)=\langle b,B^\alpha b\rangle,
\qquad
D_{1-\alpha}^{\rm P}(\rho\Vert\sigma)
   =-\alpha^{-1}\log m_A(\alpha).
\tag{989.4}
$$

These are the standard relative-modular Petz moments and Petz Rényi
divergences, not sandwiched Rényi divergences. Both divergences in
the following difference are finite, and

$$
\boxed{\quad
\mathcal L_T(\rho,\sigma)=
\lim_{r\uparrow1}\left[
D_r^{\rm P}(\rho\Vert\sigma)-D_r^{\rm P}(\rho_0\Vert\sigma_0)
\right]\quad}\qquad\text{in }[0,\infty].
\tag{989.5}
$$

This includes $D_{\rm Araki}(\rho\Vert\sigma)
=D_{\rm Araki}(\rho_0\Vert\sigma_0)=\infty$.

*Proof.* Equation (989.2), concavity and dominated convergence give
$0<m_A(\alpha),m_B(\alpha)\le1$ and
$m_A(\alpha),m_B(\alpha)\to1$ as $\alpha\downarrow0$;
$1+\lambda$ is a dominating function. Apply the scalar fractional-power
formula separately to the two finite moments. Equal masses and
$\lambda/(\lambda+s)=1-s/(\lambda+s)$ give

$$
m_B(\alpha)-m_A(\alpha)
=\frac{\sin(\pi\alpha)}{\pi}
  \int_0^\infty s^\alpha g(s)\,ds.
\tag{989.6}
$$

Subtracting here is legitimate because each original fractional-power
integral is finite. On $(0,1)$, $s^\alpha$ increases to one as
$\alpha\downarrow0$. On $[1,\infty)$ and $\alpha\le\alpha_\ast<1$,
the bound $s^\alpha g(s)\le s^{\alpha_\ast-2}$ permits dominated
convergence. Thus $(m_B-m_A)/\alpha\to\mathcal L_T$, including an
infinite limit. Finally
$\log m_B-\log m_A=(m_B-m_A)/\theta_\alpha$ with
$\theta_\alpha$ between the two moments and tending to one.
This proves (989.5). No subtraction of limiting infinite entropies
occurs. $\square$

When the output Araki entropy is finite, this is the usual extended
entropy difference by §987. Common scalar floors and the log-tail
profiles of §988 have this same limit. That statement concerns the
fixed physical experiment; it does not assert convergence for arbitrary
changing physical states or spatial compressions.

### 989.2 The exact reversible-pair criterion

**Theorem 989.2 (Supported sufficiency without finite entropy).** For the
data (989.1), the following are equivalent:

1. $\mathcal L_T=0$.
2. $D_r^{\rm P}(\rho\Vert\sigma)=D_r^{\rm P}(\rho_0\Vert\sigma_0)$
   for one $r\in(0,1)$.
3. Those Petz divergences agree for every $r\in(0,1)$.
4. On the spectral cyclic spaces $K_B=\overline{\{f(B)b:f\text{ bounded Borel}\}}$
   and $K_A$ defined similarly, $V|_{K_B}$ is a unitary $W:K_B\to K_A$ and
   $Wf(B)b=f(A)a$ for every bounded Borel $f$.

If $T$ is normal UCP, they are also equivalent to:

5. There is a normal UCP map $R:M\to N$ such that
   $\rho_0\circ R=\rho$ and $\sigma_0\circ R=\sigma$.
6. Every $\sigma$-rotated Petz transpose on the reference support corners
   recovers $\rho$, as well as $\sigma$; in particular the ordinary
   transpose, at rotation zero, recovers both.

Neither faithfulness of $\rho$ nor finiteness of either Araki entropy
is a hypothesis. For a merely Schwarz map, only assertions 1–4 are
claimed here.

*Proof of 1–4.* By (989.6) and strict positivity of its weight, equality
at a single order forces $g=0$; continuity removes the a.e. qualification.
Conversely $g=0$ implies equality at all orders. The equivalence of
$\mathcal L_T=0$ and $g=0$, and the resolvent-vector equality, are
already (987.8)–(987.11). That identity also makes $1-V^\ast V$
annihilate every $(B+s)^{-1}b$. Their span, together with $b$, is dense
in $K_B$. The corresponding scalar laws agree by (987.11).
Approximation in their common $L^2$ law therefore extends the
resolvent-vector equality to all bounded Borel functions and makes $V$
unitary between the cyclic spaces. This also extends to any unbounded
$f$ square-integrable for that law by truncation. Assertion 4 immediately
implies the resolvent-vector equality. These deductions use the existing
resolvent theorem, not an entropy derivative. $\square$

The remaining proof is given explicitly in the next two subsections.
This is Petz sufficiency expressed through the specified matched loss;
it is not a claim that general von Neumann sufficiency was unknown.

### 989.3 Reference corners, the primary upper edge, and its sign

First pass to $qMq$ and $q_0Nq_0$ with
$T_q(x)=qT(x)q$. Since $\sigma(T(q_0))=1$,
$qT(q_0)q=q$, so this is a normal UCP map unital in the corner units.
Both reference states are now faithful. The physical $\rho$ and $\rho_0$
are retained because of $p\le q$ and $p_0\le q_0$.
The reference left supports reduce the modular operators and contain
$a,b$, so their scalar laws and $g$ are unchanged. Reconstruct $V$ in
these corners; it need not be the original uncompressed contraction.
In this subsection all notation refers to these corners. Now $A$ and
$B$ are injective on $H_\rho,H_0$, so their imaginary powers are
unitaries on those carriers. The algebras of the corners are
$\sigma$-finite, since they admit faithful normal reference states.

Write $\varsigma_{\sigma,M}^t$ and
$\varsigma_{\sigma_0,N}^t$ for the reference modular automorphisms.
The normal unital KMS transpose $R_0:M\to N$ is characterized by

$$
\langle x\xi_{\sigma_0},J_N R_0(h)\xi_{\sigma_0}\rangle
=\langle T(x)\xi_\sigma,J_M h\xi_\sigma\rangle,
\qquad
R_t=\varsigma_{\sigma_0,N}^{t}\circ R_0
                      \circ\varsigma_{\sigma,M}^{-t}.
\tag{989.7}
$$

This is the convention of Faulkner–Hollands [FH, (13)–(14)]. Their
Lemma 1 gives normality, unitality and 2-positivity for a normal unital
2-positive $T$. Here $T$ is UCP; apply the same construction to
matrix amplifications with the faithful product reference state to
obtain complete positivity of $R_0$, hence of $R_t$.
The KMS pairing at the identity gives $\sigma_0\circ R_t=\sigma$.

Here is a domain-correct upper-edge formula. Define the reference
contraction $V_\sigma(x\xi_{\sigma_0})=T(x)\xi_\sigma$ on the full
corner standard Hilbert spaces, and put

$$
\begin{gathered}
P=J_MpJ_M,\qquad P_0=J_Np_0J_N,\qquad
U=pV_\sigma p_0,\qquad C=J_M U J_N
   =P(J_MV_\sigma J_N)P_0,\\
U(p_0x\xi_{\sigma_0})=pT(x)\xi_\sigma,\qquad
K_t=A^{it}CB^{-it}:H_0\longrightarrow H_\rho,\\
\Gamma(1/2+it)=K_t b
=A^{it}J_M UJ_N B^{-it}b.
\end{gathered}
\tag{989.8}
$$

The core support identity $pT(x)=pT(p_0x)$, obtained by taking the
adjoint of §987's supported comparison identity, proves the displayed
description of $U$. It is zero on $(1-p_0)H_N$ and is a contraction.
On the Tomita core, $S_A V=U S_B$; closedness extends this equality to
$\operatorname{Dom}B^{1/2}$. Consequently

$$
A^{1/2}V\eta=CB^{1/2}\eta
\quad(\eta\in\operatorname{Dom}B^{1/2}),\qquad
K_t=\overline{A^{1/2+it}VB^{-1/2-it}}.
\tag{989.9}
$$

The last product is initially defined on the dense inverse-power domain
in $H_0$ and has the indicated bounded extension. In particular (989.8)
does not require $b\in\operatorname{Dom}B^{-1/2}$ or a bound
$\rho\le c\sigma$. This is the top boundary of the contractive strip
family in [FH, Lemma 3, (43)–(44)]; only its bounded boundary is needed
below. Strong continuity in $t$ follows from (989.8).

For precision, the primary version checked here is
*arXiv:2010.05513v1*, submitted 12 October 2020, whose PDF title page
is dated 13 October 2020, not an unspecified later journal revision.
Its equation (24) has the last factor $B^{-it}$, as in (989.8).
The last line of its equation (27) instead prints $B^{it}$.
One must not substitute that printed sign into (24). The following
argument proves the needed domination with the sign in (989.8), so
recovery does not depend on silently repairing a citation.

**Lemma 989.3 (Sign-consistent upper-boundary domination).** For every
$t\in\mathbb R$ and $h\in M_+$, in the faithful reference corners,

$$
\gamma_t(h):=\langle K_tb,hK_tb\rangle
\le (\rho_0\circ R_t)(h).
\tag{989.10}
$$

These are normal positive functionals, and the right side is a state.
No entropy-finiteness assumption is used.

*Proof.* Let $K_\sigma=J_MV_\sigma J_N$. The KMS transpose identity
at positive squares, equivalently [FH, (25)] at $t=0$, gives for $x\in N$

$$
\begin{aligned}
\langle J_Nx\xi_{\sigma_0},R_0(h)J_Nx\xi_{\sigma_0}\rangle
 &=\langle J_Mh^{1/2}\xi_\sigma,
          T(x^\ast x)J_Mh^{1/2}\xi_\sigma\rangle\\
 &\ge\|T(x)J_Mh^{1/2}\xi_\sigma\|^2
  =\|h^{1/2}K_\sigma J_Nx\xi_{\sigma_0}\|^2.
\end{aligned}
\tag{989.11}
$$

The inequality is Schwarz. For the last equality use that
$J_Mh^{1/2}J_M$ commutes with $T(x)$ and $J_M\xi_\sigma=\xi_\sigma$.
The vectors $J_Nx\xi_{\sigma_0}$ are dense because the reference is
faithful, and every operator in (989.11) is bounded. Hence
$K_\sigma^\ast hK_\sigma\le R_0(h)$ as a bounded operator inequality.
Since $P$ commutes with $h$, $C=PK_\sigma P_0$ gives, for $\eta\in H_0$,

$$
\langle C\eta,hC\eta\rangle\le\langle\eta,R_0(h)\eta\rangle.
\tag{989.12}
$$

Relative modular covariance on the right carriers says
$A^{it}hA^{-it}=\varsigma_{\sigma,M}^t(h)$ and likewise for $B$.
Apply (989.12) to $\eta=B^{-it}b$ and
$h$ replaced by $\varsigma_{\sigma,M}^{-t}(h)$. It follows that

$$
\begin{aligned}
\gamma_t(h)
&\le\langle B^{-it}b,
 R_0(\varsigma_{\sigma,M}^{-t}(h))B^{-it}b\rangle\\
&=\rho_0\bigl(\varsigma_{\sigma_0,N}^t
             (R_0(\varsigma_{\sigma,M}^{-t}(h)))\bigr)
 =\rho_0(R_t(h)).
\end{aligned}
\tag{989.13}
$$

Vector functionals are normal, and $R_t$ is normal UCP, so the last
functional is a normal state. This proves (989.10), the content of
[FH, Lemma 2], with the signs and support projections explicit.
$\square$

As a check on orientation, in finite faithful density matrices (989.8)
is

$$
\Gamma(1/2+it)=\sigma^{1/2+it}
 T(\sigma_0^{-1/2-it}\rho_0^{1/2+it})\rho^{-it}.
\tag{989.14}
$$

Schwarz bounds its density by
$\sigma^{1/2+it}T(\sigma_0^{-1/2-it}\rho_0
\sigma_0^{-1/2+it})\sigma^{1/2-it}$, exactly the density of
$\rho_0\circ R_t$ for (989.7). Equation (989.14) is an orientation
check; (989.8)–(989.13) supply the unbounded and nonfaithful proof.

### 989.4 Completion of recovery and its precise scope

*Proof of Theorem 989.2, recovery assertions.* Suppose $\mathcal L_T=0$.
Work in the reference corners above and use assertion 4 there. Let
$b_n=1_{[1/n,n]}(B)b$. Cyclic spectral intertwining, including its
square-integrable unbounded extension, gives

$$
K_t b_n=A^{1/2+it}VB^{-1/2-it}b_n=Wb_n\longrightarrow a.
\tag{989.15}
$$

Boundedness of $K_t$ and $b_n\to b$ give $K_tb=a$ for every real $t$.
Lemma 989.3 now says $\rho\le\rho_0\circ R_t$. Both normal
functionals have mass one, so their positive difference is zero.
Thus every $R_t$ recovers $\rho$, and it already recovers $\sigma$.

To return to the original algebras, extend a corner transpose by

$$
\widetilde R_t(x)=R_t(qxq)+\omega(x)(1-q_0),\qquad x\in M,
\tag{989.16}
$$

with any normal state $\omega$ on the original $M$. This is normal
UCP and unital. Since both $\rho_0$ and $\sigma_0$ are supported in
$q_0$, it recovers the original physical pair.
Conversely, if a normal UCP $R$ recovers both states, apply the finite
Petz moment DPI first to $T$ and then to $R$. The opposite inequalities
give equality at every order in $(0,1)$, hence $\mathcal L_T=0$ by
(989.6). Again no $\infty-\infty$ is evaluated. This completes all
equivalences. $\square$

At zero loss the ordinary transpose and every rotation work. For
positive loss, this theorem supplies no quantitative bound for the
ordinary transpose. The rotated or averaged recovery inequalities of
[FH] and the moment-dependent prescribed-rotation estimates of
Gao–Wilde are distinct results with their own hypotheses. In particular
no universal ordinary-transpose coefficient $4$ for general normal
channels follows from this section or from §986's special
product-source/matched-marginal theorem.

### 989.5 Actual leakage and the necessity of the support hypothesis for the limit

The comparison defect in (987.8) is not just a Schwarz defect.
For the actual core vector $y=xb$, write $z=xp_0$, so $T(x)p=T(z)p$.
Its exact splitting is

$$
\begin{aligned}
c[y]&=\|B^{1/2}y\|^2-\|A^{1/2}Vy\|^2=c_S[y]+c_p[y],\\
c_S[y]&=\sigma\bigl(T(zz^\ast)-T(z)T(z)^\ast\bigr),\\
c_p[y]&=\sigma\bigl(T(z)(1-p)T(z)^\ast\bigr).
\end{aligned}
\tag{989.17}
$$

Both are nonnegative, bounded by the $B$ form, and extend by
polarization and continuity in its form norm. No Hilbert-norm
closability or selfadjoint operator $B-V^\ast AV$ is asserted.
The term $c_p$ is actual support leakage; it can survive even when
$T$ is a homomorphism, so it cannot be discarded by changing a support
convention.

For example, take $T:\mathbb C\to M_2$, $T(z)=zI$,
$\rho=p=|0\rangle\langle0|$, $\sigma=I/2$. Then
$p<q=I$, $A=1/2$ on $M_2p$, $B=1$, $Vb=p$, and

$$
c_S[y]=0,\qquad c_p[y]=|y|^2/2,\qquad
\|y\|^2-\|Vy\|^2=0,\qquad
g(s)=\frac1{(s+1)(2s+1)},\qquad \mathcal L_T=\log2.
\tag{989.18}
$$

Thus the support effect is already present for an actual erasure
channel with unequal supports satisfying the theorem's hypothesis.

Outside $p\le q$, formula (989.5) can fail even though all the
displayed Petz divergences at orders below one remain finite. Tensor
this erasure experiment with the unchanged classical spectator

$$
u=(\tau,1-\tau,0),\qquad v=(\tau,0,1-\tau),\qquad 0<\tau<1,
\tag{989.19}
$$

on $\mathbb C^3$. The input states are $p\otimes u$ and
$(I/2)\otimes v$, and $T$ acts as the identity on the spectator.
The actual modular laws are
$\mu=\tau\delta_{1/2}+(1-\tau)\delta_0$ and
$\nu=\tau\delta_1+(1-\tau)\delta_0$. Consequently

$$
\mathcal L_T=\tau\log2,\qquad
m_A(\alpha)=\tau 2^{-\alpha},\qquad m_B(\alpha)=\tau,
\qquad D_{1-\alpha}^{\rm P}(\rho\Vert\sigma)
       -D_{1-\alpha}^{\rm P}(\rho_0\Vert\sigma_0)=\log2.
\tag{989.20}
$$

Here the moments tend to $\tau$, not one; this is exactly where the
normalization in the proof of (989.5) fails. An orthogonal spectator
has zero moments and infinite Petz divergences themselves. The positive
resolvent identity and §988 retain their own stated scope without
$p\le q$. Example (989.20) disproves the unrestricted finite-gap
limit, not a recovery assertion: an orthogonal output pair can be
recovered by normal measurement and preparation. No counterexample
to reversibility is manufactured from mere support failure.

### 989.6 A nonfaithful double-infinite experiment on actual type III factors

There is a useful supported tensor identity. For any actual UCP
experiment and any spectator pair $u,v$ with $s(u)\le s(v)$, let
$\kappa$ be the probability spectral law of
$\Delta_{v,u}$ on $\xi_u$. It has no zero atom. Tensor modular
spectral calculus for the product states and the channel
$T\,\bar\otimes\,\mathrm{id}$ gives

$$
g_{\rm product}(s)=\int_{(0,\infty)}\lambda^{-1}
                g(s/\lambda)\,d\kappa(\lambda),\qquad
\mathcal L_{\rm product}=\mathcal L_T.
\tag{989.21}
$$

The second equality is Tonelli followed by $s=\lambda t$; it holds
also at infinite loss and needs no finite spectator entropy. UCP
ensures that the tensor channel exists with the required positivity.

For an explicit example, let $F$ be a $\sigma$-finite type III factor
with faithful normal state $\eta$, and on $B(\ell^2(\mathbb N_{\ge1}))$
take faithful diagonal normal states

$$
u_n=\frac1{\zeta(2)n^2},\qquad
v_n=\frac{e^{-n^2}}{Z},\qquad Z=\sum_{n\ge1}e^{-n^2}.
\tag{989.22}
$$

The relative entropy is infinite: $\log(u_n/v_n)=n^2-2\log n+C$,
and $\sum u_n n^2=\infty$ whereas $\sum u_n\log n<\infty$.
Take the actual type III factors and normal inclusion

$$
\begin{gathered}
M=M_2\,\bar\otimes\,B(\ell^2)\,\bar\otimes\,F,\qquad
N=B(\ell^2)\,\bar\otimes\,F,\qquad T(y)=I_2\otimes y,\\
\rho=p\otimes u\otimes\eta,\qquad
\sigma=(I_2/2)\otimes v\otimes\eta.
\end{gathered}
\tag{989.23}
$$

Here $s(\rho)=p\otimes1<1=s(\sigma)$ and both actual Araki entropies
are infinite. Equations (989.18) and (989.21) give
$\mathcal L_T=\log2$. More concretely, at every $0<r<1$ the
finite Petz divergence gap is exactly $\log2$, because the spectator
moment cancels in the logarithmic ratio.
The ordinary reference transpose is the normal slice
$R_0(x\otimes y)=\operatorname{Tr}((I_2/2)x)y$, and

$$
\rho_0\circ R_0=(I_2/2)\otimes u\otimes\eta,\qquad
\|\rho-\rho_0\circ R_0\|_{M_\ast}=1.
\tag{989.24}
$$

The upper bound is the tensor norm bound; evaluation on
$(2p-I_2)\otimes1$ attains one. Theorem 989.2 also excludes any
normal UCP map recovering both states exactly. This is an actual
nonfaithful pair on type III factors, not merely a finite-dimensional
notation for infinite entropies. All states remain normal; singular
support here means nonfaithfulness. Conversely, replacing the first
reference factor $I_2/2$ by $p$ makes the same inclusion reversible
by the $p$ slice, with $\mathcal L_T=0$ and both entropies still
infinite. Thus $\infty=\infty$ distinguishes neither case, whereas
(989.5) and Theorem 989.2 do.

### 989.7 Sources, attribution, and the remaining boundary problem

| Source | Use and scope checked here |
| --- | --- |
| Theory XVI §§987–988, delivered by Theory #883 | Supported form comparison, exact positive resolvent identity and common-cutoff logistic rigidity are antecedents. Their proofs are not repeated or their existing bytes revised. |
| F. Hiai, *Quantum f-divergences in von Neumann algebras I*, [arXiv:1805.02050v1](https://arxiv.org/abs/1805.02050v1), §2.1, §2.2 and Theorem 4.1 | Supported Tomita graphs, standard spectral divergence conventions and prior normal-Schwarz monotonicity. These are literature results. |
| T. Faulkner and S. Hollands, *Approximate recoverability and relative entropy II*, [arXiv:2010.05513v1](https://arxiv.org/abs/2010.05513v1), §2.3, Lemmas 1–3, (13)–(14), (23)–(28), (43)–(44) | The full primary v1 PDF and its HTML equations were inspected. Reference compression, normal rotated transpose and the upper-edge domination predate this section. The printed (24)/(27) sign discrepancy is handled by (989.11)–(989.13). The assumption $\rho\le c\sigma$ introduced at (42) is not needed for their Lemma 3 or the bounded edge argument here. |
| T. Faulkner, S. Hollands, B. Swingle and Y. Wang, [arXiv:2006.08002](https://arxiv.org/abs/2006.08002), Theorem 4, (80)–(82) | Prior subalgebra strip vector and positive upper-edge domination, with the same negative imaginary power at the input. The indicated full-text passages were checked. |
| L. Gao and M. M. Wilde, [arXiv:2008.01668v2](https://arxiv.org/abs/2008.01668v2), §5, Theorem 5.15 and Corollary 5.16 | Prior general-von-Neumann recovery results. The prescribed-rotation estimates have explicit moment hypotheses; Corollary 5.16 explicitly assumes finite $D(\rho\Vert\sigma)$. Neither sandwiched Rényi results nor that finite-entropy assumption are silently substituted for (989.5). |
| D. Petz, *Sufficient subalgebras and the relative entropy of states of a v. Neumann algebra* (1986), and *Sufficiency of channels over v. Neumann algebras* (1988) | Classical antecedents of sufficiency, identified also in [FH, references 40–41]. No claim of a first general sufficiency theorem or an independent priority determination is made. |
| Yang, [arXiv:2609.33815v2](https://arxiv.org/html/2609.33815v2), §V.3 and its two-boundary/surface identities | The full general-von-Neumann boundary identity is a separate problem. A positive resolvent integral and an exact zero criterion do not establish it. |

The input to this independent verification was the supplied
*modular/runner/6b1856424003616c1908bd53/attempt-1/proof.txt*.
The finite Rényi limit, support splitting, spectator calculation and
recovery argument have been checked as ordinary mathematics; the
bounded KMS argument above resolves rather than suppresses the primary
sign issue. Mathematical priority for their assembled formulation is
unestablished. Existing sufficiency and recovery results are credited
as such. No Lean/kernel verification or official acceptance is asserted.

The unresolved gap is Yang's full boundary/surface equality at the
original general-von-Neumann quantifiers: identification of the actual
overlap derivative with this loss, the required boundary regularity,
and passage through the weighted two-boundary integral have not been
proved here, even before its supported nonfaithful extension. Finite
Araki entropy alone does not justify matrix-style boundary $O(t^2)$
estimates. Arbitrary spatial-exhaustion convergence also needs its own
proof. These remain open in this continuation; the exact supported
recovery criterion above does not rest on them. No failed recovery
claim is replaced by a weakened recovery conclusion.

This is an append-only preparation using *theory-volume-template*,
with the existing append anchor retained as a boundary and a fresh
identical anchor below. No repository changes, ingestion, builds or
new worktree were performed for this preparation.

## 追加锚（本行以下为增补区）

## 990. A positive spectral measure for loss along a reversible reference ray

**Theorem 990.1 (Radial loss for normal Schwarz maps).** Use the supported standard-form conventions of Lemma 987.1. Let $\Phi:N\to M$ be normal, unital and Schwarz. Let $\rho$ and $\sigma_0$ be normal states on $M$ with $\mathcal L_\Phi(\rho,\sigma_0)=0$, where $\mathcal L_\Phi$ is the matched resolvent loss (987.10). Let $\omega$ be a self-adjoint normal functional with $\omega\circ\Phi=0$ and
$$
-\kappa\sigma_0\le\omega\le\kappa\sigma_0
$$
for a finite $\kappa\ge0$. Put $\sigma_t=\sigma_0+t\omega$. There is a finite positive Borel measure $\lambda$ on $[-\kappa,\kappa]$ of mass at most $\kappa^2$ such that
$$
\mathcal L_\Phi(\rho,\sigma_t)=t^2\int\frac{d\lambda(x)}{1+tx}
\tag{990.1}
$$
for every real $t$ for which $\sigma_t\ge0$. For $t\ne0$ the integrand at $1+tx=0$ has value $+\infty$. It suffices to regard it as a function on the support of $\lambda$, where $1+tx\ge0$. At $t=0$ the loss is zero. In particular the representation holds for a product source $P\otimes\tau$ and product base reference $Q\otimes\tau$ on $M_d\overline\otimes\mathcal E$ with $P$ supported on $Q$, for an arbitrary von Neumann environment $\mathcal E$ and any normal environmental state $\tau$. The retained state and the environment of the reference may both be held fixed by also requiring $\omega(1\otimes Y)=0$ for all $Y\in\mathcal E$.

*Proof.* Write $a=\xi_\rho$, $p=s_M(\rho)$, and $A_t=\Delta_{\sigma_t,\rho}$. For every admissible $t$, including one at a singular endpoint, the vectors $ya+\zeta$ of (987.5) form a core for $A_t^{1/2}$ by its defining graph closure. On these vectors the form of $A_t$ is given by $\sigma_t(ypy^*)$, independent of $\zeta$ in the complement of the right support. Denote by $q_\omega$ its perturbation form. Polarization of the order bounds shows that $q_\omega$ vanishes along $\ker A_0^{1/2}$ and induces a Hermitian form on the images under $A_0^{1/2}$ of core vectors, with diagonal bounded by $\kappa$ times the squared image norm. Thus it has the form
$$
q_\omega[\eta]=\langle A_0^{1/2}\eta,H A_0^{1/2}\eta\rangle
$$
for a bounded self-adjoint $H$ with $\|H\|\le\kappa$, extended by zero on the orthogonal complement of the closure of those images. This follows from the bounded form representation and the cores in (987.5). When $\sigma_t\ge c_t\sigma_0$ for some $c_t>0$, the bounds above and below on the common core identify the form domains of $A_t$ and $A_0$. Fix $u>0$ and put
$$
R_u=(A_0+u)^{-1},\qquad K_u=A_0^{1/2}R_u^{1/2},\qquad H_u=K_u H K_u,\qquad v_u=R_u^{1/2}a.
$$
The resolvent of $A_t$ is $R_u^{1/2}(1+tH_u)^{-1}R_u^{1/2}$. Indeed the inner operator represents the $A_t+u$ form in the $A_0+u$ form norm, and is bounded below by $\min(1,c_t)$. The output reference is fixed by $\omega\circ\Phi=0$. The baseline assumption and the continuous nonnegative deficit of Theorem 987.2 show that the output resolvent expectation at every $u$ equals $\langle a,R_u a\rangle$. Therefore the new deficit is
$$
g_t(u)=\langle v_u,[(1+tH_u)^{-1}-1]v_u\rangle.
$$
It is nonnegative for both signs of sufficiently small $t$ and vanishes at zero, so its linear term is zero for each $u$. Expanding the inverse once more gives
$$
g_t(u)=t^2\langle w_u,(1+tH_u)^{-1}w_u\rangle,\qquad w_u=H_u v_u.
\tag{990.2}
$$
In particular the pointwise first variation cancels even when the perturbation pairs with the source.

Let $\lambda(E)=\int_0^\infty\langle w_u,\mathbf1_E(H_u)w_u\rangle\,du$. The fields $K_u$ and $R_u^{1/2}$ are norm continuous on $u>0$ by scalar functional calculus on $A_0$. The integrands are measurable first for continuous spectral functions, then for bounded Borel functions by bounded monotone convergence. Since $K_u$ is a positive contraction,
$$
H_u^2=K_u H K_u^2 H K_u\le\kappa^2 K_u^2,\qquad
\int_0^\infty\|w_u\|^2\,du
 \le\kappa^2\int_0^\infty\langle a,A_0(A_0+u)^{-2}a\rangle\,du\le\kappa^2.
$$
The last step follows by integrating the scalar kernel, which integrates to one at each positive spectral value and zero at zero. This proves countable additivity and the mass bound, and Tonelli applied to (990.2) proves (990.1) at every relatively faithful parameter.

For a remaining admissible endpoint $t$, let $s\uparrow1$ with $0<s<1$ and consider $st$. Then $\sigma_{st}\ge(1-s)\sigma_0$. The positive $A_t+u$ form on the common core implies $1+tH_u\ge0$ by density of that core in the $A_0+u$ form norm. Thus $1+tx\ge0$ for $\lambda$-almost every $x$. For fixed $u$ the resolvent quadratic form is the supremum of $2\operatorname{Re}\langle a,\eta\rangle-q_{A_t}[\eta]-u\|\eta\|^2$ over the same defining core at all parameters. It is convex and lower semicontinuous in the parameter. The deficit is nonnegative and zero at the origin, so $g_{st}(u)$ increases to $g_t(u)$ by convexity and lower semicontinuity. Its integral shares this limit. On the right of (990.1) use bounded convergence on $tx\ge0$ and monotone convergence on $tx<0$ for $1/(1+stx)$. This yields (990.1) at the endpoint, including infinite loss. For the product application, the tensor-product relative modular form gives $D_{\rm Araki}(P\otimes\tau\Vert Q\otimes\tau)=D(P\Vert Q)<\infty$. The retained embedding therefore has zero baseline loss. A nonfaithful $\tau$ is allowed by the supported forms. $\square$

**Corollary 990.2 (Fourth-order loss and coarsening).** Let $m_j=\int x^j\,d\lambda(x)$ for the measure of Theorem 990.1, and set $r=|t|\kappa<1$. Then
$$
t^2m_0-t^3m_1+\frac{t^4m_2}{1+r}
\le\mathcal L_\Phi(\rho,\sigma_t)
\le t^2m_0-t^3m_1+\frac{t^4m_2}{1-r},\qquad
m_1^2\le m_0m_2,\qquad m_2\le\kappa^2 m_0.
\tag{990.3}
$$
Suppose two such experiments are related by a fixed normal Schwarz coarsening, with the same final output and zero loss at the same baseline. Write $m_j$ and $\widehat m_j$ for their moments before and after coarsening. Then $m_0\ge\widehat m_0$, and equality implies $m_1=\widehat m_1$ and $m_2\ge\widehat m_2$.

*Proof.* Expand $(1+tx)^{-1}=1-tx+t^2x^2/(1+tx)$ and apply the support bound and Cauchy–Schwarz. For coarsening, Theorem 987.2 gives additivity and a nonnegative difference of the losses for both signs of $t$. Dividing by $t^2$ and expanding at zero gives the asserted sequence of comparisons. $\square$

**Proposition 990.3 (Sharp mass in a two-flag experiment).** For any $\kappa>0$ the bound $\kappa^2$ in Theorem 990.1 is sharp. Already for a retained qubit and two classical flags, the physical measures converge weakly to the measure of density $|x|$ on $[-\kappa,\kappa]$.

*Proof.* Give both flags weight $1/2$. Put $Q=\operatorname{diag}(q,h)$ with $h=1-q$, $0<q<1/2$, and put $P=|e_0\rangle\langle e_0|$. Use the conditional references $Q\pm t\kappa\sqrt{qh}X$, where $X$ interchanges the basis vectors. Both physical reference marginals stay fixed and the relative bound is $\kappa$. The elementary matrix log resolvent about $Q$ in each flag gives a positive measure with the same transform near zero as (990.1). Equality of all moments and density of polynomials on $[-\kappa,\kappa]$ identify the measure. At resolvent parameter $u>0$ this matrix computation places half of $\kappa^2 a_q(u)^2/(q+u)\,du$ at each of $\pm\kappa a_q(u)$, where $a_q(u)=\sqrt{qh/((q+u)(h+u))}$. Indeed the normalized perturbation is $\pm\kappa a_q(u)X$, and its action on $(Q+u)^{-1/2}e_0$ has equal squared projections on the two eigenspaces. The linear terms in the logarithms cancel between the flags. With $u=qy$, the total weight is $\kappa^2 h/((1+y)^2(h+qy))\,dy$, bounded by $\kappa^2(1+y)^{-2}\,dy$. Dominated convergence followed by $x=\kappa/\sqrt{1+y}$ gives density $|x|$ on the symmetric support. Its mass is $\kappa^2$, and its radial loss is $-\log(1-\kappa^2 t^2)$ on $|t|<1/\kappa$. The limiting integral diverges at both endpoints via the density near them. $\square$

## 991. Physical coarse graining that preserves the quadratic loss

**Proposition 991.1 (First coarsening loss at fourth order).** There is a fixed coarse graining of a three-flag environment for a product source on a retained qutrit. It preserves both physical reference marginals in the sense that the retained marginal stays fixed and the environmental one is sent to the source marginal by the same map. The quadratic and cubic coefficients of the entropy loss before and after coarsening agree. Their difference is $t^4/8+O(t^6)$ as $t\to0$. Splitting the merged flag with its original conditional probabilities produces a trace error between the two actual ordinary Petz returns of $t^2/8+O(|t|^3)$.

*Proof.* Take the retained basis $e_0,e_1,e_2$, source $P=|e_0\rangle\langle e_0|$, reference marginal $Q=I/3$, and
$$
X=|e_0\rangle\langle e_1|+|e_1\rangle\langle e_0|,\qquad
Z=\operatorname{diag}(0,1,-1).
$$
The flags have probabilities $1/4,1/4,1/2$, and the conditional reference densities are $(I+tH_i)/3$ with $H_1=X+Z$, $H_2=X-Z$, $H_3=-X$. They are faithful for small $|t|$, have unit trace and average to $Q$. The classical channel merges the first two flags. Their merged conditional density is $(I+tX)/3$, and the other one stays $(I-tX)/3$. All the conditional source densities are $P$. With $v=e_0$ the entropy loss is the weighted average of $-\langle v,\log(I+tH_i)v\rangle$. In the merged flag use $X$ in the same formula. All first moments vanish. The second moments are one because $H_i v=\pm e_1$. The average third moments in the merged group and its lift both vanish. For the fourth moment, $(X\pm Z)^2v=v\pm e_1$ and $X^2v=v$, giving an excess of one in that group of probability $1/2$. Multiplying by the fourth logarithmic coefficient $1/4$ gives $t^4/8$. Conjugation by $\operatorname{diag}(1,-1,1)$ sends $X+Z$ to $-(X-Z)$ and preserves $v$, so all odd moments cancel within this group. The post-coarsening group at $X$ is also even, which gives the $O(t^6)$ remainder.

For the channel that discards the flag, the fine joint reference has blocks $B_i=w_i(I+tH_i)/3$ and its image is $Q=I/3$. The ordinary return of $P$ has block $B_i^{1/2}Q^{-1/2}P Q^{-1/2}B_i^{1/2}=w_i|\psi_{H_i}\rangle\langle\psi_{H_i}|$, with $\psi_H=\sqrt{I+tH}\,v$. Apply the same formula to the coarse reference and the channel that discards its coarse flag. The trace norm comparison is on the fine flag-labelled space after the split. The vector has norm one since $\langle v,Hv\rangle=0$. The merged flag has vector $\psi_X$. The binomial series gives $\psi_{X\pm Z}-\psi_X=\mp t^2e_1/8+O(|t|^3)$. The difference of the corresponding pure-state matrices is $\mp t^2X/8+O(|t|^3)$ in trace norm. Since $\|X\|_1=2$, the two lifted flags together contribute $t^2/8+O(|t|^3)$, and the third flag agrees exactly. $\square$

Proposition 991.1 also separates loss comparison from measure domination. The two measures of Theorem 990.1 have equal mass, and their transforms differ at nonzero small $t$. Hence the fine measure cannot dominate the coarse measure. In particular no positive measure can represent their loss difference in the form (990.1), since its mass would have to vanish.

**Proposition 991.2 (Any prescribed even order in physical flag coarsening).** For every integer $k\ge1$ there is a retained $(k+2)$-level system with the same three flag probabilities and deterministic coarsening as in Proposition 991.1. The entropy loss removed by the coarsening is
$$
\frac{t^{2k+2}}{4(k+1)}+O(t^{2k+4}).
$$
Splitting with the original conditional probabilities produces trace error $|\binom{1/2}{k+1}|\,|t|^{k+1}+O(|t|^{k+2})$ between the actual ordinary returns.

*Proof.* Use $Q=I/(k+2)$ and $P=|e_0\rangle\langle e_0|$. Let $X$ be the adjacency matrix of the path $0,\ldots,k$, extended by zero on $e_{k+1}$, and let $Z=|e_k\rangle\langle e_k|-|e_{k+1}\rangle\langle e_{k+1}|$. The conditional references $(I+tH_i)/(k+2)$ with $H_1=X+Z$, $H_2=X-Z$, $H_3=-X$ are faithful for small $|t|$, have trace one and average to $Q$. The merged group has conditional perturbation $X$. Since a path from $0$ to $k$ needs at least $k$ steps and has exactly one walk of that minimal length,
$$
(X\pm Z)^j e_0=X^j e_0\quad(0\le j\le k),\qquad
(X\pm Z)^{k+1}e_0=X^{k+1}e_0\pm e_k .
$$
The diagonal unitary alternating signs along the path conjugates $X+Z$ to $-(X-Z)$ and fixes $e_0$. Thus all averaged odd scalar moments vanish. The even moment of order $2j$ is the squared norm of the $j$th vector power applied to $e_0$. At $2k+2$, the two signed perturbations increase its average by one over $X$. The merged group has weight $1/2$, so the log series gives the first formula. The square-root series has first vector difference $\pm\binom{1/2}{k+1}t^{k+1}e_k$. This vector is orthogonal to $e_0$ and its linear contribution to the pure-state difference has trace norm $2|\binom{1/2}{k+1}|\,|t|^{k+1}$. Multiplication by the group's total weight gives the second formula. $\square$

**Proposition 991.3 (Qubit rigidity for classical flag merging).** In a product-source experiment let the finite classical flags have positive probabilities $w_i$ and conditional reference densities $Q+tV_i$ with $\sum_i w_i V_i=0$, where $Q>0$ and each $V_i$ is Hermitian and traceless. Coarsen by a fixed partition of the flags. Let $\bar V_i$ denote the conditional average in the group containing $i$. For any source density $P$, the quadratic entropy-loss coefficients before and after merging agree if and only if every $V_i-\bar V_i$ annihilates the cyclic subspace generated by $\operatorname{ran}P$ under $Q$. In retained dimension two, equality forces $V_i=\bar V_i$ for all $i$. Splitting each group using its original conditional probabilities then recovers both state families and their ordinary returns exactly.

For $Q=I/2$ and conditional references $(I+tH_i)/2$, write $\bar H_i$ for their perturbation averages, $r=|t|\max_i\|H_i\|<1$, and $b=\frac12\sum_i w_i\|H_i-\bar H_i\|^2$. Here the norms in $r,b$ are operator norms and $b$ is exactly the difference of quadratic coefficients. The difference of actual losses obeys
$$
\frac{t^2 b}{(1+r)^2}\le\Delta_{\rm fine}-\Delta_{\rm coarse}
\le\frac{t^2 b}{(1-r)^2}.
\tag{991.1}
$$
The split coarse ordinary return differs from the fine ordinary return in trace norm by at most $|t|\sqrt{2b(1+r)/(1-r)}$.

*Proof.* Put $G_u=(Q+u)^{-1}$. The exact positive difference of the quadratic coefficients is the conditional variance
$$
\sum_i w_i\int_0^\infty
\|G_u^{1/2}(V_i-\bar V_i)G_u\sqrt P\|_2^2\,du .
$$
This follows from the resolvent coefficient and Hilbert–Schmidt conditional variance in each group. It vanishes precisely when $(V_i-\bar V_i)G_u\sqrt P=0$ for every $i,u>0$, by continuity and positivity. The linear span of the columns $G_u\sqrt P$ over all $u$ is precisely the $Q$-cyclic subspace of $\operatorname{ran}P$. Expanding at large $u$ proves one inclusion by extracting every power of $Q$, and finite-dimensional functional calculus proves the other. In dimension two, a traceless Hermitian matrix killing one nonzero vector is zero. The split channel acts only on classical flags. When $V_i=\bar V_i$, the reference, source and ordinary return all have constant conditional matrices in each group, giving the exact claim.

For the quantitative part write $D_i=H_i-\bar H_i$ and $M_i=I+t\bar H_i$, $B_i=I+tH_i$. The log resolvent expansion about $M_i$ cancels its linear term within each group and the deficit is exactly
$$
t^2\sum_i w_i\int_0^\infty
\operatorname{Tr}\!\left[P (M_i+u)^{-1}D_i(B_i+u)^{-1}D_i(M_i+u)^{-1}\right]du .
$$
The traceless Hermitian qubit matrix $D_i$ satisfies $D_i^2=\|D_i\|^2I$. Consequently the integrand without $w_i$ is between $\|D_i\|^2/(1+r+u)^3$ and $\|D_i\|^2/(1-r+u)^3$. Integrating gives (991.1), and the coefficient at $t=0$ identifies $b$. The mixed Sylvester formula gives $\|\sqrt{B_i}-\sqrt{M_i}\|\le |t|\|D_i\|/(2\sqrt{1-r})$. The physical conditional ordinary returns have factors $\sqrt{B_i}\sqrt P$ and $\sqrt{M_i}\sqrt P$, whose Hilbert–Schmidt norms are at most $\sqrt{1+r}$. Hölder bounds the trace distance of their squared factors by $|t|\|D_i\|\sqrt{(1+r)/(1-r)}$. Average over the lifted flags and use Cauchy–Schwarz to conclude. $\square$

The supported forms and matched entropy interpretation are those of §987. The radial measure uses the same relative modular resolvents with a single bounded order perturbation of the input reference. The coarsening examples and rigidity criterion use actual conditional densities and the ordinary return on the same flags. Yang's general von Neumann strip boundary identity remains an open comparison for this resolvent approach. [Yang, arXiv:2609.33815v2, §V.3](https://arxiv.org/html/2609.33815v2#S5.SS3)

## 追加锚（本行以下为增补区）

## 992. Finite coefficient four from averaged spectral functions

Use finite retained and environmental spaces, with densities $P,Q,\tau,B$, faithful $Q,\tau$, and the actual marginals $\operatorname{Tr}_E B=Q$ and $\operatorname{Tr}_R B=\tau$. Set $A=P\otimes\tau$ and
$$
R_B(P)=\sqrt B\,(Q^{-1/2}P Q^{-1/2}\otimes I)\sqrt B,\qquad
\Delta=D(A\Vert B)-D(P\Vert Q).
$$
The logarithm with subscript $+$ acts as $\log$ on the positive spectrum and as zero on the kernel. All fidelities below are root fidelities.

**Theorem 992.1 (Averaged spectral commutation).** Form the retained Hermitian matrices
$$
J=\operatorname{Tr}_E(\sqrt B(I\otimes\sqrt\tau)),\quad
L=\operatorname{Tr}_E((\log_+B)(I\otimes\tau)),\quad
Z=\operatorname{Tr}_E(\Pi_{\ker B}(I\otimes\tau)).
$$
If $J,L,Z$ commute with $Q$, then for every $P$ of finite loss and every $N\ge1$,
$$
F(A,R_B(P))\ge e^{-\Delta/2},\qquad
\frac12\|A^{\otimes N}-R_B(P)^{\otimes N}\|_1\le\sqrt{1-e^{-N\Delta}}.
\tag{992.1}
$$
In particular $\|R_B(P)-A\|_1^2\le4(1-e^{-\Delta})\le4\Delta$.

*Proof.* Let $\bar P$ be the pinching of $P$ by the distinct eigenspaces of $Q$. Finite loss is equivalent to $\operatorname{Tr}(PZ)=0$. The commutation assumption gives $\operatorname{Tr}(\bar P Z)=\operatorname{Tr}(P Z)$, so the pinched source also has finite loss. Its loss is the same because
$$
\Delta=\operatorname{Tr}P\left(\log Q+\operatorname{Tr}(\tau\log\tau)I-L\right).
$$
In fact the physical amplitudes
$$
U=\sqrt P\otimes\sqrt\tau,\qquad V=\sqrt B(Q^{-1/2}\sqrt P\otimes I)
$$
have Hilbert–Schmidt norm one and row states $A,R_B(P)$. Their real overlap is $\operatorname{Re}\operatorname{Tr}(P J Q^{-1/2})$. It is invariant under the same pinching. Apply the nonnegative spectral-weight Jensen argument of Theorem 38.1 to $\bar P$, which commutes with $Q$. That argument bounds this particular real overlap below by $e^{-\Delta/2}$. The physical amplitudes for $P$ therefore have the same bound. Their vectorizations are normalized purifications, and the same pair tensorizes on $N$ copies. The trace norm of the difference of two unit pure states is twice the square root of one minus their squared overlap. Partial trace gives (992.1). $\square$

Assume now that $B$ commutes with $I\otimes\tau$. Put $M=B(I\otimes\tau^{-1})$ and write
$$
\mathbb E_\tau(T)=\operatorname{Tr}_E[(I\otimes\sqrt\tau)T(I\otimes\sqrt\tau)].
$$
Then $M\ge0$, $\operatorname{Tr}_R M=I_E$ and $\mathbb E_\tau(M)=Q$. The three conditions of Theorem 992.1 are implied by commutation of $\mathbb E_\tau(\Pi_\alpha)$ with $Q$ for all spectral projections of $M$. Indeed $J=\mathbb E_\tau(\sqrt M)$, $Z=\mathbb E_\tau(\Pi_{\ker M})$, and
$$
L=\mathbb E_\tau(\log_+M)+\operatorname{Tr}(\tau\log\tau)I
-\operatorname{Tr}_E(\Pi_{\ker M}(I\otimes\tau\log\tau)).
$$
For a faithful $M$ the last summand vanishes. In the singular case the last summand is killed by either source once $\operatorname{Tr}(PZ)=\operatorname{Tr}(\bar P Z)=0$. To see this, $\Pi_{\ker M}$ commutes with $I\otimes\tau$ and the finite-dimensional inequality $-\tau\log\tau\le \|\log\tau\|\tau$ applies on every environmental eigenvalue. The same proof therefore applies with the three terms from $M$, including its kernel projection, for the normalized reference even when $L$ itself fails to commute.

**Corollary 992.2 (Two spectral values and the retained-qubit three-value case).** The bounds (992.1) hold at any retained dimension whenever the normalized $M$ has at most two distinct spectral values. They also hold at retained dimension two whenever $M$ has at most three distinct spectral values.

*Proof.* At two values each spectral projection is affine in $M$. At three values each has degree at most two in $M$. For a retained qubit write
$$
M=\tfrac12 I+\sum_{i=1}^3\sigma_i\otimes C_i,
$$
where $\sigma_i$ are the Pauli matrices and the Hermitian $C_i$ commute with $\tau$. The scalar term is fixed by $\operatorname{Tr}_R M=I_E$. In $M^2-M$ the retained off-scalar part is a sum of Pauli matrices tensored with $i[C_j,C_k]$. Each has zero weighted trace against $\tau$. Hence $\mathbb E_\tau(M^2)$ differs from $Q$ by a scalar matrix. This proves all the projected commutations needed above. $\square$

**Proposition 992.3 (Two-value qubit references and spin representations).** Suppose the retained dimension is two and $M$ has exactly two distinct spectral values. Write $M=\ell I+(h-\ell)\Pi$ with spectral projection $\Pi$ at $h>\ell$. The environmental marginal forces $\operatorname{Tr}_R\Pi=2a I_E$ for a scalar $0<a<1$. If $a=1/2$, the three Pauli coefficients of $\Pi$ commute with each other and with $\tau$, so $M$ has classical environmental flags. If $a\ne1/2$, then
$$
\Pi=a I-(1-2a)\sum_{i=1}^3\sigma_i\otimes S_i ,
\tag{992.2}
$$
where the $S_i$ are the generators of a direct sum of copies of one irreducible spin $j>0$, commute with $\tau$, and satisfy $|1-2a|=(2j+1)^{-1}$. In the latter case $Q=I/2$. Conversely these commuting or spin data, with the indicated scalar term, give a projection. Choosing $\ell\ge0$ and $h>\ell$ with $2\ell+2a(h-\ell)=1$ gives precisely the required normalized environmental marginal.

*Proof.* Write $\Pi=aI+\sum_i\sigma_i\otimes C_i$. Pauli multiplication in $\Pi^2=\Pi$ gives $\sum_i C_i^2=a(1-a)I$ and $i[C_j,C_k]=(1-2a)C_i$ for every cyclic triple $(i,j,k)$. At $a=1/2$ these are pairwise commutation and the scalar squared length. Otherwise set $S_i=-C_i/(1-2a)$. They obey $[S_j,S_k]=iS_i$ and have scalar Casimir $a(1-a)/(1-2a)^2$. By the finite-dimensional unitary representation theory of $\mathfrak{su}(2)$, the Casimir $j(j+1)$ is strictly increasing in the nonnegative half-integer spin and determines a single spin on all summands. Solving for $a$ gives the formula. Since each $S_i$ is a scalar multiple of a commutator and commutes with $\tau$, its weighted trace against $\tau$ is zero, so $Q=I/2$. The algebraic identities also prove the converse. $\square$

**Proposition 992.4 (Physical examples and the sharp collective profile).** The two-value class in Corollary 992.2 includes a faithful retained-qubit experiment with a noncommuting source and a strictly negative real spectral weight of Theorem 38.1. It also includes a retained-qutrit example with nontracial $Q$ and scalar environmental commutant. In the two-value class the linear coefficient four, the nonlinear one-copy profile $4(1-e^{-\Delta})$, and the finite-copy profile in (992.1) are sharp in the limits specified below.

*Proof.* For the first example take two flags of weights $4/7,3/7$ and conditional qubit densities with Bloch vectors $(3/10,0,2/5)$ and $(-2/5,0,3/10)$. Their normalized eigenvalues are $3/4,1/4$. Their true mean $Q$ is diagonal with entries $19/28,9/28$. Take $P$ to be the pure state of $(1,-1)/\sqrt2$. For the joint reference eigenvalue $3/7$ in flag one and the product reference eigenvalue $(9/28)(4/7)$, the real spectral weight is
$$
\frac47\left(\frac12\cdot\frac1{10}-\frac12\cdot\frac3{10}\right)=-\frac2{35}.
$$
All four joint reference eigenvalues are distinct, and all four product reference eigenvalues are distinct. The two spectral projectors here are therefore the full projectors at their stated values.

For the quantum qutrit example take a qubit environment of state $I/2$ and $M=I/4+\Pi/2$, where $\Pi$ projects onto $(|0,0\rangle+|1,1\rangle)/\sqrt2$ on the first two retained levels. Its environmental marginal is $I_E$. The retained mean is $\operatorname{diag}(3/8,3/8,1/4)$. Any environmental Hermitian matrix commuting with $M$ must preserve the maximally entangled line and is therefore scalar. A source superposing levels $0$ and $2$ does not commute with this retained mean.

For sharpness use the two-flag experiment of Proposition 990.3 with $\kappa=1$. Take $0<|t|<1$ and $P=|e_0\rangle\langle e_0|$. The conditionals $D_\pm=Q\pm t\sqrt{qh}X$ have the same two eigenvalues $\lambda_\pm$, with $\lambda_++\lambda_-=1$. In each flag the ordinary return has the original weight and is pure, with amplitude $D_\pm^{1/2}e_0/\sqrt q$. The squared magnitude of the coefficient at $e_1$ in either flag is
$$
b_q(t)^2=\frac{t^2h}{(\sqrt{\lambda_+}+\sqrt{\lambda_-})^2}.
$$
This follows from the degree-one interpolation of the square root. For each $N$ the half trace distance is exactly $\sqrt{1-(1-b_q(t)^2)^N}$, since every flag word has the same squared overlap. At fixed $t$, $q\downarrow0$ gives $b_q(t)^2\to t^2$ and $\Delta\to-\log(1-t^2)$ by Proposition 990.3. Thus the finite-copy and nonlinear one-copy bounds are attained in the limit for every fixed prescribed positive limiting loss, and the linear coefficient is sharp by letting $t\to0$. The same formula at $t_N^2=\lambda/N$, $q_N\downarrow0$, gives the limit $\sqrt{1-e^{-\lambda}}$ for $\lambda>0$. Indeed, write $m_q$ for the radial measure mass of Proposition 990.3. Then $m_q\to1$, and the bound $\left|(1+tx)^{-1}-1\right|\le |t|/(1-|t|)$ on $[-1,1]$ gives $\left|\Delta/t^2-m_q\right|\le |t|/(1-|t|)$ uniformly in $q$. Hence $N\Delta\to\lambda$ along every such sequence. The exact $b_q(t)$ formula gives $N b_{q_N}(t_N)^2\to\lambda$. $\square$

**Proposition 992.5 (The first obstruction to averaged commutation).** In the normalized retained-qubit setting, put $G=\sum_i C_i^2$, $v_i=\operatorname{Tr}(\tau C_i)$ and $w_i=\operatorname{Tr}(\tau C_iG)$. If $M$ has exactly four distinct spectral values, then $\mathbb E_\tau(\sqrt M)$ commutes with $Q$ exactly when $v\times w=0$. Under this condition the averages of all spectral projections commute with $Q$. There is a faithful two-qubit example with four spectral values, both actual marginals, scalar environmental commutant, and $v\times w\ne0$.

*Proof.* Set $T=\sum_i\sigma_i\otimes C_i$, so $T^2=I\otimes G+\sum_i\sigma_i\otimes D_i$ where $D_i=i[C_j,C_k]$ for cyclic triples. In $T^3=(TT^2+T^2T)/2$ the retained Pauli coefficient at $\sigma_i$ is $\{C_i,G\}/2$ plus a linear combination of commutators of the $C_j,D_k$. The weighted traces of these commutators vanish, since every coefficient commutes with $\tau$. The Pauli coefficient of $\mathbb E_\tau(T^3)$ is therefore $w_i$, a real number. Since $\mathbb E_\tau(T^2)$ is scalar, the commutator $[\mathbb E_\tau(M^3),Q]$ is $2i(w\times v)\cdot\sigma$. The polynomial of degree at most three interpolating $\sqrt{x}$ at the four spectral values has a strictly positive cubic coefficient. This is the third divided difference of $\sqrt{x}$, positive by its positive third derivative on $(0,\infty)$. When the lowest spectral value is zero, approximate it by positive values and use the uniform positive lower bound on the third derivative up to the largest eigenvalue in the mean-value formula. The coefficient remains positive by continuity of divided differences at distinct nodes. Since the lower-degree averages commute, this proves the equivalence. Every spectral projection is also a polynomial of degree at most three.

For the example take $\tau=I/2$ and $C_1=aI+xX$, $C_2=bY$, $C_3=cI+zZ$ on the environmental qubit, with $a=c=z=1/16$, $x=1/8$ and $b=1/32$. The sum of the three operator norms is below $1/2$, so $M=I/2+T$ is positive definite, with $\operatorname{Tr}_R M=I_E$. The weighted vectors satisfy
$$
v=(a,0,c),\qquad w=g v+(2ax^2,0,2cz^2),\qquad
g=a^2+x^2+b^2+c^2+z^2 ,
$$
so $v\times w\ne0$. If $M$ had at most three spectral values, polynomial reduction of $M^3$ to degree at most two would give a zero commutator. It therefore has four distinct values on the four-dimensional joint space. An environmental reducing operator must commute with both $X$ and $Y$ by the first two retained Pauli coefficients, so it is scalar. The two actual marginals are those of $B=M/2$. $\square$

Four spectral values already allow strict failure of the exponential fidelity bound. In the two-flag experiment of XV Theorem 983.4 the normalized matrix is $X\oplus Y$. The eigenvalues of $X$ are $1/4,3/4$, while those of $Y$ tend to $0,1$ and are positive before the limit. Thus there are exactly four values for small $q>0$. The strict inequality $2(1-F)>\Delta$ from that theorem gives $F<1-\Delta/2<e^{-\Delta/2}$. The three-value threshold in Corollary 992.2 is therefore sharp for the uniform exponential fidelity conclusion on retained qubits.

## 993. A physical obstruction to radial monotonicity of the actual quotient

**Proposition 993.1 (A coherent two-qubit radial counterexample).** There are two-dimensional retained and environmental systems, a pure retained source $P$, and a real reference ray $B_{\epsilon,s}$ with two fixed nontracial actual marginals, for which the ordinary squared trace quotient at $s=1/4$ exceeds its limit at $s=0^+$. No nontrivial environmental projection reduces $B_{\epsilon,s}$ for $s>0$.

*Proof.* Let $X,Y,Z$ be the Pauli matrices and $W=X\otimes X+Y\otimes Y+Z\otimes Z$. Set
$$
P=(I+Y)/2,\quad Q_\epsilon=\tau_\epsilon=(I+\epsilon Z)/2,\quad
B_{\epsilon,s}=Q_\epsilon\otimes\tau_\epsilon-s W/4.
$$
Pauli traces give both marginals exactly. At $\epsilon=0$, $W$ is twice swap minus the identity. The reference eigenvalues are $(1-s)/4$ on the triplet and $(1+3s)/4$ on the singlet. The ray is uniformly faithful for $0\le s\le1/4$ and all sufficiently small $\epsilon$. Swap invariance under identical rotations on both qubits permits computing the tracial quotients with $P=|e_0\rangle\langle e_0|$. In the product basis the middle block of $\sqrt{B_{0,s}}$ has diagonal $u=(\sqrt{1-s}+\sqrt{1+3s})/4$ and off-diagonal $v=(\sqrt{1-s}-\sqrt{1+3s})/4$. The middle block of the return minus source has trace $s/2$ and determinant $-v^2$. The other two entries are $-s/2$ and zero. The loss is the spectral log average with singlet weight $1/4$, yielding
$$
e_0(s)=\tfrac12\left(s+\sqrt{s^2+(\sqrt{1-s}-\sqrt{1+3s})^2}\right),\qquad
\Delta_0(s)=-\tfrac34\log(1-s)-\tfrac14\log(1+3s).
$$
The expansions at zero give $e_0(s)^2/\Delta_0(s)\to(3+\sqrt5)/3<7/4$. At $s=1/4$ the error is $(1+\sqrt{41-8\sqrt{21}})/8>19/50$, by squaring the comparison with $\sqrt{21}<2878/625$. The loss is $\frac14\log(256/189)<19/250$. For this bound put $x=67/445$ and use $\frac14\log(256/189)\le(x+x^3/(3(1-x^2)))/2<19/250$ by the positive $\operatorname{arctanh}$ series. Hence the finite quotient exceeds $19/10$.

Uniform faithfulness makes both the finite quotient and its tangent limit continuous at $\epsilon=0$. For the tangent limit, the return is analytic in $(\epsilon,s)$ and the loss has vanishing first derivative in $s$ by the marginal cancellation in Theorem 990.1. The quadratic loss coefficient at $\epsilon=0$ is $3/2>0$. On nearby rays the ratio tends to the squared trace norm of the linear return divided by the quadratic loss coefficient. This formula follows from trace-norm continuity even when the linear return has a kernel. The two strict inequalities therefore persist with room for any sufficiently small positive $\epsilon$, when the actual marginals are nontracial and $P$ fails to commute with $Q_\epsilon$. Finally if an environmental Hermitian $T$ commutes with the reference through $I\otimes T$, the retained $X$ and $Y$ coefficients force $[X,T]=[Y,T]=0$. Thus $T$ is scalar. $\square$

The spectral argument in §992 reuses the commuting-source case of Theorem 38.1 on an auxiliary pinched source. The examples and the trace comparison use the original physical source. The bounds apply at finite loss under their stated spectral hypotheses. The unrestricted finite coefficient for the paired-marginal product-source problem remains open. The explicit radial calculation in §993 and its faithful continuation were independently checked using the two-qubit square root and the rational logarithm bounds.

## 追加锚（本行以下为增补区）

## 994. Petz tensor-profile failure with an identical flag distribution

**Theorem 994.1 (Equal flag probabilities and a Poisson trace gap).** There is a faithful reference family on a retained qubit and a two-flag environment with both actual marginals. The environmental flag distributions of the product source and its ordinary Petz return agree exactly. Write $q$ for the smaller retained reference eigenvalue and $v=q^3$. Its positive entropy loss satisfies $\Delta/v\to d$ for a constant $d>0$. For every sequence with $Nv\to a\in(0,\infty)$,
$$
\frac12\|A^{\otimes N}-R^{\otimes N}\|_1
 \longrightarrow \mathcal D(a)
 =\mathbb E_{K\sim\operatorname{Pois}(a)}
       \sqrt{1-(1-\theta)^K},\qquad \theta=\frac{49}{949}.
\tag{994.1}
$$
Here $d<\theta-1/1024$. In particular $\mathcal D(1024)>\sqrt{1-e^{-1024d}}$. This strictly violates the finite-copy exponential trace profile for all sufficiently small $q$ along a physical sequence of copy numbers. The deficit in the limiting trace distance satisfies
$$
1-\mathcal D(a)=\tfrac12e^{-\theta a}
   + O\!\left(e^{-(2\theta-\theta^2)a}\right).
\tag{994.2}
$$
For this family the actual single-copy error satisfies
$$
\|A-R\|_1\sim\frac{xv}{2\sqrt q},
\qquad
\frac{\|A-R\|_1^2}{\Delta}\sim \frac{x^2}{4d}q^2,
\qquad x=\frac8{73}.
\tag{994.3}
$$

*Proof.* Let $Q=\operatorname{diag}(q,h)$ with $h=1-q$, and take the conditional density of the rare flag to be
$$
M=\frac{S^2}{949},\qquad
S=\begin{pmatrix}10&2\\2&29\end{pmatrix}.
$$
The entries of $M$ are $x=8/73$, $b=6/73$ and $1-x=65/73$ on the low diagonal, off diagonal and high diagonal, respectively. The conditional reference of the common flag is $C_q=(Q-vM)/(1-v)$. The matrix $S$ is positive definite and $C_q\succeq(q/2)I$ for small $q$ because $v=q^3$. The physical reference $B=vM\oplus(1-v)C_q$ has actual marginals $Q$ and $\tau=\operatorname{diag}(v,1-v)$. Set
$$
u_q=\frac{\sqrt{b^2+(x-q)^2}-b}{x-q},\qquad
z_q=\frac{(u_q,1)^{\mathsf T}}{\sqrt{q u_q^2+h}},\qquad
\psi_q=\sqrt Q\,z_q .
$$
Here $q<x$ and $u_q\to1/2$. Take $P=|\psi_q\rangle\langle\psi_q|$ and $A=P\otimes\tau$. The identity $(x-q)(u_q^2-1)+2bu_q=0$ gives $z_q^* M z_q=z_q^*Qz_q=1$. The affine definition of $C_q$ gives $z_q^*C_qz_q=1$ as well. The ordinary Petz return is
$$
R=v|\phi_{1,q}\rangle\langle\phi_{1,q}|
  \oplus(1-v)|\phi_{0,q}\rangle\langle\phi_{0,q}|,\qquad
\phi_{1,q}=\sqrt M\,z_q,\quad \phi_{0,q}=\sqrt{C_q}\,z_q .
$$
Both returned vectors are unit vectors. The source and return therefore have identical weights even before any asymptotic limit.

For the loss, use $G_Q(D)=\log Q-\log D+D\log_Q(D-Q)$ and cancel the derivatives with the exact retained mean. This gives
$$
\Delta=v\langle\psi_q,G_Q(M)\psi_q\rangle
 +(1-v)\langle\psi_q,G_Q(C_q)\psi_q\rangle .
$$
To bound the common term, write $H=D-Q$ and $R_X(s)=(X+sI)^{-1}$. The logarithm integral gives
$$
G_Q(D)=\int_0^\infty \left[R_D(s)-R_Q(s)+R_Q(s)H R_Q(s)\right]ds
      =\int_0^\infty R_Q(s)H R_D(s)H R_Q(s)\,ds.
$$
Indeed the first resolvent identity gives both $R_D-R_Q=-R_Q H R_D$ and $R_Q-R_D=R_D H R_Q$. Substituting these in that order proves the positive remainder in XV (983.27). For $D=C_q$, its norm is bounded by $|C_q-Q|^2\int_0^\infty (s+q)^{-2}(s+q/2)^{-1}\,ds=O(v^2/q^2)=o(v)$. In the rare term $\langle\psi_q,\log Q\,\psi_q\rangle\to0$ and the diagonal log-derivative terms tend to $x/4$ and $-x$. Its off-diagonal term is $O(\sqrt q\,|\log q|)$ by the divided difference of the logarithm. Thus
$$
d=-\langle e_H,\log M\,e_H\rangle-\frac{6}{73}>0.
$$
Scalar Jensen gives $-\langle e_H,\log M\,e_H\rangle\ge-\log(1-x)\ge x$, which proves positivity.

The gap $s$ between the two eigenvalues of $M$ satisfies $s^2=3393/5329$ and $797/1000<s<399/500$ by exact squaring. The smaller eigenvalue $\ell=(1-s)/2$ lies between $1/10$ and $203/2000$. Its spectral weight at $e_H$ is $\frac12(1-(57/73)/s)<\frac12(1-28500/29127)$. The series for the logarithm gives $-\log(1-\ell)\le\ell+\ell^2/(2(1-\ell))$. Also $-\log\ell<\log 10<7/3$, where the last inequality follows by summing the exponential series through degree six. Hence the rational upper bound
$$
d<
\frac{203}{2000}+
 \frac{(203/2000)^2}{2(1-203/2000)}
 +\frac7{6}\!\left(1-\frac{28500}{29127}\right)-\frac6{73}
 < \frac{49}{949}-\frac1{1024}
\tag{994.4}
$$
certifies the strict gap.

Put $\theta_{i,q}=1-|\langle\psi_q,\phi_{i,q}\rangle|^2$. The rare vector tends to $(7,30)^{\mathsf T}/\sqrt{949}$, so $\theta_{1,q}\to49/949$. For the common vector put $H=C_q-Q$ and $D=\sqrt{C_q}-\sqrt Q$. The mixed Sylvester equation $\sqrt{C_q}D+D\sqrt Q=H$ gives $\|D\|_2=O(v/\sqrt q)$. The exact equation $\sqrt Q D+D\sqrt Q=H-D^2$ then gives
$$
D=L+O(v^2/q^{3/2}),\qquad
L_{ij}=H_{ij}/(\sqrt{Q_{ii}}+\sqrt{Q_{jj}}),
$$
in Hilbert–Schmidt norm. Since $z_q$ stays bounded and $\sqrt q\,L/v$ tends to $-(x/2)|e_L\rangle\langle e_L|$, it follows that $\sqrt q(\phi_{0,q}-\psi_q)/v\to -(x/4)e_L$. Projecting onto the orthogonal complement of $\psi_q$ yields $\sqrt{\theta_{0,q}}\sim xv/(4\sqrt q)$. Each block is a pure-state comparison and keeps the source flag weight. Summing the two block trace norms proves (994.3). Cauchy–Schwarz on the exact flag formula bounds $\|A-R\|_1^2/4$ by $v\theta_{1,q}+(1-v)\theta_{0,q}$. The latter upper bound divided by $\Delta$ tends to $\theta/d>1$.

For $N$ copies, let $K$ count the rare flags. It has the same $\operatorname{Bin}(N,v)$ law under both hypotheses. On a word with $K=k$, the squared overlap is $(1-\theta_{1,q})^k(1-\theta_{0,q})^{N-k}$. The conditional Helstrom effect attains the full trace formula. When $Nv\to a$, $N\theta_{0,q}\to0$ and the count converges in total variation to $\operatorname{Pois}(a)$. The bounded summands converge at each fixed count, proving (994.1) and $N\Delta\to ad$. For $y\in[0,1]$, $1-\sqrt{1-y}=y/2+O(y^2)$ with a uniform constant. Substitution of $y=(1-\theta)^K$ and evaluation of the two Poisson moments give (994.2). Moreover $1-\mathcal D(a)\le e^{-a\theta}$ whereas $1-\sqrt{1-e^{-ad}}\ge e^{-ad}/2$. At $a=1024$, (994.4) implies $e^{-a(\theta-d)}<e^{-1}<1/2$, which proves the strict comparison. $\square$

**Corollary 994.2 (Binary reverse deficiency on the same family).** In the many-copy window of Theorem 994.1, the optimal reverse deficiency between the binary retained pair $(P^{\otimes N},Q^{\otimes N})$ and the full pair $(A^{\otimes N},B^{\otimes N})$ tends to zero. The ordinary Petz map sends the reference exactly and has source error converging to $\mathcal D(a)>0$.

*Proof.* Use the two-outcome measurement with effect $P^{\otimes N}$. Prepare $A^{\otimes N}$ on its positive result and $B^{\otimes N}$ on its negative result. The source is reproduced exactly. The reference half trace error is at most $\langle\psi_q,Q\psi_q\rangle^N\le(1-q)^N$, which tends to zero when $Nq^3\to a>0$. Forward partial trace is exact on both states. The ordinary map claims follow from its exact reference identity and Theorem 994.1. $\square$

The construction refines the four-value flag obstruction of XV Theorems 983.4–983.5 by fixing the two ordinary return probabilities to their source values. The normalized reference has four spectral values because the rare conditional spectrum is fixed in $(0,1)$ and the common conditional spectrum tends to $\{0,1\}$. Two flags and four normalized spectral values are minimal for this obstruction within classical flag experiments on a retained qubit. One flag gives $B=Q$, and Corollary 992.2 applies through three normalized spectral values.

## 追加锚（本行以下为增补区）

## 995. Exact tensor criteria for common flag probabilities

Let the retained dimension be finite. Consider positive semidefinite trace-one conditional reference matrices $M_i$ with positive flag probabilities $w_i$, true retained mean $Q=\sum_iw_iM_i>0$, and environment $\tau=\operatorname{diag}(w_i)$. The full reference is $B=\bigoplus_iw_iM_i$. Take a pure retained source $P=|\psi\rangle\langle\psi|$, the product source $A=P\otimes\tau$, and the ordinary return $R=\bigoplus_iw_i|\phi_i\rangle\langle\phi_i|$, where $\phi_i=\sqrt{M_i}Q^{-1/2}\psi$. Suppose $\|\phi_i\|=1$ for all $i$, so $A$ and $R$ have the same actual flag distribution. This normalization and the support condition for finite relative entropy are separate. Finite entropy requires $\psi\in\operatorname{supp}M_i$ in each flag of positive probability. Put $X_i=|\langle\psi,\phi_i\rangle|^2\in[0,1]$, $m_k=\sum_iw_i X_i^k$, and $D_N=\|A^{\otimes N}-R^{\otimes N}\|_1/2$.

**Theorem 995.1 (Tensor formula and the test for all copy numbers).** Let $a_k=(-1)^{k+1}\binom{1/2}{k}$ for $k\ge1$. Then
$$
1-D_N=\sum_{k\ge1}a_k m_k^N,\qquad
\frac12 m_1^N\le 1-D_N\le m_1^N,\qquad
0\le 1-D_N-\frac12m_1^N\le\frac12m_2^N.
\tag{995.1}
$$
For every finite entropy loss $\Delta=D(A\Vert B)-D(P\Vert Q)$, the inequality $D_N\le\sqrt{1-e^{-N\Delta}}$ holds for every integer $N\ge1$ if and only if $m_1\ge e^{-\Delta}$. If $m_1<e^{-\Delta}$, it fails whenever $(m_1e^\Delta)^N<1/2$. The complete sequence $(D_N)_{N\ge1}$ determines the probability law assigning weight $w_i$ to $X_i$.

*Proof.* In each flag word both states are pure and have the same word probability. The full trace distance sums the conditional pure-state distances, which are attained by the Helstrom effects in the corresponding blocks. Thus
$$
D_N=\mathbb E\sqrt{1-X^{(1)}\cdots X^{(N)}}
$$
for independent samples from the single-flag law. The scalar binomial series on $[0,1]$ is $1-\sqrt{1-x}=\sum_{k\ge1}a_k x^k$ with $a_k>0$, $a_1=1/2$ and $\sum_{k\ge1}a_k=1$. The sum identity at $x=1$ follows by monotone convergence from $x<1$. Taking expectations yields (995.1) since $0\le m_{k+1}\le m_k\le1$.

Concavity of $x\mapsto\sqrt{1-x}$ gives $D_N\le\sqrt{1-m_1^N}$. If $m_1<e^{-\Delta}$, (995.1) and $1-\sqrt{1-e^{-N\Delta}}\ge e^{-N\Delta}/2$ give the stated failure criterion. These arguments include $m_1=0$ or $m_1=1$. To recover the law, define the residual $S_k(N)=1-D_N-\sum_{j<k}a_jm_j^N$ recursively from the already recovered moments. Its $N$th root converges to $m_k$ because $a_km_k^N\le S_k(N)\le m_k^N$. If $m_k=0$ all these residuals are zero and so are the subsequent moments. Repeated positive moments are recovered by the same bounds. The moments determine a probability measure on $[0,1]$ by polynomial approximation of continuous functions. $\square$

**Proposition 995.2 (Sharp bounds at prescribed single-copy distance).** Put $\delta=D_1$. Then for every $N\ge1$,
$$
\sqrt{1-(1-\delta^2)^N}\le D_N\le 1-(1-\delta)^N.
\tag{995.2}
$$
For each prescribed $0<\delta<1$ and each $N$, the lower bound is attained by a faithful two-flag qubit experiment and the upper bound is approached by faithful three-flag qubit experiments with exactly that $\delta$. Both statements can use a pure source that fails to commute with the retained reference.

*Proof.* Use $U=\sqrt{1-X}$ so that $\mathbb E U=\delta$. With the other coordinates fixed, the function
$$
(u_1,\ldots,u_N)\longmapsto\sqrt{1-\prod_j(1-u_j^2)}
$$
is a convex function of each $u_j\in[0,1]$. Indeed it has the form $\sqrt{c+d u_j^2}$ with $c,d\ge0$. Successive conditional Jensen steps give the lower bound. Successive use of the chord joining the endpoints in each variable replaces $U$ by a Bernoulli variable on $\{0,1\}$ of mean $\delta$ and gives the upper bound.

For attainment use $Q=\operatorname{diag}(q,h)$ with $h=1-q$ and conditional references
$$
M_\pm=Q\pm t\sqrt{qh}\,X,\qquad 0\le t<1,
$$
where $X$ interchanges the retained coordinate vectors. Equal weights on opposite signs give mean $Q$. First use $\psi=e_0$. By Proposition 992.4 both flags have the same angle, with sine $b_q(t)=t\sqrt h/(\sqrt{\lambda_+}+\sqrt{\lambda_-})$, where $\lambda_\pm$ are the two eigenvalues of either conditional. This is continuous, starts at zero, and tends to $\sqrt h$ as $t\uparrow1$. Choose $q$ with $\sqrt h>\delta$, then choose $t<1$ giving $b_q(t)=\delta$. For a coherent source take $\psi=(\sqrt{1-\varepsilon},i\sqrt\varepsilon)^{\mathsf T}$ for small positive $\varepsilon$. Its prewhitened vector has pure imaginary relative coherence, hence both returned vectors remain normalized. Conjugation followed by $\operatorname{diag}(1,-1)$ fixes $\psi$, preserves $Q$ and interchanges $M_+$ and $M_-$. It gives equal angles on the two flags. By continuity a fixed $t<1$ with angle above $\delta$ keeps that strict inequality at sufficiently small $\varepsilon$, while the angle is zero at $t=0$. This gives exact lower attainment with a noncommuting source.

For the upper bound take a sequence of faithful pairs as above with common sine $b\to1$, obtainable by $q\downarrow0$, $t\uparrow1$ and, if desired, a sufficiently small positive $\varepsilon$ at each pair. Add a third flag with conditional $Q$ and probability $1-\delta/b$, and give each opposite sign flag probability $\delta/(2b)$. Its actual mean is $Q$ and the returned flag probabilities are preserved. The law of $U$ has exact mean $\delta$ and converges to the Bernoulli law of that mean. The tensor formula then gives the upper limiting value. $\square$

## 996. Finite flag reduction for the ordinary Petz trace score

**Theorem 996.1 (Few flags suffice for a strict score).** In the finite classical flag product-source setting at retained dimension $d$ with $Q>0$ and finite entropy loss, any strict single-copy bound violation
$$
\|A-R\|_1^2>c\Delta,\qquad c\ge0,
\tag{996.1}
$$
can be realized with the same $Q$, a pure source, and at most $d^2$ of the original conditional reference densities. The new flag weights have mean $Q$. If the original source is pure and all flag probabilities agree with those of its ordinary return, at most $d^2-1$ densities suffice, with that same source and the same flag probability agreement. On this common-flag class, any failure of the bound $D_N\le\sqrt{1-e^{-N\Delta}}$ for some copy number also yields a witness with at most $d^2-1$ flag densities failing the bound for some copy number. In particular the qubit bounds are four and three flags, respectively.

*Proof.* First consider the general trace statement. Both the loss and the matrix $A-R$ depend linearly on $P$. In a pure-state decomposition, convexity of the squared trace norm gives a violation by at least one pure component. Finite loss passes to every component of positive weight because the joint source support is contained in the reference support. The classical flag formulas at fixed $P,Q$ are
$$
\begin{aligned}
e(w)&=\|A-R\|_1
 =\sum_i w_i\bigl\|P-\sqrt{M_i}Q^{-1/2}P Q^{-1/2}\sqrt{M_i}\bigr\|_1,\\
\Delta(w)&=\sum_i w_i\operatorname{Tr}P(\log Q-\log_+ M_i).
\end{aligned}
$$
Finite entropy requires $\operatorname{supp}P\subseteq\operatorname{supp}M_i$ for every retained flag. The logarithm $\log_+M_i$ acts as the logarithm on that support, where its pairing with $P$ is evaluated. This support condition is preserved because the construction uses a subset of the original flags. Here only weights vary and the environment of each new product-source experiment is its own flag law. These two functions are affine on the finite polytope of weights $w_i\ge0$, $\sum_iw_i=1$, $\sum_iw_iM_i=Q$. Zero-weight flags are removed. If $e(w)^2-c\Delta(w)>0$, convexity of this function gives a vertex with positive value by expressing $w$ as a convex combination of vertices. Every vertex has affinely independent conditional densities on its support. Indeed an affine dependence $\sum_i b_iM_i=0$ with $\sum_i b_i=0$ would allow both signs of a sufficiently small perturbation $w_i\mapsto w_i\pm s b_i$ on its positive support. The real affine dimension of the trace-one Hermitian matrices is $d^2-1$, giving the first bound.

For a pure common-flag source set $z=Q^{-1/2}\psi$. Its allowed conditional densities lie in the extra affine hyperplane $\langle z,M_i z\rangle=1$. At $d\ge2$ the rank-one functional is independent of the trace functional, so the affine dimension is at most $d^2-2$. Dimension one has zero trace error and no strict witness. The same vertex argument therefore gives at most $d^2-1$ flags for the trace violation, and the normalization of each returned vector is preserved. In this class $m_1(w)$ is affine in the weights. By Theorem 995.1, failure at some copy number implies $e^{-\Delta(w)}-m_1(w)>0$. This function is convex on the same polytope, so a vertex gives positive value and Theorem 995.1 supplies a finite copy number witnessing failure there. $\square$

If $P$ and all original $M_i$ are real in a common retained basis, choose the source eigenvectors real in the first reduction. The same proof takes place in the real symmetric trace-one affine space. Its dimension is $d(d+1)/2-1$, and the common-probability constraint lowers it by one for a real pure source and $d\ge2$. Thus the two flag bounds are $d(d+1)/2$ and $d(d+1)/2-1$ in this real setting, which give three and two for a qubit.

The reduction in §996 constructs a new physical flag experiment by reweighting its conditional densities. The construction preserves the retained marginal and, in the common-flag case, the normalization of each returned block. The environment of the reduced experiment carries the resulting probability law.

## 追加锚（本行以下为增补区）

## 997. Exact angular coordinates for balanced real qubit flags

**Proposition 997.1 (A scalar interval for balanced real flags).** Let a real pure qubit source be $P=|\psi\rangle\langle\psi|$ with real, faithful retained reference $Q$. Let the conditional references $M_i$ be real symmetric densities with true mean $Q$ under positive weights $w_i$. Suppose every ordinary returned flag has probability $w_i$. In the retained orthonormal basis whose first vector is proportional to $Q^{-1/2}\psi$, there is an $a\in(0,1)$ with
$$
M_i=M(x_i),\quad Q=M(x_0),\quad
M(x)=\begin{pmatrix}a&x\\x&1-a\end{pmatrix},\quad
\sum_i w_i x_i=x_0,\quad |x_i|\le\sqrt{a(1-a)} .
$$
Every such family with faithful mean arises in this way. Set
$$
r(x)=\sqrt{a(1-a)-x^2},\quad
\beta(x)=\arctan\frac{x}{a+r(x)},\quad
\phi(x)=\frac{(a+r(x),x)^{\mathsf T}}{\sqrt{a(1+2r(x))}} .
$$
The source is $\psi=\phi(x_0)$. For finite entropy loss, the exact half trace distance and loss are
$$
\frac{\|A-R\|_1}{2}=\sum_i w_i|\sin(\beta(x_i)-\beta(x_0))|,
\qquad
\Delta=\sum_i w_i f(x_i)-f(x_0),\quad
f(x)=-\langle\psi,\log M(x)\psi\rangle.
\tag{997.1}
$$
The angle is strictly increasing on the open interval of faithful conditionals. Its range on the full interval is $[-\arccos\sqrt a,\arccos\sqrt a]$. The sine in (997.1) uses the actual angle difference throughout that range.

*Proof.* Put $z=Q^{-1/2}\psi$. A returned flag has its original probability precisely when $z^{\mathsf T}M_i z=1$. With the specified basis the upper diagonal entry of every $M_i$ equals $a=\|z\|^{-2}$, and trace one fixes the other diagonal. Conversely start with $M(x_0)>0$ and set $\psi=\sqrt{M(x_0)}e_0/\sqrt a$. This produces $z=e_0/\sqrt a$ and balances every flag. Cayley–Hamilton gives $\sqrt{M(x)}=(M(x)+r(x)I)/\sqrt{1+2r(x)}$, so the returned vector is exactly $\phi(x)$. Direct sums of pure-state trace norms and the entropy expression give (997.1). Differentiating on the interior yields $\beta'(x)=(1+(1-a)/r(x))/(1+2r(x))>0$. $\square$

## 998. Sharp low-eigenvalue exposure in balanced qubit recovery

Fix a faithful retained qubit density $Q=\operatorname{diag}(q,h)$, $h=1-q$, $0<q<1/2$. Let $\psi$ be a unit source vector and put $z=Q^{-1/2}\psi$. A conditional reference $M$ is balanced when $\langle z,Mz\rangle=1$. This is the exact condition of unchanged ordinary returned flag probability. Write $\ell$ for the smaller eigenvalue of $M$ and $p=|\langle e_L,\psi\rangle|^2$. When $\ell<q$, define
$$
R_0=\|z\|^2=p/q+(1-p)/h,\qquad c=\langle z,\psi\rangle=p/\sqrt q+(1-p)/\sqrt h,\qquad
b=\frac{1-\ell R_0}{1-2\ell}.
$$

**Theorem 998.1 (Exact envelope and its sharp collapse).** For each $0\le\ell<q$ and $p\in[0,1]$, the smallest possible source probability in the lower eigenspace of a balanced conditional $M$ is
$$
V(q,\ell,p)=
\left(\frac{c^2-b}{c\sqrt{R_0-b}+\sqrt b\,\sqrt{R_0-c^2}}\right)^2.
\tag{998.1}
$$
The minimum is attained with real data. Set $delta=q-ell$. Along every sequence $qdownarrow0$, $0leell<q$,
$$
\min_{0\le p\le1} V(q,\ell,p)\sim 2\delta\sqrt q .
\tag{998.2}
$$
Every sequence attaining the leading minimum obeys $p/(\delta\sqrt q)\to1/2$. In particular if $ell/q\to u<1$, the minimum is asymptotic to $2(1-u)q^{3/2}$. There is an absolute $C>0$ such that for all sufficiently small $q$ and every $0\le\ell<q$,
$$
V(q,\ell,p)\ge C\frac{(\delta+p/\sqrt q)^2}{\delta+p/q}.
\tag{998.3}
$$

*Proof.* For the upper eigenvector $m_+$ of $M$, the balancing equation reads $|\langle z,m_+\rangle|^2=b$. The bounds $1/h\le R_0\le1/q$, $0\le\ell<q$ give $0<b<R_0$. Also $c^2\ge1/h$ and
$$
1/h-b\ge\frac{q-\ell}{h(1-2\ell)}>0.
$$
Resolve both $\psi$ and $m_+$ along the unit direction $z/\sqrt{R_0}$ and its orthogonal complement. The triangle inequality bounds their overlap in modulus by $(c\sqrt b+\sqrt{R_0-c^2}\sqrt{R_0-b})/R_0$. Aligning the two components with common phases attains the bound and can be done with real data. The complementary probability is the square of $(c\sqrt{R_0-b}-\sqrt b\sqrt{R_0-c^2})/R_0$. Rationalizing this positive difference gives (998.1).

For the estimates put $g=q^{-1/2}-h^{-1/2}$ and $j=q^{-1}-h^{-1}$. Direct expansion gives
$$
\begin{aligned}
c^2-b&=\frac{\delta}{h(1-2\ell)}+
\left(2h^{-1/2}g+\frac{\ell j}{1-2\ell}\right)p+g^2p^2,\\
R_0-b&=\frac{\delta}{h(1-2\ell)}+\frac{1-\ell}{1-2\ell}jp,\\
R_0-c^2&=g^2p(1-p).
\end{aligned}
$$
These identities show that $c^2-b$ is bounded below by a positive constant times $\delta+p/\sqrt q+p^2/q$. Also $R_0-c^2\le R_0-b=O(\delta+p/q)$ and $c+\sqrt b=O(1+p/\sqrt q)$. The constants are uniform over $\ell<q$ for small $q$. Insert these bounds in (998.1), and use $(\delta+y)(1+y)\le2(\delta+y+y^2)$ for $0<\delta<1$, $y=p/\sqrt q$. This proves (998.3).

Put $p=x\delta\sqrt q$. For $x$ in a compact subinterval of $(0,\infty)$, the same identities give
$$
c^2-b=(1+2x+o(1))\delta,\qquad
R_0-b=(x+o(1))\frac{\delta}{\sqrt q},\qquad
R_0-c^2=(x+o(1))\frac{\delta}{\sqrt q},
$$
with errors uniform as $q\downarrow0$ and $0<\delta\le q$. Also $c,\sqrt b\to1$. Hence $V/(\delta\sqrt q)\to(1+2x)^2/(4x)$. By (998.3), this normalized quantity is at least $C(1+x)^2/(\sqrt q+x)$, which diverges if $x\to0$ or $x\to\infty$. The limiting function has a unique minimum $2$ at $x=1/2$. This proves (998.2) and the asserted location of every leading minimizer. $\square$

Finite loss in a balanced pure qubit experiment forces every positive-weight conditional to be faithful. If a conditional were rank one, finite loss would force it to be $P$. Balancing would then give $|\langle z,\psi\rangle|=1$, whereas faithfulness and trace one of $Q$ give $\langle z,\psi\rangle\ge h^{-1/2}>1$.

**Theorem 998.2 (Critical logarithmic loss for a nearly singular flag).** Let $0<\ell_q<q$ satisfy
$$
q^{3/2}\log(1/\ell_q)\longrightarrow L\in(0,\infty).
$$
For each $q$ minimize
$$
G_q(P,M)=\langle\psi,[\log Q-\log M+D(\log)_Q[M-Q]]\psi\rangle
\tag{998.4}
$$
over all pure qubit sources and balanced conditionals with smaller eigenvalue exactly $\ell_q$. This is a closed subset of the compact product of the unit source sphere and the unitary orbit with the specified eigenvalues. Both eigenvalues are positive, so $G_q$ is continuous there. The minimum converges to $2L$. There are faithful two-flag realizations with both actual marginals for which the rare weight $v=q^3$ and the full entropy loss obey $\Delta/v\to 2L$.

*Proof.* The positive ordered-resolvent remainder of Theorem 994.1 gives $G_q\ge0$. Positivity of the logarithm derivative and $M-Q\succeq-Q$ give $D(\log)_Q[M-Q]\succeq-I$. Writing $W$ for the actual source probability at the lower eigenvalue of $M$ yields
$$
G_q\ge W\log(1/\ell_q)-p\log(1/q)-(1-p)\log(1/h)-1 .
\tag{998.5}
$$
Here $\ell_q/q\to0$. For any sequence along which $G_q$ is bounded above, use (998.3) in (998.5) and put $x=p/q^{3/2}$. Since $\delta/q\to1$, the contribution $W\log(1/\ell_q)$ dominates a positive constant times $(1+x)^2/(\sqrt q+x)$ for small $q$. The negative source term has magnitude at most $xq^{3/2}\log(1/q)+O(q)$. Thus boundedness forces $x$ to stay in a compact subinterval of $(0,\infty)$, first excluding $x\to\infty$ by the linear lower growth and then excluding $x\to0$. Now (998.5) also gives $W=O(q^{3/2})$. Both $\psi$ and the upper eigenline of $M$ then tend to the high retained line, and $H_{HH}\to0$ for $H=M-Q$. In the expectation of $D(\log)_Q(H)$, the low diagonal term has magnitude at most $p/q=O(\sqrt q)$, the high term tends to zero, and the off-diagonal term is $O(\sqrt p\,|\log q|)=o(1)$ by the divided difference of $\log$. Also $\langle\psi,\log Q\,\psi\rangle=o(1)$. It follows that
$$
G_q=W\log(1/\ell_q)+o(1)
$$
on every bounded sequence, since the upper conditional eigenvalue tends to one. Theorem 998.1 therefore gives $\liminf G_q\ge2L$. For the matching upper bound choose $p=q^{3/2}/2$ and attain (998.1). Then $W\sim2q^{3/2}$, and the same direct estimates of the logarithm and derivative show $G_q\to2L$.

For the physical realization use this attaining $M$ in a flag of weight $v=q^3$, and use $C=(Q-vM)/(1-v)$ in the other flag. For small $q$, $C\succeq(q/2)I$ and both conditional matrices have trace one. The true retained mean is $Q$ and the environmental marginal is $\operatorname{diag}(v,1-v)$. The second flag is balanced because the first flag and the mean are balanced. After the mean cancels the logarithm derivatives, the full loss is $vG_q(P,M)+(1-v)G_q(P,C)$. The positive resolvent formula gives $G_q(P,C)=O(v^2/q^2)=o(v)$. Together these give $\Delta/v\to2L$. $\square$

**Corollary 998.3 (Copy thresholds for the attaining experiment).** Use the two-flag family chosen for the upper bound in Theorem 998.2 and fix $L\in(0,\infty)$. If $Nv\to a\in(0,\infty)$, then
$$
q^{-3/4}D_N\longrightarrow \sqrt2\,\mathbb E_{K\sim\operatorname{Pois}(a)}\sqrt K,
\qquad N\Delta\longrightarrow 2La .
$$
If $Nv q^{3/2}\to b\in(0,\infty)$, then $D_N\to\sqrt{1-e^{-2b}}$.

*Proof.* Use $\theta_{i,q}=1-|\langle\psi,\phi_{i,q}\rangle|^2$ as in Theorem 994.1. The rare vector $\sqrt M z$ has component at the lower conditional eigenline of magnitude at most $\sqrt{\ell_q}\|z\|$, and $\|z\|=O(1)$ because $p=q^{3/2}/2$. Thus its angle sine from $\psi$ differs from that of the upper conditional eigenline by $O(\sqrt{\ell_q})$. By Theorem 998.1 that latter sine is asymptotic to $\sqrt2 q^{3/4}$. Hence $\theta_{1,q}\sim 2q^{3/2}$. In the common flag, the mixed Sylvester equation for $\sqrt C-\sqrt Q$ and $C\succeq(q/2)I$ give $\|\sqrt C-\sqrt Q\|_2=O(v/\sqrt q)$ and $\theta_{0,q}=O(v^2/q)$ by applying the difference to $z$.

By Theorem 995.1 the trace distance is the expectation of $\sqrt{1-(1-\theta_{1,q})^K(1-\theta_{0,q})^{N-K}}$ for the common binomial count $K\sim\operatorname{Bin}(N,v)$. If $Nv\to a$, then $N\theta_{0,q}/q^{3/2}=O(v/q^{5/2})\to0$. At each fixed count the summand divided by $q^{3/4}$ tends to $\sqrt{2K}$. The squared scaled summand is bounded above by $(K\theta_{1,q}+N\theta_{0,q})/q^{3/2}$, whose expectations stay bounded. This gives uniform integrability of the scaled summand, so total-variation convergence of the count gives the first limit. If $Nv q^{3/2}\to b$, then $Nv\to\infty$ and $K/(Nv)\to1$ in probability by the binomial variance. Together with $N\theta_{0,q}=O(v/q^{5/2})\to0$ this makes the squared conditional overlap tend to $e^{-2b}$ in probability. The trace summand is bounded by one, which gives the second limit. $\square$

## 追加锚（本行以下为增补区）

## 999. Sharp trace control in the small diagonal balanced-qubit limit

Use a retained qubit and a finite classical flag distribution $(w_i)$ as in §995. Choose a basis with $Q^{-1/2}\psi=e_0/\sqrt a$, where $0<a<1$. There is a complex coordinate $z_i$ for each conditional matrix in this basis:
$$
M_a(z_i)=\begin{pmatrix}
a & \sqrt{a(1-a)}\,\bar z_i\\
\sqrt{a(1-a)}\,z_i & 1-a
\end{pmatrix},\qquad |z_i|\le1.
$$
Write $u=\sum_iw_i z_i$ for the coordinate of the actual retained mean $Q=M_a(u)$. Require $|u|<1$. The chart follows from the normalization of every flag and trace one, extending Proposition 997.1 to complex data. Conversely these matrices give physical balanced flags and source $\psi=\sqrt Q e_0/\sqrt a$. The finite-loss support condition forces every positive-weight flag to have $|z_i|<1$, by the rank-one obstruction of §998.

Put $s(z)=\sqrt{1-|z|^2}$ and $\epsilon_a=\sqrt a(1+|\log a|)$. With the basis and phase just fixed, define
$$
\phi_a(z)=\frac{(\sqrt a+\sqrt{1-a}\,s(z),\,\sqrt{1-a}\,z)^{\mathsf T}}
                  {\sqrt{1+2\sqrt{a(1-a)}\,s(z)}},
\qquad
\phi_0(z)=(s(z),z)^{\mathsf T}.
$$
The square-root calculation of Proposition 997.1 gives $\phi_a(z)=\sqrt{M_a(z)}e_0/\sqrt a$. In particular $\psi=\phi_a(u)$ and all these vectors are unit vectors. For fixed $a,u$, let $f_a(z)=-\langle\phi_a(u),\log M_a(z)\phi_a(u)\rangle$. Derivatives in $z$ are real derivatives in the plane. Write
$$
G_a(z,u)=f_a(z)-f_a(u)-Df_a(u)[z-u],\qquad
J_a(z,u)=1-|\langle\phi_a(u),\phi_a(z)\rangle|^2 .
$$
The physical loss is $\Delta=\sum_i w_i G_a(z_i,u)$ and the actual half trace distance is $\sum_i w_i\sqrt{J_a(z_i,u)}$. The tangent subtraction in $\Delta$ cancels by the exact retained mean.

**Theorem 999.1 (Uniform estimate including conditional spectra approaching zero).** For every $\kappa\in(0,1)$ there are constants $a_\kappa>0$ and $C_\kappa<\infty$ such that, whenever $0<a<a_\kappa$, $|u|\le1-\kappa$ and $|z|<1$,
$$
J_a(z,u)\le (1+C_\kappa\epsilon_a)G_a(z,u).
\tag{999.1}
$$
Consequently every such physical flag experiment satisfies $\|A-R\|_1^2\le4(1+C_\kappa\epsilon_a)\Delta$. The bound is uniform over flag laws, flag counts, and the rate of collapse of the conditional spectra and of $\Delta$. The asymptotic coefficient four is sharp.

*Proof.* Define the limiting tangent remainder using the weight of the first component of $\phi_0(u)$:
$$
G_0(z,u)
= s(u)^2\log\frac{s(u)^2}{s(z)^2}
 -2\operatorname{Re}(\bar u(z-u)).
$$
Put $t=s(z)/s(u)$. Direct expansion gives
$$
G_0(z,u)-\|\phi_0(z)-\phi_0(u)\|^2
 =2s(u)^2(t-1-\log t)\ge0 .
\tag{999.2}
$$
For two unit complex vectors $\xi,\eta$, $\|\xi-\eta\|^2-(1-|\langle\xi,\eta\rangle|^2)=|1-\langle\xi,\eta\rangle|^2$. Hence $G_0(z,u)\ge J_0(z,u)$ and $G_0(z,u)\ge|z-u|^2$.

For uniform passage to the finite matrix, write $\lambda_\pm(z)$ for its eigenvalues and $W_a(z,u)=\langle\phi_a(u),\Pi_-(z)\phi_a(u)\rangle$ for its lower spectral weight. Take $a<1/4$ so the eigengap is positive throughout the closed disk. The formulas
$$
\lambda_-=\frac{a(1-a)s(z)^2}{\lambda_+},
\qquad \Pi_-=\frac{\lambda_+ I-M_a(z)}{\lambda_+-\lambda_-}
$$
give $\lambda_+=1+O(a)$ and $\Pi_-=|e_0\rangle\langle e_0|+O(\sqrt a)$ uniformly on the disk. The same estimates hold through second derivatives after subtracting the indicated constants. Indeed $\lambda_+=(1+\sqrt{1-4a(1-a)s(z)^2})/2$. Its derivatives are $O(a)$ since $s(z)^2$ is polynomial and the discriminant is bounded away from zero for all sufficiently small $a$. The nonconstant off-diagonal entries in $M_a$ and their first derivatives are $O(\sqrt a)$, and its second derivatives are zero. The formula for $\phi_a(u)$ gives $\phi_a(u)=\phi_0(u)+O(\sqrt a)$ uniformly. Thus $W_a(z,u)=s(u)^2+O(\sqrt a)$ through second derivatives in $z$, uniformly in $u$.

The spectral logarithm gives the exact renormalized expression
$$
f_a(z)+s(u)^2\log a
= -(W_a-s(u)^2)\log a-W_a\log s(z)^2
-W_a\log(1-a)+(2W_a-1)\log\lambda_+ .
$$
On each closed disk $|z|\le r<1$, this expression differs from $-s(u)^2\log s(z)^2$ by $O_r(\epsilon_a)$ in the norm controlling all derivatives in $z$ of orders zero to two. For the singular boundary use $W_a\ge s(u)^2/2$ uniformly, owing to the lower bound on $s(u)$. Away from the explicit term $-W_a\log s(z)^2$, all terms on the right stay uniformly bounded on the full disk. The base value and its gradient stay bounded at $|u|\le1-\kappa$ by the derivative estimate in the smaller disk. As the added constant cancels out of the tangent remainder, this proves
$$
G_a(z,u)\ge \tfrac12 s(u)^2[-\log s(z)^2]-C'_\kappa .
$$
Choose $r\in(1-\kappa,1)$ sufficiently close to one so that $|z|>r$ implies $G_a(z,u)\ge1$. That region satisfies (999.1) by $J_a\le1$.

On the disk $|z|\le r$, the line segment from $u$ to $z$ stays in the same disk. Integrating the Hessian difference along it gives $|G_a-G_0|\le C_r\epsilon_a|z-u|^2$. The explicit vector formula gives $\phi_a=\phi_0+O_r(\sqrt a)$ with the same two derivatives. The functions $J_a$ and $J_0$ and their first derivatives in $z$ vanish at $z=u$ because the squared overlap of unit vectors has a maximum there. Their second derivatives differ by $O_r(\sqrt a)$ uniformly in $u$, so $|J_a-J_0|\le C_r\sqrt a|z-u|^2$. Using (999.2) and taking $a_\kappa$ smaller if needed now gives (999.1). Cauchy–Schwarz over the true flag law gives the trace bound. For sharpness take $u=0$, $\psi=e_0$, and two equal weights with $z=\pm t$. First take $a\downarrow0$ at fixed $0<t<1$. The half trace distance tends to $t$ and the loss to $-\log(1-t^2)$. Then take $t\downarrow0$, giving a squared full trace quotient tending to four. $\square$

**Theorem 999.2 (Sharp first correction to the finite trace coefficient).** Fix $0<\kappa<1$ and use the complex chart of Theorem 999.1 with $|u|\le1-\kappa$. At each fixed $a$, take the supremum $C_\kappa(a)$ of $\|A-R\|_1^2/\Delta$ over all these finite balanced flag experiments with $\Delta>0$. Then
$$
C_\kappa(a)=4-8\sqrt a+o(\sqrt a)\qquad(a\downarrow0).
\tag{999.3}
$$
In particular the finite coefficient four holds on the whole stated complex sector whenever $a$ is sufficiently small. The two opposite flags at $u=0$ attain the first correction in the small-displacement limit.

*Proof.* Fix the radius $r<1$ from the boundary estimate in Theorem 999.1, choosing it close enough to one so that $G_a\ge2$ on $|z|>r$. Write $\varepsilon=\sqrt a$ and $S=s(u)$. Uniformly on $|z|\le r$ the expansion of the unit vector is
$$
\phi_a(z)=\phi_0(z)+\varepsilon h(z)+O_r(\varepsilon^2),
\qquad h(z)=(|z|^2,-s(z)z)^{\mathsf T},
$$
through second derivatives. In the lower spectral projection the first-order off-diagonal entries are $-\varepsilon\bar z$ and $-\varepsilon z$. The spectral projector formula and the unit vector expansion give
$$
W_a(z,u)=S^2+\varepsilon W_1(z,u)+O_r(\varepsilon^2),
\qquad W_1(z,u)=2S\bigl(|u|^2-\operatorname{Re}(\bar u z)\bigr),
$$
also through second derivatives in $z$. The coefficient of $\varepsilon\log a$ in the renormalized $f_a$ is $-W_1$, an affine function of $z$. It cancels from $G_a$. The other first-order term in $f_a$ is $f_1(z,u)=-W_1(z,u)\log s(z)^2$. Define $G_1$ to be its tangent remainder at $z=u$, and $J_1$ the first-order term of $J_a$ obtained from the unit vector expansion. It follows that
$$
\begin{aligned}
G_a&=G_0+\varepsilon G_1+
  O_r\bigl(\varepsilon^2(1+|\log a|)|z-u|^2\bigr),\\
J_a&=J_0+\varepsilon J_1+O_r(\varepsilon^2|z-u|^2).
\end{aligned}
\tag{999.4}
$$
The quadratic displacement factors follow by integrating the Hessians. The constant and linear terms at $z=u$ vanish for both $J_a$ and its coefficients, by normalization. The remainders are uniform in $u$ on the specified compact base set.

For $z\ne u$ the quantity $G_0-J_0$ is strictly positive by (999.2), since the chord gap is $|1-\langle\phi_0(u),\phi_0(z)\rangle|^2$ and $\phi_0$ is injective. On approaching the diagonal in a direction $e$ of unit modulus,
$$
\frac{G_0-J_0}{|z-u|^2}\longrightarrow
\frac{(\operatorname{Re}(\bar u e))^2}{s(u)^2}
 + (\operatorname{Im}(\bar u e))^2 .
\tag{999.5}
$$
Indeed the term $2S^2(t-1-\log t)$ in (999.2) gives the real-part square divided by $S^2$ since $D s(u)[e]=-\operatorname{Re}(\bar u e)/S$. The normalized chord gap gives the imaginary-part square since $\langle\phi_0(u),D\phi_0(u)[e]\rangle=i\operatorname{Im}(\bar u e)$. The quadratic expansions are uniform on compact disks. The right side of (999.5) is at least $|u|^2$. Thus for each $\rho>0$ the quotient on the left is bounded below by a positive constant on $|z|\le r$ and $\max(|z|,|u|)\ge\rho$, with $z\ne u$. This follows by compactness away from the diagonal and (999.5) along it. On the same set, $G_a/|z-u|^2$ is uniformly bounded above by the integrated Hessian estimates. By (999.4), $(G_a-J_a)/G_a$ therefore has a positive lower bound there for sufficiently small $a$. On $|z|>r$, the choice of $r$ gives $(G_a-J_a)/G_a\ge1/2$.

At the origin $G_1(z,0)=0$ since $W_1(z,0)=0$. Also $\phi_a(0)=e_0$ and
$$
J_a(z,0)=\frac{(1-a)|z|^2}{1+2\sqrt{a(1-a)}\,s(z)} ,
\qquad J_1(z,0)=-2s(z)|z|^2 .
$$
The Hessian in $z$ of $G_1-J_1$ at $(z,u)=(0,0)$ is $4I$. These functions have Hessians continuous in both variables on compact disks and vanish to first order at $z=u$. Consequently along every sequence $z,u\to0$ with $z\ne u$,
$$
\frac{G_1-J_1}{|z-u|^2}\to2,
\qquad
\frac{G_0}{|z-u|^2}\to1 .
$$
For the second relation the limiting logarithm has Hessian $2I$ at $(z,u)=(0,0)$. If a sequence with $a\downarrow0$ has $(G_a-J_a)/(\varepsilon G_a)$ bounded above, the bounds away from the origin force $z,u\to0$. Formula (999.4) and $G_0-J_0\ge0$ then give
$$
\liminf_{a\downarrow0}\frac{G_a-J_a}{\varepsilon G_a}\ge2
$$
along that sequence. The comparison $G_a>0$ for $z\ne u$ follows from Theorem 999.1's Hessian and boundary estimates. The lower limit therefore holds for the infimum over all allowed pairs. In particular $J_a\le(1-2\sqrt a+o(\sqrt a))G_a$ uniformly. Cauchy–Schwarz over the flag distribution proves the upper bound in (999.3).

For the reverse bound, use $u=0$ and the two flags $z=\pm t$ with equal weights. Their conditional errors are equal, and the ratio of squared half trace distance to loss is $J_a(t,0)/G_a(t,0)$. Take the positive real $t$ to zero for each fixed $a$. From the integrated Hessians in (999.4), $G_a(t,0)/t^2$ has limit $1+O(a(1+|\log a|))$ since $G_1(t,0)=0$. The preceding exact formula for $J_a(t,0)$ gives the limiting numerator divided by $t^2$ as $(1-a)/(1+2\sqrt{a(1-a)})=1-2\sqrt a+O(a)$. This proves the matching lower bound at the same $a$. $\square$

**Corollary 999.3 (The exponential profile at all copy numbers).** Fix $\kappa\in(0,1)$ and $\gamma\in(0,4)$. Under the hypotheses of Theorem 999.2, if $a$ is sufficiently small and $\Delta\le(4-\gamma)\sqrt a$, then $D_N\le\sqrt{1-e^{-N\Delta}}$ for every $N\ge1$.

*Proof.* The pointwise bound in the proof of Theorem 999.2 gives $\sum_iw_iJ_a(z_i,u)\le(1-2\sqrt a+o(\sqrt a))\Delta$, uniformly in the experiment. Under the stated loss condition this is at most $\Delta-\Delta^2/2\le1-e^{-\Delta}$ for small $a$. Therefore $m_1=1-\sum_iw_iJ_a(z_i,u)\ge e^{-\Delta}$ and Theorem 995.1 applies. $\square$

## 追加锚（本行以下为增补区）

## 1000. Sharp trace constants at the boundary and on the full balanced disk

Use the balanced pure qubit experiments of §999. The conditional references $M_i=M_a(z_i)$ are complex qubit densities with positive probabilities $w_i$, true mean $Q=M_a(u)$, and $u=\sum_iw_i z_i$ in the open disk. The first diagonal entry $a$ is taken in the basis of the prewhitened source $Q^{-1/2}\psi=e_0/\sqrt a$. The product source $A$ and its ordinary Petz return $R$ have the same actual flag probabilities. The finite-loss assumption implies that each conditional is faithful by §998. Write $D_1=\|A-R\|_1/2$ and $\Delta=D(A\|B)-D(P\|Q)$.

**Theorem 1000.1 (Sharp boundary coefficient two).** Along every sequence of these experiments with $a\downarrow0$, $|u|\to1$ and $\Delta>0$,
$$
\limsup \frac{\|A-R\|_1^2}{\Delta}\le2 .
\tag{1000.1}
$$
Real two-flag families realize the limit two. All rates of approach to the boundary, conditional spectral collapse and vanishing loss are allowed.

*Proof.* Change to an eigenbasis $e_L,e_H$ of $Q$ with eigenvalues $q\le h$, and write $p=|\langle e_L,\psi\rangle|^2$. Since $\psi=\sqrt Q e_0/\sqrt a$ and $\det Q=a(1-a)(1-|u|^2)$,
$$
q\le 2a(1-|u|^2),\qquad p\le q/a,\qquad
\frac{p}{q}=\frac{|\langle e_L,e_0\rangle|^2}{a}\ge\frac{1-a/h}{a}.
$$
The last inequality uses $a=\langle e_0,Qe_0\rangle\ge h|\langle e_H,e_0\rangle|^2$. In particular $q,p\to0$ and $p>0$ for small $a$.

For each flag split $\phi_i-\psi=L_i+H_i$ where
$$
L_i=\frac{\psi_L}{\sqrt q}(\sqrt{M_i}-\sqrt Q)e_L,\qquad
H_i=\frac{\psi_H}{\sqrt h}(\sqrt{M_i}-\sqrt Q)e_H .
$$
Write $U^2=\sum_iw_i\|L_i\|^2$ and $V^2=\sum_iw_i\|H_i\|^2$. The root-column comparison (983.9) gives
$$
V^2\le K_{\sqrt{q/h}}^2\,\frac{q(1-p)}{hp}\,U^2=O(a)U^2 .
$$
The constant is absolute as $q\downarrow0$. The comparison uses both actual marginals of the block reference as in (983.5)–(983.9).

Let $\ell_i\le h_i$ be the eigenvalues of $M_i$ with unit eigenvectors $m_{i,-},m_{i,+}$. Put $s_i=\sqrt{\ell_i/q}$. In the physical row identity (983.10), the two poles in the lower row of the $i$th flag are $r_i=1/s_i$ and $t_i=\sqrt{h/\ell_i}$. Indeed the full joint eigenvalue of that row is $w_i\ell_i$ and the actual environmental eigenvalue is $w_i$. The raw displacement entries in that row are $\langle m_{i,-},L_i\rangle$ and $\langle m_{i,-},H_i\rangle$, with weight $w_i$ outside the energy. The quadratic term without the integral bounds the two column norms below by $(1-\gamma)(U^2+V^2)$, where $\gamma=x/\sinh x$ and $x=\frac12\log(h/q)$. For $T>0$ set
$$
I_T(s)=\int_0^T\frac{dw}{(1+w)(1+sw)^2},\qquad A_T(s)=1+2I_T(s),
$$
and fix $0<\eta<1$. Restrict the nonnegative integral term to the lower row of each flag and to $0\le w\le T$. Use $|\alpha+\beta|^2\ge(1-\eta)|\alpha|^2-\eta^{-1}|\beta|^2$, and bound the high-pole function by one. It follows that
$$
\begin{aligned}
F_T&=\sum_iw_i\bigl[A_T(s_i)|\langle m_{i,-},L_i\rangle|^2+
                            |\langle m_{i,+},L_i\rangle|^2\bigr],\\
\Delta&\ge (1-\eta-\gamma)F_T-\frac{2}{\eta}\log(1+T)V^2
 \ge (1-\eta-\gamma-O_{T,\eta}(a))F_T.
\end{aligned}
\tag{1000.2}
$$
Here $U^2\le F_T$. This estimate compares errors relative to the actual loss at any positive scale.

Both returned and source vectors in each flag are unit vectors. Their half trace distance is $\|(I-P)\phi_i\|$. The unique orthogonal source direction has high-coordinate modulus $\sqrt p$ in the retained eigenbasis. Therefore
$$
D_1\le \sum_iw_i|\langle e_L,L_i\rangle|+\sqrt p\, U+V .
$$
Resolve the first term in the conditional eigenbases and use weighted Cauchy–Schwarz with the weights of $F_T$. Since $|\langle m_{i,-},e_L\rangle|\le1$ and $h_i\ge1/2$, the exact mean gives
$$
\begin{aligned}
\sum_iw_i|\langle e_L,L_i\rangle|
&\le \sqrt{F_T}\left(\sum_iw_i\frac1{A_T(s_i)}
                  +\sum_iw_i|\langle m_{i,+},e_L\rangle|^2\right)^{1/2},\\
\sum_iw_i|\langle m_{i,+},e_L\rangle|^2
&\le 2\sum_iw_i\langle e_L,M_i e_L\rangle=2q,\qquad
\sum_iw_i s_i^2\le1 .
\end{aligned}
\tag{1000.3}
$$
The last relation uses $\ell_i\le\langle e_L,M_i e_L\rangle$ before taking the mean.

For $s>0$ the substitution $r=w/(1+w)$ gives
$$
I_\infty(s)=\int_0^1\frac{1-r}{(1+(s-1)r)^2}\,dr
\ge\frac{9}{2(s+2)^2}.
$$
The inequality is Jensen against the probability density $2(1-r)$ of mean $1/3$. It proves
$$
\frac1{1+2I_\infty(s)}
 \le \frac{(s+2)^2}{(s+2)^2+9}
 \le \frac{s^2+5}{12}.
$$
The second step follows from $(s^2+5)((s+2)^2+9)-12(s+2)^2=(s-1)^2(s^2+6s+17)$. At $s=0$ the integral diverges and the inequality extends by zero on the left. The decreasing continuous functions $1/A_T$ converge uniformly to $1/(1+2I_\infty)$ on $[0,\sqrt7]$ by monotone compact convergence to a continuous limit. Continuity at zero follows from divergence of $I_\infty(s)$ as $s\downarrow0$, by monotone convergence in the integral. For $s\ge\sqrt7$ the bound $(s^2+5)/12\ge1$ already applies at finite $T$. Thus for a scalar error $\epsilon_T\downarrow0$,
$$
\sum_iw_i\frac1{A_T(s_i)}\le \frac12+\epsilon_T .
\tag{1000.4}
$$
This estimate remains uniform for arbitrary flag counts and spectra.

Combine (1000.2)–(1000.4) and $V=O(\sqrt a)U$. Along the sequence in the theorem, for each fixed $T,\eta$,
$$
\limsup \frac{D_1^2}{\Delta}\le\frac{1/2+\epsilon_T}{1-\eta}.
$$
Let $T$ tend to infinity and $\eta$ tend to zero. The full trace norm is $2D_1$, proving (1000.1).

For sharpness take a real mean $0<u<1$ and two equal flags $z_\pm=u\pm t$ with $0<t<1-u$. For each such $u,t$, the vector and log expansions in §999 give convergence of $D_1$ and $\Delta$ as $a\downarrow0$ to their $J_0,G_0$ expressions. Next take $t\downarrow0$. The squared angle derivative of $\phi_0$ in this real direction is $1/(1-u^2)$ and the quadratic coefficient of $G_0$ is $(1+u^2)/(1-u^2)$. The limiting quotient with the full trace norm is $4/(1+u^2)$. Choosing $u\uparrow1$ and then choosing $t,a$ at each $u$ so that the two preceding limits are approximated with errors tending to zero constructs the required simultaneous sequence. The retained mean is exact and both conditional coordinates are strictly inside the disk for every member. $\square$

**Corollary 1000.2 (Sharp full-disk coefficient).** At each fixed $a$, let $C(a)$ be the supremum of $\|A-R\|_1^2/\Delta$ over the same balanced flag experiments with $\Delta>0$ and all $|u|<1$. Then
$$
C(a)=4-8\sqrt a+o(\sqrt a)\qquad(a\downarrow0).
$$
In particular the single-copy coefficient four holds at sufficiently small $a$ uniformly over the entire complex disk of means.

*Proof.* Theorem 1000.1 implies the existence of $a_0,\kappa>0$ such that $0<a<a_0$ and $1-\kappa<|u|<1$ give quotient at most three. Otherwise taking $a,\kappa$ successively below $1/n$ would contradict (1000.1). On the remaining compact subdisk Theorem 999.2 gives the sharp expansion, including lower witnesses at $u=0$ whose quotients tend to four. For all sufficiently small $a$ the supremum over the compact subdisk is above three and equals the full-disk supremum. $\square$

**Theorem 1000.3 (Coefficient two after accounting for the returned environment).** Let $P=|\psi\rangle\langle\psi|$ be pure on the retained qubit, and let $B$ be a reference on the retained qubit and an arbitrary finite quantum environment with actual marginals $Q=\operatorname{diag}(q,h)$ and $\tau$. Use the product source $A=P\otimes\tau$, its ordinary return $R$, and the loss $\Delta$ of (985.1). Put $p=|\langle e_L,\psi\rangle|^2$ and $d_E=\|\operatorname{Tr}_{\mathsf H}(R-A)\|_1$. Along every sequence with $p\to0$, $q/p\to0$ and $0<\Delta<\infty$,
$$
\limsup \frac{(\|A-R\|_1-d_E)^2}{\Delta}\le 2.
\tag{1000.5}
$$
The constant is sharp with $d_E=0$ on a qubit environment and a faithful reference with scalar environmental commutant.

*Proof.* Restrict to the support of $\tau$. First take $B$ faithful there. With $Z=\sqrt\tau$, write the source amplitude as $S=\psi\otimes Z$ and the return amplitude as $S+C$, where
$$
C=L+H,\qquad
L=\frac{\psi_L}{\sqrt q}(\sqrt B-\sqrt Q\otimes Z)(e_L\otimes I),\qquad
H=\frac{\psi_H}{\sqrt h}(\sqrt B-\sqrt Q\otimes Z)(e_H\otimes I).
$$
The Hilbert–Schmidt norms $U=\|L\|_2$, $V=\|H\|_2$ satisfy $V=O(\sqrt{q/p})\,U$ by (983.9). Also $U\le2\sqrt p$. Each of the two amplitude terms forming $L$ has squared Hilbert–Schmidt norm $p$ by the actual retained marginal of $B$. The two-pole energy (985.5) has $\gamma=x/\sinh x\in(0,1)$ for $x=\frac12\log(h/q)>0$ and gives $U^2+V^2\le\Delta/(1-\gamma)$. In particular $\|C\|_2^2=O(\sqrt p\,\sqrt\Delta)$ along the sequence, by using the absolute bound for one factor and the loss bound for the other.

Take the complete joint reference eigenbasis $Bv_y=\lambda_yv_y$ and the environmental eigenbasis $\tau|l\rangle=\tau_l|l\rangle$. Put $s_{yl}=\sqrt{\lambda_y/(q\tau_l)}$. Write $L_{yl},H_{yl}$ for the actual entries of the amplitude operators in these bases, which include the environmental weights as specified in (985.5). The same truncated integral argument as in (1000.2), now on every row, gives
$$
F_T=\sum_{y,l}A_T(s_{yl})|L_{yl}|^2,\qquad
\Delta\ge(1-\eta-\gamma-O_{T,\eta}(q/p)) F_T
$$
for fixed $T>0$ and $\eta\in(0,1)$. Here the high column contribution costs at most $2\eta^{-1}\log(1+T)V^2$ and $U^2\le F_T$.

Let $L^{(L)}=(\langle e_L|\otimes I)L$ denote the low retained output of $L$. For any contraction $T_0$ on the environment use the test operator $W=(e_L\otimes T_0)Z$. Then $\operatorname{Tr}(W^\dagger L)=\operatorname{Tr}(T_0^\dagger L^{(L)}Z)$. The tests obey the two moment bounds
$$
\begin{aligned}
\sum_{y,l}|W_{yl}|^2&=\|T_0 Z\|_2^2\le1,\\
\sum_{y,l}s_{yl}^2|W_{yl}|^2
 &=q^{-1}\sum_y\lambda_y\,\|T_0^\dagger(\langle e_L|\otimes I)v_y\|^2
 \le q^{-1}\operatorname{Tr}[(|e_L\rangle\langle e_L|\otimes I)B]=1 .
\end{aligned}
$$
The second identity uses the factor $\sqrt{\tau_l}$ in $W_{yl}$ and its cancellation with the denominator of $s_{yl}^2$. The uniform scalar majorant used for (1000.4) gives $\sum_{y,l}|W_{yl}|^2/A_T(s_{yl})\le1/2+\epsilon_T$. Weighted Cauchy–Schwarz and trace-norm duality therefore prove
$$
\|L^{(L)}Z\|_1\le\sqrt{(1/2+\epsilon_T)F_T}.
\tag{1000.6}
$$

Write $X=R-A=CS^\dagger+SC^\dagger+CC^\dagger$ in retained output blocks. The diagonal identity $X_{HH}=\operatorname{Tr}_{\mathsf H}X-X_{LL}$ yields $\|X\|_1-d_E\le2\|X_{LL}\|_1+2\|X_{LH}\|_1$. In $X_{LH}$ the linear term containing $C^{(L)}Z$ has coefficient $\overline{\psi_H}$. The other linear term is bounded in trace norm by $\sqrt p\,\|C\|_2$. Replacing $C^{(L)}$ by $L^{(L)}$ costs at most $V$, since $\|Z\|_2=1$. The two linear terms of $X_{LL}$ cost at most $2\sqrt p\,\|C\|_2$, and each quadratic block costs at most $\|C\|_2^2$. These Hölder bounds prove
$$
\frac{\|X\|_1-d_E}{2}\le
\|L^{(L)}Z\|_1+O\!\left((\sqrt p+\sqrt{q/p})\sqrt\Delta\right).
$$
The difference on the left is nonnegative by trace-norm contractivity. Use (1000.6), then let $T$ grow and $\eta$ decrease to obtain (1000.5). For finite-loss singular $B$, apply the finite estimates to $(1-\epsilon)B+\epsilon Q\otimes\tau$ and send $\epsilon$ to zero at fixed data. Both actual reference marginals are fixed. The return and its environmental error are continuous by the square root formula. Convexity in the second entropy argument and lower semicontinuity give convergence of the loss. This extends the same estimates with no positive spectral floor.

For sharpness start with any real two-flag attaining sequence from Theorem 1000.1. Work in its balanced basis $e_0,e_1$ and the two flag coordinates. Its positive reference square root has diagonal environmental blocks $A_0,D_0$ and real diagonal off-diagonal block $K=K^\dagger$. The two entries of $K$ are distinct, since for positive coordinate $z$ the quantity $z/\sqrt{1+2\sqrt{a(1-a)}s(z)}$ strictly increases. The two-flag witnesses can be chosen with $z_\pm>0$. Replace $\tau=I/2$ by $\tau_\epsilon=I/2+\epsilon X_E$ where $X_E$ interchanges the two flag coordinates, and form
$$
Y_\epsilon=\begin{pmatrix}
(a\tau_\epsilon-K^2)^{1/2}&K\\
K&((1-a)\tau_\epsilon-K^2)^{1/2}
\end{pmatrix},\qquad B_\epsilon=Y_\epsilon^2 .
$$
For each member the two square-root arguments and $Y_\epsilon$ remain positive definite at sufficiently small $\epsilon$ by continuity from the original faithful experiment. The environmental marginal is exactly $\tau_\epsilon$ and the upper retained diagonal of $Q_\epsilon=\operatorname{Tr}_E B_\epsilon$ is $a$. Choose $\psi_\epsilon=\sqrt{Q_\epsilon}e_0/\sqrt a$. The ordinary return is $Y_\epsilon(|e_0\rangle\langle e_0|\otimes I)Y_\epsilon/a$. Taking its environmental marginal gives $((a\tau_\epsilon-K^2)+K^2)/a=\tau_\epsilon$. An environmental operator commuting with $B_\epsilon$ also commutes with its square root and with $\tau_\epsilon$. It must commute with diagonal $K$ of distinct entries, and then commutation with $\tau_\epsilon$ for $\epsilon>0$ forces it to be scalar. The balanced basis is used to construct $B_\epsilon$. For the low and high coordinates in (1000.5), use an eigenbasis of the actual marginal $Q_\epsilon$. At each unperturbed witness the smaller eigenvalue $q_0$ is positive and simple. Its spectral projection $\Pi_{L,\epsilon}=(h_\epsilon I-Q_\epsilon)/(h_\epsilon-q_\epsilon)$ therefore varies continuously for small $\epsilon$. The relevant population is
$$
p_\epsilon=\|\Pi_{L,\epsilon}\psi_\epsilon\|^2
=\frac{q_\epsilon}{a}\langle e_0,\Pi_{L,\epsilon}e_0\rangle .
$$
In the eigenbasis of $Q_\epsilon$ the product source and ordinary return are conjugated by the same retained unitary tensored with $I_E$. The return formula has this covariance because positive square roots and inverse square roots commute with unitary conjugation. The two relative entropies and the joint trace norm are unitarily invariant, and the environmental marginal and scalar environmental commutant are invariant under retained conjugation. For each witness choose $\epsilon>0$ so small that the changes in $q,p,q/p$ and the finite positive-loss trace quotient tend to zero along the sequence. Continuity at that witness follows from $q_0,p_0,\Delta_0>0$, the simple retained eigenvalues and faithfulness of the reference. The resulting faithful quantum environment family attains two and has $d_E=0$ exactly. $\square$

## 追加锚（本行以下为增补区）

## 1001. The collective testing window at the balanced boundary

**Theorem 1001.1 (Sharp collective bound at bounded total loss).** Use the physical product source, faithful or finite-loss reference, and ordinary Petz return from Theorem 1000.3. The retained qubit source may be mixed. Write $p=\langle e_L,P e_L\rangle$ in the eigenbasis of the actual retained marginal. Along any sequence with $p\to0$, $q/p\to0$, and $N\Delta\to t\in[0,\infty)$,
$$
\limsup \frac12\|A^{\otimes N}-R^{\otimes N}\|_1\le\sqrt{1-e^{-t}} .
$$
For every $t>0$ a balanced two-flag family attains the right-hand side as $a\to0$ and $u\to1$, with $\|A-R\|_1^2/\Delta\to0$. It also admits a faithful two-dimensional quantum-environment realization with equal environmental marginals and scalar environmental commutant.

*Proof of the upper bound.* For a pure source use the amplitudes $S$ and $S+C$ of Theorem 1000.3. They have unit Hilbert–Schmidt norm. The column comparison and the row energy give
$$
\|C\|_2^2\le\frac{(1+K_{\sqrt{q/h}}\sqrt{q(1-p)/(hp)})^2}{1-\gamma}\Delta = b(q,p)\Delta,
\qquad b(q,p)\longrightarrow1 .
$$
They also give $\|C\|_2^2\le4p(1+K_{\sqrt{q/h}}\sqrt{q(1-p)/(hp)})^2$. The real overlap of the vectorized amplitudes is $1-\|C\|_2^2/2$, so root fidelity $F(A,R)=\|\sqrt A\sqrt R\|_1$ satisfies $2(1-F(A,R))\le b(q,p)\Delta$. The second estimate implies $F(A,R)\to1$ uniformly in the environment. For a mixed qubit, take a convex decomposition into pure qubits with the same low population $p$. Such decompositions follow by expressing the off-diagonal entry divided by $\sqrt{p(1-p)}$ as a convex combination of unit phases. $A,R$ are both linear in the source. At a faithful reference $\Delta$ is linear in the source because the source entropy cancels between the two relative entropies. Joint concavity of root fidelity gives both estimates for mixed sources. For a singular finite-loss reference use $(1-\epsilon)B+\epsilon Q\otimes\tau$ as in Theorem 1000.3. In the limit it keeps $q,p$ and $b(q,p)$ and yields the same bounds by continuity. Thus $F(A,R)^{2N}\ge\exp[-(1+o(1))N\Delta]$ by $-\log F=(1+o(1))(1-F)$, uniformly even when $\Delta\to0$ arbitrarily fast. Tensor product fidelity and the trace-distance bound by fidelity give the claimed estimate. The environmental marginal of $R$ is arbitrary in this upper bound.

*Attaining family.* Let $\epsilon\downarrow0$, $u=1-\epsilon^4$, rare weight $w=\epsilon^4$, and rare point $z_r=1-\epsilon^2$. Use the common point $z_c=u+w(u-z_r)/(1-w)$, so the true mean is $u$ and both points are in the open disk for small $\epsilon$. First use the $a=0$ expressions of §999. Write $s_j=\sqrt{1-z_j^2}$ for each point and $s_u=\sqrt{1-u^2}$. Then $s_r\sim\sqrt2\epsilon$, $s_u\sim\sqrt2\epsilon^2$, and $z_c-u=O(\epsilon^6)$, $s_c-s_u=O(\epsilon^4)$. The exact real squared angle is $J_0(z,u)=(u s(z)-z s_u)^2$. At the rare point, $J_0(z_r,u)\sim 2\epsilon^2$ and $G_0(z_r,u)\sim 2\epsilon^2$ because $s_u^2\log(s_u^2/s_r^2)=O(\epsilon^4|\log\epsilon|)$. At the common point, $J_0(z_c,u)=O(\epsilon^8)$. The identity (999.2) gives $G_0(z_c,u)=O(\epsilon^8)$ because $s_c/s_u=1+O(\epsilon^2)$ and $r-1-\log r=O((r-1)^2)$ there. For each $\epsilon$ choose $a>0$ sufficiently small that each of these four entries at positive $a$ differs from its value at zero by at most $\epsilon^{10}$, using the fixed-interior pointwise limits of §999. Choose also $a\le\epsilon$.

For the actual positive-$a$ experiment we now have $\Delta\sim\mathbb E J_a\sim2\epsilon^6$ and $\max J_a=O(\epsilon^2)$ on its two outcomes. Its half trace error at one copy is $\mathbb E\sqrt{J_a}=O(\epsilon^4)$. Take integers $N$ with $N\Delta\to t$. For $Y=-\log(1-J_a)$ we have $\mathbb E Y\sim\Delta$ and $\mathbb E Y^2=O(\epsilon^2\Delta)$. Therefore the sum of $N$ independent copies of $Y$ tends to $t$ in probability by its mean and variance. The exact conditional Helstrom formula of Theorem 995.1 gives $D_N=\mathbb E\sqrt{1-\exp(-\sum Y)}\to\sqrt{1-e^{-t}}$ by boundedness and continuity. The estimates in Theorem 1000.1 give $p\to0$ and $q/p\to0$ throughout this family. Its single-copy squared trace quotient tends to zero by the preceding orders.

For the quantum realization use the square-root construction of Theorem 1000.3 with the present unequal flag weights. Write $w_r=w$, $w_c=1-w$ and $\tau=\operatorname{diag}(w_r,w_c)$. The off-diagonal retained block $K$ in the positive square root of the reference is diagonal in the flag basis. Its two entries are
$$
K_{jj}=\frac{\sqrt{w_j a(1-a)}\,z_j}{\sqrt{1+2\sqrt{a(1-a)}\,s_j}},\qquad j\in\{r,c\}.
$$
After dividing by $\sqrt{a(1-a)}$, the rare entry tends to zero and the common entry tends to one. In particular they are distinct for small $\epsilon$. Let $\tau_\delta=\tau+\delta X_E$ for the flag interchange $X_E$. Keep $K$ and set the diagonal blocks of $Y_\delta$ to $(a\tau_\delta-K^2)^{1/2}$ and $((1-a)\tau_\delta-K^2)^{1/2}$. These blocks and $Y_\delta$ are positive definite for sufficiently small $\delta>0$ by continuity from the faithful unperturbed reference. For $B_\delta=Y_\delta^2$ the two diagonal retained blocks are $a\tau_\delta$ and $(1-a)\tau_\delta$. Thus its environmental marginal is $\tau_\delta$, and its retained marginal $Q_\delta$ has first diagonal entry $a$. With $\psi_\delta=\sqrt{Q_\delta}e_0/\sqrt a$ the ordinary return is $Y_\delta(|e_0\rangle\langle e_0|\otimes I)Y_\delta/a$. Its environmental marginal is $((a\tau_\delta-K^2)+K^2)/a=\tau_\delta$. An environmental operator commuting with $B_\delta$ commutes with $K$ and $\tau_\delta$, hence is scalar. At each member with fixed $N$ use continuity, including the moving retained projection from Theorem 1000.3, to keep the one-copy quotient within $\epsilon$, $\Delta$ within $\epsilon\Delta$ of its original value, the collective trace distance within $\epsilon$, and the two population parameters $p,q/p$ within $\epsilon$. This retains all limits. $\square$

**Corollary 1001.2 (The sharp small-loss profile on the full balanced disk).** In the balanced flag class of §999, let $a\to0$, $\Delta\to0$, and $N\Delta\to t\in[0,\infty)$. The retained mean may vary anywhere in the open complex disk. Then
$$
\limsup \frac12\|A^{\otimes N}-R^{\otimes N}\|_1\le \sqrt{1-e^{-t}}.
$$
For every $t>0$ the family in Theorem 1001.1 attains this profile.

*Proof.* On a subsequence with $|u|\to1$, Theorem 1000.1 gives $p\to0$ and $q/p\to0$ by its preliminary marginal identities, so Theorem 1001.1 applies. On a subsequence contained in a fixed compact subdisk, Theorem 999.1 gives $1-m_1=\sum_iw_iJ_a(z_i,u)\le(1+o(1))\Delta$. Since $\Delta\to0$, this yields $m_1^N\ge\exp[-(1+o(1))N\Delta]$. Theorem 995.1 gives $D_N\le\sqrt{1-m_1^N}$. Any subsequence approaching a limsup has a further subsequence on which $|u|$ converges. The two arguments exhaust the possible limits. $\square$

## 追加锚（本行以下为增补区）

## 1002. Sharp normal recovery after removing the returned environmental marginal

**Theorem 1002.1 (Sharp decoupling in the joint high-population limit).** Use the actual marginals, product source and ordinary Petz return of (986.1)–(986.2) on $\mathbb M_2\overline\otimes M$. The normal environment $M$ is arbitrary, including type III, and the retained density $P$ may be mixed. Write $p=\operatorname{Tr}_2(P\Pi_L)$ and $R_M=\operatorname{Tr}_2 R$. Along every sequence with $q\to0$, $p\to0$ and $0<\Delta<\infty$,
$$
\limsup\frac{\|R-P\otimes R_M\|_1^2}{\Delta}\le2 .
\tag{1002.1}
$$
More precisely, for all sufficiently small $q>0$, the norm on the left before squaring is at most $[\sqrt2+C(\sqrt p+\sqrt{\log L_0/L_0})]\sqrt\Delta$, where $L_0=\log(1/q)$ and $C$ is absolute. The two populations may approach zero at arbitrary relative rates. The constant is attained in the limit with $R_M=h_\tau$, both by a faithful finite reference and on any environment of the form $\mathbb M_2\overline\otimes M_0$ with $M_0$ a type III factor carrying a faithful normal state.

*Proof.* First take the faithful reference and pure retained source of (986.10). Use its amplitudes $U,V=U+C$ and split $C=C_L+C_H$ by the retained input columns. Put $L_0=\log(1/q)$. Equations (986.12) and (986.19) give
$$
\|C\|_2=O(\sqrt\Delta),\qquad
\|C_L\|_2\le2\sqrt p,\qquad
\|C_H\|_2\le\sqrt{3q/h} .
\tag{1002.2}
$$
The middle inequality compares the two terms of $C_L$, each of norm $\sqrt p$ by the first retained moment in (986.6). In particular $\|C\|_2^2=O((\sqrt p+\sqrt q)\sqrt\Delta)$, including losses much smaller than either population.

Let $T$ be the relative modular operator on the right column of Lemma 986.2 and $\Pi=\mathbf1_{(0,\sqrt q]}(T)$. Fix $b>0$ and $0<\eta<1/2$. With $A_b$ from §1000 set
$$
\mathcal F_b=\|A_b(\sqrt{T/q})^{1/2}\Pi C_L\|_2^2 .
$$
The bounded multiplier takes its value at the spectral origin by continuity. Apply (986.11) on the spectral set $\Pi$, dropping its complement by positivity. In each Gram row the part without the integral supplies $(1-\gamma)(|u|^2+|v|^2)$, where $0<\gamma=x/\sinh x<1$ for $x=\tfrac12\log(h/q)>0$. In the integral restrict to $0\le w\le b$, write $h_r(w)=(1+w\sqrt{\lambda/q})^{-1}$ and bound $h_t$ by one. The scalar inequality $|\alpha+\beta|^2\ge(1-\eta)|\alpha|^2-\eta^{-1}|\beta|^2$ then gives
$$
\Delta\ge (1-\eta-\gamma)\mathcal F_b
          -2\eta^{-1}\log(1+b)\|\Pi C_H\|_2^2 .
$$
The estimate (986.13) yields $\|\Pi C_H\|_2^2\le C_0\Delta/L_0$. Thus, with constants uniform in $P,B,M$,
$$
(1-\eta-\gamma)\mathcal F_b\le(1+O_{b,\eta}(L_0^{-1}))\Delta .
\tag{1002.3}
$$
This uses the spectral location of the high-column energy and therefore permits $p=0$ and arbitrary $p/q$.

For a contraction $W_0\in M$ put $W=(W_0Z,0)^{\mathsf T}$ for $Z=h_\tau^{1/2}$. Its norm and quadratic moment obey (986.14). In particular $\|W\|_2^2\le1$ and $q^{-1}\|T^{1/2}W\|_2^2\le1$. The scalar inequality of §1000 gives the spectral bound
$$
\begin{aligned}
\|A_b(\sqrt{T/q})^{-1/2}\Pi W\|_2^2&\le\tfrac12+\epsilon_b,\\
\|(1-\Pi)W\|_2^2&\le\sqrt q,
\end{aligned}
$$
where $\epsilon_b\downarrow0$. The first line integrates $1/A_b(s)\le(s^2+5)/12+\epsilon_b$ against the spectral measure of the single test column. Decompose the single pairing $\langle W,C\rangle$ into the two terms $\langle\Pi W,\Pi C_L\rangle$, $\langle\Pi W,\Pi C_H\rangle$ and the complementary term $\langle (1-\Pi)W,(1-\Pi)C\rangle$. Weighted Cauchy–Schwarz bounds the first by $\sqrt{(1/2+\epsilon_b)\mathcal F_b}$. The screened estimate bounds the second by $O(L_0^{-1/2}\sqrt\Delta)$. The complementary term is at most $q^{1/4}\|C\|_2$. The pairing is $\operatorname{tr}(W_0^*C^{(L)}Z)$, with superscript $(L)$ denoting the low output coordinate. Taking the supremum over contractions gives
$$
\|C^{(L)}Z\|_1\le \sqrt{(1/2+\epsilon_b)\mathcal F_b}+O((L_0^{-1/2}+q^{1/4})\sqrt\Delta) .
\tag{1002.4}
$$

Write $X=R-A$ and $D_M=R_M-h_\tau$. In retained coordinates $X_{HH}=D_M-X_{LL}$. Subtracting $\Pi_H\otimes D_M$ leaves diagonal blocks $X_{LL},-X_{LL}$ and off-diagonal blocks $X_{LH},X_{HL}$. The predual norm of the off-diagonal self-adjoint matrix is $2\|X_{LH}\|_1$ by polar decomposition in the measurable algebra. The identity $X=CU^*+UC^*+CC^*$ gives $\|X_{LL}\|_1\le 2\sqrt p\|C\|_2+\|C\|_2^2$ and
$$
\|X_{LH}\|_1\le\|C^{(L)}Z\|_1+\sqrt p\|C\|_2+\|C\|_2^2 .
$$
These are Haagerup Hölder estimates for the actual output blocks. Contractivity gives $\|D_M\|_1\le\|X\|_1\le2\|C\|_2$. Since $\|P-\Pi_H\|_1=2\sqrt p$ for the pure source, replacing $\Pi_H\otimes D_M$ by $P\otimes D_M$ costs $O(\sqrt{p\Delta})$. For the stated finite rate, the scalar error in (1002.4) can be chosen as $\epsilon_b=400/b^2$ for $b\ge5$. When $s\le1/20$, the integral over $[0,5]$ has $I_b(s)\ge(16/25)\log6>7/10$, so $1/A_b(s)\le5/12$. When $s>1/20$, the tail $2\int_b^\infty[(1+w)(1+sw)^2]^{-1}\,dw$ is at most $1/(s^2 b^2)\le400/b^2$. As $A_b$ and $A_\infty$ are at least one, this also bounds the difference of their reciprocals. Choose $b=\sqrt{L_0}$ and $\eta=\sqrt{\log L_0/L_0}$. The error in (1002.3) is bounded by $2C_0\eta^{-1}\log(1+b)/L_0=O(\eta)$. Also $\gamma=O(L_0\sqrt q)$, $\epsilon_b=O(1/L_0)$ and $q^{1/4}=o(\eta)$. Substitution into (1002.2)–(1002.4) gives the stated finite bound.

For the mixed source, first bound $\|X-\Pi_H\otimes D_M\|_1$ with the same estimates before the replacement. The expression inside the norm is affine on the state space of $P$. Decompose a mixed qubit at fixed $p$ into pure qubits at that same population using a convex combination of phases for its off-diagonal entry. For a faithful reference at finite loss the true loss is affine on this decomposition. To see this in the normal setting, use (986.22) on the orthogonal spectral decomposition of the full-rank $P$. Each eigenvector of $P$ has finite loss. Hence the two corresponding right-column vectors of Lemma 986.2 are in the quadratic-form domains of both $\log^+T$ and $\log^-T$. Their span is the two-dimensional space of columns with entries of the form $aZ,bZ$ for complex scalars $a,b$. On that span $\langle z,\log T z\rangle$ is a finite quadratic form. Lemmas 986.2–986.3 and (986.22) identify the loss with the trace of $P$ against the same form subtracted from $\log Q$, so it averages over the same-population pure decomposition as well. Triangle inequality and scalar Jensen now give the same bound on the centered norm. The bounds $\|P-\Pi_H\|_1\le2\sqrt p$ and $\|D_M\|_1=O(\sqrt\Delta)$ follow from the same pure decomposition. This justifies the replacement by $P\otimes D_M$ for mixed sources, even though $P\otimes R_M$ is nonlinear in $P$.

The support corner and faithful reference regularization in (986.23) extend all bounds to arbitrary finite-loss $B$ and normal $\tau$. At fixed data the regularization preserves $P,Q,\tau$, gives convergence in predual norm of $R$ and $R_M$, and gives convergence of $\Delta$. Every bound used above is uniform in the regularizing parameter. Thus the proof remains valid in arbitrary normal environments without a spectral floor.

For attainment take the faithful family of Theorem 1000.3. It has $R_M=h_\tau$, and its squared trace quotient tends to two. Tensor it with a common faithful normal state $\omega$ of any $M_0$ as in the statement to obtain a type III environment. The product reference has the stated true marginals and its return is $R\otimes h_\omega$. The relative modular operator tensorizes on product states, and the common state vector is fixed by its own modular operator, so the true loss is unchanged. The full predual norm of a functional tensored with a common positive state is its original norm by duality, with the reverse bound obtained by testing on the original algebra tensored with the identity. The quotient is therefore preserved. $\square$

**Corollary 1002.2 (Sharp equal-prior testing gain over the returned environment).** In the regime of Theorem 1002.1, let $b_M$ be the optimal equal-prior error for the binary normal-state pair $(h_\tau,R_M)$ on the environment. Let $b_N$ be the optimal equal-prior error for $(A,R)$ on the joint algebra. Then
$$
\limsup \frac{b_M-b_N}{\sqrt\Delta}\le\frac1{2\sqrt2} .
\tag{1002.5}
$$
This coefficient is attained by the same physical pairs as in Theorem 1002.1, including on type III environments.

*Proof.* The Jordan decomposition of a self-adjoint normal functional gives the Helstrom formula $b=\tfrac12-\tfrac14\|\rho-\sigma\|_1$. The projection supporting the positive part implements the optimal effect. The environment restriction is exact on both states, so $b_M\ge b_N$. Tensoring a signed environmental functional with $P$ preserves its predual norm. The triangle inequality gives
$$
4(b_M-b_N)=\|A-R\|_1-\|h_\tau-R_M\|_1\le\|R-P\otimes R_M\|_1 .
$$
Apply (1002.1). The attaining examples have $h_\tau=R_M$, so their risk gap is one quarter of the entire joint trace error. They retain the same two physical hypotheses, including after adjoining the common type III state. $\square$

## 追加锚（本行以下为增补区）

## 1003. Correlation budgets and the interaction part of the reference logarithm

Let $H=\mathbb C^2$, let $E$ be finite dimensional and let $B>0$ be a joint reference density with retained marginal $Q$. For any joint density $\rho$, write $P=\operatorname{Tr}_E\rho$, $\tau=\operatorname{Tr}_H\rho$, and $\pi=P\otimes\tau$. The product support $\mathcal S=\operatorname{supp}P\otimes\operatorname{supp}\tau$ contains the support of every coupling of $P,\tau$. All auxiliary variational problems below take place on $\mathcal S$, where $\pi>0$. Write $L$ for the compression of the full $\log B$ to $\mathcal S$. The real linear space $\mathcal L$ consists of the local observables $A\otimes I+I\otimes C$ on this support. Put
$$
I=D(\rho\Vert\pi),\qquad m=\operatorname{Tr}[(\rho-\pi)L],\qquad
K=\inf_{U\in\mathcal L}\|L-U\|_\infty .
$$
Use the true loss $\Delta=D(\rho\Vert B)-D(P\Vert Q)$ and the true ordinary return $R=\sqrt B (Q^{-1/2}P Q^{-1/2}\otimes I)\sqrt B$. The product source $\pi$ has loss $\Delta_0$ and the same ordinary return. Equality of the two marginals gives
$$
\Delta=\Delta_0+I-m .\tag{1003.1}
$$
Indeed, the expectation of $\log\pi=\log P\otimes I+I\otimes\log\tau$ on the product support is equal for $\rho$ and $\pi$. The identity uses the compression of the original reference logarithm to $\mathcal S$.

**Theorem 1003.1 (Exact fixed-marginal response and its sharp BKM coefficient).** Let $\mathcal C$ be the set of densities on $\mathcal S$ with marginals $P,\tau$. For $t\ge0$ define
$$
M(t)=\max_{\zeta\in\mathcal C,\ D(\zeta\Vert\pi)\le t}\operatorname{Tr}[(\zeta-\pi)L] .
$$
Then for $t>0$,
$$
\begin{aligned}
M(t)&=\inf_{s>0}\frac{t+F(s)}s,\\
F(s)&=\inf_{U\in\mathcal L}\bigl[\log\operatorname{Tr}\exp(\log\pi+sL+U)-\operatorname{Tr}\pi(sL+U)\bigr] .
\end{aligned}\tag{1003.2}
$$
For fixed $s>0$ the second infimum is attained, and its Gibbs density is the unique coupling maximizing $s\operatorname{Tr}[(\zeta-\pi)L]-D(\zeta\Vert\pi)$. Let $\Omega_\pi(A)=\int_0^1\pi^{r}A\pi^{1-r}\,dr$ be the BKM covariance operator and define
$$
V=\min_{U\in\mathcal L}\operatorname{Tr}[(L-U)\Omega_\pi(L-U)] .
$$
Writing $L_H=(\mathrm{id}\otimes\tau)(L)$, $L_E=(P\otimes\mathrm{id})(L)$ and $\ell=\operatorname{Tr}(\pi L)$, the minimizing residual is $L_\perp=L-L_H\otimes I-I\otimes L_E+\ell I$. In particular $V\le K^2$. At fixed data, $M(t)=\sqrt{2Vt}+O_{P,\tau,L}(t)$ as $t\downarrow0$. The opposite signed response has the same sharp coefficient. Moreover, for any coupling $\rho\le b\pi$ with $b\ge1$,
$$
|m|\le\sqrt{VI/\kappa(b)}\le\sqrt{2bVI},\qquad
\kappa(b)=\int_0^1\frac{1-r}{1+(b-1)r}\,dr .\tag{1003.3}
$$
This finite estimate is uniform in spectra and dimensions. When $V=0$, the response is identically zero.

*Proof.* For fixed $s$ use the Gibbs variational formula for every choice of local $U$. Since its expectation is fixed on $\mathcal C$, the displayed expression for $F(s)$ bounds the supremum of $sm-I$ over couplings from above. The supremum is attained by compactness and is strictly concave as a function of the coupling, hence its maximizer is unique. It is faithful on $\mathcal S$. If a candidate maximizer has a kernel, mixing it with $\pi$ at weight $\epsilon$ raises its von Neumann entropy by a strictly positive quantity of order $\epsilon|\log\epsilon|$ on that kernel. To see the order, the eigenvalues issuing from zero are bounded below by $\epsilon\lambda_{\min}(\pi)$ and above by $O(\epsilon)$ by the operator lower bound and Weyl's inequality. The positive eigenvalues contribute $O(\epsilon)$, and the linear terms change by $O(\epsilon)$. The mixture preserves both marginals and raises the objective. At the faithful maximizer all variations $X=X^*$ with both partial traces zero are available. Their trace-annihilator is exactly $\mathcal L$, by adjointness of the two partial traces. The entropy stationarity condition therefore puts $\log\zeta-\log\pi-sL$ in $\mathcal L$. The maximizer is $\exp(\log\pi+sL+U)/\operatorname{Tr}\exp(\log\pi+sL+U)$ for a local $U$ and saturates the variational formula. Adding a scalar to $U$ preserves this normalized density. This proves the second line and attainment.

The map $M$ is bounded, nondecreasing and concave by compactness of the coupling set, convexity of relative entropy and linearity of the response. For $t>0$ it has a supporting slope $\lambda\ge0$. If $\lambda>0$, its supporting inequality gives $\sup_{\zeta\in\mathcal C}[m(\zeta)-\lambda D(\zeta\Vert\pi)]\le M(t)-\lambda t$. A coupling attaining $M(t)$ and its entropy feasibility give the reverse bound. Set $s=1/\lambda$. If $\lambda=0$, then $M(t)$ is the unconstrained maximum of $m$ and $F(s)/s$ tends to it as $s\to\infty$, since entropy is bounded on $\mathcal C$ at fixed $\pi$. For every $s>0$ the variational upper bound also gives $M(t)\le(t+F(s))/s$. This proves the first line of (1003.2).

For the metric estimate write $X=\rho-\pi$ and let $L_\perp=L-U_*$ at a minimum in the definition of $V$. The BKM inner product is positive definite on the finite matrix space on $\mathcal S$, so the orthogonal projection exists. The two local pairings are $\operatorname{Tr}[(A\otimes I)\Omega_\pi(L)]=\operatorname{Tr}[A\Omega_P(L_H)]$ and $\operatorname{Tr}[(I\otimes C)\Omega_\pi(L)]=\operatorname{Tr}[C\Omega_\tau(L_E)]$. The complementary marginal's two powers combine under its partial trace by cyclicity. The displayed residual has both state-weighted conditional expectations zero, and is therefore the orthogonal residual. In a spectral basis of $\pi$, the logarithmic means defining $\Omega_\pi$ are bounded by the arithmetic means. Hence $\operatorname{Tr}(Y\Omega_\pi(Y))\le\operatorname{Tr}(\pi Y^2)\le\|Y\|_\infty^2$ for Hermitian $Y$. Minimize over $Y=L-U$ to obtain $V\le K^2$. Its stationarity says $\operatorname{Tr}[U\Omega_\pi(L_\perp)]=0$ for all $U\in\mathcal L$. Thus $X_*=\Omega_\pi(L_\perp)$ has both marginals zero. Let $g_\pi(X,X)=\operatorname{Tr}[X\Omega_\pi^{-1}(X)]$. Cauchy–Schwarz gives $|m|^2\le Vg_\pi(X,X)$. The inverse covariance is the Fréchet derivative of the logarithm, as follows by evaluating both multipliers in a spectral basis of $\pi$. Its quadratic form is $\int_0^\infty\operatorname{Tr}[X(\pi+u)^{-1}X(\pi+u)^{-1}]\,du$. For the path $\pi+rX$ and $0\le r<1$, the hypothesis $\rho\le b\pi$ gives $\pi+rX\le[1+(b-1)r]\pi$. Resolvent order bounds the path quadratic form below by the one for this scalar multiple of $\pi$. Indeed $A\mapsto\operatorname{Tr}(XAXA)$ is increasing on positive $A$ for Hermitian $X$. For $A=B+C$ with $B,C\ge0$, its cross traces are $\|C^{1/2}XB^{1/2}\|_2^2$ and its quadratic $C$ term is nonnegative. Rescaling the resolvent variable gives $g_{d\pi}=d^{-1}g_\pi$ for $d>0$. Integrate the entropy Hessian with weight $1-r$ to obtain $I\ge \kappa(b)g_\pi(X,X)$, and use $\kappa(b)\ge1/(2b)$. The endpoint follows by continuity if it is singular. This proves (1003.3).

At fixed $\pi$, every coupling with entropy at most $t$ has $\|X\|_1\le\sqrt{2t}$ by Pinsker, and hence $\rho\le(1+O(\sqrt t))\pi$. This gives the sharp upper coefficient. If $V>0$, the faithful states $\pi+\epsilon X_*$ are actual couplings for sufficiently small positive or negative $\epsilon$, with $m=\epsilon V$ and $I=\epsilon^2 V/2+O(|\epsilon|^3)$. Along either ray $I$ is strictly increasing in $|\epsilon|$ close to zero by the positive entropy Hessian. Choosing the exact budget gives the matching lower coefficients. When $V=0$, $L$ is local on $\mathcal S$, so both signed responses vanish. $\square$

**Corollary 1003.2 (Correlation necessary for a strict ordinary-Petz score).** In (1003.1), write $e=\|\rho-R\|_1$ and $v=\|\rho-\pi\|_1$. Then
$$
e\le v+\sqrt{6(\Delta-I+m)}\le \sqrt{2I}+\sqrt{6(\Delta-I+M(I))} .\tag{1003.4}
$$
For $c>6$ and $\Delta>0$, a strict score $e^2>c\Delta$ requires
$$
I>\frac{(c-6)^2\Delta^2}{2(6K+2\sqrt{c\Delta})^2} .\tag{1003.5}
$$
Under $\rho\le b\pi$ it also requires
$$
I>\frac{(c-6)^2\Delta^2}{2(6\sqrt{V/(2\kappa(b))}+2\sqrt{c\Delta})^2} .\tag{1003.6}
$$
The statements apply with unmatched environmental marginals and preserve the original physical output qubit and true loss.

*Proof.* Apply XV Theorem 980.1 to $(\pi,B)$, which uses its actual $P,Q$ and permits arbitrary environmental state $\tau$. This gives $\|\pi-R\|_1\le\sqrt{6\Delta_0}$. Triangle inequality and (1003.1) give (1003.4). The local subtraction gives $m\le Kv\le K\sqrt{2I}$ by Pinsker. In the order-relative case (1003.3) instead gives $m\le\sqrt{V/(2\kappa(b))}\sqrt{2I}$. In either case write $k$ for the corresponding upper coefficient. If $\sqrt{2I}<\sqrt{c\Delta}$, square the resulting strict inequality $\sqrt{c\Delta}-\sqrt{2I}<\sqrt{6(\Delta-I+k\sqrt{2I})}$ to obtain
$$
(c-6)\Delta<(6k+2\sqrt{c\Delta})\sqrt{2I}-8I.
$$
Discarding the final nonpositive term gives the stated thresholds. If $\sqrt{2I}\ge\sqrt{c\Delta}$ the same strict lower bound on $\sqrt{2I}$ already follows from $(c-6)\Delta<2c\Delta\le(6k+2\sqrt{c\Delta})\sqrt{2I}$. This proves both implications. Tensoring with a common faithful environmental spectator preserves (1003.1), $K$ and the observables' optimal response. In fact the compressions of the local Hamiltonian certificate in the two directions use addition of the spectator logarithm and conditional expectation in its state, respectively. The marginal on the original pair has entropy no larger than the full correlation budget by data processing, and a product spectator lift attains the same response. $\square$

**Proposition 1003.3 (An actual two-qubit response attaining the metric coefficient).** Take $Z=\operatorname{diag}(1,-1)$, $P=\tau=I_2/2$, and $B=e^{J Z\otimes Z}/(4\cosh J)$ with real $J\ne0$. For $0\le r\le1$ write $\iota(r)=\frac12[(1+r)\log(1+r)+(1-r)\log(1-r)]$. For $0\le t\le\log2$, the response is $M(t)=|J|\iota^{-1}(t)$, attained by $\rho_r=(I+r\operatorname{sgn}(J) Z\otimes Z)/4$. In particular $K=|J|$, $V=J^2$, and the actual return and loss along this response are
$$
R=B,\qquad \Delta=\log\cosh J+\iota(r)-|J|r .\tag{1003.7}
$$

*Proof.* Dephasing in the joint product basis preserves the uniform marginals and the response, and decreases the entropy relative to $\pi$. Every diagonal coupling of the two uniform binary marginals has the form $(I+x Z\otimes Z)/4$ for $-1\le x\le1$. Its response is $Jx$ and its correlation is $\iota(|x|)$. This gives the exact maximum including the endpoints and recovers $\sqrt{2V}$ as $t\downarrow0$. Subtract the scalar part of $\log B$ to see $K\le|J|$, and pair with $(Z\otimes Z)/4$, a unit trace-norm functional annihilating the local subspace, to get equality. At $\pi=I_4/4$ the BKM projection is the Hilbert–Schmidt projection and $Z\otimes Z$ is perpendicular to the local space, giving $V=J^2$. The retained states coincide, so the return is $B$. Equation (1003.1) gives (1003.7). $\square$

The fixed-temperature minimization underlying the second line of (1003.2) is the two-marginal specialization of Feliciangeli, Gerolin and Portinale, *A Non-Commutative Entropic Optimal Transport Approach to Quantum Composite Systems at Positive Temperature*, Theorem 2.1. Here the temperature is one and the Hamiltonian is $-sL$. The term involving $\log\pi$ is fixed on the coupling set. Optimizing the scalar local potential converts their exponential-trace dual to the logarithmic partition function above. The same-coupling entropy-budget conversion, projected response estimate and use in the actual Petz score are proved in this section. [Primary source, arXiv:2106.11217v3](https://arxiv.org/abs/2106.11217v3)

The order-relative entropy comparison in the proof is the BKM estimate of Gao and Rouzé, *Complete Entropic Inequalities for Quantum Markov Chains*, Lemma 2.2. Its coefficient is $\kappa(b)=(b\log b-b+1)/(b-1)^2$ for $b>1$, with limit $1/2$ at one. Applying it to the projected interaction gives (1003.3). [Primary source, arXiv:2102.04146v3](https://arxiv.org/abs/2102.04146v3)

## 追加锚（本行以下为增补区）

## 1004. Exact fidelity profile on compact annuli and the two-real-flag criterion

Use the balanced pure retained qubit chart of §999, with normalized conditional coordinate $z$, actual mean $u=\mathbb E z$, and $X_a(z,u)=|\langle\phi_a(u),\phi_a(z)\rangle|^2=1-J_a(z,u)$. Put $m_1=\mathbb E X_a(z,u)$. Theorem 995.1 identifies $m_1\ge e^{-\Delta}$ as the condition for the exact Helstrom profile at all copy numbers. At $a=0$, $m_{1,0}$ and $\Delta_0$ will mean the expressions obtained from the explicit limiting functions in §999.

**Theorem 1004.1 (Exact endpoint and eventual profile on every compact annulus).** For every probability law on the closed disk with actual complex mean $|u|<1$, the limiting values satisfy $m_{1,0}\ge e^{-\Delta_0}$. At positive finite loss equality holds exactly when $u=0$ and the conditional radii are constant. Fix $0<r_0\le r_1<1$. There exists $a_*(r_0,r_1)>0$ so that for $0<a<a_*$ and $r_0\le|u|\le r_1$, the positive-$a$ quantities satisfy $m_1\ge e^{-\Delta}$ at every finite loss. In particular any asymptotic violation as $a\to0$ has a subsequence with $|u|\to0$ or $|u|\to1$.

*Proof.* Write $d=1-|u|^2$, $s(z)=\sqrt{1-|z|^2}$ and $S=\sqrt d$. The exact mean cancels the affine term in $G_0$ and gives
$$
\Delta_0=-2d\,\mathbb E\log\frac{s(z)}S,\qquad
\mathbb E\langle\phi_0(u),\phi_0(z)\rangle=1-d+S\mathbb E s(z).
$$
Jensen's inequality for the logarithm gives $\mathbb E s(z)/S\ge e^{-\Delta_0/(2d)}$. Weighted arithmetic–geometric mean gives $1-d+d e^{-\Delta_0/(2d)}\ge e^{-\Delta_0/2}$, and Cauchy–Schwarz bounds the square of the real mean overlap by $m_{1,0}$. If $0<|u|<1$ and $0<\Delta_0<\infty$, the arithmetic–geometric mean step is strict. If $u=0$ the bound is precisely the arithmetic–geometric mean inequality for $s(z)^2$, so equality holds exactly at constant conditional radii. Infinite loss gives the extended inequality by the zero lower bound.

There are $c>0$ and $a_0>0$ such that throughout the annulus
$$
J_a(z,u)\le(1-c)G_a(z,u)\quad(0<a<a_0,\ |z|<1).
\tag{1004.1}
$$
To verify this, rotate so $u=r>0$ and put $z=u+x+iy$. The exact chord identity (999.2) gives
$$
G_0-J_0=\frac{r^2}{1-r^2}x^2+r^2y^2+O(|z-u|^3),\qquad
G_0=\frac{1+r^2}{1-r^2}x^2+y^2+O(|z-u|^3),
$$
uniformly on the annulus. For the first formula use the imaginary overlap $r y$ and $s(z)/s(u)-1=-r x/(1-r^2)+O(|z-u|^2)$. Hence the ratio has a strict gap uniformly near the diagonal. Off the diagonal the sum of the two nonnegative terms in (999.2) and the squared-overlap correction vanishes only at $z=u$. On every smaller compact disk this gives a uniform positive relative gap away from the diagonal. The difference estimates of §999.1 transfer both gaps to finite $a$, using the second-derivative estimate with vanishing affine jets on the diagonal. At $|z|$ sufficiently close to one, the logarithmic estimate of §999.1 gives $G_a\ge2$ uniformly for all small $a$, while $J_a\le1$. This proves (1004.1). The exact mean now gives $1-m_1\le(1-c)\Delta$, and $1-e^{-\Delta}\ge\Delta-\Delta^2/2$ proves the claim for $\Delta\le2c$.

For large loss the mean overlap converges uniformly in the flag law to $1-d+S\mathbb E s(z)\ge r_0^2$. Indeed the explicit unit-vector formula is uniformly convergent on the closed disk for $a\downarrow0$. Consequently $m_1\ge r_0^4/4$ for small enough $a$. This proves the exact bound for all $\Delta\ge\log(4/r_0^4)$.

If the intervening compact loss interval had violations at $a_n\to0$, take a subsequence with $u_n\to u$ in the annulus, $\Delta_n\to D>0$, and the conditional laws converging weakly on the closed disk. The limiting mean is $u$ and uniform convergence gives $m_{1,n}\to m_{1,0}$. After adding $(1-|u_n|^2)\log a_n$ to $f_{a_n}$, the spectral formula of §999.1 leaves the singular term $W_{a_n}(z,u_n)\ell(z)$ for $\ell(z)=-\log(1-|z|^2)$. The remaining terms converge uniformly to zero by $W_{a_n}(z,u_n)-(1-|u_n|^2)=O(\sqrt{a_n})$ and $\log\lambda_+=O(a_n)$. At the base mean the singular term converges to $d\ell(u)$. The tangent term averages to zero. For every $R<\infty$, $\ell_R=\min(\ell,R)$ is continuous on the closed disk. Since $W_{a_n}$ is nonnegative and tends uniformly to $d>0$, weak convergence to the probability law $\mu$ gives $D\ge d\int\ell_R\,d\mu-d\ell(u)$. Monotone convergence gives $D\ge\Delta_0$ and excludes boundary mass at finite $D$. The endpoint Jensen argument applies directly to $\mu$. If $\Delta_0=0$, strict concavity of the squared radius, or (999.2) integrated, forces the limiting law to be concentrated at $u$, so $m_{1,0}=1>e^{-D}$. If $\Delta_0>0$, the strict endpoint bound gives $m_{1,0}>e^{-\Delta_0}\ge e^{-D}$. Both contradict the violations. $\square$

**Theorem 1004.2 (Two real flags suffice for an exact-profile violation).** Fix $0<a<1$ and $|u|<1$. If a physical finite balanced experiment has $m_1<e^{-\Delta}$, then there is a faithful balanced experiment with two real flags having the same retained mean after phase rotation and also with $m_1<e^{-\Delta}$. In particular strict violations anywhere on the complex disk are equivalent to strict violations of the two-real-flag scalar expression
$$
\mathcal H_a(x,u,y)=w f_a(x)+(1-w)f_a(y)-f_a(u)
 +\log\big[wX_a(x,u)+(1-w)X_a(y,u)\big],\qquad
w=\frac{y-u}{y-x},
\tag{1004.2}
$$
where $0\le u<1$ and $-1<x<u<y<1$. A zero argument of the logarithm is interpreted as $-\infty$.

*Proof.* The phase rotation makes $u$ and the components of $\phi_a(u)$ real. At any fixed conditional radius $r=|z|$, the conditional spectrum is fixed, so $\log M_a(z)$ is an affine function of $M_a(z)$ by two-point spectral interpolation. At a repeated eigenvalue the entire conditional matrix is scalar and the assertion of affinity on the radius class is automatic. Thus $f_a(z)$ is affine in $\operatorname{Re}z$ at fixed radius. The numerator of $X_a$ in the explicit chart is $|A+Bz|^2$ with real $A,B$ depending only on $r$, and its denominator also depends only on $r$. Hence $X_a$ is affine in $\operatorname{Re}z$ on that radius. Replace a flag $z$ of radius $r>0$ by $\pm r$ with conditional weights $(1\pm\operatorname{Re}z/r)/2$. A zero-radius flag is kept as it is. Summing these replacements preserves the real mean and the exact values of both the loss and $m_1$. The total weights have zero imaginary mean as required. The premise of a strict violation forces finite loss. The support calculation in §999 then gives $r<1$, so every new conditional is faithful.

On the resulting finite real support the set of probability weights with fixed mean is a polytope. Its vertices have at most two nonzero weights, since a support of size at least three admits a nonzero signed perturbation preserving mass and mean and with both signs feasible at small scale. The function $e^{-\Delta}-m_1$ is convex in the weights because $\Delta$ and $m_1$ are affine there. If it is positive it is positive at some vertex. A one-point vertex has zero loss and $m_1=1$, so the witness has exactly two flags. The exact mean fixes their weights as in (1004.2), and the sign of that expression is precisely the sign of $m_1-e^{-\Delta}$. $\square$

**Theorem 1004.3 (Exact all-copy profile near the central mean).** There exist $a_*>0$ and $\eta_*>0$ such that every faithful real two-flag experiment in §999 with
$$
0<a<a_*,\qquad |u|<\eta_*
$$
satisfies
$$
m_1\ge e^{-\Delta},
\qquad
D_N\le \sqrt{1-e^{-N\Delta}}
\quad\text{for every integer }N\ge1.
$$
The first inequality is strict for two distinct flags of positive weight. The constants impose no restriction on the conditional eigenvalues or on the positive loss.

*Proof.* Put
$$
k=\sqrt{\frac a{1-a}},\qquad s_z=\sqrt{1-z^2}.
$$
Then the vectors of §999 become
$$
\phi_k(z)=\frac{(s_z+k,z)^{\mathsf T}}
                   {\sqrt{1+k^2+2ks_z}}.
$$
Parameterize the flags and weights by
$$
x=v-r,\qquad y=v+r,\qquad
w=\frac{r+v-u}{2r},
$$
where $x<u<y$. Thus $v$ is the midpoint, $r>0$ is the half-span, and the retained mean is exactly $u$. Write
$$
H_k(u,v,r)=\Delta+\log m_1.
$$
The equality locus at $k=0$ is $u=v=0$. Reflection gives the exact symmetry
$$
H_k(-u,-v,r)=H_k(u,v,r).
\tag{1004.C1}
$$
In particular, both normal first derivatives vanish on this locus for every $k>0$.

For the estimates below, write $\psi=\phi_k(u)=(p,q)^{\mathsf T}$, $b=1-a$, and
$$
g_z=\sqrt{1-4ab s_z^2},\qquad \lambda_{+,z}=\frac{1+g_z}{2}.
$$
The lower spectral weight has the useful exact expression
$$
W_k(z,u)
=p^2-
 \frac{2abz^2(p^2-q^2)}{g_z(g_z+b-a)}
-\frac{2\sqrt{ab}\,pqz}{g_z}.
\tag{1004.C2}
$$
Consequently
$$
f_k(z,u)
=-W_k(z,u)\log(ab s_z^2)
 +(2W_k(z,u)-1)\log\lambda_{+,z}.
\tag{1004.C3}
$$
These formulas will also control conditional spectra approaching zero.

On the symmetric locus the following finite correction retains the radius dependence. Set
$$
s=\sqrt{1-r^2},\qquad B_k(r)=H_k(0,0,r).
$$
At $u=v=0$,
$$
m_1=\frac{(s+k)^2}{1+k^2+2ks}.
$$
Equation (1004.C2), with $p=1,q=0$, gives
$$
\left|\Delta+\log s^2\right|
\le Ck^2r^2\bigl(1+|\log k|+|\log s|\bigr).
\tag{1004.C4}
$$
Moreover, exactly,
$$
\log m_1-\log s^2
=
\log\!\left(
1+\frac{r^2(k/s)(2+k/s)}{1+k^2+2ks}
\right).
\tag{1004.C5}
$$
Fix a sufficiently small $\tau>0$. For $k/s\le\tau$, the expression in (1004.C5) is bounded below by $c r^2k/s$. The ratio of the error in (1004.C4) to $r^2k/s$ is at most
$$
Cks\bigl(1+|\log k|+|\log s|\bigr)=o(1)
$$
uniformly: $s\ge k/\tau$ bounds $|\log s|$ by $|\log k|$. Hence
$$
\boxed{\quad B_k(r)\ge c\,r^2\frac{k}{s}>0
\quad\text{when }k/s\le\tau,\ k\text{ is sufficiently small}.\quad}
\tag{1004.C6}
$$

We next establish positive normal Hessians, including both endpoint radii.

When all flags approach zero, remove the vanishing variance factor
$$
\mathcal V=(u-x)(y-u)=r^2-(u-v)^2.
$$
For a scalar function $h$, let $h[x,u,y]$ denote its second divided difference. The exact mean gives
$$
\Delta=\mathcal V D_k,\qquad
1-m_1=\mathcal V K_k,
$$
where
$$
D_k=f_k[x,u,y],\qquad K_k=-X_k[x,u,y],
\quad X_k(z,u)=|\langle\phi_k(u),\phi_k(z)\rangle|^2.
$$
Thus
$$
F_k:=\frac{H_k}{\mathcal V}
=D_k+\frac{\log(1-\mathcal V K_k)}{\mathcal V}.
\tag{1004.C7}
$$
This extends smoothly through $\mathcal V=0$ and $r=0$.

On a fixed small interval, (1004.C2)–(1004.C3) show that
$$
f_k(z,u)+p^2\log a
\longrightarrow -(1-u^2)\log(1-z^2)
$$
with all derivatives through order six. The factors $s_z,g_z,g_z+b-a$ are bounded away from zero on the small interval. The two terms in $W_k-p^2$ in (1004.C2) have these derivative bounds of order $O(k^2)$ and $O(k)$, respectively. The remaining renormalized terms of (1004.C3) are smooth in $k,z,u$. Thus the error is $O(k(1+|\log k|))$. The added constant cancels from the divided difference. The second divided difference is the integral of $h''$ over the simplex of convex combinations of its three arguments. Differentiating under this integral gives convergence of its first two parameter derivatives. The logarithm quotient in (1004.C7) has a smooth power series at $\mathcal V=0$, so $F_k\to F_0$ in $C^2$.

Expansion of the limiting elementary formulas gives
$$
F_0(u,v,r)
=u^2-2uv+2v^2
 +O\bigl((|u|+|v|+r)^4\bigr).
\tag{1004.C8}
$$
Its normal Hessian at the origin is
$$
\begin{pmatrix}2&-2\\-2&4\end{pmatrix}>0.
$$
By $C^2$ convergence, this Hessian remains uniformly positive for small $u,v,r,k$. Symmetry (1004.C1) eliminates normal linear terms, while (1004.C6) gives $F_k(0,0,r)\ge ck$. Integrating the Hessian along $(u,v)\mapsto t(u,v)$ proves
$$
\boxed{\quad
H_k(u,v,r)\ge
c\,\mathcal V\bigl(k+u^2+v^2\bigr)>0
\quad}
\tag{1004.C9}
$$
in this neighborhood. This covers arbitrarily small losses and arbitrarily unbalanced weights.

For radii in a compact subinterval of $(0,1)$, no variance division is needed. At $k=0$, expansion normal to the equality locus gives
$$
H_0(u,v,r)
=A(s)u^2-\frac{2r^2}{s^3}uv
+\frac{2r^2}{s^4}v^2
+O\bigl((u^2+v^2)^2\bigr),
\tag{1004.C10}
$$
where
$$
A(s)=2\log s-3+\frac2s+\frac1{s^2}.
$$
The determinant of its quadratic-form matrix is
$$
\frac{r^2}{s^6}
\bigl(4s^2\log s-5s^2+4s+1\bigr)>0.
$$
Indeed,
$$
4s^2\log s-5s^2+4s+1
=1-s^2+4s(1-s+s\log s)>0
$$
for $0<s<1$. Therefore the normal Hessian is positive definite at every nonendpoint radius, uniformly on compact radius intervals.

Equations (1004.C2)–(1004.C3) give $C^2$ convergence $H_k\to H_0$ in these neighborhoods. Combining the positive Hessian, (1004.C1), and (1004.C6) yields
$$
H_k(u,v,r)\ge c_I\bigl(k+u^2+v^2\bigr)>0
\tag{1004.C11}
$$
near the equality locus, uniformly for $r$ in any compact interval $I\subset(0,1)$.

The remaining endpoint is $r\to1$. Here the correct normal coordinates are
$$
u=sU,\qquad v=s^2V,\qquad k=st,
\qquad s=\sqrt{1-r^2}.
\tag{1004.C12}
$$
Define
$$
\mathcal H_{s,t}(U,V)=H_{st}(sU,s^2V,\sqrt{1-s^2}).
$$
On a fixed sufficiently small neighborhood of $U=V=0$,
$$
\mathcal H_{s,t}\longrightarrow \mathcal F_t
\quad\text{in }C^2,
$$
uniformly as $s\to0$ and $0\le t\le\tau$, where
$$
\begin{aligned}
\mathcal F_t(U,V)
={}&
\log\!\left[
\frac{(\sqrt{1+2V}+t-U)^2
     +(\sqrt{1-2V}+t+U)^2}{2}
\right]\\
&-\frac12\log(1-4V^2).
\end{aligned}
\tag{1004.C13}
$$

For completeness, the uniformity here includes $t\to0$ arbitrarily fast. The conditional radii are exactly
$$
s_x^2=s^2(1+2rV-s^2V^2),\qquad
s_y^2=s^2(1-2rV-s^2V^2).
$$
Write $R_x=s_x/s$ and $R_y=s_y/s$. The square formulas give $R_x=\sqrt{1+2V}+O_{C^2}(s^2)$ and $R_y=\sqrt{1-2V}+O_{C^2}(s^2)$ on a fixed small neighborhood of $(U,V)=(0,0)$. Both stay away from zero. The weights are $1/2+O_{C^2}(s)$, and the source coordinates are $p=1+O_{C^2}(s^2)$ and $q=sU+O_{C^2}(s^3)$. Here $C^2$ always denotes derivatives in the scaled parameters $U,V$. At $z=x,y,u$ the factors $g_z,g_z+b-a$ have uniformly bounded inverse $C^2$ norms. Equation (1004.C2) then gives $W_k(z,u)-p^2=O_{C^2}(s^2t)$ because $ab=O(s^2t^2)$ and $\sqrt{ab}\,pq=O_{C^2}(s^2t)$. In the mean loss the $p^2\log(ab)$ part cancels. Multiplication of the remaining weight errors by the flag logarithms and $\log(ab)$ costs $O_{C^2}(s^2t(1+|\log s|+|\log t|))$. The flag logarithms are $2\log s+2\log R_z$, with bounded $C^2$ remainders. The base logarithm $\log(1-s^2U^2)$ is $O_{C^2}(s^2)$, and the upper eigenvalue logarithms are $O_{C^2}(s^2t^2)$. Therefore $\Delta+2\log s$ differs from $-\tfrac12\log(1-4V^2)$ by $O_{C^2}(s+s^2(1+|\log s|)+s^2t|\log t|)$. The two exact overlaps divided by $s$ are $R_x+t-U+O_{C^2}(s^2)$ and $R_y+t+U+O_{C^2}(s^2)$. Their actual mean squared is bounded away from zero. The logarithm of that mean differs from the first line of (1004.C13) by $O_{C^2}(s)$. Summing gives
$$
\|\mathcal H_{s,t}-\mathcal F_t\|_{C^2}
\le C\left[
s+s^2(1+|\log s|)+s^2t|\log t|
\right].
\tag{1004.C14}
$$
The bound extends to $t=0$ in the limiting chart by $t|\log t|\to0$.

At $t=0,U=V=0$,
$$
D^2_{U,V}\mathcal F_0=
\begin{pmatrix}2&-2\\-2&4\end{pmatrix}>0.
\tag{1004.C15}
$$
Choose $\tau$, the normal neighborhood, and then $s$ sufficiently small. Equations (1004.C14)–(1004.C15) give a uniformly positive Hessian for $\mathcal H_{s,t}$. Its first derivatives at the origin vanish by (1004.C1). Its value there satisfies (1004.C6), with $r\to1$. Therefore
$$
\boxed{\quad
\mathcal H_{s,t}(U,V)
\ge c\bigl(t+U^2+V^2\bigr)>0.
\quad}
\tag{1004.C16}
$$

It remains to prove that these neighborhoods exhaust every possible joint-limit failure. This also checks the unbounded-loss case.

Suppose, to the contrary, that a sequence has $k\to0,\ u\to0$ and $H_k\le0$. Pass to limits of $x,y,w$.

If both limiting weights are positive and both limiting flags are interior, then at $u=0,k=0$
$$
H_0=\log\mathbb E s_z^2-\mathbb E\log s_z^2\ge0.
$$
It is strictly positive unless the radii agree. Unequal radii therefore contradict $H_k\le0$ by continuity. Equal nonzero radii fall under (1004.C11), flags tending to zero fall under (1004.C9).

If just one conditional reaches the boundary while the other remains interior and both weights stay positive, then $\Delta\to\infty$, while $m_1$ stays bounded away from zero. Thus $H_k\to\infty$.

If one weight tends to zero and its flag stays away from zero, the common flag tends to zero. Let $\varepsilon$ be the rare weight. Convexity gives $G_k\ge0$, and the strict limiting pointwise gap
$$
G_0(z,0)-J_0(z,0)
=-\log(1-z^2)-z^2>0
$$
gives $G_k\ge(1+c)J_k$ uniformly on the rare flags. Conditional spectral collapse causes no exception: there $G_k\to\infty$ and $J_k\le1$. Meanwhile the common flag has $J_k=O(\varepsilon^2)$. Consequently
$$
\Delta\ge(1+c/2)(1-m_1),
\qquad 1-m_1\to0,
$$
which implies $\Delta>-\log m_1$. If the rare flag also tends to zero, (1004.C9) applies.

Only $x\to-1,\ y\to1$ remains. Put
$$
P=\frac{s_x+s_y}{2},\qquad
D=\frac{s_y-s_x}{2},\qquad
\zeta=P+k+|u|.
$$
In the vector formula the source has $p=1+O(u^2)$ and $q=u(1+o(1))$. The denominators tend to one, and $x\to-1$, $y\to1$. Thus the overlaps are $s_x+k-u+o(\zeta)$ and $s_y+k+u+o(\zeta)$, with additive errors uniform over relative rates. The weights are $1/2+O(|u|+P^2)$. The mean of the two leading squares is $(P+k)^2+(u+D)^2\ge c\zeta^2$ since $|D|\le P$. Hence
$$
m_1=
\bigl((P+k)^2+(u+D)^2\bigr)(1+o(1))
\ge c\zeta^2.
\tag{1004.C17}
$$
For $z=x,y,u$, equation (1004.C2) gives $W_k(z,u)-p^2=O(k^2+k|u|)$. Multiplying this by $|\log(ab)|$ gives $o(1)$ independently of the conditional radii. The $p^2\log(ab)$ part cancels in the loss. The base logarithm of $s_u^2$ tends to zero and the upper eigenvalue logarithms are $O(k^2)$. Thus (1004.C3) gives
$$
\Delta=\mathbb E[W_k(-\log s_z^2)]+o(1),
\qquad
W_k=1+O(k^2+u^2+k|u|).
\tag{1004.C18}
$$
Since $H_k\le0$, (1004.C17) implies
$$
\mathbb E[-\log s_z^2]
=O\bigl(1+\log(1/\zeta)\bigr).
$$
Thus the coefficient error in (1004.C18) contributes $o(1)$. The weights are bounded below along this subsequence, so each flag logarithmic moment is $O(1+\log(1/\zeta))$. Replacing the weights by $1/2$ costs $O((|u|+P^2)(1+\log(1/\zeta)))=o(1)$. Hence
$$
\Delta=-\log(s_xs_y)+o(1).
\tag{1004.C19}
$$
Combining $m_1\le e^{-\Delta}$ with (1004.C17)–(1004.C19), and dividing by $P^2$, yields
$$
(1+k/P)^2+(u/P+D/P)^2
\le (1-D^2/P^2)(1+o(1)).
$$
It follows that
$$
k/P\to0,\qquad D/P\to0,\qquad u/P\to0.
\tag{1004.C20}
$$
The identities
$$
v=-PD/r,\qquad s^2=P^2+D^2+v^2
$$
then imply precisely
$$
k/s\to0,\qquad u/s\to0,\qquad v/s^2\to0.
$$
These are the coordinates of (1004.C12), so (1004.C16) contradicts $H_k\le0$.

Every convergent subsequence of a violating sequence falls in one of the cases above. Thus a fixed rectangle $0<a<a_*,\ |u|<\eta_*$ has $H_k>0$ for each two-flag experiment of positive loss. Theorem 995.1 gives the assertion for all copy numbers. $\square$

**Theorem 1004.4 (Exact all-copy profile near the unit circle).** There are $a_*>0$ and $u_*<1$ such that, whenever
$$
0<a<a_*,\qquad u_*<u<1,\qquad -1<x<u<y<1,
$$
the exact scalar sign from (1004.2) satisfies
$$
\boxed{\quad
H_a(x,y,u)\ge
\frac1{64}(1-u^2)^{1/3}(1-m_1)>0.
\quad}                                                    \tag{1004.B1}
$$
Consequently,
$$
D_N\le \sqrt{1-e^{-N\Delta}}
\qquad\text{for every integer }N\ge1.
$$

*Proof.* Let
$$
b=1-a,\qquad c=\sqrt{ab},\qquad d_0=1-2a,\qquad
S=\sqrt{1-u^2}.
$$
With the balanced chart from §999 set
$$
\psi=\phi_a(u),\qquad
f_a(t)=-\langle\psi,\log M_a(t)\psi\rangle,
$$
$$
G_a(t,u)=f_a(t)-f_a(u)-f_a'(u)(t-u),\qquad
J_a(t,u)=1-|\langle\psi,\phi_a(t)\rangle|^2.
$$
The derivative fixes $\psi=\phi_a(u)$ while varying $t$.

The pointwise bound for the flag loss is
$$
\boxed{\quad
G_a(t,u)-J_a(t,u)\ge
\frac1{32}S^{2/3}J_a(t,u),\qquad -1<t<1,
\quad}                                                    \tag{1004.B2}
$$
for all sufficiently small $a,S>0$.

For a conditional coordinate $t$, put
$$
T=\sqrt{1-t^2},\qquad
g_t=\sqrt{d_0^2+4c^2t^2},\qquad
h_t=\frac{1+g_t}{2}.
$$
Thus the smaller conditional eigenvalue is $abT^2/h_t$. Write $W_t$ for the source’s probability in its lower eigenspace. The exact spectral formula is
$$
f_a(t)=W_tK_t+\mathcal F(t),\qquad
K_t=-\log(abT^2),\qquad
\mathcal F(t)=(2W_t-1)\log h_t.                            \tag{1004.B3}
$$

The lower spectral weight $W_t$ is convex in this regime. Write
$$
k=4c\psi_0\psi_1,\qquad
\ell=d_0(\psi_1^2-\psi_0^2).
$$
Then
$$
W_t=\frac12-\frac{\ell+kt}{2g_t},
$$
and direct differentiation gives
$$
W_t''=
\frac{2c^2}{g_t^5}
\left[d_0^2(\ell+3kt)-8c^2\ell t^2\right].                 \tag{1004.B4}
$$
As $a,S\to0$, one has $\psi\to(0,1)^{\mathsf T}$, hence
$\ell\to1$, $k\to0$, and $d_0\to1$. The bracket in (1004.B4) therefore tends to $1$, **uniformly over the whole interval $[-1,1]$**. In particular, $W''_t\ge0$ throughout that interval for sufficiently small $a,S$.

Consequently
$$
\mathcal R_t:=W_t-W_u-W_u'(t-u)\ge0.                       \tag{1004.B5}
$$
Since $K_t>0$, the possibly enormous term $\mathcal R_tK_t$ is nonnegative. We will keep it intact.

The other part of (1004.B3) is uniformly smooth:
$$
\sup_{-1\le t\le1}|\mathcal F''(t)|\le Ca.
$$
Indeed, $h_t$ stays bounded away from zero, and $\log h_t$ and its first two derivatives are $O(a)$. Thus its tangent remainder satisfies
$$
|G_{\mathcal F}(t,u)|\le Ca(t-u)^2.                       \tag{1004.B6}
$$

At the base coordinate, the exact identities are
$$
W_u=\alpha S^2,\qquad W_u'=-\beta S,
$$
where
$$
\alpha=\frac{b(h_u-a)}{h_ug_u}=b^2+O(aS^2),\qquad
\beta=\frac{2bc\,d_0u}{g_u^3}=O(\sqrt a),\quad \beta\ge0.
$$
Writing $\delta=t-u$, expansion of the product in (1004.B3), without approximating its logarithms, gives
$$
\begin{aligned}
G_a(t,u)
={}&\alpha\left[
T^2-S^2+\delta^2+S^2\log\frac{S^2}{T^2}\right]\\
&-\beta S\delta\log\frac{S^2}{T^2}
+\mathcal R_tK_t+G_{\mathcal F}(t,u).
\end{aligned}                                             \tag{1004.B7}
$$
Here we used the exact identity
$$
-2u(t-u)=T^2-S^2+(t-u)^2.
$$

The corresponding exact angle formula is
$$
J_a(t,u)=
\frac{b^2\left[uT-tS+\sqrt{a/b}\,(u-t)\right]^2}
     {(1+2cS)(1+2cT)}.                                   \tag{1004.B8}
$$

We now check all regimes needed for (1004.B2).

If $t$ stays away from $1$, the gap stays positive.
Consider any joint sequence $a,S\to0$ and $t\to t_0<1$.

The potentially negative logarithmic contributions in (1004.B7) occur only when $T>S$. Their magnitudes are bounded by
$$
C\bigl(S^2+\sqrt a\,S\bigr)|\log S|=o(1).
$$
When $T\le S$, those contributions have nonnegative sign, since eventually $t<u$. Together with (1004.B5)–(1004.B7), this yields
$$
G_a(t,u)\ge 2(1-t)+o(1).
$$
Formula (1004.B8) gives $J_a(t,u)=1-t^2+o(1)$. Therefore
$$
G_a(t,u)-J_a(t,u)\ge (1-t)^2+o(1).
$$
This also covers $t\to-1$ with arbitrarily fast spectral collapse.

If $t\to1$ and $r=T/S$ stays bounded, the relative gap stays positive.
For any fixed upper bound $r\le M$, let
$$
L(r)=r-1-\log r.
$$
Using
$$
t-u=-\frac{S^2(r^2-1)}{t+u}
$$
in (1004.B7) gives the main bracket $S^2[2L(r)+(r-1)^2]+\delta^2$. In (1004.B8) the numerator before squaring factors exactly as
$$
(r-1)S\left[u+\frac{(S+\sqrt{a/b})S(r+1)}{t+u}\right].
$$
The bracket and both denominators converge uniformly to one for $r\le M$. The angle error after subtracting $b^2S^2(r-1)^2$ is therefore $o(S^2(r-1)^2)$. Also $\delta^2=O_M(S^4(r-1)^2)$, the cross logarithm in (1004.B7) is bounded by $C_M\sqrt a S^3|r^2-1||\log r|$, and $\alpha-b^2=O(aS^2)$. The two elementary inequalities below absorb these errors into $o(S^2L(r))$. This gives
$$
G_a(t,u)-J_a(t,u)
=
2b^2S^2L(r)+\mathcal R_tK_t+o\!\left(S^2L(r)\right).       \tag{1004.B9}
$$
This expansion is uniform for $0<r\le M$, including both $r\to0$ and $r\to1$.

For completeness, the uniformity follows from
$$
(r-1)^2\le C_ML(r),\qquad
|r^2-1|\,|\log r|\le C_ML(r).
$$
These bounds control the cross logarithm in (1004.B7), even when $|\log r|$ diverges. Also,
$$
J_a(t,u)=b^2S^2(r-1)^2(1+o(1))
$$
uniformly on that range. Thus, for $t\ne u$,
$$
G_a(t,u)-J_a(t,u)\ge c_MJ_a(t,u).
$$
At $t=u$, both sides of (1004.B2) vanish.

The final case is $t\to1$ and $T/S\to\infty$.
This is the higher-small-eigenvalue branch responsible for near equality.

Put $\rho=\sqrt{a/b}$. The determinant numerator in (1004.B8) before the factor $b$ is
$$
T-S+\tfrac12\rho T^2+O(S^2T+ST^2+\rho S^2+\rho T^4),
$$
by $u=\sqrt{1-S^2}$, $t=\sqrt{1-T^2}$ and $u-t=(T^2-S^2)/(t+u)$. The inverse denominator is $1-2cT+O(cS+c^2T^2)$. Squaring and multiplying gives cubic coefficient $\rho-2c=-d_0\rho$, hence
$$
\begin{aligned}
J_a(t,u)
={}&b^2T^2-2b^2ST-b^2d_0\rho T^3\\
&+O\!\left(
S^2+\sqrt a\,ST^2+ST^3+aT^4+\sqrt a\,T^5
\right).
\end{aligned}                                             \tag{1004.B10}
$$
In this regime,
$$
(t-u)^2=\frac{T^4}{4}+o(T^4).
$$
Moreover,
$$
S^2\!\left(1+\log\frac TS\right)=o(ST),\qquad
\sqrt a\,ST^2\log\frac TS=o(\sqrt a\,T^3).
$$
The difference $(\alpha-b^2)T^2$ is $O(aS^2T^2)=o(ST)$ and (1004.B6) is $O(aT^4)=o(T^4)$. The five errors in (1004.B10) are $o(ST+\sqrt a T^3+T^4)$ since $S/T\to0$ and $a,T\to0$. In (1004.B7) the cross logarithm is bounded by $C\sqrt a ST^2\log(T/S)$. The other logarithm and the $-S^2$ term are bounded by $CS^2(1+\log(T/S))$. The preceding limits absorb both bounds. Subtracting (1004.B10) from (1004.B7) now gives
$$
\begin{aligned}
G_a(t,u)-J_a(t,u)
={}&2b^2ST+b^2d_0\rho T^3+\frac{b^2}{4}T^4\\
&+\mathcal R_tK_t
+o\!\left(ST+\sqrt a\,T^3+T^4\right).
\end{aligned}                                             \tag{1004.B11}
$$

The exact nonnegative term $\mathcal R_tK_t$ contains the unbounded $\log a$ terms.

The asymmetric spectral correction
$$
b^2(1-2a)\sqrt{a/b}\,T^3
$$
also has positive sign in the present regime. Eventually, (1004.B11) implies
$$
G_a-J_a\ge ST+\frac18T^4,\qquad J_a\le2T^2.
$$
Hence
$$
\frac{G_a-J_a}{J_a}
\ge \frac{S}{2T}+\frac{T^2}{16}
\ge \frac1{16}S^{2/3}.                                   \tag{1004.B12}
$$
The last inequality follows by distinguishing $T\le S^{1/3}$ and $T\ge S^{1/3}$. Thus $T\asymp S^{1/3}$ is the nontrivial decisive window.

These three cases prove (1004.B2) uniformly. Explicitly, if no sufficiently small joint neighborhood satisfied (1004.B2), a violating sequence with $a,S\to0$ would have a subsequence in one of the three regimes. The first two give a relative gap bounded below independently of $S$, the third gives (1004.B12). Each contradicts violation of the weaker constant $1/32$.

For the two flags let
$$
w=\frac{y-u}{y-x},\qquad
\mathbb E t=wx+(1-w)y=u,
$$
and put
$$
j=\mathbb E J_a(t,u)=1-m_1.
$$
Mean cancellation and (1004.B2) give
$$
\Delta=\mathbb E G_a(t,u)
\ge \left(1+\frac1{32}S^{2/3}\right)j.                    \tag{1004.B13}
$$

The mean also bounds $j$ uniformly. Let
$$
v=\phi_a(1)=(\sqrt a,\sqrt b)^{\mathsf T}.
$$
The vector formula gives
$$
\langle v,\phi_a(t)\rangle
=\frac{a+bt+cT}{\sqrt{1+2cT}}.
$$
Using $\sqrt{1+2cT}\le1+cT$,
$$
\|\phi_a(t)-v\|^2\le2b(1-t).
$$
Therefore
$$
\begin{aligned}
j
&\le\mathbb E\|\phi_a(t)-\phi_a(u)\|^2\\
&\le2\mathbb E\|\phi_a(t)-v\|^2
   +2\|\phi_a(u)-v\|^2\\
&\le8b(1-u)\le8S^2.                                      \tag{1004.B14}
\end{aligned}
$$
The equality $\mathbb E t=u$ is essential here.

Shrink the neighborhood so that $j\le1/2$ and
$$
8S^2\le \frac1{64}S^{2/3}.
$$
Since $-\log(1-j)\le j+j^2$, equations (1004.B13)–(1004.B14) imply
$$
\begin{aligned}
H_a
&=\Delta+\log(1-j)\\
&\ge \frac1{32}S^{2/3}j-j^2\\
&\ge \frac1{64}S^{2/3}j.
\end{aligned}
$$
This proves (1004.B1). For two distinct flags straddling $u$, $j>0$, so the exact sign is strictly positive.

Finally, the exact tensor formula gives
$$
D_N\le\sqrt{1-m_1^N}
\le\sqrt{1-e^{-N\Delta}}
$$
for every $N$, including copy numbers depending arbitrarily on the collapsing parameters. $\square$

**Corollary 1004.5 (The full balanced disk at every copy number).** There is an absolute $a_0>0$ such that every finite balanced pure-qubit experiment of §999 with $0<a<a_0$, any $|u|<1$ and any finite loss satisfies
$$
m_1\ge e^{-\Delta},\qquad D_N\le\sqrt{1-e^{-N\Delta}}\quad(N\ge1).
$$
Conditional spectra, probabilities and loss may vary arbitrarily with $a$ and $N$.

*Proof.* For the real two-flag range, take a fixed small central neighborhood from Theorem 1004.3, a fixed boundary neighborhood from Theorem 1004.4, and the intervening compact annulus from Theorem 1004.1. Take the minimum of their three positive $a$ thresholds. This excludes every real two-flag violation. Theorem 1004.2 excludes a strict violation on the complex disk at the same $a$. Theorem 995.1 then gives the stated collective trace bound. $\square$

## 追加锚（本行以下为增补区）

## 1005. The half-diagonal boundary of the exact balanced profile

Use the balanced pure-qubit ordinary Petz experiments of §999. Write $a$ for their first diagonal entry, $b=1-a$, $c=\sqrt{ab}$, $d=1-2a$, and $\rho_0=\sqrt{a/b}$. For a real mean $u$ and real flag $x$, use $S=\sqrt{1-u^2}$ and $T=\sqrt{1-x^2}$. Keep the notation $G_a,J_a,m_1$ and $D_N$ from §§995 and 999. The condition for the exact inequality at every copy number is $H=\Delta+\log m_1\ge0$.

**Theorem 1005.1 (The profile at and immediately below one half).** There is an absolute $\eta>0$ such that every finite balanced experiment with $1/2-\eta<a\le1/2$, an arbitrary complex mean in the open disk and finite loss obeys $m_1\ge e^{-\Delta}$. In addition, there is an absolute $u_*<1$ such that the same inequality holds for every $0<a\le1/2$ whenever $u_*<|u|<1$. In both regions $D_N\le\sqrt{1-e^{-N\Delta}}$ holds for all $N\ge1$ even when the law and loss vary with $N$.

**Theorem 1005.2 (Faithful violations at every diagonal above one half).** For each fixed $1/2<a<1$ there are faithful real two-flag experiments with exact mean and identical source and return flag probabilities for which $H<0$. More precisely, take $T\downarrow0$, $S=T^3$, $x=\sqrt{1-T^2}$, $u=\sqrt{1-S^2}$ and $y=u+S^4$. Set the weight of $x$ to $w=(y-u)/(y-x)$. Then
$$
\frac{H}{wT^3}\longrightarrow b^2d\rho_0<0,\qquad
\frac{\Delta}{wT^2}\longrightarrow b^2 .\tag{1005.1}
$$
Thus the supremum of the intervals of the form $(0,a_0)$ on which the exact profile holds universally is at most $1/2$.

**Theorem 1005.3 (Critical sign and the full collective deficit).** Keep $T,S,x,u$ as in the two-flag construction, with $0<S$ and $S/T^3\to\beta\in[0,\infty)$. Choose a positive rare weight $w$ with $w/S^2\to\kappa\in[0,\infty)$, and set $y=(u-wx)/(1-w)$ to preserve the actual mean. Allow $a\to1/2$ with $(2a-1)/T\to\lambda\in\mathbb R$. Then
$$
\frac{H}{wT^4}\longrightarrow \Gamma:=\frac1{32}+\frac\beta2+\frac\kappa{16}-\frac\lambda4,\qquad
\frac{\Delta}{wT^2}\longrightarrow\frac14 .\tag{1005.2}
$$
For $\lambda<2\beta+\kappa/4+1/8$ the sign is eventually positive, and for $\lambda>2\beta+\kappa/4+1/8$ it is eventually negative. At equality the quartic coefficient vanishes. In this regime, for $NwT^4\to z\in(0,\infty)$ the actual collective deficit satisfies
$$
\frac{1-D_N}{1-\sqrt{1-e^{-N\Delta}}}\longrightarrow e^{z\Gamma}.\tag{1005.3}
$$
For the fixed-$a$ family of Theorem 1005.2, the same ratio tends to $\exp(z b^2d\rho_0)$ whenever $NwT^3\to z\in(0,\infty)$.

*Proof of Theorems 1005.1–1005.3.* At $a=1/2$ and for real flags the reference matrices commute. In the eigenbasis of the bit flip, their diagonal probability vectors are $q(t)=((1+t)/2,(1-t)/2)$. The source and return vectors have entries $\sqrt{q_j(u)}$ and $\sqrt{q_j(t)}$. The conditional loss relative to the actual mean is $D(q(u)\Vert q(t))$, and $1-J_{1/2}$ is the square of $\sum_j\sqrt{q_j(u)q_j(t)}$. Jensen applied first to the logarithm against $q(u)$ gives $-\log(1-J_{1/2})\le D(q(u)\Vert q(t))$, strictly for $t\ne u$ in the open interval. A second Jensen step over flags gives $m_1\ge e^{-\Delta}$. Theorem 1004.2 transfers the conclusion to arbitrary complex flags.

For $a\to1/2$ with $u$ in a compact interior subinterval, $G_a\ge(1+\kappa)J_a$ for some $\kappa>0$ uniformly in the real flag coordinate. To see this, the pointwise gap at one half follows from the same classical inequality because $G_{1/2}=D(q(u)\Vert q(t))$ as its affine derivative at $u$ vanishes. Near the diagonal the two quadratic coefficients are $1/(2(1-u^2))$ and $1/(4(1-u^2))$. Both jets vary continuously since matrix logarithm and square root are smooth at every positive definite matrix, including a repeated eigenvalue. On compact sets away from the diagonal the gap is strict. Near either conditional endpoint $t=\pm1$ the smaller eigenvalue tends to zero and its weight tends to the corresponding positive component of $q(u)$, uniformly bounded below for compact means. Thus $G_a$ diverges there uniformly, while $J_a\le1$. The pointwise estimate gives the exact profile for small losses by $1-e^{-\Delta}\ge\Delta-\Delta^2/2$. For large losses use the uniform lower bound on $m_1$ from the overlap at one half, where each real flag has overlap at least $\sqrt{\min_j q_j(u)}$. For intermediate losses, any sequence of strict violations reduces to two real flags by Theorem 1004.2. Pass to limits of the mean, flag weights, coordinates and loss. The overlap moment converges by the explicit continuous vector chart, and the limiting classical loss is at most the limiting true loss. Indeed the positive logarithmic term in the spectral formula (1004.B3) gives lower semicontinuity at the conditional endpoints, and interior terms converge. A vanishing weight contributes a nonnegative $f_a$ term. A nontrivial limiting law has the strict classical inequality, and a trivial law has $m_1=1$. Both exclude a violation with limiting positive loss. This proves uniform exactness on compact interior mean intervals near one half.

We now consider $u\to1$. All formulas (1004.B3)–(1004.B8) used below are identities for real flags whenever the relevant eigengaps are nonzero. Use $W_t$, $h_t$, $K_t$, $\mathcal F(t)$ and $\mathcal R_t$ as there. In this regime the base formulas give
$$
W_u=(b^2+O(S^2))S^2,\qquad W'_u=O(|d|S),
$$
with constants uniform for $a$ on compact subintervals of $(0,1)$. If $a\to1/2$ and $u\to1$, then $f_a(u)\to0$ and $f'_a(u)\to0$, the derivative holding the source vector fixed. In fact $W'_uK_u\to0$, $W_uK'_u\to1/2$, and $\mathcal F'(u)\to-1/2$. The last limit follows from $h'_u=2c^2u/g_u$ and $W_u,W'_u\to0$. If a flag $t$ tends to an interior $t_0<1$, then $G_a(t,u)$ tends to $-\log((1+t_0)/2)$ and $J_a(t,u)$ tends to $(1-t_0)/2$. This follows by continuity of the matrix logarithm at interior flags even when the eigenvalues coincide. The limiting gap is positive. If $t\to-1$, then $W_t\to1$, so $f_a(t)\to\infty$ and the bounded base terms cannot cancel its divergence. These limits give a strictly positive relative gap on such subsequences.

For $a\uparrow1/2$ from below and both $u,t\to1$, $W''_z\ge0$ on the interval joining $t,u$. To verify it, the source components obey
$$
\psi_1^2-\psi_0^2=\frac{d-2cS-2bS^2}{1+2cS}\le d .
$$
Thus $\ell=d(\psi_1^2-\psi_0^2)\le d^2$, while $k=4c\psi_0\psi_1\to1$. In (1004.B4), the coefficient $d^2-8c^2z^2$ of $\ell$ is negative near $z=1$. The bracket is bounded below by $d^2(d^2+3kz-8c^2z^2)\ge0$ there, since the second factor tends to one. Hence $\mathcal R_tK_t\ge0$ even at arbitrarily fast conditional collapse. When $r=\sqrt{1-t^2}/S$ is bounded by some $M$, the factored angle formula in §1004 gives
$$
G_a-J_a=2b^2 S^2(r-1-\log r)+\mathcal R_tK_t+o\bigl(S^2(r-1-\log r)\bigr).
\tag{1005.4}
$$
The exact angle numerator before the factor $b$ is $(r-1)S[u+(S+\rho_0)S(r+1)/(t+u)]$, and its bracket and two normalizers tend uniformly to one for $r\le M$. This bounds the error in $J_a$ relative to $S^2(r-1)^2$. Also $(t-u)^2=O_M(S^4(r-1)^2)$, and the cross logarithm costs $O_M(|d|S^3|r^2-1||\log r|)$. The smooth spectral term costs $O((t-u)^2)$ because $h_t$ is bounded away from zero on this segment and its factors are smooth. The two elementary inequalities following (1004.B9) then give the stated uniform relative error. As $J_a=b^2 S^2(r-1)^2(1+o(1))$, this gives a relative gap bounded below at bounded $r$, except on the diagonal where both are zero.

The remaining regime has $t\to1$, $T=\sqrt{1-t^2}\to0$, and $S/T\to0$. For $a$ in a compact subinterval of $(0,1)$ the numerator before the factor $b$ in (1004.B8) is
$$
T-S+\tfrac12\rho_0 T^2+O(S^2T+ST^2+S^2+T^4).
$$
The inverse product of its denominators is $1-2cT+4c^2T^2+O(S+T^3)$. Expanding their product, with $\delta=t-u$, yields
$$
\begin{aligned}
J_a(t,u)&=b^2\bigl[T^2-2ST-d\rho_0T^3+C_4(a)T^4\bigr]
                 +O(S^2+ST^2+T^5),\\
C_4(a)&=\rho_0^2/4-2c\rho_0+4c^2,\qquad \delta^2=T^4/4+o(T^4).
\end{aligned}\tag{1005.5}
$$
Here any squared or product error containing $S$ is bounded by $O(S^2+ST^2)$, and the printed cubic coefficient is $\rho_0-2c=-d\rho_0$. In (1004.B7) the two logarithmic terms are bounded in absolute value by $CS^2\log(T/S)$ and $C|d| ST^2\log(T/S)$ respectively. These are $o(ST)$ and $o(|d|T^3)$ because $(1+\log r)/r\to0$. Replacing $\alpha$ by $b^2$ in the polynomial bracket costs $O(S^2T^2)$.

If additionally $a\to1/2$, then $C_4(a)\to1/4$. At $a=1/2,S=0$ and $t$ near one, $W_t=0$ and $\mathcal F(t)=-\log((1+t)/2)$. Consequently $\mathcal F''(t)\to1/4$ uniformly on the shrinking segment between the two flags as $a\to1/2,S,T\to0$. It follows that $G_{\mathcal F}(t,u)=(1/32+o(1))T^4$. Subtracting (1005.5) from (1004.B7) gives
$$
G_a(t,u)-J_a(t,u)=2b^2ST+b^2d\rho_0 T^3+	frac1{32}T^4+\mathcal R_tK_t
                 +o(ST+|d|T^3+T^4).\tag{1005.6}
$$
The polynomial quartic terms before taking the limit are $b^2T^4/4$ from the $(t-u)^2$ contribution in (1004.B7) and $-b^2C_4(a)T^4$ from the angle. They cancel to $o(T^4)$ at one half, leaving the $T^4/32$ from $G_{\mathcal F}$.

For $a\uparrow1/2$, all leading terms in (1005.6) are nonnegative and the first and third have strictly positive coefficients. They give a uniform bound $G_a-J_a\ge c_1(ST+T^4)$ in this last regime. Since $J_a\le C T^2$, dividing proves $G_a-J_a\ge c_2 S^{2/3}J_a$, using $S/T+T^2\ge S^{2/3}$. The other two regimes above already have strictly positive relative gaps, so a sequential contradiction gives this pointwise bound throughout a fixed joint neighborhood of $a=1/2$ from below and $u=1$, for every real flag. The exact mean and the endpoint vector estimate (1004.B14), valid also for these $a$, give $j=1-m_1\le8S^2$. Hence $\Delta+\log(1-j)\ge c_2 S^{2/3}j-j^2\ge0$ after shrinking the neighborhood. Combining this with the compact interior mean argument and Theorem 1004.2 proves Theorem 1005.1. Reflection of all real coordinates permits the choice $u\ge0$.

For the additional region with $|u|$ close to one it suffices by Theorem 1004.4 to take $a$ in a fixed compact subinterval of $(0,1/2]$. In any sequence $u\to1$ pass to a diagonal limit $a_0$ in this interval. The case $a_0=1/2$ is already covered. For $a_0<1/2$, the same base calculation now gives $f_a(u)\to0$ and $f_a'(u)\to2b_0d_0$, where $b_0=1-a_0$ and $d_0=1-2a_0>0$. For a flag tending to $t_0\in(-1,1)$, the limiting loss remainder is
$$
-\langle v_0,\log M_{a_0}(t_0)v_0\rangle+2b_0d_0(1-t_0),\qquad v_0=(\sqrt{a_0},\sqrt{b_0})^{\mathsf T}.
$$
The operator inequality $-\log M\ge I-M$ bounds this below by $2b_0^2(1-t_0)$, since the expectation of $I-M_{a_0}(t_0)$ on $v_0$ is $2a_0b_0(1-t_0)$. The limiting angle is strictly below this lower bound. In fact, writing $\delta_0=1-t_0$, $T_0=\sqrt{1-t_0^2}$, $c_0=\sqrt{a_0b_0}$ and $\rho_*=\sqrt{a_0/b_0}$, its numerator comparison is
$$
(T_0+\rho_*\delta_0)^2-2\delta_0(1+2c_0T_0)=-d_0\delta_0^2/b_0-2d_0\rho_*\delta_0T_0<0.
$$
At $t_0=-1$ the lower spectral weight tends to $4a_0b_0>0$ and the loss diverges. If $t\to1$, the bracket in (1004.B4) tends to $d_0^2>0$ uniformly between $t$ and $u$, so the logarithmic remainder is nonnegative. For bounded $T/S$, (1005.4) still applies with any such fixed diagonal limit. For $T/S\to\infty$, (1005.5) and (1004.B7) give $G_a-J_a\ge c(ST+T^3)$ for some $c>0$ eventually. Indeed $b^2 d\rho_0$ now has positive limit, the smooth and quartic terms are $O(T^4)$, and the logarithmic errors are $o(ST+T^3)$. Dividing by $J_a=O(T^2)$ uses $S/T+T\ge2\sqrt S$. These cases yield $G_a-J_a\ge c S^{2/3}J_a$ uniformly on the compact band for sufficiently small $S$ by the same sequential argument. Then $j\le8S^2$ gives exactness. Theorem 1004.2 gives the same region for all complex means.

For Theorems 1005.2–1005.3, all coordinates lie in the open interval and $x<u<y<1$ for small $T$. The prescribed weights have exact mean. In Theorem 1005.2, $w\sim2S^4/T^2$. In Theorem 1005.3, $w=O(S^2)$ and $y-u=w(u-x)/(1-w)\sim wT^2/2$, so $y<1$ eventually. The returned vectors of §999 are unit vectors, so the copy formula uses the actual equal flag laws. On the common segment between $u$ and $y$, the smaller eigenvalue is comparable to $S^2$, $W_t=O(S^2)$, $W'_t=O(S)$ and $W''_t=O(1)$ by the base identities and smoothness of the eigenprojection near one. Differentiating (1004.B3) twice gives $|f''_a(t)|=O(S^{-2})$, since $|K_t'|=O(S^{-2})$, $|K_t''|=O(S^{-4})$, and $|\log S|=o(S^{-2})$. The angle formula on that segment likewise gives $J_a(y,u)=O((y-u)^2/S^2)$. Thus $G_a(y,u)$ and $J_a(y,u)$ are $O((y-u)^2/S^2)$. This is $O(S^6)=o(wT^4)$ in Theorem 1005.2. In Theorem 1005.3, $y-u=o(S^2)$. Write $r_y=\sqrt{1-y^2}/S$ so that $r_y-1\sim-(y-u)/S^2$. The calculation (1005.4) holds without a sign condition on $d$ if the exact term $\mathcal R_yK_y$ is retained. That term is $O((y-u)^2(1+|\log S|))=o((y-u)^2/S^2)$ by smoothness of $W$ near one. Since $2(r_y-1-\log r_y)\sim(r_y-1)^2$, we obtain $G_a(y,u)-J_a(y,u)\sim (y-u)^2/(4S^2)$. Dividing by $wT^4$ gives $\kappa/16$, and the common loss divided by $wT^2$ tends to zero.

For fixed $a>1/2$, (1004.B4) gives $\mathcal R_xK_x=O_a(T^4(1+|\log T|))$, and $G_{\mathcal F}=O_a(T^4)$. With $S=T^3$ and (1005.5), the leading rare-flag gap is $b^2d\rho_0 T^3+o(T^3)$. The loss itself is $b^2 T^2+o(T^2)$ on this flag by (1004.B7). In the critical regime, $d=O(T)$ and $\ell=O(d^2+|d| S)$. Thus (1004.B4) bounds $|W''|$ on the rare segment by $O(d^2+|d| S)$, giving $\mathcal R_xK_x=o(T^4)$ even for the decreasing case. Substitute $d/T\to-\lambda$ and $S/T^3\to\beta$ in (1005.6). The rare-flag gap divided by $T^4$ tends to $1/32+\beta/2-\lambda/4$, and its loss divided by $T^2$ tends to $1/4$. The common gap contributes the term $\kappa/16$ to the critical coefficient. In either family $j=O(wT^2)$, so $\log(1-j)=-j+O(j^2)$ has residual $o(wT^4)$. Exact mean cancellation now gives (1005.1) and (1005.2).

Finally, in either family $\max J_a=O(T^2)$ and $j\sim\Delta$. The second overlap moment is $m_2=1-2j+\mathbb E J_a^2$ with $\mathbb E J_a^2=O(T^2j)$, so $m_2/m_1=1-j+o(j)$. At the stated copy scales $Nj\to\infty$ and $N\Delta\to\infty$. The exact series (995.1) bounds the sum of all terms with index at least two by $m_2^N/2$. Their ratio to $m_1^N/2$ tends to zero since $(m_2/m_1)^N\le e^{-Nj/2}$ eventually. This gives $1-D_N\sim m_1^N/2$, while the scalar square-root formula gives $1-\sqrt{1-e^{-N\Delta}}\sim e^{-N\Delta}/2$. Their quotient is asymptotic to $e^{NH}$, giving both deficit limits. $\square$

## 追加锚（本行以下为增补区）

## 1006. Pointwise spectral Jensen control near the central retained mean

Use the balanced ordinary Petz chart of §999. Write $X_a(z,u)=1-J_a(z,u)$ and set $K_a(z,u)=G_a(z,u)+\log X_a(z,u)$ whenever $X_a(z,u)>0$.

**Theorem 1006.1 (Uniform pointwise central control).** For every compact interval $A\subset(0,1)$ there is a radius $\delta_A>0$ such that for every $a\in A$, $|u|\le\delta_A$ and $|z|<1$,
$$
X_a(z,u)>0,\qquad K_a(z,u)\ge0.
$$
The second inequality is strict for $z\ne u$. Consequently a finite balanced flag experiment with such $a,u$ satisfies $m_1\ge e^{-\Delta}$, strictly whenever the reference has a positive-weight flag different from $u$. There is an absolute radius $\delta>0$ on which the averaged inequality holds for every $0<a\le1/2$. Together with §§1004–1005 this confines a possible violation below one half to a compact set of diagonal entries and moduli of the retained mean, away from $a=0$, $a=1/2$, $|u|=0$ and $|u|=1$. The conditional flags are still allowed to approach the unit circle.

*Proof.* Rotate the mean to the real axis. First consider real coordinates $t$, including the base $u=0$. Here $\psi=e_0$, $f_a(0)=-\log a$ and $f'_a(0)=0$ by reflection. For the probability law of the spectrum of $M_a(t)$ in $e_0$, write $\mathsf E_t$ for expectation. Then
$$
K_a(t,0)=2\log\mathsf E_t\sqrt\lambda-\mathsf E_t\log\lambda .
\tag{1006.1}
$$
The scalar logarithm gives strict Jensen if $t\ne0$, since $e_0$ is then neither eigenvector. At the central mean the explicit chart gives
$$
X_a(t,0)=\frac{(\sqrt a+\sqrt{1-a}\sqrt{1-t^2})^2}
                    {1+2\sqrt{a(1-a)}\sqrt{1-t^2}}\ge a
$$
on the entire closed real flag interval. The same lower bound holds for complex flags by radiality at $u=0$. The continuous vector chart therefore bounds $X_a(z,u)$ uniformly away from zero on the closed flag disk for $a\in A$ and all sufficiently small $|u|$.

For $a\ne1/2$ the eigenline through $e_1$ at $t=0$ has spectral weight $a(1-a)t^2/(1-2a)^2+O_a(t^4)$ in $e_0$. If its weight is $v$ and the ratio of its eigenvalue square root to the other square root is $r_t$, the Jensen gap in (1006.1) is $2[\log(1+v(r_t-1))-v\log r_t]$. Thus the quadratic coefficient in $K_a(t,0)$ is
$$
\frac{2a(1-a)}{(1-2a)^2}\left(r-1-\log r\right),\qquad
r=\sqrt{\frac{1-a}{a}} .
\tag{1006.2}
$$
At $a=1/2$ the eigenvalues are $(1\pm t)/2$ with equal weights. Direct substitution in (1006.1) gives the coefficient $1/4$, which is also the limit of (1006.2). The coefficient is positive and continuous on $A$. The square root and logarithm of a positive definite matrix are smooth through repeated positive eigenvalues. Since $K_a(u,u)=\partial_t K_a(t,u)|_{t=u}=0$, the integral Taylor formula and compactness give $K_a(t,u)\ge c_A(t-u)^2$ on a neighborhood of $t=u=0$, uniformly in $a\in A$, for some $c_A>0$. The derivative of $X_a$ vanishes at $t=u$ because the chart vectors are unit vectors.

For the real flag endpoints, the lower spectral projection at $t=\pm1$ has weight $1-a$ in $e_0$. For $a\in A$ and $|u|$ sufficiently small the weight in $\phi_a(u)$ is therefore uniformly positive near either endpoint. The lower eigenvalue tends to zero uniformly there. As $f_a(u)$ and its first flag derivative at $u$ are uniformly bounded and $X_a(t,u)$ stays bounded below, $K_a(t,u)$ tends uniformly to $+\infty$ at both endpoints. The remaining real flags lie in a compact set separated from both the diagonal near zero and the endpoints. Equation (1006.1) is strictly positive on that set at $u=0$. Continuity gives strict positivity for sufficiently small $|u|$. These three real flag regions cover $(-1,1)$.

For a complex flag of radius $r>0$, $f_a(z)$ and $X_a(z,u)$ are affine in $\operatorname{Re}z$ on the radius class by the calculation of Theorem 1004.2. The linear derivative subtracted in $G_a$ also depends only on $\operatorname{Re}z$ when $u$ is real, by conjugation symmetry. Thus $K_a(z,u)$ is concave in $\operatorname{Re}z$ on that class, and it is bounded below by the interpolation of its values at $-r,r$. If $z$ lies off the real axis the weights are positive and at least one real endpoint differs from $u$. This proves the stated strict inequality for every $z\ne u$. The zero radius is already a real flag.

For the ensemble, $e^{-G_a(z_i,u)}\le X_a(z_i,u)$ for each flag. Averaging and applying scalar Jensen to $e^{-s}$ gives $m_1\ge e^{-\Delta}$ because the tangent terms cancel at the actual mean. A positive-weight nontrivial flag makes the first inequality strict. Use Theorem 995.1 to obtain the all-copy Helstrom comparison. Finally choose $A=[a_0/2,1/2]$ with $a_0$ from Corollary 1004.5 and combine the two regimes. The additional exclusions follow from Corollary 1004.5 and Theorem 1005.1. $\square$

Averaged spectral commutation of §992 already provides an arbitrary-dimensional supplier for the central case with a common conditional spectrum. The pointwise estimate (1006.1) uses the spectral law of each flag separately at $u=0$. The extension above retains unequal conditional radii and controls conditional spectra approaching zero. It is a finite-dimensional proof in the physical chart of §999.

## 追加锚（本行以下为增补区）

## 1007. The sharp finite-loss and all-copy profile at the central mean

Use the balanced ordinary Petz experiment of §999 with $u=0$. Fix $0<a\le1/2$ and write $b=1-a$. For a flag $z$, define $v=ab|z|^2$ and $d=\sqrt{ab-v}$. The conditional tangent loss $\mathfrak D_a(v)=G_a(z,0)$ and negative log squared overlap $\mathfrak L_a(v)=-\log X_a(z,0)$ are radial. In particular,
$$
\mathfrak L_a(v)=-\log\frac{(a+d)^2}{a(1+2d)},\qquad 0\le v<ab .
\tag{1007.1}
$$

**Theorem 1007.1 (Exact central Helstrom envelope).** The function $\mathfrak D_a$ is strictly increasing from $[0,ab)$ onto $[0,\infty)$. Define
$$
\mathfrak X_a(D)=\exp[-\mathfrak L_a(\mathfrak D_a^{-1}(D))].
$$
Every finite balanced flag law at $u=0$ with loss $\Delta$ satisfies
$$
m_1\ge\mathfrak X_a(\Delta),\qquad
D_N\le\sqrt{1-\mathfrak X_a(\Delta)^N}\quad(N\ge1).
\tag{1007.2}
$$
At every $\Delta$ both bounds are attained simultaneously by two equal-probability real flags of opposite sign, with both actual marginals prescribed by the chart. Equality in either bound holds precisely when all positive-weight flags have the same radius. The best constant $C(a)$ for $\Delta\ge -C(a)\log m_1$ and for $D_N\le\sqrt{1-e^{-N\Delta/C(a)}}$ is
$$
C(a)=1+2\,\frac{r-1-\log r}{(r-1)^2},\qquad r=\sqrt{b/a},
\tag{1007.3}
$$
with $C(1/2)=2$. The same constant is sharp for each fixed copy number. As $a\downarrow0$, it is $1+2\sqrt a+a(2+\log a)+O(a^{3/2}(1+|\log a|))$. At fixed $a$ and large loss the exact squared-overlap envelope satisfies $\mathfrak X_a(D)=a+2b\,a^{1/(2b)}e^{-D/(2b)}(1+o(1))$.

*Proof.* Since $\phi_a(0)=e_0$ and the flag derivative of $f_a$ vanishes at zero, the logarithmic resolvent formula gives
$$
\mathfrak D_a(v)
=\int_0^\infty
\left(\frac{b+s}{s^2+s+d^2}-\frac1{a+s}\right)ds.
$$
Indeed the first integrand is the $e_0$ diagonal of $(M_a(z)+sI)^{-1}$. On compact subintervals of $v<ab$, differentiation under the integral is justified by a uniform integrable bound, using the positive minimum determinant at bounded $s$ and $O(s^{-3})$ for its differentiated integrand at infinity. With $y=s^2+s$ followed by $y=d^2q$, this gives
$$
d^2\mathfrak D'_a(v)
=\int_0^\infty
\left(\frac12+\frac{b-\frac12}{\sqrt{1+4d^2q}}\right)
\frac{dq}{(1+q)^2}.
\tag{1007.4}
$$
This quantity is positive and nonincreasing in $d$, since $b\ge1/2$. As $v\uparrow ab$, the smaller eigenvalue tends to zero and its spectral weight in $e_0$ tends to $b>0$, so $\mathfrak D_a(v)\to\infty$. At $v=0$ its value is zero. Differentiating (1007.1) yields
$$
d^2\mathfrak L'_a(v)=\frac{d(b+d)}{(a+d)(1+2d)}.
$$
The derivative of the right-hand side with respect to $d$ has the sign of $ab+2ad+(4a-1)d^2$. For $a\ge1/4$ the first term is positive and the other terms are nonnegative. For $a<1/4$, the bound $d^2\le ab$ makes the numerator at least $4a^2b+2ad>0$. Hence $\mathfrak D'_a/\mathfrak L'_a$ is strictly increasing in $v$.

This monotonicity makes $D\mapsto\mathfrak L_a(\mathfrak D_a^{-1}(D))$ strictly concave. Its negative exponential in the definition of $\mathfrak X_a$ is strictly convex, by the scalar exponential composed with the negative of that concave function. For the physical law, $\Delta=\mathbb E \mathfrak D_a(v)$ and $m_1=\mathbb E\mathfrak X_a(\mathfrak D_a(v))$. Jensen gives the first inequality in (1007.2). The product flag law gives the exact half trace norm as the expectation of $\sqrt{1-\prod_{j=1}^N X_a(z_j,0)}$, by the pure-state Helstrom identity in each block. Concavity gives the second inequality, since $\mathbb E\prod_{j=1}^N X_a(z_j,0)=m_1^N$. For $\Delta>0$, equality in the first Jensen step requires a constant $v$ on the positive-weight flags and suffices for the second step as well. The same conclusion holds when $\Delta=0$ because all conditional losses then vanish. For each prescribed $\Delta$, set $v=\mathfrak D_a^{-1}(\Delta)$ and take $z=\pm\sqrt{v/(ab)}$ with equal weights. The resulting mean is exactly zero and the conditional losses and overlaps are constant, so both bounds are attained. The conditional matrices are faithful at every finite $\Delta$.

At the origin, the squared-overlap logarithm has coefficient $r^2/(1+r)^2$ in $|z|^2$, by (1007.1) or the chart. The coefficient of $\mathfrak D_a-\mathfrak L_a$ from (1006.2) is $2r^2(r-1-\log r)/(r^2-1)^2$. Their ratio gives (1007.3) after adding one, and the continuous value at $r=1$ is two. Increasing $\mathfrak D'_a/\mathfrak L'_a$ and integration from zero give $\mathfrak D_a(v)\ge C(a)\mathfrak L_a(v)$, strictly at $v>0$. This gives the stated exponential comparisons using (1007.2). In the equal real pair the quotient $\Delta/(-\log m_1)$ tends to $C(a)$ at small positive $v$, and $D_N=\sqrt{1-m_1^N}$ for every $N$. A larger constant therefore fails for that physical family at any fixed $N$. Expanding $r=\sqrt{(1-a)/a}$ in (1007.3) gives the stated small-$a$ asymptotic.

Finally the smaller eigenvalue is $d^2+O(d^4)$ and its weight is $b+O(d^2)$ as $d\downarrow0$, by the two spectral projections of the conditional matrix. The larger eigenvalue is $1+O(d^2)$. It follows that $\mathfrak D_a=-2b\log d+\log a+o(1)$, while $e^{-\mathfrak L_a}=a+2bd+O(d^2)$ by (1007.1). Inverting the first estimate gives the large-loss expression. $\square$

## 追加锚（本行以下为增补区）

## 1008. A square-root sign condition for ordinary Petz recovery

Use the actual-marginal setup $A=P\otimes\tau$, $B$, $Q$, $R_B(P)$ and $\Delta$ of §992, with faithful $Q,\tau$ and finite $\Delta$. Suppose $B$ commutes with $I\otimes\tau$. Write $M=B(I\otimes\tau^{-1})$, let $\mathbb E_\tau$ be the retained expectation of §992 and put
$$
L=\sqrt Q,\qquad K=\mathbb E_\tau\sqrt M,\qquad
s=\operatorname{Re}\operatorname{Tr}(P K L^{-1}).
$$
In the amplitude representation of §992, $s$ is the real overlap of the physical purifications.

**Theorem 1008.1 (A sufficient sign condition).** Let $P$ be pure, with unit vector $\psi$. Use an eigenbasis of $Q$ phased so that the coordinates of $\psi$ are real and nonnegative. Suppose the real parts of the off-diagonal entries of $K$ between indices in the support of $\psi$ are nonnegative. Then
$$
s\ge e^{-\Delta/2},\qquad
F(A,R_B(P))\ge e^{-\Delta/2},\qquad
\frac12\|A^{\otimes N}-R_B(P)^{\otimes N}\|_1\le\sqrt{1-e^{-N\Delta}}
\quad(N\ge1).
\tag{1008.1}
$$
For a retained qubit the same conclusion holds for mixed $P$ if $\operatorname{Re}(P_{10}K_{01})\ge0$ in an eigenbasis of $Q$. The conclusions allow singular $B$ of finite loss.

*Proof.* For any real symmetric positive definite matrix $C$ whose off-diagonal entries are nonnegative and a strictly positive real unit vector $h$, set $D_{ii}=(Ch)_i/h_i$. Then $D>0$ and
$$
v^*(D-C)v=\sum_{i<j} C_{ij}h_i h_j
   \left|\frac{v_i}{h_i}-\frac{v_j}{h_j}\right|^2\ge0.
$$
Thus monotonicity of the operator logarithm bounds its expectation in $C$ by that in $D$. For any positive diagonal matrix $L$ the scalar log Jensen inequality now gives
$$
\langle h,(\log C-\log L)h\rangle
\le\sum_i h_i^2\log(D_{ii}/L_{ii})
\le \log\langle h,C L^{-1}h\rangle .
\tag{1008.2}
$$
If $h$ has zero coordinates, first compress $C$ and $L$ to the support of $h$. Compression Jensen for $\log$ bounds the original expectation by the compressed one. The diagonal reference logarithm and the overlap on the right are preserved exactly.

For the pure source apply the unital operator Jensen inequality to $\log(\sqrt M+\epsilon I)$ for $\epsilon>0$, giving the upper bound $\log(K+\epsilon I)$ after averaging over the environment. Next apply compression to the support of $\psi$. Conjugation in the chosen eigenbasis fixes $\psi$, so a further operator Jensen inequality replaces the compressed matrix by its entrywise real part. This real part is positive definite with nonnegative off-diagonal entries. Apply (1008.2) to it and the compressed diagonal $L$. The real overlap is unaffected by these operations, and the resulting inequality is
$$
\operatorname{Tr}\left[P\left(\mathbb E_\tau\log(\sqrt M+\epsilon I)-\log L\right)\right]
\le\log\left(s+\epsilon\operatorname{Tr}(P L^{-1})\right).
\tag{1008.3}
$$
The left converges to $-\Delta/2$. Indeed $\Delta=\operatorname{Tr}(P\log Q)-\operatorname{Tr}((P\otimes\tau)\log_+ M)$ since the reference commutes with $I\otimes\tau$, and finite loss makes the source vanish on $\ker M$. The limit in (1008.3) implies $s>0$ and $s\ge e^{-\Delta/2}$. The amplitude proof of Theorem 992.1 gives the remaining comparisons.

For a mixed qubit source, choose the phase of the eigenbasis so that $K_{01}$ is real and nonnegative. If $K_{01}=0$, choose it so that $P_{10}$ is real and nonnegative. Then the real part of $P$ is a real positive semidefinite matrix with nonnegative off-diagonal entry. It is a convex combination of pure states with nonnegative real vectors. In fact when its first diagonal entry $p$ is positive, the matrix with entries $(p,r,r,q)$ is the sum of the two rank-at-most-one factors from vectors $(\sqrt p,r/\sqrt p)$ and $(0,\sqrt{q-r^2/p})$, and when $p=0$ it is diagonal. Average the pure-vector inequality (1008.2) for $C=K+\epsilon I$ over this decomposition, and use scalar log Jensen on the right. Both operands depend only on the real part of $P$, since $K,L$ are real. The initial operator log Jensen from $\sqrt M+\epsilon I$ applies directly to $P$. This proves (1008.3) and the same limit. $\square$

**Corollary 1008.2 (The oriented flag pair).** In the balanced qubit chart of §999 rotate the true mean to $u\ge0$ and put
$$
h(r)=(1+2\sqrt{a(1-a)}\sqrt{1-r^2})^{-1/2}.
$$
For any finite flag law at a nonzero mean with
$$
(1-2a)\operatorname{Cov}(\operatorname{Re}z,h(|z|))\ge0,
\tag{1008.4}
$$
the signed mean overlap $\operatorname{Re}\mathbb E\langle\phi_a(u),\phi_a(z)\rangle$ is at least $e^{-\Delta/2}$. Consequently $m_1\ge e^{-\Delta}$ and the all-copy bound holds. In particular a real pair $x<u<y$ with its exact mean weights satisfies the bound whenever $(1-2a)(x+y)\ge0$. Any strict violation for $0<a<1/2$ therefore admits a real two-flag witness with $x<-y$ and $0<u<y$.

*Proof.* Set $c=\sqrt{a(1-a)}$. In the original chart take the real eigenvectors $(\cos\theta,-\sin\theta)$ and $(\sin\theta,\cos\theta)$ of $Q=M_a(u)$, with the lower eigenvalue first and $0<\theta<\pi/2$. They give nonnegative coordinates of $e_0$ and hence of $\phi_a(u)$. Their rotation angle satisfies $\cos(2\theta)=(1-2a)/\sqrt{(1-2a)^2+4c^2u^2}$. The square-root identity $\sqrt{M_a(z)}=h(|z|)(M_a(z)+\sqrt{\det M_a(z)}I)$ gives the real off-diagonal of $K$ in that basis as
$$
c\cos(2\theta)\mathbb E[(\operatorname{Re}z-u)h(|z|)] .
$$
Thus (1008.4) is the condition of Theorem 1008.1. The normalized flag formula shows that its real purification overlap is the signed mean in the claim, whose square is bounded above by $m_1$ by Cauchy–Schwarz. For the real pair its covariance has the sign of $h(|y|)-h(|x|)$, hence the sign of $x+y$. The central mean $u=0$ is already covered for $a\le1/2$ by Theorem 1007.1. Apply the faithful real-pair reduction of Theorem 1004.2 to a hypothetical strict violation. $\square$

The sign condition includes faithful coherent environments. For instance use a qubit environment with $\tau=I_2/2$ and $M$ initially given by the two blocks $M_a(0),M_a(1/2)$ at $a=1/4$. The actual retained marginal is $Q=M_a(1/4)$. Perturb that normalized reference by $\eta Z_R\otimes X_E$, where $Z=\operatorname{diag}(1,-1)$ and $X$ interchanges the two basis vectors. Both actual marginals are preserved, and faithfulness and the strict positive real off-diagonal in the retained eigenbasis persist for sufficiently small $|\eta|>0$. The environmental Pauli coefficients of $M$ include nonzero multiples of $X_E,Z_E$ and hence do not commute. The same example accepts a mixed source obtained by mixing the chart source with a positive amount of $I_2/2$ while keeping some positive weight on the chart source. It therefore has noncommuting averaged square root and actual reference marginal, and satisfies (1008.1).

## 追加锚（本行以下为增补区）

## 1009. Trace-weighted overlaps and the zero-overlap flags

In the balanced qubit chart of §999 put $R_z=\sqrt{M_a(z)}$, $\psi=\phi_a(u)$, $\alpha_z=\langle\psi,\phi_a(z)\rangle$, and $\ell_z=\operatorname{Tr}R_z$. The flag laws below have their actual mean $u$. All positive-weight conditional matrices are faithful by the finite-loss requirement.

**Proposition 1009.1 (A trace-weighted fidelity certificate).** Set $b_*=\mathbb E(\ell_z\alpha_z)$. This number is real and positive, and
$$
\Delta\ge -2\log b_*+2\mathbb E\log \ell_z .
\tag{1009.1}
$$
In particular $m_1\ge e^{-\Delta}$ if
$$
b_*^2\le m_1\exp(2\mathbb E\log\ell_z).
\tag{1009.2}
$$

*Proof.* For a trace-one qubit matrix, with $d_z=\sqrt{\det M_a(z)}$, the square-root formula gives $\ell_z=\sqrt{1+2d_z}$ and $\ell_z R_z=M_a(z)+d_z I$. Hence the trace-weighted matrix average is $K_*=\mathbb E(\ell_z R_z)=Q+(\mathbb E d_z)I$, where $Q=M_a(u)$. In particular $K_*$ commutes with $L=\sqrt{Q}$. The canonical amplitude is $b_*=\langle\psi,K_*L^{-1}\psi\rangle>0$. Operator log Jensen gives $\mathbb E\log R_z\preceq\log K_*-(\mathbb E\log\ell_z)I$. Since $K_*$ and $L$ commute, scalar log Jensen against the spectral weights of $\psi$ gives $\langle\psi,(\log K_*-\log L)\psi\rangle\le\log b_*$. Combine these two bounds with the actual loss $2\langle\psi,(\log L-\mathbb E\log R_z)\psi\rangle$ to get (1009.1), which gives (1009.2). $\square$

**Corollary 1009.2 (All real pairs with an orthogonal or sufficiently adverse flag).** For a real pair $x<-y$ with $0\le u<y$ and actual mean weights, write $\alpha_x,\alpha_y$ for the real signed overlaps. Then $\alpha_y>0$. With
$$
\gamma=\frac{\sqrt2}{2}(1-\log 2),
$$
the condition $\alpha_x\le\gamma\alpha_y$ implies $m_1\ge e^{-\Delta}$ and the all-copy bound. In particular this includes every such pair with $\alpha_x=0$ or $\alpha_x<0$. Combined with Corollary 1008.2, any strict violation in the balanced disk for $0<a<1/2$ admits a real witness with $x<-y$, $0<u<y$, and $\alpha_x>\gamma\alpha_y>0$.

*Proof.* The probability $w=(y-u)/(y-x)$ of the left flag satisfies $0<w<1/2$, since $-x>y$. Write $v=1-w$ and $q=\ell_y/\ell_x$. Then $1<q\le\sqrt2$, because $|x|>y$ and $1\le\ell_z\le\sqrt2$. The chart gives $\alpha_y>0$. The exact trace-weighted certificate (1009.2) becomes
$$
(wr+vq)^2\le q^{2v}(wr^2+v),\qquad r=\alpha_x/\alpha_y .
\tag{1009.3}
$$
In this expression $wr+vq>0$ because $b_*>0$. For $r\le\gamma$ its ratio to $q^v\sqrt{wr^2+v}$ is at most
$$
\sqrt v\,q^w\left(1+\frac{w\gamma}{v q}\right).
$$
To bound its logarithm above by zero it suffices by $\log(1+t)\le t$ to show
$$
\log q+\frac{\gamma}{v q}\le -\frac{\log v}{2(1-v)}.
\tag{1009.4}
$$
The left is increasing in $q\ge1$ because $\gamma<v$. At $q=\sqrt2$ it is $\frac12\log2+\frac{1-\log2}{2v}$. For $1/2\le v<1$, the needed inequality follows from
$$
v\left(-\frac{\log v}{1-v}-\log2\right)
\ \ge\ \frac{2v}{1+v}-v\log2
\ \ge\ 1-\log2.
$$
The first step is the scalar inequality $-\log v\ge 2(1-v)/(1+v)$, obtained by integrating the derivative of their difference. The middle expression is concave in $v$, so it suffices to check both endpoints of $[1/2,1]$. At $v=1$ it equals $1-\log2$. At $v=1/2$ it is $2/3-(\log2)/2\ge1-\log2$ because $\log2\ge 2/3$, by the same scalar inequality at $v=1/2$. This proves (1009.4) and (1009.3). Proposition 1009.1 and the copy identity of Theorem 995.1 give the conclusions. The combined witness statement uses the faithful real reduction and the central-mean result as in Corollary 1008.2. $\square$

## 追加锚（本行以下为增补区）

## 1010. The sharp half-diagonal threshold for the full balanced profile

Use the balanced pure retained-qubit flag chart of §999. Write $D_N=\frac12\|A^{\otimes N}-R^{\otimes N}\|_1$ for the actual ordinary-Petz half trace distance, and $m_1=\mathbb E|\langle\phi_a(u),\phi_a(z)\rangle|^2$.

**Theorem 1010.1 (The full balanced all-copy profile).** For every $0<a\le1/2$, every finite balanced flag law on the complex disk with its actual retained mean $u$ and finite loss $\Delta$ satisfies
$$
m_1\ge e^{-\Delta},
\qquad
D_N\le\sqrt{1-e^{-N\Delta}}\quad(N\ge1).
\tag{1010.1}
$$
Both inequalities are strict at positive loss. The range of $a$ is sharp. For each fixed $1/2<a<1$ there are faithful real two-flag counterexamples to the all-copy profile with the exact retained mean.

*Proof.* Rotate the retained mean so that $u\ge0$ and the source vector $\psi=\phi_a(u)$ is real. At each radius $r=|z|>0$, replace the flag $z$ by $r,-r$ with probabilities $(1+\operatorname{Re}z/r)/2$ and $(1-\operatorname{Re}z/r)/2$. Keep radius-zero flags as they are. The replacement preserves the radius and averages the new coordinate to $\operatorname{Re}z$. The total mean stays $u$ because the original imaginary parts have zero mean. Every new conditional matrix uses its actual chart entry $M_a(\pm r)$. It is faithful because finite loss requires $r<1$. The source and return still assign the same flag weights, since every conditional return vector in §999 is normalized.

This replacement preserves the loss and overlap moment simultaneously. The conditional logarithm is affine in $M_a(z)$ on a fixed spectrum by two-point interpolation, and the spectrum depends only on $r$. Its expectation in the real $\psi$ is affine in $\operatorname{Re}z$. At a repeated eigenvalue the conditional matrix is scalar and constant on the radius class. For the overlap, the ordinary square root gives
$$
X_a(z,u)=\frac{|\psi_0(a+d)+c\psi_1z|^2}{a(1+2d)},
\qquad c=\sqrt{a(1-a)},\quad d=c\sqrt{1-r^2}.
$$
This is affine in $\operatorname{Re}z$ at a fixed $r$, since $|z|^2=r^2$. The two sign weights therefore give exactly the old $f_a(z)$ and $X_a(z,u)$ as expectations. The common retained mean leaves the loss baseline $f_a(u)$ fixed.

On the resulting finite real support, use the vertices of the probability polytope with actual mean $u$. A vertex has at most two support points, since three positive weights admit a nonzero signed perturbation preserving total mass and first moment. The loss and overlap moment are affine in the weights, hence the function $e^{-\Delta}-m_1$ is convex. It suffices to show it is nonpositive at one-point vertices and strictly negative at any two-point vertex. The one-point vertex at $u$ has $\Delta=0,m_1=1$.

At a two-point vertex write $x<u<y$ and $w=(y-u)/(y-x)$ for the weight of $x$. If $u=0$, Theorem 1007.1 gives the strict conclusion. Suppose $u>0$ and $x+y\ge0$. Corollary 1008.2 gives the bound through the log Jensen inequality for the two conditional square roots $R_x,R_y$. That operator Jensen inequality is strict. Indeed the Hermitian difference $U=R_x-R_y$ is nonzero and satisfies
$$
\operatorname{Tr}[U(R_x+R_y)]=\operatorname{Tr}M_a(x)-\operatorname{Tr}M_a(y)=0.
$$
Since $R_x+R_y$ is positive definite, the difference is indefinite and therefore invertible in dimension two. Let $K=wR_x+(1-w)R_y$. For each $s>0$ the second resolvent identity gives
$$
\begin{aligned}
&w(R_x+sI)^{-1}+(1-w)(R_y+sI)^{-1}-(K+sI)^{-1}\\
&\quad=w(1-w)(K+sI)^{-1}
 U\big[(1-w)(R_x+sI)^{-1}+w(R_y+sI)^{-1}\big]U(K+sI)^{-1}.
\end{aligned}
$$
The right side is positive definite. Integrating it gives strict log Jensen in $\phi_a(u)$. The remaining steps of Theorem 1008.1 and Corollary 1008.2 preserve this strict comparison.

Now suppose $x+y<0$ and $u>0$. Here $r_x=|x|>r_y=y>u$. Retain the total weights $w,1-w$ of those two radii. At each radius $r$ replace the conditional law by the pair $\{r,-r\}$ with probabilities $(1+u/r)/2$ and $(1-u/r)/2$. Both radii are less than one by faithfulness, and the probabilities are positive since $r>u$. The new experiment has the same actual mean $u$ and its conditional mean at each radius is $u$. In particular the covariance in (1008.4) vanishes. Write $\Delta_*,m_*$ for its observables. Corollary 1008.2 gives $m_*\ge e^{-\Delta_*}$.

To compare the two experiments, write $c=\sqrt{a(1-a)}$, $\psi=\phi_a(u)$, and $d(t)=\sqrt{\det M_a(t)}=c\sqrt{1-t^2}$. At fixed radius, $f_a(t)=-\langle\psi,\log M_a(t)\psi\rangle$ is affine in $t$ with slope
$$
F(d)=-2c\psi_0\psi_1\,\frac{2\operatorname{atanh}\sqrt{1-4d^2}}{\sqrt{1-4d^2}}.
\tag{1010.2}
$$
Indeed $\log M_a(t)=(\log d)I+\frac{2\operatorname{atanh}g}{g}(M_a(t)-I/2)$ for $g=\sqrt{1-4d^2}$, with the continuous value at $g=0$. The function $\operatorname{atanh}(g)/g$ increases in $g\in[0,1)$ by the representation $\int_0^1(1-g^2s^2)^{-1}ds$. Thus $F(d)$ increases strictly in $d$ when $u>0$, since then $\psi_0,\psi_1>0$. The square-root chart gives
$$
X_a(t,u)=\frac{[\psi_0(a+d)+c\psi_1t]^2}{a(1+2d)}.
$$
At fixed radius $t^2$ is constant. The affine slope of $X_a$ in $t$ is therefore
$$
S(d)=\frac{2c\psi_0\psi_1}{a}\frac{a+d}{1+2d}.
\tag{1010.3}
$$
It is nondecreasing in $d$ for $a\le1/2$, because the derivative of the quotient is $(1-2a)/(1+2d)^2$.

For either slope $C=F$ or $C=S$, the actual mean identity yields
$$
w C(d(x))(x-u)+(1-w)C(d(y))(y-u)
=w(u-x)[C(d(y))-C(d(x))].
$$
Here $d(x)<d(y)$, so the right side is positive for $C=F$ and nonnegative for $C=S$. The radius replacement fixes the constant term of each affine observable and replaces its conditional first moment by $u$. Since the entropy baseline $f_a(u)$ is fixed, this gives $\Delta>\Delta_*$ and $m_1\ge m_*$. It follows that $m_1>e^{-\Delta}$.

Every nonconstant finite real flag law has at least one nonconstant vertex with positive weight in any convex representation of its weights by vertices. Jensen for the convex function $e^{-\Delta}-m_1$ gives the strict inequality for that law. A nonconstant complex law stays nonconstant after the radius replacement of Theorem 1004.2. In fact a replaced flag supported only at the single coordinate $u$ must have radius $u$ and real part $u$, so it was already $u$. Positive loss entails a nonconstant law. Theorem 995.1 transfers the bound on $m_1$ to every $D_N$, and Theorem 1005.2 together with Theorem 995.1 gives the sharp upper endpoint for $a$. $\square$

**Corollary 1010.2 (Sharp Bayes error at each exact loss and copy number).** For every $\delta>0$, integer $N\ge1$ and prior $\pi\in[0,1]$ on the source, the infimum of the optimal binary Bayes error over the class $0<a\le1/2$ at exact loss $\Delta=\delta$ is
$$
\frac{1-\sqrt{1-4\pi(1-\pi)e^{-N\delta}}}{2}.
\tag{1010.4}
$$
A single balanced faithful two-flag family approaches this infimum uniformly in the prior for every fixed $N$. At equal prior the supremum of $D_N$ is $\sqrt{1-e^{-N\delta}}$.

*Proof.* The actual flag word probabilities agree under the source and return. Thus observing the word leaves the prior unchanged. Given the word, the two states are pure with squared overlap $Y=\prod_{i=1}^N X_i$. The trace norm of their Hermitian difference with weights $\pi,1-\pi$ is $\sqrt{1-4\pi(1-\pi)Y}$, by its two-dimensional eigenvalues. The Bayes error is the average of $(1-\sqrt{1-4\pi(1-\pi)Y})/2$, attained by the Helstrom measurement in each word block. This function of $Y$ is convex and nondecreasing. Jensen and $\mathbb E Y=m_1^N\ge e^{-N\delta}$ give the lower bound (1010.4).

For sharpness use the central mean $u=0$ with equal probabilities at $t$ and $-t$. For each $a>0$ choose $t_a>0$ to give the exact loss $\delta$ by Theorem 1007.1. For each fixed $t\in(0,1)$, the loss of this law tends to $-\log(1-t^2)$ as $a\downarrow0$. Indeed in $e_0$ the lower spectral weight is $1-O_t(a)$ and its eigenvalue satisfies $\lambda_-/a\to1-t^2$, while the upper eigenvalue tends to one. The base contribution is $f_a(0)=-\log a$, so the spectral formula gives the limit. The loss is strictly increasing in $t>0$ by Theorem 1007.1. Comparing at fixed radii on either side of $t_*=\sqrt{1-e^{-\delta}}$ therefore gives $t_a\to t_*$. The chart gives $m_1=X_a(t_a,0)\to1-t_*^2=e^{-\delta}$. The two overlaps have the same square, so $Y=m_1^N$ in every word. The conditional error formula converges to (1010.4). This convergence is uniform in $\pi$ because $4\pi(1-\pi)\le1$ and $|\sqrt v-\sqrt w|\le\sqrt{|v-w|}$ on $[0,1]$. At $\pi=1/2$ the Bayes error is $(1-D_N)/2$, giving the stated supremum. $\square$

## 追加锚（本行以下为增补区）

## 1011. Joint small-diagonal and many-copy limits of the central Bayes risk

At the central retained mean $u=0$, let $X_a(\delta)=\mathfrak X_a(\delta)$ be the exact squared-overlap envelope of Theorem 1007.1 at prescribed loss $\delta>0$. Let $B_{a,N}(\pi,\delta)$ be the minimum binary Bayes error in this central class at fixed $a$ and loss, with $N$ copies and prior $\pi$ on the source. Write
$$
\begin{aligned}
r_\pi(p)&=\frac{1-\sqrt{1-4\pi(1-\pi)p}}{2},\\
E_a(\delta)&=\delta+\log X_a(\delta),\\
\Phi_a(\delta)&=\log\!\left(1+(1-e^{-\delta})(2\sqrt a\,e^{\delta/2}+a e^\delta)\right).
\end{aligned}
$$
The absolute benchmark from Corollary 1010.2 is $r_\pi(e^{-N\delta})$.

**Theorem 1011.1 (Uniform loss and copy scales).** For all sufficiently small $a>0$ and every $\delta>0$,
$$
B_{a,N}(\pi,\delta)=r_\pi(X_a(\delta)^N),
\qquad
|E_a(\delta)-\Phi_a(\delta)|
\le C a(1+|\log a|)\min(\delta,1)
\tag{1011.1}
$$
with an absolute $C$. The faithful pair with equal probabilities at opposite real coordinates from Theorem 1007.1 attains the minimum for all priors and copy numbers simultaneously. In particular $E_a(\delta)/\Phi_a(\delta)\to1$ uniformly over $\delta>0$.

Along any sequence with $a\downarrow0$, arbitrary $\delta>0$ and arbitrary integers $N\ge1$, if $N\Phi_a(\delta)\to\tau\in[0,\infty)$ then
$$
\frac{B_{a,N}(\pi,\delta)}{r_\pi(e^{-N\delta})}\longrightarrow e^\tau
\tag{1011.2}
$$
uniformly over $0<\pi<1$. If $N\Phi_a(\delta)\to\infty$, the logarithm of this ratio divided by $N\Phi_a(\delta)$ tends uniformly to one. The absolute difference of the two risks is $O(\sqrt a)$ uniformly over $\delta>0$, $N\ge1$ and all $\pi\in[0,1]$, with this order attained. The three loss ranges give
$$
\Phi_a(\delta)\sim
\begin{cases}
2\sqrt a\,\delta,&\delta\to0,\\
4\sqrt a\,\sinh(\delta_0/2),&\delta\to\delta_0\in(0,\infty),\\
2\log(1+\sqrt a\,e^{\delta/2}),&\delta\to\infty .
\end{cases}
\tag{1011.3}
$$

*Proof.* The exact blockwise Bayes formula of Corollary 1010.2 and Jensen give risk at least $r_\pi(m_1^N)$. The central envelope gives $m_1\ge X_a(\delta)$. The equal opposite pair has constant squared overlap $X_a(\delta)$ at each flag and has loss exactly $\delta$, so both comparisons are attained.

Write $b=1-a$, $\epsilon=\sqrt a$, $c=\sqrt{ab}$ and $L=1+|\log a|$. Let the radius of the exact-loss pair be $t$, put $s=\sqrt{1-t^2}$, $\zeta=-\log s^2$ and $j=1-s^2$. The conditional eigenvalues $\ell,h$ have sum one and product $ab s^2$, with $\ell\le a$ and $h\ge b$. In the source $e_0$, the spectral weight of $h$ is $v=(a-\ell)/(h-\ell)$. Thus
$$
\delta=\log(a/\ell)-v\log(h/\ell)
      =\zeta+\log(h/b)-v\log(h/\ell).
\tag{1011.4}
$$
The characteristic polynomial at $a$ gives $a-\ell=ab j/(h-a)$, so $a-\ell=O(aj)$, $v=O(aj)$ and $\log(h/b)=O(aj)$ for $a\le1/4$. Also $\log(h/\ell)=\zeta+\log(1/a)+2\log h-\log b$. Consequently
$$
|\delta-\zeta|\le C a j(\zeta+L).
\tag{1011.5}
$$
Since $j\le\min(\zeta,1)$, the quantities $\delta,\zeta$ differ by a relative factor $O(aL)$ uniformly, and $j=O(\min(\delta,1))$.

The squared overlap of a radius with coordinate $\zeta$ is
$$
W_a(s)=\frac{(\epsilon+\sqrt b\,s)^2}{1+2cs}.
$$
For $s=e^{-q/2}$ the negative derivative of $\log W_a(s)$ with respect to $q$ equals
$$
\frac{\sqrt b\,s}{\epsilon+\sqrt b\,s}-\frac{cs}{1+2cs},
$$
which lies between zero and $\min(1,e^{-q/2}/\epsilon)$. All points between $\delta$ and $\zeta$ have $q\ge\delta/2$ for small enough $a$. Using (1011.5) therefore gives
$$
|\log X_a(\delta)-\log W_a(e^{-\delta/2})|
\le C a L\min(\delta,1).
\tag{1011.6}
$$
For this estimate one uses the uniform bound $(\delta+L)\min(1,e^{-\delta/4}/\epsilon)=O(L)$. On $\delta\le 4L$ it follows directly, and on $\delta>4L$ the exponential factor bounds the product by its value at $4L$.

For the algebraic comparison set $s_0=e^{-\delta/2}$ and $j_0=1-s_0^2$. The exact identity
$$
W_a(s_0)=s_0^2+j_0\frac{a+2cs_0}{1+2cs_0}
$$
gives $W_a(s_0)/s_0^2=1+\eta A_0$, where $A_0=j_0(a+2\epsilon s_0)/s_0^2$ and
$$
\eta=\frac{a+2cs_0}{(a+2\epsilon s_0)(1+2cs_0)}.
$$
Here $\eta$ is bounded below by a positive absolute constant, $\eta\le1$, and $1-\eta=O(a+\epsilon s_0)$. Integrating the derivative of $\log(1+\eta A_0)$ in $\eta$ bounds the difference from $\log(1+A_0)$ by $C(a+\epsilon s_0)\min(1,A_0)$. For $s_0\ge\epsilon$, this bound is at most $C a j_0$ by expanding $(a+\epsilon s_0)A_0$. For $s_0<\epsilon$, it is $O(a)$ and $j_0\ge1-a$. Together with (1011.6), this proves (1011.1) because $\log(1+A_0)=\Phi_a(\delta)$. Moreover $A_0\ge2\epsilon(1-e^{-\delta})$, so $\Phi_a(\delta)\ge c_0\epsilon\min(\delta,1)$ with an absolute $c_0>0$. This gives the uniform relative estimate. Formula (1011.3) follows from the same expression for $A_0$. In its large-loss case, putting $k=\epsilon e^{\delta/2}$ gives $A_0=(1-e^{-\delta})(2k+k^2)$, and $\log(1+A_0)/(2\log(1+k))\to1$, since concavity bounds this ratio between $1-e^{-\delta}$ and one.

Rationalization gives the exact risk ratio for $0<\pi<1$,
$$
\frac{B_{a,N}(\pi,\delta)}{r_\pi(e^{-N\delta})}
=e^{N E_a(\delta)}
 \frac{1+\sqrt{1-4\pi(1-\pi)e^{-N\delta}}}
      {1+\sqrt{1-4\pi(1-\pi)X_a(\delta)^N}} .
\tag{1011.7}
$$
If $N\Phi_a\to0$, the two overlap powers differ by $o(1)$, so the square-root factor tends uniformly to one. If $N\Phi_a$ has a positive finite limit, then both overlap powers tend to zero. Indeed on bounded loss sequences $E_a(\delta)/\delta$ and $\Phi_a(\delta)/\delta$ tend uniformly to zero, so $N\delta\to\infty$ and $N(\delta-E_a(\delta))\to\infty$. On sequences with $\delta\to\infty$, (1011.5) gives $\zeta\to\infty$ and the overlap formula gives $X_a(\delta)\to0$. These cases prove (1011.2) by subsequences. If $N\Phi_a\to\infty$, the logarithm of the square-root factor is bounded by $\log2$.

Finally the algebraic identity for $W_a(s_0)$ and (1011.6) imply $0\le X_a(\delta)-e^{-\delta}\le C\epsilon\min(\delta,1)$, using Theorem 1010.1 for the lower bound. For $\delta\le1$, $X_a(\delta)\le e^{-c_1\delta}$ with some $c_1>0$. The power difference is then at most $C\epsilon N\delta e^{-c_1(N-1)\delta}\le C'\epsilon\min(N\delta,1)$, while $1-X_a(\delta)^N\ge c_2\min(N\delta,1)$. Rationalizing the difference of the two square roots in the definition of $r_\pi$ gives an absolute risk gap at most $C''\epsilon$. For $\delta\ge1$, both overlap arguments are uniformly bounded below one and the same result follows from $N X_a(\delta)^{N-1}=O(1)$ and the bounded derivative of $r_\pi$ there, uniformly in $\pi$. At any fixed $\delta>0$, $N=1$ and $\pi=1/2$, (1011.1) yields $X_a(\delta)-e^{-\delta}\sim 4 e^{-\delta}\sinh(\delta/2)\sqrt a$. The derivative of $r_{1/2}$ at that overlap is positive, giving the matching order. $\square$

## 追加锚（本行以下为增补区）

## 1012. Exact classical memory for sequential Helstrom testing with visible flags

Use the finite balanced flag setup of §995. Under the two hypotheses a single copy has the same actual flag probabilities $w_i>0$, and conditional on flag $i$ the two states are pure with squared overlap $X_i$. Suppose $0<X_i<1$ for every flag and fix a prior $0<\pi<1$. A sequential local protocol receives the flag and its associated quantum system at each step, applies a POVM to that system, then discards it. It may carry a classical state to the next step. The copy index and total number of copies are known, and the classical state includes all stored information available for subsequent choices and the terminal decision. Use the product set
$$
\mathcal P_n=\left\{\prod_{j=1}^n X_{i_j}: i_1,\ldots,i_n\text{ are flags}\right\}.
$$

**Theorem 1012.1 (Sequential attainment and sharp memory).** At every $N\ge2$ the optimal unrestricted Bayes error
$$
\mathbb E\,r_\pi\left(\prod_{i=1}^N X_{I_i}\right)
\tag{1012.1}
$$
is attained by a sequential local protocol. The least number of available classical states between copies among all such exact protocols is $2|\mathcal P_{N-1}|$. In particular the constant-overlap attaining pair of Theorem 1011.1 needs exactly two classical states. For a central balanced ordinary-Petz experiment with exactly two distinct nontrivial squared overlaps, the least number is $2N$.

*Proof.* Conditional on a current flag with pure state projections $P,Q$ and current prior $p$, let $X=\operatorname{Tr}(PQ)$. Use the sign measurement of $pP-(1-p)Q$ on the two-dimensional span. In a Bloch representation write $P=(I+n\cdot\sigma)/2$, $Q=(I+m\cdot\sigma)/2$ with unit vectors $n,m$, and let
$$
d=pn-(1-p)m,\qquad s=pn+(1-p)m,\qquad D=|d|.
$$
Then $D^2=1-4p(1-p)X$ and $d\cdot s=2p-1$. The two sign measurement outcomes have marginal probabilities $(1\pm(2p-1)/D)/2$, while their signed weighted likelihood differences are $((2p-1)\pm D)/2$. Therefore the posterior $p'$ on either outcome has $2p'-1=\pm D$ and
$$
p'(1-p')=p(1-p)X .
\tag{1012.2}
$$
Both outcomes have positive probability. Because the flag probabilities agree, revelation of a new flag leaves the prior unchanged. Applying the sign measurements in order and making the Bayes decision at the end gives the same conditional error as the collective measurement for each full word, since (1012.2) multiplies the squared overlaps along the word. This proves (1012.1).

After $n$ copies the posterior is determined by its sign relative to $1/2$ and the product in $\mathcal P_n$, since the initial prior is known. Their pair gives a valid state for choosing the next measurement, and updating it only requires the current flag and one sign outcome. The cardinalities $|\mathcal P_n|$ are nondecreasing, as multiplication by a fixed positive overlap injects $\mathcal P_n$ into $\mathcal P_{n+1}$. The initial prior is preset. This proves the memory upper bound.

For the converse fix a flag word and consider any exact protocol with arbitrary POVMs. It achieves the optimal error conditional on this word, since every word has positive probability and no conditional error can beat the global Helstrom error on that word. Suppose the current prior is $p$ with at least one copy still to be measured after the current one. Write $X$ for the current squared overlap and $Y>0$ for the product on the suffix. Let $p_j$ be the conditional posterior after the current outcome, with marginal outcome probabilities $q_j$ and conditional outcome laws $u_j,v_j$ under $P,Q$. Then
$$
\sum_j q_j\sqrt{p_j(1-p_j)}
=\sqrt{p(1-p)}\sum_j\sqrt{u_j v_j}
\ge\sqrt{p(1-p)X}.
\tag{1012.3}
$$
The last inequality follows by inserting the POVM effects between the two pure vectors, using the triangle inequality, then Cauchy–Schwarz in each positive effect. The formulas also hold with integrals for general outcomes, using the positive operator density with respect to the trace measure of the POVM on the two-dimensional span. The conditional error on the suffix is bounded below by
$$
g_Y\left(\sqrt{p_j(1-p_j)}\right),
\qquad g_Y(t)=\frac{1-\sqrt{1-4Yt^2}}2 .
$$
The suffix states are pure with squared overlap $Y$, and $g_Y$ is strictly convex and increasing on $[0,1/2]$. Jensen and (1012.3) give conditional error at least $r_p(XY)$. Equality forces $p_j(1-p_j)=p(1-p)X$ almost surely and also optimal continuation for almost every full outcome. Both possible posterior signs have positive probability, since $\mathbb E p_j=p$ and these two values strictly straddle $p$ by $X<1$. Starting at $\pi$ and applying this equality argument at every stage before the last thus gives, for each prefix of flags, exactly the two possible posterior values with $p(1-p)=\pi(1-\pi)\prod_{j=1}^n X_{i_j}$. Recording the full observation history for this argument is legitimate even if the protocol discards parts of it, since every continuation is bounded below by the full-history Helstrom optimum.

Immediately before the last copy there are $2|\mathcal P_{N-1}|$ distinct posterior values occurring with positive probability. A memory state cannot be shared with positive probability by two distinct such values. To see this, fix any last flag and compress its final POVM to the common span. For prior $p$ the unique optimal binary effect is the positive spectral projection of $pP-(1-p)Q$, since the two eigenvalues are nonzero and of opposite signs. For distinct priors $p,q$ the projections do not commute. Indeed the commutator of the two Hermitian differences is $(q-p)[P,Q]\ne0$, and each difference is affine in its own positive spectral projection. Two noncommuting projections cannot both be obtained by classical processing of a single POVM. If a sharp effect $E$ is obtained via an outcome-dependent probability $f$, then $0\le\int_B f\,dM\le E$ and $0\le\int_B(1-f)\,dM\le I-E$ for each measurable outcome set $B$. Each term is supported on the corresponding projected subspace, so every POVM effect commutes with $E$. This proves the incompatibility, even if the two priors were allowed different terminal decisions. Every last flag remains available at either history, with its same positive probability. Hence exactness requires disjoint memory states for distinct posterior values and proves the matching lower bound.

The constant-overlap pair has $|\mathcal P_{N-1}|=1$. To realize exactly two distinct overlaps in the ordinary-Petz chart, use positive weights on two distinct radii in $(0,1)$, with equal weights on the two signs at each radius. This gives actual mean zero and faithful conditionals. The squared overlaps are distinct by the strictly monotone chart at the central mean. The products at stage $N-1$ have the form $X_1^k X_2^{N-1-k}$ with $0\le k\le N-1$ and are all distinct. Thus the memory lower and upper bounds both equal $2N$. $\square$

**Corollary 1012.2 (A strict loss from fixing the first and suffix measurements).** In the constant nontrivial overlap case of Theorem 1012.1, any strategy with separate prechosen POVMs on the first copy and on the full suffix has optimal error strictly above (1012.1), even allowing collective measurement within the suffix and arbitrary joint classical decisions. The infimum over such strategies has a strictly positive gap for each fixed prior, overlap and copy number.

*Proof.* The equality argument leading to (1012.3) gives two distinct posterior values after the first measurement. Each must use an optimal suffix measurement. The suffix pure states have squared overlap $X^{N-1}\in(0,1)$, so the same sharp-effect incompatibility applies on their span. For the balanced physical pair with constant flag overlap, a flag-dependent unitary identifies every conditional ordered pure pair with the same canonical pair. Thus each block experiment is a fixed pure-state pair tensor a common flag law. Any local POVM on that block induces a POVM on the pure-pair span by averaging over the common flags. Conversely the flag-controlled identification and a POVM on the span realize such a measurement. This gives the same product-measurement problem on two two-dimensional spans, including the span of the suffix pair. Shared randomness only averages such risks.

For existence of an optimizer on each span represent a POVM by a finite positive trace measure on the compact space of trace-one positive matrices, with barycenter $I$. To obtain this representation push the trace measure of the original POVM forward by its trace-one operator density. All outcome likelihoods are determined by that density, so merging outcomes at the same density preserves risk. Conversely a measure with that barycenter defines a POVM with outcomes its density matrices. The set of these measures is compact in the weak topology because mass is fixed and the barycenter condition is closed. The risk of a pair is the integral against their product measure of the minimum of the two prior-weighted product likelihoods. This integrand is continuous on the compact product, so the infimum is attained. Since equality is impossible, the gap at the minimizer is positive. $\square$

The Bayesian sign-measurement update for repeated fixed pure pairs is the adaptive strategy of Acín, Bagan, Baig, Masanes and Muñoz-Tapia. Here it is applied to the actual flag-dependent ordinary-Petz experiment, with a converse based on the distinct physical overlap products. [Multiple copy 2-state discrimination with individual measurements, arXiv:quant-ph/0410097v2](https://arxiv.org/abs/quant-ph/0410097v2)

## 追加锚（本行以下为增补区）

## 1013. Sharp one-bit approximation for nearby flag overlaps

Use the independent common-flag pure-state experiment of §1012. Let $X$ have the single-copy law of the squared overlap, with $0<L\le X\le U<1$. Write $m=\mathbb EX$, $v=\operatorname{Var}X$, and $R_N^*(\pi)$ for the exact unrestricted Bayes error at prior $\pi$. The approximation below uses the same actual flag law and local quantum states as the unrestricted test.

**Theorem 1013.1 (Uniform relative regret with one bit).** There is a sequential local strategy with two classical states between copies whose error $R_N^{(2)}(\pi)$ satisfies, for every $N\ge1$ and $0<\pi<1$,
$$
1\le \frac{R_N^{(2)}(\pi)}{R_N^*(\pi)}
\le \exp\!\left(C_{L,U}\,4\pi(1-\pi)\,v\right).
\tag{1013.1}
$$
The strategy is exact if $v=0$. Endpoint priors have zero risk.

*Proof.* Given the retained bit and known current prior $p$, set $z=2p-1$, $q=1-z^2$. Use the sign measurement of §1012 on the current flag. For a flag of squared overlap $X$, put $D_X=\sqrt{1-qX}$. After discarding the flag and retaining the sign, the two unnormalized signed likelihood differences are $(z\pm B)/2$ and the probabilities are $(1\pm zA)/2$, where $B=\mathbb E D_X$ and $A=\mathbb E(1/D_X)$. Thus the posterior biases are
$$
b_+=\frac{z+B}{1+zA},\qquad b_-=\frac{z-B}{1-zA}.
$$
They lie on opposite sides of zero since $D_X>|z|$ for every flag. Each is an average of the corresponding signed $D_X$ under the conditional flag law for that sign, so their magnitudes are at least $\sqrt{1-qU}$. For $z\ge0$, $b_+\le B\le-b_-$, since $AB\ge1$. The case $z\le0$ is its sign reversal. The smaller magnitude is
$$
D_*=\frac{|z|+B}{1+|z|A}.
$$
Its sign has the less confident posterior. Randomly reassign part of this sign's output to the other sign, with a reassignment probability independent of the flag. Thinning the less confident sign preserves its bias. The more confident sign's bias varies continuously from its original value to the unconditional bias $z$ as reassignment increases, and crosses the target of the opposite sign and magnitude $D_*$. Here $D_*>|z|$ ensures the target is reached while both output probabilities remain positive. If the magnitudes already agree, no reassignment is needed. The resulting bit has posterior bias exactly $\pm D_*$. The use of a fresh random choice needs only the current local outcomes.

The next posterior parameter is $q'=1-D_*^2$, a deterministic function of $q$ because $|z|=\sqrt{1-q}$. Consequently both values of the incoming bit produce new posteriors of the same magnitude. Merging equal output signs across the two incoming states preserves those posteriors. Starting from $q_0=4\pi(1-\pi)$, the parameter $q_n$ is determined by the copy index alone, and storing the sign suffices to use the correct prior at the next step. The lower magnitude bound gives $q'\le Uq$.

Put $d_0=\sqrt{1-U}>0$. The identity
$$
AB-1=\frac1B\mathbb E\frac{(D_X-B)^2}{D_X}
\le d_0^{-2}\operatorname{Var}(D_X)
$$
follows by expanding the numerator. Since $B-D_* = |z|(AB-1)/(1+|z|A)$, we obtain
$$
qm\le q'\le qm+(1+2d_0^{-2})\operatorname{Var}(D_X)
         \le qm+C_U q^2 v.
\tag{1013.2}
$$
For the first inequality use $D_*\le B$ and $B^2=1-qm-\operatorname{Var}(D_X)$. The last inequality follows from $\sqrt{1-qX}$ being $q/(2d_0)$-Lipschitz on the overlap interval, by the independent-copy formula for variance. Iterating (1013.2) and $q_n\le q_0U^n$ gives
$$
1\le\frac{q_N}{q_0m^N}
\le\exp\left(\frac{C_U q_0 v}{m(1-U)}\right).
$$
Write $g(s)=(1-\sqrt{1-s})/2$. The one-bit error is $g(q_N)$, while the exact error is $\mathbb E g(q_0\prod_{i=1}^N X_i)\ge g(q_0m^N)$ by convexity. The logarithmic derivative $s g'(s)/g(s)$ is bounded on $0<s\le U$ by a constant depending only on $U$. Apply this bound to the ratio of the two $g$ values and note that $m\ge L$. This proves (1013.1). For $v=0$, both stages preserve the exact update of Theorem 1012.1. $\square$

**Proposition 1013.2 (A matching two-copy lower bound).** Fix an interior prior $0<\pi<1$, an overlap $0<x<1$, and weights $w,1-w$ with $0<w<1$. Take two overlap classes $X_1=x-\epsilon$, $X_2=x+\epsilon$ with these weights. At two copies the least relative regret among strategies carrying at most two classical states is $\Theta_{\pi,x,w}(\epsilon^2)$ as $\epsilon\downarrow0$. These laws occur in faithful central balanced ordinary-Petz experiments for every fixed diagonal $0<a<\min(x,1/2)$ and all small $\epsilon>0$.

*Proof.* Theorem 1013.1 gives the upper order. For the lower bound, because the first system is discarded and only one bit remains, the first action on each flag induces a binary POVM with bit outcomes $s$. Let $p_{i,s}$ denote the posterior prior given the first flag $i$ and bit $s$, and let $\bar p_s$ be its conditional mean given only $s$. Allow optimal final decisions. The final flag is independent of the first outcomes and has the same law under both hypotheses. At prior $p$ the optimal remaining error is
$$
V(p)=\mathbb E\frac{1-\sqrt{1-4p(1-p)X}}{2}.
$$
Put $G(t)=\mathbb E(1-\sqrt{1-4Xt^2})/2$ on $[0,1/2]$, so that $V(p)=G(\sqrt{p(1-p)})$. The full excess risk of the first bit measurement followed by optimal final decisions decomposes into
$$
\begin{aligned}
&\mathbb E_{i,s}G\!\left(\sqrt{p_{i,s}(1-p_{i,s})}\right)
  -\mathbb E_i G\!\left(\sqrt{\pi(1-\pi)X_i}\right)\\
&\quad +\mathbb E_s\left[V(\bar p_s)-\mathbb E_{i\mid s}V(p_{i,s})\right].
\end{aligned}
\tag{1013.3}
$$
The second term measures the cost of forgetting the first flag after the bit is set. For small $\epsilon$, all overlaps lie in a fixed compact interval $[L,U]\subset(0,1)$. On the relevant domains $G''(t)\ge2L$ and $-V''(p)\ge2L(1-U)$ by differentiating the square roots. The posterior overlap inequality (1012.3) ensures $\mathbb E_{s\mid i}\sqrt{p_{i,s}(1-p_{i,s})}\ge\sqrt{\pi(1-\pi)X_i}$. Since $G$ is increasing, the first line of (1013.3) is at least
$$
L\mathbb E_{i,s}\left(\sqrt{p_{i,s}(1-p_{i,s})}-\sqrt{\pi(1-\pi)X_i}\right)^2 .
$$
Strong concavity bounds the second line below by $L(1-U)\mathbb E_s\operatorname{Var}(p_{i,s}\mid s)$. Both bounds are nonnegative.

If the lower order failed, there would be a sequence $\epsilon\downarrow0$ of binary POVMs with excess $o(\epsilon^2)$. Compress each flag pair into its two-dimensional span and use canonical pure representatives of overlap $X_i$, chosen continuously in $X_i$. Binary effects lie in the compact interval $0\le E\le I$, so pass to a convergent subsequence of the two first effects. The optimal two-copy risk with these effects is continuous in the outcome likelihoods. One may write the contribution of each bit as the homogeneous Helstrom expression with its two unnormalized probabilities, which is continuous also at a bit of probability zero. The limiting experiment with $X_1=X_2=x$ therefore attains the unrestricted bound. The two equality conditions in (1013.3) imply that both flags have their two possible posterior signs, with the common magnitude prescribed by $\pi(1-\pi)x$. Indeed these two posterior values straddle $\pi$, so each bit has positive conditional probability on each flag in the limit. The forgotten-flag equality aligns the posterior values for each bit across the two flags.

For small $\epsilon$ along the subsequence, all four joint flag-bit probabilities are bounded below and the posteriors stay in an interior compact subinterval of $(0,1)$. The two quadratic bounds give, for each bit $s$,
$$
\sqrt{p_{i,s}(1-p_{i,s})}=\sqrt{\pi(1-\pi)X_i}+o(\epsilon)
\quad(i=1,2),\qquad
p_{1,s}-p_{2,s}=o(\epsilon).
$$
The square-root function of the posterior in this display is Lipschitz on that interior interval. Its two values thus differ by $o(\epsilon)$, contradicting the nonzero first-order difference of $\sqrt{\pi(1-\pi)(x-\epsilon)}$ and $\sqrt{\pi(1-\pi)(x+\epsilon)}$. This proves a positive lower multiple of $\epsilon^2$ for the excess. The unrestricted risk tends to $g(4\pi(1-\pi)x^2)>0$, giving the same order in relative regret.

For the physical realization, the central overlap in (1007.1) decreases continuously from one to $a$ as the flag radius increases from zero to one. Choose the two radii giving $x-\epsilon,x+\epsilon$, split each class into equal opposite flags, and use weights $w,1-w$ for the classes. This fixes the actual mean at zero and keeps all conditionals faithful. The first-step binary POVM can depend on the full flag, including its sign. The two signs of a radius give the same canonical pure pair. Averaging their effective binary effects therefore keeps exactly the two likelihoods for that overlap class. Thus the lower bound applies directly to the physical experiment. $\square$

## 追加锚（本行以下为增补区）

## 1014. One-bit Bayes risk at the weak-overlap endpoint

Use the independent common-flag pure-state model of §1012. Fix a finite law with positive probabilities $w_i$ and coefficients $c_i>0$. For $h\downarrow0$ let the squared overlaps be $X_i(h)=1-hc_i$. The first system and flag are discarded after the first action, with only one classical bit retained. The next flag is visible. Let $R_{2,h}^{\mathrm{bit}}$ be the best two-copy risk in this model at equal prior, and $R_{2,h}^*$ the unrestricted optimum.

**Theorem 1014.1 (Exact weak-signal memory penalty at two copies).** For $s=(s_i)_i\in[0,1]^{\#\{i\}}$ define
$$
\mu(s)=\sum_i w_i s_i,\qquad
d(s)=\sum_i w_i\sqrt{c_i s_i(1-s_i)}.
$$
Then
$$
\begin{aligned}
A_{\rm bit}
 &=\max_s\sum_jw_j\left[
 \sqrt{\mu(s)^2 c_j+d(s)^2}
 +\sqrt{(1-\mu(s))^2 c_j+d(s)^2}\right],\\
A_*&=\sum_{i,j}w_iw_j\sqrt{c_i+c_j},\\
R_{2,h}^{\mathrm{bit}}-R_{2,h}^*
 &=\frac{\sqrt h}{2}(A_*-A_{\rm bit})+o(\sqrt h).
\end{aligned}
\tag{1014.1}
$$
If two of the coefficients differ, then $A_{\rm bit}<A_*$. For constant coefficients the difference vanishes and the bit test is exact. Every such overlap law can be realized by faithful central balanced ordinary-Petz flags for any fixed $0<a\le1/2$ and all sufficiently small $h>0$.

*Proof.* Put the two vectors in a canonical span for each flag. The two density matrices have Bloch vectors $(\pm\sqrt{hc_i},0,\sqrt{1-hc_i})$, by taking normalized real vectors with respective second entries of opposite sign. The first action induces a binary effect $E_i$ for one of the two retained bit values, with $0\le E_i\le I$. Define
$$
\begin{aligned}
\gamma_i(h)&=(1+\sqrt{1-hc_i})/2,\\
\mu_h&=\sum_iw_i[\gamma_i(h)(E_i)_{00}+(1-\gamma_i(h))(E_i)_{11}],\\
d_E&=\sum_i w_i\sqrt{c_i}\operatorname{Re}(E_i)_{01}.
\end{aligned}
$$
Then $\mu_h$ is the first bit probability and its unnormalized signed difference of prior-weighted hypothesis probabilities is $\sqrt h\,d_E$. The other bit has probability $1-\mu_h$ and the opposite signed difference. Conditional on the next flag $j$, optimal final Helstrom decisions therefore give
$$
\frac{1-2R(E,h)}{\sqrt h}
=\sum_jw_j\left[
\sqrt{\mu_h^2 c_j+(1-hc_j)d_E^2}
+\sqrt{(1-\mu_h)^2 c_j+(1-hc_j)d_E^2}\right].
\tag{1014.2}
$$
This expression is continuous through a bit of probability zero. The last flag is independent of the bit under both hypotheses, so its distribution stays $w_j$.

The binary effects range over a fixed compact set. Uniformly there, $\mu_h\to \mu=\sum_i w_i (E_i)_{00}$ and the objective in (1014.2) tends to its value with $\mu_h=\mu$ and $h=0$ inside the roots. Therefore the optimized advantage divided by $\sqrt h$ tends to the maximum of that continuous limit. For a fixed $s_i=(E_i)_{00}$, the two positivity inequalities for $E_i$ and $I-E_i$ give
$$
|(E_i)_{01}|^2\le s_i(E_i)_{11},\qquad
|(E_i)_{01}|^2\le(1-s_i)(1-(E_i)_{11}).
$$
Taking the convex combination with weights $1-s_i,s_i$ gives $|(E_i)_{01}|\le\sqrt{s_i(1-s_i)}$. This value is realized with nonnegative real off diagonal by the projection onto $(\sqrt{s_i},\sqrt{1-s_i})$. Thus $|d_E|\le d(s)$ with equality simultaneously for the projective choices on every flag. The limiting objective is increasing in $|d_E|$, giving the first expression of (1014.1). The unrestricted advantage, word by word, is $\sqrt{1-X_i(h)X_j(h)}$. Division by $\sqrt h$ and the finite average give $A_*$.

For strictness let $d_i$ be the signed coefficient $\sqrt{c_i}\operatorname{Re}(E_i)_{01}$, so that $d_i^2\le c_i s_i(1-s_i)$. Even when the optimization uses signed $d_i$, the triangle inequality applied to the two Euclidean norms bounds the pooled objective above by
$$
\sum_{i,j} w_i w_j
\left[\sqrt{s_i^2c_j+d_i^2}+\sqrt{(1-s_i)^2c_j+d_i^2}\right].
\tag{1014.3}
$$
For $0<s_i<1$, concavity of the square root gives
$$
\sqrt{s_i^2c_j+d_i^2}+\sqrt{(1-s_i)^2c_j+d_i^2}
\le \sqrt{c_j+d_i^2/[s_i(1-s_i)]}
\le \sqrt{c_j+c_i}.
$$
At $s_i=0$ or one the sum equals $\sqrt{c_j}$ and the comparison is strict. With $c_i>0$, equality in both inequalities requires $s_i=1/2$ and $|d_i|=\sqrt{c_i}/2$. Under those conditions, equality in the first Euclidean triangle comparison of (1014.3) requires that all vectors $(\sqrt{c_j}/2,d_i)$ be positively collinear. Their common positive first coordinate forces the same signed $d_i$ for every $i$. This is incompatible with different positive $c_i$. Compact attainment of the limiting maximum proves the strict gap. If all $c_i$ agree, the exact result is Theorem 1012.1.

For the physical construction choose radii giving the overlaps $1-hc_i$ by the central chart (1007.1). Each lies in $(a,1)$ for small $h>0$. Give the opposite flags equal conditional weights at each radius and total weight $w_i$. They are faithful and keep the actual retained mean zero. The two signs of each radius can be mapped by flag-dependent unitaries to the canonical pair used above. Allowing separate first actions for the two signs averages two binary effects in that representation. It leaves the attainable effective binary effects exactly the same. Therefore the exact limiting regret in (1014.1) applies to this physical family. $\square$

**Proposition 1014.2 (Uniform one-bit control as the overlaps approach one).** For overlaps in $[1-\kappa h,1-h]$ with fixed $\kappa\ge1$ and $h\downarrow0$, the scheme of Theorem 1013.1 has relative regret $O_\kappa(\sqrt h)$ uniformly over all copy numbers and interior priors. If $Nh$ is bounded below by a positive constant, this improves to $O_\kappa(h(1+|\log h|))$ with a constant also depending on that lower bound. The order $\sqrt h$ is sharp over copy numbers and priors on every family in Theorem 1014.1 with two different coefficients.

*Proof.* Keep the notation $q,z,D_X,A,B,D_*$ of Theorem 1013.1. The sharper one-step estimate is
$$
q'-qm=\operatorname{Var}(D_X)+(B+D_*)(B-D_*)
\le 3\operatorname{Var}(D_X)
\le\frac{3q^2 v}{4(1-qU)}.
\tag{1014.4}
$$
Indeed $B+D_*\le2B$ and $B-D_*=|z|(AB-1)/(1+|z|A)$. Substitute the identity for $AB-1$ and use $|z|/D_X\le1$. The variance bound follows from the derivative of $\sqrt{1-qX}$. With $U=1-h$ and $q_n\le q_0 U^n$, this gives
$$
\log\frac{q_N}{q_0m^N}
\le\frac{3v}{4m}\sum_{n=0}^{N-1}\frac{q_0 U^n}{1-q_0 U^{n+1}} .
$$
If $Nh\ge t_0>0$, the sum extended to infinity is $O((1+|\log h|)/h)$. For $n+1\le1/h$, use $1-U^{n+1}\ge c(n+1)h$ and the harmonic sum. For the remaining terms the denominator is bounded below by an absolute constant and the geometric sum is $O(1/h)$. The log-risk elasticity $qg'(q)/g(q)=(1+\sqrt{1-q})/(2\sqrt{1-q})$ is bounded on $q\le U^N\le e^{-t_0}$. Since $v=O_\kappa(h^2)$ and $m\to1$, this proves the improved bound.

If $Nh\le1$, the partial sum is $O((1+\log N)/h)$ and the elasticity at $q\le U^N$ is $O(1/\sqrt{Nh})$. The log-risk gap is at most $C_\kappa\sqrt h(1+\log N)/\sqrt N=O_\kappa(\sqrt h)$. Taking $t_0=1$ for the complementary range proves the copy-uniform order. Theorem 1014.1 gives the matching lower order at $N=2$ and equal prior, since the unrestricted risk there tends to $1/2$. Rescaling the small parameter by $\min_i c_i$ places any law in that theorem into the stated interval. $\square$

## 追加锚（本行以下为增补区）

## 1015. Sharp one-bit regret at growing copy counts

Use the visible common-flag pure-state experiment of §1012 with fixed positive probabilities $w_i$ and squared overlaps $X_i=1-hc_i$. The coefficients $c_i>0$ are fixed and at least two are different. The local strategy discards each quantum system and carries at most two classical states between copies, as in §1013. Denote the unrestricted optimal Bayes error by $R_N^*(\pi)$ and the infimum over this local class by $R_N^{\mathrm{bit}}(\pi)$.

**Theorem 1015.1 (Sharp copy and prior scale).** For each $\tau>0$ there are positive constants $C_1,C_2,h_0$, depending only on the flag law and $\tau$, such that for $0<h<h_0$, $Nh\ge\tau$ and every $0<\pi<1$,
$$
 C_1\,4\pi(1-\pi)h\left(1+\log\frac{1}{(2\pi-1)^2+h}\right)
 \le \frac{R_N^{\mathrm{bit}}(\pi)}{R_N^*(\pi)}-1
 \le C_2\,4\pi(1-\pi)h\left(1+\log\frac{1}{(2\pi-1)^2+h}\right).
\tag{1015.1}
$$
The upper bound uses the strategy of Theorem 1013.1. At equal prior this gives order $h\log(1/h)$, including along unbounded $Nh$. For a fixed interior prior different from $1/2$ the order is $h$. Near either endpoint the order is $4\pi(1-\pi)h$. At the endpoints both risks are zero. The same bounds hold on the faithful central ordinary-Petz realization of Theorem 1014.1.

*Proof.* Write $b=2\pi-1$, $q_0=1-b^2$, $\bar c=\mathbb E c_i$, $m=\mathbb E X_i=1-h\bar c$ and $U=\max_i X_i$. The risk at fixed squared overlap $x$ is $g(q_0x)$, where $g(t)=(1-\sqrt{1-t})/2$. In particular
$$
\frac{q_0m^N}{4}\le R_N^*(\pi)\le \frac{q_0m^N}{2}
\tag{1015.2}
$$
by the wordwise formula and rationalization.

For the upper bound, use (1014.4) and $q_n\le q_0 U^n$. The logarithm of the ratio of the strategy's final parameter to $q_0 m^N$ is at most
$$
 \frac{3\operatorname{Var}(X)}{4m}
 \sum_{n=0}^{N-1}\frac{q_0 U^n}{1-q_0U^{n+1}} .
$$
Here $\operatorname{Var}(X)=h^2\operatorname{Var}(c_i)$. When $b^2\le1/2$ and $n+1\le1/h$, the denominator is at least $b^2+C h(n+1)$ with a positive $C$ independent of the prior. Comparison with the integral of $(b^2+Ct)^{-1}$ bounds this initial sum by $C'q_0h^{-1}(1+\log(1/(b^2+h)))$. The remaining denominator is bounded below and the remaining geometric sum is $O(q_0/h)$. If $b^2\ge1/2$, the full sum is at most $2q_0/(1-U)$. The elasticity $t g'(t)/g(t)$ is uniformly bounded on $0<t\le U^N\le e^{-\tau\min_i c_i}$. Apply it to the two risk parameters and use $R_N^*(\pi)\ge g(q_0 m^N)$ by Jensen. Exponentiating proves the upper bound for small $h$.

For the converse fix any two-state strategy. Write the hypothesis as $\Theta\in\{-1,1\}$ with $\mathbb E\Theta=b$. After $n$ copies let $S_n$ be the retained state and $z_n=\mathbb E[\Theta\mid S_n]$ its posterior bias. Set
$$
A_n=1-q_0m^n-\mathbb E z_n^2.
$$
Let $\widetilde z_n$ be the posterior bias when the entire prefix flag word is also retained, and $B_n^2=1-q_0\prod_{j=1}^n X_{I_j}$ the exact squared Helstrom bias for that word. Conditional on the word, the distribution of $S_n$ is the output of a POVM on a pure pair. The posterior overlap inequality (1012.3) therefore gives
$$
\mathbb E[\sqrt{1-\widetilde z_n^2}\mid I_1,\ldots,I_n]\ge\sqrt{1-B_n^2}.
\tag{1015.3}
$$
Jensen implies $\mathbb E[\widetilde z_n^2\mid I_1,\ldots,I_n]\le B_n^2$. Pooling the words yields $A_n\ge0$ and
$$
A_n=\mathbb E(B_n^2-\widetilde z_n^2)+\mathbb E(\widetilde z_n-z_n)^2 .
\tag{1015.4}
$$

Choose a fixed $\lambda>0$ smaller than $\tau/2$ and put $n_0=\lfloor\lambda/h\rfloor$. For $n\le n_0$, the suffix length $k=N-n$ has $kh\ge\tau/2$. If $Y$ is its independent squared overlap product, its optimal risk at bias $z$ is $V_k(z)=F_k(z^2)$ where
$$
F_k(t)=\mathbb E(1-\sqrt{1-Y+Yt})/2.
$$
We have $-F'_k(t)\ge m^k/4$, $F_k$ is convex, and $-V_k''(z)\ge m^k(1-U^k)/2$. These follow by differentiation, using $\mathbb E Y=m^k$ and $Y\le U^k$. The continuation of the given strategy has error at least $\mathbb E V_k(z_n)$, and the unrestricted error is $\mathbb E F_k(B_n^2)$ by multiplication of the word overlaps. Compare $z_n$ first to $\widetilde z_n$ by strong concavity of $V_k$, then compare $\widetilde z_n^2$ to $B_n^2$ by conditional convexity of $F_k$ and (1015.3). This proves, for a uniform positive $c$,
$$
R_N(\pi)-R_N^*(\pi)\ge c\,m^{N-n} A_n,\qquad n\le n_0 .
\tag{1015.5}
$$
Here $R_N(\pi)$ denotes the error of the fixed strategy, and $1-U^k$ is uniformly bounded away from zero on this suffix range.

We will also use a bound on the fourth moment of the prefix bias in the range $b^2\le1/2$. The map $t\mapsto\sqrt{1-t}$ has second derivative at most $-1/4$ on $[0,1)$, and the quadratic tangent bound extends to $t=1$. At $B_n^2$ its derivative is bounded in absolute value uniformly over the prefix words for $n\le n_0$, because $1-B_n^2=q_0\prod_{j\le n}X_{I_j}$ is bounded below. Applying the quadratic tangent bound in (1015.3) gives $\mathbb E(\widetilde z_n^2-B_n^2)^2\le C A_n$. Since $B_n^2\le b^2+Cnh$ and conditional averaging decreases fourth moments, we have
$$
\mathbb E z_n^4\le C\big((b^2+nh)^2+A_n\big),
\qquad
\operatorname{Var}(z_n)=q_0(1-m^n)-A_n .
\tag{1015.6}
$$

For a step from $n$ to $n+1$, write $i$ for the new flag, $t$ for the output state, and $Z=\mathbb E[\Theta\mid S_n,i,t]$. The flag has its common law independently of $S_n$, and $\mathbb E[Z\mid S_n,i]=z_n$. Define
$$
B_{n,i}^2=z_n^2+h c_i(1-z_n^2),
\qquad
M_{n,i}=B_{n,i}^2-\mathbb E[Z^2\mid S_n,i]\ge0 .
$$
The inequality again follows from (1015.3) for the current pure pair with prior determined by $z_n$. Put $e=Z-z_{n+1}$, $V_n=\mathbb E e^2$ and $L_n=\mathbb E M_{n,i}+V_n$. Since $z_{n+1}$ is the mean of $Z$ given $t$,
$$
A_{n+1}=mA_n+L_n .
\tag{1015.7}
$$

Let $z_+,z_-$ be the two possible values of $z_{n+1}$ and $d_n=|z_+-z_-|$. If there is only one state of positive probability, repeat its value. Write $s=z_++z_-$ and $p=z_+z_-$. The two-state identity $z_{n+1}^2=sz_{n+1}-p$, followed by $\mathbb E[Z\mid S_n,i]=z_n$, gives
$$
\mathbb E[Z^2\mid S_n,i]
=sz_n-p+\mathbb E[(2z_{n+1}-s)e+e^2\mid S_n,i].
$$
Multiply by $c_i-\bar c$ and average. The flag is independent of $S_n$, so the affine term vanishes. The remaining covariance of $B_{n,i}^2$ is $h\operatorname{Var}(c_i)\mathbb E(1-z_n^2)$. As $|2z_{n+1}-s|=d_n$, it follows that
$$
h\operatorname{Var}(c_i)\mathbb E(1-z_n^2)
\le C(L_n+d_n\sqrt{L_n}) .
\tag{1015.8}
$$
The constant uses the maximum of $|c_i-\bar c|$. For $n<n_0$ we have $\mathbb E(1-z_n^2)\ge q_0 m^n\ge c'q_0$. Also $d_n\le2$, so (1015.8) implies $L_n\ge c''q_0^2h^2$. Use (1015.7) and (1015.5) at $n_0$, then divide by the upper bound on $R_N^*$ in (1015.2). This gives relative regret at least a positive multiple of $q_0 h$ and proves the lower bound when $b^2\ge1/2$.

For the logarithmic improvement assume $b^2\le1/2$, so $q_0\ge1/2$. We may suppose the relative regret is at most $h(1+\log(1/h))$. Otherwise the bound in (1015.1) follows immediately. Equations (1015.2) and (1015.5) then give $A_n\le C h(1+\log(1/h))$ throughout the prefix range. For $n\ge h^{-3/4}$ this is $o((nh)^2)$ uniformly. If also $nh\ge b^2$, (1015.6) gives $\operatorname{Var}(z_n)\ge c nh$ and $\mathbb E(z_n-b)^4\le C(nh)^2$. For any two-valued real random variable of positive variance, the squared distance between its two values is at most four times its centered fourth moment divided by its variance. Indeed with centered values $r,-t$ it is $(r+t)^2\le4(r^2-rt+t^2)$, and the latter quadratic equals the centered moment ratio. Thus $d_n^2\le Cnh$ whenever $n+1$ is in this prefix range with both restrictions. In (1015.8) this gives
$$
L_n\ge c\,\frac{h^2}{nh}
$$
throughout the corresponding range of steps. To see this, either the term $C L_n$ is already at least half the left side, or one can square the bound from $C d_n\sqrt{L_n}$.

The sum over $\lceil\max(h^{-3/4},b^2/h)\rceil\le n<n_0$ therefore adds a harmonic lower bound to the scale $h$ already proved. Equation (1015.7) discounts these terms by at most a fixed factor since $m^{n_0}$ is bounded below. Equations (1015.5) and (1015.2) preserve the resulting scale in relative error. More explicitly, the harmonic sum from this range plus one is bounded below by
$$
c_\lambda\big(1+\log(1/(b^2+h))\big).
$$
If $b^2$ is bounded away from zero, the added one suffices. Otherwise the sum is at least the positive part of $\log(\lambda/[C\max(h^{1/4},b^2)])$, and $\log(1/\max(h^{1/4},b^2))\ge \frac14\log(1/(b^2+h))$. This proves (1015.1) uniformly for every strategy. Any shared randomness chosen before sampling only averages such risks, so it cannot improve the lower bound.

The physical realization is the common flag law with two opposite signs at each chosen radius from Theorem 1014.1. Local actions may depend on the sign as well as the radius. The proof conditions on the actual flag, so the calculation of $\operatorname{Var}(c_i)$ is unchanged by adding the two signs at each radius. $\square$

## 追加锚（本行以下为增补区）

## 1016. Exact leading coefficient for one-bit regret at equal prior

Use the common-flag pure-state experiment from §1015. Let $\mu=\mathbb E c_i$, $v=\operatorname{Var}(c_i)$, $m=1-h\mu$, and $g(t)=(1-\sqrt{1-t})/2$. The flag law and its positive coefficients are fixed, with $v>0$.

**Theorem 1016.1 (Exact equal-prior regret).** For every $\tau>0$, uniformly in integers $N$ with $Nh\ge\tau$, as $h\downarrow0$,
$$
 \frac{R_N^{\mathrm{bit}}(1/2)}{R_N^*(1/2)}-1
 =
 \frac{v}{4\mu}\frac{m^N g'(m^N)}{g(m^N)}\,h\log(1/h)
 +o(h\log(1/h)).
\tag{1016.1}
$$
A strategy that retains the sign of each conditional Helstrom measurement attains the coefficient. If $Nh\to T\in(0,\infty]$, the factor multiplying $v/(4\mu)$ in the limit is
$$
 \frac{1+\sqrt{1-e^{-\mu T}}}{2\sqrt{1-e^{-\mu T}}},
$$
with value $1$ at $T=\infty$. This also holds on the faithful central ordinary-Petz realization of Theorem 1014.1.

*Proof.* Write $H=\log(1/h)$, $a=\lceil H^4\rceil$, $b=\lfloor 1/(hH)\rfloor$, and $U=\max_i(1-hc_i)$. Constants in bounds below can depend on $\tau$ and the flag law. For any product $Y_k$ of $k$ independent squared overlaps, we have
$$
 \operatorname{Var}(Y_k)
 =(\mathbb E X_i^2)^k-m^{2k}
 \le k h^2 v (Um)^{k-1}.
\tag{1016.2}
$$
For $k\ge1$ this follows by factoring the difference of powers, since $\mathbb E X_i^2\le Um$ and $m^2\le Um$. In particular $\operatorname{Var}(Y_k)/m^k=O(h)$ uniformly in $k\ge1$, using $U^{k-1}\le e^{-h(k-1)\min_i c_i}$. Also $\operatorname{Var}(Y_k)\le k h^2v$. Taylor's theorem on $[0,U^N]$ gives $R_N^*(1/2)=g(m^N)+O(hm^N)$, since $U^N$ is uniformly bounded away from $1$.

At each step measure the pure pair by the Helstrom measurement for the incoming posterior and the visible flag. Retain its raw sign and use the final sign for the decision. Let $q_n=1-z_n^2$ be deterministic, with $q_0=1$. If the retained biases are $\pm\sqrt{1-q_n}$ with equal probabilities, the conditional new biases for flag $i$ are $\pm\sqrt{1-q_nX_i}$, with the probabilities determined by the incoming posterior mean. Averaging over the incoming sign makes the new sign equiprobable for every flag, so after forgetting the flag the new biases are $\pm\mathbb E\sqrt{1-q_nX_i}$. The same argument applies at $n=0$ with incoming bias zero. This proves the recursion $q_{n+1}=mq_n+\operatorname{Var}(\sqrt{1-q_nX_i})$. We have $m^n\le q_n\le U^n$. Put $r_n=\operatorname{Var}(\sqrt{1-q_nX_i})/(mq_n)$. The pairwise formula for variance gives
$$
 r_n=\frac{h^2q_n}{2m}\sum_{i,j}w_iw_j
 \frac{(c_i-c_j)^2}{(\sqrt{1-q_nX_i}+\sqrt{1-q_nX_j})^2}
 \le \frac{C h^2 U^n}{1-U^{n+1}} .
\tag{1016.3}
$$
Thus $\sum_{n\ge0}r_n=O(hH)$ and $q_n/m^n=1+O(hH)$ uniformly in $n$. On $a\le n<b$, this implies $1-q_nX_i=(1+o(1))\mu nh$ uniformly, since $nh\le1/H$ and $H/n\to0$ there. Equation (1016.3) yields $r_n=(1+o(1))h v/(4\mu n)$. Outside that range the bound in (1016.3) sums to $O(h\log H)$, by a harmonic comparison up to $\lfloor1/h\rfloor$ and a geometric comparison thereafter. The sum of $1/n$ over $a\le n<b$ is $H+O(\log H)$. Since $\sup_n r_n=O(h)$, summing $\log(1+r_n)$ gives
$$
 \log(q_N/m^N)=\frac{v}{4\mu}hH+o(hH).
$$
The strategy's error is $g(q_N)$. Both $q_N$ and $m^N$ lie in $[0,U^N]$. Taylor's theorem and $g(m^N)\ge m^N/4$ give the upper bound in (1016.1), uniformly in $N$.

For the converse we use $A_n,L_n,B_n,\widetilde z_n$ from §1015, with equal prior. It suffices to consider deterministic protocols whose relative regret is at most a fixed sufficiently large multiple of $hH$, by the upper bound. Randomization independent of the hypotheses before sampling averages the risks of deterministic protocols. The protocols may use arbitrary randomized local measurements and two-state transitions. Fix a sufficiently small $\lambda>0$ with $\lambda<\tau/2$ and let $J=\lfloor\lambda/h\rfloor$. By (1015.2), (1015.5) and (1015.7),
$$
 \sup_{n\le J} A_n=O(hH), \qquad \sum_{n<J} L_n=O(hH).
\tag{1016.4}
$$
The sum bound follows from $A_J=\sum_{n<J}m^{J-1-n}L_n$ and the positive lower bound for $m^J$.

Write $V_n=\mathbb E z_n^2=1-m^n-A_n$. For $a\le n\le J$, $V_n$ is comparable to $nh$ by (1016.4). The quantitative concavity argument in (1015.6) gives $\mathbb E(\widetilde z_n^2-B_n^2)^2\le C A_n$. In fact the tangent inequality for $\sqrt{1-t}$ with curvature at most $-1/4$, centered at $B_n^2$, bounds this square by a constant times $\mathbb E(B_n^2-\widetilde z_n^2)$ because $1-B_n^2$ is uniformly bounded below. Also $\mathbb E(z_n^2-\widetilde z_n^2)^2\le4\mathbb E(z_n-\widetilde z_n)^2\le4 A_n$. Applying (1016.2) to $B_n^2=1-Y_n$ now gives
$$
 \operatorname{Var}(z_n^2)\le C(A_n+n h^2).
\tag{1016.5}
$$

Each $z_n$ in this range has two values because $V_n>0$. Denote their sum by $s_n$ and their distance by $D_n$. Its mean is zero, so $D_n^2=4V_n+s_n^2$ and $\operatorname{Var}(z_n^2)=s_n^2 V_n$ by the affine identity for $z_n^2$. It follows that $s_n^2\le C(H/n+h)$ and $D_n^2\le C(nh+H/n+h)$. By choosing $\lambda$ small and $h$ sufficiently small, both values of $z_n$ lie in $[-1/2,1/2]$ for $a\le n\le J$. Indeed $V_n\le 1-m^n\le\mu nh$ and the bound for $s_n$ tends to zero uniformly in this range. At $J$ we have $s_J=O(\sqrt{hH})$.

Let $f(x)=\sqrt{1-x^2}$ and let $\ell_n$ be the affine function interpolating $f$ at the two values of $z_n$. Denote its slope by $K_n$. Rationalizing the difference of the two square roots shows
$$
 K_n=-\frac{s_n}{f(z_{n,+})+f(z_{n,-})}.
\tag{1016.6}
$$
We next control the changes in $K_n$ going backward from $J$ to $a$.

For $a\le n<J$ use $x=z_n$, $y=z_{n+1}$, $Z$ the refined next posterior conditional on the old state, flag and new state, and $e=Z-y$. Then $\mathbb E[Z\mid x,i]=x$, $\mathbb E[e\mid y]=0$, and $\mathbb E e^2\le L_n$ by (1015.7). The local quantum affinity inequality (1015.3) and concavity of $\sqrt{1-t}$ give, for each old state and flag,
$$
 0\le \mathbb E[f(Z)\mid x,i]-\sqrt{X_i}\,f(x)
 \le \sqrt{(1-x^2)X_i+M_{n,i}}-\sqrt{(1-x^2)X_i}
 \le C M_{n,i}.
\tag{1016.7}
$$
The last bound uses $|x|\le1/2$ and $X_i$ close to $1$. For $|y|\le1/2$ and $Z\in[-1,1]$ we have $f(Z)=f(y)+f'(y)e+O(e^2)$ uniformly. To obtain the uniform remainder one can use the bounded second derivative when $|e|\le1/4$ and boundedness of $f$ and $f'(y)$ otherwise. Also $|K_{n+1}-f'(y)|\le C D_{n+1}$ by the mean-value theorem. With $\alpha=\mathbb E\sqrt{X_i}$, independence of the new flag and $\mathbb E[Z\mid x]=x$ therefore give
$$
 \ell_{n+1}(x)-\alpha\ell_n(x)
 =\mathbb E[(K_{n+1}-f'(y))e\mid x]+\mathcal E_n(x),
 \qquad
 |\mathcal E_n(x)|\le C\mathbb E[M_{n,i}+e^2\mid x].
\tag{1016.8}
$$
Here $\ell_{n+1}$ is affine and $\ell_{n+1}(y)=f(y)$. Multiply (1016.8) by $x$ and average. The left side is $V_n(K_{n+1}-\alpha K_n)$. In the first term on the right, subtract $y$ from the factor $x$ using $\mathbb E[e\mid y]=0$. Since $\mathbb E(Z-x)^2\le h\mu$ by the definition of $M_{n,i}$, we have $\mathbb E(x-y)^2\le 2h\mu+2L_n$. With $|x|\le D_n$ and Cauchy–Schwarz this proves
$$
 V_n|K_{n+1}-\alpha K_n|
 \le C(D_n+D_{n+1})(L_n+\sqrt{hL_n}).
\tag{1016.9}
$$

By (1016.6) and $D_n^2=4V_n+s_n^2$, the right side of (1016.9) divided by $V_n$ is bounded by $\epsilon_n(\sqrt{nh}+|K_n|+|K_{n+1}|)$, with $\epsilon_n=C(L_n+\sqrt{hL_n})/(nh)$. Using (1016.4) and Cauchy–Schwarz,
$$
 \sum_{n=a}^{J-1}\epsilon_n
 \le C\left(\frac{H}{a}+\sqrt{\frac{H}{a-1}}\right)=o(1),
 \qquad
 \sum_{n=a}^{J-1}\epsilon_n\sqrt{nh}
 \le C\left(\frac{hH}{\sqrt{ah}}+\sqrt{hH}\sqrt{\sum_{n=a}^{J-1}n^{-1}}\right)
 =O(\sqrt{h}H).
\tag{1016.10}
$$
Since $\alpha=1-O(h)$, (1016.9) implies
$$
 |K_n|\le [1+C(h+\epsilon_n)]|K_{n+1}|+C\epsilon_n\sqrt{nh}
$$
for sufficiently small $h$. The product of the bracketed terms is bounded using (1016.10) and $Jh\le\lambda$. Iterating backward and using $|K_J|=O(\sqrt{hH})$ yields $\sup_{a\le n\le J}|K_n|=O(\sqrt h H)$. By (1016.6), $s_n^2=O(hH^2)=o(nh)$ uniformly. Consequently
$$
 D_{n+1}^2=(1+o(1))4\mu nh,\qquad a\le n<b.
\tag{1016.11}
$$
This uses $V_{n+1}=1-m^{n+1}-A_{n+1}$, $n\ge a$ and $nh\le1/H$.

For the one-step covariance from (1015.8), keep the Cauchy–Schwarz constant of the linear term. Writing $e=Z-y$ as above and using $|2y-s_{n+1}|=D_{n+1}$ gives
$$
 h v\,\mathbb E(1-x^2)
 \le \sqrt v\,D_{n+1}\sqrt{L_n}+ C L_n.
\tag{1016.12}
$$
The constant in the linear term is $\sqrt{\mathbb E(c_i-\mu)^2}=\sqrt v$. The terms containing $M_{n,i}$ and $e^2$ are bounded by $\max_i|c_i-\mu|\,L_n$. On $a\le n<b$ the left side is $(1+o(1))hv$. If $L_n\ge h/H$, $L_n$ exceeds $h v/(4\mu n)$ for all sufficiently small $h$. Otherwise the last term in (1016.12) is $o(h)$. After squaring and using (1016.11), in both cases $L_n\ge(1-o(1))h v/(4\mu n)$ uniformly. Summing in (1015.7) gives
$$
 A_b\ge(1-o(1))\frac{v}{4\mu}hH
\tag{1016.13}
$$
because $m^b=1-o(1)$.

Finally use the suffix from (1015.5) at $n=b$ with $k=N-b$, $t_0=1-m^b$ and $F_k(t)=\mathbb E g((1-t)Y_k)$. Conditional on the retained state any continuation has error at least $\mathbb E F_k(z_b^2)\ge F_k(t_0-A_b)$ by Jensen. The unrestricted error equals $\mathbb E F_k(B_b^2)\le F_k(t_0)+C m^k b h^2$, by Taylor's theorem, (1016.2), and $\sup_{t\in[0,1]} |F_k''(t)|\le C m^k$. The constants are uniform since $kh\ge\tau/2$. Convexity now yields
$$
 R_N(1/2)-R_N^*(1/2)
 \ge -F_k'(t_0) A_b - C m^k b h^2.
$$
Taylor's theorem for $y\mapsto y\,g'(m^b y)$ on $[0,U^k]$ and (1016.2) give $-F_k'(t_0)=m^k(g'(m^N)+O(h))$. As $m^b=1-o(1)$ and $bh^2=o(hH)$, division by $R_N^*(1/2)=g(m^N)+O(hm^N)$ proves the lower bound in (1016.1). The physical realization follows from §1014 by conditioning on the flag including its sign. $\square$

## 追加锚（本行以下为增补区）

## 1017. The exact coefficient for priors approaching one half

**Theorem 1017.1 (Shrinking prior imbalance).** In the experiment of Theorem 1016.1, let $\beta=2\pi-1$ tend to zero with $h$, put $q_0=1-\beta^2$ and let $L=\log(1/(\beta^2+h))$. For every $\tau>0$, uniformly in $Nh\ge\tau$ as $(h,\beta)\to(0,0)$,
$$
 \frac{R_N^{\mathrm{bit}}(\pi)}{R_N^*(\pi)}-1
 =\frac{v}{4\mu}\frac{q_0m^N g'(q_0m^N)}{g(q_0m^N)}hL+o(hL).
\tag{1017.1}
$$
The assertion holds on the same faithful central ordinary-Petz realization.

*Proof.* By symmetry we may take $\beta\ge0$. At each step use the conditional Helstrom measurement and first pool its sign over the old state and flag. If the old posterior magnitudes are $z=\sqrt{1-q_n}$, write $D_i=\sqrt{1-q_nX_i}$, $B=\mathbb E D_i$, and $A=\mathbb E(1/D_i)$. The old posterior mean is $\beta$. Conditional on an old bias $x$ and flag $i$, the probability of the positive output is $(1+x/D_i)/2$ and its joint first moment with the hypothesis sign is $(x+D_i)/2$. Thus the two pooled signs have probabilities $(1\pm\beta A)/2$ and posterior biases $(\beta\pm B)/(1\pm\beta A)$. This applies initially with the single bias $\beta$.

By $BA\ge1$ the positive bias $u=(\beta+B)/(1+\beta A)$ is the smaller magnitude. We have $u\ge\min_i D_i\ge\beta$ since $B\ge\min_i D_i$ and $A\min_i D_i\le1$. In fact $u>\beta$ for $h>0$ and $\beta<1$. Move a suitable random fraction of the positive outputs to the negative bin. The positive bias remains $u$ and the negative bias increases continuously from $(\beta-B)/(1-\beta A)$ toward $\beta$, so the fraction can be chosen to make the latter $-u$. Retain the resulting bin as the memory. The exact update is
$$
 q_{n+1}=mq_n+\operatorname{Var}(D_i)+(B+u)\frac{\beta(BA-1)}{1+\beta A}.
\tag{1017.2}
$$
Here $q_{n+1}\le U q_n$. With independent flags $i,j$,
$$
 BA-1=\tfrac12\mathbb E\frac{(D_i-D_j)^2}{D_iD_j}
 \le\frac{C h^2 q_n^2}{(1-q_nU)^2},
 \qquad B+u\le C\sqrt{1-q_nU}.
$$
The latter bound follows from the fixed ratio of the largest and smallest $c_i$. The extra term in (1017.2), divided by $mq_n$, is therefore at most $C\beta h^2 q_0 U^n/(1-q_0U^{n+1})^{3/2}$. Up to $n=\lfloor1/h\rfloor$ the denominator before raising to the power $3/2$ is bounded below by a constant times $\beta^2+h(n+1)$. Integral comparison bounds the sum there by $C h\beta/\sqrt{\beta^2+h}$, and the geometric tail is $O(\beta h)$. Thus the extra term contributes $O(h)=o(hL)$.

Put $H=\log(1/h)$, $a=\max(\lceil H^4\rceil,\lceil\beta^2L/h\rceil)$, and $b=\lfloor1/(hL)\rfloor$. The sum of $1/n$ over $a\le n<b$ is $L+o(L)$. Indeed, when $a=\lceil H^4\rceil$ we have $L=H+O(\log H)$. In the other case $\beta^2/h\to\infty$ and $\log(1/(ha))=L-\log L+o(1)$. In both cases $b/a\to\infty$. Equation (1016.3), with upper bound $C h^2 q_0 U^n/(1-q_0U^{n+1})$, gives total variance contribution $O(hL)$ to the normalized recursion. Its part for $n<a$ is $O(h\log H)$ in the first cutoff case and $O(h\log L)$ in the second, by summing the reciprocal of $\beta^2+h(n+1)$. The part for $n\ge b$ is $O(h\log L)$ by harmonic and geometric comparisons. On $a\le n<b$, $q_n=q_0m^n(1+O(hL))$ and $1-q_nX_i=(1+o(1))\mu nh$ uniformly since $\beta^2/(nh)\le1/L$ and $n\ge H^4$. The variance contribution is $(1+o(1))h v/(4\mu n)$ there. Summing the logarithmic recursion gives $\log(q_N/(q_0m^N))=hLv/(4\mu)+o(hL)$. As in §1016, Taylor's theorem on $[0,U^N]$ gives $R_N^*(\pi)=g(q_0m^N)+O(hm^N)$ and converts the protocol's parameter to the upper bound in (1017.1).

For the converse use (1015.5) and (1015.7) to obtain (1016.4) with $L$ in place of $H$ for any protocol with relative regret $O(hL)$. Now let $V_n=\operatorname{Var}(z_n)=q_0(1-m^n)-A_n$. Let $s_n$ denote the sum of the two uncentered posterior biases. Then $\operatorname{Var}(z_n^2)=s_n^2 V_n$ and $D_n^2=4V_n+(s_n-2\beta)^2$. The proof of (1016.5) using $B_n^2=1-q_0Y_n$ is unchanged. Thus $s_n^2\le C(L/n+h)$ on $a\le n\le J$ and $s_J=O(\sqrt{hL})$. We may still use the compact interval $[-1/2,1/2]$ for $x,y$ by taking $\lambda$ small, since $\beta\to0$.

In the proof of (1016.9) multiply (1016.8) by $x-\beta$ and use $\mathbb E[e\mid y]=0$ to subtract $y-\beta$ in the covariance. The resulting bound (1016.9) holds with the centered variance $V_n$. Since $\beta^2\le nh/L$ for $n\ge a$, we again have $D_n+D_{n+1}\le C(\sqrt{nh}+|K_n|+|K_{n+1}|)$. The backward recurrence and (1016.10) now give $\sup |K_n|=O(\sqrt{hLH})$. In detail the sum of the $\epsilon_n$ is $O(L/a+\sqrt{L/a})$ and the weighted sum is $O(\sqrt{hLH})$, using $\sum_{n=a}^{J-1}1/n=O(H)$. By (1016.6) and the lower bound on $a$, $(s_n-2\beta)^2=o(nh)$. Hence (1016.11) holds on the new harmonic range. The sharp covariance (1016.12) gives the same bound $(1-o(1))h v/(4\mu n)$, using the split at $L_n=h/H$. Equation (1015.7) yields $A_b\ge(1-o(1))hLv/(4\mu)$.

Use the same suffix Jensen argument with $t_0=1-q_0m^b$. The derivative is $-F'_k(t_0)=m^k(g'(q_0m^N)+O(h))$ and the prefix Taylor error divided by $m^k$ is $O(bh^2)=O(h/L)$. Since $m^b\to1$ and $q_0\to1$, this gives the lower bound in (1017.1). The proof conditions on the actual visible flag and so applies to the realization in §1014. $\square$

## 追加锚（本行以下为增补区）

## 1018. A finite witness reduction for common environmental blocks

All spaces are finite dimensional. Let $\mathcal H_R$ be the retained space and let $\mathcal H_E=\bigoplus_{j\in J}\mathcal H_j$. Suppose the actual joint source and reference are $\rho=\bigoplus_j A_j$ and $\sigma=\bigoplus_j B_j$, with $A_j,B_j\ge0$ and $\operatorname{supp}A_j\subseteq\operatorname{supp}B_j$. Their traces separately sum to one. Their conditional retained states, weights, likelihood ratios and within-block coherences may vary. Write $P=\operatorname{Tr}_E\rho$, $Q=\operatorname{Tr}_E\sigma$, $r=\operatorname{rank}P$, $d=\operatorname{rank}Q$, and $l=r^2+d^2$. Let $\Delta=D(\rho\Vert\sigma)-D(P\Vert Q)$ and use the full trace norm $e=\|\rho-Y\|_1$ for the ordinary Petz return $Y$. Zero reference blocks may be deleted.

**Theorem 1018.1 (Finite witness and exact experiment decomposition).** The retained pair, including its spectra and supports, can be fixed exactly in each of the following statements.

1. If $\Delta>0$, there is a physical pair on a direct sum of at most $l$ of the original environment blocks with score at least $e^2/\Delta$. Each surviving source and reference block is multiplied by the same nonnegative scalar. If the original loss must also be kept exactly, at most $l+1$ blocks suffice with contrast at least $e$.
2. For either version the original experiment on the source, reference and actual return admits an exact reversible realization with a common classical selector. The selector law is the same for all three states, and conditional on a selector value the experiment has at most the corresponding number of blocks. From the original states to the realization and back, the channels act only on the environment. The ordinary return is recomputed on the realized experiment.
3. For every integer $m\ge1$, there is a physical pair on at most $l+2m$ original blocks which preserves $\Delta$ and $e$ exactly. Its one-copy optimal Bayes error for testing the source against its actual ordinary return differs from that of the original experiment by at most $e/(4m)$ simultaneously for all priors.

If $\dim\mathcal H_j\le k$ for all $j$, the environment dimension of a selected pair is at most $k$ times the corresponding block count. For a retained qubit and one-dimensional environment blocks, the first statement gives a reduction to eight flags, or nine with fixed loss. Assertion 2 bounds the number of blocks conditional on the selector. The total physical output dimension there includes the selector.

*Proof.* Put $P_j=\operatorname{Tr}_j A_j$, $Q_j=\operatorname{Tr}_j B_j$, $L=Q^{-1/2}P Q^{-1/2}$ on $\operatorname{supp}Q$, and $Y_j=\sqrt{B_j}(L\otimes I_j)\sqrt{B_j}$. Set
$$
 h_j=\|A_j-Y_j\|_1,\qquad
 b_j=\operatorname{Tr}A_j(\log A_j-\log B_j)
$$
with the usual supported logarithms. Consider the set of weights
$$
 \mathcal W=\{w\ge0:\ \sum_j w_jP_j=P,\ \sum_j w_jQ_j=Q\}.
\tag{1018.1}
$$
It contains the original weight vector $\mathbf 1$. It is compact since $\operatorname{Tr}B_j>0$ on each remaining block and $\sum_j w_j\operatorname{Tr}B_j=1$. Positivity implies $P_j$ and $Q_j$ are supported on the actual respective retained supports. Each weight vector therefore defines a physical pair with the two specified marginals and with recomputed return $\bigoplus_j w_jY_j$. Its contrast is $e(w)=\sum_j w_jh_j$ and its loss is $\Delta(w)=\sum_j w_jb_j-D(P\Vert Q)$. For the latter identity the logarithm of $w_j$ cancels at every positive weight, and a zero block contributes zero.

Every vertex of (1018.1) uses at most $l$ blocks. Indeed a real linear dependence among the active columns $(P_j,Q_j)$ gives displacements of both signs that preserve all the constraints while keeping the active weights positive. The column space is contained in the direct sum of the two supported Hermitian spaces of dimensions $r^2,d^2$. Adding $s$ scalar affine equalities raises the vertex bound by at most $s$. In particular the original loss can be imposed with one scalar equality.

Express $\mathbf1$ as a convex combination $\sum_v\alpha_v w^{(v)}$ of vertices of the chosen set, where all $\alpha_v>0$. If $\Delta_v=\Delta(w^{(v)})=0$, equality in relative-entropy data processing for the partial trace gives $e_v=e(w^{(v)})=0$. On the remaining vertices, Cauchy–Schwarz gives
$$
 e^2\le \Delta\sum_{\Delta_v>0}\alpha_v e_v^2/\Delta_v.
\tag{1018.2}
$$
The sum of their weights is at most one. Some vertex of positive loss thus has score at least the original score. On the fixed-loss slice all vertex losses are $\Delta$, and one has $e_v\ge e$ by averaging.

For each original block $j$, map its environment isometrically into the copy indexed by $(v,j)$ with probability $\alpha_v w_j^{(v)}$. The probabilities sum to one. Kraus operators are the corresponding inclusions composed with the original block projection and multiplied by $\sqrt{\alpha_v w_j^{(v)}}$. The reverse channel merges the copies isometrically into their original blocks and sums over $v$. These channels are CPTP and their composition is the identity on the original block-diagonal algebra. They send the original source and reference to $\bigoplus_v\alpha_v\rho_v,\bigoplus_v\alpha_v\sigma_v$. The retained marginals of each normalized pair are $P,Q$. The common factor $\alpha_v$ carries through the actual ordinary Petz formula, so the realized return is $\bigoplus_v\alpha_vY_v$. The same forward and reverse maps transport all three states. At every copy number their tensor powers give exact equality of achievable collective decision risks on the original and realized experiments. Conditional on the selector word the test is over the corresponding product of vertex pairs.

For the last assertion let $R_w(\pi)$ denote the single-copy Helstrom error at prior $\pi$ for the source and the recomputed return. It equals
$$
 R_w(\pi)=\tfrac12\left(1-\sum_jw_j\|\pi A_j-(1-\pi)Y_j\|_1\right).
$$
At each fixed prior this is affine in the weights. Write $G_w(\pi)=\min(\pi,1-\pi)-R_w(\pi)$. It is nonnegative, vanishes at both endpoints, and is convex on each half of the prior interval because optimal Bayes error is concave. These properties make it nondecreasing on the left half and nonincreasing on the right. Its value at the center is $e(w)/4$. When $e>0$, choose knots on each half where $G_{\mathbf1}$ attains the successive levels $j e/(4m)$ for $1\le j<m$, and include the center. Continuity and monotonicity give ordered knots. On the fixed-loss slice impose the equalities for $R_w$ at all these $2m-1$ knots. A vertex uses at most $l+2m$ blocks. Between adjacent knots, the two monotone gains lie between the same levels, so their difference is at most $e/(4m)$. The same argument applies at the ends by including $0,1$ as known zero levels. If $e=0$, imposing the center alone gives $G_w=0$ at every prior and the required block count follows. $\square$

**Proposition 1018.2 (Coherence required to avoid a finite block witness).** Suppose only the reference is block diagonal in the given partition and the source is supported on the reference. Let $\rho_0$ be the source pinched in those environment blocks and let $\chi=D(\rho\Vert\rho_0)$. Its retained marginal is still $P$, the ordinary return is the same $Y$, and the pinched loss is $\Delta-\chi$. For $0\le\chi<\Delta$ the pinched score is at least
$$
 \frac{(\|\rho-Y\|_1-\sqrt{2\chi})_+^2}{\Delta-\chi}.
\tag{1018.3}
$$
Fix $\eta>0$ and put $\theta=\chi/\Delta$ at positive loss. A score above $6+\eta$ has a physical block witness of score above $6+\eta/2$ using at most $l$ original blocks whenever
$$
 \sqrt{2\theta}+\sqrt{(6+\eta/2)(1-\theta)}\le\sqrt{6+\eta}.
\tag{1018.4}
$$
The allowed $\theta$ include neighborhoods of both $0$ and $1$. If $\eta\ge4$, (1018.4) holds throughout $[0,1]$ by Cauchy–Schwarz. Both actual retained marginals carry through the pinching and the witness reduction.

*Proof.* The logarithms of $\rho_0$ and $\sigma$ are block diagonal. The corresponding trace terms in the entropy at $\rho$ can be evaluated at $\rho_0$, giving the Pythagorean identity $D(\rho\Vert\sigma)=D(\rho_0\Vert\sigma)+\chi$. Positivity ensures $\operatorname{supp}\rho\subseteq\operatorname{supp}\rho_0$. Pinsker's inequality gives $\|\rho-\rho_0\|_1\le\sqrt{2\chi}$. The trace triangle inequality proves (1018.3). The strict score and (1018.4) give $\|
ho_0-Y\|_1>\sqrt{(6+\eta/2)(\Delta-\chi)}$. A positive pinched residual rules out zero pinched loss by equality in data processing. Theorem 1018.1 then gives the smaller witness. $\square$

Theorem 1018.1 extends the finite selection in §996 to correlated conditional sources and to simultaneous preservation of two distinct retained marginals. The bound on the selected branch concerns the existence of a smaller physical witness. A deterministic bounded-dimension CPTP map on the original data must also account for the selector in assertion 2. The exact carrier-width and total-dimension distinctions in §§528–533 apply to that question.

## 追加锚（本行以下为增补区）

## 1019. Countable block witnesses and finite selector erasure

Keep the notation of §1018, allowing the environment to be a countable direct sum of finite-dimensional blocks. The retained space is finite dimensional, and the normal source and reference have finite joint relative entropy. Write $l=\operatorname{rank}(P)^2+\operatorname{rank}(Q)^2$. The ordinary return $Y$ is defined by the supported reference root and the actual retained marginal as in §1018.

**Theorem 1019.1 (Countable exact refinement).** Every assertion of Theorem 1018.1 holds with a countable common selector. Each conditional experiment uses at most $l$ original blocks, at most $l+1$ if the loss is prescribed, and at most $l+2m$ when matching the loss and the prior knots of that theorem.

*Proof.* Set $\beta_j=\operatorname{Tr}B_j>0$ after deleting zero reference blocks, and use the moment vector $x_j=(P_j,Q_j)/\beta_j$, with any specified scalar moments of §1018 appended in the same normalization. These have finite absolute expectation under $\beta$. For the entropy coordinate, put $\alpha_j=\operatorname{Tr}A_j$. Its unnormalized block contribution is
$$
 b_j=\alpha_j D(A_j/\alpha_j\Vert B_j/\beta_j)+\alpha_j\log(\alpha_j/\beta_j)
$$
when $\alpha_j>0$, and zero otherwise. The negative part is bounded by $\beta_j/\mathrm e$ by $s\log s\ge-1/\mathrm e$. Finite joint relative entropy and the direct-sum entropy formula therefore give absolute summability.

For a countably supported probability with finite moment expectation in a real affine space, the mean lies in the closed convex hull of its positively weighted points by separation. It lies in the relative interior of that hull. Any supporting hyperplane through the mean within the affine hull would give a nonnegative affine functional of expectation zero, placing every positively weighted point in that hyperplane. This contradicts the affine hull of the support. The relative interior of a convex set agrees with that of its closure, so Carathéodory's theorem gives a distribution with that mean on at most one more point than the affine dimension. Since the trace of the $Q$ coordinate is constantly one, the count is at most $l$ plus the number of scalar moments.

To get a decomposition rather than just one matching mean, apply the preceding assertion to the current nonzero residual mass after normalization. A finite matching distribution can be scaled to a positive subprobability dominated coordinatewise by that residual. Let $s$ be the supremum of such masses with the stated support bound, and remove one of mass at least $s/2$. Each removal preserves the mean of the normalized residual. If a positive residual persisted in the limit, dominated convergence for the integrable moments would give it the same mean. That residual would then dominate one positive finite subprobability of the specified form. It was feasible at every earlier stage, forcing every removal to have mass at least half its positive mass. This contradicts the finite initial total mass. The removals therefore sum to $\beta$.

Write the resulting mixture as $\beta_j=\sum_v p_v\gamma_j^{(v)}$ and set $w_j^{(v)}=\gamma_j^{(v)}/\beta_j$. The conditional pairs and their returns have the same homogeneous formulas as in §1018. The losses and contrasts average to the original values. In the score reduction, positive-loss branches suffice since a zero-loss branch is finite dimensional and obeys Petz equality. If all positive-loss branches had score strictly less than the original positive score, summing $e_v<e\sqrt{\Delta_v/\Delta}$ and applying Cauchy–Schwarz would contradict $\sum_v p_v e_v=e$. The zero-contrast case follows by nonnegativity. The fixed-loss and prior arguments use the same scalar moments as §1018. The selector channels have the same block inclusion and merging Kraus operators. Their adjoint products sum strongly to the identity, giving normal CPTP maps on the trace class. They transport the source, reference and recomputed return exactly. $\square$

**Theorem 1019.2 (Finite output with exact discarded contrast).** Use any selector decomposition from §1018 or Theorem 1019.1. Let $V_0$ be a finite set of kept selectors, $t=\sum_{v\notin V_0}p_v$, and set
$$
 e_{\rm tail}=\sum_{v\notin V_0}p_v e_v,\qquad
 \Delta_{\rm tail}=\sum_{v\notin V_0}p_v\Delta_v.
$$
Copy the kept selector blocks and erase all other selectors to one environment flag. The resulting environmental CPTP map $M$ has output dimension at most $1+\sum_{v\in V_0}\sum_{j:w_j^{(v)}>0}\dim\mathcal H_j$. With actual recomputation its loss and contrast are
$$
 \Delta_M=\Delta-\Delta_{\rm tail},\qquad e_M=e-e_{\rm tail}.
\tag{1019.1}
$$
Its ordinary reference Petz decoder $D_M$ returns $Y$ exactly and satisfies
$$
 \|\rho-D_M(M\rho)\|_1=e_{\rm tail},\qquad
 \|MY-Y_M\|_1\le e_{\rm tail}.
\tag{1019.2}
$$
At any copy number $N$ the resulting two simulations of the binary experiments have maximum label error at most
$$
 \min\{Ne_{\rm tail},\,2[1-(1-t)^N]\}
\tag{1019.3}
$$
in full trace norm. Fix $\eta>0$. Then $e_{\rm tail}\le a\sqrt{\Delta}$ with $a<\sqrt{6+\eta}-\sqrt{6+\eta/2}$ preserves a strict score above $6+\eta$ at level $6+\eta/2$. The stronger $e_{\rm tail}=o(\Delta)$ suffices for convergence of both experiment errors along bounded $N\Delta$. If the possible conditional scores are bounded by $C$, then $e_{\rm tail}^2\le Ct\Delta_{\rm tail}$.

*Proof.* Put $s_j=\sum_{v\in V_0}p_vw_j^{(v)}$. The selector channel has kept weights $p_vw_j^{(v)}$ and failure effect $(1-s_j)I$ on block $j$. Each normalized branch has actual marginals $P,Q$. The failure source and reference are therefore $tP,tQ$, and the actual failure return is $tP$. This block contributes zero to the contrast and contributes $tD(P\Vert Q)$ to the joint relative entropy. The kept blocks have exact homogeneity, proving (1019.1).

On each supported kept block the reference-root factors and the copy Kraus factor give exactly the merging inclusion in $D_M$. For a failure input $X$ supported on $Q$, the decoded block $j$ is
$$
 \frac{1-s_j}{t}\sqrt{B_j}
      \bigl(Q^{-1/2}XQ^{-1/2}\otimes I_j\bigr)\sqrt{B_j}.
$$
Omit this branch if $t=0$. The sum of the failure reference marginals is $tQ$, so the displayed formula preserves the trace on that support. Together with the kept inclusions and a reset from the orthogonal compressed reference kernel, it gives the completed ordinary reference decoder. In particular $tP$ decodes to $\bigoplus_j(1-s_j)Y_j$. Hence $D_M(Y_M)=Y$, while the decoded source has blocks $s_j A_j+(1-s_j)Y_j$. The latter identity gives the exact first error in (1019.2). For the second, the only possible difference is in the failure flag and equals the retained partial trace of $\bigoplus_j(1-s_j)(Y_j-A_j)$. Trace-norm contraction proves the bound.

For (1019.3), telescoping bounds the tensor error by $N$ times the one-copy error. Also each relevant pair of compared states contains the same positive kept contribution of mass $1-t$ and each failure contribution has trace $t$. Their tensor powers contain the same positive all-kept contribution of mass $(1-t)^N$, which gives the other bound. For strict-score transfer use $e_M=e-e_{\rm tail}>\sqrt{6+\eta/2}\sqrt\Delta$ and $\Delta_M\le\Delta$. The finite output and residual positivity rule out $\Delta_M=0$ by equality in relative-entropy data processing. Finally Cauchy–Schwarz on the discarded weights gives $e_{\rm tail}^2\le t\sum_{v\notin V_0}p_v e_v^2\le Ct\Delta_{\rm tail}$. $\square$

## 追加锚（本行以下为增补区）

## 1020. Resolvent rigidity and finite compression for noncommuting retained qubit flags

All spaces are finite dimensional. Use the actual retained qubit marginals $P,Q$ of the source $\rho$ and reference $\sigma$, with $\operatorname{supp}\rho\subseteq\operatorname{supp}\sigma$. Write $\Delta=D(\rho\Vert\sigma)-D(P\Vert Q)$ and $Y=\sqrt{\sigma}(Q^{-1/2}PQ^{-1/2}\otimes I)\sqrt{\sigma}$ for its ordinary Petz return. The score at positive loss is $\|\rho-Y\|_1^2/\Delta$. Fix $\kappa,\omega>0$ and impose
$$
 Q\ge\kappa I,\qquad \|[P,Q]\|_2\ge\omega .
\tag{1020.1}
$$
Here $\|\cdot\|_2$ is the Hilbert–Schmidt norm. The source marginal $P$ may be singular. All logarithms are natural and all trace norms are unhalved.

**Theorem 1020.1 (Weighted product rigidity).** Define $W=(\rho_E+\sigma_E)/2$, $\Omega=I_R\otimes W$, and $\mathcal J=L_\Omega+R_\Omega$ on the Hilbert–Schmidt space over $\mathcal H_R\otimes\operatorname{supp}W$. There is a constant $C=C(\kappa,\omega)$ such that
$$
 \|\mathcal J^{-1/2}(\rho-P\otimes W)\|_2^2+
 \|\mathcal J^{-1/2}(\sigma-Q\otimes W)\|_2^2\le C\Delta.
\tag{1020.2}
$$
In particular the sum of the ordinary trace distances to those two products is at most $\sqrt{8C\Delta}$. In the common classical-flag case write $\rho=\bigoplus_i A_i$, $\sigma=\bigoplus_i B_i$, $w_i=(\operatorname{Tr} A_i+\operatorname{Tr}B_i)/2$, and $S_i=A_i/w_i$, $T_i=B_i/w_i$, deleting $w_i=0$. Then
$$
 \sum_i w_i\bigl(\|S_i-P\|_2^2+\|T_i-Q\|_2^2\bigr)\le 2C\Delta.
\tag{1020.3}
$$

*Proof.* For $u>0$ set $K_u=(L_Q+uR_P)^{-1}P$. For arbitrary complex $2\times2$ matrices $A,B$ define
$$
 \mathcal E_u(A,B)=A-BK_u-uK_uA .
$$
We first identify the common kernel of $\mathcal E_u$ for $u=1,2,3,4$. If $P>0$, let $q_l,p_k$ denote the distinct eigenvalues of $Q,P$ and use the rank-one eigenprojections $Q_l,J_k$. Both spectra are simple by (1020.1). Every product $Q_lJ_k$ is nonzero, since a shared eigenvector would diagonalize both matrices. Put $b_{lk}=q_l/p_k$. The identity $\sum_{lk}Q_lJ_k=I$ gives
$$
 \mathcal E_u(A,B)=\sum_{lk}\frac{b_{lk}Q_lJ_k A-BQ_lJ_k}{u+b_{lk}} .
\tag{1020.4}
$$
Clearing the distinct denominators yields degree at most three. Thus the four vanishing values imply the vanishing of every residue. The smallest and largest ratios are individually simple. Their residues show that $B$ is diagonal in the $Q$ basis and $A$ is diagonal in the $P$ basis. Indeed equality of $B|q_l\rangle\langle p_k|$ and $b_{lk}|q_l\rangle\langle p_k|A$ implies the respective left and right eigenvector identities, and the extreme pairs use both indices on either side. Even at a repeated ratio, the remaining residue is a sum of scalar multiples of the distinct $|q_l\rangle\langle p_k|$. These form a matrix basis, so every scalar coefficient vanishes. Thus $A=cP$, $B=cQ$.

If $P$ has rank one, $K_u=\sum_l Q_lP/(u+q_l)$. The numerator after clearing denominators has degree at most two. Vanishing at the four shifts implies vanishing for every $u>0$, and $u\to\infty$ gives $A=PA$. Each of the two distinct residues now satisfies $BQ_lP=q_l Q_l P A$. Since both $Q_lP$ are nonzero rank-one operators, their row identities imply $\langle p| A=c\langle p|$ for a unit vector $p$ spanning $P$. With $A=PA$ this is $A=cP$. Their column identities give $B=cQ$. These proofs use complex linearity and apply to arbitrary $A,B$.

On the fixed subspace $\operatorname{Tr}(A+B)=0$ the map of the four samples is therefore injective. The least singular value there is bounded below uniformly by compactness of (1020.1). The Sylvester solution $K_u$ is continuous even at a rank change of $P$, since $Q\ge\kappa I$ gives $L_Q+uR_P\ge\kappa I$ on retained matrices. Subtracting $s(P,Q)$ with $s=\operatorname{Tr}(A+B)/2$ leaves every sample invariant. This proves the uniform finite matrix bound
$$
 \|A-sP\|_2^2+\|B-sQ\|_2^2
 \le C_1\sum_{u=1}^4\|\mathcal E_u(A,B)\|_2^2 .
\tag{1020.5}
$$

For the physical joint matrices let $E_u=\rho-\sigma(K_u\otimes I)-u(K_u\otimes I)\rho$ and $M_u=L_\sigma+uR_\rho$. The partial-trace version of Theorem 180.1 and §182 gives $G(u)=\langle E_u,M_u^+ E_u\rangle$ and $\sum_{u=1}^4 G(u)\le C_2\Delta$, with an absolute $C_2$. The full-space identity of Theorem 209.1 applies when $\sigma$ is singular. On the ambient Hilbert–Schmidt space $\rho$ belongs to the range of $M_u$, and hence so does $E_u$. The two off-diagonal blocks relative to the reference support supply the two Schwarz terms of the adjoint restricted to that support.

The positive block estimate $\rho\le 2I_R\otimes\rho_E$, and the same estimate for $\sigma$, follow by applying Cauchy–Schwarz to the two positive block rows in a retained orthonormal basis. Thus $M_u\le 4\max(1,u)\mathcal J$. The variational formula for the supported inverse then gives
$$
 \|\mathcal J^{-1/2}E_u\|_2^2\le 4\max(1,u)G(u).
\tag{1020.6}
$$
In an eigenbasis of $W$ with positive eigenvalues $w_a$, use (1020.5) on each environmental matrix entry of the two joint states with weight $(w_a+w_b)^{-1}$. The scalar $s$ in that entry is exactly $W_{ab}$. The weights commute with all retained multiplications in the four tests. Summing gives (1020.2). For a Hermitian $H$, trace duality and Cauchy–Schwarz give $\|H\|_1\le 2\|\mathcal J^{-1/2} H\|_2$ on the restricted support because $\operatorname{Tr}\Omega=2$ and the sign of $H$ is a contraction. This proves the trace statement. In the common classical-flag case $W$ has weights $w_i$ and only diagonal entries occur. The weighted squared sum in (1020.2) is half the sum in (1020.3). $\square$

**Theorem 1020.2 (Actual bounded-output grouping).** In the common classical-flag case of Theorem 1020.1 fix $D_*>0$ and $a>0$. There is a number $k=k(\kappa,\omega,D_*,a)$ such that for every physical pair with $0<\Delta\le D_*$ a deterministic grouping of the original environment flags into at most $k$ outputs satisfies
$$
 \|\rho-D_M(M\rho)\|_1\le a\sqrt\Delta,\qquad
 0\le\Delta_M\le\Delta,\qquad D_M(Y_M)=Y .
\tag{1020.7}
$$
Here $M$ is the grouping acting with the retained identity, $D_M$ is the supported ordinary reference Petz decoder completed off its support, and $Y_M$ is the recomputed ordinary return. No positive lower bound on a conditional eigenvalue or flag probability enters $k$. For a strict input score above $6+\eta$, $\eta>0$, one may take $D_*=2/3$ and $0<a<\sqrt{6+\eta}-\sqrt{6+\eta/2}$ to obtain a compressed score above $6+\eta/2$.

*Proof.* For any cell $b$ use averages $\bar S_b,\bar T_b$ under $\lambda_i=w_i/\sum_{j\in b} w_j$. Its normalized decoder branches are $\sqrt{\lambda_i}V_i$ with $V_i=\sqrt{T_i}\,\bar T_b^{-1/2}$ on the support. We have $\operatorname{supp}S_i\subseteq\operatorname{supp}T_i\subseteq\operatorname{supp}\bar T_b$. They satisfy $\sum_{i\in b}\lambda_i V_i^*V_i=\Pi_{\bar T_b}$. The conditional decoder therefore contracts the trace norm of supported Hermitian input. Its decoded source block is $w_i V_i\bar S_b V_i^*$ and the same identity gives the exact benchmark transport by substituting the recomputed return. The grouping is environmental, so it preserves both marginals and makes the true loss nonincreasing by data processing.

For small losses put $r_i=(\|S_i-P\|_2^2+\|T_i-Q\|_2^2)^{1/2}$ and use (1020.3). Group the labels with $\|T_i-Q\|_2>\kappa/2$ into one cell. Their total $w_i$ mass is at most $8C\Delta/\kappa^2$. The decoded source and original source on that cell both have the original cell source mass, at most twice its $w_i$ mass. The contribution to the source error is therefore $O_{\kappa,\omega}(\Delta)$.

On all other labels $T_i,\bar T_b\ge \kappa I/2$. The Sylvester identity for the square-root difference yields $\|V_i-I\|\le C_\kappa\|T_i-\bar T_b\|_2$. Since $\|\bar S_b\|_1\le2$ and $\|V_i\|$ is bounded in terms of $\kappa$, their total error is bounded by a constant times
$$
 \sum_i w_i\bigl(\|S_i-\bar S_{b(i)}\|_2+\|T_i-\bar T_{b(i)}\|_2\bigr).
$$
Place the remaining labels with $r_i>R\sqrt\Delta$ in one separate cell. Averaging and (1020.3) bound its contribution by $O_{\kappa,\omega}(\sqrt\Delta/R)$. The other pairs have normalized directions $((S_i-P),(T_i-Q))/\sqrt\Delta$ in a ball of radius $R$ of real dimension eight. A finite Euclidean net of radius $\epsilon$ defines a deterministic grouping with within-cell diameter at most $2\epsilon\sqrt\Delta$. Its error contribution is $O_\kappa(\epsilon\sqrt\Delta)$. Choosing $R$ large, $\epsilon$ small and finally a cutoff $\Delta_0>0$ small gives error at most $a\sqrt\Delta$ for $\Delta\le\Delta_0$, with a fixed number of output cells.

For $\Delta_0\le\Delta\le D_*$ we give a uniform absolute bound at any prescribed accuracy. On each original block let $H_i$ project onto eigenvalues of $T_i$ at least $\tau\in(0,1)$ and put $S_i^+=H_i S_i H_i$. The entropy identity
$$
 \sum_i w_i\operatorname{Tr}S_i(\log S_i-\log T_i)
   =D(\rho\Vert\sigma)\le D_*+\log(1/\kappa)
$$
bounds the small-reference source mass $\sum_i w_i\operatorname{Tr}S_i(I-H_i)$ by $C(\kappa,D_*)/|\log\tau|$. Convexity of $x\log x$ and $\sum_i w_i\operatorname{Tr}S_i=1$ give $\sum_i w_i\operatorname{Tr} S_i\log S_i\ge-\log 2$. On the reference support, $-\log T_i\ge |\log\tau|(I-H_i)-(\log 2)I$ since $T_i\le2I$. The state support inclusion removes all zero reference terms. Splitting the off-diagonal parts of $S_i$ by the two projections and applying Hilbert–Schmidt Cauchy–Schwarz therefore gives
$$
 \sum_i w_i\|S_i-S_i^+\|_1\le C'|\log\tau|^{-1/2}.
$$
Define $D_i=T_i^{-1/2}S_i^+T_i^{-1/2}$, with $0\le D_i\le 2I/\tau$. Group by a finite net of both $D_i$ and $T_i$, so each cell has a common Hermitian representative $D_b$ with $\|D_b-D_i\|\le\epsilon$ and $\|T_i-\bar T_b\|_1\le 2\epsilon$. The representatives can be chosen among the occupied matrices, hence $\|D_b\|\le2/\tau$. Set $U_i=\sqrt{T_i}D_b\sqrt{T_i}$ and $U_b'=\sqrt{\bar T_b}D_b\sqrt{\bar T_b}$. Then $V_i U_b' V_i^*=U_i$ by supported root cancellation. The weighted error between $S_i$ and $U_i$ is at most $C'|\log\tau|^{-1/2}+2\epsilon$. The Powers–Størmer square-root inequality gives the additional estimate
$$
 \|U_i-U_b'\|_1\le C''\tau^{-1}\sqrt\epsilon.
$$
Using the weighted decoder contraction, the total source error is bounded by twice the weighted error between $S_i$ and $U_i$, plus $C''\tau^{-1}\sqrt\epsilon$. Take $\tau$ small and then $\epsilon$ small to make it at most $a\sqrt{\Delta_0}$. The number of cells of both nets is bounded in a fixed finite-dimensional space by the displayed radii and accuracies, proving (1020.7).

For a strict input the full trace norm is at most two, so $\Delta<2/3$. Contractivity of $D_M$ and (1020.7) give a compressed residual exceeding $\sqrt{6+\eta/2}\sqrt\Delta$. If the compressed loss were zero, equality in data processing would force the compressed residual to vanish. Thus the asserted strict transfer follows. $\square$

The four-sample argument uses the physical loss representation of §§180–182 and tests both conditional matrices simultaneously. Its weighted form applies to coherent quantum environments. The bounded-output conclusion uses classical flags with scalar environmental blocks. For fixed nonzero margins in (1020.1) it covers arbitrary conditional support changes at all loss scales. The spectral collapse of $Q$ and the vanishing retained commutator are separate limits of the matrix constant in (1020.5).

## 追加锚（本行以下为增补区）

## 1021. Removing the retained spectral floor at small loss

Keep the notation of §1020 with $Q>0$ and $\|[P,Q]\|_2\ge\omega>0$. No positive lower eigenvalue bound is imposed on either retained density. Subscripts $H,L$ denote their larger and smaller eigenvalues and the corresponding rank-one projections or unit eigenvectors, with $Q_\nu,J_\nu$ the projections of $Q,P$ respectively.

**Theorem 1021.1 (Uniform rigidity through simultaneous collapse).** The weighted rigidity (1020.2) holds with a constant depending only on $\omega$.

*Proof.* It suffices to prove a uniform bound in (1020.5), since the physical sample estimate (1020.6) is independent of both retained spectra. Assume that there is a sequence of retained pairs satisfying the commutator condition and unit matrix pairs in the fixed trace-sum-zero subspace whose four sample values tend to zero. Pass to limits of the density matrices and the matrix pairs. The limit commutator remains nonzero. Both limiting densities have simple spectra, and all overlaps of the two limiting eigenbases are nonzero. The spectral projections therefore converge. When the limit $Q$ is faithful, the compactness argument of §1020 already applies. Suppose its limit is rank one.

If the limiting $P$ is faithful, the limit of $K_u$ has two distinct positive poles $1/p_H,1/p_L$ beside the zero pole. The residues at the two positive poles force $B Q_H$ to be scalar on its column and $A$ to be diagonal in the $P$ basis with entries $c p_k$. The zero pole forces $BQ_L=0$. Thus the limiting kernel is $A=cP,B=cQ$. Here the numerator after clearing denominators has degree at most three, so the four samples determine that it vanishes identically.

If both limits are pure, pass further to a limit $b\in[0,\infty]$ of $q_L/p_L$, with value $\infty$ for $p_L=0$. For every positive $u$, the limiting trial matrix is
$$
 K_u^{(b)}=\frac{Q_H J_H}{u+1}+\frac{Q_L J_H}{u}
                    +\frac{Q_L J_L}{u+b},
\tag{1021.1}
$$
with the last term omitted at $b=\infty$. There are at most three distinct finite denominators. The numerator of $A-BK_u^{(b)}-uK_u^{(b)}A$ has degree at most three, so four zeros force the rational function to vanish. The large-$u$ limit forces $J_L A=0$. Indeed, the limit is $Q_HJ_L A$ if $b<\infty$, and $J_L A$ otherwise, and $Q_HJ_L$ is nonzero on the one-dimensional range of $J_L$. The residue at zero gives $BQ_L=0$: when $b=0$ it yields $BQ_L=0$ directly, and otherwise it yields $BQ_LJ_H=0$ with $Q_LJ_H\ne0$. The residue at one then reduces to $BQ_H J_H=Q_HJ_H A$, including at $b=1$, since the term involving $Q_LJ_L$ vanishes. Its row identity and $J_H A=A$ give $A=cJ_H$ and its column identity gives $B=cQ_H$. This is again exactly the product line.

The fixed trace-sum-zero condition now contradicts the unit norm of the limiting matrix pair. This proves the uniform (1020.5), and applying (1020.6) entrywise gives the result. $\square$

**Theorem 1021.2 (Flag compression through retained spectral collapse).** For each $\omega,a>0$ there are $k<\infty$ and $\Delta_0>0$, depending only on $\omega,a$, such that every common classical-flag pair with $Q>0$, $\|[P,Q]\|_2\ge\omega$ and $0<\Delta\le\Delta_0$ admits the actual bounded-output grouping in (1020.7) with at most $k$ flags. This includes simultaneous collapse of $P$ and $Q$ and conditional support changes. The same strict-score transfer holds on this loss range.

*Proof.* Use the paired weights and $S_i,T_i$ of (1020.3), and put $U_i=\sqrt{T_i}Q^{-1/2}$. By Theorem 1021.1 the sum in (1020.3) is still $O_\omega(\Delta)$. The supported ordinary amplitude estimate in the proof of §909, in its adjoint orientation, gives
$$
 \sum_i w_i\|\sqrt{S_i}-U_i\sqrt P\|_2^2\le C_2\Delta
\tag{1021.2}
$$
with an absolute constant. The high $Q$ column satisfies
$$
 (\sqrt{T_i}+\sqrt{q_H}I)(\sqrt{T_i}-\sqrt Q)|q_H\rangle
       =(T_i-Q)|q_H\rangle ,
$$
whence $\|(U_i-I)|q_H\rangle\|\le q_H^{-1}\|T_i-Q\|_2$. Similarly $\|(\sqrt{S_i}-\sqrt P)|p_H\rangle\|\le p_H^{-1/2}\|S_i-P\|_2$. Both large eigenvalues are at least $1/2$. Applying (1021.2) to the high $P$ column controls $\sum_i w_i\|(U_i-I)|p_H\rangle\|^2$ by $O_\omega(\Delta)$. The two unit columns $|q_H\rangle,|p_H\rangle$ constitute a uniformly conditioned basis: in the $Q$ eigenbasis,
$$
 \|[P,Q]\|_2
 =\sqrt2(p_H-p_L)(q_H-q_L)|\langle q_L,p_H\rangle|\,|\langle q_H,p_H\rangle|,
$$
so $|\langle q_L,p_H\rangle|\ge\omega/\sqrt2$. We obtain
$$
 \sum_i w_i\bigl(\|S_i-P\|_2^2+\|U_i-I\|_2^2\bigr)\le C_\omega\Delta.
\tag{1021.3}
$$

Set $F_i=U_i^*U_i=Q^{-1/2}T_iQ^{-1/2}$. Group all labels with $\|U_i-I\|_2>1/4$ into one cell. Their total source mass is $O_\omega(\Delta)$ by (1021.3) and $\operatorname{Tr}S_i\le2$. Both the original and decoded source on that cell have this same mass, giving source error $O_\omega(\Delta)$. On the remaining cells $F_i$ and $\bar F_b=\sum_{i\in b}\lambda_i F_i$ have spectra in $[9/16,25/16]$. Since $\bar T_b=\sqrt Q\bar F_b\sqrt Q$, comparison of $F_i$ and $\bar F_b$ gives a relative-order estimate between $T_i$ and $\bar T_b$ with coefficient $C\|F_i-\bar F_b\|_2$. Lemma 193.3 yields
$$
 \|\sqrt{T_i}\bar T_b^{-1/2}-I\|\le C\|F_i-\bar F_b\|_2.
$$
For large values of the right-hand norm this follows from the uniform relative upper order and the triangle inequality, and for small ones it follows from the two-sided estimate of that lemma. Thus the same trace decoder argument as in §1020 bounds the remaining error by a constant times the weighted mean deviations of $S_i,F_i$ from their cell averages.

On these good labels $\|F_i-I\|_2\le C\|U_i-I\|_2$. Group the normalized tail where $(\|S_i-P\|_2^2+\|F_i-I\|_2^2)^{1/2}>R\sqrt\Delta$ into one cell. Its error is $O_\omega(\sqrt\Delta/R)$ by (1021.3). Use a radius-$\epsilon$ net on the radius-$R$ ball of the remaining normalized pairs $(S_i-P,F_i-I)/\sqrt\Delta$. This gives error $O(\epsilon\sqrt\Delta)$ and a fixed cell count. Taking $R$ large, $\epsilon$ small, and $\Delta_0$ small proves (1020.7) with constants independent of the retained spectra. The decoder and score assertions of Theorem 1020.2 apply to the actual grouped pair. $\square$

## 追加锚（本行以下为增补区）

## 1022. Uniform ordinary Petz compression for diagonal reference flags

Let the physical joint states have common classical environment flags on a retained qubit. On flag $i$ write the source and reference blocks as
$$
 X_i=\begin{pmatrix}pR_i&z_i\\\bar z_i&wS_i\end{pmatrix},
 \qquad \Sigma_i=\operatorname{diag}(q_0A_i,q_1B_i),
 \qquad P=\sum_i X_i=\begin{pmatrix}p&z\\\bar z&w\end{pmatrix}.
$$
Here $p+w=q_0+q_1=1$, $q_0,q_1>0$, and $A$ and $B$ are probability laws. For positive populations $R,S$ are the conditional source flag laws. A zero population has a zero source row and column. The joint densities are $\rho=\bigoplus_iX_i$ and $\sigma=\bigoplus_i\Sigma_i$, with $\operatorname{supp}\rho\subseteq\operatorname{supp}\sigma$. The ordinary Petz block is $Y_i=\operatorname{diag}(\sqrt{A_i},\sqrt{B_i})P\operatorname{diag}(\sqrt{A_i},\sqrt{B_i})$. Use natural logarithms, full trace norms, and true loss $\Delta=D(\rho\Vert\sigma)-D(P\Vert Q)$ with $Q=\operatorname{diag}(q_0,q_1)$.

**Theorem 1022.1 (Grouping without population or spectral bounds).** For every $D_*,a>0$ there is a finite $k=k(D_*,a)$ such that every pair above with $0\le\Delta\le D_*$ admits a deterministic environmental grouping $M$ into at most $k$ output flags with
$$
 \|\rho-D_M(M\rho)\|_1\le a\sqrt\Delta,\qquad
 0\le\Delta_M\le\Delta,\qquad D_M(Y_M)=Y .
\tag{1022.1}
$$
Here $Y_M$ is the actual ordinary return for the grouped reference and $D_M$ is its completed ordinary reference decoder. Both retained marginals are preserved. Every refinement of the constructed partition still satisfies (1022.1). The bound holds at arbitrary conditional support changes, simultaneous retained spectral collapse and arbitrary retained commutator. In this class a strict score above $6+\eta$ transfers to a bounded-output score above $6+\eta/2$ for every $\eta>0$.

*Proof.* For zero loss the one-cell map works by equality in supported data processing and the exact decoder identity. Assume $\Delta>0$ and choose the retained index order so that $p\le w$. When both are positive, the exact decomposition in (227.2) gives
$$
 \Delta=pD(R\Vert A)+wD(S\Vert B)+\Delta_{\mathrm{coh}},
 \qquad \Delta_{\mathrm{coh}}\ge0.
\tag{1022.2}
$$
The terms of zero population can be omitted. The support and scalar recovery identities can be checked directly. In a cell $b$, the decoder sends its source block $X_b=\sum_{i\in b}X_i$ into blocks $V_{i,b}X_bV_{i,b}$ with
$$
 V_{i,b}=\operatorname{diag}\bigl(\sqrt{A_i/A(b)},\sqrt{B_i/B(b)}\bigr),
 \qquad A(b)=\sum_{i\in b}A_i,\quad B(b)=\sum_{i\in b}B_i.
\tag{1022.3}
$$
Zero mean coordinates contribute zero branches. The sum of the squared branches is the projection onto the grouped reference support. The decoder can reset on the complement and regarded as a direct-sum channel is trace-norm contractive on supported Hermitian inputs. The grouped benchmark has $P$ between the two roots of $\operatorname{diag}(A(b),B(b))$, so (1022.3) gives $D_M(Y_M)=Y$. Every grouping preserves the two original retained marginals and gives $0\le\Delta_M\le\Delta$.

First fix $\theta>0$ and suppose $p\le\theta\Delta$. The rare diagonal contributions to the source reconstruction error sum to at most $2p$. By positivity the sum of off-diagonal norms of each of the original and decoded sources is at most $2\sqrt{pw}$. This follows from Cauchy–Schwarz on the two block populations. Formula (1022.3) preserves their total populations. It suffices to group the common row with classical conditional laws $S,B$, for which $D(S\Vert B)\le2\Delta$. Put $\ell_i=S_i/B_i$ where $B_i>0$. Group $\ell_i>J$ in one cell, with $J>\mathrm e$. Its contribution to $\sum_iB_i|\ell_i-\bar\ell_{b(i)}|$ is at most $4\Delta/(\log J-1)$ since $h(\ell)=\ell\log\ell-\ell+1\ge(\log J-1)\ell$ on that set. On $\ell_i\le J$, $h(\ell_i)\ge(\ell_i-1)^2/(2J)$. The labels with $|\ell_i-1|>R_0\sqrt{\Delta}$ within this part can be grouped into one cell with error at most $8J\sqrt\Delta/R_0$ by the squared deviation bound. On the remaining interval a scalar net on $(\ell_i-1)/\sqrt\Delta$ of radius $\epsilon$ gives error at most $2\epsilon\sqrt\Delta$. Values at zero $B_i$ carry zero $S_i$ and may be assigned to any cell. Taking $J,R_0$ large and $\epsilon$ small gives any desired common-row coefficient uniformly for $\Delta\le D_*$. The rare row and off-diagonal terms are at most $6\sqrt\theta\sqrt\Delta$. Choose $\theta$ sufficiently small for (1022.1). This includes $p=0$.

Now suppose $p>\theta\Delta$. Both conditional divergences in (1022.2) are at most $1/\theta$. Thus for any flag set $U$ with $A(U)\le t<1$,
$$
 R(U)\le\omega_\theta(t):=\min\{1,(\theta^{-1}+\log2)/\log(1/t)\},
\tag{1022.4}
$$
and the analogous estimate holds for $S(U)$ when $B(U)\le t$. This is binary data processing followed by the binary entropy bound.

We prove an off-diagonal estimate independent of $p/w$. Put $m_i=R_i+S_i$ and $c_i=z_i-z\sqrt{R_iS_i}$. Empty positions have zero source coherence. By (227.5)–(227.6) and the difference between a weighted arithmetic mean and a geometric mean,
$$
 \sum_{m_i>0}\frac{|c_i|^2+|z|^2(R_i-S_i)^2}{m_i}
 \le C\Delta
\tag{1022.5}
$$
with an absolute $C$. For example $|\mu R_i+(1-\mu)S_i-\sqrt{R_iS_i}|\le |R_i-S_i|$ for every $\mu\in[0,1]$. The same physical resolvent calculation (227.3)–(227.4), keeping the actual denominator and putting $u=(p/w)x$, gives
$$
 4w\Delta_{\mathrm{coh}}\ge
 \sum_i\int_0^{w/p}
 \frac{|z_i-z(R_i+xS_i)/(1+x)|^2}{R_i+xS_i}\,dx .
\tag{1022.6}
$$
The prefactor in (227.4) is at least $(1+u)^{-1}\ge1/2$ on this interval.

Fix $0<\nu<1/16$. For $R_i\le\nu m_i$, integrate over $0<x<1$. The squared variation from $zR_i$ costs at most $C |z|^2(R_i-S_i)^2/m_i$ by $R_i+xS_i\ge xm_i$. The integral of the inverse denominator is at least $m_i^{-1}\log(1+1/\nu)$. These facts and (1022.5) give
$$
 \sum_{R_i\le\nu m_i,\ m_i>0}\frac{|z_i-zR_i|^2}{m_i}
 \le \frac{C\Delta}{\log(1/\nu)} .
$$
For $S_i\le\nu m_i$ and $p/w\ge\sqrt\nu$, interchange the retained indices in (1022.6) and integrate over $0<x<\sqrt\nu$. The costs are bounded in the same way and the inverse denominator integral is at least $m_i^{-1}\log(1+1/\sqrt\nu)$. For $S_i\le\nu m_i$ and $p/w<\sqrt\nu$, use (1022.6) over $1<x<1/\sqrt\nu$. The squared variation from $zS_i$ has integral at most $C|z|^2(R_i-S_i)^2/m_i$ since $R_i+xS_i\ge m_i$. The inverse denominator integral is at least $(1/\sqrt\nu-1)/[(1+\sqrt\nu)m_i]$. In each case the endpoint reference $zR_i$ or $zS_i$ differs from $z\sqrt{R_iS_i}$ in total weighted squared norm by at most $C\nu\Delta$. For example
$$
 \sum_{R_i\le\nu m_i}\frac{|z|^2|R_i-\sqrt{R_iS_i}|^2}{m_i}
 \le \nu |z|^2\|\sqrt R-\sqrt S\|_2^2\le C\nu\Delta .
$$
Consequently
$$
 \sum_{\min(R_i,S_i)\le\nu m_i,\ m_i>0}\frac{|c_i|^2}{m_i}
 \le C\Delta/\log(1/\nu).
\tag{1022.7}
$$

If $A(U)\le t$, split $U$ according as $R_i/m_i\le\nu$ or $R_i/m_i>\nu$. The first part contributes $O(\sqrt{\Delta/\log(1/\nu)})$ to $\sum_U|c_i|$ by (1022.7) and $\sum_i m_i=2$. The second part contributes $O(\sqrt{\omega_\theta(t)/\nu}\sqrt\Delta)$ by (1022.4) and (1022.5). The same bounds apply to $B(U)\le t$ by using the other endpoint. Taking $\nu=\sqrt{\omega_\theta(t)}$ for small $t$ makes both coefficients vanish.

It remains to compare $z\sqrt{R_iS_i}$ to the reference geometric mean. Follow the split of §231 into $B_i\le4A_i$ and $B_i>4A_i$ on a set with $A(U)\le t$. On the first part $S$ has mass at most $\omega_\theta(4t)$ by (1022.4). Expand the difference as $(\sqrt R-\sqrt A)\sqrt S+\sqrt A(\sqrt S-\sqrt B)$ and use Cauchy–Schwarz and the classical Hellinger budgets in (1022.2). Since $|z|^2\le pw\le p,w$, this part costs $O(\sqrt{\omega_\theta(4t)}+\sqrt t)\sqrt\Delta$. On the second part, the reference affinity inequality (227.1) gives $|z|^2\sum_U B_i\le C\Delta$ on the restricted set because $(\sqrt B_i-\sqrt A_i)^2\ge B_i/4$. Also $|z|^2\sum_U S_i\le C'\Delta$ there, by the classical Hellinger bound for $S,B$. Now bound the two products $\sqrt{R_iS_i}$ and $\sqrt{A_iB_i}$ separately using the small masses of $R$ and $A$. Their sum times $|z|$ is $O(\sqrt{\omega_\theta(t)}+\sqrt t)\sqrt\Delta$. The argument interchanges the laws on a $B$-rare set. The corresponding diagonal residual bound is
$$
 p\sum_U|R_i-A_i|\le\sqrt{2(R(U)+A(U))}\sqrt\Delta
$$
by factorization and the same Hellinger bound, with an analogous statement for the other diagonal. Thus the sum of the actual residual entries incident on either specified rare reference conditional set is $o_{t\downarrow0}(1)\sqrt\Delta$, with constants depending on $\theta$ alone.

For the grouping choose $\mu_i=(R_i+S_i+A_i+B_i)/4$ and omit zero weights. Put $F_i=(X_i-Y_i)/\mu_i$, $U_i=A_i/\mu_i$, and $V_i=B_i/\mu_i$. In particular $U_i,V_i\in[0,4]$. Equations (1022.2) and (1022.5) give
$$
 \sum_i\mu_i\|F_i\|_2^2\le C\Delta.
\tag{1022.8}
$$
For the diagonal terms use $(R_i-A_i)^2\le2(R_i+A_i)(\sqrt R_i-\sqrt A_i)^2$. For the off-diagonal term use (1022.5) and expand the difference between the two geometric means as above. Each squared product divided by $\mu_i$ is bounded by four times its squared Hellinger difference, because $S_i,A_i\le4\mu_i$. This proves (1022.8), including supported zeros. The constant has no dependence on the total number of labels.

Partition normalized reference coordinates by their low masks $U_i<\tau$, $V_i<\tau$, and in each high coordinate by intervals of length $\epsilon\tau$. The low sets have actual conditional masses at most $\tau$, so the preceding rare estimate controls
$$
 \sum_i\mu_i\|F_i-H_{b(i)}F_i H_{b(i)}\|_1
 \le o_{\tau\downarrow0}(1)\sqrt\Delta,
\tag{1022.9}
$$
where $H_b$ keeps just the high coordinates of the cell. Refine by a finite signed-residual partition. In the ball $\|F_i/\sqrt\Delta\|_2\le L$ use a net of radius $\epsilon$. On its complement use one representative zero, costing at most $C\sqrt\Delta/L$ by (1022.8). Inserting the representatives and then the actual $\mu$-weighted means $\bar F_b$ bounds the within-cell residual variation by $O(\epsilon+1/L)\sqrt\Delta$. The count is finite in the four-dimensional real Hermitian space, and refinement preserves (1022.9). The high reference ratios to the actual means lie in $[1-\epsilon,1+\epsilon]$.

For clarity the normalized branch matrix of the cell is $W_i=\operatorname{diag}(\sqrt{U_i/\bar U_b},\sqrt{V_i/\bar V_b})$. Formula (1022.3) is $\sqrt{\mu_i/\mu(b)}W_i$. The weighted decoder contraction and the triangle inequality give three terms in the total decoded-source error. They are the within-cell residual variation, the weighted variation $\|\bar F_b-W_i\bar F_bW_i\|_1$, and the sum of the trace norms of the drift between the actual grouped return and the grouped original return. This follows by inserting $\mu(b)\bar F_b$ and using exact reverse benchmark transport. On the high part of $\bar F_b$ the conjugation costs $O(\epsilon)\|\bar F_b\|_1$. On its low part the contraction of the whole cell bounds the weighted cost by twice its trace norm, controlled by (1022.9). Every residual is supported on the corresponding physical reference, and the diagonal high mask preserves the cell support.

For the drift only the off-diagonal entry changes. In a cell use the probability weights $\lambda_i=\mu_i/\mu(b)$ and the unit vectors $u_i=\sqrt{U_i/\bar U_b}$ and $v_i=\sqrt{V_i/\bar V_b}$ in the weighted Euclidean norm. If either mean is zero the drift vanishes. Otherwise its scalar Jensen gap is
$$
 d_b=\tfrac12\sqrt{\bar U_b\bar V_b}\|u-v\|_\lambda^2,
 \quad
 \sqrt{\bar U_b\bar V_b}\|u-v\|_\lambda
 \le2\min(\sqrt{\bar U_b},\sqrt{\bar V_b})
       \|\sqrt U-\sqrt{V}\|_\lambda .
$$
The inequality follows by normalizing the two square-root vectors and using the reverse triangle inequality for their lengths. In high-high cells $\|u-v\|_\lambda=O(\epsilon)$, and in other cells the smaller mean is at most $\tau$ and $\|u-v\|_\lambda\le2$. Thus (227.1) and Cauchy–Schwarz bound the full drift $2|z|\sum_b\mu(b)d_b$ by $O(\epsilon+\sqrt{\tau})\sqrt\Delta$. Choose $\tau$ small, then $L$ large and $\epsilon$ small to obtain (1022.1). All nets and reference partitions have counts depending on the chosen accuracies alone.

All estimates persist under refinement. In the common-row partition the likelihood tail and the scalar net use inherited sets and representatives. In the other partition the low masks, high diameters and assigned residual representatives are inherited, and the drift estimate sums each refined cell with its actual mean and weight.

For strict-score transfer use $D_*=2/3$ and any $0<a<\sqrt{6+\eta}-\sqrt{6+\eta/2}$. The trace norm of two densities differs by at most two, so the strict input has $\Delta<2/3$. Exact benchmark transport and contractivity give $\|M\rho-Y_M\|_1\ge\|\rho-Y\|_1-a\sqrt\Delta>\sqrt{6+\eta/2}\sqrt\Delta$. Zero compressed loss would imply a zero compressed residual by supported Petz equality. This proves strict transfer with the actual compressed loss. $\square$

## 追加锚（本行以下为增补区）

## 1023. A single grouping in arbitrary fixed retained dimension

Consider common classical environmental flags and a retained space of dimension $d$. Let the physical reference on flag $i$ be $\operatorname{diag}(q_k A_{ki})_{k=1}^d$ in one retained basis, where each $A_k$ is a probability law and $Q=\operatorname{diag}(q_k)$ is the actual retained reference. The source blocks are arbitrary complex positive matrices supported by those references. Restrict the retained space to the support of $Q$ if necessary. Write $p_k=P_{kk}$ for the actual retained source populations.

**Theorem 1023.1 (Uniform physical diagonal-reference grouping at fixed rank).** For every $d,D_*,a>0$ with $d$ a positive integer there is a finite $k=k(d,D_*,a)$ such that every such pair with $0\le\Delta\le D_*$ has one actual deterministic environmental grouping into at most $k$ flags satisfying (1022.1). The score transfer above $6+\eta$ holds in particular at retained rank three. There is no aggregate population, spectral or likelihood-ratio bound.

*Proof.* For $d=1$ use the classical construction in §1022 with the single flag law in place of the common row. At zero loss use supported Petz equality and the one-cell decoder. Suppose $d\ge2$ and $\Delta>0$.

For retained indices $k,l$, let $p_{kl}=p_k+p_l$. If it is positive, normalize the source and reference on that retained plane by their respective plane masses. This is a physical qubit experiment with the original flag laws $A_k,A_l$. Its true loss $\delta_{kl}$ satisfies $p_{kl}\delta_{kl}\le\Delta$. Indeed pinch the retained space into that plane and the complementary singletons. The loss removed by this pinch is the source coherence divergence less its retained counterpart, hence nonnegative by data processing. In the resulting direct-sum chain rule the classical masses cancel between the joint and retained relative entropies. Every remaining conditional loss is nonnegative. This is the physical pair reduction in (229.5). A plane of zero source mass contributes zero.

For a positive tolerance $\gamma$ to be chosen, omit planes with $p_{kl}\le\gamma\sqrt\Delta$. On any omitted plane the original and decoded source each have that same trace $p_{kl}$, so their difference in trace norm is at most $2\gamma\sqrt\Delta$. The diagonal branch formula (1022.3) in dimension $d$ gives preservation of every diagonal population after decoding. On each other plane $\delta_{kl}\le\Delta/p_{kl}\le\sqrt{D_*}/\gamma$. Choose a partition by Theorem 1022.1 for that plane with coefficient $\gamma$ and this loss bound, and take the common refinement of all the plane partitions. Its cell count is bounded by a fixed product since there are at most $\binom d2$ planes. The decoder branch on either retained coordinate is the same whether it is computed in the full experiment or on the normalized plane. This follows directly from the conditional reference ratios $A_{ki}/A_k(b)$ in (1022.3). Therefore on a retained plane the actual decoded-source error for the common refinement is at most
$$
 \gamma\,p_{kl}\sqrt{\delta_{kl}}
 \le \gamma\sqrt{\Delta},
$$
by the refinement assertion of Theorem 1022.1. Consequently every plane, including the omitted ones, has error at most $2\gamma\sqrt\Delta$.

For a Hermitian residual, the sum of its absolute diagonal entries is bounded by the sum of the trace norms of its two-coordinate compressions. In each plane this follows by pinching its two diagonal entries, and every diagonal coordinate appears in at least one plane. The total of the off-diagonal trace norms is also bounded by that same sum, by testing the phase of the sole off-diagonal entry in each two-coordinate compression. These estimates apply after summation over the environmental blocks. Hence the full error is at most $4\binom d2\gamma\sqrt\Delta$, and $\gamma$ can be taken small enough. The supported diagonal decoder gives exact reverse transport of the actual benchmark in dimension $d$ and loss monotonicity follows from the physical channel. The same contractivity proof as in §1022 transfers the strict score. $\square$

## 追加锚（本行以下为增补区）

## 1024. Uniform Petz score compression for arbitrary reference qubit flags at a reference spectral floor

Let $\rho=\bigoplus_i A_i$ and $\sigma=\bigoplus_i B_i$ use common classical environment flags on a retained qubit. The blocks may be complex and non-diagonal, and $\operatorname{supp}A_i\subseteq\operatorname{supp}B_i$. Set $P=\sum_iA_i$, $Q=\sum_iB_i$, and assume $Q\ge\kappa I$ for a fixed $\kappa>0$. Use natural logarithms, full trace norms, the true loss $\Delta=D(\rho\Vert\sigma)-D(P\Vert Q)$, and the ordinary return $Y=\bigoplus_i\sqrt{B_i}Q^{-1/2}PQ^{-1/2}\sqrt{B_i}$. Write $\chi=\|[P,Q]\|_2$, with $\|\cdot\|_2$ the Hilbert–Schmidt norm.

**Lemma 1024.1 (Commutator-weighted reference dispersion).** Put $\beta_i=\operatorname{Tr}B_i$ and $\tau_i=B_i/\beta_i$ after removing zero reference blocks. Then
$$
 \chi^2\sum_i\beta_i\|\tau_i-Q\|_2^2\le C_\kappa\Delta .
\tag{1024.1}
$$
There is no positive eigenvalue assumption on $P$ or on the normalized conditional references.

*Proof.* Set $K_u=(L_Q+uR_P)^{-1}P$ and $E_i(u)=A_i-B_iK_u-uK_u A_i$. Let $w_i=(\operatorname{Tr} A_i+\beta_i)/2$. The full-space loss identity of Theorem 209.1 and the four-sample bound of Theorem 180.1 give
$$
 \sum_{u\in\{1,2,3,4\}}\sum_i \|E_i(u)\|_2^2/w_i\le C\Delta.
$$
Indeed $L_{B_i}+uR_{A_i}\le2(1+u)w_i I$ on the Hilbert–Schmidt space, and $E_i$ belongs to its range. Let $b$ run over the distinct active ratios $q_l/p_k$ and put $d(u)=\prod_b(1+u/b)$. Each active ratio is at least $\kappa$. Then $d(u)E_i(u)$ is a polynomial of degree at most three. The possible top-degree term cancels since $uK_u$ tends to the support projection of $P$, and $\operatorname{supp}A_i\subseteq\operatorname{supp}P$. The polynomial and its derivative at zero are bounded in norm by a constant times their four sample norms. Since $d(0)=1$, $d'(0)\le4/\kappa$, and $d(u)$ is bounded at the four shifts in terms of $\kappa$, this proves
$$
 \sum_i\bigl(\|E_i(0)\|_2^2+\|E_i'(0)\|_2^2\bigr)/w_i
 \le C_\kappa\Delta .
\tag{1024.2}
$$

Work on one block and omit its label. Write $C=BQ^{-1}$, $H=Q^{-1}P$, $T=Q^{-1/2}BQ^{-1/2}$ and $L=Q^{-1/2}PQ^{-1/2}$. The Sylvester equation gives $K_0=H$, $K'_0=-Q^{-2}P^2$. Thus
$$
 A=CP+E(0),\qquad
 [C,H]P=E'(0)+H E(0).
\tag{1024.3}
$$
Hermiticity of $A,B$ gives $CP-PC^*=E(0)^*-E(0)$ and $C^*=Q^{-1}C Q$. Consequently
$$
 [T,L]=Q^{-1/2}(CP-PC^*)Q^{-1/2},
 \qquad
 [T,Q^{-1}L Q]L=Q^{-1/2}[C,H]P Q^{-1/2}.
\tag{1024.4}
$$
Their norms are bounded by $C_\kappa e_0$, where $e_0=\|E(0)\|_2+\|E'(0)\|_2$.

In an eigenbasis of $L$ let $\lambda_+\ge\lambda_-\ge0$ be its eigenvalues and $g=\lambda_+-\lambda_-$. We have $\lambda_+\ge1$ since $\operatorname{Tr}(QL)=1$. If $g=0$, $\chi=0$ and the required estimate is trivial. Otherwise the first identity in (1024.4) bounds $g|T_{-+}|$. Put $J=Q^{-1}LQ$. Direct two-by-two multiplication in this basis gives
$$
 |J_{-+}|=g\,Q_{++}|Q_{-+}|/\det Q,\qquad |J_{++}-J_{--}|\le C_\kappa g.
$$
Since $\chi=\|\sqrt Q[L,Q]\sqrt Q\|_2\le\sqrt2\,g|Q_{-+}|$, we have $\chi\le C_\kappa |J_{-+}|$. In the $-+$ entry of the second identity in (1024.4), divide by $\lambda_+\ge1$. The entry of $[T,J]$ is $(T_{--}-T_{++})J_{-+}+(J_{++}-J_{--})T_{-+}$. Its second term is bounded by $C_\kappa e_0$ by the first identity. This proves
$$
 \chi\|T-(\operatorname{Tr}T/2)I\|_2\le C_\kappa e_0.
$$
Conjugating by $\sqrt Q$ and replacing the scalar by $\beta=\operatorname{Tr}B$ yields $\chi\|B-\beta Q\|_2\le C_\kappa e_0$, since the replacement size is bounded by the trace deviation from the scalar product. By the first relation in (1024.3) it also gives $\chi\|A-\beta P\|_2\le C_\kappa e_0$. These estimates use only the larger eigenvalue of $L$.

For labels with $\beta_i\ge w_i/2$, divide the squared reference estimate by $\beta_i$ and sum using (1024.2). For the other labels $\operatorname{Tr}A_i=2w_i-\beta_i$, so $\operatorname{Tr}(A_i-\beta_i P)=2(w_i-\beta_i)\ge w_i$. The source estimate and (1024.2) bound their total $\chi^2 w_i$ mass by $C_\kappa\Delta$. Since $\|\tau_i-Q\|_2\le2$ and $\beta_i\le w_i$, this part also satisfies (1024.1). $\square$

**Theorem 1024.2 (Actual bounded-output score compression).** Fix $\kappa>0$ and $0<\varepsilon<1$. For every pair above there is a deterministic environmental flag grouping $M$ into at most $C_\kappa\varepsilon^{-4}$ outputs such that
$$
 \|MY-Y_M\|_1\le\varepsilon\sqrt{\Delta},\qquad
 \|M\rho-Y_M\|_1\ge (1-\varepsilon)\|\rho-Y\|_1-\varepsilon\sqrt{\Delta},
 \qquad 0\le\Delta_M\le\Delta .
\tag{1024.5}
$$
Here $Y_M$ and $\Delta_M$ are computed from the actual grouped source and reference. The same output bound is uniform at vanishing $\chi$, vanishing $\Delta$, singular $P$, and arbitrary flag supports and probabilities. In particular for each fixed $\eta>0$ there is a cap depending only on $\kappa,\eta$ which takes every supplied strict score above $6+\eta$ in this class to a score above $6+\eta/2$.

*Proof.* Set $K=Q^{-1/2}\sqrt P$. Its norm is bounded in terms of $\kappa$. Also $\|K-K^*\|\le C_\kappa\chi$. To see this, use $\sqrt P=(P+\sqrt{\det P}\,I)/\operatorname{Tr}\sqrt P$ with $\operatorname{Tr}\sqrt P\ge1$, and compare the scalar divided differences of $x^{-1/2}$ on $[\kappa,1]$ in an eigenbasis of $Q$.

For a reference density $\tau$ put $d_\tau=\sqrt{\det\tau}$, $N_\tau=\tau+d_\tau I$, and $J_\tau=\tau K-K^*\tau+d_\tau(K-K^*)$. The two-by-two root identity gives $\sqrt\tau=N_\tau/\sqrt{1+2d_\tau}$. Its ordinary return as a function of $\tau$ is $\sqrt\tau K K^*\sqrt\tau$ without requiring $\tau$ to have marginal $Q$. Subtract the affine function $K^*\tau K$. The remaining matrix is
$$
 \sqrt\tau K K^*\sqrt\tau-K^*\tau K
   =\mathcal L_\tau(J_\tau),\qquad
 \mathcal L_\tau(Z)=\frac{[Z,K^*N_\tau]}{1+2d_\tau}.
\tag{1024.6}
$$
In fact if $U=\sqrt\tau K$, the left side is $UU^*-U^*U=[U-U^*,U^*]$. The coefficients and operator norm of $\mathcal L_\tau$ are uniformly bounded and Lipschitz as functions of $(\tau,d_\tau)$, with constants depending only on $\kappa$.

The supported ordinary amplitude estimate from §909 gives
$$
 \sum_i\|\sqrt{A_i}-\sqrt{B_i}K\|_2^2\le C\Delta.
$$
Since each $\sqrt{A_i}$ is Hermitian, the weighted squared norm of $\sqrt{\tau_i}K-K^*\sqrt{\tau_i}$ under $\beta_i$ is at most $4C\Delta$. Hence $\sum_i\beta_i\|J_{\tau_i}\|_2^2\le C'\Delta$.

Write a retained reference density as $\tau=(I+r\cdot \boldsymbol{\sigma})/2$ in Pauli coordinates, so $(r,2d_\tau)$ is on the closed upper hemisphere of the unit sphere in $\mathbb R^4$. Partition by the predicate $\|\tau_i-Q\|_2\le\kappa/2$ and by a sphere net of cardinality $O(h^{-3})$, for $0<h<1$, with diameter at most $h$ in these four coordinates. In a cell write $\bar\tau=\sum_i\lambda_i\tau_i$ with the actual reference weights $\lambda_i=\beta_i/\beta(b)$ and $\beta(b)=\sum_{i\in b}\beta_i$. Write $y_i=2d_{\tau_i}$ and $\bar y=\sum_i\lambda_i y_i$. Then
$$
 (2d_{\bar\tau})^2-\bar y^2
 =1-|\bar r|^2-\bar y^2
 =\sum_i\lambda_i\bigl(|r_i-\bar r|^2+|y_i-\bar y|^2\bigr)\le h^2.
$$
Both $d_{\bar\tau}$ and $\bar y$ are nonnegative. It follows that $|d_{\bar\tau}-d_{\tau_i}|=O(h)$ in every cell, even if a conditional reference is singular. Subtract the grouped sum from the recalculated return and use (1024.6). After division by $\beta(b)$ the drift is
$$
 \sum_i\lambda_i(\mathcal L_{\bar\tau}-\mathcal L_{\tau_i})(J_{\tau_i})
 +\mathcal L_{\bar\tau}\bigl((d_{\bar\tau}-\sum_i\lambda_i d_{\tau_i})(K-K^*)\bigr).
\tag{1024.7}
$$
The first term after summing cells has trace norm at most $C_\kappa h\sqrt\Delta$ by the coefficient bound in these four coordinates and the amplitude estimate. On cells in the near-$Q$ part, the determinant root has bounded second derivative on the convex set $\|\tau-Q\|_2\le\kappa/2$. Taylor expansion about the actual mean cancels the first derivative. Thus the absolute Jensen difference is at most $C_\kappa h\sum_i\lambda_i\|\tau_i-\bar\tau\|_2$. The sum of these terms with weights $\beta(b)$, multiplied by $\|K-K^*\|$, is at most $C_\kappa h\sqrt\Delta$ by (1024.1) and Cauchy–Schwarz. For example each mean's squared deviations sum to at most the squared deviations from $Q$. This estimate also holds when $\chi=0$ because then the factor $K-K^*$ vanishes.

On the remaining cells the absolute Jensen difference is at most $Ch$. Their total weight is at most $\min(1,C_\kappa\Delta/\chi^2)$ by (1024.1) if $\chi>0$. After multiplication by $C_\kappa\chi$ their summed contribution is at most $C_\kappa h\sqrt\Delta$. When $\chi=0$ the contribution again vanishes. Therefore the full recomputation drift in (1024.5) is bounded by $C_\kappa h\sqrt\Delta$. The proof works for every refinement of the reference partition.

Refine by the sign of each $A_i-Y_i$. For semidefinite residuals the tests $I$ and $-I$ are exact. For an indefinite residual write it as $a_iI+b_i\cdot\boldsymbol{\sigma}$ with $|b_i|>|a_i|$. The optimal sign is $(b_i/|b_i|)\cdot\boldsymbol{\sigma}$, and a nearest unit vector $n_i$ in a sphere net of radius $\sqrt{2\varepsilon}$ gives pairing $2n_i\cdot b_i\ge(1-\varepsilon)2|b_i|$. Such a net in the unit sphere of $\mathbb R^3$ has cardinality $O(\varepsilon^{-1})$. Use the common representative as the test on each grouped output cell. By trace duality the actual encoded contrast has norm at least $(1-\varepsilon)\sum_i\|A_i-Y_i\|_1$. Take $h=c_\kappa\varepsilon$ sufficiently small that the recomputation drift is at most $\varepsilon\sqrt\Delta$. The product of the two net counts gives $C_\kappa\varepsilon^{-4}$. All groups act on the original environment flags. Physical data processing and exact preservation of $P,Q$ give loss monotonicity.

For strict transfer choose $(1-\varepsilon)\sqrt{6+\eta}-\varepsilon>\sqrt{6+\eta/2}$. The compressed contrast is then greater than $\sqrt{(6+\eta/2)\Delta}$. Zero compressed loss would give zero compressed contrast by supported Petz equality. Hence the actual recomputed score on the finite output exceeds $6+\eta/2$. $\square$

## 追加锚（本行以下为增补区）

## 1025. Schur complement variance and the entropy removed by flag grouping

Use a retained qubit with basis $h,\ell$, a finite environment $E=\bigoplus_g E_g$, and a fixed positive definite reference profile $W=\bigoplus_g W_g$ in that environmental decomposition. The blocks on each $H\otimes E_g$ are
$$
W_g=\begin{pmatrix}A_g&Z_g\\Z_g^*&D_g\end{pmatrix}>0,\qquad
\operatorname{Tr}_E W=I_2.
$$
Here $Z_g$ can be complex and nonnormal. Use $\Sigma_s=(\sqrt{Q_s}\otimes I)W(\sqrt{Q_s}\otimes I)$ with $Q_s=\operatorname{diag}(1,s)/(1+s)$ for $s>0$. The source $\rho=\bigoplus_g\rho_g$ is any density in the same decomposition, with actual marginal $P=\operatorname{Tr}_E\rho$. It can be singular, correlated within a block, and dependent on $s$. The environmental CPTP map $M$ records $g$ and traces out $E_g$. Singletons are allowed, so the channel can keep unmerged classical flags. Write $F_g=\operatorname{Tr}_{E_g}\rho_g$, $m_g=\operatorname{Tr}F_g$, $u_g=(F_g)_{\ell\ell}$. Use natural logarithms and unhalved trace norm. For positive unnormalized arguments use $D(X\Vert Y)=\operatorname{Tr}X(\log X-\log Y)$ with the zero-source contribution zero.

Set
$$
\begin{aligned}
a_g&=\operatorname{Tr}A_g,& b_g&=\operatorname{Tr}Z_g,& d_g&=\operatorname{Tr}D_g,\\
S_g&=D_g-Z_g^*A_g^{-1}Z_g,& C_g&=\operatorname{Tr}S_g,&
c_g&=d_g-|b_g|^2/a_g.
\end{aligned}
$$
All $a_g,C_g,c_g$ are positive. In particular
$$
c_g-C_g=\left\|A_g^{-1/2} Z_g-\frac{b_g}{a_g}A_g^{1/2}\right\|_2^2.
\tag{1025.1}
$$
Define nonnegative cell budgets
$$
\begin{aligned}
x_g&=D(\rho_g\Vert\operatorname{diag}(A_g,S_g))
        -D(F_g\Vert\operatorname{diag}(a_g,C_g)),\\
y_g&=u_g\log(c_g/C_g).
\end{aligned}
\tag{1025.2}
$$

**Theorem 1025.1 (True entropy and ordinary Petz decoding at reference collapse).** Let $\Delta_s=D(\rho\Vert\Sigma_s)-D(P\Vert Q_s)$ and $\Delta_{M,s}=D(M\rho\Vert M\Sigma_s)-D(P\Vert Q_s)$. Then
$$
\Delta_s-\Delta_{M,s}=\sum_g(x_g+y_g)+O_W(\sqrt{s}|\log s|).
\tag{1025.3}
$$
The completed ordinary Petz decoder of $M$ at $\Sigma_s$ converges, in its action on each flagged matrix, to a CPTP decoder $\mathcal L$. Let $\mathcal V_g$ be the ordinary decoder of partial trace for the diagonal reference $\operatorname{diag}(A_g,S_g)$. On source block $F_g$,
$$
\begin{aligned}
F\big(\mathcal V_g(F_g)/m_g,\mathcal L_g(F_g)/m_g\big)
 &\ge 1-\frac{u_g}{m_g}\left(1-\sqrt{C_g/c_g}\right)
 \ge e^{-y_g/(2m_g)},\\
\big\|\mathcal V_g(F_g)-\mathcal L_g(F_g)\big\|_1
 &\le 2\sqrt{m_g y_g}.
\end{aligned}
\tag{1025.4}
$$
Zero-source cells are omitted from normalized formulas. The matrix limit and the additive error in (1025.3) are uniform over all choices of source for this fixed $W$. The coefficient four for squared norm in (1025.4) is sharp.

*Proof.* Work on one cell and drop its subscript. Let $H_s=\left(\begin{smallmatrix}A&\sqrt s Z\\\sqrt s Z^*&sD\end{smallmatrix}\right)$. The graph of the low spectral subspace is the graph from the low coordinate to the high of a matrix $X=-\sqrt{s}A^{-1}Z+O_W(s)$. Indeed for $t=\sqrt s$ the equation $AX+tZ=X(tZ^*X+t^2D)$ has an analytic solution with $X(0)=0$ by the implicit function theorem, since the derivative in $X$ is left multiplication by $A$. The graph is invariant under the Hermitian matrix. Its spectrum is of order $s$, while the complementary spectrum converges to the positive spectrum of $A$. The first derivative of $X$ is $-A^{-1}Z$. In the normalized graph frame $\binom{X}{I}(I+X^*X)^{-1/2}$ the restriction of $H_s$ is $sS+O_W(s^{3/2})$. This follows by conjugating $tZ^*X+t^2D$ by $(I+X^*X)^{1/2}$. In the complementary normalized graph frame it is $A+O_W(s)$. The combined unitary is $I+O_W(\sqrt s)$. The logarithm is norm Lipschitz on a fixed positive spectral interval by its resolvent formula. Subtracting the divergent low-coordinate scalar and the common normalization therefore gives
$$
\log\big(H_s/(1+s)\big)
 =\operatorname{diag}(\log A,\log S)
  +(\log s)\Pi_\ell-\log(1+s)I+O_W(\sqrt s|\log s|).
\tag{1025.5}
$$
The same argument on $\operatorname{Tr}_E H_s$ gives low coefficient $c$. Taking trace pairings with $\rho_g,F_g$ cancels the terms in $\log s$ and $\log(1+s)$ exactly. The difference of the two resulting diagonal log pairings contributes $u\log(c/C)$ as in (1025.2). Equation (1025.1) follows by expanding the Hilbert–Schmidt square. Data processing for the diagonal reference gives $x\ge0$, by dividing the reference by its positive trace on both sides. The error in (1025.5), summed against source traces, proves (1025.3).

Write the root of $H_s$ as $\left(\begin{smallmatrix}X_s&\sqrt s M_s\\\sqrt s M_s^*&\sqrt s N_s\end{smallmatrix}\right)$. Squaring gives $X_s^2+sM_sM_s^*=A$, $X_sM_s+\sqrt s M_sN_s=Z$, and $M_s^*M_s+N_s^2=D$. Boundedness from the last equation and uniqueness of positive roots first give $X_s\to\sqrt A$, then $M_s\to A^{-1/2}Z$ and $N_s\to\sqrt S$. Thus $\sqrt{\Sigma_{s,g}}(Q_s^{-1/2}\otimes I)$ tends to
$$
T=\begin{pmatrix}\sqrt A&A^{-1/2}Z\\0&\sqrt S\end{pmatrix}.
$$
The corresponding retained matrix tends to $T_0=\left(\begin{smallmatrix}\sqrt a&b/\sqrt a\\0&\sqrt c\end{smallmatrix}\right)$. In an orthonormal basis of $E_g$ write $J_k=I_2\otimes|k\rangle$. The finite $s$ ordinary decoder's Kraus matrices are $\sqrt{\Sigma_{s,g}}J_k(\operatorname{Tr}_{E_g}\Sigma_{s,g})^{-1/2}$. By inserting the two factors in $Q_s$ they tend to $L_k=T J_k T_0^{-1}$. In particular $\sum_k L_k^*L_k=I_2$ since $\sum_k J_k^*T^*TJ_k=\operatorname{Tr}_E W_g=T_0^*T_0$.

The ordinary diagonal decoder has Kraus matrices
$$
V_k=
\begin{pmatrix}
A^{1/2}|k\rangle/\sqrt a&0\\
0&S^{1/2}|k\rangle/\sqrt C
\end{pmatrix}.
$$
The triangular decoder has the same first column, upper part of its second column $(A^{-1/2}Z-(b/a)A^{1/2})|k\rangle/\sqrt c$, and lower part $S^{1/2}|k\rangle/\sqrt c$. Summing products gives $\sum_k V_k^*L_k=\operatorname{diag}(1,\sqrt{C/c})$. The off-diagonal term vanishes by $\operatorname{Tr}Z-(b/a)\operatorname{Tr}A=0$. Applying these two Stinespring isometries to a common purification of $F_g/m_g$ supplies the first lower bound in (1025.4). Weighted arithmetic–geometric mean gives the second lower bound. Fuchs–van de Graaf and $1-e^{-v}\le v$ give the norm estimate.

For sharpness take one cell with two one-dimensional flags of profile $W_\pm=\frac12\left(\begin{smallmatrix}1&\pm z\\\pm z&1\end{smallmatrix}\right)$, $0<z<1$, and $\rho_\pm=\frac12|\ell\rangle\langle\ell|$. Here $m=u=1$, $x=0$, $c=1$, $C=1-z^2$, and the diagonal decoder recovers the source exactly. The triangular decoder replaces the low basis vector on each flag by the unit vector $(\pm z,\sqrt{1-z^2})$. The full trace distance is $2z$ and $4z^2/[-\log(1-z^2)]\to4$. $\square$

**Corollary 1025.2 (Certified loss of recomputed contrast and tensor comparison).** In each nonsingleton erased cell with diagonal $F_g$,
$$
D(\rho_g\Vert\mathcal V_g(F_g))=x_g,\qquad
\|\rho_g-\mathcal L_g(F_g)\|_1
 \le\sqrt{2m_gx_g}+2\sqrt{m_g y_g}
 \le\sqrt{6m_g(x_g+y_g)}.
\tag{1025.6}
$$
Let $e_s$ and $e_{M,s}$ denote the actual ordinary residual norms before and after grouping. When all changed cells satisfy this diagonality condition, put $t=\sum_{\rm changed} m_g$ and $d=\sum_g(x_g+y_g)$. Then
$$
 e_s-e_{M,s}\le\sqrt{6td}+o_W(1).
\tag{1025.7}
$$
This uses diagonality only on cells being erased. For a fixed source in the limiting model, a positive-loss experiment scoring above $6+\eta$ retains score above $6+\eta/2$ after these erasures if $6t\le\eta/2$.

For a diagonal cell with $m_g>0$, let $r=x_g/m_g$ and $v=y_g/m_g$. The normalized source and its triangular decode have fidelity at least
$$
f(r,v)=\max\big\{0,e^{-(r+v)/2}-\sqrt{(1-e^{-r})(1-e^{-v})}\big\}.
\tag{1025.8}
$$
Consequently the optimal equal-prior advantage for distinguishing their $N$-copy products is at most $\sqrt{1-f(r,v)^{2N}}/2$. This is the experiment given by the actual limiting ordinary decoder on the physical compressed source.

*Proof.* On the retained diagonal source support, $\mathcal V_g(F_g)=\operatorname{diag}((F_g)_{hh} A_g/a_g,(F_g)_{\ell\ell}S_g/C_g)$. Taking the log trace proves the identity in (1025.6), also at a zero population since positivity forces support on the other coordinate. Apply normalized Pinsker with the common mass $m_g$, then (1025.4) and Cauchy–Schwarz. The actual ordinary decoder sends the recomputed return to the old return exactly. This follows directly by inserting its Kraus matrices into the root formula and using that the environment channel fixes $P,Q_s$. Contractivity and the triangle inequality then give $e_s-e_{M,s}\le\|\rho-\mathcal D_s(M\rho)\|_1$. Summing (1025.6) and using fixed-profile norm convergence gives (1025.7). In the limiting model $\Delta_M=\Delta-d$. If $e_M^2\le(6+\eta/2)(\Delta-d)$, Cauchy–Schwarz applied to $e\le e_M+\sqrt{6td}$ implies $e^2\le(6+\eta/2+6t)\Delta$. The strict input score excludes this inequality and also rules out $\Delta_M=0$ with $e_M=0$. The limiting zero-loss implication for the compressed experiment follows by erasing all compressed flags as one cell, as shown next.

To see the general zero-loss implication, apply the same limit to the one-cell profile of the compressed reference. In that cell $\Delta_M^0=x+y$ with $x,y$ as in (1025.2). If both vanish, the diagonal Petz decoder of the faithful diagonal reference recovers the source by equality in relative-entropy data processing. Bound (1025.4) makes the triangular and diagonal decoders agree on $P$. The triangular return is the actual limiting ordinary return, so $e_M=0$. This argument allows non-diagonal $P$. For (1025.8) use the entropy lower bound on fidelity for the first comparison and (1025.4) for the second. The Bures angle triangle inequality gives (1025.8). Fidelity multiplies over copies, and the Holevo–Helstrom formula and Fuchs–van de Graaf give the advantage. $\square$

The fixed-profile convergence allows arbitrary coherent states and reference operators within each environmental cell. Its errors depend on the profile, so a joint limit where the profile changes and the true loss tends to zero requires a separate loss-relative estimate. The bridge payment here uses the low source population and the Schur variance with weight on $Z_g/A_g$. For a group of scalar flags with individual upper weights $\alpha_i$ and bridges $b_i$, it is the variance of $b_i/\alpha_i$ weighted by $\alpha_i$. [Earlier reference-collapse obstruction, §935](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_XII.md#935-nonproduct-cq-references-quantum-output-obstruction-to-ordinary-petz-recomputation) · [Signed erasure comparison, §525](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_VI.md#525-score-only-erasure-with-correlated-tails-and-unequal-weights)

## 追加锚（本行以下为增补区）

## 1026. A physical qutrit lower bound from two collapsing directions

Use the convention $C(d)=\sup \|\rho-\mathcal R_{\sigma}(P)\|_1^2/\Delta$, where the reference retained marginal has rank $d$, the source is supported, $\Delta=D(\rho\Vert\sigma)-D(P\Vert Q)>0$, and the Petz map is the ordinary one for the actual physical channel. All trace norms are unhalved.

**Theorem 1026.1 (Two-flag lower bound and its dimension dependence).** For each $d\ge2$ one has $C(d)\ge4(d-1)$. The lower bound uses the physical partial trace with two classical environmental flags and a faithful reference. A rank-one retained source suffices and a faithful source can also approach the bound. In particular $C(3)\ge8$, and finite faithful qutrit experiments achieve scores strictly above six.

*Proof.* Set $k=d-1$ and split the retained space as one high direction and $k$ low directions. Choose $a=1/2$, a positive diagonal $k$-by-$k$ matrix $c$ with entries $c_j$, and $w_j=\sqrt{c_j}$, $v_j=1/\sqrt{k}$. Let $0<\varepsilon<1/k$, $H=ww^*$ and $C=c-\varepsilon H$. Positivity follows from $c^{-1/2}Hc^{-1/2}=\mathbf1\mathbf1^*$. Take the two reference and source blocks
$$
 B_\pm(s)=\frac{1}{2(a+s\operatorname{Tr}c)}
      \begin{pmatrix}
        a&\pm\sqrt{s a\varepsilon}\,w^*\\
        \pm\sqrt{s a\varepsilon}\,w&sc
      \end{pmatrix},
 \qquad A_\pm=P/2,\qquad P=|(0,v)\rangle\langle(0,v)|.
$$
The two references are faithful by the Schur complement $sC$. Their actual marginal is $Q_s=\operatorname{diag}(a,sc)/(a+s\operatorname{Tr}c)$. This is the two-flag group of §1025 normalized as one experiment. Dividing both joint and retained reference by the same normalizer leaves the true entropy loss and the actual return invariant.

Apply the high/low graph and root arguments of §1025. They use matrices on the two coordinate spaces and apply to these block sizes. At fixed $\varepsilon,c$, the original conditional low logarithms after cancelling $\log s$ use $\log(C/2)$. The retained log uses $\log c$. The two source entropy terms add to $-\log 2$ and cancel the extra $+\log 2$ in the reference-log difference. The true loss limit is
$$
 y=\langle v,(\log c-\log C)v\rangle .
$$
The limiting ordinary return of the rank-one source has weight one half on each flag and unit vectors
$$
 u_\pm=(\pm\sqrt{\varepsilon}\,w^*c^{-1/2}v,\ C^{1/2}c^{-1/2}v).
$$
Indeed $C+\varepsilon H=c$ guarantees unit norm. These are the low columns of the triangular factor of each reference followed by the inverse root of its actual retained reference. Equivalently use the Kraus limit $T_\pm T_0^{-1}$ in §1025, with $T_0=\operatorname{diag}(\sqrt a,\sqrt c)$ and the factor $1/\sqrt2$ in $T_\pm$. The squared full trace error is
$$
 4\big(1-|\langle v,C^{1/2}c^{-1/2}v\rangle|^2\big).
$$
For the square-root derivative $K=\mathrm D\sqrt{\cdot}_c[H]$, the Sylvester equation gives $Kc^{-1/2}+c^{-1/2}K=c^{-1/2}Hc^{-1/2}$. Thus the real overlap is $1-k\varepsilon/2+O_c(\varepsilon^2)$. The log derivative has diagonal entries one and off-diagonal entries $\sqrt{c_ic_j}(\log c_i-\log c_j)/(c_i-c_j)$, with the continuous extension at equality. Hence
$$
 y=L_c\varepsilon+O_c(\varepsilon^2),\qquad
 L_c=1+\frac2k\sum_{i<j}\sqrt{c_ic_j}\frac{\log c_i-\log c_j}{c_i-c_j}.
$$
First take $s\downarrow0$ at fixed $\varepsilon,c$, then $\varepsilon\downarrow0$ at fixed $c$. The score tends to $4k/L_c$. Taking pairwise separated $c_i$ on a geometric scale makes each divided difference contribution tend to zero, since a contribution for ratio $r\in(0,1)$ is $\sqrt r\log(1/r)/(1-r)$. This establishes the lower bound with finite positive losses. The finite-s witnesses follow by these ordered choices. In the qutrit case $c=\operatorname{diag}(r/2,1/2)$ gives $L_c=1+\sqrt r\log(1/r)/(1-r)$, so the choice $r=1/4096$ already has $4k/L_c>6$.

At each chosen finite parameter tuple the relative entropies and the ordinary return are continuous in the source on the fixed faithful reference supports. Replacing $P$ by $(1-\delta)P+\delta Q_s$ in each source flag gives a faithful product source with its actual corresponding marginal and an arbitrarily small change in score. $\square$

**Corollary 1026.2 (Exact collective testing for the same flags).** For the pure retained source of Theorem 1026.1, let $\xi_s$ be the modulus of the conditional pure-state overlap in either flag. At every finite $s,\varepsilon,c$ the optimal equal-prior advantage for $N$ copies is
$$
 \frac12\sqrt{1-\xi_s^{2N}} .
$$
At fixed $c$, choose a sequence $\varepsilon_N\downarrow0$, $s_N\downarrow0$ with $N\Delta_N\to\lambda$ for $\lambda>0$, by taking $\varepsilon_N=\lambda/(NL_c)$ and choosing $s_N$ with entropy and angle errors $o(\varepsilon_N)$. Then the advantage tends to $\frac12\sqrt{1-\exp(-k\lambda/L_c)}$.

*Proof.* The return is pure in each flag because $P$ is rank one. Its flag mass is one half, since the expectation of $Q_s^{-1/2}B_\pm(s)Q_s^{-1/2}$ on $(0,v)$ is one half regardless of the signed bridge. The conditional vectors on the two flags are conjugate by changing the sign on the high retained coordinate, which fixes the source. Both overlaps therefore have the same modulus. Each product flag has the same two probability weights across the hypotheses and conditional overlap of modulus $\xi_s^N$. Trace-norm additivity and the pure-state formula give the finite-$N$ expression. The ordered expansions in Theorem 1026.1 give $1-\xi_{s_N}^2=(k/L_c)\Delta_N+o(\Delta_N)$. $\square$

The same construction can be included as one erased cell in a larger experiment with reference effects summing to identity. Use effects equal to one half of the displayed unscaled profile with $0<c<I$, add the faithful pad $\operatorname{diag}(1-a,I-c)$, and put zero source on the pad. Keeping the pad while erasing the two signed flags gives the identical local decoder and true removed entropy. A universal coefficient for the squared trace reconstruction error divided by that removed entropy must therefore be at least $4k$ at low-band dimension $k$. The exact values of $C(2)$ and $C(3)$ remain open. [Earlier linear lower-order family, §453](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_V.md#453-linear-retained-rank-dependence-at-pure-output)

## 追加锚（本行以下为增补区）

## 1027. Sharp finite entropy bound for the matrix Schur decoder

Write $\operatorname{Re} T=(T+T^*)/2$ and use full trace norms. The matrix bridge at the two-band reference collapse of §1025 is specified by $0<C\le c$ on a lower band of dimension $k$. In a fixed faithful profile with arbitrary band dimensions, the block square-root and logarithm calculations of §1025 apply with matrix-valued partial traces. In particular $S=D-Z^*A^{-1}Z$, $C=\operatorname{Tr}_E S$, and $c=d-b^*a^{-1}b$ for $(a,b,d)=\operatorname{Tr}_E(A,Z,D)$. The variance identity is $c-C=\operatorname{Tr}_E U^*U$ with $U=A^{-1/2}Z-A^{1/2}((a^{-1}b)\otimes I_E)$. The lower term in the true removed-entropy split is $y=\operatorname{Tr}F_{\ell\ell}(\log c-\log C)$ for coarse source block $F$. The diagonal and triangular decoder isometries $V,L$ have $V^*L=I_h\oplus C^{1/2}c^{-1/2}$. Summing the Kraus products gives this identity because the upper off-diagonal contains $\operatorname{Tr}_E Z-a a^{-1}b=0$.

**Lemma 1027.1 (Weighted resolvent evaluation from §§948 and 951).** Let $x_j>0$ for $1\le j\le k$ and let $b>0$. For complex coefficients $z_j$,
$$
\left|\sum_j\frac{z_j}{\sqrt{x_j}(\sqrt b+\sqrt{x_j})}\right|^2
\le k\int_0^\infty\frac{1}{b+t}\left|\sum_j\frac{z_j}{x_j+t}\right|^2\,dt.
$$
Repeated $x_j$ are allowed. This is the scalar bound (949.7). The proof below recalls the exact kernel identity (951.1) and the logistic projection argument. [Earlier evaluation and exact kernel](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_XIII.md#951-exact-paired-rows-and-the-sharp-directional-coefficient-six-for-retained-qubits)

*Proof.* Rescaling reduces to $b=1$. Write $G(x,y)=\int_0^\infty [(1+t)(x+t)(y+t)]^{-1}\,dt$ and $G_0(x,y)=\int_0^\infty[(x+t)(y+t)]^{-1}\,dt$. The identity
$$
(1+\sqrt x)(1+\sqrt y)G(x,y)=G_0(x,y)+2G(\sqrt x,\sqrt y)
$$
is valid as a kernel. To check it off the diagonal use $h(x)=\log x/(x-1)=\int_0^\infty [(x+t)(1+t)]^{-1}\,dt$. Put $x=u^2,y=v^2$. After multiplication by $x-y$, the difference between the left term and $G_0$ is $(u+v)(2\log v/(v-1)-2\log u/(u-1))$. Divide by $(u+v)(u-v)$ and extend by continuity at coincidences and at one. The final kernel $G$ is positive by its Gram integral.

The normalized kernel $K(x,y)=\sqrt{xy}\,G_0(x,y)$ is the entrywise modulus square of a correlation kernel. Indeed for $r=(\log x-\log y)/2$ it is $r/\sinh r$, equal to the squared overlap of the normalized functions $t^{i\log(x)/(2\pi)}$ and $t^{i\log(y)/(2\pi)}$ in $L^2((0,\infty),e^{-t}\,dt)$ by the Gamma modulus formula. This is the logistic Gram fact in the existing evaluation theorem. The weighted sum of the outer products of $k$ such vectors has trace equal to the coefficient sum and squared Hilbert–Schmidt norm given by $K$. Trace Cauchy–Schwarz on the common range gives $kK(x_i,x_j)\succeq\mathbf1\mathbf1^*$. Combining with the kernel identity and congruence by the positive diagonal weights gives $kG(x_i,x_j)\succeq uu^*$ with $u_j=1/[\sqrt{x_j}(1+\sqrt{x_j})]$. This is the stated inequality. $\square$

**Theorem 1027.2 (Optimal finite matrix comparison).** For all $0<C\le c$ in $M_k$,
$$
2\big(I-\operatorname{Re}(C^{1/2}c^{-1/2})\big)
\le k(\log c-\log C).
$$
The coefficient $k$ is optimal. For a coarse block of mass $m>0$, the two actual limiting decoded states have normalized root fidelity at least $\max(0,1-ky/(2m))$ and squared full trace error at most $4kmy$. The latter coefficient is optimal for physical two-band bridges.

*Proof.* Let $H=c-C$ and $D_0=\sqrt c-\sqrt C$. If $R_t=(c+tI)^{-1}$ and $S_t=(C+tI)^{-1}$, the resolvent identity gives
$$
Y=\log c-\log C
=\mathrm D\log_c[H]+\int_0^\infty R_t H S_t H R_t\,dt .
$$
Indeed $S_t-R_t=R_t H R_t+R_t H S_t H R_t$. The normalized logistic Gram matrix of Lemma 1027.1 and Schur multiplication by $c^{-1/2}Hc^{-1/2}\succeq0$ give $c^{-1/2}Hc^{-1/2}\le k\,\mathrm D\log_c[H]$ in an eigenbasis of $c$.

The Sylvester equation $\sqrt C D_0+D_0\sqrt c=H$ gives
$$
\langle i_C,D_0c^{-1/2}v\rangle =
\sum_j\frac{\langle i_C,H j_c\rangle v_j}{\sqrt{x_j}(\sqrt{b_i}+\sqrt{x_j})},
$$
where $b_i,x_j$ are the eigenvalues of $C,c$ and $v_j=\langle j_c,v\rangle$. Apply Lemma 1027.1 to each row. Summing proves $c^{-1/2}D_0^2c^{-1/2}\le k\int_0^\infty R_t H S_t H R_t\,dt$. The left side of the theorem equals $c^{-1/2}(H+D_0^2)c^{-1/2}$, so adding the two estimates proves it.

For the state comparison, apply $V,L$ to a common purification of $F/m$. Its overlap has real part at least $1-ky/(2m)$ by the matrix comparison, so the root fidelity has the claimed bound. For any overlap $z$ of unit purifications, $1-|z|^2\le2(1-\operatorname{Re}z)$. Contracting the pure-state distance and restoring mass $m$ gives the squared trace bound. For sharpness use the physical two signed flags of §1026 with $C=c-\varepsilon ww^*$ and $w_i=\sqrt{c_i}$. At fixed $c$, the ratio of the two matrix quadratic forms before the coefficient is $k/L_c$ to leading order on the uniform unit vector, by the Sylvester and logarithmic derivatives. The signed flags give actual squared trace ratio $4k/L_c$. Separating the $c_i$ gives $L_c\to1$. $\square$

**Corollary 1027.3 (Collective comparison with the sharp small-loss rate).** For a normalized coarse source let $y$ be the sum of lower entropy contributions over its flags. The equal-prior advantage for $N$ copies of the two decoded states is at most $\tfrac12\sqrt{1-\max(0,1-ky/2)^{2N}}$. On product sequences with maximal one-copy $y$ tending to zero and total $y$ tending to $\lambda$, the limsup is at most $\tfrac12\sqrt{1-e^{-k\lambda}}$. The signed flags of §1026 approach this profile by separating the low eigenvalues and then taking the small-loss limit along fixed profiles.

*Proof.* Sum the cell fidelity bounds with weights equal to their masses. Root fidelity multiplies over products. Apply the Holevo–Helstrom formula, Fuchs–van de Graaf and the logarithmic expansion. For attainability choose a sequence of increasingly separated fixed profiles and use the finite-copy identity of §1026 with an ordered diagonal choice of parameters. $\square$

The coefficient is uniform over the matrices of the limiting bridge, with arbitrary complex coherences in the coarse source. The absolute errors in taking a physical profile to its two-band limit still depend on that profile. [Logistic evaluation in Lean](https://github.com/the-omega-institute/trureturing/blob/dev/D5/S3/Analytic/PetzLogisticEvaluation.lean) · [Physical realizing family](#1026-a-physical-qutrit-lower-bound-from-two-collapsing-directions)

## 追加锚（本行以下为增补区）
