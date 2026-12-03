# Wu’s all-real-exponent repeated-middle inequality and four-root thickening

> This volume uses the Theory repository’s `generic-v1` format. Once published, its existing bytes and numbering are preserved; corrections and extensions follow the final append anchor. It is ordinary mathematical reference material for trureturing. Formal proof status is determined by the main repository’s frozen declarations, not by this manuscript.

## 1. Scope, relation to the cubic volume, and provenance

For two anticommuting modes, Wu’s proposed inequality (3.54) holds on the entire repeated-middle spectral family for every real exponent $1<s<\infty$, every finite pair $0\le\beta_w\le\beta_c$, and every complex eigenframe. The proof retains the actual colder-cap coefficient $A_s(\beta_c)$. A comparison that opens one middle root gives a quantitative region with four distinct roots. In particular, for independently varying parameters

$$
\begin{gathered}
1\le\beta_w\le2,\qquad 3\le\beta_c\le4,\qquad 2\le s\le4,\\
h>0,\quad U\in U(4),\quad 0\le m\le\tfrac12,\quad
\tfrac{9999}{10000}\le y\le x\le1,\\
M=hU\operatorname{diag}(m,y,x,1)U^\ast,\qquad
X=D^{-1/(2s)}MD^{-1/(2s)},
\end{gathered}
$$

the physical deficit defined in §2 satisfies $\Delta_s(X)>h^s/100$.

This is a linked continuation of [the cubic and unequal-temperature volume][predecessor], particularly its §§35–36. The older volume is preserved. The new argument replaces the cubic cell expansion by a real-power identity; it does not infer a noninteger result from polynomial algebra. The unrestricted two-mode four-root problem outside the proved regions, and Wu’s all-mode, all-sign target, remain outstanding. Requests [#1144][request1144] is the primary advancement thread; [#1148][request1148] is a related cross-reference, not a second completion claim.

The proof author is the separate Codex CLI session `01a23819-ef98-74a1-a318-a6a20563e019`, using `gpt-6.1-sol`, whose complete [author proof][author] is retained byte for byte. The independent mathematical review is the separate Codex CLI session `01a23828-a2e4-72f3-932d-3560e5304e13`, also using `gpt-6.1-sol`. Its [derivation][audit], [verdict][verdict], [replay program][replay], and [recorded result][replay-result] are retained. The review followed the fixed author proof and approved the new claims without a mathematical repair. These were sequential author and reviewer roles in the same model family, not blind reviews by different model families.

This manuscript’s editorial session organizes those attributed arguments using `theory-volume-template` and `codex-theory-ingest`. It supplies exposition, dependency links, and publication packaging. It claims neither independent mathematical authorship nor a new independent referee verdict. No Lean acceptance is claimed for the new theorems. The author’s reported checks, the reviewer’s executed replay, and this editorial draft are distinct records.

The drafting baseline is Theory `dev` at `c8d7ec5601166c79e7b86946a4c05ff7e4c7c88f`. The author and reviewer’s main-repository comparison used `9fa67256b1c255c58d0297ff05490ea22b119070`; that separate pin is not a Theory publication revision. Section 10 specifies the source and verification boundaries.

## 2. Exact physical normalization

**Definition 2.1 (two-mode CAR system).** Fix finite $0\le\beta_w\le\beta_c$ and a real $1<s<\infty$. All logarithms are natural and all traces are ordinary, unnormalized matrix traces. Set

$$
\begin{gathered}
s'=\frac{s}{s-1},\qquad
a_j=\frac1{1+e^{\beta_j}},\quad b_j=1-a_j,\quad
d_j=\operatorname{diag}(a_j,b_j),\\
D=d_w\otimes d_c,\qquad G=D^{1/(2s)},\qquad
M=GXG,\quad T=\operatorname{Tr}M^s,\qquad X\ge0.
\end{gathered} \tag{2.1}
$$

In occupation order $00,01,10,11$, with matrix indices $0,1,2,3$, use the literal jumps

$$
\begin{gathered}
e=|0\rangle\langle1|,\qquad Z=\operatorname{diag}(1,-1),\\
J_w=e\otimes I=E_{02}+E_{13},\qquad
J_c=Z\otimes e=E_{01}-E_{23},\qquad N_j=J_j^\ast J_j,\\
K_J(X)=\tfrac12\{J^\ast J,X\}-J^\ast XJ,\qquad
L(X)=\sum_{j=w,c}\bigl(2a_jK_{J_j}(X)+2b_jK_{J_j^\ast}(X)\bigr).
\end{gathered} \tag{2.2}
$$

Thus $N_w=\operatorname{diag}(0,0,1,1)$ and $N_c=\operatorname{diag}(0,1,0,1)$. Each jump is an isometry from its occupied plane to its empty plane, zero on the latter. The jumps satisfy the CAR relations, including the relation with the adjoints. The minus sign in $J_c$ is part of the theorem.

**Definition 2.2 (source deficit and coefficient).** Let $f(u)=u\log u$ for $u>0$, with $f(0)=0$, and use spectral functional calculus for matrices. Define

$$
\begin{aligned}
H_D(M)&=\operatorname{Tr}f(M^s)-f(T)-\operatorname{Tr}(M^s\log D),\\
E_j(M)&=\frac{ss'}4\operatorname{Tr}\bigl(M^{s-1}G L_j(G^{-1}MG^{-1})G\bigr),\\
\alpha&=A_s(\beta_c),\\
A_s(v)&=\frac{ss'\sinh(v/(2s))\sinh(v/(2s'))}{v\sinh(v/2)}\quad(v>0),
\qquad A_s(0)=\tfrac12,\\
\Delta_s(X)&=\sum_{j=w,c}E_j(M)-\alpha H_D(M).
\end{aligned} \tag{2.3}
$$

Here $L_j$ denotes the corresponding summand of (2.2). We also write $\Phi_s(M)=\Delta_s(G^{-1}MG^{-1})$. In all statements the coefficient uses the actual colder parameter $\beta_c$, even when both caps vary independently.

For $M\ne0$, writing $D_{\rm rel}$ for quantum relative entropy gives

$$
H_D(M)=T D_{\rm rel}(M^s/T\,\|\,D). \tag{2.4}
$$

In particular, the mass term $-f(T)$ and the Gibbs field $-\operatorname{Tr}(M^s\log D)$ are both present. Under $M\mapsto hM$, $h>0$, the terms involving $\log(h^s)$ cancel, so

$$
\Phi_s(hM)=h^s\Phi_s(M). \tag{2.5}
$$

At zero the deficit is zero. Matrix powers with positive exponent and $f$ extend continuously to zero roots. These facts also give joint continuity on compact exponent intervals contained in $(1,\infty)$, with finite caps.

The conventions (2.1)–(2.3) are those of Wu v1 (2.1), (2.4), and (3.54)–(3.55), in the displayed occupation realization of the signed-spin generator. At $s=3$ the energy prefactor is $9/8$, and

$$
A_3(3\log R)=\frac{3(R^2-1)}{4(R^2+R+1)\log R},\qquad A_3(0)=\tfrac12. \tag{2.6}
$$

## 3. Coefficient order and directed real-power energy

**Lemma 3.1 (cold-cap ordering).** For every $s>1$, $A_s$ decreases strictly on $[0,\infty)$, with

$$
\frac1{2+v/2}\le A_s(v)\le\tfrac12\qquad(v\ge0). \tag{3.1}
$$

Proof. For $v>0$ the hyperbolic addition formula gives

$$
\frac1{A_s(v)}=
\frac{v}{ss'}\left(\coth\frac{v}{2s}+\coth\frac{v}{2s'}\right).
$$

The derivative of $v\coth(v/k)$ is positive: after multiplication by $\sinh^2(v/k)$ its sign is that of $\sinh(v/k)\cosh(v/k)-v/k>0$. The limit of the displayed reciprocal at zero is $2$. Since $\coth z\le1+1/z$ for $z>0$,

