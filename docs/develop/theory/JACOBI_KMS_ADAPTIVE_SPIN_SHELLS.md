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

## 91. The geometric converse on the original two-cost experiment

This append continues §§86–90 at revision `7cfde365275a9c698b1854af9945980d164b17a9`. It evaluates the geometric converse graph, proves its full-thermal spectral sufficient-one rule, and identifies a common positive-price sector with an exact unrestricted risk limit. The intermediate region between the shell and geometric graphs remains outstanding.

Retain the transverse family of the [companion volume, §§36–40, 54 and 58–60](JACOBI_KMS_ACTIVE_LABEL_CUTOFF.md). Its inverse temperature is $1$; its real zero-onsite half-line Jacobi reference has hopping $t>0$ except for $0<s<t$ at $(4,5)$; observation is on sites $1,2$ and retention starts at site $2$. Keep the four onsite and first-two-bond perturbation chart, the positive-bond analytic inverse branch and uniform faithful collar, $12t<1$, $(12t)^3<y^2$, complementary occupations $p_-+p_+=1$ with $p_+<1/2$, and the original sufficiently small positive displacement $p_+-d_+(t,s)$ from the reference occupation. Both inputs and the common reference delete the same bond $(N,N+1)$. Recovery is ordinary Petz with that cut reference and its actual retained compression. Thus the four densities are the genuine two-mode Fock densities, including vacuum and double occupations and the nonzero physical hopping covariance.

Fix $t,s,p,\gamma>0$ in this domain first. Where curvature or small-displacement existence is asserted below, choose a sufficiently small admissible $a>0$ in this same analytic family, then freeze it. Keep $\tau,k,b(a)$ of companion §38 and choose a finite $M$ before calibration with $M>1+\max_jL_{1j}+|C_2^{\rm mid}-C_1^{\rm mid}|$ and $M>\eta_*+1$, where $C_i^{\rm mid}$ and $\eta_*$ are the original midpoint constants (130) and the constant of companion §41. Use every sufficiently large even $N-4$, the rounded $m=m_N$ of (127), $n=\sqrt m$, $h=m^{-1/4}=n^{-1/2}$, and the exact calibration (128). Any subsequent limit $a\downarrow0$ is taken after these fixed-$a$ copy limits. An $a$ previously checked only for the midpoint sign is not thereby certified for global curvature.

Use the common pattern/Schur blocks of §86:

$$
\begin{aligned}
\rho_i^{\otimes m}|_B&=R_i e^{-g_{i,m}^{\rho}K_i^\rho}\otimes I_{v_B},&
\sigma_j^{\otimes m}|_B&=S_j e^{-g_{j,m}K_j}\otimes I_{v_B},\\
\xi_{i,B}&=e^{-g_{i,m}^{\rho}K_i^\rho}/Z_{i,d},&
w_i(B)&=v_BR_iZ_{i,d},\qquad \sum_Bw_i(B)=1.
\end{aligned}
$$

Here every $K$ is the sum of its actual rank-one low-orbital projection on $\operatorname{Sym}^d(\mathbb C^2)$. For a covariance $K$, the vacuum, single and double blocks are $\det(I-K)$, $K-\det(K)I$ and $\det K$. In a pattern with $N_0$ vacua, $l$ singles and $N_2$ doubles, the spin $r$ has $d=l-2r$ and multiplicity $v_B=\binom lr-\binom l{r-1}$. If $\lambda_H>\lambda_L$ are the single-block eigenvalues, its top scalar is

$$
 w_0^{N_0}w_2^{N_2}(\lambda_H\lambda_L)^r\lambda_H^d.
$$

These are the $R_i,S_j$ above. Summing the spin traces gives $(\lambda_H+\lambda_L)^l$, and summing patterns gives one. All scalar and determinant movements therefore remain in the normalized whole Fock powers.

For fixed finite $x,c_1,c_2$, put $L=mI+nx$ and

$$
\begin{aligned}
\Omega_{m,c}&=\tfrac12\big(e^{nc_1}\sigma_1^{\otimes m}+e^{nc_2}\sigma_2^{\otimes m}\big),\\
\mathcal B_{j,B}&=e^{nc_j}S_je^{-g_{j,m}K_j},\qquad
\Omega_B=\tfrac12(\mathcal B_{1,B}+\mathcal B_{2,B}),\qquad t_{iB}=R_ie^{-L},\\
\alpha_{ij,m}&=n^{-1}\log(e^{nc_j}S_j/t_{iB}),\qquad
\delta_m=\alpha_{i1,m}-\alpha_{i2,m}=J_m+c_1-c_2.
\end{aligned}
\tag{91.1}
$$

For any common union $C_m$ of whole blocks, the unrestricted, unnormalized sector risk is exactly

$$
\Pi_m^{C_m}(x+c_1,x+c_2)=
\inf_{\substack{0\le T\le I\\
\operatorname{Tr}\sigma_j^{\otimes m}T\le e^{-mI-n(x+c_j)},\ j=1,2}}
\max_{i=1,2}\operatorname{Tr}\rho_i^{\otimes m}C_m(I-T).
\tag{91.2}
$$

The two inequalities in (91.2) are separate constraints on the original whole powers. The factor $1/2$ in (91.1) is retained throughout.

The inherited joint limit under each null is $d/n^2\to\Delta>0$, $\theta_{i,m}/h\to A_i$, $\phi_{j,m}/h\to B_j$, with $B_1<B_2<\min_iA_i$ and $g_{j,m}\to g_j>0$. Set $s_i=A_i-B_1$, $v=B_2-B_1$, $h_{ij}=\Delta g_j(A_i-B_j)^2$. With the full offsets of companion (54.1),

$$
\begin{gathered}
\alpha_{ij}=x+c_j+h_{ij}-W_{ij},\qquad W_{ij}=Z_j+D_{ij},\qquad
Z\sim N(0,\Sigma),\qquad \Sigma=V\Xi\Xi^{\mathsf T}>0,\\
V=p_+(1-p_+),\quad
\Xi=\begin{pmatrix}a&0\\ka^2&b(a)\end{pmatrix},\quad
\alpha=p_-^2,\quad\beta=p_+^2,\quad\Delta=\alpha-\beta,\quad g=\log(\alpha/\beta),\\
L_{ij}=h_{ij}+\Delta(g-g_j)A_i^2
+\Delta_j\left(\frac\beta{\beta_j}-\frac\alpha{\alpha_j}\right)B_j^2,
\qquad D_{1j}=L_{1j},\quad D_{2j}=M+L_{2j}.
\end{gathered}
\tag{91.3}
$$

Here $\alpha_j,\beta_j$ are the actual limiting recovered high/low single masses and $\Delta_j=\alpha_j-\beta_j$. The standalone $\alpha$ in this mass notation is distinct from the relative prices $\alpha_{ij}$. No offset in (91.3) is replaced by its angular term alone.

## 92. Explicit angular coefficient and physical curvature

Write $u_j=g_j/2$, $q=u_2-u_1>0$, and $H_\lambda=(1-\lambda)u_1+\lambda u_2$ for $0\le\lambda\le1$. Define elementary functions

$$
\begin{aligned}
\mathsf a_\lambda(z)&=\frac{\sinh((1-\lambda)z)}{\sinh z},&
\mathsf b_\lambda(z)&=\frac{\sinh(\lambda z)}{\sinh z},\\
w_\lambda&=\frac{\mathsf b_\lambda(q)\sinh u_2}{\sinh H_\lambda},&
r_\lambda&=\frac{2\sinh u_1\sinh u_2
[\mathsf a_\lambda'(q)\cosh u_1+\mathsf b_\lambda'(q)\cosh u_2]}
{\sinh q\sinh H_\lambda},\\
P_\lambda&=4(H_\lambda w_\lambda-\lambda u_2),&
Q_\lambda&=r_\lambda+2\lambda u_2-2H_\lambda w_\lambda^2,\\
C_i(\lambda)&=\Delta(P_\lambda s_iv+Q_\lambda v^2).
\end{aligned}
\tag{92.1}
$$

Primes here differentiate $z$; for example

$$
\mathsf b_\lambda'(q)=
\frac{\lambda\cosh(\lambda q)\sinh q-\sinh(\lambda q)\cosh q}{\sinh^2q}.
$$

