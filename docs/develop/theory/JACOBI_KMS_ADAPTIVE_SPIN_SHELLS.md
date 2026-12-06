# Optimized Jacobi spin shells for two exponential testing costs

This continuation retains the connected Jacobi KMS experiment, its physical cutoff, and its actual ordinary Petz alternatives. The proofs use the known one-copy tilted operator and the common arithmetic-mixture spectral test. The companion volume gives the physical calibration, spin decomposition, and limiting Gaussian law. [Connected Jacobi KMS collar, §§38–39, 54, 58–60, 65, 73–75 and 82–83](JACOBI_KMS_ACTIVE_LABEL_CUTOFF.md)

## 86. Shell rates at the actual relative thresholds

Keep the sufficiently small, fixed, admissible transverse displacement $a$ of the original family. The copy limit keeps $a$ fixed. Use $n=\sqrt m$, block spin $d$, and the conditional nulls $\xi_{i,B}$ with actual block weights $w_i(B)$ of (58.1). The scaled angles satisfy $B_1<B_2<A_i$ and the limiting gaps are $g_j>0$. Put
$$
 h_{ij}=\Delta g_j(A_i-B_j)^2,\qquad
 G_{ij}(\lambda)=\Delta\Psi_{g_j}(|A_i-\lambda|,|B_j-\lambda|).
$$
Here $\Delta$ is the positive limiting $d/n^2$. For $g>0$ write
$$
 c_g(z)=\frac{(e^z-1)(1-e^{-g})}{1-e^{z-g}},\quad z<g,\qquad
 \Psi_g(r,v)=\sup_{z<g}\{zr^2-v^2c_g(z)\}.
$$
In particular $\Psi_g(r,0)=gr^2$ by $z\uparrow g$, $\Psi_g(0,v)=(1-e^{-g})v^2$ by $z\downarrow-\infty$, and $\Psi_g(0,0)=0$. For a complex scaled orbital axis $\lambda+i\eta$ use the normalized one-particle high vector proportional to $u_-+(\lambda+i\eta)u_+/\sqrt n$ and its orthogonal low projection. If the null or alternative real angle divided by $n^{-1/2}$ tends to $A$, then $n$ times the squared overlap of that state's high vector with the measurement's low vector tends to $(A-\lambda)^2+\eta^2$. Thus the rate is obtained by adding $\eta^2$ to both squared radii.

Fix the original two budgets $e^{-mI-n(x+c_j)}$. In the actual block operator
$$
 \Omega_B=\tfrac12\sum_j e^{nc_j}S_j e^{-g_{j,m}K_j}
$$
use the row threshold $t_{iB}=R_i e^{-mI-nx}$. Write
$$
 \alpha_{ij,m}=\frac1n\log(e^{nc_j}S_j/t_{iB}),\qquad
 \delta_m=\alpha_{i1,m}-\alpha_{i2,m}=J_m+c_1-c_2 .
$$
The physical direct sum can be read from (52) of the companion. To record its normalization here, let a pattern contain $N_0$ vacuum, $l$ single, and $N_2$ double slots. For any one of the four actual two-site states, use its vacuum and double masses $w_0,w_2$ and eigenvalues $\lambda_H>\lambda_L>0$ of its single-sector matrix $M$. The spin label $r$ satisfies $0\le2r\le l$, $d=l-2r$, and $v_B=\binom lr-\binom l{r-1}$. The joint density compressed to this pattern and spin is
$$
 w_0^{N_0}w_2^{N_2}(\det M)^r\operatorname{Sym}^d(M)\otimes I_{v_B}.
$$
In particular its top scalar is $w_0^{N_0}w_2^{N_2}(\lambda_H\lambda_L)^r\lambda_H^d$, denoted $R_i$ for each null and $S_j$ for each alternative. Its trace is this scalar times $v_B \sum_{k=0}^d e^{-g_m k}$ with $g_m=\log(\lambda_H/\lambda_L)$. For each pattern, summing over $r$ gives $w_0^{N_0}w_2^{N_2}(\lambda_H+\lambda_L)^l$: the coefficient of $\lambda_H^{l-k}\lambda_L^k$ is the telescoping sum of $v_B$ over $r\le\min(k,l-k)$, equal to $\binom lk$. Summing over all patterns gives one because $w_0+\lambda_H+\lambda_L+w_2=1$. This normalization uses the original vacuum and double sectors along with the exact two spin gaps.

