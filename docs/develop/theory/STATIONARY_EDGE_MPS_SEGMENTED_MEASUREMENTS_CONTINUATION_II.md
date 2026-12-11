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

## 100. The original weighted cross-source filter

This section supplements §§98–99 by estimating the actual weighted cross source of the original witness-plane filter. The original states, true blocks, shared frame, endpoint labels, orientation masses and parity weights are retained.

**Definition 100.1 (Constants and physical cross transfers).** First use the one-block experiment at $h=1$. Put

$$
\begin{aligned}
 r&=\frac1{75},&
 a&=\frac{24}{25},&
 b&=\frac{79}{75},&
 m&=\frac a3,&
 R&=\frac ba=\frac{79}{72},&
 L&=\frac{77}{75},\\
 E&=E_{\rm pair}(1),&
 N&=\lfloor T/7\rfloor,&
 p&=p_{\rm inf}=\frac{224336663936}{5635986328125},\\
 \beta&=\beta_{\rm pl}=\frac{7891499}{223466851793111},&
 \kappa&=\sqrt{1-\beta},&
 \varepsilon&=\frac1{2880}.
\end{aligned}
$$

Define

$$
 c_\times=\frac{a-2\varepsilon}{a-\varepsilon}
          =\frac{13814}{13819},\qquad
 p_\times=c_\times p
 =\frac{3098986675611904}{77883695068359375},
$$

and, for $0<t<p_\times$,

$$
 d_\times(t)=\frac17D_{\rm Bern}(t\Vert p_\times),\qquad
 g(t)=-\frac{2t}{7}\log\kappa,
$$

where $D_{\rm Bern}(t\Vert u)=t\log(t/u)+(1-t)\log((1-t)/(1-u))$. All logarithms are natural.

For a fixed original null transition $M$ and alternative transition $N_{\rm mat}$, let

$$
 H_{ij}=\sqrt{M_{ij}(N_{\rm mat})_{ij}},\qquad
 \rho=\rho(H).
$$

An edge $(i,j)$ means $j\to i$. On a seven-edge bridge, let

$$
 I_{ij}=\langle v_{M,ij},P_{\rm inf}v_{N_{\rm mat},ij}\rangle,
 \qquad U=H^7-I,
$$

where these local bridge vectors omit the stationary factor. Here $P_{\rm inf}$ is exactly the sum of the mutually orthogonal witness-plane projections of base §19. The original cut-tuple and witness-pattern projection $P_-$ retains fewer than $tN$ informative windows, and $P_+=I-P_-$.

**Lemma 100.2 (Informative mass and local parity positivity).** For every original physical frame pair,

$$
 \sum_i I_{ij}\ge p
$$

in each column. More strongly, for every seven-edge endpoint pair and every local directed-count parity $\eta$, the corresponding transfers satisfy

$$
 I_\eta\ge0,\qquad U_\eta=H^7_\eta-I_\eta\ge0.
$$

*Proof.* Each witness plane has projection

$$
 P_{\rm plane}=\frac{uu^*}{S}+\frac{vv^*}{V},
$$

where $u,v$ are nonnegative and disjointly supported, and $S=\|u\|^2$, $V=\|v\|^2$. Its matrix entries are therefore nonnegative. The two squared norm pairs are

$$
 (S,V)=\left(\frac{11}{5},\frac{20}{3}\right),\qquad (S,V)=(3,12).
$$

For a three-edge backbone, its cross contribution is

$$
 L^4\prod_{\text{backbone edges }e}H_e
 \left[\frac{C_0C_1}{S}
       +\frac{(1-C_0)(1-C_1)}{V}\right],
$$

with the original closure constants

$$
 C_\delta=\frac13+
 \frac{r^2(1+\delta)^2}{6(1+2r)^2}.
$$

A padded two-edge backbone has the same bracket and its original padding factor $H_{vv}$. For both norm pairs, $C_0,C_1>S/(S+V)$. Writing $x=S/(S+V)$ gives the identity

$$
 \frac{C_0C_1}{S}+\frac{(1-C_0)(1-C_1)}{V}
 =\frac1{S+V}
  +\left(\frac1S+\frac1V\right)(C_0-x)(C_1-x)
 \ge\frac1{S+V}.
$$

Every $H_e\ge m$, and every physical diagonal $H_{vv}\ge1/3$. Summing the two backbone choices and the three padding choices over the original endpoints yields exactly the base §19 column bound

$$
 \sum_i I_{ij}
 \ge L^4\left[\frac{90}{133}m^3+\frac{2}{15}m^2\right]
 =p.
$$

To prove positivity of the complementary transfer within each parity cell, enumerate the $3^8=6561$ seven-edge vertex words, retaining their endpoints and all nine directed-count parities. There are $36$ witness planes, and no endpoint/local-parity cell contains two planes. The complete distribution of cells containing a plane is

| Total words in cell | Words in plane support | $(S,V)$ | Number of cells | $\mathbf1^*P_{\rm plane}\mathbf1$ |
| --- | --- | --- | --- | --- |
| $21$ | $14$ | $(11/5,20/3)$ | $6$ | $522/55$ |
| $23$ | $14$ | $(11/5,20/3)$ | $12$ | $522/55$ |
| $19$ | $6$ | $(3,12)$ | $12$ | $6$ |
| $15$ | $6$ | $(3,12)$ | $6$ | $6$ |

These counts can be reconstructed from the actual profile-average vectors. Each plane has three four-loop profiles and three paired two-loop profiles. On a three-edge backbone, the four-loop profile multiplicities are $(5,1,1)$ and the paired-profile multiplicities are $(3,3,1)$. The vector $u$ uses one copy of each four-loop profile average, while $v$ uses twice each paired-profile average. Consequently

$$
 S=\frac15+1+1=\frac{11}{5},\qquad
 V=4\left(\frac13+\frac13+1\right)=\frac{20}{3}.
$$

For a padded backbone, one odd padding loop is fixed; after removing it, the same six even-loop profiles each have multiplicity one. Thus $S=3$ and $V=12$. In both cases $\sum u=3$, $\sum v=6$, and

$$
 \mathbf1^*P_{\rm plane}\mathbf1
 =\frac9S+\frac{36}{V}
 =\begin{cases}
 522/55,&\text{three-edge backbone},\\
 6,&\text{padded backbone}.
 \end{cases}
$$

All profiles of a plane have the same local directed-count parity. Every physical word amplitude, without its stationary factor, lies between $m^{7/2}$ and $(b/3)^{7/2}$. Entrywise positivity of the plane projection therefore gives

$$
 I_\eta\le (b/3)^7\mathbf1^*P_{\rm plane}\mathbf1,
 \qquad
 H^7_\eta\ge(\#\text{ cell words})m^7.
$$

Hence, in every cell containing a plane,

$$
 \frac{I_\eta}{H^7_\eta}
 \le
 \max\left\{\frac{522}{55\cdot21},\frac6{15}\right\}R^7
 =\frac{556913360598611}{643631001108480}<1.
$$

In cells without a plane, $I_\eta=0$. This proves $U_\eta\ge0$ in every local parity cell. The calculation uses the actual positive witness planes; it does not assume positivity of cross expectations for a general projection. $\square$

**Lemma 100.3 (Perron weighting and the actual bad-pattern source).** Let $A_H^\Pi,C_H^\Pi$ be the original Haar outputs with the genuine parity instrument, and let $Q_0,Q_1$ be the central physical substates of Definition 94.1. Then

$$
 \operatorname{Tr}(A_H^\Pi P_-C_H^\Pi P_-)
 \le c_\times^{-2}e^{-ET}
          e^{-2ND_{\rm Bern}(t\Vert p_\times)}.
 \tag{100.1}
$$

The same estimate holds for the unpinched Haar pair. In particular, with the original central synthesis maps,

$$
 Z_-:=\|W_0^*P_-W_1\|_{\rm F}^2
 =\operatorname{Tr}(Q_0P_-Q_1P_-)
 \le c_\times^{-2}e^{-ET}
          e^{-2ND_{\rm Bern}(t\Vert p_\times)}.
 \tag{100.2}
$$

*Proof.* Write

$$
 H=S-D,\qquad S=\frac{M+N_{\rm mat}}2.
$$

The matrix $S$ is doubly stochastic, with every entry at least $a/3$, and

$$
 D_{ij}
 =\frac{(M_{ij}-(N_{\rm mat})_{ij})^2}
        {2(\sqrt{M_{ij}}+\sqrt{(N_{\rm mat})_{ij}})^2}
 \le\frac{(M_{ij}-(N_{\rm mat})_{ij})^2}{8m}.
$$

The orthogonal symmetric-traceless and antisymmetric parts in the original two-dimensional frame chart give $\|M-N_{\rm mat}\|_{\rm F}^2\le5r^2$. Thus every column sum of $D$ is at most

$$
 \frac{5r^2}{8m}=\frac1{2880}=\varepsilon.
$$

The column sums of $H$ lie in $[1-\varepsilon,1]$, so Collatz–Wielandt gives

$$
 1-\varepsilon\le\rho\le1.
$$

Choose a positive left Perron vector $w$, normalized by $\max_iw_i=1$, so $H^{\mathsf T}w=\rho w$. Put $\omega=\operatorname{osc}(w)=1-\min_iw_i$. Since $S$ has the common entry $a/3$, $S^{\mathsf T}$ contracts oscillation by $1-a$. Every coordinate of $D^{\mathsf T}w$ belongs to $[0,\varepsilon]$. Therefore

$$
 \rho\omega
 =\operatorname{osc}(H^{\mathsf T}w)
 \le(1-a)\omega+\varepsilon,
$$

and hence

$$
 \omega\le\frac{\varepsilon}{a-\varepsilon},
 \qquad
 \min_iw_i\ge1-\frac{\varepsilon}{a-\varepsilon}=c_\times.
 \tag{100.3}
$$

Define the seven-edge Doob transforms

$$
 \widetilde I_{ij}
   =\frac{w_iI_{ij}}{\rho^7w_j},
 \qquad
 \widetilde U_{ij}
   =\frac{w_iU_{ij}}{\rho^7w_j}.
$$

Their sum is column stochastic. Both matrices, and all their local parity-resolved pieces, are nonnegative by Lemma 100.2. Moreover,

$$
 \sum_i\widetilde I_{ij}
 \ge \frac{c_\times p}{\rho^7}\ge p_\times.
 \tag{100.4}
$$

For $0<\xi<1$, the transformed window moment $\widetilde U+\xi\widetilde I$ has column sums at most $1-p_\times+p_\times\xi$. The remaining zero to six edges use the same Perron vector, through the one-edge transform $w_iH_{ij}/(\rho w_j)$.

When the transformed products are returned to the original amplitudes, the telescoping boundary ratio costs at most $c_\times^{-1}$, and the total transfer factor is $\rho^T$. The stationary initial mass is still exactly $1/3$; its sum is $(1/3)\sum_j1=1$. The Chernoff bound for fewer than $tN$ informative windows therefore gives, for every original frame pair,

$$
\begin{aligned}
 \sum_z\langle v_{M,z},P_-v_{N_{\rm mat},z}\rangle
 &\le c_\times^{-1}\rho^T
       \inf_{0<\xi<1}
       \xi^{-tN}(1-p_\times+p_\times\xi)^N\\
 &=c_\times^{-1}\rho^T
       e^{-ND_{\rm Bern}(t\Vert p_\times)}.
\end{aligned}
\tag{100.5}
$$

Here the global path vectors include their original stationary factors.

Expand the cut tuples, witness patterns and shared parity memory. Every endpoint/global-parity cross amplitude in this expansion is nonnegative: its factors are the nonnegative $I_\eta,U_\eta$ and positive remainder transitions. Their squared sum is consequently bounded by the square of their total in (100.5). Since

$$
 \rho^{2T}\le e^{-ET}
$$

for every null/alternative frame pair, integration against the independent original Haar priors proves (100.1). Both null orientations retain their original masses inside this integration; they have not been made orthogonal physical sectors. Omitting the parity memory gives the unpinched estimate.

Finally, $Q_0\preceq A_H^\Pi$, $Q_1\preceq C_H^\Pi$, and $P_-$ commutes with the genuine parity instrument. Two successive trace monotonicities give

$$
\begin{aligned}
 \operatorname{Tr}(Q_0P_-Q_1P_-)
 &\le\operatorname{Tr}(A_H^\Pi P_-Q_1P_-)\\
 &\le\operatorname{Tr}(A_H^\Pi P_-C_H^\Pi P_-).
\end{aligned}
$$

The first comparison pairs $A_H^\Pi-Q_0$ with the positive operator $P_-Q_1P_-$; the second pairs $C_H^\Pi-Q_1$ with $P_-A_H^\Pi P_-$. No commutation of $Q_\delta$ with $P_-$ is required. This proves (100.2) with all physical sector masses included. $\square$

**Theorem 100.4 (Two guaranteed weighted-source exponent bounds).** The original Haar ridge functional, central $K_p$ at $p=e^{-ET}$, dyadic energy of §94 and original minimax error have exponent at least

$$
 a_{\rm basic}
 =\sup_{0<t<p_\times}
   \min\left\{E,\frac{E+g(t)}2,\frac E2+d_\times(t)\right\}.
 \tag{100.6}
$$

Retaining the accepted positive remainder exponent $c$ of base Theorem 15.1 gives the stronger guarantee

$$
 a_{\rm cross}
 =\sup_{0<t<p_\times}
   \min\left\{E,\frac{E+c+g(t)}2,\frac E2+d_\times(t)\right\}.
 \tag{100.7}
$$

*Proof.* For each physical pair being estimated, use its original sectorwise class eigenbases, with eigenvalues $\lambda_a,\mu_b$ including their physical masses. Set

$$
 Y_{\pm,ab}=\langle a_a,P_\pm b_b\rangle,\qquad
 D_{\pm,ab}=\sqrt{\lambda_a\mu_b}\,Y_{\pm,ab},
 \qquad D=D_++D_-.
$$

Throughout this proof the denominators are the original ones:

$$
\begin{aligned}
 K_p(Y)&=\sum_{a,b}
  \frac{\lambda_a\mu_b|Y_{ab}|^2}{\lambda_a+\mu_b+p},
 & K(Y)&=K_0(Y),\\
 F_Y(q)&=\sum_{a,b}
  \frac{\lambda_a\mu_bq^2|Y_{ab}|^2}
       {(\lambda_a+\mu_b+q)^2}.
\end{aligned}
\tag{100.8}
$$

The sums include the original sectors, and zero eigenvalues contribute zero. The split does not replace these bases by eigenbases of compressed operators.

Let $r_T$ be the sum of the smaller sector ranks and $k=\kappa^{tN}$. The physical good-angle bound and contraction of $P_-$ give

$$
 \|Y_+\|_{\rm F}\le\sqrt{r_T}\,k,\qquad
 \|Y_-\|_{\rm F}\le\sqrt{r_T}.
$$

The scalar inequality $\lambda\mu/(\lambda+\mu)\le\sqrt{\lambda\mu}/2$ and Cauchy–Schwarz yield

$$
 K_p(Y_+)\le\frac{\sqrt{r_T}\,k}{2}\|D_+\|_{\rm F},
 \qquad
 K_p(Y_-)\le\frac{\sqrt{r_T}}2\|D_-\|_{\rm F}.
 \tag{100.9}
$$

The bare overlap bound gives $\|D\|_{\rm F}^2\le R^2e^{-ET}$, while Lemma 100.3 gives $\|D_-\|_{\rm F}^2\le Z_-$. Thus

$$
 \|D_+\|_{\rm F}\le Re^{-ET/2}+\sqrt{Z_-}.
$$

Apply the triangle inequality in the weighted $K_p$ seminorm, followed by $K_p(Y_++Y_-)\le2K_p(Y_+)+2K_p(Y_-)$. Since $r_T$ is polynomial and $N=T/7+O(1)$, the resulting exponents are $(E+g(t))/2$ and $E/2+d_\times(t)$. The accepted rate transfers of §§90–94, with the benchmark cap $E$, prove (100.6).

For the stronger estimate, use the original unpinched Haar floor $F(q)$. Base Theorem 15.1 supplies

$$
 F(q)\le A_Tq^2+B_T,\qquad
 A_T=e^{-ET+O(\log(T+1))},\qquad B_T=A_Te^{-cT}.
 \tag{100.10}
$$

Let $F_\pm(q)=F_{Y_\pm}(q)$ in the same original eigenbases and with the same denominators (100.8). Then

$$
 F_-(q)\le Z_-,
 \qquad
 F_+(q)\le2F(q)+2F_-(q)
          \le2A_Tq^2+2(B_T+Z_-).
$$

The simultaneous good-angle estimate is

$$
 F_+(q)\le L_Tq^2,\qquad L_T=\frac{r_Tk^2}{4}.
$$

Combining them gives

$$
 F_+(q)\le2A_Tq^2+
             \min\{2(B_T+Z_-),L_Tq^2\}.
 \tag{100.11}
$$

For positive $C,L$,

$$
 \int_0^\infty\min\{C,Lq^2\}\frac{dq}{q^2}=2\sqrt{CL}.
$$

Integrating (100.11) on $[0,1]$ and bounding the integral above one by $\|D_+\|_{\rm F}^2$ therefore yields

$$
\begin{aligned}
 K(Y_+)
 &=\int_0^\infty F_+(q)\frac{dq}{q^2}\\
 &\le2A_T+2\sqrt{2L_T(B_T+Z_-)}
       +\|D_+\|_{\rm F}^2\\
 &\le2A_T+2\sqrt{2L_T(B_T+Z_-)}
       +O\!\left(e^{-ET+O(\log(T+1))}\right).
\end{aligned}
\tag{100.12}
$$

The possible exponents in this good contribution are

$$
 E,\qquad \frac{E+c+g(t)}2,\qquad
 \frac{E+g(t)}2+d_\times(t).
$$

The separate bad contribution in (100.9) has exponent $E/2+d_\times(t)$, which is no larger than the third exponent above. Using $K\le2K(Y_+)+2K(Y_-)$ and the same rate transfers proves exactly (100.7). In particular, the bad weighted-source exponent is $E/2+d_\times(t)$ rather than the former unweighted tail exponent. $\square$

**Corollary 100.5 (Explicit gain and comparison for the same witness cosine).** At $h=1$,

$$
 a_{\rm basic}\ge\frac E2+\eta_{\rm new},\qquad
 \eta_{\rm new}=\frac{1989}{50000}\frac{\beta_{\rm pl}}{14}
              =1.00342\ldots\times10^{-10}.
 \tag{100.13}
$$

This exceeds the previous explicit gain $9.08073\ldots\times10^{-11}$. For the same witness-plane cosine and the same accepted $c$, (100.7) strictly improves the optimized bound of Theorem 98.2 whenever that bound is below $E$.

*Proof.* Take $t=1989/50000$. Exact rational arithmetic gives $0<t<p_\times<1/2$ and

$$
 \frac{(p_\times-t)^2}{14p_\times(1-p_\times)}
 >\frac{t\beta_{\rm pl}}{14}.
 \tag{100.14}
$$

Integrating the Bernoulli entropy second derivative gives

$$
 d_\times(t)\ge
 \frac{(p_\times-t)^2}{14p_\times(1-p_\times)}
 >\frac{t\beta_{\rm pl}}{14}.
$$

Also,

$$
 \frac{g(t)}2
 =-\frac{t}{14}\log(1-\beta_{\rm pl})
 \ge\frac{t\beta_{\rm pl}}{14}.
$$

The original bracket

$$
 E_{\min}=\frac2{49375}\le E\le\frac{158}{3110321}
$$

satisfies $E_{\min}/2>t\beta_{\rm pl}/14$. Substitution in (100.6) proves (100.13). The exact comparison with the old gain is

$$
 \frac{t\beta_{\rm pl}}{14}
 >\frac{10146213}{111733425896555500};
$$

the decimal values are not used to establish strictness.

For the optimized comparison, put

$$
 d(t)=\frac17D_{\rm Bern}(t\Vert p),\qquad
 \Delta_\times=\frac{p-p_\times}{7(1-p)}.
$$

For $0\le t\le p_\times$,

$$
\begin{aligned}
 d(t)-d_\times(t)
 &=\frac17\left[
 t\log\frac{p_\times}{p}
 +(1-t)\log\frac{1-p_\times}{1-p}\right]\\
 &\le\Delta_\times.
\end{aligned}
\tag{100.15}
$$

The first logarithmic term is nonpositive; the second is bounded using $\log(1+x)\le x$. Exact arithmetic gives

$$
 \Delta_\times<E_{\min}/2,\qquad
 d(p_\times)\le\Delta_\times<E_{\min}/2.
$$

Suppose the old optimized value for this same cosine and $c$ is below $E$. Its unique crossing $t_{\rm old}$ satisfies

$$
 d(t_{\rm old})
 =\frac{E+c+g(t_{\rm old})}{2}\ge E/2.
$$

Since $d$ decreases and $d(p_\times)<E/2$, one has $t_{\rm old}<p_\times$. At that crossing,

$$
 \frac E2+d_\times(t_{\rm old})
 \ge d(t_{\rm old})+\frac E2-\Delta_\times
 >d(t_{\rm old}).
$$

Thus the new decreasing term lies strictly above the common increasing term there. Increasing $t$ slightly strictly improves the new minimum, provided the old value is below its cap $E$.

There is a unique $t_\times\in(0,p_\times)$ with $d_\times(t_\times)=E/2$. Consequently the lower bound (100.7) reaches $E$ if and only if

$$
 c+g(t_\times)\ge E.
 \tag{100.16}
$$

Equivalently, a sufficient threshold $t$ must satisfy both $d_\times(t)\ge E/2$ and $c+g(t)\ge E$.

This comparison uses the same witness-plane filter on both sides. A potentially smaller accepted intersection-projector cosine from base §19 cannot replace the plane cosine here without proving the corresponding positive local and parity-resolved cross transfers. The safe combined result is the maximum of the previously accepted bounds and the new witness-plane bound. $\square$

**Theorem 100.6 (Original segmented supplies at fixed contrast).** Fix $0<h\le1$, independently of $T$. Let the original deterministic supply have $B$ true stationary blocks of positive lengths $\ell_b$, with

$$
 T=\sum_b\ell_b,\qquad
 N=\sum_b\lfloor\ell_b/7\rfloor,\qquad B=o(T).
$$

Under each hypothesis one original frame is shared across all true blocks. Set $E=E_{\rm pair}(h)$ and let $\kappa_{\rm plane}(h)$ be the actual witness-plane cosine. The same $\varepsilon,c_\times,p_\times$ work, and the bad-pattern cross amplitude for every original frame pair obeys

$$
 \sum_z\langle v_{M,z},P_-v_{N_{\rm mat},z}\rangle
 \le c_\times^{-B}\rho^T
       e^{-ND_{\rm Bern}(t\Vert p_\times)}.
 \tag{100.17}
$$

The corresponding squared source, including the parity output and central substates, is bounded by

$$
 Z_-\le c_\times^{-2B}e^{-ET}
               e^{-2ND_{\rm Bern}(t\Vert p_\times)}.
 \tag{100.18}
$$

With

$$
 g_h(t)=-\frac{2t}{7}\log\kappa_{\rm plane}(h),
$$

the two guaranteed exponent bounds are

$$
\begin{aligned}
 a_{{\rm basic},h}
 &=\sup_{0<t<p_\times}
   \min\left\{E,\frac{E+g_h(t)}2,\frac E2+d_\times(t)\right\},\\
 a_{{\rm cross},h}
 &=\sup_{0<t<p_\times}
   \min\left\{E,\frac{E+c_h+g_h(t)}2,\frac E2+d_\times(t)\right\},
\end{aligned}
\tag{100.19}
$$

where $c_h$ is the accepted fixed-$h$ remainder exponent of base Theorem 15.1.

*Proof.* Across every original orientation and angle, the same orthogonal decomposition of the frame restrictions gives

$$
 \max\|M-N_{\rm mat}\|_{\rm F}^2
 =r^2(4+h^2)\le5r^2.
$$

Thus the deficit estimate and Perron bound (100.3) remain valid with the same constants. The local path counts, witness supports and exact projector entry sums are unchanged. The original closure constants satisfy $C_\delta\ge1/3$, which remains above $S/(S+V)$ for both norm pairs, so the informative column lower bound $p$ is unchanged. The diagonal padding bound $H_{vv}\ge1/3$ also remains valid.

Apply the transformed window moment separately inside each true block. Each block retains exactly its own stationary factor $1/3$ and its own endpoint sum. Returning from the transform costs at most $c_\times^{-1}$ per true block. Products over the shared fixed frame pair give (100.17), with total factor $\rho^T$. The original shared parity memory combines the block parities; nonnegativity from Lemma 100.2 still bounds the sum of squared endpoint/parity amplitudes by the square of their total. Integration and the same trace monotonicities prove (100.18).

No new stationary preparation is inserted at an internal window cut. All endpoint labels, orientation masses and parity weights are the original ones. The relevant rank satisfies

$$
 r_T\le9^B\binom{T+8}{8},\qquad
 \log r_T=o(T),
$$

and

$$
 N=T/7+O(B),\qquad \log c_\times^{-2B}=o(T).
$$

The accepted Haar remainder estimate has $A_T=e^{-ET+O_h(B+\log(T+1))}$ and $B_T=A_Te^{-c_hT}$. Repeating Theorem 100.4 therefore proves (100.19).

The source estimate applies to every specified $B=o(T)$ supply; it requires no designated block of length proportional to $T$. The designated-block margin in Theorem 99.2 remains a separate hypothesis when that shortened-covariance comparison is invoked. No uniform conclusion is asserted when $h$ tends to zero with $T$. $\square$

**Theorem 100.7 (Literal common-floor bound).** For the original unpinched physical floor, any fixed $0<h\le1$, every finite original segmented supply, every $0<t<p_\times$ and every common $q>0$,

$$
 F(q)\le
 \frac{r_T}{2}q^2\kappa_{\rm plane}(h)^{2tN}
 +2c_\times^{-2B}
       \exp\!\left[-ET-2ND_{\rm Bern}(t\Vert p_\times)\right],
 \qquad
 r_T\le9^B\binom{T+8}{8}.
 \tag{100.20}
$$

This holds for arbitrary independent original Borel frame priors, including singular, atomic and supply-dependent priors. For each specified $B=o(T)$ sequence and fixed $s\ge0$,

$$
 F(e^{-sT})
 \le\exp\!\left[
 -T\min\{2s+g_h(t),E+2d_\times(t)\}+o(T)\right].
 \tag{100.21}
$$

In particular, the target upper rate $E+s$ follows at any fixed $s$ for which some $0<t<p_\times$ satisfies

$$
 s+g_h(t)\ge E,\qquad 2d_\times(t)\ge s.
 \tag{100.22}
$$

The original cumulative weight satisfies $W(q)\le4F(q)$.

*Proof.* Keep the original eigenbases and the literal common denominator $\lambda+\mu+q$ in (100.8). The good-angle estimate and $\lambda\mu/(\lambda+\mu+q)^2\le1/4$ give

$$
 F_+(q)\le\frac{r_Tq^2}{4}
                \kappa_{\rm plane}(h)^{2tN}.
$$

The floor factor is at most one on the bad cross source, so $F_-(q)\le Z_-$. The weighted triangle inequality squared gives

$$
 F(q)\le2F_+(q)+2F_-(q).
$$

Substituting (100.18) proves the exact constants in (100.20). Every local positivity, cross-transfer and angle estimate holds before prior integration, uniformly for each original frame pair. Thus the proof permits arbitrary independent Borel priors and retains their actual physical masses.

Now use $N=T/7+O(B)$ and the subexponential rank and Perron prefactors to obtain (100.21). The two terms have rate at least $E+s$ precisely under the sufficient inequalities (100.22). Finally, on $\lambda+\mu\le q$, the floor multiplier $q^2/(\lambda+\mu+q)^2$ is at least $1/4$, proving $W(q)\le4F(q)$. $\square$

**Remark 100.8 (Remaining rate gaps and replay evidence).** The source estimates (100.2) and (100.18), the two energy bounds (100.6)–(100.7), and the literal floor bound (100.20) are additional admissible bounds. They are to be maximized with the previously accepted bounds.

The numerical condition (100.16) has not been verified for the unknown accepted $c$; at fixed $h$ the corresponding comparison with $c_h$ is likewise unproved. Thus these estimates do not establish the full rate $E$ for the original minimax problem, and they do not establish a slower subsequence.

For the literal floor, (100.22) supplies a sufficient range of fixed scales. It does not prove that this range joins all scales already controlled by the accepted remainder estimate. Base Theorem 15.1 retains its original hypotheses and conclusions: arbitrary independent priors have the linear small-floor bound, Haar alternative priors have the quadratic bound, and for both Haar priors the exact rate $E+2s$ is already known on

$$
 0\le s\le s_0(h)=\min\{E/3,c_h/2\}.
$$

No new comparison closing every remaining positive small-$s$ scale is supplied here. At $s=0$, the bare overlap bound already gives rate $E$ for $F(1)$, although the first term of this particular filter estimate has only rate $g_h(t)$. That limitation of the displayed filter bound does not remove the accepted boundary estimate.

The bandwidth-two multiplication operators of §99 still require control in the actual shortened-covariance seminorm. Ordinary Euclidean bounds on their coefficients or operator norms do not prove that missing covariance bound. The present weighted-source estimate preserves the original experiment and introduces neither Fourier diagonalization nor an extra preparation or full-count measurement.

The derivation and separate audit are dated 10 December 2026 at Theory pin `364c86a4a837c3310f64ba1da35d90b0bdace64f`. The [exact replay](../mps-weighted-cross-source-100/replay.py) checks every local endpoint/parity cell and the rational transfer, entropy and gain comparisons. The [independent replay](../mps-weighted-cross-source-100/independent-replay.py) reconstructs the actual profile-average vectors over all $6561$ vertex words, verifies all $36$ planes and their exact projector entry sums, and obtains the universal complementary-transfer ratio $556913360598611/643631001108480<1$. The recorded audit reports a successful exact replay and independently verifies the weighted-source and integration arguments. These are mathematical and finite exact-arithmetic checks; they do not constitute Lean/kernel verification or official acceptance.

## 追加锚（本行以下为增补区）

## 101. Informative layers improve the optimized physical energy bound

Keep the fixed contrast $0<h\le1$, true segmented supply, original priors, and witness planes of §100. Use the original eigenvalues $\lambda_a,\mu_b$ and normalized eigenvectors $a_a,b_b$ sector by sector, with all endpoint and parity masses included. Put $x_{ab}=\lambda_a+\mu_b$, $Y_{ab}=\langle a_a,b_b\rangle$, and

$$
F(q)=\sum_{ab}\frac{\lambda_a\mu_b|Y_{ab}|^2q^2}{(x_{ab}+q)^2},
\qquad K_u=\sum_{ab}\frac{\lambda_a\mu_b|Y_{ab}|^2}{x_{ab}+u}.
$$

Terms with zero eigenvalue product contribute zero. Set $N=\sum_b\lfloor\ell_b/7\rfloor$, $J=N+1$, $p=p_\times$, $E=E_{\rm pair}(h)$, and $\kappa=\kappa_{\rm plane}(h)$ as in §100. Use $r_T$ for the sum, over sectors, of the smaller class rank. This is bounded by $9^B\binom{T+8}{8}$ as in Theorem 100.6. The finite estimates below permit every supply of true stationary blocks and arbitrary independent Borel frame priors.

**Theorem 101.1 (Physical layer capacities and joint energy).** Put $I_p(v)=D_{\rm Bern}(v\Vert p)$ for $0\le v<p$ and $I_p(v)=0$ for $p\le v\le1$. With $C_m=c_\times^{-2B}e^{-ET-2NI_p(m/N)}$ and $L_m=r_T\kappa^{2m}/4$, the original pair obeys

$$
F(q)\le J\sum_{m=0}^{N}\min\{C_m,L_m q^2\},
\qquad
K_u\le \tfrac12 J^{3/2}\sqrt{r_T}\, c_\times^{-B}e^{-ET/2}(1-p+p\kappa)^N
\tag{101.1}
$$

for $q>0$ and $u\ge0$. For $N=0$ use $NI_p(m/N)=0$. The estimates also hold on the genuine parity output and the central substates of Definition 94.1 with the corresponding original sectors and spectra.

*Proof.* At the seven-edge cuts inside the true blocks let $P_m$ be the orthogonal projection onto the union of all cut tuples and actual witness-plane patterns with exactly $m$ informative windows. The residual edges remain part of their true blocks. The projections are real, sum to the identity, and preserve endpoints and global directed-count parity by Lemma 100.2. In the original class eigenbases define $Y_{m,ab}=\langle a_a,P_m b_b\rangle$ and $Z_m=\sum_{ab}\lambda_a\mu_b|Y_{m,ab}|^2$. The physical local class lines have cosine at most $\kappa$ in each informative plane, and complementary overlaps have operator norm at most one. Tensoring over a fixed pattern and cut tuple and using their orthogonality gives $\|Y_m\|_{\rm op}\le\kappa^m$. The actual class supports, including the supports of the central substates, are contained in the corresponding physical class spans. Thus $\|Y_m\|_{\rm HS}^2\le r_T\kappa^{2m}$ with the sum over the original sectors.

For a fixed pair of frames let $a_{m,z,\epsilon}=\langle v_{0,z,\epsilon},P_m v_{h,z,\epsilon}\rangle$ be the actual cross amplitude for endpoint tuple $z$ and, when present, genuine parity mask $\epsilon$. The local factors in Lemma 100.2 show $a_{m,z,\epsilon}\ge0$. The same one-window Perron comparison as (100.17), before its Chernoff optimization, gives

$$
\sum_{m,z,\epsilon}\xi^m a_{m,z,\epsilon}
\le c_\times^{-B}\rho^T(1-p+p\xi)^N,\qquad 0\le\xi\le1,
$$

where $\rho$ is the Perron value of the fixed pair's Hellinger matrix. Indeed the transformed $U+\xi I$ moment has column sum at most $1-p+p\xi$ on each window and each true block retains its own stationary preparation. Optimize $\xi^{-m}(1-p+p\xi)^N$ to bound the single layer, with the limit at $\xi=0$ when $m=0$. Squaring the sum of nonnegative amplitudes bounds the sum of their squares. Integrating against the original independent priors, using $\rho^{2T}\le e^{-ET}$, yields $Z_m\le C_m$. The same pre-integration argument with $\xi=\kappa$ yields

$$
\sum_m \kappa^{2m} Z_m\le c_\times^{-2B}e^{-ET}(1-p+p\kappa)^{2N}.
$$

For central substates apply the two termwise trace comparisons of Lemma 100.3 to each projection.

The layer contribution in the original floor denominator is at most $Z_m$, and it is at most $L_mq^2$ by $\lambda_a\mu_b/(x_{ab}+q)^2\le1/4$. Apply Cauchy–Schwarz to $Y=\sum_mY_m$ in this weighted norm for the first bound of (101.1). In the energy norm use $\lambda_a\mu_b/(x_{ab}+u)\le\sqrt{\lambda_a\mu_b}/2$ and Cauchy–Schwarz over $(a,b)$ to bound the squared energy norm of $Y_m$ by $\frac12\sqrt{r_T}\,\kappa^m\sqrt{Z_m}$. Cauchy–Schwarz over the $J$ layers, followed by the joint moment bound, gives the second part of (101.1). $\square$

**Theorem 101.2 (Strict improvement over the optimized cutoff).** For every specified $B=o(T)$ true segmented sequence, (101.1) gives a guaranteed energy exponent $\min\{E,E/2+\chi_h\}$, where

$$
\chi_h=-\tfrac17\log(1-p+p\kappa).
$$

For the original unpinched pair with the accepted small-floor bound $F(q)\le A_Tq+A_Te^{-cT}$ on $[e^{-ET},1]$, where $A_T=\exp(-ET+o(T))$, the guaranteed exponent is

$$
\min\{E,E/2+\Gamma_h(c)\},
\qquad
\Gamma_h(c)=\min_{0\le v\le p}\left\{\tfrac{v}{7}(-\log\kappa)+
\max\left\{\tfrac c2,\tfrac{D_{\rm Bern}(v\Vert p)}7\right\}\right\}.
\tag{101.2}
$$

This improves the corresponding optimized cutoff in Theorem 100.6 strictly whenever its exponent is below $E$, using the same $\kappa$ and the same $c$. For Haar priors the exponent transfers to the original minimax risk through the physical collective effect of base Proposition 20.1. The bound with $c=0$ applies directly to the genuine parity and central energies of Definition 94.1, and the Haar comparison of Corollary 94.5 transfers the capped rate to the corresponding dyadic energy.

*Proof.* Along such a sequence $N=T/7+O(B)$ and $B+\log J+\log r_T=o(T)$, which gives the first assertion. For the remainder bound write $b_T=A_Te^{-cT}$ and $Z=\operatorname{Tr}(AC)$ for the unpinched source overlap. For $q\in[e^{-ET},1]$, combine the two bounds with $\min\{b_T,\sum u_m\}\le\sum \min\{b_T,u_m\}$ to get

$$
F(q)\le A_Tq+\sum_m\min\{b_T,JC_m,JL_mq^2\}.
$$

Integrate $F(q)\,dq/q^2$ over the positive half-line to obtain $K_0$. Use $F(q)\le r_Tq^2/4$ below $e^{-ET}$ and $F(q)\le Z$ above one. Since $\int_0^\infty\min(C,Lq^2)\,dq/q^2=2\sqrt{CL}$, the result is

$$
K_0\le r_T e^{-ET}/4+ETA_T+Z+2\sum_m\sqrt{JL_m\min\{b_T,JC_m\}}.
$$

The accepted Haar quadratic small-floor bound also allows $A_T$ in place of $ETA_T$. The original source gives $Z\le e^{-ET+O(B)}$. Taking exponents of the $O(T)$ terms gives (101.2), since the grid $m/N$ becomes dense and the expression beyond $p$ has its minimum at $p$.

For strict comparison put $L(v)=v(-\log\kappa)/7$ and $d(v)=D_{\rm Bern}(v\Vert p)/7$. The previous improvement above $E/2$ before capping is $\max_{0\le v\le p}\min\{c/2+L(v),d(v)\}$. When its capped value is below $E$, the graphs cross at a unique $v_o\in(0,p)$ with common value $A$. This follows from $d(0)\ge p/7>E/2$ using the bounds of §100, and $c/2<E/2$. For $v<v_o$ the expression in (101.2) exceeds $A$ because $d(v)>A$. At $v=v_o$ it equals $A+L(v_o)>A$. For $v>v_o$ it exceeds $A$ by $c/2+L(v)>A$. Compactness gives the strict improvement. For $c=0$, minimizing $L(v)+d(v)$ gives $\chi_h$, attained at $p\kappa/(1-p+p\kappa)$.

For the measurement conclusion apply the real supported square-root effect of base Proposition 20.1 to the actual Haar full mixtures. Its equal-prior error is bounded by $4K_0$, and the Haar Loewner comparison multiplies the worst conditional error by at most $C_h(T+1)$. Corollary 94.5 compares these physical energies with the central and dyadic energies at the stated capped exponent. $\square$

At $h=1$ the rational bound $\chi_1\ge p\beta_{\rm pl}/14$ strictly exceeds the optimized basic cutoff improvement above $E/2$. Here $\kappa^2=1-\beta_{\rm pl}$ as in §100. For an exact upper bound on the old improvement split at $v_0=39783/1000000$. On $v\le v_0$, bound $L(v)\le v_0\beta_{\rm pl}/[14(1-\beta_{\rm pl})]$. On $v\ge v_0$, bound $d(v)\le(p-v_0)^2/[14v_0(1-v_0)]$ using the second derivative of Bernoulli relative entropy on $[v_0,p]$. Both bounds are at most $14949881177/148977895934408000000$, which is strictly smaller than $p\beta_{\rm pl}/14$. [Exact replay](../mps-informative-layers-101/replay.py)

The comparison advances the bound for the same original model at each fixed contrast. Its full-rate criterion is $\Gamma_h(c_h)\ge E/2$. The missing small-$s$ floor estimate remains open.

## 追加锚（本行以下为增补区）

## 102. Simultaneous interpolation of the original witness layers

Use the physical stationary blocks, actual endpoint sectors, original independent frame priors, and when present the genuine parity sectors of §101. Keep $N$, $E$, $p=p_\times$, $\kappa=\kappa_{\rm plane}(h)$, $c_\times$, and $r_T$ as there. In each sector the eigenvalues $\lambda_a,\mu_b$ and overlaps $Y_{ab}$ are those of the actual pair. Set $C=c_\times^{-2B}e^{-ET}$.

**Theorem 102.1 (Energy without a layer-count factor and a variable floor bound).** For every finite true block supply, every $u\ge0$, and every $q>0$,

$$
K_u\le\frac{\sqrt{r_T C}}2(1-p+p\kappa)^N,\qquad
F(q)\le\frac{q\sqrt{r_T C}}8(1-p+p\kappa)^N.
\tag{102.1}
$$

For every $0<t<1$ a further finite floor bound is

$$
F(q)\le 4^{t-1} t^{2t}(1-t)^{2(1-t)}
q^{2(1-t)}r_T^{1-t}C^t(1-p+p\kappa^{1/t-1})^{2Nt}.
\tag{102.2}
$$

The same bounds apply to the genuine parity outputs and the central substates of Definition 94.1. Formula (102.1) removes the factor $(N+1)^{3/2}$ from the energy bound in (101.1).

*Proof.* Write $P_m$ for the orthogonal physical layer with $m$ informative windows, and $U,V$ for the isometries taking class coordinates to the two actual supported eigenbases in the block sum of the original sectors. Set $Y_m=U^\ast P_mV$. For any vectors in the two class spans, their $P_m$ components lie in the tensor-product span of the respective class lines within each actual witness pattern and cut tuple. Each informative plane costs a cosine at most $\kappa$, independent of the frame by Lemma 100.2. All other factors cost at most one. The refined pattern and cut subspaces are orthogonal and retained under genuine parity restriction. Central supports are contained in the same class spans. Consequently for complex scalars $a_m$ with $|a_m|\le\kappa^{-m}$ and arbitrary eigenbasis coordinates $x,y$,

$$
\left|\left\langle x,\sum_m a_mY_m y\right\rangle\right|
\le\sum_m\|P_m Ux\|\|P_m Vy\|\le\|x\|\|y\|.
\tag{102.3}
$$

At the opposite spectral weights, for any $0\le\xi\le1$ and arbitrary phases $\phi_m$, put $S_\xi=\sum_m \xi^m e^{i\phi_m}P_m$. The actual fixed-frame endpoint and parity amplitudes of each $P_m$ are nonnegative by Lemma 100.2. Thus the absolute value of the amplitude of $S_\xi$ is bounded by the corresponding weighted sum without phases. The unoptimized physical Perron estimate used in §101 bounds the sum of those weighted amplitudes by $c_\times^{-B}\rho^T(1-p+p\xi)^N$. The sum of their squares is at most the square of this sum. Integrating against the original independent priors and using $\rho^{2T}\le e^{-ET}$ gives

$$
\|\Lambda^{1/2}U^\ast S_\xi V\mathsf M^{1/2}\|_{\rm HS}
\le\sqrt C(1-p+p\xi)^N,
\tag{102.4}
$$

where $\Lambda,\mathsf M$ are the diagonal original eigenvalue matrices. For central outputs apply twice the positive trace comparisons of the substates with their corresponding full Haar parity states to $\operatorname{Tr}(A S_\xi C_{\rm state}S_\xi^\ast)$. Each variable is traced against a positive operator.

Consider the analytic matrix on the unit strip

$$
X(z)=\Lambda^{z/2}\left(\sum_m\kappa^{(z/t-1)m}Y_m\right)\mathsf M^{z/2}.
$$

Only positive supported eigenvalues appear. The left boundary operator norm is at most one by (102.3). The right boundary Hilbert–Schmidt norm is at most $\sqrt C(1-p+p\kappa^{1/t-1})^N$ by (102.4). Imaginary spectral powers are unitary. The finite-dimensional Schatten interpolation inequality from the three-lines lemma gives

$$
\|X(t)\|_{2/t}^2\le C^t(1-p+p\kappa^{1/t-1})^{2Nt}.
$$

The rank of $X(t)$ is at most $r_T$, so the squared Hilbert–Schmidt norm is at most $r_T^{1-t}$ times the right side. At $t=1/2$, termwise $\lambda\mu/(\lambda+\mu+u)\le\sqrt{\lambda\mu}/2$ gives the first bound of (102.1). The inequality $q(\lambda+\mu)/(\lambda+\mu+q)^2\le1/4$ gives the second. For any $0<t<1$ use $\lambda\mu\le(\lambda+\mu)^2/4$ and optimize the scalar function $v^{2-2t}/(1+v)^2$ at $v=(1-t)/t$. This bounds each floor term's scalar factor by $4^{t-1}q^{2-2t}t^{2t}(1-t)^{2(1-t)}(\lambda\mu)^t$, giving (102.2). Empty support contributes zero throughout. $\square$

On every specified true supply with $B=o(T)$ at fixed contrast and $q=e^{-sT}$, (102.2) gives the lower bound

$$
\sup_{0<t<1}\left[tE+2(1-t)s-\frac{2t}{7}\log(1-p+p\kappa^{1/t-1})\right]
$$

on the exponential decay rate of the actual floor. The physical denominator and opposite-class eigenbasis remain those of the original experiment. The complete small-$s$ rate remains open.

**Theorem 102.2 (Strict gain from the two physical witness geometries).** Retain the two original plane types of Lemma 100.2. Their geometry pairs are $(S_1,V_1)=(11/5,20/3)$ and $(S_2,V_2)=(3,12)$. With $r=1/75$, $L=77/75$, $m=8/25$, and $C_\delta=1/3+r^2(1+\delta)^2/(6L^2)$, put

$$
\begin{aligned}
\beta_i&=\frac{S_iV_i(C_h-C_0)^2}
 {((1-C_0)^2S_i+C_0^2V_i)((1-C_h)^2S_i+C_h^2V_i)},\qquad
k_i=\sqrt{1-\beta_i},\\
p_1&=c_\times L^4(90/133)m^3,\qquad p_2=c_\times L^4(2/15)m^2,\qquad
p_0=1-p_1-p_2,\qquad f(t)=p_0+p_1k_1^t+p_2k_2^t .
\end{aligned}
$$

Here $p_1+p_2=p_\times$ and $0<k_2<k_1=\kappa<1$ for every fixed $0<h\le1$. The estimates (102.1) and (102.2) hold with their moment factors replaced respectively by $f(1)^N$ and $f(1/t-1)^{2Nt}$. At fixed contrast on $B=o(T)$ supplies, the energy exponent improvement above $E/2$ is at least $-\log f(1)/7$, subject to the same cap $E$.

If the unpinched pair obeys the accepted remainder bound $F(q)\le A_Tq+A_Te^{-cT}$ on $[e^{-ET},1]$ with $A_T=e^{-ET+o(T)}$, then the capped energy rate is at least $\min\{E,E/2+\Gamma_{2,h}(c)\}$, where

$$
\Gamma_{2,h}(c)=\frac17\max_{0\le\eta\le1}
 \left[\eta(7c/2)-(1-\eta)\log f\!\left(\frac1{1-\eta}\right)\right].
\tag{102.5}
$$

The term at $\eta=1$ is defined by its limit. This strictly improves the corresponding capped rate of §101 whenever that rate is below $E$.

*Proof.* Separate the physical informative transfer of Lemma 100.2 into two transfers $I_1,I_2$ and the same complementary transfer $U$. The proof of that lemma gives untransformed column lower masses $L^4(90/133)m^3$ and $L^4(2/15)m^2$. The first uses two three-edge backbones for each of three terminal vertices, with $1/(S_1+V_1)=15/133$. The second uses the two unequal final vertices with three padding choices and the loop bound $H_{vv}\ge1/3$, with $1/(S_2+V_2)=1/15$. All transfers are nonnegative in the same actual endpoint and parity cells. The Perron transform of §100 gives transformed column masses at least $p_i$ in $I_i$, so the joint attenuated moment per column is bounded by $p_0+p_1\xi_1+p_2\xi_2$ for $0\le\xi_i\le1$.

Refine the witness projection to layers indexed by the counts $j_1,j_2$ of the two types. The original angle of each projected span is bounded by $k_1^{j_1}k_2^{j_2}$ from its physical tensor factors. The proof of Theorem 102.1 applies with these layer weights and the two-variable moment at $\xi_i=k_i^t$. For the strict ordering, set $x_i=S_i/V_i$, so $x_1=33/100$ and $x_2=1/4$. Apart from the common squared difference, the deficit is $x/[(Ax+B)(Cx+D)]$, with $A=(1-C_0)^2$, $B=C_0^2$, $C=(1-C_h)^2$, $D=C_h^2$. The value at $x_2$ minus that at $x_1$ has sign $(x_1-x_2)(AC x_1 x_2-BD)$. Since $C_\delta<167/500$ and $(167/333)^4<33/400=x_1x_2$, it is positive.

For the remainder estimate put $\alpha_i=-\log k_i$, $z_j=(\alpha_1 j_1+\alpha_2 j_2)/N$ and $\mathcal I(z)=\sup_{s\ge0}[-sz-\log f(s)]$. The two-variable moment gives weighted squared cross-source norm at most $C e^{-2N\mathcal I(z_j)}$ on the $(j_1,j_2)$ layer, by Markov's inequality on nonnegative original amplitudes before squaring and integrating the priors. For the floor norm the other bound on the squared layer norm is $(r_T/4)e^{-2Nz_j}q^2$ by the angle estimate. The triangle inequality followed by Cauchy–Schwarz bounds the original $F(q)$ by a sum of these minima times the layer count $(N+1)(N+2)/2$. Combining this envelope with the accepted remainder as in Theorem 101.2 bounds the remainder term in the floor integral by a sum of layer minima with the additional cap $A_Te^{-cT}$. Integrating each by $\int_0^\infty\min(U,Vq^2)dq/q^2=2\sqrt{UV}$ yields the improvement
$\frac17\inf_{z\ge0}[z+\max(7c/2,\mathcal I(z))]$. The pieces outside $[e^{-ET},1]$ have exponent at least $E$ by the original rank and source bounds. The number of layers has subexponential growth.

For $\alpha_0=0$, elementary exponential tilting gives $\mathcal I(z)=\min_{v:\,\alpha\cdot v\le z}D(v\Vert p)$ on the three-point probability simplex. For $z$ below the mean use $v_i\propto p_i e^{-s\alpha_i}$, and at or above the mean use $v=p$. The zero endpoint follows as $s\to\infty$. Thus the infimum is the minimum of $\alpha\cdot v+\max(7c/2,D(v\Vert p))$. Express the maximum as $\max_{0\le\eta\le1}[\eta(7c/2)+(1-\eta)D(v\Vert p)]$. Convex minimax followed by Gibbs minimization gives (102.5).

The old expression of §101 has the same dual formula with $f_{\rm old}(t)=p_0+(p_1+p_2)k_1^t$. For every $t>0$, $f(t)<f_{\rm old}(t)$. When the old capped rate is below $E$, $7c/2<7E/2<p_\times<-\log p_0$ using the estimates of §100. The old primal minimum strictly exceeds $7c/2$, since a positive score adds a positive term and score zero has entropy cost $-\log p_0$. Hence its maximizing $\eta$ is below one. Evaluate the new formula at that same $\eta$ for a strict improvement. The Haar minimax and genuine parity transfers of §101 apply to the original energies here. $\square$

At unit contrast the rational cosine deficits are $\beta_1=7891499/223466851793111$ and $\beta_2=35153041/976590160348405$. The improvement in the basic moment gain is at least $p_2(\beta_2-\beta_1)/14>0$. The full small-$s$ rate remains open.

## 追加锚（本行以下为增补区）

## 103. Perron pressure of the actual marked witness transfer

Use the original contrast $0<h\le1$, true stationary blocks, endpoint and parity conventions, and physical two-type witness constants of §102. Write $E=E_{\rm pair}(h)$ and, for an actual physical frame pair, let $H_{ij}=\sqrt{M_{ij}N_{ij}}$. Split $H^7=U+I_1+I_2$ into the complementary transfer and the transfers of the two original witness types. Define

$$
J_a=U+k_1^a I_1+k_2^a I_2,\qquad
\Theta_h(a)=\max_{\text{physical frame pairs}}\rho(J_a),\qquad
\Psi_h(a)=-\frac27\log\Theta_h(a),\qquad a\ge0 .
$$

The frame maximum ranges over the original two $O(2)$ frames, and $\rho$ is the Perron root of the three-by-three transfer. The weights omit the stationary factor inside a window as in Definition 100.1. In particular $\Psi_h(0)=E$.

**Theorem 103.1 (Physical marked pressure and a strict explicit improvement).** Set

$$
D_h=\frac{77}{75}-\frac{(2+h)^2}{16\cdot75^2},
\qquad
f_+(a)=1-p_1(1-k_1^a)-D_h p_2(1-k_2^a).
$$

For every fixed $a>0$,

$$
\Psi_h(a)\ge E-\frac27\log f_+(a)>E-\frac27\log f(a)
$$

where $f$ is the moment from Theorem 102.2. For every specified $B=o(T)$ true supply the original floor satisfies

$$
\liminf_T -T^{-1}\log F(e^{-sT})
\ge \sup_{0<t<1}
\bigl[2(1-t)s+t\Psi_h(1/t-1)\bigr].
\tag{103.1}
$$

The estimate applies to independent Borel frame priors, and to the genuine parity and central substates with their actual sector masses.

*Proof.* In the type-2 contribution of Lemma 100.2 each fixed two-edge backbone has three padding choices. Their exact factors sum to $\sum_v H_{vv}$. The diagonal vectors $d_v=M_{vv}$ and $e_v=N_{vv}$ have common sum $77/75$. They lie on the two diagonal cosine orbits of radii $r/3$ and $r(1+h)/3$ in the three coordinates, with $r=1/75$. The three cosine squares sum to $3/2$, so $\sum_v(d_v-e_v)^2\le r^2(2+h)^2/6$. Both diagonal vectors have entries at least $1/3$. Consequently

$$
\frac{77}{75}-\sum_v H_{vv}
=\frac12\sum_v(\sqrt{d_v}-\sqrt{e_v})^2
\le \frac38\sum_v(d_v-e_v)^2
\le \frac{r^2(2+h)^2}{16}.
$$

This replaces the old padding sum lower bound $1$ by $D_h>1$. All the other type-2 column estimates of Lemma 100.2 remain valid. After the same Perron transform by the positive vector of $H$, the transformed marked column masses are therefore at least $p_1,D_h p_2$ for the two types. The sum with the unmarked contribution is column stochastic after division by $\rho(H)^7$. Weighting the types by $k_i^a$ gives $\rho(J_a)\le\rho(H)^7 f_+(a)$. Maximizing over the same physical frames gives the asserted comparison since $\max\rho(H)^7=e^{-7E/2}$ and $f_+(a)<f(a)$.

To keep the true block supply, expand its seven-edge windows and the at most six residual edges in each block. The nonnegative weighted sum of physical cross amplitudes uses the transfer $J_a$ in each window and $H$ on remaining edges. It retains the original stationary factor once per true block. Summing endpoints and parity gives the full positive transfer contraction. For fixed $a$, $J_a\ge \min_i k_i^a H^7$ entrywise by local positivity, so its Perron eigenvector has uniformly bounded coordinate ratio over the compact physical frame pairs. Thus the total amplitude is bounded by $\exp(O_{h,a}(B))\,\Theta_h(a)^{T/7}$. Here the total residual length is $O(B)$ and the Perron roots of $J_a$ are bounded below for fixed $a$. Arbitrary complex phases on the physical layers can only reduce the absolute value, by the local parity positivity of Lemma 100.2.

Squaring, summing sectors and integrating the original independent priors bounds the weighted cross-source squared Hilbert–Schmidt norm by $\exp(-T\Psi_h(a)+O_{h,a}(B))$. The same positive trace comparisons as in Theorem 102.1 apply to the central substates as well. Interpolate as in that theorem with layer angles $k_1^{j_1}k_2^{j_2}$ and parameter $a=1/t-1$. This yields

$$
F(q)\le 4^{t-1}t^{2t}(1-t)^{2-2t}
q^{2-2t}r_T^{1-t}\exp[-tT\Psi_h(1/t-1)+O_{h,t}(B)].
\tag{103.2}
$$

All multipliers here use the original eigenvalues and the original denominator. The bound $r_T\le9^B\binom{T+8}{8}$ is subexponential on the stated supplies. Taking $q=e^{-sT}$ proves (103.1). $\square$

**Theorem 103.2 (Strict improvement for the original collective test).** Suppose the unpinched original pair has the accepted remainder
$F(q)\le A_T q^m+A_T e^{-cT}$ on $[e^{-ET},1]$, with $m=1$ or $2$, $A_T=e^{-ET+o(T)}$ and $c>0$. Then the original energy exponent and the real supported grouped square-root test have guaranteed exponent at least

$$
\min\left\{E,\ \sup_{a\ge1}\frac{(a-1)(E+c)+\Psi_h(a)}{2a}\right\}.
\tag{103.3}
$$

Inserting the explicit pressure bound gives the rate $\min\{E,E/2+\Gamma_{+,h}(c)\}$ with

$$
\Gamma_{+,h}(c)=\sup_{a\ge1}\left[\frac{(1-1/a)c}{2}-\frac{\log f_+(a)}{7a}\right].
$$

This explicit rate strictly improves the corresponding §102 rate whenever that rate is below $E$.

*Proof.* Fix $a>1$ and set $t=1/(a+1)$. Then (103.2) gives $F(q)\le L_Tq^\gamma$ with $\gamma=2a/(a+1)>1$ and $L_T=\exp[-T\Psi_h(a)/(a+1)+o(T)]$. On the accepted remainder interval, combine the estimates as

$$
F(q)\le A_Tq^m+\min\{A_Te^{-cT},L_Tq^\gamma\}.
$$

The floor integral $\int_0^\infty F(q)\,dq/q^2$ is precisely $K_0$, by integration termwise at its original denominators. The first term contributes with exponent $E$. Below the interval use the original rank bound and above it use the original source overlap, so those pieces have exponent at least $E$. The scalar identity
$\int_0^\infty\min\{b,Lq^\gamma\}\,dq/q^2=\gamma b^{1-1/\gamma}L^{1/\gamma}/(\gamma-1)$
gives the exponent in (103.3), first for $a>1$ and then for $a=1$ by continuity. The original real grouped square-root effect has average error at most $4K_0$, and the Haar Loewner comparison from §101 has subexponential cost for worst conditional error on these supplies.

The previous dual expression (102.5) is the displayed formula for $\Gamma_{+,h}$ with $f$ in place of $f_+$. If its capped rate is below $E$ then $c<E$, and $-\log p_0>7E/2>7c/2$ by the pair bound and constants of §102. Its primal minimizer has value strictly greater than $7c/2$ before division by seven. At score zero the entropy cost is $-\log p_0$, and every positive score adds a strictly positive term. Thus the old dual optimum is attained at finite $a$, since its limit at infinity is $c/2$. Evaluation at this same $a$ gives a strict gain from $f_+(a)<f(a)$. $\square$

The full small-$s$ floor rate $E+s$ remains open.

## 追加锚（本行以下为增补区）


## 104. A square-root floor modulus and an attained finite unknown-frame guarantee

This section extends §103 at Theory commit `97bd0770435d32a2fafa72a84ced8481cf59fb66`. Keep the original real physical family, fixed contrast $0<h\le1$, positive-integer true block lengths $(\ell_b)_{b=1}^B$, total length $T$, and one frame shared throughout each original supply. Every endpoint sector retains its stationary factor $3^{-B}$; none is normalized. The new general perturbation estimate below keeps the literal denominator $\lambda+\mu+q$. Its finite implementation gives an actual real binary effect with worst conditional error below $0.003758467$ at $h=1$ and true supply $(150000,150000)$. It does not settle the remaining asymptotic small-$s$ floor bound.

### 104.1. A direct amplitude modulus for the original floor

Let $U_i,V_i$, $i=0,1$, be Hilbert–Schmidt synthesis operators from two fixed label spaces into the same physical space, preserving the original sector direct sum. Set

$$
A_i=U_iU_i^\ast,\quad C_i=V_iV_i^\ast,\quad
J_i=U_i^\ast U_i,\quad H_i=V_i^\ast V_i,\quad D_i=U_i^\ast V_i,
\qquad \mathcal L_iX=J_iX+XH_i+qX.
$$

There is no full-column-rank assumption. For the actual spectral floor of $(A_i,C_i)$,

$$
\sqrt{F_i(q)}=q\|\mathcal L_i^{-1}D_i\|_{\rm HS}.
\tag{104.1}
$$

Indeed in singular bases the entries of $D_i$ are $\sqrt{\lambda_a\mu_b}\langle a_a,b_b\rangle$, and $\mathcal L_i^{-1}$ divides them by the original $\lambda_a+\mu_b+q$; zero singular modes contribute zero.

**Theorem 104.1 (Square-root floor perturbation).** For $q>0$, put

$$
\varepsilon_U=\|U_1-U_0\|_{\rm HS},\qquad
\varepsilon_V=\|V_1-V_0\|_{\rm HS},\qquad
M=\max_{i=0,1}\{\|U_i\|_{\rm op}^2,\|V_i\|_{\rm op}^2\}.
$$

If $M=0$, both floors vanish. Otherwise

$$
\left|\sqrt{F_1(q)}-\sqrt{F_0(q)}\right|
\le\sqrt q\left[\frac54+\frac12\log(1+M/q)\right]
(\varepsilon_U+\varepsilon_V).
\tag{104.2}
$$

*Proof.* Interpolate $U,V$ linearly; their squared operator norms remain at most $M$. Suppress the interpolation parameter and put $X=\mathcal L^{-1}(U^\ast V)$. The exact formula

$$
X=\int_0^\infty e^{-Js}U^\ast V e^{-Hs}e^{-qs}\,ds
$$

and operator Cauchy–Schwarz imply $\|X\|_{\rm op}\le1/2$, since $\int_0^\infty Je^{-(2J+q)s}\,ds=J/(2J+q)\le I/2$, and likewise for $H$. In singular bases, $q^2\lambda/(\lambda+\mu+q)^2\le q/4$ and its counterpart with $\mu$ give, for compatible $Y,Z$,

$$
q\|\mathcal L^{-1}(U^\ast Y)\|_{\rm HS}\le\frac{\sqrt q}2\|Y\|_{\rm HS},\qquad
q\|\mathcal L^{-1}(ZV)\|_{\rm HS}\le\frac{\sqrt q}2\|Z\|_{\rm HS}.
\tag{104.3}
$$

Writing $A=UU^\ast$, $C=VV^\ast$, the semigroup formula also gives the ordered, noncommutative factorizations

$$
UX=B_UV,\quad XV^\ast=U^\ast B_V,\qquad
B_U=\int_0^\infty Ae^{-As}e^{-Cs}e^{-qs}\,ds,\quad
B_V=\int_0^\infty e^{-As}e^{-Cs}Ce^{-qs}\,ds.
$$

The bound $\|Ae^{-As}\|\le\min(M,1/s)$, and the analogous bound for $C$, show

$$
\|B_U\|,\|B_V\|\le b:=1+\log(1+M/q).
$$

For clarity, integrate $M$ to $1/M$; on the remaining interval use $e^{-qs}\le(1+qs)^{-1}$ and $\int_{1/M}^\infty ds/[s(1+qs)]=\log(1+M/q)$. No $A,C$ factors are commuted.

Differentiation gives all six terms

$$
\mathcal L\dot X=\dot U^\ast V+U^\ast\dot V
-\dot U^\ast UX-U^\ast\dot UX-X\dot V^\ast V-XV^\ast\dot V.
$$

For each of $\|\dot U\|_{\rm HS},\|\dot V\|_{\rm HS}$, (104.3), the factorizations, and $\|X\|\le1/2$ give coefficients $1/2,b/2,1/4$, respectively. Thus

$$
q\|\dot X\|_{\rm HS}\le\sqrt q(3/4+b/2)
(\|\dot U\|_{\rm HS}+\|\dot V\|_{\rm HS}).
$$

Integrate and apply the reverse triangle inequality in (104.1). Infinite prior label spaces follow by finite-rank approximation of the Hilbert–Schmidt syntheses; $q>0$ keeps the Sylvester inverse bounded. $\square$

For the weighted physical Fourier syntheses of §85 against the same arbitrary independent Borel priors, the squared synthesis errors are precisely the squared amplitude tails. At $q=e^{-sT}$ with fixed $s\ge0$, (104.2) therefore gives

$$
\sqrt{F_{\rm original}(q)}
\le\sqrt{F_{\rm Fourier}(q)}+
\sqrt q\,O(1+sT)(\varepsilon_U+\varepsilon_V)
\tag{104.4}
$$

whenever $M$ stays bounded. In particular this holds if the squared amplitude error is $e^{-ET+o(T)}$: the original trace-one syntheses imply $M\le(1+\max(\varepsilon_U,\varepsilon_V))^2$. A retained floor bound $e^{-(E+s)T+o(T)}$ at that same fixed $s$ then transfers to the original floor. A lower bound with exponent $E+s-\delta$, $\delta>0$, also transfers if the amplitude correction is exponentially smaller. These are conditional transfers, not proofs of the retained floor estimate. For positive Haar Fourier deletion the trace error is already the squared tail, so no improvement over that special case of §83 is claimed; §84's analytic quadrature bounds also retain their own scope.

### 104.2. Positive physical meshes on the same amplitude label space

Use full physical Haar priors. Take odd $N=2n+1$ and angles $t_j=\pi j/N$ on each original orientation circle. Each null sample has weight $1/(2N)$; for $h<1$ the same is true on each alternative circle, while at $h=1$ the merged alternative circle has weight $1/N$. Let $I_nv(t)$ interpolate the actual path vector with frequencies $-n,\ldots,n$ in $e^{2it}$.

**Lemma 104.2 (Positive mesh coupling).** In every original endpoint sector,

$$
\int_0^\pi(I_nv)(I_nv)^\ast\,\frac{dt}{\pi}
=\frac1N\sum_{j=0}^{N-1}v(t_j)v(t_j)^\ast.
\tag{104.5}
$$

Thus interpolation on the original Haar label space synthesizes exactly the positive mesh mixture. Both it and the original mixture have trace one, so $M\le1$ in (104.2). With $\delta=0,h$ and $\kappa_\delta=r^2(1+\delta)^2\sinh(2)^2/(2a)$ from §85, the squared coupling error, and the squared pointwise interpolation error on either circle, obey

$$
\varepsilon_\delta^2\le\tau_\delta:=
\frac{16\exp\{\kappa_\delta Ty^2-4(n+1)y\}}
{(1-e^{-2y})^2},\qquad 0<y\le1.
\tag{104.6}
$$

*Proof.* Discrete Parseval proves (104.5), since a product of degree-$n$ polynomials has no nonzero frequency divisible by $N$. For the vector including all original endpoint sectors on a fixed circle, §85 gives $\|\widehat v_k\|\le\exp(\kappa_\delta Ty^2/2-2|k|y)$. Interpolation aliases frequency $k$ to its residue in $[-n,n]$. Therefore $\|v-I_nv\|\le2\sum_{|k|>n}\|\widehat v_k\|$. Summing the geometric tails and squaring gives (104.6), uniformly pointwise and hence after integrating with the original orientation weights. The true stationary factors remain inside the vectors; there is no $9^B$ loss. $\square$

The mesh designs an approximant or a fixed effect; it does not resample the unknown frame in the experiment. Nor does (104.5) identify class spectra with Fourier coefficients. The two-circle interactions and all endpoint masses remain. Linear $n/T$ with suitable positive slack gives squared error $e^{-ET+o(T)}$ uniformly over legal segmentations, but a uniform retained-mesh floor estimate is still needed for an asymptotic conclusion.

### 104.3. An exact residual certificate without an eigenvalue cutoff

Write $J_0,J_1,D$ for the positive mesh's true sector Grams, and $\mathcal L_qX=J_0X+XJ_1+qX$. Norms below include all sectors.

**Proposition 104.3 (Two-sided original-continuum certificate).** For any finite trial matrix $X$, set

$$
a_q=q\|X\|_{\rm HS},\quad r_q=\|D-\mathcal L_qX\|_{\rm HS},\quad
e_q=\sqrt q\left[\frac54+\frac12\log(1+1/q)\right]
(\varepsilon_0+\varepsilon_1).
$$

Then the original full-Haar floor satisfies

$$
(a_q-r_q-e_q)_+^2\le F_H(q)\le(a_q+r_q+e_q)^2.
\tag{104.7}
$$

If approximate Gram entries have absolute errors $d_0,d_1,d_D$ and the sector label dimensions are $m_0,m_1$, put $d=m_0d_0+m_1d_1$ and $r_{\rm mid}=\|\widetilde D-\widetilde J_0X-X\widetilde J_1-qX\|_{\rm HS}$. Its true residual satisfies

$$
r_q^2\le3\bigl[r_{\rm mid}^2+d^2\|X\|_{\rm HS}^2+m_0m_1d_D^2\bigr].
\tag{104.8}
$$

*Proof.* Positivity of the true Grams gives $q\|\mathcal L_q^{-1}\|_{\rm HS\to HS}\le1$. Thus the exact mesh square-root floor differs from $a_q$ by at most $r_q$; apply (104.2) and (104.5). For (104.8), the two Gram perturbations contribute at most $d\|X\|_{\rm HS}$ and the cross perturbation at most $\sqrt{m_0m_1}d_D$. Square the sum of these and the midpoint residual using Cauchy–Schwarz. $\square$

In particular the floor residual in (104.7) is not divided by $q$. The inverse retains suppression from either class's large eigenvalue. No full Gram inverse, one-sided support estimate, or discarded small eigenmode is used. Rounded entry matrices need not be positive: only the true Grams are used for positivity. Once a floating trial is frozen as a dyadic matrix, (104.8) is rational arithmetic.

The exact physical Gram kernel used in the certificate is

$$
\langle v_z(M),v_z(N)\rangle
=3^{-B}\prod_{b=1}^B\bigl(H^{\ell_b}\bigr)_{i_bj_b},
\qquad H_{ij}=\sqrt{M_{ij}N_{ij}}.
\tag{104.9}
$$

For completeness, the implemented physical chart has $r=1/75$, $C=P+rQ$ as in the base model, and

$$
M_{\delta,\sigma;ij}(u)=C_{ij}+\sigma(1-\delta)B_{ij}
+(1+\delta)(r/3)\cos\bigl(u+2\pi(i+j)/3\bigr),
$$

where $B_{ii}=0$, $B_{ij}=r\sqrt3/6$ if $i-j=1\pmod3$ and its negative otherwise. Here $u=2t$ is the doubled physical angle, not a new complex-phase preparation. The code encloses each entry of $H$ at 120 dyadic bits and computes downward-rounded powers. If the base entry widths are at most $w$ ulps, every entry of $H^\ell$ has error at most $3\ell w+3(\ell-1)$ ulps: true $H$ is row substochastic by Cauchy–Schwarz, and each rounded $3\times3$ multiplication adds at most three ulps in row norm. This estimate propagates through binary powering and then through the original ordered block product in (104.9). The factor $3^{-B}$ and mesh label weights are enclosed as well.

Sines and cosines use degree-100 Taylor enclosures with checked remainder, $\pi$ uses Machin's alternating arctangent series, and square roots use integer square root. Rational exponential series certify $\sinh2<363/100$, used in (104.6) with $a=24/25$; at $q=2^{-m}$, $\log(1+1/q)\le7(m+1)/10$. For the floor, if $t=q^2\|X\|_{\rm HS}^2$ and $z\ge(r_q+e_q)^2$, Young's inequality gives rational bounds $\max(0,(1-\eta)t-(1/\eta-1)z)$ and $(1+\eta)t+(1+1/\eta)z$, with $\eta=1/10000$. Thus every asserted final inequality has an exact rational certificate.

### 104.4. The same real effect controls every unknown frame

Let $A_N,C_N$ be the two real positive mesh mixtures. Decide the null with

$$
P_N=(A_N+C_N)^{-1/2}A_N(A_N+C_N)^{-1/2}
\tag{104.10}
$$

on their support and complete by $I/2$ off it. This is an actual real binary effect on the original physical Hilbert space. Write $K_N$ for its mesh pair's energy at ridge zero. The variational identity of §86 gives, for $p>0$ and any trial $X$,

$$
K_N\le V_p(X)+\|D-\mathcal L_pX\|_{\rm HS}^2/p+R_Np/4,
\qquad V_p(X)=2\operatorname{Re}\langle D,X\rangle-\langle X,\mathcal L_pX\rangle,
\tag{104.11}
$$

where $R_N$ is the sum of the smaller sector ranks; at $h=1$, $R_N\le9^BN$. Indeed completing the square bounds the ridge-$p$ energy by the first two terms, and termwise $K_0-K_p\le R_Np/4$. This energy certificate is used for the measurement, not to replace the denominator-sensitive floor certificate.

**Proposition 104.4 (Explicit all-frame error).** At $h=1$, for the same effect (104.10),

$$
\begin{aligned}
\alpha_H(P_N)+\beta_H(P_N)&\le16K_N+2(\tau_0+\tau_1),\\
\sup_{\text{both null circles}}\alpha(P_N;t)
&\le\bigl(\sqrt{16NK_N}+\sqrt{\tau_0}\bigr)^2,\\
\sup_{\text{alternative circle}}\beta(P_N;t)
&\le\bigl(\sqrt{8NK_N}+\sqrt{\tau_1}\bigr)^2.
\end{aligned}
\tag{104.12}
$$

*Proof.* The supported grouped square-root bound gives mesh sum error $\alpha_N+\beta_N\le8K_N$. Applying the contraction square roots of the effects to the amplitude coupling, and squaring with $(x+y)^2\le2x^2+2y^2$, proves the Haar bound. For every vector trigonometric polynomial $w$ of degree $n$, Cauchy–Schwarz and Parseval give $\|w(t)\|^2\le N\int\|w(u)\|^2du/\pi$. Apply this to $(I-P_N)^{1/2}I_nv_0$ on either null circle, with the original endpoint direct sum, and to $P_N^{1/2}I_nv_1$ on the alternative circle. A null orientation has weight $1/2$, so its mean mesh error is at most $2\alpha_N\le16K_N$; the merged alternative has mean at most $\beta_N\le8K_N$. Add the pointwise error of (104.6) by the triangle inequality. $\square$

A rational version of the last two bounds is $\min\{1,(101/100)16NK_N+101(\tau_0+\tau_1)\}$ and $\min\{1,(101/100)8NK_N+101(\tau_0+\tau_1)\}$, respectively. No Haar-domination constant or frame estimate is left unspecified.

**Certificate 104.5 (Attained finite fixed-contrast guarantee).** Take $h=1$, the original true supply $(150000,150000)$, $T=300000$, $N=225$, $n=112$, and $y=3/20$. The saved exact certificates give

$$
\begin{gathered}
0\le F_H(1/4)<1.055551\cdot10^{-8}
 <\tfrac14\exp\!\left[-\frac{158}{3110321}\,300000\right],\\
K_N<1.033682\cdot10^{-6},\qquad
\alpha_H(P_N)+\beta_H(P_N)<1.653891\cdot10^{-5},\\
\sup_{\rm null}\alpha(P_N)<0.003758467,\qquad
\sup_{\rm alternative}\beta(P_N)<0.001879234.
\end{gathered}
\tag{104.13}
$$

Here $158/3110321\ge E_{\rm pair}(1)$ is the existing rigorous pair upper bound, so the finite floor benchmark is conservative. Its exact certified ratio is below $0.176$. The squared coupling bounds are $\tau_0<3.225\cdot10^{-24}$ and $\tau_1<1.732\cdot10^{-13}$. All displayed decimals in (104.13) are outward bounds on the saved fractions, not definitions of those fractions. The certified lower floor bound is zero; no positive lower bound is asserted for this mesh.

*Verification.* The odd mesh is a multiple of three and is closed under global vertex permutations: a cyclic permutation shifts the angle by a multiple of $2\pi/3$, while reflection reverses the angle and exchanges the null orientations. The 14 global-$S_3$ orbits cover all 81 original endpoint tuples. This permits exact multiplicity reduction of the true Grams; it does not independently relabel blocks. The certificate evaluates (104.9) with both true lengths, freezes Sylvester trials as dyadics, and verifies (104.8), (104.7), and (104.11) with $p=2^{-40}$. Exact rational extraction of (104.12) gives (104.13). Thus a single specified physical effect has worst conditional error below $0.003758467$, over all original unknown frames on this legal supply. $\square$

This same effect controls every pair of independent Borel priors, including singular, atomic, and supply-dependent priors on this finite experiment. If $a,b$ are the certified conditional upper bounds, the original any-effect energy inequality gives $K_\pi\le a+b$, and the original scalar denominator inequality gives $F_\pi(q)\le q(a+b)/4$ for every $q>0$. These latter floors have their own original prior spectra. The sharper numerical floor in (104.13) is specifically the full-Haar floor.

### 104.5. Replay boundary and remaining scope

The supporting payload consists of `proof.txt`, `replay.py`, `replay.json`, `certify_floor.py`, `certify_segmented.py`, the four `certified_haar*.json` files, `uniform_measurement.py`, `uniform_measurement_bounds.json`, and `evidence_audit.json`. The saved lemma replay reports 5809 exact rational checks: 80 modulus fixtures, 80 contraction checks, 24 noncommuting factorization identities, and 5625 weighted scalar resolvent inequalities. They corroborate the algebra; Theorem 104.1's proof establishes the general statement. The saved evidence audit reports 85 consistency checks, four completed physical certificates and 14 finite original-continuum floor intervals. The other saved supplies are $(100000)$, $(50000,50000)$ and $(300000)$; they are not needed for (104.13).

The focused numerical replay mechanisms, from the evidence directory, are:

```sh
python3 -B replay.py > replay.json
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B certify_segmented.py \
  --nodes 225 --supply 150000 150000 --powers 2 --shift 3/20 \
  --output certified_haar_segmented_T300000.json
python3 -B uniform_measurement.py certified_haar_segmented_T300000.json \
  --output uniform_measurement_replayed.json
```

The final command reproduces the segmented row of `uniform_measurement_bounds.json`; its other rows use the other saved physical certificates. The scripts use SciPy only to select trials. No floating eigenspectrum or residual is trusted as an inequality. Regeneration of physical certificates reads source hashes from the configured Theory source path; pin that path to the stated source bytes when reproducing provenance. No numerical replay was rerun for this manuscript extraction.

For exact payload identification, SHA-256 values are:

| File | SHA-256 |
| --- | --- |
| `proof.txt` | `2a7f29c69b9cf807e76a3a0d853c90d0a74bd1cdb61d2b9d29653f152f9d1d49` |
| `replay.py` | `47ee2dba3d1bd1026f5184ef40da8491a0723dd1253b34c40a7906839a8d38e4` |
| `certify_floor.py` | `04dec15322f0c0effdd00e278cd17fcc36905d07f3dbae14846b893174083a18` |
| `certify_segmented.py` | `92771402bb53e1cd2c46ada4d2b070ba0d71bd969c063e0c29ac3775174fb2d8` |
| `certified_haar_segmented_T300000.json` | `803665f19e8ea03f677c6bc8a986eef81ddaf3561072b47d0ee1ddac60b10beb` |
| `uniform_measurement.py` | `871717f425c2cfb2d6ebce4bab48b7fe76bf1933445ac8b3d43bd19c95bb2cc7` |
| `uniform_measurement_bounds.json` | `be46bc593ec4323e7ffe4dc4af28f7625dce0920c452ffd5e33fd0b8bce58eb8` |

The three manuscript hashes embedded in the certificates agree exactly with their bytes at the stated Theory pin: base `b12ee8e95bb276fce600b453f83b969bd26cba49f227ff32440dc4d0eaea67d9`, continuation I `76e3a6dbb3b46133c8eb25fc9a849a78c541cbe96c16915f0e7fb0af0602fd5d`, and continuation II `61164815d799ce3790af6530004de5a6680b2b2e623d4b24580a0968d6c377b4`. This identifies source bytes without assuming that a moving checkout stayed at the pin.

The general modulus, positive coupling, and residual estimates hold with the quantifiers stated above; the attained numerical guarantee is finite, at exactly $h=1$ and the stated true supply. Finitely many $q=2^{-m}$ tests do not establish any new fixed-$s$ asymptotic interval: $m\log2/T$ at a tested finite $T$ is not such an interval. The retained spectral estimate needed for a universal $E+s$ rate at arbitrary fixed contrast remains open. No physical counterexample, new full-rate minimax theorem, Lean/kernel verification, external review, or official acceptance is claimed.

## 追加锚（本行以下为增补区）

## 105. Classical logistic Schur bounds in the original Sylvester floor transfer

This section extends §104 at Theory commit `4c87724bcbb9f6807104ba8dfe3ca3d8bd1f9f55`. All logarithms are natural. The general multiplier estimate has classical antecedents described in §105.5; the application here replaces the logarithmic coefficient in (104.2) by an iterated logarithm. Sharpness below concerns the two Sylvester factors over general positive matrices, with dimension and ridge allowed to vary. It does not assert sharpness for stationary MPS mixtures or for their amplitude derivative.

### 105.1. An explicit bound for both ordered factors

Let $A,C\succeq0$ be finite matrices on the same real or complex Hilbert space, $q>0$, and $M=\max(\|A\|,\|C\|)$. Keep exactly the ordered factors from §104:

$$
B_A=\int_0^\infty Ae^{-tA}e^{-tC}e^{-qt}\,dt,\qquad
B_C=\int_0^\infty e^{-tA}e^{-tC}Ce^{-qt}\,dt.
\tag{105.1}
$$

Define

$$
L=\log(1+2M/q),\qquad
K_0=\frac12+\frac{1+\log\coth(\pi/2)}{\pi},\qquad
b_*(q,M)=\min\left\{1+\log(1+M/q),\ K_0+\frac{\log(1+L)}{\pi}\right\}.
\tag{105.2}
$$

The exact expression defines $K_0$; its decimal value is approximately $0.8458378652$.

**Theorem 105.1 (Ordered Sylvester factors).** The factors in (105.1) obey

$$
\max(\|B_A\|,\|B_C\|)\le b_*(q,M).
\tag{105.3}
$$

When $M=0$ both factors are zero. The coefficient $1/\pi$ in this upper bound is explicit, but is not claimed optimal.

*Proof.* Choose an $A$ eigenbasis on the left and a $C$ eigenbasis on the right, with eigenvalues $\lambda_i,\mu_j\in[0,M]$ and unitary overlap matrix $R$. The mixed-basis entries of $B_A$ are

$$
\frac{\lambda_i}{\lambda_i+\mu_j+q}R_{ij}
=\theta_i f(s_i-t_j)R_{ij},\qquad
\theta_i=\frac{\lambda_i}{\lambda_i+q/2},\quad
s_i=\log(\lambda_i+q/2),\quad t_j=\log(\mu_j+q/2),\quad
f(x)=\frac1{1+e^{-x}}.
\tag{105.4}
$$

Both log spectra lie in $[\log(q/2),\log(M+q/2)]$, an interval of length $L$. Subtract its midpoint from both spectra, and call the resulting diagonal matrices $S,T$; their norms are at most $L/2$.

The absolutely convergent scalar representation is

$$
f(x)=\frac12+\int_0^\infty\frac{\sin(tx)}{\sinh(\pi t)}\,dt.
\tag{105.5}
$$

Indeed $1/\sinh(\pi t)=2\sum_{k\ge0}e^{-(2k+1)\pi t}$. The bound $|\sin(tx)|\le\min(1,|x|t)$ makes the absolute integral finite and justifies summing under the integral. Integration gives $2\sum_{k\ge0}x/[((2k+1)\pi)^2+x^2]$. Differentiating the locally convergent product $\cosh(x/2)=\prod_{k\ge0}(1+x^2/[((2k+1)\pi)^2])$ identifies this sum as $\tfrac12\tanh(x/2)=f(x)-\tfrac12$.

For an arbitrary rectangular matrix $Y$ between these spectral spaces, the sine multiplier is

$$
\frac{e^{itS}Ye^{-itT}-e^{-itS}Ye^{itT}}{2i}.
$$

Its norm is at most $\|Y\|$ by unitarity. Each of the two exponentiated expressions equals $Y$ at $t=0$ and has derivative norm at most $(\|S\|+\|T\|)\|Y\|\le L\|Y\|$. Their difference divided by $2i$ therefore also has norm at most $tL\|Y\|$. Consequently

$$
\|f(s_i-t_j)Y_{ij}\|\le
\left[\frac12+\int_0^\infty\frac{\min(1,tL)}{\sinh(\pi t)}\,dt\right]\|Y\|.
\tag{105.6}
$$

For $L>0$, the integral on $(0,1)$ is at most

$$
\frac1\pi\int_0^1\frac{\min(1,tL)}t\,dt
=\begin{cases}L/\pi,&L\le1,\\(1+\log L)/\pi,&L\ge1,\end{cases}
\le\frac{1+\log(1+L)}\pi.
$$

The remaining integral is at most $\int_1^\infty dt/\sinh(\pi t)=\pi^{-1}\log\coth(\pi/2)$. Formula (105.6), $\|R\|=1$, and $\|\operatorname{diag}\theta\|\le1$ give the second bound in (105.2); $L=0$ is immediate. For the first bound, when $M>0$ use $\|Ae^{-tA}\|\le\min(M,1/t)$ and $\|e^{-tC}\|\le1$. Integrating to $1/M$ costs at most one. On the tail use $e^{-qt}\le(1+qt)^{-1}$ to obtain $\int_{1/M}^\infty dt/[t(1+qt)]=\log(1+M/q)$. Finally $B_C(A,C)^\ast=B_A(C,A)$, so the same two bounds hold for the original second factor without commuting $A$ with $C$. $\square$

### 105.2. Faithful equal-trace witnesses for sharp order

**Proposition 105.2 (Unrestricted sharp order).** For each integer $n\ge2$, there are real positive definite $2n\times2n$ matrices $A_n,C_n$, of trace one and identical spectra, and a ridge $q_n>0$, such that, with $M_n=\max(\|A_n\|,\|C_n\|)$,

$$
\begin{aligned}
\|B_A(A_n,C_n;q_n)\|&\ge
\frac{\tanh(1/2)}{2\pi}
\left(H_{n-1}-\frac{n-1}n\right),\\
\log(1+2M_n/q_n)&=n-1+\log2.
\end{aligned}
\tag{105.7}
$$

Here $H_m=\sum_{k=1}^m1/k$. Thus the order $\log(1+\log(1+M/q))$ in (105.3) cannot be replaced by a bounded function uniformly over these general matrices. Swapping $A_n,C_n$ gives the same conclusion separately for $B_C$. The normalized witnesses use varying $q_n$, not a fixed positive ridge.

*Proof.* Initially take $q=1$. Index rows and columns by $0,\ldots,n-1$, let $X_{ij}=1/(i-j)$ off the diagonal and $X_{ii}=0$, and set $W=X/\pi$. The matrix $X$ is a finite compression of convolution on $\ell^2(\mathbb Z)$ with coefficients $1/k$ for $k\ne0$ and zero at $k=0$. Its Fourier multiplier is, up to the Fourier sign convention, $i(\pi-x)$ on $(0,2\pi)$: this follows from $\sum_{k\ge1}\sin(kx)/k=(\pi-x)/2$. Parseval gives $\|X\|\le\pi$, so $W$ is a real contraction.

Use the explicit Halmos dilation

$$
R=\begin{pmatrix}W&(I-WW^{\mathsf T})^{1/2}\\
(I-W^{\mathsf T}W)^{1/2}&-W^{\mathsf T}\end{pmatrix}.
\tag{105.8}
$$

The identity $W(I-W^{\mathsf T}W)^{1/2}=(I-WW^{\mathsf T})^{1/2}W$ follows from a singular value decomposition, and multiplication then gives $RR^{\mathsf T}=I$. Thus $R$ is real orthogonal with upper-left block $W$.

Let $\Delta$ be diagonal with its first $n$ entries $e^i-1/2$, $0\le i<n$, and its last $n$ entries $1/2$. Set $A=\Delta$, $C=R\Delta R^{\mathsf T}$. All eigenvalues on the full dilation space are at least $1/2$; there are no zero auxiliary modes. Both traces are exactly

$$
\tau_n=\sum_{i=0}^{n-1}e^i=\frac{e^n-1}{e-1},\qquad M=e^{n-1}-1/2.
$$

The upper-left compression of the mixed-basis matrix for $B_A$ is $D_\theta Z$, where

$$
Z_{ij}=f(i-j)W_{ij},\qquad
\theta_i=1-\tfrac12e^{-i}\ge\tfrac12.
$$

For the real unit vector $e=n^{-1/2}(1,\ldots,1)^{\mathsf T}$, pairing the two off-diagonals at distance $k$ gives the exact identity

$$
e^{\mathsf T}Ze=\frac1\pi\sum_{k=1}^{n-1}
\left(1-\frac kn\right)\frac{f(k)-f(-k)}k
=\frac1\pi\sum_{k=1}^{n-1}\left(1-\frac kn\right)\frac{\tanh(k/2)}k.
$$

It is at least $\tanh(1/2)[H_{n-1}-(n-1)/n]/\pi$. Compression cannot increase norm, and $\|D_\theta^{-1}\|\le2$, whence

$$
\|B_A\|\ge\|D_\theta Z\|\ge\tfrac12\|Z\|
\ge\tfrac12|e^{\mathsf T}Ze|.
$$

Now divide $A,C,q$ by the same $\tau_n$, obtaining $A_n,C_n,q_n=1/\tau_n$. Substitution in (105.1), or its mixed-basis formula, shows both factors are unchanged by this common scaling. The matrices are faithful trace-one states, and $M_n/q_n=M$. Thus $\log(1+2M_n/q_n)=\log(2e^{n-1})$, proving (105.7). Since $H_{n-1}=\log n+O(1)$, the lower bound has the asserted order. $\square$

This is the classical triangular-truncation mechanism: on successive exponential scales, $f(i-j)$ is a smoothed lower-triangular mask, and applying it to the bounded Hilbert-transform matrix exposes a harmonic sum. Faithfulness, trace normalization and real entries do not remove this mechanism for unrestricted matrices. No stationary MPS realization of these witnesses is supplied.

### 105.3. Transfer through all six terms to the original real MPS floor

**Theorem 105.3 (Improved amplitude modulus).** In the notation and with the full quantifiers of Theorem 104.1, let $M=\max_{i=0,1}(\|U_i\|_{\rm op}^2,\|V_i\|_{\rm op}^2)$, $\varepsilon_U=\|U_1-U_0\|_{\rm HS}$ and $\varepsilon_V=\|V_1-V_0\|_{\rm HS}$. The original floors satisfy

$$
\left|\sqrt{F_1(q)}-\sqrt{F_0(q)}\right|
\le\sqrt q\,c_*(q,M)(\varepsilon_U+\varepsilon_V),\qquad
c_*(q,M)=\frac34+\frac12b_*(q,M).
\tag{105.9}
$$

In particular one may use

$$
c_*(q,M)\le\frac34+\frac{K_0}2+
\frac1{2\pi}\log\!\left(1+\log(1+2M/q)\right).
\tag{105.10}
$$

For $M=0$ the left side is zero. No rank lower bound is assumed.

*Proof.* Interpolate the syntheses linearly on their original label spaces; their squared operator norms remain at most $M$. Put $J=U^\ast U$, $H=V^\ast V$, $\mathcal LX=JX+XH+qX$ and $X=\mathcal L^{-1}(U^\ast V)$. In singular bases,

$$
F(q)=\sum_{a,b}\frac{q^2\lambda_a\mu_b
|\langle a_a,b_b\rangle|^2}{(\lambda_a+\mu_b+q)^2}
=q^2\|X\|_{\rm HS}^2.
\tag{105.11}
$$

Zero singular modes contribute zero. This is precisely (104.1), with the original common ridge.

The integral $X=\int_0^\infty e^{-tJ}U^\ast Ve^{-tH}e^{-qt}\,dt$ and operator Cauchy–Schwarz give $\|X\|\le1/2$: the two square integrals are $J/(2J+q)\preceq I/2$ and $H/(2H+q)\preceq I/2$. The scalar inequalities $q^2\lambda/(\lambda+\mu+q)^2\le q/4$ and $q^2\mu/(\lambda+\mu+q)^2\le q/4$ also give

$$
q\|\mathcal L^{-1}(U^\ast Y)\|_{\rm HS}\le\frac{\sqrt q}2\|Y\|_{\rm HS},\qquad
q\|\mathcal L^{-1}(ZV)\|_{\rm HS}\le\frac{\sqrt q}2\|Z\|_{\rm HS}.
\tag{105.12}
$$

With $A=UU^\ast,C=VV^\ast$, moving $U,V$ through their own semigroups, without interchanging $A,C$, gives exactly

$$
UX=B_AV,\qquad XV^\ast=U^\ast B_C.
$$

Differentiating yields the six terms from §104. Their contributions after applying $q\mathcal L^{-1}$, using (105.12), are bounded as follows:

$$
\begin{array}{c|c}
\text{term}&\text{bound divided by }\sqrt q\\\hline
\dot U^\ast V&\|\dot U\|_{\rm HS}/2\\
U^\ast\dot V&\|\dot V\|_{\rm HS}/2\\
-\dot U^\ast UX=-\dot U^\ast B_AV&b_*\|\dot U\|_{\rm HS}/2\\
-U^\ast\dot UX&\|\dot U\|_{\rm HS}/4\\
-X\dot V^\ast V&\|\dot V\|_{\rm HS}/4\\
-XV^\ast\dot V=-U^\ast B_C\dot V&b_*\|\dot V\|_{\rm HS}/2.
\end{array}
$$

Thus $q\|\dot X\|_{\rm HS}\le\sqrt q(3/4+b_*/2)(\|\dot U\|_{\rm HS}+\|\dot V\|_{\rm HS})$. Integrate and use the reverse triangle inequality in (105.11). For the physical finite-dimensional range, even continuous prior label spaces reduce exactly to the finite spans of the ranges of $U_0^\ast,U_1^\ast$ and $V_0^\ast,V_1^\ast$. For general Hilbert–Schmidt syntheses the same statement follows by finite-rank approximation; $q>0$ bounds the Sylvester inverse throughout. $\square$

Apply this theorem to the original real family

$$
M(W,\delta)=P+rQ+r(u_1u_2^{\mathsf T}+\delta u_2u_1^{\mathsf T}),\quad
P=\mathbf1\mathbf1^{\mathsf T}/3,\quad Q=I-P,\quad r=1/75,
\quad\delta=0,h,\quad0<h\le1.
$$

The ordered real frame $W=(u_1,u_2)$ remains fixed throughout each true supply $(\ell_b)_{b=1}^B$, with positive integer lengths and $T=\sum_b\ell_b$. The priors of the two classes remain independent arbitrary Borel probability measures, including supply-dependent measures. Use the same priors and original sector label spaces for each approximation. In sector $z=((i_b,j_b))_b$, the actual path-vector coordinates are $3^{-B/2}$ times the product of all true transition square roots. Consequently their cross kernel stays

$$
3^{-B}\prod_{b=1}^B(G(M,N)^{\ell_b})_{i_bj_b},\qquad
G(M,N)_{ij}=\sqrt{M_{ij}N_{ij}}.
\tag{105.13}
$$

All endpoint sectors, orientation weights, true block lengths, and stationary factors are retained. No sector is normalized and no frame is resampled. Formula (105.11) therefore transfers the bound to the actual real MPS floor, not to a surrogate denominator or endpoint experiment. The complex exponentials in the proof of (105.6) are only a tool for estimating a real matrix norm.

For §85's Fourier approximants, the squared synthesis errors are its actual weighted amplitude errors. If these errors stay bounded, the trace-one original syntheses give $M\le(1+\max(\varepsilon_U,\varepsilon_V))^2$. At $q=e^{-sT}$, fixed $s\ge0$, the amplitude correction in (104.4) improves to

$$
\sqrt q\,O\bigl(1+\log(1+sT)\bigr)(\varepsilon_U+\varepsilon_V).
\tag{105.14}
$$

Thus a retained-floor bound $e^{-(E+s)T+o(T)}$ still transfers at that same $s$ when $\varepsilon_U^2+\varepsilon_V^2\le e^{-ET+o(T)}$. A strict lower defect transfers when this correction is exponentially smaller. These are conditional consequences; the prefactor improvement does not prove a new retained spectral exponent. Haar Fourier deletion retains its existing squared-tail trace estimate. For §104's positive physical meshes, both original and mesh mixtures are trace one, hence $M\le1$; the certificate (104.7) remains valid with $e_q=\sqrt q\,c_*(q,1)(\varepsilon_0+\varepsilon_1)$. The residual, all mesh weights, and $\lambda+\mu+q$ remain unchanged. No new finite numerical floor or measurement guarantee is inferred here.

### 105.4. A simple physical subfamily and the remaining structural question

Take the legal supply consisting of $B=T$ true blocks, all of length one, at any fixed $0<h\le1$ in the same real family. Each endpoint sector has dimension one, since its physical basis label is just the edge $(i,j)$. A prior mixture is therefore diagonal in the original physical edge-word basis. More explicitly, its diagonal entry at the tuple of edges $w=((i_b,j_b))_b$ is

$$
a_w=3^{-B}\int\prod_{b=1}^BM(W,0)_{i_bj_b}\,d\pi_0(W),\qquad
c_w=3^{-B}\int\prod_{b=1}^BM(W,h)_{i_bj_b}\,d\pi_1(W).
$$

These formulas retain the single shared frame, both original priors, and all stationary masses. The entries are positive and each state's trace is one. Since the two mixtures commute, the two factors are diagonal with entries $a_w/(a_w+c_w+q)$ and $c_w/(a_w+c_w+q)$, respectively. Their norms are at most one, uniformly in $T$, $q$, contrast and priors. This is an analytic physical example where the unrestricted growth is absent. It does not decide whether a uniform bound, or another improvement, holds for all legal supplies with longer coherent blocks. Conversely, Proposition 105.2 supplies no obstruction specific to those MPS mixtures.

### 105.5. Attribution, repository boundary and reproducible checks

A. B. Aleksandrov and V. V. Peller, *Estimates of operator moduli of continuity*, J. Funct. Anal. **261** (2011), 2741–2796, [DOI](https://doi.org/10.1016/j.jfa.2011.07.009), [arXiv:1104.3553v1, §4](https://arxiv.org/html/1104.3553v1#S4), is a direct antecedent, not merely a related perturbation theorem. Their kernel is

$$
g(s,t)=\frac{e^s-e^t}{e^s+e^t}=2f(s-t)-1.
$$

Their Theorems 4.2 and 4.4 give upper and lower order $\log(1+|J|)$ on $J\times J$; Theorems 4.7–4.9 express the resulting iterated-log bounds in the original positive spectral variables. Their Theorem 4.1 gives a uniform bound for nonoverlapping log intervals. Thus interlacing log spectra and separated positive/negative spectral components must not be confused: the absolute-value divided difference across $x>0$ and $-y<0$ is $(x-y)/(x+y)$, but its two positive log spectra can overlap. Equations (105.4)–(105.6) give a self-contained explicit constant for the logistic version. The iterated-log order itself is classical.

The triangular-projection background is S. Kwapień and A. Pełczyński, *The main triangle projection in matrix spaces and its applications*, Studia Math. **34** (1970), 43–67, [publisher/DOI](https://doi.org/10.4064/sm-34-1-43-67). The Hilbert-transform/harmonic-sum argument in §105.2 is an explicit instance of that classical logarithmic norm-growth mechanism. Its orthogonal dilation and common-trace scaling verify the additional restrictions on the present general-matrix witnesses; they are not a claim of a new triangular-truncation theorem.

The floor identity, six derivative terms, two ordered factorizations, and amplitude/positive-mesh couplings are reused from §104 of this volume at the stated pin. The read-only pinned continuation-II bytes have SHA-256 `e889a055d3b5f204b99f3187ccb8ab78bfdbbb4cb3668e4574b123506ac801b8`. The base model and original floor are from base §§1, 13–14, with the approximation boundary in continuation I §§83–85.

Nearby main-repository Lean sources were inspected at `a622a3d3b2571a9fed0d1eeca54ae014c222e49b`: `PhysicalGram.physical_gram_from_exact_preparation` concerns exact stationary preparation and normalized residual Grams; `QuantumLogEnergy.spectralEntropy_add_traceNorm_sq_le_energy` concerns singular logarithmic energy; `FiniteSectorChannelOptimality.schur_upper` concerns a positive correlation Schur channel's diamond bound; `re_sum_inner_map_le_ky_fan_sum` and `sector_pair` concern rectangular/passive singular-value bounds; `PetzLogisticEvaluation.weighted_evaluation` and `PetzLogisticMatrixStrip.full_logistic_of_boundary_cross` concern weighted logistic energy and strip estimates. Their statements do not establish the operator-norm logistic multiplier bound or the stationary-MPS transfer proved here. In particular, a positive correlation kernel's Schur contraction does not apply to the generally nonsymmetric kernel in (105.4). This is source inspection, not a Lean build or kernel certification of §105.

The companion `replay.py` is a small deterministic replay, seeded at 105, using Python 3, NumPy and SciPy:

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B replay.py > replay.json
```

It reads §104 from the local Git object database at the exact Theory pin, with `GIT_NO_LAZY_FETCH=1 GIT_OPTIONAL_LOCKS=0`. It checks the scalar constants in (105.12) with exact rational arithmetic; numerically checks (105.5)–(105.6), both ordered factors, all six derivative terms, the original spectral-floor identity, interpolation, and the faithful real Halmos witnesses in dimensions 4, 8, 16 and 32. Its output identifies the source, input-proof and replay hashes, library versions, check counts and floating residuals. Floating quadrature, eigenvalues and residual tolerances are reproducible consistency checks, not certified inequalities or substitutes for the analytic proofs above. The physical example of §105.4 is proved directly and needs no numerical search. The replay performs no build, publication or Git mutation.

The present independent audit accepts the mathematical argument in `proof.txt`, with its unspecified additive constant made explicit, its sharpness restricted to order for general matrices, and its classical attribution supplied here. No external reviewer, oracle, new asymptotic MPS exponent, MPS lower witness, optimal leading constant, or official acceptance is claimed.

## 追加锚（本行以下为增补区）

## 106. Adaptive four-edge selectors for every sparse segmented supply

Reciprocal visiting weights combine legal four-edge shortenings to extend the covariance comparison of Theorem 99.2 to every sparse supply. The same path maps give a collective unambiguous measurement on the original physical states.

Fix $0<h\le1$ independently of $T$, and keep
$$
 M(W,\delta)=P+r(I-P)+r(u_1u_2^{\mathsf T}+\delta u_2u_1^{\mathsf T}),\quad
 P=\mathbf1\mathbf1^{\mathsf T}/3,\quad r=1/75,\quad \delta\in\{0,h\}.
$$
The tensor remains $\sqrt{M_{ij}}\,|i\rangle\langle j|$, with edge $j\to i$, positive entry band $[8/25,79/225]$, length-one injectivity and parent-gap lower bound $41/81$. A legal supply $\mathcal S=(\ell_1,\ldots,\ell_B)$ has positive integer lengths and $T=\sum_b\ell_b$. Each hypothesis retains one full $O(2)$ frame throughout the supply; its frame prior is independent of the other hypothesis's prior. In the original endpoint tuple $z=((i_b,j_b))_b$, actual path amplitudes are $3^{-B/2}\prod_{\rm edges}\sqrt{M_{ij}}$. Thus their cross kernel is still
$$
 3^{-B}\prod_b[\mathsf H(M,N)^{\ell_b}]_{i_bj_b},\qquad
 \mathsf H(M,N)_{ij}=\sqrt{M_{ij}N_{ij}}.
\tag{106.1}
$$
There is no stationary preparation at an internal cut and no normalization of an endpoint sector. Set $E=E_{\rm pair}(h)=-2\log\max_{M\in\mathcal M_0,N\in\mathcal M_h}\rho(\mathsf H(M,N))>0$, with the accepted bound $E\le158h^2/3110321$.

Use exactly Definition 94.1's central syntheses $W_{\delta,\nu}$, original labels and weights, where $\nu=(z,\epsilon)$, $n=2m+\epsilon$ and $\alpha_\epsilon=(8/25)^{|\epsilon|}$. Both null orientations have mass $1/2$; both alternative orientations have mass $1/2$ for $h<1$, while their duplicate circle at $h=1$ has mass one. All orientations share the same physical sector. Suppressing $\nu$, put
$$
 G_\delta=W_\delta^*W_\delta,\quad D=W_0^*W_h,\quad
 G=\begin{pmatrix}G_0&D\\D^*&G_h\end{pmatrix}.
$$
In particular, neither the same-class orientation interactions nor the original cross source $D$ are discarded.

### 106.1. The adaptive covariance and its finite comparison

Let $A$ be any nonempty subset of $\{b:\ell_b\ge5\}$ and set $m_A=|A|$. For $b\in A$, let $\mathcal S^{-b}$ shorten exactly block $b$ by four edges. This is a genuine supply with the same $B$ positive-length blocks and endpoints. On every shortening keep the original length-$T$ column labels, cutoff and weights, setting coefficients outside the shorter polynomial degree to zero. Do not reround the cutoff or apply a second shorter-degree deletion.

Refine count rows into per-block counts $e=(n^{(1)},\ldots,n^{(B)})$. The actual multiplicities satisfy
$$
 N_z(e)=\prod_bN_{i_b,j_b}(n^{(b)}),\quad
 \sum_{e:\sum_bn^{(b)}=n}N_z(e)=N_z(n).
$$
Hence $(Ju)[e]=\sqrt{N_z(e)/N_z(n)}u[n]$ is an isometry. The refined polynomial amplitude is $3^{-B/2}\sqrt{N_z(e)}\prod_{i,j}q_{ij}^{m_{ij}}$ with the same common angle and GLOBAL mask. Refinement is an analysis map, not a measurement of the counts.

For a refined row $e'$ of $\mathcal S^{-b}$, let $V_a(e')$ indicate that block $a$ visits all three vertices, including its initial vertex, and put $K(e')=\sum_{a\in A}V_a(e')$. Define
$$
 w_b(e')=
 \begin{cases}
  1/K(e'),&V_b(e')=1,\\
  1/m_A,&K(e')=0,\\
  0,&\text{otherwise}.
 \end{cases}
\tag{106.2}
$$
Visiting is determined by a block's counts and endpoints. For one fixed tuple of block counts the formal weights sum to one; this identity does not identify or normalize the different shortened supplies.

Let $Z_{\delta,b}^-$ be the refined shortening's synthesis on the original label space. With diagonal row multipliers, define
$$
 B_\delta^{\rm ad}=\sum_{b\in A}(Z_{\delta,b}^-)^*w_bZ_{\delta,b}^-,\qquad
 B_\delta^{\rm vis}=\sum_{b\in A}(Z_{\delta,b}^-)^*w_bV_bZ_{\delta,b}^-.
\tag{106.3}
$$
These are unnormalized weighted shortened covariances, not a new preparation or a physically accessible flag.

**Theorem 106.1 (Finite adaptive comparison).** There is an explicit $c_{\rm sel}(h)>0$, depending only on $h$, such that every original sector satisfies
$$
 \begin{gathered}
 G\succeq c_{\rm sel}(h)\operatorname{diag}(B_0^{\rm vis},B_h^{\rm vis}),\\
 E_{\delta,\nu}^{\rm del}:=B_{\delta,\nu}^{\rm ad}-B_{\delta,\nu}^{\rm vis}\succeq0,\qquad
 \sum_{\delta,\nu}\operatorname{Tr}E_{\delta,\nu}^{\rm del}\le\varepsilon_{\mathcal S},\\
 \varepsilon_{\mathcal S}=2^{m_A+1}(17/25)^{\sum_{a\in A}\ell_a-4},\\
 G\succeq c_{\rm sel}(h)\operatorname{diag}(B_0^{\rm ad},B_h^{\rm ad})
       -c_{\rm sel}(h)\varepsilon_{\mathcal S}I.
 \end{gathered}
\tag{106.4}
$$

*Proof.* For $d_v=q_{vv}$, $L=77/75$, $\omega=e^{2\pi\mathrm i/3}$, put
$$
 \tau=L^{-1}\sum_vd_v,\qquad x=(2/r)\sum_v\omega^vd_v,\qquad
 y=(2/r)\sum_v\omega^{-v}d_v.
$$
On every original orientation circle $\tau=1$ and $xy=(1+\delta)^2$. Thus
$$
 s_0=\frac{(1+h)^2\tau^2-xy}{(1+h)^2-1},\qquad
 s_h=\frac{xy-\tau^2}{(1+h)^2-1}
\tag{106.5}
$$
are class indicators. They are real homogeneous quadratics in the three loop variables, since $xy=(4/r^2)(\sum_vd_v^2-\sum_{u<v}d_ud_v)$. Write $s_\delta(q)=\sum_{|s|=2}c_{\delta,s}q^s$ over the six loop monomials, and set $\Gamma_\delta=\sum_s|c_{\delta,s}|$, $c_{\rm sel}(h)=(\Gamma_0^2+\Gamma_h^2)^{-1}$. In particular
$$
 \Gamma_0=45000+4(75/77)^2,\quad \Gamma_1=45000+(75/77)^2,\quad
 c_{\rm sel}(1)=35153041/142384824369140625.
$$

For a visiting shorter row $e'$ in summand $b$, insert $2s_v$ loops at the first occurrence of each vertex $v$ in block $b$. Removing these initial inserted loops recovers the shorter path. This is an injection of actual legal paths, so, with $e=e'+2s$ in block $b$, $N_{\mathcal S,z}(e)\ge N_{\mathcal S^{-b},z}(e')>0$. Endpoints and GLOBAL parity are unchanged. Define from original refined rows to the direct sum of visiting shortened rows
$$
 (R_su)[b,e']=\sqrt{w_b(e')\,
       N_{\mathcal S^{-b},z}(e')/N_{\mathcal S,z}(e)}\,u[e].
\tag{106.6}
$$
For fixed $b$, the count map $e'\mapsto e$ is injective. Insertion at already visited vertices preserves the entire visiting set, so each contributing preimage of a fixed $e$ has weight $1/K(e)$ and multiplicity ratio at most one. There are at most $K(e)$ such $b$. Its squared column-fiber norm is therefore at most one; distinct original rows have disjoint output fibers. Consequently $\|R_s\|\le1$, with no factor growing with $B$.

The multiplicity square roots cancel exactly when $R_s$ acts on a refined physical polynomial: the output is $q^s$ times the visiting weighted shorter amplitude. Thus $L_\delta=\sum_sc_{\delta,s}R_sJ$ has norm at most $\Gamma_\delta$ and
$$
 L_0W_0=Z_0^{\rm vis},\quad L_0W_h=0,\qquad
 L_hW_0=0,\quad L_hW_h=Z_h^{\rm vis},\qquad
 (Z_\delta^{\rm vis})^*Z_\delta^{\rm vis}=B_\delta^{\rm vis}.
$$
The row maps are angle independent, so coefficient extraction retains every original $\sqrt{\alpha_\epsilon w_{\delta,\sigma}}$. Apply both maps to $W_0u+W_hv$ and sum their squared norms to prove the first line of (106.4).

The removed rows have positive $w_b$ and $V_b=0$ precisely when $K=0$, with weight $1/m_A$. Parseval bounds their retained-column trace by the full coefficient trace. Pointwise,
$$
 \alpha_\epsilon\prod_eq_e^{n'_e-\epsilon_e}\le\prod_eq_e^{n'_e}
$$
because $q_e\ge8/25$. Summing endpoints and parity therefore bounds the deleted trace by actual unconditioned path probabilities on each genuine shortening, with the stationary factor $3^{-B}$ retained. A stationary block of length $\ell$ misses a specified vertex with probability at most $(2/3)(17/25)^\ell$. Union over three vertices gives a nonvisiting probability at most $2(17/25)^\ell$. Conditional on the single fixed physical frame the true blocks are independent, and hence on $\mathcal S^{-b}$
$$
 \Pr(K=0)\le2^{m_A}(17/25)^{\sum_{a\in A}\ell_a-4}.
$$
Average over $b$ with weight $1/m_A$ and the original orientation/Haar masses, and sum the two classes. This proves the trace bound. Each positive local deletion operator has norm at most this global trace, proving the last line of (106.4). $\square$

### 106.2. All original ridges and the remaining weighted source

**Corollary 106.2 (Sparse supplies and Schur feedback).** Choose $A=\{b:\ell_b\ge5\}$. On each specified sequence $B=o(T)$, eventually $m_A\ge1$ and
$$
 \varepsilon_{\mathcal S}\le2^{B+1}(17/25)^{T-4B-4}
       =\exp[-\log(25/17)T+o(T)].
\tag{106.7}
$$
This positive deletion error is beyond the pair rate since $\log(25/17)>8/25>E$. There is no assumption on a linear longest block or on $B\log T$. The remainder is for the specified sequence, not asserted uniform over all sparse sequences. If all $\ell_b\le4$, the finite construction has no eligible shortening; such supplies cannot persist when $B=o(T)$.

Use the original $\bar d_T,M_T,t_j=2^{-j}$ of §§94.4–94.5. Since $t_j\ge e^{-ET}/(2\bar d_T)$ and $\log\bar d_T=o(T)$, uniformly for $1\le j\le M_T$, eventually
$$
 G+t_jI\succeq c_{\rm sel}(h)\operatorname{diag}(B_0^{\rm ad},B_h^{\rm ad})+(t_j/2)I.
\tag{106.8}
$$
With $A_\delta(t)=G_\delta+tI$, the actual Schur complements obey, for every $t>0$,
$$
 S_h(t)=A_h(t)-D^*A_0(t)^{-1}D\succeq tI+c_{\rm sel}(h)B_h^{\rm vis},\qquad
 S_0(t)\succeq tI+c_{\rm sel}(h)B_0^{\rm vis}.
\tag{106.9}
$$
At all the $t_j$ they also exceed $C_\delta^{\rm ad}(t_j):=c_{\rm sel}(h)B_\delta^{\rm ad}+(t_j/2)I$. These statements follow by minimizing the joint quadratic form over the other class; the full original $D$ and Schur feedback remain present.

For $H_\nu(t)=[(G_\nu+tI)^{-1}]_{01}$, put
$$
 \begin{aligned}
 \psi_\nu^{\rm ad}(t_j)=2t_j^2\min\{&\|A_0(t_j)^{-1}D_\nu[C_h^{\rm ad}(t_j)]^{-1/2}\|_{\rm F}^2,\\
                                  &\|[C_0^{\rm ad}(t_j)]^{-1/2}D_\nu A_h(t_j)^{-1}\|_{\rm F}^2\}.
 \end{aligned}
\tag{106.10}
$$
Then
$$
 t_j^3\|H_\nu(t_j)\|_{\rm F}^2\le\psi_\nu^{\rm ad}(t_j),\qquad
 \Xi_T(M_T)\le\Psi_T^{\rm ad}:=\sum_\nu\sum_{j=1}^{M_T}\psi_\nu^{\rm ad}(t_j).
\tag{106.11}
$$
Indeed, $U=C_h^{1/2}S_h^{-1}C_h^{1/2}$ is a positive contraction and
$H=-A_0^{-1}DC_h^{-1/2}UC_h^{-1/2}$, with $C_h\succeq(t_j/2)I$. This proves the first term of (106.10); the symmetric factorization proves the second. No Loewner inequality is squared. The exact visiting version uses $C_\delta^{\rm vis}(t)=tI+c_{\rm sel}(h)B_\delta^{\rm vis}$ and omits the factor two.

All comparisons survive any common class-preserving label compression by congruence. In particular, retain the ORIGINAL above-ridge projections $P_\delta^>=\mathbf1_{(p_*,1]}(G_\delta)$, $p_*=e^{-ET}$, and compress $D$ and the shortened matrices by these same projections. Use this compressed joint Gram's own resolvent and Schur complements. They need not equal compressions of the original inverse.

The exact remaining task has two useful formulations. The estimate
$$
 \Psi_T^{\rm ad}\le e^{-ET+o(T)}
 \quad\text{or its above-ridge version}\quad
 (\Psi_T^{\rm ad})^>\le e^{-ET+o(T)}
\tag{106.12}
$$
is SUFFICIENT for the unchanged original rate target; its necessity is not established. It requires control of the displayed inverse-weighted original source, including genuinely small eigenmodes of $B_\delta^{\rm ad}$. In contrast, the following spectral-window condition is equivalent to the rate bound on the above-ridge $K_{p_*}$ in §§94.4–94.5. With the original bands
$$
 \begin{gathered}
 J_T=\lfloor ET/\log2\rfloor,\quad
 P_{\delta,\nu,j}=\mathbf1_{(2^{-j-1},2^{-j}]\cap(p_*,1]}(G_{\delta,\nu}),\quad 0\le j\le J_T,\\
 Z_{\nu,j,l}=\|P_{0,\nu,j}D_\nu P_{h,\nu,l}\|_{\rm F}^2,
 \end{gathered}
$$
one must prove
$$
 \max_{\nu,j,l}2^{\min(j,l)}Z_{\nu,j,l}\le e^{-ET+o(T)}
\tag{106.13}
$$
with one remainder uniform over the original sectors and bands on the specified supply sequence. For $m=\min(j,l)$, the actual denominator is $2^{-m-1}<\lambda+\mu+p_*\le3\,2^{-m}$, so that band's contribution to $K_{p_*}$ lies between $2^mZ/3$ and $2^{m+1}Z$. There are $e^{o(T)}$ bands and sectors. Discarding class eigenvalues at most $p_*$ costs at most $p_*\bar d_T=e^{-ET+o(T)}$. This extends the proof of Theorem 97.1 to the present segmented setting. The original bare overlap bound $\sum_\nu\|D_\nu\|_{\rm F}^2\le R^{2B}e^{-ET}$ does not contain the extra weights in (106.13). Neither (106.12) nor (106.13) follows from (106.4).

### 106.3. Direct unpinched transfer and a conclusive physical POVM

The same maps also act on the original unpinched physical states. In the count-average basis their coordinates are $3^{-B/2}\sqrt{N_z(n)}\prod_eq_e^{n_e/2}$. Insertion of $2s$ loops again multiplies a shorter coordinate by $q^s$ after the multiplicity cancellation. No parity factor is removed or replaced. The contraction and selector identities therefore hold pointwise for every physical frame, before any parity measurement.

For arbitrary independent Borel priors, define the actual syntheses $U_\delta=\bigoplus_zU_{\delta,z}$, where each summand maps a separate copy of $L^2(\pi_\delta)$ into its original physical endpoint sector. The same prior is used throughout each supply; these sector label copies introduce no resampling. Then $U_\delta U_\delta^*$ is exactly the original physical mixture, with no spurious endpoint coherences. Equations (106.3)–(106.4) hold for $\mathcal G=[U_0\ U_h]^*[U_0\ U_h]$ and the corresponding genuinely shortened physical syntheses, using the same row weights. Here the deleted trace equals the weighted path probability before the elementary probability bound; Parseval and the coefficient sandwich are unnecessary. Integration of the pointwise identities proves this for moving, atomic and singular priors as well.

**Proposition 106.3 (An attained unambiguous measurement).** Regard $L_0,L_h$ as maps on the original physical path space through its count-average isometry, extended by zero on its orthogonal complement. Their coefficients are real and they preserve endpoints. The effects
$$
 E_0=c_{\rm sel}(h)L_0^*L_0,\qquad
 E_h=c_{\rm sel}(h)L_h^*L_h,\qquad E_?=I-E_0-E_h
\tag{106.14}
$$
form a real collective POVM. For every frame, $\operatorname{Tr}(\rho_0E_h)=\operatorname{Tr}(\rho_hE_0)=0$. In the direct physical version, its correct conclusive probability is $c_{\rm sel}(h)\operatorname{Tr}B_\delta^{\rm vis}$. For any chosen $A$, the correct conclusive probability is at least
$$
 \frac{c_{\rm sel}(h)}{m_A}\sum_{b\in A}[1-2(17/25)^{\ell_b-4}]_+ .
\tag{106.15}
$$
The operator norm bounds imply positivity of $E_?$. The selectors annihilate the opposing class at every frame. For each shortening, $w_bV_b\ge V_b/m_A$, and the stationary path law has visiting probability at least $[1-2(17/25)^{\ell_b-4}]_+$. Summing these probabilities proves (106.15).

For a specified $B=o(T)$ sequence, put $L_T=\max\{5,\lfloor\sqrt{T/B}\rfloor\}$ and choose $A=\{b:\ell_b\ge L_T\}$. Then $L_T\to\infty$ and the total length outside $A$ is at most $B L_T=o(T)$. Consequently the deletion bound still has rate $\log(25/17)$, and the correct conclusive probability is at least $c_{\rm sel}(h)(1-o(1))$, uniformly over physical frames.

There is also an exact unpinched version of the Schur reduction. Restrict each sector's original Haar label space to $\operatorname{ran}U_{\delta,z}^*$, and compress its physical shortened covariances by that same projection. This loses no original state or source. By Lemma 86.1 the two class dimensions sum to at most $2D_T$, $D_T=9^B\binom{T+8}{8}$, whose logarithm is $o(T)$ on sparse supplies. The general finite-Gram arguments of §§94.3–94.4 and (106.8)–(106.11) apply with $2D_T$ replacing $\bar d_T$ and the full original Haar cross source $\mathcal D=U_0^*U_h$. Its bare overlap remains at most $R^{2B}e^{-ET}$. A rate-$E$ bound for this direct physical inverse-weighted source sum would yield $K_H\le e^{-ET+o(T)}$ and the minimax conclusion of Theorem 86.2. This supplies a second exact physical formulation of the missing estimate, not its proof.

### 106.4. Support, binary detector and exact replay scope

If $W_0u=W_hv$, (106.4) applied to $(u,-v)$ gives $B_0^{\rm vis}u=B_h^{\rm vis}v=0$. If a shared physical vector $x$ lies in both original above-ridge supports, its canonical label preimages satisfy $\|u\|^2,\|v\|^2\le\|x\|^2/p_*$ and
$$
 u^*B_0^{\rm ad}u,\ v^*B_h^{\rm ad}v
       \le(\varepsilon_{\mathcal S}/p_*)\|x\|^2
       =e^{-[\log(25/17)-E]T+o(T)}\|x\|^2.
\tag{106.16}
$$
This confines an intersection to exponentially shallow directions of the actual shortened covariances. It proves neither its absence on all sparse supplies nor the missing weighted-source estimate. Theorem 96.1's one-block central injectivity remains available in its stated scope.

For the sharp binary-error target the detector remains the supported square-root effect $(Q_0+Q_h)^{-1/2}Q_0(Q_0+Q_h)^{-1/2}$ sectorwise after the original parity instrument, completed to a positive contraction. Its homogeneous sum error is at most $8K(Q_0,Q_h)$. Conjugate Fourier labels stay together, giving real physical effects. A proof of (106.12) or (106.13), followed by §§90–94's physical Haar domination and deletion estimates, would yield the original collective minimax exponent $E$ and the uniform upper target $F_\pi(e^{-sT})\le e^{-(E+s)T+o(T)}$ for allowed independent priors. The direct unpinched route above gives the same conditional conclusion. No matching equality for every prior pair is implied; the accepted full-Haar rate $E+2s$ on its small interval is unchanged. No new full small-$s$ exponent or strict physical exponent defect is proved here.

The proof and exact replay were independently audited against Definition 94.1 and §§97–105 at Theory revision 9d4207f25453317b28583c47ab0f3a10d6810de0. The replay verifies 18 selector identities, 159390 legal-path multiplicity and parity checks, 159174 contraction fibers on the supplies $(6,6),(7,5),(1,6,2),(5,5),(8)$ and 1296 scalar window checks. The largest squared fiber norm is one. Arithmetic uses integers, rational numbers and $\mathbb Q(i,\sqrt3)$.

For the $h=1$, $(6,6)$ matrix fixture, the endpoints are $((0,0),(0,0))$, the global mask is all even, and the nine original columns have $k=-1,0,1$ on components $+,-,1$. The stationary factor $1/9$ is included. Only orientation roots are exposed by the congruence $S=\operatorname{diag}(1/\sqrt2,\ldots,1/\sqrt2,1,1,1)$; actual matrices are $SGS$ and $SB S$. Exact positive LDL pivots give joint rank nine and class ranks six and three, hence zero central support intersection for this finite fixture. However, $B^{\rm vis}=0$ here: a two-edge closed shortened block cannot visit all three vertices. Its second LDL check, $G-c_{\rm sel}(1)B^{\rm vis}>0$, is consequently identical to the first and is not a nonzero covariance-comparison test. The weighted deleted trace is exactly $1166589636679135493/840756269531250000000$, below $8(17/25)^8$. The all-length result follows from the path injection, contraction and probability bounds.

## 追加锚（本行以下为增补区）

## 107. Joint injectivity after a narrow Fourier deletion on sparse segmented supplies

Keep the physical positive-real model, all genuine stationary blocks, the global parity instrument and the Haar coefficients of Definition 94.1 and §106. As in §93, the full coefficient substates are formed before the optional deletion of extreme Laurent columns. Fix $0<h\le1$. The cutoff below applies to the weighted covariance in the actual shortened supply, including its original orientation masses.

**Theorem 107.1 (Injectivity for adaptive shortened covariances).** Let the true supply have $B$ blocks of total length $T$. Suppose the eligible set in (106.2) contains a block $b_0$ of length at least $29$. Set
$$
 n_*=\left\lfloor\frac{T-4-19B}{2}\right\rfloor-3 .
\tag{107.1}
$$
If $n_*\ge0$, retain arbitrary subsets of the original columns with $|k|\le n_*$ in each distinct orientation of each class. In every original realizable endpoint and parity sector, the actual $B_\delta^{\rm vis}$ and $B_\delta^{\rm ad}$ are positive definite on the retained class label spaces. The original joint synthesis at these cutoffs is injective, and the retained coefficient substates have disjoint ranges. On every specified sequence $B=o(T)$ with all eligible blocks included, these statements apply eventually to both central cutoffs of Definition 94.1. They hold at $h=1$ with its merged alternative circle and at $0<h<1$ with all four orientation circles.

*Proof.* Choose any original path tuple for the sector and record its per-block parity masks $\epsilon_b$. Shorten $b_0$ by four, leaving the other lengths intact. These lengths preserve each original length parity. In every resulting block of length $L_b\ge19$, use the connected baseline from §95 with its original endpoints and mask $\epsilon_b$. Namely, correct half the divergence deficit with at most one edge and add the four edges of the bidirectional star to the doubled-count part. The resulting baseline has length at most $19$, the correct length parity and visits all three vertices. Euler trails with its endpoints realize every filling by doubled loops or doubled directed cycles. For $L_b<19$, keep the chosen original path. This choice exists because $L_{b_0}\ge25$.

If $D_b$ is half the remaining length after taking the baseline in a long block and zero in a short block, then
$$
 \sum_bD_b\ge\frac{T-4-19B}{2},\qquad D_{b_0}\ge3 .
$$
Reserve three units at $b_0$. After removing the row's positive multiplicity, stationary and visiting weight factors, each baseline gives a fixed positive Laurent product $F_{\delta,\sigma}$ on the real circle of that orientation. In the aggregate polynomial, the factor from $(\sum_b\epsilon_b-\epsilon)/2$ is included in this product. That vector is a nonnegative integer vector since $\epsilon$ is the aggregate parity. This keeps exactly the global parity and original Fourier labels.

For $\delta<1$, take the order of the two directed triangle products so that their difference in orientation $\sigma$ is $\sigma\Delta_\delta$, where
$$
 \Delta_\delta=\frac{(1-\delta)r\big[(1-r)^2-r^2\delta\big]}{3\sqrt3}>0 .
\tag{107.2}
$$
To see the formula, let $c=(1-r)/3$, let $x_0,x_1,x_2$ be the off-diagonal symmetric cosine contributions of amplitude $(1+\delta)r/3$, and put $j=\sigma(1-\delta)r/(2\sqrt3)$. The triangle factors are $c+x_i+j$ and $c+x_i-j$. Their product difference is $2j[\sum_{i<k}(c+x_i)(c+x_k)+j^2]$. Use $\sum_i x_i=0$ and $\sum_{i<k}x_i x_k=-(1+\delta)^2r^2/12$ to obtain (107.2).

The triangle difference divided by $\Delta_\delta$, together with the constant cubic $(\sum_i q_{ii}/(1+2r))^3$, gives the two orientation indicators by a half-sum and a half-difference. They use the reserved three units at $b_0$. For $\delta=1$ use only the constant cubic on the merged circle. By (95.5), the remaining loop units span every Laurent polynomial through degree $\sum_bD_b-3$ on each indicated orientation. Each loop monomial can be allocated to the blocks with their remaining capacities, since each block has all three loop choices when its capacity is positive. Every term is a genuine tuple of shorter paths, with the masks and endpoints already prescribed. Each of its rows in the $b_0$ summand has $V_{b_0}=1$ and positive reciprocal visiting weight.

A null label for $B_\delta^{\rm vis}$ annihilates all these rows. Write its orientation labels as Laurent polynomials $X_\sigma$ of degree at most $n_*$. For each orientation use the isolated row combination with polynomial $\overline{X_\sigma}$. The absence of row pairings implies that $\int F_{\delta,\sigma}|X_\sigma|^2\,d\theta/(2\pi)=0$, with the positive original orientation and parity weights divided out. Since $F_{\delta,\sigma}$ is strictly positive, all labels vanish. Positivity of $B_\delta^{\rm ad}-B_\delta^{\rm vis}$ gives the same injectivity there. The joint comparison in Theorem 106.1 applies at any of these original column cutoffs, as it is a row identity before Fourier selection. It gives positive definiteness of the joint Gram and therefore disjoint ranges. Finally $\max_b\ell_b\to\infty$ and $n_*=(1/2-o(1))T$ on any specified sparse sequence. This gives the statement for the original two central cutoffs.

**Corollary 107.2 (Trace cost of the deletion).** On each such sparse sequence retain all $|k|\le n_*$ in the full coefficient substates. The positive deletion in class $\delta$ has total trace
$$
 \operatorname{Tr}(S_\delta-S_\delta^{\le n_*})
 \le\exp\!\left[-T\log\!\frac{2}{r(1+\delta)}+o(T)\right].
\tag{107.3}
$$
Thus a positive deletion of trace at most $e^{-T\log75+o(T)}$ across the two classes gives disjoint coefficient supports uniformly over the actual sectors. The same cutoff also applies after the §92 deletion.

*Proof.* In an original sector write $d=(T-|\epsilon|)/2$. Factor each row of the full Laurent product as its leading term $H[n]z^d$ times $d$ quadratics in $z^{-1}$. Their constant coefficients are one. The degree-one ratios in modulus are at most $158/(1+\delta)\le158$, and the degree-two ratio in modulus is one. Thus the coefficient at distance $j$ from the top is at most
$$
 |H[n]|\,320^j\sum_{\ell=0}^j\binom{d}{\ell}.
$$
Indeed at most $j$ factors can leave degree zero. For $\ell$ such factors there are at most $2^\ell$ choices of nonconstant degree, each with modulus at most $158^\ell$. The negative edge has the conjugate bound. For every deleted index $j=O(B+1)$, so the multiplier is $e^{o(T)}$ by the binomial entropy bound when $B=o(T)$. The sum of squared leading terms with the original parity and orientation weights has the bound $144^9[r(1+\delta)/2]^T$ from the legal-path multiplicity calculation in §92. Apply the rowwise bound and sum the $O(B+1)$ deleted indices. This yields (107.3).

**Finite kernel tests.** Exact path-count examples show why Theorem 107.1 requires a length condition. At $h=1$ with supply $(10)$, closed endpoint $0$ and global parity zero, the genuine visiting shortening to length six retains only the two doubled directed triangle rows. Both orientation and alternative coefficients of degree $-1$ then vanish in the visiting synthesis. The original squared cross pairing of the null $+$ and alternative degree-$-1$ unit coordinates equals
$$
 \frac12\left(\frac{14873949580004981}{11823135040283203125000}\right)^2>0.
$$
At $h=1/2$ with supply $(10,1,2)$, endpoints $((0,0),(1,0),(2,1))$ and odd edges $10,21,22$, use $u=v=(-1,0,0,1,0,0)^\mathsf T$ in the original $(+,-1),(+,0),(+,1),(-,-1),(-,0),(-,1)$ labels. Both adaptive shortenings annihilate the respective vectors, while their original cross pairing is
$$
 u^*D v=\frac12\,\frac{5057921340406528}{1731904546916484832763671875}>0 .
$$
The first example has nonzero visiting covariances, and the second includes the restored nonvisiting rows. These pairings provide finite obstructions to a uniform, positive quadratic form comparison on all original labels. They use the actual stationary, parity and orientation factors. Theorem 107.1 removes the exact kernel obstruction after its stated deletion on sparse supplies. The remaining rate question concerns quantitative small positive eigenvalues and the inverse-weighted original source in (106.13).

## 追加锚（本行以下为增补区）

## 108. Binomial placement bounds for the physical MPS source

Use the true stationary edge-MPS model, Definition 94.1 and the original independent Haar frames of §106. Fix an endpoint tuple $z$ and its global parity sector $\epsilon$. The original class syntheses are $W_0,W_h$. This section uses centered five-edge probes based on the triangle-loop words of Theorem 87.1.

**Theorem 108.1 (Placement moments in the original two-sided energy).** For each class, choose an actual reference frame $M_*$ and a centered probe as specified below. Choose $M$ disjoint five-edge slots inside the true stationary blocks. For $0\le n\le M$ there are physical test vectors $\beta_n$, explicit coefficients $\gamma_n=3^B\binom Mn C^{-n}$, and original rows $r_{\delta,n}=\beta_n^*W_\delta$. Here $C>0$ is the probe's squared norm. The vectors satisfy
$$
 \|y\|^2\ge\sum_{n=0}^M\gamma_n|\langle\beta_n,y\rangle|^2
\tag{108.1}
$$
for every original physical sector vector $y$. With arbitrary original class projections $P_0,P_h$, let $A=P_0G_0P_0$, $C_h=P_hG_h P_h$, and $L_p(X)=AX+XC_h+pX$ between their ranges. The two independent choices of probe give
$$
 \langle X,L_p(X)\rangle_{\rm HS}\ge p\|X\|_{\rm F}^2+
 \sum_n \gamma_{0,n}\|r_{0,n}P_0X\|_{\rm F}^2+
 \sum_n \gamma_{h,n}\|X P_h r_{h,n}^*\|_{\rm F}^2 .
\tag{108.2}
$$
This applies to the actual original cross source $D'=P_0D P_h$ and each of its true regularized iterates. When $M=\sum_b\lfloor\ell_b/5\rfloor$ and $B=o(T)$, for $n=\rho T+o(T)$ with $0<\rho<1/5$ the gain is
$$
 T^{-1}\log\gamma_n=\tfrac15 H_{\rm Bern}(5\rho)-\rho\log C+o(1).
\tag{108.3}
$$

*Proof.* Start with the closed triangle $0,1,2,0$. Let $w_v$ be its five-edge word with two consecutive loops at vertex $v$, and let $d_v(N)=N_{vv}$ in any physical frame $N$. Their squared path weights have the same directed-count parity $\eta$ and endpoints $0\to0$. Define $F_c(N)=N_{10}N_{21}N_{02}$. The three unnormalized bridge amplitudes are $\sqrt{F_c(N)}d_v(N)$. Choose coefficients $b_v$ such that $g(M_*)=0$, where $g(N)=\sum_v\overline b_v d_v(N)$ and $C=\sum_v|b_v|^2>0$. The vector $b$ supported on these three words is orthogonal to the reference bridge separately in each local parity and each pair of slot endpoints.

For a slot subset $I$ form $\beta_I$ on original paths by taking the actual reference amplitude outside the selected slots, replacing it there by the probe amplitude, and keeping only $z,\epsilon$. Each block carries exactly its original amplitude factor $3^{-1/2}$. For $I\ne J$, refine the inner product of $\beta_I,\beta_J$ by all cut vertices and local gap and slot parities. There is a slot in the symmetric difference where the reference bridge is paired with $b$. Its inner product is zero separately at every fixing of the endpoints and parity. Therefore all distinct $\beta_I$ are orthogonal in the original sector. Omitting the global parity for a bound on $\|\beta_I\|^2$ gives an ordinary transfer expression in which a selected slot is $C E_{00}$ and all other edges use the column-stochastic $M_*$. For a fixed endpoint tuple this is at most $3^{-B}C^{|I|}$. The placement average $\beta_n=\binom Mn^{-1}\sum_{|I|=n}\beta_I$ has squared norm at most $\gamma_n^{-1}$, and different degrees are orthogonal. Bessel's inequality gives (108.1), including zero test vectors. Apply it to each physical class column and each adjoint row to get (108.2). Finally $M=T/5+o(T)$ gives (108.3) by Stirling's formula.

### 108.1. The true placement transfer and the source obstruction

For any original frame $N$ use $H(M_*,N)_{ij}=\sqrt{(M_*)_{ij}N_{ij}}$. For a selected subset $I$, let $R_{I,\kappa}(H)$ sum the actual remaining path products over all gaps, with the original outer endpoints, the selected slot endpoints fixed at zero and total gap parity $\kappa$. The gap sum has no stationary normalization. Put $\bar R_{n,\kappa}$ equal to the average over $|I|=n$. Multiplying the original probe and nonprobe amplitudes gives
$$
 \langle\beta_n,\Pi_\epsilon v_{N,z}\rangle
 =3^{-B}\big(\sqrt{F_c(N)}g(N)\big)^n
     \bar R_{n,\epsilon\oplus((n\bmod2)\eta)}(H(M_*,N)).
\tag{108.4}
$$
Each term retains the gap transfer of its own placement. To obtain $r_{\delta,n}$ for Definition 94.1, divide the right side by the existing parity radical $\prod_e N_e^{\epsilon_e/2}$ and integrate against the original Fourier labels with their original $\sqrt{\alpha_\epsilon w_{\delta,\sigma}}$. Both physical orientation circles remain in this integral where they are distinct. An exact replay on both orientations for each of two contrasts verified 16 endpoint and supply cases and checked the parity products independently by original word enumeration.

An original above-ridge band pair $X=P_{0,j}DP_{h,l}$ has $p$ and both band eigenvalues bounded by $2^{-\min(j,l)}$. Consequently the sums of its squared moments in (108.2) are at most $3\cdot 2^{-\min(j,l)}\|X\|_{\rm F}^2$. The remaining quantitative task is to lower-bound the capture of the signed source by these moments, retaining the placement and parity dependence in (108.4). Equations (108.1)–(108.4) already control physically normalized energy at linear probe degrees. The positive linear spectral sub-band in (106.13) remains open.

**Proposition 108.2 (Original cross source under null-dark filtering).** For any collection of legal placements of the §32 null-dark projection $P_s$, including vertex permutations, set $K_s=(I-t_sP_s)^{1/2}$ with $0\le t_s\le1$ and $F=K_m\cdots K_1$. Then
$$
 W_0^*F W_h=W_0^*F^*F W_h=D .
\tag{108.5}
$$
This remains true on every original class spectral pair by compression. Each local projection annihilates every null vector in its fixed slot endpoints and local parity. It therefore annihilates the original null synthesis after global parity and after removal of its common positive parity radical. Each $K_s$ fixes that synthesis, and associating the factors in either order proves (108.5). As a finite exact check take $h=1/2$, supply $(5)$, start vertex one, end vertex two, and the single odd edge $(2,1)$. For the symmetric unit labels in degree zero on both orientation circles in each class, the original cross pairing is $521185594/64072265625>0$. It remains equal to this value after the full-strength dark projection.

## 追加锚（本行以下为增补区）

## 109. Positive source moments and the cost of physical frame norming

The results concern the actual Definition 94.1 source at Theory pin `a231c6f0ff7f54363a0f94f5fc653dd47f669be3`. Its positive moments, even after the original spectral projections, have flat leading rate $E$. Positive averages of physical parameter vectors have an exponential norming cost on deep bands. A separate finite Fourier comparison supplies a sufficient inequality, but its required asymptotics and the original $E+s$ upper target remain unproved.

### 109.1. Physical conventions and the original projections

Fix $0<h\le1$ and a specified legal supply sequence $\mathcal S=(\ell_1,\ldots,\ell_B)$, with positive integer lengths, $T=\sum_b\ell_b\to\infty$ and $B=o(T)$. Set
$$
 r=1/75,\quad a=24/25,\quad b=79/75,\quad R=b/a=79/72,
 \quad E=E_{\rm pair}(h)>0,\quad p=e^{-ET},
$$
$$
 \kappa=(125/128)^{1/4},\quad c_*=R^{-9}/128,\quad
 \Gamma=917h^2/17910000,\qquad E\le158h^2/3110321<\Gamma.
\tag{109.1}
$$
Keep the real stationary model of §§90,106: one frame throughout each supply, edge $(i,j)$ meaning $j\to i$, path amplitude $3^{-B/2}\prod\sqrt{M_{ij}}$, every original endpoint tuple $z$ and one GLOBAL count-parity mask $\epsilon$. There is no preparation at an internal cut or normalization of an endpoint sector. The coefficient states here use the original independent probability Haar frames: angular mass $d\theta/(2\pi)$, two circles of mass $1/2$ in each class when $h<1$, and the duplicate alternative circle merged to mass one at $h=1$. The two orientations occupy the same physical sector. These moment statements do not replace Haar by arbitrary priors; the existing physical transfer, when its energy hypothesis is proved, applies to independent Borel priors, including moving, atomic and singular ones.

In sector $\nu=(z,\epsilon)$ let $S_\delta$ be the FULL coefficient substate of §93, and let $W_\delta$ be exactly Definition 94.1's central synthesis, with columns $\sqrt{\alpha_\epsilon w_{\delta,\sigma}}a_{\delta,\sigma,z,\epsilon,k}$, $\alpha_\epsilon=(8/25)^{|\epsilon|}$ and the original surviving index set. Write
$$
 Q_\delta=W_\delta W_\delta^*,\quad
 \Delta_\delta=S_\delta-Q_\delta\succeq0,\quad d_{\delta,\nu}=\operatorname{Tr}\Delta_\delta,
 \quad A=G_0=W_0^*W_0,\ C=G_h=W_h^*W_h,\ D=W_0^*W_h.
$$
For $T\ge10$, §§92–93 give
$$
 \sum_{\delta,\nu}d_{\delta,\nu}\le\tau_T
 :=4\,144^9(1+79^2T^2)75^{-T}+4(200/199)^9e^{-\Gamma T}.
\tag{109.2}
$$
All $S_\delta,Q_\delta$ are positive contractions. Define the ORIGINAL spectral projections and physical substates by
$$
 P_\delta^>=\mathbf1_{(p,1]}(G_\delta),\quad
 G_\delta^>=G_\delta|_{\operatorname{ran}P_\delta^>},\quad
 D^>=P_0^>DP_h^>,\quad Q_\delta^>=W_\delta P_\delta^>W_\delta^*.
$$
Source matrices on projected spaces are understood as maps between these ranges. In particular
$$
 t_{ij}=\operatorname{Tr}(Q_0^{i+1}Q_h^{j+1})
       =\operatorname{Tr}(D^*A^iDC^j)\ge0,\qquad
 t_{ij}^>=\operatorname{Tr}((D^>)^*(G_0^>)^iD^>(G_h^>)^j).
\tag{109.3}
$$
This trace identity does not commute the two physical states. $D$ retains the negative first Fourier index in (94.1), every complex phase and every orientation interaction; it is never replaced entrywise by a positive source.

### 109.2. Actual positive moments have the same rate above the ridge

**Theorem 109.1 (Finite bounds and uniform growing-degree rate).** Suppose $T\ge10$ and
$$
 128(3b^2/a^3)^B\kappa^{T-3B}\le1.
\tag{109.4}
$$
For integers $m\ge2$ put
$$
 L_m=e^{-ET-1/36}(2\pi mT)^{-m}c_*^m
       (a/9)^{B(m-2)}(a^2/(9b))^{2B}.
$$
In every original affine parity sector and for all integers $i,j\ge0$,
$$
 L_{i+j+4}-(i+j+4)\tau_T-2R^{2B}e^{-2ET}
 \le t_{ij}^>\le R^{2B}e^{-ET}.
\tag{109.5}
$$
Consequently, if integers $d_T\ge0$ obey
$$
 (d_T+4)\{B+\log[(d_T+4)T]\}=o(T),
\tag{109.6}
$$
then, uniformly in the original sectors and $0\le i+j\le d_T$,
$$
 t_{ij}^>=e^{-ET+o(T)}.
\tag{109.7}
$$
With $\mathcal L_p^>X=G_0^>X+XG_h^>+pX$, the actual Sylvester moments likewise satisfy
$$
 \mu_k^>:=\langle D^>,(\mathcal L_p^>)^kD^>\rangle_{\rm HS}
 =\sum_{i+j+l=k}\frac{k!}{i!j!l!}p^l t_{ij}^>
 =e^{-ET+o(T)},\qquad 0\le k\le d_T.
\tag{109.8}
$$
Remainders refer to the fixed $h$ and specified sparse sequence, with the displayed uniformities; they are not uniform over all sparse sequences. Condition (109.4) is eventual on every such sequence. In particular the above-ridge bare source is eventually nonzero; no specified deeper band is asserted nonzero.

*Proof.* For the original unnormalized real overlap $H_z(M,N)$, the Perron bound and the single global parity estimate of §§86,90 give
$$
 H_z(M,N)\ge(a^2/(9b))^B\rho(\mathsf H(M,N))^T,
 \quad H_z(M,M)\ge(a/9)^B,\quad H_{z,\epsilon}(M,N)\ge H_z(M,N)/128
$$
under (109.4). Thus every affine sector is realizable eventually. The FULL coefficient feature is
$$
 F_{\delta,\sigma}(\theta)=\sqrt{\alpha_\epsilon}f_{\delta,\sigma}(\theta)
 =\frac{\sqrt{\alpha_\epsilon}}{b_{\delta,\epsilon}(\theta)}\Pi_\epsilon v_{M,z},
 \qquad R^{-9/2}\le\frac{\sqrt{\alpha_\epsilon}}{b_{\delta,\epsilon}(\theta)}\le1.
$$
Its count coordinates and real-angle kernels are positive, and its true Haar integral is $S_\delta$. Choose an actual pair attaining $E$. At these reference frames the cross kernel is at least $c_*(a^2/(9b))^Be^{-ET/2}$, and each identical-frame same-class kernel is at least $c_*(a/9)^B$. Since $|q'_e|\le2r/3$, $q_e\ge a/3$ and $\sum m_e\le T/2$, every nonzero feature coordinate has $|\partial_\theta\log F[n]|\le T/72$. Restrict each of the $m=u+v$ variables in the true cyclic integral for $\operatorname{Tr}(S_0^uS_h^v)$, $u,v\ge1$, to an arc of radius $1/(mT)$ about its class reference on its chosen actual circle. Each arc has original probability at least $(2\pi mT)^{-1}$, including an unmerged circle's half mass. The product changes by at most the lower factor $e^{-1/36}$; there are two cross links and $m-2$ same-class links. Hence $\operatorname{Tr}(S_0^uS_h^v)\ge L_m$.

For positive contractions, telescoping powers in trace norm gives an absolute deletion error at most $(u+v)\tau_T$ on replacing $S$ by $Q$. No operator monotonicity of noncommuting powers is used. For the original ridge deletion and $u,v\ge2$, functional calculus within each class gives
$$
 0\le\operatorname{Tr}(Q_0^uQ_h^v)
   -\operatorname{Tr}((Q_0^>)^u(Q_h^>)^v)
 \le[p^{u-1}+p^{v-1}]\operatorname{Tr}(Q_0Q_h)
 \le2R^{2B}e^{-2ET}.
$$
Use $t_{ij}^>\ge t_{i+1,j+1}^>$ for the lower bound (109.5); the upper bound is the original bare overlap bound. Under (109.6), $\log L_m=-ET-o(T)$ uniformly in the required range, whereas both deletion errors have strictly faster rates. Finally the commuting left and right multiplication operators give (109.8): retain $t_{k0}^>$ for its lower bound and use $(2+p)^kR^{2B}e^{-ET}$ for its upper bound. Positivity was used before Fourier deletion, with the actual signed source recovered by exact trace identities. $\square$

### 109.3. Actual frame tests require exponential total weight

**Theorem 109.2 (Raw and normalized physical parameter tests).** In a fixed original sector let $\Xi_\delta$ be any finite positive measure on actual class-$\delta$ frames, of mass $M_\delta$. Define
$$
 B_\Xi=\int|\Pi_\epsilon v_{M,z}\rangle\langle\Pi_\epsilon v_{M,z}|\,d\Xi_\delta(M),
 \quad S_\Xi=W_\delta^*B_\Xi W_\delta,\quad L_T^{\rm raw}=2(T+1)R^9.
$$
On the ENTIRE original central label space,
$$
 S_\Xi\preceq L_T^{\rm raw}M_\delta(G_\delta^2+d_{\delta,\nu}G_\delta).
\tag{109.9}
$$
For any nonzero original class spectral band $P$ with $0<G_\delta|_P\preceq t_T I$, put $A_P=PG_\delta P$. If $PS_\Xi P\succeq\eta_T A_P$ with $\eta_T>0$, necessarily
$$
 M_\delta\ge\frac{\eta_T}{L_T^{\rm raw}(t_T+d_{\delta,\nu})}.
\tag{109.10}
$$
In particular, for $t_T=e^{-\xi T+o(T)}$, fixed $0<\xi<E$, and $\eta_T=e^{-o(T)}$, this is $M_\delta\ge e^{\xi T-o(T)}$. Subexponential positive total weight cannot norm that band with subexponential loss.

*Proof.* The full feature on one orientation has at most $2d_\epsilon+1\le T+1$ Fourier labels. Writing it as its full weighted synthesis times the angular evaluation vector gives evaluation norm squared $(2d_\epsilon+1)/w_{\delta,\sigma}\le2(T+1)$. Hence $|F\rangle\langle F|\preceq2(T+1)S_\delta$. Passing to the physical vector costs at most $R^9$. Integrating and using $S_\delta=Q_\delta+\Delta_\delta$ gives
$$
 W_\delta^*S_\delta W_\delta
 =G_\delta^2+W_\delta^*\Delta_\delta W_\delta
 \preceq G_\delta^2+d_{\delta,\nu}G_\delta,
$$
proving (109.9). Compress by the SAME spectral projection $P$ and use $PG_\delta^2P\preceq t_TA_P$. Pair with any positive-energy vector to prove (109.10). Since $d_{\delta,\nu}\le\tau_T$ and $\Gamma>E>\xi$, its denominator has rate $\xi$ up to subexponential factors. Under (109.4), $\|\Pi_\epsilon v_{M,z}\|^2\ge(a/9)^B/128$ uniformly in actual frames. Normalizing each TEST vector therefore multiplies the right side of (109.9) by at most $128(9/a)^B=e^{o(T)}$ and preserves the weight-rate lower bound. This does not normalize the physical experiment. $\square$

The scope is positive mixtures of parameter-frame vectors. It excludes neither §108's placement probes nor signed Fourier combinations nor arbitrary word-space tests. A unit Fourier column may require exponentially large signed angular coefficients; (109.10) is not a lower bound on its norming efficiency.

### 109.4. A binding finite Fourier test and the exact open estimate

**Proposition 109.3 (Normalized-Fourier sufficient comparison).** On the actual retained Fourier/orientation coordinates put $J_\delta=\operatorname{diag}(G_\delta)$. A zero diagonal coordinate may be omitted because positivity of the FULL joint Gram forces its entire row, including $D$, to vanish. Suppose exact Hermitian comparisons on the remaining coordinates give $G_\delta\succeq\eta_\delta J_\delta$, with $0<\eta_\delta\le1$ and $\eta=\min(\eta_0,\eta_h)$. For $\mathcal L_pX=AX+XC+pX$ on the unprojected original matrix space,
$$
 \begin{aligned}
 K_p&=\langle D,\mathcal L_p^{-1}D\rangle_{\rm HS}\\
 &\le\sum_{k,l}\frac{|D_{kl}|^2}{\eta(J_{0,kk}+J_{h,ll})+p}
 \le\eta^{-1}\sum_{k,l}\frac{|D_{kl}|^2}{J_{0,kk}+J_{h,ll}+p}.
 \end{aligned}
\tag{109.11}
$$
Quadratic-form inverse order proves the first inequality, and $\eta\le1$ proves the second. The normalized matrix $J_\delta^{-1/2}G_\delta J_\delta^{-1/2}$ is exactly the Gram of the normalized physical Fourier columns. Its lower bound requires all complex off-diagonal entries and original orientation interactions. Nonzero column dependencies can make a positive $\eta$ impossible; it is a hypothesis, not a consequence of normalization. This is an unprojected comparison, never a compression of an inverse.

Thus $\eta\ge e^{-o(T)}$ and a rate-$E$ upper bound on the final scalar score in (109.11), uniformly over original sectors, would suffice for the missing energy bound through the existing transfer. Neither asymptotic requirement is established by column tails or (109.7)–(109.8).

More intrinsically, retain exactly §106.2's bands
$$
 P_{\delta,\nu,j}=\mathbf1_{(2^{-j-1},2^{-j}]\cap(p,1]}(G_{\delta,\nu}),
 \quad 0\le j\le\lfloor ET/\log2\rfloor,\quad
 Z_{\nu,j,l}=\|P_{0,\nu,j}D_\nu P_{h,\nu,l}\|_{\rm F}^2.
$$
The exact remaining obstruction is the unproved estimate
$$
 \max_{\nu,j,l}2^{\min(j,l)}Z_{\nu,j,l}\le e^{-ET+o(T)}
\tag{109.12}
$$
with one remainder uniform over sectors and bands on the specified sequence. The corresponding band contribution to $K_p^>$ lies between $2^{\min(j,l)}Z/3$ and $2^{\min(j,l)+1}Z$. There are only $e^{o(T)}$ terms, so (109.12) is equivalent to $K_p^>\le e^{-ET+o(T)}$. At depth $\xi T$, it asks for $Z\le e^{-(E+\xi)T+o(T)}$; the flat global positive-moment rates supply no such localization. Nor does Theorem 109.2 establish capture of this signed source by §108's placement tests. No desired exponent or physical exponent defect follows here. If the missing bound is proved, §§90–94,106 give the original collective minimax exponent $E$ and $F_\pi(e^{-sT})\le e^{-(E+s)T+o(T)}$ for the allowed independent priors; this is not a matching equality for each prior pair.

### 109.5. A generic Gram ambiguity, explicitly outside the MPS model

For comparison ONLY, fix $0<\xi<E/2$, nonnegative integers $d=o(T)$, $m=d+1$, $t=e^{-\xi T}$, $c=p=e^{-ET}$ and $u=1/[m(m+1)]$. Set $\lambda_i=t+iu/2$, $x_i=2\lambda_i+p$ for $0\le i\le m$, and $w_i^{\rm ev,od}=c\binom mi/2^{m-1}$ on the indicated parity, zero otherwise. Both comparison problems have $A=C=\operatorname{diag}(\lambda_i)$ and $D_{\rm ev,od}=\operatorname{diag}(\sqrt{w_i^{\rm ev,od}})$. Eventually $w_i\le c\le t^2\le\lambda_i^2$, so their joint Grams are positive, all class eigenvalues exceed the same ridge $p$, and each class trace is $(m+1)t+1/4<1$. Source-free mutually orthogonal directions can complete both class traces to one with identical spectra in the two problems.

These Grams have finite syntheses: in disjoint two-dimensional spaces take $U_i=\sqrt{\lambda_i}e_i$ and $V_i=\sqrt{\lambda_i}[(\sqrt{w_i}/\lambda_i)e_i+\sqrt{1-w_i/\lambda_i^2}f_i]$. Finite differences give identical bivariate moments through total degree $d$ and identical Sylvester moments through degree $d$, exactly. Yet $K_{\rm ev}=e^{-(E-\xi)T+o(T)}$, $K_{\rm od}=e^{-ET+o(T)}$, with the strictly positive exact gap
$$
 K_{\rm ev}-K_{\rm od}
 =\frac{c\,m!u^m}{2^d\prod_{i=0}^m(2t+p+iu)}>0.
\tag{109.13}
$$
Indeed $c/[2^d(2t+p)]\le K_{\rm ev}\le c/(2t+p)$ and $c/(2t+1/(m+1)+p)\le K_{\rm od}\le c/u$ give these rates; partial fractions give (109.13). At the common floor $q=t$, $\sum_i t^2w_i/x_i^2$ has rate $E$ for the even pair and $E+2\xi$ for the odd pair: use the even zero atom and, for the odd pair, $u\le x_i\le2t+1/(m+1)+p$. Thus generic positivity, identical class spectra and these exact truncated moments do not determine the inverse or floor rate. These are NON-MPS comparison syntheses, not actual physical frames, not a match to the actual MPS moment values, and not a counterexample to the physical $E+s$ target.

**Source and verification.** This repo-derived append adapts `../mps/proof.txt` (SHA-256 `5bde77616a1435159cb963ae677ace8a8e919af4991e092c8947d2742daa6a03`) and `../mps/cross_band_replay.py` (`6e5dd81f74ded9747cfdf0728fa5e40fab455ed80016ecae1298febd46c1023a`), checked against the preserved pinned excerpts and `source-pins.json`. The drafting agent audited the proofs sequentially and reran the replay functions without writing their outputs; every reconstructed result matched the preserved JSON and imported-code hashes. Exact $\mathbb Q(i,\sqrt3)$ checks cover 42 physical bivariate moments, 24 Sylvester expansions, and normalized-Fourier comparisons with dyadic exponents $(11,1)$ and $(12,14)$ on supplies $(8,8)$ at $h=1$ and $(10,1,2)$ at $h=1/2$. The source's global orientation factor is restored in EVERY squared expression, respectively $1/2$ and $1/4$; signed and nonreal entries are retained. A literal $T=5$ shared-parity reconstruction and separately labelled rational NON-MPS degrees $1,3,5,8$ also replayed exactly.

The physical replay uses identity projections on its finite original labels and diagnostic ridges $0,1/1000$, not $e^{-ET}$; these fixtures have no nonempty original above-ridge bands. They verify finite identities and (109.11)'s certificates, not (109.7)'s asymptotics or (109.12). The asymptotic theorems rest on the displayed analytic proofs. No independent external reviewer, literature priority, Lean/kernel verification, official acceptance or solved $E+s$ exponent is claimed. Only this durable append was created; no Git or Lean mutation, build, worktree, PR, external message, download or disposable tree was made.

## 追加锚（本行以下为增补区）

## 110. Exponential ill-conditioning of the original central Fourier synthesis

This append gives a physical obstruction to the uniform subexponential normalized-Fourier hypothesis proposed after (109.11). At fixed $h=1$, six true stationary blocks already give an injective original central synthesis whose normalized Fourier Gram has an exponentially small positive eigenvalue. Explicit coherent packets of these columns remain nearly collinear after the original above-ridge physical projection. Proposition 109.3, in §109.4, remains a valid conditional finite comparison; the new result rules out its proposed uniform subexponential coercivity hypothesis. The source-weighted estimate (109.12) and the original $E_{\rm pair}+s$ floor target remain open.

### 110.1. One original sector and its unchanged signed source

**Definition 110.1 (The six-block physical sequence).** Fix $h=1$, $r=1/75$, $a=24/25$, $R=79/72$, $E=E_{\rm pair}(1)$ and the original independent probability Haar priors. For each positive integer $L$, take

$$
 T=6L,\qquad \mathcal S_L=(L,L,L,L,L,L),\qquad
 z=((0,0),(0,0),(1,1),(1,1),(2,2),(2,2)),\qquad
 \epsilon=0\in\mathbb F_2^9.
\tag{110.1}
$$

An edge $(i,j)$ means $j\to i$. One physical frame is shared throughout all six blocks under each hypothesis. The sector is realizable for every $L$: repeat any closed length-$L$ path in each equal-endpoint pair. Keep the original path amplitude $3^{-3}\prod_e\sqrt{M_e}^{\,n_e}$, every legal-path multiplicity $N_z(n)$ and the sole stationary squared factor $3^{-6}=1/729$. The global parity weight is $\alpha_0=1$. The two null circles each have mass $1/2$, and the merged $h=1$ alternative circle has mass one; angular mass on each circle is $d\theta/(2\pi)$. No endpoint or parity substate is normalized, and both null orientations occupy the same physical sector.

Use exactly Definition 94.1's chart. With $\omega=e^{2\pi\mathrm i/3}$, $P=\mathbf1\mathbf1^{\mathsf T}/3$, $C=P+r(I-P)$, $\mathsf A_{ij}=r\omega^{i+j}/6$ and $\mathsf B=r(uv^{\mathsf T}-vu^{\mathsf T})/2$, where $u_j-\mathrm i v_j=\sqrt{2/3}\,\omega^j$, it is

$$
 q_{\delta,\sigma,ij}(\zeta)
 =C_{ij}+\sigma(1-\delta)\mathsf B_{ij}
 +(1+\delta)(\mathsf A_{ij}\zeta+\overline{\mathsf A}_{ij}\zeta^{-1}).
\tag{110.2}
$$

In particular the alternative, with its duplicate orientation merged, is

$$
 q_{1,ij}(\zeta)=C_{ij}
 +\frac{\omega^{i+j}\zeta+\omega^{-i-j}\zeta^{-1}}{225},
 \qquad C_{ii}=\frac{77}{225},\quad C_{ij}=\frac{74}{225}\ (i\ne j).
\tag{110.3}
$$

For an even aggregate count vector $n$, its full alternative coefficient feature is

$$
 f(\zeta)[n]=3^{-3}\sqrt{N_z(n)}\prod_e q_{1,e}(\zeta)^{n_e/2}
 =\sum_{k=-T/2}^{T/2}a_k\zeta^k.
\tag{110.4}
$$

Use the ORIGINAL cutoffs and surviving-index convention of §§92–94:

$$
 n_0=\lceil T/18000\rceil,\qquad n_1=\lceil T/9000\rceil,\qquad
 I_\delta=\{k\in\mathbb Z:|k|\le n_\delta\}
 \cap[-T/2+2,T/2-2].
\tag{110.5}
$$

Thus the four distinct extreme indices $T/2,T/2-1,-T/2,-T/2+1$ are deleted before the central restriction. Empty low-degree spaces retain Definition 94.1's convention. Eventually $I_\delta=[-n_\delta,n_\delta]\cap\mathbb Z$. Let $W_0$ include both null orientations with their original $1/\sqrt2$ column factors, and let $W=W_1$ have columns $a_k$, $k\in I_1$. Write

$$
 Q_\delta=W_\delta W_\delta^*,\qquad
 G_\delta=W_\delta^*W_\delta,\qquad G=G_1=W^*W,\qquad
 J=\operatorname{diag}(G),\qquad D=W_0^*W.
\tag{110.6}
$$

These are the original blocks of the same joint Gram $[W_0\ W]^*[W_0\ W]$, including all same-class and cross-orientation interactions.

**Proposition 110.2 (Exact source and physical modulus transfer).** On the single $512$-state memory of Proposition 94.2, let

$$
 \begin{aligned}
 R_e(x)e_\eta&=x_e^{\eta_e}e_{\eta\mathbin\oplus e},\qquad
 \mathcal T(x)_{ij}=R_{(i,j)}(x),\\
 \Psi_{z,0}(x)&=e_0^*\left[\prod_{b=1}^6
       (\mathcal T(x)^L)_{v_bv_b}\right]e_0,
 \qquad (v_1,\ldots,v_6)=(0,0,1,1,2,2).
 \end{aligned}
$$

The original signed cross source is exactly

$$
 D_{(\sigma,k),l}
 =\frac1{729\sqrt2}[\zeta^{-k}\xi^l]\,
 \Psi_{z,0}\big((q_{0,\sigma,e}(\zeta)q_{1,e}(\xi))_e\big),
 \qquad \sigma=\pm1,\quad k\in I_0,\quad l\in I_1.
\tag{110.7}
$$

For $t=11/10$ and real $\theta$, set $K_{\theta,ij}=|q_{1,ij}(t e^{\mathrm i\theta})|$. Let $H_{v,\eta}(\theta)$ be the sum of $K_\theta$ path products over one genuine length-$L$ path from $v$ to $v$ with directed-count parity $\eta$. Then

$$
 \begin{aligned}
 \|f(t e^{\mathrm i\theta})\|^2
 &=3^{-6}\sum_{\eta_1\oplus\cdots\oplus\eta_6=0}
                  \prod_{b=1}^6H_{v_b,\eta_b}(\theta),\\
 3^{-6}512^{-3}\prod_{v=0}^2[(K_\theta^L)_{vv}]^2
 &\le\|f(t e^{\mathrm i\theta})\|^2
 \le3^{-6}\prod_{v=0}^2[(K_\theta^L)_{vv}]^2.
 \end{aligned}
\tag{110.8}
$$

In particular, for each of the two fixed angles $\theta=0,\pi/3$, there are positive constants independent of $L$ such that, for all sufficiently large $L$,

$$
 c_\theta\rho(K_\theta)^T
 \le\|f(t e^{\mathrm i\theta})\|^2
 \le C_\theta\rho(K_\theta)^T.
\tag{110.9}
$$

*Proof.* Successive uses of an edge in $R_e$ have weights $1,x_e,1,x_e,\ldots$. The same memory crosses all six true blocks, so its terminal zero state selects precisely the globally even aggregate counts. Proposition 94.2 gives (110.7), including the NEGATIVE first Fourier index and the original null-circle factor $1/\sqrt2$. This formula retains all complex signs and phases.

For (110.8), the squared modulus of a coordinate in (110.4) is $3^{-6}N_z(n)\prod_e K_{\theta,e}^{n_e}$. Expand the count multiplicity into the actual legal path tuples and group them by their six local parity masks. This is a proof decomposition, with no added measurement, local parity conditioning or preparation. For the upper bound forget the global parity restriction. For the lower bound retain tuples having equal parity in each equal-endpoint pair. Their contribution is $3^{-6}\prod_v\sum_\eta H_{v,\eta}^2$. Since there are at most $512$ masks and $\sum_\eta H_{v,\eta}=(K_\theta^L)_{vv}$, Cauchy–Schwarz gives the lower bound. Each $K_\theta$ is a fixed strictly positive $3\times3$ matrix, so its diagonal powers are bounded above and below by positive multiples of $\rho(K_\theta)^L$ for large $L$. This proves (110.9). The modulus transfer computes a same-class norm; it does not replace the signed source (110.7) by a positive matrix. $\square$

### 110.2. An exact Perron certificate inside the original cutoff

**Lemma 110.3 (Strict angular Perron gap).** Put $u=t+t^{-1}=221/110$, $v=t-t^{-1}=21/110$ and

$$
 \begin{gathered}
 x=\frac{77+u}{225},\qquad w=\frac{74+u}{225},\\
 y_0=\frac{\sqrt{(154-u)^2+3v^2}}{450},\qquad
 z_0=\frac{\sqrt{(148-u)^2+3v^2}}{450},\\
 s_0=\frac{\sqrt{(154+u)^2+3v^2}}{450},\qquad
 b_0=\frac{77-u}{225},\quad c_0=\frac{74-u}{225},\quad
 d_0=\frac{\sqrt{(148+u)^2+3v^2}}{450}.
 \end{gathered}
$$

The exact matrices and their Perron roots are

$$
 \begin{gathered}
 K_{\rm high}=K_0=
 \begin{pmatrix}x&z_0&z_0\\z_0&y_0&w\\z_0&w&y_0\end{pmatrix},\qquad
 K_{\rm low}=K_{\pi/3}=
 \begin{pmatrix}s_0&c_0&d_0\\c_0&s_0&d_0\\d_0&d_0&b_0\end{pmatrix},\\
 \rho_{\rm high}
 =\frac{x+y_0+w+\sqrt{(x-y_0-w)^2+8z_0^2}}2,\\
 \rho_{\rm low}
 =\frac{s_0+c_0+b_0+\sqrt{(s_0+c_0-b_0)^2+8d_0^2}}2.
 \end{gathered}
\tag{110.10}
$$

They satisfy the strict rational enclosures

$$
 \begin{aligned}
 1.000001642415099&<\rho_{\rm high}<1.000001642415100,\\
 1.000001598970007&<\rho_{\rm low}<1.000001598970008.
 \end{aligned}
\tag{110.11}
$$

Every terminating decimal here denotes an exact rational number. Consequently

$$
 \Delta:=\log(\rho_{\rm high}/\rho_{\rm low})
 >\frac{43445091}{1000001642415099}>\frac1{25000000}.
\tag{110.12}
$$

*Proof.* Substitute (110.3) at $t$ and $t e^{\mathrm i\pi/3}$ and square each entry modulus. This gives the two matrices in (110.10). Their positive Perron eigenvectors have forms $(a,b,b)$ and $(a,a,b)$, respectively; the indicated two-dimensional restrictions give the displayed radical formulas. The supplied exact replay brackets each square root by rational endpoints using integer square roots at denominator $10^{60}$ and checks the enclosing squares by integer arithmetic. Its outward enclosures imply (110.11); all $18$ entrywise squared-modulus identities are also checked exactly. Finally $\log(A/B)\ge1-B/A$ for $A\ge B>0$. Insert the lower bound for $\rho_{\rm high}$ and upper bound for $\rho_{\rm low}$ from (110.11). Their numerator difference at common denominator $10^{15}$ is $43445091$, giving (110.12) by rational comparison. $\square$

**Lemma 110.4 (The original central deletion preserves both growth rates).** Set $n=n_1=\lceil T/9000\rceil$, $y=\log(11/10)$, and define actual central-column combinations

$$
 x_\theta[k]=t^k e^{\mathrm i k\theta},\qquad
 F_\theta=W x_\theta=\sum_{|k|\le n}a_k t^k e^{\mathrm i k\theta}.
\tag{110.13}
$$

For all sufficiently large $L$, these use precisely the original surviving central labels, and

$$
 \begin{gathered}
 \|f(t e^{\mathrm i\theta})-F_\theta\|
 \le C e^{-T/80000}\quad\hbox{uniformly in real }\theta,\\
 c\rho_{\rm high}^T\le\|F_0\|^2\le C\rho_{\rm high}^T,\qquad
 c\rho_{\rm low}^T\le\|F_{\pi/3}\|^2\le C\rho_{\rm low}^T.
 \end{gathered}
\tag{110.14}
$$

*Proof.* Use Lemma 93.1 with $Y=2/5$, the alternative class and the original weights $\alpha_0=w_1=1$. The estimates in Theorem 93.2 give

$$
 a_*=597/625,\qquad
 \log(1+g_1(Y))\le\overline g
 :=\frac{81r^2}{400a_*}=\frac3{79600},\qquad
 \sum_k\|a_k\|^2e^{\pm2kY}\le C e^{\overline g T}.
$$

The summed-sector estimate bounds this one original sector because all summands are nonnegative. Cauchy–Schwarz and the geometric sum on each tail, using $0<y<1/10<Y$, yield

$$
 \left\|\sum_{|k|>n}a_k t^k e^{\mathrm i k\theta}\right\|
 \le C\exp\!\left[\left(\frac{\overline g}2
                          -\frac{Y-y}{9000}\right)T\right].
$$

The exact rational slack is

$$
 \frac{2(Y-y)}{9000}-\overline g
 >\frac1{15000}-\frac3{79600}
 =\frac{173}{5970000}>\frac1{40000}.
\tag{110.15}
$$

This proves the absolute norm bound in (110.14). The extreme Laurent deletions in (110.5) are outside the central interval eventually. Since $\rho_{\rm high}>\rho_{\rm low}>1$, the exponentially decaying absolute tail cannot alter either two-sided growth bound (110.9). Thus (110.14) follows. Complex evaluation specifies coefficients of literal physical columns; it introduces no new complex transition matrix or physical frame. $\square$

### 110.3. Exponential failure of normalized-Fourier coercivity

**Theorem 110.5 (An injective central Gram with an exponential defect).** On the sequence and sector of Definition 110.1, $J$ is positive definite and

$$
 \eta_T:=\lambda_{\min}(J^{-1/2}GJ^{-1/2})>0
 \qquad(L\ge29).
$$

There is a constant $C>0$, independent of $L$, such that for all sufficiently large $L$,

$$
 0<\eta_T\le CT e^{-\Delta T},\qquad
 \Delta=\log(\rho_{\rm high}/\rho_{\rm low})>1/25000000.
\tag{110.16}
$$

Thus no uniform subexponential lower bound for the normalized original central Fourier Grams can hold over the original physical sectors.

*Proof.* Include all six eligible blocks in §106's adaptive set. Theorem 107.1 applies for $L\ge29$, since its retained-degree threshold is

$$
 n_*=\left\lfloor\frac{T-4-19\cdot6}{2}\right\rfloor-3=3L-62,
$$

and both central cutoffs in (110.5) lie below it. Its original joint injectivity implies $G\succ0$, hence $J\succ0$ and $\eta_T>0$. This uses the theorem's actual length and cutoff hypotheses, with the merged alternative circle; an exact short-supply kernel is not being used.

The normalized-Gram variational identity is

$$
 \eta_T=\min_{x\ne0}\frac{\|Wx\|^2}{x^*Jx}.
$$

For the tests (110.13) the denominator

$$
 B_T=x_\theta^*Jx_\theta
     =\sum_{|k|\le n}\|a_k\|^2t^{2k}
$$

does not depend on $\theta$. With $m=2n+1$, Cauchy–Schwarz gives $\|F_0\|^2\le mB_T$. Taking $x=x_{\pi/3}$ and applying Lemma 110.4 yields

$$
 \eta_T\le\frac{\|F_{\pi/3}\|^2}{B_T}
 \le m\frac{\|F_{\pi/3}\|^2}{\|F_0\|^2}
 \le C(2n+1)(\rho_{\rm low}/\rho_{\rm high})^T.
$$

Since $n=O(T)$, this is (110.16). More explicitly, the unit coefficient vector $b_T=J^{1/2}x_{\pi/3}/\sqrt{B_T}$ satisfies $\|WJ^{-1/2}b_T\|^2\le CT e^{-\Delta T}$. The defect belongs to the normalized actual columns with all complex mutual interactions retained. $\square$

### 110.4. Explicit physical packets and the original above-ridge projection

**Theorem 110.6 (Nearly collinear packets survive the actual ridge).** For $j=0,1,2$ define the physical packets of original central columns

$$
 U_j=\sum_{\substack{|k|\le n\\k\equiv j\ (6)}}t^k a_k,
 \qquad
 V_j=\sum_{\substack{|k|\le n\\k\equiv j+3\ (6)}}t^k a_k.
\tag{110.17}
$$

Choose $j_T$ maximizing $\|U_j+V_j\|^2$ among these three choices, taking the smallest $j$ in a tie, and put $U_T=U_{j_T}$, $V_T=V_{j_T}$. For a constant $C>0$ independent of $L$, eventually both packets are nonzero and

$$
 \|U_T-V_T\|^2\le C e^{-\Delta T}\|U_T+V_T\|^2,
 \qquad
 \operatorname{Re}\left\langle\frac{U_T}{\|U_T\|},
                             \frac{V_T}{\|V_T\|}\right\rangle
 \ge1-C e^{-\Delta T}.
\tag{110.18}
$$

Let $p=e^{-ET}$ and use the ORIGINAL projections

$$
 \Pi_1^>=\mathbf1_{(p,1]}(Q_1),\qquad
 P_\delta^>=\mathbf1_{(p,1]}(G_\delta).
\tag{110.19}
$$

The same conclusions hold, with a changed constant, for $\Pi_1^>U_T$ and $\Pi_1^>V_T$, using the same selected $j_T$. This is a statement on the original physical spectral support; it does not identify either packet as an eigenvector or place it in one dyadic spectral band.

*Proof.* Cyclically relabel the three vertices and permute the three equal-endpoint block pairs back to the order in (110.1). This is a genuine unitary on this physical sector and its count-average representation. The exact chart identity

$$
 q_{\delta,\sigma,i+1,j+1}(\zeta)
 =q_{\delta,\sigma,ij}(\omega^2\zeta)
$$

has indices modulo three and holds for both null orientations and the alternative. The $a_k$ consequently belong to distinct unitary eigenspaces when their indices are distinct modulo three, so $\langle a_k,a_l\rangle=0$ unless $k-l\in3\mathbb Z$. Only this discrete physical symmetry is used. In particular,

$$
 F_0=\sum_{j=0}^2(U_j+V_j),\qquad
 F_{\pi/3}=\sum_{j=0}^2e^{\mathrm i j\pi/3}(U_j-V_j),
$$

and the three summands in either sum are mutually orthogonal. Therefore

$$
 \|U_T+V_T\|^2\ge\|F_0\|^2/3,\qquad
 \|U_T-V_T\|^2\le\|F_{\pi/3}\|^2.
$$

Lemma 110.4 proves the first inequality in (110.18). If its relative bound is $\varepsilon_T=C e^{-\Delta T}$, then

$$
 \min(\|U_T\|,\|V_T\|)
 \ge\tfrac12(1-\sqrt{\varepsilon_T})\|U_T+V_T\|.
$$

Thus both packets are nonzero eventually. For $\varepsilon_T\le1/4$, the triangle inequality and $|\|U_T\|-\|V_T\||\le\|U_T-V_T\|$ give

$$
 \left\|\frac{U_T}{\|U_T\|}-\frac{V_T}{\|V_T\|}\right\|
 \le8\sqrt{\varepsilon_T},\qquad
 1-\operatorname{Re}\left\langle\frac{U_T}{\|U_T\|},
                                  \frac{V_T}{\|V_T\|}\right\rangle
 \le32\varepsilon_T.
$$

For the ridge assertion, functional calculus of the SAME synthesis gives $\Pi_1^>W=WP_1^>$ and, for every coefficient vector $c$,

$$
 \|(I-\Pi_1^>)Wc\|^2\le p\|c\|^2.
\tag{110.20}
$$

Each test $x_\theta$, each packet coefficient vector, and the sum of the two selected packet coefficient vectors has squared coefficient norm at most

$$
 \sum_{|k|\le n}t^{2k}\le C e^{T/45000},
$$

because $y=\log t<1/10$. Theorem 55.1 supplies the unchanged pair lower bound $E\ge2/49375>1/45000$. The absolute squared loss in (110.20) is therefore at most

$$
 C e^{-(2/49375-1/45000)T}
 =C e^{-13T/711000}.
\tag{110.21}
$$

Meanwhile $\|U_T+V_T\|^2\ge c\rho_{\rm high}^T$. Since $\Pi_1^>$ is orthogonal, its projected squared sum norm is this norm minus its squared loss, and remains at least a positive constant times $\rho_{\rm high}^T$. Projection can only decrease the difference norm. Their ratio therefore still satisfies (110.18), which also gives eventual nonvanishing and the unit-normalization conclusion after projection. The discrete unitary commutes with $Q_1$ and its spectral projections, although no continuous angle-shift covariance is required. $\square$

The coefficient test itself also has a precise Rayleigh scale. The geometric sum gives $\|x_{\pi/3}\|^2=\exp(2yT/9000+O(1))$, so Lemma 110.4 implies

$$
 \frac{\|Wx_{\pi/3}\|^2}{\|x_{\pi/3}\|^2}
 =e^{-\xi T+O(1)},\qquad
 \xi=\frac{2\log(11/10)}{9000}-\log\rho_{\rm low},\qquad
 \frac1{60000}<\xi<\frac1{45000}<E.
\tag{110.22}
$$

Indeed $\log(11/10)>1/11$ and (110.11) gives $\log\rho_{\rm low}<\rho_{\rm low}-1<1/500000$, whence $\xi>1/49500-1/500000=901/49500000>1/60000$. The upper bound uses $\log(11/10)<1/10$ and $\rho_{\rm low}>1$. This Rayleigh scale is above the ridge, but a Rayleigh quotient does not locate a vector in one spectral band. The packets in (110.17) are coherent combinations of two residue classes; no assertion that two individual original columns become collinear is made.

### 110.5. The signed source cancels with the packets; the weighted band remains open

**Proposition 110.7 (Actual source cancellation and the limit of the obstruction).** Let $u_T,v_T$ be the coefficient vectors defining $U_T,V_T$ in (110.17), with their exact real positive weights $t^k$. Then the signed source (110.7) satisfies

$$
 \begin{aligned}
 D(u_T-v_T)&=W_0^*(U_T-V_T),\\
 \|D(u_T-v_T)\|^2
 &\le\|U_T-V_T\|^2
 \le C e^{-\Delta T}\|U_T+V_T\|^2.
 \end{aligned}
\tag{110.23}
$$

For the original TWO-SIDED projected source $D^>=P_0^>DP_1^>$, one likewise has

$$
 \begin{aligned}
 \|D^>(u_T-v_T)\|^2
 &\le\|WP_1^>(u_T-v_T)\|^2\\
 &\le C e^{-\Delta T}\|WP_1^>(u_T+v_T)\|^2.
 \end{aligned}
\tag{110.24}
$$

*Proof.* The identity in (110.23) is $D=W_0^*W$. Since the original $Q_0=W_0W_0^*$ is a positive contraction, $\|W_0^*y\|\le\|y\|$. This proves (110.23). Insert the actual spectral projections on both sides of this identity and use that they are contractions. Theorem 110.6 then gives (110.24). No entrywise modulus or replacement positive source is used. $\square$

The theorem disproves a uniform subexponential normalized-Fourier lower comparison already in the alternative class of this genuine joint Gram. It preserves the injectivity and disjoint-support conclusions of §107, the placement-probe conclusions of §108, the moment and positive-frame-test statements of §109, and the conditional finite comparison of Proposition 109.3. Equations (110.23)–(110.24) exhibit compensating cancellations in the actual source, so the Gram defect alone supplies neither a slower physical exponent nor a physical counterexample to the original floor target.

Precisely, keep §109's original bands and projected-source masses

$$
 \begin{gathered}
 P_{\delta,\nu,j}
 =\mathbf1_{(2^{-j-1},2^{-j}]\cap(p,1]}(G_{\delta,\nu}),\qquad
 0\le j\le\lfloor ET/\log2\rfloor,\\
 Z_{\nu,j,l}=\|P_{0,\nu,j}D_\nu P_{1,\nu,l}\|_{\rm F}^2.
 \end{gathered}
$$

Neither

$$
 \max_{\nu,j,l}2^{\min(j,l)}Z_{\nu,j,l}\le e^{-ET+o(T)}
\tag{110.25}
$$

nor a strict physical violation of that estimate is proved here. As in (109.12), one remainder must be uniform over sectors and bands on the specified sparse sequence. The particular obstruction (110.16) is proved at fixed $h=1$ on (110.1); it is not a theorem about every contrast, every sparse supply or non-Haar coefficient priors. The original source-weighted energy and $F_\pi(e^{-sT})\le e^{-(E_{\rm pair}+s)T+o(T)}$ target, including the requested interval $0<s\le E_{\rm pair}-g$ in the notation of the existing floor problem, remain unresolved by this append. No new value of $g$ is asserted. The existing transfer to allowed independent Borel priors remains conditional on its original energy hypothesis, and does not become a matching equality for every fixed prior pair. The parent-gap guarantee and original positive-real physical family are unchanged. A useful comparison may retain the signed source geometry or use packet or block preconditioning; independent column normalization with uniform subexponential loss is unavailable.

### 110.6. Source, exact replay, provenance and verification boundary

**Source and literature status.** This is a `repo-derived` append adapting the local research note *Exponential ill-conditioning of the actual central Fourier columns*, dated 10 December 2026, at `../mps/proof.txt` relative to the drafting directory. Its SHA-256 is `4a30ad4f79c80714bf6fa21acf2fea18d1aabcc16ea2e2be95702ca0d5bc66d1`. The supplied proof records research Theory pin `634fd959672d107a9d245a7db8196cda17c8a147`; drafting read the requested shared checkout `/Users/macstudio/omega/trureturing-source-theories` at `01a30edfd447a84cc9c557d145f9e78c822be673` without mutation. All THREE complete Theory-volume byte digests at the drafting pin equal the digests recorded in the research input `../mps/source-pins.json`: base volume `b12ee8e95bb276fce600b453f83b969bd26cba49f227ff32440dc4d0eaea67d9`, Continuation I `76e3a6dbb3b46133c8eb25fc9a849a78c541cbe96c16915f0e7fb0af0602fd5d`, and this Continuation II before appending `7a7ad59fe9fca5428f6f8edb6fe5a6ce9779fc13dbd67570bb4b6c68974b1233`. Thus the different commit labels do not conceal a change to §§55,93–94,106–109. The source's preceding research proof at `../../petz-rare-flag-and-mps-dec10/mps/proof.txt` remains an attributed input recorded by its pin file; this append does not reassign its authorship. No external literature search or priority claim is made.

**Exact certificate.** The supplied replay is `../mps/normalized_fourier_obstruction.py`, SHA-256 `337c32e51d778cc1fb171a937793b083b1bd7af1222e893b40cf522fa41a6308`. Its preserved `../mps/normalized-fourier-replay.json` has SHA-256 `87a3d882c657ca724d327ec1f8e4dab4063175c43b5cdcceffee3418a14905fa`. The drafting worker imported the replay with bytecode disabled, called its certificate functions without calling its output-writing main, and reconstructed EVERY field of that JSON exactly, including the hashes of its two imported research-code dependencies. The checks cover the rational Perron enclosures and log-gap certificate, $18$ modulus identities, $27$ exact cyclic chart identities, the tail and ridge slacks, and four actual signed-source controls at supplies $(1,1,1,1,1,1)$ and $(2,2,2,2,2,2)$, with endpoints (110.1), one global even mask, stationary factor $1/729$ and both null orientations.

These small controls evaluate the FULL coefficient pairing, before the extreme or central deletions. Specifically they compare a literal shared-memory evaluation of $\langle f_{0,\sigma}(t),f_1(t e^{\mathrm i\pi/3})\rangle$ with an independent legal aggregate-count dynamic program, then restore the original source factor $1/\sqrt2$. The stored field basis is $(1,\mathrm i,\sqrt3,\mathrm i\sqrt3)$; the length-two controls have a nonzero $\mathrm i\sqrt3$ component, which is retained. They are not assertions of nonempty central or above-ridge bands at these small sizes. Their peak shared-memory state set has $56$ cells and their largest independent aggregate-count control has $189$ rows. No large-$T$ Gram, floating spectral eigensolver, Sylvester inverse or exponential path enumeration is used. The asymptotic claims rest on (110.8)–(110.24), rather than extrapolation from the finite probes. The proof's preliminary floating exploration is not used as certificate evidence.

**Independent review.** A separate Codex CLI audit reproduced the physical Perron transfer, angular gap, central deletion, above-ridge packet comparison and signed-source evaluations without importing the author's verification code. It approved the stated obstruction. The audit and its exact replay output have SHA-256 fingerprints 69ebd223389644bb49e11fae27cdfdfd79689b7d335c5c884142ba7a533eaab7 and 1d5a001018f5a393fed55ea82f23ab8ce6d692639fa25c69210c146dfba0f7e6, respectively. The section gives an ordinary mathematical proof. The source-weighted spectral-band problem specified in (110.25) remains open.

## 追加锚（本行以下为增补区）

## 111. Source-bearing common seams and a nonzero-ridge Wiener certificate

This append continues §110 at Theory pin `e77b3f7c6c94457c4fe55bd680b4f72e15970b98`. It proves a matching pair rate for an explicit family of original two-sided above-ridge trials, a strictly faster upper rate for a phase interval, and a continuous-scale certificate for one actual sector at $T=600000$. The unrestricted asymptotic weighted-source estimate (110.25) remains open.

### 111.1. Original masses, source and orientation reduction

Use Definition 110.1: $h=1$, $T=6L$, supply $(L,L,L,L,L,L)$, ordered endpoints $((0,0),(0,0),(1,1),(1,1),(2,2),(2,2))$, and the single GLOBAL mask $\epsilon=0$. Keep Definition 94.1's chart, all legal multiplicities, the amplitude $3^{-3}\sqrt{N_z(n)}\prod_e q_e^{n_e/2}$, and exactly the original central and extreme deletions (110.5). Thus $n_0=\lceil T/18000\rceil$, $n_1=\lceil T/9000\rceil$. Both null circles have mass $1/2$; the merged alternative has mass one. There is one frame throughout each supply under each hypothesis and the hypothesis priors are independent. No endpoint or parity sector is normalized.

Let $R$ reverse the path inside each of the SIX true closed blocks. It is a physical unitary involution preserving the global even mask and the legal-count multiplicities. The exact chart gives $f_-=Rf_+$ and $Rg=g$ for the full features. With unweighted plus synthesis $X$ and merged alternative synthesis $Y$, put $H=X^*X$, $B=X^*RX=B^*$, $F=X^*Y$, $C=Y^*Y$. The ORIGINAL syntheses and their fixed unitary orientation change give

$$
 W_0=2^{-1/2}[X,RX],\qquad W_1=Y,\qquad
 G_0\simeq\operatorname{diag}(A_+,A_-),\quad
 A_\pm=(H\pm B)/2,\quad D_{\rm original}\simeq\binom{F}{0}.
 \tag{111.1}
$$

The odd block is exactly source-free under every original class spectral projection. This is a label unitary, with both original masses retained. Henceforth write $A=A_+$ and $D=F$. Its synthesis has full feature $f_e=(f_++f_-)/2$. All entries of $f_e$ and $g$ in actual count coordinates are positive at real angles. On this equal-block supply, cyclic vertex permutation followed by block-pair permutation gives the exact reduction by $k\bmod3$; entries whose two indices have different residues vanish. No continuous physical angle-shift covariance is assumed.

Set $E=E_{\rm pair}(1)$, $p=e^{-ET}$ and use the ORIGINAL $P_0=\mathbf1_{(p,1]}(A)$, $P_1=\mathbf1_{(p,1]}(C)$ and $D^>=P_0DP_1$. The accepted bounds are

$$
 e_0:=\frac2{49375}\le E\le\frac{158}{3110321}<\Gamma:=\frac{917}{17910000},
 \qquad \Gamma-\frac{158}{3110321}=\frac{22384357}{55705849110000}>0.
 \tag{111.2}
$$

The lower bound is (55.1); the upper bound and deletion margin are from §93.

### 111.2. Matching source rate on a common-seam orbit

For the actual retained labels define $(J_\tau)_{kl}=\mathbf1_{k=l}e^{ik\tau}$ and

$$
 X_\tau^>=P_0AJ_\tau CP_1,\quad
 S_\tau^>=\langle D^>,X_\tau^>\rangle_{\rm HS},\quad
 \Omega_\tau^>=\langle X_\tau^>,AX_\tau^>+X_\tau^>C+pX_\tau^>\rangle_{\rm HS},\quad
 V_\tau^>=|S_\tau^>|^2/\Omega_\tau^>.
 \tag{111.3}
$$

**Theorem 111.1 (A projected common-seam family).** Eventually $\Omega_\tau^> > 0$ uniformly in $\tau$. On the specified six-block sequence,

$$
 \sup_\tau V_\tau^>=e^{-ET+o(T)},\qquad
 V_\tau^>\le e^{-ET+o(T)}\ \text{uniformly in }\tau,\qquad
 \sup_{\operatorname{dist}(\tau,\pi)\le1}V_\tau^>
       \le e^{-\Gamma T+o(T)}.
 \tag{111.4}
$$

Distance is circular distance in radians. A fixed attaining phase $\tau_*$ has $V_{\tau_*}^>=e^{-ET+o(T)}$. Optimization over complex scalar multiples of each $X_\tau^>$ has value exactly $V_\tau^>$, so the original $K_{p,\nu}^>\ge V_\tau^>$. The shifted assertion is an upper bound at a strictly faster exponent; no matching exponent $\Gamma$ is asserted.

**Proof.** First retain all Fourier labels $[-T/2,T/2]$, using hats for the matrices. Then $J_\tau$ is unitary. For full even synthesis $Z$ and alternative synthesis $Y$,

$$
 ZJ_\tau Y^*=\int|f_e(\theta+\tau)\rangle\langle g(\theta)|\,\frac{d\theta}{2\pi}.
 \tag{111.5}
$$

This is a test operator on the unchanged physical sector, not a coupling of the experimental priors. Write $K_e(u,v)=\langle f_e(u),f_e(v)\rangle$, $K_1(u,v)=\langle g(u),g(v)\rangle$ and $K_{10}(u,v)=\langle g(u),f_e(v)\rangle$. Exact finite Fourier composition, including the negative first index of (94.1), gives

$$
 \widehat S_\tau
 =\iiint K_1(\theta,\phi)K_{10}(\phi,\psi)
              K_e(\psi,\theta+\tau)\,
           \frac{d\theta\,d\phi\,d\psi}{(2\pi)^3}.
 \tag{111.6}
$$

There is ONE cross link and two same-class links, all positive at real angles. The Perron transfer and Proposition 90.2 give $0<\widehat S_\tau\le R^{18}e^{-ET/2}$, $R=79/72$, uniformly in $\tau$. The finite positive averages defining $f_e$ retain this bound.

Choose an actual minimizing pair with null angle $\psi_*$ and alternative angle $\phi_*$, and let $\tau_*=\psi_*-\phi_*$. Transposing the null leaves the alternative and the cross Perron root unchanged, so either null orientation is available. The genuine endpoint lower bounds used in §109 are $(a/9)^6$ on equal-frame kernels and $(a^2/(9b))^6e^{-ET/2}$ on the attaining cross kernel, before their fixed global-parity factors; $a=24/25$, $b=79/75$. Proposition 90.2 supplies those factors eventually. Every nonzero feature coordinate has logarithmic derivative at most $T/72$. Restrict $\theta,\phi$ to radius-$1/T$ arcs about $\phi_*$ and $\psi$ to such an arc about $\psi_*$. Therefore

$$
 \widehat S_{\tau_*}\ge cT^{-3}e^{-ET/2},\qquad c>0.
 \tag{111.7}
$$

The full quadratic energy is

$$
 \widehat\Omega_\tau=
 \operatorname{Tr}(J_\tau^*\widehat A^3J_\tau\widehat C^2)
 +\operatorname{Tr}(J_\tau^*\widehat A^2J_\tau\widehat C^3)
 +p\operatorname{Tr}(J_\tau^*\widehat A^2J_\tau\widehat C^2).
 \tag{111.8}
$$

Each term has a closed angular representation using only positive SAME-class kernels. In the first term restrict its five angles to one radius-$1/T$ arc, with the null angles shifted together. The equal-frame endpoint lower bounds and derivative estimate give

$$
 c_\Omega T^{-5}\le\widehat\Omega_\tau\le3
 \tag{111.9}
$$

uniformly in $\tau$. The upper bound uses that the full class matrices are positive contractions of trace at most one. These are Fourier composition identities, not commutation of the physical states.

For the faster interval, (15.5) implies $e(M,N):=-2\log\rho(\sqrt{M\circ N})\ge[a/(4b)]\|M-N\|_F^2$. In a term of (111.6), put $u=\phi-\theta$, $v=\psi-\phi$. Orthogonality of the actual symmetric and skew chart components gives the following lower bound for the sum of its three squared distances, divided by $r^2$, $r=1/75$:

$$
 8-4\cos u-2\cos v-\cos(u+v-\tau).
 \tag{111.10}
$$

Opposite null orientations only add $2r^2$ on a null same-class link; either cross orientation has the same skew cost $r^2/2$. Thus the bound applies to every term of the exact even average. At $\tau=\pi$, minimize first in $v$ and put $x=\cos u$: the minimum is $8-4x-\sqrt{5-4x}=3+w-\sqrt w\ge3$, $w=5-4x\ge1$. A phase change by at most one changes the last cosine by at most one. Hence (111.10) is at least two throughout the stated phase interval, and

$$
 \widehat S_\tau\le R^{18}e^{-e_0T}
 \quad(\operatorname{dist}(\tau,\pi)\le1),
 \qquad [a/(4b)]r^2=e_0.
 \tag{111.11}
$$

Both original deletions and BOTH ridge projections must still be applied. Let $\tau_T$ be exactly (109.2), at $h=1$:

$$
 \tau_T=4\,144^9(1+79^2T^2)75^{-T}+4(200/199)^9e^{-\Gamma T},\qquad
 \varepsilon_T=\sqrt{\tau_T}.
$$

Embed the central syntheses by zero extension on the full label spaces. Their Hilbert--Schmidt deletion norms are at most $\varepsilon_T$, also after the contracting even-orientation change. Product telescoping with operator norms at most one yields, uniformly in $\tau$,

$$
 |\widehat S_\tau-S_\tau|\le6\varepsilon_T,\qquad
 |\widehat\Omega_\tau-\Omega_\tau|\le32\varepsilon_T.
 \tag{111.12}
$$

For example each class Gram and the source change in Hilbert--Schmidt norm by at most $2\varepsilon_T$, and $AJ_\tau C$ changes by at most $4\varepsilon_T$. These bounds give (111.12) term by term. They include the ORIGINAL extreme deletion and rounded central cutoffs.

For central $X=AJ_\tau C$, its discarded spectral part satisfies $\|X-P_0XP_1\|_F\le p(\|A\|_F+\|C\|_F)\le2p$. The Sylvester operator commutes with $X\mapsto P_0XP_1$, so its energy splits orthogonally. Using the actual bare source bound $\|D\|_F\le R^6e^{-ET/2}$ gives

$$
 0\le\Omega_\tau-\Omega_\tau^>\le12p^2,\qquad
 |S_\tau-S_\tau^>|\le2R^6e^{-3ET/2}.
 \tag{111.13}
$$

Thus $\Omega_\tau^>\ge(c_\Omega/2)T^{-5}$ eventually. Equations (111.6)–(111.9), (111.12)–(111.13) give a uniform upper $CT^5e^{-ET}$ and a lower $c'T^{-6}e^{-ET}$ at $\tau_*$. For the shifted interval use (111.11) instead and the exact inequalities $\Gamma<2e_0$ and $\Gamma<3e_0\le3E$. Squaring the linear errors shows that the original deletion rate $\Gamma$ is the limiting certified upper rate. This proves (111.4). $\square$

**Corollary 111.2 (Sparse closed supplies and positive seam convolutions).** Theorem 111.1 holds at $h=1$ on any specified sequence of genuine supplies with even $T$, $B=o(T)$, arbitrary CLOSED endpoints and the original global even mask. Remainders are uniform over their closed endpoint tuples and phases on that sequence, not over all sparse sequences. Replace the powers six in the endpoint constants by $B$; all losses and inverse losses are $e^{O(B)}$. Proposition 90.2 makes the sectors realizable eventually, and Theorem 107.1 gives eventual central joint injectivity. No shortest-block lower bound or linear longest block is required.

Also let $\mu_T$ be any Borel probability on seam phases, possibly atomic, singular or supply-dependent, and replace $J_\tau$ by $J_\mu=\int J_\tau\,d\mu_T$. The same projected variational value obeys $V_\mu^>\le e^{-ET+o(T)}$ uniformly in $\mu_T$, with matching supremum by $\delta_{\tau_*}$. If $\mu_T$ is supported on $\operatorname{dist}(\tau,\pi)\le1$, its upper rate is $\Gamma$. This also holds on the preceding sparse closed sequences.

Indeed $\|J_\mu\|\le1$, so (111.12)–(111.13) persist, and the full linear pairing is the positive average of (111.6). For the quadratic lower bound expand the first term of (111.8) in two seam phases. Its five-angle kernel is positive. Partition the circle into at most $8T$ cells of diameter at most $1/T$. For two phases in the same cell, take all alternative angles near one common angle and the null angles near that angle plus the cell's phase. The same-class kernel arguments differ by at most $3/T$, giving a lower bound $cT^{-5}$ for that integral. Summing same-cell terms gives $\widehat\Omega_\mu\ge cT^{-5}\sum_I\mu_T(I)^2\ge(c/8)T^{-6}$. After the exponentially small deletion errors it retains half this bound. On sparse supplies $c^{-1}=e^{O(B)}$. This proves the claims. The measure specifies test seams, not a replacement experimental prior. Arbitrary signed sums of seams are outside this corollary.

### 111.3. An actual continuous-scale certificate at $T=600000$

**Theorem 111.3 (Original finite Wiener bound with retained source).** Take $L=100000$. Keep ALL original labels $k=-34,\ldots,34$ on EACH null circle and $l=-67,\ldots,67$ on the merged alternative. With the exact original $p=e^{-E T}$, define

$$
 \Phi(t)=t\|(A+tI)^{-1/2}D(C+tI)^{-1/2}\|_F^2.
$$

Then, for EVERY $p\le t\le1$,

$$
 \Phi^>(t)\le\Phi(t)<6\cdot10^{-20}<p/100000.
 \tag{111.14}
$$

Every original band pair in this sector satisfies $2^{\min(j,l)}Z_{\nu,j,l}<12\cdot10^{-20}<p/100000$, and

$$
 \|D^>\|_F^2>3.9\cdot10^{-31}.
 \tag{111.15}
$$

Thus at least one actual original above-ridge band pair is source-bearing. The source-free odd orientation block in (111.1) makes the displayed $\Phi$ exactly the original unprojected sector value. Joint central injectivity also holds: Theorem 107.1 has $n_*=3L-62=299938$, far exceeding both original cutoffs.

**Computer-assisted proof.** The retained replay `certify_original_wiener.py` uses python-flint/Arb at 256 bits with one computational thread. Its strict ball comparisons include the analytic errors below. No floating eigensolver, Perron approximation, conditioning hypothesis or diagonal inverse replacement is used.

For real frames the unsigned legal-path kernel is exactly

$$
 U(q,q')=\frac1{729}\prod_{v=0}^2
       \left[(\sqrt{q\circ q'})^{100000}_{vv}\right]^2.
$$

The replay evaluates each matrix power directly in balls. The exact original global-even kernel differs from $U/64$ by at most

$$
 e_{\rm par}=\frac{(79/72)^6}{729}
                   (125/128)^{(600000-18)/4}.
 \tag{111.16}
$$

This is Proposition 90.2: eight of the 512 characters are gauges, and the other 504 have the signed-transfer gap. The SAME sign matrix acts in all six blocks. The factor is $1/64$, not six independent parity filters; $1/729$ is the actual stationary squared factor.

On the $384\times384$ real torus grid, enclosed Fourier transforms recover $H,B,C,F$, with the negative first and positive second indices of (94.1). The actual cyclic symmetry reduces sampling and separates the three residues. To bound every alias, put

$$
 M=(200/199)^9e^{3T/79600},\qquad
 b(n,Y)=\frac{2e^{-(384-n)Y}}{1-e^{-384Y}}.
$$

The pointwise shifted-feature estimate in the proof of Lemma 93.1 and Cauchy--Schwarz bound the TRUE global-even polynomial kernel on the simultaneous shifted torus by $M$. Use $Y_0=4/5$, $Y_1=2/5$. Geometric summation of both coordinate aliases gives the entry error

$$
 M\{b(n_i,Y_i)+b(n_j,Y_j)+b(n_i,Y_i)b(n_j,Y_j)\}.
 \tag{111.17}
$$

The bounds for $H,B$, $C$, $F$ are respectively below $7\cdot10^{-112}$, $2.366\cdot10^{-45}$ and $1.183\cdot10^{-45}$. The parity error is below $2.704\cdot10^{-1548}$. Each sum is strictly below $10^{-40}$ in Arb. Formula (111.17) is applied to the TRUE parity polynomial, not to a complex continuation of the unsigned square-root kernel. At real grid points $U/64$ approximates that polynomial by (111.16); normalized DFT weights have total absolute mass one. Adding $10^{-40}$ independently to each coefficient's real and imaginary ball therefore encloses every original entry. All complex source entries are retained, $A=(H+B)/2$ and $D=F$; averaging Hermitian enclosures uses only exact identities.

Full ball matrix inversion within each complete residue block certifies, for EVERY $m=0,\ldots,44$,

$$
 \Phi(2^{-m})
 =2^{-m}\operatorname{Tr}[(A+2^{-m}I)^{-1}D
                          (C+2^{-m}I)^{-1}D^*]
 <3\cdot10^{-20}.
 \tag{111.18}
$$

The largest enclosed value occurs at $m=30$ and is approximately $2.166864797743888\cdot10^{-20}$; the strict ball inequalities, not this rounded value, are the certificate. The accepted bracket gives $2^{-44}<e^{-158T/3110321}\le p$ and $ET/\log2<44$. In class eigenbases every term is $t|d_{ab}|^2/[(\lambda_a+t)(\mu_b+t)]\ge0$. Between adjacent dyadic points it grows by at most two, directly from the denominator or its logarithmic derivative in $[-1,1]$. Thus (111.18) proves (111.14) continuously. Its projected expansion is a subsum. At $t=2^{-\min(j,l)}$, the band's contribution to $\Phi^>(t)$ is at least $Z/(4t)$, proving the band bound. Arb separately verifies both $6\cdot10^{-20}<p_{\rm lo}/100000$ and $12\cdot10^{-20}<p_{\rm lo}/100000$, $p_{\rm lo}=e^{-158T/3110321}$.

To certify the source after BOTH original projections, use the positive exact moments

$$
 t_{00}=\operatorname{Tr}D^*D,\quad
 t_{10}=\operatorname{Tr}D^*AD,\quad
 t_{01}=\operatorname{Tr}D^*DC,\quad
 t_{11}=\operatorname{Tr}D^*ADC.
$$

With $p_{\rm hi}=e^{-2T/49375}\ge p$, the replay encloses

$$
 \ell:=t_{11}-p_{\rm hi}(t_{10}+t_{01})>0,
 \qquad \ell\simeq1.712078355779009\cdot10^{-46}.
 \tag{111.19}
$$

In actual class eigenbases, the union of rows $\lambda\le p$ and columns $\mu\le p$ contributes at most $p_{\rm hi}(t_{10}+t_{01})$ to $t_{11}$. On the remaining rows and columns, $\lambda\mu\le\operatorname{Tr}(A)\operatorname{Tr}(C)$. Consequently

$$
 \|D^>\|_F^2\ge\frac{\ell}{\operatorname{Tr}(A)\operatorname{Tr}(C)}
 >3.9\cdot10^{-31}.
 \tag{111.20}
$$

The saved enclosure is approximately $3.961171938844156\cdot10^{-31}$. This is a source-coupled proof of (111.15), not merely a nonempty class trace or a substituted ridge.

An auxiliary CENTRAL, UNPROJECTED comparison also certifies $0<S_\pi/S_0<7\cdot10^{-12}$, with $S_0\simeq6.009236309765720\cdot10^{-32}$ and $S_\pi\simeq3.9936621563505\cdot10^{-43}$. This is not asserted to be the finite projected ratio. Theorem 111.1 provides the separate projected asymptotic result. $\square$

### 111.4. The exact remaining asymptotic criterion

For clarity, the source-weighted checkpoint supplies an equivalent Wiener formulation of (110.25). In ANY original sector use $A_\nu=G_{0,\nu}$, $C_\nu=G_{h,\nu}$ and the complete signed $D_\nu$; these need not admit the closed-block orientation reduction. Define $\Phi_\nu$ as above, with $\Phi_\nu^>$ on the original projected ranges. Spectral expansion gives

$$
 \Phi_\nu^>(t)\le K_{p,\nu}^>\quad(t\ge p),\qquad
 2^{\min(j,l)}Z_{\nu,j,l}\le4\Phi_\nu^>(2^{-\min(j,l)}).
 \tag{111.21}
$$

Indeed $(\lambda+t)(\mu+t)-t(\lambda+\mu+p)=\lambda\mu+t(t-p)\ge0$. Conversely, summing the original bands gives $K_p^>\le8N_T(J_T+1)^2\max_{\nu,0\le m\le J_T}\Phi_\nu^>(2^{-m})$, where $N_T\le64\,9^B$ and $J_T=\lfloor ET/\log2\rfloor$. There is also the exact ridge-tail bound

$$
 0\le\sum_\nu[\Phi_\nu(t)-\Phi_\nu^>(t)]\le p\bar d_T\quad(t\ge p).
 \tag{111.22}
$$

To prove it use the ACTUAL identity $d_{ab}=\sqrt{\lambda_a\mu_b}\langle u_a,v_b\rangle$. A row with $\lambda_a\le p$ contributes at most $p\sum_b|\langle u_a,v_b\rangle|^2\le p$, and likewise for a low column. The within-class physical eigenvectors are orthonormal. Sum the actual label dimensions, allowing double counting. Thus on each specified $B=o(T)$ sequence (110.25) is equivalent to

$$
 \max_{\nu,\,0\le m\le J_T}\Phi_\nu(2^{-m})\le e^{-ET+o(T)}.
 \tag{111.23}
$$

This is W5, with one remainder uniform over ALL original sectors and scales on that sequence. The ridge-tail term is at rate $E$, not asserted to be little-o of it. Theorem 111.1 treats specific variational directions and positive seam convolutions; it does not upper-bound or approximate the unrestricted inverse. Theorem 111.3 controls every scale of ONE finite sector. Neither implies (111.23), supplies a slower physical counterexample, or resolves the original positive-small-$s$ target, including $0<s\le E_{\rm pair}-g$ with the existing meaning of $g$. No new value of $g$ or matching Bayes exponent for every independent prior pair is asserted. The transfer in §§90–94,106 remains conditional on its original uniform energy hypothesis.

### 111.5. Sources, prior credit and actual verification

This is a `repo-derived` continuation of the supplied research note *Original MPS source: common-seam orbits and a nonempty-ridge certificate* (10 December 2026), SHA-256 `401d85ea4a93cbfc12add170d0d7cc09150b418caf82b0de369ebf73dbfb53b6`. The exact orientation reduction and Wiener formulation also come from the supplied *Original MPS source-weighted checkpoint*, SHA-256 `b0046b48f23f62b9a18396b8538cec7a94045f74f050f43121f4e2c179c060ac`. The independent audit and editorial rendering do not reassign their mathematical authorship.

The physical model, pair bracket, parity gap, analytic deletion, injectivity, original bands and conditional floor transfer are inherited from [the base volume][111-base] §§1,15,55, [Continuation I][111-i] §§86–94,97 and [Continuation II][111-ii] §§106–110. Corollary 87.2 already gives rate-$E$ restrictions for nonnegative and low-degree original Haar trials; §109 already proves flat positive source-moment rates. These are credited inputs, not new general claims here. The specific new content is the explicit seam orbit after the original two-sided filters, its strict shifted upper rate, its stated positive-convolution extension and the large finite original-source certificate. At the public pin `e77b3f7c6c94457c4fe55bd680b4f72e15970b98`, the three volumes are byte-identical to their versions at the author's pin `c54b2438798e994c80532f5b6bc231b4814e55d9`: their SHA-256 digests, in the preceding order, are `b12ee8e95bb276fce600b453f83b969bd26cba49f227ff32440dc4d0eaea67d9`, `76e3a6dbb3b46133c8eb25fc9a849a78c541cbe96c16915f0e7fb0af0602fd5d` and `4fec154495e117657dd5ca4963a8b1987dc85661132d79fcabbc1b3109867fa8`. The last pinned MPS section is §110. A bounded read-only repository PR search found no later MPS solution; this is not an external literature-priority claim.

The exact submitted replay, SHA-256 `d015d9e514a8d1a95b71baf48f90f89013295c0e8db428ddc099f2b9fd0652e0`, was actually rerun in the independent audit. All saved mathematical fields reproduced exactly; only runtime changed. The audit's full 45-scale certificate has SHA-256 `e3dda5e9f52e239cd88334cdd9a76682e4105e5ba2ddd9978061e136df392f30`; the audit text has SHA-256 `44663a8c33c51ddf804b25cfb6fa0d37257181b32c601f12f265d2bc82bf627b`. Section 111.6 publishes the complete 239-line replay with the sole portability patch described there, and that extracted replay was also actually rerun with the existing python-flint 0.6.0. Its mathematical output is identical to the audited certificate.

The separate independent verifier, SHA-256 `49846ae63950d18dfe3ba73364cc15e5bcd40e9ccf32f1ea549b838c28419cd0`, imports no author code. At 224 bits it evaluates every point of a DIFFERENT $420\times420$ grid, with left origin $2\pi/(7\cdot420)$ and right origin $4\pi/(11\cdot420)$, no symmetry copying, reversed transform order and the exact phase corrections. Its analytic entry errors are below $10^{-45}$. It independently recovers the actual complex $H,B,C,F$, checks scales $m=0,29,30,31,43,44$, the positive projected-source moment margin and central seam ratio. All targeted scores overlap the full replay's enclosures. It also evaluates all 504 nongauge terms of the actual 512-character global-even filter at a real cross-frame pair and verifies their remainder is below (111.16). The actual audit run passed in about twenty seconds using less than 100 MB maximum resident memory. Its exact result has SHA-256 `cfb1ac660f16a147fd46646904c125366f29c854b13291440f559f7bdf883e65`.

This is a completed independent sequential audit and a computer-assisted finite proof, with the displayed analytic asymptotic proof. It is not an additional external consensus, Lean/kernel verification or official acceptance. No finite sample is extrapolated to W5.

[111-base]: https://github.com/the-omega-institute/trureturing-source-theories/blob/e77b3f7c6c94457c4fe55bd680b4f72e15970b98/docs/develop/theory/STATIONARY_EDGE_MPS_SEGMENTED_MEASUREMENTS.md
[111-i]: https://github.com/the-omega-institute/trureturing-source-theories/blob/e77b3f7c6c94457c4fe55bd680b4f72e15970b98/docs/develop/theory/STATIONARY_EDGE_MPS_SEGMENTED_MEASUREMENTS_CONTINUATION_I.md
[111-ii]: https://github.com/the-omega-institute/trureturing-source-theories/blob/e77b3f7c6c94457c4fe55bd680b4f72e15970b98/docs/develop/theory/STATIONARY_EDGE_MPS_SEGMENTED_MEASUREMENTS_CONTINUATION_II.md

### 111.6. Portable replay of the original finite certificate

Save the following fence as `certify_original_wiener.py` and run `python3 -B certify_original_wiener.py` with Python and python-flint 0.6.0. Set `THEORY_SOURCE_REPO` to a Git checkout of the public Theory repository containing the exact author pin `c54b2438798e994c80532f5b6bc231b4814e55d9`; it defaults to the current directory. The final provenance lookup reads only that exact pin, with lazy fetch and optional locks disabled. The script writes `original-wiener-certificate.json` beside itself.

The only source change from the audited replay is the one-line replacement of its machine-specific `REPO` constant by `REPO = os.environ.get('THEORY_SOURCE_REPO', '.')`. All other source bytes, including every numerical operation, strict comparison, precision, grid, source pin and output field, are unchanged. The portable source SHA-256 is `b4f034b243bc7a06e8aacbfde0a979f8bff435ee8128155731d35384d25d5da0`. Its changed self-hash and elapsed time are provenance fields; every other output field reproduces the audited certificate exactly. No dependency installation or Lean run is part of this replay.

```python
#!/usr/bin/env python3
"""Rigorous finite ORIGINAL-source Wiener certificate, using Arb enclosures.

No eigensolver, conditioning assumption, changed ridge, repository write, or
independent stationary preparation at an internal seam is used.
"""
import sys
sys.dont_write_bytecode = True
import hashlib
import json
import os
from pathlib import Path
import subprocess
from time import perf_counter
import flint
from flint import arb, acb, arb_mat, acb_mat, ctx
from fractions import Fraction

ROOT = Path(__file__).resolve().parent
REPO = os.environ.get('THEORY_SOURCE_REPO', '.')
PIN = 'c54b2438798e994c80532f5b6bc231b4814e55d9'
T, L, GRID = 600000, 100000, 384
N0, N1 = 34, 67
CTX_BITS = 256
ENTRY_ERROR = '1e-40'


def adjoint(a):
    return a.conjugate().transpose()


def chart(delta, sigma, j):
    angle = arb.pi()*2*j/GRID
    return [[(arb(77 if i == k else 74)/225
              + sigma*(1-delta)*(arb.pi()*2*(i-k)/3).sin()/225
              + (1+delta)*(angle+arb.pi()*2*(i+k)/3).cos()/225)
             for k in range(3)] for i in range(3)]


def grid_kernel(left, right):
    """Unsigned physical kernel /64, at real frame angles, in Arb balls.

    The exact parity correction is added to the Fourier coefficient errors.
    H**L is evaluated directly: no Perron approximation is used.
    """
    out = [[None]*GRID for _ in range(GRID)]
    one_third = GRID//3
    for a in range(one_third):
        for b in range(GRID):
            h = arb_mat([[(left[a][i][j]*right[b][i][j]).sqrt()
                          for j in range(3)] for i in range(3)])
            hl = h**L
            value = (hl[0, 0]*hl[1, 1]*hl[2, 2])**2/(729*64)
            for s in range(3):
                out[a+s*one_third][(b+s*one_third) % GRID] = acb(value)
    return out


def coefficients(left, right, nleft, nright):
    values = grid_kernel(left, right)
    # K(theta,phi) = sum G[k,l] exp(-ik theta + il phi).
    # Hence transform the second variable forward and the first inversely.
    rows = [acb.dft(row) for row in values]
    del values
    wanted_rows = list(range(-nleft, nleft+1))
    wanted_cols = list(range(-nright, nright+1))
    out = acb_mat(len(wanted_rows), len(wanted_cols))
    err = acb(arb(0, ENTRY_ERROR), arb(0, ENTRY_ERROR))
    for b, l in enumerate(wanted_cols):
        col = acb.dft([rows[a][l % GRID]/GRID for a in range(GRID)], inverse=True)
        for a, k in enumerate(wanted_rows):
            # This exact physical C3 reduction retains all same-residue entries.
            out[a, b] = col[k % GRID]+err if (k-l) % 3 == 0 else 0
    return out


def error_bound(nleft, nright, yleft, yright):
    # Lemma 93.1 / Theorem 93.2, with the two exact original shifts.
    m_product = (arb(200)/199)**9*(arb(3)*T/79600).exp()
    def tail(n, y):
        return 2*(-(GRID-n)*y).exp()/(1-(-GRID*y).exp())
    a, b = tail(nleft, yleft), tail(nright, yright)
    alias = m_product*(a+b+a*b)
    # Proposition 90.2; all six closed endpoints and one global even mask.
    parity = (arb(79)/72)**6/729*(arb(125)/128)**(arb(T-18)/4)
    assert alias+parity < arb(ENTRY_ERROR)
    return {'alias_upper': str(alias.upper()), 'parity_upper': str(parity.upper())}


def residue_block(m, row_indices, col_indices):
    return acb_mat([[m[i, j] for j in col_indices] for i in row_indices])


def bounds():
    ctx.prec = CTX_BITS
    ctx.threads = 1
    start = perf_counter()
    margins = {}
    for tag, nl, nr, yl, yr in [
        ('H_and_B', N0, N0, arb(4)/5, arb(4)/5),
        ('C', N1, N1, arb(2)/5, arb(2)/5),
        ('F', N0, N1, arb(4)/5, arb(2)/5),
    ]:
        margins[tag] = error_bound(nl, nr, yl, yr)
    qp = [chart(0, 1, j) for j in range(GRID)]
    qm = [chart(0, -1, j) for j in range(GRID)]
    qh = [chart(1, 1, j) for j in range(GRID)]
    mats = []
    for name, left, right, nl, nr in [
        ('H', qp, qp, N0, N0), ('B', qp, qm, N0, N0),
        ('C', qh, qh, N1, N1), ('F', qp, qh, N0, N1),
    ]:
        mats.append(coefficients(left, right, nl, nr))
        print(f'Certified coefficient enclosure {name}', flush=True)
    hh, bb, cc, dd = mats
    aa = (hh+bb)/2
    # Enforce only exact Hermitian identities, by taking averages of enclosures.
    aa, cc = (aa+adjoint(aa))/2, (cc+adjoint(cc))/2
    # B is Hermitian in this closed physical sector. H-B is the omitted,
    # exactly source-free odd block; its source is identically zero.
    ks, ls = list(range(-N0, N0+1)), list(range(-N1, N1+1))
    blocks = []
    for residue in range(3):
        ii = [i for i, k in enumerate(ks) if k % 3 == residue]
        jj = [j for j, k in enumerate(ls) if k % 3 == residue]
        blocks.append((residue_block(aa, ii, ii),
                       residue_block(cc, jj, jj),
                       residue_block(dd, ii, jj)))
    # Accepted exact pair brackets, not the exploratory optimizer's value.
    e_lo, e_hi = arb(2)/49375, arb(158)/3110321
    p_lo, p_hi = (-e_hi*T).exp(), (-e_lo*T).exp()
    assert arb(2)**(-44) < p_lo
    assert e_hi*T < 44*arb(2).log()
    scores = []
    for m in range(45):
        t = arb(2)**(-m)
        score = acb(0)
        for a, c, d in blocks:
            at, ct = acb_mat(a), acb_mat(c)
            for i in range(a.nrows()):
                at[i, i] += t
            for i in range(c.nrows()):
                ct[i, i] += t
            score += t*(at.inv()*d*ct.inv()*adjoint(d)).trace()
        assert score.imag.contains(0)
        assert score.real < arb('3e-20')
        scores.append({'m': m, 'phi': str(score.real), 'upper': str(score.real.upper())})
    trace_a, trace_c = aa.trace().real, cc.trace().real
    assert trace_a/(2*N0+1) > p_hi
    assert trace_c/(2*N1+1) > p_hi
    # Actual BOTH-sided above-ridge source is nonzero: below-ridge rows/columns
    # contribute at most p_hi*(t10+t01) to t11.
    t00 = acb(0)
    t10 = acb(0)
    t01 = acb(0)
    t11 = acb(0)
    for a, c, d in blocks:
        star = adjoint(d)
        t00 += (star*d).trace()
        t10 += (star*a*d).trace()
        t01 += (star*d*c).trace()
        t11 += (star*a*d*c).trace()
    seam_margin = t11.real-p_hi*(t10.real+t01.real)
    assert seam_margin > 0
    # A quantitative upper bound for class eigenvalues from positivity.
    # The positive above-ridge moment gives a strictly positive original band.
    amax, cmax = trace_a.upper(), trace_c.upper()
    above_source_lower = seam_margin/(amax*cmax)
    assert above_source_lower > arb('3.9e-31')
    assert arb('6e-20') < p_lo/arb(100000)
    assert arb('12e-20') < p_lo/arb(100000)
    seam_tests = {}
    seam_linears = []
    for phase in (0, 'pi'):
        j = acb_mat(2*N0+1, 2*N1+1)
        for i, k in enumerate(ks):
            j[i, k+N1] = 1 if phase == 0 or k % 2 == 0 else -1
        x = aa*j*cc
        linear = (adjoint(dd)*x).trace()
        quadratic = (adjoint(x)*aa*x+adjoint(x)*x*cc).trace()
        assert quadratic.real > 0
        seam_linears.append(linear.real)
        seam_tests[str(phase)] = dict(linear=str(linear),
                                     unregularized_quadratic=str(quadratic),
                                     scope='original central matrices; no spectral projection evaluated')
    assert seam_linears[0] > 0 and seam_linears[1] > 0
    cancellation_ratio = seam_linears[1]/seam_linears[0]
    assert cancellation_ratio < arb('7e-12')
    gamma = Fraction(917, 17910000)
    pair_upper = Fraction(158, 3110321)
    pair_lower = Fraction(2, 49375)
    assert gamma-pair_upper == Fraction(22384357, 55705849110000)
    assert gamma < 2*pair_lower
    assert gamma < 3*pair_lower
    env = dict(os.environ, GIT_NO_LAZY_FETCH='1', GIT_OPTIONAL_LOCKS='0')
    hashes = {}
    for suffix in ['', '_CONTINUATION_I', '_CONTINUATION_II']:
        path = f'docs/develop/theory/STATIONARY_EDGE_MPS_SEGMENTED_MEASUREMENTS{suffix}.md'
        data = subprocess.check_output(['git', '-C', REPO, 'show', f'{PIN}:{path}'], env=env)
        hashes[path] = hashlib.sha256(data).hexdigest()
    return dict(
        status='PASS: rigorous finite original-source certificate; no asymptotic W5 claim',
        pin=PIN, source_hashes=hashes,
        tool=dict(python=sys.version.split()[0], python_flint=flint.__version__,
                  arb_bits=CTX_BITS, threads=1),
        supply=[L]*6, endpoints=[[0, 0], [0, 0], [1, 1], [1, 1], [2, 2], [2, 2]],
        T=T, global_parity=[0]*9, original_null_cutoff=N0, original_alt_cutoff=N1,
        stationary_amplitude='1/27', stationary_squared='1/729',
        null_orientation_masses=['1/2', '1/2'], alt_merged_mass='1',
        reduction='A+=(H+B)/2; reduced signed source F; odd source exactly zero',
        grid=GRID, entry_error=ENTRY_ERROR, analytic_errors=margins,
        original_ridge_lower=str(p_lo), original_ridge_upper=str(p_hi),
        trace_Aplus=str(trace_a), trace_C=str(trace_c),
        dyadic_scores=scores, dyadic_uniform_upper='3e-20',
        continuous_t_range='p <= t <= 1, original p=exp(-E_pair(1)*T)',
        continuous_uniform_upper='6e-20',
        continuous_upper_relative_to_original_p='< p/100000',
        positive_moments={name: str(v.real) for name, v in
                          [('t00', t00), ('t10', t10), ('t01', t01), ('t11', t11)]},
        above_ridge_moment_margin=str(seam_margin),
        above_ridge_squared_source_lower=str(above_source_lower),
        common_seam_central_controls=seam_tests,
        central_pi_to_zero_seam_linear_ratio=str(cancellation_ratio),
        orbit_theorem_rational_margins=dict(
            gamma=str(gamma), gamma_minus_pair_upper=str(gamma-pair_upper),
            twice_pair_lower_minus_gamma=str(2*pair_lower-gamma),
            thrice_pair_lower_minus_gamma=str(3*pair_lower-gamma)),
        elapsed_seconds=round(perf_counter()-start, 3),
        replay_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    )


if __name__ == '__main__':
    result = bounds()
    (ROOT/'original-wiener-certificate.json').write_text(json.dumps(result, indent=2)+'\n')
    print(result['status'])
    print('Phi(t) < 6e-20 < p/100000 for ALL original p <= t <= 1.')
    print('The original TWO-sided above-ridge source has strictly positive squared norm.')
    print('No asymptotic exponent, floor counterexample, or official acceptance is claimed.')
```

## 追加锚（本行以下为增补区）

## 112. Positive real injective tensors with identical transfer and parent spectra but a collective exponent loss

This append proves an obstruction in a new physical family of site dimension
45 and bond dimension 3. It retains positive real amplitudes on every legal
path, length-one injectivity, exactly the same primitive transfer channel,
and the entire same parent spectrum. These properties alone do not imply
the source-band or small-floor estimate sought in §§90–94,106–111.
The original three-state transition family $M(W,\delta)$ with $r=1/75$
and its unrestricted W5 and positive-small-$s$ problems remain open.
The physical enlargement is part of the statement.

### 112.1. Source boundary and a positive real physical circle

The antecedents are base §§1,15,55; Continuation I §§86,90–94,97;
and this volume §§106–111, read at Theory commit
`334b046c5e1e16858903e8624921d4f1c949d094`. Section 111 was published
in [Theory PR 1146](https://github.com/the-omega-institute/trureturing-source-theories/pull/1146),
merge `932f45733072b5bcb6d5e967d68369e893883c43`.
In particular, Theorem 91.2 already gives a testing separation using
additional complex physical phases which leave each original tensor's
transfer channel unchanged and unitarily conjugate its parent. The present
construction uses strictly positive real amplitudes, computes the exact
collective exponent and transition, and places the obstructing source in
interior harmonics above the actual pair ridge. It is not a claim to the
first general separation of testing and a parent gap.

In the original problem every true endpoint tuple, actual path multiplicity
$N_z(n)$, global mask $\epsilon$, stationary amplitude $3^{-B/2}$,
$\alpha_\epsilon=(8/25)^{|\epsilon|}$, original central cutoff
$\lceil h(1+\delta)T/18000\rceil$ and four extreme deletions remain required.
The two original orientations have probability mass $1/2$, with the duplicate
alternative at $h=1$ merged to mass one. No changes to these data are
identified with the original experiment below. The exponential normalized
Fourier defect of §110 has compensated source; §111 controls positive
common-seam convolutions and a finite nonempty-ridge example, not the
unrestricted inverse. Its special closed-block orientation and $k\bmod3$
reductions do not extend to all original endpoints by assertion.
Precisely, (111.23) still asks for
$\max_{\nu,\,0\le m\le J_T}\Phi_\nu(2^{-m})\le
e^{-E_{\rm pair}T+o(T)}$, with $J_T=\lfloor E_{\rm pair}T/\log2\rfloor$
and the actual complex signed source. Its one remainder must be uniform
over all original sectors and these scales on each specified $B=o(T)$
sequence. The new circles do not solve that estimate.

Put $p=1/100$ and choose $1/25<a<99/100$. In the first three coordinates
of $\mathbb R^5$, let
$$
e=\frac{(1,1,1)}{\sqrt3},\quad
u=\frac{(1,-1,0)}{\sqrt2},\quad
v=\frac{(1,1,-2)}{\sqrt6},
$$
and let $e_4,e_5$ be the other coordinate vectors. Define
$$
\begin{aligned}
x&=\frac{\sqrt{a+91/100}+\sqrt{99/100-a}}2,&
y&=\frac{\sqrt{a+91/100}-\sqrt{99/100-a}}2,\\
c_0&=e/5+xe_4+ye_5,&c_1&=e/5+ye_4+xe_5,\\
\psi_\delta(\theta)&=c_\delta+
             \frac{u\cos\theta+v\sin\theta}{10},&\delta&\in\{0,1\}.
\end{aligned}
\tag{112.1}
$$

**Lemma 112.1 (The positive real circles).** The vectors in (112.1) have
unit norm and every coordinate is strictly positive at every angle. With
$F=a+p<1$, their exact kernels are
$$
\begin{aligned}
\langle\psi_\delta(\theta),\psi_\delta(\phi)\rangle
 &=1-p+p\cos(\phi-\theta),\\
\langle\psi_0(\theta),\psi_1(\phi)\rangle
 &=a+p\cos(\phi-\theta)>0.
\end{aligned}
\tag{112.2}
$$
The least fixed-pair pure-state Chernoff exponent per site is
$E_{\rm pair}=-2\log F>0$.

Proof. Direct calculation gives $x>y>0$, $x^2+y^2=19/20$,
$2xy=a-1/25$, $\|c_\delta\|^2=99/100$, and
$\langle c_0,c_1\rangle=a$. The first three coordinates are at least
$1/(5\sqrt3)-\sqrt{2/3}/10>0$, and the other two are $x,y$.
Orthogonality of $e,u,v$ gives the norm and kernels. The maximum cross
overlap is $F$, attained at equal angles, and the pure-state Chernoff
coefficient is the squared overlap. The swap $S$ of coordinates 4 and 5
exchanges the circles and commutes with rotation $U_\theta$ of the $u,v$
plane. In particular these are real physical frames; the complex Fourier
coordinates used next are analytical coordinates. $\square$

### 112.2. Harmonics, exact Bayes risk and minimax risk

One angle is shared across all $T$ sites, including all true blocks of any
deterministic positive-length segmentation. Each hypothesis has its own
independent Haar probability $d\theta/(2\pi)$. Write
$$
\psi_\delta(\theta)^{\otimes T}
 =\sum_{m=-T}^T v_{\delta,T,m}e^{im\theta},\quad
P_T(m)=[z^m](1-p+(p/2)(z+z^{-1}))^T,\quad
R_T(m)=[z^m](a+(p/2)(z+z^{-1}))^T.
\tag{112.3}
$$

**Theorem 112.2 (Every harmonic and the collective minimax experiment).**
The within-class synthesis Grams are $\operatorname{diag}P_T(m)$ and the
actual cross source is $\operatorname{diag}R_T(m)$, with all labels
$-T\le m\le T$ retained. The equal-prior Haar Bayes error equals the
minimum possible maximum classwise error over both full circles and is
$$
e_T=\frac12\sum_{m=-T}^T
       \bigl(P_T(m)-\sqrt{P_T(m)^2-R_T(m)^2}\bigr).
\tag{112.4}
$$
For $K_T=\sum_mR_T(m)^2/(2P_T(m))$ one has $K_T/2\le e_T\le K_T$.
These statements hold at every $T$ and every deterministic segmentation.

Proof. The one-site coefficients are $c_\delta,(u-iv)/20,(u+iv)/20$,
with squared norms $1-p,p/2,p/2$ and charges $0,+1,-1$. Distinct total
charges are orthogonal under the same physical unitary $U_\theta$.
Taking the negative first and positive second Fourier indices of the
two kernels in (112.2) gives, for every $m,n$,
$$
\langle v_{\delta,T,m},v_{\delta,T,n}\rangle
 =\mathbf1_{m=n}P_T(m),\qquad
\langle v_{0,T,m},v_{1,T,n}\rangle
 =\mathbf1_{m=n}R_T(m).
\tag{112.5}
$$
All coefficients are positive, $\sum_mP_T(m)=1$ and $\sum_mR_T(m)=F^T$.
For $|m|<T$ there is a contributing word with a zero charge, so
$0<R_T(m)<P_T(m)$ and the joint two-column Gram is positive definite.
For $m=\pm T$ there is an exact common vector and $R_T(m)=P_T(m)$.
There is no discarded sign or replacement of an actual signed source by
its entrywise absolute value. The positivity here follows from the exact
physical coefficient identity. Segmented Fourier expansion convolves
block charges to this single total charge; it introduces no separate
block measurement or new prior.

Each charge is a binary pure-state comparison of equal unnormalized mass
$P_T(m)$ and normalized overlap $R_T(m)/P_T(m)$. Its Helstrom formula is
(112.4). Rationalizing the square root proves the two bounds involving
$K_T$, including the common-vector extremes. Average a Helstrom effect
over $U_\theta^{\otimes T}$; its error becomes constant on each circle and
Bayes optimality is preserved. Further average under
$M\mapsto I-S^{\otimes T}MS^{\otimes T}$. The two classwise errors are then
equal, while group invariance and optimality remain. The resulting test
attains maximum classwise error $e_T$. Any minimax error is at least this
Haar Bayes error. Operationally one measures total charge and then the
two-vector Helstrom effect, completing a zero-difference space by a fair
coin. This proves the collective, rather than a restricted receiver,
statement. $\square$

### 112.3. The exact exponent and its transition

**Theorem 112.3 (Exact collective rate).** With $F=a+p$,
$$
\log e_T=-E_{\rm coll}T+O_a(\log(T+1)),\qquad
E_{\rm coll}=-\log f,\qquad
f=\begin{cases}
F^2,&F\ge1/2,\\
p/2+a^2/(1-2p),&F<1/2.
\end{cases}
\tag{112.6}
$$
In the second case $E_{\rm coll}<E_{\rm pair}$ strictly, since
$$
f-F^2=\frac{p(2a-(1-2p))^2}{2(1-2p)}>0.
\tag{112.7}
$$

Proof. For fixed $0<q<1$ put $M_q(t)=1-q+q\cosh t$ and
$I_q(x)=\sup_t(xt-\log M_q(t))$ for $|x|\le1$. Uniformly over all
integer charges $|m|\le T$, the method of types yields
$$
\log[z^m](1-q+(q/2)(z+z^{-1}))^T
 =-TI_q(m/T)+O_q(\log(T+1)).
\tag{112.8}
$$
Indeed a type $(n_+,n_-,n_0)$ with $n_+-n_-=m$ has probability between
$(T+1)^{-3}e^{-TD(r\|q_{\rm step})}$ and
$e^{-TD(r\|q_{\rm step})}$, and there are at most $(T+1)^3$ types.
Exponential tilting, with endpoint limits, identifies the continuous
entropy minimum with $I_q(m/T)$. For $m\ge0$ round $Tr_-$ down, set
$n_+=n_-+m$ and $n_0=T-2n_--m$; for negative $m$ exchange signs.
These feasible counts differ from the minimizer by at most two each.
The entropy modulus changes $TD$ by $O_q(\log(T+1))$, proving both
bounds even at the edges.

Set $c=p/F$, so $R_T(m)=F^TP_{c,T}(m)$. Applying (112.8), summing the
$2T+1$ terms and using Theorem 112.2 reduces the rate to
$$
\frac{\log K_T}{T}
 =2\log F+\max_{-1\le x\le1}(I_p(x)-2I_c(x))
       +O_a(\log(T+1)/T).
\tag{112.9}
$$
The grid-to-continuum error has this size by the same entropy modulus.
By symmetry take $x\ge0$ and let $y=I_c'(x)$, so
$x=p\sinh y/(a+p\cosh y)$. The difference between the $p$-tilted mean
at $2y$ and this mean has numerator
$p\sinh y[2a\cosh y-(1-2p)]$, over positive denominators.
As the tilted means increase strictly, the derivative
$I_p'(x)-2I_c'(x)$ has the opposite sign. It is positive before and
negative after the unique stationary point
$$
\cosh y_*=\frac{1-2p}{2a},\qquad
x_* =\frac{p\sqrt{(1-2p)^2-4a^2}}{2a^2+p(1-2p)},
\tag{112.10}
$$
when $F<1/2$. This point is strictly inside $(0,1)$. If $F\ge1/2$,
the derivative is nonpositive and the maximum is at zero. At the
interior maximum the linear Legendre terms cancel, giving
$$
\exp(2\log F+I_p(x_*)-2I_c(x_*))
 =\frac{(a+p\cosh y_*)^2}{1-p+p\cosh(2y_*)}
 =\frac p2+\frac{a^2}{1-2p}.
\tag{112.11}
$$
At zero the value is $F^2$. These identities prove the two rates, their
error terms and (112.7). No finite numerical extrapolation is used.
$\square$

### 112.4. Nonempty physical bands and arbitrarily small positive floors

Let $F<1/2$ and put
$$
s_* = I_p(x_*)=2x_*y_*-\log(1-p+p\cosh(2y_*))>0.
\tag{112.12}
$$

**Theorem 112.4 (Interior source above the pair ridge).** Suppose
$s_*<E_{\rm pair}$. For $m_T$ nearest to $x_*T$,
$$
P_T(m_T)=e^{-s_*T+O(\log(T+1))},\qquad
R_T(m_T)^2=e^{-(E_{\rm coll}+s_*)T+O(\log(T+1))}.
\tag{112.13}
$$
For the literal physical floor in the actual class eigenbases,
$$
\mathcal F_T(q)=\sum_mR_T(m)^2
                   \left(\frac q{2P_T(m)+q}\right)^2,
\tag{112.14}
$$
one has
$\mathcal F_T(e^{-s_*T})\ge e^{-(E_{\rm coll}+s_*)T-O(\log(T+1))}$.
Consequently it fails the upper target
$e^{-(E_{\rm pair}+s_*)T+o(T)}$.
This source is above the actual pair ridge on both sides. The analogous
dyadic source-band and common-scale Wiener targets also fail.

Proof. Equations (112.8) and (112.11) give (112.13); at fixed
$q=e^{-s_*T}$ the selected floor factor loses at most a power of $T$.
Let $p_T=e^{-E_{\rm pair}T}$ and let $j_T$ be the actual band
$(2^{-j_T-1},2^{-j_T}]\cap(p_T,1]$ containing $P_T(m_T)$.
Since $s_*<E_{\rm pair}$ this band is eventually nonempty on both sides.
With $Z_{j,j}$ the squared Frobenius mass of the actual source between
these spectral bands,
$$
2^{j_T}Z_{j_T,j_T}\ge\frac{R_T(m_T)^2}{2P_T(m_T)}
 =e^{-E_{\rm coll}T-O(\log(T+1))}.
\tag{112.15}
$$
At $t=2^{-j_T}$ the actual Wiener score
$t\sum_mR_T(m)^2/(P_T(m)+t)^2$ is at least
$R_T(m_T)^2/(8P_T(m_T))$. These are literal spectral eigenvectors,
not a Rayleigh-vector substitution for a spectral projection.
The selected charges satisfy $|m_T|/T\to x_*<1$, so deleting a fixed
number of extremes does not remove them. $\square$

**Corollary 112.5 (Exact small-$s$ witnesses).** At $a=12/25$,
$$
\begin{aligned}
F&=49/100,& f&=2353/9800,&
E_{\rm pair}-E_{\rm coll}&=\log(117650/117649),\\
x_*&=\sqrt{97}/2353,&
y_*&=\log((49+\sqrt{97})/48),\\
s_*&=2\sqrt{97}\,y_*/2353-\log(115297/115200).
\end{aligned}
\tag{112.16}
$$
In particular
$0.00086417<s_*<0.00086418<E_{\rm pair}$ and
$0.0000084998<E_{\rm pair}-E_{\rm coll}<0.0000084999$.
For every $s_0>0$ there is a fixed $a\in(12/25,49/100)$ for which
Theorem 112.4 fails at a fixed $0<s_*<s_0$.

Proof. Substitute in (112.10)–(112.12); the displayed decimal inequalities
have outward Arb enclosures in the exact replay and an independent check
using these radicals. As $a\uparrow49/100$ from below, $x_*,y_*,s_*\to0$,
whereas (112.7) stays strictly positive at each parameter before the
limit. Also $E_{\rm pair}\to2\log2>0$. This proves the quantifier with
fixed positive $s_*$ for each chosen family. The loss tends to zero
but is nonzero in each such family. Since $x_*\to0$, it can also survive
any prescribed positive linear central charge cutoff by choosing $a$
close enough to $49/100$. This uses no original cutoff or deletion-error
constants. $\square$

### 112.5. The bond-three stationary lift and its full parent spectrum

**Theorem 112.6 (Identical transfer, identical parent, every true supply).**
On the physical site $\mathbb C^5\otimes\mathbb C^3_{\rm out}
\otimes\mathbb C^3_{\rm in}$ define bond-three tensors
$$
T_{\delta,\theta}^{(j,i,k)}
 =\frac{\psi_\delta(\theta)_j}{\sqrt3}|i\rangle\langle k|,
\quad 1\le j\le5,\quad0\le i,k<3.
\tag{112.17}
$$
They are normalized, injective at length one, and positive real on every
legal path. Every tensor has exactly the transfer channel
$\mathcal E(X)=\operatorname{Tr}(X)I_3/3$, with spectrum
$\{1,0,0,0,0,0,0,0,0\}$. Its resolvent is exactly
$$
(zI-\mathcal E)^{-1}
 =\frac{\mathcal E}{z-1}+\frac{I-\mathcal E}{z},\qquad z\ne0,1.
\tag{112.18}
$$
The two-site support-complement parent, with unit seam coefficients,
has gap exactly 1 and the same entire spectrum for every parameter,
on open or directed-periodic chains of length at least two.

For every true supply $\mathcal S=(\ell_1,\ldots,\ell_B)$ with total $T$,
the stationary supplied state, after fixed regrouping, is exactly
$$
|\psi_\delta(\theta)\rangle\langle\psi_\delta(\theta)|^{\otimes T}
 \otimes\tau_{\mathcal S},\qquad
\operatorname{spec}_{>0}\tau_{\mathcal S}=\{r_B\}^{9^B},\quad r_B=9^{-B}.
\tag{112.19}
$$
Its Bayes/minimax risks and fixed-pair exponents are exactly those of
Theorems 112.2–112.3 for every segmentation, without restriction on $B$.
For each true endpoint tuple $z$, its actual synthesis is
$$
W_{\delta,z}[m]=3^{-B}v_{\delta,T,m}\otimes\beta_z,
\quad A_z=C_z=\operatorname{diag}(r_BP_T(m)),
\quad D_z=\operatorname{diag}(r_BR_T(m)),
\tag{112.20}
$$
where the $9^B$ vectors $\beta_z$ are normalized and orthogonal.

Proof. Positive multiples of all matrix units span $M_3$, giving
length-one injectivity. Summing them in the transfer formula gives
$\mathcal E(X)=\operatorname{Tr}(X)I_3/3$ since $\|\psi\|=1$.
Thus $\mathcal E^2=\mathcal E$ with rank one, which proves the spectrum
and the two-pole identity (112.18).

Let $P_t=|\psi\rangle\langle\psi|_t$ on the five-coordinate factor and
$Q_t=|\Omega\rangle\langle\Omega|$ on the seam
$(\mathrm{in},t;\mathrm{out},t+1)$, where
$\Omega=3^{-1/2}\sum_i|i,i\rangle$. The two-site support projector is
$P_tP_{t+1}Q_t$, with identity on the two unpaired halves. All $P_t$
and $Q_t$ commute, and the parent is $\sum_t(I-P_tP_{t+1}Q_t)$.
In the all-$P_t=1$ sector it is the sum of Bell-seam complements on
disjoint virtual halves, so gap one is attained by exciting one seam.
Any other onsite-status sector has an incident seam equal to the identity
term and energy at least one. A site unitary taking $\psi$ to a fixed
reference conjugates every parent to the same operator, proving equality
of the complete spectra. For a length-two periodic chain the two directed
seams act on distinct virtual halves; the same argument applies.

More explicitly, for a chain with bond set $\mathcal B$ and onsite
statuses $s_t\in\{0,1\}$, put
$A(s)=\sum_{(t,t+1)\in\mathcal B}s_ts_{t+1}$,
$D(s)=|\mathcal B|-A(s)$. Its spectral multiplicity polynomial is
$$
\operatorname{Tr}z^H
 =c_{\rm bdry}\sum_{s\in\{0,1\}^N}
       4^{N-\sum_ts_t}(9z)^{D(s)}(1+8z)^{A(s)},
\quad c_{\rm bdry}=\begin{cases}9,&\text{open},\\1,&\text{periodic}.
\end{cases}
\tag{112.21}
$$
This also displays the integer spectrum and its parameter independence.

On each true stationary block, the edge factor has unpaired maximally
mixed boundary halves and pure Bell states on internal seams. It has
nine eigenvalues $1/9$ for every positive block length, including one.
Thus (112.19) holds. A common trace-one ancillary state preserves trace
distance and every binary optimal risk; discarding it and adjoining it
are converse channels, so it cannot change minimax risk either.
The actual path amplitude is $3^{-(T+B)/2}$ times the product of the
positive $\psi$ amplitudes. For fixed endpoints there are
$3^{T-B}$ legal edge paths, giving squared mass $9^{-B}$ and (112.20).
There is one stationary factor per true block, with no preparation or
angular resampling at an internal seam. $\square$

### 112.6. The lifted physical floor and genuine global edge parity

**Theorem 112.7 (Every sparse segmentation retains the obstruction).**
For the lifted states the exact physical floor is
$$
\mathcal F_{{\rm lift},\mathcal S}(q)
 =r_B\sum_mR_T(m)^2
       \left(\frac q{2r_BP_T(m)+q}\right)^2.
\tag{112.22}
$$
Fix $a$ with $F<1/2$, $s_*<E_{\rm pair}$, and any specified supply
sequence with $B=o(T)$. The witness from Theorem 112.4 lies above
$p_T=e^{-E_{\rm pair}T}$ on both actual spectra, and
$$
\mathcal F_{{\rm lift},\mathcal S}(e^{-s_*T})
 \ge e^{-(E_{\rm coll}+s_*)T-o(T)}.
\tag{112.23}
$$
The actual lifted source-band and Wiener targets at rate $E_{\rm pair}$
also fail. No $B\log T=o(T)$ hypothesis is required.

Proof. In each endpoint sector the eigenvalues and source are
$r_BP_T(m)$ and $r_BR_T(m)$; summing over all $1/r_B$ endpoint sectors
gives (112.22). At $m_T$, (112.13) and $r_B=e^{-o(T)}$ give
$r_BP_T(m_T)>p_T$ eventually. At fixed $q=e^{-s_*T}$ the floor factor
has only $e^{-o(T)}$ loss, proving (112.23). For the actual band $j$
of $r_BP_T(m_T)$,
$$
\sum_z2^j Z_{z,j,j}\ge\frac{R_T(m_T)^2}{2P_T(m_T)}.
\tag{112.24}
$$
One endpoint alone loses the factor $r_B=e^{-o(T)}$. The Wiener lower
bound is analogous. Remainders may depend on the specified sparse
sequence; uniformity over all sparse sequences is not asserted. For
dense supplies (112.22) remains the exact formula, and the testing
identity remains exact; no sparse floor rate is extrapolated. $\square$

**Proposition 112.8 (One actual global edge-count parity memory).**
A genuine global nine-bit edge-count parity measurement on the common
edge factor also preserves the Bayes/minimax identity and a strict
source-band and small-floor obstruction for every $B=o(T)$ sequence.
Keep every realizable endpoint and mask and use its actual mass
$$
w_{z,\epsilon}=3^{-(T+B)}\sum_{n\bmod2=\epsilon}N_z(n).
\tag{112.25}
$$
In each nonzero sector $A=C=\operatorname{diag}(w_{z,\epsilon}P_T(m))$
and $D=\operatorname{diag}(w_{z,\epsilon}R_T(m))$.

Proof. Projecting a uniform legal edge vector onto its count parity
gives exactly (112.25). The same memory passes through every true
block; the sector is never normalized as an experiment. The masses
sum to one, and there are at most $512\cdot9^B$ sectors. The measurement
acts only on a common ancillary state, hence preserves all testing
identities. At least one actual mass is at least
$1/(512\cdot9^B)=e^{-o(T)}$. Using that sector in the preceding band
and floor proofs loses only $e^{-o(T)}$. Every other nonnegative sector
is retained. These are masks of the new fixed edge factor, not the
original Definition 94.1 weights or its deletion estimates. $\square$

### 112.7. Reversible laws, exact replay and attribution

There is also a concrete reversible law on the five-coordinate factor.
For positive $\psi$, put $\pi(j)=\psi_j^2$ and
$Lf(j)=\sum_k\pi(k)f(k)-f(j)$. Detailed balance follows from
$\pi(j)\pi(k)=\pi(k)\pi(j)$, and $L$ has eigenvalues $0,-1$.
Conjugation by $\operatorname{diag}(\sqrt\pi)$ sends $-L$ to
$I-|\psi\rangle\langle\psi|$. The product chain and pair-resampling
version similarly give the projector parents on this product factor.
These classical relaxation spectra do not identify classical
observations with the coherent collective POVM experiment.

The preserved author note is
[proof.txt](../../../replay/mps-positive-real-112/proof.txt), SHA-256
`a585fee6af07f761e191d66745e1c2b77db6e1df013ab6d955961b66f5ca99e0`;
the verbatim author replay is
[replay.py](../../../replay/mps-positive-real-112/replay.py), SHA-256
`250aa84ecc501be593d2907f5c308a72f407337cc1d10452e46fe87106ac71b9`.
They were authored by the MPS research agent on 11 December 2026 in
`continued-frontiers-dec11/mps`; the separate delivery agent audited
the mathematics, prepared this rendering, and added the explicit
resolvent identity and full spectral multiplicity formula above.
The manuscript is repo-derived in its question and source-aware
formulation. The five-coordinate construction and exact exponent are
the result proved here. No external literature-priority assertion or
external-review consensus is claimed. The standard ingredients are
the Helstrom binary pure-state formula, compact-group averaging,
three-symbol type bounds and exponential tilting, and the fixed-point
matrix-unit edge tensor. The exact earlier repository inputs and their
hashes are retained in the replay provenance, including the §111 note
and the source-weighted W1–W5 checkpoint.

The [portable exact replay](../../../replay/mps-positive-real-112/check_exact.py)
calls the preserved author's exact rational and Arb checks;
the [independent audit](../../../replay/mps-positive-real-112/independent_audit.py)
checks the saddle identities symbolically, recomputes the finite band
by a multinomial expansion, reconstructs every parity count by an
independent 512-character Walsh inversion, checks the transfer
characteristic polynomial and its two resolvent poles, and verifies
the parent spectral multiplicities and small-$s$ radicals. Run with
Python 3.12 or newer, python-flint and SymPy already available:
`PYTHONINTMAXSTRDIGITS=0 python3 -B replay/mps-positive-real-112/check_exact.py`.
The environment setting permits decimal serialization of large exact
rational certificates; it changes no arithmetic or assertion.

The finite witness uses $a=1/20$, $T=40$ and supply $(7,1,12,20)$,
including a singleton block, with every endpoint mass retained. It
checks both pair ridges, the complete selected band, the actual signed
source, the physical floor, and a global-even sector with one shared
memory. Arb checks $a=12/25$ and a sequence approaching $49/100$.
The asymptotic and all-segmentation claims follow from the proofs
above, not from finite samples. No floating eigensolver or Lean check
is invoked. The original $M(W,\delta)$ W5 source-band estimate and
positive-small-$s$ floor target remain unsettled.

## 追加锚（本行以下为增补区）

## 113. The exact physical floor at every segmentation density

This append evaluates the full floor (112.22) of the positive real
bond-three family in §112. Its fixed antecedent is Theory PR
[1193](https://github.com/the-omega-institute/trureturing-source-theories/pull/1193),
commit `b348fc5a886751be32e7018f08864d5f4179fc18`.
The supplied continuation note calls the same identity (27).
All endpoint sectors and all charges are retained, with their actual
physical masses. There is one shared angle over the entire supply.

Use $p=1/100$, $1/25<a<99/100$, $F=a+p$, $c=p/F$ and
$E_{\rm pair}=-2\log F$ from §112. Thus $0<p<c<1$. Write
$P_{q,T}(m)=[z^m](1-q+(q/2)(z+z^{-1}))^T$ and
$$
M_q(t)=1-q+q\cosh t,\qquad
I_q(x)=\sup_{t\in\mathbb R}\{xt-\log M_q(t)\},\qquad |x|\le1.
\tag{113.1}
$$
In particular $P_T=P_{p,T}$, $R_T=F^TP_{c,T}$,
$I_q(0)=0$ and $I_q(\pm1)=\log(2/q)$. All logarithms are natural.

**Theorem 113.1 (The full physical floor, uniformly in segmentation).**
Let $\mathcal S=(\ell_1,\ldots,\ell_B)$ be any deterministic supply
of positive integer lengths with sum $T\ge1$. Put
$\zeta_T=(B/T)\log9$. For every $s\ge0$,
$$
\begin{aligned}
-\frac1T\log\mathcal F_{{\rm lift},\mathcal S}(e^{-sT})
 &=\zeta_T+E_{\rm pair}+J(s-\zeta_T)
       +O_a\!\left(\frac{\log(T+1)}T\right),\\
J(u)&=\min_{0\le x\le1}\{2I_c(x)+2(u-I_p(x))_+\}.
\end{aligned}
\tag{113.2}
$$
The error constant depends only on the fixed parameter $a$, uniformly
over $1\le B\le T$, every arrangement of the block lengths and every
$s\ge0$. Consequently, for any specified sequence with
$B(T)/T\to\beta\in[0,1]$, putting $\zeta=\beta\log9$ gives the exact limit
$$
\lim_{T\to\infty}-\frac1T\log
 \mathcal F_{{\rm lift},\mathcal S_T}(e^{-sT})
 =\zeta+E_{\rm pair}+J(s-\zeta),\qquad s\ge0.
\tag{113.3}
$$
Formula (113.2) also applies when $B(T)/T$ has no limit.

Proof. The physical syntheses (112.20) have eigenvalues $r_BP_T(m)$
on both sides and actual source $r_BR_T(m)$, with $r_B=9^{-B}$.
Each of the $9^B$ endpoint sectors has the same mass. Thus their sum is
exactly
$$
\mathcal F_{{\rm lift},\mathcal S}(q)
 =r_B\sum_{m=-T}^TR_T(m)^2
       \left(\frac q{2r_BP_T(m)+q}\right)^2.
\tag{113.4}
$$
This rederives (112.22), including its prefactor. A length-one block
still has nine masses $1/9$ by (112.19); hence this argument includes
singletons and $B=T$ and uses the true blocks without seam resampling.

For clarity, the type estimate (112.8) is uniform on the entire grid:
$$
\log P_{q,T}(m)=-TI_q(m/T)+O_q(\log(T+1)),\qquad |m|\le T.
\tag{113.5}
$$
Indeed the step probabilities are $(q/2,q/2,1-q)$, all positive.
Each feasible type has mass between $(T+1)^{-3}e^{-TD}$ and
$e^{-TD}$, with at most $(T+1)^3$ types. Tilting, including the two
endpoint limits, identifies the constrained continuous minimum with
$I_q(m/T)$. For $m\ge0$ round $Tr_-$ down and set
$n_+=n_-+m$, $n_0=T-2n_--m$; exchange the signs for $m<0$.
The result is feasible and changes every count by at most two.
The modulus of $v\log v$ on $[0,1]$, and the finite logarithms of the
fixed step probabilities, change $TD$ by $O_q(\log(T+1))$ uniformly,
even if a minimizing coordinate vanishes. This proves both bounds.

For $q=e^{-sT}$ set $h=\log(2r_BP_T(m)/q)$. The elementary estimate
$0\le\log(1+e^h)-h_+\le\log2$, together with the 1-Lipschitz map
$v\mapsto v_+$, yields
$$
\log\left(\frac q{2r_BP_T(m)+q}\right)^2
 =-2T(s-\zeta_T-I_p(m/T))_++O_p(\log(T+1)).
\tag{113.6}
$$
The error is independent of $B,m,s$. Also
$\log R_T(m)^2=-T(E_{\rm pair}+2I_c(m/T))+O_a(\log(T+1))$.
For positive terms, the sum differs from its largest term by a factor
between one and $2T+1$. Applying this to (113.4) gives (113.2) first
with the minimum over the integer grid. The same entropy modulus gives
$|I_q(x)-I_q(y)|=O_q(\delta\log(e/\delta))$ for $|x-y|\le\delta$:
to increase the mean, move mass from $-1$ or $0$ to $+1$ until the
required change is reached, and reverse the direction to decrease it.
At most $\delta$ mass moves, since each move changes its step by at
least one. Apply this to a minimizing distribution in each direction
and use the entropy modulus. Thus rounding $x$
to the grid changes the objective by $O_a(\log(T+1)/T)$, uniformly in
$u=s-\zeta_T$. Symmetry permits $0\le x\le1$.
Finally $J$ is 2-Lipschitz in $u$, since every function minimized in
(113.2) is. This proves (113.3) for every $B/T$ limit, including both
endpoints, without assuming a rate of convergence for $B/T$. $\square$

**Proposition 113.2 (Closed formula and the endpoint branch).**
Put $L_p=I_p(1)=\log(2/p)=\log200$. The function in (113.2) is
$$
J(u)=\begin{cases}
0,&u\le0,\\
2I_c(x_u),&0<u<L_p,\quad I_p(x_u)=u,\quad 0<x_u<1,\\
2I_c(1)+2(u-L_p),&u\ge L_p.
\end{cases}
\tag{113.7}
$$
The inverse $x_u$ is unique. The formulas agree at $u=0$ and $u=L_p$.
In particular the full exponent in (113.3) is
$\zeta+E_{\rm pair}$ for $s\le\zeta$, and exactly $2s-\zeta$ for
$s\ge\zeta+\log200$.

Proof. For $0<q<1$, the tilted mean is
$\mu_q(t)=q\sinh t/(1-q+q\cosh t)$. It increases strictly in $t$,
maps $(0,\infty)$ onto $(0,1)$, and
$\partial_q\mu_q(t)=\sinh t/(1-q+q\cosh t)^2>0$ for $t>0$.
Therefore $I_c'(x)<I_p'(x)$ for $0<x<1$, while both derivatives are
positive. If $0<u<L_p$, on $x<x_u$ the objective has derivative
$2(I_c'-I_p')<0$; on $x>x_u$ its derivative is $2I_c'>0$.
For $u\ge L_p$ it decreases up to the endpoint, and for $u\le0$
its minimum is zero at $x=0$. Continuity gives both junctions.
Since $I_c(1)=\log(2F/p)=L_p+\log F$, substitution proves the
endpoint exponent $2s-\zeta$, including equality at the junction.
$\square$

**Corollary 113.3 (Dense physical failure and its scope).**
For $\zeta<s<\zeta+L_p$, the exact exponent is strictly smaller than
$E_{\rm pair}+s$ precisely when
$I_p(x_{s-\zeta})>2I_c(x_{s-\zeta})$. If $F<1/2$ this holds on a
positive interval immediately above $\zeta$. Whenever
$\zeta<E_{\rm pair}$, that interval contains an $s$ with
$0<s<E_{\rm pair}$. This includes positively dense segmentations.
There is no strict failure for $s\le\zeta$; on the endpoint branch
$s\ge\zeta+L_p$ it occurs exactly when $s-\zeta<E_{\rm pair}$.
If $F\ge1/2$, the exponent is at least $E_{\rm pair}+s$ for every
$\beta\in[0,1]$ and $s\ge0$. The collective Bayes/minimax exponent
remains exactly $E_{\rm coll}$ of Theorem 112.3 for every segmentation.

Proof. On the interior branch, subtracting $E_{\rm pair}+s$ gives
$2I_c(x_u)-u$, where $u=s-\zeta$. Since
$I_q''(0)=1/q$, one has
$$
I_p(x)-2I_c(x)=\frac{1-2F}{2p}x^2+o(x^2).
\tag{113.8}
$$
This proves the strict local failure when $F<1/2$ and permits
$0<u<E_{\rm pair}-\zeta$. The outer-branch comparisons follow by
subtracting $E_{\rm pair}+s$ from the explicit exponents in
Proposition 113.2. For $F\ge1/2$, the maximization in
(112.9)–(112.11) gives $I_p(x)-2I_c(x)\le0$ on $[0,1]$.
Hence every objective in (113.2) is at least $u$ for $u>0$:
if $I_p(x)\ge u$ use $2I_c(x)\ge I_p(x)$, and otherwise use
$2I_c(x)+2(u-I_p(x))\ge2u-I_p(x)>u$.
For $u\le0$ use $J=0$. This also covers the endpoint branch.
The testing identity is the exact common-ancilla identity (112.19),
which has no restriction on $B$. $\square$

### 113.1. Provenance and the original experiment

The supplied [dense-segmentation-floor.txt](../../../replay/mps-dense-floor-113/dense-segmentation-floor.txt)
provided the variational exponent and branch argument. This append
audits that argument against the retained native statements and proofs
of §112 at the fixed commit above, supplies the uniform finite-$T$
form (113.2), and makes the endpoint simplification explicit. The
[compact replay](../../../replay/mps-dense-floor-113/checks.py) checks
exact coefficient and physical-mass identities and finite exponent
comparisons; it does not replace the uniform analytic proof.

These are statements about the new physical dimension-45 family of
§112, with independent Haar priors on the two full circles. Formula
(113.4) is the floor before the additional parity measurement of
Proposition 112.8; its nonuniform parity-sector masses are not replaced
by $9^{-B}$. No dense parity-floor formula is inferred here. The
original three-state $M(W,\delta)$ with $r=1/75$, original masks,
central and four extreme deletions, signed source, $g$ and priors
remain distinct. Neither original W5 nor its positive-small-$s$ floor
target is settled. The interval $0<s<E_{\rm pair}$ in Corollary 113.3
refers to this new family's pair rate. No Lean, frozen coverage or
external literature-priority claim is made.

## 追加锚（本行以下为增补区）

## 114. A fixed-degree residual obstruction for the original projected source

This append uses Theory `013239407c694e15684b9d12a7ef6c59b9e9e998`, Definition 94.1 and §§109–111. It concerns the original real three-state family of base §1, with $r=1/75$ and $h=1$. The dimension-45 lifted example in §§112–113 is a different experiment. The result limits one residual certificate; the original common-floor assertion (61.5) remains open in its uncovered band.

Fix $B\ge1$, closed true endpoints $z=((v_b,v_b))_{b=1}^B$ and positive block lengths with even $T=\sum_b\ell_b\to\infty$ and $\ell_b/T\to\lambda_b>0$. Keep the single GLOBAL even directed-count mask. Both hypothesis priors are the original independent probability Haar frames: each null circle has mass $1/2$, and the merged alternative circle has mass one, with angular measure $d\theta/(2\pi)$. One frame is shared across all true blocks under each hypothesis. No sector is normalized and no preparation or parity reset is inserted at an internal cut. In actual count coordinates the full features are

$$
 f_\sigma(\theta)[n]=3^{-B/2}\sqrt{N_z(n)}\prod_e q_{0,\sigma,e}(\theta)^{n_e/2},
 \qquad g(\phi)[n]=3^{-B/2}\sqrt{N_z(n)}\prod_e q_{1,e}(\phi)^{n_e/2},
 \qquad n\equiv0\pmod2.
$$

Here $N_z(n)$ counts legal tuples in the TRUE blocks, edge $(i,j)$ means $j\to i$, and the Laurent chart is exactly Definition 94.1. Reversal inside each closed block preserves this mask, sends $f_+$ to $f_-$ and fixes $g$. Thus the unitary orientation reduction (111.1) holds on this supply: with full syntheses $X,Y$, the source-bearing block is $A=(X^*X+X^*RX)/2$, $C=Y^*Y$, $D=X^*Y$, while the odd block has exactly zero cross source. This retains both original half masses. Apply the original four distinct extreme deletions and rounded cutoffs $n_0=\lceil T/18000\rceil$, $n_1=\lceil T/9000\rceil$ and henceforth use $A,C,D$ for the central matrices. In particular the complete complex source is

$$
 D_{kl}=3^{-B}[\zeta^{-k}\xi^l]\Psi_{z,0}
       \big((q_{0,+,e}(\zeta)q_{1,e}(\xi))_e\big).
$$

The memory in $\Psi$ is shared across every true block. Before the orientation change each null-circle source has its original factor $1/\sqrt2$; the reduced source above has none. Set $E=E_{\rm pair}(1)$, $p=e^{-ET}$ and use the ORIGINAL projections

$$
 P_0=\mathbf1_{(p,1]}(A),\quad P_1=\mathbf1_{(p,1]}(C),\quad
 D^>=P_0DP_1,\quad A^>=A|_{\operatorname{ran}P_0},\quad C^>=C|_{\operatorname{ran}P_1}.
$$

**Theorem 114.1 (Original-source polynomial residuals).** On these projected matrix spaces put

$$
 \mathcal L X=A^>X+XC^>+pX,\qquad
 \mathcal M_sX=(A^>+tI)X(C^>+tI),\qquad t=e^{-sT}.
$$

For every fixed integer $m\ge0$ there are positive constants $c_m,C_m$ such that, eventually on the specified sequence,

$$
 \frac{c_m}{T}e^{-ET}\le
 \inf_{b\in\mathbb C^m}\left\|D^>-\sum_{j=1}^m b_j\mathcal Q^jD^>\right\|_F^2
 \le C_me^{-ET}. \tag{114.1}
$$

This holds for $\mathcal Q=\mathcal L$ and, uniformly for every fixed $0<s_0\le s\le E$, for $\mathcal Q=\mathcal M_s$. The coefficients may depend arbitrarily on $T$ and $s$. Thus every fixed-degree polynomial solve has residual squared of rate $E$. The unprojected central matrices satisfy the same conclusion. Constants need not be uniform in $m$, growing $B$, or varying supply sequences. The full direct sum over original sectors has the same residual obstruction, even with separately chosen coefficients of bounded degree in each sector, since its norm dominates the closed/even sector considered here.

*Proof.* Choose any actual pair $(\theta_*,\phi_*)$ attaining the maximum of $L(\theta,\phi)=\log\rho(\sqrt{q_{0,+}(\theta)\circ q_1(\phi)})$, so $L_*=-E/2$. Null transposition leaves this cross Perron root unchanged because the alternative is symmetric. Write $S=-\nabla^2L(\theta_*,\phi_*)$. It is positive semidefinite and nonzero: base (15.5)–(15.6) give $S_{22}\ge r^2/10>0$. No positive determinant is assumed. The self curvatures are

$$
 d_\delta=\frac1{12}\sum_e\frac{(q'_{\delta,e})^2}{q_{\delta,e}}>0
$$

at the respective reference angles; the derivative is in Definition 94.1's doubled-angle coordinate. Perron expansion and Proposition 90.2, with hats denoting full angular kernels, give locally uniformly on the scale $T^{-1/2}$,

$$
 \begin{aligned}
 \widehat A(\theta_*+x/\sqrt T,\theta_*+u/\sqrt T)&\longrightarrow k_0e^{-d_0(x-u)^2/2},\\
 \widehat C(\phi_*+v/\sqrt T,\phi_*+y/\sqrt T)&\longrightarrow k_1e^{-d_1(v-y)^2/2},\\
 e^{ET/2}\widehat D(\theta_*+x/\sqrt T,\phi_*+y/\sqrt T)&\longrightarrow d_*g(x,y),
 \quad g(x,y)=e^{-(x,y)S(x,y)^\mathsf T/2},\\
 k_0&=9^{-B}/128,\qquad k_1=9^{-B}/64,\qquad
 d_*=(3^{-B}/64)\prod_b(\Pi_*)_{v_bv_b}>0.
 \end{aligned} \tag{114.2}
$$

Here $\Pi_*$ is the cross Perron projector. Each closed self block contributes $(M^{\ell_b})_{v_bv_b}/3\to1/9$. The eight gauge characters among 512 all have positive total sign because $T$ is even and every endpoint is closed; they supply ONE factor $1/64$. Nongauge characters have a strict gap. The opposite-skew null kernel is exponentially small and the even-orientation block supplies the additional $1/2$ in $k_0$. These are the actual sector constants. Fixed positive length fractions justify the Perron projector limits in every block.

The positive transfer bound and circle injectivity also give

$$
 \|\widehat A\|_{\rm op}+\|\widehat C\|_{\rm op}\le C T^{-1/2},\qquad
 |\widehat D(\theta,\phi)|\le Ce^{-ET/2},\qquad \|D\|_F^2\le Ce^{-ET}.
 \tag{114.3}
$$

Indeed the self kernels have Gaussian envelopes $Ce^{-cT\operatorname{dist}(\theta,\phi)^2}$ by (15.5); Schur integration proves the operator bounds. Central compression preserves them. Normalized Haar integration shows that the local limits of $\sqrt T A$ and $\sqrt T C$ are commuting convolution operators $K_0,K_1$ with Fourier multipliers

$$
 a(\xi)=\frac{k_0}{\sqrt{2\pi d_0}}e^{-\xi^2/(2d_0)},\qquad
 c(\eta)=\frac{k_1}{\sqrt{2\pi d_1}}e^{-\eta^2/(2d_1)}.
$$

For either $Q=K_0+K_1$ or $Q=K_0K_1$, the functions $h_j=K_0K_1Q^jg$, $0\le j\le m$, are linearly independent on any open rectangle. To see this, the Fourier transform of $g$ is a positive Gaussian measure with full support on $\operatorname{ran}S$, including when this is a line. Along any nonzero ray in that support, both $a+c$ and $ac$ are strictly decreasing in the squared radius. Each therefore ranges over an interval. The multiplier $ac$ is everywhere positive. A linear dependence would force a polynomial to vanish on that interval, hence identically. The functions $h_j$ are real analytic, so a dependence on an open rectangle would extend globally. Their finite Gram on $[-1,1]^2$ is consequently positive definite.

Both original deletions must survive this argument. First, (109.2) bounds the Hilbert–Schmidt synthesis deletion by $\varepsilon_T$, with $\varepsilon_T^2\le C(1+T^2)75^{-T}+Ce^{-\Gamma T}$ and $\Gamma=917/17910000>158/3110321\ge E$. Product telescoping therefore transfers every fixed scaled product in (114.2) to the central matrices in local $L^2$: its error is at most a polynomial times $e^{ET/2}\sqrt T\varepsilon_T\to0$. Second, because each spectral projection commutes with its OWN Gram and both class norms are at most one,

$$
 \|A(D-D^>)C\|_F
 \le\|A(1-P_0)DC\|_F+\|AP_0D(1-P_1)C\|_F
 \le2p\|D\|_F. \tag{114.4}
$$

The left and right class multiplications commute with both solve operators. Their $\sqrt T$ scalings have bounded norms by (114.3), so (114.4) remains negligible after any fixed number of scaled powers, including the local normalization. This is why BOTH class factors are kept. A bare bound $\|D-D^>\|=O(\sqrt p)$ would not suffice.

Put $\bar A=\sqrt T A^>$, $\bar C=\sqrt T C^>$, and $\bar{\mathcal Q}=\sqrt T\mathcal L$ or $T\mathcal M_s$. The preceding limits yield, in $L^2([-1,1]^2)$,

$$
 e^{ET/2}\operatorname{ker}(\bar A\bar{\mathcal Q}^jD^>\bar C)
 (\theta_*+x/\sqrt T,\phi_*+y/\sqrt T)\longrightarrow d_*h_j(x,y).
 \tag{114.5}
$$

Finite real integral compositions prove this using the Gaussian self envelopes and the globally bounded scaled cross kernel; truncation to a large box followed by Gaussian tail bounds justifies dominated convergence even for singular $S$. The ridge terms vanish since $\sqrt T p\to0$ and $\sqrt Tt\to0$, uniformly for $s\ge s_0$.

The finite Gram in (114.5) converges to a positive definite matrix. Its smallest eigenvalue is eventually bounded below. The coefficient of $h_0$ in a residual is one, so this bound holds uniformly over ALL other complex coefficients, however large or $T$ dependent. Returning to normalized angular measure contributes the two-angle Jacobian $T^{-1}(2\pi)^{-2}$. Thus the squared norm of the postfiltered residual is at least $c_mT^{-1}e^{-ET}$. The bounded norms of $\bar A,\bar C$ give the same lower bound for the residual itself. Rescaling coefficients between $\mathcal Q$ and $\bar{\mathcal Q}$ is a bijection. Taking all coefficients zero proves the upper bound by (114.3). Omitting (114.4) proves the unprojected case. This proves (114.1). $\square$

For clarity, the consequence concerns the following particular upper certificates. For a Galerkin trial $X$ and residual $R=D^>-\mathcal LX$, completion of the square gives $K_p^>=2\operatorname{Re}\langle D^>,X\rangle-\langle X,\mathcal LX\rangle+\langle R,\mathcal L^{-1}R\rangle$. Its Galerkin variational term is nonnegative. Replacing only the remainder by $\|R\|_F^2/p$ makes this upper certificate at least $c_m/T$. Using $\mathcal L\ge3pI$ changes only the constant.

For the real two-sided exponential ridge, retain EXACTLY (111.14)'s normalization

$$
 \Phi^>(t)=t\langle D^>,\mathcal M_s^{-1}D^>\rangle
 =t\|(A^>+tI)^{-1/2}D^>(C^>+tI)^{-1/2}\|_F^2,\qquad p\le t\le1.
$$

The Galerkin remainder is $t\langle R,\mathcal M_s^{-1}R\rangle$. The crude replacement $\|R\|_F^2/t$, using $\mathcal M_s\ge t^2I$, makes its upper certificate at least $c_mT^{-1}e^{-(E-s)T}$ for every fixed $s>0$. Using $(p+t)^2I$ improves this by at most four. Thus these fixed-degree residual-norm certificates miss the target $e^{-ET+o(T)}$; this does not lower-bound $\Phi^>(t)$, $K_p^>$, a deep band mass, the physical $F$, or an optimal testing error. Residual mass can occur at polynomial spectral scales. Weighted residual estimates, increasing degree, rational approximations and local analytic solves remain possible; (111.23) is unresolved.

The new `repo-derived` step is the actual local source profile, its nonsingular finite function Gram, and the two-class postfilter transferring that obstruction through BOTH original spectral projections. Section 109 already proves flat positive-moment rates and a separate NON-MPS moment ambiguity; §110 supplies a normalized-column defect; §111 supplies the orientation reduction, seam trials and Wiener target. The earlier one-block complex-packet proof bounds one particular unprojected trial and supplies no projected-source premise here. Standard polynomial spectral-measure reasoning is used; no external literature-priority claim is made.

The submitted exact replay was rerun unchanged with only output writes redirected. All saved fields matched. An independent implementation using SymPy's algebraic number field reconstructed all 54 original entries on supplies $(8)$ and $(4,4)$, their four positive degree-three minimum residuals, and separately the genuine Galerkin equations. These finite fixtures are UNPROJECTED at diagnostic ridge $1/1000$. An independent 320-bit Arb calculation, differentiating the characteristic polynomial rather than eigenvectors, reproduced the actual $(0,0)$ chart Hessian and all twelve positive local profile residuals through degree six. That pair is a fixture, with no global optimality claim. The asymptotic projected theorem rests on the proof above. No Lean/kernel verification or official acceptance is claimed.

The scoped formalization parent is [#1136](https://github.com/the-omega-institute/trureturing-requests/issues/1136). Existing request [#1856](https://github.com/the-omega-institute/trureturing-requests/issues/1856) supplies the physical Galerkin residual interface; [#1842](https://github.com/the-omega-institute/trureturing-requests/issues/1842) supplies the Haar energy equivalence. The original floor request [#1241](https://github.com/the-omega-institute/trureturing-requests/issues/1241) remains unresolved by this obstruction. The audited author proof has SHA-256 `8f8236d1f002270f200b6734e0cfb9a44485317a6c79d70cfea333c51abdace1`; its mathematical authorship is retained. Exact input and replay hashes are preserved in the audit checkpoint.

## 追加锚（本行以下为增补区）

## 115. Polynomial spectral localization and a rational weighted remainder for the original MPS

This `repo-derived` append continues §114 and the exact original experiment at Theory pin `9d97fe29dee55daedbdc8f76733a2037dbcd2473`. It localizes the fixed-degree obstruction after BOTH original projections, and constructs a rational trial with a small full weighted remainder. The variational part of that trial retains the unknown Wiener rate. Neither result establishes a new full-floor interval, resolves (111.23), or contradicts the original physical assertion (61.5). The different experiment in §§112–113 is not an input.

### 115.1. The unchanged physical source and polynomial bands

For the localization, use exactly Theorem 114.1: $r=1/75$, $h=1$, fixed $B\ge1$, closed true endpoints $z=((v_b,v_b))_{b=1}^B$, even $T\to\infty$, and $\ell_b/T\to\lambda_b>0$. A single frame is shared across the true blocks. Keep ONE global even directed-edge-count mask, all legal multiplicities $N_z(n)$, and the original count feature

$$
 3^{-B/2}\sqrt{N_z(n)}\prod_e q_{\delta,\sigma,e}^{n_e/2},
 \qquad n\equiv0\pmod2.
$$

An edge $(i,j)$ means $j\to i$. The angular mass is $d\theta/(2\pi)$; the null orientations each have mass $1/2$, and the duplicate alternative circles merge to mass one. The blockwise reversal unitary gives §114's source-bearing $A=(H+B_{\rm rev})/2$, $C=Y^*Y$, $D=X^*Y$, with an exactly source-free odd null block. Before that unitary, each null source has its original factor $1/\sqrt2$; the reduced source has none. The squared stationary factor remains $3^{-B}$. No endpoint sector is normalized, and no parity reset or preparation is inserted inside a true block.

The central labels are exactly the four-extreme deletion of Definition 94.1 intersected with $|k|\le\lceil T/18000\rceil$ and $|l|\le\lceil T/9000\rceil$. Retain its original complex source coefficient with negative first Fourier index and positive second index. Put $E=E_{\rm pair}(1)$, $p=e^{-ET}$, and retain the ORIGINAL projections

$$
 P_0=\mathbf1_{(p,1]}(A),\qquad P_1=\mathbf1_{(p,1]}(C),\qquad
 D_p=P_0DP_1.
 \tag{115.1}
$$

Below, $A,C$ denote the restrictions to these two ranges. For a fixed $s_0>0$ with $s_0\le s\le E$, set

$$
 \begin{gathered}
 t=e^{-sT},\quad u=T^{-3/2},\quad
 H_0=\mathbf1_{[u,\infty)}(A),\quad H_1=\mathbf1_{[u,\infty)}(C),\\
 \mathcal LX=AX+XC+pX,\qquad
 \mathcal M_tX=(A+tI)X(C+tI),\qquad
 \mathcal Q=\sqrt T\,\mathcal L\ \text{or}\ T\mathcal M_t.
 \end{gathered}
 \tag{115.2}
$$

These additional $H_0,H_1$ are analysis projections commuting with the original cuts; they do not change the physical preparation. Operator norms of superoperators mean the induced norms on the Hilbert space of Frobenius matrices.

**Theorem 115.1 (Polynomial localization through both original projections).** For every fixed integer $m\ge0$, let $R_b=D_p-\sum_{j=1}^m b_j\mathcal Q^jD_p$. Eventually on the specified sequence, uniformly for $s_0\le s\le E$,

$$
 c_mT^{-1}e^{-ET}\le
 \inf_{b\in\mathbb C^m}\|H_0R_bH_1\|_F^2
 \le C_me^{-ET}.
 \tag{115.3}
$$

The lower bound holds for every coefficient vector, including arbitrarily large $T$-dependent complex coefficients. The positive constants depend on the fixed degree and supply sequence; no growing-degree or growing-$B$ uniformity is asserted.

*Proof.* Write $\bar A=\sqrt T A$, $\bar C=\sqrt T C$ and $V_j=\mathcal Q^jD_p$. Equation (114.3) gives

$$
 \|\bar A\|+\|\bar C\|\le K,\qquad
 \|D_p\|_F\le Ke^{-ET/2},\qquad \|\mathcal Q\|\le K_Q.
 \tag{115.4}
$$

The ridge terms vanish uniformly for $s\ge s_0$. By (114.5), the actual kernels of $\bar A V_j\bar C$, multiplied by $e^{ET/2}$ and evaluated at $(\theta_*+x/\sqrt T,\phi_*+y/\sqrt T)$, converge in $L^2([-1,1]^2)$ to $d_*h_j$. The finite Gram of $h_0,\ldots,h_m$ is positive definite. These are the actual profiles with $k_0=9^{-B}/128$, $k_1=9^{-B}/64$, and $d_*=(3^{-B}/64)\prod_b(\Pi_*)_{v_bv_b}>0$ from (114.2). Their established limits already include the central deletions and BOTH original ridge projections, using (114.4).

The extra truncation satisfies $\|\bar A(1-H_0)\|,\|(1-H_1)\bar C\|\le T^{-1}$. Since the left and right class multiplications commute with $\mathcal Q$, for fixed $j$,

$$
 \|\bar A(V_j-H_0V_jH_1)\bar C\|_F
 \le K_jT^{-1}e^{-ET/2}.
 \tag{115.5}
$$

Conversion from the global Frobenius norm to the locally normalized $L^2$ norm costs at most $2\pi\sqrt T e^{ET/2}$, so this error is $O(T^{-1/2})$. The truncated finite Gram has the same positive definite limit. Therefore, for every $c\in\mathbb C^{m+1}$,

$$
 \left\|\bar A H_0\left(\sum_{j=0}^m c_jV_j\right)H_1\bar C\right\|_F^2
 \ge c_mT^{-1}e^{-ET}\sum_{j=0}^m|c_j|^2.
 \tag{115.6}
$$

Here the two-angle probability-Haar Jacobian is exactly $(2\pi)^{-2}T^{-1}$. Bounded postfilter norms remove $\bar A,\bar C$. Set $c_0=1$, $c_j=-b_j$ for the lower bound; $b=0$ and (115.4) give the upper bound. Since $u\gg p$ eventually, these polynomial bands lie in the original above-ridge spaces and are source-bearing. No Rayleigh quotient has been substituted for a spectral projection. More generally, the same argument works for positive $u_T$ with $Tu_T\to0$, since its local error is $O(Tu_T)$. It does not establish capture at a fixed multiple of $T^{-1/2}$. $\square$

### 115.2. Galerkin coefficients and the weighted split

For any matrix on the projected spaces, define the EXACT weighted remainder

$$
 W_t(R)=t\langle R,\mathcal M_t^{-1}R\rangle
 =t\sum_{a,b}\frac{|R_{ab}|^2}{(\lambda_a+t)(\mu_b+t)},
 \tag{115.7}
$$

where the entries are in the true class eigenbases. The four $H_0/H_1$ rectangles add without cross terms.

**Proposition 115.2 (Actual fixed-degree coefficients and weighted localization).** For $m\ge1$, let $X_G$ be the Galerkin solution for $\mathcal Q$ in $\operatorname{span}\{D_p,\mathcal QD_p,\ldots,\mathcal Q^{m-1}D_p\}$, and write $R_G=D_p-\mathcal QX_G=D_p-\sum_{j=1}^m b_j\mathcal Q^jD_p$. Then

$$
 \|b\|_2\le C_mT,\qquad \|R_G\|_F^2\le C_mT^2e^{-ET}.
 \tag{115.8}
$$

For $m=0$ put $R_G=D_p$. For either operator in (115.2),

$$
 c_me^{-(E+s)T}\le W_t(H_0R_GH_1)
 \le C_mT^5e^{-(E+s)T}.
 \tag{115.9}
$$

The lower bound holds for every $R_b$; the infimum over $b$ has upper bound $C_mT^3e^{-(E+s)T}$. Moreover,

$$
 \begin{aligned}
 W_t(R_G)-W_t((1-H_0)R_G(1-H_1))&\le C_mT^{7/2}e^{-ET},\\
 W_t(D_p)-W_t((1-H_0)D_p(1-H_1))&\le CT^{3/2}e^{-ET}.
 \end{aligned}
 \tag{115.10}
$$

All uniformities and physical hypotheses are those of Theorem 115.1.

*Proof.* Set $\mu_j=\langle D_p,\mathcal Q^jD_p\rangle$. Galerkin orthogonality gives the genuine equation, rather than the least-squares normal equation,

$$
 Hb=v,\qquad H_{ij}=\mu_{i+j-1},\quad v_i=\mu_{i-1},\quad 1\le i,j\le m.
 \tag{115.11}
$$

Since $0<\mathcal Q\le K_QI$, (115.6), also with its constant column omitted, implies

$$
 z^*Hz\ge K_Q^{-1}\left\|\sum_{i=1}^m z_i\mathcal Q^iD_p\right\|_F^2
 \ge c_mT^{-1}e^{-ET}\|z\|_2^2.
$$

Also $|v_i|\le K_ie^{-ET}$, proving (115.8). These are coefficients for the RESCALED operator: the $j$th residual coefficient for unscaled $\mathcal L$ or $\mathcal M_t$ is multiplied by $T^{j/2}$ or $T^j$, respectively. Rescaling $X_G$ gives the original solve trial and the same residual.

On high/high the weight in (115.7) is at most $t/u^2=T^3t$. On the whole projected space, (115.4) and $s\ge s_0$ imply $\mathcal M_t^{-1}\succeq cTI$ eventually. Theorem 115.1 and (115.8) give (115.9), with its lower bound for every $b$. Taking $b=0$ gives the restricted infimum upper bound. On every rectangle containing at least one high eigenvalue, the weight is at most $1/u=T^{3/2}$. Summing these orthogonal contributions and using (115.8) proves (115.10). $\square$

Thus the actual fixed-degree high/high weighted obstruction has rate $E+s$, although a crude global inverse bound would suggest $E-s$. Every part of the bare-source Wiener energy with at least one eigenvalue $\ge T^{-3/2}$ already has a rate-$E$ upper bound on this physical sector. The remaining uncontrolled part is the ACTUAL low/low source

$$
 p<\lambda<T^{-3/2},\qquad p<\mu<T^{-3/2},
 \tag{115.12}
$$

with the weights (115.7). This includes intermediate scales. The local Gaussian limit and (115.5) give no source-energy bound there, nor a complete polynomial/deep separation.

### 115.3. A rational trial for the full weighted remainder

The next construction applies in EVERY original central sector of Definition 94.1, with or without the two original projections; it needs no closed-endpoint or local-limit hypothesis. Use $A,C,D_p$ on the projected spaces, or replace them throughout by the full original central $A,C,D$. All original endpoint, parity and orientation weights, as well as all complex source phases, remain included.

**Theorem 115.3 (Explicit rational weighted remainder).** For any $0<t\le1$, put

$$
 \begin{gathered}
 M=\lceil\log_2(1/t)\rceil,\quad k=M+1,\quad n=(M+1)(M+2),\\
 \sigma_j=2^{j-M}\quad(0\le j\le M+1),\qquad
 \rho(x)=\prod_{j=0}^{M+1}\frac{\sigma_j-x}{\sigma_j+x},\qquad
 r(x)=\rho(x)^k,\quad f(x)=\frac{1-r(x)}x,\\
 U=A+tI,\quad V=C+tI,\qquad X=f(U)D_pf(V).
 \end{gathered}
 \tag{115.13}
$$

The singularity of $f$ at zero is removable. Its exact scalar rational type is $(n-2,n)$ PER CLASS. There are $M+2$ distinct class shifts $t+\sigma_j$, each of multiplicity $M+1$, and the smallest shift satisfies $t+2^{-M}\ge3t/2$. The residual $R=D_p-\mathcal M_tX$ satisfies

$$
 \begin{aligned}
 W_t(R)&\le9\,3^{-2M-2}\|D_p\|_F^2/t\\
 &\le(2/9)^M\|D_p\|_F^2
 \le t^\alpha\|D_p\|_F^2\le t^2\|D_p\|_F^2,\\
 \alpha&=\frac{\log(9/2)}{\log2},\qquad 2<\alpha<3.
 \end{aligned}
 \tag{115.14}
$$

For the original source, $R_0=79/72$ and (109.5)'s bare-source upper estimate give, at $t=e^{-sT}$,

$$
 W_t(R)\le R_0^{2B}e^{-(E+\alpha s)T}.
 \tag{115.15}
$$

This bound holds throughout $0<s\le E$, without first locating the endpoints of an uncovered interval. Direct summation over all original sectors costs at most $64\,9^B$; for $B=o(T)$ the total overhead is $e^{o(T)}$. The per-class degrees are $O((sT+1)^2)$, with $O(sT+1)$ distinct shifts. No low-precision or uniform conditioning claim is made.

*Proof.* Since the actual class Grams are positive contractions, each eigenvalue $x$ of $U$ or $V$ belongs to $[t,1+t]\subset[2^{-M},2]$. A dyadic shift lies in $[x,2x]$, giving one Cayley factor of modulus at most $1/3$; every other factor has modulus at most one. Hence $\|r(U)\|,\|r(V)\|\le\varepsilon=3^{-M-1}$. This includes $t=1$, when $M=0$. Also $2^{-M}\le t<2^{1-M}$, so the smallest shift is at least $3t/2$.

List the shifts cyclically $k$ times as $\sigma'_1,\ldots,\sigma'_n$. Put $\mathrm{Den}(x)=\prod_i(x+\sigma'_i)$ and $\mathrm{Num}(x)=\prod_i(\sigma'_i-x)$. Since $n$ is even, their leading $x^n$ terms cancel, whereas the $x^{n-1}$ coefficient of $\mathrm{Den}-\mathrm{Num}$ is $2\sum_i\sigma'_i>0$. Its constant term is zero. Thus $f=(\mathrm{Den}-\mathrm{Num})/(x\mathrm{Den})$ has numerator degree exactly $n-2$ after the removable zero is canceled. There is no cancellation at a negative pole, proving the stated type and multiplicities. This sharpens the author's valid upper type $(n-1,n)$.

The EXACT residual identity is

$$
 R=r(U)D_p+D_pr(V)-r(U)D_pr(V),\qquad
 \|R\|_F\le(2\varepsilon+\varepsilon^2)\|D_p\|_F\le3\varepsilon\|D_p\|_F.
 \tag{115.16}
$$

Since $\mathcal M_t\succeq t^2I$, this gives the first bound in (115.14). Next $1/t\le2^M$, and $(2/9)^M=(2^{-M})^\alpha\le t^\alpha$. The comparison $\alpha>2$ follows from $9/2>4$. Alternatively, $9^{-M}\le8^{-M}\le t^3$ gives the final $t^2$ bound directly, without logarithmic constants. The upper bound $\|D_p\|_F^2\le R_0^{2B}e^{-ET}$, also valid for the unprojected bare source, gives (115.15).

There is a finite shifted-solve formula with no division by $U$ or $V$ at the target shift:

$$
 f(x)=\sum_{i=1}^n\frac2{\sigma'_i+x}
       \prod_{h<i}\frac{\sigma'_h-x}{\sigma'_h+x}.
 \tag{115.17}
$$

It follows by telescoping $1-\prod_i v_i=\sum_i(1-v_i)\prod_{h<i}v_h$, with $v_i=(\sigma'_i-x)/(\sigma'_i+x)$. Its poles in each original class variable are precisely $-(t+\sigma_j)$; it does not invoke the target inverse at shift $t$. $\square$

### 115.4. The variational term and the unresolved original floor

**Proposition 115.4 (Exact variational status).** With the rational trial of Theorem 115.3 and $\delta=2\varepsilon+\varepsilon^2<1$, the original projected Wiener quantity satisfies

$$
 \begin{aligned}
 \Phi^>(t)&=t\bigl[2\operatorname{Re}\langle D_p,X\rangle
                  -\langle X,\mathcal M_tX\rangle\bigr]+W_t(R),\\
 0&\le W_t(R)\le\delta^2\Phi^>(t),\\
 (1-\delta^2)\Phi^>(t)&\le
 t\bigl[2\operatorname{Re}\langle D_p,X\rangle-\langle X,\mathcal M_tX\rangle\bigr]
 \le\Phi^>(t),\qquad 1-\delta^2\ge32/81.
 \end{aligned}
 \tag{115.18}
$$

*Proof.* Completion of the square gives the first identity. In the true class eigenbases,

$$
 R_{ab}=\bigl[r(\lambda_a+t)+r(\mu_b+t)
              -r(\lambda_a+t)r(\mu_b+t)\bigr](D_p)_{ab}.
$$

The scalar multiplier has modulus at most $\delta$, which proves the second line and then the third. Since $\varepsilon\le1/3$, $\delta\le7/9$ and $1-\delta^2\ge32/81$. $\square$

Consequently, a rate-$E$ upper bound for the rational variational value is equivalent up to fixed constants to the still unknown rate-$E$ bound for $\Phi^>(t)$. Bounding the bracket in (115.18) by $e^{-ET+o(T)}/t$, uniformly over all original sectors and relevant scales, remains necessary for W5. The rational theorem controls the FULL weighted REMAINDER, not that source-sensitive variational term. Equations (115.10)–(115.12) isolate the remaining low/low energy on the closed/even localization sector, without bounding it. There is no full-floor asymptotic interval or strict original physical violation here. The all-sector asymptotic criterion (111.23), (61.5), and the unrestricted minimax exponent remain unresolved; the one-sector finite certificate (111.14) is not extrapolated. The physical transfer of §§90–94,106 retains its original uniform-energy hypothesis.

### 115.5. Source attribution, independent audit and replay boundary

This append renders the 11 December 2026 author note *Original MPS: polynomial spectral localization and a rational weighted remainder*. Its mathematical authorship and attribution to §114's local profiles, Gram nonsingularity, exact physical kernels, central deletions and original two-projection argument are retained. The author adds the polynomial localization, Galerkin coefficient bound, weighted split and displayed elementary Cayley-product construction. The independent audit accepts those bounds and supplies the sharper exact rational type. This is repository-derived mathematics; no external literature-priority claim or exhaustive literature search is asserted.

The six supplied files are preserved byte-for-byte under [replay/mps-weighted-ridge-115](../../../replay/mps-weighted-ridge-115). The exact author source and check files are [proof.txt](../../../replay/mps-weighted-ridge-115/author/proof.txt), SHA-256 `5523ff08ee2c0b3f87718e3ec99ddfabd2cb1ffdd71cafbd6dfa6a0f54b17cb3`; [checks.py](../../../replay/mps-weighted-ridge-115/author/checks.py), `555b09105fced077811e48042a12115cfd536d71df8b87c040b3a873ccd29ce0`; and [verification.json](../../../replay/mps-weighted-ridge-115/author/verification.json), `201e49481a1c7e98891f4ea9a2b265a7fcd0bdf696e25656be88c1e8b99b4ddf`. The research input was `renewal-wu-compression-dec11/mps-weighted-ridge` in the assigned persistent research workspace.

The exact independent [verdict](../../../replay/mps-weighted-ridge-115/independent/mps-weighted-ridge-independent-verdict.txt) has SHA-256 `cb35af6e59e9500c1881065d7caa3cafdfda1b2f3025833595496b1bedfe5126`; its [checker](../../../replay/mps-weighted-ridge-115/independent/mps-weighted-ridge-independent-checks.py) has `2697aae6517509f3cd30705746cf54b9ca21b1cf41602d38fca77abf75a8011f`; and its [results](../../../replay/mps-weighted-ridge-115/independent/mps-weighted-ridge-independent-checks.json) have `f1c193b3db8dc2301036f8c2a4030557430ea69b2a4a3f080390e723b02e5923`. These three artifacts were relocated unchanged from the shared checkout to the assigned `mps-weighted-ridge-audit` directory after the read-only audit; paths inside the preserved files describe that original execution, not a new output destination.

All three source volumes were read at the exact research pin. Their complete SHA-256 digests are, respectively, base `b12ee8e95bb276fce600b453f83b969bd26cba49f227ff32440dc4d0eaea67d9`, Continuation I `76e3a6dbb3b46133c8eb25fc9a849a78c541cbe96c16915f0e7fb0af0602fd5d`, and Continuation II before this append `bbf165b64b7e570c38ab1752032acb0229ce7d15a25a0258b2de2a52b96ab372`. The append is prepared on current `origin/dev` while preserving every earlier byte and registered record. The original files, their hashes and their local paths remain recorded in the supplied provenance; publication does not replace that provenance with the drafting revision.

The author replay reports 483 exact scalar checks and four physical rational controls. The independent replay imports no author verification code: it derives the literal Definition 94.1 chart in an exact algebraic field, uses a legal-count dynamic program with one global parity filter after true-block composition, and reconstructs all 54 entries of the original central $A,C,D$ fixtures for supplies $(8)$ and $(4,4)$, with closed vertices $(0)$ and $(0,1)$. The exact entry hashes match the author fixtures. There are 18 and 16 retained even-count cells, and six nonreal source entries in the second fixture. It passes 798 exact scalar assertions, four exact degree-two genuine Galerkin controls distinguished from least squares, and eight 256-bit Arb rational-residual/completion-of-square controls at $t=1,1/2,3/10,1/8$.

These finite controls are UNPROJECTED at diagnostic ridges. They do not certify a nonempty original above-ridge band at small $T$ or replace the asymptotic proof. The exact scripts retain their original local path constants; their stored execution provenance and outputs are preserved. The publication replay invokes the exact routines with path constants rebound in memory, without modifying the snapshots or invoking their output-writing entry points. No Lean/kernel verification, frozen coverage or official mathematical acceptance is claimed.

Existing formalization thread [#1856](https://github.com/the-omega-institute/trureturing-requests/issues/1856) owns the physical residual/Galerkin interface and can track (115.3)–(115.11), the rational remainder and (115.18). Existing floor thread [#1241](https://github.com/the-omega-institute/trureturing-requests/issues/1241) retains the unresolved all-sector source-energy and physical transfer question. This append supplies scoped lemmas for those threads, not a claim that either broader request is complete.

## 追加锚（本行以下为增补区）

## 116. A finite all-endpoint physical POVM and the original projected even source

This `repo-derived` append renders the author result *Original stationary MPS: a finite all-sector energy and physical POVM certificate*, independently approved in the linked scientific audit, at research pin `f7793740bb84fe42c7b0242c5f57b55d00445f38`. It proves a finite original-model result at ONE clock and ONE true block, and separately controls §115's actual projected even/closed source at that clock. All preceding bytes, definitions, source versions and outstanding asymptotic claims are retained.

### 116.1. The same physical experiment and a finite all-sector certificate

Use the column transitions and tensors of §§1,94, with $r=1/75$, $h=1$, $\delta\in\{0,1\}$, $P=\mathbf1\mathbf1^T/3$, and a real orthonormal frame $(u_1,u_2)$ in $\mathbf1^\perp$:

$$
 M(W,\delta)=P+r(I-P)+r(u_1u_2^T+\delta u_2u_1^T),\qquad
 B_{ij}(M)=\sqrt{M_{ij}}|i\rangle\langle j|.
$$

Fix $T=600000$ and supply $\mathcal S=(T)$, with one stationary preparation and one frame throughout the block. For each of the NINE original ordered endpoint sectors $z=(i,j)$, the unnormalized path column is

$$
 v_{\delta,\sigma,z}(\theta)[x]=3^{-1/2}\prod_{t=1}^T
 \sqrt{q_{\delta,\sigma,x_tx_{t-1}}(\theta)},\quad x_0=j,\ x_T=i,
 \qquad
 q_{\delta,\sigma,ij}(\theta)=\frac{74+3\mathbf1_{i=j}}{225}
 +\frac{\sigma(1-\delta)}{225}\sin\frac{2\pi(i-j)}3
 +\frac{1+\delta}{225}\cos\left(\theta+\frac{2\pi(i+j)}3\right).
 \tag{116.1}
$$

The two null orientations $\sigma=\pm1$ have Haar mass $1/2$ each with angular measure $d\theta/(2\pi)$; the duplicate alternative circles merge with mass one. Endpoints are not normalized. There is no internal seam, extra preparation, frame resampling or parity reset. Set $E=E_{\rm pair}(1)$ as in (111.2), $p=e^{-ET}$, and retain its exact bracket $2/49375\le E\le158/3110321$. Thus

$$
 2^{-44}<p_{\rm lo}:=e^{-600000\cdot158/3110321}\le p
 \le p_{\rm hi}:=e^{-600000\cdot2/49375},\qquad
 p_{\rm lo}>5.79515434181657\cdot10^{-14}.
 \tag{116.2}
$$

**Theorem 116.1 (One fixed collective POVM on all nine original sectors).** In this exact experiment there is a single real binary collective POVM $\mathsf E=(\mathsf E_0,\mathsf E_1)$ on the supplied edges, independent of the unknown frame and of the priors, whose conditional errors obey

$$
 \sup_{\text{all null frames}}R_0(\mathsf E)<4.043\cdot10^{-8},\qquad
 \sup_{\text{all alternative frames}}R_1(\mathsf E)<3.622\cdot10^{-8}.
 \tag{116.3}
$$

Both null orientations and all physical parity coherences are included. With both Haar priors its equal-prior Bayes error is $<5.003\cdot10^{-11}<2000p$. No efficient implementation is asserted.

*Proof.* Write $a_{\delta,\sigma,z,k}$ for the Fourier coefficients of the FULL columns (116.1), which need not be finite Fourier polynomials. At cutoffs $n_0=50,n_1=90$, define the positive Fourier substates $Q_\delta=\sum_{z,\sigma,|k|\le n_\delta}w_{\delta,\sigma}|a_{\delta,\sigma,z,k}\rangle\langle a_{\delta,\sigma,z,k}|$. Parseval gives $\rho_{\delta,H}=Q_\delta+\Delta_\delta$, $\Delta_\delta\succeq0$. These enlarged unpinched cutoffs are NOT Definition 94.1's original central covariance.

For $Y_0=4/5,Y_1=2/5$, put $b_\delta=(1+\delta)/225$, $m_\delta(Y)=8/25-b_\delta(\cosh Y-1)>0$, and $L_\delta(Y)=1+3b_\delta^2\sinh^2Y/(4m_\delta(Y))$. On the strip, $\operatorname{Re}q\ge m_\delta$, its real column sums are one, and the three sine squares sum to $3/2$. The inequality $|x+iy|\le x+y^2/(2m)$ for $x\ge m>0$ gives $\sum_i|q_{ij}|\le L_\delta$. Principal square roots are holomorphic and periodic there. True path summation gives $\sum_z\|v_{\delta,\sigma,z}(\theta+iy)\|^2\le L_\delta^T$. Shifted Parseval and weighted Cauchy–Schwarz therefore give, respectively,

$$
 \operatorname{Tr}\Delta_\delta\le\tau_\delta:=2L_\delta^T e^{-2(n_\delta+1)Y_\delta},\qquad
 \sup_\theta\sum_z\|v_{\delta,\sigma,z}-v_{\delta,\sigma,z,n}\|^2
 \le\beta_\delta:=\frac{2\tau_\delta}{1-e^{-2Y_\delta}}.
 \tag{116.4}
$$

The trace bound already sums all endpoints with their orientation weights; no extra factor nine is charged. The certificate proves $\tau_0<2.645\cdot10^{-26}$, $\tau_1<6.984\cdot10^{-24}$, $\beta_0<6.627\cdot10^{-26}$ and $\beta_1<2.537\cdot10^{-23}$.

The exact endpoint kernel is $U_{ab,ij}(\theta,\phi)=(\sqrt{q_a(\theta)\circ q_b(\phi)}^{\,T})_{ij}/3$, with entrywise square root and direct matrix power. For $\pi(i)=\epsilon i+t$ modulo three, substitution in (116.1) gives $q_{\delta,\sigma,\pi(i)\pi(j)}(\theta)=q_{\delta,\sigma\epsilon,ij}(\epsilon\theta+4\pi\epsilon t/3)$. Hence there are three identical closed energies and six identical ORDERED open energies. With $H,B,C,F$ the $++$, $+-$, alternative and cross Fourier matrices, an open endpoint retains the full null Gram $\frac12\left(\begin{smallmatrix}H_{ij}&B_{ij}\\B_{ij}^*&H_{ji}\end{smallmatrix}\right)$ and source $2^{-1/2}\binom{F_{ij}}{F_{ji}}$. No cross-orientation interaction is discarded. Closed-endpoint reversal gives the exact source-bearing Gram $(H+B)/2$ and source $F$, with exactly source-free odd block as in (111.1).

For each retained actual Gram pair $A,C$ and its complete signed source $D$, use the TRUE eigenbases to define

$$
 \Phi_z(t)=t\operatorname{Tr}[(A+tI)^{-1}D(C+tI)^{-1}D^*],\qquad
 K_z=\sum_{a,b}\frac{|d_{ab}|^2}{\lambda_a+\mu_b}.
 \tag{116.5}
$$

Actual syntheses give $d_{ab}=\sqrt{\lambda_a\mu_b}\langle u_a,v_b\rangle$; zero modes have zero source. Positive contractions imply $\lambda+\mu\le2$, whence $\int_0^1dt/((\lambda+t)(\mu+t))\ge1/(\lambda+\mu)$ and $K_z\le\int_0^1\Phi_z(t)dt/t$. Bessel's inequality gives $\Phi_z(t)\le181t$. Each positive spectral term has logarithmic derivative in $[-1,1]$. On a scale interval of ratio $r$, endpoint upper bounds $U,V$ therefore bound its integral by $\min\{(r-1)U,(r-1)V,2\sqrt{rUV}\}$ and its maximum by $\sqrt{rUV}$.

The author checker encloses every Gram entry using direct $3\times3$ powers on a $384\times384$ grid at 256-bit Arb precision. The strip kernel majorant is $(L_\delta L_{\delta'})^{T/2}/3$. Summing every nonzero alias in each coordinate gives entry errors $<4.377\cdot10^{-107}$ for $H,B$, $<1.628\cdot10^{-43}$ for $C$ and $<4.080\cdot10^{-43}$ for $F$, below the added real and imaginary entry radii $10^{-39}$. Full ball inverses at $t=2^{-m}$, $m=0,4,\ldots,48$, and the preceding continuous interpolation give

$$
 \int_{2^{-48}}^1\Phi_{\rm closed}(t)\frac{dt}t<7.465812\cdot10^{-13},\quad
 \int_{2^{-48}}^1\Phi_{\rm open}(t)\frac{dt}t<7.465812\cdot10^{-13},\qquad
 K:=\sum_zK_z<1.250661\cdot10^{-11}.
 \tag{116.6}
$$

The last bound uses the UNROUNDED interval endpoints, multiplicities three and six, and the entire omitted interval bounded by $9\cdot181\cdot2^{-48}<5.787371\cdot10^{-12}$. It is an actual inverse-weighted energy bound, with all intervening and smaller scales covered, not a sampled-scale inference or a solve-remainder bound.

On the supported range take $\mathsf E_0=(Q_0+Q_1)^{-1/2}Q_0(Q_0+Q_1)^{-1/2}$, completed as a real positive contraction on the complement, and $\mathsf E_1=I-\mathsf E_0$. Conjugate Fourier labels occur together, so this POVM can be real. The homogeneous square-root inequality of §§14,20 bounds the sum error on the substates by $8K$; adding positive tails bounds Haar Bayes error by $4K+(\tau_0+\tau_1)/2<5.003\cdot10^{-11}$. A vector Fourier polynomial of degree $n$ has pointwise squared norm at most $(2n+1)$ times its Haar mean squared norm. The individual null mass $1/2$ costs a factor two. Applying an effect square root and $\|x+y\|^2\le2\|x\|^2+2\|y\|^2$ gives the pointwise bounds $32\cdot101K+2\beta_0<4.043\cdot10^{-8}$ and $16\cdot181K+2\beta_1<3.622\cdot10^{-8}$. The exact unrounded certificate proves both strict comparisons. $\square$

**Corollary 116.2 (The same-source floor for every independent original prior pair).** At this same $T$ and supply, for EVERY independent pair $\pi_0,\pi_1$ of Borel probability priors on the original full frame classes, including atomic, singular and supply-dependent priors, the SAME POVM has equal-prior error $<4.1\cdot10^{-8}$. With the actual unnormalized endpoint eigenpairs of those physical mixtures, the original common floor (13.1) satisfies

$$
 F_\pi(q)=\sum_{z,a,b}\frac{q^2\lambda_a\mu_b|\langle u_a,v_b\rangle|^2}{(\lambda_a+\mu_b+q)^2}
 <2.05\cdot10^{-8}q\quad(\text{EVERY }q>0),\qquad
 F_\pi(e^{-sT})<400000e^{-(E+s)T}\quad(\text{EVERY }s\ge0).
 \tag{116.7}
$$

*Proof.* Integrate (116.3) against each prior; no Haar density or domination assumption is needed. The general physical inequality $K_\pi/2\le R_\pi(\mathsf E)$ gives $K_\pi<8.2\cdot10^{-8}$ for $K_\pi=\sum_{z,a,b}\lambda_a\mu_b|\langle u_a,v_b\rangle|^2/(\lambda_a+\mu_b)$. For $x,q>0$, $q^2/(x+q)^2\le q/(4x)$ since $(x-q)^2\ge0$. Apply this to the SAME source weights to obtain $F_\pi(q)\le qK_\pi/4$. The certified scalar comparison $2.05\cdot10^{-8}<400000p_{\rm lo}\le400000p$ proves the second bound. $\square$

### 116.2. The actual original even/closed source and both ridge projections

**Proposition 116.3 (Continuous finite comparison for §115's original source).** At the same true supply $(600000)$, for EACH closed endpoint $(v,v)$ retain ONE GLOBAL even directed-count mask, its original feature $3^{-1/2}\sqrt{N_z(n)}\prod_eq_e^{n_e/2}$ for $n\equiv0\pmod2$, and Definition 94.1's four-extreme deletion and ORIGINAL central labels $|k|\le34$, $|l|\le67$. Use the source-bearing $A=(H+B)/2$, $C$, $D=F$ with the original complex coefficient convention (negative first Fourier index, positive second), and the ORIGINAL projections $P_0=\mathbf1_{(p,1]}(A)$, $P_1=\mathbf1_{(p,1]}(C)$, $D_p=P_0DP_1$ at $p=e^{-ET}$. Then

$$
 \Phi_{\rm projected}(t)\le\Phi_{\rm unprojected}(t)
 <3.543\cdot10^{-15}<p/5\quad(\text{EVERY }p\le t\le1),\qquad
 \|D_p\|_F^2>1.44099\cdot10^{-21}.
 \tag{116.8}
$$

The positive low/low subsum with $p<\lambda,\mu<T^{-3/2}$ is bounded by the same upper bound throughout this range. Its nonzeroness is not asserted. For ANY actual projected trial $X$, including §115's rational trial, its variational term $t[2\operatorname{Re}\langle D_p,X\rangle-\langle X,(A+tI)X(C+tI)\rangle]$ is at most $\Phi_{\rm projected}(t)$.

*Proof.* At $d=T/2=300000$, the four deleted extremes are outside these central intervals; the even-mask stripped factor in Definition 94.1 is exactly one. The eight gauge terms of the SINGLE 512-character filter have positive signs at even $T$ and closed endpoints. Proposition 90.2 bounds the actual even kernel minus $U/64$ by $e_{\rm par}=(79/216)(125/128)^{(T-3)/4}<3.780\cdot10^{-1546}$. Real-torus integration gives the SAME Fourier-coefficient error. Restrict the enclosed full matrices, divide by 64 and add this radius to enclose the original even matrices; no complex parity continuation is assumed. Reversal still preserves this global mask and keeps the odd block source-free.

Full ball inverses at $m=0,4,\ldots,44$ and the continuous maximum bound above give an unrounded upper $3.5428370914232448709\ldots\cdot10^{-15}$ on $[2^{-44},1]$, covering $[p,1]$ by (116.2), and smaller than $p_{\rm lo}/5$. In the TRUE class eigenbases, the projected energy and low/low energy are positive subsum restrictions of the unprojected energy. This proves the comparison without substituting a bracket endpoint for the actual ridge or assuming arbitrary compression commutes with inversion. Completion of the square gives the variational comparison.

For $t_{ij}=\operatorname{Tr}(D^*A^iDC^j)$, $i,j\in\{0,1\}$, the moment certificate gives $t_{11}-p_{\rm hi}(t_{10}+t_{01})>2.17163485262027\cdot10^{-27}$. Rows with $\lambda\le p$ and columns with $\mu\le p$ contribute at most $p_{\rm hi}(t_{10}+t_{01})$ to $t_{11}$. On the retained rectangle $\lambda\mu\le\operatorname{Tr}(A)\operatorname{Tr}(C)$. Dividing the positive margin by these traces proves the squared-source lower bound. The exact permutation identity transfers it to all three closed endpoints. $\square$

### 116.3. Exact remaining quantifiers, attribution and portable evidence

The UNRESOLVED original criterion remains (111.23): on EACH specified legal supply sequence with $B=o(T)$, one needs $\max_{\nu,\,0\le m\le\lfloor ET/\log2\rfloor}\Phi_\nu(2^{-m})\le e^{-ET+o(T)}$ with ONE remainder uniform over ALL original sectors and Wiener scales on that sequence. In §115's closed/even localization, the actual energy with $p<\lambda,\mu<T^{-3/2}$, including intermediate scales, still lacks this asymptotic control. The finite prefactor 400000 at ONE clock supplies no $T$-uniform prefactor, $o(T)$ remainder, growing-degree bound, variable-$B$ theorem or other-contrast theorem. It determines no unrestricted minimax exponent, new asymptotic full-floor interval or physical failure of (61.5). The original broader problem retains every fixed contrast and legal sparse supply quantifier. The Gaussian local limit and §115's small weighted remainder are not used as a deep-band source-energy bound; §§112–113 concern a different experiment.

The physical model, original projections, orientation masses, pair brackets, parity gap, square-root measurement inequality and Wiener formulation are credited inputs from base §§1,14,20,55,61, Continuation I §§89–94 and Continuation II §§106–115. The author contributes the finite ALL-ENDPOINT unpinched inverse-energy/POVM certificate, the original even/closed comparisons, and the pointwise all-prior consequence. The standard strip/Parseval mechanism is specialized with the displayed constants. The independent Codex scientific audit approves precisely this finite scope. No Pro review, worldwide priority search, Lean/kernel verification, frozen coverage or official mathematical acceptance is claimed.

The byte-preserved [author proof](../../../replay/mps-finite-original-116/author/proof.txt), [full checker](../../../replay/mps-finite-original-116/author/check.py), [symmetry/floor derivation](../../../replay/mps-finite-original-116/author/derive_bounds.py), exact interval outputs and source-status reads are published with the independent [audit](../../../replay/mps-finite-original-116/independent/audit.txt), [checker](../../../replay/mps-finite-original-116/independent/independent_recheck.py), results and full native replay evidence. Their complete byte hashes, lengths and research pin are in [manifest.json](../../../replay/mps-finite-original-116/manifest.json). In particular the original proof hash is `c52d46f81ffce9547c224eb6bcc0cb6e905084b04349ef8ad96e1f721b5d10ba`; the independent audit hash is `6a61f09c21ae75a4231b28a4db65a4430d9dccd2786fa2ee5066a5bf45d354c5`. The three pinned source hashes are base `b12ee8e95bb276fce600b453f83b969bd26cba49f227ff32440dc4d0eaea67d9`, Continuation I `76e3a6dbb3b46133c8eb25fc9a849a78c541cbe96c16915f0e7fb0af0602fd5d`, and Continuation II `1d680f7572b169167c38d9c32701ab94a3c23c252d3491d0f561bd2358f666f1`.

The independent audit reran both EXACT author scripts in full, reproducing every mathematical field (elapsed time and the resulting input-file hash are distinguished). Its own implementation imports NO author verification code: it rebuilds the original real frames, uses all points of a DIFFERENT $400\times400$ grid with distinct left/right origins, reverses transform order, performs shifted solves, and independently checks nine selected matrix scores plus all four source moments. Every compared interval overlaps. Its scalar reconstruction uses EVERY author scale enclosure. Selected independent matrix scales and a complete author replay are distinct evidence, not two independent full-scale computations.

For an offline portable replay, install `python-flint==0.6.0` and `sympy==1.14.0`, then run `python3 -B replay/mps-finite-original-116/run.py --output /new/output-directory` from a checkout containing this append. The adapter verifies all snapshot hashes and the exact pinned byte prefixes of the three source volumes, rebinds only output/input path globals and the source-hash callback in memory, and actually runs the unchanged numerical routines at 256 bits and one thread. It writes outside the snapshots and checks equality of mathematical result fields. Existing source-status reads identify [#1241](https://github.com/the-omega-institute/trureturing-requests/issues/1241), whose prior §115 follow-up links [#1856](https://github.com/the-omega-institute/trureturing-requests/issues/1856). These threads receive bounded formalization follow-ups for (116.3), (116.7) and (116.8); the all-sector asymptotic request stays open.

## 追加锚（本行以下为增补区）

## 117. A source-bearing good-pattern low/low obstruction and conditional sign mechanism

This `repo-derived` append renders the supplied *Original MPS good-pattern low/low source: a source-bearing obstruction to positive real-frame conditioning* and its independent scientific audit. Both were checked at Theory `9b09f74bd7483c8c139af469d28445f55bd98b6e`; their three MPS source volumes have exactly the same bytes at this append's base `8b9e42838d2f5511ccfb5bfa266de8257502de63`. The original model and external/source attribution of §§1,8,33,48,116 are retained. This extends §116's finite closed/even comparison by proving nonzero **good** low/low source; every preceding byte and outstanding asymptotic claim is preserved.

Use exactly (116.1), $r=1/75$, $h=1$, one true stationary block, one frame throughout it, independent Haar frame priors, null orientation masses $1/2$ and merged alternative mass one. For each unnormalized closed endpoint $z=(v,v)$ retain the **one global even directed-count mask**, whose feature is $3^{-1/2}\sqrt{N_z(n)}\prod_e q_e^{n_e/2}$, $n\equiv0\pmod2$, and Definition 94.1's four-extreme deletion and central labels. Write $Z=(X+RX)/2$ for the even null orientation synthesis and $Y$ for the alternative, so

$$
 A=Z^*Z=(H+B_{\rm rev})/2,\quad C=Y^*Y,\quad D=Z^*Y=F,\quad
 p=e^{-ET},\quad E=E_{\rm pair}(1),\quad u=T^{-3/2},\quad
 P_0=\mathbf1_{(p,1]}(A),\ P_1=\mathbf1_{(p,1]}(C),\quad
 L_0=\mathbf1_{(p,u)}(A),\ L_1=\mathbf1_{(p,u)}(C).
$$

Here $R$ reverses the actual words. Set $N=\lfloor T/7\rfloor$, $\tau=1/100$, and use precisely §§98–100's seven-edge cut tuples and witness-plane patterns: $P_{\rm bad}$ retains fewer than $\tau N$ informative windows, $P_{\rm good}=I-P_{\rm bad}$, $D_G=Z^*P_{\rm good}Y$, $D_B=Z^*P_{\rm bad}Y$. Thus $D=D_G+D_B$. The odd **total** source vanishes; no commutation of a pattern projection with reversal is assumed, and this append concerns the even orientation component. For a source $S$, define in the TRUE class eigenbases

$$
 W_t(S)=t\sum_{a,b}\frac{|S_{ab}|^2}{(\lambda_a+t)(\mu_b+t)}.
$$

**Theorem 117.1 (Finite physical source and signed kernel at every scale).** At $T=600000$, supply $(600000)$, the central labels are $[-34,34]$ and $[-67,67]$. For $a=3\cdot10^{-11}$, $b=2\cdot10^{-9}$, $J=(a,b)$, $E_0=\mathbf1_J(A)$, $E_1=\mathbf1_J(C)$, one has, at all three closed endpoints,

$$
 p<a<b<u,\qquad E_0\le L_0\le P_0,\quad E_1\le L_1\le P_1,\qquad
 \|E_0D_GE_1\|_{\rm F}>10^{-27}.
 \tag{117.1}
$$

For **every** $t>0$, the real angular kernel of

$$
 X_t=\sqrt t\,(A+tI)^{-1/2}L_0D_GL_1(C+tI)^{-1/2}
 \tag{117.2}
$$

takes both positive and negative values. The same holds without the inverse weights and with $L_0,L_1$ replaced by $E_0,E_1$. Quantitatively,

$$
 W_t(E_0D_GE_1)>10^{-54}\frac{t}{(b+t)^2}\quad(t>0),\qquad
 W_t(L_0D_GL_1)<7.087\cdot10^{-15}\quad(p\le t\le1).
 \tag{117.3}
$$

*Proof.* The exact pair bracket $2/49375\le E\le158/3110321$ gives $p\le e^{-600000\cdot2/49375}<2.786089\cdot10^{-11}<a<b<u=2.151657414559676\ldots\cdot10^{-9}$. Hence the window lies inside both original spectral cuts, independently of the unknown actual ridge.

For $x\ge0$ put $h(x)=xb/((x+a)(x+b))$, $q=b/(\sqrt a+\sqrt b)^2$ and $\alpha=b/(2(a+b))$. Differentiation gives $0\le h\le q$ everywhere and $h\le\alpha$ outside the OPEN window, including its endpoints. Splitting $D=E_0DE_1+(I-E_0)D+E_0D(I-E_1)$ and applying the Frobenius triangle inequality and within-class functional calculus proves

$$
 \|E_0DE_1\|_{\rm F}\ge
 \frac{\|h(A)^kDh(C)^k\|_{\rm F}-2\alpha^kq^k\|D\|_{\rm F}}{q^{2k}}.
 \tag{117.4}
$$

The outward interval certificate at $k=128$ encloses $\|D\|_{\rm F}=5.996843957183683\ldots\cdot10^{-10}$ and $\|h(A)^{128}Dh(C)^{128}\|_{\rm F}=2.095206503840290\ldots\cdot10^{-53}$, bounds the leakage by $7.486544\cdot10^{-62}$, and proves the right side of (117.4) $>1.0270318292298054\cdot10^{-27}$. Power 64 has a negative margin; power 192 supplies another positive certificate. Lemma 100.3 gives $\|D_B\|_{\rm F}<7.110\cdot10^{-618}$ at this clock, so subtraction proves (117.1). This is a source-coupled certificate, using no eigensolver or inference from class ranks.

The checker recomputes §116's literal $3\times3$ path-power kernel at 512 bits, one thread, on a $576\times576$ grid divisible by three, with negative first/positive second Fourier index and complex entries retained. The raw alias errors for $H,B_{\rm rev}$, $C$, $D$ are respectively below $2.369\cdot10^{-179}$, $7.283\cdot10^{-81}$, $1.825\cdot10^{-80}$, less than the added $10^{-75}$ radius on EACH complex component. The eight gauge characters of the SINGLE 512-character even filter give $U/64$; Proposition 90.2 adds the real-torus coefficient radius $(79/216)(125/128)^{\lfloor(T-3)/4\rfloor}<3.802\cdot10^{-1546}$. No complex parity continuation is used. The four extreme labels lie outside the central intervals. Positive-shift ball inverses enclose the rational filters of the exact physical Grams.

For either Gram $Q$, with dimension $d_Q$, constant label $e_0$ and $H_Q=\mathbf1_{[u,\infty)}(Q)$, the real angular polynomial with coefficient vector $c_Q=QH_Qe_0$ obeys

$$
 h_Q(\theta)>0\quad\text{if}\quad
 m_Q:=Q_{00}-\sum_{k\ne0}|Q_{k0}|-\sqrt{d_Q}\,u>0.
 \tag{117.5}
$$

Indeed $Qe_0$ has pointwise lower bound given by the first two terms, while $\|Q(I-H_Q)e_0\|_2\le u$ and Fourier evaluation costs $\sqrt{d_Q}$. The actual matrices certify $m_A>9.5488592125084552\cdot10^{-5}$ and $m_C>9.4421879558771526\cdot10^{-5}$, with $d_A=69$, $d_C=135$. These are strictly positive tests in the complementary HIGH spectral spaces, also retained above $p$.

For precision, set $e(\theta)_k=e^{ik\theta}$, $K_S(\theta,\phi)=e(\theta)^*Se(\phi)$ and $h_Q(\theta)=e(\theta)^*c_Q$. The real word maps, symmetric labels and real spectral functions preserve conjugation compatibility, so these kernels are real. If $S=L_0SL_1$, high/low orthogonality gives

$$
 \int h_A(\theta)K_S(\theta,\phi)\,\frac{d\theta}{2\pi}
 =c_A^*Se(\phi)=0,
$$

and likewise on the right with $h_C$. A continuous kernel of one sign with this strictly positive test must vanish identically. Nonzero $S$ therefore takes both signs. By (117.1), the source in (117.2) is nonzero; its inverse square-root factors are invertible and preserve its low spectral ranges for EVERY $t>0$. The same proof applies to the $J$ rectangle. Its eigenvalues are $<b$, proving the lower bound (117.3), which is $>1.25\cdot10^{-46}$ at $t=b$. The upper bound follows from §116's CONTINUOUS total-source bound $3.5428370914232448709\ldots\cdot10^{-15}$, weighted triangle inequality and the bad-source bound below. Finally (116.1)'s exact vertex-permutation covariance transports the even mask, central labels, full witness-plane family and true spectral cuts from $(0,0)$ to all $(v,v)$. It gives no new ordered-open-endpoint reduction. $\square$

**Proposition 117.2 (The good source retains the entire remaining weighted question).** Put $c_\times=13814/13819$, $p_\times=3098986675611904/77883695068359375$, $D_\tau=D_{\rm Bern}(\tau\Vert p_\times)$ and $B_T=c_\times^{-1}e^{-ET/2-ND_\tau}$. Lemma 100.3 and contraction by the orientation component and true cuts give $\|D_B\|_{\rm F}\le B_T$. For EVERY $p\le t\le1$,

$$
 W_t(L_0D_BL_1)\le B_T^2/t\le c_\times^{-2}e^{-2ND_\tau},\qquad
 \left|\sqrt{W_t(L_0DL_1)}-\sqrt{W_t(L_0D_GL_1)}\right|
 \le\sqrt{W_t(L_0D_BL_1)}.
 \tag{117.6}
$$

*Proof.* Each denominator in $W_t$ is at least $t^2$; $t\ge p=e^{-ET}$ cancels the $e^{-ET}$ in $B_T^2$. The second inequality is the weighted Hilbert norm triangle inequality, including the mixed term. Bernoulli curvature gives the exact comparison

$$
 \frac{D_\tau}{7}\ge
 \frac{(p_\times-\tau)^2}{14p_\times(1-p_\times)}
 =\frac{86129515937358619480152030724081}{51913526526096735690020246862831616},
 \qquad 2D_\tau/7>0.00331819>158/3110321\ge E.
$$

The floor in $N$ costs a bounded factor. Thus a rate-$E$ upper bound with ONE remainder uniform over $p\le t\le1$ for the total low source is equivalent to that bound for the good component on this sector. Pattern orthogonality is not assumed to survive the spectral cuts. $\square$

**Proposition 117.3 (Conditional large-$T$ sign mechanism).** On the same original one-block closed/even family, the positive high-space tests exist for all sufficiently large even $T$ (the audit gives the safe threshold $T\ge2000000$). At any such $T$ for which the ACTUAL source $L_0D_GL_1\ne0$, its kernel (117.2) takes both signs for every $t>0$. For a specified low/low subrectangle the required premise is nonzero source after THAT rectangle's two true class cuts.

*Proof.* On an arc $|\theta-\phi|\le T^{-1/2}$ the original same-orientation unsigned closed self kernel is at least $(8/75)e^{-1/5184}$, by the entry lower bound $8/25$, derivative bound $2/225$ and entrywise geometric/arithmetic mean comparison. Proposition 90.2 gives an even self kernel eventually at least $1/1200$. The null even-orientation kernel contains half that nonnegative self kernel, whence both full constant columns have uniform lower bound $c_T=1/(2400\pi\sqrt T)$. In the global even mask the full features are finite Laurent polynomials of degree $T/2$. Embed the central labels in that full space. Section 93's synthesis tail $\tau_*=2(200/199)^9e^{-\Gamma T}$, $\Gamma=917/17910000>E$, and product telescoping bound the constant-column pointwise deletion loss by $2\sqrt{T+1}\sqrt{\tau_*}$. No extreme lies in the central cutoffs for these $T$. The high-cut loss is at most $\sqrt{T/4500+3}\,T^{-3/2}$. Both losses are $o(c_T)$, so $QH_Qe_0$ is strictly positive. At $T=2000000$, the respective lower/loss bounds are $c_T>9.37829\cdot10^{-8}$, deletion $<2.376\cdot10^{-19}$ and high cut $<7.479\cdot10^{-9}$; both loss ratios decrease thereafter. The preceding zero-positive-moment argument now applies whenever the stated source is nonzero. $\square$

Nonzero good low/low source is certified here ONLY at $T=600000$; no existence at infinitely many clocks follows from Proposition 117.3. The unresolved target remains $\sup_{p\le t\le1}W_t(L_0D_GL_1)\le e^{-ET+o(T)}$ with ONE remainder uniform in $t$ along the original even-$T$ one-block sequence. The finite bounds give no growing-$T$ rate. The specific tested premise that the localized good source is pointwise nonnegative, hence directly a positive conditioned path law, is false; it was not a theorem of the pinned manuscript or the advisory sibling answer. Signed Loewner comparisons remain available. All-sector, all-sparse-supply and other-contrast quantifiers, and the original (61.5)/W5 question, remain open.

The credited inputs are §§87,90,93–94,98–100,109–111,114–116: the original physical masses and projections, pattern bound, orientation reduction, analytic deletion, interval kernel and continuous finite upper bound. The supplied author contributes the rational window, nonzero good source and complementary-high sign argument; the independent Codex audit approves this finite scope and conditional mechanism. External composite-testing context remains credited to Milán Mosonyi, Zsombor Szilágyi and Mihály Weiner, [*On the error exponents of binary state discrimination with composite hypotheses*](https://arxiv.org/abs/2011.04645v2); their finite-pure-collection theorem supplies no continuum exponent here. The advisory Pro response supplies no proof of positivity or deep-band source mass. No new external priority, Pro concurrence, Lean/kernel verification, official acceptance or publication is claimed by this preparation.

The [portable bundle](../../../replay/mps-good-pattern-117/README.txt) preserves one copy of the [author proof](../../../replay/mps-good-pattern-117/author/proof.txt), script and certificate and the [independent audit](../../../replay/mps-good-pattern-117/independent/audit.txt), checkers and results; its manifest records byte hashes and source prefixes. It reuses the existing §116 carrier without copying it. The audit recorded full author replay and a separate $600\times600$ reconstruction with shifted origins, reversed transform order, independent resolvent-difference filters and entrywise norms, plus exact witness-family and scalar checks. The preparation's observed replay receipt records fresh execution of all four checks and field comparisons. Reconstruction from all twelve older §116 scale enclosures is distinguished from recomputing those older matrix inverses. From a Theory checkout containing the bundle, install `python-flint==0.6.0` and run `python3 -B replay/mps-good-pattern-117/run.py --repo . --output /new/output-directory`. All preserved snapshots remain byte-exact; only path, output and verified source-identity plumbing is adapted in memory.

## 追加锚（本行以下为增补区）

## 118. A uniform physical ridge reduction to literal three-state transfers

This `repo-derived` append renders *Original MPS: a uniform source-bearing Wiener reduction to finite 3x3 transfer matrices* and its independently approving scientific audit. Its base is Theory `9a721fa6bf18f55b528bf1927644cd4c5650b30b`, read by immutable Git operations. All three MPS volumes at that base are byte-identical to the author's pin `1105aa3e4ac98693e9ed570ce4c927d17914d563` and the audit's pin `e0db3410cc04388b8cc6a4e60d441ad438227eac`. This extends §§115–117 to every specified sparse closed supply and gives both directions of a finite transfer reduction. It does not change any earlier text or settle W5.

### 118.1. Original physical data and a finite auxiliary score

Fix $h=1$, even $T$, and a true stationary supply $\mathcal S=(\ell_1,\ldots,\ell_B)$ of positive integer lengths summing to $T$. Every endpoint tuple considered here is CLOSED: $z=((v_b,v_b))_{b=1}^B$, $v_b\in\{0,1,2\}$. Under each hypothesis there is one common physical frame throughout the entire supply; the two hypothesis frames have independent probability Haar measures. Null orientation masses remain $1/2,1/2$, and the duplicate alternative circle is merged to mass one. No endpoint sector is normalized. The only mask is the ONE globally even aggregate directed-count mask $\epsilon=0$; no parity is imposed separately on a true block.

Use exactly Definition 94.1's doubled-angle chart, with $(i,j)$ denoting $j\to i$:

$$
 q_{\delta,\sigma,ij}(\theta)
 =\frac{74+3\mathbf1_{i=j}}{225}
 +\frac{\sigma(1-\delta)\sin(2\pi(i-j)/3)}{225}
 +\frac{(1+\delta)\cos(\theta+2\pi(i+j)/3)}{225}.
 \tag{118.1}
$$

Here $\delta=0,1$, the null has $\sigma=\pm1$, and the alternative is independent of $\sigma$. Write $E=E_{\rm pair}(1)$, $p=e^{-ET}$ and $u=T^{-3/2}$. The original bracket is $2/49375\le E\le E_{\max}:=158/3110321$. For labels $a,b\in\{0+,0-,1\}$ define the literal positive real transfer and its legal-path kernel by

$$
 H_{ab}(\theta,\phi)_{ij}=\sqrt{q_{a,ij}(\theta)q_{b,ij}(\phi)},\qquad
 U_{ab,z}(\theta,\phi)=3^{-B}\prod_{b'=1}^B
       [H_{ab}(\theta,\phi)^{\ell_{b'}}]_{v_{b'},v_{b'}}.
 \tag{118.2}
$$

There is exactly one stationary factor $1/3$ per TRUE block, with no internal preparation. Let $X_+,X_-,Y$ be the full unmasked angular syntheses. Word reversal in each true block is a physical self-adjoint involution $R$, with $X_-=RX_+$ and $RY=Y$. Thus $Z_U=(X_++X_-)/2$ is the source-bearing even orientation synthesis, and its full kernels are

$$
 A_U=(U_{++,z}+U_{+-,z})/2,\qquad C_U=U_{11,z},\qquad D_U=U_{+1,z}.
 \tag{118.3}
$$

These expressions retain the original null half masses. The odd TOTAL source vanishes; an odd good-pattern source is not asserted to vanish. No commutation of $P_G$ with $R$ or a class state is assumed.

Take double Fourier coefficients with negative first and positive second index, retaining all complex entries and probability Haar normalization. Compress (118.3) to $|k|\le m_0=\lceil T/12000\rceil$, $|l|\le m_1=\lceil T/6000\rceil$, obtaining $A_F,C_F,D_F$ for each closed tuple. Define

$$
 J_T(t)=\frac1{64}\sum_{z\ {\rm closed}}(64t)
 \operatorname{Tr}\!\left[(A_F+64tI)^{-1}D_F(C_F+64tI)^{-1}D_F^*\right].
 \tag{118.4}
$$

This auxiliary score has at most $(2m_0+1)+(2m_1+1)$ labels per tuple. Its entries are computed solely from powers of the literal $3\times3$ matrices (118.2). It uses ordinary unmasked physical Fourier columns, with no polynomial parity memory, class eigenvectors or low-band inverses in its definition. Its enlarged cutoffs do not change the original experiment.

On the ORIGINAL side retain exactly Definition 94.1: on the global even mask the stripped root is one, $d=T/2$, the four distinct deleted extremes are $\{d,d-1,-d,-d+1\}$, and the surviving labels are intersected with $|k|\le n_0=\lceil T/18000\rceil$, $|l|\le n_1=\lceil T/9000\rceil$. None of these deletions is undone. Let $Z,Y$ denote the resulting even-null and alternative central syntheses, with $A=Z^*Z$, $C=Y^*Y$, $D=Z^*Y$, and keep the TRUE original projections

$$
 P_0=\mathbf1_{(p,1]}(A),\quad P_1=\mathbf1_{(p,1]}(C),\qquad
 L_0=\mathbf1_{(p,u)}(A),\quad L_1=\mathbf1_{(p,u)}(C).
 \tag{118.5}
$$

The low bands are OPEN at both ends. In particular eigenvalues equal to $p$ or $u$ are in their complements. Use precisely §§98–100's seven-edge cut tuples and witness-plane patterns. Put $N=\sum_b\lfloor\ell_b/7\rfloor$, $\tau=1/100$; $P_B$ retains fewer than $\tau N$ informative windows and $P_G=I-P_B$. No window straddles a true preparation. Define the actual physical sources and energies in the two true class eigenbases by

$$
 \begin{aligned}
 D_G&=Z^*P_GY,\qquad D_B=Z^*P_BY,\qquad D=D_G+D_B,\\
 W_t(S)&=t\sum_{a,b}\frac{|S_{ab}|^2}{(\lambda_a+t)(\mu_b+t)},\\
 \Phi_c(t)&=\sum_zW_t(D),\quad
 L_T(t)=\sum_zW_t(L_0DL_1),\quad
 G_T(t)=\sum_zW_t(L_0D_GL_1).
 \end{aligned}
 \tag{118.6}
$$

Here $W_t$ always uses $A,C$ of its own original sector. These sums are squared Hilbert norms on the direct sum of sectors, so their square roots obey the triangle inequality. Neither an unrelated compressed eigenbasis nor a Rayleigh quotient replaces the true original bands.

### 118.2. Positive deletion in the physical Wiener functional

**Lemma 118.1 (Ridge-uniform deletion for every physical contraction).** For positive finite-rank physical operators $Q_0,Q_1$, a contraction $K$ and $t>0$, put

$$
 f_t(x)=\frac{x}{x+t},\qquad
 \mathcal B_t(Q_0,Q_1;K)=t\operatorname{Tr}[f_t(Q_0)Kf_t(Q_1)K^*].
$$

If $0\le Q'_i\le Q_i$, then

$$
 0\le\mathcal B_t(Q_0,Q_1;K)-\mathcal B_t(Q'_0,Q'_1;K)
 \le\operatorname{Tr}(Q_0-Q'_0)+\operatorname{Tr}(Q_1-Q'_1).
 \tag{118.7}
$$

For syntheses $Q_0=ZZ^*$, $Q_1=YY^*$, $A=Z^*Z$, $C=Y^*Y$, one has exactly

$$
 \mathcal B_t(Q_0,Q_1;K)
 =t\left\|(A+tI)^{-1/2}Z^*KY(C+tI)^{-1/2}\right\|_F^2.
 \tag{118.8}
$$

*Proof.* The identity $Z(A+tI)^{-1}Z^*=f_t(Q_0)$, its right-class counterpart and trace cyclicity prove (118.8), without commuting the class states. Since $f_t(Q)=I-t(Q+tI)^{-1}$, it is operator monotone and a positive contraction. For $Q(s)=Q'+sD$, $D\ge0$,

$$
 \frac{d}{ds}\operatorname{Tr}f_t(Q(s))
 =t\operatorname{Tr}[(Q(s)+tI)^{-1}D(Q(s)+tI)^{-1}]
 \le\operatorname{Tr}(D)/t.
$$

Pair the positive difference in the first argument with $Kf_t(Q_1)K^*\le I$ and multiply by $t$; the cost is at most $\operatorname{Tr}D$. Change the other argument in the same manner. All operators may be restricted to their finite-dimensional common physical span. This proves (118.7), with constants independent of ridge, dimension, smallest eigenvalue and $K$. $\square$

Set $\Gamma=917/17910000$ and retain the EXACT original deletion budget

$$
 \tau_c(T)=4\,144^9(1+79^2T^2)75^{-T}
              +4(200/199)^9e^{-\Gamma T}.
 \tag{118.9}
$$

**Theorem 118.2 (Native all-scale weighted good-source stability).** Let $\Phi_{E,G}(t)$ be the full globally even, reversal-reduced Wiener energy with the ACTUAL physical insertion $P_G$, before the original positive central column deletion; let $\Phi_{c,G}(t)=\sum_zW_t(D_G)$ be its central version before either spectral cut. For every even $T\ge10$, every legal true supply with closed endpoints and EVERY $t>0$, even below $p$,

$$
 0\le\Phi_{E,G}(t)-\Phi_{c,G}(t)\le\tau_c(T).
 \tag{118.10}
$$

*Proof.* The full global-even features are exactly $3^{-B/2}\sqrt{N_z(n)}\prod_eq_{\delta,\sigma,e}(\theta)^{n_e/2}$, $n\equiv0\pmod2$. Their full physical coefficient states $S_\delta$ and the ORIGINAL central substates $Q_\delta$ satisfy $S_\delta-Q_\delta\ge0$ and the total trace budget (109.2), equal to (118.9). Restrict to closed endpoints and compress the null states by $P_+=(I+R)/2$. Positivity and the trace budget are preserved. The compressed states are $P_+S_{0,+}P_+$ and $P_+Q_{0,+}P_+$, the actual full and central states of $(X_++RX_+)/2$. This identity needs no commutation with $S_{0,+}$. Apply Lemma 118.1 with $K=P_G$. It proves (118.10) directly, including signed complex source phases. With $K=I$ it also gives, for the full even total-source energy $\Phi_E$,

$$
 0\le\Phi_E(t)-\Phi_c(t)\le\tau_c(T)\qquad(t>0).
 \tag{118.11}
$$

Since $\Gamma>E$, this is $o(p)$ without inverse-ridge or dimension loss. Positive deletion of PHYSICAL states is used; no positive conditional law for a filtered angular kernel is asserted. Thus §117's sign obstruction is respected. $\square$

### 118.3. The two-sided finite reduction

Define the following explicit budgets, all retaining their original constants:

$$
 \begin{aligned}
 R_0&=79/72,\quad \kappa=(125/128)^{1/4},\quad
 \alpha=-\log\kappa,\quad \Delta_T=R_0^B\kappa^{T-3B},\\
 \eta&=571/5970000,\\
 \varepsilon_{\rm par}(T,t)
 &=p\left[\frac{R_0^B\Delta_T/32+\Delta_T^2}{t}
              +\frac{R_0^{2B}\Delta_T}{2048t^2}\right],\\
 \varepsilon_T(t)&=\tau_c(T)+\varepsilon_{\rm par}(T,t)
                          +\frac1{16}e^{-\eta T},\\
 d_c(T)&=3^B(T/3000+6),\qquad
 H_T=p[d_c(T)+R_0^{2B}T^{3/2}],\\
 c_\times&=13814/13819,\qquad
 p_\times=3098986675611904/77883695068359375,\\
 D_\tau&=D_{\rm Bern}(1/100\Vert p_\times),\qquad
 b_T(t)=c_\times^{-B}\sqrt{p/t}\,e^{-ND_\tau}.
 \end{aligned}
 \tag{118.12}
$$

**Theorem 118.3 (Both physical low/low bounds).** For even $T\ge10$ with $p<u$, the following finite inequalities hold SIMULTANEOUSLY for every $p\le t\le1$:

$$
 \left[\sqrt{(J_T(t)-\varepsilon_T(t)-H_T)_+}-b_T(t)\right]_+^2
 \le G_T(t)
 \le\left[\sqrt{J_T(t)+\varepsilon_T(t)}+b_T(t)\right]^2.
 \tag{118.13}
$$

Here $x_+=\max\{x,0\}$. The same bounds hold for each individual closed tuple, or for sums over ANY chosen subset of closed tuples, with the same conservative total budgets. Both cuts in $G_T$ are the TRUE original cuts (118.5).

*Proof, parity comparison.* Keep the same full angular label spaces for unmasked and global-even features, extending by zero as needed. There is ONE sign matrix $s$ over all true blocks:

$$
 U_{z,0}(M,N)=\frac{3^{-B}}{512}\sum_{s\in\{\pm1\}^9}
       \prod_b[(s\circ H(M,N))^{\ell_b}]_{v_b,v_b}.
$$

Exactly eight signs are gauges $s_{ij}=\gamma\eta_i\eta_j$. Closed endpoints and even TOTAL $T$ make all eight gauge contributions positive, even when individual lengths are odd; their sum is $U_z/64$. Proposition 90.2 bounds the other 504 signs by

$$
 |U_{z,0}-U_z/64|
 \le3^{-B}R_0^B\kappa^{T-3B}\rho(H)^T.
$$

Squared real-torus integration and summation over tuples, followed by the constant unitary orientation change and contraction, give

$$
 \begin{aligned}
 \|A_E-A_U/64\|_{\rm op},\ \|C_E-C_U/64\|_{\rm op}&\le\Delta_T,\\
 \|D_E-D_U/64\|_F&\le\Delta_T\sqrt p,\qquad
 \|D_U\|_F\le R_0^B\sqrt p.
 \end{aligned}
 \tag{118.14}
$$

The class-operator bounds are on the direct sum, and the cross bounds are total Frobenius bounds. Put $d=D_U/64$ and $F=D_E-d$. The positive inverse product on Frobenius matrices has norm at most $t^{-2}$. Changing the source costs at most $(2\|d\|_F\|F\|_F+\|F\|_F^2)/t$, the first term of $\varepsilon_{\rm par}$. Changing the two class inverses one at a time has superoperator norm at most $2\Delta_T/t^3$; multiplying by $t\|d\|_F^2$ gives its second term. Hence

$$
 \left|\Phi_E(t)-\frac1{64}\Phi_U(64t)\right|
 \le\varepsilon_{\rm par}(T,t),\qquad
 W_t(A_U/64,C_U/64,D_U/64)=\frac1{64}\Phi_U(64t).
 \tag{118.15}
$$

In the last identity $W_t(A,C,D)$ denotes the full Wiener functional of that triple, sectorwise or summed. The scale is exactly $64t$, not $t$. No inverse of an unrelated compressed block or complex continuation of the parity error is used.

*Proof, finite auxiliary tails.* Write $Y_\delta=4/[5(1+\delta)]$, $\beta_\delta=(1+\delta)/225$ and

$$
 a_\delta=8/25-\beta_\delta(\cosh Y_\delta-1),\qquad
 M_\delta=1+\frac{3\beta_\delta^2\sinh^2Y_\delta}{4a_\delta}.
$$

In the complex strip the real entries are at least $a_\delta>0$ and each real column sums to one. The three imaginary sine squares sum to $3/2$. The estimate $|x+iy|\le x+y^2/(2a_\delta)$ therefore gives column modulus sum at most $M_\delta$. Principal square roots are holomorphic and periodic in the strip. Use the SAME complex angle on every transition of each true block. Nonnegative modulus-transfer path summation, with the existing stationary factors, yields

$$
 \sum_{z\ {\rm closed}}\|v_{\delta,z}(\theta+iY_\delta)\|^2\le M_\delta^T.
$$

Null orientation averaging is a contraction. Shifted Parseval bounds the Fourier-tail trace past $m_\delta$ by $2M_\delta^T e^{-2(m_\delta+1)Y_\delta}$. On $[0,4/5]$, $\sinh Y\le(9/8)Y$ and $\cosh Y-1\le(9/16)Y^2$ give

$$
 a_\delta\ge199/625,\quad \beta_\delta\sinh Y_\delta\le1/250,\quad
 \log M_\delta\le3/79600,\quad
 2(m_\delta+1)Y_\delta\ge T/7500,\quad
 1/7500-3/79600=\eta.
$$

Each class tail is at most $2e^{-\eta T}$, already summed over endpoints; there is no $3^B$ or $9^B$ loss. Apply Lemma 118.1 to the unmasked full and Fourier-substate physical operators at ridge $64t$:

$$
 0\le\frac1{64}\Phi_U(64t)-J_T(t)\le\frac1{16}e^{-\eta T},\qquad
 |\Phi_c(t)-J_T(t)|\le\varepsilon_T(t).
 \tag{118.16}
$$

This proves the second comparison using (118.11) and (118.15). It controls physical amplitudes before inverses, without a signed Loewner comparison between geometric and arithmetic angular kernels.

*Proof, both true low cuts.* In the original class eigenbases, $D_{ab}=\sqrt{\lambda_a\mu_b}\langle u_a,v_b\rangle$, with orthonormal supported eigenvectors within each class. At $t\ge p$ a row $\lambda_a\le p$ contributes at most $\lambda_a\le p$, by Bessel's inequality; the same holds for columns $\mu_b\le p$. The total central label dimensions satisfy

$$
 \sum_{z\ {\rm closed}}(\dim A+\dim C)
 \le3^B[(T/9000+3)+(T/4500+3)]=d_c(T).
$$

Among remaining above-$p$ pairs, $\lambda\ge u$ OR $\mu\ge u$ implies $t/[(\lambda+t)(\mu+t)]\le1/u$. The full even real cross kernel is nonnegative and at most the unsigned one; its squared Haar integral is at most $R_0^{2B}p$ by the actual Perron bound. Positive central deletion cannot increase the unweighted cross trace, so $\|D\|_F^2\le R_0^{2B}p$. This positivity is used BEFORE Fourier or spectral filtering. Consequently

$$
 0\le\Phi_c(t)-L_T(t)\le H_T.
 \tag{118.17}
$$

Theorem 100.6/(100.18), contracted to the actual orientation, mask and central component, gives

$$
 \sum_{z\ {\rm closed}}\|D_B\|_F^2
 \le c_\times^{-2B}p\,e^{-2ND_\tau},\qquad
 |\sqrt{L_T(t)}-\sqrt{G_T(t)}|\le b_T(t).
 \tag{118.18}
$$

The second inequality follows AFTER the physical estimate by the true spectral cuts, $W_t(S)\le\|S\|_F^2/t$ and the weighted Hilbert norm triangle inequality. It keeps the mixed term; good/bad orthogonality is not presumed to survive the cuts. Combining (118.16)–(118.18) proves both sides of (118.13). Every step restricts to any subset of closed tuples with the same global budgets. $\square$

### 118.4. Exact rates, uniformity and the remaining W5

**Corollary 118.4 (Rate equivalence and conditional slower physical transfer).** On EACH specified even-$T$ legal supply sequence with $B=o(T)$,

$$
 \sup_{p\le t\le1}\varepsilon_T(t)=o(p),\qquad
 \sup_{p\le t\le1}b_T(t)^2=o(p),\qquad
 H_T=e^{-ET+o(T)}.
 \tag{118.19}
$$

The last term is at the $E$ scale and is NOT generally $o(p)$. There is one remainder uniform over the full ridge interval and all closed endpoint tuples on the specified sequence. No universal remainder over all $B=o(T)$ sequences is asserted. With that interpretation,

$$
 \sup_{p\le t\le1}G_T(t)\le e^{-ET+o(T)}
 \quad\Longleftrightarrow\quad
 \sup_{p\le t\le1}J_T(t)\le e^{-ET+o(T)}.
 \tag{118.20}
$$

Sum and maximum versions over closed tuples are equivalent at this rate. If an ACTUAL computed auxiliary score on an unbounded subsequence satisfies $J_T(t_T)=e^{-aT+o(T)}$, $a<E$, $p\le t_T\le1$, then $G_T(t_T)=J_T(t_T)(1+o(1))=e^{-aT+o(T)}$. The same implications apply to a specified tuple or chosen subset.

*Proof.* Exact margins are

$$
 \begin{aligned}
 \Gamma-E_{\max}&=22384357/55705849110000>0,\\
 \eta-E_{\max}&=832733291/18568616370000>0,\\
 3/512-2E_{\max}&=9169171/1592484352>0,\\
 \frac{2D_\tau}{7}&\ge\frac{(p_\times-1/100)^2}{7p_\times(1-p_\times)}
 =\frac{86129515937358619480152030724081}{25956763263048367845010123431415808}
 >0.00331819>E_{\max}.
 \end{aligned}
 \tag{118.21}
$$

Moreover $\alpha\ge3/512$, $T/7-B\le N\le T/7$, and, for every $t\ge p$,

$$
 \varepsilon_{\rm par}(T,t)
 \le R_0^B\Delta_T/32+\Delta_T^2+R_0^{2B}\Delta_T/(2048p).
$$

Since $\log\Delta_T=-\alpha T+O(B)$, these bounds prove (118.19). Only $e^{O(B)}$ and polynomial-$T$ losses occur. Neither $B\log T=o(T)$, fixed $B$, positive limiting block fractions nor a linear longest block is required. The number of closed tuples is $3^B=e^{o(T)}$. Apply both finite inequalities (118.13) to prove (118.20). If $a<E$, then $\varepsilon_T+H_T=o(J_T)$ and $b_T=o(\sqrt{J_T})$, so both bounds are $J_T(1+o(1))$. $\square$

The concrete unresolved mathematical step in this closed/global-even/$h=1$ component is the upper rate of $J_T$ in (118.20), equivalently the actual good low/low source rate, with the stated uniformity. No upper rate for $J_T$ and no slower unbounded physical subsequence are proved here. The native bound (118.10) is stability under central deletion, not that missing rate. The eigenvalue-pair source distribution inside the auxiliary Grams remains uncontrolled. The supplied abstract square-root-ridge obstruction is not used as an MPS counterexample.

The broader original W5 remains exactly (111.23): for each fixed contrast and EACH specified legal sparse supply sequence, $\max_{\nu,\,0\le m\le\lfloor ET/\log2\rfloor}\Phi_\nu(2^{-m})\le e^{-ET+o(T)}$ with ONE remainder uniform over ALL original sectors and scales. Here $\nu$ includes every original endpoint and mask, with original orientation interactions. The present reduction treats only closed endpoints, the sole global even mask and $h=1$; it makes no ordered-open-endpoint, other-mask, other-contrast or energy-level arbitrary-prior extension. It establishes neither original (61.5), the unrestricted minimax exponent, an attained slower physical rate nor a new all-sector full-floor interval. Earlier original quantifiers and conditional transfers remain outstanding.

### 118.5. Attribution and exact portable evidence

The credited inputs are the original stationary model and priors, pair bracket, parity transfer, positive trace deletion, pattern projections and source bound, orientation reduction and true spectral bands in §§90,92–94,98–100,109,111,115–117. The supplied author contributes the ridge-uniform physical deletion lemma, its native good-source application, exact Wiener parity comparison, finite transfer approximation and TWO-SIDED source-bearing low/low reduction. The independent audit approves precisely that scope without mathematical correction. This rendering preserves their authorship. Existing external/source attribution in the earlier volumes is retained; this is `repo-derived`, with no new external literature-priority claim.

Provenance: the supplied proof and audit were sequential products of their respective author and independent scientific reviewer. The retained artifacts identify separate author and independent scientific-audit roles; exact historical model versions are not established by those artifacts. This preparation uses the user-designated Q6.1 lone writing slot, `theory-volume-template` and `codex-theory-ingest`; it adds no new review seat, delegation, Pro consultation or consensus vote. The recorded independent APPROVE is confined to (118.10), (118.13) and (118.19)–(118.20). No Lean/kernel verification, frozen coverage, official acceptance or publication is claimed by this preparation.

The small [portable packet](../../../replay/mps-ridge-transfer-118/README.txt) retains the byte-exact [author proof](../../../replay/mps-ridge-transfer-118/author/proof.txt), [checker](../../../replay/mps-ridge-transfer-118/author/checks.py) and verification JSON, together with the byte-exact [audit](../../../replay/mps-ridge-transfer-118/independent/audit.txt), [independent checker](../../../replay/mps-ridge-transfer-118/independent/independent_recheck.py), replay output and verification receipts. Its manifest lists every file's hash and length. The proof SHA-256 is `730c6dfd2c8b949dbe049fe8a7f2343e8518287a3bd0458805f902392e2a3c67`; the audit SHA-256 is `4be0faadfe754276c703657b2af648a8aacced225a5a6c351f826c2707c6c5d3`.

The author's unchanged checks cover exact rational rate gaps, 36 scalar assertions including the $64t$ scale, nine exact noncommuting deletion/push-through controls for three contractions, and legal-count physical fixtures $(8)$, $(4,4)$ and $(2,2,2,2)$ at 256-bit ball precision. They retain complex source entries and reconstruct the ONE 512-character/$3\times3$ transfer filter. The audit reran all four author callbacks and matched every source, rates, deletion and physical field, including all three Gram hashes and interval strings. This is replay of the author implementation, distinguished from the separate independent implementation.

The independent script imports no author checker. It reconstructs the chart from the original real frame, rechecks exact rate constants, and uses supply $(3,7)$ at closed tuple $((0,0),(0,0))$: both true lengths are odd, so per-block even resetting gives zero cells, while ONE aggregate even mask has 38 legal count cells. It independently constructs full/central algebraic Grams, checks Hermiticity and orientation-source equality, runs three diagnostic physical deletion ridges and three exact noncommuting projection controls, and verifies all 512 characters at 256 bits, with eight gauges and zero-containing difference $[\pm2.98\cdot10^{-78}]$. These finite diagnostic ridges certify identities and inequalities, not nonempty original low bands or an asymptotic rate.

The packet includes one compressed data snapshot of each pinned source volume for offline identity checks, not a checkout. In base/I/II order their SHA-256 values are `b12ee8e95bb276fce600b453f83b969bd26cba49f227ff32440dc4d0eaea67d9`, `76e3a6dbb3b46133c8eb25fc9a849a78c541cbe96c16915f0e7fb0af0602fd5d`, `d18b08e0d4596ad3118bed3323b1394d7376829f42a4bd3dda5397284dbd9228`. Install the versions in `requirements.txt` if needed, then run `python3 -B replay/mps-ridge-transfer-118/run.py --output /new/output-directory`. The adapter verifies hashes, routes only the recorded immutable source reads and machine-specific input paths to the packet, bypasses the author's output-writing main, and executes the exact unchanged mathematical routines of both checkers. It compares every mathematical result field with the preserved receipts, excluding only elapsed time from the independent result; all mathematical fields, including diagnostic machine floats and interval strings, must match exactly. The preparation's observed fresh replay and append-only/capacity checks are in its publication envelope. Ingestion and remote publication remain the publication owner's actions.

## 追加锚（本行以下为增补区）

## 119. A finite count-rate reduction of the actual filtered MPS source

This `repo-derived` append renders the supplied *A finite-dimensional count-rate filter for the physical MPS Wiener source*, with the precision fixes approved by its final independent audit. The read-only Theory base is `54c867f2c750996f34b751b073f30c39212cb8a3`; §118 is reserved for the separately publishing auxiliary-transfer result. The present argument uses the actual original Grams and sources directly, preserves all earlier text, and proves equivalence of upper-rate targets without estimating the retained low/low source.

### 119.1. The original count coordinates and ridge leverage

Fix the positive chart (116.1), $h=1$, even $T$, and a true stationary supply $(\ell_1,\ldots,\ell_B)$ with positive lengths summing to $T$. Endpoints are unnormalized CLOSED tuples $z=((v_b,v_b))_{b=1}^B$. Each hypothesis has one common Haar frame throughout the supply; the hypothesis frames are independently integrated with probability Haar measure $d\theta/(2\pi)$. Keep the null orientation masses $1/2,1/2$ and merged alternative mass one. Impose only the ONE globally even aggregate directed-count mask, with no parity reset inside the supply. Transition $j\to i$ indexes a COLUMN of $q$.

Use Definition 94.1's actual central labels

$$
 K_0=\{|k|\le\lceil T/18000\rceil\}\cap[-d+2,d-2],\quad
 K_1=\{|l|\le\lceil T/9000\rceil\}\cap[-d+2,d-2],\quad d=T/2,
 \tag{119.1}
$$

with its empty low-degree convention and four-extreme deletion. These are the original labels, including the deletions, rather than §116's enlarged unpinched labels. Blockwise rooted reversal $R$ preserves the legal closed tuples and global mask; $q_{0,-}=q_{0,+}^{\mathsf T}$ and $q_1=q_1^{\mathsf T}$. For the central syntheses write

$$
 X_-=RX_+,\quad RY=Y,\quad Z=(X_++RX_+)/2,\quad
 A=Z^*Z=(H+B_{\rm rev})/2,\quad C=Y^*Y,\quad D=Z^*Y=F,
 \tag{119.2}
$$

where $H=X_+^*X_+$, $B_{\rm rev}=X_+^*RX_+$ and $F=X_+^*Y$. Thus the even null row is the orientation AVERAGE, retaining the original masses. Only the odd TOTAL source is asserted to vanish; pattern projections need not preserve that cancellation. Fourier extraction has negative first and positive second index, so an entry is $\overline{z_{n,k}}y_{n,l}$, retaining complex phases.

For each admissible aggregate count $n=(n_{ij})$, $\sum n_{ij}=T$, $n_{ij}\equiv0\pmod2$, let $N_z(n)$ be its number of actual legal word tuples and $e_{z,n}$ their normalized physical word sum. Before central deletion its coordinate in each orientation is exactly

$$
 3^{-B/2}\sqrt{N_z(n)}\prod_{ij}q_{\delta,\sigma,ij}(\theta)^{n_{ij}/2}.
 \tag{119.3}
$$

Central Fourier projections preserve constancy within each count class. Consequently both central synthesis ranges are CONTAINED IN the common span of the orthonormal $e_{z,n}$; equality with that generally larger span is unnecessary. With $u_n=Z^*e_{z,n}$, $v_n=Y^*e_{z,n}$, $a_n=\|u_n\|^2$, $b_n=\|v_n\|^2$, one has the exact decomposition $D=\sum_nu_nv_n^*$. This is an algebraic decomposition of the original source, with no additional count measurement.

Set $E=E_{\rm pair}(1)$, $p=e^{-ET}$, $u=T^{-3/2}$, and keep the true open low cuts $L_0=\mathbf1_{(p,u)}(A)$, $L_1=\mathbf1_{(p,u)}(C)$ inside the original above-$p$ projections. For any source matrix $S$ use the SAME original Grams to define

$$
 W_{z,t}(S)=t\|(A+tI)^{-1/2}S(C+tI)^{-1/2}\|_F^2\qquad(t>0).
 \tag{119.4}
$$

**Lemma 119.1 (Count leverage at every ridge).** For any set $S$ of admissible counts in a fixed sector, $D_S=\sum_{n\in S}u_nv_n^*$ satisfies, for EVERY $t>0$,

$$
 W_{z,t}(L_0D_SL_1)\le W_{z,t}(D_S)
 \le |S|\sum_{n\in S}\min(a_n,b_n).
 \tag{119.5}
$$

*Proof.* Since $A=\sum_nu_nu_n^*\succeq u_nu_n^*$, conjugation by $(A+tI)^{-1/2}$ gives squared leverage at most one; the inverse norm gives at most $a_n/t$. The analogous right leverage is at most $\min(1,b_n/t)$. Triangle inequality and Cauchy–Schwarz bound the squared norm of the rank-one sum by $|S|$ times the sum of squared rank-one norms. Finally

$$
 t\min(1,a/t)\min(1,b/t)\le\min(a,b).
$$

Each spectral cut commutes with its own resolvent and contracts Frobenius norm. No positivity of a filtered angular kernel is used. $\square$

### 119.2. Physical type costs, stationary weights and endpoint sum

For $\tau=n/T$ put $\tau_j=\sum_i\tau_{ij}$ and

$$
 \begin{aligned}
 H(\tau)&=-\sum_{ij}\tau_{ij}\log(\tau_{ij}/\tau_j),\\
 I_0(\tau)&=\min_{\sigma=\pm1,\theta}\sum_{ij}\tau_{ij}
       \log\frac{\tau_{ij}}{\tau_jq_{0,\sigma,ij}(\theta)},\\
 I_1(\tau)&=\min_\phi\sum_{ij}\tau_{ij}
       \log\frac{\tau_{ij}}{\tau_jq_{1,ij}(\phi)},\qquad
 J(\tau)=\max\{I_0(\tau),I_1(\tau)\}.
 \end{aligned}
 \tag{119.6}
$$

Zero terms are omitted. The two hypothesis angles optimize independently; each remains common to all true blocks under its hypothesis. Actual closed counts lie in the balanced-flow polytope $\mathcal F=\{\tau\ge0:\sum_{ij}\tau_{ij}=1,\ \sum_i\tau_{ij}=\sum_i\tau_{ji}\}$.

**Theorem 119.2 (Actual filtered finite count bound).** In each closed sector,

$$
 a_n\le3^{-B}e^{-TI_0(n/T)},\qquad b_n\le3^{-B}e^{-TI_1(n/T)}.
 \tag{119.7}
$$

For any closed set $\Omega$ of count laws and any sectorwise choices $S_z$ with $n/T\in\Omega$, simultaneously for all $t>0$,

$$
 \begin{aligned}
 W_{z,t}(L_0D_{S_z}L_1)&\le (T+1)^{18}3^{-B}e^{-T\inf_{\tau\in\Omega}J(\tau)},\\
 \sum_{z\ {\rm closed}}W_{z,t}(L_{0,z}D_{S_z}L_{1,z})
 &\le (T+1)^{18}e^{-T\inf_{\tau\in\Omega}J(\tau)}.
 \end{aligned}
 \tag{119.8}
$$

This finite estimate permits arbitrary $B$ and all prescribed true-block lengths.

*Proof.* At each origin $j$, record the ordered queue of outgoing destinations along the successive true blocks. Given these queues, each prescribed block start and its length reconstruct its path uniquely; only the start is reset at an original boundary. Therefore

$$
 N_z(n)\le\prod_j\frac{n_j!}{\prod_i n_{ij}!}\le e^{TH(\tau)}.
$$

For a single orientation, the full squared angular row norm is $3^{-B}N_z(n)\int\prod q_{ij}(\theta)^{n_{ij}}\,d\theta/(2\pi)$. Bound the integral by its maximum and use $TH+\sum n_{ij}\log q_{ij}=-TD(\tau\Vert\tau_jq_{ij})$. Convexity of squared norm for $(X_++X_-)/2$ gives the null minimum over its two orientations. Original Fourier deletion is an orthogonal contraction, proving (119.7). There are at most $(T+1)^9$ counts per sector; Lemma 119.1 gives the square of this bound. Summing the physical energies over the $3^B$ closed tuples cancels $3^{-B}$ exactly. This is a sum of squared direct-sum norms with a common ridge, not a coherent sum of endpoint sources. $\square$

### 119.3. Quantitative subtraction of the actual bad source

Use precisely §100.6's original seven-edge witness patterns, cutoff $1/100$, and $N=\sum_b\lfloor\ell_b/7\rfloor$. Define

$$
 c_\times=13814/13819,\quad
 p_\times=3098986675611904/77883695068359375,\quad
 \Delta=D_{\rm Bern}(1/100\Vert p_\times),\quad
 R_T=\tfrac14c_\times^{-2B}e^{-2N\Delta},\quad K_T=(T+1)^{18}e^{-ET}.
 \tag{119.9}
$$

Let $P_B,P_G$ be the actual bad/good physical pattern projections, $D_B=Z^*P_BY$, $D_G=Z^*P_GY$. Partition the TOTAL source first: $D=D_<+D_{\rm tail}$, where $D_<$ retains every admissible count with $J(n/T)<E$ and $D_{\rm tail}$ retains $J(n/T)\ge E$. In particular $D_G=D_<+D_{\rm tail}-D_B$. No count/pattern commutation or identity with $Z^*P_GP_<Y$ is asserted. Write $Q_X(t)=\sum_z W_{z,t}(L_{0,z}D_{X,z}L_{1,z})$.

**Corollary 119.3 (Equivalent upper-rate targets with an all-ridge remainder).** For every $t>0$,

$$
 \begin{gathered}
 Q_{\rm tail}(t)\le K_T,\qquad Q_B(t)\le R_T,\\
 |\sqrt{Q_G(t)}-\sqrt{Q_<(t)}|\le\sqrt{K_T}+\sqrt{R_T},\\
 Q_G(t)\le3Q_<(t)+3K_T+3R_T,\qquad
 Q_<(t)\le3Q_G(t)+3K_T+3R_T.
 \end{gathered}
 \tag{119.10}
$$

On EACH specified legal even-$T$ supply sequence with $B=o(T)$, $R_T=o(e^{-ET})$, and hence

$$
 \sup_{t>0}Q_G(t)\le e^{-ET+o(T)}
 \quad\Longleftrightarrow\quad
 \sup_{t>0}Q_<(t)\le e^{-ET+o(T)}.
 \tag{119.11}
$$

The equivalence also holds with both suprema over the original interval $p\le t\le1$. There is one remainder uniform in the common ridge on the specified sequence; no universal remainder over all sparse sequences is claimed. Sectorwise versions hold with the same conservative total budgets.

*Proof.* The tail estimate is Theorem 119.2. The direct-sum bound (100.18), contracted to the closed/global-even sectors, actual even orientation and original central labels, gives

$$
 \sum_z\|D_{B,z}\|_F^2\le c_\times^{-2B}e^{-ET-2N\Delta}.
$$

For eigenvalues in the true cuts, $\lambda,\mu>p$, and EVERY $t>0$,

$$
 \frac{t}{(\lambda+t)(\mu+t)}\le\frac{t}{(p+t)^2}\le\frac1{4p},
 \qquad (p+t)^2-4pt=(p-t)^2\ge0.
$$

This proves $Q_B\le R_T$, with no additional endpoint factor: (100.18) already sums the physical sectors. The weighted direct-sum Hilbert norm gives (119.10), including both directions and the mixed-source terms. Finally $T/7-B\le N\le T/7$ and Bernoulli curvature gives the exact margin

$$
 \frac{2\Delta}{7}\ge\frac{(p_\times-1/100)^2}{7p_\times(1-p_\times)}
 =\frac{86129515937358619480152030724081}{25956763263048367845010123431415808}
 >0.00331819>\frac{158}{3110321}\ge E.
 \tag{119.12}
$$

For the curvature bound, $D_{\rm Bern}(x\Vert p_\times)$ has second derivative $1/[x(1-x)]\ge1/[p_\times(1-p_\times)]$ on $1/100\le x\le p_\times<1/2$. Thus $\log R_T\le-(2\Delta/7)T+O(B)$, proving the negligible bad remainder. Since $K_T=e^{-ET+o(T)}$, the two finite inequalities prove (119.11). $\square$

The boundary count tail has only a polynomial-times-$e^{-ET}$ bound. Thus (119.11) asserts neither equality of exact exponents or leading coefficients, a lower bound, nor little-o equivalence of the energies. A fixed cutoff $J\ge E+\eta$, $\eta>0$, instead gives $(T+1)^{18}e^{-(E+\eta)T}=o(e^{-ET})$ for THAT tail and changes the retained set.

### 119.4. Attributed antecedent, remaining question and evidence

The raw count/Chernoff barrier is an attributed antecedent, not a new priority claim. Base §§24,53–54,63–64 already supply its count multiplicities, Haar arcs and Perron-flow argument. The balanced-count audit records the two-family identity $\min_{\tau\in\mathcal F}J(\tau)=C_{\min}$, where $C_{\min}=\min_{Q,N}\max_{0\le s\le1}[-\log\rho((Q_{ij}^sN_{ij}^{1-s})_{ij})]$ for the original independently chosen frame families, with $E/2\le C_{\min}<E$. Positive rational balanced flows give growing one-block globally even legal counts at each prescribed closed root, with RAW row overlap $\min(a_n^{\rm raw},b_n^{\rm raw})$ of Chernoff order. The physical stationary law is still $1/3$; a tilted Doob stationary law is only an auxiliary variational tool. A source summand has squared Frobenius norm $a_nb_n$, not $\min(a_n,b_n)$, and Fourier/spectral contraction supplies no lower bound from raw row mass. The parity-measurement transfers of §§89–90 do not change that limitation.

The retained $D_<$ includes all admissible types approaching $J=E$ from below. Its ACTUAL weighted low/low upper rate remains unproved. The present result treats $h=1$, closed endpoints, the single global even mask and the original independent Haar priors; it resolves neither ordered open endpoints, other masks or contrasts, unrestricted W5/(111.23), the native minimax exponent nor (61.5). Earlier §§115–117 remain finite or conditional within their stated scope. The auxiliary-transfer result reserved for §118 is separate.

Credit for the filtered count reduction belongs to the supplied author; the earlier independent audit requested span containment and quantitative bad subtraction, and the final independent audit APPROVED the revised scope. The present preparation is an editorial rendering with light replay, using `theory-volume-template` and `codex-theory-ingest`; it adds no scientific review seat or consensus vote. Historical author/reviewer model versions are not established by the retained evidence. Original source attribution and licenses are preserved; no external literature-priority conclusion, Lean/kernel verification, official acceptance or publication is claimed.

The [small replay packet](../../../replay/mps-count-rate-119/README.txt) preserves the byte-exact [approved proof](../../../replay/mps-count-rate-119/author/proof.txt), [final audit](../../../replay/mps-count-rate-119/independent/final-audit.txt), earlier audit/checker/result and attributed balanced-count audit; its [manifest](../../../replay/mps-count-rate-119/manifest.json) records hashes and the three immutable source identities. The proof hash is `23715b3584ea9b6baa7d71e09605752dc53ecd57f323f18abd92aa23e590430f`. Run `python3 -B replay/mps-count-rate-119/run.py --output /new/output-directory` with Python's standard library. The unchanged earlier exact checker compares word and count Grams on supplies $(8)$ and $(4,4)$, retaining 18 and 16 even count classes, 35 globally even tuples with odd true-block parities and six nonreal source entries in the latter. It also checks reversal, the negative-first Fourier convention, queue recovery and 100 scalar leverage cases. The adapter compares its exact fields with the preserved receipt and separately checks the all-ridge weight, including $t<p$, and the rational margin (119.12). These are finite identity/scalar checks, with the entropy calculation and one diagnostic logarithm using machine floats; they establish no growing-clock filtered energy bound.

## 追加锚（本行以下为增补区）

## 120. A uniform filtered upper rate for closed sublinear-block supplies

This `repo-derived` continuation of §§118–119 combines the independently approved *An exact undirected-fibre leverage improvement for the actual MPS* and *Extending the physical undirected count-fibre entropy gain to closed B=o(T) supplies*. Theory base `432baf5b31db3e2966de0128c4427d8cc401b53a` is immutable; all three MPS volumes there match the base audit's `aca843a789e4e279346b38c349f39ba24a06f3fd` and extension audit's `108d29641ac1d238cd89029acfcb62ea00e6d085` source bytes. The extension audit approves its transfer conditional on a pointwise balanced-flow certificate; the separately approving base audit supplies that certificate. Their combination proves the upper rate below. Earlier bytes and historical scope statements remain intact.

### 120.1. The same real physical experiment and both true cuts

Keep the original REAL ordered orthonormal frame $W=(u_1,u_2)$ of $\mathbf1^\perp\subset\mathbb R^3$, both orientations, $P=\mathbf1\mathbf1^{\mathsf T}/3$, $Q=I-P$, and $M(W,\delta)=P+Q/75+(u_1u_2^{\mathsf T}+\delta u_2u_1^{\mathsf T})/75$. Fix $h=1$. The doubled-angle chart is exactly

$$
 q_{\delta,\sigma,ij}(\theta)=\frac{74+3\mathbf1_{i=j}}{225}
 +\frac{\sigma(1-\delta)\sin(2\pi(i-j)/3)}{225}
 +\frac{(1+\delta)\cos(\theta+2\pi(i+j)/3)}{225},\qquad j\longrightarrow i.
 \tag{120.1}
$$

For even $T$, prescribe positive TRUE block lengths $\ell_b$ summing to $T$, and unnormalized CLOSED tuples $z=((v_b,v_b))_{b=1}^B$. Each hypothesis uses ONE common frame throughout all blocks; the two frames have independent probability Haar priors. Keep null masses $1/2,1/2$, merged alternative mass one, and the ONE globally even aggregate directed-count mask. There is no per-block parity reset or frame resampling. The actual row function is $3^{-B/2}\sqrt{N_z(n)}\prod_e q_e(\theta)^{n_e/2}$, with the null orientation average. Retain Definition 94.1's $d=T/2$, four distinct extreme deletions, empty low-degree convention and labels $K_0=\{|k|\le\lceil T/18000\rceil\}\cap[-d+2,d-2]$, $K_1=\{|l|\le\lceil T/9000\rceil\}\cap[-d+2,d-2]$. Fourier extraction keeps its negative first and positive second index and all complex phases.

With the ORIGINAL central syntheses $Z=(X_++RX_+)/2,Y$, use $`A=Z^*Z`$, $`C=Y^*Y`$, $`u_n=Z^*e_{z,n}`$, $`v_n=Y^*e_{z,n}`$, $a_n=\|u_n\|^2$, $b_n=\|v_n\|^2$, and precisely

$$
 \begin{gathered}
 E=E_{\rm pair}(1),\quad 2/49375\le E\le158/3110321,\quad p=e^{-ET},\quad u=T^{-3/2},\\
 L_0=\mathbf1_{(p,u)}(A),\quad L_1=\mathbf1_{(p,u)}(C),\qquad
 W_{z,t}(S)=t\|(A+tI)^{-1/2}S(C+tI)^{-1/2}\|_F^2.
 \end{gathered}\tag{120.2}
$$

Both spectral intervals are OPEN at both ends, in their actual class eigenbases. All ridges below are arbitrary $t>0$, including $t<p$ and $t=e^{-sT}$ for every $0\le s\le E$. Let $H,I_0,I_1,J=\max(I_0,I_1)$ be exactly (119.6), on balanced flows $\mathcal F$. Put $\tau^s=(\tau+\tau^{\mathsf T})/2$, $K(\tau)=D(\tau\Vert\tau^s)=H(\tau^s)-H(\tau)$, and $F(\tau)=\max\{I_1(\tau),I_0(\tau)+K(\tau)\}$.

**Lemma 120.1 (Exact physical fibre leverage).** At any actual closed tuple and any $t>0$, partition admissible globally even counts into fibres by the three loops and three unordered off-diagonal totals. For $M_f=\sum_{m\in f}N_z(m)$ and $r_n=N_z(n)/M_f$, the actual rank-one source satisfies

$$
 W_{z,t}(L_0u_nv_n^*L_1)\le\min\{b_n,a_nr_n\}.
 \tag{120.3}
$$

*Proof.* Pointwise symmetry $q_{1,ij}(\theta)=q_{1,ji}(\theta)$ at the SAME angle makes the entire alternative row function in a fibre proportional to $\sqrt{N_z(n)}$. For the orthonormal physical vectors $g_f=\sum_{n\in f}\sqrt{r_n}e_{z,n}$, original Fourier extraction therefore gives $`v_n=\sqrt{r_n}w_f`$, $`w_f=Y^*g_f`$, and $`C=\sum_fw_fw_f^*\succeq w_fw_f^*`$. Also $`A\succeq u_nu_n^*`$. Conjugation by the TWO respective inverse square roots yields $`u_n^*(A+tI)^{-1}u_n\le\min(1,a_n/t)`$ and $`v_n^*(C+tI)^{-1}v_n\le\min(r_n,b_n/t)`$. Their product times $t$ is at most both $b_n$ and $a_nr_n$. Each true cut commutes with its own resolvent and contracts its factor. This proves (120.3) with full phase; it uses neither an extra measurement nor positivity of a cut angular kernel. $\square$

### 120.2. Uniform segmented multiplicities

**Theorem 120.2 (Quantitative transfer on the retained band).** Suppose $L=\lfloor\sqrt{T/B}\rfloor\ge650$. For every true length partition, every closed tuple and every retained count $J(n/T)<E$,

$$
 \begin{gathered}
 \mathcal D(T,B)=38\sqrt{TB}+(228+\log2500)B+9B\log(1+T/B)+36,\\
 \frac{N_z(n)}{M_f}\le e^{-TK(n/T)+\mathcal D(T,B)},\\
 W_{z,t}(L_0D_SL_1)\le (T+1)^{18}3^{-B}
       e^{\mathcal D(T,B)-T\inf_{n\in S}F(n/T)}\qquad(t>0)
 \end{gathered}\tag{120.4}
$$

for any nonempty retained set $S$ in that sector, where $`D_S=\sum_{n\in S}u_nv_n^*`$. Empty sets have zero energy. Summing these squared sector energies over all $3^B$ closed tuples cancels $3^{-B}$ exactly.

*Proof.* Pinsker and $I_1\le J<E<1/18000$ give $r=\|\tau-\tau_jN_{ij}\|_1<1/90$ for a physical alternative $N$, all of whose entries are at least $8/25$. Balance implies $\tau_j\ge8/25-r$, hence $\tau_{ij}\ge(8/25)(8/25-1/90)-1/90=329/3750>2/25$. The differences $d=n_{10}-n_{01}=n_{21}-n_{12}=n_{02}-n_{20}$ coincide and are even. Every pair total $s_e$ is congruent to $d$ modulo four. Choose $d'\in\{0,2\}$ with that residue, put $q_e=(s_e-d')/2$ in both directions, and add $d'$ copies of the directed triangle. With original loops this gives an aggregate count $n'$ in the same EVEN fibre and margins, within one of $T\tau^s$ in each off-diagonal entry. This also handles negative $d$.

Call blocks of length below $L$ short and give each the single loop word at its EXACT root. Their total length $S_0\le\sqrt{TB}$ is consumed from the loops. Put $T_L=T-S_0$, $G_i=n_{ii}-$ consumed loops at $i$, $G=\sum_iG_i$. Then $G_i\ge T/25$, $G\ge T/5$, and at least one long block exists. Allocate each $q_e$ to long blocks by floors plus unit increments in fractional cells, obtaining $|q_{be}-\ell_bq_e/T_L|<1$. Reserve the $d'$-fold triangle for any one long block with indicator $u_b$. Its residual loop slots $R_b=\ell_b-2\sum_eq_{be}-3d'u_b$ obey

$$
 R_b-\ell_bG/T_L=3d'(\ell_b/T_L-u_b)-2\sum_e(q_{be}-\ell_bq_e/T_L),\qquad
 |R_b-\ell_bG/T_L|\le12.
$$

Round the fractional loop table $R_bG_i/G$ with EXACT row sums $R_b$ and column sums $G_i$: floor its entries, then saturate the integral deficits by an integral bipartite flow on strictly fractional cells with unit capacities. The fractional parts supply a feasible flow, proving existence. Each rounded cell differs by less than one (integral cells stay fixed), hence $|G_{bi}-\ell_bG_i/T_L|\le13$. All nine long-block counts are at least $\ell_b/50$ when $\ell_b\ge650$. They are balanced, have exact prescribed lengths, sum with the short words to $n'$, and admit Euler words at EVERY prescribed root. Individual block counts may be odd; only the aggregate parity is restricted.

For a long block, reserve the last exit to its root at each other vertex. At least $1/2500$ of outgoing multiset queues satisfy this. The queue walk exhausts all edges: it can stop only at the root, and any leftover queue elsewhere would still contain its last edge into the exhausted root, contradicting residual balance. Distinct queues recover distinct rooted words. The multinomial type bound therefore gives $N_{v_b}(m_b)\ge(1/2500)(\ell_b+1)^{-9}e^{\ell_bH(m_b/\ell_b)}$. With $\sigma=\tau^s$, the allocation above gives $\sum_{\rm long}\|m_b-\ell_b\sigma\|_1\le57B+9(S_0+1)$. On the connecting segments, entries are at least $1/50$, so the conditional entropy gradient lies in $[0,\log50]\subset[0,4]$. Together with $H(\sigma)\le\log3$, this yields $\sum_{\rm long}\ell_bH(m_b/\ell_b)\ge TH(\sigma)-228B-38S_0-36$. Concavity gives $\sum_{\rm long}\log(\ell_b+1)\le B\log(1+T/B)$.

Multiplying the actual block word counts proves $\log M_f\ge TH(\tau^s)-\mathcal D(T,B)$. The aggregate queue injection of §119 gives $N_z(n)\le e^{TH(\tau)}$, proving the ratio bound. Insert (119.7) into (120.3), and use triangle inequality and Cauchy–Schwarz over at most $(T+1)^9$ counts to obtain (120.4). Endpoint energies sum as squared direct-sum norms. The allocation counts physical words under the SAME common angle; it does not optimize or integrate a separate frame per block. $\square$

### 120.3. A pointwise certificate independent of the raw barrier

**Theorem 120.3 (Uniform balanced-flow entropy rate).** For EVERY balanced flow, including boundary flows,

$$
 F(\tau)>\beta:=1/40000,\qquad \beta<E.
 \tag{120.5}
$$

*Proof.* For any physical pair $Q,N$, orient the three pairs by the actual null orientation, and set $\alpha=1/250$, $z_0=1/500$, $c=\sqrt{\cosh\alpha}$, $f=c\cosh z_0$. Define $k_{\rm forward}=\alpha-\log\cosh\alpha$, $k_{\rm reverse}=-\alpha-\log\cosh\alpha$, $k_{\rm loop}=0$. Binary relative-entropy duality gives $K(\tau)\ge\sum\tau_{ij}k_{ij}$. For the literal positive matrix $M_{ij}=\sqrt{Q_{ij}N_{ij}}e^{-k_{ij}/2}$, take its positive LEFT Perron vector $l$ and column-stochastic Doob matrix $P_{ij}=M_{ij}l_i/(\rho(M)l_j)$. Balance cancels the logarithms of $l$, giving $(D_Q+D_N+K)/2\ge D_P-\log\rho(M)\ge-\log\rho(M)$. Choose physical minimizers of $I_0,I_1$; then $F\ge(I_0+I_1+K)/2\ge-\log\rho(M)$. The Doob law is only an entropy device; the physical stationary law stays $1/3$.

Here is the uniform finite certificate for $\rho(M)$. Put $a=72/225$, $b_o=76/225$, $b_d=79/225$, $s_0=\sqrt3/450$, $H_{ij}=\sqrt{Q_{ij}N_{ij}}$, and $e=\mathbf1/\sqrt3$. The literal chart gives $R^2=5-4\cos(\theta-\phi)\in[1,9]$, diagonal square difference $3R^2/(2\cdot225^2)$ and off-diagonal square difference $(3R^2+9/2)/225^2$. Row and column sums of $H$ are at most one. Hellinger denominators and $H_{\rm forward}-H_{\rm reverse}\ge s_0\sqrt{a/b_o}$ imply

$$
 e^{\mathsf T}Me\le1-B_0,\quad
 L_*=157/7204800,\quad
 B_0=L_*+\frac1{500}\frac{433}{112500}\frac{973}{1000}
           -2b_o\frac{600001}{10^{11}}
      =\frac{106499999431}{4221562500000000}.
$$

The exact positive exponential series with a rational geometric tail proves $f-1<600001/10^{11}$, $c\sinh z_0<200001/10^8$, $c\sinh z_0\ge1/500$, $ce^{z_0}<1003/1000$; rational squares give $\sqrt3>433/250$, $\sqrt{18/19}>973/1000$. Each row AND column sum of $M$ differs from one by at most $(45/50625)/(8a)+2b_o(600001/10^{11})+(200001/10^8)(b_o-a)=1087963019/2812500000000<d_0:=1/2500$. Every entry exceeds $19/60$ and lies in $(5/16,17/48)$, so $\rho>19/20$ and $\|M-ee^{\mathsf T}\|_2\le\|M-ee^{\mathsf T}\|_F<1/16$.

In the orthogonal splitting $\operatorname{span}(e)\oplus e^\perp$, write $M=\left(\begin{smallmatrix}a_0&b^{\mathsf T}\\d&K_0\end{smallmatrix}\right)$. Both $\|b\|,\|d\|\le d_0$ and $\|K_0\|\le1/16$. The Perron equation has nonzero $e$ component and gives the EXACT Schur relation $\rho=a_0+b^{\mathsf T}(\rho I-K_0)^{-1}d$. The Euclidean Neumann bound, valid also for NONNORMAL $K_0$, is $\|(\rho I-K_0)^{-1}\|<8/7$. Thus

$$
 \rho<1-\delta_*,\quad
 \delta_*=B_0-\frac87d_0^2=\frac{740096396017}{29550937500000000},\quad
 \delta_*-\beta=\frac{1322958517}{29550937500000000}>0.
$$

Consequently $-\log\rho>\delta_*>\beta$. This proof does not use the value, attainment or variational identity of $C_{\min}$, nor a Perron-to-Loewner inference for angular operators. Finally $\beta<2/49375\le E$. $\square$

**Corollary 120.4 (Closed physical sublinear-block upper bound).** On EACH specified sequence of actual positive true lengths with even $T\to\infty$ and $B=o(T)$, for the ORIGINAL good source of (118.6)/(119.9),

$$
 \sup_{t>0}G_T(t)=\sup_{t>0}Q_G(t)\le\exp[-T/40000+o(T)].
 \tag{120.6}
$$

The remainder is uniform in the common ridge and all prescribed lengths and roots as a function of $T,B$; its $o(T)$ interpretation is on the specified sequence. No $B\log T=o(T)$, positive limiting block fractions or linear longest block is assumed.

*Proof.* Retain ALL admissible $J<E$ counts, including types approaching $E$. From (120.4)–(120.5), $Q_<(t)\le(T+1)^{18}e^{\mathcal D(T,B)-\beta T}$. With exactly (119.9)'s $N=\sum_b\lfloor\ell_b/7\rfloor$, $c_\times,p_\times,\Delta,K_T,R_T$, the TOTAL-source decomposition $D_G=D_<+D_{\rm tail}-D_B$ and (119.10) give $Q_G(t)\le3(T+1)^{18}e^{\mathcal D(T,B)-\beta T}+3K_T+3R_T$ for every $t>0$. There is no additional endpoint factor on $R_T$. Now $\mathcal D(T,B)+18\log(T+1)=o(T)$, $\beta<E$ and $2\Delta/7>E$ by (119.12); hence (120.6). No commutation of a count projection with $P_G$ is needed. $\square$

### 120.4. A one-block ray and the independent raw antecedent

**Proposition 120.5 (Explicit physical count ray).** Let

$$
 A_0=\begin{pmatrix}11629676&10787706&10915964\\10915964&11296476&11120887\\10787706&11249145&11296476\end{pmatrix},\quad
 n=2mA_0,\quad T=200000000m\quad(m\ge1).
$$

These are strictly positive, balanced, globally even one-block counts at every prescribed closed root. Their constant law $\tau=A_0/10^8$ has certified bounds $0.000022265<I_0<0.000022271$, $0.000022260<I_1<0.000022272$, $0.00001125629<K<0.00001125631$, and $0.00003352<F<0.00003352731$. In particular $J<E$, and, for every $m$ and root,

$$
 \sup_{t>0}W_{v,t}(L_0u_nv_n^*L_1)
 \le\frac{1000e^{24}}3(T+1)^9e^{-0.00003352T}.
 \tag{120.7}
$$

*Proof.* Exact integer sums verify total mass and balance; complete support gives an Euler word at every root. The base proof's parity-preserving rounded count has all entries at least $7T/100$. Its last-exit queue lower bound gives $N_v(n)/M_f\le1000e^{24}(T+1)^9e^{-TK}$. Insert (119.7) into (120.3). For the stated angular intervals the independent audit uses 160-bit Arb on an 8192-point periodic grid for BOTH null branches and the alternative: at a true minimum the derivative vanishes, and the nearest-grid remainder is bounded by $(r+r^2)\pi^2/(2\cdot8192^2)$, $r=(1+\delta)/72$. This encloses global minima, rather than assuming an optimizer or a sampled minimum is exact. Arb also encloses $K$. These enclosures imply the displayed $F$ interval and (120.7). $\square$

The ATTAINED raw Chernoff barrier is the credited antecedent of §§24,53–54,63–64 and §119.4: $\min_{\tau\in\mathcal F}J(\tau)=C_{\min}$, $E/2\le C_{\min}<E$, with actual one-block globally even raw count rays. Its attainment is not newly claimed here. Separately, at the attainable physical frame pair $\theta=\phi=0$, $\sigma=+$, Arb Collatz bounds give $0.000022259<g(s)<0.000022270$ for $g(s)=-\log\rho(Q^sN^{1-s})$ at $s=.49,.50,.51$. Concavity bounds the supporting slope at $.50$ in $[-.0000011,.0000011]$, hence the ENTIRE Chernoff interval gives $C_{\min}<1141/50000000=.000022820$. Thus $\beta-C_{\min}>1/500000$. This comparison is additional to, and not an input to, (120.3)–(120.6). Raw row overlap supplies no lower bound on the actual filtered source; a rank-one source has squared norm $a_nb_n$, and a count summand is not the coherent aggregate.

### 120.5. Evidence, attribution and exact remaining scope

The compact [replay packet](../../../replay/mps-filtered-rate-120/README.txt) preserves BOTH author proofs, BOTH independent audits, their checkers and receipts byte-for-byte; its [manifest](../../../replay/mps-filtered-rate-120/manifest.json) records hashes, roles and immutable source identities. Base proof SHA-256 is `aa6aa9c00ad5a240ebcb70ee13a2aa9ae8daaf42070750288c011974c31868de`; extension proof SHA-256 is `db8a793a4f844aa5872d230d1b78456a420d4c9f44db489a4f2fa002f5afebf8`. Run `python3 -B replay/mps-filtered-rate-120/run.py --output /new/output-directory`. The adapter changes only source/path routing and output destinations in memory, preserving original mathematical checker bytes and historical pins. The base audit independently approves its pointwise certificate, ray and one-block result; the extension audit independently approves the segmented transfer and explicitly leaves the numerical certificate to that base review. This preparation is their editorial combination, using `theory-volume-template` and `codex-theory-ingest`, with no extra scientific-review seat. Historical model versions are not established; original attribution and licenses are retained.

EXACT finite evidence: the base audit uses algebraic full-phase coefficients and BOTH full inverse matrices at $T=8$, all roots (486 coefficient identities, 162 leverage checks); its rational-series constants and Laurent chart identities are exact. The extension audit supplies 65 exact allocation cases, four extra transportation fixtures, 15 physical cases at $T=10$, 597 exact two-resolvent checks, and nine rooted last-exit counts. These finite checks establish consistency only; at these small clocks the original low bands are empty. The all-ridge, all-length and true-cut conclusions are analytic proofs above. Rigorous interval certificates comprise the global angular grid WITH derivative remainder and positive-vector Collatz bounds WITH concavity over the whole Chernoff interval. The author's NumPy resolvent tests, floating matrix-power/character reconstruction, 18 sampled tilted radii and reported floating grid minima are separately labelled DIAGNOSTICS, not exact inverse or asymptotic certificates. This resolves the base audit's nonblocking wording comment without changing its preserved proof bytes.

Requests [#1241](https://github.com/the-omega-institute/trureturing-requests/issues/1241), including its §118–119 supplements, is the existing formalization destination. The exact new ordinary-proof targets are Lemma 120.1, Theorems 120.2–120.3, Corollary 120.4 and Proposition 120.5 with the hypotheses and quantifiers above. Their future atom IDs must be obtained from scoped native ingestion and source-context readback, not invented here. First reuse existing main-repository material; then prove only missing targets. The original request and the rate-$E$ target remain OPEN. No matching lower rate, exact limiting exponent, slower physical counterexample, nonempty low-band asymptotic, ordered open endpoints, other masks or contrasts, arbitrary-prior energy extension, unrestricted W5/(111.23), native minimax exponent or (61.5) is proved. This preparation performs no repository write, worktree, ingestion, Lean/kernel verification, external post, Pro call or delegation. The owner decides publication and official acceptance remains separate.

## 追加锚（本行以下为增补区）
