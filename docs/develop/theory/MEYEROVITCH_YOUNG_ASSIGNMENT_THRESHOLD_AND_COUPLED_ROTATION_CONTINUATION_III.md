# Meyerovitch–Young assignment threshold and coupled rotation, continued III

> This volume follows [Continuation II](MEYEROVITCH_YOUNG_ASSIGNMENT_THRESHOLD_AND_COUPLED_ROTATION_CONTINUATION_II.md). It uses the generic-v1 atomizer and records ordinary mathematical proofs under the original offline game conventions. Published entries are append-only.

## 180. A simple-cycle certificate at an endpoint supporting slope

Assume Alice has a finite primitive directed multigraph, a prescribed start $v_0$ and free terminal vertex. Parallel edges retain their identities. Bob has the complete two-vertex directed graph with both loops and both endpoints free. Every Alice edge has an actual finite payoff matrix over $K=\mathbb Q(\sqrt2)$ in its positive real embedding and has physical duration one. Alice fixes her whole word before Bob chooses his responding walk. For a legal word start the physical row at $A=(0,0)$ and use

$$
A'_j=\min_{i=0,1}(A_i+Q_e(i,j)),\qquad
x=A_0-A_1,\qquad m=(A_0+A_1)/2,\qquad W=m-|x|/2.
\tag{180.1}
$$

