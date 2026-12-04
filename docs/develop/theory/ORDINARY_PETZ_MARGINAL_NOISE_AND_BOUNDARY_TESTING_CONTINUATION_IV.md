# Ordinary Petz recovery: marginal noise and boundary testing — continuation IV

This volume continues [Continuation III, §§264–270](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_III.md) at source revision `42eb4dc456e48d9aa375f9c28b930ef45451feb2` (PR #402). It extends the same physical product-anchor chart from the specified equal-population retained pair to every faithful retained reference qubit and every actual retained source, including singular sources. Numbering continues at §271. Published bytes, atom identities, authorship and earlier qualifications are preserved. Corrections and subsequent developments belong after the final append anchor.

The arguments are ordinary analytic source mathematics. Exact algebraic checks support the displayed identities; no Lean verification, frozen coverage or official formal acceptance is asserted. The supplied proof authors retain their attribution. Section 280 identifies the exact inputs, independent reviews, inherited contracts and the one audit transcription error corrected here.

## 271. The actual all-retained-pair product-anchor theorem

Let $R=\mathbb C^2$, let $K=\mathbb C^n$ have a fixed physical classical basis, and fix $0<c\le1\le C<\infty$. Choose any density $Q>0$ on $R$, any probabilities $w_i>0$, and the product anchor

$$
B=\bigoplus_{i=1}^n w_iQ,\qquad \sum_iw_i=1.
\tag{271.1}
$$

Every actual reference $T_j$ preserves these physical $K$ blocks and satisfies $cB\le T_j\le CB$ and $\operatorname{Tr}_KT_j=Q$. With a finite external label set, use the actual states

$$
\rho=\bigoplus_j\alpha_j\rho_j,\quad
\sigma=\bigoplus_j\beta_jT_j,\quad
\beta_j>0,\quad\alpha_j\ge0,\quad
\sum_j\alpha_j=\sum_j\beta_j=1,\quad
P=\sum_j\alpha_j\operatorname{Tr}_K\rho_j\ge0.
\tag{271.2}
$$

Every positive-source conditional is supported on the actual core $R\otimes K$. It may be singular and may have arbitrary coherence between distinct physical $K$ blocks. Choose any supported conditional at a zero-source label. Put

$$
\Delta=D(\rho\Vert\sigma)-D(P\Vert Q),\qquad
L=Q^{-1/2}PQ^{-1/2},\qquad
\Phi(T)=\sqrt T(L\otimes I_K)\sqrt T,\qquad
Y=\bigoplus_j\beta_j\Phi(T_j).
\tag{271.3}
$$

For an external-label grouping $g$, keep the original $R,K$ and define the actual quantities

$$
\begin{aligned}
\beta_b&=\sum_{j\in b}\beta_j,&\lambda_j&=\beta_j/\beta_b,&
S_b&=\sum_{j\in b}\lambda_jT_j,\\
W_b&=\sum_{j\in b}\lambda_j\Phi(T_j)-\Phi(S_b),&
r&=\max_{b,j\in b}\|B^{-1/2}(T_j-S_b)B^{-1/2}\|.
\end{aligned}
\tag{271.4}
$$

Here $b$ denotes a cell; the small eigenvalue denoted by $b$ in §§272–275 is a separate scalar.

**Theorem 271.1 (All actual retained pairs on the product chart).** There is a finite $A=A(c,C)$, independent of $n$, such that every actual grouping satisfies

$$
\sum_b\beta_b\|W_b\|_1\le A r\sqrt\Delta.
\tag{271.5}
$$

For every $a_*,D_*>0$, each datum with $0\le\Delta\le D_*$ admits a deterministic grouping and its actual completed ordinary reference decoder $\mathcal D_\sigma$ with

$$
\|\rho-\mathcal D_\sigma(\rho_T)\|_1\le a_*\sqrt\Delta,\qquad
0\le\Delta_T\le\Delta,\qquad
\mathcal D_\sigma(Y_T)=Y.
\tag{271.6}
$$

Both retained marginals are exactly the original $P,Q$; $Y_T$ is recomputed from the actual grouped reference. The output environment dimension is bounded by a function of $n,c,C,D_*,a_*$ alone. The error coefficients in (271.5) and the three-term decoder estimate are independent of $n$, individual $w_i$, both retained spectra and original external label count. The output count supplied by the finite nets still depends on $n$. No positive spectral floor on $P$ or $Q$, or separation of $Q$ from a scalar matrix, is assumed.

We first prove the single-block estimates for $P>0$. Sections 276–278 then prove the actual physical transfer, its stronger block budget and the singular-source limit. Throughout, $\|\cdot\|_1$ is full trace norm, $\|\cdot\|_2$ is Hilbert–Schmidt norm, and all logarithms are natural.

## 272. Exact skew-reference rows and the universal coherent moment

Diagonalize $Q=\operatorname{diag}(a,b)$ with $a=1-b$, $0<b<1/4$, and apply one diagonal unitary to make $P_{01}=c_s\ge0$. Thus $P=\left(\begin{smallmatrix}p&c_s\\c_s&q\end{smallmatrix}\right)>0$, $q=1-p$, $x=\sqrt{ab}$, $k=\det P$, and $h=k/(ab)$. This unitary is applied to the entire datum; arbitrary complex source and reference directions remain allowed.

For $QK_u+uK_uP=P$, the exact solution is

$$
\begin{gathered}
d_0=a+u+(k/a)u^2,\qquad d_1=b+u+(k/b)u^2,\\
K_u=\begin{pmatrix}(p+(k/a)u)/d_0&c_s/d_0\\
c_s/d_1&(q+(k/b)u)/d_1\end{pmatrix}.
\tag{272.1}
$$

For $v=(z,s,t)$ put $J=Q^{1/2}(zZ+sX+tY)Q^{1/2}/2$, $j=x(s-it)/2$. Fit one constant Hermitian $H$ on the whole positive shift axis and define

$$
R_u=(I-uK_u)H-JK_u,\qquad
E(H)^2=\int_0^\infty\|(Q+uI)^{-1/2}R_u\|_2^2\,du,
\qquad e(J)=\inf_{H=H^*}E(H).
\tag{272.2}
$$

Three exact rows, without any restriction on the fitted off-diagonal phase, are

$$
\begin{aligned}
d_0R_{00}&=(a+uq)H_{00}-c_suH_{10}-J_{00}(p+bhu)-jc_s d_0/d_1,\\
d_0R_{01}&=(a+uq)H_{01}-c_suH_{11}-c_sJ_{00}-j(q+ahu)d_0/d_1,\\
d_1R_{10}&=(b+up)H_{10}-c_suH_{00}-c_sJ_{11}-\bar j(p+bhu)d_1/d_0.
\end{aligned}
\tag{272.3}
$$

**Lemma 272.1 (Universal coherent transverse scale).** There is an absolute $c_R>0$ such that $E(H)\ge c_R(c_s/x)|j|$ for every Hermitian fit. This estimate requires no bound on $q/b$, $p^{-1}$ or $h$.

*Proof.* Let $g(v)=(v-1)^2(2-v)^2$ and $f=g''$ on $[1,2]$. Then $\int g=1/30$, $\int f^2=4/5$, and $f$ annihilates every affine function. The exact derivative is

$$
\left(\frac{d_0}{d_1}\right)''(u)
=\frac{2(a-b)[1-bh+3ahu+3ah^2u^2+ah^2u^3]}{d_1^3}.
\tag{272.4}
$$

Since $k\le1/4$, $bh=k/a\le1/3$. On $u=bv$, $1\le v\le2$, one has $d_0\le2$, $d_1/b=1+v+kv^2\le4$, and $(d^2/dv^2)(d_0/d_1)(bv)\ge1/(96b)$. Two integrations by parts give $\int f(v)(d_0/d_1)(bv)\,dv\ge1/(2880b)$. Apply this moment to the first row of (272.3). All other terms are affine. Cauchy–Schwarz with the actual top-row weight gives $E(H)\ge c_s|j|/(2880\sqrt{5b})$. Since $x/\sqrt b=\sqrt a\ge\sqrt3/2$, a fixed positive $c_R$ works. The same fit is used throughout. $\square$

The scalar pair $(J,H)=(Q,P)$ has identically zero residual. Consequently a scalar multiple of $Q$ can always be removed with its exact scalar multiple of $P$, without changing an infimum.

## 273. Bounded rare-population ratio without a determinant floor

**Lemma 273.1 (Small-ratio three-direction coercivity).** Fix $L_0,p_*>0$. On $q\le L_0b$, $p\ge p_*$,

$$
c_s|v|+|a-p||v_\perp|\le C_{L_0,p_*}e(J),\qquad v_\perp=(s,t).
\tag{273.1}
$$

*Proof.* Set $\eta=c_s/x$ and $D=(a-p)/b=q/b-1$. Positivity gives $\eta^2\le4L_0/3$, $h\le4L_0/3$. Test the third row of (272.3) on $u\in[1,2]$ with $f=g''$. Its affine terms vanish and the remaining function is $G_\eta=(p+bhu)d_1/d_0$. Its difference from $G_0$ with the same populations and zero coherence is uniformly $O_{L_0}(\eta^2)$. The exact commuting identities are

$$
G_0=p(1+uq/b)+\frac{p(b-a)(1+uq/b)}{a+pu},\qquad
G_0''=\frac{2p^2(a-b)D}{(a+pu)^3}.
\tag{273.2}
$$

The second derivative has the sign of $D$, and its magnitude on $[1,2]$ is at least $(p_*^2/27)|D|$. Thus $|D||j|\le C[E(H)+\eta^2|j|]$. Lemma 272.1 gives $\eta|j|\le C E(H)$ before minimization, so $\eta^2|j|\le\sqrt{4L_0/3}\,C E(H)$. This proves the $D$ bound without dividing by $\eta$ or an absorption requiring $\eta$ small.

To detect $z$, subtract the scalar zero fit $(zQ/2,zP/2)$ and then subtract the Hermitian off-diagonal fit with entry $j$. Denote the remaining fit by $G$. The translated tangent has diagonals $(0,-zb)$ and the exact rows become

$$
\begin{aligned}
d_0R_{01}&=(a+uq)G_{01}-c_suG_{11}+jB_{\rm top},\\
d_1R_{10}&=(b+up)G_{10}-c_suG_{00}+zbc_s+\bar jB_{\rm bot},\\
B_{\rm top}&=(a+uq)-(q+ahu)d_0/d_1,\\
B_{\rm bot}&=(b+up)-(p+bhu)d_1/d_0.
\end{aligned}
\tag{273.3}
$$

Both $B$ terms vanish at $p=a,h=1$. Since $p-a=-bD$ and $h-1=D(1-q/a)-\eta^2$, the explicit ratios show $|B_{\rm top}|\le C_{L_0}(|D|+\eta^2)$ on $[1,2]$ and $|B_{\rm bot}|/b\le C_{L_0}(|D|+\eta^2)$ on $u=bv$, $1\le v\le2$. For the second estimate use the bounded positive denominators $d_0,d_1/b$ and the exact expression

$$
B_{\rm bot}/b=(1+vp)-(p+b^2hv)(d_1/b)/d_0.
$$

The polynomial $m(v)=28-18v$ has $\int m=1$, $\int vm=0$ and $\int m^2=28$. Apply it first to the top row on $u\in[1,2]$, then to the bottom row divided by $b$ on $u=bv$. The residual weights give uniform bounds for $|aG_{01}|$ and $|G_{10}+zc_s|$ by $C[E(H)+(|D|+\eta^2)|j|]$. In the bottom energy the substitution is exactly $\int|R_{10}(bv)|^2/(1+v)\,dv$, with no leftover factor $b$. Hermiticity $G_{10}=\overline{G_{01}}$ now controls $c_s|z|$. Combining the per-fit inequalities and only then minimizing proves (273.1); the transverse population scale follows from $|D||j|=(x/(2b))|a-p||v_\perp|$ and $x/b\ge1$. $\square$

For the final theorem this lemma is used only with $L_0=2$, $p_*=1/2$, on $q\le2b$. Indeed $p\ge1-2b>1/2$. Its constant is therefore absolute.

## 274. The complementary large-ratio sector

**Lemma 274.1 (Unrestricted source populations at skew Q).** On $q\ge2b$,

$$
e(J)\ge c_T\sqrt q\,|v_\perp|,\qquad
c_s|v|+|a-p||v_\perp|\le C_T e(J),
\tag{274.1}
$$

with absolute constants. Together with Lemma 273.1 this covers every faithful $P$ when $0<b<1/4$.

*Proof.* Put $s_0=b/q\le1/2$, $m_0=p-c_s^2/q\in[0,p]$, and $u=s_0v$. Test the second row of (272.3) with $f=g''$. The non-affine function is $G=(q+(k/b)u)d_0/d_1$, and exactly

$$
s_0G=F_{m_0}(v)
=\frac{(q+m_0v)[a+s_0v+(qm_0/a)s_0^2v^2]}{q+v+m_0v^2}.
\tag{274.2}
$$

On $1\le v\le2$ the denominator is at least one. Write $F_m=A_mR_m$ with the bracket as $A_m$ and $R_m=(q+mv)/(q+v+mv^2)$. Then $A_m\le7/3$, $|\partial_mA_m|\le4/3$, $0\le R_m\le1$, and

$$
0\le\partial_mR_m
=\frac{v^2(1-q)+qv}{(q+v+mv^2)^2}\le1.
$$

Thus $|\partial_mF_m|<4$ uniformly. At $m=p$ the identity $(q+pv)(1+v)=q+v+pv^2$ gives

$$
F_p(v)=\frac{a+s_0v+(qp/a)s_0^2v^2}{1+v}.
\tag{274.3}
$$

After division by $1+v$ its non-affine coefficient is $a-s_0+(qp/a)s_0^2\ge1/4$. The positive moment is explicit:

$$
\int_1^2\frac{f(v)}{1+v}\,dv
=74\log(3/2)-30
=\int_1^2\frac{2g(v)}{(1+v)^3}\,dv\ge\frac1{405}.
\tag{274.4}
$$

Since $\int|f|\le1$, if $c_s^2/q\le\varepsilon_0=1/12960$, the perturbation of the moment is at most $4\varepsilon_0=1/3240$, whereas the commuting moment is at least $1/1620$. Therefore $|\int fG|\ge1/(3240s_0)$. Here $d_0\le7/3$, $a+u\le2$ and $du=s_0dv$. Cauchy–Schwarz gives, with deliberately coarse constants, $E(H)\ge|j|/(7560\sqrt{2s_0})$. Since $|j|/\sqrt{s_0}=\sqrt{aq}|v_\perp|/2$, this proves the transverse bound. If $c_s^2/q\ge\varepsilon_0$, Lemma 272.1 supplies it instead. No bound on $p^{-1}$ or $q/b$ entered.

For the population coordinate use (273.3) and the two intercept moments. On $u\in[1,2]$, $d_0\le13/3$ and $(q+(k/b)u)/d_1\le1/u$, so $|B_{\rm top}|\le22/3$. On $u=bv$, $d_1/b\le4$, $d_0\ge3/4$ and $p+bhu=p+(k/a)bv\le7/6$, so $|B_{\rm bot}|/b\le83/9$. These are absolute estimates even when $h$ diverges. The same Hermitian fit therefore obeys $c_s|z|\le C[E(H)+|j|]$. The transverse bound absorbs $|j|$ because $x\le\sqrt q$; it also controls $|a-p||v_\perp|=(q-b)|v_\perp|$. Lemma 272.1 controls $c_s|v_\perp|$. Minimize after combining these inequalities. $\square$

## 275. The near-scalar reference and its vanishing nonlinear directions

**Lemma 275.1 (Uniform coercivity for Q at least I/4).** Suppose $I/4\le Q\le I$, $P>0$, and put $L=Q^{-1/2}PQ^{-1/2}$. In a fixed eigenbasis $L=\operatorname{diag}(\lambda_0,\lambda_1)$ write $T=Q^{1/2}GQ^{1/2}$, $G=\gamma I+zZ+sX+tY$, and $\delta=|\lambda_1-\lambda_0|$. For the residual objective (272.2) with tangent $T$,

$$
\delta\bigl(|v_\perp|+|Q_{01}||z|\bigr)\le C_e e(T).
\tag{275.1}
$$

*Proof.* First, uniformly over every constant Hermitian fit,

$$
\|R_0\|_2+\|R'_0\|_2\le C E(H).
\tag{275.2}
$$

To see this, diagonalize $Q$ temporarily and use (272.1). Both eigenvalues of $Q$ are at least $1/4$, and $k=\det P\le1/4$. On $[0,1]$, $d_i,d_i'$ are uniformly bounded, $d_i(0)\ge1/4$, and $d_0d_1$ times each of the four entries of $R_u$ is a polynomial of degree at most four. Evaluation and first-derivative evaluation at zero are bounded functionals on this finite-dimensional polynomial space with its $L^2[0,1]$ norm. For example their squared norms in the monomial Gram matrix are $25$ and $4800$. Multiplication by the bounded denominator and the quotient rule prove (275.2), since $(Q+uI)^{-1}\ge I/2$. The constants are independent of $H$ and the smallest eigenvalue of $P$.

Set $A_0=Q^{-1}T$. The Sylvester equation gives the exact identities

$$
\begin{aligned}
R_u&=(I-uK_u)(H-PA_0)+Q[K_u,A_0],\\
R_0&=H-TQ^{-1}P,\qquad H-PA_0=R_0^*,\\
R_0-R_0^*&=PA_0-TQ^{-1}P=Q^{1/2}[L,G]Q^{1/2},\\
K'_0&=-Q^{-2}P^2,\qquad
Q^{1/2}K'_0Q^{-1/2}=-Q^{-1}LQL.
\end{aligned}
\tag{275.3}
$$

In particular the coefficient in the third line is exactly one. Differentiating the first line gives $R'_0=-K_0R_0^*+Q[K'_0,A_0]$. All conjugations by $Q^{\pm1/2}$ and $K_0$ are uniformly bounded, so (275.2) controls both $[L,G]$ and $[B',G]$, where $B'=Q^{-1}LQL$.

The first commutator controls $\delta|v_\perp|$. Since $\|L\|\le4$,
$B'-L^2=Q^{-1}[L,Q]L$ and $\|B'-\lambda_0^2I\|\le C\delta$. Its off-diagonal entries are exactly

$$
B'_{01}=(\lambda_0-\lambda_1)(Q^{-1})_{00}Q_{01}\lambda_1,\qquad
B'_{10}=(\lambda_1-\lambda_0)(Q^{-1})_{11}\overline{Q_{01}}\lambda_0.
\tag{275.4}
$$

At least one $\lambda_i\ge1$ because $\operatorname{Tr}(QL)=1$, and $(Q^{-1})_{ii}\ge1$. Thus at least one entry has magnitude at least $\delta|Q_{01}|$. Its commutator with $zZ$ detects $\delta|Q_{01}||z|$; the transverse contribution is at most $C\delta|v_\perp|$, already controlled. Taking the infimum proves (275.1). If $\delta=0$, $L=I$ and the ordinary map is affine. $\square$

**Lemma 275.2 (The nonlinear scales agree with the coercive scales).** On every fixed shape ball $|v|\le\rho_0<1$, the ordinary map has precisely the following sufficient nonlinear controls: for skew $Q$, $c_s|v|+|a-p||v_\perp|$; for $Q\ge I/4$ in the $L$ basis, $\delta(|v_\perp|+|Q_{01}||z|)$.

*Proof.* For skew $Q$, put $M=Q^{1/2}(I+v\cdot\sigma)Q^{1/2}$, $g=\sqrt{1-|v|^2}$ and $\tau=\operatorname{Tr}(M+xgI)$. Its positive root is $(M+xgI)/\sqrt\tau$, and

$$
L=(p/a)I+\delta_d\Pi_1+(c_s/x)X,\qquad
\delta_d=q/b-p/a,\qquad \delta_db=(a-p)/a.
\tag{275.5}
$$

Every entry and relevant product-rule derivative of $(M+xgI)X(M+xgI)$ has a factor $O(x)$. Since $\tau\ge1-\rho_0$ and derivatives of $g,\tau^{-1}$ are uniformly bounded, the $X$ part has Hessian bounded by $C_{\rho_0}c_s$, even when $c_s/x$ is unbounded. For the diagonal part the exact complex second-column identity is

$$
\sqrt M\Pi_1\sqrt M-b(1-z)\Pi_1
=b\begin{pmatrix}
a(s^2+t^2)/\tau&(s-it)[x(1-z)+ag]/\tau\\
(s+it)[x(1-z)+ag]/\tau&-a(s^2+t^2)/\tau
\end{pmatrix}.
\tag{275.6}
$$

After division by $b$ the right side is $sG_s(v)+tG_t(v)$, where both coefficient matrices are uniformly Lipschitz on the fixed ball. Thus its nonlinear coefficient is $|\delta_d|b\le(4/3)|a-p|$, and no population-direction coercivity is needed when $c_s=0$.

For $Q\ge I/4$ use the $L$ basis and define

$$
\Psi_Q(v)=\sqrt{M(v)}\Pi_1\sqrt{M(v)}-M(v)_{11}\Pi_1,
\quad M(v)=Q^{1/2}(I+v\cdot\sigma)Q^{1/2}.
\tag{275.7}
$$

Outside affine terms the ordinary map is $(\lambda_1-\lambda_0)\Psi_Q(v)$. Bounded derivatives of the positive two-by-two root on $M(v)\ge(1-\rho_0)I/4$ give

$$
\Psi_Q(v)-\Psi_Q(0)=sG_s(v)+tG_t(v)+zG_z(z),
\tag{275.8}
$$

by integrating transverse derivatives from $(z,0,0)$ to $v$, and the axis derivative from zero to $z$. The first two coefficients are uniformly Lipschitz. The last has Lipschitz constant $C_{\rho_0}|Q_{01}|$: for diagonal $Q$, $\Psi_Q(z,0,0)=0$ identically; the segment from $Q$ to its diagonal part remains at least $I/4$. Bounded mixed $Q,z$ derivatives give $\|\partial_z\Psi_Q(z,0,0)\|_1+\|\partial_z^2\Psi_Q(z,0,0)\|_1\le C_{\rho_0}|Q_{01}|$. This proves the claimed factor, including at scalar $Q$, without dividing by a gap. $\square$

## 276. The varying scalar coordinate and the exact physical mean

For each actual physical block write

$$
T_{j,i}=w_iQ^{1/2}(\gamma_{j,i}I+v_{j,i}\cdot\sigma)Q^{1/2},\qquad
cI\le\gamma_{j,i}I+v_{j,i}\cdot\sigma\le CI.
\tag{276.1}
$$

The scalar $\gamma_{j,i}$ is distinct from the source-label weight $\alpha_j$. Suppress $i$ in one cell and set $\xi_j=v_j/\gamma_j$, $\bar\gamma=\sum_j\lambda_j\gamma_j$, $\mu_j=\lambda_j\gamma_j/\bar\gamma$. Its actual mean is $w_i\bar\gamma M(\bar\xi)$ with $\bar\xi=\sum_j\mu_j\xi_j$. The shape ball has radius $\rho_0=1-c/C<1$. The exact scalar-plus-Pauli norm and actual radius give

$$
\gamma_j|\xi_j-\bar\xi|
\le|v_j-\bar v|+|\gamma_j-\bar\gamma||\bar\xi|\le r,\qquad
\sum_j\mu_j|\xi_j-\bar\xi|\le2\sum_j\mu_j|\xi_j|.
\tag{276.2}
$$

**Lemma 276.1 (Actual blockwise perspective drift).** Let $m(v)$ denote the appropriate homogeneous nonlinear control in Lemma 275.2. Then

$$
\|W_{b,i}\|_1\le C_{c,C}r\,w_i\sum_{j\in b}\lambda_jm(v_{j,i}).
\tag{276.3}
$$

*Proof.* The ordinary map is homogeneous of degree one in each block. Its affine part cancels at the actual perspective mean. Taylor's formula for the skew $X$ part gives $Cw_ic_s\sum\lambda_j\gamma_j|\xi_j-\bar\xi|^2$. Bound one factor by $r/c$ and use (276.2) for the other. For each remaining factor $\xi_aG_a(\xi)$ in (275.6) or (275.8), subtract $G_a(\bar\xi)$ from its average. The constant-coefficient terms cancel exactly because $\sum\mu_j\xi_{j,a}=\bar\xi_a$. Its remainder is at most its Lipschitz constant times $(r/c)\sum\mu_j|\xi_{j,a}|$. The constant $\Psi_Q(0)$ also cancels, since $\sum\lambda_j\gamma_j=\bar\gamma$. Reinserting $w_i\bar\gamma$ gives (276.3), with precisely the stated vanishing coefficients. $\square$

The exact scalar zero fit is $(T,H)=(w_i\gamma Q,w_i\gamma P)$. Subtract it from the constant Hermitian fitting problem. Homogeneity and the comparison of row weights in (235.1) give

$$
w_i m(v_{j,i})\le C_{c,C}e_i(T_{j,i}),\qquad
(Cw_iQ+uI)^{-1}\ge C^{-1}(Q+uI)^{-1}.
\tag{276.4}
$$

For skew $Q$ the normalized tangent in (272.2) carried a factor $1/2$, so its physical scaling is exactly $2w_i$; this only changes an absolute constant. Summing (276.3), applying Cauchy–Schwarz over $n$ blocks and then the exact linear budget (235.2) already proves the preliminary estimate $C_{c,C}\sqrt n\,r\sqrt{(1+\operatorname{TV}(\alpha,\beta))\Delta}$. The next section removes this block-count factor by a sharper use of the actual physical source.

## 277. A block budget with total weight two and the same-state pinching argument

**Lemma 277.1 (Blockwise true-loss budget).** First suppose the actual sources also preserve the physical $K$ blocks and $P>0$. Put $S_j^{\rm src}=\ell_j\rho_j$, $\ell_j=\alpha_j/\beta_j$, and let $S_{j,i}^{\rm src}$ be its actual $i$-th block. Define

$$
\begin{aligned}
M_{j,i}&=\max\{w_i,\operatorname{Tr}S_{j,i}^{\rm src}\},\\
e_\sharp(T_{j,i})^2&=\inf_{H=H^*}\int_0^\infty
\|(CQ+uI)^{-1/2}[(I-uK_u)H-T_{j,i}K_u]\|_2^2\,du.
\end{aligned}
\tag{277.1}
$$

The same actual aggregate $P,Q$ defines every $K_u$. Then

$$
\sum_{j,i}\frac{\beta_j}{M_{j,i}}e_\sharp(T_{j,i})^2\le\Delta,\qquad
\sum_{j,i}\beta_jM_{j,i}\le2,\qquad
\sum_{j,i}\beta_je_\sharp(T_{j,i})\le\sqrt{2\Delta}.
\tag{277.2}
$$

*Proof.* Use exactly the supported physical residual identity (235.3), with $\mathcal E_{j,u}=S_j^{\rm src}-T_jK_u-uK_uS_j^{\rm src}$. The diagonal matrix-block subspaces are invariant under $H_{j,u}=L_{T_j}+uR_{S_j^{\rm src}}$, and the residual is in their direct sum. On block $i$,

$$
0\le H_{j,i,u}=L_{T_{j,i}}+uR_{S_{j,i}^{\rm src}}
\le Cw_iL_Q+u(\operatorname{Tr}S_{j,i}^{\rm src})I
\le M_{j,i}(CL_Q+uI).
\tag{277.3}
$$

Apply the range-restricted variational comparison (235.4). In detail, for $E\in\operatorname{ran}H$, the supremum of $2\operatorname{Re}\langle E,X\rangle-\langle X,HX\rangle$ over all matrices equals $\langle E,H^\dagger E\rangle$; kernel components vanish. Comparing its quadratic term with the positive definite right side of (277.3) bounds it below by the inverse quadratic of that right side. Thus no unrestricted ordering of pseudoinverses is used. The actual constant Hermitian fit $H=S_{j,i}^{\rm src}$ is admissible. Minimize, integrate and sum the exact block costs to obtain the first inequality of (277.2).

Moreover $M_{j,i}\le w_i+\operatorname{Tr}S_{j,i}^{\rm src}$, so

$$
\sum_{j,i}\beta_jM_{j,i}
\le\sum_j\beta_j(1+\ell_j)
=\sum_j(\beta_j+\alpha_j)=2.
\tag{277.4}
$$

Weighted Cauchy–Schwarz with these very weights proves the final inequality. It introduces no factor $\sqrt n$. The range argument includes singular individual sources and zero source-label weights. $\square$

The single-block coercivity also applies to $e_\sharp$, since $(CQ+uI)^{-1}\ge C^{-1}(Q+uI)^{-1}$. The physical tangent carries its factor $w_i$. Lemma 276.1 and (277.2) therefore give $\sum_b\beta_b\|W_b\|_1\le A(c,C)r\sqrt\Delta$ for block-preserving sources.

**Proposition 277.2 (The same drift for arbitrary source coherences).** The identical estimate holds for the original coherent physical sources; the actual compression and decoder need no pinching.

*Proof.* Apply the physical pinching $\mathcal E_K$ only as an auxiliary comparison in the loss lower bound. Set $\rho'=\bigoplus_j\alpha_j\mathcal E_K(\rho_j)$. This channel fixes every $T_j$ and hence $\sigma$. It leaves every original label weight and retained conditional marginal unchanged, because $\operatorname{Tr}_K\mathcal E_K(\rho_j)=\operatorname{Tr}_K\rho_j$. In particular the actual retained state is the same $P$, and

$$
\Delta'=D(\rho'\Vert\sigma)-D(P\Vert Q)\le\Delta.
\tag{277.5}
$$

