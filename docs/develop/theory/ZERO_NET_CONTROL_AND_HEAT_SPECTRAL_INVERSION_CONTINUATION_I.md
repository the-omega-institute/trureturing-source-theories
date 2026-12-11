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

## 66. A common positive one-skeleton with different integral and CSS topology

**Theorem 66.1 (Exact heat equality and distinct index).** Let the common one-skeleton be the simple complete graph on vertices $0,1,2,3$, with all six edge conductances and all vertex, edge, and face masses equal to one. Orient every edge $i<j$ from $i$ to $j$. For $i<j<k$ put
$$
t_{ijk}=e_{jk}-e_{ik}+e_{ij}.
$$
Use the coherently oriented tetrahedron face boundaries
$$
c_1=t_{123},\qquad c_2=-t_{023},\qquad c_3=t_{013},\qquad c_4=-t_{012}.
$$
They satisfy $c_1+c_2+c_3+c_4=0$. Let $X_T$ be this tetrahedral boundary, and let $X_Q$ be the regular cellular complex with three faces whose boundaries are the four-edge simple cycles
$$
d_j=c_1+c_{j+1},\qquad j=1,2,3.
$$
The shared edge cancels in each sum, so each $d_j$ is a simple quadrilateral. Attach one polygonal disc along each cycle. The complexes have identical labeled physical vertices and edges.

Writing $B_1$ for the common incidence matrix, the unit-cell upper stiffnesses agree exactly as integer matrices:
$$
\sum_j d_jd_j^{\mathsf T}
=3c_1c_1^{\mathsf T}+c_1(c_2+c_3+c_4)^{\mathsf T}+(c_2+c_3+c_4)c_1^{\mathsf T}+\sum_{i=2}^4c_ic_i^{\mathsf T}
=\sum_i c_ic_i^{\mathsf T}.
$$
Hence $\Delta _0=B_1B_1^{\mathsf T}$ and $\Delta _1=B_1^{\mathsf T}B_1+B_2B_2^{\mathsf T}$ agree, including every matrix entry. Therefore every full vertex/edge heat and resolvent matrix, every compressed port, every time derivative, and every directed current transfer function in these degrees agrees. The same holds for $(I+p\Delta _1)$ on every common current modulo $p^k$. The physical Kirchhoff metric graph on the same six positive cables, with common lengths and masses, has identical continuum vertex/edge graph heat data; the additional degree-two cochains are the actual cell operators of the two models.

The vectors $c_i$ have squared norm $3$ and mutual inner products $-1$, so their Gram matrix is $4I_4-\mathbf1\mathbf1^{\mathsf T}$. The vectors $d_j$ have squared norm $4$ and are pairwise orthogonal. Thus the full degree-two heat traces are respectively $1+3e^{-4t}$ and $3e^{-4t}$. Their real Hodge indices are their Euler characteristics, namely $2$ and $1$. They are also the full heat supertraces for every $t$: the degree-zero and degree-one traces agree, while the base complexes have graded spectra $(0,4,4,4)$ and $(4,4,4,4,4,4)$, and the degree-two spectra are as above. In this two-point family, one degree-two trace at any positive time distinguishes the index. Every lower-degree deterministic or randomized observation has the same law under the pair, even adaptively; index testing from only those observations has equal-prior and minimax error $1/2$.

**Theorem 66.2 (Integer lattice, first nonunit Smith factor, and CSS erasure).** The three boundaries of triangles through $0$ form a $\mathbb Z$-basis of $\ker B_1$: the tree consisting of the three edges incident to $0$ gives their fundamental cycles, and every integral circulation is determined by its three non-tree coordinates. In particular $c_2,c_3,c_4$ form this basis. Put $b_i=c_{i+1}$. Then
$$
d_i=-\sum_{j\ne i}b_j.
$$
Their integer span is the even-coordinate-sum sublattice of $\mathbb Z^3$. Indeed every generator has even coordinate sum, while the coefficient matrix is $I-\mathbf1\mathbf1^{\mathsf T}$, of determinant $-2$; hence the containment is equality. Consequently
$$
H_1(X_T;\mathbb Z)=0,\quad H_2(X_T;\mathbb Z)\cong\mathbb Z,\qquad H_1(X_Q;\mathbb Z)\cong\mathbb Z/2,\quad H_2(X_Q;\mathbb Z)=0.
$$
The Smith factors for the quadrilateral boundary map into the integral cycle lattice are $1,1,2$: its determinant has modulus $2$ and it has a $2\times2$ unit minor. Thus the first nonunit factor is $2$, and this $2$-primary obstruction is invisible to the common $\Delta _1$, even with exact integer matrix entries or all modulo-$p^k$ reads.

Over $\mathbb F_2$, take the CSS code with one qubit per physical edge and checks from $B_1$ and $B_2$. The tetrahedral code has zero logical dimension, whereas the quadrilateral code has one encoded qubit. The fixed three physical edges of triangle $012$ support a nontrivial $Z$ logical in $X_Q$: the triangle is an odd-parity cycle, while every quadrilateral boundary has even edge parity. In $X_T$ the same chain is a face boundary. Therefore this identical three-edge erasure is uncorrectable in $X_Q$ and correctable in $X_T$, by the CSS erasure criterion (there is no supported nontrivial logical Pauli exactly when the erasure is correctable). The logical $Z$ class of any cycle on this gadget is measured by the sum of its six edge coefficients modulo $2$. The triangular witness shows why lower-degree heat data cannot determine which cycle is a physical stabilizer.

**Theorem 66.3 (Matched counts and all global graded heat traces).** Take two distinctly labeled $K_4$ gadgets joined only at vertex $0$, with disjoint edge sets. In the first complex use $X_T$ on the left and $X_Q$ on the right. In the second, swap the face types. Both complexes are connected, have the same labeled graph and cell counts, and have identical $\Delta _0$ and $\Delta _1$ on the full common physical bases. In degree two the operators are direct sums because the face supports are edge-disjoint. Swapping the types preserves the spectrum and therefore every positive-time heat trace and the Hodge index. Nevertheless the same left triangle $012$ has different homology classes and erasure correctability.

For the correctable model, the left gadget has no $H_1$ over $\mathbb F_2$. A closed $Z$ string supported there is an actual left face boundary. An $X$ string supported there and orthogonal to all left face boundaries is a left vertex coboundary. Its potential extends as a constant on the right, agreeing at the shared vertex. Hence both operators are stabilizers. In the other model the triangle is nontrivial by odd edge parity on the left, since right boundaries use disjoint edge coordinates. This preserves all cell counts, all graded heat traces, and every labeled vertex/edge response, while changing the actual support of a logical erasure.

All constructions persist on any common connected weighted graph base attached at vertices with disjoint decoration edges, with unit face and edge masses on the decorations and equal shared graph data on the base. Arbitrarily many common-label gadgets therefore give a direct sum of independent $\mathbb Z/2$ Smith obstructions and independent CSS erasure tests. The statement concerns scalar graph-cable observations and the specified discrete cellular Hodge models.

**Corollary 66.4 (Minimum distinguishing erasure and the limit for triangle fillings).** In the quadrilateral complex, the edge cochain $z=e_{01}+e_{23}$ over $\mathbb F_2$ is a nonzero logical $X$ of weight two. The two-gadget comparison admits a minimum distinguishing erasure of size two, given by these same two edges in the left gadget. In the class of simple graphs with fixed labeled vertex and edge metrics and positive scalar face weights, the full edge Hodge operator determines every triangle filling and its weights. Four vertices are minimal for the polygonal ambiguity of Theorem 66.1.

*Proof.* The edges $01,23$ are absent together from $d_1$ and present together in $d_2,d_3$. The cochain $z$ is therefore closed, and it pairs to one with the triangle $012$. It is a nonzero cohomology class and its parity recovers the homology class of any cycle on the quadrilateral gadget. Every edge has distinct endpoints and occurs in some face in both models. A single edge supports neither a closed nonzero chain nor a closed nonzero cochain. The same statements apply in a wedge. In the swapped model with a tetrahedral left gadget, any closed left chain bounds on the left and any closed left cochain is a left coboundary. Its vertex potential extends as a constant on the right from the shared vertex. Hence erasing the two left edges is correctable in this model. The quadrilateral model has the supported logical $X$, so the erasure fails there. In particular the isolated quadrilateral code has parameters $[[6,1,2]]$.

For the last assertion subtract the known lower stiffness from the full edge Hodge operator and undo the fixed positive edge metric factors. Any two distinct adjacent edges determine at most one triangle. Their upper stiffness entry is its positive coefficient times its known incidence sign when present, and zero when absent. These entries determine every triangle and its weight. A simple graph on at most three vertices permits only triangle boundaries among simple polygonal boundaries. Thus such a graph cannot give this ambiguity. $\square$

**Corollary 66.5 (Extensive index separation with a uniform positive gap).** Let $G$ be a connected unit-conductance graph on $n$ vertices whose vertex Laplacian has first positive eigenvalue at least $\gamma>0$. At each vertex attach a copy of the $K_4$ gadget by identifying one vertex and keeping the other three vertices private. On the same labeled graph form the two complexes using tetrahedral faces at every gadget or quadrilateral faces at every gadget. The full vertex and edge heat matrices agree at every time. The indices differ by $n$, hence by $1/4$ per physical vertex. All degrees have positive spectrum bounded below by $\gamma/(\gamma+4)$ for every $G$ in the family. If the original graph degrees are bounded, the decorated graph degrees are bounded as well.

*Proof.* The boundary identity of Theorem 66.1 holds on each disjoint gadget edge set and sums to give equality of the edge operators. Each gadget contributes one extra tetrahedral face, so the index difference is $n$. To check the spectral gap, separate the two mean-zero satellite coordinates in each gadget. Its three private vertices give eigenvalue $4$ on their mean-zero space. On the remaining coordinates use the base value and the normalized satellite average at each vertex. For an eigenvalue $\lambda$ of the base vertex Laplacian the operator on these two coordinates is

$$
\begin{pmatrix}
\lambda+3&-\sqrt3\\
-\sqrt3&1
\end{pmatrix}.
$$

At $\lambda=0$ its eigenvalues are $0$ and $4$. For $\lambda>0$ their product is $\lambda$ and their sum is $\lambda+4$. The smaller root is at least $\lambda/(\lambda+4)\ge\gamma/(\gamma+4)$. In degree two the positive eigenvalues are $4$ by the orthogonal gadget face blocks. The images of the lower adjoint boundary and the upper boundary in degree one are orthogonal. On them the positive spectra come from degrees zero and two respectively by equality of the nonzero singular values of each boundary and its adjoint. The degree bound is the maximum of three and the base bound plus three. This proves the assertion. $\square$

## 追加锚（本行以下为增补区）

## 67. Sharp deterministic risk for a coalescing fixed spectrum

**Theorem 67.1 (Sharp deterministic minimax constant for the actual fixed-spectrum heat family).** Use the positive unit-mass spectral-ball family of Passive Metric Graph Diffusion §81, which supplies the existing physical family and beta-Gram result. Fix $N\geq1$, $q=2N+2$, $D=q-1=2N+1$, and $R=1/(2q)$. The known poles are $\lambda_j=1+j\epsilon$, $0\leq j\leq D$, with $\epsilon>0$, and the mass vector ranges over

$$
\mathcal B=\{w_*+h:\ \mathbf1\cdot h=0,\ \|h\|_2\leq R\},\qquad w_*=(1/q,\ldots,1/q).
$$

All masses are positive. All masses, poles, supports, and port labels are the actual physical data of §81. Observe the full actual two-port heat matrix at positive finite ages chosen by an arbitrary deterministic Borel causal strategy using at most $N$ reads, with early stopping allowed. Its scalar part is

$$
F_w(t)=e^{-t}\sum_{j=0}^D w_j e^{-j\epsilon t}.
$$

Put $a_j=(1+j\epsilon)^{-1}$, $Q=a\cdot w$, and $K=V/Q$, where $\|V\|_F=1$. As $\epsilon\downarrow0$, the deterministic minimax absolute error for $Q$ is

$$
\mathcal E^{\rm det}_Q(\epsilon)=\frac{R\,N!(N+1)!}{\sqrt{\binom{2D}{D}}}\epsilon^D(1+o(1)).
$$

The minimax squared error is its square. The same leading absolute Frobenius and squared Frobenius constants hold for $K$. A frozen design, with positive coefficients on the normalized physical observations, attains these leading constants. No upper bound on the allowed ages is needed for the lower bound. For private randomized Borel causal strategies, the minimax squared risk, for either $Q$ or $K$, obeys

$$
\frac{R^2[N!(N+1)!]^2}{\binom{2D}{D}(q+1)}\epsilon^{2D}(1+o(1))
\ \leq\ \mathcal R^{\rm ran}(\epsilon)
\ \leq\ \frac{R^2[N!(N+1)!]^2}{\binom{2D}{D}}\epsilon^{2D}(1+o(1)).
$$

These bounds do not identify the randomized leading constant.

**Proof.** First we give the exact deterministic causal reduction at each fixed $\epsilon>0$. For any frozen list of $k\leq N$ ages, set $x_i=e^{-\epsilon t_i}\in(0,1)$ and $v(x)=(1,x,\ldots,x^D)$. Multiplying the scalar physical reading by $e^{t_i}$ gives $v(x_i)\cdot w$, and the known mass gives $v(1)\cdot w=1$. Define

$$
W=\operatorname{span}\{v(1),v(x_1),\ldots,v(x_k)\},\qquad S=W^\perp.
$$

Run a deterministic causal scheme at $w_*$. This fixes its actual ages and stopping time. For every unit $u\in S$, the points $w_*\pm Ru$ belong to $\mathcal B$, and their entire physical transcripts agree with the central transcript. Induction over the readings proves that the choices of ages and the stopping decisions also agree. Choosing $u$ along $P_Sa$, when nonzero, gives two $Q$ values separated by $2R\|P_Sa\|_2$. Any common output therefore has worst-case absolute error at least $R\|P_Sa\|_2$, and worst-case squared error at least its square. If $P_Sa=0$, both bounds are trivial.

Conversely, the known readings for a frozen list determine the affine estimator

$$
\widehat Q=a\cdot w_*+(P_Wa)\cdot(w-w_*).
$$

Its error is $(P_Sa)\cdot(w-w_*)$, of modulus at most $R\|P_Sa\|_2$. Consequently, exactly at fixed $\epsilon$,

$$
\mathcal E^{\rm det}_Q(\epsilon)
=R\inf_{\substack{0\leq k\leq N\\t_1,\ldots,t_k\in(0,\infty)}}\operatorname{dist}(a,W),
\qquad
\mathcal R^{\rm det}_Q(\epsilon)=[\mathcal E^{\rm det}_Q(\epsilon)]^2.
$$

Repeated and omitted readings are included in this identity; attainment of the infimum is not assumed.

For the uniform sharp leading lower bound, pad any list of $k\leq N$ nodes with arbitrary elements of $[0,1]$ to obtain $x_1,\ldots,x_N$. Let $c=c(x_1,\ldots,x_N)$ be the coefficient vector of

$$
p(X)=(X-1)\prod_{i=1}^N(X-x_i)^2.
$$

It lies in $S$, since $p(1)=p(x_i)=0$ at every observed node. Let $C=(C_0,\ldots,C_D)$ be the coefficient vector of $(X-1)^D$ and put

$$
M=\sum_{j=0}^D C_j^2=\binom{2D}{D}.
$$

Each coefficient modulus of $p$ is the corresponding elementary symmetric function of the roots $1,x_1,x_1,\ldots,x_N,x_N$ in $[0,1]$. It is therefore bounded by the corresponding binomial coefficient, and $\|c\|_2\leq\sqrt M$. The moment representation, with $A=1/\epsilon$, gives

$$
a\cdot c=A\int_0^1 x^{A-1}(x-1)\prod_{i=1}^N(x-x_i)^2\,dx.
$$

The integrand has a fixed nonpositive sign. By the beta-Gram minimum of Passive Metric Graph Diffusion §81, the minimum over every monic polynomial of degree $N$ under $Ax^{A-1}(1-x)\,dx$ is $b_N(\epsilon)$, where

$$
b_N(\epsilon)=\frac{A\,N!(N+1)!\,\Gamma(A+N)\Gamma(A+N+1)}{(A+2N+1)\Gamma(A+2N+1)^2}
\sim N!(N+1)!\epsilon^D.
$$

Thus $|a\cdot c|\geq b_N(\epsilon)$ and

$$
\operatorname{dist}(a,W)\geq\frac{|a\cdot c|}{\|c\|_2}\geq\frac{b_N(\epsilon)}{\sqrt M}.
$$

This bound is uniform over all lists, including schedules depending on $\epsilon$ and arbitrarily large positive finite ages.

We next construct a positive design attaining the bound to leading order. Choose real weights $\omega_0,\ldots,\omega_N$, free nodes $y_1,\ldots,y_N>0$, and $y_0=0$. Set

$$
x_i=1-\epsilon y_i,\qquad F_j=\sum_{i=0}^N\omega_i x_i^j.
$$

We seek an exact residual

$$
a_j-F_j=\epsilon^D\alpha C_j,\qquad 0\leq j\leq D.
$$

The normalized binomial differences are

$$
m_k(\epsilon)=\epsilon^{-k}\sum_{j=0}^k(-1)^j\binom{k}{j}a_j
=\frac{k!}{\prod_{j=1}^k(1+j\epsilon)},\qquad 0\leq k\leq D,
$$

with the empty product equal to one. Equivalently, $m_k$ is the $k$th moment of $(1-x)/\epsilon$ for the probability measure $Ax^{A-1}\,dx$. The same transform applied to $F_j$ is $\sum_i\omega_i y_i^k$. Put

$$
b_k=\sum_{j=0}^k(-1)^j\binom{k}{j}C_j.
$$

The required equations become

$$
\sum_{i=0}^N\omega_i y_i^k=m_k(\epsilon)-\alpha\epsilon^{D-k}b_k,
\qquad 0\leq k\leq D.
$$

They extend smoothly through $\epsilon=0$, and $b_D=-M$ because $D$ is odd. At $\epsilon=0$, the first $2N+1$ equations are the Gauss–Radau moment equations through degree $2N$ for $e^{-t}\,dt$ on $(0,\infty)$ with the prescribed node $0$. Let $r_1,\ldots,r_N$ be the positive distinct roots of the monic polynomial $P_N$ orthogonal for $te^{-t}\,dt$. Interpolatory weights at $0,r_1,\ldots,r_N$ integrate every polynomial of degree at most $2N$: division by $tP_N(t)$ leaves a remainder of degree at most $N$, and the quotient has degree at most $N-1$, so the integral of the divided term vanishes by orthogonality. Each weight is positive, since exactness applied to the square of the corresponding Lagrange polynomial expresses that weight as a strictly positive integral.

The monic polynomial has the Rodrigues formula

$$
P_N(t)=(-1)^N t^{-1}e^t\frac{d^N}{dt^N}\bigl(t^{N+1}e^{-t}\bigr).
$$

It has leading coefficient one. Integrating by parts $N$ times against lower powers proves orthogonality; every boundary term vanishes at zero and infinity. Since $P_N-t^N$ has degree less than $N$, the same integrations give

$$
\int_0^\infty tP_N(t)^2e^{-t}\,dt
=\int_0^\infty tP_N(t)t^Ne^{-t}\,dt
=N!\int_0^\infty t^{N+1}e^{-t}\,dt
=N!(N+1)!=:b.
$$

The polynomial $tP_N(t)^2$ is monic of degree $D$ and vanishes at every quadrature node. Exactness in lower degrees therefore shows that the defect of the $D$th moment is exactly $b$. Thus the final equation at $\epsilon=0$ holds with $\alpha=-b/M$.

The Jacobian of the first $2N+1$ moment equations with respect to the $N+1$ weights and $N$ free nodes is invertible at this rule. Indeed, its transpose sends a polynomial of degree at most $2N$ to its value at zero, its values at the positive nodes, and its derivatives there multiplied by the nonzero weights. A polynomial in the kernel has a zero at zero and $N$ double zeros at distinct positive nodes, hence must vanish. The derivatives of these first equations with respect to $\alpha$ vanish at $\epsilon=0$. Writing each equation with all terms on the left, the last equation has $\alpha$ derivative $b_D=-M\ne0$. The full Jacobian is therefore invertible.

The implicit function theorem gives a real smooth solution with positive weights, positive distinct $y_i$ having finite nonzero limits, and $\alpha\to-b/M$. For sufficiently small positive $\epsilon$, every free $x_i=1-\epsilon y_i$ lies in $(0,1)$, and

$$
t_i=-\frac{\log x_i}{\epsilon}\in(0,\infty),\qquad 1\leq i\leq N,
$$

are genuine physical ages. The node $x_0=1$ represents the known mass, not an additional read. The triangular binomial transform is invertible for $\epsilon>0$, so the residual $a-F=\epsilon^D\alpha C$ is exact, not merely asymptotic. The centered estimator

$$
\widehat Q=a\cdot w_*+F\cdot(w-w_*)
=a\cdot w_*+\sum_{i=1}^N\omega_i\bigl(e^{t_i}F_w(t_i)-v(x_i)\cdot w_*\bigr)
$$

has worst-case absolute error at most

$$
R\epsilon^D|\alpha|\sqrt M
=\frac{Rb}{\sqrt M}\epsilon^D(1+o(1)).
$$

All coefficients $\omega_i$ on the normalized physical readings are positive; the coefficients $\omega_i e^{t_i}$ on the original scalar readings are positive as well. Together with the uniform lower bound, this proves the sharp deterministic constants for $Q$.

For the exact leading Kron transfer, all members satisfy

$$
\frac1{1+D\epsilon}\leq Q\leq1.
$$

Clip $\widehat Q$ to this interval, which cannot increase its error, and use $\widehat K=V/\widehat Q$. Inversion has Lipschitz constant at most $(1+D\epsilon)^2$ there. This gives the same leading upper absolute Frobenius constant for $K$. For the indistinguishable pair from the deterministic central transcript, write $Q_\pm=a\cdot(w_*\pm Ru)$. Its exact Frobenius separation is

$$
\|K_+-K_-\|_F=\frac{|Q_+-Q_-|}{Q_+Q_-}\geq|Q_+-Q_-|.
$$

Any common matrix estimate has maximum error at least half this separation. The deterministic lower constant thus transfers without loss. Squaring the matching absolute-error bounds gives the squared Frobenius constants.

Finally, for private randomized Borel strategies, use the fixed-before-seed uniform-ball argument of Passive Metric Graph Diffusion §81 in dimension $d=q-1$. The improved uniform coefficient norm bound above gives the squared lower bound

$$
\frac{R^2 b_N(\epsilon)^2}{M(d+2)}=\frac{R^2 b_N(\epsilon)^2}{M(q+1)}.
$$

This applies to $Q$ and, by the inversion separation on the same physical interval as in §81, to $K$. The deterministic attaining design is an admissible randomized strategy and gives the squared upper bound with leading constant $R^2b^2/M$. The exact effect of randomizing the ages remains open. $\square$

## 追加锚（本行以下为增补区）

## 68. The sharp private-randomized causal constant on the positive spectral ball

This section resolves the randomized-constant question left open in §67. The input family, exact physical readouts and loss normalization are unchanged. Every input is fixed before the private seed. In the lower-bound argument the prior is sampled independently before that seed, and all random coins used by the algorithm are included in a seed sampled before any observation.

**Theorem 68.1 (Full causal randomization does not improve the leading constant).** Fix $N\geq1$, and put

$$
q=2N+2,\qquad D=q-1=2N+1,\qquad n=q+2,\qquad
R=\frac1{2q},\qquad \gamma=1-\frac1{4n}.
$$

For $0<\epsilon\leq1/(4nD)$, use the actual labelled complete-network family of Passive Metric Graph Diffusion §81 and §67, with known poles
$\lambda_j=1+j\epsilon$, $0\leq j\leq D$, and spectral weights

$$
\mathcal B=\{w_*+v:v\in H,\ \|v\|_2\leq R\},\qquad
w_*=\frac1q\mathbf1,\qquad H=\mathbf1^\perp\subset\mathbb R^q.
$$

Every vertex mass is one. The network has no grounds, every conductance is at least $3/(4n)$, and its exact spectral gap is $\gamma$. The spectral weights satisfy $w_j\geq1/(2q)>0$.

A strategy may use an arbitrary private seed, arbitrary Borel causal choices of positive finite ages, repetitions, early stopping and arbitrary Borel terminal estimation, with at most $N$ full two-port heat reads on each run. The seed is independent of the input and sampled before observations. There is no upper bound on the allowed ages. All later algorithmic randomness may be encoded in the initial seed.

Write

$$
a_j=(1+j\epsilon)^{-1},\qquad
Q(w)=a\cdot w,\qquad
K(w)=\frac{V}{Q(w)},\qquad
V=\frac12\begin{pmatrix}1&-1\\-1&1\end{pmatrix},
\qquad \|V\|_F=1.
$$

For $p\in\{1,2\}$, define

$$
\mathfrak M_{Q,p}(\epsilon)
=\inf_{\mathcal A}\sup_{w\in\mathcal B}
 \mathbb E_\xi|\widehat Q_{\mathcal A}(w,\xi)-Q(w)|^p,
$$

and define $\mathfrak M_{K,p}$ by replacing the scalar loss with
$\|\widehat K_{\mathcal A}-K(w)\|_F^p$. The supremum is over fixed physical inputs, and the expectation is over the independent private seed $\xi$.

For each fixed $N$, as $\epsilon\downarrow0$,

$$
\boxed{\quad
\mathfrak M_{Q,p}(\epsilon)
=\mathfrak M_{K,p}(\epsilon)(1+o(1))
=\left(\frac{R\,N!(N+1)!}
 {\sqrt{\binom{4N+2}{2N+1}}}\right)^p
 \epsilon^{p(2N+1)}(1+o(1)).
\quad}
$$

A deterministic fixed-age design with positive coefficients on its normalized physical readings attains the constant, with final clipping permitted. Thus private causal randomization improves neither leading constant.

**Proof.** All constants below may depend on the fixed $N$, and none depends on the strategy, the realized ages or their separation.

### The physical experiment and its exact scalar reduction

For completeness the physical family can be realized directly. In $\mathbb R^n$, let

$$
z=n^{-1/2}\mathbf1,\qquad
e=(1,-1,0,\ldots,0)/\sqrt2.
$$

Let $s$ have its two port entries equal to $\sqrt{q/(2n)}$ and its $q$ hidden entries equal to $-\sqrt{2/(qn)}$. Then $z,s,e$ are orthonormal. Choose a fixed orthonormal frame $E$ for $\{z,s\}^{\perp}$ whose first column is $e$. For $w\in\mathcal B$, put

$$
h_w=(\sqrt{w_j})_{j=0}^D,\qquad
b_w=e_1-h_w,\qquad
U_w=I-\frac{2b_wb_w^{\mathsf T}}{b_w^{\mathsf T}b_w},
$$

and

$$
L_w=\gamma ss^{\mathsf T}
 +EU_w\operatorname{diag}(\lambda_0,\ldots,\lambda_D)
 U_w^{\mathsf T}E^{\mathsf T}.
$$

Here $e_1$ is the first coordinate vector of $\mathbb R^q$. Positivity of all $w_j$ implies $b_w\neq0$, and the Householder formula gives $U_we_1=h_w$. The spectrum of $L_w$ is

$$
\{0,\gamma,\lambda_0,\ldots,\lambda_D\}.
$$

Moreover

$$
\|L_w-(I-zz^{\mathsf T})\|_{\rm op}
\leq\frac1{4n}.
$$

Every off-diagonal entry is consequently at most $-3/(4n)$, and $L_w\mathbf1=0$. Thus $L_w$ is the Laplacian of the asserted labelled complete conductance network with unit vertex masses and no grounds.

Let $J$ insert the two labelled ports, and let $O$ be the two-by-two all-ones matrix. The columns of $E$ other than its first have zero port entries. Spectral calculus therefore gives the full physical heat matrix

$$
\mathcal H_w(t)=J^{\mathsf T}e^{-tL_w}J
=\frac On+\frac q{2n}e^{-\gamma t}O+F_w(t)V,
\qquad
F_w(t)=e^{-t}\sum_{j=0}^D w_je^{-j\epsilon t}.
$$

Since $\langle V,O\rangle_F=0$ and $\|V\|_F=1$, its sole unknown scalar is exactly $F_w(t)=\langle V,\mathcal H_w(t)\rangle_F$. At a chosen positive finite $t$, multiplying this scalar by $e^t$ gives

$$
b(x)\cdot w,\qquad b(x)=(1,x,\ldots,x^D),\qquad
x=e^{-\epsilon t}\in(0,1).
$$

Conversely that scalar and the known age determine the full matrix. The mass reading $b(1)\cdot w=1$ is known without a query.

The normalized balanced current is $e$. Its DC dissipation is
$e^{\mathsf T}L_w^\dagger e=\sum_jw_j/\lambda_j=Q(w)$.
The hidden principal block is positive definite, and its two-port Schur complement is $K(w)=V/Q(w)$. In particular

$$
I_\epsilon:=\left[\frac1{1+D\epsilon},1\right]
$$

contains every physical $Q(w)$. This verifies the actual experiment and the current normalization used in the theorem.

### A uniform polynomial bound, including large ages

Let $C$ be the coefficient vector, in ascending powers, of
$(X-1)^D$, and set

$$
M=\|C\|_2^2=\sum_{j=0}^D\binom Dj^2=\binom{2D}{D}.
$$

For any list of $k\leq N$ actual nodes, append $N-k$ copies of $1$. This padding uses known mass and does not add a physical query. Put

$$
y_i=\frac{1-x_i}{\epsilon},\qquad
Y=\max_{1\leq i\leq N}y_i,\qquad
d=\operatorname{coeff}\left[(X-1)\prod_{i=1}^N(X-x_i)^2\right].
$$

When no read was made all padded $y_i$ are zero. Let

$$
e(x)=P_Hb(x),\qquad
W=\operatorname{span}\{e(x_i):i\text{ is an actual read}\},
\qquad L=H\cap W^\perp,\qquad r=P_La.
$$

The polynomial defining $d$ vanishes at $1$ and at every observed node, so $d\in L$. Its roots all lie in $[0,1]$, and the modulus of each coefficient is an elementary symmetric function of those roots. Consequently

$$
\|d\|_2\leq\sqrt M.                                      \tag{68.1}
$$

