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

## 243. Physical endpoint blocks and a finite envelope cap

The original offline objective is that of Tom Meyerovitch and Aidan Young, *Rationality and computability of the covering radius for sofic shifts*, [arXiv:2603.21449v1](https://arxiv.org/html/2603.21449v1), §4 equation (6), Question 6.1 (CC BY 4.0). Alice fixes a whole legal walk before Bob minimizes over whole responding walks, with free terminal vertices. The source displayed formula determines graph ownership. This append uses V §§229–232, 239–240, VI §§241–242 and III Theorem 182.1 at Theory `78bdcf5b00ffd914a49cd967eeb58b8adf86266c`. The new inference is a finite endpoint-envelope cap, an exact closed phase-viability criterion for equality, and a computable strict gap otherwise, retaining all actual clocks and even hub changes.

Keep precisely the supplied decomposition of §241: $G_T,G_J$ are strongly connected, cover the controller vertices and partition its edges; their union is primitive; $S=V_T\cap V_J\ne\varnothing$. Every translation position permits interchangeable $P,N$ labels; every reflection edge carries $J$. Bob has two vertices and all four transitions. Every physical edge has duration one. Use source-row/destination-column matrices

$$
Q(d,t)=\begin{pmatrix}t+d/2&t+d/2+R\\t-d/2+R&t-d/2\end{pmatrix},\quad
P=Q(p,t_P),\quad N=Q(-q,t_N),\quad J=\begin{pmatrix}\rho+R&\rho\\\rho&\rho+R\end{pmatrix}.
$$

Assume all parameters represented in $K=\mathbb Q(\sqrt2)$, $p,q,R>0$, $W=2R\ge p+q$, $p/q$ irrational, $t_P=\lambda+hp$, $t_N=\lambda-hq$, $0<|h|\le1/2$. Put $A=|h|W>0$, $\beta=\max(\lambda,\rho)$, $m=|S|$. In this range the translation baseline is $\lambda$.

A completed block is exactly the §239/241 sequence of translations and even reflection first returns in their legal order, followed by one odd first return. A first return ends at its first hub, possibly a different hub. For endpoints $u,w$, translation count $k=a+b$, total positive odd reflection count $j$, displacement $D=ap-bq$, translation reward $T=k\lambda+hD$ and actual duration $\tau=k+j$, write

$$
H(a,b)=T-\tfrac12(|D|-W)_+,\qquad r_e=H(a,b)+j\rho,\qquad r_e-\beta\tau\le A.
$$

Supply a feasible hub self-loop block, its skeleton and counts, with $r_e/\tau=\beta+\eta$, $\eta\in K$, $\eta>0$. This is a finite witness. It is physically repeatable: take phase $x=-D/2$ if $|D|\le W$, otherwise $x=-\operatorname{sign}(D)R$, use the sharp ordering of V §229.2, and then the odd excursion. Even excursions preserve phase, including hub-changing ones. The block fixes this phase and realizes its envelope reward.

Choose an integer $B\ge1$ with $B\eta\ge2mA$. Form the finite multigraph $\Gamma_B$ on $S$, retaining every feasible tuple $(u,w,k,j)$ with $k+j\le B$, every $a=0,\ldots,k$, and one physical skeleton per tuple. Each arc has duration $\tau$ and reward $r_e$. Enumerating physical unlabelled skeletons, or the §239 parity first-return automaton with bounded counters, constructs it exactly. Full even-excursion costs and endpoints remain. Define

$$
U=\max\left(\beta,\max_{C\text{ directed simple cycle in }\Gamma_B}\frac{\sum_{e\in C}r_e}{\sum_{e\in C}\tau_e}\right).
$$

**lemma 243.1 (finite cap and potentials).** $U\in K$ is computable and $U\ge\beta+\eta$. It equals the supremum of scalar cycle ratios over all completed-block tuples without a cutoff. With $w_e=r_e-U\tau_e$, there are computable potentials

$$
0\le\psi(v)\le(m-1)A,\qquad c_e=\psi(w)-\psi(u)-w_e\ge0\quad(e:u\to w\text{ short}).
$$

For every long block $\tau>B$, the same definition gives $c_e\ge\eta\tau-mA>\eta\tau/2$.

Proof. The witness obeys $\eta\tau\le A$, so it is included and supplies the lower bound on $U$. A simple hub cycle has at most $m$ arcs and excess over $\beta$ at most $mA$. If one arc has duration $>B$, its ratio is $<\beta+\eta/2<U$. Every other simple cycle is already in $\Gamma_B$. Decompose general cycles with their actual durations. Short weights have no positive cycle. Add a nonphysical zero-weight root to all hubs and let $\psi$ be maximum path weight; deleting nonpositive cycles leaves a simple path. Every arc weight is at most $A$, yielding the potential bound and inequalities. For a long block use $r_e\le\beta\tau+A$, $U\ge\beta+\eta$ and the same potential range to obtain the asserted time-proportional slack. $\square$

## 244. Exact physical phase viability and equality at the cap

Write a finite incoming Bob row as $(c+x/2,c-x/2)$ with $x\in I=[-R,R]$. Literal column minima give translation phase $\operatorname{clip}_I(x+d)$ and center gain $t-\operatorname{dist}(x+d,I)/2$; a $J$ edge negates phase and gains $\rho$. By V §229.2, even excursions allow the same sharp translation ordering. For every block its attainable row envelope is

$$
f_e(x)=-\operatorname{clip}_I(x+D),\qquad g_e(x)=T+j\rho-\tfrac12\operatorname{dist}(x+D,I).
$$

At each specified incoming phase this dominates both output columns for every other ordering on the given skeleton. It need not be one ordering valid for all phases. Successive envelopes can nevertheless be realized by a predetermined physical word, choosing orders from the virtual phases before Bob responds; monotonicity dominates the original word.

Put $d_e=\operatorname{clip}_{[-W,W]}D$ and $A_e=I\cap(I-d_e)$. This is a closed nonempty interval, a singleton if $|D|\ge W$. Directly in the three displacement ranges,

$$
r_e-g_e(x)=\tfrac12\operatorname{dist}(x,A_e),\qquad x'=-x-d_e\quad(x\in A_e).
$$

Call a short arc critical when $c_e=0$. Lift those arcs by $o\in\{1,-1\}$ and $y=ox$:

$$
(u,o,y)\longrightarrow(w,-o,y+od_e),\qquad y\in oA_e,\quad y,y+od_e\in I.
$$

This is exactly the finite-mode, bounded one-coordinate closed guarded-translation problem of III Theorem 182.1. All data lie in $K$, including singleton contacts. Its unit edge lengths are used only for viability. Rewards and means continue to use $\tau_e$. Let condition $(P)$ mean that this critical lifted graph has an infinite real path. The cited theorem decides $(P)$, equivalently arbitrarily long finite paths. No finite-state feasible-word language or periodic phase orbit is assumed. Unlike the old condition $(C)$, $(P)$ does not require every minimum-clock graph $C_k$ to contain a cycle.

**theorem 244.1 (exact endpoint-envelope equality criterion).** Under §243's model and supplied strict witness,

$$
V=U\quad\Longleftrightarrow\quad(P).
$$

On equality the exact original value is the computed $U\in K$, and all five comparisons with a represented field threshold are decidable. On failure a terminating exact search returns rational $\varepsilon>0$ with $V\le U-\varepsilon$. The conclusions hold for all four independently free/prescribed Alice and Bob start conventions, at all large physical horizons.

Proof. Every envelope block, short or long, has the exact identity

$$
g_e(x)=U\tau_e+\psi(w)-\psi(u)-c_e-\tfrac12\operatorname{dist}(x,A_e).
$$

All losses are nonnegative by Lemma 243.1. Before the first and after the last visit to $S$ there are at most two pure-type pieces. The unfinished middle following the last odd return contains translations and even excursions. As in §241 these pieces together have center gain at most $\beta$ times their physical length plus $3A$. The terminal correction $-|x|/2$ is nonpositive. Replace completed blocks by their attainable envelopes, retain the genuine boundary matrices, and telescope the bounded potentials. This gives the uniform all-word upper bound $V\le U$. No even excursion has been deleted or made zero-time and no hubs identified.

If $(P)$ holds, use its infinite tight path. Every whole-block prefix gains exactly $U$ times its duration plus the bounded potential difference. Block lengths are at most $B$, so partial physical blocks have uniformly bounded errors as well; the free terminal correction is bounded. A fixed legal Alice connector reaches the initial hub. The actual row after the connector need not equal the chosen virtual finite row: min-plus monotonicity and scalar equivariance preserve their initial sup-norm error under the whole predetermined suffix. Thus the same rate $U$ holds from the literal zero row. Translation paths connect all hubs and an odd excursion flips the sheet, so both needed orientations are available; alternatively change the auxiliary orientation globally. For prescribed Bob start, replace the first edge of a free-start optimum by the edge from the prescribed start with the same destination. Complete two-state Bob makes this legal with bounded error, at most $R+\max(p,q)$, independently of the word. Fixed Alice connectors give the other starts. This uses whole offline minima, with no observation of Bob's chosen edge. Hence $V=U$.

If $(P)$ fails, some $N$ admits no zero-loss word of $N$ short blocks: otherwise finite branching of labels and compactness of $I$ with closed guards produce an infinite tight path. For each compatible $N$-arc word, minimize over $x\in I$ the continuous piecewise-affine loss

$$
L_N(x)=\sum\left[c_e+\tfrac12\operatorname{dist}(x_e,A_e)\right],\qquad x_{e+1}=f_e(x_e).
$$

Pull back clipping and guard endpoints, subdivide intervals and evaluate endpoints over $K$. The minimum $\delta_N$ over this finite word family is positive exactly when it has no zero; if the family is empty set $\delta_N=1$ (the bound is vacuous). Searching $N$ for positive minimum terminates on the negative branch. Partition a completed-block sequence into $N$-short-block chunks and long blocks, attaching to each long block the preceding remainder of fewer than $N$ short blocks. Leave only a final remainder of duration at most $(N-1)B$ uncharged. A chunk loses at least $\delta_N$ in duration at most $NB$; a long block of duration $\tau>B$ with its remainder has duration at most $N\tau$ and loses more than $\eta\tau/2$. Thus apart from that bounded remainder, loss per unit physical time is at least

$$
\varepsilon_0=\min\left(\frac{\delta_N}{NB},\frac\eta{2N}\right)>0.
$$

Exact order finds rational $0<\varepsilon<\varepsilon_0$. Since $\varepsilon<\eta\le U-\beta$, the unmatched and boundary pieces have gain at most $(U-\varepsilon)$ times duration plus $3A$. Summing gives $F(w)\le(U-\varepsilon)|w|+O(1)$ uniformly over all words/horizons and starts. Long blocks cannot evade the short-path obstruction by rare bridges: they lose proportionally to their real duration. This proves the strict alternative and the theorem. $\square$

## 245. A decidable exact-value class without a supplied witness

**corollary 245.1 (central tilt with reflection baseline no larger).** On the entire range $\rho\le\lambda$ membership in the following exact-value class is decidable: the baseline branch of §241, or its strict branch satisfying $(P)$. The algorithm returns $V=\lambda$ in the first case and $V=U$ in the second. On the strict branch failing $(P)$ it returns the cap and rational strict gap, leaving the exact lower value open.

Proof. If there is no odd first return then §241 gives $V=\lambda$. Otherwise let $r$ be the actual shortest odd first-return length. Exactly,

$$
\rho\le\lambda-A/r\ \Longrightarrow\ V=\lambda,\qquad
\lambda-A/r<\rho\le\lambda\ \Longrightarrow\ V>\lambda=\beta.
$$

Equality is included in the first branch. In the second enumerate §241's self-loop blocks: a shortest odd excursion $v\to w$, a translation loop $\gamma$ at $w$, a translation path $z:w\to v$, ordered as $\gamma^n,z,\mathrm{odd}$. Translation counts form an arithmetic progression. With $s=\operatorname{sign}(h)$, irrational rotation provides counts $D=s(W+e)$ with $e>0$ arbitrarily small. Their excess tends to $A+r(\rho-\lambda)>0$, so exact enumeration terminates with a strict witness. The sharp ordering realizes its field reward physically; at $|h|=1/2$ the outside-displacement deficit vanishes and the same search works. Apply Theorem 244.1. For $\rho>\lambda$ that theorem still applies whenever a strict witness above $\beta$ is supplied or found, but completeness of that witness search is not asserted. $\square$

## 246. An exact family requiring an even hub change

The controller topology is the triangular example of VI Proposition 241.3; the weights and global exact-value family below are the new specialization. Let $G_T$ be $u\to v\to z\to u$, every position permitting $P,N$. Let $G_J$ have exactly $u\to x\to v$, $v\to y\to u$ and $v\to v$, with $x,y$ outside $G_T$. There are five vertices and $S=\{u,v\}$. Both subgraphs are strongly connected and the union primitive. Its reflection first returns are exactly the two length-two cross-hub even paths and the odd length-one loop at $v$. Every completed block ends at $v$; after the first, every block starts there.

**theorem 246.1 (exact value outside the all-count clock condition).** For any represented parameters

$$
p>0,\quad 2p/5<q<p,\quad p/q\text{ irrational},\quad0<h<5/14,\quad
W=2p,\quad R=p,\quad\lambda=\rho=0,\quad t_P=hp,\quad t_N=-hq,
$$

the literal original value is $V=2hp/5$. Condition $(C)$ fails, but $(P)$ holds with $B=20$. The optimizer uses an even hub-changing excursion with its full cost.

Proof. Here $A=2hp$ and $W\ge p+q$. At translation count one the sole minimum-cost arc is $u\xrightarrow{T}v\xrightarrow{J}v$, so $C_1=\{u\to v\}$ is nonempty acyclic. The recurrent $v\to v$ minimum reflection count is $j_{\min}(k)=1$ if $k\equiv0\pmod3$, and $3$ otherwise. Indeed cost one permits only the final $v$ loop, requiring translations to return to $v$. For residue one use $v\to y\to u$, then the $k$ translations to $v$, then the loop; for residue two translate $v\to u$, then $u\to x\to v$, then the loop. Every extra even excursion costs at least two.

Put $v_*=2hp/5$. All recurrent rewards obey $H(a,b)\le2hp$. At $k=0$ the rate is zero; at $k=1$, $j\ge3$ gives at most $hp/4<v_*$. At $k=2$, $j\ge3$ gives at most $v_*$, attained by $a=2,b=0,j=3,D=W$. At $k=3$, $j\ge1$; the only potentially competitive counts satisfy

$$
\frac{H(3,0)}4\le\frac{p(3h-1/2)}4<\frac{2hp}5,\qquad
\frac{H(2,1)}4\le\frac{h(2p-q)}4<\frac{2hp}5.
$$

These strict inequalities are respectively $h<5/14$ and $q>2p/5$. Counts $a\le1$ have $D\le p$ and $H\le hp$, giving at most $hp/4$. At $k=4$, $j\ge3$ gives at most $2hp/7$; at $k\ge5$, $j\ge1$ gives at most $2hp/6$. In these divisions assume a nonnegative reward; any negative numerator has rate at most zero at every larger duration. Thus these bounds cover every actual $j$, not only minimum clocks. A first block starting at $u$ occurs only once and contributes at most $A$ excess. Unfinished/boundary pieces have bounded excess above zero. This proves the all-length upper rate $v_*$.

Repeat the five actual edges $v\xrightarrow{P}z\xrightarrow{P}u\xrightarrow{J}x\xrightarrow{J}v\xrightarrow{J}v$. From phase $-p$ the translations pass through $0$ to $p$, the even $u\to v$ excursion preserves $p$, and the final reflection returns to $-p$, gaining $2hp$ in five time units. Bounded row/connector comparisons give the same lower rate at every large physical horizon and for every start. The orientation lift closes after ten edges. This proves $V=v_*$.

Use this block as witness with $\eta=2hp/5$, $m=2$, $A=2hp$; $B=20$ satisfies $B\eta=2mA$. Every arc ends at $v$, so simple cycles are $v$ loops, and the above bounds give $U=v_*$. The maximum-path potentials are $\psi(u)=0$, $\psi(v)=hp/5$. The $u\to v$ tuple $(k,j,a)=(1,1,1)$ has weight $hp/5$. Other such arcs have no larger weight: $k=0$ has negative weight, $k=2$ needs $j\ge3$ and has weight at most zero, $k=3$ cannot use $j=1$ and has negative weight, and $k\ge4$ has duration at least five and reward at most $2hp$. The recurrent critical tuple is precisely $(2,3,2)$, with guard $\{-p\}$ and physical fixed phase $-p$. Its lift alternates $(v,+,-p)$ and $(v,-,p)$; the other critical arc is transient. Thus $(P)$ holds. $\square$

For $p=3,q=\sqrt2,h=1/4$, the actual matrices and values are

$$
P=\begin{pmatrix}9/4&21/4\\9/4&-3/4\end{pmatrix},\quad
N=\begin{pmatrix}-3\sqrt2/4&3-3\sqrt2/4\\3+\sqrt2/4&\sqrt2/4\end{pmatrix},\quad
J=\begin{pmatrix}3&0\\0&3\end{pmatrix},\quad V=3/10,\quad A=3/2,\quad \psi(v)=3/20.
$$

From the literal zero row at $v$, $j\ge1$ repetitions have phase $-3$, center $3(j-1)/2$ and free-terminal score $F((PPJJJ)^j)=3j/2-3$.

## 247. A strict phase obstruction to the scalar endpoint cap

**proposition 247.1 (the added-loop controller).** Add exactly one original $J$ self-loop at $u$ to the concrete fixture of §246. Then the finite endpoint-envelope cap is $U=9/20$, but

$$
\frac3{10}\le V\le\frac{1431}{3200}<\frac9{20}.
$$

The exact lower value in this interval is not asserted.

Proof. Both subgraphs stay strongly connected and the union primitive. Odd first returns are now the loops at $u,v$, and even cross-hub clocks stay two. The old physical five-edge witness still supplies $\eta=3/10$, $B=20$. Both $C_1=\{u\to v\}$ and $C_2=\{v\to u\}$ are nonempty acyclic. Take $\psi(u)=3/20$, $\psi(v)=0$. The potential inequalities at $U=9/20$ hold for every count and length: for $k\ge4$, $r_e\le3/2$, $\tau\ge5$, so weight is at most $-3/4<-3/20$; at $k=0$, cost-one hub loops have weight $-9/20$ and cross-hub blocks have $j\ge3$; at $k=1$, only $u\to v$ has $j=1$, maximum reward $3/4$ and weight $-3/20$, while all other tuples have $j\ge3$; at $k=2$, only $v\to u$ has $j=1$, maximum reward $3/2$ and weight $3/20$, while all other tuples have $j\ge3$ and weight at most $-3/4$; at $k=3$, reward at most $3/2$ and duration at least four give weight at most $-3/10$. Negative rewards obey these shifted-weight bounds directly.

The only critical arcs are $A:u\to v$ with $(k,j,a)=(1,1,1)$, $D=3$, guard $[-3,0]$, tight map $x'=-x-3$; and $B:v\to u$ with $(2,1,2)$, $D=6$, guard $\{-3\}$, map $x'=-3$. In the second arc $H=3/2$ forces those counts uniquely. Their scalar cycle has reward $9/4$ in duration five, proving the cap exactly. A tight path must alternate them. After $B$, phase at $u$ is $-3$; $A$ sends it to $0$ at $v$, disabling $B$. Three tight arcs are possible, four are not. Therefore $(P)$ fails. Endpoint-dependent cycle means alone do not compute the true value.

For an explicit gap, the minimum positive slack among noncritical arcs of duration at most twenty is $\sigma=9/20$. Here is a direct exhaustive-by-count certificate: $k\ge4$ gives slack at least $3/5$; for $k=0$ cost-one loops have slack $9/20$ and other tuples have more; for $k=1$ the other cost-one label has slack $(3+\sqrt2)/4$, while cost at least three gives slack at least $9/10$; for $k=2$ other cost-one counts give at least $(3+\sqrt2)/4$, and cost at least three gives at least $3/5$; for $k=3$, cost-one arcs are hub loops with $H\le(6-\sqrt2)/4$, giving slack at least $(6+5\sqrt2)/20>9/20$, while cross-hub cost at least three gives at least $21/20$. Equality is attained by a cost-one $J$ loop.

Any four-short-block word containing a noncritical arc loses at least $\sigma$. The actual clipping maps give, on all $x\in[-3,3]$, $L_{ABAB}(x)=3/2+|x|/2$ and $L_{BABA}(x)=3+x/2$, both with minimum $3/2$. Hence $\delta_4\ge9/20$ (in fact equality, using a $u$ loop followed by $ABA$ from phase zero). Theorem 244.1 gives $\varepsilon_0\ge9/1600$, so choose $\varepsilon=9/3200$ to get the upper bound. The five-edge witness gives the lower bound. $\square$

## 248. Antecedents, exact replay and the remaining lower-value branch

The paired-sign certificate V §231.2 fails on the $v$ loop and alphabet dominance §231.1 fails for $h<1/2$. Condition $(C)$ fails at $C_1$. The old optimal III §182.6 matrix cycle cap also does not return §246's value: on both reachable orientation sheets the all-$P$ triangle gives lines $hp+ap$ and $hp-ap$ at trial slope $a$, so $\Lambda(a)\ge hp+p|a|$. At $a=0$ every original edge has uncut center reward at most $hp$, hence $\Lambda_*=hp>2hp/5$ (concretely $3/4>3/10$). This is a new exact lower-value family beyond that older equality-only output. The new construction first groups physical clocks, then tests phase attainability. The graph topology itself is inherited from VI Proposition 241.3.

The source authors own the ordinary analytic deduction; this editor compacts it. V §229.2 supplies the sharp row ordering, §§230–232 the prior clock/continuous-phase distinctions, and III Theorem 182.1 the existing MSO/rotation-word viability decision, including singleton guards and both orientations. That theorem is applied as a mathematical result, not reimplemented by replay. VI §§241–242 supply the baseline and onset. No external priority or general Q6.1 solution is claimed.

The complete proof, standard-library exact replay, independent audit and independent physical-edge replay remain in persistent research storage. Exact input digests: `q61/proof.txt` SHA-256 `f614332bdb03cadade44cb5b35b6abb5738702b961eab8a9b913ed22d5876dd4`; `q61/replay.py` SHA-256 `cd882b32c6210eb6c5c9acf3a0faf54c19e1e509d0d3f1231396e1cedfd2faf7`; `q61/replay-result.json` SHA-256 `c0bb2d23a7ee9334cd91643dc595673895375741f77698e5b28a3d5f3b2d0d3e`; `q61-audit/audit.txt` SHA-256 `a773e8b69ac7921afdd99286502863708c2ff517a3e273b18b5249eadb414c2a`; `q61-audit/independent-check.py` SHA-256 `197af9f587ce2c487ae01b689cbe7a30126dca80ee2d899dd630feef213396fe`; `q61-audit/independent-check.stdout.json` SHA-256 `ff7cf132fffda454c6f7dffe5114dba97bd282c266fc129987ca57b2b5196c42`. Replay checks the explicit fixtures, clocks through $B=20$, caps/slacks, exact phase contacts, literal offline matrices and scores. The independent check enumerates individual physical edges and propagates rational affine domains/losses over the whole interval. These finite checks corroborate the examples; the analytical proof supplies the universal cutoff, equality and strict-gap assertions. Production uses the supplied independent audit and one serial native Theory writer, with no extra agent, Oracle or Lean invocation.

For every stated model with $\rho\le\lambda$, the baseline is decided by §241, and on its strict branch this algorithm terminates, computes $U\in K$, decides equality versus strictness and returns a rational gap on strictness. Only on equality does it compute the full value and all closed field-threshold comparisons. Computing the exact lower $V$ and deciding its field membership on the branch failing $(P)$ remain open. For $\rho>\lambda$, absent a strict witness above both baselines there is no new complete search claim. Higher-dimensional Bob and arbitrary original Q6.1 remain open. No periodic optimizer, finite-state phase reduction, Lean/kernel or frozen coverage is asserted.

## 追加锚（本行以下为增补区）

## 249. The exact lower value of the added-loop strict-cap family

This append starts from `083131d03947731637f8a985caae1ae197795992`, after §248. Original attribution remains Tom Meyerovitch and Aidan Young, *Rationality and computability of the covering radius for sofic shifts*, [arXiv:2603.21449v1, §4 equation (6) and Question 6.1](https://arxiv.org/html/2603.21449v1) (CC BY 4.0). The numerical antecedent is VI Proposition 247.1; VI §244 supplies the general endpoint-cap viability criterion. The following evaluates that antecedent and related families on its previously unresolved strict side.

Use the literal matrices $Q(d,t),J$ of §241. Alice's translation positions are $u\to v\to z\to u$, each allowing both $P,N$. Its reflection edges are exactly $u\to u$, $v\to v$, $u\to X\to v$, $v\to Y\to u$, all labelled $J$, with $X,Y$ distinct from the translation vertices. Thus $S=\{u,v\}$, both supplied subgraphs are strongly connected, and the union is primitive. Every original edge has duration one. Bob has both vertices and all four transitions; his response is a whole offline walk. Both terminals remain free, and either initial vertex may independently be free or prescribed. Parameters are represented in the fixed real field $K=\mathbb Q(\sqrt2)$.

**theorem 249.1 (exact value below the scalar cap, with genuinely infinite phases).** Suppose $p>q>0$, $p/q$ irrational, $R=p$, $W=2p$, $0<h<1/2$, and $t_P=c+hp$, $t_N=c-hq$, $\lambda=\rho=c$. For all four start conventions the original limit exists and

$$
V=c+hp/2,\qquad U=c+3hp/5,\qquad U-V=hp/10>0.
$$

Here $U$ is §243's finite endpoint-envelope cap and §244's condition $(P)$ fails. In particular the main family $c=0,h=1/4$ has $V=p/8<U=3p/20$ for every such $p,q$; Proposition 247.1's $p=3,q=\sqrt2$ fixture has exactly $V=3/8$, $U=9/20$, gap $3/40$. All field-threshold comparisons, including equality, are decidable on this subclass. The actual zero-row reachable phases are infinite and dense in an interval; even an actual maximizing infinite word can have dense phases and infinitely many reflections.

Proof. Subtracting $c$ from every matrix entry subtracts exactly $nc$ from a length-$n$ response and leaves phases unchanged. Work with $c=0$. For a finite row $(m+x/2,m-x/2)$, direct column minima give $y=\operatorname{clip}_{[-p,p]}(x+d)$ and center gain $g=hd-|x+d-y|/2$ for a translation; $J$ gives $y=-x,g=0$. The free-terminal score is $m-|x|/2$. This is the minimum over all responding prefixes in each destination column; no response is restarted at a hub.

Put $L=hp/2$, and define on the entire closed interval $[-p,p]$

$$
\begin{aligned}
H_u(x)&=h(p/2+x/4+3|x|/4),&H_v(x)&=h(3p/2+x/4-3|x|/4),\\
H_z(x)&=h(p+x),&H_X(x)&=L+H_v(-x),\qquad H_Y(x)=L+H_u(-x).
\end{aligned}
$$

All five potentials lie in $[0,2hp]$. For each physical edge $a\to b$ set $\ell=L+H_b(y)-H_a(x)-g$. With $\zeta=x+d-y$ and $E(\zeta)=|\zeta|/2-h\zeta\ge0$, exact substitution gives

$$
\begin{aligned}
u\to v:&\quad\ell=(3h/2)[p-(-x)_+-y_+]+E(\zeta),\\
v\to z:&\quad\ell=(3h/2)x_++E(\zeta),\\
z\to u:&\quad\ell=(3h/2)(-y)_++E(\zeta).
\end{aligned}
$$

For $d=p$, the first bracket is zero: $y=x+p$ for $x\le0$ and $y=p$ for $x\ge0$. For $d=-q$, $y\le x$ and $(-x)_++y_+\le p$ for both signs of $x$. Hence every translation slack is nonnegative, including clipping and endpoint contacts. Each hub $J$ loop has $\ell=h(p-x)/2\ge0$. The four individual cross-hub edge slacks, in order $u\to X,X\to v,v\to Y,Y\to u$, are

$$
h(2p-3|x|/2),\quad0,\quad3h|x|/2,\quad0.
$$

Thus every actual edge obeys the inequality on every real entering phase, and telescoping proves $F(w)\le |w|L+2hp$ for every word, including starts at $X,Y$. Both edges of each even hub change retain their own time and slack.

For equality use the eight original edges

$$
w:\quad u\xrightarrow P v\xrightarrow J Y\xrightarrow J u\xrightarrow P v\xrightarrow J v\xrightarrow P z\xrightarrow P u\xrightarrow J u.
$$

At virtual phase $-p$ its phases are $-p,0,0,0,p,-p,0,p,-p$; all four translations are uncut, the gain is $4hp$, and every edge slack is zero. From the literal zero row its first copy has total overshoot $p$ and ends at $-p$; all subsequent copies are uncut. Exactly $F(w^j)=4jhp-p$ for $j\ge1$. The eight possible partial copies have bounded corrections, giving the rate at every sufficiently large physical horizon. A fixed connector from any Alice start to $u$ changes this by a bounded amount: actual min-plus maps preserve componentwise sup-norm row differences. For a prescribed Bob start, replace only the first edge of a free-start minimizing response, keeping its first destination and the rest of its walk. Completeness gives $0\le F_{\rm fixed}(w)-F_{\rm free}(w)\le2p$ for nonempty words. This proves all start assertions without a finite-row calculation at a singular row.

The scalar cap and its strict phase obstruction follow from §250 below at zero reflection premium; its proof covers every physical block duration, and its two critical arcs lie within §243's cutoff. For $c=0$, the five-edge self-block $v\xrightarrow P z\xrightarrow P u\xrightarrow J X\xrightarrow J v\xrightarrow J v$ has gain $2hp$ and duration five at phase $-p$. It supplies $\eta=2hp/5$; with $m=2,A=2hp$, $B=20$ satisfies $B\eta=2mA$ as required by §243.

For genuine phases put $L_0=p+q<2p$. On each translation position choose $P$ for $x<L_0/2-p$ and $N$ otherwise in the centered band $[-L_0/2,L_0/2)$. Both choices are uncut; this is irrational rotation by $p$ modulo $L_0$. From the literal zero phase its orbit, and its every-third-step subsequence at $u$, are dense. To retain density at the maximizing rate, note that $w$ sends every phase in $[-p,p]$ to $-p$. After an initial $w$, at stage $j$ use $j^3$ copies of $w$, then $3j$ uncut translations back to $u$, then its $J$ loop. The first exploratory $P$ sends $-p$ to zero; thereafter use the centered rotation. These runs contain arbitrarily long prefixes of its dense orbit. Through stage $J$ there are $O(J^2)$ exploratory steps, order $J^4$ optimizing steps, and $O(J)$ bounded reset errors. Bounded one-step gains give rate $L$ also during partial stages. The odd exploration loop switches the auxiliary orientation sheet, so both sheets are visited infinitely often. All choices are computed from virtual rows before Bob responds. Exact topology and field tests decide subclass membership; the formula decides every field-threshold comparison. Restore $c$. $\square$

## 250. All central positive tilts with a positive reflection premium

**theorem 250.1 (strict-cap value across a premium interval).** On the same physical controller let $p>q>0$, $p/q$ irrational, $R=p$, $0<h\le1/2$, $t_P=\lambda+hp$, $t_N=\lambda-hq$, and $r=\rho-\lambda\in[0,hp/3]$. Then for every original start convention

$$
V=\lambda+(hp+r)/2,\qquad U=\lambda+(3hp+2r)/5,\qquad U-V=(hp-r)/10>0.
$$

Condition $(P)$ fails, and the same eight-step period attains the value. This includes $\rho>\lambda$ with a supplied physical strict witness above both pure baselines.

Proof. Subtract $\lambda$, write $P_0=hp$ and $L=(P_0+r)/2$, and use the hub potentials

$$
\phi_u(x)=h(|x|-p)/2,\qquad\phi_v(x)=r/2-h|x|/2.
$$

Their common span is $L$. A completed block has actual translation count $k=a+b$, odd reflection count $j\ge1$, displacement $D=ap-bq$, duration $\tau=k+j$, and attainable count-envelope output $x'=-\operatorname{clip}(x+D)$ with gain $g=hD-E/2+jr$, $E=\operatorname{dist}(x+D,[-p,p])$. V §229.2 attains both columns on the same physical skeleton at each given entering row, including intervening even excursions. We check $g-L\tau\le\phi_w(x')-\phi_s(x)$ for every real $x\in[-p,p]$ and every feasible tuple.

The translation reward is at most $2P_0$ and $r<L$. For $k\ge4$ the shifted gain is at most $2P_0-5L+r=-P_0/2-3r/2\le-L$, so the potential span suffices. For $k=0,j=1$, hub loops preserve the even potentials and have shifted gain $r-L\le0$; for $j\ge3$ the gain is at most $-3(P_0-r)/2\le-L$. At $k=1,j\ge3$ it is at most $-P_0+r\le-L$ since $r\le P_0/3$. At $k=1,j=1$ the arc is $u\to v$: the negative label gives at most $-P_0\le-L$, and the positive label gives shifted gain zero for $x\le0$ and $-x/2$ for $x\ge0$. The potential changes are respectively $r/2$ and $r/2-hx/2$, which dominate.

At $k=2,j=1$ the arc is $v\to u$. Counts other than two positive labels have $hD\le P_0$, giving shifted gain at most $-L$. With $D=2p$, output is $-p$, $E=x+p$, shifted gain $(P_0-r)/2-(x+p)/2$, and potential difference $h|x|/2-r/2$. The latter dominates since $p-|x|\le x+p$ and $h\le1$. At $k=2,j\ge3$ the nonmaximal counts again lose at least $L$. For $D=2p$ the shifted gain is at most $(r-P_0)/2-E/2$. At $x=-p$ the smallest potential difference over hub pairs is $(r-P_0)/2$, realized at $u\to v$. Elsewhere the output stays $-p$, and the potential difference falls by at most $h(x+p)/2\le E/2$.

At $k=3,j\ge3$ the shifted gain is at most $-P_0\le-L$. For $k=3,j=1$ endpoints coincide. At most one positive label gives reward at most $P_0$, so the span suffices. With two, $D=2p-q$ and shifted gain $-hq-r-E/2$. On the uncut interval $[-p,-p+q]$, $|x+D|-|x|$ runs between $-q$ and $q$; beyond it, continuity and Lipschitz continuity give $||\operatorname{clip}(x+D)|-|x||\le q+E$. Thus the potential difference is at least $-h(q+E)/2$, which dominates. With three positive labels, output is $-p$, $E=x+2p$, and shifted gain $P_0-r-(x+2p)/2$. At $x=-p$ this is nonpositive since $h\le1/2$, while the same-hub potential difference is zero; thereafter the gain drops at slope $1/2$ and the potential difference can drop at most at slope $h/2$. This exhausts the tuples and closed phases.

Compose the attainable envelopes using min-plus monotonicity and scalar equivariance. The chosen orderings form one predetermined legal Alice word; column dominance bounds every original ordering. The displayed inequality telescopes along the composed envelope. Unfinished and outer pieces have gain at most $r$ times their actual duration plus a bounded constant, by §241's overshoot accounting. Since $r<L$, they cannot improve the rate. The eight-step period consists, cyclically, of duration-three and duration-five blocks from phase $-p$ back to $-p$, with gains $2P_0+r$ and $2P_0+3r$. It attains $L>r$; the same bounded-row, connector, first-Bob-edge and partial-period arguments of §249 give every start and horizon.

For the scalar cap set $U_0=(3P_0+2r)/5$, $\psi(u)=(P_0-r)/5$, $\psi(v)=0$. The shifted scalar allowance is $H(D)-kU_0+j(r-U_0)$, where $H(D)=hD-(|D|-2p)_+/2\le2P_0$ and $r<U_0$. For $k\ge4$ it is at most $-P_0-r$, and for $k=3$ at most $-(2P_0+3r)/5$, both strictly below the least potential difference $-(P_0-r)/5$. For $k=0,1,2$ and $j\ge3$, the respective bounds $3(r-U_0)$, $P_0-4U_0+3r$, $2P_0-5U_0+3r$ are also strictly below that difference. Cost-one hub loops are strict. The only tight tuples are $A:u\to v$, $(k,j,a)=(1,1,1)$, and $B:v\to u$, $(2,1,2)$. Their scalar cycle has reward $3P_0+2r$ in five steps, so the cap is exactly $U_0$. A physical five-edge self-block has rate $(2P_0+3r)/5>r$ and strict excess $2(P_0-r)/5$ above $r$, with excess $\eta=2(P_0-r)/5$ above $\beta=r$. Use §243's explicit cutoff $B=30$: $30\eta\ge8P_0=2mA$ for $m=2,A=2P_0$. Both critical arcs are included.

Their tight guards and maps are $A:x\in[-p,0],x'=-x-p$ and $B:x=-p,x'=-p$. A tight path must alternate them, but after $B$, $A$ sends $-p$ to zero and disables $B$. No infinite tight path exists, in either orientation. Adding $\lambda$ restores the formulas. $\square$

## 251. An open width interval whose exact optimum requires clipping

**theorem 251.1 (genuinely clipped strict-cap family).** Keep the same controller, $p>q>0$, $p/q$ irrational, $0<h<1/2$, and $\lambda=\rho=0$, $t_P=hp$, $t_N=-hq$. There is an effective represented $\delta_0>0$ such that for every represented $0<\delta<\delta_0$, with $W=2p-\delta$, $R=W/2$, one has $W\ge p+q$ and

$$
V=hp/2-\delta/8,\qquad U=(3hp-\delta/2)/5>V.
$$

The cap fails $(P)$. The eight original edges of §249 attain the true value with two strictly positive overshoots of exactly $\delta$ per period. The supremum rate over entirely uncut infinite completed-block paths is strictly smaller than $V$. All four original start conventions are retained.

Proof. Write $P_0=hp$, $c_\delta=P_0/2-\delta/8$, $A_\delta=(P_0/2+\delta/8)/(p-\delta)$. Initially restrict to $0\le\delta<p$, $c_\delta>0$, $A_\delta\le1/2$, $W\ge p+q$; all hold on an effective neighborhood of zero. Define

$$
\phi_u(x)=A_\delta(|x|-R),\qquad\phi_v(x)=A_\delta R-c_\delta-A_\delta|x|.
$$

For a completed-block count envelope use $x'=-\operatorname{clip}_{[-R,R]}(x+D)$, $g=hD-E/2$, and seek $g-c_\delta\tau\le\phi_w(x')-\phi_s(x)$. At $\delta=0$ these are §250's zero-premium potentials. Among feasible tuples of duration at most five, only three types can have equality at some phase: $u\to v,(k,j,a)=(1,1,1)$; $v\to u,(2,1,2)$; and $u\to v,(2,3,2)$.