For the fixed original grouping, the reference cells $S_b$ are identical and $L'=Q^{-1/2}P Q^{-1/2}=L$. Therefore $\Phi'=\Phi$ and every $W_b'=W_b$ exactly, on the same physical datum. Apply the block-preserving estimate to $\rho'$ and use (277.5). The result is (271.5) for the original source. This is data processing of the genuine entropy loss with its unchanged retained subtraction; no comparison of an auxiliary surrogate is substituted. $\square$

## 278. The actual decoder, dimensional bookkeeping and singular sources

**Lemma 278.1 (Core-size-independent conjugation coefficient).** For an actual cell of radius $r\le c/2$, put $V_j=\sqrt{T_j}S_b^{-1/2}$. Then

$$
\|V_j-I\|\le v_r=\sqrt{12}\,r/c,\qquad
\|F-V_jFV_j^*\|_1\le(2+v_r)v_r\|F\|_1
\tag{278.1}
$$

for every supported Hermitian $F$, including arbitrary inter-block coherences.

*Proof.* The actual means satisfy $S_b\ge cB$ and $(1-r/c)S_b\le T_j\le(1+r/c)S_b$. On every physical block $T_{j,i},S_{b,i}\ge cw_iQ>0$, so the same-support hypothesis of Continuation II Lemma 193.3/(193.16) holds on exactly the same two-dimensional physical space, regardless of the source rank. Apply it with $d=2$ and $\varepsilon=r/c\le1/2$. It gives $\|V_{j,i}-I\|\le\sqrt{12}r/c$. Since $V_j$ is their direct sum, its operator norm is their maximum. Finally $F-V_jFV_j^*=(I-V_j)F+V_jF(I-V_j^*)$ and $\|V_j\|\le1+v_r$. Hölder proves the trace estimate on the full coherent $F$. $\square$

