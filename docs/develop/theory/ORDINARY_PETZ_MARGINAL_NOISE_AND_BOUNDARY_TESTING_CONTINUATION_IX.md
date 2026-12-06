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