Here is why all other types are strictly slack on the closed interval at zero. In §250's short-case bounds, $k=0$, $k=1,j\ge3$, and $k=3,j\ge3$ have strict span margin. The negative $k=1,j=1$ label and nonmaximal $k=2$ counts have strictly negative $hD$ or $hD<P_0$ where the span bound could be sharp. At $k=3,j=1$, at most one positive label has $hD<P_0$; two have residual margin at least $hq/2>0$ from the magnitude estimate; three have strict slack at $x=-p$ since $h<1/2$, and the slope estimate preserves it. At $k=2,j=3,D=2p$, the other hub pairs have strict margin at $-p$, and moving $x$ away makes gain fall at slope $1/2$, faster than a potential can fall. Finally $k=4,j=1$ cannot have $D=2p$: irrational $p/q$ would force $(a,b)=(2,0)$, incompatible with $k=4$. Since $h<1/2$, $H(D)$ attains $2P_0$ only at $D=2p$, giving strict span margin. Larger $j$ for fixed other data strictly decreases shifted gain. This verifies the asserted finite list without dropping any endpoint equality.

All duration-$\ge6$ envelopes have $g\le hW$. At zero, $g-c_\delta\tau\le-P_0$, whereas the potential difference is at least $-P_0/2$, giving a uniform positive margin. For small $\delta$ retain $c_\delta>0$ and $7c_\delta>hW+2A_\delta R$. Indeed the minimum potential difference is $c_\delta-2A_\delta R$, while $hW-6c_\delta$ bounds the shifted gain for all these durations; the margin is $P_0/2$ at zero. Each remaining duration-$\le5$ type has a strictly positive minimum at zero. Its minimum stays positive by continuity after rescaling $x/R\in[-1,1]$. This is effective: enumerate the finite feasible types, compute piecewise-affine endpoint minima over $K$, and bound their change by a computable Lipschitz constant on a small interval with $p-\delta$ bounded away from zero. The explicit rational functions, absolute values and 1-Lipschitz clipping maps give such bounds. Shrink a represented positive $\delta_0$ accordingly.

It remains to check the three exceptional types uniformly. For $D=p$, duration two, shifted gain is $\delta/4$ until $x=-\delta/2$, then falls at slope $1/2$. On $[-R,-\delta/2]$ the potential difference is exactly $A_\delta(p-\delta)-c_\delta=\delta/4$. Thereafter the output is fixed and the potential difference falls at most at slope $A_\delta\le1/2$. For both $D=2p$ types the output is always $-R$ and $E=\delta+x+R\ge\delta$. At $x=-R$ their shifted gains are respectively $c_\delta,-c_\delta$, exactly their potential differences. As $x$ increases the gain falls at slope $1/2$ while a potential difference falls at most at slope $A_\delta$. Hence every tuple obeys the inequality. The envelope-composition and boundary argument of §250 gives the all-word upper bound. At phase $-R$, the same duration-three and duration-five blocks each gain $2P_0-\delta/2$, each has exactly one overshoot $\delta$, and each returns to $-R$. They give the claimed rate, with the same transfer to literal starts and all horizons.

For the cap use $U=(3P_0-\delta/2)/5$, $\psi(v)=0$, $\psi(u)=2U-P_0$. The duration-two positive arc has scalar reward $P_0$ and the duration-three two-positive arc has scalar reward $2P_0-\delta/2$; both are tight and their scalar cycle attains $U$. At zero every other scalar type has strict slack by §250. For duration at least six the bound $H(D)\le hW$ gives a uniform strict margin; the finitely many shorter types retain strict slack on a computable smaller interval as above. The five-step self-block remains a physical positive witness of rate $\eta=(2P_0-\delta/2)/5$ above $\beta=0$. Shrink $\delta_0<P_0$ and use §243's explicit cutoff $B=30$: $30\eta\ge4hW=2mA$ for $m=2,A=hW$. Both tight arcs are included. The duration-three tight guard is $\{-R\}$ and output $-R$. The following duration-two arc from $-R$ outputs $R-p=-\delta/2\ne-R$ for $\delta<p$, disabling the next tight arc. Thus $(P)$ fails. The exact gap is $U-c_\delta=P_0/10+\delta/40>0$.

