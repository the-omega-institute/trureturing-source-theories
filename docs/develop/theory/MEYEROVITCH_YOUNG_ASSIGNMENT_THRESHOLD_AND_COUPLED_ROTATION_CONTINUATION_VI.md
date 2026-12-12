# Meyerovitch–Young assignment thresholds and coupled rotations, continuation VI

This volume continues [continuation V](MEYEROVITCH_YOUNG_ASSIGNMENT_THRESHOLD_AND_COUPLED_ROTATION_CONTINUATION_V.md) through §§239–240. It preserves the original offline game and physical clocks. The manuscript uses `generic-v1`; published text, numbering and atom bytes remain fixed, and subsequent additions go after the append anchor. The results are ordinary mathematical proofs, without Lean/kernel or frozen acceptance.

## 241. Shortest odd-clock baseline and local onset without the minimum-clock cycle condition

Original attribution: Tom Meyerovitch and Aidan Young, *Rationality and computability of the covering radius for sofic shifts*, [arXiv:2603.21449v1, §4 equation (6) and Question 6.1](https://arxiv.org/html/2603.21449v1) (CC BY 4.0). As in the displayed original formula, Alice moves in $H$ and Bob in $G$. Alice fixes a whole legal length-$n$ edge word before Bob minimizes the sum of its matrix entries over his whole responding walk. Both terminal vertices are free. Alice's and Bob's initial vertices may independently be free or prescribed; $A_n$ denotes the optimized score for the chosen convention.

Alice's finite primitive directed multigraph is the union of supplied strongly connected subgraphs $G_T,G_J$, each with an edge. Their edge sets partition all edges, their vertex intersection is the nonempty hub set $S$, and there are no other vertices or edges. Every translation position in $G_T$ permits both labels $P,N$; every $G_J$ edge has label $J$. Bob has two vertices and all four transitions, including both loops. Each original edge has duration one. Retain the literal matrices

$$
Q(d,t)=\begin{pmatrix}t+d/2&t+d/2+R\\t-d/2+R&t-d/2\end{pmatrix},\qquad P=Q(p,t_P),\quad N=Q(-q,t_N),\quad J=\begin{pmatrix}\rho+R&\rho\\\rho&\rho+R\end{pmatrix},
$$

where $p,q,R>0$, $W=2R\ge L=p+q$, $p/q$ is irrational, and $t_P,t_N,\rho$ are real. Write

$$
\lambda=\frac{qt_P+pt_N}{L},\quad h=\frac{t_P-t_N}{L},\quad \mu=\max\{\lambda,t_P-p/2,t_N-q/2\},\quad C_*=\begin{cases}W|h|,&|h|\le1/2,\\W/2,&|h|>1/2,\end{cases}\quad H(a,b)=(a+b)\lambda+h(ap-bq)-\tfrac12(|ap-bq|-W)_+.
$$

A reflection excursion is a positive-length first return to $S$ in $G_J$, with no interior hub. Its endpoint may differ from its start at either parity. A completed clock block consists of translations and even excursions in their actual legal order, followed by one odd excursion. Its prefix may be empty. Its duration is $k+j$, where $k$ and $j$ count actual translation and reflection edges. Let $r$ be the globally shortest odd first-return length, or $\infty$ if none exists. This is not a shortest odd closed walk. We impose neither §237's even-return condition nor §239's condition (C), which requires a cycle in every nonempty minimum-clock endpoint graph $C_k$.

For this comparison, $r_{uw}(k)$ is the minimum actual reflection count among completed blocks from $u$ to $w$ with $k$ translations, or $\infty$ if absent; $r(k)=\min_{u,w\in S}r_{uw}(k)$. For every $k$ with $r(k)<\infty$, $C_k$ has arc $u\to w$ exactly when $r_{uw}(k)=r(k)$. None of these graphs is required to be cyclic below.

**theorem 241.1 (exact closed baseline at the shortest physical odd clock).** Under precisely these hypotheses, for every fixed real $\rho$ all four independently free/prescribed start conventions have the same finite limit $V(\rho)=\lim_{n\to\infty}A_n/n$. If $r=\infty$, then $V=\max\{\mu,\rho\}$. If $r<\infty$, then

$$
V=\mu\ \Longleftrightarrow\ \rho\le\mu-C_*/r,\qquad V>\mu\ \Longleftrightarrow\ \rho>\mu-C_*/r.
$$

Proof. For a finite incoming min-plus row $(c+x/2,c-x/2)$ with $x\in I=[-R,R]$, direct column minima give a translation's new phase $y=\operatorname{clip}_I(x+d)$ and center gain $t-|x+d-y|/2$; a $J$ gives phase $-x$ and gain $\rho$. The free-terminal score is $c-|x|/2$. These are whole-response minima. The zero row represents a free Bob start, and its phases remain in $I$.

To establish existence independently of (C), denote the zero-row score of a word by $F_0(w)$. A phase-$x$ row normalized by its minimum lies componentwise between $(0,0)$ and $(R,R)$. Monotonicity and invariance under common scalar shifts therefore give, for every legal concatenation,

$$
F_0(u)+F_0(v)\le F_0(uv)\le F_0(u)+F_0(v)+R.
$$

For free Alice starts, $A_{n+m}\le A_n+A_m+R$, so Fekete's lemma applied to $A_n+R$ gives a finite limit; the finite matrix alphabet bounds scores linearly. Primitivity supplies a common length $L_0$ and an actual connector of that length for each ordered pair of Alice vertices. If $C_0=\max(0,-\min_cF_0(c))$ over chosen connectors, a prescribed Alice start $a_0$ satisfies $A_{n-L_0}-C_0\le A_n^{a_0}\le A_n$ for $n\ge L_0$. Thus it has the same limit. For a prescribed Bob start, replace only the first edge of a free-start minimizing response, keeping its destination and remaining walk. Completeness makes this legal and the same-column entry differences are at most $D_0=R+\max(p,q)$; hence $0\le F_{\rm fixed}(w)-F_0(w)\le D_0$ for every nonempty word. This proves all four start assertions without applying a finite-row recurrence to a singular initial row.

For $k=a+b$ translations with $D=ap-bq$, let $z_i$ be their signed clipping corrections and let $x,y$ be the initial and final phases before the last odd excursion. Intervening even excursions preserve phase, so their physical hub changes do not affect the scalar identities

$$
g=k\lambda+hD-\tfrac12\sum_i|z_i|,\qquad \sum_i z_i=D-(y-x),\qquad \sum_i|z_i|\ge(|D|-W)_+.
$$

Thus their center gain is at most $H(a,b)\le k\mu+C_*$. For $|h|\le1/2$ the latter follows from $hD-(|D|-W)_+/2\le W|h|$ and $\mu=\lambda$. If $h>1/2$, put $c_1=h-1/2$; then $\mu=\lambda+c_1p$ and $H-k\mu=-c_1Lb+[D-(|D|-W)_+]/2\le W/2$. The negative case follows by interchanging signs and $p,q$. No deletion of even graph edges or identification of hubs is used.

Between the first and last visits to $S$, split a word at consecutive odd excursions. Every completed block has odd $j\ge r$ and excess above $(k+j)\mu$ at most $C_*+j(\rho-\mu)$. There is one unfinished middle piece containing only translations and even excursions; its excess above $k\mu+j\rho$ is at most $C_*$. Each outer piece is pure translation or reflection, since type switches require a hub, and costs at most one further $C_*$ above its component baselines. A word never meeting $S$ is pure type. Therefore $\rho\le\mu-C_*/r$ implies the wordwise bound $F_0(w)\le |w|\mu+3C_*$. If $r=\infty$, the same accounting gives $F_0(w)\le |w|\max(\mu,\rho)+3C_*$.

For the matching baseline, follow a translation cycle. All-$P$ and all-$N$ words eventually saturate and give rates $t_P-p/2$ and $t_N-q/2$. Inside $[-L/2,L/2)\subset I$, choose $P$ for $x<L/2-p$ and $N$ otherwise. This is an uncut irrational rotation; its center gain is $k\lambda+h(x_k-x_0)$, so its rate is $\lambda$. A reflection cycle gives rate $\rho$. These prove the required lower bounds, including threshold equality.

For strictness, $\rho>\mu$ is already settled by a reflection cycle. Otherwise suppose $M=C_*+r(\rho-\mu)>0$. Choose a shortest odd excursion $o:v\to w$, a translation path $z:w\to v$ of length $\ell\ge0$, and a positive translation loop $\gamma$ at $w$ of length $d\ge1$. The closed walk is, in this order, $\gamma^n$ at $w$, then $z:w\to v$, then $o:v\to w$. Its translation skeleton has length $k=\ell+nd$ for every $n\ge0$.

The uncut guards $[-R,R-p]$ and $[q-R,R]$ cover $I$. For any assigned counts, while both labels remain choose an uncut-enabled remaining label, then use the final monotone tail. No clipping occurs before that tail; its formal endpoint is $x+D$, so it pays exactly $\operatorname{dist}(x+D,I)$ and ends at $\operatorname{clip}_I(x+D)$. Interchangeability permits this ordering on every actual skeleton. For $0<|h|\le1/2$, put $s=\operatorname{sign}(h)$. The residues $-kq\bmod L$ on the above progression are dense because $dq/L$ is irrational. Infinitely many large $k$ therefore admit integer counts with $D=s(W+e)$ and $e>0$ tending to zero; $a=(D+kq)/L$, $b=k-a$ are nonnegative for sufficiently large $k$. From $-sR$ the guard ordering ends at $sR$ with overshoot $e$, and the $r$ actual $J$ edges reset to $-sR$ at vertex $w$. Its excess tends to $M>0$. At $|h|=1/2$ the translation excess already equals $C_*$ on these outside displacements. For $|h|>1/2$, take only the favored translation label on a sufficiently long skeleton; its excess is exactly $C_*$ and it has the same saturated reset. For $h=0$ the strict case with $\rho\le\mu$ is empty.

A chosen positive-excess block repeats at the actual Alice vertex and phase, with rate above $\mu$. Min-plus maps preserve a uniform componentwise error, so a virtual center-zero phase in $I$ differs from the literal zero row by at most $R/2$ throughout any continuation. Actual Alice connectors and the first-edge Bob comparison transfer the rate to every allowed start. Partial periods have bounded time and score error, so the lower rate holds at all sufficiently large horizons. The auxiliary orientation sheet flips on an odd excursion and closes after doubling if necessary; no physical row or sheet is discarded. This proves the strict converse and the theorem. $\square$

**theorem 241.2 (exact linear or matching quadratic local onset).** In addition, fix represented $p,q,W,h,\lambda\in K=\mathbb Q(\sqrt2)$ with $0<|h|<1/2$ and $r<\infty$. Put $s=\operatorname{sign}(h)$, $A=W|h|$, and $\rho_c=\lambda-A/r$; then $\mu=\lambda$. The equation $ap-bq=sW$ has at most one nonnegative integer solution; if present write $k_0=a+b$. Let $E$ be the finite graph on $S$ whose arcs are actual length-$k_0$ translation walks followed by actual length-$r$ odd first returns, or the empty graph if the count solution is absent. If $E$ has a directed cycle, there is $\delta_{\rm lin}>0$ such that

$$
V(\rho_c+\delta)=\lambda+\frac{r\delta}{k_0+r}\qquad(0\le\delta\le\delta_{\rm lin}).
$$

If $E$ is acyclic, there are $c,C,\delta_0>0$, depending only on the fixed controller and parameters, such that

$$
c\delta^2\le V(\rho_c+\delta)-\lambda\le C\delta^2\qquad(0<\delta\le\delta_0).
$$

Both conclusions hold simultaneously for all four start conventions and every real $\delta$ in the indicated interval; $\delta$ need not belong to $K$. Restricting $\delta\in K$ retains represented original-game inputs. The count test and cyclicity of $E$ are decidable. Even excursions may change hubs arbitrarily; no condition on any other translation count is imposed.

Proof. Put $m=|S|$, $\alpha=\min(|h|,1/2-|h|)>0$ and $\beta=1/2-|h|>0$. The piecewise affine deficit satisfies

$$
\mathfrak d(D)=A-hD+\tfrac12(|D|-W)_+\ge\alpha|D-sW|\ge0.
$$

Its unique zero is $D=sW$. At $\rho=\rho_c+\delta$, every completed block has excess above $(k+j)\lambda$ at most

$$
j\delta-A(j/r-1)-\mathfrak d(D).
$$

For $0\le\delta\le A/[r(r+2)]$, every $j>r$ is odd, hence $j\ge r+2$, and this bound is at most $-A/r$, uniformly in $j,k,D$. If $j=r$, the final odd excursion already uses at least $r$ edges, so no positive-length even excursion precedes it. Thus an exact block is precisely a $G_T$ walk followed by a shortest odd first return. Irrationality gives uniqueness of the integer count solution and $k_0\ge1$. Since $p,q$ are linearly independent over $\mathbb Q$ in $K$, equating rational and $\sqrt2$ coefficients gives a nonsingular rational two-by-two system. Solve it and test nonnegative integrality. Length-$k_0$ reachability followed by the parity-lift first-return test computes $E$ and decides cyclicity. The guard rule proves endpoint feasibility on every resulting skeleton.

Choose an integer $Q\ge1$ clearing the coefficients of $p,q,W$ into $\mathbb Z[\sqrt2]$, use a prime for conjugation, and set $B=\max(|p'|,|q'|)+|W'|>0$ and $\tau=\alpha/(Q^2B)>0$. For $D\ne sW$, the nonzero algebraic integer $z=Q(D-sW)$ has nonzero integer norm and $|z'|\le QB(k+1)$. Consequently

$$
|D-sW|\ge\frac1{Q^2B(k+1)},\qquad \mathfrak d(D)\ge\frac\tau{k+1}.
$$

This includes $k=0$ and is used only for nonexact counts, allowing transient exact edges.

If $E$ is cyclic, use the guard ordering from $-sR$ uncut to $sR$ on each arc, then its $r$ actual reflections reset to $-sR$. A directed cycle closes vertex and phase and gains exactly $(k_0+r)\lambda+r\delta$ per arc in $k_0+r$ steps. For the upper bound define the positive finite minimum $\eta_0=\min\{\mathfrak d(ap-bq)/r:a,b\ge0\text{ integers},\ a+b<k_0\}$ and take $\delta_{\rm lin}=\min(A/[r(r+2)],\eta_0)$. Blocks with $j>r$ or with $j=r,k<k_0$ have nonpositive excess. Every remaining block has excess at most $r\delta$ in at least $k_0+r$ steps. Here $\rho<\lambda$, so the unfinished middle and outer pieces add at most $3A$, and a prescribed Bob start adds at most $D_0$. Division by the horizon and the actual cycle lower bound prove the exact linear law, including $\delta=0$. The factor is $r/(k_0+r)$ because each of the $r$ original reflection edges gains $\delta$.

Suppose $E$ is acyclic. Consecutive exact blocks ($j=r,D=sW$) form a directed walk in $E$ and hence occur in runs of at most $m-1$. Group each nonexact block with the exact run immediately preceding it; only a final run, with excess at most $(m-1)r\delta$, is uncharged. Put

$$
\delta_{\rm up}=\min\left(\frac{A}{r(r+2)},\frac{A}{2mr^2}\right),\qquad C=\frac{m^2r^2}{4\tau}.
$$

For $0<\delta\le\delta_{\rm up}$, a group whose nonexact block has $j>r$ has excess at most $-A/r+(m-1)r\delta\le-A/(2r)$. Otherwise its nonexact block has $j=r,D\ne sW$; putting $t=k+1$, the group excess is at most $mr\delta-\tau/t$ and its duration is at least $k+r\ge t$. If positive, its excess per step is at most $mr\delta/t-\tau/t^2\le C\delta^2$; a nonpositive group satisfies the same upper bound. Since $\rho<\lambda$, adding boundary pieces, the final exact run and the terminal comparison yields, for every actual word,

$$
F_{\rm fixed}(w)\le |w|(\lambda+C\delta^2)+3A+(m-1)r\delta+D_0,
$$

with $D_0$ omitted for a free Bob start. This proves the quadratic upper bound even when an exact pair exists but only transient exact edges are realizable.

For the lower bound use the translation loop $\gamma$ at $w$, then the translation path $z:w\to v$, then the shortest odd excursion $o:v\to w$, as in theorem 241.1. Choose $n_0$ so $K_0=\ell+dn_0$ satisfies $K_0\min(p,q)\ge W+1$. Every lift with $|D|\le W+1$ at $k\ge K_0$ then gives nonnegative integer counts whenever $D\equiv-kq\pmod L$.

The rotation step $\theta=-dq/L$ is quadratic irrational. The same quadratic norm argument gives $|\theta-a/b|\ge c_\theta/b^2$ for all rationals $a/b$, with fixed $c_\theta>0$: clear coefficients and bound the conjugate of $b\theta-a$ by a constant times $b$ when $|\theta-a/b|<1$; the other case is immediate. The convergent error bound then bounds its partial quotients by a fixed $M_{\rm cf}$. If $q_i\le N$ is the largest convergent denominator, $q_i>N/(M_{\rm cf}+1)$. The first $q_i$ points of any translated orbit are within $1/q_i$ of a permuted translated regular $q_i$-grid, because $|\theta-p_i/q_i|<1/(q_iq_{i+1})$. Their maximum circular gap is at most $3/q_i$; adding points cannot enlarge it. Rescaling to circumference $L$ gives a fixed $G>0$ such that the maximum gap among any $N\ge2$ consecutive orbit points is at most $G/N$. Enlarge $G$ for any initial convergent exceptions.

Set $H_0=\max(2,2\beta G/r)$ and $N=\lceil H_0/\delta\rceil$. For $0<\delta\le\min(1,H_0/G)$ consider the $N$ counts $k=K_0+di$, $0\le i<N$. The gap bound supplies a lift strictly beyond $sW$ in direction $s$,

$$
D=s(W+e),\qquad 0<e\le G/N\le r\delta/(2\beta),\qquad e\le1.
$$

If a point equals the target, choose its next point in that direction; the same circular gap bound applies. The cutoff ensures nonnegative counts on the actual skeleton $\gamma^{n_0+i}z$. From $-sR$ the guard rule pays exactly $e$, ends at $sR$, and $o$ resets phase and Alice vertex. Its translation deficit is exactly $\beta e$, so this single closed physical block has excess at least $r\delta/2$. As $N\le(H_0+1)/\delta$, its duration is at most $B_{\rm low}/\delta$ with $B_{\rm low}=K_0+r+d(H_0+1)$. Repeat it and apply the row/start comparisons already proved. With $c=r/(2B_{\rm low})$ and $\delta_0=\min(\delta_{\rm up},1,H_0/G)$ this gives the matching quadratic lower bound for every indicated real $\delta$ and start. No minimum-clock cycle at any other count was used. $\square$

**proposition 241.3 (two concrete primitive controllers outside condition C).** Take $G_T$ to be either $u\to v\to u$ or $u\to v\to z\to u$, each position permitting both translation labels. In both cases let $G_J$ have exactly the self-loop $v\to v$ and the two paths $u\to x\to v$, $v\to y\to u$, with fresh, distinct interiors $x,y$ outside $G_T$. Set

$$
p=\sqrt2,\quad q=1,\quad W=3\sqrt2,\quad h=1/4,\quad\lambda=0,\quad t_P=\sqrt2/4,\quad t_N=-1/4,\quad\rho_c=-W/4.
$$

Both original Alice/Bob graph pairs are primitive and satisfy theorem 241.2, while $C_1$ consists only of $u\to v$ and has no cycle. The two-cycle translation controller has matching quadratic onset; the three-cycle has $V(\rho_c+\delta)=\delta/4$ for every sufficiently small $\delta\ge0$. Each has a nondiscrete free-start physical phase orbit with infinitely many reflections, visiting both orientation sheets.

Proof. Here $S=\{u,v\}$; both subgraphs are strongly connected, and the full Alice graph is strongly connected with a self-loop at $v$, hence primitive. Bob's complete two-state graph is primitive. Also $W>p+q$, $\mu=0$ and $r=1$, since the only odd first return is $v\to v$; the other two first returns have length two and change hubs. Reflection cost one forces a single final $v$ self-loop with no preceding even excursion. A one-edge translation ending at $v$ can only be $u\to v$, proving the asserted $C_1$ in both cases. The exact equation is $(a-3)\sqrt2=b$, so its sole nonnegative integer solution is $(a,b)=(3,0)$, $k_0=3$. In the two-cycle a three-edge translation ending at $v$ starts only at $u$, so $E=\{u\to v\}$ is acyclic. In the three-cycle it starts only at $v$, so $E=\{v\to v\}$. The two branches of theorem 241.2 apply with linear coefficient $1/(3+1)=1/4$.

Finally start the literal free Bob row at zero and Alice at $v$. Follow uncut translation rotation runs of growing lengths, each a multiple of the translation cycle length, and insert the actual $J$ self-loop at $v$ between runs. Each loop flips phase and sheet; the symmetric rotation band of width $L$ remains available. Arbitrarily long runs of the irrational rotation are uniformly dense in that band (its finite orbit prefixes have maximum gaps tending to zero, unchanged by the initial phase). Thus this one actual free-start orbit has a dense set of phases in a nontrivial band and infinitely many sheet changes. The onset laws do not assume finite phase exploration. $\square$

## 242. Authorship, audit pins and scope of the shortest-clock extension

Research author: the Q6.1 research seat, 12 December 2026, `q61/shortest-clock-onset.txt`, SHA-256 `83b587eece75dbc27eb605bb132dcbee45330e4f69eba7f699320740691def2d`. Its physical-model prerequisite `q61/proof.txt` has SHA-256 `9095f27253d5855414691c91e8f8aa8a1a610ac62be1c512b8961b51843abe56`, and companion `q61/cross-hub-even-clocks.txt` has SHA-256 `76d3921be61f255b31a9406c78b2678d7aa69bb738cedb5fe5d531dec2d48867`. All are retained in the persistent `dec12-private-heat-and-recovery` research workspace. Independent ordinary-mathematical audit `q61-shortest-onset-audit/audit.txt`, SHA-256 `ea0b96e256928ae83e30b62abb0d5930daa3e1f39eae8791e7f30d0839ddde1e`, gives APPROVE for the general baseline and onset theorems, including limits, all starts, arbitrary even hub changes, exact transient edges, explicit constants and physical lower periods. Its wording clarification is applied: loop at $w$, then path $w\to v$, then odd excursion $v\to w$.

The author and audit compare Theory at immutable revision `3472de2ad6214a9a769b006ce3b4c710349bfa9a`; Continuation V there has SHA-256 `a1c1d8c1a6a8ad018c9c090823116fe0b4859a074f02c386a7cda1329075ffc0`. The accepted multi-hub antecedent §§237–238 is Theory #1305, revision `2477ec84ed258fdf46ad2bf2e4e546bf2c6f9c6d`. The published cross-hub even-clock prerequisite §§239–240 is [Theory #1309](https://github.com/the-omega-institute/trureturing-source-theories/pull/1309), immutable revision `b71c854648355d915130ab18c2942ca5a0154b4a`; this new continuation preserves all predecessor bytes. The row calculus, endpoint ordering and start comparisons are inherited from §§219–225,229,235,237; the exact-edge graph and acyclic-run charging from §221; the bounded-type gap mechanism from §228. The new implication is the multi-hub closed baseline and complete local dichotomy at the actual shortest odd first return, without the all-count minimum-clock cycle condition. In particular the quadratic lower bound uses strong translation connectivity and interchangeability, and is not asserted for every primitive controller considered in §221.

Literature status is `repo-derived`; original paper authorship and license remain as above, without a new external priority claim or literature search. Preparation context: a `consensus-rnd:sshx` implementation flight rendered the already supplied author proof and separate APPROVE audit serially, using the repository's `theory-volume-template` instructions; it did not convene further review seats. Proposition 241.3 is the coordinator-supplied example, checked directly in this preparation by the displayed exact graph and arithmetic arguments; it is not attributed to the earlier independent audit. No finite computation is used to substitute for a universal proof.

These results retain the finite primitive physical controller, strong connectivity of both supplied subgraphs, nonempty interface, interchangeable labels, wide irrational translation matrices, original offline quantifier order, all true edge durations and free terminals. They give no global exact-value algorithm or field-membership conclusion after removing (C), no limiting quadratic coefficient, no assertion about every maximizing word or its duration, and no unrestricted Q6.1/Q6.2 solution. The local linear branch has a physical periodic attaining cycle; baseline periodic attainment is not asserted. This ordinary analytical continuation supplements [Requests #1930](https://github.com/the-omega-institute/trureturing-requests/issues/1930).

## 追加锚（本行以下为增补区）