*Proof of Theorem 271.1 for faithful P.* The actual reference recovery and same-$Q$ entropy identity are precisely (201.4)–(201.7). They have no equal-population assumption. Set $d=2n$, $C_0=8+2\sqrt2$, $B_0=\sqrt{C_0+4}$ and $F_j=\ell_j\rho_j-\Phi(T_j)$. Their exact residual bound is $\sum_j\beta_j\|F_j\|_1\le B_0\sqrt\Delta$.

For $0<\Delta\le D_*$ choose $z>0$, $\Lambda\ge3$ and $M_0>0$ with

$$
\log\Lambda-1\ge8\sqrt{D_*}/z,\qquad M_0\ge12\Lambda C_0/z.
\tag{278.2}
$$

The signed partition proved in §268 applies to these very $F_j$: its likelihood and residual tails each cost at most $z\sqrt\Delta/4$, and a trace-norm net on the remaining radius-$M_0$ ball costs at most $z\sqrt\Delta/2$. It uses at most

$$
N_{\rm res}=1+(1+4M_0/z)^{(2n)^2}
\tag{278.3}
$$

cells. Every refinement satisfies $\sum_j\beta_j\|F_j-\bar F_{g(j)}\|_1\le2z\sqrt\Delta$. For specificity, the inherited inequalities are $\sum_{\ell_j\le\Lambda}\beta_j\|F_j\|_1^2\le3\Lambda C_0\Delta$ and $\sum_{\ell_j>\Lambda}\beta_j\|F_j\|_1\le2\Delta/(\log\Lambda-1)$; they follow from (201.7), qubit conditional recovery and $h(\ell)=\ell\log\ell-\ell+1$, including $\ell=0$. Thus no additional population hypothesis enters this use of §268.

