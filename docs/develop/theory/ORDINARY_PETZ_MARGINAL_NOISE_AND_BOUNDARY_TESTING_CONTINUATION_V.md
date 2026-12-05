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
