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