Cover the reference coordinates (276.1), in max operator norm and real dimension $4n$, at radius $r/2$ with at most $(1+4C/r)^{4n}$ representatives, and refine by that signed partition. Each actual cell has diameter at most $r$ and its actual mean has radius at most $r$. Hence its output environment dimension is at most

$$
n(1+4C/r)^{4n}N_{\rm res}.
\tag{278.4}
$$

Use the actual supported branches $\sqrt{\lambda_j}V_j$. Their exact identities are

$$
\sum_{j\in b}\lambda_jV_j^*V_j=I,\qquad
V_j\Phi(S_b)V_j^*=\Phi(T_j).
\tag{278.5}
$$

Adjacent reference roots cancel without a commutation assumption. Complete by the fixed complement reset if the ambient space is larger. Thus the actual decoder is CPTP, $\mathcal D_\sigma(Y_T)=Y$ exactly, and the full cell channel is contractive on supported Hermitian matrices. Inserting the actual source $X_b=\beta_b[\Phi(S_b)+\bar F_b+W_b]$ gives precisely the three terms of (201.4). By (271.5), Lemma 278.1 and the residual budget,

$$
q_{\rm dec}\le
[2z+A(c,C)r+B_0(2+v_r)v_r]\sqrt\Delta,
\qquad v_r=\sqrt{12}r/c.
\tag{278.6}
$$

