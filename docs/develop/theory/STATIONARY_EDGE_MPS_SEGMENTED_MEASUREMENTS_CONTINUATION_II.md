# Stationary edge MPS and segmented measurements, continuation II

This volume continues [Continuation I](STATIONARY_EDGE_MPS_SEGMENTED_MEASUREMENTS_CONTINUATION_I.md). The original positive-real model and its physical sector weights are used throughout.

## 98. Physical witness-plane filtering above the spectral ridge

Use the original one-block experiment at contrast $h=1$, with $E=E_{\rm pair}(1)$, $p_*=e^{-ET}$ and the central physical substates $Q_\delta$ of Definition 94.1. All sectors keep their endpoint and parity weights. Let $K_p$ be the physical spectral functional of Proposition 94.3. Suppose $N=\lfloor T/7\rfloor$ and put
$$
 p_{\rm inf}=\frac{224336663936}{5635986328125},\quad
 \beta_{\rm pl}=\frac{7891499}{223466851793111},\quad
 \kappa=\sqrt{1-\beta_{\rm pl}},\quad
 d(t)=D_{\rm Bern}(t\Vert p_{\rm inf})/7,\quad
 g(t)=-(2t/7)\log\kappa .
$$

**Theorem 98.1 (Exponential overlap bound above the physical ridge).** In each sector let $C^>$ be the overlap matrix of the normalized physical eigenvectors of the two classes whose eigenvalues exceed $p_*$. With $\rho=-\log(1-\beta_{\rm pl})/203>0$,
$$
 \max_\nu\|C_\nu^>\|\le e^{-\rho T/2+O(1)},\qquad
 \sum_\nu\|C_\nu^>\|_{\rm F}^2\le e^{-\rho T+O(\log(T+1))}.
$$
The precise Schur complement of the original joint label Gram restricted to these spectral spaces, with any added common ridge $u\ge0$, is bounded below by $(1-e^{-\rho T+O(1)})(G_\delta^>+uI)$ in the appropriate class.

*Proof.* Apply the seven-edge witness-plane filter of base §19 to the original path space. Its good projection $P_+$ retains patterns with at least $tN$ informative windows. The complement $P_-$ has physical class mass at most $b_T=e^{-ND_{\rm Bern}(t\Vert p_{\rm inf})}$. The good overlap on the two physical class spans has operator norm at most $\kappa^{tN}$. To see the local cosine directly, the two witness-plane squared norm pairs $(S,V)$ are $(11/5,20/3)$ and $(3,12)$. The class lines have orthonormal coordinates proportional to $(C_\delta/\sqrt S,(1-C_\delta)/\sqrt V)$, where $C_\delta=1/3+r^2(1+\delta)^2/[6(1+2r)^2]$. Their squared cosine deficits are
$$
 \frac{SV(C_1-C_0)^2}
 {[(1-C_0)^2S+C_0^2V][(1-C_1)^2S+C_1^2V]} .
$$
The first is $\beta_{\rm pl}$ and the second is $35153041/976590160348405>\beta_{\rm pl}$. Products of the bounds hold within each good pattern, and the patterns and cut tuples are orthogonal.

Both witness vectors within each plane have the same directed-count parity. The four-loop and paired two-loop profiles contribute even counts, and in the padded two-edge backbone the one odd padding loop is fixed by the cut tuple. Each plane projection therefore commutes with parity, as do the cut tuple and pattern projections. Restricting to an actual parity mask preserves the good overlap bound. The moment sandwich $Q_\delta\preceq A_\delta^\Pi$, where $A_\delta^\Pi$ is the actual Haar parity output, gives $\operatorname{Tr}(Q_\delta P_-)\le b_T$ after summing the sectors.

The retained physical spectral projection $\Pi_\delta^>$ satisfies $p_*\Pi_\delta^>\preceq Q_\delta$. Consequently $\operatorname{Tr}(\Pi_\delta^>P_-)\le b_T/p_*$. The bad overlap factors through $P_-\Pi_\delta^>$, whose squared Hilbert–Schmidt norm is this trace. The good overlap has norm at most $\kappa^{tN}$ and squared Frobenius norm at most $r_T\kappa^{2tN}$ over all sectors, where $r_T=O(T)$ is the sum of smaller class ranks. Therefore
$$
 \max_\nu\|C_\nu^>\|\le\kappa^{tN}+b_T/p_*,\qquad
 \sum_\nu\|C_\nu^>\|_{\rm F}^2\le 2r_T\kappa^{2tN}+2(b_T/p_*)^2 .
$$
Use $t=1/29$. The base §19 entropy estimate gives $d(t)>73/1400000>E$ and the exact rational comparison $2(73/1400000-158/3110321)>\beta_{\rm pl}/[203(1-\beta_{\rm pl})]\ge\rho$ puts the bad part below the displayed exponents. The regularized cross block is $C_\nu^>$ multiplied by diagonal contractions with entries $\sqrt{\lambda/(\lambda+u)}$ on the two sides. The Schur formula now gives the stated bound for the original retained spectrum. $\square$

