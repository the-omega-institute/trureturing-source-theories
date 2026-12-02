# Meyerovitch–Young assignment threshold and coupled rotation, continued I

> This linked continuation uses `generic-v1` and preserves the numbering of [the preceding volume](MEYEROVITCH_YOUNG_ASSIGNMENT_THRESHOLD_AND_COUPLED_ROTATION.md), which has 4,993 lines at Theory revision `5861013697a04fc19d0a3caa45e5bcdac5de9037`. That volume and its atoms remain unchanged. Once published, this volume admits only additions after its trailing append anchor; corrections identify the earlier claim and supply a linked correction without rewriting it.

This is a mathematical reference manuscript, with ordinary proofs and finite exact arithmetic evidence. No claim here is asserted to have been checked by Lean or frozen. Formalization remains outstanding. Meyerovitch and Young supply the original problem and offline game. The supplied research proofs supply the results below; their independent audits and the present editorial intake have distinct roles, specified in §43.

## 38. Literal physical scores, marker scope and comparison of starts

The continuation proves a sufficient affine corridor criterion (§39), realizes it by a primitive graph pair with an executed irrational optimizer and no ultimately periodic optimizer (§40), and determines every finite-horizon optimum for every Alice starting vertex (§§41–42). It continues the physical score conventions and complete simple reduction of [Theory #229, §§35–36](https://github.com/the-omega-institute/trureturing-source-theories/pull/229) and the duration cutoff and affine upper-certificate framework of [Theory #235, §37 and companion proof §6](https://github.com/the-omega-institute/trureturing-source-theories/pull/235). The prior full-guard pair method already includes the irrational width threshold and aperiodic attainment without periodic attainment; see the preceding volume, §§17 and 27. General field membership in Q6.1 remains open. The prior exact-output hardness of Theory #68, Theorem 22.1, is not undone or re-proved here.

Fix $K=\mathbb Q(\sqrt2)$. Alice walks on a finite directed multigraph. Bob has two vertices and all four directed edges. Each Alice edge $e$ has the following literal payoff matrix, with Bob source in the row and Bob destination in the column:

$$
M_e=\begin{pmatrix}
g_e+D_e/2&g_e+D_e/2+1/2-l_e\\
g_e-D_e/2+u_e-1/2&g_e-D_e/2
\end{pmatrix},\qquad
g_e,D_e,l_e,u_e\in K,\quad 0\le l_e\le u_e\le1.
$$

For an entire legal Alice word $w$, its offline Bob minimum is computed from the actual conditional scores $a=(a_0,a_1)$ by

$$
a^{(0)}=(0,0),\qquad a'_j=\min_i(a_i+M_e(i,j)),\qquad
B(w)=\min_j a^{(|w|)}_j.
$$

Both Bob endpoints are free. Induction on word length proves this recurrence by splitting compatible Bob walks at their last edge. It imposes no online restriction on Bob. Alice's terminal vertex will always be free. A prescribed Alice start will be stated explicitly; the original objective also maximizes over Alice's initial vertex.

Put $z=a_0-a_1+1/2$ and $m=(a_0+a_1)/2$. Direct column minimization gives the physical identities

$$
\begin{aligned}
y&=z+D_e,&T_e(z)&=\operatorname{clip}_{[l_e,u_e]}(y),&r_e(z)&=y-T_e(z),\\
q_e(z)&=m'-m=g_e-|r_e(z)|/2,&
B(w)&=m_{\rm end}-|z_{\rm end}-1/2|/2.
\end{aligned}
$$

The initial phase and mean are $(z,m)=(1/2,0)$, and subsequent phases are in $[0,1]$. Scores themselves need not be in that interval. Translation is the closed case $l_e\le z+D_e\le u_e$; strict clipping means a nonzero overshoot. Contacts, including singleton contacts, retain their literal endpoint value and have zero overshoot.

A supplied finite nonempty list of unconditional word markers is legitimate when each actual min-plus product has finite entries $N(i,j)=p_i+q_j$. Such a product sends any finite incoming scores to $\min_i(a_i+p_i)+q_j$, so its normalized output is the fixed vector $q-\min(q)\mathbf1$. A mode records Alice's vertex and the finite recognition memory for first completed markers, with memory cleared at a mark if that convention is chosen. To avoid markers delete exactly the transitions completing a marker. Extra phase restrictions, such as forbidding strict clips, restrict physical guards; they change no matrix or adjacency. All required source and target guards and the recognition convention are part of the data.

For this admitted mode-and-guard system let $A_n^0$ be the supremum of total mean gain over admitted $n$-edge trajectories, all admitted initial modes and all admitted phases in $[0,1]$. Require the admitted system to be closed under taking subtrajectories. Then $A_{n+m}^0\le A_n^0+A_m^0$. If arbitrarily long admitted paths exist, define $U=\lim_n A_n^0/n=\inf_n A_n^0/n$. The corridor theorem supplies infinite paths. For a restricted initial mode set containing the attaining base mode, its upper and lower estimates directly prove the same limit; subadditivity is not presumed for that restriction.

**Lemma 38.1 (Comparison with the physical start).** Every finite word map on Bob scores is monotone, commutes with addition of a common scalar, and is nonexpansive for the sup norm. Consequently, for the same Alice word, its actual free-endpoint payoff and its total virtual mean gain from a mean-zero initial phase in $[0,1]$ differ by at most $1/2$, uniformly in word length. An attaining virtual unreset trajectory transfers its lower rate to the unrestricted physical game. Unconditional word avoidance transfers too. A different physical initial phase need not preserve a phase-dependent avoidance condition.

*Proof.* For one matrix, $a\le b$ implies $F(a)\le F(b)$ and $F(a+c\mathbf1)=F(a)+c\mathbf1$. If $\|a-b\|_\infty\le c$, these two facts imply $\|F(a)-F(b)\|_\infty\le c$; composition preserves them. The mean-zero vector at phase $z$ is $((z-1/2)/2,-(z-1/2)/2)$ and differs from $(0,0)$ by at most $1/4$ in sup norm. Its final minimum differs from its final mean by at most $1/4$. Combining these comparisons proves the bound. They compare the same legal Alice word, so a condition depending only on that word is preserved. Guarded phase avoidance requires its own initial-phase check. On a primitive Alice graph a fixed legal connector reaches the base vertex; its outgoing finite score vector differs by a fixed amount from the virtual initial vector, and the same argument transfers the rate to any prescribed Alice start. A connector through an excluded guard or completing an excluded marker is not implicitly allowed. The unrestricted free-start and fixed-start limiting game values agree by the exact-length connector argument in the preceding volume, §36. $\square$

## 39. A finite sufficient affine corridor certificate

**Theorem 39.1 (Two closed physical return words suffice).** In the admitted clipping system of §38, supply two actual closed mode walks $P,Q$ at one mode $o$, of physical lengths $p,q\ge1$, avoiding completed markers. Set

$$
\begin{gathered}
\alpha=\sum_P D_e>0,\qquad -\beta=\sum_QD_e<0,\qquad
L=\alpha+\beta,\qquad G_P=\sum_Pg_e,\quad G_Q=\sum_Qg_e,\\
\lambda=\frac{\beta G_P+\alpha G_Q}{\beta p+\alpha q},\qquad
h=\frac{qG_P-pG_Q}{\beta p+\alpha q}.
\end{gathered}
$$

Assume $\alpha,\beta$ are linearly independent over $\mathbb Q$. Require all three finite tests: $|h|\le1/2$; every directed cycle in the entire admitted mode graph has nonpositive sum of $c_e=g_e-\lambda-hD_e$; and some $a\in K$ satisfies $[a,a+L]\subseteq[0,1]$ such that $P$ executes by translations at every intermediate physical edge from every $z\in[a,a+\beta]$, and $Q$ does so from every $z\in[a+\beta,a+L]$, respecting all original intermediate guards and control transitions. Edges with empty physical guard may be removed before the cycle test. Then $U=\lambda\in K$, with a finite computable bounded affine upper potential and an explicit infinite executed unreset trajectory attaining $\lambda$ at every sequence of physical horizons tending to infinity. For a supplied $t\in K$, the closed comparison in this class is exactly $U\le t$ if and only if $\lambda\le t$.

*Proof of the finite guard test.* For a word $w=e_1\cdots e_d$ put $S_j=\sum_{i\le j}D_{e_i}$. Its exact closed translation guard is

$$
I_w=[0,1]\cap\bigcap_{j=1}^d[l_{e_j}-S_j,u_{e_j}-S_j].
$$

Pull back an additional source guard on step $j$ by $S_{j-1}$ and a target guard by $S_j$. Interval guards give finite interval inclusions; finite unions are kept as finite unions, preserving literal endpoints. Control and marker words are checked in the actual mode graph. Thus the corridor hypotheses are finite inclusions, and existence of $a$ is decided by the corresponding affine inequalities over $K$. The independence test is the rational determinant of the two coefficient vectors in the basis $1,\sqrt2$. Checking finitely many simple cycles suffices for the cycle condition. These tests neither forget intermediate phases nor optimize entry and exit marks separately.

*Proof of the upper certificate.* Adjoin a super-source with zero edges to every mode. Let $k_i$ be the maximum $c$-weight of a path to $i$. Removing nonpositive cycles cannot decrease weight, so a finite simple path attains this maximum and it can be computed in $K$. For every admitted arrow $e:i\to j$,

$$
c_e+k_i-k_j\le0.
$$

Define $H_i(z)=hz+k_i$. With $r=D_e-(T_e(z)-z)$, the exact physical identity is

$$
q_e(z)-\lambda+H_i(z)-H_j(T_e(z))
=c_e+k_i-k_j+hr-|r|/2\le0.
$$

This holds on both clipping branches and the full closed translation guard for variable $l_e,u_e$. It uses $|h|\le1/2$, without a positive uniform loss at contacts. Telescoping yields total mean gain at most $\lambda n+H_{\rm end}-H_{\rm start}\le\lambda n+\operatorname{osc}H$. Finite modes and compact phases make the potential bounded. Therefore $U\le\lambda$. If the certificate covers the full Alice graph, the same inequality and the true terminal minimum give the full game bound $V\le\lambda$. A certificate only on avoiding arrows gives only an unreset upper bound.

*Proof of executed attainment.* The definitions give $G_P=\lambda p+h\alpha$ and $G_Q=\lambda q-h\beta$. Start at $o$ and any $x_0\in[a,a+L)$. At each return execute $P$ if $x<a+\beta$, and $Q$ otherwise. Both closed branches are legal at the switching contact; this rule chooses $Q$ there and takes $a+\beta$ to $a$. Every physical edge is legal by the guard inclusions and returns to the same Alice vertex and recognition memory. The exact successive return phases are

$$
x_k=a+((x_0-a+k\alpha)\bmod L).
$$

If $n_+,n_-$ count the first $k$ returns, their actual duration is $T_k=pn_++qn_-$ and their exact mean gain is

$$
n_+G_P+n_-G_Q=\lambda T_k+h(x_k-x_0).
$$

The last term is bounded. At any physical horizon a remaining partial word has at most $\max(p,q)-1$ edges with bounded rewards, so the rate is $\lambda$ at all horizons, not just return boundaries. These prefixes prove $U\ge\lambda$. The sum of the nonpositive transfer slacks on every executed closed word is zero; hence every constituent executed slack is zero as well.

Independence makes $\alpha/L$ irrational, and this return orbit is dense and nonperiodic. For completeness, pigeonhole approximation gives nonzero integer circle steps arbitrarily close to zero; their multiples form arbitrarily fine nets. The closure of the integer rotation orbit is the circle. Positive return times tending to zero approximate every fixed negative iterate by positive ones, so the forward orbit is dense too. If these same two translation moves were confined to a single closed interval of width $W<L$, each move would still add $\alpha$ modulo $L$, contradicting that density. Thus width $L$ is sufficient, with its closed contacts, and width strictly smaller than $L$ is impossible for an infinite uncut orbit using these two moves. This is a width statement for this corridor, not a necessity theorem for other controls or clipping games. Searching pairs of finite legal closed walks and performing the tests is a sound semidecision for this sufficient class; termination outside it is not asserted. $\square$

**Proposition 39.2 (Finite affine upper feasibility for general complete two-state matrices).** For arbitrary complete physical matrices over $K$, a fixed finite admitted mode-and-guard system and affine potentials on its modes admit a finite linear feasibility test for an upper price. If two supplied closed physical words also have the translation and constant-gain corridors of Theorem 39.1 and the feasibility problem at their price $\lambda$ has the prescribed base slope $h$, that price is attained and equals the admitted pressure.

*Proof.* For $M=\left(\begin{smallmatrix}A&B\\C&D\end{smallmatrix}\right)$, use $d=a_0-a_1$ and $m=(a_0+a_1)/2$. The literal formulas are

$$
\begin{aligned}
f(d)&=\min(d/2+A,-d/2+C),&
g(d)&=\min(d/2+B,-d/2+D),\\
T(d)&=f(d)-g(d),&q(d)&=(f(d)+g(d))/2.
\end{aligned}
$$

The output difference lies between $\min(A-B,C-D)$ and $\max(A-B,C-D)$. Choose a compact $K$-interval containing $0$ and all these output intervals; it is invariant. The only possible affine breakpoints for a matrix are $C-A$ and $D-B$. Refine by the supplied physical guards. On each resulting branch the inequality

$$
q(d)+(h_i d+k_i)-(h_jT(d)+k_j)\le t
$$

is affine in $d$, and its endpoint values are linear in $t,h_i,k_i$. Test closed endpoints at their actual values; for an omitted open endpoint the one-sided limit is still necessary and sufficient for the inequality on the open branch. Test disconnected guards piece by piece. This is a finite linear feasibility problem over $K$. Feasibility supplies the upper bound by telescoping. For the two closed words impose $h_o=h$ as computed from their physical lengths, displacements and gains by Theorem 39.1. Their explicit corridor execution and bounded unfinished words supply the lower bound. Branch labels alone are never presumed to determine future guards. $\square$

When relating these certificates to Theorem 37.1, coverage must include every actual return prefix and both boundary pieces, including the final edge of a return. Telescoping then supplies the required uniform tails. Arbitrary additional phase cuts do not supply that coverage by themselves. The fixture below has a full-graph certificate, so it needs no reset cutoff.

## 40. A primitive variable-clip realization and its irrational optimizer

**Theorem 40.1 (Executed irrational attainment in a primitive physical pair).** Put

$$
\alpha=\sqrt2-1,\quad \beta=1-\sqrt2/2,\quad L=\sqrt2/2,\quad
\lambda=(\sqrt2-1)/8,\quad h=\sqrt2/4,\quad
k_A=0,\ k_B=1/7,\ k_C=-1/11.
$$

Let Alice have the three vertices $A,B,C$ and exactly the five edges below, with the literal complete two-state Bob matrices of §38:

$$
\begin{array}{c|c|c|c|c}
e&\text{Alice edge}&D_e&g_e&[l_e,u_e]\\\hline
p_1&A\to B&\alpha&\lambda+h\alpha+1/7&[0,1]\\
p_2&B\to A&0&\lambda-1/7&[\alpha,L]\\
q_1&A\to C&-\beta&\lambda-h\beta-1/11&[0,1]\\
q_2&C\to A&0&\lambda+1/11&[0,\alpha]\\
r&A\to A&0&\lambda-1&[0,0]
\end{array}
$$

Both graphs are primitive and all physical payoffs lie in $K$. The edge $r$ is an unconditional global min-plus rank-one marker. The admitted pressure for avoiding $r$, and also for avoiding $r$ and every strict clip, is $U=\lambda$. The original offline free-endpoint game value is $V=\lambda$, also with any prescribed Alice initial vertex. From $A$ and genuine zero Bob scores an explicitly executed infinite word attains this rate without any marker or strict clip.

*Proof.* Every pair of Alice vertices is joined at length two: move to $A$ if necessary, pad using $r$, then move to the target. Bob's complete graph is positive at length one. The nonzero displacements have ratio $-\alpha/\beta=-\sqrt2$, so are $\mathbb Q$-independent. Writing $c=\lambda-1$, the marker matrix is literally

$$
M_r=\begin{pmatrix}c&c+1/2\\c-1/2&c\end{pmatrix}
=\begin{pmatrix}0\\-1/2\end{pmatrix}+(c,c+1/2).
$$

It sends every finite incoming vector to phase zero. This is physical global rank one, rather than a property only on coefficient coordinates or on one incoming state.

Take $P=p_1p_2$ and $Q=q_1q_2$. They have lengths two, gains $G_P=1/4,G_Q=0$, and exact closed translation guards

$$
I_P=[0,\beta],\qquad I_Q=[\beta,L].
$$

For $P$ the intermediate phase is $z+\alpha\in[\alpha,L]$, exactly the second-edge guard. For $Q$ it is $z-\beta\in[0,\alpha]$, exactly its second-edge guard. Both words are legal at $\beta$. Formula 39.1 gives the displayed $\lambda,h$. For every non-$r$ edge $c_e=k_{\rm destination}-k_{\rm source}$; for $r$, $c_r=-1$. Every full-graph cycle has $c$-sum minus its number of markers. Thus the same potential $H_v(z)=hz+k_v$ certifies all five edges, including every clipping branch and $r$, giving $V\le\lambda$.

From the actual phase $x_0=1/2\in[0,L)$, execute $P$ at visits to $A$ with phase below $\beta$ and $Q$ otherwise. At the $k$th return,

$$
x_k=(1/2+k\alpha)\bmod L,\qquad
B(w_k)=2k\lambda+h(x_k-1/2)-|x_k-1/2|/2,
$$

where $w_k$ is the actual $2k$-edge prefix. All intermediate edges translate and all joins match vertex and phase. The bounded terminal correction proves attainment, including odd physical horizons. This proves both asserted unreset pressures and the original value. Lemma 38.1 transfers the unrestricted rate to other Alice starts; the direct start at $A$ requires no virtual prelude. Alternatively the actual marker reaches phase zero in one edge.

The widths $u_e-l_e$ are $1,\beta,1,\alpha,0$. They are literal invariants: the difference of the two permutation sums of each matrix is $u_e-l_e$. Row and column offsets preserve that difference, and reindexing preserves its absolute value. Thus the variable clips cannot be turned into a single common-toll presentation by those operations. The two compound profiles on $[0,L]$ recover the previously known full-guard pair mechanism; the addition here is the finite all-adjacency construction and this primitive variable-clip realization with an unconditional marker. $\square$

**Proposition 40.2 (Every ultimately periodic Alice word has strictly lower rate).** In the pair of Theorem 40.1, every legal ultimately periodic Alice path has offline rate strictly below $\lambda$, from every finite incoming Bob score vector. The strict gap depends on the periodic word; no common positive gap over all periodic words is claimed.

*Proof.* For a nonmarker edge the centered transfer slack is $hr_e-|r_e|/2$, strictly negative when $r_e\ne0$ because $|h|<1/2$. At $r$ it is $-1+(h-1/2)z\le-1$ on $[0,1]$. For any nonempty closed Alice word $w$, the continuous composite map $T_w:[0,1]\to[0,1]$ has a fixed point, since $T_w(0)\ge0$ and $T_w(1)\le1$. At that point one period changes the score vector by a common scalar $G$. Its repetition therefore has rate $G/|w|$. Nonexpansiveness transfers that same rate to every finite incoming vector, with bounded terminal correction.

If the rate were $\lambda$, the sum of the nonpositive transfer slacks on this fixed phase cycle would vanish. All slacks must vanish, so there are no markers or strict clips. Closed Alice adjacency forces equal counts of $p_1,p_2$ and equal counts of $q_1,q_2$. If those counts are $n_P,n_Q$, the phase displacement is $n_P\alpha-n_Q\beta=0$. Independence forces both counts to be zero, contradicting nonemptiness. A finite prefix changes neither rate nor this conclusion. In particular neither individual critical finite-graph cycle can be repeated as a tight physical phase cycle, while their irrational interleaving is executable and attains $\lambda$. This excludes a finite ordinary graph purporting to supply an executable periodic optimizer for this game; it does not exclude finite upper graphs or a graph encoding the scalar value alone. $\square$

## 41. Exact finite horizons from Alice's vertex A

Use only the fixture in Theorem 40.1, actual initial Bob scores $(0,0)$, prescribed Alice initial vertex $A$, and free Alice terminal vertex. Write $B_N$ for its optimized offline minimum. Define, for real unwrapped $y$,

$$
\begin{gathered}
c_-=1/2-h,\qquad c_+=1/2+h,\qquad
g_*(y)=h(y-1/2)-|y-1/2|/2,\\
D(y)=\min_{j\in\mathbb Z}\bigl\{|y-1/2+jL|/2-h(y-1/2+jL)\bigr\},\\
x_k=(1/2+k\alpha)\bmod L\in[0,L),\qquad
x_*=(3-\sqrt2)/4=1/2-c_-L.
\end{gathered}
$$

The notation $D(y)$ is the periodic loss function; $D_e$ continues to mean an edge displacement. The slopes of $g_*$ are $c_+$ to the left of $1/2$ and $-c_-$ to its right. If $x\in[0,L)$ is congruent to $y$, monotonicity gives

$$
-D(y)=\max(g_*(x),g_*(x+L)),\qquad
0\le D(y)\le D_{\max}=c_-c_+L=\sqrt2/16.
$$

These are algebraic upper envelopes; neither selected unwrapped terminal image is assumed physically reachable without a proof.

**Theorem 41.1 (Exact even and odd optima with terminal loop repairs).** For every $k\ge0$,

$$
\begin{aligned}
B_{2k}&=2k\lambda+\max(g_*(x_k),g_*(x_k+L))
       =2k\lambda-D(1/2+k\alpha),\\
B_{2k+1}&=(2k+1)\lambda+1/7+
             \max(g_*(x_k+\alpha),g_*(x_k-\beta))\\
&=(2k+1)\lambda+1/7-D(1/2+(k+1)\alpha).
\end{aligned}
$$

No optimal positive-horizon word contains $r$. Every odd-horizon optimum ends at $B$. A maximizing word is constructed from the zero-overshoot rotation word: for even horizons replace its last $Q$ by $P$ precisely when $x_k<x_*$; for odd horizons append $p_1$, first replacing the last $P$ by $Q$ when $x_k>x_*+\beta$. At a crossing the unchanged construction also attains the value. The modifications use literal physical clips and may depend on the horizon.

*Proof of the upper envelope.* For any word from $A$ let $J$ count markers, $\Delta=\sum_eD_e$, $R=\sum_er_e$, $T=\sum_e|r_e|$ and $z$ be its actual final phase. Telescoping the physical mean and vertex offsets gives exactly

$$
B(w)=N\lambda+k_{\rm end}+h\Delta-J-
          \frac{T+|z-1/2|}{2},\qquad z=1/2+\Delta-R.
$$

The real-line triangle inequality gives $T+|z-1/2|\ge|\Delta|$, hence $B(w)\le N\lambda+k_{\rm end}-J+g_*(1/2+\Delta)$. Also the nonnegative losses $|r_e|/2-hr_e$ and $g_*(z)\le0$ imply that a word containing a marker has $B(w)\le N\lambda+1/7-1=N\lambda-6/7$. An even rotation prefix has correction at least $-c_+/2>-6/7$. An odd candidate obtained by appending $p_1$ has raw terminal $y=x_k+\alpha$ and value $N\lambda+1/7+g_*(y)$: any final overshoot is positive and ends at $1$, giving equality in the triangle bound. Here $g_*(y)>-1/2$, so this too beats every marker-containing word.

Every remaining even word is $k$ complete loops $P,Q$. Its raw phase lies in the translate $1/2+k\alpha+L\mathbb Z$. Only $x_k,x_k+L$ can maximize $g_*$ on that translate: lower translates lie left of zero and higher ones farther to the right of $1/2$. Direct comparison gives the second branch strictly larger exactly when $x_k<x_*$. For odd words the two possible last displacements $\alpha,-\beta$ differ by $L$. Put $y=x_k+\alpha$. Only $y,y-L$ can maximize the common translate envelope: $y\ge\alpha>x_*$ excludes $y+L$, and $y-2L<0$ excludes all lower translates beyond $y-L$. The larger terminal offset is $k_B=1/7>k_C=-1/11$. Comparing the two values gives the second branch strictly larger exactly when $x_k>x_*+\beta$. These arguments bound every legal word, including all possible strict clips.

*Proof of execution and equality.* Since $x_*<\alpha$, the strict even modification region forces the last rotation loop to be $Q$; its incoming phase is $x_k+\beta$. Replacing it by $P$ gives raw endpoint $x_k+L$. Its actual overshoots are

$$
r_1=(x_k+L-1)_+,\qquad r_2=\min(1,x_k+L)-L.
$$

They are nonnegative, sum to $x_k$, and end at $L>1/2$. Thus the triangle bound is equality. This includes the possibility that the first edge clips too. At the even crossing the rotation word already gives the common value.

The odd strict modification threshold satisfies $x_*+\beta>\alpha$, so the last complete rotation loop must be $P$. Replacing it by $Q$ gives raw phase $x_k-L<0$, total nonpositive overshoot $x_k-L$, and actual phase zero. The appended $p_1$ reaches $\alpha<1/2$ without clipping. Overshoots and terminal deviation all have the same sign, giving equality. The unmodified appended $p_1$ attains the other branch, and both constructions work at the crossing. A word ending at $C$ has the strictly smaller offset and the same upper envelope, so cannot be optimal. For $k=0$, $B_0=0$ directly, and neither strict modification is requested at $x_0=1/2$. This proves the formulas for all horizons. $\square$

**Corollary 41.2 (Defect distribution and signed Pell lower envelope).** Put $d_k=2k\lambda-B_{2k}$. Its limiting empirical distribution is uniform on $[0,\sqrt2/16]$, with liminf zero and limsup $\sqrt2/16$. The odd defects $(2k+1)\lambda+1/7-B_{2k+1}$ have the same limiting distribution. The even and odd accumulation intervals for $B_N-N\lambda$ are respectively $[-\sqrt2/16,0]$ and $[1/7-\sqrt2/16,1/7]$, which are disjoint. Moreover

$$
\liminf_{k\to\infty}k\,d_k=(2-\sqrt2)/16.
$$

*Proof.* With $\omega=\alpha/L=2-\sqrt2$ and $s_k=\{k\omega\}$, Theorem 41.1 is equivalently

$$
d_k=L\min(c_-s_k,c_+(1-s_k)).
$$

Irrational rotations are equidistributed: for every nonzero integer $m$, the average of $e^{2\pi i m k\omega}$ tends to zero by the finite geometric sum, and the Weyl criterion applies. The circular defect has two arcs with slopes $c_-,c_+$, height $D_{\max}$, and sublevel length $y/c_-+y/c_+=y/(c_-c_+)$ for $0\le y\le D_{\max}$. Division by $L$ gives the uniform distribution. The odd formula is the same circle function shifted by $\alpha$. Density and continuity give the full accumulation intervals, rather than asserting their endpoints occur at finite horizons.

For either side of approximation to an integer, the lower asymptotic constant for $k$ times the distance of $k\omega$ to that integer is $1/(2\sqrt2)$. Indeed write the residual as $m-k\sqrt2$. Along any sequence with bounded scaled residual, $m/k\to\sqrt2$ and

$$
k|m-k\sqrt2|=\frac{|m^2-2k^2|}{m/k+\sqrt2}\ge\frac1{m/k+\sqrt2}.
$$

Positive Pell powers of $1+\sqrt2$ supply both signs of norm $m^2-2k^2=\pm1$ with $k\to\infty$, attaining the bound on each side. Since $L=\sqrt2/2$ and $c_-<c_+$, the smaller defect envelope is $c_-/4=(2-\sqrt2)/16$, attained on the positive-norm branch. Negative norm gives the opposite-side constant $c_+/4$. This is an asymptotic liminf and is not a pointwise lower bound. $\square$

## 42. Every Alice start and the original free-start finite values

**Theorem 42.1 (All horizons and all three physical starts).** In the unmodified fixture of Theorem 40.1, let $V_N(s)$ maximize $B(w)$ over legal $N$-edge Alice words from $s$, with initial Bob vector $(0,0)$ and both Bob endpoints and Alice's terminal vertex free. Let $F_N=\max_{s\in\{A,B,C\}}V_N(s)$. Set

$$
c_0=1/11-c_-(1/2-\alpha)=1/11-(10-7\sqrt2)/8>0.
$$

For $k\ge1$ the even values are

$$
\begin{aligned}
V_{2k}(A)=V_{2k}(B)&=2k\lambda-D(1/2+k\alpha),\\
V_{2k}(C)&=2k\lambda+c_0+1/7-D((k+1)\alpha).
\end{aligned}
$$

For $k\ge0$ the odd values are

$$
\begin{aligned}
V_{2k+1}(A)&=(2k+1)\lambda+1/7-D(1/2+(k+1)\alpha),\\
V_{2k+1}(B)&=(2k+1)\lambda-1/7-D(1/2+k\alpha),\\
V_{2k+1}(C)&=(2k+1)\lambda+c_0-D((k+1)\alpha).
\end{aligned}
$$

All three zero-length values and $F_0$ equal zero. The original free-Alice-start values at positive horizons are exactly

$$
\begin{aligned}
F_{2k}&=2k\lambda+c_0+1/7-D((k+1)\alpha),&&k\ge1,\\
F_{2k+1}&=(2k+1)\lambda+\max\bigl(1/7-D(1/2+(k+1)\alpha),
                         c_0-D((k+1)\alpha)\bigr),&&k\ge0.
\end{aligned}
$$

Every positive even-horizon optimum starts at $C$ and ends at $B$. At odd horizons only the displayed $A$ and $C$ candidates compete: their optimal terminal vertices are respectively $B$ and $A$. Their values never tie at an integer horizon. The assertions about starting vertices do not assert uniqueness of the entire maximizing word. Every prescribed-start and free-start limiting rate is $\lambda$.

*Proof.* First extend the proof of Theorem 41.1 only to the two required initial phases $x_0\in\{1/2,\alpha\}$ at vertex $A$, with arbitrary initial mean $m_0$. The exact telescoping formula acquires the common initial offset $m_0-h(x_0-1/2)$. The same raw-phase triangle inequality, marker exclusion, and terminal loop repairs give

$$
\begin{aligned}
E_k(x_0,m_0)&=m_0+2k\lambda-h(x_0-1/2)-D(x_0+k\alpha),\\
O_k(x_0,m_0)&=m_0+(2k+1)\lambda+1/7-h(x_0-1/2)
                                      -D(x_0+(k+1)\alpha).
\end{aligned}
$$

Both phases satisfy $x_*<\alpha\le x_0\le1/2<x_*+\beta$. Thus at $k=0$ no nonexistent last loop is requested. The even expression at $k=0$ is the true empty-word minimum $m_0-|x_0-1/2|/2$, rather than $m_0$ when $x_0=\alpha$. The odd expressions end at $B$ as before. Marker-containing words have bound $m_0+N\lambda-h(x_0-1/2)-6/7$, while the even rotation and odd appended-$p_1$ candidates beat this after the same common initial offset. Hence these formulas are valid for every $k\ge0$ for exactly these two phases; no general initial-phase extrapolation is being made.

From physical start $B$ and $N\ge1$, the compulsory edge $p_2$ leaves $A$ with phase $1/2$ and mean $\lambda-1/7$. From physical start $C$, the compulsory edge $q_2$ clips $1/2$ to $\alpha$ and leaves mean $\lambda+1/11-(1/2-\alpha)/2$. Substituting these actual states into $E_k,O_k$, with the remaining horizon and its correct parity, gives all six displayed formulas. This includes their $k=0$ remainder cases. In particular the clipped start at $C$ is not replaced by a virtual initial phase without its actual mean cost.

Since $c_0+1/7>D_{\max}$, the even correction from $C$ is positive while those from $A,B$ are nonpositive. This proves the unique maximizing start at positive even horizons and its terminal $B$. At odd horizons the $A$ correction is positive because $1/7>D_{\max}$, whereas the $B$ correction is negative. This gives the stated free-start maximum, with the $C$ odd strategy ending at $A$. All corrections are bounded, proving the limiting rates.

Short cases are literal: $F_1=1/7+(7-5\sqrt2)/8$, attained by $p_1$ from $A$, and $F_2=1/7+1/11+3/4-\sqrt2/2$, attained by $q_2p_1$ from $C$. At $N=0$ all starts are allowed and cost zero.

The envelope comparisons and repair arguments include weak equality at every contact. The two actual orbits from $x_0=1/2,\alpha$ do not hit $x_*$ or $x_*+\beta$: compare the rational coefficients in $x_0+k\alpha-jL$ with those thresholds. For the free-start odd comparison, the rational coefficients of $D(1/2+n\alpha)$, $D(n\alpha)$, and $c_-(1/2-\alpha)$ lie in $(1/4)\mathbb Z$, by evaluating either algebraic branch of $g_*$. Equality of the $A,C$ odd values would therefore force $1/7-1/11=4/77\in(1/4)\mathbb Z$, impossible. This supplements the contact-inclusive proofs without removing their equality cases. $\square$

## 43. Provenance, independent audits and the remaining problem

Meyerovitch and Young, *Rationality and computability of the covering radius for sofic shifts*, arXiv:2603.21449v1, provide the literal offline maximin immediately before equation (6), its normalized limit in (6), and Question 6.1. Their displayed definition has Bob walks in $G$ and Alice walks in $H$, with all endpoints free; the preceding prose's placement of Bob in $H$ is a typographical mismatch. Prescribed Alice starts are extensions. The closed-threshold direction is an additional question, rather than an extra literal sentence of Q6.1. [Original game](https://arxiv.org/html/2603.21449v1#S4.E6) · [Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1)

Literature status is `literature-attested` for that source definition and question, and `repo-derived` for all results proved in §§38–42. No literature originality claim is made. Theory #229, merge `0077dccc307b9958f6857da5b584f915b93929ef`, owns the reachable-threshold and all-horizon complete simple reductions. Theory #235, merge `4c49c75d119ab0545064de12cfc9c59b673571da`, owns the duration-aware reset cutoff, logarithmic-excess obstruction, and generic finite affine upper-certificate framework with a separately executed lower witness. The preceding volume's §§17 and 27 and their cited full-guard pair proof already supply opposite-drift width geometry, slope calibration and aperiodic attainment without periodic attainment. The constructive finite all-adjacency test, its exact corridor guard realization, the primitive variable-clip rank-one-marker fixture, and its all-horizon/all-start formulas are the scope of this continuation. It does not claim a new general upper-certificate principle.

The immutable supplied [proof.txt](../q61-unreset-affine-certificate-next/proof.txt) supplies §§38–40, including its explicit source observation at main-repository revision `7568328c7bfa591673685fbdca7172145eed653c`. Its [independent audit](../q61-unreset-affine-certificate-next/audit.txt) found no substantive error, corrected “scores” to “phases” for the bounded coordinate, and required the full return-prefix/boundary coverage qualification now stated after Proposition 39.2. The proof and audit retain their own authorship and historical assertions about their production; their copied bytes are not rewritten as statements about this intake.

The [even-horizon derivation](../q61-unreset-affine-certificate-next/exact-even-horizons.txt), [odd-horizon derivation](../q61-unreset-affine-certificate-next/exact-odd-horizons.txt), and [free-start derivation](../q61-unreset-affine-certificate-next/exact-free-start-horizons.txt) supply §§41–42. Their separate [even audit](../q61-unreset-affine-certificate-next/exact-even-audit.txt) and [odd audit](../q61-unreset-affine-certificate-next/exact-odd-audit.txt) validate the terminal repairs, contacts and all-horizon claims. The independent free-start audit's [exact sections 1–5](../q61-unreset-affine-certificate-next/free-start-audit-sections-1-5.txt) supply a complete derivation including $N=0,1,2$, actual compulsory initial edges, terminal-image ties, and all-start comparisons. That audit reports checking the original source and library declarations at pin `f6f0beb1b0de8950b47af44c9a172afcff280a07`, including the complete-game free endpoints, common-suffix score dominance, virtual-start comparison and frequency/execution distinction. This intake uses those supplied mathematical sources without claiming to have compiled those declarations.

The supplied finite verification has these precise bounds. The original [unchanged replay](../q61-unreset-affine-certificate-next/replay.py) checks 15 exact branch knots; 1,360 legal Alice words through length eight from all three vertices against all free-endpoint Bob walks; 510 short closed words for the strict periodic inequality; and 4,096 executed rotation returns, or 8,192 physical edges. The free-start auditor's [saved original replay result](../q61-unreset-affine-certificate-next/free-start-original-replay-result.json) records exit-success assertions for that run. Its [explicit original-fixture replay fields](../q61-unreset-affine-certificate-next/free-start-explicit-replay-results.json) record exact independent matrix-DP agreement for each prescribed Alice start through horizon 160, 1,360 short Alice words against all Bob paths, and at most eight total retained Pareto states in that finite run. Eight is an observed finite-run maximum, not a theorem of a finite normalized-score quotient. These selected fields exclude perturbation results and are identified as selections, not as an unchanged copy of their parent JSON.

The even auditor additionally reports 10,920 legal Alice words through horizon twelve, including 10,668 with markers, 168 Alice words against all Bob paths through horizon six, 1,024 rotation returns with 574 maximizing switches (150 with first-edge clipping), and 24 Pell powers. The odd auditor reports 43,689 legal words through horizon fourteen, constructed optima through $k=1024$, and 1,031 contact and phase checks. These are attributed saved audit results; the infinite assertions rely on the proofs above, rather than extrapolation from those finite checks.

Production context: the supplied theorem, supplement and independent audits were prepared in their existing research sessions; only the free-start audit explicitly identifies its method as Theory-first Codex CLI reasoning without workers, Pro or Lean. The present delivery was edited and ingested directly by Codex using `theory-volume-template` and `codex-theory-ingest`, with no new workers or multi-seat consensus. The intake checks the literal matrix recurrence, corridor joins, terminal corrections, initial states, proof-bearing atom bytes and staged manuscript capacity. Build and publication-worker results are separate operational evidence and are not mathematical proof inputs. Existing source licenses and attribution are retained; no new license or external authorship is imputed.

Theorem 39.1 and Proposition 39.2 are sufficient tests, without a certificate-existence or termination theorem for arbitrary inputs. The exact finite-horizon formulas concern only the unmodified five-edge fixture. They do not justify keeping a fixed list of rotation candidates for altered matrices, and they do not replace the exact score-vector method by coordinatewise maxima assembled from different Alice words. Actual-vector dominance at the same time and Alice vertex is valid through a common suffix by monotonicity, as already known from the endpoint-envelope method. The separately authored perturbed-rate bound, the free-start audit's sections 6 onward, and live subsequent work are reserved for separate review and are not ingested here. General Q6.1 field membership remains open. This sufficient class supplies no unrestricted threshold algorithm and does not alter the prior exact-output, strict-positivity and zero-equality hardness results in Theorem 22.1; on that nonnegative hard family a closed comparison $V\le0$ is the same zero test. No formalization, freezing, or remote acceptance is asserted by this local manuscript.

## 追加锚（本行以下为增补区）

## 44. A positive clipping parameter in the primitive physical fixture

This append continues §§38–43 at [Theory #243](https://github.com/the-omega-institute/trureturing-source-theories/pull/243), merge `c4b3d418930cf31e10d6b5b990d2214fa0870c2e`. It changes the input of Theorem 40.1 by one payoff entry and proves new statements about that parameterized input. The unmodified all-horizon formulas in §§41–42 retain their original scope. Sections 45–46 give a terminating exact reduction and polynomial bit complexity for this fixed family; §§47–48 give two exact plateaux; §49 proves oscillation of its normalized small-parameter loss. Section 50 separates proof contributions, independent audits and formalization status. Earlier manuscript bytes and claims are not revised.

Write

$$
t=\sqrt2,\quad a=t-1,\quad b=1-t/2,\quad L=t/2=a+b,\quad
\lambda=(t-1)/8,\quad h=t/4,\quad c_\pm=1/2\pm h=(2\pm t)/4.
$$

Fix $0<e<b$ and put $u=a+e$. Alice has exactly the five edges below. Bob has two vertices, $0,1$, and one edge for every ordered pair, including loops. Put $k_A=0$, $k_B=1/7$, $k_C=-1/11$.

$$
\begin{array}{c|c|c|c|c}
f&\text{Alice edge}&d_f&g_f&[l_f,U_f]\\\hline
p_1&A\to B&a&\lambda+ha+1/7&[0,1]\\
p_2&B\to A&0&\lambda-1/7&[u,L]\\
q_1&A\to C&-b&\lambda-hb-1/11&[0,1]\\
q_2&C\to A&0&\lambda+1/11&[0,a]\\
r&A\to A&0&\lambda-1&[0,0]
\end{array}
$$

The literal payoff matrix, with Bob source in the row and destination in the column, is

$$
M_f=\begin{pmatrix}
g_f+d_f/2&g_f+d_f/2+1/2-l_f\\
g_f-d_f/2+U_f-1/2&g_f-d_f/2
\end{pmatrix}.
$$

Only $M_{p_2}(0,1)$ changes from Theorem 40.1, by $-e$. All intervals are valid because $0<a<u<L<1$. Every ordered Alice vertex pair connects in exactly two edges, using $r$ to pad at $A$, and Bob connects in one. Thus both graphs remain primitive. All payoffs are in $K=\mathbb Q(t)$ when $e\in K$.

For a complete legal Alice word $w$, define conditional Bob scores by $v^{(0)}=(0,0)$ and $v'_j=\min_i(v_i+M_f(i,j))$, and put $B_e(w)=\min_jv_j^{(|w|)}$. Let $V_N(s;e)$ maximize this quantity over legal $N$-edge Alice words starting at $s$, with free terminal vertex, and let $F_N(e)=\max_sV_N(s;e)$. Both Bob endpoints are free. This dynamic programming evaluates the offline minimum after Alice's entire word has been fixed: induction splits compatible Bob walks at their last edge. It does not require an online Bob policy. All zero-horizon values are zero.

**Lemma 44.1 (Exact physical losses and complete return choices).** At every Alice start the actual phase and mean are $z=v_0-v_1+1/2=1/2$ and $m=(v_0+v_1)/2=0$. For a physical edge put $R_f=z+d_f-z'$. Then

$$
\begin{aligned}
z'&=\operatorname{clip}_{[l_f,U_f]}(z+d_f),&m'-m&=g_f-|R_f|/2,\\
\ell_f&=|R_f|/2-hR_f+\mathbf1_{f=r}\ge0,&
m'-m&=\lambda+h(z'-z)+k_{\rm target}-k_{\rm source}-\ell_f.
\end{aligned}
$$

Consequently every actual $N$-edge word has the exact free-terminal readout

$$
B_e(w)=N\lambda-C_e(w)+k_{\rm end}-k_{\rm start}+g_*(z_{\rm end}),\qquad
C_e(w)=\sum_f\ell_f,\quad
g_*(z)=h(z-1/2)-|z-1/2|/2.\tag{44.1}
$$

At visits to $A$ the phase is in $[0,L]$. The complete return words $P=p_1p_2$, $Q=q_1q_2$ and the marker $r$ have physical durations $2,2,1$ and maps and losses

$$
\begin{aligned}
P(x)&=\operatorname{clip}_{[u,L]}(x+a),&
\ell_P(x)&=\begin{cases}c_+(e-x)&x<e,\\0&e\le x\le b,\\c_-(x-b)&x>b,\end{cases}\\
Q(x)&=\max(0,x-b),&\ell_Q(x)&=c_+(b-x)_+,\\
r(x)&=0,&\ell_r(x)&=1+c_-x.
\end{aligned}\tag{44.2}
$$

*Proof.* Write $v_0=m+(z-1/2)/2$, $v_1=m-(z-1/2)/2$ and $y=z+d_f$. The two column minima are

$$
v'_0=m+g_f-1/4+y/2-(y-U_f)_+,\qquad
v'_1=m+g_f+1/4-y/2-(l_f-y)_+.
$$

Because $l_f\le U_f$, these give the clipping and mean identities. Substitute $g_f=\lambda+hd_f+k_{\rm target}-k_{\rm source}-\mathbf1_{f=r}$ and telescope. All output phases are in $[0,1]$, so $g_*\le0$, $|g_*|\le c_+/2$ and $|k_{\rm end}-k_{\rm start}|\le18/77$. Thus the endpoint contribution in (44.1) has absolute value less than one, uniformly in $e,w,N$.

Compose both constituent physical edges to obtain (44.2). A low $P$ has just the negative $p_2$ residual $x-e$. If $p_1$ also clips above $1$, its residual and $p_2$'s upper residual are both positive and sum to $x+a-L=x-b$. For $Q$ only $q_1$ can clip; its output is at most $a$, so $q_2$ adds no loss. Every incoming $p_2,q_2,r$ outputs a phase in $[0,L]$. From initial $B$, the compulsory $p_2$ outputs $\max(1/2,u)$; from initial $C$, $q_2$ outputs $a$. These include the tie $u=1/2$ with the actual mean cost already in (44.1).

All strict return clips end in the three distinct physical reset phases $\mathcal R=\{0,L,u\}$. At $x=e$, zero-loss $P$ reaches $u$; at $x=b$, the two zero-loss choices reach respectively $L$ and $0$. Keep both outputs, although they agree on the circle. At $x=1-a$, $p_1$ has exactly zero residual at its upper endpoint. Every zero-loss return is rotation by $a$ modulo $L$, and there is no zero-loss return in $[0,e)$. These statements retain all contacts and intermediate physical costs. $\square$

## 45. Finite closure, attained exact values and quadratic loss

**Theorem 45.1 (Finite reduction for every positive parameter).** For every real $0<e<b$, the actual reachable return phases have a finite invariant graph $\mathcal F_e$, with all three choices in (44.2) retained. Its minimum cycle loss per physical edge is

$$
\rho(e)=\min_C\frac{\sum_C\ell_Z(x)}{\sum_C d_Z}>0,\qquad
d_P=d_Q=2,\quad d_r=1.\tag{45.1}
$$

The original free-start limit and every prescribed-Alice-start limit exist, agree, and satisfy $V(e)=\lambda-\rho(e)$. A legal finite prelude followed by a genuine periodic phase itinerary attains this rate at all physical horizons. For $e\in K$, this is a terminating exact algorithm and $V(e)\in K$. For arbitrary real $e$, the assertion is a finite mathematical characterization using exact comparisons, with no algorithm asserted for unrepresented reals.

*Proof.* Put $\omega=a/L=2-t$. For a nearest integer $p$ to $q\omega$, the nonzero integer $(p-2q)^2-2q^2$ gives

$$
\|q\omega\|\ge\frac1{2tq+1/2}\ge\frac1{4q},\qquad q\ge1.\tag{45.2}
$$

For any integer $N\ge2$, pigeonholing and reducing the resulting fraction give coprime $p,q$ with $N/4\le q\le N$ and $|\omega-p/q|\le1/(Nq)$. Indeed reduction preserves the error bound $|q\omega-p|\le1/N$, and (45.2) supplies the lower bound on $q$. The first $q$ orbit positions are within circular distance $1/N$ of a permutation of the uniform $q$-grid. Their cover radius is at most $1/N+1/(2q)\le3/N$, uniformly after any initial shift. Therefore, for

$$
N_e=\lceil24L/e\rceil,
$$

some incoming phase with index less than $N_e$ lies in $[3e/8,5e/8]$.

Starting at $0,L,u,1/2$, follow every zero-loss chain until a reset phase, the split $b$, or a phase in $[0,e)$; include the reached phase and all its outgoing returns. At $b$ keep both reset choices; at $e$ keep zero $P$ to $u$. All other choices reset. The hitting estimate makes every continuing chain finite, so their union is invariant under every choice. From $B$ the first phase is $1/2$ or $u$, and from $C$ it is $a=Q(L)$, so all true starts are included. Retain only reachable vertices. In fact every reset phase is reachable from every Alice start: take $P$ from $A$, $p_2P$ from $B$, or $q_2P$ from $C$ to reach $L$, then $r$ to reach $0$ and $P$ to reach $u$ when needed.

A zero-loss nonempty cycle would give a positive integer multiple of the irrational rotation equal to zero modulo $L$. Hence every cycle has positive loss and meets $\mathcal R$. Remove cycles successively from a finite path. Their losses are at least $\rho$ times their actual durations; the remaining simple path has duration at most $2(|\mathcal F_e|-1)$ and nonnegative loss. In an arbitrary physical word remove its compulsory first edge if it starts at $B$ or $C$, and its final edge if it is an unfinished $P$ or $Q$. At most two physical edges are removed, with nonnegative losses. For $N\ge2$,

$$
C_e(w)\ge\rho(e)(N-2|\mathcal F_e|),\qquad
F_N(e)\le N(\lambda-\rho(e))+1+2\rho(e)|\mathcal F_e|.\tag{45.3}
$$

Conversely reach a minimizing cycle and repeat its actual physical word. Its phase and Alice vertex return, so both Bob scores gain the same scalar $T\lambda-C$ each period. The finitely many within-period positions have bounded corrections. Prefixes of this single infinite legal word therefore attain the rate at every physical horizon, including odd horizons and incomplete returns. Formula (44.1) proves the matching limit. The explicit preludes transfer attainment to every prescribed start. Enumerating a finite graph and its simple cycles uses only effective exact arithmetic and signs in $K$ for field inputs. This proves all assertions. $\square$

**Proposition 45.2 (Regularity and two-sided quadratic scale).** On $(0,b)$, $V$ is nonincreasing and $1/2$-Lipschitz. It has finitely many affine pieces on every compact subinterval. Throughout that interval,

$$
\frac{c_-e^2}{400L}\le\lambda-V(e)=\rho(e)\le\frac{2c_+e^2}{L}.\tag{45.4}
$$

*Proof.* Increasing $e$ to $e'$ decreases only one $p_2$ entry. Every legal $N$-edge Alice word contains at most $\lceil N/2\rceil$ copies of $p_2$. Pointwise comparison for every Bob walk survives the inner minimum and outer maximum, giving $0\le V(e)-V(e')\le(e'-e)/2$ after division by $N$ and passage to the proved limits. On a compact interval bounded away from zero, $N_e$ is uniformly bounded. Every candidate phase is a reset or start origin plus a bounded sum of $a,-b$, hence affine in $e$. There are finitely many guard, collision and reachability cells. On each cell the graph and its simple cycles are fixed, with affine costs and fixed positive integer durations. Their lower envelope is finite piecewise affine. The Lipschitz bound supplies continuity at all cell boundaries.

For the upper bound on $\rho$, use the zero rotation when $x\ge e$, choosing $Q$ at $b$, and low $P$ in $[0,e)$. Every hole visit resets to $u$. From $u$, if $j$ zero macros precede the first hole phase $x_j$, then $x_j\equiv e+(j+1)a\pmod L$. Thus $\|(j+1)\omega\|\le e/L$ and (45.2) gives $j+1\ge L/(4e)$. The resulting actual cycle has duration $2(j+1)$ and one loss at most $c_+e$, proving the upper estimate.

For the lower estimate consider any block of $N_e$ macros. A marker costs at least one. Without markers, the signed residual of a $P$ or $Q$ has absolute value at most its loss divided by $c_-$. If the block's total loss were less than $c_-e/8$, all incoming phases would stay within circular distance $e/8$ of the ideal rotation from its first phase. The hitting estimate puts one ideal incoming phase in $[3e/8,5e/8]$ before the last macro, so the actual phase lies in $[e/4,3e/4]$, an ordinary interval inside $(0,L)$. There $P$ costs at least $c_+e/4$ and $Q$ costs at least $c_+(b-3e/4)>c_+e/4$, a contradiction. Each block therefore loses at least $c_-e/8$. Each macro lasts at most two physical edges and $N_e<25L/e$. Partitioning into such blocks, discarding a bounded remainder and using (45.3), gives $\rho\ge c_-e/(16N_e)\ge c_-e^2/(400L)$. $\square$

## 46. Polynomial bit complexity with a succinct executed itinerary

**Theorem 46.1 (Exact binary-input computation for this fixed family).** Given $e\in K$ in binary rational-coefficient representation with $0<e<b$, an algorithm computes the exact field value $V(e)$ and a succinct legal attaining itinerary in time polynomial in the input bit length. The itinerary specifies a constant-length actual-start prelude and at most three reset-return legs by binary run lengths and exit types. Expanding its physical period is not required to take polynomial time or length.

*Proof: stopping times and return arcs.* Put $e=(A+Bt)/D$ with integers $A,B$ and $D>0$. Choose a power of two $H\ge2\max(1,|A|,|B|,D)$. The nonzero integer norm gives $e>1/(3H^2)$, including when its two coefficients nearly cancel. Set

$$
J=128H^2+4\ge N_e,\qquad \log J=O(\operatorname{bits}(e)).\tag{46.1}
$$

For each reset origin $s\in\mathcal R$, take the canonical zero continuation $P$ for $e\le x<b$ and $Q$ for $x\ge b$. At $x=e$, $P$ is uncut; its output $u$ may either end a return or continue canonically. Let $J_s$ be the first incoming canonical phase in $[0,e)$. For $s=0,u$ and $j\ge0$, and for $s=L$ and $j\ge1$, use the unique representative

$$
x_j=s+ja-kL,\qquad 0\le x_j<L,\qquad |k|\le2J+2.\tag{46.2}
$$

Handle $s=L,j=0$ separately as the physical phase $L$, not $0$. Binary search on the monotone predicate “there are integers $0\le j\le M,k$ satisfying (46.2) and $x_j<e$” computes $J_s$ by two-variable integer feasibility, with $j\ge1$ imposed for $s=L$. Minimality of $J_s$ ensures that every preceding canonical step is an actual zero-loss move; no exponentially long guard list is assumed without proof.

At each $0\le j\le J_s$, the complete reset exits are

$$
\begin{array}{c|c|c|c|c}
\text{exit}&\text{guard}&\text{destination}&\text{cost}&\text{exit duration}\\\hline
P\text{ low}&x_j\le e&u&c_+(e-x_j)&2\\
P\text{ upper}&x_j\ge b&L&c_-(x_j-b)&2\\
Q\text{ low}&x_j\le b&0&c_+(b-x_j)&2\\
r&\text{all }x_j&0&1+c_-x_j&1
\end{array}\tag{46.3}
$$

The total leg duration is $2j$ plus the exit duration. Weak guards include zero returns at $e,b$. At $L,j=0$ evaluate directly: the reset exits are upper $P$ and $r$, while $Q$ continues canonically. A canonical prelude crossing an earlier zero-loss reset is still a legal physical walk. Conversely every first return to $\mathcal R$ consists of canonical zero steps and one of (46.3). Every phase cycle meets $\mathcal R$ by Theorem 45.1. Thus the three-vertex return multigraph has exactly the same minimum duration-weighted loss quotient as the full phase graph: each arc expands legally, and each physical cycle splits at its reset visits. A minimizing simple reset cycle has at most three legs. All roots are genuinely reachable from $A$ by $r,P,rP$, respectively.

*Proof: exact fixed-dimensional feasibility.* For a fixed rational dyadic threshold $r_0$, enumerate the constant number of simple reset-cycle patterns, exit types and exceptional $L,j=0$ cases. Each ordinary leg uses two integer variables $j_i,k_i$, so there are at most six. Impose (46.2), $j_i\le J_{s_i}$, the literal exit guards and

$$
\sum_i\bigl[\operatorname{cost}_i(x_i)-r_0(2j_i+d_i)\bigr]\le0.\tag{46.4}
$$

These are linear constraints over $K$ because $r_0$ is fixed in each query. Strict representative and hole guards remain strict.

To reduce them to rational ILP, clear a positive common denominator in each constraint. On the known integer box its value is $f=U+Vt$ with integer $|U|,|V|\le B_0$, where $B_0$ is bounded by the cleared coefficients and box sizes without enumerating points. Put $M=\max(1,B_0)$. If $f\ne0$, its integer norm implies $|f|\ge1/(3M)$. Choose rational $\alpha$ with $|\alpha-t|<1/(20M^2)$ and set $\gamma=1/(10M)$. Then, at every integer point of the box,

$$
\begin{aligned}
f\ge0&\iff U+V\alpha\ge-\gamma,&f>0&\iff U+V\alpha\ge\gamma,\\
f\le0&\iff U+V\alpha\le\gamma,&f<0&\iff U+V\alpha\le-\gamma.
\end{aligned}\tag{46.5}
$$

Indeed the approximation error is below $1/(20M)$, and nonzero signs are separated by $1/(3M)$. At zero, irrationality forces $U=V=0$, so the approximate expression is exactly zero too. Obtain $\alpha$ by integer square root of $2\cdot2^{2p}$ divided by $2^p$, with $2^p>20M^2$. All coefficients, box bounds and precision have polynomial bit length. Lenstra's fixed-dimensional rational integer programming theorem applies, in dimension two for stopping times and at most six for cycle queries. Constructive feasibility returns integer witnesses; coordinate bisection also recovers them from a decision implementation in polynomially many queries. [Lenstra, *Integer Programming with a Fixed Number of Variables*, Mathematics of Operations Research 8(4), 538–548 (1983)](https://doi.org/10.1287/moor.8.4.538)

*Proof: explicit separation and exact recovery.* Set $W=16H(J+2)$. In the integer box, (46.2) has coefficient numerators at most $W$ over $2D$. Each exit cost has coefficient numerators at most $8W$ over $8D$. Summing at most three legs, with total duration $1\le T\le6J+6$, gives every candidate quotient in the form

$$
r=\frac{F+Gt}{E},\qquad E=8DT>0,\qquad
|F|,|G|,E\le M_0:=1024H(J+2).\tag{46.6}
$$

For clarity, the phase numerator pairs are $(-2Dj,2Dj-Dk)$ at $s=0$, $(-2Dj,D+2Dj-Dk)$ at $s=L$, and $(2A-2D-2Dj,2B+2D+2Dj-Dk)$ at $s=u$. Multiplication by $2\pm t$ gives the asserted cost bounds, including the marker's additional integer term. Two distinct quotients therefore differ by a nonzero quadratic numerator with coefficients at most $2M_0^2$ over a denominator at most $M_0^2$. The norm bound gives the explicit separation

$$
|r_1-r_2|\ge\sigma:=\frac1{6M_0^4},\qquad
\log(1/\sigma)=O(\operatorname{bits}(e)).\tag{46.7}
$$

Bisection begins at infeasible threshold $0$, since all cycles have positive loss, and feasible threshold $1$, supplied by $r$ at root $0$. Keep an infeasible lower and feasible upper endpoint until their distance is less than $\sigma$. This takes $O(\operatorname{bits}(e))$ queries with dyadics of that bit length. A witness from the final feasible upper query has an exact quotient in the same bracket as $\rho$. Separation forces equality. Output $V=\lambda-\rho$ and the at most three legs with binary $j_i,k_i$ and exit types. On a leg execute $j_i$ canonical zero macros, then its specified exit. The guards, first-hole bound and matching reset endpoints certify every join. Use $r,P,rP$ to reach the starting root from genuine zero Bob scores; for $B,C$ prepend the physical routes to $L$ from Theorem 45.1 and then reach the required root. Theorem 45.1 supplies attainment at all horizons. Every encoded integer and the exact value have polynomial bit length. This proves the bit-time bound without expanding the finite phase graph or period. $\square$

## 47. The rational perturbation and a two-sided stable interval

**Theorem 47.1 (Exact value at and around $e=1/20$).** For every

$$
e\in I=[499/10000,501/10000],\qquad
V(e)=\frac{29-17t}{96},\qquad \rho(e)=\frac{29t-41}{96}.\tag{47.1}
$$

An attaining physical itinerary from $A$ is $PW^\infty$, where

$$
W=QQPQPQQPQPQP
$$

has 24 physical edges. The value and rate attainment hold with every prescribed Alice start and with the original free start. Real parameters in $I$ have the same conclusion; field parameters retain $K$-valued payoffs. No maximality of $I$ is asserted.

*Proof of the finite upper certificate.* At $e_0=1/20$ the complete $A$-phase closure consists of four disjoint chains. The lists give all indices $j$, beginning at zero:

$$
\begin{array}{c|c|l}
\text{origin}&x_j&\text{coefficient list}\\\hline
0&0&\text{singleton}\\
L&-j+c_jt/2&c=(1,2,3,5,6,8,9,10,12,13,15,16,17)\\
u&e-1-j+d_jt/2&d=(2,3,5,6,8,9,10,12,13,15,16,17,19,20,22,23,24)\\
S&1/2-j+f_jt/2&f=(0,1,3,4,5)
\end{array}\tag{47.2}
$$

There are 36 distinct phases. Every nonlast step is the zero rotation; each terminal phase is in $[0,e_0)$. The nonzero terminal phases are $17t/2-12$, $12t-339/20$, and $5t/2-7/2$. No phase equals $e_0$ or $b$. Every alternative choice resets, so this is exhaustive, including all actual starts.

Put $\rho=(29t-41)/96$ and

$$
D_0=(994-703t)/240,\quad D_L=(-194+137t)/240,\quad D_u=0,\quad D_S=1,
\qquad D(x_j)=D_{\rm origin}-2j\rho.
$$

The desired inequality for every phase and each $Z=P,Q,r$ is

$$
\ell_Z(x)-\rho d_Z+D(x)-D(Z(x))\ge0.\tag{47.3}
$$

Translations give equality. For a reset exit at index $j$, substitute $\ell_Z(x_j)-\rho(2j+d_Z)+D_{\rm origin}-D_{\rm target}$. The exhaustive group minima, over all admissible indices of each type, are:

$$
\begin{array}{c|c|r|c}
\text{origin}&\text{exit}&\text{minimizing }j&\text{minimum}\\\hline
0&r&0&1-\rho\\
0&Q\text{ low}&0&1/4-2\rho\\
0&P\text{ low}&0&(241-169t)/48\\
L&r&12&(-1691+1535t)/480\\
L&Q\text{ low}&4&(17-5t)/240\\
L&P\text{ upper}&11&0\\
L&P\text{ low}&12&(2897-2045t)/240\\
u&r&16&(-1691+1535t)/480\\
u&Q\text{ low}&3&0\\
u&P\text{ upper}&15&0\\
u&P\text{ low}&16&(817-577t)/48
\end{array}\tag{47.4}
$$

Every nonzero entry is positive by exact rational squaring; for the close positive differences the integer norm certificates are $959$, $28559$, and $1631$, respectively. In the $S$ chain every nontranslation exit has residual at least $1-10\rho>0$, since its index is at most four and reset potentials are nonpositive. Thus all 108 choices satisfy (47.3); 35 are tight. The potential lies in $[-1,1]$. Removing at most the two physical boundary edges and telescoping gives, for every legal word with $N\ge2$,

$$
C_e(w)\ge\rho(N-2)-2,\qquad B_e(w)<N(\lambda-\rho)+3.\tag{47.5}
$$

*Proof on the whole interval.* Put $q=e-e_0$. Retain the phase formulas (47.2) and replace the reset potentials by

$$
D_0(e)=D_0-c_+q,\qquad D_L(e)=D_L+c_-q,\qquad D_u(e)=0,\qquad D_S(e)=1.
\tag{47.6}
$$

Every guard comparison and phase difference is affine in $e$. Direct exact endpoint substitution preserves their signs and all 36 labels' distinctness. For reference, the least nonzero guard distances in chains $0,L,u,S$, respectively, are

$$
\begin{array}{c|c|c}
&e=499/10000&e=501/10000\\\hline
0&499/10000&501/10000\\
L&17t/2-12&17t/2-12\\
u&49501/10000-7t/2&49499/10000-7t/2\\
S&35499/10000-5t/2&35501/10000-5t/2
\end{array}
$$

All are positive by rational squaring. Every pairwise phase order also agrees at both endpoints; the least pair distances are the two displayed $u$-row expressions. Hence the same successors and branch types apply throughout $I$. For (47.4), the minima change by $q$ exactly in the groups $L:r,Q\text{ low},P\text{ low}$ and $u:r$, and by zero in all other groups. Within each group this derivative holds for every exit index. Each positive minimum with derivative one exceeds $1/10000$. Thus the three additional tight exits stay tight, all positive residuals remain nonnegative, and the $S$ bound still holds because $D_0(e),D_L(e)<0$. Equivalently, all 108 affine residuals are nonnegative at both endpoints; the least positive one there is $(t-1)/48$. The potential remains in $[-1,1]$, so (47.5) holds throughout $I$.

*Proof of the matching physical lower itinerary.* From $L$, $W$ follows the first twelve phases of the $L$ chain. It has five $P$'s and seven $Q$'s. The first eleven macros are uncut; only the final $p_2$ clips, with positive residual $\delta=17t/2-12=5a-7b$, returning to $L$. Its preceding $p_1$ has output $9t-12<1$, so this is the sole strict physical clip. Every $P$ input is at least $5t-7>501/10000$. Therefore the same execution is valid throughout $I$, with loss $c_-\delta=(29t-41)/4=24\rho$ and common score gain $(29-17t)/4$.

From actual $A$ scores $(0,0)$ the prelude $P$ reaches $L$, with mean $1/2-t/4$. In particular the literal boundary-horizon formula is

$$
B_e(PW^n)=3/4-t/2+n(29-17t)/4,\qquad n\ge0.\tag{47.7}
$$

The finite set of within-period score corrections proves the same limiting rate at every physical horizon. From $B$ use $p_2P$ and from $C$ use $q_2P$, including their actual finite score costs. Combining with (47.5) proves (47.1).

The exact gap $\rho>(2-t)/128000$ sharpens the earlier perturbation bound reserved in §43. The nearby equality $e=5-7t/2$ is a collision/guard boundary of this disjoint 36-label description; it is not asserted to be the end of $W$'s optimality. Its first lower-$P$ guard contact instead occurs at $e=5t-7$. Neither is used to claim a maximal stability interval. $\square$

## 48. An exact plateau for large perturbations

**Theorem 48.1 (The large-parameter plateau).** For $1/4\le e<b$,

$$
\rho(e)=r_*:=\frac{5t-7}{16},\qquad V(e)=\frac{5-3t}{16}.\tag{48.1}
$$

The physical cycle $QP$ from $L$ attains this value after a legal prelude, with duration four. The endpoint $e=b$ is not included.

*Proof.* In fact $QP$ is executable for every $0<e<b$: $Q$ takes $L$ to $a$, then upper $P$ returns to $L$. Its only loss is $c_-(a-b)=4r_*$. It is reachable from the actual $A$ start by $P$, so $\rho(e)\le r_*$. By Proposition 45.2, $\rho$ is nondecreasing. It suffices to certify equality at $e=1/4$.

The complete chains there are

$$
\begin{array}{c|l}
0&[0]\\
L&[L,a,a-b]\\
u&[a+1/4,a+1/4-b,a+1/4-2b]\\
S&[1/2,1/2-b].
\end{array}
$$

Their nine phases are distinct; every nonlast step is uncut $Q$, and every alternative resets. They cover all true starts. Set $D_0=D_u=D_S=0$, $D_L=(-10+7t)/16$ and $D(x_j)=D_{\rm origin}-2jr_*$. The minima of $\ell_Z(x)-r_*d_Z+D(x)-D(Z(x))$ over all three choices at each phase, in the displayed chain order, are

$$
\begin{array}{c|l}
0&[1-9t/16]\\
L&[0,0,(19-13t)/8]\\
u&[0,0,(25-17t)/8]\\
S&[0,(30-21t)/16].
\end{array}
$$

These are exhaustive minima of 27 inequalities. Positivity follows respectively from $16^2>2\cdot9^2$, $19^2>2\cdot13^2$, $25^2>2\cdot17^2$, and $30^2>2\cdot21^2$. Telescoping, retaining the physical durations $2,2,1$ and at most two boundary edges as before, gives $\rho(1/4)\ge r_*$. Monotonicity and the same $QP$ cycle prove (48.1). $\square$

## 49. An all-n Farey–Pell sandwich and oscillating quadratic loss

**Theorem 49.1 (Whole-sector bounds against every phase cycle).** Put $\eta=t-1$, $\beta=t+1=1/\eta$, $\tau=\eta^2=3-2t$ and define

$$
\begin{gathered}
q_0=0,\ q_1=2,\ q_{n+1}=6q_n-q_{n-1},\qquad
p_0=-1,\ p_1=1,\ p_{n+1}=6p_n-p_{n-1},\\
\delta_n=L\tau^n,\qquad
m_n=(q_{n+1}-q_n)/2,\qquad k_n=(p_{n+1}-p_n)/2.
\end{gathered}
$$

For every $n\ge2$ and every real parameter in the whole sector $t\delta_n<e\le(2+t)\delta_n$,

$$
\frac{c_+\eta\delta_n}{2m_n}\le\rho(e)\le\frac{c_-\delta_n}{2q_n}.\tag{49.1}
$$

*Proof of the arithmetic cutoff.* Suppress the subscript $n$ and put $d=\eta\delta$. The recurrence gives integer $m,k$ and exact identities

$$
\begin{gathered}
qa-pL=\delta,\qquad kL-ma=d,\qquad qk-pm=1,\\
q\delta=(1-\tau^{2n})/4,\qquad
R:=m/q,\quad R+\eta=2t/(1-\tau^{2n}),\quad
\beta<R\le5/2.
\end{gathered}\tag{49.2}
$$

For example $q=(\tau^{-n}-\tau^n)/(2t)$; the determinant follows from the invariant $q_np_{n+1}-p_nq_{n+1}=2$. Thus $p/q<a/L<k/m$ are Farey neighbors. For $1\le i<q$ let $j=\lfloor ia/L\rfloor$ and $\Delta=ia-jL\in(0,L)$. In the unimodular basis write $(i,j)=A(q,p)+B(m,k)$. With $v=\Delta/\delta$,

$$
i/q=A+BR,\qquad v=A-\eta B,\qquad B=(i/q-v)/(R+\eta).
$$

If $0<v<3+\eta=2+t$, these bounds force $-2<B<1$. The case $B=0$ makes $i/q$ an integer, impossible. If $B=-1$, then $R<A<R+1$ and $2<R\le5/2$, so $A=3$ and $v=3+\eta$, also impossible. Equality occurs at $i=3q-m\in(0,q)$, whose residue $(3+\eta)\delta$ lies below $L$. Therefore

$$
\min_{1\le i<q}(ia\bmod L)=(2+t)\delta.\tag{49.3}
$$

*Proof of the upper cycle and full-cycle lower bound.* All sector parameters are in $(0,b)$: their largest possible value is $(2+t)L\tau^2=\eta^3=5t-7<b$. From $L$ take $q-1$ canonical zero rotations, then upper $P$ on macro $q$. Every intermediate residue is at least $e$ by (49.3), including the permitted equality $x=e$ at the sector's upper endpoint. The final incoming phase is $b+\delta$ and $P$ returns to $L$ with loss $c_-\delta$. This reachable cycle has duration $2q$ and proves the upper bound.

To bound every competitor, count the complete reset closure. The $L$ zero chain has at most $q+1$ phases, since its ideal phase at index $q$ is $\delta<e$. From $u=e+a$ the ideal phase at index $m-q-1$ is

$$
e+(m-q)a\bmod L=e-(\delta+d)=e-t\delta\in(0,e).
$$

Thus its chain has at most $m-q$ phases; the $0$ chain is a singleton. Earlier resets or ties only shorten these chains, with both $b$ outputs already reset roots. The closure has at most $m+2$ vertices, allowing overlaps. Every cycle meets a reset root, so additional actual-start transients cannot supply another cycle. A simple cycle therefore has at most $m+2$ macros.

A marker cycle has quotient at least $1/[2(m+2)]>c_-\delta/(2q)$: for $n\ge2$, $q\ge12$, $m+2<3q$, $\delta<1/2$, and $c_-<1/2$ imply $c_-\delta(m+2)<q$. For a marker-free cycle with $N$ macros and $K$ occurrences of $Q$, let $R_+,R_-$ sum positive and absolute negative signed macro residuals. Phase periodicity and the literal losses give

$$
\Delta=Na-KL=R_+-R_-,\qquad C=c_-R_++c_+R_-,\qquad \Delta\ne0.\tag{49.4}
$$

Here $N\le m+2<q+m$. Any fraction $J/I$ strictly between $p/q$ and $k/m$ has positive integer coefficients $A=kI-mJ$, $B=qJ-pI$ in the same basis, so $I=Aq+Bm\ge q+m$, even without reducing $J/I$. Therefore $K/N\le p/q$ or $K/N\ge k/m$. In the first case $\Delta/N\ge\delta/q$, so $C/(2N)\ge c_-\delta/(2q)$. In the second $-\Delta/N\ge d/m$, so $C/(2N)\ge c_+d/(2m)$. Finally $c_+/c_-=\beta^2$, $d=\delta/\beta$ and $m/q>\beta$ show that this latter bound is smaller than the former. Marker cycles already exceed the upper bound. Weighted decomposition of arbitrary closed walks proves (49.1) for all cycles, not merely the displayed upper itinerary. $\square$

**Corollary 49.2 (Distinct limits and an interval of subsequential limits).** For every fixed $t<s\le2+t$,

$$
\lim_{n\to\infty}\frac{\lambda-V(s\delta_n)}{(s\delta_n)^2}
=\frac{2c_-}{s^2}.\tag{49.5}
$$

In particular the exact field sequences $e_n=2\delta_n$ and $e_n=3\delta_n$ give the distinct limits $(2-t)/8$ and $(2-t)/18$. Thus there is no universal coefficient $C$ with $\lambda-V(e)\sim Ce^2$ as $e\downarrow0$, even restricted to $e\in K$. The subsequential-limit set of $\rho(e)/e^2$ contains $[c_-\tau,c_-]$.

*Proof.* Divide (49.1) by $s^2\delta_n^2$ and use $q_n\delta_n\to1/4$ and $m_n/q_n\to\beta$. Both bounds tend to $2c_-/s^2$, uniformly in the stated sector. At $s=2+t$ this is $c_-\tau$; the choice $s_n=t+1/n$ realizes the limiting endpoint $c_-$. Continuity of $2c_-/s^2$ supplies every intermediate limit. For field-only parameters choose $s_n\in K$ tending to the desired real $s$ inside the sector and apply the same uniform bounds. This proves inclusion of the interval. It does not identify the entire limit set or its global liminf and limsup. $\square$

## 50. Sources, independent review and remaining scope

Meyerovitch and Young, *Rationality and computability of the covering radius for sofic shifts*, arXiv:2603.21449v1, supply the original offline game in §4 and Question 6.1. Their displayed finite-horizon formula has Bob in $\mathcal W_N(G)$, Alice in $\mathcal W_N(H)$ and all endpoints free; the preceding prose's placement of Bob in $H$ is a typographical mismatch. Equation (6) defines the limiting normalized value, not $F_N=NV$. Prescribed Alice starts are extensions. The paper's integer-payoff finite alphabet does not become finite merely by replacing integers with bounded elements of $K$; the positive hole and proved reset closure are the finiteness mechanism here. [Original game](https://arxiv.org/html/2603.21449v1#S4.E6) · [Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1)

Literature status is `literature-attested` for the original definition and for Lenstra's fixed-dimensional rational ILP theorem. The parameter-family results in §§44–49 are `repo-derived` ordinary mathematics. No literature originality claim is made. The underlying primitive fixture, its affine score gauge, the unperturbed irrational optimizer and the original finite-horizon formulas belong to §§38–42 and their attributed sources. This append supplies the positive clipping analysis and does not reattribute that earlier work.

The [exact-anchor proof](../next-q61-perturbed-exact-anchor-20261203/proof.txt) supplies the physical input, the 36-phase certificate and matching 24-edge itinerary at $1/20$. Its [parameter-family supplement](../next-q61-perturbed-exact-anchor-20261203/positive-clipping-parameter-family.txt) supplies the full positive-interval finite reduction, regularity, quadratic bounds, large plateau and polynomial bit-complexity argument. Both complete sources are preserved byte for byte. The supplement's final source identity is SHA-256 `f6c69ff5fc95fa74b42d26a4a02d70c930d2fa5447618fb76ab36802cd711984`; the exact-anchor proof's is `c8de81239d7a0d88804e7332c47b48c46bd33a6f05c9546a7a55df26f172ed16`.

The separate [certificate referee](../next-q61-perturbed-certificate-audit-20261203/proof.txt) independently reconstructs the literal matrices, all starts and exits, and contributes the two-sided stable interval and varying potential used in Theorem 47.1. Its checker imports none of the author's arithmetic or graph modules. The separate [family audit](../next-q61-positive-clipping-family-audit-20261203/proof.txt) checks endpoint and first-hole issues, all-start reachability and quadratic shadowing, and contributes the all-n Farey–Pell sandwich and oscillation theorem in §49. It also audits the supplement's subsequently added plateau and complexity sections. Its [intermediate](../next-q61-positive-clipping-family-audit-20261203/audited-input-intermediate.txt) and [final](../next-q61-positive-clipping-family-audit-20261203/audited-input-updated.txt) target snapshots retain the exact historical source versions; the final snapshot equals the supplement byte for byte.

The independently authored [final-scope referee](../next-q61-pell-and-bit-complexity-referee-20261203/proof.txt) endorses the all-n argument, large plateau and polynomial bit complexity, and supplies explicit height, precision, separation and witness bounds used in §46. It read the final family audit with SHA-256 `0162cc8b590d6a23c87e304b7175973fdfb20b402707e41bf656fa5530361ec9`, rather than substituting an earlier snapshot. Its own full proof has SHA-256 `f54168491642794a8ba8a09b5958b0f0b82972e83b38425b15a1ae665a178a87`. These independent audits have distinct proof and checking roles; they are not extra authorship attributed to Meyerovitch or Young.

The retained [anchor certificate](../next-q61-perturbed-exact-anchor-20261203/certificate.json) and [independent referee result](../next-q61-perturbed-certificate-audit-20261203/referee-results.json) record 36 return phases, all 108 macro inequalities (35 tight), 65 reset/marker exits, and an independently expanded physical graph with 90 states and 162 one-edge arcs. Every physical arc has a checked loss potential, and all outgoing legal choices are present. They also record 336 legal Alice words through horizon six against every Bob vertex sequence, including both endpoints, and the sole strict clip in $W$. The interval endpoint checks evaluate all 108 inequalities at each end of $I$, with affine interpolation providing the whole-interval conclusion. The author's `verify.py` generates a certificate; its successful execution alone does not validate the submitted JSON. The independent referee reports structural equality of the regenerated and submitted certificates and separately checks the submitted data without that generator. [Author verifier](../next-q61-perturbed-exact-anchor-20261203/verify.py) · [Required exact arithmetic module](../next-q61-perturbed-exact-anchor-20261203/exact_explore.py) · [Independent checker](../next-q61-perturbed-certificate-audit-20261203/referee_check.py)

The family audit's [base replay](../next-q61-positive-clipping-family-audit-20261203/replay-results.json), [endpoint/plateau replay](../next-q61-positive-clipping-family-audit-20261203/extra-replay-results.json) and [Pell replay](../next-q61-positive-clipping-family-audit-20261203/pell-replay-results.json) have matching legal cycles and exact potentials, including equality parameters $u=1/2$, $x=e$ and $x=b$. Its finite Pell samples cover $n=2,3,4,5$ for $s=2,3$; equality with the upper bound on those samples is not asserted for all $n$. [Replay source](../next-q61-positive-clipping-family-audit-20261203/replay.py)

The final referee's [independent checks](../next-q61-pell-and-bit-complexity-referee-20261203/audit-check.py) and [saved results](../next-q61-pell-and-bit-complexity-referee-20261203/audit-results.json) record all 27 plateau inequalities with literal matrix updates, 90 additional endpoint checks, Pell identities through $n=6$, 2,865 positive residues through $n=5$, twelve whole-sector tests for $n=2,3,4$, and 6,762 exact strict/weak sign-encoding tests including zero and close Pell differences. These finite replays support arithmetic and boundary handling. The infinite claims rest on the proofs, and the polynomial complexity rests on the checked reduction to Lenstra's theorem. No polynomial ILP implementation was executed or benchmarked.

The supplied proofs and referees report read-only inspection of main-library revision `137db6d9cc50a50152ef3e5f97259746f9dd7d2f`: `MeyerovitchYoungQ61Complete.Legal`, `matrixMinimum_spec`, `finite_horizon_reduction`; `Q61EndpointEnvelope.endpointScores_eq_envelope`, `pareto_prune`; `Q61CriticalPotential.step_gain`, `virtual_start_error`; and `MeyerovitchYoungQ61FrequencyGap.matrixMinimum_eq_centered`, `frequency_threshold_gap`. The author's [source seal](../next-q61-perturbed-exact-anchor-20261203/source-check.json) retains the inspected hashes and original-page evidence. Those declarations support legal endpoints, actual Bob minima, same-word comparison and the distinction between frequency balance and executed dynamics. Their own carriers and hypotheses remain intact; the endpoint-envelope module's three-coordinate carrier is not identified with the two-coordinate phase here. This append does not claim that those declarations already prove its new theorems.

Production context: the supplied sources and independent reviews identify Theory-first Codex reasoning and independently written exact Python checks, without new Lean acceptance. Their historical production and cleanup statements remain statements about those sessions. The present manuscript is an editorial synthesis using `theory-volume-template`, based on the pinned Theory continuation and the complete supplied sources; it uses no new workers, Pro consultation or multi-seat consensus. Source files, audit credit and existing licenses are preserved. The exact-check evidence is separate from any later intake, PR or publication outcome.

The terminating polynomial algorithm concerns this fixed one-parameter, two-state-Bob family. At $e=0$, the separately proved unperturbed value is $\lambda$ and every ultimately periodic Alice word is strictly suboptimal; no positive-hole stopping bound extends to zero. The present work gives neither a finite-profile theorem nor an algorithm for arbitrary primitive quadratic-payoff games. The earlier volume's Theorem 22.1 already rules out universally terminating exact output with decidable zero comparison on its hard family, even under the promise $V\in K$, and gives strict-positivity and zero-equality hardness; those results remain in force. Universal $K$-membership remains open in this analysis. The interval in Corollary 49.2 is only a subset of the possible normalized-loss limit set. No general claim about the non-improvable-strategy shift or Q6.2 follows from the periodic witnesses here. The earlier finite-horizon formulas are not asserted for the altered input, no coordinatewise mixture of different Alice score vectors is used, and all new formalization and kernel acceptance remain outstanding.

## 追加锚（本行以下为增补区）