Replacing its $2N$ roots $x_i$, counted twice, by $1$ one at a time also gives

$$
\|d-C\|_2\leq C_N\sum_{i=1}^N(1-x_i)
\leq C'_N\epsilon Y.                                    \tag{68.2}
$$

Indeed changing a single root from $x$ to $1$ changes the polynomial by $(1-x)$ times a monic polynomial of degree $D-1$ whose roots are in $[0,1]$. Its coefficient norm is uniformly bounded. This argument requires neither distinct nodes nor a lower bound on their separation.

Introduce the probability measure

$$
\mu_\epsilon(dx)=\epsilon^{-1}x^{\epsilon^{-1}-1}\,dx
\quad\text{on }(0,1),
$$

whose $j$th moment is $a_j$, and the positive monic minimum

$$
b_\epsilon
=\min_{\substack{P\text{ monic}\\\deg P=N}}
 \int_0^1(1-x)P(x)^2\,\mu_\epsilon(dx).
$$

Then

$$
-a\cdot d
=\int_0^1(1-x)\prod_{i=1}^N(x-x_i)^2\,\mu_\epsilon(dx)
\geq b_\epsilon.                                       \tag{68.3}
$$

The sign in this formula will be used below.

Here is the exact normalization of the minimum. With $A=1/\epsilon$, let

$$
\rho(x)=x^{A-1}(1-x),\quad
g_N(x)=x^{A+N-1}(1-x)^{N+1},\quad
\kappa_N=(-1)^N\frac{\Gamma(A+2N+1)}{\Gamma(A+N+1)}.
$$

The polynomial

$$
P_N^{(A)}(x)=\frac{g_N^{(N)}(x)}{\kappa_N\rho(x)}
$$

is monic of degree $N$. Integrating by parts $N$ times proves that it is orthogonal to all lower-degree polynomials for $\rho(x)\,dx$. All boundary terms vanish since the derivatives of $g_N$ of order at most $N-1$ vanish at both endpoints. Orthogonality identifies it as the unique monic minimizer. A further integration by parts gives

$$
\begin{aligned}
b_\epsilon
&=A\int_0^1\rho(x)P_N^{(A)}(x)^2\,dx\\
&=\frac{A(-1)^NN!}{\kappa_N}\int_0^1g_N(x)\,dx\\
&=\frac{A\,N!(N+1)!\Gamma(A+N)\Gamma(A+N+1)}
 {(A+2N+1)\Gamma(A+2N+1)^2}\\
&=\frac{N!(N+1)!\epsilon^D}
 {(1+N\epsilon)(1+(2N+1)\epsilon)
  \prod_{j=N+1}^{2N}(1+j\epsilon)^2}.
\end{aligned}                                         \tag{68.4}
$$

In particular, with $b=N!(N+1)!$,

$$
b_\epsilon=b\epsilon^D(1+o(1)).                         \tag{68.5}
$$


We need an additional uniform bound when some ages are large. Let $\nu_\epsilon$ be the pushforward under $y=(1-x)/\epsilon$ of
$\epsilon^{-1}(1-x)\mu_\epsilon(dx)$. For every integer $m\geq0$,

$$
\int y^m\,\nu_\epsilon(dy)
=\frac{(m+1)!}{\prod_{j=1}^{m+1}(1+j\epsilon)}.           \tag{68.6}
$$

This follows from the beta integral. Thus the moment Gram matrix through degree $N$ converges to that for $y e^{-y}\,dy$, which is positive definite because the integral of a nonzero polynomial square is strictly positive. Its smallest eigenvalue is bounded below for all sufficiently small $\epsilon$.

Write $p_y(y)=\prod_i(y-y_i)$. Changing variables in (68.3) gives

$$
-a\cdot d=\epsilon^D\int p_y(y)^2\,\nu_\epsilon(dy).
$$

The leading two coefficients of $p_y$ are $1$ and
$-\sum_i y_i$. Since all $y_i\geq0$, uniform Gram positivity yields

$$
-a\cdot d\geq c_N\epsilon^D(1+Y^2),
\qquad
\|r\|_2\geq c'_N\epsilon^D(1+Y^2).                     \tag{68.7}
$$

For the second inequality use $d\in L$, $a\cdot d=r\cdot d$, and (68.1). These statements hold for every realized list, including lists chosen causally from prior readouts.

### One physical prior and its auxiliary Gaussian experiment

Fix $p\in\{1,2\}$. The deterministic construction supplied later gives an upper bound $O(\epsilon^{pD})$. It is therefore enough for the lower bound to consider sequences of strategies with

$$
\sup_{w\in\mathcal B}
 \mathbb E_\xi|\widehat Q-Q(w)|^p\leq C_0\epsilon^{pD}. \tag{68.8}
$$

Approximate minimizers satisfy this with a fixed $C_0$. Existence of an optimal strategy is unnecessary.

For all sufficiently small $\epsilon$, set

$$
m_\epsilon=\epsilon^{1/4},\qquad
\sigma=\epsilon^{1/2},\qquad
u=(R-m_\epsilon)\frac C{\sqrt M}.
$$

Let $S$ be a fair sign and let $Z$ be an independent standard isotropic Gaussian on the $D$-dimensional space $H$. Both are independent of the algorithm's private seed. Define

$$
v=Su+\sigma Z,\qquad w=w_*+v,\qquad
E_\epsilon=\{\|Z\|_2\leq\epsilon^{-1/4}\}.
$$

The physical prior is the law conditioned on $E_\epsilon$. On that event

$$
\|v\|_2\leq R-\epsilon^{1/4}
             +\epsilon^{1/2}\epsilon^{-1/4}=R.
$$

It is thus a prior over actual positive physical instances. It is sampled independently before the private seed. Conditioning does not change the fair sign or seed independence.

Temporarily use the unconditioned Gaussian mixture as an auxiliary linear experiment. On vectors outside $\mathcal B$ only the algebraic readings $b(x)\cdot(w_*+v)$ and the affine target $a\cdot(w_*+v)$ are used. No physical network is asserted there. A Borel causal policy is interpreted on all real readout histories. If originally specified only on feasible histories, it can be extended with a fixed legal continuation, preserving its physical behavior. Feasibility of a finite prefix is Borel: the linear constraints in the compact ball are feasible precisely when their minimum-norm centered solution is consistent and has norm at most $R$.

Clip the scalar terminal estimate to $I_\epsilon$. This does not increase physical loss. For every auxiliary draw and every policy,

$$
|\widehat Q-a\cdot(w_*+Su+\sigma Z)|^p
\leq C_N(1+\|Z\|_2)^p.
$$

Finite-dimensional Gaussian tails give, for some fixed $c,C>0$,

$$
\mathbb E[(1+\|Z\|_2)^p\mathbf1_{E_\epsilon^c}]
+\mathbb P(E_\epsilon^c)
\leq C e^{-c\epsilon^{-1/2}}.                           \tag{68.9}
$$

If $B_p$ and $B_p^{\rm tr}$ denote the unconditioned and conditioned Bayes losses of this clipped policy, respectively, then

$$
B_p=\mathbb P(E_\epsilon)B_p^{\rm tr}
       +\mathbb E[\text{loss}\,\mathbf1_{E_\epsilon^c}].
$$

On the physical event the clipped loss is bounded uniformly. Hence

$$
|B_p-B_p^{\rm tr}|
\leq C e^{-c\epsilon^{-1/2}}
=o(\epsilon^L)\quad\text{for every fixed }L.             \tag{68.10}
$$

The estimate is uniform in policies and seeds. In particular (68.8) implies $B_p=O(\epsilon^{pD})$.

### Exact conditioning for adaptive Gaussian reads

Fix the seed for the moment. Center and normalize each observed scalar so it is $e(x)\cdot v$, where $e(x)=P_Hb(x)$. At any reached history, let $W$ be the span of observed rows and $L=H\cap W^\perp$. The readings determine a unique $v_{\rm obs}\in W$ with those row values, the minimum-norm solution of their linear constraints.

For either sign $s$, the exact conditional law is

$$
\mathcal L(v\mid S=s,\text{history},\xi)
=
\mathcal N_H\!\left(v_{\rm obs}+sP_Lu,\ \sigma^2P_L\right).
                                                               \tag{68.11}
$$

This formula remains valid for Borel adaptive policies and at their stopping times.

To verify it, the empty history has $W=\{0\}$, $L=H$ and the asserted initial law. At a conditioned history the next row $e$ is already fixed. Put $g=P_Le$. If $g\neq0$, the new scalar is a linear observation of the Gaussian in (68.11). Conditioning removes the component of variance along $g$, leaving covariance
$\sigma^2P_{L\cap g^\perp}$. If its observed value is $z$, the new minimum-norm solution is

$$
v_{\rm obs,new}
=v_{\rm obs}
+\frac{z-e\cdot v_{\rm obs}}{\|g\|_2^2}g.
$$

The conditional mean is precisely

$$
v_{\rm obs,new}+sP_{L\cap g^\perp}u.
$$

If $g=0$, the observation is already determined and the law is unchanged. This proves (68.11) by induction. The row selection, a stop decision or a censor marker is a function of the conditioned history and seed, and imposes no additional constraint along its affine fiber. Repeated and dependent rows fall under $g=0$. Projections and minimum-norm solutions are Borel functions of the finite row matrix, so these formulas specify measurable conditional kernels.

This is a statement about conditional kernels almost everywhere under each sign law. It does not assume Gaussian conditioning at arbitrary null histories. Nor does it treat adaptive rows as independent of the unknown vector.

At the final original transcript, put $r=P_La$. Formula (68.11) gives

$$
\operatorname{Var}(Q\mid S,\text{transcript},\xi)
=\sigma^2\|r\|_2^2.
$$

The best absolute loss for a one-dimensional Gaussian of standard deviation $\tau$ is $\sqrt{2/\pi}\tau$, attained at its mean, and its best squared loss is $\tau^2$. Even an estimator given the sign therefore has conditional loss at least

$$
k_p\sigma^p\|r\|_2^p,\qquad
k_1=\sqrt{2/\pi},\quad k_2=1.
$$

The actual estimator has no more information. Since its auxiliary Bayes loss is $O(\epsilon^{pD})$,

$$
\mathbb E\|r\|_2^p
\leq C\frac{\epsilon^{pD}}{\sigma^p}.                    \tag{68.12}
$$

All expectations here and below include sign, Gaussian and seed unless another law is specified.

### Large ages have small probability under this same prior

Set

$$
Y_\epsilon=\epsilon^{-3/8}.
$$

For the original policy let $Y_{\max}$ be the largest realized $y$, with value zero for no reads. Apply the pathwise bound (68.7) inside (68.12). It follows that

$$
\begin{aligned}
\mathbb P\{Y_{\max}>Y_\epsilon\}
&\leq\frac{C}{\sigma^p(1+Y_\epsilon^2)^p}\\
&=O(\epsilon^{p/4}).
\end{aligned}                                         \tag{68.13}
$$

This is the unconditioned Gaussian sign mixture that will also be used for sign confusion. It is not a probability estimate imported from another prior. In particular no independence between realized ages and earlier readouts has been assumed.

### Censoring and sign confusion

Define a censored version of the same policy. Just before it would make its first query with $y>Y_\epsilon$, stop and record a censor marker, without observing the proposed read. Ordinary stopping and completion remain distinguishable from censoring. Pad terminal histories with fixed constants to a horizon of $N$ stages. Include the seed and queried ages in the transcript. On uncensored completions the original and censored experiments agree exactly, and by (68.13) the mixture censoring probability is $O(\epsilon^{p/4})$.

Let $\mathsf P_+$ and $\mathsf P_-$ be the censored transcript laws conditional on the two signs. Their seed marginals are identical. Consider a common prefix at which the policy permits another read. Let $W_{\rm prev}$ be its previous row span and

$$
W_{\rm new}=\operatorname{span}(W_{\rm prev},e),\qquad
L_{\rm prev}=H\cap W_{\rm prev}^{\perp},\qquad
g=P_{L_{\rm prev}}e.
$$

There are at most $N$ rows after adding this query and all have $y\leq Y_\epsilon$. Apply (68.2) to their polynomial $d_{\rm new}$, padded with $x=1$. Since $d_{\rm new}\perp W_{\rm new}$,

$$
\|P_{W_{\rm new}}u\|_2
=\frac{R-m_\epsilon}{\sqrt M}\|P_{W_{\rm new}}C\|_2
\leq C_N\epsilon Y_\epsilon.                           \tag{68.14}
$$

Also $g\in W_{\rm new}$, because
$g=e-P_{W_{\rm prev}}e$.

By (68.11), the two predictive laws for the next centered scalar have equal variance $\sigma^2\|g\|_2^2$ and means differing by $2g\cdot u$. For $g\neq0$, their conditional KL divergence is

$$
\frac{2(g\cdot u)^2}{\sigma^2\|g\|_2^2}
\leq C_N\left(\frac{\epsilon Y_\epsilon}{\sigma}\right)^2.
                                                               \tag{68.15}
$$

For $g=0$, both laws are the identical point mass at the known observation. Stops, censor markers and padding are identical deterministic kernels at a common prefix.

Induction shows mutual absolute continuity of all finite-prefix laws, using the equal positive Gaussian variances or the identical point masses at each stage. The conditional KL chain rule thus applies. At every fixed seed, sum (68.15) over at most $N$ reads, then integrate over the identical seed distribution. Pinsker's inequality gives

$$
\begin{aligned}
\operatorname{KL}(\mathsf P_+\|\mathsf P_-)
&\leq C_N\left(\frac{\epsilon Y_\epsilon}{\sigma}\right)^2,\\
\operatorname{TV}(\mathsf P_+,\mathsf P_-)
&\leq C_N\frac{\epsilon Y_\epsilon}{\sigma}
=O(\epsilon^{1/8})=o(1).
\end{aligned}                                         \tag{68.16}
$$

The bound contains no inverse spacing between ages. It remains valid for arbitrarily close nodes, exact branching and repeated queries. The truncated prior has not been used in this Gaussian conditioning or KL argument.

### Sharp residual alignment on common transcripts

Consider an uncensored completed transcript, and use its original final $W,L,r,v_{\rm obs}$ and polynomial $d$. By (68.11) the two conditional target means are

$$
m_s=a\cdot w_*+a\cdot v_{\rm obs}+s h,\qquad
h=\frac{R-m_\epsilon}{\sqrt M}\,r\cdot C.
$$

Since $d\in L$, (68.2) and the sign in (68.3) imply

$$
\begin{aligned}
|h|
&=\frac{R-m_\epsilon}{\sqrt M}|r\cdot C|\\
&\geq\frac{R-m_\epsilon}{\sqrt M}
 \bigl(b_\epsilon-C_N\epsilon Y_\epsilon\|r\|_2\bigr).
\end{aligned}                                         \tag{68.17}
$$

Indeed $r\cdot d=a\cdot d\leq-b_\epsilon$, and the error in replacing $d$ by $C$ is at most $\|r\|_2\|d-C\|_2$. This supplies the required alignment with the fixed prior direction $C$.

Choose the constant $C_N$ in (68.17), and define, on original terminal transcripts,

$$
B_\epsilon
=\frac{C_N\epsilon Y_\epsilon\|r\|_2}{\epsilon^D}.
$$

Equation (68.12) gives

$$
\|B_\epsilon\|_{L^p}
\leq C_N\frac{\epsilon Y_\epsilon}{\sigma}
=O(\epsilon^{1/8}).
$$

Consequently

$$
\mathbb P\{B_\epsilon>\epsilon^{1/16}\}
=O(\epsilon^{p/16}).                                   \tag{68.18}
$$

Let $G_\epsilon$ be the set of censored transcripts that are uncensored completions and satisfy $B_\epsilon\leq\epsilon^{1/16}$. On that set $B_\epsilon$ is a function of the observed rows, so its definition is common to both signs. Original and censored probabilities agree on these completions. If
$\bar{\mathsf P}=(\mathsf P_++\mathsf P_-)/2$, then (68.13) and (68.18) imply

$$
\bar{\mathsf P}(G_\epsilon)=1-o(1).
$$

Moreover (68.17) gives, everywhere on this set,

$$
|h|\geq H_\epsilon
:=\frac{R-m_\epsilon}{\sqrt M}
 \bigl(b_\epsilon-\epsilon^{1/16}\epsilon^D\bigr)
=\frac{R b_\epsilon}{\sqrt M}(1-o(1)).                 \tag{68.19}
$$

The expression in parentheses is positive for all sufficiently small $\epsilon$, by (68.5).

Let $\Lambda$ be the common part of the two censored laws: relative to $\mathsf P_++\mathsf P_-$, its density is the minimum of their two densities. With total variation defined as half the $L^1$ density difference,

$$
\Lambda(G_\epsilon)
\geq\bar{\mathsf P}(G_\epsilon)
      -\operatorname{TV}(\mathsf P_+,\mathsf P_-)
=1-o(1).                                               \tag{68.20}
$$

On uncensored completed histories the original and censored joint laws, including the latent vector, have identical restrictions. Thus (68.11) gives the conditional target means for the original loss on this common set.

The terminal output $z$ is the same function of a seed-inclusive common transcript under either sign. Conditional Jensen gives

$$
\mathbb E[|z-Q|^p\mid S=s,\text{transcript}]
\geq |z-m_s|^p.
$$

For any real $z,m_+,m_-$ and $p=1,2$,

$$
\frac{|z-m_+|^p+|z-m_-|^p}{2}
\geq\left|\frac{m_+-m_-}{2}\right|^p
=|h|^p.                                                \tag{68.21}
$$

This follows from convexity, applying it to $z-m_+$ and $m_--z$. The factor is the $p$th power of the half-separation. For squared loss it is one quarter of the squared full separation.

Restrict the original unconditioned Bayes loss to these completions, dominate each sign law from below by $\Lambda$, and use (68.19)–(68.21). This yields

$$
B_p\geq
 \frac12\int_{G_\epsilon}
       (|z-m_+|^p+|z-m_-|^p)\,d\Lambda
\geq H_\epsilon^p\Lambda(G_\epsilon)
=\left(\frac{R b_\epsilon}{\sqrt M}\right)^p(1-o(1)).
                                                               \tag{68.22}
$$

There is no further factor of two from the sign probabilities or the common part. The tail comparison (68.10) transfers (68.22) to the physical truncated prior. That prior is independent of and sampled before the seed, so its Bayes loss is at most the supremum of the expected losses over fixed physical inputs.

It follows that every sequence satisfying (68.8) has physical worst-input risk at least

$$
\left(\frac{Rb}{\sqrt M}\right)^p\epsilon^{pD}(1-o(1)).
                                                               \tag{68.23}
$$

For complete minimax quantifiers, along any sequence $\epsilon_\ell\downarrow0$ select a strategy within $\epsilon_\ell^{pD+1}$ of the infimum. The forthcoming upper bound gives (68.8), and (68.23) yields the desired liminf. Thus no exact optimizer, fixed age cap or seedwise choice of hard input is required.

### The matching positive fixed design

We reproduce the attaining construction to make the upper constant explicit. Let $P_N(y)$ be the monic polynomial orthogonal to all polynomials of degree less than $N$ for $y e^{-y}\,dy$ on $(0,\infty)$. It has the Rodrigues formula

$$
P_N(y)=(-1)^Ny^{-1}e^y
 \frac{d^N}{dy^N}(y^{N+1}e^{-y}).
$$

It is monic, and integration by parts proves orthogonality, with all boundary terms zero. Since $P_N-y^N$ has degree less than $N$,

$$
\begin{aligned}
\int_0^\infty yP_N(y)^2e^{-y}\,dy
&=\int_0^\infty yP_N(y)y^Ne^{-y}\,dy\\
&=N!\int_0^\infty y^{N+1}e^{-y}\,dy\\
&=N!(N+1)!=b.
\end{aligned}                                         \tag{68.24}
$$

The roots $r_1,\ldots,r_N$ are positive and distinct. Indeed, if fewer than $N$ roots changed sign inside $(0,\infty)$, multiply $P_N$ by the product of those sign-changing factors. The product has one sign throughout that interval and nonzero weighted integral, contradicting orthogonality to the lower-degree multiplier. Thus there are $N$ distinct simple roots in that interval.

Take the nodes $r_0=0,r_1,\ldots,r_N$, their degree-$N$ Lagrange polynomials $\ell_i$, and weights

$$
\omega_i^0=\int_0^\infty\ell_i(y)e^{-y}\,dy.
$$

This quadrature is exact through degree $2N$. To see this, divide any polynomial of degree at most $2N$ by $yP_N(y)$. The quotient has degree at most $N-1$ and its divided term has zero integral by orthogonality. That term also vanishes at the nodes. The remaining polynomial has degree at most $N$, so its integral equals the interpolatory quadrature. Applying this exactness to $\ell_i^2$ shows

$$
\omega_i^0=\int_0^\infty\ell_i(y)^2e^{-y}\,dy>0.
$$

Finally $yP_N(y)^2$ is monic of degree $D$ and vanishes at all nodes. Equation (68.24) and lower-degree exactness imply the exact $D$th-moment defect

$$
D!-\sum_{i=0}^N\omega_i^0r_i^D=b.                      \tag{68.25}
$$


For $\epsilon>0$ seek real weights $\omega_0,\ldots,\omega_N$, free nodes $y_1,\ldots,y_N$, and a scalar $\alpha$, with $y_0=0$, such that, with $x_i=1-\epsilon y_i$,

$$
A_j^{\rm app}=\sum_{i=0}^N\omega_i x_i^j,\qquad
a_j-A_j^{\rm app}=\epsilon^D\alpha C_j
\quad(0\leq j\leq D).                                  \tag{68.26}
$$

The normalized binomial differences are

$$
m_k(\epsilon)=
 \epsilon^{-k}\sum_{j=0}^k(-1)^j\binom kj a_j
=\frac{k!}{\prod_{j=1}^k(1+j\epsilon)},
\qquad 0\leq k\leq D,
$$

where $m_0=1$. Put
$\beta_k=\sum_{j=0}^k(-1)^j\binom kj C_j$.
Then $\beta_D=-M$, because $D$ is odd. Equations (68.26) are equivalent, for positive $\epsilon$, to

$$
\sum_{i=0}^N\omega_i y_i^k
=m_k(\epsilon)-\alpha\epsilon^{D-k}\beta_k,
\qquad 0\leq k\leq D.                                  \tag{68.27}
$$

These equations are smooth through $\epsilon=0$. There their first $2N+1$ equations are solved by $\omega_i=\omega_i^0$ and $y_i=r_i$, and (68.25) solves the last one with
$\alpha=-b/M$.

The Jacobian of the first $2N+1$ equations in the $N+1$ weights and $N$ free nodes is invertible. Its transpose sends a polynomial of degree at most $2N$ to its value at zero, its values at $r_1,\ldots,r_N$, and its derivatives there multiplied by the positive weights. A kernel polynomial has a zero at zero and double zeros at $N$ distinct positive nodes, so it must vanish. The derivatives of these equations in $\alpha$ are zero at $\epsilon=0$, whereas the last equation, written with all terms on the left, has $\alpha$-derivative $\beta_D=-M\neq0$. The full Jacobian is therefore invertible.

The implicit function theorem gives smooth real solutions with positive weights, positive distinct free $y_i$, and

$$
y_i\longrightarrow r_i,\qquad
\alpha_\epsilon\longrightarrow-\frac bM.
$$

For sufficiently small positive $\epsilon$, every $x_i=1-\epsilon y_i$ for $i\geq1$ belongs to $(0,1)$. Hence

$$
t_i=-\frac{\log(1-\epsilon y_i)}{\epsilon}>0
$$

is an actual finite physical age, with $t_i\to r_i$. The node $x_0=1$ uses known mass and is not an extra read. The binomial transform is invertible for each positive $\epsilon$, so the coefficient residual in (68.26) is exact.

Using these $N$ fixed ages, form the centered estimate

$$
\begin{aligned}
\widehat Q
&=a\cdot w_*+A^{\rm app}\cdot(w-w_*)\\
&=a\cdot w_*+\sum_{i=1}^N\omega_i
 \bigl(e^{t_i}F_w(t_i)-b(x_i)\cdot w_*\bigr).
\end{aligned}
$$

All observation coefficients $\omega_i$ are positive. Before final clipping, the coefficients on the original physical scalar heat readings are the positive numbers $\omega_ie^{t_i}$. Since $\|w-w_*\|_2\leq R$, (68.26) gives

$$
|\widehat Q-Q(w)|
\leq R\epsilon^D|\alpha_\epsilon|\sqrt M
=\frac{Rb}{\sqrt M}\epsilon^D(1+o(1)).
$$

Clipping to $I_\epsilon$ preserves this bound. Taking its $p$th power supplies the matching upper bound for each $p=1,2$. Together with (68.23), this proves the asserted scalar constants.

### Exact physical transfer to Kron loss

The transfer uses only physical targets and avoids any reciprocal of an auxiliary Gaussian target. For an arbitrary matrix estimate, project onto $V$ in the Frobenius inner product, clip the resulting scalar to $[1,1+D\epsilon]$, and call it $\widehat\kappa$. Since the true scalar is $\kappa=1/Q$,

$$
|\widehat\kappa-\kappa|
\leq\|\widehat K-K\|_F.
$$

Set $\widehat Q=1/\widehat\kappa$. Inversion is 1-Lipschitz on that interval, giving the pathwise inequality

$$
|\widehat Q-Q|\leq\|\widehat K-K\|_F.
$$

Conversely clip any scalar estimate to $I_\epsilon$ and output $V/\widehat Q$. Inversion has Lipschitz constant $(1+D\epsilon)^2$ on $I_\epsilon$, so

$$
\left\|\frac V{\widehat Q}-\frac VQ\right\|_F
\leq(1+D\epsilon)^2|\widehat Q-Q|.
$$

Both transformations preserve the query policy and seed independence. For each positive $\epsilon$ and each $p=1,2$,

$$
\mathfrak M_{Q,p}(\epsilon)
\leq\mathfrak M_{K,p}(\epsilon)
\leq(1+D\epsilon)^{2p}\mathfrak M_{Q,p}(\epsilon).
$$

This proves the Kron constants and completes the proof. $\square$

The conclusion is an asymptotic expected-risk statement for each fixed $N$ on the specified actual physical family. It includes seeds producing no reads, random stopping and arbitrarily large positive finite ages. The age cutoff used in the proof is a censoring device for the auxiliary experiment, not a restriction on admissible physical strategies. The hard physical prior is fixed independently before the private seed, and the final lower bound is a supremum over fixed inputs of expected private-seed loss.

## 追加锚（本行以下为增补区）


## 69. Sharp critical Gaussian noise for private randomized causal physical heat sensing

This section extends Theorem 68.1 to critical Gaussian measurement noise on the same actual positive spectral-ball family. It uses the physical construction and scalar reduction in §68, “The physical experiment and its exact scalar reduction,” and Theorem 67.1; the null-polynomial bounds (68.1)–(68.5); and the positive Radau construction (68.24)–(68.27). The noiseless affine-fibre conditioning and section-radius identity are those in the proof of Passive Metric Graph Diffusion, Theorem 81.1, used at the end of Theorem 67.1. We give their required frozen-noise extension below. The Gaussian conditioning formula (68.11) concerns a different, noiseless auxiliary experiment and is not used as a posterior formula for the present noisy observations.

The append-only source baseline is `fa74617c5bfbc5cdd157c5f1bc29b0acd8067f1b`, manuscript `docs/develop/theory/ZERO_NET_CONTROL_AND_HEAT_SPECTRAL_INVERSION_CONTINUATION_I.md`. This addition leaves §§67–68 unchanged.

**Theorem 69.1 (The full causal critical-noise squared constant).** Fix $N\geq1$ and retain the physical family of Theorem 68.1, with

$$
D=2N+1,\qquad q=D+1,\qquad R=\frac1{2q},\qquad
H=\mathbf1^\perp,\qquad w_*=q^{-1}\mathbf1,
$$

$$
\mathcal B=\{w_*+h:h\in H,\ \|h\|_2\leq R\},\qquad
a_j=(1+j\epsilon)^{-1},\qquad Q(w)=a\cdot w,\qquad K(w)=V/Q(w).
$$

Here $V=\frac12\left(\begin{smallmatrix}1&-1\\-1&1\end{smallmatrix}\right)$ has Frobenius norm one. At each actual chosen age $t_i\in(0,\infty)$ the observation is

$$
Z_i=F_w(t_i)+\sigma_\epsilon E_i,
\qquad F_w(t)=e^{-t}\sum_{j=0}^D w_je^{-j\epsilon t},
\qquad E_i\overset{\rm iid}{\sim}\mathcal N(0,1).             \tag{69.1}
$$

Each fresh $E_i$ is independent of the input, private seed and earlier noise. In particular the error enters the physical scalar before normalization: $e^{t_i}Z_i=b(e^{-\epsilon t_i})\cdot w+\sigma_\epsilon e^{t_i}E_i$, where $b(x)=(1,x,\ldots,x^D)$.

Allow every jointly Borel private randomized causal policy with at most $N$ reads, arbitrary positive finite ages, repetitions and stopping, and every Borel terminal estimate. The input is fixed before the seed and all measurement noise. Let $\mathfrak R_Q(\epsilon,\sigma_\epsilon)$ be the infimum of the worst-fixed-input expected squared scalar loss over this class, and define $\mathfrak R_K$ using squared Frobenius loss. Suppose

$$
\frac{\sigma_\epsilon}{\epsilon^D}\longrightarrow\kappa\in[0,\infty).
$$

Let $r_1,\ldots,r_N$ and $\omega_0^0,\ldots,\omega_N^0$ be the positive free nodes and weights of the $e^{-t}\,dt$ Gauss–Radau rule with prescribed node $r_0=0$, constructed in (68.24)–(68.25). Put

$$
b=N!(N+1)!,\qquad M=\binom{2D}{D},\qquad
\mathcal V_N=\sum_{i=1}^N(\omega_i^0e^{r_i})^2.
$$

Then

$$
\boxed{\quad
\lim_{\epsilon\downarrow0}\frac{\mathfrak R_Q(\epsilon,\sigma_\epsilon)}{\epsilon^{2D}}
=\lim_{\epsilon\downarrow0}\frac{\mathfrak R_K(\epsilon,\sigma_\epsilon)}{\epsilon^{2D}}
=\frac{R^2b^2}{M}+\kappa^2\mathcal V_N.
\quad}                                                        \tag{69.2}
$$