For the uncut assertion put $M=\max(2P_0/5,h(2p-q)/4)<P_0/2$. The $D=2p$ types are impossible without clipping because $W<2p$. Apart from the exceptional positive $u\to v$ duration-two arc, every uncut arc has gain/duration at most $M$: durations at least five use gain at most $2P_0$; $k=3,j=1$ uses $D\le2p-q$; other $k=2$ counts give at most $h(p-q)$ in at least three steps, with $(p-q)/3\le(2p-q)/4$; remaining short arcs have at most $P_0$ in at least four steps or nonpositive gain. A simple hub cycle containing the exceptional arc must have a return of duration at least three, so its rate is at most $(P_0+3M)/5<P_0/2$; other cycles have rate at most $M$. Remove simple hub cycles from any hub walk. In the remaining simple path there is at most one exceptional arc, of fixed duration two; arbitrary long ordinary remainder arcs still have rate at most $M$. This proves the same limiting upper bound without a bounded-duration assumption or a phase accessibility assumption. Shrink $\delta_0$ once more so that $(P_0+3M)/5<c_\delta$. Hence an uncut path cannot attain the optimum. $\square$

## 252. A true whole-completed-block duration reduction above both baselines

**theorem 252.1 (effective finite physical block alphabet).** In the general supplied-controller model of VI §241, assume represented $0<|h|\le1/2$, $W\ge p+q$, and a supplied repeatable physical completed-block cycle of rate $r_0>\beta=\max(\lambda,\rho)$. There is an effective integer $B$ such that restricting every completed block to its actual duration at most $B$ preserves the true value $V$, for all original start conventions. The resulting alphabet is finite but retains its continuous phase maps and rewards, including when the endpoint cap fails $(P)$.

Proof. Put $A=|h|W$. For each feasible ordered hub pair $(s,w)$ choose one shortest physical completed block, of duration $d_{sw}$, with a fixed skeleton and labelling. The finite vertex/parity automaton, or V §239's weighted construction with even excursions and a final odd first return, recognizes exactly these feasible pairs and computes such representatives by shortest paths. Let $G_{sw}(x)$ be its actual center gain for entering phase $x\in I=[-R,R]$. This is a finite piecewise-affine function computable over $K$.

Choose represented $z_0\in(\beta,r_0]$ and $C\ge0$ with

$$
C\ge A+W/2+\max_{s,w}\left(z_0d_{sw}-\min_{x\in I}G_{sw}(x)\right).
$$

Choose $B$ at least all $d_{sw}$ and all witness block durations, with $(z_0-\beta)B\ge2C$. These choices are effective by finite endpoint comparisons. Any block of duration $\tau$ has gain at most $\beta\tau+A$, and its output phase and that of a replacement differ by at most $W$. Subtract any real $z\ge z_0$ per actual step from every payoff, leaving phase unchanged. If $\tau>B$, the representative replacement improves each of the two output coordinates by at least

$$
(z_0-\beta)\tau-C+(z-z_0)(\tau-d_{sw})\ge (z_0-\beta)\tau/2.
$$

This compares both rows at the same finite entering phase; the $W/2$ term bounds the phase contribution in each coordinate. By min-plus monotonicity and scalar equivariance, replacing all long blocks increases the shifted ending row. The replacement word uses its own shorter physical duration in the shift; no artificial zero-time connector is introduced.

For clarity define $M_B(m)$ as the supremum center gain over all bounded-block words of admissible physical duration $m$, with any initial hub and any center-zero phase in $I$, and $V_B=\limsup_{m\to\infty,\,m\text{ admissible}}M_B(m)/m$. The finite tuples may use their attainable envelopes: at each given entering row an ordering realizes both columns on its actual skeleton, and all resulting choices can be fixed before Bob responds. Bounded-row comparisons, inclusion, and the witness give $r_0\le V_B\le V$; terminal minimum changes the center by at most $R/2$.

Use the replacement inequality at the real number $z=V_B\ge r_0\ge z_0$. For every $\varepsilon>0$ the limsup definition and bounded gains at the finitely many small durations give a finite $K_\varepsilon$ such that every bounded-block segment of duration $m$ satisfies $\mathrm{gain}-zm\le\varepsilon m+K_\varepsilon$. In particular the positive excess is $o(n)$ uniformly over all $m\le n$, even if shortened durations stay small or some integer durations are absent. The supremum includes every entering phase.

Decompose an arbitrary native $n$-edge word into completed blocks, one unfinished middle piece, and the two pure outer pieces of §241. If these other pieces have total duration $b$, their gain is at most $\beta b+3A$: even excursions preserve phase, translation overshoots telescope, and pieces outside hubs have one type. Replace the completed segment as above. Its original shifted gain is no larger than that of the shorter bounded segment, hence its original center gain is at most $z(n-b)+\varepsilon n+K_\varepsilon$. Summing gives total center gain at most $zn+\varepsilon n+K_\varepsilon+3A$, since $z>\beta$. Words without completed blocks obey the boundary bound directly. Terminal and start comparisons are bounded; take upper limits and then $\varepsilon\downarrow0$ to obtain $V\le V_B$. Thus $V=V_B$. Inclusion gives the same value when imposing the cutoff on the full native language. $\square$

For §249's main $h=1/4,c=0$ family one can take $z_0=r_0=p/8$. Shortest replacements for $(u,u),(u,v),(v,u),(v,v)$ are respectively $J,PJ,JJJ,J$, of durations $1,2,3,1$ and minimum gains $0,-p/4,0,0$. Here $C=2p$ and $B=32$ work. This bounds whole completed blocks, including arbitrary even hub changes and the final odd excursion, rather than only consecutive translation runs.

## 253. Sources, independent proofs and precise remaining scope

V §229.2 supplies count-envelope attainability and offline composition; V §230.1 already supplies a finite continuous-phase alphabet by shortening consecutive translation runs. Theorem 252.1 extends shortening to the total actual duration of a completed block. VI §§241–245 supply the baseline, onset, scalar cutoff and phase-viability criterion. Theorems 249.1–251.1 compute smaller exact physical values after that criterion fails for this controller; they do not replace its physical graph or independently maximize block rewards.

The zero-premium family was independently obtained in `q61-phase-potential.txt` (its $h=1/4$ hub-potential proof) and `q61/proof.txt` (its physical-edge proof for all $0<h<1/2$); this append credits that independent rediscovery once. `q61-positive-reflection.txt` supplies the premium extension and `q61-clipped-family.txt` the open width extension. The supplied independent audits and exact corrections are incorporated in this compact publication. The exact retained SHA-256 digests are: `q61-phase-potential.txt`: `40249df89a675d404331058678189c766e69f43e47905913acbed8b44985c289`; `q61/proof.txt`: `e3007f3979766939bca7e8b140d36c6f3304736c8f18d2231c7da7424ccb27ce`; `q61-positive-reflection.txt`: `7fa16bd0aaac829d34e3863d8180fc539a77e5bf9e45c6e0931411be00e2a116`; `q61-clipped-family.txt`: `8dd1b6aa4fed33a1d15ac4a544dd17555f730390b645ecd31d0a11a67812fc23`; `phase-potential-audit/audit.txt`: `ddc14de9a94df90cf142291ba746be2eeb13d1b75db3c9d52e00c5ed437e9bd0`; `clipped-family-audit/audit.txt`: `5521f0be0b1efbc779037b079352d1d6b92cdc3bd05911f0919b8a18046fca75`. The ordinary analytic deductions belong to those research authors; this writer compacts and publishes them, preserving their inputs in persistent research storage. No external priority search, new research agent, Oracle or Lean invocation is part of this publication.

The strict families decide all represented field comparisons by their displayed values, but no general exact-value algorithm or field-membership theorem for arbitrary failing-cap controllers follows. Theorem 252.1 retains a continuous phase optimization; it asserts neither a finite reachable-phase quotient nor a periodic optimizer for the general model. The original starts, finite physical durations and offline Bob minimum remain in every claim. General Q6.1, arbitrary Bob graphs, Q6.2, Lean/kernel and frozen coverage are not asserted.

## 追加锚（本行以下为增补区）

## 254. Exact optimization with a supplied finite potential template

**theorem 254.1 (exact optimization with a supplied finite potential template).** In the one-coordinate phase system of the proof below, given a finite breakpoint template over $K=\mathbb Q(\sqrt2)$, one can decide whether the optimum Bellman bound on the template equals the true long-time game value. Equality yields the exact value in $K$ and every closed $K$ threshold decision. Strictness yields a certified positive rational gap below the bound. The conclusions transfer to the stated primitive physical Alice graphs with complete two-state Bob, fixed starts and free terminal. The explicit offset-reflection family has a true optimum strictly below the earlier affine cycle cap.

Proof. The proof uses the ordered-field finite LP, the existing guarded-translation result of III §182, and the exact completed-block reduction in §252. Meyerovitch and Young retain attribution for the original question.

