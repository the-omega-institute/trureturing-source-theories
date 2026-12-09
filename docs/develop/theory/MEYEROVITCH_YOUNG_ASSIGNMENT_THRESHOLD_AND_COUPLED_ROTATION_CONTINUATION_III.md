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