A deterministic fixed design attains this coefficient. For $N=1$, the exact coefficient is

$$
\frac1{320}+\frac{e^4}{4}\kappa^2.                            \tag{69.3}
$$

The result also holds when the full physical heat matrix is observed with independent isotropic Gaussian matrix errors of covariance $\sigma_\epsilon^2I$ in the Frobenius inner product. Projection onto $V$ gives (69.1); the orthogonal components are independent ancillary Gaussian observations and may be included among the private coins.

**Proof.** Constants may depend on the fixed $N$. We first prove the scalar result.

### 69.1. The positive physical upper design

Use exactly the $\epsilon$-dependent positive weights and free nodes in (68.26)–(68.27), with $x_0=1$, $x_i=1-\epsilon y_i$, $t_i=-\epsilon^{-1}\log x_i$, and

$$
A^{\rm app}=\sum_{i=0}^N\omega_i b(x_i),\qquad
a-A^{\rm app}=\epsilon^D\alpha_\epsilon C,
\qquad C=\operatorname{coeff}[(X-1)^D].
$$

There $\|C\|_2^2=M$, $\alpha_\epsilon\to-b/M$, $t_i\to r_i$, and $\omega_i\to\omega_i^0$. The known mass at zero costs no read. Replace each physical reading in the centered estimator of §68 by $Z_i$:

$$
\widehat Q=a\cdot w_*+
\sum_{i=1}^N\omega_i\bigl(e^{t_i}Z_i-b(x_i)\cdot w_*\bigr).
$$

Its deterministic error is $-\epsilon^D\alpha_\epsilon C\cdot(w-w_*)$, and its noise variance is $\sigma_\epsilon^2\sum_i(\omega_ie^{t_i})^2$. Centering and independence of the noises eliminate the cross term. Thus, before optional clipping,

$$
\sup_{w\in\mathcal B}\mathbb E(\widehat Q-Q)^2
=R^2\epsilon^{2D}\alpha_\epsilon^2M
 +\sigma_\epsilon^2\sum_{i=1}^N(\omega_ie^{t_i})^2.           \tag{69.4}
$$

This proves the upper bound and exhibits why physical noise carries the factor $e^{2r_i}$.

### 69.2. Uniform affine sections after freezing the measurement noise

For the lower bound it suffices to consider any sequence of policies whose worst-input risk is at most $C_0\epsilon^{2D}$. We may clip their terminal scalar estimates to $I_\epsilon=[(1+D\epsilon)^{-1},1]$. Complete each stopped policy to $N$ actual physical calls at a fixed positive age, retaining all replies but leaving its original output unchanged. This is an admissible policy with the same risk. Its seed and all $N$ replies form the data $Y$; its ages are Borel functions of these data. This completion can only supply additional information for the Bayes lower bounds.

Let $U$ be the uniform probability on $\mathcal B$. Freeze the seed $\xi$ and the entire independent vector $E=(E_1,\ldots,E_N)$. The $i$th reply is now an affine-linear read of $w$, with known offset $\sigma_\epsilon E_i$ and row $e^{-t_i}b(e^{-\epsilon t_i})$, chosen from earlier replies. Write

$$
S_Y=\{h\in H:b(e^{-\epsilon t_i})\cdot h=0, 1\leq i\leq N\},
\qquad r_Y=P_{S_Y}a.
$$

The factors $e^{-t_i}$ are strictly positive, so they do not change this kernel. Conditional on $\xi,E,Y$, the uniform input remains uniform on its affine section of the ball. If that section has dimension $m$ and radius $\rho$, then

$$
\operatorname{Var}_U(Q\mid\xi,E,Y)
=\frac{\rho^2}{m+2}\|r_Y\|_2^2.                         \tag{69.5}
$$

Here and below conditional identities are asserted almost everywhere. To verify the extension of the noiseless lemma, start with the uniform ball. At a conditioned history the next affine row and its offset are fixed. Subtracting that offset and conditioning a uniform ball section on a linear coordinate leaves the uniform measure on the next section. A dependent row changes nothing. This is an induction using one-dimensional linear disintegration, valid for Borel actions; the history selects a row but adds no constraint within a fibre. It is precisely the affine-section argument in Passive Metric Graph Diffusion, Theorem 81.1, with fixed offsets inserted. Giving $E$ to an estimator only improves its information. Consequently the expectation of (69.5) is at most $C_0\epsilon^{2D}$.

For a useful radius tail, continue the independent coordinates for analysis to rank exactly $N$. At each of the original stages, if its row is redundant on the section then add one arbitrary unit coordinate in the remaining space; otherwise use its independent component. Previously added coordinates may make a later original row redundant, in which case add another coordinate. Choose auxiliary directions Borel measurably by projecting a fixed ordered basis and taking its first nonzero projection. These are analytical extra observations, not physical calls. After $N$ stages the refined section has radius $\rho_N\leq\rho$ and dimension $D-N$.

At dimension $m$ the coordinate $z$ of a uniform radius-$\rho$ ball has density proportional to $(\rho^2-z^2)^{(m-1)/2}$ on $(-\rho,\rho)$. Its conditional law depends on the history only through $m,\rho$, regardless of the adapted direction. Iterating this density is the same as revealing $N$ fixed orthonormal coordinates of a uniform $D$-ball. Equivalently, integrating its last $D-N$ coordinates gives

$$
\frac{\rho_N^2}{R^2}\sim
\operatorname{Beta}\left(\frac{D-N}{2}+1,\frac N2\right),
                                                               \tag{69.6}
$$

at every fixed seed and noise vector. This strengthens the one-step radius identity used in Theorem 81.1; it is derived from the same conditional uniform-section law, not an independence assertion about the physical ages.

Since $m+2\leq D+2$, (69.5) gives
$\mathbb E_U[\rho_N^2\|r_Y\|_2^2]\leq(D+2)C_0\epsilon^{2D}$.
On $\rho_N\geq R\epsilon^{1/4}$ and $\|r_Y\|_2>\epsilon^{D-1/2}$ the integrand exceeds $R^2\epsilon^{2D-1/2}$. Markov's inequality and the beta lower tail therefore yield

$$
\mathbb P_U\{\|r_Y\|_2>\epsilon^{D-1/2}\}
=O(\epsilon^{1/2})+
 O\left(\epsilon^{((D-N)/2+1)/2}\right)
=O(\epsilon^{1/2}).                                     \tag{69.7}
$$

Probabilities include seed and noise. Call the complementary, data-measurable event $G_\epsilon$.

### 69.3. Small residuals force the actual Radau nodes

This is a deterministic implication for every realized list on $G_\epsilon$, including lists with repeated nodes. Set

$$
x_i=e^{-\epsilon t_i},\qquad y_i=(1-x_i)/\epsilon,
\qquad g_\epsilon(y)=\prod_{i=1}^N(y-y_i).
$$

For $0\leq k<N$ the polynomial

$$
P_k(X)=(1-X)^{k+1}\prod_{i=1}^N(x_i-X)
$$

has degree at most $2N$, coefficient vector in $S_Y$, and uniformly bounded coefficient norm, since its roots lie in $[0,1]$. The moment representation of §67 and (68.3) gives, with $\widetilde\nu_\epsilon$ the pushforward of $\mu_\epsilon(dx)=\epsilon^{-1}x^{\epsilon^{-1}-1}dx$ under $y=(1-x)/\epsilon$,

$$
\left|\int y^{k+1}g_\epsilon(y)\,
             \widetilde\nu_\epsilon(dy)\right|
\leq C_N\epsilon^{N-k-1/2}.                             \tag{69.8}
$$

Indeed $P_k(X)=\epsilon^{N+k+1}y^{k+1}g_\epsilon(y)$ and its moment pairs its coefficient vector with $r_Y$. The moments of $\widetilde\nu_\epsilon$ are

$$
m_j(\epsilon)=\frac{j!}{\prod_{\ell=1}^j(1+\ell\epsilon)}
\longrightarrow j!,                                   \tag{69.9}
$$

as in §67 and (68.27). In the notation of (68.6), $y\widetilde\nu_\epsilon(dy)=\nu_\epsilon(dy)$; these two measures are distinguished here to avoid a shift of one in the moments.

Write $g_\epsilon(y)=y^N+\sum_{\ell=0}^{N-1}\gamma_\ell y^\ell$. Equations (69.8) are a linear system for $\gamma$, with matrix
$[m_{k+\ell+1}(\epsilon)]_{0\leq k,\ell<N}$ and right-hand side tending to $[-(k+N+1)!]_k$. The limiting matrix is the positive definite Gram matrix for $ye^{-y}dy$. Its inverse is uniformly bounded, so the coefficients converge uniformly on $G_\epsilon$ to those of the monic orthogonal polynomial $P_N$ in (68.24). Convergence of the roots of a monic polynomial, and the positive simple roots proved there, give

$$
\{y_1,\ldots,y_N\}\longrightarrow\{r_1,\ldots,r_N\},
\qquad
\{t_1,\ldots,t_N\}\longrightarrow\{r_1,\ldots,r_N\},       \tag{69.10}
$$

as unordered lists, uniformly on this event. The second assertion follows from $t_i=-\epsilon^{-1}\log(1-\epsilon y_i)=y_i+O(\epsilon)$ on bounded lists. Thus the good-event ages lie in a fixed compact subinterval of $(0,\infty)$ and are eventually distinct. No age bound or regularity has been imposed on the policy outside this event.

### 69.4. Two fixed physical endpoint priors and transport on frozen-noise fibres

Take $\epsilon<1$ and put

$$
\ell_\epsilon=1+\log(1/\epsilon),\qquad
h_\epsilon=R/\ell_\epsilon,\qquad
c_\epsilon=(R-h_\epsilon)/\sqrt M.
$$

On $H$, choose the normalized radial density
$f(u)=c_D(1-\|u\|_2^2)_+^2$. Define two input densities, with respect to $D$-dimensional Lebesgue measure on $w_*+H$, by

$$
\pi_\pm(w)=h_\epsilon^{-D}
 f\left(\frac{w-(w_*\pm c_\epsilon C)}{h_\epsilon}\right).
                                                               \tag{69.11}
$$

Both are supported in $\mathcal B$ by the triangle inequality. They are chosen before and independently of seed and noise. Their density ratios to $U$ are $O(\ell_\epsilon^D)$; hence (69.7) implies

$$
\mathbb P_\pm(G_\epsilon^c)
=O(\ell_\epsilon^D\epsilon^{1/2})=o(1).                 \tag{69.12}
$$

The function $f$ is continuously differentiable and globally Lipschitz when extended by zero. Its Fisher information is finite: on the unit ball, $\|\nabla f\|^2/f$ is a constant multiple of $\|u\|^2$. The boundary density and its first derivative vanish.

For the actual completed list set

$$
d_Y=\operatorname{coeff}\left[(X-1)\prod_{i=1}^N(X-x_i)^2\right].
$$

The exact bounds (68.1)–(68.5), valid without separation, give

$$
d_Y\in S_Y,\qquad \|d_Y\|_2\leq\sqrt M,\qquad
-a\cdot d_Y\geq b_\epsilon,
\qquad b_\epsilon/\epsilon^D\to b.                       \tag{69.13}
$$

On $G_\epsilon$, (68.2) and (69.10) additionally give
$\|d_Y-C\|_2\leq C_N\epsilon$.

Fix $\xi,E$ again, and run the affine experiment on the entire affine space $w_*+H$. Policies are Borel functions of real histories; if their initial specification omits null or infeasible histories, choose a fixed legal Borel continuation there. For positive noise every reply vector already has a strictly positive Gaussian likelihood, and such a version has no effect on the model. Define

$$
\Phi_{\xi,E}(w)=w-2c_\epsilon d_{Y(w)}.                  \tag{69.14}
$$

This map preserves the entire transcript at fixed $\xi,E$. At the first read the change is in its kernel. The identical reply fixes the same next action; the change is also in that row's kernel. Induction proves equality of every reply, age and stopping decision. Thus $d_Y$ is unchanged, the inverse is $w\mapsto w+2c_\epsilon d_{Y(w)}$, and both maps are Borel.

Moreover $\Phi_{\xi,E}$ preserves Lebesgue measure. Here is the needed justification for arbitrary Borel branching. Disintegrate ambient Lebesgue measure successively along each newly independent linear coordinate. After conditioning earlier coordinates the next row is fixed, so this is ordinary orthogonal-coordinate Fubini on the remaining affine space. Dependent rows impose no new coordinate; split into the finitely many possible rank patterns. At the end, the transverse measure and any linear rescaling factors depend only on the transcript, while the conditional fibre measure is its intrinsic Lebesgue measure. This construction is justified first on nonnegative functions on bounded sets and then by monotone convergence. The map (69.14) fixes every transverse coordinate and translates the remaining affine fibre by its fixed vector $-2c_\epsilon d_Y$. Translation preserves that fibre measure. Successive disintegration therefore preserves the ambient integral. No derivative of the adaptive action, smooth change of variables, or continuity of the policy is required.

On triples $(\xi,E,w)$ give the plus law the restricted density

$$
\mathbf1_{G_\epsilon(Y(w))}
\min\{\pi_+(w),\pi_-(\Phi_{\xi,E}(w))\},                \tag{69.15}
$$

relative to the product seed/noise law and Lebesgue measure. Pair $w$ with $\Phi_{\xi,E}(w)$. This is a coupling subprobability: its plus marginal is dominated by the full plus input/seed/noise law, and its minus marginal by the full minus law, by measure preservation. Whenever its density is positive both inputs are physical. The ambient extension is only used to define a measure-preserving map.

On $G_\epsilon$ the displacement in the two centered prior coordinates is

$$
\bigl[\Phi(w)-(w_*-c_\epsilon C)\bigr]
-\bigl[w-(w_*+c_\epsilon C)\bigr]
=2c_\epsilon(C-d_Y)=O(\epsilon).
$$

The global Lipschitz constant of either density is $O(h_\epsilon^{-D-1})$. Integrating their pointwise difference over the plus support, of volume $O(h_\epsilon^D)$, bounds the extra lost mass by $O(\epsilon/h_\epsilon)$. This bound holds at every fixed seed/noise on the good part; the discarded bad part is controlled after averaging by (69.12). Consequently the mass $L_\epsilon$ of (69.15) satisfies

$$
L_\epsilon\geq1-o(1)-O(\epsilon/h_\epsilon)=1-o(1).      \tag{69.16}
$$

Both paired inputs have the same observed data. Their common data image is a subprobability $\lambda_\epsilon$, dominated by both full sign data laws $P_+,P_-$. On each pair,

$$
Q(\Phi(w))-Q(w)=-2c_\epsilon a\cdot d_Y
\geq2c_\epsilon b_\epsilon.                             \tag{69.17}
$$

The coupling may use hidden seed/noise values for its construction; the actual endpoint priors (69.11) do not depend on them.

### 69.5. Directional Gaussian score for arbitrary causal actions

Assume now $\kappa>0$, so $\sigma_\epsilon>0$ for all sufficiently small $\epsilon$. The vectors

$$
B_\ell=P_H\bigl(\tbinom j\ell\bigr)_{j=0}^D,
\qquad 1\leq\ell\leq D,
$$

form a basis of $H$. Indeed, a linear combination of the unprojected binomial columns with indices $1,\ldots,D$ can be constant only if it is zero, by evaluating at $j=0$ and using the triangular binomial matrix. Let $g_k\in H$ be its dual basis, $B_\ell\cdot g_k=\delta_{\ell k}$. Use the $N$ deterministic directions $d_k^{\rm par}=\epsilon^{-k}g_k$, $1\leq k\leq N$. The binomial identity for $b(x)$ gives

$$
b(x)\cdot g_k=(x-1)^k.
$$

Newton interpolation on $j=0,\ldots,D$, together with (69.9), expands $P_Ha$ as $\sum_{\ell=1}^D(-\epsilon)^\ell m_\ell(\epsilon)B_\ell$. Hence the target derivative vector and the physical mean derivative row are

$$
u_{\epsilon,k}=a\cdot d_k^{\rm par}
=(-1)^km_k(\epsilon)\longrightarrow(-1)^kk!,
$$

$$
v_\epsilon(t)_k=e^{-t}
 \left(\frac{e^{-\epsilon t}-1}{\epsilon}\right)^k.
                                                               \tag{69.18}
$$

For all $t>0$, $|v_\epsilon(t)_k|\leq e^{-t}t^k$, uniformly bounded independently of $\epsilon$. This bound controls even unbounded ages on bad transcripts.

Under either sign, condition on the seed and write the joint density in $w,z_1,\ldots,z_N$ as the prior times the product of sequential Gaussian likelihoods. At a fixed recorded reply history, each $t_i=t_i(\xi,z_1,\ldots,z_{i-1})$ is fixed when differentiating in $w$. Thus its directional derivative contributes only the derivative of the physical mean. No derivative of a Borel action is taken. The likelihood score in these directions is

$$
S^{\rm lik}=\sum_{i=1}^N
 v_\epsilon(t_i)^{\mathsf T}
 \frac{Z_i-F_w(t_i)}{\sigma_\epsilon^2}.
$$

Each summand has conditional mean zero given $w,\xi$ and the preceding replies. Martingale orthogonality, including orthogonality to the prior score, gives the exact joint score covariance

$$
I_\pm=J_\pm+\sigma_\epsilon^{-2}
 \mathbb E_\pm\sum_{i=1}^N
             v_\epsilon(t_i)^{\mathsf T}v_\epsilon(t_i),
\qquad
\|J_\pm\|\leq C_Nh_\epsilon^{-2}\epsilon^{-2N}.          \tag{69.19}
$$

The bound on $J_\pm$ follows from the finite Fisher information of $f$ and $\|d_k^{\rm par}\|=O(\epsilon^{-N})$. As $D=2N+1$,
$\sigma_\epsilon^2\|J_\pm\|=O(h_\epsilon^{-2}\epsilon^{2D-2N})=o(1)$.
By (69.10), (69.12), and the global bound in (69.18),

$$
\sigma_\epsilon^2 I_\pm\longrightarrow G^{\mathsf T}G,
\qquad G_{ik}=e^{-r_i}(-r_i)^k,\quad1\leq i,k\leq N.     \tag{69.20}
$$

The Gram limit is independent of the order of the actual ages. The matrix $G$ is invertible, since its nodes are distinct and nonzero.

For completeness, apply integration by parts in $w$ to the joint density under either sign. If $T(Y)$ is any bounded estimator given that sign, then

$$
\mathbb E_\pm[(T(Y)-Q)S]=u_\epsilon,
\qquad S=S^{\rm prior}+S^{\rm lik}.
$$

The estimator is constant in $w$ when the reply vector and seed are held fixed; the derivative of $Q$ is $u_\epsilon$. Boundary terms vanish by (69.11). The finite prior information and the uniformly bounded physical mean derivatives justify Fubini and differentiation of the likelihood. Taking $T=\mathbb E_\pm[Q\mid Y]$ is legitimate, since $Q\in I_\epsilon$ and this estimator is bounded. Vector Cauchy–Schwarz yields the directional van Trees inequality

$$
\mathbb E_\pm\operatorname{Var}(Q\mid Y,\pm)
\geq u_\epsilon^{\mathsf T}I_\pm^{-1}u_\epsilon
=\sigma_\epsilon^2(\mathcal V_N+o(1)).                   \tag{69.21}
$$

To identify the last constant, let $u_{0,k}=(-1)^kk!$. The vector $c$ solving $G^{\mathsf T}c=u_0$ has $c_i=\omega_i^0e^{r_i}$, since Radau exactness for $t^k$, $1\leq k\leq N$, states
$\sum_{i=1}^N\omega_i^0(-r_i)^k=(-1)^kk!$. The prescribed zero node contributes nothing to these moments. Therefore $u_0^{\mathsf T}(G^{\mathsf T}G)^{-1}u_0=\|c\|_2^2=\mathcal V_N$.

### 69.6. The same mixture supplies the missing-signal term and the noise term

Give the two fixed priors equal probability, with latent sign $A\in\{+,-\}$. Write $m_\pm(Y)=\mathbb E_\pm[Q\mid Y]$. The law of total conditional variance gives the exact integrated decomposition

$$
\mathbb E\operatorname{Var}(Q\mid Y)
=\frac12\sum_{s\in\{+,-\}}
       \mathbb E_s\operatorname{Var}(Q\mid Y,s)
 +B_\epsilon^{\rm between}.                             \tag{69.22}
$$

The first term is at least $\sigma_\epsilon^2(\mathcal V_N+o(1))$ by (69.21). To control the second term we must use the full-prior means $m_\pm$, not means conditioned on the coupling.

Let $\alpha_\pm$ be the input/seed/noise marginals of the coupling (69.15), and let $\mathbb P_\pm$ denote the corresponding full joint laws. Both discarded nonnegative measures $\mathbb P_\pm-\alpha_\pm$ have mass $1-L_\epsilon=o(1)$. Conditional mean-square optimality and the actual policy's risk bound give

$$
\mathbb E_\pm(Q-m_\pm(Y))^2\leq C_0\epsilon^{2D},
\qquad \mathbb E_\pm(Q-m_\pm(Y))=0.
$$

Consequently Cauchy–Schwarz on the discarded measures gives

$$
\left|\int(Q-m_\pm(Y))\,d\alpha_\pm\right|
=\left|\int(Q-m_\pm(Y))\,d(\mathbb P_\pm-\alpha_\pm)\right|
\leq \sqrt{C_0}\epsilon^D\sqrt{1-L_\epsilon}
=o(\epsilon^D).                                         \tag{69.23}
$$

Integrate (69.17) over the coupling, subtract these two residual integrals, and use its common data image. We obtain

$$
\int(m_--m_+)\,d\lambda_\epsilon
\geq2c_\epsilon b_\epsilon L_\epsilon-o(\epsilon^D).
                                                               \tag{69.24}
$$

This estimate retains an error negligible on the target scale, even though the prior radii decrease only logarithmically.

For the exact between-sign expression, take $\mu=P_++P_-$, and write $p_\pm=dP_\pm/d\mu$ and $l=d\lambda_\epsilon/d\mu$. Then $p_++p_-=1$ almost everywhere and $p_\pm\geq l$. Bayes' formula gives

$$
B_\epsilon^{\rm between}
=\int\frac{p_+p_-}{2(p_++p_-)}(m_--m_+)^2\,d\mu.
                                                               \tag{69.25}
$$

For nonnegative $p_+,p_-\geq l$, their harmonic product satisfies $p_+p_-/(p_++p_-)\geq l/2$. Thus (69.25), Cauchy–Schwarz under $\lambda_\epsilon$, and (69.24) imply

$$
\begin{aligned}
B_\epsilon^{\rm between}
&\geq\frac14\int(m_--m_+)^2\,d\lambda_\epsilon\\
&\geq\frac{1}{4L_\epsilon}
       \left(\int(m_--m_+)\,d\lambda_\epsilon\right)^2\\
&\geq\left(\frac{R^2b^2}{M}-o(1)\right)\epsilon^{2D}.
\end{aligned}                                                 \tag{69.26}
$$

For the last step the lower bound in (69.24) is positive for small $\epsilon$, $c_\epsilon\to R/\sqrt M$, and $b_\epsilon/\epsilon^D\to b$. Both lower terms belong to the single mixture Bayes risk in (69.22). Adding (69.21) and (69.26), rather than adding separate minimax lower bounds, proves

$$
\sup_{w\in\mathcal B}\mathbb E(\widehat Q-Q(w))^2
\geq\left(\frac{R^2b^2}{M}
        +\kappa^2\mathcal V_N-o(1)\right)\epsilon^{2D}.   \tag{69.27}
$$

All priors used in this bound are fixed independently before seed and noise. For minimax quantifiers, along any sequence $\epsilon\downarrow0$ choose policies within $\epsilon^{2D+1}$ of the infimum. The upper bound (69.4) makes their normalized risks bounded, so the entire preceding argument applies. No optimizer or seedwise selection of a hard input is assumed. This proves (69.2) for $\kappa>0$.

### 69.7. Zero critical noise, Kron transfer, and the one-read coefficient

If $\kappa=0$, simulate any noisy policy by a noiseless policy that privately generates its independent Gaussian innovations and adds them to each actual physical scalar before applying the original decision rule. The seed may contain those innovations from the start. Its fixed-input loss distribution is exactly that of the noisy policy. Hence its minimax risk cannot be below the noiseless risk of Theorem 68.1 with $p=2$. The resulting liminf is $R^2b^2/M$. Equation (69.4), with $\sigma_\epsilon=o(\epsilon^D)$, supplies the matching limsup. This also covers sequences having exactly zero measurement variance.

The transfer at the end of §68 applies pathwise to the present observations. Project any matrix estimate onto the Frobenius-unit $V$ line, clip its scalar to $[1,1+D\epsilon]$, and invert. Since inversion is 1-Lipschitz there, the resulting scalar estimate satisfies

$$
|\widehat Q-Q|\leq\|\widehat K-K\|_F.
$$

Conversely clip a scalar estimate to $I_\epsilon$ and output $V/\widehat Q$. Inversion on $I_\epsilon$ has Lipschitz constant $(1+D\epsilon)^2$, so

$$
\mathfrak R_Q(\epsilon,\sigma_\epsilon)
\leq\mathfrak R_K(\epsilon,\sigma_\epsilon)
\leq(1+D\epsilon)^4\mathfrak R_Q(\epsilon,\sigma_\epsilon).
                                                               \tag{69.28}
$$

These transformations preserve the observation policy and its seed independence, proving the Kron limit for every $\kappa\geq0$.

Finally, for $N=1$ one has $D=3$, $q=4$, $R=1/8$, $b=2$, $M=20$, $P_1(t)=t-2$, $r_1=2$, and $\omega_0^0=\omega_1^0=1/2$. Thus $R^2b^2/M=1/320$ and $\mathcal V_1=(e^2/2)^2=e^4/4$, proving (69.3). $\square$

The additional deduction here is the critical-noise coefficient for the full Borel private causal class on the existing physical family. The Radau design and noiseless sharp coefficient are inherited from §§67–68; the affine-section argument is inherited from Passive Metric Graph Diffusion, Theorem 81.1. The fixed smooth endpoint priors, frozen-noise shared subprobability, directional score, and within/between variance argument together supply the noisy extension. The statement is a squared expected-risk asymptotic for fixed $N$ and finite $\kappa$; no absolute-loss noisy coefficient or uniform-in-$N$ limit is asserted.

## 追加锚（本行以下为增补区）


## 70. Several shifted resolvents from the same physical heat readings

This section estimates several balanced resolvent values from one common list of physical heat readings. The positive spectral-ball family and its physical scalar reduction are those of [Passive Metric Graph Diffusion, Theorem 81.1](PASSIVE_METRIC_GRAPH_DIFFUSION.md) and §§67–69 above. The source baseline is `31a862a84bd7e1ac951d480007b601ce1fc9e89c`, manuscript `docs/develop/theory/ZERO_NET_CONTROL_AND_HEAT_SPECTRAL_INVERSION_CONTINUATION_I.md`. The result below is an ordinary mathematical proof, developed from the supplied research text `proof.txt`; it asserts a matched order for fixed budgets and shifts, without asserting a new sharp constant.

**Theorem 70.1 (Joint shifted-resolvent squared risk under physical Gaussian noise).** Fix integers $N\geq1$ and $L\geq1$, and distinct fixed numbers $\alpha_1,\ldots,\alpha_L\geq1$. Set

$$
D=2N+1,\qquad q=D+1,\qquad n=q+2,\qquad
R=\frac1{2q},\qquad \gamma=1-\frac1{4n},
$$

$$
H=\mathbf1^\perp\subset\mathbb R^q,\qquad
w_*=q^{-1}\mathbf1,\qquad
\mathcal B=\{w_*+h:h\in H,\ \|h\|_2\leq R\}.
$$

Use the actual labelled positive complete-network family constructed below, with unit vertex masses, no grounds, fixed ports, and known poles $\lambda_j=1+j\epsilon$, $0\leq j\leq D$. Its conductances are at least $3/(4n)$ and its exact gap is $\gamma$ for $0<\epsilon\leq1/(4nD)$. Each reading is

$$
Z_i=F_w(t_i)+\sigma E_i,\qquad
F_w(t)=e^{-t}\sum_{j=0}^D w_je^{-j\epsilon t},\qquad
E_i\overset{\mathrm{iid}}\sim\mathcal N(0,1).                 \tag{70.1}
$$

Noise is added to the raw physical scalar, before multiplication by $e^{t_i}$. The seed, input and fresh measurement errors are independent. Allow all jointly Borel private causal policies with at most $N$ positive finite ages, including arbitrary large ages, repetitions, stopping, and Borel terminal estimates. The physical input is fixed before the seed and noise. For

$$
a_\ell(j)=\frac1{\alpha_\ell+j\epsilon},\qquad
Q_\ell(w)=a_\ell\cdot w,\qquad
\mathbf Q(w)=(Q_1(w),\ldots,Q_L(w)),
$$

let

$$
\mathfrak R_{N,L}(\epsilon,\sigma)
=\inf_{\mathcal A}\sup_{w\in\mathcal B}
 \mathbb E\|\widehat{\mathbf Q}_{\mathcal A}-\mathbf Q(w)\|_2^2.
$$

Put $m=\lfloor N/L\rfloor$ and $d=N+1+m$. There are constants $c,C,\epsilon_0>0$, depending only on $N,L$ and the fixed shifts, such that, simultaneously for $0<\epsilon<\epsilon_0$ and every $\sigma\geq0$,

$$
\boxed{\quad
c\bigl(\epsilon^{2d}+\min\{\sigma^2,\epsilon^2\}\bigr)
\leq\mathfrak R_{N,L}(\epsilon,\sigma)
\leq C\bigl(\epsilon^{2d}+\min\{\sigma^2,\epsilon^2\}\bigr).
\quad}                                                        \tag{70.2}
$$

The same order holds for the joint vector $(1/Q_\ell)_\ell$ under squared Euclidean loss, and for $(V/Q_\ell)_\ell$ under the sum of squared Frobenius losses, where

$$
V=\frac12\begin{pmatrix}1&-1\\-1&1\end{pmatrix},\qquad \|V\|_F=1.
$$

It also holds if each full physical heat matrix has fresh isotropic Gaussian error of covariance $\sigma^2 I$ in its Frobenius space. A deterministic fixed-age design attains the order when $\sigma\leq\epsilon$; the known center suffices when $\sigma>\epsilon$.

