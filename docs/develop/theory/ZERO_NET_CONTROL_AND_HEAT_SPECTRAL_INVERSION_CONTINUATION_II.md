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

## 78. Same-cable heat to a true two-endpoint boundary response

This append publishes the independently approved heat-to-boundary interface
on the literal physical family of §77. It preserves every preceding byte,
atom, number and source license. The original derivation and audit are
retained [verbatim](../../../replay/heat-dn-78/author/proof.txt) with the
[auditor's approval and precise limits](../../../replay/heat-dn-78/audit/audit.txt).
The author worked at Theory `2fba20d035998416ada971aa25f377d643cbb477`;
the audit checked the same §77 bytes at that pin and
`a5694b06959bfc1b95b12ff16f1b7d632046e70b`. The publication base is
`9976642fad2531bc046baba01687525593c16a75`. These are ordinary proofs
and exact bounded replay, with formalization pending in request #1943.

### 78.1. Physical model, boundary frame and normal convention

Keep all of §77: every integer $m\geq2$, known finite rank $f\geq1$,
$d=m+1$, $D=d$ or the actual tag lift $D=d+3\lceil\log_2(4m)\rceil$,
major vertices $v_0,\ldots,v_D$, the unit paths
$v_{i-1}b_iv_i$ and $v_{i-1}a_iv_i$, and unit return $v_Dv_0$.
Conductivities and heat capacities are one; there are no leads, new
loops, vertex masses or potentials. The nonnegative self-adjoint
$H_U$ has covariant continuity and Kirchhoff derivative sums. In the
source gauge, transport $v_{i-1}\to a_i$ is $U$ at original stages,
identity otherwise, and every other edge transport is identity.
Here $U^m=I_f$, and its nonnegative integral root multiplicities
$n_j$ sum to $f$. Let $\zeta_m=e^{2\pi i/m}$.

The observed cable remains $e=(a_2,v_2)$, with coordinate from $a_2$
to $v_2$ and identity transport. Its physical endpoint degrees are
$2,4$. Remove only its open interior analytically to obtain the
connected complement $G^o$, with ordered boundary $B=(a_2,v_2)$
and complementary degrees $1,3$. This is a decomposition of the
unchanged experiment. The parallel frame along $e$ identifies the
two boundary fibres. The remaining gauge is the *same* $V\in U(f)$
at both endpoints, not independent endpoint gauges.

For $k>0$, let $\Lambda_U(k)$ be the positive variational DN map
for $-\nabla^2+k^2$ on $G^o$, with Kirchhoff conditions away from
$B$. The normals point out of the domain: on a coordinate interval
they are $(-u'(0),u'(1))$. They are the negatives of derivatives
pointing from the boundary into incident cables. Equivalently its
quadratic form minimizes $\sum\int(|\nabla u|^2+k^2|u|^2)$ at fixed
boundary values. Set

$$
E=k\begin{pmatrix}\coth k&-\operatorname{csch}k\\-\operatorname{csch}k&\coth k\end{pmatrix},\quad
b_0(x)=\frac{\sinh(k(1-x))}{\sinh k},\quad
b_1(x)=\frac{\sinh(kx)}{\sinh k},\quad
C_U=(E\otimes I_f+\Lambda_U)^{-1}.
\tag{78.1}
$$

**Theorem 78.1 (Exact continuous boundary reduction).** For all the
preceding parameters, the restriction of $(H_U+k^2)^{-1}$ to $e$ has kernel

$$
G_U(k;x,y)=G_D(k;x,y)I_f+\sum_{i,j=0}^1b_i(x)(C_U)_{ij}b_j(y),\qquad
G_D=\frac{\sinh(k\min(x,y))\sinh(k(1-\max(x,y)))}{k\sinh k}.
\tag{78.2}
$$

For an oriented edge $u\to v$ with transport $T$, assemble the
following block at $u,v$ in a $(3D+1)f$ vertex matrix:

$$
k\begin{pmatrix}\coth k\,I_f&-\operatorname{csch}k\,T^*\\
-\operatorname{csch}k\,T&\coth k\,I_f\end{pmatrix}.
\tag{78.3}
$$

Writing $Q^o$ for the assembly on $G^o$ and $I$ for its interior
vertices, all required blocks are invertible and

$$
\Lambda_U=Q^o_{BB}-Q^o_{BI}(Q^o_{II})^{-1}Q^o_{IB}.
\tag{78.4}
$$

The $B$ block of the inverse assembly on the full graph is $C_U$.
Diagonalizing $U$ reduces (78.4) to the $m$ known scalar matrices
$\Lambda_{\zeta_m^j}(k)$, repeated $n_j$ times. Their entries divided
by $k$ are rational functions of $e^{-k}$ over $\mathbb Q(\zeta_m)$.

*Proof.* The homogeneous interval solution is $b_0h_0+b_1h_1$ in
parallel frames. Its outward derivatives and energy give (78.3).
Minimization over interior traces gives (78.4); strict positivity
of the continuous energy at $k>0$ proves invertibility. Adding $e$
adds $E\otimes I_f$ at $BB$, and block inversion gives $C_U$.
For forcing $j$ supported on $e$, write $u=u_D+bh$. The Dirichlet
solution's outward normal vector is $-\int b(y)j(y)\,dy$; Kirchhoff
matching therefore gives $(E+\Lambda)h=\int b(y)j(y)\,dy$, with the
fibre identity understood. This proves (78.2), including its sign.
The coefficients in (78.3) are $k$ times rational functions of
$e^{-k}$ and all transports are powers of $U$, proving the last
claim. These are spectral-parameter-dependent interval matrices,
not a discrete heat generator; no cable eigenvalues are discarded.
$\square$

For the original $s=(\phi_I+i\phi_J)/\sqrt2$, put
$v_j=\int b_j(x)s(x)\,dx$ and
$\overline C_{ij}=f^{-1}\operatorname{tr}(C_U)_{ij}$. The spectral
theorem and (78.2) give exactly

$$
\int_0^\infty e^{-k^2t}y_n(t)\,dt
=\langle s,G_Ds\rangle+v^*\overline C_n v.
\tag{78.5}
$$

The integral is bounded by $k^{-2}$. At one $k$ this scalar is one
quadratic form of $\overline C$, not an entire boundary matrix.

### 78.2. A signed coefficient and one explicitly resolving energy

**Lemma 78.2 (Uniform signed boundary coefficient and root gap).**
For every $m,f$ and base/tag graph above, whenever $e^{-k}\leq1/4$,

$$
\left\|-e^{3k}\frac{(\Lambda_U(k))_{10}}k-U^{-1}\right\|
\leq128e^{-k}.
\tag{78.6}
$$

In particular the left expression without the subtraction tends to
$U^{-1}$. Define

$$
\delta_m=2\sin(\pi/m),\quad k_0=\log(1024/\delta_m),\quad
\Delta_B=\frac{\delta_m}{4}k_0e^{-3k_0},\qquad
d_B([L],[L'])=\min_{V\in U(f)}\|L-(I_2\otimes V)L'(I_2\otimes V^*)\|.
\tag{78.7}
$$

Every two different rank-$f$ integral multiplicity vectors satisfy
$d_B([\Lambda_n(k_0)],[\Lambda_{n'}(k_0)])\geq\Delta_B>0$.

*Proof.* Put $c=\coth k$, $s_k=\operatorname{csch}k$ and
$\rho=s_k/c$. Let $A$ be the transported adjacency of $G^o$ in
(78.3)'s convention and $D_v$ its degree matrix. The normalized
adjacency is a self-adjoint contraction: sum
$2\operatorname{Re}\langle x_u,T^*x_v\rangle\leq\|x_u\|^2+\|x_v\|^2$
over the edges. Its interior compression $Q$ is a contraction.
For $P=A_{BI}D_I^{-1/2}$, $\|P\|^2\leq3$, using the actual
complementary degrees $1,3$. Since there is no edge within $B$,

$$
\Lambda_U/k=cD_B-\frac{s_k^2}{c}P(I-\rho Q)^{-1}P^*.
\tag{78.8}
$$

There is no common interior neighbor of the endpoints. The first
nonzero off-diagonal Neumann term has the unique length-three path
$a_2\to v_1\to b_2\to v_2$, transport $U^{-1}$ and interior degrees
$4,2$. Its $(10)$ entry is $-s_k^3U^{-1}/(8c^2)$. The remaining
terms have norm at most $3s_k^4/[c^3(1-\rho)]$. For $q=e^{-k}\leq1/4$,

$$
\frac{e^{3k}s_k^3}{8c^2}=\frac1{(1-q^2)(1+q^2)^2},\qquad
\left|\frac1{(1-q^2)(1+q^2)^2}-1\right|\leq q^2,
$$

and $\rho\leq1/2$ gives

$$
e^{3k}\frac{3s_k^4}{c^3(1-\rho)}
=\frac{48q}{(1-q^2)(1+q^2)^3(1-\rho)}\leq\frac{1536}{15}q.
$$

This proves (78.6), with no assumption that reflected routes have
positive sign. Two unitaries supported on the $m$th roots, with
different root multiplicities, have distance at least $\delta_m/2$
after any conjugation. Otherwise the straight perturbation path
stays in the resolvent set on the circles of radius $\delta_m/2$
around the roots, by the initial normal resolvent bound and a
Neumann series. Riesz projection ranks cannot change along this
path, a contradiction. The path itself need not remain normal.
At $k_0$ each error in (78.6) is at most $\delta_m/8$.
The triangle inequality on the $(10)$ blocks, followed by scaling
by $k_0e^{-3k_0}$, gives the stated $\Delta_B$. Compactness of
$U(f)$ gives the quotient minimum. $\square$

**Theorem 78.3 (True DN information under the original finite prior).**
Fix $m,f$, either prescribed graph and the calibrated $+i$ preparation
of (77.2). For the unknown $n$, the following determine one another:
the whole $y_n(t)$ for $t>0$; a single $y_n(t_0)$ at any
$0<t_0\leq\tau$ of (77.9); $n$; $[\Lambda_n(k_0)]$ under (78.7);
and the whole complementary DN curve under the same fibre gauge.

*Proof.* The implications from the heat data to $n$ are precisely
Theorem 77.2 and Corollary 77.3, with their integral arithmetic,
packet endpoints and signed Kirchhoff path sum. Given $n$, the
entire original operator and input are fixed up to common unitary
gauge, hence so are the heat curve and (78.4). Conversely Lemma
78.2 determines $n$ from the true DN matrix at $k_0$ or its full
curve. This is finite-prior inference, not generic recovery from
one quadratic resolvent value. $\square$

**Corollary 78.4 (Matching bounded-age DN shot order).** For fixed
$m,f$, $\alpha\in(0,1/2)$ and resolving accuracy
$0<\epsilon_B<\Delta_B/2$, uniformly over the finite family, the
necessary and sufficient number of original Bernoulli shots for
quotient DN error at most $\epsilon_B$ at $k_0$, with failure at
most $\alpha$, is

$$
\Theta_{m,f,\alpha,\epsilon_B}
\left(t^{-6}\exp\!\left(\frac{L_*^2}{2t}\right)\right),\qquad t\downarrow0.
\tag{78.9}
$$

Here $L_*,D_*$ are the attaining constants of §77. The lower bound
includes its source-independent private adaptive ages $\leq t$,
at most $N$ shots, and its specified stopping/censoring branch.

*Proof.* Use §77's nearest-probability classifier and output the
exact candidate (78.4). The minimum separation is
$D_*t^{7/2}e^{-L_*^2/(4t)}(1+o(1))$, and the Bernoulli variance is
$640t+o(t)$, giving (78.9) by the same Bernstein bound.
Conversely (78.7) makes the $\epsilon_B$ target balls disjoint;
a successful DN estimator therefore classifies $n$. Apply §77's
attaining-pair conditional KL and adaptive transcript lower bound.
No constant-variance model is substituted. $\square$

The original first unequal integral character obeys
$r\mid m$, $r<m$, $r\leq\min(f,m/p_0)$, with $p_0$ the least
prime divisor. For the oriented coefficient of (77.6), the pair
length is $L=4r-1/2$ if $\operatorname{Im}\chi_r\ne0$, otherwise
$L=4r-1/8$; $q_r\geq4^{-r}$, $q_1=1/4$ and $q_2=5/24$ when
applicable. These fixed geometry and arithmetic restrictions are
inherited intact. A fixed instrument bias must still fit the
probability separation budget of (77.10), for example less than
half the separation for nearest-candidate recovery. More shots
do not remove fixed bias. Coherent preparation and access to the
positive heat effect remain physical observation assumptions.

Within the finite flat-source promise this supplies the *true*
signed boundary response for downstream complement analysis.
Its model-predicted meromorphic continuation follows from (78.4).
This asserts neither stable analytic continuation of arbitrary
noisy functions nor recovery of arbitrary individual interior
eigenfunction derivatives.

### 78.3. A separate physically realized spectral-frequency experiment

**Proposition 78.5 (Discarded exponential ages).** Independently
choose $T$ with density $k^2e^{-k^2T}$, perform the original binary
heat measurement and discard $T$. The ordinary bit probability is

$$
z_n(k)=k^2\int_0^\infty e^{-k^2t}y_n(t)\,dt
=\frac1f\operatorname{tr}S^*[k^2(H_U+k^2)^{-1}]S\in[0,1].
\tag{78.10}
$$

For a pair with leading coefficient $d(a)$ and length $L(a)$ in
§77, set $e(a)=d(a)\sqrt\pi L(a)^4/16$. With $m,f$ fixed,

$$
z_n-z_{n'}\sim e(a)k^{-3}e^{-L(a)k},\quad
1-z_n\sim640/k^2,\quad
\min_{n\ne n'}|z_n-z_{n'}|\sim E_*k^{-3}e^{-L_*k},\quad
E_*=D_*\sqrt\pi L_*^4/16.
\tag{78.11}
$$

At fixed $k$, independent discarded-age bits have sharp classification,
and resolving-DN, shot order $\Theta_\alpha(k^4e^{2L_*k})$ as
$k\to\infty$ (with the same fixed finite model and accuracy).

*Proof.* The resolvent effect in brackets is a positive contraction.
For $J_\phi(k)=\int_0^w\phi(u)e^{-ku}\,du$ and the endpoint convolution
$B_w(L,t)$ of §77, the scalar heat-resolvent identity gives exactly

$$
k^2\int_0^\infty e^{-k^2t}B_w(L,t)\,dt
=\frac{k}{2}J_\phi(k)^2e^{-kL}
\sim\frac{15}{w^3}k^{-3}e^{-kL},\qquad
J_\phi(k)\sim\sqrt{30}w^{-3/2}k^{-2}.
$$

Insert the three complete shortest-route terms of (77.8).
Their leading coefficients are
$e(a)=-15q_rC_r/(fw^3)$ when $C_r\ne0$, and
$e(a)=30q_rA_r/(fw^3)$ when $C_r=0$, in (77.6)'s notation.
The remaining small-time bound is a constant times
$t^{-1/2}e^{-(L+w)^2/(4t)}$; its transformed contribution is
$O(ke^{-(L+w)k})$. Beyond any fixed small time, bounded probability
differences contribute $O(e^{-c'k^2})$, as do the tails of the
finitely selected terms. Thus no infinite heat Taylor expansion
or signed-tail cancellation is assumed. Substitution $u=k^2t$,
$1-y_n(t)\leq640t$ and dominated convergence give the second
asymptotic. Finiteness gives the minimum in (78.11).
Bernstein with variance $\sim640/k^2$ proves the upper order;
for the attaining pair the Bernoulli KL is
$\sim e(a)^2k^{-4}e^{-2L_*k}/(2\cdot640)$, giving the lower order
by binary data processing. $\square$

This is a distinct experiment. Its lower bound does not cover
retained ages, adaptive frequencies, other preparations or
unrestricted age choices. The bounded-age lower bound (78.9)
is not applied to exponentially distributed ages.

### 78.4. Four normalized preparations and the actual higher-rank target

**Theorem 78.6 (Direct compliance tomography and scalar DN).** Use
four separate positive normalized preparations on the same cable:
$\phi_I$, $\phi_J$, $(\phi_I+\phi_J)/\sqrt2$, and the original
$(\phi_I+i\phi_J)/\sqrt2$, each mixed by $I_f/f$ in the parallel
fibre. Each preparation map is an isometry and each state has form
energy $640$. Let $p_l(t)$ denote its probability under $e^{-tH_U}$,
$\widehat p_l(k)=\int_0^\infty e^{-k^2t}p_l(t)\,dt$, and

$$
M_{ab}=\frac1f\operatorname{tr}\langle\phi_a,(H_U+k^2)^{-1}\phi_b\rangle,
\quad D_{ab}=\langle\phi_a,G_D\phi_b\rangle,\quad
W_{aj}=\int\phi_a(x)b_j(x)\,dx,\quad a,b\in\{I,J\}.
$$

The four real measurements give

$$
\begin{aligned}
M_{II}&=\widehat p_I,&M_{JJ}&=\widehat p_J,\\
\operatorname{Re}M_{IJ}&=\widehat p_R-(\widehat p_I+\widehat p_J)/2,&
\operatorname{Im}M_{IJ}&=(\widehat p_I+\widehat p_J)/2-\widehat p_+,
\end{aligned}
\tag{78.12}
$$

and, for every $k>0$,

$$
\overline C=W^{-1}(M-D)W^{-T},\qquad
\Lambda_{\rm eff}=\overline C^{-1}-E.
\tag{78.13}
$$

The actual packet matrix $W$ is invertible. For $f=1$, (78.13)
recovers the *true full* two-endpoint $\Lambda_U(k)$ directly,
without a finite cyclic prior. This scalar identity requires only
the known cable and calibrated profiles and a nonnegative
self-adjoint Kirchhoff complement. It does not assert that its
DN data identify every possible complement.

*Proof.* Disjoint normalized packet supports prove the state
claims. Polarization gives (78.12); in particular the $+i$ cross
term is $-\operatorname{Im}M_{IJ}$, consistent with (77.2).
Equation (78.2) gives $M-D=W\overline CW^T$. The symmetric translated
profile has centers $5/16,11/16$. Put

$$
A_\phi(k)=\int_{-w/2}^{w/2}\phi(u+w/2)\cosh(ku)\,du,\qquad
\mu=\int\phi=\sqrt{5w/6}.
$$

The odd sinh integral vanishes, so $W=\begin{pmatrix}a&b\\b&a\end{pmatrix}$
with $a>b>0$, and

$$
h:=\sigma_{\min}(W)=a-b
=A_\phi(k)\frac{\sinh(3k/16)}{\sinh(k/2)}>0,\qquad A_\phi(k)\geq\mu.
\tag{78.14}
$$

This is the actual endpoint geometry, not an unspecified separation
limit. On compact positive $k$ intervals it explicitly bounds the
inverse norm. At $f=1$, normalized fibre trace is the identity,
so $\overline C=C_U$ proves the true-DN assertion. $\square$

An exact packet integral, retaining the normalization, is

$$
J(k)=\int_0^w u(w-u)e^{-ku}\,du
=\frac{(kw-2)+(kw+2)e^{-kw}}{k^3},\qquad N_\phi=\sqrt{30}w^{-5/2}.
\tag{78.15}
$$

For a window with left endpoint $a$, its row is
$W_{a0}=N_\phi J(k)[e^{k(1-a)}-e^{-k(1-a-w)}]/(2\sinh k)$ and
$W_{a1}=N_\phi J(k)[e^{k(a+w)}-e^{-ka}]/(2\sinh k)$.
At $e^{-k/8}=1/2$, removing only the common nonzero scalar
$N_\phi J(k)/(2\sinh k)$ leaves
$\begin{pmatrix}2047/32&31/4\\31/4&2047/32\end{pmatrix}$,
with determinant $4128705/1024$. Replay retains that scalar
analytically; it does not substitute unnormalized packets.

**Proposition 78.7 (Explicit stability and a physical trace/inversion separation).**
On the specified base/tag graphs, uniformly in $D,f,U$,

$$
c_0I_2\leq\overline C\leq E^{-1},\quad
c_0=\frac1{5k\coth k},\quad \Lambda_{\rm eff}\geq0.
\tag{78.16}
$$

If each of the four $\widehat p$ values has error at most $\eta$,
and $\eta\leq c_0h^2/(6\sqrt2)$, then the reconstruction satisfies

$$
\|\widehat\Lambda_{\rm eff}-\Lambda_{\rm eff}\|
\leq\frac{6\sqrt2\eta}{h^2c_0^2}.
\tag{78.17}
$$

For $f>1$ under the cyclic promise, $p_j=n_j/f$ gives instead

$$
\overline C=\sum_jp_j(E+\Lambda_{\zeta_m^j})^{-1},\qquad
\Lambda_{\rm eff}=\left[\sum_jp_j(E+\Lambda_{\zeta_m^j})^{-1}\right]^{-1}-E.
\tag{78.18}
$$

It need not equal $f^{-1}\operatorname{tr}_f\Lambda_U$.
For the actual source $m=4,f=2,U=\operatorname{diag}(1,-1)$,
$e^{-k}=1/2$, their difference divided by $k$ is exactly

$$
\frac{\Lambda_{\rm eff}-f^{-1}\operatorname{tr}_f\Lambda_U}{k}
=\begin{pmatrix}
-280989748109680/51635949929232193&-401922260904544/51635949929232193\\
-401922260904544/51635949929232193&-227831696787104/13588407876113735
\end{pmatrix}\ne0.
\tag{78.19}
$$

*Proof.* Setting all interior vertex traces to zero in the
variational problem gives $0\leq\Lambda_U\leq3k\coth k\,I$,
using degrees $1,3$ and no direct $B$ edge. Also
$\|E\|=k\coth(k/2)\leq2k\coth k$. Inversion and the positive
normalized partial trace give (78.16). Four reading errors in
(78.12) give $\|\delta M\|\leq3\sqrt2\eta$, hence compliance
error at most $3\sqrt2\eta/h^2\leq c_0/2$. The perturbed inverse
has norm at most $2/c_0$; the inverse-difference identity gives
(78.17). Diagonalization proves (78.18). Exact Schur elimination
(78.3)–(78.4), independently replayed on this physical flat source,
gives (78.19). Thus partial trace and inversion do not commute.
The full higher-rank DN class in Theorem 78.3 is recovered through
finite-model classification, not by treating (78.18) as a traced
true admittance. $\square$

The numerical constants (78.16)–(78.17) use this graph's degree
bound; the scalar exact identity has the broader complement scope
stated above. Dependence on $k$ and the packet geometry is essential,
so no uniform high-frequency conditioning is asserted.
A physical upper design chooses independent exponential ages for
each preparation, discards them, and estimates the ordinary bit
means $r_l=k^2\widehat p_l$. For $N$ shots per preparation, a
Hoeffding union bound gives failure at most $8e^{-2N\beta^2}$
for four errors at most $\beta$, so take $\eta=\beta/k^2$ in
(78.17). A cutoff $T_{\max}$ adds at most
$e^{-k^2T_{\max}}/k^2$ bias per Laplace reading. This is an
attainable upper design, not a sharp lower bound for retained
ages or this unbounded-age experiment. Four preparations are
four distinct physical experiments, not four readings of the
original single preparation.

### 78.5. Unknown phase handedness and invisible modes

**Proposition 78.8 (Realizable all-age sign ambiguity).** If the
coherent preparation phase is known only up to
$s\in\{+1,-1\}$, with $(\phi_I+si\phi_J)/\sqrt2$, then

$$
p_{(n,+)}(t)=p_{(n^{\rm rev},-)}(t)\quad\text{for every }t>0,\qquad
n^{\rm rev}_j=n_{-j\bmod m}.
\tag{78.20}
$$

Nevertheless the true signed DN targets can differ: for
$m=4,f=1,U=i$ versus $-i$, at $k=\log2$,

$$
\operatorname{Im}\big[(\Lambda_i(k))_{10}/k\big]=443256/3065303\ne0.
\tag{78.21}
$$

Even arbitrary source-independent private adaptive age rules,
stopping and arbitrarily many shots cannot distinguish the paired
physical parameters $(i,+)$ and $(-i,-)$. For accuracy less than
half their DN norm distance, worst-case failure is at least $1/2$;
maximum expected norm loss is at least half that distance.

*Proof.* Complex conjugation in fixed tree frames is an antiunitary
taking $H_U$ to $H_{\overline U}$, the $+i$ preparation to $-i$,
and $\Lambda_U$ to $\overline{\Lambda_U}$. This proves (78.20).
Exact elimination gives (78.21), so the scalar DN matrices are
conjugate and distinct; common scalar gauge acts trivially.
At each common observed history the chosen-age kernel is the same,
and the next bit laws agree by (78.20). Induction, or the identical
infinite product kernels, gives identical transcript laws.
Disjoint resolving balls imply the failure bound; integration of
the triangle inequality under the common law gives the loss bound.
$\square$

The unknown is both source and coherent preparation-phase sign.
With a fixed calibrated sign these two sources need not agree.
The original draft's phrase “detector sign” refers precisely to
this preparation calibration. Calibrate the sign or accept the
additional simultaneous conjugation/time-reversal quotient;
Theorem 78.3's known-handedness assumption cannot be discarded.

**Proposition 78.9 (Exact whole-cable invisible eigenspace).** For
every integer $\ell\geq1$, the eigenspace of the original $H_U$
at $\lambda=(\ell\pi)^2$ consisting of eigenfunctions vanishing
on the entire observed cable has dimension exactly

$$
\begin{cases}(D-1)f+n_0,&\ell\text{ even},\\(D-1)f,&\ell\text{ odd}.
\end{cases}
\tag{78.22}
$$

*Proof.* Zero on $e$ gives zero at its endpoints. At this spectral
value, every edge solution satisfies
$u(v)=(-1)^\ell T_eu(u)$. Connectedness therefore forces all
vertex values to zero. The remaining edges have sine amplitudes
$\sin(\ell\pi x)a_e$ in parallel frames; Kirchhoff equations
are exactly the incidence kernel whose edge column is $+I$ at
$u$ and $-(-1)^\ell T_e$ at $v$. Conversely every kernel vector
extends by zero on $e$ to such an eigenfunction, so none are missed.
The complement has $4D$ edges and $3D+1$ vertices. The left
nullspace consists of parallel sections for $(-1)^\ell T_e$.
For even $\ell$, surviving original diamonds force $Uh=h$;
all tag and return constraints are compatible, so this space has
dimension $n_0$. Surviving diamonds exist since $d\geq3$.
For odd $\ell$, the identity-transport baseline major chain and
return form an odd cycle of length $2D+1$, with twisted transport
$-I$, forcing zero. Subtracting the incidence rank from $4Df$
gives (78.22). $\square$

These directions are orthogonal to every preparation supported on
$e$, with zero total normal derivative at both complement boundary
vertices, and hence no boundary spectral residue from these
directions. A visible direction at the same eigenvalue can still
produce a pole. This is not nonuniqueness of $n$ inside the prior:
known geometry and Theorem 78.3 infer the model's hidden dimensions.
It does obstruct claiming arbitrary individual interior spectral
data from the cable observation.

### 78.6. Original-source quantifiers and the continuous frontier

Avdonin–Edward, [*An inverse problem on a metric graph with cycle*,
arXiv:2508.10121v1, 13 August 2025](https://arxiv.org/abs/2508.10121v1),
Definition 1.1 and Theorem 1, already prove uniqueness for a ring
with two attached boundary edges (four edges total), unknown
positive lengths $l_j$, bounded continuous real potentials $q_j$,
internal Kirchhoff conditions and Dirichlet boundary leaves.
Their full data are
$\{\omega_n^2,\partial\phi_1^n(v_1),\partial\phi_3^n(v_2):n\in\mathbb N\}$,
with normalized eigenfunctions: the second derivative observation
is along a selected cycle edge at an *internal* vertex. It is
not aggregate Kirchhoff flux. This is a solved theorem, not a
conjecture resolved by the present append. Their §2 describes
further general-graph developments as a programme. Their account
of Kurasov's two-magnetic-flow Weyl result requires disjoint
cycle-edge Dirichlet spectra; equilateral zero-potential cables
cannot be silently placed under that nonresonance assumption.
The auditor independently retrieved the exact v1 original and
matched its SHA-256 to the author's source.

Bondarenko, [*Stability of the inverse Sturm–Liouville problem on a
graph with a cycle*, arXiv:2509.02104v1](https://arxiv.org/abs/2509.02104v1),
2 September 2025, has known fixed lengths $T_j$, real $L^2$
potentials, a loop with $r$ spokes and real
$a\notin\{-1,0,1\}$, with matching

$$
y_0(0)=a y_0(T_0)=y_j(T_j),\qquad
y_0'(0)=a^{-1}y_0'(T_0)+\sum_{j=1}^r y_j'(T_j).
$$

Inverse Problem 2.1 uses the all-Dirichlet spectrum, the $r$
spectra changing one boundary condition to Neumann, and the
entire sequence $\sigma_n=\operatorname{sign}H(\lambda_n)$.
Problem 2.2 equivalently uses normalized characteristic functions.
For zero-mean potentials in
$B_Q=\{q:\|q_j\|_{L^2(0,T_j)}\leq Q\text{ for every }j\}$, its metric is

$$
\delta=\|\rho^{r+1}(\Delta-\widetilde\Delta)(\rho^2)\|_{L^2(\mathbb R)}
+\sum_{j=1}^r\|\rho^r(\Delta_j-\widetilde\Delta_j)(\rho^2)\|_{L^2(\mathbb R)}.
$$

Theorem 2.3 says *for each* base $q$ there exist
$\epsilon(q)>0,C(q)$ such that every $\widetilde q$ with the
same full sign sequence and $\delta\leq\epsilon(q)$ satisfies
$\|q_j-\widetilde q_j\|_2\leq C(q)\delta$ on every edge,
including the loop. Theorem 2.5 supplies uniform stability on
boundary edges in the ball. Section 7 explicitly leaves uniform
stability for the loop potential $q_0$ open. The missing sufficient
condition in its (7.2) is one uniform $\epsilon>0$ such that,
for *every* $n\geq1$,

$$
(-1)^n\operatorname{sign}(a)d(\lambda_n)\geq2+\epsilon
\quad(\sigma_n\ne0),\qquad
(-1)^n\operatorname{sign}(a)d(\lambda_n)=2\quad(\sigma_n=0).
$$

Here $C_0,S_0$ have initial conditions $(1,0),(0,1)$;
$\lambda_n$ are zeros of $S_0(T_0,\lambda)$,
$d=aC_0(T_0,\lambda)+a^{-1}S_0'(T_0,\lambda)$ and
$H=aC_0(T_0,\lambda)-a^{-1}S_0'(T_0,\lambda)$.
The $L^2$ ball does not guarantee this gap. The author's bounded
current-status search also read arXiv:2507.20864v2 (August 2026):
Definition 2.5 retains its discriminant margin (2.12), and Theorem
2.6 gives uniform stability on that restricted spectral-data set.
The January 2026 star-graph theorem arXiv:2601.10652v1 has no loop.
These do not supply the missing original-data condition.

The real nonunitary matching $|a|\ne1$ cannot be turned into
unitary $U^m=I$ by a unitary gauge. Impedance changes or endpoint
mass rescaling would change the physical model. The root gap
(78.7) is therefore not this loop discriminant margin, and the
heat data do not silently supply the auxiliary signs or boundary
spectra. The first unknown continuous length/potential quantifier,
sufficient observations, uniform stability classes and general
topology remain outside the proved scope.

Rohleder, [arXiv:1411.3835v3](https://arxiv.org/abs/1411.3835v3),
20 March 2015, Theorems 3.5 and 4.5, treats vertex Weyl data,
invisible eigenvalues and positive recovery under multiplicity,
observed-vertex and nonresonance hypotheses. General vertex data
do not always give complete spectrum. Kühn–Rohleder,
[arXiv:1602.03394v3](https://arxiv.org/abs/1602.03394v3),
18 January 2018, Theorems 3.1 and 4.6, already characterize scalar
Kirchhoff real resonances and visibility by resonant subgraph
cycle parity. Proposition 78.9 is a transported-bundle,
whole-observed-cable specialization, not discovery of the general
phenomenon. Avdonin–Edward, arXiv:2301.10269v1, already prove
exact wave controllability on general graphs with suitably chosen
internal vertex/edge controls of specified regularity; those
controls are richer than our cable observation.

Other source distinctions checked in the retained derivation:
Ando et al., arXiv:2409.02605v1, use full DN on finite square and
hexagonal lattice domains; Valeev, arXiv:2610.18081v2, 23 October
2026, treats variational potential selection from finitely
prescribed eigenvalues and leaves measurement-error stability
for separate analysis; Cheng, arXiv:2611.29644v1, 22 November 2026,
uses full spectra and independently variable edge weights for a
finite vertex operator with SU(2) connection; arXiv:2507.18951v2
uses a coefficient prior and noisy elliptic solutions. None is
the present fixed metric Bernoulli experiment. The retained
proof gives query counts and version-specific follow-up searches,
including the Avdonin–Edward book DOI 10.1515/9783111579313-003
and Bondarenko DOI 10.1515/jiip-2025-0059. Publication dates alone
are not new theorems. This bounded search neither establishes
priority nor exhaustively certifies absence of later solutions.
The independent audit does not certify every status search.

Thus the decided advance is the signed physical boundary interface,
its resolving frequency and finite-prior risk, plus direct scalar
recovery with four preparations. No externally open continuous
inverse problem is claimed resolved. Higher-rank direct tomography
still lacks fibre polarization, and unknown handedness requires
calibration or an antiunitary quotient.

### 78.7. Authorship, independent replay and formalization boundary

Existing Theory authors, The Omega Institute, retain attribution
and CC-BY-4.0 for the graph, finite holonomy, endpoint geometry,
integral character arithmetic and sharp Bernoulli bounds of §77.
The signed continuum path input is Kostrykin–Potthoff–Schrader,
arXiv:math-ph/0701009v1, Corollary 3.4 with the stated vertexwise
standard/magnetic scattering. Green gluing, Schur elimination and
polarization are classical; see also Lawrie–Gnutzmann–Tanner,
arXiv:2309.11251v1. No priority is claimed for these methods or
for scars. The explicit transported coefficient $U^{-1}$,
dimension-independent bound, resolving frequency, exact statistical
transfer and physical trace/sign witnesses here are `repo-derived`.
The cited original-source theorems retain their own authorship
and hypotheses; they are `literature-attested`, not newly proved
by this append.

The original author and independent auditor worked in distinct
research contexts of the same agent family. The audit approved
the stated scope and found no material defect. This publication
adaptation supplies no additional Pro opinion or external consensus.
The exact original proof hash is
`d7625d363ea9563dae8a4e18ca510bf81f14d0c18a86a290c85f8eaa545ee83c`;
retained originals and the two path/output-only script adaptations
are recorded in [provenance](../../../replay/heat-dn-78/provenance.json).

Run `python3 replay/heat-dn-78/check_exact.py OUTPUT_DIRECTORY`
(standard library) and
`python3 replay/heat-dn-78/independent_check.py OUTPUT_DIRECTORY`
(SymPy 1.14.0). Nine author and eleven independent exact fixtures
check true interval assembly, full-graph inverse versus gluing,
normal and forcing signs, Hermitian Green symmetry, three-edge
transport, root disks, actual tag count, sine-incidence ranks,
normalized packet integrals and polarization, (78.19), and (78.21).
The independent implementation imports no author mathematical
helpers. Symbolic endpoint Laplace, normalization and Bernoulli
KL checks supplement the matrices. Bounded checks corroborate;
the universal proofs and noise quantifiers are the written ones.

No Lean/kernel acceptance, frozen coverage, general one-energy
inverse-graph uniqueness, untwisted thermal realization of the
coherent input, continuous coefficient reconstruction, uniform
high-frequency tomography conditioning, or individual interior
eigenfunction recovery is asserted. Existing §77 and its pending
formalization are unchanged. The exact extension belongs to the
existing [request #1943](https://github.com/the-omega-institute/trureturing-requests/issues/1943),
with source and atom identities and reuse of existing main-repository
results first; this publication starts no Lean build.

## 追加锚（本行以下为增补区）

## 79. Continuous scalar ring recovery and a same-class finite-age obstruction

This append supplies a conditional continuous length/potential theorem
beyond §78's scalar boundary interface. The read base is Theory #1234,
`2b72a7ee524375cf8f0540b9518b004012c694d9`; preceding bytes, numbers,
authorship and licenses are preserved. The [original derivation](../../../replay/heat-continuous-79/author/proof.txt),
[finite-age argument](../../../replay/heat-continuous-79/stability/instability.txt)
and [independent approval with qualifications](../../../replay/heat-continuous-79/audit/audit.txt)
are retained verbatim. The advance is recovery of three continuously
unknown physical intervals under an explicit spectral condition; it is
not a solution of an externally posed general inverse-graph problem.

### 79.1. Physical class and exact Sobolev packet data

**Definition 79.1 (Calibrated scalar ring experiment).** Two junctions
$v_0,v_1$ are joined by a known arc $e_0=[0,L_0]$ and an unknown arc
$a=[0,L]$, both oriented from $v_0$ to $v_1$. A pendant
$p_j=[0,\ell_j]$ runs from $v_j$ to a Dirichlet leaf. The known
$L_0>0$ and bounded continuous real $q_0$ are calibrated. The other
three positive lengths and bounded continuous real potentials are
arbitrary unknowns. Conductivities, densities and derivative coefficients
are one; there are no vertex masses, delta couplings, magnetic fields
or additional edges. On the direct sum of edge $L^2$ spaces use

$$
\mathfrak h[u]=\sum_e\int_e(|u'|^2+q_e|u|^2),\qquad
\mathcal D(\mathfrak h)=\{u\in\bigoplus_e H^1(e):
u\text{ continuous at }v_0,v_1,\ u=0\text{ at the leaves}\}.
$$

Its self-adjoint operator is the actual $H=-u''+q_eu$ with zero
sum of derivatives pointing **into** the incident edges. Each candidate
is lower bounded and has compact resolvent. No uniform potential bound,
length bound or finite coefficient prior is assumed. Potentials are
identified almost everywhere, hence pointwise on open edges by
continuity; endpoint values are identified only when continuous endpoint
extensions are specified. Isolated vertex values do not enter $H$.

Set $w=L_0/8$, $I=[L_0/4,3L_0/8]$, $J=[5L_0/8,3L_0/4]$. Translate
$\phi(u)=\sqrt{30}\,w^{-5/2}u(w-u)$ on $[0,w]$, zero elsewhere,
to obtain $\phi_I,\phi_J$. These are nonnegative separated packets in
$H^1_0(0,L_0)$, extended by zero off $e_0$, with
$\|\phi_I\|_2=\|\phi_J\|_2=1$ and
$\|\phi_I'\|_2^2=\|\phi_J'\|_2^2=10/w^2=640/L_0^2$.
Use the literal unit vectors and positive rank-one states

$$
\psi_I=\phi_I,\quad \psi_J=\phi_J,\quad
\psi_R=(\phi_I+\phi_J)/\sqrt2,\quad
\psi_+=(\phi_I+i\phi_J)/\sqrt2,\qquad
\rho_b=|\psi_b\rangle\langle\psi_b|.
\tag{79.1}
$$

All have the same finite derivative energy $640/L_0^2$; their form
energy also includes $\int q_0|\psi_b|^2$. No $H^2$ regularity or
point impulse is assumed. The exact data are the four absolutely
calibrated curves $y_b(t)=\langle\psi_b,e^{-tH}\psi_b\rangle$ on any
nonempty open interval in $(0,\infty)$. The inner product is antilinear
in its first argument. Profiles, relative phases, orientation, norm and
clock are known. For signed potentials these are heat correlations and
can exceed one. When $H\geq0$ they are probabilities for the binary
effect $e^{-tH}$; that interpretation is used below only on a
nonnegative subclass.

### 79.2. One designated clean pendant determines all three intervals

**Theorem 79.2 (Continuous labelled uniqueness).** Let $\Sigma_a$ and
$\Sigma_j$ be the isolated Dirichlet–Dirichlet spectra of the unknown
arc and pendant $j$. On the class $\Sigma_a\cap\Sigma_0=\varnothing$,
the data of Definition 79.1 determine $L,q,\ell_0,p_0,\ell_1,p_1$
in their stated coordinates. Both compared candidates must obey this
same designated-endpoint condition. Pendant 1 may collide with the arc
arbitrarily, and no disjointness from the known arc is required. The
endpoint-reversed statement also holds. This does not assert injectivity
on a union whose clean endpoint is unspecified.

*Proof.* Each heat correlation is holomorphic for $\operatorname{Re}t>0$,
so exact equality on the given open interval implies equality for all
$t>0$. For sufficiently large $\kappa$, its Laplace transform is
$\widehat y_b=\int_0^\infty e^{-\kappa^2t}y_b(t)\,dt
=\langle\psi_b,(H+\kappa^2)^{-1}\psi_b\rangle$.
The threshold can depend on both candidates; a uniform bound is not
needed. For $M_{ab}=\langle\phi_a,(H+\kappa^2)^{-1}\phi_b\rangle$,
polarization gives $M_{II}=\widehat y_I$, $M_{JJ}=\widehat y_J$,
$\operatorname{Re}M_{IJ}=\widehat y_R-(\widehat y_I+\widehat y_J)/2$,
and $\operatorname{Im}M_{IJ}=(\widehat y_I+\widehat y_J)/2-\widehat y_+$.
Here the real scalar operator makes the last quantity zero; four
preparations suffice without a claim of minimality.

At $z=-\kappa^2$ let $b_0,b_1$ be the known arc's homogeneous
solutions with endpoint values $(1,0),(0,1)$, $E_0$ its outward DN,
and $R_{D,0}$ its DD resolvent. Normals on any coordinate interval
are $(-u'(0),u'(d))$, opposite to the into-edge derivatives. Define
$W_{ai}=\int\phi_a b_i$, $D_{ab}=\langle\phi_a,R_{D,0}\phi_b\rangle$.
Green gluing at the unchanged Kirchhoff junctions gives
$M-D=W(E_0+\Lambda)^{-1}W^T$, where $\Lambda$ is the true complement DN.
For $\kappa^2>\|q_0\|_\infty$, $b_i>0$ inside the known arc and
$(b_1/b_0)'=1/(s_0(L_0,z)b_0^2)>0$. Hence

$$
\det W=\int_I\int_J\phi_I(x)\phi_J(y)b_0(x)b_0(y)
\left[\frac{b_1(y)}{b_0(y)}-\frac{b_1(x)}{b_0(x)}\right]dy\,dx>0,
\qquad
\Lambda=\left[W^{-1}(M-D)W^{-T}\right]^{-1}-E_0.
$$

The displayed inverses exist on a sufficiently negative ray. Equality
there determines the full ordered meromorphic DN; no inversion at poles
or individual interior eigenfunction recovery is required.

For $-u''+Vu=zu$, set $c(0)=s'(0)=1$, $c'(0)=s(0)=0$. Its interval
DN and rooted Dirichlet-pendant DN are

$$
A_V(z)=\frac1{s(d,z)}
\begin{pmatrix}c(d,z)&-1\\-1&s'(d,z)\end{pmatrix},\qquad
m_V(z)=c(d,z)/s(d,z),\qquad
\Lambda=A_q+\operatorname{diag}(m_0,m_1).
\tag{79.2}
$$

Thus $s(L,z)=-1/\Lambda_{01}(z)$, with meromorphic/removable
interpretation. Its zeros $\lambda_n$ are real simple DD eigenvalues;
none disappears from the offdiagonal. For
$\alpha_n=\int_0^L s(x,\lambda_n)^2dx$ and $D_n=s'(L,\lambda_n)\ne0$,
the differentiated ODE and Wronskian give
$\alpha_n=D_n\dot s(L,\lambda_n)$ and

$$
\operatorname{Res}_{\lambda_n}A_q
=\frac1{\alpha_n}\begin{pmatrix}1&-D_n\\-D_n&D_n^2\end{pmatrix},
\qquad r_n=\operatorname{Res}_{\lambda_n}\Lambda_{00}=1/\alpha_n,
\qquad D_n=-\frac{\operatorname{Res}_{\lambda_n}\Lambda_{01}}{r_n}.
\tag{79.3}
$$

The equality for $r_n$ uses exactly the designated clean pendant.
The cross residue retains its sign, also at zero or negative eigenvalues.
These DN functions are anti-Herglotz: $\operatorname{Im}m_V(z)
=-\operatorname{Im}z\,\|u_{(1,0)}\|_2^2$. Their diagonal residues are
positive in the convention $r_n/(z-\lambda_n)$.

For every fixed bounded $V$ and $d>0$, comparison with constant
potentials $\pm\|V\|_\infty$ gives the absolute normalization
$m_V(-\kappa^2)=\kappa+O(\kappa^{-1})$. Green's identity and Parseval
in the normalized DD eigenbasis give the absolutely convergent difference
$m_V(z)-m_V(z_0)=\sum_n r_n[(z-\lambda_n)^{-1}-(z_0-\lambda_n)^{-1}]$.
Consequently the arc endpoint function is fixed by

$$
m_q(z)=\lim_{\kappa\to\infty}\left\{\kappa+
\sum_n r_n\left[\frac1{z-\lambda_n}
+\frac1{\kappa^2+\lambda_n}\right]\right\}.
\tag{79.4}
$$

Form the convergent difference before taking the limit; its two
separate sums need not converge. Equal poles and residues leave only a
constant in the difference identity, killed by the absolute asymptotic.
Equivalently this fixes both affine terms in a Herglotz representation;
the weaker ratio $m(-\kappa^2)/\kappa\to1$ would not suffice.

For completeness, the classical scalar Weyl uniqueness needed here
includes unknown length. Min–max gives
$\lambda_n=(n\pi/d)^2+O(1)$, determining $d$. The residues give all
rooted norming constants $\alpha_n$. One standard proof of their
potential uniqueness uses $T_V=I+K_V$, a continuous Volterra
transformation taking the free initial-value sine solution to $s_V$.
It can be constructed by Picard iteration of
$F(\xi,\eta)=h(\xi)-h(\eta)+\int_0^\xi\int_0^\eta V(a+b)F(a,b)\,db\,da$,
where $h(x)=\frac12\int_0^x V$ and
$K_V(x,t)=F((x+t)/2,(x-t)/2)$. Factorial bounds give a continuous
kernel and Volterra inverse; bounded smooth $L^1$ approximation proves
the transformation for bounded potentials. If two potentials have the
same $\lambda_n,\alpha_n$, $T_{\widetilde V}T_V^{-1}$ maps one complete
orthonormal DD eigenbasis to the other and is unitary. It is identity
plus a quasinilpotent Volterra operator, so its spectrum is $\{1\}$;
unitarity forces it to be identity. Equal initial-value solutions at
one sufficiently negative energy, where $s_V(x,z)>0$ for $x>0$,
give $V=\widetilde V$ almost everywhere by their ODEs. This is the
classical scalar ingredient, not a new graph inverse theorem assumed
with missing data.

Apply it to $m_q$ to recover the oriented arc and its actual $A_q$.
Subtract its diagonals in (79.2) to obtain the two actual $m_j$;
the same scalar argument recovers both pendant lengths and potentials.
Collisions at pendant 1 cause no difficulty in this meromorphic
subtraction. $\square$

Under the stronger condition that both pendants are clean, the residue
matrix at every arc pole has rank one. Indeed if the arc residue has
diagonals $a,b>0$ and cross entry $c$, $ab=c^2$, adding pendant
residues $\ell,r\geq0$ gives determinant $ar+b\ell+\ell r$.
It vanishes exactly when both are zero. This forces that stronger
condition for every same-DN competitor within this topology. It is an
exact all-pole signature, without a robust finite test or a corresponding
test for an unspecified single clean endpoint.

### 79.3. A realizable collision alias

**Proposition 79.3 (Identical whole-known-arc heat data).** For any
nonsymmetric continuous $V$ on $[0,d]$, let $V^r(x)=V(d-x)$.
Give the unknown arc and both pendants length $d$. Assign potentials
$(V,V^r,V)$ in model X and $(V^r,V,V^r)$ in model Y, in the order
(arc, pendant 0, pendant 1). Their complement DN functions, and their
entire heat semigroups compressed to the same known arc, coincide.

*Proof.* If $F_V=\left(\begin{smallmatrix}c&s\\c'&D\end{smallmatrix}\right)$,
then $\det F_V=1$ and reversal gives
$F_{V^r}=J F_V^{-1}J=\left(\begin{smallmatrix}D&s\\c'&c\end{smallmatrix}\right)$,
$J=\operatorname{diag}(1,-1)$. Thus, with $a=c/s$, $b=D/s$,

$$
\Lambda_X(z)=\Lambda_Y(z)
=\begin{pmatrix}a+b&-1/s\\-1/s&a+b\end{pmatrix}.
\tag{79.5}
$$

Gluing proves equality of the full compressed resolvents. Uniqueness
of the Laplace transforms of bounded-below finite spectral measures
then gives equality of the compressed heat semigroups for all ages and
all known-arc preparations. All three unknown-edge DD spectra coincide.
For an explicit distinct pair take $d=L_0=1$, $V=x$, $V^r=1-x$,
and $q_0=2+x$. Calibration fixes the endpoints; the nonsymmetric known
potential also prevents a potential-preserving junction swap, and its
range prevents interchange of the two arcs. A pendant cannot replace an
arc because their terminal degrees differ. These are nonnegative
physical potentials with the same unit Kirchhoff couplings, so the alias
also uses genuine binary heat effects. It is not merely a proposed
algebraic residue split or a gauge ambiguity. $\square$

### 79.4. Adaptive finite-age lower bound inside the uniqueness class

**Theorem 79.4 (Remote-bump minimax obstruction).** Fix $T>0$, a finite
shot cap $N$, and $d>0$. Take both arcs of length one with zero
potential, a zero-potential designated pendant 0 of length $\sqrt2$,
and pendant 1 of any common length $L>d+1$. On pendant 1 compare
zero potential with a smooth bump $0\leq b\leq1$, of height one,
supported in $(d,d+1)$. The two hypotheses have identical geometry
and belong to Theorem 79.2's class: $\pi^2n^2$ and $\pi^2m^2/2$
cannot coincide. All potentials are nonnegative and their sup-norm
separation is one.

Consider any private randomized adaptive procedure with at most $N$
fresh independent binary-effect shots, choosing on each step any unit
complex packet on the known arc and an age $0<t\leq T$. Include its
chosen actions in the transcript. Its two transcript laws satisfy

$$
\operatorname{TV}(P_0,P_1)\leq\min\{1,NT e^{-d^2/T}\},\qquad
P_0(\text{error})+P_1(\text{error})
\geq\max\{0,1-NT e^{-d^2/T}\}.
\tag{79.6}
$$

Stopping up to $N$ and source-independent censoring are allowed. Both
testing errors at most $\alpha<1/2$ require
$N\geq(1-2\alpha)e^{d^2/T}/T$. The bound remains valid if the common
geometry and even the two candidate potentials are supplied to the
procedure. It includes the four fixed $H^1$ preparations of (79.1).

*Proof.* Write $S=e_0$ and $B=\operatorname{supp}b$, so
$\operatorname{dist}(B,S)\geq d$. The continuous graphwise
1-Lipschitz function $\psi=\min\{\operatorname{dist}(\cdot,S),d\}$
has $\psi=0$ on $S$ and $\psi=d$ on $B$. Multiplication by
$e^{\pm\gamma\psi}$ preserves the **form** domain, without needing
to preserve the strong Kirchhoff derivative domain. The real part of
the conjugated derivative product is
$|u'|^2-\gamma^2|\psi'|^2|u|^2$. Nonnegative potential and energy
evolution give $\|e^{\gamma\psi}e^{-uH_i}e^{-\gamma\psi}\|
\leq e^{\gamma^2u}$. Optimize at $\gamma=d/(2u)$ to obtain
$\|1_Be^{-uH_i}1_S\|\leq e^{-d^2/(4u)}$, with no volume or
graph-size constant. Bounded-perturbation Duhamel on the common Hilbert
space therefore yields, for every such packet $\phi$,

$$
|\langle\phi,(e^{-tH_1}-e^{-tH_0})\phi\rangle|
\leq\int_0^t e^{-d^2/(4s)-d^2/(4(t-s))}\,ds
\leq t e^{-d^2/t}.
$$

Since $t e^{-d^2/t}$ increases, the next conditional Bernoulli TV
at a matching history and private seed is at most $T e^{-d^2/T}$.
The policy's action kernel is identical at that history. Maximal
coupling until the first mismatch bounds full transcript TV by the
union bound in (79.6). Padding after stopping and source-independent
censoring are data processing. The testing inequality follows. $\square$

For every fixed $\delta<1/2$, an estimator of the long-pendant
potential with sup-norm error at most $\delta$ induces a test by
the nearer candidate. Its maximum error on this pair is at least
$\frac12\max\{0,1-NT e^{-d^2/T}\}$. Taking $d\to\infty$, for example
with common length $L=d+2$ **within each pair**, proves worst-case
failure at least $1/2$ over this unbounded-reach uniqueness subclass
for every finite cap and age bound. This is a necessary lower bound,
not a matching minimax rate. It varies geometry across pairs and gives
no positive or negative stability-modulus conclusion at one fixed
geometry. A diameter bound alone is not proved sufficient; restrictions
on support or coefficients, richer observations, or weaker losses can
also change the problem. Unlimited ages, exact noiseless curve data,
other noise laws and full quantum-output measurements are outside this
statistical claim. Exact open-age-interval uniqueness is consistent with it.

### 79.5. Original sources, attribution and portable replay

Avdonin–Edward, [arXiv:2508.10121v1](https://arxiv.org/abs/2508.10121v1),
Definition 1.1 and Theorem 1, already recover all four unknown positive
lengths and bounded continuous real potentials from
$\{\omega_n^2,\partial\varphi_1^n(v_1),\partial\varphi_3^n(v_2)\}$
for normalized eigenfunctions. The second derivative observation is along
a selected cycle edge at an **internal** vertex; the derivative points
from the vertex into that edge. Their theorem needs no present
arc/pendant noncollision assumption. Here one physical arc is known,
the observations are distributed Sobolev packet heat correlations,
and only the three other intervals are recovered conditionally. We do
not derive or import their full derivative list. Their Proposition 3
uses an interval wave response on inputs
$f\in H^1(0,2T)$, $f(0)=0$, with $T$ exceeding the interval length;
that controlled response is not part of our heat experiment.

The saved original v1 HTML has SHA-256
`796d1615c2a1bfc7515e53a8c979d176f32c7cc172b32a3007551158fb02b802`.
The independent reviewer read this original and extracted the retained
passages directly. Saved abstract history and bounded searches do not
certify exhaustive novelty, current literature-wide status or a newer
publisher text. This preparation performs no new network search. The
book DOI `10.1515/9783111579313-003` is bibliographic evidence, not a
verified additional theorem. Kurasov's two-magnetic-flow result described
in v1 separates the two cycle spectra; our condition instead separates
the unknown arc from a designated pendant and adds no magnetic control.
Marchenko-type scalar Weyl uniqueness and transmutation are classical;
see also Kravchenko–Torba, [arXiv:2101.08930v2](https://arxiv.org/abs/2101.08930v2).
Green gluing, polarization, weighted heat estimates and two-point testing
are attributed ingredients. The concrete conditional transfer, physical
alias and same-class finite-age application are the present scoped work.

The Omega Institute's existing authorship and CC-BY-4.0 are retained.
The continuous derivation, finite-age argument and independent audit are
attributed to their original assigned research contexts in
[provenance](../../../replay/heat-continuous-79/provenance.json).
The normalization/designated-pendant note is caller-supplied guidance,
not independent review. The author and auditor are distinct contexts of
the same agent family; this preparation adds no Pro opinion or external
consensus. Original author `checks.json` has one descriptive role field
not emitted by `check.py`; the audit reproduced all computed fields and
identified this sole annotation. Both originals are preserved.

Run `python3 replay/heat-continuous-79/replay.py OUTPUT_DIRECTORY`
with SymPy, optionally adding `--continuous` with NumPy and SciPy.
The repository-free entry executes the original exact mathematical
functions without editing them, verifies bundled byte/blob hashes,
compares with the preserved exact results, and checks the literal packet's
normalization and weak derivative energy. The independent function
imports no author mathematical helpers. Its exact adaptive tree is a
finite fixture; the arbitrary-policy proof is the coupling argument above.
Optional continuous ODE/BVP fixtures retain their original assertions.
Original environment-specific provenance/main routines are preserved
but not executed by the portable entry. Finite or floating checks do not
replace all-pole, continuum, analytic-continuation or minimax proofs.

Remaining are noisy inversion and conditioning, observations or priors
that distinguish the collision alias, recovery without a known arc,
higher-rank fibre tomography and arbitrary topology. Bondarenko's
different nonunitary loop-stability problem from §78.6 remains outside
this theorem. No literature-wide priority, official acceptance,
Lean/kernel verification or frozen coverage is asserted. Formalization
may continue under the existing request #1943 after normal source intake;
this preparation performs no repository, ledger, build or remote write.

## 追加锚（本行以下为增补区）

## 80. Fixed-geometry instability for the continuous Kirchhoff ring at all ages

This append extends the quantitative scope of §79.4 to one fixed metric
graph and arbitrary chosen ages. The read pin is
`9b09f74bd7483c8c139af469d28445f55bd98b6e`; §79 and its original
qualifications, authorship and source bytes are preserved. Exact uniqueness
is used precisely as stated in Theorem 79.2: the calibrated known arc,
labelled coordinates, unit Kirchhoff conditions, Dirichlet leaves, bounded
continuous real edge potentials, and the same designated clean pendant in
both candidates. The proof below concerns fresh binary heat-effect shots;
exact open-interval curve uniqueness remains valid.

### 80.1. One geometry inside the exact uniqueness class

**Proposition 80.1 (Fixed geometry and retained uniqueness).** In the
notation of Definition 79.1, fix

$$
L_0=L=\ell_1=1,\qquad \ell_0=\sqrt2,\qquad
q_0=q=p_0=0.
$$

On pendant 1 compare $p_1(x)=1$ with
$p_{1,n,a}(x)=1+a\sin(2\pi n x)$, where $n\geq1$ is an integer and
$0<a\leq1$. Denote their graph operators by $A$ and $A_{n,a}$.
Both belong to Theorem 79.2's exact uniqueness class, all potentials lie
in $[0,2]$, and their coefficient sup-norm distance is $a$.

*Proof.* The unchanged unknown arc and designated pendant 0 have DD
spectra $\{\pi^2 k^2:k\geq1\}$ and
$\{\pi^2 m^2/2:m\geq1\}$. Equality would give $m^2=2k^2$, impossible
for positive integers. No condition is required on pendant 1's collisions.
All four lengths and the other three edge potentials stay fixed. The
varying potential is continuous even at its endpoints and attains both
$1-a$ and $1+a$. Thus the designated-endpoint hypothesis and every
physical hypothesis of Theorem 79.2 hold for both candidates. Its four
normalized $H^1$ preparations (79.1), with $L_0=1$, still determine the
coefficients from exact curves on any nonempty open age interval. $\square$

**Lemma 80.2 (Actual form domain, spectral floor and zero-trace primitive).**
Use arclength measure and inner products antilinear in the first entry.
Let $\mathcal H=\bigoplus_e L^2(e)$, put
$\mathcal L=3+\sqrt2$ and $g=\mathcal L^{-2}$, and use the common form domain

$$
\mathcal V=\{u\in\bigoplus_e H^1(e):
u\text{ is continuous at both junctions and zero at both leaves}\}.
$$

For $B=A$ or $A_{n,a}$ its form is
$\mathfrak h_B[u]=\sum_e\int_e(|u'|^2+V_{B,e}|u|^2)$.
Its associated operator is $-u''+V_{B,e}u$ on edgewise $H^2$ functions
with these traces and zero sum of into-edge derivatives at each junction,
and $B\geq gI$. Let $W_{n,a}$ be multiplication by $a\sin(2\pi n x)$
on pendant 1 and zero elsewhere; then $A_{n,a}=A+W_{n,a}$ on their
common operator domain. For $u,v\in\mathcal V$,

$$
|\langle u,W_{n,a}v\rangle|
\leq\frac{a}{\pi n}
\bigl(\|u'\|_2\|v\|_2+\|u\|_2\|v'\|_2\bigr).
\tag{80.1}
$$

*Proof.* Form integration by parts gives exactly the stated Kirchhoff
conditions. Join a fixed Dirichlet leaf to a point $x$ by a simple path of
length at most $\mathcal L$. Continuity at the junctions and the zero leaf
trace give, by Cauchy–Schwarz along the path,
$|u(x)|^2\leq\mathcal L\sum_e\|u'_e\|_2^2$. Integration over the graph gives
$\|u\|_2^2\leq\mathcal L^2\|u'\|_2^2$. Nonnegative potentials prove the
floor for both closed forms and hence both operators.

The bounded multiplication $W_{n,a}$ is zero off pendant 1. On that
pendant it has primitive

$$
F_{n,a}(x)=\frac{a(1-\cos(2\pi n x))}{2\pi n},\qquad
F_{n,a}(0)=F_{n,a}(1)=0,\qquad
\|F_{n,a}\|_\infty\leq\frac{a}{\pi n}.
$$

For complex $H^1$ restrictions, integration by parts yields
$\int_0^1\overline u W_{n,a}v
=-\int_0^1 F_{n,a}(\overline {u'}v+\overline u v')$.
Both endpoint terms vanish, including the junction term; no zero junction
trace for $u$ or $v$ was assumed. Cauchy–Schwarz and enlargement to
whole-graph norms give (80.1). The argument uses the form domain and does
not replace the Kirchhoff operator domain by independent edge domains.
$\square$

### 80.2. Bounds as a function of age and in operator norm

**Lemma 80.3 (Uniform comparison of the actual heat operators).** For
$t>0$,

$$
\|e^{-tA_{n,a}}-e^{-tA}\|
\leq\frac{4a\sqrt t\,e^{-gt/2}}{\pi n\sqrt e}
\leq C_0\frac an,\qquad
C_0=\frac4{\pi e\sqrt g}.
\tag{80.2}
$$

The difference is zero at $t=0$. These are full $\mathcal H$ operator
bounds, with no upper bound on age.

*Proof.* Nonnegative potential and spectral calculus give, for $s>0$,

$$
\|e^{-sB}\|\leq e^{-gs},\qquad
\|(e^{-sB}u)'\|_2\leq\|B^{1/2}e^{-sB}u\|_2
\leq\frac{e^{-gs/2}}{\sqrt{es}}\|u\|_2.
$$

For the last inequality factor
$\sqrt\lambda e^{-s\lambda}=e^{-s\lambda/2}
\sqrt\lambda e^{-s\lambda/2}$ and use
$\sup_{\lambda\geq0}\sqrt\lambda e^{-s\lambda/2}=1/\sqrt{es}$.
Bounded-perturbation Duhamel gives

$$
e^{-tA_{n,a}}-e^{-tA}
=-\int_0^t e^{-(t-s)A_{n,a}}W_{n,a}e^{-sA}\,ds.
$$

Test against two unit vectors and apply (80.1) to the smoothed vectors
for $0<s<t$. Each exponential product is at most $e^{-gt/2}$, so the
integrand's absolute value is bounded by
$\frac{a e^{-gt/2}}{\pi n\sqrt e}
(s^{-1/2}+(t-s)^{-1/2})$. Its integral is the first bound in (80.2).
The endpoint singularities are integrable. Finally
$\sup_{t>0}\sqrt t\,e^{-gt/2}=1/\sqrt{eg}$, giving $C_0$. $\square$

### 80.3. Binary normalization and the Hellinger bound

**Lemma 80.4 (All-age sum-of-squares Hellinger bound).** Prepare any
unit complex vector $u\in\mathcal H$ and measure the binary effect
$e^{-tB}$. Write $p=\langle u,e^{-tA}u\rangle$ and
$p'=\langle u,e^{-tA_{n,a}}u\rangle$. In the convention

$$
H^2(\operatorname{Ber}(p),\operatorname{Ber}(p'))
=(\sqrt p-\sqrt {p'})^2
 +(\sqrt{1-p}-\sqrt{1-p'})^2,
$$

the uniform bound is

$$
H^2(\operatorname{Ber}(p),\operatorname{Ber}(p'))
\leq D_0\frac{a^2}{n^2},\qquad
D_0=\frac{16/e^2+4/e}{\pi^2g}.
\tag{80.3}
$$

In particular it holds for every unit packet on the measured arc,
including all four preparations of §79.1.

*Proof.* Since $B\geq gI>0$, its heat operator is an effect and
$0\leq p,p'\leq e^{-gt}\leq1$. These are the unmodified expectations
in the trace-one state $|u\rangle\langle u|$, without a heat-trace
normalization or conditioning on survival. For the first square use
$\sqrt p=\|e^{-tA/2}u\|_2$ and the half-age vector for $A_{n,a}$.
The reverse triangle inequality and the uniform bound in (80.2) give
$(\sqrt p-\sqrt {p'})^2\leq C_0^2a^2/n^2$.

For $t>0$ put $q=1-p$, $q'=1-p'$. Both are at least $1-e^{-gt}$.
The time-dependent bound in (80.2), together with
$1-e^{-gt}\geq gt e^{-gt}$, gives

$$
\begin{aligned}
(\sqrt q-\sqrt {q'})^2
&=\frac{(p-p')^2}{(\sqrt q+\sqrt {q'})^2}\\
&\leq\frac{16a^2t e^{-gt}/(\pi^2 e n^2)}
{4gt e^{-gt}}
=\frac{4a^2}{\pi^2 e g n^2}.
\end{aligned}
$$

Thus the denominator is controlled even for arbitrarily small chosen
positive ages. Adding the two squares proves (80.3); at $t=0$ both
laws are the same deterministic success. $\square$

### 80.4. Private randomized feedback and sup-norm impossibility

**Theorem 80.5 (Arbitrary-age adaptive shot lower bound).** Fix the two
hypotheses $A,A_{n,a}$ before drawing a hypothesis-independent private
seed. A measurable procedure may use at most $N$ fresh independent
binary-effect shots. At each step it may choose any unit packet on the
known arc, any finite age $t\geq0$, or stop, as a function of its seed
and past outcomes. Its transcript may include all actions and stopping
markers. For the two transcript laws $P_0,P_1$, also after any common
source-independent censoring,

$$
\operatorname{TV}(P_0,P_1)
\leq\min\left\{1,\frac an\sqrt{ND_0}\right\},\qquad
P_0(\mathrm{error})+P_1(\mathrm{error})
\geq\left(1-\frac an\sqrt{ND_0}\right)_+.
\tag{80.4}
$$

For $0\leq\eta<1/2$, testing errors both at most $\eta$ require

$$
N\geq\frac{(1-2\eta)^2 n^2}{D_0a^2}.
\tag{80.5}
$$

*Proof.* Condition on the seed $r$, making the policy deterministic, and
pad stopped histories by an identical deterministic symbol to depth $N$.
At each common history the chosen action is the same for the two
hypotheses. A shot's conditional Hellinger affinity is at least
$1-\beta$, where $\beta=\min\{1,D_0a^2/(2n^2)\}$; a padded step's
affinity is one. Let $P_i^r(h)$ be the conditional probability of a
length-$k$ padded outcome history and put
$\mathcal A_k(r)=\sum_{|h|=k}\sqrt{P_0^r(h)P_1^r(h)}$.
Summing over the next outcome at every node gives explicitly

$$
\mathcal A_{k+1}(r)
=\sum_{|h|=k}\sqrt{P_0^r(h)P_1^r(h)}
 \sum_z\sqrt{K_0^r(z\mid h)K_1^r(z\mid h)}
\geq(1-\beta)\mathcal A_k(r).
$$

As $\mathcal A_0=1$, integrating against the common seed law gives
joint seed/history affinity at least $(1-\beta)^N$. Attaching the
chosen actions and stop markers adds no likelihood factors. Therefore
its sum-of-squares Hellinger distance satisfies

$$
H^2\leq2\bigl[1-(1-\beta)^N\bigr]
\leq2N\beta\leq ND_0a^2/n^2.
$$

Cauchy–Schwarz gives $\operatorname{TV}\leq H$ in this convention.
Hiding the seed or applying a common censoring kernel cannot increase
TV. The testing inequality $P_0(\mathrm{error})+P_1(\mathrm{error})
\geq1-\operatorname{TV}(P_0,P_1)$ proves (80.4)–(80.5).
The argument allows unbounded age choices across branches and protocols;
there is no maximum-age or total-evolution-time premise. $\square$

**Corollary 80.6 (Failure of uniform recovery on a fixed bounded class).**
For any finite shot cap $N$ and fixed $0\leq\delta<1/2$, every such
estimator of pendant 1's potential has worst-case probability of
sup-norm error greater than $\delta$ at least $1/2$, over the fixed
geometry subclass of continuous potentials in $[0,2]$. The inverse
coefficient map is discontinuous at $p_1=1$ for uniform-in-age heat
operator data, even if those full operators are supplied.

*Proof.* Set $a=1$. An estimate within $\delta$ of either candidate
identifies it by choosing the nearer of the two potentials, since their
separation is one. On the pair indexed by $n$, its maximum failure
probability is at least $(1-\sqrt{ND_0}/n)_+/2$ by (80.4).
Taking $n\to\infty$ proves the worst-case assertion. Also (80.2) gives
$\sup_{t\geq0}\|e^{-tA_{n,1}}-e^{-tA}\|\leq C_0/n\to0$, while
$\|p_{1,n,1}-1\|_\infty=1$. Compression to the measured arc, or retention
of only the four exact curves, gives the same data-convergence conclusion.
Injectivity on each of these data spaces follows from Theorem 79.2;
this sequence proves discontinuity of its inverse in the specified
sup-norm topologies. $\square$

### 80.5. A common Hölder class and an explicit lower bound

**Corollary 80.7 (Hölder-constrained minimax lower bound).** Fix
$0<\gamma\leq1$, $M>0$ and $0\leq\eta<1/2$. Keep the same geometry
and other three zero potentials. Let the allowed pendant potentials be

$$
\mathcal C_{\gamma,M}
=\{V\in C([0,1]):0\leq V\leq2,\ [V]_\gamma\leq M\},\qquad
[V]_\gamma=\sup_{x\ne y}\frac{|V(x)-V(y)|}{|x-y|^\gamma}.
$$

These are edgewise regularity conditions, consistent with §79's edge
potentials; the other edges have seminorm zero. Set

$$
c=\min\left\{1,\frac{M}{2^{1-\gamma}(2\pi)^\gamma}\right\}.
$$

If an adaptive cap-$N$ estimator has sup-norm error at most $\varepsilon$
with probability at least $1-\eta$ for every $V\in\mathcal C_{\gamma,M}$,
then, whenever $0<\varepsilon\leq c/(3\cdot2^\gamma)$,

$$
N\geq
\frac{(1-2\eta)^2 c^{2/\gamma}}
{D_0\,2^{2+2\gamma}\,3^{2+2/\gamma}}
\,\varepsilon^{-2-2/\gamma}.
\tag{80.6}
$$

*Proof.* The elementary bound
$|\sin(2\pi n x)-\sin(2\pi n y)|
\leq\min\{2,2\pi n|x-y|\}
\leq2^{1-\gamma}(2\pi n)^\gamma|x-y|^\gamma$
shows that $1$ and $1+a\sin(2\pi n x)$ lie in this single class when
$a=c n^{-\gamma}$. Their sup norms are at most two and their full
$C^{0,\gamma}$ norms are at most $2+M$.

Put $K=(c/(3\varepsilon))^{1/\gamma}\geq2$ and $n=\lfloor K\rfloor$.
Then $K/2\leq n\leq K$, and the separation
$a=c n^{-\gamma}\geq3\varepsilon>2\varepsilon$ lets the estimator
induce a test with both errors at most $\eta$. Equation (80.5) yields

$$
N\geq\frac{(1-2\eta)^2}{D_0c^2}n^{2+2\gamma}
\geq\frac{(1-2\eta)^2}{D_0c^2\,2^{2+2\gamma}}
\left(\frac{c}{3\varepsilon}\right)^{2+2/\gamma},
$$

which is (80.6). Thus $N=\Omega(\varepsilon^{-2-2/\gamma})$ for fixed
$\gamma,M,\eta$ on this physical experiment. No matching upper bound or
optimal exponent is claimed. $\square$

### 80.6. Sources, provenance and outstanding scope

The physical topology and source comparison remain those of §79.5:
Avdonin–Edward, [arXiv:2508.10121v1](https://arxiv.org/abs/2508.10121v1),
Definition 1.1 and Theorem 1, use complete eigenvalue and normalized
internal/boundary eigenfunction-derivative data. Their all-four-edge
uniqueness theorem is not the binary-shot theorem proved here. The
conditional known-arc uniqueness used here is exactly §79.2, with its
classical interval Weyl/transmutation attribution, retained in the
[original derivation](../../../replay/heat-continuous-79/author/proof.txt)
and [provenance](../../../replay/heat-continuous-79/provenance.json).

This append adapts the supplied `heat-fixed-geometry/proof.txt` and
`heat-fixed-geometry/hellinger.txt`, with the explicit Hölder constant
spelled out above. The assigned Codex implementation worker prepared this
text. The Omega Institute's prior authorship and CC-BY-4.0 are retained;
self-adjoint spectral calculus, integration by parts, bounded-perturbation
Duhamel, Hellinger affinity and two-point testing are standard ingredients.
This preparation adds no independent-audit, Pro-consensus, literature-wide
priority, formalization or official-acceptance claim.

The fixed-height oscillations exploit the absence of a common modulus of
continuity; the Hölder pairs instead lie in a common bounded class and
have decreasing separation. Both retain exact uniqueness on the same
fixed graph. The results concern the stated independent binary
heat-effect readouts, including arbitrary private feedback, stopping and
source-independent censoring. They supply necessary shot lower bounds,
not a reconstruction algorithm, a matching rate, or a claim about full
quantum-output measurements. Stable reconstruction under coefficient
priors, richer observations and sharp rates remain outstanding. The
different nonunitary loop-stability problem discussed in §78.6 and §79.5
is not resolved by these estimates.

## 追加锚（本行以下为增补区）

## 81. Separated second primitives and no-log adaptive heat lower bounds

This append strengthens §80's necessary binary-shot lower bound on the
same fixed graph, from exponent $2+2/\gamma$ to $2+4/\gamma$, and includes
expected stopping costs. The read pin for the actual §§79–80 is
`8b9e42838d2f5511ccfb5bfa266de8257502de63`. Exact uniqueness retains
Theorem 79.2's designated-pendant hypothesis. All probabilities below
come from the physical heat semigroup. The independent verification and
its precise scope are cited in §81.6.

### 81.1. The unchanged calibrated experiment and localized alternatives

**Proposition 81.1 (Actual continuous hypotheses).** Two junctions
$v_0,v_1$ are joined by the known arc $e_0$ and another arc, each of
length one. Pendant 0 has length $\sqrt2$ and runs from $v_0$ to a
Dirichlet leaf; pendant 1 has length one and runs from $v_1$ to a
Dirichlet leaf. Its coordinate is $x\in[0,1]$, starting at $v_1$.
The first three edge potentials are zero; the baseline on pendant 1
is one. Conductivity, density and derivative coefficients are one.
There are no additional edges, vertex masses, delta couplings or magnetic
fields. Let $\mathcal H$ be the direct sum of edge $L^2$ spaces in
arclength measure, and $P$ the projection onto $L^2(e_0)$.

Fix $b(r)=e^{-1/r}$ for $r>0$, zero otherwise, and put

$$
\sigma(r)=\frac{b(r)}{b(r)+b(1-r)},\qquad
\chi(x)=\sigma(8(x-1/4))\sigma(8(3/4-x)).
$$

Thus $0\leq\chi\leq1$, its support is $K=[1/4,3/4]$, and it is one
on $[3/8,5/8]$. For every integer $n\geq4$ and $0<a\leq1$, define

$$
k=2\pi n,\quad m_n=\|k^{-2}(\chi\sin(kx))''\|_\infty,\quad
G=\frac{a\chi\sin(kx)}{m_n k^2},\quad W=G'',\quad V_{n,a}=1+W.
\tag{81.1}
$$

Extend $G,W$ by zero to the other edges. Let $A$ be the baseline
operator and $B=B_{n,a}=A+W$. Both are $-u''+V_eu$ on edgewise $H^2$
functions continuous at the junctions, zero at the leaves, with zero
sum of into-edge derivatives at each junction. Their common form
domain is the corresponding edgewise $H^1$ space with those value
traces. Inner products are antilinear in the first entry. Potential
continuity is on each closed edge; equality of potential traces from
different incident edges is not assumed.

These hypotheses have coefficient separation exactly $a$, potentials
in $[0,2]$, and

$$
1\leq m_n\leq1+\|\chi'\|_\infty/\pi+\|\chi''\|_\infty/(4\pi^2),
\qquad \|W\|_\infty=a,\qquad
\delta:=\|G\|_\infty\leq a/(2\pi n)^2.
$$

*Proof.* On the plateau the unnormalized second derivative in $m_n$
is $-\sin(kx)$; the plateau contains a period for $n\geq4$.
Expanding the derivative proves the upper bound. Both $G$ and $G'$
vanish near the pendant endpoints, so their zero extensions cause no
junction or leaf distributions. Bounded multiplication by $W$ preserves
the stated operator domain. The unchanged arc and the same designated
pendant 0 have disjoint DD spectra $\{\pi^2j^2\}$ and
$\{\pi^2l^2/2\}$: equality would require $l^2=2j^2$ for positive
integers. Both candidates therefore satisfy precisely Theorem 79.2;
pendant 1's collisions remain unrestricted. Its four calibrated curves
on any nonempty open interval of positive ages retain exact uniqueness.

Put $g=(3+\sqrt2)^{-2}$. A path from a Dirichlet leaf to any point
has length at most $3+\sqrt2$; Cauchy–Schwarz and integration give
$\|u\|_2^2\leq(3+\sqrt2)^2\|u'\|_2^2$. Nonnegative potentials
and spectral calculus consequently give, for $C=A,B$ and $s>0$,

$$
C\geq gI,\qquad \|e^{-sC}\|\leq e^{-gs},\qquad
\|\partial e^{-sC}\|\leq e^{-gs/2}/\sqrt{es},
$$

where $\partial$ denotes edge differentiation. Thus the literal
$e^{-tC}$ is a binary effect, without survival or heat-trace
normalization. $\square$

Every observation below allows any unit complex $u\in P\mathcal H$
and any finite $t\geq0$, with success probability
$p_C(t,u)=\langle u,e^{-tC}u\rangle$. No derivative-energy bound,
positivity or $H^2$ regularity of the packet is imposed. In particular
this includes the four literal preparations of (79.1): for $w=1/8$,
translate $\sqrt{30}w^{-5/2}x(w-x)$, zero outside $[0,w]$, to
$I=[1/4,3/8]$ and $J=[5/8,3/4]$, obtaining $\phi_I,\phi_J$;
use $\phi_I,\phi_J,(\phi_I+\phi_J)/\sqrt2,
(\phi_I+i\phi_J)/\sqrt2$. These are unit $H^1$ packets of derivative
energy $640$. They require no point-impulse approximation.

### 81.2. Separated smoothing and the retained time endpoint

**Lemma 81.2 (Local baseline smoothing).** Fix any real
$\theta\in C_c^\infty(U)$, $U=(1/8,7/8)$ on pendant 1, with
$0\leq\theta\leq1$ and $\theta=1$ on $K$. Write $Q_E$ for edge
multiplication by $1_E$, and set

$$
\begin{gathered}
d=1/8,\quad c=d^2/16,\quad b_0=d^2/32,\quad \kappa=g/4,\qquad
C_0=2^{1/4},\quad C_2=\sqrt{3\sqrt2/e},\\
C_1=\sqrt{2C_0C_2}+2\|\theta'\|_\infty C_0,\qquad
L=(C_0+C_2+2C_1)(1+2/(ec)).
\end{gathered}
$$

For all $s>0$, even the sum of the three norms
$\|Q_Ke^{-sA}P\|$, $\|Q_KAe^{-sA}P\|$ and
$\|Q_K\partial e^{-sA}P\|$ is at most
$L\exp(-\kappa s-b_0/s)$.

*Proof.* The baseline wave propagator has speed at most one in the
actual graph metric. Indeed the exterior energy density
$|z_r|^2+|z_x|^2+V_A|z|^2$ is nonnegative, and its flux across an
outward speed-one front is nonpositive by
$2|\operatorname{Re}(\overline{z_r}z_x)|\leq|z_r|^2+|z_x|^2$.
Kirchhoff fluxes cancel at each junction; at a Dirichlet leaf $z_r=0$.
Starting with supported smooth data and zero initial velocity, zero
exterior energy persists until arrival. The integrated energy inequality
covers fronts passing through vertices. Density of smooth packets
compactly supported inside $e_0$, and $\|\cos(r\sqrt A)\|\leq1$,
extend this assertion to every $L^2$ arc packet. Since
$\operatorname{dist}(U,e_0)\geq d$,
$Q_U\cos(r\sqrt A)P=0$ for $r<d$.

The spectral Gaussian formula
$e^{-sA}=(\pi s)^{-1/2}\int_0^\infty e^{-r^2/(4s)}
\cos(r\sqrt A)\,dr$ and differentiation of its integrable weight give

$$
\|Q_Ue^{-sA}P\|\leq\sqrt2e^{-d^2/(8s)},\qquad
\|Q_UAe^{-sA}P\|\leq\frac{3\sqrt2}{2s}e^{-d^2/(8s)}.
$$

For the derivative, bound the absolute differentiated weight by the
original weight times $1/(2s)+r^2/(4s^2)$ and split the Gaussian into
two equal factors. The two remaining integrals sum to $3\sqrt2/(2s)$.
Geometric means with the global bounds $e^{-gs}$ and
$2e^{-gs/2}/(es)$ yield

$$
Z_0:=\|Q_Ue^{-sA}P\|\leq C_0e^{-c/s-gs/2},\qquad
Z_2:=\|Q_UAe^{-sA}P\|\leq C_2s^{-1}e^{-c/s-gs/4}.
$$

For $z=e^{-sA}u$, local integration by parts against $\theta^2z$
gives $\|\theta z'\|^2\leq Z_0Z_2\|u\|^2+
2\|\theta'\|_\infty Z_0\|u\|\|\theta z'\|$. Absorption gives
$\|Q_Kz'\|\leq(\sqrt{2Z_0Z_2}+2\|\theta'\|_\infty Z_0)\|u\|$,
bounded by $C_1(1+s^{-1/2})e^{-c/s-gs/4}\|u\|$.
Finally $(1+s^{-1})e^{-c/s}\leq(1+2/(ec))e^{-c/(2s)}$ proves the
stated $L$. Only the fixed baseline is differentiated. $\square$

**Lemma 81.3 (Full output for restricted input).** With the same fixed
constants, put

$$
R=L\left[1+\frac{20}{3g}+\frac{4\sqrt\pi}{\sqrt{eg}}\right].
\qquad
\|(e^{-tB}-e^{-tA})P\|\leq R\delta e^{-\kappa t-b_0/t}
\quad(t>0).
\tag{81.2}
$$

The difference is zero at $t=0$. Constants are independent of $n,a,t,u$.

*Proof.* Write $S(r)=e^{-rB}$, $T(s)=e^{-sA}$. Bounded-perturbation
Duhamel gives $S(t)-T(t)=-\int_0^tS(t-s)WT(s)\,ds$.
In its pairing against $v\in\mathcal H$, $u\in P\mathcal H$, let
$x=S(t-s)v$, $z=T(s)u$, $J(s)=\langle x,Gz\rangle$.
For $0<s<t$ the actual strong domains and two spatial integrations give

$$
\begin{aligned}
\langle x,Wz\rangle
&=-\langle Bx,Gz\rangle-\langle x,GAz\rangle
 +2\int_KG\overline{x'}z'+\langle x,G(V_B+V_A)z\rangle,\\
J'(s)&=\langle Bx,Gz\rangle-\langle x,GAz\rangle.
\end{aligned}
$$

There are no spatial boundary terms. Integrating first on truncated
time intervals and using $GP=0$ gives the exact identity

$$
\begin{aligned}
\langle v,(S(t)-T(t))u\rangle
={}&\langle v,GT(t)u\rangle
 +2\int_0^t\langle S(t-s)v,GAT(s)u\rangle\,ds\\
&-2\int_0^t\!\int_KG\overline{(S(t-s)v)'}(T(s)u)'\,ds\\
&-\int_0^t\langle S(t-s)v,G(V_B+V_A)T(s)u\rangle\,ds.
\end{aligned}
$$

The initial endpoint is zero; the terminal vector $GT(t)u$ is retained.
Since $|V_B+V_A|\leq3$ on $K$, the absolute pairing for unit inputs
is at most, with $E(s)=e^{-\kappa s-b_0/s}$,

$$
\delta L\left[E(t)+5\int_0^te^{-g(t-s)}E(s)\,ds
 +\frac2{\sqrt e}\int_0^t(t-s)^{-1/2}e^{-g(t-s)/2}E(s)\,ds\right].
$$

All integrals are absolutely convergent: the only output derivative
has the integrable exponent $-1/2$, and Lemma 81.2 controls the input
endpoint. Strong continuity justifies the endpoint limits in the
identity. Since $e^{-b_0/s}\leq e^{-b_0/t}$, the two convolutions are
bounded by $E(t)/(g-\kappa)$ and
$E(t)\sqrt\pi/\sqrt{g/2-\kappa}$. This is exactly (81.2).
No derivative of the varying potential or nonintegrable
$\|Be^{-(t-s)B}\|$ bound has been used. $\square$

### 81.3. All-age binary Hellinger bound without a logarithm

**Theorem 81.4 (Uniform one-shot bound).** In the sum-of-squares
convention $H^2(\operatorname{Ber}(p),\operatorname{Ber}(q))=
(\sqrt p-\sqrt q)^2+(\sqrt{1-p}-\sqrt{1-q})^2$, set

$$
D=\frac{R^2}{(2\pi)^4}\left[\frac54+\frac1{8eb_0g}\right].
\qquad
\sup_{\substack{t\geq0\ \mathrm{finite}\\u\in P\mathcal H,\ \|u\|=1}}
H^2(\operatorname{Ber}(p_A(t,u)),\operatorname{Ber}(p_B(t,u)))
\leq D\frac{a^2}{n^4}.
\tag{81.3}
$$

*Proof.* Write $T(s)=e^{-sA}$, $S(s)=e^{-sB}$. For $t>0$, the full
half-age vectors and (81.2) give

$$
(\sqrt{p_A}-\sqrt{p_B})^2
=(\|T(t/2)u\|-\|S(t/2)u\|)^2
\leq R^2\delta^2e^{-\kappa t-4b_0/t}.
$$

This holds even for complex packets with arbitrarily small success
probabilities; no success-probability floor is assumed. For
$q_C=1-p_C\geq1-e^{-gt}$, (81.2) gives

$$
(\sqrt{q_A}-\sqrt{q_B})^2
\leq\frac{R^2\delta^2e^{-2\kappa t-2b_0/t}}{4(1-e^{-gt})}.
$$

Use $(1-e^{-gt})^{-1}\leq1+(gt)^{-1}$ and
$\sup_{t>0}t^{-1}e^{-2b_0/t}=1/(2eb_0)$, then
$\delta\leq a/(2\pi n)^2$. At zero age both laws are deterministic
success. This proves the bound at arbitrarily short and long ages.
$\square$

### 81.4. Private adaptive stopping: finite caps and expected shots

**Theorem 81.5 (Transcript bounds with exact cost quantifiers).** Fix
$n,a$ and the pair $(A,B_{n,a})$ before drawing a common
hypothesis-independent private seed. Include all later random coins in
that seed. A measurable policy may choose each fresh independent
binary-effect shot's unit complex arc packet and finite age $t\geq0$
from its seed and previous replies, or stop. There is no maximum-age
or total-evolution-time premise. Let $P_0,P_1$ be its completed transcript
laws, possibly recording every action and stop marker, and put
$\Delta=Da^2/n^4$.

If the shot count $\tau\leq N$ deterministically, then

$$
H^2(P_0,P_1)\leq N\Delta,\qquad
\operatorname{TV}(P_0,P_1)\leq\min\{1,\sqrt{N\Delta}\}.
\tag{81.4}
$$

Without a deterministic cap, assume separately
$m_0=\mathbb E_A\tau<\infty$ and
$m_1=\mathbb E_{B_{n,a}}\tau<\infty$, with expectations over the
seed and outcomes under their respective hypotheses. Then

$$
H^2(P_0,P_1)\leq\frac{\Delta}{2}(m_0+m_1),\qquad
\operatorname{TV}(P_0,P_1)
\leq\min\{1,\sqrt{\Delta(m_0+m_1)/2}\}.
\tag{81.5}
$$

Both bounds also hold after hiding the seed or any common
source-independent censoring. Testing errors each at most
$0\leq\eta<1/2$ require, respectively,

$$
N\geq\frac{(1-2\eta)^2n^4}{Da^2},\qquad
\frac{m_0+m_1}{2}\geq\frac{(1-2\eta)^2n^4}{Da^2}.
\tag{81.6}
$$

In particular the latter bounds $\max\{m_0,m_1\}$. It does not
assert the same lower bound for each expectation separately.

*Proof.* Condition on seed $r$ and pad stopped histories by a common
deterministic symbol. At a common history the action is the same under
both hypotheses, so Theorem 81.4 bounds the next-reply squared Hellinger
distance by $\Delta$ if active and by zero otherwise. If
$\mathcal A_k(r)=\sum_h\sqrt{P_0^r(h)P_1^r(h)}$ is padded affinity,
then $\mathcal A_{k+1}\geq(1-\beta)\mathcal A_k$, where
$\beta=\min\{1,\Delta/2\}$. Since $\mathcal A_0=1$, integrating
against the common seed law gives
$H^2\leq2[1-(1-\beta)^N]\leq N\Delta$, including $N=0$.

For the expected-cost claim, retaining only active histories instead
gives the exact useful deficit bound

$$
\begin{aligned}
\mathcal A_k(r)-\mathcal A_{k+1}(r)
&\leq\frac\Delta2\sum_{h\,\mathrm{active}}
        \sqrt{P_0^r(h)P_1^r(h)}\\
&\leq\frac\Delta4\left[P_0^r(\tau>k)+P_1^r(\tau>k)\right].
\end{aligned}
$$

This includes initial stopping. Integrate over $r$, sum
$k=0,\ldots,N-1$, and use $H^2=2(1-\mathcal A)$ to obtain
$H^2(P_{0,N},P_{1,N})\leq\frac\Delta2
[\mathbb E_A\min(\tau,N)+\mathbb E_B\min(\tau,N)]$
for the joint seed/padded-prefix laws. Finite $m_0,m_1$ imply almost
sure stopping under both hypotheses. Map each prefix stopped by $N$
to its full transcript and all unfinished prefixes to a distinct marker.
Under each hypothesis this law differs in TV from the completed law
by at most $P_i(\tau>N)\to0$. Since $H^2\leq2\operatorname{TV}$,
the Hellinger distances converge as well. Data processing and monotone
convergence therefore prove (81.5). Actions are determined by seed and
history and add no likelihood factors. Finally $\operatorname{TV}\leq H$
and the testing error sum is at least $1-\operatorname{TV}$, proving
(81.6). $\square$

### 81.5. The same Hölder class and the stronger necessary sample rate

**Corollary 81.6 (Uniform accuracy, including worst expected cost).**
Fix $0<\gamma\leq1$, $M>0$ and $0\leq\eta<1/2$. Keep all lengths
and the other three potentials fixed as above, and use exactly

$$
\mathcal C_{\gamma,M}=\{V\in C([0,1]):0\leq V\leq2,
\ [V]_\gamma\leq M\},\qquad
[V]_\gamma=\sup_{x\ne y}\frac{|V(x)-V(y)|}{|x-y|^\gamma}.
$$

Let $c_j=\|\chi^{(j)}\|_\infty$, and define the original constants

$$
L_\chi=2\pi+3c_1+\frac{3c_2}{2\pi}+\frac{c_3}{4\pi^2},\qquad
c_\gamma=\min\left\{1,\frac{M}{2^{1-\gamma}L_\chi^\gamma}\right\}.
$$

For every $0<\varepsilon\leq c_\gamma/(3\cdot8^\gamma)$, any
estimator in Theorem 81.5's experiment satisfying
$P_V(\|\widehat V-V\|_\infty\leq\varepsilon)\geq1-\eta$
for **every** $V\in\mathcal C_{\gamma,M}$ necessarily obeys

$$
\mathcal N\geq
\frac{(1-2\eta)^2c_\gamma^{4/\gamma}}
 {D\,2^{4+2\gamma}\,3^{2+4/\gamma}}
\varepsilon^{-2-4/\gamma}.
\tag{81.7}
$$

Here $\mathcal N$ can be a deterministic uniform shot cap $N$, or
the worst expected count $\sup_{V\in\mathcal C_{\gamma,M}}
\mathbb E_V\tau$. In the latter statement a finite uniform expectation
bound suffices, with no deterministic cap; an infinite supremum makes
the lower bound immediate.

*Proof.* Differentiating (81.1), using $m_n\geq1$, gives
$\|W'\|_\infty\leq a[k+3c_1+3c_2/k+c_3/k^2]\leq aL_\chi n$.
Together with $\|W\|_\infty=a$, interpolation of
$\min\{2a,aL_\chi n|x-y|\}$ gives
$[1+W]_\gamma\leq2^{1-\gamma}L_\chi^\gamma an^\gamma$.
Set $a=c_\gamma n^{-\gamma}$. Both candidates are in this single
fixed edgewise class, with full $C^{0,\gamma}$ norms at most $2+M$.
The smooth adverse examples impose no extra ambient regularity or
packet approximation assumption.

Put $K_\varepsilon=(c_\gamma/(3\varepsilon))^{1/\gamma}\geq8$
and $n=\lfloor K_\varepsilon\rfloor$. Then $n\geq4$ and
$K_\varepsilon/2\leq n\leq K_\varepsilon$. The exact separation
$a\geq3\varepsilon>2\varepsilon$ lets nearest-candidate
classification turn the estimator into a test with both errors at most
$\eta$. In either cost convention (81.6) implies
$\mathcal N\geq(1-2\eta)^2n^{4+2\gamma}/(Dc_\gamma^2)$;
substitution proves (81.7). The pair is fixed before the private seed.
$\square$

### 81.6. Independent verification, attribution and remaining scope

The primary derivation is `heat-separated-oscillation/proof.txt`
(SHA-256 `ad7eef5ae1139f1ecd05b9ef6abbc08f10d3d59e3e946fdec16e39bab79aea8d`).
The separate-context independent verification
`heat-second-primitive-audit/audit.txt`, dated 11 December 2026
(SHA-256 `2967a4ab34bd626067ad0e7ddb878f10cc1fea15805fa583c3e807608ffabe8d`),
approves the actual domains, finite propagation and local derivatives,
retained time endpoint, all-age half-vector argument, explicit constants
$L,R,D,L_\chi,c_\gamma$ and (81.7)'s constant for finite caps.
That review expressly excluded expected-budget policies. The expected-shot
extension in §81.4 was separately checked during this preparation from
`heat-second-primitive/expected-shots.txt`: the active-history deficit,
both expectation quantifiers and the completed-transcript limit are
proved above. The local input/verification receipt records exact hashes
and the §79–80 byte ranges read with no-lazy-fetch `git show` at the pin.
There is one supplied independent audit, not multi-reviewer consensus.

The topology and prior source comparison remain §79.5's. Avdonin–Edward,
[arXiv:2508.10121v1](https://arxiv.org/abs/2508.10121v1), Definition 1.1
and Theorem 1, use full eigenvalue and normalized internal/boundary
eigenfunction-derivative data; that is a different observation theorem.
Theorem 79.2's classical interval Weyl/transmutation attribution and the
Omega Institute's existing authorship and CC-BY-4.0 are retained.
Integration by parts, spectral calculus, finite propagation, Duhamel,
affinity and two-point testing are standard ingredients.

These are necessary lower bounds for fresh binary heat-effect shots,
including private feedback, stopping and common censoring. The stronger
vector estimate restricts inputs to the calibrated arc and bounds the
full output; it does not infer a full-vector bound from a compression.
Noiseless exact-curve uniqueness is consistent with these statistical
obstructions. Decreasing amplitudes on a Hölder ball do not establish
inverse discontinuity there. Stable reconstruction, matching upper
rates, optimality and collective quantum-output observations remain
outside the result. This is a prepared analytic append; no publication,
official acceptance, Lean/kernel verification or literature-wide
priority is asserted.

## 追加锚（本行以下为增补区）

## 82. Entire pendant transfer and exponential shot cost on the fixed ring

This continuation uses exactly the graph, coordinates, form domain and fresh
binary heat-effect experiment of Theory §§79–81, read at source revision
18c7dafc4c75c5f2d8b3f353e89c9a69581ed6a5. It strengthens the necessary sample
rate on a Hölder class. The alternatives constructed below are supported away
from the observed arc by one fixed positive graph distance. Existing source
bytes, numbering, authorship and licenses are retained by this append.

The [approved proof input](../../../replay/heat-exponential-82/audit/append-ready-proof.txt),
[independent APPROVE audit](../../../replay/heat-exponential-82/audit/audit.txt),
[source evidence](../../../replay/heat-exponential-82/audit/source-evidence.txt), and
[earlier Pro opinion](../../../replay/heat-exponential-82/pro/answer.txt) are preserved
verbatim with their identities in [provenance](../../../replay/heat-exponential-82/provenance.json).
The publication below renders that proof as mathematics and names its canonical
formalization targets; the approval concerns this scoped mathematical claim.

### 82.1. Statement in the original physical experiment

Fix the four-edge graph of Proposition 81.1. The arcs $e_0$ and a each have
length one and join $v_0$ to $v_1$. Pendant $p_0$ has length $\sqrt2$, begins at $v_0$
and ends at a Dirichlet leaf. Pendant $p_1$ has length one, begins at $v=v_1$
and ends at the other Dirichlet leaf. The potentials on $e_0,a,p_0$ are zero;
the potential V on $p_1$ is the only variable coefficient. Conductivity,
density and derivative coefficients are one. Vertex conditions are continuity
and zero sum of into-edge derivatives. There are no other edges, vertex
masses, delta couplings or magnetic fields. Potentials are continuous on
each closed edge; their values on different incident edges need not agree.

Write H for the direct sum of the edge $L^2$ spaces in arclength measure, P for
compression to the whole calibrated arc $e_0$, and

$$
\mathcal D=\{u\in\bigoplus_e H^1(e):u\text{ is continuous at both junctions and zero at both Dirichlet leaves}\}.
$$

Use inner products antilinear in the first entry. The common closed form is

$$
h_V(\phi,u)=\sum_e\int_e\bigl[\overline{\phi'}u'+V_e\overline\phi u\bigr].
$$

and $A_V$ is its self-adjoint Kirchhoff operator. Put

$$
\ell_{\rm tot}=3+\sqrt2,\qquad g=\ell_{\rm tot}^{-2},\qquad a=\frac1{2(3+\sqrt2)^2}=\frac g2.
$$

Then $0<a<\min(g,\pi^2)$. A path from a Dirichlet leaf and Cauchy–Schwarz give
$\|u\|^2\le\ell_{\rm tot}^2\|u\prime\|^2$. Every nonnegative potential considered below
therefore satisfies $A_V\ge g$, with the same g.

Fix $0<\gamma\le1$ and $M>0$. Set $K=[1/4,3/4]$ in the coordinate of $p_1$ and let

$$
\mathcal K_{\gamma,M}=\{V\in C([0,1]):\tfrac12\le V\le\tfrac32,\ V=1\text{ off }K,\ [V]_\gamma\le M\}.
$$

Here $[V]_\gamma=\sup_{x\ne y}|V(x)-V(y)|/|x-y|^\gamma$, so this is a compact
subset of $C([0,1])$, and its full Hölder norms are at most $3/2+M$. The graph
distance from K to the closure of $e_0$ is $d=1/4$, independent of precision.
This subclass lies in the original $\mathcal C_{\gamma,M}$ of Corollary 81.6.

**Theorem 82.1 (Fixed-ring exponential adaptive shot cost).** There exist $b,c,C>0$ and $n_0$, depending only on this fixed class
and geometry, such that for every integer $n\ge n_0$ there are $V_n,W_n$ in
$\mathcal K_{\gamma,M}$, symmetric about the baseline 1, with

$$
\begin{aligned}
\|V_n-W_n\|_\infty&=2b n^{-\gamma},\\
\sup_{t\ge0}\|P(e^{-tA_{V_n}}-e^{-tA_{W_n}})P\|&\le C e^{-cn}.
\end{aligned}\tag{82.1}
$$

For every fixed $0\le\alpha<1/2$, there are $c_\alpha>0$ and $\varepsilon_0>0$ such
that every measurable estimator in the original causal experiment with

$$
\mathbb P_V(\|\widehat V-V\|_\infty\le\varepsilon)\ge1-\alpha\qquad\text{for every }V\in\mathcal K_{\gamma,M}
$$

satisfies, for $0<\varepsilon<\varepsilon_0$,

$$
\sup_{V\in\mathcal K_{\gamma,M}}\mathbb E_V N\ge\exp(c_\alpha\varepsilon^{-1/\gamma}).\tag{82.2}
$$

The same conclusion holds on the larger original class $\mathcal C_{\gamma,M}$.
It also bounds any deterministic uniform shot cap. N counts fresh binary
shots, with expectations over both the private seed and the replies under
the indicated V. At each active step the policy may select any unit complex
u in $PH$ and any finite age $t\ge0$, or stop, using its seed and previous
replies. All later private coins may be included in the initial seed.

The success probability is exactly

$$
p_V(t,u)=\langle u,e^{-tA_V}u\rangle.
$$

These are probabilities because $0\le e^{-tA_V}\le e^{-gt}I\le I$. There is no
survival conditioning, heat-trace normalization, packet energy restriction,
maximum age, or total-evolution-time restriction. At age zero every shot
succeeds deterministically. The alternatives are fixed before the private
seed is drawn. All statements below retain this experiment and stopping rule.

The untouched arc a and designated clean pendant $p_0$ have DD spectra
$\{\pi^2k^2:k\ge1\}$ and $\{\pi^2m^2/2:m\ge1\}$. Their intersection is empty since
$m^2=2k^2$ has no positive integer solution. Thus every constructed potential
remains in Theorem 79.2's exact labelled uniqueness class. No restriction
on collisions involving the varying pendant $p_1$ is imposed.

Proof of Theorem 82.1. Lemmas 82.2–82.6 establish the Fourier, separation,
scalar impedance and entire-coefficient estimates in the stated physical model.
Proposition 82.7 constructs the pair in (82.1) inside the fixed compact subclass.
Proposition 82.8 applies to every permitted private causal policy and proves
(82.2), including worst expected cost and deterministic caps. Its final testing
argument applies unchanged to a uniformly accurate estimator on the larger
original class, since that class contains the subclass. The detailed proofs of
all these steps follow.

### 82.2. Difference Fourier inversion, including age zero

**Lemma 82.2 (Difference Fourier inversion).** For every $V,W\in\mathcal K_{\gamma,M}$,
the compressed heat difference has a norm-continuous exponentially weighted
zero extension to $\mathbb R$, both it and its Fourier transform are norm
integrable, and (82.3) holds for every $t\ge0$, including zero.

Proof.

Write $R_V(z)=(A_V-z)^{-1}$, for $\operatorname{Re}z=a$, and

$$
\begin{aligned}
S_{V,W}(z)&=P(R_V(z)-R_W(z))P,\\
F_{V,W}(t)&=P(e^{-tA_V}-e^{-tA_W})P,\qquad t\ge0.
\end{aligned}
$$

Let Q be multiplication by $W-V$, zero on the other edges. It is bounded,
supported in K, and $\|Q\|\le1$. Bounded perturbation gives the common operator
domain and the Duhamel estimate

$$
\|F_{V,W}(t)\|\le t\|V-W\|_\infty e^{-gt}.
$$

For $t>0$ each heat operator is continuous in operator norm. The estimate
at zero gives $F_{V,W}(0)=0$ and norm continuity there. Consequently

$$
G(t)=\begin{cases}e^{at}F_{V,W}(t),&t\ge0,\\0,&t<0.\end{cases}
$$

is norm continuous on R and belongs to $L^1(\mathbb R;\mathcal B(PH))$. In particular its
range is separable for Bochner integration. The Laplace formula yields

$$
\int_{\mathbb R}e^{iyt}G(t)\,dt=S_{V,W}(a+iy).
$$

This formula follows either by the two norm-integrable Laplace integrals,
or first on scalar matrix elements and then by the uniform integrable
norm bounds. The resolvent identity and the common floor give

$$
S_{V,W}(z)=PR_V(z)QR_W(z)P,\qquad\|S_{V,W}(a+iy)\|\le\frac{\|Q\|}{(g-a)^2+y^2}.
$$

Thus the transform also belongs to $L^1(\mathbb R;\mathcal B(PH))$. Norm-valued Fourier
inversion now holds at every real t, since G is continuous. Equivalently,
one may apply scalar Fourier inversion to arbitrary matrix elements and
use the absolutely convergent operator integral. For every $t\ge0$,

$$
F_{V,W}(t)=\frac{e^{-at}}{2\pi}\int_{\mathbb R}e^{-iyt}S_{V,W}(a+iy)\,dy.\tag{82.3}
$$

The use of the difference is essential to its stated continuity at zero;
no norm continuity of an individual heat semigroup at zero is needed.

### 82.3. Separated high frequencies on the actual Kirchhoff form

**Lemma 82.3 (Separated Kirchhoff resolvent tail).** Uniformly over the same
class, the actual Kirchhoff form gives (82.6) for $Y=|y|\ge1$ and the
integrated tail (82.7) for $R\ge1$, with $d=1/4$,
$\theta=1/32$ and $c_0=2\theta d$.

Proof.

Fix $Y=|y|\ge1$, $z=a+iy$, and any bounded real 1-Lipschitz function f on
the metric graph. For real $\xi\ge0$ put $M_f=e^{\xi f}$. Multiplication by
$M_f$ and $M_f^{-1}$ preserves D in both directions: the multipliers have
one common value at each junction and preserve the zero leaf traces.
Only form-domain preservation is used; preservation of the Kirchhoff
operator domain by a multiplier is neither assumed nor needed.

The weak form of $M_f(A_V-z)M_f^{-1}$ is

$$
t_\xi(\phi,u)=h_V(M_f\phi,M_f^{-1}u)-z\langle\phi,u\rangle.
$$

With the antilinear-first convention, direct differentiation gives

$$
t_\xi(\phi,u)-t_0(\phi,u)=\sum_e\int_e\left[-\xi f'\overline{\phi'}u+\xi f'\overline\phi u'-\xi^2(f')^2\overline\phi u\right].\tag{82.4}
$$

The potential and mass terms cancel their weights exactly. Let
$B=(A_V+Y)^{-1/2}$. Then B maps H bijectively onto D equipped with the
$(A_V+Y)$ form norm, and

$$
\|B\|\le Y^{-1/2},\qquad\|(Bh)'\|\le\|h\|.
$$

Define the bounded sandwiched operator $T_\xi$ on H by

$$
\langle h,T_\xi k\rangle=t_\xi(Bh,Bk).
$$

Its unperturbed inverse is bounded uniformly: by spectral calculus,

$$
T_0=(A_V-z)(A_V+Y)^{-1},\qquad\|T_0^{-1}\|=\sup_{\lambda\ge g}\frac{\lambda+Y}{|\lambda-a-iy|}\le3.
$$

Indeed $\lambda-a\ge\lambda/2$, so $\lambda+Y\le2(\lambda-a)+Y$, and
Cauchy–Schwarz bounds this last expression by $\sqrt5|\lambda-a-iy|$.
Formula (82.4) gives

$$
\|T_\xi-T_0\|\le\frac{2\xi}{\sqrt Y}+\frac{\xi^2}Y.
$$

Choose $\theta=1/32$ and $\xi=\theta\sqrt Y$. Then
$3(2\theta+\theta^2)=195/1024<1/2$. Neumann inversion gives $\|T_\xi^{-1}\|\le6$.
The precise recovery of the weighted resolvent is

$$
M_fR_V(z)M_f^{-1}=BT_\xi^{-1}B.\tag{82.5}
$$

For completeness, $u=BT_\xi^{-1}Bh$ solves $t_\xi(\phi,u)=\langle\phi,h\rangle$
for every phi in D, because each phi can be written Bk. Replacing phi
by $M_f^{-1}\psi$ shows that $M_f^{-1}u$ solves the original resolvent equation
with source $M_f^{-1}h$. This proves (82.5), without commuting B with
either multiplier. It follows that $\|M_fR_V(z)M_f^{-1}\|\le6/Y$.

Take $f(x)=\min(d,\operatorname{dist}(x,K))$, which is zero on K and d on $e_0$. Then

$$
\|PR_V(a+iy)1_K\|\le6Y^{-1}e^{-\theta d\sqrt Y}.
$$

The choice -f, or the adjoint estimate at conjugate z, gives the reverse
direction with the same bound. The proof is uniform over V, W and both
signs of y. The localized resolvent identity therefore implies

$$
\|S_{V,W}(a+iy)\|\le36\|Q\|Y^{-2}e^{-2\theta d\sqrt Y}.\tag{82.6}
$$

In particular, with $c_0=2\theta d>0$, for every $R\ge1$,

$$
\int_{|y|>R}\|S_{V,W}(a+iy)\|\,dy\le72\|Q\|R^{-1}e^{-c_0\sqrt R}\le72e^{-c_0\sqrt R}.\tag{82.7}
$$

All constants are uniform on the fixed class. This is a genuine
separation estimate through the graph, using its continuous vertex form.

### 82.4. Entire pendant data and a nonzero denominator on the line

**Lemma 82.4 (Entire endpoint data and zero-free-line modulus).** The endpoint
solutions defined below are entire of order at most $1/2$, have real Taylor
coefficients continuous in $V$, obey the uniform growth bound (82.8), and
satisfy (82.9) with one $\sigma_0>0$ for the entire fixed compact class.

Proof.

On the actual $p_1$ coordinate $0\le x\le1$, beginning at v, define $c_V(x,z)$
and $s_V(x,z)$ by

$$
u''=(V-z)u,\qquad(c_V(0,z),c'_V(0,z))=(1,0),\qquad(s_V(0,z),s'_V(0,z))=(0,1).
$$

Write $c_V(z)=c_V(1,z)$ and $s_V(z)=s_V(1,z)$. The first-order system's
Picard series converges uniformly on compact z-disks: the jth iterated
integral is bounded by a constant to the jth power divided by j! on
each such disk. Thus these endpoint functions are entire in z. For
$q=\sqrt{1+|z|}$, the vector $(u,u\prime/q)$ solves a system with matrix

$$
\begin{pmatrix}0&q\\(V-z)/q&0\end{pmatrix},
$$

whose norm is at most Cq uniformly on [0,1]. Both scaled initial vectors
have bounded norm. Gronwall gives

$$
|c_V(z)|+|s_V(z)|\le C\exp(C\sqrt{1+|z|}).\tag{82.8}
$$

The entire order is at most 1/2. The reality of V gives
$c_V(\bar z)=\overline{c_V(z)}$ and $s_V(\bar z)=\overline{s_V(z)}$; hence their
Taylor coefficients at zero are real. The Volterra equations and
Gronwall also imply continuity in V in the uniform norm, uniformly
on every compact z-disk. Cauchy's coefficient formula then proves
continuity of every Taylor coefficient in V.

There exists $\sigma_0>0$ such that

$$
|s_V(a+iy)|\ge\sigma_0\qquad(V\in\mathcal K_{\gamma,M},\ y\in\mathbb R).\tag{82.9}
$$

First, $s_V(z)=0$ exactly at the isolated pendant's DD eigenvalues:
a nonzero solution with zero values at both ends is a scalar multiple
of $s_V(x,z)$. Self-adjointness makes these eigenvalues real, and the
Dirichlet Poincaré inequality gives $\lambda_1^{DD}\ge\pi^2+1/2$. Our choice
$a<\pi^2$ excludes zeros on the entire line. For any fixed Y_0, compactness
of $\mathcal K_{\gamma,M}$, continuity in V and y, and this absence of zeros give
a positive minimum for $|y|\le Y_0$.

To control unbounded y uniformly, let $\kappa^2=-z$ with $\operatorname{Re}\kappa=r>0$.
For large |y|, $r\ge c\sqrt{|y|}$ and $|\kappa|$ is comparable to $\sqrt{|y|}$.
The exact Volterra equation is

$$
s_V(x,z)=\frac{\sinh(\kappa x)}\kappa+\int_0^x\frac{\sinh(\kappa(x-t))}\kappa V(t)s_V(t,z)\,dt.
$$

Since $|\sinh(\kappa h)|\le e^{rh}$ for $h\ge0$, Gronwall gives

$$
e^{-rx}|s_V(x,z)|\le|\kappa|^{-1}\exp(\|V\|_\infty/|\kappa|).
$$

Substitution back in the integral gives

$$
\left|s_V(1,z)-\frac{\sinh\kappa}\kappa\right|\le C\frac{e^r}{|\kappa|^2}.
$$

Also $|\sinh\kappa|\ge\sinh r\ge e^r/3$ for sufficiently large r.
Increasing Y_0 uniformly therefore yields

$$
|s_V(a+iy)|\ge\frac{e^r}{6|\kappa|},\qquad |y|\ge Y_0.
$$

This lower bound tends uniformly to infinity as |y| grows. Together
with the compact portion it proves (82.9). It is the modulus that has
a positive lower bound; no real positivity of a complex $s_V$ is asserted.

### 82.5. The actual core impedance and compressed rank-one identity

**Lemma 82.5 (Actual scalar impedance reduction).** On $\operatorname{Re}z=a$,
eliminating only the varying pendant adds the positive scalar form term
$m_V(z)\overline{\phi(v)}u(v)$ to the core. The auxiliary form-dual vectors
$k_V(z)=PR_V(z)\delta_v$ are uniformly bounded, and the exact compressed
bilinear rank-one identity (82.11) and bound (82.12) hold.

Proof.

Remove the interior of pendant $p_1$ and retain v as a core vertex. The
core still contains both arcs and $p_0$ with their original conditions.
For a source supported on the core, the unique pendant extension of
an attachment value $u(v)$ at a line point $z=a+iy$ is

$$
u(x)=u(v)[c_V(x,z)-m_V(z)s_V(x,z)],\qquad m_V(z)=\frac{c_V(z)}{s_V(z)},\qquad u'(0)=-m_V(z)u(v).
$$

For any $H^1$ test function with the same vertex value and zero leaf trace,
integration by parts along the pendant gives

$$
\int_0^1\bigl[\overline{\phi'}u'+(V-z)\overline\phi u\bigr]=-\overline{\phi(v)}u'(0)=+m_V(z)\overline{\phi(v)}u(v).\tag{82.10}
$$

Thus the reduced core form is exactly

$$
t_V^{\rm core}(z)(\phi,u)=h_{\rm core}(\phi,u)-z\langle\phi,u\rangle_{\rm core}+m_V(z)\overline{\phi(v)}u(v).
$$

The scalar sign is positive. In terms of the physical into-edge
derivatives, the pendant contributes $-m_Vu(v)$, so the core derivatives
sum to $+m_Vu(v)$. This is the same condition encoded by (82.10), and
agrees with the rooted pendant DN and the positive diagonal addition
in the existing equation (79.2).

The reduced equation is equivalent to the full Kirchhoff equation:
restriction of a full solution gives the reduced equation, and the
unique pendant extension of a reduced solution gives the full equation.
This also proves invertibility for core form-dual sources. Indeed such
a source extends to the full form dual by restricting test functions
to the core; the full form resolvent is invertible since $a<g$.

Point evaluation at v is a bounded form-dual datum. Let $\delta_v(\phi)=\overline{\phi(v)}$ and let $k_V(z)=PR_V(z)\delta_v$, using the full form-dual
resolvent. This is an auxiliary proof datum, not an extra observation.
The uniform graph trace inequality and $V\ge0$ give

$$
|u(v)|\le C\|(A_V+1)^{1/2}u\|.
$$

The form-dual-to-form extension of the resolvent satisfies

$$
\|R_V(a+iy)\|_{\mathcal D_V^*\to\mathcal D_V}\le\sup_{\lambda\ge g}\frac{\lambda+1}{|\lambda-a-iy|}\le2(1+1/g),
$$

where $\mathcal D_V$ has norm $\|(A_V+1)^{1/2}u\|$ and $\mathcal D_V^*$ is its dual with the
H pairing. Hence $\|R_V(a+iy)\delta_v\|_{\mathcal D_V}\le C$ and $\|k_V(a+iy)\|\le C$,
uniformly in V and y. These form norms are uniformly equivalent to
the fixed graph $H^1$ norm.

Subtract the two reduced core equations for a source f in $PH$. If
$u_W$ is its solution under W, then

$$
u_V-u_W=(m_W-m_V)u_W(v)R_V(z)\delta_v
$$

on the core. Real-coefficient resolvents are symmetric for the bilinear
pairing $\int uf$, even at complex z. Explicitly the form
$t_V^{\rm core}(z)(\bar\phi,u)$ is complex bilinear and symmetric, so testing
the equations for $u_W$ and $R_W\delta_v$ against each other gives

$$
u_W(v)=\int_{e_0}k_W(z,x)f(x)\,dx.
$$

It follows that the exact compressed identity is

$$
S_{V,W}(z)f=(m_W(z)-m_V(z))k_V(z)\int_{e_0}k_W(z,x)f(x)\,dx.\tag{82.11}
$$

Thus this is a bilinear transpose at the same z, not a Hermitian
adjoint at that z. Equivalently its second factor is the adjoint of
$k_W(\bar z)$. Cauchy–Schwarz and the uniform vector bounds give

$$
\|S_{V,W}(a+iy)\|\le C|m_V(a+iy)-m_W(a+iy)|.\tag{82.12}
$$

The identity passes through the real Kirchhoff core; it does not treat
the pendant as separately measured or impose new decoupled vertex
conditions on the physical graph.

### 82.6. Linear real constraint count at the quadratic frequency scale

**Lemma 82.6 (Linear real Taylor matching).** There exist fixed $A,B>0$ such
that, for every sufficiently large $L$, equality of the Taylor coefficients
of degrees $0,\ldots,m-1$ of both endpoint solutions, where
$m=\lceil BL\rceil$, implies (82.14). This requires at most $2m$ continuous
real constraints, with frequency cutoff $R=AL^2$.

Proof.

Let $L\ge1$ and $R=AL^2$, with $A\ge1$ fixed large enough that
$c_0\sqrt A\ge3$. By (82.7), the Fourier tail is at most $Ce^{-3L}$.
Increasing the lower threshold on L ensures $R\ge a$. By (82.8), on $|z|\le4R$,

$$
|c_V(z)|+|s_V(z)|\le C\exp(D_A L),
$$

where $D_A$ is fixed. If the first m Taylor coefficients, of degrees
$0,\ldots,m-1$, of both c and s agree for V and W, Cauchy's estimate and
the geometric sum give on $|z|\le2R$

$$
|c_V(z)-c_W(z)|+|s_V(z)-s_W(z)|\le C\exp(D_A L)2^{-m}.\tag{82.13}
$$

For $|y|\le R$ the line points satisfy $|a+iy|\le2R$. Using (82.9) and

$$
m_V-m_W=\frac{(c_V-c_W)s_W+c_W(s_W-s_V)}{s_Vs_W},
$$

we obtain

$$
\sup_{|y|\le R}|m_V(a+iy)-m_W(a+iy)|\le C\exp(2D_A L)2^{-m}.
$$

Choose $B\ge(2D_A+4)/\log2$ and put $m=\lceil BL\rceil$. Then this bound is
at most $Ce^{-4L}$. Combining (82.12), integration over a line segment
of length $2R$, and (82.7), gives

$$
\int_{\mathbb R}\|S_{V,W}(a+iy)\|\,dy\le C[Re^{-4L}+e^{-3L}]\le Ce^{-2L}.
$$

Formula (82.3) proves

$$
\sup_{t\ge0}\|F_{V,W}(t)\|\le Ce^{-2L}\le Ce^{-L}.\tag{82.14}
$$

There are at most $2m$ real constraints: m coefficients of c and m of s.
Their reality is why no additional real-imaginary factor is needed.
Possible relations between coefficients only decrease the dimension.
The order-at-most-1/2 entire growth allows $m=O(L)$ when $R=O(L^2)$.
Here m is the coefficient count; M remains the fixed Hölder bound.
No continuation of the meromorphic quotient m through its DD poles
is used. This linear constraint count is the source of the exponent.

### 82.7. Cube Borsuk–Ulam and the full Hölder separation

**Proposition 82.7 (Antipodal physical alternatives).** For every fixed
$0<\gamma\le1$ and $M>0$, the fixed compact class $\mathcal K_{\gamma,M}$
contains, for every sufficiently large integer $n$, alternatives symmetric
about $1$ with exactly the separation and all-age compressed error in (82.1).
All lengths, the other three potentials and the distance $d=1/4$ are fixed.

Proof.

Fix a real nonnegative $\psi\in C_c^\infty((1/4,3/4))$ with maximum
one, regarded as zero on all of R. Split K into n cells of length
$\ell/n$, where $\ell=1/2$, and in the jth cell put

$$
\psi_{j,n}(x)=\psi\left(\frac{n(x-1/4)}\ell-(j-1)\right),\qquad j=1,\ldots,n.
$$

These supports are disjoint, with gaps at least $\ell/(2n)$. Define, for
$x=(x_1,\ldots,x_n)\in[-1,1]^n$,

$$
V_x(r)=1+bn^{-\gamma}\sum_{j=1}^nx_j\psi_{j,n}(r).
$$

The variable r here is the pendant coordinate. Choose
$b>0$ once, small enough that $b\le1/2$ and $bC_{\psi,\gamma}\le M$. Such a
constant $C_{\psi,\gamma}$ independent of n exists as follows. On one
support, or between a support and its zero complement, the scaled
global Hölder estimate is $b\ell^{-\gamma}[\psi]_\gamma$. Between two
different supports, the difference is at most $2bn^{-\gamma}$ and their
distance is at least $\ell/(2n)$; the quotient is therefore at most
$2b(2/\ell)^\gamma$. These cases also cover signed coefficients $x_j$.
They prove that every V_x belongs to $\mathcal K_{\gamma,M}$, including $\gamma=1$.

Map x to the first m real Taylor coefficients of each of $c_{V_x}$
and $s_{V_x}$. This is a continuous map

$$
\mathcal F:\partial([-1,1]^n)\longrightarrow\mathbb R^{2m}.
$$

Set $\kappa_0=1/(8B)$ and $L=\kappa_0n$. For all sufficiently large n,
$L\ge1$ and $2\lceil B\kappa_0n\rceil\le n-1$. The map

$$
S^{n-1}\longrightarrow\partial([-1,1]^n),\qquad v\longmapsto v/\|v\|_\infty,
$$

is an odd homeomorphism, with inverse $x\mapsto x/\|x\|_2$. Compose F
with it, pad by zero coordinates if $2m<n-1$, and apply Borsuk–Ulam
on $S^{n-1}$. There is a boundary point x with $\mathcal F(x)=\mathcal F(-x)$.

Since $\|x\|_\infty=1$ and every bump has height one,

$$
\|V_x-V_{-x}\|_\infty=2bn^{-\gamma}.
$$

The equality of the two Taylor lists permits (82.14), with
$L=\kappa_0n$. Taking $V_n=V_x$ and $W_n=V_{-x}$ proves (82.1), with
some $c>0$. All other edge potentials and every length are unchanged.

### 82.8. Causal binary observations with private stopping

**Proposition 82.8 (Causal expected-shot testing and estimation).** For the
pair in (82.1), every private causal binary heat policy with finite worst
expected shot count satisfies (82.15) for its full stopped transcript.
Uniform sup-norm accuracy at risk $0\le\alpha<1/2$ therefore forces (82.2)
for all sufficiently small $\varepsilon$, both on the fixed subclass and
on the original class. Every deterministic uniform cap obeys the same bound.

Proof.

Fix the pair from (82.1) before drawing the seed. For every permitted
unit complex packet and finite age, the actual Bernoulli parameters obey

$$
|p_V(t,u)-p_W(t,u)|\le\delta_n:=Ce^{-cn}.
$$

This follows directly from the compressed operator norm, without
normalizing the probabilities or replacing the readout by a vector.
Couple the two seeds identically. Until the first different binary
reply, the two histories, next queries and stopping decisions agree.
When both continue at a matching history, couple the next Bernoulli
replies maximally; the conditional mismatch probability is at most
$\delta_n$.

Let $N_V$ denote the shot count under V in this coupling. For every j,

$$
\begin{aligned}
\mathbb P(\text{first mismatch is at shot }j)&\le\delta_n\mathbb P(\text{histories agree before }j,\ N_V\ge j)\\
&\le\delta_n\mathbb P_V(N\ge j).
\end{aligned}
$$

If the worst expected count is infinite, (82.2) is immediate. Otherwise
the counts are finite almost surely under both hypotheses. On the event
of no mismatch the full stopped transcripts, including decisions and
the terminal estimate, agree. The coupling inequality and the tail-sum
formula, including possible stopping before any shot, therefore give

$$
\operatorname{TV}(\mathbb P_V,\mathbb P_W)\le\delta_n\sum_{j\ge1}\mathbb P_V(N\ge j)=\delta_n\mathbb E_VN.\tag{82.15}
$$

The nonnegative sum is justified by monotone convergence; there is no
replacement of expected cost by a pathwise cap. Hiding the seed,
recording actions or stop markers, or applying a common
source-independent censoring kernel cannot increase TV. The estimate
is thus valid for the same completed-transcript experiment as §81.4.

Choose

$$
n=\left\lfloor\left(\frac{2b}{3\varepsilon}\right)^{1/\gamma}\right\rfloor.
$$

For sufficiently small epsilon this exceeds $n_0$ and is at least half
the expression inside the floor. The pair has separation at least
$3\varepsilon>2\varepsilon$. Assign an estimate to the nearer candidate, with
any fixed tie rule. Uniform epsilon accuracy with risk alpha makes
both resulting testing errors at most alpha, so

$$
\operatorname{TV}(\mathbb P_V,\mathbb P_W)\ge1-2\alpha.
$$

Combining this with (82.15) gives

$$
\sup_{U\in\mathcal K_{\gamma,M}}\mathbb E_UN\ge(1-2\alpha)C^{-1}e^{cn}\ge\exp(c_\alpha\varepsilon^{-1/\gamma}).
$$

after decreasing $\varepsilon_0$ and the positive exponential constant.
A deterministic uniform cap bounds this supremum from above, so it
must obey the same necessary lower bound. This proves (82.2).

### 82.9. Antecedents and precise scope

Mandache, N., Exponential instability in an inverse problem for the
Schrödinger equation, Inverse Problems 17 (2001), 1435–1444,
[DOI 10.1088/0266-5611/17/5/313](https://doi.org/10.1088/0266-5611/17/5/313), is an antecedent for exponential
inverse instability and the separation-versus-compression method.
The publisher abstract and bibliographic data were checked; direct
reading of the full original publisher article is not asserted here.

Koch, H., Rüland, A., and Salo, M., On instability mechanisms for inverse
problems, [arXiv:2012.01855v4](https://arxiv.org/html/2012.01855v4) (23 June 2025), Ars Inveniendi Analytica
(2025), Revised Paper No. 1, [DOI 10.15781/kvf0-ds86](https://doi.org/10.15781/kvf0-ds86): §1.1 discusses
analytic smoothing; §3.1, Theorem 3.3, explicitly attributes its abstract
packing/net instability principle to Mandache; Lemma 3.7(b) relates
exponential data compression to logarithmic inverse moduli. Their §5.2
treats backward heat instability, a different inverse problem from
estimating a pendant potential by the present binary heat-effect shots.
These portions were checked in the exact v4 original HTML. None is
invoked as a theorem about this ring or its statistical experiment.

Theory §§79–81 are the project antecedents for the exact physical
class, designated clean-pendant uniqueness condition, fixed metric,
spectral floor, arbitrary-age binary normalization, localized examples,
private feedback and expected-cost quantifiers. In particular the
present exponential lower bound continues the earlier polynomial
necessary rate of Corollary 81.6; it does not repeal exact noiseless
curve uniqueness. [Recursive Relational Observation, Theorem 15.6](RECURSIVE_RELATIONAL_OBSERVATION.md),
already records the Borsuk–Ulam obstruction for continuous real
auxiliary coordinates. The use here is its antipodal-coincidence form
on a cube boundary. That project theorem credits Matoušek, Using the
Borsuk–Ulam Theorem, Theorem 2.1.1 (BU1a), pp. 23–24, and Hatcher,
Algebraic Topology, Corollary 2B.7, p. 176. Borsuk–Ulam itself, weak
form conjugation, Fourier inversion, interval entire-solution estimates,
Kirchhoff elimination and maximal coupling are established tools.

The specific proved transfer combines real Taylor matching of the
two entire solutions on the single varying pendant, the actual scalar
Kirchhoff impedance, and fixed positive-distance resolvent decay, then
returns to the unchanged Bernoulli experiment. The supplied entire
draft and companion high-frequency draft are inputs; the supplied
Pro opinion is a prior review, not a premise of this proof. Existing
source authorship and CC-BY-4.0 attribution are retained.

This is a lower bound on shots. It establishes neither a matching
upper bound nor an optimal exponent, a multiedge transfer theorem,
collective quantum-output observations, or literature-wide priority.
It makes no build, Lean/kernel, frozen-coverage, publication or official
acceptance claim. On this shrinking-amplitude Hölder class it does not
assert inverse discontinuity.

## 追加锚（本行以下为增补区）

## 83. A fixed-packet exponential upper bound for the localized pendant class

This append proves the matching upper bound from actual binary heat observations on the fixed graph and exact compact localized class of §82. It preserves the finite Dirichlet pendant, unit Kirchhoff coupling, labelled arclength coordinates and absolutely normalized binary effect. The requested base `18c7dafc4c75c5f2d8b3f353e89c9a69581ed6a5` ends at §81. During this read-only audit the shared checkout advanced; the published §82 was then read separately at exact revision `2b689aa92caf58d941b09ddddc24faf96f330b46`. Its class and Theorem 82.1 are the antecedent for the two-sided conclusion below. The class is restated explicitly to make the identity checkable. No preceding manuscript bytes or claims are changed by this prepared append.

Publication provenance: the complete approved proof below is from `heat-matching-upper-audit/append-ready-proof.txt` (SHA-256 `79d9385026b0dc8d9f99a771d8fb4968c53d6c4cf8969d35fbb7da8f504cfc3b`); its independent audit is `heat-matching-upper-audit/audit.txt` (SHA-256 `ff798a2b3b9de74e27148af828ccdfb3fba383d2b374c48d3bb1435c2526f5e9`, verdict APPROVE). The audit's proof, source reconciliation and attribution are retained. This preparation through `consensus-rnd:sshx` performs a serial rendering of that supplied result, with no new review seat or Pro consultation. The §82 antecedent is [the published manuscript at the immutable revision](https://github.com/the-omega-institute/trureturing-source-theories/blob/2b689aa92caf58d941b09ddddc24faf96f330b46/docs/develop/theory/ZERO_NET_CONTROL_AND_HEAT_SPECTRAL_INVERSION_CONTINUATION_II.md#82-entire-pendant-transfer-and-exponential-shot-cost-on-the-fixed-ring). Existing source attribution to The Omega Institute and the CC-BY-4.0 license are retained. The changes here are mathematical layout and this provenance paragraph; the approved scientific content and proof are unchanged.

### 83.1. Exact physical class and upper theorem

**Definition 83.1 (Localized class and fixed observation).** The vertices $v_0,v_1$ are joined by the calibrated arc $e_0$ of length one and another arc of length one. Pendant 0 joins $v_0$ to a Dirichlet leaf and has length $\sqrt2$. Pendant 1 joins $v=v_1$ to a Dirichlet leaf and has coordinate $x\in[0,1]$ starting at $v$. The other three edge potentials are zero. Only the potential $U$ on pendant 1 varies, in the single class

$$
\begin{aligned}
\mathcal U_{\gamma,M}&=\{U\in C([0,1]):\tfrac12\leq U\leq\tfrac32,\\
&\ U(x)=1\text{ for }x\notin K,\\
&\ [U]_\gamma\leq M\},\qquad\\
K&=[\tfrac14,\tfrac34],\quad 0<\gamma\leq1,\quad M>0.
\end{aligned}
\tag{83.1}
$$

All conductivities, densities and derivative coefficients are one. On $\mathcal H=\bigoplus_e L^2(e)$ in arclength measure, $A_U$ is associated to

$$
\begin{aligned}
\mathfrak a_U[u,w]&=\sum_e\int_e(\overline{u'}w'+V_{U,e}\overline u w),\\
\quad\mathcal V&=\{u\in\bigoplus_e H^1(e):u\text{ is continuous at the junctions and zero at both leaves}\}.
\end{aligned}
$$

Thus its operator domain is edgewise $H^2$, with those value traces and zero sum of derivatives pointing into each incident edge at each junction. There are no vertex masses, delta couplings, extra edges or magnetic fields. Potential continuity is edgewise; potential values on different incident edges need not agree. Inner products are antilinear in the first entry. Nonnegative potentials and the Dirichlet leaves give

$$
A_U\geq g I,\qquad g=(3+\sqrt2)^{-2}>0.
\tag{83.2}
$$

Indeed a path of length at most $3+\sqrt2$ joins a leaf to any point; Cauchy–Schwarz and integration give $\|u\|_2^2\leq(3+\sqrt2)^2\|u'\|_2^2$.

Use one fixed packet $f=\phi_I$ on $e_0$, with $I=[1/4,3/8]$. Explicitly, for $w=1/8$ put

$$
f(x)=\sqrt{30}\,w^{-5/2}(x-\tfrac14)(\tfrac38-x)\,\mathbf1_I(x),
$$

zero on other edges. It is the literal packet of Definition 79.1: $f\geq0$, $\|f\|_2=1$, $\int f>0$, $f\in H^1_0(e_0)$ and $\|f'\|_2^2=640$. At a chosen finite age $t\geq0$ the observation is a fresh binary outcome with success probability

$$
p_U(t)=\langle f,e^{-tA_U}f\rangle\in[0,1].
\tag{83.3}
$$

The experiment may choose ages using independent private randomness. There is no imposed maximum age and no observation of a resolvent, point-source state or output vector. The vertex source used below is only an analytic device.

**Theorem 83.2 (Deterministic shot cap at the exponential scale).** Fix $\gamma,M$ as in (83.1) and $0<\alpha<1$. For all sufficiently small $\varepsilon>0$ there is a Borel estimator taking values in $\mathcal U_{\gamma,M}$, using only (83.3) with the single packet $f$, such that

$$
\inf_{U\in\mathcal U_{\gamma,M}} \mathbb P_U\{\|\widehat U-U\|_\infty\leq\varepsilon\}\geq1-\alpha.
$$

Its number of shots is a deterministic integer $N$ satisfying

$$
N\leq\exp(C_\alpha\varepsilon^{-1/\gamma}).
\tag{83.4}
$$

Every chosen age is finite almost surely. The same $N$ bounds the worst expected count. Constants may depend on the fixed graph, packet, $\gamma,M$ and confidence, but not on $U$ or $\varepsilon$. This is an observation-count result; no efficient computation claim is made. The proof is supplied by Lemmas 83.3–83.8 and the final statistical construction.

### 83.2. Actual Abel access to the scalar impedance

**Lemma 83.3 (Kirchhoff positivity and exponential scalar access).** Let $k\geq1$ and $R_U(k)=(A_U+k^2)^{-1}$. Let $u$ solve

$$
u''=(k^2+U)u,\qquad u(1)=0,\quad u'(1)=-1,
$$

and set $m_U(-k^2)=-u'(0)/u(0)$. Then $m_U(-k^2)>0$. With $\delta_v$ denoting positive vertex evaluation on the form dual, define

$$
g_U(k)=\langle f,R_U(k)\delta_v\rangle.
$$

There are fixed $c,d,C_A,a>0$ such that, uniformly over the class,

$$
\begin{aligned}
g_U(k)&\geq c k^{-1}e^{-d k},\qquad\\
|m_U(-k^2)-m_V(-k^2)|&\leq C_A e^{a k}|Q_U(k)-Q_V(k)|,
\end{aligned}
\tag{83.5}
$$

where $Q_U(k)=k^2\langle f,R_U(k)f\rangle$ is exactly the mean of the physical binary shot after independently choosing $T\sim\operatorname{Exp}(k^2)$.

*Proof.* Vertex evaluation is bounded on $\mathcal V$ by the one-dimensional trace inequality, so the positive definite shifted form has a unique real weak solution for $\delta_v$ as well as for $L^2$ sources. For a nonnegative real source $F$ in either sense, test the equation with $u_-:=\min(u,0)$. It belongs to $\mathcal V$, has derivative $u'\mathbf1_{u<0}$ almost everywhere, and

$$
\begin{aligned}
\mathfrak a_U[u_-,u]+k^2\langle u_-,u\rangle\\
&=\sum_e\int_e(|u_-'|^2+(V_{U,e}+k^2)|u_-|^2)\\
&=F(u_-)\leq0.
\end{aligned}
$$

The left side is nonnegative and controls $\|u_-\|_2^2$, hence $u_-=0$. Continuity on edges then gives pointwise nonnegativity, including all vertex values. This proves positivity for the actual graph form, not separate edge operators.

Let $A^{(2)}$ have the same graph and vertex/leaf conditions, with potential 2 on every edge, and put $u_2=(A^{(2)}+k^2)^{-1}\delta_v$, $u_U=R_U(k)\delta_v$. Since all actual graph potentials satisfy $V_{U,e}\leq2$,

$$
u_U-u_2=R_U(k)((2-V_U)u_2)\geq0.
\tag{83.6}
$$

This follows directly by subtracting the weak equations; the right source is nonnegative in $L^2$.

Set $\kappa=\sqrt{k^2+2}$. On an edge of length $\ell$ with endpoint values $b,c$, the actual constant-potential solution is

$$
u_2(x)=b\frac{\sinh(\kappa(\ell-x))}{\sinh(\kappa\ell)} +c\frac{\sinh(\kappa x)}{\sinh(\kappa\ell)}.
\tag{83.7}
$$

Integration by parts in the vertex-source weak equation gives $-\sum_e\partial_{\mathrm{into},e}u_2(v)=1$. Consequently the exact Kirchhoff source equation is

$$
\left(\sum_{e\ni v}\kappa\coth(\kappa\ell_e)\right)u_2(v) -\sum_{e\ni v}\frac{\kappa u_2(w_e)}{\sinh(\kappa\ell_e)}=1.
\tag{83.8}
$$

Dirichlet endpoints contribute zero values in the second sum. All three lengths incident to $v_1$ are one, and all endpoint values are nonnegative. Thus

$$
u_2(v)\geq\frac1{3\kappa\coth\kappa}\geq c_0/k
$$

because $k\leq\kappa\leq\sqrt3 k$ and $\kappa\geq\sqrt3$. The calibrated arc is oriented from $v_0$ to $v_1$. For $x\in I$, its $v_1$ term in (83.7) obeys

$$
\begin{aligned}
\frac{\sinh(\kappa x)}{\sinh\kappa}\\
&=e^{-\kappa(1-x)}\frac{1-e^{-2\kappa x}}{1-e^{-2\kappa}}\\
&\geq(1-e^{-\sqrt3/2})e^{-3\sqrt3 k/4}.
\end{aligned}
$$

The other endpoint term is nonnegative. Integrating against $f$, and using (83.6), proves the first estimate in (83.5).

For completeness derive the precise scalar identity. Remove the interior of pendant 1 and call the remaining graph $\Omega$. On $\Omega$ retain the original traces and the Dirichlet leaf of pendant 0, with $v=v_1$ free. Solving the homogeneous pendant with value $h(v)$ at $v$ and zero at its leaf contributes exactly $m_U(-k^2)\overline{h(v)}w(v)$ to the shifted reduced form. Write the reduced form as

$$
b_U[h,w]=\sum_{e\subset\Omega}\int_e(\overline{h'}w'+k^2\overline h w) +m_U(-k^2)\overline{h(v)}w(v).
$$

Restrictions of $R_U(k)f$ and $R_U(k)\delta_v$ are the unique solutions for $f$ and vertex evaluation in this form. Subtract the equations for $b_U,b_V$, whose difference is $(m_U-m_V)\overline{h(v)}w(v)$. Symmetry yields

$$
\langle f,(R_U(k)-R_V(k))f\rangle =(m_V(-k^2)-m_U(-k^2))g_U(k)g_V(k).
\tag{83.9}
$$

Here reciprocity identifies $(R_U(k)f)(v)=g_U(k)$; all objects are real. This identity concerns the observed scalar and does not assert that the two full graph resolvents differ by rank one.

In coordinate $1-x$ the pendant solution starts at zero with derivative one. Its integral equation with nonnegative coefficient $k^2+U$ shows that it and that derivative are positive. Thus $u>0$, $u'<0$ for $x<1$, and $m_U>0$ as claimed.

Finally independently choose each $T$ with density $k^2e^{-k^2t}$ and then perform (83.3). Spectral calculus and (83.2) give

$$
\begin{aligned}
\mathbb P_U(X=1)&=\int_0^\infty k^2e^{-k^2t}p_U(t)\,dt\\
&=k^2\langle f,R_U(k)f\rangle=Q_U(k).
\end{aligned}
\tag{83.10}
$$

Hence $X$ is marginally Bernoulli with this mean; independent fresh ages and shots give independent outcomes. Multiplying (83.9) by $k^2$ and using $g_Ug_V\geq c^2k^{-2}e^{-2dk}$ gives (83.5), for example with $a=2d$, $C_A=c^{-2}$. The $k^2$ factors cancel exactly. $\square$

### 83.3. A measurable signed reflection kernel including the leaf

**Lemma 83.4 (Weighted reflection representation).** There is a fixed positive integer $k_0$ such that for every $U$ in (83.1) there are measurable locally finite signed Borel measure kernels $x\mapsto\mu_{U,x}$ on $[0,\infty)$, $0\leq x\leq1$, with

$$
\begin{aligned}
\sup_x\|\mu_{U,x}\|_*&\leq2,\qquad\\
\|\lambda\|_*&:=\int_0^\infty e^{-2k_0t}|d\lambda(t)|,
\end{aligned}
$$

and

$$
\mu_{U,x}=-\delta_{1-x} -\int_x^1 U(s)S_{s-x}\big[H*(\delta_0+\mu_{U,s})^{*2}\big]\,ds, \qquad H(dt)=dt.
\tag{83.11}
$$

Here $S_b$ translates by $b\geq0$. The integral is an integral of signed kernels defined using weighted bounded Borel tests, and is not predicated on TV-norm continuity of translation. Its Laplace transform is the actual reflection coefficient

$$
\int e^{-2kt}\,d\mu_{U,x}(t)=r_U(x,k):=\frac{k-m_U(x,k)}{k+m_U(x,k)}, \quad m_U(x,k)=-u'(x)/u(x),\quad k\geq k_0,
\tag{83.12}
$$

with $r_U(1,k)=-1$. The signed measure

$$
\nu_U=\int_0^1 U(s)S_s[(\delta_0+\mu_{U,s})^{*2}]\,ds
\tag{83.13}
$$

satisfies

$$
\begin{aligned}
\|\nu_U\|_*&\leq\frac{9M_0}{2k_0},\qquad M_0=3/2,\quad\\
G_U(k)&:=\int e^{-2kt}\,d\nu_U(t)\\
&=-2k(r_U(0,k)+e^{-2k}),
\end{aligned}
\tag{83.14}
$$

and

$$
|G_U(k)-G_V(k)|\leq4|m_U(-k^2)-m_V(-k^2)|.
\tag{83.15}
$$

*Proof.* Multiplication by the positive weight $e^{-2k_0t}$ is an isometric bijection between this measure space and finite signed measures on $[0,\infty)$ in total variation. Thus it is complete; every member has finite variation on compact intervals. Weighted convolution and translation satisfy

$$
\begin{aligned}
\|\lambda*\eta\|_*&\leq\|\lambda\|_*\|\eta\|_*,\qquad\\
\|S_b\lambda\|_*&=e^{-2k_0b}\|\lambda\|_*,\qquad\\
\|H\|_*&=(2k_0)^{-1}.
\end{aligned}
\tag{83.16}
$$

A measurable weighted signed kernel means that for each bounded Borel $h$, $x\mapsto\int h(t)e^{-2k_0t}d\mu_x(t)$ is Borel. For finite signed kernels on this standard Borel space, variation is also a measurable kernel: one can take suprema over a countable generating algebra on compact intervals and use regularity, then monotone limits. Products, pushforwards under a Borel map, and integrals of such kernels are measurable whenever their variation bounds are integrable. In particular, in weighted coordinates translation is

$$
e^{-2k_0b}S_b(e^{-2k_0t}\mu(dt)),
$$

and evaluation against $h$ is the integral of the jointly Borel function $e^{-2k_0b}h(t+b)$. Convolution uses the Borel map $(s,t)\mapsto s+t$. This proves precisely the measurability needed in (83.11), including dependence on $(x,s)$. The norm of a kernel integral is bounded by the integral of its norms, by the variation inequality. No Bochner integral or strong continuity assertion is used: for $a\ne b$, $`\|\delta_a-\delta_b\|_*=e^{-2k_0a}+e^{-2k_0b}`$.

Use the complete space of measurable kernels with finite supremum weighted norm. Completeness follows by taking the measure limit at each $x$ and then the uniform limit of its bounded-test integrals. On its closed radius-two ball, $`\|\delta_0+\mu_s\|_*\leq3`$. The map $\mathcal T$ defined by the right side of (83.11) satisfies

$$
\begin{aligned}
\sup_x\|(\mathcal T\mu)_x\|_*\\
&\leq1+9M_0(2k_0)^{-1}\sup_x\int_x^1 e^{-2k_0(s-x)}ds\\
&\leq1+\frac{9M_0}{4k_0^2}.
\end{aligned}
$$

For two families, factor the difference of convolution squares. The norm of the sum of their two $\delta_0+\mu_s$ factors is at most 6. Therefore

$$
\|\mathcal T\mu-\mathcal T\lambda\|_{\sup,*} \leq\frac{6M_0}{4k_0^2}\|\mu-\lambda\|_{\sup,*}.
$$

Choose an integer $k_0$ for which the first bound is at most 2 and the latter constant is below one; $k_0=3$ suffices. Start with $\mu_x^{(0)}=-\delta_{1-x}$. Measurable iteration and uniform weighted-TV convergence give the fixed point and all asserted kernel properties.

The Riccati equation from the actual pendant is

$$
\begin{aligned}
m_U'&=m_U^2-k^2-U,\qquad\\
r_U'&=2kr_U+\frac{U}{2k}(1+r_U)^2.
\end{aligned}
$$

Since $m_U>0$, $|r_U|\leq1$; its continuous terminal limit is $-1$. Integrating from that limit gives

$$
r_U(x,k)=-e^{-2k(1-x)} -\frac1{2k}\int_x^1e^{-2k(s-x)}U(s)(1+r_U(s,k))^2ds.
\tag{83.17}
$$

The transform of (83.11) at every real $k\geq k_0$ is exactly (83.17), because $\widehat H(k)=(2k)^{-1}$ and all interchanges are justified by weighted variation. The scalar integral map is a contraction on the sup-norm radius-two ball, with constant at most $6M_0/(4k^2)$. Its unique solution there must equal the actual $r_U$. This proves (83.12), including the terminal atom rather than a half-line substitute.

Equation (83.13) defines a genuine signed kernel integral with norm bounded by $9M_0\int_0^1e^{-2k_0s}ds\leq9M_0/(2k_0)$. Its transform and (83.17) at $x=0$ give (83.14). For two candidates the known leaf term $e^{-2k}$ cancels, and

$$
\begin{aligned}
|\Delta G(k)|&=2k|\Delta r_U(0,k)|\\
&=\frac{4k^2|\Delta m(-k^2)|}{(k+m_U(-k^2))(k+m_V(-k^2))}\\
&\leq4|\Delta m(-k^2)|.
\end{aligned}
$$

This proves (83.15). Every reflection remains in $\mu$ and $\nu$. $\square$

### 83.4. Strict pre-reflection densities and the Volterra inverse

**Lemma 83.5 (Local density, regularity and triangular stability).** For $x+t<1$, $t\geq0$, the measure $\mu_{U,x}$ has a jointly Borel density with canonical version

$$
R_U(x,t)=-\int_x^{x+t}U(s)(\delta_0+\mu_{U,s})^{*2}([0,x+t-s])\,ds.
\tag{83.18}
$$

On this strict triangular domain $R_U$ is uniformly bounded and uniformly Lipschitz in $t$ for each fixed $x$, with constants independent of $U,x$. The actual measure $\nu_U$ has, on $0\leq t<1$, the continuous density

$$
\begin{aligned}
B_U(t)&=U(t)+\int_0^t U(s)L_U(s,t-s)\,ds,\quad\\
L_U(s,a)&=2R_U(s,a)+\int_0^a R_U(s,b)R_U(s,a-b)\,db.
\end{aligned}
\tag{83.19}
$$

The integral term in $B_U$ is uniformly Lipschitz on each compact subinterval of $[0,1)$; in particular $B_U$ has a uniform $C^\gamma$ bound on $K'=[1/8,7/8]$. For $q=U-V$ there are fixed constants $C_1,C_2,C_K$ such that

$$
|R_U(x,t)-R_V(x,t)|\leq C_1\int_x^{x+t}|q(s)|\,ds, \qquad x+t<1,
\tag{83.20}
$$

$$
|B_U(t)-B_V(t)-q(t)|\leq C_2\int_0^t|q(s)|\,ds, \qquad t<1,
\tag{83.21}
$$

and

$$
\|U-V\|_\infty=\|U-V\|_{L^\infty(K)} \leq C_K\|B_U-B_V\|_{L^\infty(K)}.
\tag{83.22}
$$

*Proof.* For every locally finite signed measure $\lambda$, $`H*\lambda`$ is absolutely continuous on compact intervals, with density $\lambda([0,t])$ for almost every $t$. This follows by integrating $\mathbf1_{a\leq t}$ and applying signed Fubini using local variation. Thus the second term in (83.11) is absolutely continuous, and the only singular part of $\mu_{U,x}$ is its explicit $-\delta_{1-x}$. The density given by Fubini is

$$
-\int_x^{\min(1,x+t)}U(s)(\delta_0+\mu_{U,s})^{*2}([0,t-s+x])\,ds.
$$

It is Borel, and for $t<1-x$ this is (83.18). Since $`\|(\delta_0+\mu_{U,s})^{*2}\|_*\leq9`$, variation on $[0,h]$ is at most $9e^{2k_0h}$. For $x+t<1$ we obtain the preliminary pointwise bound

$$
|R_U(x,t)|\leq9M_0e^{2k_0}=:C_R.
\tag{83.23}
$$

For $s<1$ and $0\leq a<1-s$, the atom of $\mu_{U,s}$ at $1-s$ cannot contribute, since all measures have support in $[0,\infty)$. Consequently on $[0,1-s)$ the exact square measure decomposes as

$$
(\delta_0+\mu_{U,s})^{*2}=\delta_0+L_U(s,a)\,da.
\tag{83.24}
$$

At first use the bounded Borel version of $R$ in the convolution. It gives $|L_U|\leq2C_R+C_R^2=:C_L$ on its strict domain. Therefore, for every $h<1-s$,

$$
(\delta_0+\mu_{U,s})^{*2}([0,h])=1+\int_0^hL_U(s,a)da.
\tag{83.25}
$$

There is no atom of $\mu_{U,s}$ at zero for $s<1$, and (83.25) includes the unit atom from $\delta_0$. Substitute this equality into (83.18). For $t_1<t_2<1-x$, subtract the two formulas: on the common $s$ interval the cumulative changes by at most $C_L(t_2-t_1)$, and on the additional interval its absolute value is at most $1+C_L$. Thus

$$
|R_U(x,t_2)-R_U(x,t_1)|\leq M_0(1+2C_L)|t_2-t_1|.
$$

This proves that the canonical version is Lipschitz without presupposing any Lipschitz property of $L$. Its equality almost everywhere to the Fubini density is all that was needed in (83.24); continuity now fixes the canonical version everywhere on the triangle. In particular $R_U(x,0)=0$.

The convolution defining $L$ is also uniformly Lipschitz in its second variable: for $a_1<a_2<1-s$, its extra integration interval is bounded by $C_R^2(a_2-a_1)$ and on the common interval the second factor changes by at most $C_R C_{R,\mathrm{Lip}}(a_2-a_1)$. The $2R$ term obeys the same type of bound. Hence $L$ is bounded and uniformly Lipschitz on each of its strict slices, with constants independent of proximity to 1 as long as the arguments remain strictly before reflection.

To prove the density of $\nu$, apply signed Fubini to (83.13) on a compact subinterval of $[0,1)$. The $S_s\delta_0$ contribution is $U(t)dt$. When $s\leq t<1$, the other contribution uses (83.24) at $a=t-s<1-s$. This yields exactly (83.19). Varying $t$ in its integral term changes the upper endpoint by $|\Delta t|$ and the second argument of $L$ by $|\Delta t|$, so boundedness and the slice Lipschitz bound for $L$ give a uniform Lipschitz estimate. Combining it with $[U]_\gamma\leq M$ proves the asserted local Hölder bound and continuity. No derivative of $U$ has been taken.

For stability write $D(x,t)=|R_U(x,t)-R_V(x,t)|$. First, from the difference of the convolution squares and (83.23), for $a<1-s$,

$$
|L_U(s,a)-L_V(s,a)| \leq2D(s,a)+2C_R\int_0^a D(s,b)db.
\tag{83.26}
$$

Subtracting (83.18) using (83.25), the uniformly bounded cumulative terms control the $q$ contribution. Integrating (83.26) in $a$ over an interval of length at most 1 controls the remaining difference. Thus

$$
D(x,t)\leq C\int_x^{x+t}|q(s)|ds +C\int_x^{x+t}\int_0^{x+t-s}D(s,a)da\,ds, \qquad x+t<1.
\tag{83.27}
$$

Fix $b<1$ and for $0\leq x\leq b$ put $F_b(x)=\sup_{0\leq t\leq b-x}D(x,t)$. It is Borel: slice continuity permits taking the supremum over $t=r(b-x)$ with rational $r\in[0,1]$. It is bounded by $2C_R$. Equation (83.27) gives

$$
F_b(x)\leq C A_b(x)+C\int_x^b F_b(s)ds, \qquad A_b(x)=\int_x^b|q(s)|ds.
$$

For $s\geq x$, $A_b(s)\leq A_b(x)$. Iterating this inequality $n$ times bounds the inhomogeneous sum by $C A_b(x)\sum_{j=0}^{n-1}C^j(b-x)^j/j!$; the remainder is at most $2C_R C^n(b-x)^n/n!$ and tends to zero. Therefore $F_b(x)\leq C e^C A_b(x)$. Taking $b=x+t<1$ gives (83.20) with the exact interval dependence.

Substitute (83.20) into (83.26) to get

$$
|L_U(s,a)-L_V(s,a)|\leq C'\int_s^{s+a}|q(z)|dz.
$$

Subtract (83.19). The $q(s)L_U$ part is bounded by $C_L\int_0^t|q|$. The remaining part is at most

$$
M_0 C'\int_0^t\int_s^t|q(z)|dz\,ds \leq M_0C'\int_0^t|q(z)|dz.
$$

This proves (83.21). For $t\in K$ the localization in (83.1) gives

$$
|q(t)|\leq d+C_2\int_{1/4}^t|q(s)|ds, \qquad d=\|B_U-B_V\|_{L^\infty(K)}.
$$

Forward Gronwall gives $|q(t)|\leq d e^{C_2(t-1/4)}$, so $C_K=e^{C_2/2}$ suffices for (83.22). Since $q=0$ off $K$ and all functions here are continuous, this is also the full sup norm. No density assertion at the reflection time $t=1$ has been used; the entire measure beyond that time is still retained in (83.13). $\square$

### 83.5. Local Jackson approximation of globally signed data

**Lemma 83.6 (Local Hölder plus global-TV Jackson lemma).** Let $E$ be a compact subset of the circle $\mathbb T=\mathbb R/(2\pi\mathbb Z)$ and let $O$ be a fixed open neighborhood of $E$, with $\operatorname{dist}(E,O^c)>0$. Suppose a finite real signed Borel measure $\eta$ has total variation at most $W$ and on $O$ has a density $b$ with $\|b\|_\infty+[b]_\gamma\leq H$, in circular distance. Let

$$
\begin{aligned}
J_m(\theta)&=c_m\left(\frac{\sin((m+1)\theta/2)}{\sin(\theta/2)}\right)^4,\\
\qquad\int_{-\pi}^{\pi}J_m(\theta)d\theta&=1,\qquad m\geq1.
\end{aligned}
\tag{83.28}
$$

Then $J_m$ is a nonnegative trigonometric polynomial of degree $2m$, its Fourier coefficients in the convention $\widehat J_m(j)=\int e^{-ij\theta}J_m(\theta)d\theta$ satisfy $|\widehat J_m(j)|\leq1$, and

$$
\sup_{\theta\in E}|(J_m*\eta)(\theta)-b(\theta)|\leq C m^{-\gamma}.
\tag{83.29}
$$

The constant depends only on $W,H,\gamma$ and the separation. Singular signed mass is allowed everywhere outside $O$.

*Proof.* The squared sine ratio is the modulus square of $\sum_{r=0}^m e^{ir\theta}$; its square has degree $2m$ and is nonnegative. For $|\theta|\leq\pi$ the absolute ratio is at most $C\min(m+1,|\theta|^{-1})$. Integration of the fourth power gives an upper bound $C(m+1)^3$ for its normalizing integral. On $|\theta|\leq1/(m+1)$ the ratio is at least $c(m+1)$, giving the matching lower bound. Therefore

$$
\begin{aligned}
J_m(\theta)&\leq C\min\{m,m^{-3}|\theta|^{-4}\},\qquad\\
\int_{-\pi}^{\pi}|\theta|^\gamma J_m(\theta)d\theta&\leq C_\gamma m^{-\gamma}.
\end{aligned}
\tag{83.30}
$$

The last inequality follows by splitting at $1/m$; $0<\gamma\leq1<3$ ensures that the outer integral has the same bound. Positivity and normalization imply the Fourier coefficient bound.

Choose $r>0$ smaller than half the separation in the statement. At $\theta\in E$ write exactly

$$
\begin{aligned}
J_m*\eta(\theta)-b(\theta)
={}&\int_{d(s,\theta)<r}J_m(\theta-s)(b(s)-b(\theta))ds\\
&+\int_{d(s,\theta)\geq r}J_m(\theta-s)d\eta(s)
-b(\theta)\int_{d(s,\theta)\geq r}J_m(\theta-s)ds.
\end{aligned}
$$

The first term is at most $H C_\gamma m^{-\gamma}$. The second is at most $C_r Wm^{-3}$ by global variation, and the third at most $C_r Hm^{-3}$. This last term accounts for the omitted constant-density mass. Since $m^{-3}\leq m^{-\gamma}$, (83.29) follows. $\square$

**Lemma 83.7 (Moment stability for the actual reflection measure).** There is a fixed $C$ such that for all $U,V\in\mathcal U_{\gamma,M}$, $m\geq1$ and $\delta\geq0$,

$$
\begin{aligned}
\max_{0\leq j\leq2m}|G_U(k_0+j)-G_V(k_0+j)|&\leq\delta\\
\quad\Longrightarrow\quad\|B_U-B_V\|_{L^\infty(K)}&\leq C[m^{-\gamma}+m7^{2m}\delta].
\end{aligned}
\tag{83.31}
$$

*Proof.* First weight $\nu_U$ to obtain the finite signed measure $e^{-2k_0t}d\nu_U(t)$, then push it forward by $y=e^{-2t}$ to a signed measure $\rho_U$ on $[0,1]$ (with zero mass assigned at $y=0$). Its TV is at most $W=9M_0/(2k_0)$, and

$$
\int_0^1 y^j d\rho_U(y)=G_U(k_0+j),\qquad j=0,1,\ldots.
\tag{83.32}
$$

Let $\theta=\arccos(2y-1)\in[0,\pi]$ and define an even circle measure $\eta_U$ by splitting each mass of $\rho_U$ equally between $\theta$ and $-\theta$. At the endpoints the two copies coincide and still have the same total mass. This Borel pushforward has TV at most $W$. In the convention $\widehat\eta_U(j)=\int e^{-ij\theta}d\eta_U(\theta)$,

$$
\widehat\eta_U(j)=\int T_{|j|}(2y-1)d\rho_U(y).
\tag{83.33}
$$

Write $P_j(y)=T_j(2y-1)$ and let $a_j$ be the sum of the absolute values of its monomial coefficients. The recurrence $P_{j+1}=(4y-2)P_j-P_{j-1}$ gives $a_{j+1}\leq6a_j+a_{j-1}$, with $a_0=1,a_1=3$. Induction gives $a_j\leq7^j$. Thus (83.32) and the hypothesis imply

$$
|\widehat\eta_U(j)-\widehat\eta_V(j)|\leq7^{|j|}\delta, \qquad |j|\leq2m.
\tag{83.34}
$$

On the positive arc corresponding to $0<t<1$, the inverse map is

$$
t(\theta)=-\log\cos(\theta/2),\qquad \frac{dt}{d\theta}=\frac12\tan(\theta/2).
$$

Lemma 83.5 and change of variables give the exact local density

$$
\begin{aligned}
b_U(\theta)&=a_0(\theta)B_U(t(\theta)),\qquad\\
a_0(\theta)&=\tfrac12e^{-2k_0t(\theta)}\frac{dt}{d\theta}.
\end{aligned}
\tag{83.35}
$$

The negative arc has the even reflection. On the fixed open arc corresponding to $t\in(1/8,7/8)$ the factor is smooth and strictly positive, and both it and its reciprocal are bounded on any fixed closed neighborhood of the image of $K$. There the densities $b_U$ have a uniform Hölder bound. The global measures may be signed or singular elsewhere, including at and after the actual leaf reflection; they still satisfy the uniform TV bound.

Apply Lemma 83.6 to $\eta_U-\eta_V$ on the compact positive arc $E$ corresponding to $K$, with a slightly smaller fixed neighborhood than the preceding open arc. Its local density is $b_U-b_V$, its local Hölder bound is uniform, and its TV is at most $2W$. Fourier inversion for the finite trigonometric polynomial $J_m$ gives

$$
J_m*(\eta_U-\eta_V)(\theta) =\frac1{2\pi}\sum_{|j|\leq2m}\widehat J_m(j) (\widehat\eta_U(j)-\widehat\eta_V(j))e^{ij\theta}.
$$

Its absolute value is at most $(4m+1)7^{2m}\delta/(2\pi)$. Combining with (83.29), then dividing by the positive minimum of $a_0$ on $E$, proves (83.31). Reflection terms have been controlled through their global TV, never removed from the moments. $\square$

### 83.6. Complete scalar amplification and the Borel statistical construction

**Lemma 83.8 (Full finite-data modulus).** There are fixed $C_0\geq1$ and $\beta>0$ such that

$$
\|U-V\|_\infty\leq C_0\left[m^{-\gamma} +m e^{\beta m}\max_{0\leq j\leq2m}|Q_U(k_0+j)-Q_V(k_0+j)|\right]
\tag{83.36}
$$

for all $m\geq1$ and $U,V$ in (83.1). One may take $\beta=2a+2\log7$, where $a$ is the exponential access constant in (83.5), after enlarging $C_0$ to absorb all fixed factors.

*Proof.* If the maximum data discrepancy in (83.36) is $d_Q$, (83.5) and (83.15) give

$$
\delta_G:=\max_{0\leq j\leq2m}|\Delta G(k_0+j)| \leq4C_Ae^{a(k_0+2m)}d_Q.
$$

Substitute this exact moment error into (83.31) and then (83.22). The result is

$$
\|U-V\|_\infty \leq C\left[m^{-\gamma}+m7^{2m}4C_Ae^{ak_0+2am}d_Q\right].
$$

Absorbing $4C_Ae^{ak_0}$ into $C_0$ proves (83.36). In particular the amplification is exponential in $m$, with no factor $e^{c m\log m}$. $\square$

*Proof of Theorem 83.2.* The class (83.1) is nonempty (it contains $U\equiv1$), uniformly bounded and equicontinuous. It is closed in $C([0,1])$ in sup norm: pointwise bounds, equality to 1 off $K$, and each inequality $|U(x)-U(y)|\leq M|x-y|^\gamma$ persist under uniform limits. Arzelà–Ascoli makes it a compact metric space, hence separable. Fix a dense sequence $(U_\ell)_{\ell\geq1}$ in this exact class once and for all.

For each $m\geq1$ write $L=2m+1$ and

$$
F_m(U)=(Q_U(k_0),\ldots,Q_U(k_0+2m))\in[0,1]^L.
$$

It is continuous. For example bounded multiplication by $U-V$ preserves the common operator domain, and the resolvent identity gives

$$
|Q_U(k)-Q_V(k)| \leq\frac{k^2}{(g+k^2)^2}\|U-V\|_\infty.
\tag{83.37}
$$

Thus $S_m=F_m(\mathcal U_{\gamma,M})$ is compact, and the image of the chosen sequence is dense in $S_m$. For every empirical vector $z\in\mathbb R^L$ let

$$
d_m(z)=\operatorname{dist}_{\ell^\infty}(z,S_m) =\inf_{\ell\geq1}\|z-F_m(U_\ell)\|_\infty.
$$

This is a finite continuous 1-Lipschitz function. For any fixed $\delta_Q>0$ define

$$
\begin{aligned}
\ell_m(z)&=\min\{\ell\geq1:\|z-F_m(U_\ell)\|_\infty<d_m(z)+\delta_Q\},\\
\qquad\widehat U(z)&=U_{\ell_m(z)}.
\end{aligned}
\tag{83.38}
$$

Density ensures the set is nonempty for every $z$, including empirical vectors far from $S_m$. Each condition in the set is Borel (in fact open); the event that $\ell$ is its first satisfying index is its intersection with the complements of the finitely many preceding conditions. Hence $\ell_m$ and the countably valued estimator into $C([0,1])$ are Borel. This supplies an everywhere-defined deterministic fitting rule without invoking an unspecified argmin selection.

Take

$$
\begin{aligned}
c_*&=(3C_0)^{-1},\qquad\\
\delta_Q&=c_*e^{-(\beta+2)m},\qquad\\
n&=\left\lceil\frac{\log(2L/\alpha)}{2\delta_Q^2}\right\rceil.
\end{aligned}
\tag{83.39}
$$

For each $j=0,\ldots,2m$, perform exactly $n$ independent shots with the single packet $f$ and independently sampled ages $\operatorname{Exp}((k_0+j)^2)$. The design is nonadaptive; it uses $N=Ln$ shots in every outcome. Every sampled age is finite almost surely, so finitely many shots produce a finite maximum age almost surely. Let $\widehat Q_j$ be the average of the binary outcomes in that group and $z=(\widehat Q_j)_j$. By (83.10) these are averages of independent Bernoulli variables of means $Q_U(k_0+j)$; the ages may be discarded after performing the shots. Hoeffding and a union bound give the uniform event

$$
\mathbb P_U\{\|z-F_m(U)\|_\infty>\delta_Q\} \leq2L e^{-2n\delta_Q^2}\leq\alpha.
\tag{83.40}
$$

On its complement, $d_m(z)\leq\delta_Q$. The selected member in (83.38) therefore has $\|F_m(\widehat U)-z\|_\infty<2\delta_Q$, and

$$
\|F_m(\widehat U)-F_m(U)\|_\infty<3\delta_Q.
$$

Equation (83.36) now gives

$$
\begin{aligned}
\|\widehat U-U\|_\infty\\
&\leq C_0m^{-\gamma}+3C_0c_*m e^{-2m}\\
&\leq(C_0+1)m^{-\gamma}.
\end{aligned}
\tag{83.41}
$$

For the last inequality, $m^{\gamma+1}e^{-2m}\leq m^2e^{-2m}\leq1$ for $m\geq1$. Set $D=C_0+1$ and choose

$$
m=\max\{1,\lceil(D/\varepsilon)^{1/\gamma}\rceil\}.
\tag{83.42}
$$

Then (83.40)–(83.41) prove the required uniform error probability. The deterministic integer cap is explicitly

$$
N=(2m+1) \left\lceil\frac{9C_0^2}{2}e^{2(\beta+2)m} \log\frac{2(2m+1)}{\alpha}\right\rceil.
\tag{83.43}
$$

In particular, uniformly for $m\geq1$,

$$
N\leq C m e^{2(\beta+2)m}\log\frac{C m}{\alpha}.
$$

At fixed confidence $\alpha$, taking logarithms bounds this by $\log N\leq C_\alpha m$. For sufficiently small $\varepsilon$, (83.42) gives $m\leq C\varepsilon^{-1/\gamma}$ and therefore (83.4). This establishes a multiplicative upper bound on $N$ of exponential order, rather than a weaker assertion with an extra $\log(1/\varepsilon)$ in its exponent. The cap also gives $\sup_U\mathbb E_U N=N$. All statistical randomness has been realized by legal physical ages and the actual fresh binary shots. $\square$

### 83.7. Matching scope, attribution and verification boundary

**Corollary 83.9 (Matching multiplicative exponential order on the exact same class).** Fix $0<\alpha<1/2$. On exactly the compact class $\mathcal K_{\gamma,M}$ of §82, which equals $\mathcal U_{\gamma,M}$ in (83.1), the minimax worst expected count and the minimax deterministic uniform cap each satisfy, for small $\varepsilon$,

$$
\exp(c_\alpha\varepsilon^{-1/\gamma}) \leq N_*(\varepsilon,\alpha) \leq\exp(C_\alpha\varepsilon^{-1/\gamma}).
\tag{83.44}
$$

This is true both when the experiment allows all §82 private causal queries and when it is restricted to the single fixed packet used here. The cost notions and policy classes in this statement are understood separately.

*Proof.* Theorem 82.1, specifically (82.2), gives the lower bound for all private causal policies, arbitrary unit complex calibrated-arc packets and arbitrary finite ages, including worst expected count. Restricting to one packet preserves that necessary bound. A deterministic uniform cap bounds the worst expected count, so the lower also holds for caps. Theorem 83.2 supplies the upper simultaneously for both costs and policy classes, by a legal nonadaptive single-packet design. The physical definitions coincide exactly: both ring arcs have length 1; pendant 0 has length $\sqrt2$; pendant 1 has length 1; the other three potentials are zero; the varying pendant satisfies the same closed pointwise, support and Hölder inequalities on $K=[1/4,3/4]$; leaf and Kirchhoff conditions and binary effects are unchanged. There is no class enlargement or support shrinkage in combining the two theorems. $\square$

The fixed graph, literal packet normalization, operator and form domains, designated clean pendant, and exact-curve uniqueness class are reused from Definitions 79.1 and Proposition 81.1. In particular the unchanged arc and pendant 0 have disjoint DD spectra $\{\pi^2j^2\}$ and $\{\pi^2l^2/2\}$, so the physical class remains in Theorem 79.2's designated-endpoint setting; the present scalar upper does not require collisions on pendant 1 to be excluded.

The general Riccati/Weyl strategy is classical; compare Barry Simon, “A new approach to inverse spectral theory, I. Fundamental formalism,” arXiv:math/9906118. Here the particular full finite-interval reflection measure, its strict pre-reflection density and triangular inverse have been derived directly. The positive fourth-power Jackson kernel, Chebyshev recurrence, Hausdorff change of variable, positivity of coercive graph forms, resolvent identities, Hoeffding inequality and dense-sequence Borel fitting are standard tools. The candidate construction is from `heat-matching-upper-coordinator.txt`; its physical access companion is `heat-abel-impedance-access.txt`. This append is the independent checking and completed proof of those supplied constructions. The expressly supplied `heat-matching-upper-pro/answer.txt` was compared as an advisory; it is not treated as independent proof of the companion identity or the §82 source.

The requested base pin ends at §81; the separately pinned subsequent §82 was read directly in the shared manuscript, not through its linked worker outputs. The class identity and exact expected-cost lower theorem in that published section were checked before asserting (83.44). The polynomial lower in §81 has not been relabelled exponential. The argument proves no general varying-geometry inverse theorem, no collective-output observation bound, no computational efficiency, no wall-clock or age cap, no global unweighted TV finiteness, no global absolute continuity of the reflection data, and no historical priority. It is ordinary mathematical proof with read-only source checks, not Lean/kernel or experimental verification; no builds or repository writes were performed.

## 追加锚（本行以下为增补区）

## 84. Joint precision and maximum heat age on the localized Kirchhoff class

This append extends §§82–83 by imposing a maximum age on each actual binary heat shot. Throughout, references to those sections mean the immutable Theory revision `ba770bc4521b82e020a0b5950444d17f916e9ef3`. Its continuation-II manuscript has exactly the same bytes as the audit's revision `54c867f2c750996f34b751b073f30c39212cb8a3`: Git blob `56130825dd6794bc5aa587b344bfd7cf8c913a73`, SHA-256 `9d91e6846b9c988da344b9d21bc348a18dd1e4fab38af3c5fdc818954f9d9b87`. The graph, localized Hölder class, packet and fresh-shot experiment remain literal. This batch extends the observation-count conclusion and does not revise any preceding entry or byte.

The [completed proof](../../../replay/heat-joint-maximum-age-84/supplied/appendix-ready-proof.txt) and [independent APPROVE audit](../../../replay/heat-joint-maximum-age-84/supplied/audit.txt) are preserved verbatim, with SHA-256 `064f06d6afacf5502fa48810e29aa85edb7bbac35ddd8ce71cdfbab3a289ef5e` and `271fc8361986a48e49fd111afb7d527d02be337b2b8ba78ada710c6529917c9e`, respectively. The [portability manifest](../../../replay/heat-joint-maximum-age-84/manifest.json) records their origins, the earlier supplied notes and exact antecedents. The publication renders the approved argument and makes its uniform quantifiers explicit; it adds no independent scientific review seat. The Omega Institute attribution and CC-BY-4.0 license of this volume are retained. The formalization and coverage boundary remains the existing Requests #1943.

### 84.1. The identical graph, class and two shot budgets

**Definition 84.1 (Maximum-age experiment and minimax budgets).** Fix $0<\gamma\leq1$, $M>0$ and $0<\alpha<1/2$. The vertices $v_0,v_1$ are joined by the calibrated arc $e_0$ and the other ring arc, each of length one. Pendant $p_0$ starts at $v_0$ and has length $\sqrt2$; pendant $p_1$ starts at $v_1$ and has coordinate $x\in[0,1]$. Both pendant leaves are Dirichlet. All conductivities, densities and derivative coefficients are one, and the potentials on $e_0$, the other arc and $p_0$ are zero. Only $U$ on $p_1$ varies in the exact class of Definition 83.1 and §82.1:

$$
\begin{aligned}
\mathcal C=\mathcal U_{\gamma,M}=\mathcal K_{\gamma,M}
&=\{U\in C([0,1]):\tfrac12\leq U\leq\tfrac32,\ U=1\text{ off }K,\ [U]_\gamma\leq M\},\\
K&=[\tfrac14,\tfrac34],\qquad
[U]_\gamma=\sup_{x\ne y\in[0,1]}\frac{|U(x)-U(y)|}{|x-y|^\gamma}.
\end{aligned}
\tag{84.1}
$$

On $\mathcal H=\bigoplus_e L^2(e)$, with arclength measure and inner products antilinear in the first entry, use the common form

$$
\begin{aligned}
h_U(\phi,u)&=\sum_e\int_e\bigl(\overline{\phi'}u'+V_{U,e}\overline\phi u\bigr),\\
\mathcal D&=\{u\in\bigoplus_e H^1(e):u\text{ is continuous at }v_0,v_1
\text{ and zero at both leaves}\}.
\end{aligned}
\tag{84.2}
$$

Its operator $A_U$ has the original continuous Kirchhoff conditions, with no vertex masses, additional loads or other couplings. As in (83.2), $A_U\geq gI$ with $g=(3+\sqrt2)^{-2}$. Potential continuity is edgewise. Let $P$ project onto the whole calibrated-arc space $L^2(e_0)$. The fixed packet is literally

$$
f(x)=\sqrt{30}\,w^{-5/2}(x-\tfrac14)(\tfrac38-x)\mathbf1_I(x),
\qquad w=\tfrac18,\quad I=[\tfrac14,\tfrac38],
\tag{84.3}
$$

on $e_0$, and zero elsewhere. It has $\|f\|_2=1$. In particular $I$ denotes this smaller support interval; $P$ always denotes the whole arc.

For $A>0$, each active shot chooses a unit complex packet $u\in P\mathcal H$ and an age $t\in[0,A]$ and obtains a fresh Bernoulli reply of parameter

$$
p_U(t,u)=\langle u,e^{-tA_U}u\rangle\in[0,1].
\tag{84.4}
$$

Packets, ages and stopping decisions may be measurable functions of a private seed and preceding replies. All later private coins may be included in the seed. Let $\mathcal F_{\rm all}$ allow all such packets and let $\mathcal F_f$ allow only $u=f$. For either family $\mathcal F$, admissibility of a policy and estimator means

$$
\sup_{U\in\mathcal C}\mathbb P_U\{\|\widehat U-U\|_\infty>\varepsilon\}\leq\alpha.
\tag{84.5}
$$

Define $N_{\rm exp}^{\mathcal F}(\varepsilon,A)$ as the infimum of $\sup_{U\in\mathcal C}\mathbb E_U N$ over admissible policies in $\mathcal F$. Define $N_{\rm cap}^{\mathcal F}(\varepsilon,A)$ as the infimum of integers $n$ for which such a policy has $N\leq n$ almost surely for every $U\in\mathcal C$. Expectations include the private seed and replies. There is no survival conditioning, heat-trace normalization or total-evolution-time budget.

**Theorem 84.2 (Joint maximum-age and precision minimax scale).** There are $c,C_*,\varepsilon_0>0$, depending only on the fixed $\gamma,M,\alpha$, graph and packet, such that for every $A>0$, every $0<\varepsilon<\varepsilon_0$ and each $\mathcal F\in\{\mathcal F_{\rm all},\mathcal F_f\}$,

$$
\begin{aligned}
\exp(cR)&\leq N_{\rm exp}^{\mathcal F}(\varepsilon,A)
\leq N_{\rm cap}^{\mathcal F}(\varepsilon,A)\leq\exp(C_*R),\\
R&=\max\{\varepsilon^{-1/\gamma},A^{-1}\}.
\end{aligned}
\tag{84.6}
$$

The same constants and small-accuracy threshold work for all $A$. The upper bound uses only the single packet (84.3), a deterministic nonadaptive sequence of ages strictly in $(0,A)$, a deterministic number of shots, and a Borel estimator valued in the entire class $\mathcal C$. The lower bound allows every unit complex packet on the whole calibrated arc, arbitrary private causal choices and private stopping, and directly bounds worst expected count. Thus the logarithm of either minimax shot budget is $\Theta(R)$ in both policy families.

Proof. Lemma 84.3 establishes the high-moment-only stability estimate for the actual signed reflection measure. Lemma 84.4 supplies its moments to the required precision using deterministic physical ages below $A$. Proposition 84.5 combines them into the stated single-packet cap. Proposition 84.6 supplies the age obstruction on the same graph for full causal expected cost. The final combination with Theorem 82.1 and Proposition 82.8, including an $A$-independent accuracy threshold, is given in §84.7.

### 84.2. A linear moment cutoff for the actual reflection measure

**Lemma 84.3 (Uniform high-moment-only modulus).** There are fixed $k_0\in\mathbb N$, $C_0\geq1$, $\beta>0$, $y_*\in(0,1)$ and $m_0$ such that, for every integer $m\geq m_0$, every integer $1\leq K_m\leq my_*/2$ and every $U,V\in\mathcal C$,

$$
\|U-V\|_\infty\leq C_0\left[m^{-\gamma}
+m e^{\beta m}\max_{K_m\leq j\leq3m}|Q_U(k_0+j)-Q_V(k_0+j)|\right],
\qquad Q_U(k)=k^2\langle f,(A_U+k^2)^{-1}f\rangle.
\tag{84.7}
$$

The constants do not depend on the admissible cutoff. In particular the lemma permits a cutoff proportional to $m$.

Proof. Fix the same $k_0$ as Lemma 83.4, once for the whole class; $k_0=3$ is permitted there. Let $\nu_U$ be its genuine signed reflection measure, including the finite Dirichlet leaf, and put

$$
G_U(k)=\int_0^\infty e^{-2kt}\,d\nu_U(t).
$$

Lemmas 83.3–83.4 give fixed $C_a,a>0$ such that

$$
|G_U(k)-G_V(k)|\leq4C_a e^{ak}|Q_U(k)-Q_V(k)|,\qquad k\geq k_0.
\tag{84.8}
$$

Weight $\nu_U$ by $e^{-2k_0t}$ and push it forward by $y=e^{-2t}$ to obtain $\rho_U$ on $[0,1]$, with no assigned mass at zero. Its even angular lift $\eta_U$ splits each mass equally between $\phi=\arccos(2y-1)$ and $-\phi$. For a fixed $W$,

$$
\|\rho_U\|_{\rm TV},\ \|\eta_U\|_{\rm TV}\leq W,
\qquad \int y^j\,d\rho_U(y)=G_U(k_0+j),\quad j\geq0.
\tag{84.9}
$$

By Lemma 83.5 and (83.35), on the positive pre-reflection arc the density is

$$
\begin{aligned}
b_U(\phi)&=\lambda(\phi)B_U(t(\phi)),\\
t(\phi)&=-\log\cos(\phi/2),\qquad
\lambda(\phi)=\tfrac12 e^{-2k_0t(\phi)}t'(\phi).
\end{aligned}
\tag{84.10}
$$

Here $\lambda$ is the smooth factor denoted $a_0$ in (83.35). On a fixed neighborhood $O$ of $E=\{\phi\in(0,\pi):t(\phi)\in K\}$, with closure inside the arc for $t\in(1/8,7/8)$, these densities have a uniform supremum and $\gamma$-Hölder bound. The factor $\lambda$ is strictly positive on $E$, and the triangular inverse (83.22) gives

$$
\|U-V\|_\infty\leq C_K\|B_U-B_V\|_{L^\infty(K)}.
\tag{84.11}
$$

Fix $r>0$ such that every circular ball of radius $r$ around $E$ lies in $O$. Choose $y_*>0$ such that $y(\phi)=(1+\cos\phi)/2\geq y_*$ on those balls. Define

$$
P_m(y)=\sum_{h=K_m}^m\binom mh y^h(1-y)^{m-h}.
\tag{84.12}
$$

Its coefficient at $y^q$, for $K_m\leq q\leq m$, is exactly

$$
[y^q]P_m=(-1)^{q-K_m}\binom mq\binom{q-1}{K_m-1}.
\tag{84.13}
$$

Indeed expansion gives $\binom mq\sum_{h=K_m}^q(-1)^{q-h}\binom qh$, whose alternating partial sum is the displayed expression. Thus the degree is exactly $m$, the least monomial degree is exactly $K_m$, and

$$
\|P_m\|_{{\rm coef},1}
\leq\sum_{h=K_m}^m\binom mh2^{m-h}\leq3^m.
\tag{84.14}
$$

These are ordinary monomial coefficients. As a binomial tail, $0\leq P_m\leq1$ on $[0,1]$. For $y\geq y_*$, let $X\sim\operatorname{Bin}(m,y)$ and $\mu=my$. The hypothesis on $K_m$ implies $\{X<K_m\}\subset\{X\leq\mu/2\}$. Exponential Markov at $s=\log2$ gives

$$
\mathbb P(X\leq\mu/2)
\leq\exp\bigl(-\mu(1-\log2)/2\bigr)\leq e^{-my_*/8}.
\tag{84.15}
$$

Use the positive normalized degree-$2m$ Jackson kernel $J_m$ of Lemma 83.6 and set

$$
F_{m,U}(\theta)=\int J_m(\theta-\phi)P_m(y(\phi))\,d\eta_U(\phi),\qquad\theta\in E.
$$

Compare it with $J_m*\eta_U$. On the radius-$r$ ball the density has supremum at most a fixed $H$, so positivity, normalization and (84.15) bound the difference by $He^{-my_*/8}$. Outside that ball, $J_m\leq C_rm^{-3}$ and $|1-P_m|\leq1$, so the difference is at most $C_rWm^{-3}$. Lemma 83.6 therefore yields, uniformly in the admissible cutoff,

$$
\sup_{\theta\in E}|F_{m,U}(\theta)-b_U(\theta)|\leq C m^{-\gamma}.
\tag{84.16}
$$

This uses the unmodified global measure, which may have signed or singular mass outside $O$. It requires no global density or derivative bound on the filter.

In the convention $\widehat J_m(\ell)=\int e^{-i\ell\phi}J_m(\phi)\,d\phi$, one has $|\widehat J_m(\ell)|\leq1$. Evenness eliminates the integrated sine terms. Hence $F_{m,U}(\theta)$ is the integral against $\rho_U$ of

$$
R_{m,\theta}(y)=\frac{P_m(y)}{2\pi}
\left[\widehat J_m(0)+2\sum_{\ell=1}^{2m}\widehat J_m(\ell)
\cos(\ell\theta)T_\ell(2y-1)\right].
\tag{84.17}
$$

The recurrence $T_{\ell+1}(2y-1)=(4y-2)T_\ell(2y-1)-T_{\ell-1}(2y-1)$ gives coefficient norms $a_{\ell+1}\leq6a_\ell+a_{\ell-1}$, with $a_0=1,a_1=3$, and thus $a_\ell\leq7^\ell$. Consequently

$$
\deg R_{m,\theta}\leq3m,\qquad
[y^j]R_{m,\theta}=0\ (j<K_m),\qquad
\|R_{m,\theta}\|_{{\rm coef},1}\leq C m3^m7^{2m}.
\tag{84.18}
$$

Writing $d_Q$ for the maximum in (84.7), equations (84.8)–(84.9) now give

$$
|F_{m,U}(\theta)-F_{m,V}(\theta)|
\leq C m3^m7^{2m}e^{a(k_0+3m)}d_Q.
$$

Combine this with (84.16), divide by the positive minimum of $\lambda$ on $E$, and use (84.11). This proves (84.7), for example with $\beta=\log3+2\log7+3a$, after increasing $C_0$. The fixed $k_0$ has never moved with $m$, $A$ or $\varepsilon$; its density factor and inverse remain uniformly bounded on the target. No condition $K_m/m\to0$ was used. $\square$

### 84.3. Deterministic binary access strictly below the age limit

**Lemma 84.4 (Weighted conditional-exponential quantiles).** For any $A>0$, $k\geq k_0$ and integer $n\geq1$, put

$$
\begin{aligned}
w_k&=1-e^{-k^2A},\qquad u_i=(i-\tfrac12)/n,\\
t_{k,i}&=-k^{-2}\log(1-w_ku_i),\qquad i=1,\ldots,n.
\end{aligned}
\tag{84.19}
$$

Every $t_{k,i}$ lies strictly in $(0,A)$. Take one fresh binary shot with packet $f$ at each of these deterministic ages, and let

$$
z_k=\frac{w_k}{n}\sum_{i=1}^nX_{k,i}.
$$

Uniformly over $U\in\mathcal C$,

$$
\begin{aligned}
|\mathbb E_Uz_k-Q_U(k)|&\leq n^{-1}+e^{-k^2A},\\
\mathbb P_U\{|z_k-\mathbb E_Uz_k|>\delta\}&\leq2e^{-2n\delta^2},\qquad\delta>0.
\end{aligned}
\tag{84.20}
$$

Proof. The ages are midpoint quantiles of $\operatorname{Exp}(k^2)$ conditioned on $T\leq A$, whose distribution function is $(1-e^{-k^2t})/w_k$. Since $e^{-k^2A}<1-w_ku_i<1$, the strict age assertion follows. Spectral calculus for $A_U\geq0$ shows that $p_U(t,f)$ is nonincreasing and lies in $[0,1]$. Its composition with the conditional quantile has total variation at most one. Its integral on $(0,1)$ and midpoint average lie between the left and right uniform sums, whose difference is at most $1/n$. After multiplication by $w_k$, the quadrature bias is still at most $1/n$.

The full Abel mean is exactly

$$
Q_U(k)=\int_0^\infty k^2e^{-k^2t}p_U(t,f)\,dt.
\tag{84.21}
$$

The unobserved part after $A$ has absolute value at most $e^{-k^2A}$, proving the bias bound. Fresh outcomes are independent, though their means need not agree. Hoeffding for independent bounded variables, together with $w_k\leq1$, proves the second inequality. Only actual binary observations at (84.19) are supplied to the statistic; the resolvent in $Q_U$ is an analytic identity. $\square$

### 84.4. Uniform parameter choice and a Borel reconstruction

**Proposition 84.5 (Deterministic single-packet upper bound).** With constants depending only on the fixed parameters of Theorem 84.2, for every $A>0$ and every sufficiently small $\varepsilon>0$ there is a Borel estimator satisfying (84.5) on the whole class $\mathcal C$, using only $f$, deterministic ages in $(0,A)$ and a deterministic shot count at most $\exp(C_*R)$. The small-accuracy threshold is independent of $A$.

Proof. All constants in Lemma 84.3 are fixed first. Put $q=y_*/8$ and increase $m_0$ so that, for all $m\geq m_0$,

$$
K_m=\lfloor y_*m/4\rfloor\quad\text{satisfies}\quad
1\leq K_m\leq my_*/2,\qquad K_m\geq qm.
$$

Set $D=\beta+3$ and $B=8C_0$. Choose a fixed $L\geq1$ with

$$
q^2L\geq D,\qquad BL^{-\gamma}\leq1.
\tag{84.22}
$$

For $\varepsilon$ sufficiently small that $E_\varepsilon=\varepsilon^{-1/\gamma}\geq1$ and $LE_\varepsilon\geq m_0$, define

$$
R=\max\{E_\varepsilon,A^{-1}\},\qquad
m=\lceil LR\rceil,\qquad \delta=e^{-Dm}.
\tag{84.23}
$$

These threshold conditions are independent of $A$. Since $mA\geq L$, every used $k=k_0+j$, $K_m\leq j\leq3m$, obeys

$$
k^2A\geq q^2m^2A\geq q^2Lm\geq Dm.
\tag{84.24}
$$

There are $\ell=3m-K_m+1\leq3m+1$ groups. In each group use the ages of Lemma 84.4 with

$$
n=\left\lceil\delta^{-2}\log\frac{2(3m+1)}{\alpha}\right\rceil.
\tag{84.25}
$$

Then $1/n\leq\delta$, and all omitted Abel tails are at most $\delta$. By (84.20) and a union bound, with probability at least $1-\alpha$,

$$
\max_{K_m\leq j\leq3m}|z_{k_0+j}-Q_U(k_0+j)|\leq3\delta.
\tag{84.26}
$$

Indeed the union probability is at most $2\ell e^{-2n\delta^2}\leq2\ell[\alpha/(2(3m+1))]^2\leq\alpha$.

The class $\mathcal C$ is compact by Arzelà–Ascoli and closedness of every condition in (84.1). Choose a fixed dense sequence $(U_s)_{s\geq1}$ in it. For the current finite vector, write $\mathcal Q_m(U)=(Q_U(k))_k$. The resolvent identity and common operator floor imply

$$
|Q_U(k)-Q_V(k)|\leq k^2(g+k^2)^{-2}\|U-V\|_\infty.
$$

Thus $\mathcal Q_m$ is continuous, $S_m=\mathcal Q_m(\mathcal C)$ is compact, and $d_m(z)=\operatorname{dist}_\infty(z,S_m)$ is continuous. For every data vector $z$, return the first $U_s$ such that

$$
\|\mathcal Q_m(U_s)-z\|_\infty<d_m(z)+\delta.
\tag{84.27}
$$

Density guarantees existence; the inequalities define Borel sets, so the first-index rule is Borel. On (84.26), $d_m(z)\leq3\delta$ and $\|\mathcal Q_m(U_s)-\mathcal Q_m(U)\|_\infty<7\delta$. Lemma 84.3 gives

$$
\begin{aligned}
\|U_s-U\|_\infty
&\leq C_0m^{-\gamma}+7C_0m e^{-(D-\beta)m}\\
&\leq8C_0m^{-\gamma}=Bm^{-\gamma}\leq\varepsilon.
\end{aligned}
\tag{84.28}
$$

Here $m^{\gamma+1}e^{-3m}\leq m^2e^{-3m}\leq1$ for $m\geq1$, and (84.22)–(84.23) give the last inequality. This proves the uniform risk bound. The total shot count is the deterministic integer $\ell n$, with

$$
\ell n\leq C_\alpha m e^{2Dm}\log(C_\alpha m)\leq e^{C'_\alpha m},
\qquad m\leq2LR.
\tag{84.29}
$$

This proves the required cap, with constants independent of $A$ and $\varepsilon$. Every age was fixed before observations and lies strictly below $A$. The unrestricted fitting rule and exact ages are used only to establish shot complexity. $\square$

### 84.5. The age obstruction on the whole original calibrated arc

**Proposition 84.6 (Same-graph maximum-age lower bound with private stopping).** There is a fixed $h>0$, depending only on $\gamma,M$, such that for every $A>0$ and $0<\varepsilon<h/3$, every policy in $\mathcal F_{\rm all}$ satisfying (84.5) obeys

$$
\sup_{U\in\mathcal C}\mathbb E_UN
\geq\frac{1-2\alpha}{hA}\exp\!\left(\frac{d^2}{A}\right),
\qquad d=\operatorname{dist}(K,\overline{e_0})=\tfrac14.
\tag{84.30}
$$

The same necessary lower bound holds for every deterministic uniform cap and for the single-packet family.

Proof. First derive a heat off-diagonal bound on the actual Kirchhoff graph. Let $\rho=\min\{d,\operatorname{dist}(\cdot,\overline{e_0})\}$. It is globally continuous and edgewise Lipschitz, with $|\rho'|\leq1$, zero on $e_0$ and equal to $d$ on $K$. Multiplication by $M_\xi=e^{\xi\rho}$ and its inverse preserve the common form domain (84.2): continuity at junctions and zero leaf traces persist. We use only form-domain preservation.

For real $\xi$ and $z\in\mathcal D$, the conjugated form is

$$
\begin{aligned}
h_U(M_\xi z,M_\xi^{-1}z)
=\sum_e\int_e\bigl[|z'|^2+V_{U,e}|z|^2
-\xi^2(\rho')^2|z|^2
+\xi\rho'(\overline z z'-\overline{z'}z)\bigr].
\end{aligned}
\tag{84.31}
$$

Its real part is at least $-\xi^2\|z\|_2^2$, because all actual potentials are nonnegative and the last term is purely imaginary. The differential norm inequality on the generator domain, followed by density, gives

$$
\|M_\xi e^{-sA_U}M_\xi^{-1}\|\leq e^{\xi^2s},\qquad s\geq0.
$$

Since $\rho=0$ on $e_0$ and $\rho=d$ on $K$, optimization over $\xi\geq0$ at $\xi=d/(2s)$ yields

$$
\|\mathbf1_K e^{-sA_U}P\|
\leq e^{-\xi d+\xi^2s}\leq e^{-d^2/(4s)},\qquad s>0.
\tag{84.32}
$$

Self-adjointness gives the reverse-direction estimate. This proves the required form of the Davies–Gaffney bound on the connected graph with its original vertex conditions.

Choose a fixed smooth real bump $\psi$, supported strictly inside $K$ and extended by zero to $[0,1]$, with $0\leq\psi\leq1$ and $\max\psi=1$. Fix $h>0$ so that $h\leq1/2$ and $h[\psi]_\gamma\leq M$, and set $U_0=1$, $U_1=1+h\psi$ on $p_1$. Both belong to the exact class $\mathcal C$ and have separation $h$. The other three edge potentials remain zero. Their operator difference is bounded multiplication of norm $h$ supported in $K$. Bounded-perturbation Duhamel and (84.32) give, for $t>0$,

$$
\begin{aligned}
\|P(e^{-tA_{U_1}}-e^{-tA_{U_0}})P\|
&\leq h\int_0^t
\exp\!\left[-\frac{d^2}{4(t-s)}-\frac{d^2}{4s}\right]ds\\
&\leq ht e^{-d^2/t}.
\end{aligned}
\tag{84.33}
$$

The last step uses $1/s+1/(t-s)\geq4/t$. At $t=0$ the difference is zero. Since $te^{-d^2/t}$ increases on $(0,\infty)$, every unit complex packet on the whole calibrated arc and every allowed age satisfy

$$
|p_{U_1}(t,u)-p_{U_0}(t,u)|\leq q_A:=hA e^{-d^2/A},
\qquad u\in P\mathcal H,\quad\|u\|_2=1,\quad 0\leq t\leq A.
\tag{84.34}
$$

Fix this pair before drawing any private seed. Couple the seeds identically and maximally couple the Bernoulli replies as long as active histories match. Queries and stopping decisions then agree until the first mismatch. In the coupling, let $N_0$ be the count in the $U_0$ marginal. For every $j\geq1$,

$$
\begin{aligned}
\mathbb P(\text{first mismatch at shot }j)
&\leq q_A\mathbb P(\text{histories match before }j,\ N_0\geq j)\\
&\leq q_A\mathbb P_{U_0}(N\geq j).
\end{aligned}
$$

If the worst expected count is infinite, (84.30) is immediate. Otherwise both counts are almost surely finite. Without a mismatch the entire stopped transcripts, including the terminal estimates and seed if recorded, agree. The coupling inequality and monotone tail summation therefore imply

$$
\operatorname{TV}(\mathbb P_0,\mathbb P_1)
\leq q_A\sum_{j\geq1}\mathbb P_{U_0}(N\geq j)
=q_A\mathbb E_{U_0}N.
\tag{84.35}
$$

This treats private stopping and expected cost directly. For $\varepsilon<h/3$, assign each reported estimate to the nearer member of the fixed pair, with a fixed tie rule. The two $\varepsilon$-balls are disjoint; uniform accuracy makes both testing errors at most $\alpha$. Thus $\operatorname{TV}(\mathbb P_0,\mathbb P_1)\geq1-2\alpha$. Combining with (84.35) proves (84.30). A deterministic cap bounds worst expected count, and restricting packets to $f$ restricts the policy family, so the other stated lower bounds follow. $\square$

### 84.6. Precision obstruction retained from the exact antecedent

Theorem 82.1 and Proposition 82.8 give fixed $c_p,\varepsilon_p>0$ such that every uniformly accurate policy on $\mathcal C$ in the unrestricted-age experiment has

$$
\sup_{U\in\mathcal C}\mathbb E_UN
\geq\exp(c_p\varepsilon^{-1/\gamma}),\qquad0<\varepsilon<\varepsilon_p.
\tag{84.36}
$$

The class in (84.1) is exactly that antecedent's localized class. Every policy with ages in $[0,A]$ is a permitted unrestricted-age policy. Consequently (84.36) holds for every $A>0$, with the same constants, including arbitrary private causal packet selection and private stopping. The smooth pair used for (84.30) is only a subexperiment for a lower bound; it does not replace or shrink the class in Theorem 84.2.

### 84.7. Completion of the joint theorem with uniform quantifiers

Proof of Theorem 84.2, completed. Let

$$
A_0=\min\{1,(1-2\alpha)/h\}>0,
\qquad c=\min\{c_p,d^2\}>0.
\tag{84.37}
$$

For $0<A\leq A_0$, the prefactor in (84.30) is at least one. Combining (84.30) and (84.36) gives

$$
\sup_{U\in\mathcal C}\mathbb E_UN
\geq\max\{e^{c_p\varepsilon^{-1/\gamma}},e^{d^2/A}\}
\geq e^{c\max\{\varepsilon^{-1/\gamma},A^{-1}\}}.
$$

Choose $\varepsilon_0>0$ once, independently of $A$, small enough that for all $0<\varepsilon<\varepsilon_0$ the requirements of Proposition 84.5 hold, $\varepsilon<h/3$, $\varepsilon<\varepsilon_p$, and $\varepsilon^{-1/\gamma}\geq A_0^{-1}$. For $A>A_0$, the last condition gives $R=\varepsilon^{-1/\gamma}$, so (84.36) alone proves the same lower bound. Taking the infimum over all full-packet policies proves the lower for $N_{\rm exp}^{\mathcal F_{\rm all}}$. It therefore also holds for restricted-packet expected count and for both caps. Proposition 84.5 supplies one policy in the smallest family with deterministic cap $e^{C_*R}$, establishing all the upper bounds. Finally $N_{\rm exp}^{\mathcal F}\leq N_{\rm cap}^{\mathcal F}$ for either family. This proves (84.6) and its logarithmic formulation. $\square$

### 84.8. Sources, attribution and verification boundary

This is a `repo-derived` extension. Its published antecedents are Theorem 82.1 and Proposition 82.8 for causal expected-shot precision cost, Lemmas 83.3–83.5 for scalar access and the genuine finite-leaf reflection representation with local triangular inversion, and Lemma 83.6 for local Jackson approximation with globally signed data. The high-moment filter, deterministic bounded-age access, uniform constant selection and same-graph maximum-age testing proof are supplied explicitly above. No external literature priority or historical novelty claim is made.

The earlier joint note `heat-joint-maximum-age-minimax.txt` supplied the joint scale and linear cutoff; the companion `heat-fixed-maximum-age-upper.txt` supplied a fixed-$A$ upper construction. Both are preserved in the packet for attribution. The completed proof and supplied independent audit settle the whole-arc projection notation, the actual quantile weight, the first-index Borel fit and the uniform parameter order. The companion's sublinear cutoff is sufficient for its stated fixed-$A$ scope; it is not a restriction on Lemma 84.3 or on the joint result.

Production context: preparation was requested through the `consensus-rnd:sshx` implementation carrier and carried out serially by one Codex worker using `theory-volume-template` and `codex-theory-ingest` append framing. The supplied completed proof and its ordinary independent audit were the scientific inputs. This worker checked the exact local Git-object antecedent and rendered the append; no new review seat, Pro answer, delegated proof, blind-vote count or model-diversity claim is added. The supplied audit says APPROVE; this preparation is not a further independent mathematical verdict.

The untouched clean arc and $p_0$ retain their disjoint Dirichlet–Dirichlet spectra $\{\pi^2k^2:k\geq1\}$ and $\{\pi^2m^2/2:m\geq1\}$. Thus the exact labelled uniqueness setting is unchanged, with no additional exclusion for collisions involving the varying pendant. The physical signed reflection measure, including remote and singular reflected mass, is retained throughout; only its strict pre-reflection density is used locally.

Uniformity is in every $A>0$ and $0<\varepsilon<\varepsilon_0$ at fixed $\gamma,M,\alpha$, geometry and packet. The result counts fresh binary observations under a maximum age per shot. It makes no assertion about total evolution time, computational effort, numerical representation length, confidence tending to zero, varying geometry, or a larger unlocalized potential class. It is ordinary mathematical proof using the named antecedents, with no new Lean/kernel or experimental verification. The portability verifier checks byte identities, append preservation and line capacity; it does not certify the analytic or statistical theorems. Preparation has not performed source ingestion, ledger mutation, publication or official acceptance.

## 追加锚（本行以下为增补区）

## 85. A linear number of distinct heat ages at the joint shot scale

This append refines the upper design of Theorem 84.2 at the immutable Theory revision `a36fdd760dba9458bbd39c3771ded76fbad61d3f`, whose actual §84 is the antecedent throughout. The continuation-II blob is `00cd309f82add2362713dc2a7b7bf01f8ccfa8e2`, SHA-256 `a372da8134b134a19adc74afabc982e174d48a7ce0ce1772669bed564ac43860`. It keeps the joint precision/maximum-age shot scale and uses one common positive quadrature with only a linear number of distinct physical ages. The setting-count lower has the narrower deterministic nonadaptive scope stated below. No preceding bytes or entries are revised.

The [supplied proof](../../../replay/heat-linear-distinct-ages-85/supplied/proof.txt) and [independent APPROVE audit](../../../replay/heat-linear-distinct-ages-85/supplied/audit.txt) are preserved verbatim, with SHA-256 `7879ef859806f75329e36bc5c3ef95df6feb3b45e1018f2b98c2069e0855c04c` and `aad7a1ab7cb817b822049f64f7ae4f49d2bb228447b591aed1530ae3e1db9a16`. The audit read an earlier revision ending at §83 and an approved §84 proof. Its §§82–83 bytes agree with this pin (SHA-256 `f03084860de661addd4824e47cb8e20fed6bfc62af74af9e6fa1cd05308f64c9`); here the argument is reconciled directly with the published Lemma 84.3, Proposition 84.5 and Proposition 84.6. The [replay packet](../../../replay/heat-linear-distinct-ages-85/manifest.json) records these identities. The Omega Institute attribution and CC-BY-4.0 license remain in force; formalization and coverage remain with Requests #1943.

### 85.1. Literal experiment and the two resource conclusions

Retain exactly Definition 84.1. The two unit ring arcs join $v_0,v_1$; $e_0$ is the calibrated arc. The clean pendant at $v_0$ has length $\sqrt2$, and the varying pendant $p_1$ at $v_1$ has length one. Both leaves are Dirichlet; junctions are continuous Kirchhoff, and conductivities, densities and derivative coefficients are one. The other three edge potentials are zero. On $p_1$ the entire target class is

$$
\mathcal C=\{U\in C([0,1]):\tfrac12\leq U\leq\tfrac32,\quad
U=1\text{ off }K,\quad [U]_\gamma\leq M\},\qquad
K=[\tfrac14,\tfrac34],\quad 0<\gamma\leq1,\ M>0.
\tag{85.1}
$$

The seminorm is the global one in (84.1). Use the common form and operator $A_U$ of (84.2), with $A_U\geq gI$, $g=(3+\sqrt2)^{-2}$, and exactly the normalized real nonnegative packet

$$
f(x)=\sqrt{30}\,w^{-5/2}(x-\tfrac14)(\tfrac38-x)\mathbf1_I(x),
\qquad w=\tfrac18,\quad I=[\tfrac14,\tfrac38]\subset e_0,
\tag{85.2}
$$

zero on the other edges. Each actual observation is a fresh Bernoulli shot of mean $p_U(t)=\langle f,e^{-tA_U}f\rangle$ at age $t\in[0,A]$. The risk is exactly (84.5), with fixed $0<\alpha<1/2$. For the separate shot minimax comparison, keep both families $\mathcal F_f,\mathcal F_{\rm all}$ and both expected/cap budgets of Definition 84.1, including private causal packets, ages and stopping in the larger family.

**Theorem 85.1 (Common linear-age design and retained joint shot scale).** There are fixed positive $c,B,L,C,\varepsilon_0$, with $L>B>c$, such that for every $A>0$ and $0<\varepsilon<\varepsilon_0$, put

$$
R_0=\max\{\varepsilon^{-1/\gamma},A^{-1}\},\qquad m=\lceil LR_0\rceil.
\tag{85.3}
$$

A deterministic nonadaptive design using only (85.2) and a Borel estimator valued in the entire $\mathcal C$ attains (84.5) with $D\leq Cm$ distinct ages, all in the fixed-ratio interval $[c/m,B/m]\subset(0,A)$, and a deterministic total of at most $\exp(Cm)$ fresh binary shots. The same $D$ ages are reused for every required high Abel moment. Constants and the small-$\varepsilon$ threshold are independent of $A$. Consequently, with possibly changed fixed $c_s,C_s>0$, for each $\mathcal F\in\{\mathcal F_f,\mathcal F_{\rm all}\}$,

$$
e^{c_sR_0}\leq N_{\rm exp}^{\mathcal F}(\varepsilon,A)
\leq N_{\rm cap}^{\mathcal F}(\varepsilon,A)\leq e^{C_sR_0}.
\tag{85.4}
$$

**Proposition 85.2 (Distinct-setting lower at fixed maximum age).** Fix $A>0$. For every integer $D\geq0$ and every deterministic list of $D$ distinct ages in $[0,A]$, chosen independently of $U$ and used nonadaptively with the single packet (85.2), uniform accuracy at risk $\alpha<1/2$ requires

$$
D+1\geq(b/\varepsilon)^{1/\gamma},\qquad
D\geq b^{1/\gamma}\varepsilon^{-1/\gamma}-1,
\tag{85.5}
$$

for a fixed class constant $b>0$. This holds even for exact noiseless readings of the $D$ probabilities and hence for arbitrarily many repetitions and privately randomized estimators at those fixed settings. Thus for each fixed $A>0$ the optimal order within this design class is $\Theta(\varepsilon^{-1/\gamma})$ as $\varepsilon\downarrow0$. No $A^{-1}$ lower on distinct ages, randomized age-design lower, adaptive new-age lower, or multiple-packet age-only lower is asserted. These restrictions do not narrow the separate causal shot-count lower (85.4).

### 85.2. The physical comparator and a common truncated Abel interval

Proof of Theorem 85.1. Fix the single physical reference $U_*=1$ on $p_1$, with zero potentials on the other three edges. It belongs to $\mathcal C$. Its forward probabilities and full Abel coordinates are known reference numbers computable offline, with no reference shots. Put $F_U(t)=p_U(t)-p_*(t)$ and retain the true coordinates

$$
Q_U(k)=k^2\langle f,(A_U+k^2)^{-1}f\rangle,\qquad
Q_U(k)-Q_*(k)=\int_0^\infty k^2e^{-k^2t}F_U(t)\,dt.
\tag{85.6}
$$

The same-graph Davies–Gaffney/Duhamel proof (84.32)–(84.33), applied to $U,U_*$, gives

$$
|F_U(t)|\leq\|U-1\|_\infty t e^{-d^2/t}
\leq\tfrac12t e^{-d^2/t},\qquad d=\tfrac14,\quad t>0.
\tag{85.7}
$$

Both heat factors cross the fixed separation from $K$ to the whole calibrated arc. Spectral calculus also gives holomorphy on $\Re t>0$ and $|p_U(t)|\leq1$, hence $|F_U(t)|\leq2$ there. Centering is a numerical subtraction after observing the original binary effect, not a new physical effect or a resolvent oracle.

Use exactly the moments of Proposition 84.5: $k=k_0+j$, $K_m=\lfloor y_*m/4\rfloor\leq j\leq3m$. Above a fixed threshold, $hm\leq k\leq Hm$ for fixed $h,H>0$. Lemma 84.3 supplies

$$
\|U-V\|_\infty\leq C_0\left[m^{-\gamma}
+m e^{\beta m}\max_k|Q_U(k)-Q_V(k)|\right].
\tag{85.8}
$$

Fix $C_2>\beta+3$. Choose fixed $c>0$ small and $B>c$ large so that $d^2/c\geq C_2+2$ and $h^2B\geq C_2+2$. Positivity and mass at most one of the Abel weight, together with the monotonicity of $t e^{-d^2/t}$, give

$$
\begin{aligned}
\left|\int_0^{c/m}k^2e^{-k^2t}F_U(t)\,dt\right|
&\leq\frac{c}{2m}e^{-d^2m/c},\\
\left|\int_{B/m}^\infty k^2e^{-k^2t}F_U(t)\,dt\right|
&\leq2e^{-k^2B/m}\leq2e^{-h^2Bm}.
\end{aligned}
\tag{85.9}
$$

Both tails are $O(e^{-(C_2+2)m})$ uniformly. The early tail is discarded only after comparison with the fixed physical baseline; the full $Q_*(k)$ will be restored. No uncentered early-tail estimate is used.

### 85.3. One positive Gaussian rule for all high moments

Set

$$
a_m=\frac{B+c}{2m},\qquad r_m=\frac{B-c}{2m},\qquad
\rho=\frac{B}{B-c}>1.
\tag{85.10}
$$

The disk $t=a_m+r_m z$, $|z|\leq\rho$, has $\Re t\geq c/(2m)>0$. For every useful $k$, the function $F_U(a_m+r_m z)e^{-k^2(a_m+r_m z)}$ is holomorphic on a neighborhood of this disk and bounded by two. Its degree-$(2D-1)$ Taylor polynomial has error on $[-1,1]$ at most

$$
e_D=\frac{2\rho^{-2D}}{1-1/\rho}.
\tag{85.11}
$$

Use the $D$-node Gauss–Legendre rule with distinct $z_i\in(-1,1)$, weights $w_i>0$ and $\sum_iw_i=2$. It integrates that polynomial exactly. For completeness, orthogonality gives the simple interior roots of the degree-$D$ Legendre polynomial, and division by it proves exactness through degree $2D-1$. If $l_i$ is the cardinal polynomial, exactness for $l_i^2$ gives $w_i=\int_{-1}^1l_i(x)^2dx>0$. The integral and quadrature residuals are each at most $2e_D$. Thus the physical truncated Abel error is at most

$$
4k^2r_me_D\leq\frac{4H^2(B-c)}{1-1/\rho}\,m\rho^{-2D}.
\tag{85.12}
$$

Take $D=\lceil C_3m\rceil$, $C_3=(C_2+2)/(2\log\rho)$. Equation (85.12) is $O(m e^{-(C_2+2)m})=O(e^{-(C_2+1)m})$. Combined with (85.9), this is the uniform bias order for every coordinate in (85.6). The same nodes

$$
t_i=a_m+r_mz_i\in(c/m,B/m),\qquad i=1,\ldots,D,
\tag{85.13}
$$

serve all $k$ and all $U$. The ratio $B/c$ and $\rho$ are fixed class constants, however large they may be. Only right-half-plane holomorphy was used; no complex-time off-diagonal estimate or approximate heat kernel is assumed.

### 85.4. Shots, uniform age cap and Borel reconstruction

Set $\eta=e^{-(C_2+2)m}$. At each of these $D$ ages take

$$
n=\left\lceil\frac{\log(2D/\alpha)}{2\eta^2}\right\rceil
\tag{85.14}
$$

fresh independent binary shots, with empirical mean $\widehat p_i$. Hoeffding and a union bound give $\max_i|\widehat p_i-p_U(t_i)|\leq\eta$ with probability at least $1-\alpha$, uniformly over $U$. Evaluate $\widetilde p_*(t_i)$ and $\widetilde Q_*(k)$ offline with absolute errors at most $\eta$, and use

$$
\begin{aligned}
z_k&=\widetilde Q_*(k)+\sum_{i=1}^D a_{ki}
       (\widehat p_i-\widetilde p_*(t_i)),\\
a_{ki}&=k^2r_mw_i e^{-k^2t_i}\geq0,\qquad
\sum_i a_{ki}\leq2k^2r_m\leq H^2(B-c)m.
\end{aligned}
\tag{85.15}
$$

All moments reuse the same observed means. Their errors may be correlated; the simultaneous bound over ages already controls them. Equations (85.9), (85.12) and (85.15) give, on this event and above a fixed threshold,

$$
\max_k|z_k-Q_U(k)|\leq C e^{-(C_2+1)m}\leq\delta:=e^{-C_2m}.
\tag{85.16}
$$

The factor $m$ in the weight sum is absorbed by the stated exponent margin. Use the dense-sequence first-index Borel fit of Proposition 84.5: with a fixed dense sequence $(U_s)$ in the compact $\mathcal C$, choose the first $s$ satisfying $\|\mathcal Q_m(U_s)-z\|_\infty<\operatorname{dist}_\infty(z,\mathcal Q_m(\mathcal C))+\delta$. Continuity of the true moment map gives existence and Borel measurability. On (85.16), the discrepancy from $\mathcal Q_m(U)$ is less than $3\delta$, so (85.8) yields

$$
\|\widehat U-U\|_\infty\leq C_0m^{-\gamma}
+3C_0m e^{-(C_2-\beta)m}\leq4C_0m^{-\gamma}.
\tag{85.17}
$$

Here $\gamma\leq1$, $C_2-\beta>3$ and $m^{\gamma+1}e^{-3m}\leq1$ for $m\geq1$. Choose $L>B$, $L\geq1$ and $4C_0L^{-\gamma}\leq1$ before $A,\varepsilon$. Then (85.3) makes (85.17) at most $\varepsilon$, and $mA\geq L>B$ makes the whole interval $[c/m,B/m]$ strictly contained in $(0,A)$. One $A$-independent small-$\varepsilon$ threshold ensures all fixed lower bounds on $m$. Finally

$$
Dn\leq C_\alpha m e^{2(C_2+2)m}\log(C_\alpha m)
\leq e^{C_\alpha' m},\qquad m\asymp R_0.
\tag{85.18}
$$

This proves the design and the cap upper. Theorem 84.2 retains the lower for full calibrated-arc private causal policies with stopping and worst expected cost, hence also for the restricted family and both caps. Together these prove (85.4), with the same uniformity in $A$. $\square$

### 85.5. A topological lower for deterministic fixed age settings

Proof of Proposition 85.2. Fix $A>0$ and the deterministic list before selecting alternatives. Put $n_0=D+1$ and use the disjoint height-one scaled smooth bumps of Proposition 82.7, with one fixed $b>0$ satisfying $b\leq1/2$ and $bC_{\psi,\gamma}\leq M$:

$$
U_x=1+b n_0^{-\gamma}\sum_{j=1}^{n_0}x_j\psi_{j,n_0},
\qquad x\in[-1,1]^{n_0}.
\tag{85.19}
$$

The within-support, zero-extension and between-support estimates there apply to signed coefficients, including $\gamma=1$, for every $n_0\geq1$. Every $U_x$ belongs to the full literal class (85.1). Duhamel and the common operator floor give, for every finite $t$,

$$
|p_U(t)-p_V(t)|\leq t e^{-gt}\|U-V\|_\infty,
\tag{85.20}
$$

with zero difference at $t=0$. For $D\geq1$, the continuous map $x\mapsto(p_{U_x}(t_i))_{i=1}^D$ on the cube boundary, composed with the odd homeomorphism $v\mapsto v/\|v\|_\infty$ from $S^D$, has an antipodal coincidence by Borsuk–Ulam. The resulting $x,-x$ have identical exact probability vectors and

$$
\|U_x-U_{-x}\|_\infty=2b(D+1)^{-\gamma}.
\tag{85.21}
$$

The pair may depend on the deterministic age list, but is fixed before drawing any estimator seed or replies. Every repetition experiment at those settings, and every privately randomized estimator thereof, has the same law under the pair; even exact noiseless readings coincide. If $\varepsilon<b(D+1)^{-\gamma}$, the two closed $\varepsilon$-balls are disjoint. Under the common output law their success probabilities sum to at most one, so at least one failure probability is at least $1/2$. This contradicts the prescribed risk and proves (85.5). For $D=0$ the two endpoints of the one-bump cube have the same empty data and give the identical argument. The strict-separation proof makes no assertion at equality beyond the necessary weak inequality (85.5).

The bound is uniform over finite deterministic lists within each fixed $[0,A]$. At fixed $A$, $R_0\asymp\varepsilon^{-1/\gamma}$ for small $\varepsilon$, so Theorem 85.1 matches its order. The proof does not supply a pair fixed before a randomized age design, does not treat adaptive selection of new ages, and does not count additional independent packet coordinates as a single scalar reading. It gives no distinct-age lower proportional to $A^{-1}$. $\square$

### 85.6. Sources, replay and verification boundary

This is a `repo-derived` refinement of §§82–84, using the supplied proof and independent audit identified above. The physical reference subtraction, centered tails and common positive quadrature are rendered explicitly; no external literature-priority claim is made. Borsuk–Ulam is used in the same antipodal form and with the antecedents attributed in §82.9. The clean arc and $p_0$, including their disjoint Dirichlet–Dirichlet spectra, the labelled geometry and the finite-leaf signed reflection measure underlying Lemma 84.3 are unchanged.

Production context: one serial Codex worker prepared this append through the `consensus-rnd:sshx` implementation carrier, following `theory-volume-template` append framing. The supplied APPROVE is the independent mathematical review; this preparation adds no independent review seat, delegated proof, Pro consultation or diversity claim. The [portable verifier](../../../replay/heat-linear-distinct-ages-85/verify.py) checks pinned bytes, the audit's antecedent identity, append preservation, numbering, line capacity and the supplied finite rational certificates. Those certificates corroborate the packet and Gaussian algebra; they do not prove the analytic, topological or statistical conclusions in place of the arguments above.

Uniformity is over all $U\in\mathcal C$, every $A>0$ and sufficiently small $\varepsilon$ at fixed $\gamma,M,\alpha$, graph and packet. The setting-count comparison is at each fixed $A$ in its explicitly narrower design class. Counts refer to fresh physical binary observations with a maximum age per shot; no computational, arithmetic-precision, wall-clock or total-evolution-time bound is claimed. This is ordinary mathematical proof and exact finite replay, not Lean/kernel verification, frozen coverage or official acceptance. Preparation performs no ingestion, ledger mutation or remote publication; those remain the publication owner's actions under Requests #1943.

## 追加锚（本行以下为增补区）

## 86. Fixed-packet short-age exponents and randomized heat-setting tradeoffs

This append follows §85 at immutable Theory revision `6d31b66ebf679de0fd73befed7cbe80d45ced0eb`, continuation-II blob `a609227f93e92d08b41221846c724501b82f7ed8`, SHA-256 `191c3554b17c39075b98cc987676e288fc13c98aed464b0ae6f20525acdd0e76`. Its manuscript is byte-identical to the audits' pin `39dd831c3a0b1db8eb3c8801ab9e869103029c79`. All preceding bytes, numbering, authorship and The Omega Institute / CC-BY-4.0 attribution remain intact.

The [sharp-pair proof](../../../replay/heat-short-age-sharp-pair-86/supplied/sharp-pair-proof.txt) and [APPROVE audit](../../../replay/heat-short-age-sharp-pair-86/supplied/sharp-pair-audit.txt), and the [randomized proof](../../../replay/heat-short-age-sharp-pair-86/supplied/randomized-proof.txt), [scoped audit](../../../replay/heat-short-age-sharp-pair-86/supplied/randomized-audit.txt) and [inversion correction](../../../replay/heat-short-age-sharp-pair-86/supplied/inversion-correction.txt), are preserved verbatim in the [manifest](../../../replay/heat-short-age-sharp-pair-86/manifest.json). The randomized audit accepts its information inequalities, cofinal accuracy specialization, causal theorem and exact-probability proposition; its R1 qualification is imposed explicitly below. The physical distance sharpening is supplied by the separate sharp-pair proof and audit. This rendering adds no independent review seat or literature-priority claim.

### 86.1. The fixed packet and its physical separation

Keep the full Definition 84.1 graph: two unit ring arcs between $v_0,v_1$, the clean length-$\sqrt2$ pendant $p_0$ at $v_0$, and the unit pendant $p_1$ at $v_1$. Both leaves are Dirichlet; both junctions are continuous Kirchhoff, with all conductivity, density and derivative coefficients one. The potentials on the two arcs and $p_0$ are zero. Only the potential on $p_1$, in coordinate $y$ from $v_1$, varies in

$$
\mathcal C=\{U\in C([0,1]):\tfrac12\leq U\leq\tfrac32,\ U=1\text{ off }K,\ [U]_\gamma\leq M\},
\quad K=[\tfrac14,\tfrac34],\quad 0<\gamma\leq1,\ M>0.
\tag{86.1}
$$

Here $[U]_\gamma=\sup_{x\ne y}|U(x)-U(y)|/|x-y|^\gamma$ is global on $[0,1]$. Use exactly the common form $h_U$ and operator $A_U$ of (84.2), including continuity and zero leaf values in the form domain, and the original packet on $e_0$, oriented from $v_0$ to $v_1$:

$$
f(x)=\sqrt{30}\,w^{-5/2}(x-\tfrac14)(\tfrac38-x)\mathbf1_I(x),
\quad I=[\tfrac14,\tfrac38],\quad w=\tfrac18,
\quad g=(3+\sqrt2)^{-2},\quad A_0=\tfrac1{1280}.
\tag{86.2}
$$

It is zero on the other edges. Every shot is the original fresh Bernoulli observation with parameter $p_U(t)=\langle f,e^{-tA_U}f\rangle$, $0\leq t\leq A$. Fix $0<\alpha<1/2$ and retain precisely the uniform reconstruction risk (84.5). Write $N_{\rm exp}^f,N_{\rm cap}^f$ for Definition 84.1's whole-class budgets in $\mathcal F_f$. All new bounds here concern this fixed packet.

**Lemma 86.1 (Physical distance, heat contrast and variance).** The packet has $\|f\|_2=1$, $h_U(f,f)=640$ for every $U\in\mathcal C$, and $\operatorname{dist}(I,K)=d=7/8$. If $U-V$ is supported in a closed $J\subset K$ and $d_J=\operatorname{dist}(I,J)$, then

$$
|p_U(t)-p_V(t)|\leq\|U-V\|_\infty t e^{-d_J^2/t}\quad(t>0),
\qquad p_U(t)(1-p_U(t))\geq gt/4\quad(0<t\leq A_0).
\tag{86.3}
$$

Proof. Polynomial integration gives $\|f\|_2^2=1$ and $\int|f'|^2=10/w^2=640$; the potential term vanishes on its support. The two possible simple ring routes from $x\in I$ to $y\in p_1$ have lengths $1-x+y$ and $x+1+y$. The first is shorter by $2x>0$; pendant excursions cannot shorten either route. Minimizing gives $1-3/8+1/4=7/8$.

For the actual graph, the continuous edgewise 1-Lipschitz weight $\rho=\min\{d_J,\operatorname{dist}(\cdot,I)\}$ preserves the common form domain under exponential multiplication. Nonnegative potentials give the conjugated real-form lower bound $-\xi^2\|z\|^2$. The Davies–Gaffney argument of (84.32) thus gives $\|\mathbf1_J e^{-sA_U}\mathbf1_I\|\leq e^{-d_J^2/(4s)}$. No Kirchhoff operator-domain preservation is needed. Apply this to both heat factors in bounded-perturbation Duhamel and use $1/s+1/(t-s)\geq4/t$ to obtain (86.3).

The spectral floor $A_U\geq gI$ and the form-energy identity give $p_U(t)\leq e^{-gt}$ and $1-p_U(t)\leq640t$. For $0<t\leq A_0$, $p_U(t)\geq1/2$ and $1-p_U(t)\geq1-e^{-gt}\geq gt/2$, proving the variance bound. At age zero all worlds return the same deterministic bit. The distance $7/8$ uses $I$; it does not replace the whole-arc distance $1/4$ for arbitrary packets in Proposition 84.6. $\square$

### 86.2. A fixed far tent and the exact binary exponent

**Theorem 86.2 (Known-pair expected and cap exponent).** Fix $0<\varepsilon\leq1/4$ sufficiently small that

$$
w_\varepsilon=2(2\varepsilon/M)^{1/\gamma}<\tfrac12,
\quad a_\varepsilon=\tfrac34-w_\varepsilon,\quad
\psi(y)=\max\{1-(2/w_\varepsilon)|y-(a_\varepsilon+3/4)/2|,0\},
\quad U_\pm=1\pm2\varepsilon\psi,
\quad d_\varepsilon=\tfrac58+a_\varepsilon=\tfrac{11}8-w_\varepsilon.
\tag{86.4}
$$

Only $p_1$ has these potentials. Both belong to the full $\mathcal C$, have sup-norm separation $4\varepsilon$, and are fixed before any policy, private seed or age cap. Put $\Delta(t)=p_-(t)-p_+(t)$. Then

$$
\lim_{t\downarrow0}t\log\Delta(t)=-d_\varepsilon^2.
\tag{86.5}
$$

For the known two-element experiment, let $N_{\rm exp,pair}^f(A)$ be the infimum of $\max_\pm\mathbb E_\pm N$ over private causal age/stopping policies using $f$, ages in $[0,A]$, and decisions with each conditional error at most $\alpha$. Define $N_{\rm cap,pair}^f(A)$ by a uniform almost-sure shot cap. With the pair held fixed as $A\downarrow0$,

$$
\lim_{A\downarrow0}A\log N_{\rm exp,pair}^f(A)
=\lim_{A\downarrow0}A\log N_{\rm cap,pair}^f(A)=2d_\varepsilon^2.
\tag{86.6}
$$

Proof. The zero-extended tent obeys $|\psi(x)-\psi(y)|\leq\min\{1,(2/w_\varepsilon)|x-y|\}\leq(2/w_\varepsilon)^\gamma|x-y|^\gamma$. Thus $[U_\pm]_\gamma\leq M$, and their range, support and continuity satisfy (86.1). Their actual support separation is $d_\varepsilon$ in (86.4), greater than the uniform distance to all of $K$.

Positivity and Duhamel give the exact identity

$$
\Delta(t)=4\varepsilon\int_0^t\int_{p_1}\psi(y)
[e^{-sA_-}f](y)[e^{-(t-s)A_+}f](y)\,dy\,ds,
\qquad 0\leq\Delta(t)\leq4\varepsilon t e^{-d_\varepsilon^2/t}.
\tag{86.7}
$$

For a reverse logarithmic bound, cut each of the three arms incident to $v_1$ at length $L=7/8$ and impose Dirichlet killing there, retaining Kirchhoff at the centre. This is an embedded physical star inside the unchanged graph. The original nonnegative heat kernel dominates this killed kernel by the parabolic comparison principle (equivalently, killing the original diffusion at first hit of a cut). The restricted potential is between zero and $3/2$, so its killed kernel dominates $e^{-3t/2}$ times the zero-potential killed kernel.

For distinct arms with radial coordinates $r,s\in(0,L)$, decomposition into constant arm vectors and their orthogonal complement gives the zero-potential kernel $k_{\rm off}=(K_{ND}-K_{DD})/3$. With $G_t(z)=(4\pi t)^{-1/2}e^{-z^2/(4t)}$, the reflection formulae are

$$
\begin{aligned}
K_{ND}&=\sum_{m\in\mathbb Z}(-1)^m[G_t(r-s+2mL)+G_t(r+s+2mL)],\\
K_{DD}&=\sum_{m\in\mathbb Z}[G_t(r-s+2mL)-G_t(r+s+2mL)],\\
k_{\rm off}&=\tfrac23\left[\sum_{m\ {\rm even}}G_t(r+s+2mL)-\sum_{m\ {\rm odd}}G_t(r-s+2mL)\right].
\end{aligned}
\tag{86.8}
$$

Both parity sums run over all integers of that parity. The Gaussian series converge absolutely and locally uniformly with the required derivatives; reflection verifies both end conditions and the initial delta limit. The leading positive image is $(2/3)G_t(r+s)$. The shortest negative image has length $2L-|r-s|$, exceeding $r+s$ by $2(L-\max\{r,s\})$. On compact subsets of $(0,L)^2$ this margin is positive uniformly. The two negative image tails have step $4L$, so their ratio to the leading Gaussian tends uniformly to zero. Consequently $k_{\rm off}\geq G_t(r+s)/3$ there for sufficiently small $t$.

Fix $\nu>0$, $0<\eta<1/2$. Choose compact nondegenerate intervals $X\subset(1/4,3/8)$ near $3/8$ and $Y\subset(a_\varepsilon,3/4)$ near $a_\varepsilon$, with $1-x+y\leq d_\varepsilon+\nu$ on $X\times Y$. Their $f$ and $\psi$ integrals are positive, and the radial coordinates $r=1-x$, $s=y$ lie strictly below $L$. Restrict (86.7) to these intervals and $s/t\in[1/2-\eta,1/2+\eta]$. Each heat factor has the lower bound just obtained. The Gaussian prefactors are comparable to $t^{-1}$ in their product and the time interval has length $2\eta t$. Since $(1/s+1/(t-s))/4\leq[(1-4\eta^2)t]^{-1}$ there,

$$
\Delta(t)\geq C_{\nu,\eta,\varepsilon}
\exp\!\left[-\frac{(d_\varepsilon+\nu)^2}{(1-4\eta^2)t}\right]
\quad\text{for sufficiently small }t,
\qquad C_{\nu,\eta,\varepsilon}>0.
\tag{86.9}
$$

Take $t\downarrow0$ first and then $\nu,\eta\downarrow0$ to prove (86.5). The endpoint zeros of $f,\psi$ cause no change in this logarithmic argument; no polynomial prefactor or uniform joint $(\varepsilon,t)$ asymptotic is asserted.

Let $\kappa_\alpha=(1-2\alpha)\log((1-\alpha)/\alpha)>0$. By (86.3) and (86.7), one active reply at $0<t\leq A_0$ has conditional divergence

$$
\operatorname{KL}(\operatorname{Ber}(p_-(t))\Vert\operatorname{Ber}(p_+(t)))
\leq\frac{64\varepsilon^2}{g}\,t e^{-2d_\varepsilon^2/t}.
\tag{86.10}
$$

Include the source-independent private seed in the stopped transcript. At every common history the age, coin and stop kernels are identical under both labels and contribute zero conditional KL. Apply the chain rule to padded finite prefixes and then increase the prefix length. When both expected counts are finite, stopping is almost surely finite; entropy convergence along the increasing transcript sigma-fields and monotone convergence of nonnegative exposure sums give

$$
\kappa_\alpha\leq\operatorname{KL}(P_-^{\rm tr}\Vert P_+^{\rm tr})
\leq\frac{64\varepsilon^2}{g}\mathbb E_-\sum_{j\leq N}t_j e^{-2d_\varepsilon^2/t_j}.
\tag{86.11}
$$

The summand at zero is defined to be zero. The first inequality follows by data processing to the terminal decision, whose two errors are at most $\alpha$. Because $t e^{-2d_\varepsilon^2/t}$ increases, for $0<A\leq A_0$ the worst expected count is at least $g\kappa_\alpha e^{2d_\varepsilon^2/A}/(64\varepsilon^2 A)$. Infinite worst expectation makes this count lower bound automatic. This is a direct expected-cost argument.

For the upper bound use only age $A$. The spectral form identity gives $1-p_\pm(t)=640t+o(t)$ and exactly $1-p_\pm(t)\leq640t$. With $H^2=\sum_{b=0,1}(\sqrt{P_-(b)}-\sqrt{P_+(b)})^2$, the complementary outcome alone gives $H^2\geq\Delta(A)^2/(2560A)$. A threshold-one likelihood-ratio test on $N$ independent shots has each error at most the product affinity $(1-H^2/2)^N\leq e^{-NH^2/2}$, since on each error region its probability is bounded by the geometric mean of the likelihoods. Hence $N=\lceil(2/H^2)\log(1/\alpha)\rceil$ suffices. Equation (86.5), the expected lower and $N_{\rm exp,pair}^f\leq N_{\rm cap,pair}^f$ prove (86.6). Ages $A(1-A)$ give the same limit if strict interior ages are required. $\square$

**Corollary 86.3 (Whole-class causal lower only).** For each fixed $\varepsilon$ satisfying (86.4), every uniformly accurate reconstruction policy with this packet, arbitrary private causal ages in $[0,A]$ and stopping obeys, for $0<A\leq A_0$,

$$
\sup_{U\in\mathcal C}\mathbb E_U N\geq
\frac{g\kappa_\alpha}{64\varepsilon^2 A}e^{2d_\varepsilon^2/A},
\qquad
\liminf_{A\downarrow0}A\log N_{\rm exp}^f(\varepsilon,A)\geq2d_\varepsilon^2,
\qquad
\liminf_{\varepsilon\downarrow0}\liminf_{A\downarrow0}A\log N_{\rm exp}^f(\varepsilon,A)\geq\frac{121}{32}.
\tag{86.12}
$$

All three bounds hold also for hard-cap budgets. If the worst expected count is finite, the actual pair $U_\pm$ also obeys the weighted exposure lower (86.11).

Proof. Their $4\varepsilon$ separation makes the two closed $\varepsilon$-balls disjoint. Nearest-pair classification of a uniformly accurate estimate has both errors at most $\alpha$, so apply Theorem 86.2's causal lower. Take the inner limit with the pair fixed and then use $w_\varepsilon\to0$ and $2(11/8)^2=121/32$. These are necessary whole-class bounds; the matching binary upper is only for two known alternatives. No full-class equality, joint $\varepsilon(A)$ limit or arbitrary-packet exponent follows. $\square$

### 86.3. Randomized nonadaptive distinct ages and finite shots

**Theorem 86.4 (Pre-seed packing tradeoff).** A seed $S$, independent of $U$, fixes a finite list of distinct positive ages $t_i(S)\leq A$, positive integer counts $m_i(S)$, their shot order and estimator coins before observing any replies. Allow any measurable seed distribution, including uncountable support; empty lists are allowed. Combine repeated ages and omit age zero. Put $D_S=\#\{t_i(S)\}$, $N_S=\sum_i m_i(S)$ and assume $\overline D=\mathbb E D_S$, $\overline N=\mathbb E N_S$ finite. Let $0<A\leq A_0$, $n\geq1$ integer, and

$$
b=\min\{\tfrac12,M/8\},\quad a_n=bn^{-\gamma},\quad
F_n=((1-\alpha)n-1)\log2,\quad d=\tfrac78,\quad
\lambda_n=\frac{2a_n}{\sqrt g}\sqrt A\,e^{-d^2/A}.
\tag{86.13}
$$

If $\varepsilon<a_n$ and the design reconstructs the entire $\mathcal C$ with risk at most $\alpha$, then

$$
F_n\leq\lambda_n^2\overline N,\qquad
F_n\leq\overline D\log(1+\lambda_n\sqrt{\overline N/\overline D}).
\tag{86.14}
$$

The second right side is zero when $\overline D=0$, which is impossible if $F_n>0$. For $\overline D>0$ and **only when $F_n\geq0$** (in particular for every $n\geq2$), squaring the inverted inequality is valid and yields

$$
\overline N\geq\frac{g}{4a_n^2A}e^{2(7/8)^2/A}
\max\left\{F_n,\ \overline D\,[e^{F_n/\overline D}-1]^2\right\}.
\tag{86.15}
$$

Alternatively replace $F_n$ by $F_n^+=\max\{F_n,0\}$ in both terms of (86.15) for an all-$n$ statement. Finite deterministic caps can replace either or both means in (86.14)–(86.15). This is a necessary finite-shot tradeoff, without an optimality assertion or a causal distinct-age conclusion.

Proof. On the actual pendant take

$$
c_j=\tfrac14+\frac{j-1/2}{2n},\quad
\psi_{j,n}(y)=\max\{1-8n|y-c_j|,0\},\quad
U_\theta=1+a_n\sum_{j=1}^n\theta_j\psi_{j,n},\qquad \theta\in\{-1,1\}^n.
\tag{86.16}
$$

These are disjoint tents in the central halves of the $n$ cells of $K$. Every signed sum $h$ has $\|h\|_\infty\leq1$, global Lipschitz constant $8n$, and $|h(x)-h(y)|\leq\min\{8n|x-y|,2\}\leq(8n|x-y|)^\gamma2^{1-\gamma}$. Therefore $[U_\theta]_\gamma\leq b8^\gamma2^{1-\gamma}\leq8b\leq M$, and all pointwise and support conditions in the full class hold, including $\gamma=1$. Distinct vertices have sup distance $2a_n$. Fix this physical packing and its uniform prior $\Theta$ before drawing $S$; no adversary depends on the seed.

Let $U_*=1$ on $p_1$ and zero on the other edges. Lemma 86.1 gives $|p_\theta(t)-p_*(t)|\leq a_n t e^{-d^2/t}$ with the sharpened physical $d=7/8$. The nearest tent support is actually another $1/(8n)$ away, but this uniform $d$ requires no change to the packing. The interval

$$
J_t=[p_*(t)-a_nt e^{-d^2/t},p_*(t)+a_nt e^{-d^2/t}]
\cap[1/2,e^{-gt}]
\tag{86.17}
$$

contains all its probabilities and $p_*(t)$, is compact inside $(0,1)$, has length at most $2a_nt e^{-d^2/t}$, and every parameter in it has variance at least $gt/4$.

Here is the binomial information bound without an additive cost per age. For $m$ Bernoulli replies with parameter in $J=[l,u]\subset(0,1)$, let $B_k(p)=\binom{m}{k}p^k(1-p)^{m-k}$ and $Z=\sum_{k=0}^m\sup_J B_k$. Since $\sum_k B'_k=0$ and $\sum_k|B'_k(p)|=\mathbb E_p|K-mp|/[p(1-p)]\leq\sqrt{m/[p(1-p)]}$, integrate each positive derivative from $l$ to its maximizing point to get

$$
Z\leq1+\frac{\sqrt m}{2}\int_l^u\frac{dp}{\sqrt{p(1-p)}}.
\tag{86.18}
$$

The comparison law $Q(k)=\sup_J B_k/Z$ obeys $\operatorname{KL}(\operatorname{Bin}(m,p)\Vert Q)\leq\log Z$. The information-radius identity then bounds the information about any latent world by $\log Z$. This includes singleton intervals. For (86.17), $(1/2)\int_{J_t}[p(1-p)]^{-1/2}\,dp\leq(2a_n/\sqrt g)\sqrt t\,e^{-d^2/t}$, so the contribution of age $t$ with $m$ shots is at most $\log(1+(2a_n/\sqrt g)\sqrt{mt}\,e^{-d^2/t})$. The comparison distribution is solely a proof device; reference subtraction changes no observation.

Conditional on $S=s$, the per-age success counts are sufficient and independent given $\Theta$. The product comparison laws therefore bound information by the sum of these logarithms. The heat factor increases with $t$; concavity of $x\mapsto\log(1+\lambda_n\sqrt x)$ then gives $D_s\log(1+\lambda_n\sqrt{N_s/D_s})$. Its perspective is concave and increasing in both resources, with continuous value zero at $D=0$ for finite $N$. Jensen over $S$ bounds $I(\Theta;S,\mathrm{data})$ by the second right side in (86.14). This uses $I(\Theta;S)=0$ and does not require unconditional independence of the counts. Finite seed means suffice.

Alternatively compare to the actual reference product Bernoulli law: $\operatorname{KL}(\operatorname{Ber}(p_\theta(t))\Vert\operatorname{Ber}(p_*(t)))\leq(4a_n^2/g)t e^{-2d^2/t}$ by (86.3). Conditional summation and averaging give $I(\Theta;S,\mathrm{data})\leq\lambda_n^2\overline N$. Since $\varepsilon<a_n$, nearest-packing decoding has error at most $\alpha$. Fano gives $I\geq(1-\alpha)n\log2-\log2=F_n$, proving (86.14). For $F_n\geq0$ exponentiate, subtract one and then square nonnegative sides to obtain (86.15). For $n=1$, $F_1=-\alpha\log2<0$: that squaring is invalid unless the positive-part replacement is made. Monotonicity justifies replacing means by caps. $\square$

For the cofinal choice $n=\lfloor(b/(2\varepsilon))^{1/\gamma}\rfloor$, sufficiently small $\varepsilon$ gives $n\geq2$, $2\varepsilon\leq a_n\leq4\varepsilon$ and $F_n\asymp\varepsilon^{-1/\gamma}$. Thus for fixed class and risk constants $c>0$ and $\overline D>0$, (86.15) implies

$$
\overline N\geq\frac{c}{\varepsilon^2A}e^{49/(32A)}
\max\left\{\varepsilon^{-1/\gamma},\ \overline D\,[e^{c\varepsilon^{-1/\gamma}/\overline D}-1]^2\right\}.
\tag{86.19}
$$

The exact formula (86.15) is primary. The separate full-class precision lower of §82 still applies; no claim that (86.19) captures its optimal dependence or improves its precision exponent is made.

### 86.4. Exact probabilities on a known finite packing

**Proposition 86.5 (One random exact reading separates each finite packing).** For every finite $n$ and every $A>0$, the entire known family (86.16) can be identified with zero error using one randomized nonadaptive age $T$ uniform on $(0,A)$ if the actual scalar probability $p_U(T)$ is supplied with infinite precision. There is one common exceptional null set for all members of this finite family.

Proof. Spectral calculus makes $p_U(z)$ holomorphic on $\Re z>0$. If two curves agree on an open real interval, the identity theorem gives equality at all positive ages, and the true Abel identity (85.6) gives equality of all $Q_U(k)$. Apply Lemma 84.3 with arbitrarily large $m$ and admissible cutoff $\lfloor y_*m/4\rfloor$; zero moment discrepancy forces $\|U-V\|_\infty\leq C_0m^{-\gamma}$, hence $U=V$. Thus the distinct physical packing members have nonidentical analytic heat curves. Each pair's coincidence times in $(0,A)$ form a discrete, countable set. Their finite union is a common null set. Outside it the one value together with its age identifies the unique matching family member. This rule is Borel because the finite candidate heat functions are continuous; default to $U_*$ elsewhere. It succeeds for every member with probability one. $\square$

The proposition concerns a known finite family and an exact probability, not a binary reply. It limits any attempted randomized exact-oracle age lower based only on one fixed finite packing. It does not settle uniform recovery over the uncountable $\mathcal C$; an uncountable union of exceptional null sets need not be null. For $\overline D>0$ the finite-shot information bound diverges as $\overline N\to\infty$. Proposition 85.2 remains a deterministic fixed-list theorem whose coincident pair can depend on that list; it supplies no pair fixed before a randomized design. No randomized full-class exact-probability lower, causal new-age lower or optimal randomized setting count is asserted here.

### 86.5. Replay, attribution and Requests #1943

This is a repo-derived application of the attributed §§77, 82–85 heat, Abel and testing framework, the supplied sharp-pair derivation and the corrected randomized derivation. The [offline replay](../../../replay/heat-short-age-sharp-pair-86/verify.py) checks exact input/manuscript bytes, append framing and the current 5,000-line cap, packet integrals, tent and distance algebra, binomial certificates, the R1 sign boundary and finite killed-star reflection comparisons. Finite corroboration does not replace the analytic, stopped-limit, information or identifiability proofs above.

The exact additive formalization targets for existing [Requests #1943](https://github.com/the-omega-institute/trureturing-requests/issues/1943) are Lemma 86.1, Theorem 86.2 including (86.5)–(86.11), Corollary 86.3, Theorem 86.4 including the nonnegative-$F_n$ restriction and pre-seed quantifiers, and Proposition 86.5 with its finite-family exact-probability scope. Preserve the original graph, full class and packet in every target. Earlier request targets remain in force. This serial preparation used no Pro or delegation and performed no ingestion, repository change, Lean/kernel verification, freezing or remote publication; publication and canonical atom references remain the owner's decision. The supplied audits are ordinary mathematical review, not official acceptance.

## 追加锚（本行以下为增补区）

## 87. Exact minimax DC recovery at prescribed heat ages

Zero-Net Control and Heat Spectral Inversion §§19–20 supply the positive fixed-mass realization and prescribed-offset aliases. Haar-space alternation and shrinking-domain approximation are classical; see Tobias Jawecki, arXiv:2410.04885. The new repo-derived implication is the exact minimax identity and optimized coefficient within this same physical family. The complete derivation below retains the author’s ASCII notation; every sampled age is prescribed in advance and held fixed as the spectral interval shrinks.

**theorem 87.1 (exact minimax dc recovery at prescribed heat ages).** For the physical positive-network family defined below, known masses and the fixed list of $2q-2$ distinct positive sampled ages, the exact normalized DC minimax absolute error is the uniform distance of $1/\lambda$ from the span of the constant and those prescribed heat exponentials. The maximum sample-fibre DC diameter is exactly twice that distance. The optimized coefficient, all exceptional schedules and the matching physical witnesses are retained below.

Proof and full specification, in the author’s notation:

```text
For any prescribed positive masses, p labelled ports and q hidden vertices, there is a uniformly strictly positive complete-network family whose variable spectral
law is an arbitrary probability law on at most q points in [a,a+epsilon]. For a fixed list of 2q-2 distinct positive heat ages, the EXACT minimax absolute error in
its normalized centered DC response is
  E_epsilon = dist_infinity(1/lambda,
                span{1, exp(-t_1 lambda),...,exp(-t_(2q-2) lambda)};
                [a,a+epsilon]).                                      (1)
This remains exact if the estimator has private randomness. Every lower witness has exactly q strictly positive residues on each side and consists of two physical
graphs with identical FULL port heat matrices at every sampled age. The largest DC gap in a sample fibre is exactly 2 E_epsilon. An affine estimator attains
E_epsilon on the entire family, including coalescing and vanishing-residue limits. Here is an exact leading coefficient, including all exceptional schedules. Put
d=2q-1, t_0=0,
  P(t)=product_(i=0)^(d-1)(t-t_i),
  I(b)=integral_0^infinity exp(-bt) P(t) dt,
  k=ord_(b=a) I(b),
  e_(d,k)=min_(deg p<d) max_(0<=x<=1) |x^(d+k)-p(x)|.
Then 0<=k<=d-1 and
  E_epsilon = |I^(k)(a)| e_(d,k)/(d+k)! * epsilon^(d+k)
                + O(epsilon^(d+k+1)).                                (2)
Thus this is an upper bound over ALL unknown positive q-point laws in the spectral interval, with a matching physical pair. It optimizes the offset layout and
residues, rather than only expanding one prescribed alias pair. For a nonexceptional schedule,
  e_(d,0)=2^(1-2d),
  E_epsilon = |I(a)| epsilon^d/(d! 2^(2d-1)) + O(epsilon^(d+1)).          (3)
At maximal cancellation, the unique unordered age list is the positive zeros of L_(d-1)^(1)(a t), and
  E_epsilon = [d! (d-1)! e_(d,d-1)/((2d-1)! a^(2d))]
                   epsilon^(2d-1) + O(epsilon^(2d)).                  (4)
The coefficient e_(d,k) is an exact algebraic minimax number, with a finite alternation system specified below. In particular, q=2 has a completely explicit
algebraic answer at the exceptional ages (3-sqrt(3))/a and (3+sqrt(3))/a:
  E_epsilon = e_(3,2) epsilon^5/(10 a^6) + O(epsilon^6),
  e_(3,2)=0.0921619073795980116067616803010490870140449... .              (5)
Section 7 gives every edge conductance of a four-vertex attaining pair. For unit masses and the unit balanced two-port current, (5) is the actual physical DC
dissipation risk. The static Kron matrix risk has leading coefficient e_(3,2)/(10 a^4), in Frobenius norm. The exact upper and equality in (1) are for the
explicitly specified physical rank-one family, not for all graphs with p+q vertices. Consequently the lower bounds also hold in any larger physical class containing
that family. The sample ages in this theorem are fixed in advance and fixed as epsilon tends to zero. No lower against randomized or feedback choices of the ages is
claimed. This scope is intentional: the pinned Theory already contains substantial causal lower bounds in other physical families.
2. AN ACTUAL POSITIVE GRAPH FOR EVERY LAW
Fix p>=1, q>=1, n=p+q, and arbitrary labelled masses m_i>0. Put M=diag(m_i), T=sum_i m_i, z=M^(1/2)1/sqrt(T), P0=I-zz^T. Let J insert the p port coordinates and
B=M^(-1/2)J. The range of P0B has dimension p: if P0Bc=0, then Bc is proportional to z; its hidden coordinates vanish, whereas those of z are positive, so c=0.
Choose any unit e in ran(P0B). Let
  Y = z^perp intersect ran(P0B)^perp.
It has dimension q-1. Every y in Y has B^T y=0, so all its port coordinates vanish. Fix an n by q orthonormal frame F with first column e and remaining columns a
basis for Y. Set
  V=B^T e e^T B !=0,    C=B^T P0 B - V >=0,
  H_stationary=B^T z z^T B=1_p 1_p^T/T.
For a probability law mu=sum_(j=1)^q w_j delta_(a+epsilon u_j), where 0<=u_j<=1, pad with zero weights if necessary. Let v=(sqrt(w_j))_j. A real orthogonal
symmetric Householder matrix U with U e_1=v is given by
  U=I-2(e_1-v)(e_1-v)^T/||e_1-v||^2,
with U=I if v=e_1. In particular its first row is v^T. Define
  L_mu = a P0 + epsilon F U diag(u_j) U^T F^T,
  S_mu = M^(1/2) L_mu M^(1/2),
  c_ij = -sqrt(m_i m_j) (L_mu)_ij       (i!=j).                         (6)
These are actual labelled lumped heat networks: M is their capacity matrix, S_mu their conductance stiffness, and c_ij their edge conductances. Since L_mu z=0, S_mu
1=0. The perturbation has norm at most epsilon. If
  0<epsilon< (a/2) min_(i<j) sqrt(m_i m_j)/T,                           (7)
then for i!=j,
  (L_mu)_ij <= -a sqrt(m_i m_j)/T + epsilon
              < -a sqrt(m_i m_j)/(2T),
  c_ij > a m_i m_j/(2T)>0.                                            (8)
There is also a uniform finite upper bound on all conductances. All graphs have the same complete topology, labelled masses and total capacity. There are no
grounds. The active eigenvalues are a+epsilon u_j, the other p-1 centered eigenvalues are a, and the stationary eigenvalue is zero. Thus the spectral gap is at
least a, with no small-rate escape. The actual port impulse temperature matrix and centered DC response are
  H_mu(t) = B^T exp(-t L_mu) B
          = H_stationary + exp(-at) C + V f_mu(t),
  f_mu(t) = integral exp(-t lambda) dmu(lambda),
  R_mu = B^T L_mu^dagger B = C/a + V Q_mu,
  Q_mu = integral lambda^(-1) dmu(lambda).                            (9)
These follow by spectral compression: only the first row of U is visible from the active block, and every other active frame column has zero port coordinates. Thus
a full matrix reading contains precisely the scalar f_mu(t), plus known terms: apply the Frobenius functional X -> <V,X>/||V||_F^2 after subtracting the known
terms. For p>=2 and any prescribed nonzero balanced physical current j, 1^Tj=0, choose e=Bj/beta, beta=||Bj||>0. It belongs to z^perp, as required. Then
  j^T V j=beta^2,    j^T C j=0,
  physical centered steady dissipation D_j(mu)=j^T R_mu j=beta^2 Q_mu.   (10)
The physical current is injected as M^(-1)Jj in temperature coordinates; (9) uses the equivalent mass-normalized coordinates. At a single port, R_mu is the finite
centered response, not a nonzero ungrounded DC current-to-temperature map for a nonbalanced current. For a fixed schedule, therefore, (1) gives risk ||V||_F
E_epsilon for the entire centered response matrix and beta^2
E_epsilon for D_j. The graph and mass quantifiers in (6)-(10) are the original physical ones.
3. EXACT MINIMAX IDENTITY AND ATTAINING q-ATOM LAWS
Write m=2q-2, d=m+1, A=[a,a+epsilon],
  S=span{exp(-t_i lambda): 0<=i<=m},    t_0=0.
Every nonzero member of the span of r distinct real exponentials has at most r-1 real zeros counting multiplicity on a compact interval. To prove this, divide by
the first nonvanishing exponential, differentiate, and use Rolle's theorem and induction on r. The assertion for multiplicities is the same Rolle argument with
repeated zeros counted. Consequently S is a d-dimensional Haar space, and all d by d evaluation matrices on increasing distinct points are nonsingular and have one
common determinant sign. The sign is common because the increasing-node domain is connected and the determinant is continuous and never zero. Let f(lambda)=1/lambda
and let s_* minimize ||f-s||_infinity over S. A minimizer exists: bounded errors bound its evaluations at any d fixed distinct points, the invertible evaluation
matrix bounds its coefficients, and a minimizing sequence has a convergent subsequence. Write its error E. It is positive: equality f=s on A would analytically
continue along lambda>0, while an exponential sum is finite at zero and 1/lambda is not. For completeness, s_* has d+1 ordered alternation points x_0<...<x_d in A,
with f(x_i)-s_*(x_i)=sigma(-1)^i E. If it did not, the compact positive and negative extremal sets could be divided into at most d sign blocks. Place one separating
point between each consecutive pair of opposite blocks, say r<=d-1 such points. In the span of the first r+1 exponentials there is a nonzero function vanishing at
those r points. The zero count shows these are its only zeros and all are simple. Choose its overall sign to agree with the error on the extremal sets. Subtracting
a small positive multiple from the error decreases its norm: on neighborhoods of the extremal sets the signs agree uniformly, and on the compact complement the
original error is bounded strictly below E. This contradicts minimality. Conversely d+1 alternating errors of magnitude E preclude a strictly better approximation,
since its difference from s_* would have d sign changes. This also proves the alternation assertion used below. At the alternation points form the d by d+1 matrix
A_(ij)=exp(-t_i x_j). Its alternating cofactor null vector has alternating nonzero signs, by the common minor sign. The constant row ensures its sum is zero.
Rescale and orient it to obtain signed weights nu_j whose positive and negative sums are both one and whose signs agree with the alternating error. Since d+1=2q,
there are exactly q of each sign. The two probability laws
  mu_+ = sum_(nu_j>0) nu_j delta_(x_j),
  mu_- = sum_(nu_j<0) (-nu_j) delta_(x_j)                              (11)
have q distinct nodes with strictly positive weights each. They satisfy
  integral s d(mu_+-mu_-)=0  for all s in S,
  Q_(mu_+) - Q_(mu_-)=2E.                                             (12)
They give identical whole port heat matrices at every prescribed age by (9). Both are physical by (6). The affine estimate integral s_* dmu is computable from the
known mass and the m scalar heat readings and has error at most E for every probability law, in particular every q-atom law. For any estimator Z with the common
data in (12), even with private coins,
  |Z-Q_+|+|Z-Q_-| >= 2E.
Taking expectations proves worst expected absolute loss at least E. The same pair and the parallelogram identity give worst squared loss at least E^2, attained by
the same affine estimator. This proves (1), and also proves that the maximum sample-fibre DC diameter equals 2E. Applied to C/a+VQ, the same triangle and
parallelogram arguments prove the matrix risk claims following (10). This argument also proves uniqueness of s_*: if another minimizer s has error at most E,
pairing its residual with the signed weights in (12) forces equality at every alternation point, since the weights are nonzero. Then s-s_* has d+1 zeros and is
identically zero.
4. THE SHARP COALESCENCE COEFFICIENT, WITHOUT SEPARATION ASSUMPTIONS
Let D denote differentiation in lambda and define the constant-coefficient operator
  L = product_(i=0)^(d-1) (D+t_i).
Its kernel is S. Differentiating the Laplace integral for 1/lambda gives
  L f(lambda) = integral_0^infinity exp(-lambda t)
                          product_i(t_i-t) dt
              = (-1)^d I(lambda).                                   (13)
All differentiations are justified by exponential integrability on every compact positive lambda interval. There is a unique h in S with h^(j)(a)=f^(j)(a), 0<=j<d:
its jet matrix is a nonsingular Vandermonde matrix in the distinct -t_i, times nonzero column factors. Put r=f-h. It solves Lr=(-1)^d I and has zero initial jets
through order d-1. If k is the order of I at a, successively differentiating this monic order-d equation proves
  r^(j)(a)=0                       for j<d+k,
  r^(d+k)(a)=(-1)^d I^(k)(a).                                        (14)
Indeed at each step every lower derivative of r has already vanished. Therefore, uniformly for x in [0,1],
  r(a+epsilon x) = c epsilon^(d+k) x^(d+k)
                    + O(epsilon^(d+k+1)),
  c=(-1)^d I^(k)(a)/(d+k)! !=0.                                      (15)
It remains to check that the approximating spaces also converge, so that (15) really gives the minimax constant, even for node collisions in the unknown law. For
0<=j<d choose psi_j in S having initial jets psi_j^(l)(a)=j! if l=j and zero otherwise, for 0<=l<d. Then
  b_(j,epsilon)(x)=epsilon^(-j) psi_j(a+epsilon x)
                 =x^j+O(epsilon)                                    (16)
uniformly on [0,1]. They form a basis of the rescaled exponential space S_epsilon. Their evaluation matrix at any d fixed distinct points tends to the invertible
polynomial Vandermonde matrix. Consequently a uniformly bounded function in S_epsilon has uniformly bounded coefficients in this basis. Here is the needed
quantitative distance argument. Suppose g_epsilon=g+O(epsilon) in uniform norm. A fixed polynomial approximant to g, with x^j replaced by b_(j,epsilon), proves
  dist(g_epsilon,S_epsilon) <= dist(g,polynomials_<d)+O(epsilon).
For the reverse inequality choose a best approximant in S_epsilon. Its norm is uniformly bounded (the zero approximant already gives a uniform error bound), so the
preceding fixed evaluation matrix bounds all its coefficients. Replace its basis functions by x^j; the norm changes by O(epsilon), proving the reverse inequality.
All constants here depend only on a and the fixed schedule. No assumption on separation or positive lower residue of the unknown law was made. Subtract h from f,
use homogeneity of distance to a linear subspace, and apply this argument to (15). This proves exactly (2). Writing P(t)=sum_(l=1)^d p_l t^l, with p_d=1, yields
  b^(d+1) I(b)=sum_(l=1)^d l! p_l b^(d-l).                            (17)
This is a nonzero polynomial of degree at most d-1 whose constant term is d!. Hence k<=d-1, with exact, nonvanishing coefficient in (2). For k=0 the monic error
polynomial of least norm on [0,1] is 2^(1-2d) T_d(2x-1). Its d+1 alternating extrema and its leading coefficient prove both extremality and the value e_(d,0), using
the already proved alternation criterion for polynomials. This proves (3).
5. EXACT ALGEBRAIC COEFFICIENTS AND PHYSICAL PAIRS AT THE LIMIT
For every k in the stated range, e_(d,k) is strictly positive and can be specified exactly by a polynomial system: find p of degree less than d, e>0 and
0=u_0<u_1<...<u_(d-1)<u_d=1 such that
  u_i^(d+k)-p(u_i)=(-1)^(d-i) e,        0<=i<=d,
  (d+k)u_i^(d+k-1)-p'(u_i)=0,          1<=i<d.                        (18)
There is a unique ordered solution. To see this, the best polynomial approximant exists, is unique and has d+1 alternation points by the proof in section 3. For
R=x^(d+k)-p, R^(d)>0 in (0,1). Thus R' has at most d-1 zeros there counting multiplicities, by Rolle. Alternation therefore forces both endpoints and exactly d-1
simple interior critical points. The alternation orientation in (18) follows from positivity of the dth divided difference of x^(d+k). Conversely any ordered
solution of (18) has no other interior critical point, has uniform error e, and is optimal by alternation; uniqueness follows as above. Thus (18) is also an exact
finite algebraic specification, not a numerical optimization convention. These algebraic offsets give asymptotically attaining physical pairs without solving a
finite-epsilon minimax problem. Fix the nodes u_i from (18). Form A_epsilon=(exp(-t_i epsilon u_j)) with 0<=i<d, 0<=j<=d and let D_j=|det A_(epsilon,omit j)|>0.
Because d is odd, the signed weights
  nu_j(epsilon)=(-1)^(j+1) D_j / sum_(j odd) D_j                       (19)
have positive and negative sums one and annihilate all the heat tests and mass. Their positive and negative laws each have q nodes. They are exact aliases at every
epsilon>0. Under the invertible row change to the basis (16), these null weights converge to the normalized alternating polynomial barycentric weights at
u_0,...,u_d: their evaluation matrices converge to the monomial matrix, whose maximal minors are all nonzero. Let the limiting signed measure be nu_0, oriented
positive on odd indices. It annihilates polynomials of degree less than d. By (18),
  integral x^(d+k) dnu_0=2 e_(d,k).                                  (20)
Since h in section 4 is in the EXACT finite-epsilon sample span, (15) and (20) give for the pair (19)
  Q_+(epsilon)-Q_-(epsilon)
       =2 c e_(d,k) epsilon^(d+k)+O(epsilon^(d+k+1)).                  (21)
The convergence of the weights is analytic with O(epsilon) error after using (16), since the fixed-node limiting minors do not vanish. This justifies the displayed
error term. The gap in (21) has absolute leading coefficient twice (2); hence the upper coefficient is attained on actual positive graphs with fixed masses and
strictly bounded conductances. In particular, the generic optimal limiting offsets are u_i=(1-cos(i*pi/d))/2. For exceptional schedules the optimal offsets are
instead the alternation nodes of x^(d+k) modulo polynomials of degree less than d. Using generic Chebyshev offsets at an exceptional schedule need not maximize its
coefficient.
6. MAXIMAL CANCELLATION AND THE UNIQUE LAGUERRE SCHEDULE
Let m=d-1=2q-2. The monic polynomial
  P(t)=(-1)^m m! a^(-m) t L_m^(1)(a t)
has precisely the required zero at zero and m distinct positive zeros. For completeness, the Rodrigues formula for L_m^(1), followed by m integrations by parts,
makes it orthogonal to degrees less than m under x exp(-x) dx on (0,infinity). If it had fewer than m positive sign-changing roots, multiplying it by their linear
factors would give a polynomial of degree less than m with a nonzero fixed-sign weighted product, contradicting orthogonality. It therefore has m simple positive
roots. The finite expansion
  L_m^(1)(x)=sum_(j=0)^m (-1)^j binom(m+1,j+1) x^j/j!
and (j+1)binom(m+1,j+1)=(m+1)binom(m,j) give
  I(b)=(-1)^m d! a^(-(d-1)) (b-a)^(d-1)/b^(d+1).                    (22)
Here m is even, so the sign is positive. In particular
  I^((d-1))(a)=d! (d-1)!/a^(2d).
Equation (4) follows from (2). Conversely, if k=d-1, the polynomial (17), having degree at most d-1 and constant term d!, must be (-1)^(d-1)d!
a^(-(d-1))(b-a)^(d-1). Its inverse coefficient relation in (17) is unique, so P is precisely the monic polynomial in (22). Thus this is the unique unordered
fixed-age schedule with maximal exponent. The case q=1 is included with no positive ages and d=1.
7. FULLY EXPLICIT FOUR-VERTEX EXCEPTIONAL PAIR
Take q=2, p=2, four unit vertex masses, ports 1 and 2, and any a>0. The two positive ages are
  t_1=(3-sqrt(3))/a,   t_2=(3+sqrt(3))/a.
Then d=3 and
  P(t)=t(t^2-6t/a+6/a^2),
  I(b)=6(b-a)^2/(a^2 b^4),   k=2,   I''(a)=12/a^6.                  (23)
An exact algebraic description of e_(3,2) is as follows. Let alpha be the unique root in (0,1) of
  5 alpha^3+5 alpha^2+5 alpha-3=0.
Set A=alpha^5-4alpha^2+3alpha>0. Let s be the unique root in (0,1) of
  1-4s^3+3s^4-A s^5=0,
and put r=alpha s and e=A s^5/2. Uniqueness of s follows because the left side is 1 at zero, -A at one, and has strictly negative derivative -12s^2(1-s)-5A s^4 on
(0,1). Positivity of A also follows from the following polynomial certificate, or directly from 0<alpha<2/5. The polynomial
  R(x)=x^5-4s^3 x^2+3s^4 x-e                                       (24)
satisfies R(0)=-e, R(r)=e, R(s)=-e and R(1)=e. Its derivative factors as
  R'(x)=s^4 (x/s-1)
           [5(x/s)^3+5(x/s)^2+5(x/s)-3].                            (25)
The bracket is strictly increasing for nonnegative x/s, has sole positive zero alpha, and (25) has exactly the positive zeros r,s. Thus R increases, then decreases,
then increases on [0,1], with no unaccounted extrema. Consequently ||R||_[0,1]=e, and four-point alternation proves
  e=e_(3,2).
For explicit finite-epsilon graphs set u=(0,r,s,1). Form the three by four matrix exp(-epsilon t_i u_j), with t_0=0, and its positive absolute minors D_0,...,D_3 as
in (19). Put Z=D_1+D_3=D_0+D_2. The plus law has
  nodes (r,1), weights (D_1/Z,D_3/Z),
and the minus law has
  nodes (0,s), weights (D_0/Z,D_2/Z).
A node u means the physical rate a+epsilon u. These are positive weights summing to one, and both laws exactly match the two scalar heat samples. Here are ALL SIX
edge conductances for either law with nodes (u,v) and weights (w,1-w). Define
  A0=w u+(1-w)v,
  B0=(1-w)u+w v,
  G0=sqrt(w(1-w))(u-v).
Then the complete graph on labelled vertices 1,2,3,4 has
  c_12=a/4+epsilon A0/2,
  c_34=a/4+epsilon B0/2,
  c_13=c_24=a/4-epsilon G0/2,
  c_14=c_23=a/4+epsilon G0/2.                                        (26)
Every edge is strictly positive for 0<epsilon<a: A0,B0>=0 and |G0|<=1/2. Its normalized Laplacian is exactly
  L=a(I-zz^T)+epsilon [e,y] U diag(u,v) U^T [e,y]^T,
  z=(1,1,1,1)/2,
  e=(1,-1,0,0)/sqrt(2),  y=(0,0,1,-1)/sqrt(2),
  U=[[sqrt(w),sqrt(1-w)],[sqrt(1-w),-sqrt(w)]].
All masses are one and all eigenvalues are 0,a,a+epsilon u,a+epsilon v. The actual full two-port heat and centered response are
  H_mu(t)=O/4+exp(-at)O/4+f_mu(t)V,
  R_mu=O/(4a)+Q_mu V,
  O=[[1,1],[1,1]],     V=[[1,-1],[-1,1]]/2.                           (27)
Both graphs therefore match every entry at t_1,t_2. For the physical unit balanced current (1,-1)/sqrt(2), the steady dissipation is exactly Q_mu. Equations (15),
(20) and (23) give the signed sharp gap
  Q_plus-Q_minus = -e_(3,2) epsilon^5/(5a^6)+O(epsilon^6).             (28)
This is a pair on the SAME four labelled vertices, with the SAME positive masses and complete topology, and conductances uniformly close to a/4. The separation
cannot be attributed to small edges or a disappearing gap. The minimax risk over the whole family is half its leading magnitude, by (1)-(5), proving the matching
coefficient claimed in (5). The physical static Kron matrix in this unit-mass two-port family is K_mu=V/Q_mu: it kills constants, and its inverse on the balanced
line is Q_mu. Since 1/(a+epsilon)<=Q_mu<=1/a, clipping the Q estimator to this interval and inverting gives norm risk at most (a+epsilon)^2 E_epsilon. The exact
extremal pair in (12) has Kron gap 2 E_epsilon/(Q_+ Q_-), so the triangle inequality, also for private randomness, gives risk at least a^2 E_epsilon. Hence its
leading minimax Frobenius coefficient is a^2 times (2). In particular it is
  e_(3,2)/(10a^4) * epsilon^5                                      (29)
in (5), with relative error O(epsilon). This Kron statement is a leading coefficient assertion, not an additional exact finite-epsilon equality.
```

The result concerns the displayed rank-one spectral family, with known masses and the exact fixed age list, rather than all graphs. Private estimator randomness is covered; random or reactive choices of sampling ages are outside this statement. The Kron assertion is a leading coefficient assertion.


## 88. Leading minimax over all deterministic coalescence-dependent ages

**theorem 88.1 (optimized deterministic ages).** In the same positive complete-network family, let $m=2q-2$ and $D=2m+1$. Allow every deterministic list of distinct positive ages to depend on $\epsilon$, including escape, collision and approach to zero. The exact leading normalized DC minimax risk, with arbitrary private estimator randomness, is

$$
E_{\mathrm{opt}}(\epsilon)=\frac{(m+1)!m!}{D!a^{2m+2}}2^{1-2D}\epsilon^D+O(\epsilon^{D+1}).
$$

Smooth perturbations of the positive zeros of $L_m^{(1)}(at)$ attain this coefficient. Every age sequence with error $O(\epsilon^D)$ converges after sorting to that Laguerre list with deviations $O(\epsilon)$. This differs from holding the ages fixed: the fixed-age coefficient in §87 remains exactly as stated. Sampling ages are deterministic and nonreactive; a random seed selecting ages is outside this statement.

Continuation I §§67–68 already use Radau quadrature, its factorial defect, the same moment Jacobian and perturbation of ages on a known fixed-pole Euclidean weight ball. Those methods are inherited here. The present claim is the continuum sup-norm coefficient for unknown nodes in a shrinking interval and uniform exclusion/localization of arbitrary signed-coefficient collision or escape. Section 68 already resolves its earlier private-causal constant. No new quadrature method or worldwide priority is claimed.

For $q=2$, the optimized normalized DC coefficient is $1/(5120a^6)$, strictly below the fixed Laguerre coefficient $e_{(3,2)}/(10a^6)$. In the unit-mass two-port balanced family the optimized Kron coefficient is $1/(5120a^4)$. The common power is $4q-3$; this improvement concerns the leading constant.

Complete analytical derivation in the author’s notation:

```text
Exact leading minimax over all coalescence-dependent sampling ages
Continue the physical positive complete-network family and known masses of proof.txt. Fix a>0, q>=1, let m=2q-2, d=m+1 and D=2m+1. For each epsilon>0 the designer may
choose ANY deterministic list of m distinct positive ages before any measurement. The ages may depend on epsilon with no bound, may approach zero or each other, and may
escape to infinity. Let E_opt(epsilon) be the infimum of the worst expected absolute error for the normalized centered DC quantity among these age lists and all
estimators, with arbitrary private estimator randomness. Then
  E_opt(epsilon)
    = [(m+1)! m!/(D! a^(2m+2))] 2^(1-2D) epsilon^D
       + O(epsilon^(D+1)).                                      (A)
Centered-response risk scales by ||V||_F and balanced-current risk by beta^2. The Kron factor a^2 applies only to the unit-mass two-port family of Section 87, not arbitrary masses or ports. There are explicit smooth perturbations of the positive roots
of L_m^(1)(a t) that attain (A). Conversely any schedule sequence with error O(epsilon^D) converges, after sorting, to those roots, with age deviations O(epsilon). The
claim concerns deterministic nonreactive sampling ages and arbitrary estimation, potentially randomized. It imposes no sign constraint on linear approximation
coefficients. It does not apply to reactive ages or a private random seed selecting the ages.
1. Reduction to approximation and the Radau jet.
By proof.txt, for each age list T its exact minimax error is the distance from f(lambda)=1/lambda to S_T=span(1,exp(-t_i lambda)), uniformly on [a,a+epsilon]. Thus it
suffices to optimize these distances, and the prior physical aliases supply the lower risks without relaxing positivity.
Let tau_0=0, and let tau_1,...,tau_m be the simple positive Laguerre nodes. The polynomial U(t)=prod_(i=1)^m(t-tau_i) is orthogonal to all polynomials of degree <m for
weight t exp(-a t), by the same Rodrigues argument as proof.txt. Choose weights b_i giving exact quadrature for all degrees <=m against exp(-a t)dt, by interpolation at
the nodes. For a polynomial W of degree <=2m divide by t U(t). The remainder has degree <=m and the quotient degree <=m-1. The divided part integrates to zero by
orthogonality and evaluates to zero at every node. Thus quadrature is exact through degree 2m. Every weight is positive by applying exactness to the square of its
Lagrange polynomial. This includes m=0 with b_0=1/a and the empty list.
For the corresponding g_0(lambda)=sum_i b_i exp(-tau_i(lambda-a)),
the residual jet at a vanishes through order 2m. Its Dth derivative
equals (-1)^D times the deficit of quadrature for t^D. Subtracting the
monic t U(t)^2 from t^D leaves degree <=2m and does not affect the
quadrature evaluations. Therefore the Dth coefficient of the residual is
  c = (-1)^D /D! * integral_0^infinity t U(t)^2 exp(-a t)dt
    = (-1)^D (m+1)! m!/(D! a^(2m+2)).                            (B)
The Laguerre norm in the second identity also follows by Rodrigues and
integration by parts m times against the same monic polynomial.
2. A constructive schedule with the asserted leading error.
The map from b_0,...,b_m and t_1,...,t_m to their moments of orders 0,...,2m has nonsingular derivative at the Radau data. A linear functional annihilating the derivative
would be a polynomial of degree <=2m which vanishes at zero and to second order at every tau_i>0, since each b_i>0. Such a polynomial is zero by its counted zeros. Thus
the inverse function theorem allows independent prescribed perturbations of all these jets for small epsilon.
Let C_D(x)=2^(1-2D) T_D(2x-1)=x^D+sum_(j<D)c_j x^j be the monic
Chebyshev polynomial on [0,1]. Pick b_i(epsilon),t_i(epsilon) so that
  (f-g_epsilon)^(j)(a)=c j! c_j epsilon^(D-j),   0<=j<D,
where g_epsilon(lambda)=sum_i b_i(epsilon) exp(-t_i(epsilon)(lambda-a)).
These jet targets differ by O(epsilon) from the Radau data, and the
chosen parameters differ by O(epsilon). They retain distinct positive
ages and positive weights. The Dth coefficient is c+O(epsilon)
and the derivatives in a fixed neighborhood are uniformly bounded.
Taylor gives the uniform residual
  c epsilon^D C_D(x)+O(epsilon^(D+1)),  lambda=a+epsilon x.
Alternation yields its leading norm and proves the upper bound in (A).
For m=0 this chooses the midpoint approximant at leading order.
3. No age escape or collision for a schedule with this order.
Consider any sequence epsilon down to zero and any approximants
g in S_T with uniform error O(epsilon^D). Sorting delays, write
u_i=t_i/(1+t_i), u_0=0, and use the normalized annihilator
  L_T=prod_(i=0)^m[(1-u_i) partial_lambda + u_i].
All coefficients are uniformly bounded, including if some ages
escape. Its constant coefficient is exactly zero.
Put r=f-g and r_epsilon(x)=r(a+epsilon x). As distributions on
(0,1),
  sum_(j=1)^d A_j(T) epsilon^(d-j) partial_x^j r_epsilon(x)
      = epsilon^d (L_T f)(a+epsilon x).
Here A_j are the coefficients of L_T. Test against any fixed smooth
compactly supported test function, integrating its derivatives in the
left expression. The uniform error bound implies
  integral test(x) (L_T f)(a+epsilon x) dx = O(epsilon^(D-d)) = O(epsilon^m).
For m>=1 expand L_T f in a Taylor polynomial of order m-1, whose
uniform remainder is O(epsilon^m) because the coefficient vector is
bounded. Using m test functions with an invertible monomial moment
matrix gives
  (L_T f)^(k)(a)=O(epsilon^(m-k)),  0<=k<m.
For example the tests x^j times a nonnegative smooth bump positive on
an open interval have a positive definite Gram matrix. For m=0 the
derivative conclusion is empty.
Along every subsequence choose a convergent subsubsequence of the
compact u vector. In its limit each u_i=1 drops a factor to the identity.
The limit L_infty has order r>=1, still has zero constant coefficient,
and its highest coefficient is positive. The numerator of
  lambda^(r+1) L_infty f(lambda)=sum_(j=1)^r A_j(-1)^j j! lambda^(r-j)
has degree <=r-1 with nonzero constant term. It cannot have a zero
of order m unless r>=m+1=d. The displayed derivative bounds therefore
rule out ANY escaping age. With all ages finite, use the same exact
moment-polynomial argument as proof.txt for maximal cancellation:
a monic degree-d P(t)=prod_(i=0)^m(t-t_i) whose Laplace integral has
order m at a is unique, since its constant-normalized numerator is
proportional to (b-a)^m. Thus its nonzero roots are precisely the
Laguerre roots. Coinciding and zero limits are ruled out by their
simplicity and positivity. Every subsequence limit is that ordered list,
so the whole age sequence tends to it.
4. Uniform lower coefficient and rate of approach.
Once the ages are near the Radau ages, the exponential jet Vandermonde through order m is uniformly invertible. Let h_T be the corresponding unique first-d-jet matching
exponential approximant to f at a. Its coefficients are bounded and f-h_T=O(epsilon^d) on the interval. The difference g-h_T has the same uniform order. In the rescaled
exponential basis whose initial derivatives agree with monomials, the evaluation matrix at d fixed distinct points is uniformly invertible for all these nearby age lists.
Its coefficients in that rescaled basis are O(epsilon^d). Passing back to the unscaled exponentials multiplies those coefficients by at most epsilon^(-m) and a bounded
jet basis change. Hence the original coefficients of g are bounded, and all its derivatives near a are bounded. This step places no sign assumption on the coefficients.
Now Taylor-expand r to degree D on the rescaled interval with
uniform remainder O(epsilon^(D+1)). Evaluate at D+1 distinct fixed
points. Invertibility of the monomial evaluation matrix gives
  r^(j)(a)=O(epsilon^(D-j)),  0<=j<D.
Taking limits in these moments, with ages already near their distinct
Radau values, identifies the weights uniquely as b_i by the first
m+1 of the moments. The nonsingular full-jet map in part 2 then gives
all parameter errors O(epsilon). In particular r^(D)(a)/D!=c+O(epsilon).
Write the Taylor expansion as epsilon^D times a degree-D polynomial
with top coefficient c+O(epsilon), plus an O(epsilon^(D+1)) remainder.
The norm of that polynomial is at least |c+O(epsilon)| 2^(1-2D)
by the monic Chebyshev extremal property, giving the lower bound.
All constants for this step are locally uniform. For sequences with
a common error bound M epsilon^D, the compactness argument in part 3
implies uniformly that their parameters enter a fixed small Radau
neighborhood for all sufficiently small epsilon. Thus the lower
bound is uniform over near-minimizers, and schedules with larger
error cannot reduce the infimum. This gives (A), including its
O(epsilon^(D+1)) remainder.
For comparison, at the fixed Laguerre list the coefficient from proof.txt is |c| dist_infinity(x^D,polynomials_<d). Except m=0 this is strictly larger than |c| 2^(1-2D):
the unique monic extremizer has nonzero x^(D-1) coefficient, which cannot be supplied by a polynomial of degree <d. Thus tuning the ages genuinely changes the leading
physical minimax constant while keeping the same maximal power. At each tuned schedule, the exact extremal physical pair exists by the original alternation/cofactor
argument, with positive weights and fixed graph, masses and spectral gap. The private estimator risk has the same constant because the pair has identical full measurement
matrices.
```

## 89. Provenance and verification boundary

Research author: the independently assigned heat research seat, 12 December 2026. Theory comparisons use immutable `8d87be68f9f2ed17b8799411fafba68c58151c61`. The full supplied proof is retained in the persistent research workspace at `dec12-marginal-and-exact/heat/proof.txt`, SHA-256 `72d5344abf5e5c6adada788aa555c2e5fc658131447be1f1a895ffb53868cb8f`. This is an ordinary analytical Theory result; no Lean/kernel, frozen or full-conjecture acceptance is claimed.  Independently APPROVED in `heat/coordinator-audit.txt` (SHA-256 `b81e2e99258f678c2488f154651c64b33d532ecd6c0a13797300760898d3addf`). The optimized-age author proof is retained at `dec12-marginal-and-exact/heat/optimized-age-proof.txt`, SHA-256 `82e7a18baa3bf027cc8078aa868526803f4fbd8a50e91b61f1f3de1115099553`, independently approved by `heat-design-audit/audit.txt`, SHA-256 `d2c2429b22b0edec88c89b64927c45a1e1d9fdfc2c1d9f34731a069272976895`. Existing manuscript and atom bytes are preserved.

## 追加锚（本行以下为增补区）