**Theorem 98.2 (A weighted source bound and improved exponent).** The exponent of the original Haar ridge functional, the central $K_p$ at the physical ridge, the dyadic energy of §94 and the original minimax error is at least
$$
 a_0=\sup_{0<t<p_{\rm inf}}\min\{E,d(t),(E+g(t))/2\}
 \ \ge E/2+\frac{10146213}{111733425896555500}.
$$
Using the positive remainder exponent $c$ from base Theorem 15.1 gives the stronger bound
$$
 a_{\rm opt}=\sup_{0<t<p_{\rm inf}}\min\{E,d(t),(E+c+g(t))/2\}.
$$
For the same filter and the same $c$, this strictly improves base Proposition 20.1 whenever its bound is below $E$. The original unpinched Haar bound may use the smaller accepted cosine of base §19 in $g(t)$.

*Proof.* For any positive sectorwise substates $A,C$ and complementary orthogonal projections $P_\pm$ preserving sectors, set $B_0=\operatorname{Tr}(AP_-)$, $B_1=\operatorname{Tr}(CP_-)$, and $Z=\operatorname{Tr}(AC)$. Suppose the good overlap operator between the class spans has norm at most $k$. In the eigenbases write $Y_{\pm,ab}=\langle p_a,P_\pm q_b\rangle$ and $D_{\pm,ab}=\sqrt{\lambda_a\mu_b}Y_{\pm,ab}$. The smaller ranks sum to $r_T$. Factoring through the bad projection gives $\|D_-\|_{\rm F}\le\sqrt{B_0B_1}$ and then $\|D_+\|_{\rm F}\le\sqrt{Z}+\sqrt{B_0B_1}$. Also $\|Y_+\|_{\rm F}\le\sqrt{r_T}k$. For the energy $K(Y)=\sum\lambda_a\mu_b|Y_{ab}|^2/(\lambda_a+\mu_b+p)$, the scalar inequality $\lambda\mu/(\lambda+\mu)\le\sqrt{\lambda\mu}/2$ and Cauchy–Schwarz give $K(Y_+)\le\|D_+\|_{\rm F}\|Y_+\|_{\rm F}/2$. Bessel's inequality gives $\sum\lambda_a|Y_{-,ab}|^2\le B_0$ and $\sum\mu_b|Y_{-,ab}|^2\le B_1$, so $K(Y_-)\le\sqrt{B_0B_1}/2$. Hence
$$
 K_p(A,C)\le \sqrt{r_T Z}\,k+(1+\sqrt{r_T}k)\sqrt{B_0B_1}.
$$
Taking $k=\kappa^{tN}$, $B_\delta\le b_T$ and $Z\le (79/72)^2 e^{-ET}$ gives the first bound, with the rate transfers of §§90–94. For its explicit constant let $t=9/250$. Integrating the Bernoulli relative entropy second derivative between $t$ and $p_{\rm inf}<1/2$ gives $d(t)\ge(p_{\rm inf}-t)^2/[14p_{\rm inf}(1-p_{\rm inf})]$. This rational bound exceeds $(158/3110321)/2+t\beta_{\rm pl}/14$, and $g(t)/2\ge t\beta_{\rm pl}/14$. Also $(2/49375)/2>t\beta_{\rm pl}/14$. The base §55 brackets for $E$ now prove the explicit gain.

For the stronger bound use the unpinched Haar $F(q)$ of Proposition 86.3. The base §§15 and 19 give $F(q)\le Aq+B$ and $F(q)\le Lq^2+Mq$, where $A=e^{-ET+O(\log T)}$, $B=Ae^{-cT}$, $L=(D_T/2)\kappa^{2tN}$ and $M=b_T/2$, with $D_T$ the original polynomial rank bound. Then $F(q)\le(A+M)q+\min(B,Lq^2)$. The integral of the latter minimum against $dq/q^2$ on the positive axis is $2\sqrt{BL}$. Integrate on $[e^{-ET},1]$, using the physical small-ridge rank bound below it and the bare overlap above it. The result has exponent at least $\min\{E,d(t),(E+c+g(t))/2\}$. If $t_E$ solves $d(t_E)=E$ and the old lower bound is below $E$, then at $t_E$ the increasing term $(E+c+g(t_E))/2$ is strictly below $d(t_E)$. Increasing $t$ slightly improves the minimum because $d$ is continuous. The functions intersect uniquely in $(t_E,p_{\rm inf})$. The equality criterion for the new bound to reach $E$ is still $c+g(t_E)\ge E$. $\square$

## 99. Four-edge covariance comparison for actual path counts

**Theorem 99.1 (Inflation with Fourier multiplication).** In the one-block experiment of §98, let $G_{\delta,T,\nu}$ be its original class Gram. Extend the original length-$T$ column indices by their translates through $-2,\ldots,2$ to form the enlarged length-$(T-4)$ class Gram $B_{\delta,\nu}^{\rm ext}$, using the same orientation and parity weights. For each vertex $v$ set $M_{\delta,v}$ to be the bandwidth-two coefficient multiplication by $q_{\delta,vv}^2$, acting from the original labels to the enlarged shorter labels. Then
$$
 G_{\delta,T,\nu}\preceq \binom T4\sum_{v=0}^2
     M_{\delta,v}^*B_{\delta,\nu}^{\rm ext} M_{\delta,v}+R_{\delta,T,\nu},
 \qquad
 \sum_\nu\operatorname{Tr} R_{\delta,T,\nu}
 \le 10(T+1)^9(17/25)^{T-9}
