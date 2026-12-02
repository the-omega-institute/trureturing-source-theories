# Ordinary Petz recovery under marginal-preserving noise and boundary testing, continuation II

This volume continues [Continuation I, through §126](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_I.md#126-continuation-ii-continuous-unknown-support-with-the-full-spin-record). Its mathematical baseline is Theory #242, read at Theory `dev` drafting pin `f699cc9037508dccd71a21197616436d13265b17`, where the predecessor ends at §125. The original [volume](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING.md) and its existing attributions remain in force.

The source format is `generic-v1`. Once published, these bytes and claim numbers are stable; corrections and further results belong after the final append anchor. This is a mathematical reference input. Formal truth and frozen coverage belong to the main repository's verified declarations, rather than to manuscript self-description.

## 127. Scope and fixed-parameter conventions

The question here is recovery by one decoder when the positive support parameter is unknown in a whole interval. The source and both recovered labels must be served by the same channel, including at every rare input and output count. All distances use the **full** trace norm. The constants and small-window thresholds below may depend on the fixed parameters and indicated integer order.

The primary continuum, small-base and coefficient arguments are the supplied theory notes; the corresponding independent audit records are linked in §139. The large-count audit independently proves the two physical even-order examples and contributes the single separation example in §137. This draft assembles those completed proofs. No new independent reviewer, Pro call, formal verification or official acceptance is represented by this editorial step.

For the results requiring $q>q_{\rm all}$, $q_{\rm all}$ is the unique root in $(0,1)$ of

$$
q^2+3-\frac4{1+q}=\sqrt{1-q^4}.
$$

Its left side increases strictly and its right side decreases strictly. In the notation below, $q>q_{\rm all}$ is exactly the strict inequality $f_q(u)<d$. Endpoint equality is excluded from statements using this strict source margin. Necessary jet and tail inequalities explicitly stated for $0<q<1$ do not require this additional restriction.

Every small-$h$ assertion is first made at fixed $q,m$ and fixed order. The subsequent $m\to\infty$ comparison in §133 concerns these fixed-base power indices. It is not a joint uniform theorem for moving $q,m,h$.

## 128. The exact continuum experiment and the true source constraint

Put

$$
a=-\log q,\quad t=q^2,\quad d=\sqrt{1-t^2},\quad
u=\frac{1+t}{2},\quad v=\frac{1-t}{2},\quad
\eta=\frac q u,\quad \mu=m+a,
\qquad p_s(l)=e^{-s}\frac{s^l}{l!}.
$$

For $0<q<1$ and $m>0$, let $E,F,O$ be orthonormal vectors and use the rank-one states of

$$
|P\rangle=\sqrt\eta\,|E\rangle+\sqrt{1-\eta}\,|F\rangle,
\qquad
|Q_\pm\rangle=\sqrt u\,|E\rangle\pm\sqrt v\,|O\rangle.
$$

We write $\Pi_B=|B\rangle\langle B|$ for all these vectors. At support $s=m+x$, $0\le x\le h$, the three input/target pairs are

$$
\begin{aligned}
p_{m+x}&\longmapsto p_{m+x}\otimes\Pi_P,\\
p_{\mu+x}&\longmapsto p_{m+x}\otimes\Pi_{Q_+},\\
p_{\mu+x}&\longmapsto p_{m+x}\otimes\Pi_{Q_-}.
\end{aligned}
$$

The output count is part of each target. Define $M_q([m,m+h])$ as the infimum over CPTP decoders of the supremum of their errors over all three labels and every $x\in[0,h]$, and put $\Delta(h)=M_q([m,m+h])-d$. A decoder may depend on $q,m,h$, but not on $x$ or the label. Since the last two inputs coincide and $\|\Pi_{Q_+}-\Pi_{Q_-}\|_1=2d$, $\Delta(h)\ge0$.

**lemma 128.1 (Positive preparations and exact block norms).** Any decoder can be reduced, without increasing its maximum error, to positive qutrit blocks $A_{k,l}$ with $\sum_l\operatorname{Tr}A_{k,l}=1$ for every $k\ge0$. Every such array is a CPTP preparation. For diagonal $E,O$ blocks write $a_E,a_O\ge0$, $g=a_E+a_O$, $H=a_E-a_O$, and

$$
w_l(x)=\sum_kp_{\mu+x}(k)g(k,l),\qquad
z_l(x)=\sum_kp_{\mu+x}(k)H(k,l).
$$

With $p=p_{m+x}(l)$, the error at recovered block $l$ is exactly

$$
\max\left\{|p-w_l(x)|,
\sqrt{d^2p^2+(z_l(x)-tp)^2}\right\}.
\tag{128.1}
$$

At the base write $\pi_l=p_m(l)$ and $s_B(l)=\sum_k\pi_k a_B(k,l)$. The actual source error is exactly

$$
S(A)=\sum_{l\ge0}\left[s_O(l)+
\sqrt{(\pi_l+s_E(l))^2-4\eta\pi_l s_E(l)}\right].
\tag{128.2}
$$

Proof. The input laws commute, so their count can be measured exactly. Dephase output count and compress output onto the target qutrit with a fixed fallback on its orthogonal complement. Both maps fix every target and contract error. Conversely the diagonal case has Kraus operators $\sqrt{a_B(k,l)}|l,B\rangle\langle k|$; row normalization gives strong completeness, and the countable sums converge in trace norm on states. General positive blocks use their spectral decompositions.

The eigenvalues of a recovered difference are $(p-w\pm\sqrt{d^2p^2+(z-tp)^2})/2$, proving (128.1). The source difference on $E,F$ has determinant $-(1-\eta)\pi_l s_E(l)$; its trace norm is the square root in (128.2), and the orthogonal $O$ mass adds $s_O(l)$. Thus (128.2) retains the nonzero $F$ component of the physical source. In particular

$$
f_q(u):=\|u\Pi_E+v\Pi_O-\Pi_P\|_1
=v+\sqrt{(1+u)^2-4q}.
$$

The two branches in (128.1) and the entire sum in (128.2) will both be used.

## 129. All-decoder compactness, base saturation and necessary jets

**lemma 129.1 (Whole-output-tail witness).** Let an arbitrary, possibly coherent preparation have both recovered errors at most $d+\delta$ at a support $m+x$. Write $W_l=\sum_kp_{\mu+x}(k)A_{k,l}$, $w_l=\operatorname{Tr}W_l$, $z_l=\operatorname{Tr}(\Pi_E-\Pi_O)W_l$ and $p_l=p_{m+x}(l)$. For every output set $S$ and every finite output set $J$,

$$
\begin{aligned}
\sum_{l\in S}w_l&\le(1+d)\sum_{l\in S}p_l+\delta,\\
\delta&\ge\sum_{l\in J}
\left[\sqrt{d^2p_l^2+(z_l-tp_l)^2}-dp_l\right].
\end{aligned}
\tag{129.1}
$$

Proof. Put $X=|E\rangle\langle O|+|O\rangle\langle E|$ and $Z=\Pi_E-\Pi_O$, zero on $F$. Use $X$ on the plus target minus output and on output minus the minus target, then average: the unknown $X$ expectations cancel and give $dp_l$. On $S$ use instead the trace lower bound $w_l-p_l$. Summing and using normalization gives the first inequality. Approximation by finite sets justifies arbitrary $S$.

The contractions $(X+sZ)/\sqrt{1+s^2}$ for the plus difference and $(X-sZ)/\sqrt{1+s^2}$ for the oppositely oriented minus difference give $[dp_l+s(tp_l-z_l)]/\sqrt{1+s^2}$ after averaging. Optimize $s$ separately on $J$ and use $X$ elsewhere. This gives the second inequality without diagonalizing the unknown outputs.

**proposition 129.2 (Exact base reduction and necessary jets).** At exact base error at most $d$ for all three labels, a preparation can be symmetrized into diagonal $E,O$ arrays satisfying

$$
z_l(0)=t\pi_l,\quad
t\pi_l\le w_l(0)\le(1+d)\pi_l,\quad S(A)\le d.
\tag{129.2}
$$

Conversely these constraints and positive normalized rows give all three base errors at most $d$. For every fixed $0<q<1$, $m>0$ and integer $r\ge0$, if

$$
\liminf_{h\downarrow0}\frac{\Delta(h)}{h^{2r}}=0,
$$

there exists such a base preparation with

$$
z_l^{(j)}(0)=t p_m^{(j)}(l)
\quad\text{for every }l\ge0,\quad 0\le j\le r.
\tag{129.3}
$$

Consequently infeasibility of (129.2)–(129.3) implies $\Delta(h)\ge c h^{2r}$ for all sufficiently small $h$, with $c>0$.

Proof. At base equality the averaged $X$ witnesses sum to $d$, so every nonnegative blockwise norm/witness gap is zero. If a Hermitian $D$ satisfies $\|D\|_1=\operatorname{Tr}XD$, its positive eigenvectors lie in the $+1$ eigenspace of $X$ and its negative eigenvectors in the $-1$ eigenspace: this follows termwise from its spectral trace. Apply this to $\pi_l\Pi_{Q_+}-W_l$ and $W_l-\pi_l\Pi_{Q_-}$. Neither has an $F$ component. Hence $W_l$ has none, and positivity with $p_\mu(k)>0$ forces every $A_{k,l}$ to have none. Average under $U=\Pi_E+\Pi_F-\Pi_O$. This fixes $P$, interchanges $Q_+,Q_-$, preserves $H$ and its jets, and makes all rows diagonal. Formula (128.1) gives $z=t\pi$ and $|w-\pi|\le d\pi$; positivity strengthens the lower endpoint to $t\pi$. Conversely (128.1) and (128.2) prove the stated errors.

For necessity choose near-minimizers on $h_i\downarrow0$ with excess $\delta_i=o(h_i^{2r})$. Coordinate compactness of the bounded positive blocks gives a subsequential limit. The first inequality of (129.1) at $x=0$ implies, for each fixed input $k$,

$$
\sum_{l>L}\operatorname{Tr}A^i_{k,l}
\le\frac{(1+d)\sum_{l>L}\pi_l+\delta_i}{\rho_k},
\qquad \rho_k=p_\mu(k)>0.
\tag{129.4}
$$

This is a bound on the whole rare-output tail. Finite-row convergence followed by $L\to\infty$ retains row trace one. It also gives trace-norm row convergence. Dominated summation against either base input $\pi$ or $\rho$ passes all three base errors to the limit, including the true source constraint.

For fixed $l$ put $G_i(y)=\sum_k H_i(k,l)y^k/k!$ and $G_*(y)=q(y-a)^l/l!$. Since $|H_i|\le1$, all derivatives of $G_i$ on the positive compact interval are bounded by $e^{\mu+1}$. The second inequality in (129.1) gives $|G_i(\mu+x)-G_*(\mu+x)|\le C_l\sqrt{\delta_i}$ uniformly on $[0,h_i]$. Taylor-expand through $r$ at $\mu$ and evaluate at $r+1$ fixed distinct scaled offsets. Fixed Vandermonde inversion bounds derivative $j\le r$ by

$$
C_{l,j}\left(\sqrt{\delta_i}h_i^{-j}+h_i^{r+1-j}\right)\longrightarrow0.
$$

Poisson domination passes each derivative to the same limiting channel. Multiply by $e^{-\mu-x}$ to get (129.3). Symmetrization preserves them. If the feasibility set were empty but no positive eventual lower constant existed, nonnegativity would give the excluded zero liminf. This proves the all-decoder assertion, including $h$-dependent channels.

## 130. Weighted Poisson control and strict-margin sufficiency

Define $\|b\|_\pi^2=\sum_l b_l^2/\pi_l$. For a base-feasible diagonal array, weighted Cauchy–Schwarz and the upper trace cap give

$$
\left\|\left(\sum_k\rho_k H(k,l)f(k)\right)_l\right\|_\pi^2
\le(1+d)\sum_k\rho_k|f(k)|^2.
\tag{130.1}
$$

Indeed the squared numerator at $l$ is at most $w_l(0)\sum_k\rho_k g(k,l)|f(k)|^2$; divide by $\pi_l$ and sum normalized rows. The same estimate holds with $g$ in place of $H$.

For $R_x(k)=p_{\mu+x}(k)/\rho_k$, direct summation gives $\langle R_x,R_y\rangle_\rho=e^{xy/\mu}$. Its normalized Taylor coefficients are orthogonal, with squared norms $1/(j!\mu^j)$, and

$$
\left\|R_x-\sum_{j=0}^r\frac{x^j}{j!}R_0^{(j)}\right\|_\rho^2
=\sum_{j>r}\frac{x^{2j}}{j!\mu^j}.
\tag{130.2}
$$

Differentiate the explicit kernel and compute the remainder norm; exponential Poisson moments justify differentiation on an open neighborhood of zero. The target mean $m$ has the same identities.

**lemma 130.1 (Uniform sufficient condition with both margins).** Fix $q,m,r$. Suppose diagonal normalized positive rows satisfy (129.3) through $r$, $S(A)<d$, and, for one $\kappa>0$,

$$
|w_l(0)-\pi_l|\le(d-\kappa)\pi_l\quad\text{for every }l.
\tag{130.3}
$$

The same decoder then has maximum error $d+O(h^{2r+2})$ uniformly over $[m,m+h]$.

Proof. Cancel its signed jets in (130.1)–(130.2) and the corresponding target expansion. The residual $z(x)-tp_{m+x}$ has squared weighted norm $O(x^{2r+2})$. Since $p_{m+x}(l)\ge e^{-h}\pi_l$, it also has this bound with denominator $p_{m+x}(l)$. The square-root excess is at most its squared norm divided by $2d$.

To justify that branch, fix $A_0>2r+2$, put $\tau=h^{2A_0}$ and $K=\lceil\log(1/h)\rceil$. Under both input means the tail $k>K$ is $o(h^D)$ for every fixed $D$, by the Poisson Chernoff bound. On $k\le K$ the input likelihood is $1+O(hK)$ uniformly in $x$. Positivity and the trace cap therefore give, when $\pi_l\ge\tau$,

$$
\frac{|w_l(x)-w_l(0)|}{\pi_l}
\le O(hK)+\frac{o(h^D)}{\tau}.
\tag{130.4}
$$

Those retained $l$ are $O(\log(1/h))$, so $p_{m+x}(l)/\pi_l=1+O(h\log(1/h))$ there. The uniform margin (130.3) forces $|p-w|<dp$ for all these blocks at small $h$.

For small $\tau$, the omitted set $\{l:\pi_l<\tau\}$ is a single upper tail and has total base mass $O(\tau)$, because successive Poisson ratios eventually are at most $1/2$. Splitting input counts at $K$ bounds its entire recovered trace mass by $O(\tau)+o(h^D)$. Splitting the target counts at $K$ gives the same target-mass bound. The actual error on that whole set is at most the sum of these two masses, hence $o(h^{2r+2})$. No square-root-branch assertion on the omitted tail is required.

Finally, Poisson coupling gives $\|p_{s+x}-p_s\|_1\le2x$. Contractivity for the changed source input and the changed source target increases its error by at most $4h$. Thus its strict margin persists. This proves the full three-label bound.

Strict margins cannot be inferred just from base equality and signed jets. The independent continuum audit, §7, gives a normalized channel at $q=4/5,m=20$ with strict source slack and exact first jet, but a saturated count-zero trace cap. Its trace escape has derivative $e^{-20}(1+d-t)>0$ and produces a linear error for that fixed channel. This does not bound the optimal $\Delta$ from below; it explains why (130.3) must be checked in the transfer of a chosen channel.

## 131. Exact uniform continuum coefficients on strict feasible faces

Let $\mathcal F$ be precisely the diagonal positive row-normalized arrays satisfying (129.2), including (128.2). Define

$$
b_j(A)_l=\frac1{j!}\left[\sum_k p_\mu^{(j)}(k)H(k,l)-t p_m^{(j)}(l)\right],
\qquad
\mathcal F_r=\{A\in\mathcal F:b_j(A)=0\text{ for }0\le j\le r\}.
$$

Thus $b_0=0$ already holds in $\mathcal F$. The infimum defining $\Delta$ still ranges over all quantum decoders; the arrays here describe the saturated base problem.

**theorem 131.1 (Attained kth coefficient).** Fix $q\in(q_{\rm all},1)$, $m>0$ and an integer $k\ge1$. Suppose there exists $A_{\rm ref}\in\mathcal F_{k-1}$ with $S(A_{\rm ref})<d$, a uniform relative trace margin (130.3), and $a_{{\rm ref},E}(i,l)>0$, $a_{{\rm ref},O}(i,l)>0$ for every $i,l\ge0$. Then

$$
\Delta(h)=C_k(q,m)h^{2k}+o(h^{2k}),\qquad
C_k(q,m)=\frac{2^{1-4k}}d
\min_{A\in\mathcal F_{k-1}}\sum_{l\ge0}\frac{b_k(A)_l^2}{\pi_l}.
\tag{131.1}
$$

The minimum is finite and attained, and $C_k>0$ exactly when $\mathcal F_k$ is empty. A family of actual positive CPTP preparations, one channel for the whole interval at each $h$, attains this asymptotic coefficient. The reference must lie on the stated jet face. The minimizing base array itself may saturate trace bounds or the source inequality. If $C_k=0$, the conclusion is $o(h^{2k})$; a next even power requires further information.

Proof. The tail estimate (129.4) at exact base equality makes $\mathcal F$ compact in the coordinate topology with no lost row mass. The source error passes by trace-norm convergence. Each fixed derivative passes by domination by the summable absolute Poisson derivative weights, so $\mathcal F_{k-1}$ is compact. The objective is lower semicontinuous as an increasing limit of its finite partial sums. It is finite by (130.1) applied to the kth score and the target score in (130.2). Hence it attains its minimum. A zero minimum is equivalent to an array in $\mathcal F_k$.

The reference and Lemma 130.1 first give $\Delta(h)=O(h^{2k})$. Choose arbitrary near-optimal quantum channels on a liminf sequence $h_i\downarrow0$, with errors differing from $\Delta(h_i)$ by $o(h_i^{2k})$. The compactness and saturation proof of §129 gives a base-optimal limit, symmetrizable without changing its signed data.

For each fixed output count, (129.1) bounds its signed residual by $O(h_i^k)$ uniformly in $x=h_i s$, $0\le s\le1$. Taylor-expand through $k$; remainders are uniformly $O(h_i^{k+1})$, since input coefficients have modulus at most one and Poisson derivative norms are locally summable. Fixed Vandermonde inversion bounds every scaled Taylor coefficient $h_i^{j-k}b_j(A_i)_l$. For $j<k$ the unscaled coefficient tends to zero. Domination passes this to the limit, so the same limiting array $A$ lies in $\mathcal F_{k-1}$ at every count.

On a fixed finite output set $J$, a further subsequence gives a vector polynomial $R_J(s)$ for the residual divided by $h_i^k$, with leading coefficient $b_k(A)|_J$. Expanding the second inequality in (129.1) on this fixed set yields

$$
\liminf_i\frac{\Delta(h_i)}{h_i^{2k}}
\ge\frac1{2d}\sup_{s\in[0,1]}\|R_J(s)\|_{\pi,J}^2.
\tag{131.2}
$$

The monic polynomial of degree $k$ of smallest uniform norm on $[0,1]$ is

$$
L_k(s)=2^{1-2k}T_k(2s-1),\qquad \sup|L_k|=2^{1-2k}.
$$

At its $k+1$ alternating extrema a strictly smaller monic competitor would give at least $k$ sign changes in their degree-at-most-$(k-1)$ difference. This proves scalar minimality. Project a Hilbert-valued polynomial onto its leading vector to obtain the same bound multiplied by that vector's norm. Thus (131.2) is at least $2^{1-4k}\|b_k(A)|_J\|_\pi^2/d$. Increase $J$ to all counts for the same limiting $A$. This proves the lower coefficient for all decoders, including coherent and $h$-dependent ones.

For the upper coefficient, mix a minimizing $A$ with fixed $0<\epsilon<1$ of $A_{\rm ref}$. The mixture $A_\epsilon$ stays on $\mathcal F_{k-1}$ and has both strict margins and positive $E,O$ cells. Put $v_*=b_k(A_\epsilon)$ and write $L_k(s)=s^k+\sum_{j<k}c_js^j$. Fix $J=\{0,\ldots,L\}$. Choose real functions $f_j$ supported on input counts $0,\ldots,k-1$ solving

$$
\sum_i\frac{p_\mu^{(r)}(i)}{r!}f_j(i)=\mathbf1_{r=j},
\qquad 0\le r,j<k.
\tag{131.3}
$$

This finite matrix is invertible: $p_\mu^{(r)}(i)/(r!\rho_i)$ is a degree-$r$ polynomial in $i$ with leading coefficient $1/(r!\mu^r)$, evaluated at $k$ distinct integers. Change only the signed array by

$$
\delta H(i,l)=\mathbf1_J(l)(v_*)_l
\sum_{j<k}h^{k-j}c_jf_j(i).
\tag{131.4}
$$

Add half this amount to $a_E$ and subtract half from $a_O$. Only finitely many positive cells change, so positivity holds for sufficiently small $h$; no uniform lower bound on all cells is needed. The trace array is unchanged cell by cell, hence every row remains trace one. The source error changes by $O(h)$ and its strict margin persists uniformly over the interval.

Using (131.3), the Hilbert Taylor expansions give uniformly in $s\in[0,1]$

$$
\frac{z_h(hs)-tp_{m+hs}}{h^k}
=v_*\mathbf1_J L_k(s)+v_*\mathbf1_{J^c}s^k+O_\pi(h).
\tag{131.5}
$$

Each unused perturbation term has normalized order at least $h$, since its first $k$ Taylor coefficients are prescribed by (131.3). The trace kernel is fixed. Apply the full-tail argument of §130 with cutoff $\pi_l\ge h^{4k+4}$: the square-root branch holds on all retained blocks; the entire omitted target and recovered mass is $o(h^{2k})$. There use $\sqrt{d^2p^2+r^2}\le dp+r^2/(2dp)$ and $p_{m+x}\ge e^{-h}\pi$. Formula (131.5) gives

$$
\limsup_{h\downarrow0}\frac{\Delta(h)}{h^{2k}}
\le\frac1{2d}\left[2^{2-4k}\|v_*\mathbf1_J\|_\pi^2+
\|v_*\mathbf1_{J^c}\|_\pi^2\right].
$$

First let $L\to\infty$, then $\epsilon\to0$. The affine coefficient $b_k(A_\epsilon)$ converges strongly to $b_k(A)$. For each tolerance fix these choices before taking $h$ small; a diagonal choice gives an attaining family of genuine channels. This proves (131.1), with no restriction of the minimization to thinning mixtures.

## 132. Large-output-count Chebyshev necessity for every decoder

**theorem 132.1 (All-decoder tail inequality).** Fix $0<q<1$, $m>0$ and an integer $r\ge1$. Every base-optimal positive normalized preparation matching signed jets through $r$ necessarily satisfies

$$
tT_r(1+2a/m)\le1+d.
\tag{132.1}
$$

If this inequality fails, $\Delta(h)\ge c h^{2r}$ for all sufficiently small $h$, for some $c>0$, over all quantum decoders.

Proof. By §129 reduce the limiting base problem to diagonal rows while preserving $H$. Multiply the signed generating identity through order $r$ by $e^{\mu+x}$ and differentiate. With $(k)_j$ denoting the falling factorial, exact matching gives

$$
\frac{\sum_k\rho_k H(k,l)(k)_j}{\pi_l}
=t(\mu/m)^j(l)_j,\qquad 0\le j\le r.
\tag{132.2}
$$

For $l\ge1$ set $\nu_l=\sum_k\rho_kH(k,l)\delta_{k/l}/\pi_l$. Its total variation is at most $w_l(0)/\pi_l\le1+d$. Expand $k^j$ into falling factorials in (132.2) to get

$$
\int y^j\,d\nu_l(y)\longrightarrow t(\mu/m)^j,
\qquad 0\le j\le r.
\tag{132.3}
$$

The absolute tail beyond $k>(1+\varepsilon)l$ is negligible in every such moment, for each fixed $\varepsilon>0$. Indeed $|H(k,l)|\le1$. Starting at $K=\lfloor(1+\varepsilon)l\rfloor+1$, the consecutive ratio of $\rho_k(k/l)^j$ is $\mu(1+1/k)^j/(k+1)\le1/2$ for large $l$. Its tail sum is at most twice the first term. Stirling's estimate gives

$$
\log\frac{\rho_K(K/l)^j}{\pi_l}
=-\varepsilon l\log l+O(l),
$$

which tends to minus infinity. This controls the whole tail for every fixed polynomial of degree at most $r$; it does not presume compact support of $\nu_l$.

Test (132.3) against $T_r(2y/(1+\varepsilon)-1)$, bounded by one on $[0,1+\varepsilon]$. The head contributes at most $1+d$, and its omitted absolute polynomial tail tends to zero. Hence

$$
\left|tT_r\left(\frac{2\mu}{m(1+\varepsilon)}-1\right)\right|\le1+d.
$$

Let $\varepsilon\downarrow0$ to prove (132.1). Failure excludes the jet-feasibility problem; Proposition 129.2 supplies the power lower bound. The proof uses actual row capacity on every input count and the entire large-output-count tail, so it includes correlated count-dependent rows and arbitrary coherent decoders before base reduction.

## 133. Constructive thinning bounds and fixed-q growing-base scaling

**proposition 133.1 (Uniform continuum construction, including equality).** Fix $q\in(q_{\rm all},1)$, put $\sigma=d-f_q(u)>0$, and fix $m\ge4a^2/\sigma^2$. For any fixed integer $r\ge0$ such that $tT_r(1+2a/m)\le1$, there is a single positive normalized preparation, independent of $h$ and $x$, with $\Delta(h)=O(h^{2r+2})$. For $r=0$ use $T_0=1$.

Proof. Put $B=m/\mu$. For $r\ge1$ use the $r+1$ Chebyshev extrema on $[0,B]$, with signed weights $t$ times the evaluation-at-$1$ Lagrange weights. Their moments through $r$ are $t$, and their total variation is $V=tT_r(2/B-1)$. To see the last identity, the extrapolation weights have alternating signs agreeing with the Chebyshev values on the extrema; evaluate that interpolating polynomial at $1$. For $r=0$ take $\nu=t\delta_0$.

Let $\Lambda=|\nu|+(1-V)\delta_0$. Prepare $E,O$ with node measures $(\Lambda+\nu)/2,(\Lambda-\nu)/2$ and stochastic kernels

$$
K_b(k,l)=\Pr\{\operatorname{Bin}(k,b)+\operatorname{Poi}(m-b\mu)=l\},
\quad 0\le b\le B.
\tag{133.1}
$$

Every row is positive and has trace one, including $b=B$ with zero added mean. Exactly,

$$
K_b p_{\mu+x}=p_{m+bx},\qquad
K_b p_{m+x}=p_{m-ba+bx}.
$$

At the recovered base, $w=\pi$, $z=t\pi$. The actual source error is at most $f_q(u)+a/\sqrt m\le d-\sigma/2$: Poisson affinity gives $\|p_\alpha-p_\beta\|_1\le2|\sqrt\alpha-\sqrt\beta|$, and all source component means are at least $m^2/(m+a)$. Varying the source over the interval costs at most $4h$.

For the recovered labels put $\lambda=m+x$ and $\xi=\nu-t\delta_1$. The identity

$$
\sum_l\frac{p_\alpha(l)p_\beta(l)}{p_\lambda(l)}
=\exp\left(\frac{(\alpha-\lambda)(\beta-\lambda)}\lambda\right)
$$

and finite signed summation give exactly

$$
\sum_l\frac{(z_l(x)-tp_{m+x}(l))^2}{p_{m+x}(l)}
=\sum_{j\ge0}\frac{x^{2j}}{j!(m+x)^j}
\left[\int(b-1)^j\,d\xi(b)\right]^2.
\tag{133.2}
$$

The first $r+1$ terms vanish; the remaining brackets have modulus at most $1+t$. The sum is bounded by $(1+t)^2e^{h^2/m}(h^2/m)^{r+1}/(r+1)!$. For $l\le\kappa/h$, component likelihood ratios to $p_{m+x}$ lie between $e^{-hl/m}$ and $e^h$. Choose $\kappa>0$ and then small $h$ so these ratios lie in $[1-d/2,1+d/2]$. The square-root branch applies there. Both omitted trace and target tails are bounded by $\Pr\{\operatorname{Poi}(m+1)>\lfloor\kappa/h\rfloor\}=o(h^A)$ for every fixed $A$. The full block norm is at most their combined mass there. The square-root inequality then proves the uniform bound. This proof permits $V=1$; it makes no finite-cell correction at potentially zero entries.

If $V<1$, split the unused mass positively between $E$ and $O$ at $b=0$. This gives strictly positive $E,O$ cells at every count pair and is a strict reference on $\mathcal F_r$ for Theorem 131.1. Equality $V=1$ alone does not give that reference qualification.

**corollary 133.2 (Order-$\sqrt m$ bracket for power indices).** For fixed $q\in(q_{\rm all},1)$ set $\alpha_m=\operatorname{arcosh}(1+2a/m)$ and

$$
r_{\rm suff}=\left\lfloor\frac{\operatorname{arcosh}(1/t)}{\alpha_m}\right\rfloor,
\qquad
n_{\rm fail}=\left\lfloor\frac{\operatorname{arcosh}((1+d)/t)}{\alpha_m}\right\rfloor+1.
$$

For each sufficiently large fixed $m$, positive constants give

$$
c_m h^{2n_{\rm fail}}\le\Delta(h)\le C_m h^{2(r_{\rm suff}+1)}
\quad\text{for all sufficiently small }h.
\tag{133.3}
$$

As $m\to\infty$ at that fixed $q$,

$$
\begin{aligned}
r_{\rm suff}+1&\sim\frac{\operatorname{arcosh}(1/t)}{2\sqrt a}\sqrt m,\\
n_{\rm fail}&\sim\frac{\operatorname{arcosh}((1+d)/t)}{2\sqrt a}\sqrt m.
\end{aligned}
$$

Proof. Use $T_r(\cosh z)=\cosh(rz)$ in Proposition 133.1 and Theorem 132.1, and $\alpha_m\sim2\sqrt{a/m}$. The strict failure requires the $+1$ in $n_{\rm fail}$, including integer equality cases. These are a constructive upper bound and an all-decoder lower bound. Their leading constants can differ. A sharp power at every base, an exact general exponent, and joint moving-base uniformity are not consequences of this bracket.

## 134. The first coefficient and a sharp quadratic sector

**corollary 134.1 (Exact first coefficient and explicit positivity).** For every fixed $q\in(q_{\rm all},1)$ and $m>0$, Theorem 131.1 applies at $k=1$, so

$$
C_1(q,m)=\frac1{8d}\min_{A\in\mathcal F}
\sum_l\frac{\left[\sum_i\rho_i(i/\mu-1)H(i,l)-tp_m'(l)\right]^2}{\pi_l}.
\tag{134.1}
$$

The minimum is attained. If $t^2(\mu/m)>1+d$, then $C_1>0$ and $\Delta(h)=\Theta(h^2)$. In particular this holds at $q=4/5,m=1/100$.

Proof. The input-ignoring preparation $a_E(i,l)=u\pi_l$, $a_O(i,l)=v\pi_l$ has exact base trace $\pi$, imbalance $t\pi$, strict source margin $\sigma$, and positive cells. It is a strict reference for $k=1$ for every $m>0$.

More generally exact signed jets through an integer $r\ge1$ require $t^2(\mu/m)^r\le1+d$. Apply (130.1) to the unnormalized rth Poisson likelihood derivative, whose squared norm is $r!/\mu^r$; its matched target has squared norm $t^2r!/m^r$. Thus the displayed strict first-score inequality excludes $\mathcal F_1$ and makes (134.1) positive. The factor $1/(8d)$ comes from $L_1(s)=s-1/2$, so $h$-dependent centering is included.

At the stated example, $t=16/25$, $d=\sqrt{369}/25>19/25$, and $f_q(u)=(9+\sqrt{281})/50<26/50$, proving $q>q_{\rm all}$. Integration gives $a=\log(5/4)>1/5$, hence $\mu/m>21$ and $t^2\mu/m>5376/625>2>1+d$. All inequalities are exact.

## 135. A sharp quartic physical example

**theorem 135.1 (Quartic order at $q=4/5,m=11/10$).** At these fixed parameters,

$$
\Delta(h)=C_2 h^4+o(h^4),\qquad
C_2=\frac1{128d}\min_{A\in\mathcal F_1}\|b_2(A)\|_\pi^2>0.
\tag{135.1}
$$

The coefficient is an attained variational constant, not a claimed closed-form numerical minimum.

Proof. Here $t=16/25$, $d=\sqrt{369}/25$, $u=41/50$, $v=9/50$, $\eta=40/41$. The positive logarithm series at $1/9$ and integration give $2/9<a<1/4$. Thus

$$
tT_2(1+2a/m)>\frac{16}{25}T_2(139/99)
=\frac{461456}{245025}>\frac{177}{100}>1+d.
$$

The last step uses $d<77/100$, proved by squaring. Theorem 132.1 excludes $\mathcal F_2$.

Set $B=m/(m+a)$, $w=t/B$ and use the kernels (133.1):

$$
a_E=wK_B+(u-w)K_0,\qquad a_O=vK_0.
\tag{135.2}
$$

Their row trace is one. Since $0<w<216/275<4/5<u$ and $K_0(i,l)=\pi_l>0$, both entries are positive at every count pair. The recovered base trace is $\pi$, imbalance is $t\pi$, and $wB=t$ matches the first signed jet. It remains to check the actual source, rather than only the recovered pair.

Let $c=aB$, $R_l=p_{m-c}(l)/\pi_l=e^c(1-c/m)^l$, $Y_l=u-w+wR_l$, and $f(y)=\sqrt{(1+y)^2-4\eta y}$. Formula (128.2) gives exactly $S_4=v+\mathbb E_\pi f(Y)$, with $\mathbb EY=u$. Completing the square gives

$$
f''(y)\le\frac1{2\sqrt{\eta(1-\eta)}},\qquad
\operatorname{Var}_\pi(Y)=w^2(e^{c^2/m}-1).
$$

Taylor's inequality therefore bounds

$$
S_4\le v+f(u)+\frac{w^2(e^{c^2/m}-1)}{4\sqrt{\eta(1-\eta)}}.
$$

Now $c^2/m<5/88<1/16$, so $e^{c^2/m}-1<1/15$ by the positive series comparison with a geometric series. Also $1/(4\sqrt{\eta(1-\eta)})=41/(4\sqrt{40})<2$ and $v+f(u)<26/50$. Consequently

$$
S_4<\frac{26}{50}+\frac{32}{375}=\frac{227}{375},
\qquad d-S_4>\frac{58}{375}>0.
\tag{135.3}
$$

This full-sum estimate includes the source $F$ component. It proves a strict reference on $\mathcal F_1$ with recovered trace exactly $\pi$. Lemma 130.1 gives the quartic upper bound, the tail obstruction gives its matching lower bound, and Theorem 131.1 proves (135.1).

## 136. A sharp sextic physical example

**theorem 136.1 (Sextic order at $q=2/3,m=3$).** At these fixed parameters,

$$
\Delta(h)=C_3 h^6+o(h^6),\qquad
C_3=\frac1{2048d}\min_{A\in\mathcal F_2}\|b_3(A)\|_\pi^2>0.
\tag{136.1}
$$

Proof. Now $t=4/9$, $d=\sqrt{65}/9$, $u=13/18$, $v=5/18$, $\eta=12/13$. The logarithm series at $1/5$ gives

$$
\frac25<a<\frac25+\frac1{180}<\frac{41}{100}.
$$

Consequently

$$
\begin{aligned}
tT_2(1+2a/3)&<\frac49T_2(191/150)=\frac{50462}{50625}<1,\\
tT_3(1+2a/3)&>\frac49T_3(19/15)=\frac{58444}{30375}>\frac{19}{10}>1+d.
\end{aligned}
$$

Here $d<9/10$. The second inequality excludes $\mathcal F_3$ for every decoder.

For an explicit reference put $B=3/(3+a)$, $r_*=1/B$ and give the nodes $0,B/2,B$ signed weights

$$
\nu_0=t(2r_*^2-3r_*+1)>0,\quad
\nu_M=-4tr_*(r_*-1)<0,\quad
\nu_B=tr_*(2r_*-1)>0.
$$

Their mass, first moment and second moment are all $t$. Their variation is $V=tT_2(1+2a/3)<1$. Put $s_*=1-V>0$ and define

$$
a_E=(\nu_0+s_*/2)K_0+\nu_B K_B,\qquad
a_O=(-\nu_M)K_{B/2}+(s_*/2)K_0.
\tag{136.2}
$$

All rows are normalized; the positive $K_0$ terms make both cells strictly positive at every pair. Their respective total row masses are $u,v$. At base $w=\pi,z=t\pi$ and the first two signed jets match.

Under the actual source, the $E$ output is $w_Bp_{m-aB}+(u-w_B)\pi$ with $w_B=\nu_B<u<3/4$. The $O$ output may involve two means, but its total mass is $v$ and it is orthogonal to $P$. The exact source norm is therefore $v+\mathbb E_\pi f(u-w_B+w_Be^{aB}(1-aB/m)^L)$, with the same function $f$ as §135 and current $\eta=12/13$.

The variance bound just proved applies. Here $(aB)^2/m<1681/30000<1/16$, $1/(4\sqrt{\eta(1-\eta)})=13/(4\sqrt{12})<1$, and $v+f(u)=(5+\sqrt{97})/18<5/6$. Hence

$$
S_6<\frac56+\frac{(3/4)^2}{15}=\frac{209}{240},
\qquad d-S_6>\frac{13}{720}>0,
\tag{136.3}
$$

using $d>8/9$. These are bounds on the whole source law, not finite-count numerical estimates. The strict reference on $\mathcal F_2$ and the empty $\mathcal F_3$ prove (136.1) by Theorem 131.1. Neither the positivity proof nor the coefficient minimization restricts arbitrary competing decoders to this mixture class.

## 137. One verified separation from the thinning threshold

The following completed construction is the additional result of the supplied tail-Chebyshev audit, §8. It is the only thinning-threshold separation included here.

**theorem 137.1 (Strict feasible first jet beyond variation one).** At $q=4/5,m=7/10$ there is an explicit positive normalized count-dependent preparation in $\mathcal F_1$ with strictly positive $E,O$ cells, uniform relative trace slack and true source slack, although $tT_1(1+2a/m)>1$. At these parameters $\Delta(h)=C_2h^4+o(h^4)$ with the positive attained coefficient of Theorem 131.1. Thus the variation threshold one of the signed-thinning construction is not necessary for all-decoder feasibility.

Proof. Put $c=a/m$, $B=m/(m+a)$, with $t,d,\eta$ as in §135. Define a sparse signed array, all unlisted entries being zero, by

$$
\begin{aligned}
H(0,0)&=q,&H(0,1)&=-qa,&H(1,1)&=q,\\
H(1,l)&=-tc\frac{l}{l-1}\frac{\pi_l}{\rho_1},&&l\ge2,\\
H(l,l)&=t\left(1+c\frac{l}{l-1}\right)\frac{\pi_l}{\rho_l},&&l\ge2.
\end{aligned}
\tag{137.1}
$$

In each column the signed $\rho$-mass is $t\pi_l$ and its first input-count moment is $t(1+c)l\pi_l$. These are exactly (132.2) for orders zero and one, so both required signed jets match.

Every row has absolute signed mass strictly below one. Row zero has mass $q(1+a)<1$. For row one,

$$
\sum_l|H(1,l)|\le q+\frac{2qa}{m(m+a)}(e^m-1-m)
<\frac45+\frac{26}{133}=\frac{662}{665}<1.
\tag{137.2}
$$

Here $a<1/4$, $a/(m+a)<5/19$, and $2<e^{7/10}<81/40$; the degree-three lower Taylor sum and degree-five upper sum with geometric remainder prove these bounds. For $k\ge2$, its sole signed entry is

$$
\alpha_k=qB^k\left(1+c\frac{k}{k-1}\right)
\le qB^2(1+2c)=q(2B-B^2)<q<1.
$$

Set $r_k=1-\sum_l|H(k,l)|>0$ and complete the trace array by

$$
g(k,l)=|H(k,l)|+r_k\pi_l,\qquad
a_E=(g+H)/2,\quad a_O=(g-H)/2.
\tag{137.3}
$$

Every row sums to one and both cells are at least $r_k\pi_l/2>0$ on the entire infinite array. The completion leaves both signed jets unchanged.

For the base recovered trace define $V_l=\sum_k\rho_k|H(k,l)|/\pi_l$. Exactly, $V_0=t$, $V_1=t(1+2c)$ and $V_l=t(1+2cl/(l-1))$ for $l\ge2$. Set $M=\sum_l\pi_lV_l$, $C=1-M=\sum_k\rho_kr_k>0$. Since $\pi_0<1/2$, $M>t+tc$, while $\max V_l=t(1+4c)$. Thus

$$
t\le\frac{w_l(0)}{\pi_l}=V_l+C<1+3tc<1+\frac{24}{35},
\qquad |w_l(0)-\pi_l|\le\frac{24}{35}\pi_l<d\pi_l.
\tag{137.4}
$$

The lower side uses $1-t=9/25<24/35$, and $24/35<19/25<d$. This is one uniform relative margin at every count.

For the source put $\alpha_0=\alpha_1=q$, with $\alpha_l=H(l,l)$ for $l\ge2$, and $A_*=\sum_l\pi_l\alpha_l$, $R=\sum_k\pi_kr_k$. The positive signed cells occur only on this diagonal. The source $E$ ratio is exactly $Y_l=\alpha_l+R/2$, and its total $E$ mass is $S_E=A_*+R/2$.

For $l\ge2$, $\alpha_l\ge qB^{l-1}$. Bernoulli's inequality and $\pi_0<1/2$ give

$$
A_*\ge q[1-(1-B)\mathbb E_\pi(L-1)_+]
=q[1-(1-B)(m-1+\pi_0)]>\frac{72}{95}.
$$

Every row's absolute signed mass dominates $\alpha_k$, so $R\le1-A_*<23/95$. Also $\alpha_l\le q$, whence $0\le Y_l<35/38<1$. Formula (128.2) now gives the exact source norm

$$
S_P=1-S_E+\mathbb E_\pi f(Y),\quad
f(y)=\sqrt{(1+y)^2-4\eta y},\quad \eta=40/41.
$$

The total $O$ mass here is $1-S_E$; it is not assumed to equal $v$. Convexity of $f$ on $[0,1]$ gives the chord bound $f(y)\le1-y+(2/\sqrt{41})y$. Since $1/\sqrt{41}<1/6$,

$$
S_P\le2[1-(1-1/\sqrt{41})S_E]
<2[1-(5/6)(72/95)]=\frac{14}{19}<d.
\tag{137.5}
$$

Its strict source margin exceeds $11/475$. Thus this is a strict reference on $\mathcal F_1$. Yet $a>2/9$ gives

$$
tT_1(1+2a/m)>\frac{1648}{1575}>1,
\qquad
tT_2(1+2a/m)>\frac{275984}{99225}>2>1+d.
$$

The latter excludes $\mathcal F_2$. The coefficient theorem supplies the claimed sharp quartic result. The example disproves replacing $1+d$ by one as an all-decoder necessary bound. It does not prove $1+d$ is the optimal universal constant or classify every feasible jet face.

## 138. Faithful flag swap and additive finite-copy transfer

**theorem 138.1 (Uniform physical transfer with the full spin count).** Fix $0<q<1$ and $m>0$. There are actual faithful flag-swapped ordinary Petz experiments with exact one-copy loss $2a/N$ for each reference and $N$-copy loss $2a$, such that, for one constant depending on the fixed $q,m$,

$$
\left|M_{N,q}([m,m+h])-M_q([m,m+h])\right|
\le\frac{C_{\rm phys}}N,\qquad 0<h\le1,
\tag{138.1}
$$

for all sufficiently large $N$. Here $M_{N,q}$ is the optimal full trace-norm error for reconstructing all three physical joint $N$-copy targets from their retained states, by a single channel over the entire interval. Consequently, under the hypotheses of Theorem 131.1, every $h_N\downarrow0$ with $Nh_N^{2k}\to\infty$ satisfies

$$
\frac{M_{N,q}([m,m+h_N])-d}{h_N^{2k}}\longrightarrow C_k(q,m).
\tag{138.2}
$$

In particular the examples in §§134–137 transfer with positive quadratic, quartic or sextic excess when respectively $Nh_N^2$, $Nh_N^4$ or $Nh_N^6$ tends to infinity. The baseline subtracted is the limiting $d$.

Proof. With Pauli matrices $X,Z$, the physical source has two flag blocks $(I+bX)/4$. The first reference has blocks $(I+\alpha Z)/4,(I-\alpha Z)/4$, and the second interchanges these actual blocks. Both retained references are $I/2$. Put $c=\sqrt{1-\alpha^2}$. Direct square-root multiplication in the ordinary Petz map gives

$$
2\sqrt{\sigma_j}\,\frac{I+bX}{2}\,\sqrt{\sigma_j}
=\frac{I+cbX\pm\alpha Z}{4}.
\tag{138.3}
$$

Controlled conjugation $I,X$ on the flags turns the source and two recoveries into Bloch vectors $(b,0,0),(cb,0,\alpha),(cb,0,-\alpha)$ with a common independent fair flag. The source has uniform $Z$ diagonals. Its reference-log expectation is $-\log4+\log c$; its entropy equals its retained entropy plus $\log2$. Subtracting the retained divergence against $I/2$ cancels the entropy terms and leaves exactly $-\log c$ for both references.

Use the faithful family

$$
c_N=e^{-2a/N},\quad \alpha_N=\sqrt{1-c_N^2},\quad
b_N(s)=1-2s/N-1/N^2,\quad s\in[m,m+1].
$$

For large $N$, $|b_N|<1$, $\alpha_N<1$, and source, references and recoveries are faithful. The per-copy loss is exactly $2a/N$; additivity gives $2a$ for the tensorized experiment. No freely chosen qutrit target replaces these references.

The two-way comparison is uniform on this compact support interval. First, the recovered radius satisfies

$$
r_N-b_N=\frac{(1-c_N^2)(1-b_N^2)}{r_N+b_N}=O(N^{-2}).
$$

Replacing it by $b_N$ costs $O(1/N)$ on $N$ copies by telescoping. Its direction differs from $(c_N,0,\pm\alpha_N)$ by angle $O(N^{-3/2})$. Equal-radius qubits at angle $\theta$ have squared fidelity $1-b_N^2\sin^2(\theta/2)$, so tensorization bounds this angular correction by $2\sqrt N b_N|\sin(\theta/2)|=O(1/N)$ in full norm.

In the fixed Schur basis retain $L=N/2-J$. Conditional magnetic defect $D$ below highest weight has truncated geometric ratio $(1-b_N)/(1+b_N)=O(1/N)$, so highest-weight replacement costs $O(1/N)$. The joint spin/magnetic record obeys $K=L+D$ with $K\sim\operatorname{Bin}(N,(1-b_N)/2)$. Coupling and binomial–Poisson comparison give $\|\operatorname{law}(L)-p_s\|_1=O(1/N)$ and $\mathbb EL=O(1)$ uniformly in $s$.

On $L\le N/4$, the squared source/recovery overlap and recovery/recovery amplitude of the highest-weight vectors are respectively $((1+c_N)/2)^{N-2L}$ and $c_N^{N-2L}$. They approach $q,t$ with error $O((L+1)/N)$. Their canonical qutrit Gram coordinates are regular at fixed $q$: the residual source component is separated from zero, since $((1+e^{-z})/2)-e^{-z/2}=(1-e^{-z/2})^2/2>0$ for $z\in[a,2a]$. Thus the coordinate errors have the same bound. Average with $\mathbb EL=O(1)$; $L>N/4$ costs $O(1/N)$ by Markov.

The forward joint map removes flags, performs the Schur transform, records and keeps $L$, discards multiplicity and compresses into the canonical qutrit. Its reverse **reads the supplied count $L$**, embeds into that spin block, restores maximally mixed multiplicity, inverts Schur and restores flags. Exceptional counts use a fixed fallback. The maps depend on $N,q,L$, never on $s$ or the label. Their limiting targets are exactly those of §128, including $F$.

The retained states commute in the common $X$ basis. Their count laws have means $s+O(1/N)$ and $s+a+O(1/N)$. Counting and reverse uniform-string preparation give parameter-independent two-way input maps with uniform $O(1/N)$ error. Compose any decoder with these input and joint maps in either direction; contractivity gives (138.1) after taking the continuum supremum and the infimum over decoders. There is no multiplication by a number of support points, differentiation of an $h$-dependent decoder, or collapse of the spin record to a single support flag.

Finally $1/N=o(h_N^{2k})$ gives (138.2) from (131.1). If that scale separation is absent, (138.1) remains valid but by itself does not imply positive excess of that order above the limiting $d$.

## 139. Sources, attribution and outstanding scope

All new mathematical statements above are **repo-derived ordinary proofs**. The construction and coefficient sources are the supplied local theory notes, dated 3 December 2026. The review records are separate supplied Codex mathematical audits; model-family diversity, a Pro review and kernel acceptance are not inferred from their independent authorship. This editorial draft used the pinned repository's `theory-volume-template` and `codex-theory-ingest` instructions; it did not run intake or alter ledger state. No new literature search or priority claim is made. Classical Poisson, trace-duality and Chebyshev identities used here are proved in the text.

The companion manifest preserves complete input bytes and SHA-256 identities. Repository-relative destinations for these exact companions are:

- [Continuum theory](../next-petz-continuum-jet-theory-20261203/proof.txt), [higher-order coefficient](../next-petz-continuum-jet-theory-20261203/higher-order-coefficient.txt), [small-base note](../next-petz-continuum-jet-theory-20261203/sharp-small-base.txt), and [quartic/sextic note](../next-petz-continuum-jet-theory-20261203/sharp-fourth-order.txt): the continuum construction, necessary jets, strict-margin lemma, coefficient theorem and submitted examples.
- [Independent continuum proof](../next-petz-continuum-jet-independent-audit-20261203/proof.txt) and [verdict](../next-petz-continuum-jet-independent-audit-20261203/verdict.txt): rederivation and the saturated-trace counterexample described in §130.
- [Independent small-base proof](../next-petz-sharp-small-base-audit-20261203/proof.txt) and [verdict](../next-petz-sharp-small-base-audit-20261203/verdict.txt): exact base reduction, first-score coefficient and positivity sector; its finite conic hierarchy is not an additional theorem of this volume.
- [Independent coefficient proof](../next-petz-higher-order-coefficient-audit-20261203/proof.txt) and [verdict](../next-petz-higher-order-coefficient-audit-20261203/verdict.txt): strict-face kth coefficient, arbitrary quantum-channel lower bound and finite-cell centering. Its additional $q=2/3,m=13/20$ example is not included in this small publication.
- [Independent tail-Chebyshev proof and embedded verdict](../next-petz-tail-chebyshev-audit-20261203/proof.txt): all-decoder tail necessity, growing-base indices, full-source certificates for §§135–136, and the additional count-dependent separation of §137. That last construction is attributed to this audit, rather than the submitted quartic/sextic note.
- [Independent finite-grid proof](../next-petz-finite-support-grid-audit-20261203/proof.txt), especially §8: the actual faithful reference swap and parameter-independent two-way full-spin comparison used in §138. Its finite-grid superpolynomial theorem is not promoted to a continuum theorem.

The predecessor's §125 and earlier source attributions are preserved. The present draft supplies no Lean compilation, kernel receipt, frozen coverage or official formal acceptance. Its finite exact checker verifies coefficient prefactors, rational example bounds and the finite interpolation algebra; it does not certify the infinite-dimensional minima or replace the analytic tail proofs. The coefficients are exact attained variational specifications, without a claimed closed-form value or certified numerical optimizer.

**open 139.1 (Equality and feasibility frontier).** Remaining mathematical scope includes necessity or removal of the strict-reference qualification on general faces, a sharp exponent at every fixed $q,m$, optimal constants in all-decoder jet inequalities, the complete feasible-face classification and joint uniformity for moving parameters. The single separation in §137 does not close those gaps. No exact-floor extension to the boundary $f_q(u)=d$ is asserted: every result using $\sigma=d-f_q(u)>0$ retains that strict source condition. No ongoing Pro-derived second-order construction is included.

**open 139.2 (Unrestricted finite-loss equality).** The unrestricted ordinary finite-loss conjecture $C(2)=6$ remains open; these local ternary minimax statements do not resolve it.

## 追加锚（本行以下为增补区）