```text
Q6.1: decidable finite potential templates on continuous phase,
including clipped branches, and a new offset-reflection exact family
12 December 2026. Ordinary mathematical proposal for independent review.

0. Pin, attribution, and the exact new quantifier

All repository sources used below were read, without modification, from
/Users/macstudio/omega/trureturing-source-theories at immutable HEAD
68de81b4275c9cbc3232c24d5fa666ec93ff3500.
Write K = Q(sqrt(2)) in its positive real embedding.

The original offline graph game belongs to Tom Meyerovitch and Aidan
Young, Rationality and computability of the covering radius for sofic
shifts, arXiv:2603.21449v1, Section 4, equation (6), and Question 6.1,
https://arxiv.org/html/2603.21449v1 . Their authorship and CC BY 4.0
attribution are retained. Alice fixes the entire legal physical walk;
Bob subsequently minimizes over his entire responding walk. Terminals
are free. All original edges have duration one.

Precise pinned antecedents, all in docs/develop/theory/:
(A) MEYEROVITCH_YOUNG_ASSIGNMENT_THRESHOLD_AND_COUPLED_ROTATION_CONTINUATION_III.md,
    Sections 182.1--182.4, Theorem 182.1: decidable closed bounded
    one-coordinate guarded-translation viability, with arbitrary finite
    modes, signed or zero increments, and singleton guards. Its proof
    supplies an effective finite-track MSO interpretation of the bounded
    K lattice, including reachability to definable interval sets.
    Sections 182.5--182.6 supply physical row comparison and the older
    affine orientation-cycle cap. We reuse these results, not claim them.
    The effective word-theory input credited there is An. A. Muchnik,
    Yu. L. Pritykin and A. L. Semenov, Sequences close to periodic,
    arXiv:0903.5316v1, Theorem 3.1.6. Sections 184--187 already give
    exact subcap values, true uncut comparisons and reset accounting
    for their different three-matrix reflected family (184.1); no claim
    to originate subcap exact values or regeneration is made here.
(B) MEYEROVITCH_YOUNG_ASSIGNMENT_THRESHOLD_AND_COUPLED_ROTATION_CONTINUATION_V.md,
    Convention 229.1 and Theorem 229.2: literal centered rows, attainable
    count envelopes at every specified incoming row, simultaneous column
    dominance, and offline composition. Sections 239--240 keep even
    hub-changing excursions and all their physical reflection edges.
(C) MEYEROVITCH_YOUNG_ASSIGNMENT_THRESHOLD_AND_COUPLED_ROTATION_CONTINUATION_VI.md,
    Sections 241--245: physical model, baseline, endpoint-envelope cap,
    closed phase test and boundary-piece accounting. Theorems 249.1--251.1
    give the existing particular subcap potential families. Theorem 252.1
    gives a finite WHOLE-completed-block alphabet above both baselines;
    Section 253 explicitly leaves its continuous-phase optimization open.
    This is the pinned current result referred to in the brief as #1318.
(D) MEYEROVITCH_YOUNG_ASSIGNMENT_THRESHOLD_AND_COUPLED_ROTATION.md,
    Theorem 19.1: continuous affine-chart Bellman feasibility and physical
    regeneration for a supplied rotation conjugacy; exact finite K-LP
    interval checks are already used there.
(E) MEYEROVITCH_YOUNG_WEIGHTED_SYNCHRONIZED_QUADRATIC_STRIPS.md,
    Sections 12, 14, 16--18: affine rigidity, complete-edge physical LPs,
    real reset returns, and actual clock accounting under their supplied
    exchange/additivity/cover hypotheses.
(F) MEYEROVITCH_YOUNG_VARIABLE_POSITIVE_ADVANCES.md,
    Theorems 19.1 and 22.1: supplied separated or finitely marked translation
    losses and exact reset optimization for their respective classes.

The new inference is NOT the invention of PL potentials, LP checking,
rotation MSO, or row comparison. It is the following unrestricted finite
TEMPLATE quantifier and its application after (C)'s block cutoff:

  For every finite primitive Alice graph with finite K-valued 2-by-2
  matrices and complete two-state Bob, and every supplied finite K-valued
  breakpoint template, decide whether ANY continuous potential affine on
  that template certifies the true value. Coefficients and the candidate
  value may initially be quantified over R. If such a certificate exists,
  compute the true value in K and decide every closed K threshold.

The test includes arbitrary clipped branches and arbitrary tight-mode
graphs; it assumes neither an uncut rate formula, a rotation conjugacy,
an affine-rigidity theorem, separated positive losses, nor periodicity.
A deterministic finite-depth template rule makes this a decidable
subfamily of ORIGINAL inputs, rather than merely an enumerated promise.
Sections 7--8 give a new four-matrix offset-reflection parameter family
in that subfamily, strictly below the older optimal affine cycle cap.
No priority outside the inspected pinned antecedents is asserted.

1. General finite physical phase system

For a finite row A=(m+x/2,m-x/2), actual min-plus multiplication by
Q=(q_ij) gives
  b_j(x)=min(x/2+q_0j,-x/2+q_1j),
  f_Q(x)=b_0(x)-b_1(x),  g_Q(x)=(b_0(x)+b_1(x))/2.                (1)
The new row has phase f_Q(x), center m+g_Q(x), and terminal payoff
m+g_Q(x)-|f_Q(x)|/2. Induction at Bob's last edge proves that this
is the whole offline minimum, with both terminal states free.

Both functions in (1) are continuous and piecewise affine over K.
On each formula interval f_Q has slope -1, 0, or 1; g_Q is affine.
The only column switches are q_1j-q_0j. Moreover
  |f_Q(x)| <= max_i |q_i0-q_i1|                              (2)
for every real x, by comparing the two column minima using a minimizing
row index in each direction. For a finite nonempty alphabet let B be
the maximum on the right in (2), replacing B=0 by B=1. Then I=[-B,B]
contains zero and is invariant under every physical edge.

The abstract system used in Sections 2--5 has a finite directed mode
multigraph with a directed cycle, a positive integer duration tau_e on
each edge, and total maps f_e:I->I and gains g_e:I->R. All are continuous
finite K-piecewise-affine functions, and every formula slope of f_e is
in {-1,0,1}. A mode-compatible word is allowed from every x in I and
obeys x_{i+1}=f_{e_i}(x_i). Its gain is sum g_{e_i}(x_i), its duration
is sum tau_{e_i}. Let v be the limsup of maximal gain/duration over all
finite words as their durations tend to infinity, with any starting
mode and phase. This is a finite real number. Each edge has its ACTUAL
duration; no connector is a zero-time edge.

This includes actual finite matrix words as macros: their min-plus
product is again a finite 2-by-2 K matrix, but tau is their original
word length. It also includes (C)'s attainable completed-block envelopes
  f_e(x)=-clip_I(x+D_e),
  g_e(x)=k_e lambda+hD_e+j_e rho-dist(x+D_e,I)/2,
  tau_e=k_e+j_e,
where even hub changes and the final odd first return retain all their
original edges. Section 6 specifies the transfer back to the original
game; abstract v is not silently identified with an unrelated game.

2. The best bound on a fixed potential template is an exact finite LP

For EACH mode v supply a finite ordered set T_v subset I cap K containing
-B,B. Let P(T) be all real continuous functions phi_v on I that are affine
between consecutive points of T_v, with no sign or slope restriction.
Unknowns are their knot values theta_v,a and a real number c. Impose
  ell_e(x):=c tau_e+phi_w(f_e(x))-phi_v(x)-g_e(x) >= 0
                 for every e:v->w and every real x in I.        (3)
Normalize one chosen knot value to zero, using the invariance under a
common additive constant. Extra finite linear bounds, such as a global
1/2-Lipschitz constraint, could be added, but are not needed here.

For each edge refine its source by T_v, by its actual formula cuts, and
by the inverse images of T_w on every nonconstant formula piece. Constant
pieces evaluate phi_w at the exact constant output. The refinement is
finite over K and independent of the unknown knot VALUES. On each
closed refined interval (3) is affine in x, and its two endpoint tests
are linear inequalities in (c,theta) over K. Continuity makes endpoint
tests valid from either adjoining piece. Singleton contacts are retained.

This finite K-LP is feasible: choose all potentials zero and c at least
max_e,x g_e(x)/tau_e. Its infimum is finite: any feasible potential is
bounded and telescopes along any infinite mode walk, so c>=v, while v
is bounded below by min_e,x g_e(x)/tau_e. A finite feasible real LP with
finite optimal value attains its optimum. Ordered-field elimination or
exact LP over K returns the optimum c_T in K and an optimal phi in P(T)
with K-valued knot values. Linear feasibility and optimization here have
the same answer over K and R (Fourier--Motzkin elimination and exact
back-substitution suffice). Thus
                       v <= c_T.                              (4)
This step is finite optimization, not a search over rational guesses.

3. Tight paths with both isometries and resets are decidable

Fix the exact optimizer (c_T,phi). Refine as in Section 2. Each loss is a
nonnegative K-affine function on a closed interval. Its zero set is an
effectively computable closed interval, singleton, or empty. Every tight
transition consequently has a closed K interval guard and is either
  x -> s x+d,  s in {1,-1}, d in K,                            (5)
or a constant reset x->a, a in I cap K. All retain their original mode
endpoints and edge identities. Duplicated contacts represent the SAME
actual transition, never a manufactured one.

Here is a complete terminating decision for an infinite tight path.

(i) First discard resets and lift the isometries by o in {1,-1}, y=o x.
For an edge (5), o'=o s and
       y'=y+o'd,  with guard o J_e.                            (6)
All modes, increments and closed guards meet (A)'s Theorem 182.1.
If this isometry-only system has arbitrarily long paths, that theorem
gives an infinite tight real path, and the answer is YES.

(ii) Otherwise construct a finite graph R whose vertices are the lifted
constant reset pieces. Assign a constant piece orientation update o'=o;
this is just deterministic auxiliary bookkeeping and loses no physical
path. A reset vertex r ends at a specified lifted mode and exact phase
y_r in K. Put an arc r->r' exactly if an isometry-only finite path,
possibly empty, leads from that post-reset state to the source mode and
closed input guard of r'. This relation is decidable:
clear denominators of all guards, increments AND reset outputs as in
(A). A path starting at y_r remains in the scaled bounded K lattice.
The finite-track rotation-word interpretation of (A), Sections
182.2--182.4, defines the exact source point, target interval, and each
edge relation. Finite reachability from that point to some vertex of
that interval is an MSO sentence, using the usual intersection of all
edge-closed sets containing the point. The effective generalized almost
periodic word decision in (A), Section 182.3, decides it. This uses the
proved interpretation of Theorem 182.1, not just its yes/no viability
interface. A positive reachability answer can also be realized by finite
word enumeration from the exact reset output; hence bridge words are
recoverable without prescribing a length bound.

Return YES iff R has a directed cycle. Indeed a cycle concatenates actual
finite isometry bridges and the actual resets. Each reset fixes its
output phase, so this concatenation returns to the same mode and phase.
Conversely any infinite tight path in this case has infinitely many
resets: otherwise its suffix would contradict the negative answer in
(i). Its successive resets give an infinite walk in finite R, hence a
cycle. This proves both directions and termination.

It would be WRONG to apply (A)'s finite-degree reverse-path argument
directly to resets: a constant map can have infinitely many predecessors
in the dense lattice. The finite reset graph above is the required repair.

Bridge accounting: for every tight step, including every bridge step,
  g_e(x)=c_T tau_e+phi_w(x')-phi_v(x).
Thus a chosen reset cycle gains EXACTLY c_T times the sum of ALL its
original durations. We never take a reset-graph mean counting a bridge
as one time unit, nor optimize bridge rewards independently of phase.
No optimization of a separate uncut surrogate has been substituted.

4. Equality, strict rejection with a rational gap, and existential form

Theorem 1. For EVERY abstract system in Section 1 and EVERY finite template
in Section 2, the algorithm above decides c_T=v. On equality it computes
v=c_T in K. On strictness it computes a rational epsilon>0 with
v<=c_T-epsilon. Equivalently it decides the following existential statement:
  there exist c in R and phi in P(T) satisfying (3), such that their
  zero-loss graph has an infinite real path.                    (7)
No promise of a solution or of a periodic optimizer is required.

Proof. A tight infinite path telescopes (3) to gain c_T times duration
plus a bounded potential difference. Because tau_e>=1, its durations
tend to infinity, proving v>=c_T; combine (4).

If no infinite tight path exists, there is some N>=1 with no tight word
of N edges from any mode and phase in I. Otherwise finite branching of
edge labels chooses nested prefixes feasible at every depth; their
closed feasibility sets in compact I have nonempty intersection, giving
an infinite tight path. Losses are continuous and nonnegative. Therefore
  delta_N=min_{compatible |w|=N, x in I} sum_{e in w}ell_e(x_e)>0. (8)
There are finitely many words, and each composed loss is continuous
finite K-piecewise-affine; exact subdivision and endpoint evaluation
compute delta_N. Enumerate N until (8) is positive. This terminates on
this branch. Write tau_max=max tau_e. Chunks of N macro edges lose at
least delta_N in duration at most N tau_max. The final shorter chunk
has nonnegative loss; telescoping the bounded potentials gives
  v <= c_T-delta_N/(N tau_max) < c_T.                          (9)
Choose by ordered arithmetic a rational
0<epsilon<delta_N/(N tau_max). This is a genuine physical-time gap.

Finally any solution of (7) certifies v=c by the same two bounds. Since
c_T<=c and v<=c_T, it follows c_T=v. Conversely c_T=v implies tight
viability for EVERY optimal LP potential, since (9) forbids its failure.
Thus testing one K-valued optimizer decides existence even of arbitrary
REAL-valued coefficients and a real c in (7). This proves the theorem.

In particular, at equality all five comparisons <,<=,=,>=,> with ANY
represented z in K are decidable by comparing z with c_T. Singleton
guards and equality of thresholds are included. A negative answer is
only rejection by this template; it does not give the exact lower v.

5. A decidable subfamily of original inputs without a supplied potential

For any fixed integer d>=0, the following is an effective template rule
on each finite complete-two-state physical input. Choose I by (2).
At every mode start with {-B,0,B} and all outgoing column switches inside
I. For d rounds add inverse images of all target-mode cuts on all
nonconstant formula pieces, retaining source-mode cuts and all endpoints.
Ignore empty inverse images; constant pieces need no new cut. Each round
is finite and exact over K. Call the resulting template T_d.

Define C_d to be the set of these physical inputs for which c_{T_d}=V.
Theorem 1 and Section 6 give a terminating membership decision on EVERY
input, and exact V in K on members. Thus C_d is a genuinely decidable
subfamily of the original inputs. One may instead supply an arbitrary
finite template as additional data. The theorem does NOT decide whether
there exists SOME finite K breakpoint set at some unbounded depth, nor
assert that the union of C_d exhausts all inputs. No finite all-word
phase quotient is claimed.

6. Original quantifiers, native horizons, and the #1318 block application

For original physical edges tau=1, the phase system (1) is exact. Starting
with the literal zero row gives F_0(w)=center-|phase|/2. Terminal correction
is uniformly bounded by B/2. If a phase-x row is normalized by its minimum,
its coordinates lie between 0 and B. Min-plus monotonicity and scalar
equivariance give for every legal concatenation
  F_0(u)+F_0(v) <= F_0(uv) <= F_0(u)+F_0(v)+B.                 (10)
For free Alice starts the maxima satisfy A_{n+m}<=A_n+A_m+B. Fekete's
lemma applied to A_n+B gives the finite limiting value V; finite payoffs
bound it on both sides. Primitivity gives a common positive length L_0
and an actual connector of that length between every ordered pair of
Alice vertices. Prepending its bounded-score connector compares every
prescribed Alice start with the free-start maxima at length n-L_0 and
therefore gives the same limit.

Virtual rows used in Sections 1--4 cause no change to this game. For any
two finite rows A,C and any fixed whole suffix word w,
  ||T_w(A)-T_w(C)||_infinity <= ||A-C||_infinity.               (11)
Coordinatewise order and common scalar equivariance prove this directly
at every actual matrix. A connector reaching the chosen virtual path's
initial Alice vertex has fixed length and a finite resulting row. Its
sup-norm difference from the virtual row stays bounded through the
ENTIRE predetermined suffix. Consequently the abstract limsup v equals
the physical V. If tight viability supplies an infinite path, then for
EACH prescribed Alice start choose its fixed connector to that path.
That connector followed by the same predetermined physical suffix
attains V, with O(1) score error at all native horizons. The connector
and its bounded error may depend on the prescribed start.

For a prescribed Bob initial state, modify only the first edge of any
free-start minimizing response, keeping its destination and all later
edges. Complete Bob makes this legal. Its cost changes by at most
  D_0=max_{e,j}|q_0j(e)-q_1j(e)|.
Thus 0<=F_fixed(w)-F_free(w)<=D_0 for EVERY nonempty word. All limits,
thresholds and all-horizon assertions above hold for all four independent
free/prescribed start conventions, with free terminals. No finite-row
lemma is applied to a singular initial fixed-Bob row.

For the precise supplied-controller class of (C), Theorem 252.1, take
its ACTUAL witness r_0>beta=max(lambda,rho), with 0<|h|<=1/2 and W>=p+q,
and construct its B_252 exactly as stated there, including every feasible
ordered hub pair's physical replacement and real duration. Enumerate
all completed-block tuples of duration <=B_252 and their attainable
envelopes from (B). Apply Sections 2--4 to this finite alphabet with
tau=k+j, not tau=1. Theorem 252.1 proves its optimized v equals the full
original V, for all starts; hence our test decides whether ANY potential
on the supplied template is exact for that ORIGINAL game, even when
the endpoint cap fails (P). On YES return V=c_T and all closed thresholds.
On NO return c_T and a rational strict gap, leaving the lower V open.

For completeness, use of count envelopes in this paragraph is legitimate
even for potentials not monotone in phase. For each fixed sequence of
tuples, construct the envelope trajectory from its chosen virtual row.
At that incoming row one ordering attains BOTH columns and dominates
every competing ordering. Monotonicity propagates the componentwise
dominance through later envelopes, so the resulting whole original word
bounds the score of every competing ordering. Our potential telescopes
only along this composed envelope trajectory. We do NOT compare phi at
the phase of a dominated row. The chosen orderings and subsequent edge
choices depend on computed virtual rows, and can all be fixed before
Bob chooses his response. Every constituent edge and partial last block
has bounded length; all-horizon transfer is therefore preserved.

This settles a finite-template exact-value condition on the non-discrete
finite-block problem beyond the mere alphabet reduction. It does not
settle exact optimization for EVERY finite completed-block alphabet.

7. A new offset-reflection family, strict below the old affine cap

Theorem 2. Let p,q,h,t in K satisfy
  0<q<p, p/q irrational, 0<h<=1/2, hp/3<=t<hp.                (12)
Alice has one vertex and four distinct duration-one loops P,N,J,K0.
Bob has two vertices and all four transitions, including both loops.
Thus both graphs are primitive. Use these LITERAL payoff matrices:

  P = [[hp+p/2, hp+3p/2], [hp+p/2, hp-p/2]],
  N = [[-hq-q/2, -hq-q/2+p], [-hq+q/2+p, -hq+q/2]],
  J = [[p,0], [0,p]],
  K0= [[t+3p/4, t-p/4], [t+p/4, t+5p/4]].                  (13)

For all original start conventions and free terminals, the exact value is
                         V=(hp+t)/2.                          (14)
The older optimum affine orientation-cycle cap of (A), Section 182.6,
is Lambda_*=hp, strictly larger than V. This is an independently biased
reflection, not the common-center/common-reward J of (C)'s examples.
The family lies in C_1 from Section 5. From the literal free-Bob zero
row its reachable phase set is dense in a nontrivial interval, and there
is also an actual optimizing infinite word with a dense phase subset
and infinitely many reflections.

Proof of the universal upper bound. Use I=[-p,p]. Direct minima in (13)
give P: f=clip_I(x+p), g=hp-dist(x+p,I)/2;
N: f=clip_I(x-q), g=-hq-dist(x-q,I)/2;
J: f=-x, g=0;
K0: f=-clip_{[-p/2,3p/2]}(x)+p/2,
    g=t-dist(x,[-p/2,3p/2])/2.                               (15)
These maps all preserve I. Set L=(hp+t)/2 and c=L-t=(hp-t)/2.
Then 0<c<=t and 2c/p<=1/2 by (12). Define the continuous PL potential
  phi(x)=(2t/p)(x+p)              for -p<=x<=-p/2,
         t                       for -p/2<=x<=0,
         t+(2c/p)x               for 0<=x<=p/2,
         L                       for p/2<=x<=p.              (16)
Its range is [0,L]. We prove g_e(x)-L<=phi(f_e(x))-phi(x) for EVERY
real x in I, not just reached phases.

For N, g_N<=-hq<0, and for J, g_J=0. Their left sides are <=-L,
whereas any potential difference is >=-L. They satisfy the inequality.

For P at x in [-p,-p/2], the potential difference is affine with values
t and c at the two endpoints, so is >=c=g_P-L. At x in [-p/2,0] it
is exactly c. At x in [0,p/2], the difference is c-(2c/p)x, whereas
g_P-L=c-x/2; the inequality follows from 2c/p<=1/2. At x in [p/2,p]
the difference is zero and c-x/2<=c-p/4<=0. This includes every contact.

For K0 at x<-p/2, its output is p, its gain is <=t, and the potential
difference is >=L-t=c>=0, while g_K0-L<=-c. On [-p/2,0] its potential
difference is c. On [0,p/2] it runs affinely from c to -c. On [p/2,p]
it is exactly -c. All these differences are >=-c=t-L=g_K0-L on the
uncut domain. This exhausts I, including endpoints.

Summing gives center gain <=nL+osc(phi)=nL+L for every virtual word.
For the literal zero row phi(0)=t and final correction <=0, even
F_0(w)<=nL+L-t. Thus the whole offline outer maximum has V<=L.

Actual lower bound, with native time. From the literal zero row the
four edges P K0 P K0 have successive phases
                 p, -p/2, p/2, 0.
Every step is uncut, including P's first closed endpoint contact.
The center gain is 2hp+2t=4L, so its min-plus row is exactly (4L,4L).
Its repetitions give F_0=nL at every multiple of four and nL+O(1)
at all other native horizons. The first-edge Bob comparison gives every
fixed Bob start. Alice has only one start. This proves (14).

Strict old-cap separation. On the reachable orientation lift, the P
self-loop has uncut center reward hp and translation offsets +p and -p
on the two sheets. Both sheets are reachable because J is a reflection.
At a trial slope a in [-1/2,1/2], their two cycle lines give
               Lambda(a)>=hp+p|a|.
At a=0 every letter's uncut center reward is <=hp, since the four are
hp,-hq,0,t. Hence Lambda(0)=hp and Lambda_*=hp. From t<hp,
               Lambda_*-V=(hp-t)/2=c>0.
This conclusion concerns the old affine cycle cap, not an invented
endpoint-envelope cap for the different four-letter model.

Template membership. Rule T_0 contains -p,-p/2,0,p. The uncut K0 branch
has inverse image p/2 of the target cut 0. Thus T_1 contains all five
knots of (16), possibly more; interpolation on a refinement represents
the same potential. The feasible cap L and actual attaining word imply
c_{T_1}=V. No general existence claim for other templates is used.

8. Nondiscrete actual phases and actual bridge accounting in Theorem 2

Let a=(p+q)/2. The centered interval [-a,a) is contained in I. At a phase
x in that band choose P if x<a-p and N otherwise. Both steps are uncut,
remain in the band, and are rotation by p modulo p+q. Since p/q is
irrational, its actual zero-start orbit is dense. Its center gain over
any run is h(x_final-x_initial), and is bounded on this band.

One can retain this density AT THE OPTIMAL RATE, not only in the game's
nonoptimizing reachable set. The actual four-edge word PPJP maps every
phase of I to zero: PP reaches p, J sends p to -p, and the last P reaches
zero. All four edges and their gains are counted. Starting at zero, at
stage j=1,2,... use j^3 copies of the four-edge optimizer PK0PK0, then
the first j steps of the centered rotation policy starting at zero,
then PPJP. Each stage again ends at zero. Its exploring run has bounded
center gain, its bridge has uniformly bounded gain and duration four,
and its optimizing part gains exactly 4j^3 L. Through stage J the
optimizing time is order J^4 and the other actual time is O(J^2).
The maximal nonoptimizing length within a stage is j+4=o(j^4), so the
same convergence holds at EVERY partial horizon. Terminal correction
is bounded. The resulting predetermined physical word therefore has
rate L and contains all prefixes of a dense actual rotation orbit.
It has infinitely many J and K0 reflections. It uses no observation of
Bob's realized path and no zero-time return from the exploration.

For a concrete represented input take
       p=sqrt(2), q=1, h=1/4, t=1/5.
Indeed hp/3=sqrt(2)/12<1/5<sqrt(2)/4=hp, and
       V=1/10+sqrt(2)/8,
       Lambda_*=sqrt(2)/4,
       Lambda_*-V=sqrt(2)/8-1/10>0.                           (17)
Neither J nor K0 componentwise dominates the other here: their rowwise
differences are t-p/4 and t+p/4, with opposite signs. Both P and N are
also retained and make the nondiscrete physical rotation. Thus the
example is not an appeal to the old common-reflection formula or a
finite reachable phase table. All closed threshold comparisons follow
exactly from (14) or (17).

9. Exact replay, evidence limits, and remaining quantifier

Run python3 -B replay.py from this research directory. It imports only
the standard library. All proof decisions use rational pairs in K and
rational-square sign comparisons; no floating comparison is accepted.
For (17) the exact physical matrices and (16) yield 23 endpoint tests on
19 closed affine intervals, covering the entire phase strip for all
four letters. Midpoints check the claimed affine refinements. Separate
literal complete-Bob enumeration checks 1,023 word/start cases against
18,724 responses. It verifies the literal zero-row period, the actual
four-edge bridge, 1,000 native attaining horizons, and 1,000 distinct
uncut physical phases. replay-result.json records these results and
full SHA-256 digests of every source listed in Section 0.

The replay does not implement the general K-LP or MSO decider; those
termination and correctness claims are mathematical consequences proved
in Sections 2--4 using (A). The replay is corroboration of the explicit
new family, not an inference from finite samples to the universal theorem.
The continuous-family proof in Section 7 has no numerical assumptions.

Newly settled: fixed arbitrary finite breakpoint templates admit a
terminating exact-value/strict-rejection test, including existential
REAL knot coefficients, continuous non-discrete phase, and constant
clipping resets; this composes with the true completed-block duration
cutoff. A concrete offset-reflection parameter family has an exact
strictly sub-affine-cap value and every closed threshold is decided.

Unsettled: no theorem that some finite template always suffices, no
unbounded-depth template membership decision, no exact lower value on
the generic rejection branch, and no universal Q6.1 or arbitrary-Bob
algorithm or field-membership assertion. The finite-depth C_d classes
and the displayed family are the asserted decidable subfamilies.
No Q6.2, Lean/kernel acceptance, official acceptance, external priority,
or independent review is claimed. No repository mutation, build,
worktree, sub-agent or Oracle was used for this attempt.
```

$\square$

## 255. Source and scope of the append

The proof uses the ordered-field finite LP, the existing guarded-translation result of III §182, and the exact completed-block reduction in §252. Meyerovitch and Young retain attribution for the original question.

The mathematical proof and its independent audit have SHA-256 digests `1b9ca3d4397a7aa16843d43bf9fc7308bfdd6f87c757d7939a8a7c6b7e66db75` and `c2d6619d6a01372f5289b28da701f4e2dc7f809b0eef1f04026d2cb2fa249b4d`. The existence of a finite tight template on general input and the original general graph-pair question remain open.

## 追加锚（本行以下为增补区）

## 256. An irrational rotation without finite exact templates

**theorem 256.1 (an irrational rotation without finite exact templates).** A one-mode, two-edge, unit-duration abstract system over $K=\mathbb Q(\sqrt2)$ has long-time value zero from every starting phase. Its unique continuous Bellman potential at value zero, up to a constant, is quadratic. Every finite continuous piecewise-affine template has a strictly positive optimum upper bound, and uniform rational templates approach zero with an upper error at most one quarter of the squared mesh.

Proof. The abstract convention and finite LP attainment are those of §254. The construction uses two exact closed guards and the unique invariance of a continuous rotation coboundary.

```text
AN EXACT IRRATIONAL-ROTATION OBSTRUCTION TO FINITE POTENTIAL TEMPLATES

This construction applies to the abstract one-coordinate continuous
piecewise-affine phase systems of q61/proof.txt Sections 1–4, at its
fixed Theory read pin 68de81b4275c9cbc3232c24d5fa666ec93ff3500.
Its gains are unrestricted affine functions as allowed there. An
embedding into the original physical min-plus graphs would require
additional work because their phase-versus-centre edge slopes are
constrained.

Proposition. There is a one-mode, two-edge, unit-duration total
continuous K-piecewise-affine system, K=Q(sqrt(2)), with formula
slopes 0 and 1, and true value zero from every starting phase, for
which every finite continuous piecewise-affine Bellman template
has a strictly positive optimum upper bound. Every continuous
Bellman potential at value zero is quadratic up to an additive
constant. Arbitrarily fine finite rational templates do give
bounds decreasing to zero.

Proof. Use x in [0,1], which is a K translation of the symmetric
interval [-1/2,1/2]. Set alpha=sqrt(2)-1, d0=alpha and d1=alpha-1.
For i=0,1 let f_i(x)=min(1,max(0,x+d_i)), and let

  g_i(x)=d_i(1-2x)-d_i^2,        P(x)=x(1-x).

All data have the claimed finite K descriptions. On all [0,1]
the exact polynomial identity g_i(x)=P(x+d_i)-P(x) holds.
Since P(y)<=0 off [0,1] and is zero at its endpoints, it gives
g_i(x)<=P(f_i(x))-P(x) everywhere, with equality exactly on the
closed guard 0<=x+d_i<=1. Therefore every word's total gain is at
most the bounded variation of P. From every starting phase one
can use only the two tight guards, following irrational addition
by alpha modulo one; at the cut x=1-alpha either endpoint is a
tight image. The gains telescope, to a bounded total at every
length. Hence the long-time value from every start is exactly zero.

Suppose a continuous potential Q satisfies the Bellman inequalities
at c=0. Set H=Q-P. On each closed tight guard H(f_i(x))-H(x)>=0.
For x in [0,1) outside the cut take the corresponding branch of
the rotation T(x)=x+alpha mod 1. Lebesgue measure on [0,1) is
invariant by this translation modulo one. The integral of
H(T(x))-H(x) is therefore zero. A nonnegative difference with
zero integral vanishes almost everywhere, and continuity on
each open branch makes it zero pointwise there. At x=1-alpha
the two one-sided limits give H(0)=H(1)=H(1-alpha). Thus H is a
continuous function on the circle invariant under the irrational
rotation. Its orbits are dense, which implies that H is constant.
It follows that every exact continuous Bellman potential is
P plus a constant. P has constant nonzero second derivative on
every open interval, so no finite piecewise-affine template
contains an exact potential. By finite LP attainment in
q61/proof.txt Section 2, the minimum on each template is
strictly positive, rather than a nonattained zero infimum.

For the uniform rational grid with interval mesh h, let P_h be
the linear interpolant of P. On each interval [u,u+h] its error
P-P_h=(x-u)(u+h-x) lies in [0,h^2/4]. Therefore

  g_i(x) <= P_h(f_i(x))-P_h(x)+h^2/4

on every edge and phase. The grid bound is at most h^2/4 and
strictly positive. Dyadic refinement is nested, so optimum
bounds on those rational templates decrease to zero.

The argument uses exact closed guards and a genuine infinite
attaining path. The source interval can have dense reachable
phases and an exact K value without containing any optimal
finite continuous piecewise-affine potential in the abstract
system. The physical min-plus realization remains a separate
condition and is not inferred from this example.
```

$\square$

## 257. Source and scope of the append

The abstract convention and finite LP attainment are those of §254. The construction uses two exact closed guards and the unique invariance of a continuous rotation coboundary.

The mathematical proof and its independent audit have SHA-256 digests `0a7ceb04fb8e34912209dd8c3cb3c92f09b7625d25e32b1f26bae2c786b84dff` and `b266b893f9accba750a01d12853662470766f748931efe248ca9d92610748aab`. The example uses unrestricted affine gains in the abstract model. Realization by the original two-state min-plus physical data is open.

## 追加锚（本行以下为增补区）

## 258. A physical row obstruction and an exact eventual-line decision

**theorem 258.1 (min-plus no-lift and eventual-line template decision).** The §256 quadratic-gain rotation has no finite piecewise-affine physical row lift along an infinite path. For complete three-state Bob with a supplied finite length whose legal products have at most one-dimensional projective image, the finite interval-atlas test decides equality of any supplied finite template cap with the physical game value. It returns all closed field thresholds on equality and a strict rational gap otherwise.

Proof.