The factor one half remains in $\Omega_B$. Under each original row, $(\delta_m,\alpha_{i1,m})$ tends to the nonsingular affine Gaussian with
$$
 \alpha_{ij}=x+c_j+h_{ij}-W_{ij},\qquad \delta=\alpha_{i1}-\alpha_{i2}.
\tag{86.1}
$$
The full offsets and covariance are those of (54.1) and (54.3). Use the common whole-block sector $F_m=\{b_{-,m}\le\delta_m\le b_{+,m}\}$ and its limiting event $F=\{b_-\le\delta\le b_+\}$.

**Lemma 86.1 (Actual conditional shell certificate).** Consider a deterministic sequence of blocks with $d/n^2\to\Delta$ and relative price limits $\alpha_{ij}$. If a fixed real axis $\lambda$ satisfies $\alpha_{ij}<G_{ij}(\lambda)$ for both $j$, then $\operatorname{Tr}\xi_{i,B}1_{\{\Omega_B\ge t_{iB}\}}\to0$. If $\alpha_{ij}>h_{ij}$ for at least one $j$, the same probability tends to one. Both conclusions persist under vanishing common threshold shifts.

Let $K_\lambda$ be the spin excitation at the finite orbital angle $\lambda/\sqrt n$. Write $p_i,p_j'$ for the actual squared sine of the corresponding angle differences from the null and alternative orbitals. For the shell $Q=1_{\{|K_\lambda-dp_i|\le n^{3/4}\}}$, the conditional second moment from the symmetric spin entries in (58.1) gives $\operatorname{Tr}\xi_{i,B}(I-Q)=O(n^{-1/2})$. In its $k$-th null number vector, $K_\lambda$ has diagonal $dp_i+(1-2p_i)k$ and squared adjacent entries $p_i(1-p_i)(k+1)(d-k)$ and $p_i(1-p_i)k(d-k+1)$. This gives conditional second moment about $dp_i$ bounded by $C(1+dp_i)$, using the bounded first two moments of the original conditional geometric law and the uniform lower bound on the actual null gap. Since $d\le m$ and $p_i=O(1/n)$, Chebyshev yields the claimed tail. For fixed $z<g_j$, the one-copy tilt is $T_{j,m}=e^{z\pi_\lambda/2}e^{-g_{j,m}\pi_j}e^{z\pi_\lambda/2}$, where the $\pi$'s are the actual rank-one low projections. Its top eigenvalue is $\nu_{j,m}(z)$, with trace $1+e^{z-g_{j,m}}+p_j'(e^z-1)(1-e^{-g_{j,m}})$ and determinant $e^{z-g_{j,m}}$. The eigengap at $p_j'=0$ stays positive for this fixed tilt, so its top logarithm has the expansion below. The symmetric power of a positive one-copy operator has norm its top eigenvalue to the $d$-th power. Congruencing this symmetric tilt by $e^{-zK_\lambda/2}$ on the shell gives
$$
 \|Q e^{-g_{j,m}K_j}Q\|
 \le \nu_{j,m}(z)^d e^{-zdp_i+|z|n^{3/4}},\qquad
 \log\nu_{j,m}(z)=c_{g_{j,m}}(z)p_j'+O((p_j')^2).
$$
The limiting normalized log bound is $\Delta[c_{g_j}(z)|B_j-\lambda|^2-z|A_i-\lambda|^2]$. Finite tilts certify any strict gap below $G_{ij}(\lambda)$, including the boundary radii of (65.1). For two strict gaps this proves exponential smallness of $\|Q\Omega_BQ\|/t_{iB}$. With $P=1_{\{\Omega_B\ge t_{iB}\}}$, one has $\|QPQ\|\le\|Q\Omega_BQ\|/t_{iB}$. The Hilbert–Schmidt triangle inequality through $Q$ and $I-Q$ now gives the zero limit.

