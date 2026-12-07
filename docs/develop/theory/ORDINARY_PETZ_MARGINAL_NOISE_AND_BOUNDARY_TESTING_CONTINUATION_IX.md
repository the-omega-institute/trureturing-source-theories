# Ordinary Petz marginal noise and boundary testing — continuation IX

> **Permanent source contract.** The atomizer is `generic-v1`. This
> manuscript is a reference input containing ordinary mathematical
> proofs and finite exact arithmetic. Formalization and freezing are
> recorded in the main repository. Once published, its existing text
> and numbering remain fixed; additions and corrections follow the
> final append anchor in new numbered sections.

This volume begins at §688 and uses the blockwise perturbation analysis and
common-decoder estimate of Continuation VIII at Theory revision
`9d9fd3af08229436e7dd1f978dc4870832b8a458`. The extension allows arbitrary
source coherence between reference blocks. Natural logarithms are used
throughout. The local score uses full trace norm and statistical errors use
$d(a,b)=\frac12\|a-b\|_1$. [Continuation VIII, §§676–687](https://github.com/the-omega-institute/trureturing-source-theories/blob/9d9fd3af08229436e7dd1f978dc4870832b8a458/docs/develop/theory/ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_VIII.md#682-uniform-finite-displacement-ordinary-petz-theorem)

## 688. Physical data and exact block pinching

Let $B=\mathbb C^2$, $E=\bigoplus_jE_j$, and $T=\operatorname{Tr}_E$.
Fix $P=\left(\begin{smallmatrix}p&h\\h&q\end{smallmatrix}\right)>0$,
$p+q=1$, $h>0$, and $Q_\tau=\operatorname{diag}(1-\tau,\tau)$,
$0<\tau\le1/4$. The faithful reference is
$$
 \sigma=(Q_\tau^{1/2}\otimes I)
 \begin{pmatrix}B_0&C\\C^*&F\end{pmatrix}
 (Q_\tau^{1/2}\otimes I),\qquad
 \operatorname{Tr}B_0=\operatorname{Tr}F=1,\quad\operatorname{Tr}C=0.
 \tag{688.1}
$$
Only the reference coefficients $B_0,C,F$ must be block diagonal on
$\bigoplus_jE_j$. Let $\Pi_j$ be the environmental block projections and
$\mathcal E(Y)=\sum_j(I\otimes\Pi_j)Y(I\otimes\Pi_j)$.
The source is any density $\rho$ with exact retained state $T\rho=P$.
Put $\rho_0=\mathcal E(\rho)$. The off-block source entries may take
any values compatible with this marginal and positivity.

Here are precisely the local hypotheses inherited from VIII. Set
$$
 \begin{gathered}
 n_j=\dim E_j,\quad s_j=\operatorname{Tr}F_j>0,\quad
 A_j=n_jF_j/s_j,\quad\operatorname{tr}_j=n_j^{-1}\operatorname{Tr}_{E_j},\\
 X_j=n_j(\rho_0)_j/s_j-P\otimes A_j,\quad
 U_j=n_j((B_0)_j-F_j)/s_j,\quad W_j=n_jC_j/s_j,\\
 \lambda_{\max}(A_j)/\lambda_{\min}(A_j)\le3,\qquad
 \varepsilon=\max_j(\|X_j\|+\|U_j\|+\|W_j\|),\\
 \delta_\tau=\sqrt\tau(1+|\log\tau|),\qquad
 \eta=\varepsilon+\delta_\tau.
 \tag{688.2}
 \end{gathered}
$$
All displayed operator norms are ordinary operator norms. The trace
$\operatorname{tr}_j$ on joint matrices includes the unnormalized retained
trace. The parameter $\eta$ is sufficiently small depending only on $P$.
Thus $I/3\le A_j\le3I$, $\sum_js_j=1$, and $\rho_0>0$.
The block masses may vanish along sequences of experiments. The following
global identities
$$
 \sum_js_j(\operatorname{id}\otimes\operatorname{tr}_j)X_j=0,
 \qquad\sum_js_j\operatorname{tr}_jU_j=
 \sum_js_j\operatorname{tr}_jW_j=0
 \tag{688.3}
$$
give the affine cancellations below.

The actual ordinary Petz channel and return are
$$
 \mathcal R(A)=\sigma^{1/2}
 (Q_\tau^{-1/2}AQ_\tau^{-1/2}\otimes I)\sigma^{1/2},
 \qquad\widehat\rho=\mathcal R(P).
 \tag{688.4}
$$
This is CPTP because $T\sigma=Q_\tau$. In particular $\widehat\rho>0$
and $\mathcal E(\widehat\rho)=\widehat\rho$.

**Lemma 688.1 (Physical pinching identity).** Define
$$
 \Delta=D(\rho\Vert\sigma)-D(P\Vert Q_\tau),\quad
 \Delta_0=D(\rho_0\Vert\sigma)-D(P\Vert Q_\tau),\quad
 \Delta_{\rm off}=D(\rho\Vert\rho_0).
$$
Then $T\rho_0=P$ and, exactly,
$$
 \Delta=\Delta_0+\Delta_{\rm off},\qquad
 D(\rho\Vert\widehat\rho)=
 \Delta_{\rm off}+D(\rho_0\Vert\widehat\rho).
 \tag{688.5}
$$
Proof. Environmental off-block entries have zero partial trace, so
$T\mathcal E=T$. The map $\mathcal E$ is self-adjoint for trace pairing,
and $\log\sigma$, $\log\rho_0$, $\log\widehat\rho$ belong to its range.
Consequently their traces against $\rho-\rho_0$ vanish. Expanding the
relative entropies proves both identities. The convention $0\log0=0$
allows a singular $\rho$; the three comparison matrices are faithful.
Both terms in the first identity are nonnegative, by data processing
and positivity of relative entropy, respectively. ∎

## 689. A shared potential and the sharp local coefficient

Put
$$
 \begin{gathered}
 r^2=(p-q)^2+4h^2,\quad L=h^2/q,\quad
 \epsilon_P=\max(0,r^2/2-L),\quad w_P=Pe_1,\\
 X_P=P/2+w_Pw_P^*/q+(\epsilon_P/2)I_2,\quad
 M=X_P\otimes F,\quad A=\operatorname{Tr}M
 =\tfrac12+q+L+\epsilon_P.
 \tag{689.1}
 \end{gathered}
$$
The padding $\epsilon_P$ is distinct from the perturbation $\varepsilon$.

**Lemma 689.1 (Weighted diagonal pairing).** For every Hermitian
contraction $H$, let $H_0=\mathcal E(H)$, $G=H-H_0$, and
$W_0=\operatorname{Tr}MH_0^2$, $W_\perp=\operatorname{Tr}MG^2$.
Uniformly over all blocks, masses and dimensions,
$$
 \begin{gathered}
 W_0+W_\perp=\operatorname{Tr}MH^2\le A,\qquad
 \rho_0\le(1+C_P'\varepsilon)P\otimes F
       \le2(1+C_P'\varepsilon)M,\\
 |\operatorname{Tr}H_0(\rho_0-\widehat\rho)|
 \le2(1+C_P'\eta)\sqrt{\Delta_0W_0}
       +C_P'\eta\sqrt{\Delta_0}.
 \tag{689.2}
 \end{gathered}
$$
Here and below $C_P'$ denotes constants depending only on $P$, whose
values may increase between estimates.

Proof. The conditional expectation bimodule identity gives
$\mathcal E(H_0G)=\mathcal E(GH_0)=0$. Since $M$ is block diagonal,
the cross terms have zero $M$-weighted trace. Also $H^2\le I$.
In a normalized block, $P\otimes A_j\ge\lambda_{\min}(P)I/3$ and
$\|X_j\|\le\varepsilon$. Relative domination therefore holds with
constant $3/\lambda_{\min}(P)$. Reassembling multiplies both sides by
$s_j/n_j$, so no block mass or global spectral floor enters. Finally
$X_P\ge P/2$.

For clarity, retain the quadratic forms before the final contraction
bound in VIII (677.3)–(677.4). Write $R_j=P\otimes A_j$ and
$\mathcal L_S(Y)=\int_0^\infty(S+z)^{-1}Y(S+z)^{-1}\,dz$. The local
energy and residual in VIII (684.2), (685.7) are
$$
 \begin{aligned}
 Q_j={}&\operatorname{tr}_jX_j\mathcal L_{R_j}(X_j)
 -2\operatorname{Re}\operatorname{tr}_j
       X_j\operatorname{diag}(\mathcal L_{A_j}(U_j),0)\\
 &+p\operatorname{tr}_jU_j\mathcal L_{A_j}(U_j)
       +2q\operatorname{tr}_jW_j^*A_j^{-1}W_j,\\
 V_j={}&\begin{pmatrix}D\sqrt{A_j}(U_j)&A_j^{-1/2}W_j\\0&0\end{pmatrix},\\
 E_j^{\rm lin}={}&X_j-V_j(P\otimes\sqrt{A_j})
                         -(P\otimes\sqrt{A_j})V_j^*.
 \end{aligned}
 \tag{689.3}
$$
For any Hermitian block $K$, the shared potential (676.2) gives
$$
 |\operatorname{tr}_jKE_j^{\rm lin}|^2
 \le2Q_j\operatorname{tr}_j[(X_P\otimes A_j)K^2].
 \tag{689.4}
$$
Indeed diagonalize $A_j$, sum its oriented environmental entries in
(677.3), and apply the same $X_P$ in (676.2) to each entry. The two
resulting traces in (677.4) are equal for Hermitian $K$, giving the
factor two in (689.4). The sum counts each ordered pair of environmental
indices once. The support calculation takes the full set of local directions.

Set $b_j^2=\|X_j\|_{2,j}^2+\|U_j\|_{2,j}^2+\|W_j\|_{2,j}^2$.
The coercivity and expansions in VIII §§684–686 state
$$
 Q_j\ge c_Pb_j^2,\qquad
 \Delta_0\ge(\tfrac12-C_P'\eta)\sum_js_jQ_j,
 \tag{689.5}
$$
and the normalized return residual differs from $E_j^{\rm lin}$ by
at most $C_P'\eta b_j$ in normalized trace norm. These estimates apply
to $\rho_0$: their affine terms cancel using exactly (688.3), and
their square-root expansion subtracts the linear residual before
estimating the remainder. Apply (689.4) with $K=(H_0)_j$, sum with
weights $s_j$, and use Cauchy–Schwarz. Its potential sum is exactly
$W_0$. The remainder is at most
$C_P'\eta\sum_js_jb_j\le C_P'\eta\sqrt{\Delta_0}$ by (689.5).
This proves (689.2), including $\Delta_0=0$ by coercivity. ∎

**Theorem 689.2 (Unrestricted source coherence).** Under (688.1)–(688.3),
as $\Delta\to0$,
$$
 \|\rho-\mathcal R(P)\|_1^2
 \le\bigl(4A+O_P(\eta+\sqrt\Delta)\bigr)\Delta.
 \tag{689.6}
$$
The estimate is uniform in block count, dimensions, masses and the
global environmental floor. If $L\ge r^2/2$, its leading coefficient
$4A=2+4q+4L$ is the sharp coefficient of VIII. For $L<r^2/2$ this
is the padded coefficient $2+4q+2r^2$, with no sharpness assertion.

Proof. Use one Hermitian contraction $H$ throughout. We have
$\operatorname{Tr}\rho_0G=0$, $\|G\|\le2$, and
$\operatorname{Tr}H(\rho-\rho_0)=\operatorname{Tr}\rho G$.
The Gibbs variational inequality, Golden–Thompson, and
$e^u\le1+u+u^2e^{|u|}/2$ give, for $s>0$,
$$
 \begin{aligned}
 s\operatorname{Tr}\rho G
 &\le\Delta_{\rm off}+\log\operatorname{Tr}e^{\log\rho_0+sG}\\
 &\le\Delta_{\rm off}+\log\operatorname{Tr}\rho_0e^{sG}\\
 &\le\Delta_{\rm off}+\tfrac12s^2e^{2s}
                           \operatorname{Tr}\rho_0G^2\\
 &\le\Delta_{\rm off}+s^2e^{2s}(1+C_P'\varepsilon)W_\perp.
 \tag{689.7}
 \end{aligned}
$$
Young's inequality bounds the main term in (689.2) by
$\Delta_0/s+s(1+C_P'\eta)^2W_0$. Because
$\rho_0-\widehat\rho$ is block diagonal, the total pairing is at most
$$
 \frac\Delta s+sA\max\{(1+C_P'\eta)^2,
                   (1+C_P'\varepsilon)e^{2s}\}
                   +C_P'\eta\sqrt\Delta.
 \tag{689.8}
$$
For $\Delta>0$ choose $s=\sqrt{\Delta/A}$ and optimize over $H$.
The result is $\|\rho-\widehat\rho\|_1
\le[2\sqrt A+O_P(\eta+\sqrt\Delta)]\sqrt\Delta$, proving (689.6).
If $\Delta=0$, (688.5) forces $\rho=\rho_0$. Equation (689.5) and the
exact return at zero perturbation give $\rho_0=\widehat\rho$. For
$L\ge r^2/2$, use the sharp tracial fixtures in VIII §686 with one
two-dimensional environmental block. Their physical perturbations have
size $O(t)$ after recentering at the actual $F(t)$ as in (688.2). Taking
$\tau=t^6$ gives $\eta\to0$, positive loss tending to zero, and
$\|\rho-\widehat\rho\|_1^2/\Delta\to C_P$. ∎

## 690. One common decoder for repeated experiments

**Theorem 690.1 (Uniform entropy comparison).** Let $\rho_i$ be any
experiment sharing the reference and block decomposition above, with
true retained states $P_i$ in a compact faithful coherent family and
$\inf_i|(P_i)_{01}|>0$. Assume (688.2) uniformly for their pinched
sources. Let $\Delta_i$ be their true losses and $d_0=\sup_i\Delta_i$.
There is a finite $K=\max\{1,K_1\}$, depending only on the retained
family, such that
$$
 D(\rho_i\Vert\mathcal R(P_i))\le K\Delta_i,\qquad
 \sup_i d\bigl(\rho_i^{\otimes N},
                  \mathcal R^{\otimes N}(P_i^{\otimes N})\bigr)
 \le\sqrt{1-e^{-KNd_0}}\quad(N\ge1).
 \tag{690.1}
$$
This includes two copies and requires no smallness of $Nd_0$.
It bounds the gap of optimized risks for decision losses in $[0,1]$.

Proof. The normalized pinched source and return in each block have
spectra in a common interval $[c_*,C_*]\subset(0,\infty)$, and their
normalized Hilbert–Schmidt difference is at most $C b_j$, by the local
source bound and the return expansion used in (689.5). On the segment
between them the logarithmic differential has norm at most $1/c_*$.
The Bregman remainder for $\operatorname{tr}Y\log Y$ is thus at most
$\|Y-Z\|_2^2/(2c_*)$. On reassembling, scalar logarithms from $s_j/n_j$
cancel, and the affine trace terms sum to zero since both global
states have trace one. Consequently
$D((\rho_i)_0\Vert\mathcal R(P_i))\le K_1(\Delta_i)_0$,
uniformly by (689.5). Equation (688.5) now gives
$D(\rho_i\Vert\mathcal R(P_i))\le
(\Delta_i)_{\rm off}+K_1(\Delta_i)_0\le K\Delta_i$.

The channel $\mathcal R$ is common to every label because it depends
only on $\sigma$. For diagonal $U$ commuting
with $Q_\tau$, with $\widetilde U=U\otimes I$,
$\mathcal R_{\widetilde U\sigma\widetilde U^*}(UP_iU^*)
=\widetilde U\mathcal R_\sigma(P_i)\widetilde U^*$.
Thus making a coherence real is only a coordinate change in its estimate.

For root fidelity $F(a,b)=\|\sqrt a\sqrt b\|_1$, use
$F(a,b)\ge e^{-D(a\Vert b)/2}$, multiplicativity, and
$d(a,b)\le\sqrt{1-F(a,b)^2}$. They prove (690.1) for the single
common channel $\mathcal R^{\otimes N}$. The forward channel
$T^{\otimes N}$ is exact. Pulling full-experiment decision rules back
through the common decoder bounds their risk change by (690.1),
while the exact forward channel gives the other comparison. ∎

## 691. An exact physical Bernoulli comparison

**Theorem 691.1 (Exact optimal common reverse radius).** Take two
one-dimensional environmental blocks, $F=I_2/2$,
$\sigma=Q_\tau\otimes F$,
$P=\left(\begin{smallmatrix}1/2&1/4\\1/4&1/2\end{smallmatrix}\right)$,
and, with $X$ the environmental Pauli matrix,
$$
 \rho_\pm=P\otimes(I_2\pm tX)/2,\quad0<t<1,\qquad
 k(t)=\frac{(1+t)\log(1+t)+(1-t)\log(1-t)}2.
 \tag{691.1}
$$
These are faithful physical states with $T\rho_\pm=P$,
$\mathcal E(\rho_\pm)=P\otimes F$, $\varepsilon=0$, and
$\Delta_\pm=k(t)=t^2/2+O(t^4)$. For every $N\ge1$, the unrestricted
common reverse error is exactly
$$
 \begin{aligned}
 \delta_N(t)&=\inf_{\mathcal D\ {\rm CPTP}}\max_{\pm}
       d(\rho_\pm^{\otimes N},\mathcal D(P^{\otimes N}))\\
 &=\tfrac12d(\rho_+^{\otimes N},\rho_-^{\otimes N})\\
 &=\mathbb P_t(S_N>0)+\tfrac12\mathbb P_t(S_N=0)-\tfrac12,
 \tag{691.2}
 \end{aligned}
$$
where $S_N$ is the sum of independent signs with
$\mathbb P_t(Y=1)=(1+t)/2$.

Proof. The product-reference entropy identity proves the loss formula;
pinching deletes the environmental off-diagonal entries exactly. Every reverse
channel receives the identical input on both labels, so the triangle
inequality gives the lower bound in (691.2). The channel preparing
$\frac12(\rho_+^{\otimes N}+\rho_-^{\otimes N})$ attains it. Diagonalizing
the environmental $X$ leaves two Bernoulli sign laws with the same
retained tensor factor. Their likelihood ratio is
$((1+t)/(1-t))^{S_N}$; majority with a fair tie is the optimal
uniform-prior test. Its gain over chance is half their total variation,
which is exactly (691.2). The actual ordinary Petz channel is
$\mathcal R(A)=A\otimes F$. ∎

## 692. Gaussian profile and a proof at every rate

**Lemma 692.1 (Exact integral, including even sample counts).** For
$n=2m+1$,
$$
 \delta_n(t)=a_n\int_0^t(1-v^2)^m\,dv,\qquad
 a_n=\frac{(2m+1)\binom{2m}{m}}{2\,4^m},\qquad
 \delta_{2m}(t)=\delta_{2m-1}(t)\quad(m\ge1).
 \tag{692.1}
$$
Proof. With $p=(1+t)/2$, differentiation of
$\sum_{j=m+1}^{2m+1}\binom{2m+1}{j}p^j(1-p)^{2m+1-j}$ telescopes to
$(2m+1)\binom{2m}{m}p^m(1-p)^m$. Multiply by $dp/dt=1/2$ and
integrate from $t=0$, where the gain is zero. For $2m$ observations,
compare with the first $2m-1$. Only sums $+1$ and $-1$ can change the
decision; the change in success probability is
$\frac12[p\mathbb P_t(S_{2m-1}=-1)
-(1-p)\mathbb P_t(S_{2m-1}=1)]=0$ by the binomial formula. ∎

**Theorem 692.2 (Exact Gaussian limit and uniform all-rates order).**
If $N\to\infty$, $t\to0$, and $Nk(t)\to u\in[0,\infty)$, then
$$
 \delta_N(t)\longrightarrow\Phi(\sqrt{2u})-\tfrac12.
 \tag{692.2}
$$
If instead $Nk(t)\to\infty$ with $t\to0$, the limit is $1/2$.
For every integer $N\ge1$ and $0\le t\le1/2$, one has, for example,
$$
 \frac1{16}\min\{\sqrt{Nk(t)},1\}
 \le\delta_N(t)\le\sqrt2\min\{\sqrt{Nk(t)},1\}.
 \tag{692.3}
$$
Moreover, if $N\to\infty$ and $0<Nk(t)\to0$, then
$\delta_N(t)\sim\sqrt{Nk(t)/\pi}$ without any further rate condition.

Proof. The standardized sum under the positive label has mean shift
$\sqrt N t/\sqrt{1-t^2}\to\sqrt{2u}$. A triangular-array CLT applies
because the signs are bounded and their variances stay away from zero.
The maximal binomial atom is $O(N^{-1/2})$ uniformly for $t\le1/2$,
so ties do not affect the limit. This proves (692.2). For $Nk(t)\to
\infty$, $Nt^2\to\infty$ and Hoeffding's inequality gives
$\mathbb P_t(S_N\le0)\le e^{-Nt^2/2}\to0$.

Here is a separate argument that remains effective at arbitrarily
small $Nk(t)$. For $c_m=\binom{2m}{m}/4^m$, the recursion
$c_{m+1}/c_m=(2m+1)/(2m+2)$ proves by induction
$1/(2\sqrt m)\le c_m\le1/\sqrt{m+1}$ for $m\ge1$.
Including $m=0$ directly gives $\sqrt n/4\le a_n\le\sqrt n$.
For $0\le v\le\min(t,1/\sqrt n)$, Bernoulli's inequality gives
$(1-v^2)^m\ge1-m/n\ge1/2$. Thus (692.1) yields
$$
 \tfrac18\min\{\sqrt n\,t,1\}\le\delta_n(t)
 \le\min\{\sqrt n\,t,\tfrac12\}.
 \tag{692.4}
$$
For even $N$, use $n=N-1\ge N/2$ and the exact equality in (692.1);
for odd $N$ use $n=N$. Finally $k(0)=k'(0)=0$ and
$1\le k''(t)=1/(1-t^2)\le4/3$ give
$t^2/2\le k(t)\le2t^2/3$ on this interval. These facts imply
(692.3) with the displayed constants. If $Nk(t)\to0$, the integrand
in (692.1) is $1+O(Nt^2)$ uniformly on $[0,t]$. Stirling's formula
gives $a_n\sim\sqrt{n/(2\pi)}$, proving the final equivalent.
Thus the $N\Delta$ scale and square-root onset are optimal within
the enlarged physical class. The exact profile (692.2) concerns the
optimal common reverse radius of this subfamily; (690.1) is the
uniform ordinary-Petz comparison. ∎

## 693. Divergent relative source coherence at vanishing loss

**Proposition 693.1 (Faithful rare-sector family).** Fix a faithful retained state $P$ as in (688.1)–(688.3) and take any admissible $\tau$. There is a sequence with zero pinched perturbation, strictly positive loss tending to zero, and an unbounded operator norm of the relative off-block source difference.

Proof. For $n\ge2$, use $n+1$ one-dimensional environmental blocks, put $m_n=1/n$, and let $F_n=\operatorname{diag}(1-m_n,m_n/n,\dots,m_n/n)$. On the span of the last $n$ coordinates put $\psi_n=n^{-1/2}\sum_{j=1}^n|j\rangle$ and $\theta_n=(1-1/n)|\psi_n\rangle\langle\psi_n|+I_n/n^2$. At reference $\sigma_\tau=Q_\tau\otimes F_n$ take the faithful source
$$
\rho_n=P\otimes\bigl((1-m_n)|0\rangle\langle0|+m_n\theta_n\bigr).
$$
Its exact retained marginal is $P$ and its pinched state and ordinary return both equal $P\otimes F_n$. On the rare sector the relative difference after conjugation by $(P\otimes F_n)^{-1/2}$ is
$$
I_2\otimes(1-1/n)\bigl(n|\psi_n\rangle\langle\psi_n|-I_n\bigr).
$$
Its operator norm is $(1-1/n)(n-1)$. The direct-sum entropy identity and convexity in the first argument give
$$
0<\Delta_n=m_nD(\theta_n\Vert I_n/n)\le m_n(1-1/n)\log n\longrightarrow0.
$$
The full trace-norm return error is $2m_n(1-1/n)^2$, by the eigenvalues of $|\psi_n\rangle\langle\psi_n|-I_n/n$. The same family thus meets the hypotheses with vanishing loss even when its relative source coherence diverges.

## 694. The Gaussian profile of the ordinary return

**Proposition 694.1 (Fixed ordinary decoder in the Bernoulli experiment).** For the physical pair $\rho_\pm=P\otimes(I\pm tX)/2$ and reference $Q_\tau\otimes I_2/2$ above, let $t\to0$, $N\to\infty$, and $N\Delta\to u\in[0,\infty)$. The ordinary Petz reverse error in half trace norm converges to $2\Phi(\sqrt{u/2})-1$. For $0<u<\infty$ this is strictly greater than the optimal common reverse error $\Phi(\sqrt{2u})-1/2$.

Proof. The returned environmental law is fair. By symmetry it suffices to compare the biased plus law with the fair law. Under both laws the likelihood ratio depends on the plus count $K$. The total variation distance is the difference of their upper-tail probabilities on
$$
K> -\frac{N\log(1-t)}{\log((1+t)/(1-t))}
 =\frac N2+\frac{Nt}{4}+O(Nt^3).
$$
At equality the two laws contribute the same mass. The threshold, centered at the biased and fair means respectively and divided by $\sqrt N/2$, tends to $-\sqrt{u/2}$ and $\sqrt{u/2}$ because $t\sqrt N\to\sqrt{2u}$. The binomial triangular-array central limit theorem applies to both laws and gives the difference of normal tails as stated. For $u>0$, strict concavity of $\Phi$ on $[0,\infty)$ applied to $0$ and $\sqrt{2u}$ gives the strict comparison.

These results concern the ordinary-recovery setting of Yang's data-processing
problem. The reference remains block diagonal, and the contrast bound applies
inside each reference block. [Yang, arXiv:2609.33815v2](https://arxiv.org/abs/2609.33815v2)

## 追加锚（本行以下为增补区）

## 695. Relative perturbations of the reference

Let $B$ have dimension $d_B$, let $E=\bigoplus_j E_j$, and let $\Pi$ be
environmental block pinching on $B\otimes E$. Put $T=\operatorname{Tr}_E$.
For a faithful reference $\sigma$ and any density $\rho$, define
$$
 \sigma_0=\Pi\sigma,\quad K=\sigma-\sigma_0,\quad
 Q=T\sigma=T\sigma_0,\quad P=T\rho.
$$
Write $R=\mathcal R_{\sigma,T}(P)$ and $R_0=\mathcal R_{\sigma_0,T}(P)$ for
the ordinary Petz returns in (688.4), using the actual common marginal $Q$.
Let $\Delta=D(\rho\Vert\sigma)-D(P\Vert Q)$ and
$\Delta'=D(\rho\Vert\sigma_0)-D(P\Vert Q)$. Assume
$$
 \kappa=\|\sigma_0^{-1/2}K\sigma_0^{-1/2}\|<1,\qquad
 \alpha=\operatorname{atanh}\kappa.
 \tag{695.1}
$$

**Lemma 695.1 (Weighted Sylvester bound).** Suppose the restriction of
$\sigma_0$ to $B\otimes E_j$ obeys
$$
 \sigma_{0,j}\le c a_j(Q\otimes I_{E_j}),\qquad
 a_j>0,\qquad\sum_j a_j\dim E_j=1.
 \tag{695.2}
$$
Then $\|R-R_0\|_1\le 2a$, where
$a^2=c d_B\|P\|_\infty\kappa^2/(1-\kappa)$. The same $a$ bounds the
Hilbert–Schmidt distance between the square-root factors of $R$ and $R_0$.

Proof. Set $M=(Q^{-1/2}\sqrt P)\otimes I_E$, $A=\sqrt\sigma-\sqrt{\sigma_0}$,
and $H=\bigoplus_j c\|P\|_\infty a_j\sigma_{0,j}^{-1}$. Inverting (695.2)
gives $MM^*\le H$. The normalized weights give
$\operatorname{Tr}\sigma_0 H=c d_B\|P\|_\infty$, and $H$ commutes with
$\sigma_0$. The exact equation
$$
 \sqrt{\sigma}A+A\sqrt{\sigma_0}=K
$$
gives $A_{uv}=K_{uv}/(\sqrt u+\sqrt v)$ in a left eigenbasis of $\sigma$
and a right common eigenbasis of $\sigma_0,H$. The letters $u,v$ denote
the positive reference eigenvalues, with multiplicities. If $h_v$ is
the corresponding right eigenvalue of $H$, then
$$
 \|AM\|_2^2
 \le\operatorname{Tr} A^2H
 =\sum_{u,v}\frac{h_v|K_{uv}|^2}{(\sqrt u+\sqrt v)^2}
 \le\operatorname{Tr}(K\sigma^{-1}K H).
$$
The relative order from (695.1) gives
$K\sigma^{-1}K\le K\sigma_0^{-1}K/(1-\kappa)
 \le\kappa^2\sigma_0/(1-\kappa)$. Thus $\|AM\|_2\le a$.
Both factors $\sqrt\sigma M$ and $\sqrt{\sigma_0}M$ have Hilbert–Schmidt
norm one because the retained marginal is $Q$ in both cases.
Expanding the difference of their products with their adjoints and applying
the Schatten product bound proves the trace-norm estimate.

**Lemma 695.2 (Loss against the pinched reference).** Under (695.1),
$$
 \sqrt{\Delta'}\le b(\Delta,\kappa)
 :=\frac{\alpha}{\sqrt2}+\sqrt{\Delta+\frac{\alpha^2}{2}}.
 \tag{695.3}
$$

Proof. Set $L=\log\sigma-\log\sigma_0$ and $d=D(\rho\Vert\Pi\rho)$.
Operator Jensen for $\log$ gives $\Pi L\le0$. Operator monotonicity gives
$\log(1-\kappa)I\le L\le\log(1+\kappa)I$. Subtract the midpoint of
these bounds in the trace pairing with $\rho-\Pi\rho$. The exact entropy
difference and Pinsker's inequality give
$$
 \Delta'-\Delta=\operatorname{Tr}\rho L
 \le\alpha\|\rho-\Pi\rho\|_1\le\alpha\sqrt{2d}.
$$
The pinching entropy identity gives
$\Delta'=D(\Pi\rho\Vert\sigma_0)-D(P\Vert Q)+d\ge d$ by data processing.
This identity includes singular $\rho$ since
$\operatorname{supp}\rho\subseteq\operatorname{supp}\Pi\rho$.
The resulting quadratic inequality in $\sqrt{\Delta'}$ proves (695.3).

## 696. Ordinary Petz recovery with both sources of coherence

**Theorem 696.1 (Finite transfer through a coherent reference).** Let
$B$ be a qubit. Assume that $\sigma_0$ and $\Pi\rho$ satisfy
(688.1)–(688.3) at the actual retained state $P$. Use
$\eta$ from (688.2) and set $C_P^{\rm pad}=4\operatorname{Tr}X_P$
from (689.1). Then, for sufficiently small $b=b(\Delta,\kappa)$,
$$
 \|\rho-R\|_1
 \le\bigl[\sqrt{C_P^{\rm pad}}+O_P(\eta+b)\bigr]b
 +2\kappa\sqrt{\frac{2c\|P\|_\infty}{1-\kappa}},
 \qquad c=3+\varepsilon .
 \tag{696.1}
$$
The estimate is uniform on compact faithful retained families with
coherence bounded away from zero. Both the reference perturbation and
the coherent source may couple every pair of environmental blocks.

Proof. In (688.2) take $a_j=s_j/n_j$. The normalized reference bracket
is $I_2\otimes A_j$ plus a matrix of norm at most
$\|U_j\|+\|W_j\|\le\varepsilon$, so (695.2) holds with the stated $c$.
Apply (689.6) to the full source $\rho$ and the pinched reference
$\sigma_0$ at loss $\Delta'$. Lemma 695.2 bounds $\sqrt{\Delta'}$ by
$b$, and Lemma 695.1 bounds $\|R-R_0\|_1$. The triangle inequality yields
(696.1).

For fixed $P$, if $\Delta\downarrow0$, $\eta\to0$, and
$\kappa/\sqrt\Delta\to v\in[0,\infty)$, then the squared score satisfies
$$
 \limsup\frac{\|\rho-R\|_1^2}{\Delta}\le
 \left[
 \sqrt{C_P^{\rm pad}}\Bigl(\frac v{\sqrt2}+\sqrt{1+\frac{v^2}{2}}\Bigr)
 +2v\sqrt{6\|P\|_\infty}
 \right]^2 .
 \tag{696.2}
$$
This follows from $\alpha=\kappa+O(\kappa^3)$ and $c\to3$.
For $v=0$ this preserves the sharp coefficient $C_P$ on $L\ge r^2/2$.
The tracial within-block examples of Theorem 689.2 attain that coefficient
in the enlarged class by taking $\kappa=0$.

## 697. Repeated physical experiments with a common reference

**Theorem 697.1 (Common decoder at the $N\Delta$ scale).** Let
$\rho_i$ share $\sigma,T,\Pi$ and satisfy the compact retained-family
and uniform local hypotheses of Theorem 690.1 for reference $\sigma_0$.
Use their actual marginals $P_i=T\rho_i$, true losses $\Delta_i$, and the constant $K_*$ from (690.1).
For $b_i=b(\Delta_i,\kappa)$ and
$a_i^2=c d_B\|P_i\|_\infty\kappa^2/(1-\kappa)$, one has
$$
 d\bigl(\rho_i^{\otimes N},\mathcal R_{\sigma,T}^{\otimes N}(P_i^{\otimes N})\bigr)
 \le\min\left(1,\sqrt{1-e^{-K_* N b_i^2}}+\min(1,\sqrt N\,a_i)\right),
 \qquad d(\omega,\nu)=\tfrac12\|\omega-\nu\|_1.
 \tag{697.1}
$$

Proof. Lemma 695.1 bounds the Hilbert–Schmidt distance between the
unit purifications $\sqrt\sigma M_i$ and $\sqrt{\sigma_0}M_i$ by $a_i$.
Their real inner product is at least $1-a_i^2/2$, so the two returns have
root fidelity at least $\max(0,1-a_i^2/2)$. Multiplicativity of root
fidelity and the trace distance–fidelity inequality give the error
$\min(1,\sqrt N\,a_i)$ between their product states. For $Na_i^2<1$ use
$(1-a_i^2/2)^{2N}\ge1-Na_i^2$. For $Na_i^2\ge1$ use the unit upper
bound on trace distance. Apply Theorem 690.1 and (695.3) to the pinched
reference, then apply the triangle inequality.

The original full states map exactly to the retained states under
$T^{\otimes N}$. The map $\mathcal R_{\sigma,T}^{\otimes N}$ is a
common reverse channel. If $\sup_i\Delta_i=O(1/N)$ and
$\kappa=o(N^{-1/2})$, then uniformly over $i$, $\sqrt N\,a_i=o(1)$ and
$N(b_i^2-\Delta_i)=o(1)$. This follows by squaring (695.3).
The reverse bound and the corresponding risk comparison for losses in
$[0,1]$ therefore keep the same asymptotic $N\Delta$ window.

## 698. A tangent bound for every environmental contrast

**Proposition 698.1 (A common potential at every ratio).** For a coherent
faithful retained qubit and the physical all-support tangent form of
VIII, Lemma 660.1, every finite faithful environment satisfies
$$
 \frac{2\|E^{\rm lin}\|_1^2}{\mathcal Q}\le
 K_P=2+2r+4q+4h^2/q,\qquad
 r=\sqrt{(p-q)^2+4h^2},\qquad\mathcal Q>0.
 \tag{698.1}
$$

Proof. Diagonalize the environment. On a link with eigenvalues $a,b>0$
write $\mu=M(a,b)$ for the logarithmic mean and $A_0=(a+b)/2$.
The off-diagonal retained coordinates of the two-term dual
$\Gamma_0$ have the matrix in VIII (676.3) before its contrast
estimate, namely $\frac12\left(\begin{smallmatrix}
\mu&\mu r\zeta\\ \mu r\zeta&g
\end{smallmatrix}\right)$, where
$\zeta=(\sqrt a-\sqrt b)/(\sqrt a+\sqrt b)$. By homogeneity of
VIII, Lemma 665.1, $\mu,g\le A_0$, and $|\zeta|\le1$. Thus this matrix
is bounded by $A_0\lambda_{\max}(P)I$. The retained diagonal coefficients
$\mu\lambda_i$ obey the same bound. In (676.1), the two remaining
squares are bounded by $(b/q)\|Hw_P\|^2$ and $(a/q)\|H^*w_P\|^2$.
Consequently, with $X=\lambda_{\max}(P)I_2/2+w_Pw_P^*/q$, the full pair
dual obeys
$$
 \Gamma_{a,b}(H)\le a\operatorname{Tr}(XHH^*)+b\operatorname{Tr}(XH^*H).
$$
The same $X$ applies to all ordered environmental pairs. Summing as in
(677.3)–(677.4) with the full sign contraction gives
$2\|E^{\rm lin}\|_1^2/\mathcal Q\le4\operatorname{Tr}X=K_P$.
For balanced $P$ with $0<h<(\sqrt5-1)/4$, this bound is strictly below
six for every contrast. At $p=q=1/2$ and $h=1/4$ it is $11/2$.

**Corollary 698.2 (Finite displacement at fixed contrast).** Use the
block-diagonal source and reference setting of VIII, Theorem 682.1,
with $\operatorname{cond}(A_j)\le H<\infty$ for one fixed $H$.
Then $e_\tau^2/\Delta_\tau\le K_P+O_{P,H}(\varepsilon+\delta_\tau)$
when $\Delta_\tau>0$ and the perturbations are sufficiently small.

Proof. Since $H^{-1}I\le A_j\le HI$, the logarithmic and square-root
resolvent estimates in VIII, §§683–685 use the same endpoint integrals
with $H^{-1}$ in place of $1/3$. For instance
$\int_0^\infty q_i/(H^{-1}q_i+z)^2\,dz=H$.
The omitted log terms remain bounded by
$O_{P,H}((\varepsilon+\delta_\tau)\eta_j^2)$, and the return residual
after subtracting its linear part is $O_{P,H}((\varepsilon+\delta_\tau)\eta_j)$.
The same exact global affine cancellation applies. The completed
$U$ coefficient (684.4) has positive minimum $\gamma(P,H)$ on
$[H^{-1},H]^2$ by strict weighted arithmetic–geometric mean.
With $B_U=\lambda_{\max}(P)H^2$, the recentering satisfies
$\|X_j-Z_j\|_2\le B_U\|U_j\|_2$. The coefficients of $Z_j,U_j,W_j$ in
the completed energy are bounded below by
$1/(\lambda_{\max}(P)H)$, $\gamma(P,H)$ and $2q/H$, respectively.
Hence $Q_j\ge c(P,H)\eta_j^2$ for a positive $c(P,H)$. Apply the
common potential of Proposition 698.1 in each block and sum with
the physical masses as in §686. This yields the ratio after division
by the actual loss.

The squared score in (696.2) concerns reference perturbations measured
relative to their pinched reference. Arbitrary reference coherence and the
general coefficient-six question remain open. [Yang, arXiv:2609.33815v2](https://arxiv.org/abs/2609.33815v2)

## 追加锚（本行以下为增补区）

## 699. Weighted reference defects without a relative norm bound

Keep the finite-dimensional setting and ordinary Petz convention of §§688–690.
Let $T=\operatorname{Tr}_E$, let $\Pi$ be environmental block pinching for
$E=\bigoplus_jE_j$, and set
$$
 \sigma_0=\Pi\sigma,\quad Q=T\sigma=T\sigma_0,\quad
 P=T\rho,\quad \rho_0=\Pi\rho,\quad L=\log\sigma-\log\sigma_0,
$$
$$
 \Delta=D(\rho\Vert\sigma)-D(P\Vert Q),\qquad
 \Delta'=D(\rho\Vert\sigma_0)-D(P\Vert Q).
$$
The reference $\sigma$ is faithful; the source $\rho$ may be singular.
The operational statements use the retained-qubit setting of §§689–690;
the weighted lemmas below use $d_B=\dim B$.
Assume the local hypotheses of Theorems 689.2 and 690.1 for
$(\rho,\sigma_0)$: the final coefficient $F$ has normalized within-block
contrast at most three, and relative source smallness is imposed on
$\rho_0$ only. In their normalization, put
$$
 \Theta=P\otimes F,\qquad
 \rho_0\le A\Theta,\qquad
 A=1+\frac{3\varepsilon}{\lambda_{\min}(P)}.
 \tag{699.1}
$$
In particular, $\rho_0$ is faithful and $A$ is uniform on compact faithful
retained families. Write $n_j=\dim E_j$, $s_j=\operatorname{Tr}F_j$,
$a_j=s_j/n_j$, and $c=3+\varepsilon$. The normalized reference bracket is
$$
 \sigma_{0,j}\le c a_j(Q\otimes I_{E_j}),\qquad
 \sum_j n_ja_j=1.
 \tag{699.2}
$$
All traces below are ordinary matrix traces, logarithms are natural, and
$\|\cdot\|_1$ is the full trace norm. Put
$R=\mathcal R_{\sigma,T}(P)$ and $R_0=\mathcal R_{\sigma_0,T}(P)$.

**Lemma 699.1 (Weighted square-root corners).** Define, on $B\otimes E_j$,
$$
 W_j=I_{B\otimes E_j}
 -\sigma_{0,j}^{-1/4}(\Pi\sqrt\sigma)_j\sigma_{0,j}^{-1/4},
 \qquad
 a^2=2c\|P\|_\infty\sum_j a_j\operatorname{Tr}W_j.
 \tag{699.3}
$$
Then $0\le W_j\le I_{B\otimes E_j}$. There are Hilbert–Schmidt unit
purifications $V,V_0$ of $R,R_0$ such that
$$
 \|V-V_0\|_2\le a,\qquad \|R-R_0\|_1\le2a,
 \qquad
 d(R^{\otimes N},R_0^{\otimes N})\le\min(1,\sqrt N\,a),
 \quad d(\omega,\nu)=\tfrac12\|\omega-\nu\|_1.
 \tag{699.4}
$$
If $\sigma\ge\bigoplus_j(1-v_j)\sigma_{0,j}$ with $0\le v_j\le1$, then
$$
 a^2\le2c d_B\|P\|_\infty
       \sum_j s_j\bigl(1-\sqrt{1-v_j}\bigr).
 \tag{699.5}
$$

Proof. Operator Jensen gives $0\le\Pi\sqrt\sigma\le\sqrt{\sigma_0}$,
which proves the corner inequalities. Set
$$
 M=(Q^{-1/2}\sqrt P)\otimes I_E,\qquad
 Y=\sqrt\sigma-\sqrt{\sigma_0},\qquad
 H=\bigoplus_j c\|P\|_\infty a_j\sigma_{0,j}^{-1}.
$$
Inverting (699.2) gives $MM^*\le H$, hence
$\|YM\|_2^2\le\operatorname{Tr}HY^2$. The weight $H$ is block diagonal
and commutes with $\sigma_0$. Thus $\Pi\sigma=\sigma_0$ gives
$\operatorname{Tr}H(\sigma+\sigma_0)=2\operatorname{Tr}H\sigma_0$.
The two cross terms in $Y^2$ have the same real trace, so the exact identity is
$$
 \begin{aligned}
 \operatorname{Tr}HY^2
 &=2c\|P\|_\infty\sum_j a_j
   \left[d_Bn_j-
     \operatorname{Tr}\bigl(\sigma_{0,j}^{-1/2}(\Pi\sqrt\sigma)_j\bigr)
   \right]\\
 &=2c\|P\|_\infty\sum_j a_j\operatorname{Tr}W_j=a^2.
 \end{aligned}
 \tag{699.6}
$$
Take $V=\sqrt\sigma M$ and $V_0=\sqrt{\sigma_0}M$. Both have squared
Hilbert–Schmidt norm $\operatorname{Tr}(Q Q^{-1/2}PQ^{-1/2})=1$, and
$VV^*=R$, $V_0V_0^*=R_0$. The product difference bound gives $2a$.
Their root fidelity is at least $\max(0,1-a^2/2)$; tensor multiplicativity,
$(1-a^2/2)^{2N}\ge1-Na^2$ when $Na^2<1$, and the unit bound on $d$
give (699.4). Finally, operator monotonicity of the square root gives
$W_j\le(1-\sqrt{1-v_j})I_{B\otimes E_j}$, proving (699.5).

**Lemma 699.2 (Exponential-moment loss transfer).** For every $t>1$, put
$$
 \psi(t)=\operatorname{Tr}\Theta(e^{tL}-I-tL)\ge0,\qquad
 b_t^2=\frac{t\Delta+A\psi(t)}{t-1}.
$$
Then
$$
 \Delta'\le b_t^2.
 \tag{699.7}
$$

Proof. The exact pinching identity and data processing give
$$
 d_0:=D(\rho\Vert\rho_0)\le\Delta'
 =d_0+D(\rho_0\Vert\sigma_0)-D(P\Vert Q).
$$
Operator Jensen for $\log$ gives $\Pi L\le0$, hence
$\operatorname{Tr}\rho_0L\le0$. Gibbs variation and Golden–Thompson yield
$$
 \begin{aligned}
 t(\Delta'-\Delta)=t\operatorname{Tr}\rho L
 &\le d_0+\log\operatorname{Tr}e^{\log\rho_0+tL}\\
 &\le d_0+\log\operatorname{Tr}\rho_0e^{tL}\\
 &\le d_0+\operatorname{Tr}\rho_0(e^{tL}-I-tL)\\
 &\le d_0+A\psi(t)\le\Delta'+A\psi(t).
 \end{aligned}
$$
Here $\log u\le u-1$ and $e^{tL}-I-tL\ge0$ justify the last steps.
Rearrangement proves (699.7). More generally this loss comparison holds
whenever a pinched density $\Theta$ satisfies $\rho_0\le A\Theta$,
including singular $\rho_0$. For $0<\delta<1$ replace $\rho_0$ in the Gibbs
calculation by $\rho_{0,\delta}=(1-\delta)\rho_0+\delta\sigma_0$. It is
faithful and pinched. Positivity gives
$\operatorname{supp}\rho\subseteq\operatorname{supp}\rho_0$, so logarithm
monotonicity gives $D(\rho\Vert\rho_{0,\delta})\le d_0-\log(1-\delta)$.
For this inequality one can add a positive scalar multiple of the
identity to both compared matrices and then let the scalar tend to zero.
The sign of $\operatorname{Tr}\rho_{0,\delta}L$ still follows from
pinching. The expectation of the fixed positive remainder
$e^{tL}-I-tL$ tends to its expectation under $\rho_0$, bounded by
$A\psi(t)$. Taking $\delta$ to zero gives (699.7) on the same scale.
The sharp-score applications below use the local faithful retained
hypotheses of §§688–690.

## 700. The score and product-experiment windows

**Theorem 700.1 (Finite ordinary return and both operational windows).**
Under the preceding local hypotheses, for sufficiently small $b_t$,
$$
 \|\rho-R\|_1\le
 \left[\sqrt{C_P^{\rm pad}}
       +O_P(\varepsilon+\delta_\tau+b_t)\right]b_t+2a.
 \tag{700.1}
$$
The constants are uniform on the compact retained families of Theorem
689.2. Consequently, along a sequence with positive true loss
$\Delta\to0$, $\varepsilon+\delta_\tau\to0$, and
$$
 t\to\infty,\qquad A\psi(t)=o(t\Delta),\qquad a^2=o(\Delta),
 \tag{700.2}
$$
the squared-score limsup is at most $C_P^{\rm pad}$ for fixed $P$.
In the sharp retained class of Theorem 689.2 this is its sharp coefficient
$C_P$.

For a label family sharing one $\sigma,T,\Pi$ and satisfying the uniform
local hypotheses of Theorem 690.1 for $\sigma_0$, use the corresponding
$a_i,b_{t,i}$ and its constant $K_*$. One common ordinary Petz decoder obeys
$$
 d\left(\rho_i^{\otimes N},
    \mathcal R_{\sigma,T}^{\otimes N}(P_i^{\otimes N})\right)
 \le\min\left(1,
    \sqrt{1-e^{-K_*Nb_{t,i}^2}}+\min(1,\sqrt N\,a_i)\right).
 \tag{700.3}
$$
The forward channel is exactly $T^{\otimes N}$. If
$$
 \sup_i\Delta_i=O(N^{-1}),\qquad t_N\to\infty,\qquad
 \sup_i A_i\psi_i(t_N)=o(t_N/N),\qquad
 \sup_i a_i^2=o(N^{-1}),
 \tag{700.4}
$$
then the original $N\Delta$ comparison, including its risk comparison for
losses in $[0,1]$, is stable uniformly in the labels.

Proof. Apply Theorem 689.2 at loss $\Delta'$, use (699.7), and add (699.4).
Under (700.2), $b_t^2/\Delta\to1$ and $a/\sqrt\Delta\to0$, proving the
score assertion. For (700.3), apply Theorem 690.1 to $R_{0,i}$ and add
the product displacement (699.4). The decoder depends only on the common
reference and channel. Finally,
$$
 b_{t,i}^2-\Delta_i=\frac{\Delta_i+A_i\psi_i(t)}{t-1},
$$
so (700.4) gives $\sup_iN(b_{t_N,i}^2-\Delta_i)=o(1)$ and
$\sup_i\sqrt N\,a_i=o(1)$, as required. Positive loss is needed only
for the score quotient; the finite inequalities also hold at zero loss.

## 701. Divergent relative norm and an entropy obstruction

**Proposition 701.1 (Faithful sharp examples with divergent relative norm).**
The window (700.2) includes faithful sharp examples for which
$\|\sigma_0^{-1/2}(\sigma-\sigma_0)\sigma_0^{-1/2}\|\to\infty$.

Proof. Take faithful primary tracial sharp examples from Theorem 689.2,
with fixed retained $P$, positive true core loss $d_n\to0$, and full
core return error $e_n$. Use the same $P,Q$ for core and rare components
within each stage. Give the core weight $1-w$ and append $n$ one-dimensional
environmental blocks of total weight $w$. On their sum let $u$ be flat and set
$$
 G_n=\tfrac12(I_n/n+|u\rangle\langle u|),\qquad F_n=\Pi G_n=I_n/n.
$$
Use rare source $wP\otimes G_n$ and actual reference $wQ\otimes G_n$.
Their pinched pair has zero local perturbations, while the actual Petz map
returns the rare source exactly. Direct-sum additivity gives
$$
 \Delta=(1-w)d_n,\qquad \|\rho-R\|_1=(1-w)e_n,\qquad
 \|\sigma_0^{-1/2}(\sigma-\sigma_0)\sigma_0^{-1/2}\|
 =\|nG_n-I_n\|=\frac{n-1}{2}.
 \tag{701.1}
$$
The log displacement is zero on the core and $I_B\otimes\log(nG_n)$ on
the rare part. For $g_t(x)=x^t-1-t\log x$ this gives the exact formula
$$
 \psi(t)=\frac wn\left[
   g_t\left(\frac{n+1}{2}\right)+(n-1)g_t(1/2)\right],\qquad
 a^2\le2c d_B\|P\|_\infty w.
 \tag{701.2}
$$
Take $t=n$ and $w=d_n^2e^{-n^2}$ for $n\ge2$. The expression in brackets
is at most $e^{O(n\log n)}$, so bounded $A$ gives
$A\psi(t)=o(t\Delta)$ and $a^2=o(\Delta)$. The new squared score is
$(1-w)e_n^2/d_n$, preserving the sharp core limit. All physical densities
and the reference remain faithful.

**Proposition 701.2 (Square-root control alone does not transfer entropy).**
Even under the pinched local hypotheses, $a^2=o(\Delta)$ need not imply
$\Delta'/\Delta\to1$; the ratio can diverge.

Proof. In the same construction, index the core by $m$ and take
$n=\lceil e^{m^2}\rceil$ and $w=d_m/m$ for sufficiently large $m$.
Then $a^2/\Delta=O(m^{-1})$. The two-valued spectrum of $G_n$ gives
$$
 \begin{aligned}
 \Delta'&=(1-w)d_m+wD(G_n\Vert I_n/n),\\
 D(G_n\Vert I_n/n)
 &=\frac{n+1}{2n}\log(n+1)-\log2
 \ge\tfrac12\log n-\log2.
 \end{aligned}
 \tag{701.3}
$$
Hence
$$
 \frac{\Delta'}{\Delta}
 \ge1+\frac{\tfrac12m^2-\log2}{m(1-w)}\longrightarrow\infty.
$$
This is an obstruction to loss comparison with the pinched reference.
The actual rare return is still exact. Neither construction supplies an
above-six seed.

## 702. Two tests using the log displacement

**Proposition 702.1 (Bounded upper log spectrum and weighted second moment).**
Suppose $L\le B_0I$ along a sequence, for a fixed finite $B_0\ge0$, and put
$v=\operatorname{Tr}\Theta L^2$. If $v=o(\Delta)$, then some $t\to\infty$
satisfies $A\psi(t)=o(t\Delta)$, with $A$ uniformly bounded. Thus, with
$a^2=o(\Delta)$ and the original local smallness, the sharp-score conclusion
of Theorem 700.1 holds even if the negative log spectrum diverges.

Proof. The integral Taylor remainder gives, for $x\le B_0$,
$$
 e^{tx}-1-tx=t^2x^2\int_0^1(1-s)e^{stx}\,ds
 \le\tfrac12t^2e^{tB_0}x^2,
 \qquad \psi(t)\le\tfrac12t^2e^{tB_0}v.
 \tag{702.1}
$$
For $u=v/\Delta\to0$ with $u>0$, choose
$t=1+\sqrt{\log(1/u)}/(1+B_0)$ once $u<1$. Then
$te^{tB_0}u\to0$, proving the claim. If $v=0$, faithful $\Theta$ implies
$L=0$, and $t$ may grow freely. Uniformly for product experiments, the
same proof with $u_N=N\sup_i v_i\to0$, a common upper bound $B_0$, and
bounded $A_i$ supplies the moment condition in (700.4). The independent
condition $\sup_i a_i^2=o(N^{-1})$ is still required.

**Proposition 702.2 (Necessary moment test for a strict score).** Fix $P$
and $\xi>0$. Suppose the pinched local hypotheses hold,
$\varepsilon+\delta_\tau\to0$, $\Delta\downarrow0$, and
$$
 \frac{\|\rho-R\|_1^2}{\Delta}>6+\xi,\qquad
 \frac a{\sqrt\Delta}\longrightarrow\ell<\infty.
$$
For a fixed $t>1$, if $z=\limsup A\psi(t)/\Delta<\infty$, then
$$
 \sqrt{6+\xi}\le
 \sqrt{C_P^{\rm pad}}\sqrt{\frac{t+z}{t-1}}+2\ell.
 \tag{702.2}
$$
In particular, if $\ell=0$ and $C_P^{\rm pad}<6+\xi$, then
$$
 \liminf\frac{A\psi(t)}{\Delta}
 \ge\frac{(t-1)(6+\xi)}{C_P^{\rm pad}}-t>0
 \quad\text{whenever}\quad
 t>\frac{6+\xi}{6+\xi-C_P^{\rm pad}}.
 \tag{702.3}
$$

Proof. Finite $z$ implies $b_t\to0$. Divide (700.1) by $\sqrt\Delta$
and take limsup to obtain (702.2). For (702.3), pass to a subsequence
attaining the moment quotient's liminf. If this is finite, the same
argument applies with that limit; if it is infinite the assertion is
immediate. This is a necessary test conditional on the stated local
premises, rather than an existence claim for strict-score examples.

A finite-matrix replay checked 81 noncommuting comparisons of the
corner identity and the entropy bound. The largest discrepancy in the
corner identity was $2.9\times 10^{-15}$.

## 追加锚（本行以下为增补区）

## 703. A reducing cut and the sharp retained-qubit entropy bound

Let $T=\operatorname{Tr}_E$, $P=T\rho$, and $Q=T\sigma>0$ on the
retained working space. The states are finite dimensional,
$\operatorname{supp}\rho\subseteq\operatorname{supp}\sigma$, and the
reference is faithful on its working support. Suppose $E=G\oplus B$ is
an environmental reducing cut for $\sigma$, so
$\sigma=\sigma_G\oplus\sigma_B$. The source may have arbitrary coherence
across this cut. Subscripts $G,B$ denote unnormalized diagonal blocks.
All logarithms are natural. Set
$$
 \begin{gathered}
 \Delta=D(\rho\Vert\sigma)-D(P\Vert Q),\qquad
 M=Q^{-1/2}PQ^{-1/2},\\
 \nu=\mathcal R_{\sigma,T}(P)
 =\sqrt\sigma(M\otimes I_E)\sqrt\sigma,\qquad
 p=\operatorname{Tr}\rho_B,\\
 Q_B=T\sigma_B,\qquad E_B=Q^{-1/2}Q_BQ^{-1/2},\qquad
 r=\operatorname{Tr}PE_B=\operatorname{Tr}\nu_B.
 \end{gathered}
 \tag{703.1}
$$
Thus $0\le E_B\le I$. The mass $r$ is the actual ordinary Petz return's
bad-sector mass; it need not equal $\operatorname{Tr}\sigma_B$.

The physical environment-only channel $C$ deletes cross-cut corners,
keeps $G$ identically, and replaces $B$ by one flag $|b\rangle$:
$$
 C(X)=X_G\oplus(TX_B)\otimes|b\rangle\langle b|,
 \qquad \bar E=G\oplus\mathbb C b.
 \tag{703.2}
$$
Write $\rho_C=C\rho$, $\sigma_C=C\sigma$, and
$T_C=\operatorname{Tr}_{\bar E}$. Both retained marginals are preserved.
Always recompute the ordinary Petz return and loss:
$$
 \nu_C=\mathcal R_{\sigma_C,T_C}(P)
 =\nu_G\oplus\bigl(\sqrt{Q_B}M\sqrt{Q_B}\bigr)
                  \otimes|b\rangle\langle b|,
 \qquad
 \Delta_C=D(\rho_C\Vert\sigma_C)-D(P\Vert Q).
 \tag{703.3}
$$
In general $\nu_C\ne C\nu$, although their good blocks agree and their
bad blocks both have trace $r$. The compressed reference can be
nonfaithful; its retained marginal is still $Q>0$. Relative entropy
uses the usual support convention. Physical data processing, first
through $C$ and then through $T_C$, gives
$0\le\Delta_C\le\Delta$.

**Theorem 703.1 (Sharp qubit entropy inequality).** For retained rank two,
let $q_0,q_1$ be the eigenvalues of $Q$ and put
$$
 m_Q=\frac{\sqrt{q_0q_1}(\log q_0-\log q_1)}{q_0-q_1},
 \qquad c_Q=\frac{1+m_Q}{2},
 \tag{703.4}
$$
with $m_Q=1$ at equal eigenvalues. Then $0<m_Q\le1$, and for every
$s\ge0$ and $\delta\in\{\Delta,\Delta_C\}$,
$$
 \delta+sp\ge(1-e^{-s})c_Qr.
 \tag{703.5}
$$
In particular,
$$
 r\le4(\delta+p\log2),\qquad
 p=0\ \Longrightarrow\ r\le\frac{2\delta}{1+m_Q}\le2\delta.
 \tag{703.6}
$$
Writing $a=c_Qr$, optimization over $s\ge0$ gives
$$
 \delta\ge
 \begin{cases}
  a-p+p\log(p/a),&0<p<a,\\
  a,&p=0,\\
  0,&p\ge a.
 \end{cases}
 \tag{703.7}
$$
The first expression is $D(\operatorname{Pois}(p)\Vert
\operatorname{Pois}(a))$; if $a=p=0$, the lower bound is zero.

Proof. For finite $s$, tilt the reference to the positive unnormalized
$\sigma_s=\sigma_G+e^{-s}\sigma_B$. Block logarithms give
$D(\rho\Vert\sigma_s)=D(\rho\Vert\sigma)+sp$, even with source
coherence. Data processing under the physical partial trace applies:
normalizing $\sigma_s$ adds the same scalar correction to both
entropies. With $t=1-e^{-s}$ it follows that
$$
 \Delta+sp\ge\operatorname{Tr}P[\log Q-\log(Q-tQ_B)]
 \ge t\operatorname{Tr}P\,D\log_Q(Q_B).
 \tag{703.8}
$$
The second inequality is the tangent inequality for operator-concave
$\log$. In a $Q$ eigenbasis the derivative is
$$
 D\log_Q(Q_B)=\Phi_Q(E_B),\qquad
 \Phi_Q(E)=m_QE+(1-m_Q)\operatorname{diag}_Q(E).
$$
For $E\ge0$ of size two, its principal determinant gives
$E\le2\operatorname{diag}_Q(E)$; hence $\Phi_Q(E)\ge c_QE$.
Also $m_Q=x/\sinh x\le1$, where
$x=\tfrac12|\log(q_0/q_1)|$. This proves (703.5) for $\Delta$.
Apply the identical argument to $(\rho_C,\sigma_C)$: its $Q,Q_B,p,r$
are unchanged. Taking $s=\log2$, taking $s\to\infty$ when $p=0$,
and optimizing $a(1-e^{-s})-sp$ prove the remaining assertions.

**Proposition 703.2 (Sharpness with faithful references).** The coefficient
$c_Q$ is sharp at each fixed qubit $Q$, and the universal factor two
in (703.6) cannot be improved.

Proof. In a $Q$ eigenbasis let $P=|+\rangle\langle+|$ and use two
one-dimensional environmental flags $g,b$. For sufficiently small
$\epsilon>0$, set
$$
 E_B=\epsilon P+\epsilon^2I,\qquad
 Q_B=\sqrt Q E_B\sqrt Q,\qquad Q_G=Q-Q_B,
$$
$$
 \rho=P\otimes|g\rangle\langle g|,\qquad
 \sigma=Q_G\otimes|g\rangle\langle g|
       +Q_B\otimes|b\rangle\langle b|.
 \tag{703.9}
$$
Both reference blocks are positive definite, $p=0$, and
$$
 r=\epsilon+\epsilon^2,\qquad
 \Delta=\operatorname{Tr}P(\log Q-\log Q_G),\qquad
 \lim_{\epsilon\downarrow0}\frac{\Delta}{r}
 =\operatorname{Tr}P\Phi_Q(P)=c_Q.
 \tag{703.10}
$$
For $Q_\tau=\operatorname{diag}(1-\tau,\tau)$, $m_{Q_\tau}\to0$ as
$\tau\downarrow0$. First approximate the derivative at each fixed
$\tau$, then choose a diagonal sequence of sufficiently small
$\epsilon$; it gives $r/\Delta\to2$. No uniform spectral floor is used.

## 704. Bounded aggregate good dimension preserves a strict true score

**Theorem 704.1 (Conditional reducing-cut reduction).** Put
$e=\|\rho-\nu\|_1$ and $e_C=\|\rho_C-\nu_C\|_1$. Then
$$
 e_C\ge e-2\sqrt{p(1-p)}-p-r.
 \tag{704.1}
$$
Consequently, suppose a retained-qubit sequence satisfies
$$
 \Delta\downarrow0,\qquad e^2>(6+\eta)\Delta,\qquad
 p=o(\Delta),\qquad \dim G\le k
 \tag{704.2}
$$
for fixed $\eta>0,k<\infty$. Its physically compressed experiments have
environment dimension at most $k+1$ and, eventually,
$$
 \Delta_C>0,\qquad
 \frac{e_C^2}{\Delta_C}>6+\frac\eta2.
 \tag{704.3}
$$
Here $\dim G$ is the dimension of the **aggregate** good environmental
subspace, counting the sum of all good sectors retained together.

Proof. Since $\nu$ is block diagonal, its good difference from the
source is preserved exactly. The source corner obeys
$$
 \|\Pi_G\rho\Pi_B\|_1
 \le\|\Pi_G\sqrt\rho\|_2\|\sqrt\rho\Pi_B\|_2
 =\sqrt{p(1-p)}.
$$
The two cross corners therefore cost at most $2\sqrt{p(1-p)}$, while
$\|\rho_B-\nu_B\|_1\le p+r$. This bounds $e$ by the good-block norm
plus those costs; $e_C$ is at least that good-block norm, proving
(704.1). By (703.6), $r=O(\Delta)$, so the discarded cost is
$o(\sqrt\Delta)$. Thus
$e_C^2>(6+\eta/2)\Delta\ge(6+\eta/2)\Delta_C$ eventually.
Moreover $e_C>0$; equality in relative-entropy data processing would
give $\rho_C=\mathcal R_{\sigma_C,T_C}(P)$ if $\Delta_C=0$.
This proves positivity of the compressed loss. The theorem is
conditional: it supplies neither a reducing cut nor a strict-score seed.

## 705. Two active budgets for repeated physical experiments

Write $d(X,Y)=\tfrac12\|X-Y\|_1$ for states.

**Proposition 705.1 (Common physical comparison of source and benchmark).**
Let $J$ be the environment-only channel embedding $G$ identically and
replacing the bad flag by any fixed state on $B$. Define
$$
 \alpha_N=\sqrt{1-(1-p)^{2N}},\qquad
 \beta_N=1-(1-r)^N.
$$
The same channels compare both members of the binary experiments:
$$
 \begin{aligned}
 d(C^{\otimes N}(\rho^{\otimes N}),\rho_C^{\otimes N})&=0,\\
 d(C^{\otimes N}(\nu^{\otimes N}),\nu_C^{\otimes N})&\le\beta_N,\\
 d(J^{\otimes N}(\rho_C^{\otimes N}),\rho^{\otimes N})&\le\alpha_N,\\
 d(J^{\otimes N}(\nu_C^{\otimes N}),\nu^{\otimes N})&\le\beta_N.
 \end{aligned}
 \tag{705.1}
$$
In particular $\alpha_N\le\sqrt{2Np}$ and $\beta_N\le Nr$.
The source and benchmark budgets are separately $Np$ and $Nr$;
both tending to zero suffice for simultaneous asymptotic equivalence.
Under $p=o(\Delta)$, bounded $N\Delta$ makes the source budget vanish,
but the estimate $r=O(\Delta)$ alone does not make $Nr$ vanish.

Proof. In both benchmark comparisons the all-good blocks coincide
exactly and have mass $(1-r)^N$. Each complementary block has mass
$\beta_N$, giving the half-trace-norm bound. The forward source is exact.
For the reverse source, $JC\rho\ge\rho_G$. With root fidelity
$F(X,Y)=\|\sqrt X\sqrt Y\|_1$, allowing an unnormalized second argument,
$$
 \sqrt\rho\,\rho_G\sqrt\rho
   =(\sqrt\rho\,\Pi_G\sqrt\rho)^2,
 \qquad F(\rho,\rho_G)=1-p.
$$
Monotonicity of $\operatorname{Tr}\sqrt{\cdot}$ gives
$F(\rho,JC\rho)\ge1-p$. Tensor multiplicativity and the
trace-distance–fidelity inequality give $\alpha_N$.

## 706. A Bell obstruction at the benchmark budget

**Proposition 706.1 (Collective environment-only converse).** There are
examples with $p=0$ and $\Delta=-\log(1-r)$ for which every collective
environment-only reconstruction $J_N$ satisfies
$$
 d\bigl(\nu^{\otimes N},
       (\operatorname{id}_{R^{\otimes N}}\otimes J_N)
                       (\nu_C^{\otimes N})\bigr)
 \ge\frac34[1-(1-r)^N].
 \tag{706.1}
$$

Proof. Let the retained space $R$ and bad environment $B$ both have
dimension two, let $G=\mathbb C g$, and set
$$
 P=Q=I_2/2,\qquad
 \rho=P\otimes|g\rangle\langle g|,\qquad
 \sigma=(1-r)P\otimes|g\rangle\langle g|+r\Phi_{RB},
 \tag{706.2}
$$
where $\Phi_{RB}$ is a normalized Bell projector. Then $\nu=\sigma$,
$p=0$, $\Delta=-\log(1-r)$, and
$\nu_C=P\otimes[(1-r)|g\rangle\langle g|+r|b\rangle\langle b|]$.
Any such reconstruction has form $P^{\otimes N}\otimes\omega_N$,
even when its environmental action is collective.

Measure the environmental good/bad pattern, then use three outcomes:
all good; a nonempty bad set with every bad-copy Bell test passing;
and the remainder. On the true benchmark their probabilities are
$(b,1-b,0)$, where $b=(1-r)^N$. On the reconstruction write them as
$(v,u,1-v-u)$. For a fixed nonempty bad set $S$, the conditional Bell
success probability is $4^{-|S|}$: partial tracing the Bell projectors
against the independent maximally mixed retained copies gives
$4^{-|S|}I_{B^{\otimes|S|}}$. This holds for arbitrary environmental
correlations, so $u\le(1-v)/4$. The classical overlap is at most
$$
 \min(v,b)+u\le\min(v,b)+\frac{1-v}{4}
 \le b+\frac{1-b}{4}.
$$
Trace-distance contraction under this measurement proves (706.1).

For a reference faithful on the full product space, replace the bad
state by $(1-\lambda)\Phi_{RB}+\lambda I_4/4$, $0<\lambda<1$.
The marginals, loss, and compressed experiment stay unchanged.
Telescoping bounds the $N$-copy benchmark change by $Nr\lambda$, so
the lower bound becomes
$\tfrac34[1-(1-r)^N]-Nr\lambda$. Taking $Nr\to u\in(0,\infty)$
and $\lambda\to0$ leaves a nonzero obstruction. This converse concerns
environment-only reconstruction; it makes no assertion about arbitrary
joint retained-environment operations or strict super-six seeds.

## 707. A spectrum-uniform kernel floor at arbitrary retained rank

**Theorem 707.1 (Cauchy exponential Gram floor).** For retained rank
$d=\dim\operatorname{supp}Q$, define
$$
 \Phi_Q(E)=D\log_Q(\sqrt Q E\sqrt Q),\qquad
 x_i=\log q_i,\qquad
 K_{ij}=k(x_i-x_j),\qquad k(x)=\frac{x}{2\sinh(x/2)},\quad k(0)=1.
$$
In a $Q$ eigenbasis, $\Phi_Q(E)=K\circ E$, and
$$
 K\ge\frac{\pi}{4d}\mathbf1\mathbf1^*,\qquad
 \Phi_Q(E)\ge\frac{\pi}{4d}E\quad(E\ge0).
 \tag{707.1}
$$
Consequently, for $\delta\in\{\Delta,\Delta_C\}$,
$$
 \delta+sp\ge(1-e^{-s})\frac{\pi r}{4d},\qquad
 r\le\frac{8d}{\pi}(\delta+p\log2),\qquad
 p=0\ \Longrightarrow\ r\le\frac{4d}{\pi}\delta.
 \tag{707.2}
$$
For fixed $d$, the strict-score and physical-copy conclusions of
§§704–705 follow as before. No spectral floor is required; when $d$
varies, the displayed dimensional factors must be retained. For qubits,
the sharper coefficient $c_Q$ in (703.5) remains available.

Proof. The divided-difference formula for $D\log_Q$ gives the stated
kernel. We prove its matrix lower bound in two steps.

First, in the Fourier convention $\widehat f(x)=\int_{\mathbb R}
e^{ixt}f(t)\,dt$, the densities
$$
 f(t)=\frac\pi2\operatorname{sech}^2(\pi t),\qquad
 h(t)=2\operatorname{sech}(2\pi t)
$$
have transforms $k(x)$ and $g(x)=\operatorname{sech}(x/4)$.
Indeed, substitutions $u=e^{2\pi t}$ and $v=e^{4\pi t}$ give respectively
$$
 \int_0^\infty\frac{u^{ix/(2\pi)}}{(1+u)^2}\,du,
 \qquad
 \frac1\pi\int_0^\infty
       \frac{v^{-1/2+ix/(4\pi)}}{1+v}\,dv.
$$
Euler's beta integral and the gamma reflection formula evaluate these
as $x/(2\sinh(x/2))$ and $\operatorname{sech}(x/4)$, including zero
by continuity. The exact density ratio is
$$
 \frac{f(t)}{h(t)}
 =\frac\pi4\bigl(2-\operatorname{sech}^2(\pi t)\bigr)\ge\frac\pi4.
$$
Integrating squared finite exponential sums therefore proves
$$
 K\ge\frac\pi4G,\qquad G_{ij}=g(x_i-x_j).
 \tag{707.3}
$$

Second, put $b_i=e^{x_i/2}>0$ and
$f_i(t)=\sqrt{2b_i}e^{-b_it}$ for $t>0$. Their $L^2(0,\infty)$ Gram is
$$
 \langle f_i,f_j\rangle
 =\frac{2\sqrt{b_ib_j}}{b_i+b_j}
 =\operatorname{sech}\frac{x_i-x_j}{4}=G_{ij}.
 \tag{707.4}
$$
Assume first that the $b_i$ are distinct. Define a real function $h_i$
by its Laplace transform
$$
 H_i(z)=\frac{\sqrt{2b_i}}{z+b_i}
             \prod_{j<i}\frac{z-b_j}{z+b_j}.
 \tag{707.5}
$$
Partial fractions show $h_i\in\operatorname{span}(f_1,\ldots,f_i)$.
Since $H_i(b_j)=0$ for $j<i$, $h_i$ is orthogonal to every such $f_j$.
Plancherel on the imaginary axis gives
$$
 \|h_i\|_2^2
 =\frac1{2\pi}\int_{\mathbb R}|H_i(iy)|^2\,dy
 =\frac1{2\pi}\int_{\mathbb R}\frac{2b_i}{b_i^2+y^2}\,dy=1,
$$
because each product factor has modulus one there. The $h_i$ thus
form an orthonormal basis of the exponential span.

On this finite-dimensional span define
$$
 L(f)=\int_0^\infty\frac{f(t)}{\sqrt{2\pi t}}\,dt.
$$
Direct integration gives $L(f_i)=1$. The Laplace representation of
$t^{-1/2}$ also yields
$$
 L(h_i)=\frac1{\sqrt2\,\pi}\int_0^\infty s^{-1/2}H_i(s)\,ds,
 \qquad
 |L(h_i)|\le\frac1{\sqrt2\,\pi}
       \int_0^\infty\frac{s^{-1/2}\sqrt{2b_i}}{s+b_i}\,ds=1.
 \tag{707.6}
$$
Here $|(s-b_j)/(s+b_j)|\le1$ for $s>0$; exchanging integrals is
justified by absolute integrability of each finite combination of
decaying exponentials. Cauchy–Schwarz in the $h_i$ basis now gives,
for arbitrary complex $z_i$,
$$
 \left|\sum_i z_i\right|^2
 =\left|L\left(\sum_i z_if_i\right)\right|^2
 \le d\left\|\sum_i z_if_i\right\|_2^2
 =d\,z^*Gz.
 \tag{707.7}
$$
For repeated $b_i$, combine coefficients of equal exponentials and
apply this argument with their number, at most $d$. Thus
$G\ge\mathbf1\mathbf1^*/d$. Combining with (707.3) proves the first
inequality in (707.1). The Schur product theorem applied to
$(K-\pi\mathbf1\mathbf1^*/(4d))\circ E$ proves the second.
Finally substitute this floor into the physical tilt proof (703.8)
and use $s=\log2$ or, when $p=0$, $s\to\infty$.

## 708. Faithful dimensional lower examples

**Proposition 708.1 (The reciprocal-rank order is necessary).** At every
retained rank $d$ there are faithful references and sources with $p=0$
for which $r/\Delta\to d$. Hence a spectrum-uniform bound
$r\le C_d\Delta$ cannot have $C_d=o(d)$.

Proof. Let $u_d=d^{-1/2}(1,\ldots,1)$ and $P=|u_d\rangle\langle u_d|$.
Take positive diagonal $Q$ and use exactly the two-flag construction
(703.9), now in dimension $d$, with $E_B=\epsilon P+\epsilon^2I_d$.
The reference is faithful for sufficiently small $\epsilon$, its
retained marginal is exactly $Q$, and the source marginal is exactly
$P$. At fixed $Q$,
$$
 \frac r\epsilon\longrightarrow1,\qquad
 \frac\Delta\epsilon\longrightarrow
 \operatorname{Tr}P\Phi_Q(P)
 =\frac1{d^2}\sum_{i,j}k(x_i-x_j).
 \tag{708.1}
$$
For instance choose $q_i=e^{-L(i-1)}/\sum_{j=1}^d e^{-L(j-1)}$.
As $L\to\infty$, every off-diagonal log gap diverges, so the last
quantity tends to $1/d$. Choosing $\epsilon$ sufficiently small at
each fixed $L$ gives a diagonal sequence with $r/\Delta\to d$.
The same flat-vector test shows that a universal coefficient in
$K\ge c_d\mathbf1\mathbf1^*$ cannot exceed $1/d$; (707.1) therefore
has the correct dimensional order. These are physical marginal-preserving
examples, and assert no strict super-six score.

The append uses the supplied reducing-cut proof and its Pro qubit
audit; the aggregate-dimension, supported-reference, and environment-only
qualifications are incorporated above.

## 709. Exact collective environment-only reversal in the Bell example

**Theorem 709.1 (Optimal common reverse error).** In the ideal Bell experiment
of §706, let $b_k=\binom Nk r^k(1-r)^{N-k}$ and $a=1-b_0$.
The infimum over collective environment-only decoders of their maximum
reverse half trace error on the two labels is
$$
 1-b_0-\max_{\substack{x_k\ge0\\\sum_{k=1}^N x_k=a}}
                   \sum_{k=1}^N\min(b_k,x_k/4^k).
 \tag{709.1}
$$
The optimum can reproduce the source exactly. If $4b_1\ge a$, the
error is $3a/4$.

Proof. Let $S$ be the set of bad flags and $k=|S|$. Any recovered
benchmark is a product of the retained maximally mixed state with an
environment state. If its pattern mass is $x_S$, measuring the flags
and testing all the corresponding Bell projections gives mass
$x_S/4^k$ on the pass outcome. The target puts its full pattern mass
$b_S=r^k(1-r)^{N-k}$ on pass. Thus the overlap of these measured
distributions is $\sum_S\min(b_S,x_S/4^k)$. The error is at least one
minus the maximum of this overlap. The empty pattern rewards mass
at rate one until it saturates at $b_0$. On nonempty patterns the
reward rates are at most $1/4$ until each capacity $4^k b_S$ is filled.
The total capacity outside the empty pattern is at least $4a$.
An optimum therefore allocates $b_0$ to the empty pattern and uses
the budget $a$ on nonempty patterns. At fixed count $k$, distributing
$x_k$ uniformly over patterns gives total reward $\min(b_k,x_k/4^k)$.

Measure the incoming flag word. An all-good word produces the
original all-good environment, so this decoder reproduces the source
exactly. A nonempty word produces a nonempty pattern $S$ with
probability $x_S/a$ and a maximally mixed environment qubit at each
bad position. For each pattern the two benchmark blocks commute,
and their overlap is exactly the same $\min(b_S,x_S/4^k)$. This
attains (709.1). The case $a=0$ uses the all-good identity channel.
Filling by increasing $k$ is optimal since the reward rates decrease
with $k$. If the first count has capacity at least $a$, the total
nonempty reward is $a/4$.

If $Nr\to u\in(0,\infty)$, formula (709.1) converges to the same
allocation with $b_k=e^{-u}u^k/k!$. Indeed the limiting total nonempty
capacity is $e^{3u}-e^{-u}>1-e^{-u}$, so a fixed finite number of counts
already has strictly sufficient capacity. The caps in that finite
range converge, and the ordered allocation formula is continuous.
In particular, if $4u e^{-u}\ge1-e^{-u}$, the limiting radius is
$3(1-e^{-u})/4$. Mixing each rare Bell block with a weight $\lambda$
of the maximally mixed state keeps the compressed experiment fixed.
The original benchmark changes by at most $Nr\lambda$ in half trace
norm, which also bounds the change in the optimal reverse radius.

The kernel and faithful-reference replay checked 250 matrix
comparisons and 40 qubit losses. For (709.1), 42 rational pattern
problems had equal primal and dual values.

## 追加锚（本行以下为增补区）

## 710. Coherent environmental cuts and the recomputed ordinary return

This append extends the sufficient correlated-tail test of VI §525 to
source and reference coherence across the cut. The main conclusion is
conditional on an input score at least six. All spaces are finite dimensional, logarithms are natural,
and trace norms are unhalved unless explicitly stated otherwise.

Let $\rho,\sigma$ be densities on $R\otimes E$ with
$\operatorname{supp}\rho\subseteq\operatorname{supp}\sigma$.
Restrict $R$ to $\operatorname{supp}Q$, where $Q=\operatorname{Tr}_E\sigma$,
and use support inverses throughout. Thus $Q>0$ on this retained space,
while $\rho,\sigma$ and their tail marginals may be singular.
For $E=E_h\oplus E_t$, let $\Pi$ be the corresponding environmental
pinching and write

$$
 \begin{gathered}
 \rho_0=\Pi\rho=\rho_h\oplus a\rho_t,\qquad
 \sigma_0=\Pi\sigma=\sigma_h\oplus b\sigma_t,\qquad a,b>0,\\
 P=\operatorname{Tr}_E\rho=\operatorname{Tr}_E\rho_0,\qquad
 Q=\operatorname{Tr}_E\sigma=\operatorname{Tr}_E\sigma_0,\\
 B=Q^{-1/2}PQ^{-1/2},\qquad M=\|B\|_\infty,\\
 Y=\sqrt{\sigma}(B\otimes I_E)\sqrt{\sigma},\qquad
 Y_0=\sqrt{\sigma_0}(B\otimes I_E)\sqrt{\sigma_0},\\
 \Delta=D(\rho\Vert\sigma)-D(P\Vert Q),\qquad e=\|\rho-Y\|_1.
 \end{gathered}
 \tag{710.1}
$$

The tail densities are normalized; the head traces are $1-a,1-b$ and
need not agree. Put $P_t=\operatorname{Tr}_{E_t}\rho_t$ and
$Q_t=\operatorname{Tr}_{E_t}\sigma_t$. Pinching preserves support
inclusion, so $\operatorname{supp}\rho_t\subseteq\operatorname{supp}\sigma_t$
and $\operatorname{supp}P_t\subseteq\operatorname{supp}Q_t$.
Both tail states are supported on $\operatorname{supp}Q_t\otimes E_t$.
Let $\mathcal R_t$ be the ordinary Petz channel for the tail partial
trace and reference $\sigma_t$, with a fixed-state CPTP completion
outside $\operatorname{supp}Q_t$. Define

$$
 \Delta_t=D(\rho_t\Vert\sigma_t)-D(P_t\Vert Q_t),\qquad
 q_t=\|\rho_t-\mathcal R_t(P_t)\|_1.
 \tag{710.2}
$$

No product, commutation, internal block, or tail-dimension hypothesis is
imposed. In particular the tail may be entangled.

**Lemma 710.1 (Physical erasure and the supported tail reverse).**
The environmental channel keeping $E_h$ and replacing $E_t$ by one
orthogonal flag $f$ has output dimension $\dim E_h+1$. Its joint action
$C=\operatorname{id}_R\otimes T$ gives

$$
 \begin{gathered}
 T(X)=X_{hh}\oplus\operatorname{Tr}(X_{tt})|f\rangle\langle f|,\\
 \rho_C=\rho_h\oplus aP_t,\qquad
 \sigma_C=\sigma_h\oplus bQ_t,\\
 Y_C=\sqrt{\sigma_C}(B\otimes I)\sqrt{\sigma_C}
 =\sqrt{\sigma_h}(B\otimes I_{E_h})\sqrt{\sigma_h}
       \oplus b\sqrt{Q_t}B\sqrt{Q_t},\\
 \Delta_C=D(\rho_C\Vert\sigma_C)-D(P\Vert Q),\qquad
 e_C=\|\rho_C-Y_C\|_1,\qquad 0\le\Delta_C\le\Delta .
 \end{gathered}
 \tag{710.3}
$$

Both retained marginals remain exactly $P,Q$. There is a joint CPTP
decoder $J$, identity on the head and $\mathcal R_t$ on the tail flag,
such that

$$
 J\sigma_C=\sigma_0,\qquad JY_C=Y_0,\qquad
 \|\rho_0-J\rho_C\|_1=a q_t.
 \tag{710.4}
$$

Proof. The Kraus operators of $T$ are the head projection followed by
the kept inclusion and $|f\rangle\langle v|$ for a basis $v$ of $E_t$.
Their adjoint products sum to $I_E$. This proves physicality, including
on cross-sector inputs, and (710.3); its loss inequalities follow by
two applications of DPI. The supported Petz formula gives

$$
 \mathcal R_t(\sqrt{Q_t}B\sqrt{Q_t})
       =\sqrt{\sigma_t}(B\otimes I_{E_t})\sqrt{\sigma_t}.
$$

Inside that formula $B$ is compressed to $\operatorname{supp}Q_t$;
the outer $\sqrt{\sigma_t}$ factors remove its complementary part.
This proves (710.4), including the factor $b$. In general $C(Y)\ne Y_C$:
the benchmark is recomputed from the actual compressed reference.

## 711. The true signed charge and a sufficient score certificate

On $S_0=\operatorname{supp}\sigma_0$, put

$$
 \begin{gathered}
 K=\sigma-\sigma_0,\qquad
 \kappa=\|\sigma_0^{-1/2}K\sigma_0^{-1/2}\|_\infty<1,\qquad
 \alpha=\operatorname{atanh}\kappa,\\
 u=\|\rho-\rho_0\|_1,\qquad d=D(\rho\Vert\rho_0),\qquad
 g=D(\rho\Vert\sigma)-D(\rho_0\Vert\sigma_0),\\
 g_*=\max(0,d-\alpha u),\qquad
 \beta=\min(2,2\kappa\sqrt M),\qquad
 L_*=a\Delta_t+g_*,\qquad q=a q_t+u+\beta .
 \end{gathered}
 \tag{711.1}
$$

Pinching gives $\operatorname{supp}\sigma\subseteq S_0$, and
$(1-\kappa)\sigma_0\le\sigma\le(1+\kappa)\sigma_0$ gives equality of
these supports. They are invariant under the sector projections.
All reference logarithms below are on $S_0$, with zero extensions when
needed. Also $\operatorname{supp}\rho\subseteq\operatorname{supp}\rho_0$,
so $d$ is finite even for singular source states.

**Lemma 711.1 (Dimension-independent drift and exact entropy charge).**
Under these hypotheses,

$$
 \begin{gathered}
 \|Y-Y_0\|_1\le\beta,\qquad
 g=d-\operatorname{Tr}\rho(\log\sigma-\log\sigma_0)
       \ge g_*\ge0,\qquad u\le\sqrt{2d},\\
 \delta:=\Delta-\Delta_C=g+a\Delta_t\ge L_*,
 \qquad e-e_C\le q .
 \end{gathered}
 \tag{711.2}
$$

Proof. For $A=\sqrt{\sigma}-\sqrt{\sigma_0}$ the exact Sylvester
equation is $\sqrt{\sigma}A+A\sqrt{\sigma_0}=K$. In a left eigenbasis
of $\sigma$ and a right eigenbasis of $\sigma_0$, with eigenvalues
$v,w>0$,

$$
 \|A\|_2^2
 =\sum_{v,w}\frac{|K_{vw}|^2}{(\sqrt v+\sqrt w)^2}
 \le\operatorname{Tr}(K\sigma_0^{-1}K)\le\kappa^2.
 \tag{711.3}
$$

For the last step write $K=\sqrt{\sigma_0}H\sqrt{\sigma_0}$ and use
$H^2\le\kappa^2 I$. With
$W=(Q^{-1/2}\sqrt P)\otimes I_E$, the factors $\sqrt{\sigma}W$ and
$\sqrt{\sigma_0}W$ have Hilbert--Schmidt norm one and their difference
has norm at most $\kappa\sqrt M$. Expanding their products with their
adjoints proves the bound $2\kappa\sqrt M$; the density bound gives two.
No environmental spectral floor or weighted hypothesis (695.2) is used.

Pinching entropy gives the displayed identity for $g$, and DPI under
the actual pinching gives $g\ge0$. Write $L=\log\sigma-\log\sigma_0$.
Operator Jensen and monotonicity give

$$
 \Pi L\le0,\qquad
 \log(1-\kappa)I\le L\le\log(1+\kappa)I .
$$

Hence $\operatorname{Tr}\rho_0L\le0$. Subtracting the midpoint of the
two scalar bounds in the pairing with the traceless $\rho-\rho_0$
gives $\operatorname{Tr}\rho L\le\alpha u$, proving $g\ge g_*$.
Pinsker gives the asserted bound on $u$. Direct-sum entropy then yields
$\delta=g+a\Delta_t$: the unequal-weight term $a\log(a/b)$ cancels
between the joint tail divergence and its marginal divergence, and
the same global $D(P\Vert Q)$ is subtracted throughout. Finally (710.4),
contractivity and the triangle inequality give
$e\le u+a q_t+e_C+\beta$. The difference $e-e_C$ is signed.

**Theorem 711.2 (Coherent-cut preservation of the actual score).**
For every $c>0$, the exact signed balance and its sufficient bounds are

$$
 \begin{aligned}
 (e_C^2-c\Delta_C)-(e^2-c\Delta)
 &=c\delta-(e+e_C)(e-e_C)\\
 &\ge cL_*-(e+e_C)q\ge cL_*-4q .
 \end{aligned}
 \tag{711.4}
$$

If $\Delta>0$, $S=e^2/\Delta\ge6$, and

$$
 G_6:=6(a\Delta_t+g_*)-4(aq_t+u+\min(2,2\kappa\sqrt M))\ge0,
 \tag{711.5}
$$

then $\Delta_C>0$ and the recomputed physical score satisfies

$$
 S_C=\frac{e_C^2}{\Delta_C}\ge S,\qquad
 S_C-S\ge\frac{G_6+(S-6)L_*}{\Delta_C}\ge0.
 \tag{711.6}
$$

In particular $G_6>0$ gives a strict increase of at least
$G_6/\Delta_C$.

Proof. The identity is algebraic; (711.2) and $e,e_C\le2$ give the
bounds without any assumption that $e_C\le e$. The certificate implies

$$
 q\le\frac32 L_*\le\frac32\Delta\le\frac{e^2}{4}\le\frac e2 .
$$

Thus $e_C\ge e/2>0$. Supported equality for partial trace would give
$e_C=0$ if $\Delta_C=0$, so $\Delta_C>0$. Set $c=S$ in (711.4),
use $e^2-S\Delta=0$, and divide by $\Delta_C$.

The middle bound in (711.4) can use an independently controlled
$e+e_C$ for a sharper certificate. The proof also permits replacing
$\beta$ by the exact $\|Y-Y_0\|_1$, or a smaller justified bound.
The nonnegative part in $g_*$ is essential: the physical pinching
charge is never negative.

## 712. A genuine extension, conditional on any strict-score seed

**Corollary 712.1 (Coherent neighborhoods of the conditional twins).**
For a direct-sum pair, $u=\kappa=d=g=0$ and (711.5) reduces to
VI §525's test $6a\Delta_t\ge4a q_t$. For the balanced tracial tail
of VI §522 at amplitude $999/1000$ and mass $\theta$, its rational
certificate gives $6\theta\Delta_t-4\theta q_t>\theta/8$.
Consequently

$$
 4u+8\kappa\sqrt M<\theta/8
 \tag{712.1}
$$

suffices for $G_6>0$.
Conditional on a faithful finite seed with positive loss and score
strictly above six, the compensated construction of VI §523 and
sufficiently small nonzero cross-sector perturbations of both states
give coherent inputs with that same exact retained pair $P,Q$ and a
strict increase of actual score under the $\dim E_h+1$ encoder.

Proof. Discard $g_*\ge0$ and use $\beta\le2\kappa\sqrt M$.
Choose the positive tail mass sufficiently small that the compensated
finite pair remains faithful with score above six, as in VI §523.
Hermitian cross-sector perturbations have zero retained partial trace.
Finite-dimensional continuity preserves positivity, positive loss and
strict excess, and sufficiently small perturbations satisfy (712.1).
Both perturbations may be nonzero.

Uniform localization additionally requires cuts of bounded aggregate
head dimension satisfying (711.5) for every pair in the family.

## 713. A faithful irreducible fixture with a certified score increase

**Proposition 713.1 (Both states coherent, with all scores below six).**
Let $R=\mathbb C^2$, $E_h=\mathbb C h$, $E_t=\operatorname{span}(t_0,t_1)$,
and order coordinates as
$(|0,h\rangle,|0,t_0\rangle,|0,t_1\rangle,
  |1,h\rangle,|1,t_0\rangle,|1,t_1\rangle)$.
With the Bell projector $F=|\Phi^+\rangle\langle\Phi^+|$, set

$$
 \begin{gathered}
 \theta=\tfrac14,\quad \eta=\tfrac1{100},\quad z=10^{-6},\quad t=10^{-10},
 \qquad p_h=\operatorname{diag}(\tfrac9{10},\tfrac1{10}),\quad
 q_h=\begin{pmatrix}\tfrac12&\tfrac3{10}\\
                    \tfrac3{10}&\tfrac12\end{pmatrix},\\
 \rho_t=(1-\eta)F+\eta I_4/4,\qquad
 \sigma_t=zF+(1-z)(I_4-F)/3,\\
 \rho_0=\tfrac34 p_h\oplus\theta\rho_t,\qquad
 \sigma_0=\tfrac34 q_h\oplus\theta\sigma_t,\\
 \rho=\rho_0+t(|0,h\rangle\langle1,t_0|+
                       |1,t_0\rangle\langle0,h|),\\
 \sigma=\sigma_0+t(|0,h\rangle\langle1,t_1|+
                           |1,t_1\rangle\langle0,h|).
 \end{gathered}
 \tag{713.1}
$$

These are faithful densities with a genuinely entangled tail and no
common nontrivial environmental reducing decomposition. Their exact
retained pair and likelihood are

$$
 P=\operatorname{diag}(\tfrac45,\tfrac15),\qquad
 Q=\begin{pmatrix}\tfrac12&\tfrac9{40}\\
                  \tfrac9{40}&\tfrac12\end{pmatrix},\qquad
 B=\tfrac{400}{319}I-\tfrac{180}{319}X+
                            \tfrac{12}{\sqrt{319}}Z .
 \tag{713.2}
$$

Here $X,Z$ are the usual real Pauli matrices and $[P,Q]\ne0$.
The certificate (711.5) holds with $G_6>18$, and

$$
 \Delta_t>\tfrac{68}{5},\quad
 \tfrac1{10}<\Delta_C<\tfrac7{50},\quad
 \Delta>\tfrac72,\quad
 S<\tfrac87<\tfrac{81}{56}<S_C<\tfrac52<6 .
 \tag{713.3}
$$

Proof. The minimum eigenvalues before perturbation are $1/1600$ and
$1/4000000$, respectively. Each perturbation has operator norm $t$,
so Weyl's inequality proves faithfulness. The tail partial transpose
has eigenvalue $-197/400$, proving entanglement. For irreducibility,
the retained $00$ block of $\rho$ is the diagonal environmental matrix
$\operatorname{diag}(1080,199,1)/1600$, with distinct entries.
Any matrix commuting with it is diagonal. The retained $01$ block is
$t|h\rangle\langle t_0|+(99/800)|t_0\rangle\langle t_1|$,
so commutation forces all three diagonal entries equal.
Thus even the source's environmental commutant is scalar.
Taking the partial traces gives (713.2).

Put $r=397/400$. The exact tail residual and the two losses used for
the logarithm certificate are

$$
 \begin{aligned}
 q_t&=2(r-z)=\tfrac{992499}{500000},\\
 \Delta_t&=r\log(r/z)+(1-r)\log((1-r)/(1-z)),\\
 \Delta_C&=\tfrac{27}{40}\log\tfrac9{10}
       +\tfrac3{40}\log\tfrac1{10}-\tfrac34\log\tfrac25
       -\tfrac45\log\tfrac45-\tfrac15\log\tfrac15
       +\tfrac12\log\tfrac{319}{1600}.
 \end{aligned}
 \tag{713.4}
$$

For completeness, a rational enclosure of every logarithm in (713.4)
is obtained by writing its argument $2^m y$, $1\le y\le2$.
For $w=(y-1)/(y+1)\in[0,1/3]$,

$$
 0\le\log y-2\sum_{j=0}^{71}\frac{w^{2j+1}}{2j+1}
 \le\frac{2w^{145}}{145(1-w^2)}.
 \tag{713.5}
$$

Use the same enclosure at $y=2$ for $m\log2$, reversing endpoints
for negative coefficients. Rational substitution gives
$\Delta_t>68/5$ and $1/10<\Delta_C<7/50$.
Moreover $u=2t$, $\kappa\le t/(1/4000000)=1/2500$ and
$M\le\|P\|_\infty/\lambda_{\min}(Q)=32/11<3$.
Thus $\beta<1/625$ and, using $g_*\ge0$ and $q_t<2$,

$$
 G_6>
 6\cdot\tfrac14\cdot\tfrac{68}{5}
       -4(\tfrac12+2t+\tfrac1{625})>18.
$$

Equation (711.2) gives $\Delta>7/2$, hence $S<8/7$ from $e\le2$.
To bound the actual output residual, the head and flag blocks of
$H=\rho_C-Y_C$ are $h_0I+h_xX+h_zZ$, with coefficients

$$
 \begin{aligned}
 (h_0,h_x,h_z)_h
 &=\left(\tfrac{81}{2552},-\tfrac{45}{638},
                 \tfrac3{10}-\tfrac{18}{5\sqrt{319}}\right),\\
 (h_0,h_x,h_z)_f
 &=\left(-\tfrac{81}{2552},\tfrac{45}{638},
                               -\tfrac3{2\sqrt{319}}\right).
 \end{aligned}
 \tag{713.6}
$$

Using $17.86<\sqrt{319}<17.87$, the head vector length exceeds
$3/25$ and the flag vector length exceeds $21/200$.
Each block has $|h_0|<1/20$, $|h_x|<3/40$, $|h_z|<1/10$.
The qubit identity
$\|h_0I+h_xX+h_zZ\|_1=2\max(|h_0|,\sqrt{h_x^2+h_z^2})$
therefore gives $9/20<e_C<1/2$. Together with the bounds on
$\Delta_C$, this gives $81/56<S_C<5/2$ and proves (713.3).
The direct calculation certifies the score increase below six.

The supplied replay, rerun at 90 decimal digits, gives diagnostic
values $(\Delta,e,S)\simeq(3.554455850,0.801927924,0.180924570)$
and $(\Delta_C,e_C,S_C)\simeq(0.137524340,0.461544989,1.548989634)$.
It also detects $\|C(Y)-Y_C\|_1\simeq0.0728622515$.
The inequalities in (713.3) certify the claimed score separation.

## 714. Operational lower separation and the separate copy budgets

Write $d_1(A,B)=\tfrac12\|A-B\|_1$ for densities.

**Proposition 714.1 (A positive common reverse radius despite score gain).**
For the fixture (713.1), the equal-prior binary experiments with labels
$(\rho,\sigma)$ and $(\rho_C,\sigma_C)$ have optimal error probabilities
satisfying

$$
 R_C^*-R^*\ge\gamma
 :=\frac{\theta q_t-4t}{4}
 =\frac{1240623749}{10000000000}>0 .
 \tag{714.1}
$$

Every joint CPTP decoder $D$ from the compressed system obeys

$$
 \max\{d_1(\rho,D\rho_C),d_1(\sigma,D\sigma_C)\}\ge\gamma .
 \tag{714.2}
$$

Proof. The output tail labels coincide and the head difference has
norm $3/4$, so $\|\rho_C-\sigma_C\|_1=3/4$.
Before perturbation, direct sums give
$\|\rho_0-\sigma_0\|_1=3/4+\theta q_t$.
The two perturbations change this norm by at most $4t$.
The Helstrom formula $R^*=1/2-\|\rho-\sigma\|_1/4$ proves (714.1).
Contractivity and the triangle inequality give

$$
 \|\rho-\sigma\|_1-\|\rho_C-\sigma_C\|_1
 \le\|\rho-D\rho_C\|_1+\|\sigma-D\sigma_C\|_1,
$$

which proves (714.2). The two labels in this lower bound are the source and reference.

**Proposition 714.2 (True removal and approximate joint reconstruction).**
In the setup of §§710–711, if $a\Delta_t>0$, no common joint CPTP
decoder exactly recovers $\rho,\sigma$ from $\rho_C,\sigma_C$, at any
positive tensor power. The particular decoder $J$ of (710.4) obeys

$$
 \begin{gathered}
 \|\rho-J\rho_C\|_1\le u+a q_t,\qquad
 \|\sigma-J\sigma_C\|_1\le\kappa,\qquad
 \|Y-JY_C\|_1\le\beta,\\
 \|\rho^{\otimes N}-(J\rho_C)^{\otimes N}\|_1
        \le\min(2,N(u+a q_t)),\\
 \|\sigma^{\otimes N}-(J\sigma_C)^{\otimes N}\|_1
        \le\min(2,N\kappa),\qquad
 \|Y^{\otimes N}-(JY_C)^{\otimes N}\|_1
        \le\min(2,N\beta).
 \end{gathered}
 \tag{714.3}
$$

Proof. Exact common recovery would force equality of the joint relative
entropies by two-direction DPI. Their drop is $\delta=g+a\Delta_t>0$
and is $N\delta$ at $N$ copies, a contradiction. The first and third
upper bounds follow from (710.4) and (711.2).
For the second, $K=\sqrt{\sigma_0}H\sqrt{\sigma_0}$ and Schatten
Holder give $\|K\|_1\le\kappa\operatorname{Tr}\sigma_0=\kappa$.
Tensor telescoping proves the remaining bounds.

The score certificate permits fixed positive entropy removal. The joint
map $J$ uses $R$ and the compressed environment. Section 717 gives
separate fidelity bounds for the three labels.

## 715. A sharp square-root comparison for two environmental sectors

**Lemma 715.1 (Pinched root order).** In the notation of the coherent cut,
let $R=\sqrt{\sigma_0}$, $D=\Pi\sqrt{\sigma}$, and
$\kappa=\|\sigma_0^{-1/2}(\sigma-\sigma_0)\sigma_0^{-1/2}\|_\infty$ on the
support of $\sigma_0$. For $0\le\kappa\le1$,
$$
 \sqrt{1-\kappa^2}\,R\ \le\ D\ \le\ R.
$$
At every fixed $\kappa\in(0,1)$ the lower constant is sharp over faithful
two-sector references.

Proof. Let $K=\sigma-\sigma_0$ and $G_s=\sigma_0+sI$ for $s>0$.
The matrix $A_s=G_s^{-1/2}KG_s^{-1/2}$ changes sign under conjugation by
the sector sign unitary. Averaging the two inverses gives
$$
 \Pi[(\sigma+sI)^{-1}]
   =G_s^{-1/2}(I-A_s^2)^{-1}G_s^{-1/2}.
$$
Write $S_s=\sigma_0^{1/2}G_s^{-1/2}$ and $H=\sigma_0^{-1/2}K\sigma_0^{-1/2}$
extended by zero on the kernel. Then $A_s=S_s H S_s$ and
$A_s^2\le\kappa^2 S_s^2$ by $S_s^2\le I$. The inverse exists for $s>0$
and the last display is bounded above by
$((1-\kappa^2)\sigma_0+sI)^{-1}$. It is bounded below by $G_s^{-1}$.
Substituting both inequalities into the positive square-root resolvent
integral proves the root order. For sharpness take scalar sectors of
reference masses $x,1-x$ and an off-diagonal entry
$\kappa\sqrt{x(1-x)}$. The normalized first entry of the root is
$$
 \frac{\sqrt{x}+\sqrt{(1-\kappa^2)(1-x)}}
      {\sqrt{1+2\sqrt{x(1-x)(1-\kappa^2)}}}
 \ \longrightarrow\ \sqrt{1-\kappa^2}.
$$
This follows from the positive $2\times2$ square-root formula and
gives faithful references for $0<x<1$.

## 716. Signed surplus with a matched off-diagonal residual

**Theorem 716.1 (Quadratic diagonal drift and score preservation).**
Let $Y$ and $Y_0$ be the actual ordinary returns of the same $P$ at
$\sigma$ and $\sigma_0$, respectively. Put
$\gamma=1-\sqrt{1-\kappa^2}$, $M=\|Q^{-1/2}P Q^{-1/2}\|_\infty$, and
$u_{\rm m}=\|(I-\Pi)(\rho-Y)\|_1$. Then
$$
 \|\Pi Y-Y_0\|_1\le\min(2,4\gamma\sqrt M),\qquad
 e-e_C\le a q_t+u_{\rm m}+\|\Pi Y-Y_0\|_1.
$$
These give an additional upper bound $q_*$ on $e-e_C$ in the signed
surplus inequality. For any lower bound
$L_*\in[0,\Delta-\Delta_C]$ on the actual removed loss, the condition
$6L_*\ge4q_*$ suffices for $\Delta_C>0$ and
$e_C^2/\Delta_C\ge e^2/\Delta$ if $e^2/\Delta\ge6$ and $\Delta>0$.
More generally, if $L_*<\Delta$ and $e>q_*$, then
$$
 \frac{e_C^2}{\Delta_C}\ge
       \frac{(e-q_*)^2}{\Delta-L_*}.
$$
The inequality $e>q_*$ implies $\Delta_C>0$ by the equality case of
data processing. In that case $q_*/e\le1-\sqrt{1-L_*/\Delta}$ suffices to preserve the
original score.

Proof. Decompose $\sqrt{\sigma}=D+O$ into its diagonal and
off-diagonal sectors, and put $Z=R-D$. Lemma 715.1 gives
$0\le Z\le\gamma R$, hence $\|Z\|_2\le\gamma$ by eigenvalue
monotonicity. For $W=(Q^{-1/2}P Q^{-1/2})\otimes I$,
$$
 \Pi Y=DWD+OWO,\qquad Y_0=RWR,\qquad
 \operatorname{Tr}RWR=\operatorname{Tr}\Pi Y=1.
$$
The matrix $OWO$ is positive and block diagonal. It follows that
$\|D\sqrt W\|_2\le1$ and $\|R\sqrt W\|_2=1$.
Expanding the difference of the two products bounds
$\|RWR-DWD\|_1$ by $2\|Z\sqrt W\|_2\le2\gamma\sqrt M$.
Also $\|OWO\|_1=1-\operatorname{Tr}DWD$ is at most this last bound.
This proves the diagonal estimate.

The norm of $\rho-Y$ is at most
$\|\rho_0-Y_0\|_1+u_{\rm m}+\|\Pi Y-Y_0\|_1$.
The joint flag decoder satisfies $JY_C=Y_0$ and
$\|\rho_0-J C\rho\|_1=a q_t$, so its contractivity gives the residual
comparison. For the signed test, $q_*\le3L_*/2\le e^2/4\le e/2$.
The compressed norm is positive and hence $\Delta_C>0$ by the
supported equality condition for ordinary Petz recovery. Apply the
signed surplus at the original score. The sharper displayed ratio
follows directly from $e_C\ge e-q_*$ and $\Delta_C\le\Delta-L_*$.

**Proposition 716.2 (Quadratic order and strict improvement of the test).**
For a retained qubit with $P=\operatorname{diag}(3/4,1/4)$ and $Q=I/2$,
take $\sigma_0=I/4$ on the retained and two-dimensional environment
space. Perturb the reference by the real off-diagonal entry $\kappa/4$
between $|0,g\rangle$ and $|1,b\rangle$. This preserves $Q$. On their
two-dimensional span the positive root is $(uI+vX)/2$, where
$u=(\sqrt{1+\kappa}+\sqrt{1-\kappa})/2$ and
$v=(\sqrt{1+\kappa}-\sqrt{1-\kappa})/2$.
The two pinched recovery differences are $\pm v^2/4$, with all other
entries zero. Consequently $\|\Pi Y-Y_0\|_1=\gamma/4$.
The order $\kappa^2$ is attained even with fixed faithful marginals.

For a comparison of the score tests, take $P=Q=I_2/2$, a one-dimensional
good environment, and a two-dimensional tail. Use reference blocks
of masses $1-a,a$ with normalized environment states $|g\rangle\langle g|$
and $I_{\rm tail}/2$. The pinched source has the same good block and
tail environment state $(I_{\rm tail}+tX)/2$ for $t=999/1000$.
Perturb both states by the same matrix $P\otimes K_E$, where the only
nonzero entries of $K_E$ are the real pair between $g$ and the first
tail coordinate of size $\kappa\sqrt{(1-a)a/2}$, with
$\kappa=a^{3/4}$. Their exact marginal is $P$. The source is faithful
for all sufficiently small $a$ because $\rho_0\ge(1-t)\sigma_0$ and
$-\kappa\sigma_0\le P\otimes K_E\le\kappa\sigma_0$.
Here $Y=\sigma$ and $Y_0=\sigma_0$, so $u_{\rm m}=0$ and the diagonal
drift is zero.

The pinching entropy of the source satisfies
$$
 D(\rho\Vert\rho_0)\le\log\operatorname{Tr}\rho^2\rho_0^{-1}
      =\log\bigl(1+\operatorname{Tr}K\rho_0^{-1}K\bigr)
      =O(\kappa^2),\qquad K=P\otimes K_E.
$$
The first inequality is scalar Jensen for the joint eigenbasis weights
$\lambda_i(\rho)|\langle i,j\rangle|^2$, and the last uses
$\rho_0^{-1}\le(1-t)^{-1}\sigma_0^{-1}$. The reference term in (711.5) subtracts $8\kappa$. Its positive charge
is $O(a)+O(\kappa^2)$, since $0\le g_*\le d$. Hence (711.5) fails for
small $a$. The new test has surplus at least
$a(6\Delta_t-4t)>a/8$ by the balanced tracial tail calculation in
Continuation VI, §522. The score of this physical comparison family is
at most two by Pinsker at $P=Q$. The preservation theorem retains its
separate above-six hypothesis.

## 717. Repeated source, reference and benchmark comparison

**Theorem 717.1 (One joint decoder for the actual three-state experiment).**
Keep $C,J,Y_C$ as above, and define
$$
\begin{aligned}
 r&=b\operatorname{Tr}Q_tB,&
 v_t&=b\sqrt{Q_t}B\sqrt{Q_t}/r,&
 f_b&=F(T_t R_t(v_t),v_t),\\
 d&=D(\rho\Vert\rho_0),&
 f_t&=F(\rho_t,R_t(P_t)),&
 H_N(f)&=\sqrt{1-f^{2N}}.
\end{aligned}
$$
Here $F$ is root fidelity and $T_t$ is the retained partial trace on
the tail. Define $v_t$ and $f_b$ for $r>0$ and set $r(1-f_b)=0$ for $r=0$. The forward map
$C^{\otimes N}$ gives the source and reference exactly and gives the
benchmark within half trace distance
$$
 H_N\bigl((1-M\kappa^2/2)_+\bigr)+H_N(1-r+rf_b)
$$
of the recomputed compressed benchmark. In reverse, $J^{\otimes N}$
has respective source, reference and benchmark errors bounded by
$$
 \min\{H_N(1-a),\,H_N(e^{-d/2})+H_N(1-a+af_t)\},\qquad
 H_N(\sqrt{1-\kappa^2}),\qquad
 H_N\bigl((1-M\kappa^2/2)_+\bigr).
$$
Each bound can be clipped at one.

Proof. The exact identities are $J C\sigma=\sigma_0$ and $JY_C=Y_0$.
The root order implies
$F(\sigma,\sigma_0)\ge\operatorname{Tr}D R\ge\sqrt{1-\kappa^2}$.
The common square-root purifications of $Y,Y_0$ have squared distance
at most $M\kappa^2$ by the Sylvester estimate, giving the second
fidelity lower bound. The states $CY_0,Y_C$ have an identical good block
and tail mass $r$, so their root fidelity equals $1-r+rf_b$.
The reconstructed source dominates the unnormalized good block
$\rho_h=P_h\rho P_h$. Its root fidelity with $\rho$ is therefore at
least $F(\rho,\rho_h)=1-a$, by the square
$\sqrt{\rho}\rho_h\sqrt{\rho}=(\sqrt{\rho}P_h\sqrt{\rho})^2$.
Alternatively the two source comparisons through $\rho_0$ have
fidelities at least $e^{-d/2}$ and exactly $1-a+af_t$.
Use tensor multiplicativity, the fidelity–trace inequality, and the
triangle inequality. For the forward benchmark insert $CY_0$ and use
contractivity under $C$. The weighted corner budget of Lemma 699.1
can replace $M\kappa^2$ under (699.2). For the compressed pair on the
head–flag cut, Theorem 703.1 bounds $r$ in retained rank two with
source tail mass $p=a$ and loss $\Delta_C$. In arbitrary retained rank
$d_R$, Theorem 707.1 gives $r\le(8d_R/\pi)(\Delta_C+a\log 2)$. Both
apply because the compressed reference reduces the head–flag cut.

An exact rational four-level example gives pinched drift $1/20$ at
$\kappa=3/5$. A finite replay checked 80 noncommuting root and drift
comparisons. The square-root order and score test follow analytically
from the two-sector resolvent calculation above.

## 718. Sources and verification for the coherent-cut append

Sections 710–714 assemble the physical coherent cut, its exact entropy
loss, and the rational six-dimensional fixture. They build on the
correlated unequal-weight decoder and compensated tail of Continuation
VI, §§521–525, the exact-recovery boundary of VI §§527–528, and the
relative-log and Sylvester estimates of IX §695. Sections 715–717 add
the two-sector resolvent estimate and use it for the matched residual
and three-state experiment.

The pinned Theory base was a4c448de386881d528d820b7f3c774fec2ceb82b.
The supported completion conventions use the main repository at
09fc31286a7ac791a9777f02bca7f1c99af95abd and Mathlib at
56a005855ea17e0b0958f73ec801ae140b0a1679. The six-dimensional fixture
has an exact rational certificate and a 90-digit diagnostic replay.
The two-sector replay checked 80 noncommuting root and drift
comparisons. General coefficient six and uniform bounded-output
compression remain open. The sharp constant in §715 concerns the
pinched reference root.

## 追加锚（本行以下为增补区）

## 719. Sharp reference fidelity at a two-sector cut

**Theorem 719.1 (Sharp fidelity with fixed sector mass).** In the
notation of §§710 and 715, write $\sigma_0=A\oplus B$ and let $b=\operatorname{Tr}B$ be the
reference tail mass.
Put $c=\sqrt{1-\kappa^2}$ and $\gamma=1-c$. Then the root fidelity satisfies
$$
 F(\sigma,\sigma_0)^2\ge 1-2\gamma b(1-b).
\tag{719.1}
$$
For every $0<b<1$ and $0\le\kappa\le1$, scalar sectors
attain equality. Consequently $F(\sigma,\sigma_0)\ge1-\gamma\min(b,1-b)$.
Its coefficient of $\min(b,1-b)$ is sharp at fixed $\kappa$ as this mass
tends to zero.

Proof. On the two block supports write the off-diagonal block as
$A^{1/2}H B^{1/2}$ with $\|H\|=\kappa$. Positivity gives
$\kappa\le1$, and the case $\kappa=0$ has $\sigma=\sigma_0$. Otherwise
dilate $H/\kappa$ to a unitary from the tail space plus a copy of the
head space to the head space plus a copy of the tail space. One such
unitary has block rows
$$
 \bigl[H/\kappa,\ (I-HH^*/\kappa^2)^{1/2}\bigr],
 \qquad
 \bigl[(I-H^*H/\kappa^2)^{1/2},\ -H^*/\kappa\bigr].
$$
The defect operators intertwine with $H$ by functional calculus, so
both products with its adjoint are identities. Pad $A,B$ by zeros
on the added directions. The dilation preserves the off-diagonal
block between their supports and adds no density on the padding.
After identifying the two padded spaces by that unitary, the states
become
$$
 \sigma=\sqrt{\sigma_0}\left(
    \begin{pmatrix}1&\kappa\\\kappa&1\end{pmatrix}\otimes I
    \right)\sqrt{\sigma_0}.
$$
These isometric embeddings and common changes of basis preserve
fidelity. Define $S=\sqrt{\left(\begin{smallmatrix}1&\kappa\\
\kappa&1\end{smallmatrix}\right)}$, with diagonal $u$ and off-diagonal
$v$, where $u^2=(1+c)/2$, $v^2=(1-c)/2$ and $2uv=\kappa$. The
factors $V=\sqrt{\sigma_0}(S\otimes I)$ and $V_0=\sqrt{\sigma_0}$
are purifications of the respective densities. The fidelity is
$\|V_0^*V\|_1$, by the unitary variational formula for the trace norm.
Restrict its unitaries to sector unitaries tensored with the
identity on the padded block space. This gives
$$
 F(\sigma,\sigma_0)
   \ge\|\operatorname{diag}(1-b,b)S\|_1 .
$$
For a two-by-two matrix $X$ the square of this norm is
$\operatorname{Tr}XX^*+2|\det X|$. Here it is
$(1-b)^2+b^2+2cb(1-b)$. Scalar blocks give equality, since there
is no remaining internal block space. If $b=0$ or $1$ positivity
forces zero coherence. Next take $m=\min(b,1-b)$. The difference
$1-2\gamma m(1-m)-(1-\gamma m)^2=\gamma(2-\gamma)m^2$
is nonnegative. Expansion of the attained lower bound at $m=0$
gives $1-\gamma m+O(m^2)$.

## 720. Mass-weighted comparison of the actual ordinary returns

**Theorem 720.1 (Coherent reference and return bounds with a small sector).**
Let $m=\min(b,1-b)$, $R=\sqrt{\sigma_0}$, $D=\Pi\sqrt{\sigma}$,
$Z=R-D$, and $W=(Q^{-1/2}PQ^{-1/2})\otimes I$, with $M=\|W\|$.
The actual returns $Y=\sqrt{\sigma}W\sqrt{\sigma}$ and $Y_0=RWR$ obey
$$
 \begin{aligned}
 \|\sqrt{\sigma}-R\|_2^2
    &\le \min(\kappa^2,4\gamma m),\\
 \|\Pi Y-Y_0\|_1
    &\le \min(2,4\gamma\sqrt{M\min(1,2m)}),\\
 F(Y,Y_0)
    &\ge \bigl(1-\tfrac{M}{2}\min(\kappa^2,4\gamma m)\bigr)_+ .
 \end{aligned}
\tag{720.1}
$$
For the decoder of Theorem 717.1 this gives reference error at most
$\sqrt{1-(1-2\gamma b(1-b))^N}$ on $N$ copies. In its two benchmark
bounds one can replace $M\kappa^2$ by $M\min(\kappa^2,4\gamma m)$.
The bound on diagonal drift can be used in the signed preservation
test of Theorem 716.1.

Proof. Write the off-diagonal block of $\sqrt{\sigma}$ as $L$.
The identity $(\sqrt\sigma)^2=\sigma$ gives
$R_h^2-D_h^2=LL^*$ and $R_t^2-D_t^2=L^*L$.
Let $q=\|L\|_2^2$, which is the trace of either identity.
By Lemma 715.1, $D_i\ge cR_i$, so eigenvalue monotonicity gives
$q\le\kappa^2\operatorname{Tr}R_i^2$ in each sector. Also
$$
 q=\operatorname{Tr}(R_i+D_i)Z_i
     \ge(1+c)\operatorname{Tr}R_iZ_i .
$$
It follows that
$\|\sqrt{\sigma}-R\|_2^2=2\sum_i\operatorname{Tr}R_iZ_i
\le 4\gamma m$. The bound $\kappa^2$ is (711.3), which holds
also at $\kappa=1$ by the same Sylvester computation with
nonnegative left eigenvalues and supported positive right
eigenvalues. Since $0\le Z\le\gamma R$,
$\operatorname{Tr}Z^2\le\gamma\operatorname{Tr}RZ
\le2\gamma^2m$. The diagonal-return comparison from Theorem 716.1
bounds it by $4\|Z\sqrt W\|_2$. For the last line use the common
purifications $\sqrt{\sigma}\sqrt W,R\sqrt W$ and the first line.
Replace the one-copy fidelity lower bounds in Theorem 717.1 and
use tensor multiplicativity.

## 721. Vanishing recovered mass with nonvanishing collective error

**Proposition 721.1 (A coherent two-qubit comparison at the critical loss).**
Let $x=|0,h\rangle$, $y=|1,t\rangle$, $z=|0,t\rangle$ and
$w=|1,h\rangle$. Take $\rho=|x\rangle\langle x|$. On $x,y$ let
the reference be $\epsilon\left(\begin{smallmatrix}1&\kappa\\
\kappa&1\end{smallmatrix}\right)$ and on $z,w$ give it respective
weights $\epsilon d$ and $1-(2+d)\epsilon$. Assume
$0<\kappa<1$, $d\ge0$, and $0<\epsilon<1/(2+d)$.
Use the physical environmental erasure of the $h,t$ coherence,
keeping the $h$ sector and replacing the one-dimensional $t$
sector by the flag. Up to that identification it is the
pinching $C=\Pi$. With the same $u,v,c$ as in Theorem 719.1,
the losses and ordinary returns are
$$
 \begin{gathered}
 \Delta=\log(1+d)-\log c,\qquad \Delta_C=\log(1+d),\qquad
 r=\frac d{1+d},\\
 Y=(1-r)|u x+v y\rangle\langle u x+v y|+r|z\rangle\langle z|,
 \qquad
 Y_C=Y_0=(1-r)|x\rangle\langle x|+r|z\rangle\langle z| .
 \end{gathered}
\tag{721.1}
$$
In particular a bound on the coherent benchmark drift that vanishes
at $r=0$ for fixed positive $\kappa$ fails. The reference is faithful
for $d>0$.

Let $\kappa\to0$, $d=o(\kappa^2)$, $\epsilon\to0$, and choose positive
integers $N$ with $N\Delta\to\lambda\in(0,\infty)$. Then $Nr\to0$ and
both the retained reference eigenvalue $Q_{00}$ and the reference
tail mass tend to zero. In the three-label experiment
$(\rho,\sigma,Y)$ versus $(C\rho,C\sigma,Y_C)$, the optimum reverse
half-trace error over all common joint channels on $N$ copies
converges to
$$
 \tfrac12\sqrt{1-e^{-\lambda/2}} .
\tag{721.2}
$$
For the specified physical forward encoder $C^{\otimes N}$ the
benchmark error tends to $1-e^{-\lambda/2}$. In this family the
ordinary score tends to two.

Proof. The retained marginals are $P=|0\rangle\langle0|$ and
$Q=\operatorname{diag}(\epsilon(1+d),1-\epsilon(1+d))$.
On $x,y$ the reference square root is $\sqrt{\epsilon}S$.
Applying the likelihood weight $1/[\epsilon(1+d)]$ on the $0$
retained coordinate gives (721.1). The $x$ diagonal of the
reference logarithm is $\log\epsilon+\log c$. Direct
evaluation gives both losses. The tail reference mass is
$\epsilon(1+d)$. This proves the stated marginal degeneration.

Write $D_N(A,B)=\tfrac12\|A^{\otimes N}-B^{\otimes N}\|_1$.
The source and compressed benchmark have distance
$D_N(C\rho,Y_C)=1-(1-r)^N\le Nr$. The true pure component
$|ux+vy\rangle\langle ux+vy|$ and $\rho$ have distance
$\sqrt{1-(1-v^2)^N}$. Replacing this pure component by the mixture
$Y$ costs at most $Nr$, by the tensor triangle bound. Under the
specified scaling $v^2/\Delta\to1/2$ and $Nr\to0$.
Contractivity and the triangle inequality therefore give a lower
bound on the optimal reverse error
$(D_N(\rho,Y)-D_N(C\rho,Y_C))/2$, tending to (721.2).

For the upper bound measure the all-$x$ projector on the compressed
copies. On this event prepare the midpoint of $\rho^{\otimes N}$
and $Y^{\otimes N}$, and on the complement prepare
$\sigma^{\otimes N}$. This is one channel for all three labels.
Its source error is $D_N(\rho,Y)/2$. The benchmark error is at
most this plus $Nr$ and the reference error is at most
$\epsilon^N$. The upper limit agrees with the lower one. For the
forward error, $C Y$ has a $y$ component of mass $(1-r)v^2$.
Both $CY$ and $Y_C$ are diagonal. Their tensor experiments differ
from the case $r=0$ by a total error at most $2Nr$. In that case
the event of any $y$ gives the exact error $1-(1-v^2)^N$.
Finally $|\tfrac12\|\rho-Y\|_1-v|\le r$, so the score tends to
$4v^2/\Delta\to2$.

## 722. Source and limits of the coherent mass comparison

The sharp fidelity estimate uses the unitary dilation of a supported
off-diagonal contraction and the trace norm of its two-sector
purification. Sections 720–721 apply the same physical cut and actual
ordinary return as §§710–717. The collective example allows $r=0$
or strictly positive $r=o(\Delta)$ while retaining the positive
limit (721.2). The strict above-six problem still asks for a
dimension-uniform construction in that score class.

## 追加锚（本行以下为增补区）

## 723. Centered likelihood and the actual weighted square-root corners

**Theorem 723.1 (Residual and fidelity controlled by a coherent head corner).**
Use the physical cut of §710. Set
$$
 \sqrt{\sigma}=\begin{pmatrix}A&L\\L^*&D\end{pmatrix},\qquad
 R_h=\sqrt{A^2+LL^*},\quad R_t=\sqrt{D^2+L^*L},\quad
 Z_h=R_h-A,\quad Z_t=R_t-D .
$$
Write $W_i=(Q^{-1/2}PQ^{-1/2})\otimes I_i$,
$a=\operatorname{Tr}\rho_{tt}$, $r=\operatorname{Tr}W_t\sigma_{tt}$,
$x_h=\operatorname{Tr}W_hLL^*$, $x_t=\operatorname{Tr}W_t L^*L$,
$z_h=\|Z_h\sqrt{W_h}\|_2$ and
$c_h=\sqrt{1-r}+\sqrt{1-r-x_h}$. For the recomputed benchmark,
$$
 \begin{aligned}
 \|CY-Y_C\|_1&\le 2r+x_h+c_h z_h,\\
 F(CY,Y_C)&\ge (1-r-(x_h+z_h^2)/2)_+,\\
 e-e_C&\le u_{\rm m}+2\min(a,r)+x_h+c_h z_h .
 \end{aligned}
\tag{723.1}
$$
Here $u_{\rm m}=\|(I-\Pi)(\rho-Y)\|_1$ as in §716.
These inequalities hold for arbitrary finite retained rank.

Proof. The head and tail of $\Pi Y$ are
$AW_hA+LW_tL^*$ and $DW_tD+L^*W_h L$. Their traces are
$1-r-x_h+x_t$ and $r+x_h-x_t$. The head difference from $Y_C$
has norm at most $c_h z_h+x_t$, using the product difference
bound and $\operatorname{Tr}AW_hA=1-r-x_h$. The compressed tail
difference has norm at most $2r+x_h-x_t$. Adding gives the first
line. Row factors $[A\sqrt{W_h},L\sqrt{W_t}]$ and
$[R_h\sqrt{W_h},0]$ purify the heads. Their real overlap is
$1-r-(x_h+z_h^2)/2$, proving the second line. For the third,
bound the tail norm of $\Pi(\rho-Y)$ by $a+r+x_h-x_t$,
whereas the tail norm of $C\rho-Y_C$ is at least $|a-r|$.
The identity $a+r-|a-r|=2\min(a,r)$ gives the result.

**Corollary 723.2 (Centered likelihood preserves the scalar cancellation).**
For real $s$, write $V_i=|Q^{-1/2}PQ^{-1/2}-sI|\otimes I_i$.
Replace $W_i$ by $V_i$ above to define $x_h(s),x_t(s),z_i(s)$.
Put $m_i(s)=\operatorname{Tr}V_i\sigma_{ii}$,
$c_i(s)=\sqrt{m_i(s)}+\sqrt{m_i(s)-x_i(s)}$ and
$$
 \Phi(s)=c_h(s)z_h(s)+c_t(s)z_t(s)+x_h(s)+x_t(s).
$$
Then
$$
 \|\Pi Y-Y_0\|_1\le \inf_s\Phi(s),\qquad
 \|CY-Y_C\|_1\le\inf_s [2m_t(s)+x_h(s)+c_h(s)z_h(s)].
\tag{723.2}
$$
The quantity
$$
 q=u_{\rm m}+\min\{2\min(a,r)+x_h+c_hz_h,\
           \min(aq_t,2\min(a,r))+\inf_s\Phi(s)\}
\tag{723.3}
$$
bounds $e-e_C$, where $aq_t$ is the joint tail-decoder
charge of §710. Thus (723.3) can be used in Theorem 716.1.
In particular on a physical strict-score sequence with
$e^2>(6+\eta)\Delta$, $\Delta\to0$, and uniformly bounded
retained head dimension in the environment, $q=o(\sqrt\Delta)$
gives $e_C^2/\Delta_C>6+\eta/2$ eventually.

Proof. The scalar parts cancel in (723.2) because
$\Pi(\sqrt\sigma)^2=\sigma_0$ and $C\sigma=\sigma_C$.
Apply the product estimates with the sign contraction of
the centered likelihood between the two $V_i^{1/2}$
factors. In particular a signed corner has norm at most
the trace of the corresponding corner with the identity
in place of the sign. The head contribution $x_t(s)$
cancels that term in the tail bound, just as in (723.1).
For (723.3), compare first with $Y_0$ and then use either
the joint decoder or the reducing-cut trace estimate
$2\min(a,r)$. The resulting bound combines with (723.1).
The score assertion uses $\Delta_C\le\Delta$ and supported
equality at $\Delta_C=0$, which would imply $e_C=0$.
The variables can be evaluated by the Sylvester equations
$AL+LD=(\sigma-\sigma_0)_{ht}$,
$R_hZ_h+Z_hA=LL^*$ and $R_tZ_t+Z_tD=L^*L$.
These are solved before applying the likelihood weights.

## 724. A physical leading loss scale despite zero matched corner

**Proposition 724.1 (Exact separation from a vanishing matched residual).**
Take a retained qubit and one-dimensional head and tail
environment sectors, and put
$$
 \sigma=I_4/4+(3/20)(|0h\rangle\langle1t|+|1t\rangle\langle0h|),
 \qquad \rho=\sigma+(\varepsilon/4)Z\otimes I_E
$$
with $0<|\varepsilon|<4/5$. Both densities are faithful.
The marginal pair is $P=(I+\varepsilon Z)/2$, $Q=I/2$.
The cut gives $C\rho=Y_C=Y_0$, $\Delta_C=0$, and $u_{\rm m}=0$,
yet $\|CY-Y_C\|_1=e=|\varepsilon|/10$.
With $f(x)=(1+x)\log(1+x)+(1-x)\log(1-x)$,
$$
 \Delta=\tfrac14[f(\sqrt{9/25+\varepsilon^2})-f(3/5)-f(\varepsilon)],
 \qquad
 \lim_{\varepsilon\to0}\Delta/\varepsilon^2=(5\log 2-3)/12 .
\tag{724.1}
$$
Diluting this pair with a new head flag of mass $1-w$ and
product pair $P,Q$ gives $r=w/2$ and
$$
 \lim_{\varepsilon\to0}
 \frac{\|CY-Y_C\|_1^2}{r\Delta}=\frac{6}{25(5\log 2-3)}>0 .
\tag{724.2}
$$

Proof. On the active span $(|0h\rangle,|1t\rangle)$, the
reference root is $(3I+X)/(2\sqrt{10})$. The actual ordinary
return has the same off-diagonal $3/20$ there and diagonal
entries $(1\pm4\varepsilon/5)/4$. On the other two coordinates
it agrees with the source. The pinched reference is $I_4/4$,
so the recomputed benchmark matches the pinched source.
The linear perturbation pairs to zero with $\log\sigma$.
The two active eigenvalues are
$(1\pm\sqrt{9/25+\varepsilon^2})/4$. This proves (724.1) by
subtracting the full marginal divergence $f(\varepsilon)/2$.
Expanding $f(x)=\sum_{n\ge1}x^{2n}/(n(2n-1))$ shows that
the quadratic term is a lower bound on the loss over the physical
interval. The score thus lies below $13/50$. With the extra
head flag, both retained marginals stay fixed, the loss and
unhalved drift are multiplied by $w$, and the flag does not
alter $u_{\rm m}=0$. This gives (724.2).

## 725. Decoder authority on a coherent rare-tail experiment

**Proposition 725.1 (Environment-only and joint reverse errors separate).**
Let $P=Q=I_2/2$, let the tail have dimension two, and let
$\tau=(9/10)|\Phi^+\rangle\langle\Phi^+|+I_4/40$.
Use source $\rho=P\otimes|h\rangle\langle h|$ and reference
$$
 \sigma_0=(1-w)P\otimes|h\rangle\langle h|+w\tau,\qquad
 \sigma=\sigma_0+(w/10)(|0h\rangle\langle1t_0|+\mathrm{h.c.}),
 \qquad 0<w\le1/4 .
$$
The reference stays faithful. Both actual marginals are $P$,
$Y=\sigma$ and $Y_C=C\sigma$. The loss satisfies $\Delta/w\to1$.
At $Nw\to u>0$, any collective environment-only decoder has
benchmark half trace error at least
$(27/40)(1-e^{-u})$ in the limit. A common joint decoder has
vanishing error for the source, reference and benchmark.

Proof. Only the block on $(|0h\rangle,|1t_0\rangle)$ changes.
Its diagonal entries are $a=(1-w)/2$, $d=w/40$ and its corner
is $k=w/10$. Its determinant $ad-k^2$ is positive, and
$|1t_0\rangle$ is a tail eigenvector orthogonal to the Bell
line. The two eigenvalues satisfy
$\lambda_-\ge d-k^2/(a-d)\ge w/60$ and $\lambda_+\le3/5$.
The head overlap with the smaller eigenvalue is at most
$k^2/(a-d)^2\le9w^2/100$. Since $\lambda_+\ge a$, the extra
head-log contribution to loss is at most
$(9w^2/200)\log(36/w)$. The lower bound $-\log(1-w)$
follows from data processing under the pinching. This proves
the asserted loss scale.

The output of every environment-only decoder on $Y_C^{\otimes N}$
is $P^{\otimes N}\otimes\omega_N$. Test the environmental
pattern and on its first tail coordinate test the Bell
projector. On the all-head pattern assign acceptance payoff
$1/4$. The acceptance is $1/4$ for every such reconstructed
state, and equals $1/4+(27/40)[1-(1-w)^N]$ on $\sigma^{\otimes N}$.
This bounds the half trace distance below. A joint decoder
keeps the head and prepares $\tau$ on the tail flag. It returns
the source exactly and returns $\sigma_0$ from both other
compressed labels. The two-by-two fidelity formula for the
changed block gives $F(\sigma,\sigma_0)\ge1-2k^2/(a+d)
\ge1-4w^2/75$. By tensor multiplicativity its simultaneous
reverse error is at most $\sqrt{8Nw^2/75}$, tending to zero.

## 726. Source and proof scope

Sections 723–725 use the physical cut and recomputed benchmark
of §710, the signed preservation test of §716, and the
Bell-sector environment-only comparison of §706. The worker's
replay checks the exact finite matrix identities, positivity
minors and loss enclosures. The conditional strict-score conclusion
still requires verified cuts for that class. The two separating
families above have scores strictly below six.

## 追加锚（本行以下为增补区）

## 727. Spectral escape for the rank-two output bound

Let $\Phi$ be any finite-dimensional CPTP map, $\rho,\sigma$ supported
densities, $P=\Phi(\rho)$, $Q=\Phi(\sigma)$, and
$\Delta=D(\rho\Vert\sigma)-D(P\Vert Q)$. Write $e$ for the full trace
distance of $\rho$ from its actual ordinary Petz return. Put
$K_0=2+1/\sqrt2$ and $C_0=4K_0=8+2\sqrt2$.

**Theorem 727.1 (Explicit dependence on both retained spectra).**
If $P,Q$ both have rank two, let
$$
 k(t)=\frac{t/2}{\sinh(t/2)},\qquad
 x=k(\log(p_0/p_1)),\quad y=k(\log(q_0/q_1)),\quad c=\max(x,y),
$$
where $k(0)=1$ and $p_i,q_i$ are the actual eigenvalues. Then
$e^2\le4K\Delta$, where
$$
 K=\min\{K_0,(3+c)/(1+c),K_0-3(x+y)/4\}
     \quad\text{if }c\le1/5.
\tag{727.1}
$$
For $c>1/5$ omit the last term. In particular if $c\ge\epsilon$
for $0<\epsilon\le1/5$, the coefficient of $\Delta$ is at most
$\max(C_0-3\epsilon,32/3)<C_0$. If either marginal has condition
number at most four, it is at most $140/17$.

To prove this, choose a Stinespring isometry and use the actual
dilated densities $A,B$ on the retained space and environment.
Let $S=\sqrt A$ and $T=\sqrt B(Q^{-1/2}\sqrt P\otimes I)$, both
Hilbert–Schmidt unit vectors. The ordinary return is $TT^*$ in
the isometric coordinates. In the eigenbases of $P,Q$ write
$X,Y$ for the respective roots and $U$ for the change from the
$P$ basis to the $Q$ basis. The supported physical integral
in Continuation I, Theorem 90.1, bounds the energy of
$$
 F(t)=q^{-it}Up^{it}X-Yq^{-1/2-it}Up^{1/2+it}
$$
by $\Delta$ for weight $w(t)=\pi/(\cosh(2\pi t)+1)$. Its
Fourier transform is $k$, and $\|F(0)\|_2=\|S-T\|_2$.
Here $p,q$ are the diagonal retained matrices, lifted by $I$
on the environment. We bound $\|F(0)\|_2^2$ by $K$ times
the physical energy.

## 728. Centered opposite blocks and a close-pair estimate

**Lemma 728.1 (Improved centered coefficient).** Put $d=1/\sqrt2$.
Suppose $0\le x,y\le1/5$, $0\le z\le1$, $1/2\le\theta\le1$,
$\theta(1-z/2)\le d$ and $(x-y)^2\le(7/25)(1-z)$.
With $\lambda=1+d-3(x+y)/4$, for $u,v\ge0$ and
$|r|\le\theta uv$ one has
$$
 (1-x)^2u^2+(1-y)^2v^2+2(1-x)(1-y)r
 \le\lambda[(1-x^2)u^2+(1-y^2)v^2+2(z-xy)r].
\tag{728.1}
$$

Proof. Write $s=x+y$, $d'=\lambda-1$, and denote the two
square coefficients of the difference by
$a=d'+2x-(2+d')x^2$, $b=d'+2y-(2+d')y^2$.
Its mixed coefficient is
$h=\lambda z-1+s-(2+d')xy$. We have
$a\ge d'+7x/5$, $b\ge d'+7y/5$ and
$\sqrt{ab}\ge d'+s/2=d-s/4$, by expanding the products
and using $d'>2/5$, $s\le2/5$. Also $xy\le s/10$.
If $h\le0$, then $-h\le1-z/2-7s/10$ and
$\theta|h|\le d-7s/20\le\sqrt{ab}$.
If $h\ge0$, let $h_1$ be its value at $z=1$. The identity
$ab-h_1^2=-\lambda^2(x-y)^2$ and
$h_1+h\ge d'\ge7\lambda/25$ give $ab\ge h^2$.
Completing the square proves the inequality.

For the physical application, let $i',j'$ be the opposite indices.
In block $(i,j)$ remove the global phase $\exp(it\log(p_j/q_i))$.
The remaining terms are $C_{ij}+e^{it\alpha}A_{ij}
+e^{it\beta}B_{ij}$, where
$$
 \begin{aligned}
 C_{ij}&=U_{ij}(X_{jj}-\sqrt{p_j/q_i}Y_{ii}),\\
 A_{ij}&=U_{i,j'}X_{j',j},
 &B_{ij}&=-\sqrt{p_j/q_{i'}}U_{i',j}Y_{i,i'},\\
 \alpha&=\log(p_{j'}/p_j),&\beta&=\log(q_i/q_{i'}).
 \end{aligned}
$$
The constant mean is $C_{ij}+xA_{ij}+yB_{ij}$. For a pair of
opposite blocks the centered energy is the bracket in
(728.1) with $z=k(\alpha-\beta)$, where $u^2,v^2$ are the summed
squared norms of $A,B$ and $r$ their summed real inner product.
Hermiticity and opposite unitary moduli give
$\theta=(h_0+h_1)/\sqrt{2(h_0^2+h_1^2)}$ with
$h_0=\sqrt{p_j/q_{i'}}$, $h_1=\sqrt{p_{j'}/q_i}$.
The logistic pairing inequalities apply to these physical weights.
Indeed $4h_0h_1/(h_0+h_1)^2=\operatorname{sech}^2((\alpha-\beta)/4)
\le z$ gives the first condition on $\theta$. For the other use
$-k(t)/2\le k'(t)\le0$ on the positive half-line and
$t^2\le(24+t^2)(1-k(t))$. When $x,y\le1/5$ this gives
$|x-y|\le\min(|\alpha-\beta|/10,1/5)$.
Separating $|\alpha-\beta|\le2$ and $|\alpha-\beta|>2$
gives the asserted bound by $7(1-z)/25$.
Restoring the means by
$\lambda\|M+N\|^2\le(1+\lambda)(\lambda\|M\|^2+\|N\|^2)$
gives the last endpoint coefficient in (727.1).

For the other coefficient, the exact logistic Gram is the entrywise
modulus square of a correlation Gram. For a block's three frequencies
take unit vectors $z_0,z_1,z_2$ for the latter Gram, so the energy
is the squared Hilbert–Schmidt norm of a sum of their rank-one
projectors with the three coefficients. If one of the two logistic
correlations with $z_0$ is at least $c$, choose a unit vector
$u$ orthogonal to $z_1,z_2$ and put
$v=u-z_0\langle z_0,u\rangle$, $t=\|v\|^2$. Then $t\ge c$.
The matrix $W=(uv^*+vu^*)/2$ has zero pairing with all three
projectors, trace $t$, and squared norm $(t+t^2)/2$.
Thus $I-2W/(1+t)$ pairs to one with each and has squared
norm $(3+t)/(1+t)\le(3+c)/(1+c)$ in the three-dimensional
Gram space. Cauchy–Schwarz and summation give this endpoint
coefficient, including coincident frequencies. The known
uniform coefficient is $K_0$. Finally the full trace norm
is at most $2\|S-T\|_2$. This proves (727.1) and its first
consequence. For the second use $k(\log4)=4\log2/3>8/9$.

## 729. Finite loss and necessary degeneracy

**Theorem 729.1 (Finite-loss curvature and spectral escape).**
For every rank-at-most-two output datum, if its endpoint bound is
$\|S-T\|_2^2\le K\Delta$ and $u=\min(K\Delta,2)$, then
$$ e^2\le u(4-u). $$
In particular any strict score $e^2>(6+\eta)\Delta$ with $\Delta>0$
requires $\Delta<(C_0-6-\eta)/K_0^2$. Along every sequence whose
scores approach $C_0$, both smaller marginal eigenvalues and
the loss tend to zero.

Proof. With $a=\|S-T\|_2^2$, the exact symmetric product
identity for $SS^*-TT^*$ and $\|S+T\|_2^2=4-a$ give
$e^2\le a(4-a)$ by Schatten Hölder. This quadratic is increasing
up to $a=2$, and for larger endpoint budgets the unit-state
bound is four. If $K_0\Delta\ge2$ this bounds the score by
$2K_0<6$. Otherwise the score is at most $C_0-K_0^2\Delta$.
The supported rank-one endpoint coefficient is at most two,
so on any sequence approaching $C_0$ both ranks are eventually
two. By Theorem 727.1 a score above $32/3$ forces $c<1/5$ and
$x+y\le(C_0-e^2/\Delta)/3$. A logistic correlation tends to zero
only as its absolute frequency tends to infinity. The loss
tends to zero by the finite-loss bound.

## 730. Source and scope

The supported integral and exact physical coordinates are those
of Continuation I, Theorem 90.1, and the retained-qubit pairing
and logistic evaluation in the main library. The new conclusions
restrict high-score data and sequences approaching the established
universal bound. The exact coefficient-six question remains open.
The finite replay checks the centered polynomial identities and
a physical Gram fixture.

## 追加锚（本行以下为增补区）

## 731. The coherence budget of a physical positive root

Keep the supported arbitrary-channel setting of §727, with both retained marginals of rank two. Write $p_0=1-p$, $q_0=1-q$ for their larger eigenvalues, and let $X,Y$ be the actual dilated positive roots in their respective retained eigenbases. Set $s_A=\|X_{01}\|_2^2$, $s_B=\|Y_{01}\|_2^2$ and
$$
a=\frac{s_A}{p_0p},\qquad b=\frac{s_B}{q_0q}.
$$

**Lemma 731.1 (Sharp positive-root bound).** The coherence fractions satisfy $0\le a,b\le1$. Either upper bound is attained with arbitrary source rank on the corresponding root.

For a positive root $\left(\begin{smallmatrix}D&Z\\Z^*&E\end{smallmatrix}\right)$, block positivity gives $Z=D^{1/2}KE^{1/2}$ with $\|K\|_{\rm op}\le1$, including singular diagonal blocks by restriction to their supports. Schatten Hölder gives $s:=\|Z\|_2^2\le\sqrt{\operatorname{Tr}D^2\operatorname{Tr}E^2}$. For retained marginal $\operatorname{diag}(p_0,p)$ this is $s^2\le(p_0-s)(p-s)$ after squaring. Since $p_0+p=1$, cancellation yields $s\le p_0p$. The rank-one projection on $\sqrt{p_0}|00\rangle+\sqrt p|11\rangle$ gives equality. Tensoring with a common auxiliary state leaves the squared block norm unchanged and realizes arbitrary rank. The argument for the other marginal is identical. These norms are invariant under phase choices and isometric enlargement of the environment. At a repeated retained eigenvalue the estimate holds for every choice of resolving eigenlines. $\square$

## 732. A finite estimate with physical opposite-block norm ratios

**Theorem 732.1 (Coherence-dependent endpoint bound).** Use the logistic Fourier kernel $k$ of §727 and put $L_p=\log(p_0/p)$, $L_q=\log(q_0/q)$, $x=k(L_p)$, $y=k(L_q)$. Suppose $x,y\le1/5$. For the pairs of opposite blocks $(00,11)$ and $(01,10)$, indexed by $+$ and $-$, set
$$
\begin{aligned}
z_\pm&=k(L_p\pm L_q),&
H_+&=p_0/q+p/q_0,& H_-&=p/q+p_0/q_0,\\
\theta_+&=\frac{\sqrt{p_0/q}+\sqrt{p/q_0}}{\sqrt{2H_+}},&
\theta_-&=\frac{\sqrt{p/q}+\sqrt{p_0/q_0}}{\sqrt{2H_-}},&
\kappa_\nu&=\frac{2\sqrt{2s_AH_\nu s_B}}{2s_A+H_\nu s_B}.
\end{aligned}
$$
Use $\kappa_\nu=0$ if its denominator is zero. Define
$$
\chi_\nu=\frac{1+\theta_\nu\kappa_\nu}{1+z_\nu\theta_\nu\kappa_\nu},\qquad
\eta_\nu=\frac{(x+y)^2}{2(1+z_\nu)}+\frac{(x-y)^2}{2(1-z_\nu)},
$$
with $\eta_\nu=x^2$ at $z_\nu=1$, where $x=y$. Then $0\le\eta_\nu\le15\max(x,y)^2<1$ and the actual error satisfies
$$
e^2\le 4\min(K_{\rm phys},K)\Delta,\qquad
K_{\rm phys}=1+\max_{\nu\in\{+,-\}}
\frac{(\sqrt{\chi_\nu}+\sqrt{\eta_\nu})^2}{1-\eta_\nu},
$$
where $K$ is the bound in (727.1).

In the physical coordinates of §728 concatenate the two opposite $A$ blocks into $v_A$ and the two opposite $B$ blocks into $v_B$. If the common unitary modulus of the off-diagonal terms is $m$, then $u^2=\|v_A\|_2^2=2m^2s_A$ and $v^2=\|v_B\|_2^2=m^2H_\nu s_B$. The opposite-block estimate of §728 gives $|r|\le\theta_\nu uv$ for $r=\Re\langle v_A,v_B\rangle$. Put $E_0=u^2+v^2+2z_\nu r$. The quotient $(1+\omega)/(1+z_\nu\omega)$ is increasing in $\omega$ on its domain and $2r/(u^2+v^2)\le\theta_\nu\kappa_\nu$. The undivided inequality therefore gives $\|v_A+v_B\|_2^2\le\chi_\nu E_0$, also for zero energy.

Put $L=xv_A+yv_B$. The identity
$$
E_0=\tfrac{1+z_\nu}{2}\|v_A+v_B\|_2^2+\tfrac{1-z_\nu}{2}\|v_A-v_B\|_2^2
$$
and weighted Cauchy–Schwarz give $\|L\|_2^2\le\eta_\nu E_0$, including $z_\nu=1$ where $L=x(v_A+v_B)$. To bound $\eta_\nu$, write $s$ for the gap between the two nonconstant frequencies and $c=\max(x,y)$. The logistic estimate $s^2\le(24+s^2)(1-k(s))$ gives $(x-y)^2/(1-z_\nu)\le25c^2$ when $|s|>1$. For $|s|\le1$ the nonconstant frequencies have the same sign because each has modulus greater than $\log 4>1$. The derivative bound $|k'|\le k/2$ on the interval between their moduli gives $(x-y)^2/(1-z_\nu)\le25c^2/4$ when $s\ne0$. The other summand in $\eta_\nu$ is at most $2c^2$.

The constant mean of the pair is $M=v_C+L$ and the centered energy is $E_0-\|L\|_2^2$. The centered endpoint is $v_A+v_B-L$, of norm at most $(\sqrt{\chi_\nu}+\sqrt{\eta_\nu})\sqrt{E_0}$. Combining the two endpoint terms by weighted Cauchy–Schwarz gives the factor $1+(\sqrt{\chi_\nu}+\sqrt{\eta_\nu})^2/(1-\eta_\nu)$ against the full pair energy. Sum over both pairs and use the supported physical energy estimate and trace comparison of §727. $\square$

## 733. Necessary collapse of physical coherence

**Theorem 733.1 (A further restriction on extremizing sequences).** For any sequence with $p,q\to0$, positive losses, and $a\ge A_*>1/2$, $b\ge B_*>0$, the limit superior of $e^2/\Delta$ is strictly below $C_0=8+2\sqrt2$. For $A_*=3/4$, $B_*=1/4$ it is at most $8+8\sqrt6/7$. In particular every sequence with $e^2/\Delta\to C_0$ satisfies $b(2a-1)_+\to0$ in addition to the degeneracies of Theorem 729.1.

Here $\eta_\nu\to0$ uniformly over the relative rate of collapse. With $d=1/\sqrt2$, the physical logistic bound $\theta_\nu(1-z_\nu/2)\le d$ gives
$$
\chi_\nu-1\le d\kappa_\nu\frac{1-z_\nu}{1-z_\nu/2}.
$$
For $a>0$ write $\kappa_\nu=2\sqrt{t_\nu}/(1+t_\nu)$ with
$$
t_+=\frac{b(p_0q_0+pq)}{2ap_0p},\qquad
t_-=\frac{b(pq_0+p_0q)}{2ap_0p}.
$$
The first ratio tends to infinity given $b\ge B_*$. For the second, pass to a subsequence with $w=q/p$ tending to a point of $[0,\infty]$ and with $a,b$ converging. In the finite limit,
$$
\theta(w)=\frac{1+\sqrt w}{\sqrt{2(1+w)}},\qquad
t(w)=\frac{b(1+w)}{2a},\qquad z(w)=k(\log w).
$$
At zero use $\theta=d,z=0$ and $t\le1/(2A_*)<1$. At infinity use $\kappa=0$ and hence $\chi=1$. At each finite $w>0$ the factor $(1-z)/(1-z/2)$ is strictly below one. Thus the limiting $\chi$ is a continuous function on the compact ranges of $w,a,b$ and has maximum below $1+d$. Substitution in Theorem 732.1 proves the qualitative bound.

For $A_*=3/4$ and $B_*=1/4$, use $t\le3/4$ for $w\le1/8$ to obtain $\chi-1\le2\sqrt6/7$. For $w\ge32$ one has $t>4$ and $\chi-1\le4d/5$. On $[1/8,32]$ one has $z\ge k(\log32)>2/5$, so $\chi-1\le3d/4$. The first bound dominates the other two. Finally any subsequence with $b(2a-1)_+$ bounded away from zero has both $b$ bounded below and $a$ bounded away from $1/2$. Apply the qualitative result after Theorem 729.1 enforces the spectral collapse. $\square$

## 734. An actual pair attaining the centered bound at collapse

**Proposition 734.1 (Centered saturation with vanishing ordinary score).** In the retained-qubit partial trace there are supported pairs with $p,q\to0$ and with exact balance $u=v$ and $r=\theta_-uv$ in the minus pair, for which the centered endpoint-to-energy ratio tends to $1+1/\sqrt2$. Their true ordinary Petz score tends to zero.

For $0<t<1$ set $p=t^4/(1+t^4)$, $q=t^2/(1+t^2)$ and $s_B=2t^4/[(1+t^4)(1+t^2)^2]$. On the span of $|00\rangle,|11\rangle$ use source projection on $\psi=\sqrt{p_0}|00\rangle+\sqrt p|11\rangle$ and reference root
$$
Y=\begin{pmatrix}\sqrt{q_0-s_B}&-\sqrt{s_B}\\-\sqrt{s_B}&\sqrt{q-s_B}\end{pmatrix}.
$$
Its determinant is positive because $s_B/(q_0q)=2t^2/(1+t^4)<1$. The reference is $Y^2$ on this span and both marginals are the stated diagonal matrices. Thus $a=1$, $b\to0$ and the source support is contained in the reference support. The opposite signs of the root off-diagonals give $r=\theta_-uv$ and $H_-s_B=2p_0p$ gives $u=v$. Since $z_-=k(2\log(1/t))\to0$ and $\theta_-\to1/\sqrt2$, the centered quotient tends to $1+1/\sqrt2$ using the energy and endpoint in Theorem 732.1. The constant blocks in this pair vanish.

The actual return on the same span is $Y\operatorname{diag}(p_0/q_0,p/q)Y$, whose second diagonal is $p+s_B(p_0/q_0-p/q)\le(7/2)p$ for $t\le1/2$. Its trace distance from the source is bounded by the sum of both distances to $|00\rangle\langle00|$, giving $e<6\sqrt p$. The positive divided difference of $\log$ on the two eigenvalues of $Y^2$ makes its off-diagonal negative. Jensen's inequality bounds each diagonal of $\log(Y^2)$ above by the log of the corresponding marginal value. It follows that
$$
\Delta=-\langle\psi,\log(Y^2)\psi\rangle-D(\operatorname{diag}(p_0,p)\Vert\operatorname{diag}(q_0,q))
\ge H_{\rm bin}(p).
$$
Hence $e^2/\Delta\le36/\log(1/p)\to0$. Tensoring the two states with an arbitrary common density preserves the losses and the trace distance, and gives arbitrary source rank. $\square$

The supported energy and retained-qubit geometry are those of Continuation I §90 and §§727–730 of this volume. A Codex CLI worker derived the coherence-dependent estimate, collapse obstruction and attaining physical family. The exact replay checks rational and algebraic identities for that family. The universal coefficient-six question remains open. [Replay](../petz-positive-root-collapse-20261207/replay.py)

## 追加锚（本行以下为增补区）

## 735. Bounding the contribution of each source column

Let $\Phi$ be a finite-dimensional CPTP map with supported input states $\rho,\sigma$, where $\operatorname{supp}\rho\subseteq\operatorname{supp}\sigma$. Use the loss $\Delta$ and full trace error $e$ of §727 for the actual ordinary Petz return. Suppose first that both retained marginals have rank two. Write $p_0\ge p_1>0$, $q_0\ge q_1>0$ for their eigenvalues. Use the Stinespring roots $X,Y$ and choose rows in the $q$ basis and columns in the $p$ basis. Then
$$
S=UX,\qquad T=Yq^{-1/2}Up^{1/2},\qquad D=S-T.
$$
The products $SS^*$ and $TT^*$ are the dilated source and ordinary return. Write $S_j,T_j,D_j$ for the columns as maps from the environment to the joint space.

**Lemma 735.1 (Trace estimate using the source column weights).** For $j=0,1$,
$$
\|S_j\|_2^2=\|T_j\|_2^2=p_j,\qquad
e\le 2\bigl(\sqrt{p_0}\,\|D_0\|_2+\sqrt{p_1}\,\|D_1\|_2\bigr).
$$
The first norm is the trace of the $jj$ block of $X^2$. For the second, insert $\operatorname{Tr}_E Y^2=q$ into the trace of the $jj$ block of $T^*T$, giving $p_j\sum_i|U_{ij}|^2=p_j$. Now $SS^*-TT^*=\sum_j(D_jS_j^*+T_jD_j^*)$. Apply Schatten Hölder and the triangle inequality. The Stinespring isometry preserves the trace norm. $\square$

In each opposite pair of §728 list its $p_0$ column first. Rephase the two retained eigenbases to make $U=\left(\begin{smallmatrix}c&-s\\s&c\end{smallmatrix}\right)$ with $c,s\ge0$. This is possible for any $2\times2$ unitary by orthogonality of the columns, including when an entry vanishes. The roots remain Hermitian. In each pair the nonconstant blocks are $A_0,A_1$ and $B_0,B_1$, with $\|A_0\|_2=\|A_1\|_2=a$ and $\|B_0\|_2=hb$, $\|B_1\|_2=h'b$ for some $b\ge0$ and positive $h,h'$. For selected cell $(i,0)$ the weights are $h=\sqrt{p_0/q_{i'}}$ and $h'=\sqrt{p_1/q_i}$. Their real pairings satisfy
$$
\Re\langle A_0,B_0\rangle=hR,\qquad
\Re\langle A_1,B_1\rangle=h'R,\qquad |R|\le ab.
$$
Put $Z=X_{01}$ and $W=Y_{01}$. In $(00,11)$ the blocks are $(-s Z^*,sZ)$ and $(-hsW,h'sW^*)$. Both real pairings after dividing by the respective weight equal $s^2\Re\operatorname{Tr}(ZW)$. In $(10,01)$ the blocks are $(cZ^*,cZ)$ and $(-hcW^*,-h'cW)$, giving $-c^2\Re\operatorname{Tr}(ZW^*)$. These formulas retain the complex phases of the physical roots.

**Lemma 735.2 (Selected column of the uncentered pair).** With $0\le z\le1$ the common logistic correlation within the pair, define
$$
E_0=2a^2+(h^2+h'^2)b^2+2z(h+h')R .
$$
Then $\|A_0+B_0\|_2^2\le(3/2)E_0$.

The difference between the bound and the selected squared norm is
$$
2a^2+\tfrac{h^2+3h'^2}{2}b^2+[3z(h+h')-2h]R .
$$
The absolute mixed coefficient is at most $2\sqrt{h^2+3h'^2}$. The endpoint $z=0$ follows from $h\le\sqrt{h^2+3h'^2}$. At $z=1$ its squared margin is $4(h^2+3h'^2)-(h+3h')^2=3(h-h')^2$. Convexity gives the entire interval. Apply $|R|\le ab$ and complete the square. $\square$

## 736. A strict improvement of the universal rank-two coefficient

**Theorem 736.1 (Uniform ordinary Petz improvement).** If $\operatorname{rank}\Phi(\sigma)\le2$, then
$$
e^2\le\left(8+2\sqrt2-\frac3{40}\right)\Delta .
$$
For any sequence of rank-two retained pairs with both smaller eigenvalues tending to zero and positive losses,
$$
\limsup\frac{e^2}{\Delta}\le10 .
$$
The estimates are uniform in the source and environment dimensions and include singular joint roots.

Use $x,y,z_\nu$ and $\eta_\nu$ of Theorem 732.1 and put $\omega=\max(x,y)$. Its proof bounds $\|L\|_2^2\le\eta_\nu E_0$ for the mean $L=xA+yB$ of the concatenated nonconstant part. If $t$ is the absolute frequency gap, monotonicity and $|k'|\le k/2$ on the interval between the frequency moduli give
$$
|x-y|\le\omega\min(1,t/2).
$$
The distance between the moduli is at most $t$. For $t>0$ use $1-k(t)\ge t^2/(24+t^2)$. Evaluating $\min(1,t^2/4)(24+t^2)/t^2$ on $0<t\le2$ and $t\ge2$ gives at most $7$. Consequently $(x-y)^2/(1-z_\nu)\le7\omega^2$. The other summand in $\eta_\nu$ is bounded by $2\omega^2$. At coincidence $z_\nu=1$ one has $x=y$, $L=x(A+B)$ and $E_0=\|A+B\|_2^2$, so one can take $\eta_\nu=x^2$ directly. Thus $\eta_\nu\le(11/2)\omega^2$ in both cases.

When $\eta_\nu<1$, the centered part is $A+B-L$ and its energy is $E_c=E_0-\|L\|_2^2$. The selected block has norm at most $(\sqrt{3/2}+\sqrt{\eta_\nu})\sqrt{E_0}$ by Lemma 735.2. The full paired energy is $\|M\|_2^2+E_c$ with $M=C+L$. Project the endpoint to the selected block and apply weighted Cauchy–Schwarz to bound its squared norm by
$$
\left(1+\frac{(\sqrt{3/2}+\sqrt{\eta_\nu})^2}{1-\eta_\nu}\right)(\|M\|_2^2+E_c).
$$
This also holds if $E_c=0$, which forces $E_0=0$. Sum the two selected block estimates and use the supported physical integral of Continuation I Theorem 90.1. This gives $\|D_0\|_2^2\le K_{\rm col}\Delta$ with $K_{\rm col}$ the maximum of the two displayed coefficients. The earlier endpoint bound gives $\|D_1\|_2^2\le K_0\Delta$ with $K_0=2+1/\sqrt2$. Hence Lemma 735.1 gives
$$
e\le2\left(\sqrt{p_0K_{\rm col}}+\sqrt{p_1K_0}\right)\sqrt\Delta .
$$
When both smaller eigenvalues tend to zero, $x,y\to0$, $K_{\rm col}\to5/2$ and the second summand vanishes.

For the uniform statement, if $\omega\le1/40$, then $\eta_\nu\le11/3200$ and $\sqrt{\eta_\nu}\le3/50$. With $\sqrt{3/2}\le49/40$, rational substitution gives $K_{\rm col}\le(1631/1000)^2$. Also $k(16\log2)=16\cdot256\log2/65535>1/40$ by $\log2>1/2$, so $p_1<1/65536$. Since $K_0<4$, the estimate gives $e^2\le4(1631/1000+1/128)^2\Delta$. This factor is smaller than $8+2\sqrt2-3/40$, using $\sqrt2>707/500$. If $\omega>1/40$, use Theorem 727.1 with $\epsilon=1/40$, giving coefficient at most $\max(32/3,8+2\sqrt2-3/40)=8+2\sqrt2-3/40$. If one retained marginal has rank one, the supported rank-one source bound gives $e^2\le8\Delta$, since a rank-one reference also forces a rank-one source. At zero loss the supported endpoint bound gives $e=0$. $\square$

## 737. A supported sharpness family for the selected column inequality

**Proposition 737.1 (Physical attainment of the paired bound at collapse).** Supported partial-trace pairs approach the factor $3/2$ in Lemma 735.2 while their actual ordinary Petz score tends to zero.

Use the subspace and roots of §734 with $p=t^4/(1+t^4)$, $q=t^2/(1+t^2)$ and $s_B=4pq_0$ in the reference root. For $0<t\le1/4$ one has $4p<q$, so the root is positive definite on the stated span and its partial trace is the retained reference. In the minus pair the selected column has $h=\sqrt{p_0/q_0}$ and the other has $h'=\sqrt{p/q}$. Thus $hb=2a$ for $a=\sqrt{p_0p}$ and $b=\sqrt{s_B}$. The negative reference off-diagonal gives $R=ab$. As $t\downarrow0$, $h'/h=t$ and $z_-=k(2\log(1/t))\to0$. The quotient tends to $(1+2)^2/(2+4)=3/2$. Since $\eta_-\to0$, the centered quotient also has this limit.

The off-diagonal entry of $\log(Y^2)$ is negative. The diagonal Jensen bound of §734 yields $\Delta\ge H_{\rm bin}(p)\ge p\log(1/p)$. The second diagonal of the actual return is at most $p+s_Bp_0/q_0\le5p$. Compare each state to $|00\rangle\langle00|$ to get $e\le2(1+\sqrt5)\sqrt p$. The asserted limit follows. $\square$

The supported integral and the earlier uniform coefficient are available in the main repository's PetzSupportedLinearRank and PetzRetainedQubitPairing. An independent GPT Pro audit verified the mixed-basis pairing and the passage from the column estimate to a uniform improvement. The sharper centering bound above gives the displayed rational decrement. The general coefficient-six question remains open.

## 追加锚（本行以下为增补区）

## 738. A centered opposite-pair inequality

Keep the actual finite supported channel of §§727 and 735, with both retained marginals of rank two. Use the mixed bases, the two opposite pairs and the convention that the selected block in each pair lies in the larger-source-eigenvalue column. Write $a,b,h,h',R$ for the pair quantities of §735. In particular the two real cross terms are $hR,h'R$ and $|R|\le ab$. Let $x,y$ be the kernel correlations of the two nonconstant frequencies with zero and let $z$ be their mutual correlation. All three are evaluated with $k(u)=(u/2)/\sinh(u/2)$ and $k(0)=1$.

**Lemma 738.1 (Centered selected-column estimate).** Suppose $x,y\le1/2$. The squared norm of the selected centered endpoint is bounded by $3/2$ times the centered energy of the entire pair.

In the weighted Fourier Hilbert space the centered energy is
$$
E_c=2(1-x^2)a^2+(1-y^2)(h^2+h'^2)b^2+2(z-xy)(h+h')R.
$$
The selected centered endpoint is $N=(1-x)A_0+(1-y)B_0$. By the logistic Gram factorization of Continuation I §93, $x,y,z$ are Hilbert–Schmidt inner products of three unit rank-one orthogonal projections. If these are $P_0,P_1,P_2$ with $P_0$ for frequency zero, then
$$
(x-y)^2\le\|P_1-P_2\|_{\mathrm{op}}^2=1-z.
$$
Indeed $x-y$ is the expectation of $P_1-P_2$ on the line of $P_0$. On the span of the last two lines this difference is traceless, and its squared Hilbert–Schmidt norm is $2(1-z)$. Its two possible nonzero eigenvalues are opposite, proving the operator-norm formula. Coincident lines give zero on both sides.

Set
$$
\begin{aligned}
A&=2(1-x)(1+2x),&
B&=(1-y)(1+5y)/2,&
C&=3(1-y^2)/2,\\
r&=3(z-xy),&
l&=r-2(1-x)(1-y).
\end{aligned}
$$
Expanding the difference gives
$$
\tfrac32 E_c-\|N\|_2^2=Aa^2+(Bh^2+Ch'^2)b^2+(lh+rh')R.
$$
Here $A,B,C>0$. The exact polynomial identity
$$
\begin{aligned}
4ABC-l^2C-r^2B
 &= (1-z)F_0+18(1-y)(1+2y)z[1-z-(x-y)^2],\\
F_0&=18(1-y)[x-(1+2y)x^2-xy^2+2y-2y^3]
\end{aligned}
$$
follows by expanding by powers of $z$. The bracket defining $F_0$ is concave in $x$ on $[0,1/2]$. At zero it is $2y(1-y^2)\ge0$. At $x=1/2$ it equals $1/4+3y/2-y^2/2-2y^3\ge1/4+3y/4$ since $0\le y\le1/2$. The Gram inequality thus gives $l^2/B+r^2/C\le4A$. Weighted Cauchy–Schwarz shows $|lh+rh'|\le 2\sqrt{A(Bh^2+Ch'^2)}$. Using $|R|\le ab$ proves the claim by completing the square. All comparisons are undivided in the energies, so vanishing and coincident cells are included. $\square$

## 739. A uniform upper coefficient of 41/4

**Theorem 739.1 (Uniform rank-two ordinary Petz bound).** For every finite CPTP map with retained reference rank at most two and supported input pair, the actual ordinary Petz full trace error $e$ and Umegaki loss $\Delta$ satisfy
$$
e^2\le \frac{41}{4}\Delta.
$$
For both retained marginals of rank two the estimate applies in arbitrary source and environment dimensions with no positive joint spectral floor.

Write $c=\max(x,y)$. For $c\le1/2$ let $M$ be the constant mean of the pair in §732. Its selected component has norm at most $\|M\|_2$. Lemma 738.1 and Cauchy–Schwarz give the squared norm of the full selected endpoint at most $(5/2)(\|M\|_2^2+E_c)$. Both full paired energies sum to the supported Fourier integral, bounded by $\Delta$. Hence $\|D_0\|_2^2\le(5/2)\Delta$ for the larger-source column. Also $\|D_0\|_2^2+\|D_1\|_2^2\le K\Delta$, where Theorem 727.1 gives both $K\le K_0=2+1/\sqrt2$ and $K\le(3+c)/(1+c)$.

To use both bounds, put $A_*=5/2$. Suppose $K\le A_*+L$ with $L\ge0$ and $p_1\le P_*$ on a sector where $c\le1/2$. For $\Delta>0$ apply the weighted trace estimate of Lemma 735.1 and let $d=\|D_0\|_2^2/\Delta$. It gives
$$
\frac{e}{2\sqrt\Delta}
\le \sqrt{(1-p_1)d}+\sqrt{p_1(A_*+L-d)}
\le \sqrt{A_*}+\sqrt{P_*L}.
$$
For the second inequality maximize over $0\le d\le A_*$. If $(1-p_1)(A_*+L)\ge A_*$, the maximum is at $A_*$, by the derivative or the monotonicity of the scalar product up to its unconstrained maximizing direction. Otherwise the unconstrained maximum is $\sqrt{A_*+L}$ and $P_*\ge p_1>L/(A_*+L)$. Thus $\sqrt{P_*L}\ge L/\sqrt{A_*+L}\ge\sqrt{A_*+L}-\sqrt{A_*}$. The case $L=0$ follows directly from Cauchy–Schwarz.

For $c\le1/5$, choose $(P_*,L)=(1/1024,21/100)$ since $K_0<271/100$. For $1/5<c\le1/4$ choose $(1/512,1/6)$ from the close-pair coefficient $K\le8/3$. For $1/4<c\le7/25$ choose $(1/400,1/10)$ from $K\le13/5$. The population bounds follow from strict decrease of $k$ on the positive half-line and the comparisons
$$
k(\log1024)>1/5,\quad k(\log512)>1/4,\quad k(\log400)>7/25,
$$
using $k(\log n)=\sqrt n\log n/(n-1)$, $\log 2>69/100$, $\sqrt{512}>22$, and $\log400>8\log2+1/5$ from $\log(5/4)>1/5$. For example $\log 2>69/100$ follows by retaining the first two positive terms of $2\operatorname{atanh}(1/3)$. Each choice gives $P_*L\le1/3072$. The resulting squared bound is at most $4(791/500+1/55)^2<41/4$, using $\sqrt{5/2}<791/500$ and $\sqrt{1/3072}<1/55$. For $c\ge7/25$, use $4(3+c)/(1+c)\le41/4$ directly. The rank-one source case on the reference support has bound $8\Delta$ by the supported rank-one endpoint estimate used in §736. A rank-one reference forces this case. The supported endpoint bound also handles $\Delta=0$. $\square$

The proof applies the same actual logistic integral as Theorem 736.1. It uses the spectral correlation between two centered phases and the shared endpoint energy budget of the two source columns. A single GPT Pro review checked the polynomial comparison and the spectral split. The unrestricted coefficient-six question remains open.

## 追加锚（本行以下为增补区）

## 740. A spectral refinement of the centered selected-column bound

Keep the opposite-pair coordinates of §§735 and 738. Thus the selected block lies in the larger-source-eigenvalue column, its centered endpoint is $N=(1-x)A_0+(1-y)B_0$, and the centered energy of the full pair is

$$
E_c=2(1-x^2)a^2+(1-y^2)(h^2+h'^2)b^2+2(z-xy)(h+h')R,
\qquad |R|\le ab.
$$

**Lemma 740.1 (Spectrally refined centered column estimate).** If $0\le x,y\le1/3$, then

$$
\|N\|_2^2\le\frac{3-x}{2}E_c.
$$

Put $\lambda=(3-x)/2$ and set

$$
\begin{aligned}
A&=2\lambda(1-x^2)-(1-x)^2,
&B&=\lambda(1-y^2)-(1-y)^2,\\
C&=\lambda(1-y^2),
&r&=2\lambda(z-xy),\\
l&=r-2(1-x)(1-y).
\end{aligned}
$$

The exact expansion is

$$
\lambda E_c-\|N\|_2^2
=Aa^2+(Bh^2+Ch'^2)b^2+(lh+rh')R.
$$

The factorizations

$$
A=(1-x)(2+3x-x^2),\qquad
B=\frac{1-y}{2}\bigl[(1-x)+(5-x)y\bigr],\qquad
C=\frac{3-x}{2}(1-y^2)
$$

show that $A,B,C>0$ on the stated square. The rank-one projection geometry in §738 gives

$$
0\le z\le Z:=1-(x-y)^2.
$$

For $F(z)=4ABC-l^2C-r^2B$ one has $F''(z)=-8\lambda^2(B+C)<0$. Its exact endpoint identities are

$$
\begin{aligned}
F(0)&=(3-x)^2(1-y)P,\\
F(Z)&=(x-y)^2F(0),\\
P&=x\bigl((1-x)^2-y^2\bigr)
 +(4-x)y(1-x^2-y^2).
\end{aligned}
$$

Here $(1-x)^2-y^2\ge1/3$ and $1-x^2-y^2\ge7/9$, so $P\ge0$. Concavity therefore gives $F(z)\ge0$ throughout the physical interval. Since $B,C>0$, weighted Cauchy–Schwarz gives

$$
|lh+rh'|^2
\le\left(\frac{l^2}{B}+\frac{r^2}{C}\right)(Bh^2+Ch'^2)
\le4A(Bh^2+Ch'^2).
$$

Using $|R|\le ab$ in the expansion yields

$$
\lambda E_c-\|N\|_2^2
\ge\left(\sqrt A\,a-\sqrt{Bh^2+Ch'^2}\,b\right)^2\ge0.
$$

No division by $E_c$ occurs. Vanishing cells and coincident phases, including $z=1$ and $x=y$, are included. $\square$

## 741. A uniform upper coefficient of ten

**Theorem 741.1 (Uniform rank-two ordinary Petz bound with coefficient ten).** Let $\Phi$ be a finite-dimensional CPTP map and let $\rho,\sigma$ be densities with $\operatorname{supp}\rho\subseteq\operatorname{supp}\sigma$ and $\operatorname{rank}\Phi(\sigma)\le2$. Put $P=\Phi(\rho)$, $Q=\Phi(\sigma)$ and use the actual ordinary Petz return

$$
\widehat\rho=\sigma^{1/2}\Phi^*(Q^{-1/2}PQ^{-1/2})\sigma^{1/2},
$$

where the inverse is taken on $\operatorname{supp}Q$. For the full trace error $e=\|\rho-\widehat\rho\|_1$ and Umegaki loss $\Delta=D(\rho\Vert\sigma)-D(P\Vert Q)$,

$$
e^2\le10\Delta.
$$

The estimate allows arbitrary source and environment dimensions and singular joint roots.

First suppose both retained marginals have rank two and $\Delta>0$. Use $p_0\ge p_1>0$, $q_0\ge q_1>0$ and the column difference $D=S-T$ of §735. Set

$$
u=\log(p_0/p_1),\qquad x=k(u),\qquad
y=k(\log(q_0/q_1)),\qquad c=\max(x,y).
$$

The full squared endpoint budget of §739 is

$$
\|D_0\|_2^2+\|D_1\|_2^2\le K\Delta,
\qquad K\le2+1/\sqrt2,\qquad K\le\frac{3+c}{1+c}.
$$

If $c\ge1/3$, the full trace comparison gives $e^2\le4K\Delta\le10\Delta$.

Suppose $c<1/3$. In each opposite pair let $M$ be its constant mean and $M_0$ its selected component. Lemma 740.1 and Cauchy–Schwarz give

$$
\|M_0+N\|_2^2
\le\bigl(\|M\|_2+\sqrt\lambda\sqrt{E_c}\bigr)^2
\le(1+\lambda)(\|M\|_2^2+E_c).
$$

Summing the two selected cells and applying the supported Fourier integral therefore gives

$$
\|D_0\|_2^2\le A_*\Delta,
\qquad A_*=1+\lambda=\frac{5-x}{2}\ge\frac73.
$$

Take $L=2/5$. Since

$$
K\le2+\frac1{\sqrt2}<\frac73+\frac25\le A_*+L,
$$

the shared-budget scalar argument of §739, with the actual smaller population $p_1$, gives

$$
\frac{e}{2\sqrt\Delta}
\le\sqrt{A_*}+\sqrt{p_1L}.
$$

The kernel $k$ strictly decreases on the positive half-line. Also $k(4)=4/(\exp(2)-\exp(-2))>4/9>1/3$, using $\exp(1)<3$. Thus $x<1/3$ implies $u>4$. The exact logistic formula gives

$$
x=\frac{u\exp(-u/2)}{1-\exp(-u)},\qquad
p_1=\frac1{1+\exp(u)}\le\exp(-u)
\le\frac{x^2}{u^2}<\frac{x^2}{16}.
$$

Finally $A_*\le5/2$ and

$$
\sqrt{p_1L}<\frac{x}{\sqrt{40}}
\le\frac{x}{2(\sqrt{5/2}+\sqrt{A_*})}
=\sqrt{5/2}-\sqrt{A_*}.
$$

Substitution gives $e/(2\sqrt\Delta)\le\sqrt{5/2}$ and hence $e^2\le10\Delta$.

If the retained source has rank one, the supported rank-one endpoint bound used in §739 is $\|S-T\|_2^2\le2\Delta$. Together with $e\le2\|S-T\|_2$ it gives $e^2\le8\Delta$. Support inclusion forces this case when the retained reference has rank one. For $\Delta=0$, the applicable supported endpoint bound forces $S=T$ and therefore $e=0$. $\square$

These are repo-derived refinements of §§735 and 738–739 at Theory revision `fd2b9512d8ca51461b0de77028f425d2d278c5bc`, using the owner-supplied derivation. Following the theory-volume-template append convention, the single Codex CLI implementation seat prepared the manuscript and replayed the polynomial identities and scalar reductions by local exact arithmetic. The optimal uniform coefficient and the coefficient-six question remain open.

## 追加锚（本行以下为增补区）

## 742. Physical convention and the actual ordinary return

Let $\Phi$ be a finite-dimensional CPTP map whose retained output support
has dimension at most two.  Let $\rho_{\rm n},\sigma_{\rm n}$ be supported
states, with
$\operatorname{supp}\rho_{\rm n}\subseteq\operatorname{supp}\sigma_{\rm n}$.
Choose one Stinespring isometry $V$ for $\Phi$, and set
$$
 \rho=V\rho_{\rm n}V^*,\qquad \sigma=V\sigma_{\rm n}V^*,
 \qquad
 P=\operatorname{Tr}_E\rho,\quad Q=\operatorname{Tr}_E\sigma .
$$
After restricting the retained support, $\rho,\sigma$ are states on
$R\otimes E$, with $\dim R\le 2$, and $P=\Phi(\rho_{\rm n})$,
$Q=\Phi(\sigma_{\rm n})$.  Define
$$
 B=Q^{-1/2}PQ^{-1/2},\qquad
 Y=\sigma^{1/2}(B\otimes I_E)\sigma^{1/2},
$$
$$
 \Delta=D(\rho\Vert\sigma)-D(P\Vert Q),\qquad
 e=\|\rho-Y\|_1 .
 \tag{742.1}
$$
Isometric functional calculus gives
$Y=V\bigl(\sigma_{\rm n}^{1/2}\Phi^*(B)\sigma_{\rm n}^{1/2}\bigr)V^*$.
Thus $e$ and $\Delta$ are the native quantities, with the actual
ordinary Petz return represented in the same dilation.

Let $T:E\to E'$ be any environmental CPTP map and put
$C=I_R\otimes T$.  Write
$$
 \rho_C=C\rho,\quad \sigma_C=C\sigma,\quad
 Y_C=\sigma_C^{1/2}(B\otimes I_{E'})\sigma_C^{1/2},
$$
$$
 \Delta_C=D(\rho_C\Vert\sigma_C)-D(P\Vert Q),\qquad
 e_C=\|\rho_C-Y_C\|_1 .
 \tag{742.2}
$$
Since $\operatorname{Tr}_{E'}C=\operatorname{Tr}_E$ on every operator,
both retained marginals remain exactly $P,Q$, and data processing gives
$$
 0\leq\Delta_C\leq\Delta .
 \tag{742.3}
$$
Every $\Delta$ in this appendix is this true Umegaki loss.

For $s_C=\operatorname{supp}\sigma_C$, the supported completion of the
ordinary reverse channel is
$$
 {\cal R}_C(X)=
 \sigma^{1/2}C^*\!\left(\sigma_C^{-1/2}X\sigma_C^{-1/2}\right)\sigma^{1/2}
 +\operatorname{Tr}\!\bigl((I-s_C)X\bigr)\sigma .
 \tag{742.4}
$$
The first term has trace $\operatorname{Tr}(s_CX)$, and the reset term
has the complementary trace, so ${\cal R}_C$ is CPTP.  It satisfies
$$
 {\cal R}_C(\sigma_C)=\sigma,\qquad {\cal R}_C(Y_C)=Y .
 \tag{742.5}
$$
The second identity follows by cancelling the support inverse roots and
using $C^*(B\otimes I_{E'})=B\otimes I_E$.  No environmental-only
decoder authority, and no identity $C(Y)=Y_C$, is used here.

## 743. Exact quantum quadratic defect and the decoder inequality

For a positive $S$ on its support define
$$
 J_S(X)=S^{1/2}XS^{1/2},\qquad
 Q_S(X)=\operatorname{Tr}\!\left(X^*S^{-1/2}XS^{-1/2}\right)
       =\left\|S^{-1/4}XS^{-1/4}\right\|_2^2 .
$$
The same notation applies to rectangular blocks with the corresponding
left and right support weights.  The **source quadratic defect** of $C$
is
$$
 E_C=Q_\sigma(\rho)-Q_{\sigma_C}(C\rho).
 \tag{743.1}
$$

**Lemma 743.1 (rank-uniform decoder inequality).**  For every finite CPTP
$C$ and supported $\rho$,
$$
 E_C\geq0,\qquad
 Q_\sigma\!\left(\rho-{\cal R}_CC\rho\right)\leq E_C,\qquad
 \left\|\rho-{\cal R}_CC\rho\right\|_1^2\leq E_C .
 \tag{743.2}
$$
There is no rank factor, eigenvalue floor, or retained-likelihood factor.

**Proof.** Restrict input and output to
$\operatorname{supp}\sigma$ and $\operatorname{supp}\sigma_C$, and
regard $C$ as a Hilbert–Schmidt map $N$.  With
$L_S(X)=SX$, $R_S(X)=XS$, and $J_S=(L_SR_S)^{1/2}$, Schwarz for
the unital adjoint gives
$$
 NL_\sigma N^*\leq L_{\sigma_C},\qquad
 NR_\sigma N^*\leq R_{\sigma_C}.                       \tag{743.3}
$$
The positive block
$\begin{bmatrix}L_\sigma&J_\sigma\\J_\sigma&R_\sigma\end{bmatrix}$
therefore maps to a block below
$\begin{bmatrix}L_{\sigma_C}&J_{\sigma_C}\\J_{\sigma_C}&R_{\sigma_C}\end{bmatrix}$.
For positive commuting $A,D$, the Schur complement gives
$$
 Z\leq A^{1/2}(A^{-1/2}DA^{-1/2})^{1/2}A^{1/2}
 \quad\text{whenever}\quad
 \begin{bmatrix}A&Z\\Z&D\end{bmatrix}\geq0 .
$$
With $A=L_{\sigma_C}$, $D=R_{\sigma_C}$, this yields
$NJ_\sigma N^*\leq J_{\sigma_C}$.  Hence
$$
 W=J_{\sigma_C}^{-1/2}NJ_\sigma^{1/2}
$$
is a contraction.  Put $K=W^*W$ and
$A=J_\sigma^{-1/2}(\rho)$.  Direct multiplication gives
$$
 J_\sigma^{-1/2}({\cal R}_CC\rho)=KA,\qquad
 E_C=\langle A,(I-K)A\rangle .
$$
The reset term vanishes on $C\rho$, which is supported on
$\sigma_C$.  Since $0\leq K\leq I$,
$\|(I-K)A\|_2^2\leq\langle A,(I-K)A\rangle$, proving the quadratic
bound and $E_C\geq0$.  Finally, for $H=\rho-{\cal R}_CC\rho$,
$$
 \|\sigma^{1/4}H\sigma^{1/4}\|_1
 \leq \|\sigma^{1/4}\|_4^2\|H\|_2
 =\|H\|_2 ,
$$
and $H$'s weighted Hilbert–Schmidt norm is bounded by $E_C^{1/2}$.
This proves (743.2). $\square$

**Corollary 743.2 (relative strict-score transfer).**  Fix $\eta>0$ and
set
$$
 \gamma_\eta=\sqrt{6+\eta}-\sqrt{6+\eta/2}>0 .
$$
If
$$
 \Delta>0,\qquad e^2>(6+\eta)\Delta,\qquad E_C\leq h\Delta,
 \qquad \sqrt h\leq\gamma_\eta ,
 \tag{743.4}
$$
then
$$
 \Delta_C>0,\qquad \frac{e_C^2}{\Delta_C}>6+\eta/2 .
 \tag{743.5}
$$
Indeed, (742.5), contractivity, and (743.2) give
$e_C\geq e-\sqrt{E_C}>
\sqrt{6+\eta/2}\sqrt\Delta>0$.  If $\Delta_C=0$, equality in data
processing for the compressed partial trace gives $\rho_C=Y_C$, a
contradiction.  Dividing by the actual $0<\Delta_C\leq\Delta$ proves
(743.5).  The criterion is conditional on the physical input and on the
bound for $E_C$.

## 744. Structured reference cores and exact ordinary benchmark transport

Assume the physical environment has
$$
 E=\bigoplus_{a=1}^r(F_a\otimes L_a),\qquad \dim F_a=k_a\leq k ,
$$
and the **actual lifted reference** has the product-over-label form
$$
 \sigma=\bigoplus_{a=1}^r b_a\,\eta_a\otimes\omega_a ,
 \qquad b_a>0,\quad \sum_a b_a=1,                       \tag{744.1}
$$
where $\eta_a$ is a state on $R\otimes F_a$ and $\omega_a$ a state on
$L_a$.  The $\eta_a$ may be singular, noncommuting, or entangled with
the retained qubit.  The source $\rho$ is arbitrary on
$\operatorname{supp}\sigma$, including all within-type and cross-type
label coherences.

Diagonalize each $\omega_a$, omit zero eigenvalues, and write
$j=(a,s)$, $w_j=b_a\lambda_{a,s}>0$, with
$\iota_j:F_a\hookrightarrow E$.  Then
$$
 \sigma_{jj}=w_j\eta_a,\qquad \sigma_{ij}=0\ (i\ne j),\qquad
 X_j=\rho_{jj}.
$$
Partition the labels of each type into nonempty cells $g$, and set
$$
 W_g=\sum_{j\in g}w_j,\qquad R_g=\sum_{j\in g}X_j .
$$
Let $\iota'_g:F_a\hookrightarrow E'$, with
$E'=\bigoplus_g F_a$, and define
$$
 L_j=\iota'_g\iota_j^*,\qquad
 T(X)=\sum_jL_jXL_j^* .                                  \tag{744.2}
$$
After a fixed-state extension on unused directions, $T$ is CPTP.  Its
lift $C=I_R\otimes T$ preserves both retained marginals exactly and
$$
 \rho_C=\bigoplus_g R_g,\qquad
 \sigma_C=\bigoplus_g W_g\eta_a .                         \tag{744.3}
$$

The environmental reverse channel is given by
$$
 M_j=\sqrt{\frac{w_j}{W_{g(j)}}}\,
       \iota_j(\iota'_{g(j)})^*,\qquad
 D(X)=\sum_jM_jXM_j^*.                                    \tag{744.4}
$$
The $M_j$ form a CPTP Kraus family.  On the actual supported outputs,
$D$ agrees with ${\cal R}_C$, including singular $\eta_a$, and
$$
 \bar\rho:=D\rho_C,\quad
 \bar\rho_{jj}=\frac{w_j}{W_{g(j)}}R_{g(j)},\qquad
 D\sigma_C=\sigma,\quad D Y_C=Y,\quad C Y=Y_C .            \tag{744.5}
$$
The last equality is special to (744.1)–(744.2): summing the input
$j$-blocks of $Y$ in a cell recomputes the output ordinary benchmark
exactly. Thus forward simulation preserves $P,Q$ and the **actual**
ordinary benchmark, and the decoder returns the actual benchmark and
reference exactly. No transported surrogate benchmark is substituted.

## 745. Exact conditional collision variance and true Umegaki accounting

For $j=(a,s)$, define the positive Hermitian conditional matrix
$$
 H_j=\eta_a^{-1/4}\frac{X_j}{w_j}\eta_a^{-1/4},\qquad
 H_g=\sum_{j\in g}\frac{w_j}{W_g}H_j ,
$$
and the (ordered-pair) source coherence energy
$$
 \Omega=\sum_{i\ne j}
 \left\|(w_i\eta_{a_i})^{-1/4}\rho_{ij}
        (w_j\eta_{a_j})^{-1/4}\right\|_2^2 .              \tag{745.1}
$$

**Theorem 745.1 (exact source conditional variance).**  For the encoder
and decoder in §744,
$$
 E_C
 =\Omega+\sum_g\sum_{j\in g}w_j\|H_j-H_g\|_2^2
 =Q_\sigma(\rho-\bar\rho),                               \tag{745.2}
$$
and consequently
$$
 \|\rho-\bar\rho\|_1^2
 \leq \Omega+\sum_g\sum_{j\in g}w_j\|H_j-H_g\|_2^2 .       \tag{745.3}
$$

**Proof.** Blockwise Hilbert–Schmidt orthogonality gives
$$
 Q_\sigma(\rho)=\Omega+\sum_jw_j\|H_j\|_2^2,\qquad
 Q_{\sigma_C}(\rho_C)=\sum_gW_g\|H_g\|_2^2 .
$$
Subtracting and using the weighted variance identity in each cell yields
(745.2).  The diagonal blocks of $\rho-\bar\rho$ have whitened
coordinates $\sqrt{w_j}(H_j-H_g)$, while its off-diagonal blocks are
the coherences in (745.1); applying Lemma 743.1 proves (745.3).
$\square$

The quadratic defect is not the entropy loss.  Let
$$
 \rho^d=\bigoplus_jX_j,\quad c=D(\rho\Vert\rho^d),\quad
 t_j=\operatorname{Tr}X_j,\quad t_g=\sum_{j\in g}t_j ,
$$
and, when the denominator is nonzero, $u_j=X_j/t_j$,
$u_g=R_g/t_g$.  Then the **true removed Umegaki loss** is exactly
$$
 \Delta-\Delta_C
 =c+\sum_{g:t_g>0}t_g
 D\!\left(\left(\frac{t_j}{t_g}\right)_{j\in g}
 \middle\Vert\left(\frac{w_j}{W_g}\right)_{j\in g}\right)
 +\sum_{g:t_g>0}\sum_{j\in g}t_jD(u_j\Vert u_g)
 \geq0 .                                                  \tag{745.4}
$$
Finite pinching gives the required support inclusion; expanding the
block logarithms makes the common $\eta_a$ terms cancel inside each
cell, leaving the two classical/quantum conditional charges and $c$.
Equation (745.4) is a separate exact identity and is not identified with
(745.2).

## 746. Conditional quadratic-tail compression and its dimension

Assume $\Delta>0$.  Choose any Hermitian baseline $H_a^0$ on
$\operatorname{supp}\eta_a$, and put
$$
 Z_j=\frac{H_j-H_a^0}{\sqrt\Delta}.                       \tag{746.1}
$$
The baseline may move with the datum and need not commute with $\eta_a$.
For each type choose at most $J\ge1$ Hermitian centers
$c_{a,1},\ldots,c_{a,J}$.  Assign each label to a nearest center,
break ties once and for all, and let
$$
 d_j=\|Z_j-c_{a,\ell(j)}\|_2,\qquad
 U(L)=\sum_jw_jd_j^2\,\mathbf 1_{\{d_j>L\}},\qquad L>0.    \tag{746.2}
$$
This is a conditional tail about moving centers; small reference
eigenvalues alone are neither retained nor discarded.

**Theorem 746.1 (finite conditional quadratic-tail compressor).**  For
every $L,\varepsilon>0$, the labels admit a partition into cells for
which the channel of §744 obeys
$$
 \frac{E_C}{\Delta}\leq
 h:=\frac{\Omega}{\Delta}+\varepsilon^2+U(L),              \tag{746.3}
$$
and
$$
 \dim E'\leq
 rkJ\left[
 \left\lceil\left(1+\frac{2L}{\varepsilon}\right)^{4k^2}\right\rceil+1
 \right].                                                 \tag{746.4}
$$
Only occupied cells are used, so the actual output dimension may be
smaller.

**Proof.** On the real Hilbert space of Hermitian matrices supported on
$\eta_a$, whose dimension is $h_a^2$ with
$h_a=\operatorname{rank}\eta_a\leq2k$, cover the radius-$L$ ball by
an $\varepsilon$-net of at most
$(1+2L/\varepsilon)^{h_a^2}$ points.  For every center, labels within
distance $L$ are assigned to the corresponding net cell; all remaining
labels assigned to that center form one tail cell, retaining the center
index.  A representative for a central cell is center plus net point,
and a tail representative is the center.  Since the weighted mean
minimizes squared distance,
$$
 \sum_g\sum_{j\in g}w_j\|Z_j-Z_g\|_2^2
 \leq \varepsilon^2\sum_{\rm central\ j}w_j+U(L)
 \leq \varepsilon^2+U(L).
$$
Substitution in (745.2) proves (746.3), and the count of cells, multiplied
by $\dim F_a\leq k$, gives (746.4).  The construction is a classical
label partition implemented by environmental Kraus operators; it never
measures the noncommuting $H_j$'s. $\square$

Combining Theorems 743.2 and 746.1 gives the following conditional
statement: if a physical datum has $e^2>(6+\eta)\Delta>0$ and the
right side of (746.3) is at most $\gamma_\eta^2$, then the compressed
actual score satisfies
$$
 \Delta_C>0,\qquad e_C^2/\Delta_C>6+\eta/2,
 \tag{746.5}
$$
with the explicit dimension (746.4).

For a family with fixed $r,k,J$, a sufficient uniform-tail hypothesis is
$$
 \lim_{L\to\infty}\sup_n
 \sum_j w_{n,j}d_{n,j}^2\mathbf1_{\{d_{n,j}>L\}}=0,\qquad
 \frac{\Omega_n}{\Delta_n}\longrightarrow0 .              \tag{746.6}
$$
It permits finitely many arbitrarily distant rare centers.  For every
fixed relative error $a>0$, it then supplies a finite dimension bound
independent of $n$ with $E_C/\Delta_n\leq a^2$, after choosing
$\varepsilon$, $L$, and then $n$.  This is a sufficient criterion,
not a necessary characterization.

## 747. Repeated experiments at bounded $N\Delta$

**Theorem 747.1 (relative-floor collective transfer).**  Suppose, in
addition to the setting of §743, that
$$
 \rho\geq m\sigma\qquad\text{for some fixed }0<m\leq1 .    \tag{747.1}
$$
With $\bar\rho={\cal R}_CC\rho$, root fidelity obeys
$$
 F(\rho,\bar\rho)\geq
 \left(1-\frac{E_C}{8m}\right)_+ .                        \tag{747.2}
$$
Consequently the product decoder recovers the source on $N$ copies with
$$
 \frac12\left\|\rho^{\otimes N}-\bar\rho^{\otimes N}\right\|_1
 \leq
 \sqrt{1-\left(1-\frac{E_C}{8m}\right)_+^{2N}}
 \leq \min\!\left(1,\sqrt{\frac{NE_C}{4m}}\right).         \tag{747.3}
$$
It recovers $\sigma^{\otimes N}$ and $Y^{\otimes N}$ exactly from
$\sigma_C^{\otimes N}$ and $Y_C^{\otimes N}$, respectively.

**Proof.** Since $\bar\rho\geq m\sigma$, every
$A_t=\bar\rho+t(\rho-\bar\rho)$ satisfies $A_t\geq m\sigma$.  The
square-root derivative $U_t$, defined by
$\sqrt{A_t}U_t+U_t\sqrt{A_t}=\rho-\bar\rho$, obeys
$$
 \|U_t\|_2^2\leq\frac14Q_{A_t}(\rho-\bar\rho)
 \leq\frac{E_C}{4m}.
$$
Integrating gives
$\|\sqrt\rho-\sqrt{\bar\rho}\|_2^2\leq E_C/(4m)$.  Since both states
have trace one,
$$
 \operatorname{Tr}\sqrt\rho\sqrt{\bar\rho}
 =1-\tfrac12\|\sqrt\rho-\sqrt{\bar\rho}\|_2^2 ,
$$
which proves (747.2), after clipping at zero.  Tensor multiplicativity
of fidelity and the fidelity–trace inequality give the first bound in
(747.3); Bernoulli's inequality and clipping give the second. $\square$

For the structural compressor, $E_C\leq h\Delta$ from (746.3).  Hence
for every $N$ with $N\Delta\leq U<\infty$,
$$
 \frac12\left\|\rho^{\otimes N}-\bar\rho^{\otimes N}\right\|_1
 \leq\min\!\left(1,\sqrt{\frac{Uh}{4m}}\right).             \tag{747.4}
$$
Forward simulation preserves the two marginals and the actual benchmark
exactly by (744.3) and (744.5); the reverse statement concerns the same
ordinary Umegaki benchmark.  Any finite decision problem with losses in
$[0,1]$ changes by at most the half-trace error in (747.4).

If (746.6) holds for a family, $\Omega_n/\Delta_n\to0$, and (747.1)
holds with common $m$, then every prescribed $\zeta>0$ and finite
$U$ admit one finite output dimension bound for all sufficiently large
$n$ and all $N\Delta_n\leq U$, with error at most $\zeta$.  The
dimension may depend on $\zeta$; this does not assert one fixed
dimension with vanishing error for every family.

## 748. Why the conditional tail hypothesis is substantive

The relative floor alone does not imply (746.6).  In the bounded-core
class, take one core $\eta$, labels
$$
 a_i=M^{-2i},\quad b=\frac{a_M^2}{2M},\quad
 \beta_{i,+}=\beta_{i,-}=\frac{b}{2a_i^2},\quad
 \beta_0=1-\sum_i\frac b{a_i^2},
$$
and source multipliers $x_{i,\pm}=\pm a_i,\ x_0=0$, so
$\alpha_j=\beta_j(1+x_j)$.  Then
$$
 \rho\geq(1-M^{-2})\sigma,\qquad
 v_M=\sum_j\beta_jx_j^2=\frac{a_M^2}{2},
$$
while, for the true scalar loss $\delta_M=D(\alpha\Vert\beta)$,
$$
 \frac{v_M}{2}\leq\delta_M
 \leq\frac{v_M}{2(1-a_1^2)},\qquad
 \frac{\delta_M}{v_M/2}\longrightarrow1 .                 \tag{748.1}
$$
After normalization by $\sqrt{\delta_M}$, every fixed tail threshold
eventually contains all levels $i\leq M-1$, and
$$
 \sum_j\beta_j\|Z_j\|_2^2\mathbf1_{\{\|Z_j\|_2>L\}}
 \longrightarrow 2
 \quad\text{for every fixed }L.                            \tag{748.2}
$$
Thus even a relative operator-norm perturbation tending to zero does not
give the required conditional uniform integrability.

Moreover, for any partition into at most $q$ cells, with
$B_g=\sum_{j\in g}\beta_j$ and
$\mu_g=\sum_{j\in g}\beta_jx_j$,
$$
 \sum_g\frac{\mu_g^2}{B_g}
 \leq\frac{2qb}{(1-M^{-2})^2},\qquad
 E_C\geq\left(M-\frac{2q}{(1-M^{-2})^2}\right)b .           \tag{748.3}
$$
Since $\delta_M\sim Mb$, every fixed-$q$ compression has a
nonvanishing relative quadratic defect.  This is the multiscale
boundary already identified in Continuation II §188, recorded here to
show exactly why (746.6) is an additional hypothesis.  These examples
have score at most two; they are not strict-super-six witnesses.

## 749. Exact finite replay and scope

The read-only `../petz/replay.py` uses only Python
`Fraction` arithmetic (no floating point, solver, build, or network).
Its existing `../petz/exact-replay.json` records status `passed` with
$81$ checks.  The faithful fixture has a noncommuting core and retained
source coherence; the singular fixture verifies support handling.  The
checks include:

- CPTP normalization of the environmental encoder and decoder;
- exact preservation of both retained marginals;
- exact recomputation and reverse transport of the ordinary benchmark;
- the identity (745.2), the residual bound, and a positive relative floor;
- the below-six §724 corner audit; and
- the exact rational multiscale enclosures behind (748.1)–(748.3).

These finite fixtures audit algebra and support conventions only.  They do
not prove the universal net, entropy, or fidelity statements, and they do
not provide a strict-super-six input.

The result established here is therefore conditional and scoped: for a
physical retained-qubit pair having the structured reference form
(744.1), coherent energy and conditional variance controlled by (746.3),
and, for the collective statement, a common relative floor (747.1), the
explicit CPTP encoder has the dimension bound (746.4), preserves the
actual ordinary benchmark and both retained marginals. Its exact removed Umegaki loss is given by (745.4), and
transfers source reconstruction through the bounded window $N\Delta=O(1)$.
No assertion is made that an arbitrary physical pair admits (744.1) or
(746.6), that a strict-super-six seed exists, or that the unrestricted
compression problem is solved.

## 追加锚（本行以下为增补区）

## 750. A sharp square-root criterion without a source floor

**Theorem 750.1 (lost root energy and matched product reversal).** Work with the actual structured reference, environmental cell encoder $C$, and environmental decoder $D$ of §§744–745, at Theory revision `896bdaec2d1514994bb59e5960af9338197662e9`. The source is any state supported on the reference, including singular sources and coherences between different labels or types. Keep the original retained marginals $P,Q$, ordinary benchmarks $Y,Y_C$, and true loss $\Delta$ of §742. Write $\bar\rho=DC\rho$, $L=\sqrt\rho$, and $a_j=w_j/W_g$ for $j\in g$.

Let $\mathsf P$ be the Hilbert–Schmidt orthogonal projection onto block-diagonal matrices whose $j$-block in a cell $g$ is $\sqrt{a_j}Z_g$, with one common matrix $Z_g$ per cell. Define
$$
 L_g=\sum_{j\in g}\sqrt{a_j}L_{jj},\qquad
 (\mathsf PL)_{jj}=\sqrt{a_j}L_g,\qquad
 V=\|(I-\mathsf P)L\|_2^2
   =1-\sum_g\|L_g\|_2^2.
 \tag{750.1}
$$
For root fidelity $F=\|\sqrt\rho\sqrt{\bar\rho}\|_1$,
$$
 1-V\leq F\leq(1-V)^{1/4},\qquad
 \frac V4\leq1-F\leq V.
 \tag{750.2}
$$
Consequently, with $d(A,B)=\frac12\|A-B\|_1$,
$$
 1-(1-V)^{N/4}
 \leq d(\rho^{\otimes N},\bar\rho^{\otimes N})
 \leq\sqrt{1-(1-V)^{2N}}
 \leq\min\{1,\sqrt{2NV}\}.
 \tag{750.3}
$$
For any sequence of such data and positive integers $N$, the error of the specified decoder $D^{\otimes N}$ tends to zero if and only if $NV\to0$. The constants $1/4$ and $1$ in (750.2) are both asymptotically sharp within physical retained-qubit experiments.

**Proof.** The formula for $\mathsf P$ follows by orthogonal projection onto the unit vector $(\sqrt{a_j})_{j\in g}$ in each cell. Put $K=\sqrt{\bar\rho}$. By (744.5),
$$
 K_{jj}=\sqrt{a_j}\sqrt{R_g},\qquad K_{ij}=0\quad(i\ne j),
$$
so $K\in\operatorname{ran}\mathsf P$. Operator Cauchy–Schwarz and positivity of the principal blocks of $L^2=\rho$ give
$$
 0\leq L_g^2
 \leq\sum_{j\in g}L_{jj}^2
 \leq\sum_{j\in g}(L^2)_{jj}=R_g.
 \tag{750.4}
$$
Here $L_g\geq0$, since every $L_{jj}\geq0$. Operator monotonicity of the square root therefore implies $L_g\leq\sqrt{R_g}$, and hence $K\geq\mathsf PL\geq0$.

Set $\alpha=\operatorname{Tr}LK$. Orthogonality, the preceding order relation, and Hilbert–Schmidt Cauchy–Schwarz imply
$$
 1-V=\operatorname{Tr}(\mathsf PL)^2
 \leq\operatorname{Tr}(\mathsf PL)K=\alpha
 \leq\|\mathsf PL\|_2\|K\|_2=\sqrt{1-V}.
 \tag{750.5}
$$
Certainly $F\geq\alpha$. Choose a unitary $U$ attaining $|\operatorname{Tr}LKU|=F$, extending a polar partial isometry on the kernel if necessary. Factoring the trace into two Hilbert–Schmidt factors gives
$$
 \begin{aligned}
 F^2
 &=\left|\operatorname{Tr}
 (\rho^{1/4}\bar\rho^{1/4})
 (\bar\rho^{1/4}U\rho^{1/4})\right|^2\\
 &\leq\operatorname{Tr}LK\,
       \operatorname{Tr}L U^*KU
 \leq\alpha.
 \end{aligned}
 \tag{750.6}
$$
The last step uses $\|L\|_2=\|K\|_2=1$. Combining (750.5)–(750.6) proves the first pair of bounds in (750.2). The second follows from $(1-V)^{1/4}\leq1-V/4$. Tensor multiplicativity of root fidelity and $1-F\leq d\leq\sqrt{1-F^2}$ prove (750.3). Its lower bound is at least $1-e^{-NV/4}$, proving necessity of $NV\to0$; its upper bound proves sufficiency.

For sharpness take $R=E=\mathbb C^2$, merge both environmental labels, and use the faithful reference
$$
 \sigma_t=\frac{I_R}{2}\otimes
       \operatorname{diag}(1-t^2,t^2),\qquad 0<t<1/4.
$$
Define
$$
 q_t=(1-t)\sqrt{1-t^2}+t^2,\qquad
 r_t=(1-t)(1-t^2)+t^3.
$$
For $\rho_t^-=(I_R/2)\otimes|\psi_t\rangle\langle\psi_t|$, where
$|\psi_t\rangle=\sqrt{1-t}|0\rangle+\sqrt t|1\rangle$, direct evaluation of (750.1) and the fidelity gives
$$
 1-V_t^-=q_t^2,\qquad (F_t^-)^2=r_t,
 \qquad
 V_t^-=2t+O(t^2),\quad 1-F_t^-=t/2+O(t^2).
$$
Thus $(1-F_t^-)/V_t^-\to1/4$. For the diagonal source
$$
 \rho_t^+=(1-t)|00\rangle\langle00|+t|11\rangle\langle11|,
$$
the same reference and actual encoder give
$$
 1-V_t^+=r_t,\qquad F_t^+=q_t,
 \qquad V_t^+=t+O(t^2),\quad 1-F_t^+=t+O(t^2),
$$
so $(1-F_t^+)/V_t^+\to1$. In both cases $\bar\rho_t$ is the actual ordinary return for the retained partial trace, and both retained marginals have rank two. $\square$

The equivalence in Theorem 750.1 concerns this matched product decoder. It is not a lower bound on all common collective reverse channels. The distinction is already substantive in §§691, 694, 709, 721 and 725, and will be exact again in §753.

## 751. Coherent root variance, true entropy and finite output dimension

**Theorem 751.1 (exact support and entropy accounting).** In the setting of Theorem 750.1, no positive lower bound on the source eigenvalues is required. One has
$$
 \operatorname{supp}\rho\subseteq\operatorname{supp}\bar\rho,
 \qquad
 \Delta-\Delta_C=D(\rho\Vert\bar\rho).
 \tag{751.1}
$$
In particular, the expression in (745.4) is exactly $D(\rho\Vert\bar\rho)$, including the pinching charge $D(\rho\Vert\rho^d)$. The following are equivalent:
$$
 \Delta=\Delta_C,qquad \rho=\bar\rho,qquad V=0.
 \tag{751.2}
$$

**Proof.** Positivity gives $\operatorname{supp}\rho\subseteq\operatorname{supp}\rho^d$, for example by the finite pinching inequality. Also $X_j\leq R_g$ for every $j\in g$. Since $a_j>0$ and $\bar\rho_{jj}=a_jR_g$, these facts prove the support inclusion in (751.1).

All logarithmic expectations below are consequently finite on their relevant supports. Within a cell the block logarithms obey
$$
 \log(a_jR_g)-\log(w_j\eta_a)
 =\log R_g-\log(W_g\eta_a).
$$
This is a difference of logarithms; commutation of $R_g$ and $\eta_a$ is unnecessary. Summing its expectation against $X_j$ gives
$$
 \begin{aligned}
 D(\rho\Vert\sigma)-D(\rho\Vert\bar\rho)
 &=\sum_g\operatorname{Tr}R_g
             \bigl(\log R_g-\log(W_g\eta_a)\bigr)\\
 &=D(\rho_C\Vert\sigma_C).
 \end{aligned}
$$
Subtracting the unchanged retained term $D(P\Vert Q)$ proves (751.1). Expanding $D(\rho\Vert\bar\rho)$ first across the label pinching and then across each cell gives precisely (745.4). Equality in relative entropy gives $\rho=\bar\rho$, while (750.2) gives the equivalence with $V=0$. $\square$

The support conventions cover the boundary exactly. A zero reference eigenvalue is omitted, since a supported source has no component there. A positive-reference label with $X_j=0$ is retained in the cell weights: its decoded block may become positive when another label in that cell has nonzero source mass. If $R_g=0$, all source diagonal blocks in that cell, and all their cross blocks, vanish; the entire cell contributes zero. Singular $\eta_a$ are treated on their supports. None of these cases requires $\operatorname{supp}\bar\rho\subseteq\operatorname{supp}\rho$ or finiteness of $D(\bar\rho\Vert\rho)$.

**Theorem 751.2 (coherent root variance and a floor-free dimension criterion).** Put
$$
 S_j=\frac{L_{jj}}{\sqrt{w_j}},\qquad
 S_g=\sum_{j\in g}\frac{w_j}{W_g}S_j,\qquad
 \Gamma=\sum_{i\ne j}\|L_{ij}\|_2^2.
$$
The sum defining $\Gamma$ uses ordered pairs, including different types. Then
$$
 V=\Gamma+\sum_g\sum_{j\in g}w_j\|S_j-S_g\|_2^2.
 \tag{751.3}
$$
Suppose $\Delta>0$. Choose any Hermitian baseline $S_a^0$ supported on $\eta_a$, and at most $J$ Hermitian centers $c_{a,\ell}$ per type. Define
$$
 Z_j=\frac{S_j-S_a^0}{\sqrt\Delta},\qquad
 d_j=\min_{1\leq\ell\leq J}\|Z_j-c_{a,\ell}\|_2,\qquad
 U_{\rm r}(s)=\sum_jw_jd_j^2\mathbf1_{\{d_j>s\}}.
 \tag{751.4}
$$
For every $s,\varepsilon>0$, there is a partition, implemented by the same Kraus construction as §744, such that
$$
 \frac V\Delta\leq
 h:=\frac\Gamma\Delta+\varepsilon^2+U_{\rm r}(s),\qquad
 \dim E'\leq rkJ\left[
 \left\lceil\left(1+\frac{2s}{\varepsilon}\right)^{4k^2}\right\rceil+1
 \right].
 \tag{751.5}
$$
Both retained marginals and the recomputed ordinary benchmark are preserved exactly, and $D$ returns the reference and benchmark exactly.

**Proof.** Orthogonality of all matrix blocks, followed by the weighted variance identity in each cell, proves (751.3). Each $S_j$ is Hermitian on $\operatorname{supp}\eta_a$, a real Hilbert space of dimension at most $(2k)^2$. Assign labels to nearest centers, breaking ties consistently. Cover the radius-$s$ ball of displacements about each center by an $\varepsilon$-net with at most $(1+2s/\varepsilon)^{4k^2}$ points. Use the resulting central cells and one tail cell per center. The center plus the net point is a representative for a central cell; the center itself is a tail representative. Since a weighted mean minimizes squared distance,
$$
 \sum_g\sum_{j\in g}w_j\|Z_j-Z_g\|_2^2
 \leq\varepsilon^2+U_{\rm r}(s).
$$
Equation (751.3) and the count of occupied cells give (751.5). The channels are actual label grouping and weighted splitting, so (744.3)–(744.5) apply without alteration. $\square$

For the intrinsic form of this distortion, let $L^0$ have $j$-block $\sqrt{w_j}S_a^0$ and zero cross blocks, and put $A=(L-L^0)/\sqrt\Delta$. Since $L^0\in\operatorname{ran}\mathsf P$,
$$
 \frac V\Delta
 =\|(I-\mathsf P)A\|_2^2
 =\|A\|_2^2-\|\mathsf PA\|_2^2
 =\frac\Gamma\Delta+
       \sum_g\sum_{j\in g}w_j\|Z_j-Z_g\|_2^2.
 \tag{751.6}
$$
Thus for a prescribed sequence of partitions, vanishing matched product error and $\liminf N\Delta>0$ force this normalized distortion to vanish. Conversely, it suffices when $N\Delta$ is bounded. The moving-center tail hypothesis is a sufficient construction of small distortion; it is not asserted to be necessary.

There are two simultaneous quantitative consequences. First, (750.2) gives
$$
 \|\rho-\bar\rho\|_1\leq2\sqrt{2V},\qquad
 d(\rho^{\otimes N},\bar\rho^{\otimes N})
 \leq\min\{1,\sqrt{2Uh}\}quad(N\Delta\leq U).
 \tag{751.7}
$$
Second, fix the strict-score margin of §743 and write
$\gamma_\eta=\sqrt{6+\eta}-\sqrt{6+\eta/2}$. If
$$
 e^2>(6+\eta)\Delta>0,\qquad h\leq\gamma_\eta^2/8,
 \tag{751.8}
$$
then $e_C\geq e-2\sqrt{2V}>\sqrt{6+\eta/2}\sqrt\Delta$. Equality in data processing excludes $\Delta_C=0$, so the actual compressed score satisfies $e_C^2/\Delta_C>6+\eta/2$.

In particular, for a family with fixed $r,k,J$, the conditions
$$
 \Gamma_n/\Delta_n\longrightarrow0,\qquad
 \lim_{s\to\infty}\sup_n U_{{\rm r},n}(s)=0
 \tag{751.9}
$$
give, for each prescribed $\zeta>0$, finite $U>0$ and fixed strict-score margin, one finite dimension bound with simultaneous source reverse error at most $\zeta$ for all $N\Delta_n\leq U$ and all sufficiently large $n$, while preserving that score margin as in (751.8). Choose $h\leq\min\{\zeta^2/(2U),\gamma_\eta^2/8\}$ in (751.5). No source floor appears. The dimension may depend on the desired error; a single fixed dimension with vanishing error is not claimed. This positive criterion does not remove the need for a substantive tail assumption highlighted by §748.

## 752. A physical two-by-two separation at an opening source support

**Theorem 752.1 (collision control does not replace root control).** Let $R=E=\mathbb C^2$, use the retained partial trace as the original channel, and take $\sigma=I_4/4$. In environmental block order let
$$
 (\rho_t)_{00}=\operatorname{diag}(1/2-t,t),\qquad
 (\rho_t)_{11}=\operatorname{diag}(1/2,0),\qquad
 (\rho_t)_{01}=0,\qquad 0<t<1/4.
 \tag{752.1}
$$
Merge the two environmental labels. Then, exactly,
$$
 P_t=\operatorname{diag}(1-t,t),\qquad Q=I_R/2,\qquad
 C\rho_t=CY_t=Y_{C,t}=P_t,
$$
$$
 Y_t=\bar\rho_t=P_t\otimes I_E/2,\qquad
 \Delta_{C,t}=0.
 \tag{752.2}
$$
The defect, true loss and lost root energy are
$$
 \begin{aligned}
 E_{C,t}&=4t^2,\\
 \Delta_t
 &=t\log2+(1/2-t)\log(1-2t)-(1-t)\log(1-t)\\
 &=t\log2+O(t^2),\\
 V_t&=\frac t2+
       \frac12\left(\sqrt{1/2-t}-\sqrt{1/2}\right)^2
     =\frac{1-\sqrt{1-2t}}2.
 \end{aligned}
 \tag{752.3}
$$
Hence
$$
 \frac{E_{C,t}}{\Delta_t}\longrightarrow0,
 \qquad
 \frac{V_t}{\Delta_t}\longrightarrow\frac1{2\log2}>0.
 \tag{752.4}
$$
The same separation holds with a source faithful on the full physical product at every $t$.

**Proof.** The reference has the structure of §744 with one type, $F_a=\mathbb C$, $\eta_a=I_R/2$, and $w_0=w_1=1/2$. Thus $C$ discards the environment and $D$ inserts a fair environmental label. Computing the ordinary return from the actual $P_t,Q,\sigma$ gives (752.2).

The four diagonal entries of $\rho_t-Y_t$ are $-t/2,t/2,t/2,-t/2$. Since $Q_\sigma(H)=4\|H\|_2^2$, (745.2) gives $E_{C,t}=4t^2$. Directly subtracting $D(P_t\Vert I_R/2)$ from $D(\rho_t\Vert I_4/4)$ gives the displayed $\Delta_t$. Equivalently it is exactly $D(\rho_t\Vert Y_t)$ by (751.1). For the two-label root projection,
$$
 V_t=\frac12\|(\sqrt{\rho_t})_{00}
                         -(\sqrt{\rho_t})_{11}\|_2^2,
$$
which gives (752.3) and then (752.4).

For an explicit strictly positive version, replace only the rare retained-coordinate masses by
$$
 (\rho_t^{\rm f})_{00}=\operatorname{diag}(1/2-t,t-t^2),
 \qquad
 (\rho_t^{\rm f})_{11}=\operatorname{diag}(1/2,t^2).
 \tag{752.5}
$$
Every diagonal entry is positive, and its retained marginal is still exactly $P_t$. Consequently (752.2) remains exact with the same actual $Y_t,Y_{C,t}$, not a frozen surrogate. Writing $H_2(t)=-t\log t-(1-t)\log(1-t)$, direct calculation gives
$$
 \begin{aligned}
 \Delta_t^{\rm f}&=\Delta_t-tH_2(t)\sim t\log2,\\
 E_{C,t}^{\rm f}&=4t^2(1-2t+2t^2),\\
 V_t^{\rm f}&=V_t-t\sqrt{t-t^2}\sim t/2,\\
 d(\rho_t^{\rm f},\rho_t)&=t^2.
 \end{aligned}
 \tag{752.6}
$$
This proves the faithful separation as well. Its best source floor relative to $\sigma$ is $4t^2$, which tends to zero. $\square$

This is a counterexample to removing the common floor from §747 while retaining only $E_C=o(\Delta)$. It does not contradict §747 itself or the root criterion of §750. It is also outside the strict-super-six class: in (752.1), $e_t=2t$ and $e_t^2/\Delta_t\to0$.

## 753. Exact critical reverse deficiency and an attaining collective decoder

**Theorem 753.1 (the three-label Poisson limit).** For the actual physical experiment of §752, let $t\downarrow0$ and $Nt\to\nu\in(0,\infty)$. Then
$$
 d(\rho_t^{\otimes N},Y_t^{\otimes N})
 \longrightarrow1-e^{-\nu/2}.
 \tag{753.1}
$$
Define the common reverse deficiency, in half trace norm, by
$$
 \delta_N(t)=\inf_{\mathcal K\ {\rm CPTP}}
 \max_{X\in\{\rho_t,\sigma,Y_t\}}
 d\!\left(\mathcal K((CX)^{\otimes N}),X^{\otimes N}\right).
 \tag{753.2}
$$
The infimum allows all collective joint reverse channels and uses one channel for all three labels. Its exact limit is
$$
 \delta_N(t)\longrightarrow\frac{1-e^{-\nu/2}}2.
 \tag{753.3}
$$
An explicit physical decoder attains this limit. Equivalently, if $N\Delta_t\to\lambda\in(0,\infty)$, the two limits are $1-e^{-\lambda/(2\log2)}$ and $(1-e^{-\lambda/(2\log2)})/2$. All these conclusions also hold for the faithful source (752.5), with its true loss $\Delta_t^{\rm f}$.

**Proof.** All states here are diagonal, so their half trace distances are total variations of their physical joint laws. Conditional on retained value $0$, the source environmental probabilities are
$$
 \left(\frac{1/2-t}{1-t},\frac{1/2}{1-t}\right)
 =\left(\frac12-\frac{t}{2(1-t)},
         \frac12+\frac{t}{2(1-t)}\right).
$$
Replace this conditional law by a fair coin, leaving the retained law $P_t$ and the deterministic first environmental label at retained value $1$ unchanged. Call the resulting state $\widetilde\rho_t$. Relative entropy bounded by the classical chi-square divergence gives
$$
 D(\rho_t\Vert\widetilde\rho_t)
 \leq\frac{t^2}{1-t},\qquad
 d(\rho_t^{\otimes N},\widetilde\rho_t^{\otimes N})
 \leq\epsilon_{N,t}:=\sqrt{\frac{Nt^2}{2(1-t)}}\longrightarrow0.
 \tag{753.4}
$$
The second inequality is Pinsker's inequality with natural logarithms.

The retained string has the same law under $\widetilde\rho_t^{\otimes N}$ and $Y_t^{\otimes N}$. If it contains $K$ ones, the former has a deterministic environmental label at those $K$ positions, whereas the latter has independent fair labels there. Their other conditional environmental labels coincide. The conditional total variation is exactly $1-2^{-K}$. Averaging $K\sim\operatorname{Bin}(N,t)$ gives the finite identity
$$
 d(\widetilde\rho_t^{\otimes N},Y_t^{\otimes N})
 =\mathbb E(1-2^{-K})=1-(1-t/2)^N.
 \tag{753.5}
$$
The true distance differs from (753.5) by at most $\epsilon_{N,t}$, proving (753.1).

For the lower bound in (753.3), the compressed source and ordinary benchmark are exactly the same state $P_t^{\otimes N}$. Every common channel therefore gives the same output $\Omega_N$ on those two labels. The triangle inequality yields, at every finite $N,t$,
$$
 \delta_N(t)\geq\frac12d(\rho_t^{\otimes N},Y_t^{\otimes N}).
 \tag{753.6}
$$
This bound applies to arbitrary quantum outputs and all collective CPTP maps.

To attain the limit, measure the compressed retained string $x\in\{0,1\}^N$, preserve that classical string, and let $K(x)$ be its number of ones. On the event $K(x)\leq N/4$, draw one fair global coin. On its first outcome prepare the whole environmental string from the actual conditional law of $\rho_t^{\otimes N}$ given $x$; on its second prepare it from the conditional law of $Y_t^{\otimes N}$ given $x$. In the first branch the environmental labels are independent with the biased probabilities above at retained zeros and the first label deterministically at retained ones. In the second branch they are all fair. The single coin mixes the two whole conditional laws. On $K(x)>N/4$, prepare independent fair environmental labels. These measurement and preparation rules define one CPTP channel $\mathcal K_{N,t}$ on every input.

If the sparse branch were used on every string, the output on $P_t^{\otimes N}$ would be the exact midpoint
$$
 M_N=\tfrac12(\rho_t^{\otimes N}+Y_t^{\otimes N}).
$$
Switching to the dense branch changes that output by at most
$$
 \alpha_{N,t}=\Pr_{\operatorname{Bin}(N,t)}(K>N/4)\leq4t.
$$
Thus each source or benchmark reconstruction error is at most $d(\rho_t^{\otimes N},Y_t^{\otimes N})/2+4t$. On the reference input $(I_R/2)^{\otimes N}$ the dense branch is precisely the correct reference conditional preparation. Its error is at most
$$
 \beta_N=\Pr_{\operatorname{Bin}(N,1/2)}(K\leq N/4)
 \leq4/N,
$$
by Chebyshev's inequality. Consequently
$$
 \frac12d(\rho_t^{\otimes N},Y_t^{\otimes N})
 \leq\delta_N(t)
 \leq\max\left\{
 \frac12d(\rho_t^{\otimes N},Y_t^{\otimes N})+4t,\frac4N
 \right\}.
 \tag{753.7}
$$
Equations (753.1) and (753.7) prove the exact limiting optimum and its attainment by the displayed decoder. This reverse channel uses the retained string and is allowed joint authority; no environment-only claim is involved. The matched environmental product decoder instead returns $Y_t^{\otimes N}$ on the source and has the larger limit (753.1).

Finally, (752.6) and the tensor triangle inequality give
$$
 d((\rho_t^{\rm f})^{\otimes N},\rho_t^{\otimes N})\leq Nt^2\longrightarrow0.
$$
The compressed three-label experiment, reference and ordinary benchmark are exactly unchanged. Thus both its pair distance and its optimal common deficiency differ from the supported versions by at most $Nt^2$; the same decoder attains the limit. Since $\Delta_t^{\rm f}/t\to\log2$, the stated true-loss parametrization also follows. $\square$

These proofs extend the actual cell experiment of §§743–749. They retain its benchmark and Umegaki loss throughout. A local in-memory replay checked 45 exact rational identities for the two quadratic defects in §752, the faithful perturbation distance, and the finite binomial identity (753.5); the general support, entropy, fidelity, dimension and limit assertions are proved above. The positive compression statement remains conditional on the root tail hypothesis and, for score transfer, on an actual strict-super-six input. No existence of such an input or solution of unrestricted compression is asserted.

## 追加锚（本行以下为增补区）

## 754. The sharp entropy envelope for actual cell decoding

Use the structured reference and actual cell channels $C,D$ of §§744–751. Write $\bar\rho=DC\rho$, let $\mathsf P$ be the root projection of (750.1), and put
$$
 d=\Delta-\Delta_C=D(\rho\Vert\bar\rho),\qquad
 V=\|(I-\mathsf P)\sqrt\rho\|_2^2,\qquad
 \tau_N=\tfrac12\|\rho^{\otimes N}-\bar\rho^{\otimes N}\|_1.
 \tag{754.1}
$$
All logarithms are natural. The identity for $d$ includes the coherence charge in (745.4). Indeed, finite pinching gives $\operatorname{supp}\rho\subseteq\operatorname{supp}(\bigoplus_jX_j)$, and $X_j\leq R_{g(j)}$ gives $\operatorname{supp}\rho\subseteq\operatorname{supp}\bar\rho$. Taking the expectation of $\log\bar\rho-\log\sigma$ cell by cell gives $D(C\rho\Vert C\sigma)$, proving (754.1) after cancellation of the retained entropy term.

**Theorem 754.1 (sharp entropy envelope).** Every such finite datum satisfies
$$
 0\leq V\leq1-e^{-d}\leq d.
 \tag{754.2}
$$
For every prescribed finite $d\geq0$, the upper envelope $1-e^{-d}$ is attained by supported physical states. It is also the supremum among faithful two-qubit product states with that exact value of $d$ and with fixed distinct faithful retained marginals.

**Proof.** Choose complete orthonormal spectral resolutions $\rho=\sum_i p_i|u_i\rangle\langle u_i|$ and $\bar\rho=\sum_jq_j|v_j\rangle\langle v_j|$. Define the finite overlap laws
$$
 a_{ij}=p_i|\langle u_i,v_j\rangle|^2,\qquad
 b_{ij}=q_j|\langle u_i,v_j\rangle|^2,\qquad
 A=\sum_{ij}\sqrt{a_{ij}b_{ij}}=\operatorname{Tr}\sqrt\rho\sqrt{\bar\rho}.
 \tag{754.3}
$$
Both laws have total mass one. Support inclusion gives $a_{ij}=0$ whenever $b_{ij}=0$. Expanding the two spectral logarithms gives $D(a\Vert b)=d$. Jensen's inequality under $a$, restricted to its positive atoms, gives
$$
 \log A=\log\mathbb E_a\exp\!\left(-\tfrac12\log(a/b)\right)\geq-d/2.
 \tag{754.4}
$$
For completeness, the cell geometry gives $K=\sqrt{\bar\rho}\in\operatorname{ran}\mathsf P$ and $K\geq\mathsf P\sqrt\rho\geq0$: in a cell, $(\sum_j\sqrt{w_j/W_g}(\sqrt\rho)_{jj})^2\leq R_g$, followed by operator monotonicity of the square root. Projection orthogonality and Hilbert–Schmidt Cauchy–Schwarz therefore give
$$
 1-V\leq A=\langle\mathsf P\sqrt\rho,K\rangle\leq\sqrt{1-V}.
 \tag{754.5}
$$
Combining $A^2\geq e^{-d}$ with (754.5) proves (754.2). We shall also use the exact overlap Hellinger quantity
$$
 H^2=\sum_{ij}(\sqrt{a_{ij}}-\sqrt{b_{ij}})^2=2(1-A),\qquad
 V\leq H^2\leq2V.
 \tag{754.6}
$$
The lower bound follows from $2(1-\sqrt{1-V})\geq V$, and the upper bound follows from $A\geq1-V$.

Here is a physical attaining family. Write $B(p)=\operatorname{diag}(1-p,p)$ and fix
$$
 P=\operatorname{diag}(3/4,1/4),\quad Q=\operatorname{diag}(1/4,3/4),\quad
 \rho=P\otimes B(p),\quad\sigma=Q\otimes B(w),\quad C=\operatorname{Tr}_E.
 \tag{754.7}
$$
The original retained channel is also $\operatorname{Tr}_E$, and the environmental encoder merges both labels. Direct substitution in the ordinary Petz formula gives $Y=\bar\rho=P\otimes B(w)$, $\Delta_C=0$, and
$$
 d=D(B(p)\Vert B(w)),\qquad
 V=1-\left(\sqrt{pw}+\sqrt{(1-p)(1-w)}\right)^2.
 \tag{754.8}
$$
For $d>0$, take $p=1$ and $w=e^{-d}$. The reference is faithful, the source is supported on it, and (754.8) gives equality in (754.2). For faithful approximation at the same exact $d$, let $p\uparrow1$ and choose the unique $w(p)\in(0,p)$ with $D(B(p)\Vert B(w(p)))=d$. Existence and uniqueness follow from the endpoint values $+\infty,0$ and
$$
 \frac{\partial}{\partial w}D(B(p)\Vert B(w))=\frac{w-p}{w(1-w)}<0.
$$
These roots satisfy $w(p)\to e^{-d}$. Indeed, a limit at zero forces the entropy to diverge, and a limit at one gives $D(B(p)\Vert B(w))\leq p\log(p/w)\to0$ because $w<p$. Every interior subsequential limit solves $-\log w=d$. Formula (754.8) now proves convergence to the envelope. At $d=0$, choose $p=w=1/2$, giving faithful states and $V=0$. $\square$

## 755. An exact spectral tail criterion for entropy preservation

For the overlap laws (754.3), put $s_{ij}=a_{ij}/b_{ij}$ on $b_{ij}>0$ and $\phi(s)=s\log s-s+1$, with $\phi(0)=1$. For $M>0$ define
$$
 T_M=\sum_{b_{ij}>0}b_{ij}\phi(s_{ij})\mathbf1_{\{s_{ij}>e^M\}},\qquad
 c_M=\max_{0\leq s\leq e^M}\frac{\phi(s)}{(\sqrt s-1)^2}.
 \tag{755.1}
$$
The quotient has its continuous value $2$ at $s=1$, so $c_M<\infty$. Atoms with $b_{ij}=0$ contribute zero throughout.

**Theorem 755.1 (necessary and sufficient spectral tail condition).** For any triangular sequence of actual cell data indexed by $N\to\infty$,
$$
 Nd_N\longrightarrow0
 \quad\Longleftrightarrow\quad
 \tau_N\longrightarrow0\quad\text{and}\quad
 \lim_{M\to\infty}\limsup_{N\to\infty}NT_{M,N}=0.
 \tag{755.2}
$$
For every fixed $M>0$, the right side can equivalently be replaced by $\tau_N\to0$ together with $NT_{M,N}\to0$.

**Proof.** Normalization of the two overlap laws gives
$$
 d=\sum_{b_{ij}>0}b_{ij}\phi(s_{ij}),\qquad
 H^2=\sum_{b_{ij}>0}b_{ij}(\sqrt{s_{ij}}-1)^2.
$$
Splitting at $e^M$ and using (754.6) gives the finite bounds
$$
 T_M\leq d\leq c_MH^2+T_M\leq2c_MV+T_M.
 \tag{755.3}
$$
The matched criterion of Theorem 750.1 follows from its explicit inequalities
$$
 1-(1-V)^{N/4}\leq\tau_N\leq\sqrt{1-(1-V)^{2N}}\leq\sqrt{2NV}.
 \tag{755.4}
$$
Thus $\tau_N\to0$ is equivalent to $NV_N\to0$. If $Nd_N\to0$, (754.2) and $T_M\leq d$ prove every asserted condition. Conversely, matched convergence and (755.3) imply $\limsup_NNd_N\leq\limsup_NNT_{M,N}$ for each fixed $M$. Letting $M\to\infty$ proves (755.2). The same inequality proves sufficiency of the fixed-threshold formulation. Its necessity again follows from $T_M\leq d$. $\square$

These spectral ratios compare the source with its actual decoded source. The overlap laws are auxiliary finite probability laws determined by the two spectral resolutions. The identities above include coherent sources and singular supports. Section 756 supplies faithful examples in which every fixed positive spectral tail carries the entire limiting entropy charge.

## 756. The full triangular region and the actual three-label deficiency

**Theorem 756.1 (attainable region and collective limits).** The set of finite limits of $(Nd_N,NV_N)$ for actual cell families is exactly
$$
 \mathcal A=\{(\lambda,z):0\leq\lambda<\infty,\ 0\leq z\leq\lambda\}.
 \tag{756.1}
$$
Every point is attained within the faithful two-qubit family (754.7), with its fixed $P,Q$ and three distinct physical labels $\rho_N,\sigma_N,Y_N$. For this family define
$$
 \delta_N=\inf_{\mathcal K\ {\rm CPTP}}\max_{X\in\{\rho_N,\sigma_N,Y_N\}}
 \tfrac12\|\mathcal K((CX)^{\otimes N})-X^{\otimes N}\|_1.
 \tag{756.2}
$$
Then, for all $p_N,w_N\in(0,1)$,
$$
 \tau_N=\operatorname{TV}(\operatorname{Bin}(N,p_N),\operatorname{Bin}(N,w_N)),\qquad
 \tfrac12\tau_N\leq\delta_N\leq\tfrac12\tau_N+e^{-N/8}.
 \tag{756.3}
$$

**Proof of the region and its realizations.** Necessity follows from $0\leq NV\leq Nd$ in (754.2). In (754.7), the retained tensor factors of $\rho_N$ and $Y_N$ coincide. Their environmental laws conditional on their success counts are both uniform, proving the equality in (756.3).

Suppose first that $\lambda>0$, $0<z<\lambda$, and $z/\lambda\ne1/2$. The continuous function
$$
 R(x)=\frac{(\sqrt x-1)^2}{x\log x-x+1},\qquad
 R(0+)=1,\quad R(1)=1/2,\quad R(+\infty)=0
 \tag{756.4}
$$
provides $x\in(0,\infty)\setminus\{1\}$ with $R(x)=z/\lambda$, by the intermediate value theorem on $(0,1)$ or $(1,\infty)$. Set $b=\lambda/\phi(x)$, $a=xb$, $p_N=a/N$, and $w_N=b/N$ for sufficiently large $N$. Taylor expansion of the complementary probabilities gives
$$
 Nd_N\longrightarrow a\log(a/b)+b-a=\lambda,\qquad
 NV_N\longrightarrow(\sqrt a-\sqrt b)^2=z.
 \tag{756.5}
$$
Each binomial law converges in total variation to its Poisson law. To see this directly, its mass at each fixed integer $k$ converges to $e^{-a}a^k/k!$ or $e^{-b}b^k/k!$, and Markov's inequality bounds the tail above $K$ by $a/(K+1)$ or $b/(K+1)$ uniformly in $N$. Finite truncation followed by $K\to\infty$ proves the claim. Consequently,
$$
 \tau_N\longrightarrow\operatorname{TV}(\operatorname{Poi}(a),\operatorname{Poi}(b)),\qquad
 \delta_N\longrightarrow\tfrac12\operatorname{TV}(\operatorname{Poi}(a),\operatorname{Poi}(b)).
 \tag{756.6}
$$
For the upper edge $z=\lambda>0$, take $p_N=N^{-2}$ and $w_N=\lambda/N$. Formula (754.8) gives $(Nd_N,NV_N)\to(\lambda,\lambda)$. The source count converges in total variation to a point mass at zero, and the other count converges to $\operatorname{Poi}(\lambda)$. Thus $\tau_N\to1-e^{-\lambda}$ and $\delta_N\to(1-e^{-\lambda})/2$.

For the lower edge $z=0<\lambda$, take $p_N=N^{-2}$ and $w_N=N^{-2}e^{-\lambda N}$. The rare entropy term is exactly $p_N\log(p_N/w_N)=\lambda/N$, and the complementary term is $O(N^{-2})$. Also $V_N\leq(\sqrt{p_N}-\sqrt{w_N})^2+(\sqrt{1-p_N}-\sqrt{1-w_N})^2=O(N^{-2})$. Hence $(Nd_N,NV_N)\to(\lambda,0)$. A union bound gives $\tau_N\leq N(p_N+w_N)\to0$, so $\delta_N\to0$. For every fixed $M>0$, the rare ratio is eventually above $e^M$ and the complementary ratio is below one. Therefore
$$
 T_{M,N}=p_N\lambda N-p_N+w_N,\qquad NT_{M,N}\longrightarrow\lambda.
 \tag{756.7}
$$
At $(\lambda,z)=(0,0)$, choose $p_N=N^{-2}$ and $w_N=2N^{-2}$. Direct expansion gives $Nd_N,NV_N\to0$, and the same union bound gives $\tau_N,\delta_N\to0$.

For the remaining line $z=\lambda/2$ with $\lambda>0$, take $w_N=1/2$ and $p_N=1/2+s_N$, where $s_N=\sqrt{\lambda/(2N)}$. Then
$$
 d_N=2s_N^2+O(s_N^4),\qquad
 V_N=\frac{1-\sqrt{1-4s_N^2}}2=s_N^2+O(s_N^4).
 \tag{756.8}
$$
The count likelihood ratio increases strictly with the count $k$ and equals one at the real threshold $k=Nc(s_N)$, where
$$
 c(s)=\frac{-\log(1-2s)}{\log(1+2s)-\log(1-2s)}=\frac12+\frac s2+O(s^2).
$$
Choose the next integer threshold. Its standardized positions under the fair and biased laws tend respectively to $\sqrt{\lambda/2}$ and $-\sqrt{\lambda/2}$. The binomial central limit theorem for parameters tending to $1/2$ applies because the variances grow linearly and the centered summands are bounded. Subtracting the two upper-tail probabilities gives, with $\Phi$ the standard normal distribution function,
$$
 \tau_N\longrightarrow2\Phi(\sqrt{\lambda/2})-1,\qquad
 \delta_N\longrightarrow\Phi(\sqrt{\lambda/2})-\tfrac12.
 \tag{756.9}
$$
Every construction has $0<p_N,w_N<1$ and $p_N\ne w_N$ eventually. Choose any distinct interior probabilities for the finitely many earlier indices. All states remain faithful, the retained marginals remain exactly $P,Q$, and the ordinary benchmark remains the actual $Y_N$ in (754.8).

**Proof of the common reverse bounds and their attainment.** Since $C\rho_N=CY_N=P$, every common reverse channel has the same output on the source and benchmark inputs. The triangle inequality gives $\delta_N\geq\tau_N/2$ for arbitrary quantum outputs.

An attaining asymptotic channel measures the retained string in its diagonal basis and preserves that string. Count its zeros. If the count exceeds $N/2$, attach the full environmental string with law $(B(p_N)^{\otimes N}+B(w_N)^{\otimes N})/2$. Implement this mixture by one fair coin selecting one of the two whole product laws. For the other retained strings, attach $B(w_N)^{\otimes N}$. This measurement and preparation rule defines one CPTP channel for all three labels.

Under $P^{\otimes N}$ the zero frequency has mean $3/4$, and under $Q^{\otimes N}$ it has mean $1/4$. Hoeffding's inequality bounds each classification error by $\varepsilon_N=e^{-N/8}$. Using the midpoint branch everywhere on the $P$ input would give exactly $(\rho_N^{\otimes N}+Y_N^{\otimes N})/2$, whose distance to each endpoint is $\tau_N/2$. Switching branches on a set of probability at most $\varepsilon_N$ increases either distance by at most $\varepsilon_N$. On the $Q$ input the environmental preparation agrees with the reference outside a set of probability at most $\varepsilon_N$. This proves (756.3), establishes all the deficiency limits above, and exhibits their common physical decoder. $\square$

The source conventions used here are §§742, 744–745 and 750–753 of Theory pin `29834186d9cae32dceaccd6dd56838b573cfa09d`. The checked main pin is `ed8db186920094d80f326bff59b0096234650e7d`, with mathlib `56a005855ea17e0b0958f73ec801ae140b0a1679`. These proofs concern the actual removed forward Umegaki loss, the specified matched cell decoder, and the physical three-label experiments defined above.

## 追加锚（本行以下为增补区）

## 757. Appendix · The credited sharp three-label recovered-reference problem

This appendix publishes and independently audits the prior local proof
*Sharp three-label ordinary Petz collective reverse deficiency*,
`petz-three-state-sharp-collective/proof.txt`, SHA-256
`ffe956dc2d073ee9f181f3e42f3a5b9307dcfbc7e82e763041a86d43578be93a`.
The sharp scalar solution, its preparation ranks and faithful transfer
belong to that proof. Continuation VII §611 already credits this local
result. Its earlier independent referee,
`petz-three-state-sharp-collective/independent-referee.txt`, SHA-256
`18c31d0101027316e44ac3abe6cc2c5bf9ae9391fd519631907275c878dd07dd`,
also derives the cubic coefficient below. Neither result is claimed as
new work of the present audit. Section 761 adds a uniform expansion
through fourth order and a corresponding moving physical transfer.

The source comparison uses Theory revision
`29834186d9cae32dceaccd6dd56838b573cfa09d`, main-repository revision
`ed8db186920094d80f326bff59b0096234650e7d`, and the latter's manifest
pin for Mathlib, `56a005855ea17e0b0958f73ec801ae140b0a1679`.
The main volume §§28–29 supplies the actual physical family, the
pair-floor threshold and earlier large-window bounds. Continuation I
§§121–125 studies the further support-opening parameter. The problem
solved here is its zero-opening case. The statements there that leave
the above-floor value open describe the results published there; the
separately credited local sharp proof supplies that value in the
zero-opening case. No positive-opening optimum is inferred from it.

**Convention and experiment.** Every norm and deficiency in
§§757–761 uses the **full trace norm**, including when compared with
the half-norm conventions in §§752–753 or VII §§602–610. Fix

$$
0<q<1,qquad 0<t\le q^2,qquad q\le\frac{1+t}{2},
\qquad
u=\frac{1+t}{2},\quad v=\frac{1-t}{2},\quad
h=\frac qu,\quad a_0=uv,\quad d=2\sqrt{a_0}.
\tag{757.1}
$$

In an orthonormal basis $(E,F,O)$ let

$$
\begin{aligned}
|p\rangle&=\sqrt h\,E+\sqrt{1-h}\,F,
&P&=|p\rangle\langle p|,\\
|z_\pm\rangle&=\sqrt u\,E\pm\sqrt v\,O,
&Q_\pm&=|z_\pm\rangle\langle z_\pm|.
\end{aligned}
\tag{757.2}
$$

The source's observed law is $(1,0)$ and **both** alternative laws
are $(q,1-q)$. Thus the exact common reverse deficiency is

$$
\delta_3(q,t)=\min_{A,B\text{ densities}}
\max\{\|A-P\|_1,\|W-Q_+\|_1,\|W-Q_-\|_1\},
\qquad W=qA+(1-q)B.
\tag{757.3}
$$

Indeed an arbitrary channel on these diagonal inputs is determined
there by its two density preparations $A,B$, and every such pair
extends to the CPTP channel

$$
\mathcal D(X)=\langle0|X|0\rangle A+
                  \langle1|X|1\rangle B.
\tag{757.4}
$$

There is one channel for all labels. These laws differ from the three
identical observed laws in VII §§602–610; its trine common-center
problem cannot replace (757.3).

Projection onto the target span, with a fixed density prepared on its
orthogonal complement, is a CPTP map fixing all targets. It cannot
increase the errors, so a space of dimension at most three suffices
and compactness gives a minimum. Let $U=\operatorname{diag}(1,1,-1)$.
Averaging the preparations under $U$ fixes $P$, exchanges $Q_\pm$,
and cannot increase the maximum error. Averaging the resulting states
with their entrywise conjugates makes them real. This last operation
uses positivity and norm invariance of conjugation on the states;
it does not require an antiunitary operation to be a quantum channel.
The resulting preparations still define the actual channel (757.4).
We may therefore use real even blocks on $(E,F)$ and odd scalars on
$O$, and write

$$
A=A_e\oplus\alpha,\qquad W=W_e\oplus\beta.
$$

For a pure density $R$ and a density $S$, $R-S$ has at most one
positive eigenvalue, because its quadratic form is nonpositive on
the orthogonal complement of the range of $R$. Its trace is zero.
Consequently, for $r\ge0$,

$$
\|R-S\|_1=2\lambda_{\max}(R-S),\qquad
\|R-S\|_1\le2r\ \Longleftrightarrow\ S+rI\succeq R.
\tag{757.5}
$$

Thus the constraints for error at most $2r$ are exactly

$$
A\succeq0,\quad\operatorname{Tr}A=1,\quad
W-qA\succeq0,\quad\operatorname{Tr}W=1,\quad
A+rI\succeq P,\quad W+rI\succeq Q_\pm.
\tag{757.6}
$$

These LMIs preserve the full trace norm; they are not a relaxation.

**Theorem 757.1 (floor and strict window).** The largest deficiency
of a two-label restriction is $d=\sqrt{1-t^2}$. Moreover

$$
\delta_3(q,t)=d
\quad\Longleftrightarrow\quad
2\sqrt{1-h}\le d.
\tag{757.7}
$$

When this holds, including equality, an attaining preparation is

$$
A=|E\rangle\langle E|,\qquad
B=\frac{(u-q)|E\rangle\langle E|+v|O\rangle\langle O|}{1-q}.
\tag{757.8}
$$

If (757.7) fails, then

$$
d<\delta_3(q,t)<\frac43,\qquad
q<\frac12,\quad v>\frac38,\quad a_0>\frac{15}{64}.
\tag{757.9}
$$

**Proof.** The common alternative reconstruction has error at least
$\|Q_+-Q_-\|_1/2=d$, attained for this pair by their midpoint.
A source–alternative pair can ignore its input and prepare its
midpoint, giving error $\sqrt{1-q}<d$, since $t^2\le q^4<q$.

Suppose a density $W$ is within $d$ of both alternatives. The
Hermitian contraction $K=|E\rangle\langle O|+|O\rangle\langle E|$,
zero on $F$, has alternative expectations $\pm d$.
The two norm tests force $\operatorname{Tr}KW=0$ and equality in
both tests. If $H=H_+-H_-$ saturates a Hermitian norm-one test $K$,
then the two nonnegative quantities
$\operatorname{Tr}(I-K)H_+$ and $\operatorname{Tr}(I+K)H_-$ vanish.
Its positive and negative parts are supported on the corresponding
$+1$ and $-1$ eigenspaces. Applied to the two contrasts, this confines
$W$ to $(E,O)$. There the two Euclidean Bloch balls of radius $d$
are tangent, giving the unique center
$W=u|E\rangle\langle E|+v|O\rangle\langle O|$.
The order $qA\preceq W$ confines $A$ to the same span. After the
parity average, $A=x|E\rangle\langle E|+(1-x)|O\rangle\langle O|$,
and direct diagonalization gives

$$
\|A-P\|_1=1-x+\sqrt{(1+x)^2-4xh}.
\tag{757.10}
$$

It is nonincreasing for $0\le x\le1$: the radicand minus
$(1+x-2h)^2$ is $4h(1-h)\ge0$, which bounds its derivative above
by zero; $h=1$ is immediate. Its minimum is $2\sqrt{1-h}$ at
$x=1$, which is feasible because $q\le u$. Compactness makes failure
of the criterion a strict excess above $d$.

The common preparation $(P+Q_++Q_-)/3$ has error less than $4/3$:
each distance to a different pure target is less than two, since
$q,t>0$. On $t=q^2$ the floor criterion is

$$
4(1-q)\le(1+q)(1+q^2)^2.
\tag{757.11}
$$

Its two sides are strictly decreasing and strictly increasing,
respectively, and have one crossing $q_*\in(0,1/2)$.
At fixed $q$, decreasing $t$ increases both $h$ and $d$, making the
floor criterion easier. Thus strict failure anywhere in (757.1)
implies $q<q_*<1/2$, whence $t<1/4$ and the remaining bounds in
(757.9). $\square$

## 758. Removing odd source mass and attaining the exact matrix mass bound

Work in the strict window, and put $r_0=\sqrt{a_0}$. It suffices to
analyze $r_0\le r\le2/3$ by Theorem 757.1.

**Lemma 758.1 (an even preparation loses no feasible error level).**
Every feasible pair in (757.6), after the preceding symmetry
reduction, can be replaced by one with

$$
\alpha=0,\qquad 0\le\beta\le v.
\tag{758.1}
$$

This is a replacement assertion within this window. It does not say
that every original feasible preparation has zero odd mass, or that
an optimum must be unique.

**Proof.** Testing the source difference with the odd projection
gives $2\alpha\le\|A-P\|_1\le2r$. Hence
$q\alpha<1/3<v$. The alternative LMI has odd pivot
$\beta+r-v>0$, strictly positive because its $E,O$ off-diagonal
$\sqrt{uv}$ is nonzero. Both signs have the same Schur complement:

$$
W_e\succeq C_r(\beta):=\operatorname{diag}(g-r,-r),
\qquad g=u+\frac{a_0}{\beta+r-v}.
\tag{758.2}
$$

If $\beta>v$, decrease it to $v$ and add
$(\beta-v)|E\rangle\langle E|$ to $W_e$.
For $\beta\ge v$,

$$
\left|\frac{dg}{d\beta}\right|
=\frac{a_0}{(\beta+r-v)^2}\le\frac{a_0}{r^2}\le1.
$$

Thus the added even mass dominates the increased requirement in
(758.2). The even block of $W-qA$ increases, and its new odd entry
is $v-q\alpha>0$. Its trace stays one. We may assume $\beta\le v$.

Set $R=W_e-qA_e\succeq0$. Then

$$
\operatorname{Tr}R=1-\beta-q+q\alpha\ge q\alpha,
\qquad 1-\beta-q\ge1-v-q>0.
$$

If $\alpha>0$, take $D=\alpha R/\operatorname{Tr}R$.
It is positive, has trace $\alpha$, and satisfies $qD\preceq R$.
Replace $A_e$ by $A_e+D$ and its odd entry by zero, leaving $W$
fixed. This preserves its trace, positivity and $W\succeq qA$.
The even source LMI increases, and its odd entry becomes $r\ge0$.
All three error bounds are therefore preserved. $\square$

Write the resulting normalized even source preparation as

$$
A_e=\frac{I_2+a_x\sigma_x+a_z\sigma_z}{2},\qquad
p=(s,k)=\bigl(2\sqrt{h(1-h)},2h-1\bigr),\quad e=(0,1).
$$

Its exact feasible set is the lens

$$
\mathcal L_r=\{a\in\mathbb R^2:|a|\le1,\ |a-p|\le2r\}.
\tag{758.3}
$$

The first condition is positivity, and the second is the source
trace-norm condition for two trace-one qubit states.

**Lemma 758.2 (the two matrix lower bounds are simultaneously
attained).** For Hermitian $M,C$ of the same size,

$$
\min_{X\succeq M,\ X\succeq C}\operatorname{Tr}X
=\operatorname{Tr}M+\operatorname{Tr}(C-M)_+,
\qquad X=M+(C-M)_+.
\tag{758.4}
$$

**Proof.** Put $H=C-M$ and let $\Pi_+$ be its positive spectral
projection. For $Y=X-M\succeq0$ with $Y\succeq H$,

$$
\operatorname{Tr}Y\ge\operatorname{Tr}(\Pi_+Y)
\ge\operatorname{Tr}(\Pi_+H)=\operatorname{Tr}H_+.
$$

Conversely $H_+\succeq0$ and $H_+-H=H_-\succeq0$.
Thus $X=M+H_+$ satisfies both lower bounds and has exactly the
claimed trace. Commutativity is unnecessary. This is a trace
minimum with an explicit attainer, not a claim that Hermitian
matrices have a least upper bound in the Loewner order. $\square$

Apply it with $M=qA_e$ and $C=\operatorname{diag}(g-r,-r)$.
The $F,F$ entry of $H=C-qA_e$ is $-r-q(A_e)_{FF}<0$, so $H$ has
at most one positive eigenvalue. Its trace and eigenvalue gap give

$$
\min\operatorname{Tr}W_e
=\max\left\{q,\frac{q+g-2r+|ge-qa|}{2}\right\}.
\tag{758.5}
$$

Minimization over $a$ is the unique Euclidean projection of $ge/q$
onto $\mathcal L_r$. Let this projection be $a_r(g)$ and put
$D_r(g)=|ge-qa_r(g)|$.
The substitution (758.2) is a bijection between $\beta\in[0,v]$ and

$$
g\in I_r=\left[u+\frac{a_0}{r},\ u+\frac{a_0}{r-v}\right],
\qquad \beta=v-r+\frac{a_0}{g-u}.
\tag{758.6}
$$

Here $r\ge\sqrt{uv}>v$ because $t>0$.
The exact minimum total mass at this $g$ is

$$
\max\left\{\beta+q,
\ \beta+\frac{q+g-2r+D_r(g)}{2}\right\}.
\tag{758.7}
$$

If it is at most one, add the remaining trace as any positive even
matrix. Both lower bounds on $W_e$ persist, and
$B=(W-qA)/(1-q)$ is a density. Conversely Lemma 758.2 forbids a
smaller mass. Since $\beta+q\le v+q<1$, feasibility at trace one
is therefore equivalent to

$$
\Psi_r(g):=v-r+\frac{a_0}{g-u}
           +\frac{q+g-2r+D_r(g)}2\le1
\quad\text{for some }g\in I_r.
\tag{758.8}
$$

The maximum in (758.7) has only been removed for this comparison
with one. At the sharp crossing $\Psi_r(g)=1$, its second branch
is strictly active. This distinction ensures that the mass
calculation actually produces normalized preparations.

## 759. The three projection branches, the quartic and the unique sharp scalar root

For $r_0<r<2/3$ and $g>q$, evaluate the lens projection by the
following **ordered** branches:

$$
\begin{array}{ll}
\mathrm{E}:& r\ge\sqrt{1-h}:\quad
 a_r(g)=e,\quad D_r(g)=g-q,\quad D'_r(g)=1.\\[2mm]
\mathrm{M}:& r<\sqrt{1-h},\quad
 L=\sqrt{g^2-2gqk+q^2},\quad
 y=p+\dfrac{2r(ge-qp)}L,\quad |y|\le1:\\
& a_r(g)=y,\quad D_r(g)=L-2qr,\quad
 D'_r(g)=\dfrac{g-qk}L.\\[2mm]
\mathrm{R}:& r<\sqrt{1-h},\quad |y|>1:\\
& a_r(g)=(1-2r^2)p+2r\sqrt{1-r^2}(-k,s),\quad
 J=(a_r(g))_z,\\
& D_r(g)=\sqrt{g^2-2gqJ+q^2},\quad
 D'_r(g)=\dfrac{g-qJ}{D_r(g)}.
\end{array}
\tag{759.1}
$$

**Projection proof.** The projection of $ge/q$ onto the unit disk
is $e$, yielding E when it also belongs to the source disk.
Otherwise $ge/q$ is outside the source disk as well: for $x=g/q>1$,
$|xe-p|^2=(x-1)^2+2x(1-k)>4r^2$.
Its source-disk projection is $y$. When $|y|\le1$ this also solves
the lens problem. If $y$ is outside the unit disk, neither single
disk projection is feasible, so both boundary circles are active.
Their intersections satisfy $|a|=1$ and $p\cdot a=1-2r^2$.
The one with larger $a_z$ is closer to $ge/q$, giving R. Convex
projection uniqueness gives the stated branch, including the
coincidence of M and R at $|y|=1$.

Since $g>q$ and $|a|\le1$, the external point is strictly outside
$q\mathcal L_r$. The distance to a closed convex set is
differentiable there, and

$$
D'_r(g)=\frac{g-q(a_r(g))_z}{D_r(g)},\qquad
0<D'_r(g)\le1.
\tag{759.2}
$$

It agrees on branch ties. Also $D_r$ is convex as a function of
$g$, so $D'_r$ is nondecreasing.

**Theorem 759.1 (sharp algebraic prescription).** In the strict
window let $g_r$ be the unique solution of

$$
(g-u)^2(1+D'_r(g))=2a_0,
\qquad
u+\sqrt{a_0}\le g\le u+\sqrt{2a_0}.
\tag{759.3}
$$

Define

$$
F(r)=v-r+\frac{a_0}{g_r-u}
          +\frac{q+g_r-2r+D_r(g_r)}2-1.
\tag{759.4}
$$

It has exactly one zero $r_*\in(r_0,2/3)$ and

$$
\boxed{\delta_3(q,t)=2r_*.}
\tag{759.5}
$$

In particular this is one monotone scalar equation with an explicit
algebraic auxiliary evaluation, and no remaining state optimization.
More precisely, $F$ is continuous and

$$
F(r_2)\le F(r_1)-(r_2-r_1)\quad(r_2>r_1).
\tag{759.6}
$$

For the auxiliary evaluation put $w=g-u$. In M take $K=k$;
in R take $K=J$. Solve the quartic

$$
4a_0(w^2-a_0)(w+u-qK)^2
-q^2(1-K^2)(2a_0-w^2)^2=0,
\quad \sqrt{a_0}\le w\le\sqrt{2a_0},
\tag{759.7}
$$

and retain a root only when its ordered test (759.1) holds. In E,
$w=\sqrt{a_0}$. At most two quartics with their branch tests are
needed for a trial $r$. At every tie the prescriptions coincide.

**Proof.** The function $\Psi_r$ is strictly convex in $g$ because
$a_0/(g-u)$ is strictly convex and $D_r$ is convex. Its derivative
vanishes precisely at (759.3); its derivative is strictly increasing.
Bounds (759.2) bracket this zero as asserted. That bracket lies
inside $I_r$: at its lower boundary $a_0/r<\sqrt{a_0}$, whereas

$$
\frac{(r-v)^2}{a_0}
<\frac{(2/3-3/8)^2}{15/64}=\frac{49}{135}<\frac12
$$

implies $a_0/(r-v)>\sqrt{2a_0}$. Thus $g_r$ is the actual
minimum over the admissible interval, not merely a stationary
candidate. Formula (758.6) gives $0<\beta<v$ there.

For M and R put $Z=w+u-qK>0$ and $b_0=q^2(1-K^2)\ge0$.
Stationarity becomes

$$
\frac{Z}{\sqrt{Z^2+b_0}}=\frac{2a_0-w^2}{w^2}.
\tag{759.8}
$$

Both sides are nonnegative on the bracket. Squaring is reversible,
and the exact identity

$$
w^4Z^2-(2a_0-w^2)^2(Z^2+b_0)
=4a_0(w^2-a_0)Z^2-b_0(2a_0-w^2)^2
$$

gives (759.7). Its first term strictly increases on the bracket,
while the subtracted nonnegative term decreases; the endpoint
signs bracket one root. Equivalently the unsquared left side of
(759.3) strictly increases. The bracket, nonnegative signs and
ordered projection test are part of the root selection. A bare
quartic without these conditions would not specify the answer.

For monotonicity use $\beta\in[0,v]$ as the fixed variable in
(758.8). Increasing $r$ decreases $g=u+a_0/(\beta+r-v)$ and
expands $\mathcal L_r$. At fixed $r$, $g+D_r(g)$ increases by
(759.2). Hence the value of (758.8) at each fixed $\beta$ decreases
by at least $r_2-r_1$. Minimizing over this same compact interval
proves (759.6). Continuity follows from the continuous convex
projection and compact minimization. At $r_0$ infeasibility at the
floor gives $F(r_0)>0$; at $2/3$ the strict barycenter upper bound,
Lemma 758.1 and (758.8) give $F(2/3)<0$. The unique crossing is
exactly the first feasible error level, proving (759.5). $\square$

For a direct evaluation when M is valid, solve (759.7) with $K=k$
once, and put $g_M=u+w_M$, $L_M=\sqrt{g_M^2-2g_Mqk+q^2}$. Then

$$
r_M=\frac{v+a_0/w_M+(q+g_M+L_M)/2-1}{2+q}.
\tag{759.9}
$$

It equals $r_*$ if $r_0<r_M<2/3$, $r_M<\sqrt{1-h}$ and the
M test $|y|\le1$ holds. Equality $|y|=1$ is the rank tie. The
ordered test is essential. Otherwise the universal prescription
(759.1)–(759.4) selects the valid branch.

## 760. Matching CPTP preparations, rank ties and the actual faithful physical transfer

At the sharp crossing set $r=r_*$, $g=g_r$, $a=a_r(g)$, and define

$$
\begin{aligned}
\beta&=v-r+\frac{a_0}{g-u},&
A_e&=\frac{I_2+a_x\sigma_x+a_z\sigma_z}{2},& A_O&=0,\\
C&=\operatorname{diag}(g-r,-r),&H&=C-qA_e,\\
W_e&=qA_e+H_+,& W_O&=\beta,&
B&=\frac{W-qA}{1-q}.
\end{aligned}
\tag{760.1}
$$

The positive spectral part $H_+$ is an explicit two-by-two matrix
function. Lemma 758.2 proves simultaneously $W_e\succeq qA_e$ and
$W_e\succeq C$. At the crossing the second branch of (758.7) is
active, so $\operatorname{Tr}W=1$. Thus $A,B,W$ are densities and
(757.4) is an attaining CPTP decoder.

All three errors equal $2r_*$. To see source saturation, first note
$r_*<\sqrt{1-h}$. If the latter radius is below $2/3$, set
$r=\sqrt{1-h}$, $\beta=v$, $a=e$ in (758.8), obtaining
$\Psi=1+a_0/r-r<1$ by strict floor failure. Hence the first
crossing is below this radius. If that radius is at least $2/3$,
the assertion already follows from $r_*<2/3$. Branch E therefore
never occurs at a strict optimum, and the lens projection lies on
$|a-p|=2r_*$, proving $\|A-P\|_1=2r_*$.

The negative $F,F$ entry of $H$ gives a strictly negative
eigenvalue, while

$$
\operatorname{Tr}H_+=1-\beta-q>0
$$

gives a strictly positive one. Both $H_+$ and $H_-$ have rank one.
The Schur complement of $W+rI-Q_+$ is
$W_e-C=H_-$, positive and singular, with strictly positive odd
pivot. Hence $W+rI-Q_+$ is positive and singular. By (757.5),
$\|W-Q_+\|_1=2r$; parity gives the same equality for $Q_-$.
This proves saturation using the very matrix that attains the
mass bound, rather than choosing separate incompatible optimizers.

In branch M with $|y|<1$, $A$ has rank two on the even span;
in R it has rank one. At $|y|=1$ both formulas give the same
rank-one state. Since $\beta>0$ and $H_+$ has rank one, $B$ has
rank exactly two throughout the strict window. In the floor
construction (757.8), $B$ has rank two if $u>q$ and rank one if
$u=q$. Thus the Gram boundary and floor tie are covered too.

**Theorem 760.1 (source-exact physical interpretation).** Let
$0<c,b<1$, $a=\sqrt{1-c^2}$, and let $T$ trace the two-valued flag.
In flag-block notation the physical source and the two references are

$$
\rho_j=\frac{I+bX}{4},\qquad
\sigma_j^{(s)}=\frac{I+sj aZ}{4},\qquad j,s\in\{+1,-1\}.
\tag{760.2}
$$

Both retained references equal $I/2$. Direct substitution into the
ordinary Petz formula gives the actual recovered states

$$
Y_j^{(s)}=\frac{I+cbX+sj aZ}{4},\qquad
T\rho=\frac{I+bX}{2},\qquad
TY^{(+)}=TY^{(-)}=\frac{I+cbX}{2}.
\tag{760.3}
$$

All these states are faithful: the recovered Bloch length squared
is $a^2+c^2b^2<1$. The prescribed-reference entropy loss is exactly
$\Delta=-\log c$ for either reference. For example the source
entropy contribution to the joint-minus-retained loss is
$-\log2$, the average reference-block logarithm expectation is
$-\log4+\log c$, and the retained reference contributes
$-\log2$, giving this identity.

For $N$ copies with one common label, let $\delta_{\rm phys}(N,c,b)$
be the common reverse deficiency for targets
$\rho^{\otimes N},(Y^{(+)})^{\otimes N},(Y^{(-)})^{\otimes N}$
and their actual retained states. Put

$$
q_N=\left(\frac{1+c}{2}\right)^N,\qquad t_N=c^N.
$$

At the auxiliary endpoint $b=1$ its value is exactly
$\delta_3(q_N,t_N)$, and at every faithful $b<1$,

$$
\left|\delta_{\rm phys}(N,c,b)-\delta_3(q_N,t_N)\right|
\le2N(1-b).
\tag{760.4}
$$

**Proof.** The controlled unitary that applies $I$ in one flag
and $X$ in the other fixes the source and changes the recovered
states into a common fair flag tensored with the qubit states
$(I+cbX\pm aZ)/2$. At $b=1$ these qubits are pure, with vectors

$$
\psi_\pm=\sqrt{\frac{1+c}{2}}|+\rangle
               \pm\sqrt{\frac{1-c}{2}}|-\rangle.
$$

Their $N$-copy overlaps with $|+\rangle^{\otimes N}$ are
$\sqrt{q_N}$, and their mutual inner product is $t_N$. Their
normalized sum and difference give $E,O$ in (757.2); the residual
of the source gives $F$. The Gram condition $q_N\le(1+t_N)/2$
follows from convexity of $x^N$, and
$t_N\le q_N^2$ follows from $c\le((1+c)/2)^2$.
For $N=1$ the residual vanishes and (757.8) gives the
two-dimensional endpoint directly.

In the retained $X$ basis, recording the all-plus string gives
exactly the laws $(1,0)$ and $(q_N,1-q_N)$, the latter for both
alternatives. Conversely, at outcome zero prepare that string,
and at outcome one prepare the alternative's diagonal law
conditioned on its complement. This reconstructs all three
retained states. On the joint side compression to the common
target span, with a fixed replacement on its complement, and the
inverse span isometry are channels fixing the targets. Fair flags
can be discarded and reinserted. Composing the binary measurement,
(757.4), the span isometry, fair-flag preparation and inverse
controlled unitary is therefore a literal physical CPTP decoder.
Composition in the other direction gives the matching lower
bound. This proves exact equality at $b=1$, using the actual
finite parameters $q_N,t_N$, not $q_N,q_N^2$.

Replacing $b=1$ by $b<1$ changes one-copy source and recovered
targets in full trace norm by $1-b$ and $c(1-b)$, respectively.
Tensor telescoping gives at most $N(1-b)$ for each target, and
partial-trace contractivity gives the same bound for each input.
For every fixed decoder its error changes by at most the target
change plus the input change. Taking infima in both directions
gives (760.4), simultaneously for all three labels. The endpoint
decoder just constructed has faithful error at most
$\delta_3(q_N,t_N)+2N(1-b)$. $\square$

If $c\to1$, $N(-\log c)\to\lambda\in(0,\infty)$ and
$N(1-b)\to0$, then $q_N\to q=e^{-\lambda/2}$ and $t_N\to q^2$.
The matrices (757.2) and observed laws depend continuously on
$(q,t)$, uniformly in the compact preparation set, so the minima
in (757.3) are continuous, including rank and threshold ties.
Thus (760.4) gives the exact faithful limiting sharp value of
Theorem 759.1 or the floor. On this curve the floor is attained
precisely when $q\ge q_*$, with $q_*$ defined in (757.11).
Equivalently its loss threshold is $\lambda\le-2\log q_*$.
The positive-opening regime $N(1-b)\to\nu>0$ in I §§121–125
has different observed Poisson laws; (760.4) does not solve its
above-floor optimization.

## 761. Uniform cubic transfer, a fourth-order refinement and audit evidence

The older second-order note
`petz-three-state-second-order.txt`, SHA-256
`de7ee8c6edd9687ce22b5d1c215f24f930e87e98ea6bb7ab49b77962374af99b`,
proves uniformly for $0\le t\le q^2$ that
$\delta_3=1+q/2-9q^2/4+O(q^3)$. The prior independent referee
cited in §757 already proves the coefficient $25/8$ on $t=q^2$
and checks it for $t=\tau q^2$ with fixed $\tau$. It would be
incorrect to present either coefficient as a new discovery here.
The following uniform remainder, fourth-order coefficient and
moving faithful consequence are additional deductions of this audit
from the credited scalar solution.

**Theorem 761.1 (uniform expansion).** Uniformly for
$0<\tau\le1$ as $q\downarrow0$,

$$
\delta_3(q,\tau q^2)
=1+\frac q2-\frac94q^2+\frac{25}{8}q^3
 +\left(-\frac{\tau^2}{2}+2\tau-\frac{121}{16}\right)q^4
 +O(q^5).
\tag{761.1}
$$

In particular,

$$
\boxed{\delta_3(q,q^2)
=1+\frac q2-\frac94q^2+\frac{25}{8}q^3
 -\frac{97}{16}q^4+O(q^5).}
\tag{761.2}
$$

**Proof.** Set $t=\tau q^2$ and initially allow $\tau\in[0,1]$
as an auxiliary compact parameter. Put

$$
u=\frac{1+\tau q^2}{2},\quad v=1-u,\quad
a_0=uv,\quad k=\frac{2q}{u}-1,\quad
Z=w+u-qk,\quad L=\sqrt{Z^2+q^2(1-k^2)}.
$$

The M-branch stationary equation is the real analytic equation

$$
G(q,\tau,w)=w^2\left(1+\frac ZL\right)-2a_0=0.
\tag{761.3}
$$

At $q=0$ it is $2w^2-1/2=0$ near $w=1/2$, with
$\partial_wG=2$. The radicand is one there. The implicit-function
theorem on a neighborhood of the compact set
$\{(0,\tau,1/2):0\le\tau\le1\}$ gives an analytic root with
uniformly bounded Taylor remainders in $q$. Local roots agree
on overlaps by uniqueness, so a common small $q$ interval works
for every $\tau\in[0,1]$.

Let $g=u+w$ and define $r$ by (759.9). Uniformly in $\tau$,
$r\to1/2$, $p\to(0,-1)$ and the candidate
$y=p+2r(ge-qp)/L\to(0,0)$. Also
$\sqrt{1-h}\to1$, so E is excluded and $|y|<1$ uniformly.
The candidate is therefore in the actual M branch. The expansions
below give $r>\sqrt{a_0}$ and $r<2/3$ for small positive $q$.
Theorem 759.1 identifies this candidate with the exact optimum
for every positive $t=\tau q^2$ under consideration. The use of
$\tau=0$ here only closes a compact parameter interval for the
analytic estimate; no singular Schur-complement endpoint is used
in the positive-$t$ optimization.

For clarity, the coefficient calculation can be done without
eliminating a polynomial root. Since

$$
\begin{aligned}
a_0&=\frac14-\frac{\tau^2q^4}{4},\\
k&=-1+4q-4\tau q^3+O(q^5),\\
q^2(1-k^2)&=8q^3-16q^4+O(q^5),
\end{aligned}
$$

one has $Z/L=1-4q^3+16q^4+O(q^5)$, uniformly. Substitution
into (761.3), or coefficient comparison there, gives

$$
\begin{aligned}
w&=\frac12+\frac12q^3-
                 \left(2+\frac{\tau^2}{4}\right)q^4+O(q^5),\\
g&=1+\frac\tau2q^2+\frac12q^3-
                 \left(2+\frac{\tau^2}{4}\right)q^4+O(q^5),\\
L&=1+q+\left(\frac\tau2-4\right)q^2+\frac92q^3
       +\left(-\frac{\tau^2}{4}+4\tau-14\right)q^4+O(q^5),\\
\frac{a_0}{w}&=\frac12-\frac12q^3+
                 \left(2-\frac{\tau^2}{4}\right)q^4+O(q^5).
\end{aligned}
\tag{761.4}
$$

In (759.9) this yields

$$
v+\frac{a_0}{w}+\frac{q+g+L}{2}-1
=1+q-2q^2+2q^3
 +\left(-\frac{\tau^2}{2}+2\tau-5\right)q^4+O(q^5).
$$

Finally $\delta_3=2r$ divides this expression by $1+q/2$,
giving (761.1). Compact analytic bounds justify its uniform
remainder. Setting $\tau=1$ gives (761.2). $\square$

**Corollary 761.2 (actual moving faithful cubic law).** Let
$q_N=((1+c_N)/2)^N\to0$, $t_N=c_N^N$, and $0<b_N<1$.
If $N(1-b_N)=o(q_N^3)$, then

$$
\begin{aligned}
\delta_{\rm phys}(N,c_N,b_N)
 &=1+\frac{q_N}{2}-\frac94q_N^2+
                  \frac{25}{8}q_N^3+o(q_N^3),\\
\delta_{\rm phys}(N,c_N,b_N)-\delta_{2,\rm phys}^{\max}
 &=\frac{q_N}{2}-\frac94q_N^2+
                  \frac{25}{8}q_N^3+o(q_N^3).
\end{aligned}
\tag{761.5}
$$

Indeed $0<t_N\le q_N^2$ makes the uniform remainder applicable
without an exchange of fixed-loss limits. Equation (760.4) gives
the first line. For every pair the same perturbation argument
has tolerance $2N(1-b_N)$, and the endpoint largest pair value
is $\sqrt{1-t_N^2}=1+O(q_N^4)$, giving the second. If instead
$N(1-b_N)=o(q_N^4)$, the more precise physical expansion is
(761.1) with $\tau_N=t_N/q_N^2$, plus $o(q_N^4)$.
In that case (761.2)'s coefficient transfers when
$\tau_N\to1$. Neither assertion identifies finite $t_N$ with
$q_N^2$ without its required condition.

**Proposition 761.3 (Unique preparation-rank transition on the critical curve).** Set $t=q^2$ and let $q_*$ be the pair-floor threshold. The attaining preparation at observed outcome $0$ has rank two for $0<q<q_{\rm rk}$ and rank one for $q_{\rm rk}\le q<1$, where $q_{\rm rk}$ is a unique algebraic branch transition in $(0,2-\sqrt3)$. At $q_{\rm rk}$ the unit-disk and circle-intersection formulas agree.

**Proof.** Use the mixed-branch stationary point $g=u+w$ with $w^2(1+\eta)=2a_0$ and $\eta=(g-qk)/L$. Write $r_M=S/(2+q)$ and $R=(q-gk)/L$, where
$$
S=v+\frac{a_0}{w}+\frac{q+g+L}{2}-1
 =w+\frac{a_0}{w}+\frac{q+L-g}{2}.
$$
The candidate vector $y=p+2r_M(ge-qp)/L$ satisfies $|y|^2=1+4r_M(r_M-R)$. Its unit-ball test is therefore $R\ge r_M$. Since $g-q\le L\le g+q$ and $w/\sqrt{a_0}\in[1,\sqrt2]$, for $0\le q\le1/2$,
$$
\frac13<\frac{\sqrt{1-q^4}}{2+q}\le r_M
 \le\frac{11/10+q}{2+q}<\frac23 .
$$
Let $q_0=2-\sqrt3$ so that $k=0$ at $q_0$ and $k\le0$ below it. In this interval, $S=w+a_0/w+q(1-k)/2+(L-g+qk)/2$, with the last term nonnegative. For $q>0$ it follows that $r_M>\sqrt{a_0}$. Also $r_M<2/3<\sqrt{1-h}$ because $h\le1/2$. Both strict-window radius tests thus hold for $0<q\le q_0$. The pair-floor threshold satisfies $q_0<q_*<1/2$ by its defining inequality at those two endpoints.

Put $b=q/g$ and $J=\sqrt{1-2bk+b^2}$, so $R=(b-k)/J$ and $\eta=(1-bk)/J$. The four partial derivatives are
$$
R_b=\frac{1-k^2}{J^3},\quad R_k=-\frac{1-bk}{J^3},
\quad \eta_b=-\frac{b(1-k^2)}{J^3},\quad
\eta_k=\frac{b^2(k-b)}{J^3}.
$$
In the implicit equation $g=u+\sqrt{2a_0/(1+\eta)}$ the right side is nonincreasing in $g$ at fixed $q$. The implicit solution is continuously differentiable. For $q\le q_0$ both terms in the partial derivative of $\eta$ in $q$ at fixed $g$ are nonpositive. Thus the right side's $q$ derivative is at least $q-2q^3w/(1-q^4)>0$ for $q>0$. This gives $g'>0$. Since $g\ge u+\sqrt{a_0}\ge1$, we have $b'\le1$. On $[0,q_0]$ one has $q_0<3/10$, $k'=4(1-q^2)/(1+q^2)^2>3$, $1-bk\ge1$ and $J^3\le(1+b)^3<5/2$. Therefore $R'\le-4/5$.

The partial derivative in $g$ of the first expression for $S$ vanishes by the stationary equation. Differentiating the remaining parameters gives
$$
S'=-\frac q2(1-\eta)-\frac{q^3}{w}
       +\frac{1+R-gqk'/L}{2}.
$$
Here $R\ge0$, $L\ge g$ and $qk'\le4q/(1+q^2)=1+k\le1$. Hence $S'\ge-q/2-q^3/w$. With $q\le3/10$, $w\ge2/5$ and $r_M<2/3$, this gives $r_M'=(S'-r_M)/(2+q)>-1/2$. It follows that $R-r_M$ strictly decreases from $1/2$ at $q=0$ to a negative value at $q_0$, where $R\le b\le q_0<1/3<r_M$.

For $q_0\le q\le1/3$ the monotonicity of $R$ in $k$ gives $R\le b\le1/3$. For $1/3\le q\le1/2$, use $k(1/3)=1/5$ and $k'>1$ to obtain $q-k\le2/15$. If $b\ge k$, then $J\ge1-b\ge1/2$ gives $R\le4/15$. If $b<k$, then $R<0$. Thus the mixed-branch test fails throughout $[q_0,q_*)$. The unique crossing below $q_0$ determines the asserted rank transition by the attaining preparations. The floor formula supplies a rank-one preparation for $q\ge q_*$. $\square$

**Independent evidence and scope.** The scoped pinned reads retain
the cited Theory sections and their exact file hashes. At the
main pin, `BKMFlagRefinementPetz.lean` contains the actual
`partialTracePetz` definition, `partialTracePetz_joint`,
`traceNorm_joint` and the entropy-block interface. At the Mathlib
pin, `Analysis/Matrix/PosDef.lean` supplies the spectral positivity
interface, and `Analysis/InnerProductSpace/Projection/Minimal.lean`
the convex projection interface. These are repository reuse
references; no Lean proof of the scalar optimum or its expansion
is asserted.

The native command `python3 -B audit.py` in
`crossdomain-dec07-round33/ternary` exited zero. Its preserved
`native-terminal.txt`, `verification.json` and `source-manifest.json`
record 48 admissible scalar/preparation checks (26 M, 12 R and
10 floor cases), 18 independent lens minimizations covering E,
M and R, six direct LMI primal optimizations with the odd source
mass left free, a feasible example that initially has both
$\alpha>0$ and $\beta>v$, literal ordinary-Petz and entropy
checks, four physical span/decoder/faithful comparisons, exact
symbolic quartic and Taylor identities, and 70-digit evaluations.
The largest explicit preparation/error residual was below
$5\cdot10^{-16}$; the largest direct primal objective discrepancy
was below $3.7\cdot10^{-10}$. Three lens optimizations and two
primal optimizations reported line-search termination warnings;
their actual constraint residuals and objective discrepancies
are retained, as are the two earlier diagnostic runs. These
floating-point results are consistency evidence, not certificates
of global optimality or premises of the analytic proof.

The mathematical audit finds no gap in the credited positive-$t$
theorem. In particular odd-source-mass removal has a constructive
order proof, the positive spectral part simultaneously attains
both matrix lower bounds, and the quartic's signs, bracket and
ordered branch filters are explicit. The claims proved here
concern the displayed two-flag source and its two actual ordinary
recoveries, their zero-opening endpoint and faithful transfers.
The exact finite-$b$ optimum, the positive-opening above-floor
value, a reverse uniform over unknown parameters, and unrestricted
ordinary finite-loss conjectures remain outside this result.
There were no repository writes, worktrees, Lean builds, remote
writes or additional workers in this audit. This is an ordinary
analytic publication draft, with native computational evidence;
no kernel, freezing or official-acceptance claim is made.

## 追加锚（本行以下为增补区）
