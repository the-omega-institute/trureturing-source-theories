# Ordinary Petz Marginal Noise and Boundary Testing — Continuation XIII

> Machine contract: `generic-v1`; locators derive from these manuscript bytes.
> After publication, preserve existing bytes and numbering; put corrections and
> additions after the terminal append anchor, beginning with a new heading.

## Physical chart and provenance

This volume continues [XII §§935–937](https://github.com/the-omega-institute/trureturing-source-theories/blob/01d6d8dc17f71160079e846aca001581b36615e3/docs/develop/theory/ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_XII.md#935-nonproduct-cq-references-quantum-output-obstruction-to-ordinary-petz-recomputation).
The exact read-only source pin is `01d6d8dc17f71160079e846aca001581b36615e3`.
Theorem 939.2 strengthens the collective classification to MATCHED necessity
and sufficiency for commuting-output joint environmental CPTP encoders,
at arbitrary relative growth of $m_N$ and $N$, without sector or location flags.
It does not assert that classification for general noncommuting outputs.

This is mathematical reference input, not the formal truth ledger. Proofs below
are finite-dimensional mathematical proofs, not Lean verification, freezing or
official acceptance. The proofs were derived against the supplied matched-threshold
and untagged-width briefs and pinned XII, with supplementary exact/numerical tests.

Use natural logarithms, ordinary traces and $T(u,v)=\|u-v\|_1/2$.
On $H=\mathbb C^2$, with high/low basis $(|1\rangle,|2\rangle)$, set
$P=|2\rangle\langle2|$, $Q_s=\operatorname{diag}(1,s)/(1+s)$, $z=1/2$.
For every finite integer $m\ge2$ and $s>0$, define exactly as in XII §935:
$$
\eta=m^{-2},\quad w=(1-\eta)/m,\quad a_i=2^{-i-2},\quad
\mu=w\sum_{i=1}^m a_i,\quad v=w\sum_{i=1}^m a_i^2,\quad a_0=1-v,
$$
$$
W_i=w\begin{pmatrix}a_i^2&za_i\\za_i&1\end{pmatrix}\ (1\le i\le m),\qquad
W_0=\begin{pmatrix}a_0&-z\mu\\-z\mu&\eta\end{pmatrix}
 =:\begin{pmatrix}\alpha_0&\beta_0\\\beta_0&d_0\end{pmatrix}.
$$
Write $W_i=(\begin{smallmatrix}\alpha_i&\beta_i\\\beta_i&d_i\end{smallmatrix})$ for every $i$.
All effects are positive definite and sum to $I$: indeed $a_0\ge95/96$ and
$\rho_m=z^2\mu^2/(a_0\eta)<1/63$, so the pad determinant is positive too.
Put $b_i=\sqrt{Q_s}W_i\sqrt{Q_s}$,
$b=\bigoplus_{i=0}^m b_i$, $t=\bigoplus_{i=0}^m d_iP$.
For $0<p<1$, the actual one-copy reference, source and return are
$$
B=(1-p)Q_s\oplus pb,\qquad A=(1-p)P\oplus pt,\qquad R=\mathcal R_B(P),
\quad \mathcal R_b(u)=\sqrt b\,(q^{-1/2}u q^{-1/2}\otimes I)\sqrt b,
$$
where $q=\operatorname{Tr}_E b$ in the last definition. Thus $A,B$ are densities,
$A$ is supported on $B$, and their marginals are $P,Q_s$. The source is fixed;
no auxiliary label experiment or altered entropy replaces it.

The true one-copy entropy loss, with $T_i=\operatorname{diag}(1,\sqrt s)W_i
\operatorname{diag}(1,\sqrt s)$, is exactly
$$
\Delta=D(A\|B)-D(P\|Q_s)=p\delta_{m,s},\qquad
\delta_{m,s}=\sum_i d_i\log d_i-\sum_i d_i\langle2|\log T_i|2\rangle+\log s.
$$
At fixed $m$, its limit is
$\delta_m^0=(1-\eta)\log(4/3)+\eta[-\log(1-\rho_m)]$.
Indeed the small eigenvalue of $T_i$ is
$s(d_i-\beta_i^2/\alpha_i)+O(s^2)$, and its high-eigenvector overlap with
$|2\rangle$ is $O(s)$; hence the displayed $\log s$ cancels exactly.
This also proves the cited fixed-$m$ entropy limit without uniform spectral floors.

For $N$ copies put $P_N=P^{\otimes N}$ and $H_+=P_N^\perp$.
Every encoder $C=\operatorname{id}_{H^{\otimes N}}\otimes C_E$ has output
dimension at most $K\ge1$; every decoder $D$ below acts on the environment only.
Define the exact, trace-one comparisons
$$
E_N(C)=T(C(R^{\otimes N}),\mathcal R_{C(B^{\otimes N})}(P_N)),\qquad
F_N(C,D)=T(R^{\otimes N},D\mathcal R_{C(B^{\otimes N})}(P_N)).
$$
The recomputation uses marginal $Q_s^{\otimes N}$, also for singular compressed
references. Decoders may mix all sectors and return into the full original
environment $(\mathbb C^{m+2})^{\otimes N}$; they cannot change retained marginals.
“Measured” means that the output densities $C_E(|e\rangle\langle e|)$ for all
environmental words commute. Simultaneous diagonalization gives probabilities
$q_{ye}\ge0$, $\sum_yq_{ye}=1$, with at most $K$ symbols. All records count in $K$.
There is no preserved subset, singleton location, or external classical record.

## 939. Square-root Schur trial and the matched measured threshold

**Lemma 939.1 (Actual finite-$s$ population bound and original limit).**
Let $W=(\begin{smallmatrix}A&Z\\Z^*&D_0\end{smallmatrix})>0$ on
$(H_+\oplus\mathbb CP_N)\otimes S$, with finite environmental space $S$.
Let $D_H$ be the diagonal operator whose retained entries are $s^{d/2}$,
where $d<N$ counts low bits, and put $d_s=s^{N/2}$.
For $F=\operatorname{diag}(D_H,d_s)W\operatorname{diag}(D_H,d_s)$, the
actual return is $d_s^{-2}\sqrt F(P_N\otimes I_S)\sqrt F$ and satisfies
$$
\operatorname{Tr}(H_+\otimes I_S)d_s^{-2}\sqrt F(P_N\otimes I_S)\sqrt F
\le\operatorname{Tr} Z^*A^{-1}Z. \tag{939.1}
$$
For scalar environmental cells write $L(W)=Z^*A^{-1}Z$, and set $L(0)=0$.
For each fixed faithful scalar $W$, the left side tends to $L(W)$ as $s\downarrow0$.

Proof. Write $A_s=D_HAD_H$, $Z_s=D_HZ$ and
$\sqrt F=(\begin{smallmatrix}X&d_sM\\d_sM^*&d_sN_0\end{smallmatrix})$.
Here $X>0$, and positivity gives $B_0=N_0-d_sM^*X^{-1}M\ge0$.
The quadratic-form minimum defining the bottom Schur complement of $F$,
tested on the top column $Y=-d_sX^{-1}M$, gives
$$
d_s^2(D_0-Z_s^*A_s^{-1}Z_s)\le (Y,I)^*F(Y,I)=d_s^2B_0^2.
$$
Since $0\le B_0\le N_0$, trace monotonicity of squares yields
$\operatorname{Tr}(D_0-Z^*A^{-1}Z)\le\operatorname{Tr}N_0^2$.
The bottom block of $(\sqrt F)^2$ says $D_0=M^*M+N_0^2$, proving (939.1).
Only traces of squares are compared; operator squaring is not order monotone.
For a possibly singular quantum output, restrict to its common support $S$:
a sum of faithful word matrices tensored with positive output densities is
faithful on the retained space tensored with that support. Zero cells vanish.

For the limit, set $D_s=\operatorname{diag}(D_H,d_s)$ and
$S_s=\sqrt{D_sWD_s}D_s^{-1}$. Then $S_s^*S_s=W$, so $S_s$ is bounded.
Hermitian symmetry gives $(S_s)_{ba}=s^{(b-a)/2}(S_s)_{ab}^*$ across low-bit
degrees $a<b$. Every subsequential limit is upper block triangular.
In the split $H_+\oplus\mathbb CP_N$, write it as
$T=(\begin{smallmatrix}U&v\\0&n\end{smallmatrix})$.
Then $U^*U=A>0$ and $U^*v=Z$, whence $\|v\|^2=L(W)$.
All subsequential population limits agree; this proves the limit assertion.

For physical words define $V_c=(1-p)I$, $V_i=pW_i$ and
$W_e=\bigotimes_{\ell=1}^N V_{e_\ell}$, including their scalar weights.
They are faithful, sum to $I$, and their scaled references have exactly the
form in Lemma 939.1, with normalization $(1+s)^{-N}$ cancelling from the return.
Let $H_{
m orig}(s)=\operatorname{Tr}(H_+\otimes I)R^{\otimes N}$.
At each finite $N,m,p$, Lemma 939.1 gives
$H_{
m orig}(s)\to\sum_eL(W_e)$.
For $p_N=\lambda/N$, $\lambda>0$, $N>\lambda$, and arbitrary $m_N\to\infty$, choose
$0<s_N<1/N$ decreasing, before choosing any encoder, so that
$$
\left|H_{
m orig}(s_N)-\sum_eL(W_e)\right|\le1/N,\quad
|h_{m_N,s_N}-\theta_{m_N}|\le1/N,\quad
|\delta_{m_N,s_N}-\delta_{m_N}^0|\le1/N. \tag{939.2}
$$
Here $h_{m,s}=\sum_i\beta_i^2/(\alpha_i+sd_i+2\sqrt{s(\alpha_id_i-\beta_i^2)})$
and $\theta_m=(1-\eta)z^2+\eta\rho_m$. These are compatible finite-stage
choices, independent of $K$, $j$ and all encoders, requiring no uniform rate in $m$.
Exactly $N\Delta_N\to\lambda\log(4/3)$;
equivalently the actual $N$-copy relative-entropy drop has that finite limit.

**Theorem 939.2 (MATCHED unflagged commuting-output collective memory).**
On the physical chart (939.2), for every integer cap sequence $K_N\ge1$,
each of the two optimized errors $\inf_{C\ {
m measured}}E_N(C)$ and
$\inf_{C\ {
m measured},D\ {
m environmental}}F_N(C,D)$ tends to zero
if and only if
$$
\frac{\log K_N}{\log[N(m_N+1)]}\longrightarrow\infty. \tag{939.3}
$$
More precisely, for every $1\le j\le N$, every measured joint encoder and every
environmental decoder obey, with $M_j=\binom Nj m^j$ and $\delta_j=(1-z)^jz^2/16$,
$$
E_N(C),F_N(C,D)\ge
\left[\delta_j\Pr\{\operatorname{Bin}(N,p)=j\}(1-\eta)^j
       (1-K/M_j)_+-1/N\right]_+. \tag{939.4}
$$
Proof. For a scalar cell,
$L(W)=\sup_\xi\{2\operatorname{Re}\xi^*Z-\xi^*A\xi\}$.
Thus $L$ is positively homogeneous and subadditive. Completing the square
shows that the loss at any trial $\xi$ is $(\xi-\xi_e)^*A_e(\xi-\xi_e)$,
where $\xi_e=A_e^{-1}Z_e$ is the unique maximizer for word $e$.

Let $\mathcal H_j$ consist of exactly $j$ hard symbols $i\ge1$, with core $c$
elsewhere; pad symbols are outside this set. It contains $M_j$ words.
For each such word $D_{0,e}=u_j=p^j(1-p)^{N-j}w^j$ and
$$
W_e=u_jD_e^{(a)}\left[\bigotimes_{\ell\in J}
 \begin{pmatrix}1&z\\z&1\end{pmatrix}\otimes I_{J^c}\right]D_e^{(a)}
\ge u_j(1-z)^j(D_e^{(a)})^2,
$$
where $D_e^{(a)}$ multiplies a high bit at $\ell\in J$ by $a_{i_\ell}$.
The notation for the tensor factors includes their original site order.
Inverting the one-site matrices gives
$(-\xi_e,1)=W_e^{-1}|P_N\rangle/\langle P_N|W_e^{-1}|P_N\rangle$.
Consequently its singleton-high coordinate is
$(\xi_e)_\ell=z/a_{i_\ell}$ on $J$, and zero off $J$.
For a nonempty high set $I\subseteq J$ it is
$(-1)^{|I|+1}\prod_{\ell\in I}z/a_{i_\ell}$; other coordinates vanish.
In particular $L(W_e)=u_j[1-(1-z^2)^j]$, consistent with the tensor return.

Restricting the quadratic loss to singleton-high coordinates bounds it below by
$u_j(1-z)^j\sum_\ell|b_{e,\ell}(\xi_\ell-(\xi_e)_\ell)|^2$,
where $b_{e,\ell}=a_{i_\ell}$ on $J$ and $1$ off $J$.
Loss $<\delta_ju_j$ forces $|a_{i_\ell}\xi_\ell-z|<z/4$ on $J$
and $|\xi_\ell|<z/4$ elsewhere. A fixed complex $\xi$ can satisfy these
conditions for at most one word: different locations conflict since $a_i\le1/8$;
different scales conflict since the intervals
$(3z/(4a_i),5z/(4a_i))$ for $\operatorname{Re}\xi_\ell$ are disjoint.

In output cell $y$, apply this loss estimate to $\sum_{e\in\mathcal H_j}q_{ye}W_e$.
All but at most one word have loss at least $\delta_ju_j$, so optimizing the
common trial vector gives deficit at least
$\delta_ju_j(\sum_{e\in\mathcal H_j}q_{ye}-\max_{e\in\mathcal H_j}q_{ye})$.
Every nonzero hard cell is faithful; an empty hard cell has both terms zero.
Subadditivity separates all outside words, regardless of how they mix into $y$.
Summing cells, using $\max_eq_{ye}\le1$, gives
$$
\sum_e L(W_e)-\sum_yL\left(\sum_e q_{ye}W_e\right)
\ge\delta_ju_j(M_j-K)_+.
$$
Lemma 939.1 bounds the actual recomputed high population by the second sum;
(939.2) bounds the original high population below by the first sum minus $1/N$.
The single retained effect $H_+$ proves (939.4) for both comparisons. Every
environmental decoder preserves that effect, even when it mixes all sectors.

If (939.3) fails, on a subsequence $K_N\le[N(m_N+1)]^L$ for some finite $L$.
Choose a fixed integer $j>L$. Then $K_N/M_j\to0$, whereas
$\Pr\{\operatorname{Bin}(N,\lambda/N)=j\}\to e^{-\lambda}\lambda^j/j!>0$
and $(1-\eta)^j\to1$. The strictly positive bound contradicts vanishing error.
There is no restriction on relative growth: $m/(m+1)\ge2/3$ suffices in this step.

Conversely, keep each word with at most $r$ non-core symbols as a separate
classical output and combine the rest into one overflow symbol, as in
[XII Theorem 937.3 and Corollary 937.4](https://github.com/the-omega-institute/trureturing-source-theories/blob/01d6d8dc17f71160079e846aca001581b36615e3/docs/develop/theory/ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_XII.md#937-collective-environmental-memory-retained-spectrum-and-exact-overflow-storage).
Its charged dimension is exactly $K(r)=\sum_{j=0}^r\binom Nj(m+1)^j+
\mathbf1_{r<N}$. Every kept reference block and its actual recomputed return
are unchanged. Both overflow returns have trace
$t_r=\Pr\{\operatorname{Bin}(N,p)>r\}$, so their half trace distance is at most
$t_r\le\lambda/(r+1)$. Decode kept words exactly and overflow to any fixed word:
the remaining positive remainders still have that same trace, proving the $F$ bound.
For $1\le r<N$, $K(r)\le3[N(m+1)]^r$. Under (939.3), take for example
$r=\min(N,\lfloor\tfrac12\log K/\log[N(m+1)]\rfloor)$ eventually.
Then $r\to\infty$ and the construction fits the cap; when $r=N$ all words fit.
The zero-cutoff and full-storage endpoints have $K(0)=2$ and $K(N)=(m+2)^N$.
This proves sufficiency at the actual positive $s_N$, completing the equivalence.

## 940. A physical moving-support quantum obstruction to this population proof

**Proposition 940.1 (Two output dimensions retain hard-scale population).**
For each fixed $m\ge2$, the original rare reference and source of §938 admit
physical two-dimensional, noncommuting-output environmental CPTP encoders,
varying with $s\downarrow0$, whose recomputed retained high population tends to
$\theta_m>0$, although factoring the limiting compressed reference only on its
limiting environmental support predicts zero. Hence the measured population
scale converse cannot be inferred for arbitrary quantum outputs.

Proof. Put $t_i=\beta_i/\alpha_i$ and $\theta=\sum_i\alpha_it_i^2=\theta_m$.
Measure the physical label and prepare
$\omega_i(\varepsilon)=|v_i\rangle\langle v_i|$,
$v_i=(|0\rangle+\sqrt\varepsilon t_i|1\rangle)/\sqrt{1+\varepsilon t_i^2}$.
This is CPTP, with no modification of the input source or reference.
Write its whitened blocks $A_\varepsilon=\sum\alpha_i\omega_i$,
$Z_\varepsilon=\sum\beta_i\omega_i$, $D_\varepsilon=\sum d_i\omega_i$.
At fixed $\varepsilon>0$ the common support is two-dimensional and $A_\varepsilon>0$.
The fixed-support small-$s$ factor has upper-right and bottom blocks
$M_\varepsilon=A_\varepsilon^{-1/2}Z_\varepsilon$ and
$N_\varepsilon=(D_\varepsilon-M_\varepsilon^*M_\varepsilon)^{1/2}$.
Indeed the bounded root factors have upper triangular limits with positive
diagonal blocks; their Gram equations uniquely force these formulas on this
fixed faithful support. Also $0<\theta<1$ by the strictly positive word Schur complements.
Using $\sum\alpha_i=1$, $\sum\alpha_it_i=0$, $\sum\beta_it_i=\theta$, obtain
$$
A_{00}=1-\varepsilon\theta+O(\varepsilon^2),\quad
A_{01}=O(\varepsilon^{3/2}),\quad A_{11}=\varepsilon\theta+O(\varepsilon^2),
\quad Z_{01}=\sqrt\varepsilon\theta+O(\varepsilon^{3/2}),\quad
Z_{00},Z_{11}=O(\varepsilon),\quad D_\varepsilon\to|0\rangle\langle0|.
$$
The small eigenvector of $A_\varepsilon$ differs from $|1\rangle$ by
$O(\varepsilon^{3/2})$, giving
$M_\varepsilon\to\sqrt\theta|1\rangle\langle0|$ and
$N_\varepsilon\to\sqrt{1-\theta}|0\rangle\langle0|$.
For each $\varepsilon_l\downarrow0$, choose $s_l\downarrow0$ so the actual
root factor is within $1/l$ of its fixed-$\varepsilon_l$ limit. Its limiting return
is the pure state with vector
$\sqrt\theta|1\rangle_H|1\rangle_E+\sqrt{1-\theta}|2\rangle_H|0\rangle_E$.
Its high population is $\theta$, matching the original population limit
$h_{m,s}\to\theta$; its retained coherence is zero.
Yet $W_\varepsilon\to I_H\otimes|0\rangle\langle0|$, whose support-restricted
factor would return $P\otimes|0\rangle\langle0|$. Explicitly the actual limit is
$T=(\begin{smallmatrix}|0\rangle\langle0|&\sqrt\theta|1\rangle\langle0|\\
0&\sqrt{1-\theta}|0\rangle\langle0|\end{smallmatrix})$;
$T^*T=I_H\otimes|0\rangle\langle0|$, but its strict upper block has rows
outside the limiting support. Since $\theta_m\to1/4$, diagonal choices in $m$
retain a nonzero population with only two quantum output dimensions.
For comparison, a measured rare encoder with $L$ symbols has high population
at most $3z^2wL+\eta\rho_m$. Indeed $Z_y=Z_{h,y}+Z_{0,y}$ has opposite-sign
hard and pad parts, so $Z_y^2\le Z_{h,y}^2+Z_{0,y}^2$; use
$(\sum a_iq_i)^2\le3\sum a_i^2q_i$ for $0\le q_i\le1$, obtained by expanding
the square and using $\sum_{k>i}a_k\le a_i$. Division by the corresponding
hard and pad contributions to $A_y$, then summation, gives that bound.
For $L=2$ it tends to zero as $m\to\infty$, unlike the quantum population.
This does not violate Lemma 939.1, nor prove small full comparison error.
It invalidates dropping those support defects or treating quantum outputs as
shared scalar trials. General quantum scale necessity remains outstanding;
XII §937.2's $\log K/\log N\to\infty$ necessity and §937.3's upper bound remain valid.

## 941. Sources and verification boundary

All new claims are `repo-derived`: the matched-threshold brief supplied the
multi-hit separation route, the untagged-width brief the finite-$s$ Schur trial,
and `petz-collective-superpoly-scale-proof.txt` the physical support-defect example.
The singleton manuscript `petz-collective-measured-width-volume.txt` was also read
for its shared physical, Schur-trial and quantum-comparator scaffolding;
this volume incorporates the stronger matched-threshold derivation.
XII §§935–937 supply the unchanged CQ family, entropy, spectrum and overflow method;
[XII §936](https://github.com/the-omega-institute/trureturing-source-theories/blob/01d6d8dc17f71160079e846aca001581b36615e3/docs/develop/theory/ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_XII.md#936-untagged-product-compression-at-finite-true-entropy-loss)
concerns product encoders and is not used as an unflagged collective converse.
No external priority is claimed. Exact rational checks verified the inverse-column
and leverage identities for $j=1,2,3$; 45 positive-matrix tests checked the quantum
finite-$s$ inequality. For the physical $m=3$ example, $\theta=0.22327888295865006$;
at $\varepsilon=10^{-6},10^{-8}$ the fixed-$\varepsilon$ high populations were
$0.22327331058784702,0.22327882722610712$. Actual positive-$s$ roots computed
at 65-digit precision, respectively at $s=10^{-30},10^{-38}$, gave
$0.22327331058701415382,0.22327882722610632191$. XII's read bytes were checked
equal to the exact pinned Git blob. These checks supplement the proofs,
not their universal quantifiers.

## 追加锚（本行以下为增补区）

## 942. Source-weighted bridge channels and coefficient four without commuting cost

This append is derived against Theory revision `2bbcd39261082ca86fc1d13e2209f2e6c96fdf47`,
Continuation XII §938 and Continuation XIII §§939–941. All spaces are finite dimensional.
Use natural logarithms, Umegaki relative entropy and the full trace norm, so quantum
Pinsker reads $\|\rho-\sigma\|_1^2\le2D(\rho\Vert\sigma)$.
Here $T$ denotes a positive likelihood; its square root is the operator called $T$ in §938.

Let $\mathcal E=\mathrm{id}_H\otimes\mathcal E_E$ be an environmental pinching,
and let $B$ be a faithful density such that
$$
 B_0:=\mathcal E(B)=Q\otimes\tau,\qquad
 \mathcal E_E(\tau)=\tau,\qquad [B,B_0]=0,
$$
where $Q,\tau$ are faithful densities. Let $A=\mathcal E(A)$ be any density and set
$$
\begin{aligned}
 P&=\operatorname{Tr}_E A,& R_0&=P\otimes\tau,&
 T&=B_0^{-1/2}BB_0^{-1/2},\\
 x&=D(A\Vert R_0),& J&=-\operatorname{Tr}A\log T,&
 \Delta&=D(A\Vert B)-D(P\Vert Q).
\end{aligned}
$$
Environmental pinching preserves the retained marginal, so $\operatorname{Tr}_E B=Q$.
Thus the actual ordinary Petz return and its source error are
$$
 R=\sqrt B\,(Q^{-1/2}PQ^{-1/2}\otimes I_E)\sqrt B,
 \qquad e=\|A-R\|_1.
$$
No faithfulness of $A$ or $P$ is assumed.

**Theorem 942.1 (Source bridge, exact loss and coefficient six).** The map
$$
 \Phi(X)=\sqrt T\,\mathcal E(X)\sqrt T
$$
is CPTP, and
$$
 \mathcal E(T)=I,\qquad R=\Phi(R_0),\qquad
 \Delta=x+J,\qquad x,J\ge0. \tag{942.1}
$$
At every loss, including zero,
$$
 e\le\min\{2,\,2\sqrt{1-e^{-J}}+\sqrt{2x}\}
 \le\sqrt{6\Delta}. \tag{942.2}
$$
Consequently $e^2/\Delta\le6$ whenever $\Delta>0$.
For every integer $N\ge1$ and every CPTP map $\Lambda_N$ on the joint $N$-copy input,
the same-channel comparison satisfies
$$
\begin{aligned}
 d_N(\Lambda_N)
 &:=\|\Lambda_N(A^{\otimes N})-\Lambda_N(R^{\otimes N})\|_1\\
 &\le\min\{2,\,2\sqrt{1-e^{-NJ}}+\sqrt{2Nx}\}
 \le\sqrt{6N\Delta}. \tag{942.3}
\end{aligned}
$$
Here $R^{\otimes N}$ is precisely the ordinary Petz return of $P^{\otimes N}$
for reference $B^{\otimes N}$ and the retained partial trace; its entropy loss is $N\Delta$.

*Proof.* A pinching is self-adjoint for the trace pairing and a bimodule map
over its fixed algebra. In particular $B_0^{-1/2}$ lies in that algebra, giving
$\mathcal E(T)=B_0^{-1/2}\mathcal E(B)B_0^{-1/2}=I$.
Complete positivity of $\Phi$ is immediate, and for every matrix $X$,
$$
 \operatorname{Tr}\Phi(X)
 =\operatorname{Tr}T\mathcal E(X)
 =\operatorname{Tr}\mathcal E(T)X=\operatorname{Tr}X.
$$
Also $\mathcal E(R_0)=R_0$. The assumed commutation gives
$\sqrt B=\sqrt T\sqrt{B_0}=\sqrt{B_0}\sqrt T$, so the ordinary return is exactly
$$
 R=\sqrt T\bigl[\sqrt{B_0}
       (Q^{-1/2}PQ^{-1/2}\otimes I_E)\sqrt{B_0}\bigr]\sqrt T
   =\sqrt T R_0\sqrt T=\Phi(R_0).
$$
This calculation uses neither $[P,Q]=0$ nor $[R_0,T]=0$.

For singular $P$, positivity and $\operatorname{Tr}_E A=P$ imply
$\operatorname{supp}A\subseteq\operatorname{supp}P\otimes H_E
=\operatorname{supp}R_0$: for $v\in\ker P$, the nonnegative diagonal
expectations of $A$ on $v\otimes H_E$ sum to zero, and positivity annihilates
that whole subspace. Thus $x$ is finite. Entropy expressions use logarithms of
$A,P,R_0$ on their supports, with $0\log0=0$.
Commutation also gives $\log B=\log B_0+\log T$, while tensor logarithms give
$$
 D(A\Vert B_0)-D(P\Vert Q)=D(A\Vert P\otimes\tau)=x.
$$
Subtracting $\operatorname{Tr}A\log T$ proves the exact split.

Since $A$ is fixed by $\mathcal E$,
$\operatorname{Tr}AT=\operatorname{Tr}A\mathcal E(T)=1$.
For the spectral resolution $T=\sum_k t_k F_k$, the numbers
$w_k=\operatorname{Tr}AF_k\ge0$ sum to one and satisfy $\sum_k w_kt_k=1$.
Scalar logarithmic Jensen gives $J=-\sum_k w_k\log t_k\ge0$.
Exponential Jensen and Cauchy--Schwarz give
$$
 q:=\operatorname{Tr}A\sqrt T
   =\sum_k w_k e^{(\log t_k)/2}
   \ge e^{-J/2},\qquad q\le\sqrt{\sum_k w_kt_k}=1. \tag{942.4}
$$
Vectorizing $\sqrt A$ and $\sqrt T\sqrt A$ gives unit purifications of
$A$ and $\Phi(A)=\sqrt T A\sqrt T$ with overlap $q$.
The pure-state trace formula and partial-trace contraction therefore yield
$$
 \|A-\Phi(A)\|_1^2\le4(1-q^2)
 \le4(1-e^{-J})\le4J. \tag{942.5}
$$
Contractivity of the CPTP map $\Phi$ and supported quantum Pinsker give
$$
 \|\Phi(A)-R\|_1
 =\|\Phi(A)-\Phi(R_0)\|_1
 \le\|A-R_0\|_1\le\sqrt{2x}.
$$
The triangle inequality proves the first part of (942.2), and
$(2\sqrt J+\sqrt{2x})^2\le(4+2)(J+x)$ proves its second part.

The ordinary return tensorizes by its displayed formula. For $N$ copies,
the tensor purifications of $A^{\otimes N}$ and
$\Phi^{\otimes N}(A^{\otimes N})$ have overlap $q^N$.
Their reduced states are thus at distance at most
$2\sqrt{1-q^{2N}}\le2\sqrt{1-e^{-NJ}}$.
The remaining comparison to
$\Phi^{\otimes N}(R_0^{\otimes N})=R^{\otimes N}$ is at most $\sqrt{2Nx}$
by contraction and $D(A^{\otimes N}\Vert R_0^{\otimes N})=Nx$.
Apply the triangle inequality, then contract both states by the same $\Lambda_N$.
The trivial bound two and the preceding scalar Cauchy--Schwarz argument prove
(942.3). No step divides by $x,J$ or $\Delta$. $\square$

**Theorem 942.2 (Symmetric bridges without commuting cost).** In the setting above,
assume the symmetric bridge form of §938 is given by
$$
\begin{gathered}
 B=B_0^{1/2}(I+U)B_0^{1/2},\qquad U=U^*,\qquad\|U\|<1,\\
 [U,B_0]=0,\qquad\mathcal E(U)=0,\qquad\mathcal E(U^2)=U^2.
\end{gathered}
$$
Then $T=I+U$, and with
$$
 C=-\tfrac12\log(I-U^2),\qquad a=\mathcal E(\sqrt T)
$$
one has
$$
 C\ge0,\qquad J=\operatorname{Tr}AC,\qquad
 a\ge e^{-C/4},\qquad
 \|A-\Phi(A)\|_1^2\le4(1-e^{-J/2})\le2J. \tag{942.6}
$$
In particular, without any assumption $[R_0,C]=0$,
$$
 e\le\min\{2,\,2\sqrt{1-e^{-J/2}}+\sqrt{2x}\},
 \qquad e^2\le4(x+J)=4\Delta. \tag{942.7}
$$
For the same $d_N(\Lambda_N)$ as in Theorem 942.1,
$$
 d_N(\Lambda_N)
 \le\min\{2,\,2\sqrt{1-e^{-NJ/2}}+\sqrt{2Nx}\}
 \le\sqrt{4N\Delta}. \tag{942.8}
$$
There is also no requirement $[A,C]=0$ or $[P,Q]=0$.

*Proof.* Bimodularity gives
$\mathcal E(U^{2j})=U^{2j}$ and $\mathcal E(U^{2j+1})=0$.
The norm-convergent logarithm and square-root series consequently give
$$
 \mathcal E\log(I+U)=\tfrac12\log(I-U^2)=-C,
 \qquad a=f(U^2),\qquad
 f(t)=\frac{\sqrt{1+\sqrt t}+\sqrt{1-\sqrt t}}2.
$$
Since $A$ is pinched, this proves $J=\operatorname{Tr}AC$.
For $0\le t<1$, writing $u=\sqrt{1-t}$, scalar AM--GM gives
$$
 f(t)^2=\frac{1+u}{2}\ge\sqrt u,
 \qquad f(t)\ge(1-t)^{1/8}.
$$
Functional calculus proves $a\ge e^{-C/4}$.
Taking the expectation against $A$ gives
$$
 q=\operatorname{Tr}A\sqrt T
   =\operatorname{Tr}Aa
   \ge\operatorname{Tr}A e^{-C/4}
   \ge\exp\bigl(-\operatorname{Tr}AC/4\bigr)=e^{-J/4}. \tag{942.9}
$$
The last inequality is scalar Jensen in the probability law
$\operatorname{Tr}AG_c$ of the spectral projections $G_c$ of $C$.
Substitute (942.9) into $\|A-\Phi(A)\|_1^2\le4(1-q^2)$ to obtain (942.6).
The second leg remains at most $\sqrt{2x}$ by Theorem 942.1. Hence
$$
 e^2\le(\sqrt{2J}+\sqrt{2x})^2\le4(J+x),
$$
including $\Delta=0$. Tensoring the same two source purifications gives
$q^N\ge e^{-NJ/4}$; the remaining Pinsker leg is still $\sqrt{2Nx}$.
This proves (942.8). $\square$

The noncommuting cost occurs already for two qubits. Take $Q=	au=I_2/2$,
pinch the environment in its computational basis, and take
$U=operatorname{diag}(1/2,1/3)otimessigma_x$ and
$A=R_0=|+
anglelangle+|otimes	au$. Then $U^2$ has two distinct
retained eigenvalues, so $[R_0,C]
e0$. All hypotheses of Theorem 942.2 hold.

XII Theorem 938.1 supplies the symmetric exact split and $age e^{-C/4}$.
Theorem 942.2 extends the linear bound of XII Theorem 938.3 to arbitrary
commutation between $R_0$ and $C$. The estimates apply uniformly over finite
dimensions and faithful $B$, including singular $A,P$ and bridge strengths
approaching saturation. The same-channel comparisons use the exact
partial-trace return and apply to each common measurement on the two
$N$-copy states. The unrestricted retained-rank-two problem remains open.

The proof uses the spectral theorem, scalar Jensen, purification contraction
and quantum Pinsker. Pinned comparisons include XII Theorems 917.3 and 938.1–938.3,
IV Theorem 355.1, I Theorem 58.1, VI Theorem 469.1 and XIII §§939–941. These
identifiers locate the earlier asymptotic, transverse-fibre, centralizer and
return-recomputation results in the Theory repository.

## 追加锚（本行以下为增补区）

## 943. A commuting-source bridge and a nonresonant symmetric obstruction

Read against Theory `05941498dcb87d2e34c23b376b1ccf51dbe70467`, verified as
the shared checkout's HEAD. Keep the finite-dimensional, natural-logarithm,
full-trace-norm conventions of §942. The spectral Jensen method is inherited
from I §38 and IV §351; the following statements concern its precise scope.

**Theorem 943.1 (Source commutation and supported references).** Let
$\mathcal E=\mathrm{id}_H\otimes\mathcal E_E$ be an environmental pinching,
$A=\mathcal E(A)$ a density, and $B\ge0$ a density with
$B_0=\mathcal E(B)=Q\otimes\tau>0$. Assume
$\operatorname{supp}A\subseteq\operatorname{supp}B$ and $[A,B_0]=0$.
Set
$$
\begin{gathered}
P=\operatorname{Tr}_E A,\quad R_0=P\otimes\tau,\quad
K=\sqrt B B_0^{-1/2},\quad \Phi(X)=K\mathcal E(X)K^*,\\
x=D(A\Vert R_0),\quad J=\operatorname{Tr}A(\log B_0-\log B),\quad
\Delta=D(A\Vert B)-D(P\Vert Q),\\
R=\sqrt B(Q^{-1/2}PQ^{-1/2}\otimes I)\sqrt B,\quad e=\|A-R\|_1.
\end{gathered}
$$
The logarithm of $B$ is evaluated on its support. Then $\Phi$ is CPTP,
$R=\Phi(R_0)$, $\Delta=x+J$, and $x,J\ge0$. Moreover
$$
e\le\min\{2,\,2\sqrt{1-e^{-J}}+\sqrt{2x}\}\le\sqrt{6\Delta}.
\tag{943.1}
$$
For every $N\ge1$ and common CPTP map $\Lambda_N$,
$$
\|\Lambda_N(A^{\otimes N})-\Lambda_N(R^{\otimes N})\|_1
\le\min\{2,\,2\sqrt{1-e^{-NJ}}+\sqrt{2Nx}\}
\le\sqrt{6N\Delta}.
\tag{943.2}
$$
The same supported-singular-$B$ extension holds for Theorem 942.1 under its
alternative hypothesis $[B,B_0]=0$, without requiring $[A,B_0]=0$.

*Proof.* Bimodularity gives
$\mathcal E(K^*K)=B_0^{-1/2}\mathcal E(B)B_0^{-1/2}=I$, proving trace
preservation. The conjugation and pinching both act completely positively. Since $R_0$ is pinched,
$KR_0K^*=R$. Tensor logarithms give
$D(A\Vert B_0)-D(P\Vert Q)=D(A\Vert R_0)=x$, hence $\Delta=x+J$.
These factorization and split identities need neither commutation assumption.
Positivity gives $\operatorname{supp}A\subseteq\operatorname{supp}P\otimes H_E$,
so $x$ is finite, also for singular $P$.

Choose common eigenvectors $u_i$ of $A,B_0$, with eigenvalues $a_i,b_i$,
and eigenvectors $v_j$ of $B$, with eigenvalues $\lambda_j$. On nonzero weights put
$$
w_{ij}=a_i|\langle u_i,v_j\rangle|^2,\qquad L_{ij}=\lambda_j/b_i.
$$
Zero-$a_i$ rows are omitted. Support inclusion makes every $\lambda_j=0$
weight zero, so all logarithms below have positive arguments. The law satisfies
$$
\sum w_{ij}=1,\qquad
\sum w_{ij}L_{ij}=\operatorname{Tr}(AB_0^{-1}B)
=\operatorname{Tr}(AB_0^{-1}\mathcal E(B))=1,\qquad
\sum w_{ij}\log L_{ij}=-J.
\tag{943.3}
$$
Here $AB_0^{-1}$ lies in the pinching's fixed algebra. Thus logarithmic
Jensen gives $J\ge0$, while exponential Jensen and Cauchy--Schwarz give
$$
q:=\operatorname{Tr}AK=\sum w_{ij}\sqrt{L_{ij}}
\ge e^{-J/2},\qquad q\le1.
\tag{943.4}
$$
Vectorizing $\sqrt A$ and $K\sqrt A$ gives unit purifications of $A$ and
$\Phi(A)$ with overlap $q$. Therefore
$\|A-\Phi(A)\|_1\le2\sqrt{1-e^{-J}}$.
Contraction and Pinsker bound the remaining leg to $\Phi(R_0)$ by $\sqrt{2x}$.
The triangle inequality and scalar Cauchy--Schwarz prove (943.1).
The tensor purifications have overlap $q^N$, the Pinsker budget is $Nx$,
and the ordinary return tensorizes, proving (943.2), including zero loss.
For $[B,B_0]=0$ instead, use §942's spectral law of
$T=B_0^{-1/2}BB_0^{-1/2}$; it still has mean one, and support inclusion
annihilates its zero-eigenvalue weights. The rest of that proof is unchanged.
$\square$

**Proposition 943.2 (The resonance hypothesis cannot simply be deleted).**
On two qubits let $0<t<1/4$, $0<\delta<1$, and set
$$
\begin{gathered}
D=\operatorname{diag}(\delta,1),\quad Q=D/(1+\delta),\quad \tau=I_2/2,\quad
\psi=(1,1)^T/\sqrt2,\quad P=|\psi\rangle\langle\psi|,\quad A=P\otimes\tau,\\
H=\begin{pmatrix}0&1\\1&1\end{pmatrix},\quad X=\sigma_x,\quad
B=\tfrac12(Q^{1/2}\otimes I)(I+tH\otimes X)(Q^{1/2}\otimes I).
\end{gathered}
$$
Pinch the environment in its computational basis. Then $B>0$ is a density,
$\mathcal E(B)=B_0=Q\otimes\tau$, and $U=tH\otimes X$ obeys
$\|U\|<1$, $\mathcal E(U)=0$, $\mathcal E(U^2)=U^2$.
Both $[B,B_0]$ and $[A,B_0]$ are nonzero. With the actual return and loss,
there is a sequence of these faithful references for which
$$
\Delta=J>0,\qquad e^2/J\longrightarrow6,\qquad
\frac{1-q^2}{J}\longrightarrow\frac32,
\qquad q=\operatorname{Re}\operatorname{Tr}A\sqrt B B_0^{-1/2}.
\tag{943.5}
$$
Consequently $e^2\le4\Delta$ and $q\ge e^{-J/2}$ both fail for all
sufficiently late members of that sequence, although every other symmetric
hypothesis of Theorem 942.2 holds and the source is a product.

*Proof.* Positivity follows from $t\|H\|<1$; pinching proves normalization
and the retained marginal $Q$. In the environmental $X$ basis put
$$
M_\pm=\begin{pmatrix}\delta&\pm t\sqrt\delta\\
\pm t\sqrt\delta&1\pm t\end{pmatrix},\qquad
K_\pm=\sqrt{M_\pm}D^{-1/2},\qquad v_\pm=K_\pm\psi.
$$
The actual source and return are respectively $\frac12(P\oplus P)$ and
$R=\frac12(|v_+\rangle\langle v_+|\oplus|v_-\rangle\langle v_-|)$.
Here $x=0$, and cancellation of the common scalar normalization gives exactly
$$
J=\langle\psi,[\log D-\tfrac12(\log M_++\log M_-)]\psi\rangle.
\tag{943.6}
$$
Write $a_\pm=1\pm t$, $c_\pm=1-t^2/a_\pm$. The identity
$\sqrt M=(M+\sqrt{\det M}I)/\sqrt{\operatorname{Tr}M+2\sqrt{\det M}}$
gives, as $\delta\downarrow0$ at fixed $t$,
$$
K_\pm\longrightarrow L_\pm=
\begin{pmatrix}\sqrt{c_\pm}&0\\\pm t/\sqrt{a_\pm}&\sqrt{a_\pm}\end{pmatrix}.
\tag{943.7}
$$
The small and large eigenvalues of $M_\pm$ are
$\delta c_\pm+O(\delta^2)$ and $a_\pm+O(\delta)$.
Their eigenprojections rotate by $O(\sqrt\delta)$, so
$$
\log M_\pm-\log D\longrightarrow
\operatorname{diag}(\log c_\pm,\log a_\pm).
$$
The off-diagonal error is $O(\sqrt\delta(1+|\log\delta|))$; the diagonal
errors are $O(\delta(1+|\log\delta|))$. It follows that
$$
J_0(t):=\lim_{\delta\downarrow0}J
=-\tfrac14\log[(a_+c_+)(a_-c_-)]
=-\tfrac14\log(1-3t^2+t^4)=\tfrac34t^2+O(t^4).
\tag{943.8}
$$
Also $L_\pm\psi=\psi\pm th+O(t^2)$, where
$h=(0,3/(2\sqrt2))^T$. For these real vectors,
$\||\psi\rangle\langle h|+|h\rangle\langle\psi|\|_1=2\|h\|$.
Thus $e_0(t):=\lim_{\delta\downarrow0}e$ satisfies
$e_0(t)/t\to3/\sqrt2$ and $e_0(t)^2/t^2\to9/2$.
The equally weighted squared norms of $v_\pm$ sum to one because $(K_+^*K_++K_-^*K_-)/2=I$.
The purification overlap is therefore normalized, and its limiting series is
$$
q_0(t)=\tfrac14\sum_{s=\pm1}
\left[\sqrt{1-\frac{t^2}{1+st}}+\sqrt{1+st}
+\frac{st}{\sqrt{1+st}}\right]
=1-\tfrac9{16}t^2+O(t^4).
\tag{943.9}
$$
Equations (943.8)–(943.9) give
$1-q_0^2=9t^2/8+O(t^4)$, whereas
$e^{-J_0/2}=1-3t^2/8+O(t^4)$, proving both strict separations in the limit.

Take the finite diagonal sequence
$t_n=1/(n+4)$, $\delta_n=t_n^8$, $n\ge1$.
Uniformly for $0\le t\le1/4$ and small $\delta$, (943.7)'s root error is
$O(\sqrt\delta)$ and the logarithm error above is
$O(\sqrt\delta(1+|\log\delta|))$.
Consequently $e-e_0=O(t_n^4)$, $q-q_0=O(t_n^4)$ and
$J-J_0=O(t_n^4(1+|\log t_n|))$ on this sequence.
These are $o(t_n)$, $o(t_n^2)$ and $o(t_n^2)$ in the respective comparisons,
so (943.5), eventual positive loss and the strict failures follow for actual
finite faithful references. No entropy is evaluated at $\delta=0$. $\square$

I §38 supplies the product-source spectral moment method. IV §351 supplies a
fixed-faithful opposite-pure boundary jet, and I §77 and IV §§350, 361 already
give limiting-six results. Theorem 943.1 allows pinched, correlated sources
and supported singular references. Proposition 943.2 realizes the failure of
the two §942 estimates with a product source and a symmetric nonresonant bridge
on two qubits. The unrestricted rank-two upper bound remains open.

## 追加锚（本行以下为增补区）

## 944. A sharp two-pole row theorem and finite-loss ordinary Petz recovery

This supplement is read against Theory source commit
`eecae9634c24a5fd1d73a3746456a90361f780d8`, in particular
[§943](#943-a-commuting-source-bridge-and-a-nonresonant-symmetric-obstruction)
and [I §40](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_I.md#40-a-spectrum-independent-ordinary-petz-bound-for-two-retained-blocks).
The estimate applies to retained references with at most two distinct eigenvalues,
product sources and coherent joint references. The coefficient tends uniformly to six
as the relative perturbation tends to zero, even when the reference spectral floor collapses.
Use finite-dimensional complex Hilbert spaces, natural logarithms, ordinary
traces, the Hilbert–Schmidt norm $\|\cdot\|_2$, and the full trace norm
$\|\cdot\|_1$.

**Theorem 944.1 (Sharp two-pole Sylvester row inequality).** For $a,b>0$ and
$c_1,c_2\in\mathbb C$,
$$
\left|\frac{c_1}{2a}+\frac{c_2}{\sqrt b(\sqrt a+\sqrt b)}\right|^2
\le\frac32\int_0^\infty
 \frac{|c_1/(s+a)+c_2/(s+b)|^2}{s+a}\,ds.
\tag{944.1}
$$
The constant $3/2$ is the optimal constant uniform in $a,b$. For $a=b$ the
optimal constant is $1/2$; for each distinct positive pair it is strictly less
than $3/2$, with supremum $3/2$ as $b/a\downarrow0$.

*Proof.* Scale $s$ by $a$, so that $a=1$, and put $q=b/a=y^2$.
In $L^2([0,\infty),ds/(s+1))$ the functions
$f_1(s)=(s+1)^{-1}$ and $f_q(s)=(s+q)^{-1}$ have Gram matrix
$$
G(q)=\begin{pmatrix}1/2&g(q)\\g(q)&h(q)\end{pmatrix},\qquad
 g(q)=\frac{q-1-\log q}{(q-1)^2},\quad
 h(q)=\frac{\log q-1+1/q}{(q-1)^2}.
\tag{944.2}
$$
These integrals follow by partial fractions, or by differentiating
$\int_0^\infty[(s+1)(s+q)]^{-1}ds=\log q/(q-1)$.
For $q\ne1$, strict linear independence gives
$r(q):=h(q)-2g(q)^2>0$. Orthogonalizing $f_q$ against $f_1$ gives
$$
\begin{aligned}
c^*G(q)c&=\tfrac12|c_1+2g(q)c_2|^2+r(q)|c_2|^2,\\
\tfrac12c_1+\ell(q)c_2
 &=\tfrac12(c_1+2g(q)c_2)+(\ell(q)-g(q))c_2,\qquad
 \ell(q)=\frac1{y(1+y)}.
\end{aligned}
$$
Thus the exact squared dual norm, also for complex coefficients, is
$$
C(q)=\frac12+\frac{(\ell(q)-g(q))^2}{r(q)}.
\tag{944.3}
$$
Cauchy–Schwarz attains this norm by choosing the two orthogonal coordinates
proportional to their Riesz coefficients. Consequently $C(q)\le3/2$ is
equivalent to $r(q)-(\ell(q)-g(q))^2\ge0$.

Here is a complete positivity proof for that scalar expression. Put
$z=2\log y/(y^2-1)>0$. Direct substitution into (944.2) gives
$$
(1-y^2)^2\{r(q)-(\ell(q)-g(q))^2\}
=z(y^2+2/y-3)-3(z-1)^2.
\tag{944.4}
$$
Dividing its right side by $z$ reduces positivity to
$$
y^2+2/y+3\ge3(z+z^{-1}).
\tag{944.5}
$$
Write $y=e^u$, so $z=e^{-u}u/\sinh u$. Multiplying the difference in
(944.5) by the positive quantity $4e^u u\sinh u$ for $u\ne0$ gives
$$
f(u)=2u(e^{4u}+2e^{2u}-3+2e^u-2e^{-u})
      -3(e^{4u}-2e^{2u}+1)-12u^2.
\tag{944.6}
$$
The entire power series of $f$ has zero coefficients in degrees zero through
five. For $k\ge2$ its degree-$k$ coefficient multiplied by $k!$ is
$$
A_k=(k/2-3)4^k+(2k+6)2^k
       +4k(1+(-1)^k)-24\,\mathbf1_{k=2}.
$$
For $k\ge6$ these are positive: the first term is nonnegative, the second
positive, and the third nonnegative. Hence $f(u)>0$ for $u>0$.
For $u=-v<0$, expand the entire function $e^{4v}f(-v)$. Again its first
six coefficients vanish. For $k\ge2$, divide its degree-$k$ coefficient
multiplied by $k!$ by $k4^k$; the result is
$$
b_k=\frac45(5/4)^k-\frac{3k}4+\frac94-\frac3k
       -\frac43(3/4)^k+(6/k-2)2^{-k}.
$$
Its degree-six coefficient multiplied by $6!$ is $1200>0$.
For $k\ge6$ the sum of the first two terms of $b_k$ increases, since its
increment is $(1/5)(5/4)^k-3/4>0$, already positive at $k=6$.
The terms $-3/k$ and $-(4/3)(3/4)^k$ also increase. The increment of the
last term is $2^{-k}(1+3/(k+1)-6/k)>0$. Thus $b_k\ge b_6>0$ for every
$k\ge6$, and $f(-v)>0$ for $v>0$. This proves (944.5) strictly when
$y\ne1$, hence $C(q)<3/2$.

At $q=1$ both poles coincide and direct integration gives the exact constant
$1/2$. As $q\downarrow0$, $g(q)=O(1+|\log q|)$,
$h(q)\sim q^{-1}$ and $\ell(q)\sim q^{-1/2}$. Formula (944.3) then gives
$C(q)\to3/2$, proving optimality. Scaling back multiplies both sides by
$a^{-2}$ and proves (944.1). $\square$

**Lemma 944.2 (Finite displacement of the physical output row).** Define the
following absolute constant entirely in terms of (944.2):
$$
C_0=\sup_{x>0,\ x\ne1}
 \frac{|x-1|}{x(1+x)^2\sqrt{r(x^2)}}<\infty.
\tag{944.7}
$$
For $0\le\eta<1$, define
$$
\begin{aligned}
L(\eta)=\max_{\sqrt{1-\eta}\le p\le\sqrt{1+\eta}}
 \max(1,p^2)\left(
 \frac{2}{p+1}\sqrt{\frac32}
 +\frac{|p-1|C_0}{(p+1)\min(1,p)}\right)^2.
\end{aligned}
\tag{944.8}
$$
This is a finite, dimension-independent function, with
$L(0)=3/2$ and $L(\eta)=3/2+O(\eta)$ as $\eta\downarrow0$.
If $a,b,\lambda>0$ and $(1-\eta)a\le\lambda\le(1+\eta)a$, then
$$
\left|\frac{c_1}{\sqrt a(\sqrt\lambda+\sqrt a)}
       +\frac{c_2}{\sqrt b(\sqrt\lambda+\sqrt b)}\right|^2
\le L(\eta)\int_0^\infty
 \frac{|c_1/(s+a)+c_2/(s+b)|^2}{s+\lambda}\,ds
\tag{944.9}
$$
for arbitrary complex $c_1,c_2$.

*Proof.* First justify the finiteness in (944.7), rather than assuming a
uniform inverse Gram bound at coincident poles. The displayed function is
continuous away from $x=1$, since $r>0$. The formulas (944.2) give
$$
\begin{gathered}
r(q)\sim q^{-1}\quad(q\downarrow0),\qquad
r(q)=\frac{(q-1)^2}{36}+O((q-1)^3)\quad(q\to1),\\
r(q)\sim\frac{\log q}{q^2}\quad(q\to\infty).
\end{gathered}
$$
Consequently the limits of the function in (944.7) as $x$ tends to zero,
one, and infinity are respectively $1,3/4,0$. Continuity on the remaining
compact intervals proves $C_0<\infty$.

Scale $a$ to one and put $x=\sqrt{b/a}$, $p=\sqrt{\lambda/a}$.
Use first the row-one Gram matrix $G(x^2)$ for the functional with coordinates
$$
\ell_p(1)=\frac1{p+1},\qquad
\ell_p(x^2)=\frac1{x(p+x)}.
$$
The exact coordinate identity
$$
\frac1{x(p+x)}-\frac{2}{(p+1)x(1+x)}
 =\frac{(p-1)(x-1)}{x(p+x)(p+1)(1+x)}
\tag{944.10}
$$
shows that this functional is $2/(p+1)$ times the row-one functional of
Theorem 944.1, plus a functional zero on the first coordinate. The latter
has squared dual norm equal to its second coordinate squared divided by
$r(x^2)$, as is also immediate from the orthogonal coordinates in (944.3).
The triangle inequality for the dual Hilbert norm, (944.7), and
$p+x\ge\min(1,p)(1+x)$ therefore bound the row-one dual norm by
$$
\frac{2}{p+1}\sqrt{\frac32}
 +\frac{|p-1|C_0}{(p+1)\min(1,p)}.
\tag{944.11}
$$
Pointwise in $s\ge0$,
$(s+p^2)^{-1}\ge\max(1,p^2)^{-1}(s+1)^{-1}$.
Replacing the row-one energy by the row-$p$ energy thus costs at most
$\max(1,p^2)$ in the squared constant. If $x=1$ there is only one pole;
the row-one functional has squared norm $1/2$, and scaling it by
$2/(p+1)$ gives the same bound without any correction term.
Scaling back contributes $a^{-2}$ to both sides. Taking the maximum over
the allowed $p$ proves (944.9). The maximum in (944.8) is on a compact
positive interval. On that interval $p=1+O(\eta)$ as $\eta\downarrow0$,
which proves the claimed expansion and $L(0)=3/2$. $\square$

**Theorem 944.3 (Finite-loss recovery for a two-eigenvalue retained reference).**
Let $H,E$ be finite dimensional with $m=\dim E\ge1$. Let $P$ be any density on $H$ and let $Q>0$ be a density on $H$ with at most two distinct eigenvalues. Put
$$
A=P\otimes I_E/m,\qquad D=Q\otimes I_E/m.
$$
Let $B$ be a joint density with $\operatorname{Tr}_E B=Q$ and write
$$
H_B=B-D,\qquad
\eta=\|D^{-1/2}H_BD^{-1/2}\|_{\mathrm{op}}<1.
$$
Thus $B\ge(1-\eta)D>0$. No block-diagonal, pinching, or commutation
hypothesis on $B$ is required. Define the actual ordinary Petz return and
actual relative-entropy loss by
$$
\begin{gathered}
R=\sqrt B\,(Q^{-1/2}PQ^{-1/2}\otimes I_E)\sqrt B,\\
\Delta=D(A\Vert B)-D(P\Vert Q),\qquad e=\|A-R\|_1.
\end{gathered}
$$
Then, with the explicit function (944.8),
$$
\boxed{\quad e^2\le4L(\eta)\Delta.\quad}
\tag{944.12}
$$
In particular $e^2\le(6+O(\eta))\Delta$ uniformly over $m,Q,P,B$.
The constant implicit in $O(\eta)$ is absolute; no lower bound on the
smallest eigenvalue of $Q$ is imposed, even along a varying family.
Singular $P$ is allowed, with $0\log0=0$. At $\Delta=0$ one has $R=A$.

*Proof.* The ordinary partial-trace Petz map is CP and trace preserving:
for any retained $X$ the trace of its output is
$\operatorname{Tr}[(Q^{-1/2}XQ^{-1/2})\operatorname{Tr}_E B]
=\operatorname{Tr}X$. It sends $Q$ to $B$, so $R$ is a density.
The following specific Gram factors give the actual source and return:
$$
M_0=\sqrt A,\qquad M_1=\sqrt B D^{-1/2}\sqrt A,\qquad
M_0M_0^*=A,\quad M_1M_1^*=R,\quad
\|M_0\|_2^2=\|M_1\|_2^2=1.
\tag{944.13}
$$
Indeed $D^{-1/2}AD^{-1/2}=Q^{-1/2}PQ^{-1/2}\otimes I_E$.
The order of the right factors $D^{-1/2}\sqrt A$ is essential when $P$
does not commute with $Q$.

Set $G_D(s)=(D+sI)^{-1}$ and $G_B(s)=(B+sI)^{-1}$.
Product logarithms on the support of $A$ give
$D(A\Vert D)=D(P\Vert Q)$ and hence
$\Delta=\operatorname{Tr}A(\log D-\log B)$.
The exact second resolvent identity is
$$
G_B-G_D=-G_DH_BG_D+G_DH_BG_BH_BG_D.
\tag{944.14}
$$
It is important to cancel the first term before interpreting the second as
the actual loss. Write $G_D(s)=g_s\otimes I_E$, with
$g_s=(Q/m+sI_H)^{-1}$. Then
$$
\operatorname{Tr}A G_D(s)H_BG_D(s)
 =\frac1m\operatorname{Tr}_H\left[g_sPg_s\operatorname{Tr}_E H_B\right]
 =0
\tag{944.15}
$$
because $\operatorname{Tr}_E H_B=0$. Thus, exactly and without a Taylor
remainder,
$$
\Delta=\int_0^\infty
 \operatorname{Tr}A G_D(s)H_BG_B(s)H_BG_D(s)\,ds\ge0.
\tag{944.16}
$$
Each integrand is a squared norm after inserting $\sqrt A$ and
$G_B^{1/2}$. Faithfulness bounds it near zero, and it is $O(s^{-3})$
at infinity; the linear term in (944.14) is $O(s^{-2})$.
If one uses the narrower hypothesis of §943, an environmental pinching
$\mathcal E$ with $\mathcal E(B)=D$ instead proves (944.15) by
$\mathcal E(H_B)=0$, trace self-adjointness, and the fact that
$G_DAG_D$ is fixed by $\mathcal E$. This is precisely where pinching
removes the linear entropy term. Neither argument replaces $B$ by its
pinching inside $G_B$ or $\log B$; the coherent quadratic energy in
(944.16) is retained.

Let $d_j$ be the distinct eigenvalues of $D$ and $Pi_j$ the corresponding
spectral projections, for at most two values of $j$. Independently choose an
orthonormal eigenbasis $v_ell$ of the physical $B$, with eigenvalues
$lambda_ell$. For $S=sqrt B-sqrt D$, the mixed Sylvester equation gives
$$
sqrt B S+Ssqrt D=H_B,qquad
langle v_ell,SPi_j u
angle
=rac{langle v_ell,H_BPi_j u
angle}{sqrt{lambda_ell}+sqrt{d_j}}
	ag{944.17}
$$
for every vector $u$. Decompose the retained source
$P=sum_alpha p_alpha|psi_alpha
anglelanglepsi_alpha|$ and choose an
environment basis $(e_k)$. For each $ell,alpha,k$ put
$c_j=langle v_ell,H_BPi_j(psi_alphaotimes e_k)
angle$.
Each coefficient collects the entire multiplicity of its pole.
The formulas below use a zero second coefficient with a repeated pole if
$Q$ is scalar.
Using columns $\psi_\alpha\otimes e_k$ in the Hilbert–Schmidt norm,
(944.17) gives
$$
\|M_1-M_0\|_2^2
 =\sum_{\alpha,k,\ell}\frac{p_\alpha}{m}
 \left|\sum_{j=1}^2
 \frac{c_j}{\sqrt{d_j}(\sqrt{\lambda_\ell}+\sqrt{d_j})}\right|^2.
\tag{944.18}
$$
The spectral expansion of $G_B$ in (944.16) gives exactly
$$
\Delta=\sum_{\alpha,k,\ell}\frac{p_\alpha}{m}
 \int_0^\infty\frac1{s+\lambda_\ell}
 \left|\sum_{j=1}^2\frac{c_j}{s+d_j}\right|^2ds.
\tag{944.19}
$$
Each input column uses two poles. The coefficients $c_j$ include all coherences of $H_B$.

Order the eigenvalues of $B,D$ increasingly with multiplicity. The order bounds
$(1-\eta)D\le B\le(1+\eta)D$ and the min–max principle give
$(1-\eta)d_\ell^\uparrow\le\lambda_\ell^\uparrow
 \le(1+\eta)d_\ell^\uparrow$.
Every $d_\ell^\uparrow$ is one of $d_1,d_2$. Thus each physical output
row can be paired with one input pole $a=d_\ell^\uparrow$, using the other
pole as $b$ in Lemma 944.2; interchange the two coefficients when needed.
Repeated eigenvalues cause no difficulty, including $Q=I_H/2$.
Comparing (944.18) and (944.19) row by row proves
$$
a^2:=\|M_1-M_0\|_2^2\le L(\eta)\Delta.
\tag{944.20}
$$
Finally
$R-A=(M_1-M_0)M_1^*+M_0(M_1-M_0)^*$.
Schatten Hölder and the two unit norms in (944.13) give $e\le2a$.
This proves (944.12), its zero-loss case and all uniformity claims.
No perturbative remainder or inverse lower spectral floor entered the proof.
$\square$

**Corollary 944.4 (Classical flags with arbitrary positive weights).** Let
$w_j>0$, $\sum_jw_j=1$, and let $B_j>0$ be retained qubit densities with
$$
\sum_j w_jB_j=Q>0,\qquad
\max_j\|Q^{-1/2}(B_j-Q)Q^{-1/2}\|_{\mathrm{op}}\le\eta<1.
$$
For any retained density $P$, set
$$
A=\bigoplus_j w_jP=P\otimes\tau,\quad
B=\bigoplus_j w_jB_j,\quad \tau=\operatorname{diag}(w_j),\quad
R=\bigoplus_j w_j\sqrt{B_j}Q^{-1/2}PQ^{-1/2}\sqrt{B_j}.
$$
Then $R$ is the actual ordinary Petz return, and with
$\Delta=D(A\Vert B)-D(P\Vert Q)$ one has (944.12) and (944.20), using
$D=Q\otimes\tau$ and the factors (944.13). This statement allows
nontracial $\tau$ but requires a genuinely classical flag reference in the
specified flag basis.

*Proof.* Put $H_j=B_j-Q$. The marginal condition is
$\sum_jw_jH_j=0$. Product logarithms and block logarithms give
$$
\begin{aligned}
\Delta
 &=\sum_jw_j\operatorname{Tr}P(\log Q-\log B_j)\\
 &=\sum_jw_j\int_0^\infty
 \operatorname{Tr}P\,G_Q(s)H_jG_{B_j}(s)H_jG_Q(s)\,ds.
\end{aligned}
\tag{944.21}
$$
The linear resolvent contribution cancels only after summing:
$\sum_jw_j\operatorname{Tr}P G_QH_jG_Q=0$ at every $s$.
Pinching in the flag basis fixes $B$ itself and generally does not give
$Q\otimes\tau$; that pinching cannot be used as the cancellation argument.
Individual logarithmic differences in the first line of (944.21) need not
be nonnegative.

Within each flag use right eigenvectors of $Q$ and left eigenvectors of
$B_j$. The proof of (944.18)–(944.20) applies to the positive energy of that
flag, with the same $L(\eta)$, and summing with weights $w_j$ proves
(944.20). More explicitly the global factors are
$$
M_0=\bigoplus_j\sqrt{w_j}\sqrt P,\qquad
M_1=\bigoplus_j\sqrt{w_j}\sqrt{B_j}Q^{-1/2}\sqrt P.
$$
Their squared norms are respectively one and
$\operatorname{Tr}[(Q^{-1/2}PQ^{-1/2})\sum_jw_jB_j]=1$.
Only these global factors are normalized: a returned factor in an individual
flag need not have squared norm one, even though $B_j$ is a density.
The final Hölder step is therefore valid globally and proves (944.12).
$\square$

**Corollary 944.5 (Normalized purification and finite-copy consequence).**
In either Theorem 944.3 or Corollary 944.4 put
$$
c=\operatorname{Tr}(M_0^*M_1),\quad
q=\operatorname{Re}c=1-\tfrac12\|M_1-M_0\|_2^2,\quad
\gamma=\max\{0,1-L(\eta)\Delta/2\}.
$$
The root fidelity satisfies $F(A,R)\ge|c|\ge\gamma$. For every integer
$N\ge1$ and every common CPTP map $\Lambda_N$,
$$
\begin{aligned}
\|\Lambda_N(A^{\otimes N})-\Lambda_N(R^{\otimes N})\|_1
 &\le2\sqrt{1-\gamma^{2N}}\\
 &\le\min\{2,\,2\sqrt{N L(\eta)\Delta}\}.
\end{aligned}
\tag{944.22}
$$
Here $R^{\otimes N}$ is precisely the ordinary Petz return from
$P^{\otimes N}$ with reference $B^{\otimes N}$ under the tensor partial
trace. Consequently $N L(\eta)\Delta\to0$ implies indistinguishability
under every such collective processing.

*Proof.* Vectorize the actual matrices $M_0,M_1$ in (944.13). They are unit
vectors whose reduced states are $A,R$, and their overlap is $c$.
Normalization gives the exact identity for $q$, and (944.20) gives
$q\ge1-L(\eta)\Delta/2$. Cauchy–Schwarz gives $|c|\le1$; the overlap
bound for purifications gives $F(A,R)\ge|c|\ge\max(0,q)\ge\gamma$.
The overlap can be complex; the tensor argument uses $|c^N|=|c|^N$,
not an unjustified lower bound on $\operatorname{Re}(c^N)$.
The trace norm between the tensor powers of these two pure purifications
is $2\sqrt{1-|c|^{2N}}$. Partial trace and $\Lambda_N$ contract it,
proving the first line of (944.22). If $L(\eta)\Delta\le2$, Bernoulli's
inequality gives $1-\gamma^{2N}\le N L(\eta)\Delta$; if it is larger,
the bound by two proves the second line directly. Tensor products of
positive square roots and retained inverses in the ordinary Petz formula
prove its claimed tensorization. $\square$

**Proposition 944.6 (The limiting coefficient six is sharp in this class).**
There exist two-qubit instances of Theorem 944.3 with an environmental
pinching $\mathcal E(B)=D$, relative norm $\eta\to0$, and a collapsing
retained spectral floor, such that
$$
\Delta>0,\qquad \frac{\|A-R\|_1^2}{\Delta}\longrightarrow6,
\qquad \frac{\|M_1-M_0\|_2^2}{\Delta}\longrightarrow\frac32.
\tag{944.23}
$$
Thus neither six in the small-relative-perturbation trace estimate nor
$3/2$ in its source-weighted purification estimate can be decreased
uniformly. The same supremum can be approached with faithful $P$.

*Proof.* Use the physical family of §943.2, but first take a directional
limit at each fixed faithful retained reference. This avoids relying on a
Taylor remainder uniform in a collapsing eigenvalue. Write
$$
\begin{gathered}
D_\delta=\operatorname{diag}(\delta,1),\quad Q_\delta=D_\delta/(1+\delta),
\quad \psi=(1,1)^T/\sqrt2,\quad P=|\psi\rangle\langle\psi|,\\
W=\begin{pmatrix}0&1\\1&1\end{pmatrix},\quad X=\sigma_x,\quad
B_{t,\delta}=\tfrac12(Q_\delta^{1/2}\otimes I)
                  (I+tW\otimes X)(Q_\delta^{1/2}\otimes I),\\
A=P\otimes I_2/2,\qquad D=Q_\delta\otimes I_2/2.
\end{gathered}
$$
For $0<\delta<1$ and $0<t<1/4$, this is a faithful density, has retained
marginal $Q_\delta$, and has pinching $D$ in the computational environment
basis. Its relative norm is exactly
$\eta=t\|W\|_{\mathrm{op}}=t(1+\sqrt5)/2$.
In the environmental $X$ basis define
$$
V_\delta=\begin{pmatrix}0&\sqrt\delta\\\sqrt\delta&1\end{pmatrix},\quad
M_\pm=D_\delta\pm tV_\delta,\quad
K_\pm=\sqrt{M_\pm}D_\delta^{-1/2},\quad v_\pm=K_\pm\psi.
$$
The actual source and return are
$\tfrac12(P\oplus P)$ and
$\tfrac12(|v_+\rangle\langle v_+|\oplus|v_-\rangle\langle v_-|)$.
The scalar normalizations cancel from the logarithmic loss, giving exactly
$$
\Delta=\langle\psi,[\log D_\delta
          -\tfrac12(\log M_++\log M_-)]\psi\rangle.
\tag{944.24}
$$
At every fixed $\delta>0$ the roots and logarithms are analytic near $t=0$.
The Sylvester derivative, with right preconditioning, is
$$
\left.\frac{dK_+}{dt}\right|_{t=0}
=T_\delta=
\begin{pmatrix}
0&\sqrt\delta/(1+\sqrt\delta)\\
1/(1+\sqrt\delta)&1/2
\end{pmatrix},\qquad h_\delta=T_\delta\psi.
\tag{944.25}
$$
The derivative for $K_-$ is $-T_\delta$. Consequently
$$
\lim_{t\downarrow0}\frac{\|M_1-M_0\|_2^2}{t^2}=\|h_\delta\|^2,
\qquad
\lim_{t\downarrow0}\frac{e}{t}
 =\||h_\delta\rangle\langle\psi|+|\psi\rangle\langle h_\delta|\|_1
 =2\|h_\delta\|.
\tag{944.26}
$$
For the last equality, $h_\delta,\psi$ are real and $\|\psi\|=1$;
the two eigenvalues of that Hermitian matrix are
$\langle\psi,h_\delta\rangle\pm\|h_\delta\|$, giving the stated full
trace norm. Equation (944.25) gives
$h_\delta\to(0,3/(2\sqrt2))^T$ and hence
$\|h_\delta\|^2\to9/8$ as $\delta\downarrow0$.

The quadratic resolvent coefficient in (944.24), again at fixed $\delta$,
is
$$
\begin{aligned}
C_\delta
&:=\lim_{t\downarrow0}\Delta/t^2
 =\int_0^\infty\langle\psi,
  (D_\delta+s)^{-1}V_\delta(D_\delta+s)^{-1}
  V_\delta(D_\delta+s)^{-1}\psi\rangle ds\\
&=\frac14+\frac{\delta}{2}h(\delta)
                +(\delta/2+\sqrt\delta)g(\delta).
\end{aligned}
\tag{944.27}
$$
For completeness the integrand before integration is
$$
\frac12\left\{
 \frac{\delta}{(s+\delta)(s+1)^2}
 +\frac1{s+1}\left(\frac{\sqrt\delta}{s+\delta}
                         +\frac1{s+1}\right)^2\right\},
$$
which proves (944.27) using (944.2) and
$\int_0^\infty(s+1)^{-3}ds=1/2$.
It is positive, and $\delta h(\delta)\to1$ while
$(\delta+\sqrt\delta)g(\delta)\to0$. Thus $C_\delta\to3/4$.
Equations (944.26)–(944.27) prove the fully faithful directional limits
$$
\lim_{\delta\downarrow0}\lim_{t\downarrow0}\frac{e^2}{\Delta}
=\frac{4(9/8)}{3/4}=6,\qquad
\lim_{\delta\downarrow0}\lim_{t\downarrow0}
 \frac{\|M_1-M_0\|_2^2}{\Delta}=\frac32.
$$
To obtain actual finite instances, choose $\delta_n\downarrow0$, and for
each fixed $\delta_n$ choose $0<t_n<\min(1/4,1/n)$ so that both ratios
are within $1/n$ of their fixed-$\delta_n$ directional limits and
$\Delta>0$. Analyticity and $C_{\delta_n}>0$ ensure this choice.
Then $\eta_n\to0$, all references remain faithful, and (944.23) follows.
This also independently establishes sharpness in addition to §943.2's
explicit matched path $\delta=t^8$; no entropy is evaluated at $\delta=0$.
Finally replace $P$ at each finite tuple by
$(1-\epsilon)P+\epsilon I_2/2$ with sufficiently small $\epsilon>0$.
The product-source loss is linear in $P$, the Petz return is linear in $P$,
and both norms are continuous. Positive loss and ratios arbitrarily close
to the displayed ones persist, proving the faithful-source assertion.
$\square$

**Provenance.** The two-pole estimate and its application to the finite-loss recovery
are repo-derived. The proof uses the normalized purification amplitudes and the exact
resolvent formula with the physical reference. Independent Codex CLI and GPT Pro reviews
checked the scalar series, the mixed spectral rows and the normalization. The general
coherent nontracial environment and the optimal constant at fixed positive relative
perturbation remain open.

## 追加锚（本行以下为增补区）

## 945. Sharp finite-loss recovery along completely separated retained spectra

This supplement is read against Theory source commit
`401f768e02f0efc2d8e9cce8f4e2f06bde0dee94`, specifically
[§944](#944-a-sharp-two-pole-row-theorem-and-finite-loss-ordinary-petz-recovery)
and [I §77](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_I.md#77-exact-fixed-vector-coefficient-in-the-retained-hierarchy).
It extends the finite-loss product-source argument of §944 along completely
separated spectra. The number of distinct retained eigenvalues, rather than
the retained dimension, controls the coefficient. The source here is the
actual tracial product source, whereas I §77 concerns an optimized Gibbs
source at a fixed retained vector. The two statements have different
hypotheses even though their supremal hierarchical coefficients agree.
All spaces are finite dimensional. Logarithms are natural, traces are
ordinary, and the trace norm is the full trace norm.

**Theorem 945.1 (Uniform separated-spectrum finite-loss estimate).** Fix
$k\ge2$. Let $Q>0$ be a retained density with exactly $k$ distinct eigenvalues
$0<q_1<\cdots<q_k$, with arbitrary positive multiplicities, and set
$$
\delta=\max_{1\le j<k}\frac{q_j}{q_{j+1}},\qquad
\ell=\log(1/\delta),\qquad
\varepsilon=\eta+\ell^{-1/2}.
\tag{945.1}
$$
Let $P$ be any retained density, including a singular density. For any
environment of dimension $m\ge1$, put
$$
\begin{gathered}
A=P\otimes I_E/m,\qquad D=Q\otimes I_E/m,\qquad
H_B=B-D,\\
\operatorname{Tr}_E B=Q,\qquad
\eta=\|D^{-1/2}H_BD^{-1/2}\|_{\mathrm{op}}<1.
\end{gathered}
\tag{945.2}
$$
Here $B$ is a joint density with arbitrary joint coherence; no commutation,
pinching or classical-flag hypothesis is imposed. In particular
$B\ge(1-\eta)D>0$. Define the actual ordinary Petz return, true finite loss,
and error by
$$
\begin{gathered}
R=\sqrt B\,(Q^{-1/2}PQ^{-1/2}\otimes I_E)\sqrt B,\\
\Delta=D(A\Vert B)-D(P\Vert Q),\qquad e=\|A-R\|_1,\\
M_0=\sqrt A,\qquad M_1=\sqrt B D^{-1/2}\sqrt A,\qquad
 a^2=\|M_1-M_0\|_2^2.
\end{gathered}
\tag{945.3}
$$
Uniformly over $P,B,m$, multiplicities and the absolute spectral scale,
$$
\begin{aligned}
a^2&\le\left(k-\tfrac12+O_k(\eta+\ell^{-1/2})\right)\Delta,\\
e^2&\le\left(4k-2+O_k(\eta+\ell^{-1/2})\right)\Delta
\end{aligned}
\qquad(\eta\to0,\ \delta\to0).
\tag{945.4}
$$
A concrete, deliberately coarse version is as follows: if
$\eta\le1/4$ and $\ell\ge(48k)^2$, set
$$
K_k=k-\tfrac12+128k^2(\eta+\ell^{-1/2}).
$$
Then $a^2\le K_k\Delta$ and $e^2\le4K_k\Delta$.
At zero loss $R=A$. In particular the one-copy coefficient tends uniformly
to ten when $k=3$. This is a theorem in the separated tracial product
class; it does not assert a global three-pole or rank-three constant.

**Lemma 945.2 (Mixed-row dual norm, with its row index).** Let
$0<d_1<\cdots<d_k$, with adjacent ratios at most $\delta$, and pair the
physical row value $\lambda$ with the ascending pole $d_i$ by
$(1-\eta)d_i\le\lambda\le(1+\eta)d_i$. On the span of
$f_j(s)=(s+d_j)^{-1}$, give a vector $f$ the squared norm
$$
\|f\|_\lambda^2=\int_0^\infty\frac{|f(s)|^2}{s+\lambda}\,ds,
$$
and define the complex linear functional
$$
\mathcal L_\lambda\left(\sum_jc_j f_j\right)
 =\sum_j\frac{c_j}{\sqrt{d_j}(\sqrt\lambda+\sqrt{d_j})}.
\tag{945.5}
$$
Its exact squared dual norm $C_i(\mathbf d,\lambda)$ satisfies
$$
C_i(\mathbf d,\lambda)
 =i-\tfrac12+O_k(\eta+\ell^{-1/2}).
\tag{945.6}
$$
Thus the limiting row constants are $1/2,3/2,\ldots,k-1/2$.
The maximum is $k-1/2$; that value is not the limit in every row.
With the numerical hypotheses of Theorem 945.1, the absolute error in
(945.6) is at most $128k^2(\eta+\ell^{-1/2})$.

*Proof.* Scaling $s$ and every pole by $d_i$ multiplies both the squared
functional and its comparison energy by $d_i^{-2}$. We may therefore take
$d_i=1$ and $1-\eta\le\lambda\le1+\eta$. Work first in
$\mathcal H=L^2((0,\infty),ds/(1+s))$. There are $i-1$ low poles
$r_j<1$, one aligned pole, and $h=k-i$ high poles
$1<z_1<\cdots<z_h$. Every low pole is at most $\delta$, every high pole
is at least $1/\delta$, and successive ratios remain separated.

Use the low functions $u_j=\sqrt{r_j}/(s+r_j)$ and the aligned function
$u_*=\sqrt2/(s+1)$. Direct integration gives
$$
\begin{aligned}
\|u_j\|_{\mathcal H}^2
 &=\frac{1-r_j+r_j\log r_j}{(1-r_j)^2}=1+O(r_j\log(1/r_j)),\\
|\langle u_j,u_l\rangle_{\mathcal H}|
 &\le\frac{\sqrt{r_jr_l}\log(r_l/r_j)}{r_l-r_j}
 \quad(r_j<r_l),\\
\|u_*\|_{\mathcal H}^2&=1,\qquad
|\langle u_j,u_*\rangle_{\mathcal H}|
 =O(\sqrt{r_j}\log(1/r_j)).
\end{aligned}
\tag{945.7}
$$
For example the first formula is obtained by differentiating
$\int_0^\infty[(s+1)(s+r)]^{-1}ds=\log(1/r)/(1-r)$.
The low-low bound follows by dropping the factor $(s+1)^{-1}$ and
integrating two simple resolvents. Hence its right side is
$O(\sqrt\delta\,\ell)$, uniformly over all separated low pairs.
The weighted $L^1$ norms that will also be used are
$$
\|u_j\|_{L^1(ds/(1+s))}
 =\frac{\sqrt{r_j}\log(1/r_j)}{1-r_j}\le1,
\qquad
\|u_*\|_{L^1(ds/(1+s))}=\sqrt2.
\tag{945.8}
$$
The first inequality is $t\le2\sinh(t/2)$ with $t=\log(1/r_j)$.

For the high poles set
$$
\begin{gathered}
V_z(s)=\frac z{s+z},\qquad I_z=\mathbf1_{[0,z]},\\
L_1=\log(1+z_1),\qquad
L_j=\log(1+z_j)-\log(1+z_{j-1})\quad(j\ge2),\\
v_1=V_{z_1}/\sqrt{L_1},\qquad
v_j=(V_{z_j}-V_{z_{j-1}})/\sqrt{L_j}\quad(j\ge2).
\end{gathered}
\tag{945.9}
$$
For $z\ge1$,
$$
\|V_z-I_z\|_{\mathcal H}^2
 \le\int_0^z\frac{s^2}{z^2(1+s)}\,ds
      +\int_z^\infty\frac{z^2}{s^2(1+s)}\,ds\le1.
\tag{945.10}
$$
Replacing each $V$ by $I$ in (945.9) gives exactly orthonormal disjoint
interval functions. Moreover $L_1\ge\ell$ and
$L_j\ge\ell-\log2\ge\ell/2$ for $\ell\ge2$. Each replacement error is
at most $2/\sqrt{L_j}=O(\ell^{-1/2})$. Also
$\|v_j\|_\infty\le1/\sqrt{L_j}$, since the $V_z$ increase in $z$ and
lie between zero and one. Equations (945.8) and (945.10) therefore
control all cross terms with the low and aligned functions. These
functions form a basis of the full $k$-pole span, including every high
pole. Its Gram matrix satisfies
$$
G_1=I_k+O_k(\ell^{-1/2}).
\tag{945.11}
$$
There is no omitted high-pole contribution to the span.

For the actual row measure, pointwise comparison gives
$$
\frac1{1+\eta}G_1\le G_\lambda\le\frac1{1-\eta}G_1.
\tag{945.12}
$$
In the same basis the functional coordinates $b_\lambda$ are
$$
\begin{gathered}
\mathcal L_\lambda(u_j)=\frac1{\sqrt\lambda+\sqrt{r_j}},\qquad
\mathcal L_\lambda(u_*)=\frac{\sqrt2}{\sqrt\lambda+1},\\
\mathcal L_\lambda(V_z)=\frac{\sqrt z}{\sqrt\lambda+\sqrt z}\in[0,1].
\end{gathered}
\tag{945.13}
$$
The high coordinates, including differences in (945.9), are
$O(\ell^{-1/2})$. Thus, uniformly over the whole row interval,
$$
\begin{aligned}
b_\lambda
 &=b_0+O_k(\eta+\ell^{-1/2}),\\
b_0&=(\underbrace{1,\ldots,1}_{i-1},\ 1/\sqrt2,
             \underbrace{0,\ldots,0}_{k-i}),\\
C_i(\mathbf d,\lambda)
 &=b_\lambda^*G_\lambda^{-1}b_\lambda
 =\|b_0\|^2+O_k(\eta+\ell^{-1/2})
 =i-\tfrac12+O_k(\eta+\ell^{-1/2}).
\end{aligned}
\tag{945.14}
$$
This also proves the assertion for complex coefficients: it is the exact
dual norm in a finite-dimensional complex Hilbert space.

Here are constants for the quantitative assertion. For $\ell\ge4$,
(945.7)–(945.10) bound each entry of $G_1-I_k$ by
$12/\sqrt\ell$, so $E_0:=12k/\sqrt\ell$ bounds its operator norm.
Indeed the high replacement errors are at most $3/\sqrt\ell$; their
Gram errors are at most $6/\sqrt\ell+9/\ell\le11/\sqrt\ell$.
The low and remaining cross errors are bounded respectively by
$4\delta\ell$, $2\sqrt\delta\ell$,
$2\sqrt2\sqrt\delta\ell$, and $2/\sqrt\ell$, all within the stated
entry bound. If $\ell\ge(48k)^2$ and $\eta\le1/4$, then $E_0\le1/4$,
$$
\|G_\lambda^{-1}-I_k\|_{\mathrm{op}}\le2(E_0+\eta),\qquad
\|b_\lambda-b_0\|\le2\sqrt k\,\varepsilon,\qquad
\|b_\lambda\|\le2\sqrt k.
$$
The first estimate follows directly from (945.12) and the eigenvalue
bounds $1-E_0\le G_1\le1+E_0$. The other two follow from (945.13),
$|\sqrt\lambda-1|\le\eta$, and $\sqrt\delta\le\ell^{-1/2}$.
Consequently
$$
|b_\lambda^*G_\lambda^{-1}b_\lambda-\|b_0\|^2|
 \le8k(E_0+\eta)+6k\varepsilon
 \le128k^2\varepsilon.
$$
This proves the explicit bound. $\square$

*Proof of Theorem 945.1.* We reproduce the physical normalization and
finite-entropy argument, since an abstract row estimate alone does not
identify the ordinary loss. The partial-trace Petz map is trace preserving:
$$
\operatorname{Tr}R
 =\operatorname{Tr}[(Q^{-1/2}PQ^{-1/2})\operatorname{Tr}_E B]=1.
$$
Thus the specific, correctly ordered factors in (945.3) satisfy
$$
M_0M_0^*=A,\qquad M_1M_1^*=R,\qquad
\|M_0\|_2^2=\|M_1\|_2^2=1.
\tag{945.15}
$$
In particular $D^{-1/2}AD^{-1/2}=Q^{-1/2}PQ^{-1/2}\otimes I_E$;
one must not commute $D^{-1/2}$ with $\sqrt A$.

Product logarithms, interpreted on the support of $P$, give
$$
D(A\Vert D)=D(P\Vert Q),\qquad
\Delta=\operatorname{Tr}A(\log D-\log B).
$$
Write $G_D(s)=(D+sI)^{-1}$ and $G_B(s)=(B+sI)^{-1}$. The exact second
resolvent identity and the exact marginal cancellation are
$$
\begin{aligned}
G_B-G_D&=-G_DH_BG_D+G_DH_BG_BH_BG_D,\\
\operatorname{Tr}A G_DH_BG_D
 &=\frac1m\operatorname{Tr}_H[g_sPg_s\operatorname{Tr}_E H_B]=0,
 \qquad g_s=(Q/m+sI_H)^{-1}.
\end{aligned}
\tag{945.16}
$$
Integrating the logarithmic resolvent formula therefore yields the true
finite loss, with no Taylor remainder or auxiliary denominator:
$$
\boxed{\displaystyle
\Delta=\int_0^\infty
 \operatorname{Tr}A G_D(s)H_BG_B(s)H_BG_D(s)\,ds.}
\tag{945.17}
$$
Its integrand is $\|G_B(s)^{1/2}H_BG_D(s)\sqrt A\|_2^2$.
Faithfulness controls the integral near zero, and its decay is $O(s^{-3})$
at infinity. All coherence of $B$ remains inside its physical resolvent.

Let $d_j=q_j/m$ and let $\Pi_j$ be the full spectral projections of $D$.
Choose an orthonormal eigenbasis $v_r$ of the actual $B$, with eigenvalues
$\lambda_r$, and write $P=\sum_\alpha p_\alpha
|\psi_\alpha\rangle\langle\psi_\alpha|$. Choose an environment basis
$(e_\beta)$. For each $r,\alpha,\beta$ put
$$
c_j=\langle v_r,H_B\Pi_j(\psi_\alpha\otimes e_\beta)\rangle.
$$
With $S=\sqrt B-\sqrt D$, the mixed Sylvester identity is
$$
\sqrt B S+S\sqrt D=H_B,\qquad
\langle v_r,S\Pi_j u\rangle
 =\frac{\langle v_r,H_B\Pi_j u\rangle}
        {\sqrt{\lambda_r}+\sqrt{d_j}}.
\tag{945.18}
$$
Consequently the actual amplitude and actual loss have the exact,
same-coefficient row decompositions
$$
\begin{aligned}
a^2&=\sum_{\alpha,\beta,r}\frac{p_\alpha}{m}
 \left|\sum_{j=1}^k
 \frac{c_j}{\sqrt{d_j}(\sqrt{\lambda_r}+\sqrt{d_j})}\right|^2,\\
\Delta&=\sum_{\alpha,\beta,r}\frac{p_\alpha}{m}
 \int_0^\infty\frac1{s+\lambda_r}
 \left|\sum_{j=1}^k\frac{c_j}{s+d_j}\right|^2ds.
\end{aligned}
\tag{945.19}
$$
Each $c_j$ already sums the entire input multiplicity at that pole. The
source weights are exactly $p_\alpha/m$, and there are no discarded
cross terms within a row.

Order the eigenvalues of $D,B$ increasingly with multiplicity. By
$(1-\eta)D\le B\le(1+\eta)D$ and min–max,
$$
(1-\eta)d_r^\uparrow\le\lambda_r^\uparrow
 \le(1+\eta)d_r^\uparrow.
\tag{945.20}
$$
Pair row $r$ with the pole $d_{i(r)}=d_r^\uparrow$. This uses eigenvalue
comparison only and assumes no alignment of the two eigenbases.
Lemma 945.2 bounds that row by $i(r)-1/2+O_k(\varepsilon)$, hence by
$k-1/2+O_k(\varepsilon)$. Summation in (945.19), with its nonnegative
weights, proves the amplitude bound. Finally
$$
R-A=(M_1-M_0)M_1^*+M_0(M_1-M_0)^*,\qquad e\le2a
\tag{945.21}
$$
by Schatten Hölder and (945.15). This proves every assertion, including
zero loss and singular $P$, without an inverse of $P$ or a spectral-floor
assumption. In fact zero loss implies $a=0$ for every $\eta<1$, even
outside the quantitative smallness range: (945.19) forces each
positive-weight row rational function to vanish identically, so linear
independence of its distinct simple poles forces all its $c_j$ to vanish.
$\square$

**Corollary 945.3 (The finite-copy estimate actually implied).** Use a valid
finite amplitude constant $K$ from Theorem 945.1, for example its displayed
$K_k$ in the specified range. Set
$$
c=\operatorname{Tr}(M_0^*M_1),\qquad
\operatorname{Re}c=1-a^2/2,\qquad
\gamma=\max\{0,1-K\Delta/2\}.
$$
Then the root fidelity obeys $F(A,R)\ge|c|\ge\gamma$. For every integer
$N\ge1$ and common CPTP map $\Lambda_N$,
$$
\begin{aligned}
\|\Lambda_N(A^{\otimes N})-\Lambda_N(R^{\otimes N})\|_1
 &\le2\sqrt{1-\gamma^{2N}}\\
 &\le\min\{2,\,2\sqrt{NK\Delta}\}.
\end{aligned}
\tag{945.22}
$$
Here $R^{\otimes N}$ is the ordinary return from $P^{\otimes N}$ for
reference $B^{\otimes N}$ under the tensor partial trace.
In particular $NK\Delta\to0$ implies vanishing error under all such
processing. No tensor sharpness assertion is made at nonvanishing total
loss.

*Proof.* Vectorization of $M_0,M_1$ gives unit purifications of $A,R$ by
(945.15); their overlap is $c$. Normalization gives its real part, and
the amplitude estimate gives $\operatorname{Re}c\ge1-K\Delta/2$.
The tensor purification overlap has modulus $|c|^N$. Its pure-state
trace distance is $2\sqrt{1-|c|^{2N}}$; partial trace and $\Lambda_N$
contract this quantity. Bernoulli's inequality proves the second line
when $K\Delta\le2$; otherwise the bound by two suffices.
Tensor products commute with the square roots and inverses in (945.3),
proving the stated return formula. This argument uses $|c|^N$, not an
assumed sign for $\operatorname{Re}(c^N)$. $\square$

**Theorem 945.4 (Sharp product-star witnesses, with optional matching of both
marginals).** For every $k\ge2$ there are physical instances of
Theorem 945.1 with exactly $k$ distinct retained eigenvalues,
$\eta\to0$, $\delta\to0$ and $\Delta>0$ such that
$$
\frac{a^2}{\Delta}\longrightarrow k-\tfrac12,\qquad
\frac{e^2}{\Delta}\longrightarrow4k-2.
\tag{945.23}
$$
The references are faithful. The sources may be chosen pure on the
retained system or faithful. The same limits can be attained with both
$\operatorname{Tr}_E B=Q$ and $\operatorname{Tr}_H B=I_2/2$.
Thus ten is sharp for $k=3$ in the separated tracial product class,
even under this additional environmental marginal condition.

*Proof.* For $0<\rho<1$ work first on an active retained space of dimension
$k$, and put
$$
\begin{gathered}
x_j=\rho^j\quad(0\le j<k),\qquad
T=\operatorname{diag}(x_0,\ldots,x_{k-1}),\qquad
Z=\operatorname{Tr}T,\qquad Q=T/Z,\\
\psi=k^{-1/2}(1,\ldots,1)^T,\qquad P=|\psi\rangle\langle\psi|,\\
F_{00}=1,\quad F_{0j}=F_{j0}=1\ (j\ge1),\quad
F_{jl}=0\ (j,l\ge1),\qquad V=T^{1/2}FT^{1/2},\\
M_\pm=T\pm tV,\qquad
B=\frac{M_+\oplus M_-}{2Z},\qquad
A=\tfrac12(P\oplus P),\qquad D=\tfrac1{2Z}(T\oplus T).
\end{gathered}
\tag{945.24}
$$
The direct sums specify the two orthogonal environment flags. For
$0<t\|F\|_{\mathrm{op}}<1$, $B$ is a faithful density, its retained
marginal is exactly $Q$, and
$\eta=t\|F\|_{\mathrm{op}}$. The adjacent retained ratio is $\delta=\rho$.
The conditional matrices $M_\pm/Z$ need not individually have trace one;
no individual flag is renormalized.

Set $K_\pm=\sqrt{M_\pm}T^{-1/2}$ and $v_\pm=K_\pm\psi$.
The actual return and loss are exactly
$$
\begin{gathered}
R=\tfrac12\bigl(|v_+\rangle\langle v_+|
                     \oplus|v_-\rangle\langle v_-|\bigr),\\
\Delta=\langle\psi,
 [\log T-\tfrac12(\log M_++\log M_-)]\psi\rangle.
\end{gathered}
\tag{945.25}
$$
Both the $Z$ and flag scalar logarithms cancel in this formula. In
particular it is the true ordinary loss, not a Gibbs-optimized loss.

At every fixed $\rho>0$, the square roots and logarithms are analytic
near $t=0$. The Sylvester derivative gives
$$
(K_+'(0))_{ab}=\frac{\sqrt{x_a}}{\sqrt{x_a}+\sqrt{x_b}}F_{ab},
\qquad K_-'(0)=-K_+'(0).
$$
For $h_\rho=K_+'(0)\psi$ this reads
$$
\begin{aligned}
(h_\rho)_0&=\frac1{\sqrt k}
 \left(\frac12+\sum_{j=1}^{k-1}\frac1{1+\sqrt{x_j}}\right),\\
(h_\rho)_j&=\frac{\sqrt{x_j}}{\sqrt k(1+\sqrt{x_j})}\quad(j\ge1),\\
h_\rho&\longrightarrow\frac{k-1/2}{\sqrt k}e_0
 \quad(\rho\downarrow0).
\end{aligned}
\tag{945.26}
$$
The two normalized global factors in (945.15) yield
$$
\lim_{t\to0}\frac{a^2}{t^2}=\|h_\rho\|^2,\qquad
\lim_{t\to0}\frac e{|t|}
 =\||h_\rho\rangle\langle\psi|+|\psi\rangle\langle h_\rho|\|_1
 =2\|h_\rho\|.
\tag{945.27}
$$
For the last equality, $h_\rho,\psi$ are real and $\|\psi\|=1$;
the two possibly nonzero eigenvalues are
$\langle\psi,h_\rho\rangle\pm\|h_\rho\|$. Individual returned flag
masses need not equal one half, and that fact does not alter the global
trace-norm calculation.

For completeness we compute the actual loss coefficient, including all
reverse rows. Write $G=(T+sI)^{-1}$ and
$G_\pm=(M_\pm+sI)^{-1}$. Applying the second resolvent identity to
both signs in (945.25) cancels the linear terms and gives exactly
$$
\Delta=\frac{t^2}{2}\int_0^\infty
 \langle\psi,G V(G_++G_-)V G\psi\rangle\,ds.
\tag{945.28}
$$
Thus at fixed $\rho>0$,
$$
\begin{aligned}
C_\rho:=\lim_{t\to0}\frac\Delta{t^2}
 &=\int_0^\infty\langle\psi,G V G V G\psi\rangle\,ds\\
 &=\frac1k\int_0^\infty\left\{
 \frac1{s+1}\left(\frac1{s+1}
       +\sum_{j=1}^{k-1}\frac{\sqrt{x_j}}{s+x_j}\right)^2
 +\sum_{j=1}^{k-1}\frac{x_j}{(s+x_j)(s+1)^2}
 \right\}\,ds.
\end{aligned}
\tag{945.29}
$$
The fixed positive $T$ and its relative order bounds justify dominated
convergence in (945.28). The first term of (945.29) is the top row and
the displayed sum contains every other nonzero row. By (945.7), its
first integral tends to $1/2+(k-1)$. Each reverse-row integral is
$$
x_j\int_0^\infty\frac{ds}{(s+x_j)(s+1)^2}
 =x_j\frac{x_j-1-\log x_j}{(x_j-1)^2}\longrightarrow0.
$$
Consequently
$$
C_\rho\longrightarrow\frac{k-1/2}{k}>0,\qquad
\|h_\rho\|^2\longrightarrow\frac{(k-1/2)^2}{k}.
\tag{945.30}
$$
This explicitly supplies the ordinary-loss normalization required for
sharpness, including the factor from the two flags. Equations
(945.27)–(945.30) prove
$$
\lim_{\rho\downarrow0}\lim_{t\to0}\frac{a^2}{\Delta}=k-\tfrac12,
\qquad
\lim_{\rho\downarrow0}\lim_{t\to0}\frac{e^2}{\Delta}=4k-2.
\tag{945.31}
$$
To obtain finite instances, fix any $\rho_n\downarrow0$ and then choose
$t_n>0$ sufficiently small at each fixed $\rho_n$, with
$t_n\|F\|<1/n$, so that the ratios approach their directional values
and $\Delta>0$. No uniform Taylor expansion in a collapsing eigenvalue
is assumed.

For the optional second marginal, adjoin one retained vector $e_*$ at
the top eigenvalue, replace $T$ by $\widetilde T=T\oplus1$ and $F$ by
$\widetilde F=F\oplus(-1)$, and extend $\psi$ by zero. Use (945.24)
with these replacements and $\widetilde Z=Z+1$. There are still exactly
$k$ distinct eigenvalues; only the largest multiplicity has changed.
The perturbation now has
$$
\operatorname{Tr}(\widetilde T\widetilde F)=1-1=0,
$$
so both reference flag masses are exactly one half and
$\operatorname{Tr}_H B=I_2/2=\operatorname{Tr}_H A$.
The retained marginal is still exactly $Q=\widetilde T/\widetilde Z$.
On the active source subspace the $K_\pm$ and (945.25)–(945.30) are
unchanged: the normalizing scalar again cancels. The same sharp limits
therefore hold with both marginals matched.

Finally at each finite positive-loss tuple replace the retained source
by $(1-\epsilon)P+\epsilon I/\dim H$ for sufficiently small
$\epsilon>0$. The loss in (945.17) is linear in $P$, the ordinary return
is linear in $P$, and the trace norm and the amplitude norm are
continuous. Hence positive loss and both limiting ratios persist along
a suitable choice $\epsilon_n\downarrow0$. The reference and both of
its marginals are unaffected. This proves the faithful-source version.
$\square$

**Provenance.** This repo-derived proof uses the physical loss identities of §944
and compares with the Gibbs-source hierarchy in I §77. Independent Codex CLI and
GPT Pro reviews checked the Gram limits and the physical star construction.
The limiting dual norm for row $i$ is $i-1/2$. The sharp coefficient follows
from the largest row. The three-pole inequality for general bounded spectral
ratios remains open.

## 追加锚（本行以下为增补区）

## 946. Three-pole compactification, finite ordinary Petz loss, and the exact physical optimum

This supplement extends §945 from separated retained spectra to arbitrary
positive three-pole ratios. Its source baseline is Theory commit
`401f768e02f0efc2d8e9cce8f4e2f06bde0dee94`, especially
[§944](#944-a-sharp-two-pole-row-theorem-and-finite-loss-ordinary-petz-recovery).
All spaces below are finite dimensional, logarithms are natural, traces are
ordinary, and $\|\cdot\|_1$ is the full trace norm. The number of distinct
retained eigenvalues, with arbitrary multiplicities, is at most three;
this is a spectral-class assumption, not an unrestricted recovery theorem.

The result is a finite spectrum-independent coefficient and an exact
reduction of its optimal small-relative-perturbation value to a scalar
constant $K_3$. It proves $5/2\le K_3<\infty$ and an asymptotic physical
coefficient exactly $4K_3$. The equality $K_3=5/2$, and hence a uniform
sharp coefficient ten over this entire class, remains unproved. The
separated-spectrum witness for the lower ten is already in §945 and is
not repeated here.

**Theorem 946.1 (Exact dual function and finite confluent limits).** Put
$d=(1,b,c)$, with distinct positive entries, and
$$
\begin{gathered}
f_x(s)=\frac1{s+x},\qquad
\mathcal H=L^2((0,\infty),ds/(1+s)),\qquad
\mathcal L(f)=\frac1\pi\int_0^\infty
                 \frac{f(s)}{\sqrt s(1+s)}\,ds,\\
\ell(x)=\mathcal L(f_x)=\frac1{\sqrt x(1+\sqrt x)},\qquad
G_{jk}=\int_0^\infty\frac{ds}{(1+s)(s+d_j)(s+d_k)}.
\end{gathered}
\tag{946.1}
$$
Then $G>0$ and the exact squared dual norm, allowing all complex
coefficients, is
$$
C_3(b,c)=\ell^T G^{-1}\ell
 =\sup_{z\ne0}\frac{|\sum_j\ell(d_j)z_j|^2}{z^*Gz}.
\tag{946.2}
$$
A real maximizing vector is $G^{-1}\ell$; its entries need not be positive.
Define the continuous-at-one functions
$$
\begin{gathered}
F(x)=\frac{\log x}{x-1},\quad F(1)=1,\qquad
g(x)=\frac{x-1-\log x}{(x-1)^2},\quad g(1)=\tfrac12,\\
h(x)=\frac{\log x-1+1/x}{(x-1)^2},\quad h(1)=\tfrac12,\qquad
k(b,c)=\frac{F(b)-F(c)}{c-b}.
\end{gathered}
$$
The Gram matrix is
$$
G=\begin{pmatrix}
1/2&g(b)&g(c)\\
g(b)&h(b)&k(b,c)\\
g(c)&k(b,c)&h(c)
\end{pmatrix}.
\tag{946.3}
$$
For every positive pair, including collisions, use instead the
three-dimensional space
$$
V(b,c)=\left\{\frac{p(s)}{(s+1)(s+b)(s+c)}:
                          \deg p\le2\right\}.
\tag{946.4}
$$
The squared dual norm of $\mathcal L$ on this space is denoted
$C_3^*(b,c)$. It is finite and continuous throughout $(0,\infty)^2$,
and equals $C_3$ for distinct poles. It supplies the path-independent
limits through distinct poles at every finite positive collision.
In particular
$$
C_3^*(1,1)=\frac{21}{32}.
\tag{946.5}
$$
Setting repeated poles equal in a simple-resolvent sum before optimizing
lowers its dimension; that operation does not retain these confluent
limits.

*Proof.* Partial fractions give
$$
\int_0^\infty\frac{ds}{(s+1)(s+x)}=F(x),\quad
\int_0^\infty\frac{ds}{(s+1)^2(s+x)}=g(x),\quad
\int_0^\infty\frac{ds}{(s+1)(s+x)^2}=h(x)=-F'(x).
$$
The sign of the off-diagonal divided difference follows from the exact
identity
$$
\frac1{(s+b)(s+c)}
 =\frac{(s+b)^{-1}-(s+c)^{-1}}{c-b}.
\tag{946.6}
$$
Strict independence of distinct resolvents proves $G>0$. Riesz
representation gives (946.2), also over complex coefficients since the
Gram and functional coordinates are real.

In (946.4) take the basis $s^j/[(s+1)(s+b)(s+c)]$, $j=0,1,2$.
On compact positive parameter sets its Gram and functional coordinates
are continuous by dominated convergence, and its Gram is positive
definite even at repeated poles. Inversion in this basis proves the
continuation assertion without inverting a singular simple-pole Gram.

For clarity, the double nonanchor collision $b=c=q\ne1$ has basis
$f_1,f_q,f_q^2$, Gram and functional coordinates
$$
\begin{gathered}
H_q=\begin{pmatrix}
1/2&g(q)&-g'(q)\\
g(q)&h(q)&-h'(q)/2\\
-g'(q)&-h'(q)/2&h''(q)/6
\end{pmatrix},\qquad
m_q=(1/2,\ell(q),-\ell'(q))^T,\\
C_3^*(q,q)=m_q^T H_q^{-1}m_q.
\end{gathered}
\tag{946.7}
$$
The signs use $\partial_q f_q=-f_q^2$. At $b=1,c=q\ne1$, use
$f_1,f_1^2,f_q$, with
$$
\begin{gathered}
\widetilde H_q=\begin{pmatrix}
1/2&1/3&g(q)\\
1/3&1/4&(1/2-g(q))/(q-1)\\
g(q)&(1/2-g(q))/(q-1)&h(q)
\end{pmatrix},\qquad
\widetilde m_q=(1/2,3/8,\ell(q))^T,\\
C_3^*(1,q)=\widetilde m_q^T\widetilde H_q^{-1}\widetilde m_q.
\end{gathered}
\tag{946.8}
$$
At the triple collision use $(s+1)^{-r}$, $r=1,2,3$. Its Gram is
$H_{rt}=1/(r+t)$ and its functional is
$m=(1/2,3/8,5/16)^T$. Exact inversion gives $m^TH^{-1}m=21/32$.
The two-dimensional anchor jet has constant
$$
(1/2,3/8)\begin{pmatrix}1/2&1/3\\1/3&1/4\end{pmatrix}^{-1}
                         (1/2,3/8)^T=\frac9{16}.
\tag{946.9}
$$
By contrast the single simple pole $f_1$ has constant $1/2$. $\square$

**Theorem 946.2 (Resolved spectral boundaries and finiteness).** Let
$$
K_3=\sup_{1,b,c\text{ distinct positive}}C_3(b,c)
    =\sup_{b,c>0}C_3^*(b,c).
\tag{946.10}
$$
Then $5/2\le K_3<\infty$. Every sequence escaping compact subsets of
$(0,\infty)^2$ has $\limsup C_3^*\le5/2$. More precisely, by symmetry
assume $b\le c$ and take subsequences as necessary. Write
$$
\kappa(r)=\frac{\sqrt r\log(1/r)}{1-r},\qquad
\kappa(0)=0,\quad\kappa(1)=1.
$$
Let $C_2^*(q)$ be the continuous confluent extension of the two-pole
constant of §944.1; thus
$$
C_2^*(q)=\frac12+
 \frac{(\ell(q)-g(q))^2}{h(q)-2g(q)^2}\quad(q\ne1),\qquad
C_2^*(1)=\frac9{16},\qquad C_2^*(q)\le\frac32.
\tag{946.11}
$$
All noncompact regimes have the following limits:

| Spectral regime | Limit of $C_3^*(b,c)$ |
| --- | --- |
| $c\to0$, $b/c\to r\in[0,1]$ | $1/2+2/(1+\kappa(r))$ |
| $b\to0$, $c\to q\in(0,\infty)$ | $1+C_2^*(q)$ |
| $b\to q\in(0,\infty)$, $c\to\infty$ | $C_2^*(q)$ |
| $b\to0$, $c\to\infty$ | $3/2$ |
| $b\to\infty$, $c\ge b$ | $1/2$, uniformly in $c/b$ |

This is a boundary resolution with ratio information; there is no claim
of continuity on the naive closed square $[0,\infty]^2$. For example the
corner $(0,0)$ has different limits at $b/c\to0$ and $b/c\to1$.

*Proof.* The following bases retain the derivative directions at any
coincidence. Convergence of their positive definite normalized Gram
matrices and their functional coordinates proves convergence of dual
norms.

First suppose $c\to0$ and $r=b/c$ stays in a compact subset of $(0,1]$.
Use
$$
u=f_1,\qquad v=\sqrt c\,f_c,\qquad
w=\frac{c^{3/2}}{(s+b)(s+c)}.
\tag{946.12}
$$
After $s=ct$, the last two functions are $c^{-1/2}$ times
$(t+1)^{-1}$ and $[(t+r)(t+1)]^{-1}$. Their Gram converges to the
unweighted $L^2(dt)$ Gram of those two functions, uniformly on such
$r$ intervals, including $r=1$. Their cross Grams with $u$ vanish:
$\langle u,v\rangle=\sqrt c\,g(c)\to0$ and
$\langle u,w\rangle=O(\sqrt c)$. Their functional coordinates tend to
$1$ and $1/[\sqrt r(1+\sqrt r)]$. The anchor contributes $1/2$.
For $r\ne1$ the low space equivalently has basis
$\sqrt r/(t+r),1/(t+1)$, Gram
$\left(\begin{smallmatrix}1&\kappa(r)\\\kappa(r)&1\end{smallmatrix}\right)$,
and functional $(1,1)$. Its constant is $2/(1+\kappa(r))$.
At $r=1$ the nonsingular basis $(t+1)^{-1},(t+1)^{-2}$ has Gram
$\left(\begin{smallmatrix}1&1/2\\1/2&1/3\end{smallmatrix}\right)$
and functional $(1,1/2)$; its constant is exactly one. This proves the
first table entry for $r>0$, including its endpoint at one.

If $c\to0$ and $b/c\to0$, use $f_1,\sqrt b f_b,\sqrt c f_c$.
Since $d h(d)\to1$, $\sqrt d\,g(d)\to0$, and
$$
0\le\sqrt{bc}\,k(b,c)
 \le\frac{\sqrt{b/c}\log(c/b)}{1-b/c}\longrightarrow0,
\tag{946.13}
$$
the Gram tends to $\operatorname{diag}(1/2,1,1)$ and the functional
to $(1/2,1,1)$. Thus the limit is $5/2$. In particular $b=\delta^2$,
$c=\delta\downarrow0$ proves $K_3\ge5/2$.

When one pole tends to zero and the other to $q>0$, keep the finite-pole
basis
$$
f_1,\qquad\frac1{(s+1)(s+c)}.
\tag{946.14}
$$
It remains independent as $c\to1$. The normalized small-pole vector
$\sqrt b f_b$ has norm tending to one, functional tending to one,
and cross Grams $O(\sqrt b(1+|\log b|))$ with this basis. This gives
$1+C_2^*(q)$. For one pole tending to infinity, the extra vector
$c f_c/\sqrt{\log c}$ has norm tending to one, functional tending to
zero, and cross Grams tending to zero against the analogous finite-pole
basis. This gives $C_2^*(q)$, also at $q=1$.
For the mixed limit $b\to0,c\to\infty$, use
$f_1,\sqrt b f_b,c f_c/\sqrt{\log c}$. Its small-large cross Gram is
$$
\frac{\sqrt b}{\sqrt{\log c}}\frac c{c-b}\{F(b)-F(c)\}\longrightarrow0.
\tag{946.15}
$$
The limiting functional is $(1/2,1,0)$ and the diagonal Gram is
$\operatorname{diag}(1/2,1,1)$, giving $3/2$.

For both large poles, a single basis works uniformly for every $c\ge b$:
$$
u=f_1,\qquad v=b f_b,\qquad
w=\frac{cs}{(s+b)(s+c)}
 =\frac c{c-b}(c f_c-b f_b).
\tag{946.16}
$$
The rational expression defines $w$ also at $b=c$; the divided difference
has the displayed positive sign. For $b\ge1$,
$$
\begin{gathered}
\|v\|_{\mathcal H}^2=b^2h(b)\sim\log b,\qquad
\|w\|_{\mathcal H}^2\ge\tfrac1{36}\log(3/2),\qquad
0\le\langle v,w\rangle\le1,\\
\langle u,v\rangle=b g(b)\to1,\qquad
0\le\langle u,w\rangle
 \le\int_0^\infty\frac{s\,ds}{(s+1)^2(s+b)}
 =O((1+\log b)/b),\\
\mathcal L(v)=\frac{\sqrt b}{1+\sqrt b}\to1,\qquad
\mathcal L(w)=\frac{c}{(\sqrt c+\sqrt b)(1+\sqrt c)(1+\sqrt b)}
 \le b^{-1/2}.
\end{gathered}
\tag{946.17}
$$
For the norm lower bound, $w\ge1/6$ on $[b,2b]$ and its measure there
is at least $\log(3/2)$. For the cross bound, drop
$s/(s+1)\le1$ and $c/(s+c)\le1$ to integrate $b/(s+b)^2$.
Splitting the remaining integral at $b$ proves its stated rate.
Normalize $v,w$ by their own norms. Their cross Grams with each other
and with $u$ tend to zero, and their functional coordinates tend to
zero, uniformly in $c\ge b$. The remaining constant is $1/2$.

These regimes exhaust subsequences escaping the positive parameter
quadrant. On compact positive sets Theorem 946.1 supplies finite
continuous dual norms. A hypothetical unbounded sequence would
contradict either the compact or boundary alternatives, proving
$K_3<\infty$. Density of distinct pairs proves the equality of the two
suprema in (946.10). As further checks on the collision strata,
$$
\begin{aligned}
\lim_{q\downarrow0}C_3^*(q,q)&=3/2,&
\lim_{q\to\infty}C_3^*(q,q)&=1/2,\\
\lim_{q\downarrow0}C_3^*(1,q)&=25/16,&
\lim_{q\to\infty}C_3^*(1,q)&=9/16.
\end{aligned}
\tag{946.18}
$$
They follow from the same independent-block limits with the anchor jet
(946.9), rather than deletion of its derivative direction. $\square$

**Lemma 946.3 (Uniform displacement of the physical row).** For $p>0$ put
$$
\begin{gathered}
\ell_p(d)=\frac1{\sqrt d(p+\sqrt d)},\qquad
\mathcal L_p(f)=\frac p\pi\int_0^\infty
                  \frac{f(s)}{\sqrt s(s+p^2)}\,ds,\\
E_p(f)=\int_0^\infty\frac{|f(s)|^2}{s+p^2}\,ds.
\end{gathered}
\tag{946.19}
$$
Thus $\mathcal L_p(f_d)=\ell_p(d)$, including the confluent coordinates
obtained by differentiating in $d$. For every compact interval
$J\subset(0,\infty)$ define
$$
B_3(J)=\sup_{p\in J,\ b,c>0}
 \|\partial_p\mathcal L_p\|_{(V(b,c),E_1)^*}<\infty.
\tag{946.20}
$$
For $0\le\eta<1$ let
$$
\begin{gathered}
J_\eta=[\sqrt{1-\eta},\sqrt{1+\eta}],\\
L_3(\eta)=\max_{p\in J_\eta}\max(1,p^2)
 \left[\sqrt{K_3}+B_3(J_\eta)|p-1|\right]^2.
\end{gathered}
\tag{946.21}
$$
This is finite, $L_3(0)=K_3$, and $L_3(\eta)=K_3+O(\eta)$ as
$\eta\downarrow0$, with an absolute but unevaluated constant.
For $f\in V(b,c)$ and $p\in J_\eta$,
$$
|\mathcal L_p(f)|^2\le L_3(\eta) E_p(f).
\tag{946.22}
$$

*Proof.* Finiteness of (946.20) requires uniform control of the
functional derivatives at collapsing and confluent spectra; continuity
of a nonconfluent inverse Gram alone would not suffice. Use the bases in
Theorem 946.2, whose normalized Grams are uniformly nondegenerate in
each limiting regime. Their functional and derivative coordinates have
the following uniform limits for $p\in J$.

For one small pole,
$$
\sqrt d\,\ell_p(d)=\frac1{p+\sqrt d}\to\frac1p,\qquad
\sqrt d\,\partial_p\ell_p(d)
 =-\frac1{(p+\sqrt d)^2}\to-\frac1{p^2}.
\tag{946.23}
$$
For comparable small poles in (946.12), write $x=\sqrt c$ and
$y=\sqrt{b/c}$. The exact cancellation-free formula is
$$
\mathcal L_p(w)
 =\frac{p+x(1+y)}{y(1+y)(p+xy)(p+x)}
 \longrightarrow\frac1{p\,y(1+y)}.
\tag{946.24}
$$
This formula and its $p$ derivative converge uniformly when $y$ is
bounded away from zero, including $y=1$; the derivative limit is
$-1/[p^2y(1+y)]$. If $y\to0$, (946.23) in the decoupled basis
(946.13) applies instead. Finite-pole coordinates and their derivatives
are smooth on compact positive sets, including the divided-difference
basis (946.14).

For a single large pole,
$$
d\ell_p(d)=\frac{\sqrt d}{p+\sqrt d},\qquad
d\partial_p\ell_p(d)=-\frac{\sqrt d}{(p+\sqrt d)^2};
\tag{946.25}
$$
both vanish after division by $\sqrt{\log d}$. For the uniform two-large
contrast in (946.16), write $x=\sqrt c\ge y=\sqrt b$. Exactly,
$$
\begin{aligned}
\mathcal L_p(w)&=\frac{cp}{(x+y)(p+x)(p+y)},\\
\partial_p\mathcal L_p(w)
 &=\frac{c(xy-p^2)}{(x+y)(p+x)^2(p+y)^2}.
\end{aligned}
\tag{946.26}
$$
If $M=\max J$ and $b\ge1$, then
$|\mathcal L_p(w)|\le M/\sqrt b$ and
$|\partial_p\mathcal L_p(w)|\le(1+2M)/\sqrt b$.
For example differentiating the product in the first line bounds the
second by
$$
\frac{c}{(x+y)(p+x)(p+y)}
 \left(1+\frac p{p+x}+\frac p{p+y}\right)
 \le\frac{1+2M}{y}.
$$
Together with the norm lower bound (946.17), these estimates remain
uniform when $c/b\to1$ or $c/b\to\infty$. The mixed small-large regime
uses (946.15), (946.23) and (946.25). On compact positive parameter
sets, differentiating (946.19) in the polynomial basis (946.4) gives
continuous coordinates and a positive definite Gram, uniformly in
$p\in J$. The same subsequence argument as in Theorem 946.2 therefore
bounds the derivative dual norms globally. It also bounds the
undifferentiated functionals. This proves (946.20).

For $J$ containing $1$, the fundamental theorem of calculus in the
finite-dimensional dual space gives
$$
\|\mathcal L_p\|_{E_1^*}
 \le\sqrt{K_3}+B_3(J)|p-1|.
\tag{946.27}
$$
Pointwise $E_p(f)\ge E_1(f)/\max(1,p^2)$, proving (946.22).
For $0\le\eta\le3/4$, the fixed interval $J=[1/2,3/2]$ contains
$J_\eta$ and $|p-1|\le\eta$. In particular
$$
K_3\le L_3(\eta)
 \le(1+\eta)[\sqrt{K_3}+B_3([1/2,3/2])\eta]^2,
\tag{946.28}
$$
which proves the asserted expansion. These formulas do not evaluate
$B_3$ or $K_3$ numerically. $\square$

**Theorem 946.4 (Uniform finite-loss estimate for arbitrary three-pole spectra).**
Let $P$ be any retained density, including a singular one, and $Q>0$ a
retained density with at most three distinct eigenvalues, with arbitrary
multiplicities. For an environment of dimension $m\ge1$ set
$$
\begin{gathered}
A=P\otimes I_E/m,\qquad D=Q\otimes I_E/m,\qquad H_B=B-D,\\
\operatorname{Tr}_E B=Q,\qquad
\eta=\|D^{-1/2}H_BD^{-1/2}\|_{\mathrm{op}}<1.
\end{gathered}
\tag{946.29}
$$
Here $B$ is a joint density, with arbitrary coherence. Define the actual
ordinary partial-trace Petz return and actual loss by
$$
\begin{gathered}
R=\sqrt B\,(Q^{-1/2}PQ^{-1/2}\otimes I_E)\sqrt B,\\
\Delta=D(A\Vert B)-D(P\Vert Q),\qquad e=\|A-R\|_1,\\
M_0=\sqrt A,\qquad M_1=\sqrt B D^{-1/2}\sqrt A,\qquad
 a^2=\|M_1-M_0\|_2^2.
\end{gathered}
\tag{946.30}
$$
Then
$$
a^2\le L_3(\eta)\Delta,\qquad
e^2\le4L_3(\eta)\Delta
       =[4K_3+O(\eta)]\Delta\quad(\eta\downarrow0).
\tag{946.31}
$$
The last equality describes the bounding coefficient. The estimate is
uniform in all dimensions, multiplicities, $P,B$, and the spectral floor
of $Q$. At zero loss the return is exact. No commutation, pinching or
classical-flag assumption is needed.

*Proof.* The actual retained marginal ensures $R$ is a density and
$$
M_0M_0^*=A,\quad M_1M_1^*=R,\quad
\|M_0\|_2=\|M_1\|_2=1.
\tag{946.32}
$$
The right-factor order $D^{-1/2}\sqrt A$ is retained even when $P,Q$
do not commute. Product logarithms give
$\Delta=\operatorname{Tr}A(\log D-\log B)$, also for singular $P$.
With $G_D(s)=(D+sI)^{-1}$ and $G_B(s)=(B+sI)^{-1}$, the exact second
resolvent identity and the marginal cancel the linear term:
$$
\begin{gathered}
G_B-G_D=-G_DH_BG_D+G_DH_BG_BH_BG_D,\\
\operatorname{Tr}A G_DH_BG_D
 =\tfrac1m\operatorname{Tr}_H[g_sPg_s\operatorname{Tr}_E H_B]=0,
 \qquad g_s=(Q/m+sI_H)^{-1},\\
\Delta=\int_0^\infty
 \operatorname{Tr}A G_DH_BG_BH_BG_D\,ds\ge0.
\end{gathered}
\tag{946.33}
$$
This is the actual finite loss, not its Hessian. Positivity and finite
spectral floors at each tuple justify the integral; no uniform lower
spectral floor is used.

Let $\Pi_j$ be the spectral projections of $D$, with distinct eigenvalues
$d_j$, and choose an independent eigenbasis $v_\ell$ of $B$, with
$\lambda_\ell>0$. Write
$P=\sum_\alpha p_\alpha|\psi_\alpha\rangle\langle\psi_\alpha|$.
For each $u=\psi_\alpha\otimes e_k$ set
$z_j=\langle v_\ell,H_B\Pi_j u\rangle$. These coefficients collect the
whole multiplicity of each pole and all coherences. The mixed Sylvester
equation for $S=\sqrt B-\sqrt D$ gives
$$
\sqrt B S+S\sqrt D=H_B,\qquad
\langle v_\ell,S\Pi_j u\rangle
 =\frac{z_j}{\sqrt{\lambda_\ell}+\sqrt{d_j}}.
$$
Consequently the exact row formulas are
$$
\begin{aligned}
a^2&=\sum_{\alpha,k,\ell}\frac{p_\alpha}{m}
 \left|\sum_j\frac{z_j}{\sqrt{d_j}(\sqrt{\lambda_\ell}+\sqrt{d_j})}\right|^2,\\
\Delta&=\sum_{\alpha,k,\ell}\frac{p_\alpha}{m}
 \int_0^\infty\frac1{s+\lambda_\ell}
                \left|\sum_j\frac{z_j}{s+d_j}\right|^2ds.
\end{aligned}
\tag{946.34}
$$
The order bounds $(1-\eta)D\le B\le(1+\eta)D$ pair each increasingly
ordered $\lambda_\ell$, by min--max and with multiplicity, with an input
pole $a$ satisfying $(1-\eta)a\le\lambda_\ell\le(1+\eta)a$.
Scale all input poles and $s$ by $a$ and put
$p=\sqrt{\lambda_\ell/a}\in J_\eta$. One input pole is now one.
Both the squared functional and energy acquire the same factor $a^{-2}$.
Lemma 946.3 thus compares every actual row in (946.34). With fewer
than three poles, embed the span into a three-pole space with zero extra
coefficients. Summing proves the bound for $a^2$.
Finally Schatten Hölder in
$R-A=(M_1-M_0)M_1^*+M_0(M_1-M_0)^*$ gives $e\le2a$ and proves
(946.31), including its zero-loss assertion. $\square$

The normalized-purification consequence of §944.5 applies with
$L_3(\eta)$: if $c=\operatorname{Tr}(M_0^*M_1)$, then
$\operatorname{Re}c=1-a^2/2$, and with
$\gamma=\max\{0,1-L_3(\eta)\Delta/2\}$, for every $N\ge1$ and common
CPTP map $\Lambda_N$,
$$
\|\Lambda_N(A^{\otimes N})-\Lambda_N(R^{\otimes N})\|_1
 \le2\sqrt{1-\gamma^{2N}}
 \le\min\{2,2\sqrt{N L_3(\eta)\Delta}\}.
\tag{946.35}
$$
The tensor argument uses $|c|^N$, not $\operatorname{Re}(c^N)$.
The sharpness assertion below concerns the one-copy quotient; (946.35)
does not supply tensor sharpness at nonvanishing total loss.

**Theorem 946.5 (Every real row witness is physical; exact optimum $\Gamma_3$).**
For fixed distinct positive $d=(1,b,c)$ and nonzero real $z$, there are
physical instances of Theorem 946.4, with exactly three distinct retained
eigenvalues, such that as $\eta\to0$,
$$
\frac{a^2}{\Delta}\longrightarrow
 \frac{|\ell^Tz|^2}{z^TGz},\qquad
\frac{e^2}{\Delta}\longrightarrow
 \frac{4|\ell^Tz|^2}{z^TGz},\qquad \Delta>0.
\tag{946.36}
$$
Precisely define the optimal small-relative-perturbation coefficient by
$$
\begin{aligned}
\Gamma_3&=\lim_{r\downarrow0}\sup\left\{
 \frac{e^2}{\Delta}:\ (P,Q,B,m)\text{ satisfy (946.29)},\
 0<\eta\le r,\ \Delta>0\right\},\\
\Gamma_3^{\mathrm{Gram}}&=\lim_{r\downarrow0}\sup\left\{
 \frac{a^2}{\Delta}:\ \text{the same class and restrictions}\right\}.
\end{aligned}
\tag{946.37}
$$
All finite dimensions and positive multiplicities are allowed in these
suprema. Then the exact identities are
$$
\boxed{\ \Gamma_3=4K_3,\qquad
          \Gamma_3^{\mathrm{Gram}}=K_3.\ }
\tag{946.38}
$$
They hold also if the suprema are restricted to exactly three distinct
retained eigenvalues, or require faithful $P$. If arbitrary
multiplicities are retained, they also hold with the additional equality
$\operatorname{Tr}_H B=I_E/m$ of the environment marginals.

*Proof.* Fix $d,z$ and $0<\varepsilon<1$, and set
$$
\begin{gathered}
T=\operatorname{diag}(1,b,c),\quad Z=1+b+c,\quad Q=T/Z,\\
\psi_\varepsilon=(\varepsilon,
       \sqrt{(1-\varepsilon^2)/2},\sqrt{(1-\varepsilon^2)/2})^T,
 \quad P=|\psi_\varepsilon\rangle\langle\psi_\varepsilon|,\\
V_{00}=z_0/\varepsilon,\qquad
V_{0j}=V_{j0}=z_j/(\psi_\varepsilon)_j\quad(j=1,2),\qquad
V_{11}=V_{12}=V_{22}=0,\qquad W=T^{-1/2}VT^{-1/2}.
\end{gathered}
\tag{946.39}
$$
Use two tracial environment levels and $X=\sigma_x$. For
$0<t<\|W\|_{\mathrm{op}}^{-1}$ define
$$
B=\tfrac12(\sqrt Q\otimes I_2)(I+tW\otimes X)(\sqrt Q\otimes I_2),
\qquad A=P\otimes I_2/2.
\tag{946.40}
$$
This is a faithful joint density with actual retained marginal $Q$ and
relative norm exactly $\eta=t\|W\|_{\mathrm{op}}<1$. No separate
normalization of its two environment blocks is imposed or needed.
In the $X$ eigenbasis put
$$
M_\pm=T\pm tV,\qquad K_\pm=\sqrt{M_\pm}T^{-1/2},\qquad
v_\pm=K_\pm\psi_\varepsilon.
$$
The actual source and ordinary Petz return are
$A=(P\oplus P)/2$ and
$R=(|v_+\rangle\langle v_+|\oplus|v_-\rangle\langle v_-|)/2$.
Since $(K_+^*K_++K_-^*K_-)/2=I$, their global Gram factors are unit
vectors in Hilbert--Schmidt norm, even if individual block masses differ.
The exact loss, with the physical marginal $Q$, is
$$
\Delta=\langle\psi_\varepsilon,
 [\log T-\tfrac12(\log M_++\log M_-)]\psi_\varepsilon\rangle.
\tag{946.41}
$$
All scalar normalizations have canceled.

Take $t\to0$ first, at fixed $(b,c,z,\varepsilon)$. Square roots and
logarithms are analytic there. Write
$K_\pm=I\pm tU+O(t^2)$ and $h=U\psi_\varepsilon$; Sylvester
differentiation gives
$$
U_{ij}=\frac{V_{ij}}{\sqrt{d_j}(\sqrt{d_i}+\sqrt{d_j})},\qquad
h_0=\ell^Tz,\qquad
h_j=\frac{\varepsilon z_j}{(\psi_\varepsilon)_j(1+\sqrt{d_j})}.
$$
Thus the full Gram and logarithmic coefficients, including the reverse
rows forced by Hermiticity, are exactly
$$
\begin{aligned}
A_\varepsilon:=\lim_{t\to0}\frac{a^2}{t^2}
 &=|\ell^Tz|^2+\varepsilon^2\sum_{j=1}^2
  \frac{z_j^2}{(\psi_\varepsilon)_j^2(1+\sqrt{d_j})^2},\\
D_\varepsilon:=\lim_{t\to0}\frac{\Delta}{t^2}
 &=z^TGz+\varepsilon^2\sum_{j=1}^2
          \frac{z_j^2g(d_j)}{(\psi_\varepsilon)_j^2}>0.
\end{aligned}
\tag{946.42}
$$
Indeed the entropy integrand is the sum of the anchor-row energy
$|\sum_j z_j/(s+d_j)|^2/(s+1)$ and the two reverse-row terms
$\varepsilon^2z_j^2/[(\psi_\varepsilon)_j^2(s+d_j)(s+1)^2]$.
The latter integrate to the displayed $g(d_j)$ terms, with positive
signs. They cannot be discarded at a fixed tuple.

For real $h,\psi_\varepsilon$ with $\|\psi_\varepsilon\|=1$, the
Hermitian derivative
$|h\rangle\langle\psi_\varepsilon|+
 |\psi_\varepsilon\rangle\langle h|$ has its two possible nonzero
eigenvalues $\langle\psi_\varepsilon,h\rangle\pm\|h\|$. Its full
trace norm is $2\|h\|$. The opposite derivatives in the two blocks,
including their weights $1/2$, therefore give
$$
\lim_{t\to0}\frac{e^2}{t^2}=4A_\varepsilon.
\tag{946.43}
$$
Now let $\varepsilon\downarrow0$ after this directional limit.
The reverse-row costs in (946.42) vanish and (946.36) follows.
For actual finite instances choose a diagonal sequence of positive
$t_n$, after fixing each $\varepsilon_n$, so that the directional
quotients are approximated to the desired accuracy, $\Delta_n>0$, and
$t_n\|W_n\|\le1/n$. There is no claim of a Taylor remainder uniform
in $\varepsilon$, in collapsing spectra, or in $z$. In particular
$W$ may grow like $\varepsilon^{-1}$, and positivity requires the
stated strict $t\|W\|<1$ margin at each finite tuple.

Choose real maximizing $z=G^{-1}\ell$, and then a sequence of distinct
$(b,c)$ approaching $K_3$. The same diagonal choice of $\varepsilon,t$
proves the lower bounds in (946.38), including a maximum approached on
a confluent stratum. The uniform upper bounds follow from
(946.28) and (946.31), so both limits in (946.37) have the stated values.
At each finite tuple replace $P$ by
$(1-\alpha)P+\alpha I_H/\dim H$, with sufficiently small $\alpha>0$.
The product-source loss and Petz return are linear in $P$, and both
norms are continuous; positive loss and the limiting quotients persist.
This proves the faithful-source assertion.

There is a marginal caveat for the elementary three-dimensional
construction: in the $X$ basis its environment weights are
$(1\pm t\operatorname{Tr}V/Z)/2$. Its retained marginal is exactly
$Q$, but its environment marginal need not equal $I_2/2$.
To impose that optional second marginal, adjoin a source-orthogonal
retained vector $e_*$ with eigenvalue one in $T$ and set
$V_{**}=-V_{00}$, with all new off-diagonal entries zero. Extend
$\psi_\varepsilon$ by zero and renormalize $Q$ by $Z+1$.
Now $\operatorname{Tr}V=0$, the retained reference still has exactly
three distinct eigenvalues (the anchor has multiplicity two), and both
marginals are exact. The added vector contributes neither to (946.41)
nor to (946.42). The same construction and, if desired, subsequent
faithful-source approximation give (946.38) with both marginals matched.
This optional argument does not assert the additional condition at
retained rank exactly three. $\square$

**Proposition 946.6 (Exact remaining sharp inequality and margin caveat).**
For distinct positive $1,b,c$, put
$$
\begin{gathered}
r_b=h(b)-2g(b)^2,\quad r_c=h(c)-2g(c)^2,\quad
r_{bc}=k(b,c)-2g(b)g(c),\\
v_b=\ell(b)-g(b),\quad v_c=\ell(c)-g(c),\quad
R_0=\begin{pmatrix}r_b&r_{bc}\\r_{bc}&r_c\end{pmatrix}>0.
\end{gathered}
$$
Schur complementation gives
$$
C_3=\frac12+
 \frac{r_cv_b^2-2r_{bc}v_bv_c+r_bv_c^2}{r_br_c-r_{bc}^2}.
\tag{946.44}
$$
Consequently the following statements are equivalent: $K_3=5/2$;
$\Gamma_3=10$; and the pointwise inequality
$$
r_cv_b^2-2r_{bc}v_bv_c+r_bv_c^2
 \le2(r_br_c-r_{bc}^2)
\tag{946.45}
$$
for all such finite positive pairs. Continuity then includes all finite
confluent limits. Theorems 946.1--946.5 do not prove (946.45).

*Proof and interpretation.* Eliminating the anchor $f_1$, whose squared
norm and functional coordinate are both $1/2$, yields
$C_3=1/2+v^TR_0^{-1}v$. This proves (946.44), (946.45), and the
equivalences using $K_3\ge5/2$ and (946.38). Separate two-pole
estimates control the diagonal residuals but do not control their
correlation $r_{bc}$.

The boundary theorem reduces a possible strict excess to the bounded
positive region, including confluent strata: for each $\mu>0$, the set
$\{(b,c):C_3^*(b,c)\ge5/2+\mu\}$ is compact, and if $K_3>5/2$
its maximum is attained at a finite positive pair in that extended
space and approached by distinct poles. There is no uniform strict
boundary margin below $5/2$; the hierarchy approaches equality.
Accordingly these statements do not supply one predetermined compact
box or an evaluated cutoff sufficient to certify the sharp equality.
A scalar excess with a proved positive margin transfers by
(946.39)--(946.43) to a finite physical excess with a smaller positive
margin, by choosing $\varepsilon$ and then $t$ sufficiently small.
No parameter-uniform lower bound on that admissible $t$ is claimed.
$\square$

**Provenance.** This repo-derived proof uses the physical loss and Gram identities
of §944 and the separated-spectrum witness of §945. An independent Codex CLI audit
supplied the finite collisions, boundary classification and physical realization.
The sharp scalar question is (946.45).

## 追加锚（本行以下为增补区）

## 947. The sharp three-pole Schur inequality and the ordinary Petz coefficient ten

This supplement continues §946 of this volume at Theory commit
`84512e41320a005bab0ef86a57c2313c35bf60d3`. It proves the inequality
left outstanding in Proposition 946.6, with the stronger ratio-dependent
upper bound
$$
C_3^*(b,c)\le\frac12+\frac{2}{1+\rho(b,c)},\qquad
\rho(b,c)=\begin{cases}
\displaystyle\frac{\sqrt{bc}\log(c/b)}{c-b},&b\ne c,\\
1,&b=c.
\end{cases}
\tag{947.1}
$$
The bound is the exact supremum at every fixed positive ratio, approached
by sending both nonanchor poles to zero. Letting their ratio also
separate gives $K_3=5/2$. Consequently the optimal small-relative-
perturbation coefficients in Theorems 946.4 and 946.5 are $5/2$ for the
Gram distance and ten for the squared full trace norm. The finite-loss
estimate retains its $\eta$-dependent coefficient; ten is its sharp
limit as $\eta\downarrow0$.

All notation, natural logarithms, ordinary traces, and full trace norms
are as in §946. The results concern at most three distinct retained
eigenvalues, with arbitrary multiplicities. Statements previously
recording the sharp inequality as unproved describe the earlier state
of the argument; the proof below supplies that missing step without
altering the preceding manuscript.

**Lemma 947.1 (An anchor-cancelling analytic contraction).** On the plane
cut along $(-\infty,0]$, use principal square roots and logarithms and put
$$
m(z)=\frac{\sqrt z\log z-(z-1)}{(z-1)^2}.
\tag{947.2}
$$
The singularity at one is removable, with $m(1)=0$. For every real
$u\in C_c^\infty(0,\infty)$ define
$$
H(z)=\int_0^\infty\frac{u(s)}{s+z}\,ds,\qquad
Q(z)=m(z)H(z),\qquad
Y(s)=-\frac1\pi\operatorname{Im}Q(-s+i0).
\tag{947.3}
$$
Then $Y$ is real,
$$
\int_0^\infty(1+s)Y(s)^2\,ds\le\int_0^\infty u(s)^2\,ds,
\qquad
\int_0^\infty\frac{Y(s)}{s+d}\,ds=m(d)H(d)\quad(d>0).
\tag{947.4}
$$
In particular, $\int_0^\infty Y(s)f_1(s)\,ds=0$.

*Proof.* Taylor expansion at one gives
$m(1+x)=-x/24+O(x^2)$. Direct substitution of the function $g$ in
(946.3) gives, for $t>0$,
$$
m(t)=\frac1{1+\sqrt t}-\sqrt t\,g(t)
     =\sqrt t\,[\ell(t)-g(t)].
\tag{947.5}
$$
We first establish the boundary estimate
$$
(1-t)|m(t+i0)|^2\le1\qquad(t\in\mathbb R),
\tag{947.6}
$$
where the value at zero is understood by continuity. For $s>0$ the
upper boundary value on the cut is
$$
m(-s+i0)=
\frac{1+s-\pi\sqrt s+i\sqrt s\log s}{(1+s)^2}.
\tag{947.7}
$$
Writing $y=\log s$, the elementary inequality
$$
\frac{2\pi(1+s)}{\sqrt s}
=4\pi\cosh(y/2)
\ge4\pi+\frac\pi2y^2\ge\pi^2+y^2
\tag{947.8}
$$
implies
$$
(1+s-\pi\sqrt s)^2+s(\log s)^2\le(1+s)^2.
$$
Thus $|m(-s+i0)|\le(1+s)^{-1}$, which implies (947.6) on
the negative axis. On $0<t<1$, the integral formula for $g$ yields
$$
0\le g(t)=\int_0^\infty\frac{ds}{(s+1)^2(s+t)}
\le\int_0^\infty\frac{ds}{(s+1)(s+t)}
\le\left(\int_0^\infty f_1^2\,ds
          \int_0^\infty f_t^2\,ds\right)^{1/2}
=t^{-1/2}.
\tag{947.9}
$$
Both $1/(1+\sqrt t)$ and $\sqrt t\,g(t)$ belong to $[0,1]$;
(947.5) gives $|m(t)|\le1$. For $t\ge1$, (947.6) follows from
$1-t\le0$.

Here are the endpoint and contour justifications. Choose $0<a<A$ with
$\operatorname{supp}u\subset[a,A]$. Integration by parts gives
$$
H(z)=-\int_0^\infty u'(s)\log(s+z)\,ds,\qquad
\operatorname{Im}H(t+i0)=
\begin{cases}-\pi u(-t),&t<0,\\0,&t>0.\end{cases}
\tag{947.10}
$$
The logarithmic integral has bounded continuous boundary values; the
compact smooth support removes endpoint terms. Near zero $H$ is
analytic and bounded, while uniformly in the slit plane
$$
m(z)=1+O\!\left(|z|^{1/2}(1+|\log|z||)\right).
$$
Thus $Q$ is bounded at the branch endpoint. For $|z|>2A$, uniformly up
to either bank of the cut,
$H(z)=O(|z|^{-1})$, $m(z)=O(|z|^{-1})$, and
$Q(z)=O(|z|^{-2})$. These estimates justify removing a small semicircle
at zero and sending an outer semicircle to infinity in the upper
half-plane. The respective small-arc contributions to the integrals of
$H^2$ and $(1-z)Q^2$ are $O(\varepsilon)$; the outer-arc contributions
are $O(R^{-1})$ and $O(R^{-2})$. Boundary convergence away from zero
follows from (947.10), and all resulting real-axis integrals are
absolutely convergent. Cauchy's theorem therefore gives
$$
\int_{\mathbb R}H(t+i0)^2\,dt=0,\qquad
\int_{\mathbb R}(1-t)Q(t+i0)^2\,dt=0.
\tag{947.11}
$$

Taking real parts, and using that $H,Q$ are real on the positive axis,
gives the precise weighted identity and contraction
$$
\begin{aligned}
2\pi^2\int_0^\infty(1+s)Y(s)^2\,ds
&=\int_{\mathbb R}(1-t)|Q(t+i0)|^2\,dt\\
&\le\int_{\mathbb R}|H(t+i0)|^2\,dt
=2\pi^2\int_0^\infty u(s)^2\,ds.
\end{aligned}
\tag{947.12}
$$
In detail, the second identity in (947.11) says that the integrals of
$(1-t)(\operatorname{Re}Q)^2$ and
$(1-t)(\operatorname{Im}Q)^2$ are equal. Hence the middle integral
in (947.12) equals twice the latter. Although $1-t$ is negative on
$t>1$, $\operatorname{Im}Q(t+i0)=0$ on that entire interval, and
indeed on all $t>0$. The remaining imaginary-part integral is supported
on $t=-s<0$, where the weight is $1+s>0$. Thus this use of a signed
weight is legitimate; it does not assume that $1-t$ defines a positive
measure on the whole real axis. The inequality in (947.12) is the
pointwise estimate (947.6) multiplied by $|H|^2$ and integrated. The
last equality follows from the first identity in (947.11) and
(947.10).

For completeness the cut representation also has convergent endpoint
limits. On $0<s<a/2$, $H(-s)$ is real and bounded, so (947.7) gives
$Y(s)=O(\sqrt s\,|\log s|)$. On $s>2A$, $H(-s)$ is real and
$O(s^{-1})$, giving $Y(s)=O(s^{-5/2}\log s)$. Between these regions
the boundary values are bounded. Apply Cauchy's formula to
$Q(z)/(z-d)$ around the cut, with an inner radius $\varepsilon<d/2$
and outer radius $R>2d$. The circle contributions are respectively
$O(\varepsilon)$ and $O(R^{-2})$. Schwarz reflection gives
$Q(-s-i0)=\overline{Q(-s+i0)}$, so the jump formula, with its sign
as in (947.3), is
$$
Q(d)=-\frac1\pi\int_0^\infty
             \frac{\operatorname{Im}Q(-s+i0)}{s+d}\,ds
     =\int_0^\infty\frac{Y(s)}{s+d}\,ds.
\tag{947.13}
$$
The endpoint estimates permit passage to both limits and leave no
additive polynomial or endpoint term. Finally $Q(1)=m(1)H(1)=0$.
This proves (947.4). $\square$

**Theorem 947.2 (The Schur kernel comparison).** For distinct positive
$1,b,c$, let $R_0$ and $v=(v_b,v_c)^T$ be as in Proposition 946.6,
and define
$$
\begin{gathered}
\psi_x=f_x-2g(x)f_1,\qquad v_x=\ell(x)-g(x),\\
K_0=\begin{pmatrix}
1/b&\log(c/b)/(c-b)\\
\log(c/b)/(c-b)&1/c
\end{pmatrix},\qquad
D_m=\operatorname{diag}(m(b),m(c)).
\end{gathered}
\tag{947.14}
$$
Then, as real symmetric matrices and as complex Hermitian matrices,
$$
R_0\succeq D_mK_0D_m.
\tag{947.15}
$$
Here $R_0$ is the $\mathcal H$ Gram matrix of $\psi_b,\psi_c$;
$K_0$ is the unweighted $L^2(ds)$ Gram matrix of $f_b,f_c$.

*Proof.* For real $a_b,a_c$ and any real smooth compactly supported $u$,
Lemma 947.1 gives
$$
\begin{aligned}
\int_0^\infty u(s)\sum_{x\in\{b,c\}}a_xm(x)f_x(s)\,ds
&=\int_0^\infty Y(s)\sum_{x\in\{b,c\}}a_xf_x(s)\,ds\\
&=\int_0^\infty Y(s)\sum_{x\in\{b,c\}}a_x\psi_x(s)\,ds.
\end{aligned}
\tag{947.16}
$$
Weighted Cauchy--Schwarz and (947.4) bound its absolute value by
$$
\|u\|_{L^2(ds)}
\left\|\sum_{x\in\{b,c\}}a_x\psi_x\right\|_{\mathcal H}.
$$
Real $C_c^\infty(0,\infty)$ is dense in real $L^2(ds)$.
Taking the supremum over its unit ball and squaring yields
$a^TD_mK_0D_ma\le a^TR_0a$. This proves (947.15) for real
coefficients. For a real symmetric matrix $S=R_0-D_mK_0D_m$ and
$z=x+iy$, with real $x,y$,
$z^*Sz=x^TSx+y^TSy\ge0$. Thus the same comparison holds for
all complex coefficients. $\square$

**Theorem 947.3 (Sharp ratio bound, collisions, and $K_3=5/2$).**
Inequality (947.1) holds for every $b,c>0$, including all the confluent
spaces $V(b,c)$ of (946.4). For each fixed $r\in(0,1]$,
$$
\sup_{\tau>0}C_3^*(r\tau,\tau)
=\lim_{\tau\downarrow0}C_3^*(r\tau,\tau)
=\frac12+\frac{2}{1+\kappa(r)},\qquad
\kappa(r)=\frac{\sqrt r\log(1/r)}{1-r},\quad\kappa(1)=1.
\tag{947.17}
$$
By symmetry this describes every fixed positive ratio $c/b$.
Furthermore,
$$
\boxed{K_3=\frac52},\qquad
\lim_{\delta\downarrow0}C_3(\delta^2,\delta)=\frac52.
\tag{947.18}
$$
Thus (946.45) holds throughout its stated domain and extends by
confluent continuity.

*Proof.* The unweighted Gram matrix of $\sqrt b f_b,\sqrt c f_c$ is
$\left(\begin{smallmatrix}1&\rho\\\rho&1\end{smallmatrix}\right)$.
Cauchy--Schwarz gives $0<\rho\le1$, with equality only at $b=c$.
Equation (947.5) gives $m(x)=\sqrt x\,v_x$. With
$v_-=(v_b,-v_c)^T$, (947.15) becomes
$$
R_0\succeq
\begin{pmatrix}v_b^2&\rho v_bv_c\\\rho v_bv_c&v_c^2\end{pmatrix}
=\frac{1+\rho}{2}vv^T+\frac{1-\rho}{2}v_-v_-^T
\succeq\frac{1+\rho}{2}vv^T.
\tag{947.19}
$$
No sign assumption on $v_b,v_c$ is involved. Since $R_0>0$ for
distinct $1,b,c$, set $q=v^TR_0^{-1}v\ge0$ and test (947.19)
against $R_0^{-1}v$. This gives
$q\ge(1+\rho)q^2/2$, whence $q\le2/(1+\rho)$, also if
$q=0$. The anchor Schur identity (946.44) now yields (947.1).
The real calculation controls complex rows as well, by Theorem 947.2
or the real Riesz maximizer in (946.2).

At a finite positive collision, the simple-resolvent Gram matrix need
not remain invertible. Instead use the polynomial-numerator basis
$s^j/[(s+1)(s+b)(s+c)]$, $j=0,1,2$, from Theorem 946.1.
Its Gram is positive definite at every positive pair, and both Gram
and functional coordinates are continuous. Approximate a colliding
pair by distinct positive poles and pass to the limit in (947.1).
The continuity of $\rho$ gives the claimed bound for $C_3^*$,
including $b=c$, either pole equal to one, and $b=c=1$. This
procedure preserves the derivative directions; specializing a
singular simple-pole matrix before inversion would not do so.

For $b=r\tau,c=\tau$, $\rho(b,c)=\kappa(r)$ independently of
$\tau$. The simultaneous small-pole limit in Theorem 946.2 proves
the reverse inequality for the supremum in (947.17). Explicitly, for
$0<r<1$ the basis $f_1,\sqrt b f_b,\sqrt c f_c$ has limiting Gram
and functional coordinates
$$
\begin{pmatrix}
1/2&0&0\\0&1&\kappa(r)\\0&\kappa(r)&1
\end{pmatrix},\qquad (1/2,1,1)^T.
\tag{947.20}
$$
The low block contributes $2/(1+\kappa(r))$ to the squared dual
norm. At $r=1$ use the confluent basis
$f_1,\sqrt\tau f_\tau,\tau^{3/2}f_\tau^2$ instead. Its low
block and functional tend to
$$
\begin{pmatrix}1&1/2\\1/2&1/3\end{pmatrix},\qquad(1,1/2)^T,
\tag{947.21}
$$
whose squared dual norm is one, and its cross Grams with the anchor
vanish. This proves (947.17), including the confluent endpoint.
Attainment here means a supremum approached at the small-pole
boundary, not a claim that a finite positive pair realizes it.

Finally $\rho>0$ makes the upper bound at most $5/2$. Along the
separated rays $b=\delta^2,c=\delta$,
$$
\rho(\delta^2,\delta)=
\frac{\sqrt\delta\log(1/\delta)}{1-\delta}\longrightarrow0.
$$
Theorem 946.2, or its basis in (946.13), gives limiting Gram
$\operatorname{diag}(1/2,1,1)$ and functional $(1/2,1,1)^T$.
Their squared dual norm is $1/2+1+1=5/2$, proving (947.18).
The Schur identity then proves (946.45). At any fixed positive pair
(947.1) is strictly below $5/2$; the global sharp value is approached
through separating small poles. $\square$

**Corollary 947.4 (The evaluated finite-loss and tensor consequences of
Theorem 946.4).** Let $P$ be any retained density, $Q>0$ a retained
density with at most three distinct eigenvalues, and $E$ an environment
of dimension $m$. Let $B$ be a joint density satisfying
$$
\begin{gathered}
A=P\otimes I_E/m,\qquad D=Q\otimes I_E/m,\qquad
\operatorname{Tr}_E B=Q,\\
\eta=\|D^{-1/2}(B-D)D^{-1/2}\|_{\mathrm{op}}<1.
\end{gathered}
\tag{947.22}
$$
Set, with the indicated factor order,
$$
\begin{gathered}
R=\sqrt B\,(Q^{-1/2}PQ^{-1/2}\otimes I_E)\sqrt B,\qquad
\Delta=D(A\Vert B)-D(P\Vert Q),\\
M_0=\sqrt A,\qquad M_1=\sqrt B D^{-1/2}\sqrt A,\qquad
a^2=\|M_1-M_0\|_2^2,\qquad e=\|A-R\|_1.
\end{gathered}
\tag{947.23}
$$
In Lemma 946.3 the same coefficient $L_3$ now has the evaluated form
$$
\begin{gathered}
J_\eta=[\sqrt{1-\eta},\sqrt{1+\eta}],\\
L_3(\eta)=\max_{p\in J_\eta}\max(1,p^2)
 \left[\sqrt{5/2}+B_3(J_\eta)|p-1|\right]^2,\\
L_3(0)=5/2,\qquad L_3(\eta)=5/2+O(\eta).
\end{gathered}
\tag{947.24}
$$
Here $B_3(J)$ is the finite derivative bound defined in (946.20);
it is not assigned a new numerical value. Then
$$
a^2\le L_3(\eta)\Delta,\qquad
e^2\le4L_3(\eta)\Delta=[10+O(\eta)]\Delta.
\tag{947.25}
$$
These are bounds on the actual finite entropy loss. They are uniform
in dimension, multiplicities, coherences, $P$, and the spectral floor of
$Q$. Singular $P$ is allowed. At $\Delta=0$ the ordinary return is exact.

The existing tensor consequence (946.35) holds with this same
$L_3(\eta)$. Namely, with
$\gamma=\max\{0,1-L_3(\eta)\Delta/2\}$, every $N\ge1$ and every
common CPTP map $\Lambda_N$ satisfy
$$
\begin{aligned}
\|\Lambda_N(A^{\otimes N})-\Lambda_N(R^{\otimes N})\|_1
&\le2\sqrt{1-\gamma^{2N}}\\
&\le\min\{2,2\sqrt{N L_3(\eta)\Delta}\}.
\end{aligned}
\tag{947.26}
$$
It compares the tensor powers of the original source and ordinary
return, followed by the same processing.

*Proof.* Theorem 947.3 evaluates $K_3$ in Lemma 946.3 and Theorem
946.4. The complex extension in Theorem 947.2 ensures that the scalar
bound applies to the coherent rows in (946.34). The uniform displacement
lemma compares the actual row parameter
$p=\sqrt{\lambda_\ell/a}\in J_\eta$ to its anchor; no Hessian
replacement of $\Delta$ is made. Summing those rows and applying
$e\le2a$ gives (947.25). In particular, for $0\le\eta\le3/4$,
(946.28) reads
$$
5/2\le L_3(\eta)
\le(1+\eta)\left[\sqrt{5/2}
                    +B_3([1/2,3/2])\eta\right]^2.
\tag{947.27}
$$
The actual marginal condition makes $R$ a density and
$\|M_0\|_2=\|M_1\|_2=1$. For the purification overlap
$\zeta=\operatorname{Tr}(M_0^*M_1)$,
$\operatorname{Re}\zeta=1-a^2/2$, hence $|\zeta|\ge\gamma$.
The tensor overlap has modulus $|\zeta|^N$. The trace distance of the
pure purifications, followed by partial trace and $\Lambda_N$, gives
the first inequality in (947.26); the elementary power bound gives
the second. This uses $|\zeta|^N$, without assuming the overlap real.
The one-copy sharp constant ten does not assert tensor sharpness at
nonvanishing total loss. Nor does (947.25) replace $4L_3(\eta)$ by
ten at a fixed nonzero $\eta$. $\square$

**Corollary 947.5 (The evaluated physical optimum and access to both
marginals).** With the precise suprema of (946.37), Theorem 946.5 now
gives
$$
\boxed{\Gamma_3=10,\qquad\Gamma_3^{\mathrm{Gram}}=5/2.}
\tag{947.28}
$$
The same values hold if one requires exactly three distinct retained
eigenvalues, if one requires faithful $P$, or if one additionally
requires the exact environment marginal
$\operatorname{Tr}_H B=I_E/m$. These restrictions can be imposed
together when arbitrary retained multiplicities are allowed. Thus even
access to both exact reference marginals $Q$ and $I_E/m$ does not lower
these optimal uniform asymptotic coefficients within the stated class.

*Proof.* The upper bounds follow from (947.24)--(947.25), uniformly
over every class in question. For the lower bounds take
$b_n=\delta_n^2,c_n=\delta_n$, $\delta_n\downarrow0$, and the real
maximizing rows $z_n=G(b_n,c_n)^{-1}\ell$. Their scalar quotients
approach $5/2$ by Theorem 947.3. The realization in Theorem 946.5
makes each row physical. Its order of limits is important: for each
fixed spectrum and row, take the perturbation parameter $t\to0$ at
fixed $\varepsilon>0$, and then let $\varepsilon\downarrow0$ to
remove the reverse-row costs in (946.42). Choose actual finite
$\varepsilon_n,t_n>0$ diagonally so that the two quotients approximate
their row values, $\Delta_n>0$, and
$t_n\|W_n\|_{\mathrm{op}}\to0$. Consequently
$a_n^2/\Delta_n\to5/2$ and $e_n^2/\Delta_n\to10$.
Positivity is enforced at every finite tuple by
$t_n\|W_n\|_{\mathrm{op}}<1$; no uniform Taylor remainder in a
collapsing spectrum or in $\varepsilon$ is used.

For clarity about the second marginal, the elementary retained-rank-three
witness has, in the two environment blocks, weights
$(1\pm t\operatorname{Tr}V/Z)/2$. It has the actual retained marginal
$Q$, but need not have tracial environment marginal. To impose both,
use the source-orthogonal padding of Theorem 946.5:
$$
T'=\operatorname{diag}(1,b,c,1),\qquad
V'=V\oplus(-V_{00}),\qquad
\psi'=\psi_\varepsilon\oplus0,\qquad
Q'=T'/(Z+1).
\tag{947.29}
$$
Because $V_{11}=V_{22}=0$ in (946.39),
$\operatorname{Tr}V'=0$. With
$W'=T'^{-1/2}V'T'^{-1/2}$ and the construction (946.40), both
$\operatorname{Tr}_E B=Q'$ and $\operatorname{Tr}_H B=I_2/2$
hold exactly. The new vector carries no source mass, contributes no
row cost, and repeats the anchor eigenvalue; there are still exactly
three distinct retained eigenvalues. It preserves the limiting
quotients. It does not establish the optional second-marginal claim
at retained rank exactly three.

Finally, at each finite tuple replace $P$ by
$(1-\alpha)P+\alpha I_H/\dim H$ with sufficiently small $\alpha>0$.
The loss and ordinary return depend linearly on $P$, and the relevant
norms are continuous. Positive loss and both quotient approximations
therefore persist. This operation leaves $B,Q'$ and its two marginal
equalities unchanged. Taking $\alpha_n$ sufficiently small supplies
faithful-source witnesses as well. These witnesses prove (947.28) in
all the stated subclasses. $\square$

**Provenance and scope.** The scalar multiplier and contour-contraction
argument were supplied in the accompanying `petz-oracle-proof.txt`
research note and checked here against the pinned definitions. This
supplement supplies the branch-endpoint, cutoff, signed-weight, and
complex-coefficient details. Its fixed-ratio and separated-ray lower
limits reuse Theorem 946.2; its physical realization, optional matched
environment marginal, and tensor comparison reuse Theorems 946.4--946.5
and (946.35). This is a mathematical manuscript proof, without a
literature-priority claim, Lean verification, freezing, or official
acceptance. It proves the sharp scalar and one-copy asymptotic physical
constants in the three-distinct-eigenvalue class; no unrestricted
spectral recovery constant or tensor optimality is asserted.

**Corollary 947.6 (explicit finite-loss coefficient).** In the class of
Theorem 946.4 let $eta$ denote the actual relative perturbation
and set
$$
L(\eta)=\frac{1}{1-\eta}
\left[\sqrt{\frac52}+\frac{\sqrt{-\eta-\log(1-\eta)}}\pi\right]^2,
\qquad 0\le\eta<1.
$$
Then $a^2\le L(\eta)\Delta$ and $e^2\le4L(\eta)\Delta$. Equation
(946.35) holds with $L(\eta)$ in place of $L_3(\eta)$. In particular,
$L(\eta)=5/2+(5/2+\sqrt5/\pi)\eta+O(\eta^2)$ as $\eta\downarrow0$.

**Proof.** The integral in (946.19) gives
$$
\mathcal L_p(f)-p^{-1}\mathcal L_1(f)
 =\frac{p^2-1}{\pi p}\int_0^\infty
 \frac{\sqrt s\, f(s)}{(s+p^2)(s+1)}\,ds .
$$
Weighted Cauchy–Schwarz in $E_1$ bounds its absolute value by
$\sqrt{p^2-1-\log(p^2)}\sqrt{E_1(f)}/(\pi p)$ because
$$
\int_0^\infty\frac{s}{(s+p^2)^2(s+1)}\,ds
  =F(p^2)-p^2h(p^2)=g(p^2).
$$
The formula is continuous at $p=1$. Applying the anchored bound
$|\mathcal L_1(f)|^2\le(5/2)E_1(f)$ and
$E_1(f)\le\max(1,p^2)E_p(f)$ now gives
$$
 |\mathcal L_p(f)|^2\le
 \frac{\max(1,p^2)}{p^2}
 \left[\sqrt{\frac52}
   +\frac{\sqrt{p^2-1-\log(p^2)}}{\pi}\right]^2 E_p(f).
$$
For $p^2\in[1-\eta,1+\eta]$, both factors of the coefficient attain
their maximum at $p^2=1-\eta$. For the second factor this follows
by monotonicity on each side of one and
$\log((1+\eta)/(1-\eta))\ge2\eta$. Apply the row representation
(946.34) and the trace and purification estimates in Theorem 946.4.
The stated expansion follows from the Taylor series of $\log(1-\eta)$.
$\square$

The same argument converts any anchored bound in $E_1$ into an
explicit estimate for a displaced row. The finite-$\eta$ coefficient
above is an upper bound. The sharp physical value ten concerns the
limit in (946.37).

## 追加锚（本行以下为增补区）

## 948. Exact all-pole reading bounds and sharp ordinary Petz coefficients

This append continues §§945–946 at Theory source commit
`84512e41320a005bab0ef86a57c2313c35bf60d3`, the analytic contraction
of §947, and its explicit displacement estimate, Corollary 947.6.
An explicit positive Cauchy-transform interpolant handles an arbitrary
finite multiset of poles.
It proves the sharp unweighted bound needed to extend the anchored
argument to every fixed number of distinct retained eigenvalues.

All poles are strictly positive, all spaces in the physical statements
are finite dimensional, logarithms are natural, traces are ordinary,
and the trace norm is the full trace norm. Spectral multiplicities are
arbitrary. Coincident scalar interpolation nodes are treated as
confluent directions; an eigenvalue of a physical matrix is counted
only once among its distinct poles, regardless of its multiplicity.

**Theorem 948.1 (The exact universal unweighted reading bound).**
For a positive multiset $\mathbf b=(b_1,\ldots,b_n)$, $n\ge1$, set
$$
\begin{gathered}
f_b(s)=(s+b)^{-1},\qquad
W(\mathbf b)=\left\{\frac{p(s)}{\prod_{j=1}^n(s+b_j)}:
                                      \deg p\le n-1\right\},\\
\mathcal U(f)=\frac1\pi\int_0^\infty\frac{f(s)}{\sqrt s}\,ds,
\qquad \|f\|_0^2=\int_0^\infty |f(s)|^2\,ds.
\end{gathered}
\tag{948.1}
$$
Both integrals are well defined on $W(\mathbf b)$. There exists a real
nonnegative $u_{\mathbf b}\in L^2(0,\infty)$ such that
$$
\mathcal U(f)=\int_0^\infty u_{\mathbf b}(s)f(s)\,ds
\quad(f\in W(\mathbf b)),\qquad
\|u_{\mathbf b}\|_0^2\le n.
\tag{948.2}
$$
For every finite positive multiset with $n\ge2$ the last inequality is
strict. Consequently, including complex coefficients and repeated-node
derivative directions,
$$
\|\mathcal U|_{W(\mathbf b)}\|_*^2
\le\|u_{\mathbf b}\|_0^2\le n,
\qquad
\|\mathcal U|_{W(\mathbf b)}\|_*^2<n\quad(n\ge2).
\tag{948.3}
$$
For distinct nodes, if $K_0$ is the $L^2(ds)$ Gram matrix of the $f_{b_j}$
and $d_j=b_j^{-1/2}$, this says
$$
\begin{gathered}
(K_0)_{ij}=\begin{cases}
\displaystyle\frac{\log(b_j/b_i)}{b_j-b_i},&i\ne j,\\
b_i^{-1},&i=j,
\end{cases}\qquad
\|\mathcal U|_{W(\mathbf b)}\|_*^2=d^T K_0^{-1}d\le n.
\end{gathered}
\tag{948.4}
$$
The supremum over distinct positive $n$-tuples is exactly $n$.
For $n=1$ every node attains the value one. For $n\ge2$ the sharp
value is a supremum approached through separating logarithmic scales;
it is not attained at a finite positive multiset.

*Proof: the analytic interpolant and its branches.* Write $r_j=\sqrt{b_j}$
and define, for $\operatorname{Re}w>0$,
$$
\mathcal B(w)=\prod_{j=1}^n\frac{w-r_j}{w+r_j},\qquad
\Phi(v)=\frac{1-v^2}{2v}\operatorname{Log}\frac{1+v}{1-v},
\qquad \Phi(0)=1.
\tag{948.5}
$$
Each factor of $\mathcal B$ has modulus strictly less than one in
this half-plane. For $|v|<1$ the Cayley quotient $(1+v)/(1-v)$ has
positive real part, so its principal logarithm is analytic there.
The apparent singularity at zero is removable, and expansion gives
$$
\Phi(v)=1-\frac23v^2+O(v^4).
\tag{948.6}
$$
On $\Omega=\mathbb C\setminus(-\infty,0]$ use the principal square
root and put
$$
\mathscr H(z)=\frac{\Phi(\mathcal B(\sqrt z))}{\sqrt z}.
\tag{948.7}
$$
It is holomorphic on $\Omega$ and satisfies Schwarz reflection.
These choices introduce no branch cut inside $\Omega$.
At any positive node $b$ of multiplicity $h$ in $\mathbf b$,
$\mathcal B(\sqrt z)$ has a zero of order $h$. Hence
$$
\mathscr H(z)-z^{-1/2}=O((z-b)^{2h}).
\tag{948.8}
$$
In particular, $\mathscr H(b_j)=b_j^{-1/2}$.

*Proof: the two banks of the cut.* For $y>0$ define the continuous,
unwrapped phase
$$
\theta_j(y)=2\arctan(r_j/y)\in(0,\pi),\qquad
\varphi(y)=\sum_{j=1}^n\theta_j(y).
\tag{948.9}
$$
The identity
$(iy-r_j)/(iy+r_j)=\exp(i\theta_j(y))$ gives
$\mathcal B(iy)=\exp(i\varphi(y))$. This uses the continuous phase
from $n\pi$ to zero, not the principal argument of the product.
For $v=e^{i\varphi}\ne\pm1$,
$$
\frac{1-v^2}{2v}=-i\sin\varphi,\qquad
\frac{1+v}{1-v}=i\cot(\varphi/2).
\tag{948.10}
$$
The boundary argument of the principal logarithm of the last quotient
is $\pi/2$ or $-\pi/2$ according to the sign of $\cot(\varphi/2)$.
Since this sign is the sign of $\sin\varphi$,
$$
\operatorname{Re}\Phi(e^{i\varphi})=\frac\pi2|\sin\varphi|.
\tag{948.11}
$$
As $v\to\pm1$ from the closed disk, the function $\Phi$ tends to
zero: its possible singularities have the form $\delta\log\delta$.
Thus it has continuous traces also at these points. Because
$\sqrt{-s+i0}=i\sqrt s$, the upper-cut imaginary part in (948.7) is
$-\operatorname{Re}\Phi(\mathcal B(i\sqrt s))/\sqrt s$.
Define
$$
u_{\mathbf b}(s):=-\frac1\pi\operatorname{Im}\mathscr H(-s+i0)
=\frac{|\sin\varphi(\sqrt s)|}{2\sqrt s}\ge0.
\tag{948.12}
$$
The lower trace is its Schwarz conjugate. In particular the sign in
(948.12) is the sign for a Cauchy transform with denominator $s+z$.

*Proof: endpoint estimates and the Cauchy representation.* Uniformly
in the closed right half-plane at the respective endpoints,
$$
\begin{aligned}
\mathcal B(w)&=(-1)^n\left(1-2w\sum_jr_j^{-1}+O(w^2)\right)
                                  &&(w\to0),\\
\mathcal B(w)&=1-\frac{2\sum_jr_j}{w}+O(w^{-2})
                                  &&(|w|\to\infty).
\end{aligned}
\tag{948.13}
$$
Near either $\sigma\in\{1,-1\}$, within the disk,
$$
|\Phi(v)|\le C|v-\sigma|(1+|\log|v-\sigma||).
$$
Indeed the logarithm's argument has argument bounded by $\pi/2$;
only its modulus produces the displayed logarithmic growth. The
nonzero leading coefficients in (948.13) also give comparability of
$|\mathcal B(w)-(-1)^n|$ with $|w|$ near zero and of
$|\mathcal B(w)-1|$ with $|w|^{-1}$ near infinity. Consequently,
uniformly up to either bank of the slit,
$$
\begin{aligned}
\mathscr H(z)&=O(1+|\log|z||)&& (z\to0),\\
\mathscr H(z)&=O((1+\log|z|)/|z|)&& (|z|\to\infty).
\end{aligned}
\tag{948.14}
$$
For fixed $d>0$, apply Cauchy's formula to
$\mathscr H(z)/(z-d)$ around the slit, with inner radius
$\varepsilon<d/2$ and outer radius $R>2d$. The inner circular integral
is $O(\varepsilon(1+|\log\varepsilon|))$ and the outer one is
$O((1+\log R)/R)$, so both vanish. The open-cut traces are continuous,
including the finitely many points where $\mathcal B(i\sqrt s)=\pm1$.
Such points therefore contribute no extra term; optional indentations
there have vanishing integrals because the traces are locally bounded.
On compact cut intervals the two banks can be taken to their limits
under the integral. The endpoint bounds in (948.14) dominate the
remaining integrals by an integrable logarithm near zero and by
$O((1+\log s)/s^2)$ at infinity. Taking the jump, with the sign in
(948.12), proves
$$
\mathscr H(d)=\int_0^\infty\frac{u_{\mathbf b}(s)}{s+d}\,ds
\quad(d>0).
\tag{948.15}
$$
Equivalently this holds throughout $\Omega$ by analytic continuation.
No polynomial or branch-endpoint term remains. Directly from
(948.9), $\varphi(y)=n\pi-2y\sum_jr_j^{-1}+O(y^3)$ near zero and
$\varphi(y)=2\sum_jr_j/y+O(y^{-3})$ near infinity. Thus the density
in (948.12) is $O(1)$ at zero and $O(s^{-1})$ at infinity.
These bounds also establish its square integrability and the absolute
convergence of (948.15).

*Proof: phase energy and strictness.* Differentiating the unwrapped
phase gives the positive function
$$
q(y):=-\frac{d\varphi}{d\log y}
=\sum_{j=1}^n\frac{2r_jy}{r_j^2+y^2}
=\sum_{j=1}^n\sin\theta_j(y)>0.
\tag{948.16}
$$
For real $A,B$, $|\sin(A+B)|\le|\sin A|+|\sin B|$.
It follows inductively that $|\sin\varphi(y)|\le q(y)$.
For $n\ge2$ this inequality is strict at every $y>0$: already for
$A,B\in(0,\pi)$,
$$
|\sin(A+B)|\le\sin A|\cos B|+\sin B|\cos A|
<\sin A+\sin B,
$$
and adding further angles preserves strictness by the preceding sine
inequality. This proof allows repeated $r_j$.

The map $y\mapsto\varphi(y)$ is a smooth strictly decreasing
bijection from $(0,\infty)$ to $(0,n\pi)$. With
$y(v)=\varphi^{-1}(v)$, substitution $s=y^2$ and then $v=\varphi(y)$
gives
$$
\begin{aligned}
\|u_{\mathbf b}\|_0^2
&=\frac12\int_0^\infty\sin^2\varphi(y)\,\frac{dy}{y}\\
&=\frac12\int_0^{n\pi}\frac{\sin^2v}{q(y(v))}\,dv
\le\frac12\int_0^{n\pi}|\sin v|\,dv=n.
\end{aligned}
\tag{948.17}
$$
For $n\ge2$ the integrand inequality is strict except at the finitely
many zeros of $\sin v$, giving strict inequality for the integral.
For $n=1$ it is an equality, and $u_b(s)=\sqrt b/(s+b)$ has squared
norm one.

*Proof: confluent interpolation and sharpness.* Differentiate
(948.15) at a positive node $b$ of multiplicity $h$. Differentiation
under the integral is justified by the bounds just established and a
fixed positive neighborhood of $b$. Equation (948.8) yields, for
$1\le a\le h$,
$$
\int_0^\infty\frac{u_{\mathbf b}(s)}{(s+b)^a}\,ds
=\frac{(-1)^{a-1}}{(a-1)!}
       \left.\frac{d^{a-1}}{dz^{a-1}}z^{-1/2}\right|_{z=b}
=\mathcal U((s+b)^{-a}).
\tag{948.18}
$$
The last equality follows either by differentiating
$\mathcal U(f_b)=b^{-1/2}$ or by its beta integral. For example the
first three readings are $b^{-1/2}$, $\tfrac12b^{-3/2}$,
$\tfrac38b^{-5/2}$. Partial fractions show that these jets span
$W(\mathbf b)$ with its full dimension $n$. This proves (948.2),
including all repeated nodes. Cauchy–Schwarz proves (948.3) for real or
complex $f$. For distinct nodes the Gram is positive definite, giving
(948.4).

Finally the functions $\sqrt{b_j}f_{b_j}$ have unit unweighted norm,
reading one, and off-diagonal Grams
$$
\frac{\sqrt{b_ib_j}\log(b_j/b_i)}{b_j-b_i}.
\tag{948.19}
$$
Take $b_j=\varepsilon^j$, $1\le j\le n$, and
$\varepsilon\downarrow0$. Every off-diagonal entry tends to zero,
so the Gram tends to $I_n$ and the squared dual norm tends to $n$.
Together with (948.3) this proves the exact supremum and its
nonattainment for $n\ge2$. $\square$

**Theorem 948.2 (The exact anchored constant for every pole count).**
For $k\ge1$ and a positive multiset
$\mathbf d=(1,d_1,\ldots,d_{k-1})$ define
$$
\begin{gathered}
V(\mathbf d)=\left\{\frac{p(s)}{(s+1)\prod_{j=1}^{k-1}(s+d_j)}:
                                         \deg p\le k-1\right\},\\
E_1(f)=\int_0^\infty\frac{|f(s)|^2}{s+1}\,ds,\qquad
\mathcal L_1(f)=\frac1\pi\int_0^\infty
                            \frac{f(s)}{\sqrt s(s+1)}\,ds,\\
C_k^*(\mathbf d)=\|\mathcal L_1|_{(V(\mathbf d),E_1)}\|_*^2,
\qquad \mathsf K_k=\sup_{d_1,\ldots,d_{k-1}>0}C_k^*(\mathbf d).
\end{gathered}
\tag{948.20}
$$
Then, with all confluent directions retained,
$$
\boxed{\mathsf K_k=k-\tfrac12},\qquad
|\mathcal L_1(f)|^2\le(k-\tfrac12)E_1(f).
\tag{948.21}
$$
Here $\mathsf K_3$ is the $K_3$ of (946.10); the notation
$\mathsf K_k$ distinguishes this exact anchored supremum from the
coarse finite-loss coefficient called $K_k$ in Theorem 945.1.

*Proof.* First assume the $k$ poles are distinct, and put $n=k-1$.
For $n\ge1$ use the real functions from §§946–947,
$$
\begin{gathered}
g(x)=\int_0^\infty\frac{ds}{(s+1)^2(s+x)},\qquad
\ell(x)=\frac1{\sqrt x(1+\sqrt x)},\\
\psi_j=f_{d_j}-2g(d_j)f_1,\qquad
v_j=\ell(d_j)-g(d_j),\qquad
\mathfrak m(x)=\sqrt x[\ell(x)-g(x)].
\end{gathered}
\tag{948.22}
$$
The functions $\psi_j$ are orthogonal to $f_1$ in
$\mathcal H=L^2(ds/(1+s))$, and $\mathcal L_1(\psi_j)=v_j$.
Let $R_0$ be their Gram, and let $K_0$ be the unweighted Gram of the
$f_{d_j}$. The multiplier is precisely the analytic multiplier in
Lemma 947.1. Its proof, and the duality proof of Theorem 947.2, apply
to any finite number of terms. Explicitly, for real $a_j$ and real
$u\in C_c^\infty(0,\infty)$, that lemma gives a $Y$ with
$$
\begin{aligned}
\int_0^\infty u(s)\sum_j a_j\mathfrak m(d_j)f_{d_j}(s)\,ds
 &=\int_0^\infty Y(s)\sum_j a_j\psi_j(s)\,ds,\\
\left|\int_0^\infty Y\sum_j a_j\psi_j\,ds\right|
 &\le\|u\|_0\left\|\sum_j a_j\psi_j\right\|_{\mathcal H}.
\end{aligned}
\tag{948.23}
$$
This uses both $\int Yf_1=0$ and
$\int(1+s)Y^2\,ds\le\int u^2\,ds$. Taking the supremum over
the dense smooth unit ball proves
$$
R_0\succeq D_{\mathfrak m}K_0D_{\mathfrak m},\qquad
D_{\mathfrak m}=\operatorname{diag}(\mathfrak m(d_j)).
\tag{948.24}
$$
This comparison extends to complex coefficients because its matrices
are real symmetric: the Hermitian quadratic form at $a=x+iy$ is the
sum of the real forms at $x$ and $y$.

For complex $a$ set $x_j=\mathfrak m(d_j)a_j$ and
$h(s)=\sum_jx_jf_{d_j}(s)$. By Theorem 948.1,
$$
\left|\sum_j a_jv_j\right|^2
=|\mathcal U(h)|^2\le n\|h\|_0^2
\le n\left\|\sum_j a_j\psi_j\right\|_{\mathcal H}^2.
\tag{948.25}
$$
There is no division by $\mathfrak m(d_j)$ and no sign assumption on
$v_j$. Orthogonal decomposition along the anchor, for which
$E_1(f_1)=\mathcal L_1(f_1)=1/2$, gives the Schur identity
$$
C_k(\mathbf d)=\frac12+v^TR_0^{-1}v\le\frac12+n.
\tag{948.26}
$$
For $n\ge2$ one may replace $n$ in (948.25) by the strictly smaller
unweighted dual norm in (948.3), so (948.26) is strict for every
finite distinct configuration with $k\ge3$. For $k=1$, the anchor
alone has constant $1/2$.

At a finite positive collision use the polynomial-numerator basis
$$
\frac{s^j}{(s+1)\prod_{i=1}^{k-1}(s+d_i)},\qquad 0\le j\le k-1.
\tag{948.27}
$$
It remains linearly independent. On any compact positive parameter
set its Gram and functional coordinates are continuous by dominated
convergence, and its Gram is positive definite. Thus $C_k^*$ is
continuous there and the non-strict bound (948.21) follows from
approximation by distinct poles. This includes coincidences at the
anchor. It retains the dimension $k$, unlike specializing a
simple-pole matrix before inversion.

To prove sharpness for $k\ge2$, take $d_j=\varepsilon^j$,
$1\le j\le k-1$, and use the basis
$f_1,\sqrt{d_1}f_{d_1},\ldots,\sqrt{d_{k-1}}f_{d_{k-1}}$.
As $\varepsilon\downarrow0$, its weighted Gram and functional
coordinates tend respectively to
$$
\operatorname{diag}(1/2,1,\ldots,1),\qquad(1/2,1,\ldots,1)^T.
\tag{948.28}
$$
Indeed $d\int ds/[(s+1)(s+d)^2]\to1$,
$\sqrt d\,g(d)\to0$, and low-low cross Grams are bounded by the
unweighted expression (948.19), which tends to zero. The readings
are $\sqrt d\,\ell(d)=(1+\sqrt d)^{-1}\to1$.
The limiting squared dual norm is $1/2+(k-1)$, proving (948.21).
$\square$

**Lemma 948.3 (Explicit displacement for all anchored pole spaces).**
For $f\in V(\mathbf d)$ and $p>0$, use the definitions of (946.19),
$$
\mathcal L_p(f)=\frac p\pi\int_0^\infty
                 \frac{f(s)}{\sqrt s(s+p^2)}\,ds,
\qquad E_p(f)=\int_0^\infty\frac{|f(s)|^2}{s+p^2}\,ds.
$$
Then
$$
|\mathcal L_p(f)|^2\le
\frac{\max\{1,p^2\}}{p^2}
\left[\sqrt{k-\tfrac12}
 +\frac{\sqrt{p^2-1-\log(p^2)}}\pi\right]^2E_p(f).
\tag{948.29}
$$
In particular, for $0\le\eta<1$ and $p^2\in[1-\eta,1+\eta]$,
one may use the uniform coefficient
$$
\begin{gathered}
L_k(\eta)=\frac1{1-\eta}
 \left[\sqrt{k-\tfrac12}
       +\frac{\sqrt{-\eta-\log(1-\eta)}}\pi\right]^2,\\
L_k(0)=k-\tfrac12,\qquad
L_k(\eta)=k-\tfrac12+
 \left(k-\tfrac12+\frac{\sqrt{2k-1}}\pi\right)\eta
 +O_k(\eta^2).
\end{gathered}
\tag{948.30}
$$

*Proof.* Subtract the singular part of the functional, as in
Corollary 947.6:
$$
\mathcal L_p(f)-p^{-1}\mathcal L_1(f)
=\frac{p^2-1}{\pi p}\int_0^\infty
       \frac{\sqrt s\,f(s)}{(s+p^2)(s+1)}\,ds.
\tag{948.31}
$$
For $x>0$, elementary partial fractions give
$$
\int_0^\infty\frac{s\,ds}{(s+x)^2(s+1)}
=\frac{x-1-\log x}{(x-1)^2},
\tag{948.32}
$$
with value $1/2$ at $x=1$. Weighted Cauchy–Schwarz in $E_1$ therefore
bounds (948.31) by
$\sqrt{p^2-1-\log(p^2)}\sqrt{E_1(f)}/(\pi p)$ in absolute value.
Combine Theorem 948.2 with
$E_1(f)\le\max\{1,p^2\}E_p(f)$ to obtain (948.29), also at $p=1$.
The subtraction is essential: the original singular integral kernel
alone has infinite dual norm on the full space with energy $E_1$.

For $x\in[1-\eta,1+\eta]$, the factor
$\max\{1,x\}/x$ is largest at $1-\eta$. The function
$x-1-\log x$ decreases up to one and increases thereafter, and
$$
(1-\eta)-1-\log(1-\eta)
-[(1+\eta)-1-\log(1+\eta)]
=\log\frac{1+\eta}{1-\eta}-2\eta\ge0.
$$
Thus its maximum also occurs at $1-\eta$. This proves (948.30).
Expansion of $-\eta-\log(1-\eta)=\eta^2/2+O(\eta^3)$ gives
the stated one-sided expansion. $\square$

**Theorem 948.4 (Actual finite-loss ordinary Petz bounds for every fixed
spectral count).** Let $k\ge1$. Let $P$ be any retained density and
$Q>0$ a retained density with at most $k$ distinct eigenvalues. On an
environment $E$ of dimension $m\ge1$ let $B$ be a joint density and set
$$
\begin{gathered}
A=P\otimes I_E/m,\qquad D=Q\otimes I_E/m,\qquad H_B=B-D,\\
\operatorname{Tr}_E B=Q,\qquad
\eta=\|D^{-1/2}H_BD^{-1/2}\|_{\mathrm{op}}<1,\\
R=\sqrt B\,(Q^{-1/2}PQ^{-1/2}\otimes I_E)\sqrt B,\qquad
\Delta=D(A\Vert B)-D(P\Vert Q),\\
M_0=\sqrt A,\qquad M_1=\sqrt B D^{-1/2}\sqrt A,\qquad
a^2=\|M_1-M_0\|_2^2,\qquad e=\|A-R\|_1.
\end{gathered}
\tag{948.33}
$$
Then
$$
\boxed{a^2\le L_k(\eta)\Delta,\qquad
       e^2\le4L_k(\eta)\Delta.}
\tag{948.34}
$$
In particular the bounding coefficients tend to $k-1/2$ and $4k-2$
as $\eta\downarrow0$, uniformly in dimensions, multiplicities, joint
coherence, $P$, and the spectral floor of $Q$. Singular $P$ is allowed;
no commutation or pinching is assumed. At zero loss $R=A$.

With $\gamma=\max\{0,1-L_k(\eta)\Delta/2\}$, every integer $N\ge1$
and every common CPTP map $\Lambda_N$ also satisfy
$$
\begin{aligned}
\|\Lambda_N(A^{\otimes N})-\Lambda_N(R^{\otimes N})\|_1
&\le2\sqrt{1-\gamma^{2N}}\\
&\le\min\{2,2\sqrt{N L_k(\eta)\Delta}\}.
\end{aligned}
\tag{948.35}
$$
The return $R^{\otimes N}$ is the ordinary return for the tensor
reference under the tensor partial trace.

*Proof: marginal normalization and true entropy loss.* The marginal
equality implies $\operatorname{Tr}R=1$. The factor order in (948.33)
gives $M_0M_0^*=A$, $M_1M_1^*=R$, and
$\|M_0\|_2=\|M_1\|_2=1$. It does not commute $P$ with $Q$.
Since $B\ge(1-\eta)D>0$, product logarithms give, also for singular $P$,
$\Delta=\operatorname{Tr}A(\log D-\log B)$.
Put $G_D(s)=(D+sI)^{-1}$, $G_B(s)=(B+sI)^{-1}$ and
$g_s=(Q/m+sI_H)^{-1}$. The exact resolvent identity gives
$$
\begin{gathered}
G_B-G_D=-G_DH_BG_D+G_DH_BG_BH_BG_D,\\
\operatorname{Tr}A G_DH_BG_D
=\frac1m\operatorname{Tr}_H[g_sPg_s\operatorname{Tr}_E H_B]=0,\\
\Delta=\int_0^\infty
       \operatorname{Tr}A G_DH_BG_BH_BG_D\,ds\ge0.
\end{gathered}
\tag{948.36}
$$
This is the actual finite loss, not a quadratic replacement. Each
finite tuple has a positive spectral floor, sufficient for convergence
near zero; the integrand is $O(s^{-3})$ at infinity. No uniform floor
is needed.

*Proof: the exact coherent rows and their anchors.* Let $d_j$ be the
$q\le k$ distinct eigenvalues of $D$, and $\Pi_j$ their full spectral
projections. Take an independent eigenbasis $v_\ell$ of $B$, with
eigenvalues $\lambda_\ell>0$, and write
$P=\sum_\alpha p_\alpha|\psi_\alpha\rangle\langle\psi_\alpha|$.
For an environment basis vector $e_\beta$, set
$u=\psi_\alpha\otimes e_\beta$ and
$z_j=\langle v_\ell,H_B\Pi_j u\rangle$ for that row. The identity
$$
\sqrt B(\sqrt B-\sqrt D)+(\sqrt B-\sqrt D)\sqrt D=H_B
$$
and (948.36) give, exactly as in (946.34),
$$
\begin{aligned}
a^2&=\sum_{\alpha,\beta,\ell}\frac{p_\alpha}{m}
 \left|\sum_{j=1}^q
 \frac{z_j}{\sqrt{d_j}(\sqrt{\lambda_\ell}+\sqrt{d_j})}\right|^2,\\
\Delta&=\sum_{\alpha,\beta,\ell}\frac{p_\alpha}{m}
 \int_0^\infty\frac1{s+\lambda_\ell}
             \left|\sum_{j=1}^q\frac{z_j}{s+d_j}\right|^2\,ds.
\end{aligned}
\tag{948.37}
$$
The coefficients $z_j$ include the entire multiplicity at each input
pole, and retain every coherence inside that row.

Order the eigenvalues of $D$ and $B$ increasingly, with multiplicity.
Min–max and $(1-\eta)D\le B\le(1+\eta)D$ imply
$$
(1-\eta)d_\ell^\uparrow\le\lambda_\ell^\uparrow
                      \le(1+\eta)d_\ell^\uparrow.
\tag{948.38}
$$
Pair the row with the input pole $a=d_\ell^\uparrow$. This pairs
ordered eigenvalues and does not align their eigenvectors.
Scale $s=ax$, $d_j=a\widetilde d_j$ and put
$p^2=\lambda_\ell/a\in[1-\eta,1+\eta]$. The input poles
$\widetilde d_j$ now include one. The squared row functional and the
row energy in (948.37) are respectively $a^{-2}|\mathcal L_p(f)|^2$
and $a^{-2}E_p(f)$ for
$f(x)=\sum_jz_j/(x+\widetilde d_j)$.
Lemma 948.3 bounds the former by $L_q(\eta)$ times the latter.
Since $L_q(\eta)\le L_k(\eta)$, summation proves the amplitude bound
in (948.34). No separation assumption entered this comparison.
Schatten Hölder applied to
$$
R-A=(M_1-M_0)M_1^*+M_0(M_1-M_0)^*
$$
gives $e\le2a$ and the second bound, including the zero-loss assertion.

Finally let $c=\operatorname{Tr}(M_0^*M_1)$. Unit normalization gives
$\operatorname{Re}c=1-a^2/2$ and hence $|c|\ge\gamma$.
Vectorizing the two factors gives normalized purifications with tensor
overlap of modulus $|c|^N$. Their pure-state trace distance, followed
by partial trace and $\Lambda_N$, gives the first line of (948.35).
The bound $1-(1-x)^{2N}\le2Nx$ for $0\le x\le1$, together with the
trivial distance bound two, gives the second. This uses the modulus
of the tensor overlap, without assuming it real. $\square$

**Theorem 948.5 (Exact physical small-perturbation optima).** For the
class (948.33) define
$$
\begin{aligned}
\Gamma_k^{\mathrm{Gram}}&=\lim_{r\downarrow0}\sup\left\{
 \frac{a^2}{\Delta}:0<\eta\le r,\ \Delta>0\right\},\\
\Gamma_k&=\lim_{r\downarrow0}\sup\left\{
 \frac{e^2}{\Delta}:0<\eta\le r,\ \Delta>0\right\}.
\end{aligned}
\tag{948.39}
$$
The suprema allow all finite dimensions and arbitrary retained
multiplicities, with at most $k$ distinct retained eigenvalues. Then
$$
\boxed{\Gamma_k^{\mathrm{Gram}}=k-\tfrac12,\qquad
       \Gamma_k=4k-2.}
\tag{948.40}
$$
The values remain the same if exactly $k$ distinct retained eigenvalues
are required, if $P$ is required faithful, or if the additional exact
marginal $\operatorname{Tr}_H B=I_E/m$ is imposed. These restrictions
can be imposed together with arbitrary retained multiplicities.

*Proof.* The upper bounds follow uniformly from (948.30) and (948.34).
For $k\ge2$ the physical star witnesses of Theorem 945.4 give the
matching lower bounds. To record their normalization, take
$$
\begin{gathered}
x_j=\rho^j\ (0\le j<k),\quad
T=\operatorname{diag}(x_0,\ldots,x_{k-1}),\quad Z=\operatorname{Tr}T,
\quad Q=T/Z,\quad \psi=k^{-1/2}(1,\ldots,1)^T,\\
P=|\psi\rangle\langle\psi|,\quad
F_{00}=F_{0j}=F_{j0}=1\ (j\ge1),\quad F_{ij}=0\ (i,j\ge1),\\
V=T^{1/2}FT^{1/2},\qquad
B=\frac{(T+tV)\oplus(T-tV)}{2Z},\qquad
A=\frac{P\oplus P}{2}.
\end{gathered}
\tag{948.41}
$$
Here $F_{00}=1$ as well as the displayed off-diagonal entries; there
are two environment levels, and $0<t\|F\|_{\mathrm{op}}<1$.
Both $B$ and its retained marginal $Q$ are faithful, the retained
marginal is exact, and $\eta=t\|F\|_{\mathrm{op}}$. The two flag
blocks are not separately renormalized. For
$K_\pm=\sqrt{T\pm tV}\,T^{-1/2}$, the return and loss are exactly
$$
\begin{gathered}
R=\tfrac12\left(|K_+\psi\rangle\langle K_+\psi|
                  \oplus|K_-\psi\rangle\langle K_-\psi|\right),\\
\Delta=\langle\psi,[\log T-\tfrac12\log(T+tV)
                                  -\tfrac12\log(T-tV)]\psi\rangle.
\end{gathered}
\tag{948.42}
$$
At each fixed $\rho>0$ set $h_\rho=K_+'(0)\psi$. Sylvester
differentiation and the exact logarithmic resolvent formula give
$$
\begin{gathered}
h_\rho\longrightarrow\frac{k-1/2}{\sqrt k}e_0
                       \quad(\rho\downarrow0),\\
\lim_{t\to0}a^2/t^2=\|h_\rho\|^2,\qquad
\lim_{t\to0}e^2/t^2=4\|h_\rho\|^2,\\
\lim_{t\to0}\Delta/t^2
=\frac1k\int_0^\infty\left[
 \frac1{s+1}\left(\frac1{s+1}
            +\sum_{j=1}^{k-1}\frac{\sqrt{x_j}}{s+x_j}\right)^2
 +\sum_{j=1}^{k-1}\frac{x_j}{(s+x_j)(s+1)^2}\right]ds
\longrightarrow\frac{k-1/2}{k}>0.
\end{gathered}
\tag{948.43}
$$
The last sum includes all reverse rows forced by Hermiticity.
Each of its integrals is $x_jg(x_j)\to0$. The first integral has
limit $1/2+(k-1)$ by the same low-pole Gram limits as (948.28).
For the trace norm, the real Hermitian derivative
$|h_\rho\rangle\langle\psi|+|\psi\rangle\langle h_\rho|$ has
possible nonzero eigenvalues $\langle\psi,h_\rho\rangle\pm\|h_\rho\|$,
so its full trace norm is $2\|h_\rho\|$. This accounts for the factor
four with the actual flag weights in (948.42).

It follows that the iterated limits, first $t\to0$ at fixed $\rho$
and then $\rho\downarrow0$, are the two values in (948.40).
Choose positive finite $t_n$ after each $\rho_n\downarrow0$, so the
ratios approximate these directional limits, $\Delta_n>0$, and
$t_n\|F\|<1/n$. This produces actual positive instances with
$\eta_n\to0$; it uses no Taylor remainder uniform in a collapsing
spectrum.

For both marginals, replace $T$ by $\widetilde T=T\oplus1$, replace
$F$ by $\widetilde F=F\oplus(-1)$, extend $\psi$ by zero, and use
$\widetilde Z=Z+1$. The added vector is source-orthogonal, and
$$
\operatorname{Tr}(\widetilde T\widetilde F)=1-1=0.
$$
Therefore both environment flag masses are exactly one half and
$\operatorname{Tr}_H B=I_2/2$. The retained marginal is still exact,
and still has exactly $k$ distinct eigenvalues: the added eigenvalue
repeats the anchor. The active source expressions (948.42)–(948.43)
are unchanged. This argument permits an extra retained multiplicity;
it does not claim the optional second-marginal optimum at retained
rank exactly $k$.

At every finite positive-loss instance, replace $P$ by
$(1-\alpha)P+\alpha I_H/\dim H$ with sufficiently small $\alpha>0$.
The loss and return are linear in $P$, and the amplitude and trace
norms are continuous. Positive loss and the approximating quotients
persist. Neither marginal of $B$ changes, so faithful-source and
both-marginal witnesses can be chosen simultaneously.

For completeness $k=1$ has an explicit witness satisfying all the
additional requirements without a spectral limit. Take
$H=E=\mathbb C^2$, $P=Q=I_2/2$, $A=D=I_4/4$, and
$$
B_t=\tfrac14(I_4+t\sigma_z\otimes\sigma_x),\qquad 0<t<1.
\tag{948.44}
$$
The Pauli matrices are traceless Hermitian involutions. Both marginals
are $I_2/2$, $B_t$ is faithful, $Q$ has exactly one distinct eigenvalue,
$\eta=t$, and the ordinary return is $R=B_t$. Directly,
$$
\Delta=-\tfrac12\log(1-t^2),\quad e=t,\quad
 a^2=2-\sqrt{1+t}-\sqrt{1-t}.
\tag{948.45}
$$
Thus $a^2/\Delta\to1/2$ and $e^2/\Delta\to2$, as required.
$\square$

**Provenance.** Independent Codex CLI and GPT Pro reviews checked the
Blaschke-product interpolation, endpoint estimates, and phase integral.
The physical sharpness witnesses and actual loss normalization were checked
against §§945–946 by the independent CLI review. The anchor contraction is Lemma
947.1, checked through its duality argument rather than assuming a
three-by-three matrix inequality extends by size alone. The displacement
calculation is the general form of Corollary 947.6. The exact physical rows,
normalization, and tensor comparison extend (946.33)–(946.35), and the
physical lower bounds reuse Theorem 945.4 with their marginal caveat
preserved. The one-pole endpoint (948.44) supplies the remaining case.
The constants $k-1/2$ and $4k-2$ are the exact one-copy asymptotic
coefficients in (948.39) for each fixed spectral count. The explicit
$L_k(\eta)$ is a valid finite-loss upper bound, not a claim of optimality
at positive $\eta$. Formula (948.35) is a tensor consequence, not a
sharp tensor coefficient at nonvanishing total loss. The sharp values
grow with $k$ and give no universal constant independent of an
unrestricted number of distinct retained eigenvalues. The source remains
$P\otimes I_E/m$ and the channel remains the true partial trace throughout.

**Corollary 948.6 (finite-loss bound without a relative-order assumption).**
Use the tracial product source, true partial trace, and ordinary recovery
of (946.29)–(946.30). Suppose the retained reference $Q>0$ has at
most $k$ distinct eigenvalues. For every joint density $B$ with
$\operatorname{Tr}_E B=Q$ and finite actual loss,
$$
a^2\le k\Delta,\qquad e^2\le4k\Delta .
$$
The purification comparison (946.35) holds with $k$. When $\eta<1$,
one can use the smaller of $k$ and the explicit small-perturbation
bound $L_k(\eta)$.

**Proof.** First consider full-rank $B$. For an unanchored scalar row,
replace $m$ of Lemma 947.1 by
$m_{\mathrm{free}}(z)=(1+\sqrt z)^{-1}$ on the principal branch.
At $t=-s<0$ one has
$(1-t)|m_{\mathrm{free}}(t+i0)|^2=1$. At $0<t<1$ the expression is
$(1-\sqrt t)/(1+\sqrt t)\le1$, and at $t\ge1$ it is nonpositive.
For the Cauchy transform $H(z)=\int_0^\infty u(s)/(s+z)\,ds$ of a real
test function $u\in C_c^\infty(0,\infty)$ as in (947.3), the product
$Q_{\mathrm{free}}=m_{\mathrm{free}}H$ is bounded at zero because the
support of $u$ is separated from zero. The product is
$O(|z|^{-3/2})$ at infinity. Thus the upper semicircle integral
of $(1-z)Q_{\mathrm{free}}^2$ still vanishes in the limit,
as does the outer arc in the representation around the cut.
The proof of (947.4) gives the same contraction, with
$m_{\mathrm{free}}(d)H(d)$ as the reading. It follows, by testing
against arbitrary real smooth compactly supported functions and extending
by density, that the weighted Gram of the simple poles $f_{d_j}$
dominates the unweighted Gram of $m_{\mathrm{free}}(d_j)f_{d_j}$.
The same inequality holds over complex scalars. The unweighted
interpolation result applies because
$\ell(d)=m_{\mathrm{free}}(d)/\sqrt d$. This proves
$|\mathcal L_1(f)|^2\le kE_1(f)$ with arbitrary positive input poles.
The scalar bound is sharp. For $d_j=\varepsilon^j$, the basis
$\sqrt{d_j} f_{d_j}$ has weighted Gram tending to the identity
and readings tending to one. Each diagonal converges after scaling its
integration variable and the off-diagonals are bounded by their
unweighted correlations, which vanish.

In each physical row (946.34), scale $s$ and the input poles by the
actual eigenvalue $\lambda_\ell$ of $B$. The squared reading and energy
both scale by $\lambda_\ell^{-2}$. The unanchored estimate bounds the
actual row independently of its input poles. Summing proves the first
bound and $e\le2a$ proves the second. The tensor estimate follows from
the same normalized purification overlap as in (946.35).

For singular $B$ with finite loss, use
$B_\varepsilon=(1-\varepsilon)B+\varepsilon D$. Its true marginal
is $Q$. Lower semicontinuity bounds the limit inferior of
$D(A\Vert B_\varepsilon)$ below by $D(A\Vert B)$. From
$B_\varepsilon+\delta I\ge(1-\varepsilon)(B+\delta I)$ and
operator monotonicity of the logarithm, take $\delta\downarrow0$ on
the support of $A$ to obtain
$D(A\Vert B_\varepsilon)\le D(A\Vert B)-\log(1-\varepsilon)$.
The loss therefore converges, and square-root continuity passes the
bounds to $B$. $\square$

## 追加锚（本行以下为增补区）

## 949. Nontracial product sources and the sharp spectral-count coefficient

This section continues §§945, 946 and 948 at Theory source commit
`01fd7e78072581217084fc8e8f194e0451bec7eb`. All spaces are finite
dimensional, logarithms are natural, and the trace norm is the full trace
norm. The channel is the actual partial trace throughout.

**Theorem 949.1 (Actual finite-loss bound for any faithful environment).**
Let $P$ be a retained density, let $Q>0$ be a retained density with at most
$k$ distinct eigenvalues, and let $\tau>0$ be any environmental density.
For a joint density $B$ with $\operatorname{Tr}_E B=Q$, put
$$
\begin{gathered}
A=P\otimes\tau,\qquad D=Q\otimes\tau,\qquad X=B-D,\\
R=\sqrt B\,(Q^{-1/2}PQ^{-1/2}\otimes I_E)\sqrt B,\\
\Delta=D(A\Vert B)-D(P\Vert Q)<\infty,\qquad e=\|A-R\|_1,\\
M_0=\sqrt A,\qquad M_1=\sqrt B D^{-1/2}\sqrt A,\qquad
a^2=\|M_1-M_0\|_2^2.
\end{gathered}
\tag{949.1}
$$
Then, uniformly in all dimensions, multiplicities, spectral floors and
joint coherences,
$$
\boxed{a^2\le k\Delta,\qquad e^2\le4k\Delta.}
\tag{949.2}
$$
Singular $P$ and singular finite-loss $B$ are allowed. Zero loss implies
$R=A$. With $\gamma=\max\{0,1-k\Delta/2\}$, every common CPTP map
$\Lambda_N$ satisfies
$$
\|\Lambda_N(A^{\otimes N})-\Lambda_N(R^{\otimes N})\|_1
\le2\sqrt{1-\gamma^{2N}}
\le\min\{2,2\sqrt{Nk\Delta}\}\qquad(N\ge1).
\tag{949.3}
$$

*Proof.* First suppose $B>0$. Product logarithms give
$D(A\Vert D)=D(P\Vert Q)$, hence
$\Delta=\operatorname{Tr}A(\log D-\log B)$. Write
$G_D(s)=(s+D)^{-1}$ and $G_B(s)=(s+B)^{-1}$. In an eigenbasis
$\tau e_l=\tau_l e_l$, put $X_{ll}=(I\otimes\langle e_l|)X
(I\otimes|e_l\rangle)$. The linear resolvent trace cancels after
integration and summation: substituting $s=\tau_l u$ in each term gives
$$
\begin{aligned}
\int_0^\infty\operatorname{Tr}A G_D(s)XG_D(s)\,ds
&=\sum_l\int_0^\infty\tau_l\operatorname{Tr}
 P(s+\tau_l Q)^{-1}X_{ll}(s+\tau_l Q)^{-1}\,ds\\
&=\int_0^\infty\operatorname{Tr}
 P(u+Q)^{-1}\Bigl(\sum_lX_{ll}\Bigr)(u+Q)^{-1}\,du=0.
\end{aligned}
\tag{949.4}
$$
Here the source factor $\tau_l$, the Jacobian $\tau_l$, and the two
resolvent factors $\tau_l^{-1}$ cancel exactly, and
$\sum_lX_{ll}=\operatorname{Tr}_E X=0$. The original integrand need
not vanish pointwise. The exact second resolvent identity therefore gives
$$
\boxed{\displaystyle
\Delta=\int_0^\infty\operatorname{Tr}
A G_D(s)XG_B(s)XG_D(s)\,ds.}
\tag{949.5}
$$
This is the actual finite loss, with its actual $B$ resolvent, not a
Hessian or an optimized-source loss. At each fixed faithful tuple all
integrals converge; no uniform spectral floor is required.

Let $Q=\sum_{j=1}^q q_j\Pi_j$, $q\le k$, using the full retained
spectral projections. Independently diagonalize $Bv_r=\lambda_r v_r$
and write $P=\sum_\alpha p_\alpha|\psi_\alpha\rangle
\langle\psi_\alpha|$. For each $\alpha,l,r$ set
$d_{jl}=\tau_l q_j$ and
$z_j=\langle v_r,X((\Pi_j\psi_\alpha)\otimes e_l)\rangle$.
The mixed Sylvester identity
$\sqrt B(\sqrt B-\sqrt D)+(\sqrt B-\sqrt D)\sqrt D=X$
and (949.5) yield the exact coherent rows
$$
\begin{aligned}
a^2&=\sum_{\alpha,l,r}p_\alpha\tau_l
 \left|\sum_{j=1}^q
 \frac{z_j}{\sqrt{d_{jl}}(\sqrt{\lambda_r}+\sqrt{d_{jl}})}\right|^2,\\
\Delta&=\sum_{\alpha,l,r}p_\alpha\tau_l
 \int_0^\infty\frac1{s+\lambda_r}
 \left|\sum_{j=1}^q\frac{z_j}{s+d_{jl}}\right|^2\,ds.
\end{aligned}
\tag{949.6}
$$
Each source column has only $q$ input poles, even when $D$ has more
distinct eigenvalues. Each $z_j$ retains the entire retained multiplicity
and all coherence at that pole. Corollary 948.6's unanchored scalar
comparison states, for arbitrary positive $d_j,\lambda$ and complex $z_j$,
$$
\left|\sum_j\frac{z_j}{\sqrt{d_j}(\sqrt\lambda+\sqrt{d_j})}\right|^2
\le q\int_0^\infty\frac1{s+\lambda}
 \left|\sum_j\frac{z_j}{s+d_j}\right|^2\,ds.
\tag{949.7}
$$
Indeed $s=\lambda u$, $d_j=\lambda b_j$ makes both sides acquire
$\lambda^{-2}$ and reduces this to its $\lambda=1$ form. Summing gives
$a^2\le k\Delta$. No association of the output eigenvalue with an
input pole is needed.

The actual retained marginal gives $\operatorname{Tr}R=1$;
$D^{-1/2}AD^{-1/2}=Q^{-1/2}PQ^{-1/2}\otimes I_E$ gives
$M_0M_0^*=A$, $M_1M_1^*=R$, and
$\|M_0\|_2=\|M_1\|_2=1$. Thus Schatten Hölder gives $e\le2a$.
The factor order in (949.1) never commutes $P$ with $Q$.
The normalized purifications have overlap
$c=\operatorname{Tr}(M_0^*M_1)$ with
$\operatorname{Re}c=1-a^2/2$; their tensor overlap has modulus $|c|^N$.
The argument of (946.35) proves (949.3).

For singular finite-loss $B$, set $B_\delta=(1-\delta)B+\delta D$.
It preserves the retained marginal, and also the environmental marginal
when $\operatorname{Tr}_H B=\tau$. Lower semicontinuity and logarithmic
monotonicity give
$$
 D(A\Vert B)\le\liminf_{\delta\downarrow0}D(A\Vert B_\delta),\qquad
 D(A\Vert B_\delta)\le D(A\Vert B)-\log(1-\delta).
$$
For the second inequality, apply monotonicity first to
$B_\delta+uI\ge(1-\delta)(B+uI)$ and then let $u\downarrow0$
on the support of $A$. The losses converge. Square-root continuity
passes all bounds to $B$. $\square$

**Theorem 949.2 (Sharp small-relative-perturbation coefficients).**
In the class (949.1), let
$\eta=\|D^{-1/2}(B-D)D^{-1/2}\|_{\mathrm{op}}$ and take suprema over
all finite dimensions and retained multiplicities. For each $k\ge1$,
$$
\boxed{\begin{aligned}
\lim_{r\downarrow0}\sup_{0<\eta\le r,\ \Delta>0}\frac{a^2}{\Delta}&=k,\\
\lim_{r\downarrow0}\sup_{0<\eta\le r,\ \Delta>0}\frac{e^2}{\Delta}&=4k.
\end{aligned}}
\tag{949.8}
$$
These values persist when exactly $k$ retained eigenvalues, nontracial
$\tau$, faithful $P$, and both exact physical marginals
$\operatorname{Tr}_E B=Q$, $\operatorname{Tr}_H B=\tau$ are required
simultaneously.

*Proof.* Theorem 949.1 gives the upper bounds. For the lower bounds fix
$0<\rho,\varepsilon<1$ and an integer $M\ge1$. Take retained
orthonormal vectors $e_1,\ldots,e_k,\phi_1,\ldots,\phi_M$ and environment
basis $f_0,\ldots,f_M$. Define
$$
\begin{gathered}
x_j=\rho^{j-1},\quad Z=M+\sum_jx_j,\quad
Q=Z^{-1}\operatorname{diag}(x_1,\ldots,x_k,1,\ldots,1),\\
\psi=k^{-1/2}\sum_je_j,\quad P=|\psi\rangle\langle\psi|,\quad
c=(1-\varepsilon)/M,\quad
\tau=\operatorname{diag}(\varepsilon,c,\ldots,c),\\
\lambda=\varepsilon/Z,\quad d_j=cx_j/Z,\quad b_j=d_j/\lambda,
\quad h=\sum_j\sqrt{k b_j}\,e_j,\\
u_l=\psi\otimes f_l,\quad v_l=\phi_l\otimes f_0\quad(1\le l\le M),\\
V=\sum_{l=1}^M\bigl(|v_l\rangle\langle h\otimes f_l|
                       +|h\otimes f_l\rangle\langle v_l|\bigr),
\qquad B_t=D+tV.
\end{gathered}
\tag{949.9}
$$
Both partial traces of $V$ vanish: its environment endpoints are
orthogonal, and $\phi_l\perp h$. Thus $B_t$ has both exact marginals.
There are exactly $k$ retained levels, since the padding repeats $x_1=1$.
The relative perturbation is a sum of disjoint stars, each with $k$
entries $\sqrt{k}/\lambda$, so
$$
\|D^{-1/2}VD^{-1/2}\|_{\mathrm{op}}=k/\lambda,\qquad
\eta_t=k|t|/\lambda<1\ \Longrightarrow\ B_t>0.
\tag{949.10}
$$

All derivatives below are at $t=0$ with this finite positive tuple fixed.
The Sylvester derivative $S=(d/dt)\sqrt{B_t}|_0$ satisfies
$\sqrt D S+S\sqrt D=V$. Put
$$
\begin{aligned}
L&=\sum_j\frac{\sqrt{b_j}}{\sqrt{d_j}(\sqrt\lambda+\sqrt{d_j})}
 =\lambda^{-1}\sum_j\frac1{1+\sqrt{b_j}},\\
\mathcal E&=\int_0^\infty\frac1{s+\lambda}
                   \left|\sum_j\frac{\sqrt{b_j}}{s+d_j}\right|^2ds
 =\lambda^{-2}\int_0^\infty\frac1{1+u}
                   \left|\sum_j\frac{\sqrt{b_j}}{u+b_j}\right|^2du.
\end{aligned}
\tag{949.11}
$$
Directly $\dot M_1=\sum_{l=1}^M\sqrt c\,L
|v_l\rangle\langle u_l|$. The source column $\psi\otimes f_0$ contributes
zero, and reverse source rows contribute zero because the source has no
padding component. Formula (949.5) then gives every loss contribution:
$$
\frac{a_t^2}{t^2}\longrightarrow(1-\varepsilon)L^2,\qquad
\frac{\Delta_t}{t^2}\longrightarrow(1-\varepsilon)\mathcal E>0.
\tag{949.12}
$$
For the physical trace norm, the derivative is
$$
\dot R_0=cL\sum_{l=1}^M
 (|v_l\rangle\langle u_l|+|u_l\rangle\langle v_l|),\qquad
\|\dot R_0\|_1=2McL=2(1-\varepsilon)L.
\tag{949.13}
$$
The pairs $(u_l,v_l)$ are mutually orthogonal, so these are disjoint
two-dimensional blocks. Consequently, at the fixed tuple,
$$
\frac{a_t^2}{\Delta_t}\longrightarrow\frac{L^2}{\mathcal E},\qquad
\frac{e_t^2}{\Delta_t}\longrightarrow
                 4(1-\varepsilon)\frac{L^2}{\mathcal E}.
\tag{949.14}
$$
In particular the physical trace coefficient retains the factor
$1-\varepsilon$; it is not obtained by equating $e_t$ with $2a_t$.

Now choose $\varepsilon_n\downarrow0$, $\rho_n\downarrow0$ and integers
$M_n\to\infty$ with $M_n\varepsilon_n\to\infty$, for example $\varepsilon_n=1/n$, $\rho_n=n^{-2}$, and $M_n=n^3$ for $n\ge2$. Then every
$b_j=x_j(1-\varepsilon)/(M\varepsilon)$ tends to zero and adjacent
ratios tend to zero. For $g_j(u)=\sqrt{b_j}/(u+b_j)$, diagonal weighted
Grams tend to one by $u=b_jv$ and dominated convergence. Off-diagonal
weighted Grams are bounded by their unweighted correlations (948.19),
which tend to zero. Therefore
$$
\lambda^2\mathcal E\longrightarrow k,\qquad
\lambda L\longrightarrow k,\qquad
L^2/\mathcal E\longrightarrow k.
\tag{949.15}
$$
After fixing each tuple, choose $t_n>0$ sufficiently small to approximate
both directional quotients in (949.14), keep $\Delta_{t_n}>0$, and ensure
$k t_n/\lambda_n<1/n$. This gives actual finite witnesses with
$\eta_n\to0$. No Taylor estimate uniform in a collapsing spectrum is used.
The environment is nontracial for all sufficiently large $n$.
Finally, at each fixed positive-loss witness replace $P$ by
$(1-\alpha)P+\alpha I_H/(k+M)$ with sufficiently small $\alpha>0$.
Loss and return are linear in $P$, and the square root and both norms
are continuous. Choosing $\alpha_n\downarrow0$ after $t_n$ preserves both
limits and gives faithful $A=P\otimes\tau$ without changing $B,Q,\tau$
or either physical marginal. $\square$

**Scope and antecedents.** The construction includes $k=1$: there is
one retained level of multiplicity $M+1$, and the limits are $1$ and $4$.
For tracial environments the corresponding sharp values in Theorem 948.5
are $k-1/2$ and $4k-2$. The present sharpness is uniform over faithful
nontracial environments and arbitrary retained multiplicities; it is not
an assertion for each fixed nontracial $\tau$. Its retained rank is
$k+M\to\infty$, so it does not establish the same optimum at fixed
retained rank or with simple retained spectrum. In retained dimension
one the additional environmental marginal condition even forces $B=A$.
The tensor estimate (949.3) makes no tensor-sharpness assertion.

The upper proof extends the actual resolvent rows of §§945–946 using
Corollary 948.6; the separated-mode limit is (948.19). Independent Codex CLI and GPT Pro reviews checked the integrated marginal
cancellation and the physical weights and limiting order of the sharp witness. Earlier §944.4 requires
classical environment flags, §37 requires special spectral blocks, and
I §38.1 gives the stronger fidelity estimate for commuting $P,Q$
(including the $k=1$ upper bound). I §77 concerns Gibbs optimizers,
rather than the prescribed product source. At main trureturing commit
`5f4229ac90f7c78657b71c3ae0417752d52a0a4c`,
`PetzSupportedLinearRank.ordinary_petz_traceNorm_sq_le_four_linear_rank`
states the general supported bound
$4(\nu_+(P)+\nu_+(Q)-1)\Delta$, where $\nu_+$ counts distinct positive
levels. This already gives the trace upper bound $4k\Delta$ for pure $P$;
it does not supply (949.2) independently of $\nu_+(P)$ or the physical
sharpness in (949.8). No prior equivalent of the full statement was found
in the searched local Theory and main sources. This is a manuscript
proof, without a new Lean verification or an external novelty claim.

## 追加锚（本行以下为增补区）

## 950. A uniform directional amplitude gap at retained dimension two and the sharp rectangular Gram-to-trace factor

This supplement continues §§946–949 at Theory source commit
`74ce0542b5644cf5670c26d982d7bce27a9f8c1b`. All spaces are finite
dimensional, logarithms are natural, and every trace norm is the full trace
norm. The retained space in the physical results is genuinely
$H=\mathbb C^2$; real symmetric data are included. No extra retained
multiplicities or source-orthogonal padding directions are introduced.

There is an absolute, unevaluated constant $c_2<2$ such that the squared
ordinary-Petz amplitude derivative is at most $c_2$ times the actual
quadratic loss coefficient, uniformly over every faithful environmental
state and every environmental dimension. Hermiticity couples the two
actual directional rows and prevents saturation of the free two-pole
constant two. Independently, a rectangular Gram tangent has an exact
trace conversion factor given by two Ky Fan eigenvalue sums. Combining
the results gives the physical rectangular trace bound $4c_2\kappa$.
The constant $c_2$ is not identified as optimal or assigned the value
$3/2$; no equality $C(2)=6$ is established.

**Theorem 950.1 (Uniform directional gap, actual marginals, and zero loss).**
Let $P$ be any density on $H=\mathbb C^2$, let $Q>0$ be a density on
$H$, and let $\tau>0$ be any density on an arbitrary finite-dimensional
environment $E$. Let $V=V^*$ satisfy $\operatorname{Tr}_E V=0$, and put
$$
\begin{gathered}
A=P\otimes\tau,\qquad D=Q\otimes\tau,\qquad B_t=D+tV,\\
R_t=\sqrt{B_t}\,(Q^{-1/2}PQ^{-1/2}\otimes I_E)\sqrt{B_t},\\
\Delta_t=D(A\Vert B_t)-D(P\Vert Q)
        =\operatorname{Tr}A(\log D-\log B_t),\\
M_0=\sqrt A,\qquad M_t=\sqrt{B_t}D^{-1/2}\sqrt A,\qquad
 a_t^2=\|M_t-M_0\|_2^2,\qquad e_t=\|A-R_t\|_1.
\end{gathered}
\tag{950.1}
$$
Throughout, $t$ is real and sufficiently small that $B_t>0$; for example
$|t|\|D^{-1/2}VD^{-1/2}\|_{\mathrm{op}}<1$ suffices. Then $B_t$ is
a density with the exact retained marginal $Q$. If additionally
$\operatorname{Tr}_H V=0$, its environmental marginal is exactly $\tau$
for every such $t$. The conclusions hold throughout the larger class
with only the retained marginal prescribed, and hence with both exact
marginals prescribed simultaneously.

Let $S=S^*$ solve the Sylvester equation
$\sqrt D S+S\sqrt D=V$, and define
$$
\begin{aligned}
U&=S D^{-1/2}\sqrt A
  =S(Q^{-1/2}\sqrt P\otimes I_E),\qquad b=\|U\|_2^2,\\
\mathcal E&=\int_0^\infty
 \operatorname{Tr}A G_D(s)V G_D(s)V G_D(s)\,ds,\qquad
 G_D(s)=(s+D)^{-1},\\
L&=U\sqrt A+\sqrt A U^*.
\end{aligned}
\tag{950.2}
$$
There is an absolute $\varepsilon_0>0$, independent of $P,Q,\tau,V$
and $\dim E$, for which, with $c_2=2-\varepsilon_0$,
$$
\boxed{\quad b\le c_2\mathcal E,\qquad
             \|L\|_1^2\le4c_2\mathcal E<8\mathcal E
             \quad(\mathcal E>0).\quad}
\tag{950.3}
$$
At each fixed tuple,
$$
\begin{gathered}
\Delta_t=t^2\mathcal E+O(t^3),\qquad
 a_t^2=t^2b+O(t^3),\qquad R_t=A+tL+O(t^2),\\
\lim_{t\to0,\ t\ne0}\frac{a_t^2}{\Delta_t}
 =\frac b{\mathcal E}\le c_2,\qquad
\lim_{t\to0,\ t\ne0}\frac{e_t^2}{\Delta_t}
 =\frac{\|L\|_1^2}{\mathcal E}\le4c_2\quad(\mathcal E>0).
\end{gathered}
\tag{950.4}
$$
In this case $\Delta_t>0$ for all sufficiently small nonzero $t$.
Singular $P$, arbitrary retained/environmental coherences, and
noncommuting $P,Q$ are allowed.

The first derivative $\Delta'_0$ is zero for every admissible $V$;
it is $\mathcal E=\Delta''_0/2$ that controls these ratios. If
$\mathcal E=0$, then $\Delta_t=a_t=e_t=0$ for every $t$ on the line
for which $B_t>0$. No quotient $0/0$ is assigned a value. With both
marginals prescribed, $\mathcal E=0$ forces $V=0$ in retained dimension
two. Thus every nonzero direction in that subclass has positive
quadratic loss.

*Directional identities and exact zero coefficient.* The integrated
linear cancellation (949.4), with $X=tV$, uses
$\operatorname{Tr}_E V=0$ and is valid for arbitrary faithful $\tau$;
its integrand need not vanish pointwise. The exact identity (949.5) is
$$
\Delta_t=t^2\int_0^\infty
 \operatorname{Tr}A G_D(s)V G_{B_t}(s)V G_D(s)\,ds.
\tag{950.5}
$$
At a fixed faithful $D$, the integrals and matrix derivatives are
well defined. For $|t|\|D^{-1/2}VD^{-1/2}\|\le\theta<1$,
$G_{B_t}(s)\preceq(1-\theta)^{-1}G_D(s)$ for every $s\ge0$.
Dominated convergence gives the coefficient $\mathcal E$ in (950.2).
Analyticity at this fixed tuple gives the expansions in (950.4).
The Sylvester derivative gives $U=M'_0$ with the displayed factor
order; no commutation of $P,Q$ is used.

The nonnegative integrand for $\mathcal E$ is
$\|G_D(s)^{1/2}VG_D(s)\sqrt A\|_2^2$. If its integral vanishes,
continuity gives $VG_D(s)\sqrt A=0$ for every $s>0$. Substitution
in the exact identity (950.5) gives $\Delta_t=0$ along the whole
positive line. The finite-loss estimate $a_t^2\le2\Delta_t$ in
Theorem 949.1 then gives $M_t=M_0$ and $R_t=A$. In particular $U=L=0$.
This argument does not assume that a zero Hessian is generally enough
for exact recovery; it uses the specific positive resolvent identity.

For the additional claim under both marginals, the large-$s$ limit
also gives $V\sqrt A=0$. Faithfulness of $\tau$ implies that $V$
annihilates $\operatorname{supp}P\otimes E$. If $P$ has rank two,
then $V=0$. If $P$ has rank one, Hermiticity and $\dim H=2$ force
$V=P^\perp\otimes T$ for a Hermitian $T$; now
$\operatorname{Tr}_H V=T=0$. Without that second marginal a nonzero
zero-loss direction can exist, so strict positivity is not asserted in
the larger class. The amplitude gap is proved below.

**Lemma 950.2 (Uniform localization of a nearly extremal scalar row).**
For $p_1,p_2>0$ and $z=(z_1,z_2)\in\mathbb C^2$, set
$$
\begin{aligned}
E(p,z)&=\int_0^\infty\left|\sum_{j=1}^2\frac{z_j}{s+p_j}\right|^2
                            \frac{ds}{s+1},\\
B(p,z)&=\left|\sum_{j=1}^2
              \frac{z_j}{\sqrt{p_j}(1+\sqrt{p_j})}\right|^2,
\qquad u_j=z_j/\sqrt{p_j}.
\end{aligned}
\tag{950.6}
$$
For $E(p,z)>0$, $B(p,z)/E(p,z)\le2$. Along every sequence with
$B/E\to2$, after interchanging the two pole labels as necessary,
$$
p_1/p_2\to0,\qquad p_2\to0,\qquad
 \frac{|u_1|^2}{E(p,z)}\to\frac12,\qquad
 \frac{|u_2|^2}{E(p,z)}\to\frac12.
\tag{950.7}
$$
These assertions are uniform in the following precise sense: for every
$\theta>0$ there is $\delta_\theta>0$ such that $B/E>2-\delta_\theta$
forces $\max p_j<\theta$, $\min p_j/\max p_j<\theta$, and
$\big||u_j|^2/E-1/2\big|<\theta$ for both $j$. Equal physical poles
are grouped; no derivative direction is artificially added to an actual
row with equal eigenvalues.

*Proof by contradiction and exhaustive localization.* The free
multiplier comparison in Corollary 948.6 says that the weighted Gram of
$\sqrt{p_j}/(s+p_j)$ dominates
$$
D_v\begin{pmatrix}1&\rho\\\rho&1\end{pmatrix}D_v,
\quad v_j=(1+\sqrt{p_j})^{-1},\quad D_v=\operatorname{diag}(v_1,v_2),
\quad
\rho=\frac{\sqrt{p_1p_2}\log(p_2/p_1)}{p_2-p_1},
\tag{950.8}
$$
where $\rho=1$ at equality of the poles. The reading is $v_1u_1+v_2u_2$.
The exact unweighted two-pole calculation therefore yields
$$
\frac{B}{E}\le\frac{2}{1+\rho}.
\tag{950.9}
$$
Indeed the matrix in (950.8) is
$\frac{1+\rho}{2}(1,1)^T(1,1)+
 \frac{1-\rho}{2}(1,-1)^T(1,-1)$ before conjugation by $D_v$.
This proves (950.9), also for complex coefficients and the grouped
one-pole case. Since $\rho$ is positive and depends only on the pole
ratio, $B/E\to2$ requires $\min p_j/\max p_j\to0$.

Order the poles $p_1\le p_2$ and pass to a subsequence for the limit
of $p_2$ in $[0,\infty]$. If $p_2\to q\in(0,\infty)$, then
$p_1\to0$. The weighted Gram in the normalized basis
$\sqrt{p_1}f_{p_1},\sqrt{p_2}f_{p_2}$ tends to
$\operatorname{diag}(1,qh(q))$, and its reading tends to
$(1,(1+\sqrt q)^{-1})$. Here
$$
h(q)=\frac{\log q-1+1/q}{(q-1)^2},\quad h(1)=\frac12,
\qquad \ell(q)=\frac1{\sqrt q(1+\sqrt q)}.
$$
The limiting optimal quotient is $1+\ell(q)^2/h(q)<2$. Strictness
at each positive $q\ne1$ follows from the exact identity
$$
(q-1)^2\bigl[h(q)-\ell(q)^2\bigr]
 =\log q-2+\frac2{\sqrt q}
 =2(r-1-\log r)>0,\qquad r=q^{-1/2}\ne1.
\tag{950.10}
$$
At $q=1$, $h(1)=1/2$ and $\ell(1)^2=1/4$. Vanishing of the
small-to-finite cross Gram follows directly from (948.19).

If $p_2\to\infty$, enlarge the free two-pole span to the anchored
space $V(p_1,p_2)$ of Theorem 946.1, whose additional pole is one.
Theorem 946.2 bounds every such limiting dual norm: the limits are
$3/2$ if $p_1\to0$, at most $C_2^*(q)\le3/2$ if
$p_1\to q\in(0,\infty)$, and $1/2$ if $p_1\to\infty$.
These include arbitrary relative escape rates and finite confluent
strata. The smaller free span cannot have a larger norm. This also
contradicts $B/E\to2$. Thus $p_2\to0$ is necessary.

At separated small poles the normalized weighted Gram tends to $I_2$:
its diagonal entries are $p_jh(p_j)\to1$, and its off-diagonal is
bounded above by $\rho\to0$. The reading tends to $(1,1)$.
Normalize $E=1$. The vectors $u$ are bounded, $\|u\|^2\to1$, and
$|u_1+u_2|^2\to2$. Hence $|u_1-u_2|\to0$ and
$|u_1|^2,|u_2|^2\to1/2$, proving (950.7).

If any asserted uniform implication failed, one could choose rows
with $B/E>2-1/n$ violating that fixed implication. The preceding
subsequence analysis contradicts such a sequence. This supplies a
single window $\delta_\theta$ for all pole sizes and coefficients,
rather than using pointwise one-pole strictness as a uniform bound.
$\square$

**Lemma 950.3 (Both actual physical rows and their reverse escape cost).**
Choose eigenvectors $Qe_j=q_je_j$, $j=1,2$, and
$\tau f_l=\tau_l f_l$, retaining every environmental multiplicity.
Write $P=\sum_\alpha p_\alpha|\psi_\alpha\rangle\langle\psi_\alpha|$
and $\psi_{\alpha j}=\langle e_j,\psi_\alpha\rangle$.
Only indices with $p_\alpha>0$ need be retained. In the product
basis $e_j\otimes f_l$, write $V_{ar;jl}$ for the corresponding
matrix entry and put
$$
i=(\alpha,l,r,a),\quad
 d_{jl}=q_j\tau_l,\quad \lambda=q_a\tau_r,\quad
 z_j=V_{ar;jl}\psi_{\alpha j}.
$$
The exact contributions to the directional coefficients in (950.2) are
$$
\begin{aligned}
\mathcal E_i&=p_\alpha\tau_l\int_0^\infty
 \left|\sum_{j=1}^2\frac{z_j}{s+d_{jl}}\right|^2
                                      \frac{ds}{s+q_a\tau_r},\\
b_i&=p_\alpha\tau_l\left|\sum_{j=1}^2
 \frac{z_j}{\sqrt{d_{jl}}(\sqrt{q_a\tau_r}+\sqrt{d_{jl}})}\right|^2,
\qquad \mathcal E=\sum_i\mathcal E_i,\quad b=\sum_i b_i.
\end{aligned}
\tag{950.11}
$$
They follow by expanding the integral defining $\mathcal E$ and the
Sylvester derivative in the product eigenbasis of $D$. Equivalently,
first take $t\to0$ in (950.5), and then expand at $D$. No eigenbasis
of $B_t$, continuous or otherwise, is involved. There is no factor
$\tau_l$ in $z_j$; that source factor is already outside both rows.

Let $b$ in the following row formulas denote the retained index other
than $a$ (not the scalar amplitude coefficient in (950.2)), and set
$$
y=\tau_l/\tau_r,\qquad x=q_b/q_a,\qquad
\widetilde z_j=V_{al;jr}\psi_{\alpha j},\qquad
\iota(i)=(\alpha,r,l,a).
$$
After rescaling the physical integration variable by $\lambda$, BOTH
forward and reverse rows are exactly
$$
\begin{aligned}
\mathcal E_i
 &=\frac{p_\alpha\tau_l}{\lambda^2}
   \int_0^\infty\left|\frac{z_a}{s+y}+\frac{z_b}{s+xy}\right|^2
                                              \frac{ds}{s+1},\\
b_i
 &=\frac{p_\alpha\tau_l}{\lambda^2}
   \left|\frac{z_a}{\sqrt y(1+\sqrt y)}
        +\frac{z_b}{\sqrt{xy}(1+\sqrt{xy})}\right|^2,\\
\mathcal E_{\iota(i)}
 &=\frac{p_\alpha\tau_r}{\lambda^2}
   \int_0^\infty\left|\frac{\widetilde z_a}{s+1}
                     +\frac{\widetilde z_b}{s+x}\right|^2
                                              \frac{ds}{s+y},\\
b_{\iota(i)}
 &=\frac{p_\alpha\tau_r}{\lambda^2}
   \left|\frac{\widetilde z_a}{1+\sqrt y}
       +\frac{\widetilde z_b}{\sqrt x(\sqrt y+\sqrt x)}\right|^2.
\end{aligned}
\tag{950.12}
$$
In particular, the reverse output eigenvalue is $q_a\tau_l=\lambda y$,
and its two input poles are $q_a\tau_r=\lambda$ and
$q_b\tau_r=\lambda x$. The Jacobian in the reverse measure cancels:
$d(\lambda s)/(\lambda s+\lambda y)=ds/(s+y)$; the squared
resolvent sum supplies precisely $\lambda^{-2}$.

Hermiticity gives
$\widetilde z_a=\overline{V_{ar;al}}\psi_{\alpha a}$, so
$|\widetilde z_a|=|z_a|$, even for complex source coordinates.
If that coordinate vanishes both entries vanish. When it is nonzero,
the remaining reverse coefficient is exactly the single scalar
$w=\widetilde z_b/\widetilde z_a$. Minimizing over all complex $w$
only enlarges the physical choices and gives the rigorous lower bound
$$
\begin{gathered}
\mathcal E_{\iota(i)}\ge
 \frac{p_\alpha\tau_r|z_a|^2}{\lambda^2}I(y,x),\\
I(y,x)=\inf_{w\in\mathbb C}\int_0^\infty
 \left|\frac1{1+s}+\frac{w}{x+s}\right|^2\frac{ds}{s+y}.
\end{gathered}
\tag{950.13}
$$
The reverse coefficient need not be independently realizable for every
$w$; an infimum over the larger set is a valid lower bound. There are
no additional source poles in dimension two.

Both reverse regimes satisfy
$$
 I(y,x)\longrightarrow\infty
 \quad\text{if }y\to0\text{ and either }x\to0\text{ or }x\to\infty.
\tag{950.14}
$$
For $x\to0$, put $u=\max(x,y)<1/4$ and restrict the Gram integral
to $J=[u,1/2]$. Its entries for $(1+s)^{-1},(x+s)^{-1}$ satisfy
$$
G_{11}^J\ge\frac29\log\frac1{2u},\qquad
 |G_{12}^J|\le\frac1u,\qquad G_{22}^J\ge\frac1{27u^2}.
$$
The last estimate uses $[u,2u]\subset J$. Schur minimization, valid
also over complex $w$, gives
$$
 I(y,x)\ge G_{11}^J-\frac{|G_{12}^J|^2}{G_{22}^J}
          \ge\frac29\log\frac1{2u}-27\longrightarrow\infty.
\tag{950.15}
$$
This is uniform in $x/y$, which is unrestricted.

For $x\to\infty$, write $w'=w/x$, so the second summand is
$w'/(1+s/x)$. If $|w'|\le1/2$, on $[y,1/4]$ the absolute value
of the sum is at least $4/5-1/2=3/10$. If $|w'|>1/2$, on
$[8,x]$ it is at least $1/4-1/9=5/36$. Thus, for
$y<1/4$ and $x>8$,
$$
 I(y,x)\ge\min\left\{
 \frac9{100}\log\frac{1/4+y}{2y},\quad
 \frac{25}{1296}\log\frac{x+y}{8+y}\right\}\longrightarrow\infty.
\tag{950.16}
$$
These two alternatives use the same rescaled variable $w'$, including
in the small-coefficient case. They are uniform over the optimizing
complex coefficient and all relative escape rates.

The map $\iota$ is an involution on the full finite row-label set;
in particular it is injective. The source label $\alpha$ and its weight
$p_\alpha$ are identical in the two rows. Degeneracies cause no problem:
choose a product eigenbasis of $D$ once, retaining each label. Fixed
points $l=r$ are also included, but cannot be nearly extremal, since
their same-level normalized input pole equals one. This proves the
actual reverse-row identification, including the weights and integration
measure required to connect the scalar obstruction with physical loss.
$\square$

*Completion of the proof of Theorem 950.1: a uniform epsilon window.*
Every row in (950.11) obeys $b_i\le2\mathcal E_i$ by (949.7).
Rows with $\mathcal E_i=0$ have $b_i=0$ and may be omitted.
We claim that there is an absolute $\delta\in(0,1]$ such that
$$
 b_i>(2-\delta)\mathcal E_i
 \quad\Longrightarrow\quad
 \mathcal E_{\iota(i)}\ge2\mathcal E_i.
\tag{950.17}
$$
If no such window existed, choose a sequence of physical rows with
$b_i/\mathcal E_i\to2$ and
$\mathcal E_{\iota(i)}<2\mathcal E_i$. For their forward normalized
scalar row in (950.12), the two poles are $y,xy$. Lemma 950.2 forces
both to zero, their ratio to separate, and
$$
 \frac{|z_a|^2}{y\,E((y,xy),z)}\longrightarrow\frac12.
$$
In particular $z_a\ne0$ eventually. Along a subsequence,
$x\to0$ or $x\to\infty$. Dividing (950.13) by the exact forward
energy gives
$$
\frac{\mathcal E_{\iota(i)}}{\mathcal E_i}
 \ge\frac{|z_a|^2}{y\,E((y,xy),z)}I(y,x)
 \longrightarrow\infty,
\tag{950.18}
$$
a contradiction in either reverse regime. The environmental prefactor
cancels exactly because $\tau_l/y=\tau_r$; the source weight cancels
as well. The window in (950.17) is therefore independent of every
physical dimension, spectral floor and source weight.

For completeness, a contradiction proof at the level of the total
quotient now requires no compactness of physical matrices. If total
quotients approached two, rescale $V$ to normalize each total
$\mathcal E=1$. For the fixed window $\delta$, the loss mass outside
$\mathcal N=\{i:b_i>(2-\delta)\mathcal E_i\}$ would tend to zero.
But injectivity of $\iota$ and (950.17) give
$$
 2\sum_{i\in\mathcal N}\mathcal E_i
 \le\sum_{i\in\mathcal N}\mathcal E_{\iota(i)}
 \le\mathcal E,
$$
so that at least half the loss mass lies outside $\mathcal N$, a
contradiction. Quantitatively the same argument gives
$$
\begin{aligned}
b&\le2\sum_{\mathcal N}\mathcal E_i
 +(2-\delta)\left(\mathcal E-\sum_{\mathcal N}\mathcal E_i\right)\\
 &\le(2-\delta/2)\mathcal E.
\end{aligned}
\tag{950.19}
$$
Take $\varepsilon_0=\delta/2$ and $c_2=2-\delta/2$. If $Q$ is scalar,
every actual row has only one pole and already satisfies
$b_i\le\mathcal E_i$; this case is included. Finally
$\|L\|_1\le2\|U\|_2\|\sqrt A\|_2=2\sqrt b$ by Schatten Hölder.
This proves (950.3)–(950.4). $\square$

**Corollary 950.4 (Fidelity and common processing, with the same physical scope).**
Use root fidelity
$F_{\mathrm r}(C,D)=\|\sqrt C\sqrt D\|_1$ and squared fidelity
$F(C,D)=F_{\mathrm r}(C,D)^2$. The actual retained marginal gives
$M_tM_t^*=R_t$ and $\|M_0\|_2=\|M_t\|_2=1$. Hence their normalized
purifications have overlap
$\zeta_t=\operatorname{Tr}(M_0^*M_t)$ and
$$
 \operatorname{Re}\zeta_t=1-a_t^2/2,\qquad
 F_{\mathrm r}(A,R_t)\ge|\zeta_t|\ge\max\{0,1-a_t^2/2\}.
\tag{950.20}
$$
If $\mathcal E>0$, it follows that
$$
 \limsup_{t\to0}\frac{1-F_{\mathrm r}(A,R_t)}{\Delta_t}
 \le\frac{c_2}{2},\qquad
 \limsup_{t\to0}\frac{1-F(A,R_t)}{\Delta_t}\le c_2.
\tag{950.21}
$$
More explicitly, for every $\sigma>0$ and each fixed faithful tuple
there is $t_0>0$ such that $0<|t|<t_0$ implies
$a_t^2\le(c_2+\sigma)\Delta_t$. With
$\gamma_t=\max\{0,1-(c_2+\sigma)\Delta_t/2\}$, for every
integer $N\ge1$ and every common CPTP map $\Lambda_N$,
$$
\begin{aligned}
\|\Lambda_N(A^{\otimes N})-\Lambda_N(R_t^{\otimes N})\|_1
 &\le2\sqrt{1-\gamma_t^{2N}}\\
 &\le\min\{2,2\sqrt{N(c_2+\sigma)\Delta_t}\}.
\end{aligned}
\tag{950.22}
$$
The purification argument uses $|\zeta_t|^N$, not
$\operatorname{Re}(\zeta_t^N)$. If $\mathcal E=0$, both fidelities
are exactly one and all these distances vanish. Neither faithfulness
of $P$ nor the optional second marginal changes the conclusions.

*Proof.* Equation (950.20) follows from normalized Gram factors and
Uhlmann's variational formula. For small $t$, it gives
$1-F_{\mathrm r}\le a_t^2/2$ and
$1-F\le a_t^2-a_t^4/4\le a_t^2$. Use (950.4), then compare the
normalized tensor purifications and apply partial trace and the common
CPTP map. The elementary power bound gives the second line of (950.22).
$\square$

**Theorem 950.5 (Exact abstract rectangular Gram-to-trace constant).**
For positive semidefinite matrices $C_F,C_G$ on spaces of dimensions
$h,g$, let $r=\min(h,g)$ and let $\mathrm{KF}_r(C)$ be the sum of its
largest $r$ eigenvalues, appending zeros if necessary. Define
$$
 \kappa=\mathrm{KF}_r(C_F)+\mathrm{KF}_r(C_G).
$$
For arbitrary $U_0:G\to F$ and $U_1:F\to G$,
$$
\boxed{\quad
 \|U_0\sqrt{C_G}+\sqrt{C_F}U_1^*\|_1^2
 \le\kappa\bigl(\|U_0\|_2^2+\|U_1\|_2^2\bigr).
 \quad}
\tag{950.23}
$$
The coefficient $\kappa$ is exact and sharp for this abstract linear
map, including singular $C_F,C_G$.

*Proof.* Trace duality tests the left-hand matrix against contractions
$T:G\to F$. Cauchy–Schwarz on the direct sum of the two
Hilbert–Schmidt spaces bounds the squared absolute pairing by
$$
 (\|U_0\|_2^2+\|U_1\|_2^2)
 \left(\|T\sqrt{C_G}\|_2^2+\|T^*\sqrt{C_F}\|_2^2\right).
$$
The second factor is
$\operatorname{Tr}C_G T^*T+\operatorname{Tr}C_F TT^*\le\kappa$:
both positive contractions have rank at most $r$. Supremizing proves
the bound. To prove sharpness, choose $T$ to map the top-$r$
eigenvectors of $C_G$ isometrically onto the top-$r$ eigenvectors of
$C_F$, and vanish on the complementary input subspace. Set
$U_0=T\sqrt{C_G}$ and $U_1=T^*\sqrt{C_F}$. Their total squared
Hilbert–Schmidt norm is $\kappa$, and the trace pairing of their
output with $T$ equals $\kappa$. The upper bound already proved
forces its trace norm to equal $\kappa$. If $\kappa=0$, the map is
zero and the assertion is immediate. $\square$

**Corollary 950.6 (Improved physical rectangular trace bound with both marginals).**
Let $E=F\oplus G$ be an orthogonal $\tau$-reducing splitting,
$\dim F=m\ge1$, $\dim G=n\ge1$, and write $\tau_F,\tau_G$ for the
positive, unnormalized compressions. Take the full physical rectangle
$$
 V=\begin{pmatrix}0&W\\W^*&0\end{pmatrix},\qquad
 W:H\otimes G\longrightarrow H\otimes F,\qquad
 \operatorname{Tr}_H W=0.
\tag{950.24}
$$
In any retained basis the last condition is exactly
$W=\left(\begin{smallmatrix}X&Y\\Z&-X\end{smallmatrix}\right)$,
with arbitrary $X,Y,Z:G\to F$. In particular it allows retained
diagonal blocks and all their coherences. Environmental off-diagonal
placement gives $\operatorname{Tr}_E V=0$, and retained tracelessness
gives $\operatorname{Tr}_H V=0$. Thus $B_t$ has both exact marginals
$Q,\tau$. Put
$$
\begin{gathered}
 A_F=P\otimes\tau_F,\qquad A_G=P\otimes\tau_G,\qquad
 r=2\min(m,n),\\
 \kappa(P,\tau;F,G)=\mathrm{KF}_r(A_F)+\mathrm{KF}_r(A_G)\le1.
\end{gathered}
\tag{950.25}
$$
For every nonzero $W$, $\mathcal E>0$, and
$$
\boxed{\quad
 \lim_{t\to0,\ t\ne0}\frac{e_t^2}{\Delta_t}
 \le4\kappa\frac b{\mathcal E}
 \le4c_2\kappa=(8-4\varepsilon_0)\kappa.
 \quad}
\tag{950.26}
$$
The constant $4\kappa$ converting the squared abstract Gram tangent
norm to the squared full trace norm is sharp. Equality for unrestricted
abstract tangents is not a claim of physical attainability by a
Sylvester derivative generated by a retained-traceless $W$.

*Proof.* The derivative $S$, and hence $U$, have only the two
environmental off-diagonal blocks. Write $U_{FG}=U_0$,
$U_{GF}=U_1$. Then
$$
 b=\|U_0\|_2^2+\|U_1\|_2^2,\qquad
 L_{FG}=U_0\sqrt{A_G}+\sqrt{A_F}U_1^*,\qquad
 \|L\|_1=2\|L_{FG}\|_1.
$$
Theorem 950.5 gives $\|L\|_1^2\le4\kappa b$, and Theorem 950.1
gives (950.26). Positivity of $\mathcal E$ for nonzero $W$ follows
from the both-marginal zero-coefficient assertion. $\square$

The improved sufficient directional threshold for a trace coefficient
at most six is $\kappa\le3/(2c_2)$, which is strictly greater than
$3/4$. In particular $\kappa\le3/4$ now gives the strict directional
bound $4c_2\kappa\le3c_2<6$. Whenever $4c_2\kappa<6$, every fixed
nonzero physical rectangle has $e_t^2/\Delta_t<6$ for all sufficiently
small nonzero $t$. This last neighborhood can depend on the tuple.

The capacity also has a source-uniform expression. If $m\le n$,
$$
 \sup_P\kappa(P,\tau;F,G)
 =\operatorname{Tr}\tau_F+\mathrm{KF}_{2m}(\tau_G).
\tag{950.27}
$$
Indeed $\mathrm{KF}_{2m}(A_F)=\operatorname{Tr}\tau_F$, while the
other Ky Fan sum is convex in $P$ and, at each pure $P$, equals
$\mathrm{KF}_{2m}(\tau_G)$. A pure-state decomposition proves the
upper bound and a pure state attains it. Interchange $F,G$ when
$n\le m$. For example, if
$\tau_F=(\epsilon/m)I_m$ and
$\tau_G=((1-\epsilon)/n)I_n$ with $n\ge2m$, then
$$
 \kappa(P)=\epsilon+\frac{2m}{n}(1-\epsilon)\lambda_{\max}(P)
 \le\epsilon+\frac{2m}{n}(1-\epsilon).
\tag{950.28}
$$
For $m=1,n=M$, (950.26) is at most
$4c_2[\epsilon+2(1-\epsilon)/M]$, tending to zero as
$\epsilon\downarrow0$ and $M\to\infty$, uniformly over $P$ and all
coherent retained-traceless rectangles. This explains a concrete
fixed-qubit obstruction to importing the many-padding-direction
mechanism of (949.9); it is not a conclusion about every qubit family.

**Provenance.** The scalar localization uses Corollary 948.6, the
normalized correlation (948.19), and the large-pole limits of Theorem
946.2. Independent Codex CLI and GPT Pro reviews checked the reverse
integral estimates. The exact product-basis pairing is given in
(950.11)–(950.18). The independent CLI proof also supplies the
rectangular trace estimate.

The new uniform statement is about directional coefficients:
$\sup b/\mathcal E\le c_2<2$ over genuine retained qubits. Each
Taylor expansion and the small-$t$ consequences are at a fixed faithful
tuple. A common finite-$t$ radius over collapsing spectra, an improved
uniform finite-relative-perturbation theorem for varying tuples, and
sharpness of the physical qubit constant are not proved here. The
finite-loss bounds of Theorem 949.1, including singular finite-loss
$B$ and exact recovery at zero actual loss, remain available with
coefficients two and eight. The sharpness in Theorem 949.2 allows
retained dimension $k+M\to\infty$ and therefore is consistent with
this gap. The fidelity and tensor conclusions above concern the
actual ordinary return and common processing, with no tensor-sharpness
claim. These are manuscript proofs, without a Lean verification,
freezing, official acceptance, or an external priority claim.

## 追加锚（本行以下为增补区）

## 951. Exact paired rows and the sharp directional coefficient six for retained qubits

This supplement continues §950 at Theory source commit
`69eacc033862f38d3803d6489944bf867ee127d6`. All spaces are finite
dimensional, logarithms are natural, and the trace norm is the full trace
norm. The retained space is $H=\mathbb C^2$. The pairing below evaluates
§950's directional amplitude gap: its optimal universal coefficient is
$3/2$, and the optimal physical directional trace coefficient is six
when the actual retained marginal is prescribed. Sharpness with the
additional environmental marginal prescribed is not established here.

**Lemma 951.1 (Exact Gram identity and paired scalar bound).** In
$\mathcal H=L^2([0,\infty),ds/(1+s))$, put $h_v(s)=v/(s+v)$ and
$$
\begin{gathered}
G(p,q)=\int_0^\infty\frac{ds}{(1+s)(s+p)(s+q)},\qquad
G_0(p,q)=\int_0^\infty\frac{ds}{(s+p)(s+q)},\\
\gamma(x)=\frac{\sqrt x\log x}{x-1},\qquad\gamma(1)=1.
\end{gathered}
$$
For $p,q>0$,
$$
(1+\sqrt p)(1+\sqrt q)G(p,q)
 =G_0(p,q)+2G(\sqrt p,\sqrt q).
\tag{951.1}
$$
Consequently the resolvent row with reading coordinates $a,b$, namely
$z_1=a\sqrt p(1+\sqrt p)$ and $z_2=b\sqrt q(1+\sqrt q)$, has energy
$$
\begin{aligned}
\int_0^\infty\left|\frac{z_1}{s+p}+\frac{z_2}{s+q}\right|^2
 \frac{ds}{1+s}
 &=\mathfrak T_{\gamma(q/p)}(a,b;p,q),\\
\mathfrak T_\theta(a,b;p,q)
 &:=|a|^2+|b|^2+2\theta\operatorname{Re}(\bar a b)
       +2\|a h_{\sqrt p}+b h_{\sqrt q}\|_{\mathcal H}^2.
\end{aligned}
\tag{951.2}
$$
Take two rows with poles $(p,xp)$ and $(p^{-1},xp^{-1})$ and
coordinates $(a,b)$ and $(a',c)$, where $|a|=|a'|$. If $N$ is the sum
of their squared readings and $T$ the sum of their energies, then
$$
\boxed{\quad N\le\frac{3}{2+\gamma(x)}T\le\frac32T.\quad}
\tag{951.3}
$$
The universal paired constant $3/2$ is sharp; optimality of the displayed
refinement for each fixed $x$ is not asserted.

*Proof.* Partial fractions give, with continuous values at coincidences,
$$
F(u)=\frac{\log u}{u-1},\quad F(1)=1,\qquad
G(p,q)=\frac{F(p)-F(q)}{q-p},\qquad
G_0(p,q)=\frac{\log(q/p)}{q-p}.
$$
To check the square-root arguments in (951.1), set $u=\sqrt p$,
$v=\sqrt q$. Direct substitution of this explicit $F$ gives
$$
(1+u)(1+v)[F(u^2)-F(v^2)]-2\log(v/u)
 =2(u+v)[F(u)-F(v)].
$$
Division by $v^2-u^2$ proves (951.1). Continuity includes $p=q$,
$p=1$ and $q=1$. Multiplying its entries by $\sqrt{pq}$ gives
(951.2), since $\sqrt{pq}G_0(p,q)=\gamma(q/p)$ and
$\sqrt{pq}G(\sqrt p,\sqrt q)=\langle h_{\sqrt p},h_{\sqrt q}\rangle$.
In particular the unweighted diagonal entry is one.

If $a=a'=0$, (951.2) gives $T\ge N$. Otherwise rotate the rows
independently and divide by the common magnitude, obtaining coordinates
$(1,b)$ and $(1,c)$. Interchange the rows so that their first poles are
$p\ge1$ and $p^{-1}$. First replace the cross coefficient in (951.2)
by the auxiliary value zero, keeping all functions fixed. To show
$3T_0-2N\ge0$, the contribution of the first row is
$$
J_p(b)=1+|b|^2-4\operatorname{Re}b
              +6\|h_{\sqrt p}+b h_{\sqrt{xp}}\|_{\mathcal H}^2.
$$
Writing $b=u+iv$ adds exactly
$v^2(1+6\|h_{\sqrt{xp}}\|_{\mathcal H}^2)\ge0$ to $J_p(u)$;
the same holds for $c$. It therefore suffices to treat real $b,c$.

If $b,c\ge0$, cross terms in both squared norms are nonnegative, and
$$
\begin{gathered}
m(p):=1+2\|h_{\sqrt p}\|_{\mathcal H}^2
 =\frac{p\log p-p+1}{(\sqrt p-1)^2},\quad m(1)=2,\\
m(p)+m(p^{-1})
 =\frac{(1+\sqrt p)\log p}{\sqrt p-1}\ge4.
\end{gathered}
$$
The last inequality follows from
$\log u\ge2(u-1)/(u+1)$ for $u\ge1$, with its limiting value at one.
Thus $T_0\ge4+b^2+c^2$, and
$3T_0-2N\ge(b-2)^2+(c-2)^2$.

If $b\ge0$ and $c<0$, then $h_{\sqrt p}\ge h_1$ pointwise and
$\|h_1\|_{\mathcal H}^2=1/2$. Hence
$J_p(b)\ge(b-2)^2$, while
$J_{p^{-1}}(c)\ge1+c^2-4c>0$.

Finally let $b=-d<0$, allowing either sign of $c$. Set
$g(s)=2/[3(1+s)^2]$. In $\mathcal H$,
$$
\langle h_{\sqrt p},g\rangle\ge2/9,\qquad
\langle h_{\sqrt{xp}},g\rangle\le1/3,\qquad \|g\|^2=1/9.
$$
The inequality $\|f\|^2\ge2\operatorname{Re}\langle f,g\rangle-\|g\|^2$
gives $\|h_{\sqrt p}-d h_{\sqrt{xp}}\|^2\ge1/3-2d/3$.
Therefore $J_p(-d)\ge3+d^2$, whereas
$J_{p^{-1}}(c)\ge(c-2)^2-3$. Their sum is nonnegative.
These cases exhaust all real signs, proving $T_0\ge2N/3$.

Here $0<\gamma(x)\le1$: writing $x=e^{2u}$ gives
$\gamma(x)=u/\sinh u$, with value one at zero. At auxiliary coefficient
one, (951.2) gives $T_1\ge N$. Affinity in that coefficient now yields
$$
T=(1-\gamma)T_0+\gamma T_1\ge\frac{2+\gamma}{3}N.
$$
At $p=1$, $x\downarrow0$, and coordinates $(1,2)$ in both rows,
each reading is nine and each energy tends to six, proving universal
sharpness. No inverse Gram matrix or extra confluent direction is used.
$\square$

**Theorem 951.2 (Sharp physical directional coefficients).** Use exactly
the setting and notation (950.1)–(950.2): $P$ is any retained density,
$Q>0$ and $\tau>0$ are densities, $V=V^*$ satisfies
$\operatorname{Tr}_E V=0$, $A=P\otimes\tau$, $D=Q\otimes\tau$,
$B_t=D+tV$, and $R_t$ is its actual ordinary Petz return. Write
$$
\gamma_Q=\gamma(q_2/q_1),\qquad \beta_Q=\frac3{2+\gamma_Q},
$$
where $q_1,q_2>0$ are the two eigenvalues of $Q$, counted with
multiplicity. With $U=M'_0$, $b=\|U\|_2^2$,
$L=U\sqrt A+\sqrt A U^*$, and the actual quadratic loss coefficient
$\mathcal E$ of (950.2),
$$
\boxed{\quad b\le\beta_Q\mathcal E,\qquad
 \|L\|_1^2\le4\beta_Q\mathcal E
       =\frac{12}{2+\gamma_Q}\mathcal E\le6\mathcal E.\quad}
\tag{951.4}
$$
These bounds are uniform over environmental dimension, faithful $\tau$,
all $P$, and all such directions. At each fixed tuple with
$\mathcal E>0$, (950.4) gives
$$
\lim_{t\to0}\frac{a_t^2}{\Delta_t}=\frac b{\mathcal E}\le\beta_Q,
\qquad
\lim_{t\to0}\frac{e_t^2}{\Delta_t}
 =\frac{\|L\|_1^2}{\mathcal E}\le4\beta_Q<6.
\tag{951.5}
$$
Over this class of fixed tuples and nonzero-loss directions, the exact
suprema are
$$
\boxed{\quad\sup\frac b{\mathcal E}=\frac32,\qquad
                  \sup\frac{\|L\|_1^2}{\mathcal E}=6.\quad}
\tag{951.6}
$$
Both suprema persist if $P$ must be faithful. The upper bounds also
hold with both physical marginals prescribed; (951.6) asserts sharpness
in the larger class with the retained marginal prescribed.

*Proof of the upper bounds.* Diagonalize $Q,\tau$ in product bases and
write $P=\sum_\alpha p_\alpha|\psi_\alpha\rangle\langle\psi_\alpha|$.
For the actual row $i=(\alpha,l,r,a)$ of (950.11), set
$$
\lambda=q_a\tau_r,\quad y=\tau_l/\tau_r,\quad x=q_{a'}/q_a,\quad
z_j=V_{ar;jl}\psi_{\alpha j},\quad
c_j^i=\frac{\sqrt{p_\alpha\tau_l}\,z_j}
 {\lambda\sqrt{\rho_j}(1+\sqrt{\rho_j})},\quad
\rho_j=q_j\tau_l/\lambda.
$$
Here $a'$ is the other retained index; zero source weights are omitted.
Rescaling the physical integration variable by $\lambda$ identifies
$b_i=|c_a^i+c_{a'}^i|^2$ and
$\mathcal E_i=\mathfrak T_{\gamma(x)}(c_a^i,c_{a'}^i;y,xy)$.
The involution $\iota(i)=(\alpha,r,l,a)$ has output scale
$\lambda y$ and normalized poles $(y^{-1},xy^{-1})$. Importantly,
Hermiticity gives the common *weighted reading* magnitude
$$
|c_a^i|=|c_a^{\iota(i)}|
 =\frac{\sqrt{p_\alpha\tau_r}\,
              |V_{ar;al}\psi_{\alpha a}|}
        {\lambda(1+\sqrt y)}.
\tag{951.7}
$$
This includes the reverse output scale; equality of the raw matrix
magnitudes alone would not suffice. Both rows have the same
$\gamma(x)=\gamma_Q$, since $\gamma(x^{-1})=\gamma(x)$.
Lemma 951.1 gives
$b_i+b_{\iota(i)}\le\beta_Q(\mathcal E_i+\mathcal E_{\iota(i)})$.
Sum over every label $i$ and divide by two. This counts fixed points
$l=r$ correctly as well. Repeated environmental eigenvalues retain
their labels; coincident retained poles are combined by continuity,
without introducing derivative poles. If $Q$ is scalar then
$\gamma_Q=1$ and the same argument gives $b\le\mathcal E$.
Finally Schatten Hölder and $\|\sqrt A\|_2=1$ give
$\|L\|_1\le2\sqrt b$. The directional expansions and integrated
linear cancellation are (950.4)–(950.5), using the actual retained
marginal and the factor order in (950.2). The lower bounds are proved
next. $\square$

**Proposition 951.3 (Actual trace sharpness, in the correct marginal class).**
Use Proposition 944.6's two-qubit family, with
$$
\begin{gathered}
Q_\delta=\operatorname{diag}(\delta,1)/(1+\delta),\quad
\psi=(1,1)^T/\sqrt2,\quad P=|\psi\rangle\langle\psi|,\quad
\tau=I_2/2,\\
W_0=\begin{pmatrix}0&1\\1&1\end{pmatrix},\quad X=\sigma_x,\quad
V_\delta=\tfrac12(Q_\delta^{1/2}W_0Q_\delta^{1/2})\otimes X,\quad
B_{t,\delta}=Q_\delta\otimes\tau+tV_\delta.
\end{gathered}
$$
For fixed $0<\delta<1$ and sufficiently small $t$, these are faithful
joint references with actual retained marginal $Q_\delta$, and
$\eta=|t|(1+\sqrt5)/2$. The directional formulas (944.25)–(944.27)
read
$$
\begin{gathered}
h_\delta=\frac1{\sqrt2}
 \begin{pmatrix}\sqrt\delta/(1+\sqrt\delta)\\
              1/(1+\sqrt\delta)+1/2\end{pmatrix},\qquad
b_\delta=\|h_\delta\|^2\longrightarrow9/8,\\
\mathcal E_\delta=C_\delta
 =\frac14+\frac\delta2h(\delta)
                 +(\delta/2+\sqrt\delta)g(\delta)
 \longrightarrow3/4,
\end{gathered}
$$
where $g,h$ are the explicit integrals in (944.2). In the environmental
$X$ basis the source and return have two blocks of weight $1/2$, with
opposite first derivatives. Since $\psi,h_\delta$ are real,
$$
\|L_\delta\|_1
 =\big\||h_\delta\rangle\langle\psi|
              +|\psi\rangle\langle h_\delta|\big\|_1
 =2\|h_\delta\|.
$$
Indeed the two eigenvalues inside this trace norm are
$\langle\psi,h_\delta\rangle\pm\|h_\delta\|$. Thus the *physical full
trace norm*, rather than only its amplitude upper bound, gives
$$
\lim_{\delta\downarrow0}\frac{b_\delta}{\mathcal E_\delta}=3/2,
\qquad
\lim_{\delta\downarrow0}
       \frac{\|L_\delta\|_1^2}{\mathcal E_\delta}=6.
\tag{951.8}
$$
Every coefficient is taken first at a fixed faithful $\delta>0$.
For actual finite instances choose $\delta_n\downarrow0$ and then,
for each tuple, $0<t_n<\min(1/4,1/n)$ making both actual ratios within
$1/n$ of their directional limits. Analyticity and $C_{\delta_n}>0$
ensure this choice and positive loss. Then $\eta_n\to0$ and the actual
ratios approach $3/2$ and six. Faithful sources follow by replacing $P$
at each fixed tuple by $(1-\epsilon)P+\epsilon I_2/2$ and taking
$\epsilon>0$ sufficiently small before choosing $t_n$; $b,\mathcal E,L$
are continuous in $P$ and $\mathcal E>0$ persists.

The marginal distinction is explicit:
$$
\operatorname{Tr}_E B_{t,\delta}=Q_\delta,\qquad
\operatorname{Tr}_H B_{t,\delta}
 =I_2/2+\frac{t}{2(1+\delta)}X.
\tag{951.9}
$$
Environmental pinching gives $D$, but the environmental marginal is
not $\tau$ when $t\ne0$. Hence this witness proves precisely the
sharpness stated in (951.6), without proving sharpness under both
marginal constraints. $\square$

**Corollary 951.4 (Rectangular refinement).** In the exact setting of
Corollary 950.6, with its capacity $\kappa$ from (950.25),
$$
\boxed{\quad
\frac{\|L\|_1^2}{\mathcal E}
 \le4\kappa\frac b{\mathcal E}
 \le\frac{12\kappa}{2+\gamma_Q}\le6\kappa\le6.
\quad}
\tag{951.10}
$$
For nonzero rectangles the positive-loss assertion follows from
Theorem 950.1, and $\gamma_Q>0$ gives a strict bound below six at each
fixed tuple. For $\kappa<1$, $6\kappa$ also gives a uniform directional
gap independent of the retained spectrum. Equations (950.27)–(950.28)
remain valid and can be substituted directly into this improved bound.
The proof is the exact abstract conversion (950.23), followed by
(951.4); abstract trace sharpness does not assert physical sharpness
with a retained-traceless rectangle. For Proposition 951.3 the
environmental rectangle has retained trace $1/[2(1+\delta)]\ne0$,
so it fails (950.24)'s second-marginal hypothesis. The abstract
conversion still applies to it, with $\kappa=1$.

**Zero loss, scope and provenance.** The exact zero-directional-loss
conclusions of Theorem 950.1 are unchanged: $\mathcal E=0$ implies
$\Delta_t=a_t=e_t=0$ throughout the positive line, and imposing both
marginals forces $V=0$. No value is assigned to $0/0$.

All new upper improvements concern derivatives at product references.
For every fixed positive-loss tuple and every $\sigma>0$, the actual
finite-$t$ ratios are eventually bounded by $\beta_Q+\sigma$ and
$4\beta_Q+\sigma$, respectively. The neighborhood may depend on the
tuple. A common radius, or a uniform finite-$\eta$ upper improvement
for varying nontracial tuples, does not follow from these Taylor
expansions. Theorem 949.1's finite-loss coefficients two and eight
remain available; Proposition 951.3 supplies finite-instance lower
examples, not a uniform finite-$\eta$ upper theorem. The fixed-tuple
fidelity and common-processing consequences of Corollary 950.4 may
use $\beta_Q$ in place of $c_2$, with the same qualifications.

GPT Pro supplied the exact paired argument. Independent Codex CLI review
checked the Gram identity, physical weights, complex reduction, and all sign
cases against the pinned manuscript. Physical sharpness is inherited from Proposition
944.6 with the marginal clarification (951.9); the rectangular
conversion is Theorem 950.5. These are manuscript proofs, with no Lean
verification, freezing, official acceptance or external priority claim.

## 追加锚（本行以下为增补区）