All coefficients in this bracket are independent of $n$. For example, take $z=a_*/4$ and

$$
r=\min\left\{c/2,\frac{a_*}{2A_{\rm alloc}}\right\},\qquad
A_{\rm alloc}=A(c,C)+\frac{\sqrt{12}}cB_0(2+\sqrt3).
\tag{278.7}
$$

Then the bracket is at most $a_*$. Only the finite-net counts (278.3)–(278.4) retain the core-size dependence. Grouping keeps $R,K$ and both actual retained marginals, so data processing gives $0\le\Delta_T\le\Delta$. At $\Delta=0$, supported Petz equality gives $\rho=Y$ and $\rho_T=Y_T$; grouping into one external cell and using (278.5) gives zero decoder error. This proves the faithful-source theorem.

For singular aggregate $P$, keep this finite datum, its reference, chart and physical support fixed, and set $\rho_\varepsilon=(1-\varepsilon)\rho+\varepsilon\sigma$. The reference is faithful on the finite actual core and every original label has $\beta_j>0$. Therefore $P_\varepsilon=(1-\varepsilon)P+\varepsilon Q>0$, all needed source-label masses are positive, and the perturbation stays on that same support. Both terms of the true loss converge by finite-dimensional relative-entropy continuity there. Apply the uniform faithful theorem with loss cap $D_*+1$ for sufficiently small $\varepsilon$.