$$
for $T\ge40$. Here $R_{\delta,T,\nu}$ is the positive Gram contribution of rows with at most three loops at each vertex.

*Proof.* For any remaining count row $n$ select the smallest $v$ for which $n_{vv}\ge4$. Removing four loops there preserves the endpoints and parity, and the word and the four removed positions determine the original word. Thus with $n'=n-4e_{vv}$ the actual multiplicities obey $N_z(n)\le\binom T4 N_z(n')$. For fixed $v$ the mapping of counts is injective. The longer monomial is the shorter monomial multiplied by $q_{\delta,vv}^2$. In the Fourier coefficients, if $b_h$ denotes its $h$th coefficient, then $(M_{\delta,v}u)_l=\sum_{h=-2}^2 b_h u_{l+h}$ separately in each orientation. The longer row is exactly the multiplied shorter row times $\sqrt{N_z(n)/N_z(n')}$. This preserves all physical factors. Squaring and summing over rows gives the Gram inequality. By Parseval and $\alpha_\epsilon\le\prod_e q_e^{\epsilon_e}$ the exception trace is bounded by the probability of at most nine loop transitions. Each transition has conditional loop probability at least $8/25$, so the binomial lower tail bounds it by $\sum_{j=0}^9\binom Tj(8/25)^j(17/25)^{T-j}$, which proves the stated estimate. $\square$

**Theorem 99.2 (Shortened class comparison in a segmented supply).** Use Definition 94.1 with any fixed contrast $0<h\le1$, and designate one original block of length $L\ge5$. Let $B_\delta$ be the corresponding class Gram after reducing exactly that block's length by four and keeping the longer supply's column labels, with absent coefficients set to zero. There exists $c_h>0$ depending only on $h$ such that each original joint Gram satisfies
$$
 G\succeq c_h\operatorname{diag}(B_0,B_h)-c_h\,4(17/25)^{L-4}I.
$$
If $B=o(T)$ is the number of original blocks and $(-\log(17/25))\liminf L/T>E_{\rm pair}(h)$, then the visiting deletion error is exponentially smaller than the smallest dyadic ridge in §94.4. In that regime the Schur comparison of §97.4 applies to the actual shortened covariances.

*Proof.* Refine the existing aggregate count coordinate $n$ into the per-block counts $e$. The map from aggregate to refined rows multiplies the copy of $u[n]$ at a genuine row $e$ by $\sqrt{N_z(e)/N_z(n)}$. This is an isometry because the refined counts partition each original legal path set. The common-frame amplitude of a refined row has its original monomial and weight $3^{-B/2}\sqrt{N_z(e)}$. Use the analogous isometry on the shorter supply and its row projection $V$ onto paths visiting all three vertices in the designated block. This property is determined by that block's counts and endpoints.

For each degree-two loop monomial with exponent vector $s$, insert $2s_v$ loops at the first occurrence of $v$ in that shorter block. This injects legal shorter paths of any visiting row $e'$ into longer paths at row $e$. Coordinates and global parity are preserved. For fixed $s$ the count map is injective, and multiplying the longer coordinate by $\sqrt{N_z(e')/N_z(e)}$ defines a contraction into the visiting rows. Under this map the multiplicities cancel exactly, leaving the visiting shorter amplitude times $q^s$. The number of physical blocks and the frame and parity weights are the same.

In the loop coordinates of §96.2, $\tau=1$ and $xy=(1+\delta)^2$. The quadratics
$$
 s_0=((1+h)^2\tau^2-xy)/((1+h)^2-1),\qquad
 s_h=(xy-\tau^2)/((1+h)^2-1)
$$
are the class indicators. If $C_\delta$ is the sum of the absolute monomial coefficients of the appropriate quadratic, its linear combination of the contractions has norm at most $C_\delta$. Applying both to the joint synthesis gives the visiting comparison with $c_h=1/(C_0^2+C_h^2)$. The deletion of nonvisiting rows costs positive trace at most $4(17/25)^{L-4}$ summed over sectors and both classes. For any fixed omitted vertex, the physical stationary start avoids it with probability $2/3$, and each transition avoids it with probability at most $17/25$. Sum over vertices and classes and use Parseval and the coefficient weight bound as in Theorem 99.1. The resulting local Loewner error is at most the global trace. Under the stated margin it is $o(e^{-ET}/\bar d_T)$ since $\log\bar d_T=o(T)$. Hence it is negligible at each original dyadic ridge. Minimization over the other class yields the Schur comparison. $\square$

These estimates retain the actual weighted cross source. Establishing rate $E$ still requires an upper bound on that source. The finite replay verifies the symbolic selectors and the path insertion and deletion multiplicities.

## 追加锚（本行以下为增补区）