The analogous expression for $\mathsf a_\lambda'$ replaces $\lambda$ by $1-\lambda$. Thus all derivatives in $\lambda$ below are derivatives of explicit real elementary functions. One has $C_i(0)=C_i(1)=0$, with a removable analytic extension at $q=0$.

For clarity, the previously obtained local coefficient has the following finite-row derivation. Normalize the two actual single matrices by their determinant square roots and use the first recovered eigenbasis:

$$
 X=\operatorname{diag}(e^{u_1},e^{-u_1}),\qquad
 Y=\operatorname{Rot}(\omega)\operatorname{diag}(e^{u_2},e^{-u_2})\operatorname{Rot}(\omega)^{\mathsf T}.
$$

For the genuine base-first mean $X\#_\lambda Y=X^{1/2}(X^{-1/2}YX^{-1/2})^\lambda X^{1/2}$, the determinant-one Cayley–Hamilton identity gives

$$
 X\#_\lambda Y=\mathsf a_\lambda(z)X+\mathsf b_\lambda(z)Y,
\qquad \cosh z=\cosh q+2\sinh u_1\sinh u_2\sin^2\omega.
\tag{92.2}
$$

Its positive log eigenvalue is $H_\lambda+r_\lambda\omega^2+O(\omega^4)$ and its high angle is $w_\lambda\omega+O(\omega^3)$. For a null high vector at angle $\zeta$, subtracting the two original log expectations from
$(H_\lambda+r_\lambda\omega^2)\cos(2\zeta-2w_\lambda\omega)$ gives $P_\lambda\zeta\omega+Q_\lambda\omega^2+O((|\zeta|+|\omega|)^4)$. The pure $\zeta^2$ terms cancel.

Apply this first at the actual moving gaps and angles, with $\zeta=\theta_{i,m}-\phi_{1,m}$, $\omega=\phi_{2,m}-\phi_{1,m}$. Analytic functional calculus on the faithful collar gives the fourth-order remainder uniformly in $\lambda$, including two $\lambda$ derivatives; simultaneous angle reversal excludes odd total degrees. Hence, for the actual single blocks $M_{j,m}$ and actual null high vector $e_{i,m}$,

