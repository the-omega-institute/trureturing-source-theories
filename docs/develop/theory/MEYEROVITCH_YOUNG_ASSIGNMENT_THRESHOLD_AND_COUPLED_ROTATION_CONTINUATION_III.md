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