For $L=1$, $d=2N+1$, in agreement with the single-target order. For every $L\geq2$, $d<2N+1$: estimating the targets jointly from the same budget has a worse noiseless coalescence exponent than estimating any one target alone. When $L>N$, $m=0$ and $d=N+1$.

**Proof.** All constants below may depend on the fixed parameters but not on the policy, realized ages, $\epsilon$ or $\sigma$.

### 70.1. The actual positive graph and its several resolvents

Here is the physical realization, included to fix all normalizations. In $\mathbb R^n$ let

$$
z=n^{-1/2}\mathbf1,\qquad e=(1,-1,0,\ldots,0)/\sqrt2.
$$

Let $s$ have its two port entries equal to $\sqrt{q/(2n)}$ and its $q$ hidden entries equal to $-\sqrt{2/(qn)}$. The vectors $z,s,e$ are orthonormal. Fix an orthonormal frame $E$ of $\{z,s\}^\perp$ with first column $e$. For $w\in\mathcal B$ put

$$
h_w=(\sqrt{w_j})_{j=0}^D,\qquad b_w=e_1-h_w,\qquad
U_w=I-\frac{2b_wb_w^{\mathsf T}}{b_w^{\mathsf T}b_w},
$$

$$
L_w=\gamma ss^{\mathsf T}
 +EU_w\operatorname{diag}(1,1+\epsilon,\ldots,1+D\epsilon)
       U_w^{\mathsf T}E^{\mathsf T}.                         \tag{70.3}
$$

Since $w_j\geq1/(2q)>0$ and $\sum_jw_j=1$, $b_w\neq0$ and $U_we_1=h_w$. The spectrum is $\{0,\gamma,1,1+\epsilon,\ldots,1+D\epsilon\}$, and

$$
L_w\mathbf1=0,\qquad
\|L_w-(I-zz^{\mathsf T})\|_{\mathrm{op}}\leq\frac1{4n}.
$$

Thus every off-diagonal entry is at most $-3/(4n)$: assigning conductance $-(L_w)_{ab}$ to each edge gives a strictly positive complete graph with the stated masses and gap. The labelled topology, ports and spectral poles are fixed for each $\epsilon$; $w$ parametrizes the unknown conductances.

Let $J$ insert the two ports and let $O$ be the two-by-two all-ones matrix. Every column of $E$ other than its first has zero port entries, since it is orthogonal to $z,s,e$. Spectral calculus gives

$$
\mathcal H_w(t)=J^{\mathsf T}e^{-tL_w}J
=\frac On+\frac q{2n}e^{-\gamma t}O+F_w(t)V.                \tag{70.4}
$$

The $O$ terms are known, $\langle O,V\rangle_F=0$, and $\|V\|_F=1$. Projection onto $V$ is exactly (70.1). Under isotropic matrix noise the orthogonal coordinates, after subtracting their known means, are independent ancillary Gaussians. They can be generated from private coins as needed, so using them in future causal actions is included in the scalar policy class. Conversely a matrix policy can ignore them.

For $\alpha_\ell>1$ the balanced element of the resolvent of this same graph is

$$
e^{\mathsf T}(L_w+(\alpha_\ell-1)I)^{-1}e
=\sum_{j=0}^D\frac{w_j}{\alpha_\ell+j\epsilon}=Q_\ell(w).
                                                               \tag{70.5}
$$

At $\alpha_\ell=1$ the corresponding expression is $e^{\mathsf T}L_w^\dagger e$. Equivalently, for all shifts,

$$
Q_\ell(w)=\int_0^\infty e^{-(\alpha_\ell-1)t}F_w(t)\,dt.
$$

In particular these are several targets of one physical network, measured through one common heat experiment. For positive shifts $V/Q_\ell$ is the inverse on the balanced port line; only at zero shift do we identify it with the ungrounded two-port Kron matrix of §§68–69.

### 70.2. The classical multiple Laguerre fact, with proof

For a multi-index $\mathbf n=(n_1,\ldots,n_L)$ of nonnegative integers with total $K\geq1$, consider

$$
\mathcal F_{\mathbf n}
=\{y^k e^{-\alpha_\ell y}:0\leq k<n_\ell,\ 1\leq\ell\leq L\}.
$$

These $K$ functions are linearly independent, and any nonzero real linear combination has at most $K-1$ zeros on $(0,\infty)$, counting multiplicity. Independence follows by arranging the distinct exponents in increasing order, dividing a putative identity by its slowest exponential, and letting $y\to\infty$: its polynomial coefficient tends to zero and hence is identically zero. Repeat for the remaining groups.

For the zero count induct on $K$. Divide a nonzero combination by one active positive exponential $e^{-\alpha_r y}$ and differentiate. The polynomial in that group loses one degree, and every other group retains its degree bound, since differentiating $p(y)e^{-(\alpha_\ell-\alpha_r)y}$ gives a polynomial of the same degree when $\ell\neq r$. After multiplying back by $e^{-\alpha_r y}$, the derivative belongs to a family of total size $K-1$. If it vanishes identically, the divided function is a nonzero constant and has no zeros. Otherwise induction and Rolle's theorem with multiplicities give at most $K-1$ zeros for the original function. This applies to any finite selection of zeros, and so excludes an infinite set as well.

There is consequently a unique monic degree-$K$ polynomial $g$ satisfying

$$
\int_0^\infty y^{k+1}g(y)e^{-\alpha_\ell y}\,dy=0,
\qquad 0\leq k<n_\ell.                                   \tag{70.6}
$$

Here are both the nonsingularity and root arguments. Suppose a nonzero real polynomial $p$ of degree less than $K$ satisfied all these equations in place of $g$. Let $r<K$ be the number of its sign-change points in $(0,\infty)$. Choose a componentwise smaller multi-index of total $r+1$. Its exponential-polynomial space has dimension $r+1$, so it contains a nonzero function $f$ vanishing at the $r$ points. The zero count forces these to be all its zeros, each simple. Choose its overall sign so that $p f$ is nonnegative and positive on an interval. The imposed moments give $\int_0^\infty y p(y)f(y)\,dy=0$, whereas the sign gives a strictly positive integral. This contradiction proves that the square coefficient matrix for (70.6) is invertible. Apply the same argument to its monic solution if it has fewer than $K$ sign changes. It must have $K$ such changes, hence exactly $K$ simple roots, all positive. The argument also proves that no nonzero polynomial of degree less than $K$ can satisfy the system of total size $K$; in particular a degree-$N$ polynomial cannot satisfy a system of total size $N+1$.

The monic polynomial in (70.6) is the **classical type-II multiple Laguerre polynomial of the second kind**, with weights $y^{\beta}e^{-\alpha_\ell y}$ and common parameter $\beta=1$. This family and terminology are classical; see W. Van Assche and E. Coussement, “Some classical multiple orthogonal polynomials,” *Journal of Computational and Applied Mathematics* **127** (2001), 317–347. The zero and nonsingularity facts needed here have been proved above. The application below is the balanced multi-index construction for this joint physical inference problem.

### 70.3. Exact moments and a positive-root balanced design

Write $v(x)=(1,x,\ldots,x^D)$. The known mass is $v(1)\cdot w=1$, and the normalized physical reading at age $t$ has row $v(x)$, $x=e^{-\epsilon t}$. For every $\ell$,

$$
a_\ell(j)=\frac1\epsilon\int_0^1 x^{\alpha_\ell/\epsilon-1}x^j\,dx.
$$

Let $\nu_{\ell,\epsilon}$ be the pushforward of $\epsilon^{-1}x^{\alpha_\ell/\epsilon-1}dx$ under $y=(1-x)/\epsilon$. Its density and all nonnegative integer moments are exactly

$$
\nu_{\ell,\epsilon}(dy)
=(1-\epsilon y)^{\alpha_\ell/\epsilon-1}
 \mathbf1_{(0,1/\epsilon)}(y)\,dy,
$$

$$
M_{\ell,k}(\epsilon)
=\int y^k\,d\nu_{\ell,\epsilon}
=\epsilon^{-k-1}B(\alpha_\ell/\epsilon,k+1)
=\frac{k!}{\prod_{j=0}^k(\alpha_\ell+j\epsilon)}
\longrightarrow\frac{k!}{\alpha_\ell^{k+1}}.                \tag{70.7}
$$

The beta integral gives the equality, including $M_{\ell,0}=1/\alpha_\ell$. The limiting moments are those of $e^{-\alpha_\ell y}dy$.

Choose a balanced multi-index with $n_\ell\in\{m,m+1\}$ and $\sum_\ell n_\ell=N$. Define the monic degree-$N$ polynomial $g_\epsilon$ by the exact equations

$$
\int y^{k+1}g_\epsilon(y)\,d\nu_{\ell,\epsilon}(y)=0,
\qquad 0\leq k<n_\ell.                                   \tag{70.8}
$$

Its coefficient matrix tends, by (70.7), to the invertible matrix in (70.6). For small $\epsilon$ it is invertible, and $g_\epsilon$ converges coefficientwise to that classical multiple Laguerre polynomial. Its $N$ roots $y_i(\epsilon)$ are distinct, real and positive for small $\epsilon$. Indeed put disjoint positive intervals around the simple limiting roots, with opposite signs at each pair of endpoints. Coefficient convergence and the intermediate value theorem put a real root in each interval, accounting for all $N$ roots and proving their convergence and simplicity. Thus

$$
x_i=1-\epsilon y_i\in(0,1),\qquad
t_i=-\epsilon^{-1}\log(1-\epsilon y_i)>0,
\qquad t_i\longrightarrow r_i>0.                         \tag{70.9}
$$

These are actual finite positive physical ages.

Let $S$ be the orthogonal complement in $\mathbb R^q$ of $v(1),v(x_1),\ldots,v(x_N)$. A basis of $S$ is given by the coefficient vectors $p_k$ of

$$
P_k(X)=(1-X)^{k+1}\prod_{i=1}^N(x_i-X),
\qquad 0\leq k<D-N.                                     \tag{70.10}
$$

Every annihilating polynomial has the $N+1$ distinct roots $1,x_1,\ldots,x_N$, hence is divisible by their product; the powers of $1-X$ span the quotient space. Also $P_k$ tends to $(1-X)^{N+k+1}$. These limiting coefficient vectors are independent, so the basis Gram matrix and its inverse remain bounded. Substitution in the moment representation gives the exact identity

$$
a_\ell\cdot p_k
=\epsilon^{N+k+1}
 \int y^{k+1}g_\epsilon(y)\,d\nu_{\ell,\epsilon}(y).        \tag{70.11}
$$

This is zero for $k<n_\ell$. All other integrals here are bounded by (70.7) and boundedness of the coefficients of $g_\epsilon$. If $r_\ell=P_Sa_\ell$, the Gram formula
$\|r_\ell\|_2^2=b_\ell^{\mathsf T}\operatorname{Gram}(p_k)^{-1}b_\ell$, with $(b_\ell)_k=a_\ell\cdot p_k$, proves

$$
\|r_\ell\|_2=O(\epsilon^{N+1+n_\ell})=O(\epsilon^d).
                                                               \tag{70.12}
$$

### 70.4. Bounded coefficients for raw physical readings

The projection onto the observed row space has a unique representation

$$
a_\ell=c_{\ell0}\mathbf1+
 \sum_{i=1}^N c_{\ell i}e^{-t_i}v(x_i)+r_\ell.
                                                               \tag{70.13}
$$

The coefficients of the raw physical readings, $c_{\ell i}$, are uniformly bounded. To verify this without assuming stability of the coalescing rows, let

$$
\Delta^k f(0)=\sum_{j=0}^k(-1)^{k-j}\binom kj f(j).
$$

For $1\leq k\leq N$, $\Delta^k\mathbf1=0$,
$\Delta^k v(x)(0)=(x-1)^k$, and the exact moment representation gives
$\Delta^k a_\ell(0)=(-\epsilon)^kM_{\ell,k}(\epsilon)$.
Apply this functional to (70.13) and divide by $(-\epsilon)^k$. Then

$$
M_{\ell,k}(\epsilon)
=\sum_{i=1}^N c_{\ell i}e^{-t_i}y_i^k
 +O(\epsilon^{d-k}),\qquad 1\leq k\leq N.                 \tag{70.14}
$$

The residual estimate follows from (70.12) and the fixed norm of each difference functional. The matrix $(y_i^k)_{1\leq k,i\leq N}$ tends to an invertible matrix: its determinant is a nonzero Vandermonde determinant times $\prod_i r_i$. Since $d>N$, the right-hand error is bounded and tends to zero, the exact moments are bounded, and $e^{t_i}$ stays bounded by (70.9). This proves the coefficient claim.

Use the centered affine estimator

$$
\widehat Q_\ell
=a_\ell\cdot w_*+
 \sum_{i=1}^N c_{\ell i}\bigl(Z_i-F_{w_*}(t_i)\bigr).
$$

For $w=w_*+h$ its bias is $-r_\ell\cdot h$, of magnitude at most $R\|r_\ell\|_2$. Its noise variance is exactly $\sigma^2\sum_i c_{\ell i}^2$. Therefore

$$
\sup_{w\in\mathcal B}\mathbb E\|\widehat{\mathbf Q}-\mathbf Q(w)\|_2^2
=O(\epsilon^{2d}+\sigma^2).                               \tag{70.15}
$$

Errors across targets may be correlated, but squared Euclidean loss sums their individual second moments. In particular the noise here is physical: rewriting the estimator in normalized readings would give coefficients $c_{\ell i}e^{-t_i}$ and variances $\sigma^2e^{2t_i}$, yielding exactly the same expression.

Alternatively $\|P_Ha_\ell\|_2=O(\epsilon)$, as follows by subtracting the constant vector $\alpha_\ell^{-1}\mathbf1$. The constant estimate $\mathbf Q(w_*)$ has worst-case risk $O(\epsilon^2)$. Use (70.15) for $\sigma\leq\epsilon$ and this constant estimate otherwise. This proves the upper bound in (70.2).

### 70.5. A uniform joint residual bound for every age list

Now take any list of at most $N$ actual ages. Pad it to $N$ nodes with $x=1$, using known mass without making another physical call. All actual nodes lie in $(0,1)$, repetitions are permitted, and padded nodes lie at $1$. Define $S$ by the actual observation rows and mass row, and put

$$
g_\epsilon(y)=\prod_{i=1}^N\left(y-\frac{1-x_i}{\epsilon}\right).
$$

Use the polynomials (70.10) for $0\leq k\leq m$. Their degrees satisfy $N+1+k\leq d\leq D$. Their coefficient vectors lie in $S$, even with repetitions or padding, and their norms are uniformly bounded: all their root factors have roots in $[0,1]$, so their coefficient $\ell^1$ norms are at most $2^{N+k+1}$. Identity (70.11) holds unchanged.

We claim that for every such list, uniformly for small $\epsilon$,

$$
\max_{1\leq\ell\leq L}\|P_Sa_\ell\|_2\geq c\epsilon^d.
                                                               \tag{70.16}
$$

If this failed, choose a sequence $\epsilon\downarrow0$ and lists for which every residual is $o(\epsilon^d)$. Pair with the bounded coefficient vectors above and divide (70.11) by $\epsilon^{N+k+1}$. For every $\ell$ and $0\leq k\leq m$ this gives

$$
\int y^{k+1}g_\epsilon(y)\,d\nu_{\ell,\epsilon}(y)
=o(\epsilon^{m-k})=o(1).                                 \tag{70.17}
$$

Select the $N$ equations indexed by the balanced multi-index of (70.8). Writing $g_\epsilon=y^N+\sum_{j<N}\eta_jy^j$, their coefficient matrix has the same invertible limit as before. Thus these equations force the coefficients $\eta_j$ to converge to those of the monic balanced limiting polynomial. This conclusion does not assume bounded ages or bounded $y_i$.

There is an index $\ell_0$ with $n_{\ell_0}=m$, since $N<L(m+1)$. Equation (70.17) for that index at $k=m$ forces one additional limiting moment to vanish. Together with the balanced equations it is a system of total size $N+1$ for a degree-$N$ polynomial. Section 70.2 rules this out. This contradiction proves (70.16), including arbitrarily late times, repetitions, padding and stopping.

### 70.6. A fixed-before-seed prior for the full Borel causal lower bound

First take noiseless readings. Draw $w$ uniformly on $\mathcal B$, independently before the private seed. Freeze that seed. Given a transcript, the conditional law of $w$ is uniform on its affine section of the ball. To prove the assertion, start with the uniform ball; at each conditioned history the next Borel action is fixed. Conditioning its linear read leaves the uniform measure on the resulting affine section by ordinary linear disintegration. A dependent row changes nothing. Induction proves the assertion for all stages, including Borel branching and stopping: within a fibre earlier replies, chosen ages and stopping decisions are identical. All conditional claims are almost everywhere.

If the final section has radius $\rho$, dimension $h$ and direction space $S$, then $D-N\leq h\leq D$ and its covariance is $\rho^2P_S/(h+2)$. Hence

$$
\operatorname{tr}\operatorname{Cov}(\mathbf Q\mid\text{seed, transcript})
=\frac{\rho^2}{h+2}\sum_{\ell=1}^L\|P_Sa_\ell\|_2^2.
                                                               \tag{70.18}
$$

The expected section-radius factor is exactly

$$
\mathbb E\frac{\rho^2}{h+2}=\frac{R^2}{D+2}.               \tag{70.19}
$$

Indeed a uniform radius-$\rho$ ball of dimension $h$ has coordinate second moment $\rho^2/(h+2)$. An independent linear read, after normalization on that section, reveals a coordinate $z$ and leaves radius squared $\rho^2-z^2$ and dimension $h-1$. Thus the expected new ratio is
$(\rho^2-\rho^2/(h+2))/(h+1)=\rho^2/(h+2)$. Redundant reads preserve the ratio. Iterate for at most $N$ stages, padding stopped runs by stages that reveal nothing, and average the seed.

For completeness the stronger radius statement used in §69 also holds here. Continue the coordinate analysis to exactly $N$ independent coordinates, adding at each stage a unit coordinate in the remaining section if the actual read is redundant there. Subsequent physical actions still use their original histories; the added coordinates are only analytical information. Borel auxiliary directions can be selected by projecting an ordered fixed basis and taking its first nonzero projection. A uniform $h$-ball coordinate has density proportional to $(\rho^2-z^2)^{(h-1)/2}$, so the conditional normalized coordinate law depends only on $h$, regardless of the adapted direction. Iterating gives the same refined radius law as $N$ fixed orthonormal coordinates of a uniform $D$-ball:

$$
\rho_N\leq\rho,\qquad
\frac{\rho_N^2}{R^2}\sim
\operatorname{Beta}\left(\frac{D-N}{2}+1,\frac N2\right).
                                                               \tag{70.20}
$$

The beta formula follows by integrating out the remaining $D-N$ coordinates: the squared norm of the revealed coordinates divided by $R^2$ has law $\operatorname{Beta}(N/2,(D-N)/2+1)$. In particular $\mathbb E\rho^2\geq R^2(D-N+2)/(D+2)>0$. Either this fact with $h+2\leq D+2$, or the exact identity (70.19), suffices below.

Conditional mean-square optimality, (70.16), (70.18) and (70.19) give Bayes risk at least $c\epsilon^{2d}R^2/(D+2)$. This is a minimax lower bound because the prior is fixed before the seed; no hard input has been chosen after seeing a policy's random coins.

For any $\sigma\geq0$, a noiseless causal policy can simulate a noisy one by generating independent seed-side Gaussians and adding $\sigma E_i$ to each raw physical read before applying its next action. Its loss distribution at every fixed input is unchanged. Therefore

$$
\mathfrak R_{N,L}(\epsilon,\sigma)\geq c\epsilon^{2d}.
                                                               \tag{70.21}
$$

### 70.7. Physical Gaussian testing under arbitrary causal actions

Suppose $\sigma>0$. Define the projected binomial basis and its dual by

$$
B_k=P_H\bigl(\tbinom jk\bigr)_{j=0}^D,\quad1\leq k\leq D,
\qquad B_k\cdot g_r=\delta_{kr},\quad g_r\in H.
$$

These $B_k$ are a basis: a linear combination of the unprojected columns that is constant is zero at $j=0$, and then zero in every coefficient by the triangular binomial matrix. The binomial expansion of $x^j$ gives the exact identities

$$
v(x)\cdot g_1=x-1,\qquad
F_{g_1}(t)=e^{-t}(e^{-\epsilon t}-1),\qquad
 a_\ell\cdot g_1=-\frac{\epsilon}{\alpha_\ell(\alpha_\ell+\epsilon)}.
                                                               \tag{70.22}
$$

Here $F_{g_1}$ denotes the linear heat functional applied to a direction. The last equality follows by integrating the first against $\epsilon^{-1}x^{\alpha_\ell/\epsilon-1}dx$.

Choose two fixed physical inputs $w_\pm=w_*\pm s g_1$, with

$$
s=c_0\min\{1,\sigma/\epsilon\},
$$

where $c_0>0$ will be small enough that $s\|g_1\|_2\leq R$. Let $P_\pm$ be the laws of seed and transcript under any admitted causal policy. Complete stopped runs to $N$ physical calls at a fixed positive age, preserving their original output. At a common recorded seed and history the two laws choose exactly the same next age, however discontinuous that Borel choice is. Their conditional reply laws are Gaussians of variance $\sigma^2$ with mean difference $2sF_{g_1}(t)$. Since

$$
|F_{g_1}(t)|\leq\epsilon t e^{-t}\leq\epsilon/e
\qquad(t>0),
$$

the sequential chain rule for relative entropy yields

$$
\operatorname{KL}(P_+\|P_-)
\leq\frac{2Ns^2\epsilon^2}{e^2\sigma^2}
\leq\frac18                                                   \tag{70.23}
$$

after reducing $c_0$ if necessary. The seed has the same law under both inputs and contributes zero relative entropy. Independent ancillary matrix coordinates also contribute zero. Marginalizing the extra completed replies can only reduce relative entropy. This proves the bound uniformly for the original stopped policies, without differentiating their actions or bounding their ages.

The first target separation is exactly

$$
\delta=|Q_1(w_+)-Q_1(w_-)|
=\frac{2s\epsilon}{\alpha_1(\alpha_1+\epsilon)}
\geq c_1\min\{\epsilon,\sigma\}.                           \tag{70.24}
$$

Turn any vector estimator into the test choosing the nearer of these two first-coordinate target values, with a fixed tie rule. On a testing error its squared first-coordinate error is at least $\delta^2/4$. With equal input probabilities, its average squared vector loss is at least

$$
\frac{\delta^2}{8}\bigl(1-\|P_+-P_-\|_{\mathrm{TV}}\bigr).
$$

Pinsker's inequality and (70.23) give total variation at most $1/4$, so

$$
\mathfrak R_{N,L}(\epsilon,\sigma)
\geq c_2\min\{\epsilon^2,\sigma^2\}.                       \tag{70.25}
$$

For $\sigma=0$ this inequality is trivial. Combining (70.21) and (70.25) uses only $\max\{a,b\}\geq(a+b)/2$, and proves the lower bound of (70.2). No assertion that separate sharp constants add is needed for this order result.

### 70.8. Reciprocal targets and scope

Positivity and unit mass put each target in the exact physical interval

$$
I_{\ell,\epsilon}=
\left[\frac1{\alpha_\ell+D\epsilon},\frac1{\alpha_\ell}\right].
$$

Clip a scalar estimate to this interval before inversion. Clipping cannot increase its squared error, and inversion has Lipschitz constant at most $(\alpha_\ell+D\epsilon)^2$. Conversely clip an estimate of $1/Q_\ell$ to $[\alpha_\ell,\alpha_\ell+D\epsilon]$ and invert, with Lipschitz constant at most $\alpha_\ell^{-2}$. These constants are uniform for small $\epsilon$. Apply these transformations componentwise and sum the squared inequalities to transfer both minimax bounds between the joint $Q$ and reciprocal targets. Projecting a matrix estimate onto the Frobenius-unit $V$ line gives the corresponding lower transfer for $V/Q_\ell$; outputting $V$ times a scalar estimate gives the upper transfer. Every transformation preserves the observation policy and its causal, fixed-before-seed quantifiers. This completes the proof. $\square$

The new deduction is the simultaneous shifted-target exponent $d=N+1+\lfloor N/L\rfloor$, obtained by balanced multiple orthogonality together with a uniform joint residual obstruction and the physical causal noise test. The positive graph and uniform-ball affine-section method are inherited from Passive Metric Graph Diffusion §81 and §§68–69. The multiple Laguerre polynomial of the second kind is classical, as attributed in §70.2. All claims here concern squared expected loss, fixed finite $N,L$ and distinct fixed shifts; no uniformity in growing budgets, growing numbers of targets or merging shifts is asserted.

## 追加锚（本行以下为增补区）


## 71. Two merging resolvent shifts: the exact one-read joint critical risk

Fix $\alpha\geq1$. In the positive physical spectral ball of §§69–70,
specialize to $N=1,D=3,q=4,R=1/8$, and write
$$
 H=\mathbf1^\perp\subset\mathbb R^4,\qquad
 w_*=\tfrac14\mathbf1,\qquad
 \mathcal W=w_*+\{h\in H:\|h\|\leq R\}.
$$
The physical realization is the same positive graph realization as in
§§69–70; the parameter set is not enlarged to signed spectral weights.
In particular every coordinate of every $w\in\mathcal W$ is at least
$1/4-R=1/8$. A raw scalar read at an actual finite age $t>0$ is
$$
 Z=F_w(t)+\sigma_\epsilon\xi,\qquad
 F_w(t)=e^{-t}\sum_{j=0}^3w_j e^{-j\epsilon t},\qquad
 \xi\sim N(0,1).
$$
As in §69, isotropic matrix Gaussian noise reduces to this scalar read
and independent ancillary randomness. A policy may select the age using
an arbitrary independent private seed, and may stop without using a read.
The seed, any ancillary randomness, and the selected age are included in
its data. No noiseless normalization of the raw observation is assumed.

For $a_\beta=((\beta+j\epsilon)^{-1})_{j=0}^3$, put
$$
 Q(w)=(a_\alpha\cdot w,a_{\alpha+\delta_\epsilon}\cdot w),\qquad
 \frac{\delta_\epsilon}{\epsilon}\longrightarrow c\in[0,\infty),\qquad
 \frac{\sigma_\epsilon}{\epsilon^3}\longrightarrow\kappa\in[0,\infty).
$$
Here $\delta_\epsilon,\sigma_\epsilon\geq0$. Let
$\mathcal R_\epsilon$ be the infimum, over these jointly Borel one-read
policies and vector estimators, of
$\sup_{w\in\mathcal W}\mathbb E_w\|\widehat Q-Q(w)\|^2$.

**Theorem 71.1 (Exact one-read joint critical risk).** The exact joint critical coefficient is
$$
 \boxed{\displaystyle
 \lim_{\epsilon\downarrow0}\epsilon^{-6}\mathcal R_\epsilon
 =\frac{2R^2}{\alpha^8}\max\!\left\{\frac15,c^2\right\}
  +\frac{\kappa^2e^{4/\alpha}}{2\alpha^2}.}
 \tag{71.1}
$$
An actual deterministic positive finite age attains this asymptotic
coefficient. The intrinsic bias branch is active for
$c<1/\sqrt5$, the separation branch for $c>1/\sqrt5$, and both
are active at equality. At $c=0$, (71.1) is twice the one-shift
coefficient. At the base shift $lpha=1$ this agrees with twice the $N=1$ coefficient of §69.

**Proof.** Write
$$
 x=e^{-\epsilon t},\quad y=(1-x)/\epsilon,\quad
 v(x)=(1,x,x^2,x^3),\quad
 S(x)=H\cap v(x)^\perp.
$$
For a polynomial of degree at most three, let $\operatorname{coeff}$
denote its coefficient vector in increasing powers. Define
$$
 C_2(x)=\operatorname{coeff}[(1-X)(x-X)],\qquad
 C_3(x)=\operatorname{coeff}[(1-X)^2(x-X)].
$$
These form a basis of the actual two-dimensional kernel $S(x)$.
Set $C_j=C_j(1)$. Directly,
$$
 \|C_2\|^2=6,\quad \|C_3\|^2=20,\quad
 \langle C_2,C_3\rangle=10,\qquad
 e_0=C_3/\sqrt{20},\quad e_1=C_2-C_3/2.
 \tag{71.2}
$$
Thus $e_0,e_1$ are orthonormal and span the limiting kernel.
The exact beta-moment identities of §70, with the shift parameter
$\beta$, are
$$
 M_k(\beta,\epsilon)=\frac{k!}{\prod_{j=0}^k(\beta+j\epsilon)},\qquad
 \langle a_\beta,C_2(x)\rangle
 =\epsilon^2(M_2-yM_1),\qquad
 \langle a_\beta,C_3(x)\rangle
 =\epsilon^3(M_3-yM_2).
 \tag{71.3}
$$
These exact identities, rather than a freely chosen limiting information
row, will determine both branches.

Choose, for all sufficiently small $\epsilon$,
$$
 y_\epsilon=\frac2{\alpha+2\epsilon}
       -\frac{\epsilon+\delta_\epsilon}{\alpha^2},\qquad
 t_\epsilon=-\epsilon^{-1}\log(1-\epsilon y_\epsilon).
 \tag{71.4}
$$
Then $0<\epsilon y_\epsilon<1$, and
$t_\epsilon\to2/\alpha$. Let
$\beta_1=\alpha,\beta_2=\alpha+\delta_\epsilon$ and
$r_i=P_{S(x)}a_{\beta_i}$. Since $M_2/M_1=2/(\beta+2\epsilon)$,
(71.3) at (71.4) gives
$$
 \epsilon^{-3}\langle a_{\beta_1},C_2(x)\rangle
 \to(1+c)/\alpha^4,\qquad
 \epsilon^{-3}\langle a_{\beta_2},C_2(x)\rangle
 \to(1-c)/\alpha^4,
$$
while both scaled $C_3(x)$ pairings tend to $2/\alpha^4$.
Convergence of the two kernel basis vectors therefore gives
$$
 \epsilon^{-3}r_1\to\alpha^{-4}(e_0/\sqrt5+ce_1),\qquad
 \epsilon^{-3}r_2\to\alpha^{-4}(e_0/\sqrt5-ce_1).
 \tag{71.5}
