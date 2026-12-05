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