The input label set is finite, and the output count is uniformly bounded. There are only finitely many deterministic groupings up to output relabeling. Along a sequence $\varepsilon\downarrow0$, choose one fixed grouping. Its actual reference means and completed ordinary reference decoder depend only on the fixed reference and grouping; they are identical throughout this sequence. Its source error, recomputed benchmarks and true compressed loss converge, because the source and benchmarks depend linearly on the physical source and relative entropy is continuous on the fixed supported pair. Equations (271.5)–(271.6) pass to the original singular source, including zero loss, with the same coefficients. This uses a fixed finite-input limiting argument, without claiming a dimension-uniform convergence rate. $\square$

## 279. Conditional strict transfer and the exact remaining scope

**Corollary 279.1 (Conditional strict score above six).** If an actual datum of §271 has $\Delta>0$ and $\|\rho-Y\|_1^2/\Delta>6+\xi$, $\xi>0$, it admits a grouping with positive true compressed loss and score greater than $6+\xi/2$. Its output environment bound depends only on $n,c,C,\xi$.

*Proof.* Full trace distance is at most two, so $\Delta<4/(6+\xi)<2/3$. Apply Theorem 271.1 with $D_*=2/3$ and $a_*<\sqrt{6+\xi}-\sqrt{6+\xi/2}$. Exact reverse benchmark transport and CPTP contraction give $\|\rho_T-Y_T\|_1\ge\|\rho-Y\|_1-q_{\rm dec}>\sqrt{6+\xi/2}\sqrt\Delta$. A zero compressed loss would imply $\rho_T=Y_T$ by supported Petz equality. Therefore $0<\Delta_T\le\Delta$, proving the score assertion. $\square$

