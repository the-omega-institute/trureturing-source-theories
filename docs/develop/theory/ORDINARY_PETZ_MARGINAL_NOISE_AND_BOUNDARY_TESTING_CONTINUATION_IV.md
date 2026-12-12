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

## 281. Multiscale obstruction in the product-forward testing window

This increment appends to §§271–280 at Theory revision `fafde279d14d05100d57e5a7d168f6314093e5d2` (PR #403). It does not change those statements or their bytes. Sections 281–282 specify an actual two-marginal physical family and prove the dimension budget for arbitrary quantum environment outputs; §283 matches that budget; §§284–286 give the many-copy testing limit, the exact binary reverse deficiency and the resulting local dimension requirement. Section 287 records sources and scope. All logarithms are natural, $F(A,B)=\|\sqrt A\sqrt B\|_1$ is root fidelity, $d(A,B)=\|A-B\|_1/2$, and $\Phi$ is the standard normal distribution function.

**Theorem 281.1 (Physical product-forward testing obstruction).** For each integer $m\ge1$, let $E_m$ have orthonormal labels $(i,e)$, $1\le i\le m$, $e\in\{-1,1\}$, and let $R=\mathbb C^2$ with Pauli matrix $Z$. Put

$$
a_i=2^{-i},\qquad S_m=\sum_{i=1}^m4^i,\qquad w_{i,e}=\frac{4^i}{2S_m},
$$

$$
\rho_{m,u}=\bigoplus_{i,e}w_{i,e}\frac{I_R+u e a_iZ}{2},\quad -1\le u\le1,
\qquad \sigma_m=\rho_{m,0},\quad \rho_m=\rho_{m,1}.
\tag{281.1}
$$

These are faithful normalized physical input states. For the channel $\mathcal N_m=\operatorname{Tr}_{E_m}$, take the Stinespring identification of the input with $E_m\otimes R$ (or its swap when the output factor is written first). Its actual complementary and retained marginals are, for every $u$,

$$
\mathcal N_m^c(\rho_{m,u})=\sigma_{E_m}=\sum_{i,e}w_{i,e}|i,e\rangle\langle i,e|,
\qquad \mathcal N_m(\rho_{m,u})=I_R/2,
\qquad \sigma_m=\sigma_{E_m}\otimes I_R/2.
\tag{281.2}
$$

The ordinary reference Petz map is $\mathcal R_{\sigma_m,\mathcal N_m}(Y)=\sigma_{E_m}\otimes Y$, so its return on the common retained state is exactly $\sigma_m$. The true relative-entropy loss and the unhalved residual satisfy

$$
\begin{aligned}
\Delta_m&=D(\rho_m\|\sigma_m)-D(\mathcal N_m\rho_m\|\mathcal N_m\sigma_m)
 =\frac1{S_m}\sum_{i=1}^m4^ih(a_i),\\
h(a)&=\frac{(1+a)\log(1+a)+(1-a)\log(1-a)}2,\\
\frac{m}{2S_m}&\le\Delta_m\le\frac{2m}{3S_m},\\
r_m:=\|\rho_m-\sigma_m\|_1&=\frac{\sum_{i=1}^m2^i}{S_m}<\frac2{\sqrt{S_m}},
\qquad \frac{r_m^2}{\Delta_m}<\frac8m.
\end{aligned}
\tag{281.3}
$$

Fix $\lambda>0$ and take $m\to\infty$ with $N_m=\lfloor\lambda/\Delta_m\rfloor$. For each copy choose a fixed, hypothesis-independent environment CPTP encoder $\mathcal T_{m,j}:E_m\to A_{m,j}$, $\dim A_{m,j}\le k_m$, and preserve $R$. The encoders may differ across copies and depend on $m,N_m$. Define

$$
P_{m,\theta}=\rho_{m,\theta}^{\otimes N_m},\qquad
Q_{m,\theta}=\left[\bigotimes_{j=1}^{N_m}(\mathcal T_{m,j}\otimes\operatorname{id}_R)\right](P_{m,\theta}),\qquad \theta\in\{0,1\},
$$

$$
\delta_m=\inf_{\mathcal K_m\ \mathrm{CPTP}}\max_{\theta\in\{0,1\}}
 d(\mathcal K_m(Q_{m,\theta}),P_{m,\theta}).
\tag{281.4}
$$

Here $\mathcal K_m$ is one common, arbitrary collective reverse channel from all compressed copies to the full input copies. Every accessible environment output degree of freedom, including a stored classical outcome, is counted in $k_m$. If $k_m=o(m)$, uniformly over all such forward encoders,

$$
\begin{aligned}
d(P_{m,1},P_{m,0})&\longrightarrow q_\lambda=2\Phi(\sqrt{\lambda/2})-1,\\
d(Q_{m,1},Q_{m,0})&\longrightarrow0,\\
\delta_m&\longrightarrow \frac{q_\lambda}{2}=\Phi(\sqrt{\lambda/2})-\frac12>0.
\end{aligned}
\tag{281.5}
$$

For any $0\le\varepsilon<q_\lambda/2$, a sequence with $\limsup_m\delta_m\le\varepsilon$ must obey

$$
\liminf_{m\to\infty}\frac{k_m}{m}\ge
\frac{(q_\lambda-2\varepsilon)^2}{16\lambda}>0.
\tag{281.6}
$$

Local dimension $2m$ suffices for zero deficiency. Thus the minimum local dimension required for any such fixed sufficiently small reverse-error target has order $\Theta(m)$ within this product-forward class. The proof is supplied in §§282–286.

*Physical loss and decoder proof.* Summing (281.1) over $Z$ outcomes gives $\sigma_{E_m}$, while summing over $e$ cancels its signed term and gives $I_R/2$. All eigenvalues are $w_{i,e}(1+u e a_i z)/2>0$, $z\in\{-1,1\}$. The adjoint of partial trace is $Y\mapsto I_{E_m}\otimes Y$; substitution in the ordinary Petz formula gives the stated map. The output relative entropy is zero, and the input relative entropy is the displayed sum of $h$. Since $h(0)=h'(0)=0$ and $1\le h''(a)=1/(1-a^2)\le4/3$ for $0\le a\le1/2$, integration gives $a^2/2\le h(a)\le2a^2/3$. Each scale contributes $1/S_m$ to $\sum_i4^ia_i^2/S_m$, proving the loss bounds. Direct diagonal subtraction gives $r_m$. Also

$$
\frac{(\sum_i2^i)^2}{S_m}=3\frac{2^m-1}{2^m+1}<3<4,
$$

which proves the residual bounds. Compressing the environment to dimension one and then applying the actual map $Y\mapsto\sigma_{E_m}\otimes Y$ transports the reference exactly and has source error $r_m<2\sqrt{2/m}\sqrt{\Delta_m}$. This is the same physical reference return, without replacing either marginal or the entropy loss. $\square$

## 282. An all-effects budget for arbitrary quantum output

**Lemma 282.1 (Quantum output dimension budget).** Fix $m$ and any environment CPTP map $\mathcal T:E_m\to A$, $\dim A\le k$. Write $S=S_m$, $w=w_{i,e}$ and

$$
\tau_{i,e}=\mathcal T(|i,e\rangle\langle i,e|),\qquad
\omega=\sum_{i,e}w_{i,e}\tau_{i,e},\qquad
X=\sum_{i,e}w_{i,e}e a_i\tau_{i,e}.
$$

In the retained $Z$ basis the actual compressed experiment is

$$
C_u=(\mathcal T\otimes\operatorname{id}_R)(\rho_{m,u})
 =\frac{\omega+uX}{2}\oplus\frac{\omega-uX}{2}.
\tag{282.1}
$$

Let $H=\operatorname{supp}\omega$ have dimension $r\le k$. Every $\tau_{i,e}$ is supported on $H$, and

$$
-\omega/2\le X\le\omega/2,\qquad
\omega/2\le\omega+uX\le3\omega/2\quad (|u|\le1).
\tag{282.2}
$$

Thus the component states have common support even when the ambient outputs are singular or noncommuting. For every POVM $(B_y)$ on $H$, with $p_y=\operatorname{Tr}(B_y\omega)$ and $x_y=\operatorname{Tr}(B_yX)$,

$$
\sum_{p_y>0}\frac{x_y^2}{p_y}\le\frac{8r}{S}\le\frac{8k}{S}.
\tag{282.3}
$$

The SLD Fisher information of $C_u$ at zero and its root-fidelity gap satisfy

$$
J(C_u)|_{u=0}\le\frac{8k}{S},\qquad
1-F(C_1,C_0)\le\frac{4k}{S}\le8\frac{k}{m}\Delta_m.
\tag{282.4}
$$

*Proof.* Each $\tau_{i,e}$ is a density matrix and $\tau_{i,e}\le I_H$. Positivity and strictly positive weights show that a vector in $\ker\omega$ is killed by every $\tau_{i,e}$. The score bound $a_i\le1/2$ gives (282.2), so restriction to $H$ is valid.

For an effect $B\ge0$ on $H$, put $p=\operatorname{Tr}(B\omega)$, $x=\operatorname{Tr}(BX)$ and $b=\operatorname{Tr}B$. For any $t>0$, the terms with $a_i\le t$ contribute at most $tp$ to $|x|$. The remaining terms contribute at most

$$
b\sum_{a_i>t}\frac{2^i}{S}\le\frac{2b}{St}.
$$

Indeed the relevant initial geometric sum is less than $2/t$. Minimizing $tp+2b/(St)$ proves $x^2\le8pb/S$ for $p>0$; for $p=0$, (282.2) gives $x=0$. Summing over any POVM uses $\sum_y\operatorname{Tr}B_y=r$ and proves (282.3). This holds for every POVM, with no restriction on its number of outcomes.

For completeness, on $H$ the SLD $L=L^*$ is the unique solution of $(\omega L+L\omega)/2=X$. If $\omega$ has eigenvalues $\lambda_a>0$, then

$$
L_{ab}=\frac{2X_{ab}}{\lambda_a+\lambda_b},\qquad
J=\operatorname{Tr}(\omega L^2)=\operatorname{Tr}(XL)
 =\sum_{a,b}\frac{2|X_{ab}|^2}{\lambda_a+\lambda_b}.
$$

Hilbert–Schmidt Cauchy–Schwarz gives $x_y^2\le p_y\operatorname{Tr}(B_yL\omega L)$, hence every measurement's Fisher information is at most $J$. The spectral projectors of $L$ attain equality, since $x_y=\ell_y p_y$. Therefore (282.3) bounds $J$ itself. The actual retained-block experiment (282.1) has SLD $L\oplus(-L)$ at zero and information exactly $J$, including arbitrary joint measurements on $A\otimes R$. The original physical experiment has score $e a_i z$ and information $m/S$.

For either sign, the normalized measured distributions obey the exact identity

$$
1-\sum_y\sqrt{p_y(p_y\pm x_y)}
 =\frac12\sum_y(\sqrt{p_y\pm x_y}-\sqrt{p_y})^2
 \le\frac12\sum_{p_y>0}\frac{x_y^2}{p_y}\le\frac{4r}{S}.
\tag{282.5}
$$

Rationalization bounds each square by $x_y^2/p_y$; zero $p_y$ forces zero $x_y$. The Fuchs–Caves formula identifies root fidelity with the infimum of measured affinities. Because (282.5) holds for every POVM, it gives $1-F(\omega\pm X,\omega)\le4r/S$. Root fidelity of equal-weight direct sums is the corresponding average, giving (282.4). No simultaneous diagonalization of the quantum outputs is used. $\square$

**Corollary 282.2 (Weak-$L^2$ score budget).** More generally let $f$ be a bounded, real, mean-zero score on a finite probability space, $\omega=\mathbb E\tau$, $X=\mathbb E(f\tau)$ for arbitrary density outputs on a support of dimension $r$, and $\beta=\sup_{t>0}t^2\Pr(|f|>t)$. Then the SLD information of $\omega+uX$ at zero is at most $8\beta r$.

*Proof.* Layer cake gives $\mathbb E[|f|\mathbf1_{|f|>t}]=t\Pr(|f|>t)+\int_t^\infty\Pr(|f|>s)\,ds\le2\beta/t$. The preceding effect proof becomes $|x|\le tp+2\beta b/t$, hence $x^2\le8\beta pb$. Sum and use the same SLD characterization. Boundedness ensures positivity for $u$ near zero; extension to the full interval $[-1,1]$ additionally requires $|f|\le1$. $\square$

## 283. Matching the dimension order before tensorization

**Proposition 283.1 (Exposed scales attain the budget order).** The uncompressed root-fidelity gap obeys

$$
\frac{m}{8S_m}\le1-F(\rho_m,\sigma_m)\le\frac{m}{2S_m},\qquad
1-F(\rho_m,\sigma_m)\ge\frac{3\Delta_m}{16}.
\tag{283.1}
$$

For any $1\le L<m$, exposing both signs of any $L$ scales as separate orthogonal cells and grouping all remaining complete sign pairs into one hidden cell gives an environment encoder of output dimension $2L+1$ with

$$
J(C_u)|_{u=0}=\frac{L}{S_m},\qquad
\frac{L}{8S_m}\le1-F(C_1,C_0)\le\frac{L}{2S_m}.
\tag{283.2}
$$

For $3\le k<2m$, take $L=\lfloor(k-1)/2\rfloor\ge k/4$; for $k\ge2m$, keeping every label preserves the original experiment exactly. Thus the $k/S_m$ information and fidelity orders match up to saturation.

*Proof.* Put $g(a)=(\sqrt{1+a}+\sqrt{1-a})/2$. Direct calculation gives $F(\rho_m,\sigma_m)=\sum_i(4^i/S_m)g(a_i)$. Since $g(a)^2=(1+\sqrt{1-a^2})/2\le1-a^2/4$, we have $1-g(a)\ge a^2/8$. The square-root estimate in (282.5) gives $1-g(a)\le a^2/2$. Summing gives (283.1), including the comparison with (281.3). In the grouped experiment the hidden cell's signed signal is exactly zero. Every exposed scale contributes exactly $1/S_m$ to Fisher information and between $1/(8S_m)$ and $1/(2S_m)$ to the gap. This proves (283.2) and the dimension comparison. $\square$

## 284. Distinct independent forward encoders and a common collective reverse

**Proposition 284.1 (Finite-copy distance and reverse bounds).** For any number $N$ of independent copies and any fixed product of environment encoders with output dimensions at most $k$, define $P_\theta,Q_\theta$ as in (281.4), with $N$ in place of $N_m$. Then

$$
\begin{aligned}
d(P_1,P_0)&\ge1-\exp(-3N\Delta_m/16),\\
d(Q_1,Q_0)&\le4\sqrt{N\Delta_m k/m},\\
\frac{[d(P_1,P_0)-d(Q_1,Q_0)]_+}{2}
&\le\inf_{\mathcal K}\max_{\theta=0,1}d(\mathcal KQ_\theta,P_\theta)
\le\frac{d(P_1,P_0)}2.
\end{aligned}
\tag{284.1}
$$

The infimum ranges over every common collective CPTP reverse, without a reference-preservation, product, classical-output or ordinary-Petz restriction.

*Proof.* Root fidelity tensorizes. The lower Fuchs–van de Graaf inequality $d\ge1-F$ and (283.1) prove the first bound. For the possibly distinct single-copy fidelities $F_j$, its upper inequality gives

$$
d(Q_1,Q_0)^2\le1-\prod_{j=1}^N F_j^2
 \le\sum_{j=1}^N(1-F_j^2)
 \le2\sum_{j=1}^N(1-F_j)
 \le16N\Delta_m k/m.
$$

This uses the actual fidelities in $[0,1]$ and remains valid when the numerical upper bound exceeds one. For any single reverse $\mathcal K$, the triangle inequality and contractivity yield

$$
d(P_1,P_0)\le d(P_1,\mathcal KQ_1)+d(Q_1,Q_0)+d(\mathcal KQ_0,P_0).
$$

Taking the maximum error and then its infimum proves the lower bound. The constant channel preparing the midpoint state $(P_0+P_1)/2$ has error exactly $d(P_1,P_0)/2$ under each hypothesis and proves the upper bound. $\square$

## 285. Exact triangular-array testing limit

**Theorem 285.1 (Full and compressed binary risks).** For fixed $\lambda>0$, $m\to\infty$ and $N_m=\lfloor\lambda/\Delta_m\rfloor$, the full log likelihood converges under $\sigma_m^{\otimes N_m}$ and $\rho_m^{\otimes N_m}$ to $\mathcal N(-\lambda,2\lambda)$ and $\mathcal N(\lambda,2\lambda)$, respectively. Consequently

$$
d(P_{m,1},P_{m,0})\to2\Phi(\sqrt{\lambda/2})-1,
\qquad R_{\rm full}^*\to\Phi(-\sqrt{\lambda/2}).
\tag{285.1}
$$

If $k_m=o(m)$, the optimal equal-prior risk of the compressed quantum binary experiment tends uniformly to $1/2$.

*Proof.* Under the reference, the sufficient classical observation is $(i,s)$ with $s=e z\in\{-1,1\}$ and probabilities $4^i/(2S_m)$. Under the source its probabilities are $4^i(1+s a_i)/(2S_m)$. The one-copy log likelihood is $\ell=\log(1+s a_i)$. Write its means as $\mu_\theta$ and variances as $v_\theta$. Uniform Taylor estimates on $0\le a\le1/2$ give

$$
\begin{aligned}
0&\le h(a)-a^2/2\le a^4/9,\\
|\tfrac12\log(1-a^2)+a^2/2|&\le a^4/3,\\
|\log(1+s a)-s a|&\le a^2,\qquad |\log(1+s a)|\le2a.
\end{aligned}
$$

Since $\sum_i4^ia_i^2=m$, $\sum_i4^ia_i^3=1-2^{-m}<1$ and $\sum_i4^ia_i^4<1/3$, these imply

$$
\mu_0=-\frac{m}{2S_m}+O(S_m^{-1}),\qquad
\mu_1=\Delta_m=\frac{m}{2S_m}+O(S_m^{-1}),\qquad
v_\theta=\frac{m}{S_m}+O(S_m^{-1}).
\tag{285.2}
$$

For the variance, the pointwise second-moment error is at most $3a_i^3$; subtracting $\mu_\theta^2$ adds $O(S_m^{-1})$, since $m^2/S_m$ is bounded. Also Jensen and $|x-y|^3\le4(|x|^3+|y|^3)$ give

$$
\mathbb E_\theta|\ell-\mu_\theta|^3
 \le8\mathbb E_\theta|\ell|^3<64/S_m.
$$

Now $\Delta_m\to0$, $N_m\Delta_m\to\lambda$ and $N_m/S_m=O(1/m)$. Thus $N_m\mu_\theta\to(2\theta-1)\lambda$, $N_mv_\theta\to2\lambda$, and the Lyapunov ratio

$$
\frac{N_m\mathbb E_\theta|\ell-\mu_\theta|^3}{(N_mv_\theta)^{3/2}}\longrightarrow0.
$$

The classical Lyapunov theorem proves the two asserted normal limits. For the full experiment the exact Neyman–Pearson identity is $d(P_{m,1},P_{m,0})=\Pr_1(\log\mathrm{LR}>0)-\Pr_0(\log\mathrm{LR}>0)$. Ties contribute zero; zero is a continuity point of both limiting normals. This gives (285.1). The equal-prior quantum binary risk is $(1-d)/2$. Proposition 284.1 forces compressed $d\to0$ uniformly when $k_m/m\to0$, proving its risk limit. $\square$

## 286. Matched reverse deficiency and the linear dimension requirement

**Corollary 286.1 (Exact binary deficiency and $\Theta(m)$ local dimension).** For the product-forward physical experiments in Theorem 281.1, if $k_m=o(m)$, the exact binary reverse deficiency is

$$
\delta_m\longrightarrow\Phi(\sqrt{\lambda/2})-\tfrac12.
\tag{286.1}
$$

For any fixed $0\le\varepsilon<\Phi(\sqrt{\lambda/2})-1/2$, the condition $\limsup_m\delta_m\le\varepsilon$ implies (281.6). Dimension $2m$ suffices for error zero, so the dimension order is $\Theta(m)$. A single common reverse serving the three physical hypotheses $u=-1,0,1$ inherits the binary lower bound; (286.1) is asserted as an exact limit only for the binary pair $u=0,1$.

*Proof.* The lower and midpoint upper bounds in (284.1) squeeze $\delta_m$ to $q_\lambda/2$, uniformly over the allowed encoders. More generally,

$$
4\sqrt{N_m\Delta_m k_m/m}\ge d(P_{m,1},P_{m,0})-2\delta_m.
$$

The right side has positive lower limit at least $q_\lambda-2\varepsilon$ for the stated target. Squaring and using $N_m\Delta_m\to\lambda$ proves (281.6). Retaining $E_m$ identically has dimension $2m$ and admits the identity reverse. Restriction of any three-state reverse to the pair $u=0,1$ proves its lower bound. The midpoint channel only establishes the matching binary upper bound. $\square$

The single-copy residual ratio $r_m^2/\Delta_m<8/m\to0$ coexists with a positive exact reverse deficiency in the $N_m\Delta_m\to\lambda$ window. This rules out a general inference from a vanishing normalized single-copy absolute residual to faithful many-copy testing transfer at a fixed local output dimension. It does not construct a datum in the separate strict Petz-score class $\|\rho-Y\|_1^2/\Delta>6+\eta$ for fixed $\eta>0$, nor resolve that class's compression problem.

The proved forward model is a tensor product of fixed environment-only channels, with the retained qubits preserved. Collective forward compression across copies, adaptive forward memory, joint environment-retained encoders, and uncounted environment-dependent side information are outside the theorem. The reverse is fully collective and unrestricted apart from being one common CPTP map. A separate recoverability criterion is queued for a later increment and is not included here.

## 287. Exact inputs, independent acceptance and formalization boundary

The exact authored [proof](../next-petz-multiscale-collective-obstruction-20261204/proof.txt), SHA-256 `c3a87b509725a98ad6b70b7df782b1a341ad1e8b077170998926d825c30a906f`, supplies this construction and the analytic dimension and testing arguments. The independent `consensus-rnd:sshx` flight `891b62277a1efa62dac5c4fd`, attempt 1, returned terminal approval with no essential corrections or unresolved proof gaps. Its [analytic audit](../next-petz-multiscale-collective-obstruction-20261204/independent/audit.txt) supplies explicit support, SLD measurement, triangular-array and quantifier details and the additional matched exact binary reverse-deficiency limit. Its [terminal receipt](../next-petz-multiscale-collective-obstruction-20261204/independent/result.json) distinguishes the exact binary result from the three-state lower bound. The [input manifest](../next-petz-multiscale-collective-obstruction-20261204/input-manifest.json) pins the companion bytes.

The independent [replay program](../next-petz-multiscale-collective-obstruction-20261204/independent/audit_check.py) uses exact rational matrix and finite-tensor algebra, certified 256-bit rational square-root intervals and 240-digit Decimal logarithms. Its preserved [output](../next-petz-multiscale-collective-obstruction-20261204/independent/check-output.json) includes an ambient-three-dimensional, rank-two-support, noncommuting quantum-output example, exact finite tensor total variations and midpoint errors, and scalar moment checks through $m=128$. These finite checks support the analytic proof; they do not establish its universal quantifiers or its limit theorem by themselves.

Standard external inputs are the [Fuchs–Caves fidelity measurement formula](https://arxiv.org/abs/quant-ph/9604001), the [Fuchs–van de Graaf inequalities](https://arxiv.org/abs/quant-ph/9712042), and the classical Lyapunov central limit theorem for triangular arrays. These are literature-attested tools; no claim that the present physical dimension obstruction already appears in those sources is made. The construction, all-effects dimension budget, explicit scale matching and physical product-forward consequences are repository-derived here, without an external priority claim.

The existing main-repository inputs are read at `f33e28accaff8e5603bfbe140d982c63e9a2e7eb`: [finite affinity comparison](https://github.com/the-omega-institute/trureturing/blob/f33e28accaff8e5603bfbe140d982c63e9a2e7eb/D5/S3/TotalVariation/Bhattacharyya.lean) (blob `4f1ad914390eec6877b8274e6f4b428a61351da5`) and [SLD spectral energy](https://github.com/the-omega-institute/trureturing/blob/f33e28accaff8e5603bfbe140d982c63e9a2e7eb/D5/S3/Quantum/Information/SLDSpectralEnergy.lean) (blob `575f8c85cab68e9de0f709b9c9c20da938a5dbae`). The former proves the normalized finite classical affinity comparison; the latter supplies conditional SLD spectral-energy identities. Neither formally proves the new compression theorem, the quantum fidelity variational formula or the triangular-array limit. Lemma 282.1 explicitly proves the missing SLD measurement characterization in ordinary mathematics.

Authorship and workflow are separate: the supplied proof is the author's mathematical input; the independent Codex CLI reviewer produced the existing serial terminal audit and executable evidence; the publishing agent typeset the result using `theory-volume-template` and `codex-theory-ingest`, checked provenance, replay and canonical scoped ingestion, and did not commission another worker or claim a new independent consensus. The [formalization candidate in Requests #1363](https://github.com/the-omega-institute/trureturing-requests/issues/1363#issuecomment-7412332217) identifies the true-loss calculation, score-split effect inequality and output-dimension dependence as initial Lean targets. Lean/kernel verification of this increment remains pending. Publication, finite replay and digestion do not constitute kernel acceptance; no Lean was run for this delivery.

## 追加锚（本行以下为增补区）

## 288. Bounded output for the whole physical classical environment

This append uses the row and commutator supplier [#403](https://github.com/the-omega-institute/trureturing-source-theories/pull/403), §§272–275 of this volume, before its minimization over Hermitian fits. Here the entire physical classical environment is grouped: there is no fixed uncompressed classical core whose dimension enters the output bound. Earlier statements retain their original hypotheses and bytes.

Fix $0<c\le1\le C<\infty$. On the actual retained space $R=\mathbb C^2$, let $Q>0$ and let the two physical states preserve the same finite environment basis:

$$
\rho=\bigoplus_{j=1}^m w_jS_j,\quad \sigma=\bigoplus_{j=1}^m w_jT_j,\quad
w_j>0,\quad\sum_jw_j=1,\quad S_j\ge0,\quad
\sum_jw_jS_j=P,\quad\sum_jw_jT_j=Q,\quad cQ\preceq T_j\preceq CQ.
\tag{288.1}
$$

Both $P,Q$ have trace one. Individual $S_j,T_j$ need not have trace one, and their qubit matrices may be noncommuting. The $w_j$ are outer representation weights; the actual reference label masses are $w_j\operatorname{Tr}T_j$. Put

$$
L=Q^{-1/2}PQ^{-1/2},\quad \Phi(T)=\sqrt T L\sqrt T,\quad
Y=\bigoplus_jw_j\Phi(T_j),\quad
\Delta=\sum_jw_jD(S_j\Vert T_j)-D(P\Vert Q).
\tag{288.2}
$$

Here $D(S\Vert T)=\operatorname{Tr}S(\log S-\log T)$ uses supported entropy without separately normalizing the blocks. Thus $\Delta=D(\rho\Vert\sigma)-D(P\Vert Q)$ is the actual physical loss and $Y$ is the ordinary Petz return for the retained trace.

**Theorem 288.1 (Whole-classical-environment bounded output).** For every $a_*,D_*>0$ there is a finite $N=N(c,C,a_*,D_*)$ such that every datum (288.1) with $0\le\Delta\le D_*$ admits one deterministic grouping $g$ of the original labels into at most $N$ cells. Write $\rho_g=\mathcal M_g\rho$, $\sigma_g=\mathcal M_g\sigma$, $Y_g$ for the ordinary return recomputed from $\sigma_g,P,Q$, and $\Delta_g=D(\rho_g\Vert\sigma_g)-D(P\Vert Q)$. Its actual completed ordinary reference decoder satisfies

$$
\|\rho-\mathcal D_{\sigma,g}(\rho_g)\|_1\le a_*\sqrt\Delta,\qquad
0\le\Delta_g\le\Delta,\qquad
\mathcal D_{\sigma,g}(\sigma_g)=\sigma,\qquad
\mathcal D_{\sigma,g}(Y_g)=Y.
\tag{288.3}
$$

The full output environment dimension is at most $N$ (joint retained-plus-environment dimension at most $2N$), independently of $m$, all label weights and all positive spectral minima. Both retained marginals stay exactly $P,Q$. This includes zero source blocks, singular joint sources, rank-one retained $P$ and zero loss. The common two-sided chart and the absence of coherence between physical environment labels are hypotheses.

## 289. An actual-fit estimate from the published Sylvester supplier

Initially make every source block faithful; §294 removes this restriction. Solve $QK_u+uK_uP=P$ and, for one constant Hermitian fit $H$, set

$$
R_u=(I-uK_u)H-TK_u,\qquad
E(H;T)^2=\int_0^\infty\|(Q+uI)^{-1/2}R_u\|_2^2\,du.
\tag{289.1}
$$

**Lemma 289.1 (Pointwise control before minimizing).** There is $A=A(c,C)<\infty$ such that $\|H-\Phi(T)\|_1\le A E(H;T)$ for every Hermitian $H$ and every $cQ\preceq T\preceq CQ$. In particular the fit may be the actual unnormalized source $H=S_j$.

*Proof.* An infinite right side is harmless. For $Q\succeq I/4$, the degree-at-most-four residual numerator argument of §275 bounds $\|R_0\|_2+\|R'_0\|_2$ by $kE$, uniformly in $P,H$. The exact identities give $R_0=H-TQ^{-1}P$ and control both $[L,G]$ and $[Q^{-1}LQL,G]$, where $G=Q^{-1/2}TQ^{-1/2}$. In an eigenbasis of $L$, with gap $\delta=|\lambda_1-\lambda_0|$ and $G=\alpha I+zZ+sX+tY$, they control $\delta(|v_\perp|+|Q_{01}||z|)$. This uses $\max\lambda_i\ge1$ from $\operatorname{Tr}QL=1$, and divides by no likelihood gap. The smooth comparison

$$
TQ^{-1}P-\Phi(T)=(\lambda_1-\lambda_0)
\big[TQ^{-1/2}\Pi_1Q^{1/2}-\sqrt T\Pi_1\sqrt T\big]
\tag{289.2}
$$

vanishes at $T=\alpha Q$. Its longitudinal restriction also vanishes when $Q$ is diagonal in that basis. Bounded mixed derivatives along the segment from $Q$ to its diagonal part, all at least $I/4$, therefore bound the bracket by $k(|v_\perp|+|Q_{01}||z|)$. The endpoint and commutator bounds prove the claim in this sector.

For $Q=\operatorname{diag}(a,b)$, $b<1/4$, use one fixed diagonal unitary to make $P_{01}=c_s\ge0$, write $P_{00}=p$, $q=1-p$, $x=\sqrt{ab}$ and $T=\left(\begin{smallmatrix}aA_0&j\\\bar j&bB_0\end{smallmatrix}\right)$. Set $d=B_0-A_0$, $k=\det P$, $d_0=a+u+(k/a)u^2$, $d_1=b+u+(k/b)u^2$ and $B_{\rm top}=a+uq-(q+(k/b)u)d_0/d_1$. Subtract the exact scalar zero pair $(A_0Q,A_0P)$ and put $H'=H-A_0P-\left(\begin{smallmatrix}0&j\\\bar j&qd\end{smallmatrix}\right)$. Keeping the original residual gives exactly

$$
\begin{aligned}
d_0R_{00}&=(a+uq)H'_{00}-c_suH'_{10}-c_su\bar j-jc_s d_0/d_1,\\
d_0R_{01}&=(a+uq)H'_{01}-c_suH'_{11}+jB_{\rm top}-c_suqd,\\
d_1R_{11}&=(b+up)H'_{11}-c_suH'_{01}+c_s^2ud-c_suj-\bar jc_s d_1/d_0.
\end{aligned}
\tag{289.3}
$$

Use $f(v)=28-18v$ on $[1,2]$, with $\int f=1$, $\int vf=0$ and $\int f^2=28$. The first two row moments at $u=v$ and the last at $u=bv$, divided by $b$, cost $kE$; $d_0$ and $d_1/b$ on their respective intervals are uniformly bounded. The affine slopes disappear. The inherited estimates in §§272–274 hold for this same fit before minimization: when $q\le2b$, they control $(c_s/x)|j|$ and $|(a-p)/b||j|$, with $c_s/x$ bounded by positivity; when $q\ge2b$, they control $\sqrt q|v_\perp|$, hence $|j|$, and also $c_s|v|$. Accordingly the remaining $c_s|j|$ and $jB_{\rm top}$ terms cost $kE$ in both sectors. The three moments and Hermiticity yield $\|H'\|_1\le kE$.

The anchor $A_0P+\left(\begin{smallmatrix}0&j\\\bar j&qd\end{smallmatrix}\right)$ differs from $\Phi(T)$ by at most $k[c_s|v|+|a-p||v_\perp|]$, where $v$ is the raw traceless coordinate of $G$. For completeness, decompose $L=(p/a)I+(q/b-p/a)\Pi_1+(c_s/x)X$. The explicit second-column formula in §273 factors its diagonal nonlinear remainder as $b(sG_s+tG_t)$ with uniformly Lipschitz coefficients; $|q/b-p/a|b=|a-p|/a$. Its linear off-diagonal discrepancy is $(p/a-1)j$ and has the same scale. For the $X$ part, set $M=Q^{1/2}(I+\xi\cdot\sigma)Q^{1/2}$, $|\xi|\le\rho_0=1-c/C<1$. The exact root is $(M+x\sqrt{1-|\xi|^2}I)/\sqrt{\operatorname{Tr}M+2x\sqrt{1-|\xi|^2}}$. Its numerator entries and first two derivatives have scales $O(1),O(x),O(x)$. Every entry of the numerator times $X$ times the numerator has an $O(x)$ factor. Thus $\|\sqrt M X\sqrt M\|_{C^2}\le kx$ uniformly as $b\downarrow0$. Multiplying by $c_s/x$ and comparing first with $\alpha Q$ then with $A_0Q$ gives $kc_s|v|$. The published coercive scales bound the anchor discrepancy by $kE$. This proves the lemma in all sectors. The companion proof details retain the exact root and moment calculations.

## 290. The physical loss supplies the direct quadratic budget

**Lemma 290.1 (Same-weight entropy budget).** Put $F_j=S_j-\Phi(T_j)$, $s_j=\operatorname{Tr}S_j$, $M_j=\max(1,s_j)$, $A_1=CA^2$ and $B_0=\sqrt{2A_1}$. Then

$$
\sum_jw_j\frac{E(S_j;T_j)^2}{M_j}\le C\Delta,\qquad
\sum_jw_j\frac{\|F_j\|_1^2}{M_j}\le A_1\Delta,\qquad
\sum_jw_j\|F_j\|_1\le B_0\sqrt\Delta.
\tag{290.1}
$$

*Proof.* On Hilbert–Schmidt matrices let $A_j(u)=L_{T_j}+uR_{S_j}$ and $A(u)=L_Q+uR_P=\sum_jw_jA_j(u)$, where $R_S$ means right multiplication. The commuting positive left and right multiplications give the unnormalized resolvent identity

$$
D(S\Vert T)=\int_0^\infty
\left[\langle S,(L_T+uR_S)^{-1}S\rangle-\frac{\operatorname{Tr}S}{1+u}\right]du.
\tag{290.2}
$$

Indeed apply the scalar representation of $-\log$ to $L_TR_S^{-1}$ against $S^{1/2}$. For $AK_u=P$ put $U_j=S_j-A_jK_u=(I-uK_u)S_j-T_jK_u$. Expansion of squares gives

$$
\sum_jw_j\langle U_j,A_j^{-1}U_j\rangle
=\sum_jw_j\langle S_j,A_j^{-1}S_j\rangle-\langle P,A^{-1}P\rangle.
\tag{290.3}
$$

The cross terms sum to $-2\operatorname{Re}\langle K_u,P\rangle$ and the square term to $\langle K_u,AK_u\rangle$. Trace subtractions in (290.2) cancel because $\sum_jw_js_j=1$. Integration of (290.3) is therefore exactly $\Delta$. Since $S_j\preceq s_jI$ and $T_j\preceq CQ$,

$$
A_j(u)\preceq M_j(CL_Q+uI)\preceq CM_j(L_Q+uI).
\tag{290.4}
$$

Inverse order applied to the actual $U_j$, followed by Lemma 289.1, proves the first two bounds. Weighted Cauchy–Schwarz and $\sum_jw_jM_j\le2$ give the third and also $\sum_jw_jE(S_j;T_j)\le\sqrt{2C\Delta}$. These are direct budgets for the physical weights in (288.1); no heterogeneous total-variation estimate is used.

## 291. Actual perspective means and uniformly small reference drift

**Lemma 291.1 (Physical Jensen drift).** If each grouped cell has diameter at most $r$ in relative reference operator norm, then, with $\lambda_j=w_j/w_b$, $w_b=\sum_{j\in b}w_j$, $T_b=\sum_{j\in b}\lambda_jT_j$ and $W_b=\sum_{j\in b}\lambda_j\Phi(T_j)-\Phi(T_b)$,

$$
\sum_bw_b\|W_b\|_1\le Jr\sqrt\Delta,\qquad J=J(c,C)<\infty.
\tag{291.1}
$$

*Proof.* Write $G_j=Q^{-1/2}T_jQ^{-1/2}=\alpha_jI+v_j\cdot\sigma$ and $\xi_j=v_j/\alpha_j$. Then $c\le\alpha_j\le C$, $|\xi_j|\le\rho_0=1-c/C$. The actual mean has $\bar\alpha=\sum\lambda_j\alpha_j$, $\mu_j=\lambda_j\alpha_j/\bar\alpha$ and $\bar\xi=\sum\mu_j\xi_j$. Homogeneity gives the exact perspective identity

$$
\Phi(T_b)-\sum_j\lambda_j\Phi(T_j)
=\bar\alpha\left[\Phi(M(\bar\xi))-\sum_j\mu_j\Phi(M(\xi_j))\right].
\tag{291.2}
$$

The cell diameter gives $|\xi_j-\bar\xi|\le2r/c$ and $\sum\mu_j|\xi_j-\bar\xi|\le2\sum\mu_j|\xi_j|$. In the skew sector, the root calculation in §289 bounds the $X$ Hessian by $kc_s$. Taylor expansion at $\bar\xi$ cancels the linear term and costs $k c_s(r/c)\sum\mu_j|\xi_j|$. Each diagonal nonlinear term is $|a-p|\xi_\ell G_\ell(\xi)$ with uniformly Lipschitz $G_\ell$ and transverse $\ell$. Subtracting $G_\ell(\bar\xi)$ in the actual weighted difference costs $k|a-p|(r/c)\sum\mu_j|\xi_{j,\perp}|$.

For $Q\succeq I/4$, use the $L$ eigenbasis and the smooth function $\Psi_Q(\xi)=\sqrt{M(\xi)}\Pi_1\sqrt{M(\xi)}-M(\xi)_{11}\Pi_1$. Its decomposition is $\Psi_Q(\xi)-\Psi_Q(0)=sG_s(\xi)+tG_t(\xi)+zG_z(z)$. Compact positive matrix calculus bounds the first two coefficient Lipschitz constants uniformly. Interpolation to diagonal $Q$ gives the last constant $k|Q_{01}|$, because both longitudinal derivatives vanish identically at diagonal $Q$. Thus the cost is the inherited scale $k\delta(r/c)\sum\mu_j(|\xi_{j,\perp}|+|Q_{01}||\xi_{j,z}|)$. A zero gap gives an affine map directly.

Finally $\bar\alpha\mu_j\xi_j=\lambda_jv_j$ converts every term back to the actual raw coordinates. The per-fit coercivity in §§272–275 applies with $H=S_j$, so multiplying by $w_b$, summing and using $\sum_jw_jE(S_j;T_j)\le\sqrt{2C\Delta}$ proves (291.1). No original label count enters this step.

## 292. A signed partition of bounded size, including large traces

**Lemma 292.1 (Residual partition under every refinement).** Given $z,D_*>0$, there is $N_{\rm res}=N_{\rm res}(c,C,z,D_*)$ such that, for $0<\Delta\le D_*$, the $F_j$ admit a partition into at most $N_{\rm res}$ cells. Every refinement of it satisfies

$$
\sum_bw_b\sum_{j\in b}\lambda_j\|F_j-\bar F_b\|_1\le2z\sqrt\Delta,\qquad
\bar F_b=\sum_{j\in b}\lambda_jF_j.
\tag{292.1}
$$

*Proof.* Let $f_j=\|F_j\|_1$. Since $\operatorname{Tr}\Phi(T_j)=\operatorname{Tr}LT_j\le C$, on $s_j>\Lambda\ge\max(3,2C)$ one has $s_j/2\le f_j\le3s_j/2$. The quadratic budget gives $\sum_{s_j>\Lambda}w_jf_j\le6A_1\Delta$. An independent Gibbs bound handles moderate losses: test the normalized physical variational principle with block observable $\log P-\log Q+t_jI$. Operator monotonicity of logarithm gives $\log T_j\preceq\log C I+\log Q$, and monotonicity of the trace exponential under Hermitian order yields

$$
\operatorname{Tr}\exp(\log T_j+\log P-\log Q+t_jI)\le Ce^{t_j}.
\tag{292.2}
$$

This uses no commutation of logarithms. The retained expectation is $D(P\Vert Q)$, so taking the scalar variational supremum gives $D((w_js_j)_j\Vert(w_j)_j)\le\Delta+\log C$. For $h(s)=s\log s-s+1$ and $s\ge\Lambda$, $h(s)\ge(\log\Lambda-1)(s-1)$ and $f_j\le3(s_j-1)$. Hence the same tail is at most $3(\Delta+\log C)/(\log\Lambda-1)$.

Choose

$$
\begin{aligned}
\delta_0&=\min\{D_*,(z/(24A_1))^2\},\\
\Lambda&=\max\{3,2C,\exp(1+12(D_*+\log C)/(z\sqrt{\delta_0}))\},\\
M&=\max\{1,4A_1\Lambda/z\}.
\end{aligned}
\tag{292.3}
$$

Use the quadratic tail for $\Delta\le\delta_0$ and Gibbs for $\Delta\ge\delta_0$; the large-trace tail costs at most $z\sqrt\Delta/4$. On $s_j\le\Lambda$, the second moment is at most $A_1\Lambda\Delta$, so the portion $f_j>M\sqrt\Delta$ costs another $z\sqrt\Delta/4$. Give their union the zero representative. Cover the remaining $F_j/\sqrt\Delta$ in the real four-dimensional Hermitian trace-norm ball of radius $M$ by radius-$z/2$ balls. A packing gives at most $(1+4M/z)^4$ representatives. Thus

$$
N_{\rm res}\le1+(1+4M/z)^4
\tag{292.4}
$$

and total error to representatives is at most $z\sqrt\Delta$. For any refined cell, replacing its inherited representative by its actual weighted mean costs at most twice its representative error, by the triangle inequality. This proves (292.1) for signed, nontraceless $F_j$, including zero source blocks.

## 293. The actual completed decoder and the full output count

**Lemma 293.1 (Physical three-term certificate).** Intersect the residual partition with a relative-reference partition of diameter $r\le c/2$. The actual completed ordinary decoder then has error

$$
q_{\rm dec}\le[2z+Jr+B_0(2+2r/c)(2r/c)]\sqrt\Delta.
\tag{293.1}
$$

*Proof.* The grouped physical reference block is $w_bT_b$. Consequently its ordinary branch into label $j$ is exactly $\sqrt{\lambda_j}K_j$ with $K_j=\sqrt{T_j}T_b^{-1/2}$. Direct cancellation gives

$$
\sum_{j\in b}\lambda_jK_j^*K_j=I,\qquad
K_jT_bK_j^*=T_j,\qquad K_j\Phi(T_b)K_j^*=\Phi(T_j).
\tag{293.2}
$$

A fixed-state reset on an ambient support complement completes this to a CPTP map and acts as zero on the actual states. The last two identities give exact reference and benchmark transport, with the original physical weights. For $S_b=\sum\lambda_jS_j=\Phi(T_b)+\bar F_b+W_b$, the exact source decomposition is

$$
S_j-K_jS_bK_j^*=(F_j-\bar F_b)+(\bar F_b-K_j\bar F_bK_j^*)-K_jW_bK_j^*.
\tag{293.3}
$$

The first term costs (292.1). The full trace-preserving branching contracts the trace norm of Hermitian $W_b$, so the last costs (291.1); individual $K_j$ need not be contractions.

For the middle term put $A=T_j$, $B=T_b$, $d=r/c\le1/2$. Relative order gives $-dB\preceq A-B\preceq dB$. For $D=\sqrt A-\sqrt B$, the exact Sylvester equation is $\sqrt A D+D\sqrt B=A-B$. In mixed eigenbases of $A,B$, entries of $DB^{-1/2}$ equal those of $Z=A^{-1/2}(A-B)B^{-1/2}$ times $\sqrt{a_i}/(\sqrt{a_i}+\sqrt{b_k})$. These multipliers are at most one in absolute value. Factoring $Z=A^{-1/2}B^{1/2}[B^{-1/2}(A-B)B^{-1/2}]$ therefore gives

$$
\|K_j-I\|\le\|DB^{-1/2}\|_2\le\|Z\|_2
\le\frac{\sqrt2d}{\sqrt{1-d}}\le2d.
\tag{293.4}
$$

Thus $\|F-K_jFK_j^*\|_1\le(2+2d)(2d)\|F\|_1$. Since $\sum_bw_b\|\bar F_b\|_1\le B_0\sqrt\Delta$, (293.1) follows without any spectral floor or commutation assumption.

Take $z=a_*/4$ and $r=\min\{c/2,a_*/[2(J+6B_0/c)]\}$. The last two coefficients in (293.1) total at most $a_*/2$. The relative $G_j$ lie in a four-dimensional operator-norm ball of radius $C$, covered by at most $(1+4C/r)^4$ diameter-$r$ cells. Intersecting the partitions preserves reference diameter and the refinement estimate. Consequently a sufficient whole-environment bound is

$$
N\le\left\lceil(1+4C/r)^4\right\rceil
\left[1+\left\lceil(1+4M/z)^4\right\rceil\right],
\tag{293.5}
$$

with (292.3); use cap $D_*+1$ there for the uniform singular-source limit. This proves the claimed dependence only on $c,C,a_*,D_*$.

## 294. Supported singular sources and conditional strict transfer

**Proposition 294.1 (Supported completion and strict-score transfer).** Theorem 288.1 holds for arbitrary supported source ranks. If an actual datum on the fixed chart has $0<\Delta$ and $\|\rho-Y\|_1^2/\Delta>6+\eta$, $\eta>0$, there is a bounded grouping with positive $\Delta_g$ and actual score $\|\rho_g-Y_g\|_1^2/\Delta_g>6+\eta/2$.

*Proof.* Set $\rho_\epsilon=(1-\epsilon)\rho+\epsilon\sigma$. Its physical source blocks and marginal are faithful, with the same $w_j,T_j,Q,c,C$. Finite supported entropy continuity gives $\Delta_\epsilon\to\Delta$; use the cap $D_*+1$. For the fixed finite original label set there are only finitely many deterministic partitions after relabeling. Along a sequence $\epsilon\downarrow0$ one grouping recurs. Its decoder depends only on the fixed reference and grouping and fixes $\sigma$, so

$$
\|\rho_\epsilon-\mathcal D_{\sigma,g}\mathcal M_g\rho_\epsilon\|_1
=(1-\epsilon)\|\rho-\mathcal D_{\sigma,g}\mathcal M_g\rho\|_1.
\tag{294.1}
$$

Passing to the limit gives the error bound. The benchmark is linear in $P$, and (293.2) already gives its exact reverse identity. Grouping preserves $P,Q$, while data processing from the full state to the grouped state and then to $R$ gives $0\le\Delta_g\le\Delta$. At zero loss, supported Petz equality gives $\rho=Y$ and $\rho_g=Y_g$, so even the one-cell grouping decodes exactly. This also covers rank-one retained $P$ and zero physical source blocks.

Both $\rho,Y$ are normalized because $\sum_jw_j\operatorname{Tr}\Phi(T_j)=\operatorname{Tr}LQ=1$. Thus a strict score above $6+\eta$ implies $\Delta<4/(6+\eta)<2/3$. Choose $a_*<\sqrt{6+\eta}-\sqrt{6+\eta/2}$ and use cap $2/3$. Exact benchmark transport, contraction and (288.3) give

$$
\|\rho_g-Y_g\|_1\ge\|\rho-Y\|_1-q_{\rm dec}
>\sqrt{6+\eta/2}\sqrt\Delta>0.
\tag{294.2}
$$

If $\Delta_g=0$, supported Petz equality would force $\rho_g=Y_g$, a contradiction. Dividing by the positive $\Delta_g\le\Delta$ proves the strict transfer. This implication assumes a genuine excess datum and does not assert its existence.

## 295. Sources, review and the exact boundary of this append

This is repo-derived analytic mathematics supplied by the requesting research line. The original [compression proof](../next-petz-whole-classical-environment-20261204/classical-environment-compression.txt) and [proof details](../next-petz-whole-classical-environment-20261204/classical-environment-proof-details.txt) are preserved verbatim as source companions. The exact inherited row, endpoint and commutator proofs are §§272–275 from [#403](https://github.com/the-omega-institute/trureturing-source-theories/pull/403), together with its [skew proof](../next-petz-all-retained-pairs-product-chart-20261204/proof.txt), [large-population proof](../next-petz-all-retained-pairs-product-chart-20261204/unrestricted-source.txt), [all-retained-pair proof](../next-petz-all-retained-pairs-product-chart-20261204/all-retained-pairs.txt) and [perspective transfer note](../next-petz-all-retained-pairs-product-chart-20261204/transfer-details.txt). Their row estimates are reused before minimization; the heterogeneous-TV assembly in the old transfer note is replaced here by the direct actual-fit budget (290.1), not assumed as a dependency.

The independent terminal SSHX [approval](../next-petz-whole-classical-environment-20261204/independent/result.json) and [audit](../next-petz-whole-classical-environment-20261204/independent/audit.txt), attempt `9c6081cab100e1ad5c0927cf/attempt-1`, check the precise supplier reuse, direct entropy identity, unnormalized physical weights, perspective drift, signed tails, actual noncommuting decoder and strict-score calibration. Its preserved [executable checks](../next-petz-whole-classical-environment-20261204/independent/audit_checks.py) and [results](../next-petz-whole-classical-environment-20261204/independent/checks.json) verify three symbolic residual rows and a rational example with noncommuting reference blocks, singular sources and non-Hermitian decoder factors. Numerical quadratures corroborate the identity and do not prove its uniform bounds. The supplementary [Pro repair review](../next-petz-whole-classical-environment-20261204/oracle-classical-environment-repair-audit.txt) accepted the four repairs conditionally on inherited lemmas; the independent audit explicitly checks those remaining contracts using the direct budget. Authored inputs, attribution and review qualifications remain intact; their exact hashes are in the companion input manifest.

The publication agent typeset this append and used the canonical writing and ingestion skills; it did not run a new mathematical delegation or claim Lean validation, frozen coverage or official formal acceptance. The theorem has one fixed common two-sided reference chart and classical physical labels; it supplies no quantitative conclusion outside that chart or for coherence between those labels. The chart-free equal-$P$ draft and the dyadic downstream result are outside this increment. Existence of strict excess and the unrestricted ordinary Petz constant remain open.

## 追加锚（本行以下为增补区）

## 296. Chart-free compression at equal original retained states

This append removes the common reference chart for a specific class: the original retained qubit marginals are equal, and the actual source and reference preserve one physical classical environment basis. It reuses the signed partition and actual decoder of [§§292–293, #405](https://github.com/the-omega-institute/trureturing-source-theories/blob/8ca5b9c4597f572e9af25f129f6478008100bfdf/docs/develop/theory/ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_IV.md#292-a-signed-partition-of-bounded-size-including-large-traces), with the new entropy budgets and near-pure sector proved below. Numbering and all preceding bytes remain unchanged. All logarithms are natural and trace norms are unhalved.

**Theorem 296.1 (Equal-retained classical environments without a chart).** Let $R=\mathbb C^2$ and let a finite physical classical environment have arbitrary original labels $j$. Suppose $\rho,\sigma$ are density matrices preserving those labels, their original retained marginals satisfy $P=\operatorname{Tr}_K\rho=\operatorname{Tr}_K\sigma=Q$, and

$$
0\le\Delta=D(\rho\Vert\sigma)-D(P\Vert Q)=D(\rho\Vert\sigma)\le D_*<\infty.
\tag{296.1}
$$

For every $a_*>0$ there is a deterministic grouping $g$ of the original labels, with at most $N(a_*,D_*)<\infty$ output labels, whose ordinary completed reference Petz decoder $\mathcal D_{\sigma,g}$ obeys

$$
\begin{aligned}
\|\rho-\mathcal D_{\sigma,g}(\rho_g)\|_1&\le a_*\sqrt\Delta,\\
\mathcal D_{\sigma,g}(\sigma_g)&=\sigma,\qquad
\mathcal D_{\sigma,g}(Y_g)=Y=\sigma,\\
\operatorname{Tr}_{K_g}\rho_g&=P=Q=\operatorname{Tr}_{K_g}\sigma_g,\qquad
0\le\Delta_g\le\Delta.
\end{aligned}
\tag{296.2}
$$

Here $Y,Y_g$ are the actual ordinary retained-trace Petz benchmarks; $\Delta_g=D(\rho_g\Vert\sigma_g)-D(P\Vert Q)$. The count has no dependence on the original finite label count, positive label weights, either retained spectrum, conditional spectral floors or eigenbases. Reference conditionals may have arbitrary rank-one or rank-two supports, including different supported lines; source blocks may have ranks zero, one or two subject only to finite relative entropy. Neither simultaneous diagonalization of the retained blocks nor a product reference chart is assumed. The common retained state itself may have rank one.

Delete reference-zero labels, whose source blocks are also zero by finite entropy. Write

$$
\sigma=\bigoplus_jw_jT_j,\qquad
\rho=\bigoplus_jw_js_jU_j,\qquad
w_j>0,\quad p_j=w_js_j,\quad\sum_jw_j=\sum_jp_j=1,
\tag{296.3}
$$

where $T_j,U_j$ are qubit densities, $s_j\ge0$, and $\operatorname{supp}U_j\subseteq\operatorname{supp}T_j$ at positive source mass. Set $U_j=T_j$ when $s_j=0$. Equal retained states do not require $p=w$ or equality of the individual conditionals. Supported inverses in the actual benchmark give $Y=\sigma$ and $\Phi(T_j)=T_j$.

## 297. The sharp conditional qubit modulus at a pure boundary

**Lemma 297.1 (Uniform near-pure modulus, sharp constant four).** For $T_q=\operatorname{diag}(1-q,q)$, $0<q<1/2$, uniformly over all qubit densities $U$, including noncommuting $U$,

$$
\|U-T_q\|_1^2\le\frac{4+o(1)}{\log(1/q)}D(U\Vert T_q),\qquad
\lim_{q\downarrow0}\log(1/q)\sup_{U\ne T_q}
\frac{\|U-T_q\|_1^2}{D(U\Vert T_q)}=4.
\tag{297.1}
$$

The explicit upper bound $5D(U\Vert T_q)/\log(1/q)$ holds when $\log(1/q)\ge100$. At $q=0$, finite relative entropy forces $U=T_0$.

*Proof.* Write $U=\left(\begin{smallmatrix}1-r&z\\\bar z&r\end{smallmatrix}\right)$, $c=|z|^2\le r(1-r)$, $L=\log(1/q)$ and $R=e^{-\sqrt L}$. The exact squared norm is $4[(r-q)^2+c]$. If $r\ge R$, dephasing and $h(r)\le r(\log(1/r)+1)$, with $h$ binary entropy, give

$$
D(U\Vert T_q)\ge r(L-\sqrt L-1),\qquad
\|U-T_q\|_1^2\le4(r+q^2).
\tag{297.2}
$$

The ratio in (297.1) is therefore at most $4(1+q^2/R)L/(L-\sqrt L-1)=4+o(1)$ in this sector, including pure opposite states and $r=R$.

For $r<R$, take $q<R<1/2$. Let $u_-=(1-\sqrt{(1-2r)^2+4c})/2$. The exact dephasing identity and rationalization yield

$$
\begin{aligned}
D(U\Vert T_q)&=D_{\rm cl}(r\Vert q)+h(r)-h(u_-),\\
r-u_-&=\frac{2c}{\sqrt{(1-2r)^2+4c}+1-2r}\ge c,\\
h(r)-h(u_-)&\ge c\log\frac{1-r}{r},\qquad
D_{\rm cl}(r\Vert q)\ge\frac{(r-q)^2}{2R}.
\end{aligned}
\tag{297.3}
$$

The coherence statements are used for $r>0$; for $r=0$, $c=0$ and only the classical bound is needed. Allocate the fraction $\theta=2RL<1$ of $D_{\rm cl}$ to $L(r-q)^2$. If $r\le q$, coherence alone supplies coefficient $L+\log(1-R)$ for $c$. If $q<r<R$, put $A=L+\log r>0$. The lower bound $D_{\rm cl}\ge r(A-1)$ follows by bounding $h(r)$. For $A\le1$, coherence supplies $L-1+\log(1-R)$. For $A>1$, the remaining classical entropy and coherence supply at least

$$
(1-\theta)D_{\rm cl}+h(r)-h(u_-)
\ge c[L-1+\log(1-R)-2RL^2].
\tag{297.4}
$$

Indeed $c\le r$ and $A\le L$; the allocated portions of classical entropy are disjoint. Put $\beta(L)=L-1+\log(1-R)-2RL^2=L-1-o(1)$. Thus $D\ge\beta(L)[(r-q)^2+c]$ uniformly throughout the low-$r$ sector. For $L\ge100$, the high-sector coefficient is below $5$ since $L-\sqrt L-1\ge.89L$ and $q^2/R<.01$. Also $2RL^2<1$ decreases thereafter, $R<1/20000$, and $\beta(L)>.97L$, proving the explicit bound. Finally $U=\operatorname{diag}(0,1)$ has $D=L$ and norm squared $4(1-q)^2$, proving sharpness. Finite support proves the exact $q=0$ endpoint. $\square$

## 298. Physical entropy budgets and signed partitions without a chart

**Lemma 298.1 (Actual-weight budgets and every restricted refinement).** Put $S_j=s_jU_j$, $F_j=S_j-T_j$, and $M_j=\max(1,s_j)$. Then

$$
\begin{aligned}
\Delta&=D(p\Vert w)+\sum_jp_jD(U_j\Vert T_j),\\
\sum_jw_j\frac{\|F_j\|_1^2}{M_j}&\le4\Delta,\qquad
\sum_jw_j\frac{|s_j-1|^2}{M_j}\le2D(p\Vert w),\qquad
\sum_jw_j\|F_j\|_1\le\sqrt{8\Delta}.
\end{aligned}
\tag{298.1}
$$

For either $X_j=F_j$ in real dimension $m=4$ or $X_j=s_j-1$ in dimension $m=1$, and every $\eta>0$, a partition of size at most $N_m(\eta,D_*)$ has total error to representatives at most $\eta\sqrt\Delta$. Every restriction to any subset of labels and every further refinement has error to its actual weighted cell means at most $2\eta\sqrt\Delta$, using the original weights.

*Proof.* For $h_0(s)=s\log s-s+1$, integration of $h_0''(s)=1/s$ gives $(s-1)^2/\max(1,s)\le2h_0(s)$, including $s=0$. Decompose $F_j=(s_j-1)T_j+s_j(U_j-T_j)$, use the squared triangle inequality and natural-log Pinsker $\|U-T\|_1^2\le2D(U\Vert T)$, and sum. Cauchy–Schwarz uses $\sum w_jM_j\le2$.

The signed-tail construction is §292 with quadratic constant $4$, now using the stronger exact scalar budget $D(p\Vert w)\le\Delta$. For completeness, for $D_*>0$ choose

$$
\begin{aligned}
\delta_0&=\min\{D_*,(\eta/96)^2\},\\
\Lambda&=\max\{3,\exp(1+12D_*/(\eta\sqrt{\delta_0}))\},\\
M&=\max\{1,16\Lambda/\eta\},\qquad
N_m(\eta,D_*)=1+\left\lceil(1+4M/\eta)^m\right\rceil.
\end{aligned}
\tag{298.2}
$$

Writing $x_j=\|X_j\|$, on $s_j>\Lambda$ one has $s_j/2\le x_j\le3s_j/2$. The quadratic budget gives tail at most $24\Delta$; independently $h_0(s)\ge(\log\Lambda-1)(s-1)$ gives tail at most $3\Delta/(\log\Lambda-1)$. Use the former below $\delta_0$ and the latter above it: the trace tail costs at most $\eta\sqrt\Delta/4$. On $s_j\le\Lambda$, the tail $x_j>M\sqrt\Delta$ costs at most $(4\Lambda/M)\sqrt\Delta\le\eta\sqrt\Delta/4$. Assign zero to their union and cover the remaining $X_j/\sqrt\Delta$ ball by radius-$\eta/2$ balls. Volume packing gives (298.2) and total representative error at most $\eta\sqrt\Delta$.

For each restricted refined cell $b$, retain its parent's representative $Z$ and use the actual mean $\bar X_b=\sum_{j\in b}w_jX_j/w_b$. Then $\sum_{j\in b}w_j\|X_j-\bar X_b\|\le2\sum_{j\in b}w_j\|X_j-Z\|$. Summing proves the stated quantifiers without renormalizing the selected subset's weights. $\square$

## 299. Two sectors with the actual supported reference decoder

**Proposition 299.1 (Physical two-sector certificate and whole output count).** Theorem 296.1 holds with the choices and count below.

*Proof.* For a genuine group $b$, put $w_b=\sum_{j\in b}w_j$, $\lambda_j=w_j/w_b$, $T_b=\sum\lambda_jT_j$, $S_b=\sum\lambda_jS_j$ and $K_j=\sqrt{T_j}T_b^{-1/2}$ on the actual support. Positivity gives $\operatorname{supp}T_j\subseteq\operatorname{supp}T_b$ and $\operatorname{supp}S_b\subseteq\operatorname{supp}T_b$. The physical branches from §293 are precisely $\sqrt{\lambda_j}K_j$, and

$$
\sum_{j\in b}\lambda_jK_j^*K_j=\Pi_b,\qquad
K_jT_bK_j^*=T_j.
\tag{299.1}
$$

A fixed-state reset on the support complement completes them to a CPTP decoder and vanishes on the present inputs. This proves exact reference and benchmark return even for different rank-one conditional supports.

Separate near labels $q_j=\lambda_{\min}(T_j)\le\delta$ from regular labels. With $L_0=\log(1/\delta)\ge100$, Lemma 297.1 and weighted Cauchy–Schwarz give, for $G_j=s_j(U_j-T_j)$,

$$
\sum_{\rm near}w_j\|G_j\|_1
\le\sqrt{(5/L_0)\Delta}.
\tag{299.2}
$$

At $q_j=0$, finite entropy makes the positive-mass difference zero; $s_j=0$ gives $G_j=0$ directly. Apply only the scalar signed partition to near labels. For $s_b=\sum\lambda_js_j$, set $E_j=(s_j-s_b)T_j+G_j$ and $H_b=\sum\lambda_jE_j=S_b-s_bT_b$. Exactly

$$
S_j-K_jS_bK_j^*=E_j-K_jH_bK_j^*,\qquad
\sum_{j\in b}\lambda_j\|K_jH_bK_j^*\|_1\le\|H_b\|_1.
\tag{299.3}
$$

The second inequality is contraction of the full supported branching map on Hermitian inputs. It does not require individual branches to contract. Thus the total near error is at most $[4\eta_s+2\sqrt{5/L_0}]\sqrt\Delta$.

For regular labels $T_j>\delta I$, intersect the signed $F$ partition with an absolute operator-net partition of reference diameter $r$. Then $T_b\ge\delta I$ and $-dT_b\preceq T_j-T_b\preceq dT_b$ for $d=r/\delta\le1/2$. The actual Sylvester-factor estimate (293.4), with these actual $T_j,T_b$, gives

$$
\|K_j-I\|\le2d,\qquad
\|\bar F_b-K_j\bar F_bK_j^*\|_1
\le(2+2d)(2d)\|\bar F_b\|_1.
\tag{299.4}
$$

Keep the generally nonzero actual mean $\bar F_b=\sum\lambda_jF_j$. Since $\Phi(T)=T$ is affine, the Jensen term in (293.3) is zero and its remaining identity is exactly

$$
S_j-K_jS_bK_j^*=(F_j-\bar F_b)+(\bar F_b-K_j\bar F_bK_j^*).
\tag{299.5}
$$

Lemma 298.1 and $\sum_{\rm regular}w_b\|\bar F_b\|_1\le\sqrt{8\Delta}$ bound the regular error by $[2\eta_F+\sqrt8(2+2d)(2d)]\sqrt\Delta$. No zero-cell-mean or aligned-support assumption enters.

For $a=a_*>0$ choose

$$
\eta_s=a/16,\quad\eta_F=a/8,\quad
L_0=\max\{100,320/a^2\},\quad\delta=e^{-L_0},\quad
d=\min\{1/2,a/(24\sqrt8)\},\quad r=\delta d.
\tag{299.6}
$$

Each of the four contributions $4\eta_s$, $2\sqrt{5/L_0}$, $2\eta_F$ and $\sqrt8(2+2d)(2d)$ is at most $a/4$. The total actual unhalved source error is therefore at most $a\sqrt\Delta$. A diameter-$r$ reference net in the real four-dimensional operator-norm unit ball has at most $\lceil(1+4/r)^4\rceil$ cells, so a sufficient whole output count is

$$
N\le N_1(\eta_s,D_*)+
N_4(\eta_F,D_*)\left\lceil(1+4/r)^4\right\rceil.
\tag{299.7}
$$

Grouping preserves both original marginals. Data processing gives $0\le\Delta_g\le\Delta$. If $\Delta=0$, then $\rho=\sigma$ and one cell decodes both exactly; this handles $D_*=0$ without the positive-loss parameters. If common $Q$ has rank one, positivity forces every $T_j=Q$ and every positive-source $U_j=Q$; the scalar partition alone applies. These arguments establish all support and endpoint cases in Theorem 296.1. $\square$

## 300. Provenance, independent evidence and the equal-retained boundary

This is repo-derived analytic mathematics supplied by the requesting research line, with the original [source](../petz-chart-free-equal-retained-20261204/chart-free-equal-retained.txt) preserved verbatim. The complete independent terminal SSHX [proof](../petz-chart-free-equal-retained-20261204/independent/audit.txt) and [approval](../petz-chart-free-equal-retained-20261204/independent/result.json), attempt `8efe6cd301373ecbd85d4a37/attempt-1`, verify the theorem, sharp constant, arbitrary physical supports, signed restriction/refinement quantifiers and actual regular-cell conjugation. The exact [checker source](../petz-chart-free-equal-retained-20261204/independent/audit_checks.py), [original results](../petz-chart-free-equal-retained-20261204/independent/checks.json) and [check output](../petz-chart-free-equal-retained-20261204/independent/checks.stdout.log) are preserved. The [portable replay](../petz-chart-free-equal-retained-20261204/check.py) invokes those unchanged mathematical functions and verifies the pinned inputs. Its exact symbolic identities and finite/high-precision diagnostics corroborate the proof, rather than replacing its uniform estimates.

The independent [Pro audit](../petz-chart-free-equal-retained-20261204/oracle-chart-free-audit.txt) directly verifies the sharp local modulus and near-support argument, while explicitly leaving the inherited signed partition and regular-cell estimates conditional. The complete SSHX proof closes those two obligations using the published [#405](https://github.com/the-omega-institute/trureturing-source-theories/pull/405) inputs, without extending their chart-dependent entropy budget outside its hypotheses. Authorship and the differing review scopes are preserved. The companion manifest pins all source and inherited bytes. The publication agent typeset this append and replayed the supplied checks; no new mathematical agent, Lean verification, frozen coverage or official formal acceptance is asserted.

The equality $P=Q$ is essential to this proof's quantifier: it supplies $\Delta=D(\rho\Vert\sigma)$ and the affine benchmark $\Phi(T)=T$. For unequal retained states the available joint-entropy budget is $\Delta+D(P\Vert Q)$ and the Jensen drift generally returns. The genuinely scalar but unequal-retained problem remains out of scope, as do coherent environments, retained dimension above two and many-copy recovery claims. The preserved [shape-obstruction note](../petz-chart-free-equal-retained-20261204/chart-free-shape-obstruction.txt) concerns a particular unequal-population drift criterion; it is not a disproof of that broader compression problem. This equal-retained class also supplies no score-above-six seed: Pinsker bounds $\|\rho-\sigma\|_1^2/\Delta\le2$ at positive loss.

## 追加锚（本行以下为增补区）

## 301. A strict three-level trace-norm obstruction

This append separates a matrix obstruction from its physical realization. [Continuation I, Theorem 42.1](https://github.com/the-omega-institute/trureturing-source-theories/blob/f68cd97563f178c3f46e4576a6c7630f73929edd/docs/develop/theory/ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_I.md#42-the-jensen-defect-in-ordinary-petz-recovery) supplies the Gibbs comparison when at least one of the two Hermitian summands has at most two distinct eigenvalues, in arbitrary finite dimension. Its projection-moment argument is reused as the antecedent, without extending its spectral hypothesis. Here the unrestricted three-level trace-norm comparison fails, and a two-flag construction realizes that failure with actual faithful partial-trace data and retained reference exactly $I_3/3$.

All logarithms are natural, $\|\cdot\|_1$ is the unhalved Schatten trace norm, and $F(S,T)=\|\sqrt S\sqrt T\|_1$ is root fidelity. In polynomial estimates $\|\cdot\|_\infty$ means induced maximum absolute row-sum norm; elsewhere $\|\cdot\|$ is operator norm. All matrices used in the construction are real.

**Theorem 301.1 (An exact integer witness).** Set

$$
A=\begin{pmatrix}-6&2&2\\2&0&-9\\2&-9&-5\end{pmatrix},\qquad
B=\operatorname{diag}(16,-16,4),\qquad
C=A+B=\begin{pmatrix}10&2&2\\2&-16&-9\\2&-9&-1\end{pmatrix}.
\tag{301.1}
$$

Then $B$ has three distinct spectral values and

$$
\left\|e^{C/2}e^{A/2}e^{B/2}\right\|_1
<22811<31000<\operatorname{Tr}e^C.
\tag{301.2}
$$

Proof. Put $E_N(H)=\sum_{k=0}^NH^k/k!$ with $N=160$. The row norm of $C$ is $27$ and those of the three half matrices are at most $14$. For any of these four matrices the exponential remainder has row norm at most

$$
\delta=\frac{2\,27^{161}}{161!}<10^{-50},
\qquad \frac{27}{162}<\frac12.
\tag{301.3}
$$

The geometric-tail inequality uses the displayed ratio for the terms following degree $161$. Each half-matrix exponential and its Taylor polynomial have row norm at most $e^{14}<3^{14}$. For the rational polynomial product $T=E_{160}(C/2)E_{160}(A/2)E_{160}(B/2)$, telescoping the three factors gives

$$
\|e^{C/2}e^{A/2}e^{B/2}-T\|_\infty
\le3\cdot3^{28}\delta<10^{-30}.
\tag{301.4}
$$

The unchanged [exact replay](../petz-three-level-trace-norm-exact-20261204/replay.py) computes the rational Taylor recurrence and proves

$$
\sum_iT_{i1}^2<21499^2,\qquad
\sum_iT_{i2}^2<(1/2)^2,\qquad
\sum_iT_{i3}^2<1309^2,\qquad
\operatorname{Tr}E_{160}(C)>31001.
\tag{301.5}
$$

Each actual column differs in Euclidean norm by less than $3\cdot10^{-30}$ from its rational approximation. Decomposition into the three one-column rank-one operators bounds the trace norm by the sum of their Euclidean norms, which is strictly less than $21500+1+1310=22811$. The trace error is at most $3\delta<1$, giving $\operatorname{Tr}e^C>31000$. Every comparison in (301.3)–(301.5) is an integer or rational comparison; floating-point singular values and a signed-trace surrogate are unnecessary. $\square$

## 302. Independent confirmation with diagonal sum and three simple eigenvalues

**Proposition 302.1 (A separate exact witness).** The independent Codex CLI construction uses

$$
A_2=\frac15\begin{pmatrix}0&32&-17\\32&18&47\\-17&47&47\end{pmatrix},\qquad
B_2=\frac15\begin{pmatrix}0&-32&17\\-32&-129&-47\\17&-47&-456\end{pmatrix}.
\tag{302.1}
$$

Both summands have exactly three distinct eigenvalues. Their sum is $C_2=\operatorname{diag}(0,-111/5,-409/5)$ and

$$
\left\|e^{C_2/2}e^{A_2/2}e^{B_2/2}\right\|_1
<\frac{501}{1000}<1<\operatorname{Tr}e^{C_2}.
\tag{302.2}
$$

Proof. The characteristic polynomials of $5A_2$ and $5B_2$ are

$$
t^3-65t^2-2676t+104466,\qquad
t^3+585t^2+55302t-555361.
\tag{302.3}
$$

Their exact discriminants are $254081881212$ and $483113443480641$, respectively. They are nonzero, so real symmetry gives three distinct real roots for each matrix. The [independent certificate](../petz-three-level-trace-norm-exact-20261204/independent-certify.py) checks both polynomials and discriminants with rational arithmetic.

For $N=300$, each half matrix has row norm at most $52$, and the same certificate checks

$$
\delta_2=\frac{2\,52^{301}}{301!}<10^{-99},\qquad
\frac{52}{302}<\frac12,\qquad
\sum_{k=0}^{300}\frac{52^k}{k!}+10^{-99}<K=10^{23}.
\tag{302.4}
$$

Thus every exact exponential and its polynomial has row norm less than $K$. With $T_2=E_{300}(C_2/2)E_{300}(A_2/2)E_{300}(B_2/2)$, the exact squared-Frobenius comparison is

$$
12\sum_{i,j}(T_2)_{ij}^2<1.
\tag{302.5}
$$

Consequently $\|T_2\|_1\le\sqrt3\|T_2\|_F<1/2$. Telescoping gives row-norm error less than $3K^2\cdot10^{-99}$. For any $3$ by $3$ matrix $D$, $\|D\|_1\le\sqrt3\|D\|_F\le3\|D\|_\infty$. Hence the actual trace norm is less than $1/2+9\cdot10^{-53}<501/1000$. Finally $\operatorname{Tr}e^{C_2}=1+e^{-111/5}+e^{-409/5}>1$. $\square$

This independent algebraic certificate confirms the three-level failure. The explicit physical construction below uses only the first, separate witness (301.1), with its original constants.

## 303. Homogeneity and complete first-order cancellation

For fixed $B$ from (301.1) and any positive definite $3$ by $3$ matrix $M$, define

$$
D_B(M)=\left\|e^{(\log M+B)/2}\sqrt M e^{B/2}\right\|_1
-\operatorname{Tr}e^{\log M+B}.
\tag{303.1}
$$

**Lemma 303.1 (The compensating block has no linear defect).** For $c>0$, $D_B(cM)=cD_B(M)$. Moreover $D_B(I)=0$ and $D'_B(I)[H]=0$ for every Hermitian $H$. In particular, for fixed $W=e^A$, $D_B(I-\epsilon W)=O(\epsilon^2)$ as $\epsilon\downarrow0$.

Proof. The scalar logarithm shift and the two square-root scalar factors give homogeneity. Put $U_0=e^{B/2}$ and $X(M)=e^{(\log M+B)/2}\sqrt M U_0$, so $X(I)=e^B>0$. At $I$ the logarithm and square-root derivatives in direction $H$ are $H$ and $H/2$. Duhamel's formula gives

$$
X'_I[H]=\frac12\int_0^1e^{(1-t)B/2}He^{tB/2}\,dt\,U_0
+\frac12U_0HU_0.
\tag{303.2}
$$

Cyclicity shows that the traces of these two terms are each $\operatorname{Tr}(e^BH)/2$. The trace norm is differentiable at the positive definite matrix $e^B$, with derivative $E\mapsto\operatorname{Re}\operatorname{Tr}E$, obtained by differentiating $\operatorname{Tr}\sqrt{X^*X}$. The derivative of $\operatorname{Tr}e^{\log M+B}$ is also $\operatorname{Tr}(e^BH)$. Thus all first-order terms cancel for every Hermitian direction, without a commutation assumption. Positive definite logarithms and roots are analytic, and $X$ remains invertible near $I$, so the trace norm is real analytic there. This proves the stated second-order conclusion. $\square$

## 304. An outward error bound at the explicit parameter

**Lemma 304.1 (A certified compensating-block upper bound).** For $W=e^A$ with $A$ as in (301.1), the explicit parameter $\epsilon=10^{-60}$ satisfies $I-\epsilon W>0$ and

$$
D_B(I-\epsilon W)\le10^{46}\epsilon^2.
\tag{304.1}
$$

Proof. The symmetry and row norm of $A$ give $\|A\|\le16$ and $\|W\|\le e^{16}<10^8$. Let $H=-\epsilon W$ and $h=\|H\|\le10^{-52}$. For Hermitian $H$ with $h\le1/2$, set $L=\log(I+H)$. Spectral calculus gives

$$
\|L\|\le2h,\qquad \|L-H\|\le h^2,\qquad
\left\|\sqrt{I+H}-I-H/2\right\|\le h^2,\qquad
\|\sqrt{I+H}-I\|\le h.
\tag{304.2}
$$

For example, the logarithmic tail is at most $h^2/[2(1-h)]\le h^2$; the root bounds follow from its scalar Taylor remainder and $\sqrt{1+x}-1=x/(\sqrt{1+x}+1)$. Duhamel's twice-differentiated integral yields, for Hermitian $K,V$,

$$
\|e^{K+V}-e^K-D\exp_K[V]\|
\le\tfrac12e^{\|K\|+\|V\|}\|V\|^2.
\tag{304.3}
$$

Here $\|B\|=16$, $e^8<10^4$, $e^9<10^5$ and $e^{17}<10^9$; these coarse bounds and $e^{16}<10^8$ follow already from $e<3$. With $U=e^{(B+L)/2}$ and $U_0=e^{B/2}$, (304.2)–(304.3) imply

$$
\|U-U_0\|\le10^5h,\qquad
\|U-U_0-D\exp_{B/2}[H/2]\|\le10^5h^2.
\tag{304.4}
$$

The second inequality includes the replacement of $L$ by $H$. Expanding $X=U\sqrt{I+H}\,U_0$ and writing $X_{\rm lin}(H)$ for its first derivative term from (303.2), we obtain

$$
\|X-e^B\|\le10^{10}h,\qquad
\|X-e^B-X_{\rm lin}(H)\|\le10^{11}h^2.
\tag{304.5}
$$

Indeed $\|U_0\|<10^4$, the root displacement has norm at most $h$, and its remainder at most $h^2$. The remainder products are bounded by $10^9h^2+10^8h^2+10^9h^2<10^{11}h^2$. At the scalar trace level, (304.3) at $B$, together with $|\operatorname{Tr}T|\le3\|T\|$, similarly gives

$$
\left|\operatorname{Tr}e^{B+L}-\operatorname{Tr}e^B-\operatorname{Tr}(e^BH)\right|
\le10^{11}h^2.
\tag{304.6}
$$

To control the polar optimization, for $X_0>0$ and arbitrary $E$ the unitary variational formula gives

$$
\|X_0+E\|_1\le\operatorname{Tr}X_0+\operatorname{Re}\operatorname{Tr}E
+\frac{\|E\|_F^2}{2\lambda_{\min}(X_0)}.
\tag{304.7}
$$

In fact, for each unitary $V$,

$$
\operatorname{Tr}X_0-\operatorname{Re}\operatorname{Tr}(V^*X_0)
=\tfrac12\|(V-I)X_0^{1/2}\|_F^2
\ge\tfrac12\lambda_{\min}(X_0)\|V-I\|_F^2.
\tag{304.8}
$$

Cauchy–Schwarz bounds the remaining linear term by $\|V-I\|_F\|E\|_F$; maximizing the resulting scalar quadratic proves (304.7). For $X_0=e^B$ we have $\lambda_{\min}(X_0)=e^{-16}>10^{-8}$ and, by (304.5), $\|E\|_F\le\sqrt3\,10^{10}h$. The last term in (304.7) is less than $1.5\cdot10^{28}h^2$. Equations (303.2), (304.5) and (304.6) cancel the linear traces exactly. The trace of the product remainder contributes at most $3\cdot10^{11}h^2$ and the scalar remainder at most $10^{11}h^2$. Therefore

$$
D_B(I+H)\le10^{30}h^2\le10^{46}\epsilon^2.
\tag{304.9}
$$

Every constant was rounded outwards, including the inverse smallest-eigenvalue factor. The bound $h<1$ also proves positivity. $\square$

## 305. Faithful real physical qutrit data with exact retained reference

**Theorem 305.1 (Failure of the physical Gibbs–ordinary-Petz fidelity comparison).** Let $E=\mathbb C^2$ be a classical flag, $R=\mathbb C^3$ the retained system, and use exactly the matrices (301.1), $W=e^A$ and $\epsilon=10^{-60}$. Define

$$
\sigma=\frac13\bigl[\epsilon W\oplus(I-\epsilon W)\bigr],\qquad
P=\frac{e^B}{\operatorname{Tr}e^B},\qquad
\rho=\frac{I_E}{2}\otimes P.
\tag{305.1}
$$

These are real faithful physical densities, with actual retained states

$$
Q=\operatorname{Tr}_E\sigma=I_3/3,\qquad
\operatorname{Tr}_E\rho=P>0.
\tag{305.2}
$$

Put $b=\log(3/\operatorname{Tr}e^B)$, $B_{\rm ph}=\log(3P)=B+bI$, and lift retained factors by $I_E$. The genuine ordinary Petz map and its return on the actual $P$ are

$$
\begin{aligned}
\mathcal R_{\sigma,\operatorname{Tr}_E}(T)
&=\sqrt\sigma\,(I_E\otimes Q^{-1/2}TQ^{-1/2})\sqrt\sigma,\\
Y=\mathcal R_{\sigma,\operatorname{Tr}_E}(P)
&=\sqrt\sigma\,(I_E\otimes3P)\sqrt\sigma.
\end{aligned}
\tag{305.3}
$$

With the true partition function and normalized Gibbs comparator

$$
Z=\operatorname{Tr}e^{\log\sigma+I_E\otimes B_{\rm ph}},\qquad
G=Z^{-1}e^{\log\sigma+I_E\otimes B_{\rm ph}},
\tag{305.4}
$$

one has the strict physical inequality $F(G,Y)<\sqrt Z$.

Proof. Lemma 304.1 gives positivity of both reference blocks. Their sum is $I_3/3$, proving exact normalization and marginal, while the displayed product source is faithful with marginal $P$. Since $e^{B_{\rm ph}}=3P$, (305.3) is the ordinary reference Petz formula. Cyclicity gives $\operatorname{Tr}Y=\operatorname{Tr}(Q\,3P)=1$.

The direct-sum norm and trace are additive. Homogeneity, the scalar shifts in the block logarithms and $B_{\rm ph}=B+bI$ yield the exact defect identity

$$
\begin{aligned}
&\left\|e^{(\log\sigma+I_E\otimes B_{\rm ph})/2}
\sqrt\sigma\,(I_E\otimes e^{B_{\rm ph}/2})\right\|_1-Z\\
&\hspace{12mm}=\frac{e^b}{3}
\bigl[\epsilon D_B(W)+D_B(I-\epsilon W)\bigr].
\end{aligned}
\tag{305.5}
$$

Theorem 301.1 gives $D_B(W)<-8189$, and Lemma 304.1 proves

$$
\epsilon D_B(W)+D_B(I-\epsilon W)
<-8189\cdot10^{-60}+10^{-74}<0.
\tag{305.6}
$$

The factor $e^b/3$ is positive. Finally set $X=\sqrt\sigma\,(I_E\otimes e^{B_{\rm ph}/2})$. Then $XX^*=Y$, and polar decomposition and unitary invariance imply

$$
F(G,Y)=\|\sqrt G\sqrt Y\|_1
=\|\sqrt G X\|_1
=Z^{-1/2}\left\|e^{(\log\sigma+I_E\otimes B_{\rm ph})/2}X\right\|_1.
\tag{305.7}
$$

Equations (305.5)–(305.6) therefore give $F(G,Y)<\sqrt Z$. This is on the actual partial-trace channel with the actual retained source and reference, rather than an unconstrained positive matrix substituted for $Y$. The physical entropy loss $D(\rho\Vert\sigma)-D(P\Vert Q)$ is finite, since all four states are faithful. $\square$

## 306. Exact inputs, independent review and score boundary

The original research line supplied the unchanged [integer-witness proof](../petz-three-level-trace-norm-exact-20261204/proof.txt), [rational replay](../petz-three-level-trace-norm-exact-20261204/replay.py) and [physical embedding with explicit outward bounds](../petz-three-level-trace-norm-exact-20261204/physical-scalar-qutrit.txt). The algebraic proof's initial physicality disclaimer concerns the isolated matrices; Theorem 305.1 supplies the separately proved physical realization. The existing [Requests #1363 registration](https://github.com/the-omega-institute/trureturing-requests/issues/1363#issuecomment-7415692294) records these precise physical claims and the two-eigenvalue antecedent.

The preserved [independent GPT Pro audit](../petz-three-level-trace-norm-exact-20261204/oracle-audit.txt) checked the rational Taylor bounds, homogeneous two-flag reduction, full first-order cancellation, physical normalization, fidelity conversion and explicit $10^{-60}$ parameter. Its displayed general Petz-map formula in its §3 contains a transcription error: its inverse factors must use the reference marginal $Q$, as in (305.3), rather than $P$. The displayed final return $\sqrt\sigma(I_E\otimes3P)\sqrt\sigma$ is correct. That audit is retained verbatim; this append states and verifies the corrected map explicitly and does not attribute a new review of this editorial correction to the reviewer.

The independent Codex CLI supplied the separate [diagonal-sum proof](../petz-three-level-trace-norm-exact-20261204/independent-proof.txt) and unchanged [certificate](../petz-three-level-trace-norm-exact-20261204/independent-certify.py), including both rational discriminants. The caller reported a successful local replay. The publishing agent reran both unchanged exact certificates in its owned linked source worktree; their [integer-witness output](../petz-three-level-trace-norm-exact-20261204/replay-output.txt) and [independent output](../petz-three-level-trace-norm-exact-20261204/independent-replay-output.txt) are preserved, and the companion [manifest](../petz-three-level-trace-norm-exact-20261204/manifest.json) pins the proof and review bytes. This is repo-derived analytic mathematics and exact rational certification, with the supplied authors' and reviewers' separate attribution. No external publication-priority claim, Lean/kernel verification, frozen coverage or formal acceptance is asserted.

The conclusion refutes the unrestricted matrix supplier and the proposed universal physical Gibbs-versus-ordinary-Petz fidelity sufficient comparison at retained dimension three. It preserves Continuation I Theorem 42.1 under its stated two-eigenvalue hypotheses. The Gibbs comparator need not have retained marginal $P$; the actual source is the separate state $\rho$ in (305.1). This determines neither the sharp ordinary Petz constant $C(3)$ nor a physical score above six: no such score was evaluated here. The unrestricted retained-qubit score problem remains outstanding. A failure of this sufficient comparison alone does not settle an entropy-versus-recovery inequality by another proof.

## 追加锚（本行以下为增补区）

## 307. A direct trace obstruction with commuting retained qutrits

This increment distinguishes the full trace norm comparison with $2\sqrt{1-Z}$ from the weaker comparison with $2\sqrt{-\log Z}$. All physical returns below use the actual reference marginal in the inverse factors of the ordinary Petz map. The dimension-free result in §310 is local at a commuting logarithmic base; the boundary family in §§311–312 has no faithful endpoint at its limiting parameter.

**Theorem 307.1 (Strict direct trace obstruction).** Set

$$
A=\frac1{10}\begin{pmatrix}-113&57&142\\57&-123&-83\\142&-83&-178\end{pmatrix},\qquad
B=\operatorname{diag}(-58/5,0,-60),\qquad v=(-379,-925,21)^T,
$$

and define $M=e^A$, $F=e^{A+B}$, $R=e^{A/2}e^Be^{A/2}$, $z=\operatorname{Tr}F$, $r=\operatorname{Tr}R$ and $H=vv^*/\|v\|^2$. Then

$$
\frac1{125}<\frac zr<\frac1{100},\qquad
\frac{\operatorname{Tr}(HF)}z>\frac{9993}{10000},\qquad
\frac{\operatorname{Tr}(HR)}r<\frac7{10000},
$$

and consequently

$$
\left\|F/z-R/r\right\|_1>2\sqrt{1-z/r}.
$$

Proof. The exact rational certification of the displayed inequalities is given in §308. For the traceless Hermitian difference of the two density matrices, its positive and negative parts have equal trace. Thus its full trace norm is at least twice its expectation on any projection, and here that expectation exceeds $4993/5000$. Finally

$$
(4993/5000)^2>124/125>1-z/r.
$$

No numerical eigenvector or floating spectral computation is used. $\square$

## 308. Conservative rational Taylor certificate

For $T_{520}(V)=\sum_{k=0}^{520}V^k/k!$, the induced maximum-row-sum norm bounds of $A+B,A/2,B$ are respectively $1003/10,403/20,60$. Each is at most $101$, so

$$
\|e^V-T_{520}(V)\|_\infty
\le 2\frac{101^{521}}{521!}<10^{-130},
$$

since the successive tail ratios are at most $101/522<1/2$. The polynomials as well as the exact exponentials have norm at most $e^{\|V\|_\infty}$. For the three factors defining $R$, the sum of the input norms is $1003/10\le101$. Telescoping the product, and conservatively bounding the other two factors in each term by $3^{101}$ using $e<3$, gives

$$
\left\|R-T_{520}(A/2)T_{520}(B)T_{520}(A/2)\right\|_\infty
<3\cdot3^{101}\cdot10^{-130}.
$$

For any real three-by-three error matrix, the trace error is at most three times its row norm. For a real unit vector $w$, the entrywise bound also gives $|w^TEw|\le\|E\|_\infty(\sum_i|w_i|)^2\le3\|E\|_\infty$. Therefore $\delta=10^{-80}$ bounds every trace and projection-expectation error used here, since $9\cdot3^{101}10^{-130}<10^{-80}$.

The [rational replay](../petz-direct-trace-commuting-qutrit-20261205/replay.py) forms these polynomials exactly. With lower and upper endpoints $z_\pm=\operatorname{Tr}T_{520}(A+B)\pm\delta$ and the analogous $r_\pm$ for the product polynomial, it verifies $z_->0$, $r_->z_+$, $z_->r_+/125$, $z_+<r_-/100$, and the two projection inequalities using the unfavorable endpoints. All comparisons are rational cross-multiplications. This exposition and the portable certificate use the conservative exponent $101$. Omitting the perturbed factor in each telescoping term permits a sharper bound; no sharper bound is needed here.

## 309. Exact physical realization and minimal commuting retained dimension

**Theorem 309.1 (Faithful four-flag realization).** On $E=\mathbb C^4$ and retained $\mathbb C^3$, let $U_{\epsilon,\eta}=\operatorname{diag}(1,\epsilon,\eta)$ for $\epsilon,\eta\in\{-1,1\}$. For the matrices of Theorem 307.1 set

$$
\sigma=\frac1{4\operatorname{Tr}M}\bigoplus_{\epsilon,\eta}U_{\epsilon,\eta}MU_{\epsilon,\eta}^*,\qquad
Q=\frac{\operatorname{diag}M}{\operatorname{Tr}M},\qquad
P=\frac{(\operatorname{diag}M)e^B}{r},\qquad
\rho=\frac{I_E}4\otimes P.
$$

These are faithful physical data with $Q=\operatorname{Tr}_E\sigma$, $P=\operatorname{Tr}_E\rho$ and $[P,Q]=0$. For

$$
L=I_E\otimes(\log P-\log Q),\quad
\Omega=e^{\log\sigma+L},\quad Z=\operatorname{Tr}\Omega,\quad G=\Omega/Z,\quad
Y=\sqrt\sigma(I_E\otimes Q^{-1/2}PQ^{-1/2})\sqrt\sigma,
$$

one has $Z=z/r$ and

$$
\|G-Y\|_1=\|F/z-R/r\|_1>2\sqrt{1-Z}.
$$

Proof. The sign average of $M$ is $\operatorname{diag}M$, and $r=\operatorname{Tr}(Me^B)=\operatorname{Tr}((\operatorname{diag}M)e^B)$; these give all normalization and marginal assertions. The retained logarithmic shift is $B+\log(\operatorname{Tr}M/r)I$. Since every sign matrix commutes with $B$, the four blocks of $\Omega,G,Y$ are respectively

$$
\frac{U_{\epsilon,\eta}FU_{\epsilon,\eta}^*}{4r},\qquad
\frac{U_{\epsilon,\eta}FU_{\epsilon,\eta}^*}{4z},\qquad
\frac{U_{\epsilon,\eta}RU_{\epsilon,\eta}^*}{4r}.
$$

Here commutation of $P,Q$ gives $Q^{-1/2}PQ^{-1/2}=\exp(\log P-\log Q)$, so $Y$ is exactly the ordinary Petz return and has trace one. Unitary invariance and additivity of the full trace norm over the four blocks prove the identity. The physical total dimension is twelve. $\square$

The same sign-average construction realizes any finite real symmetric $A$ and diagonal $B$, using a finite sign family. Continuation I Theorem 42.1 proves the direct comparison when the retained logarithmic shift has at most two spectral values; in particular it covers every faithful commuting retained qubit. Thus three is the smallest commuting retained dimension permitting this direct coefficient-two failure. This is not a minimality assertion for noncommuting retained data or a determination of a sharp entropy-loss recovery constant.

The new witness has $Z<1/100$, so the weaker log estimate holds trivially here: $\|G-Y\|_1\le2<2\sqrt{-\log Z}$. For any faithful source realizing the displayed $P$, the exact Gibbs identity gives true loss $\Delta=D(\rho\Vert G)-\log Z\ge-\log Z>\log100$. The counterexample is therefore not a small-true-loss violation or a failure of the direct log estimate.

## 310. Quadratic tangent comparison in every finite dimension

**Theorem 310.1 (Arbitrary simultaneous Hermitian velocities).** Let $A(t),B(t)$ be $C^3$ curves of finite complex Hermitian matrices of any size, for real $t$ near zero, with $[A(0),B(0)]=0$. Write $F=e^{A+B}$, $R=e^{A/2}e^Be^{A/2}$, $z=\operatorname{Tr}F$, $r=\operatorname{Tr}R$, $Z=z/r$. Then

$$
\|F/z-R/r\|_1^2\le4(1-Z)+O(|t|^3).
$$

The coefficient four is independent of the dimension and fixed spectra. The remainder and neighborhood may depend on the whole fixed curve. If $1-Z$ has positive quadratic coefficient, the limsup of the left side divided by $4(1-Z)$ is at most one. The quadratic inequality also holds when that coefficient vanishes.

Proof. Simultaneously diagonalize the base pair and put $u_i=\exp(A_{ii}(0)+B_{ii}(0))$, $r_0=\sum_i u_i$. Write

$$
R-F=tV+O(t^2),\qquad r-z=t^2D+O(|t|^3).
$$

Golden–Thompson makes $h(A,B)=r-z$ nonnegative on the real space of Hermitian pairs with value zero at the base, so its full derivative vanishes there. Hence the second coefficient depends only on the velocity, not on the acceleration. The derivative $V$ has zero diagonal and each off-diagonal entry depends only on that pair's velocity entries: diagonal-unitary equivariance preserves each off-diagonal character, and the derivative on diagonal velocities vanishes because diagonal pairs agree exactly.

Decompose the velocity into its diagonal part and one Hermitian component for each unordered pair $\{i,j\}$. Diagonal sign conjugations fix the base and show that the Hessian has zero mixed term between distinct pair components, or between a diagonal component and a pair component: a sign choice flips exactly one of the two components. The purely diagonal Hessian is zero. Consequently $D=\sum_{i<j}D_{ij}$, where $D_{ij}\ge0$ is the isolated two-by-two deficit coefficient. This argument permits simultaneous velocities in both matrices, complex phases and repeated spectra.

For each two-by-two path, $B(t)$ has at most two spectral values. The matrix comparison in the proof of Continuation I Theorem 42.1 gives

$$
\|F/z-R/r\|_1\le2\sqrt{1-z/r}
$$

on this isolated block. Its unnormalized version follows by replacing $A$ with $A-\log r\,I$ in that matrix comparison. Equivalently one can normalize both reference and return with $A'=A-\log\operatorname{Tr}e^A\,I$ and $B'=B+\log(\operatorname{Tr}e^A/r)I$; the spectral count is unchanged. This uses the theorem's matrix proof, not an assertion that the scalar shift alone provides physical data. The block's first normalized difference has full trace norm $2|tV_{ij}|/(u_i+u_j)+O(t^2)$. Comparing quadratic coefficients yields

$$
|V_{ij}|^2\le(u_i+u_j)D_{ij},
$$

including zero coefficients. For every Hermitian contraction $K$, weighted Cauchy–Schwarz now gives

$$
|\operatorname{Tr}KV|
\le2\sqrt{D}\left(\sum_{i<j}(u_i+u_j)|K_{ij}|^2\right)^{1/2}
\le2\sqrt{Dr_0},
$$

because the sum in parentheses equals $\sum_i u_i\sum_{j\ne i}|K_{ij}|^2\le r_0$, by $K^2\le I$. Duality proves $\|V\|_1^2\le4Dr_0$. Since $z(0)=r(0)=r_0$ and their first derivatives agree,

$$
F/z-R/r=-tV/r_0+O(t^2),\qquad1-Z=t^2D/r_0+O(|t|^3).
$$

Squaring the trace-norm expansion proves the result. $\square$

**Corollary 310.2 (Physical local coefficient six).** Let $\sigma(t),\rho(t)$ be smooth faithful partial-trace data in fixed finite dimension, with $Q(t)=\operatorname{Tr}_E\sigma(t)$, $P(t)=\operatorname{Tr}_E\rho(t)$ and $[P(t),Q(t)]=0$ along the curve. Set $A=\log\sigma$, $B=I_E\otimes(\log P-\log Q)$ and assume $[A(0),B(0)]=0$. For the genuine ordinary Petz return $Y$ and true loss $\Delta=D(\rho\Vert\sigma)-D(P\Vert Q)$,

$$
\|\rho-Y\|_1^2\le6\Delta+O(|t|^3).
$$

Proof. Commutation gives $R=Y$, $r=1$ and the exact identity $\Delta=a+b$, with $a=D(\rho\Vert G)$ and $b=-\log Z\ge1-Z$. Let $x=\|\rho-G\|_1$ and $y=\|G-Y\|_1$. Pinsker gives $x^2\le2a$, and Theorem 310.1 gives $y^2\le4b+C|t|^3$. Thus triangle inequality and $(x+y)^2\le3x^2+(3/2)y^2$ prove the assertion without taking a square root of a signed remainder. $\square$

This includes scalar $Q$. At a true zero-loss base with positive quadratic loss coefficient, it implies the corresponding limsup with denominator $6\Delta$ is at most one. It supplies neither a uniform remainder at spectral degeneration nor an all-order ratio statement on flat loss curves, and does not prove the global coefficient-six inequality.

## 311. Log fidelity failure at vanishing partition deficit on the same two flags

Use exactly the first witness of §301, now denoted $A_0=\left(\begin{smallmatrix}-6&2&2\\2&0&-9\\2&-9&-5\end{smallmatrix}\right)$, $B_0=\operatorname{diag}(16,-16,4)$, $W=e^{A_0}$ and $T=e^{B_0}$. These are different from the direct-trace matrices of §307. For positive $M$ define

$$
F_0(M)=e^{\log M+B_0},\quad R_0(M)=\sqrt M\,T\sqrt M,\quad
a_0(M)=\|e^{(\log M+B_0)/2}\sqrt M\,e^{B_0/2}\|_1.
$$

Put $t_0=\operatorname{Tr}T$, $F_W=F_0(W)$, $R_W=R_0(W)$, $z_W=\operatorname{Tr}F_W$, $r_W=\operatorname{Tr}R_W$, $d_W=a_0(W)-z_W<0$ and $g=(r_W-z_W)/t_0>0$. Section 301's exact certificate gives $d_W<-8189$; strict Golden–Thompson gives $r_W>z_W$ since $[A_0,B_0]\ne0$.

**Theorem 311.1 (Failure of the relaxed fidelity supplier).** For $0<\epsilon<\|W\|^{-1}$, set

$$
M_\epsilon=I-\epsilon W,\quad
\sigma_\epsilon=(\epsilon W\oplus M_\epsilon)/3,\quad Q=I/3,\quad P=T/t_0.
$$

These are the same physical reference and retained states as §305, with varying parameter. Using the actual logarithmic shift $B_0+\log(3/t_0)I$, their Gibbs and ordinary Petz comparators are exactly

$$
Z_\epsilon=\frac{\epsilon z_W+\operatorname{Tr}F_0(M_\epsilon)}{t_0},\quad
G_\epsilon=\frac{\epsilon F_W\oplus F_0(M_\epsilon)}{t_0 Z_\epsilon},\quad
Y_\epsilon=\frac{\epsilon R_W\oplus R_0(M_\epsilon)}{t_0}.
$$

They obey, for all sufficiently small positive $\epsilon$,

$$
F(G_\epsilon,Y_\epsilon)^2<1+\log Z_\epsilon,\qquad
\frac{1-F(G_\epsilon,Y_\epsilon)^2}{-\log Z_\epsilon}
\longrightarrow1-\frac{2d_W}{r_W-z_W}>1.
$$

Here $F$ denotes root fidelity as in §305. On precisely these same comparators the direct log trace ratio tends to zero.

Proof. Put $U_\epsilon=[\epsilon a_0(W)+a_0(M_\epsilon)]/t_0$. The polar identity (305.7) gives root fidelity $U_\epsilon/\sqrt{Z_\epsilon}$. At $M=I$ both functions $\operatorname{Tr}F_0(M)$ and $a_0(M)$ have directional derivative $-r_W$ in direction $-W$, by §303's first variation. The compensating block is analytic; the first block is exactly homogeneous. Therefore

$$
Z_\epsilon=1-\epsilon g+O(\epsilon^2),\quad
U_\epsilon=Z_\epsilon+\epsilon d_W/t_0+O(\epsilon^2),\quad
F(G_\epsilon,Y_\epsilon)^2=Z_\epsilon+2\epsilon d_W/t_0+O(\epsilon^2).
$$

Since $1+\log Z_\epsilon=Z_\epsilon+O(\epsilon^2)$, both fidelity assertions follow. For the trace comparison put $E_0=D\exp_{B_0}[W]$ and $S_0=(WT+TW)/2$. Differentiating the second blocks and the normalization gives

$$
\|G_\epsilon-Y_\epsilon\|_1
=\frac{\epsilon}{t_0}\left(\|F_W-R_W\|_1+
\|S_0-E_0+gT\|_1\right)+O(\epsilon^2).
$$

This uses direct-sum additivity and norm Lipschitz continuity, not differentiability of the norm at zero. The coefficient is positive because $\operatorname{Tr}(F_W-R_W)=z_W-r_W<0$. As $-\log Z_\epsilon=\epsilon g+O(\epsilon^2)$, the ratio to $2\sqrt{-\log Z_\epsilon}$ tends to zero. $\square$

For the uniform-flag product source $I_E/2\otimes P$ of §305 the true loss instead diverges as $\tfrac12\log(1/\epsilon)+O(1)$. The next section changes only the realizing source to obtain vanishing true loss, preserving $P,Q,\sigma_\epsilon,Z_\epsilon,G_\epsilon,Y_\epsilon$ exactly.

## 312. Exact marginal realization at vanishing true entropy loss

**Theorem 312.1 (True-loss realization on the unchanged physical comparators).** Write $G_{\epsilon,1},G_{\epsilon,2}$ for the two blocks in Theorem 311.1, and set

$$
H_\epsilon=P-G_{\epsilon,1}-G_{\epsilon,2},\qquad
\rho_\epsilon=G_{\epsilon,1}\oplus(G_{\epsilon,2}+H_\epsilon)
=G_{\epsilon,1}\oplus(P-G_{\epsilon,1}).
$$

For all sufficiently small positive $\epsilon$ this is a faithful density with exact retained marginal $P$. Its true loss satisfies

$$
\Delta_\epsilon=D(\rho_\epsilon\Vert\sigma_\epsilon)-D(P\Vert Q)
=\epsilon g+O(\epsilon^2)>0,\qquad
\frac{1-F(G_\epsilon,Y_\epsilon)^2}{\Delta_\epsilon}
\longrightarrow1-\frac{2d_W}{r_W-z_W}>1.
$$

Moreover, with the same $S_0$ as above,

$$
\|\rho_\epsilon-Y_\epsilon\|_1=\epsilon c+O(\epsilon^2),\quad
c=\frac{\|F_W-R_W\|_1+\|S_0-F_W\|_1}{t_0}>0,\quad
\frac{\|\rho_\epsilon-Y_\epsilon\|_1^2}{\Delta_\epsilon}\longrightarrow0.
$$

Proof. The exact trace identity $\operatorname{Tr}H_\epsilon=0$ follows from $\operatorname{Tr}G_\epsilon=1$. The first block is positive definite, tends to zero and is $O(\epsilon)$; the second tends to the fixed faithful $P$. Hence both source blocks are faithful for sufficiently small positive parameter, their sum is exactly $P$, and $H_\epsilon=O(\epsilon)$. No positivity claim at every parameter of the larger reference-positivity interval is required.

Only the second block contributes to $D(\rho_\epsilon\Vert G_\epsilon)$: the first agrees exactly. For $f(X,H)=\operatorname{Tr}(X+H)[\log(X+H)-\log X]$, one has $f(X,0)=0$ and derivative $\operatorname{Tr}H$ in the $H$ direction. More explicitly, if $X+sH\ge mI$ for $0\le s\le1$, the resolvent representation of the logarithmic derivative gives

$$
\frac{d^2}{ds^2}f(X,sH)
=\operatorname{Tr}H\,D\log_{X+sH}[H]\le\|H\|_F^2/m.
$$

Here the endpoints $G_{\epsilon,2}$ and $P-G_{\epsilon,1}$ tend to $P$, so the common $m>0$ exists. Taylor's theorem and zero trace give $D(\rho_\epsilon\Vert G_\epsilon)=O(\epsilon^2)$, with no differentiation through the collapsing first block. Partial-trace adjointness and the exact source marginal give

$$
\Delta_\epsilon=D(\rho_\epsilon\Vert G_\epsilon)-\log Z_\epsilon
=\epsilon g+O(\epsilon^2).
$$

Combining with Theorem 311.1 proves the fidelity ratio. Finally the first source-minus-return block is $\epsilon(F_W-R_W)/t_0+O(\epsilon^2)$, and the second is $\epsilon(S_0-F_W)/t_0+O(\epsilon^2)$. Direct-sum additivity gives the stated norm expansion. Its coefficient is positive by the nonzero first block trace. Squaring and dividing by the true-loss expansion proves the zero limit. $\square$

Thus the sufficient condition $F(G,Y)^2\ge1-\Delta$ fails at arbitrarily small positive true loss, on actual faithful sources with the fixed marginal $P$. This fidelity concerns $G,Y$, not $\rho,Y$. The actual recovery score in this family tends to zero. The limiting reference is rank deficient, so this family does not contradict the finite-logarithm commuting-base tangent theorem.

## 313. Provenance and remaining global questions

The research line supplied the [direct proof](../petz-direct-trace-commuting-qutrit-20261205/proof.txt), corrected rational replay, [tangent proof](../petz-direct-trace-commuting-qutrit-20261205/commuting-base-tangent.txt), [small-deficit separation](../petz-direct-trace-commuting-qutrit-20261205/small-deficit-separation.txt) and [true-loss construction](../petz-direct-trace-commuting-qutrit-20261205/true-loss-source.txt). The [independent Codex tangent/separation audit](../petz-direct-trace-commuting-qutrit-20261205/tangent-audit.txt) and separately approving [true-loss audit](../petz-direct-trace-commuting-qutrit-20261205/true-loss-audit.txt) verify the stated physical quantifiers and local limitations. The [GPT Pro direct-witness audit](../petz-direct-trace-commuting-qutrit-20261205/oracle-audit.txt) independently replayed the conservative rational certificate. Its discussion rejecting an earlier sharper telescoping estimate is not needed for this proof, and its reference to an eight-dimensional physical space is a prose error: the four-flag retained-qutrit realization has dimension twelve as explicitly proved in §309. The supplied audit is preserved verbatim rather than silently corrected. The two-level input is Continuation I §42.1, cited at revision `f68cd97563f178c3f46e4576a6c7630f73929edd` in the supplied proof; the small-deficit family uses exactly §§301–305 above.

The publishing agent ran the corrected rational replay; its [output](../petz-direct-trace-commuting-qutrit-20261205/replay-output.txt) and [content manifest](../petz-direct-trace-commuting-qutrit-20261205/manifest.json) accompany the source. These are analytic proofs and exact rational certificates with separately attributed reviews, not Lean/kernel verification, frozen coverage, official formal acceptance or an external publication-priority claim.

The direct global estimate $\|G-Y\|_1\le2\sqrt{-\log Z}$ remains open. So do the global physical coefficient-six question, sharp ordinary Petz constants, and the previously outstanding unrestricted retained-qubit and noncommuting-marginal questions. No unrelated outstanding item is retired by this append. No new proposition from the separate pending dual/entropy study is included. The direct trace counterexample, the quadratic local bound and the failure of a sufficient fidelity route are distinct conclusions.

## 追加锚（本行以下为增补区）

## 314. Direct trace comparison and the exact physical objects

This append develops the independently reviewed direct-Petz study after [Theory #413](https://github.com/the-omega-institute/trureturing-source-theories/pull/413). Its antecedents are Continuation I Theorem 42.1 and this volume §§301–306, read at `361600c5b803a42c295d7fc2e900b04fee6388ed`. The distinct commuting-qutrit obstruction in §§307–313 remains unchanged. Logarithms are natural, trace norm is unhalved, and tensor order is environment $E$ then retained system $R$. Write $k=\dim E$, $d=\dim R$, $V(L)=I_E\otimes L$, and $V^*=\operatorname{Tr}_E$.

For faithful densities $\sigma,P$, always use the actual $Q=V^*\sigma$ and the genuine ordinary Petz return

$$
Y=\sqrt\sigma\,V(Q^{-1/2}PQ^{-1/2})\sqrt\sigma.
$$

Every source in the physical fiber satisfies $V^*\rho=P$; for example $\rho=(I_E/k)\otimes P$. In the scalar-reference case $Q=I/d$, put

$$
B_{\rm ph}=V(\log(dP)),\quad \Omega=e^{\log\sigma+B_{\rm ph}},\quad
Z=\operatorname{Tr}\Omega,\quad G=\Omega/Z,\quad b=-\log Z.
$$

Then $0<Z\le1$, $\operatorname{Tr}Y=1$, and the true loss is

$$
\Delta=D(\rho\Vert\sigma)-D(P\Vert Q)=D(\rho\Vert G)+b.
$$

This identity uses the true marginal. Neither $G$ nor $Y$ is generally in the fiber. Theorem 42.1 covers all scalar-reference retained qubits and the scalar-reference qutrit targets with at most two eigenvalues. It does not cover general noncommuting $P,Q$: then $e^{\log P-\log Q}$ generally differs from $Q^{-1/2}PQ^{-1/2}$.

## 315. The stronger direct-trace behavior of the scalar witness

**Theorem 315.1 (Certified direct trace bound for the exact #413 data).** Use precisely $A,B,W=e^A,\epsilon=10^{-60}$ and the physical two-flag state of (301.1), (305.1). Thus $B=\operatorname{diag}(16,-16,4)$, $T=\operatorname{Tr}e^B$, $P=e^B/T$, and $\sigma=[\epsilon W\oplus(I-\epsilon W)]/3$. For these same normalized $G$ and ordinary $Y$,

$$
1-Z\ge\epsilon/2,\qquad \|G-Y\|_1\le2\cdot10^{18}\epsilon,\qquad
\frac{\|G-Y\|_1^2}{4(1-Z)}\le2\cdot10^{-24}<1.
$$

Proof. The [exact rational replay](../petz-direct-gibbs-trace-20261205/certify.py) uses $E_{160}(M)=\sum_{j=0}^{160}M^j/j!$ and certifies

$$
t:=\operatorname{Tr}e^Ae^B>8000000,\quad z:=\operatorname{Tr}e^{A+B}<32000,\quad T<9000000.
$$

The row norms of $A,B,A+B$ are at most $16,16,27$. The common exponential remainder is $r=2\,27^{161}/161!<10^{-50}$, since $27/162<1/2$. The exact polynomial trace bounds have unit margins: $\operatorname{Tr}(E_{160}(A)E_{160}(B))>8000001$, $\operatorname{Tr}E_{160}(A+B)<31999$, $\operatorname{Tr}E_{160}(B)<8999999$. Each exact or polynomial $A,B$ exponential has row norm below $3^{16}<10^8$, so product-trace error is at most $6\cdot10^8r<1$ and single-trace error at most $3r<1$. Hence $(t-z)/T>7/9$.

Set $h=\|\epsilon W\|\le10^8\epsilon=10^{-52}$, $M=I-\epsilon W$, $L=\log M$. Spectral calculus gives $\|L\|\le2h$, $\|L+\epsilon W\|\le h^2$, $\|\sqrt M-I\|\le h$, $\|\sqrt M\|\le1$. Twice-differentiated Duhamel, as in (304.6), bounds

$$
|\operatorname{Tr}e^{B+L}-T+\epsilon t|\le10^{11}h^2\le10^{27}\epsilon^2.
$$

The exact blocks are $\Omega=[\epsilon e^{A+B}\oplus e^{B+L}]/T$ and $Y=[\epsilon\sqrt W e^B\sqrt W\oplus\sqrt M e^B\sqrt M]/T$. Since $T>1$,
$1-Z\ge(7/9)\epsilon-10^{27}\epsilon^2\ge\epsilon/2$.
For $Y_0=0\oplus e^B/T$, Duhamel and $e^{17}<10^9$ give
$\|\Omega-Y_0\|_1\le32000\epsilon+6\cdot10^{17}\epsilon\le7\cdot10^{17}\epsilon$.
Also $\|G-\Omega\|_1=1-Z\le\|\Omega-Y_0\|_1$.
The rare $Y$ block has trace at most $10^8\epsilon$; expanding its main block gives displacement at most $6\cdot10^{16}\epsilon$. Thus $\|Y-Y_0\|_1\le7\cdot10^{16}\epsilon$, and the displayed trace bound follows. Squaring and dividing gives $2\cdot10^{36}\epsilon=2\cdot10^{-24}$. This is a coarse outward certificate, independent of floating-point entropy or singular-value evaluation. $\square$

**Proposition 315.2 (Every fixed dilute witness has vanishing direct-trace ratio).** Fix $W>0$ and Hermitian $B$ of size $d$, set $T=\operatorname{Tr}e^B$, $P=e^B/T$, $\sigma_\epsilon=[\epsilon W\oplus(I-\epsilon W)]/d$. If $[W,B]\ne0$, then for fixed constants $\kappa>0,L_0\ge0$,

$$
1-Z_\epsilon=\kappa\epsilon+O(\epsilon^2),\quad
\|G_\epsilon-Y_\epsilon\|_1=L_0\epsilon+O(\epsilon^2),\quad
\frac{\|G_\epsilon-Y_\epsilon\|_1^2}{4(1-Z_\epsilon)}\longrightarrow0.
$$

Proof. Write $O=e^{\log W+B}$, $U=\sqrt W e^B\sqrt W$, $z=\operatorname{Tr}O$, $t=\operatorname{Tr}U$. The exact blocks have the same form as above. Their main blocks expand as $e^B-\epsilon D\exp_B[W]+O(\epsilon^2)$ and $e^B-\epsilon\{W,e^B\}/2+O(\epsilon^2)$. Cyclicity gives $\operatorname{Tr}D\exp_B[W]=t$, so $\kappa=(t-z)/T>0$ by strict Golden–Thompson. The derivative of $G-Y$ has blocks $(O-U)/T$ and $[-D\exp_B[W]+\{W,e^B\}/2+\kappa e^B]/T$; take $L_0$ to be their trace-norm sum and use Lipschitz continuity of that norm. If $[W,B]=0$, $G=Y$ and $Z=1$ identically. No moving-$W,B$ assertion is made. $\square$

Thus the #413 overlap obstruction and this strict direct-trace upper coexist on exactly the same data; they are different comparisons.

## 316. Both entropy-deficit routes fail for faithful scalar-reference qubits

**Theorem 316.1 (Two flags and an explicit rational parameter).** For $j=\pm1$ let

$$
S_j=\begin{pmatrix}1/4&j3/20\\j3/20&1/4\end{pmatrix},\quad
\sigma=S_+\oplus S_-,\quad P_t=\operatorname{diag}(1-t,t),\quad 0<t<1/2.
$$

The reference is faithful with actual $Q=I/2$, and $\rho_t=(P_t/2)\oplus(P_t/2)$ is a faithful source with actual marginal $P_t$. Nevertheless, as $t\downarrow0$,

$$
Z_t\to4/5,\qquad D(G_t\Vert Y_t)\to\infty,\qquad D(Y_t\Vert G_t)\to\infty.
$$

At the exact $t=2^{-100}$, $0<b_t<\log2$ while $D(G_t\Vert Y_t)\ge4\log2$ and $D(Y_t\Vert G_t)\ge7\log2$. Thus neither entropy is bounded by any universal finite multiple of $b$, even though this entire qubit family satisfies $\|G-Y\|_1^2\le4(1-Z)$ by Theorem 42.1.

Proof. The block eigenvalues are $2/5,1/10$ and $S_++S_-=I/2$. With Pauli matrices $X,Z_p$, set $h=\log2$, $z=\tfrac12\log((1-t)/t)$, $r=\sqrt{z^2+h^2}$, $\alpha=-\log5+\log2+\tfrac12\log(t(1-t))$. Direct spectral calculus gives

$$
\log S_j=-\log5\,I+jhX,\quad \sqrt{S_j}=(3I+jX)/(2\sqrt{10}),
$$

$$
(G_t)_j=\tfrac14[I+\tanh(r)(jhX+zZ_p)/r],\quad
(Y_t)_j=\tfrac1{20}\begin{pmatrix}9-8t&j3\\j3&1+8t\end{pmatrix},\quad
Z_t=4e^\alpha\cosh r.
$$

Since $r-z\to0$ and $\alpha+z=\log((2/5)(1-t))$, the limits are $G_j\to|0\rangle\langle0|/2$ and $Y_j\to\left(\begin{smallmatrix}9&j3\\j3&1\end{smallmatrix}\right)/20$. On each flag project onto $(-1,j3)/\sqrt{10}$, the kernel of limiting $Y_j$. The total binary probabilities are

$$
q_t=16t/25\le t,\qquad
p_t=\tfrac12[1-\tanh(r)(3h+4z)/(5r)]\ge1/20\quad(z\ge6h).
$$

Binary data processing and binary entropy at most $\log2$ imply
$D(G_t\Vert Y_t)\ge(1/20)\log(1/t)-\log2$.
For the reverse direction use the exact $\log G=\log\sigma+B_{\rm ph}-\log Z$. The retained low-level probability of $Y$ is $(1+8t)/10\ge1/10$, whence $-\operatorname{Tr}YB_{\rm ph}\ge-\log2+(1/10)\log(1/t)$. Also $\operatorname{Tr}Y\log Y\ge-\log4$, $-\operatorname{Tr}Y\log\sigma\ge\log(5/2)$ and $Z\ge(4/5)(1-t)\ge2/5$. Therefore

$$
D(Y_t\Vert G_t)\ge(1/10)\log(1/t)-3\log2.
$$

These bounds prove both divergences. At $t=2^{-100}$, $z\ge(99/2)h>6h$, giving the claimed $4\log2,7\log2$ lower bounds. The explicit $Z$ lower bound is greater than $1/2$, while strict Golden–Thompson gives $Z<1$. The rational replay checks the exact parameter inequalities; no numerical entropy evaluation is needed. Finally the limiting difference blocks are $\left(\begin{smallmatrix}1&-j3\\-j3&-1\end{smallmatrix}\right)/20$, so $\|G-Y\|_1^2\to2/5$ and its ratio to $4(1-Z)$ tends to $1/2$. $\square$

**Corollary 316.2 (Three distinct faithful qutrit likelihoods).** On each flag set $S_j^{(3)}=(2S_j/3)\oplus(1/6)$ and $P_t^{(3)}=\operatorname{diag}(2(1-t)/3,2t/3,1/3)$. The exact reference marginal is $I_3/3$; a product source realizes this faithful target. Both entropy ratios to $-\log Z_3$ are unbounded, and both coefficient-two routes fail already at $t=2^{-100}$.

Proof. Group both flags by retained invariant subspace and let $T_3$ be the normalized third-coordinate state. The correct weights, explicitly clarifying the third-block wording in the study, are

$$
Z_3=(2/3)Z_2+1/3\to13/15,\quad
Y_3=(2/3)Y_2\oplus(1/3)T_3,\quad
G_3=\beta G_2\oplus(1-\beta)T_3,\quad
\beta=2Z_2/(2Z_2+1)\to8/13.
$$

Entropy splits into a nonnegative binary term plus $\beta D(G_2\Vert Y_2)$ or $(2/3)D(Y_2\Vert G_2)$. At the explicit parameter $\beta>1/2$, $Z_3>2/3$, so both exceed $2\log(3/2)>2b_3$. The target has three distinct eigenvalues. This still is not a trace-distance obstruction: block fidelity and the qubit theorem give $F(G_3,Y_3)=[(2/3)\sqrt{Z_2}F(G_2,Y_2)+1/3]/\sqrt{Z_3}\ge\sqrt{Z_3}$. $\square$

## 317. Sharp tracial-target comparator tangent and its physical upper

**Theorem 317.1 (Exact attained comparator coefficient).** Fix any faithful $\sigma$ in finite dimension with actual $Q=I/d$, and any fixed Hermitian $H$. Set $P_t=e^{tH}/\operatorname{Tr}e^{tH}$ and use the physical objects of §314. For noncommuting $[\sigma,V(H)]\ne0$, the tangent limit exists and

$$
\lim_{t\to0}\frac{\|G_t-Y_t\|_1^2}{1-Z_t}\le L_*:=\max_{x>0}
\frac{2(\sinh(x)/x-1)^2}{\cosh(x)(\cosh(x)-\sinh(x)/x)}<\frac13.
$$

The dimension-independent constant $L_*$ is exact and attained as a tangent limit by a fixed faithful two-flag retained qubit reference.

Proof. Center $H$ so $\operatorname{Tr}H=0$, write $K=V(H)$, and diagonalize $\sigma$ with eigenvalues $s_i>0$. Put $A_{ij}=(s_i+s_j)/2$, $g_{ij}=\sqrt{s_is_j}$ and $L_{ij}=(s_i-s_j)/(\log s_i-\log s_j)$, continued to $s_i$ at equality. Duhamel differentiation and the actual marginal identity give

$$
E=(G-Y)'_0,\quad E_{ij}=(L_{ij}-g_{ij})K_{ij},\qquad
1-Z_t=t^2q+O(t^3),\quad q=\sum_{i<j}(A_{ij}-L_{ij})|K_{ij}|^2.
$$

Indeed $\operatorname{Tr}\sigma K=0$ and $\operatorname{Tr}\sigma K^2=\operatorname{Tr}H^2/d$ cancel the target normalizer terms. Equal eigenvalues contribute zero; $q>0$ exactly in the noncommuting case. For $\mathcal A_\sigma(T)=(\sigma T+T\sigma)/2$, weighted Cauchy–Schwarz against $S=\operatorname{sign}E$ gives

$$
\|E\|_1^2\le\operatorname{Tr}E\mathcal A_\sigma^{-1}(E)
=\sum_{i<j}\frac{2(L_{ij}-g_{ij})^2}{A_{ij}}|K_{ij}|^2,
$$

because $\operatorname{Tr}\sigma S^2\le1$. This includes all environment coherences. For an unequal pair write $s_i=ge^x,s_j=ge^{-x}$, up to interchange. Then $A=g\cosh x$, $L=g\sinh(x)/x$, and $2(L-g)^2/[A(A-L)]$ is exactly the function $f(x)$ displayed above. Summandwise comparison proves $\|E\|_1^2\le L_*q$.
The even power series give $g<L\le(A+2g)/3<A$, hence $f(x)\le(A-g)/(3A)<1/3$. Moreover $f(x)=x^2/6+O(x^4)$ at zero and $f(x)\sim2/x^2$ at infinity. Its positivity and continuity therefore force a maximum at a finite positive point, proving the strict maximum bound.

For each fixed finite $x>0$, use

$$
S_+=\frac{\operatorname{diag}(e^x,e^{-x})}{4\cosh x},\quad
S_-=\frac{\operatorname{diag}(e^{-x},e^x)}{4\cosh x},\quad
\sigma=S_+\oplus S_-,\quad H=X.
$$

This reference is faithful with actual $Q=I/2$. The exact target $P_t=(I+\tanh(t)X)/2$ is realized by $(P_t/2)\oplus(P_t/2)$. Both contributing spectral pairs have $A=1/4$, $g=1/(4\cosh x)$, $L=\tanh(x)/(4x)$, giving $\|E\|_1=4(L-g)$, $q=2(A-L)$ and $\|E\|_1^2/q=f(x)$. Choose a finite maximizer of $f$ and keep that faithful reference fixed while $t\to0$. For an additional exact check, with $r=\sqrt{x^2+t^2}$ the blocks are

$$
Z_t=\frac{\cosh r}{\cosh x\cosh t},\quad
(G_t)_j=\tfrac14[I+(\tanh r/r)(jxZ_p+tX)],\quad
(Y_t)_j=\tfrac14[I+j\tanh(x)Z_p+\operatorname{sech}(x)\tanh(t)X].
$$

Thus the attained limit concerns the comparator: $V^*G_t=[I+(t\tanh(r)/r)X]/2\ne P_t$ for $x>0,t\ne0$. If $[\sigma,K]=0$, $G_t=Y_t$, $Z_t=1$ exactly and no $0/0$ ratio is asserted. $\square$

**Corollary 317.2 (Upper over the entire true source fiber).** For every fixed faithful reference and fixed direction in Theorem 317.1,

$$
\sup_{\substack{V^*\rho=P_t\\\Delta>0}}
\frac{\|\rho-Y_t\|_1^2}{\Delta}\le2+L_*+o(1)\qquad(t\to0).
$$

The error depends only on the fixed $\sigma,H,t$, uniformly over all sources in the fiber, including singular sources. This is an upper bound; comparator sharpness does not establish sharpness of this physical score coefficient.

Proof. In the noncommuting case $q>0$, so Theorem 317.1 gives $\|G_t-Y_t\|_1^2\le(L_*+o(1))(1-Z_t)\le(L_*+o(1))b_t$. For every actual source put $a=D(\rho\Vert G_t)$; Pinsker and the triangle inequality give $\|\rho-Y_t\|_1\le\sqrt{2a}+\sqrt{(L_*+o(1))b_t}$. Scalar Cauchy–Schwarz bounds its square by $(2+L_*+o(1))(a+b_t)$. In the commuting case $G_t=Y_t$, $b_t=0$, and Pinsker gives coefficient two exactly. All constants are independent of $\rho$. No remainder uniform over varying references, dimensions, or directions is claimed. $\square$

## 318. Exact fixed-marginal score dual and a genuine feasibility certificate

**Theorem 318.1 (Physical-fiber equivalence without commuting outputs).** Fix faithful $\sigma,P$, their actual $Q=V^*\sigma$, and the ordinary $Y$ from §314, without assuming $[P,Q]=0$. For Hermitian contraction $H$ and real $u$ put

$$
M(u,H)=\inf_{L=L^*}\{\log\operatorname{Tr}e^{\log\sigma+uH+V(L)}-\operatorname{Tr}PL\}
-u\operatorname{Tr}HY+D(P\Vert Q).
$$

For $c>0$, $\|\rho-Y\|_1^2\le c\Delta$ for every $V^*\rho=P$ if and only if $M(u,H)\le cu^2/4$ for every real $u$ and Hermitian contraction $H$. Equivalently it suffices to test $u\ge0$ and $H=2\Pi-I$ for all orthogonal joint projectors $\Pi$.

Proof. Gauge-fix $\operatorname{Tr}L=0$. With $A=\log\sigma+uH$, the inner objective is bounded below by $\lambda_{\max}(L)-\operatorname{Tr}PL-\|A\|$. For $p_{\min}=\lambda_{\min}(P)>0$ the first two terms are at least $p_{\min}d\lambda_{\max}(L)$, which grows linearly in $\|L\|$ on this traceless space for $d>1$. Thus a minimizer exists ($d=1$ has no nontrivial field). The log-partition Hessian is strictly positive on nonscalar lifted fields at a faithful Gibbs state, so the minimizer is unique modulo scalars. Stationarity gives the exactly feasible state

$$
\tau_u=\frac{e^{\log\sigma+uH+V(L(u))}}{\operatorname{Tr}e^{\log\sigma+uH+V(L(u))}},\qquad V^*\tau_u=P.
$$

For any feasible $\rho$, trace expansion shows that the trial inner objective minus $u\operatorname{Tr}H\rho-D(\rho\Vert\sigma)$ equals $D(\rho\Vert\rho_L)\ge0$. At the minimizing feasible Gibbs state it vanishes. Consequently

$$
M(u,H)=\sup_{V^*\rho=P}\{u\operatorname{Tr}H(\rho-Y)-\Delta\}.
$$

Trace-norm duality and $x^2/c=\sup_{u\in\mathbb R}(ux-cu^2/4)$ give the stated equivalence by exchanging suprema. Symmetry allows $u\ge0$. For fixed $u$, $M$ is continuous convex in $H$, so its maximum over Hermitian contractions occurs at an extreme Hermitian unitary $2\Pi-I$. These projectors form a continuum, not a finite preferred-basis list. Singular sources are included by continuity against faithful $\sigma$. $\square$

**Proposition 318.2 (Explicit residual correction and rigorous two-sided bracket).** For any finite trial $L$, let $\rho_L$ be its normalized Gibbs state, $q_L=V^*\rho_L$, $\delta=P-q_L$ and

$$
\widehat\rho_L=\rho_L+(I_E/k)\otimes\delta.
$$

If $\|\delta\|_{\rm op}/k<\lambda_{\min}(\rho_L)$, this is an actual faithful density with exact marginal $P$. If $M_L$ is the trial expression defining $M$, then

$$
M_L-\eta\le M(u,H)\le M_L,\qquad
\eta=\log\left(1+\frac{\|\delta\|_{\rm HS}^2}{k\lambda_{\min}(\rho_L)}\right).
$$

Proof. The correction has zero trace and exactly the missing marginal; Weyl's inequality proves strict positivity. The trial-dual minus this feasible primal objective is $D(\widehat\rho_L\Vert\rho_L)$. For faithful $\rho$ and any state $\tau$, Jensen with weights $\tau_i|\langle i_\tau,j_\rho\rangle|^2$ and variable $\tau_i/\rho_j$ gives $D(\tau\Vert\rho)\le\log\operatorname{Tr}\tau^2\rho^{-1}$. With $E=\tau-\rho$ traceless the last trace is $1+\operatorname{Tr}E^2\rho^{-1}\le1+\|E\|_{\rm HS}^2/\lambda_{\min}(\rho)$; here $\|E\|_{\rm HS}^2=\|\delta\|_{\rm HS}^2/k$. Weak duality proves both bounds. Thus an outward-certified $M_L-\eta>cu^2/4$ supplies the explicit true-marginal counterexample $\widehat\rho_L$, while $M_L\le cu^2/4$ certifies only that particular $u,H$. This theorem is a feasibility certificate recipe, not a reported numerical strict violation; an optimizer residual is never treated as zero. $\square$

## 319. Conditional BKM curvature and the compact exact test

**Theorem 319.1 (The retained-field Schur complement).** In Theorem 318.1, define the real symmetric centered Gibbs covariance

$$
\mathcal C_\tau(X,W)=\operatorname{Re}\int_0^1\operatorname{Tr}\tau^a(X-\operatorname{Tr}(\tau X)I)\tau^{1-a}(W-\operatorname{Tr}(\tau W)I)\,da.
$$

The minimizing traceless field $L(u)$ and its feasible state $\tau_u$ are real analytic at every finite real $u$, and

$$
M'(u,H)=\operatorname{Tr}H(\tau_u-Y),\qquad
M''(u,H)=\min_{K=K^*}\mathcal C_{\tau_u}(H+V(K),H+V(K)).
$$

If $\delta(H)=\inf_{K=K^*}\|H+V(K)\|_{\rm op}$, then $0\le M''\le\delta(H)^2\le1$ for contractions. Put $\ell=\min_{V^*\rho=P}D(\rho\Vert\sigma)-D(P\Vert Q)\ge0$ and $m=\operatorname{Tr}H(\tau_0-Y)$. For $u\ge0$,

$$
M(u,H)-cu^2/4\le-\ell+um-(c-2\delta(H)^2)u^2/4.
$$

Proof. Duhamel identifies $\mathcal C$ as the finite log-partition Hessian, positive definite modulo scalars. Its retained restriction is invertible on traceless fields. The analytic implicit function theorem applied to $V^*\tau_u=P$, patched by uniqueness, gives the analyticity at finite $u$. Differentiation of this constraint gives $\mathcal C_{\tau_u}(H+V(L'),V(K))=0$ for every $K$. The envelope derivative then yields $M''=\mathcal C(H,H+V(L'))=\mathcal C(H+V(L'),H+V(L'))$, the stated orthogonal residual or Schur complement. In an eigenbasis logarithmic mean at most arithmetic mean gives $\mathcal C_\tau(X,X)\le\operatorname{Var}_\tau(X)\le\|X\|_{\rm op}^2$. Minimize over retained fields (including scalars) to obtain the curvature bound. Integrate twice from $M(0,H)=-\ell$, $M'(0,H)=m$. $\square$

For $c>2$, a sufficient fixed-fiber certificate is $m_+^2\le(c-2\delta(H)^2)\ell$ for every extreme $H=2\Pi-I$. It is not equivalent to the exact dual test. The simpler sufficient condition $\|\tau_0-Y\|_1^2\le(c-2)\ell$ also follows from exact constrained Gibbs Pythagoras, $\Delta=D(\rho\Vert\tau_0)+\ell$, Pinsker and scalar Cauchy–Schwarz. At $c=6$ this simpler coefficient-four shortcut is already false for unrestricted retained qubits: [Continuation I, Theorem 77.1](https://github.com/the-omega-institute/trureturing-source-theories/blob/361600c5b803a42c295d7fc2e900b04fee6388ed/docs/develop/theory/ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_I.md#77-exact-fixed-vector-coefficient-in-the-retained-hierarchy) already gives matched-state ratios approaching six; the [study, §5c](../petz-direct-gibbs-trace-20261205/proof.txt) recalls the simpler hierarchical value $26/5>4$. This fact does not refute the conditional-curvature criterion or a scalar-reference qutrit comparator bound.

Data processing and $\|\rho-Y\|_1\le2$ give $M(u,H)\le2u$ for $u\ge0$. Hence $M\le cu^2/4$ automatically for $u\ge8/c$. The exact test therefore reduces, at each fixed faithful $\sigma,P$, to $0\le u\le8/c$ (to $[0,4/3]$ at $c=6$), the compact union of projector Grassmannians, and an inner convex minimization in $d^2-1$ real coordinates. It does not compactify all faithful references away from singular boundaries, nor replace the required global inequality by finite sampling.

## 320. Provenance and the remaining global boundary

The [study](../petz-direct-gibbs-trace-20261205/proof.txt), [unchanged rational replay](../petz-direct-gibbs-trace-20261205/certify.py), [independent mathematical audit](../petz-direct-gibbs-trace-20261205/independent-audit.txt), [sharp tangent derivation](../petz-direct-gibbs-trace-20261205/sharp-tracial-target-tangent.txt), [independent sharpness audit](../petz-direct-gibbs-trace-20261205/sharp-review-audit.txt), [true-fiber transfer](../petz-direct-gibbs-trace-20261205/sharp-tangent-physical-transfer.txt), and [conditional-curvature derivation](../petz-direct-gibbs-trace-20261205/conditional-dual-curvature.txt) preserve their separate attribution. Replay is `python3 certify.py` with standard Python exact `Fraction` arithmetic. The publishing agent reran the unchanged certificate; its [output](../petz-direct-gibbs-trace-20261205/certificate-output.txt) is included. The first audit approves the substantive lemmas with the third-subspace weighting clarification made explicitly in Corollary 316.2; the separate sharpness audit approves the exact maximum and fixed faithful attainment. These are repo-derived analytic results and exact rational checks, with no claim of external priority, Lean verification, frozen coverage, or certified numerical score violation. Exploratory solver scripts are not proof evidence and are not included.

The [Requests registration](https://github.com/the-omega-institute/trureturing-requests/issues/1363#issuecomment-7417703714) concerns this direct study. Fixed dilution and fixed-reference tracial tangents exclude those particular counterexample mechanisms, while the entropy obstruction rules out both universal entropy-deficit shortcuts. The sharp comparator coefficient and the entire-fiber local upper are different conclusions. The global direct log-deficit estimate, the scalar-reference three-level direct comparison, and the unrestricted global ordinary Petz constants $C(2),C(3)$ remain open. In particular a comparator failure need not violate the physical score; the exact dual retains the true marginal, negative baseline and genuinely ordinary return even for noncommuting $P,Q$.

## 追加锚（本行以下为增补区）

## 321. The same-source scalar-reference equivalence

This increment uses natural logarithms and the full, unhalved trace norm. All spaces are finite dimensional. The channel throughout §§321–326 is the unchanged physical partial trace $\Phi=\operatorname{Tr}_E$, with adjoint $V(X)=I_E\otimes X$. Let $\sigma$ be a joint density, let $Q=\Phi(\sigma)$ be its actual marginal, and restrict the retained space to $R=\operatorname{supp}Q$, of dimension $d$. The working joint space is $\mathcal H=E\otimes R$. A source means every density $\rho$ with $\operatorname{supp}\rho\subseteq\operatorname{supp}\sigma$, and $P=\Phi(\rho)$ always denotes its actual marginal. In particular, finite loss means the ordinary finite-relative-entropy domain, never a subtraction of infinities. Put

$$
\Delta_\sigma(\rho)=D(\rho\Vert\sigma)-D(P\Vert Q),\qquad
Y_\sigma(P)=\sqrt\sigma\,V(Q^{-1/2}P Q^{-1/2})\sqrt\sigma.
$$

These conventions allow singular $\sigma,\rho,P$. Positivity places $\sigma$ in the retained corner, and relative support places every allowed $\rho$ there too. Removing the unused corner changes neither the source, channel action, entropy nor trace norm. The reference-centralizer hypothesis below concerns the joint reference, not commutation of $P,Q$.

**Theorem 321.1 (Exact physical loss and return equivalence).** Suppose $[\sigma,V(Q)]=0$. Define

$$
T=V(Q^{-1/2})\sigma V(Q^{-1/2}),\qquad \sigma_{\mathrm{flat}}=T/d.
$$

Then $\sigma_{\mathrm{flat}}$ is a density with actual retained marginal $I_R/d$, and has exactly the same joint support as $\sigma$. For every source in the domain above, keeping that very $\rho$, its actual $P$, and the same partial trace, one has

$$
Y_{\sigma_{\mathrm{flat}}}(P)=Y_\sigma(P),\qquad
\Delta_{\sigma_{\mathrm{flat}}}(\rho)=\Delta_\sigma(\rho).
$$

Consequently the entire fixed-$P$ feasible source set, its errors and losses, and its score function $\|\rho-Y\|_1^2/\Delta$ wherever $\Delta>0$ are identical. Zero loss is preserved as well. There is no commutation assumption on $P,Q$ and no lower spectral floor.

Proof. The invertible multiplier $V(Q^{-1/2})$ commutes with $\sigma$. Thus $T=\sigma V(Q^{-1})$, $\operatorname{Tr}_E T=I_R$, and $T$ has the same support $S$ as $\sigma$. In particular $\operatorname{Tr}T=d$ and

$$
\sqrt{\sigma_{\mathrm{flat}}}=d^{-1/2}\sqrt\sigma V(Q^{-1/2}),\qquad
\log(\sigma_{\mathrm{flat}}|_S)=\log(\sigma|_S)-V(\log Q)|_S-(\log d)I_S.
$$

Here $S$ reduces $V(\log Q)$; all reference logarithms in this formula are on $S$. The scalar marginal gives

$$
\begin{aligned}
Y_{\sigma_{\mathrm{flat}}}(P)
 &=d\sqrt{\sigma_{\mathrm{flat}}}V(P)\sqrt{\sigma_{\mathrm{flat}}}
 =\sqrt\sigma V(Q^{-1/2}P Q^{-1/2})\sqrt\sigma,\\
D(\rho\Vert\sigma_{\mathrm{flat}})
 &=D(\rho\Vert\sigma)+\operatorname{Tr}P\log Q+\log d,\\
D(P\Vert I_R/d)&=D(P\Vert Q)+\operatorname{Tr}P\log Q+\log d.
\end{aligned}
$$

Subtract the last two identities. No factor of $P$ was commuted past $Q$. Both returns have trace one by the exact actual marginal normalization. Equal joint supports give equal feasible sets, including for singular sources, proving all assertions.

**Proposition 321.2 (The faithful Gibbs problem is identical too).** If $\sigma$ and $P$ are faithful on their working spaces, define

$$
F_\sigma(P)=\exp\!\bigl(\log\sigma+V(\log P-\log Q)\bigr),\quad
Z_\sigma(P)=\operatorname{Tr}F_\sigma(P),\quad G_\sigma(P)=F_\sigma(P)/Z_\sigma(P).
$$

Under Theorem 321.1 these three objects agree exactly with those for $\sigma_{\mathrm{flat}}$. In particular every actual source of marginal $P$ has the same exact Gibbs budget

$$
\Delta_\sigma(\rho)=D(\rho\Vert G_\sigma(P))-\log Z_\sigma(P).
$$

Proof. Since $\log(I_R/d)=-(\log d)I_R$, the two lifted logarithmic shifts cancel the reference change exactly. Adjointness gives $\operatorname{Tr}\rho V(\log P-\log Q)=D(P\Vert Q)$; expansion of $\log G$ proves the identity. This is an actual-source identity: $G$ need not itself have marginal $P$. For singular $\sigma$ and faithful $P$, the same exponent equality holds after compression to the common support $S$. No finite logarithm on a reference kernel is asserted. The return and loss equivalence of Theorem 321.1 already holds directly for singular $P$, without requiring any Gibbs logarithm there.

## 322. The faithful converse with every-source quantifiers

**Theorem 322.1 (Necessity and uniqueness of faithful flattening).** Fix a faithful density $\sigma$ on $E\otimes R$, its actual $Q=\operatorname{Tr}_E\sigma$, and $d=\dim R$. There exists a faithful normalized reference $\tau$ on the same joint space with actual marginal $I_R/d$ such that

$$
D(\rho\Vert\tau)-D(\operatorname{Tr}_E\rho\Vert I_R/d)
=D(\rho\Vert\sigma)-D(\operatorname{Tr}_E\rho\Vert Q)
\quad\hbox{for every joint density }\rho
$$

if and only if $[\sigma,V(Q)]=0$. When it exists it is uniquely $\tau=\sigma_{\mathrm{flat}}$ of Theorem 321.1 and preserves every ordinary return too.

Proof. Subtracting the two loss formulas yields $\operatorname{Tr}\rho K=0$ for every density, where

$$
K=\log\tau-\log\sigma+V(\log Q)+(\log d)I.
$$

Testing every pure state gives $K=0$ exactly. Hence necessarily

$$
\tau=d^{-1}\exp(\log\sigma-V(\log Q)),\qquad
\operatorname{Tr}\exp(\log\sigma-V(\log Q))=d.
$$

But $\operatorname{Tr}e^{\log\sigma}e^{-V(\log Q)}=\operatorname{Tr}\sigma V(Q^{-1})=\operatorname{Tr}Q Q^{-1}=d$. Thus Golden–Thompson is saturated. Its equality criterion for finite Hermitian matrices forces $[\log\sigma,V(\log Q)]=0$, equivalently $[\sigma,V(Q)]=0$ by functional calculus. The forced expression then becomes $\sigma V(Q^{-1})/d$. Theorem 321.1 proves sufficiency and return preservation.

The quantifiers are essential: both references are faithful, the source space and channel stay fixed, and loss equality holds for every source. This argument supplies no converse for a single source or a single fixed-marginal fiber, for singular references, for a changed channel, or for a source-dependent transformation.

## 323. Transfer of the reviewed tracial-binary bounds

The established tracial antecedent is *Finite ordinary Petz recovery for a tracial binary output*, from the study `petz-rank-two-interior-stationarity-20261122/tracial-output-finite-sharp`. Its original proof, exact rational certificate and prior independent review are reproduced in [the accompanying antecedent package](../petz-reference-centralizer-20261205/tracial-proof.txt). The package's [verify.py](../petz-reference-centralizer-20261205/verify.py) runs with `python3 -I -B docs/develop/petz-reference-centralizer-20261205/verify.py`. The scalar replay supports the analytic proof; it does not replace its operator and support arguments.

**Lemma 323.1 (Credited tracial supplier).** For every finite CPTP map $\Psi$, every reference density $\omega$ whose actual output is $I_2/2$ on its exact rank-two support, and every density $\theta$ supported in $\omega$, let $e=\|\theta-\mathcal R_{\omega,\Psi}(\Psi\theta)\|_1$ and $\delta=D(\theta\Vert\omega)-D(\Psi\theta\Vert\Psi\omega)$. Then

$$
e^2\le\frac{97}{20}\delta,\qquad e\le2\sqrt{\frac9{10}\delta}+2\delta.
$$

These are upper bounds, not assertions of sharp constants. The source output need not have rank two and neither input need be faithful.

Proof and certificate provenance. The reproduced tracial proof, §§1,3–6, reduces by output dephasing and isometric two-outcome POVM dilation to projective readout, keeping the actual loss and ordinary return. Its exact entropy Gram is

$$
\delta=\sum_{r,c}\boldsymbol\delta_{rc}^{*}L\boldsymbol\delta_{rc},\quad
L(a,c)=(1+\sqrt a)(1+\sqrt c)\int_0^\infty\frac{t\,dt}{(1+t)(a+t)(c+t)}.
$$

The source/reference spectral ratio is $x^2=\nu/\mu$ and the two likelihoods obey $h_0+h_1=2$. The pointwise dual bound is

$$
|\delta_0+\delta_1|^2\le(12/25+21x^2/50)\boldsymbol\delta^*L\boldsymbol\delta.
$$

The two physical moments of the norming contraction are at most one. The proof therefore obtains $U^2\le(9/10)\delta$, $w^2\le2\delta$, and $e\le2U+w^2$, giving the second inequality. For bias $|b|\le993/1000$ it has $w^2\le(50/33)\delta$ and $e\le U+w$, which yield $e^2<(97/20)\delta$ when $\delta>0$. For the remaining bias range the likelihood estimate gives

$$
\frac{e^2}{\delta}\le4+\frac4{1+r(\sqrt h)}\le\frac{97}{20},\qquad
r(u)=\frac{2(u-1-\log u)}{(u-1)^2},\quad h=\min(h_0,h_1).
$$

The full dual witness, Gram cancellation, Jensen step and rational cutoff inequalities are in the reproduced proof and certificate, not an appeal to numerical experimentation. Section 6's common faithful mixture keeps the reference output exactly $I_2/2$ and extends to all supported inputs by joint convexity, lower semicontinuity and square-root continuity. At zero loss $w=0$ and $e=0$, so no quotient or strict inequality is needed. The incidental rank-three statement at $b=-1$ in the original illustrative family is used only for $|\ell t|<v$; at its positivity endpoint the source has rank two. These qualifications preserve the original antecedent bytes while making its precise use explicit.

**Theorem 323.2 (Same-source rank-two centralizer transfer).** For every finite environment, every joint reference $\sigma$ with actual retained rank $\operatorname{rank}Q=2$ and $[\sigma,V(Q)]=0$, and every supported physical source $\rho$, set $e=\|\rho-Y_\sigma(P)\|_1$ and $\Delta=\Delta_\sigma(\rho)$. Then

$$
e^2\le\frac{97}{20}\Delta,\qquad e\le2\sqrt{\frac9{10}\Delta}+2\Delta.
$$

The bounds allow singular references, sources and actual source marginals; arbitrary noncommutation of $P,Q$; arbitrary finite input rank; and arbitrarily small positive eigenvalues of $Q$. No spectral restriction on $T$ is needed.

Proof. Theorem 321.1 gives a physical density $\sigma_{\mathrm{flat}}$ with actual marginal $I_2/2$, the same joint support, and exactly the same return and loss for the original source and unchanged CPTP partial trace. Apply Lemma 323.1 to those very data and substitute the two exact identities. There is no filtering of the source and no replacement of its marginal.

**Corollary 323.3 (Uniform low-loss upper and reference geometry).** Over the whole class in Theorem 323.2,

$$
\limsup_{\epsilon\downarrow0}\ \sup_{0<\Delta\le\epsilon}\frac{e^2}{\Delta}\le\frac{18}{5}.
$$

In particular any physical rank-two sequence with defined scores tending to six or a larger value is eventually outside this exact reference-centralizer class.

Proof. The second bound gives $e^2/\Delta\le(2\sqrt{9/10}+2\sqrt\Delta)^2$, uniformly in all dimensions and spectra. Take the indicated supremum and limit. The first bound is $97/20<6$, proving the sequence assertion. This gives no quantitative commutator lower bound and does not exclude noncentralizer references approaching the class. The restrictions concern the joint reference, not merely the pair $P,Q$.

## 324. Two spectral values in any retained dimension

**Corollary 324.1 (Conditional-amplitude two-value bound).** Under the physical conventions of §321 and $[\sigma,V(Q)]=0$, suppose either the actual $P$ or $T=V(Q^{-1/2})\sigma V(Q^{-1/2})$ has at most two distinct spectral values on its entire working space, counting zero if present. Then every such source satisfies

$$
\|\rho-Y_\sigma(P)\|_1^2\le6\Delta_\sigma(\rho).
$$

This holds in any finite retained dimension. It concerns values on $R$ for $P$, and on $E\otimes R$ for $T$; two positive values plus an additional zero is not the stated hypothesis.

Proof. First let $\sigma,P$ be faithful. The conditional cancellation gives, with $A=\log T$, $B=V(\log P)$,

$$
Y=e^{A/2}e^B e^{A/2},\qquad F=e^{A+B},\qquad Z=\operatorname{Tr}F\le\operatorname{Tr}T V(P)=1.
$$

For $G=F/Z$, adjointness gives exactly $\Delta=D(\rho\Vert G)-\log Z$. The two-Hermitian-matrix proof inside Continuation I, Theorem 42.1, yields

$$
\|e^{(A+B)/2}e^{A/2}e^{B/2}\|_1\ge\operatorname{Tr}e^{A+B}=Z
$$

whenever either $A$ or $B$ has at most two eigenvalues. This reuses that theorem's matrix argument, not its physical statement with commuting-output hypotheses removed. Explicitly its projection interpolation has two vanishing conditional moments and a concave-secant remainder; exchanging $A,B$ and conjugating the trace treats the other alternative. The product times its adjoint is $Y$, so its trace norm is root fidelity $F_{\rm root}(F,Y)$. Hence $F_{\rm root}(G,Y)\ge\sqrt Z$. Put $a=D(\rho\Vert G)$ and $b=-\log Z$. Pinsker, Fuchs–van de Graaf and the triangle inequality give the stronger intermediate estimate

$$
\|\rho-Y\|_1\le\sqrt{2a}+2\sqrt{1-Z}\le\sqrt{2a}+2\sqrt b,\qquad
(\sqrt{2a}+2\sqrt b)^2\le6(a+b)=6\Delta.
$$

For singular data keep $Q$ exact and first use $\sigma_\eta=(1-\eta)\sigma+\eta(I_E/d_E\otimes Q)$, $\eta>0$. This is faithful on $\mathcal H$, still centralizes $V(Q)$, and has $T_\eta=(1-\eta)T+\eta I_{\mathcal H}/d_E$, preserving the $T$ alternative. At fixed $\eta$ replace the source temporarily by $\rho_\delta=(1-\delta)\rho+\delta I_{\mathcal H}/(d_Ed)$. Its actual $P_\delta=(1-\delta)P+\delta I_R/d$ preserves the $P$ alternative. Under the $T$ alternative no spectral condition on $P_\delta$ is required. First let $\delta\downarrow0$: entropy is continuous against the fixed faithful references and the return is affine in $P_\delta$. Then let $\eta\downarrow0$. The reference mixture commutes with $\sigma$; in their common eigenbasis the source has zero weights on $\ker\sigma$, so the input relative entropy converges. $Q$ stays fixed and square-root continuity gives convergence of the return. The final source is the original $\rho$. The approximating reference generally has larger support; only the final reference has its original support.

Retained rank at most two ensures the $P$ alternative, but in exact rank two Theorem 323.2 supplies the stronger bound. For a concrete noncommuting pair take $\sigma=\operatorname{diag}(4,1,2,3)/10$ on two qubits in environment-first order. Then $Q=\operatorname{diag}(3/5,2/5)$, while $\rho=I_E/2\otimes P$ with $P=\left(\begin{smallmatrix}1/2&1/4\\1/4&1/2\end{smallmatrix}\right)$ has $[P,Q]\ne0$. This faithful physical example belongs to the centralizer class even though $T$ has four distinct values.

## 325. The faithful tridiagonal extension

**Corollary 325.1 (Exact common-block hypothesis).** Suppose $\sigma$ is faithful on $E\otimes R$, its actual $Q=\operatorname{Tr}_E\sigma$ satisfies $[\sigma,V(Q)]=0$, and the actual source marginal $P$ is faithful on $R$. Let $A=\log T$, $B=V(\log P)$. Assume there is an orthogonal common reducing decomposition for these two matrices and, on each block, an ordered eigenbasis of $A$ in which $B$ is Hermitian tridiagonal. Then every joint source with that actual $P$ satisfies $\|\rho-Y_\sigma(P)\|_1^2\le6\Delta_\sigma(\rho)$. The source may be singular and may have coherence across the common reducing blocks.

Proof. The phase/exterior-power/determinant argument inside Continuation I, Theorem 44.1, proves $F_{\rm root}(e^{A+B},e^{A/2}e^B e^{A/2})\ge\operatorname{Tr}e^{A+B}$ for precisely this Hermitian matrix pair. Its matrix proof needs the stated ordered tridiagonal structure, not physical commutation of $P,Q$. In each block the phases make nearest-neighbor entries nonnegative; the additive exterior actions retain that sign, the rotated three-matrix trace bound orders every determinant coefficient, and integrating $\log\det(I+tX)$ against $t^{-3/2}dt/(2\pi)$ yields the root-fidelity comparison. Conditional cancellation gives the exact normalized physical $Y$, $F$, $Z$ and entropy budget used in §324. The same Pinsker/fidelity argument finishes the proof. No singular extension of this sparsity assertion is automatic: logarithms of affine regularizations need not preserve the tridiagonal hypothesis. No such extension is claimed here.

## 326. Attribution and the unrestricted boundary

The faithful conditional cancellation and retained-qubit Gibbs/Petz comparison already occur in *noncommuting-multiplier-ordinary-petz.proof.txt*, §1, “Exact cancellation for [σ,Q̃]=0 and any multiplier” (SHA-256 `e2e8541a93c57f9aebfed86b12b48591cb02ca57d06ebbbd78641e2db547e725`). Its arbitrary faithful multiplier parametrizes every faithful $P$ by choosing $\log P-\log Q$. That mechanism and the associated coefficient-six route are antecedents, not new findings from renaming the conditional amplitude. The exact source is reproduced as [faithful-cancellation-antecedent.txt](../petz-reference-centralizer-20261205/faithful-cancellation-antecedent.txt).

The tracial proof has SHA-256 `2c8c762c5e66eab89a403061a83024fe63175fb9ec07d6269647ea2918453746`; its certificate has SHA-256 `e3628b0bc7862d56f09d327d0551ea95d77545a51ae53541675345f08a0d3251`. The accompanying [original independent review](../petz-reference-centralizer-20261205/tracial-independent-review.json) and [implementation result](../petz-reference-centralizer-20261205/tracial-implementation-result.json) preserve the prior verdicts and scope. The reproduced proof retains its attribution to the tracial tangent and commuting-marginal entropy-Gram research. The stronger numerical bounds here are reused unchanged, with the same all-supported-source quantifiers.

The separate matrix suppliers are pinned at Theory revision `f68cd97563f178c3f46e4576a6c7630f73929edd`, [Continuation I §§42–44](https://github.com/the-omega-institute/trureturing-source-theories/blob/f68cd97563f178c3f46e4576a6c7630f73929edd/docs/develop/theory/ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_I.md#42-the-jensen-defect-in-ordinary-petz-recovery). Their physical theorems retain their original hypotheses; §§324–325 explicitly reuse the proved matrix comparisons with the conditional pair $\log T,V(\log P)$. Their cited two-eigenvalue, exterior-power, three-matrix trace, Pinsker and fidelity sources remain credited there.

This increment follows [the submitted proof](../petz-reference-centralizer-20261205/proof.txt), [exact reference-change proof](../petz-reference-centralizer-20261205/exact-reference-change.txt) and [bound-transfer argument](../petz-reference-centralizer-20261205/tracial-bounds-transfer.txt). The [independent matrix/support audit](../petz-reference-centralizer-20261205/independent-audit.txt) approves the spectral alternatives and faithful tridiagonal extension; the [independent normalization audit](../petz-reference-centralizer-20261205/normalization-audit.txt) approves the all-source reference equivalence, faithful converse and stronger transfer. These are ordinary mathematical reviews, not Lean verification or a historical-priority certificate. The explicit all-source reference equivalence and its faithful necessity organize the comparison without changing any physical source. No historical novelty or sharpness claim is made. The unrestricted noncentralizer problems $C(2)$ and $C(3)$ remain open here.

## 追加锚（本行以下为增补区）

## 327. Relative rank-two reference neighborhood and physical domain

This append follows [PR #417](https://github.com/the-omega-institute/trureturing-source-theories/pull/417), pinned at `665187f12554e98713d299f360c17ddc943e8416`. It adds a weighted linear return modulus and a coherence-sensitive loss transfer to §§321–323, without changing earlier claims. Throughout, densities are normalized finite positive matrices, logarithms are natural, and the trace norm is the full trace norm.

Let $Q=\operatorname{Tr}_E\sigma$ have actual rank two, restrict the retained space to $R=\operatorname{supp}Q$, and write $V(T)=I_E\otimes T$. For nonscalar $Q$, let $E_1,E_2$ be its lifted spectral projections and set

$$
A=\mathcal E_Q(\sigma)=\sum_{i=1}^2E_i\sigma E_i,\qquad H=\sigma-A,\qquad J=E_1-E_2.
$$

Then $\operatorname{Tr}_E A=Q$ exactly, $[A,V(Q)]=0$, and $A-H=J\sigma J$. Assume, for $0\le\varepsilon<1$,

$$
(1-\varepsilon)A\le\sigma\le(1+\varepsilon)A.
$$

In retained block order, write $\sigma=\left(\begin{smallmatrix}A_1&B\\B^*&A_2\end{smallmatrix}\right)$. Positivity puts $B$ between the actual supports of $A_2$ and $A_1$. The relative hypothesis is exactly $\|A_1^{-1/2}BA_2^{-1/2}\|_\infty\le\varepsilon$, using inverses only on these supports: the whitened perturbation has off-diagonal blocks $K,K^*$ and norm $\|K\|_\infty$. It implies the exact common joint support $S=\operatorname{supp}\sigma=\operatorname{supp}A$. This support reduces $E_i,J$ but need not be a product space. Strictness at one is essential.

Keep the original source $\rho$, with $\operatorname{supp}\rho\subseteq S$, and its actual $P=\operatorname{Tr}_E\rho$. Define

$$
\Delta=D(\rho\Vert\sigma)-D(P\Vert Q),\quad
\Delta_0=D(\rho\Vert A)-D(P\Vert Q),\quad
W=Q^{-1/2}PQ^{-1/2},
$$

$$
Y=\sqrt\sigma V(W)\sqrt\sigma,\qquad Y_0=\sqrt A V(W)\sqrt A.
$$

These are the physical ordinary Petz returns, not rotated returns or Gibbs comparators. Both losses are finite and nonnegative; no infinity subtraction is used. The source, $P$, and either reference may be singular in the ambient space. Logs of the references are taken on $S$, inverses of $Q$ on $R$. No commutation of $P,Q$ is assumed. If $Q$ is scalar of rank two, use §323 directly and take $\varepsilon=0$; rank one has $Y=\sigma$, $\Delta=D(\rho\Vert\sigma)$ and Pinsker's bound $\|\rho-Y\|_1^2\le2\Delta$.

## 328. Weighted linear ordinary-return stability

**Theorem 328.1 (Floor-free relative Lipschitz return bound).** For the physical data of §327,

$$
\|Y-Y_0\|_1\le r(\varepsilon):=\frac{2\sqrt2\,\varepsilon}{\sqrt{1-\varepsilon^2}}.
$$

The constants are independent of environment dimension and all positive eigenvalues, including those of $Q$.

Proof. Work first on $S$, where $A$ is faithful. Set $C=A^{-1/2}HA^{-1/2}$, so $\|C\|_\infty\le\varepsilon$. For $t>0$, put $R_t=A+tI$, $B_t=A^{1/2}R_t^{-1/2}$ and $L_t=R_t^{-1/2}HR_t^{-1/2}=B_tCB_t$. Since $0\le B_t^2\le I$,

$$
0\le L_t^2\le B_t C^2B_t\le\varepsilon^2 B_t^2;
\qquad B_t C^2B_t-L_t^2=B_tC(I-B_t^2)CB_t\ge0.
$$

Averaging the two resolvents uses functional calculus of the single self-adjoint $L_t$, not commutation with $A$. Their defect from $R_t^{-1}$ is

$$
\begin{aligned}
0&\le\tfrac12\big((A+H+tI)^{-1}+(A-H+tI)^{-1}\big)-R_t^{-1}\\
&=R_t^{-1/2}L_t^2(I-L_t^2)^{-1}R_t^{-1/2}
\le\frac{\varepsilon^2}{1-\varepsilon^2}A(A+tI)^{-2}.
\end{aligned}
$$

The difference form of the square-root integral and
$\pi^{-1}\int_0^\infty t^{1/2}a(a+t)^{-2}\,dt=\sqrt a/2$ give, with $X=\sqrt\sigma$, $X_0=\sqrt A$ and $X_{\rm av}=(\sqrt{A+H}+\sqrt{A-H})/2=\mathcal E_Q(X)$,

$$
0\le X_0-X_{\rm av}\le\frac{\varepsilon^2}{2(1-\varepsilon^2)}X_0.
$$

The scalar integral supplies integrable domination in finite dimension; extend the roots by zero on the common kernel. Put $M=X-X_0$. The actual equal block traces $\operatorname{Tr}E_i\sigma=\operatorname{Tr}E_i A=q_i$ and $[E_i,X_0]=0$ give

$$
\operatorname{Tr}E_iM^2=2\operatorname{Tr}E_iX_0(X_0-X_{\rm av})
\le\frac{\varepsilon^2}{1-\varepsilon^2}q_i.
$$

The trace order step pairs the root defect with positive $E_iX_0$; it does not square an operator inequality. For $D=M V(Q^{-1/2})$ and $T=\operatorname{Tr}_E(D^*D)$, one therefore has

$$
T\ge0,\qquad \operatorname{Tr}T=\sum_iq_i^{-1}\operatorname{Tr}E_iM^2
\le\frac{2\varepsilon^2}{1-\varepsilon^2},\qquad
\|M V(\sqrt W)\|_{\rm HS}^2=\operatorname{Tr}PT\le\operatorname{Tr}T.
$$

The weighted identity follows by cyclicity and the partial-trace bimodule identity; it remains exact when $[P,Q]\ne0$. In particular it uses no false factorization of $\sqrt W$. The amplitudes $F=XV(\sqrt W)$ and $G=X_0V(\sqrt W)$ have unit Hilbert–Schmidt norm because both actual reference marginals are $Q$. Their left Gram matrices are $Y,Y_0$. Factor $FF^*-GG^*=(F-G)F^*+G(F-G)^*$ and apply Schatten Cauchy–Schwarz to obtain $\|Y-Y_0\|_1\le2\|F-G\|_{\rm HS}\le r(\varepsilon)$.

## 329. Coherence-sensitive loss and finite transfer

**Theorem 329.1 (Actual-marginal coherence budget).** In §327 let $\rho_d=\mathcal E_Q(\rho)$, $P_d=\operatorname{Tr}_E\rho_d$ be the retained pinching of $P$, $C_P=D(P\Vert P_d)$, and $\theta=-\log(1-\varepsilon)$. Then

$$
\Delta_0\le a:=\Delta+\min\left\{\log(1+\varepsilon),\ \theta^2+\theta\sqrt{\theta^2+2(\Delta+C_P)}\right\}.
$$

Consequently, using the independently certified same-source transfer of Theorem 323.2,

$$
\|\rho-Y\|_1\le\sqrt{\frac{97}{20}a}+r(\varepsilon),\qquad
\|\rho-Y\|_1\le2\sqrt{\frac9{10}a}+2a+r(\varepsilon).
$$

Proof. On $S$, $L=\log\sigma-\log A$ obeys $\|L\|_\infty\le\theta$ by log monotonicity. Log concavity under the physical $J$ conjugation gives $\mathcal E_Q(L)\le0$. Thus $\operatorname{Tr}\rho_d L\le0$ and Pinsker gives

$$
\Delta_0-\Delta=\operatorname{Tr}\rho L
\le\theta\|\rho-\rho_d\|_1
\le\theta\sqrt{2D(\rho\Vert\rho_d)}.
$$

Pinching dominates the original positive state divided by two, so the coherence entropies are finite. Supported logarithms of $\rho_d,P_d$ are block diagonal; $\rho,P$ have no mass on their kernels. Expanding entropies therefore gives the exact identity

$$
\Delta_0=\big[D(\rho_d\Vert A)-D(P_d\Vert Q)\big]+D(\rho\Vert\rho_d)-C_P.
$$

The bracket is nonnegative by partial-trace data processing, hence $D(\rho\Vert\rho_d)\le\Delta_0+C_P$. Set $x=\Delta_0+C_P$, $d=\Delta+C_P$. From $x-d\le\theta\sqrt{2x}$ one obtains $\sqrt{2x}\le\theta+\sqrt{\theta^2+2d}$ and the second entry of the minimum. The first follows independently from $\sigma\le(1+\varepsilon)A$ and log monotonicity. This compares the two true losses of the unchanged source; dephasing is only an auxiliary identity. Theorem 323.2 applies to $A$ on its exact joint support and preserves arbitrary noncommuting $P,Q$. Its two increasing right sides and Theorem 328.1 prove the finite bounds. The tracial supplier and its independent certificate remain those credited in §§321–323; they are not reproved here.

## 330. Low-loss exclusions and the remaining boundary

**Corollary 330.1 (Relative distance required by a near-six score).** For any sequence in §327 with $0<\Delta_n\to0$ and $\limsup\varepsilon_n/\Delta_n\le s<\infty$,

$$
\limsup\frac{\|\rho_n-Y_n\|_1^2}{\Delta_n}\le\frac{18}{5}(1+s).
$$

In particular, if the scores have lower limit at least six, then $\liminf\varepsilon_n/\Delta_n\ge2/3$.

Proof. Use $a\le\Delta+\log(1+\varepsilon)$. At bounded $\varepsilon/\Delta$, $\limsup a/\Delta\le1+s$, $2a=o(\sqrt\Delta)$ and $r(\varepsilon)=O(\varepsilon)=o(\sqrt\Delta)$. Divide the second finite bound by $\sqrt\Delta$. If the asserted lower limit of relative distances were below $2/3$, take a subsequence attaining that finite lower limit; the score upper bound would be strictly below six. Equality at $2/3$ is not excluded or asserted attainable. The hypothesis concerns relative-class sequences, not all references.

**Corollary 330.2 (Coherence-sensitive low-loss gap).** For any sequence in §327 with $0<\Delta_n\to0$,

$$
\varepsilon_n^2=o(\Delta_n),\quad \varepsilon_n\sqrt{C_{P_n}}=o(\Delta_n)
\quad\Longrightarrow\quad
\limsup\frac{\|\rho_n-Y_n\|_1^2}{\Delta_n}\le\frac{18}{5}.
$$

Proof. Here $\theta=O(\varepsilon)$, and the quadratic correction in Theorem 329.1 is $O(\varepsilon^2+\varepsilon\sqrt\Delta+\varepsilon\sqrt{C_P})=o(\Delta)$. Thus $\Delta_0\le\Delta+o(\Delta)$ and $r(\varepsilon)=o(\sqrt\Delta)$; apply the same finite bound. If $[P,Q]=0$, then $C_P=0$ and the condition reduces to $\varepsilon=o(\sqrt\Delta)$. The general statement allows true noncommutation. Dimensions, spectra and supports may vary along the sequence, with no dimension bound or eigenvalue floor.

The new proofs are repository-derived relative-reference estimates, with no historical novelty, sharpness or formal-verification claim. The [relative-domain argument](../petz-relative-stability-20261205/relative-centralizer-stability.txt), [linear-root argument](../petz-relative-stability-20261205/quadratic-root-stability.txt) and [coherence argument](../petz-relative-stability-20261205/coherence-sensitive-loss.txt) are preserved with their respective [support audit](../petz-relative-stability-20261205/stability-audit.txt), [quadratic audit](../petz-relative-stability-20261205/quadratic-audit.txt) and [coherence audit](../petz-relative-stability-20261205/coherence-audit.txt), plus an exact-byte hash manifest. The earlier square-root modulus is superseded for these conclusions by the linear estimate; no extra weaker estimate is needed. The scalar supplier remains pinned in PR #417 and §323, including its original attribution and independently certified singular extension. These are mathematical reviews, not Lean acceptance. The present bounds are local to the strict relative neighborhood; they do not settle the remaining unrestricted $C(2)$, which stays open.

## 追加锚（本行以下为增补区）

## 331. Sharp relative rank-two ordinary-return comparison

This append follows [PR #418](https://github.com/the-omega-institute/trureturing-source-theories/pull/418), pinned at `38b4db6961f0962ca7a6c9a1b950d56fe9a1ea02`, and strengthens the return comparison of §328. Earlier bytes and claims remain unchanged. Use exactly the finite-dimensional physical domain of §327: normalized states, the actual partial trace $\Phi=\operatorname{Tr}_E$, actual nonscalar rank-two $Q=\Phi(\sigma)$, retained space $R=\operatorname{supp}Q$, $V(M)=I_E\otimes M$, and its two rank-one retained spectral sectors. Put $A=\mathcal E_Q(\sigma)=A_1\oplus A_2$, $H=\sigma-A$, and

$$
e=\|A^{-1/2}HA^{-1/2}\|_\infty<1,\qquad b=1-\sqrt{1-e^2}.
$$

All joint inverses act on the actual block supports $S_i=\operatorname{supp}A_i$. Positivity puts $W=H_{12}$ between $S_2$ and $S_1$, so the relative condition gives $(1-e)A\le\sigma\le(1+e)A$ and the exact common support $S=\operatorname{supp}\sigma=\operatorname{supp}A$. This support need not be a product. Extend roots by zero on its complement. For any normalized retained $P$, including singular and noncommuting $P$, put $K=Q^{-1/2}PQ^{-1/2}$ and

$$
Y=\sqrt\sigma V(K)\sqrt\sigma,\qquad Y_0=\sqrt A V(K)\sqrt A.
$$

These are two ordinary Petz returns at the same actual marginal whenever a physical source is specified. Norms throughout are the original full trace norm, without a factor of one half. For entropy statements retain the original normalized source $\rho$ supported in $S$, its actual $P=\Phi(\rho)$, and the actual finite nonnegative losses

$$
\Delta=D(\rho\Vert\sigma)-D(P\Vert Q),\qquad
\Delta_0=D(\rho\Vert A)-D(P\Vert Q),
$$

with natural logarithms on the indicated supports. The return comparison itself is valid for every retained density $P$; its sharpness below is realized by actual sources.

**Lemma 331.1 (Sharp Schur-complement root compression).** In this domain,

$$
\sqrt{1-e^2}\sqrt{A_i}\le[\sqrt\sigma]_{ii}\le\sqrt{A_i},\qquad i=1,2.
$$

For every fixed $0<e<1$, the lower scalar factor is optimal uniformly over the physical references.

Proof. The whitened off-diagonal block has norm $e$, hence $WA_2^{-1}W^*\le e^2A_1$, and likewise with the indices reversed. On $S_1\oplus S_2$, for $t>0$, the Schur complement gives

$$
[(\sigma+tI)^{-1}]_{11}
=[A_1+tI-W(A_2+tI)^{-1}W^*]^{-1}
\le[(1-e^2)A_1+tI]^{-1}.
$$

Here $(A_2+tI)^{-1}\le A_2^{-1}$ on $S_2$ and positive inversion reverses order. Use the spectral integral

$$
\sqrt Z=\frac1\pi\int_0^\infty t^{-1/2}[I-t(Z+tI)^{-1}]\,dt
$$

on $S$ to obtain the lower root bound. Operator concavity under pinching gives the upper bound. These are finite-dimensional convergent spectral integrals; resolvents are on $S$, not inequalities between ambient pseudoinverses after adding identities on kernels. Zero extension gives the stated singular-support result. The fixed-$e$ sharpness is verified by the actual two-flag family of Theorem 333.1.

## 332. Uniform leading constant and exact commuting modulus

**Theorem 332.1 (Arbitrary-marginal sharp leading constant).** For every $P$ in §331,

$$
\|Y-Y_0\|_1\le 2\sqrt{2b\,[1+\min\{1,\sqrt{2b}\}]}.
$$

Uniformly over environment dimension, positive spectra, supports and retained $P$, the optimal leading constant as $e\downarrow0$ is exactly $2$. It remains $2$ if only faithful physical references and sources are admitted. This leading statement does not assert an exact finite-$e$ noncommuting modulus.

Proof. Set $X=\sqrt\sigma$, $X_0=\sqrt A$, $D=X-X_0$, and write $D_{ii}=-L_i$, $D_{12}=B$. Lemma 331.1 gives $0\le L_i\le b\sqrt{A_i}$. Eigenvalue monotonicity gives $\|L_i\|_{\rm HS}\le b\sqrt{q_i}$, where $q_i=\operatorname{Tr}A_i$. This uses a trace inequality, not squaring a Loewner inequality. The actual block compressions of $X^2$ equal $A_i$, so

$$
\operatorname{Tr}(D^2)_{ii}=2\operatorname{Tr}(\sqrt{A_i}L_i)\le2bq_i,\qquad
\|B\|_{\rm HS}\le\sqrt{2b\min(q_1,q_2)}.
$$

Define $T=Q^{-1/2}\Phi(D^2)Q^{-1/2}$. Then $T\ge0$ and $T_{ii}\le2b$. Extend block operators to the same physical environment by zero. Since $(D^2)_{12}=-L_1B-BL_2$, Hilbert–Schmidt Cauchy gives

$$
|T_{12}|\le
\frac{b\sqrt{2b\min(q_1,q_2)}(\sqrt{q_1}+\sqrt{q_2})}{\sqrt{q_1q_2}}
\le2b\sqrt{2b}.
$$

The scalar factor in the middle is controlled by $1+\sqrt{\min(q_1,q_2)/\max(q_1,q_2)}\le2$. The row bound and the positive trace bound therefore give

$$
\|T\|_\infty\le\min\{2b(1+\sqrt{2b}),4b\}.
$$

The amplitudes $F=XV(\sqrt K)$ and $F_0=X_0V(\sqrt K)$ have unit Hilbert–Schmidt norm because both actual reference marginals equal $Q$. Cyclicity and the partial-trace bimodule identity yield

$$
\|F-F_0\|_{\rm HS}^2=\operatorname{Tr}(K\Phi(D^2))=\operatorname{Tr}(PT).
$$

Their left Gram states are $Y,Y_0$. Factor their difference as $(F-F_0)F^*+F_0(F-F_0)^*$ and apply Schatten Cauchy–Schwarz to obtain $\|Y-Y_0\|_1\le2\|F-F_0\|_{\rm HS}$. No commutation of $P,Q$ or factorization of $\sqrt K$ is used. Since $2b/e^2=2/(1+\sqrt{1-e^2})\to1$, the uniform leading constant is at most $2$. Theorem 333.1 supplies matching physical faithful examples.

**Theorem 332.2 (Exact finite relative modulus for commuting marginals).** For every $0<e<1$, among the physical data of §331 with $[P,Q]=0$ and relative norm exactly $e$,

$$
\sup\|Y-Y_0\|_1=2e.
$$

The supremum is unchanged if both source and reference must be faithful. No finite-spectrum maximizer is asserted.

Proof. Write the diagonal entries of $P$ as $p_i$. Lemma 331.1 gives the amplitude overlap

$$
\operatorname{Re}\operatorname{Tr}(F_0^*F)
=\sum_i\frac{p_i}{q_i}\operatorname{Tr}(\sqrt{A_i}X_{ii})
\ge\sqrt{1-e^2}\sum_i p_i=\sqrt{1-e^2}.
$$

The trace comparison pairs positive operators and does not assert a product order. Polar decompositions, including singular amplitudes, give $F_{\rm root}(Y,Y_0)=\|F_0^*F\|_1$, which is at least this overlap. Fuchs–van de Graaf in the full trace norm yields $\|Y-Y_0\|_1\le2\sqrt{1-F_{\rm root}(Y,Y_0)^2}\le2e$. The fixed-$e$ rare-block limit in Theorem 333.1 proves equality of the supremum, including faithful sources.

## 333. Physical attainment and the actual entropy loss

**Theorem 333.1 (Two-flag family and score four).** Let the environment be a two-dimensional classical flag. For $0<q<1/4$, $0<e<1$, put

$$
S_+=\begin{pmatrix}q&e\sqrt{q(1-q)}\\e\sqrt{q(1-q)}&1-q\end{pmatrix},\qquad
S_-=\operatorname{diag}(1,-1)S_+\operatorname{diag}(1,-1),
$$

$$
\sigma=\tfrac12(S_+\oplus S_-),\quad
A=\tfrac12(\operatorname{diag}(q,1-q)\oplus\operatorname{diag}(q,1-q)),\quad
P=|0\rangle\langle0|,\quad \rho=\tfrac12(P\oplus P).
$$

These are actual physical data with faithful references, actual nonscalar rank-two $Q=\operatorname{diag}(q,1-q)$, relative norm exactly $e$, and $Y_0=\rho$. Exactly,

$$
\frac{\|Y-Y_0\|_1}{e}
=\frac{2\sqrt{1-q}}{\sqrt{1+2\sqrt{q(1-q)(1-e^2)}}},\qquad
\Delta=\log q-\langle0|\log S_+|0\rangle.
$$

At fixed $e$, the return distance tends to $2e$ as $q\downarrow0$. On every joint path $e,q\downarrow0$,

$$
\frac{\Delta}{e^2}\longrightarrow1,\qquad
\frac{\|\rho-Y\|_1^2}{\Delta}\longrightarrow4,\qquad
\frac e{\sqrt\Delta}\longrightarrow1.
$$

The leading return constant and these actual-score limits also occur with faithful sources.

Proof. The flag average is exactly $Q$ and $\det S_\pm=q(1-q)(1-e^2)>0$. Whitening each flag's off-diagonal perturbation gives entries $\pm e$, hence relative norm exactly $e$. In either flag the normalized return is the pure state of $v_+=\sqrt{S_+}|0\rangle/\sqrt q$, with sign conjugation in the other flag; $\|v_+\|=1$. For a positive two-by-two trace-one matrix, Cayley–Hamilton gives

$$
\sqrt S=\frac{S+\sqrt{\det S}\,I}{\sqrt{1+2\sqrt{\det S}}}.
$$

The pure-state full trace norm formula and summation of the two flag weights give the exact displayed distance. With $d=\sqrt{q(1-q)(1-e^2)}$, the rare compression ratio is

$$
\frac{(\sqrt{S_+})_{00}}{\sqrt q}
=\frac{\sqrt q+\sqrt{(1-q)(1-e^2)}}{\sqrt{1+2d}}
\longrightarrow\sqrt{1-e^2}
$$

at each fixed $e$, proving also Lemma 331.1's sharpness. The common flag weights cancel from the actual entropy difference and give the displayed $\Delta$, rather than a surrogate recovered-state entropy.

Let $\lambda_+>\lambda_->0$ be the eigenvalues of $S_+$. Uniformly for $e\le1/2$, $q\le1/4$, rationalizing the spectral gap $\sqrt{(1-2q)^2+4e^2q(1-q)}$ gives

$$
\lambda_+-(1-q)=q-\lambda_-=O(e^2q),\quad
\lambda_- =\frac{q(1-q)(1-e^2)}{\lambda_+},\quad
p_+=\frac{q-\lambda_-}{\lambda_+-\lambda_-}=O(e^2q).
$$

Here $p_+$ is the spectral weight of $|0\rangle$ in the large eigenspace, and the gap is at least $1/2$. The exact identities

$$
\log q-\log\lambda_-=-\log(1-e^2)+\log\frac{\lambda_+}{1-q},\qquad
(\log S_+)_{00}=\log\lambda_-+p_+\log\frac{\lambda_+}{\lambda_-}
$$

give

$$
\Delta=-\log(1-e^2)+O(e^2q(1+|\log q|)).
$$

Indeed $\lambda_-$ lies between fixed positive multiples of $q$ and $\lambda_+$ between fixed positive constants on this parameter range. Thus the error divided by $e^2$ vanishes on every joint path, proving the actual-loss and score limits.

For faithful sources replace $P$ by $P_t=(1-t)P+tI/2$ and retain the actual source $\rho_t=\tfrac12(P_t\oplus P_t)$. Both returns and sources are affine in $t$, so the distances change by $O(t)$, uniformly in $q$. Cancellation of the source entropy gives exactly

$$
\Delta_t=\operatorname{Tr}P_t\,[\log Q-\log S_+].
$$

Relative order and log monotonicity give $\|\log Q-\log S_+\|_\infty\le-\log(1-e)$, so the loss changes by $O(te)$ as $e\downarrow0$. Taking $q=t=e^4$ preserves all joint limits with faithful sources and references. At each fixed $e$, take any $t(q)>0$ tending to zero for the same supremum $2e$. Every source has its specified actual marginal.

## 334. Actual low-loss exclusion and attribution boundaries

**Corollary 334.1 (Commuting-marginal physical near-six requirement).** In §331 assume $[P,Q]=0$ and set $\theta=-\log(1-e)$. For finite actual loss,

$$
\|\rho-Y\|_1\le\sqrt{2a}+2e,\qquad
a=\Delta+\min\{\log(1+e),\theta^2+\theta\sqrt{\theta^2+2\Delta}\},
$$

and also

$$
\|\rho-Y\|_1\le2e+\theta+\sqrt{\theta^2+2\Delta}.
$$

For every sequence in this commuting-marginal relative class with $0<\Delta_n\to0$ and $\limsup e_n/\sqrt{\Delta_n}\le x<\infty$,

$$
\limsup\frac{\|\rho_n-Y_n\|_1^2}{\Delta_n}\le[3x+\sqrt{x^2+2}]^2.
$$

In particular, if the actual scores have lower limit at least six (including scores converging to six), then

$$
\liminf\frac{e_n}{\sqrt{\Delta_n}}\ge\frac{3\sqrt6-\sqrt{22}}8.
$$

This is a necessary condition, without a claim of threshold attainment. It does not follow from a score limsup alone on a different subsequence.

Proof. Since $[P,Q]=0$, $A$ commutes with $V(Q^{-1}P)$. Positivity and the actual source marginal put $\rho$ in $E\otimes\operatorname{supp}P$. On the supported source corner, the logarithm of $Y_0$ is $\log A+V(\log P-\log Q)$, with $\log P$ only on its support. Expanding the relative entropy gives $D(\rho\Vert Y_0)=\Delta_0$. Quantum Pinsker and Theorem 332.2 yield $\|\rho-Y\|_1\le\sqrt{2\Delta_0}+2e$. Theorem 329.1 of #418, with $C_P=0$, supplies $\Delta_0\le a$ and the unsquared bound $\Delta_0-\Delta\le\theta\sqrt{2\Delta_0}$. Solving the latter gives $\sqrt{2\Delta_0}\le\theta+\sqrt{\theta^2+2\Delta}$, proving both finite expressions. If the relative ratio is bounded, $e\to0$ and $\theta/e\to1$. Divide by $\sqrt\Delta$ and pass to the limsup. The increasing function $3x+\sqrt{x^2+2}$ equals $\sqrt6$ at the stated radical. A subsequence with a finite relative-ratio limit strictly below that radical would have score upper limit strictly below six, contradicting the assumed score lower limit. Dimensions, supports and spectra can change throughout.

The mathematical source is [the submitted sharp-relative proof](../petz-sharp-relative-return-20261205/proof.txt), SHA-256 `fb7c6e1c9401873d92d11f175719bed59ac7b099f7844b306a8f6f8b733ab880`. The [independent audit](../petz-sharp-relative-return-20261205/independent-audit.txt) explicitly audited that exact hash, including the stronger exact finite-$e$ commuting modulus, singular-support conventions, actual entropy loss, faithful approximation and the subsequence qualification in Corollary 334.1. Its supplementary numerical sanity checks are not proof inputs; all claims above are proved analytically. The [earlier oracle audit](../petz-sharp-relative-return-20261205/oracle-audit.txt) reviewed an earlier draft: it confirms the arbitrary-$P$ sharp leading theorem, compression sharpness, physical attainment and actual score four, and the earlier commuting low-loss argument dependent on Theorem 329.1. It did not see or audit Theorem 332.2's stronger exact finite-$e$ modulus; its weaker finite expression is not the new exact theorem. Its informal singular-$K$ wording is not used: $K=Q^{-1/2}PQ^{-1/2}$ and its square root act on $R$ with their own kernel, not an assumed identification of $\operatorname{supp}K$ and $\operatorname{supp}P$.

These are repository-derived ordinary mathematical proofs and reviews, not Lean verification or a historical-priority certificate. Schur complements, operator concavity, polar decomposition, Schatten Cauchy–Schwarz, Pinsker and Fuchs–van de Graaf are the standard ingredients; the actual-loss transfer is explicitly inherited from #418. No numerical assertion is used in the proof. The sharpness claims concern the root compression, the uniform leading return comparison and the commuting finite-$e$ supremum. The same family's actual score tends to four, which does not determine the full unrestricted rank-two constant $C(2)$. The full noncentralizer $C(2)$ problem remains open here; neither an unrestricted exact finite-$e$ modulus nor attainability of score six is established.

## 追加锚（本行以下为增补区）

## 335. Paired joint blocks: sharp ancillary diamond modulus

This append follows [#419](https://github.com/the-omega-institute/trureturing-source-theories/pull/419), without changing §§331–334. Work in their finite-dimensional physical domain: $\Phi=\operatorname{Tr}_E$, retained qubit $R$, actual nonscalar $Q=\Phi(\sigma)>0$, its pinching $A=\mathcal E_Q(\sigma)$, $H=\sigma-A$, and $e=\|A^{-1/2}HA^{-1/2}\|_\infty<1$ on the support. In addition, assume an orthogonal decomposition of $E\otimes R$ into one- or two-dimensional invariant blocks, each containing at most one vector from each retained spectral sector. Thus a matched block pairs $f_i\otimes|1\rangle$ with $g_i\otimes|2\rangle$; the two environmental bases may differ. Always require the actual identity $\Phi(\sigma)=\Phi(A)=Q$, including cancellation of all partial-trace off-diagonals. The ordinary recovery channels, with accessible joint output $E\otimes R$, are

$$
\mathcal R_\sigma(P)=X(I_E\otimes Q^{-1/2}PQ^{-1/2})X,\qquad
\mathcal R_A(P)=S(I_E\otimes Q^{-1/2}PQ^{-1/2})S,
\quad X=\sqrt\sigma,\ S=\sqrt A.
$$

They are CPTP by the actual marginal identity. All distances below are the **full** trace norm or full classical $L^1$, with maximum two; total variation is half the displayed classical distance. Channel experiments permit arbitrary finite ancillary systems and hypothesis-independent controls. Suprema range over the stated physical reference class at exact relative parameter $e$, and are not lower bounds for every pair.

**Theorem 335.1 (Exact paired-block supremum).** For $0<e<1$,

$$
(X-S)^2\preceq2(1-\sqrt{1-e^2})A,\qquad
\|\mathcal R_\sigma-\mathcal R_A\|_\diamond\le2e,\qquad
\sup_{\rm paired}\|\mathcal R_\sigma-\mathcal R_A\|_\diamond=2e.
$$

The upper bound allows every retained input entangled with an arbitrary finite ancilla. The supremum is unchanged by requiring faithful references and faithful inputs.

Proof. On a positive matched block write $A=\operatorname{diag}(u^2,v^2)$, $H_{12}=w$, $k=|w|/(uv)\le e$, $s=\sqrt{1-k^2}$, $g=\sqrt{u^2+v^2+2suv}$ and $l=u+v-g$. Cayley–Hamilton gives $X=(\sigma+suvI)/g$. The Hermitian matrix

$$
gS^{-1}\bigl[(SX+XS)/2-sA-H/2\bigr]S^{-1}
=\begin{pmatrix}(1-s)u+sl&wl/(2uv)\\\bar w l/(2uv)&(1-s)v+sl\end{pmatrix}
$$

is positive: its diagonals are nonnegative and their product is at least $(1-s)^2uv\ge l^2\ge k^2l^2/4$, since $l=2(1-s)uv/(u+v+g)\le(1-s)\sqrt{uv}$. Hence $(X-S)^2=2A+H-SX-XS\preceq2(1-s)A$. A zero $u$ or $v$ forces $w=0$ by positivity; unmatched blocks contribute zero. Taking the orthogonal sum proves the first inequality without identifying the two environmental bases.

For a density $P$ on $R\otimes C$, set $K=(Q^{-1/2}\otimes I_C)P(Q^{-1/2}\otimes I_C)$ and $F=(X\otimes I_C)(I_E\otimes\sqrt K)$, $F_0=(S\otimes I_C)(I_E\otimes\sqrt K)$. The actual marginal identity gives $\|F\|_{\rm HS}=\|F_0\|_{\rm HS}=1$. Weighting the first inequality by $I_E\otimes K$ gives $\|F-F_0\|_{\rm HS}^2\le2(1-\sqrt{1-e^2})$, so $\operatorname{Re}\operatorname{Tr}(F_0^*F)\ge\sqrt{1-e^2}$. Vectorization purifies the actual left-Gram outputs. The pure-state trace formula and partial-trace contraction give distance at most $2e$. Jordan decomposition extends this to Hermitian tests; applying that bound with an extra ancillary qubit to $\left(\begin{smallmatrix}0&Z\\Z^*&0\end{smallmatrix}\right)$, of norm $2\|Z\|_1$, covers every diamond-norm test. Theorem 333.1's physical opposite-phase two-flag family has rare-input distance

$$
\frac{2e\sqrt{1-q}}{\sqrt{1+2\sqrt{q(1-q)(1-e^2)}}}\longrightarrow2e
\quad(q\downarrow0).
$$

Its references are faithful; replacing the rare input by a vanishing mixture with $I/2$ preserves the limit by channel contraction. This proves sharpness as a supremum.

## 336. Exact symmetric parallel supremum and adaptive order

Put $s_e=\sqrt{1-e^2}$. For an orthonormal basis $(|a\rangle)$ of $E$ define

$$
V_Xz=\sum_a X(|a\rangle\otimes Q^{-1/2}z)\otimes|a\rangle,
\qquad V_Sz=\sum_a S(|a\rangle\otimes Q^{-1/2}z)\otimes|a\rangle.
$$

Their output is $(E\otimes R)\otimes E_{\rm copy}$. Tracing out **only the final copy** gives the actual joint recovery output on $E\otimes R$. Both maps are isometries, and

$$
M=V_S^*V_X=Q^{-1/2}\Phi(SX)Q^{-1/2},\qquad \operatorname{Re}M\succeq s_e I.
$$

The last inequality follows by partially tracing Theorem 335.1 and using $\Phi(H)=0$. Call the subclass with $\Phi([S,X])=0$ symmetric; there $s_eI\preceq M\preceq I$, since an overlap of isometries is a contraction. One sufficient physical symmetry is an environmental unitary $U$ preserving $A$ and carrying $\sigma$ to $(I_E\otimes J)\sigma(I_E\otimes J)$, with $J=|1\rangle\langle1|-|2\rangle\langle2|$. Partial-trace invariance then makes $\Phi(SX)$ diagonal, with real entries $\operatorname{Tr}(S_iX_{ii})$. Swapping the two flags in Theorem 333.1 supplies this symmetry.

**Theorem 336.1 (Symmetric query bounds).** For integers $N\ge1$,

$$
\sup_{\rm symmetric}\|\mathcal R_\sigma^{\otimes N}-\mathcal R_A^{\otimes N}\|_\diamond
=2\sqrt{1-(1-e^2)^N}.
$$

Every adaptive $N$-call experiment with arbitrary quantum memory in this subclass has final distance at most

$$
2\sqrt{1-\bigl[\max\{0,1-N(1-s_e)\}\bigr]^2}.
$$

Thus the parallel and adaptive suprema both have order $\min\{1,e\sqrt N\}$, with absolute positive constants uniformly in $N\ge1$, $0<e<1$. The adaptive statement is an order theorem, not an exact finite-$N$ optimum.

Proof. The parallel dilation overlap is $M^{\otimes N}\succeq s_e^NI$, also with arbitrary entangled inputs and ancillas. Purification gives the displayed upper. For Theorem 333.1's rare product input, each flag string has the same probability under both hypotheses and pure conditional outputs of overlap $c(q)^N$, where

$$
c(q)=\frac{\sqrt q+s_e\sqrt{1-q}}{\sqrt{1+2s_e\sqrt{q(1-q)}}}\longrightarrow s_e.
$$

Summing orthogonal flag blocks gives exactly $2\sqrt{1-c(q)^{2N}}$, proving the supremum. In the adaptive comparison purify the initial state and each common control, including outcome records, and retain all inaccessible dilation copies for analysis. Each use changes the cross-hypothesis purification overlap by a matrix element of $M-I$ between normalized vectors, of modulus at most $1-s_e$. Starting from overlap one gives modulus at least $\max\{0,1-N(1-s_e)\}$ and proves the adaptive upper. Finally $e^2/2\le1-s_e\le e^2$, and the parallel lower is at least $2\sqrt{1-\exp(-Ne^2)}$. These give both order bounds. Positivity of $M$ does not justify a multiplicative overlap bound between different adaptive branch vectors.

## 337. Fixed-marginal physical flags with coherent accumulation

**Theorem 337.1 (Same-pair coherent order).** There are two faithful physical flags with fixed $A$ and fixed nonscalar $Q$ for which, for every sufficiently small $e>0$, the optimal parallel and quantum-memory adaptive distances with at most $N$ calls both have order $\min\{1,Ne\}$, with absolute positive constants. Along a sequence with $Ne^2\to0$ an actual binary readout has full distance tending to two.

Proof. In the retained eigenbasis put

$$
A_1=\operatorname{diag}(1,4)/15,\quad A_2=\operatorname{diag}(1,9)/15,\quad
S_f(t)=A_f+t\begin{pmatrix}0&iw_f\\-iw_f&0\end{pmatrix},
\quad (w_1,w_2)=(2/15,-2/15).
$$

Set $A=A_1\oplus A_2$, $\sigma_t=S_1(t)\oplus S_2(t)$ on two accessible environmental flags. For $|t|<1$ both are faithful density matrices, $\Phi(\sigma_t)=\Phi(A)=Q=\operatorname{diag}(2,13)/15$, and the two whitened perturbation norms are $|t|$ and $2|t|/3$. Thus $e=|t|$ exactly. The actual Petz Kraus operators, including their output flags, are $|f\rangle\otimes L_f(t)$ with $L_f(t)=\sqrt{S_f(t)}Q^{-1/2}$; completeness is $\sum_fL_f(t)^*L_f(t)=I$.

Here is a CPTP code with no postselection. Isometrically encode a logical qubit by $|0_L\rangle\mapsto|+\rangle|0_C\rangle$, $|1_L\rangle\mapsto|-\rangle|1_C\rangle$, where $|\pm\rangle=(|1\rangle\pm|2\rangle)/\sqrt2$. Write $u_f=\sqrt{(A_f)_{11}}$, $v_f=\sqrt{(A_f)_{22}}$, $q_1=2/15$, $q_2=13/15$, $a_f=u_f/\sqrt{q_1}$, $b_f=v_f/\sqrt{q_2}$ and $r_f=\sqrt{a_f^2+b_f^2}$. After reading the physical flag, apply to the retained output, coherently controlled on $C$, the fixed unitaries

$$
U_{f,+}=\frac1{r_f}\begin{pmatrix}a_f&b_f\\-b_f&a_f\end{pmatrix},\qquad
U_{f,-}=\frac1{r_f}\begin{pmatrix}a_f&-b_f\\b_f&a_f\end{pmatrix}.
$$

Discard that output and the flag, keeping $C$. Both baseline vectors $U_{f,\pm}L_f(0)|\pm\rangle$ equal $\sqrt{p_f}|0\rangle$, where $(p_1,p_2)=(21/52,31/52)$, so the decoded baseline is exactly the identity, including on entangled logical inputs. The decoded perturbed map preserves populations and multiplies the upper coherence by

$$
\lambda(t)=\sum_f\langle U_{f,-}L_f(t)|-\rangle,\ U_{f,+}L_f(t)|+\rangle\rangle,
\qquad \lambda(0)=1,\quad |\lambda(t)|\le1,
$$

where the inner product is conjugate-linear in its first vector. Differentiating the square identity gives $(\sqrt{S_f})'_{12}(0)=iw_f/(u_f+v_f)$ and exactly

$$
\langle L_f(0)|+\rangle,L_f'(0)|+\rangle\rangle
=\frac{iw_f(u_f-v_f)}{2(u_f+v_f)\sqrt{q_1q_2}},\qquad
\lambda'(0)=i\kappa,\quad
\kappa=\sum_f\frac{w_f(u_f-v_f)}{(u_f+v_f)\sqrt{q_1q_2}}
=\frac{(2/15)[-1/3-(-1/2)]}{\sqrt{26}/15}
=\frac1{3\sqrt{26}}.
$$

The minus-vector inner product has the opposite sign, so conjugating its derivative in $\lambda$ makes the two contributions add. Analyticity on a fixed neighborhood gives $\log\lambda(t)=i\kappa t+O(t^2)$ on the branch through zero. Repeatedly encode and decode a logical equal superposition using coherent memory; alternatively locally encode a parallel logical GHZ state and locally decode after all channel uses. On the surviving span of $|0^N\rangle,|1^N\rangle$ (or the memory basis sequentially), the output difference is $\frac12\left(\begin{smallmatrix}0&z\\\bar z&0\end{smallmatrix}\right)$ with $z=\lambda(t)^N-1$. Its trace norm is $|z|$. For $z\ne0$, the binary Helstrom effect on this span is

$$
E_z=\frac12\begin{pmatrix}1&z/|z|\\\bar z/|z|&1\end{pmatrix},
$$

extended by zero off the span, with complementary effect $I-E_z$. Its measured $L^1$ distance is exactly $|z|$. Taking $t\downarrow0$ and $N=\lfloor\pi/(\kappa t)\rfloor$ gives $Ne^2\to0$, $\lambda(t)^N\to-1$, and distance tending to two with unchanged $Q$ and physical dimension.

For uniform order on this same pair with $e=t$ sufficiently small, analyticity gives $\kappa e/2\le\arg\lambda(e)\le2\kappa e$ and $\log|\lambda(e)|\ge-Ce^2$. If $Ne\le c_0$ for a fixed small positive $c_0$, the imaginary part of $\lambda(e)^N$ is at least $cNe$. Otherwise use $m=\lfloor c_0/e\rfloor\le N$ calls, after reducing the small-$e$ cutoff so $e\le c_0/2$; then $me\in[c_0/2,c_0]$ gives a positive constant lower bound. Ignore unused calls. Theorem 335.1 and the channel hybrid argument bound every parallel or adaptive experiment by $2\min\{1,Ne\}$. This proves the same-pair orders. Over the whole paired class the same orders hold uniformly for all $0<e<1$: above the small cutoff use the one-copy symmetric witness of §333 and ignore extra calls.

These are channel-query experiments with entangled inputs or retained quantum memory. For a fixed one-call probe, its iid output states instead satisfy $\|\rho_e^{\otimes N}-\rho_0^{\otimes N}\|_1\le2\sqrt{1-(1-e^2)^N}$ by tensoring the one-call purifications, even with a collective final measurement. The GHZ experiment is not such a fixed-input iid test.

## 338. Classical feedback on exactly the same pair

**Theorem 338.1 (Fresh-probe classical order).** Allow at most $N$ calls, a fresh probe with an arbitrary finite reference at each call, and a finite-outcome POVM measuring the entire output and that reference before the next call. Only a classical transcript and a hypothesis-independent private seed persist. Inputs and measurements may depend on their whole classical history. For every paired-block pair,

$$
\|P_1^{(N)}-P_0^{(N)}\|_1\le2\sqrt{1-(1-e^2)^N}.
$$

For exactly the $A,\sigma_t,Q$ of Theorem 337.1 with $e=t>0$ sufficiently small, the optimal distance in this model is $\Theta(\min\{1,e\sqrt N\})$, with absolute positive constants. Thus these same physical channels have coherent order $\min\{1,Ne\}$ and classical-feedback order $\min\{1,e\sqrt N\}$.

Proof. Fix a seed and a common history. The next input and POVM $(M_y)$ are identical under both hypotheses. Theorem 335.1 supplies output purifications $f_0,f_1$ of overlap at least $s_e$. Lifting the POVM to their purification space and applying Cauchy–Schwarz gives

$$
\sum_y\sqrt{p_0(y\mid h)p_1(y\mid h)}
\ge\sum_y|\langle f_0,(M_y\otimes I)f_1\rangle|
\ge|\langle f_0,f_1\rangle|\ge s_e.
$$

Factoring the two history laws therefore makes their affinity $\mathcal A_n=\sum_h\sqrt{P_0(h)P_1(h)}$ satisfy $\mathcal A_n\ge s_e\mathcal A_{n-1}$, hence $\mathcal A_N\ge s_e^N$. Zero-probability histories contribute zero. Include the seed in the transcript and average conditional affinities over its common law (integrating for a nonatomic seed); marginalizing it only contracts $L^1$. Cauchy–Schwarz applied to $(\sqrt{P_0}-\sqrt{P_1})(\sqrt{P_0}+\sqrt{P_1})$ gives $L^1\le2\sqrt{1-\mathcal A_N^2}$. Padding with trivial measurements handles early stopping.

For the matching lower use $|1\rangle$ as every probe and the fixed physical effect $E=(I-|f=1\rangle\langle f=1|\otimes Y)/2$, $Y=\left(\begin{smallmatrix}0&-i\\i&0\end{smallmatrix}\right)$, with complement $I-E$. In flag $f$ the output is $b_f(t)b_f(t)^*$, $b_f(t)=\sqrt{S_f(t)}|1\rangle/\sqrt{q_1}$. At zero its first entry is $u_f/\sqrt{q_1}$ and the derivative of its second is $-iw_f/[(u_f+v_f)\sqrt{q_1}]$. Thus the two first-outcome probabilities are $1/2$ and $1/2+\delta(t)$, with

$$
\delta'(0)=\frac{u_1w_1}{(u_1+v_1)q_1}=\frac13,\qquad
\delta(t)=t/3+O(t^2)>0.
$$

For $k=\lceil N/2\rceil$ use the finite binomial statistic $T_N(p)=\Pr\{\operatorname{Bin}(N,p)\ge k\}$. Differentiating its finite sum and telescoping gives

$$
T_N'(p)=N\binom{N-1}{k-1}p^{k-1}(1-p)^{N-k},\qquad T_N'(1/2)\ge c\sqrt N.
$$

For $0\le p-1/2\le c_2/\sqrt N$, $c_2\le1/8$, the derivative ratio to its value at $1/2$ is bounded below by an absolute positive constant: the two exponents differ by at most one, and $\log(1\pm2x)=\pm2x+O(x^2)$ gives a uniform lower bound for its logarithm. Integrate over the initial interval of length $\min\{\delta,c_2/\sqrt N\}$, using positivity of the remaining derivative. The threshold-event probability difference is at least $c'\min\{1,\delta\sqrt N\}$; its complement has the opposite difference. This proves the full $L^1$ lower and the stated order without a fixed-$N$ Taylor assumption.

## 339. Proof sources, existing audits and open boundary

The author's exact inputs are the [paired-block proof](../petz-paired-block-diamond-20261205/proof.txt), [coherent construction](../petz-paired-block-diamond-20261205/coherent-multicopy-separation.txt), and [classical-feedback proof](../petz-classical-readout-transfer-20261205/proof.txt). Their byte hashes, together with those of the existing audits, are in the [evidence manifest](../petz-paired-block-diamond-20261205/evidence-sha256.json). The [first independent Pro audit](../petz-paired-block-diamond-20261205/oracle-audit.txt) verifies the block inequality, ancillary bound and symmetric results and requests the tensor-factor clarification made in §336. The [separate Pro audit](../petz-classical-readout-transfer-20261205/oracle-audit.txt) verifies the fixed-pair decoder, positive phase coefficient and classical comparison, conditional on the first proof's overlap lemma; its unaudited equal-block prerequisite is supplied by §333 and the first audit. Its displayed intermediate phase inner-product coefficient has a typographical error: §337 retains the author's exact differentiated identity and the correct audited final coefficient $+1/(3\sqrt{26})$.

The existing [independent SSHX Codex audit](../petz-paired-block-diamond-20261205/independent-audit.json), available before staging, approves the exact first two proof hashes and independently checks the tensor factors, decoder, phase sign, Helstrom readout, supremum quantifiers and channel-query versus iid distinction. Its numerical diagnostics are supplementary, not proof inputs. The publishing agent typeset the supplied proofs using the repository writing and scoped-ingestion skills; no additional reviewer or tool construction was commissioned.

The finite classical policy/transcript/private-seed model is exemplified by [LiuWildProductProbes.lean](https://github.com/the-omega-institute/trureturing/blob/898d7c35838866b83dbbcd50b52fae0b78ba35e8/D5/S3/Quantum/ProcessReconstruction/LiuWildProductProbes.lean), using `Policy`, `Transcript`, `law` and `seededLaw`. Its `liu_wild_product_input_call_lower_bound` concerns a different channel pair and product-probe restrictions; the present bridge uses that classical query architecture with the actual Petz kernels proved above. It does not claim that this module formally proves the new Petz statements. [Requests #1363](https://github.com/the-omega-institute/trureturing-requests/issues/1363#issuecomment-7421822306) records the corresponding formalization target.

These are repository-derived ordinary mathematical proofs, with preserved authorship and independent review, not a historical-priority or Lean/kernel acceptance claim. No Lean was run. The exact $2e$ theorem requires paired joint blocks; the exact parallel formula additionally requires Hermitian overlap. Arbitrary joint-matrix finite-$e$ moduli beyond that pairing and the global ordinary-Petz entropy-loss constants, including unrestricted $C(2)$, remain open. The coherent phase theorem asserts no entropy-loss constant.

## 追加锚（本行以下为增补区）

## 340. All retained-rank-two references: the finite relative overlap

This append follows [#424](https://github.com/the-omega-institute/trureturing-source-theories/pull/424) at `504ed5b187a04221d9ad4a72d540b99f8f715458`. It closes the arbitrary-joint-matrix finite-$e$ gap recorded in §§334 and 339 and removes the paired-block restriction from the return and query bounds specified below. Existing statements and their historical scope remain unchanged.

**Theorem 340.1 (Physical partial-trace overlap without pairing).** Let $\Phi=\operatorname{Tr}_E$ on an arbitrary finite $E\otimes R$, with $R=\operatorname{supp}Q$ and $Q=\Phi(\sigma)$ of rank two. Let $A=\mathcal E_Q(\sigma)$ be the actual lifted spectral pinching and $e=\|A^{-1/2}(\sigma-A)A^{-1/2}\|_\infty<1$, with inverses on the support. Put $X=\sqrt\sigma$, $X_0=\sqrt A$, $D=X-X_0$, $s=\sqrt{1-e^2}$ and $b=1-s$. Then

$$
\Phi(D^2)\preceq2bQ,\qquad
\Phi\bigl((X_0X+XX_0)/2\bigr)\succeq sQ.
$$

Ambient singularity, unequal environmental block supports and nonproduct joint support are allowed. No pairing or commutation of a source marginal with $Q$ is assumed. If $Q$ is scalar, its spectral pinching is the identity, so $A=\sigma$ and $e=0$; no artificial basis split is introduced.

Proof. For nonscalar $Q$ use its actual spectral sectors and write

$$
\sigma=\begin{pmatrix}A_1&W\\W^*&A_2\end{pmatrix},\quad
A=\operatorname{diag}(A_1,A_2),\quad q_i=\operatorname{Tr}A_i,\quad
X=\begin{pmatrix}u&B\\B^*&v\end{pmatrix},\quad X_0=\operatorname{diag}(a,d).
$$

Here $a=\sqrt{A_1}$, $d=\sqrt{A_2}$. Positivity puts $W:S_2\to S_1$, where $S_i=\operatorname{supp}A_i\subseteq E$. The relative bound gives $WA_2^{-1}W^*\preceq e^2A_1$ and its reversal, and $(1-e)A\preceq\sigma\preceq(1+e)A$. Thus $\operatorname{supp}\sigma=\operatorname{supp}A=S_1\oplus S_2$; all block inverses below are strictly positive there. The block $B:S_2\to S_1$ is rectangular when the supports have different dimensions. Since $a^2=u^2+BB^*$ and $d^2=v^2+B^*B$, square-root monotonicity gives $a\succeq u>0$, $d\succeq v>0$.

Schur complementation and square-root compression give

$$
(\sigma^{-1})_{11}=(A_1-WA_2^{-1}W^*)^{-1}\preceq s^{-2}a^{-2},\qquad
(X^{-1})_{11}\preceq\sqrt{(\sigma^{-1})_{11}}\preceq s^{-1}a^{-1}.
$$

But $(X^{-1})_{11}=(u-Bv^{-1}B^*)^{-1}$. Inversion and the reversed-index argument prove the exact two Schur slacks

$$
u-sa\succeq Bv^{-1}B^*,\qquad v-sd\succeq B^*u^{-1}B.
$$

Equivalently, putting $T_1=u-Bv^{-1}B^*>0$ and $C_1=A_1-WA_2^{-1}W^*$ gives $s^2a^2\preceq C_1=T_1(I+Bv^{-2}B^*)^{-1}T_1\preceq T_1^2$, so square-root monotonicity again gives $T_1\succeq sa$. No ambient pseudoinverse comparison or squaring of a noncommuting order inequality is used.

Set $\alpha=\operatorname{Tr}a(u-sa)$, $\beta=\operatorname{Tr}d(v-sd)$ and $z=\operatorname{Tr}B^*B$. Pairing the two Schur slacks with $a,d$ and using $a\succeq u$, $d\succeq v$ under positive trace pairings gives the two diagonal trace bounds

$$
\begin{aligned}
\alpha&\ge\operatorname{Tr}uBv^{-1}B^*=\|u^{1/2}Bv^{-1/2}\|_{\rm HS}^2,\\
\beta&\ge\operatorname{Tr}vB^*u^{-1}B=\|u^{-1/2}Bv^{1/2}\|_{\rm HS}^2.
\end{aligned}
$$

The Hilbert–Schmidt inner product of these two maps $S_2\to S_1$ is $\operatorname{Tr}v^{-1/2}B^*Bv^{1/2}=z$. Hence $\alpha\beta\ge z^2$. These are trace bounds, not order assertions about noncommuting products.

For $L_1=a-u\succeq0$ and $L_2=d-v\succeq0$,

$$
z=\operatorname{Tr}L_1^2+2\operatorname{Tr}uL_1
=\operatorname{Tr}L_2^2+2\operatorname{Tr}vL_2,\qquad
\|(D^2)_{12}\|_1=\|L_1B+BL_2\|_1\le2z\le2\sqrt{\alpha\beta}.
$$

The exact diagonal traces are

$$
\operatorname{Tr}(D^2)_{11}=2(q_1-\operatorname{Tr}au)=2bq_1-2\alpha,\qquad
\operatorname{Tr}(D^2)_{22}=2(q_2-\operatorname{Tr}dv)=2bq_2-2\beta.
$$

For the actual embeddings $U_i:S_i\hookrightarrow E$, the physical off-diagonal entry is $c=\operatorname{Tr}_E[U_1(D^2)_{12}U_2^*]$, with $|c|\le\|(D^2)_{12}\|_1$. Therefore

$$
2bQ-\Phi(D^2)=\begin{pmatrix}2\alpha&-c\\-\bar c&2\beta\end{pmatrix}\succeq0.
$$

Both its diagonals and determinant are nonnegative. Finally the genuine complete marginal matrices satisfy $\Phi(\sigma)=\Phi(A)=Q$, including $\operatorname{Tr}_E W=0$. Thus $\Phi(D^2)=2Q-\Phi(X_0X+XX_0)$ proves the second inequality. An off-diagonal trace of $X_0X$ was not assumed to vanish. The proved order is after the physical partial trace; no general joint order $D^2\preceq2bA$ is asserted.

## 341. Sharp unrestricted return and complete diamond moduli

**Theorem 341.1 (Exact global supremum).** In Theorem 340.1's full physical class, the supported ordinary Petz channels

$$
\mathcal R_\sigma(P)=X(I_E\otimes Q^{-1/2}PQ^{-1/2})X,\qquad
\mathcal R_A(P)=X_0(I_E\otimes Q^{-1/2}PQ^{-1/2})X_0
$$

obey $\|\mathcal R_\sigma-\mathcal R_A\|_\diamond\le2e$. At every fixed $0<e<1$,

$$
\sup_{\rm physical}\|\mathcal R_\sigma-\mathcal R_A\|_\diamond
=\sup_{\rm physical,\,P}\|\mathcal R_\sigma(P)-\mathcal R_A(P)\|_1=2e.
$$

The return supremum is unchanged if references and actual sources are faithful and $[P,Q]\ne0$. These are global suprema, not equality for each fixed reference pair or each fixed $P,Q$. All norms are full trace norms, with maximum two. A specified source retains its actual $P=\Phi(\rho)$ and, for finite-loss claims, $\operatorname{supp}\rho\subseteq\operatorname{supp}\sigma$.

Proof. For every finite ancilla $C$ and density $P$ on $R\otimes C$, put $K=(Q^{-1/2}\otimes I_C)P(Q^{-1/2}\otimes I_C)$ and

$$
F=(X\otimes I_C)(I_E\otimes\sqrt K),\qquad
F_0=(X_0\otimes I_C)(I_E\otimes\sqrt K).
$$

The actual common marginal gives $\|F\|_{\rm HS}^2=\|F_0\|_{\rm HS}^2=\operatorname{Tr}K(Q\otimes I_C)=1$. Tensoring Theorem 340.1 with $I_C$ and pairing with $K\succeq0$ yields

$$
\|F-F_0\|_{\rm HS}^2=\operatorname{Tr}K(\Phi(D^2)\otimes I_C)\le2b,\qquad
\operatorname{Re}\operatorname{Tr}F_0^*F\ge s.
$$

Vectorization gives unit purifications of the actual extended-channel outputs $FF^*,F_0F_0^*$. The pure-state trace formula and partial-trace contraction bound their distance by $2\sqrt{1-|\operatorname{Tr}F_0^*F|^2}\le2e$. This covers entangled and singular inputs without factoring $\sqrt K$ or requiring $I_E\otimes K$ to preserve the joint support. Jordan decomposition covers all Hermitian tests; the extra-ancilla test $\left(\begin{smallmatrix}0&Z\\Z^*&0\end{smallmatrix}\right)$ has norm $2\|Z\|_1$, before and after the off-diagonal channel application, and covers arbitrary tests. This proves the full diamond upper.

For sharpness reuse §333's physical flags: for $0<q<1/4$, let $S_\pm=\left(\begin{smallmatrix}q&\pm e\sqrt{q(1-q)}\\\pm e\sqrt{q(1-q)}&1-q\end{smallmatrix}\right)$, $\sigma=(S_+\oplus S_-)/2$ and $A=(\operatorname{diag}(q,1-q)\oplus\operatorname{diag}(q,1-q))/2$. The references are faithful, have actual $Q=\operatorname{diag}(q,1-q)$, the stated spectral pinching, and exact relative norm $e$. For $\rho=(P\oplus P)/2$, $P=|0\rangle\langle0|$, one has $\mathcal R_A(P)=\rho$, and Cayley–Hamilton's $\sqrt S=(S+\sqrt{\det S}I)/\sqrt{1+2\sqrt{\det S}}$ gives

$$
\|\mathcal R_\sigma(P)-\mathcal R_A(P)\|_1
=\frac{2e\sqrt{1-q}}{\sqrt{1+2\sqrt{q(1-q)(1-e^2)}}}\longrightarrow2e.
$$

Let $|+\rangle=(|0\rangle+|1\rangle)/\sqrt2$, $P_t=(1-t)|0\rangle\langle0|+t|+\rangle\langle+|$ and $\rho_t=(P_t\oplus P_t)/2$. For $0<t<1$ these sources and marginals are faithful, $\Phi(\rho_t)=P_t$ and $[P_t,Q]\ne0$. Channel contraction changes the return difference by at most $4t$. Taking $t=q\downarrow0$ proves faithful noncommuting sharpness and the diamond supremum. At $e=0$ the channels coincide.

The supported-channel convention matters: $R=\operatorname{supp}Q$. On a larger retained space, unrelated trace-preserving completions outside that support are not covered. The canonical reference-reset completions are covered: cross blocks are killed, supported input mass $p$ contributes at most $2ep$, and complementary mass $1-p$ contributes at most $e(1-p)$, since $-eA\preceq\sigma-A\preceq eA$ implies $\|\sigma-A\|_1\le e$. This argument also holds with an ancilla.

At the optional exact endpoint $e=1$, the trivial upper is two and its supremum is two. Mix orthogonal environmental flag groups with weights $1-\eta,\eta$: a faithful $e'<1$ family above and its singular $e=1$ version, with the same $q,Q$. Their pinching is the corresponding direct sum and their relative norm is exactly one. A source wholly in the faithful group with actual rare marginal $P$ is supported in the total reference. Both returns can nevertheless populate both groups. Writing $\Delta_j$ for the normalized group's return difference, orthogonality gives exactly

$$
\|(1-\eta)\Delta_{e'}\oplus\eta\Delta_1\|_1
=(1-\eta)\|\Delta_{e'}\|_1+\eta\|\Delta_1\|_1
\ge(1-\eta)\|\Delta_{e'}\|_1.
$$

Let $q\downarrow0$, $e'\uparrow1$, $\eta\downarrow0$. This proves the endpoint without a common-support inverse argument or a claim that the singular-group return vanishes. Faithful references cannot have exact $e=1$ in this two-sector class.

## 342. Full-class query transfer with the same physical overlap condition

Use §336's actual canonical dilations, whose output is $(E\otimes R)\otimes E_{\rm copy}$ and which trace out only $E_{\rm copy}$. Their overlap now satisfies, without pairing,

$$
M=Q^{-1/2}\Phi(X_0X)Q^{-1/2},\qquad \|M\|\le1,\qquad \operatorname{Re}M\succeq sI.
$$

**Corollary 342.1 (Unrestricted coherent and classical orders).** For all reference pairs in Theorem 340.1 and integers $N\ge1$, every coherent parallel or adaptive $N$-call experiment with arbitrary finite quantum memory and common controls has distance at most $2\min\{1,Ne\}$. The supremum over the full physical class has order $\min\{1,Ne\}$ uniformly for $0<e<1$.

For fresh probes with arbitrary one-call references, immediate finite-outcome measurement of the entire output and reference, and only a classical transcript and hypothesis-independent private seed retained, every common classical-feedback policy with at most $N$ calls obeys

$$
\|P_1^{(N)}-P_0^{(N)}\|_1\le2\sqrt{1-(1-e^2)^N}.
$$

The full-class classical-feedback supremum has order $\min\{1,e\sqrt N\}$. For the same fixed-$Q$ asymmetric physical pair of §§337–338, the coherent and classical orders remain respectively $\min\{1,Ne\}$ and $\min\{1,e\sqrt N\}$ for small $e$. These lower bounds are class or explicit-witness statements, not bounds for every pair.

Proof. The complete one-call bound telescopes over channel slots and common CPTP controls to give the coherent upper. At each common classical history and seed, the complete one-call purifications give conditional outcome affinity at least $s$. Factoring the conditional probabilities yields transcript affinity $\mathcal A_N\ge s^N$, including zero-mass histories; averaging over a common seed and discarding it preserves the bound. Classical Cauchy–Schwarz gives $L^1\le2\sqrt{1-\mathcal A_N^2}$. This is precisely §338's proof with Theorem 341.1 replacing its paired prerequisite. Persistent quantum memory or entanglement across probes is outside this classical model.

The lower witnesses need no change: §337's two flag matrices $A_f=\operatorname{diag}(1,4)/15,\operatorname{diag}(1,9)/15$ with upper perturbations $2it/15,-2it/15$ have actual $Q=\operatorname{diag}(2,13)/15$ and $e=|t|$. The physical encoder/decoder gives $\lambda(t)=1+it/(3\sqrt{26})+O(t^2)$; encoded parallel GHZ or sequential coherent memory attains $|\lambda(t)^N-1|$. Truncating calls as in §337 gives the coherent matching order, and $N=\lfloor3\pi\sqrt{26}/t\rfloor$ has $Ne^2\to0$ while distance tends to two. The actual binary measurement in §338 gives probabilities $1/2$ and $1/2+t/3+O(t^2)$; its binomial threshold proves the classical matching order. For the class suprema above a fixed small-$e$ cutoff, the symmetric one-call witnesses give constant lower bounds. All these witnesses belong to the full physical class.

**Corollary 342.2 (Symmetric exact parallel supremum and adaptive order).** Impose the same extra physical condition as §336,

$$
\Phi([X_0,X])=0\quad\Longleftrightarrow\quad M=M^*.
$$

Then, over all such retained-rank-two references with arbitrary finite environments,

$$
\sup_{\rm Hermitian\ overlap}\|\mathcal R_\sigma^{\otimes N}-\mathcal R_A^{\otimes N}\|_\diamond
=2\sqrt{1-(1-e^2)^N}.
$$

Every adaptive experiment in this subclass has distance at most

$$
2\sqrt{1-\bigl[\max\{0,1-N(1-s)\}\bigr]^2},
$$

and its class supremum has order $\min\{1,e\sqrt N\}$. The adaptive formula is an upper, not an exact optimum.

Proof. Theorem 340.1 and Hermiticity give $sI\preceq M\preceq I$. Thus $M^{\otimes N}\succeq s^NI$ proves the parallel upper. The same physical rare-weight flags satisfy this condition and, by §336's exact orthogonal-flag sum, give $2\sqrt{1-c(q)^{2N}}$ with $c(q)\to s$, proving the supremum. In the purified adaptive argument each overlap change is a matrix element of $M-I$, bounded by $\|M-I\|\le1-s$. The final overlap is at least $\max\{0,1-N(1-s)\}$, proving the upper and the stated order together with the parallel lower. The sufficient environmental-unitary symmetry of §336 remains sufficient without a paired decomposition. The weaker condition $\operatorname{Re}M\succeq sI$ alone does not justify this adaptive estimate; the asymmetric witness rules out dropping Hermiticity.

For any fixed one-call input, including a finite retained reference, the two output states have root fidelity at least $s$. Their iid $N$-copy distance is therefore at most $2\sqrt{1-(1-e^2)^N}$ even with a collective measurement, without the Hermitian-overlap hypothesis. This fixed-input iid assertion is distinct from entangled channel inputs or persistent coherent memory.

## 343. Supplied proof, independent reviews and entropy-loss boundary

The original authoring artifact is the [SSHX research proof](../petz-finite-relative-return-20261205/proof.txt), with the author's [result/provenance receipt](../petz-finite-relative-return-20261205/research-result.json) and supplementary [verification script](../petz-finite-relative-return-20261205/verify.py) and [output](../petz-finite-relative-return-20261205/verification.txt). Its fixed source pins are main `898d7c35838866b83dbbcd50b52fae0b78ba35e8` and Theory `d5927505341dd344fcdfaa698926507354e2c67b`, §§327–334; sharpness is credited to §333.1. The [operational transfer and endpoint clarification](../petz-finite-relative-return-20261205/complete-query-transfer.txt) records the ancillary extension and the orthogonal-flag trace sum. The publishing agent typeset these supplied arguments using the native writing and scoped-ingestion skills, retaining #424's query witnesses and provenance rather than claiming their authorship.

The pre-existing [independent Codex audit](../petz-finite-relative-return-20261205/independent-audit.json) approves the exact proof hash, unequal supports, complete diamond corollary and all stated query transfers. The separate [GPT Pro referee response](../petz-finite-relative-return-20261205/oracle-audit.txt), requested through `oracle/chrono-chatgpt-pro-pool`, accepts the strict theorem and ancillary extension. Its qualification of the optional endpoint is retained verbatim in that artifact; §341 explicitly supplies the stronger orthogonal-flag sum, not an assumption that source support suppresses singular-group returns. Its warning that stronger query bounds require their extra hypotheses is respected by §342's Hermitian condition. No additional reviewer was commissioned. The [byte manifest](../petz-finite-relative-return-20261205/evidence-sha256.json) pins all supplied evidence. [Requests #1363 registration](https://github.com/the-omega-institute/trureturing-requests/issues/1363#issuecomment-7422132583) records this target.

These are repository-derived ordinary mathematical results, not a historical-priority, Lean/kernel, frozen-ledger or official entropy-score acceptance claim. No Lean was run. The actual entropy-loss scores $C(2)$ and $C(3)$ remain open: the sharp comparison is between $\mathcal R_\sigma(P)$ and $\mathcal R_A(P)$, not the source-recovery error divided by $\Delta=D(\rho\|\sigma)-D(P\|Q)$. Any entropy-loss transfer must keep the actual $\rho,P,Q$ and §329.1's noncommuting coherence term; no commuting entropy identity is extended here.

## 追加锚（本行以下为增补区）

## 344. Near-six actual Petz data with a collective obstruction

This batch continues Theory `83359950ec20b4fba56397e56bafc283906e3a7b` after §343. That section's entropy-loss boundary describes its own return-comparison increment. Here the actual source, original entropy loss and genuinely recomputed compressed benchmark are treated together. Sections 345–348 prove the construction and its dimension order; §349 limits the separate conditional strict-excess transfer. Earlier bytes and claims remain historical.

Use retained-first order, natural logarithms, $D(\rho\|\sigma)=\operatorname{Tr}\rho(\log\rho-\log\sigma)$, root fidelity $F(\rho,\sigma)=\|\sqrt\rho\sqrt\sigma\|_1$, Bures distance $d_B=\sqrt{2-2F}$ and half-trace distance $d_{\rm tr}=\|\rho-\sigma\|_1/2$. For $P=\operatorname{Tr}_E\rho$ and faithful $Q=\operatorname{Tr}_E\sigma$, the ordinary return and original loss mean exactly

$$
Y=\mathcal R_{\sigma,Q}(P)=\sigma^{1/2}(Q^{-1/2}PQ^{-1/2}\otimes I_E)\sigma^{1/2},\qquad
\Delta=D(\rho\|\sigma)-D(P\|Q).
$$

**Theorem 344.1 (Near-six recomputed-benchmark obstruction).** Fix $0<a<6$ and $\lambda>0$, and choose fixed $b>0$ with $6/(1+b)>6-a$. There are faithful pairs $(\rho_m,\sigma_m)$ with retained dimension two and environment dimension $4m$, and $N_m=\lfloor\lambda/\Delta_m\rfloor$, such that

$$
0<\Delta_m\longrightarrow0,\qquad N_m\Delta_m\longrightarrow\lambda,\qquad
\frac{\|\rho_m-Y_m\|_1^2}{\Delta_m}\longrightarrow\frac6{1+b}>6-a.
$$

Erasing the added labels retains a two-dimensional environment, reduces the actual loss from $(1+b)\Delta_{C,m}$ to $\Delta_{C,m}$, and increases the one-copy score eventually, its limit becoming six. The completed ordinary reference decoder restores the benchmark exactly and reconstructs the source with full trace error $o(\sqrt{\Delta_m})$.

For each copy $1\le r\le N_m$, allow an arbitrary CPTP environment encoder $T_{m,r}:\mathcal B(E_m)\to\mathcal B(K_{m,r})$, with $\dim K_{m,r}\le k_m$, and put $M_{m,r}=\operatorname{id}_R\otimes T_{m,r}$. These maps act independently across copies and may differ and mix the original core flags with all labels. Define the genuine recomputed benchmarks

$$
\sigma_{m,r}'=M_{m,r}\sigma_m,\qquad
Z_{m,r}=\mathcal R_{\sigma_{m,r}',Q_m}(P_m),\qquad
\widehat\rho_m=\bigotimes_{r=1}^{N_m}M_{m,r}\rho_m,\qquad
\widehat Z_m=\bigotimes_{r=1}^{N_m}Z_{m,r}.
$$

Every common CPTP reverse decoder $\mathcal D_m$, receiving **all** retained registers and encoded output registers, has error

$$
\eta_m=\max\left\{
 d_{\rm tr}(\mathcal D_m\widehat\rho_m,\rho_m^{\otimes N_m}),\qquad
 d_{\rm tr}(\mathcal D_m\widehat Z_m,Y_m^{\otimes N_m})\right\}.
$$

Set

$$
c_0=e^{-3\lambda/[4(1+b)]},\qquad c_1=e^{-b\lambda/[4(1+b)]},\qquad
g=\sqrt{2-2c_0c_1}-\sqrt{2-2c_0}>0.
$$

If $k_m=o(m)$, then $\liminf_m\eta_m\ge g^2/8$, uniformly over these encoders and common collective decoders. More generally, $\limsup_m\eta_m\le\eta_0<g^2/8$ requires

$$
\liminf_m\frac{k_m}{m}\ge
\frac{3(1+b)}{128b\lambda}\bigl(g-2\sqrt{2\eta_0}\bigr)^2>0.
$$

On the explicit core schedule $\tau_m=m^{-2}$, $\epsilon_m=2^{-m}/m$, with the faithful smoothing below, $\Delta_m\sim3(1+b)4^{-m}/m^2$. Consequently, for every fixed target $\eta_0<g^2/8$, the necessary and sufficient order of the maximum per-copy environment dimension is $\Theta(\log(1/\Delta_m))$. Sufficiency retains the original $4m$ dimensions and has zero reverse error. This is a sharp order statement, not an optimal constant or an exact deficiency formula.

Proof. The physical construction is in §§345–346, the uniform estimate for recomputation in §347, and the collective bounds in §348.

## 345. The original two-flag core on an explicit schedule

Put $p=(1,1)/\sqrt2$, $P=pp^*$, $Q_\tau=\operatorname{diag}(1-\tau,\tau)$ and $C=\left(\begin{smallmatrix}1&1\\1&0\end{smallmatrix}\right)$. For flag signs $s=\pm1$, take

$$
B_s=Q_\tau^{1/2}(I/2+s\epsilon C)Q_\tau^{1/2},\qquad
\sigma_C=\bigoplus_{s=\pm1}B_s,\qquad \rho_C=\bigoplus_{s=\pm1}P/2.
$$

For small $\epsilon>0$ and $0<\tau<1/2$, the reference is faithful, $\sum_sB_s=Q_\tau$, and the actual return blocks are $y_sy_s^*$ with $y_s=B_s^{1/2}Q_\tau^{-1/2}p$.

**Lemma 345.1 (Uniform true-loss and witness asymptotics).** On $\tau_m=m^{-2}$, $\epsilon_m=2^{-m}/m$, the actual pure-source core satisfies

$$
\Delta_C\sim3\epsilon_m^2,\qquad
\|\rho_C-Y_C\|_1^2\sim18\epsilon_m^2,\qquad
1-F(\rho_C,Y_C)\sim\tfrac94\epsilon_m^2.
$$

These hold after a faithful smoothing $P\mapsto P_{\mu_m}=(1-\mu_m)P+\mu_m I/2$ with $\mu_m>0$ chosen as below.

Proof. Let $x=(1-\tau)/2$, $y=\tau/2$, $A_0=\operatorname{diag}(x,y)$ and $H_0=\left(\begin{smallmatrix}2x&2\sqrt{xy}\\2\sqrt{xy}&0\end{smallmatrix}\right)$. Cancellation of source entropies and the two flag signs gives the exact original loss

$$
\Delta_C=-\tfrac12\sum_{s=\pm1}\langle p,[\log(A_0+s\epsilon H_0)-\log A_0]p\rangle.
$$

Write $R_t=(A_0+tI)^{-1}$ and $L_\tau=\int_0^\infty\langle p,R_tH_0R_tH_0R_tp\rangle\,dt$. Since $H_0=A_0^{1/2}(2C)A_0^{1/2}$, $K_t=R_t^{1/2}H_0R_t^{1/2}$ has norm at most $2\|C\|$. The averaged inverse increment, in normalized coordinates, is exactly $\epsilon^2K_t^2(I-\epsilon^2K_t^2)^{-1}$. Integrating its positive order bounds in the logarithm resolvent proves, uniformly in $\tau$,

$$
\epsilon^2 L_\tau\le\Delta_C\le
\frac{\epsilon^2L_\tau}{1-4\epsilon^2\|C\|^2}.
$$

For $r_x=(x+t)^{-1}$, $r_y=(y+t)^{-1}$, the $00,11,01$ entries of $R_tH_0R_tH_0R_t$ are respectively

$$
4x^2r_x^3+4xy r_x^2r_y,\qquad
4xy r_xr_y^2,\qquad4x\sqrt{xy}r_x^2r_y.
$$

The first diagonal term contributes exactly one to $L_\tau$. The second diagonal contributes $2xy\int r_xr_y^2dt\to2$, by $t=yu$ and domination by $2(1+u)^{-2}$. The remaining terms vanish since $\int r_x^2r_y dt=O(1+|\log y|)$. Thus $L_\tau\to3$, and the displayed uniform remainder proves the true-loss asymptotic on the stated schedule without exchanging an uncontrolled Taylor remainder with spectral collapse.

For the return columns, put $z=\sqrt{\tau/(1-\tau)}$. The Sylvester derivative of the square root gives

$$
y_s=\frac p{\sqrt2}+s\epsilon v_\tau+O(\epsilon^2/\sqrt\tau),\qquad
v_\tau=\left(\tfrac12+\frac1{1+z},\frac z{1+z}\right).
$$

The uniform remainder follows from §347's root estimate applied to the original flags. Here $\epsilon_m/\sqrt{\tau_m}=2^{-m}\to0$. The differentiated block has trace norm $\sqrt2\|v_\tau\|$, because the eigenvalues of $pv_\tau^*+v_\tau p^*$ are $\langle p,v_\tau\rangle\pm\|v_\tau\|$. Summing the two blocks gives squared coefficient $8\|v_\tau\|^2\to18$. For small parameters the real overlaps are positive, and both concatenated amplitudes are unit vectors. Hence $1-F_C=\frac12\sum_s\|y_s-p/\sqrt2\|^2\sim\epsilon_m^2\|v_{\tau_m}\|^2\sim9\epsilon_m^2/4$.

At each finite core choose $\mu_m>0$ so that $\mu_m\le\epsilon_m^2/m$ and continuity of the actual entropy difference gives $|\Delta_C(P_{\mu_m})-\Delta_C(P)|\le\epsilon_m^2/m$. The source and its retained marginal are then faithful. The source and ordinary return each change by at most $2\mu_m$ in full trace norm, by CPTP contraction, also for every recomputed encoded return: its reference is fixed and the Petz map is CPTP on the retained input. Their Bures shifts are $O(\sqrt{\mu_m})=o(\epsilon_m)$ uniformly in the encoder. All three asymptotics survive. The actual retained reference $Q_{\tau_m}$ remains faithful at every finite $m$ while its smaller eigenvalue vanishes.

## 346. Exact label loss and one-copy improvement

For $m\ge2$ use $2m$ signed labels $(j,s)$, $1\le j\le m$, and set

$$
S_m=\sum_{j=1}^m4^j,\qquad
\beta_{j,s}=\frac{4^j}{2S_m},\qquad
f_{j,s}=s t_m2^{-j},\qquad \alpha_{j,s}=\beta_{j,s}(1+f_{j,s}).
$$

**Proposition 346.1 (Exact positive loss with negligible trace residual).** For every fixed $b>0$ and all sufficiently large $m$, there is $0<t_m\le1/m$ with $D(\alpha_m\|\beta_m)=b\Delta_{C,m}$ exactly. The faithful physical pairs

$$
\rho_m=\rho_{C,m}\otimes\alpha_m,\qquad
\sigma_m=\sigma_{C,m}\otimes\beta_m
$$

have $P_m=P_{\mu_m}$, $Q_m=Q_{\tau_m}$, $Y_m=Y_{C,m}\otimes\beta_m$ and $\Delta_m=(1+b)\Delta_{C,m}$. They have the one-copy properties of Theorem 344.1.

Proof. The signed mean is zero. Direct geometric sums give

$$
V_m=\mathbb E_\beta f^2=\frac{mt_m^2}{S_m},\qquad
\beta_*:=\sup_{u>0}u^2\Pr_\beta(|f|>u)\le\frac{4t_m^2}{3S_m},\qquad
\frac{(\mathbb E_\beta|f|)^2}{V_m}
=\frac3m\frac{2^m-1}{2^m+1}.
$$

With $h(v)=((1+v)\log(1+v)+(1-v)\log(1-v))/2$, one has $h''(v)=1/(1-v^2)$. Thus $\delta_m(t)=\sum_j4^jh(t2^{-j})/S_m$ is continuous, strictly increasing for $t>0$, starts at zero and satisfies $\delta_m(1/m)\ge1/(2mS_m)>3\,4^{-m}/(8m)$. By §345, this exceeds $b\Delta_{C,m}\sim3b4^{-m}/m^2$ eventually. The exact choice follows. Uniform Taylor estimates on $|f|\le1/(2m)$ yield

$$
\delta_m\sim V_m/2,\qquad
1-F(\alpha_m,\beta_m)\sim V_m/8,\qquad
N_mV_m\longrightarrow\frac{2b\lambda}{1+b}.
$$

Tensor additivity of the actual relative entropies proves the exact loss identity; the ordinary block formula proves the exact benchmark factorization. Erasing labels leaves $(\rho_C,\sigma_C)$ and the recomputed return $Y_C$. Its completed ordinary reference decoder is $D_m(W)=W\otimes\beta_m$. Consequently $D_m(Y_C)=Y_m$ exactly, while

$$
\|D_m(\rho_C)-\rho_m\|_1=\mathbb E_\beta|f|
=o(\sqrt{\Delta_m}).
$$

The half-trace error is half this expression. Also $|\|\rho_m-Y_m\|_1-\|\rho_C-Y_C\|_1|\le\mathbb E_\beta|f|$. The original score therefore tends to $6/(1+b)$ and the erased score to six; strict improvement follows eventually. The full environment consists of two core flags times $2m$ labels, hence has dimension $4m$.

## 347. Uniform control of the genuinely recomputed benchmark

**Lemma 347.1 (Arbitrary physical core mixing).** For every environment encoder $T$, let $M=\operatorname{id}_R\otimes T$, $\Omega=M(\rho_C\otimes\beta_m)$ and $Z=\mathcal R_{M\sigma_m,Q_m}(P_m)$. Uniformly in the encoder, its finite output dimension and its output spectrum,

$$
1-F(\Omega,Z)\le(\tfrac94+o(1))\epsilon_m^2.
$$

Proof. First take the pure $P$. Put $T_s=T(|s\rangle\langle s|\otimes\beta_m)$, $\omega=(T_++T_-)/2$ and $J=T_+-T_-$. Then $-2\omega\preceq J\preceq2\omega$, and linearity gives the actual compressed reference and unperturbed-label source

$$
M\sigma_m=A+\epsilon H,\quad A=Q\otimes\omega,\quad
H=(Q^{1/2}CQ^{1/2})\otimes J,\quad \Omega=P\otimes\omega.
$$

Restrict to $\mathbb C^2\otimes\operatorname{supp}\omega$, which supports both $T_s$. There $H=A^{1/2}KA^{1/2}$ with $\|K\|\le2\|C\|$. Write $X_\epsilon=\sqrt{A+\epsilon H}$, $X_0=\sqrt A$, $V=|Q^{-1/2}p\rangle\otimes I$ and $F_\epsilon=X_\epsilon V$, $F_0=X_0V$. Their left Grams are exactly $Z,\Omega$, and the actual marginal $Q$ makes both Hilbert–Schmidt norms one. The amplitude overlap therefore gives

$$
1-F(Z,\Omega)\le\tfrac12\|F_\epsilon-F_0\|_{\rm HS}^2.
$$

For $|\epsilon|\|K\|\le1/2$, the root resolvent identity is

$$
X_\epsilon-X_0=\epsilon L-\epsilon^2R_\epsilon,\qquad
L=\frac1\pi\int_0^\infty t^{1/2}(A+tI)^{-1}H(A+tI)^{-1}\,dt,
$$

$$
R_\epsilon=\frac1\pi\int_0^\infty t^{1/2}(A+tI)^{-1}H
(A+\epsilon H+tI)^{-1}H(A+tI)^{-1}\,dt.
$$

Since $A+\epsilon H\succeq A/2$, the middle product is at most $2HA^{-1}H\preceq2\|K\|^2A$. The scalar root derivative integral then gives $0\preceq R_\epsilon\preceq\|K\|^2\sqrt A$. Eigenvalue monotonicity yields $\|R_\epsilon\|_{\rm HS}\le\|K\|^2$ since $\operatorname{Tr}A=1$, and hence $\|R_\epsilon V\|_{\rm HS}=O(\tau^{-1/2})$. This bound has no dependence on the smallest positive eigenvalue of $\omega$.

For the linear term solve $X_0L+LX_0=H$. In an eigenbasis of $\omega$, write its eigenvalues as $x_j^2>0$, $J_{jk}=x_jx_kK'_{jk}$, $\|K'\|\le2$, and $z=\sqrt{q_1/q_0}$. Direct substitution gives

$$
\|LV\|_{\rm HS}^2=\frac12\sum_{j,k}|J_{jk}|^2
\left[\left(\frac1{x_j+x_k}+\frac1{x_j+zx_k}\right)^2
+\frac{z^2}{(zx_j+x_k)^2}\right]\le\frac92+2z^2.
$$

Indeed, increase the second reciprocal in the square to $1/x_j$ and symmetrize $j,k$. With $u=x_j/(x_j+x_k)$, $v=1-u$, the needed scalar inequality is

$$
v^2(1+u)^2+u^2(1+v)^2\le\tfrac94(u^2+v^2).
$$

Writing $w=uv\in[0,1/4]$, this is $1+2w^2\le(9/4)(1-2w)$, whose difference is decreasing and zero at $1/4$. It gives the symmetrized bound $(9/8)(x_j^2+x_k^2)$. The remaining term is at most $z^2x_j^2$. Now $|K'_{jk}|^2$ is symmetric, each row sums to at most four, and $\sum_jx_j^2=1$, proving the claimed derivative bound.

Thus the amplitude remainder is $O(\epsilon^2/\sqrt\tau)=o(\epsilon)$ on the explicit schedule, and $1-F(Z,\Omega)\le(9/4+o(1))\epsilon_m^2$. Faithful smoothing changes both states by $O(\sqrt{\mu_m})=o(\epsilon_m)$ in Bures distance, uniformly by §345's two CPTP contraction arguments. It preserves the estimate. In particular $Z$ is computed from $M\sigma_m$ itself; no covariance assertion $Z=MY_m$ is used.

## 348. Collective reverse lower bound and logarithmic dimension order

**Proposition 348.1 (Dimension estimate and common-decoder bound).** The estimates of Theorem 344.1 hold for the actual compressed source and recomputed benchmark, with different encoders on different copies allowed.

Proof. For one encoder let $\theta_\ell=M(\rho_C\otimes|\ell\rangle\langle\ell|)$, where $\ell$ ranges over signed labels. These are densities on dimension $d_{\rm out}\le2k_m$. Write $\Omega=\sum_\ell\beta_\ell\theta_\ell$, $X=\sum_\ell\beta_\ell f_\ell\theta_\ell$, so $M\rho_m=\Omega+X$. For an effect $B$, set $p=\operatorname{Tr}B\Omega$, $x=\operatorname{Tr}BX$. Since $\theta_\ell\preceq I$, the layer-cake tail estimate $\mathbb E_\beta[|f|\mathbf1_{|f|>u}]\le2\beta_*/u$ gives

$$
|x|\le up+\frac{2\beta_*}{u}\operatorname{Tr}B,\qquad
\frac{x^2}{p}\le8\beta_*\operatorname{Tr}B.
$$

If $p=0$, positivity and all $\beta_\ell>0$ force $\operatorname{Tr}B\theta_\ell=0$ for every $\ell$, hence $x=0$; its quotient is defined as zero. Sum over any POVM. The measured squared square-root difference is at most $\sum x_y^2/p_y\le8\beta_*d_{\rm out}$. The variational characterization of quantum root fidelity therefore proves $1-F(\Omega+X,\Omega)\le4\beta_*d_{\rm out}$.

Multiplicativity for the distinct encoders and $1-\prod_rF_r\le\sum_r(1-F_r)$ give

$$
d_B\left(\widehat\rho_m,\bigotimes_r\Omega_{m,r}\right)
\le\sqrt{\frac{64}{3}\frac{N_mV_m k_m}{m}}.
$$

Lemma 347.1 is uniform in $r$, so $N_m\epsilon_m^2\to\lambda/[3(1+b)]$ yields

$$
\liminf_m F\left(\bigotimes_r\Omega_{m,r},\widehat Z_m\right)\ge c_0.
$$

The uncompressed root fidelity is $F_C^{N_m}F(\alpha_m,\beta_m)^{N_m}\to c_0c_1$. Thus the Bures triangle gives, uniformly over the encoders,

$$
d_B(\widehat\rho_m,\widehat Z_m)
\le\sqrt{2-2c_0}+o(1)+\sqrt{\frac{64}{3}\frac{N_mV_m k_m}{m}},\qquad
d_B(\rho_m^{\otimes N_m},Y_m^{\otimes N_m})\to\sqrt{2-2c_0c_1}.
$$

For the same reverse decoder on both hypotheses, contractivity and $d_B^2\le2d_{\rm tr}$ imply

$$
g-o(1)\le2\sqrt{2\eta_m}+\sqrt{\frac{64}{3}\frac{N_mV_m k_m}{m}}.
$$

This proves $\liminf\eta_m\ge g^2/8$ for $k_m=o(m)$. Under $\limsup\eta_m\le\eta_0<g^2/8$, rearrange and use $N_mV_m\to2b\lambda/(1+b)$ to obtain the explicit dimension lower in Theorem 344.1. A liminf error assumption alone would not give that dimension conclusion.

Finally $\Delta_m\sim3(1+b)4^{-m}/m^2$ implies $\log(1/\Delta_m)=m\log4+2\log m+O(1)$. The positive linear lower in $m$ and the identity encoder of dimension $4m$ give exactly the claimed $\Theta(\log(1/\Delta_m))$ order for every sufficiently small fixed target reverse error. Uniformity means any prescribed dimension-cap sequence, including every $k_m=o(m)$, not a bound uniform over all finite dimensions without a cap.

## 349. Conditional strict excess, provenance and scope

**Corollary 349.1 (Conditional forward-image transfer).** Suppose a genuine faithful ordinary-Petz core sequence has retained dimension two, fixed finite environment dimension, $\Delta_C\to0$, scores eventually at least $6+\xi$ for some $\xi>0$, and $\sup_m(1-F_C)/\Delta_C<\infty$. After a subsequence let $(1-F_C)/\Delta_C\to c<\infty$. For every fixed $6<s<6+\xi$, sufficiently small fixed $b>0$ and a sufficiently small-loss subsequence permit the same exact labels, give enlarged scores eventually above $s$, and yield a positive collective reverse obstruction for the **forward-image** experiments $(\bigotimes_rM_{m,r}\rho_m,\bigotimes_rM_{m,r}Y_m)$ whenever $k_m=o(m)$.

Proof. Choose the core subsequence so that $b\Delta_C<1/(2mS_m)$, and append the labels of §346. Partial-trace contraction bounds the enlarged score below by the core score divided by $1+b$. In §348 replace Lemma 347.1 by fidelity monotonicity on the forwarded unperturbed-label source and benchmark. The same proof applies with $c_0=e^{-c\lambda/(1+b)}$, the same $c_1<1$, and hence $g>0$, even when $c=0$. For label-only encoders the recomputed benchmark equals the forward image. For general encoders a sufficient additional agreement condition is $\sum_r d_B(Z_{m,r},M_{m,r}Y_m)^2=o(1)$; in particular $\max_r d_B(Z_{m,r},M_{m,r}Y_m)=o(\sqrt{\Delta_m})$ suffices. No such agreement or general recomputation estimate is supplied for an arbitrary strict-excess seed. The specific uniform estimate of §347 proves the stronger recomputed conclusion for this batch's near-six core.

The supplied [source and label proof](../petz-high-score-collective-obstruction-20261205/proof.txt), its [independent Codex audit](../petz-high-score-collective-obstruction-20261205/independent-audit.json) and [GPT Pro audit](../petz-high-score-collective-obstruction-20261205/oracle-audit.txt) establish the earlier forward-image construction and its stated conditional transfer. The [recomputed-benchmark proof](../petz-high-score-recomputed-benchmark-20261205/proof.txt) supplies the physical core-mixing estimate, uniform log remainder and explicit schedule. Its [GPT Pro referee report](../petz-high-score-recomputed-benchmark-20261205/oracle-audit.txt) reviews the core-mixing argument; that report predates the added explicit-schedule and uniform-log-remainder refinement. The separate [independent Codex audit](../petz-high-score-recomputed-benchmark-20261205/independent-audit.json) reviews that refinement. The [byte manifest](../petz-high-score-recomputed-benchmark-20261205/evidence-sha256.json) pins these supplied artifacts. [Requests #1363 registration](https://github.com/the-omega-institute/trureturing-requests/issues/1363#issuecomment-7423732118) identifies this increment.

These are repository-derived ordinary mathematical results, using the established physical two-flag sharp-six core and multiscale likelihood mechanism. The supplied authoring and separate Codex/Pro reviews precede this publishing pass; the publishing Codex agent typeset and ingested them with `theory-volume-template` and `codex-theory-ingest`, and checked the stated scope and byte correspondence. No additional agent or reviewer was commissioned. The Pro and Codex reviews retain their actual distinct scopes; no claim of historical novelty, Lean/kernel verification, freezing or official entropy-score acceptance is made. The unconditional score tends to $6/(1+b)$ and reaches every fixed threshold below six. Genuine strict-excess seeds, the exact values of $C(2),C(3)$, and general strict-excess recomputed-benchmark control remain open.

## 追加锚（本行以下为增补区）

## 350. Sharp source tangents and an optimized boundary obstruction

This append follows [#427](https://github.com/the-omega-institute/trureturing-source-theories/pull/427) at `024b84724b7517ec9d3b326d59304662c918406b`, preserves §§344–349, and tests possible strict-excess cores for Corollary 349.1. Throughout, logarithms are natural, the trace norm is unhalved, the channel is the actual partial trace over classical flags, and the score is

$$
\mathsf S=\frac{\|\rho-\mathcal R_\sigma(P)\|_1^2}{\Delta},\qquad
P=\operatorname{Tr}_E\rho,\quad Q=\operatorname{Tr}_E\sigma,\quad
\Delta=D(\rho\|\sigma)-D(P\|Q)>0.
$$

For positive effects $M_i=\left(\begin{smallmatrix}b_i&c_i\\\overline c_i&d_i\end{smallmatrix}\right)$ summing to $I$, put $f_i=d_i-|c_i|^2/b_i>0$, $Q_\tau=\operatorname{diag}(1-\tau,\tau)$, $B_i=Q_\tau^{1/2}M_iQ_\tau^{1/2}$, and $\sigma=\bigoplus_iB_i$. Actual source blocks $X_i>0$ sum to $P$; set $\rho=\bigoplus_iX_i$. The ordinary return blocks are $K_iPK_i^*$, where $K_i=B_i^{1/2}Q_\tau^{-1/2}$. As $\tau\downarrow0$,

$$
K_i\longrightarrow K_i^0=
\begin{pmatrix}\sqrt{b_i}&c_i/\sqrt{b_i}\\0&\sqrt{f_i}\end{pmatrix},\qquad
\Delta_0=\sum_i\operatorname{Tr}X_i\log X_i-\operatorname{Tr}P\log P
-\sum_i[(X_i)_{00}\log b_i+(X_i)_{11}\log f_i].
$$

These are limits of the actual faithful-state quantities. The divergent $\log Q_\tau$ terms cancel by $\sum_iX_i=P$ exactly. On compact positive effect sets, the root error is $O(\sqrt\tau)$ and the logarithm error is $O(\sqrt\tau|\log\tau|)$, by the two-dimensional eigenvalue and square-root formulas.

**Theorem 350.1 (Sharp arbitrary-source tangent at a fixed faithful coherent target).** Fix $P=\left(\begin{smallmatrix}p&h\\h&q\end{smallmatrix}\right)$ with $p+q=1$, $0<h<\sqrt{pq}$; a diagonal unitary covers every nonzero complex target coherence. For arbitrary finitely many weights $a_i>0$, $\sum_i a_i=1$, consider

$$
M_i(t)=a_iI+t\begin{pmatrix}u_i&w_i\\\overline w_i&v_i\end{pmatrix},\qquad
X_i(t)=a_iP+tD_i,
\quad \sum_i u_i=\sum_i v_i=\sum_i w_i=0,\quad\sum_iD_i=0.
$$

The $D_i$ are arbitrary Hermitian source tangents and $w_i$ arbitrary complex coherences. Among directions with nonzero quadratic loss, the sharp score coefficient, in the order $\tau\downarrow0$ followed by $t\to0$ with $P$ fixed, is

$$
C_{\rm loc}(P)=2+4q+4h^2/q=6-4\det(P)/P_{11}<6.
$$

Proof. Write $\mathcal K_P(T)=\int_0^1P^sTP^{1-s}\,ds$, $\mathcal T_P=\mathcal K_P^{-1}$, $A_i=\operatorname{diag}(u_i,v_i)$ and $W_i=\left(\begin{smallmatrix}0&w_i\\0&0\end{smallmatrix}\right)$. Direct expansion of the actual collapsed loss and return gives

$$
\Delta_0(t)=\frac{t^2}{2}\sum_i\mathcal Q_i/a_i+O(t^3),\quad
\mathcal Q_i=\operatorname{Tr}D_i\mathcal T_P(D_i)-2\operatorname{Tr}D_iA_i
+\operatorname{Tr}PA_i^2+2q|w_i|^2,\qquad
E_i=D_i-(A_iP+PA_i)/2-W_iP-PW_i^*.
$$

For one flag complete the square using $Z=D-\mathcal K_P(A)$ and $A=\alpha I+dF$, $F=|0\rangle\langle0|$. With $\nu=\operatorname{Tr}PF-\operatorname{Tr}F\mathcal K_P(F)>0$, the exact dual quadratic optimization is

$$
\sup\frac{(\operatorname{Tr}HE)^2}{\mathcal Q}
=\operatorname{Tr}H\mathcal K_P(H)
+\frac{[\operatorname{Tr}H(\mathcal K_P(F)-(FP+PF)/2)]^2}{\nu}
+\frac2q|(PH)_{10}|^2.
$$

Diagonalizing $P$, put $r=\sqrt{4h^2+(p-q)^2}$ and $\theta=r/\operatorname{atanh}r\le1$. For $H=n_xX+n_yY+n_zZ$, the dual expression becomes

$$
n_x^2+n_z^2+\frac2q(qn_x+hn_z)^2+(\theta+2q)n_y^2.
$$

Its largest eigenvalue is $1+2(q^2+h^2)/q=C_{\rm loc}/2$; the identity contraction gives the smaller value $1+2h^2/q$. These exhaust the extreme Hermitian contractions. Trace-norm duality and weighted Cauchy–Schwarz therefore give $(\sum_i\|E_i\|_1)^2\le(C_{\rm loc}/2)\sum_i\mathcal Q_i/a_i$.

For sharpness use two weights $1/2$ and opposite tangents $(u,v,w,D)$, where $d_P=pq-h^2$, $R^2=q^2+h^2$, $S=1+2R^2/q$, and

$$
u=q(p-q)-2h^2,\quad v=0,\quad w=-hR^2/q,\quad
D=d_P\begin{pmatrix}p-q&h\\h&0\end{pmatrix}.
$$

Then $\mathcal Q=h^2R^2S$, $E=\left(\begin{smallmatrix}h^2S&hqS/2\\hqS/2&0\end{smallmatrix}\right)$ and $\|E\|_1=hRS$, giving $2\|E\|_1^2/\mathcal Q=C_{\rm loc}$. All blocks are positive for sufficiently small $|t|$, with exact marginals. A zero quadratic loss forces zero first-order error; no higher-order ratio follows by dividing by zero. The assertion is nonuniform as $h\to0$ or $P$ degenerates.

**Theorem 350.2 (Exact optimization of the two-parameter boundary family).** Let $a=1/2$, $0<e\le1/8$, $0<k<1$, $g,v\in\mathbb R$, $q=1-p$, $h=k\sqrt{pq}$ and $P_p=\left(\begin{smallmatrix}p&h\\h&q\end{smallmatrix}\right)$. For $j=\pm1$ put

$$
b_j=a-je,\quad t_j=a+jk\sqrt p\,v,\quad
M_j=\begin{pmatrix}b_j&-jk\sqrt p\,g\\-jk\sqrt p\,g&a\end{pmatrix},\qquad
X_j=\begin{pmatrix}p[k^2t_j+(1-k^2)b_j]&ht_j\\ht_j&qt_j\end{pmatrix}.
$$

For sufficiently small $p>0$ these are actual positive effects and sources: $\sum_jM_j=I$, $\sum_jX_j=P_p$, $\det P_p=(1-k^2)pq$, $\det M_j=ab_j-k^2pg^2$ and $\det X_j=(1-k^2)pqb_jt_j$. With the faithful reference above, define $R_e(g,v)=\lim_{p\downarrow0}\lim_{\tau\downarrow0}\mathsf S$. Then

$$
\sup_{g,v\in\mathbb R}R_e(g,v)=C_{\rm sym}(e)
=2(1+s)+\frac{2(1-s)}{-\log s}<6,\qquad s=\sqrt{1-4e^2},
$$

$$
C_{\rm sym}(e)=6-6e^2-\tfrac{20}{3}e^4+O(e^6).
$$

Proof. Set $D_e=-\log(1-4e^2)/2$, $V_e=\sum_jb_j^{-1}$, $A_j=a-\sqrt{ab_j}$, $B'_j=j\sqrt{a/b_j}$ and $d_j=A_j+gB'_j$. Expanding the actual source and target eigenvalues in $\Delta_0$ cancels all $p\log p$ terms and gives $\Delta_0=k^2p(D_e+V_eg^2+2v^2)+o(p)$. Each error block divided by $k\sqrt p$ tends to $\left(\begin{smallmatrix}0&d_j\\d_j&jv\end{smallmatrix}\right)$. Consequently

$$
R_e(g,v)=\frac{[\sqrt{v^2+4d_+^2}+\sqrt{v^2+4d_-^2}]^2}{D_e+V_eg^2+2v^2}.
$$

The corrected support identity uses the common term $v(z_++z_-)$:

$$
\sup_{g,v}R_e(g,v)=\sup_{x_j^2+z_j^2\le1}
\left\{\frac{4(x\cdot A)^2}{D_e}+\frac{4(x\cdot B')^2}{V_e}
+\frac{(z_++z_-)^2}{2}\right\}.
$$

Indeed each square root is the support of $(2d_j,v)$, followed by scalar Cauchy–Schwarz in $(1,g,v)$. For $M=4AA^T/D_e+4B'(B')^T/V_e$, one has $M_{+-}<0$ and $M_{++},M_{--}\ge1$. The latter follows from $M_{++}\ge1+2e$, $M_{--}\ge1-2e+3/8$; use $D_e\le(32/15)e^2$ and $(\sqrt{a+e}+\sqrt a)^2\le5/2$. Since $(z_++z_-)^2/2\le2-x_+^2-x_-^2$, the support objective is at most $M_{++}+M_{--}-2M_{+-}$, attained by $x=(1,-1)$, $z=(0,0)$.

Write $\beta=\sqrt a(\sqrt{a+e}-\sqrt{a-e})$ and $W=\sqrt a(b_+^{-1/2}+b_-^{-1/2})$. The maximum is $4(\beta^2/D_e+W^2/V_e)$, attained at $v_*=0$, $g_*=WD_e/(\beta V_e)=e-e^3+O(e^5)$. Now $\beta^2=(1-s)/2$, $W^2/V_e=(1+s)/2$ and $D_e=-\log s>1-s$, proving the exact value, strict bound and series. The optimization is over both parameters of this specified family, not over all physical qubit sources.

**Proposition 350.3 (Faithful simultaneous path and signed next correction).** In Theorem 350.2 set $p=e^8$, $\tau=e^{40}$, $k=1/\sqrt2$, $g=e$, $v=0$. For every sufficiently small finite $e>0$, $\rho,\sigma,P,Q$ are faithful, $\Delta>0$, their marginals are exact, and their actual score satisfies

$$
\mathsf S=6-6e^2+o(e^2)<6.
$$

More generally, for every fixed $0<k<1$ and finite $K$, on the same scales this family obeys uniformly over $|g(e)|+|v(e)|\le Ke$,

$$
\mathsf S\le C_{\rm sym}(e)+o_K(e^2)=6-6e^2+o_K(e^2)<6.
$$

Proof. On the explicit path $X_j=\left(\begin{smallmatrix}p(a-je/2)&ah\\ah&aq\end{smallmatrix}\right)$, so $\det X_j=pqb_j/4>0$ and $\det M_j=ab_j-pe^2/2>0$. Let

$$
J(e)=D_e+\frac{4e^2}{1-4e^2},\qquad
T(e)=\sqrt a\left[\frac{a+2e}{\sqrt{a+e}}-\frac{a-2e}{\sqrt{a-e}}\right].
$$

The positive eigenvalues vanishing with $p$ are uniformly comparable to $p$; their entropy expansions give $\Delta_0=(p/2)J(e)+O(p^2|\log p|)$. The opposite-sign off-diagonal errors and $O(p)$ diagonal errors give $N_0=\sqrt{2p}\,T(e)+O(p)$. Hence

$$
\frac{N_0^2}{\Delta_0}=\frac{4T(e)^2}{J(e)}
+O\left(\frac{\sqrt p}{e}+\frac p{e^2}+\frac{p|\log p|}{e^2}\right),\qquad
\frac{4T(e)^2}{J(e)}=6-6e^2-8e^4+O(e^6).
$$

The compact-effect collapse errors satisfy $|\Delta_\tau-\Delta_0|=O(\sqrt\tau|\log\tau|)$ and $|N_\tau-N_0|=O(\sqrt\tau)$. At the chosen scales the score error is $O(e^3)+O(e^6|\log e|)+O(e^{10}|\log e|)=o(e^2)$, and the loss is positive. The displayed $e^4$ term belongs to the scalar collapsed expression; the physical-path conclusion claimed here is only through $o(e^2)$.

For controlled $g,v$, uniformly in each fixed $K$, the entropy remainder is $O_K(p^{3/2}e+p^2|\log p|)$ and the norm remainder is $O_K(p)$. Since $D_e+V_eg^2+2v^2\ge2e^2$, these give

$$
\mathsf S=R_e(g,v)+O_K\left(\frac{\sqrt p}{e}
+\frac{p|\log p|}{e^2}+\frac{\sqrt\tau|\log\tau|}{pe^2}\right)
=R_e(g,v)+o_K(e^2).
$$

Apply Theorem 350.2. This does not control unbounded $g/e,v/e$, other joint degeneration rates, or vanishing flag weights.

The [complete supplied proof](../petz-strict-excess-hierarchy-20261205/proof.txt) contains the eigenvalue expansions and exact tangent identities. Its [GPT Pro audit](../petz-strict-excess-hierarchy-20261205/oracle-audit.txt) approves the conclusions after one correction: the support identity must use $v(z_++z_-)$; the supplied proof and this append contain that correction, with the same attained optimizer. The [symbolic check](../petz-strict-excess-hierarchy-20261205/check.py) and [output](../petz-strict-excess-hierarchy-20261205/check-output.txt) check determinants, marginal identities, the tangent optimizer and scalar series. Their floating-point replays are exploratory, not outward-rounded certificates. The [byte manifest](../petz-strict-excess-hierarchy-20261205/evidence-sha256.json) pins the inputs. [Requests #1363 registration](https://github.com/the-omega-institute/trureturing-requests/issues/1363#issuecomment-7424104405) records this increment.

These repository-derived ordinary results extend the supplied matched-state sharp-six and physical-fiber predecessors; those results and the pure-target theorem are not claimed as new. The supplied proof and Pro review preceded this publishing pass; the publishing Codex agent typeset and ingested the append using `theory-volume-template` and `codex-theory-ingest`, without commissioning another agent or reviewer. No Lean/kernel verification, freezing or official score acceptance is asserted. No strict score above six or universal coefficient-six bound is proved. The original problem still concerns arbitrary finite physical environments/channels, actual source and reference marginals, ordinary Petz recovery and positive Umegaki loss. Nonclassical environments, other nonlinear families, general strict-excess seeds for §349, and the exact unrestricted coefficients remain open.

## 追加锚（本行以下为增补区）

## 351. Arbitrary coherent environments at the opposite-pure boundary

This append starts from the actual final section of the pinned base `7e07d5a596b796d61868cfd87e43df37a0e163d0`, namely §350 (Theorems 350.1–350.2 and Proposition 350.3). The supplied proof companions had referred to §§351–352; that citation is corrected here to §350. The retained marginal and ordinary Petz conventions are those of §§344–350: full trace norm, natural logarithms, an actual partial trace, and the recomputed ordinary benchmark.

**Theorem 351.1 (Fixed-faithful coherent boundary jet).** Fix a finite-dimensional environment $E$, faithful density matrices $A,B$ on $E$, and $0<k<1$, and write $q=1-k^2$. Let

$$
P_t=\begin{pmatrix}t^2&kt\sqrt{1-t^2}\\
kt\sqrt{1-t^2}&1-t^2\end{pmatrix},\qquad
Q_\tau=\operatorname{diag}(1-\tau,\tau).
$$

Suppose that, in retained-first block order, $\rho_t\ge0$ has exact retained marginal $P_t$, $M_t>0$ has $\operatorname{Tr}_E M_t=I_2$, and, for fixed matrix directions,

$$
\rho_t=\begin{pmatrix}t^2R+O(t^3)&tZ+O(t^2)\\ tZ^*+O(t^2)&A+tV+O(t^2)\end{pmatrix},
\quad
M_t=\begin{pmatrix}B+O(t)&tW+O(t^2)\\ tW^*+O(t^2)&A+tU+O(t^2)\end{pmatrix}.
$$

Thus $\operatorname{Tr}R=1$, $\operatorname{Tr}Z=k$, $\operatorname{Tr}W=0$, and $\operatorname{Tr}V=\operatorname{Tr}U=0$. Put

$$
\sigma_{t,\tau}=\sqrt{Q_\tau}\,M_t\sqrt{Q_\tau},\qquad
Y_{t,\tau}=\sqrt{\sigma_{t,\tau}}\bigl(Q_\tau^{-1/2}P_tQ_\tau^{-1/2}\otimes I_E\bigr)\sqrt{\sigma_{t,\tau}},
$$

and $\Delta_{t,\tau}=D(\rho_t\|\sigma_{t,\tau})-D(P_t\|Q_\tau)$. Then the following limits hold on every joint path $t,\tau\downarrow0$.

If $Z\ne kA$, with $h=\|(Z-kA)A^{-1/2}\|_2^2>0$,

$$
\frac{\Delta_{t,\tau}}{t^2}=h\log(t^{-2})+O(1),
\qquad \|\rho_t-Y_{t,\tau}\|_1=O(t),
$$

so the ordinary score tends to zero. If $Z=kA$, put

$$
\begin{aligned}
L&=R-k^2A\ge0,& d&=D(A\|B),& E_W&=\|B^{-1/2}W\|_2^2,\\
J&=\tfrac12\operatorname{Tr}\bigl((V-U)D\log_A[V-U]\bigr),&
I&=\operatorname{Tr}L(\log L-\log(qB)),&
 g&=k^2d+E_W+J+I.
\end{aligned}
$$

Here $0\log0=0$ and $D\log_A$ is the Fréchet derivative of the logarithm. Then

$$
\frac{\Delta_{t,\tau}}{t^2}\longrightarrow g,
$$

and, with

$$
X=k(A-\sqrt B\sqrt A)-B^{-1/2}W\sqrt A,
$$

$$
\frac{\|\rho_t-Y_{t,\tau}\|_1}{t}
\longrightarrow
\left\|\begin{pmatrix}0&X\\X^*&V-U\end{pmatrix}\right\|_1.
$$

For every aligned direction with $g>0$,

$$
\limsup_{t,\tau\downarrow0}\frac{\|\rho_t-Y_{t,\tau}\|_1^2}{\Delta_{t,\tau}}
\le
\begin{cases}
4+4\dfrac{\|A-\sqrt B\sqrt A\|_1^2}{D(A\|B)}<6,&A\ne B,\\[1.2ex]
4,&A=B.
\end{cases}
$$

The assertion is for the displayed fixed-faithful opposite-pure jet class. It does not assert a bound for a flat aligned jet with $g=0$, nor a bound for the unrestricted $C(2)$.

*Proof.* The root estimate needed for the coherent term is

$$
\|A-\sqrt B\sqrt A\|_1^2\le\tfrac12D(A\|B),
$$

with strict inequality when $A\ne B$. To see this, diagonalize $A$ and $B$, let $c_{ji}=\langle b_j|a_i\rangle$, let $H$ be a contraction, and set $z_{ji}=\sqrt{b_j/a_i}$. With $f(z)=z^2-1-2\log z$, the mixed-basis pairing is

$$
\sum_{i,j}\overline{h_{ji}}a_i(1-z_{ji})c_{ji}.
$$

The first Cauchy–Schwarz factor is exactly $D(A\|B)$ because the $z^2-1$ terms cancel by $\operatorname{Tr}A=\operatorname{Tr}B=1$. The scalar inequality

$$
\frac{(z-1)^2}{z^2-1-2\log z}\le\frac{z^2+5}{12}
$$

follows by differentiating $F(z)=(z^2+5)f(z)-12(z-1)^2$: $F(1)=F'(1)=F''(1)=0$ and $F'''(z)=4(z^2-1)(6z^2+5)/z^3$. The second factor is at most $1/2$ using $H^*H\le I$ and $HH^*\le I$. Trace-norm duality proves the estimate. If $A\ne B$, a maximizing contraction pairs with a nontrivial $z_{ji}\ne1$, where the scalar inequality is strict.

For the two-scale reduction, write the blocks of $M_t$ as $B_t,C_t,D_t$ and put $a=\sqrt{\tau/(1-\tau)}$. After removing the scalar factor $1-\tau$, the reference is

$$
N_{t,a}=\begin{pmatrix}B_t&aC_t\\aC_t^*&a^2D_t\end{pmatrix}.
$$

The low invariant graph solves

$$
B_tK+C_t=a^2K(C_t^*K+D_t).
$$

On a fixed faithful neighborhood, a contraction argument gives uniformly $K=O(t)$ and $K+B_t^{-1}C_t=O(a^2t)$. The graph isometries $[I;-aK^*](I+a^2KK^*)^{-1/2}$ and $[aK;I](I+a^2K^*K)^{-1/2}$ therefore give high and low compressions $B_t+O(a^2t^2)$ and $a^2(F_t+O(a^2t^2))$, where $F_t=D_t-C_t^*B_t^{-1}C_t$. Consequently, after subtracting the collapsed diagonal logarithm, the logarithm error has diagonal blocks $O(a^2t^2(1+|\log a|))$ and off-diagonal blocks $O(at(1+|\log a|))$. The source off-diagonal block is $O(t)$, so its entropy pairing is $o(t^2)$ on every joint path. The same graph calculation gives

$$
\sqrt{\sigma_{t,\tau}}(Q_\tau^{-1/2}\otimes I_E)
=\begin{pmatrix}\sqrt{B_t}&B_t^{-1/2}C_t\\0&\sqrt{F_t}\end{pmatrix}+O(at),
$$

in operator norm. Thus the genuine finite-$\tau$ benchmark, rather than a frozen comparator, has the claimed first-order jet.

For the source, the low Schur cluster is $t^2(R-ZA^{-1}Z^*)+O(t^3)$ and the high cluster is $A+tV+O(t^2)$. The trace functional $x\log x$ is continuous at zero, so this expansion remains valid when the low Schur matrix is singular. Its logarithmic coefficient after subtracting the marginal entropy is

$$
\operatorname{Tr}(R-ZA^{-1}Z^*)-q
=-\|(Z-kA)A^{-1/2}\|_2^2.
$$

This proves the nonaligned assertion. In the aligned case, the logarithms cancel and the remaining terms are $k^2d$, $E_W$, the BKM quadratic term $J$, and $I=qD(L/q\|B)$. The triangular root jet gives the displayed $X$ and $V-U$.

Finally, a joint Hermitian contraction tests the two entries of the residual simultaneously. The lower-right block of $H^2\le I$ gives $H_{10}H_{01}+H_{11}^2\le I$. Schatten Cauchy–Schwarz and the logarithmic-mean bound for $D\log_A$ yield

$$
\left\|\begin{pmatrix}0&X\\X^*&V-U\end{pmatrix}\right\|_1^2
\le
\left(4+4\frac{\|A-\sqrt B\sqrt A\|_1^2}{d}\right)(k^2d+E_W+J).
$$

Since $I\ge0$, division by $g$ and the root estimate prove the strict coefficient below six; when $A=B$, the base term vanishes and the coefficient is four. $\square$

**Corollary 351.2 (Arbitrary positive classical flags and sharpness).** Let $a=(a_j)_{j=1}^m$ and $b=(b_j)_{j=1}^m$ be fixed strictly positive probability laws, and let the source and effect blocks have the expansions

$$
X_j(t)=\begin{pmatrix}t^2r_j+O(t^3)&tz_j+O(t^2)\\t\overline z_j+O(t^2)&a_j+tv_j+O(t^2)\end{pmatrix},
\quad
M_j(t)=\begin{pmatrix}b_j+O(t)&tw_j+O(t^2)\\t\overline w_j+O(t^2)&a_j+tu_j+O(t^2)\end{pmatrix},
$$

with exact sums giving $\sum z_j=k$, $\sum r_j=1$, $\sum w_j=\sum u_j=\sum v_j=0$. If $z_j=k a_j$ for every $j$, set

$$
D=\sum_j a_j\log\frac{a_j}{b_j},\quad E=\sum_j\frac{|w_j|^2}{b_j},\quad R=\sum_j\frac{(v_j-u_j)^2}{2a_j},\quad
L_j=r_j-k^2a_j,\quad I=\sum_jL_j\log\frac{L_j}{qb_j}.
$$

For positive limiting loss $g=k^2D+E+R+I$, the boundary score satisfies

$$
\limsup\frac{\|\rho_t-Y_{t,\tau}\|_1^2}{\Delta_{t,\tau}}
\le4+4\frac{H_1(a,b)^2}{D},
\qquad H_1(a,b)=\sum_j|a_j-\sqrt{a_jb_j}|.
$$

If $a\ne b$, then $H_1(a,b)^2<D/2$, so the bound is strictly below six; if $a=b$, it is four. The scalar estimate used here is

$$
\left(\sum_j|a_j-\sqrt{a_jb_j}|\right)^2\le\tfrac12D(a\|b),
$$

proved by the same $f$ inequality with $z_j=\sqrt{b_j/a_j}$ and weighted Cauchy–Schwarz. This constant is sharp as a supremum over the class. Take two flags with $a_\pm=1/2$, $b_\pm=1/2\mp e$, $u_\pm=v_\pm=0$, $L_\pm=qb_\pm$, and $w_+=-ke$, $w_-=ke$. The exact blocks

$$
X_j=\begin{pmatrix}t^2(k^2a_j+qb_j)&kt\sqrt{1-t^2}\,a_j\\kt\sqrt{1-t^2}\,a_j&(1-t^2)a_j\end{pmatrix},
\quad
M_j=\begin{pmatrix}b_j&tw_j\\tw_j&a_j\end{pmatrix}
$$

are faithful for sufficiently small positive $t$ and give exact marginals. For each fixed $e>0$ the limiting coefficient is below six, while it tends to six as $e\downarrow0$. No universal strict-excess or unrestricted $C(2)$ conclusion follows. $\square$

## 352. Fidelity transfer and the critical-copy consumer

**Theorem 352.1 (Exact quadratic fidelity coefficient).** Let $\Gamma_i(t)$, $i=1,2$, be normalized positive semidefinite states with a common faithful lower leading block $A$ and expansions

$$
\Gamma_i(t)=\begin{pmatrix}t^2R_i+o(t^2)&tZ_i+o(t)\\tZ_i^*+o(t)&A+tV_i+o(t)\end{pmatrix},
\qquad
L_i=R_i-Z_iA^{-1}Z_i^*\ge0.
$$

No rank condition is imposed on $L_i$. If $a_j$ are the eigenvalues of $A$, then root fidelity $F(S,T)=\|\sqrt S\sqrt T\|_1$ satisfies

$$
\frac{2(1-F(\Gamma_1(t),\Gamma_2(t)))}{t^2}\longrightarrow
\Xi,
$$

where

$$
\Xi=\|(Z_1-Z_2)A^{-1/2}\|_2^2
+\operatorname{Tr}L_1+\operatorname{Tr}L_2-2F(L_1,L_2)
+\frac12\sum_{j,\ell}\frac{|(V_1-V_2)_{j\ell}|^2}{a_j+a_\ell}.
$$

For the physical family of Theorem 351.1, put $H=B^{-1/2}W$. The actual finite-$\tau$ ordinary benchmark has the jet

$$
R_2=B+k\sqrt B\,H^*+kH\sqrt B+HH^*,\qquad
Z_2=(k\sqrt B+H)\sqrt A,\qquad V_2=U,qquad L_2=qB.
$$

Thus, for an aligned source with $Z_1=kA$, $L_1=L$, and $g>0$,

$$
\Xi=\|k(\sqrt A-\sqrt B)-H\|_2^2
+\operatorname{Tr}L+q-2F(L,qB)
+\frac12\sum_{j,\ell}\frac{|(V-U)_{j\ell}|^2}{a_j+a_\ell},
$$

and $\Xi\le2g$. The factor two is optimal over this fixed-faithful boundary class.

If $N=N(t)$ and $N\Delta_{t,\tau}\to\lambda<\infty$, then exact fidelity tensorization gives

$$
F(\rho_t^{\otimes N},Y_{t,\tau}^{\otimes N})
\longrightarrow
\exp\left(-\frac{\lambda\Xi}{2g}\right).
$$

For a nonaligned source with $h=\|(Z-kA)A^{-1/2}\|_2^2>0$, the same finite-$\tau$ pair has $N t^2\to0$ and tensor fidelity tends to one; consequently its equal-prior optimal testing error tends to $1/2$. In the aligned case, writing $f=\exp(-\lambda\Xi/(2g))$ and $p_e$ for the equal-prior optimal error, fidelity alone gives the exact bounds

$$
\frac{1-\sqrt{1-f^2}}2\le\liminf p_e\le\limsup p_e\le\frac f2.
$$

It does not determine a unique aligned Helstrom limit.

*Proof.* Write the exact blocks of $\Gamma_i$ as $\left(\begin{smallmatrix}B_i&C_i\\C_i^*&S_i\end{smallmatrix}\right)$ and factor

$$
T_i=\begin{pmatrix}
\sqrt{B_i-C_iS_i^{-1}C_i^*}&C_iS_i^{-1/2}\\0&\sqrt{S_i}
\end{pmatrix},
\qquad T_iT_i^*=\Gamma_i.
$$

Continuity of the positive square root gives $t^{-1}\sqrt{B_i-C_iS_i^{-1}C_i^*}\to\sqrt{L_i}$, including singular $L_i$. The polar decomposition gives $F(\Gamma_1,\Gamma_2)=\|T_1^*T_2\|_1$. The upper diagonal of $T_1^*T_2$ is $t^2\sqrt{L_1}\sqrt{L_2}+o(t^2)$, its cross blocks are $O(t^2)$, and its lower diagonal is

$$
\sqrt{S_1}\sqrt{S_2}+t^2A^{-1/2}Z_1^*Z_2A^{-1/2}+o(t^2).
$$

Pinching gives the lower bound by the sum of diagonal trace norms. For the reverse bound, put the lower diagonal in a positive basis with a fixed floor $m>0$. A contraction test with lower block $K_{22}$ loses at least $m(n-\operatorname{ReTr}K_{22})$ from the optimal lower pairing, while the contraction inequalities give $\|K_{12}\|_2^2,\|K_{21}\|_2^2\le2(n-\operatorname{ReTr}K_{22})$. Maximizing the possible cross gain costs only $O(t^4)$, so the cross blocks do not change the coefficient of $t^2$.

For the lower block, the trace norm is smooth at the faithful matrix $A$. If $G S_1G=S_2$ is the positive transport, then

$$
\operatorname{Tr}S_1+\operatorname{Tr}S_2-2F(S_1,S_2)=\operatorname{Tr}S_1(G-I)^2.
$$

Differentiating $GA G=A$ gives $AD+DA=V_2-V_1$, and hence

$$
\operatorname{Tr}AD^2=\frac12\sum_{j,\ell}\frac{|(V_2-V_1)_{j\ell}|^2}{a_j+a_\ell}.
$$

The normalization identities $\operatorname{Tr}R_i=\operatorname{Tr}L_i+\|Z_iA^{-1/2}\|_2^2$ then give the displayed $\Xi$ formula, with no invertibility assumption on either $L_i$.

The graph estimates in Theorem 351.1 apply at every joint $t,\tau$ path. They give the displayed $R_2,Z_2,V_2,L_2$ for the actual recomputed benchmark. In the aligned case, Jensen’s inequality in the mixed eigenbasis gives

$$
\|\sqrt A-\sqrt B\|_2^2\le D(A\|B).
$$

The coherence term in $\Xi$ is therefore at most $2(k^2d+E_W)$. The logarithmic-mean bound gives the last term at most $J/2$. Finally

$$
\operatorname{Tr}L+q-2F(L,qB)
=2q\bigl(1-F(L/q,B)\bigr)\le I.
$$

Thus $\Xi\le2g$. To see sharpness, fix $0<b<1/4$, take

$$
A=\operatorname{diag}(1-b^2,b^2),\qquad B=\operatorname{diag}(1-b,b),
$$

let $T=\sqrt A-\sqrt B$, $c=\|T\|_2^2$, $s=\operatorname{Tr}(\sqrt B T)=-c/2$, and set $T_0=T-s\sqrt B$, $H=-kT_0$, $W=\sqrt B H$, $U=V=0$, and $R=k^2A+qB$. Then $\operatorname{Tr}W=0$, $L=qB$, $I=J=0$, and

$$
\Xi=k^2(4c-3c^2/4),\qquad g=k^2(d+c-c^2/4).
$$

Since $d/b\to1$ and $c/b\to1$ as $b\downarrow0$, $\Xi/g\to2$. The exact source has low Schur pivot $t^2qB>0$ and the effect pivot is positive for sufficiently small $t$, so this is a faithful physical attaining sequence. For aligned $g>0$, $\Delta=gt^2+o(t^2)$ and $\log F(\rho_t,Y_{t,\tau})=-\Xi t^2/2+o(t^2)$. Tensorization proves the critical-copy limit. In the nonaligned case, $\Delta=t^2[h\log(t^{-2})+O(1)]$, so finite $N\Delta$ forces $Nt^2\to0$ and fidelity tends to one. The testing bounds are the Fuchs–van de Graaf inequalities. $\square$

**Scope, provenance and finite checks.** These are repository-derived ordinary finite-dimensional results for fixed finite environments and fixed faithful leading $A,B$. The supplied companions were `quantum-extension.txt` (SHA-256 `1fbcedfab30feae036c12a381e2e5ae30f0352deb41c6df904fefb35ec1dabb2`), `all-joint-rates.txt` (`9df6047b6443ffe0d590d88c5bd5dc6da9eaa365c66cdcea612df69dc75b62d9`), `proof.txt` after the citation repair (`a1b1c690945f804dea459f2b9b0606080ac0005e510782965c6bf081468b6b85`), and `fidelity-transfer.txt` (`100f003ca85847fcf530040b6b6ac06d8d22eb3cd4497507d37b77940`). The independent theorem audit found no mathematical failure and required the §350 citation repair and the explicit $g>0$ qualification; its pre-repair proof hash was `e935669f4e3f37ff202525c8f0c8c3e3147779c97edd31c81e6597eda58391ab`. The separate fidelity audit approved the coefficient, actual-return jets, factor-two sharpness and critical-copy consumer. The 260-digit finite arithmetic replay passed full, rank-one and zero Schur cases, noncommuting directions, and the paths $\tau=t^{1/2},t^2,t^6,1/\log^2(1/t),\exp[-\log^2(1/t)]$; it is corroboration rather than an interval certificate or Lean verification. The registration backlink is [Requests #1363](https://github.com/the-omega-institute/trureturing-requests/issues/1363#issuecomment-7426576938).

The flat aligned case $g=0$ remains outside the quotient proof: a higher-order degeneration can have a nonzero later score, so the coefficient-four statement is only for positive limiting quadratic loss. No claim of general $C(2)$, strict score above six, Lean/kernel coverage, freezing, or official entropy-score acceptance is made. The exact fidelity transfer also makes no unique aligned Helstrom-error claim.

## 追加锚（本行以下为增补区）

## 353. An exact matched Gibbs fibre at every transverse amplitude

This append follows §§350–352 at `d05e1a454a33ca0f4d41737b6309bb2f1910a773`. Those sections concern source tangents and boundary jets. Here an explicit symmetric two-flag reference permits a finite-amplitude result for every source with the prescribed transverse marginal, including sources coherent between the environmental flags. The retained system and environment are both two-dimensional. Logarithms are natural, the trace norm is unhalved, and root fidelity is $F(A,B)=\|\sqrt A\sqrt B\|_1$.

Let $X,Z$ be the Pauli matrices and put

$$
Q=\frac{I-\alpha Z}{2},\qquad P=\frac{I+rX}{2},\qquad
S_\pm=Q\pm eX,\qquad \sigma=\frac{S_+}{2}\oplus\frac{S_-}{2},
\quad 0<\alpha<1,\quad |r|\le1,\quad 0<e<\frac{\sqrt{1-\alpha^2}}2.
$$

The direct sum uses the actual environmental flag basis; thus $\sigma>0$ and $\operatorname{Tr}_E\sigma=Q$. Allow every joint density $\rho$ with $\operatorname{Tr}_E\rho=P$, without a flag-diagonality hypothesis. Keep the ordinary return and true loss

$$
Y=\sqrt\sigma\bigl(Q^{-1/2}PQ^{-1/2}\otimes I_E\bigr)\sqrt\sigma,
\qquad \Delta=D(\rho\|\sigma)-D(P\|Q).
$$

For $r\ne0$ the retained pair $P,Q$ does not commute. Define

$$
R_e=\sqrt{\alpha^2+4e^2},\quad a=\sqrt{1-\alpha^2},\quad
s=\sqrt{1-R_e^2},\quad t=s/a,\quad
b=\frac{2e\operatorname{atanh}R_e}{R_e},\quad
b_0=\operatorname{atanh}(2e/a),\quad
\ell=-\log(t\cosh b).
$$

In this range $0<a,t<1$ and $b_0>0$.

**Theorem 353.1 (Explicit optimizer on the entire transverse fibre).** The unique minimizer of the true loss over this full joint fibre is

$$
\Omega=\frac{P(I+\tanh(b)X)}2\oplus
\frac{P(I-\tanh(b)X)}2.
$$

It has exactly the marginal $P$. For every allowed source, including singular sources and $r=\pm1$,

$$
\Delta=D(\rho\|\Omega)+\ell.
$$

Proof. Set $c=\tfrac12\log\det S_+$, $c_0=\tfrac12\log\det Q$, and $\beta=\operatorname{atanh}(R_e)/R_e$. Pauli functional calculus gives

$$
\log S_\pm=cI-\alpha\beta Z\pm bX,
\qquad \log Q=c_0I-\operatorname{atanh}(\alpha)Z.
$$

For $|r|<1$ use the retained field

$$
H=\log P+\alpha\beta Z-(c+\log\cosh b)I.
$$

The $Z$ terms in $\log\sigma+H\otimes I_E$ cancel. Since $\log P$ commutes with $X$, exponentiation gives the blocks $P\exp(\pm bX)/(2\cosh b)$, precisely those of $\Omega$. Their sum is $P$. Expanding the relative entropies on the full joint space gives

$$
\Delta-D(\rho\|\Omega)
=\operatorname{Tr}P(H-\log P+\log Q)
=c_0-c-\log\cosh b=\ell,
$$

because $\operatorname{Tr}PZ=0$ and $\det S_+/\det Q=t^2$. No environmental dephasing was used, so this includes all source coherences.

If $r=\pm1$, positivity forces every feasible source onto the retained support line tensored with $E$: its trace against the complementary projection is zero, so its positive square root annihilates that complement. Compress the actual $\log\sigma$ to this line. The two flag entries are $c-\log2\pm b$, with their signs exchanged at $r=-1$. Writing $\rho=J\eta J^*$ on this support and $Z_E=\operatorname{diag}(1,-1)$ in the flag basis, its compressed logarithm is $(c-\log2)I_E+rbZ_E$ and the supported optimizer is $\eta_*=e^{rbZ_E}/(2\cosh b)$. Thus the supported variational identity is explicitly

$$
D(\rho\|\sigma)=D(\eta\|\eta_*)-c-\log\cosh b,\qquad
D(P\|Q)=-c_0.
$$

Their difference gives the same identity, with $D(\eta\|\eta_*)=D(\rho\|\Omega)$. In both cases nonnegativity of relative entropy, with equality only at $\rho=\Omega$, proves uniqueness. $\square$

## 354. A finite scalar certificate for the optimizer's actual Petz fidelity

**Lemma 354.1 (Uniform finite-amplitude fidelity bound).** For every parameter choice in §353,

$$
\ell>0,\qquad F(\Omega,Y)^2\ge e^{-\ell}.
$$

Proof. Both $\Omega$ and $Y$ depend affinely on $P$ in this family. Joint concavity of root fidelity reduces the lower bound to $r=\pm1$. These endpoint fidelities agree: conjugation by retained $Z$ together with the environmental flag swap preserves $\sigma$ and exchanges the endpoints.

At $r=1$ set $|+\rangle=(|0\rangle+|1\rangle)/\sqrt2$ and $L_\pm=\sqrt{S_\pm}Q^{-1/2}$. The $Y$ blocks are $|L_\pm+\rangle\langle L_\pm+|/2$. The two-dimensional square-root identity

$$
\sqrt{S_\pm}=\frac{S_\pm+\sqrt{\det S_\pm}I}{\sqrt{1+2\sqrt{\det S_\pm}}}
$$

gives, with $L=\sqrt{(1+a)/(1+at)}$,

$$
\langle+|L_\pm|+\rangle=\frac L2(1+t\pm\sqrt{1-t^2})>0.
$$

Taking the fidelity of the two direct sums, whose $\Omega$ weights are $e^{\pm b}/(2\cosh b)$, gives

$$
F(\Omega,Y)=\frac{L}{2\sqrt{\cosh b}}
\left[(1+t)\cosh(b/2)+\sqrt{1-t^2}\sinh(b/2)\right].
$$

Since $t=\operatorname{sech}b_0$, this simplifies to

$$
\frac{F(\Omega,Y)^2}{e^{-\ell}}
=K\left[\frac{\cosh((b+b_0)/2)}{\cosh b}\right]^2,
\qquad K=\frac{(1+a)(1+t)}{2(1+at)}.
\tag{354.1}
$$

We prove that the right side is at least one throughout the physical range. Define

$$
m(x)=\frac{x\operatorname{atanh}\sqrt{1-x^2}}{\sqrt{1-x^2}},\qquad 0<x\le1,
$$

with the continuous value at one. For $v=\sqrt{1-x^2}$,

$$
\frac{d\log m(x)}{d\log x}
=\frac1{v^2}-\frac1{v\operatorname{atanh}v}\ge\frac13.
$$

Indeed, the convergent series satisfies

$$
\frac{\operatorname{atanh}v}{v}
=\sum_{j\ge0}\frac{v^{2j}}{2j+1}
\ge\frac1{1-v^2/3},
$$

as $3^j\ge2j+1$; the case $v=0$ is obtained by continuity. Since $b/b_0=m(at)/m(t)$, integration yields $b/b_0\le a^{1/3}<1$. Consequently $t\cosh b<t\cosh b_0=1$, proving $\ell>0$.

Put $u=a^{1/3}$ and $T_0=\tanh(b_0/2)$, so $b_0=2\operatorname{atanh}T_0$ and $t=\operatorname{sech}b_0$. The logarithm of the right side of (354.1), regarded as a function of $b$ with $a,t$ fixed, has second derivative

$$
\tfrac12\operatorname{sech}^2((b+b_0)/2)-2\operatorname{sech}^2 b
\le-\tfrac32\operatorname{sech}^2b\quad(0\le b\le b_0).
$$

Its minimum on $[0,ub_0]$ is therefore at an endpoint. At zero the right side of (354.1) is $L^2(1+t)^2/(4t)\ge1$. At $b=ub_0$ its logarithm apart from $\log K$ is

$$
2\int_{ub_0}^{(1+u)b_0/2}\tanh z\,dz.
$$

Concavity of $\tanh$ on the positive half-line bounds this below by

$$
\frac{(1-u)b_0}{2}
\left[\tanh(ub_0)+\tanh((1+u)b_0/2)\right]
\ge(1-u)(1+\min(2u,1))T_0^2.
$$

Here the upper endpoint's hyperbolic tangent is at least $T_0$, the lower endpoint's is at least $\min(2u,1)T_0$, and $b_0\ge2T_0$. On the other hand,

$$
-\log K
=\log\left(1+\frac{1-a}{1+a}\frac{1-t}{1+t}\right)
\le\frac{(1-u)(1+u+u^2)}{1+u^3}T_0^2.
$$

For $0\le u\le1/2$, comparison of these coefficients reduces to

$$
(1+2u)(1+u^3)-(1+u+u^2)=u-u^2+u^3+2u^4\ge0;
$$

for $1/2\le u\le1$ it reduces to

$$
2(1+u^3)-(1+u+u^2)=(1-u)+(2u-1)u^2\ge0.
$$

Thus (354.1) is at least one at both endpoints and throughout the interval containing the physical $b$. Joint concavity now proves the asserted fidelity bound for every $r$. $\square$

## 355. Arbitrary-source coefficient six and the same-pair collective consumer

**Theorem 355.1 (Strict coefficient below six on the full transverse fibre).** For every actual source in §353,

$$
\|\rho-Y\|_1^2
\le\left[2+4\frac{1-e^{-\ell}}{\ell}\right]\Delta
<6\Delta.
$$

Proof. Write $d_0=D(\rho\|\Omega)\ge0$. The exact identity gives $\Delta=d_0+\ell>0$. Pinsker and Fuchs–van de Graaf, followed by the triangle inequality, give

$$
\|\rho-Y\|_1\le\sqrt{2d_0}+2\sqrt{1-e^{-\ell}}.
$$

Weighted Cauchy–Schwarz bounds its square by $[2+4(1-e^{-\ell})/\ell](d_0+\ell)$. Finally $1-e^{-\ell}<\ell$ since $\ell>0$. This estimates the original $\rho$ against its actual ordinary return $Y$; the optimizer serves through the exact entropy identity. $\square$

**Corollary 355.2 (Full fidelity and critical-copy testing lower bound).** Every source in this family satisfies

$$
F(\rho,Y)\ge
\max\left(0,e^{-\Delta/2}-\sqrt{(1-e^{-d_0})(1-e^{-\ell})}\right)
\ge\max(0,2e^{-\Delta/2}-1).
$$

Along any sequence of such physical data with $\Delta\to0$ and positive integers $N$ satisfying $N\Delta\to\lambda<\infty$, let $p_e^{(N)}$ denote the equal-prior optimal error for $\rho^{\otimes N}$ against $Y^{\otimes N}$. Then

$$
\liminf F(\rho^{\otimes N},Y^{\otimes N})\ge e^{-\lambda},
\qquad
\liminf p_e^{(N)}\ge\frac{1-\sqrt{1-e^{-2\lambda}}}{2}.
$$

Proof. The entropy-to-fidelity bound gives $F(\rho,\Omega)\ge e^{-d_0/2}$, while Lemma 354.1 gives $F(\Omega,Y)\ge e^{-\ell/2}$. The Bures-angle triangle inequality proves the first bound. For $x,y\in[0,1]$, $(1-x)(1-y)\le(1-\sqrt{xy})^2$; applying this with $x=e^{-d_0}$ and $y=e^{-\ell}$ proves the second. For small $\Delta$ its positive lower bound is $1-\Delta+O(\Delta^2)$. Fidelity tensorization and $N\Delta^2\to0$ give the claimed tensor lower bound. Finally $p_e^{(N)}=(1-\|\rho^{\otimes N}-Y^{\otimes N}\|_1/2)/2$ and Fuchs–van de Graaf give the testing bound. It controls discrimination advantage and does not assert an attained or unique risk profile. $\square$

Scope and provenance. The supplied owner proof is `transverse-symmetric-fibre.txt` (SHA-256 `abc1d1b3b417b2b760f806eac4c757683cdb7b02f21c0dea67847bfc4494b72f`). Its Gibbs identity inherits `petz-global-marginal-gibbs-modular-hessian-proof.txt` and the earlier matching-field machinery. Oracle task `2fc854ed-ade2-40fc-bb2b-bc8124aad2fc` suggested the fixed $q=1/3,r=1/2$ source and computed one reference tangent; it is not credited with the full-fibre theorem. The exact matching for all allowed $\alpha,e,r$, the scalar fidelity certificate, and the arbitrary-source consequences are the supplied owner's strengthening, checked independently during publication. The independent publication replay at 70 decimal digits checked 60 physical cases with coherent sources, including pure target endpoints and reference parameters close to both open boundaries: the exact marginal, Gibbs identity, endpoint fidelity formula, scalar ratio, strict score bound and original-source fidelity bound all passed. This finite arithmetic corroboration is not an interval certificate. The independent Pro audit, task `581056eb-8cf2-48fd-8b75-b7f9f6a053ae` (observed `gpt_6_pro/pro`; `transverse-oracle-audit.txt`, SHA-256 `eb3dcf1884fa4eeb71d7c5344467c2752ae19768c68f3d17b5c9db2f4974d8f3`), approved the central theorem and its quantifiers; its requested root-fidelity, half-angle and pure-support clarifications are explicit above. The owner’s separate numerical replay passed 80 physical cases. These are repository-derived ordinary finite-dimensional results, without an external priority claim.

All amplitudes in the stated open reference range are covered, with no asymptotic expansion or uniform lower bound on the retained eigenvalues. This does not classify nontransverse targets, nonsymmetric effects, or references coherent between environmental flags. It establishes neither an unrestricted retained-rank-two coefficient nor strict excess above six, and does not claim that six is optimal within this transverse family. No Lean/kernel verification, frozen coverage or official formal acceptance is asserted. The exact source identities and scalar certificate are future formalization candidates, linked through [Requests #1363](https://github.com/the-omega-institute/trureturing-requests/issues/1363).

## 追加锚（本行以下为增补区）

## 356. Sharp midpoint control and the exact escaping-tail criterion

This append follows the transverse-fibre result in §§353–355. It concerns a specified compression and its actual channel images, rather than an existence theorem for an encoder. All spaces are finite dimensional; logarithms are natural, trace norms are unhalved, and root fidelity is $F(X,Y)=\|\sqrt X\sqrt Y\|_1$. The positive physical measure is inherited from base-volume Theorem 24.1 and Corollary 24.5, together with Theorem 21.1 and (22.4), at [Theory revision d05e1a454a33](https://github.com/the-omega-institute/trureturing-source-theories/blob/d05e1a454a33ca0f4d41737b6309bb2f1910a773/docs/develop/theory/ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING.md#24-physical-helstrom-density-and-sharp-bayes-risk-loss). Its construction, dilation independence and channel additivity are not new claims here. The additions are the sharp interpolation, its exact normalized tail criterion, and the two operational applications below.

Let $A,B$ be densities with $\operatorname{supp}B\subseteq\operatorname{supp}A$, let $A_t=(1-t)A+tB$, and let $C,T$ be arbitrary composable CPTP maps. For any channel $S$ define

$$
d_S(t)=D(A_t\|A)-D(SA_t\|SA),\qquad 0\le t\le1.
$$

Write $d=d_{TC}$, $d_{\rm cut}=d_C$, and let $d_{\rm keep}$ be the loss of $T$ on the actual path from $CA$ to $CB$. In particular $d=d_{\rm cut}+d_{\rm keep}$. Each fixed datum admits $B\le(q+1)A$ for a finite $q\ge0$, which also bounds every channel image. No common $q$, dimension bound or positive spectral floor is imposed on a sequence of data.

To state the inherited law in shifted coordinates put

$$
H_S(s)=\operatorname{Tr}(B-sA)_+-\operatorname{Tr}(SB-sSA)_+,
\qquad d\nu_S(\lambda)=H_S(1+\lambda)\,d\lambda.
$$

Theorem 24.1 gives a finite positive measure on $[-1,q]$, with continuous density, and

$$
d_S(t)=t^2\int\frac{d\nu_S(\lambda)}{1+t\lambda},\qquad
d_S(1)=\int\frac{d\nu_S(\lambda)}{1+\lambda}<\infty.
\tag{356.1}
$$

The endpoint is justified by monotone convergence on negative $\lambda$, domination on nonnegative $\lambda$, and entropy continuity on the fixed reference supports. Thus $\nu_S(\{-1\})=0$, although $-1$ may belong to its closed support. Corollary 24.5 applies with $\Gamma=C$, $\mathcal N'=T$ and $\mathcal N=TC$, hence gives, on these actual pairs,

$$
\nu_{TC}=\nu_C+\nu_{T;CA,CB}.
\tag{356.2}
$$

For equal endpoint supports define the reverse loss $h_S=D(A\|B)-D(SA\|SB)$. For possibly unequal supports use instead the unambiguous extension

$$
h_S^{\rm ext}=\lim_{t\uparrow1}\{D(A\|A_t)-D(SA\|SA_t)\}
=\int(1+\lambda)^{-2}\,d\nu_S(\lambda)\in[0,\infty].
\tag{356.3}
$$

Here and below $h_S$ means this extension when the supports differ. For completeness, with $G(t)=\operatorname{Tr}A_t\log A_t-\operatorname{Tr}(SA_t)\log(SA_t)$, one has $d_S(t)=G(t)-G(0)-tG'(0)$. The supported reverse Bregman difference is $t d'_S(t)-d_S(t)=t^2\int(1+t\lambda)^{-2}\,d\nu_S$. The factor $t/(1+t\lambda)$ increases for $0\le t<1$ and $\lambda\ge-1$, so monotone convergence proves (356.3). Equal supports allow differentiation at $t=1$ and give the ordinary reverse loss. No difference of two infinite endpoint entropies is used. Equation (356.2) implies $h_C\le h_{TC}$, including extended values.

**Theorem 356.1 (Sharp midpoint and reverse interpolation).** Fix $0<\theta<1$ and put

$$
x=\frac{d_{\rm cut}(\theta)}{\theta^2},\qquad
a=d_{\rm cut}(1),\qquad b=h_C.
$$

If $b<\infty$, then

$$
a^2\le x[\theta a+(1-\theta)b],\qquad
a\le\frac{\theta x+\sqrt{\theta^2x^2+4(1-\theta)xb}}2.
\tag{356.4}
$$

If $x=0$, positivity gives $a=b=0$ even without assuming $b<\infty$. For a sequence with $D_j=d_{TC,j}(1)>0$, $x_j/D_j\to0$ and $b_j/D_j=O(1)$, one has $a_j/D_j\to0$ and $d_{{\rm keep},j}(1)/D_j\to1$. It suffices to bound $h_{TC,j}/D_j$ instead of $b_j/D_j$. The coefficient and square-root order in (356.4) are asymptotically sharp for actual fixed-dimensional CPTP data, as proved in §358.

Proof. On $(-1,q]$ put $y=(1+\lambda)^{-1}>0$. There is no excluded endpoint mass. By (356.1) and (356.3),

$$
x=\int\frac{y}{\theta+(1-\theta)y}\,d\nu_C,\qquad
a=\int y\,d\nu_C,\qquad b=\int y^2\,d\nu_C.
$$

Apply Cauchy–Schwarz to $[y/(\theta+(1-\theta)y)]^{1/2}$ and $[y(\theta+(1-\theta)y)]^{1/2}$, whose product is $y$. This proves the first inequality; solving its quadratic in $a\ge0$ proves the second. The integrand defining $x$ is strictly positive everywhere off the null endpoint, so $x=0$ forces $\nu_C=0$ and then $a=b=0$. For $x>0$, $b=+\infty$ only gives a vacuous extended bound. For finite $b$ divide (356.4) by $D_j^2$ and use $h_C\le h_{TC}$. The chain rule gives the retained-loss conclusion. If $a>0$ and $b<\infty$, equality in Cauchy–Schwarz requires $y$ to be constant $\nu_C$-almost everywhere. The inherited continuous physical density excludes a nonzero point mass, so finite positive-loss equality is impossible; sharpness is a limiting statement. $\square$

**Proposition 356.2 (Necessary and sufficient endpoint tail control).** For any sequence as above satisfying only $x_j/D_j\to0$, without a reverse bound,

$$
\frac{a_j}{D_j}\longrightarrow0
\quad\Longleftrightarrow\quad
\lim_{\delta\downarrow0}\limsup_{j\to\infty}
\frac1{D_j}\int_{[-1,-1+\delta]}\frac{d\nu_{C,j}(\lambda)}{1+\lambda}=0.
\tag{356.5}
$$

Proof. Necessity follows by positivity since the tail is at most $a_j$. Off the displayed interval, $y\le1/\delta$, so

$$
\int_{\rm off}y\,d\nu_{C,j}
\le[\theta+(1-\theta)/\delta]x_j.
$$

For fixed $\delta$ this vanishes after division by $D_j$. Taking the sequence upper limit and then $\delta\downarrow0$ proves sufficiency. On the tail $y\le\delta y^2$; hence $\sup_j b_j/D_j<\infty$ implies (356.5). Escape toward an unbounded positive likelihood ratio needs no separate bound: the displayed off-tail estimate already controls it. $\square$

## 357. One universal reverse for the actual source and reference

**Corollary 357.1 (Source/reference simulation in a bounded copy window).** Under the sequence hypotheses of Theorem 356.1, let $N_j$ be positive integers with $N_jD_j=O(1)$. The actual binary experiments $\{A_j^{\otimes N_j},B_j^{\otimes N_j}\}$ and $\{(C_jA_j)^{\otimes N_j},(C_jB_j)^{\otimes N_j}\}$ have an exact common forward channel and a common reverse with worst unhalved trace error tending to zero. For each fixed datum a single CPTP reverse $\mathcal R$ works simultaneously for the whole affine path and obeys

$$
\mathcal R(CA)=A,\qquad
\max\!\left\{
\|\mathcal R^{\otimes N}((CA)^{\otimes N})-A^{\otimes N}\|_1,
\|\mathcal R^{\otimes N}((CB)^{\otimes N})-B^{\otimes N}\|_1
\right\}\le2\sqrt{1-e^{-Na}}.
\tag{357.1}
$$

Proof. The universal averaged rotated recovery theorem of Junge, Renner, Sutter, Wilde and Winter, *Universal recovery maps and approximate sufficiency of quantum relative entropy*, [arXiv:1509.07127](https://arxiv.org/abs/1509.07127), supplies a channel depending only on $A,C$, with exact reference recovery and $F(A_t,\mathcal R C A_t)\ge e^{-d_C(t)/2}$ simultaneously for all supported inputs. Complete the map on the orthogonal complement of $\operatorname{supp}CA$ by a fixed state preparation; this changes none of the actual images. Fidelity multiplicativity gives $F(B^{\otimes N},(\mathcal R CB)^{\otimes N})\ge e^{-Na/2}$. The Fuchs–van de Graaf bound gives (357.1). Since $a_j/D_j\to0$ and $N_jD_j$ is bounded, $N_ja_j\to0$. The forward channel is exactly $C_j^{\otimes N_j}$. The same reverse works for a finite family of endpoints with common $A,C$ if the small-loss bounds hold uniformly for every endpoint in that family. $\square$

For environmental compression this reverse may act jointly on the retained system and compressed environment. The experiment here is $\{\sigma,\rho\}$ and its actual forward images. It does not assert common recovery for the different experiment $\{\rho,Y_\sigma(P)\}$ versus $\{C\rho,Y_{C\sigma}(P)\}$ with a recomputed ordinary Petz label. Exact reference recovery by the averaged rotated map does not imply exact recovery of that additional label. The latter experiment is checked directly in the two classical families below.

## 358. Physical saturation with bounded reverse loss and an actual ordinary return

Use the $E\otimes R$ order, where $R$ is a qubit and $E$ has basis $0+,0-,1+,1-$. The common occupied support consists of $(0+,0),(0-,0),(1+,1),(1-,1)$. On it take reference weights $1/4$ each and source weights

$$
\sigma:\ (1/4,1/4,1/4,1/4),\qquad
\rho:\ \left(\frac{\varepsilon(1+u)}4,\frac{\varepsilon(1-u)}4,
\frac{(2-\varepsilon)(1+u)}4,\frac{(2-\varepsilon)(1-u)}4\right),
\quad 0<\varepsilon,u<1.
\tag{358.1}
$$

Their actual retained marginals are $Q=(1/2,1/2)$ and $P=(\varepsilon/2,1-\varepsilon/2)$. The environmental encoder has Kraus operators

$$
|0\rangle\langle0+|,\quad |0\rangle\langle0-|,\quad
|1+\rangle\langle1+|,\quad |1-\rangle\langle1-|,
$$

with three-dimensional output environment. Their adjoint products sum to $I_E$. Put $C=\Lambda\otimes\mathrm{id}_R$, $T=\operatorname{Tr}_{E'}$, and $A=\sigma,B=\rho$. Thus both true retained marginals are exactly preserved at every affine parameter. Define

$$
\mathcal D(u)=\frac{(1+u)\log(1+u)+(1-u)\log(1-u)}2,
\qquad \mathcal H(u)=-\tfrac12\log(1-u^2).
$$

**Proposition 358.1 (Physical sharpness under bounded reverse loss).** For (358.1), with $D=d_{TC}(1)$ and $x,a,b$ as in Theorem 356.1,

$$
D=\mathcal D(u),\quad h_{TC}=\mathcal H(u),\quad
a=\tfrac\varepsilon2\mathcal D(u),\quad b=\tfrac12\mathcal H(u),\quad
x=\frac{1-\theta+\theta\varepsilon}{2\theta^2}
\mathcal D\!\left(\frac{\theta\varepsilon u}{1-\theta+\theta\varepsilon}\right).
\tag{358.2}
$$

Along every joint $\varepsilon,u\downarrow0$, for fixed $0<\theta<1$,

$$
\frac aD=\frac\varepsilon2,\qquad
\frac xD\sim\frac{\varepsilon^2}{2(1-\theta)},\qquad
\frac bD\to\frac12,\qquad\frac{h_{TC}}D\to1,\qquad
\frac{x[\theta a+(1-\theta)b]}{a^2}\to1.
\tag{358.3}
$$

The same channel transports the original ordinary Petz benchmark exactly to its actual recomputation. A common environmental reverse recovers that benchmark exactly and reconstructs the source with unhalved trace error at most $\sqrt{\varepsilon ND}$ on $N$ copies.

Proof. Classical relative entropy splits into marginal entropy plus the source-weighted conditional entropies. Both source conditionals have bias $u$ relative to uniform, giving $D=\mathcal D(u)$; reversed conditionals give $h_{TC}=\mathcal H(u)$. Only the rare fibre is merged, giving $a,b$. At $t=\theta$ that fibre has mass $(1-\theta+\theta\varepsilon)/2$ and bias $\theta\varepsilon u/(1-\theta+\theta\varepsilon)$, which proves $x$. Since $\mathcal D(u)=u^2/2+O(u^4)$ and $\mathcal H(u)=u^2/2+O(u^4)$, (358.3) follows with no restriction on the relative rates. In particular the right side of (356.4) cannot have its leading coefficient reduced; no uniform bound $a/D=O((x/D)^\gamma)$ with $\gamma>1/2$ holds even when $h_{TC}/D$ stays bounded.

For clarity the supported ordinary Petz state is always

$$
Y_\sigma(P)=\sqrt\sigma\,(I_E\otimes Q^{-1/2}PQ^{-1/2})\sqrt\sigma,
$$

with supported inverses. Here it has fibre probabilities $P$ and uniform conditionals on both fibres. The compressed reference has its actual merged conditional on fibre zero and uniform conditional on fibre one. Directly applying the same formula to $C\sigma$ gives $Y_C=CY_\sigma(P)$. The reverse $\mathcal U$ inserts a uniform split on the merged symbol and leaves the other symbols unchanged; its environmental Kraus operators are $|0+\rangle\langle0|/\sqrt2$, $|0-\rangle\langle0|/\sqrt2$, $|1+\rangle\langle1+|$, and $|1-\rangle\langle1-|$. Consequently $\mathcal UY_C=Y_\sigma(P)$ and $D(\rho\|\mathcal UC\rho)=a$. Pinsker's inequality on products gives

$$
\|\rho^{\otimes N}-(\mathcal UC\rho)^{\otimes N}\|_1
\le\sqrt{2Na}=\sqrt{\varepsilon ND}.
$$

The exact root fidelity is $1-(\varepsilon/2)(1-c(u))$, where $c(u)=(\sqrt{1+u}+\sqrt{1-u})/2$. Its loss is $\sim\varepsilon u^2/16\sim a/4$. Thus this is also a direct common reverse for the actual source/Petz experiment in a bounded $ND$ window. The reference retained rank is two, but these commuting examples have no score above six: their full-trace ordinary residual is $u$ and $u^2/\mathcal D(u)\le2$. $\square$

If full product faithfulness is desired in (358.1), mix both inputs with $\tau=I_{E\otimes R}/8$ by the same sufficiently small positive coefficient at each fixed $\varepsilon,u$. Each of the finitely many finite relative entropies converges by joint convexity and lower semicontinuity, also after $C$ and $TC$. Therefore the coefficient can be chosen so the errors in every ratio of (358.3) are $o(\varepsilon^2)$. The retained reference remains $I_R/2$, and the source uses its true mixed marginal. Ordinary Petz labels are recomputed, not retained artificially. The classical grouping still transports the recomputed benchmark exactly, and uniform splitting still gives the ordinary reverse of $C$ for this diagonal reference. Hence the endpoint identity $D(\rho\|\mathcal UC\rho)=a$ and its copy bound persist with the mixed data; in particular $a/D=\varepsilon/2+o(\varepsilon^2)$. The next proposition gives the stronger product-state stability statement needed for an obstruction.

## 359. Exact many-copy obstruction for the recomputed ordinary Petz pair

Change only the last two source weights in (358.1) to $(2-\varepsilon)/4$ each. Thus fibre one is uniform; only the rare fibre has bias $u$. Retain the same actual $\sigma,C,T$, and let $Y=Y_\sigma(P)$ and $Y_C=Y_{C\sigma}(P)$ be the two genuinely computed ordinary Petz states.

**Theorem 359.1 (Divergent reverse scale and exact collective obstruction).** In this modified family,

$$
C\rho=CY=Y_C,\quad
D=a=\tfrac\varepsilon2\mathcal D(u),\quad b=\tfrac12\mathcal H(u),\quad
\frac{x}{D}\sim\frac\varepsilon{1-\theta}\to0,\quad
\frac aD=1,\quad\frac bD\sim\frac1\varepsilon\to\infty
\tag{359.1}
$$

along every joint $\varepsilon,u\downarrow0$. In fact $h_{TC}=b$. For any $N$ define the best worst-case common reverse error by

$$
e_N=\inf_{\mathcal A\ {\rm CPTP}}\max\!\left\{
\|\mathcal A((C\rho)^{\otimes N})-\rho^{\otimes N}\|_1,
\|\mathcal A(Y_C^{\otimes N})-Y^{\otimes N}\|_1\right\}.
$$

Then exactly, at finite parameters,

$$
e_N=\tfrac12\|\rho^{\otimes N}-Y^{\otimes N}\|_1.
\tag{359.2}
$$

For any sequence with $ND\to\ell\in(0,\infty)$,

$$
e_N\longrightarrow2\Phi(\sqrt{\ell/2})-1>0,
\tag{359.3}
$$

where $\Phi$ is the standard normal distribution function. The original equal-prior testing risk tends to $\Phi(-\sqrt{\ell/2})$ while the encoded risk is exactly $1/2$. These testing risks use the usual error probability; $e_N$ uses the unhalved trace norm.

Proof. The ordinary benchmark uses the true marginal $P$ and both uniform reference conditionals. After the encoder the only biased split has disappeared, so $C\rho=CY=Y_C$ exactly. Conditional entropy splitting gives $D=a=\varepsilon\mathcal D(u)/2$ and $h_{TC}=b=\mathcal H(u)/2$. The midpoint formula for $x$ is unchanged from (358.2), proving (359.1). In addition, for every fixed $\delta>0$ the off-tail estimate in Proposition 356.2 and $a/D=1$ imply

$$
\frac1D\int_{[-1,-1+\delta]}(1+\lambda)^{-1}\,d\nu_C(\lambda)\to1.
$$

Thus the entire normalized removed endpoint mass escapes toward the negative endpoint, rather than being cancelled by another measure.

Every common decoder sees the same encoded input and produces one state $\omega$. The triangle inequality gives $\max(\|\omega-\rho^{\otimes N}\|_1,\|\omega-Y^{\otimes N}\|_1)\ge\|\rho^{\otimes N}-Y^{\otimes N}\|_1/2$. The constant channel preparing their midpoint attains equality. This proves (359.2) over all quantum CPTP decoders, including collective ones.

To compute its limit, the one-observation log likelihood $L=\log(\rho/Y)$ takes values $\log(1+u),\log(1-u),0$. Under $Y$ the first two probabilities are $\varepsilon/4$ each; under $\rho$ they are $\varepsilon(1+u)/4,\varepsilon(1-u)/4$. Thus

$$
\mathbb E_\rho L=D,\qquad \mathbb E_Y L=-\tfrac\varepsilon2\mathcal H(u)=-D(1+o(1)),
\qquad\operatorname{Var}_\rho L\sim\operatorname{Var}_Y L\sim\tfrac\varepsilon2u^2\sim2D.
$$

The variance identities follow by squaring $\log(1\pm u)=\pm u+O(u^2)$ and subtracting squared means $O(\varepsilon^2u^4)=o(\varepsilon u^2)$. The maximum centered increment is $O(u)\to0$, whereas the sum variance tends to $2\ell>0$. The triangular-array Lindeberg theorem therefore gives normal limits $(+\ell,2\ell)$ under $\rho^{\otimes N}$ and $(-\ell,2\ell)$ under $Y^{\otimes N}$. These limits have no mass at zero; for example the probability of a tie is bounded by the probability of lying in any fixed interval about zero, whose limiting mass tends to zero with the interval. The exact likelihood-threshold test consequently has equal-prior error tending to $\Phi(-\sqrt{\ell/2})$. For diagonal states it is an actual joint projective measurement and also quantum-optimal. The identity between equal-prior error and total variation, together with (359.2), gives (359.3). $\square$

**Proposition 359.2 (Quantified faithful smoothing of the actual four-label experiment).** The limit (359.3), $x/D\to0$, $a/D\to1$, and $b/D\sim1/\varepsilon$ can hold with both physical inputs faithful on the full product at every index. The compressed ordinary label must be recomputed after smoothing. Coincidence of the two encoded hypotheses is needed for the exact supported formula (359.2), but is not required to transfer its positive limiting value.

Proof. Index the supported family by $j$, with $N_jD_j\to\ell$, and choose $\kappa_j\downarrow0$. For each fixed $j$ mix $\rho_j,\sigma_j$ with the same $\tau=I/8$, obtaining $\rho'_j,\sigma'_j$. Recompute $P'_j,Q'_j,Y'_j=Y_{\sigma'_j}(P'_j)$ and $Y'_{C,j}=Y_{C\sigma'_j}(P'_j)$. Choose the positive mixing coefficient so that every relative entropy entering $D_j,a_j,b_j,x_j$ changes by at most $\kappa_jD_j\varepsilon_j$ (after division by $\theta^2$ when applicable), and each of the four one-copy labels $\rho_j,Y_j,C\rho_j,Y_{C,j}$ moves in full trace norm by at most $\kappa_j/N_j$.

These simultaneous finite conditions are possible: all entropies before mixing are finite for their respective common-support pairs. Joint convexity with the common mixing state bounds each mixed relative entropy above by $(1-\eta)$ times the original; lower semicontinuity gives the matching lower limit as $\eta\downarrow0$. The same applies to reverse pairs, channel images and the affine midpoint. The retained $P_j,Q_j$ and compressed reference marginal are strictly positive for each fixed $j$, so square-root continuity on positive semidefinite matrices and inverse-square-root continuity on these retained marginals give continuity of both actual ordinary Petz labels, even though their joint supports grow. Therefore all entropy and trace bounds can be met with one sufficiently small coefficient. No uniform spectral continuity modulus is assumed.

The finite sum of entropy errors is $O(\kappa_jD_j\varepsilon_j)$. Consequently $D'_j/D_j\to1$, $a'_j/D'_j\to1$, $x'_j/D'_j\to0$, and $b'_j/D'_j\sim1/\varepsilon_j$, with $N_jD'_j\to\ell$. For density matrices the telescope inequality gives

$$
\|U^{\otimes N}-V^{\otimes N}\|_1\le N\|U-V\|_1.
$$

All four block labels therefore move by at most $\kappa_j$. For any decoder, trace contractivity and triangle inequality bound the change of each reconstruction error by the input-label change plus target-label change, hence by $2\kappa_j$. Taking maxima and then infima over the same class of CPTP decoders gives $|e'_{N_j}-e_{N_j}|\le2\kappa_j$. This proves the same limit (359.3) for faithful physical inputs and the actual recomputed labels. The exact forward map is still $C^{\otimes N_j}$; the positive reverse obstruction survives its small encoded-label discrepancy. $\square$

### 359.3 Sources, validation and formalization boundary

The owner proofs are *Sharp midpoint-to-endpoint control from the inherited physical entropy measure*, `spectral-compression.txt`, and *An exact operational obstruction when the reverse entropy budget diverges*, `reverse-tail-experiment.txt` (5 December 2026). The independent Pro audit `compression-oracle-audit.txt` approved the analytic inequalities and obstruction with explicit singular-reverse, recovery-scope and product-smoothing qualifications. The independent Codex audit `measure-audit/audit.txt` required attribution to base-volume §§21–24 and distinguished the two recovery experiments; those corrections are incorporated here. Its independent physical-channel quadrature replay included noncommuting and singular-supported references, moments through degree three, endpoint and reverse transforms, and 85-digit saturation checks. Floating-point discrepancies were below $9\times10^{-15}$ for transforms and $1.1\times10^{-15}$ for channel additivity. These finite checks corroborate the proofs and do not supply their universal quantifiers.

The publication replay `compression-publication/verify.py` separately checked 54 physical cases at 80 decimal digits, including the two actual Petz recomputations and common full-product smoothing, with maximum entropy-identity discrepancy below $2\times10^{-80}$. It also summed the finite-copy optimal likelihood test through the conditional binomial counts on 15 triangular-array instances at $\ell=1/4,1,4$. At $\varepsilon=u=1/80$ the reverse errors differ from (359.3) by less than $5\times10^{-6}$; the omitted binomial mass was bounded separately below $3\times10^{-14}$. The sums use floating-point arithmetic and are not interval certificates.

The physical Helstrom/Stieltjes law, its uniqueness, and the positive factorization measure are established suppliers from the cited canonical Theory, not claimed as new. The universal recovery channel is literature-attested by the cited theorem; the weighted Cauchy–Schwarz interpolation, its normalized tail application, physical saturation and the exact modified-family obstruction are repository-derived ordinary mathematics. Historical priority beyond these stated sources has not been established. The many-copy limit also uses the classical triangular-array Lindeberg theorem and the elementary total-variation testing identity. The two explicit Petz computations use their actual references and retained marginals.

A scoped Lean candidate is Theorem 356.1's finite-positive-measure Cauchy–Schwarz inequality, followed by Proposition 356.2's normalized tail equivalence; the matrix and recovery conclusions depend on their separately stated suppliers. This append claims no Lean compilation, kernel coverage, freezing or official entropy-score acceptance. It supplies no encoder existence theorem, no general transport theorem for recomputed noncommutative ordinary Petz benchmarks, no new strict score above six, and no resolution of the unrestricted retained-qubit $C(2)=6$ problem. The zero-leading-loss and general strict-excess boundaries retained by §§349–352 remain outstanding.

## 追加锚（本行以下为增补区）

## 360. Actual quartic loss in a flat coherent environmental family

This batch continues §§353–359 without changing prior text. The retained space is $R=\mathbb C^2$; all spaces are finite dimensional, all logarithms are natural, and

$$
P=\operatorname{Tr}_E\rho,\quad Q=\operatorname{Tr}_E\sigma,\quad
Y=\sqrt\sigma(Q^{-1/2}PQ^{-1/2}\otimes I_E)\sqrt\sigma,\quad
\Delta=D(\rho\|\sigma)-D(P\|Q).
$$

The entropy score is $\|\rho-Y\|_1^2/\Delta$ with the **full** trace norm. Root fidelity is $F(X,Y)=\|\sqrt X\sqrt Y\|_1$, squared Bures distance is $d_B^2=2(1-F)$, and statistical distance is $d_{\rm tr}=\|X-Y\|_1/2$. These conventions also apply to the recomputed experiments below.

Fix a faithful environmental density $A$, Hermitian trace-zero $D,C$, a complex matrix $W$ with $\operatorname{Tr}W=0$, and $0<k<1$. Put $q=1-k^2$, $s=\sqrt{1-t^2}$, and

$$
\begin{aligned}
P_t&=\begin{pmatrix}t^2&kts\\kts&s^2\end{pmatrix},\qquad B_e=A+eD,\\
\rho_{t,e}&=\begin{pmatrix}t^2(A+qeC)&ktsA\\ktsA&s^2A\end{pmatrix},\quad
M_{t,e}=\begin{pmatrix}B_e&teW\\teW^*&A\end{pmatrix},\\
Q_\tau&=\operatorname{diag}(1-\tau,\tau),\quad
\sigma_{t,e,\tau}=(\sqrt{Q_\tau}\otimes I)M_{t,e}(\sqrt{Q_\tau}\otimes I).
\end{aligned}
\tag{360.1}
$$

Block order is retained coordinate first. The marginals are exactly $P_t,Q_\tau$ and both traces are one. The source Schur complement is $qt^2(A+eC)$; that of $M$ is

$$
F_{t,e}=A-t^2e^2W^*B_e^{-1}W.
\tag{360.2}
$$

Consequently all four states are faithful for sufficiently small positive $t,\tau$ and $|e|$, since $\det P_t=qt^2(1-t^2)>0$.

Write $\mathcal T_A=D\log_A$, and let $\mathcal S_A$ be the square-root derivative, characterized by $\sqrt A\mathcal S_A(H)+\mathcal S_A(H)\sqrt A=H$. Set

$$
\begin{aligned}
b_A(H)&=\operatorname{Tr}H\mathcal T_A(H),\qquad E_W=\operatorname{Tr}W^*A^{-1}W,\\
G&=\frac{k^2}{2}b_A(D)+\frac q2 b_A(C-D)+E_W,\\
T&=k\mathcal S_A(D)\sqrt A+A^{-1/2}W\sqrt A.
\end{aligned}
\tag{360.3}
$$

**Theorem 360.1 (Nonzero actual quartic loss in a flat family).** Unless $C=D=W=0$, one has $G>0$, and the actual faithful states (360.1) on $e=t$, $\tau=t^{20}$ satisfy

$$
\Delta=Gt^4+o(t^4)>0,\qquad
\|\rho-Y\|_1=2\|T\|_1t^2+o(t^2),\qquad
\frac{\|\rho-Y\|_1^2}{\Delta}\longrightarrow\frac{4\|T\|_1^2}{G}.
\tag{360.4}
$$

These are aligned jets with quadratic coefficient $g=0$ in Theorem 351.1: its leading data are $B=A$, $R=A$, $Z=kA$, $U=V=W_{\rm leading}=0$, and $L=qA$. Its positive-$g$ conclusion cannot be divided by this vanishing coefficient.

Proof. First justify the reference collapse with $A$ fixed faithful. Uniformly in a small fixed neighborhood of $\operatorname{diag}(A,A)$,

$$
\sqrt\sigma(Q_\tau^{-1/2}\otimes I)=K_0+O(\sqrt\tau),\qquad
K_0=\begin{pmatrix}\sqrt{B_e}&B_e^{-1/2}teW\\0&\sqrt{F_{t,e}}\end{pmatrix}.
\tag{360.5}
$$

For $a=\sqrt{\tau/(1-\tau)}$, the low invariant graph of $\begin{psmallmatrix}B_e&ateW\\ateW^*&a^2A\end{psmallmatrix}$ is $[aL;I]$, where
$B_eL+teW=a^2L(teW^*L+A)$. Uniform invertibility gives $L=-B_e^{-1}teW+O(a^2)$. Orthogonal graph compression gives high block $B_e+O(a^2)$, low block $a^2(F_{t,e}+O(a^2))$, and projection rotation $O(a)$. Square-root calculus, or its block equations, proves (360.5). Logarithm calculus has error $O(a(1+|\log a|))$ after subtracting the limiting diagonal logarithms. The exact marginal cancels the scalar low logarithm against $\log Q_\tau$. Hence, writing $N_0=\|\rho-K_0(P_t\otimes I)K_0^*\|_1$,

$$
\begin{aligned}
|\|\rho-Y\|_1-N_0|&=O(\sqrt\tau),\quad
|\Delta-\Delta_0|=O(\sqrt\tau(1+|\log\tau|)),\\
\Delta_0&=\operatorname{Tr}\rho\log\rho-\operatorname{Tr}P_t\log P_t
-t^2\operatorname{Tr}(A+qeC)\log B_e-s^2\operatorname{Tr}A\log F_{t,e}.
\end{aligned}
\tag{360.6}
$$

Here $\Delta_0$ is a limit of physical losses, not relative entropy evaluated at $\tau=0$.

The singular source needs a uniform entropy expansion. Put $\rho_0=P_t\otimes A$ and $H_t=qt^2|0\rangle\langle0|\otimes C$. Since $qt^2|0\rangle\langle0|\le P_t$,
$-c_0\rho_0\le H_t\le c_0\rho_0$ for $c_0=\|A^{-1/2}CA^{-1/2}\|$. For $|e|c_0<1/2$, resolvents of $\rho_0+uH_t$ compare to those of $\rho_0$ by factors $1+O(|u|)$. Their tensor products compare the Hessian quadratic forms, even for indefinite $C$. Twice integrating the Hessian therefore gives remainder $O(|e|^3\mathcal H_t)$, uniformly in $t$, where

$$
\mathcal H_t=\operatorname{Tr}H_tD\log_{\rho_0}(H_t).
$$

Indeed, if $\lambda_\pm,u_\pm$ are the eigenpairs of $P_t$, $w_i=|\langle0,u_i\rangle|^2$, and $a_j$ are the eigenvalues of $A$, then

$$
\mathcal H_t=t^4q^2\sum_{i,l,j,m}w_iw_l|C_{jm}|^2
\frac{\log(\lambda_i a_j)-\log(\lambda_l a_m)}{\lambda_i a_j-\lambda_l a_m}.
\tag{360.7}
$$

Divided differences take continuous values. Since $\lambda_-=qt^2+O(t^4)$, $w_-=1+O(t^2)$ and $w_+=O(t^2)$, the low-low part divided by $t^2$ tends to $q b_A(C)$; the cross and high-high parts are $O(t^6(1+|\log t|))$ and $O(t^8)$. Thus

$$
\operatorname{Tr}\rho\log\rho-\operatorname{Tr}\rho_0\log\rho_0
=eqt^2\operatorname{Tr}C\log A+\tfrac12e^2t^2[qb_A(C)+o(1)]+O(t^2|e|^3).
\tag{360.8}
$$

The first derivative's $\log P_t$ term vanishes because $\operatorname{Tr}C=0$. Faithful environmental calculus gives

$$
\begin{aligned}
\operatorname{Tr}(A+qeC)\log(A+eD)
&=\operatorname{Tr}A\log A+qe\operatorname{Tr}C\log A
+e^2[q\operatorname{Tr}C\mathcal T_A(D)-b_A(D)/2]+O(e^3),\\
\operatorname{Tr}A\log F_{t,e}
&=\operatorname{Tr}A\log A-t^2e^2E_W+O(t^2|e|^3+t^4e^4).
\end{aligned}
\tag{360.9}
$$

Here $\operatorname{Tr}A\mathcal T_A(D)=\operatorname{Tr}D=0$ and $\operatorname{Tr}A D^2\log_A[D,D]=-b_A(D)$, by twice differentiating $\operatorname{Tr}(A+eD)\log(A+eD)$. Using $\operatorname{Tr}\rho_0\log\rho_0=\operatorname{Tr}P_t\log P_t+\operatorname{Tr}A\log A$, all linear terms cancel. Equations (360.6)–(360.9) give $\Delta_0/(t^2e^2)\to G$.

Multiplication of the actual triangular return gives upper-right residual
$kts[A-\sqrt{B_e}\sqrt F]-s^2B_e^{-1/2}teW\sqrt F=-teT+o(te)$.
The diagonal residuals are $O(t^2|e|)$ and $O(t^2e^2)$, so the residual divided by $te$ tends to $\begin{psmallmatrix}0&-T\\-T^*&0\end{psmallmatrix}$ with norm $2\|T\|_1$. On $e=t,\tau=t^{20}$ the loss error is $O(t^{10}(1+|\log t|))=o(t^4)$ and the norm error is $o(t^2)$. Positive definiteness of $b_A$ and $k,q>0$ prove the assertion about $G$. This proves the theorem.

## 361. A strict noncommuting gap and sharp limiting six

**Corollary 361.1 (Coherent obstruction and sharpness in the flat class).** For $D\ne0$ define

$$
\beta_A(D)=\frac{4\operatorname{Tr}\mathcal S_A(D)^2}{b_A(D)}.
$$

Then $0<\beta_A(D)\le1$, with $\beta_A(D)<1$ exactly when $[A,D]\ne0$, and

$$
\frac{4\|T\|_1^2}{G}\le4+2\beta_A(D)\le6.
\tag{361.1}
$$

For $D=0$ the bound is four, or zero if also $W=0$ and $G>0$. Each fixed noncommuting choice has actual finite score below six eventually on the path of Theorem 360.1. Six is the sharp limiting constant for this entire specified flat family.

Proof. Schatten Cauchy–Schwarz and $\operatorname{Tr}A=1$ give
$\|\mathcal S_A(D)\sqrt A\|_1\le\sqrt{\operatorname{Tr}\mathcal S_A(D)^2}$ and $\|A^{-1/2}W\sqrt A\|_1\le\sqrt{E_W}$.
Scalar Cauchy–Schwarz with denominator $k^2b_A(D)/2+E_W\le G$ proves (361.1). In an eigenbasis of $A$, the coefficients of the two quadratic forms are $1/(\sqrt a+\sqrt b)^2$ and $(\log a-\log b)/(a-b)$. The inequality

$$
\frac4{(\sqrt a+\sqrt b)^2}\le\frac{\log a-\log b}{a-b}
\tag{361.2}
$$

has equality exactly at $a=b$. For $x=\sqrt{a/b}>1$ it is $\log x\ge2(x-1)/(x+1)$, whose difference has derivative $(x-1)^2/[x(x+1)^2]>0$; symmetry handles $x<1$. This proves strictness exactly on noncommuting entries.

For sharpness choose $A=I/2$, $C=D=\operatorname{diag}(-1,1)$ and $W=kD$. Then $b_A(D)=4$, $E_W=4k^2$, $G=6k^2$ and $T=(3k/2)D$, giving limit six. Thus the coefficient-four positive-$g$, $A=B$ branch does not extend to all flat jets. A genuinely noncommuting example is $A=\operatorname{diag}(3/4,1/4)$, $C=D=\begin{psmallmatrix}0&1/4\\1/4&0\end{psmallmatrix}$, $W=kD$. Direct substitution gives

$$
\frac{4\|T\|_1^2}{G}=\frac{4(1+4/\sqrt3)^2}{2\log3+16/3}
=5.81743643260905\ldots,\qquad
\beta_A(D)=\frac4{(2+\sqrt3)\log3}<1.
$$

All these examples are physical states (360.1), completing the proof.

## 362. The signed correction when the retained mass is proportional to the squared perturbation

For $a=1/2$, $h=k\sqrt{p(1-p)}$, $j\in\{+1,-1\}$, define

$$
\begin{aligned}
b_j&=a-je,\quad c_j=-jk\sqrt p\,e,\quad
M_j=\begin{pmatrix}b_j&c_j\\c_j&a\end{pmatrix},\\
X_j&=\begin{pmatrix}p(a-jqe)&ah\\ah&a(1-p)\end{pmatrix},\quad
P=\begin{pmatrix}p&h\\h&1-p\end{pmatrix},\\
B_j&=\sqrt{Q_\tau}M_j\sqrt{Q_\tau},\qquad
\rho=X_+\oplus X_-,\quad\sigma=B_+\oplus B_-.
\end{aligned}
\tag{362.1}
$$

These are (360.1), after permutation, with $t=\sqrt p$, $A=I/2$, $C=D=\operatorname{diag}(-1,1)$, $W=kD$. Exactly $\sum X_j=P$, $\sum M_j=I$, and

$$
\det X_j=qp(1-p)ab_j,\quad\det M_j=ab_j-k^2pe^2,\quad
\det P=qp(1-p),\quad\det B_j=\tau(1-\tau)\det M_j.
$$

**Proposition 362.1 (Strict signed critical-window correction).** For fixed $r>0$, $0<k<1$, put $p=re^2$ and $\tau=e^{20}$. All states and marginals are faithful with positive actual loss for sufficiently small $e>0$, and

$$
\frac{\|\rho-Y\|_1^2}{\Delta}
=6-[6+4r(1-k^2)]e^2+O(e^4(1+|\log e|))<6.
\tag{362.2}
$$

The remainder is uniform for $r$ in a positive compact interval and $k$ in a compact subinterval of $(0,1)$.

Proof. With $f_j=a-k^2pe^2/b_j$ and $K_j=\begin{psmallmatrix}\sqrt{b_j}&c_j/\sqrt{b_j}\\0&\sqrt{f_j}\end{psmallmatrix}$, let $\Delta_0,N_0$ be the collapsed quantities from (360.6). We establish the uniform two-variable expansions

$$
\begin{aligned}
\frac{\Delta_0}{k^2pe^2}
&=6+20e^2-(4+2q)p+O(e^4+pe^2+p^2(1+|\log p|)),\\
\frac{N_0^2}{k^2pe^2}
&=36+84e^2-(24+36q)p+O(e^4+pe^2+p^2).
\end{aligned}
\tag{362.3}
$$

Let $\lambda$ be the small eigenvalue of $P$. Then $\lambda=qp-qk^2p^2+O(p^3)$. For $X_j$, its trace and determinant are $T_j=a-jqpe$, $H_j=qp(1-p)ab_j$, so its small eigenvalue obeys

$$
\lambda_j=H_j/T_j+H_j^2/T_j^3+O(p^3)
=qpb_j-qk^2p^2b_j+O(p^3).
$$

After factoring out $p$, these are jointly analytic near $p=e=0$. Thus $\delta_j=\lambda_j-b_j\lambda=p^3R_j(p,e)$ with bounded first two $e$ derivatives. At $e=0$ it vanishes exactly, and flag symmetry gives $\delta_j=O(p^3|e|)$, $\sum_j\delta_j=O(p^3e^2)$. For $f(x)=x\log x$, expansion at $b_j\lambda$ now gives summed low-entropy error $O(p^3e^2(1+|\log p|))$: the common $\log\lambda$ multiplies the summed $\delta_j$, and $\log b_j-\log a=O(e)$. The quadratic error is $O(p^5e^2)$. The large eigenvalues are $a(1-\lambda)+je(\lambda-qp)-\delta_j$; smoothness near $a$ gives summed error $O(p^3e^2)$. Therefore the exact source entropy increment is

$$
\begin{aligned}
S_{\rm src}(p,e)-S_{\rm src}(p,0)
&=\lambda H(e)+O(p^3e^2(1+|\log p|)),\\
H(e)&=\sum_jb_j\log(b_j/a)=2e^2+\tfrac43e^4+O(e^6),\\
S_{\rm src}(p,e)-S_{\rm src}(p,0)
&=2qpe^2+\tfrac43qpe^4-2qk^2p^2e^2
+O(pe^6+p^2e^4+p^3e^2(1+|\log p|)).
\end{aligned}
\tag{362.4}
$$

Here $S_{\rm src}=\operatorname{Tr}\rho\log\rho$. In particular the $p\log p$ cancellation has been retained. The remaining terms in
$\Delta_0=S_{\rm src}-\operatorname{Tr}P\log P-\sum_j[p(a-jqe)\log b_j+a(1-p)\log f_j]$
vanish jointly with the source increment at $e=0$, and their scalar expansions are

$$
\begin{aligned}
-\sum_jp(a-jqe)\log(b_j/a)
&=p[(2-4q)e^2+(4-16q/3)e^4+O(e^6)],\\
-a(1-p)\sum_j\log(f_j/a)
&=4k^2pe^2+16k^2pe^4-4k^2p^2e^2+O(pe^6+p^2e^4).
\end{aligned}
$$

Adding proves the loss expansion in (362.3).

For the actual residual $E_j=X_j-K_jPK_j^*$, the entries are exactly

$$
\begin{aligned}
(E_j)_{00}&=p(a-jqe)-pb_j-2hc_j-(1-p)c_j^2/b_j,\\
(E_j)_{11}&=(1-p)(a-f_j),\\
(E_j)_{01}&=ah-\sqrt{f_j}(\sqrt{b_j}h+c_j(1-p)/\sqrt{b_j}).
\end{aligned}
\tag{362.5}
$$

For small positive $p,e$, each determinant is negative: after division by $k\sqrt p\,e$, its off-diagonal tends to $3j/2$ and its diagonal entries tend to zero. Thus $\|E_j\|_1=\sqrt{((E_j)_{00}-(E_j)_{11})^2+4(E_j)_{01}^2}$. The normalized squared total norm $N_0^2/(k^2pe^2)$ is analytic in $p,e$, even in $e$: the normalized off-diagonal is analytic, the normalized diagonal difference is $\sqrt p$ times an analytic function, and the outer roots have positive value at the origin. Its two axes determine the required coefficients. At $p=0$ it is $4T(e)^2/e^2$, where

$$
T(e)=\sqrt a\left(\frac{a+2e}{\sqrt{a+e}}-\frac{a-2e}{\sqrt{a-e}}\right)
=3e+\tfrac72e^3+O(e^5).
$$

At $e=0$, differentiating (362.5) gives diagonal derivatives $jk^2p(1+2\sqrt{1-p}),0$ and off-diagonal derivative $jk\sqrt p[1-p+\sqrt{1-p}/2]$. The resulting normalized squared norm is
$4(1+2\sqrt{1-p})^2(1-qp)=36-(24+36q)p+O(p^2)$.
This proves the second expansion, including diagonal errors.

Division in (362.3) gives $N_0^2/\Delta_0=6-6e^2-4qp+O(e^4+pe^2+p^2(1+|\log p|))$. At $p=re^2,\tau=e^{20}$, (360.6) changes the score through the loss by $O(e^6(1+|\log e|))$ and through the norm by $O(e^8)$, since $\Delta_0\sim6k^2re^4$, $N_0\sim6k\sqrt r\,e^2$. This proves (362.2), faithfulness, positivity and compact uniformity. For $k^2=1/2,r=1$ the correction is $-8e^2$. This does not optimize the other free parameters of Theorem 350.2 in this critical window.

## 363. Sharp physical flag amplification under genuine recomputation

Let $a_i,b_i>0$ be probability vectors and put

$$
c=\sum_i\sqrt{a_ib_i},\quad D_H=1-c,\quad
w_i=\sqrt{a_ib_i}-cb_i,\quad H_i=w_i/\sqrt{b_i}.
$$

Then $\sum w_i=\sum\sqrt{b_i}H_i=0$, $\sum H_i^2=1-c^2$. For $s=\sqrt{1-t^2}$, $p_t=(t,s)^T$, $P_t=p_tp_t^*$, use the physical flag blocks

$$
\rho_i=a_iP_t,\quad M_i=\begin{pmatrix}b_i&tw_i\\tw_i&a_i\end{pmatrix},\quad
\sigma_i=\sqrt{Q_\tau}M_i\sqrt{Q_\tau}.
\tag{363.1}
$$

Exactly $\sum\rho_i=P_t$, $\sum M_i=I$, $\sum\sigma_i=Q_\tau$; reference positivity follows from $a_ib_i-t^2w_i^2>0$ for small $t$. Write $\mathcal M=\mathrm{id}_R\otimes\mathcal K$ for a classical flag channel, and distinguish the genuinely recomputed benchmark $Z=R_{\mathcal M\sigma,Q_\tau}(P_t)$ from $\mathcal M Y$.

**Theorem 363.1 (Sharp output-mass Bures amplification).** For $a\ne b$, let the flag channel have at least two positive output masses, discarding every zero-mass output row. Define

$$
A_g=\sum_iK_{g|i}a_i,\quad B_g=\sum_iK_{g|i}b_i,\quad
C_g=\sum_iK_{g|i}\sqrt{a_ib_i},\quad
d_g=\sqrt{A_gB_g}-C_g,\quad p_{\min}=\min_gB_g>0.
$$

Here $K_{g|i}\ge0$, $\sum_gK_{g|i}=1$; its CPTP Kraus operators are $\sqrt{K_{g|i}}|g\rangle\langle i|$. With superscript zero denoting the controlled $\tau\downarrow0$ return,

$$
\Xi=\lim_{t\to0}\frac{d_B(\rho,Y^0)^2}{t^2}=D_H^2,\quad
\Xi_{\mathcal K}=\lim_{t\to0}\frac{d_B(\mathcal M\rho,Z^0)^2}{t^2}
=\sum_g\left(D_H\sqrt{B_g}-\frac{d_g}{\sqrt{B_g}}\right)^2,
\quad\frac{\Xi_{\mathcal K}}\Xi\le\frac{1-p_{\min}}{p_{\min}}.
\tag{363.2}
$$

For each $p_{\min}=r\in(0,1/2]$, deterministic three-to-two grouping attains equality. These coefficients are limits of faithful finite states, for example using $\tau=t^{12}$ and replacing $P_t$ by $(1-t^{30})P_t+t^{30}I/2$ for fixed positive $a,b$.

Proof. The limiting amplitude and return at flag $i$ are

$$
K_i^0=\begin{pmatrix}\sqrt{b_i}&tH_i\\0&\sqrt{a_i-t^2H_i^2}\end{pmatrix},\quad
y_i^0=K_i^0p_t=(t\sqrt{b_i}+tsH_i,\ s\sqrt{a_i-t^2H_i^2})^T.
$$

Exactly $\sum_i(K_i^0)^*K_i^0=I$ and $\sum_i\|y_i^0\|^2=1$. All overlaps with $\sqrt{a_i}p_t$ are positive for small $t$, so

$$
d_B(\rho,Y^0)^2=\sum_i\|y_i^0-\sqrt{a_i}p_t\|^2.
\tag{363.3}
$$

Its component differences are $t[D_H\sqrt{b_i}+(s-1)H_i]$ and $s\sqrt{a_i}[\sqrt{1-t^2H_i^2/a_i}-1]$, proving $\Xi=D_H^2$. The actual grouped effect is $\begin{psmallmatrix}B_g&tW_g\\tW_g&A_g\end{psmallmatrix}$ with $W_g=C_g-cB_g$. Applying the same amplitude computation gives (363.2). Weighted Cauchy–Schwarz gives $d_g\ge0$, and $S=\sum_gd_g\le D_H$, because $\sum_g\sqrt{A_gB_g}\le1$ and $\sum_gC_g=c$. Also $\sum_gd_g^2/B_g\le S^2/p_{\min}$. With $x=S/D_H\in[0,1]$,

$$
\Xi_{\mathcal K}/D_H^2\le1-2x+x^2/p_{\min}\le1/p_{\min}-1,
$$

the last step being convexity and $p_{\min}\le1/2$. Zero-mass rows are discarded before any division or minimum; since every $b_i>0$, such a row is identically zero and its deletion loses no mass.

For sharpness group the last two coordinates of

$$
\begin{aligned}
a&=(1-r,3r/4,r/4),\qquad b=(1-r,r/4,3r/4),\\
f&=\sqrt3/2,\quad d=1-f,\quad\ell=\tfrac12\log3,\quad c=1-rd.
\end{aligned}
\tag{363.4}
$$

Then $A=B=(1-r,r)$, $d_0=0$, $d_1=rd=D_H$, $W_0=rd(1-r)=-W_1$, and

$$
G_r=D(a\|b)+1-c^2=r\ell+2rd-r^2d^2,\quad
E_r=\sum_gW_g^2/B_g=rd^2(1-r),\quad
\Xi=r^2d^2,\quad\Xi_{\mathcal K}=E_r.
\tag{363.5}
$$

The ratio is $(1-r)/r$, hence unbounded with fixed output dimension two. The finite-parameter realization follows from the square-root and smoothing estimates proved next, which give Bures error $O(t^6+t^{15})=o(t)$ on the stated fixed-$a,b$ path. This is a sharp coefficient law for this cancellation family of classical flag channels, not a general finite-parameter bound for quantum encoders.

## 364. A faithful path and exact directional statistical deficiencies

Use (363.4), its fixed three-to-two grouping, and the single path

$$
r=1/m,\quad t=r^2,\quad\tau=r^{24},\quad\mu=r^{60},\quad
P_\mu=(1-\mu)P_t+\mu I/2,\quad\rho_i=a_iP_\mu,
\qquad m\ge2.
\tag{364.1}
$$

The reference remains (363.1). All full states and actual marginals are faithful at every finite $m$. Define $K=\ell+2d>0$, $\alpha=d^2/K=0.02196277176013114\ldots$, and let $\Delta'$ be the actual compressed loss.

**Theorem 364.1 (Physical amplification and a nonvanishing agreement scale).** Along (364.1),

$$
\begin{aligned}
\Delta&\sim t^2G_r\sim r^5K,&\Delta'&\sim t^2E_r,\\
d_B(\rho,Y)^2&\sim t^2r^2d^2,&d_B(\mathcal M\rho,Z)^2&\sim t^2E_r,\\
\frac{1-F(\mathcal M\rho,Z)}{1-F(\rho,Y)}&\sim\frac{1-r}{r}\to\infty,&
\frac{1-F(\mathcal M Y,Z)}\Delta&\longrightarrow\alpha/2.
\end{aligned}
\tag{364.2}
$$

Both actual losses are positive eventually. For $N=\lfloor\lambda/\Delta\rfloor$, $\lambda>0$,

$$
F(\rho^{\otimes N},Y^{\otimes N})\to1,\qquad
F((\mathcal M\rho)^{\otimes N},Z^{\otimes N})\to e^{-\alpha\lambda/2},\qquad
F((\mathcal M Y)^{\otimes N},Z^{\otimes N})\to e^{-\alpha\lambda/2}.
\tag{364.3}
$$

Proof. Divide the common input flag by $1-r$, each rare flag by $r$, and the grouped flags by $(1-r,r)$. The normalized $a,b$ coordinates are in $\{1,1/4,3/4\}$ and normalized $w$ stay in a compact set with a positive effect determinant floor for small $t$. For each such normalized block $S=\sqrt{Q_\tau}\begin{psmallmatrix}b&tw\\tw&a\end{psmallmatrix}\sqrt{Q_\tau}$, the identity

$$
\sqrt S=\frac{S+\sqrt{\det S}I}{\sqrt{\operatorname{Tr}S+2\sqrt{\det S}}}
$$

gives $\|\sqrt S Q_\tau^{-1/2}-K^0\|\le C\sqrt\tau$ uniformly. Its high and low eigenvalues are $(1-\tau)b+O(\tau)$ and $\tau(a-t^2w^2/b)(1+O(\tau))$, with projection rotation $O(\sqrt\tau)$. Logarithm calculus therefore has error $O(\sqrt\tau(1+|\log\tau|))$ after subtracting diagonal limiting logarithms. Scalar flag logarithms cancel exactly, as do the retained scalar logarithms by the exact marginal. Thus

$$
|\Delta_\tau(P_t)-\Delta_0(P_t)|\le C\sqrt\tau(1+|\log\tau|),\quad
d_B(Y_\tau(P_t),Y^0(P_t))\le C\sqrt\tau,
\tag{364.4}
$$

also for the grouped family. The Bures estimate follows by summing squared errors of normalized amplitudes with their flag masses.

For the product source, even after smoothing, the retained entropy cancels exactly:
$\Delta(P_\mu)=\sum_i a_i\log a_i-\sum_i a_i\operatorname{Tr}P_\mu\log\sigma_i+\operatorname{Tr}P_\mu\log Q_\tau$.
Since $\lambda_{\min}(\sigma)\ge C^{-1}r\tau$, smoothing costs $O(\mu(1+|\log(r\tau)|))$ in loss. Source and return each change by full trace at most $2\mu$, hence by $O(\sqrt\mu)$ in Bures distance, also after recomputation.

Before smoothing, direct logarithm collapse gives the exact formula

$$
\Delta_0=t^2D(a\|b)-(1-t^2)\sum_i a_i\log(1-t^2H_i^2/a_i).
\tag{364.5}
$$

Now $\sum H_i^2=O(r)$, $\max H_i^2/a_i\le C$ and $\sum H_i^4/a_i=O(r)$, so
$\Delta_0=t^2G_r+O(rt^4)$, $\Delta'_0=t^2E_r+O(rt^4)$.
In (363.3) the first-component cross terms cancel by $\sum\sqrt{b_i}H_i=0$; their squared sum is $t^2[D_H^2+(s-1)^2(1-c^2)]$, while the second-component sum is $O(rt^4)$. For the grouped family $A=B$ its first component is $tsW_g/\sqrt{B_g}$. Consequently

$$
d_B(\rho,Y^0)^2=t^2r^2d^2+O(rt^4),\qquad
d_B(\mathcal M\rho,Z^0)^2=t^2E_r+O(rt^4).
\tag{364.6}
$$

On (364.1), the leading loss is order $r^5$, the remainder $rt^4=r^9$, the collapse error is $O(r^{12}|\log r|)$, and the smoothing loss error is $O(r^{60}|\log r|)$. The Bures perturbation $O(r^{12}+r^{30})$ is negligible against the original scale $tr=r^3$. This proves the first two lines of (364.2). Contractivity gives $d_B(\mathcal M\rho,\mathcal M Y)=O(tr)=o(t\sqrt r)$, so the triangle inequality identifies $d_B(\mathcal M Y,Z)\sim t\sqrt{E_r}$. Division by $\Delta$ proves the agreement limit; exact tensorization proves (364.3).

In particular $N d_B(\mathcal M Y,Z)^2\to\alpha\lambda$, rather than zero. Thus the extra benchmark-agreement condition in Corollary 349.1 does not follow merely from exact marginals, fixed dimensions, faithful finite parameters and vanishing genuine loss. Its strict-excess extension is not decided by this example.

**Theorem 364.2 (Exact half-trace and directional deficiency limits).** Define the binary experiments $\mathcal E_m=(\rho^{\otimes N},Y^{\otimes N})$ and $\mathcal E'_m=((\mathcal M\rho)^{\otimes N},Z^{\otimes N})$. For ordered binary experiments define $\delta(\mathcal A\to\mathcal B)=\inf_L\max_{i=1,2}d_{\rm tr}(L A_i,B_i)$ over one common CPTP channel on all registers. Then

$$
\begin{aligned}
d_{\rm tr}(\mathcal E_{m,1},\mathcal E_{m,2})&\to0,\qquad
d_{\rm tr}(\mathcal E'_{m,1},\mathcal E'_{m,2})\to T_\lambda=\sqrt{1-e^{-\alpha\lambda}},\\
\delta(\mathcal E_m\to\mathcal E'_m)&\to T_\lambda/2,\qquad
\delta(\mathcal E'_m\to\mathcal E_m)\to0.
\end{aligned}
\tag{364.7}
$$

The equal-prior optimal testing errors tend respectively to $1/2$ and $(1-T_\lambda)/2$. In particular $T_1/2=0.07369420959066195\ldots$.

Proof. The original trace limit follows from (364.3) and Fuchs–van de Graaf. To prove the compressed trace limit, remove smoothing at full trace cost $O(N\mu)\to0$, and finite $\tau$ at tensor Bures cost $O(\sqrt{N\tau})\to0$ by (364.4). In the resulting pure two-flag model put $b'=(1-r,r)$, $w'=(rd(1-r),-rd(1-r))$, $h_g=w'_g/b'_g$. The source has flag weights $b'$ and conditional vector $p_t$; the benchmark's exact flag weights are $v_g=b'_g+2t^2s w'_g$.

Replacing $v^{\otimes N}$ by $(b')^{\otimes N}$ changes trace distance by $o(1)$, because its one-copy classical chi-square divergence is $4t^4s^2E_r=O(rt^4)$ and the product divergence is $(1+\chi^2)^N-1\to0$; total variation is at most half its square root. Normalize the benchmark vector to $\gamma_g=y_g^0/\sqrt{v_g}$ and put $u_g=|\langle p_t,\gamma_g\rangle|$. Taking its component along $(s,-t)$ gives the exact identity

$$
1-u_g^2=\frac{t^2s^2[1+sh_g-\sqrt{1-t^2h_g^2}]^2}{1+2t^2sh_g}
=t^2h_g^2(1+O(t^2)),
\tag{364.8}
$$

uniformly for these bounded $h_g$, with value zero when $h_g=0$. Under the common product flag law, $t^2\sum_{j=1}^Nh_{g_j}^2$ has mean $Nt^2E_r\to\alpha\lambda$ and variance at most $Nt^4\sum_gb'_gh_g^4=O(Nrt^4)\to0$. Equation (364.8) and the quadratic logarithm remainder therefore imply $\prod_j u_{g_j}^2\to e^{-\alpha\lambda}$ in probability. Conditional states at each flag string are pure, so their exact half trace distance is $\sqrt{1-\prod_j u_{g_j}^2}$. Boundedness gives convergence of its expectation to $T_\lambda$. The physical perturbations remain negligible since $N\mu=O(r^{55})$ and $\sqrt{N\tau}=O(r^{19/2})$.

For any common forward simulator $L$, trace contraction and the triangle inequality give

$$
d_{\rm tr}(\mathcal E'_{m,1},\mathcal E'_{m,2})
\le2\max_i d_{\rm tr}(L\mathcal E_{m,i},\mathcal E'_{m,i})
+d_{\rm tr}(\mathcal E_{m,1},\mathcal E_{m,2}).
$$

This proves the forward lower bound. A constant channel preparing $(\mathcal E'_{m,1}+\mathcal E'_{m,2})/2$ has error exactly half the target half trace distance and attains the matching limit. A reverse constant channel preparing $Y^{\otimes N}$ has benchmark error zero and source error tending to zero. This proves both deficiencies, including their directions and factors of two.

For completeness, the full-trace entropy scores on this path satisfy

$$
\|\rho-Y\|_1^2/\Delta\sim(4d^2/K)r\to0,\qquad
\|\mathcal M\rho-Z\|_1^2/\Delta'\sim16r\to0.
\tag{364.9}
$$

Indeed the ungrouped collapsed residual has off-diagonal $-tD_H\sqrt{a_ib_i}+O(t^3)$ and diagonal $O(t^2)$, hence total norm $2tD_Hc+O(t^2)=2trd+o(tr)$. Grouped residuals have off-diagonal $-tW_g$ and norm $2t\sum_g|W_g|+O(t^2)=4trd(1-r)+o(tr)$. The estimates are uniform after the flag normalization above; finite $\tau$ and smoothing cost $O(\sqrt\tau+\mu)=o(tr)$. Division by (364.2) proves (364.9).

There is no conflict with the established exact ordinary reverse decoder. On grouped block $X_g$ its flag-$i$ output is $\sqrt{\sigma_i}(\sigma'_g)^{-1/2}X_g(\sigma'_g)^{-1/2}\sqrt{\sigma_i}$, where $\sigma'_g=\sum_{i\in g}\sigma_i$. Summing its Kraus squares gives the identity. Substituting the actual recomputed $Z_g=\sqrt{\sigma'_g}Q^{-1/2}P_\mu Q^{-1/2}\sqrt{\sigma'_g}$ gives $R_{\mathcal M}(Z)=Y$ exactly at every finite parameter. This reverse identity does not assert $Z=\mathcal M Y$, nor simultaneous source recovery.

## 365. Attribution, validation evidence and remaining scope

The supplied proof authors retain attribution for the local manuscripts `coherence/proof.txt` (SHA-256 `905bb42e03ff43e6170361796e68b50a4877a3f3de487a0d57e4d8f059f5ea66`) and `experiment/proof.txt` (SHA-256 `1c3f66cd8d047513ab9f4f91bc4caed6d5dec1382e7d08f299e1d65508a72277`). This append is the publication editor's synthesis of those complete ordinary analytic arguments. The independently supplied `boundary-audit/audit.txt` found no substantive proof defect and requested the positive-output-support convention explicitly included in Theorem 363.1. No audit consensus beyond that recorded review is asserted.

The proofs and audit compared [Theory revision d05e1a454a33](https://github.com/the-omega-institute/trureturing-source-theories/tree/d05e1a454a33ca0f4d41737b6309bb2f1910a773), especially IV §§344–352 and [II §167](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_II.md#167-exact-benchmark-and-fidelity-gaps-at-a-fixed-faithful-reference). Theorem 351.1 already treats arbitrary coherent fixed-faithful positive-$g$ boundary jets; the new §360 treats a specified excluded $g=0$ family. Theorem 350.2 already optimizes its iterated collapse, and Proposition 350.3 has a signed $p=e^8$ path. Its $\sqrt p/e$ error is order one on $p=re^2$ and does not imply §362. Section 167 already proves qualitative noncovariance, fidelity/testing increase and directional deficiency in another faithful family; the increment in §§363–364 is the sharp mass law and the faithful sequence with exactly matched forward deficiency. Theorem 352.1 does not identify a generic Helstrom limit: §364 supplies the additional conditional-pure concentration proof for this example.

At [main revision 45fcb9bb987d](https://github.com/the-omega-institute/trureturing/blob/45fcb9bb987d2f56d5c1c149d3a6fb364ae110d4/D5/S3/Quantum/Recovery/LocalCompression/PetzBenchmarkDecoder.lean), `completed_petz_transitivity` and `compression_recovers_benchmark` already establish reverse benchmark transport. Their source was read, not rebuilt here; §364 also verifies its finite flag identity directly. The external problem provenance is Yang, [Quantum data processing equality, arXiv:2609.33815v2](https://arxiv.org/abs/2609.33815v2), Theorem II.1 and (II.4)–(II.6). No ordinary pointwise coefficient six is inferred from that averaged rotated-recovery identity. The additions are repository-derived mathematics, with no historical-priority claim.

The author's `coherence/verify.py` and `verification.txt` provide exact symbolic determinants, marginals, low-eigenvalue and norm-axis expansions, and 180-digit direct physical replays including a complex three-dimensional environment. The author's `experiment/check.py`, `check-output.json` and `evidence.json` provide six 190-digit direct finite-state replays, $m=4,8,16,32,64,128$, with actual matrix logarithms, square roots, losses, recomputed benchmarks, decoder transport and tensor fidelities. At $m=128$ the Bures amplification is $126.9999192665\ldots$ against target $127$; the conditional-pure Chebyshev bracket for compressed half trace distance is $[0.1431408940,0.1504268241]$, consistent with $T_1=0.1473884192\ldots$. These symbolic and high-precision records corroborate the analytic proofs; their decimal evaluations are not outward-rounded interval certificates.

All singular formulas in this batch are controlled limits along positive-$\tau$ paths. They are not evaluations of an infinite-minus-infinite entropy difference at $\tau=0$, and the triangular limiting return need not be the supported/completed return of the limiting reference. The flat result does not classify all higher jets, moving or singular $A$, arbitrary degeneration rates or vanishing environmental spectra. The flag law is not a universal quantum-channel amplification bound. The statistical path has scores tending to zero, so it supplies neither a strict-excess seed nor a counterexample under the strict-excess hypotheses of Corollary 349.1. Unrestricted $C(2)=6$ remains unsettled. This batch claims ordinary analytic proofs only: no new Lean/kernel verification, frozen coverage or official formal acceptance.

## 追加锚（本行以下为增补区）

## 366. Fixed modular information and environmental localization

This batch addresses the ordinary-Petz localization question of [Open Problem 8.1](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING.md#8-outstanding-global-problem-and-sources) and the sufficient decoder mechanism of [Theorem 10.1](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING.md#10-protected-compression-exact-reverse-transport-and-binary-decision-comparison). It gives an unconditional recovery obstruction at an exact score at most two, then a stronger theorem conditional on one genuine score above six. The conditional construction fixes the seed's original retained matrices and the exact score, and admits a bounded encoder that still has strict score. Thus failure of this sufficient decoder criterion can coexist with score preservation. All decision statements below concern one copy.

Use retained-first order $R\otimes E$, $R=\mathbb C^2$, natural logarithms and unhalved trace norm. For supported densities with faithful retained reference put

$$
P=\operatorname{Tr}_E\rho,\quad Q=\operatorname{Tr}_E\sigma>0,\quad L=Q^{-1/2}PQ^{-1/2},\quad
Y=\sqrt\sigma(L\otimes I_E)\sqrt\sigma,\quad
\Delta=D(\rho\Vert\sigma)-D(P\Vert Q),\quad e=\|\rho-Y\|_1,\quad S=e^2/\Delta
\tag{366.1}
$$

when $\Delta>0$. For an environmental CPTP encoder $T$, write $M=\mathrm{id}_R\otimes T$, $\rho_T=M\rho$, $\sigma_T=M\sigma$, $s=\operatorname{supp}\sigma_T$. The actual completed reference Petz reverse is

$$
\mathcal D_\sigma(Z)=\sqrt\sigma M^*(\sigma_T^{-1/2}Z\sigma_T^{-1/2})\sqrt\sigma+
\operatorname{Tr}((I-s)Z)\sigma.
\tag{366.2}
$$

All inverse roots are supported. Its first term has trace $\operatorname{Tr}(sZ)$, so it is CPTP. If $K_a$ are Kraus operators of $M$, positivity of $\sigma_T=\sum_aK_a\sigma K_a^*$ gives $sK_a\sqrt\sigma=K_a\sqrt\sigma$. Cancelling supported roots, and using $M^*(L\otimes I)=L\otimes I$, proves

$$
\mathcal D_\sigma(\sigma_T)=\sigma,\qquad \mathcal D_\sigma(Y_T)=Y,\qquad
0\le\Delta_T\le\Delta.
\tag{366.3}
$$

Here $Y_T$ and $\Delta_T$ are recomputed from the actual compressed pair and the same retained $P,Q$. The loss inequalities use data processing first through $M$, then through the retained partial trace. For every CPTP reverse $\mathcal D$ exact on the reference, the triangle inequality and contraction give

$$
\|\rho-\mathcal DM\rho\|_1\ge
\|\rho-\sigma\|_1-\|M(\rho-\sigma)\|_1.
\tag{366.4}
$$

For an arbitrary reverse, the sum of its source and reference errors is at least the same right side. These inherited identities need no forward identity $M(Y)=Y_T$ and no bound on source rank.

The source-weighted relative modular law of a faithful finite pair is

$$
\nu_{A,B}=\sum_{i,j}a_i|\langle u_i,v_j\rangle|^2\delta_{a_i/b_j},\qquad
Au_i=a_i u_i,\quad Bv_j=b_j v_j.
\tag{366.5}
$$

This is the probability spectral law of $\mathsf L_A\mathsf R_{B^{-1}}$ at the unit Hilbert--Schmidt vector $\sqrt A$, and $\int\log x\,d\nu=D(A\Vert B)$. Joint conjugation and tensoring both states with $\omega_d=I_d/d$ preserve it exactly: spectator overlaps force equal indices, ratios cancel $1/d$, and the $d$ weights $a_i/d$ sum to $a_i$. If $A,B$ have dimension $N$, its support has at most $N^2$ points in $[a_{\min}/b_{\max},a_{\max}/b_{\min}]$. This bounds spectral values and the weighted law, not eigenspace multiplicity. The full modular operator multiplicities grow by $d^2$; the eigenvalues of $d\rho,d\sigma$ are the core eigenvalues repeated $d$ times. Twins at the same $d$ have identical multisets, including multiplicities.

## 367. The inherited hard block and an unconditional exact-score separation

Here is the precise inherited expander input, with its authorship retained in [the original fixed-law proof][fixed-law] and [the earlier expander proof audit][expander-audit]. Set

$$
\begin{gathered}
D_4=\operatorname{diag}(-3/4,-1/4,1/4,3/4),\quad R_4=\sqrt{I-D_4^2},\quad J_4=\operatorname{diag}(1,1,-1,-1),\\
C=\frac1{\sqrt3}\begin{pmatrix}0&1&1&1\\-1&0&1&-1\\-1&-1&0&1\\-1&1&-1&0\end{pmatrix},\quad
U_d=(C\otimes I_d)\operatorname{diag}(I_d,V_1,V_2,I_d),\\
n=4d,\quad D_n=D_4\otimes I_d,\quad R_n=R_4\otimes I_d,\quad
S_n=\begin{pmatrix}D_n&R_nU_d\\U_d^*R_n&-U_d^*D_nU_d\end{pmatrix}.
\end{gathered}
\tag{367.1}
$$

For an unbounded set of available $d$, the inherited choices $V_1,V_2$ give $S_n=S_n^*$, $S_n^2=I$, $\operatorname{Tr}_E S_n=0$ and the complex-matrix block gap

$$
\sum_{i,j}\|[X,(S_n)_{ij}]\|_2^2\ge\gamma(\|X\|_2^2-|\operatorname{Tr}X|^2/n),\qquad
\gamma=1/80000.
\tag{367.2}
$$

Consequently, for every environmental CPTP $T$ to dimension at most $k$, including pair-dependent encoders and singular output references,

$$
n\ge2k\quad\Longrightarrow\quad
\|(\mathrm{id}_2\otimes T)(S_n/(2n))\|_1\le1-g,\qquad g=\gamma/16=1/1280000.
\tag{367.3}
$$

For completeness, compose $T$ with $T^*(G^{-1/2}(\cdot)G^{-1/2})$, $G=T(I_n)$, on its support. The composite Kraus matrices $K_\ell$ have rank at most $k$ and $\sum\|K_\ell\|_2^2=n$. Put $F=(\mathrm{id}_2\otimes T)S_n$ and $E=\operatorname{Tr}(S_n(\mathrm{id}_2\otimes\operatorname{reverse}(T)T)S_n)$. Supported Hölder gives $\|F\|_1^2\le2nE$. The commutator identity, (367.2), and $|\operatorname{Tr}K_\ell|^2\le k\|K_\ell\|_2^2$ give $4n-2E\ge\gamma(n-k)$. Thus $\|F\|_1^2\le4n^2-\gamma n(n-k)$. Division by $4n^2$, $n\ge2k$ and $\sqrt{1-x}\le1-x/2$ prove (367.3). Existence in (367.2), rather than this channel deduction, uses the inherited Hastings input described in §370.

Fix any $Q_h=\operatorname{diag}(q_0,q_1)>0$ of trace one, $\epsilon=\min(q_0,q_1)$, and define

$$
\begin{gathered}
K_h=Q_h\otimes I_4/4,\qquad
H=K_h+\frac\epsilon8\begin{pmatrix}D_4&R_4J_4\\J_4R_4&-D_4\end{pmatrix},\\
W_d^h=\operatorname{diag}(I_n,U_d^*(J_4\otimes I_d)),\qquad
\sigma_d^h=K_h\otimes\omega_d=Q_h\otimes I_n/n,\\
\rho_d^h=W_d^h(H\otimes\omega_d)(W_d^h)^*
=\sigma_d^h+\epsilon S_n/(2n),\qquad [W_d^h,K_h\otimes\omega_d]=0.
\end{gathered}
\tag{367.4}
$$

The perturbing matrix in $H$ is a traceless Hermitian involution, so $K_h/2\le H\le3K_h/2$. Both actual marginals in (367.4) are $Q_h$. Indeed $\operatorname{Tr}D_n=\operatorname{Tr}(R_nU_d)=0$, the latter because $C$ has zero diagonal; for $H$ use $\operatorname{Tr}(R_4J_4)=0$. The controlled unitary is joint, not environmental; it preserves these selected marginals, not the retained marginal on every input.

**Theorem 367.1 (unconditional recovery separation with exact modular law and score).** The hard pairs $(\rho_d^h,\sigma_d^h)$ and easy pairs $(H\otimes\omega_d,K_h\otimes\omega_d)$ have the same actual $P=Q=Q_h$, positive true loss $h_*=D(H\Vert K_h)$ and exact ordinary score $\epsilon^2/h_*\le2$, independent of available $d$. Their full source-weighted modular laws, scaled spectral values and optimal two-sided relative domination constants are fixed; at each $d$ the two pairs are jointly unitarily equivalent. The easy pair has exact environmental Petz reconstruction at output dimension four. For every cap $k$, every available $d$ with $4d\ge2k$ and every environmental CPTP encoder to dimension at most $k$, every reference-exact CPTP reverse of the hard pair has source error at least $\epsilon g$. An arbitrary reverse has sum of the two reconstruction errors at least $\epsilon g$.

Proof. Here $L=I$, hence the actual return is the reference on both sides and $e=\epsilon$, since the involution has $2n$ singular values one. Unitary invariance and the common spectator give $\Delta=h_*>0$ exactly, and Pinsker gives $h_*\ge\epsilon^2/2$. Equation (366.5) proves invariance of the full weighted law. Optimal domination constants are the extremal eigenvalues of $K_h^{-1/2}HK_h^{-1/2}$ and remain fixed under joint conjugation and the common spectator. Discarding the spectator on the easy side has actual reverse $X\mapsto X\otimes\omega_d$, by cancellation of the $K_h$ roots, and recovers both states. On the hard side (367.3) drops the input contrast $\epsilon$ to at most $\epsilon(1-g)$; (366.4) proves both error assertions. This is a recovery obstruction at bounded environmental cap, with no above-six seed. The four-label untwisting and this unconditional consequence are inherited antecedents, not a new expander construction. $\square$

## 368. Compensated seed twins at the exact original retained pair and score

A supported finite strict seed also supplies a faithful seed: mix both states with a common full-rank density. Joint convexity and lower semicontinuity give convergence of both relative entropies, while roots and the retained inverse root are continuous on the fixed retained reference support. Strictness persists for small smoothing. The exact original $P,Q$ below are those of the resulting faithful seed; this preliminary reduction is not asserted to preserve the marginals of a singular seed.

**Theorem 368.1 (conditional exact-score localization obstruction).** Assume one faithful finite seed $(\rho_0,\sigma_0)$ on $R\otimes E_0$, $r=\dim E_0$, with original marginals $P,Q$, actual return $Y_0$, $\Delta_0>0$ and $S_0=\|\rho_0-Y_0\|_1^2/\Delta_0>6$. There exist fixed faithful densities $A,B$ on $R\otimes K$, $K=E_0\oplus\mathbb C^4$, and fixed $\theta,\eta,\Delta>0$, with hard/easy twins on $R\otimes K\otimes\mathbb C^d$ for all available $d$, such that:

1. Both actual retained matrices are exactly the seed's original $P,Q$. Both true losses are the same fixed $\Delta$, both exact ordinary scores are the same fixed $S>6+\eta$, and both global triples $(\rho,\sigma,Y)$ are exactly statistically equivalent to $(A,B,Y_B)$, $Y_B=\sqrt B(L\otimes I_K)\sqrt B$.
2. Their complete source-weighted modular law is exactly $\nu_{A,B}$, and the spectral and optimal domination invariants of §366 are fixed. The easy pair has exact environmental Petz reconstruction of all three labels at the single cap $r+4$.
3. Every cap $k$, every available $d$ with $4d\ge2k$ and every environmental CPTP encoder to dimension at most $k$ obey the hard trace-contrast drop at least $b=\theta g/2$. Every reference-exact reverse, in particular (366.2), has source residual $q_d\ge b>a_\eta\sqrt\Delta$, where $a_\eta=\sqrt{6+\eta}-\sqrt{6+\eta/2}$. An arbitrary reverse has sum of source/reference errors at least $b$.
4. A specified environmental encoder to the fixed cap $r+1$ has actual compressed loss $\Delta_T>0$ and score $S_T>6+\eta$, while its actual completed reference Petz residual equals $\theta/2>a_\eta\sqrt\Delta$.

Proof. Put $\xi=I_R/2\otimes I_{E_0}/r$. For sufficiently small $\theta>0$ the two matrices $\rho_s=\rho_0-\theta\xi$, $\sigma_s=\sigma_0-\theta\xi$ are positive definite, each of trace $1-\theta$; for example $\theta<2r\min(\lambda_{\min}\rho_0,\lambda_{\min}\sigma_0)$ suffices. Diagonalize the actual $L=Q^{-1/2}PQ^{-1/2}$, and use (367.4) in this retained basis with $Q_h=I_R/2$, $\epsilon=1/2$. Thus $K_h=I_8/8$, $H$ has marginal $I_R/2$, and

$$
A=\rho_s\oplus\theta H,\qquad B=\sigma_s\oplus\theta K_h,\qquad
\operatorname{Tr}_K A=P,\quad \operatorname{Tr}_K B=Q.
\tag{368.1}
$$

Direct sums here are environmental. The cancellation of $\theta I_R/2$ fixes both original marginals, not a convexly shifted retained source. The eight eigenvalues of $H$ are $3/16$ and $1/16$, each four times, so

$$
h_*=D(H\Vert K_h)=\tfrac34\log(3/2)+\tfrac14\log(1/2)>0.
\tag{368.2}
$$

Let $W_d$ be identity on $E_0\otimes\mathbb C^d$ and $W_d^h$ on the hard block. In the $L$ eigenbasis it is controlled on $R$; since $B$ is tracial on that block,

$$
[W_d,B\otimes\omega_d]=[W_d,L\otimes I]=0.
\tag{368.3}
$$

Set the easy pair to $(A\otimes\omega_d,B\otimes\omega_d)$, and the hard pair to $(W_d(A\otimes\omega_d)W_d^*,B\otimes\omega_d)$. The seed block is unchanged; (367.4) shows both hard-block marginals are $I_R/2$. Thus the hard actual marginals are also exactly $P,Q$. Equation (368.3) implies that $W_d$ commutes with $Y_B\otimes\omega_d$, so the actual return is that same matrix on both sides. Consequently the entire triples are related by joint unitary conjugation. Trace out the spectator after untwisting and append $\omega_d$ before twisting to obtain common forward/inverse CPTP maps for all three labels. These joint maps need not be environmental. Their exact common quantities are

$$
\begin{aligned}
\Delta&=D(A\Vert B)-D(P\Vert Q)\\
&=(1-\theta)D\left(\rho_s/(1-\theta)\Vert\sigma_s/(1-\theta)\right)+\theta h_*-D(P\Vert Q),\\
e&=\|A-Y_B\|_1,\qquad S=e^2/\Delta.
\end{aligned}
\tag{368.4}
$$

For the tracial hard core itself, $\nu_{H,K_h}=(3/4)\delta_{3/2}+(1/4)\delta_{1/2}$. The law and domination assertions follow from §366. Every filtered tail $\int_{|\log x|>t}(1+|\log x|+(\log x)^2)\,d\nu$ is exactly zero beyond one fixed $t$, also after division by $\Delta$. This does not bound modular eigenspace dimensions or specify their orientation relative to the environmental factor.

Discarding only $\mathbb C^d$ on the easy side gives $(A,B,Y_B)$, and its actual reference Petz reverse is $X\mapsto X\otimes\omega_d$, so all labels and the loss are recovered exactly. For the hard side, let $c=\|\rho_0-\sigma_0\|_1=\|\rho_s-\sigma_s\|_1$. Environmental restrictions of any $T$ to either input summand remain CPTP, even if $T$ mixes summands. Contraction on the seed and (367.3) give

$$
\|\rho_d-\sigma_d\|_1=c+\theta/2,\qquad
\|M(\rho_d-\sigma_d)\|_1\le c+(\theta/2)(1-g)
\quad(4d\ge2k).
\tag{368.5}
$$

Equation (366.4) proves $q_d\ge b=\theta g/2$, and its arbitrary-reverse version proves the summed-error bound.

The explicit bounded encoder first measures the two environmental summands. On $E_0\otimes\mathbb C^d$ it retains $E_0$ and traces out $\mathbb C^d$; on $\mathbb C^4\otimes\mathbb C^d$ it traces everything and prepares one orthogonal environmental flag. Its cap is $r+1$, and its actual pair and return are

$$
\rho_T=\rho_s\oplus\theta I_R/2,\quad \sigma_T=\sigma_s\oplus\theta I_R/2,\quad
Y_T=\sqrt{\sigma_s}(L\otimes I_{E_0})\sqrt{\sigma_s}\oplus\theta L/2.
\tag{368.6}
$$

In particular $Y_T$ is recomputed using the original $L$, not replaced by $\sigma_T$. The exact quantities are

$$
\begin{aligned}
e_T&=\|\rho_s-\sqrt{\sigma_s}(L\otimes I_{E_0})\sqrt{\sigma_s}\|_1+(\theta/2)\|I_R-L\|_1,\\
\Delta_T&=\Delta-\theta h_*,\qquad S_T=e_T^2/\Delta_T.
\end{aligned}
\tag{368.7}
$$

This is the true Umegaki denominator. The reference reverse appends $\omega_d$ on the seed block and $I_n/n$ on the hard flag block. Thus it reconstructs the seed exactly and replaces the hard source by its reference, with exact source error $q_T=\theta/2$.

It remains to choose fixed parameters in the correct order. As $\theta\downarrow0$, positivity floors keep the seed roots and logarithms continuous. The seed contribution in (368.4) tends to $D(\rho_0\Vert\sigma_0)$, the hard block contributes $O(\theta)$, and $Y_B$ tends blockwise to $Y_0$. Thus $\Delta,\Delta_T\to\Delta_0>0$, $e,e_T\to\|\rho_0-Y_0\|_1$, and $S,S_T\to S_0>6$. Fix one small positive $\theta$ with $\Delta_T>0$ and $S,S_T>6$. Then choose

$$
0<\eta<\min\{S-6,S_T-6,2\sqrt6\,\theta g/\sqrt\Delta\}.
\tag{368.8}
$$

Rationalization gives

$$
a_\eta=\frac{\eta/2}{\sqrt{6+\eta}+\sqrt{6+\eta/2}}<\frac\eta{4\sqrt6},\qquad
a_\eta\sqrt\Delta<\theta g/2=b.
\tag{368.9}
$$

All constants are now fixed before choosing $k,d,T$. There is one admissible $\eta$, not a claim for every prescribed margin. The flag residual $q_T=\theta/2$ also exceeds this threshold, even without the large-$d$ condition, while (368.7) keeps strict score. This completes all four conclusions. $\square$

## 369. A one-copy decision consumer and the earlier construction's qualification

**Corollary 369.1 (one-copy binary success loss).** In Theorem 368.1, test the two true hypotheses $(\rho_d,\sigma_d)$ at prior $1/2$. For every environmental encoder of cap $k$ with $4d\ge2k$, the input optimal success exceeds the compressed optimal success by at least $\theta g/8$. The easy twin has exact fixed-core equivalence and loses no optimal success under spectator discard. In Theorem 367.1 the analogous unconditional lower bound is $\epsilon g/4$.

Proof. For any two densities the equal-prior optimum is $1/2+\|\rho-\sigma\|_1/4$, attained by the positive spectral projection of their difference. Equation (368.5) subtracts at least $\theta g/2$ from the unhalved trace contrast, so the success gap is at least $\theta g/8$. The unconditional contrast drop is $\epsilon g$. Exact two-way channels for the easy labels give equality of their optimal successes. The hypotheses here are source and reference; no identification with the source-versus-return experiment is made. No tensor-power or $N\Delta$ conclusion follows from this one-copy calculation. $\square$

The [older general-$Q_h$ fixed-law construction][fixed-law] uses $A_{\rm old}=(1-\theta)\rho_0\oplus\theta H$ and $B_{\rm old}=(1-\theta)\sigma_0\oplus\theta K_h$, with $Q_h=Q$. Its exact retained source is $(1-\theta)P+\theta Q$, not the original $P$. Its positive true loss is exactly $(1-\theta)\Delta_0+\theta h_*+\chi_\theta$, where $\chi_\theta$ is the entropy concavity gap of that retained mixture. Its twist commutes with $B_{\rm old}$, but need not commute with the lifted actual likelihood. The [original twin note][same-data] correctly gives only a common strict lower threshold for that conditional construction: its hard/easy numerical scores need not coincide. These qualifications remain in force. The compensation in (368.1), the tracial hard reference, and the control in the actual $L$ eigenbasis are what additionally fix the original $P,Q$, the exact score, and all three global labels in Theorem 368.1. The old bound-only material is an antecedent, not a separate new theorem here.

## 370. Attribution, review, source overlap and outstanding targets

The authors of the supplied [fixed-law proof][fixed-law], its [checker][fixed-check], the [same-data twin note][same-data] and the [exact-score twin proof][exact-twins] retain attribution for their respective arguments. The editor has assembled the ordinary proofs, completed the threshold calculation, and checked the explicit one-flag reverse and elementary Helstrom consumer. The hard block, complex block-gap/channel estimates and supported Petz calculations are inherited from the cited expander audit; the strict-block mixture and norm contrast also retain the attribution in that audit to `next-petz-uniform-decoder-20261203/proof.txt` (SHA-256 `74c5359e383ebafcaa7769bf121fd769c6901643f470c14b1bc23953cb138bc0`). Their authorship is not reassigned to the assembly or the newer twin construction. The original author bytes and independent review/replay bytes are archived without normalization.

The [first independent audit][modular-audit] approves the fixed-law construction and unconditional exact-score twin, and expressly limits the older conditional pair to common strict lower thresholds. Its original replay and a fresh replay are archived alongside the author output. The separate [exact-score audit][exact-audit] reviews the compensated blocks, both original marginals, the actual likelihood, triple equivalence, strict threshold and actual compressed denominator. Its terminal approval applies to this conditional scope, not to existence of a strict seed. The editor's separate finite-matrix replay checks a noncommuting seed, full weighted laws, exact three-label transport, both flag formulas and the one-copy decision factor. Its fixtures and the inherited toy unitaries are algebra checks, not certified expanders or strict seeds.

The repository antecedents include [Definition 2.1 and Open Problem 8.1](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING.md), the supported reverse of Theorem 10.1, [II §§183–184, 187, 192](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_II.md), [III Lemma 201.1](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_III.md), and this volume's Proposition 294.1. The classical-label localization conditions constrain the source as well as the reference; a product reference alone does not put the coherent hard source in that class. Proposition 294.1 retains its fixed-chart hypotheses. At [main revision 30d9e4886c2b](https://github.com/the-omega-institute/trureturing/blob/30d9e4886c2bcb9aa6cb13570d5cf7d645cf7c54/D5/S3/Quantum/Recovery/LocalCompression/PetzBenchmarkDecoder.lean), `completed_petz_transitivity`, `compression_recovers_benchmark` and `strict_score_of_decoder_residual` already supply the supported decoder mechanism with preservation of the retained trace on every input. These were read, not rebuilt.

No published expander predecessor was identified in the pinned ordinary-Petz Theory volumes. The identifiable antecedents are the archived [3 December expander audit][expander-audit] and [four-label untwisting audit, §7][four-label]. The former independently read Hastings, [*Random Unitaries Give Quantum Expanders*, arXiv:0706.0556v1](https://arxiv.org/abs/0706.0556v1), pp. 1–2 and 10, equations (1)–(3), (43)–(44); its recorded PDF SHA-256 is `695121c5b85c2816f940e02ed47eb0e2ee86b089249722a0bca125a3e10e68f2`. In the even-degree Hermitian random-unitary model, degree four has limiting nontrivial radius $\sqrt3/2<15/16$, supplying arbitrarily large available dimensions. The complex block gap and channel deduction are the inherited audit's work, not a theorem attributed directly to Hastings. This batch reuses that checked existence input; it makes no new literature-verification or priority claim.

The decisive new refinement of the supplied notes is the compensated tracial construction at the original $P,Q$ and exact ordinary score. Its modular law fixes global pair information, not an environmental implementation of joint untwisting. The unconditional result is outside the strict class. The conditional result does not produce a seed or refute all score-preserving compression: (368.6) explicitly preserves strict score. General $C(2)=6$, its unrestricted upper bound, and existence or exclusion of a genuine above-six seed remain outstanding. The three numbered statements are ordinary analytic proof targets; no Lean job, kernel acceptance, frozen coverage or all-copy obstruction is claimed.

[fixed-law]: ../wu-phase-complete-orbit-20261205/petz-exact-score/petz-strict-excess-worker-20261205/proof.txt
[fixed-check]: ../wu-phase-complete-orbit-20261205/petz-exact-score/petz-strict-excess-worker-20261205/check.py
[same-data]: ../wu-phase-complete-orbit-20261205/petz-exact-score/author/petz-same-data-twin.txt
[exact-twins]: ../wu-phase-complete-orbit-20261205/petz-exact-score/author/petz-exact-score-twins.txt
[modular-audit]: ../wu-phase-complete-orbit-20261205/petz-exact-score/petz-modular-compression-audit-20261205/audit.txt
[exact-audit]: ../wu-phase-complete-orbit-20261205/petz-exact-score/exact-score-audit/audit.txt
[expander-audit]: ../wu-phase-complete-orbit-20261205/petz-exact-score/inherited/expander-proof-audit.txt
[four-label]: ../wu-phase-complete-orbit-20261205/petz-exact-score/inherited/four-label-audit.txt

## 追加锚（本行以下为增补区）

## 371. One total collective environmental output for the multiscale physical pair

We use exactly the physical family, both fixed marginals and actual partial-trace Petz return of §§281–286. For $x=(i,e)$, $1\le i\le m$, $e=\pm1$, set $S_m=\sum_{i=1}^m4^i$, $q(x)=4^i/(2S_m)$ and $f(x)=e2^{-i}$. In the actual retained $Z$ basis, $z=\pm1$,

$$
p_{m,u}(x,z)=\frac{q(x)}2(1+uzf(x)),\quad -1\le u\le1,\qquad
\sigma_m=\rho_{m,0},\quad I_m=\mathbb E_q f^2=\frac m{S_m},\quad
\Delta_m=\frac1{S_m}\sum_i4^ih(2^{-i}),\quad h(a)=\frac{(1+a)\log(1+a)+(1-a)\log(1-a)}2.
\tag{371.1}
$$

Here $\rho_{m,u}$ is the diagonal density with law $p_{m,u}$. Summing over $z$ or $e$ gives the same environment law $q$ and retained state $I_R/2$ for every $u$. The reference Petz map for retained partial trace is $Y\mapsto\sigma_{E_m}\otimes Y$, so its genuine return on every member is $\sigma_m$. The loss $\Delta_m$ is the actual entropy loss for $u=1$, and $h(a)=a^2/2+O(a^4)$ gives $\Delta_m=I_m/2+O(S_m^{-1})$. Throughout $d(\alpha,\beta)=\|\alpha-\beta\|_1/2$. The physical SLD at $u=0$ is the diagonal score $zf(x)$, of information $I_m$; §282's $8k/S_m$ bound concerns one environment output of dimension $k$. The following $D$ instead counts one TOTAL environmental output across all copies, including every accessible classical record and auxiliary register.

**Theorem 371.1 (all-copy collective bound and exact binary deficiency).** For every $m,N\ge1$ and every common arbitrary CPTP map $T:E_m^{\otimes N}\to A$ with $\dim A\le D$, put $P_\theta=\rho_{m,\theta}^{\otimes N}$ and $Q_\theta=(T\otimes\operatorname{id}_{R^{\otimes N}})P_\theta$, $\theta=0,1$. The original $R^N$ undergoes the identity channel on all inputs. Define $\delta(T)=\inf_K\max_{\theta=0,1}d(KQ_\theta,P_\theta)$ over one common unrestricted joint CPTP reverse. With $t=d(P_1,P_0)$ and $c=d(Q_1,Q_0)$,

$$
c\le\frac12\sqrt{I_m(D-1)},\qquad \frac{[t-c]_+}{2}\le\delta(T)\le\frac t2.
\tag{371.2}
$$

For every integer sequence $N_m\Delta_m\to\Lambda\in(0,\infty)$, write $q_\Lambda=2\Phi(\sqrt{\Lambda/2})-1$. If $D_m=o(1/I_m)$, then $c_m\to0$ and $\delta(T_m)\to q_\Lambda/2$, uniformly over all allowed encoders, also after optimizing over them. For $0\le\varepsilon<q_\Lambda/2$, $\limsup_m\delta(T_m)\le\varepsilon$ requires $\liminf_mD_mI_m\ge4(q_\Lambda-2\varepsilon)^2$. This is a necessary total dimension, without an assertion of sharp attainability.

Proof. For each environment word $x$ let $\tau(x)=T(|x\rangle\langle x|)$ and $\omega=\mathbb E_{q^N}\tau$. This describes every collective channel on the diagonal inputs, with arbitrary noncommuting density outputs. All $q^N(x)>0$, so positivity puts every $\tau(x)$ on $H=\operatorname{supp}\omega$; use inverse powers only on $H$, of dimension $r\le D$. Conditional on the uniform original retained word $z$, the reference output is $\omega$ and the source output is the density $\omega_z=\mathbb E\tau(x)\prod_j(1+z_jf(x_j))$. Hence $c=\mathbb E_z\|\omega_z-\omega\|_1/2$, including arbitrary joint final tests on $A,R^N$. For $S\subseteq[N]$ put $f_S=\prod_{j\in S}f(x_j)$, $X_S=\mathbb E\tau f_S$. The functions $f_S/I_m^{|S|/2}$, including $f_\varnothing=1$, are orthonormal. Hilbert–Schmidt Bessel for $\tau\omega^{-1/2}$ gives

$$
\sum_{S\subseteq[N]}\frac{\|X_S\omega^{-1/2}\|_2^2}{I_m^{|S|}}
\le\mathbb E\operatorname{Tr}(\omega^{-1}\tau^2)
\le\operatorname{Tr}(\omega^{-1}\omega)=r.
\tag{371.3}
$$

Indeed $\tau^2\le\tau$ and positive trace pairing justifies the second inequality without commutation. The empty coefficient is $\|\omega^{1/2}\|_2^2=1$. Since $I_m\le1/4$, the nonempty unweighted sum is at most $I_m(r-1)$. Expanding $\omega_z-\omega=\sum_{S\ne\varnothing}z_SX_S$ and using orthogonality of uniform signs therefore gives

$$
\mathbb E_z\|(\omega_z-\omega)\omega^{-1/2}\|_2^2\le I_m(r-1),\qquad
\|\omega_z-\omega\|_1\le\|(\omega_z-\omega)\omega^{-1/2}\|_2\|\omega^{1/2}\|_2.
\tag{371.4}
$$

Averaging and Cauchy–Schwarz prove (371.2)'s distance bound. Contraction and the triangle inequality give $t\le c+2\max_\theta d(KQ_\theta,P_\theta)$. The constant reverse preparing $(P_0+P_1)/2$ attains error $t/2$, proving the squeeze. The moment estimates (285.2), including the $O(S_m^{-1})$ centered third moment, apply to any $N_m\Delta_m\to\Lambda$: $N_m/S_m\to0$, the two log-likelihood means tend to $\mp\Lambda$, variances to $2\Lambda$, and the Lyapunov ratios vanish. Thus the same Neyman–Pearson calculation as §285 gives $t_m\to q_\Lambda$. The squeeze proves the uniform exact BINARY limit. Finally $I_m(D_m-1)\ge4[t_m-2\delta(T_m)]_+^2$ proves the dimension consequence. $\square$

The full passed-through output has dimension at most $2^ND$, not $D$. A sequential environment-only memory with one final counted output induces such a $T$; no collective environmental processing escapes this bound. The compressed reference is $\omega\otimes I/2^N$, and its recomputed retained-partial-trace reference return is exactly $Q_0$. The midpoint upper uses an unrestricted JOINT reverse, not an environment-only or reference-exact reverse. Neither a continuum deficiency equality nor replacement of §286's per-copy $\Theta(m)$ order by a total-output order is asserted.

## 372. Retained-controlled streaming memory and a common reverse on the whole interval

**Theorem 372.1 (one fixed memory for the entire physical interval).** For every $\Lambda>0$ and $\varepsilon>0$ there is an integer $D=D(\varepsilon,\Lambda)<\infty$ such that for every integer sequence $N_m\Delta_m\to\Lambda$, for all sufficiently large $m$ there are one common one-pass encoder $F_m$ with a single $D$-dimensional quantum memory $M$ and one common CPTP reverse $K_m:M\to(E_m\otimes R)^{\otimes N_m}$ satisfying

$$
\sup_{u\in[-1,1]}d\bigl(K_mF_m(\rho_{m,u}^{\otimes N_m}),\rho_{m,u}^{\otimes N_m}\bigr)\le\varepsilon.
\tag{372.1}
$$

Each update may use the ACTUAL retained $Z_j$ as nondemolition control together with $E_j$; the current environment is then discarded. During encoding there is no measurement, intermediate transcript, saved environment or input-dependent side register. The encoder may pass the original $R^N$ through unchanged on this diagonal family; $K_m$ needs only $M$ and may discard those qubits. Thus outputting only $M$ gives total dimension $D$, while keeping $R^N,M$ gives dimension $2^{N_m}D$ with additional memory $D$. The channels are independent of $u$; $D$ is not an optimality claim and may depend on the error target.

Proof. Put $N=N_m$ and $P_u=\rho_{m,u}^{\otimes N}$, identifying these diagonal states with their full original word laws, and work under $P_0$. Write $Y_j=z_jf(x_j)$, $A=\sum_jY_j$, $B=\sum_jY_j^2$, $T_3=\sum_j|Y_j|^3$ and $L_u=\prod_j(1+uY_j)$. We have $|Y|\le1/2$, $\mathbb EY=0$, $\mathbb EY^2=I_m$ and

$$
\mathbb E|Y|^3=\frac{1-2^{-m}}{S_m},\quad
\mathbb EY^4=\frac{1-4^{-m}}{3S_m},\quad
\mathbb E|Y|^6=\frac{1-16^{-m}}{15S_m},\quad
NI_m\to2\Lambda,\quad N/S_m\to0.
\tag{372.2}
$$

Taylor's bound $|\log(1+t)-t+t^2/2|\le(2/3)|t|^3$ for $|t|\le1/2$ gives, simultaneously for all $|u|\le1$, $|\log L_u-(uA-\Lambda u^2)|\le r_m:=|B-2\Lambda|/2+(2/3)T_3$. Independence yields $\mathbb E(B-2\Lambda)^2\le N/(3S_m)+(NI_m-2\Lambda)^2$ and $\mathbb ET_3^2\le N/(15S_m)+(N/S_m)^2$, so $\|r_m\|_2\to0$. For any fixed $c>0$, Taylor's theorem and zero mean give $\mathbb Ee^{\pm cY}\le1+K_cI_m$, $K_c=(c^2/2)e^{c/2}$. Eventually

$$
\mathbb E_0e^{c|A|}\le M_c:=2e^{K_c(2\Lambda+1)},\qquad
a_m:=\mathbb E_0\sup_{|u|\le1}|L_u-g_u|\le\sqrt{M_2}\|r_m\|_2\to0,
\quad g_u=e^{uA-\Lambda u^2}.
\tag{372.3}
$$

Both logarithms are at most $|A|$, so the exponential mean-value inequality and Cauchy–Schwarz prove the last bound. Also $N\mathbb E|Y|^3/(NI_m)^{3/2}\to0$; Lyapunov gives $A\Rightarrow\mathcal N(0,2\Lambda)$ under $P_0$.

Fix $P>0$ and partition $[-P/2,P/2]$ into finitely many bins of width at most $h$, with any fixed disjoint endpoint convention, plus one outside bin. Let $C$ be the true score-bin label. From label $b$ the ideal common reverse prepares the ENTIRE original word with law $P_0(\cdot\mid C=b)$; empty reference bins use any density and have zero probability under every $P_u$. The reconstructed density is $\mathbb E_0[L_u\mid C]$. Conditional expectation is an $L^1$ contraction. Inside a central bin the ratio of any two $g_u$ is at most $e^h$; the outside contribution is at most twice $t_m:=\mathbb E_0e^{|A|}\mathbf1_{|A|>P/2}\le M_2e^{-P/2}$. Therefore the ideal reverse error is uniformly at most $a_m+(e^h-1)M_1/2+t_m$.

Implement an approximation of $C$ without storing it. Initialize $M$ in $|+_D\rangle=D^{-1/2}\sum_{k=0}^{D-1}|k\rangle$ and at each step apply

$$
U_m=\sum_{x,z}|x,z\rangle\langle x,z|\otimes V_{zf(x)},\qquad
V_y=\sum_{k=0}^{D-1}e^{2\pi i k y/P}|k\rangle\langle k|.
\tag{372.4}
$$

These actual physical control projections are nondemolished: each diagonal input basis state is unchanged. Conditional on an original word, the final memory is $|\psi_A\rangle=D^{-1/2}\sum_ke^{2\pi ikA/P}|k\rangle$. This conditioning is only a proof device; neither the word nor the running sum is stored. Tracing memory preserves the original retained word law $(I/2)^{\otimes N}$ and each actual retained basis state. This is not the identity channel on arbitrary coherent retained inputs, and $U_m$ is not environment-only.

Inside the reverse use the covariant phase POVM $|v_t\rangle\langle v_t|\,dt/(2\pi)$, $|v_t\rangle=\sum_ke^{ikt}|k\rangle$. Its integral is $I_M$. On $|\psi_A\rangle$ its circular error has Fejér density

$$
K_D(\delta)=\frac1{2\pi D}\left|\sum_{k=0}^{D-1}e^{ik\delta}\right|^2,
\qquad \Pr(|\delta|_{\rm circle}>\alpha)\le\frac\pi{D\alpha}\quad(0<\alpha\le\pi).
\tag{372.5}
$$

Indeed the geometric sum and $\sin(|\delta|/2)\ge|\delta|/\pi$ on $[-\pi,\pi]$ bound the density by $\pi/(2D\delta^2)$, whose two tails give (372.5). Integrate the POVM over the finitely many arcs corresponding to central bins, obtaining effects $F_b\ge0$ summing to $I_M$; assign $F_{\rm outside}=0$. Thus no continuous record or uncounted tail detector is needed. Let $E_\eta$ be the union of the $\eta$-neighborhoods of the finitely many real central edges, including $\pm P/2$, intersected with $[-P/2,P/2]$, with $0<\eta<P/2$. Away from those edges, circular error at most $2\pi\eta/P$ gives the true central bin. Tails, including aliasing, are charged as failures. Coupling word and terminal measurement gives, uniformly over $u$,

$$
\Pr_u(\widehat C\ne C)\le t_m+e^{P/2}P_0(A\in E_\eta)+\frac P{2D\eta}.
\tag{372.6}
$$

The central likelihood is bounded by $e^{P/2}$, so the bound includes finite-$m$ edge atoms. If there are $J$ real edges, the reference normal limit gives $\limsup_mP_0(A\in E_\eta)\le2J\eta/\sqrt{4\pi\Lambda}$. Compose the finite measurement with the conditional-reference preparation $\sigma_{m,b}$ above: $K_m(\tau)=\sum_b\operatorname{Tr}(F_b\tau)\sigma_{m,b}$. This is one common CPTP map. An empty-bin outcome is covered by the mismatch bound. Stochastic contraction and the ideal reverse bound yield

$$
\sup_{|u|\le1}d(K_mF_m(P_u),P_u)\le
a_m+\frac{e^h-1}{2}M_1+2M_2e^{-P/2}
+e^{P/2}P_0(A\in E_\eta)+\frac P{2D\eta}.
\tag{372.7}
$$

Choose $P$ large, then $h$ small, then $\eta$ small for the finite edges, then $D$ large, all with strict slack in the prescribed error budget; these choices depend only on $\varepsilon,\Lambda$. Finally increase $m$ for $a_m$ and the normal-limit edge bound. Total variation is exactly half trace norm for the prepared and original diagonal physical states. This proves (372.1) simultaneously on the closed interval, even for varying $u_m$. The terminal measurement and its consumed label are internal to the reverse; the encoder's only stored data-dependent auxiliary output is the unmeasured memory $M$. $\square$

## 373. Same-family comparison, exact inputs and acceptance boundary

Sections 281–286 supply the physical pair, true loss, SLD budget, product-forward dimension order and binary testing limit, with their original authorship retained. The collective estimate also appears in the earlier [Requests #1363 joint-encoder registration](https://github.com/the-omega-institute/trureturing-requests/issues/1363#issuecomment-7412503981); §371 supplies its complete approved proof and exact resource/deficiency conventions here, not a claim of first discovery. Related collective precedents are VI §534, VII §551, IX §§706,709,725 and XII §§934,937; they treat other families or directions of comparison. The two present statements compare the SAME IV family. Removing productness while retaining environment-only access leaves the total-memory obstruction; actual retained $Z$ access permits the continuum-achieving one-pass construction. The original SLD score summed over copies becomes the uniformly approximately sufficient statistic used in §372, rather than an asserted exact finite-sample statistic.

Under the persistent research root `crossdomain-open-anchor-01a1da1d/dec12-private-heat-and-recovery`, the exact author inputs are `petz/collective-environment-memory.txt`, SHA-256 `d128ddb336459f5434b02670bb86707b3003e32ac631b68613dd5f1697690388`, and `petz/streaming-uniform-family.txt`, SHA-256 `368317867f22e1037ed1d4ed9f34c93b28b1efa1ecc60e63e77e32b25eb09da1`. Their independent APPROVE audits are respectively `petz-collective-audit/audit.txt`, SHA-256 `928c307323fc3e7edf97ec0a3431a85743f9273a0d64d77a15f2f3a362fb134f`, and `petz-uniform-streaming-audit/audit.txt`, SHA-256 `02cd0747aa89165e046c925f4abf15ec3f364b66336ab94916320f2bc6c93942`. Both read Theory pin `3472de2ad6214a9a769b006ce3b4c710349bfa9a`, IV blob `6f10bc3e22f981e3d9092358e7a10148dfd288f7`, manuscript SHA-256 `c1aef273c43136d3e1515c66bd0a7daf571b7e05b7ba8abe5b84c0991305adb1`. Authorship remains with those supplied proofs and audits; this editor compactly assembles them, including the uniform audit's explicit integrability and error budget. Approval applies to those inputs, not an invented independent audit of the edited append. The binary-only `petz-streaming/proof.txt` is not a claimed audited source.

Bessel, Schatten Hölder, Lyapunov, conditional expectation and the Fejér kernel are standard tools. The collective audit's reported 36 finite sanity cases support but do not prove the universal bound; no new replay or external priority claim is made. These are two native ordinary analytic proof targets, additive to [Requests #1751](https://github.com/the-omega-institute/trureturing-requests/issues/1751), with the earlier precise #1363 registration credited above. The streaming reverse is unrestricted fresh full-state preparation, not a Petz formula or a reference-exact claim. Gate complexity, precision/noise bounds, optimal $D$, coherent-family recovery and a strict above-six seed remain outside these statements. The exact deficiency equality is binary only. No Lean/kernel, frozen coverage, native intake or repository acceptance is claimed by this preparation; publication and its checks remain separate.

## 追加锚（本行以下为增补区）
