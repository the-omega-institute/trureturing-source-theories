# Ordinary Petz marginal noise and boundary testing, continuation V: true near-six flat two-flag states

> This linked volume continues [Continuation IV](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_IV.md), §§360–362, without changing its source bytes or existing atom/context versions. It uses `generic-v1` and is append-only after publication. Every later correction or extension belongs after the final append anchor. The arguments below are ordinary finite-dimensional mathematics; formal coverage is determined by the ledger.

## 371. Scope, exact objects and inherited baseline

The initial read-only comparison pins are Theory `79d29999d346bd10620123527cfc1f872f3936d2` and main `9421942dbd5dc6c552c260985ac3447ff267ed5b`. Continuation IV has 4,844 lines, so the complete argument is placed in this linked volume. Section 362 already proves the two-variable collapsed expansions used in §377; its stated finite-reference consequence specializes to $p=re^2$. The new consequences here cover every relative rate of $t,e$, independent lower source/reference chemical directions, and bounded variable complex extra source coherence in the specified sharp commuting branch. The coefficient six remains branch-specific; unrestricted $C(2)$ and the true strict above-six seed remain open.

The source manuscripts are preserved byte for byte in the [author archive](../petz-variable-coherence-20261205/author/strict-physical-proof.txt) and [variable-coherence archive](../petz-variable-coherence-20261205/author/variable-coherence-proof.txt). The publication supplies explicit statement boundaries and a connected proof. Those archived texts keep their original local labels and qualifications; the variable-coherence theorem below resolves one gap explicitly left open in the earlier fixed-direction manuscript.

All logarithms are natural; $\|\cdot\|_1$ is the unhalved trace norm. The channel is the actual environmental partial trace, with retained coordinate first. Only the actual faithful states and their actual marginals enter the score. No Gibbs comparator replaces the source, and no rank-one-reference entropy is evaluated.

## 372. Actual physical states with independent lower chemical directions

**Definition 372.1 (physical family and actual score).** Let $E$ be finite dimensional, $A>0$ a density on $E$, $0<k<1$, $q=1-k^2$, and $s=\sqrt{1-t^2}$. Fix Hermitian traceless $C,D,U,V$, complex traceless $W,Z$, and positive $t,e$. Set

$$
\begin{aligned}
A_t&=A+teV,& C_e&=A+eC,& B_e&=A+eD,\\
P_t&=\begin{pmatrix}t^2&kts\\kts&s^2\end{pmatrix},&
Q_\tau&=\operatorname{diag}(1-\tau,\tau),&\tau&=(te)^{12},\\
\rho&=\begin{pmatrix}t^2(k^2A_t+qC_e)&ktsA_t+teZ\\ktsA_t+teZ^*&s^2A_t\end{pmatrix},\\
M&=\begin{pmatrix}B_e&teW\\teW^*&A+teU\end{pmatrix},&
\sigma&=(\sqrt{Q_\tau}\otimes I)M(\sqrt{Q_\tau}\otimes I),\\
Y&=\sqrt\sigma(Q_\tau^{-1/2}P_tQ_\tau^{-1/2}\otimes I)\sqrt\sigma,\\
\Delta&=\operatorname{Tr}\rho(\log\rho-\log\sigma)
-\operatorname{Tr}P_t(\log P_t-\log Q_\tau),&
N&=\|\rho-Y\|_1.
\end{aligned}
\tag{372.1}
$$

The actual score is $N^2/\Delta$ when $\Delta>0$; $M$ is a positive block matrix, not itself a normalized joint density.

**Lemma 372.2 (normalization, faithfulness and fixed marginal).** For all sufficiently small positive $t,e$, the two joint states and $P_t,Q_\tau$ are faithful densities, with exactly $\operatorname{Tr}_E\rho=P_t$ and $\operatorname{Tr}_E\sigma=Q_\tau$. The assertion is uniform for $\|Z\|_{\rm HS}\le M_0$ for any fixed finite $M_0$, with the other data fixed. The actual $Y$ is independent of $Z$.

Proof. Trace-zero directions give the two marginal identities exactly, hence both normalizations. Also $\det P_t=qt^2s^2>0$. With the bottom pivot $s^2A_t$, the source Schur complement divided by $t^2$ is exactly

$$
qC_e-\frac{ke}{s}(Z+Z^*)-\frac{e^2}{s^2}ZA_t^{-1}Z^*.
\tag{372.2}
$$

The reference Schur complement with top pivot $B_e$ is

$$
F=A+teU-t^2e^2W^*B_e^{-1}W.
\tag{372.3}
$$

These converge uniformly to $qA$ and $A$, respectively; the pivots remain positive. Congruence by the invertible $\sqrt{Q_\tau}\otimes I$ proves reference faithfulness. Finally $P_t$ and $\sigma$ are independent of $Z$, so their actual Petz return is too. This uses trace-zero $Z$, not a marginal relaxation. $\square$

The lower directions are independent normalized chemical tangents: for traceless Hermitian $V$, $H=D\log_A[V]$ has $\operatorname{Tr}AH=0$ and $D\exp_{\log A}[H]=V$. Thus $U,V$ are changes of the actual environmental blocks, including noncommuting changes; chemical fields are not substituted for densities.

## 373. Uniform faithful-reference collapse on every relative rate

**Lemma 373.1 (controlled collapse).** In the fixed faithful neighborhood of §372, put

$$
K_0=\begin{pmatrix}\sqrt{B_e}&B_e^{-1/2}teW\\0&\sqrt F\end{pmatrix},\qquad
N_0=\|\rho-K_0(P_t\otimes I)K_0^*\|_1,
$$

$$
\Delta_0=\operatorname{Tr}\rho\log\rho-\operatorname{Tr}P_t\log P_t
-t^2\operatorname{Tr}(k^2A_t+qC_e)\log B_e-s^2\operatorname{Tr}A_t\log F.
\tag{373.1}
$$

Uniformly for small $t,e$ and bounded $Z$,

$$
\sqrt\sigma(Q_\tau^{-1/2}\otimes I)=K_0+O(\sqrt\tau),\quad
|N-N_0|=O(\sqrt\tau),\quad
|\Delta-\Delta_0|=O(\sqrt\tau(1+|\log\tau|)).
\tag{373.2}
$$

Proof. The graph/root argument in IV §360 applies to $M$ with lower block $A+teU$. Write $a_0=\sqrt{\tau/(1-\tau)}$ and divide $\sigma$ by $1-\tau$. The low invariant graph $[a_0L;I]$ solves

$$
B_eL+teW=a_0^2L(teW^*L+A+teU),\qquad
L=-B_e^{-1}teW+O(a_0^2).
$$

All environmental inverses have fixed spectral floors. Orthogonal graph compression gives high block $B_e+O(a_0^2)$, low block $a_0^2(F+O(a_0^2))$, and projection rotation $O(a_0)$. Logarithm calculus costs $O(a_0(1+|\log a_0|))$ after subtracting the low scalar logarithm. The root block equations give the first estimate. The exact marginal identities cancel the scalar low logarithm against $\log Q_\tau$, giving the last estimate. Multiplication and trace-norm continuity give the middle one. The same constants work on every bounded $Z$ set. $\square$

In particular,

$$
\frac{\sqrt\tau(1+|\log\tau|)}{t^2e^2}
=(te)^4(1+12|\log(te)|)\longrightarrow0
\tag{373.3}
$$

on every joint path $t,e\downarrow0$. The collapsed expressions are controlled limits of positive-reference quantities, not entropy evaluations at $\tau=0$.

## 374. Uniform entropy expansion and the cost of fixed extra coherence

**Lemma 374.1 (relative entropy Taylor control).** Put $\rho_*=P_t\otimes A$ and $\rho=\rho_*+eH_t$. Then

$$
H_t=tP_t\otimes V+qt^2|0\rangle\langle0|\otimes(C-tV)
+t\begin{pmatrix}0&Z\\Z^*&0\end{pmatrix},
$$

and, uniformly in small $t$ and bounded $Z$,

$$
\operatorname{Tr}\rho\log\rho=\operatorname{Tr}\rho_*\log\rho_*
+e\operatorname{Tr}H_t\log\rho_*+\tfrac12e^2\mathcal H_t+O(e^3\mathcal H_t),
\quad \mathcal H_t=\operatorname{Tr}H_tD\log_{\rho_*}[H_t].
\tag{374.1}
$$

Proof. For $L_t=\left(\begin{smallmatrix}t\sqrt q&kt\\0&s\end{smallmatrix}\right)$, $P_t=L_tL_t^*$. Congruence by $L_t^{-1}\otimes I$ sends the first two terms of $H_t$ to $tI\otimes V$ and $|0\rangle\langle0|\otimes(C-tV)$; the third becomes

$$
\begin{pmatrix}-k(Z+Z^*)/(qs)&Z/(s\sqrt q)\\Z^*/(s\sqrt q)&0\end{pmatrix}.
\tag{374.2}
$$

Consequently $-c\rho_*\le H_t\le c\rho_*$ uniformly. The Hessian of $\operatorname{Tr}X\log X$ is

$$
\operatorname{Tr}H D\log_X[H]
=\int_0^\infty\operatorname{Tr}H(X+xI)^{-1}H(X+xI)^{-1}\,dx.
\tag{374.3}
$$

For $X=\rho_*+uH_t$, resolvent comparison bounds this quadratic form by $1+O(|u|)$ times its value at $\rho_*$. This remains valid for indefinite $H_t$: vectorization makes the integrand the positive tensor product of one resolvent transpose and the other resolvent. Integrating twice proves (374.1) without inverse small-eigenvalue losses. $\square$

**Theorem 374.2 (fixed nonzero extra coherence has a true logarithmic cost).** For fixed data of §372 with $Z\ne0$, on every joint path $t,e\downarrow0$,

$$
\frac{\Delta}{t^2e^2\log(t^{-2})}\longrightarrow
h_Z=\operatorname{Tr}ZA^{-1}Z^*>0,\qquad N=O(te),\qquad N^2/\Delta\longrightarrow0.
\tag{374.4}
$$

Proof. Diagonalize $P_t$, whose eigenvalues are $\lambda_-=qt^2+O(t^4)$, $\lambda_+=1+O(t^2)$, with $0$-coordinate weights $1+O(t^2)$ and $O(t^2)$. In an environmental eigenbasis of $A$, use

$$
\ell(x,y)=\frac{\log x-\log y}{x-y},\quad \ell(x,x)=x^{-1}.
$$

The retained low-high block of $H_t$ is $tZ+O(t^3)$ and its divided difference is $\log(t^{-2})/a_j+O(1)$ for high environmental eigenvalue $a_j$. The two adjoint cross blocks contribute $2t^2h_Z\log(t^{-2})+O(t^2)$; the low-low and high-high blocks cost $O(t^2)$. Thus $\mathcal H_t=2t^2h_Z\log(t^{-2})+O(t^2)$.

All first derivatives of $\Delta_0$ cancel exactly: $\log\rho_*=\log P_t\otimes I+I\otimes\log A$, the retained marginal derivative is zero, the remaining source pairing with $\log A$ cancels the reference weights, and $\operatorname{Tr}AD\log_A[D]=\operatorname{Tr}D=0$, likewise for $U$. The reference second coefficient is $O(t^2)$ and its remainder $O(t^2e^3)$, with no $\log t$. Therefore

$$
\frac{\Delta_0}{t^2e^2}=h_Z\log(t^{-2})+O(1)+O(e(1+|\log t|)).
$$

Divide by $\log(t^{-2})$ and use (373.3). Multiplication of $K_0(P_t\otimes I)K_0^*$ gives residual $O(te)$, including the added $teZ$. Equation (373.2) transfers it to $Y$. $\square$

This fixed-direction limit is not asserted uniformly as $Z\to0$; §§378–380 handle variable $Z$ in the sharp branch separately.

## 375. Exact aligned coefficient with independent lower blocks

**Theorem 375.1 (all-relative-rate aligned limit).** In §372 set $Z=0$. Define $S=D\sqrt{\phantom A}_A[D]$, so $\sqrt A S+S\sqrt A=D$, and

$$
\begin{aligned}
b_A(H)&=\operatorname{Tr}H D\log_A[H],&E_W&=\operatorname{Tr}W^*A^{-1}W,\\
G&=\tfrac{k^2}{2}b_A(D)+\tfrac q2b_A(C-D)+E_W+\tfrac12b_A(V-U),\\
T&=kS\sqrt A+A^{-1/2}W\sqrt A,&
R&=\begin{pmatrix}0&-T\\-T^*&V-U\end{pmatrix}.
\end{aligned}
\tag{375.1}
$$

Then $\Delta/(t^2e^2)\to G$ and $(\rho-Y)/(te)\to R$ jointly, without comparability between $t,e$. If $G>0$, the actual loss is positive throughout a sufficiently small positive rectangle and the actual score tends to $\|R\|_1^2/G$.

Proof. In the basis used in §374, the low-low, high-high and off-diagonal retained blocks of $H_t$ are $qt^2C+O(t^4)$, $tV+O(t^3)$ and $O(t^3)$. Their divided differences give

$$
\mathcal H_t/t^2\longrightarrow qb_A(C)+b_A(V),\qquad \mathcal H_t=O(t^2).
\tag{375.2}
$$

The cross contribution is $O(t^6(1+|\log t|))$. The low-low denominator is of order $t^2$, and the high-high denominator has a fixed floor. After division by $t^2$, the upper and lower reference $e^2$ coefficients are respectively

$$
\tfrac12b_A(D)-\operatorname{Tr}(k^2tV+qC)D\log_A[D],\quad
s^2\bigl(E_W+\tfrac12b_A(U)-\operatorname{Tr}V D\log_A[U]\bigr).
$$

Here $\operatorname{Tr}AD^2\log_A[H,H]=-b_A(H)$, obtained by twice differentiating $\operatorname{Tr}(A+xH)\log(A+xH)$. Adding half of (375.2) and completing the BKM squares gives $G$. The source remainder is $O(t^2e^3)$ by (374.1). The upper reference remainder has the same bound. For the lower reference, its perturbation is $teU-t^2e^2W^*B_e^{-1}W$; its third-order terms, including the weight $A_t$, also have this bound. Thus $\Delta_0/(t^2e^2)=G+o_t(1)+O(e)$.

Expand $\sqrt{B_e}=\sqrt A+eS+O(e^2)$ and $\sqrt F=\sqrt A+teD\sqrt{\phantom A}_A[U]+O(t^2e^2)$. The upper-left residual is $O(t^2e)$, the upper-right is $-teT+O(t^2e+te^2)$, and the lower-right is $te(V-U)+O(t^2e^2)$. Division by $te$ and (373.2)–(373.3) prove both limits. $\square$

## 376. Joint contraction bound and a true finite-state noncommuting gap

**Theorem 376.1 (branch coefficient and noncommuting strictness).** If $D\ne0$, set $\beta_A(D)=4\operatorname{Tr}S^2/b_A(D)$. Then $0<\beta_A(D)\le1$, with strict inequality exactly when $[A,D]\ne0$, and

$$
\|R\|_1^2\le(4+2\beta_A(D))G.
\tag{376.1}
$$

If $D=0$, the coefficient is four. In particular, when $G>0$ and $[A,D]\ne0$, there is $r>0$ such that for every $0<t,e<r$ the actual score is at most $5+\beta_A(D)<6$ on the faithful reference schedule of §372. When $D=0,G>0$, it is eventually at most five.

Proof. In an eigenbasis of $A$, the square-root and BKM coefficients satisfy

$$
\frac4{(\sqrt a+\sqrt b)^2}\le\frac{\log a-\log b}{a-b},
\tag{376.2}
$$

strictly for $a\ne b$. For $x=\sqrt{a/b}>1$ this is $\log x\ge2(x-1)/(x+1)$; the difference has derivative $(x-1)^2/[x(x+1)^2]>0$ and is zero at one. Symmetry handles $x<1$. Summing proves the assertion about $\beta$.

Test $R$ against any Hermitian contraction $H=\left(\begin{smallmatrix}H_{00}&B\\B^*&J\end{smallmatrix}\right)$. Its lower-right contraction condition implies

$$
x=\operatorname{Tr}AB^*B\ge0,\quad y=\operatorname{Tr}AJ^2\ge0,\quad x+y\le1.
$$

Hilbert–Schmidt Cauchy–Schwarz bounds the two $T$ terms by $\sqrt{x\operatorname{Tr}S^2}$ and $\sqrt{xE_W}$. For $H_d=V-U$, BKM duality and logarithmic mean at most arithmetic mean give

$$
|\operatorname{Tr}JH_d|\le\sqrt{b_A(H_d)\operatorname{Tr}J\mathcal K_A(J)}
\le\sqrt{b_A(H_d)y},\quad
\mathcal K_A(J)=\int_0^1 A^uJA^{1-u}\,du.
$$

With $d=k^2b_A(D)/2$, $j=b_A(H_d)/2$, one obtains

$$
\begin{aligned}
|\operatorname{Tr}HR|&\le\sqrt{2\beta xd}+\sqrt{4xE_W}+\sqrt{2yj},\\
|\operatorname{Tr}HR|^2&\le[(4+2\beta)x+2y](d+E_W+j)
\le(4+2\beta)G.
\end{aligned}
$$

The unused $qb_A(C-D)/2$ is nonnegative. Supremize over $H$. If $D=0$, omit the first term and use $4x+2y\le4$. The true finite-state consequences follow from the uniform limits of §375, leaving a gap of $1-\beta>0$, or one when $D=0$. No numerical radius is certified. The same joint contraction controls both lower chemical mismatch and off-diagonal return error; separately optimizing them would overcount. $\square$

## 377. The inherited sharp two-flag baseline at all relative rates

**Proposition 377.1 (true strict baseline).** Fix $0<k<1$ and take $E=\mathbb C^2$, $A=I/2$, $C=D=\operatorname{diag}(-1,1)$, $W=kD$, $U=V=Z=0$ in §372. Then, uniformly as $t,e\downarrow0$ independently,

$$
\frac{N^2}{\Delta}=6-6e^2-4qt^2+o(e^2+t^2)<6,\qquad
\Delta/(t^2e^2)\longrightarrow6k^2.
\tag{377.1}
$$

Consequently $F(0)=\Delta/(t^2e^2)-\|R(0)\|_1^2/6\ge c_k(t^2+e^2)$, where $R(0)=(\rho(0)-Y)/(te)$, on a sufficiently small rectangle.

Proof. The bivariate coefficients are inherited from IV (362.3), not new coefficient claims. To retain the complete remainder argument, put $p=t^2$, $a=1/2$, $h=k\sqrt{p(1-p)}$, $b_j=a-je$, $c_j=-jk\sqrt p\,e$ for $j=\pm1$. After permutation the source blocks are $X_j=\left(\begin{smallmatrix}p(a-jqe)&ah\\ah&a(1-p)\end{smallmatrix}\right)$, and the effect blocks are $M_j=\left(\begin{smallmatrix}b_j&c_j\\c_j&a\end{smallmatrix}\right)$. Their traces and determinants are $a-jqpe$, $qp(1-p)ab_j$ and $ab_j-k^2pe^2$.

The small eigenvalue of $P_t$ is $\lambda=qp-qk^2p^2+O(p^3)$. Those of $X_j$ are $b_j\lambda+p^3R_j(p,e)$, with bounded first two $e$ derivatives. This follows by expanding the quadratic root from trace and determinant; the roots divided by $p$ are analytic. At $e=0$ the differences vanish exactly. Flag symmetry makes their sum $O(p^3e^2)$, whereas each is $O(p^3|e|)$. Expanding $x\log x$ about $b_j\lambda$ therefore gives summed low-entropy error $O(p^3e^2(1+|\log p|))$: the common $\log\lambda$ multiplies the summed difference, and $\log b_j-\log a=O(e)$. The quadratic error is $O(p^5e^2)$. Large eigenvalues stay near $a$, so their summed error is $O(p^3e^2)$. Hence the source entropy increment is

$$
\lambda\sum_jb_j\log(b_j/a)+O(p^3e^2(1+|\log p|)),\quad
\sum_jb_j\log(b_j/a)=2e^2+\tfrac43e^4+O(e^6).
$$

The exact remaining terms are $-\sum_jp(a-jqe)\log b_j-a(1-p)\sum_j\log f_j$, where $f_j=a-k^2pe^2/b_j$. Expanding after subtracting their values at $e=0$ gives respectively $p[(2-4q)e^2+(4-16q/3)e^4+O(e^6)]$ and $4k^2pe^2+16k^2pe^4-4k^2p^2e^2+O(pe^6+p^2e^4)$. Thus

$$
\frac{\Delta_0}{k^2pe^2}=6+20e^2-(4+2q)p+O(e^4+pe^2+p^2(1+|\log p|)).
\tag{377.2}
$$

For the norm, set $E_j=X_j-K_jP_tK_j^*$, $K_j=\left(\begin{smallmatrix}\sqrt{b_j}&c_j/\sqrt{b_j}\\0&\sqrt{f_j}\end{smallmatrix}\right)$. Direct multiplication gives

$$
\begin{aligned}
(E_j)_{00}&=p(a-jqe)-pb_j-2hc_j-(1-p)c_j^2/b_j,\\
(E_j)_{11}&=(1-p)(a-f_j),\\
(E_j)_{01}&=ah-\sqrt{f_j}(\sqrt{b_j}h+c_j(1-p)/\sqrt{b_j}).
\end{aligned}
$$

Its determinant is negative for all small positive $p,e$: after division by $k\sqrt p\,e$, the off-diagonal tends to $3j/2$ and the diagonals to zero. Thus $\|E_j\|_1^2=((E_j)_{00}-(E_j)_{11})^2+4(E_j)_{01}^2$. The normalized total squared norm is analytic in $p,e$ and even in $e$. Its $p=0$ axis is $4T(e)^2/e^2=36+84e^2+O(e^4)$, with

$$
T(e)=\sqrt a\left(\frac{a+2e}{\sqrt{a+e}}-\frac{a-2e}{\sqrt{a-e}}\right).
$$

Its $e=0$ axis is $4(1+2\sqrt{1-p})^2(1-qp)=36-(24+36q)p+O(p^2)$, found by differentiating the entries above. Consequently

$$
\frac{N_0^2}{k^2pe^2}=36+84e^2-(24+36q)p+O(e^4+pe^2+p^2).
\tag{377.3}
$$

Division yields $6-6e^2-4qp+O(e^4+pe^2+p^2(1+|\log p|))$. The remainder is $o(e^2+t^2)$ on every relative rate. By §373, replacing collapsed quantities by the actual finite-reference ones changes the score by $O((te)^4(1+|\log(te)|))+O((te)^5)$, also $o(e^2+t^2)$ since $e^2+t^2\ge2te$. This proves (377.1) and the positive margin, with no comparability restriction. $\square$

## 378. Exact cancellation of the linear directions at the sharp face

Retain the sharp data of §377 but allow every complex traceless $Z$ with $\|Z\|_{\rm HS}\le M_0$, varying arbitrarily with $t,e$. By §372 all these states are faithful on a common small rectangle. Define

$$
J_Z=\begin{pmatrix}0&Z\\Z^*&0\end{pmatrix},\quad
R(Z)=\frac{\rho(Z)-Y}{te}=R(0)+J_Z,\quad
F(Z)=\frac{\Delta(Z)}{t^2e^2}-\frac{\|R(Z)\|_1^2}{6}.
\tag{378.1}
$$

**Lemma 378.1 (finite-rate gradient cancellation).** If the real diagonal part of $Z$ is $zD$, then the derivatives at zero of both terms defining $F$ equal $-8kz+O_k((t+e)\|Z\|_{\rm HS})$. In particular

$$
|DF(0)[Z]|\le C_k(t+e)\|Z\|_{\rm HS}.
\tag{378.2}
$$

Proof. The actual zero-coherence states are diagonal by environmental label, with real symmetric retained blocks. Thus the loss derivative sees only the real diagonal part $zD$. With label $d=\pm1$, the source block has diagonal $t^2(a+qed),as^2$, off-diagonal $akts$, trace $a+qt^2ed$ and determinant $qt^2s^2a(a+ed)$. Therefore

$$
D[\Delta/(t^2e^2)](0)[Z]=\frac{2z}{te}\sum_{d=\pm1}d(\log\rho_d-\log\sigma_d)_{01}.
\tag{378.3}
$$

Write its eigenvalues as $\lambda_+=a+O_k(t^2)$, $\lambda_-=t^2L_-(t^2,h)$ with $h=ed$, $L_-(0,h)=q(a+h)$. The quadratic formula has discriminant $a^2>0$ at $t=0$, so $\lambda_+$ and $L_-$ are analytic near $(t^2,h)=(0,0)$ and $L_-$ has a positive floor. The logarithmic divided difference is

$$
\frac{\log\lambda_+-\log\lambda_-}{\lambda_+-\lambda_-}
=\frac{\log a-\log(q(a+h))+\log(t^{-2})}{a}
+O_k(t^2(1+\log(t^{-2}))),
$$

with the same bound after an $h$ derivative. Multiplying by $akts$ and taking the label-weighted difference gives

$$
\sum_d d(\log\rho_d)_{01}
=-kts\log\frac{a+e}{a-e}+O_k(te\,t^2(1+\log(t^{-2}))).
$$

For the actual reference blocks, the off-diagonal is $O_k(\sqrt\tau\,te)$ and the log divided difference is $O_k(1+|\log\tau|)$, since the low eigenvalue is comparable to $\tau$ and the high one has a fixed positive floor. Its contribution to (378.3) is $O_k(|z|\sqrt\tau(1+|\log\tau|))$. With $\log((a+e)/(a-e))=4e+O(e^3)$, $t^2(1+\log(t^{-2}))=O(t)$ and $\tau=(te)^{12}$, (378.3) is $-8kz+O_k((t+e)\|Z\|_{\rm HS})$.

Expansion of the exact return gives

$$
R(0)=R_*+O_k(t+e),\quad
R_*=\begin{pmatrix}0&-3kD/2\\-3kD/2&0\end{pmatrix}.
$$

The finite-reference error divided by $te$ is $O((te)^5)$. The matrix $R_*$ is invertible, $\|R_*\|_1=6k$, and its sign is $\left(\begin{smallmatrix}0&-D\\-D&0\end{smallmatrix}\right)$. Since $D\|R\|_1[J_Z]=\operatorname{Tr}(\operatorname{sign}R)J_Z$, differentiating $\|R\|_1^2/6$ at $R_*$ gives exactly $-8kz$. Smoothness with bounded derivatives in an invertible neighborhood transfers this with error $O_k((t+e)\|Z\|_{\rm HS})$. Subtracting proves the lemma. $\square$

## 379. Uniform logarithmic curvature for every complex coherence direction

**Lemma 379.1 (exact true-loss Hessian).** For fixed $k,M_0$, all sufficiently small positive $t,e$, every $\|Z\|_{\rm HS}\le M_0$ and every complex traceless $H$,

$$
D^2[\Delta/(t^2e^2)](Z)[H,H]
\ge c_k\log(t^{-2})\|H\|_{\rm HS}^2.
\tag{379.1}
$$

Proof. By the uniform congruence (374.2), with $\rho_*=P_t\otimes I/2$,

$$
(1-C_{k,M_0}e)\rho_*\le\rho(Z)\le(1+C_{k,M_0}e)\rho_*.
$$

Both actual marginals remain fixed; the reference contribution is affine in $\rho$. Since $D\rho[H]=teJ_H$, the normalized Hessian is exactly $\operatorname{Tr}J_HD\log_{\rho(Z)}[J_H]$. In (374.3), the resolvent of $\rho(Z)$ dominates $(1+C_{k,M_0}e)^{-1}$ times that of $\rho_*$ at each positive shift. Tensor-product comparison after vectorization gives a factor $(1+C_{k,M_0}e)^{-2}$ in the quadratic form, valid for every Hermitian $J_H$.

The eigenvalues of $P_t$ are comparable to $t^2$ and one. A real rotation of angle $O_k(t)$ diagonalizes it. The low-high block of $J_H$ in that frame is $\cos^2\theta H-\sin^2\theta H^*$, which differs from $H$ by $O_k(t^2)\|H\|_{\rm HS}$. Since both environmental eigenvalues are $a=1/2$, the low-high log divided difference is at least $c_k\log(t^{-2})$. The two adjoint cross blocks alone prove (379.1); all other terms in the spectral Hessian sum are nonnegative. $\square$

## 380. Uniform strict finite-state result for bounded variable coherence

**Theorem 380.1 (all bounded variable complex extra coherences stay below six).** For each fixed $0<k<1$ and finite $M_0$, there exists $r=r(k,M_0)>0$ such that for every $0<t,e<r$ and every complex traceless $Z\in M_2(\mathbb C)$ with $\|Z\|_{\rm HS}\le M_0$, the actual states of §372 with the sharp data of §377 are faithful, their actual loss is positive, and

$$
\Delta(Z)>\frac{\|\rho(Z)-Y\|_1^2}{6},\qquad
\frac{\|\rho(Z)-Y\|_1^2}{\Delta(Z)}<6.
\tag{380.1}
$$

No condition on $t/e$ or $e/t$, or on how $Z$ varies within the bounded ball, is imposed. In particular this includes inverse-logarithmic tuning toward zero.

Proof. Lemma 372.2 gives a common faithful rectangle and fixes the actual $Y$ for all $Z$. Choose a fixed small $\delta_k>0$ such that $R(Z)$ is uniformly invertible whenever $\|Z\|_{\rm HS}\le\delta_k$, using $R(0)=R_*+O_k(t+e)$. The Hessian of $\|R(Z)\|_1^2/6$ is bounded there. Subtracting it from (379.1), integrating on the real segment from zero to $Z$, and using §§377–378 gives constants $a,b,c>0$ with

$$
F(Z)\ge a(t^2+e^2)-b(t+e)\|Z\|_{\rm HS}
+c\log(t^{-2})\|Z\|_{\rm HS}^2.
\tag{380.2}
$$

Completing the square loses at most $b^2(t+e)^2/[4c\log(t^{-2})]$, which is $o(t^2+e^2)$ uniformly in $e$, since $(t+e)^2\le2(t^2+e^2)$. Hence $F(Z)>0$ throughout this ball.

For $\delta_k\le\|Z\|_{\rm HS}\le M_0$, integrate the loss Hessian alone along the same segment. Its gradient at zero is uniformly bounded by §378, and its value at zero tends to $6k^2$. Thus its normalized value grows at least as $c\delta_k^2\log(t^{-2})-C_{k,M_0}$, uniformly on this annulus. Meanwhile $R(Z)=R(0)+J_Z$ has uniformly bounded trace norm. It follows that $F(Z)>0$ there too. If $M_0<\delta_k$ this second step is unnecessary. Since $\Delta/(t^2e^2)=F(Z)+\|R(Z)\|_1^2/6$, strict positivity also follows even if the residual vanishes. $\square$

## 381. Attribution, verification and outstanding scope

Literature status is `repo-derived`: the graph/root collapse, resolvent entropy method, BKM coefficient comparison and scalar bivariate coefficients are inherited from IV §§360–362 and the source companions cited in the archived proof. The new physical extensions and all-relative-rate consequences are §§372–376 and §377's finite-reference conclusion; the bounded variable-coherence extension is §§378–380. No literature-priority claim is made. The existing main declaration `completed_reference_petz_channel` in `D5/S3/Quantum/Recovery/ReferencePetzChannel.lean` fixes the supported/completed convention; finite $Q_\tau$ is faithful here, so its completion term vanishes.

Production and review: the source-author texts are the two archived manuscripts. The existing independent Codex CLI inquiry ran through `consensus-rnd:sshx` as flight `petz-variable-coherence-audit-01a1da1d-20261205`; its [substantive audit](../petz-variable-coherence-20261205/audit/audit.txt) approves the uniform bounded-variable-$Z$ theorem and checks the original fixed-direction claims in its §8, with no essential repair. The editor then independently verified the stated normalization, actual marginals and return, derivative cancellation, resolvent comparison and completing-square argument. This is sequential integration of one independent source review and direct editorial verification; the review concerns the source manuscripts, not a separate blind review of this editorial volume. No new review seats were dispatched. Native terminal evidence is retained separately; neither model diversity nor a wider consensus is inferred.

The [evidence archive](../petz-variable-coherence-20261205/evidence.json) distinguishes analytic proofs, exact symbolic finite identities and decimal diagnostics. The author's unchanged checker verifies physical Schur complements, marginal identities, scalar determinants, source congruence and norm axes exactly with SymPy. Its 200-digit physical replays are illustrations, with no interval claim. The editor separately checks small-root coefficients, the strict beta derivative, the exact $-8kz$ trace pairing, and 240-digit actual-state loss, gradient and Hessian diagnostics for asymmetric rates and variable complex $Z$. Finite arithmetic does not establish the universal quantifiers; the proofs above do.

The first unsettled quantifiers remain explicit: the upper coefficient is for the fixed faithful environmental data in §372, and the variable-$Z$ strict result is for the sharp commuting two-flag data of §377. General varying reference/chemical directions, degenerating $A$, arbitrary higher jets and unbounded extra coherences are outside Theorem 380.1. Even fixed commuting $D$ with general $C,U,V,W$ has only the aligned leading bound from §376, without a signed nonlinear conclusion. Unrestricted $C(2)=6$ and a true finite-state strict-excess seed remain open. No Lean/kernel verification, frozen coverage or official formal acceptance is claimed.

Original source files retain their bytes, source attribution and provenance in the archive. Repository-derived editorial contributions follow the repository Apache-2.0 license. No external primary-source text is reprinted.

## 追加锚（本行以下为增补区）

## 382. Appendix · Noncommuting rare blocks on the same encoded source

This appendix is based on Theory read pin `c4f6c2355ebb5f66f9ed151aed021166590292af` and main read pin `353f0b8810cd409e0ae9adc1f842428989f5095b`. It appends §§382–390 without changing §§371–381. The first volume already proves the sharp generic power $d_{\rm B}^2\le\sqrt\Gamma$ and an order-attaining coherent family in Proposition 11.6. Its Theorem 12.1 already proves an entropy-exact, classical Poisson separation for testing the same encoded source. Those conclusions are antecedents, not new claims here. [First-volume §§11–12 at the Theory pin](https://github.com/the-omega-institute/trureturing-source-theories/blob/c4f6c2355ebb5f66f9ed151aed021166590292af/docs/develop/theory/ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING.md#11-ordinary-petz-benchmark-drift-under-environment-erasure)

The focus here is a different, fixed environment compression from dimension four to two. Its actual entropy loss strictly decreases, its rare conditional benchmark states do not commute, and its two binary experiments have a strict collective risk comparison at every positive finite loss scale and every interior prior. A common physical channel simulates the transported experiment from the recomputed experiment with vanishing error; the reverse state-simulation error stays positive. Both experiments use precisely the same encoded source.

Use environment-first tensor order $K\otimes F\otimes R$, with each factor a qubit. The retained system is $R$, the environment is $K\otimes F$, and the encoder is

$$
\Phi=\operatorname{Tr}_K\otimes\mathrm{id}_{F\otimes R}.
$$

The retained readout is the CPTP partial trace: $\mathcal N=\operatorname{Tr}_{K\otimes F}$ before encoding and $\mathcal N'=\operatorname{Tr}_F$ after it, with $\mathcal N'\Phi=\mathcal N$. Thus the actual source and reference marginals $P,Q$ are identical before and after encoding. Both encoded benchmark comparisons use the identical readout $\mathcal N'$ on $F\otimes R$ and the identical source $\rho'=\Phi\rho$. No alternative marginal, source or readout is substituted.

All logarithms are natural, $D(A\Vert B)=\operatorname{Tr}A(\log A-\log B)$ on compatible supports, and $\|\cdot\|_1$ is unhalved. In this appendix state-simulation errors use the half trace distance $d_1(A,B)=\|A-B\|_1/2$; this convention is specified independently of the unhalved deficiencies in first-volume §10. Root fidelity is $f(A,B)=\|\sqrt A\sqrt B\|_1$ and $d_{\rm B}^2=2(1-f)$. Write

$$
\begin{aligned}
P&=\mathcal N\rho,&Q&=\mathcal N\sigma,&L&=Q^{-1/2}PQ^{-1/2},\\
Y&=\sqrt\sigma(I_{K\otimes F}\otimes L)\sqrt\sigma,
&Y_0&=\Phi Y,&Y_1&=\sqrt{\sigma'}(I_F\otimes L)\sqrt{\sigma'},\\
\sigma'&=\Phi\sigma,&\rho'&=\Phi\rho,\\
\Delta&=D(\rho\Vert\sigma)-D(P\Vert Q),
&\Delta_T&=D(\rho'\Vert\sigma')-D(P\Vert Q),\\
\Gamma&=\operatorname{Tr}[(I_F\otimes L)(Y_1-Y_0)].
\end{aligned}
\tag{382.1}
$$

The last expression is exactly the Pauli Gram defect in first-volume (11.1), with its ordinary trace normalization. The source below initially has rank one in each $K$ block and pure retained marginal; §389 gives a faithful source version. The joint reference is already faithful.

## 383. Exact physical matrices and both actual benchmarks

Let $0<x<1/2$, let $K$ have orthonormal labels $s=+1,-1$, and let $f_0,f_1$ and $e_0,e_1$ be the bases of $F$ and $R$. Within each $K$ block use the order

$$
h=f_0\otimes e_0,\quad h_1=f_0\otimes e_1,\quad
l=f_1\otimes e_0,\quad l_1=f_1\otimes e_1.
$$

Set $E=e_0e_0^*$, $\Pi=I_F\otimes E$, $Z=hl^*+lh^*$, and define

$$
\begin{aligned}
B&=\begin{pmatrix}x&x\\x&1\end{pmatrix},&
D&=I_2\oplus B,&
A_s&=D+sxZ
=\begin{pmatrix}1&0&sx&0\\0&1&0&0\\sx&0&x&x\\0&0&x&1\end{pmatrix},\\
M&=3+5x^2,&
\sigma&=\frac{A_+^2\oplus A_-^2}{2M}.
\end{aligned}
\tag{383.1}
$$

**Lemma 383.1 (faithful reference and actual source).** The matrices in (383.1) give a faithful normalized reference. Its encoded reference and retained marginal are

$$
\begin{aligned}
\sigma'&=\frac{H\oplus C}{M},&
H&=\begin{pmatrix}1+x^2&0\\0&1\end{pmatrix},&
C&=\begin{pmatrix}3x^2&x+x^2\\x+x^2&1+x^2\end{pmatrix},\\
Q&=\frac{\widetilde Q}{M},&
\widetilde Q&=\begin{pmatrix}1+4x^2&x+x^2\\x+x^2&2+x^2\end{pmatrix},&
q&=\langle e_0,Qe_0\rangle=\frac{1+4x^2}{M}.
\end{aligned}
\tag{383.2}
$$

The vectors and density

$$
p=\frac{Q^{1/2}e_0}{\sqrt q},\qquad P=pp^*,\qquad
w_s=\frac{(f_0+sx f_1)\otimes p}{\sqrt{1+x^2}},\qquad
\rho=\frac{w_+w_+^*\oplus w_-w_-^*}{2}
\tag{383.3}
$$

have actual marginal $\mathcal N\rho=P$, actual likelihood $L=E/q$, and encoded source

$$
\rho'=r_H P\oplus r_C P,\qquad
r_H=\frac1{1+x^2},\quad r_C=\frac{x^2}{1+x^2}.
\tag{383.4}
$$

In particular $Q\to\operatorname{diag}(1/3,2/3)$, so the retained reference has a uniform positive floor for all sufficiently small $x$.

Proof. With the $I_2$ pivot the Schur complement of $A_s$ is $\left(\begin{smallmatrix}x-x^2&x\\x&1\end{smallmatrix}\right)$, whose determinant is $x-2x^2>0$. Thus $A_s>0$, and direct multiplication gives $\operatorname{Tr}A_s^2=3+5x^2=M$. Summing the two signs cancels the off-diagonal $F$ blocks of $A_s^2$ and gives $H,C$ in (383.2). Tracing $F$ gives $Q=(H+C)/M$. The vector $p$ is unit because $\|Q^{1/2}e_0\|^2=q$, and $Q^{-1/2}P Q^{-1/2}=E/q$. Each $w_s$ is unit with retained marginal $P$. The $F$ cross terms cancel in the average over $s$, yielding (383.4). All supports are compatible because $\sigma>0$. $\square$

**Proposition 383.2 (exact transported and recomputed densities).** Put $a=(x,x)^{\mathsf T}$ and

$$
\begin{aligned}
d&=\sqrt{\det C}=x\sqrt{2-2x+2x^2},\\
v&=C^{1/2}e_0
=\frac{(3x^2+d,\ x+x^2)^{\mathsf T}}{\sqrt{1+4x^2+2d}}.
\end{aligned}
\tag{383.5}
$$

The original benchmark has $K$ blocks $A_s\Pi A_s/(2Mq)$, and on the common encoded carrier

$$
Y_0=\frac{(1+x^2)E\ \oplus\ (aa^*+x^2E)}{Mq},\qquad
Y_1=\frac{(1+x^2)E\ \oplus\ vv^*}{Mq}.
\tag{383.6}
$$

Both have trace one. Their common rare-sector probability is $b_x=3x^2/(1+4x^2)$, whereas the source rare-sector probability is $s_x=x^2/(1+x^2)$.

Proof. Positivity of $A_s$ gives $\sqrt\sigma=(A_+\oplus A_-)/\sqrt{2M}$. The two columns selected by $\Pi$ are $A_sh=h+sx l$ and $A_sl=sx h+x l+x l_1$. Their outer products, averaged over $s$, give the first formula of (383.6). For a positive two-by-two matrix, Cayley–Hamilton gives $C^{1/2}=(C+dI)/\sqrt{\operatorname{Tr}C+2d}$. This proves (383.5), and the root of $H$ gives the identical high block in $Y_1$. Also $\|v\|^2=C_{00}=3x^2$, so the two traces are $(1+4x^2)/(Mq)=1$. The probabilities follow by tracing the blocks. $\square$

## 384. True entropy coefficients and a strictly smaller loss

**Theorem 384.1 (actual physical entropy asymptotics).** For the single fixed encoder and actual states of §383, as $x\downarrow0$,

$$
\begin{aligned}
D(P\Vert Q)&=\log M-(3+2\log2)x^2+o(x^2),\\
D(\rho\Vert\sigma)&=\log M-2x^2+o(x^2),\\
D(\rho'\Vert\sigma')&=\log M-(2+\log2)x^2+o(x^2),\\
\Delta&=(1+2\log2)x^2+o(x^2),\\
\Delta_T&=(1+\log2)x^2+o(x^2),\\
\Delta-\Delta_T&=(\log2)x^2+o(x^2).
\end{aligned}
\tag{384.1}
$$

Consequently $0<\Delta_T<\Delta$ for all sufficiently small positive $x$, and the fraction of the original loss removed tends to $\log2/(1+2\log2)>0$.

Proof. Write $\kappa=\sqrt2-1$. The positive-root formula applied to $\widetilde Q$ gives $p_1=\kappa x+O(x^2)$ and $p_0>0$. Its lower eigenvalue is $1+3x^2+O(x^3)$, with unit eigenvector $e_0-xe_1+O(x^2)$; its upper eigenvalue tends to two. The weight of $p$ in the upper eigenspace is $(1+\kappa)^2x^2+O(x^3)=2x^2+O(x^3)$. Spectral calculus therefore gives

$$
\langle p,\log\widetilde Q\,p\rangle
=(3+2\log2)x^2+o(x^2).
$$

Since $P$ is pure and $Q=\widetilde Q/M$, this proves the first line.

To calculate the joint entropy, reorder each $A_s$ as the high span $(h,h_1,l_1)$ followed by $l$. Its matrix is

$$
\begin{pmatrix}I_3&xv_s\\xv_s^*&x\end{pmatrix},\qquad
v_s=(s,0,1)^{\mathsf T}.
$$

The isolated low eigenvalue $\alpha_s$ satisfies $\alpha_s=x-2x^2/(1-\alpha_s)=x-2x^2+O(x^3)$, and its unit eigenvector is $l-x(sh+l_1)+O(x^2)$. Its overlap with $w_s$ is $O(x^2)$: the $sx$ coefficient of $l$ in $w_s$ cancels the $-sx$ high component of this eigenvector. Thus its contribution to $\langle w_s,\log A_s\,w_s\rangle$ is $O(x^4|\log x|)=o(x^2)$. On the two-plane generated by $v_s$ and $l$, the other eigenvalue is $1+2x^2+O(x^3)$; its eigenvector tends to $(sh+l_1)/\sqrt2$ and has source weight tending to $1/2$. On the remaining high directions $A_s$ is the identity. Hence

$$
\langle w_s,\log A_s\,w_s\rangle=x^2+o(x^2),\qquad
D(\rho\Vert\sigma)=\log M-\sum_s\langle w_s,\log A_s\,w_s\rangle.
$$

The factors $1/2$ in the two source and reference blocks cancel in the logarithms, giving the second line of (384.1).

For the encoded entropy use its exact block expression

$$
D(\rho'\Vert\sigma')
=\log M+r_H\log r_H+r_C\log r_C
-r_H\langle p,\log H\,p\rangle-r_C\langle p,\log C\,p\rangle.
\tag{384.2}
$$

Here $r_H\log r_H=-x^2+o(x^2)$ and $r_H\langle p,\log H\,p\rangle=x^2+o(x^2)$. The smaller eigenvalue of $C$ is $2x^2(1+O(x))$, by its determinant and its upper eigenvalue tending to one. Its small eigenvector is $e_0+O(x)$, so $p$ has only $O(x^2)$ weight on the upper eigenspace. It follows that $\langle p,\log C\,p\rangle=\log(2x^2)+o(1)$. Finally $r_C\log r_C=x^2\log(x^2)+o(x^2)$. Substitution into (384.2) cancels $x^2\log(x^2)$ and leaves the coefficient $-(2+\log2)$. Subtracting the same actual marginal entropy proves all remaining lines. This is a calculation of the physical entropies, not an entropy proxy. $\square$

## 385. Gram defect, support leakage and the scope of the power obstruction

**Proposition 385.1 (family-specific scales).** With $v=(v_0,v_1)^{\mathsf T}$ as in (383.5),

$$
\begin{aligned}
\Gamma
&=\frac{v_0^2-2x^2}{Mq^2}
=\frac{x^2[3x^2+2x(\sqrt{2-2x+2x^2}-1)]}
{(1+4x^2+2d)Mq^2}\\
&=6(\sqrt2-1)x^3+O(x^4).
\end{aligned}
\tag{385.1}
$$

Let $u=(-v_1,v_0)^{\mathsf T}/\|v\|$ in the $f_1$ sector and let $U_x$ be its projector extended by zero on $f_0$. Its probabilities are zero under $Y_1$ and

$$
\ell_x=\operatorname{Tr}(Y_0U_x)
=\frac{|\langle u,a\rangle|^2+x^2|\langle u,e_0\rangle|^2}{Mq}
=\frac{4-2\sqrt2}{3}x^2+O(x^3)
\tag{385.2}
$$

under $Y_0$. This is its full leakage outside $\operatorname{supp}Y_1$. In particular $d_{\rm B}^2(Y_0,Y_1)\ge\ell_x$. For every $\alpha>2/3$, no finite constant bounds $d_{\rm B}^2/\Gamma^\alpha$ along this family. This is a family-specific obstruction; the stronger sharp generic exponent $1/2$ is already first-volume Proposition 11.6.

Proof. Only the low block contributes to the trace pairing with $E/q$, giving the first expression in (385.1). Substituting (383.5) and $d^2=2x^2-2x^3+2x^4$ gives the second. Since $Mq^2\to1/3$, its cubic coefficient is $6(\sqrt2-1)$. Also $v/x\to(\sqrt2,1)^{\mathsf T}$ and $Mq\to1$, which gives the coefficient $[(\sqrt2-1)^2+1]/3$ in (385.2). The other missing support vector, $f_0\otimes e_1$, has zero mass under both benchmarks. Measuring the support and its complement bounds quantum root fidelity above by $\sqrt{1-\ell_x}$, by monotonicity under a measurement. Hence $d_{\rm B}^2\ge2(1-\sqrt{1-\ell_x})\ge\ell_x$. The ratio in question diverges like a positive constant times $x^{2-3\alpha}$. $\square$

For any sequence with $N\Delta\to\lambda\in(0,\infty)$, put $c=\lambda/(1+2\log2)$, so $Nx^2\to c$. The product support test is a physical POVM and gives

$$
\begin{aligned}
d_1(Y_0^{\otimes N},Y_1^{\otimes N})
&\ge1-(1-\ell_x)^N
\longrightarrow1-\exp\left[-\frac{4-2\sqrt2}{3}c\right]>0,\\
N\Gamma&\longrightarrow0.
\end{aligned}
\tag{385.3}
$$

The arrow in the first line applies to the displayed lower bound; no equality for the optimal benchmark distance is asserted. The collective tests against the source require the quantum conditional experiment below.

## 386. The noncommuting marked-Poisson experiment and its exact risk limit

The high conditional source is $P$, and the high conditional benchmark is $E$. The rare conditional source is also $P$, whereas the rare conditional benchmarks are

$$
T_0(x)=\frac{aa^*+x^2E}{3x^2}
=T_0=\frac13\begin{pmatrix}2&1\\1&1\end{pmatrix},\qquad
T_1(x)=\frac{vv^*}{3x^2}\longrightarrow T_1=\phi\phi^*,\quad
\phi=\frac{(\sqrt2,1)^{\mathsf T}}{\sqrt3}.
\tag{386.1}
$$

These limiting rare states are genuinely noncommuting:

$$
[T_0,T_1]=\frac{\sqrt2-1}{9}\begin{pmatrix}0&1\\-1&0\end{pmatrix}\ne0.
\tag{386.2}
$$

**Theorem 386.1 (common quantum limit and all-prior Helstrom limit).** Let $x\downarrow0$ and integers $N=N(x)$ satisfy $Nx^2\to c\in(0,\infty)$. Define

$$
\begin{aligned}
g&=e^{-\kappa^2c/2},&a_g&=g e_0+\sqrt{1-g^2}e_1,& A_g&=a_ga_g^*,\\
p_j&=e^{-c}c^j/j!,&q_j&=e^{-3c}(3c)^j/j!,&\kappa&=\sqrt2-1.
\end{aligned}
\tag{386.3}
$$

On the direct-sum carrier $\mathcal H_\infty=\bigoplus_{j\ge0}(\mathbb C^2\otimes(\mathbb C^2)^{\otimes j})$, the limiting states are

$$
\mathcal R_c=\bigoplus_{j\ge0}p_j A_g\otimes E^{\otimes j},\qquad
\mathcal Y_{i,c}=\bigoplus_{j\ge0}q_j E\otimes T_i^{\otimes j}\quad(i=0,1).
\tag{386.4}
$$

Here the first qubit encodes the two-dimensional span of the high-sector product vectors, and $j$ records the rare count. The finite triple $(\rho'^{\otimes N},Y_0^{\otimes N},Y_1^{\otimes N})$ and (386.4) admit common CPTP simulation maps in both directions whose maximum half-trace error tends to zero. The maps may depend on $N,x,c$, but not on the hypothesis. For prior $\pi\in(0,1)$ on the source, let $r_{i,N}(x,\pi)$ be the optimal binary zero-one error against $Y_i^{\otimes N}$. Then

$$
\begin{aligned}
r_{i,N}(x,\pi)&\longrightarrow r_i(c,\pi),\\
r_i(c,\pi)&=\frac12\left(1-\sum_{j\ge0}
\left\|\pi p_j A_g\otimes E^{\otimes j}
-(1-\pi)q_j E\otimes T_i^{\otimes j}\right\|_1\right).
\end{aligned}
\tag{386.5}
$$

Use $E^{\otimes0}=T_i^{\otimes0}=1$. At loss scale $N\Delta\to\lambda>0$, the parameter is exactly $c=\lambda/(1+2\log2)$.

Proof. Reading the $F$-label string preserves every hypothesis because all three states are block diagonal. Its rare count $J$ is binomial with parameters $(N,s_x)$ under the source and $(N,b_x)$ under either benchmark. Conditional on a string with $j$ rare positions, permute the retained factors into high and rare positions. The conditional states are respectively

$$
P^{\otimes(N-j)}\otimes P^{\otimes j},\qquad
E^{\otimes(N-j)}\otimes T_i(x)^{\otimes j}.
\tag{386.6}
$$

The conditional distribution of strings given $j$ is uniform under all hypotheses. The inner product of the high pure vectors is $g_{N,j}=p_0^{N-j}$, taken nonnegative. A single isometry on their span sends them to $a_{N,j}=g_{N,j}e_0+\sqrt{1-g_{N,j}^2}e_1$ and $e_0$. It preserves all their trace norms. At $j=N$ the high factor is the scalar one and both images are $e_0$; a channel with a fixed state on the unused complement supplies the same construction on the full carrier.

Consequently the exact finite contrast sum is (386.5) with $p_j,q_j,a_g,E^{\otimes j},T_i$ replaced by the two binomial masses, $a_{N,j},P^{\otimes j},T_i(x)$, and with $0\le j\le N$. The Helstrom projector of each signed block, pulled back through the common ordering and isometry, is a physical optimal finite-copy POVM. Thus this reduction does not restrict the quantum tests to classical rare outcomes.

For each fixed $j$, the binomial masses converge to $p_j,q_j$: $Ns_x\to c$ and $Nb_x\to3c$, and the fixed-count binomial formula tends to its Poisson value. Since $p_1=\kappa x+O(x^2)$, normalization gives $p_0^2=1-\kappa^2x^2+O(x^3)$ and $g_{N,j}\to g$. Also $P\to E$ and (386.1) holds in trace norm. Every fixed block therefore converges in trace norm. For either binomial law the mean stays bounded, so its tail above $m$ is at most its mean divided by $m+1$, uniformly along the sequence. The same bound applies to the Poisson tails. A contrast tail is bounded by $\pi\Pr_{\rho'}(J>m)+(1-\pi)\Pr_Y(J>m)$. Finite-block convergence followed by $m\to\infty$ proves convergence of the full sum.

For completeness this also proves the common simulation assertion, rather than only risk convergence. The finite count-and-span reduction just described maps all three states exactly to their finite canonical direct-sum states. Conversely, condition on $j$, undo the span isometry on its range, draw a uniformly random label string of that count, and undo the ordering. Extend the inverse by an arbitrary fixed density on unused complements and on $j>N$. This is one channel for all three hypotheses and is exact on all finite canonical states. Both forward and reverse are CPTP, since they are compositions of projective label measurements, isometries with trace-preserving complement extensions, random state-independent permutations, and classical preparation. Finite-block convergence and the tail bound show that the finite canonical states approach (386.4) in trace norm. Contractivity then bounds the reverse simulation error by the same differences. This establishes the two directions on the countable direct sum. $\square$

## 387. Strict comparison at every positive scale and every interior prior

**Theorem 387.1 (strict noncommuting testing gap).** For every $c>0$ and $0<\pi<1$,

$$
r_0(c,\pi)>r_1(c,\pi).
\tag{387.1}
$$

An explicit finite-matrix lower bound for this difference is as follows. Put $A=\pi ce^{-c}$, $B=(1-\pi)3ce^{-3c}$, $h=\sqrt{1-g^2}$ and

$$
\begin{aligned}
M_{c,\pi}&=\begin{pmatrix}
Ag^2-2B/3&-B/3&Agh\\
-B/3&-B/3&0\\
Agh&0&Ah^2
\end{pmatrix},\\
G(c,\pi)&=\frac12\left(\sqrt{(A+B)^2-\frac83ABg^2}-\|M_{c,\pi}\|_1\right)>0.
\end{aligned}
\tag{387.2}
$$

Then $r_0(c,\pi)-r_1(c,\pi)\ge G(c,\pi)$. Positivity is pointwise on the stated domain; no bound uniform as $c$ or $\pi$ approaches an endpoint is asserted. At equal priors the additional small-scale expansion is

$$
r_0(c,1/2)-r_1(c,1/2)
=\frac{\sqrt2-1}{2}c+o(c)\qquad(c\downarrow0).
\tag{387.3}
$$

Proof. The retained phase-damping channel

$$
\mathcal D(W)=tW+(1-t)Z_RWZ_R,\qquad
t=\frac{1+1/\sqrt2}{2},\quad Z_R=\operatorname{diag}(1,-1)
\tag{387.4}
$$

is CPTP, fixes $E$, and satisfies $\mathcal D(T_1)=T_0$. It multiplies off-diagonal entries by $1/\sqrt2$. On count $j$, apply the identity on the high-span qubit and $\mathcal D^{\otimes j}$ on the rare qubits. This is a common channel taking $(\mathcal R_c,\mathcal Y_{1,c})$ exactly to $(\mathcal R_c,\mathcal Y_{0,c})$. Trace-norm contraction orders each summand in (386.5).

Strictness already occurs in the $j=1$ summand. Before damping it is the Hermitian matrix

$$
X=Aaa^*-Bbb^*,\qquad a=a_g\otimes e_0,\quad b=e_0\otimes\phi.
\tag{387.5}
$$

Here $A,B>0$ and $0<\langle a,b\rangle=g\sqrt{2/3}<1$. The two eigenvalues on their span have opposite signs because their product is $-AB(1-2g^2/3)<0$. Let their orthogonal unit eigenvectors be $w_+,w_-$, and write $w_\pm=\alpha_\pm a+\beta_\pm b$. Both $\beta_\pm$ are nonzero: otherwise $a$ would be an eigenvector, contradicting $B\langle b,a\rangle\ne0$ and independence of $a,b$.

With $U=I\otimes Z_R$, orthogonality gives

$$
\langle w_+,Uw_-\rangle
=-2\langle w_+,(I\otimes e_1e_1^*)w_-\rangle
=-\frac23\overline{\beta_+}\beta_-\ne0.
\tag{387.6}
$$

Indeed the rare $e_1$ projection kills $a$ and has mass $1/3$ under $b$. The image of the positive Jordan part of $X$ under $t\,\mathrm{id}+(1-t)\operatorname{Ad}_U$ has support containing $w_+$; the image of the negative part has support containing $Uw_-$. Both mixture weights are positive, so these supports are nonorthogonal.

For positive matrices $V,W$, equality $\|V-W\|_1=\operatorname{Tr}V+\operatorname{Tr}W$ is equivalent to orthogonal supports. To see necessity, choose a norming Hermitian contraction $H$ for $V-W$. Equality makes both nonnegative quantities $\operatorname{Tr}((I-H)V)$ and $\operatorname{Tr}((I+H)W)$ vanish, placing their supports in the orthogonal $+1$ and $-1$ eigenspaces of $H$. Sufficiency follows by taking the sign on orthogonal supports. Thus damping strictly decreases $\|X\|_1$ here.

Before damping the norm is $\sqrt{(A+B)^2-8ABg^2/3}$, by the trace and determinant of the pure contrast. After damping the matrix is $M_{c,\pi}\oplus0$ in the order $(e_0e_0,e_0e_1,e_1e_0,e_1e_1)$. This proves the strict inequality in (387.2). The full risk difference is one half the sum of the nonnegative contrast decreases, so it is at least $G(c,\pi)>0$.

For (387.3), the $j=0$ summands are identical. The total $j\ge2$ contribution is $O(c^2)$ by Poisson tails. In the $j=1$ contrast divide by $c/2$ and let $c\downarrow0$. Then $g\to1$, $A/(c/2)\to1$, $B/(c/2)\to3$, and the relevant rare differences are $E-3T_0$ and $E-3T_1$. The first is $-\left(\begin{smallmatrix}1&1\\1&1\end{smallmatrix}\right)$ with trace norm two. The second has trace $-2$ and determinant $-1$, hence trace norm $2\sqrt2$. Multiplying their norm difference by $c/4$ gives (387.3). This local expansion is separate from the all-$c$, all-interior-prior proof. $\square$

## 388. Explicit directional state-simulation gap on the same finite source

For a binary pair $\mathsf E=(S_0,S_1)$ and target $\mathsf F=(T_0,T_1)$ define the directed state-simulation error

$$
\delta_{1/2}(\mathsf E\to\mathsf F)
=\inf_{\Lambda\ {\rm CPTP}}\max_{k=0,1}d_1(\Lambda(S_k),T_k).
\tag{388.1}
$$

The infimum is over one channel acting on both hypotheses, allowing all collective quantum channels. Let $\mathsf E_{i,N}=(\rho'^{\otimes N},Y_i^{\otimes N})$.

**Theorem 388.1 (common finite simulator and a positive reverse lower bound).** A one-copy CPTP map $\Lambda_x$ on $F\otimes R$ satisfies

$$
d_1(\Lambda_x(\rho'),\rho')=O(x^3),\qquad
d_1(\Lambda_x(Y_1),Y_0)=O(x^3).
\tag{388.2}
$$

It can be chosen independently of $x$: pinch the $F$ sectors, act identically on $f_0$, and apply (387.4) on $f_1$. Consequently, whenever $N\Delta$ stays bounded,

$$
\delta_{1/2}(\mathsf E_{1,N}\to\mathsf E_{0,N})\le O(Nx^3)\longrightarrow0.
\tag{388.3}
$$

For every prior $\pi$ one has the finite inequality

$$
\delta_{1/2}(\mathsf E_{0,N}\to\mathsf E_{1,N})
\ge r_{0,N}(x,\pi)-r_{1,N}(x,\pi).
\tag{388.4}
$$

Thus if $N\Delta\to\lambda\in(0,\infty)$ and $0<\pi<1$, with $c=\lambda/(1+2\log2)$,

$$
\liminf\delta_{1/2}(\mathsf E_{0,N}\to\mathsf E_{1,N})
\ge r_0(c,\pi)-r_1(c,\pi)\ge G(c,\pi)>0.
\tag{388.5}
$$

Proof. In block notation a channel on the full carrier is explicitly

$$
\Lambda_x(W)
=|f_0\rangle\langle f_0|\otimes W_{00}
+|f_1\rangle\langle f_1|\otimes\mathcal D(W_{11}),\qquad
W_{jj}=(\langle f_j|\otimes I)W(|f_j\rangle\otimes I).
\tag{388.6}
$$

The high block of $\rho'$ is fixed. In the rare block, $P$ has off-diagonal entry $p_0\overline{p_1}=O(x)$, so $\|\mathcal D(P)-P\|_1=O(x)$; its probability is $s_x=O(x^2)$. For the benchmarks the high blocks are exactly identical, their rare probabilities are the same $b_x=O(x^2)$, and $T_1(x)=T_1+O(x)$ in trace norm by (383.5). Since $\mathcal D(T_1)=T_0=T_0(x)$, the rare conditional error is $O(x)$. This proves (388.2). Tensor telescoping gives $d_1(A^{\otimes N},B^{\otimes N})\le N d_1(A,B)$, so $\Lambda_x^{\otimes N}$ proves (388.3). The constants concern this fixed family, and bounded $N\Delta$ implies bounded $Nx^2$ by (384.1).

For the reverse bound suppose a common simulator has maximum half-trace error $\varepsilon$. Pull an optimal target binary POVM back through its adjoint. For either hypothesis the change in error probability is at most $\varepsilon$, since an effect between zero and the identity distinguishes two states by at most their half trace distance. Weighting by $\pi,1-\pi$ gives $r_{0,N}\le r_{1,N}+\varepsilon$. Taking the infimum proves (388.4). Theorems 386.1 and 387.1 prove (388.5). The simulator (388.6) acts on retained rare qubits as well as the environment; it is an unrestricted state simulator, not an additional environment-only encoder or a claimed retained-marginal-preserving map. The original physical encoder remains exactly $\Phi$. $\square$

## 389. Faithful source smoothing preserves all leading conclusions

**Theorem 389.1 (faithful version at the same collective scale).** Keep $\sigma,\sigma'$ fixed and put $\varepsilon=x^6$ and

$$
\rho_\varepsilon=(1-\varepsilon)\rho+\varepsilon\sigma,\qquad
P_\varepsilon=(1-\varepsilon)P+\varepsilon Q.
\tag{389.1}
$$

The input and encoded source and both retained marginals are faithful. Using their actual likelihood and benchmarks gives

$$
\begin{aligned}
L_\varepsilon&=(1-\varepsilon)E/q+\varepsilon I,\\
Y_{i,\varepsilon}&=(1-\varepsilon)Y_i+\varepsilon\sigma'\quad(i=0,1),\\
\Gamma_\varepsilon&=(1-\varepsilon)^2\Gamma.
\end{aligned}
\tag{389.2}
$$

The coefficients in (384.1), (385.1), the lower bound $d_{\rm B}^2\ge\ell_x(1+o(1))$, the common limit and risk gap in §§386–387, and both directional conclusions (388.3), (388.5) remain valid. In particular entropy still genuinely decreases and the same encoded source is used in both faithful experiments. The likelihood floor is positive at each $x$ and tends to zero; no uniform positive likelihood floor is asserted.

Proof. The low eigenvalue computation for $A_s$ gives $\lambda_{\min}(\sigma)\ge c_0x^2$ for all small $x$, and $\det C$ and $\operatorname{Tr}C$ give the same type of bound for $\sigma'$. Also $Q$ has a uniform floor. Thus $\rho_\varepsilon\ge\varepsilon\sigma>0$, and its encoded and retained versions are positive definite. Every log-reference norm needed for the input and encoded relative entropies is $O(1+|\log x|)$. Mixing changes a state by at most $\varepsilon$ in half trace norm. In the fixed dimensions, entropy continuity bounds the entropy change by $O(\varepsilon|\log\varepsilon|)$, and the reference logarithm term changes by $O(\varepsilon(1+|\log x|))$. All three relative entropies in (384.1) therefore change by $o(x^2)$.

Linearity in the source marginal gives the first two identities of (389.2), including the original unencoded benchmark before applying $\Phi$. The benchmark difference is multiplied by $1-\varepsilon$ and is traceless. Pairing it with $L_\varepsilon$ gives the exact third identity.

For the support-complement measurement $U_x$ of §385, set $z_x=\operatorname{Tr}(\sigma'U_x)\in[0,1]$. The two faithful probabilities are

$$
u_0=(1-\varepsilon)\ell_x+\varepsilon z_x,\qquad
u_1=\varepsilon z_x.
$$

Measurement monotonicity bounds their quantum Bures square below by the classical Bures square, which is at least $(\sqrt{u_0}-\sqrt{u_1})^2=\ell_x(1+o(1))$, since $\ell_x$ is of order $x^2$ and $\varepsilon=x^6$. This also preserves the family-specific obstruction in §385.

Each encoded source or benchmark differs from its unsmoothed counterpart by at most $\varepsilon$ in half trace distance; every tensor power differs by at most $N\varepsilon$. Hence the same finite POVMs and the Helstrom continuity bound preserve the limiting risks and the product support-test separation. Along bounded $N\Delta_\varepsilon$, (384.1) implies $Nx^2=O(1)$ and $N\varepsilon\to0$. The common limit maps of §386 retain vanishing error by contraction. For (388.6), contraction and the triangle inequality change either one-copy simulation error by at most $2\varepsilon$, so its tensor error still tends to zero. The reverse risk lower bound (388.4) applies to the faithful states directly and has the same strict limit. Thus the simultaneous source smoothing preserves both directions of the simulation comparison, rather than only the benchmark distance. $\square$

## 390. Precise scope, source pins and verification status

The input score is below six. Indeed, within each $K$ block, the leading source column is $h+\kappa xh_1+sx l+O(x^2)$ and the leading benchmark column is $h+sx l$; the second benchmark column is $O(x)$. The coefficient difference in their leading outer products is only $O(x^2)$ because $Mq=1+4x^2$ and the source column normalization is $1+x^2$. Thus each weighted $K$ block has residual $\kappa x(hh_1^*+h_1h^*)/2+O(x^2)$ in trace norm. The two blocks give

$$
\|\rho-Y\|_1=2\kappa x+O(x^2),\qquad
\frac{\|\rho-Y\|_1^2}{\Delta}
\longrightarrow\frac{4(\sqrt2-1)^2}{1+2\log2}<6.
\tag{390.1}
$$

Faithful smoothing multiplies this residual exactly by $1-\varepsilon$. The construction does not supply a true strict-excess seed, resolve unrestricted $C(2)=6$ in first-volume Open Problem 8.1, or prove the strict-score bounded-output compression target. All three claims remain open. It also does not settle an estimate jointly using $\Gamma$ and the relative physical entropy loss: here $(\Delta-\Delta_T)/\Delta\to\log2/(1+2\log2)$ rather than zero. The limits and strict comparisons above concern $x\downarrow0$, $N\Delta\to\lambda\in(0,\infty)$ and fixed $\pi\in(0,1)$; no unrestricted finite-$x$ testing order or exact finite-$x$ source-preserving simulator is claimed.

Attribution is `repo-derived`, with no external novelty or literature-priority claim. The physical matrices, entropy and leakage calculation, marked-Poisson risk formula and strict Jordan-support argument are supplied in the research input *A floor-free obstruction to Pauli Gram control of the actual Petz benchmark*, `proof.txt`, and the finite common simulator and reverse lower bound in `deficiency.txt`. The editorial presentation supplies explicit statement boundaries, the finite matrix $G(c,\pi)$, and the common forward/reverse count-and-span realization of the limit. All of these are ordinary finite-dimensional/direct-sum mathematical arguments. The first-volume §§11–12 at the canonical Theory pin are cited for the already established generic $1/2$ power and the entropy-exact classical separation; this family's $2/3$ obstruction is not a new generic sharp power.

The exact persistent research directory is `/Users/macstudio/omega/research/crossdomain-open-anchor-01a1da1d/petz-coherent-compression-fidelity-20261205/`. The supplied input bytes have SHA-256:

- `proof.txt`: `67df0ea5bbbd7da11660ce7d7181e42d037f0aa5dbfb02d8556f9b247d98b7ae`.
- `deficiency.txt`: `57dd4c5f9eedce97730fed041fe9447f636976afc0ee7f80babef6ffcc3b3ad1`.
- `replay-output.txt`: `f9eb9dbae9068abbac986ebb2e7659c555d949bc0a70a1419cd09cda4994b313`.

The repository intake pins are [Theory `c4f6c2355ebb5f66f9ed151aed021166590292af`](https://github.com/the-omega-institute/trureturing-source-theories/tree/c4f6c2355ebb5f66f9ed151aed021166590292af) and [main `353f0b8810cd409e0ae9adc1f842428989f5095b`](https://github.com/the-omega-institute/trureturing/tree/353f0b8810cd409e0ae9adc1f842428989f5095b). The supplied proof identifies Yang, *Quantum data processing equality*, [arXiv:2609.33815v2](https://arxiv.org/abs/2609.33815v2), as its checked external version; no result of that paper is needed to replace any calculation above. Ordinary recovery follows the Petz convention already specified in first-volume §11; [Petz, *Sufficiency of channels over von Neumann algebras*, QJM 39 (1988), 97–108](https://doi.org/10.1093/qmath/39.1.97). The new assertions are attributed to the supplied research and the stated editorial derivations, not to either external paper.

The supplied decimal replay reports $(\Delta/x^2,\Delta_T/x^2,\Gamma/x^3,\ell_x/x^2)$ tending numerically toward $(2.38629436,1.69314718,2.48528137,0.39052429)$. It also reports limiting risks approximately $(0.38440807,0.37012766)$ and converging finite-copy values. These are numerical illustrations, not interval certificates or proofs of the quantified statements. The analytic derivations in §§383–389 establish those statements. No independent review approval, Lean/kernel verification, frozen coverage or official formal acceptance is claimed by this appendix; parent-owner review and publication remain separate. Original research attribution and the repository source license are preserved; no external manuscript text is reprinted.

## 追加锚（本行以下为增补区）

## 391. Appendix: the specified universal reverse on the actual benchmark

This appendix proves a dimension-free reverse estimate for the actual recomputed ordinary Petz benchmark, with sharp exponent $1/2$ over all finite environmental channels. It also proves the stronger sharp exponent $2/3$ for pooling classical flags whose reference blocks commute within each pool. Sections 392–393 give the supported strip proof; §394 compares the physical experiments for two distinct averaging operations; §395 gives a score-preserving criterion; §§396–398 give the stronger class and the matching faithful witnesses. The forward estimates and earlier forward obstructions remain those of [first-volume §§11–12](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING.md#11-ordinary-petz-benchmark-drift-under-environment-erasure). No prior text or claim is replaced.

**Definition 391.1 (actual states, loss and decoder).** Let $E,F,R$ be arbitrary nonzero finite-dimensional Hilbert spaces. Let $\rho,\sigma$ be densities on $E\otimes R$ with $\operatorname{supp}\rho\subseteq\operatorname{supp}\sigma$. Put $P=\operatorname{Tr}_E\rho$, $Q=\operatorname{Tr}_E\sigma$, and let $T:E\to F$ be CPTP, with $\Phi=T\otimes\mathrm{id}_R$. Write

$$
\begin{aligned}
\rho'&=\Phi(\rho),&\sigma'&=\Phi(\sigma),&L&=Q^{-1/2}PQ^{-1/2},\\
Y&=\sqrt{\sigma}(I_E\otimes L)\sqrt{\sigma},&
Y_0&=\Phi(Y),&
Y_1&=\sqrt{\sigma'}(I_F\otimes L)\sqrt{\sigma'},\\
\Delta&=D(\rho\Vert\sigma)-D(P\Vert Q),&
\Delta_T&=D(\rho'\Vert\sigma')-D(P\Vert Q),&
a&=\Delta-\Delta_T,\\
\Gamma&=\operatorname{Tr}(I_F\otimes L)(Y_1-Y_0).
\end{aligned}
\tag{391.1}
$$

All inverse powers are on supports. In particular one may restrict $R$ to $\operatorname{supp}Q$, which also contains $\operatorname{supp}P$. Thus $L$ need not be faithful, and neither joint reference needs to be faithful. The quantities $Y,Y_0,Y_1$ are densities, $0\le\Delta_T\le\Delta$, and $a$ is the actual discarded joint relative entropy. Throughout this appendix $N$ is a positive integer copy number, $\|\cdot\|_1$ is unhalved, $d_1(U,V)=\|U-V\|_1/2$, $f(U,V)=\|\sqrt U\sqrt V\|_1$, and $d_{\rm B}^2(U,V)=2(1-f(U,V))$ for densities.

On the support $\Pi'=\operatorname{supp}\sigma'$ define

$$
\begin{aligned}
\mathcal R_t(X)
&=\sigma^{(1+it)/2}\Phi^\dagger\!
\left(\sigma'^{-(1+it)/2}X\sigma'^{-(1-it)/2}\right)
\sigma^{(1-it)/2},\\
\beta(t)&=\frac{\pi}{2(\cosh(\pi t)+1)},&
\overline{\mathcal R}&=\int_{\mathbb R}\beta(t)\mathcal R_t\,dt.
\end{aligned}
\tag{391.2}
$$

These maps are CP and trace preserving on $\Pi'$. Fix a density $\omega$ on the input and extend each map to the whole output carrier by adding $\operatorname{Tr}((I-\Pi')X)\omega$; the displayed formula already discards the cross terms. This gives CPTP maps and does not change any state used here. The decoder is precisely the universal average in Junge, Renner, Sutter, Wilde and Winter, [arXiv:1509.07127v3](https://arxiv.org/abs/1509.07127v3), Theorem 2.1 and Remark 2.2. Our $\mathcal R_t$ is their $\mathcal R_{\sigma,\Phi}^{-t/2}$; the change $t\mapsto-t$ leaves the average unchanged because $\beta$ is even.

In particular, the cited theorem and Remark 2.2 imply

$$
f(\rho,\overline{\mathcal R}(\rho'))\ge e^{-a/2}.
\tag{391.3}
$$

Only this source recovery inequality and the specified averaging density are imported from that paper. The benchmark estimates below are proved here.

## 392. Supported GNS inclusion and a contractive strip

**Lemma 392.1 (supported strip with the exact Gram gap).** First suppose $\Phi=\operatorname{Tr}_G$, with input $G\otimes F\otimes R$. Let $\Pi=\operatorname{supp}\sigma$, $S=I_G\otimes\sigma'$, and $\Pi_S=I_G\otimes\Pi'$. On the Hilbert–Schmidt spaces

$$
\mathcal H_A=\{X:X\Pi=X\},\qquad
\mathcal H_B=\{X:\Pi'X\Pi'=X\},
$$

define $A(X)=\sigma X\sigma^{-1}$, $B(X)=\sigma'X\sigma'^{-1}$, and

$$
J(X\sqrt{\sigma'})=(I_G\otimes X)\sqrt{\sigma}
\quad(\Pi'X\Pi'=X).
\tag{392.1}
$$

Then $J$ is an isometry, $A\ge0$, $B>0$, and $J^\dagger A J\le B$. Suppress environmental identities in $L$, and put

$$
v=\Pi'L\Pi'\sqrt{\sigma'},\qquad
\xi=B^{1/4}v,\qquad
F(z)=A^{z/2}JB^{-z/2}\xi,\quad 0\le\operatorname{Re}z\le1.
\tag{392.2}
$$

For every power of $A$, set its value on $\ker A$ to zero, including at $\operatorname{Re}z=0$. This convention defines a continuous function on the closed strip, analytic inside. With $F_0=F(1/2)$,

$$
\|F(z)\|_2\le\|\xi\|_2,\qquad
F_0=\sigma^{1/4}L\sigma^{1/4},\qquad
\|\xi\|_2^2-\|F_0\|_2^2=\Gamma\ge0.
\tag{392.3}
$$

Proof. Positivity and $\operatorname{Tr}\sigma(I-\Pi_S)=0$ give $\Pi\le\Pi_S$. The partial-trace identity gives
$\|J(X\sqrt{\sigma'})\|_2^2=\operatorname{Tr}\sigma'X^\dagger X$.
Left multiplication by $\sigma$ and supported right multiplication by $\sigma^{-1}$ commute and are nonnegative, so $A\ge0$. The corresponding $B$ is positive definite. Direct multiplication gives

$$
\begin{aligned}
\langle J(X\sqrt{\sigma'}),AJ(X\sqrt{\sigma'})\rangle
&=\operatorname{Tr}\sigma(I_G\otimes X)\Pi(I_G\otimes X^\dagger)\\
&\le\operatorname{Tr}\sigma(I_G\otimes XX^\dagger)
=\langle X\sqrt{\sigma'},BX\sqrt{\sigma'}\rangle.
\end{aligned}
\tag{392.4}
$$

The inequality uses $\Pi\le\Pi_S$ and the two-sided support of $X$. On the left strip edge, $A^{it/2}$ is a partial unitary and $B^{-it/2}$ is unitary. On the right edge,
$\|A^{1/2}JB^{-1/2}\|\le1$ by (392.4), and the imaginary powers preserve the same norm bound. The finite-dimensional spectral formula is bounded on the closed strip. Apply the scalar three-lines theorem to its inner product against each unit vector to get the norm bound in (392.3).

Since $\Pi\le\Pi_S$, the output compression of $L$ can be removed in sandwiches by input powers of $\sigma$. Consequently

$$
\begin{aligned}
\|\xi\|_2^2&=\operatorname{Tr}\sqrt{\sigma'}L\sqrt{\sigma'}L,\\
\|F_0\|_2^2&=\operatorname{Tr}\sqrt{\sigma}L\sqrt{\sigma}L.
\end{aligned}
\tag{392.5}
$$

Their difference is (391.1), because the environmental channel preserves expectations of retained observables. This proves the claimed gap and its sign. $\square$

**Lemma 392.2 (the strip values are the actual decoder amplitudes).** In the setting of Lemma 392.1 let $U_X(t)$ be $X^{it/2}$ on its support, extended by the identity on its kernel. Then

$$
\begin{aligned}
F(1/2+it)
&=\sigma^{1/4}U_\sigma(t)U_S(t)^\dagger
L\,U_S(t)U_\sigma(t)^\dagger\sigma^{1/4},\\
\mathcal R_t(Y_1)-Y
&=\sigma^{1/4}\bigl(F(1/2+it)-F_0\bigr)\sigma^{1/4},\\
\|\mathcal R_t(Y_1)-Y\|_1
&\le\|F(1/2+it)-F_0\|_2.
\end{aligned}
\tag{392.6}
$$

Proof. In (392.2), $B^{-(1/2+it)/2}\xi=B^{-it/2}v$. This is
$\sigma'^{-it/2}\Pi'L\Pi'\sigma'^{it/2}\sqrt{\sigma'}$.
Apply $J$ and then $A^{1/4+it/2}$, whose right inverse is supported. The end factors and $\Pi\le\Pi_S$ remove the implicit $\Pi_S$ projections, giving the first identity. In (391.2) the two square roots in $Y_1$ cancel the supported inverse square roots of $\sigma'$. Partial-trace adjunction then gives the second identity. Schatten Hölder with exponents $4,2,4$ gives the last inequality, since $\|\sigma^{1/4}\|_4^2=1$. In particular $\mathcal R_0(Y_1)=Y$ exactly. $\square$

## 393. The dimension-free square-root reverse bound

**Theorem 393.1 (supported reverse estimate with sharp power).** For all data in Definition 391.1, with no bound on any dimension and no uniform spectral or likelihood floor, set

$$
C=\sqrt2(1+\pi/2).
$$

Then

$$
\begin{aligned}
\int_{\mathbb R}\beta(t)\|\mathcal R_t(Y_1)-Y\|_1\,dt
&\le\min\{2,C\sqrt{\Gamma}\},\\
\|Y-\overline{\mathcal R}(Y_1)\|_1
&\le\min\{2,C\sqrt{\Gamma}\},\\
d_{\rm B}^2(Y,\overline{\mathcal R}(Y_1))
&\le\min\{2,C\sqrt{\Gamma}\}.
\end{aligned}
\tag{393.1}
$$

The exponent $1/2$ in each of the last two inequalities is optimal over this physical class, even for faithful pairs with qubit $R$, uniformly faithful retained reference $Q$, exact $\Delta_T=\Delta$, and a fixed five-to-three dimensional environmental channel. The constant $C$ is an upper bound; no optimality of this constant is asserted.

Proof. First use the partial-trace setting. Put $M=\|\xi\|_2^2$ and

$$
h(z)=M-\operatorname{Re}\langle F_0,F(z)\rangle.
$$

This is nonnegative harmonic on the strip, because $\|F(z)\|_2\le\sqrt M$ and $\|F_0\|_2\le\sqrt M$. Also $h(1/2)=\Gamma$. Expanding the square gives

$$
\|F(z)-F_0\|_2^2\le 2h(z)-\Gamma.
\tag{393.2}
$$

The conformal map $z\mapsto\tanh[-i\pi(z-1/2)/2]$ takes the strip to the disk, sends $1/2$ to zero, and has modulus $\tanh(\pi|t|/2)$ at $1/2+it$. Disk Harnack therefore gives
$h(1/2+it)\le e^{\pi|t|}\Gamma$. If $\Gamma=0$, the minimum principle gives $h=0$ and the same conclusion. Lemma 392.2 implies

$$
\|\mathcal R_t(Y_1)-Y\|_1\le\sqrt{2\Gamma}\,e^{\pi|t|/2}.
\tag{393.3}
$$

The exponential half-moment of the specified density is finite and exact:

$$
\begin{aligned}
\int_{\mathbb R}\beta(t)e^{\pi|t|/2}\,dt
&=2\int_1^\infty\frac{\sqrt u}{(1+u)^2}\,du\\
&=4\int_1^\infty\frac{w^2}{(1+w^2)^2}\,dw
=1+\pi/2.
\end{aligned}
\tag{393.4}
$$

Here $u=e^{\pi|t|}$ and then $u=w^2$. Integrate (393.3), use convexity of the trace norm, and use $d_{\rm B}^2(U,V)\le\|U-V\|_1$. All recovered states are densities, giving the truncation at two.

For general $T$, choose an environmental Stinespring isometry $V:E\to G\otimes F$. Lift both joint states by $V\otimes I_R$ and then apply the proved partial-trace case. The lifted ordinary benchmark is the isometric image of $Y$, and both $Y_0,Y_1$, $\Gamma$, and the two joint relative entropies agree with their original values. Functional calculus on the image gives the same supported powers. Every recovered state lies in the lifted reference support, because (391.2) has outer powers of that reference. Pulling it back is therefore an isometric equivalence and gives exactly (391.2) for the original $\Phi$. This proves (393.1), including singular references, and also extends $\mathcal R_0(Y_1)=Y$ to every environmental channel. The faithful construction in §397 proves the sharpness assertions. $\square$

## 394. Two physical experiment comparisons and their exact priors

**Theorem 394.1 (tensorized average and one shared time).** Define the original and recomputed experiments

$$
\mathsf O_N=(\rho^{\otimes N},Y^{\otimes N}),\qquad
\mathsf C_N=(\rho'^{\otimes N},Y_1^{\otimes N}).
\tag{394.1}
$$

There are two specified reverse channels:

$$
\mathcal A_N=\overline{\mathcal R}^{\otimes N},\qquad
\mathcal B_N=\int_{\mathbb R}\beta(t)\mathcal R_t^{\otimes N}\,dt.
\tag{394.2}
$$

The first uses independent averaging on the copies; the second uses one common time. On the actual support $\mathcal B_N$ is the universal recovery map for $(\sigma^{\otimes N},\Phi^{\otimes N})$. They need not be equal. Either channel has source and benchmark half-trace errors bounded respectively by

$$
\varepsilon_\rho=\sqrt{1-e^{-Na}},\qquad
\varepsilon_Y=\min\{1,\sqrt{CN\sqrt{\Gamma}}\}.
\tag{394.3}
$$

Thus the maximum reverse error is at most $\max\{\varepsilon_\rho,\varepsilon_Y\}$. The prescribed forward channel $\Phi^{\otimes N}$ is exact on the source and has benchmark half-trace error at most

$$
\varepsilon_F=\min\{1,\sqrt{N\sqrt{\Gamma}}\}.
\tag{394.4}
$$

For a prior $\pi\in[0,1]$ on the source and $1-\pi$ on the benchmark, let $r_{\mathsf O},r_{\mathsf C}$ denote optimal Bayes risks for the same arbitrary finite decision set and losses in $[0,1]$. At each finite $N$,

$$
\begin{aligned}
r_{\mathsf C}&\le r_{\mathsf O}+(1-\pi)\varepsilon_F,\\
r_{\mathsf O}&\le r_{\mathsf C}+\pi\varepsilon_\rho+(1-\pi)\varepsilon_Y.
\end{aligned}
\tag{394.5}
$$

These statements apply to collective POVMs. In particular, along positive-deficit sequences with $\Delta\to0$ and $N\Delta=O(1)$, the conditions

$$
a=o(\Delta),\qquad \Gamma=o(\Delta^2)
\tag{394.6}
$$

give vanishing comparison error in both directions for both specified reverse maps. For sharpness of this power window, §397 takes exactly $N\Delta\to\lambda\in(0,\infty)$.

Proof. For $\mathcal A_N$, use (391.3), (393.1), fidelity multiplicativity, and

$$
d_1(U^{\otimes N},V^{\otimes N})
\le\sqrt{1-f(U,V)^{2N}}\le\sqrt{N d_{\rm B}^2(U,V)}.
\tag{394.7}
$$

For $\mathcal B_N$, supported powers of a product reference factor, so its rotations are $\mathcal R_t^{\otimes N}$. Apply the cited universal theorem directly to the product channel, whose entropy loss is $Na$, to get its source bound. For its benchmark, apply (394.7) before averaging:

$$
\begin{aligned}
d_1\bigl(Y^{\otimes N},\mathcal B_N(Y_1^{\otimes N})\bigr)
&\le\int\beta(t)\sqrt{N d_{\rm B}^2(Y,\mathcal R_t(Y_1))}\,dt\\
&\le\sqrt{N\int\beta(t)\|\mathcal R_t(Y_1)-Y\|_1\,dt}
\le\sqrt{CN\sqrt{\Gamma}}.
\end{aligned}
\tag{394.8}
$$

This uses concavity of the square root, not an identification of the two averages. First-volume Theorem 11.1 gives $\|Y_0-Y_1\|_1\le\sqrt{\Gamma}$; its half-density proof and trace duality apply to any retained finite dimension, without the Pauli expansion. Combine it with $d_{\rm B}^2\le\|\cdot\|_1$ and (394.7) to obtain (394.4).

Pull a decision POVM back by the adjoint of each common channel. Each conditional loss is an effect between zero and the identity, and its expectation changes by at most the corresponding half-trace error. Weighting by exactly $\pi,1-\pi$ proves (394.5), including prior endpoints, and taking infima preserves it. Finally $Na\to0$ and $N\sqrt{\Gamma}\to0$ under (394.6). No absolute skew-smallness assumption is used. $\square$

## 395. A one-copy criterion preserving a strict ordinary Petz score

**Proposition 395.1 (specified-compressor score transfer).** Let $\eta>0$, $\Delta>0$, and
$\|\rho-Y\|_1^2>(6+\eta)\Delta$. If the actual compressor satisfies

$$
2\sqrt{1-e^{-a}}+C\sqrt{\Gamma}
<
\bigl(\sqrt{6+\eta}-\sqrt{6+\eta/2}\bigr)\sqrt{\Delta},
\tag{395.1}
$$

then $\Delta_T>0$ and

$$
\frac{\|\rho'-Y_1\|_1^2}{\Delta_T}>6+\eta/2.
\tag{395.2}
$$

For fixed $\eta$, $a=o(\Delta)$ and $\Gamma=o(\Delta)$ suffice along a strict-excess sequence with $\Delta\to0$. This is a criterion for a chosen compressor; it does not construct a bounded-dimensional compressor for all strict inputs.

Proof. Apply the triangle inequality through the same $\overline{\mathcal R}$ and use contraction:

$$
\|\rho-Y\|_1
\le 2\sqrt{1-e^{-a}}+\|\rho'-Y_1\|_1+C\sqrt{\Gamma}.
\tag{395.3}
$$

The premise gives $\|\rho'-Y_1\|_1>\sqrt{6+\eta/2}\sqrt{\Delta}$. If $\Delta_T=0$, ordinary Petz equality for the retained partial trace gives $\rho'=Y_1$, a contradiction. Now $0<\Delta_T\le\Delta$ proves (395.2). The little-oh assertion follows from $1-e^{-a}\le a$. This one-copy score criterion demands less Gram control than the collective window (394.6). $\square$

## 396. The stronger bound for pooling commuting qubit flags

**Theorem 396.1 (sharp $2/3$ power for the actual averaged reverse).** Restrict $R$ to a qubit. Suppose $\sigma$ is block diagonal on classical environmental labels $j$ and $T$ pinches and pools those labels into $g$. In each pool the reference qubit blocks commute; their common eigenbasis may depend on $g$. The source may be any supported state. Then

$$
d_{\rm B}^2(Y,\overline{\mathcal R}(Y_1))
\le\min\{2,2\Gamma^{2/3}\}.
\tag{396.1}
$$

The exponent $2/3$ is optimal in this class with faithful pairs, uniformly faithful $Q$, and a fixed three-to-two flag pooling. Consequently the benchmark bound for $\mathcal A_N$ in Theorem 394.1 improves to $\min\{1,\sqrt{2N\Gamma^{2/3}}\}$, and its reverse error vanishes if $a=o(\Delta)$ and $\Gamma=o(\Delta^{3/2})$ in the bounded $N\Delta$ window. The general shared-time bound (394.3) still applies. The stronger forward estimate for these sector erasures is first-volume Theorem 11.4.

Proof. Ignore zero reference weights. In one pool write its reference mass as $w>0$, its conditional weights as $u_j$, and

$$
A_j=\operatorname{diag}(p_j,1-p_j),\quad
A=\operatorname{diag}(p,1-p),\quad p=\sum_j u_jp_j.
$$

In this pool's eigenbasis put $L=\left(\begin{smallmatrix}l_0&l\\\bar l&l_1\end{smallmatrix}\right)$ and

$$
\mu=l_0p+l_1(1-p),\quad
m_j=l_0p_j+l_1(1-p_j),\quad
c_j=l\sqrt{p_j(1-p_j)}.
$$

The original branch benchmark is $wu_j B_j$, with diagonal $(l_0p_j,l_1(1-p_j))$, off-diagonal $c_j$, and trace $m_j$. The ordinary branch recovery Kraus matrix is $\sqrt{u_j}\sqrt{A_j}A^{-1/2}$. Hence the branch of $\mathcal R_t(Y_1)/(wu_j)$ fixes this diagonal and multiplies $c_j$ by

$$
\exp\left[\frac{it}{2}\log\frac{p_j(1-p)}{(1-p_j)p}\right].
\tag{396.2}
$$

Scalar reference weights cancel. If $p_j\in\{0,1\}$ this off-diagonal is zero. If $p\in\{0,1\}$ every positive-weight block has the same one-dimensional support, and both error and defect vanish. Otherwise set $a_j=p_j/p$, $b_j=(1-p_j)/(1-p)$. For $a_jb_j>0$, averaging (396.2) gives the multiplier

$$
\kappa_j=\varphi\left(\tfrac12\log(a_j/b_j)\right),\qquad
\varphi(v)=v/\sinh v,\quad\varphi(0)=1.
\tag{396.3}
$$

Indeed $z=e^{\pi t}$ transforms the Fourier integral of $\beta$ into
$\int_0^\infty z^{iv/\pi}(1+z)^{-2}\,dz$; the Euler beta integral and reflection identity give $v/\sinh v$. Thus $0<\kappa_j\le1$. The pool Gram defect is exactly

$$
\Gamma_g=w|l|^2\sqrt{p(1-p)}
\sum_j u_j(\sqrt{a_j}-\sqrt{b_j})^2.
\tag{396.4}
$$

To see this, the diagonal contribution cancels and the off-diagonal contribution is
$2w|l|^2[\sqrt{p(1-p)}-\sum_j u_j\sqrt{p_j(1-p_j)}]$.
Use $\sum u_ja_j=\sum u_jb_j=1$.

For positive $2$ by $2$ matrices $B,\bar B$ of equal trace $m$, with $\bar B$ multiplying the off-diagonal $c$ by $\kappa\in[0,1]$, the exact identity
$f(B,\bar B)^2=\operatorname{Tr}(B\bar B)+2\sqrt{\det B\det\bar B}$
and $\det\bar B\ge\det B$ imply, with $k=1-\kappa$,

$$
2(m-f(B,\bar B))
\le\frac{4k|c|^2}{m(1+\sqrt{1-2k|c|^2/m^2})}.
\tag{396.5}
$$

This includes singular $B$. Zero $m$, $l$, or $\mu$ contributes zero; a branch with $a_jb_j=0$ also contributes zero. For a remaining branch omit $j$ and, by swapping the two coordinates if necessary, let $r=\sqrt{a/b}>1$. Put

$$
\theta=l_0p/\mu,\qquad z=\frac{\theta a}{\theta a+(1-\theta)b}.
$$

Positivity of $L$ gives $|c|^2/m^2\le z(1-z)$. Also

$$
\begin{aligned}
k&\le\frac{(r-1)^2}{r^2+1},&
1+\sqrt{1-2kz(1-z)}&\ge 2-kz,\\
\frac{ab}{(\theta a+(1-\theta)b)(\sqrt a-\sqrt b)^2}
&=\frac{r^2(1-z)+z}{(r-1)^2},&
1-r^{-2}&\ge k/2.
\end{aligned}
\tag{396.6}
$$

The first inequality is $\sinh v\le v\cosh v$ for $v=\log r\ge0$; the second follows by squaring $1-kz$. The last follows directly from the first. Since
$r^2(1-z)+z\le r^2(1-kz/2)$ and $kr^2/(r-1)^2\le1$, substituting (396.6) into (396.5) gives

$$
2(m_j-f(B_j,\bar B_j))
\le\frac{2p(1-p)}{\mu}|l|^2
(\sqrt{a_j}-\sqrt{b_j})^2.
\tag{396.7}
$$

The case $a=b$ is exact equality of the states. Multiply (396.7) by $wu_j$ and sum. Additivity and homogeneity of root fidelity on subnormalized direct-sum blocks bound the pool contribution by $2\sqrt{p(1-p)}\Gamma_g/\mu$. Since $\operatorname{Tr}QL=1$ and $Q\le I$, $\operatorname{Tr}L\ge1$. Hence
$\mu\ge\min(p,1-p)\operatorname{Tr}L\ge\min(p,1-p)\ge p(1-p)$.
The contribution is therefore at most $2\Gamma_g/\sqrt\mu$, and trivially at most $2w\mu$. Thus it is at most

$$
(2w\mu)^{1/3}(2\Gamma_g/\sqrt\mu)^{2/3}
=2w^{1/3}\Gamma_g^{2/3}.
\tag{396.8}
$$

Hölder, $\sum_gw_g=1$, and $\sum_g\Gamma_g=\Gamma$ prove (396.1). If $Q$ has rank one, restriction to its support makes the retained system one dimensional and $L=I$, so the assertion is immediate. Section 398 supplies the faithful sharpness family. $\square$

## 397. A faithful coherent witness matching the general power

**Theorem 397.1 (sharp square-root order and collective error for both averages).** There is one fixed environmental CPTP map of dimension five to three, and faithful physical pairs with qubit $R$ and uniformly faithful retained reference $Q$, such that as $x\downarrow0$,

$$
\Delta_T=\Delta\sim\tfrac32x^2,\qquad
\Gamma\sim(2-\sqrt3)x^4,\qquad
d_{\rm B}^2(Y,\overline{\mathcal R}(Y_1))\sim c_Bx^2
\quad(c_B>0).
\tag{397.1}
$$

The unhalved trace error is also of order $x^2$. For every $N\Delta\to\lambda\in(0,\infty)$, each specified reverse channel $\mathcal A_N,\mathcal B_N$ has benchmark half-trace error bounded away from zero. The ordinary decoder $\mathcal R_0$ recovers both $\rho'$ and $Y_1$ exactly, including in the faithful version.

Proof. First construct a supported pair. The input environment is $B\oplus F_+\oplus F_-$, where $B$ is one dimensional and each $F_s$ is a two-dimensional port. The output is $B\oplus F$. Pinch these sectors, keep $B$, and identify and add $F_+,F_-$ into $F$. The three sector partial isometries are Kraus maps whose adjoint products sum to the identity, so this is a fixed physical CPTP map.

For $0<x<1/4$ define an isometry $J_x:F\to F\otimes R$ by

$$
J_xf_0=f_0\otimes e_1,\qquad
J_xf_1=f_1\otimes(2xe_0+\sqrt{1-4x^2}e_1).
$$

Let $P=e_0e_0^\dagger$, $X_F$ exchange $f_0,f_1$, and $A_s=(I+sX_F/2)/2$ for $s=\pm1$. The source equals $P$ on $B$ and zero on the ports. The reference has blocks

$$
\sigma_B=P/2,\qquad
\sigma_s=J_xA_sJ_x^\dagger/4.
\tag{397.2}
$$

Their traces sum to one. The output rare reference is $J_x(I/2)J_x^\dagger/2$. Both true retained marginals are the actual $P$ and

$$
2Q=\begin{pmatrix}
1+2x^2&x\sqrt{1-4x^2}\\
x\sqrt{1-4x^2}&1-2x^2
\end{pmatrix}=I+H,\qquad H^2=x^2I.
\tag{397.3}
$$

Thus $Q$ has eigenvalues $(1\pm x)/2$. Both joint divergences are exactly $\log2$, and spectral calculus gives

$$
\Delta=\Delta_T=\log2+\langle e_0,\log Q\,e_0\rangle
=\tfrac12\log(1-x^2)+2x\operatorname{artanh}x
\sim\tfrac32x^2.
\tag{397.4}
$$

For $u=Q^{-1/2}e_0$, the binomial series gives $u_0=\sqrt2+O(x^2)$ and $u_1=-x/\sqrt2+O(x^2)$. The actual $L=uu^\dagger$ compresses to a diagonal port matrix

$$
L_{\rm eff}=J_x^\dagger(I_F\otimes L)J_x,\qquad
x^{-2}L_{\rm eff}\longrightarrow M=\operatorname{diag}(1/2,9/2).
\tag{397.5}
$$

Its diagonal entries are the squared overlaps with the two retained rays in $J_x$; the distinct port coordinates kill its off-diagonal. The input rare benchmark is
$J_x\sqrt{A_s}L_{\rm eff}\sqrt{A_s}J_x^\dagger/4$.
The output modular phase is scalar on $J_xF$ and cancels. After pulling back by $J_x$ and dividing by $x^2$, the original and averaged recovered rare blocks converge to

$$
B_s=\tfrac14\sqrt{A_s}M\sqrt{A_s},\qquad
C_s=\mathcal D_s(B_s),
\tag{397.6}
$$

where in the $X_F$ eigenbasis $\mathcal D_s$ fixes the diagonal and multiplies the off-diagonal by $k=\varphi(\tfrac12\log3)\in(0,1)$. Both matrices are positive definite and have equal trace $b_s$, but differ. The bright blocks agree exactly. Direct-sum fidelity therefore gives

$$
c_B=\sum_{s=\pm}2(b_s-f(B_s,C_s))>0.
\tag{397.7}
$$

Strictness is the equality criterion for root fidelity of the two normalized densities. Direct multiplication in the same $X_F$ basis gives the exact Gram formula

$$
\Gamma=|(L_{\rm eff})_{01}^{(X_F)}|^2
(\tfrac12-\tfrac{\sqrt3}{4}).
\tag{397.8}
$$

Indeed $Y_1=L_{\rm eff}/4$ on the output port, while the off-diagonal coefficient of $\sum_s\sqrt{A_s}L_{\rm eff}\sqrt{A_s}/4$ is $\sqrt3/8$ times that entry. Since $|(M)_{01}^{(X_F)}|=2$, (397.8) proves the Gram coefficient in (397.1). The trace error divided by $x^2$ tends to $\sum_s\|B_s-C_s\|_1>0$.

For the collective lower bound, fix a sign $s$ and the positive spectral projection $F_s$ of $B_s-C_s$. Write
$b=\operatorname{Tr}B_sF_s>c=\operatorname{Tr}C_sF_s>0$.
Measure its lift in that input sector on each copy. Under $Y$ and $\overline{\mathcal R}(Y_1)$, the hit probabilities are $x^2b+o(x^2)$ and $x^2c+o(x^2)$. Since $Nx^2\to2\lambda/3$, the difference of the no-hit probabilities tends to

$$
e^{-2\lambda c/3}-e^{-2\lambda b/3}>0.
\tag{397.9}
$$

This is an actual POVM lower bound for $d_1(Y^{\otimes N},\mathcal A_N(Y_1^{\otimes N}))$.

For one shared time, $B_s-C_s$ has zero diagonal and real nonzero off-diagonal in the $X_F$ basis. The same positive eigenprojection gives fixed-time hit coefficient

$$
b_t=b_{\rm diag}+b_{\rm off}\cos(\omega t),\qquad
\omega=\tfrac12\log3,\quad b_{\rm off}>0,\quad
b=b_{\rm diag}+b_{\rm off}.
$$

Every $b_t$ is positive since the rotated $B_s$ is positive definite. Conditional on $t$, the no-hit limit is $e^{-2\lambda b_t/3}$. Dominated convergence is valid because these probabilities lie in $[0,1]$. Consequently the corresponding lower bound for $\mathcal B_N$ tends to

$$
\int_{\mathbb R}\beta(t)e^{-2\lambda b_t/3}\,dt
-e^{-2\lambda b/3}>0.
\tag{397.10}
$$

Here $b_t\le b$, with strict inequality outside the discrete set $\cos(\omega t)=1$. This proves strict positivity without replacing the shared-time average by a tensorized average.

To make the pair faithful, put $\delta=x^{12}$. Replace the bright reference $P$ in (397.2) by $(1-\delta)P+\delta(I-P)$, with its weight $1/2$. Choose $J_x^\perp f_j=f_j\otimes v_j^\perp$, where $v_j^\perp$ is a unit complement of the retained ray used by $J_xf_j$. In each port replace $J_xA_sJ_x^\dagger$ by

$$
(1-\delta)J_xA_sJ_x^\dagger+
\delta J_x^\perp A_s(J_x^\perp)^\dagger.
\tag{397.11}
$$

These references are positive definite on their full assigned carriers and have least eigenvalue at least a fixed positive multiple of $\delta$. Before source mixing, the source is still on the fixed bright block; its two joint divergences both change by $-\log(1-\delta)$, so $a=0$ exactly.

The retained reference and its inverse square root change by $O(\delta)$, because (397.3) has a uniform floor. Both input and output phases preserve the principal $J_x$ range and its orthogonal complement. On the principal range the scalar $\delta$-weights in the decoder cancel; the remaining matrices change by $O(\delta)$ uniformly in $t$. Complement-complement blocks have trace norm $O(\delta)$, and cross blocks are $O(\sqrt\delta)$ uniformly in $t$, by the outer reference square roots. Hence $Y,Y_0,Y_1$ and each recovered benchmark move by $O(\sqrt\delta)$ in trace norm. In particular the Gram change is $O(\sqrt\delta)=o(x^4)$. Each Bures distance moves by at most $O(\delta^{1/4})=O(x^3)=o(x)$, by its triangle inequality and $d_{\rm B}^2\le\|\cdot\|_1$, preserving (397.7).

Finally mix this source with weight $\delta$ of the new reference. This makes the source faithful; its actual likelihood becomes $(1-\delta)L+\delta I$. Its rare blocks are proportional to the reference with the same factor in both flags, and the encoder is the identity on the bright block. The direct-sum entropy formula proves $a=0$ exactly. The Gram defect is multiplied by $(1-\delta)^2$, since its quadratic form annihilates $I$. Benchmark states and recovered states move by $O(\delta)$, using $\mathcal R_t(\sigma')=\sigma$. Finite-dimensional entropy continuity and the reference spectral floor bound the deficit change by $O(\delta|\log x|)=o(x^2)$. Tensor telescoping gives $O(N\sqrt\delta)=o(1)$ at bounded $N\Delta$, uniformly in $t$, so both lower limits (397.9)–(397.10) persist. The ordinary map fixes the bright source and sends each proportional rare block to its reference block; it therefore recovers the faithful source exactly. Its benchmark equality was already proved after (393.4). $\square$

## 398. A faithful pooled witness matching the stronger power

**Theorem 398.1 (sharp commuting-pool order at the actual loss scale).** A fixed three-to-two environmental flag pooling has faithful pairs with uniformly faithful retained $Q$ and

$$
\Delta_T=\Delta\sim\tfrac32e,\qquad
\Gamma\sim g_*e^{3/2},\quad
g_*=1-\frac{\sqrt{1/2}+\sqrt{3/2}}2>0,
\qquad
d_{\rm B}^2(Y,\overline{\mathcal R}(Y_1))\asymp e.
\tag{398.1}
$$

For every $N\Delta\to\lambda\in(0,\infty)$, $\mathcal A_N$ has benchmark half-trace error bounded away from zero. The ordinary decoder recovers the source and benchmark exactly. Thus $a=o(\Delta)$ and $\Gamma=o(\Delta)$ alone do not suffice for this averaged decoder, even in the commuting-pool class.

Proof. Write $e=x^2$ with $0<x<1/2$, $a_+=1/2$, $a_-=3/2$, and

$$
A_s=\operatorname{diag}(a_se,1-a_se),\qquad
v=(\sqrt{1-e},\sqrt e)^{\mathsf T},\qquad P=vv^\dagger.
$$

On flags $B,+,-$ let the reference blocks be $P/2,A_+/4,A_-/4$ and the source be $P$ on $B$, zero elsewhere. Keep $B$ and pool $+,-$ into one rare label. The rare output reference is $\operatorname{diag}(e,1-e)/2$ and the actual retained reference is

$$
Q=(I+sX_R)/2,\qquad s=\sqrt{e(1-e)}.
\tag{398.2}
$$

Both joint divergences equal $\log2$, so $a=0$. Since $\langle v,X_Rv\rangle=2s$,

$$
\Delta=\Delta_T=\tfrac12\log(1-s^2)+2s\operatorname{artanh}s
=\tfrac32e+O(e^2).
\tag{398.3}
$$

For the actual likelihood $L=uu^\dagger$, $u=Q^{-1/2}v$, binomial expansion gives
$L_{00}\to2$, $L_{11}/e\to1/2$, and $L_{01}/x\to1$.
Formula (396.4), with rare mass $1/2$, gives

$$
\Gamma=|L_{01}|^2\sqrt e\left[
\sqrt{1-e}-\frac{\sqrt{a_+(1-a_+e)}+\sqrt{a_-(1-a_-e)}}2
\right]\sim g_*e^{3/2}.
\tag{398.4}
$$

Let $M_s$ and $C_s$ be the trace and off-diagonal entry of the actual subnormalized original rare benchmark branch $Y_s=\sqrt{A_s}L\sqrt{A_s}/4$. Then

$$
M_s/e\longrightarrow(2a_s+1/2)/4,\qquad
C_s/e\longrightarrow\sqrt{a_s}/4.
\tag{398.5}
$$

Its averaged decoded branch has the same diagonal and attenuates $C_s$ by $\kappa_s\to\kappa_s^*=\varphi(\tfrac12\log a_s)<1$. Since $Y_s$ is rank one, its support complement has zero original mass and decoded mass
$\ell_s=2(1-\kappa_s)|C_s|^2/M_s$. Thus

$$
\ell/e\longrightarrow
L_*=\sum_{s=\pm}\frac{(1-\kappa_s^*)a_s}{2(2a_s+1/2)}>0,
\qquad\ell=\sum_s\ell_s.
\tag{398.6}
$$

The bright benchmark is fixed. The direct-sum root-fidelity identity is

$$
d_{\rm B}^2(Y,\overline{\mathcal R}(Y_1))
=\sum_s2M_s\left(1-\sqrt{1-\ell_s/M_s}\right).
\tag{398.7}
$$

It lies between $\ell$ and $2\ell$, proving the one-copy order and divergence of $d_{\rm B}^2/\Gamma^\alpha$ for every $\alpha>2/3$. On each copy measure the two rare support complements and declare a hit in either. The input benchmark never hits, while the averaged decoded benchmark hits with probability $\ell$. Therefore

$$
\liminf d_1\bigl(Y^{\otimes N},\mathcal A_N(Y_1^{\otimes N})\bigr)
\ge1-e^{-2\lambda L_*/3}>0
\quad\text{if }N\Delta\to\lambda\in(0,\infty).
\tag{398.8}
$$

For faithfulness, replace the bright reference $P$ by
$(1-x^8)P+x^8(I-P)$, retaining its weight. This leaves $a=0$, changes $Q,L$ by $O(x^8)$, and gives a uniformly positive marginal floor. Rare reference blocks and phases are unchanged, so rare benchmarks and their decoded blocks change by $O(x^8)$. The bright benchmark is still exactly fixed and changes by $O(x^4)$ by the square-root inequality. Now mix the source with weight $x^8$ of the new reference. Its rare blocks are proportional to their references, so the direct-sum entropy formula still gives $a=0$ exactly. The new reference has least eigenvalue at least $c x^8$ for small $x$, and entropy continuity bounds the change in $\Delta$ by $O(x^8|\log x|)$. Adding the identity to the likelihood multiplies the new Gram form by $(1-x^8)^2$ and changes each benchmark by $O(x^8)$.

These bounds preserve (398.1): the preliminary Gram change is $O(x^4)=o(x^3)$, and Bures distances change by $O(x^2)=o(x)$. They also preserve the product test, since $N x^4\to0$ at bounded $N\Delta$. Ordinary recovery is exact on the bright block and on every rare source block proportional to the reference; $\mathcal R_0(Y_1)=Y$ holds as before. The positive lower bound is consequently an error of this universal averaging operation, not a lower bound against all possible common decoders. $\square$

## 399. Sources, analytic checks and remaining scope

This appendix is attributed to the supplied research and its editorial proof checking, with literature status repo-derived and no external priority claim. The principal proof is *interpolation-proof.txt* in the persistent research directory
/Users/macstudio/omega/research/crossdomain-open-anchor-01a1da1d/petz-optimized-rotated-benchmark-20261205/.
The matching general witness is *coherent-proof.txt*; the commuting-pool estimate and witness are *proof.txt* in that same directory. Their exact input SHA-256 values are, respectively:

- interpolation-proof.txt: 0ceee8055b3c7e4f55710eb8e344e688696f824adbc4d5c2d27e918cbe527abd.
- coherent-proof.txt: 53bf259faf5139ed646fbeb8e59dc9512376cf64383ff08860f7cd2575a18ef2.
- proof.txt: 6ef97619e165bfe211bd7c5b0e78d5b9ca2e3087f54bfa3aa6d3cf32c2190f4e.

The Theory intake revision is 5e00f85b558746c7663cff2d9ea3b7429713e37b; the research records main revision 1d3c3c318f006f3a68b0b2b80353d8bf1ee6d04c. The published universal source-recovery input is precisely [arXiv:1509.07127v3, Theorem 2.1 and Remark 2.2](https://arxiv.org/abs/1509.07127v3). The sign reversal of its half-parameter rotations is accounted for in §391. First-volume §§11–12 supply the already published forward comparison and obstructions, not the reverse theorem proved here. Existing authorship and source licensing remain in force.

The evidence here is analytic. Transcription checks include the right-support GNS space, the singular-strip convention, the exact amplitude identity, Harnack's factor, the exponential half-moment, the qubit fidelity denominator, true retained marginals, the exact entropy equalities, and both physical collective tests. The older open-step sentences at the ends of the two witness inputs describe their earlier state: Theorem 393.1 supplies the general upper bound they leave open, and Theorem 396.1 supplies the matching commuting-class upper bound. No numerical replay, independent review approval, Lean verification, frozen coverage or formal acceptance is claimed for this appendix; independent review is in progress.

The sharp powers concern the actual specified averaged decoder on the recomputed ordinary benchmark. They neither assert optimal constants nor force the same error on an optimized decoder. In fact the lower witnesses have a single ordinary decoder exact on both hypotheses. The shared-time and independent-average experiment bounds are separate statements with the exact source prior $\pi$, benchmark prior $1-\pi$, and bounded physical window $N\Delta=O(1)$; the positive lower limits use $N\Delta\to\lambda\in(0,\infty)$. No strict-excess score witness is supplied. Constructing bounded-output compressors with the budgets in Proposition 395.1 for every strict input, and deciding unrestricted $C(2)=6$, remain open.

## 追加锚（本行以下为增补区）

## 400. A loss-adapted short modular window on the actual physical pair

This appendix extends §§391–399. Sections 401–403 give a supported common reverse comparison and a strict-score transfer criterion; §§404–407 give the sharp short-window witness, its two distinct optimal collective testing limits, and a simultaneously faithful realization. All earlier bytes, numbering, authorship and qualifications remain in force. The proofs are ordinary mathematics, independently under review.

**Definition 400.1 (specified truncated decoder and its two product rules).** Use exactly the finite physical data, supported powers, CPTP completions and actual quantities of Definition 391.1:

$$
\begin{aligned}
\rho'&=\Phi(\rho),&\sigma'&=\Phi(\sigma),&\Phi&=T\otimes\mathrm{id}_R,\\
P&=\operatorname{Tr}_E\rho,&Q&=\operatorname{Tr}_E\sigma,&L&=Q^{-1/2}PQ^{-1/2},\\
Y&=\sqrt\sigma(I_E\otimes L)\sqrt\sigma,&
Y_1&=\sqrt{\sigma'}(I_F\otimes L)\sqrt{\sigma'},&Y_0&=\Phi(Y),\\
\Delta&=D(\rho\Vert\sigma)-D(P\Vert Q),&
\Delta_T&=D(\rho'\Vert\sigma')-D(P\Vert Q),&a&=\Delta-\Delta_T,\\
\Gamma&=\operatorname{Tr}(I_F\otimes L)(Y_1-Y_0).&&&
\end{aligned}
\tag{400.1}
$$

In particular $a=D(\rho\Vert\sigma)-D(\rho'\Vert\sigma')\ge0$ is true discarded entropy, and $\Gamma\ge0$ is the actual Gram defect, not a surrogate based on different states. For $h>0$ and $r=\tanh(\pi h/2)\le1/4$, set

$$
\begin{aligned}
\mathcal R^{(h)}&=\frac1r\int_{-h}^h\beta(t)\mathcal R_t\,dt,&
\beta(t)&=\frac{\pi}{2(\cosh(\pi t)+1)},\\
\mathcal A_{N,h}&=(\mathcal R^{(h)})^{\otimes N},&
\mathcal B_{N,h}&=\frac1r\int_{-h}^h\beta(t)\mathcal R_t^{\otimes N}\,dt.
\end{aligned}
\tag{400.2}
$$

Here $\mathcal R_t$ is exactly (391.2), with its half-parameter and sign convention. The change of variable $w=\tanh(\pi t/2)$ gives $\beta(t)dt=dw/2$, so the interval has probability $r$ and its normalized law is $w=ru$ with $u$ uniform on $[-1,1]$. These are CPTP maps and send the respective reference to $\sigma$ or $\sigma^{\otimes N}$ exactly. A chosen $h$ may depend on the specified physical pair, including $a$; once chosen, the same map acts on both labels $\rho'$ and $Y_1$. This is not a source-universal choice of window. Independent averaging $\mathcal A_{N,h}$ and one shared time $\mathcal B_{N,h}$ are different operations.

We retain root fidelity $f$, $d_{\rm B}^2=2(1-f)$, unhalved trace norm $\|\cdot\|_1$, and half trace distance $d_1=\|\cdot\|_1/2$. Every entropy and benchmark below is recomputed from the displayed physical states.

## 401. Supported source and benchmark estimates for the same short-window map

**Theorem 401.1 (common reverse bounds with quadratic window gain).** For every supported finite physical pair in Definition 400.1, without dimension or uniform spectral-floor assumptions, put $K=16\sqrt6/3$. Then

$$
\begin{aligned}
d_{\rm B}^2(\rho,\mathcal R^{(h)}(\rho'))&\le a/r,\\
\|Y-\mathcal R^{(h)}(Y_1)\|_1&\le K r^2\sqrt\Gamma,\\
d_{\rm B}^2(Y,\mathcal R^{(h)}(Y_1))&\le K r^2\sqrt\Gamma.
\end{aligned}
\tag{401.1}
$$

Thus the worst half-trace error of the single common reverse channel $\mathcal A_{N,h}$ on the two actual hypotheses is at most

$$
\min\left\{1,\sqrt{N\max\{a/r,K r^2\sqrt\Gamma\}}\right\}.
\tag{401.2}
$$

Proof. The stronger integrated source statement in Junge–Renner–Sutter–Wilde–Winter, [arXiv:1509.07127v3, Eq. (17)](https://arxiv.org/abs/1509.07127v3), with the even-law sign conversion in §391, is

$$
\int_{\mathbb R}\beta(t)[-2\log f(\rho,\mathcal R_t(\rho'))]dt\le a.
\tag{401.3}
$$

The integrand is nonnegative and at least $2(1-f)$. Restrict the integral to $[-h,h]$, divide by $r$, and use convexity of $d_{\rm B}^2$ in the recovered state. This proves the first line of (401.1); using only the full-average fidelity bound (391.3) would not justify this truncation.

For the benchmark use the supported strip in §§392–393, initially for a partial trace, with vector-valued strip function $F$, center $F_0$, and nonnegative harmonic function $H(z)=M-\operatorname{Re}\langle F_0,F(z)\rangle$. In the disk coordinate

$$
w=\tanh[-i\pi(z-1/2)/2],\qquad g(w)=F(z),
$$

we have $H(0)=\Gamma$, $\|g(w)-g(0)\|_2^2\le2H(w)-\Gamma$, and disk Harnack gives $H(w)\le3\Gamma$ for $|w|\le1/2$. In particular $\|g(w)-g(0)\|_2\le\sqrt{6\Gamma}$ there. Write $g(w)-g(0)=\sum_{j\ge1}c_jw^j$. The vector Cauchy integral on $|w|=1/2$ yields

$$
\|c_j\|_2\le2^j\sqrt{6\Gamma}.
\tag{401.4}
$$

On the centered vertical line $z=1/2+it$, $w=\tanh(\pi t/2)$ is real and odd in $t$. The symmetric normalized law kills every odd coefficient. Absolute convergence for $|w|\le r\le1/4$ gives

$$
\left\|\frac1r\int_{-h}^h\beta(t)[F(1/2+it)-F_0]dt\right\|_2
\le\sqrt{6\Gamma}\sum_{j\ge1}(2r)^{2j}
=\frac{4r^2\sqrt{6\Gamma}}{1-4r^2}
\le K r^2\sqrt\Gamma.
\tag{401.5}
$$

Sandwich the averaged amplitude difference by $\sigma^{1/4}$ using Lemma 392.2. Schatten Hölder gives the same trace bound because $\|\sigma^{1/4}\|_4^2=1$; $d_{\rm B}^2\le\|\cdot\|_1$ gives the final line. The environmental Stinespring lift and pullback in §393 preserve all these objects, including singular supports and the fixed CPTP completion. Thus the proof applies to every $T$. Finally use fidelity multiplicativity and (394.7) for each label through the same one-copy map. This proves (401.2). The cancellation is made before the norm; it does not give the same quadratic bound for the average of the individual rotation errors. $\square$

## 402. Optimized reverse budgets, exact priors and the separate forward direction

**Corollary 402.1 (loss-adapted physical reverse comparison).** For $a,\Gamma>0$, choose

$$
r=\min\left\{\frac14,\left(\frac{a}{K\sqrt\Gamma}\right)^{1/3}\right\},\qquad
B(a,\Gamma)=4a+K^{1/3}a^{2/3}\Gamma^{1/6}.
\tag{402.1}
$$

Then one common CPTP reverse channel has worst half-trace error at most $\min\{1,\sqrt{NB(a,\Gamma)}\}$ on $(\rho'^{\otimes N},Y_1^{\otimes N})$ relative to $(\rho^{\otimes N},Y^{\otimes N})$. At $a=0$ take the ordinary decoder $\mathcal R_0^{\otimes N}$, which is exact on both labels. At $\Gamma=0$ use $\overline{\mathcal R}^{\otimes N}$, which has benchmark error zero and source Bures square at most $a$ per copy. These choices also satisfy the displayed budget, with $B(0,\Gamma)=0$ and $B(a,0)=4a$.

Along positive-loss sequences with $\Delta\to0$, $N\Delta=O(1)$, the sufficient conditions for this optimized reverse error to vanish are

$$
a=o(\Delta),\qquad a^2\sqrt\Gamma=o(\Delta^3).
\tag{402.2}
$$

In particular $\Gamma=O(\Delta^2)$ is allowed if $a=o(\Delta)$.

Proof. Below the cap the two budgets in (401.2) are both $K^{1/3}a^{2/3}\Gamma^{1/6}$. At the cap, $K\sqrt\Gamma\le64a$, so their maximum is at most $4a$. This proves the bound by $B$. At $a=0$, equality in data processing gives ordinary Petz recovery of the supported source, while §393 proves $\mathcal R_0(Y_1)=Y$ for every environmental channel. At $\Gamma=0$, (393.3) gives exact benchmark recovery for every rotation, and (391.3) gives $d_{\rm B}^2(\rho,\overline{\mathcal R}(\rho'))\le2(1-e^{-a/2})\le a$. Finally the cube of $a^{2/3}\Gamma^{1/6}/\Delta$ is $a^2\sqrt\Gamma/\Delta^3$, proving (402.2). $\square$

**Proposition 402.2 (what the reverse comparison implies for decisions).** Let $\pi$ be the source prior, $1-\pi$ the benchmark prior, and use the experiments $\mathsf O_N,\mathsf C_N$ of (394.1). For arbitrary finite decision problems with losses in $[0,1]$, the short-window product reverse gives

$$
\begin{aligned}
r_{\mathsf O}&\le r_{\mathsf C}+\pi\varepsilon_\rho+(1-\pi)\varepsilon_Y,\\
\varepsilon_\rho&=\min\{1,\sqrt{Na/r}\},\qquad
\varepsilon_Y=\min\{1,\sqrt{NK r^2\sqrt\Gamma}\}.
\end{aligned}
\tag{402.3}
$$

The optimized endpoint choices in Corollary 402.1 give the corresponding reverse inequality with their actual label errors, each at most $\min\{1,\sqrt{NB}\}$. The prescribed raw forward channel remains $\Phi^{\otimes N}$: it is exact on the source and compares $Y_0^{\otimes N}$ with $Y_1^{\otimes N}$, with

$$
r_{\mathsf C}\le r_{\mathsf O}+(1-\pi)\min\{1,\sqrt{N\sqrt\Gamma}\}.
\tag{402.4}
$$

Proof. Pull back a target decision POVM through the same physical channel and bound each conditional loss by its label's half trace distance, as in §394. Equation (402.4) is exactly the inherited generic forward estimate (394.4), from first-volume Theorem 11.1, and requires no reverse decoder. The new window cancellation concerns $Y-\mathcal R^{(h)}(Y_1)$ and supplies no improved bound on $Y_0-Y_1$. In particular (402.2) alone proves a reverse comparison, not equivalence in both directions; $\Gamma=O(\Delta^2)$ alone need not make the generic raw forward bound vanish. Additional class-specific forward estimates apply only under their own hypotheses. Likewise (401.2) and Corollary 402.1 concern independent averaging; they do not assert the same optimized upper bound for $\mathcal B_{N,h}$. $\square$

## 403. Strict-score transfer through an interpolated one-copy window

**Proposition 403.1 (actual numerator and actual smaller denominator).** For $a,\Gamma>0$ choose $r=\min\{1/4,(a/\Gamma)^{1/5}\}$ and put

$$
E(a,\Gamma)=4\sqrt a+(2+K)a^{2/5}\Gamma^{1/10}.
\tag{403.1}
$$

There is a common decoder for which the sum of the unhalved source and benchmark trace errors is at most $E(a,\Gamma)$. If $\eta>0$, $\Delta>0$, $\|\rho-Y\|_1^2>(6+\eta)\Delta$, and

$$
E(a,\Gamma)<\bigl(\sqrt{6+\eta}-\sqrt{6+\eta/2}\bigr)\sqrt\Delta,
\tag{403.2}
$$

then $\Delta_T>0$ and the true recomputed score satisfies

$$
\frac{\|\rho'-Y_1\|_1^2}{\Delta_T}>6+\eta/2.
\tag{403.3}
$$

Use the endpoint decoders of Corollary 402.1 when a parameter is zero. For fixed $\eta$, along $\Delta\to0$ it suffices that

$$
a=o(\Delta),\qquad a^4\Gamma=o(\Delta^5).
\tag{403.4}
$$

Proof. The source unhalved trace error is at most $2\sqrt{a/r}$ by (401.1) and the fidelity–trace inequality; the benchmark trace error is at most $Kr^2\sqrt\Gamma$. Below the cap their sum is $(2+K)a^{2/5}\Gamma^{1/10}$. At the cap the source term is $4\sqrt a$, and $a/\Gamma\ge4^{-5}$ gives $\sqrt\Gamma/16\le a^{2/5}\Gamma^{1/10}$. This proves (403.1). The endpoint source error at $\Gamma=0$ is at most $2\sqrt a$, while both errors vanish at $a=0$.

Contraction through this one map and the triangle inequality give

$$
\|\rho'-Y_1\|_1\ge\|\rho-Y\|_1-E(a,\Gamma)
>\sqrt{6+\eta/2}\sqrt\Delta.
\tag{403.5}
$$

If $\Delta_T=0$, the ordinary equality theorem for the actual retained partial trace gives $\rho'=Y_1$, a contradiction. Divide the squared inequality by $0<\Delta_T\le\Delta$. The tenth power of the mixed error divided by $\sqrt\Delta$ is proportional to $a^4\Gamma/\Delta^5$, proving (403.4). This is a certificate for a specified compressor, with its actual output benchmark and true denominator. It constructs neither a uniform finite output dimension nor a strict above-six input. $\square$

## 404. An explicit sharp benchmark witness at a small modular window

**Theorem 404.1 (fixed encoder, true entropy and matching short-window order).** There is one fixed environmental CPTP map $T:\mathbb C^7\to\mathbb C^4$, a retained qubit, and supported physical pairs such that, jointly as $x,r\downarrow0$ with $0<r\le1/4$,

$$
\begin{aligned}
a&=0,&\Delta_T=\Delta&\sim\frac23x^2,&
\Gamma&\sim\frac{2-\sqrt3}{6}x^4,\\
d_{\rm B}^2(Y,\mathcal R^{(h)}(Y_1))
&\sim\frac{\omega^2}{12\pi^2}x^2r^2,&
\omega&=\frac{\log3}{2}.&&
\end{aligned}
\tag{404.1}
$$

The unhalved trace error is also of order $x^2r^2$, hence of order $r^2\sqrt\Gamma$. The simultaneous faithful version in §407 has the same asymptotics. Consequently the order $r^2\sqrt\Gamma$ in Theorem 401.1 is sharp for this specified truncated average, including fully faithful states with uniformly faithful retained reference.

Proof. Put $\epsilon=x^2$, $0<x<1/4$. The environment is $B\oplus F_+\oplus F_-$, with $\dim B=1$ and each $F_s$ a three-dimensional port. Pinch these sectors, keep $B$, and identify and add $F_+,F_-$ into one three-dimensional $F$. The three sector partial isometries have initial projections summing to the identity, so this defines a fixed environmental CPTP map into $B\oplus F$.

For retained basis $e_0,e_1$ set $P=e_0e_0^\dagger$ and define the isometry $J:F\to F\otimes R$ by $Jf_j=f_j\otimes v_j$, where

$$
v_0=e_1,\qquad v_1=xe_0+\sqrt{1-\epsilon}\,e_1,\qquad
v_2=-xe_0+\sqrt{1-\epsilon}\,e_1.
\tag{404.2}
$$

Let $X$ exchange $f_0,f_1$ on their plane and put

$$
A_s=\frac{I_2+sX/2}{3}\oplus[1/3],\qquad s=\pm1,\qquad
A=\frac{A_++A_-}{2}=I_3/3.
\tag{404.3}
$$

Each $A_s$ is a faithful density, with active eigenvalues $1/2,1/6$. The input reference blocks and source are

$$
\sigma_B=P/2,\qquad \sigma_s=JA_sJ^\dagger/4,\qquad
\rho_B=P,\quad\rho_s=0.
\tag{404.4}
$$

The encoded reference blocks are $P/2$ and $JAJ^\dagger/2$, and the encoded source is still $P$ on $B$. Their true joint divergences are both $\log2$. Cancellation of the opposite transverse rays gives the exact retained reference and entropy loss

$$
Q=\operatorname{diag}(q,1-q),\quad q=\frac12+\frac{\epsilon}{3},\quad
D(P\Vert Q)=-\log q,\quad
\Delta_T=\Delta=\log(2q)=\log(1+2x^2/3).
\tag{404.5}
$$

Thus these are the physical entropies, not a formal loss assigned to an auxiliary likelihood. The actual $L=P/q$ has compression $J^\dagger(I_F\otimes L)J=\operatorname{diag}(0,b,b)$, where $b=\epsilon/q$. In active input sector $s$, the ordinary benchmark is the rank-one matrix

$$
\frac b4\,|\sqrt{A_s}f_1\rangle\langle\sqrt{A_s}f_1|,
\qquad m=b/12
\tag{404.6}
$$

of trace $m$; its normalized vector $\psi_s$ has squared eigenbasis coordinates $3/4,1/4$, ordering the eigenvalues as $1/2,1/6$. The bright and inactive benchmark blocks are fixed by every rotation. The scalar pooled $A$ makes $\mathcal R_t(Y_1)$ in the active block equal to its original benchmark conjugated by $A_s^{it/2}$, with the same trace $m$. The relative frequency is $\omega=(\log3)/2$.

In the $X$ eigenbasis, the active likelihood off-diagonal has modulus $b/2$. The pooled and input active geometric-mean coefficients are $1/3$ and $\sqrt3/6$. Pairing both benchmark terms with the actual $L$ gives exactly

$$
\Gamma=\frac{b^2(2-\sqrt3)}{24}.
\tag{404.7}
$$

Indeed the output active coefficient, with its reference weight $1/2$, is $1/6$, whereas the sum of the two input coefficients, each with weight $1/4$, is $\sqrt3/12$. Their difference times $2(b/2)^2$ gives (404.7). Diagonal, bright and inactive terms cancel.

The short-window active average attenuates the eigenbasis off-diagonal by

$$
k_r=\frac12\int_{-1}^1\cos\left(\frac{2\omega}{\pi}\operatorname{artanh}(ru)\right)du,
\qquad
1-k_r=\frac{2\omega^2}{3\pi^2}r^2+O(r^4).
\tag{404.8}
$$

Taylor's remainder is uniform for $|u|\le1$, $r\le1/4$. The normalized mass in the complement of $\psi_s$ is $p_r=\frac38(1-k_r)$, so the total leakage is $\ell=2mp_r$. Direct-sum root fidelity and the unchanged block weights give

$$
\begin{aligned}
d_{\rm B}^2(Y,\mathcal R^{(h)}(Y_1))&=4m(1-\sqrt{1-p_r})\sim\ell
\sim\frac{\omega^2}{12\pi^2}x^2r^2,\\
\|Y-\mathcal R^{(h)}(Y_1)\|_1&=\sqrt3\,m(1-k_r)\asymp x^2r^2.
\end{aligned}
\tag{404.9}
$$

The trace identity follows by diagonalizing the active off-diagonal difference. Alternatively the projection onto the two $\psi_s$ complements gives the trace lower order directly. Equations (404.5), (404.7) and (404.9) prove all supported assertions. $\square$

## 405. Exact optimal testing limit for independent short-window averaging

**Theorem 405.1 (full product half-trace limit).** For the witness of §404, let $x,r\downarrow0$ jointly and let integers $N$ satisfy $N\Delta r^2\to\lambda\in(0,\infty)$. Define

$$
A^2=\frac{3\omega^2\lambda}{8\pi^2}.
\tag{405.1}
$$

Then the actual benchmark states obey

$$
d_1\bigl(Y^{\otimes N},\mathcal A_{N,h}(Y_1^{\otimes N})\bigr)
\longrightarrow1-e^{-A^2/3}.
\tag{405.2}
$$

This is the optimal collective binary discrimination distance, not merely a lower bound from one POVM. The equal-prior minimum error therefore tends to $e^{-A^2/3}/2$.

Proof. In the basis $\psi_s,\psi_s^\perp$, the normalized averaged active state has diagonal $(1-p_r,p_r)$ and off-diagonal $c_r=O(r^2)$. Compare it with its pinching in this basis. If a qubit density has diagonal $(1-p,p)$ and off-diagonal $c$, its squared root fidelity with this pinching is exactly

$$
1-2d+2d\sqrt{1-|c|^2/d},\qquad d=p(1-p),
\tag{405.3}
$$

with endpoints interpreted continuously. Since $\sqrt{1-z}\ge1-z$ on $[0,1]$, this is at least $1-2|c|^2$. Its Bures square from the pinching is consequently $O(r^4)$. The full one-copy cost, with active weights $m=O(x^2)$, is $O(x^2r^4)$. Tensorization gives a half-trace perturbation tending to zero because $Nx^2r^4\to0$.

The pinched comparison commutes with the original benchmark. Under the original state the two active complement indicators are always zero. On its support every original product probability dominates its decoded counterpart, which has an additional factor $1-p_r$ at each active site. The common probability overlap is exactly $(1-\ell)^N$, so the full half-trace distance is $1-(1-\ell)^N$. Reading whether any active complement occurred attains it. Finally

$$
N\ell\longrightarrow\frac{\omega^2\lambda}{8\pi^2}=A^2/3
\tag{405.4}
$$

by (404.5) and (404.9). The vanishing pinching perturbation proves the actual optimum (405.2), including the physical lifted POVMs. Section 407 transfers this limit to faithful states. $\square$

## 406. The distinct optimal collective limit when all copies share one time

**Theorem 406.1 (coherent shared-time limit and strict readout gap).** In precisely the same joint regime and physical family as Theorem 405.1,

$$
d_1\bigl(Y^{\otimes N},\mathcal B_{N,h}(Y_1^{\otimes N})\bigr)
\longrightarrow d_1(P_0,M_A),\qquad
M_A=\frac12\int_{-1}^1|iAu\rangle\langle iAu|du.
\tag{406.1}
$$

Here $P_0=|0\rangle\langle0|$ is the vacuum on $\ell^2(\mathbb N_0)$ and the $k$-th coefficient of $|z\rangle$ is $e^{-|z|^2/2}z^k/\sqrt{k!}$. Thus the equal-prior optimal error tends to $(1-d_1(P_0,M_A))/2$. For every $A>0$ the distance in (406.1) is strictly greater than the value attained by the no-excitation measurement,

$$
1-\frac12\int_{-1}^1e^{-A^2u^2}du.
\tag{406.2}
$$

As $A\downarrow0$, after the fixed-$\lambda$ collective limit,

$$
d_1(P_0,M_A)=\frac{1+\sqrt3}{6}A^2+O(A^4),\qquad
1-e^{-A^2/3}=\frac{A^2}{3}+O(A^4).
\tag{406.3}
$$

In particular shared-time error exceeds independent-average error for all sufficiently small positive $\lambda$. No ordering of these two full optima at every $\lambda$ is asserted.

Proof. Measure the orthogonal benchmark sectors: bright, the two active planes, and the inactive ports. The states are block diagonal, so retaining the conditional quantum states loses no information. The flag sequence has exactly the same product law under the original benchmark and every fixed-time rotated benchmark. Let $n_s$ count active sector $s$. Its probability per copy is $m$, and $m/\Delta\to1/4$. Hence

$$
n_s r^2\longrightarrow\lambda/4\quad\hbox{in probability},\qquad
\operatorname{Var}(n_s r^2)\le Nm r^4\longrightarrow0.
\tag{406.4}
$$

On the active plane put $G_s=\frac12\log A_s$ and

$$
v=\operatorname{Var}_{\psi_s}(G_s)=\frac{3\omega^2}{16},\qquad
\chi_s=(G_s-\langle G_s\rangle)\psi_s/\sqrt v.
\tag{406.5}
$$

Choose a global phase so that $e^{itG_s}\psi_s=a_s(t)\psi_s+b_s(t)\chi_s$ has $a_s(t)$ real positive near zero. The two fixed finite matrices give uniform local expansions

$$
a_s(t)=1-vt^2/2+O(t^3),\qquad
b_s(t)=i\sqrt v\,t+O(t^2).
\tag{406.6}
$$

For each flag string, embed the active symmetric tensor space isometrically into $\ell^2(\mathbb N_0)$ by its $k$-excitation basis relative to $\psi_s,\chi_s$. The original vector is the vacuum; the rotated $n_s$-copy vector has coefficients

$$
\sqrt{\binom{n_s}{k}}\,a_s(t)^{n_s-k}b_s(t)^k,
\qquad t=\frac2\pi\operatorname{artanh}(ru).
\tag{406.7}
$$

Along any count sequence with $n_s r^2\to\lambda/4$, uniformly for $|u|\le1$,

$$
\sqrt{n_s}\,b_s(t)\to i\sqrt{v\lambda}\,u/\pi,\qquad
n_s\log a_s(t)\to-v\lambda u^2/(2\pi^2).
\tag{406.8}
$$

Thus each fixed coefficient converges to that of $|i\sqrt{v\lambda}\,u/\pi\rangle$. The squared norm in excitations above $k$ is at most $n_s|b_s(t)|^2/(k+1)$ by the binomial mean bound, uniformly in $u$. The limiting coherent vector has the same bounded-mean tail bound. First truncate and then increase $k$ to obtain uniform norm convergence, hence trace-norm convergence of projectors and of their shared-time mixtures.

There are two active modes with the same limiting amplitude. Their joint coherent family is isometrically equivalent to one mode $|iAu\rangle$, since $A^2=2v\lambda/\pi^2$. Explicitly, within total excitation $k$, the normalized coefficient vector has entries $\sqrt{\binom{k}{j}}2^{-k/2}$; these vectors are orthonormal across $k$ and preserve the vacuum. Identical inactive conditional states contribute zero distance.

For a direct sum with identical flag probabilities, half trace distance is the expectation of conditional half trace distances. Equation (406.4) suffices to pass to expectations: every subsequence admits a further subsequence with both scaled counts converging almost surely; the conditional limit just proved and bounded convergence apply there. This proves (406.1) for the full collective optimum. The flag and symmetric-space isometries also lift the finite approximations of limiting tests to physical POVMs.

The no-excitation measurement has value (406.2), but

$$
\langle0|M_A|2\rangle
=-\frac{A^2}{\sqrt2}\,\frac12\int_{-1}^1u^2e^{-A^2u^2}du\ne0
\quad(A>0).
\tag{406.9}
$$

A projection attaining the trace distance of a Hermitian contrast must commute with that contrast: equality in the positive and negative Jordan trace bounds forces it to be the identity on the positive support and zero on the negative support. The vacuum projection does not commute with $P_0-M_A$ by (406.9), proving its strict suboptimality.

Finally the coherent density Taylor series converges absolutely in trace norm for $|A|\le1$. Odd terms vanish on symmetric integration, and the terms of total degree at least four have trace norm $O(A^4)$. Therefore

$$
P_0-M_A=\frac{A^2}{3}\left[P_0-P_1+
\frac{|0\rangle\langle2|+|2\rangle\langle0|}{\sqrt2}\right]+O_1(A^4).
\tag{406.10}
$$

The $(0,2)$ block of the bracket has eigenvalues $(1\pm\sqrt3)/2$, and its remaining nonzero eigenvalue is $-1$ on $|1\rangle$. Taking half the trace norm gives (406.3). Strict Jensen instead gives (406.2) strictly below $1-e^{-A^2/3}$; this lower readout value does not describe the shared-time optimum. $\square$

## 407. Simultaneously faithful states, exact discarded entropy and stable limits

**Theorem 407.1 (faithful physical realization on every joint path).** Theorems 404.1, 405.1 and 406.1 hold for faithful sources and references on the same full input and output carriers, using their actual marginals, entropy losses, likelihoods and benchmarks. Their retained references have a uniform positive floor. The ordinary decoder still recovers source and benchmark exactly; the nonzero errors are errors of the specified truncated averages.

Proof. For $0<x<1/4$, $0<r\le1/4$ put $\delta=x^{12}r^8$. Choose $J^\perp f_j=f_j\otimes v_j^\perp$ with a unit retained complement at each port. Define the faithful reference by

$$
\begin{aligned}
C_B&=(1-\delta)P+\delta(I-P),&\sigma_{\delta,B}&=C_B/2,\\
\sigma_{\delta,s}&=\frac14\left[(1-\delta)JA_sJ^\dagger+
\delta J^\perp A_s(J^\perp)^\dagger\right],&
\rho_\delta&=(1-\delta)\rho+\delta\sigma_\delta.
\end{aligned}
\tag{407.1}
$$

Each reference eigenvalue on its full carrier is at least $c\delta$ for fixed $c>0$, and $\rho_\delta\ge\delta\sigma_\delta>0$. Pooling gives the same two orthogonal $J,J^\perp$ port supports with scalar $A=I_3/3$ in each. The retained reference and source are exactly

$$
\begin{aligned}
Q_\delta&=\operatorname{diag}(q_\delta,1-q_\delta),&
q_\delta&=\frac12+(1-2\delta)x^2/3,\\
P_\delta&=(1-\delta)P+\delta Q_\delta
=\operatorname{diag}(p_\delta,1-p_\delta),&
p_\delta&=1-\delta+\delta q_\delta.
\end{aligned}
\tag{407.2}
$$

In particular the reference floor is uniform. For completeness, all true entropies here are concrete. Set $\alpha=(1-\delta)(1+\delta/2)$, $\zeta=\delta^2/2$. The source bright eigenvalues are $\alpha,\zeta$; every rare source block is $\delta$ times its reference block. Therefore both input and encoded joint divergences equal

$$
J_\delta=\alpha\log(2+\delta)+(\zeta+\delta/2)\log\delta.
\tag{407.3}
$$

The encoder is identical on $B$ and pools proportional rare blocks with the same proportionality, so this equality is exact. With the actual retained divergence

$$
d_\delta=p_\delta\log\frac{p_\delta}{q_\delta}
+(1-p_\delta)\log\frac{1-p_\delta}{1-q_\delta},
\qquad
\Delta_\delta=\Delta_{T,\delta}=J_\delta-d_\delta,
\tag{407.4}
$$

we have $a_\delta=0$ exactly and $\Delta_\delta=\log(2q)+O(\delta|\log\delta|)\sim2x^2/3$. No rank-deficient-reference entropy is used to claim this faithful equality.

We next compare the actual benchmarks and decoded benchmarks with §404. Before mixing the source, changing $Q$ to $Q_\delta$ changes $L$ by $O(\delta)$, since $Q$ has a uniform floor. On the principal $J$ support the reference powers differ by scalar $(1-\delta)$ factors whose modular phases cancel in the decoder; the remaining matrices differ by $O(\delta)$ uniformly in $t$. Complement blocks and cross blocks have trace norm $O(\sqrt\delta)$ by the outer reference square roots. The bright decoder is the identity, and its benchmark has the same perturbation bound. These bounds apply before averaging, so they apply to both product rules. They imply a Gram perturbation $O(\sqrt\delta)=o(x^4)$.

Mixing the source makes the actual likelihood $(1-\delta)L_\delta+\delta I$, where $L_\delta$ denotes the likelihood before mixing but with the new reference. Since the Gram quadratic form annihilates $I$, its defect is multiplied by $(1-\delta)^2$. Benchmarks and recovered benchmarks change by $O(\delta)$ because every rotation fixes $\sigma'_\delta$ to $\sigma_\delta$. Thus the faithful Gram coefficient in (404.1) persists.

Triangle inequalities for the Bures metric and $d_{\rm B}^2\le\|\cdot\|_1$ show that the two-state Bures distance changes by $O(\delta^{1/4})=O(x^3r^2)=o(xr)$. The squared coefficient in (404.9) therefore persists. The trace perturbation is $O(\sqrt\delta)=O(x^6r^4)=o(x^2r^2)$, preserving its matching order too.

At bounded $N\Delta_\delta r^2$, tensor telescoping gives the uniform error

$$
O(N\sqrt\delta)=O(x^4r^2)\longrightarrow0.
\tag{407.5}
$$

For the shared-time rule apply this bound at each $t$ before integration. Hence the full optimal half-trace limits (405.2) and (406.1), as well as their attaining physical tests and the strict readout gap, persist for the faithful states with their true loss scale. Ordinary recovery is exact on the bright block and on proportional rare source blocks; §393 gives its exact benchmark recovery for these actual data. The family establishes sharpness of the specified averaged decoder, not an obstruction to every possible common decoder. $\square$

## 408. Attribution, review status and the precise remaining limits

The two research inputs were read in the prescribed order. Their persistent paths and exact SHA-256 identities are:

- `/Users/macstudio/omega/research/crossdomain-open-anchor-01a1da1d/petz-optimized-rotated-benchmark-20261205/truncated-decoder.txt`: `006ac81fb11246f6ff8dbfcda8ac8e4bbe797c244bdf4864bd33285fab904721`.
- `/Users/macstudio/omega/research/crossdomain-open-anchor-01a1da1d/petz-short-window-sharpness-20261205/rank-one-window.txt`: `4252f809c08664407a3fd02e8d68a4153b0ec9463c2651a40745b4188baafdfa`.

Attribution is repo-derived: the first supplies the short-window estimates, optimized reverse budget and score interpolation; the second supplies the seven-to-four physical witness, sharp order, collective limits and faithful perturbation. The present implementation gives connected statement/proof boundaries and makes the faithful entropies (407.3)–(407.4), exact priors and applicability restrictions explicit. Existing authorship and source licenses are preserved. The intake Theory revision is `7570876522c836c382d6c64d5535ad0ecae9ed10`. No new external priority claim is made.

The inherited analytic input is the supported strip and amplitude identity of §§392–393, especially Theorem 393.1; the external recovery input used for truncation is specifically Junge, Renner, Sutter, Wilde and Winter, *Universal recovery maps and approximate sufficiency of quantum relative entropy*, [arXiv:1509.07127v3, Eq. (17)](https://arxiv.org/abs/1509.07127v3). It bounds the integral of the logarithmic source fidelity, not merely the fidelity of its full average. The benchmark Taylor cancellation and witness calculations are supplied here, not attributed to that paper.

The sharp collective regime in §§405–407 is $N\Delta r^2\to\lambda>0$ with $r\to0$; it is distinct from the bounded physical window $N\Delta=O(1)$ of Corollary 402.1. The independent decoder has the exact limit (405.2); the shared-time decoder has the different full optimum (406.1), whose no-excitation projection is strictly suboptimal. Neither result is a lower bound against optimized common channels, since $a=0$ and the ordinary decoder is exact on both labels. No reverse cancellation is transferred to the raw forward encoder without its own applicable forward estimate.

All new claims remain ordinary mathematical statements, with proof independently under review. This intake asserts no review approval, numerical certification, Lean/kernel verification, frozen coverage or official formal acceptance. The ledger retains new claims as outstanding. Constructing uniformly bounded-output compressors for every strict input, producing a true strict above-six seed, and resolving unrestricted $C(2)=6$ remain open. The user owns scope, the parent owns publication, and this worker implements the append and local scoped ingestion only.

## 追加锚（本行以下为增补区）

## 409. Audited source sharpness with the actual discarded entropy

This appendix adds the source obstruction missing from §§400–408 and then phase-matches it to the benchmark witness of §404. Sections 410–413 prove a separation between two specified classes of common physical reverse channels. They do not change the exact testing limits or any earlier text. All notation, supported powers and CPTP completions are those of Definitions 391.1 and 400.1; in particular the error called sharp below is the squared Bures distance $d_{\rm B}^2=2(1-f)$, and $d_1$ denotes half trace distance.

**Theorem 409.1 (source-side order $1/r$ under true loss).** Fix $0<\kappa<1/2$. There are physical environmental pooling channels, supported sources and references with identical faithful retained-qubit marginal, and $h_m=1/m$, $r_m=\tanh(\pi/(2m))$, for which the actual discarded entropy $a_m=\Theta(m^{-1})$ and

$$
d_{\rm B}^2(\rho_m,\mathcal R^{(h_m)}(\rho'_m))
=\Theta(a_m/r_m)=\Theta(1).
\tag{409.1}
$$

The lower bound holds for every probability mixture of the actual rotations supported in $[-1/m,1/m]$. Fully faithful versions exist. With an additional retained environmental spectator of active mass $w_m=m^{-2}$, their true losses and errors satisfy

$$
\widetilde\Delta_m\sim m^{-1},\qquad
\widetilde a_m=\Theta(m^{-3})=o(\widetilde\Delta_m),\qquad
d_{\rm B}^2(\widetilde\rho_m,
\mathcal R^{(h_m)}(\widetilde\rho'_m))
=\Theta(m^{-2})=\Theta(\widetilde a_m/r_m).
\tag{409.2}
$$

Both ordinary benchmarks are the actual references and are returned exactly by every rotation. This is order sharpness for the indicated window family; it asserts neither an optimal numerical constant nor a lower bound against arbitrary reverse channels.

Proof. On an $m$-dimensional port put

$$
s_j=e^{-2j}/Z_m,\quad S=\operatorname{diag}(s_j),\quad
u_j=m^{-1/2},\quad v_j=\sqrt{s_j},\quad U=uu^\dagger,\quad
B=\frac\kappa m vv^\dagger,\quad A=S-B.
\tag{409.3}
$$

The environment is $F_A\oplus F_B$. Its two Kraus operators identify the two copies of $F$, so $T(Z)=Z_{AA}+Z_{BB}$ and $T$ is CPTP. Tensor with the identity on the retained qubit. For a fixed faithful qubit density $\vartheta$ take $\sigma=(A\oplus B)\otimes\vartheta$ and $\rho=(U\oplus0)\otimes\vartheta$. Their images are $S\otimes\vartheta$ and $U\otimes\vartheta$ and $P=Q=\vartheta$. Since

$$
S^{-1/2}BS^{-1/2}=\kappa P_{\boldsymbol 1},\qquad
A=S^{1/2}(I-\kappa P_{\boldsymbol 1})S^{1/2}>0,
$$

the source entropy is finite on its actual support. Direct evaluation, with no changed reference, gives

$$
\begin{aligned}
D(\rho\Vert\sigma)&=-\langle u,\log A\,u\rangle,\\
D(\rho'\Vert\sigma')&=-\langle u,\log S\,u\rangle
=(m-1)+\log Z_m,\\
a_m&=\frac\kappa m\int_0^\infty
\frac{|\langle u,(S+yI)^{-1}v\rangle|^2}
{1-(\kappa/m)\langle v,(S+yI)^{-1}v\rangle}\,dy.
\end{aligned}
\tag{409.4}
$$

The last equality is the positive-resolvent formula for $\log S-\log A$ followed by the rank-one inverse identity. Its denominator is between $1-\kappa$ and $1$. Integrating each scalar resolvent product gives

$$
I_m=\frac1m\sum_{i,j=0}^{m-1}G(i-j)
=1+\frac2m\sum_{k=1}^{m-1}(m-k)\frac{k}{\sinh k},\qquad
G(z)=\frac z{\sinh z},\quad G(0)=1.
\tag{409.5}
$$

Thus $\kappa I_m/m\le a_m\le\kappa I_m/[m(1-\kappa)]$ and $1\le I_m\le1+2\sum_{k\ge1}k/\sinh k<\infty$.

The actual rotated reverse has output blocks

$$
\mathcal R_t(Z)_C=C^{(1+it)/2}S^{-(1+it)/2}
Z S^{-(1-it)/2}C^{(1-it)/2},\qquad C=A,B.
\tag{409.6}
$$

Summing block traces proves trace preservation, and $\mathcal R_t(S)=A\oplus B$. The retained $\vartheta$ factors cancel. The probability of the wrong flag is exactly

$$
p_m(t)=\frac\kappa{m^2}\left|\sum_{j=0}^{m-1}e^{ijt}\right|^2.
\tag{409.7}
$$

For $|t|\le1/m$, its real-part bound is $p_m(t)\ge\kappa\cos^2(1)$. The source has zero wrong-flag probability. Measurement monotonicity gives $d_1\ge p_m$ and $d_{\rm B}^2\ge2(1-\sqrt{1-p_m})\ge p_m$, also after any such time mixture. The upper bound $d_{\rm B}^2\le2$, together with $a_m/r_m=\Theta(1)$, proves (409.1). For the normalized logistic window the exact flag probability has the limit

$$
\overline p_m\longrightarrow\frac\kappa2\int_{-1}^1
\left[\frac{\sin(w/2)}{w/2}\right]^2dw>0.
\tag{409.8}
$$

Indeed, after $t=w/m$, the density $\beta(w/m)/(mr_m)$ tends uniformly to $1/2$, and the normalized Dirichlet sum tends uniformly to $\int_0^1e^{ixw}dx$.

For faithfulness set $\alpha=\operatorname{Tr}B=\kappa/m$,
$B_\eta=(1-\eta)B+\eta\alpha S$, $A_\eta=S-B_\eta$, and
$\rho_\eta=(1-\eta)(U\oplus0)+\eta(A_\eta\oplus B_\eta)$, with the same qubit factor. Both reference blocks and source are positive. At fixed $m$, the $B$-block contribution to the actual joint entropy is exactly $\eta\alpha\log\eta$; the $A$ block and encoded entropy converge by matrix-entropy continuity and positivity of $A,S$. Hence one may choose $\eta_m>0$ with entropy errors $o(m^{-1})$ and $o(1)$ as required. There is no uniform logarithm estimate at the singular $B$ endpoint. The wrong-flag probability for the old pure input and new reference is exactly $(1-\eta)p_m(t)+\eta\alpha$, uniformly in all real $t$. Mixing the source leaves flag contrast $(1-\eta)[(1-\eta)\overline p_m+\eta\alpha]$. Its classical Bures lower bound remains positive, while benchmark recovery remains exact.

Finally take equally weighted direct sums of this faithful active pair, of mass $w_m$, with an identical source/reference spectator of mass $1-w_m$, and retain the outer flag in $T$. Relative entropy and squared Bures error scale exactly by $w_m$; half trace distance does also. The true input loss is
$\widetilde\Delta_m=w_m[(m-1)+\log Z_m+a_m+o(1)]\sim m^{-1}$, and the encoded loss differs by precisely $\widetilde a_m=w_m a_{m,\eta_m}$. This proves (409.2). At $N_m\widetilde\Delta_m\to\lambda>0$, $N_m\widetilde a_m/r_m\to0$; the dilution itself gives no macroscopic reverse obstruction in that bounded true-loss window. $\square$

## 410. Phase-matched sectors and the rotational-family sharpness theorem

**Theorem 410.1 (one faithful pair against every global-time law).** For every sufficiently large integer $m$ there is a finite physical pair $\rho_m,\sigma_m>0$, an environmental CPTP map $\Phi_m=T_m\otimes\mathrm{id}_R$, and uniformly faithful qubit reference $Q_m$, with the actual objects of (400.1), such that

$$
a_m=\Theta(m^{-4}),\qquad
\Delta_m\sim\frac2{3m},\qquad
\Gamma_m\sim\frac{2-\sqrt3}{6m^2}.
\tag{410.1}
$$

Write $X_m=\Phi_m(\rho_m)$, and for any Borel probability measure $\nu$ on $\mathbb R$ let $\mathcal R_\nu=\int\mathcal R_t\,d\nu(t)$, using this pair's actual rotated maps. There are constants $0<c<C<\infty$, independent of $m$ and $\nu$, such that

$$
c m^{-3}\le
\inf_{\nu\in\mathcal P(\mathbb R)}
\max\{d_{\rm B}^2(\rho_m,\mathcal R_\nu(X_m)),
       d_{\rm B}^2(Y_m,\mathcal R_\nu(Y_{1,m}))\}
\le C m^{-3}
=\Theta(a_m^{2/3}\Gamma_m^{1/6}).
\tag{410.2}
$$

The infimum permits full knowledge of the physical pair, but one law must act on both hypotheses. The same faithful sequence, chosen independently of any time law or copy number, also has the collective property of Theorem 411.1 and the better common channel of Theorem 413.1. The dimensions may grow with $m$.

Proof, construction before faithful rounding. Put $\epsilon=1/m$, $x=\sqrt\epsilon$, $\omega=(\log3)/2$, and $b_m=\epsilon/m^2=m^{-3}$. Use the supported benchmark sector of (404.2)–(404.4), denoted by a superscript $\mathrm b$. Thus its source is $P=|e_0\rangle\langle e_0|$ on the retained bright environmental block; its two rare reference blocks are $JA_sJ^\dagger/4$, with $A_s=(I_2+sX/2)/3\oplus[1/3]$ and retained rays
$e_1,xe_0+\sqrt{1-\epsilon}e_1,-xe_0+\sqrt{1-\epsilon}e_1$.
The encoder keeps the bright block and pools the rare blocks. Its actual qubit reference is $Q=\operatorname{diag}(q,1-q)$, $q=1/2+\epsilon/3$. Both joint divergences are $\log2$, its discarded entropy is zero, and its true retained loss is $\log(2q)$.

On a separate source sector $\mathrm s$ use (409.3), now with the phase-matched spectrum

$$
s_j=e^{-2\omega j}/Z_{m,\omega},\quad
S=\operatorname{diag}(s_j),\quad U=uu^\dagger,\quad
B=(\kappa/m)vv^\dagger,\quad A=S-B,
\qquad
\rho^{\mathrm s}=(U\oplus0)\otimes P,\quad
\sigma^{\mathrm s}=(A\oplus B)\otimes Q.
\tag{410.3}
$$

Pool its two flags as in §409. Its retained marginals are exactly the same $P,Q$ as those of the benchmark sector. Let $a^{\mathrm s}$ be its actual discarded entropy. Repeating (409.4)–(409.5) with $G(\omega(i-j))$ gives

$$
\frac\kappa m\le a^{\mathrm s}\le
\frac{\kappa C_\omega}{m(1-\kappa)},\qquad
C_\omega=1+2\sum_{k\ge1}\frac{\omega k}{\sinh(\omega k)}<\infty,
\qquad
\Delta^{\mathrm s}=\omega(m-1)+\log Z_{m,\omega}+a^{\mathrm s}.
\tag{410.4}
$$

The qubit divergence cancels in this true retained loss. Form the equal-mass direct sums

$$
\rho=(1-b_m)\rho^{\mathrm b}\oplus b_m\rho^{\mathrm s},\qquad
\sigma=(1-b_m)\sigma^{\mathrm b}\oplus b_m\sigma^{\mathrm s},
\tag{410.5}
$$

and have the environmental encoder retain this outer label. This is one physical channel, not a choice depending on the unknown hypothesis. Both sectors have the same retained marginals, so the global likelihood is the same $L=P/q$ on each. All block masses cancel in the Petz factors. The actual ordinary and recomputed benchmarks are

$$
\begin{aligned}
Y&=(1-b_m)Y^{\mathrm b}\oplus b_m[(A\oplus B)\otimes P],\\
Y_1&=(1-b_m)Y_1^{\mathrm b}\oplus b_m[S\otimes P],\\
a&=b_m a^{\mathrm s},\\
\Delta&=(1-b_m)\log(2q)+b_m\Delta^{\mathrm s},\\
\Gamma&=(1-b_m)\frac{(2-\sqrt3)(\epsilon/q)^2}{24}.
\end{aligned}
\tag{410.6}
$$

In particular the source-sector benchmark is exact under every rotation and contributes zero Gram defect. Equations (410.4)–(410.6) prove the three scales before rounding. Section 411 proves the lower bounds, §412 proves them for a single faithful sequence with the actual recomputed objects, and §401 with $h=1/m$ gives the upper bound: $r=\Theta(m^{-1})$, $a/r=O(m^{-3})$ and $Kr^2\sqrt\Gamma=O(m^{-3})$. This completes (410.2) after that rounding. $\square$

## 411. A pointwise obstruction and arbitrary correlated product rotations

**Theorem 411.1 (all collective time laws on the same pair).** Let $b_m=m^{-3}$. For the faithful sequence in Theorem 410.1 there are $c>0$ and $e_m=o(b_m)$ such that for every positive integer $N$ and every Borel probability law $\mu$ on $\mathbb R^N$, the common CPTP channel

$$
\mathcal M_{m,N,\mu}=\int_{\mathbb R^N}
\bigotimes_{i=1}^N\mathcal R_{t_i}\,d\mu(t_1,\ldots,t_N)
\tag{411.1}
$$

satisfies

$$
\begin{aligned}
\max\{&d_1(\rho_m^{\otimes N},\mathcal M_{m,N,\mu}(X_m^{\otimes N})),\\
&d_1(Y_m^{\otimes N},\mathcal M_{m,N,\mu}(Y_{1,m}^{\otimes N}))\}
\ \ge\ &\frac{1-e^{-cNb_m}}2-Ne_m.
\end{aligned}
\tag{411.2}
$$

Thus for every sequence $Nb_m\to\lambda\in(0,\infty)$ the infimum over all such laws has a positive lower limit. The law may depend on $m,N$ and the known physical pair, including arbitrarily correlated times, a single shared time, independent sampling, or deterministic unequal times. It is selected before the input hypothesis; it does not read the retained outer sector to choose a different rotation rule there.

Proof on the supported pair. There are fixed two-outcome physical tests: the wrong flag in the source sector, and the complements of the two original active benchmark lines in the benchmark sector. Their probabilities in their respective original labels are zero. Under $\mathcal R_t(X)$ and $\mathcal R_t(Y_1)$ they are respectively

$$
p_m(t)=b_m\frac\kappa{m^2}
\left|\sum_{j=0}^{m-1}e^{ij\omega t}\right|^2,
\qquad
q_m(t)=(1-b_m)\frac\epsilon{16q}(1-\cos(\omega t)).
\tag{411.3}
$$

The first is the actual squared norm in (409.6). For the second, each active benchmark block has mass $\epsilon/(12q)$ and eigenbasis probabilities $3/4,1/4$. Its modular relative phase is $\omega t$, so its probability outside the original line is $2(3/4)(1/4)(1-\cos(\omega t))$. Adding both block masses gives precisely (411.3).

Let $\theta=\operatorname{dist}(\omega t,2\pi\mathbb Z)\in[0,\pi]$. If $\theta\le1/m$, the real-part argument gives $p_m(t)\ge b_m\kappa\cos^2(1)$. If $\theta>1/m$, then $1-\cos\theta\ge2\theta^2/\pi^2$ and

$$
q_m(t)\ge\frac{(1-b_m)\epsilon}{8\pi^2q m^2}.
\qquad\text{Consequently}\qquad
p_m(t)+q_m(t)\ge c_*b_m\quad(t\in\mathbb R)
\tag{411.4}
$$

for a constant $c_*>0$ independent of $m,t$. The phase matching is essential: it includes every recurrence of either modular orbit, not only times near zero. Averaging (411.4) over any $\nu$ and using the zero false-alarm tests gives the one-copy squared Bures lower bound $c_*b_m/2$ in (410.2).

For a fixed time vector the no-hit probabilities for the two tests on $N$ copies are respectively $\prod_i(1-p_m(t_i))$ and $\prod_i(1-q_m(t_i))$. Their product is at most $e^{-c_*Nb_m}$. If $H_{\mathrm s},H_{\mathrm b}$ denote the two conditional hit probabilities, then

$$
H_{\mathrm s}+H_{\mathrm b}
\ge1-(1-H_{\mathrm s})(1-H_{\mathrm b})
\ge1-e^{-c_*Nb_m}.
\tag{411.5}
$$

This is pointwise in the entire time vector, so integration preserves it without any independence assumption on $\mu$. Taking the larger hit probability and using the physical tests proves (411.2) with $e_m=0$ for the supported pair. For the faithful pair §412 keeps the pointwise returned-probability sum at least $cb_m$ and makes each original one-copy false alarm at most $e_m=o(b_m)$. Original product false alarms are then at most $Ne_m$, proving (411.2) exactly as written. This argument bounds actual half trace distances; the support tests need not be optimal Helstrom tests. $\square$

## 412. One faithful rounding uniformly before all time integrations

**Lemma 412.1 (faithful joint quantifiers and actual entropy identities).** The supported construction of §410 admits a single choice of positive rounding parameters depending only on $m$, with all states faithful, preserving (410.1)–(410.2) and (411.2) simultaneously for every law. The encoder and the retained outer-sector label are unchanged. The discarded entropy of the benchmark sector remains exactly zero.

Proof. First use the reference replacement in (407.1) only on the benchmark sector, with $\delta_m=m^{-14}$, temporarily leaving its source pure. Its actual retained reference is
$Q_\delta=\operatorname{diag}(q_\delta,1-q_\delta)$ with
$q_\delta=1/2+(1-2\delta)\epsilon/3$. Use this very $Q_\delta$ as the qubit reference in (410.3). Thus the two outer sectors still have identical actual marginals; no independent conditional likelihood is substituted. The reference floor on the qubit is uniform.

On the principal $J$ support, scalar $(1-\delta)$ factors in the reference powers cancel their modular phases. On the complementary $J^\perp$ support the remaining cross terms are bounded by the outer square roots by $O(\sqrt\delta)$. All modular phase factors there have modulus one. The block computation in §407 therefore gives, before any integration, an $O(\sqrt\delta)$ trace-norm change in benchmark and decoded benchmark uniformly for every real $t$. The $O(\delta)$ change of $Q^{-1/2}$ has a uniform constant. Consequently the benchmark-sector Gram defect changes by $O(\sqrt\delta)=o(m^{-2})$, and its physical test probabilities change by the same uniform bound. The bright source is still recovered exactly at every time.

Next set $B_\eta=(1-\eta)B+\eta(\kappa/m)S$, $A_\eta=S-B_\eta$ in the source sector. These are positive and preserve $S$. For the old pure source its wrong-flag probability before outer weighting is exactly

$$
(1-\eta)\frac\kappa{m^2}\left|\sum_{j=0}^{m-1}e^{ij\omega t}\right|^2
+\eta\frac\kappa m.
\tag{412.1}
$$

The benchmark remains the environmental reference tensor $P$ and is exactly recovered for every $t$. Positivity of $A$ and $S$ gives continuity of the pure-source entropies at each fixed $m$. Choose $0<\eta_m\le m^{-2}$ small enough that $a^{\mathrm s}$ changes by $o(m^{-1})$ and $\Delta^{\mathrm s}$ by $o(1)$. Equation (412.1) is uniform over all times, including unbounded ones.

Finally mix the entire source, with a weight $\tau_m>0$, with the new faithful global reference:

$$
\widehat\rho=(1-\tau_m)\rho+\tau_m\sigma_{\delta,\eta},\qquad
\widehat P=(1-\tau_m)P+\tau_m Q_\delta,\qquad
\widehat L=(1-\tau_m)Q_\delta^{-1/2}PQ_\delta^{-1/2}+\tau_m I.
\tag{412.2}
$$

The reference is held fixed during this last mixing. Both sectors now have exactly the same $\widehat P,Q_\delta$, and all joint and encoded states are faithful. Because every actual rotation fixes that reference, source and benchmark outputs change by $O(\tau_m)$ uniformly in $t$; the actual benchmarks themselves are affine in the displayed likelihood. The Gram form annihilates $I$, so this mixing multiplies its defect exactly by $(1-\tau_m)^2$.

Here are explicit identities for the faithful entropies, to fix their meaning. Write $\tau=\tau_m$, $\delta=\delta_m$,
$\alpha=1-\tau+\tau(1-\delta)/2$, $\zeta=\tau\delta/2$, and let
$d=D(\widehat P\Vert Q_\delta)$ be the actual binary marginal divergence. In the benchmark sector the two joint divergences are exactly equal to

$$
J_{\mathrm b}
=\alpha\log\frac{2\alpha}{1-\delta}
 +(\zeta+\tau/2)\log\tau.
\tag{412.3}
$$

Indeed the bright source eigenvalues are $\alpha,\zeta$ against reference eigenvalues $(1-\delta)/2,\delta/2$, and each rare source block is $\tau$ times its reference. Pooling keeps this proportionality. This proves exact zero discarded entropy there even after both roundings.

For the source sector put

$$
\begin{aligned}
\Sigma_{\mathrm s}&=(A_\eta\oplus B_\eta)\otimes Q_\delta,&
\Sigma'_{\mathrm s}&=S\otimes Q_\delta,\\
\rho_{\mathrm s}&=(1-\tau)(U\oplus0)\otimes P+\tau\Sigma_{\mathrm s},&
X_{\mathrm s}&=(1-\tau)U\otimes P+\tau\Sigma'_{\mathrm s},\\
J_{\mathrm s}&=D(\rho_{\mathrm s}\Vert\Sigma_{\mathrm s}),&
J'_{\mathrm s}&=D(X_{\mathrm s}\Vert\Sigma'_{\mathrm s}).
\end{aligned}
\tag{412.4}
$$

The actual global identities are

$$
\begin{aligned}
\widehat\Delta&=(1-b_m)(J_{\mathrm b}-d)+b_m(J_{\mathrm s}-d),\\
\widehat\Delta_T&=(1-b_m)(J_{\mathrm b}-d)+b_m(J'_{\mathrm s}-d),\\
\widehat a&=b_m(J_{\mathrm s}-J'_{\mathrm s}),\\
\widehat Y^{\mathrm s}&=(A_\eta\oplus B_\eta)\otimes\widehat P,&
\widehat Y_1^{\mathrm s}&=S\otimes\widehat P,\\
\widehat\Gamma&=(1-b_m)(1-\tau)^2\Gamma_{\mathrm b,\delta,0}.
\end{aligned}
\tag{412.5}
$$

All expressions are evaluated at positive matrices. As $\tau\downarrow0$ at fixed $m,\eta,\delta$, finite-dimensional entropy continuity gives the supported-source limits, with no uniform bound on a kernel logarithm assumed. Choose $0<\tau_m\le m^{-8}$ sufficiently small that $J_{\mathrm s}-J'_{\mathrm s}$ retains $a^{\mathrm s}+o(m^{-1})$, $J_{\mathrm s}-d$ retains $\Delta^{\mathrm s}+o(1)$, and $J_{\mathrm b}-d=\log(2q)+o(m^{-1})$. Such simultaneous diagonal choices exist. This proves (410.1) with the actual faithful losses, since $b_m\Delta^{\mathrm s}=O(m^{-2})$.

The uniform returned-probability errors relative to (411.3) are $O(b_m\eta_m+\sqrt{\delta_m}+\tau_m)=o(b_m)$. Original false alarms are at most $e_m=O(\sqrt{\delta_m}+\tau_m)=o(b_m)$. Thus (411.4) persists with a smaller fixed $c>0$. For a one-copy time law at least one recovered test probability is at least $cb_m/2$, while its original probability is at most $e_m$. The classical squared Bures distance contains the term $(\sqrt{p_{\rm recovered}}-\sqrt{p_{\rm original}})^2$, which is bounded below by a fixed positive multiple of $b_m$. This proves the faithful one-copy lower bound; merely subtracting small trace errors from a squared Bures bound would not suffice. The collective hit proof gives (411.2), and $Ne_m\to0$ whenever $Nb_m$ stays bounded. The upper bound in (410.2) follows directly from Theorem 401.1 applied to the actual faithful data.

The parameter sequence is fixed in the order $\delta_m,\eta_m,\tau_m$ before $N,\nu,\mu$ are selected. In particular it is not a separate faithfulness approximation for each time law, nor an interchange of a pointwise continuity limit with an unbounded time integral. $\square$

## 413. A better common physical reverse controlled by the retained outer sector

**Theorem 413.1 (sector control beats all global-time mixtures at the stated scale).** For the same faithful encoder, reference and pair of Theorem 410.1, there is one common CPTP reverse channel $\mathcal C_m$ with

$$
\mathcal C_m(Y_{1,m})=Y_m,\qquad
 d_{\rm B}^2(\rho_m,\mathcal C_m(X_m))\le a_m.
\tag{413.1}
$$

Consequently its product channel has worst half-trace error at most $\min\{1,\sqrt{Na_m}\}$ on the two actual product hypotheses. This error tends to zero at every $Nb_m\to\lambda\in(0,\infty)$, where Theorem 411.1 gives a positive uniform lower bound for every correlated product-rotation law.

Proof. Read the retained outer environmental label, using the same operation for either hypothesis. In the benchmark sector use its ordinary map $\mathcal R_0^{\mathrm b}$. Its source is recovered exactly: the bright environmental block is kept identically and the rare source blocks are proportional to their reference with common factor $\tau_m$. Its actual ordinary benchmark is returned exactly as in §393. In the source sector use its full logistic average $\overline{\mathcal R}^{\mathrm s}$. Its actual benchmark is the product in (412.5), and every rotation returns it exactly. The imported source recovery bound (391.3) gives

$$
d_{\rm B}^2(\rho_{\mathrm s},
\overline{\mathcal R}^{\mathrm s}(X_{\mathrm s}))
\le2(1-e^{-(J_{\mathrm s}-J'_{\mathrm s})/2})
\le J_{\mathrm s}-J'_{\mathrm s}.
\tag{413.2}
$$

Pinching the outer label and applying these two CPTP branches defines a CPTP map on the whole output carrier, with the fixed completions of §391 where necessary. Its action does not use the unknown hypothesis. Root fidelity on equal-weight orthogonal direct sums is the weighted sum of sector root fidelities. Hence the global squared Bures error is $b_m$ times the source-sector error, at most $b_m(J_{\mathrm s}-J'_{\mathrm s})=a_m$, while its benchmark error is exactly zero. Fidelity multiplicativity and the usual trace-fidelity inequality give $d_1\le\sqrt{Na_m}$ on products. Since $a_m/b_m=\Theta(m^{-1})$, the asserted vanishing follows. $\square$

This channel uses information physically retained in the encoded environment. It is a common reverse for both labels, but it selects its time rule by that environmental sector. The family (411.1) uses one externally selected time vector on all sectors of each copy. The separation is between these specified channel classes on the same actual physical experiment.

## 414. Attribution, exact performance and the boundary of the separation

The source input for §409 is `/Users/macstudio/omega/research/crossdomain-open-anchor-01a1da1d/petz-short-window-sharpness-20261205/source-dirichlet-sharpness.txt`, SHA-256 `96eba457697d1164794318ebebcccdd79c2adf68f9b1fd878ecd46d1e8034927`. Its independent source-only review is `source-review/audit.txt` in the same directory, SHA-256 `296ab6917e7c158a1311dfe174e9e25cf77547011f3683a80c2e9fa035ad3fd8`. That audit approves the order $1/r$ for squared Bures source error under true discarded entropy in the specified window family, with the metric and decoder scope expressly restricted; it also supplies the faithful entropy and spectator checks. The exact limit (409.8) is a flag probability, not an asserted exact quantum Bures or half-trace error.

The phase-matched two-sector input for §§410–413 is `/Users/macstudio/omega/research/crossdomain-open-anchor-01a1da1d/petz-rotation-minimax-20261205/rotation-minimax.txt`, SHA-256 `298785561c8b855da7aa03a055dc9d67c2aec16373f0a27f5347715c55282207`. Attribution is repo-derived. The benchmark sector and its ordinary recovery come from §§404 and 407; the source sector uses the audited resolvent and Dirichlet construction with spectral spacing $2\omega$. This implementation makes the faithful entropy identities, quantifier order and classical Bures step explicit. The intake Theory revision is `2edc2748f41684eaa3a252a1f8747c70aeb41e59`. Existing authorship and source licenses are preserved. The external recovery input remains Junge, Renner, Sutter, Wilde and Winter, [arXiv:1509.07127v3](https://arxiv.org/abs/1509.07127v3), Eq. (17), Theorem 2.1 and Remark 2.2, with the exact convention stated in §391. The source-only audit is not an independent approval of the new combined rotational-family theorem.

Theorem 410.1 identifies the sharp asymptotic order of the worst one-copy squared Bures error minimized over all global modular-time probability laws. Theorem 411.1 supplies a uniform positive collective half-trace lower bound, and Theorem 413.1 supplies a vanishing upper bound for a different common physical channel. Equation (411.2) is not an exact minimax half-trace value or an optimal limiting constant. The full optimal half-trace limits already proved in §§405–407 concern their particular independent-window and shared-window decoders on the benchmark-only family; they remain distinct exact performance statements. No exact all-prior Helstrom limit for the new two-sector family is inferred from its flag tests.

Here $Nb_m\asymp1$ means $N\asymp m^3$ and $N\Delta_m\asymp m^2$, rather than the bounded physical-loss regime $N\Delta=O(1)$ in Corollary 402.1. In that bounded regime the rotational upper budget already vanishes for this family. The sharpness statement does not extend to all common CPTP reverse channels: (413.1) explicitly gives a better one. It neither weakens nor settles unrestricted $C(2)=6$, produces a strict above-six seed, nor proves uniformly bounded-output compression in the strict-excess class. New claims remain ordinary mathematical statements and outstanding ledger claims, without Lean/kernel verification, frozen coverage, official formal acceptance or any additional independent review claim. The user owns scope, the parent owns publication, and this worker owns the append and local ingestion implementation.

## 追加锚（本行以下为增补区）

## 415. Appendix: ordinary recovery with full-support spectral complexity

This appendix starts at Theory base `be9ae05dff94b60b8c1164fce18a68a376d709da`. It proves source bounds for the actual ordinary map, an interlacing physical lower family, and their consequences for actual recomputed benchmarks and decisions. All earlier bytes and records remain unchanged; §421 also gives a linked correction of earlier risk-inequality orientations. Sections 416–418 concern counts on the entire positive reference supports; §§419–420 instead use actual source mass outside selected log-spectral windows. Polynomial and binned phases are proof devices; the implemented reverse channel throughout is the original ordinary Petz map.

**Definition 415.1 (supported experiment and full spectral counts).** Let $\Phi:\mathcal B(H)\to\mathcal B(H')$ be any finite-dimensional CPTP map, and let $\rho,\sigma$ be densities with $\operatorname{supp}\rho\subseteq\operatorname{supp}\sigma$. Write

$$
\begin{aligned}
X&=\Phi(\rho),&\sigma'&=\Phi(\sigma),&
a&=D(\rho\Vert\sigma)-D(X\Vert\sigma'),\\
\Omega&=\{(\log s-\log r)/2:s\in\operatorname{spec}_{+}\sigma,
                         \ r\in\operatorname{spec}_{+}\sigma'\},\\
M&=|\Omega|,&D_{\rm freq}&=|\Omega-\Omega|\le M(M-1)+1.
\end{aligned}
\tag{415.1}
$$

Here $\operatorname{spec}_{+}$ lists distinct strictly positive eigenvalues, and all real differences, including negative and zero differences, are counted. No small positive eigenvalue is discarded. The references may be singular on their ambient carriers. The entropy $a$ is the actual discarded relative entropy of the displayed source, not a reference-spectrum proxy. It is finite and nonnegative. Use $f$, $d_{\rm B}^2=2(1-f)$, $d_1=\|\cdot\|_1/2$, $\beta$ and the supported $\mathcal R_t$ with its fixed CPTP completion exactly as in §391. In particular $\mathcal R_0$ is the actual ordinary Petz map for $(\sigma,\Phi)$.

**Lemma 415.2 (supported amplitudes and the true integrated input).** Choose Kraus operators $K_\ell$ for $\Phi$. Put $P_\sigma=\operatorname{supp}\sigma$, $Q_\sigma=\operatorname{supp}\sigma'$ and form the operator with Kraus-ancilla blocks

$$
\begin{aligned}
V_\ell&=\sqrt\sigma K_\ell^*\sigma'^{-1/2},&
A_{t,\ell}&=\sigma^{it/2}V_\ell\sigma'^{-it/2}\sqrt X,\\
V^*V&=Q_\sigma,&\|A_t\|_{\rm HS}^2&=1,&
\sum_\ell A_{t,\ell}A_{t,\ell}^*&=\mathcal R_t(X).
\end{aligned}
\tag{415.2}
$$

The blocks are regarded as a single operator into $H\otimes\mathbb C^{\#\ell}$, with the sum of their squared Hilbert–Schmidt norms. They have frequencies in $\Omega$. For $f_t=f(\rho,\mathcal R_t(X))$,

$$
\int_{\mathbb R}\beta(t)[-2\log f_t]dt\le a,
\qquad
\int\beta(t)d_{\rm B}^2(\rho,\mathcal R_t(X))dt\le a.
\tag{415.3}
$$

Proof. The identity $\sum_\ell\|(I-Q_\sigma)K_\ell\sqrt\sigma\|_{\rm HS}^2=0$ implies $K_\ell P_\sigma=Q_\sigma K_\ell P_\sigma$. Consequently $X=Q_\sigma XQ_\sigma$; no completion/reset term acts on $X$. The Kraus identity gives $V^*V=\sigma'^{-1/2}\Phi(\sigma)\sigma'^{-1/2}=Q_\sigma$, which proves normalization and the marginal formula. Expanding the two supported spectral resolutions expresses each block as a sum of $e^{it(\log s-\log r)/2}$ times a fixed matrix. Equation (415.3) is the integrated logarithmic-fidelity inequality of Junge–Renner–Sutter–Wilde–Winter, [arXiv:1509.07127v3, Eq. (17)](https://arxiv.org/abs/1509.07127v3), with the even-law sign conversion of §391; $2(1-f)\le-2\log f$ gives its second part. The infinite-integrand convention at $f=0$ is harmless. This is stronger than a fidelity estimate only for the averaged recovered state. $\square$

**Lemma 415.3 (one fixed fidelity-attaining measurement).** For any two finite-dimensional densities $\rho,\tau$ there is a POVM $(E_i)$ with at most $\dim H$ outcomes such that

$$
\sum_i\sqrt{\operatorname{Tr}E_i\rho\ \operatorname{Tr}E_i\tau}=f(\rho,\tau).
\tag{415.4}
$$

Choose such a POVM once for $\tau=\mathcal R_0(X)$, and keep it fixed at every other time. With $p_i=\operatorname{Tr}E_i\rho$ and $q_i(t)=\operatorname{Tr}E_i\mathcal R_t(X)$, this gives

$$
\sum_i(\sqrt{q_i(0)}-\sqrt{p_i})^2=d_{\rm B}^2(\rho,\mathcal R_0(X)),
\qquad
\int\beta(t)\sum_i(\sqrt{q_i(t)}-\sqrt{p_i})^2dt\le a.
\tag{415.5}
$$

Proof. If $\rho>0$, the positive matrix $T=\rho^{-1/2}\sqrt{\sqrt\rho\tau\sqrt\rho}\rho^{-1/2}$ satisfies $T\rho T=\tau$. In an eigenbasis of $T$, $q_i=t_i^2p_i$, so the measured affinity is $\operatorname{Tr}\rho T=f(\rho,\tau)$. For singular $\rho$, replace only this target in the measurement construction by $(1-\varepsilon)\rho+\varepsilon I/\dim H$, keeping $\tau$ fixed. Choose rank-one eigenbasis measurements and take a convergent subsequence of their unitary bases. Continuity yields (415.4) for the original pair. For any POVM, measured affinity is at least quantum root fidelity: applying Hilbert–Schmidt Cauchy–Schwarz to $\sqrt\rho E_i\sqrt\tau$ and summing bounds $|\operatorname{Tr}U\sqrt\rho\sqrt\tau|$ by the measured affinity for every unitary $U$; maximizing $U$ gives $f$. Thus each time's measured Hellinger sum is at most $d_{\rm B}^2(\rho,\mathcal R_t(X))$. Use (415.3). $\square$

## 416. A linear ordinary source bound for every supported pure source

**Theorem 416.1 (pure-source $O(M)$ with no spectral floor).** If $\rho$ in Definition 415.1 is pure, then

$$
d_{\rm B}^2(\rho,\mathcal R_0(X))
\le\min\{2,K_Ma\},\qquad K_M=\frac{2M}{2\log2-1}.
\tag{416.1}
$$

The count uses the full positive reference spectra and is independent of Kraus rank, spectral separation and the sizes of nonzero eigenvalues.

Proof. For distinct real frequencies $\omega_1,\ldots,\omega_d$, let $\mathcal V$ be their scalar exponential span in $L^2(\beta(t)dt)$. Its continuous representatives make point evaluation well defined. For an orthonormal basis $(e_j)$ set $K(x)=\sum_j|e_j(x)|^2$. Then $\int\beta K=d$, and for any Hilbert-valued member $F$ of the span,
$\|F(x)\|^2\le K(x)\|F\|_\beta^2$. Since $(\log\beta)'(t)=-\pi\tanh(\pi t/2)$, translation $F_x(t)=F(t-x)$ gives

$$
e^{-\pi|x|}\|F(0)\|^2\le K(x)\|F\|_\beta^2,
\qquad
\int e^{-\pi|x|}\beta(x)dx
=2\int_1^\infty\frac{du}{u(1+u)^2}=2\log2-1.
\tag{416.2}
$$

Integrating proves $\|F(0)\|^2\le d\|F\|_\beta^2/(2\log2-1)$. Apply this to $F(t)=((I-\rho)\otimes I)A_t$, whose frequency count is at most $M$. Purity and (415.2) give $\|F(t)\|^2=1-f_t^2\le-2\log f_t$. Hence its average is at most the actual $a$, and $d_{\rm B}^2(\rho,\mathcal R_0(X))\le2(1-f_0^2)$ proves (416.1). This full-line weighted argument does not assert a linear-dimensional endpoint estimate on an unweighted interval. $\square$

## 417. Difference-spectrum recovery for arbitrary source rank

**Lemma 417.1 (floor-free scalar Hellinger evaluation).** Suppose $q(t)\ge0$ is bounded and has real frequencies in a finite difference set of size $D$ containing zero, and let $p\ge0$. Then

$$
(\sqrt{q(0)}-\sqrt p)^2
\le48D\int_{\mathbb R}\beta(t)(\sqrt{q(t)}-\sqrt p)^2dt.
\tag{417.1}
$$

Proof. First let $g$ have $d$ exponential frequencies and use weight $w(t)=e^{-2\pi|t|}$. Its scalar evaluation kernel $K_w(x)$ satisfies $\int K_ww=d$. For $g_x(y)=g(y+t-x)$, translation gives $\|g_x\|_w^2\le e^{2\pi|t-x|}\|g\|_w^2$ and $g_x(x)=g(t)$. Therefore

$$
e^{-2\pi|t|-2\pi|x|}|g(t)|^2\le K_w(x)\|g\|_w^2.
$$

Integrate against $w(x)$ and use $\int e^{-2\pi|x|}w(x)dx=1/(2\pi)$ to obtain

$$
\sup_t e^{-2\pi|t|}|g(t)|^2\le2\pi d\int w(t)|g(t)|^2dt.
\tag{417.2}
$$

Now put $g=q-p$, $H=(\sqrt q-\sqrt p)^2$, $\eta=\int\beta H$, and $G=\sup_t e^{-\pi|t|}|g(t)|$. The zero frequency ensures $d\le D$. Since $\beta(t)\ge(\pi/4)e^{-\pi|t|}$,

$$
\begin{aligned}
w|g|^2&=w(\sqrt q+\sqrt p)^2H
\le2w(2p+Ge^{\pi|t|})H
\le(8/\pi)(2p+G)\beta H,\\
G^2&\le16D(2p+G)\eta.
\end{aligned}
\tag{417.3}
$$

If $0\le G\le p$ with $p>0$, then $H(0)\le G^2/p\le48D\eta$. If $G>p$, then $H(0)\le|g(0)|\le G$ and (417.3) gives $G\le48D\eta$. If $G=p=0$ there is nothing to prove. No lower probability bound is used. $\square$

**Theorem 417.2 (all-rank $48D_{\rm freq}a$).** For every source rank in Definition 415.1,

$$
d_{\rm B}^2(\rho,\mathcal R_0(X))\le\min\{2,48D_{\rm freq}a\}.
\tag{417.4}
$$

Proof. Use the single measurement in Lemma 415.3. Each $q_i(t)=\|(\sqrt{E_i}\otimes I)A_t\|_{\rm HS}^2$ has frequencies in $\Omega-\Omega$, irrespective of the Kraus rank. Apply Lemma 417.1 to each $p_i,q_i$ and sum; (415.5) proves (417.4). A general mixed source does not have its fidelity loss identified by leakage outside its support; this proof instead uses the fidelity-attaining measurement. $\square$

## 418. Interlacing gives matching order on the actual physical family

**Theorem 418.1 (ordinary-map lower order $\Theta(M)=\Theta(D_{\rm freq})$).** There are supported pure states, actual environmental pooling channels with retained qubit, and reference spectra on their full positive supports, indexed by $m\to\infty$, such that

$$
a_m=\Theta(m^{-1}),\quad
M_m=\Theta(m),\quad D_{{\rm freq},m}=\Theta(m),\quad
\frac{d_{\rm B}^2(\rho_m,\mathcal R_{0,m}(X_m))}{a_m}
=\Theta(m)=\Theta(M_m)=\Theta(D_{{\rm freq},m}).
\tag{418.1}
$$

Their ordinary recomputed benchmarks are exactly reversed by every $\mathcal R_{t,m}$. Sharpness is for the fixed ordinary map and the order of its count dependence. It is not a lower bound for the best common reverse channel.

Proof. Fix $0<q<1$ and $0<\kappa<1/2$. For all sufficiently large $m$ put

$$
\begin{aligned}
Z_m&=\sum_{j=0}^{m-1}q^j,&s_j&=q^j/Z_m,&S&=\operatorname{diag}(s_j),\\
\delta&=\kappa/m,&c&=1-\delta>q,&
b_j^2&=\delta s_j\prod_{k\ne j}\frac{s_j-cs_k}{s_j-s_k},\qquad b_j>0,\\
A&=S-bb^*,&u_j&=m^{-1/2}.&&
\end{aligned}
\tag{418.2}
$$

Interlacing $s_j>cs_j>s_{j+1}$ and $s_{m-1}>cs_{m-1}>0$ makes every factor ratio positive. The determinant lemma and equality of all simple residues and the value at infinity give

$$
\frac{\det(zI-A)}{\det(zI-S)}
=1+\sum_j\frac{b_j^2}{z-s_j}
=\prod_j\frac{z-cs_j}{z-s_j}.
\tag{418.3}
$$

Thus $A>0$ has spectrum $\{cs_j\}$, $\operatorname{Tr}A=c$, $\|b\|^2=\delta$, and evaluating at zero gives $b^*S^{-1}b=1-c^m$. Define normalized environmental reference $\sigma_E=A\oplus bb^*$ and source $\rho_E=uu^*\oplus0$ on $\mathbb C^m\oplus\mathbb C^m$. The channel with Kraus matrices $[I\ 0]$ and $[0\ I]$ pinches and identifies the ports, giving $\sigma'_E=S$ and $X_E=uu^*$. The source is supported because $A>0$; the second reference block has precisely its actual rank-one support.

For completeness, all uniform estimates needed for the entropy are explicit. Let $H_q=\sum_{l\ge1}q^l/(1-q^l)<\infty$ and $r_j=b_j^2/s_j$. For $k>j$ the ratio in (418.2) is $1+\delta q^{k-j}/(1-q^{k-j})$; for $k<j$ it is $c[1-\delta q^{j-k}/(c(1-q^{j-k}))]$. Once all bracket decrements are at most $1/2$, the inequalities $\log(1+x)\le x$ and $\log(1-x)\ge-2x$ give

$$
\delta c^j e^{-2\delta H_q/c}\le r_j\le\delta c^j e^{\delta H_q}.
\tag{418.4}
$$

Since $c^m\ge1-\kappa>1/2$, there are fixed $L,U>0$ with $L/m\le r_j\le U/m$. Set $z_j=u_jb_j/\sqrt{s_j}$, so $\sqrt L/m\le z_j\le\sqrt U/m$. The actual entropy loss, computed from the displayed pure source and its actual image, is

$$
\begin{aligned}
a_m&=\langle u,(\log S-\log A)u\rangle\\
&=\int_0^\infty
\frac{|\langle u,(S+yI)^{-1}b\rangle|^2}
 {1-b^*(S+yI)^{-1}b}\,dy.
\end{aligned}
\tag{418.5}
$$

This follows by the integral formula for the logarithm and Sherman–Morrison; the denominator is in $[c^m,1]$. Without that denominator the integral equals $I_0=z^*G_mz$, where

$$
(G_m)_{ij}=G((i-j)\omega),\quad
G(v)=v/\sinh v,\quad G(0)=1,\quad \omega=-\tfrac12\log q>0.
\tag{418.6}
$$

Indeed $\sqrt{s_is_j}\int_0^\infty[(s_i+y)(s_j+y)]^{-1}dy=G((i-j)\omega)$. Its entries are positive and $C_G=\sum_{n\in\mathbb Z}G(n\omega)<\infty$. Diagonal and row-sum estimates therefore yield

$$
L/m\le I_0\le UC_G/m,\qquad I_0\le a_m\le I_0/c^m.
\tag{418.7}
$$

Thus the true entropy is $\Theta(1/m)$. Ordinary recovery puts exactly

$$
p_m=|b^*S^{-1/2}u|^2=(\sum_j z_j)^2\ge L
\tag{418.8}
$$

in the wrong port, where the source has zero probability. Hence $f_0^2\le1-p_m$ and $d_{\rm B}^2\ge2(1-\sqrt{1-p_m})\ge p_m\ge L$; the upper bound two proves its ratio to $a_m$ is $\Theta(m)$.

The environmental positive input eigenvalues are $\{cs_j\}\cup\{\delta\}$, and output eigenvalues are $\{s_k\}$. Their frequencies lie in

$$
\bigl(\tfrac12\log c+\omega\{-(m-1),\ldots,m-1\}\bigr)
\ \cup\
\bigl(\tfrac12\log(\delta Z_m)+\omega\{0,\ldots,m-1\}\bigr).
\tag{418.9}
$$

The first progression already has $2m-1$ values, so $2m-1\le M_E\le3m-1$. Its self-differences have $4m-3$ values. The full difference set consists of that progression and the two cross-difference progressions, each with at most $3m-2$ values; the second self-difference progression is included in the first. Thus $4m-3\le D_E\le10m-7$, including possible offset overlaps.

Finally append any fixed faithful qubit reference $\tau$ and any pure qubit source $\eta$, allowing $[\eta,\tau]\ne0$. Take $\sigma=\sigma_E\otimes\tau$, $\rho=\rho_E\otimes\eta$ and $\Phi=T\otimes\mathrm{id}_2$. The retained factors cancel in the actual discarded entropy and in recovery of the source. The full spectra add to $\Omega_E$ a fixed set of at most three qubit log differences, containing zero. Hence $M_E\le M\le3M_E$ and $D_E\le D_{\rm freq}\le9D_E$. The actual recomputed benchmarks are exactly $Y=\sigma_E\otimes\eta$ and $Y_1=S\otimes\eta$; every rotation returns $Y_1$ to $Y$. This proves (418.1) on the physical family, using every positive eigenvalue and no spectral floor.

In this same family the full logistic average is a different common channel, still exact on $Y_1$, and has source Bures square at most $a_m$ by (415.3) and concavity of fidelity. Consequently the lower bound concerns $\mathcal R_0$, not optimization over all benchmark-exact channels. $\square$

## 419. Actual spectral tails and a binned ordinary recovery bound

**Theorem 419.1 (windows without spectral floors).** In Definition 415.1 choose closed intervals $I,I'$ of lengths $B,B'\ge0$ in the two log spectra. Their locations are unrestricted. Define actual source tails, only on positive reference supports, by

$$
p_{\rm in}=\operatorname{Tr}\rho\,1_{\{\log\sigma\notin I\}},\qquad
p_{\rm out}=\operatorname{Tr}X\,1_{\{\log\sigma'\notin I'\}},\qquad
E=a+p_{\rm in}+p_{\rm out}.
\tag{419.1}
$$

For every $\delta>0$ and every source rank there is an absolute constant $C$ such that

$$
d_{\rm B}^2(\rho,\mathcal R_0(X))
\le\min\{2,C[1+(B+B')/\delta](E+\delta^2)\}.
\tag{419.2}
$$

Thus for $E>0$ one has the bound $\min\{2,C'[E+(B+B')\sqrt E]\}$ by taking $\delta=\sqrt E$. The next section gives a stronger polynomial-window estimate. At $a=0$ ordinary Petz equality gives error zero, irrespective of the chosen tails.

Proof. Write $U_t=\sigma^{it/2}$ and $U'_t=\sigma'^{it/2}$ on supports, so $A_t=(U_t\otimes I)V(U'_t)^*\sqrt X$. Round each log within its window down to the grid of spacing $\delta$ anchored at that window's lower endpoint; map every log outside to that endpoint. Let the resulting phase unitaries be $\widetilde U_t,\widetilde U'_t$ and their amplitude $\widetilde A_t$. It has norm one and $\widetilde A_0=A_0$. The two offsets cancel in squared-amplitude frequencies; their count is at most

$$
\widetilde D=2\lfloor B/\delta\rfloor+2\lfloor B'/\delta\rfloor+1.
\tag{419.3}
$$

Let $P_{\rm tail}=1_{\{\log\sigma\notin I\}}$ on the positive input support and $q_{\rm tail}(t)=\operatorname{Tr}P_{\rm tail}\mathcal R_t(X)$. Apply the two-outcome measurement $P_{\rm tail},I-P_{\rm tail}$ and (415.3). In particular

$$
\int\beta(t)(\sqrt{q_{\rm tail}(t)}-\sqrt{p_{\rm in}})^2dt\le a,
\qquad
\Bigl(\int\beta q_{\rm tail}\Bigr)^{1/2}\le\sqrt{p_{\rm in}}+\sqrt a.
\tag{419.4}
$$

The input phase alteration is applied at the actual $U'_t$, so its tail weight is precisely $q_{\rm tail}(t)$. Inside a window the squared phase alteration is at most $\delta^2t^2/4$, and outside it is at most four. For the output alteration the tail weight is exactly $p_{\rm out}$ because $V$ is an isometry. If $T_2=\int\beta(t)t^2dt<\infty$, splitting the two alterations gives

$$
\|A-\widetilde A\|_{L^2(\beta;{\rm HS})}
\le\sqrt{\delta^2T_2/4+4(\sqrt{p_{\rm in}}+\sqrt a)^2}
 +\sqrt{\delta^2T_2/4+4p_{\rm out}}.
\tag{419.5}
$$

For the fixed ordinary-time POVM of Lemma 415.3, the Euclidean distance between the vectors of measured probability roots for two amplitudes is at most their joint Hilbert–Schmidt distance: apply the reverse triangle inequality to each measured block and use $\sum_i E_i=I$. Therefore its rounded Hellinger average has square root at most $\sqrt a+\|A-\widetilde A\|_{L^2(\beta;{\rm HS})}$. Apply Lemma 417.1 with count (419.3); its value at zero is still the actual ordinary recovery error. Equations (419.3)–(419.5) prove (419.2). Neither the physical reference nor the ordinary-time decoder has been rounded. $\square$

## 420. Full Taylor remainder and a nearly linear window budget

**Lemma 420.1 (polynomial Hellinger evaluation at the center).** If $q\ge0$ is a real polynomial of degree at most $L$ on $[-1,1]$ and $p\ge0$, then

$$
(\sqrt{q(0)}-\sqrt p)^2
\le\frac6\pi(2L+3)\int_{-1}^1(\sqrt{q(t)}-\sqrt p)^2dt.
\tag{420.1}
$$

Neither normalization nor an upper bound on $q$ is required.

Proof. Put $g=q-p$, $H=(\sqrt q-\sqrt p)^2$ and $G=\max_{[-1,1]}\sqrt{1-t^2}|g(t)|$. The trigonometric polynomial $\sin\theta\,g(\cos\theta)$ has at most $2L+3$ Fourier modes. Cauchy–Schwarz for its coefficients and Parseval give

$$
G^2\le\frac{2L+3}{\pi}\int_{-1}^1\sqrt{1-t^2}|g(t)|^2dt
\le\frac{2(2L+3)}\pi(2p+G)\int_{-1}^1H(t)dt.
\tag{420.2}
$$

For the last inequality use $(\sqrt q+\sqrt p)^2\le2(q+p)$ and $\sqrt{1-t^2}(q+p)\le2p+G$. If $0\le G\le p$ with $p>0$, then $H(0)\le G^2/p$; if $G>p$, then $H(0)\le|g(0)|\le G$. The two cases in (420.2), and the zero case, prove (420.1). $\square$

**Theorem 420.2 (factorial remainder, geometric rate and fixed-width rate).** In Theorem 419.1 put $W=\max(B,B')/4$. For $0<E\le1$, take any integer $k\ge1$ with

$$
\varepsilon_k=\frac{W^k}{k!}\le\min\{1,\sqrt E\}.
\tag{420.3}
$$

Then for an absolute constant $C_0$,

$$
d_{\rm B}^2(\rho,\mathcal R_0(X))\le\min\{2,C_0 kE\}.
\tag{420.4}
$$

In particular, with absolute $C$ and for $0<E\le1$,

$$
d_{\rm B}^2(\rho,\mathcal R_0(X))
\le\min\{2,CE[1+B+B'+\log(1/E)]\}.
\tag{420.5}
$$

For every fixed $W>0$ there is $C_W<\infty$, uniform in dimensions, source rank, window locations and spectra within these width bounds, such that

$$
d_{\rm B}^2(\rho,\mathcal R_0(X))
\le\min\left\{2,C_WE\left[1+
\frac{\log(1/E)}{\log(e+\log(1/E))}\right]\right\}.
\tag{420.6}
$$

For $W=0$ take $k=1$ in (420.4). For $E=0$ the error is zero by Petz equality, since then $a=0$. For $E>1$ the intrinsic upper bound two applies; equivalently (420.5) extends using $\log_+(1/E)$ and an enlarged constant.

Proof. Center the two log windows separately at their midpoints. Subtracting these scalars from the supported logarithms changes $A_t$ by one scalar phase, preserving its marginal and leaving $A_0$ unchanged. In each true tail replace the centered log by zero. Let $H,H'$ be the resulting centered clipped logarithms divided by two, so $\|H\|\le B/4$, $\|H'\|\le B'/4$. Define

$$
F_t=(e^{itH}\otimes I)V e^{-itH'}\sqrt X.
$$

There is no alteration inside either window. The splitting and actual tail calculation (419.4) now give

$$
\|A-F\|_{L^2(\beta;{\rm HS})}
\le2(\sqrt{p_{\rm in}}+\sqrt a)+2\sqrt{p_{\rm out}}.
\tag{420.7}
$$

Only the irrelevant scalar phase in $A$ was changed before taking this norm. In particular the tail probability used here is measured on the actual rotated state before changing its input phase.

For a Hermitian $J$ with $\|J\|\le W$, approximate $e^{itJ}$ by $T_{k-1}(itJ)=\sum_{j=0}^{k-1}(itJ)^j/j!$. The real-parameter integral remainder and the spectral theorem give the full estimate

$$
\sup_{|t|\le1}\|e^{itJ}-T_{k-1}(itJ)\|
\le\frac{\|J\|^k}{k!}\le\frac{W^k}{k!}=\varepsilon_k.
\tag{420.8}
$$

For a scalar spectral point $x$, the remainder integral has integrand derivative of modulus $|x|^k$, so (420.8) has no additional $e^W$ factor. It holds also for $k=1$. Replace both exponentials in $F_t$ by these Taylor polynomials and call the resulting amplitude $G_t$. It is a polynomial of degree at most $2(k-1)$, and $G_0=F_0=A_0$. The approximate factors have operator norm at most $1+\varepsilon_k\le2$. Splitting their product, using $V^*V=Q_\sigma$ and $\|\sqrt X\|_{\rm HS}=1$, gives the precise amplitude comparison

$$
\sup_{|t|\le1}\|G_t-F_t\|_{\rm HS}
\le\varepsilon_k+(1+\varepsilon_k)\varepsilon_k
\le3\varepsilon_k\le3\sqrt E.
\tag{420.9}
$$

Use the fixed POVM of Lemma 415.3. Its $\widetilde q_i(t)=\|(\sqrt{E_i}\otimes I)G_t\|_{\rm HS}^2$ are nonnegative real polynomials of degree at most $4(k-1)$, though their sum need not be one away from zero. The probability-root comparison remains valid for these amplitudes without normalization. On $[-1,1]$ write $b_1=\beta(1)>0$. Combining (415.5), (420.7), and (420.9) in the $L^2$ norm over both time and outcome index gives

$$
\begin{aligned}
\left[\int_{-1}^1\sum_i(\sqrt{\widetilde q_i(t)}-\sqrt{p_i})^2dt\right]^{1/2}
&\le b_1^{-1/2}(3\sqrt a+2\sqrt{p_{\rm in}}+2\sqrt{p_{\rm out}})
       +3\sqrt{2E}\\
&\le\left(\sqrt{17/b_1}+3\sqrt2\right)\sqrt E.
\end{aligned}
\tag{420.10}
$$

Apply Lemma 420.1 with $L=4(k-1)$ and sum. At zero this sum is exactly the quantum Bures square, by $G_0=A_0$ and (415.5). For example one may take
$C_0=(48/\pi)(\sqrt{17/b_1}+3\sqrt2)^2$, proving (420.4).

To obtain (420.5), let $\ell=\log(1/E)\ge0$ and choose an integer

$$
k\ge\max\{1,2eW,\ell/(2\log2)\}.
\tag{420.11}
$$

Since $k!\ge(k/e)^k$, the full remainder satisfies $W^k/k!\le(eW/k)^k\le2^{-k}\le\sqrt E$ (for $W=0$ the remainder is zero). Taking the least such integer gives $k=O(1+B+B'+\ell)$.

For the sharper fixed-$W>0$ choice, choose a sufficiently large fixed integer $k_W$ and set

$$
k=\max\left\{k_W,\left\lceil\frac{4(1+\ell)}{\log(e+\ell)}\right\rceil\right\}.
\tag{420.12}
$$

For all sufficiently large $\ell$, depending only on $W$, this $k$ satisfies $\log(k/(eW))\ge\tfrac12\log(e+\ell)$, and hence $k\log(k/(eW))\ge2(1+\ell)\ge\ell/2$. For the remaining bounded interval of $\ell$, enlarge $k_W\ge W$ until $W^k/k!\le e^{-\ell/2}$ there; the remainder is decreasing once $k\ge W$. This proves (420.3) for all $0<E\le1$, with a fixed coefficient in (420.12), and $k=O_W(1+\ell/\log(e+\ell))$. Equation (420.4) yields (420.6). If $W=0$, both clipped generators vanish and $k=1$ is exact. All these approximations act only on phases in the proof and preserve the actual ordinary-time amplitude exactly. $\square$

If the windows cover both full positive log spectra, then $p_{\rm in}=p_{\rm out}=0$ and $E=a$. Thus bounded full-support widths give $O(a[1+\log(1/a)])$, and fixed widths give the stronger $O_W(a[1+\log(1/a)/\log(e+\log(1/a))])$ as $a\downarrow0$. If the windows omit positive eigenvalues, their actual source masses in (419.1) remain in $E$ even when the omitted reference mass is tiny.

## 421. Exact recomputed benchmarks and the same physical decoder

**Theorem 421.1 (uniform $N$-copy reverse and physical decisions).** Specialize to $H=E_0\otimes R$, $H'=F_0\otimes R$, $\Phi=T\otimes\mathrm{id}_R$ for a finite environmental CPTP channel. Define the actual retained marginals and benchmarks

$$
\begin{aligned}
P&=\operatorname{Tr}_{E_0}\rho,&Q&=\operatorname{Tr}_{E_0}\sigma,&L&=Q^{-1/2}PQ^{-1/2},\\
Y&=\sqrt\sigma(I_{E_0}\otimes L)\sqrt\sigma,&
Y_1&=\sqrt{\sigma'}(I_{F_0}\otimes L)\sqrt{\sigma'},\\
\Delta&=D(\rho\Vert\sigma)-D(P\Vert Q),&
\Delta_T&=D(X\Vert\sigma')-D(P\Vert Q),&a&=\Delta-\Delta_T.
\end{aligned}
\tag{421.1}
$$

Let $b$ be any applicable upper bound on the actual source Bures square from (416.1), (417.4), (419.2) or (420.4)–(420.6); their minimum is also available when their hypotheses hold. Take $b=0$ at $a=0$ by Petz equality. Then the same fixed ordinary channel has

$$
\begin{aligned}
\mathcal R_0(Y_1)&=Y,&\mathcal R_0(\sigma')&=\sigma,\\
d_1\bigl(\rho^{\otimes N},\mathcal R_0^{\otimes N}(X^{\otimes N})\bigr)
&\le\varepsilon_N:=\min\{1,\sqrt{Nb}\},&
\mathcal R_0^{\otimes N}(Y_1^{\otimes N})&=Y^{\otimes N}.
\end{aligned}
\tag{421.2}
$$

These hold for every positive integer $N$, simultaneously on the two actual labels. For every source prior $\pi\in[0,1]$, every finite decision set, and every loss in $[0,1]$, the optimal collective Bayes risks satisfy

$$
r_{\mathsf C_N}\le r_{\mathsf O_N}+\pi\varepsilon_N,
\qquad
\mathsf O_N=(\rho^{\otimes N},Y^{\otimes N}),\quad
\mathsf C_N=(X^{\otimes N},Y_1^{\otimes N}).
\tag{421.3}
$$

Thus along any sequence with $\Delta>0$, $\Delta\to0$ and $N\Delta=O(1)$, $b=o(\Delta)$ suffices for a reverse comparison vanishing uniformly over priors and these bounded decision losses. Examples of sufficient budgets are $Ma=o(\Delta)$ for pure sources, $D_{\rm freq}a=o(\Delta)$ for arbitrary sources, and $kE=o(\Delta)$ under (420.3). The geometric or fixed-width expressions in (420.5)–(420.6) can replace $kE$.

Proof. Both $Y,Y_1$ are supported densities: their traces are $\operatorname{Tr}QL=\operatorname{Tr}P=1$, and the retained marginals after compression are exactly the same $P,Q$. In the formula for $\mathcal R_0(Y_1)$ the inner sandwich is $Q_\sigma(I_{F_0}\otimes L)Q_\sigma$. Between the outer $\sqrt\sigma$ factors these support projections can be removed using $K_\ell P_\sigma=Q_\sigma K_\ell P_\sigma$. Since $T$ is trace preserving, $\Phi^*(I_{F_0}\otimes L)=I_{E_0}\otimes L$. This proves the exact first identity of (421.2), including singular references, and the same calculation with $L=I$ gives reference preservation. It uses the actual recomputation (421.1), not $\Phi(Y)$ in place of $Y_1$.

For the source put $\tau=\mathcal R_0(X)$. Fidelity multiplicativity and the trace-fidelity bound give

$$
d_1(\rho^{\otimes N},\tau^{\otimes N})
\le\sqrt{1-f(\rho,\tau)^{2N}}
\le\sqrt{N(1-f(\rho,\tau)^2)}
\le\sqrt{N d_{\rm B}^2(\rho,\tau)}.
\tag{421.4}
$$

Pull any decision POVM on the original carrier back through $\mathcal R_0^{\otimes N}$. Its conditional loss is an effect between zero and identity. Source loss changes by at most $\varepsilon_N$ and benchmark loss is unchanged; weighting by exactly $\pi,1-\pi$ and taking infima proves (421.3). The one-copy channel is the same for both labels and all priors and losses, and its tensor powers serve every $N$. It may depend on the specified physical reference and compressor. The sufficient asymptotic budgets follow from $Nb\to0$. This is a reverse statement; a two-sided comparison still requires a forward estimate for the actual $\Phi(Y)-Y_1$, such as the separately applicable bounds in §394. In that forward direction, pulling a compressed measurement back through $\Phi^{\otimes N}$ instead gives $r_{\mathsf O_N}\le r_{\mathsf C_N}+(1-\pi)\varepsilon_F$. These pullbacks supply a linked correction to the inequality orientations in (394.5) and (402.3)–(402.4): their forward and reverse numerical error budgets stay the same, but the risk on the domain of the simulating channel is the left-hand risk. No earlier bytes or ledger records are rewritten. $\square$

**Proposition 421.2 (conditional strict-score transfer for the same compressor).** In the retained-qubit case of Theorem 421.1, suppose $\eta>0$, $\Delta>0$ and $\|\rho-Y\|_1^2>(6+\eta)\Delta$. If an applicable source budget $b$ satisfies

$$
2\sqrt b<\bigl(\sqrt{6+\eta}-\sqrt{6+\eta/2}\bigr)\sqrt\Delta,
\tag{421.5}
$$

then $\Delta_T>0$ and the actual compressed ordinary score obeys

$$
\frac{\|X-Y_1\|_1^2}{\Delta_T}>6+\eta/2.
\tag{421.6}
$$

In particular each $b=o(\Delta)$ budget of Theorem 421.1 preserves a fixed strict margin eventually. This criterion is conditional on the specified physical compressor satisfying its budget.

Proof. Exact benchmark reversal and trace contraction for the same $\mathcal R_0$ give

$$
\|\rho-Y\|_1
\le\|\rho-\mathcal R_0(X)\|_1+\|\mathcal R_0(X-Y_1)\|_1
\le2\sqrt b+\|X-Y_1\|_1.
\tag{421.7}
$$

The premise implies $\|X-Y_1\|_1>\sqrt{6+\eta/2}\sqrt\Delta$. If $\Delta_T=0$, supported Petz equality for the actual retained partial trace gives $X=Y_1$, a contradiction. Since $0<\Delta_T\le\Delta$, division proves (421.6). No benchmark approximation or Gram-error budget enters this ordinary reverse. $\square$

## 422. Attribution and remaining source quantifiers

The supplied proof inputs are attributed as repo-derived research, with the following persistent paths and SHA-256 digests. Their arguments are presented above with explicit supported amplitudes, actual entropy and tails, statement boundaries, and physical quantifiers. Earlier authorship and source licenses remain intact; no external novelty or priority claim is made.

- `/Users/macstudio/omega/research/crossdomain-open-anchor-01a1da1d/petz-rotation-minimax-20261205/finite-frequency-source.txt`: `508789b2d0ba0fecb776b47051791f41ae310f8375ce5e1e3255de4b1123d26b`; pure-source weighted evaluation and the interlacing lower family in §§416 and 418.
- `/Users/macstudio/omega/research/crossdomain-open-anchor-01a1da1d/petz-difference-spectrum-20261206/difference-spectrum-proof.txt`: `b357307decf47d8702a764317cd8f6faca880af73129bd04604b15ac95a63ada`; scalar Hellinger evaluation and the arbitrary-rank count bound in §417, and the difference-count refinement in §418.
- `/Users/macstudio/omega/research/crossdomain-open-anchor-01a1da1d/petz-difference-spectrum-20261206/spectral-binning-proof.txt`: `468933d091ac21ffec7ae76e2b0326d9a21acdf77765ffb15135c3cd65471cb6`; actual-tail amplitude comparison and the binned estimate in §419.
- `/Users/macstudio/omega/research/crossdomain-open-anchor-01a1da1d/petz-difference-spectrum-20261206/polynomial-window-proof.txt`: `b7f78dce696a05d6ecd5f7daf76eb7b0bde9d6a0e9d34c336fc45b80a86bb0fd`; polynomial Hellinger evaluation and geometric window estimate in §420. The implementation retains its full factorial remainder and derives the additional fixed-width rate (420.6).

The supplied earlier pure-source audit is `/Users/macstudio/omega/research/crossdomain-open-anchor-01a1da1d/petz-rotation-minimax-20261205/spectral-audit/sshx-audit.txt`, SHA-256 `401ccd0944d1811c13f2b9c7c450c69c536778b8f92f05210a2b3b7b277e4dcb`. It checks the pure-source ordinary-map theorem and interlacing source, expressly limiting sharpness to $\mathcal R_0$. That is its scope; this appendix makes no audit-status claim about the newer proofs or about the present editorial implementation. Publication-owner verification of independent evidence is separate from this worker's local source implementation and ingestion.

The external analytic input is specifically Junge, Renner, Sutter, Wilde and Winter, *Universal recovery maps and approximate sufficiency of quantum relative entropy*, [arXiv:1509.07127v3, Eq. (17)](https://arxiv.org/abs/1509.07127v3), under the supported convention of §391. The frequency evaluation, interlacing entropy calculation, spectral-tail approximation, polynomial remainder, and ordinary physical benchmark/decision arguments above are not attributed to that external equation.

The full-support count dependence has sharp order for the fixed ordinary decoder on the family in §418. This leaves open the optimal dependence on $M$ for arbitrary sources when $D_{\rm freq}$ grows faster than $M$, and the necessity of the worst-case quadratic conversion $D_{\rm freq}\le M(M-1)+1$ on actual mixed physical examples. Neither the fixed-window upper rate nor its logarithmic factor is asserted sharp. The bounds do not construct a uniformly bounded-output compressor for every strict input, produce a strict above-six seed, or settle unrestricted $C(2)=6$. These remain open. The new claims are ordinary mathematical proofs and remain outstanding ledger claims; no Lean/kernel verification, frozen coverage or official formal acceptance is claimed. The user owns scope, the publication owner retains integration and publication, and this worker owns this append and changed-volume ingestion only.

## 追加锚（本行以下为增补区）

## 423. Appendix: spectrum-free ordinary recovery for commuting input

This appendix continues §422 at Theory revision `28e8809eaabe93c33f220573cf679d8154d12de5`. It replaces spectral-count budgets by a dimension-free estimate when the actual source commutes with its reference. The encoder remains an arbitrary quantum CPTP map: neither a factorization through classical likelihood labels nor a pinching of its returned state is assumed. Sections 424–425 prove the finite estimates, §426 passes to finite-relative-entropy type I, and §427 applies the same physical channels to both actual decision labels. Section 428 isolates the stronger binary classical-input statement; §429 records two precise obstructions to extending its proof mechanism. All historical text and records remain unchanged.

**Definition 423.1 (supports, loss and actual return).** Let $\rho,\sigma$ be finite-dimensional densities with $[\rho,\sigma]=0$ and $\operatorname{supp}\rho\subseteq\operatorname{supp}\sigma$. For any CPTP $\Phi$, set

$$
\begin{aligned}
p_\sigma&=\operatorname{supp}\sigma,&q_S&=\operatorname{supp}S,&
S&=\Phi(\sigma),&X&=\Phi(\rho),\\
a&=D(\rho\Vert\sigma)-D(X\Vert S),&
\mathcal R(Z)&=\sqrt\sigma\,\Phi^*(S^{-1/2}ZS^{-1/2})\sqrt\sigma.
\end{aligned}
\tag{423.1}
$$

All inverse powers and logarithms are on the entire positive supports, with no spectral floor or discarded positive eigenvalues. Each Kraus operator satisfies $K_\ell p_\sigma=q_SK_\ell p_\sigma$, since $\sum_\ell\|(I-q_S)K_\ell\sqrt\sigma\|_{\rm HS}^2=0$. Thus $X$ is supported on $q_S$, and $\mathcal R$ is CPTP from that support to $p_\sigma$. On ambient carriers use the fixed completion $\mathcal R(q_SZq_S)+\operatorname{Tr}((I-q_S)Z)\omega$ for any fixed density $\omega$ on $p_\sigma$; it never acts on the states in (423.1). Use natural logarithms, root fidelity $f(U,V)=\|\sqrt U\sqrt V\|_1$, $d_{\rm B}^2=2(1-f)$ and half trace distance $d_1=\|U-V\|_1/2$. In finite dimension $0\le a<\infty$.

## 424. Arbitrary-rank commuting input with the full BKM loss

**Theorem 424.1 (actual ordinary Petz, no spectrum factor).** Under Definition 423.1, for arbitrary source and reference ranks and arbitrary CPTP $\Phi$,

$$
1-f(\rho,\mathcal R(X))\le a,\qquad
 d_{\rm B}^2(\rho,\mathcal R(X))\le2a,\qquad
 \|\rho-\mathcal R(X)\|_1\le\sqrt{8a}.
\tag{424.1}
$$

The returned state here is the complete physical $\mathcal R(X)$, including any coherences between distinct input likelihood groups.

Proof. On $p_\sigma$, write the distinct likelihood resolution $\sigma^{-1}\rho=\sum_i\lambda_iP_i$ and put

$$
\begin{aligned}
\sigma_i&=\sigma P_i,&s_i&=\operatorname{Tr}\sigma_i,&T_i&=\Phi(\sigma_i),\\
B_i&=p_\sigma\Phi^*(S^{-1/2}T_iS^{-1/2})p_\sigma,&
J_{ij}&=\operatorname{Tr}\sigma_iB_j
       =\operatorname{Tr}T_iS^{-1/2}T_jS^{-1/2},\\
A&=\sum_i\lambda_iP_i,&C&=\sum_i\lambda_iB_i,&
H_J&=\frac12\sum_{ij}J_{ij}(\sqrt{\lambda_i}-\sqrt{\lambda_j})^2.
\end{aligned}
\tag{424.2}
$$

The $B_i$ form a POVM on $p_\sigma$. The $J_{ij}$ are real, nonnegative, symmetric, and have row sums $s_i$. Nonnegativity follows by writing each trace as the trace of the product of the positive matrices $S^{-1/4}T_iS^{-1/4}$ and $S^{-1/4}T_jS^{-1/4}$; cyclicity gives symmetry. The actual states are $\sqrt\sigma A\sqrt\sigma$ and $\sqrt\sigma C\sqrt\sigma$. The amplitude formula for fidelity and operator concavity of the square root give

$$
\begin{aligned}
f(\rho,\mathcal R(X))
 &=\|\sqrt A\,\sigma\sqrt C\|_1
 \ge\operatorname{Tr}\sqrt A\,\sigma\sqrt C\\
 &\ge\sum_{ij}\sqrt{\lambda_i\lambda_j}\,J_{ij}=1-H_J.
\end{aligned}
\tag{424.3}
$$

Indeed $\sqrt C\ge\sum_j\sqrt{\lambda_j}B_j$, and $\sqrt A\,\sigma\ge0$ because $[A,\sigma]=0$. This estimates the original amplitudes, without removing any matrix entry of $C$.

First assume $\lambda_i>0$. Set $r_i(t)=1-t+t\lambda_i$, $S_t=\sum_i r_i(t)T_i$, $H=\sum_i(\lambda_i-1)T_i$ and $h_i(t)=(\lambda_i-1)/r_i(t)$. The exact Bregman remainder for $\operatorname{Tr}U\log U$ on the input and output lines is

$$
\begin{aligned}
a&=\int_0^1(1-t)G_t\,dt,\\
G_t&=\sum_i r_i(t)s_i h_i(t)^2
 -\langle H,D\log_{S_t}[H]\rangle_{\rm HS}.
\end{aligned}
\tag{424.4}
$$

The reference logarithms are the linear terms in the Bregman remainders; the traces of both tangents vanish. In particular (424.4) uses the true noncommuting output BKM Hessian.

For $0\le v\le1$ let $K_{T,v}=(1-v)L_T+vR_T$ on complex matrices, with $L_TZ=TZ$, $R_TZ=ZT$ and $\|Z\|_{T,v}^2=\langle Z,K_{T,v}Z\rangle_{\rm HS}$. Divided differences give $D\log_U=\int_0^1K_{U,v}^{-1}dv$ for $U>0$. Completing the square, over the full complex matrix space on $q_S$, yields

$$
\inf_Z\sum_i r_i\|Z-h_iI\|_{T_i,v}^2
 =\sum_i r_i s_i h_i^2-\langle H,K_{S_t,v}^{-1}H\rangle_{\rm HS}.
\tag{424.5}
$$

Here $K_{T_i,v}I=T_i$. Since $r_i(t)\ge1-t$, comparison of the nonnegative losses inside these infima, keeping their targets $h_i(t)$ fixed, bounds $G_t$ below by $1-t$ times the reference-weighted gap. For every real vector $h$, that gap is

$$
\sum_i s_i h_i^2-\langle H_h,D\log_S[H_h]\rangle_{\rm HS},
\qquad H_h=\sum_i h_iT_i.
$$

The scalar divided difference satisfies $(\log x-\log y)/(x-y)\le1/\sqrt{xy}$, with its continuous value at $x=y$. Applying this inequality entrywise in an eigenbasis of $S$ gives

$$
\langle H_h,D\log_S[H_h]\rangle_{\rm HS}
 \le\operatorname{Tr}H_hS^{-1/2}H_hS^{-1/2}
 =\sum_{ij}h_ih_jJ_{ij}.
$$

Symmetry and the row sums therefore imply

$$
G_t\ge\frac{1-t}{2}\sum_{ij}J_{ij}(h_i(t)-h_j(t))^2,
\qquad h_i(t)-h_j(t)=\frac{\lambda_i-\lambda_j}{r_i(t)r_j(t)}.
\tag{424.6}
$$

For $x,y\ge0$ with $x+y>0$,

$$
\int_0^1\frac{(1-t)^2dt}{(1-t+tx)^2(1-t+ty)^2}
 =\int_0^\infty\frac{du}{(1+xu)^2(1+yu)^2}
 \ge\frac1{(\sqrt x+\sqrt y)^2}.
\tag{424.7}
$$

The substitution is $u=t/(1-t)$. To verify the inequality, take $x\ge y$, rescale by $x$ and put $c=\sqrt{y/x}$. For $0<c<1$ the rescaled integral is $(1-c^4+4c^2\log c)/(1-c^2)^3$. Subtracting $1/(1+c)^2$ leaves numerator $2c(1-c^2+2c\log c)\ge0$: the bracket decreases to zero at $c=1$, with derivative $2(1-c+\log c)\le0$. At $c=0,1$ the integral is respectively $1,1/3$. Equal-likelihood pairs contribute zero to (424.6). Equations (424.4)–(424.7) now give $a\ge H_J$.

For zero likelihoods replace $\rho$ by $(1-\varepsilon)\rho+\varepsilon\sigma$. The fixed $P_i,T_i,B_i,J_{ij}$ still apply; only the likelihoods change affinely. Relative entropies against the fixed references, actual recovered states and fidelity are continuous on these finite supports. Passing to $\varepsilon\downarrow0$ proves $1-f\le H_J\le a$ in every rank. Finally $\|U-V\|_1\le2\sqrt{1-f(U,V)^2}$ gives the trace estimate. $\square$

## 425. A sharper two-likelihood estimate for the same quantum decoder

**Theorem 425.1 (two likelihood levels).** Suppose $P$ is a projection commuting with $\sigma$, $s=\operatorname{Tr}\sigma P\in(0,1)$, and
$\rho=\alpha\sigma P+\beta\sigma(I-P)$, where $\alpha\ge\beta\ge0$ and $\alpha s+\beta(1-s)=1$. For the arbitrary channel of Definition 423.1, if $\alpha>\beta$ put $c=\sqrt{\beta/\alpha}$. Then

$$
\begin{aligned}
d_{\rm B}^2(\rho,\mathcal R(X))&\le\frac{2a}{1+c},\\
\|\rho-\mathcal R(X)\|_1^2
 &\le\min\{2\alpha(1+c),\,8/(1+c)\}\,a.
\end{aligned}
\tag{425.1}
$$

If $\alpha=\beta$, normalization gives $\rho=\sigma$ and exact recovery. A zero-mass likelihood group is also trivial. No label-factorization assumption is used.

Proof. Set $B=p_\sigma\Phi^*(S^{-1/2}\Phi(\sigma P)S^{-1/2})p_\sigma$. Then $0\le B\le I$, $\operatorname{Tr}\sigma B=s$, and

$$
\mathcal R(X)=\sqrt\sigma[\beta I+(\alpha-\beta)B]\sqrt\sigma,
\qquad J=\operatorname{Tr}\sigma P(I-B)=\operatorname{Tr}\sigma(I-P)B\ge0.
$$

The chord inequality $\sqrt{\alpha B+\beta(I-B)}\ge\sqrt\alpha B+\sqrt\beta(I-B)$ in (424.3) gives
$1-f\le(\sqrt\alpha-\sqrt\beta)^2J$.

Put $p=\alpha s$, $\tau_0=\Phi(\sigma P)/s$, $\tau_1=\Phi(\sigma(I-P))/(1-s)$, $S_r=r\tau_0+(1-r)\tau_1$ and $H=\tau_0-\tau_1$. The exact input divergence is Bernoulli $D(p\Vert s)$, and the output divergence is $D(S_p\Vert S_s)$. For interior $p$ their Bregman difference is

$$
\begin{aligned}
a&=(p-s)^2\int_0^1(1-t)g(s+t(p-s))dt,\\
g(r)&=\frac1{r(1-r)}-\operatorname{Tr}H D\log_{S_r}[H]
 =\int_0^1\frac{m_v(r)}{r^2(1-r)^2}dv,\\
m_v(r)&=\inf_Z\{r\|Z-I\|_{\tau_0,v}^2+(1-r)\|Z\|_{\tau_1,v}^2\}.
\end{aligned}
\tag{425.2}
$$

For the last identity complete the square with targets $I/r$ and $-I/(1-r)$, and then substitute $Z=(W-rI)/(r(1-r))$. All infima are over full complex matrices, as in (424.5). Write $\alpha_t=1-t+t\alpha$, $\beta_t=1-t+t\beta$ and $r=s+t(p-s)$. Since $r/s=\alpha_t\ge\beta_t=(1-r)/(1-s)$, positivity of the losses gives $m_v(r)\ge\beta_t m_v(s)$, hence $g(r)\ge g(s)/(\alpha_t^2\beta_t)$.

Let $E=sS^{-1/2}\tau_0S^{-1/2}$. Then $\operatorname{Tr}SE=s$, $H=S^{1/2}(E-sI)S^{1/2}/[s(1-s)]$, and

$$
J=\operatorname{Tr}S^{1/2}ES^{1/2}(I-E)
 =s(1-s)-\operatorname{Tr}S^{1/2}(E-sI)S^{1/2}(E-sI).
$$

The same log divided-difference bound as in §424 therefore yields $g(s)\ge J/[s^2(1-s)^2]$. As $(p-s)/[s(1-s)]=\alpha-\beta$,

$$
\begin{aligned}
a&\ge J(\alpha-\beta)^2 I(\alpha,\beta),\\
I(\alpha,\beta)&=\int_0^1\frac{1-t}{\alpha_t^2\beta_t}dt
 =\int_0^\infty\frac{du}{(1+\alpha u)^2(1+\beta u)},\\
\alpha I(\alpha,\beta)&=\int_0^1\frac{x\,dx}{c^2+(1-c^2)x}\ge\frac1{1+c}.
\end{aligned}
\tag{425.3}
$$

For $0<c<1$ the last integral equals $(1-c^2+2c^2\log c)/(1-c^2)^2$; its claimed lower bound reduces to $1-c^2+2c\log c\ge0$, already proved in §424. Its values at $c=0,1$ are $1,1/2$. Thus
$a\ge J(\sqrt\alpha-\sqrt\beta)^2(1+c)$, proving the Bures bound. The endpoint $p=1$ follows by continuity against the fixed supports.

Finally $(P-B)^2\le P+B-PB-BP$ gives $\operatorname{Tr}\sigma(P-B)^2\le2J$. Schatten Cauchy–Schwarz implies
$\|\rho-\mathcal R(X)\|_1\le(\alpha-\beta)\sqrt{2J}$, which gives the first trace coefficient in (425.1); trace-fidelity comparison gives the second. Neither step replaces the returned coherences by classical probabilities. $\square$

## 426. Finite-relative-entropy type-I limit

**Theorem 426.1 (separable normal extension).** Let $\rho,\sigma$ be commuting normal densities on a separable Hilbert space, with $\operatorname{supp}\rho\subseteq\operatorname{supp}\sigma$ and $D(\rho\Vert\sigma)<\infty$. Let $\Phi$ be CPTP on trace-class operators with normal unital adjoint and separable output. Then its actual normal supported ordinary Petz map satisfies

$$
d_{\rm B}^2(\rho,\mathcal R(\Phi\rho))
 \le2\{D(\rho\Vert\sigma)-D(\Phi\rho\Vert\Phi\sigma)\}.
\tag{426.1}
$$

The difference is finite by data processing. No bounded inverse of either reference is assumed.

Proof. First define the normal decoder rigorously. For $A\ge0$ bounded on $p_\sigma$, set

$$
\mathcal R^*(A)=S^{-1/2}\Phi(\sqrt\sigma A\sqrt\sigma)S^{-1/2}
\tag{426.2}
$$

as a quadratic form on $\operatorname{ran}\sqrt S$. For $0\le A\le cI$ its numerator lies between $0$ and $cS$, so the form extends uniquely to a bounded operator between $0$ and $cI$ on $q_S$. The same argument at every matrix size proves complete positivity, and $\mathcal R^*(I)=I$. If $A_k\uparrow A$ is bounded, then $\sqrt\sigma A_k\sqrt\sigma\to\sqrt\sigma A\sqrt\sigma$ in trace norm. Evaluating the forms on their dense domain proves $\mathcal R^*(A_k)\uparrow\mathcal R^*(A)$; thus the map is normal. Its predual is the required trace-norm contractive CPTP decoder. These form formulas also prove supported Petz composition by cancellation on dense ranges.

First take finite input and separable output. Let $Q_n\uparrow q_S$ be finite spectral projections of $S$. Let $C_n$ keep the $Q_n$ corner and send its complementary trace to an orthogonal flag. Its ordinary reverse $J_n$ at reference $S$ keeps that corner and prepares the normalized reference tail from the flag. A zero tail has zero flag probability and requires no preparation. Then

$$
J_nC_nS=S,\qquad J_nC_nX\longrightarrow X\quad\hbox{in trace norm}.
$$

The second assertion follows from $Q_nXQ_n\to X$ and vanishing tail trace. Data processing and lower semicontinuity sandwich the entropies:

$$
D(J_nC_nX\Vert S)\le D(C_nX\Vert C_nS)\le D(X\Vert S),
$$

so $D(C_nX\Vert C_nS)\to D(X\Vert S)$. Apply Theorem 424.1 to the finite-output channel $C_n\Phi$. Its ordinary reverse is $\mathcal R J_n$. Fidelity continuity and contractivity give (426.1) for finite input and arbitrary separable output.

For general input choose finite-rank joint spectral projections $P_m\uparrow p_\sigma$ of $\rho,\sigma$. Define $C_m^{\rm in}$ and $J_m^{\rm in}$ by the same corner/flag and reference-tail preparation construction. Set

$$
\rho_m=C_m^{\rm in}\rho,\quad\sigma_m=C_m^{\rm in}\sigma,\quad
\Phi_m=\Phi J_m^{\rm in},\quad X_m=\Phi J_m^{\rm in}\rho_m.
$$

The reduced densities commute, $J_m^{\rm in}\sigma_m=\sigma$, $\Phi_m\sigma_m=S$, and $X_m\to X$ in trace norm. Direct block substitution shows that the ordinary reverse of $J_m^{\rm in}$ at reference $\sigma_m$ is $C_m^{\rm in}$ on the supported carrier. Hence the ordinary reverse of $\Phi_m$ is $C_m^{\rm in}\mathcal R$. The already proved finite-input bound, followed by contraction under $J_m^{\rm in}$, gives

$$
\begin{aligned}
&d_{\rm B}^2(J_m^{\rm in}\rho_m,
 J_m^{\rm in}C_m^{\rm in}\mathcal R(X_m))\\
&\hspace{1cm}\le2\{D(\rho_m\Vert\sigma_m)-D(X_m\Vert S)\}.
\end{aligned}
\tag{426.3}
$$

The maps $J_m^{\rm in}C_m^{\rm in}$ converge pointwise in trace norm to the identity on the supported trace class, including nondiagonal operators. Contractivity therefore gives convergence of both left-hand states to $\rho,\mathcal R(X)$. The same entropy sandwich gives $D(\rho_m\Vert\sigma_m)\to D(\rho\Vert\sigma)$, while lower semicontinuity gives $D(X\Vert S)\le\liminf_mD(X_m\Vert S)$. Taking the limsup of the finite right-hand differences proves (426.1). This limit recovers the full returned state, rather than a pinched limit of it. $\square$

The argument does not assign a value to an $\infty-\infty$ entropy difference and does not address general type-III algebras.

## 427. Ordinary involution, actual benchmarks and two decision directions

**Lemma 427.1 (supported ordinary involution).** For an arbitrary finite-dimensional CPTP $\Phi$ and reference $\sigma$, let $S=\Phi\sigma$ and $\mathcal R=\mathcal R_{\sigma,\Phi}$. Then $\mathcal R(S)=\sigma$ and

$$
\mathcal R_{S,\mathcal R}=\Phi\big|_{p_\sigma}.
\tag{427.1}
$$

These are identities on the actual supported carriers, independent of the ambient reset choices. They also hold for the normal maps of §426.

Proof. The supported adjoint is (426.2). Substitute it into
$\mathcal R_{S,\mathcal R}(Z)=\sqrt S\,\mathcal R^*(\sigma^{-1/2}Z\sigma^{-1/2})\sqrt S$ and cancel on the positive supports. The residual $q_S$ projections disappear because $\Phi$ maps the supported input into $q_S$. Substitution of $S$ into (423.1) gives reference preservation. For the normal extension, duality in (426.2) gives, for every bounded $A\ge0$ on $q_S$,

$$
\mathcal R(\sqrt S A\sqrt S)=\sqrt\sigma\,\Phi^*(A)\sqrt\sigma.
$$

Indeed pairing with bounded $B\ge0$ gives $\operatorname{Tr}\mathcal R^*(B)\sqrt S A\sqrt S=\operatorname{Tr}\Phi(\sqrt\sigma B\sqrt\sigma)A$ by the defining forms. Applying the bounded-form definition of the second Petz adjoint to this identity yields $\mathcal R_{S,\mathcal R}^*(A)=p_\sigma\Phi^*(A)p_\sigma$. Taking preduals proves (427.1) without applying a bounded adjoint to an unbounded argument. No reset term survives on these supports. $\square$

**Theorem 427.2 (the same physical forward and reverse).** Use the actual environmental experiment of (421.1): $\Phi=T\otimes\mathrm{id}_R$, $X=\Phi\rho$, $S=\Phi\sigma$, retained marginals $P,Q$, and actual recomputed benchmarks $Y,Y_1$. Assume $[\rho,\sigma]=0$ and $[Y_1,S]=0$. Define the true one-copy losses

$$
a=D(\rho\Vert\sigma)-D(X\Vert S),\qquad
b=D(Y_1\Vert S)-D(Y\Vert\sigma).
\tag{427.2}
$$

For every $N\ge1$, put $\varepsilon_a=\min\{1,\sqrt{2Na}\}$ and $\varepsilon_b=\min\{1,\sqrt{2Nb}\}$. Then the fixed ordinary $\mathcal R$ exactly returns $Y_1$ to $Y$, the fixed physical $\Phi$ exactly sends $\rho$ to $X$, and

$$
\begin{aligned}
d_{\rm B}^2(\rho,\mathcal R(X))&\le2a,&
d_{\rm B}^2(Y_1,\Phi(Y))&\le2b,\\
\sup_{L\in\{\rho,Y\}}d_1(L^{\otimes N},\mathcal R^{\otimes N}(L_1^{\otimes N}))&\le\varepsilon_a,&
\sup_{L\in\{\rho,Y\}}d_1(L_1^{\otimes N},\Phi^{\otimes N}(L^{\otimes N}))&\le\varepsilon_b,
\end{aligned}
\tag{427.3}
$$

where $\rho_1=X$ and $Y_1$ is the recomputed benchmark, not a replacement by $\Phi(Y)$. Consequently, for source prior $\pi$ and any finite decision problem with losses in $[0,1]$,

$$
-(1-\pi)\varepsilon_b
 \le r_{\mathsf C_N}-r_{\mathsf O_N}
 \le\pi\varepsilon_a.
\tag{427.4}
$$

Each Bures bound separately needs only its corresponding commutation condition. Along $\Delta\downarrow0$ with $N\Delta=O(1)$, the two-sided comparison vanishes uniformly if $a,b=o(\Delta)$. The statement extends to separable type I when $D(\rho\Vert\sigma)$ and $D(Y_1\Vert S)$ are finite, with the benchmarks defined by the normal supported Petz maps for the retained partial traces.

Proof. The exact physical identity $\mathcal R(Y_1)=Y$ is proved in §421 by Petz composition and retention of $R$; the same supported composition proves it in type I. Thus $b\ge0$ is the actual loss of channel $\mathcal R$ at source/reference $(Y_1,S)$. Apply Theorem 424.1 to $(\rho,\sigma,\Phi)$ and to $(Y_1,S,\mathcal R)$; Lemma 427.1 identifies the latter's ordinary reverse as the original physical $\Phi$. Theorem 426.1 supplies the stated type-I applications. Fidelity multiplicativity gives product half-trace error at most $\sqrt{N d_{\rm B}^2}$, as in (421.4). Pull an original decision POVM back through $\mathcal R^{\otimes N}$: only its source conditional loss changes, giving the right-hand inequality of (427.4). Pull a compressed POVM back through $\Phi^{\otimes N}$: only its benchmark conditional loss changes, giving the left-hand inequality. These are one pair of physical channels for all $N$, priors and bounded losses. $\square$

For a two-likelihood input in either application, §425 replaces its $2a$ or $2b$ by $2a/(1+c)$ or $2b/(1+c)$, with that application's own likelihood ratio. In the retained-qubit strict-score test of Proposition 421.2, the sufficient margin is correspondingly $\sqrt{8a}< (\sqrt{6+\eta}-\sqrt{6+\eta/2})\sqrt\Delta$, or $2\sqrt{2a/(1+c)}$ in the two-likelihood case. The denominator remains the actual $\Delta_T=\Delta-a$. These estimates certify a specified compressor; they do not construct a uniformly bounded-output one.

**Proposition 427.3 (faithful retained-qubit forward drift).** There is a faithful commuting physical input for which both commutation conditions of Theorem 427.2 hold and $\Phi(Y)\ne Y_1$, hence $b>0$.

Proof. Take four orthogonal environmental flags $(j,\epsilon)$, $j=0,1$, $\epsilon=\pm1$, and a retained qubit with Pauli matrices $X_{\rm P},Z$. Set

$$
\begin{aligned}
\tau_{0,\epsilon}&=(I+\epsilon X_{\rm P}/4)/2,&
\tau_{1,\epsilon}&=(I+Z/2+\epsilon X_{\rm P}/4)/2,\\
\sigma&=\bigoplus_{j,\epsilon}\tfrac14\tau_{j,\epsilon},&
\rho&=\bigoplus_\epsilon\tfrac38\tau_{0,\epsilon}
       \ \oplus\ \bigoplus_\epsilon\tfrac18\tau_{1,\epsilon}.
\end{aligned}
\tag{427.5}
$$

Use the same flag order in both direct sums. The Bloch lengths are $1/4$ and $\sqrt5/4<1$, so every block is faithful; $\rho$ is blockwise proportional to $\sigma$. Let $\Phi$ discard the flags. Then
$S=Q=(I+Z/4)/2$, $X=P=(I+Z/8)/2$, and $Y_1=P$ commutes with $Q$. The actual original benchmark has blocks $\tfrac14\sqrt{\tau_{j,\epsilon}}L\sqrt{\tau_{j,\epsilon}}$, where
$L=Q^{-1/2}PQ^{-1/2}=\operatorname{diag}(9/10,7/6)$. Expansion of their first diagonal entries gives

$$
(\Phi(Y)-P)_{00}
 =-(L_0-L_1)\sum_{j,\epsilon}\tfrac14
       |(\sqrt{\tau_{j,\epsilon}})_{01}|^2
 =\frac4{15}\sum_{j,\epsilon}\tfrac14
       |(\sqrt{\tau_{j,\epsilon}})_{01}|^2>0.
\tag{427.6}
$$

The diagonal contribution before subtracting the off-diagonal squares is $L_0Q_{00}=P_{00}$. Each square-root off-diagonal entry is nonzero, since otherwise its square $\tau_{j,\epsilon}$ would be diagonal. Thus forward drift is physical even though the relevant input pairs commute. The second bound of (427.3) forces $b>0$. $\square$

## 428. Binary CQ pointwise optimality and its exact decoder scope

**Theorem 428.1 (binary classical-input ordinary inequality).** Let the input be the classical two-point algebra, with reference probabilities $(s,1-s)$, $0<s<1$, source $(p,1-p)$, $0\le p\le1$, and ordinary CQ preparation $\Phi(p)=p\tau_0+(1-p)\tau_1$ for arbitrary finite-dimensional quantum densities $\tau_0,\tau_1$. Set $S=\Phi(s)$, $X=\Phi(p)$ and $a=D(p\Vert s)-D(X\Vert S)$. If $q(t)$ is the first probability returned by the supported rotated Petz map of §391, then

$$
f(p,q(t))\le f(p,q(0))\quad(t\in\mathbb R),\qquad
-2\log f(p,q(0))\le a,\qquad d_{\rm B}^2(p,q(0))\le a.
\tag{428.1}
$$

The fixed ordinary decoder works for every $p$ simultaneously, with $N$-copy half-trace error at most $\min\{1,\sqrt{Na}\}$.

Proof. On $\operatorname{supp}S$ put $E=sS^{-1/2}\tau_0S^{-1/2}$, $A=E-sI$ and $c=(p-s)/(s(1-s))$. Then $0\le E\le I$, $\operatorname{Tr}SE=s$, $X=S^{1/2}(I+cA)S^{1/2}$, and direct adjoint substitution gives

$$
\begin{aligned}
q(t)&=s+cL(t),\\
L(t)&=\operatorname{Tr}A S^{1/2}S^{-it/2}A S^{it/2}S^{1/2}\\
 &=\sum_{ij}\sqrt{S_iS_j}|A_{ij}|^2
        \cos\bigl(t(\log S_i-\log S_j)/2\bigr)\le L(0).
\end{aligned}
\tag{428.2}
$$

Moreover $L(0)\le\operatorname{Tr}SA^2\le s(1-s)$ by AM–GM and $E^2\le E$. If $p>s$, this implies $q(t)\le q(0)\le p$; if $p<s$, it implies $q(t)\ge q(0)\ge p$. Bernoulli root fidelity $\sqrt{pq}+\sqrt{(1-p)(1-q)}$ increases toward $p$ on each side, including endpoints; the case $p=s$ is exact. This proves the pointwise assertion. The true integrated logarithmic-fidelity inequality (415.3) then yields $-2\log f(p,q(0))\le\int\beta(t)[-2\log f(p,q(t))]dt\le a$. Use $2(1-f)\le-2\log f$ and product fidelity for the other claims. The logarithmic constant is sharp: if $\tau_0=\tau_1$ and $p=1$, both sides are $-\log s$; the Bures-square ratio tends to one as $s\uparrow1$. $\square$

For orthogonally supported fixed densities $\sigma_0,\sigma_1$, the same statement concerns the actual ordinary Petz map of a quantum encoder if that encoder factors through their support labels: on that supported carrier it measures the two projections and prepares $\tau_0,\tau_1$. Direct substitution then returns $q(t)\sigma_0+(1-q(t))\sigma_1$; entropy and fidelity reduce exactly to the Bernoulli expressions. For a general quantum CPTP encoder on the same carrier, setting $\tau_i=\Phi(\sigma_i)$ still gives a common reverse that measures the effects $(E,I-E)$ and prepares $(\sigma_0,\sigma_1)$. It preserves $s\sigma_0+(1-s)\sigma_1$ and obeys (428.1) throughout this labelled simplex. Its equality to the given encoder's actual ordinary Petz map is not asserted without factorization. In that general case Theorem 425.1 applies directly to the full actual returned quantum state.

## 429. Final obstructions: three labels and scalar sparse rulers

**Proposition 429.1 (exact three-label pointwise obstruction).** The pointwise optimality in Theorem 428.1 fails already for a faithful three-label classical input with a physical qubit output.

Proof. Set $S=\operatorname{diag}(4/5,1/5)$, $s_i=1/3$, $e=1/6$ and

$$
E_1=I/3+eX_{\rm P},\quad E_2=I/3+eY_{\rm P},\quad
E_3=I/3-e(X_{\rm P}+Y_{\rm P}),\quad
\tau_i=3S^{1/2}E_iS^{1/2}.
$$

All effects and prepared densities are strictly positive, since $e\sqrt2<1/3$; they satisfy $\sum_iE_i=I$, $\operatorname{Tr}\tau_i=1$ and $\sum_i\tau_i/3=S$. For the faithful source $p=(1/2,1/3,1/6)$, its actual output is $S^{1/2}(I+eX_{\rm P}+(e/2)Y_{\rm P})S^{1/2}$. Parameterize the modular phase by $\theta$, choosing its sign so the $(X_{\rm P},Y_{\rm P})$ vector rotates counterclockwise. Direct evaluation gives

$$
q(0)=(16/45,31/90,3/10),\qquad
q'(0)=(-1,2,-1)/90,
$$

and therefore

$$
\left.\frac{d}{d\theta}\sum_i\sqrt{p_iq_i(\theta)}\right|_{0}
 =\frac{2\sqrt{30/31}-\sqrt{45/32}-\sqrt{5/9}}{180}>0.
\tag{429.1}
$$

For an exact sign check, $\sqrt{30/31}>98/100$, $\sqrt{45/32}<119/100$ and $\sqrt{5/9}<75/100$ follow by squaring; thus the numerator exceeds $2/100$. Since $S$ has distinct eigenvalues, $\theta$ is a nonzero linear reparameterization of the physical modular time. A sufficiently small positive phase strictly improves the ordinary root fidelity. This refutes the pointwise mechanism, without refuting Theorem 424.1 or deciding whether (428.1)'s entropy coefficient extends beyond the binary class. $\square$

**Proposition 429.2 (quadratic scalar-only obstruction).** For $M=2n$, $n\ge1$, there is a unit vector with $M$ distinct phases and a fixed binary POVM effect with spectrum in $[1/4,3/4]$ such that its scalar Hellinger point-evaluation ratio has order $M^2$.

Proof. Let $\Omega=\{0,\ldots,n-1\}\cup\{n,2n,\ldots,n^2\}$ and $z_\omega(t)=e^{it\omega}/\sqrt{2n}$. Let $E$ have diagonal $I/2$, cross-block entries $1/(4n)$, and all other off-diagonal entries zero. Its cross-block matrix has norm $1/4$, proving $I/4\le E\le3I/4$. The positive cross differences $jn-i$, $1\le j\le n$, $0\le i<n$, enumerate $1,\ldots,n^2$ once each; in particular $|\Omega-\Omega|=2n^2+1$. Consequently

$$
q(t)=\langle z(t),Ez(t)\rangle
 =\frac12+\frac1{4n^2}\sum_{k=1}^{n^2}\cos kt,
\qquad
\int_{-\pi}^{\pi}|q(t)-1/2|^2dt=\frac{\pi}{16n^2}.
\tag{429.2}
$$

For $H(t)=(\sqrt{q(t)}-\sqrt{1/2})^2$, $q(t)\in[1/4,3/4]$ makes $H(t)$ uniformly comparable to $|q(t)-1/2|^2$, whereas $H(0)=(\sqrt{3/4}-\sqrt{1/2})^2>0$ is independent of $n$. Periodicity replaces integration against $\beta$ on the line by its periodization on $[-\pi,\pi]$. That periodization is bounded above by its exponential tails and below by the positive minimum of $\beta$ on this interval. Thus

$$
\frac{H(0)}{\int_{\mathbb R}\beta(t)H(t)dt}=\Theta(n^2)=\Theta(M^2).
\tag{429.3}
$$

The complementary effect gives the same order for the full binary Hellinger sum. This rules out an $O(M)$ bound for the scalar POVM evaluation step alone. It is not a mixed-source lower bound coupling an actual ordinary Petz return to its actual discarded entropy; the pure-source leakage estimate in §416 and the commuting-input BKM coupling in §424 contain additional structure. $\square$

## 430. Provenance and remaining scope

The five proof inputs are repo-derived texts under `/Users/macstudio/omega/research/crossdomain-open-anchor-01a1da1d/petz-difference-spectrum-20261206/`, read directly for this implementation. Their filenames and SHA-256 digests are:

- `commuting-input-actual-ordinary.txt`: `428a9353a2b86a883c17ea1f05f1bf11c022de16f6693a65e591e7218635d0f6` (§424 and its physical application).
- `two-likelihood-actual-decoder.txt`: `083c824e090e5b755caefafa217d5665763df5fb1e12105a66f16432d5c018ef` (§425).
- `type-i-limit.txt`: `6ddd2dba389f976b8e1839569f271e603fec2f120a5c11da95166da5b7fed6f3` (§426).
- `two-sided-physical.txt`: `2e457ed4d3738209ee85ad93e89b9db1d1d2e248fd2430963cc65c9d0cf6ab33` (§427).
- `binary-cq-and-sparse-ruler.txt`: `b826fbeeb2af741b7b94c3297f5a54df9708f8b28b614cb0f39060f814f15e38` (§§428–429).

The task brief reports independent approvals for the finite commuting-input and two-likelihood proofs and the binary/sparse examples, and a separate audit still in progress for the type-I and two-sided proofs. This appendix does not treat that pending audit as completed or extend any source approval to the editorial implementation. No same-round peer output is used as a proof source. The only imported external recovery inequality used here is Junge, Renner, Sutter, Wilde and Winter, *Universal recovery maps and approximate sufficiency of quantum relative entropy*, [arXiv:1509.07127v3, Theorem 2.1, Eq. (17)](https://arxiv.org/abs/1509.07127v3), with the even logistic law and supported convention of §§391 and 415. The finite BKM proofs, normal limit, physical involution and examples are not attributed to that equation. Existing authorship and source licenses are preserved; no external priority claim is made.

The iteration reaches finite commuting-input recovery, its finite-relative-entropy separable type-I limit and conditional physical decision comparisons while retaining all returned coherences. It does not prove an $\infty-\infty$ extension, a type-III result, the stronger binary coefficient for general quantum CPTP input, or a quadratic lower bound for the actual mixed-source entropy problem. Uniformly bounded-output compression in the strict-excess class, a strict above-six seed and unrestricted $C(2)=6$ remain open. The new propositions remain outstanding ledger claims, without Lean/kernel verification, frozen coverage or official formal acceptance. The parent owns scope and integration; this worker owns this append and ingestion of this volume only.

## 追加锚（本行以下为增补区）

## 431. Actual trace bounds and likelihood sufficiency

Let $\rho,\sigma$ be finite-dimensional density matrices with $[\rho,\sigma]=0$ and $\operatorname{supp}\rho\subseteq p_\sigma=\operatorname{supp}\sigma$. Let $\Phi$ be any CPTP map, $X=\Phi(\rho)$, $S=\Phi(\sigma)$, and

$$
\mathcal R(Z)=\sqrt\sigma\,\Phi^*(S^{-1/2}ZS^{-1/2})\sqrt\sigma,
\qquad a=D(\rho\Vert\sigma)-D(X\Vert S).
$$

As in §423, all maps are restricted to the entire positive supports, inverse powers are supported inverses, and an arbitrary fixed reset completes $\mathcal R$ to an ambient CPTP map. Thus singular references are allowed, $\mathcal R(S)=\sigma$, and $\mathcal R(X)$ is a normalized state. Logarithms are natural and every trace norm below is unhalved. Resolve the likelihood into its distinct values:

$$
\begin{aligned}
A=\sigma^{-1}\rho&=\sum_i\lambda_iP_i,&
\sigma_i&=\sigma P_i,&s_i&=\operatorname{Tr}\sigma_i>0,\\
T_i&=\Phi(\sigma_i),&E_i&=S^{-1/2}T_iS^{-1/2},&
J_{ij}&=\operatorname{Tr}T_iE_j,\\
m&=\min_i\lambda_i,&M&=\max_i\lambda_i,&
H_J&=\frac12\sum_{ij}J_{ij}(\sqrt{\lambda_i}-\sqrt{\lambda_j})^2.
\end{aligned}
$$

Here $\lambda_i\ge0$, $\sum_i s_i\lambda_i=1$, and $0\le m\le1\le M$. The $E_i$ form a POVM on $\operatorname{supp}S$; §424 gives $J_{ij}=J_{ji}\ge0$, $\sum_jJ_{ij}=s_i$, and $1-f(\rho,\mathcal R(X))\le H_J\le a$.

**Lemma 431.1 (geometric contraction).** On the real space of supported Hermitian matrices define

$$
\langle F,G\rangle_\sigma=\operatorname{Tr}\sqrt\sigma F\sqrt\sigma G,
\qquad
K(F)=\Phi^*\!\left(S^{-1/2}\Phi(\sqrt\sigma F\sqrt\sigma)S^{-1/2}\right).
$$

Then $K$ is self-adjoint and $0\le K\le I$ for this inner product, and

$$
\|\rho-\mathcal R(X)\|_1^2
\le\|(I-K)A\|_\sigma^2
\le\langle A,(I-K)A\rangle_\sigma
=\frac12\sum_{ij}J_{ij}(\lambda_i-\lambda_j)^2.
\tag{431.1}
$$

Proof. For $U_F=S^{-1/4}\Phi(\sqrt\sigma F\sqrt\sigma)S^{-1/4}$, adjoint substitution gives $\langle F,KG\rangle_\sigma=\operatorname{Tr}U_FU_G$, proving self-adjointness and positivity. The map $K$ is completely positive and unital, hence contracts the operator norm on Hermitian matrices. Its real eigenvalues therefore lie in $[0,1]$, so $(I-K)^2\le I-K$. The actual residual is $\sqrt\sigma(I-K)A\sqrt\sigma$. A Hermitian trace-norm dual witness $\|F\|_\infty\le1$ satisfies $\|F\|_\sigma^2\le\operatorname{Tr}\sigma F^2\le1$, by scalar AM–GM in an eigenbasis of $\sigma$. Cauchy–Schwarz proves the first inequality. Finally $K(P_j)=\Phi^*(E_j)$, so expansion using $[A,\sigma]=0$, symmetry and the reference marginals of $J$ proves the last identity. $\square$

**Theorem 431.2 (arbitrary likelihoods with a relative cap).** In the above setting,

$$
\|\rho-\mathcal R(X)\|_1^2\le\frac{6M^2}{2M+m}\,a.
\tag{431.2}
$$

In particular $\rho\le2\sigma$ implies $\|\rho-\mathcal R(X)\|_1^2\le6a$. The coefficient in (431.2) tends to two when $m,M\to1$.

Proof. First suppose all likelihoods are positive. In the actual BKM variational comparison (424.4)–(424.6), retain $\min_i r_i(t)=1-t+tm$ in place of $1-t$. The nonnegative variational losses then give

$$
\begin{aligned}
a&\ge\frac12\sum_{ij}J_{ij}(\lambda_i-\lambda_j)^2 I_m(\lambda_i,\lambda_j),\\
I_m(x,y)&=\int_0^\infty\frac{1+mu}{(1+xu)^2(1+yu)^2}\,du
\ge\int_0^\infty\frac{1+mu}{(1+Mu)^4}\,du
=\frac{2M+m}{6M^2}.
\end{aligned}
$$

The substitution is $u=t/(1-t)$; the Bregman weight before substitution is $(1-t)(1-t+tm)$. Combining with (431.1) proves the claim. For zero likelihoods use $(1-\varepsilon)\rho+\varepsilon\sigma$: the supports and $J$ stay fixed, $m,M$ converge to their stated values, and both actual divergences and the recovered state are continuous. This also avoids assigning an integral to a coincident zero pair. $\square$

**Theorem 431.3 (cap-free two-likelihood trace bound).** If $A$ has at most two values, then

$$
\|\rho-\mathcal R(X)\|_1^2
\le C_*a,\qquad C_*=\frac83\left(1+\frac4{\sqrt{13}}\right)<6.
\tag{431.3}
$$

Proof. A single likelihood, or a group of zero reference mass, gives $\rho=\sigma$ and exact recovery. Otherwise write $A=\beta I+(\alpha-\beta)P$ with $\alpha>\beta\ge0$, $s=\operatorname{Tr}\sigma P\in(0,1)$, $p=\alpha s$, $c=\sqrt{\beta/\alpha}$ and $J=\operatorname{Tr}\sigma P(I-K(P))$, the single cross weight between the groups. The actual two-likelihood BKM comparison (425.3), including its zero-likelihood limit, says

$$
a\ge\frac{J(\alpha-\beta)^2}{\alpha(1+c)}.
$$

Lemma 431.1 gives $\|\rho-\mathcal R(X)\|_1^2\le(\alpha-\beta)^2J$. For a second estimate put $\omega=\sigma P/s$ and $\Gamma=\mathcal R\Phi(\omega)$. These are densities, $P\Gamma P\le\omega$ because $\mathcal R\Phi(\sigma P)\le\sigma$, and

$$
\rho-\mathcal R(X)=(\alpha-\beta)s(\omega-\Gamma),
\qquad r=\operatorname{Tr}(I-P)\Gamma=J/s\in[0,1].
$$

Thus $\|\omega-P\Gamma P\|_1=r$. For any density $\tau$ with $\operatorname{Tr}(I-P)\tau=r$, one has $\|\tau-P\tau P\|_1\le\sqrt{4r-3r^2}$. For a pure state the nonzero two-dimensional block of the difference is $\left(\begin{smallmatrix}0&\sqrt{r(1-r)}\\\sqrt{r(1-r)}&r\end{smallmatrix}\right)$, with that trace norm; convexity and concavity of $r\mapsto\sqrt{4r-3r^2}$ prove the mixed case. The triangle inequality and Cauchy–Schwarz on $(\sqrt{3r},\sqrt{4-3r})$ and $(1/\sqrt3,1)$ give

$$
\|\omega-\Gamma\|_1^2
\le r\bigl(\sqrt r+\sqrt{4-3r}\bigr)^2
\le\frac{16}{3}r.
$$

Consequently the squared residual is at most $(16/3)s(\alpha-\beta)^2J$. Combining the two estimates with the entropy comparison bounds it by $(1+c)\min\{\alpha,Lp\}a$, where $L=16/3$. If $c=0$, normalization gives $p=1$, and the coefficient is at most $L$. If $c>0$, normalization gives $\alpha=p+(1-p)/c^2$, so the increasing affine function $Lp$ and the decreasing one $p+(1-p)/c^2$ cross at $p=[1+(L-1)c^2]^{-1}$. Hence

$$
(1+c)\min\{\alpha,Lp\}
\le\frac{16(1+c)}{3+13c^2}
\le\frac83\left(1+\frac4{\sqrt{13}}\right).
$$

The last maximum on $[0,1]$ occurs at $c=4/\sqrt{13}-1$. Finally $4/\sqrt{13}<5/4$, since $256<325$, proves $C_*<6$. All estimates concern the full actual returned state. $\square$

**Theorem 431.4 (exact and quantitative likelihood sufficiency).** For the distinct likelihood groups above, the following are equivalent: $a=0$; $\mathcal R(X)=\rho$; $H_J=0$; $J_{ij}=0$ for $i\ne j$; the supports of the $T_i$ are mutually orthogonal; and the same ordinary map exactly recovers every class mixture,

$$
\mathcal R\Phi\left(\sum_i w_i\frac{\sigma_i}{s_i}\right)
=\sum_i w_i\frac{\sigma_i}{s_i}
\qquad(w_i\ge0,\ \sum_iw_i=1).
\tag{431.4}
$$

In this case the fixed output POVM $(E_i)$ perfectly distinguishes the class preparations $T_i/s_i$. For at least two groups define

$$
g=\min_{i\ne j}|\sqrt{\lambda_i}-\sqrt{\lambda_j}|>0,
\qquad
g_{\rm rel}^2=\min_{i<j}\frac{(\sqrt{\lambda_i}-\sqrt{\lambda_j})^2}{\lambda_i+\lambda_j}>0.
$$

The same POVM, without an exactness assumption, has reference and source misclassification probabilities respectively bounded by

$$
\sum_{i\ne j}J_{ij}\le\frac{2a}{g^2},
\qquad
\sum_{i\ne j}\lambda_iJ_{ij}\le\frac{a}{g_{\rm rel}^2}.
\tag{431.5}
$$

Proof. The sandwich $1-f\le H_J\le a$ shows that $a=0$ implies exact recovery and $H_J=0$. Conversely exact recovery, together with $\mathcal R(S)=\sigma$, gives $a=0$ by data processing in both directions. Distinct likelihoods make $H_J=0$ equivalent to all off-diagonal $J_{ij}$ vanishing. Write $U_i=S^{-1/4}T_iS^{-1/4}\ge0$. Since $J_{ij}=\operatorname{Tr}U_iU_j$, vanishing is equivalent to pairwise orthogonal supports of the $U_i$. Their support projections then commute with $\sum_iU_i=S^{1/2}$, so multiplication by $S^{1/4}$ preserves each support, giving orthogonal supports of the $T_i$. Conversely orthogonal $T_i$ reduce $S$ and give $J_{ij}=0$ directly.

When these conditions hold, $\langle P_i,(I-K)P_i\rangle_\sigma=s_i-J_{ii}=0$ and $I-K\ge0$, hence $K(P_i)=P_i$. Thus $\mathcal R(T_i)=\sigma_i$, proving (431.4) by linearity; (431.4) in turn recovers $\rho$ by choosing $w_i=\lambda_i s_i$. Also $\operatorname{Tr}(T_i/s_i)E_j=J_{ij}/s_i=\delta_{ij}$. Finally $H_J=\sum_{i<j}J_{ij}(\sqrt{\lambda_i}-\sqrt{\lambda_j})^2\le a$ and symmetry give both bounds in (431.5). The label priors are $s_i$ for the reference and $\lambda_i s_i$ for the source. A zero likelihood is included among the distinct groups; arbitrary mixtures in (431.4) use the fixed states $\sigma_i/s_i$. $\square$

For the actual retained partial trace $\Phi=\operatorname{Tr}_E$, put $P_R=\operatorname{Tr}_E\rho$ and $Q_R=\operatorname{Tr}_E\sigma$. Then $a=\Delta=D(\rho\Vert\sigma)-D(P_R\Vert Q_R)$ and the returned state in (431.2)–(431.3) is exactly the ordinary benchmark $Y=\sqrt\sigma[I_E\otimes Q_R^{-1/2}P_RQ_R^{-1/2}]\sqrt\sigma$. Thus both trace bounds and the likelihood sufficiency statement apply to this physical experiment in every retained dimension under the stated commuting-input hypotheses.

## 追加锚（本行以下为增补区）

## 432. High-affinity trace control without a likelihood cap

This continuation starts from Theory revision `cd4cb644f6df0e3ba439077974053735207ecd89` and uses exactly the supported decoder $\mathcal R$, geometric operator $K$, transitions $J_{ij}$ and actual loss $a$ of §431. Until the normal extension in §434, densities are finite dimensional, $[\rho,\sigma]=0$, $\operatorname{supp}\rho\subseteq p_\sigma$, and $\Phi$ is an arbitrary CPTP map. Inverse powers act on the full positive supports, logarithms are natural, and trace norms are unhalved. Put $e=\|\rho-\mathcal R(X)\|_1$ and

$$
t=f(\rho,\sigma)=\operatorname{Tr}\sqrt\rho\sqrt\sigma
 =\operatorname{Tr}\sigma\sqrt A,\qquad
t_6=\sqrt{\frac{2+\sqrt3}{4}}.
$$

**Theorem 432.1 (source-reference affinity sector).** If $t\ge1/\sqrt2$, then

$$
e^2\le C(t)a,\qquad C(t)=4\bigl(t+\sqrt{1-t^2}\bigr)^2.
\tag{432.1}
$$

In particular $t\ge t_6$ gives $e^2\le6a$, with no bound on the number of distinct likelihoods or on $M=\max_i\lambda_i$.

Proof. Write $B=\sqrt A$ and $h=\langle B,(I-K)B\rangle_\sigma=H_J\le a$. For a Kraus family $K_\ell$ of $\Phi$, use the supported matrices

$$
W_{\ell m}=\sqrt\sigma K_\ell^*S^{-1/2}K_m\sqrt\sigma.
$$

Direct substitution gives $W_{m\ell}=W_{\ell m}^*$, $\sum_{\ell m}W_{\ell m}W_{\ell m}^*=\sigma$ and $\sqrt\sigma K(F)\sqrt\sigma=\sum_{\ell m}W_{\ell m}FW_{\ell m}^*$. For $b\ge0$ let $U=B-bI$. The row amplitudes $V=(UW_{\ell m})_{\ell m}$ and $W=(W_{\ell m}U)_{\ell m}$ have marginals $\sigma U^2$ and $\sqrt\sigma K(U^2)\sqrt\sigma$, equal squared Hilbert–Schmidt norms

$$
m_b=\operatorname{Tr}\sigma U^2=1-2bt+b^2,
\qquad \|V-W\|_2^2=2\langle U,(I-K)U\rangle_\sigma=2h.
$$

Here $K(I)=I$ and $[U,\sigma]=0$. The difference-of-products estimate $\|VV^*-WW^*\|_1\le(\|V\|_2+\|W\|_2)\|V-W\|_2$ bounds the residual of $U^2$ by $\sqrt{8m_bh}$. Lemma 431.1 applied to $B$ bounds its linear residual by $\sqrt h$. Since $A=U^2+2bB-b^2I$,

$$
e\le\bigl[2b+\sqrt{8(1-2bt+b^2)}\bigr]\sqrt h.
$$

Choose $b=t-\sqrt{1-t^2}\ge0$. Then $m_b=2(1-t^2)$ and (432.1) follows. At $t=1$, $\rho=\sigma$ and recovery is exact. On $[1/\sqrt2,1]$, $C(t)=4+8t\sqrt{1-t^2}\le6$ precisely when $t\ge t_6$. $\square$

**Corollary 432.2 (four necessary conditions for strict above-six).** For commuting input and positive actual loss, $e^2/a>6$ requires all four conditions

$$
\#\{\lambda_i\}\ge3,\qquad M>2,\qquad t<t_6,\qquad 0<a<\frac12.
\tag{432.2}
$$

Proof. The first three follow from Theorems 431.3, 431.2 and 432.1. For $1/2\le a\le1$, §424 gives $f(\rho,\mathcal R(X))\ge1-a$, whence $e^2\le4(1-f^2)\le4(2a-a^2)\le6a$. For $a\ge1$, $e\le2$ suffices. For $\Phi=\operatorname{Tr}_E$, these are the actual score $\|\rho-Y\|_1^2/\Delta$ and actual discarded entropy $a=\Delta$. The conditions are necessary, not sufficient. $\square$

## 433. A uniform two-likelihood small-loss coefficient

**Theorem 433.1 (two levels at all joint rates).** If $A$ has at most two distinct values, then

$$
e^2\le\min\left\{C_*,\ 2\left(1+\frac2{\sqrt3}\right)+64\sqrt a\right\}a,
\qquad C_*=\frac83\left(1+\frac4{\sqrt{13}}\right).
\tag{433.1}
$$

The estimate is uniform as $a\to0$, including a zero lower likelihood, an escaping maximum likelihood, and arbitrary joint rates of the masses and transition weights.

Proof. Use precisely the two-level variables of Theorem 431.3: $\alpha>\beta\ge0$, $s=\operatorname{Tr}\sigma P$, $p=\alpha s$, $c=\sqrt{\beta/\alpha}$, $J=\operatorname{Tr}\sigma P(I-K(P))$ and $r=J/s$. Its actual entropy comparison and its two trace estimates, retaining the projected-state expression before maximizing, give

$$
\begin{aligned}
a&\ge pr(1-c)^2(1+c),\\
e^2&\le(1+c)\min\{\alpha,pL(r)\}\,a,\\
L(r)&=(\sqrt r+\sqrt{4-3r})^2
 \le\min\{16/3,\ 4+4\sqrt r\}.
\end{aligned}
\tag{433.2}
$$

If $c\ge3/4$, normalization gives $\alpha\le c^{-2}$, so the first coefficient is at most $(1+c)/c^2\le28/9$. If $p\le1/4$, the second coefficient is at most $8/3$. Otherwise $p>1/4$ and $c<3/4$, so (433.2) implies $r\le64a$ and $L(r)\le4+32\sqrt a$.

For $L\ge4$, intersect the two affine expressions in $p$ using $\alpha=p+(1-p)/c^2$ when $c>0$; at $c=0$, $p=1$ and the coefficient is at most $L$. Thus

$$
\begin{aligned}
(1+c)\min\{\alpha,Lp\}&\le\frac{L(1+c)}{1+(L-1)c^2},\\
C(L):=\max_{0\le c\le1}\frac{L(1+c)}{1+(L-1)c^2}
 &=\frac L2\left(1+\sqrt{\frac L{L-1}}\right).
\end{aligned}
$$

The maximum occurs at $c=\sqrt{L/(L-1)}-1$. The derivative of the expression being maximized with respect to $L$ is $(1+c)(1-c^2)/[1+(L-1)c^2]^2\le2$. Hence $C(4+32\sqrt a)\le C(4)+64\sqrt a$, with $C(4)=2(1+2/\sqrt3)$. The other two cases already have smaller coefficients. Combine with (431.3). At $a=0$, Theorem 431.4 gives exact recovery. $\square$

## 434. Two separate tail flags preserve the normal experiment

**Theorem 434.1 (supported normal two-level extension).** Inequality (433.1), including its finite-loss coefficient $C_*$, holds for commuting normal densities on a separable type-I input, separable output, and a trace-class CPTP encoder $\Phi$ with normal unital adjoint, provided $\operatorname{supp}\rho\subseteq\operatorname{supp}\sigma$ and $A$ has at most two finite likelihood values on that support. Use the normal supported ordinary Petz map defined by (426.2), without assuming bounded reference inverses. The finite-entropy prerequisite $D(\rho\Vert\sigma)<\infty$ is automatic here since $D(\rho\Vert\sigma)=\sum_i\lambda_i s_i\log\lambda_i$, with $0\log0=0$. Data processing makes $D(X\Vert S)$ finite as well, so $a$ is an actual finite difference.

Proof. For finite input and separable output, use the spectral output corner/flag maps $C_n,J_n$ of §426. They satisfy $J_nC_nS=S$, $J_nC_nX\to X$ in trace norm, and $D(C_nX\Vert C_nS)\to D(X\Vert S)$. The reverse of $C_n\Phi$ is $\mathcal R J_n$. Apply (433.1) to this finite experiment and pass to the limit by trace-norm contractivity and continuity. Neither likelihood value at the input changes.

For general input a single likelihood gives exact recovery; otherwise let $P_1,P_2$ be its nonempty likelihood groups. Inside each choose finite joint spectral corners $F_{i,m}\uparrow P_i$, and put $F_m=\sum_iF_{i,m}$. Compress to the whole kept corner $F_m$, retaining its cross-group matrix entries, and assign a separate flag $|i,\mathrm{tail}\rangle$ to every nonzero reference tail in $P_i-F_{i,m}$. Explicitly, the compression and preparation are

$$
\begin{aligned}
C_m(Z)&=F_mZF_m\ \oplus\!\sum_i
 \operatorname{Tr}((P_i-F_{i,m})Z)|i,\mathrm{tail}\rangle\langle i,\mathrm{tail}|,\\
J_m(W)&=W_{\mathrm{kept}}+\sum_i
 \langle i,\mathrm{tail}|W|i,\mathrm{tail}\rangle\,
 \frac{\sigma(P_i-F_{i,m})}{\operatorname{Tr}\sigma(P_i-F_{i,m})}.
\end{aligned}
\tag{434.1}
$$

Zero reference tails are omitted. These are CPTP maps on the supported carriers. For $\rho_m=C_m\rho$, $\sigma_m=C_m\sigma$ and $\Phi_m=\Phi J_m$, proportionality within each group gives the exact identities

$$
\begin{gathered}
J_m\rho_m=\rho,\qquad J_m\sigma_m=\sigma,\qquad
\Phi_m\rho_m=X,\qquad\Phi_m\sigma_m=S,\\
D(\rho_m\Vert\sigma_m)=D(\rho\Vert\sigma),\qquad a_m=a.
\end{gathered}
\tag{434.2}
$$

The reduced likelihoods are exactly the original ones, including zero. Supported Petz composition from (426.2) gives $\mathcal R_m=C_m\mathcal R$, since the ordinary reverse of $J_m$ at $\sigma_m$ is $C_m$. Apply the finite-input bound to $\Phi_m$ and then $J_m$ to its residual. Finally $J_mC_mZ\to Z$ in trace norm for every supported trace-class $Z$: $F_mZF_m\to Z$, and the sum of the absolute tail traces is bounded by the trace norm of the complementary compression, which tends to zero. Thus the lifted states tend to $\rho$ and the full $\mathcal R(X)$, with exactly the unchanged entropy $a$ on the right. No final pinching of the returned state is taken. $\square$

## 435. Exactly separated output blocks with two likelihoods each

**Theorem 435.1 (zero cross-flow, arbitrary total likelihood count).** In the finite-dimensional setup of §431, partition the distinct likelihood indices into classes $C$, each containing at most two indices. Suppose $J_{ij}=0$ whenever $i,j$ belong to different classes. Then

$$
\|\rho-\mathcal R(X)\|_1^2\le C_*a
\tag{435.1}
$$

with no bound on the total number of distinct likelihoods or classes. The output blocks may have arbitrary Hilbert-space dimension; the bound of two concerns the number of likelihood levels in each block.

Proof. Put $P_C=\sum_{i\in C}P_i$, $T_C=\sum_{i\in C}T_i$ and $U_C=S^{-1/4}T_CS^{-1/4}\ge0$. For distinct classes, $\operatorname{Tr}U_CU_D=\sum_{i\in C,j\in D}J_{ij}=0$, so $U_CU_D=0$. Since $\sum_CU_C=\sqrt S$, their orthogonal support projections $Q_C$ reduce $\sqrt S$ and its supported powers. Consequently $T_C$ has exactly support $Q_C$. The reference $\sigma P_C$ is faithful on $P_C$, so the Kraus support argument of §423 gives $K_\ell P_C=Q_CK_\ell P_C$. Thus the restriction $\Phi_C$ is a physical CPTP channel from $P_C$ to $Q_C$.

Write $s_C=\operatorname{Tr}\sigma P_C$, $p_C=\operatorname{Tr}\rho P_C$, and, when $p_C>0$, let $\widehat\sigma_C=\sigma P_C/s_C$ and $\widehat\rho_C=\rho P_C/p_C$. The normalized likelihoods are $(s_C/p_C)\lambda_i$, still at most two. The supported formula shows that $\mathcal R$ restricted to $Q_C$ is exactly the ordinary reverse $\mathcal R_C$ of $\Phi_C$ at $\widehat\sigma_C$: the factors $s_C$ in the input reference and output reference cancel. Hence, with $a_C=D(\widehat\rho_C\Vert\widehat\sigma_C)-D(\Phi_C\widehat\rho_C\Vert\Phi_C\widehat\sigma_C)$ and $e_C=\|\widehat\rho_C-\mathcal R_C\Phi_C(\widehat\rho_C)\|_1$,

$$
a=\sum_{C:p_C>0}p_Ca_C,\qquad
e=\sum_{C:p_C>0}p_Ce_C.
\tag{435.2}
$$

The classical relative entropy between the source masses $p_C$ and reference masses $s_C$ cancels exactly between input and output. Zero source-mass blocks contribute neither loss nor residual. The residual is an orthogonal block sum on the input; coherences inside each block remain intact. Apply $e_C^2\le C_*a_C$ and weighted Cauchy–Schwarz to prove (435.1), uniformly even when some source masses tend to zero. $\square$

## 436. A physical small-loss obstruction with vanishing trace score

**Proposition 436.1 (low affinity and unbounded quadratic-energy ratio).** There are commuting supported physical inputs with faithful reference, a two-dimensional environment and retained qubit, satisfying all four necessary conditions (432.2) for small parameter, for which $\Delta\to0$ and $E_J/\Delta\to\infty$, while the actual trace score tends to zero.

Proof. Let $0<\varepsilon<1$, $p=\sqrt\varepsilon$, $\tau=I_E/2$, $\eta_\varepsilon=\operatorname{diag}(\varepsilon,1-\varepsilon)$ and $\pi=|0\rangle\langle0|_E$. On $E\otimes R$, set

$$
\begin{aligned}
\sigma_\varepsilon&=\tfrac12\tau\otimes|0\rangle\langle0|_R
 +\tfrac12\eta_\varepsilon\otimes|1\rangle\langle1|_R,\\
\rho_\varepsilon&=(1-p)\tau\otimes|0\rangle\langle0|_R
 +p\pi\otimes|1\rangle\langle1|_R,\qquad
\Phi=\operatorname{Tr}_E.
\end{aligned}
\tag{436.1}
$$

These are normalized commuting densities, $\sigma_\varepsilon>0$ and $\operatorname{supp}\rho_\varepsilon\subseteq\operatorname{supp}\sigma_\varepsilon$. The actual output and ordinary return are

$$
\begin{aligned}
S&=I_R/2,&X&=\operatorname{diag}(1-p,p),\\
Y=\mathcal R(X)&=(1-p)\tau\otimes|0\rangle\langle0|_R
 +p\eta_\varepsilon\otimes|1\rangle\langle1|_R.
\end{aligned}
\tag{436.2}
$$

Both relative entropies are finite. Their exact values, with $d(p)=(1-p)\log(2(1-p))+p\log(2p)$, are

$$
D(\rho_\varepsilon\Vert\sigma_\varepsilon)=d(p)+p\log(1/\varepsilon),\qquad
D(X\Vert S)=d(p),\qquad
\Delta=p\log(1/\varepsilon),\qquad
\|\rho_\varepsilon-Y\|_1=2p(1-\varepsilon).
\tag{436.3}
$$

The three likelihoods on the reference support are $\lambda_0=2(1-p)$, $\lambda_+=2p/\varepsilon$ and $\lambda_-=0$. There is no transition between retained flags. The sole cross edge between distinct likelihood levels is $J_{+-}=\varepsilon(1-\varepsilon)/2$, by the actual definition $J_{ij}=\operatorname{Tr}T_iS^{-1/2}T_jS^{-1/2}$. Thus the quadratic energy in (431.1) satisfies

$$
\begin{aligned}
E_J&=\tfrac12\sum_{ij}J_{ij}(\lambda_i-\lambda_j)^2
 =\frac{2p^2(1-\varepsilon)}{\varepsilon}=2(1-\varepsilon),\\
\frac{E_J}{\Delta}&=\frac{2(1-\varepsilon)}{\sqrt\varepsilon\log(1/\varepsilon)}\longrightarrow\infty,
&\Delta&=\sqrt\varepsilon\log(1/\varepsilon)\longrightarrow0,\\
\frac{\|\rho_\varepsilon-Y\|_1^2}{\Delta}
 &=\frac{4\sqrt\varepsilon(1-\varepsilon)^2}{\log(1/\varepsilon)}\longrightarrow0.
\end{aligned}
\tag{436.4}
$$

Finally $t=\sqrt{(1-p)/2}+\sqrt{p\varepsilon/2}\to1/\sqrt2<t_6$. For sufficiently small $\varepsilon$ there are three distinct levels, $M=2/\sqrt\varepsilon>2$, $t<t_6$ and $0<\Delta<1/2$. The same exact physical family therefore lies inside all four necessary conditions, yet its score vanishes. It obstructs the intermediate estimate $E_J\le C\Delta$ for any uniform $C$, even at small loss and low source-reference affinity. It implies no counterexample to an unrestricted inequality for the actual trace residual; indeed (435.1) applies to its separate one-level and two-level retained blocks. $\square$

## 437. Sources and precise remaining scope

The independently reviewed source inputs are in `/Users/macstudio/omega/research/crossdomain-open-anchor-01a1da1d/petz-difference-spectrum-20261206`. The affinity sector and four necessary conditions in §432 use `commuting-affinity-trace-sector.txt`, SHA-256 `fdc0872b1a4dee199a41e0336f8b8f557357fac09c50fad26eb0f10a8234a20e`.

Sections 433–435 use `two-likelihood-small-loss-trace.txt`, SHA-256 `0b8c07ae53eda2db40f30946ee74c4816f31388e8e4b0d9f908ea197d053b3b0`, with the supported notation of §431 and normal definition (426.2). The separate input tail flags are essential to (434.2), which preserves both inputs, both encoded states and the exact discarded entropy.

Section 436 uses the second, low-affinity construction in `quadratic-energy-small-loss-obstruction.txt`, SHA-256 `0c33065387985c778bcc82317db580af3134ca9aad689c4da12d48c2d96576df`. These sections integrate the supplied source arguments; no new external literature priority or formal verification is asserted. The bounds concern actual channels and full ordinary returns, and the two-level small-loss estimate imposes no order of limits on its physical parameters. The normal extension requires the stated separable type-I, supported and finite-relative-entropy setup; it assigns no meaning to an infinite-minus-infinite entropy difference. The unrestricted optimal trace coefficient and the existence of an unrestricted strict above-six counterexample remain outstanding.

## 追加锚（本行以下为增补区）

## 438. Approximate likelihood blocks and the true entropy split

This batch appends to Theory `7e0ac43d222f1b858fc888254898e7b001a83475`. Sections 438–440 extend the exactly separated blocks of §435 to a quantitative comparison with the full ordinary return. Sections 441–442 give a joint obstruction to controlling that comparison by source cross flow and flag-forgetting entropy alone. Section 443 separately gives a retained-qubit obstruction for source flow alone. Existing statements and manuscript bytes are preserved.

**Definition 438.1 (physical blocks and ordinary maps).** Let $\rho,\sigma$ be finite-dimensional density matrices with $[\rho,\sigma]=0$ and $\operatorname{supp}\rho\subseteq\operatorname{supp}\sigma$, and let $\Phi$ be a CPTP channel. Work on $\mathcal H=\operatorname{supp}\sigma$ and $\operatorname{supp}S$, where

$$
\begin{gathered}
A_{\rm lik}=\sigma^{-1/2}\rho\sigma^{-1/2}=\sum_i\lambda_iP_i,
\qquad S=\Phi(\sigma),\quad X=\Phi(\rho),\\
\sigma_i=\sigma P_i,\quad T_i=\Phi(\sigma_i),\qquad
J_{ij}=\operatorname{Tr}T_iS^{-1/2}T_jS^{-1/2},\\
a=D(\rho\Vert\sigma)-D(X\Vert S),\qquad
\mathcal R_0(Y)=\sqrt\sigma\,\Phi^*(S^{-1/2}YS^{-1/2})\sqrt\sigma.
\end{gathered}
\tag{438.1}
$$

The $\lambda_i$ are distinct, include zero when present, and the $P_i$ sum to $I_{\mathcal H}$. All negative powers are supported inverse powers. Partition the likelihood indices into nonempty classes $C$, and put

$$
\begin{gathered}
P_C=\sum_{i\in C}P_i,\quad \sigma_C=\sigma P_C,\quad \rho_C=\rho P_C,
\quad s_C=\operatorname{Tr}\sigma_C>0,\quad p_C=\operatorname{Tr}\rho_C,\\
S_C=\Phi(\sigma_C),\quad X_C=\Phi(\rho_C),\quad
M_C=\max_{i\in C}\lambda_i,\quad \Pi_C=\operatorname{supp}S_C,\\
\mathcal R_C(Y)=\sqrt{\sigma_C}\,\Phi^*(S_C^{-1/2}YS_C^{-1/2})\sqrt{\sigma_C},\\
\Gamma=\mathcal R_0(X),\qquad \Gamma_{\rm blk}=\sum_C\mathcal R_C(X_C).
\end{gathered}
\tag{438.2}
$$

Here $\mathcal R_C$ is the ordinary Petz map of the physical restricted channel from $P_C\mathcal H$ to $\Pi_C$, at reference $\sigma_C/s_C$. Indeed, if $K_\ell$ are Kraus matrices of $\Phi$, positivity of $S_C=\sum_\ell K_\ell\sigma_CK_\ell^*$ gives $\Pi_CK_\ell P_C=K_\ell P_C$. The restricted channel is CPTP, and the factors $s_C$ cancel from its ordinary inverse. It is trace preserving on $\Pi_C$; hence both returns in (438.2) have trace one. When $p_C=0$, positivity gives $\rho_C=X_C=0$ and that block contributes zero to the return.

**Proposition 438.2 (exact physical entropy decomposition).** For $p_C>0$, define the actual normalized block loss

$$
\begin{aligned}
a_C&=D(\rho_C/p_C\Vert\sigma_C/s_C)
       -D(X_C/p_C\Vert S_C/s_C),\\
a_{\rm in}&=\sum_{C:p_C>0}p_Ca_C,\qquad
b=D\left(\bigoplus_C X_C\,\middle\Vert\,\bigoplus_C S_C\right)-D(X\Vert S).
\end{aligned}
\tag{438.3}
$$

Then $a_C\ge0$, $b\ge0$, and $a=a_{\rm in}+b$. In particular $b$ is exactly the entropy discarded by forgetting the output block label; it is not the full discarded entropy $a$.

Proof. Orthogonal-block relative entropy gives

$$
\begin{aligned}
D(\rho\Vert\sigma)
 &=\sum_{p_C>0}p_CD(\rho_C/p_C\Vert\sigma_C/s_C)
   +\sum_{p_C>0}p_C\log(p_C/s_C),\\
D\left(\bigoplus_C X_C\,\middle\Vert\,\bigoplus_C S_C\right)
 &=\sum_{p_C>0}p_CD(X_C/p_C\Vert S_C/s_C)
   +\sum_{p_C>0}p_C\log(p_C/s_C).
\end{aligned}
\tag{438.4}
$$

Subtracting cancels the same mass term. The restricted channels give $a_C\ge0$, and the CPTP map summing the output flags gives $b\ge0$ by data processing. This proves the exact split, including zero source-mass blocks with the usual zero convention. All these finite supported relative entropies are finite. $\square$

## 439. Actual full-versus-blockwise Bures and trace bounds

**Theorem 439.1 (cap-weighted approximate blocks).** In Definition 438.1, without a bound on the number of likelihoods in a block, set

$$
\begin{aligned}
\ell_C&=\operatorname{Tr}S_C-\operatorname{Tr}S_CS^{-1/2}S_CS^{-1/2}
       =\sum_{i\in C,\,j\notin C}J_{ij},\\
q_C&=\sum_{i\notin C,\,j\in C}\lambda_jJ_{ij}
    =\operatorname{Tr}X_CS^{-1/2}(S-S_C)S^{-1/2},\\
q&=\sum_Cq_C,\qquad L=\sum_CM_C\ell_C.
\end{aligned}
\tag{439.1}
$$

These are nonnegative, $q\le L$, and the actual two states in (438.2) satisfy

$$
d_{\rm B}^2(\Gamma,\Gamma_{\rm blk})\le q+L\le2L,\qquad
\|\Gamma-\Gamma_{\rm blk}\|_1\le2\sqrt{q+L}.
\tag{439.2}
$$

Here $d_{\rm B}^2(U,V)=2(1-\|\sqrt U\sqrt V\|_1)$ and the trace norm is unhalved. The global state $\Gamma$ is the full original ordinary return, with its actual coherences.

Proof. On the positive supports define

$$
\begin{aligned}
W_{\ell r}&=\sqrt\sigma K_\ell^*S^{-1/2}K_r\sqrt\sigma,\\
W^C_{\ell r}&=\sqrt{\sigma_C}K_\ell^*S_C^{-1/2}K_r\sqrt{\sigma_C},\\
V&=[W_{\ell r}P_C\sqrt{A_{\rm lik}}]_{C,\ell,r},\qquad
U=[W^C_{\ell r}P_C\sqrt{A_{\rm lik}}]_{C,\ell,r}.
\end{aligned}
\tag{439.3}
$$

Kraus substitution gives $VV^*=\Gamma$, $UU^*=\Gamma_{\rm blk}$ and $\|V\|_2^2=\|U\|_2^2=1$. The source tags $C$ are in a common purification environment; they do not pinch the output state $VV^*$. The same substitution gives the physical identity

$$
\sum_{\ell,r}\|P_iW_{\ell r}P_j\|_2^2=J_{ij}.
\tag{439.4}
$$

Moreover $J_{ij}=J_{ji}\ge0$ and $\sum_jJ_{ij}=\operatorname{Tr}T_i$. These facts prove (439.1) and $q_C\le M_C\ell_C$ without a factor of two.

Split each tagged amplitude difference by the orthogonal left projections $P_C$ and $I-P_C$. The outside squared norm sums to exactly $q$ by (439.4). On $\Pi_C$ put

$$
\begin{gathered}
D_C=S_C^{-1/2}-\Pi_CS^{-1/2}\Pi_C,\qquad
E_C=\operatorname{Tr}X_CD_CS_CD_C,\\
G_C=\sqrt{S_C},\qquad H_C=\sqrt{S_C}S^{-1/2}\sqrt{S_C}.
\end{gathered}
\tag{439.5}
$$

Summing the inside squared norm first over $\ell$ and then over $r$ gives exactly $E_C$. Thus

$$
\|V-U\|_2^2=q+\sum_CE_C.
\tag{439.6}
$$

The singular inverse comparison needed here is only $0\le H_C\le G_C$. To prove it, apply inverse square-root order to $S+\varepsilon I\ge S_C+\varepsilon I$, sandwich by $\sqrt{S_C}$, then let $\varepsilon\downarrow0$. Both sandwiched limits exist on $\Pi_C$. This does not assert uncompressed order between the two Moore–Penrose inverse powers. Consequently

$$
\begin{aligned}
\operatorname{Tr}S_CD_CS_CD_C
 &=\operatorname{Tr}(G_C-H_C)^2\\
 &\le\operatorname{Tr}G_C^2-\operatorname{Tr}H_C^2=\ell_C,
\end{aligned}
\tag{439.7}
$$

because the difference of the right and left sides is $2\operatorname{Tr}H_C(G_C-H_C)\ge0$. Since $X_C\le M_CS_C$ and $D_CS_CD_C\ge0$, it follows that $E_C\le M_C\ell_C$. Now (439.6) is at most $q+L$. Vectorizing the two unit row amplitudes gives purifications, so Uhlmann's inequality gives $d_{\rm B}^2\le\|V-U\|_2^2$. Finally
$VV^*-UU^*=(V-U)V^*+U(V-U)^*$ and the Schatten Cauchy–Schwarz inequality give the trace bound in (439.2). No final source or return pinching enters either estimate. $\square$

## 440. The coefficient-six sector and commuting block references

**Corollary 440.1 (two likelihood values per block under small weighted flow).** Suppose every class $C$ contains at most two distinct likelihood values. With $C_*=(8/3)(1+4/\sqrt{13})<6$ from Theorem 431.3,

$$
\|\rho-\Gamma_{\rm blk}\|_1\le\sqrt{C_*a_{\rm in}},\qquad
\|\rho-\Gamma\|_1\le\sqrt{C_*a_{\rm in}}+2\sqrt{q+L}.
\tag{440.1}
$$

For $a>0$, either of the sufficient tests

$$
\begin{gathered}
\sqrt{C_*a_{\rm in}/a}+2\sqrt{(q+L)/a}\le\sqrt6,\\
\frac{q+L}{a}\le\eta_6,\qquad
\eta_6=\frac{(\sqrt6-\sqrt{C_*})^2}{4}
\end{gathered}
\tag{440.2}
$$

implies $\|\rho-\Gamma\|_1^2\le6a$. Strict inequality in either test gives a strictly below-six score. In particular $L\le\eta_6a/2$ suffices, and along every positive-loss sequence with $L=o(a)$,

$$
\limsup\frac{\|\rho-\Gamma\|_1^2}{a}\le C_*<6.
\tag{440.3}
$$

The number of blocks and the total number of distinct likelihood values may grow without bound. Each block still contains at most two distinct likelihood values for this trace application. Its Hilbert-space dimension and its positive likelihood ratio need not be bounded.

Proof. On each positive-mass block the normalized likelihoods are $(s_C/p_C)\lambda_i$, still at most two. Theorem 431.3 therefore bounds its normalized residual by $\sqrt{C_*a_C}$. The residual $\rho-\Gamma_{\rm blk}$ is an orthogonal input-block sum, whence

$$
\|\rho-\Gamma_{\rm blk}\|_1
\le\sqrt{C_*}\sum_{p_C>0}p_C\sqrt{a_C}
\le\sqrt{C_*\sum_{p_C>0}p_Ca_C}.
\tag{440.4}
$$

Use the triangle inequality and Theorem 439.1, then $a_{\rm in}\le a$ and $q\le L$. This proves all the asserted tests and the limit. They are additional small-flow hypotheses, not consequences of the mere existence of a two-likelihood-block partition. At $a=0$ ordinary Petz equality gives zero residual; the quotient tests are not used. At $L=0$, (439.6) gives $\Gamma=\Gamma_{\rm blk}$. In that case all cross $J_{ij}$ vanish: positive-cap blocks have $\ell_C=0$, and symmetry handles the possible single zero-only likelihood block. Thus §435 is recovered. For $\Phi=\operatorname{Tr}_E$, $a=\Delta$ and $\Gamma$ is exactly the actual ordinary benchmark of §431. $\square$

**Proposition 440.2 (source-flow-only estimate for commuting block references).** If $[S_C,S]=0$ for every $C$, then, without any assumption that $X_C$ commutes with $S$,

$$
E_C\le q_C,\qquad
d_{\rm B}^2(\Gamma,\Gamma_{\rm blk})\le2q,\qquad
\|\Gamma-\Gamma_{\rm blk}\|_1\le2\sqrt{2q}.
\tag{440.5}
$$

For blocks with at most two likelihoods, (440.1) correspondingly improves to $\|\rho-\Gamma\|_1\le\sqrt{C_*a_{\rm in}}+2\sqrt{2q}$.

Proof. On $\Pi_C$, set $R_C=S_C^{1/2}S^{-1}S_C^{1/2}$. Commutation and $S_C\le S$ give $0\le R_C\le I_{\Pi_C}$ and

$$
D_CS_CD_C=(I_{\Pi_C}-\sqrt{R_C})^2\le I_{\Pi_C}-R_C,
\tag{440.6}
$$

by the scalar inequality $(1-\sqrt r)^2\le1-r$ for $0\le r\le1$. The support of $X_C$ is contained in $\Pi_C$, and the exact flow in (439.1) is

$$
q_C=\operatorname{Tr}X_C(I_{\Pi_C}-R_C).
\tag{440.7}
$$

Taking the trace against the positive $X_C$ in (440.6) proves $E_C\le q_C$. Trace against a positive operator preserves this order without any commutation of $X_C$ with $S$ or $R_C$. Apply (439.6) and the same purification and trace arguments. $\square$

## 441. A signed zero-leakage direction with a square-root angle defect

The geometric ratio in this section is fixed at $1/2$; it is distinct from the physical source-flow quantity $q$. Here $A$ denotes the retained block reference constructed below, not $A_{\rm lik}$ in (438.1).

**Lemma 441.1 (interlacing, triangular square-root defect and signed log bound).** Fix $0<\kappa\le1/1000$ sufficiently small, independently of $m$, and let $m$ tend to infinity through multiples of eight. There are real $S>0$, $A=S-zz^*>0$ with $\operatorname{Tr}S=1$, and real unit vectors $v,w$, such that, with $g=S^{-1/2}z$ and $M=\sqrt A S^{-1/2}$,

$$
\begin{gathered}
g^*v=0,\qquad w=Mv,\qquad
\|vv^*-ww^*\|_1\ge\beta,\qquad \beta=\frac{\kappa}{32\sqrt{10}}>0,\\
0\le\langle v,(\log S-\log A)v\rangle\le\frac{C'\kappa}{m}.
\end{gathered}
\tag{441.1}
$$

Here $C'$ is absolute, and the trace separation holds for all sufficiently large $m$ after fixing $\kappa$.

Proof. Use exactly the interlacing products of published Theorem 418.1, rather than an approximation to its rank-one vector:

$$
\begin{gathered}
Z_m=\sum_{j=0}^{m-1}2^{-j},\quad s_j=2^{-j}/Z_m,\quad
S=\operatorname{diag}(s_j),\quad \delta=\kappa/m,\quad c=1-\delta,\\
z_j^2=\delta s_j\prod_{k\ne j}\frac{s_j-cs_k}{s_j-s_k},\quad z_j>0,
\qquad A=S-zz^*.
\end{gathered}
\tag{441.2}
$$

Interlacing $s_j>cs_j>s_{j+1}$ and $s_{m-1}>cs_{m-1}>0$ makes all the product ratios positive. The determinant identity (418.3) gives

$$
\frac{\det(\zeta I-A)}{\det(\zeta I-S)}
=\prod_j\frac{\zeta-cs_j}{\zeta-s_j},\qquad
\operatorname{spec}A=\{cs_j\},\quad
\operatorname{Tr}A=c,\quad \|z\|^2=\delta,\quad
\|g\|^2=1-c^m\le\kappa.
\tag{441.3}
$$

The uniform product bounds (418.4), with $H=\sum_{\ell\ge1}(2^\ell-1)^{-1}<\infty$, read

$$
\delta c^j e^{-2\delta H/c}\le g_j^2\le\delta c^j e^{\delta H}.
\tag{441.4}
$$

Since $c^j\ge1-\kappa$, they imply $\kappa/(2m)\le g_j^2\le2\kappa/m$ for sufficiently large $m$, with the stated fixed small $\kappa$.

Put $D=I-M$. The square-root resolvent formula, followed by Sherman–Morrison, gives the explicit nonsymmetric matrix

$$
D_{ij}=\frac1\pi\int_0^\infty
\frac{\sqrt t}{d(t)}
\frac{z_iz_j}{(s_i+t)(s_j+t)\sqrt{s_j}}\,dt,
\qquad d(t)=1-z^*(S+tI)^{-1}z\in[c^m,1]\subset[1-\kappa,1].
\tag{441.5}
$$

The right column normalization $\sqrt{s_j}$ is part of this formula. Removing $d(t)$ gives, by $\pi^{-1}\int_0^\infty\sqrt t/[(a+t)(b+t)]\,dt=(\sqrt a+\sqrt b)^{-1}$,

$$
(D_0)_{ij}=g_ig_j\frac{\sqrt{s_i}}{\sqrt{s_i}+\sqrt{s_j}},\qquad
0\le(D-D_0)_{ij}\le\frac{\kappa}{1-\kappa}g_ig_j.
\tag{441.6}
$$

For arbitrary vectors, domination by the positive rank-one matrix on their absolute values gives

$$
\|D-D_0\|\le\frac{\kappa^2}{1-\kappa},\qquad
\|D\|\le\frac{\kappa}{1-\kappa}.
\tag{441.7}
$$

This argument applies to these nonsymmetric matrices. Define the explicit triangular matrix $T_{ij}=g_ig_j\mathbf1_{i<j}$. Geometric spacing gives $|(D_0-T)_{ij}|\le g_ig_j2^{-|i-j|/2}$, including the diagonal. Because $g_ig_j\le2\kappa/m$, row and column Schur bounds yield

$$
\|D_0-T\|\le C_T\kappa/m
\tag{441.8}
$$

with an absolute $C_T$ (for example $C_T=5+4\sqrt2$). Only this explicit exponentially decaying error estimate is used; no general triangular-truncation norm bound is assumed.

Let $G_+=\sum_{j<m/2}g_j^2$ and $G_-=\sum_{j\ge m/2}g_j^2$. Each is at least $\kappa/4$, and $G_++G_-\le\kappa$. Define the signed vector

$$
y_j=\begin{cases}g_j,&j<m/2,\\-(G_+/G_-)g_j,&j\ge m/2,\end{cases}
\qquad v=y/\|y\|.
\tag{441.9}
$$

Then $g^*v=0$ exactly and $\|y\|^2=G_++G_+^2/G_-\le5\kappa$. For $m/4\le i<m/2$, the exact vanishing signed sum gives

$$
(Tv)_i=-\frac{g_i}{\|y\|}\sum_{j\le i}g_j^2,\qquad
|(Tv)_i|\ge\frac{\kappa}{8\sqrt{10m}},\qquad
\|Tv\|\ge\frac{\kappa}{16\sqrt{10}}.
\tag{441.10}
$$

Choose $\kappa$ fixed sufficiently small and then $m$ sufficiently large so that $\kappa/(1-\kappa)+C_T/m\le1/(32\sqrt{10})$. Equations (441.7)–(441.10) give $d:=\|Dv\|\ge\beta$. Exactly $M^*M=I-gg^*$, so $w=Mv$ is unit. Everything is real, and $\langle v,w\rangle=1-d^2/2>0$ since $\|D\|<1$. Thus

$$
\|vv^*-ww^*\|_1=2d\sqrt{1-d^2/4}\ge d\ge\beta.
\tag{441.11}
$$

Finally apply the log resolvent (418.5) to this signed $v$:

$$
b_0:=\langle v,(\log S-\log A)v\rangle
=\int_0^\infty\frac{|v^*(S+tI)^{-1}z|^2}{d(t)}\,dt\ge0.
\tag{441.12}
$$

After removing the denominator, the integral is $u^*G_mu$, where $u_j=g_jv_j$ and, exactly as in (418.6),

$$
(G_m)_{ij}=G((i-j)\omega),\quad
G(x)=x/\sinh x,\quad G(0)=1,\quad \omega=(\log2)/2.
\tag{441.13}
$$

Its operator norm is at most the finite row sum $C_G=\sum_{n\in\mathbb Z}G(n\omega)$. Since $\|u\|^2\le(2\kappa/m)\|v\|^2=2\kappa/m$,

$$
0\le b_0\le\frac{2C_G\kappa}{m(1-\kappa)}.
\tag{441.14}
$$

This proves (441.1). The integrand remains an absolute square for signed $v$; no entrywise-positive-vector lower estimate from §418 is being applied to that vector. $\square$

## 442. Joint small source flow and flag entropy with constant actual separation

**Theorem 442.1 (joint obstruction for the fixed ordinary map).** There are supported commuting finite input states, the actual environmental partial trace, and partitions into one block with two distinct likelihoods and one block with one, such that

$$
q_m\longrightarrow0,\qquad b_m\longrightarrow0,\qquad
\|\Gamma_m-\Gamma_{{\rm blk},m}\|_1\ge\beta/4,\qquad
d_{\rm B}^2(\Gamma_m,\Gamma_{{\rm blk},m})\ge\beta^2/64
\tag{442.1}
$$

for all sufficiently large $m$, with the fixed positive $\beta$ of Lemma 441.1. The retained dimension is $m$ and grows. Thus no dimension-independent modulus vanishing as $(q,b)\to(0,0)$ controls the comparison of these two actual ordinary returns.

Proof. Fix $\kappa$ and then take the sufficiently large multiples of eight from Lemma 441.1. Write $V=vv^*$, $W=ww^*$. For each fixed $m$ choose $h>0$ sufficiently small that $T_2=A-hV>0$, and set

$$
\begin{gathered}
T_1=hV,\quad T_2=A-hV,\quad T_3=zz^*,\qquad t=z/\sqrt\delta,\\
\sigma=T_1\oplus T_2\oplus T_3,\qquad
\rho_e=(1-e)V\oplus0\oplus e\,tt^*,\qquad \Phi=\operatorname{Tr}_E,
\end{gathered}
\tag{442.2}
$$

on a three-flag environment tensored with $\mathbb C^m$. The direct sum is the physical environment flag, not a new decoder. Both inputs are normalized, commute, and $\operatorname{supp}\rho_e\subseteq\operatorname{supp}\sigma$. The first and third reference flags use their actual rank-one supports. The retained reference is $S$ and the source image is $X_e=(1-e)V+e\,tt^*$. On the reference support the likelihoods are exactly

$$
\lambda_1=(1-e)/h,\qquad\lambda_2=0,\qquad\lambda_3=e/\delta.
\tag{442.3}
$$

They are distinct whenever $0<e<\delta/(h+\delta)$. Use $C=\{1,2\}$ and $D=\{3\}$. Then $S_C=A$, $X_C=(1-e)V$, $S_D=zz^*$ and $X_D=e\,tt^*$. The exact source flow from $C$ to $D$ is

$$
q_C=(1-e)\langle v,S^{-1/2}zz^*S^{-1/2}v\rangle
=(1-e)|g^*v|^2=0.
\tag{442.4}
$$

The other block has source mass $e$ and can leak at most that mass, so $0\le q\le e$. This is precisely the physical $J$-flow (439.1); total $q$ need not be identically zero when $e>0$.

At $e=0$, the flag-forgetting entropy in (438.3) is exactly

$$
b(0)=D(V\Vert A)-D(V\Vert S)
=\langle v,(\log S-\log A)v\rangle=b_0\le C'\kappa/m.
\tag{442.5}
$$

For each fixed $m$ this entropy is continuous in $e\downarrow0$ on the fixed reference supports, including the vanishing source eigenvalues with $0\log0=0$. This continuity is used separately at each $m$, not uniformly across dimensions.

The normalized block map, whose reference mass cancels as in (438.2), is

$$
\mathcal R_C(Y)=\bigoplus_{i=1,2}\sqrt{T_i}A^{-1/2}YA^{-1/2}\sqrt{T_i}.
\tag{442.6}
$$

At $e=0$, the global ordinary return is exactly $\mathcal R_C(W)\oplus0$, while the blockwise ordinary return is $\mathcal R_C(V)\oplus0$. Indeed $A^{-1/2}w=S^{-1/2}v$, and (442.4) makes the global third-flag block zero. Thus the angle defect is present in actual returned density matrices.

It remains to retain that defect through the physical $\mathcal R_C$. Its second-flag component is $F_hYF_h^*$ with $F_h=\sqrt{A-hV}A^{-1/2}$. At each fixed $m$, $F_h\to I$ as $h\downarrow0$. Therefore choose and fix a strictly positive $h_m$ small enough that $T_2>0$ and

$$
\|F_{h_m}(W-V)F_{h_m}^*\|_1\ge\tfrac12\|W-V\|_1\ge\beta/2.
\tag{442.7}
$$

The complete returned states are direct sums in these physical flags, so their full trace norm difference is at least the norm of this second-flag block. This uses an actual measurement retaining its quantum register, with no normalized postselection. Consequently the two actual returns at $e=0$ have trace separation at least $\beta/2$.

Now choose $e_m>0$, after $h_m$, small enough to satisfy all of

$$
e_m\le m^{-2},\qquad e_m<\frac{\delta}{h_m+\delta},\qquad
|b(e_m)-b(0)|\le m^{-2},\qquad
\|\Gamma_{e_m}-\Gamma_{{\rm blk},e_m}\|_1\ge\beta/4.
\tag{442.8}
$$

Such a choice exists by the fixed-$m$ entropy continuity just stated and continuity of the two fixed linear decoder maps in the source. Explicitly, their trace-preserving contractivity gives
$\|(\Gamma_e-\Gamma_{{\rm blk},e})-(\Gamma_0-\Gamma_{{\rm blk},0})\|_1\le4e$, so a further bound $e_m\le\beta/16$ already preserves (442.8)'s last inequality. There is no exchange of limits: fix small $\kappa$, then sufficiently large $m$, then $h_m$, then these finitely many continuity choices for $e_m$.

It follows that $q_m\le e_m\to0$ and $0\le b_m\le C'\kappa/m+m^{-2}\to0$, while the trace separation persists. For any two states, $\|U-V\|_1/2\le\sqrt{1-f(U,V)^2}$ and $d_{\rm B}^2(U,V)=2(1-f(U,V))\ge1-f(U,V)^2$. Hence $d_{\rm B}^2\ge\|U-V\|_1^2/4$, proving the last bound in (442.1). $\square$

The theorem concerns the original ordinary map at each physical reference and channel. It does not optimize over other reverse channels. Its $b$ is only the output flag-forgetting loss, and $a_{\rm in}$ is unrestricted; no conclusion that the full loss $a=a_{\rm in}+b$ tends to zero is asserted. The reference spectral floor and $h_m$ shrink, the source is supported but not faithful, and the retained dimension grows. These hypotheses do not refute a modulus allowed to depend on that dimension or on additional reference control. In contrast, the cap-weighted $L$ in Theorem 439.1 supplies control of the within-block angular change missing from $q,b$ alone. Proposition 440.2 remains valid under its commuting-reference hypothesis.

## 443. A separate retained-qubit source-flow-only witness

**Proposition 443.1 (fixed retained dimension for the $q$-only obstruction).** Without the commuting block-reference hypothesis, $q\to0$ alone need not make either distance between the full and blockwise ordinary returns vanish, even with a retained qubit and the same two-and-one likelihood partition. This proposition makes no claim that $b\to0$.

Proof. All matrices below are real. Set

$$
M=\begin{pmatrix}3/5&12/25\\0&4/5\end{pmatrix},\qquad
H=\begin{pmatrix}1&-12/5\\-12/5&6\end{pmatrix},\quad
F=HM,\quad G=H^{-1},\quad \bar S=F^{-2},\quad\bar U=G^2.
\tag{443.1}
$$

$H>0$ has trace $7$ and determinant $6/25$. Direct multiplication makes $F$ symmetric with positive leading minor and determinant, so $F>0$. Moreover

$$
I-M^*M=\begin{pmatrix}16/25&-36/125\\-36/125&81/625\end{pmatrix}\ge0,
\qquad M=GF,
\tag{443.2}
$$

and congruence by $F^{-1}$ gives $\bar U\le\bar S$. The unit vectors $v=(9,20)^{\mathsf T}/\sqrt{481}$ and $w=(15,16)^{\mathsf T}/\sqrt{481}$ satisfy $Mv=w$ and $(I-M^*M)v=0$. Put $\varepsilon_0=1/100$, $Z=\operatorname{Tr}\bar S$, and

$$
T_1=\varepsilon_0vv^*/Z,\qquad
T_2=(\bar U-\varepsilon_0vv^*)/Z,\qquad
T_3=(\bar S-\bar U)/Z.
\tag{443.3}
$$

These are nonzero positive semidefinite matrices: $\bar U\ge I/49$ because the largest eigenvalue of $H$ is less than its trace $7$, and $\varepsilon_0<1/49$; (443.2) also shows $T_3$ has rank one. Use the three-flag physical reference $\sigma=\bigoplus_iT_i$ and source
$\rho_e=(1-e)vv^*\oplus0\oplus eT_3/\operatorname{Tr}T_3$, with $\Phi=\operatorname{Tr}_E$. These supported inputs commute. For sufficiently small positive $e$ the likelihoods $(1-e)Z/\varepsilon_0$, $0$ and $e/\operatorname{Tr}T_3$ are distinct. Use blocks $C=\{1,2\}$ and $D=\{3\}$, so $S=\bar S/Z$, $S_C=\bar U/Z$ and $S_C^{1/2}S^{-1/2}=GF=M$.

The first block's exact outgoing source flow is

$$
q_C=(1-e)\langle v,S^{-1/2}T_3S^{-1/2}v\rangle
=(1-e)\langle v,(I-M^*M)v\rangle=0.
\tag{443.4}
$$

The other block contributes at most $e$, so $q\le e\to0$. Measure the first physical environment flag of the returned states. At $e=0$ its blockwise and global probabilities are respectively

$$
p_{\rm blk}=\varepsilon_0|v^*Hv|^2,\qquad
p_{\rm full}=\varepsilon_0|v^*Fv|^2
=\varepsilon_0|v^*Hw|^2,
\quad v^*Hv=\frac{1617}{481},\quad v^*Hw=\frac{4947}{5\cdot481}.
\tag{443.5}
$$

Their difference $d_0=|p_{\rm blk}-p_{\rm full}|$ is strictly positive. The physical measurement bounds the unhalved trace norm below by $2d_0$ at $e=0$, and hence the squared Bures distance below by $d_0^2$. Both decoder maps are fixed and linear as $e\to0$, so the lower bounds persist in the limit. This independently verifies the stated fixed-qubit witness by exact matrix identities. It controls only the scope of a $q$-only estimate; the stronger joint small-$(q,b)$ obstruction is Theorem 442.1 with growing retained dimension. $\square$

## 444. Source attribution and remaining quantifiers

The supplied proof sources are in `/Users/macstudio/omega/research/crossdomain-open-anchor-01a1da1d/petz-difference-spectrum-20261206`. Sections 438–440 use `approximate-likelihood-blocks.txt`, SHA-256 `3142e8e23945a727ec14d6f72c9e18d2813c8aadb2de85b8932a307dddbdb0a9`, with its independently audited support conventions, exact entropy split and endpoint qualification for the coefficient-six test. Proposition 440.2 records the commuting-block-reference specialization using the exact source flow; it imposes no commutation on $X_C$.

Sections 441–442 use the independently audited `joint-flow-entropy-obstruction.txt`, SHA-256 `cd826d12638a13368cd972d170fce744a0660fa8183ea3eece8ff36de0bbc83f`, preserving the signed direction, square-root triangular proof, exact products and determinant identity of Theorem 418.1, uniform product estimates (418.4), and log convolution (418.5)–(418.6). Section 443 uses the independently verified `source-flow-only-obstruction.txt`, SHA-256 `01864cefca285bc286eb3c7c8f8893e59f5d650f24869f4436ae5d3fad2d5b70`; its exact identities are also given above. No separate entropy-only witness is needed for the joint conclusion.

All these arguments have status `repo-derived`, with no external priority claim. This batch integrates the supplied proof sources in the assigned Theory worktree. The positive trace application keeps at most two distinct likelihood values in each block, even as the total count of blocks and likelihood values grows. The joint obstruction concerns $q$ and the flag-forgetting $b$, not a small full discarded entropy or an optimized recovery map. The unrestricted optimal trace coefficient and existence of a true strict above-six example remain outstanding. No Lean/kernel verification, frozen coverage or official formal acceptance is asserted; these are active ledger claims. The parent owns integration and publication.

## 追加锚（本行以下为增补区）

## 445. Entropy control at bounded retained dimension

**Theorem 445.1 (per-block modular difference count).** In Definition 438.1, let $\mathcal P$ pinch by the input projections $P_C$. For each block let $\Omega_C$ consist of the real numbers $(\log r-\log s)/2$ with $r\in\operatorname{spec}_+(S_C)$ and $s\in\operatorname{spec}_+(S)$. Put $D_* = \max_C |\Omega_C-\Omega_C|$. Then

$$
d_{\mathrm B}(\Gamma,\Gamma_{\mathrm{blk}})
\le \sqrt{2q}+\sqrt{48D_* b}.
$$

The unhalved trace distance is at most twice the right-hand side. If $\Phi=\Phi\mathcal P$, both bounds hold with the term $\sqrt{2q}$ deleted. If the output dimension is $d$, then $D_*\le[d(d-1)+1]^2\le d^4$ independently of the number of blocks.

Proof. Flag the input blocks by the channel $\Phi_+(Z)=\bigoplus_C\Phi(P_C ZP_C)$ and let $\Pi$ forget this flag by summing the blocks. The actual flagged outputs are $X_+=\bigoplus_C X_C$ and $S_+=\bigoplus_C S_C$. The actual discard under $\Pi$ is $b=D(X_+\Vert S_+)-D(X\Vert S)$. Since $\Pi\Phi_+=\Phi\mathcal P$, the ordinary Petz map of $\Pi\Phi_+$ at $\sigma$ is $\mathcal P\mathcal R_0$. Composition makes its return on $X$ equal to $\mathcal R_{\sigma,\Phi_+}\mathcal R_{S_+,\Pi}(X)$. The same map $\mathcal R_{\sigma,\Phi_+}$ applied to $X_+$ gives $\Gamma_{\mathrm{blk}}$. Monotonicity of fidelity therefore bounds $d_{\mathrm B}(\mathcal P\Gamma,\Gamma_{\mathrm{blk}})$ by $d_{\mathrm B}(\mathcal R_{S_+,\Pi}(X),X_+)$.

For each $C$ the rotated Petz block for the flag-forgetting map has amplitude $S_C^{(1+it)/2}S^{-(1+it)/2}\sqrt X$. Choose a single fidelity-attaining measurement at $t=0$ in each block. To find it, normalize the two operators in that block separately when they both have positive trace. The measured affinity rescales by the square root of the product of their masses. A zero-mass block permits any measurement. Label the outcomes by $C$ to obtain a fixed measurement attaining the fidelity of the direct sums. Its outcome probabilities in block $C$ have frequencies in $\Omega_C-\Omega_C$. The integrated Hellinger square under the logistic law is at most $b$ by (415.3) for $\Pi$ and fidelity monotonicity. Lemma 417.1 applies to every outcome. Summing gives $d_{\mathrm B}^2(\mathcal R_{S_+,\Pi}(X),X_+)\le48D_* b$. The count bound follows by taking a difference of two differences: the input log spectrum and the output log spectrum each have at most $d(d-1)+1$ distinct differences.

For the coherence term use the tagged global amplitudes $V_{C,\ell m}=W_{\ell m}P_C\sqrt{A_{\rm lik}}$. Add a tag $D$ to the purifying carrier. A purification of $\mathcal P\Gamma$ has components $P_DV_{C,\ell m}$ under the tag $(D,C,\ell,m)$. A purification of $\Gamma$ places the whole $V_{C,\ell m}$ in the matching tag $(C,C,\ell,m)$, leaving the other components zero. Both have squared norm one. Their overlap is $\sum_{C,\ell,m}\|P_C V_{C,\ell m}\|_2^2=1-q$. Hence $d_{\mathrm B}^2(\Gamma,\mathcal P\Gamma)\le2q$. If $\Phi=\Phi\mathcal P$, its adjoint has block-diagonal image and the coherence term is zero. Apply the Bures triangle inequality and the trace–fidelity inequality. $\square$

**Corollary 445.2 (matching difference-count order on the retained family).** The joint-obstruction family gives $D_*=4m-3$, $b=\Theta(1/m)$ and $d_{\mathrm B}^2(\Gamma,\Gamma_{\mathrm{blk}})/b=\Theta(D_*)$.

Proof. The actual flag partial trace annihilates the off-block matrices. Its geometric block and global spectra are $\{cs_i\}$ and $\{s_i\}$, so their modular differences form one arithmetic progression of $2m-1$ values with difference count $4m-3$. The rank-one block has counts $m$ and $2m-1$. Theorem 445.1 applies without a coherence term. The joint-obstruction proof gives an upper bound of order $1/m$ on the actual $b$ and a positive lower bound on the squared Bures separation. The same upper estimate of Theorem 445.1 gives the matching lower order $1/m$ for $b$. $\square$

If each block contains at most two likelihoods, combine the estimate with Corollary 440.1. The full squared trace score is eventually below six at fixed retained dimension whenever $q=o(a)$ and $b=o(a)$ along positive losses.

The source argument is `fixed-retained-block-entropy-bound.txt` in the research directory cited in §444. Its spectral comparison uses the supported logistic input of Lemma 415.2 and the point evaluation of Lemma 417.1.

## 追加锚（本行以下为增补区）

## 446. The actual two-flag experiment with a varying zero-leakage direction

This batch appends to §445 at Theory base `afe8dde7fb`. It uses the exact interlacing products and determinant identity of Theorem 418.1, specifically (418.2)–(418.4) at geometric ratio $1/2$, and the signed direction and square-root resolvent in the proof of Lemma 441.1, specifically (441.5)–(441.9). Here the small parameter varies: $k=k_m>0$ tends to zero at an arbitrary rate as $m\to\infty$ through multiples of eight. All statements concern sufficiently large $m$, so assume $k\le1/1000$. No fixed-$\kappa$ separation constant or fixed-$\kappa$ dimension threshold from the statement of Lemma 441.1 is used. The estimates needed for this joint limit are proved below.

**Proposition 446.1 (physical erasure and the recomputed benchmarks).** On $H_m=\mathbb C^m$, put

$$
\begin{gathered}
Z_m=\sum_{j=0}^{m-1}2^{-j},\qquad s_i=2^{-i}/Z_m,\qquad S=\operatorname{diag}(s_i),\qquad
\delta=k/m,\qquad c=1-\delta,\\
z_i^2=\delta s_i\prod_{j\ne i}\frac{s_i-cs_j}{s_i-s_j},\qquad z_i>0,\qquad
A=S-zz^*,\qquad g=S^{-1/2}z,\\
G_+=\sum_{i<m/2}g_i^2,\qquad G_-=\sum_{i\ge m/2}g_i^2,\qquad
y_i=\begin{cases}g_i,&i<m/2,\\-(G_+/G_-)g_i,&i\ge m/2,\end{cases}\qquad
v=y/\|y\|,\qquad w=\sqrt A S^{-1/2}v.
\end{gathered}
\tag{446.1}
$$

Identify $H_m\otimes E$, $E=\mathbb C^2$, with the two physical environment flags $H_m\oplus H_m$. Define

$$
\sigma=A\oplus zz^*,\qquad \rho=vv^*\oplus0,\qquad
\Phi=\operatorname{Tr}_E,\qquad
P=\Phi(\rho)=vv^*,\qquad Q=\Phi(\sigma)=S.
\tag{446.2}
$$

These are densities with $\operatorname{supp}\rho\subseteq\operatorname{supp}\sigma$. The ordinary Petz map and its actual return are

$$
\begin{aligned}
\mathcal R_{\sigma,\Phi}(X)
&=\sqrt A S^{-1/2}XS^{-1/2}\sqrt A
\ \oplus\ \sqrt{zz^*}S^{-1/2}XS^{-1/2}\sqrt{zz^*},\\
Y:=\mathcal R_{\sigma,\Phi}(P)&=ww^*\oplus0,\\
\Delta:=D(\rho\Vert\sigma)-D(P\Vert Q)
&=\langle v,(\log S-\log A)v\rangle.
\end{aligned}
\tag{446.3}
$$

On the retained system, recomputing the ordinary benchmark at reference $Q$ for the identity map gives $Y_1=\mathcal R_{Q,\mathrm{id}}(P)=P$. Thus the recomputed retained experiment has labels $(P,P)$, whereas the original experiment has labels $(\rho,Y)$. In particular, $Y_1$ is a recomputed benchmark: the actual forward image of $Y$ is $\Phi(Y)=ww^*$, generally different from $P$.

Proof. The interlacing $s_i>cs_i>s_{i+1}$ makes the products positive. The determinant identity from (418.3), with the rank-one vector now named $z$, reads

$$
1+\sum_i\frac{z_i^2}{\zeta-s_i}
=\frac{\det(\zeta I-A)}{\det(\zeta I-S)}
=\prod_i\frac{\zeta-cs_i}{\zeta-s_i}.
\tag{446.4}
$$

Indeed the two rational functions have the same simple residues and the same value at infinity. Consequently $\operatorname{spec}A=\{cs_i\}$, $A>0$, $\operatorname{Tr}A=c$, $\|z\|^2=\delta$, and $\|g\|^2=1-c^m\le k$. This proves normalization and support inclusion in (446.2). The signed definition gives $g^*v=0$ exactly, and

$$
(\sqrt A S^{-1/2})^*(\sqrt A S^{-1/2})=I-gg^*
\tag{446.5}
$$

makes $w$ a real unit vector. The displayed Petz formula follows from $\Phi^*(X)=X\otimes I_E$. Its second block on $P$ has trace

$$
\langle v,S^{-1/2}zz^*S^{-1/2}v\rangle=|g^*v|^2=0,
\tag{446.6}
$$

so that positive block is zero. The angular displacement occurs entirely in the common first flag. The pure-state relative entropies on their actual supports give (446.3), without assigning a logarithm to the kernel of the second reference flag. Finally $Q>0$ implies $\sqrt Q Q^{-1/2}P Q^{-1/2}\sqrt Q=P$, proving the recomputed identity benchmark. $\square$

Here the retained reference has rank $m$, and the retained system dimension grows with $m$; the unrounded source marginal has rank one. The environment dimension remains exactly two. The joint reference has rank $m+1$. These rank statements differ from the retained-qubit tensor extension in Theorem 418.1.

## 447. Uniform triangular and log-convolution asymptotics

**Theorem 447.1 (joint angular and entropy constants).** For every sequence $k_m>0$ tending to zero, including rates faster than any prescribed function of $1/m$, the actual states in Proposition 446.1 satisfy

$$
\begin{gathered}
\omega=(\log2)/2,\qquad G(x)=x/\sinh x,\quad G(0)=1,\qquad
K=\sum_{n\in\mathbb Z}G(n\omega)\in(0,\infty),\\
\Delta=(K+o(1))\frac{k}{m},\qquad
\|v-w\|^2=\left(\frac1{12}+o(1)\right)k^2,\qquad
\|\rho-Y\|_1^2=\left(\frac13+o(1)\right)k^2.
\end{gathered}
\tag{447.1}
$$

Proof. Let $H=\sum_{\ell\ge1}(2^\ell-1)^{-1}<\infty$. Factoring the products in (446.1) above and below $i$ gives, as in (418.4),

$$
\delta c^i e^{-2\delta H/c}\le g_i^2\le\delta c^i e^{\delta H}.
\tag{447.2}
$$

For $j>i$ the factor is $1+\delta/(2^{j-i}-1)$, and for $j<i$ it is $c[1-\delta/(c(2^{i-j}-1))]$. The bounds follow from $\log(1+x)\le x$ and $\log(1-x)\ge-2x$ for $0\le x\le1/2$. Their constants are independent of $m,k$. Since $1-k\le c^i\le1$, uniformly in $i$ one obtains

$$
g_i=\sqrt{k/m}\,(1+O(k)),\qquad
G_+/G_-=1+O(k),\qquad
v_i=\frac{\epsilon_i}{\sqrt m}(1+O(k)),\qquad
\epsilon_i=\begin{cases}1,&i<m/2,\\-1,&i\ge m/2.\end{cases}
\tag{447.3}
$$

Put $D=I-\sqrt A S^{-1/2}$. The square-root resolvent identity used in (441.5) gives

$$
D_{ij}=\frac1\pi\int_0^\infty\frac{\sqrt t}{d(t)}
\frac{z_i z_j}{(s_i+t)(s_j+t)\sqrt{s_j}}\,dt,
\qquad d(t)=1-z^*(S+tI)^{-1}z\in[c^m,1]\subset[1-k,1].
\tag{447.4}
$$

In particular the right-column normalization $\sqrt{s_j}$ is retained; $D$ need not be symmetric. Removing the denominator gives

$$
(D_0)_{ij}=g_i g_j\frac{\sqrt{s_i}}{\sqrt{s_i}+\sqrt{s_j}},\qquad
0\le(D-D_0)_{ij}\le\frac{k}{1-k}g_i g_j.
\tag{447.5}
$$

The integral evaluation here is $\pi^{-1}\int_0^\infty\sqrt t/[(a+t)(b+t)]\,dt=(\sqrt a+\sqrt b)^{-1}$. Domination on absolute values by the rank-one matrix $gg^*$ proves $\|D-D_0\|\le k^2/(1-k)$ and $\|D\|\le k/(1-k)$. For $T_{ij}=g_i g_j\mathbf1_{i<j}$, geometric spacing gives

$$
|(D_0-T)_{ij}|\le g_i g_j2^{-|i-j|/2},\qquad
\|D-T\|\le\frac{k^2}{1-k}+C_T\frac{k}{m}.
\tag{447.6}
$$

The last estimate is the row and column Schur bound, using $g_i g_j\le2k/m$ and the fixed summable geometric kernel; one may take the same absolute $C_T=5+4\sqrt2$ as in (441.8). It is valid uniformly for small positive $k$, with no lower bound on $mk$.

Set $e_i=\epsilon_i/\sqrt m$ and $U_{ij}=m^{-1}\mathbf1_{i<j}$. Equation (447.3) and an entrywise rank-one majorant give $\|T-kU\|=O(k^2)$, while $\|v-e\|=O(k)$ and $\|T\|\le\|g\|^2\le k$. Thus

$$
\left\|\frac{Dv}{k}-Ue\right\|=O(k+m^{-1}),\qquad
\|Ue\|^2=\frac1m\sum_{i=0}^{m-1}
\left(\frac1m\sum_{j>i}\epsilon_j\right)^2
\longrightarrow\int_0^1\left(\int_x^1\epsilon(y)\,dy\right)^2dx=\frac1{12}.
\tag{447.7}
$$

Here $\epsilon(y)=1$ on $[0,1/2)$ and $-1$ on $[1/2,1]$; the inner integral is $-x$ on the first half and $x-1$ on the second. The discrete sum excludes $j=i$ exactly as $T$ does. This proves the angular constant. As $v,w$ are real unit vectors, with $d=\|Dv\|$, their overlap is $a:=\langle v,w\rangle=1-d^2/2>0$. The exact pure-state formula then yields

$$
\|\rho-Y\|_1^2=4(1-a^2)=4d^2-d^4,
\tag{447.8}
$$

proving the trace constant.

For the entropy, the rank-one log resolvent (418.5), used for signed vectors in (441.12), gives the nonnegative integral

$$
\Delta=\int_0^\infty\frac{|v^*(S+tI)^{-1}z|^2}{d(t)}\,dt.
\tag{447.9}
$$

Without the denominator this is $Q_0=u^*G_m u$, where $u_i=g_i v_i$ and $(G_m)_{ij}=G((i-j)\omega)$, because
$\sqrt{s_i s_j}\int_0^\infty[(s_i+t)(s_j+t)]^{-1}dt=G((i-j)\omega)$, including the diagonal value one. The kernel is summable and its Schur bound is $\|G_m\|\le K$. By (447.3), replacing $u$ by $u_i^0=\sqrt k\,\epsilon_i/m$ changes $Q_0$ by $O(k^2/m)$. More explicitly, $\|u-u^0\|=O(k)\sqrt{k/m}$ and $\|u^0\|=\sqrt{k/m}$. Moreover

$$
\frac{(u^0)^*G_m u^0}{k/m}
=\sum_{n\in\mathbb Z}G(n\omega)C_m(n),\qquad
C_m(n)=\frac1m\sum_{\substack{0\le i<m\\0\le i+n<m}}\epsilon_i\epsilon_{i+n}.
\tag{447.10}
$$

For each fixed $n$, only $O(|n|)$ sites lie at an endpoint or cross the sign change, so $C_m(n)\to1$; also $|C_m(n)|\le1$. Dominated convergence against the summable kernel proves $Q_0/(k/m)\to K$. The positive integral gives $Q_0\le\Delta\le Q_0/(1-k)$, completing (447.1). No positivity of the entries of $v$ is assumed and no subtraction of separately approximated entropies is used. Every error above tends to zero whenever $k\to0$ and $m\to\infty$, irrespective of their relative rate. $\square$

## 448. Exact all-prior collective risk in the three regimes

**Theorem 448.1 (entropy-scale Helstrom crossover).** Let $N=N_m$ be positive integers, let $N\Delta\to\lambda\in(0,\infty)$, and suppose $mk_m\to\gamma\in[0,\infty]$. For prior $p\in[0,1]$ of the source label, the exact optimal binary risks in the original and recomputed retained experiments are

$$
R_m(p)=\frac{1-\sqrt{1-4p(1-p)a^{2N}}}{2},\qquad
R_{1,m}(p)=\min(p,1-p),\qquad a=\langle v,w\rangle.
\tag{448.1}
$$

Writing

$$
L_\gamma=\begin{cases}
1,&\gamma=0,\\
\exp[-\lambda\gamma/(12K)],&0<\gamma<\infty,\\
0,&\gamma=\infty,
\end{cases}
\qquad
R_\gamma(p)=\frac{1-\sqrt{1-4p(1-p)L_\gamma}}2,
\tag{448.2}
$$

one has $a^{2N}\to L_\gamma$ and $\sup_{0\le p\le1}|R_m(p)-R_\gamma(p)|\to0$. Thus the original risk tends uniformly to $\min(p,1-p)$ when $mk\to0$, to the displayed nontrivial curve when $mk\to\gamma\in(0,\infty)$, and to zero when $mk\to\infty$. The retained risk is exactly $\min(p,1-p)$ throughout.

Proof. From $a=1-d^2/2$ and Theorem 447.1,

$$
-\log a^2=d^2+O(d^4)=\left(\frac1{12}+o(1)\right)k^2,\qquad
N k^2=(N\Delta)\frac{mk}{K+o(1)}.
\tag{448.3}
$$

These relative estimates also prove divergence of $-N\log a^2$ when $mk\to\infty$; they do not require the absolute remainder $Nd^4$ to vanish in that regime. Exponentiation proves (448.2). The two pure $N$-copy states have overlap $a^N$. On their span the Helstrom difference $p\rho^{\otimes N}-(1-p)Y^{\otimes N}$ has trace $2p-1$ and determinant $-p(1-p)(1-a^{2N})$. Its trace norm is therefore $\sqrt{1-4p(1-p)a^{2N}}$, with the same formula at the degenerate endpoints. This proves (448.1); identical retained labels give its second formula. Finally

$$
|R_m(p)-R_\gamma(p)|\le\frac12\sqrt{|a^{2N}-L_\gamma|}
\tag{448.4}
$$

by $|\sqrt x-\sqrt y|\le\sqrt{|x-y|}$ and $4p(1-p)\le1$. This proves uniformity, including priors depending on $m$. $\square$

## 449. Exact common minimax comparison and the actual trace score

**Proposition 449.1 (midpoint comparison and growing-rank scores).** Define half-trace distance by $h(U,V)=\|U-V\|_1/2$. The common minimax simulation error from the recomputed retained experiment to the original one is exactly

$$
\begin{aligned}
\eta_m(N)&:=\inf_{\Lambda\ {\rm CPTP}}
\max\{h(\Lambda(P^{\otimes N}),\rho^{\otimes N}),
h(\Lambda(P^{\otimes N}),Y^{\otimes N})\}\\
&=\frac12h(\rho^{\otimes N},Y^{\otimes N})
=\frac12\sqrt{1-a^{2N}}.
\end{aligned}
\tag{449.1}
$$

At the scaling of Theorem 448.1 it tends respectively to $0$, $\tfrac12\sqrt{1-\exp[-\lambda\gamma/(12K)]}$, and $1/2$ in the three regimes. The actual one-copy trace score satisfies

$$
\frac{\|\rho-Y\|_1^2}{\Delta}
=\left(\frac1{3K}+o(1)\right)mk.
\tag{449.2}
$$

In particular $k_m=\gamma/m$ with any fixed $\gamma>18K$ gives strict scores above six for all sufficiently large $m$, even though both $\Delta$ and $\|\rho-Y\|_1$ tend to zero. If $mk\to\infty$, the score diverges while the one-copy residual still vanishes.

Proof. Both compressed labels equal $P^{\otimes N}$, so a common channel has a single output $Z$. The triangle inequality gives $\max\{h(Z,\rho^{\otimes N}),h(Z,Y^{\otimes N})\}\ge h(\rho^{\otimes N},Y^{\otimes N})/2$. The constant preparation channel

$$
\Lambda(X)=\operatorname{Tr}(X)\,\frac{\rho^{\otimes N}+Y^{\otimes N}}2
\tag{449.3}
$$

attains this lower bound exactly. This channel is common to both labels and independent of the prior. The pure-state distance and Theorem 448.1 prove (449.1) and its limits. Dividing the two relative asymptotics in (447.1) proves (449.2) and its consequences. $\square$

The minimax comparison is specifically for the original experiment and the retained experiment with its recomputed identity benchmark. It does not identify that retained experiment with the forward image $(P,ww^*)$ of the original pair. The above-six consequence uses growing retained reference rank $m$ and a fixed two-dimensional environment. It qualifies the outstanding strict-example scope recorded in §444 in this growing-rank setting; it does not settle the fixed retained-qubit coefficient $C(2)$ discussed earlier in this volume.

## 450. Faithful rounding on every bounded entropy-copy window

**Theorem 450.1 (simultaneous faithful approximation).** The states in Proposition 446.1 admit faithful approximations, with the same $H_m$ and two-dimensional environment, retaining the entropy and one-copy trace norm asymptotics of (447.1) and the actual trace score (449.2). Their optimal binary risks differ from the unrounded risks by $o(1)$ uniformly in the prior and in $N\Delta\le B$, for each fixed finite $B$; their common minimax values also differ by $o(1)$ uniformly on that window. Consequently the limits in §§448–449 hold with the actual rounded entropy loss in place of $\Delta$. The positive rounding parameters may be chosen as functions of $m,k_m$ alone, independently of $N$ and $p$.

Proof. For each fixed $m$ let $J=I_{2m}/(2m)$ and take positive parameters $\alpha,\varepsilon<1$. Set

$$
\begin{gathered}
\widehat\sigma=(1-\alpha)\sigma+\alpha J=A_\alpha\oplus B_\alpha,\qquad
A_\alpha=(1-\alpha)A+\alpha I_m/(2m),\quad
B_\alpha=(1-\alpha)zz^*+\alpha I_m/(2m),\\
\widehat\rho=(1-\varepsilon)\rho+\varepsilon J,\qquad
\widehat P=\Phi(\widehat\rho)=(1-\varepsilon)P+\varepsilon I_m/m,\qquad
\widehat Q=\Phi(\widehat\sigma)=(1-\alpha)S+\alpha I_m/m,\\
C_{\alpha,\varepsilon}=\widehat Q^{-1/2}\widehat P\widehat Q^{-1/2},\qquad
\widehat Y=\mathcal R_{\widehat\sigma,\Phi}(\widehat P)
=\sqrt{A_\alpha}C_{\alpha,\varepsilon}\sqrt{A_\alpha}
\ \oplus\ \sqrt{B_\alpha}C_{\alpha,\varepsilon}\sqrt{B_\alpha},\\
\widehat\Delta=D(\widehat\rho\Vert\widehat\sigma)-D(\widehat P\Vert\widehat Q),\qquad
\widehat Y_1=\mathcal R_{\widehat Q,\mathrm{id}}(\widehat P)=\widehat P.
\end{gathered}
\tag{450.1}
$$

These formulas recompute both benchmarks from the actual rounded reference and marginal. Both joint inputs are faithful of rank $2m$, and both marginals have rank $m$; normalization and the physical channel are unchanged.

First keep $\rho$ fixed and let $\alpha\downarrow0$. Diagonalizing $\sigma$ shows $D(\rho\Vert(1-\alpha)\sigma+\alpha J)\to D(\rho\Vert\sigma)$: the source has no mass on the kernel of $\sigma$, and every positive reference eigenvalue converges to its original value. Also $D(P\Vert\widehat Q)\to D(P\Vert S)$ since $S>0$ at this fixed $m$. The actual Petz return converges in trace norm to $Y$ by continuity of the square roots in (450.1) and of $\widehat Q^{-1/2}$ near $S$. Next fix this positive $\alpha$ and let $\varepsilon\downarrow0$. Entropy is continuous in the source at a fixed faithful reference, using $x\log x\to0$ at zero; the Petz return is linear and continuous in the source marginal.

Consequently, for any chosen $r_m\downarrow0$, first choose $\alpha_m>0$ and then $\varepsilon_m>0$ sufficiently small that, simultaneously,

$$
|\widehat\Delta-\Delta|\le r_m\Delta,\qquad
\|\widehat\rho-\rho\|_1\le r_m\min(\Delta,k),\qquad
\|\widehat Y-Y\|_1\le r_m\min(\Delta,k).
\tag{450.2}
$$

For sufficiently large $m$, Theorem 447.1 gives $\Delta>0$, so these are positive tolerances. This is a separate finite-dimensional continuity choice at each $m$; it imposes no uniform lower spectral floor and no restriction on how fast $k_m$ tends to zero. It gives $\widehat\Delta/\Delta\to1$ and
$\|\widehat\rho-\widehat Y\|_1=\|\rho-Y\|_1+o(k)$, proving the entropy and actual trace score assertions.

For any two density matrices $U,V$, telescoping their tensor products gives $h(U^{\otimes N},V^{\otimes N})\le Nh(U,V)$. Thus (450.2) implies

$$
h(\widehat\rho^{\otimes N},\rho^{\otimes N})
+h(\widehat Y^{\otimes N},Y^{\otimes N})
\le N r_m\min(\Delta,k)\le r_m N\Delta=o(1)
\tag{450.3}
$$

uniformly on each window $N\Delta\le B<\infty$. The optimal binary risk changes by at most the prior-weighted sum of these two half-trace errors, hence by $o(1)$ uniformly in $p$. The rounded retained risk is still exactly $\min(p,1-p)$ because both recomputed labels equal $\widehat P^{\otimes N}$. For the rounded original states, which need not be pure, the same triangle and midpoint proof still gives the exact common minimax value $\tfrac12h(\widehat\rho^{\otimes N},\widehat Y^{\otimes N})$. Equation (450.3) transfers its limit as well. Finally $\widehat\Delta/\Delta\to1$ makes $N\widehat\Delta\to\lambda$ equivalent to $N\Delta\to\lambda$, and bounded rounded windows equivalent to bounded original ones. This proves all the collective limits with the actual rounded entropy. $\square$

## 451. Sources, dependency and scope of the zero-leakage window

The supplied source is `zero-leakage-collective-window.txt` in `/Users/macstudio/omega/research/crossdomain-open-anchor-01a1da1d/petz-difference-spectrum-20261206`, SHA-256 `41c7d0943fc149b34a2243ef203ad957377f317d26d372a84b34a56e8941ed35`. This batch integrates that source into §§446–450, retaining its signed direction, triangular square-root asymptotics, signed log convolution, actual two-flag partial trace, all-prior risks, midpoint comparison and two-stage faithful rounding. The baseline manuscript bytes and numbering through §445 are unchanged.

The precise inherited inputs are the rank-one interlacing construction and uniform product factorization in Theorem 418.1, (418.2)–(418.4); the nonsymmetric square-root integral, triangular estimate and signed vector in the proof of Lemma 441.1, (441.5)–(441.9); and the log integral and convolution identity (418.5)–(418.6), applied to signed vectors as in (441.12)–(441.13). The positive-vector entropy lower estimate and wrong-port separation from Theorem 418.1 are not applied to the signed vector. The fixed-parameter lower bound in the statement of Lemma 441.1 is replaced here by the uniform relative estimates of §447.

The arguments have status `repo-derived`, with no external priority claim. They provide strict above-six ordinary trace scores at growing retained rank even when the environment has only two flags, and their faithful versions preserve the collective crossover. They assert no dimension-independent fixed-rank optimum and no uniform spectral floor. No new independent audit, Lean/kernel verification, frozen coverage or official formal acceptance is asserted; the propositions remain active ledger claims. The parent owns integration and publication.

## 追加锚（本行以下为增补区）

## 452. Sharp angle on the zero-leakage subspace

**Theorem 452.1 (optimal normalized trace score in the geometric family).** Keep the physical two-flag partial trace of §446 and the geometric reference matrices $A_m,S_m$. Allow any complex unit source vector $v$ with $g_m^*v=0$, and denote its actual conditional entropy loss by $\Delta_m(v)$. Write $w=\sqrt{A_m}S_m^{-1/2}v$. At every rate $k_m\to0$ with $k_m>0$,

$$
\lim_{m\to\infty}
\sup_{\|v\|=1,\ g_m^*v=0}
\frac{\|vv^*-ww^*\|_1^2}{m k_m\Delta_m(v)}
=\frac{4}{\pi^2 K}.
$$

The projected real cosine vectors described below attain the limit.

Proof. Let $U_m$ have entries $m^{-1}\mathbf1_{i<j}$. The uniform triangular estimates in §447 give
$\|(I-\sqrt{A_m}S_m^{-1/2})/k_m-U_m\|=O(k_m+m^{-1})$.
The same log resolvent bounds, with $g_i/\sqrt{k_m/m}=1+O(k_m)$ uniformly, give
$\Delta_m(v)/(k_m/m)=\langle v,G_m v\rangle+O(k_m)$ uniformly for unit $v$. Here $G_m$ is the kernel matrix of §447. It has a uniformly positive lower bound. By the logistic Fourier identity (396.3),

$$
\langle v,G_m v\rangle=\int_{\mathbb R}\beta(t)
\left|\sum_i v_i e^{it i\omega}\right|^2dt
\ge \frac{2\pi}{\omega}\min_{|t|\le\pi/\omega}\beta(t)\,\|v\|^2.
$$

The lower bound follows by restricting the positive integral to one period and using Fourier orthogonality. In particular $\Delta_m(v)>0$ for sufficiently large $m$. Both $v,w$ are unit, so with $d=v-w$ one has
$1-|\langle v,w\rangle|^2=\|d\|^2-|\langle v,d\rangle|^2\le\|d\|^2$.
For real $v$ the subtracted term is $\|d\|^4/4$.

Identify each unit vector $v_m$ with the unit step function $f_m$ of value $\sqrt m\,v_{m,i}$ on the $i$-th mesh cell. Under this isometry the kernels of $U_m$ converge in Hilbert–Schmidt norm to the Volterra kernel $\mathbf1_{x<y}$. The kernels differ only on the diagonal cells, of total area $1/m$. Let $\mathcal V f(x)=\int_x^1 f(y)\,dy$. From any sequence of admissible $v_m$ extract a weakly convergent subsequence $f_m\rightharpoonup f$. The no-leakage constraint and the uniform estimate on $g_m$ give $\int_0^1 f_m=O(k_m)$, hence $\int_0^1 f=0$. Compactness of $\mathcal V$ shows $\|U_m v_m\|^2\to\|\mathcal V f\|_2^2$.

Transport $G_m$ to the step subspace and compose it with cell averaging on $L^2(0,1)$, giving positive operators $B_m$. They converge strongly to $K I$. For each fixed mesh shift indexed by $n$, cell averaging followed by translation by $n/m$ converges strongly to the identity, using continuity of translations of the zero extension. Sum the shifts with coefficients $G(n\omega)$, which are absolutely summable. For fixed $h\in L^2(0,1)$, positivity gives

$$
\langle f_m,B_m f_m\rangle
\ge 2\operatorname{Re}\langle f_m,B_m h\rangle-\langle h,B_m h\rangle .
$$

Pass to the lower limit and set $h=f$ to get $\liminf_m\langle v_m,G_m v_m\rangle\ge K\|f\|_2^2$. When $f=0$, the uniform spectral floor and the vanishing numerator give zero normalized score. Otherwise $u=\mathcal V f$ has both boundary values zero and $u'=-f$. The sharp interval Dirichlet Poincaré inequality gives $\|\mathcal V f\|_2^2\le \|f\|_2^2/\pi^2$. Apply this to a subsequence of near maximizers to obtain the upper limit.

For attainment, take cell averages of $\sqrt2\cos(\pi x)$, convert to vectors and orthogonally project onto $g_m^\perp$ before normalizing. The projection has vanishing cost because $g_m/\|g_m\|$ converges in the step representation to the constant function one. These real vectors converge strongly to the cosine in the same representation and attain the Poincaré constant. Thus $\|v-w\|^2/k_m^2\to1/\pi^2$ and $\Delta_m(v)/(k_m/m)\to K$. The real pure-state formula gives equality in the limiting score. $\square$

**Corollary 452.2 (collective limit in the maximizing direction).** For these projected cosines the original all-prior risk and the reverse deficiency for the recomputed benchmark experiment in §§448–449 hold with overlap limit $\exp[-\lambda\gamma/(\pi^2 K)]$. The same limits hold in the faithful approximation of §450.

Proof. Use the attained angle and actual loss limits just proved in the exact product overlap calculation of §448. The faithful approximation only uses fixed-size continuity and a diagonal choice at scale $o(\Delta_m)$ and therefore applies to these vectors. For the supported experiment the actual forward erasure sends $\rho$ to $vv^*$ and $Y$ to $ww^*$, while the recomputed compressed pair consists of two copies of the label $vv^*$ as hypotheses. Relative to that recomputed experiment, the erasure has worst label error on $N$ copies $\sqrt{1-|\langle v,w\rangle|^{2N}}$. The ordinary reverse from the recomputed experiment has this same worst label error. The midpoint channel attains half of that error in the minimax reverse comparison. For the experiment on the direct image pair $(vv^*,ww^*)$, attaching the common first environment flag recovers both original states exactly. Its optimal risk therefore equals the original risk at every prior and copy count. Under the faithful rounding, the same attachment has $o(1)$ worst label error from the direct image pair on the bounded entropy-copy windows of §450. All errors here use half trace norm. The same limiting forward and ordinary reverse errors hold after the faithful approximation by contractivity and the copy-scale estimate of §450. $\square$

## 453. Linear retained-rank dependence at pure output

**Proposition 453.1 (lower rank order with a two-dimensional environment).** At every sufficiently large retained dimension $d$, ordinary Petz with a rank-one retained source has actual squared trace score at least $c d$ on a supported two-environment-flag partial trace, for a fixed $c>0$. The reference can be taken faithful. The bounded supported model of the existing main-repository theorem has upper order $4(1+d)$ at rank-one source output.

Proof. In the same physical family fix $k_m=\kappa>0$ sufficiently small. Lemma 441.1 gives real unit vectors with exact zero leakage, positive overlap, $\|v-w\|\ge\kappa/(32\sqrt{10})$ and $\Delta\le49\kappa/m$. The partial trace and pure-state formula in §446 are exact also at fixed $\kappa$, so the actual score is at least a fixed positive multiple of $m$. At $d\ge m$ add a retained reference-only orthogonal port, with old reference weight $\theta\in(0,1)$ and positive reference on the extra port. Keep the old source unchanged. Both entropies increase by $-\log\theta$, and the ordinary benchmark stays on the old port with the same matrix, by cancellation of reference weights. Choosing the largest multiple of eight $m\le d$ proves the lower order. For faithful reference, at each $d$ perturb the joint reference by a sufficiently small positive uniform density. Keep the pure supported source fixed and apply the fixed-size continuity in §450.

For the upper order, specialize the supported model theorem `D5.S3.Quantum.Recovery.PetzSupportedLogisticBound.ordinary_petz_traceNorm_sq_le_entropy_loss` at main revision `5fae61739bb4869c998aad9fcf525bbb48d0a761`. Its factor $4(1+\operatorname{rank}T\operatorname{rank}Q)$ becomes $4(1+d)$ when $T$ is the actual rank-one source output and $Q$ the actual rank-$d$ reference output. The upper assertion here uses exactly that theorem's supported model hypothesis. $\square$

Sections 452–453 use the repo-derived arguments in `zero-leakage-angular-optimum.txt` and `pure-retained-rank-sharp-order.txt` in the research directory cited in §451. The linear lower order and the sharp normalized coefficient concern growing retained dimension. The cosine result is an exact supremum within the specified geometric reference family and zero-leakage subspace.

## 追加锚（本行以下为增补区）

## 454. Flat-rank sources and the positive entropy symbol

This batch appends after §453 at linked Theory base `73e5b68303`. Keep the actual two-flag partial trace, $S,A,z,g$ of (446.1), and put $M=\sqrt A S^{-1/2}$. For the flat-rank and collective limits below the joint growth regime is

$$
k=k_m>0,\quad k\to0,\quad r=r_m\to\infty,\quad r=o(m),\quad
\frac{kr}{\log r}\to0.
\tag{454.1}
$$

All trace norms are unhalved unless $h(U,V)=\|U-V\|_1/2$ is explicitly used. The environment dimension is two. Complex source matrices are allowed.

**Proposition 454.1 (physical affine loss and its spectral floor).** For every density $X$ supported on $g^\perp$, the actual source, reference, ordinary return and entropy loss are

$$
\rho_X=X\oplus0,\quad \sigma=A\oplus zz^*,\quad
Y_X=(MXM^*)\oplus0,\quad
\Delta(X)=D(\rho_X\Vert\sigma)-D(X\Vert S)
=\operatorname{Tr}X(\log S-\log A).
\tag{454.2}
$$

In particular $\Delta$ is affine. Set

$$
\begin{gathered}
\omega=(\log2)/2,\quad G(t)=t/\sinh t,\quad G(0)=1,\quad
G_{m,ij}=G((i-j)\omega),\\
F(\theta)=\sum_{n\in\mathbb Z}G(n\omega)e^{in\theta},\qquad
\mu=\min_{\theta\in[-\pi,\pi]}F(\theta)>0,\qquad K=F(0).
\end{gathered}
\tag{454.3}
$$

Uniformly over these densities, with $U_{ij}=m^{-1}\mathbf1_{i<j}$,

$$
\left\|\frac{I-M}{k}-U\right\|=O(k+m^{-1}),\qquad
\frac{\Delta(X)}{k/m}=\operatorname{Tr}(XG_m)+O(k)\ge\mu-O(k).
\tag{454.4}
$$

Proof. Equation (446.5) gives $M^*M=I-gg^*$, so $M$ is an isometry on $g^\perp$. The second positive Petz block has trace $g^*Xg=0$, hence vanishes. The source entropy terms in the two relative entropies cancel, proving (454.2). The square-root bound is (447.4)–(447.6), with $g_i=\sqrt{k/m}(1+O(k))$. Spectrally decompose $X$ to extend the uniform unit-vector log-resolvent estimate in §452 to (454.4).

For completeness the logistic density $\beta(t)=\pi/[2(\cosh(\pi t)+1)]$ in (396.3) has Fourier transform $G$. Its exponentially convergent periodization gives the exact identity

$$
F(\theta)=\frac{2\pi}{\omega}\sum_{a\in\mathbb Z}
\beta\left(\frac{\theta+2\pi a}{\omega}\right)>0,\qquad
v^*G_m v=\frac1{2\pi}\int_{-\pi}^{\pi}F(\theta)
\left|\sum_{j=0}^{m-1}v_j e^{ij\theta}\right|^2d\theta.
\tag{454.5}
$$

Indeed both continuous periodic functions have Fourier coefficients $G(n\omega)$. The central positive term has a positive minimum on this compact interval, giving $G_m\ge\mu I$. Also $\|G_m\|\le K$. Positivity of every coefficient gives $F(\theta)\le F(0)$, strictly for $\theta\not\equiv0\pmod{2\pi}$, since already the $n=1$ term is strict. Thus $\mu<K$, and every minimizer is separated from zero modulo $2\pi$. In particular $\Delta(X)>0$ for all such $X$ at sufficiently large $m$. $\square$

## 455. Exact leading flat-rank supremum and an explicit attaining projector

**Theorem 455.1 (sharp flat-rank physical score).** Under (454.1),

$$
\sup_{\substack{P=P^*=P^2,\ \operatorname{rank}P=r\\Pg=0}}
\frac{\|P/r-M(P/r)M^*\|_1^2}{\Delta(P/r)}
=\left(\frac1{\pi^2\mu}+o(1)\right)
\frac{mk(\log r)^2}{r^2}.
\tag{455.1}
$$

Here is an explicit asymptotically attaining projector. Put $e=m^{-1/2}(1,\ldots,1)^T$, $Q=I-ee^*$, $\bar g=g/\|g\|$, $a=e^*\bar g$, and

$$
L=\bar g e^*-e\bar g^*,\quad O=I+L+\frac{L^2}{1+a},\quad
f_j(a)=m^{-1/2}e^{2\pi\mathrm i ja/m},\quad
c_j=(f_j+f_{m-j})/\sqrt2,\quad \ell=\lfloor r/\log r\rfloor.
\tag{455.2}
$$

Choose $\theta_*$ as the smallest minimizer of $F$ in $[0,\pi]$. Let $\mathcal H_m$ consist of the $r-\ell$ indices in $\{1,\ldots,m-1\}\setminus\{1,\ldots,\ell,m-\ell,\ldots,m-1\}$ whose angles $2\pi j/m$ have least circular distance to $\theta_*$, breaking ties by increasing index. Define

$$
P_0=\sum_{j=1}^{\ell}c_jc_j^*+\sum_{j\in\mathcal H_m}f_jf_j^*,\qquad
P_*=OP_0O^*.
\tag{455.3}
$$

For all large $m$ this is well-defined, has rank $r$ and $P_*g=0$, and satisfies

$$
\|P_*/r-M(P_*/r)M^*\|_1
=\left(\frac1\pi+o(1)\right)\frac{k\log r}{r},\qquad
\Delta(P_*/r)=(\mu+o(1))\frac{k}{m}.
\tag{455.4}
$$

Proof. The real rotation in (455.2) obeys $Oe=\bar g$, $O^*O=I$ and $\|O-I\|=O(k)$ by (447.3); it is $I$ if $\bar g=e$. In these rotated coordinates write $\widetilde M=O^*MO$. Equation (454.4) still reads $(I-\widetilde M)/k=U+O(k+m^{-1})$, since $\|U\|\le1$. For every rank-$r$ projection $P\le Q$, expansion with trace-norm errors bounded by operator norm times $\operatorname{Tr}(P/r)=1$ gives

$$
\|P/r-\widetilde M(P/r)\widetilde M^*\|_1
=\frac{k}{r}\|UP+PU^*\|_1+O(k^2+k/m).
\tag{455.5}
$$

For $u=e^{2\pi\mathrm i j/m}\ne1$, summing the finite geometric progression yields

$$
Uf_j=\frac{u}{m(1-u)}f_j-\frac1{m(1-u)}e,\quad
QUQ=-\frac{Q}{2m}+\mathrm i B,\quad
Bf_j=b_jf_j,\quad b_j=\frac1{2m}\cot\frac{\pi j}{m}.
\tag{455.6}
$$

Here $B$ acts on $QH_m$, and $b_{m-j}=-b_j$. The two terms through $e$ each have rank at most one and trace norm at most $\|U\|$. The scalar compression contributes $-P/m$. Consequently

$$
\left|\|UP+PU^*\|_1-\|[B,P]\|_1\right|
\le2\|U\|+r/m.
\tag{455.7}
$$

To bound the commutator, let the nonzero singular values of $(Q-P)BP$ be $s_i$, with orthonormal right and left vectors $x_i\in\operatorname{Ran}P$, $y_i\in\operatorname{Ran}(Q-P)$. For its singular rank $d\le r$, the vectors $(x_i\pm y_i)/\sqrt2$ form orthonormal systems, and the difference of their summed $B$ expectations is $2\sum_i s_i$. The maximum and minimum variational principles therefore give, for $r\le m/4$,

$$
\|[B,P]\|_1=2\sum_i s_i
\le\sum_{j=1}^{d}(b_j-b_{m-j})
\le2\sum_{j=1}^{r}b_j
=\frac1\pi\log r+O(1+r^2/m^2).
\tag{455.8}
$$

The last estimate uses $\cot x=x^{-1}+O(x)$ on $(0,\pi/4]$ and the harmonic sum. The upper bound is attained for the commutator by the span of $c_1,\ldots,c_r$: $B$ sends each cosine into its orthogonal sine companion. Combining (455.5)–(455.8), the errors $k/r$, $k/m$ and $k^2$ are $o(k\log r/r)$ under (454.1). This proves the uniform leading numerator upper bound. Equation (454.4) supplies the uniform denominator lower bound in (455.1).

For simultaneous attainment use $P_0$ in (455.3). Since $\theta_*$ is separated from zero and $r=o(m)$, its packet lies within angular distance $O(r/m)$ of $\theta_*$ and avoids the low cosine and sine frequencies. The packet vectors are $B$ eigenvectors, so

$$
\|[B,P_0]\|_1=2\sum_{j=1}^{\ell}b_j
=\left(\frac1\pi+o(1)\right)\log r.
\tag{455.9}
$$

Here $\ell/r\to0$ but $\log\ell/\log r\to1$. Meanwhile

$$
\langle f_j,G_mf_j\rangle
=\sum_{|n|<m}(1-|n|/m)G(n\omega)e^{2\pi ijn/m}
=F(2\pi j/m)+o(1)
\tag{455.10}
$$

uniformly in $j$, by absolute summability and evenness. The low cosine vectors contribute at most $K\ell/r=o(1)$ to the normalized trace. All packet Rayleigh quotients tend uniformly to $\mu$. Rotation changes that normalized trace by at most $2K\|O-I\|=O(k)$. Thus (454.4) gives the second equality of (455.4), while (455.5), (455.7) and (455.9) give its first. Squaring and dividing proves (455.1). These are the actual physical quantities (454.2). $\square$

## 456. Exact rank with unrestricted eigenvalues

**Proposition 456.1 (exact-rank supremum equals the pure supremum).** For every sufficiently large $m$ and every integer $1\le r\le m-1$, in this same zero-leakage family,

$$
\sup_{\substack{X\ge0,\ \operatorname{Tr}X=1\\\operatorname{rank}X=r,\ Xg=0}}
\frac{\|X-MXM^*\|_1^2}{\Delta(X)}
= C_m:=\max_{\substack{\|v\|=1\\g^*v=0}}
\frac{\|vv^*-Mvv^*M^*\|_1^2}{\Delta(vv^*)}.
\tag{456.1}
$$

In particular $C_m=(4/(\pi^2K)+o(1))mk$ by Theorem 452.1. This exact-rank statement allows arbitrary positive nonzero eigenvalues; (455.1) requires every nonzero eigenvalue to equal $1/r$.

Proof. Positivity in (454.4) makes the pure maximum finite and attained by compactness. Write $X=\sum_i q_i v_iv_i^*$ on $g^\perp$. The triangle inequality, the definition of $C_m$, and weighted Cauchy–Schwarz give

$$
\|X-MXM^*\|_1^2
\le C_m\left(\sum_i q_i\sqrt{\Delta(v_iv_i^*)}\right)^2
\le C_m\sum_i q_i\Delta(v_iv_i^*)=C_m\Delta(X).
\tag{456.2}
$$

Conversely, for a maximizing $v$ and $r>1$, choose $r-1$ orthonormal vectors $w_i\in g^\perp\cap v^\perp$. The exact-rank densities $(1-\varepsilon)vv^*+\varepsilon\sum_i w_iw_i^*/(r-1)$ tend to $vv^*$ as $\varepsilon\downarrow0$. Continuity of numerator and positive denominator gives the reverse supremum inequality. The case $r=1$ is immediate. $\square$

## 457. Collective principal angles, exact physical images and collapse

**Theorem 457.1 (flat-rank collective window).** Use $P_*$ in (455.3), $X=P_*/r$, $Y_{\rm ret}=MXM^*$, $\rho=X\oplus0$ and $Y=Y_{\rm ret}\oplus0$. If $t_1,\ldots,t_r\in[0,1]$ are the principal-angle cosines between $\operatorname{Ran}P_*$ and $M\operatorname{Ran}P_*$, then

$$
\sum_{j=1}^r(1-t_j^2)=\left(\frac1{24}+o(1)\right)k^2,\qquad
\max_j(1-t_j^2)=O(k^2).
\tag{457.1}
$$

For independent uniform $J_1,\ldots,J_N$ on $\{1,\ldots,r\}$ set $Z_N=\sum_{n=1}^N[-\log t_{J_n}^2]$, defined for all sufficiently large $m$. The exact optimal risk at source prior $p$ and the exact half-trace distance are

$$
R_m(p,N)=\frac12\mathbb E\left[1-\sqrt{1-4p(1-p)e^{-Z_N}}\right],\qquad
h(\rho^{\otimes N},Y^{\otimes N})=\mathbb E\sqrt{1-e^{-Z_N}}.
\tag{457.2}
$$

The direct physical image pair $(X,Y_{\rm ret})$ is exactly equivalent to $(\rho,Y)$ at every $N$: erasure and attachment of the common first flag are inverse channels on both labels. In contrast, recomputing the ordinary benchmark for the erased reference $S$ and identity channel gives the pair $(X,X)$, with exact risk $\min(p,1-p)$. Its reverse common minimax half-trace error is

$$
\eta_m(N)=\frac12h(\rho^{\otimes N},Y^{\otimes N})
=\frac12\mathbb E\sqrt{1-e^{-Z_N}},
\tag{457.3}
$$

attained by the constant channel preparing $(\rho^{\otimes N}+Y^{\otimes N})/2$.

If $Nk^2/r\to\xi\in[0,\infty]$, then, with $e^{-\infty}=0$,

$$
\sup_{p\in[0,1]}\left|R_m(p,N)-
\frac{1-\sqrt{1-4p(1-p)e^{-\xi/24}}}{2}\right|\to0,\qquad
\eta_m(N)\to\frac12\sqrt{1-e^{-\xi/24}}.
\tag{457.4}
$$

If instead $N\Delta(X)\to\lambda\in(0,\infty)$ and $mk/r\to\gamma\in[0,\infty]$, these formulas hold with $\xi=\lambda\gamma/\mu$.

Proof. Work in the rotated coordinates of §455. The squared singular values of $P_0\widetilde M P_0$ on its range are $t_j^2$. Isometry on this range gives

$$
\sum_j(1-t_j^2)=\|(I-P_0)\widetilde M P_0\|_{\rm F}^2,\qquad
\left|\frac{\|(I-P_0)\widetilde M P_0\|_{\rm F}}{k}
-\|(I-P_0)UP_0\|_{\rm F}\right|
=O(\sqrt r(k+m^{-1}))=o(1).
\tag{457.5}
$$

The last implication follows from $kr/\log r\to0$, $\log r/\sqrt r\to0$ and $r=o(m)$. Inside $Q$, only the low cosines have off-projector $U$ image; its squared Frobenius norm is $\sum_{j\le\ell}b_j^2$. For fixed $j$, $b_j\to(2\pi j)^{-1}$, and $0<b_j\le(2\pi j)^{-1}$ on $j\le\ell\le m/4$. Dominated convergence with $\ell\to\infty$ yields

$$
\sum_{j\le\ell}b_j^2\to\frac1{4\pi^2}\sum_{j\ge1}j^{-2}=\frac1{24}.
\tag{457.6}
$$

The omitted constant output direction must also be counted. By (455.6), $\langle e,Uf_j\rangle=-[m(1-e^{2\pi\mathrm i j/m})]^{-1}$. On $c_j$ the paired coefficients sum to $-1/(\sqrt2m)$, and on each packet vector they are $O(m^{-1})$, since the packet stays away from zero. Their total squared contribution is $O(r/m^2)=o(1)$, orthogonal to the $Q$ contribution. This proves the first assertion of (457.1). The largest squared sine is at most $\|(I-P_0)\widetilde M P_0\|^2\le\|\widetilde M-I\|^2=O(k^2)$, proving the second.

Choose principal bases $u_j,v_j$ with $\langle u_i,v_j\rangle=\delta_{ij}t_j$. Their distinct planes $\operatorname{span}\{u_j,v_j\}$ are mutually orthogonal, even when a plane degenerates to a line. Since both states are uniform mixtures on their respective ranges, a tuple of $N$ plane labels has the same probability $r^{-N}$ under either hypothesis. Conditional on that tuple the states are pure, with squared overlap $\prod_n t_{J_n}^2=e^{-Z_N}$. Measuring the plane labels preserves both states. Blockwise Helstrom optimality proves (457.2). The stated physical channels prove the image equivalence, whereas $\mathcal R_{S,\mathrm{id}}(X)=X$ proves the recomputed collapse. A common reverse channel on identical labels has one output; the triangle inequality bounds its worst error below by half the distance of the target labels, and their midpoint attains it. This proves (457.3).

Write $q_j=-\log t_j^2$. Equation (457.1) implies

$$
0\le q_j\le Ck^2,\qquad \sum_jq_j=(1/24+o(1))k^2,\qquad
\mathbb E Z_N=(1/24+o(1))Nk^2/r,\quad
\operatorname{Var}Z_N\le Ck^2\mathbb E Z_N.
\tag{457.7}
$$

Thus $Z_N\to\xi/24$ in probability for finite $\xi$, by Markov at zero and the variance bound otherwise. For $\xi=\infty$, relative Chebyshev gives $Z_N/\mathbb E Z_N\to1$ in probability. Boundedness then gives $e^{-Z_N}\to e^{-\xi/24}$ in $L^1$. The inequality $|\sqrt x-\sqrt y|\le\sqrt{|x-y|}$ bounds the risk error uniformly in $p$ by $\tfrac12\sqrt{\mathbb E|e^{-Z_N}-e^{-\xi/24}|}$, and proves the midpoint limit as well. Finally $Nk^2/r=(N\Delta(X))(mk/r)/(\mu+o(1))$ by (455.4). $\square$

## 458. Faithful preservation on finite entropy-copy windows

**Theorem 458.1 (faithful rounding for the flat-rank experiment).** There are faithful joint source and reference approximations in the same dimensions, with their ordinary Petz benchmarks recomputed, preserving (455.4), its trace score, and (457.4) uniformly in the prior on each window $N\Delta(X)\le B<\infty$. The same windows and limits may use the actual rounded entropy loss. The recomputed retained experiment still has identical labels. The direct physical image experiment has $o(1)$ common-flag reconstruction error on these windows and therefore the same limiting optimal risks. Rounding parameters are independent of $N$ and $p$.

Proof. Put $J=I_{2m}/(2m)$ and use exactly the two-stage formulas (450.1), now with $\rho=X\oplus0$ and retained source $X$. Namely $\widehat\sigma=(1-\alpha)\sigma+\alpha J$, $\widehat\rho=(1-\varepsilon)\rho+\varepsilon J$, $\widehat X=\Phi(\widehat\rho)$, $\widehat S=\Phi(\widehat\sigma)$, and $\widehat Y=\mathcal R_{\widehat\sigma,\Phi}(\widehat X)$. At each fixed $m$, the source is supported on $\sigma$ and $S>0$. First let $\alpha\downarrow0$ with source fixed, then $\varepsilon\downarrow0$ at faithful reference. Support-restricted entropy continuity, $x\log x\to0$, and continuity of square roots and the inverse square root near $S$ give convergence of actual loss and benchmark, as in §450. No purity is needed.

Let $a_m=k\log r/r$ and choose any $\tau_m\downarrow0$. The two parameters can consequently be chosen so that

$$
|\widehat\Delta-\Delta(X)|\le\tau_m\Delta(X),\qquad
\|\widehat\rho-\rho\|_1+\|\widehat Y-Y\|_1
\le\tau_m\min\{\Delta(X),a_m\}.
\tag{458.1}
$$

This preserves the relative one-copy numerator and loss in (455.4), hence the score, while both joint inputs are faithful. The rounded source need not have flat rank $r$. Telescoping tensor products gives

$$
h(\widehat\rho^{\otimes N},\rho^{\otimes N})+
h(\widehat Y^{\otimes N},Y^{\otimes N})
\le\tfrac12\tau_m N\Delta(X)=o(1)
\tag{458.2}
$$

uniformly on each stated window. This bounds changes in all-prior risks and in half the target distance. Both rounded recomputed retained labels equal $\widehat X^{\otimes N}$, so their risk is exactly $\min(p,1-p)$ and the midpoint proof still gives exact reverse minimax error $\tfrac12h(\widehat\rho^{\otimes N},\widehat Y^{\otimes N})$.

For the direct image pair $(\Phi\widehat\rho,\Phi\widehat Y)$, let $T(V)=V\oplus0$. Since $T\Phi$ fixes both unrounded labels, contractivity and the triangle inequality give $h(T\Phi\widehat U,\widehat U)\le2h(\widehat U,U)$ for $U=\rho,Y$. Tensor telescoping transfers this to $o(1)$ on the same windows. Erasure is exact forward, so this reconstruction error bounds the difference of original and image risks uniformly in the prior. Finally $\widehat\Delta/\Delta(X)\to1$ transfers bounded windows and entropy scaling to the rounded loss. This proves every preservation assertion, without a uniform lower spectral floor. $\square$

## 459. Sources and scope of the flat-rank continuation

The supplied sources are `zero-leakage-flat-rank.txt`, SHA-256 `8a9de45d55d020ae68f0e11b03a09c83bade9d8d8fcff40b09c59f318a40f540`, and `zero-leakage-flat-rank-collective.txt`, SHA-256 `0cd6197f13b89b0dec4bf0c336c56fb2e797887387ef6bafd7cb1bb37e9fc196`, in `/Users/macstudio/omega/research/crossdomain-open-anchor-01a1da1d/petz-difference-spectrum-20261206`. Sections 454–458 integrate their arguments, specifying the rotation, frequency packet, actual physical image equivalence and finite-window rounding tolerances. The inherited inputs are the exact interlacing construction in §446, uniform square-root and log resolvents in §§447 and 452, the logistic identity (396.3), and fixed-dimensional continuity in §450. Existing bytes, numbering, authorship and source licenses through §453 are unchanged.

These are `repo-derived` claims for the specified geometric zero-leakage family, with no external priority assertion. The constants $1/(\pi^2\mu)$, $1/\pi$ and $1/24$ concern respectively the flat-rank score, its one-copy norm and the collective angular energy. Unrestricted exact rank has the distinct supremum in §456. The supplied arguments are under parallel independent audit; this implementation does not assert its outcome. No Lean/kernel verification, frozen coverage or official acceptance is asserted. The propositions remain active ledger claims. The parent owns review, PR and acceptance.

## 追加锚（本行以下为增补区）


## 460. Equal leading trace scores and different collective risks

**Corollary 460.1 (shifting the cosine band).** Under (454.1), keep the rank-$r$ projection construction of Theorem 455.1 and replace the cosine frequencies $1,\dots,\ell$ by $L+1,\dots,L+\ell$, with $L=\lfloor\log r\rfloor$ and $\ell=\lfloor r/\log r\rfloor$. Keep the Fourier packet at a minimizer of $F$. The resulting family also attains (455.4) and the sharp leading score. Its actual collective all-prior limit is the Helstrom function in Theorem 457.1 with the exponential of minus the limit of $Nk^2/(4\pi^2 r L)$.

Proof. The shifted band stays separated from the minimizing packet because $(L+\ell)/m\to0$ and the symbol minimizer is away from zero. The finite commutator calculation of §455 now gives $2\sum_{j=L+1}^{L+\ell}b_j=(1/\pi+o(1))\log r$, by uniform cotangent expansion and $\log[(L+\ell)/L]\sim\log r$. The fraction $\ell/r$ still vanishes, so the true entropy remains $(\mu+o(1))k/m$.

For the principal angles the leading squared Frobenius norm has a mean-zero component $\sum_{j=L+1}^{L+\ell}b_j^2\sim 1/(4\pi^2L)$ and a constant component of order $r/m^2=o(1/L)$, by the same explicit Fourier coefficients in §457. The reciprocal-square tail estimate uses $\ell/L\to\infty$. The uniform Frobenius remainder after division by $k$ is $O(\sqrt r(k+1/m))=o(1/\sqrt L)$ by (454.1). Hence the actual angle deficits satisfy

$$
\sum_j(1-t_j^2)=\left(\frac1{4\pi^2}+o(1)\right)\frac{k^2}{L},
\qquad \max_j(1-t_j^2)=O(k^2).
$$

Apply the exact plane-wise tensor formula and concentration proof of Theorem 457.1. The original and direct-image risks again agree, and the recomputed retained experiment again has two identical labels. Theorem 458.1 applies to the shifted vectors by its same fixed-size continuity and copy-scale estimates. $\square$

For example take $r=\lfloor m^{1/3}\rfloor$, $k=\gamma r/m$ with $0<\gamma<\infty$, and copy counts satisfying $N\Delta\to\lambda\in(0,\infty)$ in each family. Both attain the same leading one-copy trace score, which tends to zero. The unshifted family has limiting exponent $\lambda\gamma/(24\mu)$ and the shifted family has exponent zero. Their actual optimal risks thus differ at every interior prior. The midpoint formula also yields different limiting reverse errors from the recomputed experiment. This derivation uses the repo-derived argument in `zero-leakage-flat-rank-angle-tail.txt` in the research directory of §459.

## 追加锚（本行以下为增补区）


## 461. Sharp collective distinguishability among flat-rank sources

**Theorem 461.1 (maximal angular energy and optimal limiting risk).** Under (454.1), optimize over all physical flat rank-$r$ projections $P$ on $g^\perp$. With $t_j(P)$ the principal-angle cosines of Theorem 457.1,

$$
\sup_P \frac{1}{k^2}\sum_{j=1}^r (1-t_j(P)^2) = \frac18+o(1).
$$

Whenever $Nk^2/r\to\xi\in[0,\infty]$, the infimum of the original optimal Bayes risk over these projections converges uniformly in the prior $p$ to

$$
\frac{1-\sqrt{1-4p(1-p)e^{-\xi/8}}}{2}.
$$

The same infimum holds for the direct image experiment. The family attaining the limit also attains the leading trace score (455.2) and has $\Delta\sim\mu k/m$. In this family the exponent at $N\Delta\to\lambda\in(0,\infty)$ and $mk/r\to\gamma\in[0,\infty]$ is $\lambda\gamma/(8\mu)$.

Proof. Use the mean-zero rotation in §455 and let $Q=I-ee^*$, where $e$ is the unit constant vector. For each rotated projection $P\le Q$ the Fourier compression is $QUQ=-Q/(2m)+iB$. Orthogonal decomposition of the off-projection part gives

$$
\|(I-P)UP\|_{\rm F}^2
=\|(Q-P)BP\|_{\rm F}^2+\|e^*UP\|_2^2
\le\tfrac12\|B\|_{\rm F}^2+\|e^*UQ\|_2^2.
$$

Hermiticity makes the two off-diagonal blocks of $B$ have equal Frobenius norms. In the standard coordinates the $j$-th entry of $e^*U$ is $j/(m\sqrt m)$, for $0\le j<m$. Subtracting its mean gives $\|e^*UQ\|_2^2=(m^2-1)/(12m^2)$. The column $QUe$ has the same squared norm by reversal of the indices. Since $\|U\|_{\rm F}^2=(m-1)/(2m)$ and $e^*Ue=(m-1)/(2m)$, subtract the two off-diagonal Frobenius contributions, the constant entry square, and the squared norm $(m-1)/(4m^2)$ of the scalar part of $QUQ$. This yields $\|B\|_{\rm F}^2=(m-1)(m-2)/(12m^2)$. The bound is thus $(m-1)/(8m)$. The Frobenius remainder for the actual ordinary angle after dividing by $k$ is $O(\sqrt r(k+1/m))=o(1)$ uniformly, as in §457.

For attainment replace the $\ell$ cosine vectors in (455.3) by the real sine vectors $(f_j-f_{m-j})/(i\sqrt2)$. The complementary cosine vectors give the same squared norms $b_j^2$ in the mean-zero off-diagonal block, and $e^*U(f_j-f_{m-j})/(i\sqrt2)=-\sqrt2 b_j$. The minimizing Fourier packet contributes $O(r/m^2)$ in the constant direction and zero in the other off-diagonal block. Thus the total squared norm is $3\sum_{j\le\ell} b_j^2+o(1)\to1/8$. The commutator nuclear norm and the entropy argument are the same as for the cosine packet in §455. The source is mapped back to $g^\perp$ by the same rotation.

At finite $\xi$, the exact risk representation (457.3) gives $\mathbb E Z_N\le(1/8+o(1))Nk^2/r$ uniformly in $P$, because the largest squared sine deficit is uniformly $O(k^2)$. The Helstrom risk as a function of $Z_N$ is decreasing and convex. For $0<p<1$ this follows by differentiation for $Z_N>0$ and continuity at zero, and at the endpoint priors it is constant. Jensen's inequality gives the lower bound on the risk, with uniform convergence of the bound by the square-root Hölder estimate. The sine construction reaches it by the same concentration calculation as §457. For $\xi=\infty$, its risk tends uniformly to zero and all risks are nonnegative. In the sine family the faithful rounding of §458 preserves the curve on each bounded entropy-copy window. $\square$

The variational upper bound and the sine attainment in §461 use the independent GPT Pro review delivered through NyxID, task `b2434345-4276-478f-bd6a-e379d1f257a0`. The proof above uses the exact finite Fourier calculation and the actual two-flag experiment. The sharp collective optimization imposes the flat source spectrum of (454.1).

## 追加锚（本行以下为增补区）

## 462. Sharp ordinary Petz fidelity for every commuting input pair

This append continues §461 at Theory dev `492921f05a940b2b80d5d01402bcd624515d0f85`. All spaces are finite dimensional, logarithms are natural, $f$ is root fidelity, $h(U,V)=\|U-V\|_1/2$, and $d_{\rm B}^2(U,V)=2(1-f(U,V))$. Relative entropy means the actual Umegaki quantity $D(U\Vert V)=\operatorname{Tr}U(\log U-\log V)$; the same trace formula is used for unnormalized positive references inside proofs. Inverses are supported inverses. Restrict channels to the full reference supports; fixed resets give ambient CPTP extensions.

**Theorem 462.1 (arbitrary commuting inputs and arbitrary outputs).** Let $\rho,\sigma$ be density matrices, $[\rho,\sigma]=0$, $\operatorname{supp}\rho\subseteq\operatorname{supp}\sigma$, and let $\Phi$ be any CPTP channel. Put

$$
X=\Phi(\rho),\quad S=\Phi(\sigma),\quad
\mathcal R(B)=\sqrt\sigma\,\Phi^*(S^{-1/2}BS^{-1/2})\sqrt\sigma,\quad
\Gamma=\mathcal R(X),\quad a=D(\rho\Vert\sigma)-D(X\Vert S).
$$

Then, without any output commutation, likelihood cap or rank bound,

$$
-2\log f(\rho,\Gamma)\le a,\qquad
\|\rho-\Gamma\|_1^2\le4(1-e^{-a})\le4a.
\tag{462.1}
$$

Proof. On the reference supports $\mathcal R$ is CPTP: $\operatorname{Tr}\mathcal R(B)=\operatorname{Tr}S S^{-1/2}BS^{-1/2}=\operatorname{Tr}B$, and $\mathcal R(S)=\sigma$. First assume $\rho>0$ there, so $X>0$ on $\operatorname{supp}S$. Define

$$
C=\Phi^*(S^{-1/2}XS^{-1/2}),\quad Z=\sqrt\rho C\sqrt\rho,\quad
T=\sqrt X S^{-1/2}\sqrt X,\quad m=\operatorname{Tr}T^2=\operatorname{Tr}Z,
\quad \omega=T^2/m,\quad\chi=Z/m.
$$

All logarithms below are of positive matrices on these supports. The source-anchored auxiliary channel

$$
\Psi(B)=\sqrt\rho\,\Phi^*(X^{-1/2}BX^{-1/2})\sqrt\rho
$$

is CPTP by the same trace calculation, and $\Psi(X)=\rho$, $\Psi(T^2)=Z$. Thus $D(X\Vert\omega)-D(\rho\Vert\chi)\ge0$ by data processing.
The other nonnegative term needed in the complementary identity is

$$
\operatorname{Tr}X\log T-D(X\Vert\sqrt S)\ge0.
$$

Here is a direct proof. Diagonalize $X^{-1/2}\sqrt S X^{-1/2}=\sum_j c_j P_j$, put $u_j=\operatorname{Tr}XP_j$ and $\tau_j=\sqrt X P_j\sqrt X/u_j$. The preparation channel sends the positive lists $(u_j)$ and $(c_ju_j)$ to $X$ and $\sqrt S$. Classical-to-quantum data processing, with reference normalization canceled, gives $D(X\Vert\sqrt S)\le\sum_j u_j\log(1/c_j)=\operatorname{Tr}X\log T$.
Expanding logarithms now gives exactly the order-one complementary identity of continuation I, Theorem 59.2:

$$
\begin{aligned}
\log m-D(X\Vert S)-D(\rho\Vert\chi)
={}&2[\operatorname{Tr}X\log T-D(X\Vert\sqrt S)]\\
&+D(X\Vert\omega)-D(\rho\Vert\chi)\ge0.
\end{aligned}
$$

In particular the normalization cancels: $D(\rho\Vert Z)\le-D(X\Vert S)$. This use of Theorem 59.2 assumes neither its equality conditions nor commutation of $\rho$ with $C$. It yields

$$
a\ge D(\rho\Vert\sigma)+D(\rho\Vert Z)
=2D(\rho\Vert G/g)-2\log g\ge-2\log g,
\quad G=e^{(\log\sigma+\log Z)/2},\quad g=\operatorname{Tr}G.
$$

Golden–Thompson and trace-norm duality give

$$
g\le\operatorname{Tr}\sqrt\sigma\sqrt Z
\le\|\sqrt\sigma\sqrt Z\|_1
=\operatorname{Tr}\sqrt{\sqrt\sigma Z\sqrt\sigma}.
$$

Use input commutation precisely here: $\sqrt\sigma Z\sqrt\sigma=\sqrt\rho\Gamma\sqrt\rho$. The last trace is therefore the fidelity of the actual ordinary return, including all its coherences. This proves the logarithmic bound. The upper Fuchs–van de Graaf inequality gives $\|\rho-\Gamma\|_1^2\le4(1-f(\rho,\Gamma)^2)$, proving (462.1).
For a nonfaithful source use $\rho_\varepsilon=(1-\varepsilon)\rho+\varepsilon\sigma$. The reference and recovery map stay fixed, $X_\varepsilon=(1-\varepsilon)X+\varepsilon S$, and $\Gamma_\varepsilon=(1-\varepsilon)\Gamma+\varepsilon\sigma$. Entropy and fidelity are continuous on these fixed finite reference supports as $\varepsilon\downarrow0$. Initial support restriction handles singular references. $\square$

The logarithmic coefficient is sharp. For any $t>0$, take $\rho=|0\rangle\langle0|$, $\sigma=\operatorname{diag}(e^{-t},1-e^{-t})$ and a constant channel preparing a pure state. Its ordinary return is $\sigma$, $a=t$ and $f^2=e^{-t}$, giving equality in the first bound.

## 463. Three likelihoods, faithful physical inputs and a retained qubit

**Proposition 463.1 (sharp trace coefficient four).** The supremum of $\|\rho-\mathcal R_{\sigma,\operatorname{Tr}_E}(\operatorname{Tr}_E\rho)\|_1^2/a$ over faithful commuting physical inputs with positive loss $a$, exactly three distinct likelihoods and retained dimension two is four.

Proof. For $0<x<1/10$ set

$$
\begin{gathered}
\rho_2=\operatorname{diag}(x,1-x),\quad\sigma_2=\operatorname{diag}(1-x,x),\quad
c=\frac{1-x^2}{1+x^2},\quad s=\frac{2x}{1+x^2},\quad
E=\begin{pmatrix}c^2&cs\\cs&s^2\end{pmatrix},\\
r=x+(1-2x)s^2,\quad S_0=\operatorname{diag}(1-r,r),\quad
X_0=\operatorname{diag}(r,1-r).
\end{gathered}
$$

The projective measurement $\Phi_2(B)=\operatorname{diag}(\operatorname{Tr}EB,\operatorname{Tr}(I-E)B)$ is CPTP, with actual outputs $X_0,S_0$ and return

$$
\Gamma_2=\sqrt{\sigma_2}\left[\frac r{1-r}E+\frac{1-r}r(I-E)\right]\sqrt{\sigma_2}.
$$

For $F(u)=(1-2u)\log((1-u)/u)$ its actual entropy loss is $a_2=F(x)-F(r)$. Since $r=x+4x^2+O(x^3)$ and $F'(x)=-1/x+O(\log(1/x))$, Taylor expansion gives $a_2=4x+O(x^2\log(1/x))$; the second-order remainder is $O(x^2)$ because $F''(u)=O(x^{-2})$ between $x$ and $r$.
Directly, $(\Gamma_2)_{12}=\sqrt{x(1-x)}cs[r/(1-r)-(1-r)/r]=-2\sqrt x+O(x^{3/2})$, and $(\Gamma_2)_{11}-x=O(x)$. A traceless Hermitian two-by-two matrix with diagonal $d,-d$ and off-diagonal $z$ has squared trace norm $4(d^2+|z|^2)$. Hence $\|\rho_2-\Gamma_2\|_1^2=16x+O(x^2)$.
Now put $\eta=x^3$ and use the actual three-dimensional POVM

$$
\begin{gathered}
\sigma_3=(1-\eta)\sigma_2\oplus\eta,\quad
\rho_3=(1-\eta)\rho_2\oplus\eta,\quad
E_0=E\oplus(1-r),\quad E_1=I_3-E_0,\\
\Phi_3(B)=\operatorname{diag}(\operatorname{Tr}E_0B,\operatorname{Tr}E_1B),\quad
\Phi_3(\sigma_3)=S_0,\quad X_\eta=\Phi_3(\rho_3)=(1-\eta)X_0+\eta S_0,\\
\Gamma_3=[(1-\eta)^2\Gamma_2+\eta(1-\eta)\sigma_2]\oplus\eta.
\end{gathered}
$$

The return formula follows by substituting $S_0^{-1/2}X_\eta S_0^{-1/2}=(1-\eta)S_0^{-1/2}X_0S_0^{-1/2}+\eta I$ into the ordinary map. The faithful inputs have exactly the likelihoods $x/(1-x),(1-x)/x,1$. Their true loss is

$$
a_3=(1-\eta)F(x)-D(X_\eta\Vert S_0)
=a_2+O(\eta\log(1/x))=4x+o(x),\quad
\|\rho_3-\Gamma_3\|_1^2=16x+o(x).
$$

The entropy estimate uses the binary relative-entropy derivative on probabilities between $r$ and $r+\eta(1-2r)$; its magnitude is $O(\log(1/x))$. The return formula changes the trace error by $O(\eta)$. The quotient thus tends to four, with positive loss for small $x$.
For an actual partial trace, let $H=\mathbb C^3$, $F=R=\mathbb C^2$, $E_{\rm env}=H\otimes F$, and define

$$
Vv=\sum_{j=0}^1\sqrt{E_j}v\otimes|j\rangle_F\otimes|j\rangle_R,
\quad\rho'=V\rho_3V^*,\quad\sigma'=V\sigma_3V^*.
$$

Then $V^*V=I$, $\operatorname{Tr}_{E_{\rm env}}(VBV^*)=\Phi_3(B)$, and $V^*(I\otimes M)V=\Phi_3^*(M)$. Since $\sqrt{\sigma'}=V\sqrt{\sigma_3}V^*$, the actual ordinary partial-trace return is $V\Gamma_3V^*$. Isometric invariance preserves both input entropy and trace error; the output entropy is already the same actual qubit entropy.
To make the physical inputs faithful on the entire product, put $Q_\perp=I-VV^*$, $d=\operatorname{rank}Q_\perp=9$ and, for $0<\varepsilon<1$, set

$$
\rho_{x,\varepsilon}=(1-\varepsilon)\rho'+\varepsilon Q_\perp/d,\qquad
\sigma_{x,\varepsilon}=(1-\varepsilon)\sigma'+\varepsilon Q_\perp/d.
$$

They commute, are faithful, and still have exactly the same three likelihoods; the new block has likelihood one. Their input entropy is exactly $(1-\varepsilon)D(\rho_3\Vert\sigma_3)$. At fixed $x$ the original qubit reference is positive definite, so the output entropy and the recomputed actual Petz return converge as $\varepsilon\downarrow0$. Choose $\varepsilon(x)>0$ so the loss change and the sum of source and return trace-norm changes are at most $x^2$. The limiting quotient remains four. Theorem 462.1 supplies the matching upper bound. $\square$

## 464. Pure output with a reference-invariant source support

**Theorem 464.1 (noncommuting states inside the source support).** In the finite supported setup of Theorem 462.1, replace input commutation by $X=|\psi\rangle\langle\psi|$ and $[P,\sigma]=0$, where $P=\operatorname{supp}\rho$. Set $s_0=\operatorname{Tr}\sigma P$, $\sigma_0=P\sigma P/s_0$ and $\gamma=s_0\langle\psi,S^{-1/2}\psi\rangle^2$. Then

$$
P\Gamma P=\gamma\sigma_0,\qquad
f(\rho,\Gamma)=\sqrt\gamma f(\rho,\sigma_0),
$$

and both bounds (462.1) hold. Commutation of $\rho$ and $\sigma$ inside $P$ is unnecessary.

Proof. Every positive $A$ supported by $P$ satisfies $A\le c\rho$ for some $c$, since $\rho$ is faithful there. Positivity forces $\Phi(A)$ to be supported by the rank-one $X$, and trace preservation gives $\Phi(A)=\operatorname{Tr}(A)X$. By linearity and duality, $P\Phi^*(M)P=\operatorname{Tr}(XM)P$ for every $M$. With $M=S^{-1/2}XS^{-1/2}$ and $[P,\sqrt\sigma]=0$, this proves the exact compression. Sandwiching by $\sqrt\rho$ proves the exact fidelity factor, even if $\Gamma$ has cross-support coherences.
The input entropy splits as $D(\rho\Vert\sigma)=D(\rho\Vert\sigma_0)-\log s_0$, whereas $D(X\Vert S)=-\langle\psi,\log S\,\psi\rangle$. Scalar exponential Jensen in the spectral basis of $S$ gives

$$
\langle\psi,S^{-1/2}\psi\rangle\ge e^{-\langle\psi,\log S\,\psi\rangle/2},\qquad
-\log\gamma\le-\log s_0+\langle\psi,\log S\,\psi\rangle.
$$

The standard entropy–fidelity inequality $-2\log f(\rho,\sigma_0)\le D(\rho\Vert\sigma_0)$ follows by scalar exponential Jensen with weights $p_i|\langle u_i,v_j\rangle|^2$ in the spectral bases of the two states, and $f\ge\operatorname{Tr}\sqrt\rho\sqrt{\sigma_0}$. Combining it with the exact factor gives $-2\log f(\rho,\Gamma)\le a$. Fuchs–van de Graaf proves the trace bound. All calculations take place on the actual reference supports. $\square$

## 465. The fixed reverse product experiment

**Corollary 465.1 (one ordinary decoder for both actual labels).** Use §421's physical environment compressor $\Phi=T\otimes\mathrm{id}_R:E_0\otimes R\to F_0\otimes R$, $X=\Phi\rho$, $S=\Phi\sigma$, with either Theorem 462.1's or Theorem 464.1's source hypotheses. Put $P_R=\operatorname{Tr}_{E_0}\rho$, $Q_R=\operatorname{Tr}_{E_0}\sigma$, $L=Q_R^{-1/2}P_RQ_R^{-1/2}$, and recompute the benchmarks

$$
Y=\sqrt\sigma(I_{E_0}\otimes L)\sqrt\sigma,\qquad
Y_1=\sqrt S(I_{F_0}\otimes L)\sqrt S.
$$

For the same fixed $\mathcal R=\mathcal R_{\sigma,\Phi}$, every $N\ge1$ satisfies

$$
\mathcal R^{\otimes N}(Y_1^{\otimes N})=Y^{\otimes N},\qquad
h(\rho^{\otimes N},\mathcal R^{\otimes N}(X^{\otimes N}))
\le\varepsilon_N:=\sqrt{1-e^{-Na}}.
$$

Consequently, for $\mathsf O_N=(\rho^{\otimes N},Y^{\otimes N})$, $\mathsf C_N=(X^{\otimes N},Y_1^{\otimes N})$, source prior $\pi$ and any finite decision problem with loss in $[0,1]$, $r_{\mathsf C_N}\le r_{\mathsf O_N}+\pi\varepsilon_N$. If $a=o(\Delta)$ with $\Delta\downarrow0$ on bounded $N\Delta$ windows, this reverse error vanishes uniformly. Here $\Delta=D(\rho\Vert\sigma)-D(P_R\Vert Q_R)$, $\Delta_T=D(X\Vert S)-D(P_R\Vert Q_R)$ and $a=\Delta-\Delta_T$ is the actual compression loss.

Proof. Supported Petz composition, or direct substitution using $\Phi^*(I_{F_0}\otimes L)=I_{E_0}\otimes L$, gives $\mathcal R(Y_1)=Y$; Kraus images of the reference support justify removing intermediate support projections as in §421. Fidelity multiplicativity gives $f(\rho^{\otimes N},\Gamma^{\otimes N})\ge e^{-Na/2}$, hence the stated half-trace bound and also $d_{\rm B}^2\le2(1-e^{-Na/2})$. Pull an original decision POVM back through $\mathcal R^{\otimes N}$: benchmark loss is unchanged and source loss changes by at most $\varepsilon_N$. This proves the risk inequality with the displayed orientation. The map is independent of $N$, priors and decision losses. For $T=\operatorname{Tr}_{E_0}$ the recomputed experiment is $(X^{\otimes N},X^{\otimes N})$ and $Y=\Gamma$; both identical labels return to $\Gamma^{\otimes N}$. The general forward image benchmark need not be $Y_1$. $\square$

## 466. Sources and scope of the commuting and pure-output append

These are `repo-derived` ordinary-math claims from `commuting-all-proof.txt`, `physical-partial-trace.txt` and the pure-output sector of `proof.txt` in `petz-q61-frontier-20261206/petz-fidelity-sectors`. The complementary identity is continuation I, Theorem 59.2; the physical decoder setup is §421. The proofs above establish arbitrary finite commuting input pairs and the separate pure-output extension under reference-invariant source support. They make no unrestricted noncommuting-source claim and do not contradict §453, where that invariant-support hypothesis is absent. No Lean verification, frozen coverage or publication is asserted. The owner retains final review and publication authority.

## 追加锚（本行以下为增补区）
