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
