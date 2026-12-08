# Zero-net control and heat spectral inversion, continuation I

Author: The Omega Institute
License: CC-BY-4.0

This continuation uses the physical hidden-matching family and the
collocated heat response proved in [§§62–63 of the first volume](ZERO_NET_CONTROL_AND_HEAT_SPECTRAL_INVERSION.md#62-exact-hodge-counting-with-two-omitted-coordinates).
Let $k$ be the number of hidden vertices and let the number left
unmeasured be $t$, so the strategy uses at most $k-t$ distinct
coordinates. The unknown parameter is the matching $F$ and the
target is its cardinality, which is the degree-one Hodge kernel
dimension. Each physical input is chosen before the private seed.
Let $R_{k,t}$ be the infimum of the maximum count error over all
physical matchings. The exact heat and resolvent data on queried
coordinates are equivalent to their active vertices and internal
matching edges. The upper bounds below use one fixed positive
heat age.

## 64. The sharp number of coordinates one may leave unmeasured

**Theorem 64.1 (Square-root threshold and Poisson minimax limit).**
For $t=o(\sqrt k)$ and $t\ge2$,

$$
R_{k,t}\sim\frac{\binom t2}{k}.
$$

For $t=0,1$ the error is zero. If $t/\sqrt k\to c\in(0,\infty)$,
then with $\mu=c^2/2$,

$$
R_{k,t}\longrightarrow 1-\max_{h\ge0}\frac{e^{-\mu}\mu^h}{h!}.
\tag{64.1}
$$

If $t/\sqrt k\to\infty$, then $R_{k,t}\to1$. The lower bounds
allow adaptive selection and access to all exact heat and
resolvent data.

**Proof.** Let $S$ be the measured set, let $H$ count the edges
inside its omitted complement, and let $L$ count the isolated
vertices in that complement. The data determine the number of
edges meeting $S$, denoted $J=|F|-H$, by counting internal
edges and queried active vertices with unqueried partners.
Those active vertices also fix the number of cross edges.
Thus the data determine $D=L+2H$, which is $t$ minus that
number of cross edges.

Fix $a>0$. Give a matching prior weight proportional to
$a^{k-2|F|}$ and put $Z_k(a)$ for the sum of the weights.
This label-exchangeable prior is independent of the private
seed. As in §62, with any fixed seed each conditional reply
has the same law for every unused chosen label after labeling
it by its query position. Padding to $k-t$ queries can only
improve prediction. All exact observations are functions of
these replies, so the Bayes risk against any policy is bounded
below by the Bayes risk for one fixed set of size $k-t$.
Conditional on its complete signature the cross edges can be
matched to distinct omitted labels in an arbitrary injection.
Each such injection leaves exactly $D$ free labels. On those
free labels the posterior weight of a completion with $h$
edges is proportional to $a^{D-2h}$ per matching. It follows
that the conditional law of $H$ depends on the observations
only through $D$. Since $J$ is known, predicting the count
is equivalent to predicting $H$ from $D$.

The recurrence $Z_k=aZ_{k-1}+(k-1)Z_{k-2}$ holds by
examining the first label. Write $(x)_j=x(x-1)\cdots(x-j+1)$.
If $I$ counts the isolated labels in the full matching, then

$$
\mathbb E(I)_j=a^j(k)_j Z_{k-j}/Z_k,\qquad
\mathbb E I^2=a^2 k+(1-a^2)\mathbb E I .
$$

The second identity and Cauchy–Schwarz give
$\mathbb E I=O_a(\sqrt k)$ and $Z_{k-2}/Z_k\sim1/k$ by
the recurrence. Hence $Z_{k-4}/Z_k\sim k^{-2}$ and
$\mathbb E(I)_4\sim a^4 k^2$. To replace the falling
factorial by $I^4$, use
$0\le I^4-(I)_4\le6 I^3$ and
$\mathbb E I^3\le(\mathbb E I^2\,\mathbb E I^4)^{1/2}$.
These first bound $\mathbb E I^4=O_a(k^2)$ and then give
$\mathbb E I^4\sim a^4 k^2$. Thus $I^2/k\to a^2$ in
mean square and $\mathbb E I\sim a\sqrt k$, for example
by $|I/\sqrt k-a|\le |I^2/k-a^2|/a$. The first factorial
identity and telescoping now give $Z_{k-j}/Z_k\sim k^{-j/2}$
for every fixed $j$.

Counting marked isolated labels and marked disjoint edges in
the omitted set yields

$$
\mathbb E[(L)_i(H)_j]
=\frac{a^i(t)_{i+2j}}{2^j}\frac{Z_{k-i-2j}(a)}{Z_k(a)} .
\tag{64.2}
$$

At $t/\sqrt k\to c$ these converge to the mixed factorial
moments of independent Poisson variables $L_\infty,H_\infty$
with means $ac,c^2/2$, respectively. The ordinary moments
converge as well. The higher moment bounds give tightness and
uniform integrability of each fixed moment, and the limiting
law has a finite moment generating function everywhere. This
proves weak convergence by moment determinacy and hence total
variation convergence on the countable lattice. The optimal
probability of predicting $H$ from $D$ is Lipschitz in that
joint law for total variation, by taking the supremum over
decision rules. The limiting success is at most the modal
mass of $H_\infty$ plus

$$
\big\|\mathcal L(H_\infty,L_\infty+2H_\infty)
-\mathcal L(H_\infty,L_\infty)\big\|_{\mathrm{TV}}
\le 2\mu \max_j\Pr(L_\infty=j).
$$

For the inequality, condition on $H_\infty$ and telescope shifts
of the unimodal Poisson law. Its total variation distance from
its unit translate is its modal mass. This mass tends to zero
as $a\to\infty$ by Stirling's formula. For each fixed $a$ the
prior was over physical inputs before the seed. Sending $a$
to infinity after taking the limit in $k$ gives the lower bound
of (64.1).

For attainment omit a uniform $t$-subset. With a fixed matching
of size $r$, the factorial moments of $H$ are

$$
\mathbb E_r(H)_j=(r)_j(t)_{2j}/(k)_{2j}.
$$

At $t/\sqrt k\to c$ the law is uniformly close in total
variation, over $0\le r\le\lfloor k/2\rfloor$, to the Poisson
law of mean $\mu_k(r)=rt(t-1)/(k(k-1))$. Indeed every sequence
$r/k$ has a convergent subsequence, and these factorial moments
give the asserted Poisson limit along it by the same moment
argument. Continuity of the Poisson law yields uniformity by
compactness.

Estimate $\mu_k(r)$ by $\widehat\mu_k=\mu_k(J)$ from the
observed count $J$. Choose independent uniform
$U$ on $[-k^{-1/4},k^{-1/4}]$ and report $J$ plus
$\lfloor\max(0,\widehat\mu_k+U)\rfloor$, truncated to the
permitted count interval. For the same $U$ with $\mu_k(r)$
in place of $\widehat\mu_k$, this correction is a near-mode
of the Poisson law uniformly in $r$. In fact it is a mode
at a rate within $k^{-1/4}$ of $\mu_k(r)$ and the Poisson
law changes in total variation by at most the rate difference,
by independent Poisson addition. The probability the two
corrections differ is $o(1)$ uniformly: conditional on $H$,
the rates differ by $Ht(t-1)/(k(k-1))=O(H/k)$, while a
bounded number of integer thresholds lies in the full range.
The uniform jitter therefore gives disagreement probability
$O(k^{-3/4}\mathbb E H)=o(1)$. We obtain success at least
the modal mass of the Poisson law at $\mu_k(r)$ minus $o(1)$.
The modal mass decreases with the mean because Poisson
addition convolves with a probability law. The largest mean
tends to $\mu$, giving the required uniform upper bound on risk.

If $2\le t=o(\sqrt k)$, ignoring missed edges has error
at most $\mathbb E_r H\le \binom t2/(k-1)$. For the converse
use $a=1$ in (64.2). Put $\nu=\binom t2/k$. Then
$\mathbb EH\sim\nu$ and $\mathbb E\binom L2\sim\nu$,
while $\mathbb E(H)_2$, $\mathbb E[HL]$ and
$\mathbb E(L)_3$ are $o(\nu)$. These bounds exclude the
events with additional edges or isolated vertices, giving
$\Pr(H=1,L=0)\sim\nu$ and $\Pr(H=0,L=2)\sim\nu$.
At $D=2$ the two posterior completions are equally likely
and have different counts. This gives risk at least
$\Pr(D=2)/2\sim\nu$. At $t=0,1$ an internal omitted
edge is impossible. Finally the minimax risk increases
with the number omitted. For $t/\sqrt k\to\infty$ apply
the critical lower bound at each fixed $c$ and let $c$
grow. The Poisson modal mass tends to zero. $\square$

## 追加锚（本行以下为增补区）

## 65. Signed heat differences with sharp directional mode counts

This section uses [Theorem 948.1 and its interpolation witness](ORDINARY_PETZ_MARGINAL_NOISE_AND_BOUNDARY_TESTING_CONTINUATION_XIII.md#948-exact-all-pole-reading-bounds-and-sharp-ordinary-petz-coefficients)
at Theory pin `759004930894358f7b799a8da32bb5acc0196d0c`.
The unsigned grounded-heat bound follows directly from that theorem.
The refinement here counts the two signs of a spectral difference
separately and retains sharpness under equal mass and physical connectivity.

Let $A_i>0$ be the mass-normalized grounded conductance generators
of two finite networks, with real collocated ports $g_i$. Put

$$
\begin{gathered}
\mu_i=\sum_b\|P_{i,b}g_i\|^2\delta_b,\qquad
H_i(t)=g_i^Te^{-tA_i}g_i,\qquad
R_i(s)=g_i^T(sI+A_i)^{-1}g_i,\\
\sigma=\mu_1-\mu_2=\sum_{j=1}^q c_j\delta_{b_j},\qquad
n_+=\#\{j:c_j>0\},\quad n_-=\#\{j:c_j<0\},\\
F=R_1-R_2,\qquad H=H_1-H_2,\qquad
I=g_1^TA_1^{-1/2}g_1-g_2^TA_2^{-1/2}g_2
  =\sum_j c_jb_j^{-1/2}.
\end{gathered}
$$

Here the $b_j>0$ are distinct and zero residual coefficients have
been deleted after combining common poles. A visible mode means a
distinct eigenvalue with nonzero port residue, irrespective of its
eigenspace dimension. Write $x_+=\max(x,0)$.

**Theorem 65.1 (Separate signed observation constants).** The actual
heat difference has Carleman energy

$$
\begin{aligned}
\mathcal E(H)&=\int_0^\infty |F(s)|^2\,ds
 =\int_0^\infty\!\int_0^\infty
       \frac{H(t)H(u)}{t+u}\,dt\,du,\\
I&=\frac1{\sqrt\pi}\int_0^\infty\frac{H(t)}{\sqrt t}\,dt,
\qquad
(I_+)^2\le n_+\mathcal E(H),\qquad
((-I)_+)^2\le n_-\mathcal E(H).
\tag{65.1}
\end{aligned}
$$

Consequently, for networks with $k_1,k_2$ visible modes,

$$
-\sqrt{n_-\mathcal E(H)}\le I\le\sqrt{n_+\mathcal E(H)},
\qquad
|I|^2\le\max\{k_1,k_2\}\mathcal E(H).
\tag{65.2}
$$

In particular two $k$-mode positive spectra have coefficient $k$.
The sharper residual counts in (65.1) can be smaller than $k_1,k_2$.

*Proof.* The Laplace identity $F(s)=\int_0^\infty e^{-st}H(t)\,dt$
gives the first equality in (65.1), and the gamma integral gives the
reading formula. These exchanges are absolutely convergent: for some
$M,c>0$, $|H(t)|\le Me^{-ct}$, and
$\int\!\int e^{-c(t+u)}(t+u)^{-1}\,dt\,du=1/c$.
Thus this is the Carleman energy of the physical heat data, including
their signs.

If $n_+>0$, form the witness $u_+$ of (948.5)–(948.17) using just
the positive residual poles, and write

$$
B_+(w)=\prod_{c_j>0}\frac{w-\sqrt{b_j}}{w+\sqrt{b_j}},\qquad
h_+(b)=\int_0^\infty\frac{u_+(s)}{s+b}\,ds
       =\frac{\Phi(B_+(\sqrt b))}{\sqrt b}.
$$

For real $|v|<1$,

$$
\Phi(v)=(1-v^2)\frac{\operatorname{atanh}v}{v}
       =\int_0^1\frac{1-v^2}{1-v^2x^2}\,dx\in(0,1],
\tag{65.3}
$$

with the continuous value at zero; equality to one occurs only at
$v=0$. Hence $h_+(b_j)=b_j^{-1/2}$ on the positive support and
$h_+(b)\le b^{-1/2}$ at every positive $b$. Multiplication by the
negative residues reverses that last inequality, so

$$
I\le\sum_jc_jh_+(b_j)
 =\int_0^\infty u_+(s)F(s)\,ds
 \le\|u_+\|_2\|F\|_2\le\sqrt{n_+}\|F\|_2.
$$

If $n_+=0$, then $I\le0$ directly. Apply the same argument to
$-\sigma$ for the other direction. Also $n_+\le k_1$ and
$n_-\le k_2$. If both signs occur and $I\ne0$, the applicable
directional inequality is strict at every fixed finite configuration:
the witness norm is strictly below $n_+$ when $n_+\ge2$, and when
$n_+=1$ the negative support makes the first inequality strict.
The opposite direction is identical. $\square$

**Proposition 65.2 (Sharpness at every exact pair of physical orders).**
For every prescribed $m,n\ge1$, the best positive and negative
directional coefficients are respectively $m,n$, even when the two
networks have exactly $m,n$ visible modes, strictly positive port
coordinates, unit collocated spectral mass
$H_1(0)=H_2(0)=\|g_1\|^2=\|g_2\|^2=1$, and connected induced
interior graphs. Thus the best absolute coefficient at these orders
is $\max(m,n)$.

*Proof.* For $\varepsilon\downarrow0$ take $b_j=\varepsilon^j$,
$1\le j\le m$, choose distinct fixed $\beta_i>1$ and positive
$a_i$ with $\sum_{i=1}^n a_i=1$, and set

$$
W_\varepsilon=\sum_{j=1}^m\sqrt{b_j},\qquad
\mu_\varepsilon=W_\varepsilon^{-1}
                  \sum_{j=1}^m\sqrt{b_j}\,\delta_{b_j},\qquad
\nu_\varepsilon=\sum_{i=1}^n a_i\delta_{\beta_i}.
\tag{65.4}
$$

Before the common normalization by $W_\varepsilon$, the reading
difference tends to $m$. The resolvent of the negative part has
$L^2(ds)$ norm $O(W_\varepsilon)$, whereas (948.19) gives

$$
\left\|\sum_{j=1}^m\frac{\sqrt{b_j}}{s+b_j}\right\|_2^2
 \longrightarrow m.
$$

Thus $I^2/\mathcal E\to m$ with $I>0$. Common normalization
preserves this quotient and makes both masses exactly one. Interchange
the roles, using $n$ separated slow poles in the second network, to
obtain the negative coefficient $n$ at the same prescribed orders.

Realize either probability law by unit-capacitance interior vertices,
each joined to a common Dirichlet ground with conductance equal to
its pole; the port coordinates are the positive square roots of its
weights. To connect the interiors, add conductance $\delta>0$ along
an interior spanning path, keeping each unit port unchanged. At each
fixed $\varepsilon$, sufficiently small $\delta$ preserves simplicity,
visibility and disjointness of the two spectra. Fractional powers and
spectral projections are continuous there. The squared resolvent
difference is dominated by $4/(s+c_\varepsilon)^2$ for a common
$c_\varepsilon>0$, so the energy is continuous too. Choosing $\delta$
small at each $\varepsilon$ preserves the limiting quotient. The
residual counts remain exactly $m,n$. $\square$

**Proposition 65.3 (Fixed age windows have no uniform inverse modulus).**
Fix $0\le a<T<\infty$ and $s_0>0$. Even with one visible mode
per network, connected interiors and unit spectral masses, heat
differences can tend uniformly to zero on $[a,T]$, and resolvent
differences can tend to zero in $L^2([s_0,\infty),ds)$, while
$|I|\to\infty$.

*Proof.* Use $\mu_\varepsilon=\delta_\varepsilon$ and
$\nu_\varepsilon=\delta_{4\varepsilon}$, each a single
unit-capacitance vertex connected to ground. Then

$$
\|H\|_{L^\infty[a,T]}\le3\varepsilon T,\qquad
\|F\|_{L^2[s_0,\infty)}\le
       \frac{\sqrt3\,\varepsilon}{s_0^{3/2}},\qquad
I=\frac1{2\sqrt\varepsilon}.
\tag{65.5}
$$

The bounds follow from the mean value theorem and
$F(s)=3\varepsilon/((s+\varepsilon)(s+4\varepsilon))$.
For any larger prescribed exact orders, assign total mass
$O(\varepsilon)$ to the additional distinct fixed poles in each
network and subtract it from that network's slow-pole mass. The
heat and resolvent errors still vanish and the reading still diverges.
The path perturbation of Proposition 65.2 can be chosen small enough
to retain these conclusions with connected interiors. Exact heat
data on an open age interval still give uniqueness by analyticity;
(65.5) rules out uniform stability, not exact uniqueness. $\square$

**Proposition 65.4 (Exact conditional constant on a finite age window).**
If the distinct candidate residual poles $b_1,\ldots,b_q>0$ are
known, define $d_j=b_j^{-1/2}$, $\mathbf1=(1,\ldots,1)^T$ and

$$
Q_{ij}=\int_a^T e^{-(b_i+b_j)t}\,dt
 =\frac{e^{-(b_i+b_j)a}-e^{-(b_i+b_j)T}}{b_i+b_j}.
$$

For arbitrary real residual coefficients on this support, the exact
constant in $|I|^2\le C\int_a^T|H(t)|^2\,dt$ is
$C=d^TQ^{-1}d$. Under the equal-mass constraint
$\sum_jc_j=0$, it improves to the exact constant

$$
C_0=d^TQ^{-1}d
 -\frac{(\mathbf1^TQ^{-1}d)^2}{\mathbf1^TQ^{-1}\mathbf1}.
\tag{65.6}
$$

Exactness here is on the indicated real coefficient space; an
additional prescribed sign pattern may reduce its optimum.

*Proof.* Distinct exponentials are linearly independent on every
nondegenerate interval, so $Q$ is positive definite. The energy is
$c^TQc$ and the reading is $d^Tc$. Cauchy–Schwarz in this Gram
inner product gives $C$ with equality at $c=Q^{-1}d$. On
$\mathbf1^Tc=0$, subtract $\gamma\mathbf1$ from $d$, where
$\gamma=(\mathbf1^TQ^{-1}d)/(\mathbf1^TQ^{-1}\mathbf1)$.
The vector $Q^{-1}(d-\gamma\mathbf1)$ satisfies the constraint
and attains (65.6). For $q=1$ this constrained space is zero and
$C_0=0$. For $q\ge2$ any nonzero constrained extremizer has both
signs; dividing its Jordan parts by their common mass realizes it
as a difference of unit positive spectral laws. In the two-pole
example (65.5),

$$
C_0=\frac{(\varepsilon^{-1/2}-(4\varepsilon)^{-1/2})^2}
 {\int_a^T(e^{-\varepsilon t}-e^{-4\varepsilon t})^2\,dt}
 \sim\frac1{12(T^3-a^3)\varepsilon^3}.
$$

Thus the exact conditional constant is consistent with the absence
of a uniform window bound. $\square$

The earlier [exact spectral recovery and heat-alias results](ZERO_NET_CONTROL_AND_HEAT_SPECTRAL_INVERSION.md#5-finite-spectral-and-path-recovery)
concern identification and finite observations; the
[window Gramian estimate](ZERO_NET_CONTROL_AND_HEAT_SPECTRAL_INVERSION.md#4-sharp-stability-on-a-positive-time-window)
controls an anchored heat response. The target here is instead the
fractional inverse reading of a signed difference. The interpolation
witness and separated-scale Gram limit remain attributed to §948;
the signed comparison, equal-mass sharpness at exact physical orders,
and conditional window constant are the additions above.

**Corollary 65.5 (Sharp deterministic recovery from the full resolvent).**
Fix $k\ge1$ and consider the physical networks with exactly $k$ visible
poles and unit collocated port. Given $Y=F+e$ with
$\|e\|_{L^2(ds)}\le\delta$, the minimax absolute error for
$I=\langle g,A^{-1/2}g\rangle$ is exactly $\sqrt{k}\,\delta$. This
constant also holds when the induced interior graph is connected.

**Proof.** At any $Y$ compatible with a network, the responses of two
compatible networks have $L^2$ distance at most $2\delta$. The signed
inequality gives a target diameter of at most $2\sqrt{k}\,\delta$.
The midpoint of the infimum and supremum of compatible targets has
error at most $\sqrt{k}\,\delta$. For a Borel estimator one can use the
spectral class with exactly $k$ distinct positive poles and positive
unit-sum residues. It is exhausted by compact sets with frequencies
in $[1/n,n]$, consecutive gaps at least $1/n$, and residues at least
$1/n$. The response and target are continuous on each compact set.
Closed-ball feasibility on these compact sets gives Borel infima and
suprema, and their countable union gives the stated estimator.
Every network in the more restricted interior class belongs to this
spectral class.

For $\delta>0$ take the sharp unit-mass physical pairs above, each
with exactly $k$ visible poles and connected interiors. If the
response distance in one pair is $D_0>0$, multiply every conductance
in both networks by $c=(D_0/(2\delta))^2$, with the ports fixed.
The responses become $c^{-1}F(s/c)$, so response distance and target
difference both scale by $c^{-1/2}$. The new response distance is
$2\delta$. The midpoint response is compatible with both networks
and forces half their target difference as error on one of them.
The ratios from the sharpness construction make this half-gap
approach $\sqrt{k}\,\delta$. At $\delta=0$ the response uniquely
determines the target. $\square$

## 追加锚（本行以下为增补区）