The actual retained reference has rank two, and may approach either a pure state or a scalar state. The actual source may have any rank. The reference chart still has one product anchor, positive $w_i$, fixed $c,C$, and reference matrices preserving the fixed physical $K$ blocks. Source coherences across those blocks are allowed throughout the delivered compression and decoder. This theorem does not construct a strict-score seed. The unrestricted $C(2)=6$ problem and existence of a strict score above six remain outstanding. A coefficient independent of $n$ does not supply an output-label bound independent of $n$.

## 280. Exact inputs, authorship, inherited contracts and review boundary

The author's [bounded-ratio proof](../next-petz-all-retained-pairs-product-chart-20261204/proof.txt), [unrestricted-population supplement](../next-petz-all-retained-pairs-product-chart-20261204/unrestricted-source.txt), [all-pairs completion](../next-petz-all-retained-pairs-product-chart-20261204/all-retained-pairs.txt) and [explicit physical transfer](../next-petz-all-retained-pairs-product-chart-20261204/transfer-details.txt) supply §§272–276 and the singular-source argument. The [block-preserving source supplement](../next-petz-all-retained-pairs-product-chart-20261204/block-preserving-source.txt) supplies the weighted budget, same-state pinching corollary and per-qubit conjugation improvement in §§277–278. These exact authored files are preserved as companions, with their hashes in the [input manifest](../next-petz-all-retained-pairs-product-chart-20261204/input-manifest.json).