For the one limit, the $j$-th thermal exponential divided by the threshold has null logistic probability tending to one when $\alpha_{ij}>h_{ij}$, by concentration of its true excitation in (58.1). Its factor one half contributes a vanishing score shift. The positive order comparison with $\Omega_B/t_{iB}$ and operator monotonicity of $s_1(X)=X(I+X)^{-1}$ give the same soft limit. Apply the scalar spectral squeeze of §85, shifting by a sufficiently small fixed $\varepsilon$ in the common score to preserve the strict inequalities, to obtain the hard limit.

## 87. Exact optimization over the real axes

**Theorem 87.1 (Unique crossing in the two-rate shell envelope).** Put
$$
 E_i(\delta)=\sup_{\lambda\in\mathbb R}\min\{G_{i1}(\lambda),\delta+G_{i2}(\lambda)\}.
$$
For sufficiently small fixed physical displacement, the supremum is attained on $[B_1,B_2]$. For $\delta\le b_{i,-}$ its value is $\delta+h_{i2}$, attained at $B_2$. For $\delta\ge b_{i,+}$ its value is $h_{i1}$, attained at $B_1$. Inside $(b_{i,-},b_{i,+})$ the unique maximizing real axis $\lambda_i(\delta)$ satisfies $G_{i1}(\lambda_i)=\delta+G_{i2}(\lambda_i)$ and varies continuously and strictly decreasingly in $\delta$. Allowing a complex axis gives the same envelope. The envelope is continuous and 1-Lipschitz.

For one gap $g$ and centers $B<A$, write $r=|A-\lambda|$, $v_0=|B-\lambda|$, and let $z$ be the finite saddle when $r,v_0>0$. The stationarity condition is $r^2/v_0^2=c_g'(z)$, where $c_g'(z)=e^z(1-e^{-g})^2/(1-e^{z-g})^2$ increases strictly and spans $(0,\infty)$. It gives $c_g(z)=2(r/v_0)\sinh(z/2)$. Differentiating the objective at the saddle gives the following derivatives of $\Psi_g(r,v_0)$ on the three open intervals:
$$
 \begin{cases}
 2r(2\sinh(z/2)-z),&\lambda<B,\\
 -2r(z+2\sinh(z/2)),&B<\lambda<A,\\
 2r(z-2\sinh(z/2)),&A<\lambda .
 \end{cases}
$$
The first derivative is positive. The second is negative before the midpoint $(A+B)/2$ and positive after it, by the sign of $z$. The third is positive. At $B,A$ use continuity. From $c_g''(0)=\coth(g/2)$, expansion of the Legendre objective at $\lambda\to+\infty$ gives $2\tanh(g/2)(A-B)^2$: here $r^2/v_0^2-1=-2(A-B)/v_0+O(v_0^{-2})$ and the supremum equals $v_0^2(r^2/v_0^2-1)^2/(2c_g''(0))+o(1)$. The entire right half above the midpoint is bounded by this value, strictly smaller than $g(A-B)^2$. The unique global maximum is therefore at $B$.

By (123), $v=B_2-B_1$ is of smaller order in $a$ than every $A_i-B_j$. The interval $[B_1,B_2]$ is then below both midpoints for each row. There $G_{i1}$ strictly decreases and $G_{i2}$ strictly increases. Every axis to the left of $B_1$ is dominated in both coordinates by $B_1$. For axes between $B_2$ and the first midpoint, both coordinates decrease. Past the first midpoint, the first coordinate is bounded by its right-half bound. The second is bounded by $\Delta g_2v^2$ between the two midpoints by (59.4) and by its right-half bound beyond the second midpoint. Both bounds are strictly below the respective values at $B_2$ for sufficiently small fixed $a$. For the first coordinate, $G_{i1}(B_2)/h_{i1}\to1$ as $a\downarrow0$ by the saddle expansion in §82. For the second, $G_{i2}(B_2)=h_{i2}$. This proves domination by one of the two endpoints outside the interval.

The endpoint differences are $G_{i1}(B_2)-h_{i2}=b_{i,-}$ and $h_{i1}-G_{i2}(B_1)=b_{i,+}$ from (59.2). On the interval, strict opposing monotonicities give the claimed maximizer by comparing the two rates, and give uniqueness and monotonicity inside. In the open interval,
$$
 E_i'(\delta)=\frac{G_{i1}'(\lambda_i(\delta))}
 {G_{i1}'(\lambda_i(\delta))-G_{i2}'(\lambda_i(\delta))}\in(0,1).
