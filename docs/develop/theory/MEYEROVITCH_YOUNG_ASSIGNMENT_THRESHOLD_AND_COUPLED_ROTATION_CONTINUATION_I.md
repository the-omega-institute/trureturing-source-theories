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