```text
PHYSICAL CENTRE RIGIDITY, A NO-LIFT BARRIER, AND AN EVENTUAL-LINE REDUCTION
Meyerovitch--Young Q6.1 research, 12 December 2026

0. Status, immutable sources, and precise scope

This is an ordinary mathematical proof, not a Lean/kernel or official
acceptance claim. All Theory sources below were read using read-only git
at exactly

  repository /Users/macstudio/omega/trureturing-source-theories
  SHA        64a3bf182934ba0ba41462e7a3361569f859be33.

The original question and game belong to Tom Meyerovitch and Aidan Young,
Rationality and computability of the covering radius for sofic shifts,
arXiv:2603.21449v1, Sections 2.2, 4 equation (6), and Question 6.1,
https://arxiv.org/html/2603.21449v1 (CC BY 4.0).
Live retrieval on this research date of the abstract/history and both
versioned and unversioned HTML found only v1 (22 March 2026); Q6.1 asks
both for a finite-time exact algorithm for primitive K-valued games and
whether their values belong to K=Q(sqrt(2)). This is a source/version
check, not an exhaustive literature search. source-receipt.json records
the actual retrieved bytes, section comparisons, and source hashes.

The displayed formula, payoff domain, and endpoint-matrix definition put
Alice in H and Bob in G. The surrounding game prose erroneously puts
both walks in H. We use the displayed mathematical formula. Graphs are
finite directed multigraphs, with parallel edges and self-loops allowed;
primitive means strongly connected with gcd of cycle lengths one.
Alice chooses her ENTIRE legal walk, then Bob, knowing it, minimizes over
his ENTIRE legal responding walk of the same physical length. The paper's
displayed V_n frees both starts and finishes. Below we additionally prove
the same limiting conclusions for independently GIVEN starts and retain
free finishes. No online Bob or intermediate Bob restart is used.

Pinned antecedents (prefix docs/develop/theory/):

 A. MEYEROVITCH_YOUNG_ASSIGNMENT_THRESHOLD_AND_COUPLED_ROTATION.md:
    Definitions 2.1, 3.1; Theorem 2.2 (assignment-cap reduction to two
    bounded projective coordinates), Remark 2.3 (finite-horizon lattice
    witnesses), Theorems 3.2 and 4.1, Remark 4.2 (rank loss); Theorem
    22.1 (a different, complete-nine-state exact-output impossibility).
 B0. ..._CONTINUATION_I.md: Sections 63--65 (the actual two-matrix
    finite-orbit and reset branches, then exact values under control),
    and Section 66 (two independent projective registers for exact word
    scoring, and a fixed closed word-threshold residual obstruction).
    ..._CONTINUATION_II.md: Sections 116--117 (arbitrary primitive
    finite-precision values and physical certificates, not exact equality).
 B. ..._CONTINUATION_III.md: Sections 180--182 (physical two-state normal
    form and bounded one-coordinate closed guarded-translation decision),
    specifically Theorem 182.1 and its finite-track MSO reachability
    interpretation; Section 183 (finite reachable physical phase branch).
 C. ..._CONTINUATION_IV.md: Section 198.1 (source's integer-box finiteness
    step and actual sparse-Bob semantics), 198.3 (rounding failures).
 D. ..._CONTINUATION_V.md: Sections 208, 213 (two below-angle returns,
    same-clock residual obstruction) and 214--215 (exact optimized values
    despite that word-scoring obstruction); 229 (actual count envelopes).
 E. ..._CONTINUATION_VI.md: Sections 252--253 (true finite completed-block
    duration reduction under their witness hypotheses), 254--255 (fixed
    finite PL template decision in ONE coordinate), 256--257 (abstract
    irrational rotation with quadratic potential, explicitly NOT a
    physical min-plus realization).
 F. MEYEROVITCH_YOUNG_WEIGHTED_SYNCHRONIZED_QUADRATIC_STRIPS.md:
    Section 12, especially the supplied synchronized one-coordinate
    affine-rigidity argument, and Sections 14,16--18. Those are not a
    rigidity theorem for arbitrary two-coordinate physical rows.

These prior results are reused with attribution, not claimed newly.
The original integer argument (Lemma 4.8) uses the powerset of a FINITE
integer matrix box; bounded K coordinates do not give this finiteness.
Nor does a finite alphabet of physical macros give a finite phase set.
Section 213's obstruction to exact deterministic additive word scoring
is not an optimized-value impossibility; Section 214 is direct evidence
of the distinction. In particular the base's prior nine-state negative
exact-output theorem must not be relabelled as an unresolved algorithm
question or as a new result of this attempt. General field membership,
and the two-coordinate cases considered here, are separate matters.

NEW in this note, relative to the inspected antecedents:

 (I) A precise no-lift theorem: the Section 256 rotation and its stated
     scalar gains have NO exact finite piecewise-affine physical row
     lift, even with finitely many modes, any finite number of Bob states,
     and genuine finite native matrix-word macros. A PL scalar gauge
     does not evade the theorem. This is stronger than pointing out the
     direct two-state slope mismatch. It is a barrier to this particular
     realization, not a universal finite-template completeness theorem.
 (II) A preserving reduction for complete THREE-state Bob when a
      supplied finite N makes every legal N-edge product have projective
      image dimension at most one. This condition is finitely decidable.
      An effective finite closed interval atlas then gives a terminating
      exact-value/strict-rejection decision for EVERY supplied finite PL
      potential template, using B and E. Equality returns V in K and
      every closed K threshold; rejection returns a positive rational
      gap below the template cap, not the unknown exact lower V.

We also examine an actual primitive three-state graph pair whose two
projective coordinates have a full square as reachable closure. It
exhibits precisely why (II) does not settle the genuine two-dimensional
case. Its already-known assignment-cap value is not claimed new.

1. Physical rows, starts, native time, and bounded comparison

For the new reduction let Alice's graph H be finite primitive, and Bob's
G the complete directed graph on 0,1,2, including all loops. Each actual
Alice edge e has a finite 3 by 3 matrix M_e over K, with entry equal to
the payoff of the actual Bob transition i->j against e. All edges have
duration one. For any finite row A put

  F_e(A)_j = min_i(A_i+M_e(i,j)),
  b(A) = (A_0+A_1+A_2)/3,
  C(A) = A-b(A)1,
  f_e(a)=C(F_e(a)),  g_e(a)=b(F_e(a))  when b(a)=0.       (1)

Splitting Bob's walk at its LAST edge proves this recurrence is the
whole offline minimum. From free Bob start use A=0; from prescribed i0
use A_i0=0, A_i=+infinity otherwise. The final score is min_j A_j,
with no terminal condition. We never insert a finite virtual row into
the singular prescribed-start recurrence.

Let B>=1 in K dominate all same-row column differences
|M_e(i,j)-M_e(i,k)|. Comparing the two column minima with a minimizing
parent shows osc F_e(A)<=B for every finite A. Thus

  D={a in R^3: sum a_i=0, max a_i-min a_i<=B}             (2)

is compact, contains 0, and is invariant under every f_e. Its mean-zero
coordinates have absolute value <=B. Every nonempty prescribed-start
row is finite, and its centered version also lies in D.

Min-plus maps are monotone and commute with common scalar addition.
Consequently, for every WHOLE fixed word w,

  ||F_w(A)-F_w(A')||_infinity <= ||A-A'||_infinity.        (3)

For W(w)=min F_w(0), a nonempty prefix has coordinates between W(w)
and W(w)+B. For every legal concatenation uv this gives

  W(u)+W(v) <= W(uv) <= W(u)+W(v)+B.                     (4)

Let A_n be the largest W among legal n-edge Alice walks with free start.
Then A_n+B is subadditive. Payoffs bound it linearly, so Fekete's lemma
gives a finite limit V=lim A_n/n. Primitivity supplies a single length L
with an actual connector from any prescribed Alice start to every other
vertex. For n>=L prepend the appropriate connector to a maximizing
(n-L)-word. The finitely many connector scores are bounded below, giving
A_n^given>=A_{n-L}-C and A_n^given<=A_n. Hence the same V holds.

For prescribed Bob state i0, take any minimizing free-start responding
walk to a nonempty word, replace only its FIRST transition by the one
from i0 to the SAME destination, and keep every later edge. Completeness
makes it legal. With

  D0=max_e,i,k,j |M_e(i,j)-M_e(k,j)|

the fixed-start score lies between W(w) and W(w)+D0. Thus all four
independently given/free start conventions have the same V, and their
score comparisons differ only by a bounded constant. This argument is
specific to complete Bob; missing transitions are not silently filled.

A virtual finite centered row at any Alice vertex can be compared by
(3) with an actual finite row reached through a genuine connector from
the specified Alice start. Its same predetermined suffix has uniformly
bounded score error through ALL horizons. Any rate proved from a virtual
row therefore transfers to the original starts. The connector costs,
duration, and first-edge Bob comparison are all retained. Alice may
compute the word using virtual rows before Bob chooses a walk; this is
still an offline strategy.

2. Exact centre/rank signature of a min-plus cell

Lemma 1. For m finite Bob states, on an open cell of unique column
winners write p(j) for the winning input coordinate and n_i for the
number of columns won by input i. On the mean-zero row space,

  dF(A)_j = dA_p(j),
  dg(A) = (1/m) sum_i n_i dA_i.                           (5)

If r distinct parents occur, the projective differential has rank r-1.
In particular full projective rank m-1 forces p to be a permutation and
the ARITHMETIC CENTRE increment to be constant on the cell. This holds
also for every actual finite matrix-word macro, with its true duration.

Proof. Unique winners make each column exactly A_p(j)+M_p(j),j on the
cell, proving (5). The linear map repeats r independent input coordinates,
so its image has dimension r before quotienting common constants.
It contains the constant direction because F(A+t1)=F(A)+t1. On the
projective quotient its rank is r-1. If r=m, each n_i=1 and sum dA_i=0;
the differential of g vanishes. Its constant is the mean of the selected
matrix entries. Products are themselves min-plus matrices; this proof
applies to a product without resetting Bob between factors. QED.

For example, on an open two-dimensional three-score patch the phase
map (x,y)->(x+d,y) has rank two and therefore cannot have the varying
centre gain d(1-2x)-d^2 for d!=0. Changing a physical edge's constant
entries cannot free this gain. On rank-deficient cells the centre MAY
vary, and (5), not zero slope, is the correct statement. This prevents
an illicit extension of one-coordinate uncut rigidity across clipping.

3. No finite PL physical lift of the abstract quadratic obstruction

Retain EXACTLY Section 256's data, in its scalar convention:

  alpha=sqrt(2)-1, d_+=alpha, d_-=alpha-1,
  T_i(x)=x+d_i on the closed guard 0<=x+d_i<=1,
  P(x)=x(1-x),
  g_i(x)=d_i(1-2x)-d_i^2=P(T_i x)-P(x).                  (6)

The nonwrapping and wrapping guards give irrational rotation on [0,1),
with both physical endpoint representatives retained at the cut. The
source additionally clips outside these guards; impossibility already
on the guards suffices for the total clipped system.

Define the precise proposed realization we exclude. There are finitely
many modes v; finitely many continuous PL row encodings E_v:J_v->R^m,
on finite unions of compact intervals J_v with finitely many knots; and
finitely many physical macro edges a:v->w with nonempty closed interval
guards, each an ACTUAL fixed finite product Q_a of physical matrices.
Each macro simulates one branch i of (6), so throughout its guard

  F_Qa(E_v(x)) = g_i(x)1 + E_w(T_i x).                   (7)

For an ordinary full realization (7) holds throughout each guard and
gives infinite rotation itineraries. In fact we prove the STRONGER
pathwise version: even a SINGLE infinite rotation trajectory, with (7)
asserted only at its successive visited phases and with arbitrary
choices among this finite list of macro edges/modes, is impossible.
The encodings may be noninjective; allowing that only strengthens the
impossibility. Native macro lengths may differ; (7) must retain the true
total scalar gain, without inventing time or restarting Bob. Any
arithmetic-centre realization has sum E_v=0 and is a special case. A
finite polyhedral PL embedding restricted to finitely many affine
charts of the scalar phase is also a special case.

Theorem 2 (no PL lift). No such realization exists, for any finite m.

Proof. For each candidate macro a:v->w and its specified branch i, form
the residual vector

  H_a(x)=F_Qa(E_v(x))-g_i(x)1-E_w(x+d_i)

on its source/target domains and the closed rotation guard. This is a
finite continuous PL vector: the g_i in (6) are AFFINE, and minima of
finitely many PL functions are PL. Its simultaneous zero set is a finite
union of compact intervals and isolated points. Use this exact zero set
as the macro's guard. This is legitimate even if (7) was originally
asserted only on the proposed single path. There are finitely many
resulting guard endpoints, encoding knots, and domain endpoints.

The phases on any infinite rotation trajectory are all distinct modulo
one, by irrationality. Thus they visit this finite exceptional set only
finitely many times. Discard a finite initial part and call its new
initial phase x0 and mode v0. Every subsequent visited phase lies in
the INTERIOR of a zero-set guard interval and avoids all encoding knots.
Each finite itinerary is now valid on an OPEN neighborhood of x0: its
finitely many closed guard/target tests all have positive slack. On this
neighborhood its phase map is x->x+D_n, D_n=x_n-x0, and the locally valid
identities (7) telescope exactly to

  F_Q(n)(E_v0(x)) = [P(x+D_n)-P(x)]1+E_vn(x+D_n),       (8)

where Q(n) is the true concatenated native matrix product.

Near x0 each source coordinate has a fixed affine slope a_i. For each
column j, the left side of (8) is a minimum of finitely many affine
functions with slopes among the FINITE set S0={a_i}. The right side is
differentiable at x0 because x_n avoids all encoding knots. Thus its
derivative is one of the a_i, including in a tied case: a differentiable
minimum of finitely many affine functions has an active affine slope.
Let S be the finite set of slopes of ALL coordinates of ALL encodings.
The derivative of the right side is

             -2D_n + b_nj,       b_nj in S.

Hence for every n, D_n belongs to the finite set (S-S0)/2. But irrational
rotation makes the x_n, and therefore D_n, infinitely distinct. This
contradiction proves the theorem. Closed cut contacts were retained;
discarding a finite prefix of a hypothetical infinite realization for
this impossibility proof does not remove any contact or change the
starts of the original game. The contradiction applies even to a lift
of its one prescribed initial phase. QED.

PL gauges do not evade this result. If the proposed scalar reward is
g_i(x)+psi_w(T_i x)-psi_v(x), with finite PL psi_v, replace E_v by
E_v+psi_v 1 in (7). This gives (7) with the original g_i and still finite
PL rows, a contradiction. Conversely a NONLINEAR gauge can destroy the
very property under investigation: g_i is the P coboundary, so the
gauge -P turns it into zero. This preserves its long-time value, but
changes a quadratic exact potential into a constant one. A mere
cohomologous zero-gain rotation is therefore not a physical realization
of the no-finite-tight-template obstruction. That obstruction is not
invariant under arbitrary nonlinear changes of the scalar register.

This proof rules out neither non-PL encodings, phase-dependent unbounded
macros, nor some OTHER physical obstruction to finite PL exact
potentials. It does not prove a finite PL potential always exists for
physical matrices. Those distinctions are substantive, not a claim that
the original two-dimensional problem is resolved by a slope observation.

4. Eventual-line hypothesis and effective interval atlas

Here is a value- and equality-preserving physical reduction, rather than
a replacement of the game by arbitrary affine gains.

Supply N>=1, and test the following explicit condition on (1)--(2):

  (R_N) For EVERY legal N-edge Alice word w, the PL image f_w(D)
        has dimension at most one.                        (9)

Dimension means maximum dimension of its finitely many affine-image
pieces, not the cardinality of its reachable rows. This is a test for
the supplied N, not a decision of whether SOME unknown N exists.

Lemma 3 (finite exact test and cover). Condition (9) is decidable over
K. On success, for each Alice vertex v one can compute a nonempty finite
cover of

  S_v = union_{legal |w|=N, ending at v} f_w(D)            (10)

by compact K-endpoint segments and points. Every nondegenerate segment
has a mean-zero parametrization

  a_l(s)=b_l+s v_U,  s in [l_l,u_l],
  v_U=1_U-(|U|/3)1,  empty!=U!={0,1,2}.                 (11)

There is a finite, closed, guarded interval atlas for the physical maps
on these sets. On each atlas edge, a physical duration-one edge acts by

  s' = s+d,  or s'=-s+d, or s'=constant;   d in K,       (12)
  centre increment = an affine K function of s.

The atlas has no additional physical moves, and
f_e(S_v) subset S_w for each actual e:v->w.

Proof. Enumerate all legal N-words, multiply their actual matrices, and
enumerate the polyhedral winner cells on D. These are finitely many
closed K polyhedra; ties may be assigned any minimizing parent. Exact
linear feasibility, dimension, and image computation are finite ordered
K-linear operations. D has full dimension two in the mean-zero plane.
Generic full-dimensional winner cells have unique column winners.
Lemma 1 says their rank at most one is equivalent to having at most two
distinct winning parents. Their centered output differential is either
zero or a multiple of the vector v_U, where U is the nonempty proper
set of columns won by one of those two parents. Each compact image is
therefore a point or a segment with K endpoints and direction v_U.
Every lower-dimensional winner piece is covered by closures of the
full-dimensional pieces, by continuity and density of the generic
inputs. Thus (9) gives exactly the asserted finite cover, without
losing a boundary image. This is also a finite algorithm for the cover.

Invariance follows by keeping the actual final N edges of we: its first
edge sends D into D. Hence f_e(f_w(D)) lies in the image of D under the
suffix of length N, ending at the required vertex.

For (11), write k=|U|. The input coordinate slopes are 1-k/3 on U and
-k/3 off U. On a formula interval of the next actual matrix, every output
slope is one of these two values. If t output columns choose a parent
in U, the new centered slope is exactly
1_T-(t/3)1=v_T, with T the set of such columns; if t=0 or 3 it is zero.
The mean slope is (t-k)/3. Consequently a nonconstant output segment,
when expressed in a canonical target chart (11), has coordinate slope
+1 or -1; opposite orientation is v_T=-v_Tcomplement. This proves (12)
and gives the genuine constrained centre slope as well.

Subdivide the source parameter at its physical column switches and at
the preimages of all target segment endpoints/intersections. For each
target chart include exactly the parameter intervals or singleton
points whose actual output lies in that chart. Two nonparallel output
and target lines intersect at at most a point; collinear intersections
are closed intervals. All computations are K-linear and finite. Retain
all closed contacts. A constant output gives a constant chart transition.
Point source charts may be represented by the single parameter s=0.

Charts can overlap, even at interior points. Their rows, not their chart
labels, determine physical equality. Every atlas edge is an actual edge
with its actual input and output row. Conversely every physical row in
S_v and every physical outgoing edge has at least one valid target
chart. Selecting charts introduces no zero-time switches or extra Bob
choices. Multiple chart labels for the same row are harmless. QED.

Note the mean-centre slope on a rank-one branch need not be zero: for
k,t in {0,1,2,3}, it is (t-k)/3. This is exactly why merely importing
the uncut constant-gain formula into the reduced atlas would be wrong.
The abstract affine-gain interval machinery of Section 254, rather than
an invented uncut surrogate, is needed after the reduction.

5. Fixed-template exact-value decision after the reduction

For each chart l in Lemma 3 supply a finite ordered set of K parameter
knots containing its endpoints, and let phi_l be an unknown real
continuous function affine between those knots. Different chart
potentials need not agree on overlapping physical rows: they are
potentials on the finite lifted atlas. Impose on EVERY atlas edge
a:l->r with its actual guard J_a and gain g_a

  c + phi_r(f_a(s))-phi_l(s)-g_a(s) >= 0  (s in J_a).    (13)

Theorem 4 (preserving eventual-line template test). For every physical
input of Section 1, supplied N, and supplied finite chart templates,
there is a terminating algorithm with the following exact outputs.

 * If (R_N) fails, report failure of this reduction hypothesis.
 * Otherwise compute c_T in K, the best bound in (13), and decide
   c_T=V versus c_T>V for the ORIGINAL game.
 * On equality return V=c_T and decide all comparisons, including <=,
   >= and =, with every given z in K.
 * On strictness return rational epsilon>0 with V<=c_T-epsilon.
   This branch does not compute the exact lower V.

The decision quantifies over ALL real knot values and a real c; testing
one exact K-valued optimal solution suffices. All conclusions hold for
given starts and free finish, offline legal Bob, and native horizons.

Proof, finite LP. Refine every source guard by its source knots, actual
formula boundaries, and inverse images of target knots on nonconstant
branches. On each resulting closed interval (13) is affine in s and
linear over K in the unknowns. Its two endpoint inequalities are
equivalent to the full interval inequality; singleton contacts give
one test. Constant branches use their exact target value. Thus the
problem is a finite K-LP. Choose zero potentials and sufficiently large
c to make it feasible. Atlas invariance gives at least one infinite
atlas walk. Bounded rewards and potentials show every feasible c is
bounded below. A feasible finite real LP with finite optimum attains
it, and ordered-field elimination yields an optimal c_T and knot values
in K with the same optimum as over R. Normalize a common potential
constant if desired; disconnected components cause only harmless extra
additive freedom.

Every original word from the free-Bob zero row after its first N edges
admits an atlas lift, by Lemma 3. Prescribed Bob starts use the uniform
first-edge comparison in Section 1 (alternatively burn N further edges
after the first finite row). Summing (13) along that lift bounds its centre gain by duration
times c_T plus a uniformly bounded potential difference. The first N
edges cost O(1), and terminal minimum minus centre is bounded by B.
This proves V<=c_T for the original game. This use of a chart lift does
not require a unique chart or glued potential at intersections.

Proof, tight decision. Fix one exact optimal LP solution and retain
only the zero-loss pieces of (13). Their guards are effectively closed
intervals, points, or empty sets; their maps have exactly the forms
(12). Lift s'=epsilon s+d, epsilon=+1 or -1, by an orientation o=+1
or -1 and y=os. Set o'=o epsilon; then y'=y+o'd. Guard and chart
domains are reflected as needed. Enclose all coordinates in one bounded
K interval. This is precisely the arbitrary-mode closed one-coordinate
translation setting of pinned III Theorem 182.1, with possibly singleton
guards, signed increments, and actual source/target restrictions.

First test infinite viability after removing all constant reset pieces,
using that theorem. A YES is an infinite tight path. If NO, form a finite
reset graph as in pinned VI Section 254, proof Section 3. A vertex is a
constant reset piece with its orientation; its post-reset mode and K
coordinate are exact. Put an arc r->r' when an isometry-only finite tight
path, possibly empty, leads from r's exact output to the closed guard of
r'. This reachability is decidable using the finite-track MSO
interpretation in III Sections 182.2--182.4: clear the finitely many
K coefficients into the common scaled Z[sqrt(2)] lattice, name the
source point, and use the definable closed target interval. Finite
reachability is membership in every edge-closed set containing the
source, exactly the interpretation proved there. A positive bridge can
also be recovered by enumerating finite words from the exact reset
output. This reuses that proved reachability interpretation, not merely
the yes/no viability interface.

Return YES exactly when the reset graph has a directed cycle. A cycle
concatenates ACTUAL tight isometry bridges and ACTUAL reset steps, each
with its correct phase, so yields an infinite path. Conversely, an
infinite tight path without an infinite isometry-only suffix has
infinitely many resets, hence yields an infinite walk in the finite
reset graph and a cycle. A reset has infinitely many predecessors in
general; applying the injective reverse-path argument of III 182
directly to resets would be invalid. The finite reset graph is essential.
This proves termination and correctness of the tight decision.

Proof, equality and rational rejection. An infinite tight path has total
centre gain nc_T plus a bounded potential difference at EVERY n. Its
bounded terminal correction gives rate c_T from its virtual row.
Section 1 transfers the SAME predetermined physical word to every given
start at uniformly bounded score error, proving V>=c_T. There is no
zero-time reset-graph edge: a bridge is expanded into all its actual
physical edges before score and time are summed.

If there is no infinite tight path, compactness of the finite disjoint
union of chart intervals and finite branching imply that some n has no
tight n-edge word. Otherwise nested feasible prefixes with closed
initial sets give an infinite path. For each feasible atlas word of
length n compute the minimum of its accumulated nonnegative losses by
finite affine subdivision and exact K endpoint evaluation. Domains are
closed, so the minimum delta_n exists; absence of a tight word makes the
minimum over all words strictly positive. Enumerate n until this is
found. The search terminates on the NO branch just proved. There are
feasible words of every n by invariance, so the minimum is not over an
empty family. Chunking every lifted physical suffix into n-edge blocks
gives V<=c_T-delta_n/n. Choose a positive rational epsilon<delta_n/n.
The remaining fewer than n edges have nonnegative loss and bounded
potential error. Thus this is a native-time bound at equality, not an
open-threshold approximation.

Finally any real feasible (c,phi) with an infinite tight path has V=c by
the same two arguments. Since V<=c_T<=c, it forces c_T=V. Conversely if
c_T=V, no optimal solution can lack a tight path, by the strict-gap
argument. Testing one K-valued optimizer therefore decides existence
even with arbitrary REAL coefficients. This proves all assertions. QED.

For fixed N and any deterministic finite K-template rule on the computed
atlas, Theorem 4 defines a decidable subfamily of original physical
inputs. It does not decide whether an unspecified N or some unbounded
template depth eventually works. The one-dimensional set S_v can have
infinitely many reachable rows and both x=A_1-A_0 and y=A_2-A_0 can be
nondiscrete; neither (9) nor the proof is a finite reachable-state
assumption. Equally, (9) excludes a full two-dimensional recurrent patch.

6. Real graph pairs: a nonredundant line-atlas fixture and the full-square
   frontier

6.1. A concrete physical test of the reduction, with no global merged
     pair of Bob states.

Take Alice one vertex with six distinct duration-one loops indexed by
U in {{1},{2},{1,2}} and delta in {alpha,alpha-1}. Bob is complete on
0,1,2. Put k=|U| and define the LITERAL matrices

  M_U,delta(i,j) = C_U,delta(i,j)-k delta/3,
  C(i,j) = delta  if i in U,
           1      if i notin U and j in U,
           0      if i notin U and j notin U.             (14)

Every matrix has two column types, so every projective image is a line
segment; (R_1) holds. The full physical alphabet has NO common pair of
identical columns: {1}, {2}, {1,2} distinguish each pair. Thus this is
not a single fixed duplicate-state quotient for the whole game.
Every diagonal assignment sum is zero, so the arithmetic mean never
increases on ANY word. On a row a*1+x*1_U, 0<=x<=1, the output phase is
x'=clip(x+delta,[0,1]) with the same grouping U. Its centre gain is

  -((3-k)/3) (-x-delta)_+ - (k/3) (x+delta-1)_+.         (15)

Indeed the two raw column types before the common scalar shift are
a+min(0,x+delta) and a+min(1,x+delta); subtract the input mean a+kx/3.
Choosing the closed uncut branches gives x_n={n alpha}, a dense orbit
and zero centre gain, including all literal boundary conventions.
Thus V=0 for all starts. Constant potentials are an exact atlas
template; a uniform payoff shift tau gives V=tau and every closed
threshold comparison. Across U={1},{2} both projective coordinates
are nondiscrete. Their reachable closure is contained in the union
(x,0),(0,x),(x,x), 0<=x<=1: its dimension is ONE. We explicitly do not
present this regression fixture as an independent two-dimensional
solution or as a previously unknown value formula.

6.2. An actual primitive pair with TWO INDEPENDENT nondiscrete coordinates.

Now take exactly pinned Definition 3.1 at h=1, not an abstract replacement.
Let Alice have vertices A,B, four edges X_delta,Y_delta:A->B, forced
R:B->A, and loop L:A->A. Its adjacency matrix is [[1,4],[1,0]], whose
square is strictly positive. Bob is complete on 0,1,2, hence primitive.
All physical payoffs are in K. For a=max(0,-delta), b=min(1,1-delta), use

  C_delta = [[0,b,1],[-a,0,1],[0,1,0]],
  d=(-delta,2delta,-delta)/3,
  M_Xdelta(i,j)=C_delta(i,j)+d_j.                         (16)

For Y exchange indices 1 and 2 in BOTH rows and columns. Keep

  M_R=[[0,1,1],[0,0,1],[0,1,0]],  M_L(i,j)=-1.          (17)

These are literal matrices for actual legal Bob walks. Diagonal
assignment sums of (16) and R are zero; L loses at least one in centre.
The mean therefore never increases. On an input with differences
x=A_1-A_0, y=A_2-A_0, X_delta is mean-tight precisely on

  0<=x,y<=1, 0<=x+delta<=1, x-y<=1,                     (18)

and acts there by (x,y)->(x+delta,y). Y has the exchanged condition and
update. R is tight and identity on the square. Derive this directly by
requiring each diagonal candidate to minimize its column, or use the
already-proved Definition 3.1. Both cut outputs 0 and 1 are retained.

Starting at literal zero at A, a move followed by its actual R advances
the selected coordinate by alpha modulo one. At h=1 the coupling guard
does not restrict [0,1)^2. Hence the actual A-mode tight reachable rows
are exactly

  (x,y)=({n_x alpha},{n_y alpha}), n_x,n_y>=0.            (19)

Every pair is reached by first advancing X n_x times and then Y n_y
times; each advance is TWO original edges and all their scores count.
Irrationality makes the count pair unique and gives full square closure.
An infinite predetermined word with dense two-dimensional phase subset
can be chosen by requesting a countable basis of rectangles in the
square, increasing both counts to visit each requested rectangle.
Rotations visit any interval at arbitrarily large counts, so do so
successively with actual X/R and Y/R pairs. Every step is tight and the
terminal correction is bounded; it gives rate zero at EVERY horizon.
Section 1 proves the same V=0 and bounded all-horizon lower error from
given Alice/Bob starts, with actual connectors and without resetting Bob.
This V and the full-square phenomenon are already in pinned Theorem 3.2;
they are retained here as the physical test case, not a new Q6.1 answer.

This genuine two-coordinate pair fails (R_N) for EVERY N. Choose virtual
0<x,y<1 with x outside the countable preimages of the wrap cut and the
endpoints under its irrational rotation, keep y fixed, and use X/R
pairs forever. Every chosen diagonal minimum is strict: x,y lie in the
open square, the wrap is avoided, and x-y<1. For every finite prefix
there is an open two-dimensional neighborhood on which every winner
remains this diagonal permutation. Lemma 1 gives rank two for that
product. Restrict to any N-edge prefix. The input neighborhood lies in
D (choose B as in Section 1), and its product image has dimension two,
contradicting (R_N). Virtual rows here witness an algebraic image
dimension; no virtual start is inserted into the original score formula.

On any such open patch, changing the centre increment to Section 256's
nonconstant g_delta(x), while keeping the physical phase translation,
violates Lemma 1. Attempting to repair this by any finite PL scalar-phase
lift, finite modes, or fixed native macros violates Theorem 2. This is
the precise new obstruction on the proposed realization route.

It would also be invalid to use Theorem 182.1's one-word interpretation
on the two independent counters of (19). The actual two labelled pair
successors are the directed quadrant grid, as pinned Theorem 4.1 proves.
Its full MSO theory is undecidable by Wang tiling. This refutes that
particular finite-track interpretation, NOT decidability of every
specific closed survival question on a two-coordinate system.

7. What remains, and evidence limits

The newly proved original-scope decision is exactly Theorem 4: finite
complete-three-state physical inputs with supplied successful (R_N),
and supplied finite PL atlas templates. It preserves legal physical
words, duration, all starts, free finishes, K coefficients, and equality.
There is no assertion of generic exact output after template rejection.
Theorem 2 is a new precise realization barrier; it is not a physical
example without finite exact PL potentials.

On the actual full-square pair, the tempting modification that imports
Section 256's gains is illegal, and the eventual-line reduction cannot
apply. A remaining way to produce a physical obstruction would have to
use different gains/dynamics, a non-PL invariant embedding, or some
other structure not excluded by Theorem 2. A remaining rigidity route
would have to handle rank-two survival and clipping together; neither
the one-coordinate MSO decision nor a fixed finite macro alphabet does
so. No universal two-coordinate finite-template completeness, general
field membership, or new unrestricted Q6.1/Q6.2 conclusion is claimed.

replay.py uses only exact rational pairs in K and squared rational sign
tests. It checks the literal matrices, the rank-one column covers,
formula (15) on all closed affine pieces, zero-row two-coordinate
rotations, actual fixed/free-start Bob enumeration, and the no-lift
derivative identity. These are corroborating finite checks; the
unbounded no-lift theorem, rank test, interval-atlas reduction, MSO-based
decision, and full-square density are proved above. The replay does NOT
implement the cited general MSO decider or the entire general LP/atlas
construction. There was no independent reviewer, Oracle, external
message, dispatch, Lean, checkout creation, or repository mutation.

Reproduce the arithmetic from this directory with
  python3 -B replay.py
Read back any cited immutable original source, for example, with
  GIT_NO_LAZY_FETCH=1 GIT_OPTIONAL_LOCKS=0 git -C /Users/macstudio/omega/trureturing-source-theories show 64a3bf182934ba0ba41462e7a3361569f859be33:docs/develop/theory/MEYEROVITCH_YOUNG_ASSIGNMENT_THRESHOLD_AND_COUPLED_ROTATION_CONTINUATION_VI.md
source-receipt.json supplies the exact paths and SHA-256 digests for
all eight cited Theory blobs; source-excerpts.txt preserves the actual
selected sections, including VI Sections 254--257. Original arXiv HTML,
the current-history/current-question extract, and response digests are
retained with their original attribution.

All artifacts are in this persistent research folder, except the two
runner-required envelope/sentinel files in the explicitly supplied
attempt directory. No worktree was created. Download/source-extraction
duplicates used during inspection are removed after keeping the exact
source excerpts, hashes, arXiv evidence, proof, and replay needed for
reproducibility.
```