$$
The Lipschitz bound follows from the minimum of a constant and a function of slope one, then taking suprema. A complex axis adds $\eta^2$ to both squared radii, which changes the dual objective by $\eta^2(z-c_g(z))$. Convexity gives $c_g(z)\ge z$, so the complex rate is bounded by the real rate at the same real coordinate.

## 88. Strict improvement over the optimal fixed fine measurement

**Theorem 88.1 (Common-effect central risk bounds).** In the original sufficiently small fixed physical family, on the budget-specific common sector $F_m$, the unrestricted two-cost minimax risk obeys
$$
\begin{aligned}
 \max_i\Pr_i\{F,\ \alpha_{i1}>\min(h_{i1},\delta+h_{i2})\}
 &\le \liminf_m\Pi_m^{F_m}(x+c_1,x+c_2)\\
 &\le \limsup_m\Pi_m^{F_m}(x+c_1,x+c_2)
 \le \max_i\Pr_i\{F,\ \alpha_{i1}\ge E_i(\delta)\}.
\end{aligned}
\tag{88.1}
$$
For every finite budget pair the upper bound is strictly smaller than the infimum of the limiting minimax risks of the fixed real or complex fine orbital-spin measurements of §66, each with its optimal classical processing and the same common sector. The strict gain for each row occurs on an open region of positive Gaussian mass with both prices positive and overlapping cutoff disks.

On any compact strict accepting region $\alpha_{i1}<E_i(\delta)$, Lemma 86.1 applies uniformly near $d/n^2=\Delta$. Otherwise a contradicting sequence has a convergent subsequence of its score coordinates, and at the limit one fixed axis and two finite tilts certify strict gaps. The same compactness argument works on the strict high-probability region and under vanishing deterministic score shifts. Exhaust the strict regions by compacts. Both graphs have zero Gaussian mass by (86.1), and the two moving boundaries converge with zero limiting boundary mass. This gives the sub-CDF estimates against each actual row weight. The true common spectral effect of (60.5) uses the two row thresholds of the same arithmetic mixture. Its total mixture cost is at most half the allowed scalar cost, so it satisfies both original alternative costs and its limiting upper risk is bounded by the right side of (88.1). The converse in §60 gives the lower bound. Along the strict interior of a row's strip, $E_i(\delta)$ is strictly below the upper graph $\min(h_{i1},\delta+h_{i2})$. Thus (88.1) leaves an intermediate region for that row's unrestricted limit.

For a fixed fine measurement, its exact limiting row loss is
$$
 \Pr_i\{F,\ \alpha_{i1}\ge \min(G_{i1},\delta+G_{i2})\},
\tag{88.2}
$$
where the rates use its fixed real or complex axis. Indeed the fine outcome $(B,k)$ is the projection onto the $k$-th measured spin vector in block $B$, tensored with its multiplicity identity. Its exact probabilities are
$$
 p_i(B,k)=v_BR_i\langle k|e^{-g_{i,m}^\rho K_i^\rho}|k\rangle,\qquad
 q_j(B,k)=v_BS_j\langle k|e^{-g_{j,m}K_j}|k\rangle.
$$
In the log likelihood the common $v_B$ cancels exactly. Each spin diagonal is the diagonal of the actual normalized exponential times its finite partition factor $Z=\sum_{l=0}^d e^{-g l}$. Both partition factors are bounded by the geometric sums at the uniform positive gap. Applying (65.2) directly to the alternative exponential uses its own limiting gap $g_j$ and the angle relative to the measurement axis. Under row $i$ the measured excitation divided by $n$ tends to the null center. Its own normalized log diagonal divided by $n$ tends to zero by the same local law, since its rate vanishes at its center. Both spin partition factors have bounded logarithms. Thus the measured score divided by $n$ is asymptotic to the exact top scalar score plus $G_{ij}$. For real axes this also recovers the score of §67. The same change-of-measure sandwich as in §68 applies after restriction to $F_m$. Accept the union of the two row likelihood conjunctions with added $\log 2$ for simultaneous feasibility. On a score shortfall by $n\varepsilon$, every feasible test has accepted null mass at most $2e^{-n\varepsilon}$ by the two costs. Let $\varepsilon\downarrow0$ using the nondegenerate Gaussian, to obtain the maximum of (88.2) as the exact measured limit.

