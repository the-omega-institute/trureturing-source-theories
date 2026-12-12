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
