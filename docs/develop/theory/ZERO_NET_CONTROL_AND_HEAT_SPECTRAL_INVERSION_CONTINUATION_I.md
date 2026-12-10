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