$$
The squared operator norm of $h\mapsto(r_1\cdot h,r_2\cdot h)$,
divided by $\epsilon^6$, consequently tends to
$2\alpha^{-8}\max\{1/5,c^2\}$.

For completeness, use the affine estimator obtained by projecting each
$P_Ha_{\beta_i}$ onto the centered physical row
$b=e^{-t}P_Hv(x)$. Its coefficient in the raw read is
$A_i=\langle P_Ha_{\beta_i},b\rangle/\|b\|^2$.
Let $B_k=P_H(\binom jk)_{j=0}^3$, $1\leq k\leq3$, and let
$g_1\in H$ be dual to $B_1$ in this basis:
$\langle B_k,g_1\rangle=\mathbf1_{k=1}$.
The exact Newton expansion
$$
 P_Ha_\beta=\sum_{k=1}^3(-\epsilon)^k M_k(\beta,\epsilon)B_k
 \tag{71.6}
$$
implies $\langle a_\beta,g_1\rangle=-\epsilon M_1$, and
$\langle P_Hv(x),g_1\rangle=x-1$.
Using $\|r_i\|=O(\epsilon^3)$ in the projection identity gives
$$
 A_i e^{-t}y=M_1(\beta_i,\epsilon)+O(\epsilon^2),\qquad
 A_i\to\frac{e^{2/\alpha}}{2\alpha}.
$$
Worst-case squared bias and joint variance add exactly for this affine
estimator. Equations (71.5)–(71.6) prove the upper bound in (71.1).

We prove the lower bound for arbitrary private random ages. It suffices
to consider policies whose worst-case risk is $O(\epsilon^6)$, since
the upper bound is finite. If a policy does not read, augment it by an
age-one read which its estimator ignores. This only provides extra data
for a lower-bound analyst. Combine all independent private randomness
into a seed $s$; the augmented age is then a measurable function of
$s$ alone.

First localize the actual information row. Under the uniform prior on
$\mathcal W$, reveal the Gaussian error to the analyst. At fixed seed
and error, §69's affine-section disintegration is the ordinary one-row
section of a three-dimensional Euclidean ball. Its two-dimensional
section radius $\rho$ satisfies
$$
 \rho^2/R^2\sim\operatorname{Beta}(2,1/2),\qquad
 \operatorname{tr}\operatorname{Cov}(Q\mid s,Z,\xi)
 =\frac{\rho^2}{4}\sum_{i=1}^2\|r_i(s)\|^2.
 \tag{71.7}
$$
The radius law is the same for every seed and error. In particular
$\mathbb E\rho^2=4R^2/5$, so the genie Bayes lower bound yields
$$
 \mathbb E_s\sum_i\|r_i(s)\|^2=O(\epsilon^6).
$$
Consequently the seed-measurable, hence actual-data-measurable, event
$$
 G_\epsilon=\{s:\max_i\|r_i(s)\|\leq\epsilon^{5/2}\}
 \tag{71.8}
$$
has probability $1-O(\epsilon)$. This also exhibits the radius
localization used in §69: the event
$\rho\geq R\epsilon^{1/4}$ fails with probability $O(\epsilon)$,
and on it (71.7) bounds the probability of a bad residual by
$O(\epsilon^{1/2})$. The radius is used only in the genie argument;
it is not declared to be observed in the original experiment.

The norms of $C_2(x)$ are uniformly bounded for $0<x<1$.
The first identity in (71.3) at $\beta=\alpha$, on (71.8), gives
$$
 \left|y-\frac2{\alpha+2\epsilon}\right|=O(\epsilon^{1/2}).
 \tag{71.9}
$$
Thus $y\to2/\alpha$ and $t\to2/\alpha$ uniformly on
$G_\epsilon$, excluding arbitrarily early and late random ages there.
Moreover
$P_Hv(x)=(x-1)B_1+O((x-1)^2)$, so
$$
 \|P_{S(x)}-P_{S(1)}\|=O(\epsilon)\quad\hbox{on }G_\epsilon,
 \qquad S(1):=\operatorname{span}\{e_0,e_1\}.
 \tag{71.10}
$$
The notation $S(1)$ here denotes the limiting kernel, not
$H\cap v(1)^\perp=H$.

We next obtain the sharp between-sign bias from fixed physical priors.
If $c\leq1/\sqrt5$, take
$$
 v=e_0,\qquad L=(Q_1+Q_2)/\sqrt2;
$$
if $c\geq1/\sqrt5$, take
$$
 v=e_1,\qquad L=(Q_1-Q_2)/\sqrt2.
$$
Either choice is valid at the tie. Write $v_s=P_{S(x(s))}v$.
In the first case $v_s-C_3(x)/\sqrt{20}=O(\epsilon)$ in the actual
kernel. Its pairing with each target is $O(\epsilon^{7/2})$ by
(71.8). Equations (71.3) and (71.9) imply
$\epsilon^{-3}L(v_s)\to\sqrt2/(\sqrt5\alpha^4)$ uniformly on
$G_\epsilon$. Here and below $L$ on a perturbation means its
linear part.

In the second case
$v_s-[C_2(x)-C_3(x)/2]=O(\epsilon)$ in that same kernel.
For $K(\beta)=M_2(\beta,\epsilon)-yM_1(\beta,\epsilon)$,
$$
 \partial_\beta K\to-2/\alpha^4
$$
uniformly for $s\in G_\epsilon$ and
$\beta\in[\alpha,\alpha+\delta_\epsilon]$.
Thus the difference of the two $C_2(x)$ pairings, divided by
$\epsilon^3$, tends to $2c/\alpha^4$; the corresponding
$C_3(x)$ difference tends to zero. The same kernel error estimate
gives, in either branch,
$$
 \epsilon^{-3}L(v_s)\to d,
 \qquad d=\frac{\sqrt2}{\alpha^4}\max\{1/\sqrt5,c\}>0,
 \tag{71.11}
$$
uniformly on $G_\epsilon$.

Put $h=R/(1+\log(1/\epsilon))$ and $a=R-h$.
On the three-dimensional space $H$, choose the normalized smooth
radial density
$$
 f(u)=C\exp[-1/(1-\|u\|^2)]\mathbf1_{\{\|u\|<1\}},
 \qquad f_h(u)=h^{-3}f(u/h).
$$
Let $\pi_\pm$ have densities $f_h(w-w_*\mp av)$.
They are supported in $\mathcal W$, fixed before the seed and noise,
and have finite directional Fisher information bounded by
$C h^{-2}\|d'\|^2$ in every direction $d'\in H$.
Their densities relative to the uniform ball are
$O((R/h)^3)$. In fact (71.8) holds with the same probability under
either prior because it depends only on the independent seed.

Use the exact translation
$$
 T_s(w)=w-2av_s.
 \tag{71.12}
$$
At fixed seed it preserves Lebesgue measure and the physical mean
$F_w(t(s))$. Coupling the same Gaussian error therefore preserves
exactly the full actual data, including the seed; no approximate
likelihood comparison and no noise revelation is involved. In plus-prior
coordinates $w=w_*+av+u$, the minus-prior coordinate of $T_s(w)$
is $u+2a(v-v_s)$. On $G_\epsilon$ this displacement is
$O(\epsilon)$. Integrating the minimum
$$
 \mathbf1_{G_\epsilon}(s)
 \min\{f_h(u),f_h(u+2a(v-v_s))\}
 \tag{71.13}
$$
against $du$, the seed law, and the common noise law defines a
subcoupling $\lambda$ of the two actual experiments.
Since $\|\nabla f_h\|_1=O(h^{-1})$, its mass is
$m_\epsilon=1-O(\epsilon)-O(\epsilon/h)=1-o(1)$.
Both coupled inputs remain in their respective physical supports.
Its pushforward $\ell$ to the common data is dominated by each
sign's data law $\nu_\pm$, and the target separation is exactly
$2aL(v_s)$, with fixed positive sign on $G_\epsilon$.

Here is the conditional-mean step needed to retain the sharp constant.
Let $\mu_\pm(Y)=\mathbb E_\pm[L(w)\mid Y]$.
The given estimator's $O(\epsilon^6)$ risk implies
$\mathbb E_\pm|L(w)-\mu_\pm(Y)|^2=O(\epsilon^6)$.
The integral of this residual under the full sign law is zero.
The complement of either marginal of $\lambda$ has mass
$1-m_\epsilon=o(1)$; Cauchy–Schwarz therefore bounds the residual
integral under that marginal by $o(\epsilon^3)$.
Using (71.11)–(71.13),
$$
 \int(\mu_+-\mu_-)\,d\ell
 =\int[L(w)-L(T_s(w))]\,d\lambda+o(\epsilon^3)
 =2R\epsilon^3(d+o(1)).
 \tag{71.14}
$$
For the equal mixture of $\pi_+,\pi_-$, write densities
$p_\pm=d\nu_\pm/d\nu$ and $l=d\ell/d\nu$ relative to any
common dominating measure. Since $l\leq\min(p_+,p_-)$,
$$
 \frac{p_+p_-}{2(p_++p_-)}\geq\frac l4.
$$
The between-sign contribution to the vector posterior covariance trace
is therefore at least
$$
 \frac14\int(\mu_+-\mu_-)^2\,d\ell
 \geq\frac1{4m_\epsilon}
       \left[\int(\mu_+-\mu_-)\,d\ell\right]^2
 =R^2d^2\epsilon^6+o(\epsilon^6).
 \tag{71.15}
$$
This proves the larger of the two bias branches, with equality of their
values at the tie, against arbitrary private random selection of age.

Finally retain the within-sign noise, rather than replacing it by the
between-sign obstruction. Suppose first $\kappa>0$, so
$\sigma_\epsilon>0$ eventually. Apply the directional score argument
of §69 separately to the two fixed smooth priors, in direction
$d_1=\epsilon^{-1}g_1$ from (71.6). The target derivative is exactly
$$
 a_{\beta_i}\cdot d_1=-M_1(\beta_i,\epsilon)\to-\alpha^{-2},
$$
and the raw physical mean derivative is exactly
$$
 D_{d_1}F_w(t)=e^{-t}(x-1)/\epsilon=-e^{-t}y,
 \qquad |D_{d_1}F_w(t)|\leq te^{-t}\leq e^{-1}.
 \tag{71.16}
$$
Uniform age localization on $G_\epsilon$, its seed probability tending
to one, and this global bound give, under either sign,
$$
 \mathbb E_s(D_{d_1}F)^2\to
 J:=4\alpha^{-2}e^{-4/\alpha}.
$$
Let $I_\pm(d_1)$ be the prior directional Fisher information.
It is $O(h^{-2}\epsilon^{-2})$, hence
$\sigma_\epsilon^2 I_\pm(d_1)=o(1)$.
Integration by parts has no boundary term for the displayed smooth
compactly supported densities. The joint prior–likelihood directional
score has second moment
$I_\pm(d_1)+\sigma_\epsilon^{-2}\mathbb E_s(D_{d_1}F)^2$;
the cross term vanishes by the conditional Gaussian score identity.
Cauchy–Schwarz, applied to the posterior mean estimator, gives for each
coordinate and sign
$$
 \mathbb E_\pm\operatorname{Var}(Q_i\mid Y,\pm)
 \geq\frac{M_1(\beta_i,\epsilon)^2}
 {I_\pm(d_1)+\sigma_\epsilon^{-2}\mathbb E_s(D_{d_1}F)^2}
 =\sigma_\epsilon^2
   \left(\frac{e^{4/\alpha}}{4\alpha^2}+o(1)\right).
 \tag{71.17}
$$
The same direction can be used for both coordinates: the loss is the
trace, so the two scalar inequalities add without assuming independent
target errors. The conditional covariance identity for the mixture is
exactly the sum of its within-sign covariance and between-sign
covariance. Adding (71.17) over coordinates and averaging over signs
therefore adds
$\sigma_\epsilon^2(e^{4/\alpha}/(2\alpha^2)+o(1))$ to (71.15).
For $\kappa=0$, nonnegativity of within-sign covariance suffices;
(71.7)–(71.15) also apply if noise is identically zero or vanishes on a
subsequence. This proves the lower bound in (71.1).

The attaining design (71.4) is physical and has positive finite age for
every sufficiently small $\epsilon$; arbitrary admissible ages may be
used for the irrelevant remaining values. Thus neither a formal limiting
row nor a random-age relaxation is needed for attainment. The proof uses
§70's exact shifted beta moments and §69's one-target Radau residual, and §69's
physical Gaussian experiment, section-radius localization, common-data
endpoint transport, and directional within-sign information bound. ∎

## 追加锚（本行以下为增补区）


## 72. Exact joint critical risk for an arbitrary finite cluster of resolvent shifts

This section continues §§69–71 on the same actual positive spectral-ball
family. The append-only source baseline is
`926d32abd82c941eaacdda2f3dfffd8849e0b16c`, manuscript
`docs/develop/theory/ZERO_NET_CONTROL_AND_HEAT_SPECTRAL_INVERSION_CONTINUATION_I.md`.
The ordinary proof below develops and audits the supplied `proof.txt`.
In particular, the limiting optimization retains every labelled target,
the kernel expansion is made in the actual moving kernel, and a single
finite mixture supplies both contributions to the lower bound.

**Theorem 72.1 (Exact clustered-shift joint minimax coefficient).**
Fix arbitrary integers $N,L\geq1$ and a number $\alpha\geq1$. Set
$$
D=2N+1,\qquad q=D+1,\qquad R=\frac1{2q},\qquad
H=\mathbf1^\perp\subset\mathbb R^q,\qquad w_*=q^{-1}\mathbf1,
$$
$$
\mathcal B=\{w_*+h:h\in H,\ \|h\|_2\leq R\}.
$$
Use the labelled positive complete-network realization of §70, with
known poles $1+j\epsilon$, $0\leq j\leq D$, unit vertex masses,
fixed ports, no grounds, and $0<\epsilon\leq1/(4(q+2)D)$.
For each label $\ell\in\{1,\ldots,L\}$ let
$$
c_{1,\epsilon}=0,\qquad
c_{\ell,\epsilon}\geq0,\qquad
c_{\ell,\epsilon}\longrightarrow c_\ell\in[0,\infty),
\qquad \beta_{\ell,\epsilon}=\alpha+\epsilon c_{\ell,\epsilon}.
$$
Thus $c_1=0$. No distinctness is required, either at positive
$\epsilon$ or in the limit. All shifts are known. Define
$$
a_\beta(j)=(\beta+j\epsilon)^{-1},\qquad
\mathbf Q_\epsilon(w)=(a_{\beta_{\ell,\epsilon}}\cdot w)_{\ell=1}^L.
$$
The raw physical observations are
$$
Z_i=e^{-s_i}\sum_{j=0}^D w_j e^{-j\epsilon s_i}
       +\sigma_\epsilon E_i,\qquad E_i\overset{\rm iid}{\sim}\mathcal N(0,1).
\tag{72.1}
$$
The private seed is sampled independently of the input and all errors;
each error is fresh and independent of previous history. Allow all
jointly Borel private causal policies with at most $N$ reads, arbitrary
positive finite ages, repetitions, stopping, and Borel terminal vector
estimates. All further independent algorithmic randomness can be included
in the initial seed. Let
$$
\mathcal R_\epsilon=
\inf_{\mathcal A}\sup_{w\in\mathcal B}
\mathbb E_w\|\widehat{\mathbf Q}_{\mathcal A}-\mathbf Q_\epsilon(w)\|_2^2,
\qquad \sigma_\epsilon/\epsilon^D\longrightarrow\kappa\in[0,\infty).
$$
In particular, the supremum chooses one physical input before the seed
and measurement errors.

Identify polynomials of degree at most $D$ with their coefficient vectors
in increasing powers, with the Euclidean coefficient inner product. Put
$$
S_0=\{\operatorname{coeff}P:(1-X)^{N+1}\mid P,\ \deg P\leq D\},
\qquad C_k=\operatorname{coeff}(1-X)^{N+1+k},\quad0\leq k\leq N.
$$
This space has dimension $m=N+1$. Let $r_1,\ldots,r_N>0$ and
$\omega_0^0,\ldots,\omega_N^0$ be the nodes and weights of the
$e^{-t}\,dt$ Gauss–Radau rule with prescribed node $r_0=0$ from §68.
Define
$$
b_\alpha=\frac{N!(N+1)!}{\alpha^{2N+2}},\qquad
V_\alpha=\sum_{i=1}^N
       \left(\frac{\omega_i^0 e^{r_i/\alpha}}{\alpha}\right)^2.
$$
For $t=(t_0,\ldots,t_{N-1})\in\mathbb R^N$ set $t_N=b_\alpha$.
Define $g_\ell(t)\in S_0$ uniquely by
$$
\langle g_\ell(t),C_k\rangle
=\sum_{r=0}^{N-k}(-1)^r\binom{c_\ell}{r}t_{k+r},
\quad 0\leq k\leq N,\quad1\leq\ell\leq L,
\tag{72.2}
$$
where $\binom c0=1$ and
$\binom cr=c(c-1)\cdots(c-r+1)/r!$ for $r\geq1$.
Let $G_c(t):S_0\to\mathbb R^L$ have rows $g_\ell(t)$, and put
$$
B_{N,L}(c)=\min_{t\in\mathbb R^N}\|G_c(t)\|_{\rm op}^2.
$$
Then
$$
\boxed{\displaystyle
\lim_{\epsilon\downarrow0}\epsilon^{-2D}\mathcal R_\epsilon
=R^2 B_{N,L}(c)+L\kappa^2 V_\alpha.}
\tag{72.3}
$$
The finite minimum is attained. A deterministic list of $N$ actual
positive finite ages and affine estimators attains (72.3)
asymptotically. The same result holds for full physical heat-matrix reads
with fresh isotropic Gaussian matrix error of covariance
$\sigma_\epsilon^2 I$ in Frobenius coordinates: projection onto the
Frobenius-unit matrix $V$ gives (72.1), and the orthogonal components
are independent ancillary randomness.

Here is also an exact finite convex dual. In any orthonormal coordinates
on $S_0$, write $G_c(t)=A_{\rm const}+\sum_{j=0}^{N-1}t_jA_j$. For
$W\succeq0$, $\operatorname{tr}W=1$, set
$$
q_W(t)=\operatorname{tr}(W G_c(t)^{\mathsf T}G_c(t)),\quad
M(W)_{ij}=\operatorname{tr}(W A_i^{\mathsf T}A_j),\quad
d(W)_i=\operatorname{tr}(W A_i^{\mathsf T}A_{\rm const}),\quad
a(W)=\operatorname{tr}(W A_{\rm const}^{\mathsf T}A_{\rm const}).
$$
Here $0\leq i,j<N$. The dual is
$$
\begin{split}
B_{N,L}(c)
&=\max_{W\succeq0,\ \operatorname{tr}W=1}\ \inf_{t\in\mathbb R^N}q_W(t)\\
&=\max_{W\succeq0,\ \operatorname{tr}W=1}
 \{a(W)-d(W)^{\mathsf T}M(W)^\dagger d(W)}.
\end{split}
\tag{72.4}
$$
Here $M^\dagger$ is the Moore–Penrose inverse; always
$d(W)\in\operatorname{ran}M(W)$, and both maxima are attained.
Thus (72.2)–(72.4) are a finite specification for every fixed $N,L$.

**Proof.** All constants may depend on the fixed $N,L,\alpha$ and a
bound for the finitely many $c_{\ell,\epsilon}$, but not on a policy
or its realized histories. All uniform statements over target labels
mean the maximum over the fixed set $\{1,\ldots,L\}$.

### 72.1. Exact moments and the moving-kernel binomial expansion

For any realized list of $N$ ages set
$$
x_i=e^{-\epsilon s_i},\qquad y_i=(1-x_i)/\epsilon,\qquad
g_\epsilon(y)=\prod_{i=1}^N(y-y_i),
$$
$$
p_k=\operatorname{coeff}\left[(1-X)^{k+1}
                       \prod_{i=1}^N(x_i-X)\right],\quad0\leq k\leq N.
$$
Every $p_k$ is in the actual kernel
$$
S_Y=H\cap\bigcap_{i=1}^N b(x_i)^\perp,\qquad b(x)=(1,x,\ldots,x^D).
$$
Its norm is bounded uniformly for $x_i\in[0,1]$, including repeated
nodes. When the nodes are distinct these vectors form a basis of $S_Y$:
the vanishing constraints are exactly divisibility by
$(1-X)\prod_i(x_i-X)$, and the extra factors $(1-X)^k$ span the
remaining degree-$N$ polynomial space.

Let $\nu_\epsilon$ be the pushforward, under $y=(1-x)/\epsilon$,
of $\epsilon^{-1}x^{\alpha/\epsilon-1}\,dx$ on $(0,1)$.
Beta integration gives exactly
$$
m_j(\epsilon)=\int y^j\,d\nu_\epsilon
=\frac{j!}{\prod_{a=0}^j(\alpha+a\epsilon)},\qquad
m_j(\epsilon)\longrightarrow\frac{j!}{\alpha^{j+1}}.
\tag{72.5}
$$
Since $a_\beta\cdot\operatorname{coeff}P
=\epsilon^{-1}\int_0^1P(x)x^{\beta/\epsilon-1}\,dx$, set
$$
\tau_k=\epsilon^{-(N-k)}\int y^{k+1}g_\epsilon(y)\,d\nu_\epsilon,
\qquad \langle a_\alpha,p_k\rangle=\epsilon^D\tau_k.
\tag{72.6}
$$
If the coefficients of $g_\epsilon$ stay in a bounded set, then
uniformly for $c\geq0$ in a fixed compact set,
$$
\epsilon^{-D}\langle a_{\alpha+\epsilon c},p_k\rangle
=\sum_{r=0}^{N-k}(-1)^r\binom cr\tau_{k+r}+O(\epsilon),
\qquad0\leq k\leq N.
\tag{72.7}
$$
Indeed the shifted density is $(1-\epsilon y)^c\,d\nu_\epsilon$.
On $0\leq\epsilon y\leq1/2$, Taylor's theorem through degree $N-k$
has remainder bounded by $C(\epsilon y)^{N-k+1}$, uniformly in $c$.
After multiplication by $\epsilon^{-(N-k)}y^{k+1}g_\epsilon(y)$,
its absolute integral is $O(\epsilon)$ by (72.5) and bounded
coefficients. On the remaining interval $y>1/(2\epsilon)$, the
density of $\nu_\epsilon$ is
$(1-\epsilon y)^{\alpha/\epsilon-1}$, bounded for small $\epsilon$
by $e^{-(\alpha-\epsilon)y}$. Also $(1-\epsilon y)^c\leq1$.
Every omitted polynomial integral on that interval is exponentially
small, even after multiplication by any of the fixed negative powers
of $\epsilon$ above. Finally the $r$th Taylor term is exactly
$(-1)^r\binom cr\tau_{k+r}$ by (72.6). This proves (72.7), without
assuming that the individual $\tau_j$ are bounded.

### 72.2. Finite optimization and deterministic physical attainment

Because $c_1=0$, the first row has pairings
$(t_0,\ldots,t_{N-1},b_\alpha)$ against the fixed basis $C_k$.
Norm equivalence in this finite space makes $\|G_c(t)\|_{\rm op}^2$
coercive in $t$. It is continuous and convex, so it has a minimizer
$t^*$. For any prescribed finite $t$, solve for a monic degree-$N$
polynomial $g_\epsilon$ the equations
$$
\int y^{k+1}g_\epsilon(y)\,d\nu_\epsilon
      =\epsilon^{N-k}t_k,\qquad0\leq k<N.
\tag{72.8}
$$
The coefficient matrix is
$[m_{k+j+1}(\epsilon)]_{0\leq k,j<N}$. Its limit is the positive
definite moment Gram matrix for $y e^{-\alpha y}\,dy$.
Thus the solution exists for all small $\epsilon$ and converges to
the monic orthogonal polynomial for that measure. Its roots are the
distinct positive $r_i/\alpha$. The perturbed polynomial therefore
has distinct positive real roots $y_{i,\epsilon}$, with
$y_{i,\epsilon}\to r_i/\alpha$ and $\epsilon y_{i,\epsilon}<1$.
They give actual physical ages
$$
s_{i,\epsilon}=-\epsilon^{-1}\log(1-\epsilon y_{i,\epsilon})
\longrightarrow r_i/\alpha.
\tag{72.9}
$$
Orthogonality and the monic Radau norm yield
$$
\tau_N\longrightarrow
\int y^{N+1}g_0(y)e^{-\alpha y}\,dy
=\int y g_0(y)^2e^{-\alpha y}\,dy
=b_\alpha.
\tag{72.10}
$$
The middle equality subtracts $y g_0(y)(y^N-g_0(y))$ and uses
orthogonality; the final norm is $N!(N+1)!$ at $\alpha=1$ and
scales by $\alpha^{-2N-2}$.
For this deterministic design $p_k\to C_k$. Equations (72.7)–(72.10)
and the basis Gram inverse imply
$$
\epsilon^{-D}P_{S_Y}a_{\beta_{\ell,\epsilon}}
\longrightarrow g_\ell(t),\qquad1\leq\ell\leq L.
\tag{72.11}
$$

Project each $P_Ha_{\beta_{\ell,\epsilon}}$ onto the span of the
centered raw physical rows $e^{-s_i}P_Hb(x_i)$. Write the coefficients
as $A_{\ell i,\epsilon}$ and use the estimator
$$
\widehat Q_\ell=a_{\beta_{\ell,\epsilon}}\cdot w_*
 +\sum_{i=1}^N A_{\ell i,\epsilon}
      (Z_i-e^{-s_i}b(x_i)\cdot w_*).
$$
Its residual is exactly $P_{S_Y}a_{\beta_{\ell,\epsilon}}$.
To compute the raw noise coefficient, let
$B_j=P_H(\binom aj)_{a=0}^D$, $1\leq j\leq D$, and let
$u_k\in H$ be the dual basis, $B_j\cdot u_k=\delta_{jk}$.
Newton's identity gives
$$
b(x)\cdot u_k=(x-1)^k,\qquad
\epsilon^{-k}a_\beta\cdot u_k
=(-1)^k\frac{k!}{\prod_{a=0}^k(\beta+a\epsilon)}.
\tag{72.12}
$$
Pair the projection identity with $\epsilon^{-k}u_k$, $1\leq k\leq N$.
By (72.11) the residual contributes $O(\epsilon^{D-k})=o(1)$.
The resulting square linear system for $A_{\ell i,\epsilon}$
converges to the invertible positive-node Vandermonde system
$$
\sum_i A_{\ell i}e^{-r_i/\alpha}(-r_i/\alpha)^k
=(-1)^k\frac{k!}{\alpha^{k+1}},\qquad1\leq k\leq N.
$$
Radau exactness identifies its unique solution as
$$
A_{\ell i,\epsilon}\longrightarrow
\frac{\omega_i^0 e^{r_i/\alpha}}{\alpha}.
\tag{72.13}
$$
The zero node contributes no positive-degree moments. All labels have
the same limit, regardless of their finite cluster offsets.
Independence and centering of raw errors give the exact risk identity
$$
\sup_{w\in\mathcal B}\mathbb E\|\widehat{\mathbf Q}-\mathbf Q_\epsilon(w)\|^2
=R^2\|\mathcal E_\epsilon\|_{\rm op}^2
 +\sigma_\epsilon^2\sum_{\ell=1}^L\sum_{i=1}^N A_{\ell i,\epsilon}^2,
\tag{72.14}
$$
where $\mathcal E_\epsilon:H\to\mathbb R^L$ has the residual rows.
Taking $t=t^*$ proves the upper bound in (72.3). Attainment here means
attainment of the asymptotic coefficient, not existence of a finite-noise
minimax policy for every $\epsilon$.

For clarity, prove the dual as well. The spectral identity is
$\|G_c(t)\|_{\rm op}^2=\max_{W\succeq0,\operatorname{tr}W=1}q_W(t)$.
At a minimizer $t^*$, the subdifferential of this compact maximum of
smooth convex quadratics is the convex hull of the active gradients.
Since it contains zero, a convex combination of active matrices gives
$W_*$ with $\nabla q_{W_*}(t^*)=0$ and
$q_{W_*}(t^*)=B_{N,L}(c)$. A convex quadratic with zero gradient is
globally minimized there. This proves the first equality and attainment
in (72.4). In the convention $A_{\rm const}$, direct expansion gives
$$
q_W(t)=t^{\mathsf T}M(W)t+2d(W)^{\mathsf T}t+a(W).
$$
The matrix $M$ is a Gram matrix. If $v\in\ker M$, then
$(\sum v_i A_i)W^{1/2}=0$, so $v^{\mathsf T}d=0$.
Hence $d\in\operatorname{ran}M$ and minimizing the quadratic gives
the pseudoinverse formula in (72.4). This is also a semidefinite
optimization: its primal minimizes $s$ subject to
$$
\begin{pmatrix}sI_L&G_c(t)\\G_c(t)^{\mathsf T}&I_m\end{pmatrix}\succeq0.
$$

### 72.3. Causal localization and a uniform representation on the actual kernel

For a lower bound, consider any policy sequence with worst-input risk
$\leq C_0\epsilon^{2D}$, as suffices by (72.14). Complete stopped
policies to $N$ actual calls at a fixed positive age, retain all replies,
and leave the original output unchanged. Let $Y$ comprise the seed and
these replies; the ages are Borel functions of $Y$. Extra data can only
improve the Bayes estimator used below.

Under the uniform prior $U$ on $\mathcal B$, freeze the seed and the
entire independent error vector. As in §69.2, successive affine-linear
disintegration leaves the input uniform on its actual affine ball
section. If its dimension and radius are $d_Y$ and $\rho$, then
$$
\operatorname{tr}\operatorname{Cov}_U(\mathbf Q_\epsilon\mid Y,E)
=\frac{\rho^2}{d_Y+2}
  \sum_{\ell=1}^L\|P_{S_Y}a_{\beta_{\ell,\epsilon}}\|^2.
