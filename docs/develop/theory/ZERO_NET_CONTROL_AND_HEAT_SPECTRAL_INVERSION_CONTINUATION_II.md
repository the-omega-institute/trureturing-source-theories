# Zero-net control and heat spectral inversion, continuation II

Author: The Omega Institute
License: CC-BY-4.0

This volume continues [§76 of continuation I](ZERO_NET_CONTROL_AND_HEAT_SPECTRAL_INVERSION_CONTINUATION_I.md#76-finite-instrument-noise-margins-and-sharp-cyclic-port-sample-powers).
That manuscript already has 4,631 lines; its existing bytes, numbering,
source records and atoms are unchanged. This continuation publishes the
independently audited metric-cable extension, retaining the research
author's derivation and replay provenance. Statements below are ordinary
mathematical proofs and bounded exact checks; Lean/kernel verification
and frozen coverage remain pending in the existing request #1943.

## 77. Normalized coherent Kirchhoff cable ports and sharp short-time testing

Keep the literal isolated $A_m$ of §§73–75, with $m\geq2$, $d=m+1$,
and $D=d$ or $d+3\lceil\log_2(4m)\rceil$ in its actual distinct-boundary
tag lift. Its major vertices are $v_0,\ldots,v_D$; stage $i$ consists
of $v_{i-1}b_iv_i$ and $v_{i-1}a_iv_i$, each of two unit cables, and
there is one unit return cable $v_Dv_0$. All lengths, longitudinal
conductivities and heat-capacity densities are one. There are no added
leads, loops, vertex masses or potentials. Positive diamond orientation
is alternate forward, baseline backward. Face-flatness in the original
spanning-tree gauge gives transport $U$ on the first alternate chords
of original stages, identity on all other tree edges, tags and return,
and $U^m=I_f$, with known integer rank $f\geq1$.

On $\mathcal H=\bigoplus_e L^2((0,1);\mathbb C^f)$, let $H_U$ be the
nonnegative self-adjoint operator of the closed form
$\sum_e\int_e|\nabla_e u|^2$, with covariant continuity at vertices.
Its operator conditions are unit-coefficient Kirchhoff: covariant
continuity and zero sum of outward covariant derivatives. Thus
$E_U(t)=e^{-tH_U}$ satisfies $0\leq E_U(t)\leq I$.

Use the existing second alternate cable $e=(a_2,v_2)$, with coordinate
$x$ from $a_2$ to $v_2$. Its endpoint degrees are two and four;
$v_1,v_2$ both have degree four, also for $m=2$ and the tag lift. Fix

$$
w=\frac18,\quad I=[1/4,3/8],\quad J=[5/8,3/4],\quad
s=\sup J-\inf I=\frac12,\quad \mathrm{gap}=\inf J-\sup I=\frac14.
\tag{77.1}
$$

Put $\phi(u)=\sqrt{30}\,w^{-5/2}u(w-u)$ on $[0,w]$, zero elsewhere,
and let $\phi_I,\phi_J$ be its translates to $I,J$. If $P_x$ is parallel
transport from a fixed reference fibre inside this same cable, define

$$
(S\xi)(x)=\frac{\phi_I(x)+i\phi_J(x)}{\sqrt2}P_x\xi,\qquad
\rho_U=S(I_f/f)S^*,\qquad
y_n(t)=\operatorname{Tr}(\rho_UE_U(t)).
\tag{77.2}
$$

The state is zero on other cables. Direct integration gives
$\|\phi\|_2=1$, $\int|\phi'|^2=10/w^2=640=:c$ and
$(\int\phi)^2=5w/6$. Disjoint supports make $S$ an isometry, and its
compact interior support gives form energy $c|\xi|^2$. Hence $\rho_U$
is a genuine trace-one positive state and $y_n(t)\in[0,1]$ is an actual
binary-effect probability. In the source tree gauge $e$ has identity
transport, so this input is independent of the multiplicities $n$.
Coherent preparation using the actual $P_x$, and access to this effect,
are calibrated observation assumptions, as in (75.10); they are not
supplied by an untwisted thermal oracle or by a classical complex temperature.

**Lemma 77.1 (Signed path sum and positive shortest winding sums).**
For the preceding graph, Kirchhoff operator and cable, the vertexwise
heat kernel in parallel frames is

$$
K_U(t;x,y)=\mathbf1_{\mathrm{same\ edge}}P_{y\to x}g_t(x-y)
 +\sum_p\sigma(p)P(p)g_t(\lambda(p)),\quad
g_t(l)=\frac{e^{-l^2/(4t)}}{\sqrt{4\pi t}},\quad
\sigma(p)=\prod_{\text{vertex hits }v}
 \left(\frac2{\deg v}-\delta_{\mathrm{out,in}}\right).
\tag{77.3}
$$

The delta labels undirected incident cables, so it means reflection.
Initial and final partial lengths and endpoint scattering are included.
The series converges absolutely and uniformly in $x,y$ for fixed $t>0$.
Let $p_0$ be the least prime divisor of $m$ and $g=m/p_0$. For every
$1\leq r\leq g$, the shortest positive/negative winding routes from
$y$ to $x$ inside $e$ have lengths $4r+x-y$ and $4r-x+y$. Their total
scattering coefficients are the same positive rational $q_r$, with

$$
q_r\geq4^{-r},\qquad
q_r=(T^{2r-1})_{2,1}\frac2{\deg(v_1)},\quad
T_{j,k}=\begin{cases}2/\deg(v_j),&|j-k|=1,\\0,&\text{otherwise},\end{cases}
\quad 0\leq j,k\leq d.
\tag{77.4}
$$

In particular $q_1=1/4$, and $q_2=5/24$ when $2\leq g$. This is a
path-coefficient formula, not a replacement of cable diffusion by a chain.

*Proof.* KPS, arXiv:math-ph/0701009v1, §2, `standard:ee` and the magnetic
perturbation example, and §3, Corollary 3.4, `heatseries`/`weight:2`, give
(77.3) for local energy-independent scattering on graphs without tadpoles.
Our graph is finite, compact and simple. Diagonalizing $U$ reduces the
bundle case to those scalar magnetic cases. The factors at degrees two,
three and four are respectively $(1,0),(2/3,-1/3),(1/2,-1/2)$ for
transmission/reflection. Negative reflected routes must be retained.

The actual integral cycle basis gives, for return flow $\ell$, diamond
coordinates $k_i$, and original winding $h=\sum_{i\leq d}k_i$,

$$
\lambda\geq |\ell|+2\sum_{i\leq D}(|k_i|+|\ell-k_i|).
\tag{77.5}
$$

Thus $\ell\ne0$ costs at least $2D+1$; for $\ell=0$ it costs at least
$4\sum_i|k_i|\geq4|h|$. Closing a port route by its straight segment
and cancelling opposing partial traversals proves the same bound there.
Since $4r\leq2m<2D+1$, equality at closed length $4r$ forces zero
return and tag circulation, nonnegative original circulations of sum
$r$, and no traversal opposed to its net edge flow. This excludes every
immediate reflection, including at the initial/final hits. All shortest
amplitudes are positive transmissions. Reversal preserves their product.
Repeating the local stage-2 diamond gives $4^{-r}$.

A positive shortest route has $4r-1$ full edges from $v_2$ to $a_2$;
its partial lengths are $(1-y)+x$. Reversal gives the other formula.
Saturated routes move along positive alternate-forward or baseline-backward
two-edge branches of original stages. Their $2r-1$ major moves, and
last departure from $v_1$, give (77.4). Neighboring diamonds contribute;
the degree-three excursion through $v_0$ is included. At these $r$ the
rightmost original vertex cannot be reached: that needs $2d-3$ major
moves, hence $r\geq m$. Therefore the base/tag values of $q_r$ agree.

Any additional full edge costs at least one more unit. A same-endpoint
route of winding $\pm r$ needs at least $4r$ full edges, plus endpoint
distances at least $1/2$ on these packets. Higher winding costs at least
$4(r+1)-s$, and nonzero return flow at least $2D+1-s$. Net-zero return
excursions are already covered by (77.5). These gaps will bound the
entire remaining signed sum. $\square$

**Theorem 77.2 (Exact first-character length and signed coefficient).**
Let $n\ne n'$ be two nonnegative integer multiplicity vectors on the
$m$th roots, both of rank $f$, and use exactly (77.1)–(77.2). Set
$a=n-n'$, $B=\sum a_k^+=\sum a_k^-\leq f$ and
$\chi_h=\sum_k a_k\zeta_m^{hk}=A_h+iC_h$. The first positive $r$ with
$\chi_r\ne0$ is a proper divisor of $m$, with $r\leq\min(B,g)$.
Define

$$
\begin{aligned}
B_w(L,t)&=\int_0^w\int_0^w\phi(u)\phi(v)g_t(L+u+v)\,du\,dv,\\
b(L)&=\frac{240}{\sqrt\pi\,w^3L^4},\\
(L(a),d(a))&=\begin{cases}
(4r-s,-q_rC_rb(4r-s)/f),&C_r\ne0,\\
(4r-w,2q_rA_rb(4r-w)/f),&C_r=0.
\end{cases}
\end{aligned}
\tag{77.6}
$$

Then $d(a)\ne0$ and, for $\Delta y=y_n-y_{n'}$,

$$
\Delta y(t)\sim d(a)t^{7/2}e^{-L(a)^2/(4t)},\qquad
\lim_{t\downarrow0}-4t\log|\Delta y(t)|=L(a)^2.
\tag{77.7}
$$

More precisely, the complete shortest-route contribution at this character is

$$
f\Delta y(t)=2q_rA_rB_w(4r-w,t)
 +q_rC_r\{B_w(4r+\mathrm{gap},t)-B_w(4r-s,t)\}+R(t).
\tag{77.8}
$$

Here $R$ contains all other route classes. After also removing the
nonleading displayed terms, the remainder is
$O(t^{-1/2}e^{-(L(a)+w)^2/(4t)})$. The difference extends smoothly and
flatly to zero, so every derivative there vanishes.

*Proof.* Cyclotomic conjugacy identifies $\chi_h$ with a conjugate of
$\chi_{\gcd(m,h)}$, forcing the first $r$ to divide $m$. Vanishing
through $g$ kills all root orders $n\mid m$ via $h=m/n$, then every
conjugate, while equal rank kills the root one. Fourier inversion would
give $a=0$. Equality of the first $B$ power sums of the two rank-$B$
Jordan multisets gives equal characteristic polynomials by Newton
identities, proving $r\leq B$.

Write $h_n=\operatorname{tr}\langle\phi_J,K_U\phi_I\rangle$ in the
parallel cable frame. Expanding the relative phase $+i$ gives
$fy_n=(D_I+D_J)/2+\operatorname{Im}h_n$, where $D_I,D_J$ are the
unnormalized diagonal-window traces. From $I$ to $J$, positive winding
has $\chi_rg_t(4r+x-y)$ and negative winding has
$\overline{\chi_r}g_t(4r-x+y)$. The latter is shorter and its imaginary
part is $-C_r$. Each diagonal window contributes $2A_r$ times the same
corner integral; averaging the two windows adds no extra factor two.
This gives exactly (77.8), with all lower and zero characters cancelled.

The squared endpoint slope of $\phi$ is $30/w^3$. Substituting
$u=2tz/L$, $v=2tz'/L$ gives
$B_w(L,t)=b(L)t^{7/2}e^{-L^2/(4t)}(1+O(t))$; each endpoint integral
is $\int_0^\infty ze^{-z}dz=1$. Thus the endpoint factors/integrations
give $t^4$, the Gaussian gives $t^{-1/2}$, and the coefficient is
$8(30/w^3)/(\sqrt\pi L^4)$.

If $C_r\ne0$, $4r-s<4r-w$; otherwise the entire first-character
imaginary contribution vanishes and $A_r\ne0$. Lemma 77.1 makes every
remaining possibly nonzero contribution at least $L(a)+w$ long.
At full-edge count $n$ there are at most $2\cdot4^n$ routes, of length
at least $n$, and scalar amplitudes of magnitude at most one. Gaussian
decay gives the asserted signed tail bound and hence (77.7). Any fixed
number of time derivatives introduces only polynomial factors in length
and $1/t$, preserving Gaussian domination after the exact character
cancellations. This proves flatness of the difference; individual
$H^1$-profile readings need not have all derivatives at zero. $\square$

**Theorem 77.3 (Explicit common instrument-noise window).**
For fixed $m,f$ and all the states (77.2), put

$$
\begin{aligned}
r_f&=\max\{r:r\mid m,\ r<m,\ r\leq f\},& L_0&=4r_f-w,\\
h_m&=\varphi(\operatorname{lcm}(m,4))/2,&
\gamma&=\tfrac12(4f)^{-(h_m-1)},\\
\kappa&=\frac{30\gamma}{256fw^3(4g)^4 4^g},&
K&=\frac{10w}{3\kappa}\,4^{4g}(4g+2),\\
a_0&=57/256,&\tau&=\min\{1/64,a_0^5/(240K)\}.
\end{aligned}
\tag{77.9}
$$

These are positive rationals, and for every $n\ne n'$ and $0<t\leq\tau$,

$$
|y_n(t)-y_{n'}(t)|\geq
S(t):=\frac\kappa4 t^{7/2}e^{-L_0^2/(4t)}>0.
\tag{77.10}
$$

Nearest-candidate recovery works for total absolute probability error
strictly below $S(t)/2$, in particular at rational time $t=\tau$.
An effect calibration error of operator norm $\epsilon$ contributes
at most $\epsilon$; preparation error and other biases require the same
probability-unit budget. No efficient candidate search is asserted.

*Proof.* A nonzero $2A_r$ or $2C_r$ is a real algebraic integer in
$\mathbb Q(\zeta_{\operatorname{lcm}(m,4)})^+$. Every conjugate is at
most $4f$ in magnitude. Its nonzero integer norm gives magnitude at
least $(4f)^{-(h_m-1)}$, also in proper subfields and at $m=2$.
For $t\leq1/64$, restrict $B_w$ to $u,v\leq t/L$. Here $L\geq7/2$,
$\phi(u)\geq\sqrt{30}u/(2w^{3/2})$, and the extra exponent is at
most two. Since $e^2<8$,

$$
B_w(L,t)\geq\frac{30}{256\sqrt\pi w^3L^4}
 t^{7/2}e^{-L^2/(4t)}.
\tag{77.11}
$$

Using $q_r\geq4^{-r}$, $r\leq g$, and $L<4g$, the selected leading
term has magnitude at least
$\kappa t^{7/2}e^{-L(a)^2/(4t)}/\sqrt\pi$.
Each normalized route-character difference is at most two. The four
ordered lobe pairs have coherent coefficient magnitude $1/2$; together
with $(\int\phi)^2=5w/6$, the count $2\cdot4^n$ and the Gaussian
prefactor, the remaining absolute sum is at most

$$
\frac{10w}{3\sqrt\pi}t^{-1/2}
\sum_{n\geq0}4^n e^{-\max(n,L(a)+w)^2/(4t)}.
\tag{77.12}
$$

Since $4g\geq L(a)+w$, splitting at $4g$ and using
$4e^{-1/(4t)}\leq1/2$ bounds the sum by
$4^{4g}(4g+2)e^{-(L(a)+w)^2/(4t)}$. Relative to the leading lower
bound this is at most $Kt^{-4}e^{-a_0/t}$, where
$a_0=((7/2+w)^2-(7/2)^2)/4$. The inequality
$e^{-a_0/t}\leq120(t/a_0)^5$ makes this ratio at most one half on
$(0,\tau]$. Finally $L(a)\leq L_0$ and $\sqrt\pi<2$ prove (77.10).
The trace-one state proves the calibration estimate. $\square$

**Proposition 77.4 (Actual conductor witnesses and sharp separation).**
For a proper divisor $r\mid m$, put $n=m/r$ and
$H_j(k)=\mathbf1_{\{k\equiv j\pmod n\}}$, of rank $r$. The following
are actual diagonal flat sources on the unchanged graph and packets:

| Condition | Left versus right multiplicities | Pair rank | First $\chi_r$ | Length $L$ | Conductors |
| --- | --- | --- | --- | --- | --- |
| $n$ even | $H_0$ versus $H_{n/2}$ | $r$ | $2r$ | $4r-w$ | $r,2r$ |
| $n$ odd | $2H_0$ versus $H_1+H_{n-1}$ | $2r$ | $2r(1-\cos(2\pi/n))$ | $4r-w$ | $r,m$ |
| $n\geq3$ | $H_0$ versus $H_1$ | $r$ | $r(1-e^{2\pi i/n})$ | $4r-s$ | $r,m$ |

All earlier moments vanish. Common trivial padding to any rank $f$ at
least the pair rank preserves the difference and both conductors. All
three oriented leading coefficients $d$ are positive.

For the finite set $\mathcal P_{m,f}$ of rank-$f$ multiplicities define

$$
L_* =\max_{n\ne n'}L(n-n'),\qquad
D_* =\min_{L(n-n')=L_*}|d(n-n')|>0.
\tag{77.13}
$$

Then the exact minimum separation satisfies

$$
\min_{n\ne n'}|y_n(t)-y_{n'}(t)|\sim
D_*t^{7/2}e^{-L_*^2/(4t)}.
\tag{77.14}
$$

In particular $L_*=4g-w$ for even $m,f\geq g$ and for odd
$m,f\geq2g$, whereas $L_*=4g-s$ for odd $m,g\leq f<2g$.
More generally $L_*=4r_f-w$ if $m/r_f$ is even or $f\geq2r_f$.
Otherwise it is $4r_f-w$ or $4r_f-s$ according as an allowed integral
difference with first character $r_f$ and $C_{r_f}=0$ exists or not.
This is an exact finite cyclotomic feasibility test as in (76.10), not
a general closed formula for mixed low-rank moduli.

*Proof.* The Fourier sum of $H_j$ is zero unless $r$ divides the
frequency, when at $rh$ it is $r e^{2\pi i hj/n}$. The represented
conductor is $\operatorname{lcm}_{n_k>0}m/\gcd(m,k)$. Thus $H_0$ has
conductor $r$, $H_{n/2}$ has $2r$, and any $H_1$-containing source has
$m$. Each $U^m=I_f$ satisfies every original face word; tag and return
holonomies are identity. Theorem 77.2 gives the lengths and signs.
These are nonnegative integer spectra, not relaxed signed measures.

Finiteness and (77.7) prove (77.14): shorter $L$ gives exponentially
larger separation, and the smallest coefficient among longest pairs is
$D_*$. The bound $r\leq r_f$ and the first two witness rows give the
real cases. For odd $m$ at $r=g$, vanishing below $g$ kills every
Fourier root order greater than the least prime $p_0$. Thus the
integer vector has period $p_0$, repeated $g$ times. If its positive
mass is $<2g$, one period is $\delta_j-\delta_k$. Distinct odd-order
roots have distinct sines, so $C_g\ne0$. Smaller $r$ gives
$4r-w<4g-s$, and the third row at $r=g$ attains the bound. The same
row attains $4r_f-s$ in the remaining case; real-last-character
feasibility is exactly the alternative stated above.

For deterministic absolute error, any fixed fraction less than half
(77.14) is a uniform tolerance for small enough $t$. A midpoint of an
attaining pair defeats recovery at radius half its separation. In the
closed top cases the pair already has different conductors, so asking
only for conductor does not improve the exponential rate. No matching
general conductor-only rank prefactor is claimed. $\square$

**Theorem 77.5 (Sharp Bernoulli shots, including bounded-age stopping).**
For independent binary measurements of exactly (77.2), with fixed
$m,f$ and error target $0<\alpha<1/2$, the minimum required shot order is

$$
\Theta_\alpha\!\left(t^{-6}e^{L_*^2/(2t)}\right)
\quad(t\downarrow0).
\tag{77.15}
$$

It remains necessary for private randomized adaptive ages in $(0,t]$
and at most $N$ shots, including history-based stopping, censor markers
and terminal padding. It concerns exact multiplicity classification;
the same lower exponential rate applies to conductor classification
in the closed cases of Proposition 77.4.

*Proof.* Finite form energy and the spectral theorem give, uniformly
over this finite candidate set,

$$
1-y_n(t)=ct+o(t),\qquad 1-y_n(t)\leq ct\quad(t>0),\qquad c=640.
\tag{77.16}
$$

Thus variance is comparable to $t$ for sufficiently small common $t$.
For any valid separation lower bound $S_t$, Bernstein and nearest-candidate
decoding give error at most $\alpha$ when

$$
N\geq\frac{8ct+4S_t/3}{S_t^2}\log(2/\alpha).
\tag{77.17}
$$

No union bound is needed: mean error $<S_t/2$ suffices. Taking $S_t$
as half the right side of (77.14) gives the upper order in (77.15).
For an attaining pair write $\delta(t)\sim d\,t^{7/2}e^{-L_*^2/(4t)}$.
Both failure probabilities are $\sim ct$ and $\delta=o(t)$, so

$$
\operatorname{KL}(\operatorname{Ber}(y_1)\Vert\operatorname{Ber}(y_2))
\sim\frac{\delta(t)^2}{2ct}
\sim\frac{d^2}{2c}t^6e^{-L_*^2/(2t)}.
\tag{77.18}
$$

Binary data processing for both errors at most $\alpha$ requires total
KL at least $(1-2\alpha)\log((1-\alpha)/\alpha)>0$.
For adaptive ages, the same pair's one-shot KL at $u\leq t$ is bounded
by a constant times $u^6e^{-L_*^2/(2u)}$, increasing in $u$. Conditional
KL adds at most $N$ such bounds. Include the private seed and selected
ages in the transcript. At a common observed prefix, a history-based
stop, censor marker or padding is the identical source-independent
kernel, contributing zero further conditional KL. Censoring an already
measured bit is data processing of that shot. This proves the stated
stopping/censoring branch, not a lower bound for unlimited or arbitrarily
old shots or for censor information depending on an unobserved source.
Fixed age $t$ attains the order. $\square$

### 77.6. Sources, audit corrections, replay and formalization boundary

The graph, face-flat cyclic presentation and integer-character arithmetic
come from §§73–76 and their existing authors. The cable author's research
pin is `11b49336a1af7d080800594ea9c7361f8baa0bbd`; that pin contains
§§73–75, not §76. Its exact main manuscript SHA-256 is
`d241a39dbdbd2fca40b751f89b613dde5fba08089cd3e650c4e807d470dc90c4`.
The supplied discrete quantitative proof records its own earlier pin
`2d094fc83ee81b573a4d462a0dea28b780aa6316`, and was subsequently
published as §76. This append uses current publication base
`9d97fe29dee55daedbdc8f76733a2037dbcd2473`, preserving the earlier bytes.

The [original cable derivation](../../../replay/hodge-cable-77/author/cable-heat-proof.txt)
and [independent audit](../../../replay/hodge-cable-77/audit/audit.txt)
are retained verbatim with hashes. The audited final proof SHA-256 is
`b223ea8ab60228faa86d1d202b27e1d58d418c7f1488956459801b72941061de`.
The initial live-checkout provenance mismatch was corrected to exact
pinned blobs; the shortest-route assertion is restricted to $r\leq g$,
and smooth flatness is asserted for differences. The author and auditor
worked in separate serial research contexts of the same agent family;
this publication adaptation supplies no additional external reviewer,
Pro consensus, priority certification or Lean/kernel acceptance.
Existing source attribution remains The Omega Institute/CC-BY-4.0.

The continuum input (77.3) is `literature-attested` by Kostrykin,
Potthoff and Schrader, [Heat kernels on metric graphs and a trace formula,
arXiv:math-ph/0701009v1](https://arxiv.org/abs/math-ph/0701009v1), at the
precise conditions stated in Lemma 77.1. The auditor independently
retrieved its original source and verified the decompressed TeX SHA-256
`b1f3f3658ebca4eedc5d627957600b9093c76a80b9716422f1ee2d948aefa3ad`.
The fixed-packet coefficients, lengths, normalized observation and testing
transfer here are `repo-derived`, with classical Laplace, cyclotomic,
Bernstein and KL ingredients attributed as such. No literature-wide
novelty claim is made.

Run `python3 replay/hodge-cable-77/check_exact.py` and
`python3 replay/hodge-cable-77/independent_replay.py`. The portable author
adaptation checks signed scattering on 12 literal base/tag graphs and
147 actual conductor witnesses. The independent implementation imports
neither author mathematical helpers nor the prior replay: it checks
all 58 base/tag graphs for $m=2,\ldots,30$, every $r\leq g$ in both
directions, 166,738 exact candidate pairs for $m=2,\ldots,12$ and
$f=1,2,3$, and 116 rational-time constant instances. Its largest frontier
is 511 states; these are single-thread standard-library calculations.
The [provenance and expected outputs](../../../replay/hodge-cable-77/provenance.json)
distinguish retained originals from publication adaptations. Finite
checks corroborate the written universal proofs, including the infinite
signed tail; they do not fit sampled heat-kernel differences.

This result concerns one fixed distributed coherent input and binary
effect on the isolated cyclic gadget. It gives a common sufficiently
small positive time, not injectivity at every positive algebraic cable
time or a finite nonzero cable Taylor jet. It gives no untwisted topology
oracle, bridge/free-product tuple inference, arbitrary connection-noise
promise, unrestricted profile/observable optimality, full quantum-output
bound, CSS distance improvement or LDPC assertion. The earlier finite
graph results remain unchanged. Exact scoped formalization, with reuse
of existing results first, remains pending in the existing
[request #1943](https://github.com/the-omega-institute/trureturing-requests/issues/1943).

## 追加锚（本行以下为增补区）