$$
\begin{aligned}
\ell_{i,m}(\lambda)&=
\langle e_{i,m},[\log(M_{1,m}\#_\lambda M_{2,m})
-(1-\lambda)\log M_{1,m}-\lambda\log M_{2,m}]e_{i,m}\rangle,\\
\frac dn\ell_{i,m}(\lambda)&\longrightarrow C_i(\lambda)
\quad\hbox{uniformly in }\lambda\hbox{ in each null probability}.
\end{aligned}
\tag{92.3}
$$

Indeed the angles are $O(n^{-1/2})$, so the scaled fourth-order error is $O(n^{-1})$, while $d/n^2\to\Delta$. Scalar Fock sectors and log determinants interpolate exactly under the unnormalized mean. In particular the comparison score is the convex combination of the two actual scores minus $d\ell_{i,m}$, with no trace-one normalization.

**Proposition 92.1 (Physical curvature).** Put

$$
\begin{gathered}
u=g/2,\quad D=K_G-K_R>0,\quad
K_0=(u\coth u-1)D,\quad J_\ast=(\sinh u\cosh u-u)/2>0,\\
\tau=K_0/(r_0J_\ast),\quad r_0\in\{2,3\},\qquad
\mathcal H=K_0\tau-J_\ast\tau^2>0,\qquad
\chi=\sqrt\gamma/D_{\max}(a),\qquad
\kappa(a)=\Delta\chi^2\mathcal H a^4.
\end{gathered}
$$

Use the choice of $r_0$ in companion §38, ensuring
$\nu=(K_G/K_R)(\tau-T_B)+T_A\ne0$. On the actual physical chart, for both rows,

$$
 C_i(\lambda)=\kappa(a)[4\lambda(1-\lambda)+O_{C^2}(a)].
\tag{92.4}
$$

Consequently, for sufficiently small fixed admissible $a$,

$$
\begin{gathered}
C_i''(\lambda)<0\quad(0\le\lambda\le1),\qquad
C_i'(0)=4\kappa+O(\kappa a)>0,\qquad
C_i'(1)=-4\kappa+O(\kappa a)<0,\\
\max_\lambda C_i(\lambda)=\kappa[1+O(a)]>0.
\end{gathered}
\tag{92.5}
$$

Proof. The physical jets are

$$
\begin{gathered}
s_i=\chi[Da+O(a^2)],\qquad v=\chi[\tau a^2+O(a^3)],\\
u_1=u-a/2,\qquad u_2=u+(b(a)-ka^2)/2,\qquad
b(a)=a+\Delta a^2/3+O(a^3),\quad q=a+O(a^2).
\end{gathered}
$$

The power series of $\sinh(\lambda q)/\sinh q$ is uniform with two $\lambda$ derivatives. Differentiating $H_\lambda\mathsf b_\lambda(q)\sinh u_2/\sinh H_\lambda-\lambda u_2$ at $q=0$ yields

$$
P_\lambda=4\lambda(1-\lambda)(u\coth u-1)a+O_{C^2}(a^2).
$$

Also $\mathsf a_\lambda'(q)+\mathsf b_\lambda'(q)=-\lambda(1-\lambda)q+O(q^3)$. Thus $r_\lambda=-2\lambda(1-\lambda)\sinh u\cosh u+O_{C^2}(a)$ and $2\lambda u_2-2H_\lambda w_\lambda^2=2u\lambda(1-\lambda)+O_{C^2}(a)$, proving

$$
Q_\lambda=-4\lambda(1-\lambda)J_\ast+O_{C^2}(a).
$$

Substitute the physical angle jets in (92.1) after dividing by $\chi^2$. This proves (92.4) without assuming that $\chi$ stays bounded. In fact $K_R<K_G<0$ gives

$$
D_{\max}(a)=\Delta|K_R|a+O(a^2),\qquad
\kappa=\frac{\gamma\mathcal H}{\Delta K_R^2}a^2[1+O(a)],\qquad
e_i=\Delta s_iv=\frac{\gamma D\tau}{\Delta K_R^2}a[1+O(a)].
\tag{92.6}
$$

The normalized second derivative in (92.4) is $-8+O(a)$ and the endpoint first derivatives are $4+O(a)$ and $-4+O(a)$. Choosing $a$ within the analytic chart to make these errors small proves (92.5). This is an analytic existence prescription; it is not a numerical certification of a preselected physical tuple.

## 93. Evaluated fixed-displacement graph and the finer parabolic profile

**Theorem 93.1 (Evaluated geometric graph).** In the curvature domain of Proposition 92.1 define

$$
 U_i(\delta)=\min_{0\le\lambda\le1}
 \{(1-\lambda)h_{i1}+\lambda h_{i2}+\lambda\delta-C_i(\lambda)\}.
\tag{93.1}
$$

Set $z=\delta+h_{i2}-h_{i1}$ and $d_i^-=C_i'(1)<0<d_i^+=C_i'(0)$. The complete fixed-$a$ evaluation is

$$
\begin{cases}
\lambda_i=1,\quad U_i(\delta)=\delta+h_{i2},&z\le d_i^-,\\
C_i'(\lambda_i)=z,\quad 0<\lambda_i<1,\quad
U_i(\delta)=h_{i1}+\lambda_i z-C_i(\lambda_i),&d_i^-<z<d_i^+,\\
\lambda_i=0,\quad U_i(\delta)=h_{i1},&z\ge d_i^+.
\end{cases}
\tag{93.2}
$$

The interior equation has exactly one root of the explicitly given elementary derivative (92.1). Thus (93.2) requires one strictly monotone scalar root, rather than a continuum minimization. The graph is $C^1$, concave and $1$-Lipschitz; $U_i'=\lambda_i$, and $U_i''=1/C_i''(\lambda_i)<0$ on the interior branch. It agrees with $m_i(\delta)=\min(h_{i1},\delta+h_{i2})$ outside, and is strictly below it inside

$$
h_{i1}-h_{i2}+C_i'(1)<\delta<h_{i1}-h_{i2}+C_i'(0).
\tag{93.3}
$$

The largest vertical gap $m_i-U_i$ occurs exactly at $\delta=h_{i1}-h_{i2}$ and equals $\max C_i$.

Proof. The derivative of the objective minus $h_{i1}$ is $z-C_i'(\lambda)$, and its second derivative is $-C_i''(\lambda)>0$. Its endpoint signs give (93.2), including equality. Differentiation gives the stated slopes. In (93.3), the endpoint pointing toward the interior has a strictly descending direction, so the minimum is strictly below the smaller endpoint value. To the left of $h_{i1}-h_{i2}$ the gap has derivative $1-\lambda_i>0$ inside (93.3); to the right it has derivative $-\lambda_i<0$. At the center its value is $\max C_i$.

**Proposition 93.2 (Uniform finer profile).** After the fixed-$a$ copy limit, as $a\downarrow0$, uniformly for all $z\in\mathbb R$,

$$
\frac{U_i(h_{i1}-h_{i2}+\kappa(a)z)-h_{i1}}{\kappa(a)}
\longrightarrow
\mathcal P(z)=
\begin{cases}
z,&z\le-4,\\
-(4-z)^2/16,&-4\le z\le4,\\
0,&z\ge4.
\end{cases}
\tag{93.4}
$$

On compact subintervals of $(-4,4)$ the optimizing weight tends uniformly to $(4-z)/8$. The graph's notch has width $8\kappa[1+O(a)]$ and depth $\kappa[1+O(a)]$.

Proof. By (92.4), replacing $C_i/\kappa$ by $4\lambda(1-\lambda)$ changes the minimum against $\lambda z$ by at most $O(a)$, independently of $z$. The minimum of $4\lambda^2+(z-4)\lambda$ on $[0,1]$ gives (93.4); strict monotonicity of the derivatives gives the optimizer convergence.

This is the finer $\Theta(a^2)$ scale, whereas the shell envelope of Proposition 89.1 varies on $e_i=\Theta(a)$. To locate it in the original central strip, write
$\ell_g=2g+4\sinh(g/2)>0$ and $r_g=4\sinh(g/2)-2g>0$. The row boundaries of §87 satisfy

$$
b_{i,-}=h_{i1}-h_{i2}-\ell_ge_i+o(e_i),\qquad
b_{i,+}=h_{i1}-h_{i2}+r_ge_i+o(e_i).
$$

Here $b_-=\min_i b_{i,-}$ and $b_+=\max_i b_{i,+}$ are the original common boundaries. Since $\kappa=o(e_i)$, the entire notch (93.3) lies strictly inside its row strip and the common strip for sufficiently small fixed $a$. Its two prices remain positive, since
$h_{ij}\to\gamma gD^2/(\Delta K_R^2)>0$. Moreover, uniformly for bounded $z$,

$$
 U_i(h_{i1}-h_{i2}+\kappa z)-E_i(h_{i1}-h_{i2}+\kappa z)
 =e_i\frac{\ell_gr_g}{\ell_g+r_g}+o(e_i)>0.
\tag{93.5}
$$

This follows from Proposition 89.1 at $\kappa z/e_i\to0$ and $U_i=h_{i1}+O(\kappa)$. In particular the evaluated geometric converse leaves a quantitatively larger intermediate gap below it.

## 94. Sufficient-one for the entire thermal null and the actual arithmetic costs

**Theorem 94.1 (Full-thermal sufficient-one).** Fix an admissible $a$. For a deterministic sequence of actual blocks with $d/n^2\to\Delta$ and finite relative price limits $\alpha_1,\alpha_2$, put $\delta=\alpha_1-\alpha_2$ and define $U_i$ by (93.1). Then

$$
\alpha_1>U_i(\delta)\quad\Longrightarrow\quad
\operatorname{Tr}\xi_{i,B}1_{\{\Omega_B\ge t_{iB}\}}\longrightarrow1.
\tag{94.1}
$$

This holds for either actual null, for its logistic probe, and under common threshold multipliers with logarithm $o(n)$. The implication itself does not require curvature; curvature evaluates its boundary by (93.2).

Proof. Scalar functional calculus and congruence give
$A\#_\lambda B\le(1-\lambda)A+\lambda B$. Positive powers, products and adjoints are preserved by the symmetric-power representation; direct sums and scalar factors are respected. Tensor multiplicativity also follows from spectral calculus. Consequently the genuine whole-power mean restricts to

$$
H_{\lambda,B}=\mathcal B_{1,B}\#_\lambda\mathcal B_{2,B}
\le(1-\lambda)\mathcal B_{1,B}+\lambda\mathcal B_{2,B}
\le2\Omega_B.
\tag{94.2}
$$

In particular its global price factor is $e^{n((1-\lambda)c_1+\lambda c_2)}$ multiplying $(\sigma_1\#_\lambda\sigma_2)^{\otimes m}$. These are unnormalized means of the actual densities, not powers of a one-copy arithmetic mixture.

Choose a fixed $\lambda$ witnessing the strict inequality in (94.1). Write $H_{\lambda,B}=S_\lambda e^{-g_{\lambda,m}K_\lambda}$. Its actual high angle is $\phi_{\lambda,m}=O(h)$ and its gap stays in a positive compact interval. The exact finite-row log identity (92.3), with every scalar sector retained, gives

$$
\frac{\log(S_\lambda/t_{iB})-dg_{\lambda,m}
\sin^2(\theta_{i,m}-\phi_{\lambda,m})}{n}
\longrightarrow
\alpha_1-\lambda\delta-(1-\lambda)h_{i1}-\lambda h_{i2}+C_i(\lambda)>0.
\tag{94.3}
$$

Here is the explicit full-null concentration estimate. Put $p=\sin^2(\theta_{i,m}-\phi_{\lambda,m})=O(1/n)$. In the null number vector $k$, $K_\lambda$ has diagonal $dp+(1-2p)k$ and squared neighboring entries $p(1-p)(k+1)(d-k)$ and $p(1-p)k(d-k+1)$. The null law on every level $0\le k\le d$ is $e^{-g_{i,m}^\rho k}/Z_{i,d}$. Therefore

$$
\begin{aligned}
\operatorname{Tr}\xi_{i,B}(K_\lambda-dp)^2
&=(1-2p)^2\mathbb E k^2
+p(1-p)\{d(2\mathbb E k+1)-2\mathbb E k^2\}\\
&\le \mathbb E k^2+dp(2\mathbb E k+1)\le C(1+n).
\end{aligned}
\tag{94.4}
$$

The first two geometric moments are uniformly bounded by the positive null gap, and $d\le n^2$. The same estimate applies to each individual alternative axis. Chebyshev, the bounded comparison gap and (94.3) imply
$\operatorname{Tr}\xi_{i,B}f(H_{\lambda,B}/(2t_{iB}))\to1$ for $f(X)=X(I+X)^{-1}$. Inverse order makes $f$ operator monotone, so (94.2) gives the same limit for $f(\Omega_B/t_{iB})$.

Choose a small fixed $\varepsilon>0$ preserving the gap in (94.3). The scalar inequality, applied to $\Omega_B$ by functional calculus,

$$
 f\big(\Omega_B/(t_{iB}e^{\varepsilon n})\big)-e^{-\varepsilon n}I
 \le1_{\{\Omega_B\ge t_{iB}\}}
$$

proves the hard limit. It also proves persistence under $o(n)$ log-threshold shifts. This uses no ordering of spectral projections of different operators. On compact strict price regions the result is uniform: otherwise a contradicting sequence admits a convergent subsequence, whose limiting point has a fixed witnessing $\lambda$ and a positive gap in (94.3). This justifies subsequent averaging with the actual $w_i(B)$.

The finite compression of companion §74 is compatible with this proof. At a threshold $t$, retain actual alternative eigenvectors $|j,k\rangle$ with
$a_je^{-g_{j,m}k}>n^{-8}$, where $a_j=e^{nc_j}S_j/(2t)$, and form columns $\sqrt{a_j}e^{-g_{j,m}k/2}|j,k\rangle$ of $U$. Then

$$
\begin{gathered}
0\le\Omega_B/t-UU^*\le2n^{-8}I,\\
0\le f(\Omega_B/t)-U(I+U^*U)^{-1}U^*\le2n^{-8}I.
\end{gathered}
\tag{94.5}
$$

The omitted alternative tails have operator norm at most $n^{-8}$ each; inverse order and the resolvent identity give the second bound, using $f(UU^*)=U(I+U^*U)^{-1}U^*$. Probing with all null levels, or truncating them at $\lceil8\log n/g_{i,m}^{\rho}\rceil$ with omitted mass at most $n^{-8}/(1-e^{-g_0})$, yields the same sufficient-one. Thus a finite Gram compression represents the full thermal probe with a controlled error; no coherent-vector substitution is used.

## 95. Finite-cost compression and the improved two-null converse

**Lemma 95.1 (Stein-type sector converse from the finite compression).** Let $T$ satisfy both exact inequalities in (91.2), and let $v_n\to\infty$ with $v_n=o(n)$. On any common block sector set

$$
 P_{iB}=1_{\{\Omega_B\ge R_ie^{-L+v_n}\}}.
$$

After pinching to the common blocks and averaging their multiplicities, which preserves the four state functionals, write $T_B$ for the spin effect. Then

$$
\begin{aligned}
\sum_{B\subset C_m}v_B\operatorname{Tr}
\big(R_ie^{-g_{i,m}^{\rho}K_i^\rho}P_{iB}T_BP_{iB}\big)
&\le e^{L-v_n}\operatorname{Tr}\Omega_{m,c}T\le e^{-v_n},\\
\operatorname{Tr}\rho_i^{\otimes m}C_mT
&\le\left[e^{-v_n/2}+
\sqrt{\operatorname{Tr}\rho_i^{\otimes m}C_m(I-P_i)}\right]^2.
\end{aligned}
\tag{95.1}
$$

Proof. The two costs separately give $\operatorname{Tr}\Omega_{m,c}T\le e^{-L}$. On a block, $\rho_i|_B\le R_iI$ and
$\Omega_B\ge R_ie^{-L+v_n}P_{iB}$. Since $P_{iB}$ is a spectral projection of $\Omega_B$, positivity also gives $\operatorname{Tr}\Omega_BT_B\ge R_ie^{-L+v_n}\operatorname{Tr}P_{iB}T_BP_{iB}$. Summing, including $v_B$, proves the first bound. Split $\sqrt T\sqrt{\rho_i^{\otimes m}C_m}$ through $P_i$ and $I-P_i$ and apply the Hilbert–Schmidt triangle inequality; the two squared norms are bounded by the first line and by $\operatorname{Tr}\rho_i^{\otimes m}C_m(I-P_i)$. This proves the second line. Compression of an arbitrary effect to $C_m$ can only decrease the two costs, so (95.1) applies without a measurement restriction.

**Theorem 95.2 (Evaluated improved converse).** On the original budget-specific sector $F_m=\{b_{-,m}\le\delta_m\le b_{+,m}\}$ of §86,

$$
\begin{aligned}
\max_i\Pr_i\{F,\ \alpha_{i1}>U_i(\delta)\}
&\le\liminf_m\Pi_m^{F_m}(x+c_1,x+c_2)\\
&\le\limsup_m\Pi_m^{F_m}(x+c_1,x+c_2)
\le\max_i\Pr_i\{F,\ \alpha_{i1}\ge E_i(\delta)\}.
\end{aligned}
\tag{95.2}
$$

The right side is the existing shell bound. In the sufficiently small fixed-$a$ domain, the new left side is strictly larger than the left side displayed in (88.1), for every finite budget pair.

Proof. Exhaust $\{F,\alpha_{i1}>U_i(\delta)\}$ by compact sets with a positive price-to-graph gap. Theorem 94.1, including the threshold multiplier $e^{v_n}$, makes $\operatorname{Tr}\rho_i C_m(I-P_i)\to0$ there. Lemma 95.1 forces the accepted null mass to zero uniformly over feasible effects. Use the actual joint limit (91.3), then exhaust the event. The graph and strip boundaries have zero Gaussian mass because $(\delta,\alpha_{i1})$ is nonsingular. This proves the lower bound for both rows and hence their maximum. Formula (93.3), inside the common strip, has positive conditional Gaussian density and $U_i<m_i$. Each row's new lower probability is therefore strictly larger than its probability with $m_i$, so the same strict comparison holds for their maxima.

An explicit one-dimensional integral evaluates each row of this converse. Put

$$
\begin{aligned}
v_D&=\Sigma_{11}+\Sigma_{22}-2\Sigma_{12},&
\sigma_0^2&=\det\Sigma/v_D,&
\beta_0&=(\Sigma_{11}-\Sigma_{12})/v_D,\\
\mu_{\delta,i}&=c_1-c_2+h_{i1}-h_{i2}+D_{i2}-D_{i1},&
\mu_{\alpha,i}&=x+c_1+h_{i1}-D_{i1},\\
\mathfrak a_i(t)&=\mu_{\alpha,i}+\beta_0(t-\mu_{\delta,i}).
\end{aligned}
$$

If $f_i$ is the density of $N(\mu_{\delta,i},v_D)$, the row probability in (95.2) is

$$
 \int_{b_-}^{b_+}\Phi\!\left(\frac{\mathfrak a_i(t)-U_i(t)}{\sigma_0}\right)f_i(t)\,dt.
\tag{95.3}
$$

This retains all four offsets and the original correlated covariance. The converse is Stein-type in its finite compression and vanishing accepted mass; it does not invoke a composite Stein theorem or replace the two whole-power constraints by a convexified one-copy model.

## 96. An explicit common positive-price sector with exact risk

Let $r$ be the more displaced row, $A_r=\max(A_1,A_2)$, and $o$ the other row. Define

$$
\begin{gathered}
\delta_0=h_{r1}-h_{r2},\qquad
c_r=\max_{0\le\lambda\le1}C_r(\lambda)>0,\qquad
\alpha_0=h_{r1}-c_r/2,\qquad
G=\max_{j=1,2}(h_{rj}-h_{oj}),\\
\mathfrak m=\min\{c_r/2,\ G-c_r/2,\ \alpha_0,\ \alpha_0-\delta_0,
\ \delta_0-b_-,\ b_+-\delta_0\},\qquad
\eta=\mathfrak m/8,\\
\mathcal D=\{(\delta,\alpha):|\delta-\delta_0|<\eta,
\ |\alpha-\alpha_0|<\eta\}.
\end{gathered}
\tag{96.1}
$$

**Proposition 96.1 (Nonempty rectangle and its margins).** For all sufficiently small fixed admissible $a$, $\mathfrak m>0$. Throughout the closed rectangle in (96.1),

$$
\begin{gathered}
b_-<\delta<b_+,\qquad \alpha>0,\quad\alpha-\delta>0,\\
U_r(\delta)<\alpha<\min(h_{r1},\delta+h_{r2}),\qquad
\alpha>\min(h_{o1},\delta+h_{o2})\ge U_o(\delta).
\end{gathered}
\tag{96.2}
$$

Proof. The physical angle separation in companion (123) is
$A_r^0-A_o^0=|\nu|a^2+O(a^3)$ with $\nu\ne0$. Hence for both $j$,

$$
\begin{aligned}
h_{rj}-h_{oj}
&=\Delta g_j\chi^2(A_r^0-A_o^0)(A_r^0+A_o^0-2B_j^0)\\
&=2\Delta g\chi^2D|\nu|a^3[1+O(a)]>0,\qquad
c_r=\Delta\chi^2\mathcal H a^4[1+O(a)].
\end{aligned}
\tag{96.3}
$$

Thus $\min_j(h_{rj}-h_{oj})/c_r\to\infty$. At the center,
$U_r(\delta_0)=h_{r1}-c_r<\alpha_0<h_{r1}$ and
$\alpha_0-\delta_0=h_{r2}-c_r/2>0$. For the other row,

$$
\min(h_{o1},\delta_0+h_{o2})=h_{r1}-G<\alpha_0.
$$

The center lies strictly in the common strip by §93. Both $U_i$ and each minimum of the two single-arm graphs are $1$-Lipschitz. Moving in the closed rectangle loses at most $2\eta$ from any price-to-graph gap or second-price margin. Since every listed center margin is at least $\mathfrak m=8\eta$, (96.2) follows with positive uniform margins.

The orders are explicit. The two row-$r$ graph gaps at the center are $c_r/2=\Theta(a^2)$; the other-row gap $G-c_r/2$ is $\Theta(a)$; both prices are $\Theta(1)$; and the distances to the common strip edges are $\Theta(a)$. For the last assertion each row-strip edge has its expansion in §93, and all row centers differ by $O(a)$, so the common distances have both upper and positive lower bounds of this order. Consequently, for sufficiently small $a$,

$$
\mathfrak m=c_r/2,\qquad \eta=c_r/16=\Theta(a^2).
\tag{96.4}
$$

After movement across the rectangle the row-$r$ gaps remain at least $c_r/2-2\eta=3c_r/8$. One chooses and freezes $a$ first, then computes and freezes these positive rectangle margins, and only then takes $N,m\to\infty$. No shrinking rectangle in the copy limit is used.

For an exact fixed-$a$ alternative to the curvature hypothesis, choose any fixed $\lambda_0$ with $c=C_r(\lambda_0)>0$, replace $c_r$ by $c$ in (96.1), and require its displayed $\mathfrak m$ to be positive. Then $U_r(\delta_0)\le h_{r1}-c$, so the same argument proves (96.2) and the theorem below. All its certificate quantities are evaluated by (92.1) and the actual row and strip data. A leading small-$a$ plot alone is not such a certificate.

To define one observable finite sector, use the same $R_*=\max(R_1,R_2)$ in each block and set

$$
\alpha_{*,m}=\frac1n\log\frac{e^{nc_1}S_1}{R_*e^{-L}},\qquad
C_m=F_m\cap\{|\delta_m-\delta_0|<\eta,
\ |\alpha_{*,m}-\alpha_0|<\eta\}.
\tag{96.5}
$$

The common score depends on observable block labels and the announced budgets. The common block coordinate uses the exact two-row estimate in Active Lemma 83.1. Its calibration inversion bounds the difference of ordered Fock eigenvalue lists by $O(n^{-1})$ at each fixed admissible $a$. For clarity, let $u_i$ be one of these faithful four-entry probability vectors and $u_o=u_i+\varepsilon$, with $\|\varepsilon\|=O(n^{-1})$ and $\sum_s\varepsilon_s=0$. Uniform positivity and Taylor expansion give $\sum_s u_i(s)\log(u_o(s)/u_i(s))=\sum_s\varepsilon_s+O(\|\varepsilon\|^2)=O(n^{-2})$. The variance under $u_i$ is also $O(n^{-2})$ since the entrywise log ratio is $O(n^{-1})$. The eigenoccupation coupling of Active §66 refines each original null block distribution by the actual truncated geometric spin excitation $k$. Its resulting occupation counts have the multinomial law of $m=n^2$ draws from $u_i$. The corresponding log-ratio sum therefore has bounded mean and variance under either row. In a block this sum equals $\log(R_o/R_i)-(g_o^\rho-g_i^\rho)k$. The actual null gaps have a common positive lower bound on this fixed faithful chart, so $k$ is tight uniformly in $d$ and the correction is $O_{\Pr_i}(1)$. Thus $\log(R_o/R_i)=O_{\Pr_i}(1)$ under each original null and the observable common price differs from its row price by $o_{\Pr_i}(1)$.

**Theorem 96.2 (Exact original sector risk and spectral separation).** With (96.1) and (96.5), define

$$
p_i=\Pr_i\{(\delta,\alpha_{i1})\in\mathcal D\}>0.
$$

For every finite budget pair, on the original two-null experiment with both separate inequalities in (91.2),

$$
\Pi_m^{C_m}(x+c_1,x+c_2)\longrightarrow\max(p_1,p_2).
\tag{96.6}
$$

In fact every sequence of feasible common effects satisfies

$$
\operatorname{Tr}\rho_i^{\otimes m}C_mT_m\longrightarrow0,
\qquad i=1,2.
\tag{96.7}
$$

On this same sector in the more displaced row, both separate alternative events have vanishing probability whereas the arithmetic-mixture event has full sector probability:

$$
\begin{aligned}
\sum_{B\subset C_m}w_r(B)\operatorname{Tr}\xi_{r,B}
1_{\{\mathcal B_{j,B}\ge t_{rB}\}}&\longrightarrow0,\qquad j=1,2,\\
\sum_{B\subset C_m}w_r(B)\operatorname{Tr}\xi_{r,B}
1_{\{\Omega_B\ge t_{rB}\}}&\longrightarrow p_r.
\end{aligned}
\tag{96.8}
$$

Equivalently, the three conditional block probes tend to $0,0,1$ in the original row-$r$ weighted probability restricted to $C_m$.

Proof. The affine Gaussian (91.3) has full support, and $\mathcal D$ has nonempty interior and zero boundary mass. The common-to-row price discrepancy is $o_{\Pr}(1)$; the intersection with $F_m$ changes limiting mass by zero. Thus $\operatorname{Tr}\rho_i^{\otimes m}C_m\to p_i>0$. On typical sector blocks, (96.2) puts row $r$ strictly above $U_r$ with a uniform gap, and puts row $o$ strictly above at least one individual-arm threshold, where $\lambda=0$ or $1$ suffices in Theorem 94.1. Compactness and exhaustion therefore give, for example with $v_n=8\log n$,

$$
\operatorname{Tr}\rho_i^{\otimes m}C_m(I-P_i)\longrightarrow0,
\qquad i=1,2.
$$

Lemma 95.1 proves (96.7), uniformly over feasible effects. The zero effect is feasible for both whole-model costs and has row loss $\operatorname{Tr}\rho_i^{\otimes m}C_m$, proving both sides of (96.6).

For (96.8), row $r$ is strictly below both of its individual graphs in (96.2). Apply (94.4) to each actual $K_j$: its event is
$g_{j,m}K_j\le n\alpha_{rj,m}$, a distance of order $n$ below the concentrated center. Chebyshev gives probability tending to zero. The arithmetic event tends to one by Theorem 94.1. The uniform margins and the original weights yield exactly the three limits in (96.8); atypical blocks have vanishing null mass. This is spectral separation on full thermal nulls with the actual weighted operators, not a statement about their norms or unweighted column angles.

The exact positive masses are evaluated using the quantities of §95:

$$
p_i=\int_{\delta_0-\eta}^{\delta_0+\eta}
\left[
\Phi\!\left(\frac{\alpha_0+\eta-\mathfrak a_i(t)}{\sigma_0}\right)
-\Phi\!\left(\frac{\alpha_0-\eta-\mathfrak a_i(t)}{\sigma_0}\right)
\right]f_i(t)\,dt.
\tag{96.9}
$$

All offsets and the correlation are retained. The sector is unnormalized and budget-specific, as in the original central problem. Its exact risk is not an evaluation of the risk on its complement or of the full experiment.

## 97. Attribution, verification and the remaining spectral region

The original physical calibration, full block normalization, joint score law, shell sufficient-zero rule and shell bound are inherited from companion §§36–40, 54, 58–60, 73–75, 82–85 and this volume §§86–90. Companion §40 supplies the midpoint converse; §51 already states the continuum geometric-envelope principle and its common-cost argument. The local manuscript `next-jacobi-weighted-means-referee-20261203/proof.txt`, §§5–6 and 9–11, already derives the coefficients $P_\lambda,Q_\lambda$, the $C^2$ small-$a$ estimate and strict curvature, and a uniform continuum-envelope converse with grid control; it also examines `next-jacobi-mixture-spectrum-20261203/proof.txt`. Those inputs are attributed here to the earlier work. They are reproduced in §92 to specify precisely the hypotheses and physical parameter dependence used in the evaluated graph and common-sector proof.

The present conclusions drawn from those inputs are the explicit endpoint/unique-root evaluation (93.2), the uniform finer parabolic profile (93.4), and the common positive-price, single-arm-subcritical sector (96.1)–(96.8), with exact risk for both nulls and both original costs. This identifies the additional result relative to the inspected Jacobi sources; it makes no worldwide priority claim for scalar convex duality. The full-thermal proof and finite-cost compression in §§94–95 expose the finite estimates needed for these conclusions.

This append was prepared from `crossdomain-dec07-round18/jacobi/proof.txt` and its existing `replay.py` and `replay-output.json`. The pinned companion and shell source bytes have SHA-256 respectively `944cd02c9147a44e832ebb00db9048704279df68827d665a9be04edb8d98d077` and `a06fe0f683995ee8b364e6f7bd2d78a88cc53ece9131bd5f761b9361fb3a1979`. The recorded replay exited zero. It checks the angular coefficient independently against determinant-one $2\times2$ mean/log calculus, its fourth-order remainder, scalar roots, curvature and parabolic convergence on analytic jets, the rectangle corner inequalities, genuine finite Jacobi Gibbs/Petz Fock densities, whole-power weighted means and both full thermal probes. Its weighted-mean tensor error is $5.364\times10^{-16}$ and thermal Gram identity error $5.483\times10^{-16}$. A common finite projection has the two actual whole-model costs $0.012620170305604118$ and $0.012619776160490380$, below their respective bounds $0.022008576528948984$ and $0.032216649923458510$. Sampled normalized profile errors at $a=0.02,0.01,0.005,0.0025$ are $0.010523745,0.005208236,0.002590627,0.001291931$.

The finite physical example verifies the algebra on a genuine prefix experiment; it does not certify the special calibrated inverse chart numerically. The jet examples do not replace the analytic existence proof or certify a particular physical tuple. Curvature requires the additional sufficiently-small fixed-$a$ qualification in Proposition 92.1; the alternative positive-margin certificate following (96.4) states exactly what suffices at another fixed $a$. These hypotheses, the full offsets, common normalization and uniform averaging margins are explicit points for the independent audit. Independent GPT Pro reviewed the angular and curvature formulas, the full thermal spectral certificate, the two-cost compression and the common rectangle. The common-label argument in §96 gives the normalized log-ratio cancellation and the tight spin correction used in the review.

The proved conditional rules are $\alpha_{i1}<E_i(\delta)$ implying spectral probability zero, and $\alpha_{i1}>U_i(\delta)$ implying spectral probability one. The region between $E_i$ and $U_i$, equality on $U_i$, and the complete central spectral law remain unresolved. In particular $U_i$ has not been identified as the sharp arithmetic spectral transition, and (96.6) supplies no missing reverse inequality on the complementary sector. Formula (93.5) quantifies the residual gap. All statements keep the original domain, whole Fock powers and two separate alternative-cost inequalities.

## 追加锚（本行以下为增补区）

## 98. One physical projection retaining both full thermal nulls

Retain the original connected, positive-bond Jacobi KMS family at inverse temperature one, the faithful analytic inverse chart, the observation on sites 1,2, the retained subsystem starting at site 2, and ordinary Petz recovery using the cut reference. The inputs and reference delete the same bond. Keep the small-coupling assumptions of companion §§36–40 and 51, including $0<s<t$, $12t<1$, $(12t)^3<y^2$, complementary occupations $p_-+p_+=1$, $p_+<1/2$, and the sufficiently small positive displacement $p_+-d_+(t,s)$. Keep the transverse tie $(a,0),(ka^2,b(a))$, the fixed $\gamma>0$, and the finite calibration constant $M$ satisfying
$$
M>1+\max_jL_{1j}+|C_2-C_1|,\qquad M>\eta_*+1.
$$
Here $y,C_i,\eta_*$ and the tie parameters have exactly their original meanings. Use every sufficiently large even $N-4$, the rounded counts and exact calibration of companion §39. As in §86, freeze an admissible sufficiently small positive $a$ before the copy limit; only afterwards may $a\downarrow0$. No arbitrary orbital rotation of the physical experiment, new inverse certificate, or joint $a,m$ limit is assumed.

On an actual pattern/Schur block, suppressing its label, write
$$
\rho_i^{\otimes m}|_B=R_i e^{-g^\rho_{i,m}K_i^\rho}\otimes I_{v_B},\quad
\sigma_j^{\otimes m}|_B=S_j e^{-g_{j,m}K_j}\otimes I_{v_B},\quad
\xi_i=Z_i^{-1}e^{-g^\rho_{i,m}K_i^\rho},\quad w_i(B)=v_BR_iZ_i.
$$
All vacuum, double-occupation and determinant factors remain in $R_i,S_j$; $\sum_Bw_i(B)=1$. Put $n=\sqrt m$. For one common block threshold $\tau>0$, define
$$
\mathcal B_j=\frac{e^{nc_j}S_j}{\tau}e^{-g_{j,m}K_j},\qquad
X=\frac{\Omega_B}{\tau}=\frac{\mathcal B_1+\mathcal B_2}{2},\qquad
M_j=\frac{I+\mathcal B_j}{2}.
\tag{98.1}
$$
These are separately priced whole-power blocks, with the arithmetic factor $1/2$ intact. In particular they are not powers of a one-copy mixture.

Let $g_0>0$ be a common lower bound for the actual null gaps, and set
$$
 k_i=\min\{d,\lceil8\log n/g^\rho_{i,m}\rceil\},\qquad
 \xi_i^K=Z_i^{-1}\sum_{k=0}^{k_i}e^{-g^\rho_{i,m}k}|i,k\rangle\langle i,k|.
$$
Let $Q$ be the orthogonal projection onto the **span** of both retained null windows, and $R=I-Q$. It is not the sum of their projections. Then $\operatorname{rank}Q\le k_1+k_2+2=O(\log n)$ and, for each $i=1,2$,
$$
0\le\xi_i-\xi_i^K,\qquad Q\xi_i^KQ=\xi_i^K,\qquad
\epsilon_i:=\operatorname{Tr}(\xi_i-\xi_i^K)
=Z_i^{-1}\sum_{k=k_i+1}^de^{-g^\rho_{i,m}k}
\le\frac{n^{-8}}{1-e^{-g_0}}.
\tag{98.2}
$$
Indeed the geometric tail starts beyond $8\log n/g^\rho_{i,m}$; if $k_i=d$ it is zero. Consequently every effect $0\le F\le I$ satisfies
$$
0\le\operatorname{Tr}\xi_iF-\operatorname{Tr}\xi_i^KQFQ\le\epsilon_i.
\tag{98.3}
$$
This uses positive omitted mass, not commutation of $Q$ with the remaining thermal tail. Both complete nulls are retained quantitatively.

## 99. Exact common two-amplitude Schur complement

All tail inverses below act on $R\mathcal H$. Define
$$
\begin{aligned}
D_j&=RM_jR|_{R\mathcal H},& Z_j'&=RM_jQ,& \mathcal A_j&=D_j^{-1}Z_j',\\
\mathfrak S_j&=QM_jQ-(Z_j')^*D_j^{-1}Z_j',&
H_j&=\mathfrak S_j-\tfrac12I_Q,\\
P&=(D_1^{-1}+D_2^{-1})^{-1},&
J_Q&=(\mathcal A_1-\mathcal A_2)^*P(\mathcal A_1-\mathcal A_2).
\end{aligned}
$$
The maps $\mathcal A_j:Q\mathcal H\to R\mathcal H$ are tail amplitudes; they are distinct from the physical scaled angles $A_i$. Since $M_j\ge I/2$, all inverses exist. The exact identities are
$$
\begin{aligned}
H_Q&:=\bigl[Q(I+X)^{-1}Q|_Q\bigr]^{-1}-I_Q
     =H_1+H_2+J_Q,\qquad H_j,J_Q\ge0,\\
Qf(X)Q|_Q&=f(H_Q),\qquad f(x)=\frac{x}{1+x}.
\end{aligned}
\tag{99.1}
$$

Proof. For $x\in Q\mathcal H$, $y\in R\mathcal H$, completion of the square gives
$$
\langle x+y,M_j(x+y)\rangle
=\langle x,\mathfrak S_jx\rangle+
\|D_j^{1/2}(y+\mathcal A_jx)\|^2.
$$
The minimum of the sum of the two tail energies over the **same** $y$ is
$$
\langle(\mathcal A_1-\mathcal A_2)x,
P(\mathcal A_1-\mathcal A_2)x\rangle.
$$
This follows, without a commutation assumption, from
$$
D_1-D_1(D_1+D_2)^{-1}D_1
=D_1(D_1+D_2)^{-1}D_2=(D_1^{-1}+D_2^{-1})^{-1}.
$$
Thus the Schur complement of $M_1+M_2=I+X$ is $\mathfrak S_1+\mathfrak S_2+J_Q$. The block inverse formula proves the first equality in (99.1). Also $QM_j^{-1}Q\le2I_Q$ implies $\mathfrak S_j\ge I_Q/2$. Subtracting the compressed inverse from $I_Q$ proves the second equality. If $Q=I$, there is no tail and $J_Q=0$. This is an identity, not spectral-projection monotonicity.

In terms of the separate, actual resolvents,
$$
E_j=Q(I+\mathcal B_j)^{-1}Q|_Q,\qquad
H_j=\tfrac12(E_j^{-1}-I_Q),\qquad
\mathcal A_j=-R(I+\mathcal B_j)^{-1}QE_j^{-1}.
\tag{99.2}
$$
In particular the correction depends on a signed difference of resolved amplitudes, with their common tail metric.

## 100. Sharp supported-tail coefficient and full-null certificates

For any nonzero orthogonal projection $W\le R$, put
$$
\kappa_*(W)=\|W(D_1^{-1}+D_2^{-1})W|_{W\mathcal H}\|^{-1},\qquad
Y=W(\mathcal A_1-\mathcal A_2).
$$
Then
$$
P\ge\kappa_*W,\qquad
H_Q\ge L_W:=H_1+H_2+\kappa_*Y^*Y.
\tag{100.1}
$$
The coefficient $\kappa_*$ is the largest possible in the first inequality. Indeed, for every positive invertible $D$,
$$
D\ge kW\quad\Longleftrightarrow\quad
I\ge kD^{-1/2}WD^{-1/2}\quad\Longleftrightarrow\quad
k\|WD^{-1}W|_W\|\le1.
$$
The last equivalence uses equality of the nonzero spectra of the two Gram products. Apply it to $D=P$ and then congruence by $\mathcal A_1-\mathcal A_2$. In particular, $\|WD_j^{-1}W\|\le d_j^{-1}$ gives $\kappa_*\ge(d_1^{-1}+d_2^{-1})^{-1}$. Sharpness is for supported order before congruence; it is not a sharp physical transition theorem.

Set $u_i(W)=\operatorname{Tr}\xi_i^K(I_Q+L_W)^{-1}$. Inverse order, (98.3), and (99.1) give, simultaneously for both complete nulls,
$$
\begin{aligned}
\operatorname{Tr}\xi_i(I-f(X))&\le\epsilon_i+u_i(W),\\
\operatorname{Tr}\xi_i1_{\{X\ge1\}}&\ge1-2\epsilon_i-2u_i(W),\\
\operatorname{Tr}\xi_i1_{\{X\ge1\}}&\le2\epsilon_i+
2\operatorname{Tr}\xi_i^KH_Q(I_Q+H_Q)^{-1}.
\end{aligned}
\tag{100.2}
$$
For the hard bounds use the scalar inequalities $1_{\{x<1\}}\le2/(1+x)$ and $1_{\{x\ge1\}}\le2x/(1+x)$, $x\ge0$. No ordering of different spectral projections is used. These are finite inequalities with the two explicit $O(n^{-8})$ thermal errors. Multiplication by the original $w_i(B)$ and summation preserves the same tail bound because the weights sum to one.

## 101. An actual real-spin window with an exponential coefficient

Work on a deterministic physical block sequence of §86, with
$$
\frac d{n^2}\to\Delta>0,\qquad
\frac{\theta_{i,m}}{h}\to A_i,\quad
\frac{\phi_{j,m}}{h}\to B_j,\qquad h=n^{-1/2},
$$
where $A_1\ne A_2$ and $B_1<B_2<\min_i A_i$. The actual alternative gaps tend to $g_j>0$. Choose fixed $0<u<1$, set $\vartheta_m=(1-u)\phi_{1,m}+u\phi_{2,m}$ and $C=(1-u)B_1+uB_2$, and let $V_0$ consist of the first $q=\operatorname{rank}Q$ actual spin number vectors at angle $\vartheta_m$. Define
$$
V=RV_0(V_0^*RV_0)^{-1/2},\qquad W=VV^*.
\tag{101.1}
$$
This changes an auxiliary comparison window, not the physical states. Put
$$
\mu_\rho=\Delta(A_1-A_2)^2>0,\quad
r_0=\min_i\Delta(A_i-C)^2>0,\quad
\mu_j=\Delta(C-B_j)^2>0,\quad
I_\mu(\ell)=\ell\log(\ell/\mu)-\ell+\mu.
$$
If $P_i^\rho$ are the two retained null-window projections, then
$$
\|P_1^\rho P_2^\rho\|^2\le e^{-n\mu_\rho+o(n)},\qquad
\rho_n:=\|QV_0\|^2\le e^{-nr_0+o(n)}.
\tag{101.2}
$$
For fixed $\ell_j>\mu_j$, let $P_j=1_{\{K_j\le\lfloor n\ell_j\rfloor\}}$. Then
$$
\epsilon_{j,0}:=\|(I-P_j)V_0\|^2
\le e^{-nI_{\mu_j}(\ell_j)+o(n)},\qquad
\eta_j:=\|(I-P_j)W\|^2
\le\frac{(\sqrt{\epsilon_{j,0}}+\sqrt{\rho_n})^2}{1-\rho_n}.
\tag{101.3}
$$

Proof of the real-spin estimates. For clarity, the required real-spin estimate follows directly in the normalized symmetric tensor basis. Let $u=c|0\rangle+s|1\rangle$ and $v=-s|0\rangle+c|1\rangle$, where $c=\cos\vartheta$, $s=\sin\vartheta$ and $\vartheta$ is the difference between the two real one-particle orbital angles. Let $d$ be the spin degree and $M_{r\ell}$ the coefficient of the reference $r$-excitation vector in the rotated $\ell$-excitation vector. Counting the overlap $k$ of the $\ell$ rotated low slots with the $r$ reference low slots gives

$$
 M_{r\ell}=\frac{M_{r0}}{\sqrt{\binom d\ell}}
 \sum_k \binom rk\binom{d-r}{\ell-k}(-1)^{\ell-k}
                    (\tan\vartheta)^{\ell-2k},
 \qquad |M_{r0}|^2=\binom dr(\sin^2\vartheta)^r(\cos^2\vartheta)^{d-r}.
$$

The binomial coefficients in the sum add to $\binom d\ell$. If $\sqrt n\,\vartheta$ has a fixed nonzero limit, then $|\tan\vartheta|\asymp n^{-1/2}$. Thus uniformly for all $0\le r\le d$ and $\ell=O(\log n)$, the modulus of the coefficient ratio is at most $\sqrt{\binom d\ell}\,\max(|\tan\vartheta|,|\tan\vartheta|^{-1})^\ell=\exp(O((\log n)^2))$ when $d\le n^2$. The probability parameter is exactly $p_n=\sin^2\vartheta$. If $\sqrt n\vartheta\to A-B$ and $d/n^2\to\Delta$, then $d p_n/n\to\Delta(A-B)^2$. For $r=O(\log n)$ the factors $\binom dr p_n^r$ and $(1-p_n)^{-r}$ change the coherent squared coefficient by at most $\exp(O((\log n)^2))$. For the high tail, sum the uniform coefficient bound against the binomial Chernoff estimate. Since the relevant windows have logarithmic rank, passing to the operator norm only adds subexponential factors. These estimates are uniform on compact parameter neighborhoods where the nonzero limiting angle separations and price gaps stay strict. For the two null windows, use their nonzero limiting angle difference to obtain the first bound in (101.2).

The Gram matrix of the two null windows has least eigenvalue at least $1-\|P_1^\rho P_2^\rho\|$. Its union projection formula bounds $\|QV_0\|^2$ by the sum of the two individual squared overlaps divided by that eigenvalue. This proves the second bound and makes (101.1) well defined for large $n$; the nonorthogonal union is not treated as an orthogonal sum.

For the upper tail, the binomial moment is $(1-p_m+p_me^z)^d$, whose logarithm divided by $n$ tends to $\mu(e^z-1)$. Exponential Markov at $z=\log(\ell/\mu)>0$ gives rate $I_\mu(\ell)$. The polynomial bounds and the $O(\log n)$ input dimension cost only $e^{o(n)}$, proving the first bound in (101.3). Finally
$\|(I-P_j)RV_0\|\le\sqrt{\epsilon_{j,0}}+\sqrt{\rho_n}$ and
$V_0^*RV_0\ge(1-\rho_n)I$ prove its second bound.

To obtain supported order rather than just diagonal compression, suppose $M_j\ge t_0I+a_jP_j$, $t_0=1/2$, $a_j>0$. Inverse compression and inverse order imply
$$
D_j^{-1}\le RM_j^{-1}R,\qquad
WD_j^{-1}W\le v_jW,\qquad
v_j=\frac1{t_0+a_j}+\left(\frac1{t_0}-\frac1{t_0+a_j}\right)\eta_j.
\tag{101.4}
$$
The inverse-compression inequality follows from the block inverse formula; the last bound follows by inverting $t_0I+a_jP_j$. Hence $\kappa_*\ge(v_1+v_2)^{-1}$.

Assume the actual common-threshold prices satisfy
$$
\frac1n\log\frac{e^{nc_j}S_j}{\tau}\to\alpha_j,\qquad
\beta_j:=\alpha_j-g_j\ell_j>0.
$$
On $P_j$, $\mathcal B_j\ge\exp(n\beta_j+o(n))P_j$, so take $a_j=\tfrac12\exp(n\beta_j+o(n))$. Equations (101.2)–(101.4) prove the physical coefficient bound
$$
\liminf_{n\to\infty}\frac{\log\kappa_*(W)}n\ge
b:=\min\{\beta_1,\beta_2,I_{\mu_1}(\ell_1),I_{\mu_2}(\ell_2),r_0\}>0.
\tag{101.5}
$$
This is an exponential **lower bound**, not an asserted equality for the exponent. Its hypotheses are the displayed strict cutoff and price inequalities. For positive prices bounded away from zero in the small-$a$ regime, $\mu_j=O(a^2)$ and one may, for sufficiently small fixed $a$, choose $\ell_j=\alpha_j/(2g_j)>\mu_j$. No interior price point is thereby certified. The null-window overlap rate $\mu_\rho=\Theta(a^2)$ is valid after the fixed-$a$ copy limit; in an arbitrary joint limit, $na^2$ need not dominate the $O(\log^2n)$ factors. One-particle angles alone likewise do not determine the principal angles of the much longer alternative windows.

## 102. Exact obstructions, the missing signed estimate, and scope

Two real matrix examples isolate invalid shortcuts. First, on $\mathbb R^2$, let $W=|e_1\rangle\langle e_1|$ and
$$
D=t_0I+\frac w2\begin{pmatrix}1&1\\1&1\end{pmatrix},\qquad t_0,w>0.
$$
Although $WDW=(t_0+w/2)W$, the largest coefficient in $D\ge d_*W$ is exactly
$$
d_*=(\langle e_1,D^{-1}e_1\rangle)^{-1}
=\frac{t_0(t_0+w)}{t_0+w/2}\longrightarrow2t_0.
\tag{102.1}
$$
Thus an exponentially large diagonal compression need not give an exponentially large supported coefficient, even with a fixed positive baseline.

Second, take $Q=|e_2\rangle\langle e_2|$, $u_\pm=(\cos\theta,\pm\sin\theta)$, and $\mathcal B_1=w|u_+\rangle\langle u_+|$, $\mathcal B_2=w|u_-\rangle\langle u_-|$. With $c=\cos\theta$, $s_\theta=\sin\theta$, direct calculation gives
$$
\begin{aligned}
X&=\operatorname{diag}(wc^2,ws_\theta^2),&
D_1=D_2&=(1+wc^2)/2,\\
\mathcal A_1=-\mathcal A_2&=\frac{wcs_\theta}{1+wc^2},&
H_1+H_2&=\frac{ws_\theta^2}{1+wc^2},\\
J_Q&=\frac{w^2c^2s_\theta^2}{1+wc^2},& H_Q&=ws_\theta^2.
\end{aligned}
\tag{102.2}
$$
Both separate soft probes equal $ws_\theta^2/(1+w)$. If $w=e^{n\beta}$, $\theta=e^{-n\zeta/2}$ and $\beta>\zeta>0$, these tend to zero whereas the arithmetic probe $ws_\theta^2/(1+ws_\theta^2)$ tends to one. Replacing $u_-$ by $u_+$ leaves the separate probes unchanged but makes $J_Q=0$ and the arithmetic probe tend to zero. Signed amplitudes cannot be discarded.

The same opposite-sign pair also gives, for $0<r<1$ and $0<\theta\le\pi/4$, the exact smallest constant in
$$
X^r\le C_r\frac{\mathcal B_1^r+\mathcal B_2^r}{2}:
\qquad C_r=(\sin^2\theta)^{r-1}.
\tag{102.3}
$$
Indeed both sides are diagonal, with ratios $c^{2r-2}$ and $s_\theta^{2r-2}$. The reverse of the valid concavity inequality therefore loses $e^{n(1-r)\zeta+o(n)}$ for exponentially small angles; strictly positive perturbations preserve this obstruction by continuity. An angle of order $a/\sqrt n$ gives only a polynomial factor at fixed $a$. These are abstract obstructions to inferences, not physical calibrated Jacobi spectral asymptotics.

For the actual window (101.1), the unresolved quantity is precisely
$$
Y=-WR\left[(I+\mathcal B_1)^{-1}QE_1^{-1}
              -(I+\mathcal B_2)^{-1}QE_2^{-1}\right].
\tag{102.4}
$$
For example, an estimate
$$
\limsup_{n\to\infty}\frac{-\log s_{\min}(Y)^2}{n}<b
\tag{102.5}
$$
would make $\kappa_*Y^*Y$ diverge uniformly on $Q$ and give both full-null one-limits by (100.2). Here $s_{\min}$ is the infimum over unit vectors in $Q$, including zero if there is a kernel. A weaker sufficient condition is the two probe-weighted requirements $u_i(W)\to0$; it need not control every singular value. To obtain a physical interior certificate, either condition must be proved at actual prices in $E_i(\delta)<\alpha_{i1}<U_i(\delta)$, with the block/price uniformity or weighted control needed for the original averaging. Neither estimate is proved here. Separate window leakages, ranks, large $\kappa_*$, or unsigned norms do not supply it.

The original costs remain, separately,
$$
\operatorname{Tr}\sigma_j^{\otimes m}T_m\le e^{-mI-n(x+c_j)},\qquad j=1,2.
$$
Every feasible common effect consequently satisfies $\operatorname{Tr}\Omega_{m,c}T_m\le e^{-mI-nx}$ for $\Omega_{m,c}=\tfrac12\sum_je^{nc_j}\sigma_j^{\otimes m}$. The constructive common spectral test of companion §75 and the compression/converse of §§94–96 retain their original normalization. The auxiliary $Q,W$ are not claimed to be feasible tests. Any future transfer must retain all four physical offsets, the covariance, and the original weights. The inherited shell loss is order $a$, the inherited geometric notch is order $a^2$, and (93.5) leaves an order-$a$ gap near that notch; $J_Q$ has not been identified with that scalar curvature. The signed-amplitude estimate, the interior physical spectral law, equality on $U_i$, and the complete central spectral law remain open. In particular $U_i$ is not established as the sharp transition, and §96's exact sector risk gives no law on its complement.

Schur complements and parallel sums are standard algebra. The physical calibration, offsets and earlier shell/geometric results retain the attribution in §97 and companion §§36–40, 54, 58–60, 73–80, 82–85. The addition relative to those inspected sources is (100.1), its actual-window lower exponent (101.5), and the explicit remaining estimate (102.4)–(102.5). This append is prepared from `crossdomain-dec07-round19/jacobi/proof.txt` and its passed `replay-output.json`. The recorded finite replay checks the identities on genuine Jacobi prefix Gibbs/Petz Fock powers, both complete 13-level thermal spin probes, supported-order sharpness, and (102.1)–(102.3); its Schur errors are below $10^{-14}$. Its common whole-model projection has costs $0.012620170305604118$ and $0.012619776160490380$, below $0.022008576528948973$ and $0.032216649923458500$. Those finite examples do not certify the calibrated inverse chart or asymptotic exponents, and their explicitly reported finite omitted masses are not small-tail evidence. The exponent proof above is analytic.

Immutable append base: Theory `e9313f8bc8eba08440ab251a57fcb161a2955015`, `docs/develop/theory/JACOBI_KMS_ADAPTIVE_SPIN_SHELLS.md`, SHA-256 `48410e8c194fe699cc77972d30ec987402aa426f0fccdc40046a8283473eeca2`. Insert §§98–102 after §97 at its terminal append anchor, preserving the preceding text and retaining exactly one terminal anchor below this append.

Independent GPT Pro verified the finite operator identity, supported-order comparison and full thermal transfer. The explicit normalized coefficient formula above supplies the uniform spin estimate for the physical exponent.

## 追加锚（本行以下为增补区）