This is the original offline score and the convention of Continuation I §97. The new result concerns equality with a specified endpoint supporting cap. [Meyerovitch and Young v1, §4, Equations (6) and (7)](https://arxiv.org/html/2603.21449v1#S4.E6) · [Continuation I, §97](MEYEROVITCH_YOUNG_ASSIGNMENT_THRESHOLD_AND_COUPLED_ROTATION_CONTINUATION_I.md#97-oriented-cycle-drift-finite-physical-search-and-the-critical-width-dichotomy)

First assume each nonconstant projective map preserves orientation. Write its exact normal form from (97.3) as

$$
p_e(x)=\operatorname{clip}_{[l_e,u_e]}(x),\qquad
x'=p_e(x)+d_e,\qquad
m'-m=t_e-\tfrac12|x-p_e(x)|,
\tag{180.2}
$$

where $l_e,u_e,d_e,t_e\in K$ and $l_e\le u_e$. Constant projective maps are included by taking $l_e=u_e$ and the same exact gain formula. Fix

$$
B=1+\max_e\max\{|l_e+d_e|,|u_e+d_e|\}.
\tag{180.3}
$$

Then zero and every projective output belong to $[-B,B]$.

**Theorem 180.1 (Closed equality with an endpoint cap).** Fix $h\in\{-1/2,1/2\}$ and set

$$
\Lambda_h=\max_C\frac{\sum_{e\in C}(t_e-hd_e)}{|C|},
\tag{180.4}
$$

where $C$ ranges over directed simple Alice cycles. There are computable $U(v),c_e\in K$ with $c_e\ge0$ such that

$$
t_e-hd_e=\Lambda_h+U(w)-U(v)-c_e\qquad(e\colon v\to w).
\tag{180.5}
$$

Call an edge critical when $c_e=0$. The literal game value satisfies $V\le\Lambda_h$. Equality is decidable by a finite family of closed linear inequality systems over $K$. If equality holds, a finite legal connector followed by infinite repetition of a single simple directed critical cycle attains $\Lambda_h$ from the actual zero row. If equality fails, a strictly positive rational $\epsilon$ can be computed with $V\le\Lambda_h-\epsilon$.

For $h=1/2$, enumerate the simple directed cycles of critical edges. On each such cycle introduce one real variable $s_v\in[-B,B]$ per cycle vertex and impose, for every cycle edge $e\colon v\to w$,

$$
s_v\ge l_e,\qquad s_w\le s_v+d_e,\qquad s_w\le u_e+d_e.
\tag{180.6}
$$

Equality holds exactly when one system is feasible. For $h=-1/2$, apply the same test to the reflected data $y=-x$, $[\widetilde l_e,\widetilde u_e]=[-u_e,-l_e]$, $\widetilde d_e=-d_e$ and $\widetilde t_e=t_e$. Every comparison is closed, including guard endpoints and equality in the cycle constraints.

Proof. The construction of the potential in §97.5 applies to the tilted edge weights in (180.4). Subtract $\Lambda_h$ and take maximum path weights from a fixed root. Every cycle has nonpositive weight, so a maximizing path can be chosen simple. Appending an edge gives (180.5). Every maximizing cycle has only critical edges, since its total slack is zero. [Continuation I, Theorem 97.5](MEYEROVITCH_YOUNG_ASSIGNMENT_THRESHOLD_AND_COUPLED_ROTATION_CONTINUATION_I.md#97-oriented-cycle-drift-finite-physical-search-and-the-critical-width-dichotomy)

Put $z_e=x+d_e-x'=x-p_e(x)$. Substitution in (180.2) gives the endpoint form of (97.13), valid for these arbitrary individual guards,

$$
m'-m=\Lambda_h+U(w)-U(v)+h(x'-x)-\bigl(c_e+|z_e|/2-hz_e\bigr).
\tag{180.7}
$$

The bracket is nonnegative. The terms $U$, $hx$ and the physical terminal correction $-|x|/2$ are bounded. Summation proves $V\le\Lambda_h$ uniformly over all legal physical words. The convergence argument in §97.5 uses only a uniform bound on row spread, finite matrix entries and primitive Alice connectors. Those bounds hold here with row spread at most $B$, so it gives the same limiting-value and prescribed-start convention.

For $h=1/2$ the exact one-step loss in the bracket is

$$
\ell_e(x)=c_e+\max(0,-z_e)=c_e+\max(0,l_e-x).
\tag{180.8}
$$

Thus a step has zero loss exactly when it is critical and $x\ge l_e$. On that closed domain its update is the monotone continuous function

$$
F_e(x)=\min(x,u_e)+d_e.
\tag{180.9}
$$

Suppose (180.6) is feasible. At a cycle vertex choose a virtual row of mean zero and difference $s_v$. Whenever a subsequent actual difference is at least the corresponding $s_v$, the current edge has zero loss and monotonicity gives $x'=F_e(x)\ge F_e(s_v)\ge s_w$. This induction gives an infinite zero-loss repetition of the cycle from the virtual row. Equation (180.7) makes its physical free-terminal score $n\Lambda_h+O(1)$, including incomplete periods.

This virtual row is used only to prove attainment by the same physical word. Prepend any fixed legal Alice connector from $v_0$ to its starting vertex and let $A^*$ be the actual row after that connector. For every min-plus matrix product $M_w$ and finite rows $A,C$,

$$
\|A M_w-C M_w\|_\infty\le\|A-C\|_\infty.
\tag{180.10}
$$

Indeed coordinatewise bounds $C-r\mathbf1\le A\le C+r\mathbf1$ persist under the column minima and scalar translation. Applying them in both directions proves (180.10). Taking the terminal minimum preserves the same bound. With $A=A^*$ and $C$ the virtual row, the difference is a fixed constant independent of the repeated length. The connector followed by that cycle therefore attains the cap from literal zero. No observation of Bob's response is used.

Conversely suppose an infinite zero-loss path exists with initial difference in $[-B,B]$. For each Alice vertex visited infinitely often let $s_v$ be the limsup of the incoming differences along those visits. Fix such a vertex $w$ and a subsequence of its visits tending to $s_w$. Finitely many incoming edges are available, so one incoming edge $e\colon v\to w$ occurs along a further infinite subsequence. Its predecessor $v$ is also visited infinitely often. Compactness gives a further subsequence of its input differences converging to some $r\le s_v$. Zero loss gives $c_e=0$ and $r\ge l_e$. Continuity then gives $s_w=F_e(r)\le F_e(s_v)$. Thus $s_v\ge l_e$ and $s_w\le F_e(s_v)$, exactly the three constraints in (180.6). Choose one such predecessor edge for each infinitely visited vertex. Iterating predecessors in this finite set yields a simple directed cycle, and its inherited $s_v$ satisfy its system. This proves the required reduction from an arbitrary persistent tight path to one simple cycle.

Feasibility is an exact finite computation. Add a reference variable $s_*=0$. The bounds and (180.6) are difference constraints with constants in $K$. The finite negative-cycle test decides consistency, and shortest-path labels give a solution in $K$ whenever one exists. Thus feasibility over the reals and over $K$ agree for these systems.

It remains to prove a strict and computable alternative when every system fails. Then no infinite zero-loss path exists from any vertex and any difference in $[-B,B]$. There must be a common finite length $N$ for which no length-$N$ zero-loss path exists from that compact set. Otherwise, choose zero-loss words of arbitrarily large length. Finite branching permits a subsequence with every fixed finite edge prefix constant, and compactness permits convergence of their initial differences. The update maps and the zero-loss conditions are closed, so the limiting prefixes form an infinite zero-loss path, a contradiction.

For this $N$, minimize the total loss over all legal length-$N$ words and all initial differences in $[-B,B]$. Each word gives a continuous piecewise-affine function on a compact interval. Its minimum is positive, and the minimum $\delta_N$ over the finite word family is also positive. Exact subdivision at all pulled-back clipping cuts computes these minima in $K$. Enumerating $N$ until $\delta_N>0$ terminates. Every consecutive length-$N$ block of every physical path loses at least $\delta_N$, and the remaining losses are nonnegative. Summing (180.7) yields

$$
V\le\Lambda_h-\delta_N/N.
\tag{180.11}
$$

Choose any rational $0<\epsilon<\delta_N/N$ by exact order comparisons in $K$. This proves the effective strict gap. Finally reflection preserves the literal mean and terminal minimum and takes $h=-1/2$ to the proved case. $\square$

**Corollary 180.2 (A minimizing endpoint in the common-radius family).** In the orientation-preserving common-output-radius family (97.8), if $h=1/2$ or $h=-1/2$ minimizes the dual expression (97.11), then $V_R=\Lambda$ for all sufficiently large $R\in K$.

Proof. Consider $h=1/2$. The dual objective is a finite maximum of affine cycle lines whose slopes are $-\sum_Cd_e/|C|$. At a minimizing right endpoint its left derivative, the least slope of its active lines, is nonpositive. Hence an active simple cycle has total displacement nonnegative. All its edges are critical. Repeat this cycle with only the upper clip, so $x'=\min(R,x+d_e)$. Let $H$ be the sum of the absolute displacements in one period. Every prefix or suffix displacement sum of this repeated word is at least $-H$, since a complete period has nonnegative displacement. Unrolling the recurrence from $x_0=0$ expresses $x_n$ as the minimum of the full prefix sum and the terms $R$ plus all proper suffix sums. Consequently $x_n\ge\min(-H,R-H)$. If $R>H+\max_e|d_e|$, every tentative $x_n+d_e$ is strictly above $-R$, so the omitted lower clip never acts. All steps have zero endpoint loss. The simple-cycle criterion applies and transfer along a fixed connector gives the actual prescribed-start rate. The left endpoint follows by reflection. This supplies the endpoint branch without applying the positive interior loss coefficient from §97.5 at its zero boundary. [Continuation I, Equations (97.8), (97.11) and Theorems 97.5–97.6](MEYEROVITCH_YOUNG_ASSIGNMENT_THRESHOLD_AND_COUPLED_ROTATION_CONTINUATION_I.md#97-oriented-cycle-drift-finite-physical-search-and-the-critical-width-dichotomy)

**Proposition 180.3 (The orientation lift retains the endpoint test).** Theorem 180.1 extends to arbitrary two-state physical matrices by applying its test on the orientation lift reachable from $(v_0,1)$. The certificate is a simple cycle in that lift. Its projection, preceded by a physical connector, is an eventually periodic legal word in the original Alice graph.

Proof. Write each edge's exact form as $x'=s_ep_e(x)+k_e$ with $s_e\in\{1,-1\}$, guard $[l_e,u_e]$ and gain $t_e-|x-p_e(x)|/2$. For a constant map take $s_e=1$ and its single-point guard. At a lifted vertex $(v,o)$ put $y=ox$ and after edge $e$ put $o'=os_e$. Then

$$
y'=\operatorname{clip}_{I_{e,o}}(y)+o'k_e,\qquad
I_{e,1}=[l_e,u_e],\quad I_{e,-1}=[-u_e,-l_e],\qquad
m'-m=t_e-\tfrac12\operatorname{dist}(y,I_{e,o}).
\tag{180.12}
$$

These are exactly the monotone maps used above, with lifted displacement $o'k_e$. Use the cap, potential and critical edges of this reachable lift. It is strongly connected. To see this, take a lifted path from $(v_0,1)$ to a reached vertex $(v,o)$ and any physical return path to $v_0$. If the concatenated closed walk preserves orientation, the return already ends at $(v_0,1)$. If it reverses orientation, the return ends at $(v_0,-1)$ and a second traversal of that same closed walk returns to $(v_0,1)$. Thus every reached lifted vertex has a return path. This argument also covers the chosen signs of constant maps.

The proof of Theorem 180.1 only needs strong connectivity for the potential and the connector transfer. Its upper bound and compactness argument apply directly to every lifted physical word from $(v_0,1)$. Although the lift itself need not be primitive, the physical base graph is primitive and has the limiting-value convention already established above. A feasible virtual lifted cycle transfers to its actual connector row by (180.10), and projects to the original physical experiment. Hence the same finite criterion and computable strict gap hold for each of its two endpoint caps. [Continuation I, orientation convention (97.2) and normal form (97.3)](MEYEROVITCH_YOUNG_ASSIGNMENT_THRESHOLD_AND_COUPLED_ROTATION_CONTINUATION_I.md#97-oriented-cycle-drift-finite-physical-search-and-the-critical-width-dichotomy)

Two rational physical examples separate equality from a strict gap. A single Alice loop with guard $[-1,1]$, displacement $d=1$ and uncut reward $t=0$ has $\Lambda_{1/2}=-1/2$. The literal zero orbit has $x_1=1$, $x_n=2$ for $n\ge2$, and score $W_n=-n/2$. From the third step onward it clips strictly on the upper side at every step. The cap is attained because that upper clipping has zero endpoint loss.

For a strict gap take vertices $P,Q$, switches $P\to Q$ and $Q\to P$ with guards $[1,2]$ and $[-2,-1]$ and with $d=t=0$. Add a loop at $P$ with guard $[-2,2]$, $d=0$ and $t=-3$. Alice is primitive. The two endpoint caps are zero and the switches are critical. At $h=1/2$ the inequalities force $s_P=s_Q$, $s_P\ge1$ and $s_P\le-1$, so there is no certificate. Reflection gives the same contradiction at the other endpoint. Starting from zero at either vertex, the first switch sets $x$ to $1$ or $-1$, and subsequent switches alternate these differences and lose exactly one in mean. The added loop fixes every reachable difference and loses three. More explicitly, a word with $k\ge1$ switches and $j$ loops has free-terminal score $-k-3j$, while a word of only loops has score $-3j$. Thus the optimal score at every positive horizon is exactly $-n$, and $V=-1$.

All these parameters are realized by the finite matrices

$$
Q(l,u,d,t)=
\begin{pmatrix}
t+d/2&t-d/2-l\\
t+d/2+u&t-d/2
\end{pmatrix}.
\tag{180.13}
$$

Direct column minima recover (180.2), including $l=u$. The examples therefore use complete physical Bob moves with the stated endpoints, rather than a separate guarded-control game.

The source normal form, oriented bookkeeping, potential identity and interior dual analysis are in Continuation I §97. The present deduction adds the closed simple-cycle certificate, its persistence proof and the effective strict alternative at the two endpoint slopes. It treats finitely many arbitrary physical two-state matrices and retains all guard contacts. Equality with an endpoint cap does not compute every value strictly below that cap. General field membership remains open. The fixed-alphabet no-exact-algorithm result is given in the assignment threshold volume, Theorem 22.1. The proof and exact finite checks are ordinary mathematical evidence, with no Lean verification asserted. [Continuation I, §97](MEYEROVITCH_YOUNG_ASSIGNMENT_THRESHOLD_AND_COUPLED_ROTATION_CONTINUATION_I.md#97-oriented-cycle-drift-finite-physical-search-and-the-critical-width-dichotomy) · [Meyerovitch and Young v1, Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1)

## 追加锚（本行以下为增补区）

## 181. A closed interior-cap threshold and the obstruction to endpoint persistence

The endpoint restriction in Theorem 180.1 and Proposition 180.3 is essential to their simple-cycle necessity and periodic-attainment conclusions. We give an explicit primitive physical game whose orientation lift is connected, whose cycle cap has a unique interior minimizing slope, and whose literal value attains that cap at a closed width threshold. At the threshold no eventually periodic physical word attains the value. The period deficit is quantitative, and below the threshold a finite exact strict-loss search terminates. In particular an exact rational certificate gives a gap of at least $1/660$ at width $2$.

The underlying irrational-rotation and complementary-translation width mechanisms are inherited: see the assignment-threshold volume §§19.2, 20 and 27, and Continuation I §§39–40, 97 and 98.3. The contribution here is their explicit all-reflection, common-reward physical realization, its interior-cap calculation, the quantitative period bound, the exact finite width-$2$ certificate, and the identification of the precise step of §180 that fails in the interior. The general questions Q6.1 and Q6.2 remain open in the senses specified below.

### 181.1. The actual physical game

Work in $K=\mathbb Q(\sqrt2)$ with its positive real embedding. Put

$$
q=\sqrt2,\qquad p=1,\qquad L=p+q,\qquad M=4,
\qquad W\in K,\quad W>q,\quad \lambda\in K.
\tag{181.1}
$$

Alice has one prescribed vertex $v$ and three distinct loops $a,b,c$. Each edge has physical duration one; their identities are retained. Bob has states $0,1$, both loops and both directed cross edges, with both endpoints free. Thus both physical adjacency matrices are positive already at power one, so both graphs are primitive. Alice's terminal vertex is free. Every finite word in $\{a,b,c\}$ is legal, and Alice chooses that whole word before Bob chooses his whole responding walk.

Rows are indexed by Bob's current state and columns by his next state. For a word $w=s_0\cdots s_{n-1}$ use the literal initial row and terminal score

$$
A^\varnothing=(0,0),\qquad
A'_j=\min_{i=0,1}(A_i+Q_s(i,j)),\qquad
x=A_0-A_1,\quad m=(A_0+A_1)/2,\qquad
F(w)=\min_j A^w_j=m_w-|x_w|/2.
\tag{181.2}
$$

In particular $F(w)$ is the minimum of $\sum_{j=0}^{n-1}Q_{s_j}(i_j,i_{j+1})$ over all $2^{n+1}$ legal Bob state sequences. This follows by induction, splitting an actual Bob path at its last edge. There is no replacement of Bob's path minimum by an assigned shadow, nor any change to the offline order of optimization. These are the conventions of Meyerovitch–Young, §4, Equations (6)–(7), and (180.1).

For $l\le u$ define the finite physical matrix

$$
R(l,u,k,t)=
\begin{pmatrix}
t+k/2-l&t-k/2\\
t+k/2&t-k/2+u
\end{pmatrix}.
\tag{181.3}
$$

Direct column minima, including equality at either endpoint, give

$$
x'=-\operatorname{clip}_{[l,u]}(x)+k,
\qquad m'-m=t-\tfrac12\operatorname{dist}(x,[l,u]).
\tag{181.4}
$$

Choose $t=\lambda$ for every letter and use

$$
\begin{array}{c|c|c}
s&I_s&k_s\\ \hline
a&[0,W]&-M\\
b&[-M-q,-M]&p-M\\
c&[-M-W,-M-q]&-q-M
\end{array}
\tag{181.5}
$$

Thus the actual payoff matrices are

$$
Q_a=\begin{pmatrix}
\lambda-2&\lambda+2\\
\lambda-2&\lambda+2+W
\end{pmatrix},\qquad
Q_b=\begin{pmatrix}
\lambda+5/2+q&\lambda+3/2\\
\lambda-3/2&\lambda-5/2
\end{pmatrix},
$$
$$
Q_c=\begin{pmatrix}
\lambda+2-q/2+W&\lambda+2+q/2\\
\lambda-2-q/2&\lambda-2-q/2
\end{pmatrix}.
\tag{181.6}
$$

All entries belong to $K$. All three guards have positive length, so all three projective maps are nonconstant and have an uncut reflection branch. The guards describe where the actual matrix incurs no clipping loss; they impose no extra legality restriction. Outside a guard the same physical matrix still acts according to (181.4).

Every projective output lies in

$$
[-M-W,-M]\ \cup\ [0,C_W],\qquad
C_W=\max(L,W-q).
\tag{181.7}
$$

Hence $X_W=[-M-W,C_W]$ is a compact invariant interval containing zero. If $r_j=\operatorname{dist}(x_j,I_{s_j})$, the exact physical identity is

$$
F(w)=n\lambda-\frac12\sum_{j=0}^{n-1}r_j-\frac{|x_n|}{2}
\le n\lambda.
\tag{181.8}
$$

Write $H_n=\max_{|w|=n}F(w)$. For any words $u,v$, monotonicity and scalar homogeneity of the min-plus update, together with $A^u\ge F(u)\mathbf1$, give $F(uv)\ge F(u)+F(v)$. All concatenations are legal, so $H_{n+m}\ge H_n+H_m$. Finite entries bound $|H_n|$ linearly. The superadditive lemma therefore gives the literal limiting value

$$
V_W=\lim_{n\to\infty}H_n/n=\sup_{n\ge1}H_n/n.
\tag{181.9}
$$

There is no free-start substitution in this assertion.

**Theorem 181.1 (Closed interior threshold).** For the physical game (181.6):

1. The orientation-lift cycle cap is $\Lambda_h=\lambda+(L/2)|h|$ for $-1/2\le h\le1/2$. Its unique minimizing slope is $h=0$, and every lifted edge is critical there.
2. For $W>q$, one has $V_W=\lambda$ if and only if $W\ge L$. Equality includes $W=L$ and is attained in rate by an actual predetermined infinite word from the zero row, with dense visits to two disjoint physical projective bands.
3. For $q<W<L$, an exact search over finite words and compact initial differences terminates with a positive rational $\epsilon$ such that $V_W\le\lambda-\epsilon$. At $W=2$ one has the explicit stronger bound $V_2\le\lambda-1/660$.
4. At $W=L$, every eventually $P$-periodic legal physical word, for any nonempty period of length $P$, has rate at most $\lambda-1/(\sqrt2 P^2)$. No simple cycle of the critical orientation lift admits persistent zero-loss execution.

We prove the assertions in turn.

### 181.2. The interior cap and equality at the closed threshold

Use the orientation convention (180.12). At $(v,o)$ put $y=ox$. A letter sends $o$ to $-o$, has lifted displacement $d=-ok_s$, and has guard $oI_s$ (as a reflected interval when $o=-1$). Both sheets are reachable, and the two-vertex lift is strongly connected. Its period two is immaterial: primitivity is required of the physical graphs, which have it.

Every simple directed lifted cycle has two edges. Starting at $o=1$ with letters $e,f$, its total displacement is $k_f-k_e$ and its uncut mean reward is $\lambda$. Since

$$
\max_s k_s-\min_s k_s=(p-M)-(-q-M)=L,
$$

the exact cap is

$$
\Lambda_h=\max_{e,f}\left(\lambda-\frac h2(k_f-k_e)\right)
=\lambda+\frac L2|h|.
\tag{181.10}
$$

This proves uniqueness of the interior minimizer and gives $\Lambda_{\pm1/2}=\lambda+L/4>\lambda$. At $h=0$, take $U=0$ and $c_e=0$ in the potential identity: every lifted edge is critical, and its loss is exactly $r_j/2$. More generally, on a sheet-invariant reachable cover, sheet reversal negates cycle displacement and preserves reward and length, so its cycle cap is even and convex. Formula (181.10) supplies the additional strictness needed here for uniqueness. This observation is not a claim about a disconnected one-sheet cover.

Suppose now that $W\ge L$. Let $x_k$ denote the physical difference at time $2k$, starting with $x_0=0$. Choose the pair $ab$ if $x_k<q$ and the pair $ac$ if $x_k\ge q$. For $x_k\in[0,L)$, the first letter is uncut and sends it to $-M-x_k$. The second letter is also uncut and gives

$$
x_{k+1}=\begin{cases}x_k+p,&x_k<q,\\x_k-q,&x_k\ge q,\end{cases}
\qquad x_k=kp\pmod L\quad\hbox{in }[0,L).
\tag{181.11}
$$

Both physical guards contain their switching contact. The stated choice of $c$ there merely selects the half-open circle representative; it does not replace a physical closed guard by an open one.

Since $p/L=q-1$ is irrational, this circle rotation has a dense orbit and distinct return phases. For completeness, pigeonhole approximation gives arbitrarily small nonzero elements of the subgroup generated by $p$ modulo $L$; their multiples give arbitrarily fine nets. The subgroup is dense, and positive iterates approximate negative iterates, giving density of the forward orbit. Thus the even physical differences are dense in $[0,L]$, and the odd ones, $-M-x_k$, are dense in $[-M-L,-M]$.

Every mean increment is $\lambda$, so the actual free-terminal scores, including incomplete pairs, are

$$
F(w_{2k})=2k\lambda-x_k/2,\qquad
F(w_{2k+1})=(2k+1)\lambda-(M+x_k)/2.
\tag{181.12}
$$

The corrections are bounded. Equations (181.8)–(181.9) therefore prove $V_W=\lambda$. Alice computes this whole infinite word from the known matrices and the mathematical prefix row. It uses no observation of Bob's responding state or path.

These reflections cannot be eliminated by fixing Bob's labels at each Alice vertex: there is only one vertex, and conjugation by a fixed sign leaves each loop orientation reversing. The parity lift is available, but does not remove the guarded-state difficulty below.

### 181.3. Strictness below the width and an exact terminating search

Assume $q<W<L$. A zero-loss step has its input in the closed guard $I_s$. The disjoint positive and negative input bands force every infinite zero-loss path to alternate $a$ with $b$ or $c$. After discarding at most one initial letter, successive two-step returns are $ab$ or $ac$. Their nonnegative input differences lie in $[0,W]$, and their increments are respectively $p$ and $-q$, both equal to $p$ modulo $L$. The resulting irrational circle orbit would remain in the proper closed arc $[0,W]$, contrary to density. This excludes infinite zero-loss paths from every real initial difference, not just from the zero row.

There is consequently a finite $N$ with no length-$N$ zero-loss path from $X_W$. Indeed, otherwise finite branching gives a subsequence with each fixed edge prefix constant, and compactness gives a convergent subsequence of initial differences. The physical maps are continuous and the guards closed, so every fixed limiting prefix is tight. This would produce an infinite zero-loss path.

For each $N$ define

$$
\delta_N=\min_{w\in\{a,b,c\}^N}\
\min_{x_0\in X_W}\sum_{j=0}^{N-1}
\operatorname{dist}(x_j,I_{s_j}),
\qquad x_{j+1}=-\operatorname{clip}_{I_{s_j}}(x_j)+k_{s_j}.
\tag{181.13}
$$

For the $N$ just obtained this is positive: each summand is nonnegative, each word's total is continuous on a compact interval, and there are only finitely many words. It is also exactly computable in $K$. Propagate each word as a piecewise-affine function of $x_0$, subdividing whenever a current affine branch meets either endpoint of the next guard. All nonconstant pulled-back cuts, all interval endpoints, and all values of the accumulated loss belong to $K$. On each final closed piece the loss is affine, so its minimum occurs at an endpoint. Constant branches cause no additional cut. Finite endpoint evaluation therefore computes (181.13), with all contacts retained.

Enumerate $N=1,2,\ldots$ and stop when exact ordered-field comparison gives $\delta_N>0$. The argument above proves termination for every $q<W<L$. Since every physical block begins in $X_W$, block summation of (181.8) gives

$$
V_W\le\lambda-\frac{\delta_N}{2N}<\lambda.
\tag{181.14}
$$

An exact comparison search supplies any rational $0<\epsilon<\delta_N/(2N)$. Thus the threshold is closed and exact:

$$
V_W=\lambda\quad\Longleftrightarrow\quad W\ge1+\sqrt2,
\qquad W>\sqrt2.
\tag{181.15}
$$

This decides equality versus strictness at the specified cap throughout this family. It does not compute the exact value at every subthreshold width or decide arbitrary comparisons with that value.

### 181.4. A self-contained exact certificate at $W=2$

Set $\eta=1/10$. Enlarge each input guard by $[-\eta,\eta]$, and on it consider the uncut affine reflection $y'=-y+k_s$. This is an auxiliary test; the physical matrices and their losses remain unchanged. Let $J_n$ be the set of real initial states admitting $n$ consecutive enlarged-affine steps. Then, with all intervals closed,

$$
J_1=\bigcup_s(I_s+[-\eta,\eta]),\qquad
J_{n+1}=\bigcup_s\left((I_s+[-\eta,\eta])\cap(k_s-J_n)\right).
\tag{181.16}
$$

This recursion is exact, by conditioning on the first letter. Interval reflection, intersection and union suffice. Its last nonempty set and its next set are

$$
J_{32}=\left[-\frac{21}{10}+2q,-\frac{49}{10}+4q\right],
\qquad J_{33}=\varnothing.
\tag{181.17}
$$

Here is a compact self-contained replay of the whole certificate. A pair $(a,b)$ represents $(a+b\sqrt2)/10$; all stored coefficients are integers. The comparison uses only integer signs and squares. In its opposite-sign case, $a^2-2b^2$ is nonzero unless $a=b=0$, already handled. No floating-point approximation or external algebra package is used.

```python
from functools import cmp_to_key

def sub(x, y):
    return (x[0]-y[0], x[1]-y[1])

def sign(x):
    a, b = x
    if not a:
        return (b > 0)-(b < 0)
    if not b or a*b > 0:
        return (a > 0)-(a < 0)
    d = a*a-2*b*b
    return ((a > 0)-(a < 0))*((d > 0)-(d < 0))

def cmp(x, y):
    return sign(sub(x, y))

key = cmp_to_key(cmp)

def merge(intervals):
    out = []
    for l, u in sorted(intervals, key=lambda z: key(z[0])):
        if cmp(l, u) > 0:
            continue
        if out and cmp(l, out[-1][1]) <= 0:
            out[-1] = (out[-1][0], max(out[-1][1], u, key=key))
        else:
            out.append((l, u))
    return out

# Enlarged lower endpoint, enlarged upper endpoint, reflection offset k_s.
G = [((-1, 0), (21, 0), (-40, 0)),
     ((-41, -10), (-39, 0), (-30, 0)),
     ((-61, 0), (-39, -10), (-40, -10))]
J = merge((l, u) for l, u, k in G)
counts = [len(J)]
for n in range(2, 34):
    J = merge((max(l, sub(k, b), key=key),
               min(u, sub(k, a), key=key))
              for l, u, k in G for a, b in J)
    counts.append(len(J))
    if n == 32:
        assert J == [((-21, 20), (-49, 40))]
assert J == []
assert counts == list(range(2, 11))+[10]*14+list(range(9, -1, -1))
print("J_33 empty; certified gap = 1/660")
```

For example, the last emptiness check can also be inspected directly. The smallest point of $k_b-J_{32}$ is $19/10-4q>-39/10$, the upper endpoint of the enlarged $b$ guard. The largest point of $k_c-J_{32}$ is $-19/10-3q<-61/10$, the lower endpoint of the enlarged $c$ guard. For $a$, the largest point of $k_a-J_{32}$ is $-19/10-2q<-1/10$, below its enlarged guard. These comparisons follow from $7/5<q<29/20$, verified by squaring. All three intersections are therefore empty. The replay verifies all earlier sets as well, rather than assuming (181.17).

To transfer this auxiliary certificate to a physical loss, take any physical $T$-step trajectory $x_j$, put $S=\sum_{j<T}r_j$, and run its uncut affine reflections from $y_0=x_0$. Since each uncut branch is an isometry, (181.4) gives inductively

$$
|y_j-x_j|\le\sum_{i<j}r_i,\qquad
\operatorname{dist}(y_j,I_{s_j})\le\sum_{i\le j}r_i\le S.
\tag{181.18}
$$

If $T=33$ and $S\le\eta$, this would be an enlarged-affine trajectory, contradicting $J_{33}=\varnothing$. Thus every physical block of length $33$, from every real initial row, has $S>1/10$. Equation (181.8) and block summation prove

$$
\boxed{\displaystyle V_2\le\lambda-\frac{1}{660}.}
\tag{181.19}
$$

In particular this improves the elementary $34$-step bound $\lambda-1/680$ recorded in the independent proof. The sharper statement rests on the fully specified finite interval certificate above.

### 181.5. A quantitative gap for every eventual period

Fix $W=L$ and a nonempty physical period $w$ of length $P$. Each letter maps the compact interval $X=[-M-L,L]$ into itself, continuously. The period map therefore has a fixed difference $x_*$. Starting the virtual row $C=(x_*/2,-x_*/2)$, one period returns it to $C+G\mathbf1$, where $G$ is its total mean gain. Repetition has rate $G/P$.

For every min-plus word map $T_u$ and finite rows $A,C$,

$$
\|T_u(A)-T_u(C)\|_\infty\le\|A-C\|_\infty.
\tag{181.20}
$$

Indeed the coordinatewise bounds $C-D\mathbf1\le A\le C+D\mathbf1$ are preserved by column minima and common scalar translation. Taking terminal minima preserves the bound as well. Consequently the periodic suffix has rate $G/P$ from every finite incoming physical row, including the row after any finite zero-start prefix. Bounded incomplete-period corrections do not change that rate. The virtual fixed row is not asserted to be physically reached.

In this normalized periodic trajectory, an $a$ output lies in $P_-=[-M-L,-M]$ and a $b$ or $c$ output in $P_+=[0,L]$. Consider cyclic adjacency of the two letter classes $\{a\}$ and $\{b,c\}$. If the classes fail to alternate, the second edge of some same-class adjacency has input at distance at least $M$ from its guard. This includes adjacency across the period boundary. The period thus loses at least $M/2$ in mean, and

$$
\frac GP\le\lambda-\frac{M}{2P}
\le\lambda-\frac{1}{qP^2}.
\tag{181.21}
$$

Otherwise $P=2K$, and a cyclic shift of the period is $ad_1\cdots ad_K$ with $d_i\in\{b,c\}$. Every $a$ input lies in $[0,L]$, so those edges are uncut. If $r$ of the $d_i$ are $b$ and $s$ are $c$, then $r+s=K$ and the sum of the uncut two-step displacements is

$$
D=rp-sq=r-sq\ne0.
$$

Closure of the actual projective period requires its signed clipping corrections to cancel $D$. Their total absolute size, the total guard-distance in that period, is at least $|D|$. Since $r^2-2s^2$ is a nonzero integer,

$$
|D|=\frac{|r^2-2s^2|}{r+sq}\ge\frac1{qK}.
\tag{181.22}
$$

Summing (181.4) around the period, whose terminal difference returns to its initial value, now gives

$$
\frac GP\le\lambda-\frac{|D|}{2P}
\le\lambda-\frac1{qP^2}.
\tag{181.23}
$$

Both cases prove, for every eventually $P$-periodic actual legal word from the literal zero start,

$$
\boxed{\displaystyle
\operatorname{rate}(w)\le\lambda-\frac{1}{\sqrt2 P^2}<\lambda.}
\tag{181.24}
$$

This is not a period-independent gap and is not asserted to have the optimal constant.

### 181.6. The exact obstruction to the inherited endpoint certificate

At $W=L$ and $h=0$ all lifted edges are critical. There are nine simple directed cycles up to cyclic choice of starting vertex, represented by a first letter $e$ on $+\to-$ and a second $f$ on $-\to+$. None can be repeated with zero loss. If $e\ne f$, its uncut displacement $k_f-k_e$ is nonzero; repetition would drift outside the bounded guards. If $e=f$, two consecutive tight inputs must lie in $I_e$ and be reflections of one another about $k_e/2$. Convexity of $I_e$ would force $k_e/2\in I_e$, but

$$
\frac{k_a}{2}=-2\notin[0,L],\qquad
\frac{k_b}{2}=-\frac32\notin[-4-q,-4],\qquad
\frac{k_c}{2}=-2-\frac q2\notin[-4-L,-4-q].
\tag{181.25}
$$

Thus literal equality with this interior cap has neither the persistent simple-cycle witness nor the eventually periodic optimizer of §180's endpoint conclusion. This is an obstruction to that proposed interior extension, not a counterexample to Theorem 180.1 or Proposition 180.3. Their actual endpoint caps here are larger, as (181.10) shows.

The failure of the endpoint proof can be located precisely. On the zero-loss word (181.11), the lifted differences have limsups

$$
s_+=L,\qquad s_-=M+L.
\tag{181.26}
$$

To obtain an output on the $+$ sheet approaching $L$, the incoming edge must be $b$. Its predecessor differences on the $-$ sheet approach $M+q$, within that edge's lifted guard $[M,M+q]$. Replacing this subsequential predecessor limit by the global predecessor limsup $s_-=M+L$ violates its upper guard by $L-q=p=1$. At $h=0$ this creates loss $p/2=1/2$. The alternative edge $c$ maps $s_-$ to $L-q=p<L$ and cannot support $s_+$; an incoming $a$ also cannot do so tightly.

At $h=1/2$, by contrast, (180.8) charges only the lower clipping. Upper clipping is loss-free, and the monotone map (180.9) permits replacement of the predecessor limit $r$ by the larger $s_v$. That is the step that yields (180.6) and the simple-cycle witness in §180. At an interior slope both clipping directions have strictly positive loss coefficient, so the closed upper guard must be retained. The replacement just exhibited is invalid. No choice of a smaller numerical tolerance repairs it.

There is a related finite-state obstruction for this example. Let $\mathcal T$ be the language of finite words admitting zero-loss execution from some real initial difference. It is factorial and contains arbitrarily long words by (181.11). If it were regular, the pumping lemma would give a nonempty word $z$ such that $z^k\in\mathcal T$ for every $k$: pump within a sufficiently long accepted word and use factoriality. The feasible initial states for $z^k$ are nonempty nested closed subsets of the compact input guard of its first letter. Their intersection gives an infinite tight repetition of $z$. Its virtual rate is $\lambda$, and (181.20) transfers that rate to the physical zero row, contradicting (181.24). Thus $\mathcal T$ is nonregular. This excludes a finite graph presentation of all tight words, even after adding finitely many discrete modes. It excludes neither finite inequality proofs of a scalar value—(181.8) and (181.12) already provide one—nor other kinds of exact algorithms. In particular $\mathcal T$ is not the paired non-improvable shift of Q6.2.

### 181.7. What survives: the exact interior viability reduction

The compactness and strict-loss part of §180 survives with a two-sided guard. We state the exact hypotheses to distinguish this reduction from a finite equality algorithm.

**Proposition 181.2 (Interior equality and terminating strict-gap search).** Retain the physical hypotheses of §180: a finite primitive Alice directed multigraph with prescribed start and free terminal vertex; complete two-state Bob with both endpoints free; finite physical matrices over the effectively ordered field $K$; unit physical edge durations; and the literal zero row and offline whole-word order. Use the reachable orientation lift and normal form (180.12). Supply a compact invariant bound $|y|\le B$ containing zero, with $B\in K$, and exact data

$$
h,\Lambda,U(v),c_e\in K,\qquad |h|<1/2,\qquad c_e\ge0,
\qquad
t_e-hd_e=\Lambda+U(w)-U(v)-c_e.
\tag{181.27}
$$

Here $v,w$ are lifted vertices. Then $V\le\Lambda$, and the following are equivalent:

1. The literal limiting value is $\Lambda$.
2. From some reachable lifted vertex and some virtual difference in $[-B,B]$, there is an infinite critical lifted path with every input in its two-sided closed uncut guard.
3. There are such tight finite paths of arbitrarily large length.

If these statements fail, a finite exact search terminates with a positive rational $\epsilon$ such that $V\le\Lambda-\epsilon$.

Proof. Set $z=y-\operatorname{clip}_{I_e}(y)$. The inherited physical identity is

$$
m'-m=\Lambda+U(w)-U(v)+h(y'-y)-\ell_e(y),
\qquad
\ell_e(y)=c_e+\frac{|z|}{2}-hz.
\tag{181.28}
$$

Both coefficients $1/2-h$ and $1/2+h$ are strictly positive. Thus $\ell_e\ge0$, with equality exactly when $c_e=0$ and $y\in I_e$. The telescoping potential, $hy$, and physical terminal correction $-|y|/2$ are bounded. Summation proves the cap. The primitive physical-graph limiting convention is the one used in §180.

An infinite tight virtual path has projected physical scores $n\Lambda+O(1)$. Choose a fixed legal connector from the prescribed physical start to its base vertex, with the corresponding reachable lift orientation. Compare the actual row after that connector with the virtual row along the same projected suffix. Equation (181.20) bounds their terminal-score difference independently of suffix length. This gives actual zero-start words attaining $\Lambda$ in rate. It does not assert that the actual post-connector row remains tight. This proves $2\Rightarrow1$; clearly $2\Rightarrow3$.

Finite branching, compactness and closed guards give $3\Rightarrow2$ as in §181.3. If statement 3 fails, some $N$ admits no tight length-$N$ path. Minimize $\sum_{j<N}\ell_{e_j}(y_j)$ over all legal lifted words of that length, all their reachable initial vertices and all initial $y\in[-B,B]$. Continuity, compactness and finiteness give a positive minimum $\delta_N$. The piecewise-affine subdivision used in (181.13) computes it exactly in $K$, since the supplied $h,\Lambda,U,c_e$ and every physical normal-form parameter are field-valued. Enumerating $N$ until $\delta_N>0$ therefore terminates on this strict branch. Block summation of (181.28) yields

$$
V\le\Lambda-\delta_N/N.
\tag{181.29}
$$

Exact field comparisons produce a positive rational smaller than $\delta_N/N$. This also proves $1\Rightarrow3$ by contraposition. $\square$

For $K=\mathbb Q(\sqrt2)$ the required exact sign operation reduces to rational signs and comparison of rational squares, as in §181.4. The proposition does not take unspecified real-valued dual data as effective input. Nor does it assert that the search halts on equality: the unresolved equality problem is retained as infinite two-sided guarded-isometry viability. Theorem 181.1 shows why a simple-cycle replacement loses that difficulty. In particular, a finite-word test allowing arbitrary initial rows, such as the one inherited from Continuation II §176.2, must be connected to the physical zero start by compactness and wordwise transfer; those initial rows are not automatically the actual zero trajectory.

### 181.8. Attribution, scope and exact evidence

The offline whole-word max/min order and min-plus products are those of [Meyerovitch–Young v1, §4](https://arxiv.org/html/2603.21449v1#S4.E6). The prior reflected irrational dynamics, signed interval exchanges and complementary-translation width phenomenon are in the [assignment-threshold volume, §§19.2, 20 and 27](MEYEROVITCH_YOUNG_ASSIGNMENT_THRESHOLD_AND_COUPLED_ROTATION.md). Affine upper certificates, irrational execution, periodic exclusion, finite physical search under additional hypotheses, interior supporting slopes and strict-gap arguments precede this addition in [Continuation I, §§39–40, 97 and 98.3](MEYEROVITCH_YOUNG_ASSIGNMENT_THRESHOLD_AND_COUPLED_ROTATION_CONTINUATION_I.md). The preservation of legal Bob paths through changing minimizing parents, arbitrary-initial-row finite-word tests, and the separated-critical-component large-radius calculation are inherited from [Continuation II, §§176–179](MEYEROVITCH_YOUNG_ASSIGNMENT_THRESHOLD_AND_COUPLED_ROTATION_CONTINUATION_II.md). The endpoint simple-cycle theorem, orientation lift and physical connector transfer used and delimited here are precisely §180 of this volume. Proposition 181.2 extends that compactness/loss argument to the interior; it does not claim a new general viability decision theorem.

The source basis for this addition is `independent-proof.txt` and `exact-replay.py`, with the Theory snapshot identified there as `daf543a6db31900262480f85d8144ab8fd5b9967`. The exact replay was executed using rational pairs in $K$, at the concrete choice $\lambda=q/7$. It passed 48 direct normal-form sample checks, compared all 726 Alice words of lengths 1–5 at $W=2,L$ against 37,320 complete legal Bob paths, checked 1,001 distinct exact zero-start return phases, checked all 3,279 periods of lengths 1–7 against (181.24), and obtained the 33-step empty viability set in (181.17). Those finite checks corroborate the literal recurrence and finite certificate. Density, the full closed threshold and the bound for every period follow from the proofs, not from sampling. These are ordinary mathematical proofs and exact finite arithmetic checks; no formal/kernel or Lean verification is asserted.

The family decides equality and strictness at one specified cap, while leaving the exact subthreshold values undetermined. The tight-language result concerns this example and is distinct from Q6.2. No universal exact-recovery or field-membership conclusion for [Meyerovitch–Young Q6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1), and no general resolution of Q6.2, follows. The new obstruction is to the inherited endpoint certificate's interior extension, rather than to every finite certificate or every exact algorithm.

## 追加锚（本行以下为增补区）

## 182. Lattice saturation and closed equality at the optimal two-state cycle cap

This addition completes the equality decision left as guarded-translation viability in Proposition 181.2, for the full single real coordinate on the reachable orientation lift. The finite critical mode graph is arbitrary; its guards need not share a rotation atlas, its increments may have either sign or be zero, and its closed guards may be singletons. The decisive observation is a label- and length-preserving lattice witness for every feasible finite word. The decision then reuses the rotation-word interpretation, effective generalized almost-periodicity and monadic visit-to-$J$ test in the [assignment-threshold volume, Theorem 6.1](MEYEROVITCH_YOUNG_ASSIGNMENT_THRESHOLD_AND_COUPLED_ROTATION.md#6-增补一decidability-under-a-coefficient-line-certificate). It does not give a finite automaton recognizing all feasible words.

The physical conclusion is equality or strictness at the best cycle cap for arbitrary finite matrices with complete two-state Bob, with an exact value on equality and a computable rational gap on strictness. Exact values strictly below this cap and arbitrary Bob graphs remain outside the conclusion. Sections 180–181 retain their statements and proofs; the unresolved equality qualification at the end of §181.7 is resolved here in the stated one-coordinate setting.

### 182.1. The arbitrary-mode closed translation graph

Put $K=\mathbb Q(\sqrt2)$ in its positive real embedding. Let $\mathcal G=(\mathcal V,\mathcal E)$ be any finite directed multigraph. Keep each edge identity as its label and give every edge length one. Supply $B\in K$, $B>0$, and for every $e:v\to w$ supply

$$
I_e=[l_e,u_e],\qquad l_e,u_e,d_e\in K,\qquad l_e\le u_e.
\tag{182.1}
$$

The real graph has vertices $(v,y)$ with $-B\le y\le B$, and has the labelled edge

$$
(v,y)\xrightarrow{e}(w,y+d_e)
\quad\Longleftrightarrow\quad
y\in I_e,\quad y+d_e\in[-B,B].
\tag{182.2}
$$

Empty intersections with the bounded domain simply enable no edge. No connectivity, sign, nonzero-drift or positive-guard-width assumption is made on $\mathcal G$.

**Theorem 182.1 (One-coordinate closed viability).** For the data (182.1), existence of real paths of arbitrarily large finite length in (182.2) is decidable. It is equivalent to existence of an infinite real path from some mode and some real input in $[-B,B]$. There is a computable positive integer scale $S$ and a finite set $J$ of phase-labelled endpoints such that every feasible finite edge word has a witness in the scaled lattice, with exactly the same edge labels, modes and length, visiting $J$. The decision uses the monadic second-order theory of an effectively generalized almost-periodic rotation word.

Proof. We first prove the saturation assertion, then give the effective graph interpretation and decision.

Fix a legal mode word $w=e_0\cdots e_{n-1}$ with visited modes $v_0,\ldots,v_n$, and put

$$
D_0=0,\qquad D_j=\sum_{i<j}d_{e_i}.
$$

Its complete feasible-input set is precisely

$$
F_w=
\bigcap_{0\le j\le n}([-B,B]-D_j)
\ \cap\!
\bigcap_{0\le j<n}(I_{e_j}-D_j).
\tag{182.3}
$$

This is a closed bounded interval, possibly empty or a singleton. If it is nonempty, choose its least element $a_w$. All endpoints in (182.3) belong to $K$, so $a_w\in K$. Since the lower endpoint is a maximum of a finite nonempty list of lower bounds, some active lower bound gives

$$
a_w+D_j=-B\quad(0\le j\le n),
\qquad\hbox{or}\qquad
a_w+D_j=l_{e_j}\quad(0\le j<n).
\tag{182.4}
$$

At each mode $v$, let $J$ contain $(v,-B)$ and $(v,B)$, and the endpoints of outgoing guards at $v$ that lie in $[-B,B]$. Thus (182.4) is a visit to $J$ at its actual mode, possibly only at the terminal time. All constraints of the original word still hold. In particular, an isolated feasible input or a point guard is retained exactly; no perturbation into an open guard is used.

Choose one positive integer $S$ clearing the rational coefficients of $B,l_e,u_e,d_e$ in the basis $1,\sqrt2$. Set $\alpha=\sqrt2-1$ and $\mathcal L=\mathbb Z+\alpha\mathbb Z=\mathbb Z+\sqrt2\mathbb Z$. Every scaled datum lies in $\mathcal L$. The formula for the active bound gives $Sa_w\in\mathcal L$, and hence

$$
S(a_w+D_j)\in\mathcal L\qquad(0\le j\le n).
\tag{182.5}
$$

Use the entire bounded lattice fibre, rather than a proposed invariant subset of it. Let $G_{\mathcal L}$ be the graph (182.2) restricted to these scaled lattice states, and let $J_S$ be the scaled set $J$. We have proved the exact finite-word identity

$$
\begin{aligned}
w\text{ is feasible over the reals}
\quad\Longleftrightarrow\quad
&w\text{ has a witness in }G_{\mathcal L}\\
&\text{visiting }J_S\text{ with the same labels and length}.
\end{aligned}
\tag{182.6}
$$

The reverse implication is immediate. This full-domain wordwise assertion is specific to the one-coordinate translation calculation (182.3). It does not assert the analogous transfer into a prescribed three-state coefficient-line fibre, which fails in Proposition 6.3 of the assignment-threshold volume. Nor does it assert that an infinite real path has a lattice initial point.

### 182.2. Exact lattice coordinates, the fold and singleton cuts

Write $b=SB$ and $z=Sy$. Every $z\in\mathcal L$ has a unique expression

$$
z=i+\{n\alpha\},\qquad i,n\in\mathbb Z,
\qquad z=(i-\lfloor n\alpha\rfloor)+n\alpha.
\tag{182.7}
$$

Uniqueness follows from irrationality. Here $i=\lfloor z\rfloor$ lies in the computable finite range $\lfloor-b\rfloor\le i\le\lfloor b\rfloor$. A track consists of a mode $v$ and such an integer $i$; the remaining coordinate is $n\in\mathbb Z$. Retain only representatives with $-b\le i+\{n\alpha\}\le b$.

For an edge write $Sd_e=p_e+q_e\alpha$ with integers $p_e,q_e$. With $t=\{n\alpha\}$ its exact target coordinates satisfy

$$
n'=n+q_e,\qquad
i'=i+p_e+\lfloor t+q_e\alpha\rfloor.
\tag{182.8}
$$

The source guard, source and target bounds, and the finitely many possibilities for the floor in (182.8) are comparisons of $t$ with finitely many cuts in $K$. For example the target bound can be tested directly on $i+t+Sd_e$. Split at every floor discontinuity and every guard or bound cut. Keep each cut in $[0,1)$ as its own singleton cell with its exact comparison, in addition to the complementary open cells. A singleton guard is therefore an equality test, not a discarded cell. Negative $p_e,q_e,d_e$ and zero increments require the same finite tests.

Fold $n$ to the one-sided position $m=|n|$, retaining its sign as finite control. Use only the positive sign at $m=0$. For $m>0$, if $t_m=\{m\alpha\}$, the positive track uses $t_m$ and the negative track uses $1-t_m$; at zero the phase is exactly zero. Add the reflected cuts $1-\beta$ needed for the negative tracks. If $Q=\max_e|q_e|$, then for $m>Q$ the update $n'=n+q_e$ keeps its sign $\sigma\in\{1,-1\}$ and becomes

$$
m'=m+\sigma q_e.
\tag{182.9}
$$

For $m\le Q$ compute the source sign, target sign and target position in a finite exact table. This handles crossings of zero, arrival at zero and departure from its unique representative. A fixed positive or negative position displacement is first-order definable by a fixed number of successor steps. The finite table uses named positions in the one-sided order.

Label position $m\ge0$ by the open or singleton cell of $t_m$ for this finite cut set. Add finitely many fixed-position marks for the coordinates of $J_S$ and, if desired, for the finite fold table. Every point of $J_S$ has computable integer coefficients, hence a computable position and track. Equations (182.7)–(182.9) and the exact tests give a finite-track first-order interpretation of $G_{\mathcal L}$, retaining a separate edge relation for each original label, in this labelled one-sided word.

This is the $P=1$, no-copy-multiplication specialization of the construction headed “Interpretation over one rotation word” in the [assignment-threshold volume, proof of Theorem 6.1](MEYEROVITCH_YOUNG_ASSIGNMENT_THRESHOLD_AND_COUPLED_ROTATION.md#6-增补一decidability-under-a-coefficient-line-certificate). It has finitely many tracks but still infinitely many possible positions. It supplies no finite-state presentation of the full feasible-word language.

### 182.3. The effective generalized almost-periodicity input

For clarity, the effectiveness required in this reuse is the one already proved in Theorem 6.1, not a bare appeal to irrational density. All cuts and all fixed marks here are effective. If a cut $\beta\in[0,1)$ is written uniquely as $r+s\alpha$ with $r,s\in\mathbb Q$, the equation $\{m\alpha\}=\beta$ implies $s=m$ and $r=-\lfloor m\alpha\rfloor$. Thus a cut is hit at at most one nonnegative integer index, and that index or its nonexistence is decidable by exact coefficients and order. In particular the cut zero is hit just at zero. The reflected cuts have the same property.

Choose a computable prefix ending after all cut hits and fixed marks. On its tail the coding uses only open cells. For a specified factor length $r$, pull the cuts back by the shifts $0,\alpha,\ldots,(r-1)\alpha$ on the circle. Their finitely many nonempty open itinerary cells give exactly the tail factors: every such cell is visited arbitrarily late by irrational rotation, and tail factors cannot start on a pulled-back cut. For each open cell $C$, search for $N$ such that

$$
\bigcup_{k=0}^{N} R^{-k}C=\mathbb R/\mathbb Z,
\qquad R(t)=t+\alpha\pmod1.
\tag{182.10}
$$

Each finite cover test is decidable by exact interval comparisons over $K$, retaining open endpoints in the cover test. Minimality gives an open cover by all these backward translates, and compactness gives a finite subcover, so the search terminates. The maximum of the resulting gap bounds controls all tail factors of length $r$. Factors not in that tail list start only in the computed finite prefix, where their occurrences can be inspected directly. Together with computability of the word, this gives a computable generalized almost-periodicity regulator, including the disappearance bounds for factors with only finitely many occurrences.

Consequently the monadic second-order theory of this word is decidable by An. A. Muchnik, Yu. L. Pritykin and A. L. Semenov, *Sequences close to periodic*, [arXiv:0903.5316v1, Theorem 3.1.6](https://arxiv.org/html/0903.5316v1#S3.SS1.Thmtheorem6), exactly the external criterion cited as [4] in the assignment-threshold volume. Finite-track first-order interpretations reduce the graph sentences below to that word theory.

### 182.4. The two orientations of reachability and the visit-to-$J$ test

Every edge label in (182.2) is injective on its domain. The lattice graph therefore has finite outdegree both in the forward direction and in the true reverse direction. For the reverse of $e:v\to w$, the increment is $-d_e$ and the input guard is $I_e+d_e$, with both endpoint bounds still imposed; it is not obtained by negating the increment while leaving the old guard unchanged. Point guards and zero increments preserve finite degree in both directions.

For $D=+$ or $D=-$, let $R_D(J_S)$ be the vertices reachable by a finite path from $J_S$ in that direction, allowing length zero. Use the following test, exactly as in the “Finite boundary witnesses” part of the proof of Theorem 6.1:

$$
\exists D\in\{+,-\}:\quad
R_D(J_S)\text{ is infinite, or contains a positive-length directed cycle}.
\tag{182.11}
$$

If a reachable set is infinite, finite outdegree makes path lengths from the finite set $J_S$ unbounded: only finitely many vertices can be reached within any fixed number of steps. If it contains a cycle, reach that cycle and repeat it. In the reverse case, reverse each resulting finite walk to obtain a forward walk ending in $J_S$. Thus either case gives arbitrarily long forward walks visiting $J_S$.

Conversely, split any forward walk at one of its visits to $J_S$. Its suffix is contained in $R_+(J_S)$, and its prefix, read backwards, is contained in $R_-(J_S)$. If both reachable sets are finite and acyclic, each portion has a uniform length bound; for nonempty reachable sets their sum is at most $|R_+(J_S)|+|R_-(J_S)|-2$. This excludes arbitrarily long walks visiting $J_S$. Both the infinite-reach case and the finite-but-cyclic case are necessary in (182.11); a zero-increment loop is already a positive-length cycle.

Here are the monadic tests explicitly. Use one monadic set per track. A vertex is reachable from a specified start set precisely when it belongs to every tuple of vertex sets containing those starts and closed under the directed edge relations. The finite-path reachable set itself is such a closed tuple, proving this definition in both directions. Infinitude is unboundedness of the representative position, because there are only finitely many tracks. A reachable cycle is expressed by a reachable vertex $x$, an edge $x\to y$, and reachability of $x$ from $y$; the return may have length zero, so self-loops are included. Reachability with a variable singleton start is expressed by the same closure formula. The finite set $J_S$, valid tracks, forward edges and reverse edges are all definable in the word interpretation. Hence (182.11) is an effective monadic second-order decision.

By (182.6), (182.11) is equivalent to arbitrarily long real paths in (182.2). Finally, such real paths yield an infinite real path by finite branching in the edge labels, a diagonal choice of fixed finite prefixes, and compactness of the initial interval. Each prefix feasibility set is closed, including all guard contacts, so the limiting input realizes every chosen prefix. Conversely an infinite path has all its finite prefixes. This proves Theorem 182.1. The infinite path obtained by compactness need not start at a lattice point or at $J$; the algorithm only used lattice saturation on finite words. $\square$

### 182.5. Actual two-state matrices and the physical fixed start

Retain exactly the physical hypotheses of §180 and Proposition 181.2. Alice has a finite primitive directed multigraph with prescribed start $v_0$, free terminal vertex and labelled duration-one edges. Bob has the complete two-state graph, including both loops, with both endpoints free. Every physical payoff matrix is finite and $K$-valued. Alice chooses her entire legal word before Bob minimizes over all responding walks. Starting with the literal row $A=(0,0)$, the terminal score is

$$
A'_j=\min_{i=0,1}(A_i+Q_e(i,j)),\qquad
x=A_0-A_1,\quad m=(A_0+A_1)/2,\qquad F=\min_j A_j=m-|x|/2.
\tag{182.12}
$$

Splitting at Bob's last transition verifies that this is the minimum over actual complete Bob walks, with their edge identities and free endpoints. No choice of minimizing parent, assignment or virtual row changes that physical minimum.

Use the exact normal form (180.12). At a reachable lifted vertex $\nu=(v,o)$ set $y=ox$. For an edge with physical uncut sign $s_e$, offset $k_e$ and guard $[l_e,u_e]$, set $o'=os_e$. On the lift,

$$
y'=\operatorname{clip}_{I_{e,o}}(y)+d_{e,o},\qquad
d_{e,o}=o'k_e,\qquad
m'-m=t_e-\tfrac12\operatorname{dist}(y,I_{e,o}).
\tag{182.13}
$$

Here $I_{e,1}=[l_e,u_e]$ and $I_{e,-1}=[-u_e,-l_e]$. For a constant projective map use the sign convention $s_e=1$ and its exact singleton guard, as in Proposition 180.3. All parameters are effective in $K$. Choose $B>0$ in $K$ containing zero and every projective output in absolute value, for example one plus the maximum of the absolute endpoints of all lifted output intervals. All physical trajectories then remain in $[-B,B]$ after lifting.

**Theorem 182.2 (Closed interior equality for the full lifted critical graph).** Supply exact data $h,\Lambda,U(\nu),c_e\in K$ on the reachable orientation lift satisfying

$$
|h|<1/2,\qquad c_e\ge0,\qquad
t_e-hd_e=\Lambda+U(\omega)-U(\nu)-c_e
\quad(e:\nu\to\omega).
\tag{182.14}
$$

Equality $V=\Lambda$ is decidable. On equality its exact value is the field element $\Lambda$, and a predetermined legal physical infinite word attains this rate from the prescribed start and literal zero row. On strictness an exact terminating search computes a rational $\epsilon>0$ with $V\le\Lambda-\epsilon$.

Proof. Put $z=y-\operatorname{clip}_{I_e}(y)$. The physical identity (181.28) is

$$
\begin{aligned}
m'-m&=\Lambda+U(\omega)-U(\nu)+h(y'-y)-\ell_e(y),\\
\ell_e(y)&=c_e+|z|/2-hz
\ \ge\ c_e+(1/2-|h|)|z|.
\end{aligned}
\tag{182.15}
$$

Since $|h|<1/2$, zero loss means exactly $c_e=0$ and $y\in I_e$, including equality at either endpoint and singleton guards. Thus the zero-loss graph is precisely (182.2) on the critical edges, with an arbitrary finite critical mode graph and arbitrary signed increments. Theorem 182.1 decides arbitrarily long tight lengths. Proposition 181.2 identifies this with $V=\Lambda$, and (182.15) gives the uniform cap.

We spell out why the virtual input in that decision gives the actual physical fixed-start result. Take an infinite tight real path beginning at a reachable lift vertex $\nu=(v,o)$ and $y_0\in[-B,B]$. Its virtual physical row of mean zero has difference $x_0=oy_0$. Summation of (182.15) gives its free-terminal suffix scores $n\Lambda+O(1)$, since $U$, $hy$ and $-|y|/2$ are bounded. Reachability of $\nu$ supplies a fixed physical connector from $(v_0,1)$ ending at exactly that lift orientation. Let $A^{\mathrm c}$ be the actual finite row produced by that connector from zero, and let $C$ be the virtual physical row just chosen.

For every suffix word $w$, monotonicity and common-scalar equivariance of column minima give

$$
\|T_w(A^{\mathrm c})-T_w(C)\|_\infty
\le\|A^{\mathrm c}-C\|_\infty.
\tag{182.16}
$$

Indeed the coordinatewise bounds $C-r\mathbf1\le A^{\mathrm c}\le C+r\mathbf1$ persist through each actual matrix. Taking the minimum terminal coordinate preserves the same bound. The connector followed by the projected tight word therefore has actual scores $n\Lambda+O(1)$; its fixed extra length does not change the rate. The actual post-connector row need not be tight and is not asserted to equal the virtual row. Edge choices are predetermined from the mathematical word, with no observation of Bob's chosen path. This is the physical transfer of (180.10) and Proposition 181.2, applied with the correct reachable orientation.

If the viability test is negative, compactness gives a common length $N$ without any tight word from any reachable mode and input in $[-B,B]$. For each legal physical lifted word of length $N$, propagate the actual clipping maps and the loss (182.15), subdividing the input interval at all pulled-back clipping cuts. On each resulting closed piece the accumulated loss is affine over $K$; constant pieces cause no difficulty. Endpoint evaluation computes its exact minimum. The minimum $\delta_N$ over the finite word family and compact initial domains is strictly positive, by continuity and absence of a zero-loss word. Enumerating $N$ until $\delta_N>0$ terminates on this branch. Block summation yields

$$
V\le\Lambda-\delta_N/N,
\qquad 0<\epsilon<\delta_N/N,\quad\epsilon\in\mathbb Q.
\tag{182.17}
$$

Exact order comparisons find such an $\epsilon$. This is the strict-loss search of Proposition 181.2, now preceded by a terminating equality decision. The existence and prescribed-start convention for the literal limiting value are unchanged from §§180–181; the bounded spread and primitive physical connectors used there still apply. The orientation lift and the critical graph themselves need not be primitive. $\square$

### 182.6. Exact minimization of the cycle cap, including endpoints

On the full finite orientation lift reachable from $(v_0,1)$, enumerate all directed simple cycles, with their actual edge identities. For a cycle $C$ put $T_C=\sum_{e\in C}t_e$ and $D_C=\sum_{e\in C}d_e$. Define

$$
\Lambda(h)=\max_C\frac{T_C-hD_C}{|C|},\qquad
\Lambda_*=\min_{-1/2\le h\le1/2}\Lambda(h).
\tag{182.18}
$$

Every closed walk decomposes into simple cycles, so no other cycle means are needed. There are finitely many affine lines with coefficients in $K$. Evaluate their maximum at the two endpoints and at all intersections of unequal-slope lines lying in the interval. These finitely many exact candidates determine the minimum; a flat minimizing interval is included by its endpoints. Thus $\Lambda_*\in K$ and a minimizing $h_*\in K$ are computable exactly. If a boundary point is minimizing, choose it. Otherwise a minimizing candidate lies strictly inside the interval.

For the chosen slope give every lifted edge weight $a_e=t_e-h_*d_e-\Lambda_*$. No cycle has positive weight. Add an auxiliary root with zero-weight arcs to every vertex and take $U(\nu)$ to be the maximum weight of a path to $\nu$. Deleting nonpositive cycles leaves a simple path, so these are finite maxima in $K$. Then

$$
c_e=U(\omega)-U(\nu)-a_e\ge0,
\tag{182.19}
$$

which gives the exact potential data (182.14). The root is only a device for computing the potential; it is not a physical move. The reachable lift is strongly connected by Proposition 180.3, and the construction also makes sense without that property.

**Corollary 182.3 (Equality at the optimal cycle cap).** For every physical input of §182.5, an algorithm computes $\Lambda_*\in K$ and decides exactly between $V=\Lambda_*$ and $V<\Lambda_*$. On equality it returns $V=\Lambda_*$ exactly. On strictness it returns a positive rational $\epsilon$ with $V\le\Lambda_*-\epsilon$.

Proof. If the selected minimizer is interior, use Theorem 182.2 with (182.19). If it is $1/2$ or $-1/2$, use the closed simple-cycle/difference-constraint criterion of Theorem 180.1 on the reachable orientation lift, exactly as in Proposition 180.3. That endpoint result also supplies physical fixed-start transfer and the terminating rational-gap search. At an endpoint one clipping direction has zero loss coefficient, so one must use its one-sided zero-loss condition, rather than impose the two-sided tight graph of Theorem 182.2. This covers all minimizers, including a flat minimum touching an endpoint. $\square$

The word “optimal” here refers to the family of cycle caps (182.18). It does not identify that cap with the value before equality is tested. If the strict branch occurs, this procedure has not computed the exact lower value or proved its membership in $K$.

### 182.7. Singleton guards and the strictly interior three-reflection threshold

A constant projective map is covered without deleting its physical letter. In the chosen lift its point guard permits exactly one tight input, and on that input its update is still the translation $y\mapsto y+d_e$. The saturation formula, exact singleton letters in the rotation coding and the finite-degree argument all apply. In the physical strict-loss search the same matrix continues to act on every input, with positive loss away from its point guard when the slope is interior. Likewise a zero increment may give a tight loop; the cycle alternative in (182.11) detects it even when the reachable set is finite. Arbitrary positive and negative increments, and mixtures of them within a single critical component, are already admitted by (182.8)–(182.9).

For a nonperiodic application, retain the actual three-reflection matrices (181.6), with $q=\sqrt2$, $L=1+q$, $M=4$ and $W>q$. Their uncut physical maps are $x'=-x+k_s$ on the guards

$$
\begin{array}{c|c|c}
s&I_s&k_s\\ \hline
a&[0,W]&-4\\
b&[-4-q,-4]&-3\\
c&[-4-W,-4-q]&-4-q
\end{array}
\tag{182.20}
$$

and all have mean reward $\lambda$ before clipping. On sheet $o$ each lifted step has increment $-ok_s$ and guard $oI_s$, with the reflected interval put in increasing order. Formula (181.10) gives

$$
\Lambda(h)=\lambda+\frac L2|h|,\qquad
h_*=0,\qquad \Lambda_*=\lambda.
\tag{182.21}
$$

This minimizer is strictly interior and unique; the endpoint caps are larger by $L/4$. All lifted edges are critical at zero. Theorem 182.2 applies to their full guarded graph, and Theorem 181.1 supplies the explicit outcome

$$
V_W=\lambda\ \Longleftrightarrow\ W\ge L,
\qquad W>q.
\tag{182.22}
$$

In particular the closed contact $W=L$ is accepted. The actual zero-start pairs $ab$ below the return phase $q$ and $ac$ at or above it give the irrational rotation (181.11), with its literal free-terminal scores (181.12). For $q<W<L$ the strict branch returns a rational gap; the earlier exact $W=2$ certificate gives $V_2\le\lambda-1/660$. At $W=L$ no simple lifted cycle persists tightly and no eventually periodic physical word attains $\lambda$, by §181.5–181.6. The present decision therefore covers this threshold without substituting a periodic witness or a finite automaton for its nonregular tight language.

### 182.8. Attribution, scope and evidence

Tom Meyerovitch and Aidan Young, *Rationality and computability of the covering radius for sofic shifts*, [arXiv:2603.21449v1, §4, Equations (6)–(7)](https://arxiv.org/html/2603.21449v1#S4.E6), supply the primitive-graph offline objective and free Bob endpoints. Their [Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1) asks for finite-time exact recovery for arbitrary primitive inputs with $K$-valued payoffs and asks whether the value always lies in $K$. Those are the literature version and conventions used here.

The one-sided rotation-word interpretation with a sign fold, exact cut-hit tests, effective generalized almost-periodicity regulator, monadic reachability and two-orientation visit-to-$J$ criterion are reused from the assignment-threshold volume, Theorem 6.1 and its proof. That volume credits the earlier two-state rotation-word argument and cites Muchnik–Pritykin–Semenov, arXiv:0903.5316v1, Theorem 3.1.6, for the external monadic decision criterion. The present deduction does not claim those methods as new. The two-state normal form, orientation bookkeeping and affine cycle-cap calculation are inherited from Continuation I §97 and §180; the interior compactness/loss equivalence and actual-row transfer are Proposition 181.2. The reflection threshold, its nonperiodicity and its finite-state obstruction are Theorem 181.1 and §181.6. The added step is the direct full-domain, label-preserving least-input saturation (182.3)–(182.6), which permits that existing decision machinery to cover every bounded one-coordinate critical translation graph. No broad literature novelty or solution of general Q6.1 is claimed.

The research input for this addition is `q61-lattice-saturation-owner.txt`, read together with the above volumes at Theory checkout `5af30f80d0da3c09de237c12d40e94a3a84157c7`. The separately developed `q61/independent-proof.txt` treats a narrower synchronized rotation atlas with arbitrary finite mode constraints; no atlas hypothesis or substitution-language assertion from that subclass is needed for Theorem 182.1. The accompanying local exact replay checks finite label-preserving lattice witnesses, including singleton feasibility, signed and zero increments, a terminal endpoint visit and the folded coordinate identities. It is finite arithmetic evidence for those identities, not an implementation or experimental verification of the MSO decision theorem. The unbounded-length decision and its physical consequence are established by the proofs and the cited external criterion. No formal/kernel or Lean verification is asserted.

The remaining Q6.1 branches include exact recovery and field membership when $V<\Lambda_*$, even for complete two-state Bob, and the general problem for arbitrary Bob graphs. Missing transitions are not finite entries of a complete two-state matrix and are not covered by (182.13). No conclusion about those graphs, all higher-dimensional projective dynamics or the separate Q6.2 follows from this one-coordinate equality decision.

## 追加锚（本行以下为增补区）

## 183. Exact values for finite physical score graphs

**Theorem 183.1 (Exact reachability and the finite score branch).**
In the same physical two-state setting, it is decidable whether
a given phase and field-valued projective score are reachable
from the literal zero row. It is also decidable whether the
reachable projective graph is finite. On the finite branch the
literal value and an attaining period are computable exactly.
The branch includes every instance in which the all-edge
closed-guard test gives a bound on entirely uncut word length.

*Proof.* Use the lattice and rotation-word representation of
§182 with every physical edge. All states reached from zero stay
in that lattice. An uncut edge uses the bounded successor offset
of §182. A strict clip is a reset to one of the fixed outputs
$l_e+d_e$ or $u_e+d_e$ in lifted coordinates. Its domain is a
strict cut comparison and its target track and lattice position
are fixed and computable. This is another first-order edge
relation over the same rotation word. Add a finite position
mark for every reset target and for the literal zero state.
Reachability of a specified field point first tests lattice
membership, then applies the monadic reachability formula.
Finiteness of that reachable set is the assertion that its word
positions are bounded, since the number of tracks is finite.
Enumerating a finite reachable graph by breadth-first search
now terminates. Its edge weight is the true mean increment in
(180.12). The free-terminal correction is bounded, so its maximum
reachable cycle mean equals the literal value. A path from zero
followed by repetitions of an attaining cycle gives the rate.

The saturation test uses guards and translations, so it also
tests uncut viability with every edge included. If it excludes
arbitrarily long entirely uncut words, exact closed-interval
feasibility finds a forbidden length $N$. Every reachable state
then comes from zero or from one of the finitely many last reset
outputs, followed by fewer than $N$ uncut edges. This supplies
the claimed sufficient condition for a finite graph. $\square$

The finite-state step extends the reset argument of
[Continuation I, Corollary 63.2 and Theorem 64.1](MEYEROVITCH_YOUNG_ASSIGNMENT_THRESHOLD_AND_COUPLED_ROTATION_CONTINUATION_I.md)
from the specified two-translation setting to arbitrary finitely many
signed translations in the lifted system.

**Corollary 183.2 (Exact computation at every three-reflection width).**
For the physical family (181.6) over $\mathbb Q(\sqrt2)$, the exact
value is computable throughout $W>\sqrt2$. At $W=2$ it is

$$
V_2=\lambda+\frac{2\sqrt2-3}{20}.
$$

*Proof.* For $W\ge1+\sqrt2$ use the actual word of Theorem 181.1.
For $\sqrt2<W<1+\sqrt2$, the impossibility of an infinite uncut
path in §181.3 gives the finite branch of Theorem 183.1. This
yields the exact value for each field-valued width in that interval.

For $W=2$ the following table is a direct certificate on the
actual difference $x$ of (181.2). Write $(a,b)=a+b\sqrt2$ and
$c_*=3-2\sqrt2>0$. The potential is $H(x)=j c_*$ for the
listed integer $j$. Each final column gives the successor row
for the corresponding physical letter.

| Row | $x$ | $j$ | $a$ | $b$ | $c$ |
| --- | --- | --- | --- | --- | --- |
| 0 | $(0,0)$ | 0 | 1 | 2 | 0 |
| 1 | $(-4,0)$ | 1 | 1 | 2 | 0 |
| 2 | $(1,0)$ | 2 | 3 | 2 | 0 |
| 3 | $(-5,0)$ | 3 | 1 | 4 | 0 |
| 4 | $(2,0)$ | 4 | 5 | 2 | 0 |
| 5 | $(-6,0)$ | 5 | 1 | 6 | 7 |
| 6 | $(1,1)$ | 0 | 5 | 2 | 0 |
| 7 | $(2,-1)$ | 6 | 8 | 2 | 0 |
| 8 | $(-6,1)$ | 7 | 1 | 9 | 0 |
| 9 | $(3,-1)$ | 8 | 10 | 2 | 0 |
| 10 | $(-7,1)$ | 9 | 1 | 6 | 11 |
| 11 | $(3,-2)$ | 10 | 12 | 2 | 0 |
| 12 | $(-7,2)$ | 11 | 1 | 13 | 0 |
| 13 | $(4,-2)$ | 12 | 14 | 2 | 0 |
| 14 | $(-8,2)$ | 13 | 1 | 15 | 0 |
| 15 | $(5,-2)$ | 14 | 5 | 2 | 0 |

Substitution into the three clipping maps of (181.4)–(181.5)
verifies the successor columns and, for each edge, the inequality

$$
-10\operatorname{dist}(x,I_s)\le -c_*+H(x')-H(x).
$$

All 48 comparisons can be performed with integer signs and squares
in the displayed basis. The word starting at row 0 stays in the
table, so summation and the bounded endpoint correction give
$V_2\le\lambda-c_*/20$. From row 0 the physical connector
`babacabacaba` reaches row 14. The period `bacabacaba` returns
row 14 to itself and has total guard distance $c_*$. Its repeated
mean is $\lambda-c_*/20$ with both Bob endpoints free, proving
attainment. $\square$

## 追加锚（本行以下为增补区）

## 184. Exact subcap values and weighted returns on an infinite reflected score graph

**Theorem 184.1 (A three-matrix family below its optimal cycle cap).**
Let $K=\mathbb Q(\sqrt2)$ in its positive embedding, and choose
$p,w,t\in K$ with $0<p<1$, $p\notin\mathbb Q$, $0<w<1/2$ and
$t>1-2w$. Put $q=1-p$. Alice has one prescribed vertex with three
duration-one loops $+,-,c$; Bob has the complete two-state graph,
including both loops. With Bob source as row and destination as column,
the actual payoff matrices are

$$
Q_+=\begin{pmatrix}p/2&-p/2\\1-p/2&-p/2\end{pmatrix},\qquad
Q_-=\begin{pmatrix}-q/2&-q/2\\1-q/2&q/2\end{pmatrix},\qquad
Q_c=\begin{pmatrix}t+1/2&t-1/2\\t+1/2&t-1/2+w\end{pmatrix}.
\tag{184.1}
$$

Alice chooses the whole word before Bob minimizes, with both Bob
endpoints free and literal initial row $(0,0)$. Set

$$
a=\tfrac12-w,\qquad r=t-a,\qquad
\delta=r-t/2=t/2-a>0.
$$

If $M_n$ is the largest physical score at horizon $n$, then

$$
nr-w\le M_n\le nr+a\quad(n\ge1),\qquad
V=r<t=\Lambda_*.
\tag{184.2}
$$

Here $\Lambda_*$ is the optimal orientation-cycle cap (182.18).
The actual projective graph and free-terminal score set reachable
from zero are infinite. Every uncut path, from every real input in
$[0,1]$, has upper rate at most $t/2<V$. For each ordered pair of
physical strict-reset seeds $Y=\{0,1,1-w\}$, the weighted first-reset
supremum at price $r$ is an attained, effectively computable element
of $K$.

*Proof.* Actual column minima give

$$
A'_j=\min_i(A_i+Q_e(i,j)),\qquad
x=A_0-A_1,\quad m=(A_0+A_1)/2,\quad F=m-|x|/2.
$$

Splitting an actual Bob walk at its last edge proves the offline
minimum with both endpoints free. Write $g_e=m'-m$. Direct substitution
in (184.1), including every endpoint tie, gives

| Letter $e$ | Closed uncut guard $I_e$ | Physical map $f_e(x)$ | Mean gain $g_e(x)$ |
| --- | --- | --- | --- |
| $+$ | $[0,q]$ | $\operatorname{clip}_{[0,q]}(x)+p$ | $-\operatorname{dist}(x,[0,q])/2$ |
| $-$ | $[q,1]$ | $\operatorname{clip}_{[q,1]}(x)-q$ | $-\operatorname{dist}(x,[q,1])/2$ |
| $c$ | $[0,w]$ | $1-\operatorname{clip}_{[0,w]}(x)$ | $t-\operatorname{dist}(x,[0,w])/2$ |

All maps act on every input and preserve $X=[0,1]$, which contains
zero. A guard describes zero clipping loss, not legality. A strict
reset requires input strictly outside the closed guard. Its output
is respectively $1,0,1-w$, and each is reachable from zero by repeated
$+$, by $-$, and by $cc$. The accumulated mean is retained at a reset;
Bob's minimization is never restarted.

Every translation has nonpositive mean gain. In a run of $k\ge1$
letters $c$, the first gain is at most $t$; subsequent inputs lie in
$[1-w,1]$ and give gain at most $t-a=r$. Thus that run gains at most
$rk+a$. A word with $k$ reflections and $l$ translations has at most
$l+1$ reflection runs, so, for $n=k+l$,

$$
G\le rk+a(l+1)=rn-(t-2a)l+a\le rn+a.
\tag{184.3}
$$

The terminal score is at most $G$. Conversely, the predetermined word
$c^\infty$ has $x_1=1$ and $x_n=1-w$ for $n\ge2$. Its first two
mean gains are $t$ and $t-(1-w)/2$, and all subsequent gains are $r$.
The actual free-terminal correction gives $F(c^n)=nr-w$ for $n\ge2$;
also $F(c)=t-1/2=r-w$. This proves (184.2) at every physical horizon
and proves convergence to $r$.

On the orientation lift $y=ox$, the translation loops have
displacements $p,-q$ on the positive sheet and $-p,q$ on the negative
sheet, all with reward zero. The two $c$ edges switch sheets, have
displacements $-1,+1$, and reward $t$ each. These four loops and the
$cc$ two-cycle are all simple lifted cycles. Consequently

$$
\Lambda(h)=\max\{t,|h|\max(p,q)\},\quad |h|\le1/2,
\qquad \Lambda_*=t.
\tag{184.4}
$$

At $h=0$ only $c$ is critical, and two consecutive $c$ edges cannot
both be uncut, since $[0,w]$ and $[1-w,1]$ are disjoint. This is the
strict branch of §182, with an exact lower value supplied here.

Using only $+,-$, choose $+$ at $x<q$ and $-$ at $x\ge q$. From the
literal zero row this is a predetermined, entirely uncut itinerary
with

$$
x_n=\{np\},\qquad m_n=0,\qquad F_n=-\{np\}/2.
\tag{184.5}
$$

Irrationality makes these differences and scores distinct, and the
rotation is dense. All three loops remain available at the same
physical vertex. Thus the infinite graph is genuinely reachable;
the finite branch of Theorem 183.1 does not apply. The uncut lift
retains the bounded-jump quadratic rotation graph (182.7)–(182.9),
with its literal singleton contacts and strict reset edges.

For a uniform bound on all uncut paths, define $H(x)=0$ for $x<1/2$
and $H(x)=t/2$ for $x\ge1/2$. On an uncut translation $g_e=0$ and
$H(x')-H(x)\ge-t/2$. On an uncut reflection $g_c=t$ and
$H(x')-H(x)=t/2$. Hence, including all closed contacts,

$$
r+H(x')-H(x)-g_e(x)\ge\delta>0,\qquad
G_{\rm uncut}\le\tfrac t2 n+H(x_n)-H(x_0)
\le\tfrac t2 n+\tfrac t2.
\tag{184.6}
$$

This holds from every real $x_0\in X$, so it controls every recurrent
uncut tail as well. The specified discontinuous potential needs no
continuity or compactness argument.

For $A,B\in Y$, let a first-reset return be a nonempty physical word
from difference $A$, uncut before its last edge, whose last edge is
a strict reset to exactly $B$. Its duration $L$ includes that edge,
and $G$ is its additive mean gain. Define

$$
E_r(A,B)=\sup(G-rL).
$$

All pairs are feasible: from any seed the uncut two-translation
rotation reaches each open exit domain $x>q$, $x<q$, $x>w$, for a
last letter $+,-,c$, respectively. Apply (184.6) to the prefix and
bound the last gain by $t$. Every such return satisfies

$$
G-rL\le t-\delta L.
\tag{184.7}
$$

Enumerate one witness for each pair and let $W\in K$ be the least
of their centered gains. With $D=\lfloor(t-W)/\delta\rfloor$, every
$L>D$ has centered gain strictly below $W$. Exact enumeration through
$D$, using closed prefix guards and a strict final test, therefore
computes all nine attained suprema in $K$. This is the inherited
weighted reset cutoff of the [assignment-threshold volume, §16 and
Theorem 37.1](MEYEROVITCH_YOUNG_ASSIGNMENT_THRESHOLD_AND_COUPLED_ROTATION.md),
specialized using the separated-loss idea of [variable positive
advances, (61)–(62) and §19.5](MEYEROVITCH_YOUNG_VARIABLE_POSITIVE_ADVANCES.md).
No weighted-optimization conclusion is inferred from unweighted MSO
decidability alone. $\square$

**Corollary 184.2 (All nine exact capped weighted returns).**
Take $p=(\sqrt2-1)/2$, $q=(3-\sqrt2)/2$, $w=2/5$, $t=3/10$.
The physical matrices (184.1) become

$$
Q_+=\begin{pmatrix}(\sqrt2-1)/4&(1-\sqrt2)/4\\
(5-\sqrt2)/4&(1-\sqrt2)/4\end{pmatrix},\qquad
Q_-=\begin{pmatrix}(\sqrt2-3)/4&(\sqrt2-3)/4\\
(1+\sqrt2)/4&(3-\sqrt2)/4\end{pmatrix},\qquad
Q_c=\begin{pmatrix}4/5&-1/5\\4/5&1/5\end{pmatrix}.
$$

Then $a=1/10$, $V=r=1/5$, $\Lambda_*=3/10$,
$U_{\rm uncut}\le3/20$ and $V-U_{\rm uncut}\ge\delta=1/20$.
Neither endpoint slope minimizes the cap:
$\Lambda(\pm1/2)=q/2=(3-\sqrt2)/4>3/10$.
In seed order $0,1,3/5$, all weighted return suprema are as follows;
each entry includes an attaining physical word.

| Source $A$ | Target $0$ | Target $1$ | Target $3/5$ |
| --- | --- | --- | --- |
| $0$ | $p-4/5$; `c--` | $-1/10-p/2$; `c+` | $p/2-1/5$; `c-cc` |
| $1$ | $p-9/10$; `--` | $-1/5-p/2$; `+` | $p/2-3/10$; `-cc` |
| $3/5$ | $p/2-2/5$; `-` | $-1/5-p$; `++` | $0$; `c` |

*Proof.* For each seed $A$, initialize $B_0(A)=0$, with missing
entries equal to $-\infty$. Here $B_n(x)$ is the largest gain of an
entirely uncut length-$n$ word from $A$ ending at $x$. The exact
finite recurrence is

$$
\begin{aligned}
B_{n+1}(y)&=\max_{x,e:\ x\in I_e,\ f_e(x)=y}
                 \bigl(B_n(x)+g_e(x)\bigr),\\
C_{n+1}(A,B)&=\max_{x,e:\ x\notin I_e,\ f_e(x)=B}
                 \bigl(B_n(x)+g_e(x)-r(n+1)\bigr).
\end{aligned}
\tag{184.8}
$$

At equal duration and difference, retaining only the largest gain
preserves every possible future map and increment. Induction therefore
proves that (184.8) keeps exactly the best uncut prefixes and strict
first-reset exits. Taking $\max_{1\le L\le19}C_L(A,B)$ gives the
displayed table. Every listed witness has precisely its last edge
strictly cut. Their least centered gain is $W=p-9/10$, and

$$
D=\left\lfloor\frac{t-W}{\delta}\right\rfloor
 =\lfloor24-20p\rfloor=\lfloor34-10\sqrt2\rfloor=19.
$$

For every omitted physical duration $L\ge20$, (184.7) gives
$G-rL\le-7/10<W$, since $p>1/5$. Thus the capped calculation is the
full nine-entry envelope, rather than a search with an empirical
stopping length. All entries are negative except
$E_r(3/5,3/5)=0$, attained by $c$; reset-cycle deletion together with
(184.6) gives another reading of the upper value bound. Repetition of
$c$ supplies its physical lower bound at every horizon. $\square$

The source is `../q61/independent-proof.txt` and its `exact-replay.py`,
relative to the local `q61-publication` directory. The read-only Theory
basis is commit `b4af1eba906373a6141c6fbb729091044919488b` of
`trureturing-source-theories`. The replay was re-executed with exact
rational pairs for $a+b\sqrt2$, and its result matched the supplied
JSON byte for byte. It verifies (184.8) through duration 19, all nine
formulas and witnesses, 15 based simple reset cycles, 1,092 Alice
words against 111,972 complete Bob paths through horizon six, 13
literal uncut-loss cell/contact tests, and 2,049 distinct zero-start
rotation states. These finite checks corroborate the recurrence;
infinitude, the parameter-family value and exclusion of all longer
returns follow from the proofs above. Precise local file hashes and
execution provenance accompany the manuscript in `provenance.json`.

The physical normal form, orientation lift and quadratic graph are
inherited from §§180–183 and [Continuation I, §§63–65 and
97](MEYEROVITCH_YOUNG_ASSIGNMENT_THRESHOLD_AND_COUPLED_ROTATION_CONTINUATION_I.md).
The full reflected lift does not have a common irrational phase advance
per physical step: if its displacements belonged to $L(\beta+\mathbb Z)$,
the pairs $-1,+1$ and $-p,+p$ would force both $2/L$ and $2p/L$ to be
nonzero integers, contradicting irrationality of $p$. Thus no general
synchronized-translation hypothesis is silently imported. The new
output is this explicit family, its strict uniform margin and its
complete weighted envelope. The offline objective and original question
belong to [Meyerovitch–Young, v1 §4](https://arxiv.org/html/2603.21449v1#S4.E6).
This ordinary proof and exact arithmetic calculation makes no
formal/kernel-verification claim and gives no general resolution of
[Q6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1), of the entire
strict branch in §182, or of arbitrary Bob graphs or Q6.2.

## 追加锚（本行以下为增补区）

## 185. All prices and exact values for the reflected three-matrix family

Keep the actual matrices (184.1), the literal initial row $(0,0)$,
free Bob endpoints and the offline whole-word order of §184. The
restriction on the reward can be removed. The finite calculation below
also separates the two clipping directions; an uncut singleton contact
must be retained even when it is absent from an individual reset seed.

**Theorem 185.1 (The complete finite value formula).**
Let $K=\mathbb Q(\sqrt2)$ in its positive embedding, with
$p,w,t\in K$, $0<p<1$, $p\notin\mathbb Q$, $0<w<1/2$ and $t>0$.
Put

$$
q=1-p,\qquad a=\tfrac12-w,\qquad
\theta_k=\{kp\},\qquad
n=\min\{k\ge1:\theta_k\le2w\}.
\tag{185.1}
$$

The minimum is finite and effectively computable. For exactly the
three physical matrices (184.1), the actual fixed-start value is

$$
\begin{split}
V=\max\Bigg(&\{t-a,\ t/(n+1)\}\ \\
 &\cup\left\{\frac{t-(\theta_k-2w)/2}{k+1}:1\le k<n\right\}\ \\
 &\cup\left\{\frac{t-(1-\theta_k)/2}{k+1}:
       1\le k<n,\ kq>1,\ \theta_k>p\right\}\Bigg).
\end{split}
\tag{185.2}
$$

Every displayed rate has a repeated physical-word realization from
the literal zero row in the limiting sense. A maximizing word has
bounded additive deficit at every horizon. In particular $V\in K$,
$0<V<t=\Lambda_*$, and the actual reachable score graph and
free-terminal score set are infinite. The largest uncut asymptotic
rate, allowing arbitrary real initial difference in $[0,1]$, is
exactly $t/(n+1)$.

*Proof.* The physical maps and gains in §184 remain valid for every
$t>0$. Thus $+$ adds $p$ and $-$ subtracts $q$, followed by clipping
to $[0,1]$; each loses half its clipping distance. The letter $c$
sends $x$ to $1-\min(x,w)$ with gain $t-(x-w)_+/2$. All guards
are closed, and only a strict violation is a reset.

Consider a block of $k$ translations followed by $c$, starting just
after a preceding $c$. Let $x,y$ be those two $c$ inputs, let
$x'=\min(x,w)$, $y'=\min(y,w)$, and let $j$ count the minus
letters among the $k$ translations. If $C$ is the algebraic sum of
their signed clipping corrections, direct displacement gives

$$
x'+y'=s+C-(y-w)_+,\qquad s=1+kp-j.
\tag{185.3}
$$

Indeed the translation segment starts at $1-x'$ and ends at $y$.
Its total clipping distance, plus $(y-w)_+$, is at least
$\operatorname{dist}(s,[0,2w])$, because $x'+y'\in[0,2w]$.
The block therefore has duration $k+1$ and mean gain at most

$$
t-\tfrac12\operatorname{dist}(s,[0,2w]).
\tag{185.4}
$$

For $k=0$ this is $t-a$. For $k\ge n$, its rate is at most
$t/(k+1)\le t/(n+1)$. For $1\le k<n$, one has
$\theta_k>2w$, and $s$ is $\theta_k$ plus an integer. A positive
$s$ has distance at least $\theta_k-2w$; a negative $s$ has
distance at least $1-\theta_k$. The latter case requires
$j\ge\lfloor kp\rfloor+2$. Since $j\le k$, it is possible
only if $kq>1$.

It remains to justify the last restriction in (185.2). If
$\theta_k<p$ and $kq>1$, then
$\theta_{k-1}=\theta_k+q>\theta_k$ and
$\lceil(k-1)q\rceil=\lceil kq\rceil\ge2$. Hence
$(k-1)q>1$. Iterate backwards while the phase is below $p$.
This cannot reach index $1$, where $q<1$; nor can the resulting
phase equal $p$, since irrationality makes that equality possible
only at index $1$. Thus an earlier index $j<k$ has
$\theta_j>p$, $jq>1$, a smaller clipping cost and a smaller
duration. It strictly dominates any positive rate removed this
way. Nonpositive rates cannot maximize, since $t/(n+1)>0$.

Let $R$ denote the right side of (185.2). A word without $c$ has
nonpositive gain. Any other word consists of a nonpositive initial
translation segment, the first $c$ with gain at most $t$, the
blocks just bounded, and a nonpositive terminal translation segment.
Because $R>0$, its total mean gain at length $L$ is at most
$RL+t$. The actual terminal score is $G-|x_L|/2\le G$.
Consequently $M_L\le RL+t$ for the literal game.

Each rate has a physical lower realization. For $t-a$, start the
period $c$ at difference $1-w$; §184 also gives its eventual
constant difference from zero. For the uncut rate, put
$u=\theta_n/2\le w$. Starting just before $c$ at $u$, that
letter sends the difference to $1-u$. Follow $n$ translations
by choosing $+$ below $q$ and $-$ at or above $q$. These are
actual uncut maps, including equality, and their final difference
is $u$. The period has gain $t$ and duration $n+1$.

For a positive-$s$ candidate at $k<n$, start just before $c$ at
$u=\theta_k-w>w$. The $c$ strictly resets to $1-w$ and loses
$(\theta_k-2w)/2$. The next $k$ uncut rotation translations
return to $u$. This realizes exactly its numerator in (185.2).

For a negative-$s$ candidate, start at $u=0$, apply the uncut $c$
to reach $1$, and take $k-1$ uncut rotation translations. The
first is minus and reaches $p$. Since $\theta_k>p$, the phase
after $k-1$ translations is $\theta_{k-1}=\theta_k-p<q$.
A final minus strictly clips to $0$, losing
$(q-(\theta_k-p))/2=(1-\theta_k)/2$. This is an exact physical
cycle from zero, with the negative clipping cost in (185.2).

A virtual input in these constructions need not be reached exactly
from zero. For any fixed word, actual min-plus row propagation is
nonexpansive in the sup norm: monotonicity and common additive
equivariance preserve a bound between two rows. Taking the free
terminal minimum preserves the same bound. Compare the virtual
initial row $(u/2,-u/2)$ with $(0,0)$ and repeat the same physical
period. Their terminal scores differ by at most $|u|/2$, uniformly
in the number of letters. The virtual cycle gains its stated rate
per period. There are only finitely many partial-period gains and
terminal differences, so a maximizing period gives
$M_L\ge RL-C$ for one finite constant $C$ and every horizon.
Together with the upper bound this proves (185.2) and actual
fixed-start attainment.

In an uncut block, (185.3) has $C=0$ and $(y-w)_+=0$, so
$s\in[0,2w]$. Thus $k\ne0$ and $\theta_k\le2w$:
successive uncut $c$ letters have at least $n$ intervening
translations. Only $c$ pays positive uncut gain. Counting those
letters bounds every uncut asymptotic rate by $t/(n+1)$, and
the displayed cycle attains it, including $\theta_n=2w$.

The cap calculation (184.4) does not use $t>1-2w$, and gives
$\Lambda_*=t$ here. Every candidate except $t-a$ has duration
at least two and numerator at most $t$; also $a>0$. Hence
$0<V<t$. The exact zero-start rotation (184.5) is unchanged,
so actual reachability and the free-terminal score set remain
infinite. Density of this irrational rotation proves finiteness
of $n$; exact field comparisons and floors make its search
effective. $\square$

For $t>1-2w=2a$, one has $t-a>t/2$, and (185.2) recovers
Theorem 184.1. If $p\le2w$, then $n=1$ and the formula is simply
$V=\max\{t/2,t-a\}$ for every positive reward. The finite
formula is for this literal three-matrix family, not for arbitrary
complete two-state games in Q6.1.

**Theorem 185.2 (Seed-dependent first-reset envelopes at every price).**
Let $Y=\{0,1,1-w\}$ be the genuine strict-reset seeds of §184,
and put $\mathcal L=\mathbb Z+\mathbb Zp$. For $A\in Y$, define

$$
n_A=\begin{cases}
\min\{k\ge1:\theta_k<2w\},&
 A\in\{0,1\},\ \theta_n=2w,\ w\notin\mathcal L,\\
n,&\text{otherwise},
\end{cases}
\qquad v_A=\frac{t}{n_A+1}.
\tag{185.5}
$$

Then $v_A$ is the largest recurrent entirely uncut rate accessible
from $A$ by an entirely uncut word. For a real price $z$, define
$E_z(A,B)$ exactly as in §184, with true additive mean gain $G$,
duration $L$ including the final strict reset, and excess $G-zL$.
For every $B\in Y$,

$$
E_z(A,B)=+\infty\quad(z<v_A),
\qquad E_z(A,B)\text{ is finite and attained}\quad(z\ge v_A).
\tag{185.6}
$$

For $z\in K$, every finite entry is in $K$ and is computable by
a terminating exact finite enumeration. More explicitly, find one
first-reset witness from $A$ to each $B$ and let $W$ be the least
of their excesses at price $z$. If $z>v_A$, it suffices to enumerate
through duration

$$
D_A(z)=\left\lfloor\frac{2n_Av_A-W}{z-v_A}\right\rfloor.
\tag{185.7}
$$

At $z=v_A$, put

$$
K_A=\left\lfloor2n_A-W/v_A\right\rfloor\ge0,\qquad
D_A=(2K_A+1)(n_A+1)+K_A+2.
\tag{185.8}
$$

Enumeration through $D_A$ gives the complete critical envelope.
Here the bound is on exact representatives: unreduced critical
returns can have arbitrarily large duration.

*Proof.* Every ordered pair has a first-reset return. From any seed,
the entirely uncut translation rotation visits each nonempty open
exit domain $x<q$, $x>q$, $x>w$. A final minus, plus or $c$,
respectively, then strictly resets to $0$, $1$ or $1-w$. At
initial difference $1$, begin with the uncut minus; subsequent
rotation is the usual one. All these searches terminate by density.

The only extra obstruction in (185.5) is a genuine singleton.
Every entirely uncut state from $0$ or $1$ belongs modulo one
to $\mathcal L$: translations add $p$ modulo one and $c$
reflects the phase. If $\theta_n=2w$, an uncut inter-$c$ block
of length $n+1$ requires both $c$ inputs to be $w$, by
(185.3). When $w\notin\mathcal L$ this block is absent from
these two seed orbits. All smaller indices fail globally, and
no other index has phase $2w$, by irrationality. Hence every
inter-$c$ translation count from that seed is at least $n_A$.
In all other cases the count is at least $n$ as before.

These lower bounds are attained recurrently. If
$\theta_{n_A}<2w$, the feasible $c$-input interval

$$
[0,w]\cap[\theta_{n_A}-w,\theta_{n_A}]
\tag{185.9}
$$

has nonempty interior. Reach its interior by the uncut rotation
from $A$. One $c$ followed by $n_A$ uncut translations maps the
input $u$ to $\theta_{n_A}-u$, again in the same interval.
Two such blocks return exactly to $u$, with gain $2t$ and
duration $2(n_A+1)$.

If $\theta_n=2w$ and $A=1-w$, the $n$ translations followed
by $c$ return exactly to $A$, through the closed contact $w$.
If instead $A\in\{0,1\}$ and $w\in\mathcal L$, write
$w\equiv mp\pmod1$ with $m\in\mathbb Z$. For $m\ge0$
the forward rotation reaches $w$; here $m=0$ is impossible
since $0<w<1/2$. For $m<0$, choose $j>|m|$ with
$\{jp\}\in(0,w)$. Reach that phase, use the uncut $c$ to
reflect its index to $-j$, and take $j+m$ forward translations
to reach $w$. From $w$ the minimal block is recurrent. This
also supplies an effective finite witness. Membership in
$\mathcal L$ is decidable without an infinite search: if
$p=a+b\sqrt2$, $w=c+d\sqrt2$, $b\ne0$, the only possible
coefficient is $m=d/b$, and one tests $m\in\mathbb Z$ and
$c-ma\in\mathbb Z$ exactly.

In fact, for the first index $n$ in (185.1), equality
$\theta_n=2w$ already forces $w\notin\mathcal L$. Otherwise
the same coefficient comparison would make both $n$ and
$\lfloor np\rfloor$ even, and then
$\theta_{n/2}=w<2w$ would contradict minimality of $n$.
Thus (185.5) retains the explicit orbit-membership criterion,
while every first-hit closed contact in this family has the
exceptional threshold for seeds $0$ and $1$.

For the upper rate and the cutoff, consider any entirely uncut
prefix from $A$ containing $m\ge1$ letters $c$. Write $k_0,k_m$
for the initial and terminal translation counts, and $k_i\ge n_A$
for the $m-1$ internal counts. Set

$$
h=k_0+k_m+\sum_{i=1}^{m-1}(k_i-n_A)\ge0.
$$

The prefix has exact gain $mt$, length
$(m-1)(n_A+1)+1+h$, and excess at $v_A$ equal to
$n_Av_A-v_Ah$. For a prefix with no $c$, set $h=L-1$,
where $L$ includes the final reset; its gain is zero. In
either case the last reset has gain at most $t$, and therefore

$$
G-v_AL\le2n_Av_A-v_Ah\le2n_Av_A.
\tag{185.10}
$$

The same prefix count bounds every uncut asymptotic rate by $v_A$.
The recurrent constructions prove equality. If $z<v_A$, repeat
the accessible positive-excess uncut cycle arbitrarily often,
then follow a fixed uncut rotation connector to a strict exit for
the chosen $B$. This proves divergence for every target. If
$z>v_A$, (185.10) gives
$G-zL\le2n_Av_A-(z-v_A)L$. All durations beyond (185.7)
have excess below $W$, proving the asserted finite cutoff.

At $z=v_A$, any competitor with excess at least $W$ has
$h\le K_A$ by (185.10). We must still remove arbitrarily many
minimal internal blocks. Start such a block just after $c$ at
difference $x\in[1-w,1]$. Its $n_A$ translations end at the
next $c$ input in $[0,w]$. Modulo one this is
$x+\theta_{n_A}$, and its only possible representative in
$[0,w]$ is $x+\theta_{n_A}-1$: the lower bound
$x\ge1-w>w$ excludes an unwrapped input, and
$x+\theta_{n_A}<2$ excludes another wrap. At a wrap contact
the required input is literally $0$, not $1$. Thus the block,
including its final uncut $c$, acts on its actual feasible
domain as

$$
T(x)=2-\theta_{n_A}-x,
\qquad G_{\rm block}=t,
\qquad G_{\rm block}-v_A(n_A+1)=0.
\tag{185.11}
$$

Two successive minimal internal blocks therefore return the exact
actual difference to $x$. Delete those actual letters. The prior
prefix, all future guards, the last strict reset, its target seed
and the centered gain are unchanged. No periodicity assertion
about the whole irrational orbit is being used.

There are at most $K_A$ longer internal blocks, since each spends
at least one unit of $h$. In each run of minimal blocks delete
pairs until at most one remains. There are at most $K_A+1$ such
runs. The remaining internal blocks number at most $2K_A+1$;
their total excess translation count, together with $k_0+k_m$,
is at most $K_A$. Including the first uncut $c$ and final reset
gives duration at most (185.8). The no-$c$ case has
$L=h+1\le K_A+1$ and already satisfies that bound.

Every return below $W$ is irrelevant, since each target already
has a witness at least $W$. Every other return has an equal-excess
representative within the finite bound. The recurrence (184.8),
with price $z$ in place of $r$, now computes every entry exactly:
use closed guards in the prefix and a strict test only for the
last edge. Its maximum is attained. All operations are in $K$
when $z\in K$. $\square$

**Corollary 185.3 (Negative clipping and an isolated critical contact).**
For $p=\sqrt2/3$, $w=1/20$, $t=1/5$, the first return index in
(185.1) is $n=15$, and

$$
V=\frac{\sqrt2}{9}-\frac1{10}>\frac1{80}
 =\frac{t}{n+1}.
\tag{185.12}
$$

The maximizing candidate is the negative one at $k=2$.
The literal period `c--` follows $0,1,p,0$: the last minus
strictly clips by $1-2p>0$. Its gain is
$t-(1-2p)/2=p-3/10$, giving (185.12). Exact comparison of
all entries in (185.2) verifies the maximum; the replay also
constructs a physical attaining period for every positive and
negative candidate, as well as the uncut candidate.

For the closed-contact example, take

$$
p=\frac{\sqrt2-1}{2},\qquad w=p/2,\qquad t=\frac15,
\qquad s=1-w.
\tag{185.13}
$$

Here $n=1$, $\theta_1=2w$, and $w\notin\mathcal L$ because
its coefficient of $p$ would have to be $1/2$. The first strict
index is $5$, so

$$
n_0=n_1=5,\quad n_s=1,\qquad
v_0=v_1=\frac1{30},\quad v_s=\frac1{10},\quad
V=\frac1{10}.
\tag{185.14}
$$

The uncut period `c-` at input $w$ and the uncut period `-c`
at input $s$ both pass through the exact singleton $w$. From
zero, `c-c-` reaches $w$ with one strict reset, after which
`c-` is uncut. Thus the singleton obstruction concerns uncut
accessibility from an individual seed, and does not remove the
actual zero-start value in (185.14).

For an explicit entirely uncut tail from $0$ or $1$, the forward
rotation first enters the interior of (185.9), with $n_A=5$,
at input $u=(29\sqrt2-41)/2=29p-6$. The respective
connectors are `++++-++++-++++-++++-++++-+++-` and
`-+++-++++-++++-++++-++++-+++-`. At $u$, the period
`c-+++-c-+++-` has gain $2/5$, duration $12$ and rate $1/30$.
The seed $s$ already has its rate-$1/10$ period `-c`.

In the following table the price depends on the source row:
the row for $A$ gives $E_{v_A}(A,B)$. Every entry includes an
attaining first-reset word; all preceding letters are uncut.

| Source $A$; price $v_A$ | Target $0$ | Target $1$ | Target $s$ |
| --- | --- | --- | --- |
| $0$; $1/30$ | $2p-7/15$; `c-++-` | $2p-11/30$; `c-+++-c+` | $9p/4-1/5$; `c-+++-c-c` |
| $1$; $1/30$ | $2p-19/30$; `-++-` | $2p-8/15$; `-+++-c+` | $9p/4-11/30$; `-+++-c-c` |
| $s$; $1/10$ | $9p/4-1$; `-+++-` | $-p/4-1/10$; `+` | $-p/2-1/10$; `-+c` |

Witnesses through duration eight have respective least excesses
$W_0=2p-7/15$, $W_1=2p-19/30$, $W_s=9p/4-1$.
Formula (185.8) gives $K_A=11,16,7$ and complete representative
duration bounds $151,216,39$, respectively. Exact recurrence
through these bounds gives the table. The displayed maximizing
return from $0$ to $s$ has duration nine; the duration-eight
witness is used only to establish its lower floor $W_0$.

At the common virtual critical price $z=t/2=1/10$, the full
nine-entry envelope is instead

| Source $A$ | Target $0$ | Target $1$ | Target $s$ |
| --- | --- | --- | --- |
| $0$ | $2p-4/5$; `c-++-` | $-p/2$; `c+` | $1/10-p/4$; `c-c` |
| $1$ | $2p-9/10$; `-++-` | $-p/2-1/10$; `+` | $-p/4$; `-c` |
| $s$ | $9p/4-1$; `-+++-` | $-p/4-1/10$; `+` | $-p/2-1/10$; `-+c` |

For the first two rows, (185.7) gives complete duration cutoffs
$10,12$ using the duration-eight witness floors
$2p-4/5$, $2p-9/10$. The final row uses the critical
representative bound $39$. At the lower price $z=1/30$, the
first two source rows remain the finite critical rows above,
whereas $E_{1/30}(s,B)=+\infty$ for every target $B$.
This is a seed-dependent divergence threshold, not merely a
difference between finite envelope entries. $\square$

The local source for this extension is `../q61-owner-all-prices.txt`,
audited against the established §184 at read-only Theory commit
`626389f5459cfcad21da74083523389a33c36d7d`. The prior local
`../../finite-coherent-wu-ridge-game-20261209/q61/independent-proof.txt`,
§§11–12, supplies the narrower critical example and its shorter
special-purpose bound; it is preserved. The present `exact-replay.py`
reuses the quadratic-field arithmetic prelude from that directory's
`exact-replay.py`, with its source hash recorded in
`exact-replay-result.json`. The new replay uses rational pairs and
exact sign comparisons throughout. For each example it checks
363 physical Alice words against 18,660 complete Bob paths through
horizon five, actual matrix propagation against the difference/gain
maps, and all listed candidate periods. At the isolated contact it
also checks the accessible uncut tails, both complete envelopes,
and exact state and centered-gain preservation under deletion on
sampled uncut prefixes. These finite checks corroborate the ordinary
proofs; all-duration completeness follows from (185.7)–(185.11).
No formal or kernel verification is asserted.

The compact physical dynamics, orientation cap, infinite zero-start
rotation and finite recurrence are inherited from §§180–184. The
added steps are the all-reward finite formula, its two physical
clipping realizations, the seed-dependent singleton obstruction,
and exact critical-price deletion without a strict uncut-rate gap.
The external game and question belong to
[Meyerovitch–Young, v1 §4](https://arxiv.org/html/2603.21449v1#S4.E6)
and [Q6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1).
This settles the stated literal family over $K$; it does not give
exact recovery or field membership for general Q6.1, arbitrary Bob
graphs, or Q6.2.

## 追加锚（本行以下为增补区）

## 186. Controller-closed critical returns and the transition tight graph

Restrict the reflected family of §§184–185 to
$K=\mathbb Q(\sqrt2)$ in its positive embedding and

$$
p,w,t\in K,\qquad 0<p\le w<\tfrac12,\qquad
p\notin\mathbb Q,\qquad
q=1-p,\quad b=1-w,\quad a=\tfrac12-w,\quad
0<t\le2a,\quad v=t/2.
\tag{186.1}
$$

Let Alice have any finite primitive directed multigraph with $N$
vertices and a prescribed initial vertex. Each actual edge, retaining
its identity and endpoints, carries one of the duration-one matrices

$$
Q_+=\begin{pmatrix}p/2&-p/2\\1-p/2&-p/2\end{pmatrix},\qquad
Q_-=\begin{pmatrix}-q/2&-q/2\\1-q/2&q/2\end{pmatrix},\qquad
Q_c=\begin{pmatrix}t+1/2&t-1/2\\t+1/2&t-1/2+w\end{pmatrix}.
\tag{186.2}
$$

Bob has both vertices and all four transitions. Alice first chooses
the complete legal edge word; Bob then minimizes over complete
responding paths with both endpoints free. Starting from the literal
row $A=(0,0)$, propagate $A'_j=\min_i(A_i+Q_e(i,j))$.
Writing $x=A_0-A_1$ and $m=(A_0+A_1)/2$, the terminal payoff is
$F=m-|x|/2$. This row recursion evaluates that whole-word offline
minimum, with no intermediate restart. Write $M_L$ for the maximum
of $F$ over the legal $L$-edge words from the prescribed Alice
vertex, and use the inherited value $V=\lim_{L\to\infty}M_L/L$.
Put $X=[0,1]$. The physical
updates $x'=f_e(x)$ and $m'=m+g_e(x)$ are

$$
\begin{array}{c|c|c|c}
e&\text{closed uncut guard}&f_e(x)&g_e(x)\\ \hline
+&[0,q]&\operatorname{clip}_{[0,q]}(x)+p&-(x-q)_+/2\\
-&[q,1]&\operatorname{clip}_{[q,1]}(x)-q&-(q-x)_+/2\\
c&[0,w]&1-\operatorname{clip}_{[0,w]}(x)&t-(x-w)_+/2
\end{array}
\tag{186.3}
$$

These matrices act on every input in $X$. A guard specifies absence
of clipping, not legal availability of the controller edge. Equality
at a guard endpoint is uncut; only a strict violation is a reset.
The respective strict-reset outputs are $1,0,b$.

**Theorem 186.1 (Width-four deletion and attained first-reset entries).**
Define the bounded ramp

$$
J(x)=\frac{t}{4a}\operatorname{clip}_{[0,2a]}(x-w).
\tag{186.4}
$$

For named source and target states $A=(u,\alpha)$ and $B=(z,\beta)$,
with their fixed controller vertices and $\alpha,\beta\in\{0,1,b\}$,
let $E_v(A,B)$ be the supremum of $G-vL$ over nonempty legal words
from $A$ to $B$ that are uncut before their last edge and strictly
reset on that edge. Here $G$ is the sum of the actual mean increments,
and $L$ includes the last edge. An infeasible entry is $-\infty$.
For any nonempty collection of feasible entries, supply one actual
witness per entry and set

$$
Z_0=\min_{\text{supplied witnesses }A\to B}
       \{G-vL+J(\alpha)-J(\beta)\},\qquad
D=4N\left(\left\lfloor\frac{-Z_0}{v}\right\rfloor+1\right).
\tag{186.5}
$$

Every such entry is an attained element of $K$, obtained by enumerating
the actual first-reset words of duration at most $D$. Alternatively,
feasibility and witnesses can be obtained from the exact marked-start
reachability construction of §183, retaining an uncut prefix and the
required strict final edge. The source phase and controller vertex
are fixed throughout this computation.

*Proof.* The ramp is nondecreasing, has range $[0,v]$, and is
$1/2$-Lipschitz. For translations $g_e\le0$, while
$v+J(f_e(x))-J(x)\ge0$. An uncut $c$ takes $J$ from $0$ to $v$
and gains $t=2v$. For $x>w$, its gain is
$t-(x-w)/2\le t-J(x)$ and its output is $b$. Thus on every
physical branch

$$
\ell_e(x):=v+J(f_e(x))-J(x)-g_e(x)\ge0.
\tag{186.6}
$$

On an uncut minus, $x\ge q\ge b$ and $f_-(x)\le p\le w$,
so $\ell_-=0$. An uncut $c$ also has zero loss. On an uncut
plus, monotonicity gives $\ell_+\ge v$. In the uncut prefix,
therefore, only plus edges need be counted as separated steps.
Between them, the labels alternate $c,-$: an uncut $c$ outputs
at least $b>w$, and an uncut minus outputs at most $p<q$.
The exact four-step identities, with all contacts retained, are

$$
(c,-,c,-):x\longmapsto x\quad(0\le x\le p),\qquad
(-,c,-,c):x\longmapsto x\quad(q\le x\le1).
\tag{186.7}
$$

Indeed $c,-$ is the reflection $x\mapsto p-x$ on its feasible
domain, and $-,c$ is $x\mapsto1+q-x$. For a fixed starting letter,
the feasible prefix maps depend only on length modulo four,
giving four registers. Every feasible alternating
run of at least four edges therefore returns its projective input
after four edges. In a run of length at least $4N$, the $N+1$
positions at times $0,4,\ldots,4N$ have the same projective value.
Two have the same controller vertex. Delete the intervening actual
controller-closed subword. Its centered gain is zero, since tightness
telescopes and both the phase and controller vertex return. The
remaining edge sequence is legal, and every subsequent input, guard
test and mean increment is unchanged. Repetition shortens each
alternating run to at most $4N-1$ edges. This is the width-four
register argument; equality of labels alone does not authorize a cut.

For a complete return, write

$$
Z=G-vL+J(\alpha)-J(\beta)=-\sum_{j=1}^{L}\ell_{e_j}(x_{j-1}).
\tag{186.8}
$$

The final strict reset has nonnegative loss, including at $t=2a$.
If the prefix has $k$ plus edges, $Z\le-kv$. Any contender with
$Z\ge Z_0$ consequently has $k\le\lfloor-Z_0/v\rfloor$.
Reduce its $k+1$ alternating runs as above, leaving these plus
edges and the final strict reset in place. The resulting duration is
at most

$$
k+(k+1)(4N-1)+1=4N(k+1)\le D.
\tag{186.9}
$$

Its exact centered gain and endpoints are unchanged. Returns with
$Z<Z_0$ cannot beat their entry's supplied witness. Thus the finite
enumeration gives the full supremum, including a representative of
each witness; its gains lie in $K$.

For feasibility, use a pre-exit copy of §183's marked reachability
graph with only uncut edges. For each possible actual last-edge
identity, allow passage to a terminal copy only on its strict exit
domain and only when its output and target vertex equal $B$.
Start at the named state $A$. This is the same finite-track
reachability construction with closed prefix guards and a strict
final comparison. Once feasibility is known, ordinary word
enumeration finds a witness. Primitivity alone asserts neither
first-reset feasibility nor this weighted optimization.

For a concrete controller check, take
$p=(\sqrt2-1)/2$, $w=2/5$, $t=3/20$. On vertices modulo $3$,
let every $c$ and minus edge advance by one and put a plus loop at
each vertex. This controller is primitive. Starting at vertex $0$
and phase $0$, the word $(c,-)^6$ has length $12$, gain $12v$,
and returns both vertex and phase. Its phase trace repeats
$0,1,p,q,0$. Four edges return the phase but end at vertex $1$,
so deleting them would break controller incidence. Twelve is the
first positive multiple of four that closes this controller.
In the first-reset word $(c,-)^6,-$, deleting all twelve leaves
the single minus edge, with the same source, target $(1,0)$ and
centered gain $-q/2-v$. $\square$

**Theorem 186.2 (Equality or an explicit strict gap, including the transition).**
Form the finite directed tight graph with vertices

$$
(u,s),\qquad u\in V(\mathcal A),\qquad
s\in S:=\{0,p/2,p,b,q,1-p/2,1\},
\tag{186.10}
$$

identifying equal phases. For each actual Alice edge $e:u\to z$,
include $(u,s)\to(z,f_e(s))$ precisely when $\ell_e(s)=0$.
Then the literal prescribed-start value satisfies

$$
V=v\quad\Longleftrightarrow\quad
\text{this finite graph has a directed cycle}.
\tag{186.11}
$$

On equality, a cycle and a finite legal controller connector give
one predetermined physical word with bounded additive deficit at
every horizon from the actual zero row. If the graph is acyclic,
put $H=9N+1$. There is an explicitly computable $\lambda\in K$,
$\lambda>0$, such that

$$
V\le v-\lambda/H.
\tag{186.12}
$$

*Proof.* Directly from (186.3)–(186.6), the full-domain tight tests are

$$
\begin{array}{c|c}
e&\ell_e(x)=0\\ \hline
-&x\ge q\\
+&\text{never}\\
c&x\le w\quad(t<2a),\qquad x\le b\quad(t=2a).
\end{array}
\tag{186.13}
$$

For a strict minus the loss is
$v-J(x)+(q-x)/2>0$. A plus has loss at least $v$ on every
input. For $c$ at $x>w$ the loss is $(x-w)/2-J(x)$: it is
positive when $t<2a$, and at $t=2a$ it vanishes exactly up to
$b$. In particular a tight move need not be uncut at the transition.
Every tight minus outputs at most $p<q$, so two minuses cannot be
consecutive. Below the transition there is no tight $cc$. At the
transition, the first $c$ outputs at least $b$, whereas the next
tight $c$ requires input at most $b$. Hence the phase between any
two consecutive tight $c$ edges is exactly $b$.

The set $S$ is closed under all available tight maps, for both
prices, also when $p=w$. Its low phases obey
$c(0)=1$, $c(p/2)=1-p/2$, $c(p)=q$. The only additional tight
$c$ input in $S$ is $b$ at the transition, with $c(b)=b$;
$q$ is also such an input only when $q=b$. The possible tight
minuses send $q,1-p/2,1$ to $0,p/2,p$, respectively. A minus
from $b$ can be tight only when $b=q$, and then sends it to $0$.
There are no tight pluses. These statements also cover the
coinciding phases at $p=w$.

An infinite tight controller word without $cc$ alternates. Its
same sequence of actual edges is realized on the virtual two-cycle
$p/2\xrightarrow{c}1-p/2\xrightarrow{-}p/2$, with the
appropriate initial phase for its first letter. This preserves
every controller vertex, not just the labels. If a tight word
contains $cc$, its tail starting between the first such pair
starts at $b\in S$ and stays in the finite graph. Thus every
infinite tight controller word implies a directed cycle there;
conversely any graph cycle is a physical tight virtual period.

The inequality (186.6) and $J(x)\le x/2$, $J(0)=0$, give
$F\le vL$ from zero, hence $V\le v$. For a tight graph cycle,
the projective input returns and its mean gain is $v$ times its
duration. Use a fixed legal connector from the prescribed Alice
vertex to its controller vertex, which exists by primitivity.
After that connector compare the actual row with the virtual row
$(s/2,-s/2)$ for the cycle phase $s$. For every finite physical
suffix $u$, min-plus monotonicity and common additive equivariance
give

$$
\|T_u(A)-T_u(C)\|_\infty\le\|A-C\|_\infty.
\tag{186.14}
$$

The terminal minimum has the same bound. Along repetitions of the
virtual period, $G-vL=J(x_L)-J(s)$; both this term and the terminal
correction are bounded, including partial periods. The connector
and (186.14) therefore give $F_L\ge vL-C$ with one finite $C$
at every horizon. The actual suffix need not remain tight. This
proves equality and the asserted literal realization.

Suppose now the finite graph is acyclic. An alternating controller
run of length $2N$ would, on the displayed two-cycle, repeat a
state among its $2N$ controller–phase states and give a directed
cycle. Thus no alternating tight run has that length. If a tight
word has a first $cc$, its prefix ending at the first $c$ is
alternating, of length less than $2N$. The suffix starting at the
intermediate phase $b$ is a path in the acyclic graph, of length
less than $7N$. Without $cc$ the entire word is alternating.
Consequently no all-tight word of length $H=9N+1$ is possible
from any controller vertex or any initial phase in $X$.

For each legal $H$-edge word $u=e_1\cdots e_H$, let

$$
L_u(x)=\sum_{j=1}^{H}\ell_{e_j}(x_{j-1}),\qquad
x_0=x,\quad x_j=f_{e_j}(x_{j-1}),\qquad
\lambda=\min_{u}\min_{0\le x\le1}L_u(x),
\tag{186.15}
$$

where the finite outer minimum includes every controller start
vertex. Each $L_u$ is continuous, nonnegative and piecewise affine
over $K$. It has no zero, since a zero sum would make every edge
tight. Its minimum is therefore positive. Subdivide at the
breakpoints of the physical maps, the ramp and their successive
compositions. All subdivision points are in $K$; evaluation at
these points, including $0,1$, gives each minimum and hence the
explicit positive number $\lambda\in K$. Summing the bound over
consecutive $H$-edge blocks, and using nonnegativity on the
remaining edges, yields

$$
F_L\le vL-\lambda\lfloor L/H\rfloor.
\tag{186.16}
$$

Division by $L$ proves (186.12), and completes both alternatives.
$\square$

**Proposition 186.3 (A mixed boundary cycle that both simpler tests miss).**
At $p=w$ and $t=2a$, take a simple directed five-cycle whose
successive actual edge labels are $-,c,-,c,c$, and add a plus
loop at each vertex. This is a primitive controller with $V=v$,
although it has neither an alternating tight controller cycle
nor a $c$-only controller cycle. The same five-cycle construction
has $V<v$ when $w>p$, or when $t<2a$.

*Proof.* At the stated contact $b=q$. Starting at phase $b$, the
five successive edges give the exact tight virtual cycle

$$
b\xrightarrow{-}0\xrightarrow{c}1\xrightarrow{-}p
 \xrightarrow{c}b\xrightarrow{c}b.
\tag{186.17}
$$

The first four edges are uncut, including the contacts $b=q$
and $p=w$; their gain is $2t=4v$. The last $c$ is a strict
reset at $b>w$ but is tight, with gain $t-a=v$. Thus the whole
period gains $5v$. From phase zero at that same controller vertex,
one lap of this very word ends at $b$ as well, with only a finite
initial deficit. This also directly realizes its limiting rate
from the literal row; any prescribed controller start is covered
by Theorem 186.2.

All plus edges have positive loss. Every infinite word avoiding
them must follow the five-cycle, which contains both minus edges
and consecutive $c$ edges on every lap. Hence it supplies neither
of the two simpler kinds of cycle. If $w>p$, any hypothetical
tight repetition has phase $b$ between its consecutive $c$ edges
and again after the second $c$; the following minus cannot be
tight because $b<q$. If $t<2a$, the $cc$ itself cannot be tight.
There is consequently no tight graph cycle in either case, and
Theorem 186.2 gives the strict gap.

For comparison, the superficially shorter three-cycle with labels
$c,c,-$ and plus loops does not work, even at $p=w$, $t=2a$.
Its proposed tight repetition from $p$ gives
$p\to b\to b\to0$. The next lap starts $0\to1$, where the
following $c$ is not tight. More generally a tight $cc$ forces
its intermediate phase to $b$, after which the same obstruction
occurs, so choosing another initial phase cannot repair it. The
four-edge word $-,c,-,c$ in (186.17) already returns $b$ to $b$;
the fifth $c$ uses the transition's additional tight move to
produce the required mixed controller cycle. $\square$

**Theorem 186.4 (Critical-price control for every irrational step).**
For the same matrices and arbitrary finite primitive Alice controller, allow
any irrational $0<p<1$ in $K$, independently of $0<w<1/2$. Keep
$0<t\le1-2w$, $v=t/2$, $q=1-p$, $b=1-w$, $a=1/2-w$ and the same potential
$J$. The equality $V=v$ is decidable by a graph of at most $7N$ actual
phase and controller pairs. A cycle gives a legal attaining periodic suffix
from the specified fixed start. An acyclic graph gives a computable strict
gap. Every feasible first-reset envelope entry at $v$ is attained. With
adjusted witness floor $Z_0$ and $K_0=\lfloor-Z_0/v\rfloor$, a complete
cutoff for representatives is $(4N+1)K_0+4N$. If $p\le1/2$ the cutoff
improves to $4N(K_0+1)$.

*Proof.* The full-domain potential inequality uses the monotonicity and range
of $J$ for the translations and its $1/2$-Lipschitz bound for $c$. It holds
throughout the extended parameter range. Set $l=\max(0,p-w)$ and
$u=\min(p,w)$. Plus is never tight. A minus is tight precisely at inputs
in $q+[l,u]$, since equality requires an uncut step with $J$ dropping
from $v$ to zero. The tight $c$ inputs are $x\le w$ for $t<2a$ and $x\le b$
for $t=2a$, by comparing $J(x)$ with $(x-w)/2$ on the clipping branch.

If $p\le2w$, then $l\le u$ and $l+u=p$. The low band $[l,u]$ and high
band $q+[l,u]=[1-u,1-l]$ are interchanged by the two alternating uncut
letters. The phase set
$$
 S=\{b,l,u,q+l,q+u,p/2,1-p/2\}
$$
is closed under all available tight transitions. Indeed the three low
phases are reflected into the three high phases. A tight minus maps
each of those high phases into the corresponding low phase. Tight $c$
on the high side is available only at $b$ in the transition case and
fixes $b$. If $b$ admits a tight minus, then $b=q+l$ and that step
outputs $l$. If $p>2w$ the tight minus domain is empty and take $S=\{b\}$.

Two tight minuses cannot be consecutive, since the first outputs a phase
with $J=0$ and the second requires $J=v$. Consecutive tight $c$ letters
force their intermediate phase to equal $b$. An infinite tight word
therefore either has a suffix in $S$ from a consecutive $c$ pair, or
alternates forever. The alternating case requires $p\le2w$ and is realized
on the two phases $p/2,1-p/2$ with the original controller path. Thus
infinite tight words give cycles in the controller product with $S$.
The converse is immediate from the physical tight transitions. The
nonexpansive min-plus transfer to the literal zero row gives rate $v$
with bounded deficit. In the acyclic case an alternating prefix has
length less than $2N$, and the remaining suffix after the first member
of a consecutive $c$ pair has length less than $7N$. Consequently
$9N+1$ edges cannot be all tight from any phase. The exact
piecewise-affine minimum over that horizon gives the strict gap by
block summation.

For the cutoff, write a feasible first-reset return's adjusted excess
as $Z=G-vL+J(A)-J(B)$. The quantity $-Z$ is a sum of nonnegative losses.
Each uncut plus costs at least $v$. Two consecutive uncut minuses
together cost at least $v$, since both have zero gain and the combined
change in $J$ is at least $-v$. Scan the uncut prefix from left to right,
taking a plus or a disjoint pair of adjacent minuses as a separator.
The remaining contiguous runs alternate $c$ and minus, since a pair
of uncut $c$ letters is impossible. A contender with $Z\ge Z_0$ has at
most $K_0$ separators, each of length at most two.

Every four-letter alternating uncut block returns the literal phase
and gains $2t=4v$, even if the individual steps are not tight. As before,
$N+1$ positions four apart give a legal deletion between two equal
controller states at the same physical phase. Reduce every alternating
run to at most $4N-1$ edges. The original final strict reset is retained,
as are its exact pre-reset phase and the centered gain. The total
duration is at most $2K_0+(K_0+1)(4N-1)+1=(4N+1)K_0+4N$.
When $p\le1/2$ there cannot be two consecutive uncut minuses, so all
separators have length one and the shorter bound follows. The same
exact feasibility check and finite enumeration give the entries over
$K$. $\square$

The ramp, width-four identities and controller-closed return
deletion are from *Exact critical returns, finite-order tight
deletion, and literal Bellman values* (9 December 2026), §§2–5,
including its three-vertex replay. The seven-point closure and
mixed five-cycle above extend that proof's strict-price equality
test to the transition. Theorem 186.4 broadens the allowed translation
steps and uses two successive minus letters to bound the number of
separators once long minus runs become feasible. The physical convention and row comparison
are inherited from §§180–185; exact marked reachability is §183.
The external offline game and Question 6.1 are due to
[Meyerovitch and Young, v1 §4](https://arxiv.org/html/2603.21449v1#S4.E6).
An accompanying exact rational-pair replay checks the closed phase
maps, controller incidence and the displayed finite examples.
The ordinary proofs establish the all-duration statements; no
formal or kernel verification is asserted. This section decides
equality to $t/2$ and computes its first-reset envelopes for the
stated family; it does not compute every lower value on the
strict branch or settle general Q6.1.

## 追加锚（本行以下为增补区）

## 187. Exact reflected subcap values with and without periodic attainment

Use the same complete two-state Bob matrices $Q_+,Q_-,Q_c$ and physical maps
of §§184–186. Put $K=\mathbb Q(\sqrt2)$ in its positive embedding, take
$p,w,t\in K$ with $p$ irrational, $0<p<1$, $0<w<1/2$, $t>0$, and set
$q=1-p$, $b_0=1-w$, $a_0=1/2-w$. Alice chooses the whole legal edge word
and Bob minimizes over complete paths with free endpoints. The initial
Bob row is $(0,0)$. Let $V$ be the limiting value and $U$ the limiting
maximal entirely uncut gain rate over all virtual initial phases and
controller vertices. A contact is uncut. A strict clipping step fixes the
output phase while retaining the accumulated score.

A fixed physical word acts on every finite Bob row. If $A$ and $B$ are
two such rows, order preservation and common additive equivariance give
$\|T_u(A)-T_u(B)\|_\infty\le\|A-B\|_\infty$ for every word $u$.
The terminal minimum has the same Lipschitz constant. A bounded
controller connector followed by a fixed reference word therefore
transfers its asymptotic score to the prescribed literal start, with
an additive difference bounded at every horizon. We use this existing
transfer from §186.

**Proposition 187.1 (Closed thresholds above the true uncut rate).**
Use the finite reset profiles of Theorem 37.1 with exact effective
finite-horizon tests of uncut feasibility and gain. For a supplied
threshold $z\in K$ with $z>U$, the existing duration argument also decides
$V\le z$ when exact recovery of $V$ on the equality branch $V=U$ is
unavailable. Given the finite uncut envelope $G_{\rm uncut}(n)\le bn+C_u$
with $b<z$, let $B$ bound a single reset gain, $M$ count the marked
profiles, and $C=\max(0,C_u+B-b)$. It suffices to test simple reset cycles
of total physical duration at most $\lceil MC/(z-b)\rceil$.

*Proof.* Such an envelope is found by finite blocking because the exact
all-phase uncut maxima are subadditive. If some horizon admits no uncut
word, the remaining feasible lengths are bounded and give the envelope
for any $b<z$. A first-reset return of duration $L$ has centered gain
at most $C-(z-b)L$. Any simple cycle with positive centered gain has
at most $M$ returns and total duration less than $MC/(z-b)$. A detected
positive cycle transfers its rate by repeating its original word. If
none is detected, every simple cycle has nonpositive centered gain.
Erasing reset cycles leaves at most $M-1$ middle returns, an initial
first-reset piece, and a final uncut suffix, all with upper bounded
centered gain. Literality of the final minimum adds a bounded endpoint
term. Hence $V\le z$, including equality. This is the threshold form
of the cutoff from
[Theorem 37.1](MEYEROVITCH_YOUNG_ASSIGNMENT_THRESHOLD_AND_COUPLED_ROTATION.md#37-duration-aware-reset-cycles-and-logarithmic-return-gains).
$\square$

**Theorem 187.2 (A primitive phase diagram across the true uncut gap).**
For any integer $k\ge2$ with $0<\theta=\{kp\}\le2w$, there is a
primitive Alice controller using only the three original matrices for
which
$$
U=\frac{t}{k+1},\qquad
V=\max\left\{\frac{t}{k+1},\frac{t-a_0-p/2}{2}\right\}.
\tag{187.1}
$$
It has infinitely many physically reachable phases from the literal
row. Both displayed rates have original eventually periodic witnesses.
If $p<2a_0$, then for all sufficiently large suitable $k$ the exact tie
price $(k+1)(a_0+p/2)/(k-1)$ lies strictly below $2a_0$. The same
controller thus exhibits $0<U=V<t/2$ and $0<U<V<t/2$ as $t$ varies
on that interval.

*Proof.* Give the base vertex $R$ a single outgoing $c$ edge to $A$.
From $A$ to $R$ give a direct plus edge and a disjoint path of $k$
translation edges. Label the long path by the uncut rotation itinerary
from $1-\theta/2$ to $\theta/2$. At one private internal vertex of the long
path add a plus and a minus self-loop. This controller is strongly
connected and aperiodic. The specified rotation uses plus below $q$
and minus from $q$ upward. Each move is uncut, including the minus at
$q$, and rotation modulo one proves its literal endpoint because
$0<\theta/2<1/2$. With $c$ prepended it gives a physical period of length
$k+1$ and gain $t$.

After each $c$ the phase $y$ is at least $b_0>w$. A one-plus short
return to the next $c$ has $z=\min(1,y+p)>w$ immediately before that
$c$. The exact gain of its two edges, including either sign of the
plus clipping status, is
$$
-\frac{y+p-z}{2}+t-\frac{z-w}{2}
=t-\frac{y+p-w}{2}\le t-a_0-p/2.
\tag{187.2}
$$
The short period attains this bound from the phase $\min(1,b_0+p)$
just before $c$. A long between-$c$ segment has duration at least
$k+1$ and gain at most $t$, including any added loops on that path.
Before the first $c$ and after the last, translations have
nonpositive gain. Thus the maximum of the two block rates bounds
every original finite score up to one additive constant. The
attaining periods give the matching bound from the literal start.

No wholly uncut word can use a short segment between successive $c$
letters, because a plus never decreases the phase from $y\ge b_0>w$.
Counting the remaining $c$ letters proves $U=t/(k+1)$. At a private loop
vertex both translations are legal, and their uncut rotation from
any actual phase yields infinitely many distinct phases after a
finite connector from the prescribed start. The tie price follows
by equating the rates and the final claim uses density of the
irrational rotation. $\square$

For example take $p=(\sqrt2-1)/5$, $w=1/10$ and $k=14$. One has
$0<14p-1<1/5$. At $t=2/5$ the value and uncut rate equal $2/75$.
At $t=3/5$ the uncut rate is $1/25$ and the value is
$1/10-p/4\in(1/25,3/10)$.

**Theorem 187.3 (An exact aperiodic optimum with matched period deficit).**
Take $p=\sqrt2-1$, $w=7\sqrt2-19/2$, and any $t>0$ in $K$.
There is a primitive controller using the same three original matrices
with $V=U=t/8<t/2$ and an original zero-start attaining word. Every
eventually periodic original word with period length $P$ has rate at
most $V-c_t/P^2$, where $c_t=\min(t/8,1/68)>0$. Along an unbounded
sequence of lengths there are original periodic suffixes with rate
at least $V-C/P^2$ for a constant $C$. In particular this controller
has infinitely many actually reachable score differences.

*Proof.* Give a common base $R$ two disjoint private paths of duration
16 from $R$ to $R$. Each executes $c$, then $k_A$ translations, then
$c$, then $k_B$ translations. At every translation step give both
original translations as parallel edges. The pairs $(k_A,k_B)$ are
$(8,6)$ and $(1,13)$. At $R$ also give a plus self-loop. This makes
the strongly connected controller primitive.

Writing $\theta_j=\{jp\}$, the two pairs have common sum
$\theta_{k_A}+\theta_{k_B}=2w$. Their differences
$\theta_{k_B}-\theta_{k_A}$ are $a=3-2\sqrt2$ and
$-b=-(17-12\sqrt2)$. Both $a,b>0$ and
$b=a^2$, so $a/b=3+2\sqrt2$ is irrational. Put $D=a+b$ and
$\ell=(w-D)/2$. The exact inequalities $D+\max(a,b)<w<2/5$
give $I=[\ell,\ell+D]\subset(0,w)$. In a $c$-then-translation
block, if both low endpoint phases lie in $[0,w]$, the uncut
output is $\theta_k-x$, by the physical rotation. For both paths
the intermediate low phase $\theta_{k_A}-x$ belongs to $(0,w)$
for every $x\in I$, because
$|\theta_{k_A}-w|\le\max(a,b)/2$ and $|x-w/2|\le D/2$.
Select the first path for $x\in[\ell,\ell+b]$ and the second for
$x\in[\ell+b,\ell+D]$. Their last low phases are respectively $x+a$
and $x-b$, in $I$. Either choice at the common contact is physical.
This realizes rotation by $a$ on the circle of length $D$ and
gains exactly $2t$ per full path. The controller choice can be
fixed for the entire word in advance. Min-plus row comparison
transfers its rate from the virtual starting phase to the literal row.

Every full excursion from $R$ has either length 16 and two $c$
letters, or length one and none, so every original word of length
$n$ has at most $n/8+O(1)$ such letters. Each gains at most $t$,
and translations have nonpositive gain. The virtual path and
this upper bound prove $V=U=t/8$, with bounded deficit at all horizons.

A periodic original word evaluates at a fixed point of its scalar
period map on $[0,1]$, by continuity and invariance of the closed
interval. The comparison of full rows transfers that fixed point's
rate to the prescribed physical start. A period with any full
excursion can be rotated to start at $R$, and has exactly
$2(P-L_0)/16$ letters $c$, where $L_0$ counts plus self-loops at $R$.
If $L_0>0$ it loses at least $t/(8P)$ from the optimum. A period
staying at $R$ has nonpositive rate.

For a period with $L_0=0$, let $E$ be the total clipping distance,
twice its gain loss from $PV$. Every phase at $R$ is input to a $c$
edge and thus belongs to $[0,w+E]$. A 16-edge path has composed
unclipped affine displacement modulo one equal to $s=a$ or
$s=-b$, since the original translations differ by one and the
two $c$ maps are reflections. Each clipped move adds a signed
displacement correction. Their composite isometries give an
error of magnitude at most $E_i$, the sum of clipping distances
on that path. Thus for each path the endpoint difference is
$s+j_i+e_i$, with $j_i\in\mathbb Z$ and $|e_i|\le E_i$.
If $E<1/10$, the bound $w+\max(a,b)+2E<1$ forces each $j_i=0$.
Summing around the physical fixed-point period gives
$E\ge|n_+a-n_-b|$. For nonnegative integer counts with
$n_++n_->0$, this is the absolute value of a nonzero algebraic
integer. Its conjugate has magnitude at most $34(n_++n_-)\le34P$,
so its absolute value is at least $1/(34P)$. If $E\ge1/10$ the
same final bound holds directly. Dividing $E$ by $2P$
proves the lower deficit.

For the upper deficit, choose infinitely many irrational rotation
return times $j$ with circular error at most $1/j$ in units of $D$.
Start at the midpoint of $I$, so at those times the ordinary interval
displacement is $\delta$ with $|\delta|\le D/j$ for all sufficiently
large $j$. The resulting legal 16$j$-edge uncut word has additive
gain $16jV$. Its output row is componentwise at least its input
row plus $16jV-|\delta|/2$. Iterating the same word uses monotonicity
and additive equivariance to retain that additive rate lower bound.
Row comparison transfers it to the original start, giving deficit
at most $|\delta|/(32j)=O((16j)^{-2})$. Finally, finite physically
reachable score differences on a finite controller would give a
finite weighted graph with an attaining maximum-mean cycle.
The strict deficit for every period excludes this. $\square$

The underlying offline game and question are due to
[Meyerovitch and Young, v1 §4 and Q6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1).
For the cutoff see Theorem 37.1. For a related nonperiodic physical
example with a different alphabet see
[Weighted synchronized quadratic strips, Example 18.2](MEYEROVITCH_YOUNG_WEIGHTED_SYNCHRONIZED_QUADRATIC_STRIPS.md#18-rank-two-affine-certificates-from-covering-equal-mean-exchanges).
The two controllers above extend the reflected family into specific
strict-subcap regimes. Exact rational-pair replay checks the two-rate
fixture and the four closed rotation contacts and literal macro maps.
The general strict-subcap problem of exact value for arbitrary
primitive graph pairs remains open.

## 追加锚（本行以下为增补区）

## 188. All wordwise thresholds for a sparse primitive Bob graph

The earlier complete-support examples use two projective coordinates
to separate finite observers. This section gives a seven-edge
realization with an exact classification at every threshold, including
at the boundary of an attainable payoff. We use Meyerovitch and Young's
offline objective in §4, equations (6)–(7), of the original paper.
[Meyerovitch and Young, arXiv:2603.21449v1](https://arxiv.org/html/2603.21449v1)

**Theorem 188.1 (Sparse primitive separation at all cuts).**
There is a primitive one-vertex Alice graph with 14 letters and a
primitive three-vertex Bob graph with seven edges, with all costs in
$\Gamma=\frac13\mathbb Z[\sqrt2]$, having the following properties.
Write $W(w)$ for the minimum total cost of a legal Bob walk responding
to the whole Alice word $w$, with free terminal vertex.

- The closure of reachable projective endpoint scores contains
  $[0,1]^2$. The attainable total costs are exactly $\Gamma$.
- For every real $\tau$, both languages $W(w)\ge\tau$ and $W(w)>\tau$
  are nonregular. The equality language $W(w)=\tau$ is nonregular
  for $\tau\in\Gamma$ and empty otherwise.
- At time $2+2k$ the separation requires at least $(k+1)^2$ states
  even for a Boolean observer with a free exact clock. For any
  fixed $\tau$ the witnesses for the cuts have length at most
  $1156k+\lceil3|\tau|\rceil+5$. At a lattice threshold the closed
  witness can attain equality with length $2+4k+\ell_\tau$ for a
  constant $\ell_\tau$.
- The asymptotic normalized maximum payoff is $1/3$.

All assertions hold with free Bob start and separately with each
prescribed Bob start. The construction gives an obstruction to finite
Boolean quotients preserving literal word continuations.

*Proof.* Put $\theta=\sqrt2-1$ and use source rows and destination
columns. Bob has all three loops and both edges between $0$ and each
of $1,2$. Every ordered pair is connected by a two-edge walk. Alice
has loops $I,Z,X_\delta,Y_\delta$ and $S_r$, where
$\delta\in\{\theta,\theta-1,-\theta,1-\theta\}$ and
$r\in\{1/3,-1/3,\theta/3,-\theta/3\}$. The matrix of $Z$ is zero
on the legal support. The matrix of $I$ has all entries zero
except the two forward edges $0\to1,2$ of cost one. The matrix
of $S_r$ is that of $I$ with $r$ added on every edge. For $X_\delta$
put $a=\max(0,-\delta)$, $b=\min(1,1-\delta)$ and take

$$
 \begin{pmatrix}0&b&1\\-a&0&*\\0&*&0\end{pmatrix}
        +\text{column shifts }(-\delta,2\delta,-\delta)/3.
$$

Stars indicate absent edges and receive no shifts.
For $Y_\delta$ interchange indices $1$ and $2$ on both sides.
The coefficient bounds in this specification are
$|M_e(i,j)|\le4/3$ and $\| (A,B)\|_\infty\le4$ if
$3M_e(i,j)=A+B\theta$.

For any letter the endpoint recurrence is
$F_e(R)_j=\min_{i\to j}[R_i+M_e(i,j)]$. It gives the actual
minimum for the whole word by induction on the last edge, and
$W(w)=\min_jR_j$. Free start uses the zero vector and a prescribed
start uses a zero at that vertex and $+\infty$ elsewhere.
Two $Z$ letters send every initial vector to zero, because
every initial vertex connects to every endpoint in two edges.

Write $\mu(R)=(R_0+R_1+R_2)/3$, $x=R_1-R_0$ and $y=R_2-R_0$.
For $X_\delta$ the diagonal costs sum to zero, and each column
minimum is bounded above by its diagonal candidate. Equality of
the means holds precisely when the two comparisons in column
zero and the comparisons in columns one and two give
$a\le x\le b$ and $0\le y\le1$. This is the closed guard
$(x,y),(x+\delta,y)\in[0,1]^2$. There the entire row changes by
$(-\delta,2\delta,-\delta)/3$, preserving its mean. The $Y$ guard
is the exchanged version, and $I$ has the box as its identity
guard. Outside the respective guard the mean decreases strictly.
A guarded step is reversed by the opposite increment on the
same axis.

Starting after $ZZ$, apply $i$ positive rotation moves on the first
coordinate and $j$ on the second, using increments $\theta$ or
$\theta-1$ to stay in $[0,1]$. The actual phases are
$x_i=\{i\theta\}$ and $x_j=\{j\theta\}$. For $0\le i,j\le k$,
pad each axis with copies of $I$ to make a word $u_{ij}$ of length
$2k$. The exact resulting row is

$$
 (-x_i-x_j,\,2x_i-x_j,\,2x_j-x_i)/3.
$$

It has mean zero. These $(k+1)^2$ rows are distinct by irrationality.
Irrational rotations are dense, with the quantitative covering
argument below, so the closure contains the full square.

Let $v_{ij}$ be the word that undoes $u_{ij}$ by reversing all letters
and replacing each rotation by its inverse. On its intended row
it produces zero. On any other grid row it either induces a strict
mean loss, so the final minimum is negative, or all diagonal
increments are taken exactly, leaving a nonzero vector of mean
zero whose minimum is again negative. This argument follows
the actual minima even for a competitor leaving the guard.

For a scalar word of total increment $g$ one has
$F_s(R)\le R+g\mathbf1$ componentwise by the self-loops of $I$,
and equality holds on constant rows. Every $g=(a+b\theta)/3$ in
$\Gamma$ is realized by $|a|+|b|$ scalar letters with signs as
needed. Thus $ZZ$ followed by that scalar word attains $g$.
Conversely each payoff is an attained minimum of path sums in
$\Gamma$. For $\tau\in\Gamma$, append the scalar word of total
increment $\tau$ after $v_{ij}$. The intended word has payoff
exactly $\tau$, and all other grid prefixes followed by this
same suffix have payoff strictly below it. This gives both the
closed and equality separations at the lattice cut.

For the general cut, in a grid row the coefficients of three times
any entry in the basis $(1,\theta)$ have magnitude at most $3k$.
Along a minimizing path on a suffix $v_{ij}$ the coefficients
of three times the terminal payoff are therefore at most $11k$.
A nonzero number $a+b\theta$ with these coefficient bounds has
quadratic norm $a^2-2ab-b^2$, a nonzero integer, and its conjugate
has absolute value less than $44k$. Thus every negative
off-diagonal payoff is less than $-1/(144k)$. Choose a scalar
increment $g$ with $\tau<g<\tau+1/(144k)$. Appending its word
puts the intended payoff above $\tau$ and the rest below.

For the length bound, the continued fraction of $\theta$ is
$[0;2,2,\ldots]$. The coprime convergents $p/q$ obey
$|\theta-p/q|<1/q^2$ and their next denominator is less than $3q$.
The residues $(b\theta)_{b=0}^{q-1}$ are within $1/q$ of the
equally spaced residues $(bp/q)_{b=0}^{q-1}$. They have covering
radius less than $3/(2q)$ on the circle. This proves density and,
with the first denominator $q\ge192k$, gives some $b<q<576k$
and integer $a$ with
$3\tau<a+b\theta<3\tau+1/(48k)$. Such $a$ has
$|a|\le3|\tau|+q+1$. The scalar word therefore has length less
than $3|\tau|+1152k+2$, and adding the two resets and the two
words of length $2k$ gives the claimed bound. For field cuts
the choice of $a,b$ can be made by exact comparison, including
when the starting endpoint is a lattice point.

At the common split time each intended prefix has an accepting
suffix which rejects every other prefix in the family. A finite
deterministic observer would have to assign distinct states
to all these prefixes. Even for a nondeterministic observer,
an accepting run from each intended prefix and suffix must use
distinct split states, since otherwise concatenation would
accept an off-diagonal pair. This proves the state lower bound
with or without time-dependent transitions. For attainable
strict cuts use the general shifted construction as well.

For the value, on a finite row every nonscalar letter has
diagonal sum zero, including $Z$, and a scalar letter increases
the mean by at most $1/3$. Starting freely gives $W(w)\le|w|/3$.
The repeated letter $S_{1/3}$ attains it, since every edge costs
at least $1/3$ and each loop has this cost. From a prescribed
start all endpoints are reachable after any two letters, with
scores in $[-8/3,8/3]$. The same bound on the remaining mean
gives $W(w)\le |w|/3+2$ and $S_{1/3}$ still attains $|w|/3$.
This gives value $1/3$ in every start convention. $\square$

**Proposition 188.2 (Unequal switching costs on the same legal support).**
The physical matrix $X_\theta$ cannot be made a common-switching-toll
matrix on its legal support by row and column offsets and simultaneous
relabelling.

*Proof.* The two pair invariants $M_{0i}+M_{i0}-M_{00}-M_{ii}$ for
$i=1,2$ are respectively $1-\theta$ and $1$. Row and column offsets
cancel from each invariant. A common toll on the nonloop edges gives
the same value for both, and relabelling only permutes the two
invariants. $\square$

The exact replay compares all legal offline paths through length
three, including every prescribed start, and verifies the finite
grid cases using rational pairs in $\mathbb Q(\sqrt2)$. The proof
supplies the arbitrary-length separation and all-threshold
quantifiers. The open question of exact values for general
primitive graph pairs remains beyond this wordwise obstruction.
[Exact replay](../q61-sparse-closed-cuts-188/replay.py)

## 追加锚（本行以下为增补区）

## 189. A sparse primitive exact value from the two projective coordinates

Use $\theta=\sqrt2-1$ and the same three-state Bob graph as §188,
with three loops and both directions between $0$ and each of
$1,2$. Keep the letters $I,Z,X_d,Y_d$ of §188 and add $J$,
whose costs are $-1$ on every legal Bob edge, and the two letters
$$
 S=\begin{pmatrix}2&0&2\\0&2&*\\2&*&0\end{pmatrix},
 \qquad
 B=\begin{pmatrix}0&2&0\\2&0&*\\2&*&0\end{pmatrix}.
$$

Stars are absent edges. All costs are in $K=\mathbb Q(\sqrt2)$.
Use the offline maximum over Alice walks of the minimum cost of a
whole legal Bob response with free terminal vertex. [Meyerovitch and Young, arXiv:2603.21449v1, §4 and Question 6.1](https://arxiv.org/html/2603.21449v1)

**Theorem 189.1 (Exact coupled hinge values).** For all integers
$n,m\ge0$ there is an effectively specified primitive Alice graph,
using the fixed alphabet above, for which the original asymptotic
max-min value is
$$
 V_{n,m}=-\frac{(\{m\theta\}-\{n\theta\})_+}{2(n+m)+5}.
$$

This formula holds with free starts or with prescribed initial
vertices separately for either graph. Both terminal vertices are
free. The closed threshold at zero is attained also on equality,
and the set of pairs passing it is nonsemilinear.

**Proof.** Write $F_w$ for the endpoint min-plus map of a legal
Alice word. Its operands are the endpoint scores for all Bob
responses, with $+\infty$ for an unreachable endpoint. For a finite
row $A$, on each letter $e$ the update is
$F_e(A)_j=\min_{i\to j}(A_i+M_e(i,j))$. This recurrence computes
the offline response by induction. It is monotone, commutes with
scalar translation, and is nonexpansive in sup norm on finite rows.

From the zero row use $n$ guarded forward rotations of the first
coordinate and $m$ of the second as in §188, with wraps chosen so
both coordinates stay in $[0,1)$. Denote the resulting word by $u$.
Let $x=\{n\theta\}$, $y=\{m\theta\}$. The endpoint row is
$R=(-(x+y),2x-y,2y-x)/3$. Reversing the sequence and replacing
each increment by its opposite gives a legal inverse word $u^-$
on this trajectory, with $F_{u^-}(R)=0$. The diagonal costs on
the two words cancel at each index.

For a row of span at most one, $S$ swaps scores $0,1$, and $B$
leaves scores $0,1$ fixed and replaces score $2$ by
$\min(A_0,A_2)$. The competitors of cost two cannot improve these
assignments. The word $SBS$ therefore maps $A$ to
$(A_0,A_1,\min(A_1,A_2))$. It has physical duration three.
On $R$ it lowers score $2$ by $\delta=(y-x)_+$ and fixes the
other scores. Call the resulting row $R^-$. From
$R-\delta\mathbf1\le R^-\le R$, the row $F_{u^-}(R^-)$ lies
between $-\delta\mathbf1$ and zero. Its score at $2$ is exactly
$-\delta$, since the Bob path staying at $2$ throughout $u^-$
has cost $-R_2$ and input score $R_2-\delta$. Two $Z$ letters
send every finite row to its minimum times $\mathbf1$ because
every Bob start and end are linked in two steps. Hence
$w=u\,SBS\,u^-\,ZZ$ sends the zero row to $-\delta\mathbf1$.
Its duration is $L=2(n+m)+5$ and all elapsed steps are physical.

Make Alice a directed $L$-cycle labelled by $w$ in order, with
a $J$ self-loop at its base. This graph is primitive, as is Bob
whose adjacency square is positive. At the Alice base every
complete return is either one full $w$ with scalar gain
$-\delta$, or $J$ with gain $-1$. Its best mean gain is
$-\delta/L$. Every legal word from this base consists of
complete returns and at most $L-1$ final cycle letters. The
remaining finite prefix changes the optimized payoff by a
bounded additive amount, uniformly in the horizon. Repeating
$w$ and filling the residue with $J$ attains the claimed limiting
rate for every sequence of horizons. A prescribed initial Alice
vertex adds a fixed bounded prefix. At a prescribed initial Bob
vertex, every two-letter word has a finite endpoint row, uniformly
within a bounded sup norm of the free-start row. Nonexpansiveness
then gives the same limiting value with any such start.

The threshold $V_{n,m}\ge0$ is exactly $x\ge y$. At $m=1$,
every residue class of $n$ modulo a positive integer has a dense
phase subsequence and hence visits both strict sides of $\theta$
arbitrarily late. This slice is neither ultimately periodic nor
unary semilinear. Closure of semilinear sets under slicing gives
the claim. The independent summary of either phase requires
infinitely many classes, since a phase strictly between two
merged phases separates them. The two row/column offset invariant
round-trip costs of the physical letter $X_\theta$ are
$1-\theta$ and $1$, as in §188, so it retains unequal switching
costs. $\square$

**Theorem 189.2 (Exact criterion for a fixed word to preserve both coordinates).**
Let $P_{ij}$ be the fixed-endpoint minimum costs for a fixed legal
word on any three-state Bob graph, with $+\infty$ when the relevant
paths are absent. Suppose its output is finite on the rows
$A=(0,x,y)$ of the square $0\le x,y\le1$. If the word preserves
both differences on a dense subset of this square, it has
$F_w(A)=A+c\mathbf1$ throughout. This happens exactly when
$$
 P_{00}=P_{11}=P_{22}=c,\quad P_{10},P_{20}\ge c,\quad
 P_{01},P_{02},P_{12},P_{21}\ge c+1 .
$$

For $K$-valued costs the gain $c$ is in $K$. A finite controller
whose macros meet this test on the same square reduces to the
scalar maximum cycle-ratio problem with each macro's actual
duration.

**Proof.** The endpoint scores are continuous minima of the
finite affine candidates $P_{0j},x+P_{1j},y+P_{2j}$.
Consequently the two differences are preserved on the full
square. On a full-dimensional cell their gradients
$v_0,v_1,v_2$ belong to $\{0,e_x,e_y\}$ and obey
$v_1-v_0=e_x$, $v_2-v_0=e_y$. The only triple is
$(0,e_x,e_y)$. Thus the common scalar increment is constant on
every such cell and, by continuity, on the square. The three
diagonal predecessor costs equal this constant. Comparing every
candidate with the corresponding diagonal over the square gives
the stated constraints by maximizing $A_j-A_i$. Conversely these
constraints make the diagonal candidates minima throughout the
closed square. The value $c=P_{00}$ is an attained legal path
minimum.

At macro boundaries the row now changes by the sum of the scalar
gains and stays in the same projective square. Maximizing this
sum at each completed-macro horizon preserves the optimized
payoff exactly. For a finite controller with positive macro
durations and a reachable cycle, extracting cycles bounds the
asymptotic gain per original step by the maximum reachable
cycle ratio. Repeating a maximizing cycle and taking an actual
bounded-length final prefix attains the ratio with free endpoints.
$\square$

The exact replay checks physical path costs through short words,
the two-coordinate comparison and literal equality, and the
finite-horizon value on small Alice graphs. Theorems 189.1–189.2
concern a specified family and a fixed-word rigidity condition.
Exact computation and $K$-membership for arbitrary primitive
graph pairs remain open. [Exact rational replay](../q61-sparse-hinge-189/replay.py)

## 追加锚（本行以下为增补区）

## 190. Injective projective words and finite exact values

For a fixed legal Alice word on a Bob graph with $q\ge2$ states,
let $M_{ij}$ be the minimum cost of a legal Bob response from $i$
to $j$, or $+\infty$ if the response does not exist. Assume each
column has some finite cost. The exact score-row map has
$F(z)_j=\min_i(z_i+M_{ij})$. Write $\overline z=q^{-1}\sum_i z_i$,
$H=\{z:\overline z=0\}$, and $\pi z=z-\overline z\mathbf 1$.
After the macro, the projective row updates by $\pi F$ and the
scalar mean increases by $\overline{F(\pi z)}$.

**Theorem 190.1 (Rigidity of an injective projective word).**
On any nonempty connected open subset $U\subset H$, if $\pi F$
is injective, a single permutation $\tau$ satisfies
$$
 F(z)_j=z_{\tau(j)}+M_{\tau(j),j}\qquad(z\in U,\ 1\le j\le q).
$$

The same formula holds on the closure of $U$ by continuity.
In particular the mean increment is a constant. Conversely, an
assignment $\tau$ gives an injective word on $U$ exactly when its
entries are finite and the inequalities
$$
 M_{ij}-M_{\tau(j),j}
       \ \ge\ \sup_{z\in U}(z_{\tau(j)}-z_i)
$$

hold for all finite competing entries. For an open polytope with
vertices in the cost field, this test uses only finite field
comparisons.

**Proof.** Partition $H$ by the finitely many equality hyperplanes
of pairs of affine candidates in the same column. On an open cell
each column has a fixed minimizing predecessor. If some predecessor
is used more than once, an input index is unused. Change only that
unused input, and subtract the mean to stay in $H$. In a sufficiently
small ball within the cell, this nonzero change adds only a common
scalar to all the outputs, contradicting projective injectivity.
Thus each cell meeting $U$ uses a permutation. Its projective map
is an affine Euclidean isometry of $H$.

Consider a common facet between two such cells in $U$. By continuity
the two affine isometries agree on the facet. Their relative isometry
fixes the containing hyperplane pointwise. It is either the identity
or the reflection in that hyperplane. In the reflection case, take
two distinct reflected points in a small ball on either side of an
interior point of the facet in $U$. Their projective outputs coincide.
Thus the two affine isometries agree. This also forces their
permutations to agree, since a coordinate permutation restricts
faithfully to $H$.

Any two cell interiors in $U$ can be joined in $U$ by a polygonal path
that crosses hyperplanes only through facets, crossing one distinct
hyperplane at a time. To obtain such a path, start with a polygonal
path in the connected open set and perturb its finitely many vertices
locally. In dimension one the distinct hyperplanes are ordered
points. Propagating the previous conclusion along the path gives a
single assignment on the union of the cell interiors in $U$.
Continuity supplies the formula throughout $U$ and on its closure.
The inequalities in the theorem are precisely the condition that
each selected candidate wins against every competing candidate.
The supremum over an open polytope is the maximum over the vertices
of its closure. $\square$

**Theorem 190.2 (Finite quotient for bounded injective macro controllers).**
Let a finite strongly connected controller with at least one directed
cycle specify executable Alice words, one of positive actual duration
$d_e$ for each transition $e:u\to v$. The physical words and any
intermediate vertices are part of the realization. At each controller
vertex $u$ let $U_u\subset H$ be nonempty, bounded, connected and open.
Suppose every projective word map takes $U_u$ into $U_v$ and is
injective there. From any calibrated projective starting row in
$U_{u_0}$, at each controller vertex there are at most $q!$ reachable
projective rows at macro boundaries. The exact free-terminal
max-min value at each finite horizon can therefore be evaluated using
a finite state graph with actual durations and physical terminal
prefixes. Its asymptotic value is
$$
 \max_{\text{controller cycles }\gamma}
      \frac{\sum_{e\in\gamma} c_e}{\sum_{e\in\gamma}d_e},
 \qquad
 c_e=\frac1q\sum_{j=1}^q M^e_{\tau_e(j),j}.
$$

Here $\tau_e$ is the permutation in Theorem 190.1 and $M^e$ is the
actual fixed-endpoint cost matrix of the executable word. If all
physical costs are in $\mathbb Q(\sqrt2)$, so is the value.
For primitive Bob graphs the same asymptotic value holds at every
prescribed Bob start, and at every prescribed Alice start in an
expanded macro controller with disjoint internal path vertices. For
polytope domains with vertices in $\mathbb Q(\sqrt2)$, the witness
hypotheses and the exact closed threshold admit finite field tests.

**Proof.** Write the projective map of each transition as an affine
isometry with permutation linear part. It satisfies the raw score
identity of Theorem 190.1, so the scalar mean increment is $c_e$.
A closed controller walk acts on its starting domain by another
affine isometry with permutation linear part. Some positive power has
identity linear part. This power is a translation that sends the
bounded domain into itself, and iteration forces its translation
vector to vanish. Hence each closed-walk map has finite order as a
global affine isometry. Its inverse is a nonnegative power of the
same map and is realized by a repeated closed walk at that vertex.

For two controller paths from $u_0$ to $v$ with the same permutation
linear part, append one fixed return path from $v$ to $u_0$ to both.
The two resulting closed walks have the same linear part. Compose
one map with the inverse of the other. The result is a translation
realized by a closed walk and so it is the identity. Cancelling the
fixed return path gives equality of the original projective maps.
There are at most $q!$ permutations, which proves the finite bound
and gives the phase component of the exact finite-horizon evaluator.
At intermediate word vertices one uses the fixed legal prefix
matrix, and at the terminal vertex one takes the minimum of the
actual score row. The mean update and the phase uniquely determine
that quantity.

For the limit, the phase correction to the mean is uniformly bounded
at all macro boundaries and at each of the finitely many terminal
prefixes. Cycle extraction bounds the mean gain of any path by the
maximum cycle ratio times its actual duration plus a bounded
remainder. A fixed path to a maximizing cycle and arbitrary
repetitions, followed by a physical prefix of that cycle, attain the
ratio along every large physical horizon. This uses the original
free end. If a finite score row starts outside the calibrated domain,
compare it to a calibrated finite row at the same controller
vertex. The min-plus recurrence is sup-norm nonexpansive, so this
changes every word's payoff by at most the initial sup-norm
difference. For a prescribed Bob vertex and primitive Bob graph,
a fixed number of physical steps suffices to reach every Bob
endpoint, uniformly over Alice words because Bob's support is
fixed. The prescribed and free rows at that time have a common
finite bound depending only on this length and the physical costs.
Nonexpansiveness gives the same asymptotic value. An internal
Alice start adds an initial path fragment of bounded length.

For polytopes, solve the assignment inequalities of Theorem 190.1
and check each affine image vertex of the input closure against
the target's closed inequalities. An isometry takes the open input
to an open subset of the target closure, hence inside the target
interior. Thus these closed comparisons establish the required open
inclusions. Each fixed-endpoint word matrix is a finite min-plus
product on the actual Bob graph. The cycle ratio is a maximum of
finitely many simple-cycle ratios and can be evaluated using exact
field operations, including equality at the threshold. $\square$

**Proposition 190.3 (The phase count is attained by primitive graphs).**
For every $q\ge2$ there are primitive Alice and Bob graphs with
rational physical costs satisfying Theorem 190.2 for which the free
initial score row reaches exactly $q!$ projective rows at one vertex.

**Proof.** Let Bob have all ordered edges including loops. Choose
$a\in H\cap\mathbb Q^q$ with distinct entries and
$\max a_i-\min a_i<1$. Use a one-vertex Alice graph with a letter
for each adjacent transposition $\tau$. Set the cost of the
selected Bob edge $\tau(j)\to j$ to $a_j-a_{\tau(j)}$ and the
cost of every other edge to four. On
$U=\{z\in H:\max_i(z_i-a_i)-\min_i(z_i-a_i)<1\}$ the selected
candidate always wins. Indeed the spread of $z$ is less than two
and the selected cost is less than one, so its sum is strictly
less than any competing sum. The row map is
$z\mapsto a+\tau(z-a)$, which permutes the centered offsets and
preserves $U$. The zero row lies in $U$ and reaches precisely
the distinct vectors $a-\tau a$ for all permutations, since the
adjacent transpositions generate them. Both graphs are primitive,
and every move uses the stated physical edge. $\square$

The fixed-word condition in Theorem 189.2 is the identity-permutation,
zero-projective-displacement case on its square. Theorem 190.2
allows varying displacements and permuted coordinates along
different macro transitions. General Q6.1 includes words with
noninjective projective regions and controllers without bounded
invariant domains. [Original offline game, arXiv:2603.21449v1](https://arxiv.org/html/2603.21449v1)

## 追加锚（本行以下为增补区）

## 191. A primitive pair with no optimal executable scalar cycle

**Theorem 191.1 (An aperiodic optimum with a sharp periodic gap).**
There is a pair of primitive three-vertex graphs with literal edge payoffs in $\frac13\mathbb Z[\sqrt2]$ and value zero for the original offline max-min problem of Meyerovitch–Young. The value also equals zero from every prescribed combination of start vertices with free ends. The four projective updates preserve one common bounded open convex domain, and actual reachable inputs exhibit noninjectivity. A single optimal Alice play has a complete square of projective accumulation points at its starting vertex. Every eventually periodic Alice play of physical period $P$ has upper payoff rate at most $-(2-\sqrt2)/(3P^2)$, and explicit periodic plays approach zero at order $P^{-2}$.

**Proof.**
Set $\theta=\sqrt2-1$ and allow $\delta\in\{\theta,\theta-1\}$. Alice has vertices $A,B,C$. The edge $A\to B$ has two choices $X_\delta$, and each of $B\to A$, $B\to C$, $C\to A$ has two choices $Y_\delta$. Cycles of lengths two and three in this strongly connected graph give primitivity. Bob has all nine ordered edges on three vertices, including loops. For each $X_\delta$ use the cost matrix
$$
 M_X(\delta)=
 \begin{pmatrix}
 0&\min(1,1-\delta)&1\\
 -\max(0,-\delta)&0&2\\
 0&2&0
 \end{pmatrix}
 +{\boldsymbol 1}(-\delta,2\delta,-\delta)/3 .
$$
For $Y_\delta$ swap the last two indices in both rows and columns. Every matrix entry is the payoff on an available Bob edge.

For a finite row of partial Bob costs $s$, the exact update is $s'_j=\min_i(s_i+M(i,j))$. This follows by splitting each legal Bob walk at the last edge. The final minimum over columns gives the free-terminal optimum. The initial row is zero for free start and has zero at the prescribed vertex and infinity elsewhere for a fixed Bob start. All entries after the first edge are finite.

Write $x=s_1-s_0$, $y=s_2-s_0$ and $\mu(s)=(s_0+s_1+s_2)/3$. The three diagonal candidates imply $\mu(s')\le\mu(s)$ since the sum of diagonal costs is zero. For $X_\delta$, all diagonal candidates minimize exactly when
$$
 \max(0,-\delta)\le x\le\min(1,1-\delta),\qquad 0\le y\le1 .
$$
The additional comparisons $|x-y|\le2$ follow from these bounds. Thus equality keeps the phase in the closed square and updates it by $(x,y)\mapsto(x+\delta,y)$. For $Y_\delta$ the roles of the coordinates reverse. All equality cases include the endpoints.

Under centering by the mean, the open domain $\max s_i-\min s_i<5$ is invariant. Indeed every output difference is bounded by the largest within-row difference of the matrix, which is less than four. The updates are already noninjective on reachable points. The two reachable phases $(2\theta,4\theta-1)$ and $(4\theta-1,4\theta-1)$ at $A$ have first coordinate exceeding $1-\theta$. The literal $X_\theta$ update takes both to $(1,4\theta-1)$, by a direct column minimum. Reachability follows from the rotation counts below.

From mean-zero phase zero, at every step choose the sign of the indicated rotation to keep the phase in $[0,1)^2$. With $k$ first-coordinate and $l$ second-coordinate moves, the phase is $(\{k\theta\},\{l\theta\})$ and the mean remains zero. From $A$, walks returning to $A$ after $k$ rounds have exactly the range $k\le l\le2k$. A round uses either one or two second-coordinate moves. From any such point, $r$ further rounds give indices $k+r$ and every integer in $[l+r,l+2r]$. For any open rectangle in the square, choose arbitrarily large $r$ with the first rotation in its required interval. Visits of an irrational rotation to the second interval have bounded gaps, by the finite subcover of the circle by reverse translates of that interval. One can therefore enter any open rectangle in a later round. Iterating over a countable basis gives one tight infinite path with the whole closed square as its accumulation set. The exact tight closed-word displacement group at reachable starting phases is $\mathbb Z[\theta]^2$. It contains $(\theta,\theta)$ and $(\theta,2\theta)$ from the positive two- and three-edge rounds and the two integer unit vectors as differences of signed two-edge rounds. Those choices have strict guards on nonempty rectangles. All atomic displacements already belong to the stated group.

Every Alice word from the free Bob start has payoff at most zero by the mean inequality. Sign choices of a tight path keep the minimum above $-2/3$ at every physical prefix, from any Alice start. Min-plus updates are sup-norm nonexpansive on finite rows. The difference between the fixed-start and free-start score after the first edge is bounded by four uniformly, and so is the difference in final payoff. These bounds show that the limiting value is zero with either endpoint convention at the start and free terminal vertices.

For any closed physical period of length $P$, write $a$ for the number of $X$ moves and $c$ for the number of $Y$ moves. Then $1\le a\le c\le2a$ and $P=a+c$. With negative-sign counts $b,d$, the cumulative displacements are $u=a\theta-b$ and $v=c\theta-d$. A legal Bob walk that stays at one of his three vertices has period cost respectively $-(u+v)/3$, $(2u-v)/3$, or $(2v-u)/3$. Their sum is zero and the first two differ by $u\ne0$. Put $t$ for the negative of their minimum. Then $3t\ge|u|$. The conjugate of the nonzero algebraic integer $u$ has absolute value at most $(2+\sqrt2)a$. Its integral norm therefore gives
$$
 t\ge\frac{1}{3(2+\sqrt2)a}\ge\frac{2-\sqrt2}{3P}.
$$
Repeating the constant-state response over all periods gives the claimed upper rate. A finite initial prefix and a single transition from a prescribed Bob start contribute bounded cost.

Take convergents $p_n/q_n$ with $p_0=0,q_0=1,p_1=1,q_1=2$, both sequences following $h_{n+2}=2h_{n+1}+h_n$. For even $n$ one has $q_n\theta-p_n=\epsilon_n=\theta^{n+1}$. Run $q_n$ tight $XY$ rounds from phase zero with the same wrap signs in both coordinates. The final mean is zero and both phases equal $\epsilon_n$, so the exact free-start payoff is $-2\epsilon_n/3$. On repetition, a legal constant-state Bob response upper bounds the per-period payoff by this same number. The sum of separate free-start minima lower bounds the cost of any whole Bob response across the copies, giving equality. Thus at $P=2q_n$ the exact rate is $-\epsilon_n/(3q_n)$. Solving the denominator recurrence gives $q_n\epsilon_n=(1+\epsilon_n^2)/(2\sqrt2)$, proving sharpness of the quadratic order. $\square$

**Corollary 191.2 (Failure of the finite executable cycle reduction).**
For this pair, a finite scalar graph with $N$ states whose edges carry fixed executable Alice words of lengths at most $D$ cannot preserve the closed optimal threshold $V\ge0$ through an exact maximum cycle ratio. This includes models allowing bounded terminal corrections along repetitions. The four physical matrices also lie outside target-side switching-toll form under row and column offsets and arbitrary row and column permutations.

**Proof.**
On a reachable cycle, repeat the assigned executable physical word. A bounded error on repetitions forces the cycle ratio to equal its actual limiting rate. A maximizing reachable simple cycle has physical period at most $ND$. Hence its ratio is at most $-(2-\sqrt2)/(3(ND)^2)$ by Theorem 191.1, while the actual value is zero.

The six assignment sums of $M_X(\theta)$ in increasing order are $0,1-\theta,1,3-\theta,3,4$. For $M_X(\theta-1)$ they are $0,\theta,1,2+\theta,3,4$. Both $Y$ matrices have the corresponding lists. Row and column offsets shift every assignment sum by the same constant, and row and column permutations permute the lists. A target-side toll matrix $r_i+s_j+t_j\,1_{i\ne j}$ has equal sums for the two cyclic derangements, which use each toll once. These four lists have distinct entries. $\square$

The construction extends the guarded rotations of §188 to complete physical Bob graphs with no periodic optimum. This gives a counterexample to dropping injectivity from the executable finite-quotient mechanism of §190. The general exact-value and field-membership questions of Meyerovitch–Young remain open. [Meyerovitch–Young, arXiv:2603.21449v1, §6](https://arxiv.org/html/2603.21449v1#S6) · [Exact quadratic-field replay](../q61-primitive-quadratic-gap-191/replay.py)

## 追加锚（本行以下为增补区）

## 192. Exact optimization at a prescribed physical period

Use the primitive pair and literal payoffs of Theorem 191.1, with $\theta=\sqrt2-1$. The period length counts physical Alice edges. Write $V_P$ for the supremum of the asymptotic minimum average payoff over Alice plays that repeat a closed word of declared length $P$ after a finite prefix. The repeated word may have a smaller minimal period dividing $P$. Bob minimizes offline with free terminal vertices and with either a prescribed or a free initial vertex.

**Theorem 192.1 (Exact periodic value and its optimal quadratic gap).** For each integer $P\ge2$, let $a$ range from $\lceil P/3\rceil$ to $\lfloor P/2\rfloor$ and set $c=P-a$. Let $b$ range over the floor and ceiling of $a\theta$ and $d$ over the floor and ceiling of $c\theta$. Put $u=a\theta-b$, $v=c\theta-d$ and
$$
H(u,v)=\max\{u+v,\ v-2u,\ u-2v\}.
$$
Then
$$
V_P=-\frac{1}{3P}\min_{a,b,d}H(u,v)<0,
\qquad
\liminf_{P\to\infty}P^2(-V_P)=\frac{1}{3\sqrt2}.
$$
The same values hold for every prescribed pair of starts. The exact value $V_P$ can be computed in time polynomial in the binary input length of $P$.

*Proof.* Every closed physical period has $a$ first-coordinate moves and $c$ second-coordinate moves, with $a\le c\le 2a$. Every such pair is realized by concatenating $c-a$ three-edge rounds and $2a-c$ two-edge rounds. Cyclic permutation puts a closed period at vertex $A$. If a word uses $b,d$ negative signs in the respective coordinates, the three constant-state Bob responses have costs $-(u+v)/3,(2u-v)/3,(2v-u)/3$ per period. The maximum expression $H$ therefore gives an upper payoff bound of $-H/(3P)$. A prescribed Bob start can reach any of the three Bob vertices at the cost of a bounded prefix.

To minimize $H$, it suffices to use the two stated roundings in each coordinate. Write $f=\{a\theta\}$ and $g=\{c\theta\}$, both strictly between zero and one. If $f+g\le1$, the pair $(f,g)$ has $H\le1$. If $f+g>1$ and $g\le2f,\ f\le2g$, the pair $(f-1,g-1)$ has $H\le1$. Otherwise, if $g>2f$, use $(f,g-1)$. In this case $2g-f>f+g>1$, giving $f-2(g-1)<1$, and the other two expressions are also at most one. If $f>2g$, exchange the coordinates. The sublevel set $H\le1$ is the triangle with vertices $(1,0),(0,1),(-1,-1)$. In particular it is contained in $[-1,1]^2$, which admits only the two roundings per coordinate.

For each chosen rounding pair take phases $x,y\in[0,1)$ such that $\lfloor x+a\theta\rfloor=b$, $\lfloor y+c\theta\rfloor=d$. Such phases are chosen independently. Use any compatible skeleton of rounds and the wrap sign that keeps the updated phase in $[0,1)$. The sign counts are $b,d$ by telescoping the rotations. By the diagonal-minimum criterion of Theorem 191.1 the whole period is tight from a finite artificial row $s$ of phase $(x,y)$. Its min-plus period matrix $M$ obeys
$$
\min_i(s_i+M_{ij})=s_j+D_j,\qquad
D=\frac13(-u-v,\ 2u-v,\ 2v-u).
$$
Every path across the period from $i$ to $j$ consequently costs at least $s_j-s_i+D_j$. Across repeated periods the potentials telescope and $D_j\ge-H/3$. This proves the matching lower bound for all legal Bob paths. The finitely many possible terminal prefixes contribute bounded cost. A prescribed Alice start can reach $A$ in a finite prefix, and the bound holds with any Bob state at the period boundary. Since $a\theta$ is irrational, $u\ne0$. In fact $H(u,v)\ge |u|$ for all $u,v$: for $u\ge0$, average the first and third expressions with weights $2/3,1/3$; for $u\le0$, average the second and third with weights $2/3,1/3$.

For a minimizing triple, $|u|\le1$. The conjugate of $u$ is $u-2\sqrt2 a$, and their product is a nonzero integer. It follows that
$$
P^2(-V_P)\ \ge\ \frac{P}{3(2\sqrt2 a+1)}\ \ge\ \frac{2a}{3(2\sqrt2 a+1)}.
$$
As $P$ tends to infinity so does $a$. Conversely, use odd convergents $p_n/q_n$ of Theorem 191.1. They satisfy $q_n\theta-p_n=-\theta^{n+1}$ and $q_n\theta^{n+1}\to1/(2\sqrt2)$. At $P=2q_n$ take $a=c=q_n$ and $b=d=p_n$. The matching periodic construction gives $H=\theta^{n+1}$, proving the liminf.

For the complexity claim, allow all integer sign counts $0\le b\le a$ and $0\le d\le c$ in the minimization. The rounding proof preserves its value. Any two of the three affine expressions, evaluated at any two feasible triples, differ by $A+B\sqrt2$ with integer $|A|,|B|\le10P$. If this is nonzero, the conjugate bound and integral norm give
$$
|A+B\sqrt2|\ge\frac1{(10+10\sqrt2)P}.
$$
A rational approximation to $\sqrt2$ within $1/(1000P^2)$, computed by integer square root, preserves all orders and ties in these finite lists. With this replacement, clear denominators and minimize a fourth integer variable bounding the three affine expressions from above. Fixed-dimensional integer linear optimization runs in polynomial bit time. Evaluating the minimizing triple in $\mathbb Q(\sqrt2)$ recovers the exact physical value. [Lenstra, Integer programming with a fixed number of variables](https://doi.org/10.1287/moor.8.4.538) $\square$

Thus the original closed threshold zero in this primitive pair is attained by the unrestricted game, while every declared finite period has a strictly negative value. The exact fixed-period computation applies to the matrices of Theorem 191.1. Exact values and field membership for arbitrary primitive pairs remain open. [Meyerovitch–Young, arXiv:2603.21449v1, Question 6.1](https://arxiv.org/html/2603.21449v1#S6) · [Exact period replay](../q61-primitive-period-envelope-192/replay.py)

## 追加锚（本行以下为增补区）

## 193. Exact values for sign-dependent perturbations of the primitive pair

**Theorem 193.1 (exact perturbed values, including closed faces).** Let $K=\mathbb Q(\sqrt 2)$, $\theta=\sqrt 2-1$. Keep the actual Alice and Bob graphs and matrices $M_X(\delta),M_Y(\delta)$ of §191, $\delta\in\{\theta,\theta-1\}$. Write $t=X,U,V,W$ for the physical edge types $A\to B$, $B\to A$, $B\to C$, $C\to A$; $\operatorname{axis}(t)=X$ for $X$ and $Y$ for the other three types. The two signs on each physical edge remain distinct physical Alice edges. Fix $\alpha_t,\beta_x,\beta_y\in K$, with

$$
p_0=1/3+\beta_x+\beta_y\ge0,
\qquad p_1=1/3-\beta_x\ge0,
\qquad p_2=1/3-\beta_y\ge0.
$$

Thus $p_0+p_1+p_2=1$; boundary equality is allowed. On each of the nine legal Bob edges at Alice edge $(t,\delta)$ add the scalar

$$
r_t(\delta)=\alpha_t+\beta_{\operatorname{axis}(t)}\delta.$$

Optionally ALSO add any $E_{t,\delta}(i,j)\in K$ with $E\ge0$ and $E(i,i)=0$. These are literal physical costs in $K$ on the same complete Bob support. Define

$$
R_2=\alpha_X+\alpha_U,\qquad R_3=\alpha_X+\alpha_V+\alpha_W,
\qquad \Lambda=\max(R_2/2,R_3/3).
$$

Then the unrestricted original asymptotic value is exactly $\Lambda$, for free starts and for every prescribed pair of starts, with both terminal vertices free. In particular $V\ge\tau$ iff $\Lambda\ge\tau$ for any $\tau\in K$, including equality. The graphs are unchanged and primitive.

*Proof.*

1. **Exact offline recurrence and upper certificate.** For any finite endpoint row $s$, the update is $F_{t,\delta}(s)_j=\min_i(s_i+M'_{ij})$. Induction on the last edge identifies the terminal minimum with the least cost of one legal whole-word Bob response. The diagonal candidate $(E_{ii}=0)$ implies componentwise

$$
F(s)\le s+D_{\operatorname{axis}}(\delta)+r_t(\delta)\mathbf1,
$$

where $D_X(\delta)=(-\delta,2\delta,-\delta)/3$ and $D_Y$ swaps coordinates $1,2$. Taking the nonnegative weights $p$ gives $p\!\cdot F(s)\le p\!\cdot s+\alpha_t$, because $p\!\cdot D_X=-\beta_x\delta$ and $p\!\cdot D_Y=-\beta_y\delta$. Since $\min(s)\le p\!\cdot s$, every free-start physical word $w$ satisfies $W(w)\le\sum_t\alpha_t$.

For prescribed Bob start, the first physical edge has all nine finite costs; its row is finite and bounded uniformly over the finite alphabet. Apply the same inequality to the remaining word. This changes the upper bound by $O(1)$. Every Alice walk decomposes into length-two and length-three rounds at $A$, apart from bounded initial/final fragments. Hence $\sum\alpha_t\le n\Lambda+O(1)$. This is a three-weight linear certificate on the actual endpoint rows, **not** a finite executable scalar cycle quotient or an online-game replacement.

2. **Lower bound and attainment at every physical horizon.** On the closed square and the original closed guards, the unperturbed diagonal candidates attain the column minima. Increasing off-diagonal entries preserves this fact exactly, including every endpoint/contact. Thus any tight rotation path in the original square has row

$$
s_n=s_0+\sum D_{\operatorname{axis}}(\delta)+\Bigl(\sum r_t(\delta)\Bigr)\mathbf1.
$$

Writing $x_n-x_0=\sum_X\delta$ and $y_n-y_0=\sum_Y\delta$, both displacements are bounded by $1$. Therefore the scalar part is $\sum\alpha_t+O(1)$, and the projective row is bounded. Repeat the skeleton $XY$ if $R_2/2$ maximizes, or $XYY$ if $R_3/3$ maximizes, choosing the wrap signs to stay in $[0,1)^2$. This is a single actual infinite Alice path attaining $\Lambda$ with a bounded error at every physical prefix. Alice's signs can be fixed in advance for the whole path. It does not require observing Bob. A prescribed Alice start contributes a bounded connector; compare its finite row to a virtual square row using sup-norm nonexpansiveness. A prescribed Bob start is finite after one edge. All matrices remain min-plus nonexpansive, so this comparison is uniform over future words. This proves Theorem 193.1 without assuming an external existence theorem. $\square$

### Prescribed physical periods

**Theorem 193.2 (prescribed physical period, extending §192).** For every $P\ge2$, let $\lceil P/3\rceil\le a\le\lfloor P/2\rfloor$, and $c=P-a$, and let $b\in\{\lfloor a\theta\rfloor,\lceil a\theta\rceil\}$, $d\in\{\lfloor c\theta\rfloor,\lceil c\theta\rceil\}$. Put $u=a\theta-b$, $v=c\theta-d$ and

$$
G_p(u,v)=p_1u+p_2v-\min(0,u,v),
$$

$$
R(a,c)=(2a-c)R_2+(c-a)R_3.
$$

Then the exact best eventual period-$P$ value is

$$
V_P=\frac1P\max_{a,b,d}\bigl[R(a,c)-G_p(u,v)\bigr].
$$

Every displayed candidate has an executable physical period whose minimum rate over all legal whole-word Bob responses is exactly the displayed rate. Terminal prefixes and all prescribed starts preserve this rate. Optional $E$ does not change this conclusion. At $\beta_x=\beta_y=0$ and $\alpha=E=0$ this is §192, since $G_p=H/3$. With fixed number of parameters, $V_P$ has polynomial binary bit complexity by fixed-dimensional integer linear optimization, as detailed below.

*Proof.*

1. **Upper bound for an arbitrary physical period.** Rotate a closed period to $A$. It has $a$ $X$ edges and $c$ $Y$ edges, with $a\le c\le2a$, and sign counts $0\le b\le a$, $0\le d\le c$. Its $\alpha$ sum is $R(a,c)$. The three legal constant-state Bob responses have period costs

$$
R(a,c)+\beta_xu+\beta_yv+D_j(u,v),
\qquad D=(-u-v,2u-v,2v-u)/3.
$$

Their minimum is $R(a,c)-G_p(u,v)$. Staying at that Bob state over all periods is one legal whole response. An initial transition and terminal prefixes have bounded cost. Thus this is an upper bound for every period with those counts.

2. **Rounding lemma for every closed simplex $p$.** For $f,g\in(0,1)$, minimize $G_p$ over $u\in f+\mathbb Z$, $v\in g+\mathbb Z$. Some minimizer uses $u\in\{f,f-1\}$, $v\in\{g,g-1\}$. Here is an explicit finite reduction from any pair, retaining the integer count bounds when those bounds are present.

If $u>1$, subtract $1$ from $u$; $\min(0,u,v)$ is unchanged, so $G$ decreases by $p_1$. Do the symmetric operation for $v>1$. Now $u,v<1$. If $u<-1$ and $v>0$, increase $u$ by $1$: its minimum increases by $1$, so $G$ decreases by $1-p_1$. If $u<-1$ and $v<0$, increase both coordinates by $1$: their minimum is still negative and increases by $1$, so $G$ decreases by $p_0$. Symmetrically treat $v<-1$. The last move keeps the other coordinate below $1$. These moves terminate: the positive excess is removed first, and thereafter each move increases a negative coordinate below $-1$ without introducing a new coordinate above $1$. Thus both coordinates enter $(-1,1)$. Irrational residues exclude $-1,0,1$. All decreases are nonnegative, including on faces of the simplex.

For physical bounds $u\in[a\theta-a,a\theta]$, $v\in[c\theta-c,c\theta]$, reducing a coordinate $>1$ or increasing one $<-1$ stays within its respective bounds. In a simultaneous increase the other coordinate was negative, so its negative-sign count is at least $1$; reducing that count by $1$ remains legal. This proves that the optimum over all legal $b,d$ is among the four roundings. This lemma is stronger than the unweighted triangle argument of §192.

3. **Matching executable period and a whole-Bob certificate.** For each rounded $b,d$ choose $x,y\in[0,1)$ with $\lfloor x+a\theta\rfloor=b$ and $\lfloor y+c\theta\rfloor=d$, for example $x=\max(0,b-a\theta)$, $y=\max(0,d-c\theta)$. Use $c-a$ long rounds $XYY$ and $2a-c$ short rounds $XY$, choosing signs by the closed rotation guards. The prescribed counts telescope exactly. From the finite artificial row $s=(0,x,y)$, its actual period matrix $Q$ satisfies

$$
\min_i(s_i+Q_{ij})=s_j+D_j+R(a,c)+\beta_xu+\beta_yv.
$$

Consequently every period path $i\to j$ costs at least

$$
s_j-s_i+R(a,c)-G_p(u,v).
$$

This is the finite length-three potential certificate on the period boundary. Concatenating it across copies telescopes $s$. Thus every whole Bob response has cost at least $k[R-G_p]-O(1)$. The constant-state response at a minimum $D_j$ matches the upper bound. Arbitrary final physical prefixes have uniformly bounded costs and the endpoint potentials are bounded. All starts transfer by a finite connector and min-plus row comparison. This proves Theorem 193.2.

4. **Exact closed finite certificates and complexity.** The value in Theorem 193.1 needs only $p\ge0$ and two cycle-ratio comparisons in $K$. For Theorem 193.2 one can directly enumerate $O(P)$ candidates using exact $K$ comparisons. To obtain polynomial time in $\log(P)$, retain all legal $b,d$ and optimize $z$ below the three affine expressions $R/P+\beta.u/P+\beta.v/P+D_j/P$. After multiplying by $P$, this is fixed-dimensional mixed-integer linear optimization with integer variables $a,b,d$ and continuous objective variable $z$. Equivalently rationalize the fixed $K$ coefficients with enough precision, clear denominators, and use an integer objective bound. Every candidate value is a minimum of three $K$-affine forms in $a,b,d$.

For parameters in $K$ represented by rational coefficients of total binary description length $L$, clearing a common denominator $Q$ gives differences $(A+B\sqrt2)/Q$ with $|A|,|B|\le2^{O(L)}P$. The nonzero quadratic norm and conjugate bound separate these by $2^{-O(L)}/P$. Approximate $\sqrt2$ to $2^{-O(L)}P^{-2}$ to preserve all signs and exact ties; ties of two affine forms mean their rational and irrational coefficients both vanish, so stay ties under substitution. Solve the resulting fixed-dimensional rational integer linear optimization (e.g. Lenstra), and evaluate the chosen triple in $K$. This uses fixed-dimensional integer linear optimization. It is independent of the magnitudes/number of $E$ entries since the formula is unchanged. $\square$

### Aperiodic attainment

**Corollary 193.3 (Aperiodic optima in the simplex interior).** If $p_{\min}=\min(p_0,p_1,p_2)>0$, every eventual period-$P$ play is strictly suboptimal:

$$
\text{rate}\le\Lambda-p_{\min}\frac{2-\sqrt2}{P^2}.
$$

Indeed $G_p=\sum_jp_j(D_j-\min D)\ge p_{\min}\sum_j(D_j-\min D)=p_{\min}H$. For every integer count triple, $H\ge|a\theta-b|$, which is nonzero; its conjugate has size $\le(2+\sqrt2)a$ when $0\le b\le a$. Integral norm gives

$$
\frac{G_p}{P}\ge\frac{p_{\min}}{(2+\sqrt2)aP}
\ge p_{\min}\frac{2-\sqrt2}{P^2}.
$$

Also $R(a,c)/P\le\Lambda$. The tight infinite path in step 2 attains $\Lambda$. Hence all such optimal paths are non-eventually-periodic, though their values are still $K$-valued. This remains true for arbitrary permitted $E$. At faces $p_{\min}=0$ only the exact formulas in Theorems 193.1 and 193.2 are asserted: strictness may fail. For example $p=(1,0,0)$, $\alpha=0$, $b=\lfloor a\theta\rfloor$, $d=\lfloor c\theta\rfloor$ gives $G=0$, so actual executable periodic words attain the closed zero threshold.

The original problem uses the whole-word game of §4, equation (6), and asks for exact computation and field membership for arbitrary primitive pairs. The present theorem uses the specified pair of §191 and extends the period computation of §192. [Meyerovitch and Young, arXiv:2603.21449v1, Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1)

The exact formulas require a common $\beta_y$ on the three second-coordinate edge types and nonnegative off-diagonal cost increments. The arbitrary-pair questions remain open.

## 追加锚（本行以下为增补区）
