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