The [skew independent audit](../next-petz-all-retained-pairs-product-chart-20261204/independent/skew-audit.txt), flight `6b12b13f53b1eea3c34e29ab`, approves the skew-reference extension and explicitly checks its inherited source contracts. The [complete Pro audit](../next-petz-all-retained-pairs-product-chart-20261204/oracle-complete-audit.txt) accepts the complete all-pair scope modulo those exact contracts. Its displayed near-zero subtraction mistakenly inserts a factor two: (275.3) retains the author's exact factor-one formula, directly from $R_0=H-TQ^{-1}P$ and Hermiticity. The terminal [independent all-pair audit](../next-petz-all-retained-pairs-product-chart-20261204/independent/all-audit.txt), flight `6b12b4063b66211e6ac1b034`, approves the complete fixed-core theorem, independently verifies the same correction, and checks the exact inherited contracts, perspective transfer and singular-source limit. Its [checker](../next-petz-all-retained-pairs-product-chart-20261204/independent/audit_checks.py) separates symbolic identities from finite numerical diagnostics; only the analytic arguments establish uniform estimates.

The separate [core-size Pro audit](../next-petz-all-retained-pairs-product-chart-20261204/oracle-core-size-audit.txt) accepts the stronger coefficient theorem subject to same-state, support and true-loss data-processing hypotheses. Proposition 277.2 and Lemma 278.1 explicitly verify those hypotheses on the original physical data. The all-pair independent review is attributed to its stated fixed-core scope; it is not presented as an additional independent review of this later coefficient improvement. Exact terminal review receipts accompany both independent audits.

The inherited contracts are the full physical supported residual identity and range comparison (235.3)–(235.4), the weighted linear entropy budget (235.2), same-$Q$ signed residual and completed-decoder identities (201.4)–(201.7), the explicit dimension-$2n$ partition in §268, and the same-support relative-order estimate in Continuation II Lemma 193.3/(193.16). They are read at the official Theory source revision cited at the start of this volume. The exact [product-chart input](../next-petz-fixed-core-product-chart-20261204/product-chart.txt), already published with #402, supplies their original assembly. The theorem uses one constant Hermitian fit on the full shift axis and the actual aggregate $P,Q$; it imports neither an unweighted squared entropy budget nor conditional replacements for the aggregate source.

This is repository-derived mathematics using Sylvester identities, positive matrix roots, entropy data processing and finite-dimensional packing. The implementation uses the repository writing and scoped-ingestion skills. Existing independent and Pro reviews retain their distinct authorship; the publishing agent checks exact input bytes, the displayed correction, actual inherited hypotheses and scoped ingestion. The finite exact verifier certifies its algebraic identities, while the analytic moment estimates and physical transfer are the proofs above. No numerical diagnostic is used as a proof of an infinite uniform assertion, and no new external priority or formal verification is claimed.

## 追加锚（本行以下为增补区）
