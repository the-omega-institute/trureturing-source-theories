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