$$
2\le\frac1{A_s(v)}\le2+\frac{2v}{ss'}\le2+\frac v2,
$$

using $ss'=s^2/(s-1)\ge4$. This proves the bounds and strict order. In particular $A_s(\beta_w)\ge A_s(\beta_c)=\alpha$. $\square$

**Lemma 3.2 (directed cell identity).** Fix either of the literal jumps in (2.2). Set $t=e^{\beta_j/s}$ and $\gamma=ss'/[2(1+t^s)]$. For every complex unitary $U$ and roots $x_i\ge0$, let

$$
M=U\operatorname{diag}(x_i)U^\ast,\qquad
w_{ik}=|(U^\ast J_jU)_{ik}|^2.
$$

Then

$$
\begin{aligned}
E_j(M)&=\sum_{i,k}C_j(x_i,x_k)w_{ik},\\
C_j(u,v)&=\gamma(tu-v)\bigl((tu)^{s-1}-v^{s-1}\bigr)\\
&=\gamma\bigl(t^su^s+v^s-t^{s-1}u^{s-1}v-tu v^{s-1}\bigr).
\end{aligned} \tag{3.2}
$$

The first slot is the target of the lowering jump and the second its source.

Proof. Since $GJ_jG^{-1}=t^{-1/2}J_j$ and $b_j=a_jt^s$, direct sandwiching gives

$$
G L_j(G^{-1}MG^{-1})G
=a_j\{N_j,M\}+b_j\{I-N_j,M\}
-2a_jtJ_j^\ast MJ_j-2a_jt^{s-1}J_jMJ_j^\ast.
$$

Let $v_i$ be the columns of $U$ and $\nu_i=\langle v_i,N_jv_i\rangle$. The column sums of $w$ are $\nu_k$ and its row sums are $1-\nu_i$. Contracting with $(ss'/4)M^{s-1}$ therefore gives (3.2). This derivation uses no commutation of $M$ with $D$. It remains valid at zero roots because $s-1>0$. At $s=3$ the cell is $\gamma(tu-v)^2(tu+v)$. $\square$

## 4. Exact repeated-middle decomposition

**Definition 4.1 (auxiliary qubits and interaction coefficients).** Normalize the largest root to one and write

$$
M=nI+(m-n)P_-+(1-n)P_+,
\qquad 0\le m\le n\le1, \tag{4.1}
$$

where $P_-,P_+$ are arbitrary orthogonal complex rank-one projections. Choose their unit vectors $v_-,v_+$, and set $z_-=m,z_+=1$. For each physical mode separately, define

$$
\begin{aligned}
\nu_i&=\langle v_i,N_jv_i\rangle,
&w_{ik}&=|\langle v_i,J_jv_k\rangle|^2,\\
K_{ik}^{(j)}&=\gamma_j\bigl[
t_j^{s-1}(z_i^{s-1}-n^{s-1})(z_k-n)
+t_j(z_i-n)(z_k^{s-1}-n^{s-1})\bigr],\\
\xi_{j,i}&=\begin{pmatrix}\sqrt{1-\nu_i}\\\sqrt{\nu_i}\end{pmatrix},
&B_{j,i}&=nI_2+(z_i-n)\xi_{j,i}\xi_{j,i}^\ast,
\qquad i,k\in\{-,+\}.
\end{aligned} \tag{4.2}
$$

Here $t_j=e^{\beta_j/s}$ and $\gamma_j=ss'/[2(1+e^{\beta_j})]$. The two spectra are $(m,n)$ and $(n,1)$. On each auxiliary qubit the jump is $e$, the density is $d_j$, and its rates are $2a_j,2b_j$.

**Lemma 4.2 (one-mode comparison with exact slack).** For (4.1)–(4.2) the original signed energy satisfies

$$
\begin{aligned}
E_j(M)&=E_j(B_{j,-};e)+E_j(B_{j,+};e)+L_j,\\
L_j&=\sum_iK_{ii}^{(j)}\bigl[\nu_i(1-\nu_i)-w_{ii}\bigr]
-\sum_{i\ne k}K_{ik}^{(j)}w_{ik}\ge0.
\end{aligned} \tag{4.3}
$$

The energy $E_j(B;e)$ means (2.3) in dimension two, with $G$ replaced by $d_j^{1/(2s)}$, or equivalently (3.2) for that qubit.

Proof. Monotonicity of the scalar function $u^{s-1}$ gives $K_{ii}^{(j)}\ge0$ and $K_{ik}^{(j)}\le0$ for distinct endpoints. Decompose a unit vector into the occupied and empty components of $J_j$. Cauchy–Schwarz gives

$$
|\langle v,J_jv\rangle|^2\le\nu(1-\nu). \tag{4.4}
$$

The cell identity behind the exact comparison is

$$
\begin{aligned}
&C_j(u,v)-C_j(u,n)-C_j(n,v)+C_j(n,n)\\
&\quad=-\gamma_j\bigl[
t_j^{s-1}(u^{s-1}-n^{s-1})(v-n)
+t_j(u-n)(v^{s-1}-n^{s-1})\bigr].
\end{aligned} \tag{4.5}
$$

The right side vanishes when either root equals $n$. In the full four-dimensional sum, use the row and column sums from Lemma 3.2, whose total is $2$. The terms not involving $K$ reduce to

$$
E_j(M)=\sum_{i=-,+}\bigl[(1-\nu_i)C_j(z_i,n)+\nu_iC_j(n,z_i)\bigr]
-\sum_{i,k=-,+}K_{ik}^{(j)}w_{ik}. \tag{4.6}
$$

For completeness, the constant $C_j(n,n)$ cancels: the background contributes $2C_j(n,n)$, while the two endpoint corrections subtract that amount. Thus (4.6) also covers $m=n$ or $n=1$.

Take any orthonormal pair in the empty plane of $J_j$ and pair each vector with its image under $J_j^\ast$. This gives two orthogonal reducing planes, each with jump $e$. Put the qubits (4.2) on these planes. Their endpoint occupations are the original $\nu_i$, their self weights are $\nu_i(1-\nu_i)$, and their cross-endpoint weights vanish. Subtract their version of (4.6) from the original version. The result is (4.3), with nonnegative slack by (4.4) and the signs of $K$. These are auxiliary planes for one mode at a time; no simultaneous physical replacement of both signed jumps is asserted. $\square$

**Lemma 4.3 (mass-table entropy identity).** For the auxiliary qubits define

$$
\begin{aligned}
H_j(B)&=\operatorname{Tr}f(B^s)-f(\operatorname{Tr}B^s)
-\operatorname{Tr}(B^s\log d_j),\\
F_j(B)&=E_j(B;e)-A_s(\beta_j)H_j(B),\\
p&=m^s,\qquad q=n^s,\qquad T=p+2q+1,\\
I_s(m,n)&=f(p)+2f(q)+f(T)-2f(p+q)-2f(q+1).
\end{aligned} \tag{4.7}
$$

Then $F_j(B)\ge0$, $H_j(B)\ge0$, $I_s(m,n)\ge0$, and

$$
\sum_{j=w,c}\sum_{i=-,+}H_j(B_{j,i})=H_D(M)+I_s(m,n). \tag{4.8}
$$

Moreover $I_s(m,n)=0$ exactly when $m=n^2$.

Proof. Wu v1 Theorem 3.1, with its qubit parameter equal to $\beta_j/2$ and with the two basis states interchanged, gives exactly $E_j(B;e)\ge A_s(\beta_j)H_j(B)$. The theorem is applied to the positive observable $d_j^{-1/(2s)}Bd_j^{-1/(2s)}$; continuity supplies singular $B$. No equality characterization of that theorem is required. Also $H_j(B)$ is its mass times relative entropy to $d_j$, so it is nonnegative.

The table

$$
\frac1T\begin{pmatrix}p&q\\q&1\end{pmatrix} \tag{4.9}
$$

is a probability distribution, and $I_s$ is $T$ times its mutual information. Its two marginal masses are $(p+q,q+1)/T$. Independence is equivalent to $p=q^2$, including the case $p=q=0$. This proves the assertion about $I_s$ and its zeros.

For a fixed physical mode the two qubit masses are $p+q$ and $q+1$, and

$$
\sum_{i=-,+}\operatorname{Tr}(N B_{j,i}^s)
=2q+(p-q)\nu_-+(1-q)\nu_+
=\operatorname{Tr}(N_jM^s), \tag{4.10}
$$

where $N=e^\ast e$ on each qubit. Since $\log d_j=(\log a_j)I+\beta_jN$, the auxiliary Gibbs fields sum to the original field $\operatorname{Tr}(M^s\log D)$. Their spectral terms sum to $2[f(p)+2f(q)]$, and their scalar mass terms to $2[f(p+q)+f(q+1)]$. Subtracting $H_D(M)$ gives exactly (4.7). This proves (4.8). $\square$

**Theorem 4.4 (all-real repeated-middle theorem).** For every finite $0\le\beta_w\le\beta_c$, every real $1<s<\infty$, every $U\in U(4)$, every $h>0$, and every $0\le m\le n\le1$, take

$$
M=hU\operatorname{diag}(m,n,n,1)U^\ast,\qquad
X=D^{-1/(2s)}MD^{-1/(2s)}.
$$

With the literal CAR jumps and the actual colder-cap coefficient of §2, $\Delta_s(X)\ge0$. The zero input also has zero deficit. For $h=1$ there is the exact nonnegative decomposition

$$
\begin{aligned}
\Phi_s(M)=\alpha I_s(m,n)+\sum_{j=w,c}L_j
+\sum_{j=w,c}\sum_{i=-,+}
\left[F_j(B_{j,i})+
\bigl(A_s(\beta_j)-\alpha\bigr)H_j(B_{j,i})\right].
\end{aligned} \tag{4.11}
$$

Proof. Add the two original-energy identities (4.3). Insert the definition of $F_j$, then use (4.8) to subtract $\alpha H_D(M)$. This yields (4.11) identically. Lemmas 3.1, 4.2, and 4.3 make every displayed summand nonnegative. Scaling uses (2.5). Tied endpoints, rank-one and rank-three members, and arbitrary complex phases are included by the formulas and continuity. $\square$

## 5. A frame-independent anchor margin

**Proposition 5.1 (explicit repeated-middle lower bound).** For $0\le v\le w$ define

$$
h_j(v,w)=f(v^s)+f(w^s)-f(v^s+w^s)-v^s\log a_j-w^s\log b_j,
\tag{5.1}
$$

with value zero for a zero-mass pair. On the normalized repeated-middle family of Theorem 4.4,

$$
\begin{aligned}
\Phi_s(M)&\ge\mathcal M_s(m,n)\ge0,\\
\mathcal M_s(m,n)&=\alpha I_s(m,n)
+\bigl(A_s(\beta_w)-\alpha\bigr)
\bigl[h_w(m,n)+h_w(n,1)\bigr],\\
I_s(m,n)&\ge\frac{8(m^s-n^{2s})^2}{(m^s+2n^s+1)^3}.
\end{aligned} \tag{5.2}
$$

If $\beta_w<\beta_c$, this explicit margin is strictly positive except at

$$
n=e^{-\beta_w/s},\qquad m=n^2, \tag{5.3}
$$

where the margin is zero. The theorem still gives nonnegativity there.

Proof. For a qubit with sorted roots $(v,w)$, the largest expectation of $\log d_j$ places $w^s$ in the $b_j$ eigenspace. Hence $H_j(B)\ge h_j(v,w)\ge0$. Discard all but the mutual-information and warm-surplus terms in (4.11) to obtain the first two lines of (5.2).

Each of the four discrepancies between (4.9) and its product of marginals has absolute value $|p-q^2|/T^2$. Its $\ell^1$ distance from that product is therefore $4|p-q^2|/T^2$. Pinsker’s inequality with natural logarithms, $D_{\rm rel}\ge\|\cdot\|_1^2/2$, proves the last line of (5.2).

For strictly unequal caps the warm-surplus coefficient is positive. The relative entropy in $h_w(n,1)$ vanishes precisely when $n^s=a_w/b_w=e^{-\beta_w}$. With this positive $n$, vanishing of $h_w(m,n)$ forces $m^s/n^s=e^{-\beta_w}$. These are exactly (5.3), and they also make $I_s=0$. No strictness of the full deficit at this exceptional pair is inferred. $\square$

## 6. Opening a middle root in the same complex frame

**Theorem 6.1 (real-power middle-gap comparison).** Fix any parameters from §2, any $U\in U(4)$, and any $0\le m\le y\le x\le1$. Put

$$
\begin{gathered}
M=U\operatorname{diag}(m,y,x,1)U^\ast,\qquad
M_+=U\operatorname{diag}(m,x,x,1)U^\ast,\\
d=x^s-y^s,\qquad S=1+m^s+x^s,\\
\mathcal J_+=f(S+x^s)-f(S+y^s)-f(x^s)+f(y^s),\\
k_j=\gamma_j e^{\beta_j}+\alpha\log a_j.
\end{gathered} \tag{6.1}
$$

Then, with $\mathcal M_s$ from (5.2),

$$
\begin{aligned}
\Phi_s(M)&\ge\Phi_s(M_+)-d\sum_jk_j-\alpha\mathcal J_+\\
&\ge\mathcal M_s(m,x)-d\sum_jk_j-\alpha\mathcal J_+\\
&\ge\mathcal M_s(m,x)-d\left[ss'+\alpha\log\frac{4e}{d}\right].
\end{aligned} \tag{6.2}
$$

The last loss is defined as zero at $d=0$. Thus any nonnegative right side is a sufficient certificate for the original physical inequality, with the original signed jumps and the unchanged frame $U$. For largest-root scale $h>0$, multiply every bound by $h^s$.

Proof. Expanding (3.2) and the exact Gibbs field gives

$$
\begin{aligned}
\Phi_s(M)=\sum_j\bigl[&k_j\operatorname{Tr}M^s-q_j\operatorname{Tr}(N_jM^s)\\
&-\gamma_jt_j^{s-1}\operatorname{Tr}(M^{s-1}J_jMJ_j^\ast)
-\gamma_jt_j\operatorname{Tr}(MJ_jM^{s-1}J_j^\ast)\bigr]\\
&+\alpha\bigl[f(\operatorname{Tr}M^s)-\operatorname{Tr}f(M^s)\bigr],\\
q_j&=\gamma_j(e^{\beta_j}-1)-\alpha\beta_j.
\end{aligned} \tag{6.3}
$$

The sign $q_j\ge0$ retains the actual Gibbs field. To prove it, replace $\alpha$ by the larger $A_s(\beta_j)$, which decreases $q_j$. For $\beta_j>0$, set $A=\beta_j/(2s)$, $B=\beta_j/(2s')$, $S_0=A+B=\beta_j/2$. The resulting lower bound is exactly

$$
\frac{ss'\bigl[\cosh(S_0)\cosh(A-B)-1\bigr]}
{2\sinh(S_0)\cosh(S_0)}\ge0. \tag{6.4}
$$

At $\beta_j=0$, $q_j=0$ directly.

Lower just the selected root of $M_+$ from $x$ to $y$. The mass decreases by $d$, while $-q_j\operatorname{Tr}(N_jM^s)$ increases by $q_j\nu_jd\ge0$, where $\nu_j$ is the occupation of that fixed eigenvector. Each mixed trace in (6.3) is a sum of fixed nonnegative weights times products $u^{s-1}v$ or $uv^{s-1}$. These products increase in both scalar roots, so the negatives of the mixed traces also increase during the lowering. This is a scalar eigenvalue comparison in a fixed frame, not an operator-monotonicity assertion about powers.

The remaining scalar entropy change is exactly $-\alpha\mathcal J_+$. Consequently the first line of (6.2) holds; Proposition 5.1 gives the second. The integral identity

$$
\mathcal J_+=\int_{y^s}^{x^s}\log\frac{S+v}{v}\,dv \tag{6.5}
$$

also holds at $y=0$ by an integrable limit. Write $v=y^s+u$, $0\le u\le d$. Its numerator is at most $4$, and its denominator at least $u$, whence

$$
0\le\mathcal J_+\le\int_0^d\log(4/u)\,du=d\log(4e/d).
$$

Finally $k_j\le\gamma_je^{\beta_j}\le ss'/2$. This proves the last line of (6.2), including ties and zero roots. $\square$

## 7. Uniform slabs and an exact separated-temperature certificate

**Theorem 7.1 (bounded-exponent positive-width estimate).** Fix $1<s_-\le s_+<\infty$, $0\le B<\infty$, $0\le a<1$, and $0<\varepsilon\le1/s_+$. Define

$$
Q=\max\left\{\frac{s_-^2}{s_--1},\frac{s_+^2}{s_+-1}\right\}.
$$

For every $0\le\beta_w\le\beta_c\le B$, every $s\in[s_-,s_+]$, every $U\in U(4)$, every $h>0$, and roots

$$
0\le m\le a,\qquad 1-\varepsilon\le y\le x\le1,\qquad m\le y,
$$

let $M=hU\operatorname{diag}(m,y,x,1)U^\ast$ and $X=G^{-1}MG^{-1}$. Then

$$
\frac{\Delta_s(X)}{h^s}\ge
\frac{\bigl[\max\{0,1-2s_+\varepsilon-a^{s_-}\}\bigr]^2}{8(2+B/2)}
-s_+\varepsilon\left[Q+\tfrac12\log\frac{4e}{s_+\varepsilon}\right]. \tag{7.1}
$$

For each such exponent and cap band and $a<1$, the right side is positive for all sufficiently small positive $\varepsilon$. One can also choose $\varepsilon<1-a$, so the root-order condition holds for the whole stated slab.

Proof. Work first at $h=1$. Bernoulli’s inequality and $m\le a$ give

$$
x^{2s}\ge1-2s_+\varepsilon,\qquad m^s\le a^{s_-}.
$$

The anchor mass $m^s+2x^s+1$ is at most $4$. Apply (5.2) and $\alpha\ge1/(2+B/2)$, discarding the nonnegative warm surplus, to obtain the first term in (7.1). Also

$$
d=x^s-y^s\le1-y^s\le s_+\varepsilon,\qquad ss'\le Q.
$$

The latter follows from convexity of $s^2/(s-1)=s+1+1/(s-1)$. Because $\alpha\le1/2$ and $u[Q+\tfrac12\log(4e/u)]$ increases for $0<u\le1$, the last line of (6.2) gives (7.1). Its right side tends, as $\varepsilon\downarrow0$, to

$$
\frac{(1-a^{s_-})^2}{8(2+B/2)}>0.
$$

Scaling proves the assertion for $h>0$. The caps may vary independently anywhere in the ordered band. $\square$

**Corollary 7.2 (explicit four-root thickening).** For every independently chosen $\beta_w\in[1,2]$, $\beta_c\in[3,4]$, $s\in[2,4]$, every $h>0$, every complex $U\in U(4)$, and every

$$
0\le m\le\tfrac12,\qquad \tfrac{9999}{10000}\le y\le x\le1,
$$

the physical input $X=G^{-1}hU\operatorname{diag}(m,y,x,1)U^\ast G^{-1}$ satisfies

$$
\frac{\Delta_s(X)}{h^s}>
\frac{2668129}{200000000}>\frac1{100},
\qquad \alpha=A_s(\beta_c). \tag{7.2}
$$

This includes four distinct positive roots, ties, and the rank-three face $m=0$.

Proof. Take $B=4$, $s_-=2$, $s_+=4$, $a=1/2$, and $\varepsilon=1/10000$. Then

$$
\alpha\ge\tfrac14,\quad ss'\le\tfrac{16}3,\quad d\le\tfrac1{2500},\quad
x^{2s}\ge x^8\ge\tfrac{1249}{1250},\quad m^s\le\tfrac14.
$$

The anchor term in (5.2) is at least $(1873/2500)^2/32$. The loss in (6.2) is at most

$$
\frac1{2500}\left[\frac{16}3+\frac12\log(10000e)\right]<\frac{21}{5000}.
$$

The strict logarithm bound needs no decimal evaluation: the first seven exponential-series terms satisfy

$$
\sum_{k=0}^6\frac{(7/3)^k}{k!}=\frac{1071641}{104976}>10,
$$

so $\log10<7/3$, and the bracket above is strictly below $21/2$. Therefore

$$
\frac{(1873/2500)^2}{32}-\frac{21}{5000}
=\frac{2668129}{200000000}>\frac1{100}.
$$

The spectrum $(1/2,9999/10000,19999/20000,1)$ gives an explicit four-distinct-positive-root member in every complex frame. $\square$

## 8. Relation to inherited continuations

**Corollary 8.1 (uniform opening around the full cubic repeated-middle family).** Let $C$ be a nonempty compact subset of $\{(\beta_w,\beta_c):0\le\beta_w<\beta_c<\infty\}$. Use as an inherited premise the strict cubic repeated-middle theorem in [the predecessor, Theorem 35.4][predecessor35]. There exist $\mu_C>0$, $\eta_C>0$, and $d_C>0$ such that for all caps in $C$, all $|s-3|<\eta_C$, all $U\in U(4)$, all $h>0$, and all $0\le m\le y\le x\le1$ satisfying $x^s-y^s\le d_C$,

$$
\Delta_s(G^{-1}hU\operatorname{diag}(m,y,x,1)U^\ast G^{-1})\ge h^s\mu_C/4. \tag{8.1}
$$

Proof. Apply the inherited theorem with $r=e^{\beta_w/3}$ and $R=e^{\beta_c/3}$. Its displayed jumps $e\otimes Z,I\otimes e$ are conjugate to (2.2) by $W=\operatorname{diag}(1,1,1,-1)$, which commutes with $D$ and preserves the unrestricted complex frame family. The inherited strict cubic deficit is continuous on the compact product of $C$, the normalized repeated-middle triangle, and $U(4)$. Its positive minimum is $\mu_C$. Joint continuity in $s$, including zero roots, gives a single neighborhood of $3$ where each anchor deficit is at least $\mu_C/2$. Shrink it to lie in $[2,4]$. On that interval $ss'\le16/3$ and $\alpha\le1/2$. Choose $0<d_C\le1$ sufficiently small that

$$
d_C\left[\tfrac{16}3+\tfrac12\log(4e/d_C)\right]\le\mu_C/4.
$$

The first line of (6.2), with the loss estimate from its last line, proves (8.1). For empty $C$ the assertion is vacuous. This argument uses the inherited cubic strictness at every anchor, including (5.3); it does not supply an all-real equality classification. $\square$

An all-input near-equal-cap neighborhood was already established in the author’s [nearby-exponent proof][nearby] and [unequal-odds continuation][unequal-odds]. In particular, for each $0<b_0<b_1<\infty$, some $\eta>0$ gives the cubic inequality for every complex PSD input whenever $b_0\le\beta_w\le\beta_c\le b_1$ and $\beta_c-\beta_w<\eta$, with equality precisely on the scalar ray. Those are inherited results, not new all-input consequences of Theorem 4.4.

Their continuation uses quantitative control at the equality ray, including completion of the higher-chaos square and positivity of the reduced quartic. Compact positivity away from the ray alone is insufficient for such a conclusion. This volume’s all-real repeated-middle proof instead uses the exact identity (4.11). The full author and audit files retain the earlier continuation’s dependency and specialization details.

## 9. Limits of the reduction and outstanding claims

Theorem 4.4 proves the physical inequality for the CAR sign on a spectral family in dimension four. It asserts neither arbitrary mode count nor all commutation signs. Its singular repeated-middle members have rank one or rank three; general rank-two spectra are not silently classified as repeated-middle. Theorem 6.1 applies to arbitrary sorted four-root spectra, including singular ones, but establishes nonnegativity only when its lower bound, or another proved certificate, is nonnegative. Corollary 7.2 is a spectral slab across a temperature rectangle, not an all-input theorem on that rectangle.

The special sign structure in (4.5) has a concrete limitation. If a chosen center lies strictly above two distinct endpoint roots $u,v$, both differences in each product have the same sign, so $K(u,v)>0$ and the centered off-diagonal cell $-K(u,v)$ is negative. For instance, at $s=3$, $t=2$, $\gamma=1/4$, center $n=3/8$, target $u=1/8$, and source $v=1/4$, direct substitution gives

$$
-\gamma\bigl[t^2(u^2-n^2)(v-n)+t(u-n)(v^2-n^2)\bigr]
=-\frac{13}{512}<0. \tag{9.1}
$$

Thus merely inserting a center between distinct middle roots does not extend the nonnegative-slack proof to the whole four-level cone. This is a failure of that proposed extension, not a counterexample to Wu’s inequality. The middle-gap loss in (6.2) is an actual sufficient estimate that avoids this step.

At the spectral pair (5.3), the explicit margin $\mathcal M_s$ vanishes. The full identity (4.11) proves nonnegativity, but a strict all-real equality analysis there requires additional information about simultaneous vanishing of its qubit and overlap slacks. That information is not supplied here. Finite caps and $s>1$ are essential to the stated setup; uniform limits at infinite cap, $s=1$, or unbounded exponents are not asserted.

## 10. Sources, attribution, and verification boundary

Jinsong Wu’s *Sharp Logarithmic Sobolev Inequalities for $q$-Araki-Woods Ornstein-Uhlenbeck Semigroups*, [arXiv:2610.33686v1][wu], supplies the one-qubit theorem and the source conventions. The commissioning user independently verified on 3 December 2026 that v1 was the sole arXiv version and supplied the official HTML SHA-256 `c768edadc718c7dfeb924329388d0e4998c4abb45e113db4ca398b6ea13b1892`. This is user-supplied verification, not a new retrieval or a recomputed HTML hash by the editorial session. The retained [primary-source record][primary-record] contains normalized verbatim excerpts and records the official source member `Arakiv2_copy.tex`, SHA-256 `c7b5362c6e6fa7ade9cb1364acbfca9a14ddcb8e0eaddafbe18c77647406d80c`. The HTML and full TeX bytes are not represented as included by that excerpt record.

The author proof’s earlier failed-DNS paragraph is preserved in its original bytes as historical provenance. The present source-status paragraph incorporates the later user verification, as recommended by the independent review. No coefficient, quantifier, or mathematical argument changes as a result.

| Source | Exact use and classification |
| --- | --- |
| Wu v1, (2.1), (2.4), (3.20)–(3.27), (3.54)–(3.55) | `literature-attested`: ordinary-trace embedding, entropy, energy, signed-spin convention, and target coefficient. Remark 3.15 proposes the general inequality; it does not prove this volume’s unrestricted-frame repeated-middle result. |
| [Wu v1, Theorem 3.1][wu-qubit] | `literature-attested`: one-qubit inequality for every real $s>1$, giving $F_j\ge0$ in Lemma 4.3, after parameter substitution and basis interchange. |
| Scalar functional calculus, relative-entropy positivity, and classical Pinsker | Standard inputs. The table, its discrepancies, and all constants used here are explicitly calculated in §§4–7. |
| [Predecessor §§35–36][predecessor35]; [earlier repeated-middle proof][cubic-middle]; [earlier middle-gap proof][cubic-gap] | `repo-derived` inherited inputs: endpoint-occupation comparison and mass-table bookkeeping at $s=3$, cubic strictness, and same-frame root opening. The new proof derives their real-power extension explicitly. |
| [Author proof][author], §§1–5; [independent derivation][audit], §§2–6 | `repo-derived`: Lemmas 3.1–4.3, Theorem 4.4, Proposition 5.1, Theorem 6.1, Theorem 7.1, and Corollary 7.2, as restated here. Proof credit remains with the author session; independent verification credit remains with the reviewer session. |
| Author §6, independent derivation §7, and inherited cubic strictness | `repo-derived`: Corollary 8.1, conditional only on the explicitly cited, already proved cubic theorem. |
| [Equal-cap all-temperature proof][equal-cap], [nearby-exponent proof][nearby], [unequal-odds proof][unequal-odds] | Inherited context for §8’s already available all-input continuation, not premises of Theorems 4.4, 6.1, or 7.1 and Corollary 7.2. |

No broad literature novelty claim is inferred from a bounded repository search. The author and reviewer compared the main-repository library and named Wu modules at `9fa67256b1c255c58d0297ff05490ea22b119070`: the repeated-middle module there is cubic, and the aligned real-power orbit has restricted frame data. Their reviewed scope is stated in full in the companions; neither unsearched sources nor later revisions are covered by that comparison. The new results are classified here as `repo-derived`.

The author proof has SHA-256 `c6624b9894df2c5311809560299f4c72c1a6dabac7a7e20afa0e246f729ed468`; the reviewer’s `reviewed-source.txt` is byte-identical. The author reports 144 high-precision repeated-middle checks and 32 gap comparisons; the supplied author folder has no replay program for those checks. The independent reviewer supplies an executable program and recorded PASS for 36 exact rational cubic cases, 384 Arb/Acb repeated-middle cases, and 256 middle-gap comparisons at 256-bit precision. Its identity residuals contain zero and have absolute enclosure below $2^{-190}$. It also checks the inherited cubic strictness algebra and the final constants exactly.

The retained replay uses two explicit rational complex frames and tests singular and tied roots. It uses Python 3.12 or later, SymPy, and python-flint. Run `python3.12 -B replay.py` from the retained audit directory; the original author-proof sibling directory is preserved so its relative input resolves without editing the program. `replay-result.json` is the reviewer’s recorded execution, not a new editorial rerun. Finite checks supplement the universal proofs and do not establish their quantifiers. No build, kernel verification, intake, coverage receipt, or external publication was performed by the editorial session.

The full inherited proof bytes and all supplied review companions are linked below. The accompanying [source and claim pins][claim-pins] bind the draft to these exact inputs. A future source intake must be limited to this new volume, use the canonical writer, and inspect its resulting claim wording and write set; no source IDs or atom IDs are predeclared by this manuscript.

[predecessor]: WU_CUBIC_RANK_TWO_AND_UNEQUAL_TEMPERATURES.md
[predecessor35]: https://github.com/the-omega-institute/trureturing-source-theories/blob/c8d7ec5601166c79e7b86946a4c05ff7e4c7c88f/docs/develop/theory/ContextualSpacetimeQuantum/WU_CUBIC_RANK_TWO_AND_UNEQUAL_TEMPERATURES.md#35-wus-cubic-inequality-for-two-car-modes-with-a-repeated-middle-weighted-root
[wu]: https://arxiv.org/abs/2610.33686v1
[wu-qubit]: https://arxiv.org/html/2610.33686v1#S3.Thmtheorem1
[request1144]: https://github.com/the-omega-institute/Requests/issues/1144
[request1148]: https://github.com/the-omega-institute/Requests/issues/1148
[author]: ../../wu-real-exponents-20261203/next-wu-unequal-middle-extension-20261203/proof.txt
[audit]: ../../wu-real-exponents-20261203/next-wu-unequal-real-repeated-middle-audit-20261203/proof.txt
[verdict]: ../../wu-real-exponents-20261203/next-wu-unequal-real-repeated-middle-audit-20261203/verdict.txt
[replay]: ../../wu-real-exponents-20261203/next-wu-unequal-real-repeated-middle-audit-20261203/replay.py
[replay-result]: ../../wu-real-exponents-20261203/next-wu-unequal-real-repeated-middle-audit-20261203/replay-result.json
[primary-record]: ../../wu-real-exponents-20261203/nontracial-ou-primary-source-check-20261117/source-evidence.json
[cubic-middle]: ../../wu-real-exponents-20261203/wu-unequal-repeated-middle-20261201/proof.txt
[cubic-gap]: ../../wu-real-exponents-20261203/wu-unequal-middle-gap-transfer-20261201/proof.txt
[equal-cap]: ../../wu-real-exponents-20261203/wu-cubic-join-cold-band/all-temperature-proof.txt
[nearby]: ../../wu-real-exponents-20261203/wu-cubic-nearby-exponents-and-caps/proof.txt
[unequal-odds]: ../../wu-real-exponents-20261203/wu-unequal-odds-parity-global-20261201/proof.txt
[claim-pins]: ../../wu-real-exponents-20261203/source-claim-pins.json

## 追加锚（本行以下为增补区）

## 11. Sharp exceptional margin and repeated-middle equalities

This append extends §§5 and 9 at Theory `dev` commit `dfddc95a854ba8c743b7511ba319d58bf58fefc8`. Their statements that exceptional strictness was not then supplied remain historical records, with every earlier byte and number preserved. The additional information is proved below and in the complete [author proof][sharp-author] and [independent audit proof][sharp-audit]. The audit accepts the author theorem and additionally proves the linear opening in §12. Requests [#1144][request1144] receives this finite two-CAR advancement; its unrestricted original target remains open.

Throughout this append, $b=\beta_w$, $c=\beta_c$, and $\Phi_{s;b,c}(M)$ denotes exactly the physical deficit of §2. Thus $M=GXG$, $D=d_b\otimes d_c$, $G=D^{1/(2s)}$, $d_v=\operatorname{diag}(a_v,1-a_v)$, $a_v=(1+e^v)^{-1}$, and the coefficient is always $A_s(c)$. In occupation order $00,01,10,11$, the jumps are literally $J_w=E_{02}+E_{13}$ and $J_c=E_{01}-E_{23}$. Traces are ordinary, and $f(t)=t\log t$, $f(0)=0$. In particular,

$$
\Phi_{s;b,c}(M)=\frac{ss'}4\operatorname{Tr}\!\left[M^{s-1}G L(G^{-1}MG^{-1})G\right]
-A_s(c)\left[\operatorname{Tr}f(M^s)-f(\operatorname{Tr}M^s)-\operatorname{Tr}(M^s\log D)\right],
\quad s'=\frac{s}{s-1}. \tag{11.1}
$$

All frames below are arbitrary complex unitaries, and all exponents are real $1<s<\infty$. No diagonal-input or real-frame restriction is imposed. Homogeneity gives $\Phi(h_0M)=h_0^s\Phi(M)$ for $h_0>0$.

**引理 11.1 (qubit equality and constrained angular minimum).** For every finite $\beta\ge0$, let $F_\beta(B)=E_\beta(B;e)-A_s(\beta)H_\beta(B)$ be the physical qubit deficit from §4. For every positive semidefinite $B$,

$$
F_\beta(B)=0\quad\Longleftrightarrow\quad B^s=\lambda d_\beta\text{ for some }\lambda\ge0. \tag{11.2}
$$

If its positive sorted roots are $v\le w$ and $u=(s/2)\log(w/v)\le h=\beta/2$, the minimum over the qubit's complex eigenframes is attained with the larger root on the larger Gibbs weight. For $h>0$ put $k=|1-2/s|$, $r=1-k^2=4/(ss')$. Then

$$
\frac{F_\beta(B)}{\operatorname{Tr}B^s}\ge
\frac{(h-u)^2}{(2+h^2/4)^2\cosh(kh)\cosh(h)^3},\qquad 0\le u\le h. \tag{11.3}
$$

Proof. The complete Bloch calculation is [author §§2–3][sharp-author] and [audit §3][sharp-audit]. Write $rF_\beta/\operatorname{Tr}B^s=A(u)+B_0(u)z+C(u)z^2=G_0(u)+C(u)(z-z_0(u))^2$, where $-1\le z\le1$, the Gibbs direction is $z=1$, and

$$
C(u)=\frac{\cosh(kh)}{2\cosh h}\left(1-\frac{\cosh(ku)}{\cosh u}\right).
$$

For $h>0$, differentiation using Wu v1 Lemma 2.2 gives

$$
G_0(u)\ge\frac{r\operatorname{sech}^2(\max(u,h))(u^2-h^2)^2}{48\cosh h\cosh(kh)}.
$$

It is strict off $u=h$; at $u=h>0$ the angular square vanishes only at $z=1$. The rank-one limit is strict by monotonicity of $G_0$ above $h$, retaining its positive value at $h+1$. At $u=0$ take continuity. At $h=0$ the separate angular minimum $g$ of the normalized polynomial satisfies $g'(u)=\operatorname{sech}^2u\,[R(u)-ru]/2$, where $R'(u)=r\cosh(ku)\cosh u$ and $R(0)=0$. Thus $R(u)-ru\ge ru^3/6$ and $F_0/\operatorname{Tr}B^s\ge\operatorname{sech}^2u\,u^4/48>0$ for $0<u<\infty$; monotonicity also handles rank one. This proves (11.2), including zero and singular qubits.

For the constrained minimum define

$$
D_0(u)=\frac{\cosh h\cosh(kh)-1}{\sinh h}\sinh u-\cosh(kh)\cosh u+\cosh(k(h-u)).
$$

It satisfies $D_0(0)=D_0(h)=0$, $(-\partial_u^2+1)D_0=r\cosh(k(h-u))\ge r$, and $B_0+2C=-D_0/(\cosh h\cosh u)$. Comparison with $ru(h-u)/(2+h^2/4)$ by the Dirichlet maximum principle gives $D_0\ge ru(h-u)/(2+h^2/4)$. Hence $B_0+2C<0$ for $0<u<h$: the constrained minimum is $z=1$, uniquely for $u>0$, also at $u=h$. Finally $\cosh u-\cosh(ku)\le ru^2\cosh h/2$ in the angular square proves (11.3); $u=0$ follows by continuity. The vertex beyond $z=1$ is never treated as a physical frame. $\square$

**定理 11.2 (sharp exceptional repeated-middle minimum).** For every finite $0\le b<c$, every real $s>1$, and $h_0>0$, put $q=e^{-b}$, $n=e^{-b/s}$ and

$$
\begin{aligned}
C_c(v,w)&=\frac{ss'}{2(1+e^c)}(e^{c/s}v-w)\bigl((e^{c/s}v)^{s-1}-w^{s-1}\bigr),\\
h_c(v,w)&=f(v^s)+f(w^s)-f(v^s+w^s)-v^s\log a_c-w^s\log(1-a_c),\\
\mu_s(b,c)&=(1+q)\left[C_c(n,1)-A_s(c)h_c(n,1)\right].
\end{aligned} \tag{11.4}
$$

Then the exact attained minimum over all complex $U\in U(4)$ is

$$
\min_U\Phi_{s;b,c}\!\left(h_0U\operatorname{diag}(n^2,n,n,1)U^\ast\right)=h_0^s\mu_s(b,c)>0. \tag{11.5}
$$

For $b>0$ the unique minimizing matrix is $h_0\operatorname{diag}(n^2,n,n,1)$ in physical occupation order. Endpoint phases and an arbitrary complex middle $U(2)$ basis do not change that matrix. For $b=0$ the orbit is the singleton $\{h_0I\}$, attained by every frame. With $H_c=c/2$,

$$
\mu_s(b,c)\ge\frac{(1+q)^2(c-b)^2}{4(2+H_c^2/4)^2\cosh(kH_c)\cosh(H_c)^3}>0. \tag{11.6}
$$

For fixed $b\ge0$ and $\delta=c-b\downarrow0$,

$$
\mu_s(b,b+\delta)=\frac q2(1-A_s(b))\delta^2+O(\delta^3). \tag{11.7}
$$

The remainder is uniform for $(s,b)$ in compact subsets of $(1,\infty)\times[0,\infty)$; at $b=0$ its quadratic coefficient is $1/4$ for every $s>1$.

Proof. In (4.11), $I_s=0$ and the two cold auxiliary spectra are $(n^2,n)$ and $(n,1)$, each with contrast $u=b/2<c/2$. Lemma 11.1 and homogeneity show that their sum is at least $(1+q)F_c(\operatorname{diag}(n,1))=\mu_s(b,c)$. All other summands are nonnegative. The physical diagonal anchor attains this bound simultaneously: both $L_j$ vanish, the warm $F$ and $H$ vanish, and the cold qubits attain their constrained minima. For $b>0$, equality forces cold endpoint occupations $\nu_-^c=0$, $\nu_+^c=1$; the positive warm-surplus coefficient forces $\nu_-^w=0$, $\nu_+^w=1$. Their common empty/full lines are precisely $|00\rangle,|11\rangle$, proving matrix uniqueness. For $b=0$ every root is one. Summing (11.3) with total auxiliary mass $(1+q)^2$ proves (11.6).

Directly,

$$
\begin{aligned}
C_c(n,1)&=\frac{ss'}{2(1+e^c)}(e^{\delta/s}-1)(e^{(s-1)\delta/s}-1),\\
h_c(n,1)&=(1+q)\log\frac{1+e^{b+\delta}}{1+e^b}-\delta.
\end{aligned}
$$

Both have expansion $q\delta^2/[2(1+q)]+O(\delta^3)$. Substitution gives (11.7); joint analyticity, with the removable value $A_s(0)=1/2$, gives the stated uniformity. Full attainment and constant calculations are [author §§4–5][sharp-author] and [audit §§4–5][sharp-audit]. $\square$

**推论 11.3 (strict and equal-cap repeated-middle scopes).** For every real $s>1$, every finite $0\le b<c$, every $h_0>0$, every $U\in U(4)$, and every $0\le m\le n\le1$, the nonzero repeated-middle matrix $M=h_0U\operatorname{diag}(m,n,n,1)U^\ast$ has $\Phi_{s;b,c}(M)>0$. All singular and tied faces are included. At equal finite caps $b=c=\beta\ge0$, equality in this family is exactly $X=\lambda I$, $\lambda\ge0$. The zero input always has zero deficit.

Proof. Proposition 5.1 is strict except at its exceptional pair, where Theorem 11.2 is strict. For equal caps, (4.11) forces $I_s=0$ and every qubit deficit to vanish. By (11.2), for $\beta>0$ this forces $n=e^{-\beta/s}$, $m=n^2$, and the simultaneous physical empty/full endpoint lines, so $M$ is proportional to $D^{1/s}$ and $X$ is scalar. For $\beta=0$ the upper qubits force $n=1$, then $I_s=0$ forces $m=1$. Conversely scalar $X$ has zero energy and entropy. Continuity and (11.2) include all singular faces. $\square$

## 12. A linear opening and an actual matrix neighborhood

**引理 12.1 (occupation defect controls the complex directed tables).** Fix $s>1$, $b>0$ and $M_0(U)=U\operatorname{diag}(n^2,n,n,1)U^\ast$. If $p_-,p_+$ are its endpoint unit vectors, set

$$
\eta=\langle p_-,(N_w+N_c)p_-\rangle+\langle p_+,(2I-N_w-N_c)p_+\rangle.
$$

There is a frame $U_0$ with endpoint columns $|00\rangle,|11\rangle$ and paired orthonormal middle columns in $\operatorname{span}\{|01\rangle,|10\rangle\}$ such that, for each literal jump,

$$
\sum_{i,k}\left|\,|(U^\ast J_jU)_{ik}|^2-|(U_0^\ast J_jU_0)_{ik}|^2\,\right|\le128\eta,
\quad
\left|\langle u_i,\log(d_b\otimes d_b)u_i\rangle-\langle u_{0i},\log(d_b\otimes d_b)u_{0i}\rangle\right|\le b\eta. \tag{12.1}
$$

Proof. This is [audit §7][sharp-audit], including complex phases. For $\eta\ge1/8$, both directed tables have total mass two, so their distance is at most $4\le32\eta$. For $\eta<1/8$, split physical rows into even endpoints and odd middle states and write $U=\left(\begin{smallmatrix}A&C\\B&D\end{smallmatrix}\right)$. Choose endpoint phases with nonnegative diagonal in $A$. Then $\|B\|_F^2=\|C\|_F^2\le\eta$, the diagonal errors of $A$ are at most $\eta$, and the polar unitary $V$ of $D$ satisfies $\|D-V\|\le\eta$. Take $U_0=\operatorname{diag}(I,V)$ in these reordered coordinates. Each literal jump has blocks $\left(\begin{smallmatrix}0&R\\S&0\end{smallmatrix}\right)$, with $R=|00\rangle r^\ast$ and $S=t|11\rangle^\ast$ for unit vectors $r,t$. The two diagonal blocks of $U^\ast J_jU$ have total squared norm at most $8\eta$. In each off-diagonal block its supported row or column differs from that of $U_0$ by at most $3\eta$ in Euclidean norm, and the unsupported row or column has norm at most $2\sqrt\eta$. Their weight-table costs are at most $12\eta$ each, hence at most $32\eta$ in total, within (12.1). The field bound follows because $N_w+N_c$ has eigenvalues $0,1,1,2$; the total endpoint mass of the middle columns is at most $\eta$. These are bounds on squared matrix entries, avoiding a square-root loss in the perturbation argument. $\square$

**定理 12.2 (linear sufficient radius, including a separate tracial-warm case).** Fix $s>1$ and finite $b\ge0$. There are the following explicit constants $K_{s,b}>0$, $m_0>0$, independent of $\delta$, such that for every $0<\delta=c-b\le1$, every complex $U\in U(4)$, every $h_0>0$, and every sorted $0\le m\le y\le x\le1$,

$$
\varepsilon:=|m^s-q^2|+|y^s-q|+|x^s-q|\le K_{s,b}\delta
\quad\Longrightarrow\quad
\Phi_{s;b,b+\delta}\!\left(h_0U\operatorname{diag}(m,y,x,1)U^\ast\right)\ge\frac{h_0^s m_0\delta^2}{2}>0. \tag{12.2}
$$

Here $q=e^{-b}$, $n=e^{-b/s}$, $k=|1-2/s|$, $r=1-k^2$, $Q_s=ss'$, and all common constants are

$$
\begin{aligned}
B&=b+1,& H_*&=B/2,& \ell&=n^2/2,\\
m_0&=\frac{(1+q)^2}{4(2+H_*^2/4)^2\cosh(kH_*)\cosh(H_*)^3},\\
\mathcal L&=\log4+s|\log\ell|+2\log(1+e^B),& L_2&=\max(1,\ell^{s-2}),& L_3&=\max(1,\ell^{s-3}),\\
R_2&=s(s-1)L_2,& K_1&=Q_s[s+1+(s-1)L_2]/2,&K_\beta&=K_1,\\
K_2&=Q_s[(s-1)(s+2)L_2+(s-1)|s-2|L_3]/2,& A_1&=1/(2Q_s),\\
\mathcal H&=8K_2+(R_2\mathcal L+s^2+s^2/\ell)/2,\\
P_*&=2K_\beta+A_1s\mathcal L+s/2,&G_*&=512K_1+sb/2,&\mathcal C&=\max(1,\mathcal H,P_*,G_*).
\end{aligned} \tag{12.3}
$$

For $b>0$ define

$$
\begin{aligned}
a_*&=\frac{q(1+q)[1-\cosh(kb/2)/\cosh(b/2)]}{8r\cosh H_*}>0,&
\mathcal J&=\mathcal C+\mathcal C^2/(4a_*),\\
\kappa&=\min\{\ell,1,m_0/(4\mathcal C),\sqrt{m_0/(4\mathcal J)}\},&
K_{s,b}&=\min\{q^2(1-2^{-s}),s\ell^{s-1}\kappa\}.
\end{aligned} \tag{12.4}
$$

For $b=0$ use the common constants evaluated at $b=0$, but instead set

$$
\mathcal C_0=\max(1,\mathcal H,P_*),\qquad
\kappa_0=\min\{\ell,1,m_0/(4\mathcal C_0),\sqrt{m_0/(4\mathcal C_0)}\},\qquad
K_{s,0}=\min\{1-2^{-s},s\ell^{s-1}\kappa_0\}. \tag{12.5}
$$

The constants have positive lower bounds on each compact slab $1<s_-\le s\le s_+<\infty$, $0<b_-\le b\le b_+<\infty$. The $b=0$ constants separately have positive lower bounds on compact $s$ intervals. No uniform positive radius constant as $b\downarrow0$ through the positive-$b$ formula is asserted.

Proof. We give the perturbation argument, with every derivative estimate supplied by [audit §8][sharp-audit]. For $b>0$, retain the angular squares in Lemma 11.1 for both modes at the anchor. With occupation defect $\eta$ as in Lemma 12.1, the four block defects sum to $\eta$, their squared sum is at least $\eta^2/4$, and their masses are at least $q(1+q)$. This gives

$$
\Phi_{s;b,c}(M_0(U))\ge\mu_s(b,c)+a_*\eta^2\ge m_0\delta^2+a_*\eta^2. \tag{12.6}
$$

For roots $x_i\in[\ell,1]$, $x_4=1$, let $T=\sum_i x_i^s$, $\ell_i(c,U)=\langle u_i,\log(d_b\otimes d_c)u_i\rangle$, and $w_{ik}^j=|(U^\ast J_jU)_{ik}|^2$. The exact root gradient is

$$
g_i=\sum_{j,k}\left[\partial_1C_{\beta_j}(x_i,x_k)w_{ik}^j+\partial_2C_{\beta_j}(x_k,x_i)w_{ki}^j\right]
+A_s(c)s x_i^{s-1}\left[\log(T/x_i^s)+\ell_i(c,U)\right]. \tag{12.7}
$$

Expanding $C_\beta=\gamma[t^su^s+v^s-t^{s-1}u^{s-1}v-tu v^{s-1}]$, each coefficient $\gamma t^a$ for $a\in\{0,1,s-1,s\}$ is at most $Q_s/2$, and its $\beta$ derivative has magnitude no greater than itself. Thus $K_1,K_\beta,K_2$ bound its first root, mixed temperature/root, and second root derivatives. Also $|A_s'|\le A_1$, using $(1/A_s)'\le2/Q_s$ and $A_s\le1/2$. The actual directed row and column sums are at most one. With $1\le T\le4$, (12.3) therefore yields $|\partial_{x_k}g_i|\le\mathcal H$ and $|\partial_\delta g_i|\le P_*$. At $\delta=0$ every aligned anchor is Gibbs, so each $g_i(x_0,U_0,0)=0$, including both middle labels for arbitrary complex middle basis. Lemma 12.1 in (12.7) gives $|g_i(x_0,U,0)|\le G_*\eta$.

Write $\rho=|m-n^2|+|y-n|+|x-n|$. Integrating along the straight root segment in the fixed frame gives

$$
\begin{aligned}
\Phi_{s;b,c}(U\operatorname{diag}(m,y,x,1)U^\ast)
&\ge m_0\delta^2+a_*\eta^2-\mathcal C(\delta+\eta)\rho-\mathcal C\rho^2\\
&\ge m_0\delta^2-\mathcal C\delta\rho-\mathcal J\rho^2.
\end{aligned} \tag{12.8}
$$

The second line completes the scalar square in $\eta$. For $\rho\le\kappa\delta$, each loss is at most $m_0\delta^2/4$. For $b=0$, $x_0=(1,1,1,1)$ is $I$ in every frame and every root differential vanishes at $\delta=0$. The separate estimate is $\Phi\ge m_0\delta^2-\mathcal C_0\delta\rho-\mathcal C_0\rho^2$, giving the conclusion with $\kappa_0$ without division by $a_*$.

Finally $\varepsilon\le K_{s,b}\delta\le q^2(1-2^{-s})$ puts all moving roots in $[\ell,1]$. The mean value theorem gives $\rho\le\varepsilon/(s\ell^{s-1})$. The second term in the definition of $K$ therefore puts the entire segment in the proved regime. Scaling gives (12.2). Every factor is explicit and positive in its stated scope; continuity proves the compact uniformities. $\square$

**推论 12.3 (a genuine open neighborhood containing four distinct roots).** For each fixed $s>1$, $b\ge0$ and $0<\delta\le1$, the strict condition $\varepsilon<K_{s,b}\delta$ defines a relative open neighborhood of the entire exceptional orbit in the normalized sorted spectral chamber. Its inverse image under normalization by the largest eigenvalue is an open neighborhood of that orbit and its positive scales in the space of positive definite Hermitian matrices. Every matrix in it satisfies (12.2), in every complex frame. This neighborhood contains an open set of matrices with four distinct positive eigenvalues.

For an arbitrary finite strict pair $0\le b<c$, with no restriction on $c-b$, an explicit alternative radius is

$$
\begin{aligned}
\ell_0&=(q^2/2)^{1/s},&L_0&=\max(1,\ell_0^{s-2}),\\
C_{\rm root}&=2ss'sL_0+A_s(c)s\left[2\log(1+e^c)+b+c+\log4+s|\log\ell_0|\right],\\
C_{\rm star}&=C_{\rm root}/\ell_0^{s-1},&
R_{\rm all}&=\min\{q^2/2,s\mu_s(b,c)/(2C_{\rm star})\}>0.
\end{aligned} \tag{12.9}
$$

For $\varepsilon<R_{\rm all}$ the deficit is strictly greater than $h_0^s\mu_s(b,c)/2$. This gives the same genuine-neighborhood conclusion for every finite strict pair; (12.2) supplies the stronger linear radius as the gap closes.

Proof. Ordered eigenvalues and the positive largest eigenvalue are continuous. Hence the strict spectral condition has an open inverse image; the cutoff proved above makes every member positive definite. For $b>0$, choose

$$
0<\tau<\min\{(n-n^2)/2,(1-n)/2,K_{s,b}\delta/(4s)\}.
$$

The four roots $(n^2,n-\tau,n+\tau,1)$ are strictly ordered and have $\varepsilon\le2s\tau<K_{s,b}\delta/2$, since the derivative of $t^s$ on $[0,1]$ is at most $s$. For $b=0$, choose $0<\tau<\min\{1/6,K_{s,0}\delta/(12s)\}$; the strictly ordered roots $(1-3\tau,1-2\tau,1-\tau,1)$ have $\varepsilon\le6s\tau<K_{s,0}\delta/2$. Strict spectral gaps and strict radius inequality persist in an open neighborhood of either example. Congruence by the fixed $G^{-1}$ transfers these open neighborhoods to physical positive observables $X$.

For (12.9), [author §7][sharp-author] and [audit §5][sharp-audit] bound each root derivative of the physical deficit by $C_{\rm root}$ on $[\ell_0,1]$, using the actual directed row and column sums. A straight power-coordinate path from the anchor remains in this box and has total root variation at most $\varepsilon/(s\ell_0^{s-1})$. Hence $\Phi\ge\mu_s(b,c)-C_{\rm star}\varepsilon/s>\mu_s(b,c)/2$ at unit scale. The same continuity and splitting proof applies with $R_{\rm all}$ replacing $K_{s,b}\delta$. This proves an actual neighborhood for every finite strict pair. $\square$

## 13. Literal physical Gibbs curve and the matching radius order

**命题 13.1 (attained Gibbs zero and linear upper order).** For every real $s>1$, finite $b\ge0$ and $\delta>0$, put $c=b+\delta$. The literal physical matrix

$$
M_G(\delta)=\operatorname{diag}(n^2e^{-\delta/s},n,ne^{-\delta/s},1)
=\frac{D^{1/s}}{[(1-a_b)(1-a_c)]^{1/s}} \tag{13.1}
$$

has $X_G=G^{-1}M_GG^{-1}=[(1-a_b)(1-a_c)]^{-1/s}I$ and exactly zero physical deficit. For $b>0$ its sorted roots are four distinct positive numbers,

$$
(n^2e^{-\delta/s},ne^{-\delta/s},n,1)
=(n^2,n,n,1)-\frac\delta s(n^2,n,0,0)+O(\delta^2). \tag{13.2}
$$

A fixed swap of the $01,10$ columns realizes this sorted spectrum in (13.1). In the exact power-coordinate metric of (12.2),

$$
\varepsilon_G=(q^2+q)(1-e^{-\delta})=(q^2+q)\delta+O(\delta^2). \tag{13.3}
$$

At $b=0$ the same physical curve has sorted roots $(e^{-\delta/s},e^{-\delta/s},1,1)$ and (13.3) still holds; its roots have ties.

Proof. Directly $L(X_G)=0$ and $M_G^s/\operatorname{Tr}M_G^s=D$, so both energy and entropy in (11.1) vanish. Sorting the literal diagonal and subtracting $(q^2,q,q,1)$ in power coordinates gives (13.2)–(13.3). Thus a ball asserting strict positivity for every spectrum and every frame cannot include this attained zero. $\square$

**推论 13.2 (sharp order of the uniform positive radius).** Let $R_{s,b}(\delta)$ be the supremum of radii $R$ such that the normalized physical deficit is strictly positive for every complex frame and every sorted spectrum with $\varepsilon<R$. For each fixed $s>1$, $b\ge0$, and $0<\delta\le1$,

$$
K_{s,b}\delta\le R_{s,b}(\delta)\le(q^2+q)(1-e^{-\delta}),
\qquad R_{s,b}(\delta)=\Theta(\delta)\quad(\delta\downarrow0). \tag{13.4}
$$

Proof. The lower bound is Theorem 12.2 and the upper bound is the exact zero in Proposition 13.1: every larger radius contains it. This concerns balls allowing all spectra, including ties; at $b=0$ it does not provide a four-distinct zero. No exact optimal coefficient or nearby negative input is inferred. $\square$

## 14. Append provenance, exact companions, and formalization boundary

The new results are `repo-derived`, as established in the two complete proof companions. Wu v1 [Theorem 3.1][wu-qubit], [Lemma 2.2 and (3.6)–(3.14)](https://arxiv.org/html/2610.33686v1#S2.Thmtheorem2) are `literature-attested` inputs for the qubit argument. Remark 3.15 still leaves arbitrary-mode, arbitrary-sign (3.54) conditional. Neither the present finite two-CAR theorem nor its local four-root consequence settles that target or the unrestricted all-real four-root problem. Earlier open records and their ledger dispositions are preserved; this append supplies subsequent information without manually declaring any old atom settled.

Proof attribution belongs to the author task `next-wu-exceptional-gibbs-four-root-20261203`; acceptance and the additional linear-width theorem belong to the independent audit task `next-wu-exceptional-gibbs-margin-audit-20261203`. The [audit verdict][sharp-verdict] records acceptance of the exact author bytes. These artifact labels identify the supplied roles, not independently verified model identities or a blind multi-model consensus. This editorial delivery uses `theory-volume-template`, reads its pinned canonical claim-disposition code, and combines the supplied arguments sequentially; it creates no additional worker or referee verdict. The native numbered leads in this append are `引理`, `定理`, `推论`, and `命题`, all canonical formalizable genres at the pinned Theory revision. Earlier leads remain unchanged.

| Complete companion | Bytes | SHA-256 |
| --- | ---: | --- |
| [Author proof][sharp-author] | 27540 | `c38f10e4607051069207a414cb196a56712f20ee4a62cab2ce9c5d081959acff` |
| [Independent audit proof][sharp-audit] | 27046 | `26b91d9a6d01da2631d71061bbf23e0ecebc5e05718e2c3e7bc84ef5a55e1136` |

The author proof's quadratic sufficient width remains in its original bytes. Audit §8 proves the stronger linear sufficient width recorded here; there is no retroactive edit to the author's claim. The author and audit's recorded 75-digit and 65-digit consistency results are retained as [author evidence][sharp-author-result] and [audit evidence][sharp-audit-result]. They are numerical consistency evidence, not universal proofs or kernel certificates, and were not rerun by this editor. The proofs include their source checks and limitations. The [source excerpt record][sharp-source] and [audit input manifest][sharp-audit-inputs] retain the supplied primary-source provenance; this editor did not make a new web retrieval or claim exhaustive literature novelty.

Theory base: `dfddc95a854ba8c743b7511ba319d58bf58fefc8`; exact pre-append volume SHA-256: `8a8cf84984a71aa4822f7f9ada8e9ae692eba99c2913399f2e5007d733955ff1` (32755 bytes). Main comparison pin: `a7207ff3c8e732eb6a72a3cb3a6dcce4658bc388`. [Source and claim pins][sharp-pins] contain Git blob IDs and SHA-256 values for that volume, the named main modules, the complete new proofs, and the existing real-exponent proof dependencies. The pinned main `WuRepeatedMiddleCubic.repeated_middle_lower_bound` is cubic with a `OneModeBound` premise; the physical bridge and deficit modules fix the normalization; the complex rank-two cut and aligned real-power orbit do not supply the unrestricted theorem. These comparisons use exact `git show` blobs, with `GIT_NO_LAZY_FETCH=1 GIT_OPTIONAL_LOCKS=0`.

The [additive formalization request][sharp-request] specifies the new targets for Requests #1144 and their exact hypotheses. It leaves the original request open and distinguishes these prose proofs from future Lean declarations and frozen coverage. No build, canonical ingestion, atom creation, cover, settlement, repository mutation, remote write, or publication is performed by this draft. Source and atom IDs for new claims must come from a future canonical writer, not invented identifiers. The original volume's bytes and older open records remain intact.

[sharp-author]: ../../wu-sharp-exceptional-margin-20261203/author/proof.txt
[sharp-audit]: ../../wu-sharp-exceptional-margin-20261203/audit/proof.txt
[sharp-verdict]: ../../wu-sharp-exceptional-margin-20261203/audit/verdict.txt
[sharp-author-result]: ../../wu-sharp-exceptional-margin-20261203/author/replay-result.txt
[sharp-audit-result]: ../../wu-sharp-exceptional-margin-20261203/audit/replay-result.json
[sharp-source]: ../../wu-sharp-exceptional-margin-20261203/author/source-evidence.txt
[sharp-audit-inputs]: ../../wu-sharp-exceptional-margin-20261203/audit/input-manifest.json
[sharp-pins]: ../../wu-sharp-exceptional-margin-20261203/source-claim-pins.json
[sharp-request]: ../../wu-sharp-exceptional-margin-20261203/requests-1144-addendum.txt

## 追加锚（本行以下为增补区）

## 15. A common local Wu neighborhood through saturation changes

This append follows §14 at Theory PR [#253](https://github.com/the-omega-institute/trureturing-source-theories/pull/253), merge `93b23f889cbbf1abd081fb8786daabbef4d114a2`. It adds the two approved local results in the complete [uniform-neighborhood proof][crossing-proof] and [sharp-time proof][crossing-time], with the independent [physical-source recheck][crossing-review]. Sections 15–16 concern arbitrary exchange signs at each fixed finite number of modes. They extend the available local scope without changing any earlier byte, numbering, authorship, or ledger disposition. The statements of what was open when §§1–14 were written retain their historical meaning. Requests [#1144][request1144] remains the advancement thread.

For this append, let $n\ge1$ be a fixed finite number of modes. Write $\varepsilon_{ij}\in\{1,-1\}$ for arbitrary symmetric exchange signs, $\beta_j\ge0$ for the actual biases, and $\beta$ for a cap satisfying $\beta_j\le\beta$. All traces are ordinary matrix traces. To distinguish the Gibbs occupation weight from the cap, put

$$
a_j=(1+e^{\beta_j})^{-1},\qquad b_j=1-a_j,\qquad
D=\bigotimes_{j=1}^n\operatorname{diag}(a_j,b_j),\qquad
G_s=D^{1/(2s)},\quad M_s=G_sXG_s,\quad s'=s/(s-1).
\tag{15.1}
$$

Here $L=L_W$ is Wu's original signed-Wick degree generator, and $P_t=e^{-tL}$. Its physical Lindblad realization is important. With $\ell_j=|0\rangle\langle1|$ on site $j$, $Z_j=I-2N_j$, and occupation bits $\mathbf m$, define

$$
\begin{gathered}
W_j=\left(\prod_{i<j:\,\varepsilon_{ij}=-1}Z_i\right)\ell_j,
\qquad C|\mathbf m\rangle=(-1)^{\sum_{i<j:\,\varepsilon_{ij}=-1}m_im_j}|\mathbf m\rangle,\\
V_j=CW_jC=\left(\prod_{k>j:\,\varepsilon_{jk}=-1}Z_k\right)\ell_j,
\qquad K_V(Y)=\tfrac12\{V^\ast V,Y\}-V^\ast YV,\\
L_W=\sum_j\bigl(2a_jK_{V_j}+2b_jK_{V_j^\ast}\bigr)
=\operatorname{Ad}_C\,L_{\rm bare}\,\operatorname{Ad}_C,
\qquad L_{\rm bare}=\sum_j\bigl(2a_jK_{W_j}+2b_jK_{W_j^\ast}\bigr).
\end{gathered}
\tag{15.2}
$$

The recheck verifies these identities for every sign matrix and identifies $L_W$ with the original degree action on the whole matrix algebra. Since $CD=DC$, this conjugation preserves positivity, the energy and entropy below, sandwiched norms, and operator-norm distance from $I$. In the two-CAR realization of §2 the literal jumps give $L_{\rm bare}$; (15.2) is the precise transport to the original Wick frame. A bare jump or unsigned flip is not silently substituted for an original Wick eigenvector.

Use the same coefficient $A_s$ as (2.3), including $A_s(0)=1/2$, and set

$$
\begin{aligned}
\mathcal H_D(Q)&=\operatorname{Tr}[Q(\log Q-\log D)]
-\operatorname{Tr}(Q)\log\operatorname{Tr}(Q),\\
\Delta_{s,\beta}(X)&=\frac{ss'}4\operatorname{Tr}\bigl[M_s^{s-1}G_sL(X)G_s\bigr]
-A_s(\beta)\mathcal H_D(M_s^s).
\end{aligned}
\tag{15.3}
$$

The actual biases and signs in $D,L$ remain implicit in $\Delta_{s,\beta}$. Formula (15.3) is precisely the deficit in Wu v1 (3.54), with the source's coefficient (3.55); it retains both the Gibbs field and the mass-normalization entropy term. It is homogeneous of degree $s$ in positive scaling of $X$. Near the normalized Gibbs point $X=I$ it is real analytic in the Hermitian entries, real exponent, cap, and actual biases.

**定理 15.1 (uniform local deficit at fixed finite dimension).** Fix $n\ge1$, $0\le B<\infty$, and $1<s_-\le s_+<\infty$. There exists $\rho=\rho(n,B,s_-,s_+)>0$, which can be chosen below $1$, such that for every exchange-sign matrix, every $s\in[s_-,s_+]$, every $0\le\beta\le B$, every $\beta_j\in[0,\beta]$, and every Hermitian $X$ satisfying

$$
\operatorname{Tr}(DX)=1,\qquad \|X-I\|_{\rm op}<\rho,
\tag{15.4}
$$

one has $\Delta_{s,\beta}(X)\ge0$, with equality exactly at $X=I$. In particular these inputs are positive definite. The same radius works through every tie, gain or loss of saturation, including $\beta=0$, and requires no lower bound on any unsaturated gap $\beta-\beta_j$. Equivalently, for $X>0$ apply (15.4) to $\widehat X=X/\operatorname{Tr}(DX)$; the deficit is strictly positive off $X=\lambda I$, $\lambda>0$. In sandwiched coordinates this is the ray $M_s=\lambda D^{1/s}$.

Proof. We give the reduction from the complete physical inputs checked in [recheck §§2–4][crossing-review]. On the Gibbs-centered section $\operatorname{Tr}(D(X-I))=0$, the quadratic form splits orthogonally by actual signed-Wick degree $d$ and modular frequency $\omega$. Each nonzero sector has a strictly positive divided-difference factor, and its sign is that of

$$
dA_s(|\omega|)-A_s(\beta),\qquad |\omega|\le d\beta.
\tag{15.5}
$$

The coefficient decreases, and $vA_s(v)$ strictly increases for $v>0$. Hence every $d\ge2$ sector is strictly positive, also directly at cap zero. Degree one consists of the full complex coherence plane of each physical mode. Its quadratic form is nonnegative and vanishes exactly at the saturated modes $\beta_j=\beta$. Degree zero is removed by the section. Both quadratures and all signs are included.

Fix one allowed parameter tuple $\theta_0$ and sign matrix. Let $z$ be the true Hessian-kernel coordinates at that tuple and $w$ its Hilbert–Schmidt orthogonal complement in the centered section. Transport the fixed section to nearby Gibbs-centered sections by

$$
Y\longmapsto Y-\operatorname{Tr}(D_\theta Y)I.
\tag{15.6}
$$

The inverse centers using $D_{\theta_0}$. This analytic isomorphism commutes with total occupation parity. Retain these coordinate blocks even when some of their initially saturated modes become unsaturated; no basis for the changing kernel is required. If $z$ is empty, positive definiteness immediately gives a common local ball near $\theta_0$.

Otherwise the analytic implicit function theorem solves $\partial_w\Delta(z,w;\theta)=0$ as $w=w_\theta(z)$ on uniform small balls near $\theta_0$. Its transverse Hessian stays uniformly positive. Stationarity gives $w_\theta(0)=0$, and $D_zw_{\theta_0}(0)=0$. The integral second-derivative formula yields

$$
\Delta(z,w;\theta)\ge g_\theta(z)+c\|w-w_\theta(z)\|^2,
\qquad g_\theta(z)=\Delta(z,w_\theta(z);\theta),\qquad c>0.
\tag{15.7}
$$

Parity is minus identity on $z$ and preserves the complement, even when that complement has odd directions. Uniqueness makes the solution equivariant, so $g_\theta(-z)=g_\theta(z)$. Analyticity gives, uniformly on smaller balls,

$$
g_\theta(z)=Q_\theta(z)+P_\theta(z)+O(\|z\|^6),
\tag{15.8}
$$

where $Q_\theta$ and $P_\theta$ are the quadratic and quartic terms. The full Hessian is semidefinite at every allowed tuple. Its quadratic restriction to the tangent graph of $w_\theta$ is $Q_\theta$, so $Q_\theta\ge0$, including at nearby tuples with mixed blocks.

At $\theta_0$ the quartic is exactly the complete minimized quartic of the physical deficit. For $\beta_0>0$, in the source coherence normalization it is

$$
c_s(\beta_0)\left[\sum_j|z_j|^4
+2\sum_{\substack{i<j\\\varepsilon_{ij}=-1}}|z_i|^2|z_j|^2\right],
\qquad c_s(\beta_0)>0,
\tag{15.9}
$$

where the sums are over the saturated modes. This is the minimum over all transverse Hermitian variations, including spectator directions, as checked by the signed permutation and full-gradient calculation in recheck §3. At cap zero recheck §4 separately verifies the strictly positive optimized tracial quartic: writing $v=\tau K^2$, its factor $3v^2-\tau K^4$ is at least $2v^2/n$. Thus the zero-cap input does not rely on continuing a singular positive-bias chart.

The analytic change from source coordinates preserves strict positivity of this optimized quartic on the true kernel. Its minimum on the unit sphere is positive at fixed $n$. Continuity of the quartic coefficients preserves a lower bound $c'\|z\|^4$ near $\theta_0$. Absorb the uniform sixth-order remainder in half this bound to get

$$
\Delta(z,w;\theta)\ge Q_\theta(z)+\tfrac12c'\|z\|^4
+c\|w-w_\theta(z)\|^2.
\tag{15.10}
$$

This is strict unless $z=w=0$, including when initially saturated modes lose saturation. Analytic coordinate maps and their inverses have bounded norms on smaller parameter neighborhoods. Transfer each local ball to an operator-norm ball. The allowed set

$$
s\in[s_-,s_+],\qquad 0\le\beta\le B,\qquad 0\le\beta_j\le\beta
\tag{15.11}
$$

is compact, and at fixed $n$ there are only finitely many sign matrices. A finite subcover and then a finite minimum give $\rho>0$ for the full family. Shrink it below one for faithfulness. Positive homogeneity gives the scale-free assertion. This is the argument of [the preserved proof][crossing-proof], with its physical inputs verified in the preserved recheck. $\square$

For two CAR modes the theorem and (15.2) give a genuine physical neighborhood of the true Gibbs ray with unrestricted complex Hermitian perturbations, including four distinct positive roots as the biases approach equality within any compact finite positive-temperature range. The conclusion is strict off the actual Gibbs ray; the Gibbs ray itself remains a zero. This local statement does not replace the different, strictly positive exceptional-orbit neighborhoods of §§12–13 or their radius estimates.

## 16. The exact sharp local time for positive inputs

Define the original sandwiched norm and the source time function by

$$
\begin{gathered}
\|X\|_{q,D}=\left(\operatorname{Tr}|D^{1/(2q)}XD^{1/(2q)}|^q\right)^{1/q},\\
R_b(q)=\frac{\sinh((1-1/q)b/2)}{\sinh(b/(2q))}\quad(b>0),
\qquad R_0(q)=q-1,\\
T(s,r,b)=\tfrac12\log\frac{R_b(r)}{R_b(s)}.
\end{gathered}
\tag{16.1}
$$

**定理 16.1 (actual sharp local $(s,r)$ time).** Fix $n\ge1$, $0\le B<\infty$ and $1<s_-\le s_+<\infty$. There is one radius $\rho>0$ for every exchange-sign matrix, every actual bias tuple in $[0,B]^n$, every $s<r$ in $[s_-,s_+]$, and every finite $t\ge0$, with the following properties. Put $b_*=\max_j\beta_j$. If $X>0$ and

$$
\left\|\frac{X}{\operatorname{Tr}(DX)}-I\right\|_{\rm op}<\rho,
\tag{16.2}
$$

then

$$
t\ge T(s,r,b_*)\quad\Longrightarrow\quad
\|P_tX\|_{r,D}\le\|X\|_{s,D},
\tag{16.3}
$$

with strict inequality for every nonscalar such $X$, including at the threshold. For every fixed tuple, $s<r$ and $0\le t<T(s,r,b_*)$, faithful positive inputs arbitrarily close to $I$ violate (16.3). Thus this is the exact local threshold on positive inputs. Ties for the maximal bias and $b_*=0$ are included. A common radius does not assert a common positive strictness margin as $r-s$ tends to zero.

Proof. Use Theorem 15.1 with cap $\beta=b_*$. Normalize $\operatorname{Tr}(DX)=1$. The literal finite Lindblad semigroup is unital, positive and Gibbs preserving, so

$$
\|P_uX-I\|_{\rm op}\le\|X-I\|_{\rm op},\qquad
\operatorname{Tr}(DP_uX)=1\qquad(u\ge0).
\tag{16.4}
$$

Every interpolation input therefore stays in the same neighborhood. Let $X_u=P_uX$, $G_q=D^{1/(2q)}$, $M=G_qX_uG_q$, and $S=\operatorname{Tr}M^q$. Real-power differentiation at a differentiable $q=q(u)$ gives

$$
\frac{d}{du}\log\|X_u\|_{q,D}
=\frac{q'}{q^2}\frac{\mathcal H_D(M^q)}S
-\frac{\operatorname{Tr}(M^{q-1}G_qL(X_u)G_q)}S.
\tag{16.5}
$$

Indeed the derivative of $M$ with respect to $q$ at fixed $X_u$ is $-\{\log D,M\}/(2q^2)$; differentiating $q^{-1}\log S$ supplies exactly the normalized entropy in (15.3). With $q'=4(q-1)A_q(b_*)$, (16.5) becomes

$$
-\frac{4\Delta_{q,b_*}(X_u)}{q q^\ast S},
\qquad q^\ast=q/(q-1).
\tag{16.6}
$$

Here $q^\ast$ is the conjugate exponent. This expression is nonpositive by Theorem 15.1. For a nonscalar input it is strictly negative: at every finite time $P_u$ is an invertible linear map and fixes scalars, so $X_u$ cannot become scalar.

The exponent reaches $r$ from $s$ in time

$$
\int_s^r\frac{dq}{4(q-1)A_q(b_*)}
=\tfrac12\log\frac{R_{b_*}(r)}{R_{b_*}(s)}.
\tag{16.7}
$$

For $b>0$ this follows by differentiating (16.1) and using (3.55): $\tfrac12\partial_q\log R_b(q)=[4(q-1)A_q(b)]^{-1}$. At $b=0$ it follows from $A_q(0)=1/2$ and $R_0(q)=q-1$. Integration proves strictness at the threshold. At a fixed exponent, $\mathcal H_D(M^q)\ge0$ and (15.3) make the energy nonnegative in this same neighborhood, so (16.5) with $q'=0$ gives fixed-exponent norm contraction for the extra nonnegative time. Combining this with the strict threshold estimate proves the assertion for every larger finite time; (16.4) keeps all inputs in the neighborhood. Homogeneity removes normalization.

For necessity choose an actual maximal-bias mode $j$ and its original signed-Wick coherence $U=W_j+W_j^\ast$. Then

$$
L_WU=U,\qquad \operatorname{Tr}(DU)=0,\qquad U^2=I,
\qquad P_t(I+\eta U)=I+e^{-t}\eta U.
\tag{16.8}
$$

The [recheck §6][crossing-review] makes precise the representation shorthand in the frozen sharp-time proof. When this mode is ordered last, $U$ can carry a spectator $Z$-string in the original Wick frame. Each spectator occupation block has the same one-qubit norm because its off-diagonal sign does not affect that norm. Equivalently (15.2) transports to the bare frame where the last-mode flip is literal. A signed permutation alone is not that entire transport. Formula (16.8) uses the actual signed eigenvector, so no new generator assumption is needed.

Let $d_0,d_1$ be this mode's Gibbs weights, $d_1/d_0=e^{b_*}$. The two-by-two divided difference, with spectator mass one, gives

$$
\log\|I+\eta U\|_{q,D}
=\sqrt{d_0d_1}R_{b_*}(q)\eta^2+O(\eta^4).
\tag{16.9}
$$

The equal-weight value is $(q-1)\eta^2/2+O(\eta^4)$ at $b_*=0$. Consequently the output-minus-input log norm has leading coefficient

$$
\sqrt{d_0d_1}\left[e^{-2t}R_{b_*}(r)-R_{b_*}(s)\right],
\tag{16.10}
$$

which is strictly positive for $t<T(s,r,b_*)$. Taking sufficiently small nonzero $|\eta|<1$ gives faithful inputs $I+\eta U$ in every neighborhood, normalized by $\operatorname{Tr}(D(I+\eta U))=1$. They prove failure below the threshold for the same physical semigroup and positive-input class. This completes the approved [sharp-time argument][crossing-time] with the reviewed frame clarification. $\square$

## 17. Attribution, preserved inputs, and the open formalization boundary

Jinsong Wu's *Sharp Logarithmic Sobolev Inequalities for $q$-Araki-Woods Ornstein-Uhlenbeck Semigroups*, [arXiv:2610.33686v1][wu], is the original source. Its (2.1), (2.4), (3.20)–(3.27), (3.54)–(3.55), and Theorem 3.1 are `literature-attested` inputs for the entropy, energy, signed-Wick structure, coefficient, and one-qubit calculation. The time in §16 is the finite-model local form of v1 (3.53), Conjecture 3.14. Remark 3.15 proposes the general inequality as a sufficient hypothesis and does not prove arbitrary-sign tensorization. Wu retains credit for these definitions, the original conjecture, the candidate time and the one-mode theorem. The compact local argument and its application to exact local time here are `repo-derived`; no exhaustive literature novelty claim is made.

Proof credit for the two frozen inputs belongs to the supplied author task `next-wu-uniform-saturation-crossing-20261203`. Independent checking credit belongs to its supplied `source-recheck` task. That review records `APPROVE`, verifies the three underlying physical proof inputs and their audits, and closes the physical-source obligation left by the preliminary review. Its approval includes the original-frame clarification now made explicit in (16.8)–(16.10). The sharp-time author's original shorthand is preserved in the exact companion; the recheck and this append explain its intended frame without editing it. These are the supplied author/reviewer roles, not a new referee verdict, a verified model-identity claim, or a claim of blind consensus.

The following complete companions are preserved byte for byte:

| Companion | Bytes | SHA-256 |
| --- | ---: | --- |
| [Uniform-neighborhood proof][crossing-proof] | 7756 | `4149045703de432f8ee234890469cf1c757b11380575088f204fe13408fcbfbd` |
| [Sharp local-time proof][crossing-time] | 3934 | `c8d799a1c1693ba9467b569526a46f04afce9be533325e8e23a6972db1a891b4` |
| [Independent physical-source recheck][crossing-review] | 11599 | `b837843723da93f694e2b45d414f90dd850c38c4ffa29afe605973dce585d7aa` |

The relative input names in the frozen proofs are historical research-artifact references. The recheck records its direct examination of `local-all-powers-gibbs.txt`, `signed-spin-local-quartic-factorization.txt`, `uniform-near-tracial-all-powers.txt`, their available audits, and `signed-wick-conjugation.txt`; those dependencies are not represented as newly included files. The recheck also records reading the existing Wu v1 HTML with SHA-256 `c768edadc718c7dfeb924329388d0e4998c4abb45e113db4ca398b6ea13b1892`. This editorial staging makes no new retrieval or independent hash claim about that HTML. Its main-repository comparison at `90d8466173547e793adedfead10f9ae2b7375399` supplies normalization context, not formal acceptance of these local results; that comparison is reviewer-reported and was not rerun here.

The editorial worker read Theory `AGENTS.md`, `theory-volume-template`, `codex-theory-ingest`, the append template, and the canonical claim-disposition code at merge `93b23f889cbbf1abd081fb8786daabbef4d114a2`. It assembled the approved statements and proofs sequentially within the user-owned scope, without another agent or an additional research extension. The exact predecessor had 809 lines, 56,347 bytes and SHA-256 `1dbaf28af9f8172c02e7257bfbe20bed5cd729857d1edd7a2bb9533a7f6fb268`; the whole predecessor, including its tail anchor, is an unchanged prefix. The [source and claim pins][crossing-pins] retain these identities. This append adds numbered formalizable statements using the pinned canonical `定理` genre and leaves all existing atom and source records untouched.

The [additive formalization request][crossing-request] gives the two targets for existing Requests #1144, with their exact physical model and hypotheses. A later integrator can use the canonical writer on this volume and inspect the resulting new claim text and write set. Any source or atom identity and any subsequent frozen coverage must come from that actual operation; none is invented here. No ingestion, cover, settlement, compiler run, Lean/kernel acceptance, official acceptance, Git write, remote mutation, or publication has been performed by this research staging. Caller-owned integration and any later publication remain separate from the ordinary mathematical approval recorded in the companion.

Wu's global $q$-Araki-Woods Conjecture 3.14, the all-state inequality outside the stated neighborhoods, and a radius uniform as $n$ grows remain open here. The new local-time theorem covers positive inputs, not arbitrary non-Hermitian inputs. No explicit radius, unbounded-cap uniformity, exponent endpoint $1$, unbounded exponent interval, exact optimal radius coefficient, or dimension-uniform strictness is claimed. The reviewed quartic sphere minimum can decay as $1/n$ for commuting signs. Earlier outstanding records retain their dispositions until a later authorized canonical operation supplies its own evidence.

[crossing-proof]: ../../wu-uniform-saturation-crossing-20261203/author/proof.txt
[crossing-time]: ../../wu-uniform-saturation-crossing-20261203/author/sharp-local-time.txt
[crossing-review]: ../../wu-uniform-saturation-crossing-20261203/audit/review.txt
[crossing-pins]: ../../wu-uniform-saturation-crossing-20261203/source-claim-pins.json
[crossing-request]: ../../wu-uniform-saturation-crossing-20261203/requests-1144-addendum.txt

## 追加锚（本行以下为增补区）
