# Meyerovitch–Young Q6.1 — Exact offline values for certified acyclic unit-column rotation strips

For a class of primitive games with two Bob states in Meyerovitch–Young Question 6.1 (v1), this volume gives a finite algorithm for the exact value in $\mathbb Q(\sqrt2)$. The weighted no-clipping dynamics must advance one lattice column per edge, have an acyclic component order on open phase cells, and synchronize with full support inside each component. The algorithm retains literal boundary contacts and computes exact reset suprema. In a primitive four-vertex game, every sequence approaching one such supremum requires two internal durations to tend to infinity on the same rotation orbit.

This volume gives mathematical proofs and finite exact replay. It uses the `generic-v1` volume structure. Subsequent additions go after the terminal append anchor.

## 1. The primitive offline game and the strip certificate

Let $K=\mathbb Q(\sqrt2)$, $\alpha=\sqrt2-1$, and $\Lambda=\mathbb Z+\mathbb Z\alpha$. Use the original offline order of play. Alice chooses a complete walk of $n$ edges in a finite primitive directed multigraph $H$. Bob then minimizes over complete walks of $n$ edges with both endpoints free in $G$, the two-state graph with one edge for every ordered pair including loops. Alice's endpoints are also free. For an Alice edge $e$, Bob's edge $i\to j$ costs $f_i(e)+c\mathbf 1_{i\ne j}$, with $f_0(e),f_1(e),c\in K$ and the same positive $c$ on all switches. Writing $\mathcal W_n$ for the set of $n$-edge walks and $P$ for this payoff, the two values are

$$
V_n=\max_{p\in\mathcal W_n(H)}\min_{q\in\mathcal W_n(G)}
       \sum_{k=1}^{n} P(q_k,p_k),\qquad
V=\lim_{n\to\infty} V_n/n.
$$