$\square$

## 259. Provenance and scope

The abstract quadratic-gain rotation in §256 has no exact finite piecewise-affine physical row lift, even for a single trajectory. An effective rank-drop condition for complete three-state Bob reduces the physical fixed-template problem to a finite interval atlas, preserving equality and giving a rational gap under strict rejection.

The unrestricted two-coordinate exact-value and field-membership questions remain open.

Proof SHA-256 `47d2285f20f313dacb5c01d1e8935f179c7c0da4df0e472259ffb0c67f6d55bc`.

Independent audit SHA-256 `432b14c66a97bd5160fbfa2fefa6bfbdb28d81b463df7c7b01414ee5e433bea0`.

The original anchor is Meyerovitch and Young, arXiv:2603.21449v1, Question 6.1.

[Requests #1930](https://github.com/the-omega-institute/trureturing-requests/issues/1930)

## 追加锚（本行以下为增补区）

## 260. Exact rank-drop elimination in the physical three-state cap test

**theorem 260.1 (single-query tight translation decision).** A complete three-state physical game at a supplied valid finite piecewise-affine Bellman cap admits an exact equality versus strict-gap reduction using at most one query to bounded closed translation immortality in two coordinates. A mortal permutation sector gives an unconditional terminating algorithm and preserves original durations, prescribed starts and closed equality.

Proof.

```text
RANK-DROP ELIMINATION AT A PHYSICAL THREE-STATE BELLMAN CAP
Meyerovitch--Young Q6.1 research, 12 December 2026

0. Result, attribution, and the exact scope

The new result is an exact reduction, not a solution of the remaining
rank-four translation problem. At ANY supplied finite PL Bellman cap of
an actual complete-three-state Bob game, equality reduces, with at most
ONE decision-oracle call, to immortality for closed guarded translations
in a bounded two-dimensional K-polyhedron, K=Q(sqrt(2)). Rank drops and
all subsequent return computations require no further two-dimensional
oracle. No eventual-line R_N hypothesis, supplied cutoff, periodicity,
or finiteness of the reachable rows is assumed.

In particular, if the permutation-cell subsystem has no infinite tight
path, there is an unconditional terminating equality/strict-gap algorithm.
It discovers its own finite excursion bound. A computably recognizable
unconditional class is obtained when all cyclic components of the
permutation lift pass the already-published cycle-displacement rank <=3
test. The upper reduction itself includes rank-four components with two
independent dense registers. For those components it identifies, rather
than solves, the precise remaining oracle question.

This is an ordinary mathematical proof. The replay corroborates finite
identities and physical fixtures; it does not implement the general
one-coordinate decision theorem or a rank-four immortality oracle.
There was no Lean build, independent reviewer, delegation, repository
mutation, or external message in this attempt.

Original object and authors: Tom Meyerovitch and Aidan Young,
Rationality and computability of the covering radius for sofic shifts,
arXiv:2603.21449v1, equation (6) and Question 6.1 (CC BY 4.0).
  https://arxiv.org/html/2603.21449v1
The live abstract/history still lists v1 only; the live HTML still asks
both finite exact output and membership in K. This is a version check,
not an exhaustive literature or priority search.

Immutable Theory reader:
  /Users/macstudio/omega/trureturing-source-theories
  76ca6c4407f9c84018dc285f5530da5e08b615aa
All reads used git show exact-commit:exact-path, GIT_OPTIONAL_LOCKS=0,
GIT_NO_LAZY_FETCH=1. Paths have prefix docs/develop/theory/.

Antecedents reused, not claimed new:
 A. MEYEROVITCH_YOUNG_ASSIGNMENT_THRESHOLD_AND_COUPLED_ROTATION.md:
    Theorem 22.1 already rules out general exact output with decidable
    zero comparison, using complete NINE-state Bob, even under V in K.
    Definition 23.1 and Theorems 23.6, 24.1 treat closed K-polyhedral
    translations with a discrete cycle projection. Corollary 23.8
    physically realizes rectangular translation survival at a mean cap.
 B. ..._CONTINUATION_III.md, Theorem 182.1 and its proof:
    terminating immortality decision for bounded, closed, one-coordinate
    K-guarded translations, arbitrary finite modes, signed increments,
    and point guards. The reflected lift handles isometries.
 C. ..._CONTINUATION_VI.md, Sections 254--259, especially 258:
    physical row nonexpansiveness and given-start transfer; the exact
    centre/rank signature; directions v_U of rank-one images; finite
    interval-atlas decisions under supplied R_N; the no-PL-lift theorem
    for the particular quadratic rotation of Section 256.

The NEW step is to apply compactness to the TIGHT PERMUTATION SUBSYSTEM
before constructing a reset atlas. This makes the reset computation
finite when it is needed, without requiring physical R_N. It yields a
one-query upper reduction for every finite physical PL cap. The full-
square independence example, the prior nine-state hardness theorem, and
the quadratic no-lift theorem are not relabelled as this result.

1. Actual physical input, exact time, and a supplied cap

Alice has a finite primitive directed multigraph H. Bob has the complete
directed graph, including loops, on states 0,1,2. Every actual Alice edge
e:v->w has a finite 3 by 3 matrix M_e over K. All actual edges have native
duration ONE. Alice chooses the whole legal word; Bob then chooses the
whole minimizing responding walk. Ends are free. Starts can be given
independently for both players.

For finite rows define

  F_e(A)_j = min_i(A_i + M_e(i,j)),
  b(A) = (A_0+A_1+A_2)/3,  C(A)=A-b(A)1,
  f_e(a)=C(F_e(a)),  g_e(a)=b(F_e(a))   for b(a)=0.       (1)

This is the actual offline minimum, by splitting Bob's walk at its last
edge. Free Bob start is row 0; given Bob start i is the singular row with
0 in coordinate i and +infinity elsewhere. The terminal payoff is
min_j A_j. No singular row is replaced by a virtual finite one.

Choose B>=1 in K bounding every |M_e(i,j)-M_e(i,k)|. Comparing column
minima with the same minimizing parent gives osc(F_e(A))<=B. Thus

  D = { a in R^3: sum a_i=0, osc(a)<=B }                (2)

is a compact invariant hexagon, containing zero. After one actual edge
even a prescribed-start Bob row is finite with centered row in D.

Supply c in K and continuous finite K-piecewise-affine potentials phi_v
on D, with the VALID Bellman inequalities

  l_e(a) = c + phi_w(f_e(a))-phi_v(a)-g_e(a) >= 0.       (3)

Validity is exactly decidable by polyhedral subdivision and vertex
evaluation. All domain and template cuts are weak; singleton and other
lower-dimensional pieces are retained. The results below concern this
certified cap. Section 7 also constructs c and phi by optimizing ANY
supplied finite triangulation template, with real unknown coefficients.

Lemma 1 (physical equality criterion). One has V<=c. Moreover V=c if
and only if there is an infinite tight path (all l_e=0) from some real
row a in D and some Alice vertex. If not, an effective terminating search
returns rational epsilon>0 with V<=c-epsilon. All conclusions hold for
each independently prescribed pair of starts and free ends.

Proof. Column minima are monotone and commute with common scalar shifts.
For every WHOLE word u, therefore,
  ||F_u(A)-F_u(A')||_infinity <= ||A-A'||_infinity.        (4)
Summing (3) gives total centre gain <=nc+O(1), where the potential
correction is bounded on the finite union of copies of D. Terminal
minimum and centre differ by at most B. Hence V<=c.

For completeness the physical limit exists. If W(u)=min F_u(0), then
after a nonempty prefix its row lies between W(u)1 and (W(u)+B)1.
Consequently W(u)+W(v)<=W(uv)<=W(u)+W(v)+B for any legal concatenation.
If A_n maximizes W over free-start Alice words, A_n+B is subadditive;
linear payoff bounds and Fekete give lim A_n/n. A common positive Alice
connecting length L, supplied by primitivity, compares any given start
to a free-start maximizing (n-L)-word with O(1) cost. For a given Bob
start, replace only the first transition of a free-start minimizing
reply by the transition from the prescribed state to the SAME first
destination. Completeness makes it legal. The score changes by at most
D0=max_{e,i,k,j}|M_e(i,j)-M_e(k,j)|. Thus all start conventions give the
same limiting V.

An infinite tight virtual path telescopes to centre gain nc+O(1) at
EVERY horizon. From the prescribed Alice start take a genuine positive-
length connector to its initial vertex. The actual Bob row after that
connector is finite even for prescribed Bob start. Apply (4) to the
SAME predetermined suffix word from this actual row and the finite
virtual row. Their scores differ by one fixed bound through all times.
Connector duration and cost are retained, and give rate c. Bob is never
restarted. This proves the forward equality witness for the original
game, without asserting that the actual row itself becomes tight.

If there is no infinite tight path, some length n has no tight path
from any row in D. Otherwise the finite prefix tree and compact nested
closed feasibility sets would produce an infinite path. Over all legal
n-edge words and all a in D, the sum of the continuous nonnegative
losses l_e has a strictly positive minimum delta_n. It is computable in
K by finite affine subdivision and linear optimization. Enumerate n
until delta_n>0; the search terminates on this negative branch. Blocking
any physical word into n-edge blocks gives V<=c-delta_n/n. Choose any
positive rational epsilon<delta_n/n. This also proves the converse.
QED.

2. Closed winner pieces: permutations and rank drops

For each edge choose one minimizing parent p(j) for each output column
j, and impose all corresponding weak comparisons. BEFORE imposing
tightness or potential cuts, keep only winner polyhedra whose intersection
with D has dimension TWO in the mean-zero plane. On such a closed
winner polyhedron

  F_e(a)_j = a_p(j)+M_e(p(j),j).                        (5)

These retained winner cells still cover D: approximate any point by
interior points of D avoiding the finitely many column-tie hyperplanes,
and pass to a subsequence with the same winning parents. The limiting
point lies in that full-dimensional cell's closure. Distinct input
parent functions have distinct slopes, so a full-dimensional winner
cell has unique winners in its interior.

Now intersect with source/target potential formula polyhedra and l_e=0.
There are finitely many compact K-polyhedral tight pieces, covering
EXACTLY the physical tight relation. At ties several retained labels
may represent the same actual update; choosing any of them never adds
a physical transition or duration. The order of these operations matters:
do not keep an artificial permutation parent choice existing ONLY on a
tie face of a globally rank-drop matrix. Such faces are already covered
by closures of genuine full-dimensional winner cells.

If the three parents are distinct, p is a permutation and

  f_e(a)=P a+t,   g_e(a)=k,                            (6)

where P is a coordinate permutation, k is one third of the sum of the
three selected matrix entries, and t is their centered vector. In
particular k is CONSTANT, not an arbitrary affine gain. Call this an
I-piece. A formula with fewer than three parents is an R-piece. Its
projective image is a point or a segment parallel to

  v_U = 1_U-(|U|/3)1,  empty != U != {0,1,2}.          (7)

These assertions hold even when a TIGHT piece's guard has lower dimension:
classification uses its retained pre-tight formula, not an assumed open
tight guard.
Proof of (7): two distinct parent values occur with a partition U of
the output columns. After centering, only their difference varies,
in direction v_U. One parent gives a point. Exact polyhedral images
are compact segments/points with K endpoints. This reuses VI 258's
rank signature, and does not pretend that rank-drop gains are constant.

Let I be the closed guarded subsystem of all I-pieces on the copies of
D. Let Imm(I) mean existence of an infinite legal path from any real
row and phase. The positive branch of Lemma 1 immediately gives

  Imm(I) => V=c.                                      (8)

3. Removing permutations with only SIX orientations

The I-subsystem is effectively a pure translation instance of pinned
Definition 23.1. Use an orientation S in the permutation group S_3 and
the coordinate y=S a. For a piece (6) put

  S' = S P^{-1},    y' = y + S't,    guard = S G.      (9)

Indeed S'(Pa+t)=Sa+S't. Source/target modes include the orientation.
The symmetric hexagon D is invariant under every coordinate permutation.
Use coordinates (y_1-y_0,y_2-y_0) to identify its mean-zero plane with
R^2. All increments lie in K^2; guards are finite weak K-polyhedra,
possibly segments or points. All six orientations may be allowed starts:
decoding a=S^{-1}y gives exactly an original I-path. Conversely a path
may be lifted starting with S=identity. There are no artificial moves.

Thus ONE query to closed two-dimensional guarded-translation immortality
decides Imm(I). No reachability or weighted-path oracle is requested.
The original gains and durations are still stored on labels, although
the immortality query needs only their already-enforced zero slack.

4. If I is mortal, the reset atlas becomes finite automatically

Lemma 2 (discoverable cutoff). If Imm(I) is false, there is an integer
H>=1 for which NO H-edge I-path exists from any row in D and any phase.
Such an H is found by enumeration of finite words and exact K-linear
feasibility; no H is part of the input.

Proof. Otherwise select an infinite branch in the finitely branching
tree of feasible I-word prefixes. Its initial feasibility sets are
nonempty closed subsets of compact D, nested along that branch. Their
intersection supplies an infinite I-path. The contradiction proves H
exists. Each finite test is linear because every selected I-map is
affine and every guard is a closed polyhedron. QED.

In particular, on any tight physical path an R-piece occurs in every
block of H selected pieces. This is a statement about the TIGHT relation
after the supplied potential has been fixed. It says nothing about
arbitrary products of the physical matrices, which may remain rank two
at every length.

For each vertex v let S_v be the finite union of images of all tight
R-pieces ending at v. Cover S_v by its finite compact segments/points
from (7), using parameterizations

  a_l(s)=b_l+s v_U,  s in [L_l,U_l],  all data in K.    (10)

Choose the representative U containing no state 0, so the three possible
directions are U={1},{2},{1,2}; complementary directions only reverse
the parameter. Points may use parameter 0.

Construct a macro for each branch word

  I_1 ... I_k R,  0<=k<H,                             (11)

between source and target charts of S. It is a completed NEXT-reset
excursion: the initial state is just after a previous reset, and its
only subsequent R-piece is its last piece. Impose every original branch
guard at the appropriate time, and require its actual final row to lie
in the chosen target chart. Since all these maps are affine on their
selected branches, the source-parameter set is empty, a compact interval,
or a point, computed exactly over K. Include every nonempty such guard.
Subdivide at all physical/potential/target-chart boundaries as needed.
Represent a singleton source guard by the constant map to its actual
target parameter, including a contact between nonparallel chart lines.

Lemma 3 (true interval maps and native durations). Each nonconstant
macro map between the parameters (10) has the form

  s' = s+d  or  s'=-s+d;                              (12)

the remaining maps are constant. Its ACTUAL duration is k+1 in [1,H].
Its centre gain G(s) is K-affine on each retained piece and satisfies

  (k+1)c + phi_target(a_target(s'))
          -phi_source(a_source(s))-G(s)=0.             (13)

Proof. At the source, the three raw coordinate slopes are 1-|U|/3
on U and -|U|/3 off U. In any product of physical min-plus matrices,
on a selected affine branch every output coordinate still chooses one
of these source slopes. If T is the subset choosing the former slope,
centering gives exactly v_T, or zero when T is empty/full. The centre
gain derivative on that product branch is (|T|-|U|)/3; it need not vanish
on a rank drop. Canonical
target directions in (10) therefore give slope +1 or -1; a constant
image gives slope zero. This argument can also be applied inductively
through (11), and remains valid at tied contacts by its closed affine
formula. The centre gain is the sum of actual affine gains along the
actual word, without a Bob restart. Summation of the tight equalities
(3) gives (13) with duration k+1, not one. QED.

Lemma 4 (exact reduction to the reset atlas). If I is mortal, an infinite
tight physical path exists if and only if this finite partial interval
atlas has an infinite path from some chart parameter.

Proof. Any infinite physical tight path admits a selection of winner
labels. By Lemma 2 it has infinitely many R-pieces with fewer than H
I-pieces between consecutive R-pieces. Discard the finite prefix through
the first R-piece, choose charts of its actual successive post-reset
rows, and obtain precisely macros (11). Conversely expand every atlas
macro into its original selected physical pieces. The endpoint row
in the target chart is exactly the input row of the next macro. Chart
overlaps identify identical rows and create no switch or extra physical
edge. Every expanded step is legal and tight. Durations are positive,
so infinite atlas paths expand to infinite native-time paths. QED.

5. The interval decision uses only the established one-coordinate test

For clarity, here is a complete interface reduction for a finite PARTIAL
closed interval atlas with maps (12) and constant maps. Invariance of
the union of chart domains is not required.

Remove constants, and lift signs using o in {+1,-1}, y=os,
o'=o epsilon for s'=epsilon s+d. Then y'=y+o'd. By III 182.1 its
one-coordinate translation immortality is decidable. A positive answer
is already an infinite atlas path.

If the isometry-only answer is negative, compactness, exactly as in
Lemma 2, gives a discoverable bound J on isometry-only runs. Enumerate
it by interval feasibility. Make a FINITE directed graph whose vertices
are the constant-map pieces with their exact post-reset chart and K
parameter. Put an arc r->r' when fewer than J isometries, followed by
r', can run from r's exact output. Check these finitely many words
exactly, keeping an actual word for every positive arc. There is an
infinite atlas path precisely when this graph has a directed cycle:
an infinite path has infinitely many constants; conversely expand a
cycle using its stored words and repeat it. This includes zero
isometries between constants and constant self-loops.

This argument needs only the yes/no immortality interface of III 182.1,
not a more powerful binary reachability oracle. All expansions retain
the durations in (11). Together with Lemmas 1--4 it proves:

THEOREM 1 (one-query rank-drop elimination). For every actual primitive
Alice/complete-three-state Bob game and every supplied valid finite
K-PL physical Bellman cap (c,phi), there is a uniform algorithm using
at most one call to bounded closed K-polyhedral translation immortality
in R^2. It decides V=c versus V<c, for independently given starts and
free ends with offline Bob. Equality returns V=c in K; strictness returns
a positive rational epsilon with V<=c-epsilon. No R_N or time cutoff is
supplied. The answer to the sole query is Imm(I) for the explicit
six-orientation permutation-cell lift (9). If that answer is negative,
the remaining algorithm is unconditional and terminates.

An oracle-free version enumerates H first. It terminates on EVERY input
whose I-subsystem is mortal, and then makes the SAME exact decision.
It need not terminate when I is immortal; this limitation is explicit.

6. An effective unconditional class, and the true rank-four frontier

For each cyclic SCC of the finite translation phase graph (9), compute
the subgroup generated by displacements of closed directed walks. The
finite generators are obtained by subtracting root-to-vertex potentials,
as in pinned Theorem 24.1. If each subgroup has Q-rank <=3 in K^2,
that theorem decides Imm(I). Its guards may be arbitrary weak polyhedra;
rectangles, interior guards, and unique winners are not required.

COROLLARY 2. Theorem 1 is an unconditional terminating algorithm on
this computably recognizable class, with arbitrary physical R-pieces
and arbitrary valid finite PL caps. The same holds whenever any given
finite-history refinement of the lifted I-system passes the already-
published SCC cycle-rank test. If a sufficient depth is promised but not
given, enumerate depths and apply that test.

Both physical coordinate projections can be dense in the rank-three
case. This is not independence of two dense registers. Rank-four
components, which can have genuinely independent dense registers, are
included in Theorem 1 but not automatically decided by Corollary 2.

The precise residual object for those components has ONLY translations,
closed K-polyhedral guards, finite control, and zero Bellman slack.
Full-rank physical centre increments are constant and permutations
have been eliminated with six sheets. Rank-drop resets, arbitrary
affine gains attached to those drops, and their unbounded-looking
returns add NO further oracle problem. If arbitrarily long I-only
excursions are tight, compactness already supplies a cap-attaining
I-only path, so there is no need to solve their return relation. If
not, their bound is discoverable and the interval atlas is finite.

For comparison, existing Corollary 23.8 reduces bounded closed RECTANGULAR
K-translation immortality to equality V=0 in actual complete-three-state
primitive games with constant potential. Combining that OLD lower
reduction with the NEW upper reduction gives the useful scope sandwich:

  rectangular 2D closed translation immortality
    <= many-one physical three-state supplied-PL-cap equality
    <= one-query Turing 2D polyhedral translation immortality.

The sandwich is not a new decidability assertion for rank four. It
locates the exact missing quantifier and removes the need for a fixed
eventual-line assumption. An essential rank-two equality witness may
always be sought in the I-only subsystem; if no such witness exists,
rank-drop witnesses are decidable by the finite interval construction.

7. Optimizing any supplied finite TWO-dimensional physical PL template

Supply for each Alice vertex a finite K-triangulation of D. Unknowns are
real values at its vertices, defining a continuous PL potential, and
a real c. Refine each closed winner polyhedron by a source triangle and
the inverse image of a target triangle under its affine f_e. On each
refined polyhedron, (3) is affine in the row and linear over K in all
unknowns. Its finitely many vertex inequalities are equivalent to (3).
The refinements are independent of the unknown vertex VALUES.

The resulting finite K-LP is feasible (zero potentials and large c).
It is bounded below: any feasible cap bounds the finite physical value
by Lemma 1. A feasible finite LP with finite infimum attains it, and
ordered-field linear elimination returns its optimum c_T and one
optimizer with coefficients in K, equal to the optimum over R.

Apply Theorem 1 to that optimizer. This decides, relative to the ONE
explicit translation query, whether c_T=V or c_T>V. It decides existence
even if the template coefficients were originally quantified over R:
if any feasible template potential at c has an infinite tight path,
Lemma 1 gives V=c, and V<=c_T<=c forces c_T=V. Conversely if c_T=V,
every optimizer has an infinite tight path, by the strict-gap clause of
Lemma 1. Testing one exact K optimizer suffices.

Equality gives the exact field value and every weak/strict/equality
comparison with a supplied z in K. Strictness gives a rational gap
below c_T, NOT the exact lower value. No claim is made that some finite
template must attain V, that an unspecified successful template can be
found in finite time, or that every value belongs to K.

8. Strictly beyond physical R_N: an exact physical regression fixture

This fixture verifies a strict enlargement over VI 258's hypothesis;
it is NOT presented as a new two-independent-register value formula.

Alice has vertices A,B. From A to B there are two reset matrices with
U={1}, delta in {alpha,alpha-1}, alpha=sqrt(2)-1:

  M_delta(i,j)=C_delta(i,j)-delta/3,
  C_delta(i,j)=delta  if i=1,
                1    if i!=1 and j=1,
                0    otherwise.                       (14)

There is an edge J:B->A with diagonal entries 0 and off-diagonal entries
4. There is a loop T:A->A equal to J-1. Bob is complete on three states.
Alice's support has matrix [[1,1],[1,0]], whose square is positive.
The literal matrices define every Bob transition, all in K.

Use c=0, phi=0. Every diagonal assignment in (14) sums to zero, as
does that in J; the one in T sums to -3. Thus means never increase,
and T always loses at least one. Every M_delta has identical columns
0 and 2, hence no full-dimensional permutation winner cell. Its
tie-face diagonal permutation choices are deliberately excluded by
Section 2's full-dimensional pre-tight cell rule. J is identity on the
centered domain with osc<=4. Consequently I-only tight paths have at
most ONE edge (J), so H=2 is found by the finite search.

On A=a*1+x*1_{1}, 0<=x<=1, the reset phase is
  x'=clip(x+delta,[0,1]),
and its actual centre gain is
  -(2/3)(-x-delta)_+ -(1/3)(x+delta-1)_+.              (15)
The two closed uncut branches give x_n={n alpha} from literal zero.
Each advance is M_delta followed by J, of native duration TWO. Their
mean gain is zero and their terminal minimum is bounded, so V=0 from
all prescribed starts. The reset atlas is a genuine continuous circle
rotation, not a finite reachable-row graph.

Nevertheless physical R_N fails for EVERY N. On the open set osc(a)<4,
T^N(a)=a-N*1. Its projective map is identity, of rank two, for every N,
and T^N is a legal physical word. Those edges are simply never tight
at this cap. Thus applying R_N to all physical products would exclude
this instance forever, whereas the new test decides it with H=2.

9. Evidence and remaining quantifiers

The replay uses exact Fraction pairs for K, exact squared comparisons,
literal physical row updates, and independent Bob-walk enumeration on
short words. It checks all 27 winner-parent maps and their ranks, all
six permutation lifts, preservation of the special line directions
through every parent map, native-time gains in (14)--(15), prescribed
Bob starts, strict full-rank products T^N, and a true two-register
physical full-rank rotation fixture with distinct independent counts.
Finite tests supplement, but do not replace, the compactness, LP, and
unbounded decision proofs above. A replay result is not official Theory
acceptance or a Lean/kernel check.

Relative to VI 256--259, the deliverable is the all-template physical
rank-drop elimination and its one-query translation reduction. It does
not retry the excluded quadratic lift. It does not infer decidability
from full-square independence, from finite S_3, or from finite physical
matrix alphabets: the accumulated translations can still have Q-rank
four and two dense registers. It does not reopen the already-proved
nine-state exact-output impossibility of pinned Theorem 22.1.

Unsettled here: the residual rank-four closed polyhedral translation
immortality question, universal finite-template attainment for physical
three-state games, exact lower values after template rejection, and
general field membership in original Q6.1. No new Q6.2 conclusion.

Artifacts are held in the assigned persistent research folder. Only
runner-required completion files are written outside it. No worktree,
Lean cache, download package, or test checkout was created. Source
excerpts and retrieved HTML are retained as provenance evidence.
```

$\square$

## 261. Provenance and scope

At a supplied finite physical Bellman cap, exact equality for complete three-state Bob reduces to a single bounded closed two-coordinate translation immortality query. The negative branch computes its own rank-drop excursion bound and finishes with an exact one-coordinate atlas.

General tight rank-four translation immortality and the unrestricted field-membership problem remain open.

Proof SHA-256 `f4f082ca4bf1308e8780296afb256602397a437de2522ddfa55b5a72f386bc53`.

Independent audit SHA-256 `175aaeb559f92a5a706f3711958004336537f484bf03209ae8e7113f73bfa845`.

[Requests #1930](https://github.com/the-omega-institute/trureturing-requests/issues/1930)

## 追加锚（本行以下为增补区）

## 262. Closed fiber covers beyond finite-history cycle rank three

This addition extends the residual translation decision in §§260–261 at Theory commit `edff1d53e830ae00a4143ec25628b0df0301b84a`. It uses the one-coordinate decision of III, Theorem 182.1, and the physical rank-drop elimination of VI, §260. It preserves the hypotheses and conclusions of those antecedents.

**Theorem 262.1 (Effective closed fiber covers and the physical cap).** Put $K=\mathbb Q(\sqrt2)$ in its positive real embedding. Consider a finite directed graph with compact phase domains $E_v\subset\mathbb R^2$, each a finite union of closed $K$-polyhedra. Each edge $e:v\to w$ has a compact closed $K$-polyhedral guard $G_e\subset E_v$, a displacement $d_e\in K^2$, and $G_e+d_e\subset E_w$. Split finite unions of guards into finitely many edges and discard empty guards. All edges have duration one, and an arbitrary real point in any phase is an allowed virtual start. Write $\operatorname{Imm}(T)$ for existence of an infinite legal path.

For a cyclic strongly connected component, supply affine maps $\pi_v$ with coefficients in $K$ and nonzero linear parts, compact finite unions of closed $K$-polyhedra $C_v\subset E_v$, and one direction $F$ or $B$ for the whole component. Require $\pi_v(C_v)=D_v:=\pi_v(E_v)$ and, for each internal edge, supply $\delta_e\in K$ such that

$$
\pi_w(z+d_e)=\pi_v(z)+\delta_e\qquad(z\in G_e).
\tag{262.1}
$$

Group internal edges by $b=(v,w,\delta)$ and set

$$
J_b=\bigcup_{e\in b}\pi_v(G_e),\qquad
H_e=G_e\cap C_v\cap(C_w-d_e).
\tag{262.2}
$$

The base edge $b$ has the actual closed guard $J_b$ and increment $\delta$; no interval hull is substituted. The supplied direction must satisfy, for every group,

$$
\begin{aligned}
F:\quad&C_v\cap\pi_v^{-1}(J_b)\subseteq\bigcup_{e\in b}H_e,\\
B:\quad&C_w\cap\pi_w^{-1}(J_b+\delta)
          \subseteq\bigcup_{e\in b}(H_e+d_e).
\end{aligned}
\tag{262.3}
$$

All these requirements are decidable by finite exact linear calculations over $K$, including strict tests for failure of containment. If they hold, $\operatorname{Imm}(T)$ on the component is equivalent to immortality of its one-coordinate base, and is decidable. Every finite base word with its specified scalar start lifts with the same length and group sequence. In direction $F$ every point of its initial core fiber can be used; in direction $B$ every point of its terminal core fiber can be used for finite backward lifting. Infinite lifting in direction $B$ asserts existence of an initial point, not that every initial point works.

Consequently immortality is decidable on the checkable class whose every cyclic component either satisfies Theorem 24.1's cycle-rank-at-most-three condition or has a certificate (262.1)–(262.3). There is no cycle-rank bound on the certified components. Each component uses one choice of direction and may choose its own projections and cores.

For the physical application, let Alice's finite support be primitive, let Bob have the complete three-state graph including loops, let all actual matrices be finite and $K$-valued, and let every native edge have duration one. Supply a valid continuous finite $K$-piecewise-affine Bellman cap $(c,\phi)$ on the invariant centered row domain of §260. If every cyclic component of the original six-orientation lift of its permutation-tight subsystem belongs to the preceding class, there is a terminating decision between $V=c$ and $V<c$. In the latter case it computes a rational $\epsilon>0$ with $V\le c-\epsilon$. This conclusion includes rank drops, all weak and lower-dimensional guards, and each independently prescribed pair of Alice and Bob starts, with free ends and Bob minimizing a whole responding walk. It does not reset Bob.

The class contains physically realizable rank-four immortal and mortal examples. The immortal example below defeats the cycle-rank-at-most-three test at every finite-history depth. There is also a physically realizable rank-four example whose scalar projection is immortal although its planar relation has no two-edge path. Thus projection without fiber coverage is insufficient.

**Proof.** First consider one certified component. Compact polyhedral images under $K$-affine maps are effectively polyhedral over $K$. Their scalar images are finite unions of bounded closed intervals, including singletons. This computes $D_v,J_b,H_e$ without discarding any boundary. Identity (262.1) is tested on the entire guard, including a segment or point; it need not hold away from that guard.

Containment in a finite union is a finite linear decision, with a necessary distinction between weak and strict inequalities. Write each target polyhedron using finitely many weak inequalities. To find a counterexample to containment, choose, for every target piece, at least one of its inequalities to violate strictly. Distribute these finite choices and decide the resulting systems of weak and strict linear inequalities. Fourier–Motzkin elimination over the ordered field $K$ propagates strictness when a strict bound is combined with another bound, and treats constant inequalities exactly. It decides real feasibility; equivalently one may maximize a common bounded strict-slack variable after separating equalities. This tests all inclusions, projection equalities and affine identities above. In particular a contact point satisfying both weak bounds is retained, whereas a strict violation at that point is infeasible. These auxiliary strict tests do not turn the input guards into open guards.

For $F$, take a base path with scalar states $r_i$ and group labels $b_i$. Choose any $z_0\in C_{v_0}$ with $\pi_{v_0}(z_0)=r_0$; projection equality guarantees such a point. If $z_i$ has been chosen, (262.3) supplies an edge $e\in b_{i+1}$ with $z_i\in H_e$. Put $z_{i+1}=z_i+d_e$. This lies in $C_{v_{i+1}}$ and has projection $r_i+\delta_e=r_{i+1}$. Induction lifts every finite word and recursive choice lifts every infinite base path, preserving every native step.

For $B$, fix a finite base word of length $n$ and any $z_n$ in its terminal core fiber. The target containment supplies a suitable incoming edge $e$ and $z_{n-1}=z_n-d_e\in H_e$. Equation (262.1) gives $\pi_{v_{n-1}}(z_{n-1})=r_n-\delta_e=r_{n-1}$. Repeating constructs a complete physical word, with no jumps between unrelated fibers.

Now fix an infinite base path. Let $A_n$ be the initial core points from which its first $n$ groups can be lifted. For each fixed branch word, the requirements on the initial point are finitely many closed affine constraints, including the fixed scalar start. Hence $A_n$ is a finite union of compact real polyhedra. Backward lifting proves $A_n\ne\varnothing$. Deleting the last edge proves $A_{n+1}\subseteq A_n$, so compactness gives $z_0\in\bigcap_n A_n$. The tree of branch words feasible from this same $z_0$ has finite branching and arbitrarily large depth. An infinite branch gives the required lift. In both directions of coverage every original path projects by (262.1), so the immortality equivalence follows. Individual original edges need not preserve the cores: the restricted guards $H_e$ enforce core membership at both ends of the selected edges.

To decide the base, choose a common compact interval $[-B,B]$ containing all $D_v$. Split each $J_b$ into its closed interval components and intersect with the source domain and the inverse translate of the target domain, splitting again if necessary. The resulting increments and endpoints belong to $K$. This is exactly the arbitrary finite-mode, bounded one-coordinate closed translation input of III, Theorem 182.1. That theorem includes negative and zero increments and singleton guards; it imposes no common rotation atlas on these edges. Its lattice saturation and rotation-word MSO interpretation are used only for this scalar graph, not for two independently varying planar coordinates.

An infinite walk in a finite phase graph eventually stays in one cyclic strongly connected component. Its finite prefix may be dropped because the virtual start can be any real point of any phase. Conversely an infinite path in a component is a path of the whole graph. Decide the finitely many component restrictions, using Theorem 24.1 or the preceding scalar reduction as appropriate. This proves the abstract decision. The decision procedure takes the finite certificate as input.

For clarity, the physical interface retains the actual recurrence

$$
F_e(A)_j=\min_i(A_i+M_e(i,j)),\qquad
b(A)=\tfrac13\sum_iA_i,\qquad C(A)=A-b(A)\mathbf1.
$$

A common $B\in K$ bounds all within-row column differences of the finitely many matrices. Then every nonempty physical update has oscillation at most $B$, even when the input is the singular row for a prescribed Bob start. The centered invariant domain is the compact hexagon $D=\{a:\sum_i a_i=0,\ \operatorname{osc}(a)\le B\}$. Set $f_e(a)=C(F_e(a))$ and $g_e(a)=b(F_e(a))$ for centered input. The supplied cap means that the continuous loss

$$
\ell_e(a)=c+\phi_w(f_e(a))-\phi_v(a)-g_e(a)
$$

is nonnegative everywhere on $D$. Its validity is exactly checked on a finite closed affine subdivision. Telescoping gives $V\le c$.

Use §260's closed winner decomposition: retain full-dimensional winner cells before intersecting with potential cells and zero loss. Their closures still cover the whole domain, so tied faces and lower-dimensional tight pieces remain. A retained permutation formula has $f_e(a)=P_ea+t_e$ and its actual center gain is constant, one third of the sum of its selected matrix entries. Keep the original orientation rule

$$
y=Sa,\qquad S'=SP_e^{-1},\qquad
 y'=y+S't_e,\qquad \text{guard }SG_e,
\tag{262.4}
$$

for all six $S\in S_3$. It follows directly that $S'(P_ea+t_e)=Sa+S't_e$. The mode retains the physical control and orientation. No sheet, gain or physical duration is changed. Apply the certified component decision to this translation graph. An infinite lifted path decodes to an infinite physical tight path and gives equality at the cap.

On a negative answer for the permutation subsystem, continue by testing the rank-drop pieces. Compactness and finite branching give a discoverable $H$ with no $H$-edge permutation-only tight word: enumerate lengths and exact closed affine feasibility until all words of one length fail. Every infinite tight physical path would then have a rank drop in every block of $H$ selected pieces. The images of the finitely many rank-drop pieces are compact segments or points in the three canonical directions $v_U=\mathbf1_U-(|U|/3)\mathbf1$, with $U=\{1\},\{2\},\{1,2\}$. Parameterize these images over $K$. Enumerate every excursion $I_1\cdots I_kR$, $0\le k<H$, imposing all original guards and the exact final chart condition. Its source parameter guard is a closed interval or point, and its actual duration is $k+1$.

As proved in §260, each nonconstant chart map is $s\mapsto s+d$ or $s\mapsto-s+d$; the remaining maps are constant. To see why there are no missing slopes, along a selected min-plus product each raw output slope is one of the two raw source slopes. Centering therefore gives either $v_T$ for a subset $T$, its opposite under the chosen chart convention, or zero. This gives precisely slopes $+1,-1,0$. Actual center gains on these excursions can depend affinely on $s$ and are kept, with their true durations; summing the original zero-loss identities is their Bellman identity. No constant-gain assumption is imposed on rank drops.

This finite partial interval atlas is immortal exactly when the full tight physical relation is immortal: discard a prefix through the first rank drop in one direction, and expand each stored excursion into its original edges in the other. Chart overlaps represent identical physical rows, so they cause no additional move. Lift the signs of the nonconstant isometries to two orientations and apply III, Theorem 182.1. If that subsystem is mortal, discover a finite bound on isometry-only runs. The constant-map pieces then give a finite graph: connect two such pieces exactly when a bounded isometry word followed by the second constant piece can start at the first piece's exact output. An infinite atlas path is equivalent to a cycle in this graph. This handles all reset cases, including constant self-loops and singleton guards.

If the whole tight relation is mortal, compactness supplies a native length $N$ with no tight $N$-edge word. On the finitely many legal words and compact centered domain, the sum of continuous nonnegative losses has a common positive minimum $\delta\in K$. Compute it by exact affine subdivision and linear optimization. Dividing words into $N$-edge blocks gives $V\le c-\delta/N$; choose a rational $0<\epsilon<\delta/N$. Thus the complete algorithm has both terminating branches.

Finally, equality witnesses concern the original starts. For every whole physical word $u$, monotonicity and scalar-shift equivariance give $\|F_u(A)-F_u(A')\|_\infty\le\|A-A'\|_\infty$ for finite rows. From any prescribed Alice start take an actual positive-length connector to the phase of a virtual tight path. For a prescribed Bob start use the actual singular initial row; its first actual complete-matrix update makes it finite. Compare the resulting finite row with the virtual row under the same predetermined suffix word. Nonexpansiveness bounds their difference at every horizon by one constant, while connector length and cost are counted. The virtual tight path has rate $c$ by telescoping bounded potentials. Terminal minimum and center differ by a bounded quantity. Hence the physical value is $c$ for every independently prescribed pair of starts. The negative block bound applies after the same finite prefix and gives the strict gap under all these conventions. Bob's recurrence and minimization run through the whole concatenated word throughout this argument.

Here are explicit examples, including all boundary conventions.

Put $\alpha=\sqrt2-1$, $L=3/4$, $\gamma=1-\alpha$, $a=2\alpha-1/2$, $b=\alpha+1/2$, and $J=[a,b]$, of length $\gamma$. For $x\in[0,L]$ use the three closed translations

$$
\begin{array}{c|c}
I_1=[0,L-\alpha]&d_1=\alpha\\
I_2=[L-\alpha,1-\alpha]&d_2=2\alpha-1\\
I_3=[1-\alpha,L]&d_3=\alpha-1.
\end{array}
\tag{262.5}
$$

Their sources and their shifted images both cover $[0,L]$. On half-open representatives they are the first-return map of rotation by $\alpha$ on the unit circle to $[0,L)$. The first and third pieces return in one rotation, and the second in two: direct addition gives exactly (262.5). Irrational rotation visits every open subinterval infinitely often, so every such induced orbit and every tail is dense in $[0,L]$. The return counts are only a proof of this statement; each displayed branch is one native edge below.

For $y\in[0,1]$ use

$$
\begin{array}{c|c}
D_1=[\alpha,\alpha+1/2]&s_1=-\alpha\\
D_2=[a,2\alpha]&s_2=1-2\alpha\\
D_3=[a,a+3\alpha-1]&s_3=2-4\alpha\\
D_4=[a+3\alpha-1,b]&s_4=1-3\alpha.
\end{array}
\tag{262.6}
$$

The first two images are $[0,1/2]$ and $[1/2,1]$. Their source union is $J$, and the last two branches also have source and image unions $J$. Restricted to $J$, branches 2 and 1 on $[a,a+\alpha]$ and $[a+\alpha,b]$, respectively, implement rotation by $-\alpha$ on the circle of length $\gamma$. These subguards lie in the stated full guards. Branches 3 and 4 implement rotation by $-2\alpha$ there. The two representatives at each seam are preserved by the closed branches. The ratio $\alpha/\gamma=\sqrt2/2$ is irrational.

Take one phase, $E=[0,L]\times[0,1]$, and the twelve loops with guard $I_i\times D_k$ and shift $(d_i,s_k)$. All sources and images lie in $E$. With $\pi(x,y)=x$ and $C=E$, direction $B$ holds for each $i$: the first two target $y$-intervals alone cover the full target fiber, including $0$ and $1$. Direction $F$ on $E$ fails because the source fibers miss $[0,1]\setminus J$. The smaller core $[0,L]\times J$ has the same scalar projection and satisfies $F$, by the closed circle subbranches just identified. The scalar base (262.5) is total; hence the planar relation is immortal.

Its cycle group is exactly $(\mathbb Z+\alpha\mathbb Z)^2$. Indeed all shifts lie in that group. Differences between $i=1$ and $i=3$ give $(1,0)$, and between $i=2$ and $i=3$ give $(\alpha,0)$. Subtracting $(\alpha,0)$ from $(d_1,s_1)$ gives $(0,-\alpha)$. The difference between $k=2$ and $k=1$ gives $(0,1-\alpha)$, hence also $(0,1)$. All twelve edges are one-phase loops, so these are generators of the cycle group itself. Its rational rank is four.

There is an infinite path every tail of which is dense in $[0,L]\times J$. Fix a dense half-open induced $x$ orbit. At each step choose either one or two applications of the same $y$ rotation. In a block of $n$ steps every count $n+k$, $0\le k\le n$, is possible. For any nonempty open $y$-arc, irrational minimality and compactness give a uniform finite hitting bound for consecutive rotation counts: the backward translates of the arc form an open cover of the circle and a finite subcover has some largest index $N$. Choose an arbitrarily large block length $n\ge N$ whose $x$ endpoint is in a desired open $x$ interval. Starting from the point after $n$ rotations, some further $k\le N\le n$ reaches the desired $y$ arc. Choose $k$ of the block's steps to have speed two. Thus the block ends in the desired product rectangle. Repeatedly request a countable basis of product rectangles, each infinitely often. The resulting path uses actual branches of (262.6), stays in $J$, and has every tail dense. The labels can be fixed in advance from this construction; there is no responding Bob restart or adaptation to Bob's path.

Fix any history depth $m$. If all cyclic components in its finite-history refinement had cycle rank at most three, apply Theorem 24.1 in the eventual component of this dense path. Its phase potentials $h_v$ and a nonzero $K$-linear form $\ell$ make every transformed projected edge increment lie in a discrete group $h\mathbb Z$, or all equal zero. Boundedness then permits only finitely many values of $\ell(z-h_v)$ on the path. Undoing the finitely many phase potentials confines its tail to finitely many parallel affine lines. Such a closed set cannot contain a rectangle-dense tail. This contradiction proves that some cyclic component has rank four at every $m$. The history lift exists after the first $m$ native edges, as in Proposition 24.2.

The examples are literal physical inputs. For any rectangle $R=[l_1,u_1]\times[l_2,u_2]\subset[0,1]^2$ above and shift $\eta=(\eta_1,\eta_2)$, set

$$
C_R=\begin{pmatrix}0&u_1&u_2\\-l_1&0&1\\-l_2&1&0\end{pmatrix},\qquad
 t_0=-\tfrac13(\eta_1+\eta_2),\quad
 t_1=t_0+\eta_1,\quad t_2=t_0+\eta_2,
\qquad M_R(i,j)=C_R(i,j)+t_j.
\tag{262.7}
$$

Bob has all nine transitions. Alice has one vertex with the twelve corresponding loops and one loop whose matrix has every entry $-1$. Both supports are primitive. Every diagonal assignment in (262.7) sums to zero, so column minima imply that the mean never increases, for any finite row. Equality of means requires equality in every diagonal bound. For $x=A_1-A_0$, $y=A_2-A_0$, its comparisons give exactly $l_1\le x\le u_1$, $l_2\le y\le u_2$ and $|x-y|\le1$; the last condition follows already from $R\subset[0,1]^2$. Thus the tight relation is precisely the prescribed rectangle and, on it, the actual projective update is $(x,y)\mapsto(x,y)+\eta$. The added loop loses at least one unit of mean and is never tight. The cap $c=0$, $\phi=0$ is valid. The immortal example therefore has $V=0$ from all stated starts.

Every rectangle here has a nonempty interior with strict diagonal winners. Every other permutation assignment has strictly positive sum, as seen by comparing with those strict winners at an interior point. It cannot be a simultaneous winner permutation. Thus the full-dimensional permutation formula on the tight rectangle is the identity. Boundary labels from rank-drop winner cells may represent the same true update; they create no extra physical tight states. In (262.4) the six orientation sheets are fixed for these identity pieces. On sheet $S$, transport the domain, core and projection by $S$, using $\pi_S(y)$ equal to the physical $x$ coordinate decoded from $S^{-1}y$. This retains all sheets and gives the same certificate on each. All full-rank center gains are the actual constant zero, and every native duration is one.

For a mortal companion, retain all shifts and $y$ branches but replace the three $x$ guards by

$$
[0,e],\quad[L-\alpha,L-\alpha+e],\quad[L-e,L],
\qquad e=1/100.
\tag{262.8}
$$

Their respective images are $[\alpha,\alpha+e]$, $[L+\alpha-1,L+\alpha-1+e]$ and $[L+\alpha-1-e,L+\alpha-1]$. Each is disjoint from every source interval in (262.8), including endpoints. Hence no two-edge planar or scalar word exists. The guards remain nondegenerate and all twelve one-phase shifts remain, so the cycle rank is still four. The same $B$ certificate with full core passes: its target fiber coverage is unchanged. The base is now mortal. Formula (262.7) realizes it with entire tight relation of horizon less than two. In fact, with $\rho=2\alpha-L-e$, the explicit physical bound is $V\le-\rho/6<-1/100$, as proved below.

For the projected false positive, keep $e=1/100$ and put $U=\{\alpha,\alpha+1/4,2\alpha\}$. For each $u\in U$, $v\in\{\alpha,2\alpha\}$ and $k\in\{0,1\}$ take

$$
R_{u,v,k}=[0,e]\times\bigl([0,1]\cap[k-v,1+k-v]\bigr),
\qquad d_{u,v,k}=(u,v-k).
\tag{262.9}
$$

These are twelve nondegenerate closed rectangles with images in the unit square. Every image has $x>e$, so no two-edge planar path exists. Nevertheless $\pi(x,y)=y$ gives two total closed circle-rotation relations and an immortal scalar base. Every individual scalar guard has a nonempty compact physical fiber, which does not provide compatible fibers for successive edges. On the full square, source coverage fails because all source $x$ lie in $[0,e]$; target coverage fails because all target $x$ lie in the proper union $\bigcup_{u\in U}(u+[0,e])$. Rank four follows from the differences $(1/4,0)$ and $(\alpha,0)$, the wrap difference $(0,1)$, and subtracting $(\alpha,0)$ from $(\alpha,\alpha)$ to obtain $(0,\alpha)$. Formula (262.7), with the same lossy loop, realizes this as a primitive complete-three-state physical game with cap zero and $V<0$. Thus the false positive is physical and retains all closed wrap endpoints.

The explicit negative bounds follow from a rectangular deficit estimate valid even off the tight guards. For a guarded physical step define

$$
v_j(t)=A_j(t)+t_j-A_j(t+1)\ge0,\qquad
C_j(t)=\sum_{r<t}v_j(r).
$$

The sum of the three deficits is three times the mean loss, because the diagonal offsets sum to zero. In a two-edge block beginning at time zero, write $D$ for its total mean loss. Column $0$ compared with row $1$, and column $1$ compared with row $0$, give

$$
l-v_0(t)\le x(t)\le u+v_1(t).
$$

The virtual row adding only the diagonal offsets is $A(t)+C(t)$, whose $x$ coordinate is $X(t)=x(t)+C_1(t)-C_0(t)$. Since all deficits are nonnegative, for $t=0,1$ it lies in the relevant source interval enlarged on the left by $C_0(2)$ and on the right by $C_1(2)$. Moreover $X(1)-X(0)$ is exactly the first native $x$ displacement. Thus the translated first source interval and the second source interval, enlarged by this same asymmetric amount, must meet. Their original distance is at most $C_0(2)+C_1(2)\le3D$.

For (262.8), exact comparison of the nine interval pairs gives minimum distance $\rho=2\alpha-L-e>0$, so $D\ge\rho/3$. For (262.9), both source intervals are $[0,e]$ and the first displacement is at least $\alpha$, so $D\ge(\alpha-e)/3$. A block containing the constant $-1$ loop instead loses at least one unit, larger than either bound. Dividing long native words into pairs and using terminal minimum at most mean gives respectively

$$
V\le-\frac{2\alpha-L-e}{6}<-\frac1{100},\qquad
V\le-\frac{\alpha-e}{6}<-\frac1{16}.
\tag{262.10}
$$

These inequalities hold for all finite initial rows. For a prescribed Bob start, discard only the first actual finite-producing edge when taking the asymptotic upper bound. The exact constants require no rounding or perturbation of a boundary.

Uniform direction inside a component is necessary for this argument. A rational two-phase counterexample uses domains $\{0\}\times[0,1]$, $\pi(x,y)=x$, and zero scalar increments. From $A$ to $B$ use source $y$ intervals $[0,1/3]$, $[1/3,2/3]$, $[2/3,1]$ and shifts $2/3$, $1/3$, $0$. They cover every source fiber ($F$), but all images lie in $[2/3,1]$. From $B$ to $A$ use source $[0,1/3]$ and the three shifts $0$, $1/3$, $2/3$; their images cover every target fiber ($B$). The scalar two-cycle is immortal. No $A\to B$ edge can be followed by a $B\to A$ edge, since their intermediate $y$ sets have a gap $1/3$. A path beginning at $B$ has at most two edges. The linear part of $\pi$ is nonzero even though its restriction to each line domain is constant. Thus this example belongs to the permitted lower-dimensional setting and proves the failure of edgewise mixing with every endpoint retained. $\square$

## 263. Provenance, independent audit and exact scope

The question is Tom Meyerovitch and Aidan Young, *Rationality and computability of the covering radius for sofic shifts*, arXiv:2603.21449v1, equation (6) and Question 6.1, CC BY 4.0: <https://arxiv.org/html/2603.21449v1>. The reused repository results are the assignment-threshold volume, Definition 23.1, Corollary 23.8, Theorem 24.1 and Proposition 24.2; continuation III, Theorem 182.1; and continuation VI, §§260–261, at the stated Theory commit. The scalar theorem's external MSO input is Muchnik–Pritykin–Semenov, *Sequences close to periodic*, Theorem 3.1.6, <https://arxiv.org/html/0903.5316v1#S3.SS1.Thmtheorem6>. No planar MSO interpretation is claimed here.

The closed fiber-cover argument and fixtures are derived in the author's `dec12-integrated-frontier/q61/proof.txt`, SHA-256 `2267c159e18ddac73a957e8b381b940dfe491ae3acefb36909c0b7716f45b21b`. This addition was prepared by a separate audit worker after checking the original argument and its exact-commit antecedents. It is an ordinary mathematical proof. The author's exact arithmetic replay was inspected and rerun: it passed 2,640 physical grid evaluations, all 36 orientation identities, a 559-native-edge path visiting 18 requested open boxes, and 24 whole-Bob-walk checks with free or prescribed starts. An independently written rational-pair check uses strict Fourier–Motzkin elimination to verify the complete tight-rectangle identities over all real inputs and their closed boundaries, in addition to coverage, rank and mortality calculations. The proofs establish the unbounded lifting, density, all-history obstruction and asymptotic physical comparison.

The result is an additional decidable class with a checkable supplied certificate, including genuine physical rank-four examples outside every finite-history cycle-rank-three test. Arbitrary residual rank-four systems, exact lower values after rejecting the supplied cap, universal finite-template attainment and general field membership in Q6.1 remain open.

## 追加锚（本行以下为增补区）
