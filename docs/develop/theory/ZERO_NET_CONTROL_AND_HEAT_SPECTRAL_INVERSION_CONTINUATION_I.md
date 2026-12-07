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