This is the finite-horizon definition in §4 immediately before equation (6) and the limiting value in (6), with $K$-valued payoffs as in Question 6.1. [Meyerovitch–Young v1, §4](https://arxiv.org/html/2603.21449v1#S4.Ex38) · [Equation (6)](https://arxiv.org/html/2603.21449v1#S4.E6) · [Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1)

For a fixed Alice walk, $a_i$ is the minimum accumulated payoff of a Bob walk ending at $i$. Both initial scores are zero and the terminal payoff is $\min(a_0,a_1)$. With $b_i=a_i+f_i(e)$ the next scores are

$$
a'_0=\min(b_0,b_1+c),\qquad a'_1=\min(b_0+c,b_1).
$$

Set $W=2c$, $\delta_e=f_0(e)-f_1(e)$, $g_e=(f_0(e)+f_1(e))/2$, $x=a_0-a_1+c$, and $m=(a_0+a_1)/2$. The cases $b_0-b_1<-c$, $|b_0-b_1|\le c$, and $b_0-b_1>c$ give

$$
x'=\operatorname{clip}_{[0,W]}(x+\delta_e),\qquad
m'-m=g_e-\tfrac12\operatorname{dist}(x+\delta_e,[0,W])=:R_e(x).
$$

The literal initial phase is $x=c$. A **no-clipping step** has $x+\delta_e\in[0,W]$, including either exact contact. A **strict reset** has $x+\delta_e$ outside that interval and ends at the corresponding boundary. Every Alice edge takes one unit of time.

For a virtual start at any $x\in[0,W]$, initialize the two scores to $((x-c)/2,-(x-c)/2)$. Their sup norm distance from the literal initial scores is at most $c/2$. The min-plus update is order preserving and commutes with common translations, so it preserves this bound along the very same Alice walk. The virtual terminal mean differs from the virtual terminal minimum by $|x_n-c|/2\le c/2$. The virtual gain $\sum_e R_e$ therefore differs from the literal offline payoff by at most $c$ for every word and every horizon. This allows arbitrary virtual starts for rate lower bounds, including repeated reset cycles.

Take a positive integer $s$ with $U=sW$ and $D_e=s\delta_e$ all in $\Lambda$. The certificate requires that every edge with $|D_e|\le U$ have $D_e\in\alpha+\mathbb Z$, including edges feasible solely at equality. Edges with $|D_e|>U$ always strictly reset. Write $X=sx$, take $R(t)=\{t+\alpha\}$ on $[0,1)$ with braces denoting fractional part, and put $t_b=\{b\alpha\}$ for integer columns $b$. The lattice point $X\in\Lambda$ has the unique representation $X=j+t_b$ with $j\in\mathbb Z$ and $b$ its coefficient of $\alpha$ in the basis $(1,\alpha)$. An active track is $(v,j)$ with $v$ an Alice vertex and $0\le j+t_b\le U$. A no-clipping edge with $D_e=h+\alpha$ advances from $b$ to $b+1$ and from row $j$ to row $j+h+\lfloor t_b+\alpha\rfloor$.

At a general circle phase use the same row formula and closed guards. On active source and target tracks the one-step max-plus matrix $M(t)$ gives weight $g_e$ to a legal edge, maximizes over parallel edges with the same track endpoints, and assigns $-\infty$ to missing entries. Products use $(AB)_{ij}=\max_k(A_{ik}+B_{kj})$. The active sets, carry, edge guards, and matrices are constant on open arcs separated by finitely many cuts $\{k\alpha\}$, including the seam $0$. Indeed, all tests are row bounds, guard equalities with lattice constants, or carry changes. At cuts use the literal track and every allowed equality. Irrationality implies $\{k\alpha\}=t_b$ exactly when $b=k$.

Partition the finite ambient track set into $m\ge2$ components. Every component has nonempty active tracks on each open one-step cell. A supplied strict topological order advances along every intercomponent edge on each such cell, and at least one open-cell intercomponent edge exists. Singleton columns retain all literal transfers, with no order restriction there. For each component $i$ a positive integer $L_i$ certifies that every generic product

$$
P_{i,L_i}(t)=M_i(t) M_i(Rt)\cdots M_i(R^{L_i-1}t)
$$

of internal one-step matrices is finite on **all** active source-target pairs and has additive rank one. This means that its entries are $u_a+v_d$ for some source and target vectors. The length-$L_i$ generic cells remove the finitely many backwards translates of the one-step cuts for times $0,\ldots,L_i-1$. Compute the product on each open cell, checking full finiteness and the rectangle identities $P_{ab}+P_{cd}=P_{ad}+P_{cb}$. This and the component-order check are finite tests. With the partition and horizons unknown, a positive search over partitions, orders, and horizon tuples finds a certificate whenever one exists.

## 2. Finite computation of the value

**Theorem 2.1 (Exact value under the acyclic synchronization certificate).** For every primitive offline game satisfying §1, there are computable means $\mu_i\in K$ for the generic internal components. The free-start no-clipping value is $\rho=\max_i\mu_i$. For every pair of labels $(v,X)$ with $X\in\{0,U\}$, the supremum of $Q-\rho d$ over segments from the first label to the second is computable in $K\cup\{-\infty\}$. Here $Q$ is the gain, the segment is a possibly empty no-clipping prefix followed by one strict reset, and $d$ includes that reset. The algorithm also decides attainment for each nonempty pair. The value $V$ of the original game is computable in $K$.

### 2.1 Internal products and their means

Suppress the component index and write $L$ for the certified horizon. Work first at phases outside the entire orbit of $0$. These phases meet no cuts at any iterate. Each internal one-step matrix has a finite entry in every source row and every target column, because it appears as the first and as the last factor of a full finite $L$-product. Take any row of $P_L(R^{-L}t)$ and subtract its maximum. Its resulting vector $p(t)$ is independent of the row and has maximum zero. A full finite rank-one matrix stays full finite rank one on right multiplication by a matrix with no empty target column or on left multiplication by a matrix with no empty source row. Factoring the length-$L+1$ product from $R^{-L}t$ by its first and by its last factor therefore gives

$$
p(t)M(t)=\gamma(t)+p(Rt),\qquad
\gamma(t)=\max_d(p(t)M(t))_d.
$$

In the factorization that removes the first edge, the normalized rows of the remaining $L$-product are $p(Rt)$. In the factorization that removes the last edge they are obtained by normalizing $p(t)M(t)$. Both $p$ and $\gamma$ are $K$-valued step data with finitely many orbit cuts. Let $\mu$ be the sum, over open cells, of the value of $\gamma$ times the cell length. It belongs to $K$.

For an open arc starting at $a$ of length $\ell=\{k\alpha\}\in(0,1)$, its indicator centered by $\ell$ equals $\{t-a-k\alpha\}-\{t-a\}$ off the endpoints. This is $H(t)-H(Rt)$ with the following signed transfer functions:

$$
H(t)=
\begin{cases}
\displaystyle\sum_{r=1}^{k}\{t-a-r\alpha\}, & k>0,\\
\displaystyle-\sum_{r=0}^{-k-1}\{t-a+r\alpha\}, & k<0 .
\end{cases}
$$

The sums telescope. Every proper cell between orbit cuts has such a length. For a constant on the entire circle the centered function is zero. Summing the transfers with the values of $\gamma$ yields a bounded piecewise-affine $H$ over $K$ with orbit cuts and $\gamma-\mu=H-H\circ R$ off its cuts and those of the step data. Summing the arc identity gives a discrepancy from $n\ell$ bounded by twice the supremum of the absolute value of the arc transfer function. Endpoint conventions change the count by at most one visit per endpoint on a literal rotation orbit.

Let $r_a(t)=\max_d P_L(t)_{ad}$. Induction from the $L$-product and the normalized update gives, for an internal run of length $n\ge L$,

$$
\begin{aligned}
P_n(t)_{ad}
 &= r_a(t)+(n-L)\mu + H(R^L t)-H(R^n t)+p_d(R^n t),\\
P_n(t)_{ad}-\rho n
 &= A_a(t)+B_d(R^n t)+(\mu-\rho)n,\qquad\text{(1)}\\
A_a(t)&=r_a(t)-L\mu+H(R^L t),\qquad B_d(t)=p_d(t)-H(t).
\end{aligned}
$$

These weights are achieved on finite internal paths with the specified endpoints. The endpoint functions are bounded, piecewise affine over $K$, and have orbit cuts. For $n<L$ the actual $n$-step product applies, including the identity at length zero. For each component choose $C_i\ge0$ bounding the excess over $n\mu_i$ for every such generic run. Take a maximum using the finitely many short products and the endpoint suprema in (1).

### 2.2 Literal columns, contact times, and the no-clipping rate

For a boundary $q\in\{0,U\}$ let $b_q$ be its coefficient of $\alpha$. A contact with $q$ has arrival column $b_q$ and source column $b_q-1$. From a lattice seed in column $b_*$, the contact must be edge number $b_q-b_*$ of the no-clipping prefix, counting from one. This requires a positive index and holds for negative seed columns and equality-only edges. At the seam distinct active rows can have the same fractional phase. Their literal rows determine the guards. From a nonlattice start the coset modulo $\Lambda$ is unchanged along no-clipping translations, so any first boundary arrival is a strict reset and starts a new prefix at the boundary's known column.

Form the finite set $J$ of column indices of the cuts of the active sets, one-step matrices, intercomponent guards, and $p,\gamma,H,r,A,B$ in every component. Include the seam, the cuts of the short products and the length-$L_i$ products, and the cuts of all strict exit guards and their affine weights. From track $(v,j)$ at phase $t$, a proposed strict final edge $e$ contributes

$$
g_e-\rho-\operatorname{dist}(j+t+D_e,[0,U])/(2s).
$$

Its strict side fixes the destination boundary, and all guard and affine-piece cuts are orbit cuts. Mark a no-clipping step $b\to b+1$ if either column is in $J$. In a positive-length unmarked stretch the open-cell expressions apply at every visited column, including each column used for the initial $L_i$-product and for every subsequent normalized update and transfer identity. The identities extend from the dense set outside the orbit of $0$ to these open cells. Length-zero runs use the identity at the actual phase. Translating a cut backwards through a fixed chunk of $d$ edges places its index at $k-d$.

If a finite no-clipping word is feasible from any real scaled phase, let $S_0=0,S_1,\ldots,S_n$ be its partial displacement sums. Its exact interval of scaled starts is

$$
[-\min_{0\le i\le n}S_i,\ U-\max_{0\le i\le n}S_i].
$$

Both endpoints lie in $\Lambda$, and every point in the interval reproduces the word with the same sum of common rewards. This includes a singleton and applies even when the physical start $sc$ lies outside $\Lambda$.

Set $\rho=\max_i\mu_i$ and call component $i$ critical if $\mu_i=\rho$ and subcritical if $\mu_i<\rho$. An unmarked stretch visits a chain of at most $m$ components and crosses at most $m-1$ times. An internal duration $n_i$ contributes at most $C_i+(\mu_i-\rho)n_i$ to the centered weight. The cross weights are bounded. Because the column increases by one, a word has at most $2|J|$ marked steps, each with bounded centered reward. Splitting at those steps yields an explicit $C_{\rm nc}\ge0$ bounding the excess over $\rho n$ of every length-$n$ no-clipping word. The lattice-start argument extends the bound to real starts. Conversely, start a critical component in a column past all marks. Its full-support products of every length $n\ge L_i$ give weight $\rho n+O(1)$ by (1). The free-start no-clipping rate exists and is exactly $\rho$. The virtual comparison also gives the original game a rate lower bound of $\rho$.

For a given boundary label $a=(v,X)$, the seed column $b_a$ is the coefficient of $\alpha$ in $X$. Its row is $X-t_{b_a}$. Choose an integer $T$ strictly greater than every index in $J$, all columns incident to marks, and both seed columns. From each seed apply literal no-clipping max-plus dynamic programming up to column $T$. At a source column $b<T$, evaluate each proposed strict exit with the literal row and record the best centered reward to each destination label. The equality cases are no-clipping transitions in the dynamic program. The exact surviving weight at track $r$ in column $T$ is $w_r$ and is $-\infty$ if unreachable. It represents $T-b_a$ elapsed edges. Any later segment must pass through a surviving track at $T$. An exit with source column $b$ has total duration $b-b_a+1$, including the strict exit itself. An exit with source $T$ is treated in the tail. A cut pulled back through a later fixed chunk has index $k-d\le k<T$. Consequently every tail variable lies off the cuts imposed on it, including those from long fixed chunks.

### 2.3 Open phase choices on one forward orbit

For every forward time threshold the irrational rotation hits every nonempty open interval. To see this effectively, pigeonhole $N+1$ fractional parts of multiples of $\alpha$ to find $1\le q\le N$ with $0<\varepsilon=\|q\alpha\|<2/N$. Forward multiples of $q$ advance by $+\varepsilon$ or $-\varepsilon$ modulo one. From any start, the first $\lfloor1/\varepsilon\rfloor+1$ such points have gaps at most $\varepsilon$. Take $2/N$ smaller than the interval length and apply the net from the phase at the given threshold. A hit occurs within an additional $q\lfloor1/\varepsilon\rfloor$ steps. All comparisons are exact over $K$ for the data used here.

Now prescribe a finite sequence of fixed chunks and flexible internal runs, with an open target interval for each flexible terminal phase and any separate lower bound on each flexible duration, at least its synchronization horizon. Choose the first duration by forward-tail density, advance the intervening chunk by its actual $d$ edges and rotation $R^d$, and choose the next duration from that actual phase. Induction hits the specified intervals on one and the same orbit, including when a chunk has length zero. Repeating the argument for arbitrary open subintervals gives density in their product. Each fixed-chunk phase is an exact rotate of the most recent flexible terminal phase, or of the literal start. Its guard and weight conditions must be pulled back to that phase. Full support realizes the designated active endpoints of every flexible run for every chosen duration.

### 2.4 Exact reset excess, including attainment

For an ordered pair $a,b$ of reset labels, write $E_{ab}=\sup(Q-\rho d)$ over the segments in the theorem, with $E_{ab}=-\infty$ for the empty family. The dynamic program in §2.2 already gives the early exits. For the rest, enumerate surviving initial tracks at $T$, directed chains of components, an actual intercomponent edge for each cross, the track endpoints of each internal run, and the actual final exit edge. These choices are finite by acyclicity. Each cross takes one step. In the feasibility pass choose each internal length from $0,\ldots,L_i-1$ or declare it flexible with length at least $L_i$, also for subcritical components. Consecutive fixed moves form chunks. A fixed internal run requires a finite entry of the exact product. A cross uses the actual closed guard and track endpoints, a flexible run requires active endpoints, and the exit uses its actual strict guard and specified destination.

Use one variable for each flexible terminal phase. Pull back all fixed-piece and activity cuts by the known rotations. Each variable has finitely many open cells with endpoints in $\Lambda$ modulo one. Tests involving only the phase at $T$ are exact. The remaining feasibility tests are constant on each resulting open box. Literal tail phases avoid the box boundaries by §2.2. Every actual segment selects a feasible box or an entirely fixed chain. Conversely, §2.3 gives a tuple of actual durations realizing each retained box, and the finite paths concatenate at the specified tracks and phases. Find one such witness by exact forward returns and finite dynamic programming for the selected durations. An entirely fixed chain is tested at its literal phase. This decides emptiness even if only early exits supply a witness.

For a nonempty pair let $E_0$ be the centered reward of any such finite witness, early or late. There is a computable $C$ such that every tail segment satisfies

$$
Q-\rho d\le C-\sum_{i\ \mathrm{visited}}(\rho-\mu_i)n_i,\qquad\text{(2)}
$$

where $n_i$ counts the internal moves in the tail. For instance add the maximum of zero and the finite surviving head weights, $\sum_i C_i$, and $m\max(0,\max_e(g_e-\rho))$ for the at most $m-1$ crosses and the final exit. The exit's overshoot penalty is nonpositive. Increase $C$ if needed to cover the early exits. If there are subcritical components let $\Delta=\min_{\mu_i<\rho}(\rho-\mu_i)>0$. Any tail segment matching or exceeding the witness satisfies

$$
\sum_{\mu_i<\rho}n_i\le\left\lfloor(C-E_0)/\Delta\right\rfloor.
$$

Keep the witness as a candidate. A negative bound excludes tail improvement. This controls the small and large subcritical lengths without bounding any critical duration.

Repeat the enumeration with subcritical durations fixed within this bound and critical durations either fixed below $L_i$ or flexible. Add the head weight, each fixed product entry minus $\rho$ times its length, each cross weight $g_e-\rho$, and the centered strict exit weight. Each flexible critical reward is exactly $A_{i,a}(\mathrm{start})+B_{i,d}(\mathrm{end})$ by (1). Pull back all weight cuts under the fixed rotations and refine the boxes. On each retained box the total reward is affine over $K$ in the flexible terminal phases. A bounded subcritical run contributes with its actual duration and correlates its two endpoint phases exactly.

The affine supremum equals the maximum of the affine extension at the corners of the closed box, taken with the one-sided values from that open box. Density along actual concatenated paths yields the exact same supremum over literal segments. A corner at an exit contact gives only a limiting value. It supplies no strict-exit witness. The best of these finite corner values, early exits, entirely fixed chains and the retained witness gives $E_{ab}$. All interval operations, signs, and floors are effective in $K$. Attainment holds exactly if some maximizing head, witness, or fixed-chain candidate attains it, or a maximizing open box has constant objective in every flexible coordinate. On a box with a nonzero slope a favorable motion inside that coordinate increases the objective at every interior point.

### 2.5 Reset cycles and all game horizons

There are $N=2|\mathcal V_H|$ boundary labels. Between them use the directed graph with weight $E_{ab}$ when finite. A cycle with positive total in this graph exists exactly when actual reset segments can form a cycle with positive total centered gain. An actual positive cycle is bounded above by its supremum weights. In the reverse direction approximate the finitely many suprema within a tolerance smaller than the positive margin divided by the cycle length. The segments match at the exact vertex and boundary labels. Finite segment enumeration therefore finds an actual positive cycle whenever the graph test succeeds.

Let $\tau$ be the maximum of $\rho$ and the supremum of rates $Q/d$ of actual reset cycles, using $-\infty$ when there are none. This is finite by bounded edge rewards. Split any play at its strict resets. The initial no-clipping prefix and first reset, and the final no-clipping suffix, have uniformly bounded upper excess at $\rho$, and hence at $\tau$. The whole reset segments between these pieces form a walk on the label graph. Delete cycles between repeated labels, each of nonpositive excess at $\tau$. At most $N-1$ segments survive and each has bounded upper excess by the no-clipping estimate and the bounded last-edge reward. This proves $V_n\le n\tau+O(1)$. The critical runs give the lower rate $\rho$. For a fixed actual reset cycle of duration $d$ and gain $Q$, follow it $\lfloor n/d\rfloor$ times and then follow its first $n\bmod d$ edges. The finitely many partial-cycle rewards and the virtual comparison give $V_n\ge nQ/d-O(1)$ for **every** horizon $n$. These upper and lower estimates give $V=\tau$.

In the absence of a positive supremum cycle the algorithm returns $\rho$, also when zero-weight cycles have unattained edge suprema. Otherwise find an actual cycle of rate $L_0>\rho$. Decomposing a reset cycle into simple reset-label cycles of actual segments expresses its rate as a duration-weighted average. Let $C_{\rm seg}\ge0$ bound one segment's excess above $\rho$ by the no-clipping bound plus a nonnegative upper bound on centered exit rewards. Every simple reset cycle of rate at least $L_0$ then has **total** duration at most

$$
\left\lfloor N C_{\rm seg}/(L_0-\rho)\right\rfloor .
$$

Enumerate simple cycles of actual segments within this bound by literal closed dynamic programming and strict exits, retaining the best gain for each duration. At least one simple cycle meets the rate threshold, and the largest enumerated rate equals $V$. All rewards, durations, and rate comparisons used by the finite search are exact, and the result belongs to $K$.

## 3. A primitive fixture with two necessarily unbounded runs

**Proposition 3.1 (An unattained reset supremum with two long critical runs).** There is a primitive four-vertex game satisfying §1 with $V=\rho=0$, in which the reset excess from $(A_0,0)$ to $(B_0,1)$ has supremum $0$. It is unattained. Along every sequence of segments with gains tending to $0$, both internal durations tend to infinity. The seed is reachable from the physical zero scores of the same game.

Take $s=1$, $W=1$, $c=1/2$, $\beta=1-\alpha$, and $a=1/4$. Alice has vertices $A_0,A_1,B_0,B_1$. Inside each of $A$ and $B$, put one edge for every ordered pair $(i,j)$ of its two vertices and each displacement $d\in\{\alpha,\alpha-1\}$. With $L$ denoting a matrix of vertex costs, set

$$
L=\begin{pmatrix}0&-1\\-1&-3\end{pmatrix},\qquad
g_{A_i,A_j}(d)=ad+L_{ij},\qquad
g_{B_i,B_j}(d)=L_{ij}.
$$

Add $A_0\to B_0$ of displacement $-\beta$ and common reward $-a$, and $B_0\to A_0$ of displacement $-2$ and common reward $-1$. For every edge take $f_0=g+\delta/2$, $f_1=g-\delta/2$ and the Bob graph and toll of §1. Alice's graph has loops and is strongly connected. The return edge always strictly resets, and the forward cross edge has a closed no-clipping guard $x\ge\beta$. The generic component order is $A$ before $B$.

Away from phase $0$ there is a single active row per vertex. The internal displacement on the open cells is $\alpha$ below $\beta$ and $\alpha-1$ above $\beta$. At $x=\beta$ both endpoint arrivals are legal. The endpoints $0$ and $1$ at column $0$ are distinct rows. On a generic run the internal product is the max-plus power of $L$, plus the scalar $a(x_{\rm end}-x_{\rm start})$ in $A$ and zero in $B$. The opposite-corner sums of $L$ are $-3$ and $-2$. Its square is

$$
K_0=L^2=\begin{pmatrix}0&-1\\-1&-2\end{pmatrix},\qquad K_0L=K_0
$$

in max-plus arithmetic, with $(K_0)_{ij}=-i-j$. Thus both horizons are $2$, and horizon $1$ fails the rank-one test. Generic optimal internal weights are uniformly bounded because of the matrix powers and the bounded scalar. By (1) both means are zero.

For the indicated ordered pair there must be a no-clipping cross from $A_0$ to $B_0$ and a final upper reset in $B$. A strict cross would arrive at $(B_0,0)$. Write $n$ for the internal $A$ duration and $m$ for the internal $B$ duration, so the segment takes $n+m+2$ edges. Let $x$ be the source phase of the cross and $z$ the source phase of the upper reset. From seed $0$, the cross requires $n>0$ and $x=\{n\alpha\}>\beta$. Indeed the contact $x=\beta$ has column $-1$ and is outside that forward prefix. The cross lands at $x-\beta$, in column $n+1$, and $z=R^m(x-\beta)=\{(n+1+m)\alpha\}>\beta$. The last edge uses $\alpha$. Telescoping in $A$ gives the exact reward

$$
Q=(x-1)/4-(z-\beta)/2+\sum_{\text{internal and final edges}} L_{ij}.\qquad\text{(3)}
$$

The vertex costs are nonpositive, with zero achieved by staying at index $0$ in each component. Every actual reward is strictly negative. For every sufficiently small $\varepsilon>0$, choose $n$ with $x\in(1-\varepsilon,1)$ and then $m$ with $z\in(\beta,\beta+\varepsilon)$ from the actual cross arrival. The density argument permits arbitrary separate lower bounds on $n$ and $m$. These paths give $Q>-3\varepsilon/4$, so the supremum is $0$.

Any sequence with $Q\to0$ has $x\to1^-$ and $z\to\beta^+$. Bounded $n$ along a subsequence leaves a finite set of phases below $1$. Bounded $m$ along a subsequence allows a further subsequence of constant $m$, for which $z=R^m(x-\beta)$ has limit $\{(m+1)\alpha\}$. That limit is interior and cannot equal $\beta$, since then $(m+2)\alpha$ would be an integer. This proves the necessity of both duration limits and a strictly lower supremum under any fixed bound on either duration, with $-\infty$ for an empty family.

The physical scores $(0,0)$ give $x=1/2$. An $A_0$ loop with displacement $\alpha-1$ from this phase strictly resets to $(A_0,0)$. From the same physical start, taking legal $A_0$ rotations instead yields the distinct phases $\{1/2+k\alpha\}$ for all integers $k\ge0$. To compute the game value directly, use the potential $F(A_i,x)=ax$, $F(B_i,x)=0$. For an internal $A$ edge the gain minus the potential increment is $L_{ij}+a u-|u|/2\le0$ with signed overshoot $u=x+\delta-x'$. For an internal $B$ edge it is $L_{ij}-|u|/2\le0$. The cross has gain at most $-a\le-ax$, and the return lands at $A_0,0$ with negative gain. All play gains are therefore uniformly bounded above. The legal $A_0$ rotation gives bounded gain at every horizon, so $V=0$. The largest common-reward cycle mean is $\alpha/4>0$, since every edge weight is at most $\alpha/4$ and the positive-displacement $A_0$ loop attains it.

For the full reset table, use vertex indices $i,j\in\{0,1\}$ and boundary phases $p,q\in\{0,1\}$.

$$
\begin{aligned}
E_{(A_i,p),(A_j,q)}&=a(q-p)+(K_0)_{ij},\\
E_{(B_i,p),(B_j,q)}&=(K_0)_{ij},\\
E_{(A_i,p),(B_j,q)}&=-ap+(K_0)_{i0}+(K_0)_{0j},\\
E_{(B_i,p),(A_0,0)}&=-3/2+(K_0)_{i0}.
\end{aligned}
$$

Every other $B$-to-$A$ entry is $-\infty$.

For an internal segment of at least one edge, the vertex cost is at most $(K_0)_{ij}$ and attains this bound at each length at least two by using index $0$ in between. For $A$ the weights telescope to $a(q-p)$ plus that cost and the last-edge correction $au-|u|/2$. For $B$ the last correction is $-|u|/2$. The forward orbit from either boundary lets the strict exit phase approach $\beta$ from the appropriate side, so these corrections have supremum zero. The displacement sequence and internal vertex choices can be combined independently because every internal ordered pair has both displacements.

A no-clipping cross after an $A$ prefix contributes at most $a(x-p)-a+(K_0)_{i0}$ including the prefix. A final strict reset in $B$ adds at most $(K_0)_{0j}$. For either boundary destination one can take $x\to1^-$ and the $B$ exit phase to $\beta$ from the required strict side by sequential forward returns, realizing the optimal vertex costs on arbitrarily long runs. A final strict cross directly from $A$ requires $x<\beta$ and lands at $(B_0,0)$. Its reward including the prefix is at most $a(\beta-p)-a+(K_0)_{i0}$, strictly below the table entry. The return can only be final and has gain $-2+x/2$. A $B$ prefix ending at $B_0$ approaches $x=1$ from below with cost $(K_0)_{i0}$, giving the stated return supremum. A detour from $A$ through the cross and back can only end at $(A_0,0)$ and costs at least $3/2$ in reward relative to the listed upper bound by the cross estimate and the return penalty. This proves all 52 finite and 12 absent entries. Each finite entry is bounded by $F(\mathrm{target})-F(\mathrm{source})$, so the supremum graph has no positive cycle. Its loop at $(B_0,0)$ has weight zero, yet every actual segment realizing that label pair pays a strictly positive overshoot penalty and has negative gain.

## 4. Exact contact and fixed-duration stress cases

**Proposition 4.1 (An equality-only transfer can supply a reset pair).** Take Alice vertices $A,B$, $s=1$, $U=W=1+\alpha=\sqrt2$, $c=U/2$ and all common rewards zero. At both vertices put internal loops of displacements $\alpha$ and $\alpha-1$. Add $A\to B$ of displacement $\alpha-1$, $B\to A$ of displacement $U$, and an $A$ loop of displacement $-2$. Recover $f_0,f_1$ from $g,\delta$ and use the Bob graph of §1. The Alice graph is primitive. All possible no-clipping displacements, including $U$, belong to $\alpha+\mathbb Z$.

Generically every active row reaches row $0$ internally in one step. From row $0$ take the displacement that returns to row $0$, and from active row $1$ use $\alpha-1$. If target row $1$ is active at a generic phase after the second step, its preceding phase is greater than $1-\alpha$, and the displacement $\alpha$ from row $0$ reaches it. Thus each generic two-step internal product is finite and all-zero. The open cells allow a forward cross from $A$ to $B$. The edge $B\to A$ is no-clipping only at $X=0$. This is the single source column $0$, and it lands by exact contact at $U$ in column $1$. The segment consisting of this edge and the $-2$ loop starts at $(B,0)$, ends at $(A,0)$, takes two edges, and has gain $(\sqrt2-2)/2$. The first edge has zero penalty and the second strictly overshoots below $0$. Omitting this singleton transfer makes the segment family for that ordered pair empty. The only other way to enter $A$ from $B$ strictly overshoots above $U$ and ends the segment at $(A,U)$.

**Proposition 4.2 (A bounded subcritical run fixes its terminal phase).** In §3 decrease the common reward of every internal $B$ edge by $1$, including such an edge when used as a strict reset. The means become $\mu_A=0$ and $\mu_B=-1$, with the same horizons, since each internal $B$ product of length $d$ changes by the scalar $-d$. Thus $\rho=0$. For $(A_0,0)$ to $(B_0,1)$ the optimal reward at the indicated phases is

$$
(x-1)/4-(z-\beta)/2-(m+1),\qquad \beta<x<1,\quad z>\beta,\quad z=R^m(x-\beta).
$$

The $m+1$ shifted moves comprise the internal $B$ prefix and its strict exit. The literal witness $n=2$, $m=1$ has $x=2\alpha$, $z=4\alpha-1$, and $E_0=-5/4-2\alpha>-3$. Its total duration is five. Every candidate has $Q\le-1-m$, so lengths capable of matching the witness have $m\le1$. At $m=0$ the phase $z=x-\beta<\alpha<\beta$ forbids the exit. At $m=1$ there is no wrap and $z=x-\beta+\alpha$. The feasible interval is $2\beta-\alpha<x<1$, on which the objective has slope $-1/4$. The literal $A$ orbit is dense in this interval and approaches its lower endpoint from above. The exact supremum is

$$
-2+(1-3\alpha)/4=-1-3\sqrt2/4.
$$

The lower endpoint would be an exact upper contact, so the strict-reset supremum is unattained. Freeing $z$ independently after the fixed step would admit the incompatible limits $x\to1^-$ and $z\to\beta^+$ and give the false supremum $-2$.

## 5. Scope, sources, and exact reproducibility

The value theorem is for the certified class in §1 with at least two components and a generic intercomponent transfer. Generic acyclicity is a condition on the no-clipping track system, and the underlying Alice graph remains primitive. The literal singleton exceptions are handled by finite dynamic programming. An unrestricted algorithm for Question 6.1 and field membership for all of its primitive games remain open here. In particular, the finite chain enumeration requires the generic acyclic order, and the endpoint formula requires full-support synchronization. The positive search for a certificate can run indefinitely outside the class. No complexity bound in the input size is asserted. The zero-supremum fixture proves the need for multiple unbounded critical durations in this reset calculation. Its game value itself is attained as an asymptotic rate via the internal rotation.

This is an ordinary mathematical manuscript with finite exact computation. It makes no Lean-kernel verification claim. The writing context is the canonical `theory-volume-template` skill. The manuscript draws on `proof.txt`, the subsequent independent audit in `audit.txt`, and the locally rerun `replay.py`.

The literature-attested input is the primitive max–min game of Tom Meyerovitch and Aidan Young, *Rationality and computability of the covering radius for sofic shifts*, arXiv:2603.21449v1. Section 2 supplies the multigraph walk conventions, §4 the offline game and its rate, and Question 6.1 the quadratic-field exact-value problem. [§2](https://arxiv.org/html/2603.21449v1#S2) · [§4 and (6)](https://arxiv.org/html/2603.21449v1#S4.E6) · [Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1)

The results in §§2–4 are repo-derived and proved here. The single-component full-support and reset-excess starting arguments came from the completed Codex `consensus-rnd:sshx` conclusions, especially teleology, parsimony, and worth. A Codex implementation developed the acyclic extension and four-vertex fixture, followed by a separate Codex audit from the same model family that re-derived the argument, produced the two additional stress cases, and repaired the replay's small-input checks. The present manuscript incorporates the audited proof and a local exact rerun. [Completed single-component conclusions](../q61-weighted-strip-sshx-20261201/codex-conclusions.json) · [Proof](proof.txt) · [Audit](audit.txt)

Run `python3 -B replay.py` in the directory with the manuscript. The standard-library script represents coefficients in $\tfrac18\mathbb Z[\sqrt2]$ and compares signs using integers, including strict guards. It checks both synchronization horizons and compares direct exhaustive minimization over complete Bob walks with the two-score and clipping computations on 2,180 Alice words through length four, also checking the virtual comparison from both boundary seeds. At $\beta$ it checks both internal endpoint contacts and the cross contact, and it checks strict seam overshoots. Its literal dynamic program checks all 64 ordered reset pairs through duration 2,048. It witnesses each of the 52 finite entries, checks every observed exit against the analytic table, and sees none of the 12 analytically impossible pairs. The largest exact finite-horizon gap is $4517/4-(1597/2)\sqrt2<1/100$. The program finishes with `All exact assertions passed.` [Exact replay](replay.py)

The restricted-supremum check enumerates literal $A$ lengths when $A$ is bounded and uses forward density for the free $B$ end. When $B$ is bounded, it enumerates $m$ up to the cap and intersects $0<y=x-\beta<\alpha$ with $\beta<y+\{m\alpha\}-k<1$ for $k=0,1$. The latter calculation uses the actual rotation after $m$ edges. It maximizes the resulting decreasing affine reward by the one-sided lower endpoint of each nonempty interval. The replay reports these exact suprema, where $-\infty$ denotes emptiness.

| Cap | $A$ bounded | $B$ bounded |
| --- | --- | --- |
| 0 | $-\infty$ | $-\infty$ |
| 1 | $-\infty$ | $(1-3\alpha)/4$ |
| 4 | $-3/4+\sqrt2/2$ | $7/4-5\sqrt2/4$ |
| 16 | $-17/4+3\sqrt2$ | $6-17\sqrt2/4$ |
| 64 | $-29/2+41\sqrt2/4$ | $41/4-29\sqrt2/4$ |

For the forward-return checks both terminal phase columns are verified exactly, as are the two ending scores at every step, including the reset from the physical start $x=1/2$. The extra physical seed edge is outside the durations and gains in the table.

| Threshold | $n$ | $m$ | Segment duration $n+m+2$ | Exact gain |
| --- | --- | --- | --- | --- |
| 1 | 2 | 1 | 5 | $3/4-2\alpha$ |
| 32 | 41 | 56 | 99 | $111/2-157\sqrt2/4$ |
| 128 | 239 | 266 | 507 | $274-775\sqrt2/4$ |
| 512 | 816 | 744 | 1562 | $816-577\sqrt2$ |
| 2048 | 2378 | 3361 | 5741 | $12875/4-2276\sqrt2$ |

The last gain is strictly between $-3/(4\cdot2048)$ and $0$. The separate audit reports probes for 1,464 signed coboundary identities, the two-step support in Proposition 4.1, and the shifted fixture of Proposition 4.2 through duration 512. The shifted fixture's exact gap at that horizon is $-239/4+(169/4)\sqrt2$. These bounded checks accompany the supremum and all-horizon proofs above. [Audit, §6](audit.txt)

Local SHA-256 digests bind the exact companion files used for this manuscript. Run `shasum -a 256 proof.txt audit.txt replay.py` for comparison.

| File | SHA-256 |
| --- | --- |
| `proof.txt` | `81bc582441b8bf630edc6113946462d0efb8d8e1642baaee0287242eed65e84e` |
| `audit.txt` | `b515fef4171411e6d3d6eaae6fc5161cacbfcaf2fd12078fb483ebd982aa71a5` |
| `replay.py` | `45088eb2b2f203fd8d007f5c7bcc2d00b61aa30f8745e4db2b97b62317667873` |

## 追加锚（本行以下为增补区）