\tag{72.15}
$$
Dependent rows impose no new constraint. The analytical Borel
rank-$N$ completion from §69.2 gives a refined radius $\rho_N\leq\rho$
with
$$
\rho_N^2/R^2\sim
\operatorname{Beta}((D-N)/2+1,N/2)
$$
at each fixed seed and error vector. This follows by revealing one
orthonormal coordinate of a uniform section at each rank-increasing
step; its conditional density depends only on the current dimension
and radius, so iteration has the fixed-coordinate beta law.
The genie Bayes risk is bounded by the given policy risk. Thus
Markov's inequality on $\rho_N\geq R\epsilon^{1/4}$ and the beta
lower tail give, using fixed finite $L$,
$$
\mathbb P_U(G_\epsilon^c)=O(\epsilon^{1/2}),\qquad
G_\epsilon=
\left\{\max_{1\leq\ell\leq L}
\|P_{S_Y}a_{\beta_{\ell,\epsilon}}\|
\leq\epsilon^{D-1/2}\right\}.
\tag{72.16}
$$
The event $G_\epsilon$ is measurable in actual data $Y$; it does not
include the genie radius or hidden errors.

The base label is unshifted for every $\epsilon$. Its pairings with
the uniformly bounded $p_k$, $0\leq k<N$, imply on $G_\epsilon$
$$
\left|\int y^{k+1}g_\epsilon(y)\,d\nu_\epsilon\right|
\leq C\epsilon^{N-k-1/2}.
\tag{72.17}
$$
Writing $g_\epsilon=y^N+\sum_{j<N}\gamma_jy^j$, this is the same
invertible moment system as (72.8), with right-hand side tending
uniformly to the orthogonality equations. Consequently its coefficients
converge uniformly to those of the limiting monic orthogonal polynomial.
All actual $y_i$, and then all ages, converge uniformly as unordered
lists to the distinct positive $r_i/\alpha$. In particular repetitions
cannot occur on $G_\epsilon$ for sufficiently small $\epsilon$, even
though they remain fully admissible off it. Equations (72.10) and
(72.7) apply there uniformly, and
$$
\tau_N\to b_\alpha,\qquad
\|p_k-C_k\|=O(\epsilon),\qquad
\|P_{S_Y}-P_{S_0}\|=O(\epsilon).
\tag{72.18}
$$
The $O(\epsilon)$ bounds require only bounded $y_i$, not a rate of
their convergence: $x_i=1-\epsilon y_i$. The projector estimate
follows by the fixed full-rank limiting basis and its Gram inverse.

For $v=\sum_{k=0}^N v_kC_k\in S_0$, $\|v\|\leq1$, the
coefficients $v_k$ are bounded. Both $P_{S_Y}v$ and
$\sum v_kp_k$ are in $S_Y$, and their difference is $O(\epsilon)$.
Its pairing with any target is $O(\epsilon^{D+1/2})$ by (72.16).
For parameters $d=(d_1,\ldots,d_L)$ and $z$, denote by
$G_{d,z}(t)$ the map defined by (72.2) with $c_\ell=d_\ell$ and
$t_N=z$. We have proved the operator statement
$$
\epsilon^{-D}
 (a_{\beta_{\ell,\epsilon}}\cdot P_{S_Y}v)_{\ell=1}^L
=G_{c_\epsilon,\tau_N}(\tau_0,\ldots,\tau_{N-1})v+o(1),
\tag{72.19}
$$
uniformly over $G_\epsilon$ and the unit ball of $S_0$.
No boundedness of $\tau_0,\ldots,\tau_{N-1}$ is claimed or needed.
In particular we have not replaced $c_\epsilon$ by $c$ inside a
product with a possibly unbounded moment.

### 72.4. A finite dual witness and fixed physical priors

Let $W_*$ attain (72.4). Fix $\eta\in(0,1)$, independently of
$\epsilon$, and put
$$
W_\eta=(1-\eta)W_*+\eta I_m/m,\qquad
B_\eta=\inf_t q_{W_\eta}(t)\geq(1-\eta)B_{N,L}(c).
\tag{72.20}
$$
For nearby parameters $(d,z)$ with $d_1=0$, the quadratics
$\operatorname{tr}(W_\eta G_{d,z}(t)^{\mathsf T}G_{d,z}(t))$
are uniformly coercive in $t$: their base-row term is at least
$(\eta/m)\|g_1(t)\|^2$, which controls $\|t\|^2$ by the fixed
basis Gram inverse. Their coefficients are continuous in $(d,z)$.
Their minimizers therefore lie in one compact set and their minimum
values converge to $B_\eta$ as $(d,z)\to(c,b_\alpha)$.
This observation, applied to (72.19), will control all actual moments.

Diagonalize $W_\eta=\sum_{j=1}^m\lambda_j v_jv_j^{\mathsf T}$
in an orthonormal basis of $S_0$. Define a fixed finite label set
$\mathcal A=\{(j,+),(j,-):1\leq j\leq m\}$ with
$$
d_{j,\pm}=\pm v_j,\qquad p_{j,\pm}=\lambda_j/2.
$$
These labels index prior centers, not target components. They satisfy
$$
\sum_{a\in\mathcal A}p_a=1,\qquad
\sum_a p_a d_a=0,\qquad
\sum_a p_a d_ad_a^{\mathsf T}=W_\eta.
\tag{72.21}
$$
For each fixed $\eta$ they are chosen once from the limiting finite
problem, before the policy's seed or errors, and do not vary with
realized data or with $\epsilon$.

Let $h=R/(1+\log(1/\epsilon))$, $b=R-h$, and on $H$ use the
normalized density $f(u)=C_D(1-\|u\|^2)_+^2$. Set
$$
\pi_0(w)=h^{-D}f((w-w_*)/h),\qquad
\pi_a(w)=h^{-D}f((w-w_*-b d_a)/h).
\tag{72.22}
$$
All these priors are physical and fixed independently of seed and
noise. Their densities relative to $U$ are $O((R/h)^D)$, so (72.16)
gives bad-event probability $o(1)$ under each of this fixed finite
collection. The density $f$, extended by zero, is globally Lipschitz
and continuously differentiable, vanishes with its first derivative
at the boundary, and has finite Fisher information since
$\|\nabla f\|^2/f=16C_D\|u\|^2$ in the unit ball.

At fixed seed and error vector run the affine experiment on all of
$w_*+H$ (choose legal Borel continuations on irrelevant histories).
For a neutral input $w$ define simultaneously for every $a\in\mathcal A$
$$
T_a(w)=w+bP_{S_{Y(w)}}d_a.
\tag{72.23}
$$
These Borel maps preserve every reply, selected age and stopping
decision: induction uses that the translating vector is in the kernel
of each row of the unchanged history. The inverse subtracts the same
vector, since the transcript and hence the kernel are unchanged.
They preserve Lebesgue measure as well. To see this for Borel policies,
disintegrate successively along each newly independent row at fixed
earlier history. That row is then fixed, and ordinary linear-coordinate
Fubini gives intrinsic Lebesgue measure on its affine fibre, with
transverse factors depending only on the history. Redundant rows add
no coordinate. Splitting into the finitely many rank patterns, the
final conditional fibre is translated by a fixed vector while all
transverse data and factors are unchanged. This preserves the integral
of every nonnegative function, first on bounded sets and then by
monotone convergence. No action is differentiated.

On neutral triples (seed, error vector, input) put the density
$$
\mathbf1_{G_\epsilon(Y(w))}
\min\{\pi_0(w),\ \pi_a(T_a(w)):a\in\mathcal A\}
\tag{72.24}
$$
relative to the product seed/error law and ambient Lebesgue measure.
Its neutral marginal is dominated by the neutral full law, and its
$a$th image by the full $a$th law, by measure preservation. If the
density is positive all partner inputs are physical. By (72.18),
$$
T_a(w)-(w_*+b d_a)-(w-w_*)=b(P_{S_Y}-I)d_a=O(\epsilon)
$$
on $G_\epsilon$. The Lipschitz bound $O(h^{-D-1})$ for the densities,
integrated over the neutral support of volume $O(h^D)$, loses
$O(\epsilon/h)$ for each label. Since $|\mathcal A|=2(N+1)$ is
fixed, (72.24) has mass $M_\epsilon=1-o(1)$. Denote its common
actual-data image by $\lambda_\epsilon$. It is dominated by every
full prior data law $P_a$. This construction uses frozen errors only
to build the coupling; it does not give errors to the estimator or
make the input priors depend on them.

### 72.5. Between-prior posterior variance at the sharp joint bias

Let $\mu_a(Y)=\mathbb E_a[\mathbf Q_\epsilon\mid Y]$ be the
full-prior posterior means. Let $q_0(Y)$ be the neutral conditional
target mean under (72.24), and $q_a(Y)$ the mean of its $a$th
partner. Exact equality of actual data in the coupling implies
$$
q_a(Y)=q_0(Y)+b(a_{\beta_{\ell,\epsilon}}\cdot P_{S_Y}d_a)_{\ell=1}^L
\quad\lambda_\epsilon\text{-almost everywhere}.
\tag{72.25}
$$
One must compare these with the full means $\mu_a$. Let $\alpha_a$
be the coupling marginal and $\mathbb P_a$ the full joint law for
input, seed and errors. The policy risk bound implies
$$
\mathbb E_a\|\mathbf Q_\epsilon-\mu_a(Y)\|^2\leq C_0\epsilon^{2D}.
$$
The vector residual measure on data induced by $\mathbb P_a$ is
zero, by its conditional-mean identity. The measures induced by
$\alpha_a$ and $\mathbb P_a-\alpha_a$ are therefore opposites.
Taking total variation, and then Cauchy–Schwarz on the discarded
nonnegative measure of mass $1-M_\epsilon$, gives the needed
conditional, rather than merely signed-integral, estimate
$$
\int\|q_a(Y)-\mu_a(Y)\|\,d\lambda_\epsilon
\leq\int\|\mathbf Q_\epsilon-\mu_a(Y)\|
                   \,d(\mathbb P_a-\alpha_a)
\leq\sqrt{C_0}\epsilon^D\sqrt{1-M_\epsilon}
=o(\epsilon^D).
\tag{72.26}
$$

For vectors $(z_a)_{a\in\mathcal A}$ define their weighted centered
norm by
$$
\mathcal D(z)=\left(\min_{z\in\mathbb R^L}
                         \sum_a p_a\|z_a-z\|^2\right)^{1/2}.