For any fixed real axis and each row there is an interior relative budget coordinate $\delta\in(b_{i,-},b_{i,+})\subseteq[b_-,b_+]$ where that axis differs from $\lambda_i(\delta)$. By uniqueness and continuity, a nonempty open region of positive Gaussian mass lies strictly between its fixed threshold and $E_i$. The adaptive threshold and its second price $E_i-\delta$ are strictly positive there, since at the crossing they equal $G_{i1}(\lambda_i)$ and $G_{i2}(\lambda_i)$, positive on $[B_1,B_2]$ for the family in Theorem 87.1. Take prices just below the adaptive threshold to keep both positive and apply §82 for overlap. Each row's adaptive loss bound is strictly smaller than its fixed-axis loss. This gives strict inequality for the maxima. Complex axes are dominated by their real parts. The domination outside $[B_1,B_2]$ holds in both rows for the same endpoint, so the infimum of fixed-axis risks is attained on this compact interval by continuity of (88.2). Strict inequality applies at that minimizing axis.

## 89. Shape of the shell envelope for small displacement

**Proposition 89.1 (Uniform leading envelope).** Take the copy limit at each admissible fixed $a$, then let $a\downarrow0$ at fixed physical $t,s,p$. Put $s_i=A_i-B_1$, $v=B_2-B_1$, and $e_i=\Delta s_iv$. With $g$ the common gap limit as $a\downarrow0$, put $L=2g+4\sinh(g/2)$ and $R=4\sinh(g/2)-2g$. Then uniformly for $z\in\mathbb R$,
$$
 \frac{E_i(h_{i1}-h_{i2}+e_i z)-h_{i1}}{e_i}\longrightarrow
 \begin{cases}
 z,&z\le-L,\\[1mm]
 -L(R-z)/(L+R),&-L\le z\le R,\\[1mm]
 0,&z\ge R .
 \end{cases}
$$
On compact subintervals of $(-L,R)$, $(\lambda_i-B_1)/v$ at this argument converges uniformly to $(R-z)/(L+R)$.

Indeed (124) gives $g_1=g-a$ and $g_2=g+b(a)-ka^2$, with $b(a)\to0$. Write $\lambda=B_1+uv$ for $0\le u\le1$. The uniform large-radius expansion of §82 is $\Psi_g(r,v_0)=gr^2-4rv_0\sinh(g/2)+O(v_0^2)$ at $v_0/r\to0$, including $v_0=0$ by the exact endpoint. In the two arms $r=s_i-uv$, while $v_0=uv$ and $(1-u)v$ respectively. Expanding at $h_{i1}$ and $h_{i2}$, the two offsets divided by $e_i$ are $-Lu+o(1)$ and $-R(1-u)+o(1)$, uniformly in $u$, since $v/s_i\to0$ and both gaps converge to $g$. Taking maxima of minima changes the limiting expression by at most the largest uniform error, independently of $z$. The maximizer of the limiting expression is the clipped crossing $(R-z)/(L+R)$. On interior compacts both opposing slopes are bounded away from zero, so uniform errors force the maximizing coordinates to converge uniformly. The normalized single-arm upper graph is $\min(0,z)$. For $-L<z\le0$ its gap above the shell envelope is $R(z+L)/(L+R)$, and for $0\le z<R$ it is $L(R-z)/(L+R)$.

## 90. Source and verification

The finite shell and local probability laws, actual scalar weights, and coupled Gaussian law come from the companion volume. The operator comparison keeps the physical alternatives as whole tensor powers and retains their exact two budget weights. The new real-axis optimization and strict gain on the overlapping central mass are ordinary analytic results. Independent GPT Pro checked the finite tilt, shell optimization, complex-axis domination, Gaussian risk comparison, and the leading envelope with the common gap limit. The physical normalization follows from the block trace identities in §86. The finite replay checks symbolic tilt and crossing identities and samples two instances of the axis bounds. The intermediate inverse-probe limit in (88.1) remains open. [Connected Jacobi KMS collar](JACOBI_KMS_ACTIVE_LABEL_CUTOFF.md) · [Swingle–Wang, arXiv v3](https://arxiv.org/abs/1811.04956v3)

## 追加锚（本行以下为增补区）
