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

## 140. Exact finite physical Petz reduction and signed pair floor

This batch appends to Continuation II after §139 at Theory commit `bc63161a8e7d867ec2f295b5c197951ac4fa5808` (Theory #249, merged and verified; its worktree was removed). The exact predecessor manuscript is `docs/develop/theory/ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_II.md`, Git blob `fcb8b724702e80df17a64f33b61b7c610127b5e8`, 44,334 bytes, SHA-256 `a95c103ab470e7b30871d373b698d5bf352c517de1b05e97b3a1b4dcb313acfe`. All predecessor bytes, numbering and historical statements remain intact. The new theorem advances the known-single-base equality question recorded in open 139.1; it does not remove any strict-reference hypothesis from the unknown-interval coefficient theorems. The main-repository reference pin is `a7207ff3c8e732eb6a72a3cb3a6dcce4658bc388`.

Throughout this batch, fix known $0<q<1$, $m>0$, and put

$$
a=-\log q,\quad t=q^2,\quad u=\frac{1+t}{2},\quad
v=\frac{1-t}{2},\quad \eta=\frac qu,\quad d=\sqrt{1-t^2},
\qquad c=e^{-2a/N},\quad b=1-\frac{2m}{N}-\frac1{N^2},\quad
\alpha=\sqrt{1-c^2}.
$$

All errors use the **full trace norm**; $P(z)=|z\rangle\langle z|$ denotes a rank-one operator. The pair floor is half the distance of the two recovered targets. Asymptotic statements fix $q,m$ first; constants may be chosen uniformly on compact subsets of $(0,1)\times(0,\infty)$.

**proposition 140.1 (Physical law and exact finite Schur experiment).** The source has flag blocks $(I+bX)/4$; the two actual references have blocks $(I+\alpha Z)/4,(I-\alpha Z)/4$ in opposite orders. Ordinary Petz for the same partial trace has returned blocks $(I+cbX\pm\alpha Z)/4$. Both references have retained marginal $I/2$. The original relative-entropy loss is exactly $2a/N$ per copy and $2a$ at $N$ copies. These states are faithful for sufficiently large $N$.

Common flag removal and a basis change identify the targets with the tensor powers of

$$
P=\frac{I+bZ}{2},\qquad R_+=\frac{I+cbZ+\alpha X}{2},\qquad R_-=ZR_+Z.
$$

Their retained inputs are exactly the count laws

$$
s_k=\operatorname{Bin}\!\left(N,\frac{1-b}{2}\right)(k),\qquad
r_k=\operatorname{Bin}\!\left(N,\frac{1-cb}{2}\right)(k),\qquad 0\le k\le N,
$$

with input $r$ for both recovered labels. Every decoder is equivalent on these inputs to normalized positive preparation rows. For every physical spin

$$
0\le L\le\lfloor N/2\rfloor,\quad n_L=N-2L,\quad
\nu_L=\binom NL-\binom N{L-1},\quad
T_L(H)=\nu_L(\det H)^L\operatorname{Sym}^{n_L}(H),
$$

where $\binom N{-1}=0$. Schur transformation followed by tracing multiplicity gives $T(H)$; attaching $I_{\nu_L}/\nu_L$ and inverting Schur restores each tensor-power target exactly and preserves Hermitian block-array trace norms. The total array dimension is $\lfloor(N+2)^2/4\rfloor$. In particular the physical minimax value $e_N$ is the attained finite SDP over real parity-invariant rows $A_{k,L}\ge0$, $\sum_L\operatorname{Tr}A_{k,L}=1$, with

$$
\begin{aligned}
S_L&=\sum_k s_kA_{k,L},&W_L&=\sum_k r_kA_{k,L},\\
Z_{0,L}&\ge\pm(T_L(P)-S_L),&Z_{1,L}&\ge\pm(T_L(R_+)-W_L),\\
\sum_L\operatorname{Tr}Z_{0,L}&\le e,&\sum_L\operatorname{Tr}Z_{1,L}&\le e.
\end{aligned}
$$

Every physical spin, including $n_L=0,1$, remains in this exact optimization.

Proof. The ordinary map multiplies each flag block by $2\sqrt{\sigma_j}$ on the two sides. Its off-diagonal factor is $c$; the scalar reference-log expectation is $-\log4+\log c$, giving loss $-\log c$. Conditional on a retained count, all ordered strings are uniform. In the Schur representation the tensor action is $(\det H)^L\operatorname{Sym}^{n_L}(H)\otimes I_{\nu_L}$, with $\nu_L$ obtained by subtracting consecutive weight dimensions. The stated channels therefore give exact equivalence. Reflection by $J_L=\operatorname{diag}((-1)^j)$ and real averaging reduce the preparation rows without increasing risk. The variational identity $\min_{Z\ge\pm H}\operatorname{Tr}Z=\|H\|_1$ proves the SDP. The complete calculation, explicit symmetric-power entries and attained spectral dual are in the [complete proof](../next-petz-equality-curve-publication-draft-20261203/complete-proof.txt), §§1–2.

**proposition 140.2 (Entire physical parity face).** In even/odd order write

$$
T_L(R_+)=\begin{bmatrix}D_L&B_L\\B_L^{\mathsf T}&C_L\end{bmatrix},
\qquad M_L=\operatorname{diag}(D_L,C_L),\qquad
B_L=V_LG_L,\quad G_L=(B_L^{\mathsf T}B_L)^{1/2}.
$$

Each nonempty odd sector has $G_L>0$, $V_L^{\mathsf T}V_L=I$, with distinct positive singular values. The exact pair floor is

$$
d_N=\frac12\|R_+^{\otimes N}-R_-^{\otimes N}\|_1
=2\sum_L\|B_L\|_*.
$$

A positive trace-one parity-invariant center $W$ has both recovered errors at most $d_N$ if and only if

$$
W_L=M_L+\operatorname{diag}(V_LY_LV_L^{\mathsf T},Y_L),\qquad
-G_L\le Y_L\le G_L,\qquad\sum_L\operatorname{Tr}Y_L=0.
$$

Both errors then equal $d_N$. Empty odd sectors have empty $Y_L$ and require $W_L=M_L$. Row positivity remains required. Let $\Gamma_N$ be the minimum source error over all pair-floor decoders, allowing every such center. Then $e_N=d_N$ if and only if $\Gamma_N\le d_N$.

Proof. The logarithm of a faithful $R_+$ has positive off-diagonal entry. Its symmetric-power generator is a Jacobi matrix with positive adjacent entries. All additive compounds have connected positive adjacent-move graphs; their exponentials have positive entries. Thus every ordered spin minor is positive. Cauchy–Binet and Perron–Frobenius give full column rank and simple positive singular values of $B_L$. The sign of the pair difference is $\left[\begin{smallmatrix}0&V_L\\V_L^{\mathsf T}&0\end{smallmatrix}\right]$, zero on its kernel. Equality in both trace-duality bounds forces the two differences to vanish on that kernel and have the corresponding sign supports. Commutation forces the displayed diagonal perturbation; its two sign restrictions are $G_L-Y_L\ge0$, $G_L+Y_L\ge0$. Trace normalization gives the total trace condition. The converse follows by summing these two positive traces. Compactness of finite row spaces proves the final minimum criterion. The complete proof, including the unused even space, is in §2 of the proof companion.

**proposition 140.3 (Strict negative signed pair coefficient).** At each fixed $q,m$ above,

$$
d_N=d+\frac{md}{N}\left[\sqrt{1-\left(\frac{2a}{\sinh(2a)}\right)^2}-1\right]+O(N^{-2}).
$$

The coefficient is strictly negative. The recovered length is $R=\sqrt{1-c^2(1-b^2)}$, not $b$; both actual spin laws are retained.

Proof. Put $r=cb/R$, $s=\alpha/R$. In a good spin block the two highest eigenvectors and their first descendants have cross Gram matrix $\left[\begin{smallmatrix}T&k\\-k&z\end{smallmatrix}\right]$, with $T=r^n$, $k=\sqrt n r^{n-1}s$, $z=r^n-(n-1)r^{n-2}s^2$. The half-norm derivative includes the kernel term and equals

$$
D+w_R\left[-D-\frac{k^2}{D}
+\sqrt{\left(1-\frac{k^2}{D^2}\right)^2-
\left(z-\frac{k^2T}{D^2}\right)^2}\right]+O(w_R^2),\qquad
D=\sqrt{1-T^2},\quad w_R=\frac{1-R}{1+R}.
$$

Averaging with the exact masses gives pure and descendant angular terms $+4amt^2/(dN)$ and $-4amt^2/(dN)$, respectively. Their cancellation gives the formula; $\sinh(2a)>2a$ fixes its sign. The complete bounded-rank kernel expansion, endpoint conventions and remainder proof are in §6 of the proof companion. This coefficient alone does not decide source feasibility.

## 141. Inclusive eventual finite-copy criterion at a known base

Write $\pi=\operatorname{Poi}(m)$, $\rho=\operatorname{Poi}(m+a)$ and

$$
x_*=\max\left\{\sum_{k\ge0}\pi_k f_k:0\le f_k\le1,\ 
\sum_{k\ge0}\rho_k f_k=u\right\},\qquad
F_q(x)=1-x+\sqrt{(1+x)^2-4\eta x}.
$$

The maximizing test fills the lower tail, randomizing only at its minimal cutoff; cumulative-atom cutoffs are included.

**theorem 141.1 (Equality is included, with an exact physical decoder).** For every fixed known $(q,m)\in(0,1)\times(0,\infty)$ there is $N_0(q,m)$ such that for all $N\ge N_0(q,m)$,

$$
e_N=d_N\quad\Longleftrightarrow\quad F_q(x_*)\le d.
$$

In particular, equality $F_q(x_*)=d$ eventually attains the **exact physical** pair floor. There are actual normalized positive rows, including all counts and spins, whose recovered average is exactly $M=(T(R_+)+T(R_-))/2$ and whose source error is

$$
\left\|T(P)-\sum_k s_k A_k\right\|_1
\le F_q(x_*)-\frac{c_1(q,m)}{\sqrt N}+\frac{C_1(q,m)}N,
\qquad c_1(q,m)>0.
$$

The same decoder serves the three fixed labels and their convex mixtures at this base. It may depend on $q,m,N$.

Proof. The monotone likelihood ratio $\pi_k/\rho_k=e^a(m/(m+a))^k$ gives the optimal lower-tail test. Since $\rho_0=q e^{-m}<q<u$, it always has $f_0=1$, $f_1>0$, including at cumulative atoms. Set $M_e=\Pi_eM\Pi_e$, $u_N=\operatorname{Tr}M_e$, $U=M_e/u_N$, $V=M_o/(1-u_N)$. Correct the test by scaling toward zero or mixing with one to make $\sum r_kf_N(k)=u_N$ exactly. Exact geometric spin spectra and binomial–Poisson coupling give $u_N=u+O(N^{-1})$, $\|f_N-f\|_\infty=O(N^{-1})$, and a baseline $A_k^0=f_N(k)U+(1-f_N(k))V$ with source error $F_q(x_*)+O(N^{-1})$.

In block $L=0$, let $E$ be the even sum of the two highest vectors, and let $F$ be the normalized negative residual of the even first-descendant difference orthogonal to $E$. Its source overlap tends to $\sqrt{aq}\,v/(u\sqrt{v+at/u})>0$. The first two positive spectral terms give the global order bound $U\ge C(P(E)+N^{-1}P(F))$. With $Q=|E\rangle\langle F|+|F\rangle\langle E|$ and sufficiently small fixed $\epsilon>0$, change only

$$
A_0=A_0^0+\frac\epsilon{\sqrt N}Q,\qquad
A_1=A_1^0-\frac{r_0}{r_1}\frac\epsilon{\sqrt N}Q.
$$

Their two-by-two determinants are nonnegative, all remaining supports stay positive, and $\operatorname{Tr}Q=0$. Recovered changes cancel exactly. The source gain is $\gamma Q$, where

$$
\gamma=\frac\epsilon{\sqrt N}\left(s_0-s_1\frac{r_0}{r_1}\right),\qquad
s_0-s_1\frac{r_0}{r_1}
=s_0\frac{p_r-p_s}{p_r(1-p_s)}\longrightarrow e^{-m}\frac a{m+a}>0.
$$

The source trace-norm derivative is strictly favorable. Its active even block is $\pi_0(P(\chi)-x_*P(E))$; the kernel compression of $Q$ is zero, and its derivative is $4\langle\chi,E\rangle\langle\chi,F\rangle/\sqrt{(1+x_*)^2-4x_*|\langle\chi,E\rangle|^2}>0$. A bounded three-dimensional active/kernel conjugation gives an $O(\gamma^2)$ remainder. This proves the source bound. It is below $d_N=d+O(N^{-1})$ when $F_q(x_*)\le d$. The pair triangle inequality gives exact optimality. The all-center lower bound in Theorem 142.1 excludes the floor eventually when $F_q(x_*)>d$. The complete exact positivity, Gram-sign, norm-kernel and remainder derivations are in §§3–7 of the proof companion and in both separately authored derivations cited in §143.

## 142. Sharp source-improvement scale over the entire pair face

**theorem 142.1 (Compact sharp scale, all centers).** For every compact $K\subset(0,1)\times(0,\infty)$ there are $c,C>0$ such that, uniformly for known $(q,m)\in K$ and sufficiently large $N$,

$$
F_q(x_*)-\frac C{\sqrt N}\le\Gamma_N
\le F_q(x_*)-\frac c{\sqrt N}.
$$

Consequently there are $0<c_{\rm in}<C_{\rm out}$ such that sequences remaining in $K$ attain $e_N=d_N$ eventually whenever $F_q(x_*)-d\le c_{\rm in}/\sqrt N$, and satisfy $e_N>d_N$ eventually whenever $F_q(x_*)-d\ge C_{\rm out}/\sqrt N$. The intermediate scaled window and the exact optimal leading source coefficient are undetermined.

Proof. The upper bound follows from Theorem 141.1 uniformly on $K$. For the lower bound take any pair-floor decoder, symmetrize, and write $S=\sum s_kA_k$, $W=\sum r_kA_k$. The decreasing exact likelihood ratio gives $S\le C_0W$ uniformly. Let $K_N$ project onto the highest even/odd vectors on good spins, zero on bad spins. The actual positive spectral tail and off-diagonal tail obey

$$
\operatorname{Tr}(I-K_N)M=O(N^{-1}),\qquad
\|Q_eB\|_1+\|BQ_o\|_1=O(N^{-1}).
$$

For every center from Proposition 140.2, $W\le M+\operatorname{diag}(VGV^{\mathsf T},G)$. Trace duality bounds its two excess tails by the two norms above. Thus $\operatorname{Tr}(I-K_N)S=O(N^{-1})$. The total trace constraint on $Y$ gives the exact level $\operatorname{Tr}\Pi_eW=u_N$ for every center, not just the midpoint.

A common qutrit channel maps the source highest vector to $\sqrt\eta E+\sqrt{1-\eta}F$ with $O(N^{-1})$ full-norm error. The positive-output tail estimate makes its image of $S$ within $O(N^{-1/2})$ of $xP(E)+(1-x)P(O)$, with $x=\operatorname{Tr}\Pi_eS$. Applying the same Poisson level correction to $f_k=\operatorname{Tr}\Pi_eA_k$ gives $x\le x_*+O(N^{-1})$. Contractivity and $-2<F_q'<0$ prove the lower bound. This argument permits all nonzero $Y_L$ and hence all nonmidpoint centers. Section 7 of the proof companion supplies the full channel, tail inequalities, uniform constants and window implications. It independently rederives and accepts the separate matched-source note in precisely this compact scope.

## 143. Exact proof companions, attribution and remaining scope

The [complete publication proof](../next-petz-equality-curve-publication-draft-20261203/complete-proof.txt) has SHA-256 `d8a5b77306306738815c4884a45c5706cd718d58fc3d5b15058fe571a77381b6`. Its §§1–2 prove the physical law, exact finite Schur reduction, finite spectral dual and complete parity face; §§3–5 prove the physical coherent construction; §6 proves the signed coefficient; §7 supplies the all-center lower bound and sharp scale.

The independently supplied derivations are [equality-curve attainment audit, proof.txt](../next-petz-equality-curve-attainment-audit-20261203/proof.txt), SHA-256 `7f6120b637ceb463143a3d93e859bb6c8e863ada8a1ae18046a0f6d051e1bf6a`, and [pair-floor correction audit, verdict.txt](../next-petz-pair-floor-correction-audit-20261203/verdict.txt), SHA-256 `0c031e87a8bf6b50eb0e49cbe96bb9144bf8cca28a52a9310a91c20d9bff4712`. Both establish equality attainment, separately, with actual positive midpoint rows; the latter also independently derives the parity face and signed coefficient. This batch's synthesis uses the first audit's global positive-corner construction. The original [equality-curve construction](../next-petz-finite-schur-boundary-20261203/equality-curve-attainment.txt) is attributed to its author, and is preserved unchanged with the [finite Schur proof](../next-petz-finite-schur-boundary-20261203/proof.txt), [parity-face proof](../next-petz-finite-schur-boundary-20261203/parity-face.txt) and [pair-coefficient proof](../next-petz-finite-schur-boundary-20261203/pair-floor-first-correction.txt).

The [matched-source-improvement note](../next-petz-finite-schur-boundary-20261203/matched-source-improvement.txt), SHA-256 `556e5ed6d158b72bafa6a9ba9d55be8bdff1ac5c6d32c69385e91f61d4e1436b`, is a separate scope: Theorem 142.1 is included after the all-center proof in §7 of this batch's companion. That extra lower bound is not represented as having been certified by the two supplied equality audits. Every preserved source byte, size, hash and destination is listed in [input-manifest.json](../next-petz-equality-curve-publication-draft-20261203/input-manifest.json). Historical unresolved remarks in those immutable notes describe their writing time.

These are repo-derived ordinary analytic proofs. Exact finite Schur representation formulas are standard representation theory; no fixed-interior LAN theorem is invoked at this moving physical boundary. The main-pin ordinary-Petz block identity supplies an existing implementation reference, not formal verification of the new optimization. No new literature priority or model-family diversity is claimed. Native intake, Lean/kernel acceptance, frozen coverage and official formal acceptance are not asserted by this local source delivery.

The external unrestricted ordinary Petz finite-loss conjecture $C(2)=6$ remains unresolved, as recorded in open 139.2. The exact optimal leading source coefficient, including existence and value of $\lim\sqrt N(F_q(x_*)-\Gamma_N)$, remains open. The smallest attaining $N$ is not determined. No uniformity is asserted as $q\to0,1$, $m\to0$ or $m\to\infty$; no moving sequence escaping compact subsets is covered by the compact scale theorem. The single known-base inclusive criterion leaves the earlier unknown-support interval problems and their strict-reference conditions intact.

## 追加锚（本行以下为增补区）
## 144. Unknown-support physical experiment and the one-copy boundary

This batch follows §143 at exact Theory dev commit `dfddc95a854ba8c743b7511ba319d58bf58fefc8`, the merge of [Theory #250](https://github.com/the-omega-institute/trureturing-source-theories/pull/250). The predecessor manuscript has Git blob `d166b78324b636a0e6522e1f62352e72bf444bef`, 60,694 bytes and SHA-256 `4137b0c929caf453b789365708a1dac72bbfb036b92797af6c9d4b845e99da3a`. Every earlier byte and claim is retained. In particular Theorem 141.1 includes equality for each fixed known support, with a decoder allowed to depend on that support; Theorem 142.1 retains its compact known-base scope. Here one decoder must work for several unknown supports at fixed known $q,N$. The new obstruction places no restriction on its source error.

Fix $0<q<1$ and an integer $N\ge1$. Put

$$
a=-\log q,\qquad c=e^{-2a/N},\qquad
\alpha=\sqrt{1-c^2},\qquad y=\alpha/2\in(0,1/2),\qquad
b(m)=1-\frac{2m}{N}-\frac1{N^2},\qquad
p(m)=\frac{1-cb(m)}2.
$$

A faithful support means $m>0$ and $|b(m)|<1$. Thus $p'(m)=c/N>0$, and its allowed image is contained in $((1-c)/2,(1+c)/2)$. Each interval below is a positive-width closed interval of these actual supports, or its image under $p$.

**proposition 144.1 (Exact support-independent reduction and pointwise floor).** In the flag-swapped ordinary Petz family of Proposition 140.1, the source blocks are $(I+bX)/4$ and the two references interchange $(I+\alpha Z)/4,(I-\alpha Z)/4$. Ordinary Petz returns $(I+cbX\pm\alpha Z)/4$. Common flag removal and a fixed basis change identify the joint targets with tensor powers of

$$
P(m)=\frac{I+b(m)Z}{2},\qquad
H_+(p)=\begin{bmatrix}1-p&y\\y&p\end{bmatrix},\qquad
H_-(p)=ZH_+(p)Z.
$$

The recovered retained inputs for both signs are exactly $\operatorname{Bin}(N,p)$; the source retained law is $\operatorname{Bin}(N,(1-b)/2)$. On the whole support set, every physical decoder reduces, without increasing the maximum of its two recovered errors at any support, to positive real parity-invariant Schur-array rows $A_0,\ldots,A_N$ with $\operatorname{Tr}A_k=1$ and

$$
W(p)=\sum_{k=0}^N\binom Nk p^k(1-p)^{N-k}A_k,\qquad
T_L(H)=\nu_L(\det H)^L\operatorname{Sym}^{n_L}(H),\quad
n_L=N-2L,\quad \nu_L=\binom NL-\binom N{L-1}.
$$

Here $0\le L\le\lfloor N/2\rfloor$ and $\binom N{-1}=0$. Every entry of $W$ and $T(H_+(p))$ is a polynomial of degree at most $N$, and $W(0)=A_0\ge0$ has trace one. All errors are full trace norms. The true pointwise recovered pair floor is

$$
d_N(m)=\frac12\|H_+(p(m))^{\otimes N}-H_-(p(m))^{\otimes N}\|_1
=\frac12\|T(H_+)-T(H_-)\|_1=2\sum_L\|B_L(p(m))\|_*.
$$

In the last expression $B_L$ is the even-to-odd corner of $T_L(H_+)$. The exact floor depends on the support; the limiting $d=\sqrt{1-q^4}$ from the predecessor is not substituted for it.

Proof. The retained reference is $I/2$, so the ordinary Petz block is $2\sqrt{\sigma_j}((I+bX)/2)\sqrt{\sigma_j}$, giving the displayed returned blocks. Conjugating the second flag by $X$ leaves the source fixed and makes each target a qubit with an independent fair flag. The subsequent fixed Hadamard basis change gives $P,H_\pm$. Their determinant is $c^2(1-b^2)/4>0$. The same faithful relative-entropy calculation as in §138 gives loss $-\log c=2a/N$ per copy, hence $2a$ at $N$ copies, also at small $N$ on the stated faithful domain.

Conditional on a retained count $k$, all ordered strings are uniform, independently of the parameter and label. Counting and uniform-string preparation are common exact channels. A decoder's image of the uniform count-$k$ state is its row $A_k$; any positive normalized rows conversely define a channel. The common Schur transform traces multiplicity, while its inverse attaches $I_{\nu_L}/\nu_L$ and restores every target exactly. It preserves Hermitian block-array norms. Conjugation by $J_L=\operatorname{diag}((-1)^j)$ swaps the two recovered targets. Averaging rows with this conjugation and then with their entrywise conjugates contracts their maximum error at every support. Preparing conjugate rows preserves positivity and does not require complex conjugation to be an output quantum channel. The target degree is $2L+n_L=N$. Finally the pair difference has corners $2B_L,2B_L^{\mathsf T}$, which proves the floor formula and agrees with Proposition 140.2. The same reduction works simultaneously for every support.

**proposition 144.2 (One-copy common witness).** At $N=1$, the rows $A_0=|e_0\rangle\langle e_0|$, $A_1=|e_1\rangle\langle e_1|$ give one physical decoder attaining both recovered pair floors at every faithful support.

Proof. Their output is $W(p)=\operatorname{diag}(1-p,p)$. Each difference from $H_\pm$ has eigenvalues $\pm y$, so each full-norm error is $2y=\|H_+-H_-\|_1/2$. Reattaching the fair flag gives the physical decoder. This witness asserts recovered-floor attainment, without a source-error bound.

## 145. Explicit finite support caps for every copy number at least two

**theorem 145.1 (All-center unknown-support cardinality bounds).** Fix $q,N$ as above and one physical decoder independent of $m$. The number of distinct faithful supports at which both recovered errors attain the true pointwise floor $d_N(m)$ is at most $3N/2$ for even $N\ge2$, and at most $2N$ for odd $N\ge3$. These are upper bounds; matching constructions are not asserted. Source error is unrestricted.

Proof. Reduce and average by Proposition 144.1. Attainment by the original decoder implies attainment by the same averaged rows, since the pair triangle inequality still bounds their maximum error below by $d_N(m)$. Write $T=T(H_+)$, $T'=T(H_-)$, $D=T-T'$, $S=\operatorname{sign}D$ (zero on its kernel), and $F=T-W$. At an attained support the nonnegative dual defects of $F$ and $D-F$ sum to zero. In fact

$$
\|F\|_1-\operatorname{Tr}(SF)
=\operatorname{Tr}((I-S)F_+)+\operatorname{Tr}((I+S)F_-).
$$

Thus $F_+,F_-$ are supported on the $+1,-1$ eigenspaces of $S$, respectively. In particular $F$ commutes with $S$ and vanishes on $\ker D$. This necessary condition holds for every center, including nonmidpoints.

For even $N=2\ell$, in the highest spin block use orthogonal symmetric products in the tensor inner product and set

$$
x=1-p,\quad z=p,\quad \delta=xz-y^2,\qquad
v(p)=(z e_0^2-x e_1^2)^\ell.
$$

Direct multiplication gives $\operatorname{Sym}^2(H_\pm)(z e_0^2-x e_1^2)=\delta(x e_0^2-z e_1^2)$. Multiplicativity on symmetric products therefore gives

$$
\operatorname{Sym}^N(H_\pm)v(p)=\delta^\ell(x e_0^2-z e_1^2)^\ell.
$$

Consequently $v(p)\in\ker D$, it has degree at most $\ell$, $v(0)=(-1)^\ell e_1^N$ has norm one, and $\|v(p)\|\le(z+x)^\ell=1$ on $[0,1]$ by norm contraction of symmetrization. Each attained support is a zero of the vector polynomial

$$
G(p)=W_{E,0}(p)v(p)-\delta^\ell(x e_0^2-z e_1^2)^\ell,
\qquad \deg G\le3\ell.
$$

Here $W_{E,0}$ is the even corner of the highest spin block. At $p=0$, the polynomial target has zero $e_1^N$ diagonal and sends $e_1^N$ to $y^N e_0^N$. If $G(0)=0$, positivity of $W_{E,0}(0)$ with that zero diagonal forces its entire $e_1^N$ column to vanish, contradicting the nonzero $e_0^N$ component. Hence a nonzero scalar component of $G$ has at most $3\ell$ roots. Injectivity of $p(m)$ gives the even cap.

For odd $N$, write in each block

$$
T_L=\begin{bmatrix}E_L&B_L\\B_L^{\mathsf T}&O_L\end{bmatrix},\qquad
W_L=\operatorname{diag}(W_{E,L},W_{O,L}),\qquad
X_L=W_{E,L}-E_L,\quad Y_L=W_{O,L}-O_L.
$$

At faithful $p$, every ordered minor of $\operatorname{Sym}^n(H_+)$ is strictly positive. Indeed $\log H_+=a_0I+b_0H_+$ with $b_0>0$. Its infinitesimal symmetric-power generator is tridiagonal with positive adjacent entries. In each increasing-subset exterior basis, its infinitesimal compound moves one occupied index one step into a vacancy with positive sign. The move graph is connected. After a scalar diagonal shift the generator is entrywise nonnegative, so its exponential is strictly positive. The exponential compound entries are exactly the ordered minors; the one-dimensional exterior cases are positive as well. The physical spin scalar $\nu_L(\det H_+)^L$ is positive. Since all $n_L$ are odd, their parity corners have equal sizes; the even-row/odd-column minor proves that every $B_L$ is square invertible. Write its polar decomposition $B_L=U_LG_L$ with $U_L$ orthogonal. Commutation with $S$ now implies $X_L=U_LY_LU_L^{\mathsf T}$, as in Proposition 140.2. In particular, at every attained support,

$$
h_L(p):=\operatorname{Tr}X_L-\operatorname{Tr}Y_L=0\quad(\text{all }L),\qquad
h_2(p):=\operatorname{Tr}X_{L_0}^2-\operatorname{Tr}Y_{L_0}^2=0,
\quad L_0=(N-3)/2.
$$

Their degrees are at most $N,2N$. More than $2N$ distinct supports make all these polynomial identities hold also at $p=0$. Only polynomials are evaluated there: no physical positivity of $H_+(0)$ or continuation of $U_L,S$ is assumed.

At this endpoint put $H=\left[\begin{smallmatrix}1&y\\y&0\end{smallmatrix}\right]$, $s_L=\operatorname{Tr}(E_L+O_L)$, $a_L=\operatorname{Tr}(E_L-O_L)$. The polynomial Schur identity gives $\sum_Ls_L=1$. Also

$$
a_L=\nu_L(-y^2)^L\operatorname{Tr}\operatorname{Sym}^{n_L}(ZH),\qquad
\operatorname{spec}(ZH)=\left\{\frac{1\pm\sqrt{1-4y^2}}2\right\}\subset(0,\infty).
$$

Thus $\operatorname{sign}a_L=(-1)^L$. The actual $Z^{\otimes N}$ acts as $(-1)^LJ_L$, so $\sum_L|a_L|=\sum_L(-1)^La_L=(\operatorname{Tr}ZH)^N=1$. This includes the determinant sign in every spin. With $t_L=\operatorname{Tr}X_L=\operatorname{Tr}Y_L$, endpoint row positivity forces

$$
t_L\ge\beta_L:=\max(-\operatorname{Tr}E_L,-\operatorname{Tr}O_L)=(-s_L+|a_L|)/2.
$$

Both sums $\sum t_L$ and $\sum\beta_L$ are zero, so equality holds in every block. In the symmetric-degree-three block $L_0$, tensor counting in weights $(0,2)$ and $(1,3)$ gives

$$
E=g\begin{bmatrix}1&\sqrt3y^2\\\sqrt3y^2&0\end{bmatrix},\qquad
O=g\begin{bmatrix}2y^2&0\\0&0\end{bmatrix},\qquad
g=\nu_{L_0}(-y^2)^{L_0}\ne0.
$$

Here $E$ is indefinite. If $g>0$, equality of the trace bound forces $W_O=0$, whence $Y=-O\le0$, while $X\ge-E$ has a positive eigenvalue. If $g<0$, it forces $W_E=0$, whence $X=-E$ has a negative eigenvalue, while $Y\ge-O\ge0$. But $h_{L_0}(0)=h_2(0)=0$ imply equal eigenvalue multisets of the two $2\times2$ matrices, since trace and squared trace determine their characteristic polynomials. Both cases contradict this. This proves the odd cap. The decisive block has spin $3/2$ and dimension four; no rank-three hypothesis is used.

## 146. Positive physical interval bounds and both Chebyshev arguments

For a common physical decoder $\mathcal D$ and a faithful interval $J=[m_-,m_+]$, define its recovered excess by

$$
\varepsilon_J(\mathcal D)=\sup_{m\in J}\left\{
\max_{\sigma\in\{+,-\}}\|\mathcal D(\rho_{r,m}^{(N)})-\Omega_{\sigma,m}^{(N)}\|_1-d_N(m)\right\}.
$$

Here $\rho_{r,m}^{(N)}$ and $\Omega_{\sigma,m}^{(N)}$ are the original retained recovered input and original joint returned targets. Proposition 144.1 identifies them exactly with the count and tensor experiments. Put $I=p(J)=[p_-,p_+]$, $Z_I=(p_-+p_+)/(p_+-p_-)>1$ and $C_j=T_j(Z_I)$, where $T_j(\cos\theta)=\cos(j\theta)$ is the Chebyshev polynomial. These finite positive constants may depend on $q,N,J$.

**lemma 146.1 (Exterior Chebyshev extrapolation).** Every real polynomial $f$ of degree at most $j$ satisfies $|f(0)|\le C_j\sup_I|f|$. The same inequality holds for the Euclidean norm of a real vector polynomial.

Proof. Affinely map $I$ to $[-1,1]$ and reflect its exterior point to $Z_I$. For $j\ge1$, normalize the supremum to one. If the endpoint value exceeded $T_j(Z_I)$ in modulus, adjust its sign and choose $0<\theta<1$ such that $\theta f(Z_I)=T_j(Z_I)$. Then $T_j-\theta f$ has alternating strict signs at the $j+1$ Chebyshev extrema, hence $j$ distinct roots in $(-1,1)$ and a further root at $Z_I$, impossible for degree at most $j$. Zero polynomials and $j=0$ are immediate. For vectors project onto the fixed unit direction of their value at zero and apply the scalar result.

**theorem 146.2 (Even-copy physical positive lower bound).** For even $N\ge2$, every common physical decoder satisfies

$$
\varepsilon_J(\mathcal D)\ge\frac{y^{4N}}{64C_{3N/2}^2}>0.
$$

Proof. Write $\varepsilon=\varepsilon_J(\mathcal D)$ and reduce/average, which keeps both errors at most $d_N(m)+\varepsilon$. With $F,D,S$ as in §145, the two dual defects now sum to at most $2\varepsilon$. For unit $w\in\ker D$, the defect of $F$ bounds $\langle w,|F|w\rangle$ by $2\varepsilon$. As a difference of density operators, $\|F\|_{\rm op}\le1$, so $F^2\le|F|$ and $\|Fw\|\le\sqrt{2\varepsilon}$. The explicit kernel in §145 therefore obeys $\sup_I\|G(p)\|\le\sqrt{2\varepsilon}\le2\sqrt\varepsilon$. Its degree is at most $3N/2$, so Lemma 146.1 gives $\|G(0)\|\le2C_{3N/2}\sqrt\varepsilon$.

Let $E_0=\|(W_{E,0}(0)-T_{E,0}(0))e_1^N\|=\|G(0)\|$. The target diagonal there is zero and the opposite corner is $y^N$. Positivity and trace at most one give $0\le W_{NN}(0)\le E_0$ and $|W_{0N}(0)|\le\sqrt{E_0}$. Thus $y^N\le E_0+\sqrt{E_0}$ and $E_0\ge y^{2N}/4$: for $E_0\le1$ use $E_0+\sqrt{E_0}\le2\sqrt{E_0}$, and for $E_0>1$ the claim is immediate. Combining these bounds proves the stated constant. This is the even Chebyshev proof with degree $3N/2$ in the physical tensor norm.

**theorem 146.3 (Odd-copy physical positive lower bound).** For odd $N\ge3$, take the endpoint matrices $E,O,g$ of §145 and put

$$
M_0=1+\|E\|_1+\|O\|_1
=1+|g|(\sqrt{1+12y^4}+2y^2),\qquad
\lambda=\frac{|g|}{2}(\sqrt{1+12y^4}-1)>0.
$$

Then every common physical decoder satisfies

$$
\varepsilon_J(\mathcal D)\ge
\min\left\{\frac{\lambda}{16\sqrt2 C_N},
\frac{\lambda^2}{8\sqrt2(8C_{2N}+2M_0C_N)}\right\}^{\!2}>0.
$$

Proof. Again reduce and average using the original $\varepsilon$. At each physical $p$, square invertibility from §145 makes $S^2=I$. Put $P_\pm=(I\pm S)/2$. The defect inequality gives

$$
\operatorname{Tr}(P_-F_+)+\operatorname{Tr}(P_+F_-)\le\varepsilon,
\qquad \|P_+FP_-\|_1\le\sqrt{2\varepsilon}.
$$

For the second inequality apply Hilbert--Schmidt Cauchy--Schwarz separately to the two positive parts, then scalar Cauchy--Schwarz to add them, using $\operatorname{Tr}|F|\le2$. In sign coordinates $\|[S,F]\|_1=4\|P_+FP_-\|_1$; in parity coordinates it is twice $\sum_L\|X_LU_L-U_LY_L\|_1$. Consequently

$$
\sum_L\|X_L-U_LY_LU_L^{\mathsf T}\|_1\le2\sqrt{2\varepsilon},\quad
\sum_L|h_L(p)|\le2\sqrt{2\varepsilon},\quad
|h_2(p)|\le4\sqrt{2\varepsilon}.
$$

The last estimate uses $\|X_L\|_{\rm op},\|Y_L\|_{\rm op}\le1$ at physical $p$ and trace duality applied to $(X-UYU^{\mathsf T})(X+UYU^{\mathsf T})$. Lemma 146.1 at degrees $N,2N$ gives, with endpoint signs $\sigma_L=\operatorname{sign}h_L(0)$ fixed independently of $p$,

$$
S_0:=\sum_L|h_L(0)|\le2\sqrt{2\varepsilon}C_N,\qquad
H_2:=|h_2(0)|\le4\sqrt{2\varepsilon}C_{2N}.
$$

For the first application use the single polynomial $\sum_L\sigma_Lh_L$, avoiding any factor for the number of spins. This is the odd Chebyshev extrapolation; only these scalar polynomials are extrapolated.

At zero set $t_L=(\operatorname{Tr}X_L+\operatorname{Tr}Y_L)/2$. The endpoint trace sums in §145 give $\sum t_L=\sum\beta_L=0$. Positivity implies $t_L\ge\beta_L-|h_L(0)|/2$, hence also $t_L\le\beta_L+S_0/2$. In block $L_0$ the parity state forced to be zero in the exact proof now has trace at most $S_0$. If $g>0$, $\lambda_{\max}(X)\ge\lambda$ and $\lambda_{\max}(Y)\le S_0$. If $g<0$, $\lambda_{\min}(X)\le-\lambda+S_0$ and $Y\ge0$. Thus the relevant ordered eigenvalues differ by at least $\lambda-S_0$ in either sign case.

For two $2\times2$ Hermitian matrices with traces $u,v$ and squared traces $r,s$, their eigenvalues are $(u\pm\sqrt{2r-u^2})/2$ and $(v\pm\sqrt{2s-v^2})/2$. Since $|u-v|\le S_0$, $|r-s|=H_2$ and $|u|+|v|\le M_0$, the inequality $|\sqrt A-\sqrt B|\le\sqrt{|A-B|}$ bounds either ordered eigenvalue discrepancy above by

$$
\frac{S_0+\sqrt{2H_2+M_0S_0}}2.
$$

If $\sqrt\varepsilon$ were below both displayed thresholds, then $S_0<\lambda/8$ and $2H_2+M_0S_0<\lambda^2/8$. The positivity lower bound would exceed $7\lambda/8$, while this spectral upper bound would be below $\lambda/2$, a contradiction. This proves the stated bound for the entire physical decoder class.

Both bounds also hold after taking the infimum over physical decoders. For each fixed $N\ge2$ and each stated interval this infimum is strictly positive. No source-error constraint, midpoint assumption, Poisson approximation, or interval width uniform in $N$ enters either proof.

## 147. Complete proof companions, acceptance and outstanding scope

The exact [even quadratic-kernel proof](../next-petz-finite-schur-boundary-20261203/quadratic-kernel-obstruction.txt) has 3,551 bytes, SHA-256 `0672d053a34364672687d2971538a32b6ed0ec68d7acf277fd2ac38caac9f2c3`. The exact [odd spectral proof](../next-petz-finite-schur-boundary-20261203/odd-support-spectral-obstruction.txt) has 9,802 bytes, SHA-256 `867b242f1902db4cab882aa194bab72b3fe3c4614e5b040afb819928766ed884`. The supplied independent [complete derivation and acceptance verdict](../next-petz-all-n-unknown-support-audit-20261203/audit-result.txt) has 21,679 bytes, SHA-256 `aad1f181d6249f725e752383980228d6f7b4ecfa9c934ddf99d3ed1575080d71`. That audit accepts both exact snapshots as ordinary mathematical results on their faithful domains: §§1–2 give the arbitrary-decoder physical reduction, §§3–5 the even and odd cardinality proofs including both determinant signs, §§6–8 both positive quantitative bounds with Chebyshev proofs, and §9 the one-copy witness. Its full proof and verdict are retained without extracting only the favorable conclusion.

The constructions and constants are attributed to those submitted proof notes; independent acceptance is attributed to the supplied audit. These are repo-derived analytic results, with no new literature-priority claim. The ordinary Petz definitions `partialTracePetz`, `petzBlocks` and `partialTracePetz_joint` in `D5/S3/Quantum/Recovery/BKMFlagRefinementPetz.lean` were read at exact main commit `a7207ff3c8e732eb6a72a3cb3a6dcce4658bc388`; they supply the faithful block convention, not a new formal verification of these results. Existing compound-matrix algebra is background; the ordered-minor argument needed here is proved above. The [input manifest](../next-petz-all-n-unknown-support-publication-draft-20261203/input-manifest.json) and [source/claim/byte handoff](../next-petz-all-n-unknown-support-publication-draft-20261203/source-claim-byte.json) preserve immutable identities and exact claim spans. No fresh worker, model-family diversity, Pro review, native intake, Lean/kernel acceptance, frozen coverage or official formal acceptance is asserted by this source delivery.

The known-support inclusive criterion of #250 and its true finite pair floors remain valid. A decoder chosen separately at each known support is distinct from the single unknown-support decoder quantified here. Sharp attainable support cardinalities, sharp interval-excess constants and rates as $N$ or interval width varies remain open. No singular-limit uniformity or exact optimal leading source coefficient is established. The unrestricted ordinary Petz finite-loss conjecture $C(2)=6$ remains open as in open 139.2. Historical unresolved remarks in the immutable proof notes and predecessor remain at their original bytes; this append advances precisely the all-$N\ge2$ recovered unknown-support obstruction stated here.

## 追加锚（本行以下为增补区）

## 148. Two-support rigidity after the all-copy cardinality bounds

This append follows [Theory #251](https://github.com/the-omega-institute/trureturing-source-theories/pull/251), merged at `23128213d7d4fe2b341ef52daae6a48bc9548211`, using exact read-only Theory dev `8f34b88162897031655613a6c3d0b5f0b73c450b`. The predecessor has 80,269 bytes and SHA-256 `d5bd158335c6ce3560a3129fe542558ae32a7f2659e4d44358167c7a92cd6533`. All predecessor bytes, claims, attribution and #251's existing bounds are retained. This batch sharpens the midpoint cap for every $N\ge2$, the arbitrary-center cap at $N=2$, and the moving-support rate at fixed $N=2$, then certifies three actual supports at $N=3$.

Use Proposition 144.1 with known fixed $0<q<1$, $N\ge2$, $c=q^{2/N}$, $y=\sqrt{1-c^2}/2$, $b=1-2m/N-1/N^2$, and $p=(1-cb)/2$. The exact faithful physical domain is

$$
0<m<N-\frac1{2N},\qquad
\frac{1-c+c/N^2}{2}<p<\frac{1+c}{2},\qquad
p'(m)=\frac cN,\qquad \det H_+(p)=\frac{c^2(1-b^2)}4>0.
$$

The reduced source is $P_b=\operatorname{diag}((1+b)/2,(1-b)/2)$ and the returned targets are $T_\pm(p)=H_\pm(p)^{\otimes N}$. The two returned retained inputs coincide, with $r_k(p)=\binom Nk p^k(1-p)^{N-k}$. The source retained law instead has parameter $(1-b)/2$. Every physical decoder, after common flag removal, gives arbitrary complex density rows $A_k$ and $W(p)=\sum_k r_k(p)A_k$; conversely count measurement and these preparations, with flag restoration, give an actual physical decoder. All errors use the full trace norm. Write $M=(T_++T_-)/2$ and $d_N(p)=\|T_+-T_-\|_1/2$. The prescribed-reference natural-log loss remains exactly $-\log c$ per copy and $-N\log c=-2\log q$ in total. No asymptotic loss replacement is made.

**theorem 148.1 (Sharp all-copy midpoint cap and likelihood gap).** One common decoder produces the actual midpoint at at most one faithful support, for every $N\ge2$; this cap is attained. At two distinct supports $p_1<p_2$, put $a_k=r_k(p_1)$, $b_k=r_k(p_2)$, $\lambda_k=b_k/a_k$, $z_k=\lambda_k-1$, $\ell_* =\max_k|z_k|$, $g=\min_{j\ne k}|z_j-z_k|$, $K_c=(4\ell_*+\ell_*^2)/g^2$ and $c_0=y^2(1-p_1)^{N-2}$. Every row decoder obeys

$$
\eta:=\max_i\|W(p_i)-M(p_i)\|_1\ge
\rho_c:=\left(\frac{\sqrt{K_c+4c_0}-\sqrt{K_c}}2\right)^2>0.
$$

Proof. Let $Q_j$ be computational-weight projections and $P_{jk}=\operatorname{Tr}(Q_jA_k)$, a column-stochastic matrix. Set $a'=Pa$, $b'=Pb$. The $\lambda_k$ are strictly increasing. Expanding the square gives

$$
\sum_{j,k}a_kP_{jk}(z_k-z_j)^2
=\sum_k a_kz_k^2-2\sum_j(b'_j-a'_j)z_j+\sum_j a'_jz_j^2.
$$

The right side vanishes at $a'=a,b'=b$. Weight measurement bounds both $\ell^1$ errors by $\eta$, so $\sum_k a_k(1-P_{kk})\le K_c\eta$. For $u=00\cdots0$, $v=110\cdots0$, at least one vector lies outside each $Q_k$; positive principal minors give $|(A_k)_{uv}|\le\sqrt{1-P_{kk}}$. Cauchy–Schwarz gives $|W(p_1)_{uv}|\le\sqrt{K_c\eta}$. But $M(p_1)_{uv}=c_0>0$, proving $\eta+\sqrt{K_c\eta}\ge c_0$ and the bound. At exact midpoint attainment at both supports the nonnegative square sum forces $P=I$. Positivity then gives $A_k=Q_kA_kQ_k$, contradicting the same nonzero midpoint entry. Constant preparation of $M(p_*)$ attains any one chosen support. This proof permits all complex rows. The uncentered estimate in attached proof.txt Theorem 1, with $K=(2\max\lambda+(\max\lambda)^2)/g^2$, remains valid as well.

**theorem 148.2 (Sharp two-copy arbitrary-center cap).** At $N=2$, a common physical decoder attaining both true recovered pair floors can do so at at most one faithful support. This is sharp. At any two fixed distinct supports its maximum recovered excess is at least $\rho_c^2/32$, using Theorem 148.1 at $N=2$. Source error is unrestricted in both cap assertions.

Proof. Simultaneously average all rows under $J=Z^{\otimes2}$; at every support the two resulting sign errors are equal and at most the original maximum. For $D=T_+-T_-$, its positive and negative projections $P_+,P_-$ each have rank one, are exchanged by $J$, and its kernel has dimension two. In the triplet basis the even-to-odd column is $\sqrt2 y(1-p,p)^\mathsf T$; the remaining singlet is in the kernel. For $F=T_+-W$, $S=\operatorname{sign}D$ (zero on the whole kernel), one has $\operatorname{Tr}F=0$, $\operatorname{Tr}SF=d_2$, and $\varepsilon=\|F\|_1-d_2\ge0$. The full dual defect, including its kernel coefficients, is

$$
\varepsilon=\operatorname{Tr}((I-S)F_+)+\operatorname{Tr}((I+S)F_-).
$$

For positive $B$ and a projection $Q$, Schatten Cauchy–Schwarz gives $\|B-QBQ\|_1\le2\sqrt{\operatorname{Tr}B\operatorname{Tr}((I-Q)B)}$. Apply it to the two parts of $F$ and set $F_0=P_+F_+P_+-P_-F_-P_-$. Since $\|F\|_1\le2$, $\|F-F_0\|_1\le2\sqrt{2\varepsilon}$. Rank one and parity imply that the norm of the parity average of $F_0$ equals $|\operatorname{Tr}F_0|\le\|F-F_0\|_1$. Therefore

$$
\|W-M\|_1\le4\sqrt{2\varepsilon}.
$$

Apply this at both supports and Theorem 148.1 to obtain the excess bound. Flag removal contracts every original error; attaching the flag gives exact physical constructions. Constant midpoint preparation attains one support. No source budget is imposed. The complete derivation is proof.txt Theorem 2 and review.txt §§1–4, including arbitrary complex outputs and the entire zero eigenspace.

## 149. Exact moving-support coefficient and the zero-coefficient branch

Fix $N=2$, $q\in(0,1)$ and an interior point $p_0$ of the actual physical interval above. Take $h\downarrow0$ with both $p_0\pm h$ admissible. Let $E_*(h)$ be the minimum, over one common decoder, of the maximum full-norm recovered excess over both signs and these two supports. Rows may depend on $h$; source error is unrestricted. This is a fixed-$q,p_0,N$ limit, with no uniformity toward a singular boundary. In $m$ coordinates these endpoints are $m_0\pm(2/q)h$.

Put $x=1-p_0$, $z=p_0$, $R^2=x^2+z^2$, $v=(z|00\rangle-x|11\rangle)/R$, $u=(|01\rangle-|10\rangle)/\sqrt2$, and $P_0=|v\rangle\langle v|+|u\rangle\langle u|=\operatorname{proj}\ker D(p_0)$. Evaluate $r_k,r'_k,M'$ at $p_0$.

**theorem 149.1 (Exact first-order coefficient and sharp alternative).** On the nonempty compact set of parity-invariant density rows with $\sum_k r_kA_k=M(p_0)$, define

$$
L(q,p_0)=\min_A\left\|P_0\left(M'-\sum_{k=0}^2r'_kA_k\right)P_0\right\|_1.
$$

Then $E_*(h)/h\to L$. If $L>0$, $E_*(h)=Lh+o(h)$; if $L=0$, $E_*(h)=\Theta_{q,p_0}(h^2)$. In particular the quadratic branch holds at $p_0=1/2$ and on an open neighborhood. At every fixed interior $p_0$, regardless of which branch applies,

$$
\liminf_{h\downarrow0}\frac{E_*(h)}{h^2}
\ge\frac{y^8}{32\kappa^2}>0,\qquad \kappa=4xz\max(x,z).
$$

Proof. Write $H(p)=D(p)/2$, $P(p)=\operatorname{proj}\ker D(p)$ and $C(p)=M(p)-W(p)$ after common parity averaging. The contraction $\operatorname{sign}D+\operatorname{sign}(PCP)$, acting on orthogonal supports, gives $\varepsilon(p)\ge\|P(p)C(p)P(p)\|_1$. Constant midpoint rows give $E_*(h)=O(h)$. Along minimizing rows for a lower-limit sequence, compactness and Theorem 148.2 force a subsequential limit with $W(p_0)=M(p_0)$. For the ambient matrix function $B_h(s)=P(p_0+s)C_h(p_0+s)P(p_0+s)$, uniformly bounded second derivatives give

$$
\|B'_h(0)\|_1\le E_*(h)/h+O(h).
$$

The two terms differentiating $P$ vanish in the limit because $C_h(p_0)\to0$. The remaining derivative limits to a feasible compressed moment, proving $\liminf E_*/h\ge L$. This permits arbitrary $h$-dependent rows, including $C_h(p_0)$ decaying more slowly than $h$.

For the reverse inequality fix minimizing rows, put $C_1=C'(p_0)$ and let $C_{\rm diag}$ be its three spectral diagonal blocks for $H(p_0)$, retaining the full rank-two zero block. Divide its off-diagonal blocks by the distinct spectral gaps to obtain skew-adjoint $K$ with $[K,H(p_0)]=C_1-C_{\rm diag}$. Conjugating the **moving** $H(p_0+s)+sC_{\rm diag}$ by $e^{sK}$ matches $H(p_0+s)+sC_1$ to $O(s^2)$. Recompress $C_{\rm diag}$ into the smooth spectral projections at $p_0+s$, changing the residual only by $O(s^2)$. Parity exchanges the rank-one positive and negative projections and fixes $C_{\rm diag}$, so their norm shifts cancel. The zero block contributes $|s|L+O(s^2)$. The same fixed rows therefore give $E_*(h)\le hL+O(h^2)$, even when those rows lie on the positive-cone boundary.

For the positive quadratic lower bound, apply Theorem 148.1 at $p_0\pm h$. Its likelihood quantities obey $\ell_*/h\to4/\min(x,z)$, $g/h\to2/(xz)$ and $hK_c\to\kappa$. Thus $\rho_c/h\to y^4/\kappa$, and Theorem 148.2 gives the displayed lower bound. At $p_0=1/2$, $L=0$, since constant midpoint rows have zero compressed derivative. Near it, put $B=d_v|v\rangle\langle v|+d_u|u\rangle\langle u|-(d_v+d_u)|o\rangle\langle o|$, where $o=(01+10)/\sqrt2$, $d_v=2xz(x-z)/R^2$, $d_u=x-z$. The rows $A_k=M(p_0)+(k/2-p_0)B$ are positive near the center, have trace one, and output $M(p_0)+(p-p_0)B$, so $L=0$. Complete ordinary proofs, including uniform derivative bounds and the moving-floor conjugation, are in centered-support-scale.txt §§1–4 and independent-scale-review.txt Parts I–II. No optimal quadratic leading constant is asserted.

## 150. Exact scalar description and certified boundary behavior

**proposition 150.1 (Scalar derivative region, including complex rows).** Set $\delta=xz-y^2$, $\tau=xz+y^2$, $a_v=2xz\delta/R^2$, $\beta=\delta(x-z)/R^2$, $\gamma=R^2-a_v$, and $\ell_k=k/z-(2-k)/x$. Then the exact coefficient is

$$
L=\min\left\{\left|\frac{2xz(x-z)}{R^2}-\sum_k\ell_k a_k\right|
+\left|(x-z)-\sum_k\ell_k u_k\right|\right\},
$$

where the minimum is over nonnegative $a_k,b_k,u_k$, $k=0,1,2$, satisfying

$$
\sum a_k=a_v,\quad \sum b_k=\gamma,\quad \sum u_k=\delta,\qquad
a_k+b_k+u_k\le r_k,\qquad \sum_k\sqrt{a_kb_k}\ge|\beta|.
$$

Proof. In basis $(v,e,o,u)$, $e=(x00+z11)/R$, the midpoint is $\left[\begin{smallmatrix}a_v&\beta\\\beta&\gamma\end{smallmatrix}\right]\oplus[\tau]\oplus[\delta]$. Average rows under qubit interchange; this preserves the midpoint and both kernel objectives and removes $o$–$u$ coherence. For $X_k=r_kA_k$, write its even block as $\left[\begin{smallmatrix}a_k&c_k\\\overline c_k&b_k\end{smallmatrix}\right]$ and its singlet mass as $u_k$. Positivity gives $|c_k|\le\sqrt{a_kb_k}$ and its remaining mass is $o_k=r_k-a_k-b_k-u_k\ge0$. Conversely the scalar conditions permit real $c_k=\beta\sqrt{a_kb_k}/\sum_j\sqrt{a_jb_j}$ when the denominator is nonzero, and all zero otherwise. These positive blocks and masses sum to $M$ and have traces $r_k$. Their two derivatives are $\sum\ell_ka_k$, $\sum\ell_ku_k$. This proves exactness without losing any original complex-row freedom.

**proposition 150.2 (Boundary coefficient and an additional feasibility obstruction).** Let $a=\min(x,z)<2y^2$, choose $j=0$ if $p_0>1/2$, $j=2$ if $p_0<1/2$, and suppose

$$
a_v+\delta\le r_j(1-\gamma),\qquad \beta^2\le a_vr_j\gamma.
$$

Then $L=(2y^2/a-1)/R^2$. These inequalities hold in a nonempty interior neighborhood of the upper physical faithful boundary. At $N=2$, as $p_0\uparrow(1+q)/2$, $L\to2q/(1+q^2)$. For the actual physical point $q=3/5$, $p_0=79/100$, $L=55000/70161$. The singlet-only condition does not characterize $L=0$: at $q=3/5$, $p_0=17/25$, its lower coefficient vanishes but $L>0$.

Proof. The score endpoints are $\ell_0=-2/x$, $\ell_2=2/z$. Nonnegativity bounds each derivative by these endpoints times its mass. Since $(d_v,d_u)=(2xz/R^2,1)(x-z)$ and $(a_v,\delta)=(2xz/R^2,1)\delta$, both outside-range deficits sum to $(2y^2/a-1)/R^2$. Place all $a_v,\delta,\beta$ in row $j$, take $b_k=r_k\gamma$ and $o_k=r_k(1-\gamma)-a_k-u_k$. The two stated inequalities give positivity and attain both score extremes. At the upper boundary $\delta\to0$, $\beta=O(\delta)$, $a_v=\Theta(\delta)$, while $r_j\gamma$ and $r_j(1-\gamma)$ tend to positive constants, proving the neighborhood assertion and limit. Exact substitution verifies the first rational example. At the second, $\delta=36/625$ and the desired derivative/mass ratio is exactly $\ell_0$. A zero objective would force all $v$ and $u$ mass into row zero and hence all $\beta$ there. Its necessary trace is at least $a_v+\delta+\beta^2/a_v=\delta/(2xz)=9/68>r_0=64/625$, a contradiction. Compactness gives $L>0$. Full derivations are independent-scale-review.txt Part III §§9–11; verify-certificate.py independently checks the scalar identities and both physical rational examples.

## 151. Three faithful supports with one actual three-copy decoder

**theorem 151.1 (Certified attainable lower bound three, with strict source slack).** At fixed $N=3$, $y=1/8$, $c=\sqrt{15}/4$, $q=c^{3/2}$, one common physical decoder attains both true recovered pair floors at all three supports

$$
p=\frac{97}{200},\ \frac12,\ \frac{103}{200},\qquad
m=\frac43-\frac9{50\sqrt{15}},\ \frac43,\ \frac43+\frac9{50\sqrt{15}}.
$$

Its actual source error at each support is at most $B_*=115277457/1000900000<3/25$, while

$$
d_3(97/200)=d_3(103/200)=\frac{4683+13\sqrt{592249}}{40000},\qquad
d_3(1/2)=\frac{47}{128}>\frac3{25}.
$$

All three floors exceed $367/1000$, so each source margin exceeds $247/1000$. The count rows are literal strictly positive $8\times8$ states, not just unnormalized spin arrays. This proves an attainable lower bound of three, not a cap of three.

Proof. Use the explicit rational $4\times6$ table in [three-support-proof.txt][tripleproof] §2, also in [three-support-certificate.json][tripledata], with denominator $199819838145800000$. Its coordinates multiply $(\Pi_0,\Pi_1,\Pi_2,\Pi_3,R_1/2,R_2/2)$, where $\Pi_j$ are normalized Dicke projections, $Q_j$ the full weight projections and $R_j=Q_j-\Pi_j$ has rank two for $j=1,2$. Each row sums to one and every mass exceeds $1/200$, proving $A_k>I_8/400$. Count and prepare these rows. They equal, without rounding, the rows in the supplied replay-three-support.py.

The complete proof companion §1 checks the exact faithful domain, fixed $q$, the original source and the per-copy loss. Its §3 multiplies the literal $H_+^{\otimes3}$ in an explicit orthonormal eight-vector basis, retaining both spin-$1/2$ multiplicities. Write its symmetric block as $\left[\begin{smallmatrix}E&B\\B^{\mathsf T}&O\end{smallmatrix}\right]$, $B=UG$, $G>0$, and its averaged row masses as $w$. Direct exact substitution gives

$$
\operatorname{diag}(w_0,w_2)-E=U\Xi U^{\mathsf T},\quad
\Xi=\operatorname{diag}(w_1,w_3)-O,\quad
w_4-2\delta(1-p)=w_5-2\delta p=s,\qquad \delta=p(1-p)-y^2.
$$

At each support $(G\pm\Xi)_{11}>1/20$ and $\det(G\pm\Xi)>1/500$; these follow by rational arithmetic and $769<\sqrt{592249}<770$. Also $|s|<2\delta y$. Rotation and the sum/difference transform split the full residual into $G-\Xi$, $-G-\Xi$, and two spectator blocks with eigenvalues $\delta y-s/2,-\delta y-s/2$. Its full norm is therefore exactly $2\operatorname{Tr}G+4\delta y=d_3(p)$. Parity fixes the center and exchanges the targets, proving equality at both signs. The nonzero midpoint even coherences show that these centers are not midpoints.

For the source use $B_k=Q_k/\binom3k$, whose binomial mixture at parameter $(1-b)/2$ is exactly $P_b^{\otimes3}$. The four commuting-row distances $\|A_k-B_k\|_1$ are calculated exactly in companion §4; their maximum is $B_*$. Convexity proves the claimed source bound for the same decoder. Restoring the fair flags and fixed unitaries preserves all these distances. The companion and independent [literal-matrix verifier][tripleverify] supply the complete ordinary and finite exact certificate, without a numerical eigenvalue or search assumption.

The supplied review.txt §5 and replay-three-copy.py certify a different earlier two-support example at $y=1/10$, $p=2/5,3/5$, with floor $\sqrt{651}/125+23/250$ and source bound $4123/22464$. Those exact results and their attribution are retained. The supplied review is not claimed to review this later three-support certificate. The latter is independently checked in this drafting pass from the supplied exact script and literal matrices. For the fixed $q$ in Theorem 151.1 the attained cardinality is at least three and at most six by #251's Theorem 145.1. No sharp $N=3$ or general $N\ge3$ arbitrary-center cap, classification of other triples, or interval attainment follows.

## 152. Exact companions, attribution and outstanding claims

The six dated supplied files are attached byte-for-byte: [proof.txt][rigidityproof], 6,184 bytes, SHA-256 `e45a8d0898d61c27e65b8130aae780664a503cd0a867c7b8379e5aea366e922e`; [centered-support-scale.txt][scaleproof], 10,984 bytes, `d3ac11c2e87d9acd66dc9182b6df6dbea50a53d8fa1d33230abc1463fcd02d18`; [review.txt][rigidityreview], 26,201 bytes, `c9841c926bbdf181d2d371dab34614b39c0048cdcfa4c73ba6465f302345c0e8`; [independent-scale-review.txt][scalereview], 24,894 bytes, `06ef5211d6903f7b2d0f84bcdcac5eb3d26aa66f3afddc96fb19423ad9629d69`; [replay-three-copy.py][tworeplay], 3,875 bytes, `2731e6240f642836c35b80833dca2067513420fd96ac88617a992465340e7da7`; [replay-three-support.py][threereplay], 3,680 bytes, `00edcb7c3816c67c383178762f9bb96305b321421033ec118f5057ec71866024`. The scale review's original filename was independent-scale-review/review.txt. The first two files supply the author proofs; the next two are the supplied independent ordinary mathematical reviews. Part III of the scale review supplies the scalar reduction and boundary examples, independently accepted here by their explicit proofs and rational checks. Earlier unresolved remarks in these immutable companions describe their writing time.

The new [three-support proof][tripleproof] has 9,077 bytes, SHA-256 `aa9e735edb4ef32b5aff84c112230efd37682f321071a142463d9c9b54cf725e`; its [literal table][tripledata] has 1,086 bytes, `35233fd07eb529da7a78fde82084c09f46e35d70ba99aba56836b1fde6cb7787`; its [independent exact verifier][tripleverify] has 7,144 bytes, `b0191c12001e9371432853348433284edf43499c5fdf3dd266e94e4e81090f84`. It imports neither supplied witness script. Both supplied replays also pass exact algebraic replay. Finite replay certifies the displayed witnesses; the all-parameter results depend on the ordinary proofs above and the specified complete companions.

These are repo-derived ordinary analytic results, without a literature-priority claim. The supplied proof/review pair and scale proof/review pair retain their separate authorship; the later three-support candidate is attributed to the supplied script. This append and its literal-matrix check were prepared by one drafting agent, using the repository's theory-volume-template and reading its native intake instructions; no new agent or review seat was created, and no model-family diversity or Pro endorsement is inferred. The main-source pin `90d8466173547e793adedfead10f9ae2b7375399` and the declaration-level scope in the complete reviews remain implementation background, rather than formal verification of the new claims. This draft performs no native ingestion, ledger mutation, Lean build, kernel acceptance, freezing or official formal acceptance.

Source error is unrestricted in §§148–150, including the exact rate theorem and its constructions. The strict actual source slack in §151 belongs to its explicit fixed-$q$, three-copy decoder. All small-$h$ constants fix $q,p_0$ and $N=2$ first; there is no joint $N,h$ rate or singular-limit uniformity. The unrestricted ordinary Petz conjecture $C(2)=6$, the sharp arbitrary-center support caps for general $N\ge3$, and the quadratic leading coefficient when $L=0$ remain open. The earlier compact known-base leading-source question in §143 remains open too. Copy number $N$ is not the argument of $C(2)$. This append is additive progress for [Requests #1285](https://github.com/the-omega-institute/trureturing-requests/issues/1285), preserving its existing [#251 progress record](https://github.com/the-omega-institute/trureturing-requests/issues/1285#issuecomment-7359527967).

[rigidityproof]: ../next-petz-two-support-rigidity-20261203/proof.txt
[scaleproof]: ../next-petz-two-support-rigidity-20261203/centered-support-scale.txt
[rigidityreview]: ../next-petz-two-support-rigidity-20261203/review.txt
[scalereview]: ../next-petz-two-support-rigidity-20261203/independent-scale-review.txt
[tworeplay]: ../next-petz-two-support-rigidity-20261203/replay-three-copy.py
[threereplay]: ../next-petz-two-support-rigidity-20261203/replay-three-support.py
[tripleproof]: ../next-petz-two-support-rigidity-20261203/three-support-proof.txt
[tripledata]: ../next-petz-two-support-rigidity-20261203/three-support-certificate.json
[tripleverify]: ../next-petz-two-support-rigidity-20261203/verify-certificate.py

## 追加锚（本行以下为增补区）

## 153. The sharp universal three-copy support cap

We use the ordinary Petz flag family and the exact count and Schur reductions of §§144–145. The universal three-copy cap follows from preparing one physical decoder across the four count rows. Theorem 151.1 gives the matching three-support decoder.

**Theorem 153.1 (Sharp universal three-copy support cap).** Fix $N=3$ and $0<q<1$ in the physical faithful domain of Proposition 144.1. One decoder, independent of the support, can attain both true pointwise recovered full-trace-norm floors at at most three distinct faithful supports. This upper bound allows arbitrary physical decoders and unrestricted source error. At $q=(\sqrt{15}/4)^{3/2}$, the common decoder of Theorem 151.1 attains three supports with strict source slack.

*Proof.* Use the reversible flag and count reductions, Schur compression, parity averaging and real-row averaging from §§144–145. Write $x=1-p$, $z=p$, $Y=y^2>0$, and $b_k=\binom{3}{k}x^{3-k}z^k$. Assume a common decoder attains both recovered floors at four distinct faithful $p$. At each exact support, dual saturation forces equal traces of the two same-parity deviations in each spin block. Every trace difference is polynomial of degree at most three, hence these identities hold everywhere. The total physical parity expectation becomes $(1-2p)^3$. Its Bernstein coefficients force row $k$ to have physical parity $(-1)^k$, since each row is positive and has trace one. The spin-$1/2$ trace difference is $2(xz-Y)(x-z)$. Its signed Bernstein coefficients are $(-2Y,2(1-Y)/3,-2(1-Y)/3,2Y)$, so the four complementary spin-$3/2$ row traces are $1-2Y,(1+2Y)/3,(1+2Y)/3,1-2Y$.

Encode a real symmetric $2\times2$ traceless corner by $(H_{00}-H_{11})/2+iH_{01}$. Its modulus is at most half the trace when $H$ is positive. Let $u_k$ encode the sole spin-$3/2$ corner in row $k$. Subtract the exact diagonal solution at $Y=0$ and divide by $Y$, so $v_k=(u_k-u_k^0)/Y$ with $u^0=(1/2,1/6,-1/6,-1/2)$. The row trace bounds give $\operatorname{Re}v_1\le1/3$ and $\operatorname{Re}v_2\ge-1/3$.

Put $t=p/(1-p)$, $j=i\sqrt{3}$, and $h_\pm(t)=1+t^2\pm(2j/3)t$. The actual right polar rotation of the spin-$3/2$ off-diagonal block acts on the traceless coordinates by $h_+/h_-$. This follows directly from that block's four entries, given in the accompanying proof. The two target corner perturbations, divided by $Yx^3$, are $E=(-t+j)(1+t)^2$ and $O=(1+jt)(1+t)^2$. Exact floor attainment therefore gives

$$
h_-(v_0+3t^2v_2)-h_+(3tv_1+t^3v_3)=h_-E-h_+O
$$

at each of the four positive odds $t_i$. With $e_l$ the elementary symmetric polynomials of these odds, take the remainders of the two sides modulo $Q(t)=t^4-e_1t^3+e_2t^2-e_3t+e_4$. This is a four-dimensional linear system. Let $D$ be the determinant of its coefficient matrix and $D_1,D_2$ the column-replacement determinants for $v_1,v_2$. The exact coefficient certificate in the companion verifies, on the entire positive orthant,

$$
F=e_1\operatorname{Re}\bigl((D_1-D/3)\overline D\bigr)
  -e_3\operatorname{Re}\bigl((D_2+D/3)\overline D\bigr)>0.
$$

The certificate expands in integer coefficients after computing the remainders over $\mathbb{Q}[j]$ with $j^2=-3$. It verifies symmetry and reciprocity with degree five in each odds variable. Inverting and permuting the odds reduces the check to zero, one or two odds below one. The substitutions $t_i=1+a_i$ or $t_i=(1+a_i)^{-1}$ clear positive denominators. For two ordinary and two reciprocal variables, ordering deviations and using cumulative nonnegative gaps gives three interleaving representatives. Each of the five final polynomial expansions has nonnegative integer coefficients and a positive constant. The [proof](../petz-three-copy-sharp-cap-20261203/proof.txt), [replay](../petz-three-copy-sharp-cap-20261203/replay-three-copy-cap.py), and [independent proof and replay](../petz-three-copy-sharp-cap-20261203/independent-audit.txt) give the complete substitution coverage.

Since $F>0$, the determinant $D$ is nonzero. Cramer's rule now writes $F/|D|^2=e_1(\operatorname{Re}v_1-1/3)-e_3(\operatorname{Re}v_2+1/3)\le0$, a contradiction. The upper bound holds for any four selected faithful supports, and the exact three-support physical decoder in Theorem 151.1 proves sharpness over $q$.

## 154. Sources and scope of the sharp bound

The preceding proof uses physical preparation rather than imposing a midpoint. It retains the common decoder quantifier and the same Schur multiplicities as §151. The upper bound holds for every fixed $q$ in the faithful family. The attaining example fixes the $q$ stated in Theorem 153.1. The independent check re-derived the corner matrices, the integer certificate and the physical $8\times8$ example. Higher-copy sharp caps and unrestricted ordinary Petz $C(2)=6$ remain open. The proofs are ordinary mathematical and exact algebraic evidence. Lean formalization remains open.

## 追加锚（本行以下为增补区）

## 155. The three-copy cap has one low-to-high transition

This batch appends to [Theory #256](https://github.com/the-omega-institute/trureturing-source-theories/pull/256), exact pushed head `af1a25b52f3ab915bd429f4e69a08cc2ed8a7aa0`, preserving all 105,937 predecessor bytes. It advances the three-copy attainment question left after §§151–154. Historical open remarks in those sections and the exact companions retain their writing-time meaning.

Fix the physical ordinary Petz family of Proposition 144.1 with $N=3$, $0<q<1$, $c=q^{2/3}$, $y=\sqrt{1-c^2}/2$, and $Y=y^2$. Write $b_{\rm src}=8/9-2m/3$ and $p=(1-cb_{\rm src})/2$. The exact physical faithful domain is

$$
0<m<\frac{17}{6},\qquad \frac12-\frac{4c}{9}<p<\frac12+\frac c2,
\qquad m=\frac43+\frac{3(p-1/2)}c.
$$

Both recovered retained laws are $\operatorname{Bin}(3,p)$; the actual source retained law is $\operatorname{Bin}(3,(1-b_{\rm src})/2)$. Put $T_\pm=H_\pm(p,y)^{\otimes3}$ and $d(p,y)=\|T_+-T_-\|_1/2$. Every error below is a full trace norm. Let $A(q)$ be the maximum number of distinct supports in this domain at which one common physical decoder attains both recovered errors exactly at $d(p,y)$. The decoder may depend on $q$ and its selected supports, and source error is unrestricted in this definition.

**Theorem 155.1 (Unique algebraic support-cap transition).** For every $0<q<1$, $A(q)\in\{2,3\}$, and $A(q)$ is nondecreasing. There is a unique real algebraic number

$$
0<q_{\rm cap}\le q_0:=\left(\frac{\sqrt{15}}4\right)^{3/2}<1
$$

such that $A(q)=2$ for $0<q<q_{\rm cap}$ and $A(q)=3$ for $q_{\rm cap}<q<1$. At $q_{\rm cap}$ the value is either two or three. For every $q\in[q_0,1)$, the same three probabilities $97/200,1/2,103/200$ admit one decoder with both recovered floors and strict actual source slack at every node. The exact value of $q_{\rm cap}$ and its endpoint inclusion have not been computed; §158 gives the explicit algebraic decision problem.

*Proof.* Theorem 153.1 gives $A(q)\le3$. Section 156 proves attainment of two at every faithful $q$ and excludes three on a nonempty initial interval. Section 157 transports recovered-floor attainment upward in $q$ and supplies the stated terminal interval, including its source comparison. The exact three-node feasibility set in §158 is semialgebraic in $c$ and is an upper interval, empty near zero and containing $\sqrt{15}/4$. Its unique lower endpoint $c_{\rm cap}>0$ is algebraic. Since $q_{\rm cap}^2=c_{\rm cap}^3$ with $q_{\rm cap}>0$, the asserted classification and algebraicity follow. Distinct nodes can coalesce in a limit, so no endpoint inclusion follows from compactness alone.

## 156. Two supports at every faithful q and the low-q upper bound

**Lemma 156.1 (Physical two-node attainment for every q).** For each fixed $0<q<1$ there exists $h_0(q)>0$ such that every $0<h<h_0(q)$ with $h<c/4$ admits one physical decoder attaining both recovered floors at $p=1/2\pm h$. There is no source-error restriction or uniform positive lower bound on $h_0$ as $q$ approaches a boundary.

*Proof.* Use the weighted Schur array $\operatorname{Sym}^3(H)\oplus2\det(H)H$ and real parity-invariant rows. At $p_0=1/2$ the midpoint has, in each top parity corner, large eigenvalue $L=(4-3c^2)/8$ and small eigenvalue $\mu=c^2/8$; each lower ordinal corner has mass $\nu=c^2/4$. The large projectors are

$$
P_E=\frac14\begin{pmatrix}1&\sqrt3\\\sqrt3&3\end{pmatrix},\qquad
P_O=\frac14\begin{pmatrix}3&\sqrt3\\\sqrt3&1\end{pmatrix}.
$$

Let $\beta=(1,3,3,1)/8$, $s_k=4k-6$, and take the positive probability laws

$$
\pi=(101/192,29/64,1/64,1/192),\qquad
\sigma=(5/96,29/32,1/32,1/96).
$$

Their score means are $-4$ and $-2$. In row $k$, allocate $\mu\pi_k/\beta_k$ and $\mu\pi_{3-k}/\beta_k$ to the small top even and odd projectors, and $\nu\sigma_k/\beta_k$ and $\nu\sigma_{3-k}/\beta_k$ to the two lower ordinal sectors. Split the remaining trace equally between $P_E$ and $P_O$. The allocated totals are $21c^2/32$ in the extreme rows and $25c^2/32$ in the middle rows. Thus all four rows are positive definite, trace one, for every $0<c<1$; restoring the lower multiplicity divides each lower mass by two.

Their Bernstein average $W$ equals the midpoint at $p_0$. With the actual polar rotation $U$ of §158, $U'(p_0)=0$ and $(E-UOU^{\mathsf T})'(p_0)=-c^2(I-P_E)$ in top spin; the lower ordinal difference has derivative $-c^2$. The allocated derivatives are $(-4\mu,4\mu)$ and $(-2\nu,2\nu)$, with zero large-sector derivatives, so these equations match exactly. Consequently $R=(W_E-E)-U(W_O-O)U^{\mathsf T}$ vanishes to second order at the center, in both spins.

At the two nodes correct the output corners by $-R/2$ and $U^{\mathsf T}RU/2$. Each correction preserves their combined trace and enforces the polar equality. Solving for corrections to rows 0 and 3 uses the Bernstein columns $(1-p)^3,p^3$; its determinant is $(1/2+h)^6-(1/2-h)^6$, of order $h$. The desired $O(h^2)$ output corrections therefore require only $O(h)$ trace-zero row corrections. For fixed $c$, the original rows and the center polar sign blocks are strictly positive, so positivity and both exact sign inequalities survive at sufficiently small $h$. The choice $h<c/4$ enforces the exact physical domain. These are common physical preparation rows. The [original construction][cap-two] and its [all-q allocation refinement][cap-allq] give the complete derivation.

**Lemma 156.2 (Uniform low-q exclusion of three recovered-floor supports).** There exists $q_{\rm low}>0$ such that $A(q)\le2$ for $0<q<q_{\rm low}$. The supports and decoder may depend arbitrarily on $q$, and source error is unrestricted.

*Proof.* If three exact nodes existed along $q_n\downarrow0$, they would all tend to $p_0=1/2$. After the common count, Schur, parity and real reductions, pass to limits of the four density rows. The two targets tend to the orthogonal projectors onto $|+++\rangle$ and $|---\rangle$, and the floor tends to one. The two projector measurements force the limiting center output into their span with diagonal entries $1/2,1/2$; an off-diagonal entry $r$ would give distance $\sqrt{1+4|r|^2}>1$ unless $r=0$. Positive center Bernstein weights then force every limiting row into that same rank-two span. Parity makes each row a mixture of its even and odd cat projectors $E_*,O_*$. Thus $W_E^0(p)=w(p)E_*$ and $W_O^0(p)=(1-w(p))O_*$, with $w(p_0)=1/2$.

For $u(H)=(H_{00}-H_{11})/2+iH_{01}$ and the $a,b_{\rm rot},E,O$ of §158, the exact top polar equations imply zeros at all three nodes of

$$
\begin{aligned}
D&=\operatorname{Tr}(W_E-E)-\operatorname{Tr}(W_O-O),\\
P&=(a-i b_{\rm rot})[u(W_E)-u(E)]-(a+i b_{\rm rot})[u(W_O)-u(O)].
\end{aligned}
$$

These are fixed-degree polynomials in $p$ with convergent coefficients. Apply Rolle's theorem separately to $D,\operatorname{Re}P,\operatorname{Im}P$. Their limiting second derivatives vanish at $p_0$, regardless of how fast the nodes coalesce. The target trace difference $(x-z)(x^2+z^2-2Y)$ has second derivative zero there, so $D''=0$ gives $w''(p_0)=0$. Also $a'=b_{\rm rot}'=0$ there, and terms involving their second derivatives multiply zero corner deviations. Hence $P''=0$ would require $u(E)''=e^{i\pi/3}u(O)''$ at $Y=1/4$. Direct differentiation gives $u(E)''=2$ and $u(O)''=-2$, a contradiction. Compactness proves the uniform initial exclusion. The exact [low-q proof][cap-low] and [independent review][cap-low-review] retain the arbitrary-decoder and coalescing-node details. Together with Lemma 156.1 this proves exact cap two for all sufficiently small positive $q$.

## 157. Upward transport and a terminal interval with strict source slack

**Proposition 157.1 (Monotonicity for the actual recovered-floor problem).** If one decoder attains both recovered floors at a finite set of physical faithful probabilities at $q_a$, then for every $q_a\le q<1$ one physical decoder attains both floors at those same probabilities. Its rows and the physical $m$ coordinates may change with $q$.

*Proof.* Write $Y_a=y(q_a)^2>0$, and let $A_k^a$ be reduced density rows. Let $R_k$ be the normalized computational weight-$k$ projections. Their exact array coordinates, in top even, top odd, lower ordinal even, lower ordinal odd order, are

$$
\begin{aligned}
R_0&=(\operatorname{diag}(1,0),0,0,0),&
R_1&=(0,\operatorname{diag}(1/3,0),2/3,0),\\
R_2&=(\operatorname{diag}(0,1/3),0,0,2/3),&
R_3&=(0,\operatorname{diag}(0,1),0,0).
\end{aligned}
$$

Set $\lambda=Y/Y_a$ and prepare $A_k(y)=(1-\lambda)R_k+\lambda A_k^a$. Increasing $c$ enlarges both ends of the exact physical interval, so all old $p$ remain admissible. At fixed $p$ the target same-parity corners are affine in $Y$ and the Bernstein weights are unchanged. The $R_k$ reproduce those corners at $Y=0$. Therefore both corner deviations scale exactly by $\lambda$, preserving polar equality.

Put $t=xz$, $B_1=\left[\begin{smallmatrix}\sqrt3x^2&0\\2t&\sqrt3z^2\end{smallmatrix}\right]$ and $C=\left[\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right]$. The actual top off-block is $B=yB_1+y^3C$ and $G=U^{\mathsf T}B>0$. At every faithful node $Y<t$,

$$
\frac{d}{dy}\frac{G(y)}{y^2}
=-\frac{U^{\mathsf T}(B_1-YC)}Y.
$$

The matrix $U^{\mathsf T}(B_1-YC)$ is symmetric, has trace $\ell=\sqrt{a^2+b_{\rm rot}^2}>0$, and determinant $(3t-Y)(t+Y)>0$. Thus the derivative is negative definite. Separately, the actual off-block determinant is $\det B=y^2(t-Y)(3t+Y)>0$. These are different determinants. In the weighted lower spin, $G=2(t-Y)y$ and $(G/y^2)'=-2t/y^2-2<0$. Hence $G(y)\succeq\lambda G(y_a)$ in both spins. The old inequalities $G(y_a)\succeq\pm D_O(y_a)$ therefore imply $G(y)\succeq\pm D_O(y)$ for the scaled deviations. The exact face test of §158 proves the claim. This argument transports recovered-floor attainment only; an arbitrary source-error bound does not follow because the source count law changes. The [transition companion][cap-transition] supplies the complete construction.

**Corollary 157.2 (Three-node terminal interval with strict actual source slack).** For every $q\in[q_0,1)$ there is a decoder common to $p=97/200,1/2,103/200$ with both recovered floors and strict source slack at each node.

*Proof.* In Proposition 157.1 use the exact rows of Theorem 151.1 at $y_a=1/8$, $Y_a=1/64$. All three $p$ remain strictly physical. The $R_k$ reconstruct every actual source exactly. The certified rowwise bound $B_*=115277457/1000900000<3/25$ therefore gives source error at most $\lambda B_*$ under every actual source count law, whereas the recovered floor is at least $\lambda d(p,1/8)$. Each old floor exceeds $367/1000$, so the source margin exceeds $(247/1000)\lambda>0$. This margin may tend to zero as $q\uparrow1$; $q=1$ is excluded. The exact [interval proof][cap-interval] and its [independent audit][cap-interval-review] establish this source comparison without substituting recovered input weights for source weights.

## 158. Explicit real-algebraic decision problem for the endpoint

For clarity, here is a complete feasibility predicate $\Phi(c)$ on $0<c<1$. Existentially quantify $y>0$ with $4y^2+c^2=1$, three nodes

$$
\frac12-\frac{4c}{9}<p_1<p_2<p_3<\frac12+\frac c2,
$$

and four real Schur rows $A_k=(E_k,O_k,e_k,o_k)$, $k=0,1,2,3$, subject to the actual row conditions

$$
E_k,O_k\in\operatorname{Sym}_2(\mathbb R),\quad E_k,O_k\succeq0,\quad
e_k,o_k\ge0,\quad \operatorname{Tr}E_k+\operatorname{Tr}O_k+e_k+o_k=1.
$$

The lower entries are in the ordinal order of $2\det(H)H$; physical parity differs there by an overall minus sign, which has no effect on conjugation. Reattaching the multiplicity state $I_2/2$ gives physical $8\times8$ rows. For each node set $x=1-p$, $z=p$, $t=xz$, $\delta=t-Y$, and form $W_E,W_O,w_e,w_o$ by averaging these four row components with $\binom3k x^{3-k}z^k$. The actual target data are

$$
\begin{aligned}
E&=\begin{pmatrix}x^3&\sqrt3xY\\\sqrt3xY&xz^2+2zY\end{pmatrix},&
O&=\begin{pmatrix}x^2z+2xY&\sqrt3zY\\\sqrt3zY&z^3\end{pmatrix},\\
B&=\begin{pmatrix}\sqrt3x^2y&y^3\\2t y+y^3&\sqrt3z^2y\end{pmatrix},&
(E_{\rm low},O_{\rm low},B_{\rm low})&=(2\delta x,2\delta z,2\delta y).
\end{aligned}
$$

Introduce $\ell>0$ with $\ell^2=a^2+b_{\rm rot}^2$, where $a=\sqrt3(x^2+z^2)$, $b_{\rm rot}=2t$, and $M=\left[\begin{smallmatrix}a&-b_{\rm rot}\\b_{\rm rot}&a\end{smallmatrix}\right]$. Then $U=M/\ell$ is the actual right polar factor. Put $D_E=W_E-E$, $D_O=W_O-O$, $d_e=w_e-2\delta x$, and $d_o=w_o-2\delta z$. At each of the three nodes impose

$$
\ell^2D_E=MD_OM^{\mathsf T},\qquad
M^{\mathsf T}B-\ell D_O\succeq0,\qquad M^{\mathsf T}B+\ell D_O\succeq0,
\qquad d_e=d_o,\qquad 2\delta y\pm d_o\ge0.
$$

Every $2\times2$ PSD test, including each row test, means both diagonal entries are nonnegative and the determinant is nonnegative. All variables are real; $\sqrt3$ may equivalently be a quantified constant $s>0$, $s^2=3$. Thus this is a finite polynomial equation-and-inequality problem over real algebraic numbers, with no hidden norm or optimization oracle. All denominator clearings use positive $\ell$ or $\ell^2$. The strict physical node inequalities imply $\delta>0$ and retain $m>0$, not just the wider determinant-only interval.

The constraints are necessary and sufficient. Count sufficiency and common Schur, parity and real averaging preserve feasibility for arbitrary physical complex decoders. In each spin the exact full-norm face condition is $D_E=UD_OU^{\mathsf T}$ and $G\succeq\pm D_O$, $G=U^{\mathsf T}B$. Rotating the even corner and taking the sum/difference basis splits the error into $G-D_O$ and $-(G+D_O)$, with scalar counterparts below. The resulting full norm is $d(p,y)=2\operatorname{Tr}G+4\delta y$ for each sign. Trace one is supplied by the rows. In particular, no row PSD condition, multiplicity, sign-block boundary, or distinct-support condition is discarded.

Real quantifier elimination of $\Phi(c)$ yields its one-variable upper interval. Equivalently, determine the unique $0<c_{\rm cap}<1$ satisfying

$$
\forall c\,(0<c<c_{\rm cap}\Rightarrow\neg\Phi(c)),\qquad
\forall c\,(c_{\rm cap}<c<1\Rightarrow\Phi(c)).
$$

Algebraic root isolation determines that endpoint, and evaluating $\Phi(c_{\rm cap})$ decides whether $A(q_{\rm cap})=3$ or $2$; recover $q_{\rm cap}>0$ from $q_{\rm cap}^2=c_{\rm cap}^3$. This is the explicit decision problem, not an executed quantifier elimination or a computed endpoint. Source inequalities are deliberately absent from $\Phi$: Theorem 155.1 classifies the recovered-floor cap.

## 159. Independent low-q obstruction when the source is also bounded

**Corollary 159.1 (Source obstruction under every actual source count law).** There exists $q_{\rm src}>0$ such that for $0<q<q_{\rm src}$ even one faithful support cannot admit a physical decoder with both recovered errors equal to their floor and actual source error at most that floor. This threshold need not be $q_{\rm cap}$ or $q_{\rm low}$.

*Proof.* Along any hypothetical sequence $q_n\downarrow0$, the one-node midpoint limit used in Lemma 156.2 forces every limiting row into the span of the normalized even and odd cat vectors, each of which has amplitude $1/2$ on its four computational words. Let $\Pi$ be the rank-two projection onto this span. Every row has limiting $\Pi$ mass one, so every convex mixture of those rows has limiting $\Pi$ mass one, uniformly over its mixing law. This applies to each actual source count law $\operatorname{Bin}(3,(1-b_{{\rm src},n})/2)$, even when $b_{{\rm src},n}$ tends to a nonzero value or a faithful-domain boundary. Every computational diagonal of $\Pi$ is $1/4$, so $\operatorname{Tr}(\Pi P_b^{\otimes3})=1/4$ for every $-1\le b\le1$. The two-outcome measurement $(\Pi,I-\Pi)$ gives limiting full source norm at least $2(1-1/4)=3/2$, contradicting the recovered floor's limit one. The reductions contract source error too. This proves a uniform small-$q$ exclusion, separately from the source-unrestricted cardinality theorem; $3/2$ is a limiting bound, not a claimed finite-$q$ formula. See [proof.txt][cap-low] and [review §7][cap-low-review].

## 160. Exact companions, attribution and verification boundary

The nine complete supplied snapshots are retained byte-for-byte under [petz-three-copy-cap-transition-20261203](../petz-three-copy-cap-transition-20261203/). The following SHA-256 identities distinguish author proofs from independent audits; the packet's input manifest also records their original paths and byte lengths.

| Exact companion | SHA-256 |
| --- | --- |
| [Interval proof][cap-interval] | `816c37f4e5647ff04287df5585b543f13ce15b9cc0fba44f94938abd37456bed` |
| [Low-q proof][cap-low] | `4259b1742482b2145bb686c8bf71372059396aae5df048b0dbaf3ad05f18aef7` |
| [Original two-node construction][cap-two] | `b999995b4ad13c5e8bd89164e60ac14392a402454e690d8ba007917eff9d74f6` |
| [All-q two-node refinement][cap-allq] | `1081ca850d971eeb76c32f725fdcb6847143c39f5efbde4a95a9cd3d28f4a5fc` |
| [Single-transition proof][cap-transition] | `8acab118f8edba9c9b14f1b61b9fe5e94e7df7a7d2d32bb0a8c82e647fdbe31e` |
| [Interval audit][cap-interval-review] | `e91c9fd561b2ef5ed52f11fe819e9a19e6eddf868bf6e3f42d7a840ed138c2d5` |
| [Low-q and original two-node audit][cap-low-review] | `b9425518a72141974f88d7ccb44cdfd812f65939a1b6c2371b36fa1c2c2048e1` |
| [All-q allocation audit][cap-allq-review] | `14df35e22c900db71fb84a7f6ea9dc671cdeca3a9203aa0246fcfbcf6dcff1a5` |
| [Transition audit][cap-transition-review] | `7c07e4978a4d516067dc9c278f26613afecbc5247627b24494c3559f1109e185` |

The mathematical constructions are attributed to the five supplied author notes. The four supplied independent reviews approve, respectively, interval attainment with source slack; low-$q$ cardinality, two-node attainment and the separate source exclusion; the all-$q$ allocation (§2); and the single transition (§1). These are separate ordinary analytic judgments, not a new consensus or model-diversity claim. The all-$q$ audit's overall rejection concerns an out-of-packet centered $N=1$ scope statement, not its approved two-node result. Full audits are retained without extracting only favorable passages; their other subjects do not add claims or proof suites to this packet.

For exactness, §157 distinguishes $\det B=y^2(t-Y)(3t+Y)$ from $\det[U^{\mathsf T}(B_1-YC)]=(3t-Y)(t+Y)$. The latter factors occur in the transition audit's line for $\det B$; the actual off-block has the former factors. Both are positive on the stated domain, so the monotonicity proof and classification are unaffected. The original audit bytes remain unchanged. Earlier unresolved closing remarks in the low-$q$ and two-node notes are advanced by the later supplied results, rather than edited retrospectively.

This is repo-derived ordinary mathematics, with no literature-priority claim. Skill context is the caller's `consensus-rnd:sshx` implementation carrier, using the local Theory volume template and intake instructions read-only. One Codex drafting seat assembled this append serially from the supplied proofs and independent terminal audits; no nested worker or fresh review seat was created, no new Pro call was made, and no Pro approval is inferred. The reviews identify their own exact main-repository Petz-definition pins, including `104ced6408e43bb25088d8a7e7a77d17202adc35`, and Theory #251's physical reduction. Those reads supply implementation context, not a Lean proof of the new statements. The exact certificates for §§151 and 153 remain the predecessor's dependencies and attribution.

This local draft performs no ingestion, build, Git write, remote write, Lean/kernel verification or freezing. No new native ATOM IDs, integration commit or formal acceptance are claimed. The inherited [Requests #1285](https://github.com/the-omega-institute/trureturing-requests/issues/1285) queue, including its [#251 progress record](https://github.com/the-omega-institute/trureturing-requests/issues/1285#issuecomment-7359527967) and [#256 progress update](https://github.com/the-omega-institute/trureturing-requests/issues/1285#issuecomment-7361872359), remains open. The exact endpoint and endpoint inclusion, higher-copy sharp caps, the earlier unresolved leading coefficients and unrestricted ordinary Petz $C(2)=6$ remain outstanding. Source-constrained cap classification away from the stated low-$q$ exclusion and high-$q$ witness is not supplied. The separate quartic, cubic and coherent/Gaussian suites are outside this append. Mathematical scope belongs to the user and integration to the caller.

[cap-interval]: ../petz-three-copy-cap-transition-20261203/three-support-interval-attainment.txt
[cap-low]: ../petz-three-copy-cap-transition-20261203/low-q-three-support-obstruction/proof.txt
[cap-two]: ../petz-three-copy-cap-transition-20261203/low-q-three-support-obstruction/two-support-attainment.txt
[cap-allq]: ../petz-three-copy-cap-transition-20261203/low-q-three-support-obstruction/all-q-two-support-attainment.txt
[cap-transition]: ../petz-three-copy-cap-transition-20261203/low-q-three-support-obstruction/single-algebraic-cap-transition.txt
[cap-interval-review]: ../petz-three-copy-cap-transition-20261203/interval-and-stability-referee/review.txt
[cap-low-review]: ../petz-three-copy-cap-transition-20261203/low-q-three-support-obstruction/review/review.txt
[cap-allq-review]: ../petz-three-copy-cap-transition-20261203/low-q-excess-and-centered-referee/review.txt
[cap-transition-review]: ../petz-three-copy-cap-transition-20261203/transition-and-gaussian-referee/review.txt

## 追加锚（本行以下为增补区）

## 161. Strict Hermite contact lifts to physical three-support attainment

This batch follows §160 at merged Theory `dev` revision `8e367882dc2c5353d4f458d5bf800d5b3312bcee` (Theory #258). All predecessor bytes, numbering, attribution and writing-time statements remain unchanged. The threshold $q_*$ below is $q_{\rm cap}$ of Theorem 155.1. The exact threshold and its endpoint inclusion remain open.

Use the actual ordinary Petz family of §§155 and 158, with $N=3$, $0<q<1$, $c=q^{2/3}$ and $y=\sqrt{1-c^2}/2$. Its literal physical faithful interval is

$$
I_c=\left(\frac12-\frac{4c}{9},\frac12+\frac c2\right),
\qquad 0<m<\frac{17}{6},\qquad
m=\frac43+\frac{3(p-1/2)}c.
$$

There are four normalized real parity-reduced Schur preparation rows. Their lower-spin coordinates are total multiplicity masses: the physical lift divides each such mass by two, restoring the two identical low-spin copies. In each spin write

$$
F=(W_E-E)-U(W_O-O)U^{\mathsf T},\qquad
Z=W_O-O,\qquad G=U^{\mathsf T}B.
$$

Here $U,E,O,B$ are the literal matrices of §158; $U=1$ in the scalar low spin. The physical face criterion is $F=0$ and $G\pm Z\succeq0$ in both spins, together with the actual row positivity and trace-one constraints. Every error is a full trace norm and $d(p,y)=\|T_+-T_-\|_1/2$ is the recovered floor. One decoder serves both labels and all chosen supports.

**Theorem 161.1 (Strict physical Hermite lifting).** Fix $c\in(0,1)$. Let different centers $r_i\in I_c$ have positive integer multiplicities $m_i$ summing to three. Suppose four trace-one preparation rows are positive definite, $F^{(k)}(r_i)=0$ for $0\le k<m_i$ in both spins, and both sign slacks $G\pm Z$ are positive definite at every center. Then every sufficiently close placement of three distinct faithful nodes, with $m_i$ nodes near $r_i$, admits one physical decoder attaining both recovered floors at all three nodes. The corrections to its four rows tend to zero as the nodes approach their centers, without a spacing-ratio assumption.

*Proof.* In each spin prescribe analytic output corrections

$$
R_E(p)=-F(p)/2,\qquad R_O(p)=U(p)^{\mathsf T}F(p)U(p)/2.
$$

They enforce equality exactly and preserve the combined spin trace. Their derivatives through order $m_i-1$ vanish at $r_i$. Interpolate each entry of the combined correction array at the distinct nodes $u_1,u_2,u_3$ by

$$
Q(p)=R(u_1)+R[u_1,u_2](p-u_1)
+R[u_1,u_2,u_3](p-u_1)(p-u_2).
$$

Divided differences extend continuously through every partially repeated configuration. The first difference is an average of $R'$, and the second is the integral of $R''$ over the unit two-simplex with its ordinary area measure; at a triple collision its value is $R''(r)/2$. The limiting degree-at-most-two interpolant has the zero Hermite data at the centers. Uniqueness follows because the difference of two such interpolants is divisible by $\prod_i(p-r_i)^{m_i}$, of degree three. Thus the limiting polynomial is zero, even for arbitrarily uneven spacings. Equivalently, pass the Newton form to the limit and use entrywise Rolle within each cluster.

For $Q=C_0+C_1p+C_2p^2$, its cubic Bernstein row corrections are

$$
C_0,\quad C_0+C_1/3,\quad
C_0+(2C_1+C_2)/3,\quad C_0+C_1+C_2.
$$

All tend to zero. The combined trace polynomial vanishes at three distinct nodes and has degree at most two, so every row correction has trace zero. Strict row positivity and the sign slacks persist by continuity. Equality is exact at the new nodes, so the physical face criterion gives both original full-norm floors. This is an interpolation of actual decoder rows, including the weighted lower spin. See the [author proof][endpoint-hermite] and [independent audit][endpoint-hermite-review].

**Corollary 161.2 (One singular row may be fixed).** Theorem 161.1 remains valid if any one row is merely PSD and is held exactly unchanged, while the other three rows and all center sign slacks are positive definite. In particular the entire kernel of the fixed row is preserved.

*Proof.* Use only the three Bernstein columns corresponding to the positive rows. Any three cubic Bernstein functions form an invertible confluent interpolation system for three conditions, counted with multiplicity, at points of $(0,1)$. Indeed, after setting $t=p/(1-p)>0$ and dividing out $(1-p)^3$, their span consists of three selected monomials. Descartes' rule bounds the positive zeros of a nonzero member by two, counted with multiplicity. Three zero conditions therefore force the function to vanish. In divided-difference coordinates the interpolation matrix has a continuous invertible limit for each allowed collision pattern. The data from the preceding proof tend to zero in these coordinates, so the three row corrections tend to zero. Applying the same invertible map to their combined traces shows that each is trace zero. The fourth row receives no correction; strict positivity of the other rows and sign slacks persists. This is the weakening proved in the [Hermite audit][endpoint-hermite-review]. No assertion for two or more singular rows follows from kernel preservation alone.

## 162. Weak limiting contacts and exclusion of the right boundary

**Lemma 162.1 (Necessary weak Hermite data and the asymmetric boundary).** Suppose $c_n\to c\in(0,1)$ and attaining triples of distinct faithful nodes converge, clusterwise, with multiplicities $m_i$ summing to three. There are limiting trace-one PSD rows satisfying $F^{(k)}(r_i)=0$ for $k<m_i$ and weak sign slacks at each center, with $r_i\in\overline I_c$. No center can be the right endpoint $H=1/2+c/2$. The left endpoint $L=1/2-4c/9$ is not excluded by this argument. If all three limiting nodes are distinct and lie in $I_c$, the limiting rows attain there; positive separation alone does not ensure that interior condition.

*Proof.* Compactness of the four density rows gives a convergent subsequence. The literal polar rotation and target blocks are analytic through both endpoints, jointly with $c$ near the specified limit. Their derivatives converge locally. Entrywise Rolle within each cluster gives exactly the stated orders, and continuity gives weak sign inequalities. In polynomial coordinates the top trace, top traceless and low-spin trace equality polynomials must all be divisible by $\prod_i(p-r_i)^{m_i}$. Clearing the positive polar denominator in the top traceless equation preserves these orders; neither spin trace equation may be omitted.

For the boundary distinction put $\delta=p(1-p)-y^2$. Direct substitution gives

$$
\delta(L)=\frac{17c^2}{324}>0,\qquad \delta(H)=0.
$$

At $H$ the low-spin target and $G_{\rm low}$ vanish. Equality and both weak sign inequalities force both output low-spin masses to vanish there. Every Bernstein weight at $H\in(0,1)$ is positive, so every row has zero masses in both lower corners. Consequently, for all $p$,

$$
F_{\rm low}(p)=-2\delta(p)(1-2p),\qquad
F'_{\rm low}(H)=-2c^2\ne0.
$$

Thus a contact at $H$ cannot have multiplicity at least two. A different contact in $[L,H)$ must be $p=1/2$, since $\delta>0$ there. At that center, however,

$$
G_{\rm low}+Z_{\rm low}=\frac{c^2}{4}(2y-1)<0,
$$

contradicting the weak sign test. Every pattern of three limiting nodes containing $H$ is excluded. At $L$ the target remains positive definite; the strict lifting proof also works for centers at $L$ when nearby nodes are chosen inside $I_c$. Weak left-boundary or collision feasibility alone supplies neither strict lifting nor attainment at an allowed support. These conclusions and the boundary calculation are in the [Hermite audit][endpoint-hermite-review].

## 163. Necessary cuts for centered three-node contact

**Proposition 163.1 (Centered obstruction and stronger checked cut).** Suppose $c_n\to c\in(0,1)$ and attaining triples of arbitrary distinct faithful nodes all converge to $1/2$. Set $C=c^2$ and $y=\sqrt{1-C}/2$. Then necessarily

$$
3(1-C)^2\le32C,
\qquad
3(1-2yC)^2\le16C(1+2y)\left(1-\frac C3\right).
$$

In particular $C<(19-4\sqrt{22})/3$ excludes centered coalescence. These are necessary centered-contact conditions; they do not locate the global threshold or establish sufficiency.

*Proof.* Compactness and Rolle give the full vanishing second jet of $F$ at the center. Only after taking this limit, average the rows with their bit-flipped count reflections. In top spin let $J$ reverse the two odd-corner weights. The literal rotation satisfies $U(-h)=U(h)$ for $h=p-1/2$, and $S=UJ$ is symmetric orthogonal. The reflected equality map is $-S(h)F(-h)S(h)$, so the zero full second jet is preserved; center sign inequalities survive conjugation. Row positivity and normalization survive averaging. No symmetry or spacing assumption on the original finite nodes is used.

In the top-even basis with columns $(1,\sqrt3)/2$ and $(-\sqrt3,1)/2$, let the row entries be $(a_k,d_k)$ on the diagonal and $s_k$ off diagonal. Let $A,D$ be the center output diagonals and $L_0$ its weighted low-even mass. Reflection gives $A+D+L_0=1/2$ and zero center top off diagonal. Direct differentiation of the matrices in §158 gives

$$
E(0)=\operatorname{diag}(M,m_0),\quad
M=\frac12-\frac{3C}{8},\quad m_0=\frac C8,\quad
E'_{11}(0)=0,\quad E'_{22}(0)=-\frac C2,\quad
E''_{12}(0)=-\sqrt3,
$$

$$
S(0)=\operatorname{diag}(1,-1),\quad S'(0)=0,\quad
S''(0)=\begin{pmatrix}0&-4\sqrt3\\-4\sqrt3&0\end{pmatrix}.
$$

Write $B_e=s_0+s_3$ and $B_m=s_1+s_2$. The center Bernstein weights and second derivatives are $(1,3,3,1)/8$ and $(3,-3,-3,3)$, respectively. Hence $B_e+3B_m=0$, $W''_{E,12}(0)=4B_e$. For $\Delta=W_E-E$, differentiating $F=\Delta(h)-S(h)\Delta(-h)S(h)$ gives

$$
F''_{12}(0)=2\Delta''_{12}(0)+4\sqrt3(\Delta_{11}(0)-\Delta_{22}(0)),
\qquad 4B_e=-\sqrt3\,[C+2(A-D)].
$$

The transported center top polar factor has diagonal $y(y^2+3/4),yC/4$, and its weighted low-spin counterpart is $yC/2$. The actual sign tests imply

$$
D\le\frac{C(1+2y)}8,\qquad
L_0\le\frac{C(1+2y)}4,\qquad
K:=C+2(A-D)\ge1-2yC\ge1-C>0.
$$

Set $A_e=a_0+a_3$, $A_m=a_1+a_2$, and similarly $D_e,D_m$. Row PSD and Cauchy--Schwarz yield

$$
2|B_e|\le\sqrt{A_eD_e}+3\sqrt{A_mD_m}
\le\sqrt{(A_e+3A_m)(D_e+3D_m)}=8\sqrt{AD}.
$$

Thus $\sqrt3K=4|B_e|\le16\sqrt{AD}$. Using $A\le1/2$, $D\le C/4$ proves $3(1-C)^2\le32C$ and the stated exact exclusion constant. Keeping $y$ first gives $3(1-2yC)^2\le16C(1+2y)$.

The first derivative sharpens this: $F'_{ii}(0)=2\Delta'_{ii}(0)$ requires $W'_{E,22}(0)=-C/2$. The target low-even mass $2\delta(1-p)$ also has derivative $-C/2$. The center Bernstein scores are $(-6,-2,2,6)$, so nonnegative row entries imply $|W'_{E,22}|\le6D$ and $|W'_{\rm low}|\le6L_0$. Therefore $D,L_0\ge C/12$ and $A\le1/2-C/6$. Substitute these and the upper bound for $D$ into $3K^2\le256AD$ to obtain the stronger displayed cut. At $C=1/12$ the earlier unrounded inequality holds while the stronger left-minus-right difference is $(8931-1552\sqrt{33})/5184>0$. The [author proof][endpoint-contact] establishes the first obstruction; the [independent symbolic audit][endpoint-contact-review] verifies it and proves the stronger cut. Its reference to the transition proof is resolved by the existing [transition companion][cap-transition], not an adjacent file in the original note's directory.

## 164. Explicit strict improvement of the cap upper bound

**Theorem 164.1 (Rational physical certificate below the old cap bound).** The source-unrestricted three-support threshold satisfies

$$
0<q_*<\left(\frac7{50}\right)^{3/4}.
$$

At $C=c^2=7/50$, every sufficiently close triple of distinct faithful nodes near $1/2$ admits one common physical decoder attaining both recovered floors. In particular cap three holds for every $q\ge(7/50)^{3/4}$ with $q<1$. This improves the bound of Theorem 155.1 without computing the exact threshold or deciding its endpoint inclusion.

*Proof.* In the basis of §163 set the even top entries to diagonal $(a_k,d_k)$ and off diagonal $\sqrt3r_k$, and the weighted low-even mass to $l_k$. The odd corners are the literal bit-flip conjugates of the even corners in row $3-k$. In $k=0,1,2,3$ order use

$$
\begin{aligned}
a&=(16/25,103/600,479/750,173/1000),\\
d&=(29/200,2/375,17/1000,1/25),\\
l&=(1/1000,391/3000,37/1000,1/1000),\\
r&=(-7/40,2/125,29/500,-47/1000).
\end{aligned}
$$

Every row has trace one because $a_k+d_k+l_k+a_{3-k}+d_{3-k}+l_{3-k}=1$. All diagonal entries and low masses are positive, and the even top determinants $a_kd_k-3r_k^2$ are

$$
\frac{37}{40000},\quad\frac{83}{562500},\quad
\frac{287}{375000},\quad\frac{293}{1000000}.
$$

The odd determinants are the reversed list. Spreading each low mass as $l_k/2$ in each of its two physical copies gives strictly positive normalized physical rows.

For $w=(1,3,3,1)/8$, $v=(-3,-3,3,3)/4$, direct rational arithmetic gives

$$
\begin{aligned}
(A,D,L_0)&=(w\cdot a,w\cdot d,w\cdot l)
=(811/2000,63/2000,63/1000),\\
D&=9C/40,\quad L_0=9C/20,\quad A+D+L_0=1/2,\\
w\cdot r&=0,\quad
(v\cdot a,v\cdot d,v\cdot l)=(0,-C/2,-C/2),\\
4(r_0+r_3)&=-111/125=-[C+2(A-D)].
\end{aligned}
$$

Reflection and the derivative formulas of §163 now give $F(0)=F'(0)=F''(0)=0$ in top spin: the off-diagonal row entries in that section are $s_k=\sqrt3r_k$. In low spin the target first derivative is $-C/2$; reflection makes its equality map odd, so its second derivative is zero as well.

The center differences from the target are $A-M=-3C/10$, $D-m_0=C/10$, $L_0-C/4=C/5$. At this parameter $y=\sqrt{86}/20>2/5$. The least sign slacks in the large-top, small-top and weighted-low directions are, respectively,

$$
\frac{193\sqrt{86}-168}{4000},\qquad
\frac{7\sqrt{86}-56}{4000},\qquad
\frac{7\sqrt{86}-56}{2000},
$$

all positive. The center lies strictly in $I_c$. Theorem 161.1 therefore supplies exact three-node attainment for arbitrary sufficiently close distinct nodes, with strict row and sign positivity.

Choose any one such fixed interior triple at $q_0=(7/50)^{3/4}$. As $q$ varies near $q_0$, prescribe the paired corrections $(-F/2,U^{\mathsf T}FU/2)$ at those same nodes and interpolate as in Theorem 161.1. The interpolation operator is now fixed and continuous in $q$; its row corrections vanish at $q_0$. Strict positivity and inclusion of all nodes in the literal faithful interval persist. Thus some $q<q_0$ also admits three supports. The transition classification and upward transport of §§155 and 157 imply the strict bound and terminal cap-three interval. This is an exact rational certificate and continuity argument, not a numerical feasibility verdict. The [complete certificate][endpoint-explicit] and its [independent exact check][endpoint-explicit-review] contain both parts of the verification.

## 165. Source-constrained obstruction at the same explicit parameter

**Corollary 165.1 (Recovered attainment does not imply bounded source error).** At $C=7/50$ and $p=1/2$, every physical decoder attaining both recovered floors has actual full source error at least $27/25>1$. There is a neighborhood of $1/2$ in the literal faithful interval in which no individual support permits both attained recovered floors and source error at most that floor. Nevertheless every sufficiently close distinct triple in that neighborhood admits a common decoder attaining all recovered floors, by Theorem 164.1.

*Proof.* The actual source bias and count parameter are

$$
b_{\rm src}=\frac{1-2p}{c},\qquad
t=\frac{1-b_{\rm src}}2=\frac12+\frac{p-1/2}{c}.
$$

Source output uses $\operatorname{Bin}(3,t)$; recovered output uses $\operatorname{Bin}(3,p)$. At the center these coincide, the source target is $I_8/8$, and both its target and count law are invariant under bit-flip/count reflection. Reduce to four count/Schur rows and average by physical parity, rowwise complex conjugation and the common bit flip. The recovered floor inequalities survive, with the flip permuting labels. The source error cannot increase: the reduction/reconstruction is exact on the source, physical symmetries fix it, and conjugate-row averaging uses convexity for the real source. Conjugation need not itself be a quantum channel. At the center the symmetrized rows obey $A+D+L_0=1/2$, and the sign tests in §163 give $D\le C/4$, $L_0\le C/2$.

Let $\Pi$ be the physical rank-two projector onto the two large top-spin parity vectors. The decoded center mass is $2A\ge1-3C/2$, whereas $\operatorname{Tr}(\Pi I_8/8)=1/4$. The two-outcome measurement yields

$$
\|\text{decoded source}-I_8/8\|_1
\ge2(2A-1/4)\ge\frac32-3C=\frac{27}{25}.
$$

The original unsymmetrized decoder has at least this error by contraction of the averages and reductions. Each recovered floor is at most one; at the center its actual value is $107\sqrt{86}/1000<1$, including both low-spin copies.

For the neighborhood statement, otherwise choose $p_n\to1/2$ and exact recovered-floor decoders with source errors at most their floors. Count/Schur reduction, parity and real averaging preserve all these bounds. Extract a convergent subsequence of the four normalized physical rows. Outputs and targets depend continuously on the rows and on their respective actual count laws. The limiting center decoder contradicts $27/25>1$. This compactness argument uses no off-center bit-flip contraction. Finally choose the neighborhood small enough for Theorem 164.1. This proves the separation in [certificate §4][endpoint-explicit] as approved in [review §2][endpoint-explicit-review]; it is separate from the source-unrestricted cap definition.

## 166. Exact approved companions and remaining questions

The six supplied proof and review texts are copied byte-for-byte under [petz-explicit-cap-bound-20261203](../petz-explicit-cap-bound-20261203/): [Hermite proof][endpoint-hermite], [Hermite review][endpoint-hermite-review], [centered-contact proof][endpoint-contact], [centered-contact review][endpoint-contact-review], [explicit certificate][endpoint-explicit] and [explicit-certificate review][endpoint-explicit-review]. The Hermite review approves the strict lifting and weak necessity, and supplies the one-singular-row extension and right-boundary exclusion. The centered review approves the stated obstruction and supplies the stronger first-derivative cut. The explicit review separately approves the recovered-only strict bound and the source-constrained center/neighborhood obstruction. Their complete bytes retain their own references and writing-time statements; local absolute links in the snapshots identify the original inputs. The links in this append give the repository locations.

These are repo-derived ordinary analytic results, attributed to the three supplied author notes and their three independent reviews, without a literature-priority claim. One drafting seat assembled the approved material using the local Theory volume-writing and native-ingestion skills; no nested dispatch, new review call or inferred Pro judgment was used. The inherited physical reduction and previous certificates remain those of §§144–160. No other recent proof suite belongs to this batch.

The explicit upper bound advances Theorem 155.1; it does not compute $q_*$ or decide $A(q_*)$. Weak collision and left-boundary feasibility still require analysis, and no strict solution is inferred from weak PSD data. The centered cuts have no sufficiency or global-threshold assertion. Source-constrained classification outside the stated neighborhood remains open, as do the inherited higher-copy sharp caps, unresolved coefficients and unrestricted ordinary Petz $C(2)=6$. Native ingestion records source claims; it supplies no Lean/kernel proof, frozen coverage or remote acceptance. The inherited [Requests #1285](https://github.com/the-omega-institute/trureturing-requests/issues/1285) queue remains open. Remote integration belongs to the caller.

[endpoint-hermite]: ../petz-explicit-cap-bound-20261203/physical-hermite-lifting.txt
[endpoint-hermite-review]: ../petz-explicit-cap-bound-20261203/hermite-audit/review.txt
[endpoint-contact]: ../petz-explicit-cap-bound-20261203/centered-contact-obstruction.txt
[endpoint-contact-review]: ../petz-explicit-cap-bound-20261203/contact-audit/review.txt
[endpoint-explicit]: ../petz-explicit-cap-bound-20261203/explicit-upper-bound.txt
[endpoint-explicit-review]: ../petz-explicit-cap-bound-20261203/explicit-audit/review.txt

## 追加锚（本行以下为增补区）

## 167. Exact benchmark and fidelity gaps at a fixed faithful reference

Theorems 10.5 and 12.1 of the first volume give entropy-exact testing improvements and a critical Poisson regime. The following three-qubit partial trace gives explicit trace-norm and fidelity constants at one fixed faithful reference, with a quadratic relative-entropy scale. The exact reverse benchmark identity also follows from the normalized Kraus composition in the main library. [First volume, §§10 and 12](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING.md) · [Petz benchmark decoder](https://github.com/the-omega-institute/trureturing/blob/25695425c149b63c11803d3e036367b882d5db3c/D5/S3/Quantum/Recovery/LocalCompression/PetzBenchmarkDecoder.lean)

**Theorem 167.1 (Exact sufficiency and benchmark transport defect).** Let $R,E,F$ be qubits. In $R\otimes E$ use the ordered orthonormal basis
$$
u=(\sqrt3\,|00\rangle+|11\rangle)/2,\quad
v=(|00\rangle-\sqrt3\,|11\rangle)/2,\quad |01\rangle,\quad |10\rangle ,
$$
with projectors $L_j$. Put $C_1=\operatorname{diag}(9/10,1/10)$, $C_2=\operatorname{diag}(1/10,9/10)$ and $C_3=C_4=I/2$ on $F$. Set $\sigma=\sum_j L_j\otimes C_j/4$ and $\rho_t=\sum_j p_jL_j\otimes C_j$, where $p=(1/4+t,1/4-t,1/4,1/4)$ and $0<|t|<1/4$. Let $M=\operatorname{Tr}_F$ and use $R$ for the retained system of the ordinary Petz reduction both before and after $M$. Write $P_t=\operatorname{Tr}_{EF}\rho_t$ and $Q=\operatorname{Tr}_{EF}\sigma$, and set $A=Q^{-1/2}P_tQ^{-1/2}$. For the ordinary benchmarks $Y_t=\sqrt{\sigma}(A\otimes I)\sqrt{\sigma}$ and $Y'_t=\sqrt{M\sigma}(A\otimes I)\sqrt{M\sigma}$ one has
$$
D(\rho_t\Vert\sigma)=D(M\rho_t\Vert M\sigma),\qquad
\|Y'_t-MY_t\|_1=\sqrt3\,|t|/10 .
$$
The common Umegaki loss is positive, with expansion $\Delta_t=(7/2)t^2+O(t^4)$. One fixed CPTP decoder recovers $\rho_t,\sigma,Y_t$ from $M\rho_t,M\sigma,Y'_t$, respectively, throughout the parameter interval.

The partial traces give $P_t=\operatorname{diag}(1+t,1-t)/2$, $Q=I/2$ and $M\sigma=I/4$. The conditional flag densities are the same under both labels, so both joint relative entropies equal $\sum_jp_j\log(4p_j)$. The marginal relative entropy is $[(1+t)\log(1+t)+(1-t)\log(1-t)]/2$. For every $k\ge1$ the coefficient of $t^{2k}$ in the difference is $(4^{2k}/2-1)/[(2k)(2k-1)]$, giving positivity and the expansion throughout $|t|<1/4$. The sole off-diagonal pair of $A\otimes I_E$ is $(u,v)$ with entry $\sqrt3\,t/2$. In this basis $MY_t$ multiplies each entry of $Y'_t=(A\otimes I_E)/4$ by $\operatorname{Tr}(\sqrt{C_j}\sqrt{C_k})$. This multiplier is $3/5$ at $(u,v)$ and one on the diagonal. The defect is therefore an off-diagonal pair of amplitude $\sqrt3\,t/20$. The decoder $B\mapsto4\sqrt\sigma(B\otimes I_F)\sqrt\sigma$ is CP and trace preserving since $M\sigma=I/4$. Substitution proves each recovery identity.

**Proposition 167.2 (Exact one-copy testing gap).** For the states of Theorem 167.1, the original and recomputed compressed contrasts have full trace norms
$$
e_t=\|\rho_t-Y_t\|_1=(\sqrt{313}+5)|t|/10,\qquad
e'_t=\|M\rho_t-Y'_t\|_1=(\sqrt{13}+1)|t|/2 .
$$
The compressed equal-prior success probability exceeds the original one by $(e'_t-e_t)/4>0$. Any joint CPTP simulation from the original two labels to the compressed labels incurs worst full trace error at least $(e'_t-e_t)/2$.

In the $(u,v)$ block the compressed contrast is $t\left(\begin{smallmatrix}a&-b\\-b&-a\end{smallmatrix}\right)$ with $a=7/8$, $b=\sqrt3/8$. The other two basis lines contribute $|t|/2$. In flag component $f$ the two-by-two original block has entries $a c_1 t,-a c_2 t,-b\sqrt{c_1c_2}\,t$, with $c_i=(C_i)_{ff}$. Its eigenvalues have opposite signs. The trace norm is $|t|\sqrt{a^2(c_1+c_2)^2+4b^2c_1c_2}$. Each flag has $c_1+c_2=1$, $c_1c_2=9/100$, and the two other lines again contribute $|t|/2$. These formulas give the stated norms. Helstrom's formula gives the success gap, and the norm triangle inequality after any CPTP map gives the simulation bound.

**Corollary 167.3 (Critical-copy deficiency).** For a fixed $h>0$ set $t_N=h/\sqrt N$ for sufficiently large $N$. Let $\varepsilon_N$ denote the infimum worst full trace error over all collective CPTP maps from the $N$-copy original two-label experiment to the $N$-copy recomputed compressed one. Then $N\Delta_{t_N}\to7h^2/2$ and
$$
\liminf_{N\to\infty}\varepsilon_N
\ge \tfrac14\big(e^{-169h^2/200}-e^{-7h^2/8}\big)^2>0.
$$
The reverse deficiency equals zero for every such $N$.

Use root fidelity $f(B,C)=\|\sqrt B\sqrt C\|_1$. For analytic density paths with $B_0=C_0=S>0$ and $L=B'_0-C'_0$, one has $f(B_t,C_t)=1-t^2J_S(L)/8+o(t^2)$, where $J_S(L)=2\sum_{ij}|L_{ij}|^2/(s_i+s_j)$ in an eigenbasis of $S$. To see this, minimize $(\operatorname{Tr}BH+\operatorname{Tr}CH^{-1})/2$ over $H>0$. Its positive minimizer solves $HBH=C$. Completing the Hilbert–Schmidt square around this solution gives the minimum $\operatorname{Tr}(B^{1/2}CB^{1/2})^{1/2}=f(B,C)$. The derivative of the minimizing $H$ at zero has entries $K_{ij}=-L_{ij}/(s_i+s_j)$. Expanding the objective cancels the second derivative of $H$ and leaves the coefficient $(\operatorname{Tr}LK+\operatorname{Tr}SK^2)/2=-J_S(L)/8$.

In both experiments the diagonal part of $J_S$ is $53/8$. In the two-by-two block the compressed off-diagonal part is $3/8$. For the original sum over flags it is $(3/8)\cdot4(9/100)=27/200$. Thus the total coefficients are $169/25$ and $7$, respectively. By multiplicativity the corresponding $N$-copy fidelities converge to $e^{-169h^2/200}$ and $e^{-7h^2/8}$. Changing one label costs at most the square root of its full trace error in root fidelity. This follows from Schatten Hölder and the Powers–Størmer inequality for the difference of positive square roots. Fidelity monotonicity for a proposed simulator and two applications of this continuity bound give $f_{\rm original}^{\,N}\le f_{\rm compressed}^{\,N}+2\sqrt{\varepsilon}$ when its worst error is $\varepsilon$. Taking the infimum and then the limit gives the inequality. Tensoring the decoder of Theorem 167.1 gives the exact reverse simulation.

Theorem 167.1 implies that a uniform transport-defect bound by a function of the lost source–reference entropy that vanishes at zero fails even with $Q=I/2$ and a fixed faithful joint reference. The strict-excess bounded-output compression problem and $C(2)=6$ remain open. These conclusions have ordinary mathematical status.

## 追加锚（本行以下为增补区）

## 168. Entropy charged to score loss under environment compression

Use the supported finite-dimensional conventions of the first volume, with retained system $R=\mathbb C^2$, source $\rho$, reference $\sigma$, marginals $P,Q$, and $Q>0$. Let $e$, $\Delta>0$ and $S=e^2/\Delta$ denote the ordinary full trace-norm error, Umegaki loss and score. Under an environment CPTP map write $e_T,\Delta_T,S_T$ for the recomputed quantities and set $S_T=0$ at $\Delta_T=0$. [Ordinary Petz definitions and protected compression](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING.md) · [Retained-qubit bound](https://github.com/the-omega-institute/trureturing/blob/25695425c149b63c11803d3e036367b882d5db3c/D5/S3/Quantum/Recovery/PetzRetainedQubitPairing.lean)

**Theorem 168.1 (Score bound for a reference-reducing projection).** Let $J$ be a projection on the environment with $[I_R\otimes J,\sigma]=0$. Keep the block on $JE$ and erase the complement to a distinct flag. Set $w=\operatorname{Tr}[\rho(I_R\otimes(I-J))]$ and $C_*=8+2\sqrt2$. This CPTP map has environment dimension $\operatorname{rank}(J)+1$, preserves both retained marginals, and obeys
$$
S\le S_T+\kappa(w)+C_*w,\qquad
\kappa(w)=\frac{4(1-2w)}{\log((1-w)/w)}.
$$
Use the continuous values $\kappa(1/2)=2$ and $\kappa(0)=\kappa(1)=0$. When the source also reduces the cut, remove $\kappa(w)$. When the normalized tail reference is a product, replace $C_*$ by $2$. For $\eta>0$, any cut with $w\le\min(1/4,\eta/(4C_*),e^{-16/\eta}/2)$ takes each score $S>6+\eta$ to $0<\Delta_T$ and $S_T>6+\eta/2$.

For any physical compressor and a CPTP decoder $D$ satisfying $D(Y_T)=Y$, put $L=\Delta-\Delta_T$ and $d=\|\rho-D(M\rho)\|_1$, where $M$ is the joint compression. Contractivity gives $e\le e_T+d$. If $d^2\le cL$, Cauchy–Schwarz gives
$$
e^2\le(e_T+\sqrt{cL})^2\le(S_T+c)(\Delta_T+L).
$$
For $\Delta_T=0$, supported Petz equality gives $e_T=0$ and the conclusion follows directly.

For the specific map, let $\bar\rho$ be the cut pinch. The entropy difference $\Delta-\bar\Delta=D(\rho\Vert\bar\rho)=L_1$ follows by taking the expectations of both block-diagonal logarithms in $\bar\rho$. The tail of $\bar\rho$ is $w\rho_b$ and that of $\sigma$ is $\beta\sigma_b$. Use $P_b,Q_b$ for the respective normalized tail marginals. Compression sends these tails to $wP_b,\beta Q_b$. Relative entropy on the direct sum, including the classical mass terms, gives $\bar\Delta-\Delta_T=w[D(\rho_b\Vert\sigma_b)-D(P_b\Vert Q_b)]=L_2$. The decoder keeps the head and applies the ordinary tail Petz map to the flag with supported inverses and a trace-preserving completion. It recovers the benchmark because it sends the flag benchmark $\beta\sqrt{Q_b}A\sqrt{Q_b}$ to $\beta\sqrt{\sigma_b}(A\otimes I)\sqrt{\sigma_b}$, where $A=Q^{-1/2}P Q^{-1/2}$. The decoder error relative to $\bar\rho$ is bounded by $\sqrt{C_*wL_2}$ by the retained-qubit inequality applied to the normalized tail pair. The product-tail case reduces to Pinsker because the tail ordinary benchmark is $P_b$ tensored with the reference environment state. These identities use the actual supports. Zero mass terms contribute zero, and finite relative entropy forces the source to vanish on a tail of zero reference mass. [Reverse benchmark identity](https://github.com/the-omega-institute/trureturing/blob/25695425c149b63c11803d3e036367b882d5db3c/D5/S3/Quantum/Recovery/LocalCompression/PetzBenchmarkDecoder.lean)

To bound $\|\rho-\bar\rho\|_1$, let $x$ be the trace norm of the rectangular off-diagonal block of $\rho$. An auxiliary CPTP map puts each corresponding pair of left and right singular vectors in two orthogonal qubit labels and sums over pairs. Unpaired basis vectors go to their respective labels in separate Kraus terms. The two image matrices have diagonal $(1-w,w)$ and respectively off-diagonal entries $x$ and $0$. The relative entropy between them as a function of $z=x^2$ has derivative $\log((1+r)/(1-r))/r$ with $r=\sqrt{(1-2w)^2+4z}$. This derivative is increasing by its nonnegative power series, and its value at zero is $4/\kappa(w)$. Data processing gives $4x^2\le\kappa(w)L_1$. The full trace norm of $\rho-\bar\rho$ is $2x$. For product sources $Q\otimes\left(\begin{smallmatrix}1-w&x\\x&w\end{smallmatrix}\right)$ and the pinched product reference, the ratio of squared coherence error to $L_1$ tends to $\kappa(w)$ as $x\to0$. This proves sharpness of the coherence coefficient.

The triangle inequality and Cauchy–Schwarz give $d^2\le(\kappa(w)+C_*w)(L_1+L_2)$. The entropy charge is exactly $L_1+L_2=\Delta-\Delta_T$. For $w\le1/4$, $\kappa(w)\le4/\log(1/(2w))$. The displayed cutoff makes the two additive terms at most $\eta/4$ each. The output score is strictly positive, giving $\Delta_T>0$ and the asserted strict threshold.

A low-weight product tail incurs at most $2w$ score loss when the source is block diagonal across the cut. Adding a common maximally mixed spectator demonstrates a limit of the projection hypothesis. Any fixed-rank environment projection then captures arbitrarily little source mass as the spectator dimension grows, while tracing out that spectator preserves the score exactly. The required uniform compression for all strict-excess inputs remains open.

**Proposition 168.2 (Bounded reflection pressure at a fixed marginal).** Fix a faithful joint reference $\sigma$ and a faithful retained source marginal $P$. Let $\mathcal F$ be the densities with this marginal, $d=D(P\Vert Q)$, and $Y$ be their common ordinary benchmark. For Hermitian $H$ define
$$
\Psi(H)=\inf_{Z=Z^\ast}\big[\log\operatorname{Tr}\exp(\log\sigma+H+Z\otimes I)-\operatorname{Tr}PZ\big],
$$
where $Z$ acts on the retained space. For any $c>0$,
$$
\max_{\rho\in\mathcal F}\big[\|\rho-Y\|_1^2-c\Delta(\rho)\big]
=c\max_{0\le u\le4/c,\ K=K^\ast=K^{-1}}
\big[\Psi(uK)-u\operatorname{Tr}(KY)-cu^2/4+d\big].
$$
If this maximum is positive then each maximizing $\rho$ is faithful and has an invertible residual $\rho-Y$ when the environment dimension is at least two. It satisfies $\log\rho=\log\sigma+u\operatorname{sign}(\rho-Y)+Z\otimes I$ with $u=2\|\rho-Y\|_1/c$ and the field $Z$ enforcing the retained marginal.

Minimize $\operatorname{Tr}\exp(\log\sigma+H+Z\otimes I)-\operatorname{Tr}PZ$ over Hermitian $Z$. Its Hessian is the positive logarithmic-mean quadratic form for the positive exponential. For eigenvalue extremes $m\le M$ of $Z$, least eigenvalue $a$ of $\log\sigma+H$, and $p=\lambda_{\min}(P)>0$, the objective is at least $e^{a+M}-M+p(M-m)$. Sublevels are compact. Stationarity gives the unique $\omega_H=\exp(\log\sigma+H+Z_H\otimes I)$ with retained marginal $P$. The trace is one. The constrained Gibbs identity is
$$
\operatorname{Tr}H\rho-D(\rho\Vert\sigma)
=\Psi(H)-D(\rho\Vert\omega_H),\qquad
\Psi(H)=-\operatorname{Tr}PZ_H .
$$
Indeed each field gives an upper bound on the left by the variational formula for the normalized exponential. Equality holds at $\rho=\omega_H$ and $Z=Z_H$. Optimize the scalar identity $e^2/c=\max_{0\le u\le4/c}(ue-cu^2/4)$ using trace duality over Hermitian joint reflections $K$. Compactness gives the stated identity. Freeze a maximizing $u$ and a sign reflection at a positive optimizer. Gibbs uniqueness forces the optimizer to be $\omega_{uK}$. If the residual has a kernel vector $v$, both sign extensions differing by $2|v\rangle\langle v|$ must produce the same $\rho$. Subtracting the two logarithm identities gives a rank-one nonzero matrix of the form $(Z_--Z_+)\otimes I$. This is impossible for environment dimension at least two.

For a fixed actual compressed source, the same variational expression holds with the additional term $-D(\rho_T\Vert\omega_{T,uK})$ inside the maximum over $u,K$, using its recomputed benchmark and faithful compressed reference. This term follows from the constrained Gibbs identity before optimizing the source. The universal sign of the reflection pressure at $c=6$ remains open.

## 169. Reversible relaxation of the benchmark and three-label randomization

**Proposition 169.1 (Dirichlet control of the benchmark transport defect).** Use a physical compression $M$ and its ordinary reference Petz decoder $D$, with reference states faithful on their carriers. Put $S=M\sigma$ and $\Gamma_S(B)=\sqrt S B\sqrt S$. On compressed observables define $K=\Gamma_S^{-1}M\Gamma_\sigma M^\ast$. Then $K$ is UCP and preserves the functional $\operatorname{Tr}S(\cdot)$. It is positive and self-adjoint for the KMS inner product $\langle B,C\rangle_S=\operatorname{Tr}B^\ast\Gamma_S(C)$, with spectrum in $[0,1]$. Its Poisson semigroup $e^{s(K-I)}$ is KMS reversible, and $K^n$ converges to the conditional expectation onto its fixed-point algebra. For marginal likelihood $A$, with identity on the environment suppressed, the defect is $F=Y_T-MY=\Gamma_S((I-K)A)$. With $\mathcal E=\langle A,(I-K)A\rangle_S$ one has
$$
\mathcal E\le\inf_{c\in\mathbb R}\|A-cI\|_{\rm op}\|F\|_1,\qquad
\|F\|_1\le\sqrt{\mathcal E}.
$$

Unitality follows from $M\sigma=S$, and trace preservation of $M$ gives stationarity. The identity $\langle B,KC\rangle_S=\langle M^\ast B,M^\ast C\rangle_\sigma$ gives self-adjointness and positivity. Operator-norm contractivity gives the spectral upper bound. The Poisson series is a convex combination of the powers of $K$. For each fixed $B$, Kadison's inequality and the faithful stationary state give equality in both Schwarz inequalities. Thus each fixed $B$ is in the multiplicative domain, the fixed points form an algebra, and the spectral limit is a conditional expectation. Since $M^\ast$ fixes retained observables, the formula for $F$ follows by substitution. Its trace is zero by stationarity. Consequently $\mathcal E=\operatorname{Tr}(A-cI)F$ for any real $c$, giving the lower comparison. For $B=\operatorname{sign}(F)$, the KMS norm satisfies $\|B\|_S^2\le\operatorname{Tr}SB^2\le1$ by the arithmetic–geometric mean inequality in an eigenbasis of $S$. Cauchy–Schwarz and $(I-K)^2\le I-K$ on this Hilbert space give $\|F\|_1=\langle B,(I-K)A\rangle_S\le\sqrt{\mathcal E}$.

For §167, $K$ is the Schur multiplier with entries $\operatorname{Tr}(\sqrt{C_i}\sqrt{C_j})$. It fixes the diagonal source likelihood and acts on the benchmark's sole coherence by $3/5$. In this family $\mathcal E=3t^2/20$. The state semigroup $B_s=e^{s(MD-I)}$ fixes both compressed source states and attenuates the benchmark coherence by $a_s=e^{-2s/5}$. The equal-prior binary contrast at time $s$ is $(1/2+\sqrt{49+3a_s^2}/4)|t|$, and its local fidelity coefficient is $53/8+3a_s^2/8$ by the formulas of §167. This family connects a physical benchmark defect to a reversible relaxation rate and observable testing data.

**Theorem 169.2 (Exact simulation times for three labels).** In §167 fix $0<t<1/4$. Compare the ordered experiments $O=(\rho_t,\rho_{-t},Y_t)$ and $C_s=(M\rho_t,M\rho_{-t},B_sY'_t)$ for $s\ge0$. An exact joint CPTP simulation from $C_s$ to $O$ exists exactly when $s=0$. An exact joint CPTP simulation from $O$ to $C_s$ exists exactly when $s\ge (5/2)\log(5/3)$. The worst full trace error has a positive infimum in each direction whose exact condition fails.

Let $L_j$ be the joint basis projections of §167 and $W_j=L_j\otimes C_j$. The two source labels enforce the images of the mean reference and of $W_1-W_2$, or $L_1-L_2$ in the reverse direction. In each case the images of the first two normalized diagonal blocks equal the respective first two target blocks. Indeed the difference of two trace-one positive matrices with full trace norm two uniquely determines these matrices as its positive and negative parts. The mean then forces the remaining positive diagonal blocks to have output support orthogonal to the first two sectors. Thus every diagonal benchmark term has zero output coherence between the first two sectors.

In the forward direction, each Kraus image of $|jf\rangle$ for $j=1,2$ is proportional to $|j\rangle$ because $C_j$ is faithful and $W_j$ maps to $L_j$. Cauchy–Schwarz and trace preservation bound the absolute output $(1,2)$ entry of each $|1f\rangle\langle 2f|$ by one. Writing $b=\sqrt3/8$ and $c_{jf}=(C_j)_{ff}$, the original benchmark entries have amplitude $bt\sqrt{c_{1f}c_{2f}}$. Their compressed total has modulus at most $bt\sum_f\sqrt{c_{1f}c_{2f}}=3bt/5$. The required modulus is $a_sbt$. At $a_s=3/5$ the partial trace attains it. For smaller $a_s$ the remaining semigroup evolution attains it and fixes the source labels.

In the reverse direction the Kraus images of $|j\rangle$ have output sector $j=1,2$. Their squared coefficients at $|jf\rangle$ sum to $c_{jf}$ because $L_j$ maps to $W_j$. Thus the absolute output $(1f,2f)$ coherence supplied by the benchmark is at most $a_sbt\sqrt{c_{1f}c_{2f}}$. The target requires $bt\sqrt{c_{1f}c_{2f}}$ for each $f$, which forces $a_s=1$. The decoder of §167 attains the exact simulation there. Compactness of the finite-dimensional CPTP maps and continuity of the worst-label error give the strict deficiency whenever exact simulation fails.

## 追加锚（本行以下为增补区）

## 170. Ordinary decoder error for noncommuting flag cuts

Write $\Delta=D(\rho\Vert\sigma)-D(P\Vert Q)$ for the entropy loss at the actual retained marginals $P,Q$. For $M=\operatorname{id}_R\otimes T$, use the recomputed compressed loss $\Delta_T$, the ordinary Petz reverse map $D_\sigma$ of $M$, and
$$
L=\Delta-\Delta_T,
\qquad q=\|\rho-D_\sigma(M\rho)\|_1.
$$
Use the full trace norm and natural logarithms. The qubit is retained throughout. The environment is $E=\mathbb C^3$, the head projection is $J=|0\rangle\langle0|$, and $T$ reads the head or tail into two orthogonal flags. Its Kraus operators are $|h\rangle\langle0|$, $|f\rangle\langle1|$ and $|f\rangle\langle2|$. It preserves both retained marginals for every joint input.

**Theorem 170.1 (A uniformly faithful reference).** There are faithful pairs with $P=Q=I_2/2$, uniformly faithful reference and no nontrivial reducing environmental projection such that the source tail mass, the cut commutator norm and $L$ tend to zero, with $q^2/L\to2$.

Let $Z,X$ be the Pauli diagonal and exchange matrices, $D=\operatorname{diag}(1,0,-1)$ and $H=|0\rangle\langle1|+|1\rangle\langle0|+|1\rangle\langle2|+|2\rangle\langle1|$. For $0<t<1/4$ set
$$
\sigma=\frac{I_6+t Z\otimes D+t X\otimes H}{6},
\qquad
\rho=\frac{I_2}{2}\otimes\operatorname{diag}(1-w,w/2,w/2),\quad w=t^4.
$$
The two parity blocks of $6\sigma$ are $I+tK$ with $K$ having rows $(1,1,0),(1,0,1),(0,1,-1)$. Its eigenvalues are $0,\pm\sqrt3$, and each diagonal entry of $K^2$ is two. Thus the reference has a uniform positive spectral floor. A reducing environmental operator must commute with both $D$ and $H$. The simple diagonal of $D$ and the connected chain of $H$ imply it is scalar. The cut commutator has trace norm $2t/3$. Both actual Petz benchmarks are their respective references because $P=Q$.

In the two flag blocks the compressed reference is $(I_2+tZ)/6$ and $(2I_2-tZ)/6$, and the compressed source is $(1-w) I_2/2$ and $w I_2/2$. In each parity block evaluate $\log(I+tK)$ by interpolation at $0,\pm\sqrt3$. The coefficient of $K^2$ is $\log(1-3t^2)/6$ and the two source blocks have zero combined expectation of $K$. Computing the compressed entropy in the flag basis gives
$$
L=-\tfrac13\log(1-3t^2)+\tfrac{1-w}{2}\log(1-t^2)+\tfrac w2\log(1-t^2/4)
  =\tfrac12t^2+o(t^2).
$$
In the ordinary decoder $\sqrt\sigma M^*((M\sigma)^{-1/2}(M\rho)(M\sigma)^{-1/2})\sqrt\sigma$, the diagonal terms in its first derivative cancel. In fact the head block of the inside matrix is $3(1-w)(I_2+tZ)^{-1}$ and each tail block is $3w(2I_2-tZ)^{-1}$. Expanding $\sqrt{6\sigma}=I+t(Z\otimes D+X\otimes H)/2+O(t^2)$ leaves the derivative $X\otimes(|0\rangle\langle1|+|1\rangle\langle0|)/4$, of trace norm one. Therefore $q/t\to1$. Pinsker gives both scores at most two.

**Theorem 170.2 (Vanishing source and reference tails).** Fix $p\in(0,1)$. There are faithful pairs for the same flag channel with fixed $P=\operatorname{diag}(p,1-p)$, both absolute tail masses tending to zero, $\|[\sigma,I_R\otimes J]\|_1\to0$, and
$$
\Delta,\Delta_T\longrightarrow p\log3,
\qquad L/t^2\longrightarrow p/2,
\qquad q^2/L\longrightarrow2p .
$$

Set $e=t^4$, $Q=\operatorname{diag}(e,1-e)$ and use classical retained blocks. Take $\sigma_0=(I+tH)/3$, $\rho_0=\operatorname{diag}(1-e,e/2,e/2)$ and $\sigma_1=\rho_1=\operatorname{diag}(1-2e,3e/2,e/2)$. The joint reference uses weights $(e,1-e)$ and the joint source $(p,1-p)$. Commuting with $\sigma_1$ forces a diagonal environmental operator and commuting with $\sigma_0$ then forces a scalar. The absolute source and reference tails are $pe+2(1-p)e$ and $2e/3+2(1-e)e$. The cut commutator has norm $2et/3$. The ordinary benchmark is $p\sigma_0\oplus(1-p)\sigma_1$ and its tail is $2p/3+2(1-p)e$. These formulas follow from the central retained likelihood ratio.

The relative entropy chain rule cancels the retained term exactly, giving $\Delta=pD(\rho_0\Vert\sigma_0)$ and the analogous compressed identity. The ordinary decoder acts blockwise since the block weights cancel in its inverse square roots and square roots. The second source block is recovered exactly. The first flag reference is $\operatorname{diag}(1/3,2/3)$, so the first decoded conditional state is $\sqrt{I+tH}\,\rho_0\sqrt{I+tH}$. Its first derivative relative to $\rho_0$ is $(H J+J H)/2$, of trace norm one. Thus $q/t\to p$. The uniform-tail diagonal reference at $t=0$ has no entropy loss for this source and channel, giving
$$
L=-p\operatorname{Tr}\rho_0\log(I+tH).
$$
The expansion of the logarithm, $\operatorname{Tr}\rho_0 H=0$ and $\operatorname{Tr}\rho_0 H^2\to1$ prove the stated limits. Both scores are at most $2p$ by Pinsker on the only contributing retained block.

The two examples give positive limits of $q^2/L$ where the upper estimate of Theorem 168.1 would have a vanishing coefficient if applied without its reducing hypothesis. In the second example the reference marginal has a vanishing spectral floor and the conditional tail of the first reference block stays at $2/3$. Both examples use scores below the strict-excess domain. The unrestricted score and strict-excess compression problems remain open.

The constructions are repo-derived. Ordinary benchmark transitivity and the retained-score interface use the existing declarations in `PetzBenchmarkDecoder.lean`. The independent Codex CLI review derived the decoder and entropy expressions again and corroborated their constants with six finite matrix calculations using the actual Kraus operators.

## 追加锚（本行以下为增补区）

## 171. Collective detection of the erased sign

**Theorem 171.1 (Exact reverse deficiency and its scaling window).** Use the reference states of Theorem 170.2 and replace the first conditional reference by $\sigma_0^a=(I+a tH)/3$ for sign $a\in\{-1,1\}$. Let $R_N$ be the minimax probability of error for the two $N$-copy references over all collective measurements. The compression produces identical states and has reverse deficiency $1/2-R_N$ in the half-trace-norm convention. If $t\downarrow0$ and $Nt^6\to\lambda\in[0,\infty]$, then
$$
R_N\longrightarrow\Phi(-2\sqrt{\lambda/3}),
$$
with endpoint values $1/2$ and $0$, where $\Phi$ is the standard normal distribution function.

The two references commute. Measure the retained label and, on the first block, measure $H$. Give the eigenvalues $\sqrt2,-\sqrt2$ the outcomes $1,-1$ and combine the other outcomes into $0$. A single outcome $X$ has probabilities $e(1+a\sqrt2 t)/3$, $e(1-a\sqrt2 t)/3$ and $1-2e/3$, respectively. The full common eigenbasis measurement is sufficient for every collective POVM because both density operators are diagonal in its product basis. The likelihood ratio depends on the sum $S_N$ of the stated outcomes and increases through one at $S_N=0$. The sign test with a fair tie decision equalizes the two error probabilities, so it attains
$$
R_N=\Pr_{+}(S_N<0)+\tfrac12\Pr_{+}(S_N=0).
$$
For finite positive $\lambda$, the mean and variance under the positive label are $2\sqrt2 Net/3$ and $2Ne/3+o(Ne)$. Since $e=t^4$, one has $Ne\to\infty$. Bounded increments give the Lindeberg condition, and the mean divided by the standard deviation tends to $2\sqrt{\lambda/3}$. Continuity of the normal limit also makes the probability of a tie vanish. At $\lambda=\infty$, Chebyshev's inequality gives error tending to zero. At $\lambda=0$, the one-copy relative entropy between the two outcome laws is
$$
\frac{2e\sqrt2t}{3}\log\frac{1+\sqrt2t}{1-\sqrt2t}=O(t^6).
$$
The product relative entropy and Pinsker's inequality give the endpoint error $1/2$.

The two compressed states agree because $T$ erases the entries of $H$. Every reverse channel therefore prepares a common state for the two labels. The triangle inequality forces its worst-label half trace distance to be at least one quarter of the trace distance between the two true product states. The channel preparing their midpoint attains that bound. The equal-prior Helstrom expression is $R_N=1/2-\| (\sigma^+)^{\otimes N}-(\sigma^-)^{\otimes N}\|_1/4$, which proves the exact deficiency. Forward deficiency is zero by the actual channel $M$.

The same source $\rho$ of Theorem 170.2 and either reference sign yield the limits stated there. This follows from the diagonal sign change on the middle environmental coordinate, which conjugates $H$ to $-H$ and preserves the source and flags. The two retained marginals and the channel are therefore shared by the decoder calculation and the statistical experiment.

## 追加锚（本行以下为增补区）

## 172. Sharp large-window risk of the physical sign experiment

**定理 172.1 (Sharp risk and first relative Gaussian correction).** Use exactly the pair of reference states and the environmental cut in Theorem 171.1. Write $R_N$ for the minimax risk of its $N$-copy binary experiment. For $t\downarrow0$ with $m=Nt^6\to\infty$, put
$$
Z=1-\frac{2t^4}{3}(1-\sqrt{1-2t^2}),\qquad
\eta=\operatorname{atanh}(\sqrt2t).
$$
Then
$$
R_N\sim \frac{\sqrt3}{2\sqrt{2\pi m}}\,Z^N,\qquad
\frac{R_N}{\Phi(-2\sqrt{m/3})}
=(1+o(1))\exp\!\left(-Nt^8(1/3+O(t^2))\right).
$$
In particular the exponent on scale $m$ is $2/3$, and the relative Gaussian approximation holds exactly when $Nt^8\to0$. If $Nt^8\to\zeta\in[0,\infty]$, the displayed ratio tends to $\exp(-\zeta/3)$. The cut has minimax risk $1/2$ at every $N$.

*Proof.* The common product eigenbasis makes every collective measurement a classical postprocessing, as in §171. Under the positive sign the sufficient observation takes values $1,-1,0$ with respective probabilities $a=t^4(1+\sqrt2t)/3$, $b=t^4(1-\sqrt2t)/3$, and $1-a-b$. The negative sign interchanges $a,b$. Sign reflection and the fair tie rule make the equal-prior test minimax. Define $p=\sqrt{ab}/Z$, so the symmetric tilted law has probability $p$ at each of $1,-1$ and $1-2p$ at zero. Write $S_N$ for the sum under its product law $P_*$. The two product densities with respect to $P_*$ are $Z^N e^{\pm\eta S_N}$. If $v=2Np$, the risk is
$$
R_N=Z^N\left(\sum_{k\ge1}e^{-\eta k}P_*(S_N=k)+\tfrac12P_*(S_N=0)\right).
$$

The tilted characteristic function is $\varphi_t(u)=1-2p(1-\cos u)$. For small $t$ it is nonnegative on $[-\pi,\pi]$ and $\varphi_t(u)^N\le e^{-2vu^2/\pi^2}$. At $u=x/\sqrt v$ it converges after taking the $N$th power to $e^{-x^2/2}$ by Taylor expansion, since $v\to\infty$. Extend the rescaled function by zero outside $[-\pi\sqrt v,\pi\sqrt v]$. Dominated convergence gives convergence in $L^1$ there and Fourier inversion gives
$$
\sup_{k\in\mathbb Z}\left|\sqrt v\,P_*(S_N=k)-\phi(k/\sqrt v)\right|\longrightarrow0,
$$
where $\phi$ is the standard normal density. The supremum is bounded by the same rescaled Fourier integral of the absolute difference since the inverse factors have modulus one. This estimate permits the rare probabilities $p$ to vanish.

The geometric weights in the risk have total $1/(e^\eta-1)+1/2\sim1/\eta$. For $0\le k\le A/\eta$, $k/\sqrt v$ tends uniformly to zero for each fixed $A$, because $\eta\sqrt v\sim 2\sqrt{m/3}\to\infty$. The normalized remaining weight tends to $e^{-A}$. The uniform estimate and bounded normal density give $R_N\sim Z^N/(\eta\sqrt{2\pi v})$. Applying Mills' ratio and $-\log Z=(2/3)t^6+(1/3)t^8+O(t^{10})$ proves the relative statement. The two compressed references coincide exactly.

## 173. Varying priors on the same reference pair

**定理 173.1 (Exact exponent, prefactor and transition for moving priors).** Continue the regime of Theorem 172.1, with prior $\pi_N\in(0,1)$ on the positive sign. Put $\lambda_N=\log((1-\pi_N)/\pi_N)$, $s_N=\lambda_N/(2\eta)$, $w_N=\sqrt{\pi_N(1-\pi_N)}$, and $\pi_{\min}=\min(\pi_N,1-\pi_N)$. Define
$$
K(\theta)=\log(1-2p+2p\cosh\theta).
$$
If $\lambda_N/m$ stays in a fixed compact subset of $(-8/3,8/3)$, let $\theta_N$ solve $K'(\theta_N)=s_N/N$ and let $J_N=\theta_N s_N-NK(\theta_N)$, $v_N=NK''(\theta_N)$. The actual Bayes risk $B_N$ satisfies
$$
B_N\sim
\frac{Z^N w_N e^{-J_N}}{\sqrt{2\pi v_N}}
\left(\frac1{\eta-\theta_N}+\frac1{\eta+\theta_N}\right).
$$
The same equivalent holds approaching the boundary if $|\theta_N|<\eta$ and $(\eta-|\theta_N|)\sqrt{v_N}\to\infty$.

Let $\mu=a-b$, $\sigma^2=a+b-(a-b)^2$, $D_N=2\eta N\mu$, $A_N=2\eta\sqrt{N\sigma^2}$, and $z_N=(|\lambda_N|-D_N)/A_N$. Uniformly in the prior,
$$
\frac{B_N}{\pi_{\min}}=\Phi(z_N)+O(m^{-1/2}),\qquad
D_N=\tfrac83m+\tfrac{16}{9}Nt^8+O(Nt^{10}),\qquad
A_N\sim\tfrac4{\sqrt3}\sqrt m .
$$
The cut has Bayes risk $\pi_{\min}$ exactly. If $|\lambda_N|/m\to\kappa\ge0$, the rate of improvement beyond that risk is
$$
-\frac1m\log(B_N/\pi_{\min})
\longrightarrow
\frac3{32}\bigl(\max(8/3-\kappa,0)\bigr)^2.
$$

*Proof.* By exact likelihood comparison,
$$
B_N=Z^N w_N E_*\!\left[e^{-\eta|S_N-s_N|}\right].
$$
The further tilt by $e^{\theta S_N-NK(\theta)}$ gives mean $s_N$ at $\theta=\theta_N$, with variance $v_N$. The solution exists uniquely since $K'$ is strictly increasing onto $(-1,1)$ and $s_N/N$ is in that interval in the prefactor regime. For bounded $\lambda_N/m$, expansion of $K'$ and monotonicity give $\theta_N=O(t)$, $\theta_N/\eta-3\lambda_N/(8m)\to0$, $v_N\sim2Np$, and $J_N/m-3(\lambda_N/m)^2/32\to0$.

For completeness, under the second tilt the single-sample probabilities $p_+,p_-,p_0$ have $p_\pm\sim p$ and $p_0\to1$. The squared modulus of their characteristic function is
$$
1-2p_0(p_++p_-)(1-\cos u)-2p_+p_-(1-\cos(2u)).
$$
This bounds the modulus of its $N$th power by $e^{-C v_Nu^2}$ on $[-\pi,\pi]$ for some absolute $C>0$ when $\theta_N=O(t)$. The centered third absolute moment is at most twice its variance. Taylor expansion of the centered characteristic function at $u=x/\sqrt{v_N}$ and the same inversion argument as in §172 give a uniform local normal approximation of $\sqrt{v_N}P_{\theta_N}(S_N=k)$ by $\phi((k-s_N)/\sqrt{v_N})$. The inverse change of measure produces the factor $e^{-J_N}$ and weights $e^{-\eta|k-s_N|-\theta_N(k-s_N)}$. Their two geometric sums have total asymptotic to the bracket in the theorem, uniformly in the fractional part of $s_N$. If $(\eta-|\theta_N|)\sqrt{v_N}\to\infty$, the portion within $A/(\eta-|\theta_N|)$ samples the normal density at zero uniformly, and the relative weight beyond it is bounded by a constant times $e^{-A}$. This proves the sharp equivalent. The compact-interior condition implies this separation automatically.

For the transition, exchange labels if necessary so that the positive law is the minority prior and now write $s=|\lambda_N|/(2\eta)$. Exactly,
$$
B_N/\pi_{\min}=P_+(S_N\le s)+E_+\!\left[e^{-2\eta(S_N-s)}\,\mathbf1_{\{S_N>s\}}\right].
$$
The second term is at most $\sup_k P_+(S_N=k)/(1-e^{-2\eta})$. The Fourier modulus bound just proved, applied at $\theta=\eta$, bounds that supremum by $O((Nt^4)^{-1/2})$. Thus the second term is $O(m^{-1/2})$. Berry–Esseen applies to the first term with error $O((Nt^4)^{-1/2})$ since the third centered absolute moment is $O(t^4)$ and the variance is comparable to $t^4$. This proves the uniform critical law. Expanding $\eta$ gives the displayed exact centering and width.

For $\kappa<8/3$, the tilted equivalent gives the rate, using $\log(w_N/\pi_{\min})=|\lambda_N|/2$ and a prefactor with logarithm $O(\log m)$. For $\kappa>8/3$, $z_N\to+\infty$. At $\kappa=8/3$, along any subsequence on which $z_N$ stays bounded below the normalized risk stays bounded away from zero. Along a subsequence with $z_N\to-\infty$, the mean-value theorem for $K'$ between $\theta_N$ and the corresponding physical tilt $\pm\eta$ gives $(\eta-|\theta_N|)\sqrt{v_N}\sim -z_N$. The sharp equivalent therefore still applies. Its geometric prefactor has logarithm $o(m)$, by that separation and $\eta\sqrt{v_N}\asymp\sqrt m$. The rate is zero also along that subsequence. Together these prove the asserted rate. The prior enters only through the decision and the change of measure. The compressed states remain the identical pair of §171.

## 追加锚（本行以下为增补区）

## 174. The physical flag experiment and its two-group benchmark

**定理 174.1 (Exact two-group partition risk on a growing midpoint grid).** Let $z_j$ be the $2m$ equal-weight midpoints of $[-1,1]$, with $m\to\infty$, and write $E$ for their average and $v=Ez_j^2$. Take $c,t\downarrow0$ with $t(1+|\log t|)=o(c^2)$ and set
$$
\begin{gathered}
\alpha=2t^2-2t^4,\quad k_t=(1-2t^2)\sqrt{1-t^2},\quad
n_j=(1-\alpha)(1-tc z_j),\quad k_j=k_t+c z_j,\quad s_j^2=1-c^2z_j^2,\\
b_t=\alpha/t^2-E(k_j^2/n_j),\qquad W_j=b_t\,s_j^2/(1-c^2 v).
\end{gathered}
$$
Use source and reference states $\rho=\bigoplus_j w_j A_j$, $\sigma=\bigoplus_j w_j B_j$, with $w_j=1/(2m)$ and
$$
A_j=\begin{pmatrix}n_j&t k_j\\ t k_j&t^2(k_j^2/n_j+W_j)\end{pmatrix},\qquad
B_j=\begin{pmatrix}1-t^2&t\sqrt{1-t^2}\,c z_j\\t\sqrt{1-t^2}\,c z_j&t^2\end{pmatrix}.
$$
Here the environment is the flag and the retained system is the qubit. Write $P,Q$ for the retained marginals, $\Delta=D(\rho\Vert\sigma)-D(P\Vert Q)$, and $\varepsilon=tc$. Then $\Delta\sim\frac32\varepsilon^2v$, and the optimal $N$-copy equal-prior Bayes risk among encoders which partition the flag into at most two classical groups and recompute the ordinary benchmark converges to $\Phi(-3\sqrt{\Lambda/8})$ when $N\Delta\to\Lambda\in(0,\infty)$. The original ordinary benchmark has conditional flag weights $w_j(1+2\varepsilon z_j+O(t^2))$, uniformly in the grid.

*Proof.* Since $Ez=0$, the marginals are exactly
$$
P=\begin{pmatrix}1-\alpha&t k_t\\t k_t&\alpha\end{pmatrix},\qquad Q=\operatorname{diag}(1-t^2,t^2).
$$
The source Schur coefficients are $t^2W_j$ and the reference ones are $t^2s_j^2$. Uniformly in the flags, $W_j=s_j^2+O(t)$, so all blocks are positive for small parameters. The retained entropy is $(1-2t^2)t^2\log((1-t^2)/t^2)$.

For the joint entropy expansion let $u=c z_j$, $k=1+u$, and $s^2=1-u^2$. The source high eigenvalue is $1-tu+t^2(-2+k^2)+O(t^3)$ and the low eigenvalue is $t^2W_j(1+O(t^2))$. The low reference eigenvalue is $t^2s^2(1+O(t^2))$ and its unit vector has upper component $-tu+O(t^3)$. The source population of this line is $t^2(1+W_j)+O(t^3)$. Thus the leading joint logarithmic term is $-t^2\log t^2$ and cancels the retained entropy term. The remaining joint coefficient after averaging is
$$
E[-2+k^2+u^2/2+s^2-\log s^2]=c^2v/2+E[-\log(1-c^2z^2)] .
$$
This follows by expanding the high eigenvalue times its logarithm and using $W_j=s^2+O(t)$ in the low logarithms. The normalized regular error is $O(t(1+|\log t|))$ because $s^2,W_j$ have common positive floors and all entries are uniformly bounded. The equal flag weights cancel inside the logarithmic differences. Hence $\Delta\sim 3\varepsilon^2v/2$.

For a partition let $r_g=E[z\mid g]$ and $w_g$ be the group weights. The average reference block is exactly $B_j$ with $z_j$ replaced by $r_g$. Its square root has leading entries $(1,tc r_g,t\sqrt{1-c^2r_g^2})$ in high diagonal, off-diagonal and low diagonal order, with errors $O(t^2)$. Use the actual likelihood $Q^{-1/2}PQ^{-1/2}$, whose respective entries are $(1+O(t^2),1+O(t^2),2+O(t^2))$. The recomputed benchmark then has group weights $w_g(1+2\varepsilon r_g+O(t^2))$. The source weights are $w_g(1-\varepsilon r_g+O(t^2))$. Taking singleton groups gives the original flag statement.

The normalized group states of the source and benchmark have cross coefficients $t(1+c r_g)+O(t^2)$ and $t(c r_g+\sqrt{1-c^2r_g^2})+O(t^2)$, respectively. Both have leading rare Schur coefficient $t^2(1-c^2r_g^2)$. For the source this follows from $E[s_j^2\mid g]+\operatorname{Var}(c z\mid g)=1-c^2r_g^2$. For the benchmark it follows either by its determinant or by multiplying the two square roots around the likelihood, whose determinant is $1+O(t^2)$. For positive qubit blocks $U,V$ the squared root fidelity is $\operatorname{Tr}(UV)+2\sqrt{\det U\det V}$. Expanding it at the displayed entries bounds the conditional squared Bures distance by $O(t^2c^4+t^3)$ uniformly in $g$. Indeed the coefficient of $t^2$ for normalized blocks is the squared cross-coefficient difference plus the squared difference of square roots of the two rare Schur coefficients after factoring out $t^2$. Thus common preparation of the normalized source qubit conditional on the flag simulates the group experiment in both directions with vanishing product error, since $N(t^2c^4+t^3)=o(1)$. The $O(t^2)$ errors in the weights can be removed with squared Hellinger cost $O(t^4)$ and vanish in products as well.

The resulting classical binary experiment has weights $w_g(1-\varepsilon r_g)$ and $w_g(1+2\varepsilon r_g)$. If $E r_g^2$ has a limit, its log-likelihood increments have leading opposing means of magnitude $\frac92\varepsilon^2 E r_g^2$ and variance $9\varepsilon^2 E r_g^2$. Boundedness gives the triangular central limit theorem and a limiting risk $\Phi(-\frac32\sqrt{\lim N\varepsilon^2 E r_g^2})$. At a zero limiting second moment the same expression follows from the vanishing product Hellinger distance. The estimates were uniform over partitions.

The maximum limiting $E r_g^2$ for at most two groups is $1/4$. For the uniform continuum law, a cell of length $\ell$ contributes at least $\ell^3/24$ to squared quantization error, since at fixed measure the minimum of the integral of squared distance to a prescribed center is attained by the interval centered there. Summing and minimizing over the two cell lengths gives the lower bound $1/12$ on error, attained by the two equal intervals. The minimum grid error converges to the same value. Given any grid partition, assign each point's entire centered grid interval to its group and use its grid center for the continuum error. The continuum error differs by $O(1/m^2)$ from the grid error, because the conditional interval displacement has zero mean and variance $O(1/m^2)$. Conversely the two equal grid halves achieve the limit. Now $v\to1/3$ and $N\varepsilon^2\to2\Lambda$, proving the sharp risk.

## 175. Noncommuting qubit flags separate forward transport and recomputation

**定理 175.1 (A qubit flag encoder strictly improves the two-group recomputed risk).** Use the same physical states and limit as in Theorem 174.1, with $N\Delta$ always normalized by the original input loss. There is a measure-and-prepare flag CPTP map into a qubit with noncommuting output states, preserving $P,Q$, for which the recomputed benchmark and source admit an $N$-copy test with limiting risk strictly below $\Phi(-3\sqrt{\Lambda/8})$ for every fixed $\Lambda>0$. The forward image of the original benchmark and the recomputed benchmark also have a strictly positive limiting lower bound on their $N$-copy trace distance.

*Proof.* Let $X,Z$ be Pauli matrices, and encode flag $z_j$ as the pure state
$$
\tau_j=\tfrac12\left(I+\frac{\lambda Z+z_j X}{\sqrt{\lambda^2+z_j^2}}\right),\qquad \lambda>0.
$$
The map measures the original orthogonal flag and prepares $\tau_j$, so it is trace preserving and leaves the retained marginals invariant. Write $A=E\tau_j=(I+a Z)/2$ and $B=E[z_j\tau_j]=(b/2)X$, exactly by symmetry. For fixed $\lambda$ their limits are
$$
H=\operatorname{arsinh}(1/\lambda),\qquad
a_*=\lambda H,\qquad b_*=\tfrac12(\sqrt{1+\lambda^2}-\lambda^2 H).
$$
The limiting $a_*$ is strictly between zero and one, so the finite $A$ have a common positive spectral floor. The flag marginal of the compressed source is $A-\varepsilon B+O(t^2)$. Its compressed reference is
$$
\Sigma=\begin{pmatrix}
(1-t^2)A&t\sqrt{1-t^2}\,cB\\
t\sqrt{1-t^2}\,cB&t^2 A
\end{pmatrix}.
$$
Write $\sqrt{\Sigma}=\begin{pmatrix}J&tK\\tK^*&tF\end{pmatrix}$. Squaring gives $K^*K+F^2=A$, $J^2=(1-t^2)A-t^2KK^*$, and $JK+tKF=\sqrt{1-t^2}\,cB$. The first equation bounds $K,F$. The second gives $J=\sqrt A+O(t^2)$ using the common spectral floor. From the last equation, absorb the term $tJ^{-1}KF$ for small $t$ to get $K=O(c)$ and then $K=c A^{-1/2}B+O(tc)$.

The ordinary benchmark is $\sqrt{\Sigma}(Q^{-1/2}P Q^{-1/2}\otimes I)\sqrt{\Sigma}$. Taking its flag marginal, the high retained block has the order-$t$ contribution $t(JK^*+KJ)$ and the low block is $O(t^2)$. Its flag marginal is therefore
$$
A+\varepsilon\bigl(A^{1/2}B A^{-1/2}+A^{-1/2}B A^{1/2}\bigr)+O(t^2)
=A+\frac{2\varepsilon}{\sqrt{1-a^2}}B+O(t^2).
$$
The last equality uses the off-diagonal position of $B$ in the eigenbasis of $A$. Measure $X$ on each output flag. The positive-outcome probabilities are $1/2-\varepsilon b/2+O(t^2)$ and $1/2+\varepsilon b/\sqrt{1-a^2}+O(t^2)$. Their equal-prior $N$-copy optimal risk tends to
$$
\Phi\!\left(-\sqrt{\Lambda/2}\,b_*\left(1+\frac{2}{\sqrt{1-a_*^2}}\right)\right).
$$
For Bernoulli probabilities near $1/2$ separated by $\delta$, the log-likelihood means are asymptotic to $\pm2\delta^2$ and its variance to $4\delta^2$. This gives the formula by the triangular central limit theorem, since $t^2=o(\varepsilon)$ and $N\varepsilon^2\to2\Lambda$. A collective measurement on the physical output can in particular use this test.

Strictness already holds at $\lambda=1/8$. The estimates $11/4<\operatorname{arsinh}(8)<14/5$ follow by comparing the exponentials of the bounds with $16<8+\sqrt{65}<161/10$. The positive exponential Taylor series through degree 20 gives the upper comparison at $14/5$, and bounding the remaining geometric tail gives the lower comparison at $11/4$. Also $\sqrt{65}/8>1007/1000$. Thus $a_*>11/32$, $b_*>3853/8000$, and $\sqrt{1-a_*^2}<47/50$. Their resulting lower bound $(3853/8000)(147/47)$ on the coefficient exceeds $3/2$.

Finally the forward image of the original benchmark has flag marginal $A+2\varepsilon B+O(t^2)$ by Theorem 174.1. The difference between its positive $X$ probability and the recomputed one is first-order $\varepsilon b(1/\sqrt{1-a^2}-1)$ in absolute value. The same Bernoulli comparison shows that the lower limit of the half trace norm between the two benchmark products is at least
$$
1-2\Phi\!\left(-\sqrt{2\Lambda}\,b_*\left(\frac1{\sqrt{1-a_*^2}}-1\right)\right)>0 .
$$
This bound uses the actual forward map and the benchmark recomputed from the actual retained marginals and compressed reference.

## 追加锚（本行以下为增补区）

## 176. Sharp score for quantum flags with a fixed spectral floor

**定理 176.1 (The compressed ordinary score at leading order).** Keep the source and reference construction of §174, allowing any finite flag laws with real $z_j\in[-1,1]$ and $Ez_j=0$. For any flag channel write $\tau_j$ for its output on $|j\rangle\langle j|$, $A=E\tau_j$ and $B=E(z_j\tau_j)$. Assume $A$ has a uniform positive spectral floor and $\|B\|_2$ has a positive lower bound. Let $\Delta_T$ be the compressed relative entropy loss and $e_T$ the full trace-norm error of the recomputed ordinary benchmark. In the same limit $t(1+|\log t|)=o(c^2)$, $c,t\downarrow0$, with $\varepsilon=tc$,
$$
\begin{gathered}
\Delta_T/\varepsilon^2=G_A(B)+o(1),\qquad e_T/\varepsilon=\|E_A(B)\|_1+o(1),\\
G_A(B)=\tfrac12\operatorname{Tr} B\,D\log_A(B)+\operatorname{Tr}BA^{-1}B,\\
E_A(B)=B+A^{1/2}BA^{-1/2}+A^{-1/2}BA^{1/2}.
\end{gathered}
$$
For every positive definite density $A$ and Hermitian $B$ one has $\|E_A(B)\|_1^2\le 6 G_A(B)$. For $B\ne0$, equality holds exactly when $B=\gamma AU$ with $\gamma>0$ and $U$ a self-adjoint unitary commuting with $A$. If $B$ is traceless this requires $\operatorname{Tr}AU=0$. Consequently $e_T^2/\Delta_T\le6+o(1)$ on this fixed-floor class, with attainment in the limit by the two equal groups of §174. On the transverse preparation of §175, the limit is strictly below six even though its copywise decision risk improves on the two groups.

*Proof.* The physical input is block diagonal in the original flag. Every flag channel therefore acts on it by preparing the states $\tau_j$, so no restrictions on their commutation are needed. In the retained qubit blocks, both compressed inputs have high block $A+tH+t^2E+O(t^3)$, cross block $tK+O(t^3)$, and low block $t^2L+O(t^3)$. The reference coefficients $(H,E,K,L)$ are $(0,-A,cB,A)$ and the source coefficients are $(-cB,-2A,A+cB,2A+2cB)$. For the last coefficient use $k_j^2/n_j+W_j=2+2c z_j+O(t)$ from the definitions. Their leading Schur blocks coincide in
$$
S=A-c^2 BA^{-1}B.
$$
The spectral floors for $A$ and $S$ are positive and uniform for small $c$. Also $\|B\|_1\le1$ because $\tau_j$ are density matrices and $|z_j|\le1$. All constants in the expansions can be chosen in terms of the fixed floor alone, which also bounds the output dimension.

For each input, its high spectral space is the graph of $tR+O(t^2)$ with $R=K^*A^{-1}$. This follows from the separated spectral projection around the spectrum of $A$, by differentiating its commutation with the matrix. Its canonical high isometry has top block $I-t^2R^*R/2+O(t^3)$ and bottom $tR+O(t^2)$. The complementary low isometry has blocks $-tR^*+O(t^2)$ and $I+O(t^2)$. The projection and both isometries admit these expansions with uniform errors by the spectral floor. Thus the high block of each state in its own basis is
$$
X=A+tH+t^2\bigl(E+\tfrac12\{A^{-1},KK^*\}\bigr)+O(t^3),
$$
and the low block in that basis is $t^2 S+O(t^3)$.

Denote the respective high blocks by $X_\rho,X_\sigma$ and the source on the reference high isometry by $X_{\rho\mid\sigma}$. The source on the reference low isometry has coefficient
$$
L_\rho-R_\sigma K_\rho-K_\rho^*R_\sigma^*+R_\sigma A R_\sigma^*=S+A .
$$
On the high sector, multiplying the two isometries out gives
$$
X_\rho-X_{\rho\mid\sigma}
=t^2\left[A+c\left(B-\tfrac12(ABA^{-1}+A^{-1}BA)\right)\right]+O(t^3).
$$
The term proportional to $c$ has zero trace against $\log A$ by cyclicity. Also
$$
\operatorname{Tr}X_\rho(\log X_\rho-\log X_\sigma)
=\operatorname{Tr}(X_\rho-X_\sigma)
 +\tfrac12 t^2c^2\operatorname{Tr} B\,D\log_A(B)+O(t^3).
$$
This is the Hessian expansion of $\operatorname{Tr}X\log X$ with the trace term for unnormalized high blocks. That trace term is $O(t^3)$ because the two full states have trace one and their own low traces both have the leading value $t^2\operatorname{Tr} S$. Replacing $X_\rho$ by $X_{\rho\mid\sigma}$ in the reference logarithm expectation adds $t^2\operatorname{Tr}A\log A+O(t^3)$. In the low sector use $\log(t^2S+O(t^3))=(\log t^2) I+\log S+O(t)$. The low contribution to the joint relative entropy is therefore $-t^2\log t^2-t^2\operatorname{Tr} A\log S+O(t^3(1+|\log t|))$. The retained logarithmic term cancels the term $-t^2\log t^2$. As a result
$$
\Delta_T/t^2=\tfrac12 c^2\operatorname{Tr}B\,D\log_A(B)
+\operatorname{Tr}A(\log A-\log S)+O(t(1+|\log t|)).
$$
Diagonal evaluation gives $\operatorname{Tr}A\,D\log_A(C)=\operatorname{Tr} C$ for any Hermitian $C$. Expanding $\log S$ in $c^2$ gives a remainder $O(c^2)+O(t(1+|\log t|)/c^2)$ after division by $\varepsilon^2$.

For the trace norm, the reference square root of §175 gives $J=\sqrt A+O(t^2)$, $K_0=cA^{-1/2}B+O(tc)$, and its factored low block $F=(A-K_0^*K_0)^{1/2}=\sqrt A+O(c^2)$. The source minus benchmark high block is $-\varepsilon E_A(B)+O(t^2)$. The benchmark cross block is $t(JK_0+JF)+O(t^2)=t(A+cB)+O(tc^2+t^2)$, so it agrees to within $o(\varepsilon)$ with the source cross block. Both low blocks are $O(t^2)=o(\varepsilon)$. After division by $\varepsilon$, the trace norm remainder is $O(c)+O(t/c)$, using the dimension bound.

For the inequality diagonalize $A$ with eigenvalues $\lambda_i$. Let $\ell_{ij}$ be the divided difference of $\log$ at $\lambda_i,\lambda_j$, with value $1/\lambda_i$ on equal eigenvalues, and put
$$
W_{ij}=\tfrac12(\ell_{ij}+\lambda_i^{-1}+\lambda_j^{-1}),\qquad
m_{ij}=1+\sqrt{\lambda_i/\lambda_j}+\sqrt{\lambda_j/\lambda_i}.
$$
Then $G_A(B)=\sum_{ij}W_{ij}|B_{ij}|^2$ and $E_A(B)_{ij}=m_{ij}B_{ij}$. With $u=(\lambda_i-\lambda_j)/(\lambda_i+\lambda_j)$, $s=\sqrt{1-u^2}$ and $h=\operatorname{atanh}(u)/u$ (value one at zero), direct algebra gives
$$
6W_{ij}(\lambda_i+\lambda_j)/2-m_{ij}^2=3(h-1)+2(1/s-1)^2\ge0.
$$
Equality in this scalar inequality occurs only at equal eigenvalues. For any self-adjoint contraction $V$, weighted Cauchy–Schwarz gives
$$
|\operatorname{Tr}VE_A(B)|^2
\le G_A(B)\sum_{ij}\frac{m_{ij}^2}{W_{ij}}|V_{ij}|^2
\le 6G_A(B)\operatorname{Tr}AV^2
\le 6G_A(B).
$$
Take $V=\operatorname{sign}(E_A(B))$. Equality for $B\ne0$ forces $V^2=I$ and $[V,A]=0$ by strictness on unequal eigenvalues. Equality in the weighted Cauchy–Schwarz step then requires $B=\gamma AV$ for a positive scalar. Conversely substitution gives equality for these matrices. In the two equal groups, $A=I/2$ and $B$ is a positive multiple of the difference of the two rank-one projections, giving attainment. For §175 the nonzero $B$ is transverse to $A$ and $a_*>0$. Its limiting score is
$$
\frac{(1+2/\sqrt{1-a_*^2})^2}
{\tfrac12\operatorname{atanh}(a_*)/a_*+1/(1-a_*^2)}
<6,
$$
by the same strict scalar inequality.

## 追加锚（本行以下为增补区）

## 177. Finite crossover as the averaged flag loses its spectral floor

**定理 177.1 (Transverse qubit flag collapse at a finite ratio).** Use the physical real flag family of §174 and a qubit output channel with $A=E\tau_j=\operatorname{diag}(1-\delta,\delta)$ and $B=E(z_j\tau_j)=\beta\sqrt{\delta(1-\delta)}X$, where $\beta\in[-1,1]$ and $X$ is Pauli $X$. Let $t\downarrow0$, allow $c\in[0,c_0]$ for fixed $c_0<1$, and assume $x_t=\delta/t^2$ stays in a fixed compact subset of $(0,\infty)$. Put
$$
M=\begin{pmatrix}1&c\beta\sqrt{x_t}\\c\beta\sqrt{x_t}&x_t\end{pmatrix}.
$$
For the actual compressed loss $\Delta_T$ and ordinary benchmark error $e_T$, uniformly in this region,
$$
\Delta_T/t^2=-(\log M)_{11}+O(t(1+|\log t|)),\qquad
e_T/t=\sqrt{8\bigl(1-(\sqrt M)_{11}\bigr)}+O(t).
$$
In particular if $x_t\to x\in(0,\infty)$ and $c\beta\to u$ with $0<|u|<1$, the limiting score $e_T^2/\Delta_T$ is strictly less than four.

In the joint weak-angle regime $c\downarrow0$, $t(1+|\log t|)=o(c^2)$, $x_t\to x\in(0,\infty)$, and $\beta\to\beta_*\ne0$, the exact limits are
$$
\frac{\Delta_T}{(tc)^2}\longrightarrow \beta_*^2\,\frac{x(x-1-\log x)}{(x-1)^2},
\qquad
\frac{e_T}{tc}\longrightarrow 2|\beta_*|\frac{\sqrt x}{1+\sqrt x}.
$$
At $x=1$ the first coefficient is $\beta_*^2/2$. The limiting score is $4(\sqrt x-1)^2/(x-1-\log x)$ for $x\ne1$, and two for $x=1$. It is strictly less than four for every fixed finite $x>0$.

*Proof.* Order the coordinates as $(\text{retained}+,\,\text{flag}+)$, $(\text{retained}-,\,\text{flag}+)$, $(\text{retained}+,\,\text{flag}-)$, and $(\text{retained}-,\,\text{flag}-)$. The reference separates into two actual two-by-two blocks. The block on the middle pair is $t^2(M+O(t^2))$ and $M$ has a uniform positive spectral floor. The other block has first diagonal $1+O(t^2)$, last diagonal $\Theta(t^4)$ and cross term $O(t^2 c)$. Its determinant is $(1-t^2)t^2\delta(1-\delta)(1-c^2\beta^2)$. It therefore has a bright eigenvalue $1+O(t^2)$ and a smallest eigenvalue $\Theta(t^4)$, with eigenvectors rotated by $O(t^2 c)$ from the first and last coordinates.

For the source, the block on the middle pair is $t^2(M+P_1+O(t))$, where $P_1=\operatorname{diag}(1,0)$. Its first-to-middle row is $(t+O(t^3),O(t^2 c))$. These follow directly from the §174 blocks after averaging, using $k_j^2/n_j+W_j=2+2c z_j+O(t)$, which is uniform for $c\le c_0$. Every averaged off-diagonal flag remainder carries the factor $\sqrt{\delta(1-\delta)}$. In fact $|E[f(z_j)(\tau_j)_{+,-}]|\le\|f\|_\infty\sqrt{\delta(1-\delta)}$ by positivity and Cauchy–Schwarz. The first-to-last source entry is $O(t^2c)$, the last diagonal is $O(t^4)$, and the middle-to-last source column is $O(t^3)$. The source population of the reference's smallest eigenvector remains $O(t^4)$ since its first-coordinate amplitude is $O(t^2c)$ and positivity bounds the cross term.

Removing the source's separated bright spectral line subtracts $t^2P_1+O(t^3)$ on the middle pair. To see this, the high line's graph over the first coordinate has first-order column $(t,0,0)^{\mathsf T}$ into the other three coordinates. On its orthogonal complement the second-order correction to the low block is the negative outer product of the first-to-low couplings divided by the leading high entry one. The reduced low matrix divided by $t^2$ thus differs from $M\oplus0$ by $O(t)$. Its two comparable eigenvalues agree with those of $t^2M$ to $O(t^3)$. The smallest source eigenvalue is $O(t^4)$ by the Rayleigh quotient on the last coordinate. The source and reference bright eigenvalues differ by $O(t^3)$ because both have trace one and their two comparable eigenvalue sums agree to $O(t^3)$. The bright source population in the reference frame is $1+O(t^2)$. Since the bright reference log is $O(t^2)$, the total bright contribution to the joint relative entropy is $O(t^3)$.

The smallest eigenvalues contribute $O(t^4(1+|\log t|))$ to the joint entropy. For the comparable pair, use the source's eigenvalues of $t^2(M+O(t))$ in its entropy and its population $t^2(M+P_1+O(t))$ against the reference's logarithm in the physical frame. The uniform floor of $M$ bounds the logarithm perturbations. This gives the joint loss contribution
$$
-t^2\log t^2-t^2\operatorname{Tr}P_1\log M+O(t^3(1+|\log t|)).
$$
The exact retained entropy in §174 cancels the first term. This proves the asserted compressed loss.

The positive reference root on the middle pair is $t\sqrt M+O(t^3)$. Its first diagonal is $1+O(t^2)$, last diagonal is $O(t^2)$ and first-to-last cross entry is $O(t^2c)$, by the positive two-by-two root formula on the other block. The retained likelihood acts as identity on the flag and has leading retained entries $(1,1;1,2)$. Multiplying the two roots around it, the only order-$t$ off-diagonal row of the benchmark is the first-to-middle row $t((\sqrt M)_{11},(\sqrt M)_{12})$. The corresponding source row is $t(1,0)$ and the bright diagonals agree up to $O(t^2)$. All other entries of the difference are $O(t^2)$. Hence the norm of the leading difference is twice the length of that row difference. The identity $(\sqrt M)_{11}^2+|(\sqrt M)_{12}|^2=M_{11}=1$ yields the displayed norm. If $c\beta$ tends to a nonzero $u$, then $y=(\sqrt{M_*})_{11}$ lies in $(0,1)$, where $M_*$ is the limiting matrix. Strictness of $y<1$ follows because the first vector is no eigenvector of $M_*$. Applying scalar Jensen to the spectral measure of $\sqrt{M_*}$ at that vector gives $-(\log M_*)_{11}\ge -2\log y>2(1-y)$, proving the bound below four.

For the weak-angle limit, the diagonal resolvent formula gives
$$
-(\log M)_{11}
=\int_0^\infty \frac{c^2\beta^2 x_t\,dv}
 {(1+v)\big((1+v)(x_t+v)-c^2\beta^2 x_t\big)}
=c^2\beta^2\,\frac{x_t(x_t-1-\log x_t)}{(x_t-1)^2}+O(c^4).
$$
The fraction has continuous value $1/2$ at one, as follows from the integral $\int_0^\infty(1+v)^{-3}dv$. The off-diagonal entry of $\sqrt M$ is $c\beta\sqrt{x_t}/(1+\sqrt{x_t})+O(c^3)$ by the two-by-two square root formula, and $1-(\sqrt M)_{11}=O(c^2)$. Expanding the norm of the row gives the other limit. For $x\ne1$, the strict score bound follows from $x-1-\log x-(\sqrt x-1)^2=2(\sqrt x-1-\log\sqrt x)>0$. The formula at one gives two. These ratios occur on actual encoders. For instance, on the symmetric uniform grid prepare the pure states with common diagonal $A$ and off-diagonal $\sqrt{\delta(1-\delta)}\operatorname{sign}(z_j)$. Then $\beta=E|z_j|\to1/2$, and the two outputs generally fail to commute.

## 追加锚（本行以下为增补区）

## 178. A uniform score bound across the two collapsing endpoints

**引理 178.1 (Exact resolvent residual for a partial trace).** Let $\rho,\sigma$ be faithful density matrices on a finite bipartite space with retained marginals $P,Q$. Write $L_M$ and $R_M$ for left and right multiplication by $M$. For $u>0$ define
$$
T_u=L_\sigma+uR_\rho,\qquad
K_u=(L_Q+uR_P)^{-1}P,\qquad
E_u=\rho-\sigma(K_u\otimes I)-u(K_u\otimes I)\rho .
$$
Using the Hilbert–Schmidt inner product,
$$
D(\rho\Vert\sigma)-D(P\Vert Q)=\int_0^\infty\langle E_u,T_u^{-1}E_u\rangle\,du .
$$

*Proof.* Apply the integral formula for $-\log$ to the positive relative modular operator $L_\sigma R_\rho^{-1}$ on the vector $\sqrt\rho$. The left and right operators commute. The inverse of the shifted modular operator is $R_\rho^{1/2}T_u^{-1}R_\rho^{1/2}$, so its expectation is $\langle\rho,T_u^{-1}\rho\rangle$. The constant subtractions cancel between the full and retained integrals. This full resolvent value is the maximum over $Z$ of $2\operatorname{Re}\langle\rho,Z\rangle-\langle Z,T_uZ\rangle$. Restriction to $Z=K\otimes I$ gives exactly the retained quadratic by the partial trace, with optimum $K_u\otimes I$. The difference between the two optima is the squared residual norm in the statement by completing the square. In particular the integrand after subtraction is nonnegative.

**定理 178.2 (Sharp asymptotic coefficient four for collapsing sign preparations).** Take the physical real flag family of §174 with any symmetric finite law of $z\in[-1,1]$. Encode each sign into a qubit with common diagonal $A=\operatorname{diag}(1-\delta,\delta)$ and off-diagonal $\operatorname{sign}(z)\sqrt{\delta(1-\delta)}$. At $z=0$ prepare $A$. Let $\beta=E|z|>0$, $q_0=1-t^2$, $q_1=t^2$, $a_+=1-\delta$, $a_-=\delta$, and $x=q_0a_-/(t^2a_+)$. Put
$$
F(x)=\frac{x(x-1-\log x)}{(x-1)^2},\qquad
L(x)=\frac{\sqrt x}{1+\sqrt x},\qquad F(1)=\tfrac12 .
$$
As $t,c,\delta\downarrow0$, the norm error and true loss of the compressed ordinary experiment obey
$$
\begin{aligned}
e_T&=2tc\beta\sqrt{q_0}\,a_+ L(x)(1+O(c+t+\sqrt\delta)),\\
\Delta_T&\ge (1-O(c))(tc)^2\beta^2q_0 a_+ F(x).
\end{aligned}
$$
The estimates are uniform in the relative rates of $t,c,\delta$ and in the symmetric flag law. In particular, $e_T^2/\Delta_T\le4+o(1)$, and this ratio tends to zero when $x\to0$. The coefficient four is sharp for a joint sequence with $x\to\infty$.

*Proof.* Write $R,S$ for the actual encoded source and reference. Their products at $c=0$ are $R_0=P\otimes A$ and $S_0=Q\otimes A$. The original physical two-by-two blocks, conjugated by $\operatorname{diag}(1,1/t)$, have uniform positive spectral floors at $c=0$, and the scaled perturbations are $O(c)$ uniformly in $z,t$. This follows from the explicit coefficients of §174, with $W_j$ uniformly positive for small $t,c$. The original blocks are consequently between $1\pm O(c)$ times their $c=0$ counterparts in Loewner order. Positive encoding gives the same comparison for $R,S$ against $R_0,S_0$. It follows that $T_u^{-1}\ge(1-O(c))(L_{S_0}+uR_{R_0})^{-1}$ as operators on Hilbert–Schmidt space, uniformly in $u$ and $\delta$.

The diagonal flag blocks of $R-R_0$ and $S-S_0$ vanish exactly since the prepared diagonal is constant. Put $k=c\beta$ and $s=\sqrt{q_0}$. In each off-diagonal flag block, factor out $k\sqrt{a_+a_-}$. The remaining matrices on the retained space are
$$
C=\begin{pmatrix}-t(1-\alpha)&t\\t&t^2d\end{pmatrix},\qquad
D=\begin{pmatrix}0&ts\\ts&0\end{pmatrix},
$$
for source and reference respectively, where $d=2+O(t)$ uniformly in the law and $\beta$. To derive the low source entry, pair $z$ with $-z$. The $W_j$ are even in $z$. If $b=cz>0$, the difference between the corresponding terms $k_j^2/n_j$ is exactly
$$
\frac{2b\bigl(2k_t+t(k_t^2+b^2)\bigr)}{(1-\alpha)(1-t^2b^2)}.
$$
Thus $d$ is the average of the positive coefficient of $2b$ under weights proportional to $|z|$, establishing the uniform estimate.

Diagonalize $P$ by $U=\begin{pmatrix}s&-t\\t&s\end{pmatrix}$, so $P=UQU^*$. Write $C^P=U^* C U$. Its $00$ entry is $-t+O(t^2)<0$ and its $10$ entry is $t+O(t^2)>0$. In left $Q$ and right $P$ eigenbases, $(K_u)_{lr}=U_{lr}q_r/(q_l+u q_r)$ and $(I-uK_u)_{lr}=U_{lr}q_l/(q_l+u q_r)$. The source-reference residual in Lemma 178.1 vanishes at the product pair. After factoring out $k\sqrt{a_+a_-}$, its retained $00$ entry on either off-diagonal flag block is
$$
\frac{s C^P_{00}}{1+u}
-\frac{tq_0 C^P_{10}}{q_0+u q_1}
-\frac{t^2s q_0}{q_1+u q_0}.
$$
All three terms are negative. Keep just the last term, using the flag row $-$ and column $+$, in the positive product-resolvent quadratic. The corresponding denominator is $a_-q_0+u a_+q_0$. We obtain
$$
\Delta_T\ge(1-O(c))k^2a_+a_-\int_0^\infty
\frac{(t^2s q_0/(q_1+u q_0))^2}{a_- q_0+u a_+q_0}\,du .
$$
The substitution $u=t^2v/q_0$ evaluates the integral with its prefactor as $k^2t^2 q_0a_+F(x)$, using the integral for $F$ in §177.

To estimate the norm uniformly, put $x_i=\sqrt{q_0a_i}$ and $y_i=t\sqrt{a_i}$ for each flag. The reference's block on high flag $i$ and low opposite flag $j$ has diagonal $x_i^2,y_j^2$ and cross entry $k x_i y_j$. Its positive root has cross entry
$$
o_i=\frac{k x_i y_j}{\sqrt{x_i^2+y_j^2+2\nu x_i y_j}},\qquad \nu=\sqrt{1-k^2}.
$$
The denominator is $(x_i+y_j)(1+O(k^2))$ uniformly. The sum of the changes in its two diagonal roots relative to $x_i,y_j$ is $O(k^2 x_i y_j/(x_i+y_j))$. Indeed the top diagonal root is $x_i(x_i+\nu y_j)/\sqrt{x_i^2+y_j^2+2\nu x_i y_j}$. Its derivative in $\nu$ is bounded by $C x_i y_j^2/(x_i+y_j)^2$ for $\nu$ near one. Exchanging $x_i,y_j$ gives the other derivative. This bounds the diagonal changes by $O(|k|\,|o_i|)$ even when $x_i/y_j$ degenerates.

In particular $o_-=kt\sqrt{a_+}L(x)(1+O(k^2))$ and $|o_+/o_-|\le C(t+\sqrt\delta)$. The benchmark at $k=0$ is exactly $P\otimes A$. Its term linear in $o_-$ has two conjugate high-flag off-diagonal entries multiplied by $x_+(1-2t^2)$. Its other linear entries have an additional factor $O(t+\sqrt\delta)$ because their unperturbed diagonal roots are at most $O(t+\sqrt\delta)$. The terms from $o_+$, the diagonal changes, and the quadratic root perturbation are smaller by $O(t+\sqrt\delta+|k|)$ relative to $|o_-|$. Finally, the source changes from its product by $O(|k|t\sqrt\delta)=O((t+\sqrt\delta)|o_-|)$ by the exact matrix $C$. This yields the asserted relative norm estimate.

The elementary inequality $x-1-\log x\ge(\sqrt x-1)^2$ gives $F(x)\ge L(x)^2$ including at one, and $L(x)^2/F(x)\to0$ as $x\to0$. The loss and norm estimates prove the uniform score conclusions. To see sharpness, use the symmetric midpoint law and take a sequence of finite crossover ratios tending to infinity. At each ratio choose $t,c$ sufficiently far into the weak-angle scale of Theorem 177.1. The corresponding exact limiting scores tend to four, and the parameters can be chosen so that $t,c,\delta$ all tend to zero.

## 追加锚（本行以下为增补区）

## 179. Arbitrary transverse preparations and vanishing first moments

**定理 179.1 (Sharp uniform score for transverse collapses).** Use the real flag family of §174 and any sequence of qubit flag encoders with preparations $\tau_j$. Assume
$$
A=E\tau_j=\operatorname{diag}(a,\delta),\quad a=1-\delta,\qquad
B=E(z_j\tau_j)=\beta\sqrt{a\delta}\,X,
$$
where $\beta$ is real, $|\beta|\le1$, and $X$ is Pauli $X$. Let $t,c,\delta\downarrow0$ at arbitrary relative rates. The actual compressed ordinary score satisfies $\limsup e_T^2/\Delta_T\le4$ on positive-loss instances, with sharp constant four. The preparations, their higher moments and $\beta$ may vary with the parameters, including $\beta=0$.

If $|\beta|$ stays bounded away from zero, write $s=\delta/t^2$. Then, uniformly over the entire positive $s$ axis,
$$
\Delta_T=(1+o(1))c^2\beta^2\delta\, f(s),\qquad
\frac{e_T^2}{\Delta_T}
=\frac{4(\sqrt s-1)^2}{s-1-\log s}+o(1),
\qquad
f(s)=\frac{s-1-\log s}{(s-1)^2}.
$$
The score expression has continuous values $0,2,4$ at $s=0,1,\infty$, respectively, and $f(1)=1/2$.

*Proof.* Write $r=t^2$, $q=1-r$, $d=q-r$, $p=1-\alpha$, $b=\beta\sqrt{a\delta}$, and use $R,S$ for the actual encoded source and reference. At $c=0$ they are $R_0=P\otimes A$, $S_0=Q\otimes A$. Factoring the original retained blocks by $\operatorname{diag}(1,t)$ bounds their $c$ derivatives and gives a uniform positive floor for the factored $c=0$ blocks. Hence the physical encoded pair is Loewner-comparable to the products by factors $1\pm O(c)$, uniformly in the flag law and $\delta$. In Lemma 178.1, the residual vanishes at these products and is linear in the exact endpoint increments, since $P,Q,K_u$ are fixed. Replacing $T_u^{-1}$ there by its product counterpart changes the integral by a relative factor $1+O(c)$. Denote the resulting quadratic by $Q_0(X_0,Y_0)$ for increments $X_0=R-R_0$ and $Y_0=S-S_0$.

For use in its spectral computation,
$$
Q_0(X_0,Y_0)
=\tfrac12\operatorname{Tr}X_0 D\log_{R_0}(X_0)
-\operatorname{Tr}X_0D\log_{S_0}(Y_0)
-\tfrac12\operatorname{Tr}R_0 D^2\log_{S_0}[Y_0,Y_0].
$$
Indeed, replace the increments by $vX_0,vY_0$ along the linear path keeping the two retained marginals. Divide the exact residual identity by $v^2$ and send $v$ to zero, using the two-sided Loewner comparison. Differentiating the entropy along the same path gives the displayed half Hessian. This calculation fixes $t,\delta>0$ only for the differentiation, with the uniform comparison coming from the residual formula.

Let $V=E[(k_j^2/n_j+W_j)\tau_j]$, $h_t=(2k_t+t k_t^2)/p$, and set
$$
H=\begin{pmatrix}-pt&t\\t&r h_t\end{pmatrix},\qquad
X_m=cH\otimes B,\qquad D=r\bigl(V-(\alpha/r)A-c h_t B\bigr).
$$
Exactly $X_0=X_m+|1\rangle\langle1|\otimes D$ and $Y_0=ct\sqrt q\,X\otimes B$. Moreover $\operatorname{Tr}D=0$ and $\|A^{-1/2} D A^{-1/2}\|\le Cr c^2$. For the bound, the constant and linear $c$ coefficients of $k_j^2/n_j+W_j$ are $\alpha/r$ and $h_t z_j$, respectively. The second derivatives are uniformly bounded for the bounded real flags. Multiply the scalar remainder by $\tau_j$, average and compare in Loewner order with $A$.

Write $Q_m=Q_0(X_m,Y_0)$ and $Q_D=Q_0(|1\rangle\langle1|\otimes D,0)$. With $K_A(D)=\operatorname{Tr}D\,D\log_A(D)$, pinching the retained blocks in the entropy Hessian gives
$$
Q_D\ge K_A(D)/(2\alpha)\ge\|D\|_1^2/(2\alpha).
$$
For the last bound, the inverse logarithm derivative has the eigenbasis coefficients given by logarithmic means, bounded by the arithmetic means. Weighted Cauchy–Schwarz against $\operatorname{sign}(D)$ then bounds the squared trace norm by $K_A(D)\operatorname{Tr}A=K_A(D)$.

For the spectral computation write $\ell(x,y)=(\log x-\log y)/(x-y)$ with continuous values at equality, and
$$
I(x,y)=\int_0^\infty(x+u)^{-2}(y+u)^{-1}\,du
=\frac{\ell(x,y)-1/x}{x-y}.
$$
Set $x_1=qa$, $y_1=r\delta$, $x_2=q\delta$, $y_2=ra$, and define
$$
\ell_A=\ell(a,\delta),\quad
L_*=\ell(x_1,y_1)+\ell(x_2,y_2),\quad
J_i=y_i I(y_i,x_i).
$$
Let $h_0,h_1,h_2$ be the diagonal, off-diagonal, and other diagonal entries of $U^{\mathsf T}HU$, with $U$ the retained rotation in §178. Its literal entries give $h_0=-t+O(t^2)$, $h_1=t+O(t^2)$ and
$$
h_2=-t^4(4t^5-5t^3+2t+2\sqrt q)/p=O(t^4).
$$
In the source eigenbasis the first Hessian term, divided by $c^2b^2$, is $h_1^2L_*+(h_0^2/q+h_2^2/r)\ell_A$. In the reference eigenbasis the source-reference cross term contributes $-2r\sqrt q\,L_*$. The second derivative of the reference log uses the two pairs $(x_i,y_i)$, and contributes
$$
rq\bigl[pa I(x_1,y_1)+\alpha\delta I(y_1,x_1)
+p\delta I(x_2,y_2)+\alpha a I(y_2,x_2)\bigr].
$$
Use $xI(x,y)+yI(y,x)=\ell(x,y)$ and $q\alpha/r-p=d$ to write this as $r[pL_*+d(J_1+J_2)]$. Thus
$$
Q_m=c^2 b^2\left(
(h_1^2-2r\sqrt q+rp)L_*+(h_0^2/q+h_2^2/r)\ell_A+rd(J_1+J_2)\right).
$$

The term $rJ_2$ controls the bracket uniformly. To check the endpoint bounds let $s'=q\delta/(ra)$. Scaling the resolvent integral gives $J_2=f(s')/(ra)$ and $J_2\ge1/(2\max(x_2,y_2))$. For $s'\le1$, $f(s')$ is comparable to $1+|\log s'|$. For $s'\ge1$, $f(s')\ge1/(2s')$. Also $J_1=O(1)$, and
$$
L_*/J_2\le C(1+|\log r|),\qquad J_2/\ell_A\le 1/r,\qquad
\ell_A/J_2\le C\bigl(\delta(1+|\log\delta|)+r(1+|\log r|)\bigr).
$$
For the first estimate the ratio $\ell(x_2,y_2)/J_2$ equals $(s'-1)\log(s')/(s'-1-\log s')$. It is bounded for $s'\le1$ and grows at most logarithmically for $s'\ge1$. For $\ell(x_1,y_1)$ and $\ell_A$, split at $\delta=r$ and apply the two bounds on $f$, writing $|\log\delta|=|\log r|+\log(r/\delta)$ if $\delta\le r$. The middle estimate follows from $J_2\le\ell(x_2,y_2)$ and monotonicity of the divided difference in each entry. Since the first bracket multiplying $L_*$ is $O(t^3)$, these estimates give $Q_m=(1+o(1))c^2b^2 rJ_2=(1+o(1))c^2\beta^2\delta f(s)$. The last replacement is uniform because $s'/s\to1$ and the positive integral for $f$ gives $|d\log f(s)/d\log s|\le1$.

The cross term between $X_m$ and $D$ cannot cancel this leading contribution. Its reference-log first derivative has zero low retained block. The low retained block of $D\log_{R_0}(H\otimes B)$ is $g_t B$, with
$$
g_t=(r h_0/q+q h_2/r)\ell_A+t\sqrt q\,h_1 L_*,
\qquad
|g_t|\le Cr(\ell_A+L_*).
$$
This follows by rotating the divided differences from the $P$ eigenbasis back to the retained physical basis. The dual logarithm derivative norm of $B$ is $2b^2/\ell_A$. If $C_D$ denotes the mixed quadratic term, Cauchy–Schwarz gives
$$
|C_D|^2\le c^2g_t^2(2b^2/\ell_A)K_A(D)
\le O(r(1+|\log r|)^2)\,Q_mQ_D.
$$
The second inequality uses $Q_D\ge K_A(D)/(2\alpha)$, the leading $Q_m$, and the displayed scalar bounds. The inequality also holds when either quadratic vanishes. Combining with the exact residual comparison yields $\Delta_T=(1+o(1))(Q_m+Q_D)$ with no lower bound on $|\beta|$.

The recomputed benchmark depends on $A,B$ and the fixed marginals alone. Its two reference root blocks are those of §178 with $k=c\beta$. The relative root expansion there gives
$$
\|X_m-(Y-R_0)\|_1=2|c\beta|\,\frac{t\sqrt\delta}{t+\sqrt\delta}(1+o(1))
$$
uniformly when $\beta\ne0$, where $Y$ is the recomputed benchmark. The estimate uses the same dominant cross root and $\|X_m\|_1=O(|c\beta|t\sqrt\delta)$. At $\beta=0$ both terms on the left vanish. By $F(s)\ge L(s)^2$ from §178, this error is at most $\sqrt{(4+o(1))Q_m}$. Since the actual source also has the low-block increment $D$, the triangle inequality bounds $e_T$ by $\sqrt{(4+o(1))Q_m}+\sqrt{2\alpha Q_D}$. Squaring by Cauchy–Schwarz and using $\alpha\to0$ proves the uniform score bound even when the higher moments dominate. In particular when $\beta=0$, the reference is $S_0$, the benchmark is $R_0$, and $e_T=\|D\|_1$.

Finally, the entropy Hessian also gives $Q_D\le C K_A(D)/r$. Indeed $P$ is uniformly comparable to $\operatorname{diag}(1,r)$ after factoring $t$. In the resolvent formula for $D\log$ the corresponding tensor products of inverses preserve this comparison, reducing the $D$ estimate to its low diagonal block. The relative bound on $D$ and $\operatorname{Tr}D=0$ imply its diagonals are $O(rc^2\delta)$ and its cross entry is $O(rc^2\sqrt\delta)$. Thus $K_A(D)\le Cr^2c^4\delta(1+|\log\delta|)$ by diagonal evaluation. Comparing with $Q_m$ gives
$$
Q_D/Q_m\le \frac{Cc^2}{\beta^2}\bigl(\delta(1+|\log\delta|)+r(1+|\log r|)\bigr).
$$
This tends to zero for $|\beta|$ bounded below. The norm and loss formulas then give the stated crossover and both endpoint limits. The phase-aligned sign preparations of §178 attain the sharp limit along any such sequence with $s\to\infty$ and bounded positive $\beta$.

## 追加锚（本行以下为增补区）

## 180. Finite resolvent tests for a physical channel

**定理 180.1 (Exact CPTP loss and finite shifted witnesses).** Let $\Phi$ be a finite-dimensional CPTP map and let $\operatorname{supp}\rho\subseteq\operatorname{supp}\sigma$. Restrict the input matrices to $\operatorname{supp}\sigma$ and the output matrices to $\operatorname{supp}Q$ for $P=\Phi(\rho)$ and $Q=\Phi(\sigma)$. Denote the unital adjoint of this channel by $\Psi$. For $u>0$ put
$$
T_u=L_\sigma+uR_\rho,\qquad
K_u=(L_Q+uR_P)^{-1}P,\qquad H_u=\Psi(K_u),\qquad E_u=\rho-T_uH_u
$$
and define
$$
G(u)=\langle E_u,T_u^{-1}E_u\rangle
+\operatorname{Tr}\sigma\bigl(\Psi(K_uK_u^*)-H_uH_u^*\bigr)
+u\operatorname{Tr}\rho\bigl(\Psi(K_u^*K_u)-H_u^*H_u\bigr).
$$
The true loss is $\Delta=\int_0^\infty G(u)\,du$, with all three terms nonnegative.

Let $m$ be the number of distinct ratios $q_i/p_j$ for positive eigenvalues $p_j$ of $P$ and eigenvalues $q_i$ of $Q$ whose corresponding eigenspaces overlap. Then $\Delta=0$ if and only if $G$ vanishes at any $m$ distinct positive shifts. In particular a retained qubit needs at most four shifts. If $p(u)$ is the polynomial with roots the negatives of these active ratios, then every fixed $s>0$ gives
$$
\Delta\ \ge\ \frac{3s}{4m^2}\left(\frac{p(s)}{p(2s)}\right)^2G(s)
\ \ge\ \frac{3s}{4m^2 4^m}G(s).
$$
An estimate of the opposite direction from finitely many fixed positive shifts, with a constant depending only on the output marginals and the shifts, already fails at retained rank two.

*Proof.* Restricting the channel to the stated supports is valid because each positive input supported in $\operatorname{supp}\sigma$ is dominated by a multiple of $\sigma$. Its image is therefore supported in $\operatorname{supp}Q$. After this restriction $\sigma,Q$ are positive definite, while $\rho,P$ can be singular.

In the mixed eigenbases of $\sigma,\rho$ with eigenvalues $\sigma_i,\rho_j$, the resolvent quadratic of Lemma 178.1 is
$$
\langle\rho,T_u^{-1}\rho\rangle
=\sum_{ij}\frac{\rho_j^2|\langle s_i,r_j\rangle|^2}{\sigma_i+u\rho_j}.
$$
A zero $\rho_j$ contributes zero. For each positive $\rho_j$, subtract the weighted term $\rho_j/(1+u)$ and integrate. This gives $\rho_j(\log\rho_j-\log\sigma_i)$ times the overlap weight. Apply the same formula on the output and cancel the trace-one constants. In particular inversion on a zero source eigenvalue is unnecessary.

The full resolvent quadratic is the optimum of the variational quadratic in Lemma 178.1. Completing the square at $H_u$ gives the first term of $G(u)$ as the difference between its optimum and its trial value. The trial linear term agrees with the retained optimum's linear term by adjointness. Their two quadratic terms differ by the respective Schwarz defects weighted by $\sigma$ and $u\rho$. This proves the exact decomposition.

In left $Q$ and right $P$ eigenbases, $(K_u)_{ij}=\langle q_i,p_j\rangle/(u+q_i/p_j)$ for $p_j>0$, and otherwise zero. Thus $p(u)K_u$ is polynomial of degree at most $m-1$. Also $uK_u\to\Pi_P$, the support projection of $P$. In $p(u)E_u$ the possible coefficient of degree $m$ is $\rho-\Psi(\Pi_P)\rho=0$. The equality holds because the positive contraction $\Psi(I-\Pi_P)$ has zero expectation in $\rho$. Choose a Stinespring isometry $V$ with $\Psi(Z)=V^*(Z\otimes I)V$. The two Schwarz traces in $G$ before the factor $u$ are squared Hilbert–Schmidt norms of
$$
(I-VV^*)(K_u^*\otimes I)V\sqrt\sigma,\qquad
(I-VV^*)(K_u\otimes I)V\sqrt\rho.
$$
Multiplication by the real polynomial $p(u)$ makes both vectors polynomial through degree $m-1$, as it does for $E_u$. At each positive zero of $G$, all three vanish. Interpolation at $m$ such shifts proves vanishing throughout the positive axis and hence zero loss. Conversely a zero nonnegative integral gives pointwise vanishing by continuity.

The same finite tests yield the ordinary Petz formula on the stated supports. If they vanish, the resolvent equality is $T_u^{-1}\rho=\Psi(K_u)$ at all shifts. Multiply by $u^{-1/2}/\pi$ and integrate. In the mixed eigenbases, the scalar integral is $\pi^{-1}\int_0^\infty u^{-1/2}p_j/(q_i+up_j)\,du=\sqrt{p_j/q_i}$ for $p_j>0$, and zero for $p_j=0$. Thus $\sigma^{-1/2}\sqrt\rho=\Psi(Q^{-1/2}\sqrt P)$. The first Schwarz vector vanishes everywhere, and $\sigma$ is positive definite on the restricted input space. Integrating its underlying linear Stinespring condition also gives $\Psi(ZZ^*)=\Psi(Z)\Psi(Z)^*$ for $Z=Q^{-1/2}\sqrt P$. Consequently $\rho=\sqrt\sigma\,\Psi(Q^{-1/2}P Q^{-1/2})\sqrt\sigma$. This is the same equality case as the canonical Petz theorem, now obtained from finitely many shifted tests.

For the quantitative assertion use the interval $[s/2,2s]$, where $T_u\le2T_s$ and $u\ge s/2$. Combine $T_s^{-1/2}p(u)E_u$, the first polynomial Schwarz vector and $\sqrt s$ times the second into a polynomial $W(u)$ in a direct sum Hilbert space, of degree at most $m-1$. Then $G(u)\ge\|W(u)\|^2/(2p(2s)^2)$ and $\|W(s)\|^2=p(s)^2G(s)$. Expand in the orthonormal shifted Legendre polynomials on this interval. The sum of their squared values through degree $m-1$ is at most $2m^2/(3s)$, by the bound one on the usual Legendre polynomials on $[-1,1]$ and the interval length $3s/2$. Cauchy–Schwarz applies to their vector coefficients and bounds the integral of $\|W\|^2$ below by $3s\|W(s)\|^2/(2m^2)$. This proves the first inequality, and each positive linear factor in $p(s)/p(2s)$ is at least $1/2$.

For the rank-two example take $\rho=\operatorname{diag}(1/2,1/2)$, $\sigma=\operatorname{diag}(\epsilon,1-\epsilon)$ and the actual constant channel $\Phi(Z)=\operatorname{Tr}(Z)I_2/2$. Its output marginals agree and its adjoint has zero Schwarz defects on $K_s=I/(1+s)$. At any fixed $s>0$ the residual is $(\rho-\sigma)/(1+s)$, so
$$
G(s)=\frac1{(1+s)^2}\sum_j\frac{(\rho_j-\sigma_j)^2}{\sigma_j+s\rho_j}
$$
stays bounded as $\epsilon\downarrow0$. The actual loss $-\frac12\log(4\epsilon(1-\epsilon))$ diverges. Thus the control from a fixed positive set of shifts is one-sided even when the output spectra and dimension are fixed.

## 追加锚（本行以下为增补区）

## 181. Arbitrary qubit flags approaching a pure average

**定理 181.1 (Sharp collapse bound without transversality).** Use the physical real flag family of §174 with any finite flag laws, and let an arbitrary CPTP encoding of the flag have qubit output. Write $A=E\tau_j$ for the average output and suppose its smaller eigenvalue $\delta$ tends to zero. As $c,t,\delta\downarrow0$ at arbitrary relative rates, the actual compressed score has $\limsup e_T^2/\Delta_T\le4$ on positive-loss instances. The coefficient four is sharp. No lower bound on the first flag moment or restrictions on the higher flag moments are required.

*Proof.* In an eigenbasis of $A$ write $A=\operatorname{diag}(a,\delta)$, $a=1-\delta$. Split $B=E(z_j\tau_j)$ into $B_\perp=\beta\sqrt{a\delta}X$ and $B_\parallel=\operatorname{diag}(b,-b)$, making $\beta$ real by a flag phase. Since the flags are real and bounded by one, $-A\le B\le A$, so $|\beta|\le1$ and $|b|\le\delta$. Let $R_0=P\otimes A$ and $S_0=Q\otimes A$ be the products at $c=0$. Use the exact source and reference increments of §179 with this $B$ and low source remainder $D$. The exact loss is relatively equivalent to the product-resolvent quadratic of those increments, by the uniform relative Loewner comparison of §179.

In the left and right eigenbases of the flag factor $A$, the product-resolvent quadratic decomposes over flag entries. The diagonal and off-diagonal first-moment parts are therefore orthogonal. Write their quadratic values as $Q_\parallel,Q_\perp$ and the low-block-only value as $Q_D$. Section 179 gives the transverse formula and the uniform small cross term with the low-block remainder. For the diagonal component, each flag contributes the same retained quadratic with its factor $c^2 b_i^2/a_i$, where $(b_0,b_1)=(b,-b)$ and $(a_0,a_1)=(a,\delta)$. With the retained notation $r=t^2$, $q=1-r$, $p=q^2+r^2$, $d=q-r$ and the entries $h_0,h_1,h_2$ of $U^{\mathsf T}HU$ in §179, direct evaluation gives
$$
Q_\parallel=c^2\sum_i(b_i^2/a_i)\,g(t),\qquad
g(t)=(h_1^2-2r\sqrt q+rp)\ell(q,r)
+\tfrac12(h_0^2/q+h_2^2/r)+rd\,r I(r,q).
$$
Here $\ell,I$ are the divided difference and resolvent integral of §179. In detail, the source-log, mixed and reference-log Hessian terms of the retained calculation are
$$
\tfrac12(h_0^2/q+h_2^2/r)+h_1^2\ell(q,r),\qquad
-2r\sqrt q\,\ell(q,r),\qquad
rq[pI(q,r)+\alpha I(r,q)].
$$
Use $xI(x,y)+yI(y,x)=\ell(x,y)$ to obtain $g(t)$. Since $h_0=-t+O(t^2)$, $h_1=t+O(t^2)$, $h_2=O(t^4)$ and $rI(r,q)\to1$, this gives $g(t)\sim3r/2$ uniformly in the factored flag parameters.

The mixed term between the diagonal first moment and the low-block remainder has coefficient $c g_{\mathrm{low}}\sum_i b_iD_{ii}/a_i$, where
$$
g_{\mathrm{low}}=r h_0/q+q h_2/r+2t\sqrt q\,h_1\ell(q,r)
=O(r(1+|\log r|)).
$$
This is the low diagonal of $D\log_P(H)$. The reference first derivative has zero such diagonal. Weighted Cauchy–Schwarz and the bound $Q_D\ge K_A(D)/(2\alpha)$ of §179 imply that the squared mixed term is at most $O(r^2(1+|\log r|)^2)Q_\parallel Q_D$. For example $K_A(D)\ge\sum_i |D_{ii}|^2/a_i$ directly from its positive divided differences. With the transverse mixed estimate, the sum of both cross terms is bounded in absolute value by $o(1)(Q_\perp+Q_\parallel+Q_D)$ using $2\sqrt{xy}\le x+y$. This gives
$$
\Delta_T=(1+o(1))(Q_\perp+Q_\parallel+Q_D)
$$
uniformly, including when any of the three quadratic values vanishes.

For the positive root, we use a floor-independent estimate in fixed size. Let $A_0=\operatorname{diag}(\lambda_i)>0$, $C=A_0^{1/2} F A_0^{1/2}$, $F=F^*$ and $\|F\|\le c$. Write $K_{ij}=C_{ij}/(\sqrt{\lambda_i}+\sqrt{\lambda_j})$. Then for small $c$ in fixed size,
$$
\|\sqrt{A_0+C}-\sqrt{A_0}-K\|_1\le C_{\dim A_0}\,c\|K\|_{\rm HS}.
$$
To prove this, expand the inverse in the square-root resolvent integral
$$
\sqrt{A_0+C}-\sqrt{A_0}
=\pi^{-1}\int_0^\infty \sqrt v\,[(A_0+vI)^{-1}-(A_0+C+vI)^{-1}]\,dv.
$$
The normalized inverse perturbation has norm at most $c$ at every $v$. An $n$-step term along indices $i_0,\ldots,i_n$ is the product of the $F$ entries along the path times a scalar integral with integrand
$$
\frac{\sqrt v}{\pi}
\frac{\sqrt{\lambda_{i_0}\lambda_{i_n}}}{(\lambda_{i_0}+v)(\lambda_{i_n}+v)}
\prod_{0<j<n}\frac{\lambda_{i_j}}{\lambda_{i_j}+v}.
$$
Let $m$ be the minimum eigenvalue along the path. If it is at an endpoint, discarding the inner factors gives a scalar first-root-derivative bound of at most $\sqrt m$. If it occurs at an inner vertex, keep its factor $m/(m+v)$ and use $\sqrt{\lambda_{i_0}\lambda_{i_n}}/[(\lambda_{i_0}+v)(\lambda_{i_n}+v)]\le1/(4v)$. This gives integral at most $\sqrt m/4$. Choose one path entry $F_{ij}$ incident to that minimum vertex. Then $|F_{ij}|\sqrt m\le2|K_{ij}|$. The integrated path is bounded by $2c^{n-1}\|K\|_{\rm HS}$. Counting paths in the fixed dimension and summing $n\ge2$ proves the bound and absolute convergence. The $n=1$ term is precisely $K$.

Apply this estimate at the product reference $S_0=Q\otimes A$. Its relative perturbation is $cX\otimes(A^{-1/2}BA^{-1/2})$ of norm at most $c$. The two components $K_\perp,K_\parallel$ of the linear root satisfy
$$
\|K_\perp\|_{\rm HS}\le C\sqrt{Q_\perp},\qquad
\|K_\parallel\|_{\rm HS}\le C\sqrt{Q_\parallel}.
$$
The first follows from the two explicit transverse blocks and $F(s)\ge L(s)^2$ in §§178–179. For the second, each flag block has only retained cross entries $t\sqrt q\,cb_i/[\sqrt{a_i}(\sqrt q+t)]$. Now the retained likelihood $L=Q^{-1/2}PQ^{-1/2}$ is uniformly bounded. The linear contribution to the actual benchmark is
$$
Z(K)=K(L\otimes I)\sqrt{S_0}+\sqrt{S_0}(L\otimes I)K .
$$
The remaining benchmark terms have full trace norm $O(c)(\sqrt{Q_\perp}+\sqrt{Q_\parallel})$, by the uniform root estimate and $\|K\|_{\rm HS}=O(c)$. Its zero-order value is $R_0$.

The transverse source tangent minus $Z(K_\perp)$ has full trace norm at most $\sqrt{(4+o(1))Q_\perp}$ by §179. In a diagonal flag block the longitudinal norm of the source tangent and $Z(K_\parallel)$ is $O(tc|b_i|)$, since the factor $a_i^{-1/2}$ from $K_\parallel$ meets the factor $a_i^{1/2}$ from the product root in the same flag. As $\sum_i|b_i|=2|b|$, the longitudinal error is $O(\sqrt\delta)\sqrt{Q_\parallel}$. The low-block remainder has norm at most $\sqrt{2\alpha Q_D}$ by §179. In particular $\alpha=2t^2(1-t^2)\to0$. The triangle inequality gives
$$
e_T \le \bigl(\sqrt{4+o(1)}+O(c)\bigr)\sqrt{Q_\perp}
      +O(c+\sqrt\delta)\sqrt{Q_\parallel}
      +\sqrt{2\alpha}\sqrt{Q_D}.
$$
The sum of the squares of these three coefficients is $4+o(1)$, since only the transverse coefficient has a nonzero limit. Scalar Cauchy–Schwarz gives $e_T^2\le(4+o(1))(Q_\perp+Q_\parallel+Q_D)$ and hence $e_T^2\le(4+o(1))\Delta_T$. The sharp transverse sequences from §179 belong to this class and attain four.

## 追加锚（本行以下为增补区）

## 182. Retained-spectrum shifts for the ordinary Petz error

**定理 182.1 (Finite adaptive certificate for the ordinary recovery error).** Let $\Phi$ be any finite CPTP map and $\rho,\sigma$ density matrices with $\operatorname{supp}\rho\subseteq\operatorname{supp}\sigma$. Assume the actual output reference $Q=\Phi(\sigma)$ has rank two, and write $P=\Phi(\rho)$. On the support of $Q$, let $b_1<\cdots<b_m$ be the distinct active ratios $q_l/p_k$ of the spectral decompositions of $Q,P$, using $p_k>0$ and nonzero products $Q_lJ_k$ of their spectral projections. Thus $1\le m\le4$. Set $s_j=2^{j-1}b_j$ and $C_m=m2^{2+m(m-1)}9^{m-1}$. With $G$ the exact nonnegative loss integrand of Theorem 180.1 and $e=\|\rho-\mathcal R_{\sigma,\Phi}(P)\|_1$, one has
$$
e^2\le4C_m\sum_{j=1}^m s_jG(s_j).
$$
In particular $e^2/\Delta>6+\eta$ implies $\sum_j s_jG(s_j)/\Delta>(6+\eta)/(4C_m)$ for every $\Delta>0$. The constant is independent of all input spectra and environment dimensions. The same estimate applies with a retained reference of any finite rank $k$, with $m\le k^2$ and the same dependence on $m$.

*Proof.* Use a Stinespring isometry to write the actual channel as a partial trace, and denote the lifted states again by $\rho,\sigma$. Both marginals are kept. Isometric invariance preserves $e,\Delta$ and the difference of the two resolvent terms giving $G$. Write $\Psi(K)=K\otimes I$, $M_u=L_\sigma+uR_\rho$, $K_u=(L_Q+uR_P)^{-1}P$, and $E_u=\rho-M_u\Psi(K_u)$. The lift gives $G(u)=\langle E_u,M_u^+E_u\rangle$, with the support inverse. Define $F=\sqrt{\rho}-\sqrt{\sigma}\Psi(Q^{-1/2}\sqrt P)$. The second term has Hilbert–Schmidt norm one using $\operatorname{Tr}_E\sigma=Q$, so taking the difference of left Grams gives $e\le2\|F\|_2$.

In the mixed retained bases, $K_u=\sum_{lk}(u+q_l/p_k)^{-1}Q_lJ_k$ over active pairs. With $p(u)=\prod_j(u+b_j)$, the polynomial $p(u)K_u$ has degree at most $m-1$. The degree-$m$ coefficient in $p(u)E_u$ vanishes since $uK_u\to\Pi_P$ and $\Psi(\Pi_P)\rho=\rho$ by positivity and the actual marginal $P$. Thus
$$
E_u=\sum_j R_j(u)E_{s_j},\qquad
R_j(u)=\frac{p(s_j)}{p(u)}\prod_{h\ne j}\frac{u-s_h}{s_j-s_h}.
$$
The scalar square-root integral gives
$$
F=\frac{\sqrt{\sigma}}{\pi}
       \int_0^\infty u^{-1/2}M_u^+E_u\,du .
$$
For mixed input eigenvalues $x>0$ of $\sigma$ and $r>0$ of $\rho$, the source part uses $\pi^{-1}\int_0^\infty u^{-1/2}r/(x+ur)\,du=\sqrt{r/x}$. Integrating the retained trial term instead gives $\Psi(Q^{-1/2}\sqrt P)$. At $r=0$ the source term vanishes, and rows with $x=0$ vanish in both amplitudes by the support assumption.

Put $A_m=2^{1+m(m-1)/2}3^{m-1}$. Since $s_{j+1}/s_j\ge2$, one has
$$
|R_j(u)|\le 2^{1+m(m-1)/2}\frac{s_j}{u+s_j}
       \prod_{h\ne j}\frac{s_j+s_h}{|s_j-s_h|}
\le A_m\frac{s_j}{u+s_j}.
$$
The first estimate uses $u+b_h\ge2^{-(h-1)}(u+s_h)$ and $p(s_j)\le\prod_h(s_j+s_h)$. For $a=x/r>0$, the coefficient multiplying a mixed entry of $E_{s_j}/\sqrt{x+s_jr}$ in the integral is bounded in modulus by
$$
\frac{A_m\sqrt{a(a+s_j)}}{\pi}
       \int_0^\infty\frac{u^{-1/2}s_j\,du}{(a+u)(s_j+u)}
=A_m\sqrt{s_j}\frac{\sqrt{a+s_j}}{\sqrt a+\sqrt{s_j}}
\le A_m\sqrt{s_j}.
$$
At $r=0$ the same bound follows directly from the single-denominator integral $\pi^{-1}\int_0^\infty u^{-1/2}s_j/(u+s_j)\,du=\sqrt{s_j}$. Cauchy–Schwarz over $j$ and summation over all mixed input entries give $\|F\|_2^2\le m A_m^2\sum_j s_jG(s_j)$, as claimed.

**定理 182.2 (Recovered spectral tails at the loss scale).** In the lift above write $T=\sqrt{\sigma}\Psi(Q^{-1/2}\sqrt P)$. Let $R_L$ be the sum of $|T_{ji}|^2$ over mixed input entries for which $x_j/r_i$ is outside every window $[b_c e^{-L},b_c e^L]$, counting zero source columns as infinite ratios. Then
$$
R_L\le m\Delta+m^2\left[\frac{L/2}{\sinh(L/2)}\right]^2 .
$$
If physical seeds with $e^2/\Delta>6+2\eta$ and $\Delta\to0$ exist, then for every sequence of widths $L_n\to\infty$ there are physical data with both retained marginals of the corresponding seeds, score above $6+\eta$, losses tending to zero, and $R_{L_n}/\Delta$ bounded below by a positive constant.

*Proof.* Group the recovered amplitude into active-pole cells $T_c=\sqrt{\sigma}\Psi(Q_lJ_k)/\sqrt{b_c}$, summed at coinciding poles. The orthogonal cell masses sum to one by the actual reference marginal. By the completed upper-boundary identity of §180's underlying supported Stinespring model, the time-averaged squared upper-boundary error is at most $\Delta$. On positive source columns each cell evolves by phase $\exp(it\log(x_j/(r_i b_c)))$. On the kernel the reference completion supplies a unit-modulus common phase and the source amplitude is zero. The probability density $w(t)=\pi/(\cosh(2\pi t)+1)$ has Fourier transform $k(z)=(z/2)/\sinh(z/2)$. These formulas on singular states also follow by mixing both lifted states with the same faithful scalar density, since the lost terms at zero $p_k$ have vanishing squared cell mass. [Yang v2, §II.1, equations (II.2)–(II.5)](https://arxiv.org/abs/2609.33815v2)

For any $m$ phases $\omega_c$, the weighted squared integral of $\sum_c z_c e^{it\omega_c}$ is at least $|\sum_c z_c|^2/m$. Indeed the matrix of pairwise Fourier coefficients $k(\omega_c-\omega_d)$ is the Hilbert–Schmidt Gram of the rank-one projections onto the unit vectors $x^{i\omega_c/(2\pi)}$ in $L^2(e^{-x}dx)$. For their linear combination the Hilbert–Schmidt norm controls the squared trace divided by the dimension of their span. On the tail entries let $N_L$ be the source squared-amplitude mass. The tail cross terms in the upper-boundary error have modulus at most $2\sqrt m\,k(L)\sqrt{N_L}$, by Cauchy–Schwarz and the orthogonal cell masses. Hence
$$
\Delta\ge N_L+R_L/m-2\sqrt m\,k(L)\sqrt{N_L}
       \ge R_L/m-m k(L)^2.
$$

For the conditional assertion append a discarded classical environment qubit with source $\operatorname{diag}(1-\epsilon,\epsilon)$ and reference $\operatorname{diag}(1-h,h)$, with $0<\epsilon<h<1/2$. Both retained marginals stay fixed. The recovered amplitude tensors with the square root of the reference qubit, and the ordinary return tensors with that qubit. The loss increases by $d(\epsilon\Vert h)\le2h$ and the error decreases by at most $2h$, by additivity and the trace-norm triangle inequality. With $c=\eta/[4(6+\eta)]$ and $h=c\Delta_{\rm seed}$, the new score exceeds $6+\eta$ for all sufficiently small seed losses, since $(6+\eta)(1+2c)=6+3\eta/2<6+2\eta$. Taking $\epsilon$ sufficiently small moves the rare qubit's recovered amplitude mass $h$ beyond every prescribed window by multiplying its positive modular ratios by $h/\epsilon$. Thus $R_{L_n}/\Delta\ge c/(1+2c)$. This tail assertion is about squared recovered amplitudes. It leaves the existence of strict-excess seeds and the score-preserving CPTP compression question open. [Replay](../petz-adaptive-resolvent-20261203/replay.py)

## 追加锚（本行以下为增补区）

## 183. Sharp head-root cutoff and conditional ordinary Petz strict-excess compression

This section continues the Theory at pin `a0d8481e58280fc88253cc78ff9dd8e2c62c3591`. All carriers below are finite dimensional, logarithms are natural, and $\|\cdot\|_1$ is the full, unhalved trace norm. The [head-root proof companion](../petz-sharp-head-root-compression-20261204/proof.txt) supplies the underlying cutoff argument. The coefficient proved sharp below concerns a Hilbert–Schmidt root estimate; the subsequent dimension bounds are sufficient conditions for transfer of the actual ordinary Petz score.

**Theorem 183.1 (Sharp Hilbert–Schmidt head-root cutoff, including singular densities).** Let $\sigma\ge0$, $\operatorname{Tr}\sigma=1$, and let $\Pi$ be any orthogonal projection. No faithfulness or commutation assumption is imposed on $\sigma$ or its head. Regard $\sqrt{\Pi\sigma\Pi}$ as zero on $\ker\Pi$, and put $v=\operatorname{Tr}\sigma(I-\Pi)$. Then
$$
\left\|\sqrt\sigma-\sqrt{\Pi\sigma\Pi}\right\|_2^2\le2v. \tag{183.1}
$$
The universal coefficient $2$ cannot be decreased, even for an environment-local projection after tensoring a rank-one environment density with an arbitrary faithful retained qubit.

*Proof.* Block the positive square root with respect to $\Pi\oplus(I-\Pi)$:
$$
S=\sqrt\sigma=\begin{pmatrix}H&G\\G^*&C\end{pmatrix},\qquad
D=(H^2+GG^*)^{1/2},\qquad X=D-H.
$$
Thus the head root is $D\oplus0$, $H,C\ge0$, and operator monotonicity of the square root gives $X\ge0$. Positivity of $S$ implies
$$
G=H^{1/2}KC^{1/2},\qquad \|K\|_\infty\le1. \tag{183.2}
$$
For completeness, add $\epsilon I$ to both diagonal blocks of $S$. The Schur complement gives a contraction
$K_\epsilon=(H+\epsilon I)^{-1/2}G(C+\epsilon I)^{-1/2}$. A convergent subsequence of these finite-dimensional contractions, in the identity
$G=(H+\epsilon I)^{1/2}K_\epsilon(C+\epsilon I)^{1/2}$, proves (183.2). In particular $G^*$ annihilates $\ker H$, so $D$ and $X$ annihilate $\ker H$ as well. We can therefore work on $\operatorname{supp}H$, where $H>0$, without discarding any nonzero part of $X$ or $GG^*$.

On this support the Sylvester map and its inverse are
$$
\mathcal S_H(Z)=HZ+ZH,\qquad
\mathcal S_H^{-1}(B)=\int_0^\infty e^{-tH}B e^{-tH}\,dt. \tag{183.3}
$$
The integral converges and shows that the inverse is positive. Expanding $D^2=(H+X)^2$ gives
$$
\mathcal S_H(X)=GG^*-X^2,\qquad
0\le X\le Z:=\mathcal S_H^{-1}(GG^*). \tag{183.4}
$$
For positive $X\le Z$, $\operatorname{Tr}(Z^2-X^2)=\operatorname{Tr}((Z-X)(Z+X))\ge0$, hence $\|X\|_2\le\|Z\|_2$. In an $H$ eigenbasis on its support, with eigenvalues $h_i>0$, write $B=KCK^*$. Equation (183.2) gives the exact entries and norm calculation
$$
Z_{ij}=\frac{\sqrt{h_i h_j}}{h_i+h_j}B_{ij},\qquad
\|Z\|_2^2=\sum_{i,j}\frac{h_i h_j}{(h_i+h_j)^2}|B_{ij}|^2
\le\frac14\|B\|_2^2\le\frac14\|C\|_2^2. \tag{183.5}
$$
The last step is Schatten ideal contractivity under multiplication by $K$ and $K^*$. This is an entrywise Hilbert–Schmidt calculation, and does not assert a Loewner bound from the scalar multipliers. If $H=0$, positivity gives $G=0$ and $X=0$ directly. Thus all singular cases are included. Finally,
$$
\begin{aligned}
v&=\|G\|_2^2+\|C\|_2^2,\\
\|S-(D\oplus0)\|_2^2
 &=\|X\|_2^2+2\|G\|_2^2+\|C\|_2^2\\
 &\le2\|G\|_2^2+\tfrac54\|C\|_2^2\le2v.
\end{aligned} \tag{183.6}
$$
No inverse of $\sigma$, or of a singular head, was used.

For sharpness let $E=\mathbb C^2$, $J=|0\rangle\langle0|$, and
$$
|\psi_v\rangle=\sqrt{1-v}|0\rangle+\sqrt v|1\rangle,\qquad
s_v=|\psi_v\rangle\langle\psi_v|,\qquad 0<v<1.
$$
Since $\sqrt{s_v}=s_v$ and $\sqrt{Js_vJ}=\sqrt{1-v}\,J$,
$$
\left\|\sqrt{s_v}-\sqrt{Js_vJ}\right\|_2^2
 =2-v-2(1-v)^{3/2},\qquad
\lim_{v\downarrow0}\frac{2-v-2(1-v)^{3/2}}{v}=2. \tag{183.7}
$$
For any $0<q<1$ take a faithful retained qubit $\tau=\operatorname{diag}(q,1-q)$, set $\sigma_v=\tau\otimes s_v$ and $\Pi=I_2\otimes J$. Both root terms tensor with $\sqrt\tau$, whose squared Hilbert–Schmidt norm is one; the discarded mass is still $v$. Hence (183.7) is unchanged for this genuine local physical cut. One may take $\rho_v=\sigma_v$, giving supported joint densities and actual retained marginals $P=Q=\tau$. This fixture proves sharpness of (183.1), not a positive-loss or strict-excess example. For the exact rational check, setting $\sqrt{1-v}=1-1/n$ gives the ratio
$$
\frac{2-v-2(1-v)^{3/2}}v
=\frac{1+b+2b^2}{1+b},\qquad b=1-1/n,
$$
which tends to $2$ from below, as checked by `sharp-check.py`. $\square$

**Theorem 183.2 (Actual ordinary Petz transfer under physical environment tails).** Let $R=\mathbb C^2$ and let $\rho,\sigma$ be joint densities on $R\otimes E$ with $\operatorname{supp}\rho\subseteq\operatorname{supp}\sigma$. Write their actual retained marginals and ordinary return as
$$
P=\operatorname{Tr}_E\rho,\quad Q=\operatorname{Tr}_E\sigma>0,\quad
A=Q^{-1/2}PQ^{-1/2},\quad a=\|A\|_\infty,\quad
Y=\sqrt\sigma(A\otimes I_E)\sqrt\sigma.
$$
Here $Q$ is arbitrary faithful on the retained support: there is no uniform spectral floor, $P$ may be singular, and the joint reference may be singular. In case the original $Q$ is singular, first restrict to its support; positivity and support containment place both joint densities there, with no change of quantities. Define the true loss and ordinary residual
$$
\Delta=D(\rho\Vert\sigma)-D(P\Vert Q)>0,\qquad e=\|\rho-Y\|_1.
$$
For every environment projection $J$, let $\Pi=I_R\otimes J$, $w=\operatorname{Tr}\rho(I-\Pi)$ and $v=\operatorname{Tr}\sigma(I-\Pi)$. There exists an environment-local CPTP flag channel to $E_J=JE\oplus\mathbb C f$, of dimension at most $\operatorname{rank}J+1$, preserving both retained marginals exactly, whose recomputed ordinary quantities satisfy
$$
0\le\Delta_J\le\Delta,\qquad
e_J\ge e-2\sqrt w-2\sqrt{2av}
       \ge e-\sqrt{8(w+2av)}. \tag{183.8}
$$
In particular, fix $\eta>0$ and put
$$
\gamma=\sqrt{6+\eta}-\sqrt{6+\eta/2}>0,\qquad
\Omega=\rho_E+2a\sigma_E.
$$
Let $\lambda_j$ be the decreasing eigenvalues of this unnormalized positive environment matrix, padded with zeros. Suppose $e^2/\Delta>6+\eta$. Either of the following sufficient conditions produces an actual compressed datum with
$$
0<\Delta_J\le\Delta,\qquad \frac{e_J^2}{\Delta_J}>6+\eta/2. \tag{183.9}
$$
(a) **Power tail.** If there are an integer $r\ge1$, $\beta>0$ and $B\ge0$ such that
$$
\lambda_{r+j}\le\frac{B\Delta}{j^{1+\beta}}\quad(j\ge1),
$$
then one can take
$$
k=\max\left\{1,\left\lceil\left(\frac{8B}{\beta\gamma^2}\right)^{1/\beta}\right\rceil\right\},\qquad
\dim E_J\le r+k+1. \tag{183.10}
$$
(b) **Square-root tail.** If there are an integer $r\ge1$ and $B\ge0$ such that
$$
\sum_{j>r}\sqrt{\lambda_j}\le B\sqrt\Delta,
$$
then one can take
$$
k=\left\lceil\frac{8B^2}{\gamma^2}\right\rceil,\qquad
\dim E_J\le r+k+1. \tag{183.11}
$$
Uniform $r,B,\beta$ in (a), or uniform $r,B$ in (b), give uniform dimension bounds on that specified class. Their validity is an assumption about the physical environment tails at the true loss scale, not a conclusion about all strict-excess inputs.

*Proof.* On environment operators define
$$
\mathcal F_J(Z)=JZJ\oplus\operatorname{Tr}((I_E-J)Z)\,|f\rangle\langle f|,
\qquad \Lambda_J=\operatorname{id}_R\otimes\mathcal F_J. \tag{183.12}
$$
The kept inclusion composed with $J$, together with $|f\rangle\langle u|$ for an orthonormal basis $u$ of $(I_E-J)E$, are Kraus operators whose adjoint products sum to $I_E$. Thus this is a genuine environment channel, including on entangled inputs. Its flag block on a joint input is the retained matrix obtained by tracing the discarded environment, not the scalar joint discarded mass times an arbitrarily chosen retained state. Consequently
$$
\operatorname{Tr}_{E_J}\Lambda_J(\rho)=P,\qquad
\operatorname{Tr}_{E_J}\Lambda_J(\sigma)=Q. \tag{183.13}
$$
In finite dimension support containment gives $\rho\le c\sigma$ for some finite $c$; applying $\Lambda_J$ preserves this inequality, so the compressed inputs remain supported. Let $\rho_J=\Lambda_J(\rho)$, $\sigma_J=\Lambda_J(\sigma)$, and recompute
$$
Y_J=\sqrt{\sigma_J}(A\otimes I_{E_J})\sqrt{\sigma_J},\quad
e_J=\|\rho_J-Y_J\|_1,\quad
\Delta_J=D(\rho_J\Vert\sigma_J)-D(P\Vert Q).
$$
Equation (183.13) is why the same $A$ occurs. Data processing for $\Lambda_J$ gives $\Delta_J\le\Delta$; data processing for the compressed partial trace gives $\Delta_J\ge0$. These are true relative-entropy losses.

For the error comparison put $S=\sqrt\sigma$ and let $D$ be its head root as in Theorem 183.1. Extend that head root by zero to the original space, writing $S_H=D\oplus0$, and set $M=A\otimes I_E$. Since $\Pi$ commutes with $M$, the two amplitudes $U=S\sqrt M$ and $V=S_H\sqrt M$ obey
$$
UU^*=Y,\qquad VV^*=Y_{H,J},\qquad
\|U\|_2^2=\operatorname{Tr}(AQ)=1,\qquad
\|V\|_2^2=\operatorname{Tr}(M\Pi\sigma\Pi)\le1. \tag{183.14}
$$
Here $Y_{H,J}$ is exactly the head block of the recomputed $Y_J$, extended by zero; no equality with $\Lambda_J(Y)$ is asserted. Theorem 183.1 and the ideal inequality give
$$
\|U-V\|_2\le\sqrt a\,\|S-S_H\|_2\le\sqrt{2av},
$$
so factoring the difference of the left Gram products yields
$$
\|Y-Y_{H,J}\|_1
\le(\|U\|_2+\|V\|_2)\|U-V\|_2\le2\sqrt{2av}. \tag{183.15}
$$
The projection gentle bound is $\|\rho-\Pi\rho\Pi\|_1\le2\sqrt w$. Both compressed densities and their recomputed ordinary return are block diagonal across head and flag. The full compressed residual norm therefore dominates its head-block norm, whence
$$
\begin{aligned}
e_J&\ge\|\Pi\rho\Pi-Y_{H,J}\|_1\\
&\ge e-\|\rho-\Pi\rho\Pi\|_1-\|Y-Y_{H,J}\|_1\\
&\ge e-2\sqrt w-2\sqrt{2av}\ge e-\sqrt{8(w+2av)}.
\end{aligned}
$$
The last inequality is scalar Cauchy–Schwarz. Neither the cut nor $A$ was required to commute with $\sigma$.

Choose $J$ to keep the leading $r+k$ environment eigenvectors of $\Omega$, or all of $E$ if that number exceeds its dimension. The discarded mass is exactly
$$
t=w+2av=\sum_{j>r+k}\lambda_j. \tag{183.16}
$$
Under (a), integral comparison for $k\ge1$ gives
$$
t\le B\Delta\sum_{j>k}j^{-1-\beta}
\le\frac{B\Delta}{\beta k^\beta}\le\frac{\gamma^2\Delta}{8}.
$$
Under (b), put $L=\sum_{j>r}\sqrt{\lambda_j}$. Monotonicity gives $(k+1)\sqrt{\lambda_{r+k+1}}\le L$, also when $k=0$, and therefore
$$
t\le\sqrt{\lambda_{r+k+1}}\sum_{j>r+k}\sqrt{\lambda_j}
\le\frac{L^2}{k+1}\le\frac{B^2\Delta}{k+1}\le\frac{\gamma^2\Delta}{8}.
$$
This includes $B=0$, when the tail vanishes and $k=0$ is allowed. In either case (183.8) and the strict input margin give
$$
e_J\ge e-\gamma\sqrt\Delta
>\sqrt{6+\eta/2}\,\sqrt\Delta>0. \tag{183.17}
$$
If $\Delta_J=0$, the supported equality case of relative-entropy data processing for $\operatorname{Tr}_{E_J}$ forces exact ordinary Petz recovery, $\rho_J=Y_J$. This contradicts (183.17). Thus $\Delta_J>0$, and $\Delta_J\le\Delta$ proves (183.9). $\square$

**Disposable spectators.** Conditional on a genuine strict-excess seed, adjoining the same maximally mixed environmental state of rank $d$ to both joint states preserves $P,Q$, the true loss and the full recovery error. The largest $d$ eigenvalues of the new $\Omega$ all equal the original top eigenvalue divided by $d$. This defeats any fixed tail parameters in (a) or (b) as $d$ grows. Tracing out the added factor recovers the original pair exactly. A proof that starts from the entire strict-excess class must therefore remove such spectators or control a quantity invariant under their addition.

**Exact scope relative to §§9, 10 and 182.** Section 9 compares actual ordinary returns for the same projection-and-flag channel, using weighted kept-block Sylvester transport and, separately, tensor-power testing bounds. Its Proposition 9.2 shows that vanishing selected weighted tails need not control the head-root change. Theorem 183.1 controls the unweighted reference root and then pays the actual factor $a$; Theorem 183.2 assumes control of $\rho_E+2a\sigma_E$. It does not infer this control from the vanishing weighted quantities in that counterexample, and does not claim exact forward transport of the ordinary return or a two-sided testing simulation estimate.

Section 10 supplies exact reverse Petz benchmark transport for environment-local channels and sufficient strict thresholds from reference-reducing protected joint subspaces, as well as the alternative $\zeta_J$ criterion. Here the spectral projection is taken directly on the physical environment matrix $\Omega$; no protected reference-reducing joint subspace and no small $\zeta_J$ assumption is required. The price is the explicit loss-scaled tail assumption containing $a$. The preservation of both marginals and the true-loss monotonicity agree with §10; they do not imply that every physical compression preserves a strict score.

Theorem 182.1 provides finitely many retained-spectrum-adapted resolvent certificates for the ordinary error. Theorem 182.2 bounds squared recovered-amplitude mass outside adaptive modular windows and, conditional on strict-excess seeds, obstructs a universal $o(\Delta)$ window-tail assertion. Those are mixed input spectral tails, not eigenvalue tails of the environment matrix in (183.16), and they do not provide (a) or (b). The present transfer only needs $t\le\gamma^2\Delta/8$, with a specified constant and strict input margin; it neither assumes nor concludes a universal $o(\Delta)$ recovered-amplitude tail. In particular the power envelope with $0<\beta\le1$ is permitted even though that envelope alone does not force a uniformly summable square-root tail.

Thus coefficient $2$ is sharp precisely for (183.1). No optimality is asserted for the residual or dimension constants. Uniform tail parameters for the entire genuine strict-excess class, existence of above-six physical seeds, and an unconditional assertion $C(2)=6$ are not established here. Arbitrary retained spectra, supported singular inputs, full trace norms and the original positive true loss are retained throughout the conditional transfer; no substitute score or deleted modular entries are used.

## 追加锚（本行以下为增补区）

## 184. Weighted Jordan control of physical environment compression and loss-scale binary experiments

This section continues §183 at Theory pin `fbe8e3180398abad66dc8991b2a445a6445327d5`. All spaces are finite dimensional, logarithms are natural, and trace norms are unhalved. The [weighted Jordan proof companion](../petz-weighted-jordan-cut-20261204/proof.txt) supplies the construction. The cut is on the actual environment and need not reduce the reference. The second theorem gives a physical collapsing-spectrum family which both separates the weighted and norm-weighted budgets and realizes a nontrivial finite-copy testing limit.

**Theorem 184.1 (Weighted nonreducing compression, true loss and finite spectral budgets).** Let $\rho,\sigma$ be density matrices on $R\otimes E$ with $\operatorname{supp}\rho\subseteq\operatorname{supp}\sigma$. Restrict $R$ to the support of its actual reference marginal, and put
$$
P=\operatorname{Tr}_E\rho,\qquad Q=\operatorname{Tr}_E\sigma>0,\qquad
A=Q^{-1/2}PQ^{-1/2},\qquad M=A\otimes I_E,
$$
$$
Y=\sqrt\sigma M\sqrt\sigma,\qquad
e=\|\rho-Y\|_1,\qquad
\Delta=D(\rho\Vert\sigma)-D(P\Vert Q).
$$
The retained dimension is arbitrary; the above-six strict-excess assertion below applies in particular to the retained qubit problem. No uniform lower bound on $Q$ is assumed, and $P$ and the joint reference may be singular. For an environment projection $J$, write $\Pi=I_R\otimes J$ and $\Pi^\perp=I-\Pi$. Define
$$
u=\operatorname{Tr}\rho\Pi^\perp,\quad v=\operatorname{Tr}\sigma\Pi^\perp,\quad
a_{\rm out}=\operatorname{Tr}Y\Pi^\perp,\quad
a_{\rm in}=\operatorname{Tr}M\sigma\Pi^\perp,
$$
$$
K=M\sqrt\sigma+\sqrt\sigma M,\qquad
\kappa=\|K_-\|_2,\qquad
b_J=2a_{\rm out}+a_{\rm in}+\frac\kappa2\sqrt v.
$$
Here $K_-$ is the positive negative part of the self-adjoint Jordan product. All four discarded masses are nonnegative; in particular $M$ commutes with $\Pi^\perp$.

Use the environment-local channel
$$
\mathcal F_J(Z)=JZJ\oplus\operatorname{Tr}((I_E-J)Z)|f\rangle\langle f|,
\qquad \Lambda_J=\operatorname{id}_R\otimes\mathcal F_J,
\qquad E_J=JE\oplus\mathbb C f.
$$
For $\rho_J=\Lambda_J(\rho)$ and $\sigma_J=\Lambda_J(\sigma)$, recompute the ordinary return and the exact loss:
$$
Y_J=\sqrt{\sigma_J}(A\otimes I_{E_J})\sqrt{\sigma_J},\qquad
e_J=\|\rho_J-Y_J\|_1,\qquad
\Delta_J=D(\rho_J\Vert\sigma_J)-D(P\Vert Q).
$$
Then
$$
\operatorname{Tr}_{E_J}\rho_J=P,\qquad
\operatorname{Tr}_{E_J}\sigma_J=Q,\qquad
0\le\Delta_J\le\Delta,\qquad \dim E_J\le\operatorname{rank}J+1,
$$
$$
e_J\ge e-2\sqrt u-2\sqrt{b_J}
       \ge e-\sqrt{8(u+b_J)}. \tag{184.1}
$$
For $\eta>0$, let $\gamma=\sqrt{6+\eta}-\sqrt{6+\eta/2}$. If $\Delta>0$, $e^2/\Delta>6+\eta$, and
$$
u+2a_{\rm out}+a_{\rm in}+\frac\kappa2\sqrt v
\le\frac{\gamma^2\Delta}{8}, \tag{184.2}
$$
then $\Delta_J>0$ and $e_J^2/\Delta_J>6+\eta/2$.

If the actual Jordan product $K$ is positive semidefinite, a cut-independent positive environment operator suffices:
$$
\Omega_g=\rho_E+2Y_E+
\operatorname{Tr}_R(\sqrt M\,\sigma\sqrt M),\qquad
\operatorname{Tr}\Omega_g=4. \tag{184.3}
$$
Write its eigenvalues in decreasing order as $\lambda_j$, padded with zeros. Under the strict-excess hypothesis, either of the following assumptions gives an actual compressed datum satisfying the preceding strict-excess conclusion. For $r\ge1$, $\beta>0$, $B\ge0$, the power-tail assumption and sufficient dimension are
$$
\lambda_{r+j}\le B\Delta j^{-1-\beta}\quad(j\ge1),\qquad
m=\max\left\{1,\left\lceil
\left(\frac{8B}{\beta\gamma^2}\right)^{1/\beta}
\right\rceil\right\},\qquad \dim E_J\le r+m+1. \tag{184.4}
$$
Alternatively, the square-root-tail assumption and sufficient dimension are
$$
\sum_{j>r}\sqrt{\lambda_j}\le B\sqrt\Delta,\qquad
m=\left\lceil\frac{8B^2}{\gamma^2}\right\rceil,\qquad
\dim E_J\le r+m+1. \tag{184.5}
$$
Thus uniform specified tail parameters give finite uniform budgets without a retained spectral floor or reference-reducing cut. Positivity of $K$ is an additional sufficient hypothesis, not a consequence of positivity of $M$ and $\sigma$.

*Proof.* The Kraus operators of $\mathcal F_J$ are the kept inclusion composed with $J$ and $|f\rangle\langle w|$ for an orthonormal basis $w$ of $(I_E-J)E$. Their adjoint products sum to $I_E$. On a joint input the flag block is a retained matrix, namely the partial trace of the discarded block. This proves preservation of both marginals, not just their traces. Support containment survives the channel because $\rho\le c\sigma$ for some finite $c$. Data processing first for $\Lambda_J$ and then for the compressed partial trace proves both exact-loss inequalities.

Block the reference root across $\Pi\oplus\Pi^\perp$:
$$
\sqrt\sigma=\begin{pmatrix}H&G\\G^*&C\end{pmatrix},\qquad
M=\operatorname{diag}(A_H,A_T),\qquad
D=(H^2+GG^*)^{1/2},\qquad X=D-H\ge0.
$$
Theorem 183.1, including its singular-support argument, gives
$$
\|X\|_2\le\tfrac12\|C\|_2\le\tfrac12\sqrt v.
$$
Since $HX+XH+X^2=GG^*$, cyclicity gives the exact identity
$$
\operatorname{Tr}A_HX^2
=\operatorname{Tr}A_HGG^*
 -\operatorname{Tr}(A_HH+HA_H)X.
$$
The head Jordan product is the compression of $K$. By the min-max principle the squared sum of its negative eigenvalues is at most that of $K$, hence its negative-part Hilbert–Schmidt norm is at most $\kappa$. As $X\ge0$, the last display implies
$$
\operatorname{Tr}A_HX^2\le
\operatorname{Tr}A_HGG^*+\frac\kappa2\sqrt v. \tag{184.6}
$$
Set $L=\sqrt\sigma\sqrt M$ and $L_H=(D\oplus0)\sqrt M$. The exact amplitude comparison is
$$
\begin{aligned}
\|L-L_H\|_2^2
&=\operatorname{Tr}A_HX^2+\operatorname{Tr}A_HGG^*
 +\operatorname{Tr}A_T(G^*G+C^2)\\
&\le2a_{\rm out}+a_{\rm in}+\frac\kappa2\sqrt v=b_J,
\end{aligned} \tag{184.7}
$$
because
$$
a_{\rm out}=\operatorname{Tr}A_HGG^*+\operatorname{Tr}A_TC^2,
\qquad a_{\rm in}=\operatorname{Tr}A_T(G^*G+C^2).
$$
Both amplitudes have Hilbert–Schmidt norm at most one, with $\|L\|_2^2=\operatorname{Tr}AQ=1$. Their left Gram products are respectively $Y$ and the head block of the recomputed $Y_J$, extended by zero. Consequently their trace-norm difference is at most $2\sqrt{b_J}$. The gentle estimate $\|\rho-\Pi\rho\Pi\|_1\le2\sqrt u$ and restriction of the compressed residual to its head prove (184.1). No equality $Y_J=\Lambda_J(Y)$ is used.

Under (184.2), $e_J\ge e-\gamma\sqrt\Delta>\sqrt{6+\eta/2}\sqrt\Delta$. If $\Delta_J=0$, equality in supported relative-entropy data processing for the compressed partial trace forces exact ordinary recovery, contradicting $e_J>0$. This proves strict-excess transfer with the true positive compressed loss.

When $K\ge0$, $\kappa=0$ and
$$
\operatorname{Tr}\Omega_g(I_E-J)=u+2a_{\rm out}+a_{\rm in}.
$$
Choose $J$ to retain the leading $r+m$ eigenvectors, or all of $E$ if fewer exist. Under (184.4), integral comparison gives discarded mass at most $B\Delta/(\beta m^\beta)\le\gamma^2\Delta/8$. Under (184.5), with $L_0=\sum_{j>r}\sqrt{\lambda_j}$, monotonicity gives
$$
\sum_{j>r+m}\lambda_j
\le\sqrt{\lambda_{r+m+1}}\sum_{j>r+m}\sqrt{\lambda_j}
\le\frac{L_0^2}{m+1}\le\frac{\gamma^2\Delta}{8}.
$$
This includes $B=0$, with zero tail and $m=0$. For general $K$, the same spectral mass estimate can be used only with the explicit additional defect $(\kappa/2)\sqrt v$ included in (184.2). $\square$

**Theorem 184.2 (Two-way binary product simulation and an exact physical Bayes limit).** In the notation of Theorem 184.1, define
$$
c_J=\max\left\{2u,\ 2a_{\rm out}+2a_{\rm in}+\frac\kappa2\sqrt v\right\},
\qquad \varepsilon_N=\min\{2,2\sqrt{Nc_J}\}. \tag{184.8}
$$
There are channels in both directions between the binary experiments $(\rho^{\otimes N},Y^{\otimes N})$ and $(\rho_J^{\otimes N},Y_J^{\otimes N})$ such that, for either hypothesis, the output differs from its target by unhalved trace norm at most $\varepsilon_N$. The channels are common to the two hypotheses and can be chosen as tensor powers of one-copy channels. Thus every actual collective binary POVM can be transported in either direction with each outcome probability changed by at most $\varepsilon_N/2$. In particular, along any sequence with bounded $N\Delta$ and $c_J=o(\Delta)$, these experiments have vanishing two-way simulation error. This assertion concerns $(\rho,Y)$; it does not assert weighted simulation of the separate hypothesis $\sigma$.

There is a supported physical family with $R=\mathbb C^2$, $E=\mathbb C^3$, a nonreducing environment cut and collapsing retained reference eigenvalue for which this regime is nontrivial. For $0<t<1/4$, set
$$
J=|0\rangle\langle0|+|1\rangle\langle1|,\qquad
z=t\sqrt{\log(1/t)},\qquad b=(1-t^4)/2,
$$
$$
S=\operatorname{diag}(b,b,t^4)
+t^3(|0\rangle\langle2|+|2\rangle\langle0|),\qquad
T=\operatorname{diag}(t/2,t/2,1-t),
$$
$$
\rho_0=\operatorname{diag}(1/2+z,1/2-z,0),\qquad
\rho_1=|0\rangle\langle0|,
$$
$$
\sigma=t|0\rangle\langle0|_R\otimes S
 +(1-t)|1\rangle\langle1|_R\otimes T,
\qquad
\rho=(1-t^2)|0\rangle\langle0|_R\otimes\rho_0
 +t^2|1\rangle\langle1|_R\otimes\rho_1. \tag{184.9}
$$
For this family $K\ge0$ and
$$
\Delta\sim3t^2\log(1/t),\qquad
c_J=4\big((1-t^2)t^4+t^2(1-t)\big)=o(\Delta),
\qquad \|A\|_\infty v\longrightarrow\infty. \tag{184.10}
$$
If integers $N=N(t)$ satisfy $N\Delta\to\ell\in(0,\infty)$, the optimal equal-prior Bayes errors of both actual binary experiments converge to
$$
\Phi\big(-\sqrt{\ell/3}\big), \tag{184.11}
$$
where $\Phi$ is the standard normal distribution function. Thus the weighted bound yields actual collective-testing transfer at bounded positive total true loss, whereas the norm-weighted tail bound is vacuous on the same family.

*Proof of two-way simulation.* Embed the original space and $R\otimes E_J$ into the common space $\mathcal H=(R\otimes E)\oplus(R\otimes\mathbb C f)$, identifying their heads. Their embedded source densities have normalized amplitudes
$$
U=\begin{pmatrix}\sqrt\rho&0\\0&0\end{pmatrix},\qquad
U_J=\begin{pmatrix}\Pi\sqrt\rho&0\\0&\sqrt{\rho_T}\end{pmatrix},
\qquad \rho_T=\operatorname{Tr}_E(\Pi^\perp\rho\Pi^\perp),
$$
with squared Hilbert–Schmidt distance $2u$. Their embedded return densities have amplitudes given by $L$ and $L_H$ in the original summand and an additional orthogonal flag amplitude $\sqrt{\sigma_T}\sqrt A$ for the compressed return, where $\sigma_T=\operatorname{Tr}_E(\Pi^\perp\sigma\Pi^\perp)$. Its squared norm is $\operatorname{Tr}A\sigma_T=a_{\rm in}$. Both full amplitudes are normalized, and (184.7) bounds their squared distance by $b_J+a_{\rm in}$.

For any two normalized amplitudes with squared distance $d^2$, root fidelity is at least $1-d^2/2$. Fidelity multiplicativity and the pure-state trace-distance bound therefore give product trace distance at most $\min\{2,2\sqrt{Nd^2}\}$: when $Nd^2<1$, use $1-F^2\le d^2$ and $1-(F^2)^N\le N(1-F^2)$; otherwise the trivial bound is enough. This proves the common-embedding estimate with (184.8).

Each isometric embedding has a CPTP retraction, obtained by projecting onto its range and replacing the orthogonal complement by any fixed density. Composing the other embedding with this retraction gives a hypothesis-independent channel in each direction. Contractivity transfers the common-space bound to their outputs, and tensor powers give the claimed product channels, as in §9.3. Pullback of a collective POVM by their adjoints gives physical measurements. The factor $1/2$ for outcome probabilities follows because the differences have trace zero. In particular, if $R_N^*$ and $R_{N,J}^*$ denote optimal equal-prior Bayes errors, then
$$
|R_N^*-R_{N,J}^*|\le\varepsilon_N/2.
$$

*Verification of the physical family and the entropy constant.* On the stated interval, $z<1/2$ and $bt^4>t^6$, so $S,T$ are faithful densities and (184.9) consists of physical supported densities. Their actual marginals and ordinary return are
$$
P=\operatorname{diag}(1-t^2,t^2),\quad
Q=\operatorname{diag}(t,1-t),\quad
A=\operatorname{diag}\left(\frac{1-t^2}{t},\frac{t^2}{1-t}\right),
$$
$$
Y=(1-t^2)|0\rangle\langle0|_R\otimes S
+t^2|1\rangle\langle1|_R\otimes T.
$$
Here $M$ commutes with $\sqrt\sigma$, whence $K=2M\sqrt\sigma\ge0$, although $\Pi$ does not commute with $\sigma$ because of its $t^3$ off-diagonal block. Direct computation gives
$$
u=0,\qquad a_{\rm in}=a_{\rm out}=h_t:=(1-t^2)t^4+t^2(1-t),\qquad
v=t^5+(1-t)^2.
$$
Thus $c_J=4h_t=O(t^2)$ and $\|A\|_\infty v\sim1/t$. No second, weaker fixture is needed for separation.

Blockwise relative entropy cancels the retained classical term exactly:
$$
\Delta=(1-t^2)D(\rho_0\Vert S)+t^2\log(2/t). \tag{184.12}
$$
To verify its leading constant, write $g=b-t^4$, which is bounded below by a positive constant, and
$$
\delta_t=\frac{2t^6}{\sqrt{g^2+4t^6}+g}=O(t^6).
$$
The two eigenvalues of the $0,2$ block of $S$ are exactly
$$
\lambda_+=b+\delta_t,\qquad \lambda_-=t^4-\delta_t.
$$
The squared overlap of $|0\rangle$ with the lower eigenvector is
$$
w_t=\frac{\delta_t}{g+2\delta_t}=O(t^6).
$$
Consequently
$$
\langle0|\log S|0\rangle
=(1-w_t)\log(b+\delta_t)+w_t\log(t^4-\delta_t)
=\log b+O(t^6\log(1/t)),
$$
while $\langle1|\log S|1\rangle=\log b$. It follows, with $p=1/2+z$, that
$$
\begin{aligned}
D(\rho_0\Vert S)
&=D(\operatorname{Ber}(p)\Vert\operatorname{Ber}(1/2))
 -\log(1-t^4)+O(t^6\log(1/t))\\
&=2z^2+O(z^4)+O(t^4)+O(t^6\log(1/t)).
\end{aligned}
$$
The first term of (184.12) contributes $2t^2\log(1/t)$ and the second contributes $t^2\log(1/t)$, proving the coefficient $3$ in (184.10). In particular,
$$
Nt^2\to0,\qquad Nz^2\to\ell/3,\qquad Nc_J\to0,
\qquad N\|A\|_\infty v\to\infty. \tag{184.13}
$$

*Verification of the testing and estimator constants.* Let $\bar\rho$ and $\bar Y$ be the densities supported entirely on $R=0$ and the two head coordinates, with respective Bernoulli laws $\operatorname{Ber}(1/2+z)$ and $\operatorname{Ber}(1/2)$. Their one-copy errors satisfy the explicit bounds
$$
\|\rho-\bar\rho\|_1=2t^2,\qquad
\|Y-\bar Y\|_1\le2t^2+2t^3+2t^4. \tag{184.14}
$$
For the second inequality, $\|S-\operatorname{diag}(1/2,1/2,0)\|_1\le2t^3+2t^4$ by separating the off-diagonal and diagonal parts. Telescoping tensor products and (184.13) show that both $N$-copy errors are $o(1)$. These estimates compare the full quantum densities, so they justify the limiting optimal collective risk, not only the risk of a selected classical measurement.

For completeness, take the Bernoulli outcome labelled zero as a success and let $K_N$ count successes. The exact natural log likelihood of the alternative $\operatorname{Ber}(1/2+z)$ against the null $\operatorname{Ber}(1/2)$ is
$$
L_N=K_N\log(1+2z)+(N-K_N)\log(1-2z).
$$
The equal-prior likelihood-ratio estimator selects the alternative when $K_N>N\theta_z$, with arbitrary randomization at equality, where
$$
\theta_z=\frac{-\log(1-2z)}{\log((1+2z)/(1-2z))}
=\frac12+\frac z2+\frac{z^3}{3}+O(z^5). \tag{184.15}
$$
Under the null and alternative respectively, the one-copy means and variances of the log likelihood are
$$
\mu_0=\tfrac12\log(1-4z^2)=-2z^2+O(z^4),\qquad
\mu_1=2z^2+O(z^4),
$$
$$
s_0^2=\tfrac14\left[\log\frac{1+2z}{1-2z}\right]^2
=4z^2+O(z^4),\qquad
s_1^2=(\tfrac14-z^2)\left[\log\frac{1+2z}{1-2z}\right]^2
=4z^2+O(z^4).
$$
The centered one-copy values are $O(z)$, whereas $Ns_i^2\to4\ell/3>0$, so the triangular-array Lindeberg condition holds. Therefore
$$
L_N\ \Longrightarrow\
\mathcal N(-2\ell/3,4\ell/3)\quad\hbox{under the null},\qquad
\mathcal N(2\ell/3,4\ell/3)\quad\hbox{under the alternative}.
$$
Equivalently, under the null the threshold in (184.15) has standardized limit $\sqrt N z\to\sqrt{\ell/3}$; under the alternative it has limit $-\sqrt{\ell/3}$. The continuous Gaussian limits make the tie probability vanish, and both error probabilities tend to $\Phi(-\sqrt{\ell/3})$. The full-state comparison (184.14) transfers this optimal equal-prior limit to $(\rho^{\otimes N},Y^{\otimes N})$. Two-way simulation transfers the same limit to the recomputed compressed pair. $\square$

The family proves loss-scale testing separation with collapsing $Q$ and an actual nonreducing cut. It is not a strict-excess seed: indeed $e=2z+o(z)$ and $e^2/\Delta\to4/3$. Theorem 184.1 remains conditional on a genuine above-six input and on the stated tail budget. No uniform weighted spectral-tail theorem for the entire strict-excess class, existence of above-six seeds, or unconditional resolution of $C(2)=6$ follows. The present Jordan condition supplies an additional weighted case beyond §183; it does not remove the noncommuting obstruction of §9 without that condition or its explicit negative-part defect. These are ordinary analytic proofs, without a claim of Lean or official formal acceptance.

## 追加锚（本行以下为增补区）

## 185. Zero weighted tails at vanishing loss and faithful collective decision transfer

This section continues §184 at Theory pin `1139f7cf894f469e63e99bc32198fa7db213643e`. Proposition 9.2 of *Ordinary Petz Marginal Noise and Boundary Testing* is the $t=1$ special case of the supported family. The additional assertions here concern $t\downarrow0$, the true-loss scale, and faithful regularizations on that scale. All logarithms are natural and all trace norms are unhalved.

We use environment-first order $E\otimes R$, with $E=R=\mathbb C^2$; this is just the tensor permutation of §184. Let $T=\operatorname{Tr}_E$, $P=T\rho$, $Q=T\sigma$, $A=Q^{-1/2}PQ^{-1/2}$, $M=I_E\otimes A$, and $Y=\sqrt\sigma M\sqrt\sigma$. Keep environment level zero and send level one to an external flag, using the channel $\Lambda_J$ of §184 with $J=P_{|0\rangle}$. Put $\Pi=J\otimes I_R$ and recompute $Y_J$ from $\sigma_J=\Lambda_J\sigma$ and the actual retained pair, rather than substituting $\Lambda_JY$. Write
$$
\Delta=D(\rho\Vert\sigma)-D(P\Vert Q),\quad
\Delta_J=D(\rho_J\Vert\sigma_J)-D(P\Vert Q),\quad
e=\|\rho-Y\|_1,\quad e_J=\|\rho_J-Y_J\|_1.
$$
The budget definitions throughout are exactly those of §184:
$$
u=\operatorname{Tr}\rho\Pi^\perp,\quad
v=\operatorname{Tr}\sigma\Pi^\perp,\quad
a_{\rm out}=\operatorname{Tr}Y\Pi^\perp,\quad
a_{\rm in}=\operatorname{Tr}M\sigma\Pi^\perp,
$$
$$
K=M\sqrt\sigma+\sqrt\sigma M,\quad \kappa=\|K_-\|_2,\quad
b_J=2a_{\rm out}+a_{\rm in}+\frac\kappa2\sqrt v,\quad
c_J=\max\{2u,2a_{\rm out}+2a_{\rm in}+\tfrac\kappa2\sqrt v\}.
\tag{185.1}
$$
Here $K_-$ denotes the positive negative part and $\|\cdot\|_2$ is the Hilbert–Schmidt norm.

**Theorem 185.1 (Zero-weighted-tail vanishing-loss obstruction).** There is a supported physical family with retained reference uniformly bounded below near $t=0$ and a fixed nonreducing environment cut, such that $u=a_{\rm out}=a_{\rm in}=0$ identically, while $\Delta,\Delta_J$ vanish quadratically and are strictly positive for small $t>0$. Define
$$
A_* =\frac2{2+\sqrt{10}},\qquad B_* =\frac2{2+\sqrt5},\qquad D_* =\frac12,
\qquad \alpha=D_*-A_*,\quad \beta=B_*-A_*.
\tag{185.2}
$$
Then $0<\beta<\alpha$, and the family has
$$
\Delta=L_0t^2+O(t^4),\quad \Delta_J=L_1t^2+O(t^4),\quad
e=2\alpha t+O(t^3),\quad e_J=2\beta t+O(t^3),
\tag{185.3}
$$
where the explicit coefficients below satisfy
$$
\begin{aligned}
0.08103&<L_0<0.08104,&0.05603&<L_1<0.05604,\\
0.6255&<4\alpha^2/L_0<0.6256,&
0.5122&<4\beta^2/L_1<0.5124.
\end{aligned}\tag{185.4}
$$
Thus the actual squared score strictly decreases under this cut for all sufficiently small $t>0$, although all three weighted tails vanish. Moreover,
$$
\frac{(\kappa/2)\sqrt v}{t^2}\longrightarrow\frac{\sqrt5}{32},
\qquad
\frac{\|Y-Y_J\|_1^2}{t^2}\longrightarrow4(D_*-B_*)^2>0
\tag{185.5}
$$
in the common kept/flag embedding. In particular the omitted Jordan defect is of the same order as the true loss, not $o(\Delta)$.

*Proof: physical states and actual returns.* On coordinates $(00,01,11)$ take
$$
S_t=\begin{pmatrix}2&t&0\\t&2&1\\0&1&2\end{pmatrix},\qquad
Z_t^2=14+2t^2,\qquad 0<t\le1,
\tag{185.6}
$$
and extend $S_t$ by zero on coordinate $10$. Its leading principal minors on the active subspace are $2$, $4-t^2$, and $6-2t^2$, so it is strictly positive there. Set $\sigma_t=S_t^2/Z_t^2$. Its trace is one. Its kept and discarded block numerators, and its retained reference numerator, are respectively
$$
C_t=\begin{pmatrix}4+t^2&4t\\4t&5+t^2\end{pmatrix},\qquad
T_0=\operatorname{diag}(0,5),\qquad
Q_{0,t}=C_t+T_0=\begin{pmatrix}4+t^2&4t\\4t&10+t^2\end{pmatrix}.
\tag{185.7}
$$
Thus $Q_t=Q_{0,t}/Z_t^2$ tends to $\operatorname{diag}(4,10)/14>0$. Put $r_t=4+t^2$ and define retained unit vectors
$$
p_t=\frac{Q_{0,t}^{1/2}e_0}{\sqrt{r_t}},\quad
z_t=\frac{C_t^{1/2}e_0}{\sqrt{r_t}},\quad
y_t=\frac{2e_0+te_1}{\sqrt{r_t}}.
\tag{185.8}
$$
Take $\rho_t=P_{|0\rangle\otimes p_t}$. Its support is in the active subspace, hence in $\operatorname{supp}\sigma_t$. Its retained state is $P_{p_t}$ and direct inversion of the actual $Q_t^{1/2}$ gives
$$
A_t=\frac{Z_t^2}{r_t}P_{e_0}.
\tag{185.9}
$$
The two columns of $S_t$ selected by $I_E\otimes P_{e_0}$ are $S_te_{00}=2e_{00}+te_{01}$ and $S_te_{10}=0$. Consequently
$$
Y_t=P_{|0\rangle\otimes y_t},\qquad
\rho_{t,J}=P_{|0\rangle\otimes p_t},\qquad
Y_{t,J}=P_{|0\rangle\otimes z_t}.
\tag{185.10}
$$
For the last identity the compressed reference is $(C_t\oplus T_0)/Z_t^2$, and $T_0^{1/2}e_0=0$. This verifies recomputation of the return and its unit trace. Both the source and old return are kept, so $u=a_{\rm out}=0$; also $a_{\rm in}=\operatorname{Tr}A_tT_0/Z_t^2=0$. The reference cross block is nonzero (its numerator is $\left(\begin{smallmatrix}0&t\\0&4\end{smallmatrix}\right)$), so the cut does not reduce the reference. At $t=1$, (185.6)–(185.10) are exactly the supported example of Proposition 9.2, with its normalization $Z_1^2=16$.

*Proof: slopes and true-loss coefficients.* For a positive two-by-two matrix $H$,
$$
H^{1/2}=\frac{H+\sqrt{\det H}\,I}{\sqrt{\operatorname{Tr}H+2\sqrt{\det H}}}.
$$
It follows that the slopes (second coordinate divided by first) of $p_t,z_t,y_t$ are
$$
\frac{4t}{r_t+\sqrt{\det Q_{0,t}}}=A_*t+O(t^3),\qquad
\frac{4t}{r_t+\sqrt{\det C_t}}=B_*t+O(t^3),\qquad D_*t.
\tag{185.11}
$$
The inequalities $0<A_*<B_*<D_*$ follow immediately from $2<\sqrt5<\sqrt{10}$. For positive-first-coordinate real unit vectors with slopes $h,k$, the unhalved projector distance is
$$
\frac{2|h-k|}{\sqrt{(1+h^2)(1+k^2)}}.
\tag{185.12}
$$
This proves the residual expansions in (185.3) and the benchmark-distance limit in (185.5).

Both the joint source and retained source are pure, so their entropy terms cancel in the loss. The reference normalization logarithms also cancel. Therefore the exact losses are
$$
\Delta_t=\langle p_t,\log Q_{0,t}\,p_t\rangle
 -\langle \widetilde p_t,2\log S_t\,\widetilde p_t\rangle,
\qquad
\Delta_{t,J}=\langle p_t,(\log Q_{0,t}-\log C_t)p_t\rangle,
\tag{185.13}
$$
where $\widetilde p_t=(p_{t,0},p_{t,1},0)$ in the active three coordinates, and the logarithm of $S_t$ is taken on that positive subspace.

For $x\ne v$, define the scalar divided differences
$$
L(x,v)=\frac{\log(v/x)}{v-x},\qquad
U(x,v)=\frac{L(x,v)-1/x}{v-x}.
$$
The verifiable coefficient formulas are
$$
\begin{aligned}
F(v)&=\frac14+16U(4,v)+8A_*L(4,v)+A_*^2\log(v/4),\\
G&=\sum_{v\in\{1,3\}}\big[U(2,v)+2A_*L(2,v)+A_*^2\log(v/2)\big],\\
L_0&=F(10)-G,\qquad L_1=F(10)-F(5).
\end{aligned}\tag{185.14}
$$
Here is a derivation, including the state normalization contribution. If
$H(t)=H_0+tV+t^2W$ is positive near zero, the contour-resolvent expansion of $f(H(t))$ gives, in an eigenbasis of $H_0$, first coefficient $f^{[1]}(x_i,x_j)V_{ij}$ and second coefficient
$$
f^{[1]}(x_i,x_j)W_{ij}
+\sum_k f^{[2]}(x_i,x_k,x_j)V_{ik}V_{kj}.
\tag{185.15}
$$
Indeed these terms are the contour integrals of $RVR$, $RWR$, and $RVRVR$ with $R=(z-H_0)^{-1}$; their scalar integrals are the indicated divided differences, including repeated nodes. For $f=\log$, $f^{[2]}(x,v,x)=U(x,v)$.

For $H(t)=\left(\begin{smallmatrix}4+t^2&4t\\4t&v+t^2\end{smallmatrix}\right)$ and the normalized vector $p_t=e_0+A_*te_1-\tfrac12A_*^2t^2e_0+O(t^3)$, the $00$ log coefficient is $1/4+16U(4,v)$; the first off-diagonal coefficient contributes $8A_*L(4,v)$ to the expectation; the vector's quadratic contribution is $A_*^2(\log v-\log4)$. Thus the expectation is $\log4+F(v)t^2+O(t^4)$ for $v=10,5$.

For $S_0$, the vector $e_{00}$ has eigenvalue $2$ and the complementary $(01,11)$ block has eigenvalues $1,3$. The vector $e_{01}$ has squared overlap $1/2$ with each complementary eigenspace. The perturbation couples $e_{00}$ to $e_{01}$ with coefficient one, and there is no quadratic matrix term. Applying (185.15) with $f=2\log$ gives the $00$ coefficient $\sum_{v=1,3}U(2,v)$. The state/matrix cross coefficient is $2A_*\sum_{v=1,3}L(2,v)$, and the normalized-state contribution is $A_*^2\sum_{v=1,3}\log(v/2)$. Their sum is $G$. At zero this expectation is $2\log2=\log4$, so the constant terms cancel in (185.13). All these scalar expectations are analytic near zero. Conjugation by reflection of the first active coordinate changes $t$ to $-t$ and sends the source vector to its negative reflected vector; hence the expectations are even. This proves the $O(t^4)$ remainders and (185.3), with the coefficients (185.14).

*Exact interval certification.* Use rational interval arithmetic. For $m=5,10$, integer square root at scale $10^{25}$ brackets $\sqrt m$ with width $10^{-25}$. For positive rational $q$, put $z=(q-1)/(q+1)$; then
$$
\log q=2\sum_{j=0}^{89}\frac{z^{2j+1}}{2j+1}+R,
\qquad |R|\le\frac{2|z|^{181}}{181(1-z^2)}.
\tag{185.16}
$$
This follows by integrating the geometric series for $2/(1-z^2)$ or summing the absolute tail. Every denominator interval is checked not to contain zero. Multiplication encloses all endpoint products (including the use of `square`), so dependence can widen an interval but cannot invalidate it. The strict rational containment assertions prove (185.4), rather than relying on rounded floating-point samples.

Evaluating (185.14) with these intervals gives the four strict enclosures in (185.4).
In particular $L_0,L_1>0$, and the disjoint score intervals imply $e_J^2/\Delta_J<e^2/\Delta$ for all sufficiently small positive $t$.

*Proof: Jordan scale.* From (185.9), the only nonzero block of $K_t$ is on $(00,01)$ and is
$$
\frac{Z_t}{r_t}\begin{pmatrix}4&t\\t&0\end{pmatrix}.
$$
Its eigenvalues are $(Z_t/r_t)(2\pm\sqrt{4+t^2})$, so
$$
\kappa_t=\frac{Z_t}{r_t}(\sqrt{4+t^2}-2),\quad
v_t=\frac5{Z_t^2},\quad
\frac{\kappa_t}{2}\sqrt{v_t}
=\frac{\sqrt5}{2r_t}(\sqrt{4+t^2}-2)
=\frac{\sqrt5}{32}t^2+O(t^4).
\tag{185.17}
$$
This proves (185.5). In particular $K_t$ is not positive for $t>0$; positivity cannot be inferred from the zero weighted tails. $\square$

**Theorem 185.2 (Loss-scale collective decisions and faithful transfer).** Let $N=N(t)$ be positive integers with $N\Delta_t\to\ell\in(0,\infty)$, and put $X=\ell/L_0$. Let
$$
O_{N,t}=(\rho_t^{\otimes N},Y_t^{\otimes N}),\qquad
C_{N,t}=(\rho_{t,J}^{\otimes N},Y_{t,J}^{\otimes N}).
$$
For a fixed prior $\pi\in(0,1)$ on the first hypothesis, their optimal collective binary Bayes errors tend respectively to
$$
\mathcal B_\alpha(X,\pi)=\frac{1-\sqrt{1-4\pi(1-\pi)e^{-\alpha^2X}}}{2},\qquad
\mathcal B_\beta(X,\pi)=\frac{1-\sqrt{1-4\pi(1-\pi)e^{-\beta^2X}}}{2}.
\tag{185.18}
$$
The compressed limit is strictly larger. With directed full-trace deficiency defined by
$$
\delta(U\to V)=\inf_{\Gamma\ {\rm CPTP}}\max_{i=0,1}\|\Gamma(U_i)-V_i\|_1,
$$
where each channel is common to the two hypotheses and may act collectively on all copies, the limits are
$$
\delta(O_{N,t}\to C_{N,t})\longrightarrow0,\qquad
\delta(C_{N,t}\to O_{N,t})\longrightarrow
\sqrt{1-e^{-\alpha^2X}}-\sqrt{1-e^{-\beta^2X}}>0.
\tag{185.19}
$$
There is also a family with both joint states faithful, the same fixed cut, $u,a_{\rm out},a_{\rm in}=o(\Delta)$, the same two quadratic loss coefficients and score limits, and exactly the limits (185.18)–(185.19) when its own original loss satisfies $N\Delta\to\ell$. Thus smallness of just these three weighted tails relative to the true loss does not suffice for vanishing two-way collective simulation error on bounded positive total-loss windows.

*Proof: pure collective experiments and attainability.* By (185.3), $Nt^2\to X$ and $N\to\infty$. If
$$
c_h(t)=|\langle p_t,y_t\rangle|,\qquad c_d(t)=|\langle p_t,z_t\rangle|,
$$
then (185.11) gives
$$
c_h(t)^2=1-\alpha^2t^2+O(t^4),\qquad
c_d(t)^2=1-\beta^2t^2+O(t^4).
$$
Taking logarithms yields $c_h(t)^{2N}\to e^{-\alpha^2X}$ and $c_d(t)^{2N}\to e^{-\beta^2X}$, since $Nt^4\to0$. The two pure-state Helstrom formula is $(1-\sqrt{1-4\pi(1-\pi)c^{2N}})/2$, proving (185.18) for the actual optimal collective POVMs. Its strict comparison follows from $0<\beta<\alpha$ and $X>0$.

For all sufficiently small $t>0$, $0<c_h(t)<c_d(t)<1$. The pure CPTP attainability theorem in §10.3 of the first volume, applied to overlaps $c_h(t)^N,c_d(t)^N$, gives the exact finite-copy identities
$$
\delta(O_{N,t}\to C_{N,t})=0,\qquad
\delta(C_{N,t}\to O_{N,t})=
\sqrt{1-c_h(t)^{2N}}-\sqrt{1-c_d(t)^{2N}}.
\tag{185.20}
$$
For clarity, the first equality is realized by mapping the two original pure vectors isometrically to the compressed vectors tensored with two ancilla vectors of overlap $(c_h/c_d)^N$, and tracing out the ancilla; matching Gram matrices proves the isometry. For the reverse optimizer, use the orthonormal sum/difference encodings $U,V$ of the compressed and original pairs. In those coordinates the two states are $(I\pm s_a X+aZ)/2$ on input and $(I\pm s_b X+bZ)/2$ on target, where $a=c_d^N$, $b=c_h^N$, $s_x=\sqrt{1-x^2}$. Apply $W\mapsto qW+(1-q)XWX$ with $q=(1+b/a)/2$. It fixes the $X$ coefficient and changes $aZ$ to $bZ$. Each output error is $s_b-s_a$ in full trace norm. Extend to the full carriers by sending the complement of the pair span to any fixed density, as in §10.3. These are genuine common CPTP maps; their errors attain the lower bound from contraction of the pair contrast and the triangle inequality. Thus (185.19) concerns optimal collective simulators, not just the prescribed environment compressor. Taking limits in (185.20) proves it.

*Proof: an explicit faithful regularization.* Put $\varepsilon=t^4$ and define
$$
W_{t,\varepsilon}=\|S_t+\varepsilon I_4\|_2^2
=14+2t^2+12\varepsilon+4\varepsilon^2,\qquad
\sigma_{t,\varepsilon}=\frac{(S_t+\varepsilon I_4)^2}{W_{t,\varepsilon}},\quad
Q_{t,\varepsilon}=T\sigma_{t,\varepsilon}.
$$
Let
$$
p_{t,\varepsilon}=\frac{Q_{t,\varepsilon}^{1/2}e_0}
 {\sqrt{(Q_{t,\varepsilon})_{00}}},\qquad
\rho_{t,\varepsilon}=(1-\varepsilon)P_{|0\rangle\otimes p_{t,\varepsilon}}
 +\varepsilon\sigma_{t,\varepsilon}.
\tag{185.21}
$$
For small $t>0$, both joint states are strictly positive: the reference root is strictly positive, and the source dominates $\varepsilon\sigma_{t,\varepsilon}$. Their actual likelihood is exactly
$$
A_{t,\varepsilon}=
\frac{1-\varepsilon}{(Q_{t,\varepsilon})_{00}}P_{e_0}+\varepsilon I_R.
\tag{185.22}
$$
The retained reference retains a uniform positive floor.

Here are explicit blocks and tails, avoiding any appeal to a generic square-root continuity bound at a singular matrix. Put
$$
H_{t,\varepsilon}=\begin{pmatrix}2+\varepsilon&t\\t&2+\varepsilon\end{pmatrix},\quad
C_{t,\varepsilon}=H_{t,\varepsilon}^2+\operatorname{diag}(0,1),\quad
T_\varepsilon=\operatorname{diag}(\varepsilon^2,1+(2+\varepsilon)^2),
$$
$$
r_{t,\varepsilon}=(2+\varepsilon)^2+t^2+\varepsilon^2.
$$
The kept and flag blocks of the compressed reference are $C_{t,\varepsilon}/W_{t,\varepsilon}$ and $T_\varepsilon/W_{t,\varepsilon}$, and $(Q_{t,\varepsilon})_{00}=r_{t,\varepsilon}/W_{t,\varepsilon}$. Its exact flag root before scalar normalization is
$\operatorname{diag}(\varepsilon,\sqrt{1+(2+\varepsilon)^2})$. Substitution into the budget definitions gives
$$
\begin{aligned}
v_{t,\varepsilon}&=\frac{\varepsilon^2+1+(2+\varepsilon)^2}{W_{t,\varepsilon}},\\
u_{t,\varepsilon}&=\varepsilon v_{t,\varepsilon},\\
a_{{\rm out},t,\varepsilon}=a_{{\rm in},t,\varepsilon}
&=\frac{(1-\varepsilon)\varepsilon^2}{r_{t,\varepsilon}}
 +\varepsilon v_{t,\varepsilon}=O(\varepsilon).
\end{aligned}\tag{185.23}
$$
Indeed the pure-likelihood contribution to the original return is
$$
\frac{1-\varepsilon}{r_{t,\varepsilon}}
\bigl(|(2+\varepsilon)e_{00}+te_{01}\rangle
\langle(2+\varepsilon)e_{00}+te_{01}|+\varepsilon^2P_{e_{10}}\bigr),
$$
and its mixture contribution is $\varepsilon\sigma_{t,\varepsilon}$. For the compressed return replace the kept ket by the embedded $C_{t,\varepsilon}^{1/2}e_0$ and the tail projector by $P_{f0}$; its mixture contribution is $\varepsilon\sigma_{t,\varepsilon,J}$. This proves the tail identities and shows directly that each regularized source and each return differs from its pure predecessor at the same $t$ by $O(\varepsilon)$ in full trace norm. The positive kept square root and retained square root are uniformly smooth here, so their changes are $O(\varepsilon)$; the explicit flag root shows that no $O(\sqrt\varepsilon)$ loss enters these estimates.

For completeness the two true losses obey, uniformly for small $t$,
$$
\Delta_{t,\varepsilon}-\Delta_t=O(\varepsilon|\log\varepsilon|),\qquad
\Delta_{t,\varepsilon,J}-\Delta_{t,J}=O(\varepsilon|\log\varepsilon|).
\tag{185.24}
$$
To verify this at the singular predecessor, expand relative entropy as $-S(\rho)-\operatorname{Tr}\rho\log\sigma$. On the fixed active three-dimensional subspace, $S_t$ has a uniform positive floor near $t=0$, so the regularized reference logarithm there changes by $O(\varepsilon)$. The pure source in (185.21) stays on that subspace and moves by $O(\varepsilon)$. The pure predecessor has no component on the kernel. The mixed-source contribution has weight $\varepsilon$ and logarithm bounded by $O(1+|\log\varepsilon|)$, since the smallest regularized reference eigenvalue is $\varepsilon^2/W_{t,\varepsilon}$. The same argument applies after compression: the kept reference is uniformly positive, the pure source is kept, and the flag eigenvalues have minimum $\varepsilon^2/W_{t,\varepsilon}$. The source entropies change by $O(\varepsilon|\log\varepsilon|)$ by the fixed-dimensional entropy modulus. Finally, both retained states move by $O(\varepsilon)$, the retained reference has a uniform floor, and the retained source entropy has the same entropy modulus. Subtracting the retained relative entropy proves (185.24).

With $\varepsilon=t^4$, (185.24) is $o(t^2)$. Thus both faithful losses have the coefficients $L_0,L_1$ in (185.3), each tail in (185.23) is $o(\Delta_{t,\varepsilon})$, and the $O(\varepsilon)$ residual perturbations preserve the two score limits and their strict ordering. If $N\Delta_{t,\varepsilon}\to\ell$, then $Nt^2\to X$ and $N\varepsilon\to0$. Telescoping tensor products gives, for each of the four source/return states $W$,
$$
\|W_{t,\varepsilon}^{\otimes N}-W_t^{\otimes N}\|_1
\le N\|W_{t,\varepsilon}-W_t\|_1=O(N\varepsilon)=o(1).
\tag{185.25}
$$
Helstrom's formula transfers the optimal Bayes limits. For directed deficiency, if the maximal per-hypothesis changes of two experiments are $d_U,d_V$, contraction and the triangle inequality bound the change in every channel objective by $d_U+d_V$. Taking infima, and interchanging the perturbed and original experiments, proves the same bound for the absolute change in deficiency. Apply this with (185.25) to transfer both limits (185.19). In particular the strictly positive reverse limit survives optimization over every collective CPTP simulator in the faithful model. $\square$

**Three-to-two environment cut.** Embed the supported example by adjoining a zero third environment level and send the full complement of level zero to one flag. Isometric inclusion preserves both Umegaki entropies and the ordinary return. The compressed reference and source are exactly the preceding kept and flagged blocks. For the faithful version use $S_t+\varepsilon I_6$ before normalization, with $S_t$ extended by zero. The extra environment level adds $\varepsilon^2 I_R$ to the unnormalized flagged reference. Its square root before scalar normalization is
$$
\operatorname{diag}\bigl(\sqrt{2}\varepsilon,\sqrt{1+(2+\varepsilon)^2+\varepsilon^2}\bigr).
$$
The total reference normalization changes by $O(\varepsilon)$ and the reference on the old three-dimensional active space retains its positive spectral floor. The kept and flag root formulas, the entropy estimates in (185.24), and tensor telescoping thus give the same limits for this three-to-two channel with faithful source and reference. Its discarded masses satisfy $u,a_{\rm out},a_{\rm in}=O(\varepsilon)$, and the Jordan matrix changes by $O(\varepsilon)$ in Hilbert–Schmidt norm.

Both score limits lie below one. General above-six compression and the conjecture $C(2)=6$ remain open. The quadratic coefficients, collective limits and faithful transfer were checked in independent analytic review. Lean formalization remains open.

## 追加锚（本行以下为增补区）

## 186. Optimal attenuation and the loss scale of ordinary Petz testing

All logarithms are natural and the score uses the unhalved trace norm. The true loss is the joint Umegaki divergence minus the retained divergence.

**Theorem 186.1 (Unique optimal attenuation on a fixed kept support).** Let $P,Q$ be retained states with $Q>0$, and on the environment set $s=\left(\begin{smallmatrix}q&b\\\bar b&1-q\end{smallmatrix}\right)>0$ with $0<q<1$. Take the physical source and reference
$$
\rho=P\otimes |0\rangle\langle0|,\qquad \sigma=Q\otimes s.
$$
Use the single kept Kraus operator $L_x=\sqrt{x}|h\rangle\langle0|$ for $0<x\le1$ and send the unsuccessful part to a distinct flag. The true loss and full residual after this channel are
$$
d_q(x)=x\log(1/q)+(1-x)\log\frac{1-x}{1-qx},
\qquad e_q(x)=2x(1-q).
$$
The actual score $S_q(x)=4x^2(1-q)^2/d_q(x)$ has a unique maximizer $x_q\in(0,1)$, characterized by $2d_q(x_q)=x_qd'_q(x_q)$. In particular $S_q(x_q)>S_q(1)$. With $h=1-q\downarrow0$,
$$
x_q=\tfrac12+\tfrac h3+O(h^2),\qquad
d_q(x_q)=\tfrac{h^2}{2}+O(h^3),\qquad
S_q(x_q)=2-\tfrac{h^2}{9}+O(h^3).
$$
At the other endpoint,
$$
\frac{1-x_q}{q}\longrightarrow e^{-1},\qquad
\frac{\log^2(1/q)}q\,\bigl(S_q(x_q)-S_q(1)\bigr)\longrightarrow 4e^{-1}
\quad(q\downarrow0).
$$

*Proof.* The output source and reference are $P\otimes\operatorname{diag}(x,1-x)$ and $Q\otimes\operatorname{diag}(qx,1-qx)$. The recomputed return is $P\otimes\operatorname{diag}(qx,1-qx)$, so the retained divergences cancel. The formulas hold for every allowed coherence $b$ since the channel sends only the two occupation weights to the kept and flag outputs. Direct differentiation gives
$$
d'_q(x)=\log\frac{1-qx}{q(1-x)}-\frac{1-q}{1-qx},\qquad
d''_q(x)=\frac{(1-q)^2}{(1-x)(1-qx)^2},\qquad d'''_q(x)>0.
$$
For $H(x)=2d_q(x)-xd'_q(x)$ we have $H(0)=0$, $H'(0)=d'_q(0)>0$, $H''=-xd'''_q<0$ and $H(1-)=-\infty$. This gives precisely one interior zero and the score derivative has the sign of $H$. On compact interior $x$ intervals the expansion is
$$
d_q(x)=\frac{h^2x}{2(1-x)}
+\frac{h^3x(1-2x)}{3(1-x)^2}
+\frac{h^4x((1-x)^3+x^3)}{4(1-x)^3}+O(h^5).
$$
It follows by the convergent power series for the two logarithms. Write $S_q=f_0+hf_1+h^2f_2+O(h^3)$. Then $f_0=8x(1-x)$, $f_1=-(16/3)x(1-2x)$, $f_2(1/2)=-1$. The implicit function theorem gives displacement $-hf'_1(1/2)/f''_0(1/2)=h/3$. Substitution gives the quadratic score coefficient $-1+8/9=-1/9$. Uniqueness ensures that the local optimizer describes the optimum over the entire allowed interval.

For $q\downarrow0$, put $L=\log(1/q)$, $y=1-x_q$, $u=1-qx_q$. For each fixed interior $x$ one has $H(x)=xL+O_x(1)>0$ eventually. Hence $x_q\to1$. The stationary equation is
$$
\log(y/u)=-\frac{x_q}{1+y}\left(L+\frac{h}{u}\right).
$$
It implies $\log y/L\to-1$ and $yL\to0$. Adding $L$ to the identity then gives $\log(y/q)\to-1$. Finally
$$
x_q^2 L-d_q(x_q)=\frac{y x_q}{1+y}\left(\frac{h}{u}-yL\right),\qquad
S_q(x_q)-S_q(1)=4h^2\frac{x_q^2L-d_q(x_q)}{L d_q(x_q)}.
$$
As $d_q(x_q)/L\to1$, these identities give the second endpoint constant. $\square$

**Theorem 186.2 (A faithful product pair with a uniform score–loss tradeoff).** Fix a nonzero real $c$. For sufficiently small $\varepsilon>0$, use the retained and environment states
$$
P=\begin{pmatrix}1/2&1/4\\1/4&1/2\end{pmatrix},
\quad Q_\varepsilon=\operatorname{diag}(\varepsilon^2,1-\varepsilon^2),
\quad r_\varepsilon=\operatorname{diag}(1-\varepsilon^3,\varepsilon^3),
\quad s_\varepsilon=\begin{pmatrix}1-\varepsilon&c\varepsilon\\c\varepsilon&\varepsilon\end{pmatrix}.
$$
Set $\rho_\varepsilon=P\otimes r_\varepsilon$, $\sigma_\varepsilon=Q_\varepsilon\otimes s_\varepsilon$. Both are faithful and their actual retained states do not commute. The original loss and return error satisfy
$$
\Delta_\varepsilon=\varepsilon+O(\varepsilon^2\log(1/\varepsilon)),\qquad
e_\varepsilon=2\sqrt{(\varepsilon-\varepsilon^3)^2+c^2\varepsilon^2}.
$$
For the filters of Theorem 186.1, the maximizing attenuation is $x_{q_{\rm eff}}/(1-\varepsilon^3)$, where $q_{\rm eff}=(1-\varepsilon)/(1-\varepsilon^3)$. Its score is $2-\varepsilon^2/9+O(\varepsilon^3)$ and its true loss is $\varepsilon^2/2+O(\varepsilon^3)$. More generally, for any environment CPTP channels, with any finite output sizes that may vary, whose recomputed scores satisfy $S_{\rm out}\ge a>0$ for a fixed $a$, the ratio $\Delta_{\rm out}/\Delta_\varepsilon$ is $O(\varepsilon)$ uniformly over those channels.

At $N\Delta_\varepsilon\to\ell\in(0,\infty)$ the original and compressed source-versus-ordinary-return binary experiments have limiting optimal Bayes risks, with prior $\pi$ on the source,
$$
R_{\rm in}^{(\pi)}\longrightarrow\min\{\pi,(1-\pi)e^{-\ell}\},\qquad
R_{\rm out}^{(\pi)}\longrightarrow\min\{\pi,1-\pi\}.
$$
The compressed limit applies to every channel in the uniform score class. The directed deficiency from compressed to original, measured in maximal per-hypothesis half trace distance, tends to $(1-e^{-\ell})/2$. The opposite directed deficiency is zero.

*Proof.* The determinant of $s_\varepsilon$ is $\varepsilon[1-(1+c^2)\varepsilon]$. The larger eigenvalue is $1-\varepsilon+O(\varepsilon^2)$ and the smaller is $\varepsilon+O(\varepsilon^2)$. The smaller eigenvector has squared overlap $O(\varepsilon^2)$ with $|0\rangle$. Hence the logarithm expectation at $|0\rangle$ is $\log(1-\varepsilon)+O(\varepsilon^2\log(1/\varepsilon))$. Using $S(r_\varepsilon)=O(\varepsilon^3\log(1/\varepsilon))$ gives the original loss. The return is $P\otimes s_\varepsilon$, and the traceless two-by-two environmental difference gives the stated norm.

Write $p_0=1-\varepsilon^3$. After filtering, the kept weights are $x p_0,x(1-\varepsilon)$. With $u=xp_0$, the score is $S_{q_{\rm eff}}(u)$ on $0<u\le p_0$. The unique unconstrained maximizer is near $1/2$ and belongs to this interval for small $\varepsilon$. As $1-q_{\rm eff}=\varepsilon+O(\varepsilon^3)$, Theorem 186.1 gives both output expansions.

For any environment channel $T$, the outputs are $P\otimes T(r_\varepsilon)$ and $Q_\varepsilon\otimes T(s_\varepsilon)$, with ordinary return $P\otimes T(s_\varepsilon)$. The true loss is $D(T(r_\varepsilon)\Vert T(s_\varepsilon))$, and contractivity gives $e_{\rm out}\le e_\varepsilon$. Therefore
$$
\frac{\Delta_{\rm out}}{\Delta_\varepsilon}
\le\frac{e_\varepsilon^2}{a\Delta_\varepsilon}=O(\varepsilon).
$$
The physical channel transports both binary hypotheses exactly in the forward direction. Since $N\Delta_{\rm out}\to0$, Pinsker and tensor additivity give vanishing compressed contrast uniformly, and the compressed Bayes risk tends to $\min\{\pi,1-\pi\}$.

Put $d_\varepsilon=\operatorname{diag}(1-\varepsilon,\varepsilon)$. The two-by-two identity $\sqrt{s}=(s+\sqrt{\det s}I)/\sqrt{1+2\sqrt{\det s}}$ gives $\|\sqrt{s_\varepsilon}-\sqrt{d_\varepsilon}\|_2=O(\varepsilon)$. Its off-diagonal perturbation is $O(\varepsilon)$, and the diagonal perturbations are $O(\varepsilon^{3/2})$ and $O(\varepsilon^2)$. Vectorized roots are unit purifications of overlap $1-O(\varepsilon^2)$. Tensoring and using the pure-state trace distance shows that replacing $s_\varepsilon^{\otimes N}$ by $d_\varepsilon^{\otimes N}$ costs $O(\sqrt{N\varepsilon^2})=o(1)$. Replacing $r_\varepsilon^{\otimes N}$ by the pure all-zero word costs at most $2N\varepsilon^3=o(1)$. Including the common retained state leaves the risks and contrasts unchanged. For the resulting classical pair the reference mass on the sole source word is $(1-\varepsilon)^N\to e^{-\ell}$, which gives the stated all-prior original risk and original trace contrast $2(1-e^{-\ell})+o(1)$.

For any decoder with maximal half-trace error $d$, the original full contrast is bounded above by the compressed full contrast plus $4d$. This proves the reverse lower bound. The constant channel returning the midpoint of the two original product hypotheses attains worst half-trace error one quarter of their full contrast, which gives the matching limit. $\square$

**Observation 186.3 (Kept Kraus labels and the weighted tail certificate).** Let $L:E\to K$ be a contraction, $F=L^*L$, and keep $LXL^*$ with a distinct flag for the rest. The isometry $v\mapsto Lv\oplus\sqrt{I-F}\,v$ identifies this with the projective channel in §184 on the dilated environment. Its square root and Jordan product are the isometric images of the original operators, so the budget of (184.2) becomes
$$
B(F)=\operatorname{Tr}\Omega_g(I-F)+\tfrac{\kappa}{2}\sqrt{\operatorname{Tr}\sigma_E(I-F)}.
$$
At fixed permitted kept rank the support projection of $F$ minimizes this bound among filters with that support, since $F\le\operatorname{supp}F$ and both weights are positive. The true score of Theorem 186.1 can nevertheless increase under attenuation on that support.

For a kept channel with multiple Kraus operators the effect alone gives insufficient information. Take input source $\tau\otimes\operatorname{diag}(3/4,1/4)$ and reference $\tau\otimes I_2/2$ with faithful $\tau$. The two kept Kraus operators $|h\rangle\langle0|,|h\rangle\langle1|$ have total effect $I$ and Jordan negative part zero. The input residual is $1/2$ with positive loss, while both output hypotheses equal $\tau\otimes|h\rangle\langle h|$. The isometric proof for a single kept Kraus operator generalizes if the multiple Kraus labels are retained coherently. Erasing that label changes the experiment even with all effect tails zero.

Theorems 186.1–186.2 concern the product-reference slice. Their score limits are at most two by Pinsker. The general above-six compression problem remains open.

## 追加锚（本行以下为增补区）

## 187. Loss-scale localization with a bounded quantum core and classical environment labels

Sections 185–186 distinguish preservation of a one-copy ordinary Petz score from preservation of collective decisions on the original loss scale. This section gives a dimension-uniform one-copy localization theorem for a product-reference classical-label model with a bounded quantum core. Section 188 shows that even this structural class admits a collective obstruction. These are ordinary finite-dimensional proofs; no Lean verification is asserted. All logarithms are natural and all trace norms are full, unhalved norms. The external antecedents used below are stated explicitly at the end of §188.

**Physical setting and source-first support.** Use retained-first tensor order. Let $R=\mathbb C^2$, let $K$ have dimension $k\ge1$, set $C=R\otimes K$ with $d=2k$, and let $A$ have orthonormal basis $(|j\rangle)_{j=1}^n$. The actual joint source and reference on $R\otimes(K\otimes A)$ are
$$
\rho=\sum_j\alpha_j\rho_j\otimes|j\rangle\langle j|,
\qquad
\sigma=\sigma_C\otimes\beta,
\qquad
\beta=\sum_j\beta_j|j\rangle\langle j|.
\tag{187.1}
$$
Here $\alpha,\beta$ are probability vectors, $\beta_j>0$, and $\rho_j,\sigma_C$ are densities with $\operatorname{supp}\rho_j\subseteq\operatorname{supp}\sigma_C$ whenever $\alpha_j>0$. A zero-reference label has zero source weight by support containment and can first be removed. Conditional states at zero source weight can be chosen to equal the average source $r$ below. The matrices $\rho_j$ may be complex and mutually noncommuting. There is no positive lower bound on any core or label eigenvalue, and no upper or lower likelihood-ratio bound.

Define the actual marginals and return by
$$
\begin{gathered}
r=\sum_j\alpha_j\rho_j,\qquad P=\operatorname{Tr}_K r,
\qquad Q=\operatorname{Tr}_K\sigma_C,\qquad B=Q^{-1/2}PQ^{-1/2},\\
Y_C=\sqrt{\sigma_C}(B\otimes I_K)\sqrt{\sigma_C},
\qquad Y=Y_C\otimes\beta.
\end{gathered}
\tag{187.2}
$$
Restrict $R$ to $\operatorname{supp}Q$ when necessary; in the genuine rank-two problem $Q>0$ on $\mathbb C^2$. All subsequent inverse powers are support inverses. Tensor functional calculus verifies that $Y$ is the ordinary Petz return computed from (187.1) and its actual retained source marginal. In particular $Y$ is a density. The true loss, residual and score are
$$
\Delta=D(\rho\Vert\sigma)-D(P\Vert Q),\qquad
e=\|\rho-Y\|_1,\qquad S=e^2/\Delta\quad(\Delta>0).
\tag{187.3}
$$

For a native supported pair and channel $\Phi$, first take its actual Stinespring isometry $V$ into $R\otimes E$ and lift both states by $V$. Hypothesis (187.1) must hold for these physical lifted states, after an environment unitary identifying $E$ with $K\otimes A$, possibly after removing unused zero-reference coordinates. It is a condition on the source as well as the reference. Stinespring's identity $V^*(B\otimes I_E)V=\Phi^*(B)$ and isometric functional calculus give $Y=VY_{\rm native}V^*$. Both relative entropies and $e$ are preserved. Conversely, (187.1) itself is a physical datum for $\operatorname{Tr}_{KA}$, with identity Stinespring isometry. Thus no unrelated reference matrix or independently chosen retained state is substituted for the original problem.

**Exact entropy budget.** Put
$$
\begin{aligned}
\Delta_C&=D(r\Vert\sigma_C)-D(P\Vert Q)\ge0,\\
\delta&=D(\alpha\Vert\beta)+\sum_j\alpha_jD(\rho_j\Vert r)\ge0.
\end{aligned}
$$
The exact decomposition is
$$
\Delta=\Delta_C+\delta.
\tag{187.4}
$$
Indeed, direct-sum logarithms first give $D(\rho\Vert\sigma)=D(\alpha\Vert\beta)+\sum_j\alpha_jD(\rho_j\Vert\sigma_C)$. Expanding the traces gives
$\sum_j\alpha_jD(\rho_j\Vert\sigma_C)=D(r\Vert\sigma_C)+\sum_j\alpha_jD(\rho_j\Vert r)$. Every positive-weight $\rho_j$ is supported on $r$, so singular $r$ causes no undefined logarithm expectation. Data processing under $\operatorname{Tr}_K$ gives $\Delta_C\ge0$. In particular $0\le\delta\le\Delta$. Also $e\le2$, so a genuine datum with $S>6+\eta$ satisfies
$$
0<\Delta<\frac4{6+\eta}<\frac23.
\tag{187.5}
$$

**Theorem 187.1 (Quantitative bounded-core localization).** Suppose (187.1) holds, $\delta\le D_*$ for a number $D_*>0$, and $0<a\le1$. There is an environment CPTP map $T:K\otimes A\to K\otimes\mathbb C^m$ such that $M=\operatorname{id}_R\otimes T$ preserves the retained partial trace for every input matrix. Write $\rho_T=M\rho$, $\sigma_T=M\sigma$, and let $Y_T$ be the recomputed ordinary return for this actual compressed pair. Its completed reference Petz decoder $\mathcal D_\sigma$ can be chosen with reference reset, and satisfies
$$
\begin{gathered}
q:=\|\rho-\mathcal D_\sigma(\rho_T)\|_1
\le\frac{7a}{8}\sqrt\delta\le a\sqrt\Delta,\\
0\le\Delta_T:=D(\rho_T\Vert\sigma_T)-D(P\Vert Q)\le\Delta,\\
Y_T=MY,\qquad \mathcal D_\sigma(Y_T)=Y.
\end{gathered}
\tag{187.6}
$$
The output environment dimension has the sufficient bound
$$
\dim(K\otimes\mathbb C^m)\le
k\left[\left\lceil\frac{1024\exp(1+16\sqrt{D_*}/a)}{a^2}\right\rceil+3\right]
\left[\left\lceil(1+256/a^2)^{(2k)^2-1}\right\rceil+1\right].
\tag{187.7}
$$
Only nonempty cells are used, so the actual dimension is also at most $kn$. For $\delta=0$ one may erase $A$ entirely, obtaining dimension $k$, $q=0$, and $\Delta_T=\Delta$. All bounds are independent of $n$, the core and label spectra, and the positive loss scale. They assert neither optimal rates nor computational efficiency.

*Proof: scalar likelihood partition.* First assume $0<\delta\le D_*$. Set
$$
\ell_j=\alpha_j/\beta_j,\quad h(\ell)=\ell\log\ell-\ell+1,\quad h(0)=1,
$$
$$
H=\exp(1+16\sqrt{D_*}/a),\qquad U=32H/a,\qquad v=a/16.
\tag{187.8}
$$
Then $\mathbb E_\beta\ell=1$ and $\mathbb E_\beta h(\ell)=D(\alpha\Vert\beta)\le\delta$. Since $h''(\ell)=1/\ell$ and $h(1)=h'(1)=0$,
$$
(\ell-1)^2\le2Hh(\ell)\quad(0\le\ell\le H),
\qquad
\ell-1\le\frac{h(\ell)}{\log H-1}\quad(\ell>H).
\tag{187.9}
$$
For the first inequality integrate $h''\ge1/H$ between $1$ and $\ell$, extending to zero by continuity. For the second, subtract the proposed right-side denominator times $\ell-1$ from $h(\ell)$:
$h(\ell)-(\log H-1)(\ell-1)=\ell\log(\ell/H)+\log H\ge0$.

On labels satisfying $\ell_j\le H$ and $|\ell_j-1|\le U\sqrt\delta$, partition by
$\lfloor(\ell_j-1)/(v\sqrt\delta)\rfloor$. Represent a cell by the corresponding left endpoint of the likelihood interval, clipped at zero. The error within such a cell is at most $v\sqrt\delta$. Put every other label into one tail cell, represented by likelihood $1$. The normalized central interval has length $2U$, so at most $\lceil2U/v\rceil+2$ integer cells meet it; including the tail gives
$$
N_\ell=\lceil1024H/a^2\rceil+3.
$$
Write $c_j$ for the scalar representative assigned to label $j$. The two tail sets, $\ell\le H$ outside the central interval and $\ell>H$, are disjoint. Enlarging their nonnegative integrals and using (187.9) gives
$$
\begin{aligned}
\mathbb E_\beta|\ell-c|
&\le v\sqrt\delta+
\frac{\mathbb E_\beta[(\ell-1)^2\mathbf1_{\ell\le H}]}{U\sqrt\delta}
+\frac{\delta}{\log H-1}\\
&\le\left(\frac a{16}+\frac a{16}+\frac a{16}\right)\sqrt\delta
=\frac{3a}{16}\sqrt\delta.
\end{aligned}
\tag{187.10}
$$
The last term uses $\sqrt\delta\le\sqrt{D_*}$. The cutoff $H$ is part of the proof, not a likelihood hypothesis. The representatives need not form a probability vector; the physical decoder below uses cell means instead.

*Proof: partition of conditional matrices.* Quantum Pinsker with the present conventions gives
$$
\sum_j\alpha_j\|\rho_j-r\|_1^2
\le2\sum_j\alpha_jD(\rho_j\Vert r)\le2\delta.
\tag{187.11}
$$
Put $W=16/a$. Among the actual conditional densities with $\|\rho_j-r\|_1\le W\sqrt\delta$, choose a maximal subset separated by more than $\varepsilon=a\sqrt\delta/8$ and assign each such label to a nearest selected density, with a fixed tie rule. Maximality bounds the assignment error by $\varepsilon$. The real affine space of trace-one Hermitian $d\times d$ matrices has dimension $d^2-1$. Trace-norm balls of radius $\varepsilon/2$ around the selected points are disjoint and lie in the ball about $r$ of radius $W\sqrt\delta+\varepsilon/2$. Comparing volumes in the entire trace-zero real vector space bounds the number of selected points by
$$
\left(1+\frac{2W\sqrt\delta}{\varepsilon}\right)^{d^2-1}
=(1+256/a^2)^{d^2-1}.
\tag{187.12}
$$
The small balls need not consist of densities; their centers do. No spectral floor is needed. Put remaining labels into one additional cell represented by $r$. Their weighted distance from $r$ is at most
$2\delta/(W\sqrt\delta)=a\sqrt\delta/8$ by (187.11). Thus, writing $\theta_j$ for the state representative,
$$
\sum_j\alpha_j\|\rho_j-\theta_j\|_1\le\frac a4\sqrt\delta,
\qquad
N_s=\left\lceil(1+256/a^2)^{d^2-1}\right\rceil+1
\tag{187.13}
$$
bounds the state-cell count. This groups classical labels according to their known conditional matrices; it does not measure a quantum-core observable or require simultaneous diagonalization.

*Proof: the actual channel and decoder.* Take the common refinement of these two partitions. Index its nonempty cells by $b=1,\ldots,m$, with $m\le N_\ell N_s$, and write $g(j)$ for the cell of $j$. Use the environment Kraus operators
$$
L_j=I_K\otimes|g(j)\rangle\langle j|.
\tag{187.14}
$$
They satisfy $\sum_jL_j^*L_j=I_{KA}$, so they define a CPTP map on all inputs, including those entangled with $R$. Consequently $\operatorname{Tr}_{K\mathbb C^m}M=\operatorname{Tr}_{KA}$ on every matrix, rather than merely on the selected pair. Removed zero-reference labels can be sent to an existing cell to extend this map to the original carrier. Put
$$
\beta_b=\sum_{g(j)=b}\beta_j>0,\qquad
\alpha_b=\sum_{g(j)=b}\alpha_j,\qquad
X_b=\sum_{g(j)=b}\alpha_j\rho_j.
$$
The actual outputs are
$$
\rho_T=\sum_bX_b\otimes|b\rangle\langle b|,
\qquad
\sigma_T=\sigma_C\otimes\sum_b\beta_b|b\rangle\langle b|.
\tag{187.15}
$$
Let $s_T=\operatorname{supp}\sigma_T$. The completed reference Petz map is
$$
\mathcal D_\sigma(Z)=\sqrt\sigma\,M^*(\sigma_T^{-1/2}Z\sigma_T^{-1/2})\sqrt\sigma
+\operatorname{Tr}[(I-s_T)Z]\,\sigma.
\tag{187.16}
$$
Its supported reverse Kraus operators are $\sqrt\sigma(I_R\otimes L_j^*)\sigma_T^{-1/2}$. The first term in (187.16) has trace $\operatorname{Tr}(s_TZ)$, and the reset is CP with complementary trace. Thus this is a genuine CPTP decoder and $\mathcal D_\sigma(\sigma_T)=\sigma$.

On $\rho_T$ its exact $j$-block is
$$
(\mathcal D_\sigma\rho_T)_j=\frac{\beta_j}{\beta_{g(j)}}X_{g(j)}.
\tag{187.17}
$$
Indeed the core factors $\sqrt{\sigma_C}\sigma_C^{-1/2}$ reduce to the support projection on both sides of $X_b$, and support containment removes those projections. The reset vanishes. This derives the decoder from the actual compression, rather than choosing a different simulator. The product reference also gives $Y_T=MY=Y_C\otimes\operatorname{diag}(\beta_b)$ and $\mathcal D_\sigma(Y_T)=Y$ directly. Reverse benchmark transport is consistent with the general composition identity of first-volume Theorem 10.1; the additional forward identity $Y_T=MY$ is verified here for this structural class and is not presumed for the nonreducing cuts of §§185–186.

*Proof: quantitative residual and exact compressed loss.* For $\alpha_b>0$ put $\rho_b=X_b/\alpha_b$ and $\bar\ell_b=\alpha_b/\beta_b$. Zero-$\alpha_b$ cells have zero source and decoded blocks. In each refined cell the scalar representative $c_b$ and matrix representative $\theta_b$ are inherited from the original partitions. Insert $\alpha_j\theta_b$ and $\beta_j\bar\ell_b\theta_b$ between the two blocks in (187.17). Convexity and $\sum_{j\in b}\beta_j\bar\ell_b=\alpha_b$ give
$$
q\le\sum_j\beta_j|\ell_j-\bar\ell_{g(j)}|
+2\sum_j\alpha_j\|\rho_j-\theta_{g(j)}\|_1.
$$
As $\bar\ell_b$ is the $\beta$-weighted cell mean,
$$
\sum_{j\in b}\beta_j|\ell_j-\bar\ell_b|
\le2\sum_{j\in b}\beta_j|\ell_j-c_b|.
$$
Refinement does not change either representative assigned to a label. Equations (187.10) and (187.13) therefore imply
$$
q\le\left(\frac{3a}{8}+\frac a2\right)\sqrt\delta
=\frac{7a}{8}\sqrt\delta\le a\sqrt\Delta.
\tag{187.18}
$$
The retained pair remains $P,Q$. Data processing first under $M$ and then under the compressed retained partial trace yields $0\le\Delta_T\le\Delta$. More explicitly,
$$
\begin{gathered}
\delta_T=D((\alpha_b)_b\Vert(\beta_b)_b)+\sum_b\alpha_bD(\rho_b\Vert r),\\
\Delta_T=\Delta_C+\delta_T,\qquad
0\le\delta_T\le\delta,\qquad
\Delta-\Delta_T=\delta-\delta_T.
\end{gathered}
\tag{187.19}
$$
These are exact Umegaki losses; no tangent quotient or marginal surrogate is used. The cell counts prove (187.7). If $\delta=0$, both nonnegative label-budget terms vanish, so $\alpha=\beta$ and $\rho_j=r$ at positive weight. Erasing $A$ and decoding it to $\beta$ is exact and leaves $\Delta_C=\Delta$. This treats the endpoint without division by $\sqrt\delta$. $\square$

**Corollary 187.2 (Conditional strict-excess transfer).** Fix $\eta>0$, define
$$
\gamma_\eta=\sqrt{6+\eta}-\sqrt{6+\eta/2},
\qquad 0<a<\min\{1,\gamma_\eta\}.
$$
Every genuine datum (187.1) with $\Delta>0$ and $e^2/\Delta>6+\eta$ has an actual environment compression satisfying
$$
q\le a\sqrt\Delta,\qquad 0<\Delta_T\le\Delta,
\qquad \frac{\|\rho_T-Y_T\|_1^2}{\Delta_T}>6+\eta/2,
\tag{187.20}
$$
with the dimension bound (187.7) using the universal cap $D_*=2/3$. No such strict datum is asserted to exist.

*Proof.* Equation (187.5) justifies the cap. Contractivity of the actual decoder and reverse benchmark transport give, with $e_T=\|\rho_T-Y_T\|_1$,
$$
e_T\ge e-q>
(\sqrt{6+\eta}-a)\sqrt\Delta>
\sqrt{6+\eta/2}\sqrt\Delta>0.
$$
If $\Delta_T=0$, Petz's supported equality theorem for the compressed retained partial trace would give $\rho_T=Y_T$, a contradiction. Hence $\Delta_T>0$, and division using $\Delta_T\le\Delta$ proves (187.20). The retained reference still has rank two and all support containments remain valid. For a native input, one may follow (187.16) by the CPTP map
$Z\mapsto V^*ZV+\operatorname{Tr}[(I-VV^*)Z]\sigma_{\rm native}$. The image of (187.16) is supported on the lifted reference and hence on $\operatorname{ran}V$, so this return to the native carrier does not increase $q$. No additional retained copy is introduced. $\square$

**Proposition 187.3 (Relative-coherence extension).** Keep $\sigma=\sigma_C\otimes\beta$, but allow a general source $\rho$ supported on $\sigma$, including coherences between labels. Let $\mathcal P_A$ be label pinching, set $\rho^{\rm d}=\mathcal P_A\rho$, and compute $\delta^{\rm d}$ from its conditional blocks as in (187.4). Then $r=\operatorname{Tr}_A\rho$ and the retained pair are unchanged, and
$$
c=D(\rho\Vert\rho^{\rm d})=S(\rho^{\rm d})-S(\rho),
\qquad \Delta=\Delta_C+\delta^{\rm d}+c.
\tag{187.21}
$$
For any $0<b\le1$ and cap $\delta^{\rm d}\le D_*$, Theorem 187.1 applied to $\rho^{\rm d}$ gives an actual compression with
$$
\|\rho-\mathcal D_\sigma(M\rho)\|_1
\le\sqrt{2c}+b\sqrt{\delta^{\rm d}}.
\tag{187.22}
$$
In particular, if $0<a\le1$ and $c\le a^2\Delta/8$, choosing $b=a/2$ gives $q\le a\sqrt\Delta$. The dimension is bounded by (187.7) with $a$ replaced by $a/2$. A cap on the original $\Delta$ is also a cap on $\delta^{\rm d}$; hence for the strict-score class one again takes $D_*=2/3$. Under $0<a<\min\{1,\gamma_\eta\}$ the same strict transfer (187.20) follows.

*Proof.* Positivity ensures $\operatorname{supp}\rho\subseteq\operatorname{supp}\rho^{\rm d}$, for example by the finite pinching inequality $\rho\le n\rho^{\rm d}$. Pinching fixes $\sigma$; expectations of both block-diagonal logarithms can be evaluated in $\rho^{\rm d}$, proving the entropy identities, including singular supports. The Kraus channel (187.14) already removes label coherences, so $M\rho=M\rho^{\rm d}$ and its reference decoder is still (187.16). The triangle inequality, Pinsker for $\rho,\rho^{\rm d}$, and Theorem 187.1 give (187.22), even with $7b/8$ in place of $b$. Now $\sqrt{2c}\le(a/2)\sqrt\Delta$ and $(a/2)\sqrt{\delta^{\rm d}}\le(a/2)\sqrt\Delta$. The return and retained pair are unchanged, so the proof of Corollary 187.2 applies. $\square$

**Scope.** The localized escape consists of arbitrarily many classical labels, arbitrary classical likelihood extremes, and arbitrary noncommuting conditional matrices on a bounded quantum core. Joint ranks can grow and retained spectra can collapse. Splitting each label into many identical sublabels can drive the mass of every fixed-rank head to zero while leaving this construction unchanged. Thus this theorem does not require a low-rank head or the spectral-tail hypotheses of §183. It uses no nonreducing reference-root comparison of the type obstructed in §§185–186.

The missing general bridge is a bounded-core product-reference classical-label representation for arbitrary physical lifted pairs, or a quantitative replacement such as (187.21) with a relative coherence bound. Neither retained rank two, strict score, nor a finite adaptive resolvent certificate supplies that bridge here. Small absolute coherence does not imply the required condition as $\Delta\downarrow0$. The unrestricted above-six compression problem, existence of a strict seed, and $C(2)=6$ remain open. The estimate $q\le a\sqrt\Delta$ is a one-copy conclusion; it makes no assertion of vanishing collective reverse error when $N\Delta$ stays positive and bounded.

## 188. Bounded quantum outputs and loss of collective testing at the true loss scale

The family below lies in the product-reference bounded-core class of §187. Its one-copy completed-Petz residual can be $o(\sqrt\Delta)$, yet every bounded-dimensional quantum environment output erases all binary testing advantage on the original scale $N\Delta\to\ell\in(0,\infty)$. The quantum-output estimate permits noncommuting encoded states and singular output references. It bounds a single-copy encoder applied to each copy; collective reverse channels are unrestricted.

**Physical multiscale family.** For an integer $m\ge2$, put
$$
a_i=m^{-2i}\quad(1\le i\le m),\qquad
b_m=\frac{a_m^2}{2m}.
$$
On $2m+1$ classical labels $(i,+),(i,-),0$, define
$$
\beta_{i,+}=\beta_{i,-}=\frac{b_m}{2a_i^2},\qquad
\beta_0=1-\sum_{i=1}^m\frac{b_m}{a_i^2},
$$
$$
x_{i,+}=a_i,\qquad x_{i,-}=-a_i,\qquad x_0=0,
\qquad \alpha_j=\beta_j(1+x_j).
\tag{188.1}
$$
Each term in the sum subtracted from $\beta_0$ is at most $1/(2m)$, so $\beta_0\ge1/2$. All $\alpha_j,\beta_j$ are positive, $\sum_j\beta_jx_j=0$, and
$$
v_m:=\sum_j\beta_jx_j^2=mb_m,\qquad
\max_j|x_j|=m^{-2}.
\tag{188.2}
$$
Each paired level contributes exactly $b_m$ to the variance.

Fix a faithful qubit density $P$ and take the actual source and reference
$$
\rho_m=P\otimes\operatorname{diag}(\alpha),\qquad
\sigma_m=P\otimes\operatorname{diag}(\beta)
\tag{188.3}
$$
for the retained partial trace. Both are faithful with the same genuine rank-two retained marginal $P$. Their ordinary return is exactly $Y_m=\sigma_m$, and their true loss is $\Delta_m=D(\alpha\Vert\beta)$. This is (187.1) with $k=1$, $\sigma_C=P$, and every conditional source equal to $P$.

Uniform Taylor expansion of $(1+x)\log(1+x)$ on $|x|\le1/2$, together with $\sum\beta_jx_j=0$ and $\sum\beta_j|x_j|^3\le m^{-2}v_m$, gives
$$
\Delta_m=\frac{v_m}{2}+O(v_m/m^2)>0.
\tag{188.4}
$$
The full residual is
$$
e_m=\sum_j\beta_j|x_j|=\sum_{i=1}^m\frac{b_m}{a_i}
\le\frac{b_m}{a_m(1-m^{-2})},
\qquad
\frac{e_m}{\sqrt{v_m}}\le\frac1{\sqrt2\,m(1-m^{-2})}\longrightarrow0.
\tag{188.5}
$$
Thus $e_m=o(\sqrt{\Delta_m})$ and $e_m^2/\Delta_m\to0$. Erasing the whole environment and resetting it to $\operatorname{diag}(\beta)$ is already the actual completed reference Petz decoder, with this error. The family supplies no above-six seed.

**Theorem 188.1 (Arbitrary quantum-output collective obstruction).** Let $N_m$ be any positive integer sequence with $N_m\Delta_m\to\ell\in(0,\infty)$. For each $m$, let $T_m$ be any CPTP environment encoder into dimension at most $h_m$, common to the two hypotheses and applied separately and identically to all $N_m$ copies. The encoder may depend on $m$ and $N_m$. If $h_m=o(m)$, then the full trace contrast of the compressed product hypotheses tends to zero, uniformly over these encoders with their prescribed dimension bounds. Their optimal equal-prior collective Bayes error tends to $1/2$, whereas the native error tends to
$$
\Phi\bigl(-\sqrt{\ell/2}\bigr),
\tag{188.6}
$$
where $\Phi$ is the standard normal distribution function. In particular this holds for every fixed output dimension.

Define directed half-trace deficiency for finite labeled experiments by
$$
\delta_{1/2}(U\to V)=
\inf_{\Gamma\ {\rm CPTP}}\max_\theta
\frac12\|\Gamma(U_\theta)-V_\theta\|_1,
\tag{188.7}
$$
where one common channel serves every label. Writing $O_m$ for the native $N_m$-copy binary experiment $(\rho_m,\sigma_m)$ and $C_m$ for its compressed experiment, one has
$$
\delta_{1/2}(O_m\to C_m)=0,\qquad
\lim_m\delta_{1/2}(C_m\to O_m)
=\frac12-\Phi\bigl(-\sqrt{\ell/2}\bigr)>0.
\tag{188.8}
$$
The infimum in the reverse direction includes arbitrary collective quantum decoders, not only Petz decoders. This is the half-trace convention used in Theorem 186.2; it differs by a factor of two from the full-trace deficiency of Theorem 185.2.

*Proof: finite-dimensional quantum estimate.* Suppress $m$ in $T_m$ and put $h=h_m$. The encoded label densities and actual mixtures are
$$
\tau_j=T(|j\rangle\langle j|),\qquad
B=\sum_j\beta_j\tau_j,\qquad A=\sum_j\alpha_j\tau_j.
$$
The compressed source and reference are $P\otimes A,P\otimes B$, and their recomputed ordinary return is $P\otimes B$. Every $\tau_j$ is supported on $\operatorname{supp}B$ because $\beta_j>0$. Let $r_B=\operatorname{rank}B\le h$. On this support define
$$
\mathsf K_{ij}=\beta_j\operatorname{Tr}(\tau_iB^{-1/2}\tau_jB^{-1/2}),
\qquad
\mathsf S_{ij}=\sqrt{\beta_i\beta_j}\operatorname{Tr}(\tau_iB^{-1/2}\tau_jB^{-1/2}).
\tag{188.9}
$$
The entries of $\mathsf K$ are nonnegative, its row sums are one, and trace cyclicity gives detailed balance $\beta_i\mathsf K_{ij}=\beta_j\mathsf K_{ji}$. The real symmetric matrix $\mathsf S$ is similar to $\mathsf K$ via $\operatorname{diag}(\sqrt\beta)$ and is the Hilbert–Schmidt Gram matrix of the Hermitian vectors $\sqrt{\beta_j}B^{-1/4}\tau_jB^{-1/4}$. It is positive semidefinite of rank at most $r_B^2$. The stochastic row bound puts every eigenvalue of $\mathsf K$ in the closed unit disk; hence $0\le\mathsf S\le I$.

The trace estimate is sharper than the rank estimate. Since $0\le\tau_j\le I$ and $B^{-1/2}\tau_jB^{-1/2}\ge0$,
$$
\begin{aligned}
\operatorname{Tr}\mathsf S
&=\sum_j\beta_j\operatorname{Tr}(\tau_jB^{-1/2}\tau_jB^{-1/2})\\
&\le\sum_j\beta_j\operatorname{Tr}(B^{-1}\tau_j)
=r_B\le h.
\end{aligned}
\tag{188.10}
$$
The unit vector $w=(\sqrt{\beta_j})_j$ satisfies $\mathsf Sw=w$. Thus $\mathsf Q=\mathsf S-ww^{\mathsf t}\ge0$ and $\operatorname{Tr}\mathsf Q\le h-1$.

Put $y_j=\sqrt{\beta_j}x_j$ and
$$
Z=B^{-1/4}(A-B)B^{-1/4},\qquad
\chi=\operatorname{Tr}Z^2=y^{\mathsf t}\mathsf S y\ge0.
$$
For a paired level $i$, let $y^{(i)}$ be the restriction of $y$ to its two labels. Its squared Euclidean norm is $b_m$, and it is orthogonal to the restriction of $w$ because the paired reference weights are equal. Its same-level quadratic contribution therefore satisfies
$$
(y^{(i)})^{\mathsf t}\mathsf S_{ii}y^{(i)}
=(y^{(i)})^{\mathsf t}\mathsf Q_{ii}y^{(i)}
\le b_m\operatorname{Tr}\mathsf Q_{ii}.
$$
Summing these terms bounds them by $b_m(h-1)$. For different levels, if label $q$ is later than label $p$, then $|x_q|\le|x_p|/m^2$. Since
$y_p\mathsf S_{pq}y_q=\beta_p x_p\mathsf K_{pq}x_q$, the absolute contribution from all ordered pairs directed to later levels is at most
$$
\frac1{m^2}\sum_{p\ne0}\beta_px_p^2
\sum_{q\text{ later than }p}\mathsf K_{pq}
\le\frac{v_m}{m^2}.
$$
Detailed balance gives the same bound for the reversed ordered pairs; label zero contributes nothing. Consequently the finite estimate is
$$
0\le\chi\le v_m\left(\frac{h-1}{m}+\frac2{m^2}\right).
\tag{188.11}
$$
This applies to arbitrary noncommuting $\tau_j$ and uses no lower eigenvalue bound for $B$. The same proof remains valid if $b_m$ in (188.1) is replaced by any $0<b\le a_m^2/(2m)$, with $v=mb$.

*Proof: tensor contrast.* For any positive integer $N$, let $B_N=B^{\otimes N}$. Schatten Hölder on its support gives
$$
\begin{aligned}
\|A^{\otimes N}-B^{\otimes N}\|_1
&\le\|B_N^{1/4}\|_4^2
\|B_N^{-1/4}(A^{\otimes N}-B^{\otimes N})B_N^{-1/4}\|_2\\
&=\sqrt{(1+\chi)^N-1}.
\end{aligned}
\tag{188.12}
$$
Here $\|B_N^{1/4}\|_4=1$. To verify the equality, set $C=B^{-1/4}AB^{-1/4}=B^{1/2}+Z$. Then
$\operatorname{Tr}(ZB^{1/2})=\operatorname{Tr}(A-B)=0$,
$\|C\|_2^2=1+\chi$, and $\langle C,B^{1/2}\rangle_{\rm HS}=1$. Expanding the squared norm of $C^{\otimes N}-(B^{1/2})^{\otimes N}$ gives $(1+\chi)^N-1$ exactly. Tensoring the common retained state $P^{\otimes N}$ changes neither contrast nor optimal binary risk.

By (188.4), $N_mv_m\to2\ell$. Thus (188.11) implies $N_m\chi\to0$ uniformly when $h_m=o(m)$, and (188.12) tends to zero. Helstrom's equal-prior formula $R^*=1/2-\|U_0-U_1\|_1/4$ gives the compressed risk limit.

*Proof: native Gaussian decision limit.* Under the native reference labels, the single-copy log likelihood is $L=\log(1+x_j)$. Its mean and variance satisfy
$$
\begin{array}{ll}
\mathbb E_\beta L=-v_m/2+O(v_m/m^2),
&\operatorname{Var}_\beta L=v_m(1+O(m^{-2})),\\
\mathbb E_\alpha L=\Delta_m=v_m/2+O(v_m/m^2),
&\operatorname{Var}_\alpha L=v_m(1+O(m^{-2})).
\end{array}
\tag{188.13}
$$
For the variances, $L^2=x^2+O(|x|^3)$ uniformly, and weighting by $1+x$ changes this second moment by at most $O(v_m/m^2)$. The squared means are $O(v_m^2)$, absorbed in the displayed relative errors since $v_m\le a_m^2/2$. The centered increments are uniformly $O(m^{-2})$. Their $N_m$-fold variance tends to $2\ell>0$, so the triangular-array Lindeberg condition holds. Under $\beta^{\otimes N_m}$ and $\alpha^{\otimes N_m}$ the summed log likelihood therefore converges respectively to
$$
\mathcal N(-\ell,2\ell),\qquad \mathcal N(\ell,2\ell).
\tag{188.14}
$$
The exact equal-prior likelihood test uses threshold zero. Both limiting distributions have no atom there, so both conditional errors and their average tend to (188.6). The common qubit factor conveys no additional information.

*Proof of the exact deficiency limit.* A binary effect changes its outcome probability by at most half the full trace norm of the state difference. Therefore a reverse decoder with maximal per-hypothesis half-trace error $d$ would, followed by the native optimal test, yield a test on $C_m$ with average error at most $R^*(O_m)+d$. Hence $d\ge R^*(C_m)-R^*(O_m)$. Conversely the constant reverse channel returning the midpoint of the native hypotheses has maximal half-trace error $1/2-R^*(O_m)$ by the equal-prior Helstrom formula. These bounds converge to the same value. The forward channel is exactly $(\operatorname{id}_R\otimes T_m)^{\otimes N_m}$, so its deficiency is zero. $\square$

Equation (188.12) also quantifies the output dimension requirement: a sequence of such encoders with testing advantage bounded below by a fixed positive constant must have $h_m=\Omega(m)$ on that sequence. Indeed (188.11), (188.12), and $N_mv_m\to2\ell$ force a positive lower bound on $h_m/m$. Keeping the original $2m+1$ classical labels attains the native advantage with dimension of order $m$. The statement concerns one environment CPTP encoder applied to each copy. It makes no assertion about a direct collective encoder acting on the entire $N_m$-copy input.

**Corollary 188.2 (Conditional common three-state obstruction with strict scores).** Assume there exists a sequence of physical supported native Stinespring pairs $(\rho_n,\sigma_n)$ on $R\otimes E_n$, with $\dim R=2$, genuine rank-two retained reference, and
$$
0<\Delta_n\longrightarrow0,\qquad
e_n^2/\Delta_n\ge6+\eta_0
\quad\text{for a fixed }\eta_0>0.
\tag{188.15}
$$
The return and loss here are the actual ordinary return and true loss for these pairs. Fix any $0<\eta<\eta_0$ and then choose $\tau>0$ such that
$$
\frac{6+\eta_0}{1+2\tau}>6+\eta.
\tag{188.16}
$$
For all sufficiently large $n$, choose the largest integer $m=m_n\ge2$ with
$$
m^{-4m}\ge4\tau\Delta_n,
\qquad a_i=m^{-2i},\qquad b=2\tau\Delta_n/m.
\tag{188.17}
$$
Use (188.1) with this $b$ to form label distributions $\alpha,\beta$. On $R\otimes(E_n\otimes A_n)$ consider the common three-state experiment
$$
\Sigma_n=\sigma_n\otimes\operatorname{diag}(\beta),\qquad
H_{0,n}=\rho_n\otimes\operatorname{diag}(\beta),\qquad
H_{1,n}=\rho_n\otimes\operatorname{diag}(\alpha).
\tag{188.18}
$$
Both source states, against the same reference $\Sigma_n$ and under the same retained partial trace, have genuine ordinary Petz scores strictly greater than $6+\eta$ eventually.

Let $N_n$ be any positive integer sequence with $N_n\Delta_n\to\ell\in(0,\infty)$. For every sequence of single environment CPTP channels $T_n:E_n\otimes A_n\to F_n$, common to all three states and applied to each copy, with $k_n=\dim F_n=o(m_n)$, the compressed $H_{0,n},H_{1,n}$ product hypotheses have contrast tending to zero. The native pair has optimal equal-prior risk tending to $\Phi(-\sqrt{\tau\ell/2})$. Consequently, if $O_n^{(3)}$ is the native three-state product experiment and $C_n^{(3)}$ its actual compression, then
$$
\delta_{1/2}(O_n^{(3)}\to C_n^{(3)})=0,
\qquad
\liminf_n\delta_{1/2}(C_n^{(3)}\to O_n^{(3)})
\ge\frac12-\Phi(-\sqrt{\tau\ell/2})>0.
\tag{188.19}
$$
The reverse decoder is one common CPTP map for all three labels and may act collectively on all copies.

*Proof.* The function $m^{-4m}$ strictly decreases to zero for integers $m\ge2$. Since $\Delta_n\to0$, the largest integer in (188.17) exists eventually and $m_n\to\infty$. Its defining inequality gives $b\le a_m^2/(2m)$, ensuring positive reference weights. Now $v_n=mb=2\tau\Delta_n$, and the same uniform Taylor estimate gives the label loss
$$
\delta_n=D(\alpha\Vert\beta)
=\tau\Delta_n(1+O(m_n^{-2})).
\tag{188.20}
$$
All three states are physically supported under the same partial trace. Both sources have retained marginal $\operatorname{Tr}_{E_n}\rho_n$, and their common ordinary return is $Y_n\otimes\operatorname{diag}(\beta)$, where $Y_n$ is the old actual return. The losses against $\Sigma_n$ are exactly $\Delta_n$ and $\Delta_n+\delta_n$. The first source residual is $e_n$; tracing the label out of the second residual proves it is at least $e_n$. Eventually $\delta_n\le2\tau\Delta_n$, so (188.15)–(188.16) give a score at least $6+\eta_0>6+\eta$ for $H_{0,n}$ and a score at least $(6+\eta_0)/(1+2\tau)>6+\eta$ for $H_{1,n}$.

For a common $T_n$, define quantum label densities
$$
\tau_j=(\operatorname{id}_R\otimes T_n)
(\rho_n\otimes|j\rangle\langle j|).
$$
They live on $R\otimes F_n$ of dimension $2k_n$. The compressed $H_{0,n},H_{1,n}$ are precisely $B=\sum\beta_j\tau_j$ and $A=\sum\alpha_j\tau_j$. Apply (188.11) with $h=2k_n$ and $v=v_n$; since $N_nv_n\to2\tau\ell$ and $k_n=o(m_n)$, (188.12) proves vanishing compressed contrast uniformly. The native pair has a common factor $\rho_n^{\otimes N_n}$ under its two hypotheses, so discarding or preparing that factor gives exact statistical equivalence to the label pair. Equations (188.13)–(188.14) now hold with $\ell$ replaced by $\tau\ell$, proving its risk limit. Restricting any common three-state reverse decoder to these two labels and applying the testing argument in Theorem 188.1 gives (188.19). The actual forward compression has zero deficiency. $\square$

This corollary is conditional on the entire small-loss strict-score sequence (188.15), rather than on a single strict finite datum. It does not establish existence of that sequence or of any above-six seed. Its conclusion is an obstruction to one common reverse decoder for $\{\Sigma_n,H_{0,n},H_{1,n}\}$. It does not settle individual two-state compression for either $\{\Sigma_n,H_{0,n}\}$ or $\{\Sigma_n,H_{1,n}\}$. The core $E_n$ in this conditional construction need not be bounded, so (187.7) cannot be applied with a uniform core parameter merely from the corollary's assumptions. Neither result resolves $C(2)=6$ or the unrestricted above-six compression problem.

**Corollary 188.3 (Fisher information of the same encoded path).** Consider the label path $\alpha_j(t)=\beta_j(1+t x_j)$ about $t=0$ in Theorem 188.1. The native Fisher information is $v_m$ because the score on label $j$ is $x_j$. The actual quantum output path is $B+tH$ with $H=A-B$. On the support of $B$ let $(b_u)_u$ denote its positive eigenvalues. The symmetric logarithmic derivative has entries $2H_{uv}/(b_u+b_v)$, by its defining equation $H=(BL+LB)/2$. Its Fisher information satisfies
$$
J_{\rm SLD}=\sum_{u,v}\frac{2|H_{uv}|^2}{b_u+b_v}
\le\sum_{u,v}\frac{|H_{uv}|^2}{\sqrt{b_u b_v}}
=\operatorname{Tr}\!\left[(B^{-1/4} H B^{-1/4})^2\right]=\chi .
\tag{188.21}
$$
The inequality is arithmetic–geometric mean. Thus the same finite-dimensional estimate (188.11) sends the retained Fisher fraction to zero whenever $h_m=o(m)$.

**External antecedents used in §§187–188.** The following standard results are the external inputs; the scalar partition, conditional-matrix covering constants, multiscale family, Gram trace estimate and their combinations above are proved explicitly here.

1. Stinespring's dilation theorem: a finite CPTP map has an isometry $V$ with $\Phi(X)=\operatorname{Tr}_E(VXV^*)$. See W. F. Stinespring, *Positive Functions on C*-Algebras*, Proceedings of the American Mathematical Society 6 (1955), 211–216. Its use in §187 is the source-first lift and exact transfer of the actual return, not a representation theorem for (187.1).
2. Umegaki relative-entropy data processing under CPTP maps, and the supported equality characterization by the ordinary reference Petz map. See G. Lindblad, *Completely positive maps and entropy inequalities*, Communications in Mathematical Physics 40 (1975), 147–151; D. Petz, *Sufficient subalgebras and the relative entropy of states of a von Neumann algebra*, Communications in Mathematical Physics 105 (1986), 123–131. Data processing supplies nonnegativity and true-loss contraction; equality supplies only the zero-loss implication used in Corollary 187.2. No quantitative recovery remainder theorem is assumed.
3. Classical Pinsker and its quantum consequence, with natural logs and full trace norm: $\|u-v\|_1^2\le2D(u\Vert v)$. The quantum form follows by measuring the positive spectral projection of $u-v$, applying data processing, and using binary classical Pinsker. It is used in (187.11) and (187.22), including supported singular states.
4. Finite-dimensional normed-space volume comparison, giving a packing bound $(1+2R/\varepsilon)^q$ for $\varepsilon$-separated points in a radius-$R$ ball of real dimension $q$; Schatten Hölder $\|AXB\|_1\le\|A\|_4\|X\|_2\|B\|_4$. These elementary matrix and finite-dimensional analysis tools are used in (187.12) and (188.12); see, for the matrix inequalities, R. Bhatia, *Matrix Analysis*, Springer (1997). No asymptotic dimension-reduction theorem is invoked.
5. The binary Helstrom rule $R^*=1/2-\|u-v\|_1/4$ for equal priors, and the effect bound $|\operatorname{Tr}E(u-v)|\le\|u-v\|_1/2$ for $0\le E\le I$. See C. W. Helstrom, *Detection theory and quantum mechanics*, Information and Control 10 (1967), 254–291. These are used for optimal collective binary decisions and the deficiency lower bounds.
6. The Lindeberg central limit theorem for independent triangular arrays: when the summed variances converge to a positive finite limit and Lindeberg's condition holds, the centered sums converge to the corresponding normal law. See W. Feller, *An Introduction to Probability Theory and Its Applications*, Volume II, second edition, Wiley (1971). The means, variances and vanishing-increment hypothesis required for its uses are verified in (188.13) and in the proof of Corollary 188.2.

These citations identify the antecedents actually used; no exhaustive literature search or literature-originality claim is made. The direct-sum entropy identities, support cancellations, completed-decoder formula and product norm identity have been derived above, so none relies on a numerical strict-excess fixture or an unproved recoverability hypothesis.

## 追加锚（本行以下为增补区）

## 189. Sharp output dimension for multiscale Fisher information and an attained testing rate

Use the exact physical family (188.1)–(188.3), with $m\ge2$, $b=b_m$, $v_m=mb$, and label path $\alpha_j(t)=\beta_j(1+t x_j)$. Its native Fisher information at zero is $v_m$. An environment CPTP encoder is held fixed along the path. The common retained qubit factor $P$ changes neither Fisher information nor binary testing risk; output dimension below refers only to the environment. The zero-label weight satisfies the exact identity
$$
1-\beta_0=\frac1{2m}\sum_{r=0}^{m-1}m^{-4r}
\le\frac1{2m(1-m^{-4})}.
\tag{189.1}
$$

**Theorem 189.1 (Sharp asymptotic Fisher fraction).** For an integer $k\ge1$, let $J^*_{m,k}$ and $\chi^*_{m,k}$ be the suprema, over all environment CPTP encoders into dimension at most $k$, of the SLD Fisher information at zero and the sandwiched tangent square $\chi$ from (188.11), respectively. Put
$$
f_{m,k}=\min\left\{1,\frac{k-1}{2m}\right\},
\qquad c_m=2+\frac1{4(1-m^{-4})}.
$$
Then
$$
f_{m,k}\le\frac{J^*_{m,k}}{v_m}
\le\frac{\chi^*_{m,k}}{v_m}
\le\min\left\{1,f_{m,k}+\frac{c_m}{m^2}\right\}.
\tag{189.2}
$$
Both fractions converge to $\min\{1,\gamma/2\}$ whenever $k_m/m\to\gamma\in[0,\infty]$. For each fixed $k$, multiplying either fraction by $m$ gives limit $(k-1)/2$.

*Proof.* For the actual output mixtures $A,B$, use $\mathsf S$ and $w=\sqrt\beta$ from (188.9)–(188.10). On the support of $B$ they satisfy
$$
0\le\mathsf S\le I,\qquad
\operatorname{Tr}\mathsf S\le r_B\le k,\qquad
\mathsf Sw=w,\qquad \mathsf S-ww^{\mathsf t}\ge0.
$$
In particular $\mathsf S_{00}\ge\beta_0$. Every entry of $\mathsf S$ is nonnegative: it is a positive scalar times the trace of the product of two positive matrices $B^{-1/4}\tau_jB^{-1/4}$. At level $i$, the two coordinates of $y=\sqrt\beta\,x$ are $+\sqrt{b/2},-\sqrt{b/2}$. Their same-level contribution is
$$
\frac b2\bigl(\mathsf S_{i+,i+}+\mathsf S_{i-,i-}
-2\mathsf S_{i+,i-}\bigr)
\le\frac b2\bigl(\mathsf S_{i+,i+}+\mathsf S_{i-,i-}\bigr).
$$
Summing gives at most $b(k-\beta_0)/2$. The detailed-balance estimate preceding (188.11) bounds the absolute sum of distinct-level terms by $2v_m/m^2$. Thus
$$
\frac\chi{v_m}\le\frac{k-1}{2m}
+\frac{1-\beta_0}{2m}+\frac2{m^2}
\le\frac{k-1}{2m}+\frac{c_m}{m^2}.
\tag{189.3}
$$
Also $\chi=y^{\mathsf t}\mathsf Sy\le\|y\|^2=v_m$. These bounds imply the upper estimate in (189.2) for every $k$. Corollary 188.3 gives $J_{\rm SLD}\le\chi$ before taking suprema. Support inverses suffice throughout, so singular output references and noncommuting encoded states are included.

For the lower bound, set $q=\min\{k-1,2m\}$ and choose any $q$ distinct nonzero labels, forming a set $E$. Isolate each label in $E$ into its own orthogonal classical output and pool all remaining labels with label zero. The Kraus operators $|g(j)\rangle\langle j|$ define a CPTP map on every input, with $q+1\le k$ output states. Write
$$
p_*=1-\sum_{j\in E}\beta_j\ge\beta_0>0,
\qquad s_E=\sum_{j\in E}\beta_jx_j.
$$
The output score is $x_j$ on an isolated label and $-s_E/p_*$ on the pooled output. Consequently its actual classical Fisher information and $\chi$ coincide, with exact value
$$
v'_m=\frac{qb}{2}+\frac{s_E^2}{p_*}\ge f_{m,k}v_m.
\tag{189.4}
$$
This proves the lower bound and, by squeezing, both limits. For $k=1$ both suprema are exactly zero. For $k\ge2m+1$, retaining all native labels gives both suprema exactly $v_m$. $\square$

**Corollary 189.2 (Attained classical product risk).** Use the explicit isolate-and-pool encoder above separately and identically on every copy. If $N_m\Delta_m\to\ell\in(0,\infty)$ and $k_m/m\to\gamma\in[0,\infty]$, put $f=\min\{1,\gamma/2\}$. The optimal equal-prior Bayes error for this encoder's actual compressed product hypotheses satisfies
$$
R_m^{\rm cl}\longrightarrow
\Phi\!\left(-\sqrt{\ell f/2}\right).
\tag{189.5}
$$

*Proof.* The output reference probabilities $p_c$ and scores $z_c$ obey $\sum_c p_cz_c=0$, $|z_c|\le m^{-2}$, and $\sum_c p_cz_c^2=v'_m$. Its exact output path has probabilities $p_c(1+t z_c)$, including the actual hypotheses $t=0,1$. Equations (189.2) and (189.4) give $v'_m/v_m\to f$, while (188.4) gives $N_mv_m\to2\ell$.

If $f>0$, Taylor expansion of $L=\log(1+z_c)$ gives means $-v'_m/2+O(v'_m/m^2)$ and $+v'_m/2+O(v'_m/m^2)$ under reference and source, respectively. Both variances are $v'_m(1+O(m^{-2}))$, and the centered increments are uniformly $O(m^{-2})$. The Lindeberg argument of Theorem 188.1 therefore gives summed log likelihood limits $\mathcal N(-\ell f,2\ell f)$ and $\mathcal N(\ell f,2\ell f)$. The optimal likelihood test has threshold zero, giving (189.5). If $f=0$, then $N_mv'_m\to0$, and (188.12), with $\chi=v'_m$, makes the product contrast vanish, giving the same formula with value $1/2$. $\square$

This is an attained risk for an explicit physical classical encoder. At $\gamma=0$, Theorem 188.1 gives the same limit uniformly over all permitted encoders. At $\gamma\ge2$, (189.5) reaches the native risk limit and is asymptotically optimal by data processing. For $0<\gamma<2$, optimality of this rate among arbitrary quantum per-copy encoders is not established here. Direct collective encoders on the entire input product are outside these claims.

**Corollary 189.3 (Sharp retained Umegaki loss).** With the same family and dimension bound, let $D^*_{m,k}$ denote the supremal retained directed relative entropy in either chosen direction. Let $D_m$ denote the native relative entropy in that direction. Then
$$
\sup_{k\ge1}\left|\frac{D^*_{m,k}}{D_m}
-\min\left\{1,\frac{k-1}{2m}\right\}\right|=O(m^{-2}).
$$
The forward direction gives the fraction of the actual Petz loss $\Delta_m$ because every encoding preserves the common retained qubit marginal.

*Proof.* Write $H=A-B$, $B_t=B+tH$ and $\epsilon=m^{-2}$. Each $|x_j|\le\epsilon$, so the physical encoding gives $-\epsilon B\le H\le\epsilon B$. On $\operatorname{supp}B$ put $G(t)=\operatorname{Tr}(B_t\log B_t)$ and
$$
J_{\rm BKM}(B,H)=\int_0^\infty
\operatorname{Tr}\bigl[H(B+sI)^{-1}H(B+sI)^{-1}\bigr]\,ds .
$$
The derivative of the matrix logarithm gives $G''(t)=J_{\rm BKM}(B_t,H)$. For positive $X\le Y$, the difference $\operatorname{Tr}(HYHY)-\operatorname{Tr}(HXHX)$ is the sum of $\operatorname{Tr}[H(Y-X)HY]$ and $\operatorname{Tr}[HXH(Y-X)]$, both nonnegative. Resolve the inequalities $(1-\epsilon)B\le B_t\le(1+\epsilon)B$ by inversion after adding $sI$. Changing the integration variable then gives
$$
\frac{J_{\rm BKM}(B,H)}{1+\epsilon}\le G''(t)
\le\frac{J_{\rm BKM}(B,H)}{1-\epsilon}.
$$
In the eigenbasis of $B$ the coefficients of $J_{\rm BKM}$ are reciprocal logarithmic means. The logarithmic mean of $b_u,b_v$ is $\int_0^1 b_u^z b_v^{1-z}\,dz\ge\sqrt{b_u b_v}$ by Jensen's inequality. Therefore $J_{\rm BKM}(B,H)\le\chi$. Integrating $G''$ with weights $1-t$ and $t$ gives $D(A\Vert B)$ and $D(B\Vert A)$, respectively. Each is at most $\chi/[2(1-\epsilon)]$. For the explicit classical encoder of Theorem 189.1, the BKM form is its native-coordinate variance $v'_m$. Its two directed relative entropies are at least $v'_m/[2(1+\epsilon)]$. The same comparison for the uncompressed laws places either $D_m$ between $v_m/[2(1+\epsilon)]$ and $v_m/[2(1-\epsilon)]$. Combining these bounds with Theorem 189.1 proves the claimed uniform fraction. The quantum Stein lemma also identifies each of these two entropies with its optimal repeated-sample Stein exponent at each fixed $m$. $\square$

**Corollary 189.4 (Exact adaptive per-copy decision limit).** Let $k_m/m\to\gamma\in[0,\infty]$, $N_m\Delta_m\to\ell\in(0,\infty)$, and $f=\min(1,\gamma/2)$. Allow one environment encoder into dimension at most $k_m$ and one POVM on the current encoded copy at each of the $N_m$ steps. Both may depend on the full preceding classical record and a hypothesis-independent seed. The memory between copies is classical. The infimal equal-prior Bayes error over these protocols converges to $\Phi(-\sqrt{\ell f/2})$.

*Proof.* Write $\epsilon=m^{-2}$. At any history the output satisfies $-\epsilon B\le H\le\epsilon B$. The conditional likelihood of a POVM outcome is $1+z$, where $z=\operatorname{Tr}(HE)/\operatorname{Tr}(BE)$ for its effect $E$ of positive reference mass. The reference score has conditional mean zero and $|z|\le\epsilon$. If $L$ is the SLD, Hilbert–Schmidt Cauchy–Schwarz for $E^{1/2}B^{1/2}$ and $E^{1/2}LB^{1/2}$ gives
$$
|\operatorname{Tr}(HE)|^2\le\operatorname{Tr}(BE)\operatorname{Tr}(BLEL).
$$
Thus the conditional reference score variance $v_i$ is at most $J_{\rm SLD}$. For a general outcome space the same conclusion follows by finite measurable partitions and approximation of the bounded score in $L^2$ of the reference law. Measuring a common retained qubit in addition does not enlarge the set of output POVM laws, since its density can be integrated into the effects. Theorem 189.1 gives a common upper bound $j_m$ on $v_i$, with $u_m=N_mj_m\to2\ell f$.

After the original transcript, extend the two classical laws by $M_m$ conditionally independent coins, where $M_m$ is a deterministic integer at least $\max(1,u_m/\epsilon^2)$. Given the original transcript, put $r=u_m-\sum_{i\le N_m}v_i\ge0$. Each added coin is fair under the reference and has probabilities $(1\pm\sqrt{r/M_m})/2$ under the source. The augmented record has the original record as its marginal. Its scores have modulus at most $\epsilon$ and its conditional reference score variances sum to exactly $u_m$ on every history.

The conditional log-likelihood means are $\pm v_i/2+O(\epsilon v_i)$ under the source and reference, respectively, and the conditional variances are $v_i+O(\epsilon v_i)$ under both laws. This follows from $\log(1+z)=z-z^2/2+O(\epsilon z^2)$ and the source weight $1+z$. Hence the predictable means sum to $\pm u_m/2+O(\epsilon u_m)$, and the centered log-likelihood increments have predictable total variance $u_m+O(\epsilon u_m)$. Their absolute sizes are bounded by $C\epsilon$. For completeness, the Gaussian limit follows directly by compensated characteristic functions. If $X_i$ are the centered increments, $V_i$ their cumulative predictable variances and $S_i=\sum_{j\le i}X_j$, then for each fixed real $\xi$,
$$
\mathbb E\!\left[e^{\mathrm i\xi X_i+\xi^2(V_i-V_{i-1})/2}\mid\mathcal F_{i-1}\right]
=1+O_\xi\!\left(\epsilon(V_i-V_{i-1})\right).
$$
Taylor expansion gives this estimate because each $|X_i|\le C\epsilon$. The modulus of $e^{\mathrm i\xi S_i+\xi^2 V_i/2}$ is bounded uniformly over the augmented row. Telescoping expectations gives $\mathbb E e^{\mathrm i\xi S_{\rm end}+\xi^2 V_{\rm end}/2}=1+O_\xi(\epsilon u_m)$. Since $V_{\rm end}=u_m+O(\epsilon u_m)$, the centered limit under each law is Gaussian with variance $2\ell f$.

For $f>0$, the augmented log likelihoods thus converge to normals with means $\pm\ell f$ and variance $2\ell f$. Their exact equal-prior likelihood test has the asserted limit. Removing the added coins can only increase optimal error. For $f=0$, the conditional entropy chain rule gives total relative entropy at most $(1/2+O(\epsilon))u_m\to0$ in the original protocol, and Pinsker gives error tending to $1/2$. The estimates hold for any varying sequence of protocols, including a sequence approaching the infimum. The explicit classical encoder from Theorem 189.1 attains the bound. In the interval $0<\gamma<2$, the optimal error with a joint quantum measurement on the encoded copies remains open. $\square$

## 追加锚（本行以下为增补区）

## 190. Loss-scale localization with arbitrary label-correlated reference states

The bounded-core localization of §187 extends to a reference with arbitrary quantum conditional states correlated with the classical environment label. The conditional references may be mutually noncommuting, have different ranks, and have positive eigenvalues tending to zero. No comparison with a common density is assumed. This is an ordinary finite-dimensional theorem; no Lean verification or literature-priority claim is asserted. Logarithms are natural, trace norms are full, and inverses are support inverses.

**Physical setting and exact budget.** Let $R=\mathbb C^2$, $\dim K=k$, $\dim L=\ell$, and $C=R\otimes K$. On $R\otimes(K\otimes L\otimes A)$ take the actual pair
$$
\rho=\sum_{j=1}^n\alpha_j\rho_j\otimes|j\rangle\langle j|,
\qquad \sigma=\sigma_C\otimes\tau,
\qquad \tau=\sum_j\beta_j S_j\otimes|j\rangle\langle j|.
\tag{190.1}
$$
Here $\alpha,\beta$ are probability vectors with $\beta_j>0$, the $S_j$ are arbitrary densities on $L$, and $\operatorname{supp}\rho_j\subseteq\operatorname{supp}(\sigma_C\otimes S_j)$ whenever $\alpha_j>0$. Zero-reference labels have zero source weight and may first be removed. Set
$$
\begin{gathered}
r=\operatorname{Tr}_{LA}\rho,\quad P=\operatorname{Tr}_K r,\quad Q=\operatorname{Tr}_K\sigma_C,\quad Z=r\otimes\tau,\\
Y_C=\sqrt{\sigma_C}(Q^{-1/2}PQ^{-1/2}\otimes I_K)\sqrt{\sigma_C},
\qquad Y=Y_C\otimes\tau,\qquad e=\|\rho-Y\|_1,\\
\Delta=D(\rho\Vert\sigma)-D(P\Vert Q)
=\Delta_C+\delta,\quad \Delta_C=D(r\Vert\sigma_C)-D(P\Vert Q)\ge0,\\
\delta=D(\rho\Vert Z)
=D(\alpha\Vert\beta)+\sum_j\alpha_j D(\rho_j\Vert r\otimes S_j)\ge0.
\end{gathered}
\tag{190.2}
$$
Positivity puts every positive source block on $\operatorname{supp}(r\otimes S_j)$. Tensor and direct-sum logarithms prove these finite entropy identities even for singular $r,\sigma_C,S_j$. The state $Y$ is the actual ordinary return under $\operatorname{Tr}_{KLA}$. Neither $r,\sigma_C$ nor $P,Q$ need commute.

**Theorem 190.1 (Arbitrary conditional-reference localization).** For every $a,D_*>0$, each pair (190.1) with $0\le\Delta\le D_*$ has an environment CPTP channel $T:KLA\to KLB$ such that $M=\operatorname{id}_R\otimes T$ preserves the retained partial trace for every input matrix. For the actual compressed pair $\rho_T=M\rho,\sigma_T=M\sigma$, its recomputed ordinary return $Y_T$, and the completed ordinary reference Petz decoder $\mathcal D_\sigma$ of $M$,
$$
\begin{gathered}
q=\|\rho-\mathcal D_\sigma(\rho_T)\|_1\le a\sqrt\delta\le a\sqrt\Delta,
\qquad 0\le\Delta_T\le\Delta,\\
Y_T=MY,\qquad \mathcal D_\sigma(Y_T)=Y,
\qquad \Delta_T=D(\rho_T\Vert\sigma_T)-D(P\Vert Q).
\end{gathered}
\tag{190.3}
$$
The dimension of $KLB$ is bounded solely by $a,D_*,k,\ell$. In particular it is independent of $n$, all positive spectral minima, the label probabilities and the loss scale. The channel may depend on the pair. The proof only needs $\delta\le D_*$.

Here is an explicit sufficient dimension bound. Put $d=2k\ell$ and choose
$$
\begin{gathered}
z=a/6,\quad \varepsilon=a/18,\quad D_0=\max\{1,72\sqrt{D_*}/a\},
\quad T_0=2\sqrt{D_0}/\varepsilon,\\
v_0=\max\{1,16d^2/\varepsilon^2,16dT_0/\varepsilon\},\\
\gamma=\min\{1/2,a/(18\sqrt2\,\ell),\exp(-4T_0-2v_0)\},
\quad u=\min\{1,a/(9\sqrt2)\},\quad \xi=\gamma u^2,\\
J=\max\{3,\exp(1+6\sqrt{D_*}/z)\},\quad U=24J/z,\\
N_F=1+\left\lceil(1+6U/z)^{d^2}\right\rceil,
\qquad N_S=\left\lceil(1+4/\xi)^{\ell^2}\right\rceil.
\end{gathered}
\tag{190.4}
$$
Then $\dim(KLB)\le k\ell N_F N_S$, and also $\dim(KLB)\le k\ell n$. These are sufficient bounds, with no efficiency or optimality assertion. The cutoff $\gamma$ is chosen in the proof; it is not a spectral-floor hypothesis. At $\delta=0$, one cell gives dimension $k\ell$ and exact decoding.

*Proof: a uniform low-spectrum lemma.* Let $Z_0$ be any density on a space of dimension at most $d$, and work on its support. Let complementary projections $\Pi,Q_0$ commute with $Z_0$, with $Q_0Z_0Q_0\le\gamma Q_0$. For every supported density $\rho_0$ with $D=D(\rho_0\Vert Z_0)\le D_0$, the constants (190.4) give
$$
\|(\rho_0-Z_0)-\Pi(\rho_0-Z_0)\Pi\|_1\le\varepsilon\sqrt D.
\tag{190.5}
$$
Indeed, for any Hermitian contraction $V$ set $K_0=V-\Pi V\Pi$, so $\Pi K_0\Pi=0$ and $\|K_0\|\le2$. Define
$F(t)=\log\operatorname{Tr}\exp(\log Z_0+tK_0)$ and its normalized Gibbs state $Z_t$. Duhamel differentiation gives
$$
F''(t)=\sum_{i,j}L(p_i,p_j)|(K_0)_{ij}|^2
-(\operatorname{Tr}Z_tK_0)^2,
\qquad L(x,y)=\int_0^1x^s y^{1-s}\,ds,
\tag{190.6}
$$
in the eigenbasis of $Z_t$, with eigenvalues $p_i$.

For $|t|\le T_0$, min-max eigenvalue comparison gives the partition function at least $e^{-2T_0}$. Write $v=|\log\gamma|/2-2T_0\ge v_0$. An eigenvalue of $\log Z_0+tK_0$ at most $(\log\gamma)/2$ has $p_i\le e^{-v}$. Every pair with a low index contributes at most $4L(e^{-v},1)\le4/v$. For a high eigenvector $w$, its $Q_0$-projected equation gives $\|Q_0w\|\le2T_0/v$: the $Q_0$ block is bounded above by $\log\gamma+2T_0$ and the off-diagonal block has norm at most $2T_0$. Since $\Pi K_0\Pi=0$, each high-high matrix element has modulus at most $8T_0/v$; its logarithmic mean is at most one. Thus
$$
0\le F''(t)\le\frac{4d^2}{v}+\frac{64d^2T_0^2}{v^2}
\le\varepsilon^2/2.
\tag{190.7}
$$
For $D>0$ choose $t=2\sqrt D/\varepsilon\le T_0$. From $D(\rho_0\Vert Z_t)\ge0$ and Taylor's integral remainder,
$\operatorname{Tr}[(\rho_0-Z_0)K_0]\le D/t+(t/2)\sup F''\le\varepsilon\sqrt D$.
Trace-norm duality proves (190.5). At $D=0$ the states agree. This proves uniformity through collapsing spectra, including noncommuting perturbations.

*Proof: finite label partitions.* Assume $\delta>0$. Put $B_j=r\otimes S_j$, $H_j=\alpha_j\rho_j-\beta_jB_j$ and $F_j=H_j/\beta_j$. Pinsker gives $\sum_j\|H_j\|_1\le\sqrt{2\delta}$. For $w_j=\alpha_j/\beta_j$ and $h(w)=w\log w-w+1$, the classical budget gives $\sum\beta_jh(w_j)\le\delta$. On $w>J$, $\|F_j\|_1\le w_j+1\le2(w_j-1)$ and
$h(w)\ge(\log J-1)(w-1)$. This tail costs at most $z\sqrt\delta/3$ when represented by zero. On $w\le J$, the inequalities
$$
\|F_j\|_1\le|w_j-1|+w_j\|\rho_j-B_j\|_1,
\qquad (w_j-1)^2\le2Jh(w_j)
$$
and conditional Pinsker give $\sum_{w_j\le J}\beta_j\|F_j\|_1^2\le8J\delta$. The part with $\|F_j\|_1>U\sqrt\delta$ therefore costs at most $z\sqrt\delta/3$. The remaining $F_j/\sqrt\delta$ lie in a trace-norm ball of radius $U$ in a real Hermitian space of dimension $d^2$. A maximal $z/3$-separated subset and nearest-center assignment cost at most another $z\sqrt\delta/3$ and use at most $N_F$ cells, including one combined tail cell. Consequently representatives satisfy
$$
\sum_j\beta_j\|F_j-F^{\rm rep}_{g(j)}\|_1\le z\sqrt\delta.
\tag{190.8}
$$
Independently take a maximal $\xi/2$-separated subset of the actual $S_j$ in operator norm. Packing in the unit ball of the $\ell^2$-dimensional Hermitian space bounds its size by $N_S$. Its cells have pairwise diameter at most $\xi$. Refine the residual partition by this partition, retaining the representatives in (190.8). The resulting nonempty cells number at most $N_FN_S$.

*Proof: the physical decoder and actual compressed entropy.* For the resulting grouping use $L_j=I_{KL}\otimes|g(j)\rangle\langle j|$. Their adjoint products sum to $I_{KLA}$, proving full trace preservation and preservation of every retained partial trace. Define
$$
\beta_b=\sum_{j\in b}\beta_j,\quad
\bar S_b=\sum_{j\in b}\frac{\beta_j}{\beta_b}S_j,\quad
X_b=\sum_{j\in b}\alpha_j\rho_j,\quad
\alpha_b=\operatorname{Tr}X_b,\quad H_b=X_b-\beta_b r\otimes\bar S_b.
$$
The actual outputs are $\rho_T=\bigoplus_bX_b$ and $\sigma_T=\bigoplus_b\beta_b\sigma_C\otimes\bar S_b$. With $s_T=\operatorname{supp}\sigma_T$, the completed reference decoder is
$$
\mathcal D_\sigma(W)=\sqrt\sigma\,M^*(\sigma_T^{-1/2}W\sigma_T^{-1/2})\sqrt\sigma
+\operatorname{Tr}[(I-s_T)W]\sigma.
\tag{190.9}
$$
Its first term has trace $\operatorname{Tr}(s_TW)$; the reset is CP with the complementary trace. On supported block inputs the $j$-block is
$$
\frac{\beta_j}{\beta_b}(I_C\otimes A_j)W_b(I_C\otimes A_j)^*,
\quad A_j=\sqrt{S_j}\bar S_b^{-1/2},\quad
A_j\bar S_b A_j^*=S_j,\quad
\sum_{j\in b}\frac{\beta_j}{\beta_b}A_j^*A_j=\operatorname{supp}\bar S_b.
\tag{190.10}
$$
Indeed $\operatorname{supp}S_j\subseteq\operatorname{supp}\bar S_b$, and the $\sigma_C$ factors cancel to its support projection. The weighted map to the decoded direct sum is trace preserving on this support, even with varying ranks. No individual contraction bound for $A_j$ is asserted. Equation (190.10) also gives $\mathcal D_\sigma(MZ)=Z$ and $\mathcal D_\sigma(MY)=Y$. The unchanged retained pair gives $Y_T=MY$ by tensor roots.

For $\alpha_b>0$ let $\widetilde\rho_b=X_b/\alpha_b$ and $D_b=D(\widetilde\rho_b\Vert r\otimes\bar S_b)$. The exact compressed budget is
$$
\delta_T=D(M\rho\Vert MZ)
=D((\alpha_b)_b\Vert(\beta_b)_b)+\sum_{\alpha_b>0}\alpha_bD_b\le\delta,
\qquad \Delta_T=\Delta_C+\delta_T.
\tag{190.11}
$$
These are the entropies of the physical blocks, not of partition representatives.

*Proof: control of low and regular components.* On $\operatorname{supp}(r\otimes\bar S_b)$ set $\Pi_b=I_C\otimes\mathbf1_{\bar S_b>\gamma}$, $G_b=\Pi_bH_b\Pi_b$, and $E_b=H_b-G_b$. Decompose
$H_b=\alpha_b(\widetilde\rho_b-r\otimes\bar S_b)+(\alpha_b-\beta_b)r\otimes\bar S_b$.
For $D_b\le D_0$, (190.5) and weighted Cauchy-Schwarz bound the sum of the first tails by $\varepsilon\sqrt\delta$. On $D_b>D_0$, a difference of densities and its compression have total norm at most $4$, giving $4\delta/D_0$. Finally $\operatorname{Tr}[(I-\Pi_b)(r\otimes\bar S_b)]\le\ell\gamma$ and classical Pinsker in (190.11) bound the mass tails. Thus, including zero-source cells,
$$
\sum_b\|E_b\|_1\le
\left(\varepsilon+\frac{4\sqrt{D_*}}{D_0}+\sqrt2\,\ell\gamma\right)\sqrt\delta
\le(a/6)\sqrt\delta.
\tag{190.12}
$$
Within each cell $\|S_j-\bar S_b\|\le\xi$. Operator monotonicity of the square root, applied to $S_j\le\bar S_b+\xi I$ and the reverse inequality, gives $\|\sqrt{S_j}-\sqrt{\bar S_b}\|\le\sqrt\xi$. Hence
$\|(I_C\otimes A_j-I)\Pi_b\|\le\sqrt{\xi/\gamma}=u$,
so conjugating $G_b$ changes it by at most $(2+u)u\|G_b\|_1$.
For $E_b$, the weighted trace-preserving identity (190.10) bounds the decoded norm by $\|E_b\|_1$; its scalar-weighted copy also has exactly that total norm. Their difference therefore costs at most $2\|E_b\|_1$.

Since $Z$ transports exactly, the error $q$ is the error on the residual blocks $H_j$. Insert $(\beta_j/\beta_b)H_b$. The weighted-mean inequality applied to (190.8) costs at most $2z\sqrt\delta$. Also $\sum_b\|G_b\|_1\le\sum_j\|H_j\|_1\le\sqrt{2\delta}$. Combining gives
$$
q\le\left[2z+\sqrt2(2+u)u\right]\sqrt\delta+2\sum_b\|E_b\|_1
\le a\sqrt\delta.
\tag{190.13}
$$
Each of the three contributions is at most $(a/3)\sqrt\delta$ by (190.4). The cell count proves the dimension bound. If $\delta=0$, $\rho=Z$, and grouping all labels into one cell decodes exactly. Equation (190.11) proves true-loss contraction in every case. Removed zero-reference coordinates can be mapped to an existing cell to extend the forward map to the original carrier. $\square$

**Corollary 190.2 (Strict-margin transfer).** Fix $\eta>0$ and $0<a<\sqrt{6+\eta}-\sqrt{6+\eta/2}$. Every genuine datum (190.1) with $\Delta>0$ and $e^2/\Delta>6+\eta$ admits the compression above, using $D_*=2/3$, with
$$
0<\Delta_T\le\Delta,\qquad
\frac{\|\rho_T-Y_T\|_1^2}{\Delta_T}>6+\eta/2.
\tag{190.14}
$$
Indeed $e\le2$ implies $\Delta<4/(6+\eta)<2/3$. Contractivity of the actual decoder and $\mathcal D_\sigma(Y_T)=Y$ give
$e_T\ge e-q>(\sqrt{6+\eta}-a)\sqrt\Delta>\sqrt{6+\eta/2}\sqrt\Delta>0$.
If $\Delta_T=0$, Petz's supported equality theorem forces $\rho_T=Y_T$, a contradiction. Now divide using $\Delta_T\le\Delta$. No strict datum is asserted to exist.

**Source-first interpretation and scope.** For a native supported pair and channel, first take its actual Stinespring lift $V$ into $R\otimes E$. Require (190.1) for those lifted states after an environment unitary identification $E=K\otimes L\otimes A$. Isometric functional calculus and $V^*(B\otimes I_E)V=\Phi^*(B)$ identify the lifted ordinary return with $VY_{\rm native}V^*$ and preserve both relative entropies and the residual norm. If a native reverse is needed, follow (190.9) by $W\mapsto V^*WV+\operatorname{Tr}[(I-VV^*)W]\sigma_{\rm native}$; its relevant inputs are supported in $\operatorname{ran}V$. Thus the marginal and score statements concern the original physical problem.

The external ingredients are relative-entropy data processing, its supported Petz equality characterization, Pinsker, finite-dimensional packing, and matrix functional calculus as used in §§187–188. The log-partition tail estimate is derived above. The product separation of $C$ from $LA$ remains essential to this proof; genuine reference correlations across that split are outside the theorem. General coherent label sources, unrestricted above-six localization, existence of strict seeds, and $C(2)=6$ remain unresolved here. This one-copy estimate asserts no collective statistical equivalence at $N\Delta$ of constant order.

## 追加锚（本行以下为增补区）

## 191. Loss-scale localization on accessible reference-type sectors

Theorem 190.1 extends to a bounded direct sum of reference types, with arbitrary CQ auxiliary references within each type. The types must be physically readable on the environment after a known environment unitary. Their conditional retained/core references may differ, with unrelated supports and no commutation assumption. This is an ordinary finite-dimensional result; no Lean verification or literature-priority claim is asserted. Logarithms are natural, trace norms are full, and inverses are support inverses.

**Actual sectors and retained marginals.** Let $R=\mathbb C^2$ and
$$
E_0=\bigoplus_{s=1}^h(K_s\otimes L_s\otimes A_s),\qquad
\dim K_s=k_s,\quad\dim L_s=\ell_s,\quad
\kappa=\sum_s k_s\ell_s.
\tag{191.1}
$$
The number of types and $\kappa$ are bounded; the label sets $J_s$ indexing bases of $A_s$ are arbitrary finite sets. Equal label names in different types may be identified as one readable label $j$. Regrouping gives $E_0=\bigoplus_j E_j$, where $E_j=\bigoplus_{s:j\in J_s}(K_s\otimes L_s)$. Allow any known label-controlled unitary $W=\bigoplus_jU_j$ on $E_0$, including $U_j$ that mix the type summands of $E_j$, and put $V=I_R\otimes W$. Consider the actual pair
$$
\begin{gathered}
\rho=V\rho^0V^*,\qquad \sigma=V\sigma^0V^*,\\
\rho^0=\bigoplus_s u_s\rho_s,\qquad
\sigma^0=\bigoplus_s v_s(\sigma_s\otimes\tau_s),\\
\rho_s=\sum_{j\in J_s}a_{sj}\rho_{sj}\otimes|j\rangle\langle j|,
\qquad
\tau_s=\sum_{j\in J_s}b_{sj}S_{sj}\otimes|j\rangle\langle j|.
\end{gathered}
\tag{191.2}
$$
Here $u,v$ are probability vectors, $v_s>0$, $a_s,b_s$ are probability vectors with $b_{sj}>0$, $\sigma_s$ is a density on $C_s=R\otimes K_s$, and $S_{sj}$ is any density on $L_s$. Each positive source block satisfies
$\operatorname{supp}\rho_{sj}\subseteq\operatorname{supp}(\sigma_s\otimes S_{sj})$.
The $S_{sj}$ may be noncommuting and rank changing. Zero-reference sectors or labels have zero source weight and can be removed, then included by a trace-preserving extension on their unused environmental coordinates. For $u_s=0$ choose $\rho_s=\sigma_s\otimes\tau_s$.

Write
$$
\begin{gathered}
r_s=\operatorname{Tr}_{L_sA_s}\rho_s,\qquad
P=\sum_su_s\operatorname{Tr}_{K_s}r_s,\qquad
Q=\sum_sv_s\operatorname{Tr}_{K_s}\sigma_s,\\
B=Q^{-1/2}PQ^{-1/2},\qquad
H_s=\sqrt{\sigma_s}(B\otimes I_{K_s})\sqrt{\sigma_s},\\
Y=V\left[\bigoplus_sv_s(H_s\otimes\tau_s)\right]V^*,
\quad e=\|\rho-Y\|_1,\quad
\Delta=D(\rho\Vert\sigma)-D(P\Vert Q).
\end{gathered}
\tag{191.3}
$$
These are the actual marginals; $P,Q$ need not commute. Block functional calculus identifies $Y$ with the actual ordinary return $\sqrt\sigma(B\otimes I_{E_0})\sqrt\sigma$. It is a density because $\sum_sv_s\operatorname{Tr}H_s=\operatorname{Tr}(BQ)=1$.

**One global loss budget.** On the physically retained type/core system put $r=\bigoplus_su_sr_s$, $t=\bigoplus_sv_s\sigma_s$, and
$$
\begin{gathered}
\Gamma=D(r\Vert t)-D(P\Vert Q)\ge0,\qquad
\delta_s=D(\rho_s\Vert r_s\otimes\tau_s),\\
\delta_s=D(a_s\Vert b_s)+
 \sum_{j:a_{sj}>0}a_{sj}D(\rho_{sj}\Vert r_s\otimes S_{sj})\ge0,\\
\delta=\sum_su_s\delta_s,\qquad \Delta=\Gamma+\delta.
\end{gathered}
\tag{191.4}
$$
Positivity puts every positive source block on $\operatorname{supp}(r_s\otimes S_{sj})$. Tensor and direct-sum logarithms then give
$D(\rho_s\Vert\sigma_s\otimes\tau_s)=D(r_s\Vert\sigma_s)+\delta_s$,
which proves (191.4), including singular supports. Erasing $L_s,A_s$ while retaining the environmental type and $K_s$ is an actual channel; its subsequent trace to $R$ proves $\Gamma\ge0$. No bound on an individual $\delta_s$ follows from a bound on $\Delta$.

**Theorem 191.1 (Accessible reference-type localization).** For every $a,D_*>0$, if $\delta\le D_*$ there is an environment CPTP channel $T:E_0\to F$ such that $M=\operatorname{id}_R\otimes T$ preserves the retained partial trace for every matrix and, for the actual compressed pair and its completed ordinary reference decoder,
$$
\begin{gathered}
q=\|\rho-\mathcal D_\sigma(M\rho)\|_1\le a\sqrt\delta\le a\sqrt\Delta,
\qquad 0\le\Delta_T\le\Delta,\\
Y_T=MY,\qquad \mathcal D_\sigma(Y_T)=Y,\qquad
\Delta_T=D(M\rho\Vert M\sigma)-D(P\Vert Q).
\end{gathered}
\tag{191.5}
$$
Let $\mathsf B_{190}(t,H;k,\ell)=k\ell N_FN_S$ denote the sufficient bound (190.4) evaluated with tolerance $t$ and budget cap $H$. One sufficient bound here is
$$
\dim F\le\mathsf B(a,D_*):=
\sum_s\mathsf B_{190}(a/2,\Lambda;k_s,\ell_s),
\qquad \Lambda=\max\{1,4\sqrt{D_*}/a\}.
\tag{191.6}
$$
Thus it depends only on $a,D_*$ and the bounded sector dimensions, independently of all label counts, weights, supports and positive spectral minima. The actual output also has dimension at most $\dim E_0$.

*Proof: grouping and the exact decoder.* In a positive-source type with $\delta_s\le\Lambda$, use §190 with tolerance $a/2$ and cap $\Lambda$. Its proof requires only the conditional remainder budget $\delta_s\le\Lambda$, rather than a cap on that type's full retained loss. If $\delta_s>\Lambda$, or $u_s=0$, erase its label to one cell. Write $g_s:J_s\to B_s$ for these groupings and $F=\bigoplus_s(K_s\otimes L_s\otimes B_s)$. With $\pi_s:E_0\to K_s\otimes L_s\otimes A_s$ the coordinate projection and $\iota_{sb}:K_s\otimes L_s\to F$ the cell inclusion, the environment Kraus operators are
$$
L_{sj}=\iota_{s,g_s(j)}(I_{K_sL_s}\otimes\langle j|)\pi_sW^*,
\qquad \sum_{s,j}L_{sj}^*L_{sj}=I_{E_0}.
\tag{191.7}
$$
This proves CPTP and retained-partial-trace preservation on all inputs. For a nonempty cell put
$$
\beta_{sb}=\sum_{j\in b}b_{sj},\qquad
\bar S_{sb}=\sum_{j\in b}\frac{b_{sj}}{\beta_{sb}}S_{sj},
\qquad X_{sb}=u_s\sum_{j\in b}a_{sj}\rho_{sj}.
$$
The physical outputs are
$\rho_T=\bigoplus_{s,b}X_{sb}$ and
$\sigma_T=\bigoplus_{s,b}v_s\beta_{sb}\sigma_s\otimes\bar S_{sb}$.
With $p_T=\operatorname{supp}\sigma_T$, their actual completed decoder is
$$
\mathcal D_\sigma(Z)=
\sqrt\sigma M^*(\sigma_T^{-1/2}Z\sigma_T^{-1/2})\sqrt\sigma
+\operatorname{Tr}[(I-p_T)Z]\sigma.
\tag{191.8}
$$
The first term has trace $\operatorname{Tr}(p_TZ)$, proving that this completion is CPTP. On supported block inputs its untwisted $(s,j)$ block, with $b=g_s(j)$, is exactly
$$
\begin{gathered}
(V^*\mathcal D_\sigma(Z)V)_{sj}
=\frac{b_{sj}}{\beta_{sb}}(I_{C_s}\otimes A_{sj})Z_{sb}
 (I_{C_s}\otimes A_{sj})^*,\qquad
A_{sj}=\sqrt{S_{sj}}\,\bar S_{sb}^{-1/2},\\
A_{sj}\bar S_{sb}A_{sj}^*=S_{sj},\qquad
\sum_{j\in b}\frac{b_{sj}}{\beta_{sb}}A_{sj}^*A_{sj}
=\operatorname{supp}\bar S_{sb}.
\end{gathered}
\tag{191.9}
$$
The factors $v_s$ cancel exactly. The $\sigma_s$ factors cancel to their support projections, which act identically on these supported inputs; $\operatorname{supp}S_{sj}\subseteq\operatorname{supp}\bar S_{sb}$. The reset vanishes here. Consequently the global source error is exactly $\sum_su_sq_s$, with $q_s$ the conditional recovery error. Every supported operator $Z_s^C\otimes\tau_s$ is recovered exactly, so (191.9) proves both benchmark transports in (191.5), using the same global $B$ in every type. No conditional retained likelihood is substituted for $B$.

For the selected groupings, $q_s\le(a/2)\sqrt{\delta_s}$ on low-loss types by §190 and $q_s\le2$ on the others by CPTP. Hence
$$
q\le\frac a2\sum_su_s\sqrt{\delta_s}
       +2\sum_{\delta_s>\Lambda}u_s
\le\frac a2\sqrt\delta+\frac{2\delta}{\Lambda}
\le a\sqrt\delta.
\tag{191.10}
$$
Here Cauchy--Schwarz uses $\sum_su_s=1$, and $\delta\le D_*$. No positive-source type is discarded. At $\delta=0$, each positive-source type is $r_s\otimes\tau_s$; one cell per type decodes exactly, with dimension $\kappa$.

Grouping leaves $r,t,P,Q$ unchanged. If $M_s$ denotes its conditional grouping, the exact physical compressed entropy is
$$
\delta_{s,T}=D\!\left(M_s\rho_s\,\middle\Vert\,
 r_s\otimes\sum_b\beta_{sb}\bar S_{sb}\otimes|b\rangle\langle b|\right)
\le\delta_s,\qquad
\Delta_T=\Gamma+\sum_su_s\delta_{s,T}.
\tag{191.11}
$$
This proves true-loss contraction and completes the proof. In particular $\Delta\le D_*$ suffices for the theorem. Without any loss cap, use (191.6) with $D_*=4/a^2$ when $\delta\le4/a^2$, and otherwise erase all labels within their types: $q\le2<a\sqrt\delta$. All benchmark identities remain exact. $\square$

**Loss-small sector coherence.** Keep the same reference, but let the supported source be any CQ state in the readable label $j$, possibly coherent between types within a label. Let $P_s=\pi_s^*\pi_s$ and
$$
\rho^d=V\left[\sum_s(I_R\otimes P_s)V^*\rho V(I_R\otimes P_s)\right]V^*,
\qquad c=D(\rho\Vert\rho^d)=S(\rho^d)-S(\rho).
$$
This environmental pinching fixes $\sigma$, preserves $P$, and makes $\rho^d$ satisfy (191.2). Both $\log\sigma$ and $\log\rho^d$ are block diagonal on their supports, so the exact pinching identity gives
$$
\Delta=\Delta^d+c=\Gamma^d+\delta^d+c.
\tag{191.12}
$$
For $\Delta\le D_*$ apply Theorem 191.1 to $\rho^d$ with tolerance $a/2$. Its channel already pinches the types, so $M\rho=M\rho^d$ and its reference decoder is unchanged. Pinsker yields
$$
\|\rho-\mathcal D_\sigma(M\rho)\|_1
\le\sqrt{2c}+\frac a2\sqrt{\delta^d}\le a\sqrt\Delta
\quad\hbox{if}\quad c\le a^2\Delta/8.
\tag{191.13}
$$
The dimension bound is $\mathsf B(a/2,D_*)$. Both benchmark identities hold for the actual $P,Q$, and
$\Delta-\Delta_T=c+\sum_su_s(\delta_s-\delta_{s,T})\ge0$,
with the sector quantities taken from $\rho^d$. The coherence condition is relative to the true loss, not an absolute coherence bound.

**Strict-margin consequence and scope.** For either class above, fix $\eta>0$ and $0<a<\sqrt{6+\eta}-\sqrt{6+\eta/2}$. If the actual datum has $\Delta>0$ and $e^2/\Delta>6+\eta$, then $e\le2$ gives $\Delta<2/3$. Use $D_*=2/3$; in the coherent class also impose (191.13)'s coherence condition. Contractivity of the actual decoder gives $e_T\ge e-q>\sqrt{6+\eta/2}\sqrt\Delta>0$. If $\Delta_T=0$, supported Petz equality for the compressed partial trace would give $\rho_T=Y_T$, a contradiction. Therefore $0<\Delta_T\le\Delta$ and $e_T^2/\Delta_T>6+\eta/2$.

The case $\ell_s=1$ with common $J_s$ includes varying sector weights at every label. Disjoint $J_s$ include finitely many reference types selected by the physical label. The product split $C_s$ versus $L_sA_s$ is still required within each type; an abstract spectral decomposition involving $R$ does not make a type environmentally accessible. For a native channel, impose the hypotheses on both actual Stinespring-lifted states, as in §190; its isometric transport and native completion then apply unchanged. General label coherence, unrestricted sector coherence, unrestricted above-six localization, existence of strict seeds and $C(2)=6$ are not settled. This is a state-dependent one-copy result, with no collective-equivalence assertion.

**A faithful family with no hidden product reference.** Take $h=2$, $k_0=k_1=\ell_0=\ell_1=1$, $J_0=J_1=\{1,\ldots,n\}$, $n\ge2$, $v_0=v_1=1/2$, and
$$
\sigma_0=\operatorname{diag}(1-\epsilon,\epsilon),\quad
\sigma_1=\operatorname{diag}(\epsilon,1-\epsilon),\quad
0<\epsilon<1/4,\qquad
b_{0j}=1/n,\quad b_{1j}=2j/[n(n+1)].
\tag{191.14}
$$
The conditional sector weight $p_j=(n+1)/(n+1+2j)$ strictly decreases, so all conditional retained references $p_j\sigma_0+(1-p_j)\sigma_1$ are distinct. Their joint conditional matrices on $R\otimes\mathbb C^2$ need not commute: choose $U_1=I$ and $U_2$ Hadamard. In the retained $|0\rangle$ block the two untwisted diagonal differences are $p_1-\epsilon$ and $p_2-\epsilon$, both positive since $p_j>1/3$; conjugating the second by Hadamard makes its commutator with the first nonzero.

For the untwisted reference write
$\sigma^0=|0\rangle\langle0|\otimes S_0+|1\rangle\langle1|\otimes S_1$.
The faithful $S_0,S_1$ commute. The generalized ratio
$G=S_0^{-1/2}S_1S_0^{-1/2}$ has eigenvalues
$\lambda_0=\epsilon/(1-\epsilon)$ and
$\lambda_1=(1-\epsilon)/\epsilon$, each of multiplicity $n$, with
$$
S_0|_{\lambda_0}=\frac{1-\epsilon}{2n}I_n,\qquad
S_0|_{\lambda_1}=\frac{\epsilon}{2}
 \operatorname{diag}(b_{11},\ldots,b_{1n}).
\tag{191.15}
$$
The second restriction has simple spectrum. Suppose an environment unitary and a factorization $E_0=K'\otimes B'$ gave $\sigma=\omega_{RK'}\otimes\beta_{B'}$, with $m=\dim B'$. Faithfulness makes both factors faithful. The vanishing retained off-diagonal block forces $\omega$ to have positive diagonal blocks $T_0,T_1$; thus, in these coordinates, $S_r=T_r\otimes\beta$. Their commutation forces $[T_0,T_1]=0$, so each ratio eigenspace is $\mathcal H_\lambda\otimes B'$. The scalar first restriction in (191.15), with $\mathcal H_{\lambda_0}\ne0$, forces $\beta=I_m/m$. Every eigenvalue of the second restriction must then have multiplicity at least $m$. Its simple spectrum forces $m=1$, hence $\dim K'=2n$.

This argument is invariant under the allowed $W$. Thus even an arbitrary environment unitary cannot give this family a nontrivial auxiliary product factor, while its accessible sector dimension is $\kappa=2$. In particular a bounded-core product representation from §§187 or 190 cannot replace the sector hypothesis. Any positive $u_s,a_{sj}$ and faithful qubit source blocks give faithful actual pairs in (191.2); no strict-score example is asserted.

## 追加锚（本行以下为增补区）

## 192. Finite grouping under the optimized common-commutant entropy budget

This batch continues §191 at source-theories dev pin `d65038eee8474b3acb0fa04e6a74c0d5fc713f60`. It adds a sufficient hypothesis for arbitrary label-dependent core references, followed in §193 by a same-retained-reference residual partition and explicit limitations of absolute-reference grouping criteria. The arguments are ordinary finite-dimensional mathematics. Existing sections, numbering and source bytes are unchanged. Logarithms are natural, trace norms are full, and inverse powers act on their supports.

**Physical pair and normalization.** Let $R=\mathbb C^2$, $\dim K=k\ge1$, $V=R\otimes K$, and let $A$ be a finite classical environment register. The actual states are

$$
\rho=\bigoplus_j\alpha_j\rho_j,\qquad
\sigma=\bigoplus_j\beta_j\sigma_j,
\qquad \operatorname{supp}\rho_j\subseteq\operatorname{supp}\sigma_j
\quad(\alpha_j>0),
\tag{192.1}
$$

where the conditional matrices are densities on $V$, and $\alpha,\beta$ are probability vectors. Remove zero-reference labels, which have zero source weight; henceforth $\beta_j>0$. Zero-source conditional states may be chosen on the corresponding reference supports. Write

$$
\begin{gathered}
r=\sum_j\alpha_j\rho_j,\quad s=\sum_j\beta_j\sigma_j,
\quad p_j=\operatorname{Tr}_K\rho_j,\quad q_j=\operatorname{Tr}_K\sigma_j,\\
P=\operatorname{Tr}_K r,\quad Q=\operatorname{Tr}_K s,
\quad L=Q^{-1/2}PQ^{-1/2},\\
W_j=\sqrt{\sigma_j}(L\otimes I_K)\sqrt{\sigma_j},
\quad Y=\bigoplus_j\beta_jW_j,\quad
\Delta=D(\rho\Vert\sigma)-D(P\Vert Q),\quad e=\|\rho-Y\|_1.
\end{gathered}
\tag{192.2}
$$

These use the actual retained pair. In general $W_j$ is not a density: its trace is $t_j=\operatorname{Tr}(q_jL)$, and its physical return weight is $\gamma_j=\beta_jt_j$, with $\sum_j\gamma_j=1$. When $t_j>0$ the normalized return is $W_j/t_j$; when $t_j=0$, positivity gives $W_j=0$. Thus the physical residual is always $\alpha_j\rho_j-\beta_jW_j$. No lower bound on an eigenvalue of $Q$ or a joint reference is imposed. Restrict $R$ to $\operatorname{supp}Q$ when taking inverses; $P$ may be singular. The rank-two case is unrestricted within that support. At rank one the whole pair lies on one retained line, $Y=\sigma$, and Pinsker gives $e^2\le2\Delta$.

**Physical grouping, completed decoder and reverse transitivity.** For a deterministic grouping $g:j\mapsto b$, the environment Kraus operators are $I_K\otimes|g(j)\rangle\langle j|$. Their adjoint products sum to $I_{KA}$. Therefore $M=\operatorname{id}_R\otimes T$ is CPTP and preserves the retained partial trace of every matrix, including matrices not diagonal in the label. Put

$$
S_j=\beta_j\sigma_j,\quad S_b=\sum_{j\in b}S_j,
\quad X_b=\sum_{j\in b}\alpha_j\rho_j,
\quad s_b=\operatorname{supp}S_b.
\tag{192.3}
$$

The actual compressed pair is $\rho_T=\bigoplus_bX_b$, $\sigma_T=\bigoplus_bS_b$. With $s_T=\operatorname{supp}\sigma_T$, its completed ordinary reference decoder is

$$
\mathcal D_\sigma(Z)=\sqrt\sigma\,M^*(\sigma_T^{-1/2}Z\sigma_T^{-1/2})\sqrt\sigma
+\operatorname{Tr}[(I-s_T)Z]\sigma.
\tag{192.4}
$$

The first term is CP and has trace $\operatorname{Tr}(s_TZ)$; the reset is CP with the complementary trace. Thus this is a physical CPTP map even with singular references. On supported block-diagonal inputs its $j$ block is $U_jZ_bU_j^*$, where $U_j=\sqrt{S_j}S_b^{-1/2}$ and $\sum_{j\in b}U_j^*U_j=s_b$. Supportedness gives $\operatorname{supp}X_b\subseteq s_b$. The recomputed ordinary return is $Y_{T,b}=\sqrt{S_b}(L\otimes I_K)\sqrt{S_b}$. Since $\operatorname{supp}S_j\subseteq s_b$, cancellation gives

$$
U_jY_{T,b}U_j^*=\sqrt{S_j}(L\otimes I_K)\sqrt{S_j},
\qquad \mathcal D_\sigma(Y_T)=Y.
\tag{192.5}
$$

This is ordinary Petz transitivity on the actual reference supports. It needs no common $q_j$, no commutation with $L$, and no assertion that $MY=Y_T$.

The entropy also remains the physical entropy. For $\alpha_b=\operatorname{Tr}X_b$, $\beta_b=\operatorname{Tr}S_b$, $\widehat\rho_b=X_b/\alpha_b$ on positive-source cells, and $\bar\sigma_b=S_b/\beta_b$, direct-sum logarithms and two data-processing inequalities give

$$
\Delta_T=D((\alpha_b)_b\Vert(\beta_b)_b)
+\sum_{b:\alpha_b>0}\alpha_bD(\widehat\rho_b\Vert\bar\sigma_b)-D(P\Vert Q),
\qquad 0\le\Delta_T\le\Delta.
\tag{192.6}
$$

No representative used to choose cells replaces these states.

**引理 192.1 (Optimized common-commutant tilt).** Let $\mathcal A=\{X\in\mathcal B(V):[X,\sigma_j]=0\text{ for all }j\}$ and let $E_{\mathcal A}$ be its trace-preserving conditional expectation. Set

$$
r_0=E_{\mathcal A}(r),\qquad s_0=E_{\mathcal A}(s),\qquad
B=s_0^{-1/2}r_0s_0^{-1/2},\qquad Z=\operatorname{supp}B.
\tag{192.7}
$$

Then the block matrices $\Theta_j=B^{1/2}S_jB^{1/2}=BS_j$ form a density $\theta=\bigoplus_j\Theta_j$ supporting $\rho$, and

$$
\delta_{\mathcal A}:=D(\rho\Vert\theta)
=D(\rho\Vert\sigma)-D(r_0\Vert s_0)
=\Delta+D(P\Vert Q)-D(r_0\Vert s_0)\ge0.
\tag{192.8}
$$

For every grouping, the completed decoders for $\theta$ and $\sigma$ agree on the actual grouped source. Moreover $D(r_0\Vert s_0)$ is the largest entropy subtraction available from a normalized positive common-commutant tilt of this form.

*Proof.* The state $s$ commutes with $\mathcal A$. The bimodule property of the conditional expectation implies that $s_0$ is central in $\mathcal A$. In finite dimension, supportedness gives $r\le c s$ for some finite $c$, hence $r_0\le c s_0$. Thus $B\in\mathcal A$ is positive, commutes with $s_0$ and every $S_j$, and $Z=\operatorname{supp}r_0$. Since $I-Z\in\mathcal A$,

$$
\operatorname{Tr}[r(I-Z)]=\operatorname{Tr}[r_0(I-Z)]=0.
$$

Positivity puts $r$, and every positive-source conditional block, on $Z$. Also $\operatorname{Tr}(sB)=\operatorname{Tr}(s_0B)=\operatorname{Tr}r_0=1$, proving normalization of $\theta$. Each $S_j$ reduces $Z$, and $B$ is invertible on $Z$, so the source is supported on $\Theta_j$. Taking logarithms on these supports gives

$$
D(\rho\Vert\theta)=D(\rho\Vert\sigma)-\operatorname{Tr}(r\log B)
=D(\rho\Vert\sigma)-\operatorname{Tr}(r_0\log B).
$$

Here $\log B$ is extended by zero off $Z$ and belongs to $\mathcal A$. Centrality of $s_0$ gives $\operatorname{Tr}(r_0\log B)=D(r_0\Vert s_0)$, proving (192.8).

For a cell, $\Theta_b=\sum_{j\in b}\Theta_j=BS_b$. Commutation and supported functional calculus give the exact Kraus identity

$$
\sqrt{\Theta_j}\,\Theta_b^{-1/2}
=\sqrt{S_j}\,S_b^{-1/2}Z.
\tag{192.9}
$$

The actual source block $X_b$ lies in $Z\cap s_b=\operatorname{supp}(BS_b)$. Hence both reset terms vanish on $\rho_T$, and (192.9) gives $\mathcal D_\theta(\rho_T)=\mathcal D_\sigma(\rho_T)$. More generally they agree on every block-diagonal operator with $b$ block supported in $Z\cap s_b$. No agreement on arbitrary input states, or on their respective recomputed benchmarks, is needed.

Finally let $G\in\mathcal A$ be positive, $\operatorname{Tr}(sG)=1$, with support containing that of $r$. Zero eigenvalues elsewhere are allowed. Then $s_0G$ is a density, it supports $r_0$, and

$$
D(r_0\Vert s_0G)=D(r_0\Vert s_0)-\operatorname{Tr}(r\log G)\ge0.
\tag{192.10}
$$

Indeed $\operatorname{Tr}(sG)=\operatorname{Tr}(s_0G)$ and the logarithms commute with $s_0$; source-supported logarithms suffice. Equality is attained by $G=B$, since $s_0B=r_0$. The same construction applies to any unital matrix *-subalgebra of the common commutant; the full commutant allows every such tilt and attains the largest subtraction. This proves the stated optimum within common-commutant core tilts. $\square$

**定理 192.2 (Finite grouping from the commutant entropy budget).** Fix $a,D_*>0$ and $C\ge0$. Every pair (192.1) satisfying

$$
0\le\Delta\le D_*,\qquad D(P\Vert Q)-D(r_0\Vert s_0)\le C\Delta
\tag{192.11}
$$

admits a deterministic environmental grouping with

$$
q:=\|\rho-\mathcal D_\sigma(\rho_T)\|_1\le a\sqrt\Delta,
\quad 0\le\Delta_T\le\Delta,\quad \mathcal D_\sigma(Y_T)=Y.
\tag{192.12}
$$

Its environment dimension depends only on $a,D_*,C,k$, independently of all label counts, weights, supports and positive spectral minima. The difference on the left of (192.11) may be negative. No common retained reference or product decomposition of the conditional $\sigma_j$ is assumed.

*Proof.* By Lemma 192.1, $0\le\delta_{\mathcal A}\le(1+C)\Delta$. Normalize each nonzero $\Theta_j$ as a conditional density, using $\widetilde\beta_j=\operatorname{Tr}\Theta_j$ as its label weight. Introduce an auxiliary retained qubit $R'$ in the same state $\omega=I_2/2$ in both hypotheses, and apply Theorem 190.1 to

$$
\widetilde\rho=\omega\otimes\rho,\qquad
\widetilde\sigma=\omega\otimes\theta,
\qquad K'=\mathbb C,\quad L'=V.
\tag{192.13}
$$

The common retained/core factor in that theorem is $\omega$; its conditional remainder is exactly $D(\rho\Vert\theta)=\delta_{\mathcal A}$, since $Z$ in (190.2) becomes $\omega\otimes\theta$. Use tolerance $t=a/\sqrt{1+C}$ and cap $H=(1+C)D_*$. Its grouping leaves $V$ untouched and changes only the label. Consequently its physical Kraus operators factor as $I_R\otimes(I_K\otimes|g(j)\rangle\langle j|)$ for the genuine retained $R$. The auxiliary roots cancel from its ordinary decoder, and tensoring with $\omega$ preserves trace norms. Therefore it gives

$$
\|\rho-\mathcal D_\theta(\rho_T)\|_1
\le t\sqrt{\delta_{\mathcal A}}\le a\sqrt\Delta.
$$

Labels with $\Theta_j=0$ have zero source weight and $ZS_j=0$; assign them to any existing cell. They do not change the tilted compressed reference, or the original compressed reference restricted to $Z$. Lemma 192.1 transfers the error bound to the actual $\mathcal D_\sigma$ on the actual $\rho_T$. Although $B$ may act on $R$, no tilt is implemented as a physical operation: it only selects the label partition. Equations (192.4)–(192.6) prove all remaining physical and entropy claims with the original reference.

For an explicit sufficient bound, let $N_FN_S$ be (190.4) evaluated at tolerance $t$, cap $H$, $d=4k$, and $\ell=2k$. The physical environment dimension is at most

$$
k\min\{n,N_FN_S\}.
\tag{192.14}
$$

Here $4k$ is the theorem's dimension of $R'\otimes L'$; the actual retained $R$ is removed from the environment dimension. At $\Delta=0$, (192.8) and (192.11) give $\delta_{\mathcal A}=0$ and $\rho=\theta$; one cell decodes exactly by (192.9). This includes singular joint matrices and singular $P$. $\square$

**推论 192.3 (Retained-loss ratio and conditional strict-margin transfer).** The simpler hypothesis $D(P\Vert Q)\le C\Delta$ suffices, since $D(r_0\Vert s_0)\ge0$. It is also obtained by choosing only the scalar subalgebra, whose optimized tilt is $B=I$. The full commutant gives the strongest subtraction within the tilt class of Lemma 192.1.

Fix $\eta>0$ and $0<a<\sqrt{6+\eta}-\sqrt{6+\eta/2}$. If an actual pair satisfying the budget hypothesis has $e^2>(6+\eta)\Delta>0$, then $e\le2$ implies $\Delta<2/3$. Apply Theorem 192.2 with $D_*=2/3$. Contractivity and reverse transitivity give $e_T:=\|\rho_T-Y_T\|_1\ge e-q>\sqrt{6+\eta/2}\sqrt\Delta>0$. Supported Petz equality for the compressed partial trace rules out $\Delta_T=0$. Hence

$$
0<\Delta_T\le\Delta,\qquad e_T^2/\Delta_T>6+\eta/2.
\tag{192.15}
$$

This is a conditional implication. In particular, at fixed $a,D_*,k$, any sequence requiring unbounded grouping dimension cannot stay within a fixed finite upper bound on $[D(P\Vert Q)-D(r_0\Vert s_0)]/\Delta$ at positive loss. The theorem does not assert that this ratio bound is necessary for an individual successful grouping, or that any strict-margin seed exists.

## 193. Same-Q residual compactness and exact obstructions to absolute-reference grouping

The finite partition below applies to actual residuals at the loss scale. Its output alone is not a decoder estimate. Throughout, the pair and ordinary decoder are those of §192; additional hypotheses are stated where used.

**True loss before and after label erasure.** For arbitrary $q_j$, first trace out $K$ while retaining the original label, then erase that label. Direct-sum logarithms give

$$
\begin{aligned}
\Delta&=I+E,\\
I&=\sum_j\alpha_j\bigl[D(\rho_j\Vert\sigma_j)-D(p_j\Vert q_j)\bigr]\ge0,\\
E&=D(\alpha\Vert\beta)+\sum_j\alpha_jD(p_j\Vert q_j)-D(P\Vert Q)\ge0.
\end{aligned}
\tag{193.1}
$$

Both are actual data-processing defects, also for supported singular states. In particular $D(\alpha\Vert\beta)\le\Delta$ does not follow when the $q_j$ differ. For $K=\mathbb C$, take $\rho_j=\sigma_j=|j\rangle\langle j|$ on a retained qubit, $\alpha=(3/4,1/4)$ and $\beta=(1/2,1/2)$. Then $Q=I_2/2$, $\Delta=0$, $D(\alpha\Vert\beta)>0$, and the physical return weights are $\gamma=\alpha$. Replacing the two projectors by $\operatorname{diag}(1-\nu,\nu)$ and $\operatorname{diag}(\nu,1-\nu)$ gives faithful pairs with the same positive classical divergence and $\Delta\to0$. Thus faithfulness does not supply the missing likelihood budget. This does not conflict with the separate sufficient hypothesis of Theorem 192.2.

**命题 193.1 (Finite partition of same-Q physical residuals).** Assume $q_j=Q$ for every reference label, with $Q>0$ on its actual rank-two retained support. Define the CPTP conditional return maps

$$
\mathcal R_j(x)=\sqrt{\sigma_j}(Q^{-1/2}xQ^{-1/2}\otimes I_K)\sqrt{\sigma_j},
\quad F_j=\frac{\alpha_j\rho_j-\beta_j\mathcal R_j(P)}{\beta_j}.
\tag{193.2}
$$

They are trace preserving because $\operatorname{Tr}_K\sigma_j=Q$; in particular each $\mathcal R_j(P)$ is a density. Fix $D_*,z>0$. For $0<\Delta\le D_*$ there are a partition and Hermitian representatives $f_b$ such that

$$
\sum_j\beta_j\|F_j-f_{g(j)}\|_1\le z\sqrt\Delta.
\tag{193.3}
$$

One sufficient bound on its number of cells is

$$
\begin{gathered}
C_0=8+2\sqrt2,\quad d=2k,\quad
J=\max\{3,\exp(1+6\sqrt{D_*}/z)\},\quad U=3J(C_0+4)/z,\\
N=1+\left\lceil(1+6U/z)^{d^2}\right\rceil.
\end{gathered}
\tag{193.4}
$$

This is independent of all spectral minima, probabilities, label counts and positive loss scales. Refinement preserves (193.3) with inherited representatives.

*Proof.* Put $\ell_j=\alpha_j/\beta_j$, $\delta_j=D(\rho_j\Vert\sigma_j)-D(p_j\Vert Q)$, $c=D(\alpha\Vert\beta)$ and $\chi=\sum_j\alpha_jD(p_j\Vert P)$. Subtracting the retained logarithm gives the exact three-budget identity

$$
\Delta=\sum_j\alpha_j\delta_j+c+\chi.
\tag{193.5}
$$

All terms are nonnegative. The supported retained-qubit estimate with constant $C_0$, conditional Pinsker, and the elementary convexity bound for $h(\ell)=\ell\log\ell-\ell+1$ give

$$
\|\rho_j-\mathcal R_j(p_j)\|_1^2\le C_0\delta_j,
\quad \sum_j\alpha_j\|p_j-P\|_1^2\le2\chi,
\quad (\ell-1)^2\le2Jh(\ell)\quad(0\le\ell\le J),
\quad \sum_j\beta_jh(\ell_j)=c.
$$

The first inequality is the existing supported ordinary rank-at-most-two estimate, not a rotated recovery bound. For the third, $h''(\ell)=1/\ell\ge1/J$ on $(0,J]$, with $h(1)=h'(1)=0$; the endpoint follows by continuity. Contractivity of $\mathcal R_j$ gives

$$
\|F_j\|_1\le|\ell_j-1|
+\ell_j\|\rho_j-\mathcal R_j(p_j)\|_1
+\ell_j\|p_j-P\|_1.
$$

On $\ell_j\le J$, Minkowski in scalar $L^2(\beta)$ and $\ell_j^2\le J\ell_j$ bound its second-moment square root by $\sqrt{2Jc}+\sqrt{JC_0\sum_j\alpha_j\delta_j}+\sqrt{2J\chi}$. Cauchy–Schwarz in the three budgets proves

$$
\sum_{\ell_j\le J}\beta_j\|F_j\|_1^2\le J(C_0+4)\Delta.
\tag{193.6}
$$

For $\ell>J$, $\|F_j\|_1\le\ell_j+1\le2(\ell_j-1)$ and $h(\ell)\ge(\log J-1)(\ell-1)$. Replacing this tail by zero costs at most $2\Delta/(\log J-1)\le z\sqrt\Delta/3$. Among $\ell_j\le J$, the part with $\|F_j\|_1>U\sqrt\Delta$ costs at most $J(C_0+4)\sqrt\Delta/U=z\sqrt\Delta/3$ by (193.6). The remaining $F_j/\sqrt\Delta$ lie in the radius-$U$ trace-norm ball in the real $d^2$-dimensional Hermitian space. A maximal $z/3$-separated set covers it with at most $(1+6U/z)^{d^2}$ centers: the disjoint radius-$z/6$ balls about its centers lie in the radius-$(U+z/6)$ ball, so volume comparison proves the bound. Nearest-center assignment costs at most $z\sqrt\Delta/3$. Combining the two tails into one zero-representative cell proves the result.

At $\Delta=0$, (193.5) gives $\alpha=\beta$, $p_j=P$ and $\rho_j=\mathcal R_j(p_j)$ on every positive-source label, so $F_j=0$. Any physical grouping then decodes exactly, either directly from (192.5) or from $\Delta_T=0$ and supported equality. Zero-source terms in the budgets vanish; singular joint states and singular $P$ require no limiting argument. $\square$

**The exact additional decoder test.** For a cell write $\lambda_j=\beta_j/\beta_b$, $\bar\sigma_b=\sum_{j\in b}\lambda_j\sigma_j$, $A_j=\sqrt{\sigma_j}\bar\sigma_b^{-1/2}$, $H_j=\beta_jF_j$ and $H_b=\sum_{j\in b}H_j$. Set $B_b=(MY)_b-Y_{T,b}$. Then $\rho_{T,b}-Y_{T,b}=H_b+B_b$, and (192.5) gives the exact source error

$$
q=\sum_j\|H_j-\lambda_jA_j(H_b+B_b)A_j^*\|_1.
\tag{193.7}
$$

The partition (193.3) gives $\sum_j\|H_j-\lambda_jH_b\|_1\le2z\sqrt\Delta$: insert the representative in each cell and then its $\beta$-weighted mean. It does not control the conjugations or remove $B_b$.

For precision, choose $\Pi_b\le\operatorname{supp}\bar\sigma_b$, set $G_b=\Pi_bH_b\Pi_b$ and $E_b=H_b-G_b$, and suppose $\|(A_j-I)\Pi_b\|\le u$ on each cell. Hölder gives $\|A_jG_bA_j^*-G_b\|_1\le(2+u)u\|G_b\|_1$. The weighted identity $\sum_{j\in b}\lambda_jA_j^*A_j=\operatorname{supp}\bar\sigma_b$ gives

$$
\sum_{j\in b}\lambda_j\|A_jE_bA_j^*\|_1\le\|E_b\|_1.
$$

Indeed the map to the decoded direct sum is CPTP on this support; individual $A_j$ need not be contractions. Its scalar-weighted copies cost another $\|E_b\|_1$. The actual qubit bound gives $\sum_b\|G_b\|_1\le e\le\sqrt{C_0\Delta}$. Hence

$$
q\le[2z+(2+u)u\sqrt{C_0}]\sqrt\Delta
+2\sum_b\|E_b\|_1+\|\mathcal D_\sigma(B)\|_1,
\qquad \|\mathcal D_\sigma(B)\|_1\le\sum_b\|B_b\|_1.
\tag{193.8}
$$

Thus residual compactness is one ingredient; a bounded refinement must also control decoded reference action and benchmark drift. Theorem 192.2 supplies a different sufficient route under its stated entropy budget.

**命题 193.2 (Exact absolute-reference obstruction and its scope).** Fix $0<c<1/2$, $0<s<1$, $w=1-s$, and let $K=\mathbb C^2$, $\alpha=\beta=(1/2,1/2)$. Put $X=\operatorname{diag}(1,-1)$ on $K$, $\tau_0=I_2/2$, $\tau_\pm=\tau_0\pm cX$. For $0<\epsilon<1/2-c$ and $0<\nu<1$, take

$$
\begin{aligned}
\sigma_\pm&=(1-\nu)|0\rangle\langle0|\otimes\tau_0
+\nu|1\rangle\langle1|\otimes\tau_\pm,\\
\rho_\pm&=s|0\rangle\langle0|\otimes\tau_0
+w|1\rangle\langle1|\otimes(\tau_\pm+\epsilon X).
\end{aligned}
\tag{193.9}
$$

All matrices are faithful, $q_\pm=Q_\nu=\operatorname{diag}(1-\nu,\nu)$ has actual rank two, and $p_\pm=P_s=\operatorname{diag}(s,w)$. Direct diagonal root multiplication gives

$$
W_\pm=s|0\rangle\langle0|\otimes\tau_0+w|1\rangle\langle1|\otimes\tau_\pm,
\quad F_+=F_-=w\epsilon|1\rangle\langle1|\otimes X,
\quad \|\sigma_+-\sigma_-\|_1=4c\nu.
\tag{193.10}
$$

Group both labels. The actual mean reference is $Q_\nu\otimes\tau_0$, the grouped source is $s|0\rangle\langle0|\otimes\tau_0+w|1\rangle\langle1|\otimes(\tau_0+\epsilon X)$, and $Y_T=MY=P_s\otimes\tau_0$. Thus $B=0$ and the residual partition has zero error with one cell. On the rare retained block the actual decoder's conditional output is

$$
\sqrt{\tau_\pm}\tau_0^{-1/2}(\tau_0+\epsilon X)\tau_0^{-1/2}\sqrt{\tau_\pm}
=\tau_\pm+2\epsilon\tau_\pm X.
$$

Its difference from $\tau_\pm+\epsilon X$ is $\pm2c\epsilon I_2$. Including both physical label weights and the rare source weight proves the exact formula $q=4cw\epsilon$. The actual loss is

$$
\Delta=\frac w2\left[D(\tau_++\epsilon X\Vert\tau_+)
+D(\tau_-+\epsilon X\Vert\tau_-)\right],
\qquad \frac{\Delta}{\epsilon^2}\longrightarrow\frac{w}{2(1/4-c^2)}.
\tag{193.11}
$$

For the limit, write $h_p(t)=D(\operatorname{diag}(p+t,1-p-t)\Vert\operatorname{diag}(p,1-p))$. Then $h_p(0)=h_p'(0)=0$ and $h_p''(t)=1/[(p+t)(1-p-t)]$, so Taylor's integral formula proves (193.11) for $p=1/2\pm c$. In particular

$$
\frac q{\sqrt\Delta}\longrightarrow4c\sqrt{2w(1/4-c^2)}.
\tag{193.12}
$$

At $c=s=1/4$, $\Delta/\epsilon^2\to2$, $q/\sqrt\Delta\to3/(4\sqrt2)$, and $q^2/\Delta\to9/32$. Taking $\nu=\epsilon^4$ makes the reference difference $o(\Delta)$, while the one-cell decoder error is not $o(\sqrt\Delta)$.

There is also a density-level map obstruction. Replace both conditional references by their mean, obtaining $\widetilde\sigma$ and its decoder for the same grouping. Then

$$
\|\sigma-\widetilde\sigma\|_1=2c\nu,\qquad
\|\mathcal D_\sigma(Y_T)-\mathcal D_{\widetilde\sigma}(Y_T)\|_1=2cw.
\tag{193.13}
$$

For the actual compressed trace-zero residual $H_b=w\epsilon|1\rangle\langle1|\otimes X$, the decoder difference is exactly $4cw\epsilon=2c\|H_b\|_1$. These identities follow from the same diagonal decoder formula. They exhibit failure of uniform absolute-reference decoder continuity on densities, and failure of arbitrarily small loss-scale coefficients on these actual residuals.

The scope is exactly the criterion that merges these two labels on the strength of absolute reference closeness and residual agreement. A partition may keep them separate; that uses environment dimension four and decodes exactly. No impossibility of an adaptive bounded grouping follows. The relative-order discrepancy on the rare block is $2c$, independent of $\nu$. All source and return matrices here commute, $\Delta=D(\rho\Vert Y)$, and Pinsker bounds the score by two. More precisely $e=2w\epsilon$ and $e^2/\Delta\to8w(1/4-c^2)=9/8$ at $c=s=1/4$. These are the exact witness limits. $\square$

**A full-core spectral cutoff cannot replace the separated cutoff in §190.** This already fails with one label. Take $\sigma=Q_\nu\otimes\tau_0$ and $\rho=P_s\otimes(\tau_0+\epsilon X)$. Then $Y=P_s\otimes\tau_0$, $H=P_s\otimes\epsilon X$, and $\Delta=h_{1/2}(\epsilon)=2\epsilon^2+O(\epsilon^4)$, independently of $\nu$. For $\nu/2<\gamma<(1-\nu)/2$, the projection $\Pi=\mathbf1_{\sigma>\gamma}$ equals $|0\rangle\langle0|\otimes I_K$, so

$$
\|H-\Pi H\Pi\|_1=2w\epsilon,\qquad
\frac{\|H-\Pi H\Pi\|_1}{\sqrt\Delta}\longrightarrow\sqrt2\,w.
\tag{193.14}
$$

At $s=1/4$ the squared limit is $9/8$. One can choose $\nu$ below any proposed small cutoff. This disproves an arbitrarily small loss-scale coefficient from cutting the full reference spectrum. Section 190 cuts its separated auxiliary factor and budgets an actual relative-entropy remainder; it does not assert the false full-core statement. With one label the identity grouping is exact, so (193.14) is not a compression obstruction.

**Same Q still permits nonzero benchmark drift.** Let $Z_R,X_R,Z_K$ be Pauli matrices, $0<a,b<1$, and take equal source/reference label weights with

$$
\sigma_\pm=(I_4\pm aZ_R\otimes Z_K)/4,\qquad
\rho_+=\rho_-=(I_4+bX_R\otimes I_K)/4.
$$

Here $q_j=Q=I_2/2$, $P=(I_2+bX_R)/2$, and $v=\sqrt{1-a^2}$. For the one-cell grouping, multiplication of the diagonal roots gives

$$
MY=(I_4+bvX_R\otimes I_K)/4,\quad
Y_T=(I_4+bX_R\otimes I_K)/4,\quad
\|MY-Y_T\|_1=b(1-v)>0.
\tag{193.15}
$$

Reverse transport (192.5) still holds. The logarithm $\log\sigma_\pm$ has scalar part $-\log4+\tfrac12\log(1-a^2)$ and a multiple of $Z_R\otimes Z_K$, whose source expectation vanishes. Also $D(\rho_j\Vert I_4/4)=D(P\Vert I_2/2)$. Hence $\Delta=-\tfrac12\log(1-a^2)$. Anticommutation gives $e^2=a^2+b^2(1-v)^2$. At $a=3/5,b=1/4$, the drift is $1/20$ and $e^2=29/80$. The score is below six, since $\Delta>a^2/2$ and $e^2<3a^2$. This faithful fixture verifies why the $B_b$ term in (193.7) must be retained.

**引理 193.3 (Optional linear same-support relative-order estimate).** On a support of dimension $m\le d$, suppose $(1-\varepsilon)S\le T\le(1+\varepsilon)S$, $0<\varepsilon<1$, with $S$ positive definite there. Then

$$
\|\sqrt T\,S^{-1/2}-I\|\le v_d(\varepsilon),\qquad
v_d(\varepsilon)=\frac{\sqrt d\,\varepsilon\sqrt{1+\varepsilon}}{1-\varepsilon}.
\tag{193.16}
$$

*Proof.* Interpolate $S_t=S+t(T-S)$ and set $C_t=S_t^{-1/2}(T-S)S_t^{-1/2}$. The order assumptions imply $\|C_t\|\le\varepsilon/(1-t\varepsilon)$. The derivative $U_t=(d/dt)\sqrt{S_t}$ solves $\sqrt{S_t}U_t+U_t\sqrt{S_t}=T-S$. In an eigenbasis of $S_t$, with eigenvalues $\lambda_i>0$,

$$
(U_tS_t^{-1/2})_{ij}
=\frac{\sqrt{\lambda_i}}{\sqrt{\lambda_i}+\sqrt{\lambda_j}}(C_t)_{ij}.
$$

Thus $\|U_tS_t^{-1/2}\|\le\|U_tS_t^{-1/2}\|_F\le\|C_t\|_F\le\sqrt d\,\varepsilon/(1-t\varepsilon)$. Also $\|\sqrt{S_t}S^{-1/2}\|\le\sqrt{1+t\varepsilon}$. Integrating $U_tS^{-1/2}=(U_tS_t^{-1/2})(\sqrt{S_t}S^{-1/2})$ proves (193.16). All operations stay on the common support; no positive spectral floor is used. $\square$

For a reference cell satisfying $(1-\varepsilon)\bar\sigma_b\le\sigma_j\le(1+\varepsilon)\bar\sigma_b$, the supports coincide and $\|A_j\|\le\sqrt{1+\varepsilon}$. Therefore, for every supported Hermitian $X$,

$$
\sum_{j\in b}\lambda_j\|A_jXA_j^*-X\|_1
\le g_d(\varepsilon)\|X\|_1,\qquad
g_d(\varepsilon)=(1+\sqrt{1+\varepsilon})v_d(\varepsilon)=O_d(\varepsilon).
\tag{193.17}
$$

Insert $A_j-I$ in the two conjugation factors and use Hölder to prove this bound. In (193.8) it removes the spectral tails and replaces $(2+u)u$ by $g_{2k}(\varepsilon)$, while retaining $\|\mathcal D_\sigma(B)\|_1$. It supplies no finite uniform relative-order cover of arbitrary references: even $\operatorname{diag}(t,1-t)$ as $t\downarrow0$ escapes any finite cover by fixed multiplicative neighborhoods of densities. A center with a kernel cannot cover a faithful state under two-sided relative order, while finitely many faithful centers have a positive minimum eigenvalue. Nor does (193.16) control the change of a decoder on a benchmark density merely by controlling its action on a small residual. These are separate requirements.

**Sources, proof scope and handoff.** The positive theorem uses the latest owner argument in `owner-marginal-loss-comparability.txt`, including the optimized common-commutant tilt and equality of the two decoders on the actual grouped source. The same-Q partition and fixtures derive from `proof.txt`; the present text gives their proofs and exact scope rather than reproducing its working log. The inspected input SHA-256 values are respectively `4280bc6ab8d7a3ec2625615eaf14450c342d4e7acb1c3b711f7517fa096c1a62` and `45ebb0c430a350cbc40609776dc6436b8cf6bcabddc89b18312aeb93963aca28`. Theorem 190.1 is reused at the dev pin above; Continuation II there has 4,267 lines and ends in §191 and the append anchor. The retained-qubit constant in Proposition 193.1 is the existing supported ordinary estimate used in §168, also identified by the working proof at native pin `cc79bb363f1a6fb35ea597aa419415430412049b`; no new compilation is asserted. Other ingredients are Umegaki data processing, supported ordinary Petz equality, Pinsker, finite-dimensional conditional expectations, normed-space packing and the displayed matrix calculus. This is a repository-derived continuation with no literature-priority claim.

The supplied exact rational replay was run with `python3 -B ../exact_test.py` and passed its fixtures and rational entropy-limit bounds, including (193.12)–(193.15), singular conditional supports and a pure retained source. That finite replay is not a proof of the uniform theorems. The proofs of those theorems are given above with the stated reuse of Theorem 190.1 and the retained-qubit estimate. The independent audit `petz-same-q-relative-order-01a1da1d`, attempt 1, returned APPROVE for the same-Q partition, fixtures, retained-loss-ratio theorem and linear estimate, with their stated scopes. A separate focused review of Lemma 192.1 returned PASS, including singular tilts, zero tilted labels, actual-source decoder equality and the optimum within common-commutant tilts. These are ordinary-mathematical reviews; no new Lean verification is asserted.

The commutant-budget condition is sufficient, while the unrestricted bounded-core CQ grouping problem outside that condition remains outstanding. General coherent labels, unrestricted quantum environments, and the sharp ordinary finite-displacement assertion $C(2)=6$ remain outside this delivery. No score-above-six example or collective statistical-equivalence result is supplied. This appendix publishes the reviewed ordinary-mathematical results; the working inputs and pre-existing source bytes are preserved.

## 追加锚（本行以下为增补区）

## 194. Continuation III: collapse-stable grouping and the true product benchmark

The linked [Continuation III, §§195–200](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_III.md#195-an-affine-collapsing-family-separates-physical-grouping-from-exact-commutant-budgets) gives an explicit affine family whose bounded-cell exact common-commutant certificate fails while actual ordinary-Petz grouping stays uniformly finite through simultaneous retained/joint reference spectral collapse. It proves the finite-pole Gram estimate, weighted logarithmic Jensen decoder lemma and collapse-stable partition for common source conditionals and equal source/reference label weights near a sufficient reference. Under an additional uniform energy-tail condition it compares the true three-state product experiments with the recomputed benchmark; the affine family satisfies that condition. This navigation append preserves all existing claims. The unrestricted differing-conditional problem and the sharp constant-six assertion remain outstanding; any strict seed is still conditional.

## 追加锚（本行以下为增补区）