$$
It is the norm of an orthogonal projection in a fixed weighted
Hilbert space; hence
$|\mathcal D(z)-\mathcal D(z')|
\leq(\sum_a p_a\|z_a-z'_a\|^2)^{1/2}
\leq\sum_a\sqrt{p_a}\|z_a-z'_a\|$.
Equations (72.19), (72.21), and (72.25) therefore give uniformly on
the coupled good data
$$
\epsilon^{-D}\mathcal D(q(Y))
=b\left[\operatorname{tr}\!left(
 W_\eta G_{c_\epsilon,\tau_N}(\tau)^{\mathsf T}
              G_{c_\epsilon,\tau_N}(\tau)\right)\right]^{1/2}+o(1)
\geq b\sqrt{B_\eta}-o(1).
\tag{72.27}
$$
The error bound is absolute even when $\tau$ is unbounded: use the
norm's Lipschitz property on the additive operator error in (72.19).
The last inequality uses the continuous, uniformly coercive minima
from §72.4 and $\tau_N\to b_\alpha$.

Give prior label $A=a$ probability $p_a$. Relative to a common
dominating data measure write $f_a=dP_a/d\nu$ and
$l=d\lambda_\epsilon/d\nu$. Pointwise $f_a\geq l$.
The integrated between-label posterior covariance trace equals
$$
B_\epsilon^{\rm between}
=\int\min_z\sum_a p_af_a(Y)\|\mu_a(Y)-z\|^2\,d\nu(Y)
\geq\int\mathcal D(\mu(Y))^2\,d\lambda_\epsilon.
\tag{72.28}
$$
By (72.26) and finiteness of $\mathcal A$, the integrals of
$\mathcal D(\mu)$ and $\mathcal D(q)$ differ by $o(\epsilon^D)$.
Integrating (72.27) and applying Cauchy–Schwarz to the nonnegative
function $\mathcal D(\mu)$ gives
$$
\liminf_{\epsilon\downarrow0}
\epsilon^{-2D} B_\epsilon^{\rm between}\geq R^2 B_\eta.
\tag{72.29}
$$
If $B_\eta=0$, the same assertion follows from nonnegativity;
otherwise the lower bound for its integral is eventually positive
and its square divided by $M_\epsilon$ proves (72.29).

### 72.6. Within-prior physical Gaussian information and addition

Suppose $\kappa>0$, so $\sigma_\epsilon>0$ eventually. Use the
deterministic directions $d_k^{\rm par}=\epsilon^{-k}u_k$ from
(72.12), $1\leq k\leq N$. The physical mean derivative row is
$$
v_\epsilon(s)_k=e^{-s}
        ((e^{-\epsilon s}-1)/\epsilon)^k,\qquad
|v_\epsilon(s)_k|\leq e^{-s}s^k\quad(s>0).
\tag{72.30}
$$
This global bound controls all bad-history ages. For each fixed
prior label $a$, its joint prior–likelihood score has covariance
$$
I_a=J_a+\sigma_\epsilon^{-2}
           \mathbb E_a\sum_{i=1}^N
                    v_\epsilon(s_i)^{\mathsf T}v_\epsilon(s_i),
\qquad \|J_a\|\leq C h^{-2}\epsilon^{-2N}.
\tag{72.31}
$$
To justify this for arbitrary Borel causality, write the conditional
reply density, given the seed, as a product of sequential Gaussian
densities. At fixed recorded replies the action $s_i$ is fixed when
differentiating in the input. Only the physical mean is differentiated.
The likelihood-score increments have conditional mean zero, so their
cross covariances and their cross covariance with the prior score
vanish by martingale orthogonality. The prior information bound follows
from (72.22) and its finite directional Fisher information.

The good-event probability tends to one under every $\pi_a$.
Uniform node localization and (72.30) give
$$
\sigma_\epsilon^2 I_a\longrightarrow T^{\mathsf T}T,
\qquad T_{ik}=e^{-r_i/\alpha}(-r_i/\alpha)^k.
\tag{72.32}
$$
Indeed $\sigma_\epsilon^2\|J_a\|
=O(h^{-2}\epsilon^{2D-2N})=o(1)$. The matrix $T$ is invertible
because its positive nodes are distinct. For every target label
$\ell$ the directional target derivative vector tends by (72.12) to
$$
u_{\alpha,k}=(-1)^k k!/\alpha^{k+1},\quad1\leq k\leq N.
$$
Integration by parts against the compactly supported prior gives,
for any square-integrable estimator of that coordinate, error–score
covariance $u_{\ell,\epsilon}$ (up to an irrelevant common sign).
There is no boundary term. Apply the vector Cauchy–Schwarz information
inequality to the posterior mean under $\pi_a$ to obtain
$$
\mathbb E_a\operatorname{Var}(Q_\ell\mid Y,A=a)
\geq u_{\ell,\epsilon}^{\mathsf T}I_a^{-1}u_{\ell,\epsilon}
=\sigma_\epsilon^2
  \{u_\alpha^{\mathsf T}(T^{\mathsf T}T)^{-1}u_\alpha+o(1)\}
=\sigma_\epsilon^2(V_\alpha+o(1)).
\tag{72.33}
$$
The final identity solves $T^{\mathsf T}z=u_\alpha$ by Radau
exactness: $z_i=\omega_i^0e^{r_i/\alpha}/\alpha$.
All labels here belong to two fixed finite sets, so summing (72.33)
over $\ell$ and averaging over $a$ preserves the $o(1)$ error.
No independence of errors in different estimated targets is asserted
or needed for a covariance trace.

For this very same prior mixture the exact conditional covariance
decomposition is
$$
\mathbb E\operatorname{tr}\operatorname{Cov}(\mathbf Q_\epsilon\mid Y)
=\sum_a p_a\mathbb E_a
       \operatorname{tr}\operatorname{Cov}(\mathbf Q_\epsilon\mid Y,A=a)
 +B_\epsilon^{\rm between}.
\tag{72.34}
$$
Its left side is bounded above by the policy's worst-input risk.
Adding (72.29) and (72.33) in (72.34), and only then letting the
fixed $\eta$ decrease to zero, proves the lower bound in (72.3).
When $\kappa=0$, (72.15)–(72.29) remain valid, including at zero
measurement variance; nonnegativity of the within-prior term suffices.

For precise minimax quantifiers, along any sequence $\epsilon\downarrow0$
choose policies within $\epsilon^{2D+1}$ of the infimum. The upper
bound makes their scaled risks bounded. For each fixed $\eta$, the
same $2(N+1)$ physical priors, defined by (72.21)–(72.22), apply to
all these policies. The proof may construct couplings using a policy's
histories, but never chooses its true input after observing a seed.
Taking the liminf for that sequence and then $\eta\downarrow0$
proves the asserted minimax limit without assuming a minimizing policy.

### 72.7. Duplicated targets and the check against §71

Every label contributes one squared-error coordinate. Thus identical
shifts give identical rows in (72.2), counted with their multiplicity;
they do not give extra physical observations. If all $c_\ell=0$,
every row is the same. Put $C_N=\operatorname{coeff}(1-X)^D$.
The single-row minimum is achieved by
$g=b_\alpha C_N/\|C_N\|^2$, since the only fixed pairing is
$\langle g,C_N\rangle=b_\alpha$, and the other pairings are free.
Consequently
$$
B_{N,L}(0,\ldots,0)
=\frac{L b_\alpha^2}{\binom{2D}{D}}.
\tag{72.35}
$$
This includes shifts which are distinct at positive $\epsilon$ but
merge with $c_\ell=0$, without any additional convergence-rate
assumption. At $L=1$, $\alpha=1$, it recovers §69.

For $N=1,L=2$, write $c_2=c\geq0$. The vectors
$$
e_0=C_1/\sqrt{20},\qquad e_1=C_0-C_1/2
$$
are orthonormal, as in (71.2). Here $b_\alpha=2/\alpha^4$.
Writing $s=t_0-b_\alpha/2$, the two rows in this basis are
$$
g_1=(b_\alpha/\sqrt{20},s),\qquad
g_2=(b_\alpha/\sqrt{20},s-cb_\alpha).
$$
For every $s$, evaluation on $e_0$ gives squared norm
$b_\alpha^2/10$, and evaluation on $e_1$ gives
$s^2+(s-cb_\alpha)^2\geq c^2b_\alpha^2/2$.
At $s=cb_\alpha/2$ the two columns are orthogonal, so both lower
bounds are attained jointly in their maximum. Therefore
$$
B_{1,2}(0,c)=\frac{2}{\alpha^8}\max\{1/5,c^2\},\qquad
2V_\alpha=\frac{e^{4/\alpha}}{2\alpha^2}.
$$
Substitution in (72.3) is exactly (71.1), including $c=0$ and the
tie $c=1/\sqrt5$. In this case (72.8) gives
$$
y_\epsilon=\frac2{\alpha+2\epsilon}
             -\epsilon\,t_0/m_1(\epsilon),\qquad
t_0=(1+c)/\alpha^4,
$$
which has the same first-order tuning as (71.4). Both constructions
use actual positive finite physical ages. The result is for arbitrary
fixed finite $N,L$ and finite $\kappa$; it makes no uniform-in-budget
or growing-label assertion. $\square$

**Corollary 72.2 (One read and an arbitrary shift cluster).** For $N=1$, let $\bar c=L^{-1}\sum_{\ell=1}^L c_\ell$. The exact coefficient in Theorem 72.1 is

$$
\frac{R^2}{\alpha^8}\max\left\{\frac L5,4\sum_{\ell=1}^L(c_\ell-\bar c)^2\right\}
+\frac{L\kappa^2e^{4/\alpha}}{4\alpha^2}.
$$

*Proof.* In the orthonormal basis of §71 the first column of the bias matrix is $\alpha^{-4}/\sqrt5$ times the all-ones vector. Its second column has entries $t_0-b_\alpha/2-c_\ell b_\alpha$ with $b_\alpha=2/\alpha^4$. Its squared operator norm is bounded below by the squared norm of its first column and by the minimum squared norm of its second column. The choice $t_0=b_\alpha(\bar c+1/2)$ centers the second column and makes the columns orthogonal, attaining the maximum of these two lower bounds. The positive Radau node $2/\alpha$ and weight $1/(2\alpha)$ give the noise term. $\square$

## 追加锚（本行以下为增补区）

## 73. Exact all-degree heat ambiguity with arbitrary cyclic torsion and CSS distances

This appendix extends the common-positive-graph phenomenon of §66 without
changing its statements or bytes. Its construction is derived here from a
binary moment identity and actual oriented edge boundaries. In particular,
it does not identify a discrete cellular Hodge operator with a continuum
metric-graph operator. All cells have unit mass, and all physical graph
edges have unit positive conductance and length.

**Theorem 73.1 (Arbitrary cyclic torsion behind the same heat data).** For
every integer $m\geq2$, there are finite connected regular polygonal CW
complexes $A_m,B_m$ on one labeled simple graph of maximum degree four,
with identical cell counts, such that their degree-zero and degree-one
cellular Hodge matrices agree entry by entry, and their degree-two spectra
and all graded heat traces agree. Nevertheless,
$$
H_1(A_m;\mathbb Z)\cong\mathbb Z/m,\qquad H_1(B_m;\mathbb Z)=0.
$$
More precisely, put $d=m+1$. There are $3d+1$ vertices, $4d+1$ edges and
$2m+1$ faces, each face of length $2d+1$. Both complexes have
$H_0\cong\mathbb Z$, $H_2\cong\mathbb Z^{m-1}$ and real Hodge index $m$.
The Smith factors of the boundary map into the integral cycle lattice
are $1$ repeated $d$ times followed by $m$ for $A_m$, and $d+1$ unit
factors for $B_m$. For every prime $p$ and $k\geq1$, with
$R=\mathbb Z/p^k$, their cellular homology satisfies
$$
H_1(A_m;R)\cong R/mR\cong\mathbb Z/p^{\min(v_p(m),k)},
\qquad H_1(B_m;R)=0.
\tag{73.1}
$$
The cyclic group of order one means the zero group.

*Proof.* Take vertices $v_0,\ldots,v_d$. Between $v_{i-1}$ and $v_i$
put two paths of length two with private interior vertices, called the
baseline and alternate paths. Orient their edges forward. Add the
return edge $v_d\to v_0$. The graph is simple; its interior stage
endpoints have degree four, its two end endpoints degree three, and
all subdivision vertices degree two. Let $c$ be the cycle following
all baseline paths and the return edge. Let $b_i$ be the alternate
path minus the baseline path at stage $i$.

Delete the return edge and the first alternate edge at every stage.
The remaining graph is a spanning tree: the baseline chain connects
all endpoints, and each alternate interior vertex is a leaf. The
coefficients of $c,b_1,\ldots,b_d$ on the deleted chords form the
identity matrix. Every integral flow is determined by its chord
coefficients, since a flow supported on a tree is zero by pruning
leaves. Thus these cycles are a $\mathbb Z$-basis of $\ker B_1$.
The same argument holds over every coefficient ring.

For $x\in\{0,1\}^d$ attach a disc with oriented boundary
$$
f_x=c+\sum_{i=1}^d x_i b_i.
\tag{73.2}
$$
This chooses one of the two forward paths at each stage and then the
return edge, so it is an injectively attached simple polygon of length
$2d+1$. Repetition of a boundary for distinct discs is allowed in a
regular CW complex: each individual closed disc is embedded, even
when two distinct face closures share their entire boundary. No
simplicial or stronger face-intersection condition is asserted.

The multiset of face patterns in $A_m$ is $m$ copies of $0$ and one
copy of $\mathbf1-e_i$ for every $i=1,\ldots,d$. In $B_m$ it is one
copy of $0$, one copy of every $e_i$, and $m-1$ copies of $\mathbf1$.
Both multisets have $n=2m+1$ members. In each multiset, for every $i$
and every distinct $i,j$,
$$
\sum_x x_i=\sum_x x_i^2=m,\qquad
\sum_x x_i x_j=m-1.
$$
Indeed the corresponding counts in $A_m$ are $d-1$ and $d-2$; in
$B_m$ they are $1+(m-1)$ and $m-1$. Therefore, writing $J_d$ for the
all-ones matrix, the common feature Gram matrix is exactly
$$
G_m=\sum_x\begin{pmatrix}1\\x\end{pmatrix}
             \begin{pmatrix}1&x^{\mathsf T}\end{pmatrix}
=\begin{pmatrix}
2m+1&m\mathbf1^{\mathsf T}\\
m\mathbf1&I_d+(m-1)J_d
\end{pmatrix}.
\tag{73.3}
$$
The lower-right diagonal is $m$ and its off-diagonal entries are
$m-1$. This explicit block corrects the displayed shorthand in the
external review, whose accompanying entry counts were correct.

Let $T$ be the actual edge matrix with columns $c,b_1,\ldots,b_d$,
and let $C_A,C_B$ have columns $(1,x)$. The literal face matrices are
$B_{2,A}=TC_A$ and $B_{2,B}=TC_B$, so
$$
B_{2,A}B_{2,A}^{\mathsf T}=TG_mT^{\mathsf T}
=B_{2,B}B_{2,B}^{\mathsf T}.
\tag{73.4}
$$
Consequently $L_0=B_1B_1^{\mathsf T}$ and
$L_1=B_1^{\mathsf T}B_1+B_2B_2^{\mathsf T}$ agree on the full common
vertex and edge bases. For $L_2=B_2^{\mathsf T}B_2$, the nonzero
spectra are the nonzero spectra of the common matrix (73.4), including
multiplicity. The equal number of faces also makes the zero
multiplicities equal. Thus $\operatorname{tr}(e^{-tL_j})$ agrees for
every $t>0$ and $j=0,1,2$, and so does their alternating sum.

The zero-pattern face generates $c$ in both models. After subtracting
it from the other face columns, the remaining $b$-coordinate image
in $A_m$ is generated by the columns of $K=J_d-I_d$. Column
differences give all $e_i-e_j$, and every column has coordinate sum
$m$. Hence the image is exactly
$$
\{z\in\mathbb Z^d:\textstyle\sum_i z_i\in m\mathbb Z\}.
\tag{73.5}
$$
For completeness this argument works over any commutative ring $R$:
$\sum_i(Kv)_i=m\sum_i v_i$, and if $\sum_i z_i=mt$, then
$v=t\mathbf1-z$ satisfies $Kv=z$, since $d=m+1$.
The coordinate sum therefore identifies the cokernel with $R/mR$.
In $B_m$, the columns $c,c+b_1,\ldots,c+b_d$ generate the entire
cycle module. Taking $R=\mathbb Z$ gives the integral assertions and
Smith factors; taking $R=\mathbb Z/p^k$ gives (73.1) directly, without
using a Hodge decomposition in finite characteristic. The full
integer face rank is $d+1=m+2$, so its kernel has free rank $m-1$.
The Euler characteristic is $(3d+1)-(4d+1)+(2m+1)=m$.
As an additional check, the lower-right block in (73.3) has eigenvalues
$1$ on $\mathbf1^\perp$ and $m^2$ on $\mathbf1$; its Schur complement
is $m$, giving $\det G_m=m^3$. $\square$

**Theorem 73.2 (Exact CSS support distances).** Over $\mathbb F_p$,
use the oriented edge CSS code with vertex checks $B_1$ and face
checks $B_2^{\mathsf T}$; the commutation relation is $B_1B_2=0$.
When $p\mid m$, $A_m$ encodes one qudit and has exact distances
$$
d_Z=4,\qquad d_X=d=m+1,\qquad d_{\rm code}=\min\{4,m+1\}.
\tag{73.6}
$$
The smallest edge erasure correctable in $B_m$ and uncorrectable in
$A_m$ has this same size, including $m=2$. The code for $B_m$
encodes zero qudits; when $p\nmid m$ both codes encode zero qudits.

*Proof.* Logical $Z$ classes are $\ker B_1/\operatorname{im}B_2$.
For $A_m$ at $p\mid m$, (73.5) sends every $b_i$ to the same nonzero
generator and $c$ to zero. Each $b_i$ has four-edge support, giving
$d_Z\leq4$. Any nonzero flow on a finite graph has a cycle in its
support: a support forest has a leaf at which the nonzero incident
coefficient cannot have zero boundary. A simple cycle contained in
one stage is its four-edge diamond. Every other simple cycle must
use the return edge and one length-two path at all $d$ stages,
hence has length $2d+1$. The graph has girth four, proving $d_Z=4$.

Logical $X$ classes are $\ker B_2^{\mathsf T}/\operatorname{im}B_1^{\mathsf T}$.
The evaluation pairing with homology is perfect over $\mathbb F_p$:
a cochain zero on every cycle is a vertex coboundary by integration
along the spanning tree. Thus a nontrivial $X$ class pairs nontrivially
with every $b_i$, as their classes are the same generator. The $d$
diamonds have disjoint edge supports, so such a cochain uses at least
one edge in every stage. Conversely place coefficient one on the
first forward alternate edge of every stage and zero on all other
edges. This cochain pairs to zero with $c$ and to one with every
$b_i$. Every $A_m$ face has either zero or $m$ alternate paths, so
the cochain annihilates all faces modulo $p$ and has weight exactly
$d$. This proves the $X$ assertion.

For a CSS code, an edge erasure is correctable exactly when its
support contains neither a nontrivial logical $X$ nor a nontrivial
logical $Z$. Indeed a supported commuting Pauli has independent
$X$ and $Z$ components satisfying these two conditions; if both
classes vanish it is a stabilizer. Equivalently every supported
operator compresses to a scalar on the code, by expanding in the
Pauli basis. Thus the minimum uncorrectable support is (73.6).
For a one-dimensional code space every operator compresses to a
scalar, so every erasure is correctable in $B_m$. The assertion is
about recovery of encoded information, not recovery of an arbitrary
physical state. The zero-logical statements follow from (73.1).
$\square$

**Theorem 73.3 (Distinct-boundary parity-tag realization).** The same
cyclic ambiguity, identical lower-degree matrices and all graded
heat traces, as well as the exact distances (73.6), can be realized
with no repeated polygon boundary within either model. Set
$$
q=\lceil\log_2(4m)\rceil,\quad D=d+3q,\quad
N=4(2m+1)4^q.
\tag{73.7}
$$
The common graph has $3D+1$ vertices and $4D+1$ edges, maximum
degree four, and $N$ faces of length $2D+1$ in either model.
Their integral $H_1$ groups remain $\mathbb Z/m$ and zero;
both have $H_2\cong\mathbb Z^{N-D-1}$ and index $N-D$.

*Proof.* First multiply every old multiplicity by four. Append
$3q$ diamond stages before the return edge, and split their bits
into $q$ triples. A tag $z\in\{0,1\}^{3q}$ has syndrome
$\sigma(z)\in\{0,1\}^q$, the parity of each triple. Each syndrome
fibre has exactly $4^q$ elements. For a main pattern $x$ of scaled
multiplicity $M_x$, choose $M_x$ distinct syndromes and include all
tags in those fibres, once each, as faces $(x,z)$. This is possible
because $M_x\leq4m\leq2^q$.

At $x=0$ in $A_m$, and $x=\mathbf1$ in $B_m$, require the chosen
syndromes to include zero and all $q$ unit vectors. These patterns
have scaled multiplicities $4m$ and $4(m-1)$ respectively, and
$q+1\leq4(m-1)$: at $m=2$ equality holds, while $q$ rises by at most
one when $m$ increases by one and the right side rises by four.
There are no duplicates because different main patterns or different
tag fibres are disjoint, and every tag within a fibre is used once.

Within a parity-constrained triple, every bit is fair and every two
distinct bits are independent fair bits; one prescribed bit pair
has a unique completion for either parity. Different triples are
independent within a fixed syndrome. Thus, in every syndrome fibre,
the count, each tag-bit sum, and each distinct tag-pair product sum
are $4^q$, $4^q/2$, and $4^q/4$, independent of syndrome. All old
moments are multiplied by $4\cdot4^q$; each mixed old/tag moment is
one half of the corresponding new old-bit sum. Hence the full
feature Gram matrices still agree. Applying the actual enlarged
edge matrix $T$ proves (73.4) for the enlarged graphs. Equal face
counts give the degree-two spectral and heat-trace equality.

Let $L'$ be the new integer boundary lattice in the basis
$c,b_1,\ldots,b_d,t_1,\ldots,t_{3q}$. Its projection onto the old
coordinates is exactly the old lattice $L$: every old pattern is
still represented, and scaling its number of copies changes no
generating span. At the special main pattern, both the zero tag and
every tag with a single one are included by the required syndromes.
Subtracting its zero-tag boundary from each single-one boundary
produces every $t_j$. Therefore $0\oplus\mathbb Z^{3q}\subset L'$,
and the projected equality implies
$$
L'=L\oplus\mathbb Z^{3q}.
\tag{73.8}
$$
This proves the integral and arbitrary-ring quotient assertions;
the face rank is $D+1$ and gives the stated free kernel rank.

For $p\mid m$, old diamond classes remain the same nonzero generator,
while tag diamonds are boundaries by (73.8). The graph still has
girth four, and an old diamond attains $d_Z=4$. Every nonzero
cohomology class must meet all $d$ old diamonds. The old alternate-edge
cochain, extended by zero on tags, annihilates every lifted face and
still has weight $d$, proving the exact $X$ distance. $\square$

**Corollary 73.4 (Any two finite abelian groups on a common graph).**
For any two prescribed finite abelian groups $G,H$, there are connected
regular polygonal CW complexes on the same unit positive simple graph
of maximum degree at most four, with equal cell counts, identical
$L_0,L_1$, and equal spectra in every degree, whose integral first
homology groups are respectively $G,H$. All face boundaries may be
chosen distinct within either model. For $R=\mathbb Z/p^k$ the first
homology groups are $G\otimes R$ and $H\otimes R$.

*Proof.* Express $G$ and $H$ as sums of cyclic groups of orders at
least two, with an empty list for the trivial group. For each entry
of the concatenated lists install its Theorem 73.1 gadget (or its
Theorem 73.3 distinct-boundary version). In the first model use type
$A$ on the $G$ list and type $B$ on the $H$ list; reverse these
choices in the second. Make a path with one private attachment vertex
for each gadget, and attach that gadget's initial endpoint by a new
bridge to its private path vertex. If both lists are empty, a single
vertex suffices.

Path vertices have degree at most three; each gadget endpoint had
degree three and now has degree four. The graph remains simple.
Every flow is zero on bridges, since summing its boundary on either
side of a bridge forces that bridge coefficient to vanish. Its cycle
module is thus the direct sum of gadget cycle modules over $\mathbb Z$
and over $R$, with face images supported in the respective summands.
This proves the asserted homology and its modular version.
Each block's upper edge Gram matrix is unchanged, so the common
$B_1$ gives identical global $L_0,L_1$ even though their lower terms
need not be block diagonal. The face supports of distinct gadgets
are edge disjoint; hence $L_2$ is block diagonal, and replacing $A$
by $B$ preserves each block's spectrum and dimension. The per-gadget
cell counts agree. Distinct loops within a gadget remain distinct,
and different gadgets use disjoint edges. $\square$

### 73.5. Observation scope, geometric limits, provenance and replay

The allowed observations are arbitrary entries or compressions of the
common $L_0,L_1$ and their real heat, resolvent and current responses,
together with the graded heat traces. They may also include the common
physical Kirchhoff metric graph with fixed lengths, conductances and
masses: this is literally the same graph in each pair. Integer matrix
responses, polynomial operations and inverses when defined may be
reduced modulo $p^k$ and still agree. No division by factorials in a
finite ring is presumed, and (73.1) is a cellular homology statement,
not an assertion equating modular Laplacian kernels with homology.

An adaptive deterministic or privately randomized experiment built
from precisely these common response maps, using the same noise
kernel under both models, has identical history laws by induction
on its queries. Any binary test from that data has equal-prior
error $1/2$, and randomized minimax testing error is $1/2$.
This restricted class does not supply the integral face matrix, its
image lattice, face-resolved degree-two matrix entries, arbitrary
stabilizer queries, or face-dependent twisted/local-system probes.
Theorem 73.1 asserts equality of degree-two spectra and traces, not
identity of its labeled face matrices. CSS codes are constructed
using their actual checks, not decoded from heat observations.

The degree bound four controls the one-skeleton only. In the base
family each face has length $2d+1$ and the return edge is incident
to all $2m+1$ faces (baseline and alternate stage edges have incidences
$m+1$ and $m$). In the distinct-boundary lift the return edge is
incident to all $N$ faces. Thus neither face length nor edge-to-face
incidence is uniformly bounded. No uniformly sparse CSS check family,
simplicial realization with the same operators, or external priority
claim follows. The finite abelian corollary does not concern arbitrary
nonabelian groups. The earlier §66 is retained as its own result.

The research input is [the retained derivation](../../../replay/hodge-torsion-73/author/derivation.txt).
The base and distinct-boundary lift were reviewed through an observed
GPT Pro response, task `4639694e-c2b7-4977-98a2-a022883544e8`;
[the exact review](../../../replay/hodge-torsion-73/author/oracle-review.txt)
and its task receipt are preserved with their source hashes. The review's
block shorthand was not used as a proof: (73.3) is reconstructed from
the stated counts and actual edge matrices. A separate publication-time
mathematical audit checked the all-ring quotient, distances, tag kernel,
bridge attachment and observation limitations; its audit is retained
with the replay. These are ordinary written proofs and exact arithmetic
checks, not Lean verification or frozen coverage. The literature search
reported in the review did not establish external priority, and none
is claimed here.

Run the [portable exact replay](../../../replay/hodge-torsion-73/check_exact.py)
with `python3 replay/hodge-torsion-73/check_exact.py`; it uses only the
Python standard library. Its [expected output](../../../replay/hodge-torsion-73/exact-output.json)
records actual oriented edge matrices, face regularity, Gram identities,
Smith witnesses, prime-power quotient orders, and exact CSS rank/support
checks for $m=2,3,4,5$ (exhaustive subdistance supports for $m=2,3$).
It enumerates all parity-tag faces for $m=2,3$, checking distinctness,
every first and second moment and every tag-basis lattice witness,
and constructs an actual bridged comparison for
$\mathbb Z/2\oplus\mathbb Z/4$ versus $\mathbb Z/3\oplus\mathbb Z/2$.
The symbolic part verifies the scalar count identities in $\mathbb Z[m]$
and the exact three-bit parity moments. The arbitrary-parameter claims
follow from the proofs above; they are not extrapolated from these
finite runs. No floating-point spectral comparison is used.

## 追加锚（本行以下为增补区）

## 74. All-time one-port flat-connection detection on the same degree-four diamonds

This appendix uses exactly the graph and polygonal complexes of §73,
including its distinct-boundary lift, for every integer $m\geq2$.
It adds an actively supplied flat unitary connection to the observation
data. The equal untwisted full lower-degree heat matrices and all graded
heat traces of §73 remain equal. No previous statement is rewritten.

**Theorem 74.1 (Exact fundamental groups, including distinct boundaries).**
For the base complexes of Theorem 73.1 and the distinct-boundary complexes
of Theorem 73.3,
$$
\pi_1(A_m)\cong C_m,\qquad \pi_1(B_m)=1.
\tag{74.1}
$$
Every original diamond represents the same generator of $C_m$, with the
alternate-minus-baseline orientation; its order is exactly $m$. Every
tag diamond is trivial in the lifted fundamental group. In a bridge-tree
assembly of Corollary 73.4 the fundamental group is the free product of
the selected $C_m$ factors. Its abelianization is the direct sum used
there, and the fundamental group itself need not be abelian.

*Proof.* Use the actual spanning tree of §73: delete the return edge and
the first alternate edge of each stage. Collapsing it gives a bouquet
with original chord generators $g_1,\ldots,g_d$, $d=m+1$, and return
generator $c$. A face pattern $x$ reads, in stage order,
$$
r_x=g_1^{x_1}\cdots g_d^{x_d}c.
\tag{74.2}
$$
These are noncommutative attaching words, not just their exponent sums.
The zero-pattern face gives $c=1$ in both base models. In $A_m$ let
$r_i=g_1\cdots\widehat{g_i}\cdots g_d$. For consecutive indices put
$P=g_1\cdots g_{i-1}$ and $S=g_{i+2}\cdots g_d$. The two relations
$Pg_{i+1}S=1$ and $Pg_iS=1$ imply $g_{i+1}=g_i$ by cancellation.
Thus all generators equal $g$, and every remaining relation is $g^m=1$.
Conversely sending every $g_i$ to the generator of $C_m$ and $c$ to one
satisfies every attaching word. Together with the surjection from
$\langle g\mid g^m\rangle$ this gives inverse maps, proving both the
presentation and exact order. In $B_m$, the zero and singleton faces give
$c=g_i=1$; the all-one faces add no generator.

In the lift append tag generators $t_1,\ldots,t_{3q}$ before $c$ in
(74.2). At the special repeated old pattern specified in Theorem 73.3,
both zero tag and each single-one tag occur. Their words are $Pc$ and
$Pt_jc$ with the identical old prefix $P$. Cancelling these two relations
forces $t_j=1$, without commuting any letters. After eliminating all
tags, the remaining relators are exactly the old relators, possibly
repeated, since every old pattern occurs. Scaling multiplicities did not
replace any relator by its fourth power. This proves (74.1) in the lift.

Contract the connecting tree in a bridge assembly. The gadget subcomplexes
then meet at a point, so their presentations have disjoint generators
and relators. This is their free product. Abelianization recovers the
direct sum; bridges create no additional generator. $\square$

**Theorem 74.2 (Positive walk comparison and exact fourth-order port).**
Fix either isolated $A_m$ or $B_m$ above, a finite fibre rank $f\geq1$,
and a flat $U(f)$ connection. Flat means identity holonomy around every
attached polygon, with reverse edge transport the unitary inverse.
Let $v$ be either private interior vertex of any original diamond.
Let $U$ be its oriented holonomy, based at $v$, and write $L_U=D-A_U$
for the ordinary unit-weight graph connection vertex Laplacian. Here
$D(x,x)=\deg(x)I_f$ and $A_U(y,x)$ is transport along $x\to y$.
Let $L_0$ be the scalar graph Laplacian and define
$$
H_v(t)=f(e^{-tL_0})_{vv}
       -\operatorname{Re}\operatorname{tr}(e^{-tL_U})_{vv}.
\tag{74.3}
$$
For every $t>0$,
$$
H_v(t)\geq e^{-4t}\frac{t^4}{12}
                  (f-\operatorname{Re}\operatorname{tr}U),\qquad
\lim_{t\downarrow0}\frac{H_v(t)}{t^4}
       =\frac{f-\operatorname{Re}\operatorname{tr}U}{12}.
\tag{74.4}
$$
In an isolated $A_m$ the following are equivalent: $U=I_f$; the entire
representation is trivial; $H_v(t)=0$ for some $t>0$; $H_v(t)=0$ for
every $t>0$. In an isolated $B_m$ every flat connection has $H_v=0$.

*Proof.* Gauge every spanning-tree edge to identity. The remaining
transports are precisely a representation of the presentation (74.2),
and conversely any such representation gives a flat connection on the
actual graph. Vertex gauge transforms conjugate the diagonal heat block
at $v$ and do not change its trace. Thus (74.1) gives one generator $U$
with $U^m=I_f$ in $A_m$, and trivial holonomy in $B_m$. A private-vertex
diamond holonomy is conjugate to this generator or its inverse; both
have the same real trace. The tag relations have already killed every
tag generator.

Set $M_U=4I-L_U$. Its hold at $x$ has scalar weight $4-\deg(x)\geq0$;
an edge step has weight one and its directed unitary transport. Every
closed step walk $w$ of length $j$ based at $v$ contributes its ordered
holonomy times the nonnegative scalar weight
$a(w)=\prod_{\text{holds at }x}(4-\deg(x))$. Use the same walks and
weights for $M_0=4I-L_0$. Then
$$
H_v(t)=e^{-4t}\sum_{j=0}^{\infty}\frac{t^j}{j!}
 \sum_{w:v\to v,\ |w|=j}a(w)
 \bigl(f-\operatorname{Re}\operatorname{tr}\operatorname{Hol}(w)\bigr).
\tag{74.5}
$$
Every summand is nonnegative: the eigenvalues of a unitary matrix have
real parts at most one. This comparison uses one common graph and tree
gauge, not signs of the holds in the unshifted expansion of $-L_U$.

For completeness, the quadratic form is
$\sum_{\{x,y\}}\|s_y-U_{yx}s_x\|^2$, so $0\leq L_U\leq8I$ and
$\|M_U\|\leq4$; the scalar analogue holds as well. Also the scalar row
sums of $M_0$ are four. The absolute weighted walk sum at length $j$ is
therefore bounded by $2f4^j$. This proves absolute convergence of
(74.5), justifies pairing reversed walks and taking the Taylor limit,
and bounds the tail after length four by $O_f(t^5)$.

The graph is simple and triangle-free. Every simple cycle is either a
single four-edge diamond or uses the return edge and a forward path at
every stage, of length $2D+1\geq7$, where $D=d$ or $d+3q$.
The private vertex $v$ belongs to exactly one four-cycle. Remove holds
from a walk of length at most four. A repeated-vertex closed edge walk
that is not that four-cycle reduces by immediate backtrack cancellation
to the empty word: splitting at a repeated vertex leaves shorter closed
walks, and the girth is four. Its holonomy is identity. The only possible
nonidentity terms through length four are consequently the two
orientations of the chosen diamond, each with weight one and holonomy
$U,U^{-1}$. Their total deficit is
$2(f-\operatorname{Re}\operatorname{tr}U)$. Dividing by $4!=24$
gives (74.4), and keeping those two positive summands gives its all-time
lower bound. If $U=I_f$, Theorem 74.1 kills every generator, making every
walk holonomy trivial. If $U\ne I_f$, its trace deficit is positive,
so (74.4) is strict at every positive time. $\square$

**Corollary 74.3 (Sharp finite-order gap and minimum fibre rank).**
On either isolated version of $A_m$, a nonidentity flat source satisfies
$$
\begin{aligned}
f-\operatorname{Re}\operatorname{tr}U
 &\geq\delta_m:=1-\cos(2\pi/m)\geq 8/m^2,\\
H_v(t)&\geq e^{-4t}t^4\delta_m/12
       \geq \frac{2e^{-4t}t^4}{3m^2}\quad(t>0).
\end{aligned}
\tag{74.6}
$$
For the normalized one-port return $y_U(t)=f^{-1}\operatorname{tr}
(e^{-tL_U})_{vv}$, the separation from the known scalar return is at
least $g_t=e^{-4t}t^4\delta_m/(12f)$ at every fixed positive time. Declare
the source trivial precisely when
$y_U(t)>(e^{-tL_0})_{vv}-g_t/2$. One such exact scalar reading decides
trivial versus nontrivial holonomy on the isolated gadget. Rank one
suffices and is the minimum positive fibre
rank. For every fixed rank $f$, the minimal leading deficit is exactly
$\delta_m/12$, attained by $U=\operatorname{diag}
(e^{2\pi i/m},1,\ldots,1)$. This representation has exact order $m$.

*Proof.* Since $U^m=I_f$, its eigenvalues are $m$th roots of unity. A
nonidentity eigenvalue has deficit at least $\delta_m$, and all other
eigenvalue deficits are nonnegative. Moreover
$\delta_m=2\sin^2(\pi/m)\geq8/m^2$ by concavity of sine on
$[0,\pi/2]$. Equation (74.4) proves the claims and the attaining example.
The power four is exact since its leading coefficient is positive; the
all-time lower bound itself need not be an equality at positive time.
Both the trivial source and this nontrivial source occur on the same
$A_m$, so zero queries cannot decide between them, including for private
randomized policies required to be correct almost surely on every fixed
source. Thus the exact noiseless scalar query cap is one. For $m>2$,
a primitive line character and its conjugate have distinct oriented
phases but the same scalar returns at all vertices and times: their
Laplacians are complex conjugates and diagonal scalar heat entries are
real. Thus this identity decision does not in general recover the
oriented phase.
$\square$

**Proposition 74.4 (Bridge locality and its precise zero-test boundary).**
In a bridge-tree assembly of §73, (74.5) and the local coefficient (74.4)
still hold at a private original-diamond vertex. That coefficient detects
only its local generator. However $H_v(t)=0$ at any positive time is
equivalent to triviality of the entire connected assembly's holonomy
representation. In particular a trivial local generator does not imply
zero return deficit when a remote factor is active.

*Proof.* The common graph still has degree at most four, and bridges
belong to no cycle. The local four-cycle argument is unchanged. If a
remote based loop has nonidentity holonomy, join $v$ to it by an edge
path and return along the reversed path. This is a finite closed walk
at $v$ with conjugate nonidentity holonomy and edge weight one. Its term
in (74.5) is strictly positive for every $t>0$. Conversely a trivial
representation makes every term zero. With all remote factors trivial,
the isolated local zero criterion is recovered. There is no assertion
that a one-port all-time zero test isolates one factor against arbitrary
remote sources, or that the global fundamental group is the finite
abelian homology group. $\square$

### 74.5. Prior detector, observation scope, provenance and replay

The earlier detector is [Smith/CSS Theory §30](SMITH_CSS_PERMUTATION_COCYCLE_OBSTRUCTION.md#30-torsion-logical-flux-from-one-scalar-heat-return),
published in [PR #955](https://github.com/the-omega-institute/trureturing-source-theories/pull/955)
and requested in [#1862](https://github.com/the-omega-institute/trureturing-requests/issues/1862).
It uses a marked three-edge circle in a triangulated cylinder, a cubic
local coefficient and a short-time remainder separator, allowing remote
nontrivial flat sources even in its local zero sector. Here the exact
cyclic presentation, four-edge private diamond and nonnegative shifted
walk comparison give an all-time separator on the very complexes with
identical untwisted lower heat and all graded traces in §73. Its
distinct-boundary lift is included, without changing its positive graph.
Proposition 74.4 records why the isolated criterion has a different remote
source qualification from that earlier short-time theorem.

The added observable is the scalar trace return for an actively supplied
connection known to be flat on the chosen complex. For example the
primitive character of $A_m$ is not a flat connection on $B_m$.
Under that flatness promise a positive deficit excludes isolated $B_m$;
both models admit the zero-deficit trivial source.
This requires extra connection/flatness access beyond §73's untwisted
oracle; no identical-data test is claimed within that oracle. Degree-two
traces here remain the untwisted ones of §73. The connection operator is
the finite graph vertex Laplacian. No fourth-time derivative or Taylor
coefficient for a metric-cable heat kernel is asserted. Face lengths
and edge-face incidence continue to grow as in §73.

The author input is retained verbatim as
[flat-connection-transfer.txt](../../../replay/hodge-connection-74/author/flat-connection-transfer.txt),
from the same research wave as §73. The present publication audit
reconstructed the noncommutative cancellation and walk argument, checked
the prior detector at its current source, and made explicit the fixed
rank attaining example and global bridge zero criterion. It also uses
the sharper $\|4I-L_U\|\leq4$ bound; the input's bound eight suffices.
No flaw requiring a correction of §73 or of the input's scoped theorem
was found. Fundamental-group presentations, tree gauge and unitary walk
comparison are standard ingredients proved here in the required form;
no literature-wide priority or new external review is claimed.

Run the standard-library [exact replay](../../../replay/hodge-connection-74/check_exact.py)
with `python3 replay/hodge-connection-74/check_exact.py`.
It verifies source-section and author hashes, actual graph/tree words,
free-word cancellation witnesses, nonnegative shifted-walk weights and
signed unshifted coefficients for representative $m$, both private paths,
and the distinct-boundary lift. It checks the exact group-ring
fourth-order coefficient and a bridge example with zero local fourth
coefficient but a later remote contribution. The arbitrary-$m$,
all-rank and all-time claims follow from the complete proofs above,
not numerical heat samples or extrapolation from finite replay.
No Lean/kernel verification or frozen coverage is claimed.

## 追加锚（本行以下为增补区）

## 75. Sharp cyclic holonomy inversion from exact heat on the same diamonds

This appendix keeps the literal isolated complexes, unit graph weights,
degree bound four and flatness convention of §§73–74, including the
distinct-boundary tag lift. Put $d=m+1$, let $D=d$ or $d+3q$ be the
number of stages there, and fix either private vertex $v$ of an original
diamond. Tree gauge identifies every flat $U(f)$ assignment with one
matrix $U^m=I_f$ on all original chords; tags and the return chord are
identity. Write $\zeta=e^{2\pi i/m}$, let $n_k$ be the multiplicity of
$\zeta^k$, and set
$$
F_x(t)=\operatorname{tr}(e^{-tL_U})_{xx},\qquad
A_r=\operatorname{Re}\operatorname{tr}U^r,\qquad
C_r=\operatorname{Im}\operatorname{tr}U^r .
\tag{75.1}
$$
These diagonal traces are real. The rank $f$ is known; no connection on
the unfilled free-group graph or remotely active bridge assembly is
silently included in the cyclic promise.

**Theorem 75.1 (Exact paired spectrum and its sharp integral derivative bound).**
For every $m\geq2$ and finite $f\geq1$, the function $F_v$ determines
exactly $n_0$, $n_{m/2}$ when $m$ is even, and
$b_k=n_k+n_{m-k}$ for $1\leq k<m/2$.
Equality of this one function is equivalent to equality of those data;
it then implies equality of all labelled scalar diagonal heat functions
and of the complete connection-Laplacian spectra. If $p$ is the least
prime divisor of $m$, derivatives at zero through order $4m/p$ suffice.
This derivative order is sharp uniformly over finite fibre ranks using
actual integral multiplicities of two representations of the same rank.

*Proof.* For a closed step walk in $M_U=4I-L_U$, let $\ell$ be its
signed return-edge flow and $k_i$ its diamond cycle coordinates in
the integral basis of §73. Its holonomy is $U^r$, with
$r=\sum_{i=1}^d k_i$ before reduction modulo $m$. Traversals dominate
absolute net edge flows, so a walk of length $j$, including holds, obeys
$$
j\geq |\ell|+
  2\sum_{i=1}^D\bigl(|k_i|+|\ell-k_i|\bigr).
\tag{75.2}
$$
Thus $\ell\ne0$ requires $j\geq2D+1$. For $\ell=0$ the bound is
$j\geq4\sum_i|k_i|\geq4|r|$. Put $s=\lfloor m/2\rfloor$.
Since $4s\leq2m<2D+1$, the integer group-ring coefficients through
order $4s$ have support $|r|\leq\lfloor j/4\rfloor$:
$$
(M_U^j)_{vv}=\sum_r w_{j,r}U^r,\quad
w_{j,r}=w_{j,-r}\geq0,\quad w_{4r,r}\geq1.
\tag{75.3}
$$
Reversal gives symmetry, and repetition of the local diamond gives the
last inequality. Consequently the known derivatives of $e^{4t}F_v(t)$
recover successively $A_1,\ldots,A_s$, since
$$
\left.\partial_t^{4r}(e^{4t}F_v(t))\right|_{t=0}
=fw_{4r,0}+2\sum_{h=1}^r w_{4r,h}A_h .
\tag{75.4}
$$
Periodicity, reflection and finite Fourier inversion recover precisely
the stated pair totals. Conversely diagonalizing $U$ decomposes the
literal graph operator into scalar character blocks $L_{\zeta^k}$.
Conjugate characters give conjugate Hermitian matrices, with identical
real diagonal returns and spectra. This proves both directions.

For the improved integral bound put $g=m/p$. Given two same-rank
representations, let $a_k\in\mathbb Z$ be their multiplicity difference.
Vanishing real moments through $g$ means that
$P(X)=\sum_{k=0}^{m-1}(a_k+a_{-k})X^k$ vanishes at
$\zeta^r$, $1\leq r\leq g$. Every nontrivial root order $n\mid m$
is reached at $r=m/n\leq g$. Rational coefficients force vanishing at
every conjugate root of that order. The common rank gives $P(1)=0$,
so $P$ vanishes at all $m$ roots and is zero. Hence (75.4) only needs
$r\leq g$. To prove sharpness take
$$
a_k=p\,\mathbf1_{\{p\mid k\}}-1,\qquad
n_k^+=\max(a_k,0),\quad n_k^-=\max(-a_k,0).
\tag{75.5}
$$
Both ranks equal $m(p-1)/p$. The character difference is zero except
at frequencies $r=hg$, $1\leq h<p$, where it is $m$.
Thus the actual heat jets agree through order $4g-1$ and differ at
order $4g$ by the positive last coefficient of (75.4). This is an
integer same-rank witness, not a real relaxation. $\square$

Multiple shortest walks can distribute the same winding over adjacent
diamonds; their coefficients add positively. The long return cycles do
cause winding collisions, but only at length $2D+1$. For a private vertex
on branch $\epsilon=0$ (baseline) or $1$ (alternate), their contribution is
$$
2^{D-d}\left[z^\epsilon(1+z)^{d-1}
             +z^{-\epsilon}(1+z^{-1})^{d-1}\right].
\tag{75.6}
$$
The binomial counts the other original branches, and tags each give two
choices. Reduction at $z^m=1$ may alias even the identity. This happens
strictly after every coefficient used above; no uniqueness of a shortest
walk or disjointness of Schur poles was assumed.

The ambiguity generally exceeds one simultaneous complex conjugation.
For every $m\geq3$, the rank-two matrices
$\operatorname{diag}(\zeta,\zeta)$ and
$\operatorname{diag}(\zeta,\bar\zeta)$ are valid order-$m$ flat sources,
are related by neither unitary conjugacy nor global conjugation, and have
the identical heat data and full spectra just proved. The recovered
object is exactly the realification: each conjugate eigencharacter pair
can be exchanged independently. At $m=2$ there is no such ambiguity.

**Theorem 75.2 (One oriented edge and the sharp remaining derivative order).**
Orient an incident edge $e=(a,b)$ along the positive original diamond
cycle, and let $T_e$ transport $a$ to $b$. The gauge-invariant complex
transfer and its imaginary part are
$$
h_e(t)=\operatorname{tr}\!\left(T_e^*(e^{-tL_U})_{ba}\right),
\qquad J_e(t)=\operatorname{Im}h_e(t).
\tag{75.7}
$$
For $m\geq3$ let $n_*=\min\{n:n\mid m,\ n\geq3\}$ and $h=m/n_*$.
Once the paired spectrum is known, derivatives of $J_e$ through order
$4h-1$ determine every $n_k$. This bound is sharp uniformly over finite
ranks, even among sources with identical paired spectra. The whole
complex function $h_e$ also determines the full class by itself.

*Proof.* Close a $j$-step path from $a$ to $b$ by $e^{-1}$.
Its length is $j+1$, so (75.2) bounds its winding by
$\lfloor(j+1)/4\rfloor$ before the return threshold. Let $v_{j,r}$
be its nonnegative integer coefficients. At $j=4r-1$, winding $+r$
would saturate (75.2), force all nonzero original circulations positive,
and forbid any edge traversed against its net flow. The final $e^{-1}$
makes this impossible. Repeated negative traversal of the local diamond
gives winding $-r$, so
$$
v_{4r-1,r}=0,\qquad v_{4r-1,-r}\geq1,\qquad
\left.\partial_t^j(e^{4t}J_e(t))\right|_0
=\sum_{r\geq1}(v_{j,r}-v_{j,-r})C_r .
\tag{75.8}
$$
This triangular system recovers the odd moments. In particular
$J_e(t)=-t^3 C_1/6+O(t^4)$. Given equal pair totals, the integer
multiplicity difference satisfies $a_{-k}=-a_k$. Its character values
are purely imaginary and vanish automatically at root orders one and
two. The rational polynomial $\sum a_kX^k$ and cyclotomic conjugacy
therefore only require moments $r=m/n\leq h$, $n\mid m$, $n\geq3$.
This proves sufficiency. For the complex function itself, at order
$4r-1$ the only new term is a nonzero multiple of
$\operatorname{tr}U^{-r}$; induction through $\lfloor m/2\rfloor$,
conjugation and Fourier inversion recover the full character.

For sharpness use the integer Ramanujan sum
$$
R_n(k)=\sum_{\substack{u\bmod n\\(u,n)=1}}e^{2\pi iuk/n}
      =\sum_{d\mid(n,k)}d\,\mu(n/d),\qquad
a_k=R_{n_*}(k-1)-R_{n_*}(k+1).
\tag{75.9}
$$
These $a_k$ are odd, nonzero and have sum zero. Their $m$-point
Fourier transform is supported exactly at frequencies of order $n_*$:
the shifts multiply each primitive component by a nonzero difference
of conjugate roots. The first positive frequency is $h=m/n_*$.
Splitting $a_k$ into its positive and negative integer parts gives
actual equal-rank representations with equal pair totals. Their oriented
jets agree below $4h-1$ and differ there by (75.8). $\square$

**Theorem 75.3 (Exact algebraic-time readings and physical quadratures).**
At every fixed real algebraic $t_0>0$, one exact value $F_v(t_0)$
determines the paired spectrum, and the two real values
$F_v(t_0),J_e(t_0)$ determine the complete unitary conjugacy class.
One positive phase-coherent two-site heat return also determines the
complete class by itself at that same time. Alternatively, a single
calibrated real oriented quadrature
$\operatorname{Re}h_e(t_0)+\alpha\operatorname{Im}h_e(t_0)$ suffices
when $\alpha$ is real algebraic outside the finite real spectral
coefficient field specified below. These statements concern exact data.

*Proof.* In tree gauge each of the $m$ scalar character blocks has
algebraic entries and real algebraic eigenvalues. For each distinct
eigenvalue its spectral projector is the Lagrange polynomial in the
matrix over its distinct eigenvalues, hence has algebraic entries even
when eigenvalues have multiplicity. The edge phase is algebraic too.
Each readout is therefore a finite sum
$\sum_\lambda c_\lambda e^{-t\lambda}$ with algebraic coefficients.
For a difference of two readouts combine equal $\lambda$ first.
At algebraic $t_0\ne0$, the distinct $-t_0\lambda$ are algebraic;
Lindemann–Weierstrass makes their exponentials linearly independent
over the algebraic numbers. Equality at $t_0$ is consequently equivalent
to equality of the entire respective function. Apply Theorems 75.1–75.2.

For the positive realization define an isometric input, using a fibre
vector $\xi$ at $a$, by
$$
S_+\xi=\frac{|a\rangle\xi+i|b\rangle T_e\xi}{\sqrt2},\qquad
Q_+(t)=\operatorname{tr}\!\left(S_+^*e^{-tL_U}S_+\right)
      =\frac{F_a(t)+F_b(t)}2+J_e(t)\geq0.
\tag{75.10}
$$
These are actual coherent heat inputs on the existing edge, with no
change to its flat connection. For the whole function, new $C_r$ enters
at order $4r-1$ by (75.8), and new $A_r$ enters at order $4r$ with
positive coefficient from the diagonal returns. Subtracting known
moments gives an interleaved reconstruction. For even $m$ the last
$A_{m/2}$ is real and $C_{m/2}=0$. All required closed lengths are
less than $2D+1$, including the extra closing edge. Thus $Q_+$ is
injective as a function, and its algebraic spectral coefficients give
injectivity at every positive algebraic time by the same theorem.

For the alternative calibration, let $K$ be the finite real number field
generated by all real and imaginary spectral coefficients of the $m$
scalar functions $h_e$ on this fixed graph. It is independent of $f$,
since multiplicities are integers. Choose real algebraic $\alpha\notin K$;
for example $\alpha=2^{1/N}$ for an integer $N>[K:\mathbb Q]$ has
degree $N$ by Eisenstein. An equality of calibrated readings yields,
by Lindemann–Weierstrass, a coefficient equation $b+\alpha c=0$
at every eigenvalue, with $b,c\in K$. Hence $b=c=0$ and the whole
complex transfers agree. Theorem 75.2 now applies without a diagonal
reading. Normalizing the quadrature by $\sqrt{1+\alpha^2}$ gives an
ordinary known interference phase; the outside-field condition is
essential to this coefficient-separation argument. The simpler positive
port (75.10) needs no such calibration. $\square$

The minimal extra scalar channel after the original return is zero when
$m=2$; for a guarantee at all $m\geq3,f\geq2$, it is one.
The rank-two example proves necessity even if every labelled diagonal
return is supplied. Indeed all its diagonal fibre blocks equal
$h_{x,\zeta}(t)I_2$ in tree gauge. A single-vertex heat compression
cannot guarantee recovery; the incident-edge coherent port attains it.
Differential extraction of $J_e$ from the two preparations with phases
$+i,-i$ uses two positive measurements, since
$J_e=(Q_+-Q_-)/2$; it must not be counted as one positive reading.
With known paired data the even baseline in (75.10) is known, so one
additional $Q_+$ reading suffices. Nor does one fundamental Wilson trace
always resolve the ambiguity: at $m=6$, exponent multisets
$\{1,1,2,4\}$ and $\{1,5,2,2\}$ have equal pair totals and
trace $i\sqrt3$, are inequivalent even up to global conjugation, and
have respective second traces $-2+i\sqrt3$ and $-2-i\sqrt3$.

**Corollary 75.4 (The represented torsion and its CSS flux labels).**
The diagonal data already determine
$$
\ell=\operatorname{lcm}_{n_k>0}\frac{m}{\gcd(m,k)},
\qquad \operatorname{im}\rho\cong C_\ell,\qquad
\ker\rho=\langle g^\ell\rangle\leq C_m.
\tag{75.11}
$$
They therefore determine faithfulness and every prime-primary conductor
of this represented quotient. For a prime $p\mid m$ and the additional
promise $U^p=I$, full character recovery gives the multiplicities of the
dual CSS logical-flux labels $a\in\mathbb F_p$ from §73; diagonal
recovery gives the totals for $a$ and $-a$.

*Proof.* Replacing $k$ by $-k$ preserves its character order, proving
(75.11). Under the exponent-$p$ promise each occupied
$k=(m/p)a$ gives the character $g\mapsto e^{2\pi ia/p}$.
The source cocycle which is one on each first alternate edge and zero
elsewhere evaluates to one on every original diamond and annihilates
every face modulo $p$. Its multiple by $a$ is exactly this dual label
under the homology/cohomology pairing, or the logical Pauli commutator
pairing with the conventional ordered sign. No encoded quantum state
is inferred from an arbitrary supplied connection. $\square$

### 75.5. Exact-data scope, sources and replay

These are finite graph heat results under the flat cyclic promise.
Bridge-tree fundamental groups are free products, and scalar data at one
port are not asserted to recover a tuple of potentially noncommuting
generators. The ambient torsion order is fixed by the gadget; a trivial
source does not distinguish $A_m$ from $B_m$. The CSS distances remain
the results of §73, and no additional logical qudits or LDPC property is
claimed. Lindemann–Weierstrass establishes exact identifiability, not
a numerical equality test or a uniform noise margin. At fixed $m,f,t_0$
the finite candidate set has a positive separation, but no quantitative
conditioning bound uniform in those parameters is supplied. Derivative
sharpness is a statement about exact jets at zero, not a noisy sampling
lower bound.

The [independent inverse proof](../../../replay/hodge-inverse-75/author/inverse-proof.txt)
and [root winding refinement](../../../replay/hodge-inverse-75/author/root-winding-proof.txt)
are retained with hashes. The former read Theory at immutable revision
20015cb4c547fe6fcfde91de6ce2342ee25aeb5f and its preserved §74
author input; the latter supplies the cyclotomic sharpness witnesses
and algebraic-time argument. This append audits and combines those
derivations on current source bytes. Fourier inversion, tree gauge,
unitary decomposition, Ramanujan sums and Lindemann–Weierstrass are
standard ingredients used in the displayed proofs. No external-priority,
new external review, Lean/kernel acceptance or frozen-coverage claim is
made; formalization remains pending in the linked existing request #1943.

Run the portable [exact group-ring replay](../../../replay/hodge-inverse-75/check_exact.py)
with Python 3. It checks literal base and tag graphs at every original
private port for $m=2,\ldots,12$, the support and triangular coefficients,
the first long-cycle collision, an actual rank-two characteristic
polynomial, both integral same-rank sharpness families for additional
composite moduli, and the Wilson-trace counterexample. Its compact
[expected output](../../../replay/hodge-inverse-75/exact-output.json)
contains no floating-point heat fitting. Algebraic-time separation uses
the written transcendence theorem above, not numerical extrapolation.

## 追加锚（本行以下为增补区）

## 76. Finite instrument-noise margins and sharp cyclic-port sample powers

This appendix quantifies the positive coherent port (75.10) on exactly the
isolated $A_m$ complexes of §§73–75. It retains all unit graph weights,
the original $d=m+1$ stages, and either $D=d$ or the actual distinct-boundary
lift $D=d+3\lceil\log_2(4m)\rceil$. Fix an edge $e=(a,b)$ incident to an
original private vertex, oriented along its positive diamond cycle. In
tree gauge the original chords carry $U$, with $U^m=I_f$; tags and the
return chord carry identity. The known fibre rank is $f\geq1$, and
$n=(n_0,\ldots,n_{m-1})$ is a nonnegative integer multiplicity vector
with $\sum n_k=f$. Use precisely the actual edge transport $T_e$ in

$$
S_+\xi=\frac{|a\rangle\xi+i|b\rangle T_e\xi}{\sqrt2},\qquad
y_n(t)=\operatorname{Tr}\!\left[e^{-tL_U}S_+(I_f/f)S_+^*\right]
      =Q_+(t)/f\in[0,1].
\tag{76.1}
$$

This is one normalized preparation and one binary positive effect.
Coherent access to the actual transport is the calibration assumption
already prescribed in (75.10); it is not obtained from an untwisted heat
oracle. Full quantum-output access is a different experiment. The ambient
torsion order $m$ is fixed, and sources obey the flat cyclic promise.

**Theorem 76.1 (Exact rank-sensitive first jet).** Let $p$ be the least
prime divisor of $m$, $g=m/p$, and
$r_f=\max\{r:r\mid m,\ r<m,\ r\leq f\}$. For a nonzero difference
$a=n-n'$ put $B=\sum a_k^+=\sum a_k^-\leq f$ and
$\chi_r=\sum a_k\zeta_m^{rk}=A_r+iC_r$. Its first nonzero positive
moment occurs at a proper divisor $r=r(a)$ of $m$, with

$$
r\leq\min\{B,g\},\qquad
\nu(a)=\operatorname{ord}_{t=0}(y_n-y_{n'})=
\begin{cases}4r-1,&C_r\ne0,\\4r,&C_r=0.\end{cases}
\tag{76.2}
$$

Consequently, for the finite nonempty set of allowed differences,

$$
R_*(m,f)=\max_a\nu(a),\qquad 4r_f-1\leq R_*\leq4r_f.
\tag{76.3}
$$

*Proof.* Write $M=4I-L_U$ and let $b_j$ be the $j$th derivative of
$e^{4t}(Q_n-Q_{n'})$ at zero. Before the return threshold $2D+1$,
the literal walk bound (75.2) gives diagonal winding support
$|h|\leq\lfloor j/4\rfloor$ and transported-edge support
$|h|\leq\lfloor(j+1)/4\rfloor$. If moments below $r$ vanish, then

$$
b_j=0\ (j<4r-1),\quad b_{4r-1}=-\beta_rC_r,\quad
C_r=0\Longrightarrow b_{4r}=\alpha_rA_r,
\qquad \beta_r\geq1,quad\alpha_r\geq2.
\tag{76.4}
$$

Here $\beta_r$ is the negative winding coefficient of the actual edge
walk, whose positive coefficient is zero by (75.8). If $w_a,w_b$ are
the two rooted positive winding coefficients at length $4r$, then
$\alpha_r=w_a+w_b$; each is at least one by local diamond repetition.
When $C_r=0$ the edge contribution at order $4r$ vanishes. Thus both
distinct diagonal roots are included. All closed lengths used here,
including the extra closing edge, are below $2D+1$, since $r\leq g$.

For $d_0=\gcd(m,r)$, the value $\chi_r$ is a cyclotomic conjugate
of $\chi_{d_0}$; minimality forces $r=d_0$. If moments through $g$
vanished, every nontrivial root order $n\mid m$ would be reached by
$r=m/n\leq g$. Rational conjugacy and $\chi_0=0$ would make the
degree-$<m$ polynomial $\sum a_kX^k$ vanish at all $m$th roots,
forcing $a=0$. Finally the Jordan parts give two eigenvalue multisets
of rank $B$. Equality of their first $B$ power sums forces equality
of characteristic polynomials by Newton identities, proving $r\leq B$.
Multiplication by $e^{-4t}/f$ preserves the first nonzero order.
The lower bound in (76.3) follows from the physical pairs below. $\square$

**Theorem 76.2 (Explicit finite-time instrument margin).** Use any proved
integer upper bound $R\geq R_*(m,f)$, for example $R=4r_f$. Set

$$
h_m=\frac{\varphi(\operatorname{lcm}(m,4))}{2},\quad
\gamma=\frac1{2(4f)^{h_m-1}},\quad
\tau=\min\!\left\{\frac18,\frac{\gamma}{32f4^R}\right\},\quad
s(t)=\frac{\gamma t^R}{4fR!}.
\tag{76.5}
$$

For every real $0<t\leq\tau$ and every $n\ne n'$,

$$
|y_n(t)-y_{n'}(t)|\geq s(t)>0.
\tag{76.6}
$$

Nearest-candidate recovery of all multiplicities succeeds for total
absolute error strictly below $s(t)/2$. In particular $t=\tau$ is an
explicit positive rational observation time. An effect error
$\|\widetilde E-E\|_{\rm op}\leq\epsilon$ contributes at most
$\epsilon$ to the normalized reading; additional bounded readout bias
is added to that budget.

*Proof.* The nonzero $2A_r$ or $2C_r$ is a real algebraic integer in
$\mathbb Q(\zeta_{\operatorname{lcm}(m,4)})^+$, of degree at most
$h_m$. Each conjugate has magnitude at most $4B\leq4f$. The nonzero
integer norm gives $|A_r|$ or $|C_r|\geq\gamma$, including when the
element lies in a proper subfield. Thus the leading $|b_\nu|\geq\gamma$.
The graph degree bound gives $0\leq L_U\leq8I$ and $\|M\|\leq4$.
Each Jordan part is a sum of $B$ isometric character-block compressions,
so $|b_j|\leq2B4^j\leq2f4^j$. The shifted Taylor tail is at most
$2f e^{4t}(4t)^{\nu+1}/(\nu+1)!$. Relative to
$\gamma t^\nu/\nu!$, it is at most

$$
\frac{2fe^{4t}4^{\nu+1}t}{\gamma(\nu+1)}
\leq\frac{16f4^Rt}{\gamma}\leq\frac12,
\tag{76.7}
$$

using $t\leq1/8$, $e^{4t}<2$ and $\nu\leq R$. After multiplying by
$e^{-4t}/f>1/(2f)$, the leading half gives
$\gamma t^\nu/(4f\nu!)\geq s(t)$. The input state in (76.1) has
trace one, proving the effect-error assertion. Candidate enumeration is
finite, with $\binom{f+m-1}{m-1}$ possibilities; no efficient decoder
or optimal numerical constant is asserted. Port-phase/preparation errors
require their own budget, and arbitrary connection perturbations need
not remain flat finite-order sources. $\square$

**Proposition 76.3 (Physical near-collisions and all-rank criterion).**
For a proper divisor $r\mid m$, put $n=m/r$ and
$H_s(k)=\mathbf1_{\{k\equiv s\pmod n\}}$. Each $H_s$ has rank $r$,
and its moment at $\ell$ is zero unless $r\mid\ell$, when it equals
$r\zeta_n^{(\ell/r)s}$. The following are literal flat same-rank sources:

| Condition | Multiplicities before common padding | First order | Conductors |
| --- | --- | --- | --- |
| $n$ even | $H_0$, $H_{n/2}$ | $4r$ | $r$, $2r$ |
| $n$ odd | $2H_0$, $H_1+H_{n-1}$ | $4r$ | $r$, $m$ |
| $n\geq3$ | $H_0$, $H_1$ | $4r-1$ | $r$, $m$ |

Adding $f-B$ common trivial eigenvalues preserves the order and both
conductors whenever $f\geq B$, the displayed pair's rank. Every pair
with Jordan mass $B$ and first order $\nu$ obeys, for all $t>0$,

$$
|y_n(t)-y_{n'}(t)|\leq\frac{2B}{f}\frac{(4t)^\nu}{\nu!}.
\tag{76.8}
$$

Hence $R_*$ is exactly the minimum-separation exponent as $t\downarrow0$
with $m,f$ fixed. The complete closed cases are

$$
\begin{aligned}
R_*&=4r_f&&\text{if }m/r_f\text{ is even or }f\geq2r_f,\\
R_*&=4g-1&&\text{if }m\text{ is odd and }g\leq f<2g.
\end{aligned}
\tag{76.9}
$$

In particular even $m,f\geq g$ give $R_*=4g=2m$, and odd
$m,f\geq2g$ give $R_*=4g$. For every odd prime power $m=p^a$,
the all-rank formula is $R_*=4r_f-1$ if $f<2r_f$, and $4r_f$
otherwise; for powers of two, $R_*=4r_f$ at every rank.

For the remaining low-rank mixed moduli there is the exact finite
criterion: $R_*=4r_f$ if and only if an integer vector $a$ satisfies

$$
\begin{gathered}
\sum a_k=0,\quad \sum|a_k|\leq2f,\quad -f\leq a_k\leq f,\\
\chi_\ell=0\ (1\leq\ell<r_f),\qquad
\chi_{r_f}\ne0,\qquad \chi_{r_f}-\chi_{-r_f}=0.
\end{gathered}
\tag{76.10}
$$

If infeasible, $R_*=4r_f-1$. Equations are tested by integer polynomial
reduction modulo the appropriate cyclotomic polynomial. There are at most
$(2f+1)^m$ vectors to test. This settles each finite input algorithmically;
a closed formula and conditioning prefactor for all remaining mixed
low-rank sectors are not supplied here.

*Proof.* The moment identity is a finite geometric sum. In the three rows
the first differences are respectively $A_r=2r$,
$A_r=2r(1-\cos(2\pi/n))$, and $C_r=-r\sin(2\pi/n)$.
The conductor is $m/\gcd(m,\{k:n_k>0\})$; $H_0$ has conductor $r$,
$H_1$ contains exponent one, and $H_{n/2}$ has conductor $2r$.
These are diagonal $U$ on the original graph, satisfying every actual
face word, including tag faces. They are not relaxed signed measures.
For (76.8), sum the coefficient bound $2B4^j$ from $j=\nu$ and
cancel $e^{4t}$ by the heat shift. A midpoint reading then makes both
candidates compatible at error radius at least half the right side.

The upper bound in (76.3) and the pairs prove the first line of (76.9)
and the one-order alternative. At the top odd order $g$, vanishing
below $g$ annihilates every root order greater than $p$. Fourier
inversion leaves $a_k=b_{k\bmod p}$ repeated $g$ times, with $\sum b=0$.
If $C_g=0$, then $\sum(b_s-b_{-s})X^s$ vanishes at a primitive
$p$th root; its degree is at most $p-1$ and its value at one is zero,
so it is zero. A nonzero symmetric zero-sum integer vector on an odd
$p$-cycle has positive mass at least two: mass one would put both
Jordan atoms at the unique inversion-fixed site. Thus a real last jet
requires $B\geq2g$. The last row attains $4g-1$ at rank $g$.

For odd prime powers, vanishing below $r=r_f$ kills all root orders
larger than $m/r$. The remaining orders divide $m/r$, so $a$ is
periodic with that period and repeated $r$ times. If $f<2r$, its
period is $\delta_s-\delta_t$. Distinct odd-order roots have distinct
sines: equality would require their angles to sum to $\pi$ modulo
$2\pi$. Thus the last jet is odd. The displayed pairs attain both
prime-power cases. Finally (76.10) is precisely the real-last-jet
condition; Jordan splitting and padding turn each solution into a
physical witness. Nonzero remainders are a finite union of integer
linear inequalities, so the test has no transcendence decision. $\square$

**Proposition 76.4 (Sharper top-regime rank prefactors).** Write
$\Delta_{\min}(t)=\min_{n\ne n'}|y_n(t)-y_{n'}(t)|$. For odd $m$
and $f\geq2g$, put

$$
F=\lfloor f/g\rfloor,\quad d_p=(p-1)/2,\quad
b_{\rm top}=g(4F)^{-(d_p-1)},\quad
M_{\rm sym}=\binom{\lfloor F/2\rfloor+d_p}{d_p},\quad
\tau_{\rm top}=\min\{\tau,\gamma/b_{\rm top}\},\quad R=4g.
\tag{76.11}
$$

Then throughout $0<t\leq\tau_{\rm top}$,

$$
\frac{b_{\rm top}t^R}{4fR!}\leq\Delta_{\min}(t)
\leq\frac{3\alpha_g gF\,t^R}{fR!(M_{\rm sym}-1)}.
\tag{76.12}
$$

For fixed $m$, both coefficients have rank order $F^{-d_p}$. These
full-multiplicity prefactor witnesses need not have different conductors.
For even $m,f\geq g$, the exact limiting coefficient is
$2\alpha_g g/[f(4g)!]$. For odd $m,g\leq f<2g$, it is

$$
\lim_{t\downarrow0}\frac{\Delta_{\min}(t)}{t^{4g-1}}
=\frac{\beta_g g}{f(4g-1)!}\,delta_{\sin}(p),\qquad
\delta_{\sin}(p)=2\sin(\pi/p)\sin(\pi/(2p)).
\tag{76.13}
$$

In these two cases choose respectively $b_{\rm top}=4g$ and
$b_{\rm top}=4g/p^2$, and use the same definition of $\tau_{\rm top}$;
the lower bound in (76.12) holds with the relevant $R=R_*$.

*Proof.* At an odd top even jet, the period $b$ above is symmetric and
has positive mass at most $F$. The nonzero $2A_g/g$ is an algebraic
integer in the real $p$th cyclotomic field of degree $d_p$, with
conjugates bounded by $4F$. Thus
$|b_R|=\alpha_g|A_g|\geq b_{\rm top}$. The same tail estimate applies.
For lower-order pairs, (76.6)'s proof gives at least
$\gamma t^{R-1}/[4f(R-1)!]$, which dominates the claimed bound when
$t\leq\gamma/b_{\rm top}$.

For the upper bound choose all symmetric nonnegative $p$-vectors of
mass $F$ given by $v_s=v_{-s}=x_s$ and
$v_0=F-2\sum x_s$, with $\sum x_s\leq\lfloor F/2\rfloor$.
There are exactly $M_{\rm sym}$ such vectors. Repeat each $g$ times
and pad by $f-gF$ trivial eigenvalues. Their $A_g$ values are distinct:
an equal-value difference would be a zero-sum multiple of $\Phi_p$
of degree at most $p-1$, hence zero. They lie in an interval of length
$2gF$, so a pair has $0<|\Delta A_g|\leq2gF/(M_{\rm sym}-1)$.
Its tail is at most half its leading term by (76.7), giving (76.12).

For even $m$ the last period is $(c,-c)$, so the least nonzero
$|A_g|=2g$. In the odd intermediate-rank regime it is
$\delta_s-\delta_t$. The sine-difference formula bounds each nonzero
gap by $2\sin(\pi/p)\sin(\pi/(2p))$ from below. Compatible sum and
difference residues attain both factors because two is invertible
modulo $p$. Finally $\sin(\pi/p)\geq2/p$ and
$\sin(\pi/(2p))\geq1/p$ give the rational lower constant.
Taking the minimum over finitely many analytic pairs justifies the
limiting coefficients. The numerical prefactor in (76.5) is deliberately
conservative; these results distinguish its sharp time power from its
nonoptimal general rank dependence. $\square$

**Theorem 76.5 (Sharp Bernoulli short-time sample exponent).** Consider
independent binary executions of (76.1), with zero calibration bias.
For $0<t\leq\tau$ and $s=s(t)$, nearest-candidate classification
has worst-input error at most $\alpha$ whenever

$$
N\geq\frac{24t+4s/3}{s^2}\log\frac2\alpha.
\tag{76.14}
$$

For a physical pair with order $\nu$ and
$K=(2B/f)4^\nu/\nu!$, any test with both errors at most
$\alpha<1/2$, using at most $N$ shots with possibly private randomized
and adaptive ages in $(0,t]$, must satisfy

$$
N\geq\frac{(1-2\alpha)\log((1-\alpha)/\alpha)}
                 {5K^2t^{2\nu-1}}.
\tag{76.15}
$$

Thus for fixed $m,f,\alpha$, choosing $R=R_*$ in (76.5) gives
matching minimax exact-classification sample power $t^{-(2R_*-1)}$.
The deterministic minimum-gap power is $t^{R_*}$. In the top odd
even-jet regime (76.12) also matches rank power $F^{2d_p}$; the even
top regime matches $(f/g)^2$, within the explicit common shrinking
time window. These rank lower bounds concern full multiplicities.

*Proof.* For every candidate,

$$
y_n'(0)=-c,\quad c=(\deg(a)+\deg(b))/2\in\{5/2,3\},\quad
ct e^{-8t}\leq1-y_n(t)\leq ct,\quad y_n(t)\geq e^{-8t}.
\tag{76.16}
$$

The direct-edge phase makes the coherent cross term at first order
purely imaginary. The other inequalities follow from the positive
spectral measure of $0\leq L_U\leq8I$, whose first moment is $c$.
Hence variance is at most $3t$. Bernstein's inequality at deviation
$s/2$ gives $2\exp[-Ns^2/(24t+4s/3)]$, proving (76.14).
For $t\leq1/8$, (76.16) gives
$y(1-y)\geq ct e^{-16t}>2t/9$. The elementary Bernoulli bound and
(76.8) yield

$$
\operatorname{KL}(\operatorname{Ber}(y_1(t))\Vert
 \operatorname{Ber}(y_2(t)))
\leq\frac{(y_1-y_2)^2}{y_2(1-y_2)}
\leq5K^2t^{2\nu-1}.
\tag{76.17}
$$

Data processing to the decision event costs at least
$(1-2\alpha)\log((1-\alpha)/\alpha)$. The conditional KL chain
rule gives the same upper bound per shot for every chosen age at most
$t$, including stopping and private coins. A maximizing difference in
the finite class supplies $\nu=R_*$, giving the matching time power.
For (76.12)'s close pair its separation constant has order $F^{-d_p}$;
substituting its upper bound in (76.17) and the uniform lower bound in
(76.14) proves the rank powers. The even case uses the same half-tail
bound and the exact last coefficient. The improvement over Hoeffding's
nonmatching power $2R_*$ comes from failure probability proportional
to $t$. More shots do not remove an unknown fixed bias exceeding the
deterministic margin. No squared-loss or full quantum-output minimax
claim is implicit. $\square$

**Corollary 76.6 (Represented conductor and actual CSS flux).** Correct
multiplicity recovery computes exactly
$\ell=\operatorname{lcm}_{n_k>0}m/\gcd(m,k)$, with
$\operatorname{im}\rho=C_\ell$ and $\ker\rho=\langle g^\ell\rangle$.
The conductor-separated pairs of Proposition 76.3 attain the stated
closed-case time powers, so asking only for the conductor does not
improve those powers. No conductor-only optimal rank prefactor is
deduced from Proposition 76.4's pigeonhole pairs.

For a prime $p\mid m$ under the additional promise $U^p=I$, occupied
$k=(m/p)a$ give the actual dual CSS logical-flux labels
$a\in\mathbb F_p$. On the unchanged ambient graph, (76.5) may use
arithmetic field parameter $p$ and the sharp exponent

$$
R=\begin{cases}3,&p\text{ odd},\ f=1,\\4,&\text{otherwise}.
\end{cases}
\tag{76.18}
$$

The corresponding Bernoulli powers are five and seven. These bounds
recover supplied flat source labels, not encoded quantum states, and
add no logical qudit or distance improvement.

*Proof.* Character orders are the stated divisors, so the conductor
formula is (75.11). The §73 cocycle is one on the first original
alternate edge of each stage and zero on the other edges and tags.
It pairs to one with every original $b_i$ and annihilates all faces
modulo $p$. Thus $a$ times it is exactly the stated dual label under
the homology/Pauli commutator pairing with the inherited ordered sign.
A nonzero zero-sum integer difference on $p$ roots cannot have
$\chi_1=0$: its polynomial would be a multiple of $\Phi_p$ with
value zero at one. At odd $p$ and rank one, distinct sines give order
three; $2\delta_0$ versus $\delta_1+\delta_{p-1}$ attains order four
at rank two and after padding. For $p=2$, $\delta_0$ versus
$\delta_1$ attains order four. These pairs have different conductors.
The norm and graph bounds remain valid with arithmetic parameter $p$;
the graph itself is not replaced by $A_p$. $\square$

### 76.7. Fixed-time limitation, provenance and independent replay

At any fixed positive algebraic $t$, §75 gives distinct exact readings
for $M=\binom{f+m-1}{m-1}$ candidates. Their values lie in
$[e^{-8t},1]$, so ordering them gives an actual same-rank pair with
$0<|\Delta y(t)|\leq(1-e^{-8t})/(M-1)$. It need not separate
conductors. Lindemann–Weierstrass supplies exact injectivity at that
time, not an effective quantitative margin. This fixed-time obstruction
and the rank-dependent shrinking window (76.5) are different statements.
For an unnormalized trace, all separations are multiplied by $f$.

The [author research proof](../../../replay/hodge-noise-76/author/instrument-noise-proof.txt)
was developed on Theory pin `2d094fc83ee81b573a4d462a0dea28b780aa6316`.
The [independent exact audit](../../../replay/hodge-noise-76/audit/independent-audit.txt)
checked it against §§73–75 and the original complexes. Their bytes and
attribution are retained; existing Theory sources remain The Omega
Institute/CC-BY-4.0. The preceding written proofs publish the audited
quantitative extension, while the earlier exact inversion, cycle
construction and standard arithmetic/statistical ingredients retain
their original attribution. No external-priority certification, new Pro
review, Lean/kernel acceptance or frozen coverage is claimed.

Run `python3 replay/hodge-noise-76/check_exact.py` for the adapted
[author replay](../../../replay/hodge-noise-76/check_exact.py), or
`python3 replay/hodge-noise-76/independent_replay.py` for the
[independent implementation](../../../replay/hodge-noise-76/independent_replay.py).
The latter imports no author mathematical helpers: it reconstructs the
literal graph and cyclotomic arithmetic, checks 536 ports and 2,544
family jets, 372 physical arithmetic families through $m=60$, the
original real/Ramanujan witnesses, 52 rank cases with 17,027 candidates
(at most 3,654 per case), flux restrictions, 949 nonzero real norms,
sine-gap attainment at 13 odd primes, and four rigorous rational-time
enclosures. The [expected outputs and hashes](../../../replay/hodge-noise-76/provenance.json)
are finite corroboration of the universal proofs, not numerical heat
fitting or a transcendence test. The scoped formalization follow-up is
the existing [request #1943](https://github.com/the-omega-institute/trureturing-requests/issues/1943).

## 追加锚（本行以下为增补区）
