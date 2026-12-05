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

## 51. Global small-parameter envelope on the same physical family

This append follows §50 of [Theory #244](https://github.com/the-omega-institute/trureturing-source-theories/pull/244), merge `fa590e38427577aeea2ae4d2a08a907beea5c1c7`, in Theory `dev` revision `c8d7ec5601166c79e7b86946a4c05ff7e4c7c88f`. Sections 51–56 determine the exact global limiting envelope and the entire accumulation interval left undetermined by Corollary 49.2. Section 57 identifies the new proofs and independent reviews. All earlier manuscript bytes, attributions and theorem scopes remain as published. In particular the final limitation in §50 describes that earlier batch; the new classification below concerns only its fixed positive clipping family.

Use exactly the five physical Alice edges and literal Bob matrices in §44, with $t=\sqrt2$, $a=t-1$, $b=1-t/2$, $L=t/2=a+b$, $\lambda=a/8$, $h=t/4$, $c_\pm=(2\pm t)/4$, $u=a+e$ and $0<e<b$. Only $M_{p_2}(0,1)$ varies, by $-e$. The graphs remain primitive. Bob's source indexes matrix rows and destination indexes columns; his minimum ranges over whole compatible walks with both endpoints free, initialized at $(0,0)$. Alice's terminal vertex is free, and her initial vertex may be free or any prescribed $A,B,C$. Theorem 45.1 gives the same rate $V(e)$ in all four cases. Put $\rho(e)=\lambda-V(e)$.

Every cycle quotient below uses the executed physical losses of Lemma 44.1 and physical durations $d_P=d_Q=2$, $d_r=1$, for $P=p_1p_2$, $Q=q_1q_2$. In particular both constituent $P$ clips, when present, have the same residual sign. The exact readout is still

$$
B_e(w)=|w|\lambda-C_e(w)+k_{\rm end}-k_{\rm start}
+h(z_{\rm end}-1/2)-|z_{\rm end}-1/2|/2.
\tag{51.1}
$$

The endpoint term is bounded, and $\rho(e)>0$ is the minimum reachable cycle loss per physical edge, by Theorem 45.1. Every cycle meets $\{0,L,u\}$. The actual $A$ prelude $P$ reaches $L$; from $B,C$ use respectively $p_2P,q_2P$. Periodic continuation and its prefixes include every physical horizon. Physical phases $0$ and $L$ stay distinct. At $x=e$, $P$ is uncut and reaches $u$; at $x=b$, zero-loss $P,Q$ reach $L,0$ respectively. These endpoint rules also govern every return graph used here.

Retain $q_n,p_n,m_n,k_n,\delta_n$ from Theorem 49.1. For $n\ge2$ suppress the subscript and put

$$
\begin{gathered}
\tau=a^2=3-2t,\quad \beta=t+1=1/a,\quad
\kappa=2-t,\quad S=2+t,\quad c_0=c_-\tau=(10-7t)/4,\\
q=q_n,\ p=p_n,\ m=m_n,\ k=k_n,\quad
\delta=L\tau^n,\quad d=a\delta,\quad N=q+m,\quad R=m/q.
\end{gathered}
$$

Here $c_0$ is new notation for the limiting lower coefficient, unrelated to the start correction denoted $c_0$ in Theorem 42.1. The recurrence and determinant identities (49.2) imply

$$
\begin{gathered}
S\tau=\kappa,\quad \kappa^2=2\tau,\quad S\kappa=2,\quad \kappa L=a,\\
L=qd+m\delta,\qquad
m\delta=(\beta+a\tau^{2n})/4,\qquad
N\delta=S(1-\tau^{2n+1})/4,\\
\beta<R\le5/2,\qquad R+a=2t/(1-\tau^{2n}),\qquad
c_+/c_-=\beta^2,\quad c_++c_-a=t-1/2.
\end{gathered}\tag{51.2}
$$

For example $L=qd+m\delta$ follows from $qk-pm=1$ and the two signed errors; then $N\delta=L+\kappa q\delta$ gives its displayed product. These are exact all-$n$ identities.

**Lemma 51.1 (Three strict-index cutoffs).** Let $r_i$ be the representative of $ia$ modulo $L$ in $(0,L)$ for $i>0$. For every $n\ge2$,

$$
\begin{aligned}
\min_{1\le i<q}r_i&=S\delta &&\text{at }i=3q-m,\\
\min_{1\le i<N}r_i&=\delta &&\text{at }i=q,\\
\min_{1\le i<m}(L-r_i)&=t\delta &&\text{at }i=m-q.
\end{aligned}\tag{51.3}
$$

Also $r_N=\kappa\delta$, $r_{N-1}=b+\kappa\delta$, and $r_{m-1}=b-d$. The index endpoints $N$ and $m$ are excluded from their respective minima.

*Proof.* For integers $i,j$, the determinant-one basis gives unique integers $A,B$ with $(i,j)=A(q,p)+B(m,k)$. If $v=(ia-jL)/\delta$, then

$$
i/q=A+BR,\qquad v=A-aB,\qquad B=(i/q-v)/(R+a).
\tag{51.4}
$$

For $0<i<q$, $0<v<S$, take $j=\lfloor ia/L\rfloor$. Since $R+a>2t$ and $S<4t$, (51.4) gives $-2<B<1$. If $B=0$, $i/q=A$ is an integer in $(0,1)$, impossible. If $B=-1$, then $R<A<R+1$, so $A=3$ and $v=3+a=S$, also impossible. Equality has index $3q-m\in(0,q)$ and residue $3\delta+d=S\delta<L$. This also recovers (49.3).

For $0<i<N$ and $0<v<1$, (51.4) gives $-1<B<(1+R)/(R+a)<2$. Thus $B=0$ or $1$. The first gives the impossible integer $v=A\in(0,1)$; the second forces $a<A<1+a$, hence $A=1$ and $i=N$, excluded. Equality is attained at $q$.

For $0<i<m$, take $j=\lceil ia/L\rceil$ and suppose $-t<v<0$. Then $0<B<(R+t)/(R+a)<2$, so $B=1$. Now $-1=a-t<A<a<1$, hence $A=0$ and $i=m$, excluded. Equality comes from $(i,j)=(m-q,k-p)$, with signed error $-d-\delta=-t\delta$. All equality residues lie in their stated ranges because $n\ge2$ and $S\delta\le S\delta_2=a^3<L$. Finally $Na-(p+k)L=\delta-d=\kappa\delta$, and $ma-kL=-d$; taking the predecessors gives the remaining formulas. In particular at index $N$ the positive residue is smaller than $\delta$, and at index $m$ the distance below $L$ is $d<t\delta$. $\square$

## 52. Three physical cycles give a global upper envelope

**Theorem 52.1 (Uniform upper bound over every small real parameter).** For every real $0<e\le a^3=5t-7$,

$$
0<\rho(e)\le\frac{c_-e^2}{1-e^2/a^2}.
\tag{52.1}
$$

More precisely, on the closed annulus $\kappa\delta_n\le e\le S\delta_n$, writing $e=s\delta_n$, one has

$$
\frac{\rho(e)}{e^2}\le
\begin{cases}
\displaystyle\frac{2c_-\tau}{(1-\tau^{2n+1})s^2},&\kappa\le s\le1,\\[4pt]
\displaystyle\frac{\kappa(s-t+1/2)}{(1-\tau^{2n+1})s^2},&1\le s<t,\\[4pt]
\displaystyle\frac{2c_-}{(1-\tau^{2n})s^2},&t\le s\le S.
\end{cases}\tag{52.2}
$$

These are upper bounds supplied by legal competing cycles; pointwise optimality of the three cycles is not asserted.

*Proof.* All annulus parameters lie below $b$, since $S\delta_2=a^3<b$. Each following cycle starts at physical $L$ at $A$, reached by the actual prelude specified in §51. A zero rotation chooses $P$ for $e\le x<b$ and $Q$ for $x\ge b$, retaining both physical alternatives at a tie. No unshifted $r_i$ equals $b$, since that would make $(i+1)a/L$ integral.

For $\kappa\delta\le e\le\delta$, execute $N-1$ zero rotations from $L$, then upper $P$ from $r_{N-1}=b+\kappa\delta$ back to $L$. By (51.3) all intermediate positive-index phases are at least $\delta\ge e$. This cycle has loss $c_-\kappa\delta$ and physical duration $2N$. At $e=\delta$ the intermediate $x=e$ contact and the zero return to $u$ are legal.

For $\delta\le e<t\delta$, execute $q$ zero rotations from $L$, reaching $\delta$, then low $P$ to $u$, at loss $c_+(e-\delta)$. All earlier phases are at least $S\delta>e$. From $u$, the phases indexed by $1\le i<m$ are $y_i=e+r_i$: (51.3) gives $e<y_i<L$. Thus $m-2$ further zero rotations end at $y_{m-1}=b+e-d\in(b,L)$. Upper $P$ returns to $L$ at loss $c_-(e-d)$. The total duration is $2[(q+1)+(m-1)]=2N$, and total loss is $e-(t-1/2)\delta$. At $e=\delta$ it agrees with the first cycle. The strict endpoint $e<t\delta$ is essential for this shifted execution: at equality $y_{m-q}=L$ and $y_{m-q-1}=b$, where $Q$ reaches physical $0$ and $P$ reaches physical $L$.

For $t\delta\le e\le S\delta$, execute $q-1$ zero rotations then upper $P$ from $b+\delta$ back to $L$. This is the upper itinerary of Theorem 49.1, whose legality also holds at $e=t\delta$. Its loss is $c_-\delta$ and physical duration $2q$. The $x=e$ contact at $e=S\delta$ is uncut. This cycle covers the endpoint excluded from the second construction.

The minimum-cycle formula of Theorem 45.1 turns each executed loss/time quotient into an upper bound on $\rho$. Substituting (51.2) gives (52.2). The first branch is at most $c_-/(1-\tau^{2n+1})$ because $s^2\ge\kappa^2=2\tau$. The middle branch has the same bound because $c_-=\kappa/4$ and

$$
s^2-4s+4t-2=(t-s)(4-t-s)\ge0,\qquad 1\le s\le t.
$$

The last branch is at most $c_-/(1-\tau^{2n})$, since $s^2\ge t^2=2$. Consequently throughout the closed annulus,

$$
\rho(e)/e^2\le c_-/(1-\tau^{2n}).\tag{52.3}
$$

The annuli cover every small positive real parameter:

$$
S\delta_{n+1}=\kappa\delta_n,\qquad S\delta_2=a^3,\qquad
\bigcup_{n\ge2}[\kappa\delta_n,S\delta_n]=(0,a^3].
\tag{52.4}
$$

On a chosen annulus, $e\ge\kappa L\tau^n=a\tau^n$, so $\tau^{2n}\le e^2/a^2$. Since $a^3<a$, the denominators are positive. Equation (52.3) proves (52.1) for every real parameter in the union. $\square$

## 53. An exact tied anchor and the sector endpoint lower bounds

**Theorem 53.1 (Exact value at the tied parameter).** For every $n\ge2$,

$$
\rho(\delta_n)=A_n:=\frac{c_-\kappa\delta_n}{2(q_n+m_n)},
\qquad
\frac{A_n}{\delta_n^2}=\frac{2c_0}{1-\tau^{2n+1}}.
\tag{53.1}
$$

*Proof.* At $e=\delta$, the $L$ zero chain is $L,r_1,\ldots,r_N$, with $r_N=\kappa\delta<e$. Every earlier positive-index phase is at least $e$. At index $q$ the incoming phase is exactly $e$, so uncut $P$ reaches $u=a+\delta=r_{q+1}$. The $u$ chain is a suffix of the same $L$ chain. The full reset closure is therefore contained in the invariant set $\{0,L,r_1,\ldots,r_N\}$, of size $N+2$. All other exits return to its roots; the terminal hole has no zero continuation. Every cycle meets a root, so actual-start transients add no competing cycles.

A simple cycle with a marker has loss at least one and duration at most $2(N+2)$, hence quotient greater than $A_n$. Indeed $N\ge41$, $N+2<2N$, $\delta<1/2$, $c_-<1/2$, $\kappa<1$ give $c_-\kappa\delta(N+2)<N$. This comparison retains the marker's actual one-edge duration.

For a marker-free simple cycle let $J$ count macros and $K$ count $Q$'s. Its physical duration is $2J$ and $J\le N+2$. Summing positive and absolute negative signed residuals gives

$$
\Delta=Ja-KL=R_+-R_-,\qquad C=c_-R_++c_+R_-,\qquad \Delta\ne0.
\tag{53.2}
$$

The last assertion is irrationality of $a/L$. Thus $C\ge c_-\Delta$ for positive $\Delta$, and $C\ge c_+(-\Delta)$ for negative $\Delta$. The relevant neighbors are

$$
\frac{p+k}{N}<\frac aL<\frac km,\qquad Nk-(p+k)m=1.
$$

If $K/J$ lay strictly between them, the integer coordinates $A=kJ-mK>0$, $B=NK-(p+k)J>0$ would force $(J,K)=A(N,p+k)+B(m,k)$ and $J\ge N+m>N+2$, a contradiction. No reduced-fraction assumption is needed. On the lower side (53.2) gives $C/(2J)\ge A_n$; on the upper side it gives $C/(2J)\ge c_+d/(2m)>A_n$, since the ratio is $\beta N/(\kappa m)>1$. All simple cycles, markers included, obey the claimed lower bound. Weighted decomposition extends it to every closed walk. The first cycle of Theorem 52.1 attains $A_n$ at $e=\delta$ with exactly $2N$ physical edges. Finally (51.2) proves the normalization. $\square$

**Lemma 53.2 (Sector bounds with the continuous left endpoint).** Put

$$
B_n=\frac{c_+a\delta_n}{2m_n}
=\frac{2c_-\delta_n^2}{1+\tau^{2n+1}}.
$$

For every $n\ge2$ and every real $t\delta_n\le e\le S\delta_n$,

$$
B_n\le\rho(e)\le\frac{c_-\delta_n}{2q_n}.
\tag{53.3}
$$

Also $\rho(\kappa\delta_n)\ge B_{n+1}$.

*Proof.* For the strict sector $t\delta<e\le S\delta$, (53.3) is exactly Theorem 49.1. Its all-cycle lower proof counts at most $m+2$ root-closure phases; marker cycles exceed the upper quotient, and marker-free cycles have $J\le m+2<q+m$. The Farey obstruction $qk-pm=1$ and the signed residual identity exclude every smaller quotient. In that count, an earlier shifted overflow above $L$ lands in $[0,e)$, so it shortens the chain; both exits at a $b$ tie already enter roots. Thus the estimate concerns all competitors, rather than a selected repair orbit. We use the published proof without repeating its plateau arguments.

Proposition 45.2 gives $|\rho(e)-\rho(e')|\le|e-e'|/2$. Letting $e\downarrow t\delta$ from within the strict sector proves the lower bound at equality. The upper cycle is directly legal there by Theorem 52.1. We do not extend the strict-sector phase count to equality: at that parameter a shifted orbit has a $b$ tie with two different zero successors. The actual game's continuity includes both. The displayed normalization follows from $m\delta=(\beta+a\tau^{2n})/4$, $a/\beta=\tau$ and $c_+a/\beta=c_-$.

Finally $\kappa\delta_n=S\delta_{n+1}$ is the weak right endpoint of the next sector. Apply its bound to get $B_{n+1}$. At this endpoint $r_N=e$ is not in the hole $[0,e)$: the $L$ chain continues to $q_{n+1}=q+2m$, where its phase is $\delta_{n+1}<e$. No first-hole assertion from the adjacent open interval is imposed at this endpoint. $\square$

## 54. Complete return arcs and concavity across both missing intervals

**Lemma 54.1 (Fixed complete return lists on the two open gaps).** For each $n\ge2$, on each of

$$
I_n=(\kappa\delta_n,\delta_n),\qquad
II_n=(\delta_n,t\delta_n),
$$

separately, $\rho$ is the minimum of a fixed finite collection of affine functions of $e$. In particular it is concave on each open interval, and its actual continuous extension satisfies the chord lower inequality on each corresponding closed interval. The collection retains every marker and every early clipping exit.

*Proof of the complete return representation.* From each physical root $s\in\{0,L,u\}$ follow the canonical zero rule $P$ for $e\le x<b$, $Q$ for $x\ge b$, until its first incoming phase $x_{J_s}\in[0,e)$. Use actual $L$ at time zero and allow earlier root visits. Theorem 45.1 makes the stopping times finite. At every $0\le j\le J_s$ keep all arcs

$$
\begin{array}{c|c|c|c}
\text{guard and exit}&\text{target}&\text{cost}&\text{physical time}\\\hline
x_j\le e:\ P&u&c_+(e-x_j)&2j+2\\
x_j\ge b:\ P&L&c_-(x_j-b)&2j+2\\
x_j\le b:\ Q&0&c_+(b-x_j)&2j+2\\
\text{every }x_j:\ r&0&1+c_-x_j&2j+1
\end{array}\tag{54.1}
$$

Each prelude is an executed zero-loss physical path; passing an earlier root creates a valid redundant arc. Conversely cut a phase cycle at successive root visits. Between them all moves are canonical until a strict clip, marker or noncanonical $b$ exit returns to a root and appears in (54.1). Canonical zero returns at $e$ and $b$ are retained by the weak guards as well. Every cycle segment is thus represented. Every return-graph cycle expands to a legal physical closed walk. Positive-duration cycle decomposition shows that its minimum quotient equals $\rho(e)$, and simple cycles on these three roots suffice. No marker arc is pruned.

*Proof that the entire lists are fixed.* The $L$ phases are $L,r_1,r_2,\ldots$. Lemma 51.1 makes their first-hole times $N$ on $I_n$, and $q$ on $II_n$. All earlier positive-index phases are respectively at least $\delta$ or $S\delta$, strictly above the parameter throughout the open interval. There are no unshifted $b$ ties. Every exit guard in (54.1) is therefore fixed, and the corresponding costs are affine.

For the $u$ chain, throughout the combined interval $(\kappa\delta,t\delta)$ its phase at time $i-1$ is $e+r_i$ for $1\le i<m$. The third cutoff gives $e<e+r_i<L$. Its next phase at time $m-1$ is $e-d\in(0,e)$, because $\kappa>a$ and $e>\kappa\delta>d$. Thus $J_u=m-1$ on both gaps. For $1\le i\le m-2$, a positive value of $b-r_i$ equals $L-r_{i+1}\ge t\delta$, so a tie $e+r_i=b$ cannot occur inside these intervals. At $i=m-1$ the phase is $b+e-d>b$; the terminal phase is below $e<b$. No earlier phase equals $e$. This checks every low-$P$, upper-$P$, low-$Q$ and marker guard. All their phases and costs are affine, with fixed times $2j+2$ or $2j+1$. The $0$ chain stops immediately. The roots remain distinct since $0<u<L$.

On either open gap, all simple cycles of this fixed finite multigraph therefore have affine total cost and fixed positive physical duration. Their quotients are affine. For any convex combination of parameters, each affine function is at least the same convex combination of their pointwise minima. Taking the minimum proves concavity. The actual Lipschitz continuity of $\rho$ from Proposition 45.2 extends the chord inequalities to both closed intervals. Endpoint arc lists and first-hole times may change abruptly; their constancy at an endpoint is neither assumed nor needed. $\square$

## 55. A global lower bound against every physical competitor

**Theorem 55.1 (Uniform lower envelope over all seasons).** For every real $0<e\le a^3$,

$$
\rho(e)\ge\frac{c_0e^2}{1+e^2}.
\tag{55.1}
$$

More precisely, for every $n\ge2$,

$$
\frac{\rho(e)}{e^2}\ge\frac{c_0}{1+\tau^{2n+1}},
\qquad \kappa\delta_n\le e\le S\delta_n.
\tag{55.2}
$$

*Proof.* Write $D_n=1+\tau^{2n+1}$. At the four consecutive parameters $\kappa\delta,\delta,t\delta,S\delta$, Theorem 53.1 and Lemma 53.2 give

$$
\begin{aligned}
\rho(\kappa\delta)&\ge
\frac{c_0(\kappa\delta)^2}{1+\tau^{2n+3}}
\ge\frac{c_0(\kappa\delta)^2}{D_n},\\
\rho(\delta)&=\frac{2c_0\delta^2}{1-\tau^{2n+1}}
\ge\frac{c_0\delta^2}{D_n},\\
\rho(t\delta)&\ge B_n=\frac{2c_-\delta^2}{D_n}
\ge\frac{c_0(t\delta)^2}{D_n},\\
\rho(S\delta)&\ge B_n=\frac{c_0(S\delta)^2}{D_n}.
\end{aligned}\tag{55.3}
$$

The first line is $B_{n+1}$ normalized at $S\delta_{n+1}=\kappa\delta_n$; the last uses $2/S^2=\tau$. All denominators are positive.

On each of the first two closed intervals, Lemma 54.1 bounds $\rho$ below by the chord joining its actual endpoint values. Those values dominate the endpoint values of $c_0e^2/D_n$, whose chord dominates the quadratic itself. Explicitly, for $e=(1-\theta)l+\theta r$, $0\le\theta\le1$,

$$
(1-\theta)l^2+\theta r^2-e^2
=\theta(1-\theta)(r-l)^2\ge0.
$$

On $[t\delta,S\delta]$, the constant all-cycle lower bound $B_n$ dominates the same quadratic because $e\le S\delta$. This proves (55.2) on the entire closed annulus. Its proof includes every cycle through the anchor's Farey and marker bounds, the sector's all-cycle bounds, and the complete return graph's concavity; it does not optimize only over the upper witnesses.

The annuli cover $(0,a^3]$ by (52.4). In the $n$th annulus,

$$
\tau^{2n+1}=\tau(\delta_n/L)^2
\le\frac{\tau e^2}{\kappa^2L^2}=e^2,
$$

since $\kappa^2=2\tau$ and $L^2=1/2$. Substitution into (55.2) proves (55.1) for every real parameter in the union. $\square$

## 56. Exact limiting envelope and full accumulation interval

**Theorem 56.1 (Matched global constants and every accumulation value).** On this same literal physical family, for every real $0<e\le a^3$,

$$
\frac{c_-\tau e^2}{1+e^2}\le\lambda-V(e)
\le\frac{c_-e^2}{1-e^2/a^2}.
\tag{56.1}
$$

For either parameter domain $D=\mathbb R$ or $D=K=\mathbb Q(\sqrt2)$,

$$
\begin{aligned}
\liminf_{\substack{e\downarrow0\\e\in D}}\frac{\lambda-V(e)}{e^2}
&=c_-\tau=\frac{10-7\sqrt2}{4},\\
\limsup_{\substack{e\downarrow0\\e\in D}}\frac{\lambda-V(e)}{e^2}
&=c_-=\frac{2-\sqrt2}{4},\\
\operatorname{Acc}_{\substack{e\downarrow0\\e\in D}}
\frac{\lambda-V(e)}{e^2}
&=[c_-\tau,c_-].
\end{aligned}\tag{56.2}
$$

There are no infinite accumulation values. Explicit field sequences attaining the lower and upper endpoints are respectively $e_n^-=S L\tau^n=a^{2n-1}$ and $e_n^+=(t+1/n)L\tau^n$, $n\ge2$.

*Proof.* The uniform inequalities are Theorems 52.1 and 55.1. They exclude every accumulation value outside the indicated interval and exclude divergence. Normalize (53.3) at $e=s\delta_n$ in the original strict sector $t<s\le S$. By (49.2) and (51.2), the exact bounds are

$$
\frac{2c_-}{s^2(1+\tau^{2n+1})}
\le\frac{\rho(s\delta_n)}{(s\delta_n)^2}
\le\frac{2c_-}{s^2(1-\tau^{2n})}.
\tag{56.3}
$$

At $s=S$, both sides tend to $2c_-/S^2=c_-\tau$. The weak right endpoint is legal, including its intermediate $x=e$ contact, and $S\delta_n=a^{2n-1}\in K$. For the upper endpoint take $s_n=t+1/n$, strictly in the sector for every $n\ge2$. Both normalized bounds tend to $2c_-/t^2=c_-$. Thus both global constants are matched within $K$ and hence within the reals.

For any desired value $v\in[c_-\tau,c_-]$, choose the real $s\in[t,S]$ with $v=2c_-/s^2$. Define

$$
s_n=\min\!\left(S,\max\!\left(t+1/n,\frac{\lfloor ns\rfloor}{n}\right)\right),
\qquad e_n=s_n\delta_n,\qquad n\ge2.
\tag{56.4}
$$

Then $s_n\in K$, $t<s_n\le S$, and $s_n\to s$. The two errors in (56.3) tend uniformly to zero on these choices, so $e_n\in K$ tends to zero and its normalized loss tends to $v$. This explicitly attains the entire interval without inferring a computational procedure for unrepresented real inputs from field density. No pointwise identity $\rho(e)=c_-\tau e^2$ or $\rho(e)=c_-e^2$ is asserted. $\square$

## 57. Sources, independent review and formalization boundary for the envelope

The original offline game and Question 6.1 are due to Tom Meyerovitch and Aidan Young, *Rationality and computability of the covering radius for sofic shifts*, arXiv:2603.21449v1, §§4 and 6.1. Their displayed objective places Bob in $\mathcal W_N(G)$ and Alice in $\mathcal W_N(H)$, with all endpoints free. The equation defines a limiting normalized value; it does not identify each finite horizon with horizon times the limit. [Original game](https://arxiv.org/html/2603.21449v1#S4.E6) · [Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1)

Literature status is `literature-attested` for that definition and question, and `repo-derived` for §§51–56. No literature originality claim is made. The primitive fixture, its physical score gauge and the unperturbed formulas retain the attribution in §§38–43. The positive-hole finite reduction, regularity, earlier plateaux and sector theorem retain the attribution in §§44–50. This append uses Theorem 49.1 rather than republishing the earlier plateau proofs.

The complete [upper-envelope source](../next-q61-global-pell-envelope-20261203/proof.txt), SHA-256 `18ae39ebffbaa2cd7cd3ebacc36e2d3077cd2725241161fe2de545aa8fc3433e`, supplies the two bridge cycles, their strict-index cutoffs and the uniform upper envelope. Its separate [independent upper referee](../next-q61-global-pell-upper-audit-20261203/proof.txt), SHA-256 `1b435b5abadb599d040a47c3a231bb1bf889d1e140d49dbd88f86852203ea717`, endorses the complete real-parameter covering and independently rederives the lower-sector sharpness. It reports 30 exact executed cycle tests, 74,483 literal physical matrix updates, 37,249 macro-formula checks, 45 endpoint checks and 1,189 Farey denominator checks. Its successful replay was inline; no standalone upper replay file is asserted to exist.

The complete [global-liminf source](../next-q61-global-liminf-20261203/proof.txt), SHA-256 `e6e3c088b21384ffedc38b0b6af0b9b7a813e1283af570aeb6607ebfbbeb25dd`, supplies the exact tied anchor, fixed complete return lists, concave interpolation and matching lower sequence. Its independent [liminf referee](../next-q61-global-liminf-audit-20261203/proof.txt), SHA-256 `7d2ac17f4369aa01aedc6b020db543405bfa331a4a5ec42397a78eda0085a6e5`, explicitly audited that exact 30,079-byte version, retained verbatim as [input-proof.txt](../next-q61-global-liminf-audit-20261203/input-proof.txt). An earlier live-input hash mentioned in its historical narrative is not substituted for the audited version. The referee independently checks the new Farey anchor, all markers, both changing endpoint chains and the full accumulation interval. Source and audit are distinct contributions, without additional authorship attributed to the paper's authors.

The independent [replay.py](../next-q61-global-liminf-audit-20261203/replay.py) and retained [replay-output.txt](../next-q61-global-liminf-audit-20261203/replay-output.txt) use standard-library exact rational pairs for $\mathbb Q(\sqrt2)$ and rational squaring for signs. The replay has no predecessor-checker dependency and reads its adjacent exact input snapshot. At $n=2,3,4$, it checks 60 all-arc certificates, 84,008 inequalities including 41,896 marker inequalities, 2,388 physical macro/matrix checks, 12 gap-signature comparisons and 8,664 direct matrix updates over 12 repeated physical periods from genuine zero Bob scores. At $e=\kappa\delta_n$ it verifies that the $L$ hole time is $q_{n+1}$, rather than $N$; at $e=\delta_n$ it checks the $N+2$-phase closure; at $e=t\delta_n$ it checks distinct zero outputs $L,0$. These are finite arithmetic checks. The all-$n$, all-real claims rest on the symbolic proofs, not extrapolation of the samples.

The new sources report read-only inspection of main-library revision `a7207ff3c8e732eb6a72a3cb3a6dcce4658bc388`, particularly `MeyerovitchYoungQ61Complete.Legal`, `matrixMinimum_spec`, `finite_horizon_reduction` and `Q61CriticalPotential.step_gain`, `virtual_start_error`. The liminf referee also checks `wordCost`, `IsMinimum`, `freeMinimum` and the source-to-destination offline recurrence in `MeyerovitchYoungQ61Subcritical`. Those definitions fix interpretation and boundary corrections; they do not already prove the new envelope. The historical main-library pins in §50 retain their original meaning. No carrier identification or new compilation is inferred from these source inspections.

Production context: the four supplied mathematical sources were produced in their separate Theory-first research and referee sessions, with ordinary symbolic proofs and exact Python evidence. This append is a direct editorial synthesis using `theory-volume-template` and `codex-theory-ingest`, with no new workers, Pro consultation or multi-seat consensus. The companion sources are preserved byte for byte with their attributions and existing licenses; historical production and cleanup statements remain statements about those sessions. Draft preparation, native intake, remote publication and Lean acceptance are separate outcomes.

The classification concerns only the literal family in §44. It neither supplies a general finite-profile theorem nor resolves unrestricted primitive-input Question 6.1 or Q6.2. The prior hardness results of Theorem 22.1 and the remaining universal field-membership question are unaffected. Earlier unperturbed finite-horizon formulas do not acquire a perturbed scope. The sharp constants are asymptotic bounds with the explicit finite-parameter denominators in (56.1). New Lean proofs and kernel acceptance remain outstanding; ordinary independent referee endorsement is the verification status of the supplied mathematics.

## 追加锚（本行以下为增补区）

## 58. Congruence-constrained passages and marked rewards

Use the primitive three-state compiler and the marked return reward of the first volume. The initial score is zero in all Bob states and the payoff minimizes over all legal offline Bob walks, with their endpoints free. Write $\theta=\sqrt2-1$. The local lifts take their values in closed unit intervals. [Compiler and return rewards, §§10–12](MEYEROVITCH_YOUNG_ASSIGNMENT_THRESHOLD_AND_COUPLED_ROTATION.md) · [Meyerovitch–Young v1, Question 6.1](https://arxiv.org/html/2603.21449v1)

**Theorem 58.1 (False positive rate under prescribed loop-count residues).** Suppose a compiled deterministic machine fails to halt from its zero counters, and fix a directed route in its instruction graph from the initial instruction to Halt. In each rotation phase on this route and the final cleanup prescribe a loop-count residue $r_i$ modulo $q_i\ge1$. Take the finite product of Alice's phases with the residue clocks, with a marked transition that brings the specified terminal clock state back to its initial state. Complete primitivity by adding original constant-minus-one connectors between all pairs of product vertices. The positive reward $e$ on the marked edges gives actual value $\Theta(e^2)$ as $e\downarrow0$. At zero reward there is no exact marked return from physical zero. The construction uses payoffs in $\mathbb Q(\sqrt2)$ when $e$ belongs to that field.

For a rotation of stride $b_i\theta$ and admissible count $k_i=r_i+q_i j_i$, starting at $r_i$ advances first and applying stride $q_i b_i\theta$ reduces the problem to the circle covering estimate of the quadratic false-return proof. A hit within $\delta$ of the appropriate closed endpoint requires at most $r_i+q_iR_{q_i|b_i|}/\delta$ advances, where $R_c=(3+3c)/2$. Reflection treats negative strides. The bound is uniform in the initial rotation phase. Use these hits at each of the virtual snaps of the fixed route and take actual compiled edges with the resulting wraps. There are $m$ snaps for a fixed $m$, each of size at most $\delta$ in the centered score sup norm. All loop counts satisfy their prescribed residues and the marked return closes the clock. If $C$ is the sum of the nonloop length and prescribed residues and $S=\sum_i q_iR_{q_i|b_i|}$, the true word has length at most $C+S/\delta$.

Use $\delta=e/(2m)$. Min-plus nonexpansiveness bounds the total discrepancy from the virtual zero endpoint by $m\delta$. The actual terminal score at the single mark, after adding its reward, is at least $(e/2)\mathbf1$. Monotonicity and common-translation equivariance give a rate at least $e^2/[2(C+2mS)]$ for $0<e\le1$ by repetition. For the upper bound, every product word projects to an original legal word with the same payoff and marks. Each added constant connector projects to its original connector and contributes no reward. The quadratic upper bound of the first volume thus applies also to the clock product. The same projection excludes an exact marked return from physical zero at zero reward. With all pairs of clock vertices joined by connectors, Alice is primitive and Bob remains the complete three-state graph. The value at $e=0$ follows by Lipschitz continuity under the scalar reward perturbation.

**Proposition 58.2 (Exact one-passage joint residue decision).** In one full rotation passage of integer stride $b\in\mathbb Z^d$, start at $t\in[0,1]^d\cap\mathbb Q(\sqrt2)^d$. Prescribe $k\equiv r\pmod q$ for the nonnegative number of steps, net wrap residues $s_i\pmod {m_i}$, and target closed intervals $I_i\subseteq[0,1]$ over $\mathbb Q(\sqrt2)$. There is a finite algorithm deciding compatibility and returning an actual closed-wrap passage if one exists.

Set $m=\operatorname{lcm}(m_i)$ and put $z=k\theta\bmod m$ in $[0,m)$. The conditions are $t_i+b_i z\in I_i+s_i+m_i\mathbb Z$ for every coordinate, since replacing $k\theta$ by $z$ changes the left-hand side by a multiple of $m_i$. Enumerate the finite relevant shifts in each coordinate and intersect the intervals. If the feasible set has a positive-length interval, choose an interior subinterval of length $\ell>0$. The stride on the circle scaled to length one is $q\theta/m$, and the algebraic norm bound gives $|nq\theta/m-a|\ge [m(1+3q)n]^{-1}$ for every positive integer $n$ and integer $a$. The coprime-grid argument gives normalized covering radius at most $(1+m(1+3q)/2)/Q$ within $Q$ progression points. Choose $Q>2m(1+m(1+3q)/2)/\ell$ to test an interval hit effectively. The progression can start with a positive count. If the feasible set consists of points only, expand each in the unique form $a+c\theta$ with rational $a,c$. Membership in the progression requires and suffices that $a\in m\mathbb Z$ and $c$ is a positive integer congruent to $r$ modulo $q$. Handle zero steps directly by testing the actual start representative and zero net wraps. For any positive hit choose legal intermediate representatives and the prescribed final lift. The integer wraps of successive steps telescope to the required final wraps. Closed endpoints permit either representative exactly when its corresponding wrap satisfies the congruence.

These statements concern clocks on prescribed passage lengths and exact wrap data at one full passage. Arbitrary history constraints on individual wrap choices and universal field membership in Q6.1(ii) remain open. Theorem 22.1 of the first volume rules out the algorithm in Q6.1(i) for exact representations with decidable zero comparison.

## 追加锚（本行以下为增补区）

## 59. Exact feasibility for a fixed itinerary of rotations

**Theorem 59.1 (Closed feasibility with independent count congruences).** Let $m$ be a positive integer and $\theta=\sqrt2-1$. For each $1\le j\le J$ let $k_j$ range over a prescribed nonnegative arithmetic progression of integers, optionally excluding zero. Set $z_j=[k_j\theta]_m\in[0,m)$. Given a finite Boolean combination of affine linear comparisons on $z$ with rational variable coefficients and offsets in $\mathbb Q(\sqrt2)$, it is decidable whether any count tuple satisfies it. In the affirmative case the algorithm returns an exact tuple.

Split the conditions and the fundamental box into finitely many cells with equalities $Az=b$ and strict inequalities. Include every zero coordinate of the box as an equality in the corresponding cell. Clear denominators in $A$ and write $b=b_0+\theta b_1$ with rational $b_0,b_1$. Since $z=\theta k-mn$ for integral $n$, the equality requires $Ak=b_1$ and $An=-b_0/m$. Reject when $b_0/m$ has a noninteger entry. Write the admissible counts as $k=r+\operatorname{diag}(q)\ell$ with $\ell\ge0$ integral, shifting a zero initial count by $q_j$ when positivity is required. For the equality in $k$, take the Hilbert basis of the rational nonnegative cone defined by
$$
A\operatorname{diag}(q)\ell=(b_1-Ar)s,\qquad s\ge0 .
$$
In the integral slice $s=1$ a solution uses exactly one basis element with $s=1$, together with nonnegative combinations of those with $s=0$. Thus the feasible counts are a finite union of translates $k_0+\sum_i\mathbb N v_i$ with integral $v_i$ and $Av_i=0$.

On the torus of period $m$, such a component has closure $\theta k_0+S$ modulo $m\mathbb Z^J$, where $S$ is the real span of the $v_i$. The positive multiples of $\theta v_i$ are dense in their one-dimensional circle because $\theta/m$ is irrational. Independent sums of the circles give the asserted compact image. Take an integer matrix $W$ with kernel $S$. In the fundamental box membership of the closure is equivalent to $W(z-\theta k_0)\in mW\mathbb Z^J$. There are finitely many possible integer right-hand sides after division by $m$ on this bounded box. Test lattice membership by Smith normal form and test the corresponding affine feasibility with the original cell's equality and strict rows over $\mathbb Q(\sqrt2)$.

If this test succeeds at $z_*$, approach it on the torus using actual counts of the component. Each coordinate with $z_{*,j}=0$ was imposed as a row equality, so the count constraint fixes $k_j=0$ there. All other coordinates have local unique lifts inside the box, and the representative vectors therefore approach $z_*$. Their equality values $Az$ differ from $b$ by vectors in $m\mathbb Z^{\mathrm{rows}(A)}$ because $Ak=b_1$ and $b_0/m$ is integral. Sufficiently close values have zero difference, and the strict rows hold by openness. This proves exact feasibility. Enumeration of the count family now returns an actual witness. Conversely each witness belongs to its tested cell and component closure.

**Corollary 59.2 (Finite guarded itineraries).** For a fixed finite sequence of full rotation blocks of integer strides, admit rational-affine boundary branches with offsets in $\mathbb Q(\sqrt2)$, linear tests of the preceding kind, and prescribed per-block count and net wrap residues. Then exact itinerary feasibility and a literal wrapped witness are computable.

Take $m$ a common multiple of the wrap moduli. With each block starting from $t\in[0,1]^d$, its output lift is $t'=t+bz_j-w'$ with $t'\in[0,1]^d$ and $w'$ integral. Because $z_j$ is bounded, the choices for $w'$ are finite. The actual wrap adds an integer multiple of $mb$, so its test modulo the corresponding moduli uses $w'$. Enumerate the finite endpoint branches and reduced wraps, including the zero-count case with the identical representative and zero wraps. Every fixed branch sequence yields only the affine comparisons of Theorem 59.1. For each positive-count block that succeeds, choose permitted closed representatives at intermediate times and use the specified final lift. The actual successive wraps telescope to the required net wrap. This theorem allows endpoint tests on the full blocks. An unbounded itinerary and arbitrary regular restrictions inside full rotation blocks remain open. Theorem 22.1 of the first volume gives the obstruction to a universal exact algorithm with decidable zero comparison. Universal field membership remains open. [Meyerovitch–Young v1](https://arxiv.org/html/2603.21449v1)

## 追加锚（本行以下为增补区）

## 60. Repeated guard checks and a literal false return

**Proposition 60.1 (Two-step verifier closure).** For every nonempty guarded compiler branch of the first volume, write its matrix as $V+\mathbf1a^\top$, where $a$ is the translation and $V$ is the residual verifier with zero diagonal. The min-plus powers $V^{\otimes k}$ equal $V^{\otimes2}$ for every $k\ge2$. The corresponding endpoint map sends any finite score $A$ to the coordinatewise largest guard-feasible score below $A$. Inserting any positive number of $V$ self-checks before the original guarded branch therefore gives the same endpoint score, namely $F_{V^{\otimes2}}(A)+a$.

A feasible input to the verifier satisfies $X_j\le X_i+V(i,j)$. Summing around cycles proves that their costs are nonnegative. From any input index to any output index a minimizing path can omit cycles and use at most two edges, with zero diagonal steps available for padding. This proves stabilization at the second power. The score is below $A$ by taking the zero diagonal paths. Following an arbitrary minimizing path with one edge proves the verifier inequalities, and any feasible $X\le A$ lies below every path candidate by summing along it. The largest-score characterization follows. Adding the column translation at the actual guarded edge gives the stated repeated-check identity.

**Proposition 60.2 (A fixed-reward counterexample with repeated checks).** Consider the machine that tests its first counter at its initial instruction, returns to the same instruction on zero, and decrements and halts on a positive input. It fails to halt from physical zero. In the literal complete three-state Bob compiler, add reward $1/10$ to every entry of the marked return matrix. There is a legal $28$-edge period of positive limiting payoff. It remains positive after inserting independently chosen nonnegative numbers of residual checks before its branches.

Reuse the false-return word from §12 of the first volume. It uses the positive syntactic row $(b,a,r,s)=(2,5,2,5)$, with fourteen left-loop steps, zero right-loop steps and five cleanup steps. The accompanying exact replay constructs the wrapped edges and checks the literal update from zero. The scalar score at the mark is $(1813/10-128\sqrt2)/3>1/20$, where the strict comparison reduces to $3623^2-2\cdot2560^2=18929>0$. The replay propagates the two possibilities of no check and one residual check on each branch, collapsing identical vectors at each prefix. Both possibilities give the same final scalar for every combination. Proposition 60.1 makes these cases exhaustive over every nonnegative check count. The marked output is scalar, so common-translation equivariance gives a positive rate by repeating the whole legal word. The first false exit incurs a nonzero debit from its first check and its second check can add another. All subsequent tests at that same branch have zero additional debit. Thus a fixed return reward with repeated residual checks still permits a positive false return. [Exact replay](../q61-verifier-closure-20261203/replay.py)

The norm estimate and irrational clock of Theorem 22.1 in the first volume establish the different fixed-payoff separation with complete nine-state Bob. The universal field-membership question remains open.

## 追加锚（本行以下为增补区）

## 61. Binary witnesses for fixed rotation itineraries

**Theorem 61.1 (Polynomial witness size and NP-completeness).** In Theorem 59.1, encode the moduli, residues, rational variable coefficients and coefficients of the constants in $K=\mathbb Q(\sqrt2)$ in binary. Take the number of blocks and the explicit Boolean formula as input. Every feasible instance has a count tuple of polynomial total bit length, and feasibility is NP-complete. Hardness holds with $m=q_j=1$, $r_j=0$ and a single conjunction of equations and closed half-spaces. The same classification holds for the explicitly listed rotation blocks and general affine endpoint tests of Corollary 59.2.

Fix a feasible tuple $k$. Choose the cell given by the sign of each comparison at its representative $z=[\theta k]_m$, including the lower box walls. Thus the chosen cell has an integer-normal equality matrix $A$, an equality right-hand side $b_0+\theta b_1$ with rational vectors $b_i$, and strict rows. The equality implies $Ak=b_1$ by irrationality. Absorb any positivity requirement into the minimum representative $r$, put $Q=\operatorname{diag}(q_j)$, and write $k=r+Q\ell$. Use the nonnegative cone in variables $(\ell,s)$ with equality $AQ\ell=(b_1-Ar)s$, clearing denominators.

Every primitive integer extreme-ray generator of this cone has polynomial bit length. Indeed, restricting the equality matrix to the support of an extreme ray leaves nullity one. Signed maximal minors give a generator and Hadamard's inequality bounds their lengths. An indecomposable nonzero integral point is a nonnegative real combination of at most $J+1$ primitive rays by conic Carathéodory. If any coefficient is at least one, subtraction of the corresponding ray either gives a nontrivial integral decomposition or proves the point is that ray. Otherwise the point is bounded coordinatewise by $(J+1)$ times the largest ray coordinate. Integral points decompose by induction on the sum of their coordinates. A decomposition of $(\ell,1)$ therefore has one polynomial-bit term of last coordinate one and other terms of last coordinate zero. The first term gives a base count $k_0$ with $Ak_0=b_1$.

From the rays $(u,0)$ in the zero face, take a linearly independent list $v_i=Qu$ spanning their real span $S$. These are nonnegative integer vectors in the kernel of $A$, preserve the count progressions, and have polynomial bit length. In particular $k-k_0\in S$. Choose an integer matrix $W$ with kernel $S$ and polynomial-bit entries by Gaussian elimination and minors. The actual point yields an integer quotient $w$ such that $W(z-\theta k_0)=mw$ and $w\in W\mathbb Z^J$. The bound $0\le z_j<m$ gives a polynomial bit bound on $w$.

Intersect the cell with $Wz=\theta Wk_0+mw$. For each strict row use slack at least $\delta$, with $0\le\delta\le1$. The resulting bounded closed polytope has a vertex $(z_*,\delta_*)$ maximizing $\delta$ with $\delta_*>0$. Its coordinates are in $K$ and have polynomial bit length by Cramer's rule at independent active rows. Clearing denominators and using the quadratic norm shows $\delta_*\ge2^{-\operatorname{poly}(L)}$ for input length $L$. Hence there is a positive rational margin $\eta\ge2^{-\operatorname{poly}(L)}$ such that perturbations of sup norm less than $\eta$ preserve every strict comparison and strict box wall.

Choose $n_0\in\mathbb Z^J$ with $Wn_0=w$ and express $z_*-\theta k_0-mn_0=\sum_i\alpha_i v_i$. If the list is empty, $k_0$ is a witness. Otherwise put $B=\sum_i\|v_i\|_\infty$ and take the first convergent denominator $q>3m B/(2\eta)$ of $\theta=[0;2,2,\ldots]$. The consecutive denominators grow by a factor at most three. For the convergent $p/q$, reduce $p/(mq)$ to denominator $d$ with $q\le d\le mq$. The first $d$ multiples of $p/(mq)$ are a circular grid, and each corresponding multiple of $\theta/m$ differs by less than $1/q$. The radius of the latter grid is at most $3/(2q)$. For each $i$ take $0\le l_i<d$ for which the difference $l_i\theta-\alpha_i$ is within $\eta/B$ of $m\mathbb Z$. The count $k'=k_0+\sum_i l_i v_i$ has polynomial bit length. Its representative differs from $z_*$ by less than $\eta$, exactly preserving the equality rows since $Av_i=0$. Any zero box coordinate is an equality row and every $v_i$ vanishes there. The perturbed point lies in the same half-open box and satisfies the original Boolean formula.

The verifier computes the floors of $\theta k'_j/m$ by binary search with exact signs in $K$, then evaluates the comparisons. All inputs to these operations have polynomial bit length. For hardness, assign one pair of coordinates $z_x,z_{\neg x}$ to each variable of a 3-CNF formula. The equality $z_x+z_{\neg x}=\theta$ implies $k_x+k_{\neg x}=1$ by coefficient comparison. Require the three literal coordinates of each clause to sum to at least $\theta$. The feasible tuples and satisfying assignments correspond. The physical block version rotates a fresh zero coordinate for each literal, followed by these endpoint tests. Every positive count has a unique lift there and the zero count retains the starting zero. In the general explicitly listed block version, guess endpoint branches and reduced wraps from a witness. The common period is an lcm of input moduli and the reduced wraps are bounded by the period and strides. Substituting the chosen rational-affine maps gives polynomial-size comparisons since denominator bit lengths add under products. The preceding witness bound applies to the resulting cell.

**Proposition 61.2 (Expanded rotation length).** There are one-coordinate instances whose shortest feasible word has length of order $2^b$ for binary descriptions of length of order $b$.

Take $m=q_1=1$ and require $0<[k\theta]_1<2^{-b}$. If $k$ is feasible and $n=\lfloor k\theta\rfloor$, then $k\theta-n$ has nonzero integer quadratic norm and conjugate magnitude less than $4k$. Thus $k>2^{b-2}$. The convergent grid used above hits the window with $k=O(2^b)$ by taking the center as the target.

The arithmetic uses the Pell mesh behind Theorem 59.1. The independent Codex CLI review checked the exact witnesses on closed faces, the block reconstruction and the reduction. It identified the existing library results `silverPell_error_formula`, `quantitative_finite_circle_cover` and `Q61ClosedCircleTransfer.exists_branch` at trureturing revision `57777ef9fdedb94acf33c2aba74943f34c64d2ec`. The complexity statement is repo-derived for fixed itineraries. The field-membership question for the unrestricted asymptotic value remains open. [Meyerovitch and Young, Q6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1)

## 追加锚（本行以下为增补区）

## 62. Exact automaton rejection length in the offline value

**Theorem 62.1 (Four-vertex Alice and fixed payoffs).** Given an epsilon-free binary nondeterministic finite automaton with $b$ states, let $\ell$ be the shortest rejected word length, with $\ell=\infty$ for a universal automaton. One can compute in polynomial time a Meyerovitch–Young game with four Alice vertices, $b+1$ Bob vertices, complete simple directed graphs with loops and payoff alphabet $\{-2,0,1\}$, with
$$
V=\frac{1}{2+2\ell},
$$
where the value is zero at $\ell=\infty$. Alice may start at any prescribed vertex or freely. Bob has free endpoints and minimizes over his whole walk after Alice chooses hers.

Alice has vertices $s,h,a_0,a_1$. The designated edges are the start $s\to h$, the reads $h\to a_j$, the returns $a_j\to h$ and the end $h\to s$. All other Alice edges pay $-2$ on every Bob edge. Use the automaton states and one guard $g$ as Bob's vertices. The start pays zero on destinations in the initial set or at $g$, and one elsewhere. Read $j$ pays zero on the automaton's $j$-transitions and on $g\to g$, and one elsewhere. A return pays zero on the diagonal and one off it. The end pays zero on accepting sources and one elsewhere. All entries are payoffs on actual edges of Bob's complete graph.

A block starting and ending at $s$, with $m$ reads and the corresponding returns between the start and end edges, has length $2+2m$. For any pair of external Bob endpoints, it has minimum payoff zero if the automaton accepts the read word and one if it rejects. A zero-cost path has to enter an initial state and follow an accepting run with zero-cost diagonal returns. The alternate zero-cost reading path through $g$ pays one at the end and is always available, including for the empty word. The start depends only on the destination and the end only on the source. Thus the block matrix is constant across external endpoints.

Split any Alice word at its $p$ penalty edges. Within each of the at most $p+1$ remaining runs, take the complete blocks between successive visits to $s$. At most two residual pieces remain in each run. Taking $g$ along the read and return edges costs zero, and at most one end edge can charge one in each piece. Both the penalty edges and the constant block matrices allow the choices of consecutive pieces to be joined into one Bob walk. Each rejected full block uses at least $2+2\ell$ edges. Thus, for the unnormalized maximum $F_N$ at horizon $N$,
$$
F_N\le\frac{N}{2+2\ell}+2(p+1)-2p=\frac{N}{2+2\ell}+2,
$$
where the fraction is zero for a universal automaton. For finite $\ell$, start at $s$, repeat a shortest rejected block and pad with a prefix. Each full block contributes one for every pair of Bob endpoints, and all remaining edges have nonnegative cost. From any prescribed Alice start, one can first reach $s$ in at most two designated edges with nonnegative cost. This gives $F_N\ge\lfloor(N-2)/(2+2\ell)\rfloor$ for $N\ge2$. In the universal case any indefinitely extendible walk on designated edges gives $F_N\ge0$. These bounds give the value.

**Corollary 62.2 (Complexity of the closed integer-payoff threshold).** For the four-vertex Alice class above, deciding whether $V$ is at least a positive binary rational threshold is PSPACE-complete. The same upper bound holds for arbitrary primitive Alice and complete Bob with binary integer payoffs. For fixed Bob size and payoff bound $M$, exact finite-horizon values are computable in time polynomial in $M$, the explicit graph sizes and the binary horizon length.

The subset construction gives $\ell\le 2^b-1$ whenever a rejected word exists, by removing repeats on a shortest walk to a rejecting subset. Thus the closed test $V\ge2^{-b-1}$ decides binary NFA nonuniversality, which is PSPACE-complete. The bound on $\ell$ includes equality and the threshold has $O(b)$ bits. [Gawrychowski, Lange, Rampersad, Shallit and Szykuła, NFA universality](https://arxiv.org/abs/1702.03961)

For the upper bound, write each Bob score row as $a\mathbf1+v$ with $\min_jv_j=0$, initially $a=0$ and $v=0$. If Alice chooses edge $e$, put $y_j=\min_i(v_i+P_e(i,j))$ and $t=\min_jy_j$. The next state is $(a+t,y-t\mathbf1)$. The complete Bob graph and payoffs in $[-M,M]$ imply $|y_j-y_l|\le2M$ by comparing the same input terms in both columns, and $|t|\le M$. With $B$ Bob vertices the resulting graph on Alice vertices and integer normalized rows has at most $U=|V_A|(2M+1)^B$ states, with additive edge weight $t$. Its reachable maximum cycle mean equals the asymptotic value by deleting cycles for the upper bound and reaching and repeating a maximizing cycle for the lower bound. A nondeterministic polynomial-space procedure guesses a reachability path of length at most $U-1$ and a nonempty closed walk of length at most $U$. It stores the current state, the chosen cycle start, the counters and the total weight, and compares the average against the threshold by cross multiplication. Since $\log U$ is polynomial in the input length, PSPACE membership follows. For fixed $B$, the finite state graph has size polynomial in $M$ and the explicit graphs. Its max-plus matrix powers give the exact horizon values by repeated squaring.

The exact offline payoff is equation (6) of Meyerovitch and Young. Their Theorem C computes the rational value for integer payoffs on primitive graphs. Theorem 62.1 gives a restricted complexity classification through a literal automata reduction. Its integer construction lies within the Q6.1 input domain, and field membership for the general domain remains open. The single-seat Pro review through the NyxID Oracle broker checked block endpoints, the penalty estimate and the space bound. The exact integer replay checks 114 automata against 7,296 horizon and start combinations, using direct enumeration of both walks at the smallest horizons. Daviaud, Guillon and Merlet already prove the underlying PSPACE classification in their minimum-product convention. Given their three max-plus matrices $M_j$ in $\{0,-1\}$, make each Alice edge ending at vertex $j$ emit letter $j$ and pay $-M_j(i,l)$ on Bob's edge $i\to l$. Then the literal free-endpoint offline value is the negative of their radius. Every prescribed Alice start emits every word, and duplicating an emitting vertex gives four Alice vertices. With payoffs in $\{0,1\}$ the normalized Bob rows form a graph of at most $2^B$ states when there is no restriction on emitted words. A positive cycle mean therefore passes the closed threshold $2^{-B}$. This transfers their classification to the present graph conventions. Their projective-state proof also precedes the normalization argument above. [Daviaud, Guillon and Merlet, Theorem 6](https://arxiv.org/html/1612.02647v2#Thmtheorem6)

The quantitative contribution here is the exact shortest-rejection formula in Theorem 62.1. The independent Codex CLI review verified the proof and the sign and endpoint conventions of the prior reduction. [Meyerovitch and Young, equation (6) and Theorem C](https://arxiv.org/html/2603.21449v1) · [Integer replay](../q61-automata-complexity-20261203/replay.py)

## 63. Two physical matrices force field membership

**Theorem 63.1 (Two-matrix field-membership obstruction).** Let $F$ be any subfield of $\mathbb R$. Let Alice be an arbitrary finite primitive directed multigraph (parallel edges allowed), with either a freely chosen or a prescribed initial vertex. Let Bob be the complete two-state graph, including both loops, and give every Alice edge one of at most two fixed physical payoff matrices $Q_1,Q_2\in F^{2\times2}$. In the literal Meyerovitch--Young offline game, with both Bob endpoints free, the value $V$ belongs to $F$. Consequently a counterexample over $K=\mathbb Q(\sqrt2)$ with complete two-state Bob needs at least three distinct physical matrices. This is a lower bound on physical matrices, not on scalar entries or on projective maps after scalar rewards are discarded; the three-matrix and unrestricted finite-alphabet cases remain open.

For a legal Alice word $w=e_1\cdots e_n$ put
$$
F_e(A)_j=\min_i(A_i+Q_e(i,j)),\qquad
W(w)=\min_j(F_{e_n}\cdots F_{e_1}(0,0))_j,
$$
and $A_n=\max_{|w|=n}W(w)$. Splitting a free Bob walk at its penultimate state gives exactly this recurrence, including the final minimum over both actual terminal states; every edge has physical duration one. Monotonicity, additive homogeneity and sup-norm nonexpansiveness give $V=\lim_nA_n/n$, and primitive Alice connectors give the same limit from every prescribed start.

Write $x=A_0-A_1$ and $m=(A_0+A_1)/2$. For
$$
Q=\begin{pmatrix}a&b\\c&d\end{pmatrix},\quad
\alpha=c-a,\quad\beta=d-b,\quad l=\min(\alpha,\beta),\quad u=\max(\alpha,\beta),
$$
set $p(x)=\max(l,\min(u,x))$ and $\tau_Q=\min(a+d,b+c)/2$. Directly taking the two column minima gives
$$
x'=s\,p(x)+\kappa,\qquad m'-m=r_Q(x):=\tau_Q-\frac{|x-p(x)|}{2},
\tag{63.1}
$$
where $(s,\kappa)=(+1,a-d)$ if $\alpha>\beta$ and $(s,\kappa)=(-1,c-b)$ if $\alpha<\beta$. If $\alpha=\beta$, the projective map is constant and every occurrence is a reset. Otherwise the closed interval $[l,u]$ is uncut; outside it the map is a strict reset, while endpoint ties remain uncut. With
$$
B=\max_{e,i}|Q_e(i,0)-Q_e(i,1)|,
$$
the interval $X=[-B,B]$ contains every physical difference after one step. Every reset has one output in $F$; adjoining Alice's vertex gives a finite set of reset profiles. For a virtual starting profile $(x/2,-x/2)$, the score of the same word differs from the zero-start score by at most $B$, so virtual profiles preserve the literal free-endpoint value.

There is first a finite-orbit branch. After deleting resets, each map is an isometry $x\mapsto sx+\kappa$ and there are at most two generators. The orbit in $X$ is finite when there is at most one nonconstant generator, when two translations have rationally dependent shifts, when there is one translation and one reflection, or when there are two reflections: in the last two cases the orbit lies in $(z+t\mathbb Z)\cup(b-z+t\mathbb Z)$ for a suitable $t$. Guards only shrink these sets. If uncut lengths are bounded, every sufficiently long word has a reset and the same finite conclusion follows. Exact exploration of the finite profiles, with each edge labelled by its gain in $F$ and its physical duration, gives a finite weighted graph; its greatest reachable cycle mean is $V\in F$.

It remains to consider two translations with rationally independent nonzero shifts $\kappa_1,\kappa_2$. Put
$$
h=\frac{\tau_1-\tau_2}{\kappa_1-\kappa_2},\qquad
\lambda=\frac{\kappa_1\tau_2-\kappa_2\tau_1}{\kappa_1-\kappa_2},\qquad
\tau_i=\lambda+h\kappa_i.
\tag{63.2}
$$
On every uncut word of physical duration $t$, with initial and terminal differences $x_0,x_t$, the total mean gain is therefore
$$
G=\lambda t+h(x_t-x_0),\qquad |G-\lambda t|\le 2B|h|.
\tag{63.3}
$$
The terminal correction in (63.1), the first piece through a reset and the last piece after a reset are bounded as well. If $R_0$ bounds $|r_Q|$ on $X$, take $C_0=2B|h|+R_0+|\lambda|$. Every actual first-reset return of physical duration $L\ge1$ and gain $g$ then satisfies
$$
|g-\lambda L|\le C_0.
\tag{63.4}
$$

Let $\mathcal R$ be the finite reset-profile set and retain every actual first-reset return as an arrow, labelled by its physical word, gain and duration. Let $S$ be the supremum of gain/duration over nonempty closed reset walks. Repetition of a closed walk, followed by a bounded primitive connector, gives $V\ge S$; arbitrarily long uncut words give $V\ge\lambda$. Conversely split any word into its initial piece, reset walk and final piece, and delete simple reset cycles. If $M=|\mathcal R|$, the remaining path has at most $M-1$ arrows, so (63.4) gives $V\le\max(\lambda,S)$. Thus
$$
V=\max(\lambda,S).
\tag{63.5}
$$
If $S\le\lambda$, this already puts $V$ in $F$. If $S>\lambda$, choose a witnessed cycle rate $r\in F$ with $r>\lambda$. A simple reset cycle has at most $M$ rank-one reset profiles, and (63.4) gives
$$
\frac gL\le\lambda+\frac{MC_0}{L}.
$$
Hence every simple cycle with rate at least $r$ has the finite physical-duration cutoff
$$
D=\left\lfloor\frac{MC_0}{r-\lambda}\right\rfloor.
\tag{63.6}
$$
Every longer simple cycle has rate strictly below $r$. There are finitely many physical Alice words of duration at most $D$ and finitely many profiles, so a finite maximum attains $S$ and lies in $F$. This rank-one reset period cutoff is why a bounded projective profile set is enough here; no periodicity assumption is made in the uncut part.

The proof allows an infinite score set and a nonperiodic optimum. Let $\rho=\sqrt2$, $c=1+\rho$, and use one primitive Alice vertex with two loops, with complete two-state Bob and
$$
Q(\delta,\tau)=
\begin{pmatrix}\tau+\delta/2&\tau+\delta/2+c\\
\tau-\delta/2+c&\tau-\delta/2\end{pmatrix},
$$
for $(\delta,\tau)=(1,1)$ and $(-\rho,0)$. Then $x'=\operatorname{clip}_{[-c,c]}(x+\delta)$ and $r=\tau-|x+\delta-x'|/2$. With $h=\rho-1$ and $\lambda=2-\rho$, the inequality $r-\lambda\le h(x'-x)$ gives $W(w)\le n\lambda$ from physical zero. Choosing $+$ for $x<\rho$ and $-$ otherwise yields the uncut rotation $x\mapsto x+1\pmod c$ and
$$
W(w_n)=n\lambda-(1/2-h)x_n\ge n\lambda-(1/2-h)c.
$$
The $x_n$ are all distinct, so the physical score set is infinite and $V=2-\sqrt2$. A periodic word with $p$ pluses and $q$ minuses has $D=p-q\rho\ne0$ and repeated rate at most $(p-|D|/2)/(p+q)<\lambda$; no eventually periodic Alice word attains $V$. Replacing $\tau_+=1$ by $3$ gives the reset-dominated check: the baseline is $3\rho/(1+\rho)$ while the plus loop has value $5/2$, with the same free endpoints and unit physical duration.

**Corollary 63.2 (Effective uncut-mortality branch).** In the independent-translation case, suppose the two physical branches are translations by $p$ and $-q$ with $p,q>0$ in $K=\mathbb Q(\sqrt2)$ and $p/q$ irrational, with arbitrary finite primitive Alice control, closed guards and the invariant physical interval $X$. It is decidable whether uncut words of arbitrarily large physical duration exist; when they do not, an effective upper bound on their duration is computable.

Indeed, with $L=p+q$ and $\alpha=p/L$, write $x=-B+L(k+t)$ with finitely many heights $k$ and $t\in[0,1)$. The two branches act by the irrational rotation $t\mapsto\{t+\alpha\}$, while each open phase cell carries a finite relation on Alice vertices and heights. Compactness turns arbitrarily long closed-guard words into an infinite path, and irrationality leaves a cut-free tail. A canonical phase avoiding all cut orbits has the same nonempty open relation factors; every such factor recurs with a uniform effective gap. Thus an empty finite relation product is equivalent to mortality. Exact $K$ interval enumeration supplies the recurrence regulator and the first empty length, so this corollary selects the finite-score branch of Theorem 63.1. It does not compare $S$ with $\lambda$ in the surviving unbounded branch. [Mortality source](../q61-two-matrix-field-membership-20261203/owner-uncut-mortality.txt)

The ordinary proof and the exact finite replay are preserved byte for byte in [proof.txt](../q61-two-matrix-field-membership-20261203/proof.txt) and [replay.py](../q61-two-matrix-field-membership-20261203/replay.py). The replay uses exact $\mathbb Q(\sqrt2)$ pairs, checks 1,285 normal-form phase cases, 840 Alice words against 19,040 Bob walks with both endpoints free, 512 physical rotation steps, and the finite-orbit and reset-dominated examples. Their source hashes are respectively `89f62be96282eaab10020953442f8f50292e16c72b8dfd2f259773ba1a36e609`, `7e3e299e6d26fc8a8870e8d67741b8db9e8e9acd5c6576b2c41bcc2c998c8baa`, and `5244ed6a135e4fd3059f77188cd7ddd25f3d29453b4834149607bd492e97460b` for `owner-uncut-mortality.txt`. The replay is finite evidence for the literal recurrence; the all-input and asymptotic assertions are supplied by the proofs. The three-matrix and full finite-alphabet cases remain open.

## 64. An exact value algorithm for a one-vertex Alice with two matrices

**定理 64.1 (Exact value with a two-matrix loop alphabet).** In the original offline game over $K=\mathbb Q(\sqrt2)$, assume that Bob is complete on two vertices and Alice has one vertex, with loops using at most two physical payoff matrices. The exact value is computable in $K$. For any primitive Alice controller the same conclusion holds if the two uncut translations have opposite rationally independent shifts and the reward slope below belongs to $[-1/2,1/2]$.

*Proof.* In the finite-orbit cases of §63, explore the reachable score graph and compute its largest reachable cycle mean. If the two independent translation shifts have the same sign, the bounded score interval forces a finite uncut length bound. The finitely many reset seeds then give a finite reachable score graph.

For the remaining shifts $p,-q$ with $p,q>0$, write $\tau_i=\lambda+H\kappa_i$ for the two uncut rewards. With true score difference $x$ before the step and $x'$ after it, write $z=x+\kappa_i-x'$. The exact gain of the mean score satisfies

$$
r_i(x)-\lambda=H(x'-x)+Hz-|z|/2. \tag{64.1}
$$

If $|H|\le1/2$, the last two terms sum to a nonpositive quantity. Telescoping shows that the limiting value is at most $\lambda$. The closed-guard decision in §63 tests whether uncut lengths are unbounded. If so, uncut witnesses attain $\lambda$ in the limit by the same telescoping identity. If the lengths are bounded, the reset seeds and effective length bound give a finite reachable score graph.

If $H>1/2$, use $Hz-|z|/2\le(H-1/2)z$ for either sign of $z$. Over $n$ steps, substituting $\sum z=\sum\kappa_i-(x_n-x_0)$ yields total mean gain at most

$$
n\lambda+(H-1/2)\sum\kappa_i+(x_n-x_0)/2
\le n[\lambda+(H-1/2)p]+O(1).
$$

Repeat the $p$ loop. Its clipped translation reaches its upper fixed endpoint in finitely many steps and then has $z=p$ at every step. The resulting rate is $\tau_+-p/2=\lambda+(H-1/2)p$. If $H<-1/2$, the inequality $Hz-|z|/2\le(H+1/2)z$ and $\kappa_i\ge-q$ give an upper rate $\lambda-(H+1/2)q$. Repeating the $-q$ loop reaches its lower fixed endpoint and attains $\tau_--q/2=\lambda-(H+1/2)q$.

The final free-endpoint minimum differs from the mean by at most $B/2$ on the bounded score interval. The calculation starts from the physical zero score, and all operations on rates and bounds use exact arithmetic in $K$. The comparisons above give the exact algorithm in each branch. $\square$ [Author proof](../q61-two-matrix-field-membership-20261203/owner-single-vertex-exact-value.txt)

For a general primitive Alice controller and a slope outside $[-1/2,1/2]$, the existence of a favorable pure-matrix cycle suffices for the same formula. The exact comparison in the remaining higher-slope cases is open.

## 65. Exact values for two physical matrices and an arbitrary controller

**定理 65.1 (The two-matrix case of the exact-value question).** In the offline game of Meyerovitch and Young with payoffs in $K=\mathbb Q(\sqrt2)$, let Alice have any finite primitive directed multigraph and let Bob be complete on two vertices. Suppose at most two distinct physical payoff matrices occur. The value with free Bob endpoints is computable exactly in $K$. The algorithm also decides whether an eventually periodic Alice word attains it. Alice may have a prescribed initial vertex.

*Proof.* Sections 63–64 give the clipping normal form, the effective finite-score cases, and a decision for bounded uncut lifespan. It remains to treat the two independent opposite shifts $p,-q$ with unbounded uncut lifespan. Set $L=p+q$, $\alpha=p/L$, and write the Bob score difference as $x=-B+L(k+t)$ with bounded integer height $k$ and $0\le t<1$. Both uncut moves induce the rotation $R(t)=\{t+\alpha\}$. At phase $t$, the closed guards give a finite transition relation $A(t)$ on pairs of Alice vertices and heights. Taking the image under this relation defines a map $f_t$ on the finite set $Q$ of subsets of these pairs. Thus one starting profile gives a deterministic sequence of reachable subsets. Its entries retain all actual uncut paths, with their feasible Alice endpoints.

The map $f_t$ is constant on each open cell of a partition by finitely many cuts in $K$. Use the true guard values at cut points. A computable rotation orbit avoiding every cut has an effectively uniformly recurrent word of maps. Its factors are exactly the words on open itinerary cells. Its recurrence regulator is computed by covering the circle by finite backward translates of each open itinerary cell. To find the minimum transformation rank $r$ among factors, test for factors of rank at most $j$ using the finite automaton that stores their composite map on $Q$. This is a monadic second-order test in the word, decidable by Muchnik, Pritykin and Semenov's Theorem 3.1.6. Find a minimum-rank factor and use its recurrence bound to choose $N$ such that every factor of length at least $N$ has rank $r$.

For a phase whose orbit avoids the cuts, let $F(t)$ be the image of $Q$ under the preceding $N$ maps. Its cardinality is $r$. The image $f_t(F(t))$ is contained in $F(Rt)$ and has size $r$, so the map between these fibres is bijective. Both $F$ and the ordered fibre permutation are constant on finitely many open phase cells, with cuts in $K$. Order the elements of every fibre and use the coordinate $j+t$ for the $j$th sheet. The map in these coordinates is piecewise translation on $[0,r)$. Complete each branch by including its left endpoint and excluding its right endpoint. The base rotation and each fibre permutation remain bijective at the cuts under this convention. This gives a finite interval exchange $T$ with exact base rotation at every point. It is aperiodic because $\alpha$ is irrational.

Its connections are computable. For two formal cuts $d,d'$ a positive hit time $m$ must satisfy $m\alpha=t(d')-t(d)$ modulo $\mathbb Z$. Comparing the coefficient of $\sqrt2$ gives at most one candidate integer $m$. Check the rational coefficient modulo $\mathbb Z$ and iterate $T$ at that time. This finds every connection. Boshernitzan's Theorems 2.16–2.17 compute the minimal components from the finite connection set and interval transition graph. Each forward orbit is dense in its component, which is a finite union of intervals with endpoints in $K$. With no connections, the infinite distinct orbit condition gives minimality by Keane's theorem.

Fix one exact post-reset profile $a$ and initialize its reachable subset as a singleton. Every relevant physical, chart, or component cut has at most one hit time from its base phase. Compute these times by the same coefficient comparison. Simulate the prefix with the true closed guards, then continue on $T$ after the last exceptional time plus $N$. The last $N$ open-cell updates put the reachable subset in its corresponding $F(t)$. The component reached from $a$ is therefore determined by its actual prefix. A strict reset to a fixed profile always restores its exact singleton state, so a previous return does not affect the component that follows this prefix.

Write the uncut rewards as $\tau_e=\lambda+H\kappa_e$, where $\kappa_e$ is the shift. On each open component piece, the reachable subset and the available strict reset sides are fixed. If the final reset edge $e$ gives profile $b$ from phase $x$, a first-reset return of duration $\ell$ and mean gain $g$ has excess

$$
g-\lambda\ell=H(x-x_a)+r_e(x)-\lambda.
$$

Here $x_a$ is the initial phase of $a$ and $r_e$ is the actual mean gain on the final edge. The excess is affine on the piece. The exact supremum $C(a,b)$ is the maximum over all finite exceptional-prefix opportunities and the larger endpoint limit on each nonempty eligible open interval of the reached component. Density justifies those interval suprema. Also record whether the supremum is attained, either at a prefix opportunity or on an open piece with constant excess equal to the supremum.

On the finite graph of reset profiles with weights $C(a,b)$, a positive-total cycle exists exactly when a positive-excess actual reset cycle exists. A positive margin permits independent approximations to the individual arc suprema. All actual returns concatenate at the exact profiles, including the free-endpoint comparison used in §63. If the sign test is negative, the value in the unbounded-uncut branch is $\lambda$. If it is positive, search for an actual cycle with rate strictly above $\lambda$ and apply the finite duration cutoff of §63 to compute the exact best rate.

In the finite-score and strictly above-$\lambda$ branches, an attaining period comes from the cycle calculation. At value $\lambda$ an attainable zero-excess cycle exists exactly when a zero-total cycle uses only edges with attained supremum. An eventually periodic Alice word must reset infinitely often in this branch, because its uncut displacement per period is nonzero and the phase is bounded. The pair of post-reset profile and word position then repeats, producing an actual reset cycle with its limiting rate. Conversely, an actual zero-excess cycle can be repeated. This gives the claimed decision. $\square$ [Full proof and explicit two-vertex example](../q61-two-matrix-exact-controller-20261204/proof.txt)

**推论 65.2 (Synchronized translation alphabets).** Allow a finite matrix alphabet whose nonconstant uncut branches are translations $\kappa_e$ with $\kappa_e/L\in\alpha+\mathbb Z$ for common supplied $L>0$ and irrational $\alpha\in K\cap(0,1)$. Suppose the uncut rewards satisfy $\tau_e=\lambda+H\kappa_e+U(v)-U(w)$ for field coefficients and a vertex potential. With complete two-state Bob and any finite primitive Alice, the exact value and eventual periodic attainment are decidable.

The common phase rotation and finite height description persist. The mortality test of §63.2 applies to the same finite relations with the new height increments. On every uncut prefix the additional vertex potential telescopes. A constant branch always resets, and its singleton threshold is included among the exceptional cuts. Its final-edge gain is affine on either open side. The same exact supremum graph and the comparisons of Theorem 65.1 apply. [Proof](../q61-two-matrix-exact-controller-20261204/proof.txt)

The algorithm treats the original free-endpoint payoff and its physical time variable. The general problem with unrestricted primitive graphs and payoff alphabets remains open. [Meyerovitch–Young Q6.1, v1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1) · [Muchnik–Pritykin–Semenov](https://arxiv.org/abs/0903.5316v1) · [Boshernitzan](https://doi.org/10.1017/S0143385700004521)
## 追加锚（本行以下为增补区）

## 66. Two observable registers without a common switching toll

This append concerns exact wordwise scoring and a fixed word threshold in the original offline game. In [Meyerovitch–Young v1, §4, equation (6)](https://arxiv.org/html/2603.21449v1#S4.E6), Alice chooses a whole walk in $H$ before Bob minimizes over whole walks in $G$, with both Bob endpoints free:

$$
W(w)=\min_{q\in\mathcal W_{|w|}(G)}\sum_jP(q_j,w_j),\qquad
V_n=\max_{w\in\mathcal W_n(H)}W(w),\qquad V=\lim_{n\to\infty}V_n/n.
$$

We follow this ordered display; the preceding prose repeats $H$ for Bob. Multigraphs and loops are allowed by v1 §2.2. Theorem C assumes integer payoffs; rational scaling does not cover these irrational fees. [Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1) asks about an exact-value algorithm and field membership for arbitrary primitive graph pairs over $K=\mathbb Q(\sqrt2)$. The construction below establishes neither universal assertion. In fact its value is zero at every horizon. Alice has one vertex, so prescribed and free initial vertices coincide.

**定义 66.1 (The complete physical game).** Put $\theta=\sqrt2-1$. Alice has eight distinct loops $I,X^+,X^-,Y^+,Y^-,p_0,p_1,p_2$. Bob has vertices $0,1,2$ and exactly one edge for every ordered pair, including loops. Both adjacency matrices are positive, hence primitive. Define

$$
C=\begin{pmatrix}0&10&11\\12&0&13\\14&15&0\end{pmatrix},\qquad
M_d(i,j)=C(i,j)+d_j,
$$

where the shifts for $I,X^+,X^-,Y^+,Y^-$ are respectively

$$
(0,0,0),\quad(0,\theta,0),\quad(0,\theta-1,0),\quad
(0,0,\theta),\quad(0,0,\theta-1).
$$

For $p_i$, every entry of row $i$ is $-32$ and every entry of the other two rows is $1$. These formulas specify all $72$ actual finite payoffs in $\mathbb Z[\sqrt2]$; no transition is forbidden. With $A(\varepsilon)=(0,0,0)$, use the literal recurrence

$$
F_e(A)_j=\min_i(A_i+M_e(i,j)),\qquad A(we)=F_e(A(w)),\qquad W(w)=\min_jA_j(w). \tag{66.1}
$$

Splitting Bob's walks at their last edge proves this identity by induction, including all $3^{|w|+1}$ vertex sequences. No online response or interchange of the two optimizations is involved.

**命题 66.2 (Global bound, exact values and a same-time grid).** Every reachable score has spread at most $17$, and

$$
F_{p_i}(A)=(A_i-32)\mathbf1,\qquad V_n=0\ (n\ge0),\qquad V=0. \tag{66.2}
$$

For every $k\ge0$ and $0\le a,b\le k$, an actual word $w_{k,a,b}$ of length exactly $2k$ satisfies

$$
A(w_{k,a,b})=(0,x_a,x_b),\quad x_a=\{a\theta\},\quad W(w_{k,a,b})=0,
\qquad W(w_{k,a,b}p_i)+32=x_{a_i},\quad(a_1,a_2)=(a,b). \tag{66.3}
$$

*Proof.* The move entries lie between $-1$ and $16$. Comparing two column minima via a minimizing row bounds their difference by the largest rowwise column difference, hence by $17$ independently of the input. Probes have identical columns. At every physical score an undesignated probe candidate exceeds its designated one by $A_j-A_i+33\ge16$. Thus every probe is a strict unique-predecessor full projective reset, giving (66.2)'s first identity. A move has its $00$ diagonal candidate of cost zero, so $F_e(A)_0\le A_0$; a probe has $F_{p_i}(A)_0\le A_0-15$. Hence $W(w)\le A_0(w)\le0$. The word $I^n$ fixes zero and attains zero, proving the value statements including $n=0$. Equivalently, on spread at most $17$, the finite piecewise-affine potential $H(A)=A_0-\min A$ obeys

$$
H(A)-H(F_e(A))-[\min F_e(A)-\min A]=A_0-F_e(A)_0\ge0.
$$

From $(m,m+x,m+y)$ with $x,y\in[0,1)$, choose $X^+$ when $x+\theta<1$, otherwise $X^-$, to rotate $x$; use the analogous $Y$ rule for $y$. The proposed diagonal scores lie in $[m,m+1)$ while every off-diagonal candidate is greater than $m+9$, so these are the true minima. The minus branch includes a wrap to zero; a nonzero irrational iterate cannot hit the ambiguous wrap equality. Take $a$ balanced $X$ rotations, $k-a$ copies of $I$, then $b$ balanced $Y$ rotations and $k-b$ copies of $I$. This proves (66.3). The coefficient of $\sqrt2$ in $x_a$ is $a$, so its $(k+1)^2$ scores are distinct. The probe identity proves the two readouts, each with a free terminal endpoint. Irrational rotation density makes the union of the projective grids dense in $[0,1]^2$. $\square$

**定理 66.3 (Exactly two real projective registers).** There is no exact observer assigning arbitrary finite control $q(w)$ and one real register $t(w)$ to every prefix, with two fixed uniformly semialgebraic residual formulas

$$
R_i(q,n,t)=W(wp_i)-W(w),\qquad n=|w|,\quad i=1,2. \tag{66.4}
$$

The exact clock is free; the encoding, jumps and update rules may be arbitrary. Uniformity means one finite formula over real constants, including its finite branches and guards, rather than increasing formula complexity with $n$. Two real projective registers and an additive score accumulator suffice on all words.

*Proof.* First, if $S$ has $m$ distinct real elements, a nonzero polynomial $P(X,Y)$ of total degree $D$ has at most $Dm$ zeros on $S^2$. Write its degree in $Y$ as $d$. Its nonzero leading coefficient in $X$ has degree at most $D-d$, so at most $D-d$ exceptional $X$-values can allow a whole column of $m$ zeros. At each other $X$ there are at most $d$ zeros. If $D-d<m$ this gives at most $(D-d)m+(m-(D-d))d\le Dm$; otherwise $m^2\le Dm$ is enough.

Next a fixed finite uniformly semialgebraic family of maps from subsets of $\mathbb R$ to $\mathbb R^2$, parametrized by a real clock $n$, has its fixed-$n$ image contained in a nonzero polynomial zero set of uniformly bounded degree. Indeed quantifier elimination gives one Boolean formula for the union of the images, using finitely many polynomials in $(n,X,Y)$. At each fixed $n$, cell decomposition bounds the image dimension by one, so its interior is empty. Specialize the formula and discard identically zero polynomials, replacing their sign conditions by their truth values. Away from the zeros of the remaining polynomials every sign, and hence membership, is locally constant. No such point can belong to the image. Their product is therefore a nonzero polynomial vanishing on the image, with degree bounded by the sum of the original degree bounds. If no factors remain, the image is empty and polynomial $1$ suffices. This argument includes exceptional clock values, unbounded domains, strict or weak guards, and arbitrary real coefficients.

Apply this fact to the joint pair $(R_1+32,R_2+32)$ and the finite union over $q$. Let $D$ be its uniform degree bound. At $n=2k$, (66.3) puts $S_k^2$, $S_k=\{x_0,\ldots,x_k\}$, into its image. Thus $(k+1)^2\le D(k+1)$, impossible for $k+1>D$.

For an ordinary scorer with output $s+o_q(t)$ and update $(q,t,s)\mapsto(q',T_{q,e}(t),s+r_{q,e}(t))$, the additive scalar cancels in the probe residual, leaving $r_{q,p_i}(t)+o_{q'}(T_{q,p_i}(t))-o_q(t)$. Finite semialgebraic updates and readouts therefore satisfy (66.4). The theorem even allows arbitrary updates whenever those residuals remain uniformly semialgebraic. It also applies to two-state Bob word scorers with finitely many control tracks and finite semialgebraic letter translations, including a finite choice of bounded-length target words. It requires the same original word and legal continuations. Optimizing over alternative lifts is a different operation. If the joint readouts at time $2k$ use $L$ affine pieces in total, their images lie in $L$ lines or points, each meeting $S_k^2$ in at most $k+1$ points; hence $L\ge k+1$ even without uniformity in time.

For the upper bound put $z_i=A_i-A_0$ for $i=1,2$, $s=A_0$, and $u=(0,z_1,z_2)$. Compute $h_j=\min_i(u_i+M_e(i,j))$, update $s'=s+h_0$, $z_i'=h_i-h_0$, and output $s+\min(0,z_1,z_2)$. These finite piecewise-affine maps realize (66.1) on every word. Exactly two real projective registers are therefore optimal in the stated scoring model. $\square$

**定理 66.4 (One fixed closed threshold).** The language $\mathcal L=\{w:W(w)\ge-32\}$ has at least $(k+1)^2$ pairwise distinct right residuals at time $2k$. For $k\ge1$ any two grid prefixes are separated by a common literal suffix of length at most $96k+1$, with strict inequalities on opposite sides of $-32$. Consequently no fixed finite control decides $\mathcal L$ on all words, even with the exact clock and arbitrary time-dependent transitions and decisions. Equality at the threshold is attained and accepted.

*Proof.* Choose a differing coordinate of two grid scores, with values $x<x'$ in $[0,1)$. Choose $j\ge1$ such that

$$
1-x'<\{j\theta\}<1-x,\qquad t=\{j\theta\}-1\in(-1,0).
$$

Take the $j$ balanced rotations of that coordinate from zero, and change only their first plus letter to a minus letter. Every nonempty partial sum is the original balanced sum less one, hence lies in $[-1,0)$. For either physical prefix the proposed coordinate scores throughout the same word lie in $(-1,1)$, with coordinate zero fixed at zero and the other coordinate in $[0,1)$. Every diagonal candidate is less than $1$, whereas every off-diagonal candidate is greater than $8$. Thus the literal word really follows those diagonal minima for both prefixes. Append the probe of the chosen coordinate. Its two actual free-endpoint payoffs are $-32+x+t$ and $-32+x'+t$, strictly below and above $-32$. The other coordinate does not affect this probe.

For the quantitative choice of $j$, any two distinct grid values have gap $|d\sqrt2-N|$ for integers $1\le|d|\le k$ and $N$. The gap is less than one and the conjugate factor has magnitude at most $2\sqrt2 k+1<4k$. Their product is a nonzero integer, so the gap exceeds $1/(4k)$. Take the first continued-fraction convergent $p/q$ of $\theta=[0;2,2,\ldots]$ with $q\ge32k$. The denominator recurrence $q_{r+1}=2q_r+q_{r-1}$ gives $q<96k$. The residues $jp/q$ for $0\le j<q$ form the uniform circle grid. Since $|\theta-p/q|<1/q^2$, each corresponding $\{j\theta\}$ is within circular distance $1/q$ of that grid point. Some residue is consequently at distance at most $3/(2q)$ from the midpoint of $(1-x',1-x)$. This is strictly less than half the interval length. The midpoint's distance from either circle boundary is also at least half that length, so the circular estimate gives an interior point of the ordinary interval. It has $j\ne0$. The $j$ translations and probe have length $j+1\le96k+1$.

All pairs among the $(k+1)^2$ prefixes are separated. Equal finite-control states at the same time would give the same answer after every common suffix, even with arbitrary clock dependence, a contradiction for large $k$. This also proves nonregularity. Directly probing a zero chosen coordinate gives payoff exactly $-32$, which the closed threshold accepts. The value computation in (66.2) is unaffected. $\square$

**命题 66.5 (Nonuniform fees and an optimal recurrent square).** The displayed moves cannot be transformed into common-toll matrices $f_i+c\mathbf1_{i\ne j}$ by row or column offsets and independent row or column permutations. All conclusions of 66.2–66.4 persist when the six off-diagonal fees vary independently over $K\cap[10,15]$. There is a single optimal infinite word with recurrent projective closure $[0,1]^2$ and infinitely many strict full resets.

*Proof.* Mixed differences $M(i,j)+M(k,l)-M(i,l)-M(k,j)$ cancel offsets, and permutations preserve their absolute-value multiset. A common-toll matrix has nonzero absolute mixed differences only $|c|$ or $2|c|$. Every displayed move has three principal differences $-22,-25,-28$, excluding such a presentation. The same obstruction holds whenever the multiset has more than two positive values, including a neighborhood of this example. Independent fees throughout $[10,15]$ preserve the spread bound, strict probes, diagonal trajectories and value certificate used above, though some choices may themselves have common tolls. Also, the $11$ minus $00$ loop costs in $X^+$ and $X^-$ are $\theta$ and $\theta-1$. Alice-edge offsets cancel these differences and product-vertex coboundaries vanish on loops. They cannot both belong to $\delta\mathbb Z$ for any $\delta>0$: their difference forces $1\in\delta\mathbb Z$, then $\delta$ rational and $\theta$ rational. These are concrete gauge obstructions, not exclusions of arbitrary game reductions.

Enumerate every pair $(a_j,b_j)\in\mathbb N^2$ once, with stages indexed by $j\ge1$. Stage $j$ consists of $p_0$, then $a_j$ balanced $X$ rotations, $b_j$ balanced $Y$ rotations and at least $j$ copies of $I$. Each stage visits $(x_{a_j},x_{b_j})$, and all intermediate projective scores stay in $[0,1)^2$. Every open subrectangle contains infinitely many of these visited pairs by irrational density; the recurrent closure is the full square. Each $p_0$ is a strict full reset. During stage $j$ the actual payoff is $-32j$, while at least $(j-1)j/2$ earlier idle edges have elapsed. Thus $j/n\to0$ along the whole word, and $W(w_{[1,n]})/n\to0=V$. $\square$

The two-index grid mechanism is credited to `q61-projective-chamber-rank/result.txt`, §6, which ruled out bounded-shift integer indices. The two-state projection in `q61-nondiscrete-two-coordinate-next/proof.txt`, §§1–5, optimizes over lifts and is consistent with this wordwise obstruction. The [weighted-row certificates, §§6–8 and 10](MEYEROVITCH_YOUNG_WEIGHTED_SYNCHRONIZED_QUADRATIC_STRIPS.md) give sufficient finite value certificates; infinitely many normalized scores alone do not invalidate them. The present extension is the uniform semialgebraic observation bound with arbitrary encoding and a free clock, the nonuniform-fee realization, and the fixed closed-threshold residual and suffix bounds. These are repo-derived statements, with no assertion of exhaustive later-literature search or independent novelty.

The original [proof](../q61-unrestricted-toll-obstruction-20261205/proof.txt), [closed-threshold proof](../q61-unrestricted-toll-obstruction-20261205/closed-threshold-transfer.txt), [approved independent audit](../q61-unrestricted-toll-obstruction-20261205/independent-audit.json), [primary-source and predecessor checks](../q61-unrestricted-toll-obstruction-20261205/source-check.json), [original replay](../q61-unrestricted-toll-obstruction-20261205/replay.py), [threshold replay](../q61-unrestricted-toll-obstruction-20261205/threshold-replay.py) and [original verification](../q61-unrestricted-toll-obstruction-20261205/verification.json) are preserved byte for byte. The original replay checks $585$ Alice words against $43{,}275$ independently enumerated Bob walks through length three, $409$ grid states and $818$ probe readouts; the threshold replay checks exactly $1{,}540$ separations for $1\le k\le20$. These are finite exact-arithmetic corroborations of the proofs above. The approved audit was supplied after the author attempt, whose proof file records that it had no independent reviewer at that time. This publication used no additional agents and no Lean/kernel run. The source check pins the original comparison at main revision `2db7e6adc298dd5d0575c9b64b2df3756672ae3f` and Theory revision `83359950ec20b4fba56397e56bafc283906e3a7b`; v1 was reread with the recorded response hash unchanged.

The scoring lower bound retains uniform semialgebraic residuals; the finite-control threshold lower bound permits arbitrary time dependence. Neither addresses unrestricted nonsemialgebraic real readouts, growing formula complexity, optimally chosen lifts, or value-only reductions. No Q6.2 assertion follows. [Public Requests registration](https://github.com/the-omega-institute/trureturing-requests/issues/1255#issuecomment-7424175667).

## 追加锚（本行以下为增补区）

## 67. Zero-temperature pressure of the same nonuniform game

Use exactly the primitive graphs, eight original Alice letters $\mathcal A=\{I,X^+,X^-,Y^+,Y^-,p_0,p_1,p_2\}$ and free-endpoint score $W$ of Definition 66.1 and [Theory #429](https://github.com/the-omega-institute/trureturing-source-theories/pull/429), accepted at `868675873e75cc7e4c9c247ac78460d8823ec364`. Proposition 66.2 supplies the uniform spread $17$, $W(w)\le0$, and $V_n=0$ at every horizon. Let $T$ be the shift on $\mathcal A^{\mathbb Z}$, $W_n(x)=W(x_0\cdots x_{n-1})$, and $\mathcal M_T$ its invariant probability measures. All logarithms are natural.

**引理 67.1 (Literal splicing and invariant asymptotic score).** For all actual finite words $u,v$, including the empty word,

$$
W(u)+W(v)\le W(uv)\le W(u)+W(v)+17. \tag{67.1}
$$

The continuous affine functional $g:\mathcal M_T\to\mathbb R$ is well defined by

$$
g(\mu)=\lim_{n\to\infty}\frac1n\int W_n\,d\mu,\qquad
\frac1\ell\int W_\ell\,d\mu\le g(\mu)\le\frac1\ell\left(\int W_\ell\,d\mu+17\right),\qquad \max g=0. \tag{67.2}
$$

*Proof.* Every Bob walk on $uv$ splits into walks costing at least $W(u)$ and $W(v)$, proving the lower inequality. For the upper, choose a minimizing walk on $v$ starting at $i$, and a conditional minimizing walk on $u$ ending at $i$. Its prefix cost $A_i(u)$ is at most $W(u)+17$ by the actual spread bound; concatenate these two walks. After integration, stationarity gives the same superadditive and bounded-defect inequalities for $a_n=\int W_n\,d\mu$. Fekete's lemma and iteration in blocks of length $\ell$ give (67.2). Thus the continuous affine functions $\mu\mapsto\int W_\ell\,d\mu/\ell$ converge uniformly to $g$, proving continuity and affinity. We have $g\le0$, with equality for the all-idle Dirac measure. $\square$

**定理 67.2 (Exact maximizing support and bounded ground-state scores).** Let $X\subset\{I,X^+,X^-,Y^+,Y^-\}^{\mathbb Z}$ forbid precisely those finite move words $v$ for which an actual Bob walk from vertex $0$ back to vertex $0$ has negative payoff. These words are determined by the fixed-endpoint min-plus recurrence over $\mathbb Q(\sqrt2)$. Then

$$
\{\mu\in\mathcal M_T:g(\mu)=0\}=\{\mu\in\mathcal M_T:\mu(X)=1\},\qquad
-31\le W_n(x)\le0\quad(x\in X,\ n\ge1). \tag{67.3}
$$

Here support is contained in $X$; equality of the support with $X$ is not required.

*Proof.* Every move leaves $A_0$ nonincreasing and every probe decreases it by at least $15$, by Proposition 66.2. Hence $W_n\le-15N_{\rm probe}$ and a measure assigning probe letters probability $q>0$ has $g\le-15q<0$. For a probe-free measure, let a forbidden word $v$ of length $\ell$ have cylinder probability $p>0$ and a $0$-to-$0$ excursion of cost $-d<0$. Partition $N\ell$ letters into aligned $\ell$-blocks. Use that excursion on every block equal to $v$, and stay at vertex $0$ at zero cost on every other block. This is a legal Bob walk, so stationarity gives $\int W_{N\ell}\,d\mu\le-dNp$ and $g\le-dp/\ell<0$. No independence or ergodicity is needed. The countable union of probe and forbidden-word cylinders is the complement of $X$, proving that $g=0$ forces $\mu(X)=1$.

Conversely, take any block in a two-sided $x\in X$ and a free minimizing Bob path on it. Prepend the actual preceding move to enter its chosen initial vertex from $0$, at cost less than $16$. Append the actual following move to return from its final vertex to $0$, at cost at most $15$: move column $0$ has entries $0,12,14$. If the block score were below $-31$, the enlarged contiguous word would admit a negative $0$-to-$0$ path, contrary to $x\in X$. This proves the uniform bound and hence $g=0$ for every invariant measure carried by $X$. $\square$

**定理 67.3 (Actual partition pressure and its zero-temperature limit).** Counting each original Alice word exactly once, put, for $\beta\ge0$,

$$
Z_n(\beta)=\sum_{w\in\mathcal A^n}e^{\beta W(w)},\qquad
P(\beta)=\lim_{n\to\infty}\frac{\log Z_n(\beta)}n.
$$

The limit exists and satisfies

$$
P(\beta)=\max_{\mu\in\mathcal M_T}\bigl(h_\mu(T)+\beta g(\mu)\bigr),\qquad
\lim_{\beta\to\infty}P(\beta)=h_{\rm top}(X). \tag{67.4}
$$

*Proof.* The lower splice inequality gives $Z_{n+m}\ge Z_nZ_m$, and $Z_n\le8^n$ because $W\le0$. Fekete's lemma proves existence. For completeness, the passage to ordinary additive pressure uses $f_\ell=W_\ell/\ell$ and $S_nf_\ell=\sum_{i=0}^{n-1}f_\ell\circ T^i$. Every edge payoff is at least $-32$, so $-32m\le W_m\le0$. Split an $n$-letter word, $n\ge\ell$, into complete $\ell$-blocks at each of the $\ell$ starting offsets, with the two endpoint pieces left over. Their combined length is at most $2(\ell-1)$. Average (67.1) over these decompositions. Each complete sliding $\ell$-block appears once; the final $\ell-1$ terms of $S_nf_\ell$ contribute between $-32(\ell-1)$ and $0$. There are $n-\ell+1$ complete blocks in total over all offsets, and at most one more splice than blocks per offset. Consequently, uniformly in the cylinder completion,

$$
S_nf_\ell-64(\ell-1)\le W_n\le
S_nf_\ell+32(\ell-1)+17\frac{n+1}{\ell}. \tag{67.5}
$$

Changing the completion of an $n$-cylinder affects only its last $\ell-1$ sliding terms, by a bound independent of $n$. Thus the standard additive pressure $p(\beta f_\ell)$ satisfies $p(\beta f_\ell)\le P(\beta)\le p(\beta f_\ell)+17\beta/\ell$. The finite-alphabet additive variational principle, together with (67.2), now gives the first identity in (67.4) on letting $\ell\to\infty$. Entropy is upper semicontinuous on a finite-alphabet shift, so the maximum is attained.

Write $h_X=h_{\rm top}(X)$. The subshift variational principle and Theorem 67.2 give $P(\beta)\ge h_X$. For an optimizer $\mu_\beta$, the entropy bound $h_{\mu_\beta}\le\log8$ gives $h_X-\log8\le\beta g(\mu_\beta)\le0$. Every weak accumulation point as $\beta\to\infty$ therefore has $g=0$ and is carried by $X$. Since $P(\beta)\le h_{\mu_\beta}$, upper semicontinuity along a subsequence realizing the upper limit gives $\limsup P(\beta)\le h_X$. This proves the second identity. $\square$

**命题 67.4 (Explicit entropy gap and the full same-time grid in $X$).** One has

$$
\log3\le h_{\rm top}(X)\le\frac{\log(5^{39}-1)}{39}<\log5. \tag{67.6}
$$

Every balanced word $w_{k,a,b}$ of Proposition 66.2, for every $0\le a,b\le k$, occurs in the language of $X$, retaining its actual length $2k$, score $(0,\{a\theta\},\{b\theta\})$ and $W=0$.

*Proof.* All entries of $I,X^+,Y^+$ are nonnegative, so their full three-letter shift lies in $X$. For the upper bound, the actual word $(X^-)^{39}$ admits the path $0\to1$, then $37$ loops at $1$, then $1\to0$. Its $39$-edge cost is

$$
22+38(\theta-1)=-54+38\sqrt2<0,
\qquad (38\sqrt2)^2=2888<2916=54^2.
$$

Thus $(X^-)^{39}$ is forbidden. Each aligned $39$-letter block has at most $5^{39}-1$ choices, giving $|\mathcal L_n(X)|\le(5^{39}-1)^{\lfloor n/39\rfloor}5^{n\bmod39}$ and (67.6).

Extend $w_{k,a,b}$ on both sides by $I$. Both cumulative signed coordinate-shift trajectories stay in $[0,1)$, including the constant portions outside the word. Their increments on every contiguous interval lie in $(-1,1)$. In any actual Bob $0$-to-$0$ walk with $r\ge1$ switches, each switch costs more than $9$, since its toll is at least $10$ and its column shift exceeds $-1$. Each maximal diagonal run costs more than $-1$ by the interval bound (and costs zero in state $0$). There are at most $r+1$ such runs, so the total cost exceeds $9r-(r+1)=8r-1>0$. A walk with no switch stays at $0$ and costs zero. Every finite interval of this extension therefore has fixed-$0$-to-$0$ minimum zero. The extension belongs to $X$, proving the entire same-time grid inclusion in the original game. $\square$

The [supplied pressure proof](../q61-unrestricted-toll-obstruction-20261205/zero-temperature-pressure.txt) and [approved independent audit](../q61-unrestricted-toll-obstruction-20261205/pressure-independent-audit.json) are preserved as received. The audit's recorded pressure-text hash precedes the reviewed deletion of the orphan word “Its”; that deletion changes no mathematics. This repo-derived continuation uses the same physical game as §66 and standard finite-alphabet additive pressure and entropy variational principles. It does not settle either universal Q6.1 assertion. The mathematical audit and this author/ingest publication are distinct; this publication used no additional agents or Lean/kernel run. [Public Requests registration](https://github.com/the-omega-institute/trureturing-requests/issues/1255#issuecomment-7424426821).

## 追加锚（本行以下为增补区）

## 68. Exact ground-state frequencies and an exposed aperiodic face

This continuation uses exactly the original eight-letter game of [#429](https://github.com/the-omega-institute/trureturing-source-theories/pull/429) and the maximizing subshift $X$ of [#430](https://github.com/the-omega-institute/trureturing-source-theories/pull/430), at baseline `4953e1905756c45929eab84cc9ea258e64430093`. Thus $\theta=\sqrt2-1$, the five move matrices are $M_a(i,j)=C(i,j)+d_j(a)$, and

$$
C=\begin{pmatrix}0&10&11\\12&0&13\\14&15&0\end{pmatrix},\qquad
d_1(X^+)=d_2(Y^+)=\theta,\quad d_1(X^-)=d_2(Y^-)=\theta-1,
$$

with all other move shifts zero. The three probes and both free Bob endpoints remain those of §66. By Theorem 67.2, $X$ consists of the two-sided five-move words with no negative actual $0$-to-$0$ Bob excursion. Write $T$ for the left shift, $\mathcal M_T(X)$ for its invariant probabilities, and $S_i(v)=\sum_jd_i(v_j)$ for a finite block. These results refine the same game's maximizing support and zero-temperature pressure, without changing any earlier manuscript bytes or claims.

**定理 68.1 (Exact frequency polytope and exact periodic realization).** The one-letter frequency vectors of $\mathcal M_T(X)$ are precisely

$$
\mathcal P=\left\{(i,x_+,x_-,y_+,y_-)\in[0,1]^5:
i+x_++x_-+y_++y_-=1,\quad
x_-\le\theta(x_++x_-),\quad y_-\le\theta(y_++y_-)\right\}. \tag{68.1}
$$

Every rational vector in $\mathcal P$ with denominator $n\ge1$ is realized by a point of $X$ fixed by $T^n$; its least period may divide $n$. In particular, the maximum $X^-$ frequency among these points is $\lfloor n\theta\rfloor/n$, and the same formula holds for $Y^-$.

*Proof.* On any nonempty block $v$ in $X$, enter state $1$ on its first letter, stay there through the block, and return to $0$ on the next actual letter. Its exact cost is $22+S_1(v)$. The state-$2$ excursion costs $25+S_2(v)$. Hence

$$
S_1(v)\ge-22,\qquad S_2(v)\ge-25. \tag{68.2}
$$

Integrating length-$\ell$ blocks and dividing by $\ell\to\infty$ gives $\int d_1\,d\mu,\int d_2\,d\mu\ge0$, which are (68.1).

For feasible integer counts summing to $n$, put $A_x=x_+n+x_-n$, $B_x=x_-n$ and similarly $A_y,B_y$. When $A_x>0$, use the periodic lower mechanical sign sequence of slope $r_x=B_x/A_x\le\theta$: its $j$th sign is minus exactly when $\lfloor(j+1)r_x\rfloor-\lfloor jr_x\rfloor=1$. Every $L$ consecutive signs contain strictly fewer than $Lr_x+1$ minuses, so their physical shift sum exceeds $-1$. Do the same for $Y$, omitting an empty coordinate, and concatenate the $A_x$ signs, $A_y$ signs and idle letters into one $n$-letter period. Every interval of its two-sided repetition selects consecutive signs in each coordinate subsequence, including across period boundaries. Thus both coordinate sums on every interval exceed $-1$.

For any actual $0$-to-$0$ Bob walk in this repetition, each of its $r$ switches costs more than $9$, including the destination shift. Its at most $r+1$ diagonal runs each cost more than $-1$ (state-$0$ runs cost zero). If $r>0$, the total exceeds $9r-(r+1)>0$; if $r=0$, it is zero. The repetition therefore lies in $X$ and realizes the counts. For a $T^n$-fixed point, (68.1) bounds its $X^-$ count by $\lfloor n\theta\rfloor$; the all-$X$ construction attains it.

Finally, $\mathcal P$ is the convex hull of the idle vertex, the $X^+$ and $Y^+$ vertices, and the two pure-coordinate vertices with plus/minus masses $(1-\theta,\theta)$. This follows by conditioning on the total idle, $X$ and $Y$ masses. Approximate either irrational vertex from below by the constructed slopes $\lfloor n\theta\rfloor/n$. Compactness gives invariant weak limits on the closed $X$ with exactly those frequencies. Convex mixtures realize every point of $\mathcal P$. $\square$

**命题 68.2 (Quadratic Pell error under a period cap).** For every integer $N\ge1$,

$$
\frac1{2\sqrt2\,N^2}
<\theta-\max_{1\le n\le N}\frac{\lfloor n\theta\rfloor}{n}
<\frac{81}{N^2}. \tag{68.3}
$$

*Proof.* For $m=\lfloor n\theta\rfloor$, rationalizing gives

$$
\theta-\frac mn=
\frac{2n^2-(m+n)^2}{n^2(\sqrt2+(m+n)/n)}
>\frac1{2\sqrt2\,n^2},
$$

since the numerator is a positive integer. The continued fraction $\theta=[0;2,2,\ldots]$ has alternating convergents; those $p/q$ from below satisfy $2q^2-(p+q)^2=1$ and $0<\theta-p/q<1/q^2$. Consecutive convergent denominators grow by a factor less than $3$, so consecutive denominators from below grow by a factor less than $9$. The largest such $q\le N$ has $q>N/9$, and $p=\lfloor q\theta\rfloor$. Theorem 68.1 realizes that frequency periodically. This is a quadratic estimate for the best period at most $N$, not an estimate at every individual horizon. $\square$

**定理 68.3 (Nonsoficity, bounded coboundaries and the exposed aperiodic face).** The actual maximizing subshift $X$ is nonsofic. On the equality face $\int d_i\,d\mu=0$, the increment $d_i$ is a bounded Borel coboundary almost everywhere for each such $\mu$. Every block in its support satisfies $|S_1|\le22$ for $i=1$, respectively $|S_2|\le25$ for $i=2$. Moreover,

$$
X_*:=\{x\in X:x_j\in\{X^+,X^-\}\ (j\in\mathbb Z),\quad
|S_1(v)|\le22\text{ for every block }v\text{ of }x\}
$$

is nonempty, closed, invariant and has no periodic point. Its invariant laws are exactly the exposed face of $\mathcal M_T(X)$ maximizing $\mu[X^-]$.

*Proof.* In a finite labeled graph presentation, give an edge weight $1$ for label $X^-$ and $0$ otherwise. The maximum directed cycle mean $c$ is rational and its repeating cycle gives an allowed periodic point. Removing cycles from any lifted length-$n$ path leaves a path of bounded length, so its weight is at most $cn+O(1)$. Integrating shows that the maximum invariant $X^-$ frequency would be $c$. Theorem 68.1 makes this maximum the irrational $\theta$, excluding a finite presentation.

Set $K_1=22$, $K_2=25$ and

$$
h_i(x)=\inf_{\ell\ge0}\sum_{j=0}^{\ell-1}d_i(x_j)\in[-K_i,0].
$$

By (68.2), these are bounded Borel functions, with $h_i=\min(0,d_i+h_i\circ T)$. Thus the slack $d_i+h_i\circ T-h_i$ is nonnegative. Under an invariant law with $\int d_i=0$, its integral vanishes; hence $d_i=h_i-h_i\circ T$ almost everywhere. Intersecting over all integer shifts and telescoping bounds every block sum by $K_i$ in absolute value. These finite-block constraints are closed, so they hold on the measure's support. Conversely, uniform two-sided block bounds imply zero mean after integration and division by block length.

The pure-$X$ irrational vertex of Theorem 68.1 supplies a measure supported on $X_*$, proving nonemptiness. Its definition makes it closed and invariant. For each length-$n$ block in $X_*$, the $X^-$ count differs from $n\theta$ by at most $22$, so every point has frequency $\theta$ and cannot be periodic. The $d_1$-equality face can also contain idle and $Y$ letters. In contrast, equality in $\mu[X^-]\le\theta\mu[X^+,X^-]\le\theta$ forces pure-$X$ support and $\int d_1=0$, hence support in $X_*$. Conversely every invariant law on $X_*$ has $X^-$ frequency $\theta$. The coboundary identity is asserted almost everywhere for each equality law, not as continuity or a pointwise identity at every exceptional support point. $\square$

## 69. Exact language decision and a fixed physical bridge

**定理 69.1 (The exact $uI$ test and a 320-letter bridge).** A finite five-move word $u$ occurs in $X$ if and only if no contiguous factor of $uI$ admits a negative actual $0$-to-$0$ Bob walk. Put $b=(X^+Y^+)^{160}$. Every two-sided concatenation of words passing this test, separated by copies of $b$, belongs to $X$. Each bridge may be followed by any number of idle letters.

*Proof.* Necessity holds inside an occurrence of $u$ in $X$: replace the appended $I$, when used, by the actual next letter. The last transition arrives at $0$, whose column shift is zero, so its cost is unchanged.

For a tested word $u$, any Bob path on a nonempty factor of $u$ with arbitrary endpoints costs at least $-30$. Change its first originating vertex to $0$, increasing the cost by at most $15$, and append the next letter of $uI$ with an edge into $0$ costing at most $15$. This produces a tested $0$-to-$0$ path of nonnegative cost and proves the bound.

The toll matrix $C$ satisfies the directed triangle inequality: a nontrivial edge costs at most $15$, whereas two nontrivial edges cost at least $20$; cases with a loop or equal endpoints are immediate. All bridge and idle shifts are nonnegative. A path through a full $b$ that stays in states $1,2$ pays at least $60$. If it has at least six switches, tolls suffice. Otherwise, with $r\le5$ switches, the at most $r+1$ diagonal runs have total length $320-r$; alternation gives diagonal shift sum at least

$$
\frac{319-2r}{2}\theta>60,
$$

using $\theta>2/5$. Optional idle padding adds no negative cost.

Split any actual $0$-to-$0$ walk at its visits to $0$. A first-return excursion meeting $k\ge2$ tested words crosses $k-1$ full bridges without visiting $0$, so its cost is at least $60(k-1)-30k\ge0$. One meeting no tested word is nonnegative. If it meets exactly one tested word, compress its initial bridge portion to an edge from $0$ on the first used letter of that word, preserving the destination. The triangle inequality and nonnegative deleted shifts show that cost does not increase. Similarly, if it exits the word, compress its terminal bridge portion to the return edge into $0$ on the appended $I$. Endpoints already within the word need no change. The resulting path is a factor of $uI$, so is nonnegative; therefore the original excursion is too. This proves the concatenation statement. Repeating $ub$ periodically proves sufficiency of the test. $\square$

**命题 69.2 (Linear ordered-arithmetic decision).** Membership of a length-$n$ word in $\mathcal L(X)$ is decidable in $O(n)$ ordered arithmetic operations in $\mathbb Q(\sqrt2)$, or $O(n\log^2(n+2))$ bit operations with schoolbook integer arithmetic.

*Proof.* Initialize the row $(0,+\infty,+\infty)$ and read $uI$. At every letter perform the actual three-state min-plus update. Reject if the new coordinate $0$ is negative; otherwise reset that coordinate to $0$, retaining the other two updated coordinates. Inductively the row minimizes path costs from a start at $0$ at any earlier boundary; resetting admits the next start. Thus rejection tests exactly every negative $0$-to-$0$ factor, and Theorem 69.1 applies. There are constantly many operations per letter. Every finite score has the form $a+b\sqrt2$ with integers $|a|,|b|=O(n)$; signs are decided by integer signs and squares with $O(\log(n+2))$ bits. $\square$

**推论 69.3 (Periodic gluing and density of periodic orbit laws).** Any finite ordered list of legal words can be repeated periodically with an independently prescribed gap of any length at least $320$ after each word, including the last. Fill a gap by $b$ and idles. Periodic orbit probabilities are weakly dense in $\mathcal M_T(X)$.

*Proof.* Theorem 69.1 gives the stated literal gluing. For $\mu\in\mathcal M_T(X)$ and cylinders of lengths at most $r$, approximate its distribution on legal length-$n$ blocks by rational weights. Concatenate a finite list in those proportions, with $b$ after each block, and take its periodic orbit law. The expected interior cylinder counts under the original block distribution agree with $\mu$ by stationarity. The fraction of positions in bridges or within $r-1$ of block ends is at most $(320+r-1)/(n+320)$ for $n\ge r$. Rational approximation and then $n\to\infty$ prove the density. $\square$

## 70. Effective entropy brackets and the first excluded word

**命题 70.1 (Finite language brackets).** Let $B_n=|\mathcal L_n(X)|$. For every $n\ge1$,

$$
\frac{\log B_n}{n+320}\le h_{\rm top}(X)\le\frac{\log B_n}{n}, \tag{70.1}
$$

and the bracket width is at most $320\log5/(n+320)$. The exact language decision of Proposition 69.2 makes these finite bounds computable.

*Proof.* Interleaving $b$ injects arbitrary $m$-tuples of legal length-$n$ words into legal words of length $m(n+320)$. Taking the entropy limit gives the lower bound; subadditivity of $\log B_n$ gives the upper bound. Their difference is $320\log B_n/[n(n+320)]$, and $B_n\le5^n$. By Theorem 67.3 these bracket $\lim_{\beta\to\infty}P(\beta)=P_X(0)=h_{\rm top}(X)$, the original game's zero-temperature limit; they do not estimate its finite-temperature pressure. $\square$

**定理 70.2 (First excluded word and improved Shannon bound).** For $1\le n<38$, $B_n=5^n$, while $B_{38}=5^{38}-1$, with $(X^-)^{38}$ the unique excluded word of length $38$. Using natural logarithms, put

$$
H(\theta)=-\theta\log\theta-(1-\theta)\log(1-\theta),\qquad
Z=1+2e^{H(\theta)},\qquad p=\frac{e^{H(\theta)}\theta}{Z}.
$$

Then the same zero-temperature pressure satisfies the strict refinement

$$
\log3\le h_{\rm top}(X)
\le\log Z+\frac1{38}\log(1-p^{38})
<\log Z<\log5. \tag{70.2}
$$

*Proof.* A first-return excursion of length at most $39$ has at most $38$ nonzero-state arrivals, each with shift at least $\theta-1$. Three or more switches cost at least $30$ in tolls and cannot be negative. With two switches via state $2$, the toll is $25$, also sufficient. Via state $1$, the toll is $22$: at most $37$ negative arrivals give positive cost because $22+37(\theta-1)=37\sqrt2-52>0$, whereas $38$ negative arrivals give $22+38(\theta-1)=38\sqrt2-54<0$. With $38$ arrivals, even one nonnegative shift restores positivity. Thus the only negative first-return path of length at most $39$ uses $38$ consecutive $X^-$ arrivals followed by its return to $0$. The exact $uI$ test proves the asserted first excluded word; its return can use any actual next move. The supplied exact replay corroborates $B_{37}=5^{37}$ and $B_{38}=5^{38}-1$.

Define a positive reference letter law by

$$
\pi(I)=Z^{-1},\quad
\pi(X^+)=\pi(Y^+)=\frac{e^{H(\theta)}(1-\theta)}Z,\quad
\pi(X^-)=\pi(Y^-)=p.
$$

For $c=\log((1-\theta)/\theta)>0$, direct substitution gives $-\log\pi(a)=\log Z-c(d_1(a)+d_2(a))$. Hence for the length-$38$ block law $\nu$ of any $\mu\in\mathcal M_T(X)$, its cross entropy relative to $\pi^{38}$ is at most $38\log Z$ by (68.1). Since $\nu$ avoids $(X^-)^{38}$, conditioning the reference law on its complement gives

$$
D(\nu\Vert\pi^{38})
=D\bigl(\nu\Vert\pi^{38}(\,\cdot\mid (X^-)^{38}\text{ absent})\bigr)-\log(1-p^{38})
\ge-\log(1-p^{38}).
$$

Subtracting relative entropy from cross entropy and using $h_\mu(T)\le H(\nu)/38$ proves the upper bound in (70.2) by the subshift variational principle. The strict inequalities follow from $p>0$ and $H(\theta)<\log2$. The lower bound is the full $\{I,X^+,Y^+\}$ shift of Proposition 67.4. $\square$

The [frequency proof](../q61-ground-rotation-polytope-20261205/proof.txt), [ground-language and gluing proof](../q61-ground-rotation-polytope-20261205/ground-language-gluing.txt), [exact replay results](../q61-ground-rotation-polytope-20261205/exact-replay.txt), and [approved independent Codex audit](../q61-ground-rotation-polytope-20261205/independent-audit.json) are preserved as supplied. The [Pro referee report](../q61-ground-rotation-polytope-20261205/oracle-audit.txt) accepts both proof cores with the endpoint, bridge-padding, pressure and face distinctions stated above; it did not independently check the underlying #429–430 artifacts or the later first-excluded-word addition. The latter has the direct proof in Theorem 70.2 and the supplied exact corroboration. Periodic realization here means membership in $X$ and asymptotic payoff $g=0$, not finite-block equality with the free-endpoint optimum $V_n=0$. These are repo-derived results for the explicit graph pair of §§66–67, using standard mechanical-word, continued-fraction, finite-graph cycle-mean and entropy arguments. The original question is [Meyerovitch–Young, arXiv:2603.21449v1, Q6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1). Nonsoficity here concerns this maximizing $X$, with no identification with the paired non-improvable shift of Q6.2 and no resolution of either universal Q6.1 assertion. This is an ordinary proof publication, with no Lean/kernel or main-repository changes and no additional agents. [Public Requests registration](https://github.com/the-omega-institute/trureturing-requests/issues/1255#issuecomment-7425422248).

## 追加锚（本行以下为增补区）

## 71. Exact finite-temperature renewal root and leading coefficient

Continue the complete physical game of Definition 66.1, [#429](https://github.com/the-omega-institute/trureturing-source-theories/pull/429), its zero-temperature pressure in [#430](https://github.com/the-omega-institute/trureturing-source-theories/pull/430), and the ground-language continuation [#431](https://github.com/the-omega-institute/trureturing-source-theories/pull/431). Alice still has all eight original loops; Bob still has all nine edges and both endpoints free. In particular, with $\theta=\sqrt2-1$,

$$
C=\begin{pmatrix}0&10&11\\12&0&13\\14&15&0\end{pmatrix},\qquad
M_e(i,j)=C(i,j)+d_j(e)
$$

for the five moves $\mathcal M=\{I,X^+,X^-,Y^+,Y^-\}$, whose shifts are respectively $(0,0,0),(0,\theta,0),(0,\theta-1,0),(0,0,\theta),(0,0,\theta-1)$. Probe $p_i$ has row $i$ constantly $-32$ and the other rows constantly $1$. Let $A_j(w)$ be the minimum literal Bob path cost conditional on ending at $j$, with $A(\varepsilon)=0$, and $W(w)=\min_jA_j(w)$. These are the original offline minima of Meyerovitch–Young, [arXiv:2603.21449v1, equation (6) and Q6.1](https://arxiv.org/html/2603.21449v1#S4.E6). All logarithms below are natural, and $\beta$ is any finite real number.

**定理 71.1 (Exact renewal identity, interior root and sharp asymptotics).** Define

$$
\begin{aligned}
Z_n(\beta)&=\sum_{w\in\mathcal A^n}e^{\beta W(w)},&
b_n(\beta)&=\sum_{u\in\mathcal M^n}e^{\beta W(u)},\\
a_m(\beta)&=\sum_{u\in\mathcal M^{m-1}}\sum_{i=0}^2e^{\beta(A_i(u)-32)}\quad(m\ge1),&
B_\beta(z)&=\sum_{n\ge0}b_n(\beta)z^n,\\
R_\beta(z)&=\sum_{m\ge1}a_m(\beta)z^m,& Z_0&=b_0=1.
\end{aligned}
$$

The move growth rate $\lambda_0(\beta)=\lim_n b_n(\beta)^{1/n}$ exists in $(0,\infty)$. Both $B_\beta$ and $R_\beta$ have radius $1/\lambda_0$. There is a unique positive solution $r=r(\beta)<1/\lambda_0$ of $R_\beta(r)=1$, and some $s>r$ below $1/\lambda_0$ such that

$$
\begin{aligned}
Z_n&=b_n+\sum_{m=1}^n a_mZ_{n-m},&
\sum_{n\ge0}Z_nz^n&=\frac{B_\beta(z)}{1-R_\beta(z)},\\
Z_n&=c(\beta)r^{-n}+O(s^{-n}),&
c(\beta)&=\frac{B_\beta(r)}{r\,\partial_zR_\beta(r)}>0.
\end{aligned} \tag{71.1}
$$

Thus the full pressure $P(\beta)=\lim_n n^{-1}\log Z_n=-\log r$ strictly exceeds the move-only pressure $P_0(\beta)=\log\lambda_0(\beta)$ at every finite $\beta$.

*Proof.* Proposition 66.2 gives spread at most $17$ and the strict reset $A(up_i)=(A_i(u)-32)\mathbf1$. Translation covariance of literal min-plus updates therefore gives, for every suffix $v$,

$$
W(up_iv)=A_i(u)-32+W(v). \tag{71.2}
$$

Splitting each original Alice word at its first probe proves the recurrence and its formal generating function. Bob's optimization has already been taken inside $A_i(u)$; no tie rule for Bob paths or exchange of optimizations is used.

The splice inequality of Lemma 67.1 implies
$|\log b_{n+m}-\log b_n-\log b_m|\le K=17|\beta|$.
Apply the subadditive and superadditive Fekete inequalities to $\log b_n+K$ and $\log b_n-K$. Iteration at a fixed block length gives

$$
e^{-K}\lambda_0^n\le b_n\le e^K\lambda_0^n. \tag{71.3}
$$

Bounded edge costs give finite positive exponential bounds for $b_n$, and $0\le A_i(u)-W(u)\le17$ bounds $a_{n+1}$ above and below by positive $\beta$-dependent multiples of $b_n$. The radii follow. The lower geometric bound also makes $R_\beta(z)\to\infty$ as real $z\uparrow1/\lambda_0$. Since every $a_m>0$, the function increases strictly from zero and crosses one at a unique interior $r$.

For $|z|<r$, $|R_\beta(z)|<1$. On $|z|=r$, equality $R_\beta(z)=1$ forces every term $a_mz^m$ to have positive real argument; the $m=1$ term forces $z=r$. Also $\partial_zR_\beta(r)>0$. Isolation of zeros and compactness therefore give $r<s<1/\lambda_0$ with no other zero of $1-R_\beta$ in the closed $s$-disk and no zero on its boundary. Subtracting $c(\beta)/(1-z/r)$ leaves an analytic function on a neighborhood of that disk. Cauchy's coefficient estimate proves (71.1). $\square$

**命题 71.2 (Exact normalization and exponential probe gap).** At $\beta=0$, $B_0(z)=(1-5z)^{-1}$, $R_0(z)=3z/(1-5z)$, $r(0)=1/8$, $c(0)=1$, and $Z_n(0)=8^n$. For $\beta\ge0$,

$$
3e^{-49\beta}\le e^{P(\beta)}-e^{P_0(\beta)}\le3e^{-15\beta}. \tag{71.4}
$$

In particular $P_0(\beta)$ and $P(\beta)$ have the same limit $h_{\rm top}(X)$ as $\beta\to+\infty$.

*Proof.* The zero-parameter formulas count five moves and three probes directly. For $\beta\ge0$ the lower splice inequality makes $b_{n+m}\ge b_nb_m$, hence $b_n\le\lambda_0^n$; combine this with (71.3) and the spread bound to get

$$
3e^{-49\beta}\lambda_0^n\le a_{n+1}\le3e^{-15\beta}\lambda_0^n.
$$

Sum at $r$ and use $R_\beta(r)=1$: the bounding geometric sums are the constants above times $r/(1-r\lambda_0)$. Rearrangement gives (71.4). Theorem 67.3 gives $P\to h_{\rm top}(X)\ge\log3$; (71.4) then gives $P_0\to h_{\rm top}(X)$. These bounds do not identify a sharp exponential decay rate for the probe contribution. $\square$

## 72. Analytic pressure, literal block law and strict convexity

**定理 72.1 (Analytic pressure and actual first-probe renewal law).** The functions $r$ and $P$ are real analytic on $\mathbb R$. For a literal block $b=up_i$, $u\in\mathcal M^{|u|}$, put $L(b)=|u|+1$, $S(b)=A_i(u)-32$ and

$$
q_\beta(b)=e^{\beta S(b)}r(\beta)^{L(b)}.
$$

This is a probability law with an exponential length tail. Under the original finite-volume law $\pi_{n,\beta}(w)=e^{\beta W(w)}/Z_n(\beta)$, any fixed list of successive first-probe blocks converges in distribution to independent blocks with law $q_\beta$. For each fixed number of blocks, the probability that fewer have appeared by time $n$ tends to zero. Furthermore,

$$
P'(\beta)=\frac{\mathbb E_q S}{\mathbb E_q L},\qquad
P''(\beta)=\frac{\mathbb E_q[(S-P'(\beta)L)^2]}{\mathbb E_q L}>0. \tag{72.1}
$$

*Proof.* Fix real $\beta_0$ and $r(\beta_0)<\rho<1/\lambda_0(\beta_0)$. Every length-$n$ path score has absolute value at most $32n$. For complex $\beta$ near $\beta_0$, comparison to the positive series at $\beta_0$, with factor $e^{32n|\beta-\beta_0|}$, gives locally uniform convergence on $|z|\le\rho$. Thus $B_\beta,R_\beta$ are jointly holomorphic there. The analytic implicit function theorem at $R_{\beta_0}(r)=1$, whose $z$ derivative is positive, gives an analytic root branch. For nearby real $\beta$ it stays positive and agrees with the unique positive root, proving real analyticity everywhere.

Normalization of $q$ is exactly $R_\beta(r)=1$. The coefficient bounds and $r\lambda_0<1$ give its exponential tail. If specified blocks $b_1,\ldots,b_k$ have total length $L\le n$, repeated use of (71.2) makes their finite-volume probability

$$
e^{\beta\sum_{j=1}^kS(b_j)}\frac{Z_{n-L}}{Z_n}
\longrightarrow\prod_{j=1}^kq_\beta(b_j). \tag{72.2}
$$

The events for distinct $k$-block lists are disjoint. Sum their pointwise limits over any finite collection and then let that collection exhaust all lists, whose limiting product law has total mass one. This proves both absence of escaping mass and the assertion about fewer than $k$ blocks.

Differentiate $\sum_b e^{\beta S(b)-P(\beta)L(b)}=1$, justified by the same local convergence and $|S|\le32L$. Its first derivative gives $\mathbb E_q(S-P'L)=0$, and its second gives $\mathbb E_q[(S-P'L)^2-P''L]=0$. This proves (72.1). The positive-mass blocks $p_0$ and $Ip_0$ have $(S,L)=(-32,1)$ and $(-32,2)$. They cannot both satisfy $S-P'L=0$, so the variance is strictly positive, including at $\beta=0$. The block limit here starts at the left boundary of the free-endpoint finite-volume ensemble; no stationary two-sided renewal theorem is asserted. $\square$

## 73. Score-based local temperature discrimination

**定理 73.1 (Local normal limit and optimal testing risk).** Fix finite real $\beta$, let $J=P''(\beta)>0$, and fix $u\in\mathbb R$. Under $\pi_{n,\beta}$,

$$
\frac{W-nP'(\beta)}{\sqrt n}\ \Longrightarrow\ N(0,J),\qquad
\frac1n\operatorname{Var}_{\pi_{n,\beta}}(W)\longrightarrow J. \tag{73.1}
$$

For equal-prior testing of $\beta$ against $\beta+u/\sqrt n$, the optimal risk tends to $\Phi(-|u|\sqrt J/2)$, where $\Phi$ is the standard normal distribution function. A single likelihood threshold on the actual physical score $W$ is optimal for every $n$; for $u\ne0$ its limiting errors under both hypotheses equal this risk. When $u=0$, fair randomization at the likelihood tie gives both errors $1/2$.

*Proof.* Choose $s$ as in Theorem 71.1. Joint holomorphy holds on a neighborhood of its closed disk. Uniform continuity on $|z|=s$ and Rouché's theorem preserve the number of zeros of $1-R_b$ for complex parameter $b$ near $\beta$. The only zero is the simple analytic branch $r(b)$. Subtract its pole and use Cauchy's estimate uniformly on the circle to obtain

$$
Z_n(b)=c(b)e^{nP(b)}+O(s^{-n}),\qquad
c(b)=\frac{B_b(r(b))}{r(b)\partial_zR_b(r(b))}. \tag{73.2}
$$

Use the logarithm branch through positive $r(\beta)$ to define $P(b)$. Shrinking the parameter neighborhood bounds $c$ away from zero and $|r(b)|$ strictly below $s$, so the relative error is uniformly exponential. Analytic Cauchy estimates also control its derivatives.

The moment generating function of $W$ is $Z_n(\beta+t)/Z_n(\beta)$. With $t=z/\sqrt n$, subtracting $z\sqrt nP'(\beta)$ from its logarithm leaves $z^2J/2+o(1)$ for every fixed real $z$. The term $\log c(\beta+t)-\log c(\beta)$ is $o(1)$. Convergence of moment generating functions gives the normal limit, and two derivatives of (73.2) give the variance assertion. The same expansion holds uniformly at $\beta_n=\beta+u/\sqrt n$, centered at $nP'(\beta_n)$, with limiting variance $J$.

The exact log likelihood of $\beta_n$ relative to $\beta$ is

$$
\ell_n=\frac{u}{\sqrt n}W-\log Z_n(\beta_n)+\log Z_n(\beta).
$$

Taylor expansion and (73.1) give limits $N(-u^2J/2,u^2J)$ under $\beta$ and $N(u^2J/2,u^2J)$ under $\beta_n$; the latter uses $\sqrt n(P'(\beta_n)-P'(\beta))\to uJ$. For $u\ne0$ these laws are continuous at zero. The exact likelihood-ratio rule, choosing the second hypothesis when $\ell_n\ge0$, therefore has both limiting errors $\Phi(-|u|\sqrt J/2)$ and is Bayes optimal at every $n$. For $u=0$ the laws coincide and the risk is exactly $1/2$. Likelihood ratios depend only on $W$, so this physical score is a sufficient statistic; the information per letter is exactly (72.1)'s $J$. $\square$

## 74. Quadratic exact state width and polynomial ground-state counting

**定理 74.1 (Exact weighted recurrence with quadratic width).** Normalize $x=A-W\mathbf1$. At depth $n$, at most $O((n+1)^2)$ distinct such states are reachable. The width is also $\Omega(n^2)$ along even $n$, for both the full alphabet and the move-only recurrence. Exact aggregation computes $Z_n$, $b_n$ and the first-probe coefficients through horizon $N$ with $O(N^3)$ score transitions and arithmetic operations on weights, holding $O(N^2)$ states at once. This is weighted arithmetic complexity, not an exact bit-operation bound for transcendental weights.

*Proof.* For letter $e$ let $h=F_e(x)$, $g_e(x)=\min_jh_j$, and $x'=h-g_e(x)\mathbf1$. Aggregate at $x'$ the weight at $x$ multiplied by $e^{\beta g_e(x)}$. Translation covariance proves that the mass after $n$ steps is exactly $\sum_we^{\beta W(w)}$. Restrict to moves to obtain $b_n$. From the move-only aggregated weights at depth $n$, multiply at $x$ by $\sum_i e^{\beta(x_i-32)}$ and sum to obtain $a_{n+1}$.

Every $x_j\in[0,17]$ has form $a+b\sqrt2$ with integer coefficients and $|b|\le n$: each $A_j$ and $W$ is a literal path score with square-root coefficient between zero and $n$, and normalization subtracts two such scores. For fixed $b$, at most $18$ integers $a$ put the value in this interval. At least one coordinate is zero. Taking the union over its three positions bounds the number of rows by $O((n+1)^2)$. Integer signs and squaring compare these scores exactly on $O(\log(n+2))$-bit operands. The same-time physical grid of Proposition 66.2 supplies $(k+1)^2$ distinct rows at time $2k$, already using only moves; this is the source of the lower bound. Summing the layer bounds gives the transition and storage estimates. Exact weight arithmetic here is an arithmetic model; arbitrary real $\beta$ and $e^{\beta g}$ have not been converted into exact finite bit strings. $\square$

**定理 74.2 (Polynomial integer counting of the actual ground language).** The number $B_n=|\mathcal L_n(X)|$ can be computed with $O((n+1)^2)$ live states at depth $n$. With ordered dictionaries and schoolbook integer arithmetic, computation through horizon $N$ uses

$$
O\bigl(N^4+N^3\log^2(N+2)\bigr)
$$

bit operations. Together with Proposition 70.1, this yields an explicit entropy enclosure of width at most $320\log5/(N+320)$ using polynomial effort for the integer counts. Evaluating the logarithms for numerical endpoints is a separate elementary approximation step.

*Proof.* Start $(0,+\infty,+\infty)$, read move letters, and discard a word as soon as coordinate $0$ is negative. At horizon $n$ apply one extra idle letter $I$ and the same test. By Theorem 69.1 this accepts exactly $\mathcal L_n(X)$. Before rejection, coordinate $0$ is exactly zero: its $00$ loop always gives a candidate of zero, so a nonnegative minimum must be zero. A fresh start at every boundary is therefore already available; explicitly resetting that coordinate, as in Proposition 69.2, changes nothing. Induction interprets rejection as detection of a negative $0$-to-$0$ factor of $uI$.

After the first letter both other coordinates are finite and in $[-17,17]$, by column comparison with coordinate $0$. They are raw fixed-start endpoint minima, each attained by a literal length-$n$ path, rather than differences of two nonzero path costs. The conservative coefficient bound $|b|\le n$ in $a+b\sqrt2$ suffices. For each $b$ at most $35$ integers $a$ lie in the required real interval. Hence two finite coordinates give $O((n+1)^2)$ live rows. Aggregate integer word counts at duplicate rows; all future tests depend only on the row, so this preserves the exact accepted count.

Counts are at most $5^n$ and have $O(n+1)$ bits. A layer has $O((n+1)^2)$ transitions. Each ordered-dictionary insertion uses $O(\log(n+2))$ comparisons of fixed-length tuples of $O(\log(n+2))$-bit integer coefficients, followed by an $O(n+1)$-bit count addition. The constantly many min-plus score comparisons use $O(\log^2(n+2))$ bit operations by integer squaring. Summing over layers proves the stated bound. Finally the independently proved 320-letter gluing estimate (70.1), not the finite-temperature pole argument, gives

$$
\frac{\log B_N}{N+320}\le h_{\rm top}(X)\le\frac{\log B_N}{N}.
$$

This counts the actual ground-state language, including its appended-$I$ boundary condition, rather than all words whose free-endpoint score happens to be nonnegative. $\square$

## 75. Sources, review and the original Q6.1 boundary

The [reviewed renewal proof](../q61-finite-temperature-renewal-20261205/proof.txt) and [local temperature-testing proof](../q61-finite-temperature-renewal-20261205/local-temperature-testing.txt) are preserved byte for byte as dispatched. The supplied [GPT Pro referee report](../q61-finite-temperature-renewal-20261205/oracle-audit.txt) approves the renewal core, requests the conservative signed coefficient bound, and leaves the physical-grid lower bound and 320-letter gluing to their separate proofs. The preserved proof uses $|b|\le n$. The [independent Codex audit](../q61-finite-temperature-renewal-20261205/independent-audit.json) pins that exact proof hash, approves the core and width/counting claims, and directly checks the gluing argument in its [mathematical review](../q61-finite-temperature-renewal-20261205/independent-review.txt). Its additional quantitative temperature proposal is not part of this dispatched publication.

The [raw finite replay](../q61-finite-temperature-renewal-20261205/exact-replay.txt) is separate evidence, with its [exact-integer replay program](../q61-finite-temperature-renewal-20261205/replay/replay.py) preserved unchanged. It compares every conditional endpoint row and free-endpoint minimum for all $4{,}681$ Alice words through length four against $1{,}038{,}603$ literal Bob walks, and checks the exact score-histogram renewal convolution through length eight. It also checks the appended-$I$ ground test, the distinction between the $38$-letter excluded word and the $39$-edge negative return, and finite same-time grids. The publication owner independently reran this program successfully. Finite replay is not a proof of the all-length pole, analyticity, entropy or asymptotic-width conclusions; those use the arguments above and their cited predecessors.

These are ordinary, repo-derived mathematical results using the actual game of §§66–70, positive renewal series, elementary complex analysis and finite-dimensional statistical likelihoods. No exhaustive later-literature search or independent novelty priority is asserted. This author/ingest publication used the two repository theory skills and the supplied audits; it launched no additional agents, performed no Lean/kernel verification, and changed no main-repository source. A separate stationary-renewal draft is preserved outside this publication for independent review; only the left-boundary block limit of Theorem 72.1 is claimed here.

The distinction from the universal question is substantive. The present explicit graph has $V_n=V=0$, and its finite-temperature pressure and finite-horizon algorithms do not compute the exact limiting value for arbitrary primitive inputs. [Theory #68, Theorem 22.1](MEYEROVITCH_YOUNG_ASSIGNMENT_THRESHOLD_AND_COUPLED_ROTATION.md) already proves an exact-output obstruction for representations with decidable zero comparison, even on its hard family promised to have value in $\mathbb Q(\sqrt2)$. Universal quadratic-field membership in the original [Meyerovitch–Young v1, Q6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1) remains open. No Q6.2 identification or conclusion is made. [Public Requests registration](https://github.com/the-omega-institute/trureturing-requests/issues/1255#issuecomment-7425545658).

## 追加锚（本行以下为增补区）

## 76. Unique stationary finite-temperature equilibrium

This continuation uses the unchanged eight-letter physical game of §§66–74 and [Theory #432](https://github.com/the-omega-institute/trureturing-source-theories/pull/432). Alice chooses an entire legal word before Bob minimizes its literal path cost, with both Bob endpoints free: $A(\varepsilon)=0$ and $W(w)=\min_j A_j(w)$. The model is the original offline payoff of [Meyerovitch–Young, arXiv:2603.21449v1, equation (6) and Q6.1](https://arxiv.org/html/2603.21449v1#S4.E6). Write $\mathcal M=\{I,X^+,X^-,Y^+,Y^-\}$, $\mathcal A=\mathcal M\cup\{p_0,p_1,p_2\}$, and $X$ for the maximizing five-move subshift of §67. All logarithms are natural. The definitions of $P,P_0,r$ and $q_\beta$ are those of §§71–72. No earlier statement or manuscript byte is revised.

**定理 76.1 (Stationary reset law and uniqueness).** For every finite real $\beta$, the variational pressure on the two-sided full $\mathcal A$ shift has a unique invariant equilibrium $\mu_\beta$. It is the stationary suspension of iid literal first-probe blocks $B=up_i$, with

$$
L(B)=|u|+1,\qquad S(B)=A_i(u)-32,\qquad
q_\beta(B)=\exp\bigl(\beta S(B)-P(\beta)L(B)\bigr).
$$

At a stationary origin the containing block has law $L(B)q_\beta(B)/m_\beta$, where $m_\beta=\mathbb E_q L<\infty$, and the offset is uniform in that block. The complete blocks on either side are independent with law $q_\beta$.

*Proof.* The uniform splice bound $0\le W(uv)-W(u)-W(v)\le17$ gives the continuous affine invariant score rate $g(\mu)=\lim_n n^{-1}\int W(x_0\cdots x_{n-1})\,d\mu$. The finite-block-potential proof of Theorem 67.3 works for every real $\beta$, with absolute approximation error $17|\beta|/\ell$, and gives

$$
P(\beta)=\max_{\mu\in\mathcal M_T(\mathcal A^{\mathbb Z})}
\bigl(h_\mu(T)+\beta g(\mu)\bigr).
$$

The same proof restricted to $\mathcal M$ gives $P_0(\beta)$ and bounds every zero-probe invariant law by $P_0(\beta)<P(\beta)$, the strict inequality being Theorem 71.1.

Let $\mu$ first be ergodic with positive probe probability. Induce on the event that the letter immediately before the origin is a probe. Its return words are exactly the unambiguously parsed first-probe blocks. If $p$ is their one-block marginal, Kac's formula gives $\mathbb E_p L=1/\mu(\text{probe})<\infty$. A probe literally resets every normalized Bob row to zero, and (71.2) makes the costs of complete blocks add exactly. The induced ergodic theorem therefore gives $g(\mu)=\mathbb E_p S/\mathbb E_p L$. To identify this return-time limit with the original score rate, average the $\ell$ aligned block decompositions, apply Birkhoff to their bounded block potentials, and then let $\ell\to\infty$; the uniform splice error is at most $17/\ell$. Thus the almost-additive pointwise rate exists and agrees with $g(\mu)$, including along complete-block times. There is no terminal remainder at those times.

There are $3\cdot5^{m-1}$ blocks of length $m$. A positive integer-valued variable of finite mean has finite entropy by comparison with a geometric law, so
$H(p)\le H(L)+\mathbb E_p(L-1)\log5+\log3<\infty$.
Let $h_{\rm ind}$ be the entropy rate of the stationary block process. Its marker coding is generating, and Abramov's formula gives $h_\mu(T)=h_{\rm ind}/\mathbb E_p L$. Since $|S(B)|\le32L(B)$, the cross entropy against the positive normalized law $q_\beta$ is integrable. Consequently

$$
h_\mu(T)+\beta g(\mu)
=P(\beta)-\frac{D(p\Vert q_\beta)+H(p)-h_{\rm ind}}{\mathbb E_p L}.
\tag{76.1}
$$

The deficit is nonnegative. Equality forces $p=q_\beta$ and $h_{\rm ind}=H(p)$. For a stationary process with finite one-block entropy, the latter says that the conditional entropy given the entire past equals the marginal entropy. Hence a block is independent of its past, and the whole process is iid.

Conversely, $q_\beta$ has exponential length tails by Theorem 72.1. The integer-roof tower over its two-sided iid process is an ergodic invariant probability, with the length bias and uniform offset stated above. Its induced entropy is $H(q_\beta)$, so (76.1) gives pressure $P(\beta)$. The inducing tower uniquely reconstructs an invariant law from its block process and mean roof. Finally, entropy and $g$ are affine under ergodic decomposition. Every component of any equilibrium must maximize: zero-probe components are strictly excluded, and all positive-probe components equal this same tower law. This proves uniqueness among all invariant laws. $\square$

## 77. Unique zero-temperature selection

**定理 77.1 (Intrinsic ergodicity and convergence of the stationary laws).** The subshift $X$ has a unique measure $\nu_X$ of maximal entropy, and $\mu_\beta\Rightarrow\nu_X$ weakly as $\beta\to+\infty$.

*Proof.* Theorem 69.1 and Corollary 69.3, published in [Theory #431](https://github.com/the-omega-institute/trureturing-source-theories/pull/431), give cyclic gluing with independently prescribed gaps of every length at least $320$, filled by $(X^+Y^+)^{160}$ and idles. Enlarging gaps by the finite cylinder-window margins gives periodic specification at each metric scale. A compact finite-alphabet two-sided subshift is expansive. Bowen's intrinsic ergodicity theorem for expansive systems with periodic specification therefore applies to the zero potential on $X$, proving uniqueness of $\nu_X$. No finite-type or sofic assumption is used.

Put $h=h_{\rm top}(X)$. Theorem 67.3 identifies $g\le0$ and identifies its zero-rate invariant laws precisely with those carried by $X$. Testing the equilibrium variational principle on $\nu_X$ gives, for $\beta>0$,

$$
h\le h_{\mu_\beta}(T)+\beta g(\mu_\beta),\qquad
h_{\mu_\beta}(T)\ge h,\qquad
0\ge g(\mu_\beta)\ge\frac{h-\log8}{\beta}.
$$

Every sequence $\beta\to\infty$ has a weakly convergent subsequence. Continuity of $g$ puts its limit on $X$, and upper semicontinuity of entropy on the full finite-alphabet shift gives limit entropy at least $h$, hence exactly $h$. Intrinsic ergodicity identifies the limit as $\nu_X$. All accumulation points agree, which proves convergence of the entire family. $\square$

## 78. An explicit full-pressure convergence bound

**定理 78.1 (A quantitative zero-temperature upper bound).** Put $h=h_{\rm top}(X)$ and $c=\log(5/3)$. For every integer $N\ge1$ and $\beta\ge0$,

$$
0\le P(\beta)-h\le
\frac{320\log5+\log\bigl(1+\exp(Nc-\beta/(3N+1))\bigr)}{N+1}
+\log(1+e^{-15\beta}). \tag{78.1}
$$

For $\beta\ge4c$ take $N=\lfloor\sqrt{\beta/(4c)}\rfloor$. Then

$$
0\le P(\beta)-h\le
\frac{320\log5+\log2}{N+1}+\log(1+e^{-15\beta})
=O(\beta^{-1/2}). \tag{78.2}
$$

*Proof.* Set $\delta_N=1/(3N+1)$. If a length-$N$ word $u$ fails the ground-language test of Theorem 69.1, a factor of $uI$ admits a negative literal return to $0$ with cost $z=a+b\sqrt2$, $a,b\in\mathbb Z$, $0\le b\le N$. The appended final return has zero column shift, so cannot add a square-root coefficient. If $|z|<1$, its algebraic conjugate satisfies

$$
|a-b\sqrt2|\le |z|+2\sqrt2 b<1+2\sqrt2 N<3N+1.
$$

The norm $a^2-2b^2$ is a nonzero integer. Thus $|z|>\delta_N$; if $|z|\ge1$ the same weak lower bound holds. If the witness uses the appended $I$, replace that letter by any actual following move: its terminal column is $0$, whose shift is identically zero, so the return cost is exactly preserved.

For a stationary five-move law let $p$ be the probability that its first $N$ letters are outside $\mathcal L_N(X)$. In each bad aligned block of length $N+1$, Bob can follow such a negative $0$-return and use the $00$ loops before and after it. On a good block Bob stays at $0$. These are compatible literal paths, so their concatenation and stationarity give
$g\le-\delta_N p/(N+1)$.
Writing $B_N=|\mathcal L_N(X)|$, the length-$(N+1)$ partition has $5B_N$ good words and $5(5^N-B_N)$ bad words: all five final letters must be counted in both classes. Entropy is bounded by block entropy divided by $N+1$. Maximizing its binary-class bound plus the score penalty over $p$, and using the five-move variational principle, yields

$$
P_0(\beta)\le
\frac1{N+1}\log\left[5B_N+5(5^N-B_N)e^{-\beta\delta_N}\right].
\tag{78.3}
$$

If the bad class is empty the same formula holds directly. The gluing estimate (70.1) gives $\log B_N\le(N+320)h$. Also $\log3\le h\le\log5$ and $B_N\ge3^N$. Factoring $5B_N$ in (78.3) therefore gives

$$
P_0(\beta)-h\le
\frac{320\log5+\log(1+e^{Nc-\beta\delta_N})}{N+1}.
$$

Indeed the nonpenalty numerator is $\log5+\log B_N-(N+1)h\le\log5+319h\le320\log5$, while $(5^N/B_N-1)e^{-\beta\delta_N}\le e^{Nc-\beta\delta_N}$. The full $\{I,X^+,Y^+\}$ shift has score zero, so $e^{P_0}\ge3$. Proposition 71.2 now gives

$$
0<P-P_0\le\log(1+e^{-15\beta}).
$$

Testing on $\nu_X$ gives $P\ge h$ and proves (78.1). Finally $\beta\ge4cN^2$ and $3N+1\le4N$, hence $Nc-\beta/(3N+1)\le0$, proving (78.2). This bound is conservative; it asserts neither a sharp decay exponent nor uniform complex pole separation. $\square$

## 79. Primitive Bob over every fixed real number field

**定理 79.1 (Polynomial finite-horizon profiles and matched scoring width).** Fix a real number field $K$ of degree $d\ge1$, finite Alice and Bob directed multigraphs with $b\ge1$ Bob vertices, and literal edge-pair payoffs in $K$. Bob's adjacency is primitive and both Bob endpoints are free. Alice has a specified allowed starting set and a free terminal vertex. Put $D=(d-1)(b-1)$. For this fixed input, the exact original offline horizon-$n$ value is computable with $O((n+1)^D)$ normalized Bob profiles per Alice vertex per layer, and $O((n+1)^{D+1}\operatorname{polylog}(n+2))$ bit operations. The horizon is counted in unary and constants depend on the fixed input. For each fixed $K,b$, a separate complete-Bob witness family attains $\Theta((n+1)^D)$ profiles distinguishable by literal future word scores. This is a lower bound for scoring configurations preserving all such scores; it is not a runtime lower bound for algorithms computing only the maximum value.

*Proof.* Choose $p$ such that every ordered Bob vertex pair has a length-$p$ path, and let $M$ bound all absolute edge-pair payoffs. Along any actual Alice $p$-block, every conditional min-plus matrix entry $H_{ij}$ lies in $[-pM,pM]$. If origin $i$ minimizes output column $j$, the candidate from that same origin for column $k$ gives $A'_k-A'_j\le H_{ik}-H_{ij}\le2pM$. Interchanging columns proves a spread bound $2pM$ for every physically reachable row at depths at least $p$. The first $p-1$ layers are a fixed finite exceptional prefix.

Choose a rational basis $1,\alpha_2,\ldots,\alpha_d$ and a fixed positive rational scaling making every payoff's basis coefficients integral. Each conditional minimum is attained by a literal Bob path, so its coefficients have magnitude at most $Cn$. A coordinate of the normalized row $x=A-\min(A)\mathbf1$ has coefficient height at most $2Cn$ and lies in $[0,L]$ for a fixed scaled spread bound $L$. Fixing the last $d-1$ coefficients leaves at most $\lfloor L\rfloor+1$ possible integer constant coefficients. Thus one coordinate has at most

$$
Q(n)=(\lfloor L\rfloor+1)(4Cn+1)^{d-1}
$$

possible values. Some coordinate is zero. Taking the union over its $b$ possible positions gives at most $bQ(n)^{b-1}=O((n+1)^D)$ rows.

Initialize each allowed Alice start with Bob row zero. At a key consisting of an Alice vertex and a normalized row retain the largest attained scalar $\min(A)$. Update by the actual min-plus matrix of each legal outgoing Alice edge. Translation covariance makes every common legal continuation add the same scalar increment to prefixes sharing a key. Keeping the largest scalar therefore preserves the exact offline maximum, and that scalar is always attained by one actual prefix. Enumerate the finite exceptional prefix if necessary. At the final layer maximize the scalars over all keys, with no candidate if Alice has no walk of length $n$. This argument retains Alice legality and optimizes Bob's entire literal path; it makes no online replacement. Partition sums would instead require adding weights, without discarding smaller scalars.

For bit cost, exact zero is coefficientwise zero in the rational basis. Multiply the basis by a fixed integer making its elements algebraic integers. The norm of a nonzero scaled score difference is a nonzero integer. Each of the other $d-1$ conjugates is $O(n+1)$, even when $K$ is not totally real, so the distinguished real magnitude is at least $c_K(n+1)^{-(d-1)}$. Approximating the finitely many fixed embedded basis elements to $d\log_2(n+2)+O_K(1)$ bits controls coefficient magnification and certifies the sign. Their squarefree minimal polynomials and isolating intervals supply these approximations in polynomial time in the precision. All coefficients of retained scalars, rows and score differences have $O(\log(n+2))$ bits. Additions, comparisons, and ordered-dictionary operations therefore have polylogarithmic bit cost for fixed input. Summing the $O((n+1)^D)$ transitions per layer proves the stated bound.

For sharpness use a separate Bob graph complete on $0,\ldots,b-1$, with toll matrix $C_{ii}=0$, $C_{ik}=10$ for $i\ne k$. Choose $\theta_2,\ldots,\theta_d\in(0,1)$ with $1,\theta_2,\ldots,\theta_d$ a rational basis of $K$, by subtracting integer parts from nonrational basis elements. Alice has one vertex and literal loop labels for idle $C$, both column shifts $\theta_\ell$ and $\theta_\ell-1$ for every pair $j=1,\ldots,b-1$, $\ell=2,\ldots,d$, and a probe for each Bob coordinate. Coordinate $0$ is the unshifted reference and stays exactly zero.

For nonnegative counts $t_{j,\ell}$ with total at most $n$, execute that many occurrences of each rotation generator across its two signs. At each occurrence choose the sign keeping its coordinate in $[0,1)$. If incoming coordinates lie in $[0,1)$, an off-diagonal candidate exceeds the diagonal candidate in the same column by $10+A_i-A_k>9$, independently of the common column displacement. Thus actual literal minima give

$$
A_0=0,\qquad
A_j=\left\{\sum_{\ell=2}^d t_{j,\ell}\theta_\ell\right\}\quad(1\le j<b),
\qquad W=0.
$$

Idle padding puts every tuple at horizon $n$. Equality of two profiles would give, in a differing coordinate, a nontrivial integer relation among $1,\theta_2,\ldots,\theta_d$. Rational independence excludes this. Stars and bars gives $\binom{n+D}{D}$ distinct exhibited profiles at the same time and score. A probe with designated row $-32$ and other rows $1$ reads $A_j-32$ with a strictly minimizing designated row and a free terminal endpoint, separating any two exhibited profiles by one common literal suffix. This matches the upper exponent. If $b=1$ or $d=1$, $D=0$, the rotation index set is empty and the construction gives the single profile, as required. $\square$

The min-plus recurrence is pre-existing: Theory #229 and the main repository's `MeyerovitchYoungQ61Complete.lean` already implement the free-endpoint finite-horizon reduction. The new use of primitivity is the uniform real-spread bound permitting the number-field coefficient count. The common-toll sharpness graph is a separate witness from the nonuniform graph of §§66–78; the physical grid and probe mechanism is credited to Theory #429. No asymptotic exact-value algorithm for all primitive inputs follows from this fixed-input horizon theorem.

## 80. Sources, independent approvals and scope of this continuation

The supplied [stationary renewal proof](../q61-equilibrium-continuation-20261205/stationary-renewal.txt) and its [approved independent Codex audit](../q61-equilibrium-continuation-20261205/stationary-audit.json) support §§76–77. The standard inputs are Kac's return-time formula, Abramov's induced entropy formula, and Bowen's intrinsic ergodicity theorem for expansive systems with periodic specification. The graph-specific splice and zero-rate identities are from Theory #430; the periodic specification is the explicit gluing result of Theory #431. [Public stationary-law registration](https://github.com/the-omega-institute/trureturing-requests/issues/1255#issuecomment-7425845301).

The supplied [quantitative pressure proof](../q61-equilibrium-continuation-20261205/low-temperature-rate.txt) is the ordinary mathematical consequence recorded in the [independent pressure audit](../q61-equilibrium-continuation-20261205/pressure-audit.json). The supplied [primitive score-width proof](../q61-equilibrium-continuation-20261205/primitive-score-width.txt) and [approved independent transfer audit](../q61-equilibrium-continuation-20261205/transfer-audit.json) support §79, including the explicit unshifted reference coordinate. [Public width registration](https://github.com/the-omega-institute/trureturing-requests/issues/1255#issuecomment-7425858444). These supplied proofs and audit envelopes are preserved byte for byte. The current publication owner supplied the editorial continuation and checked the approval/input hashes; no additional agents or oracle calls were used for this continuation.

Finite exact replay is corroboration rather than an all-length proof. The stationary audit records $585$ Alice words, $43{,}275$ literal Bob walks, $5{,}329$ splice checks and $34{,}164$ first-probe suffix checks with no failures. The pressure audit records $4{,}681$ Alice words and $1{,}038{,}603$ literal Bob walks through horizon $4$, and exact ground counts through horizon $40$. These are prior independent audit computations, not new runs by this publication owner. The all-horizon, equilibrium and weak-limit conclusions rely on the proofs above. No Lean/kernel verification or main-repository change is claimed; the new formalizable claims remain outstanding in the Theory ledger.

These are repo-derived continuations for the specified pressure graph and the stated fixed-input number-field model. They do not settle unrestricted Q6.1 or universal quadratic-field membership, which remains open. Theory #68, Theorem 22.1 already supplies the exact-output obstruction on its promised hard family for representations with decidable zero comparison. Neither a finite-horizon algorithm nor a profile-width lower bound removes that obstruction.

## 追加锚（本行以下为增补区）

## 81. Nonlattice Fourier separation and the centered local limit

This append starts from `ff6785a46b` after §80 and concerns only the eight-loop graph of Definition 66.1. Alice words are literal words in $\mathcal A=\{I,X^+,X^-,Y^+,Y^-,p_0,p_1,p_2\}$; Bob minimizes over entire paths with both endpoints free, so $A(\varepsilon)=0$ and $W(w)=\min_j A_j(w)$. Retain $Z_n,B_b,R_b,r(b),P(b)=-\log r(b)$ and $c(b)=B_b(r(b))/(r(b)\partial_zR_b(r(b)))$ from §§71–73, and put $J(b)=P''(b)>0$. Thus $\pi_{n,b}(w)=e^{bW(w)}/Z_n(b)$, with every original Alice word counted once. All real temperatures below are finite. No previous statement is revised.

**引理 81.1 (Separation on compact nonzero Fourier bands).** Fix real $b$ and $0<\delta<T<\infty$. There is $s>r(b)$, below the absolute convergence radius of $B_b,R_b$, such that $1-R_{b+it}(z)$ has no zero for $|z|\le s$, $\delta\le|t|\le T$. Uniformly on this band, $Z_n(b+it)=O(s^{-n})$.

*Proof.* Each literal first-probe block $B=up_i$ contributes $e^{(b+it)S(B)}z^{L(B)}$, with $S=A_i(u)-32$ and $L=|u|+1$. Absolute values are majorized by $R_b(|z|)$, so no zero occurs for $|z|<r(b)$. At $|z|=r(b)$, equality $R_{b+it}(z)=1$ forces every individual block term to have phase $1$.

For the first move from the free initial row, $A_j(e)=\min_i(C_{ij}+d_j(e))=d_j(e)$, since the diagonal of $C$ is zero and all its off-diagonals are strictly positive. For $e=I,X^+,X^-$ these rows are $(0,0,0),(0,\theta,0),(0,\theta-1,0)$, where $\theta=\sqrt2-1$. Their spreads are less than $1$; the designated row of $p_1$ is strictly minimizing, since each competing cost exceeds it by $33+A_i(e)-A_1(e)>32$. Hence the actual two-letter scores are

$$
W(Ip_1)=-32,\qquad W(X^+p_1)=\theta-32,\qquad
W(X^-p_1)=\theta-1-32. \tag{81.1}
$$

Ratios of these equal-length phases give $e^{it\theta}=e^{it(\theta-1)}=1$, hence $e^{it}=1$. Irrationality of $\theta$ forces $t=0$; then the length-one block $p_1$ forces $z=r(b)$. Thus the compact band has no zero on the closed $r(b)$-disk. The same absolute majorants give joint continuity in $(t,z)$ on a uniformly larger analytic disk. Compactness permits a common enlargement to $s>r(b)$ with denominator bounded away from zero. The exact first-probe identity $\sum_nZ_n(b+it)z^n=B_{b+it}(z)/(1-R_{b+it}(z))$ and Cauchy's coefficient estimate prove the assertion. This establishes no uniform gap on an unbounded frequency band. $\square$

**定理 81.2 (Local limit and exponential half-line kernels).** Fix real $b$, let $Y_n=W-nP'(b)$ under $\pi_{n,b}$, and set $\gamma_b=(2\pi J(b))^{-1/2}$. Then $\nu_n=\sqrt n\,\operatorname{Law}(Y_n)$ converges vaguely to $\gamma_b\,dx$, and $\sup_x\nu_n([x,x+1])\le C_b$. In particular, for any fixed interval with endpoints $\alpha<\omega$, open or closed,

$$
\sqrt n\,\pi_{n,b}\{Y_n\in[\alpha,\omega]\}\longrightarrow
\gamma_b(\omega-\alpha). \tag{81.2}
$$

For $u>0$ and $t_n\to t\in\mathbb R$,

$$
\begin{aligned}
\sqrt n\,\mathbb E_b[e^{-u(Y_n-t_n)}\mathbf1_{Y_n\ge t_n}]&\longrightarrow\gamma_b/u,\\
\sqrt n\,\mathbb E_b[e^{-u(t_n-Y_n)}\mathbf1_{Y_n\le t_n}]&\longrightarrow\gamma_b/u.
\end{aligned} \tag{81.3}
$$

Both limits hold with strict inequalities. Both scaled expectations are bounded by a constant depending only on $b,u$ for every real shift and every $n\ge1$.

*Proof.* The local complex pole expansion (73.2), with the holomorphic branches through $b$, gives for sufficiently small fixed $|t|\le\delta$

$$
\varphi_n(t):=\mathbb E_b e^{itY_n}
=\frac{c(b+it)}{c(b)}
\exp\{n[P(b+it)-P(b)-itP'(b)]\}+O(\rho^n),\qquad \rho<1.
\tag{81.4}
$$

The error is uniform, and $\Re[P(b+it)-P(b)-itP'(b)]\le-J(b)t^2/4$ after shrinking $\delta$. Thus $\varphi_n(v/\sqrt n)\to e^{-J(b)v^2/2}$. Lemma 81.1 and the real pole estimate also give exponential decay on each fixed band $\delta\le|t|\le T$. Consequently $\sqrt n\int_{-T}^T|\varphi_n(t)|\,dt$ is bounded. With $\widehat f(t)=\int e^{-itx}f(x)\,dx$, Fourier inversion, $v=t\sqrt n$ and dominated convergence show for every Schwartz $f$ with compact Fourier support that

$$
\int f\,d\nu_n\longrightarrow
\frac{\widehat f(0)}{2\pi}\int_{\mathbb R}e^{-J(b)v^2/2}\,dv
=\gamma_b\int f(x)\,dx. \tag{81.5}
$$

Choose a nonnegative Schwartz $K$ with integral $1$, compact smooth Fourier support, and $\inf_{[-1,1]}K>0$. Such a $K$ is obtained by squaring the modulus of the inverse Fourier transform of a nonzero nonnegative even smooth compactly supported function, dilating to ensure positivity on $[-1,1]$, and normalizing. Inversion and the preceding integral bound give $\sup_x\sqrt n\,\mathbb E_b K(Y_n-x)<\infty$, proving the unit-interval bound; finitely many small $n$ are absorbed in the constant.

For $f\in C_c(\mathbb R)$ put $K_H(x)=HK(Hx)$. The functions $f*K_H$ are Schwartz with compact Fourier support and approach $f$ in the norm $\sum_{j\in\mathbb Z}\sup_{[j,j+1]}|\cdot|$: on a fixed compact set use uniform approximate-identity convergence, and outside a fixed neighborhood of $\operatorname{supp}f$ use the summable rapidly decreasing tails of $K_H$. The unit-interval bound therefore extends (81.5) to $C_c$, proving vague convergence. Continuous upper and lower approximations give (81.2) and vanishing scaled mass at bounded moving singletons. For (81.3), first truncate to a bounded interval, sandwich the moving endpoint between $t\pm\epsilon$, and apply the vague limit; then let $\epsilon\downarrow0$. The omitted exponential tails are uniformly bounded by a convergent geometric series using unit intervals. The same argument for $-Y_n$ proves the left version. Partitioning either half-line into unit intervals starting at an arbitrary shift gives the asserted global bound. $\square$

## 82. Sharp deviations for the literal offline score

**定理 82.1 (Exact one-sided deviation constants).** Fix real $\beta,b$ with $b\ne\beta$, put $a=P'(b)$, $q=b-\beta$ and $I_\beta(a)=qa-P(b)+P(\beta)>0$. For $t_n\to t\in\mathbb R$, the right tail when $q>0$ and the left tail when $q<0$ satisfy

$$
\pi_{n,\beta}\{\operatorname{sgn}(q)(W-na-t_n)\ge0\}
\sim\frac{c(b)e^{-qt}}{c(\beta)|q|\sqrt{2\pi nJ(b)}}
e^{-nI_\beta(a)}. \tag{82.1}
$$

Replacing $\ge$ by $>$ gives the same asymptotic.

*Proof.* Strict convexity gives positivity of the displayed tangent gap. Define $c_{h,n}=Z_n(h)e^{-nP(h)}\to c(h)>0$. Exact tilting of the original word probabilities yields, for the indicated tail event $E_n$ and $Y_n=W-na$ under $\pi_{n,b}$,

$$
\pi_{n,\beta}(E_n)=\frac{c_{b,n}}{c_{\beta,n}}
e^{-nI_\beta(a)-qt_n}
\mathbb E_b[e^{-q(Y_n-t_n)}\mathbf1_{E_n}]. \tag{82.2}
$$

Apply the appropriate half-line limit of Theorem 81.2 with $|q|$. Its singleton conclusion proves the strict-tail assertion. The equality before taking limits retains the free endpoints and actual offline score. $\square$

## 83. Exact Bayes prefactor uniformly over all priors

**定理 83.1 (Fixed-temperature optimal risk with its full constant).** Fix $\beta_0<\beta_1$, set $d=\beta_1-\beta_0$ and $a=[P(\beta_1)-P(\beta_0)]/d$. There is a unique $b_*\in(\beta_0,\beta_1)$ with $P'(b_*)=a$. Write

$$
s=\frac{b_*-\beta_0}{d},\quad u=b_*-\beta_0,\quad v=\beta_1-b_*,\quad
C=(1-s)P(\beta_0)+sP(\beta_1)-P(b_*)>0.
$$

Let $\operatorname{Risk}_n(p)$ be the minimum Bayes error for the literal word laws $\pi_{n,\beta_0},\pi_{n,\beta_1}$ with prior $p$ on $\beta_0$. Put

$$
D=\frac{c(b_*)}{c(\beta_0)^{1-s}c(\beta_1)^s\sqrt{2\pi J(b_*)}}
\left(\frac1u+\frac1v\right).
$$

Then, with the endpoint factor interpreted as zero,

$$
\sup_{0\le p\le1}
\left|\sqrt n\,e^{nC}\operatorname{Risk}_n(p)
-D p^{1-s}(1-p)^s\right|\longrightarrow0. \tag{83.1}
$$

*Proof.* Strict convexity puts the secant slope strictly between the endpoint derivatives and proves existence and uniqueness of $b_*$. For $0<p<1$ the exact likelihood rule chooses $\beta_1$ above

$$
T_n=\frac{\log Z_n(\beta_1)-\log Z_n(\beta_0)+\log(p/(1-p))}{d}.
\tag{83.2}
$$

Ties can be assigned either way because their two prior-weighted word probabilities coincide. The likelihood ratio depends exactly on $W$, so the threshold is optimal among all decisions on original Alice words. For fixed $p$, $t_n=T_n-na$ tends to $[\log(c(\beta_1)/c(\beta_0))+\log(p/(1-p))]/d$. The two rates in Theorem 82.1 coincide at $C$. Its right-tail constant weighted by $p$ and its left-tail constant weighted by $1-p$ sum to $D p^{1-s}(1-p)^s$.

For completeness, the endpoint control is finite-volume and uniform. Let $Y_n=W-na$ under $\pi_{n,b_*}$ and let $H_n^+(t),H_n^-(t)$ denote the right and left expectations in (81.3), with exponents $u,v$ respectively and a complementary tie convention. Exact tilting and (83.2) give

$$
\begin{aligned}
e^{nC}\operatorname{Risk}_n(p)
&=\frac{c_{b_*,n}}{c_{\beta_0,n}^{1-s}c_{\beta_1,n}^s}
p^{1-s}(1-p)^s[H_n^+(t_n)+H_n^-(t_n)],\\
t_n&=\frac{\log(c_{\beta_1,n}/c_{\beta_0,n})+\log(p/(1-p))}{d}.
\end{aligned} \tag{83.3}
$$

Indeed $u/d=s$ and $v/d=1-s$, so both weighted tails have exactly the common prior and normalization factor displayed. The real pole estimates bound that normalization above and away from zero for all $n\ge1$. The global-shift bounds of Theorem 81.2 imply

$$
\sqrt n\,e^{nC}\operatorname{Risk}_n(p)\le C_0p^{1-s}(1-p)^s \tag{83.4}
$$

for every interior prior, with a constant independent of $p,n$. On each compact interior prior interval, any sequence of priors has a convergent subsequence; along it $t_n$ has the corresponding finite limit and (81.3), (83.3) give (83.1). This sequential argument proves local uniformity. Near the two endpoints (83.4) and the same vanishing prior factor in the limit make the error uniformly small. At $p=0,1$ the optimal risk is exactly zero. This proves uniformity on the entire closed interval, including priors depending arbitrarily on $n$. $\square$

## 84. Source and scope of the sharp-testing append

The supplied `sharp-temperature-testing.txt` (SHA-256 `826e9165792c89385ecd6e1da8cb373cb0aabd81bcc42d75d3bfa356bebab6f3`) is the proof input for §§81–83. Its physical graph and first-probe identities are those of §§66 and 71, its analytic pressure is §72, and its local complex pole estimate is (73.2). This is a repo-derived continuation for that particular graph. The Fourier and tilting arguments above supply the nonlattice local limit and the exact constant; the source is not attributed a general theorem for arbitrary primitive graphs.

The present author used the Theory writing and intake skills directly, without peers, oracle calls or Lean. Exact finite replay of the three two-letter blocks checks (81.1); the all-length conclusions rest on the arguments above. Earlier authorship, source licenses, atom identities and context versions are retained. The new formalizable claims remain outstanding; parent-owned merge, required checks and acceptance are separate. Universal Q6.1 and universal quadratic-field membership remain open, and no Q6.2 conclusion is asserted.

## 追加锚（本行以下为增补区）

## 85. Rare-score conditioning and the literal conditional block law

This append starts at `f36db9a465a15fde09cb128b4fa0431556c711b2`, after §84. It concerns the same eight-letter physical game of Definition 66.1. For every original Alice word $w$, $W(w)$ is the minimum cost of an entire physical Bob walk with both endpoints free, computed from $A(\varepsilon)=(0,0,0)$; each Alice word has weight $e^{\beta W(w)}$ exactly once. Retain the finite law $\pi_{n,\beta}$, pressure $P$, residue $c$, and $J=P''>0$ of §§71–83. All temperatures in §§85–88 are fixed finite real numbers unless a sequence is explicitly specified. The three supplied proof inputs and their exact digests are recorded at the end of §88. No previous source statement is rewritten.

For a literal first-probe block $C=up_i$, with $u\in\mathcal M^*$, write

$$
L(C)=|u|+1,\qquad U(C)=A_i(u)-32=W(C),\qquad
q_b(C)=\exp\{bU(C)-P(b)L(C)\}.
\tag{85.1}
$$

Thus $U$ is exactly the block score denoted $S$ in §72, and $q_b$ is its normalized reset law. The strict reset identity (71.2) gives $W(Cv)=U(C)+W(v)$ for every suffix $v$, without restricting either Bob endpoint.

**定理 85.1 (Both signed conditional block laws and the independent excess).** Fix $\beta,b\in\mathbb R$ with $b\ne\beta$, put $a=P'(b)$, $u=b-\beta$ and $\epsilon=\operatorname{sgn}(u)$, and let $t_n\to t\in\mathbb R$. Condition $\pi_{n,\beta}$ on

$$
E_n=\{\epsilon(W-na-t_n)\ge0\}.
\tag{85.2}
$$

For every fixed integer $k\ge0$, the first $k$ successive literal first-probe blocks, jointly with $V_n=\epsilon(W-na-t_n)$, converge in law under this conditioning to

$$
q_b^{\otimes k}\otimes\operatorname{Exp}(|b-\beta|).
\tag{85.3}
$$

The conditional probability of having fewer than $k$ probes tends to zero. The conclusion also holds if the conditioning inequality is strict. In particular, $b>\beta$ gives the overshoot $W-na-t_n$ with rate $b-\beta$, whereas $b<\beta$ gives the undershoot $na+t_n-W$ with rate $\beta-b$.

*Proof.* Fix a list $\mathcal C=(C_1,\ldots,C_k)$, and put $L=\sum L(C_i)$, $U=\sum U(C_i)$. For $n\ge L$, the event that these are the first $k$ blocks leaves an arbitrary original suffix of length $n-L$. Its unconditioned prefix factor is exactly

$$
e^{\beta U}\frac{Z_{n-L}(\beta)}{Z_n(\beta)}.
\tag{85.4}
$$

For $x\ge0$, the additional requirement $V_n\ge x$ is equivalent, on that prefix, to

$$
\epsilon\bigl(W_{\rm suffix}-(n-L)a-[t_n+La-U+\epsilon x]\bigr)\ge0.
\tag{85.5}
$$

Apply Theorem 82.1 at length $n-L$ to the shift in brackets, and at length $n$ to $t_n$. Write $I=ua-P(b)+P(\beta)$. The square-root ratio tends to one and all common tail constants cancel. Combining (85.4) with the ratio of these tails gives

$$
\begin{aligned}
&\pi_{n,\beta}\{\text{first blocks }\mathcal C,\ V_n\ge x\mid E_n\}\\
&\quad\longrightarrow
\exp\{\beta U-LP(\beta)+LI-u(La-U+\epsilon x)\}\\
&\quad=\exp\{bU-LP(b)\}\,e^{-|u|x}
=\left(\prod_{i=1}^kq_b(C_i)\right)e^{-|u|x}.
\end{aligned}
\tag{85.6}
$$

This calculation includes $k=0$. For $u<0$, (85.5) is explicitly the suffix upper bound $(n-L)a+t_n+La-U-x$, so the limiting exponential has the positive rate $-u$.

At $x=0$, sum (85.6) over any finite set of lists. Since the probability measure $q_b^{\otimes k}$ has total mass one by §72, finite sets with limiting mass arbitrarily close to one show that neither lists escaping to infinity nor words with fewer than $k$ probes retain conditional mass. The $k=0$ calculation gives $\Pr(V_n\ge x\mid E_n)\to e^{-|u|x}$ and hence tightness of $V_n$. On a finite set of lists, differences of the survival probabilities in (85.6) give convergence for intervals whose endpoints are continuity points of the exponential law. The tightness just proved extends this to the product of the discrete list space and $[0,\infty)$, establishing (85.3) and independence.

The strict and weak tail asymptotics of Theorem 82.1 have ratio tending to one. Consequently their difference, which is the mass of the conditioning tie, is negligible relative to $\pi_{n,\beta}(E_n)$. Conditioning on the strict event changes the joint law by a total variation amount tending to zero. This proves every assertion with either inequality and with both signs. $\square$

## 86. Bivariate lattice resolution and the mesoscopic score scale

Write $\theta=\sqrt2-1$ and $\ell=(1,\theta)$. Every actual physical edge cost has the form $A+\theta B$ with integer $A$ and $B\in\{0,1\}$. A minimizing walk exists among finitely many walks; its total score therefore has unique coefficients

$$
X(w)=(A(w),B(w))\in\mathbb Z^2,\qquad W(w)=\ell\cdot X(w),\qquad
|A(w)|\le32|w|,\quad 0\le B(w)\le |w|.
\tag{86.1}
$$

Here $A(w)$ inside $X$ is a scalar coefficient, distinct from the three-component endpoint-cost row used in (66.1). The bounds follow from the literal edge integer parts, which lie between $-32$ and $15$, and their $0$ or $1$ coefficients of $\theta$. Irrationality makes the coefficients independent of the choice of a minimizing walk. Applying uniqueness to (71.2) gives the exact vector reset identity $X(Cv)=X(C)+X(v)$.

For a vector parameter $\mathbf b\in\mathbb C^2$, define $Z_n(\mathbf b)$ by weighting each original word with $e^{\mathbf b\cdot X(w)}$. Define $B_{\mathbf b}$ by the move-only terminal words and $R_{\mathbf b}$ by the literal first-probe blocks with the same vector weights. These weights use the already minimized physical score coefficients; they do not redefine the physical minimizing walk. At $\mathbf b=(\beta,\beta\theta)$ they are precisely the original temperature-$\beta$ weights.

**定理 86.1 (Analytic vector pressure, uniform lattice limit and Gaussian point bound).** Fix any real $\beta$ and $\mathbf b=(\beta,\beta\theta)$. In a neighborhood of $\mathbf b$, the renewal root defines an analytic pressure $P(\mathbf b')$ and residue $c(\mathbf b')$, agreeing with $P(\beta),c(\beta)$ on the temperature line, and a uniform complex pole expansion

$$
Z_n(\mathbf b')=c(\mathbf b')e^{nP(\mathbf b')}+O(s^{-n}),\qquad s>r(\mathbf b).
\tag{86.2}
$$

For nearby real $\mathbf b'$ the root and residue are positive. At $\mathbf b$, set $m=\nabla P(\mathbf b)$ and $H=\nabla^2P(\mathbf b)$. With $q(C)=e^{\mathbf b\cdot X(C)-P(\mathbf b)L(C)}$, one has

$$
m=\frac{\mathbb E_qX}{\mathbb E_qL},\qquad
H=\frac{\mathbb E_q[(X-mL)(X-mL)^{\mathsf T}]}{\mathbb E_qL},\qquad H>0.
\tag{86.3}
$$

Let $g_H(z)=(2\pi\sqrt{\det H})^{-1}e^{-z^{\mathsf T}H^{-1}z/2}$. Under the original $\pi_{n,\beta}$,

$$
\sup_{k\in\mathbb Z^2}\left|n\Pr\{X=k\}-g_H\left(\frac{k-nm}{\sqrt n}\right)\right|\longrightarrow0.
\tag{86.4}
$$

There are constants $C,c_1>0$ such that, for every $n\ge1$ and every $k\in\mathbb Z^2$,

$$
\Pr\{X=k\}\le\frac Cn\exp\left(-c_1\frac{|k-nm|^2}{n}\right).
\tag{86.5}
$$

The point bound $\sup_k\Pr_{\mathbf b'}\{X=k\}\le C/n$ also holds uniformly over a sufficiently small closed real ball about $\mathbf b$.

*Proof.* The vector reset gives the exact series identity $\sum_nZ_n(\mathbf b')z^n=B_{\mathbf b'}(z)/(1-R_{\mathbf b'}(z))$. Choose $r(\mathbf b)<s<\rho$ below the scalar move-series radius, with $r(\mathbf b)$ the only denominator zero on the closed $s$-disk as in §71. From (86.1), changing the vector parameter by $\delta$ multiplies absolute length-$n$ weights by at most $e^{n(32|\delta_1|+|\delta_2|)}$. Thus $B,R$ are jointly holomorphic on a neighborhood of this closed disk for all sufficiently small $\delta$. The positive derivative $\partial_zR_{\mathbf b}(r)$ gives an analytic simple root. Rouché's theorem on $|z|=s$ keeps it the only zero there. Subtracting its pole and applying Cauchy's coefficient bound proves (86.2), uniformly in a smaller complex neighborhood. Shrink this neighborhood so $|r(\mathbf b')|<s$, $c$ stays nonzero, and real $r,c$ stay positive. The relative error is then uniformly exponential.

Normalization of $q$ is $R_{\mathbf b}(r)=1$. Differentiation in vector directions is justified by the same convergence bounds and the exponential length tail. The first derivative gives $\mathbb E_q(X-mL)=0$; the second gives (86.3). If $v^{\mathsf T}Hv=0$, the nonnegative square formula forces $v\cdot X(C)=(v\cdot m)L(C)$ for every positive-mass literal block. From the free initial row, the three blocks $Ip_1,X^+p_1,X^-p_1$ have respectively

$$
(L,X)=(2,(-32,0)),\quad(2,(-32,1)),\quad(2,(-33,1)).
\tag{86.6}
$$

Indeed their first-move endpoint costs are $(0,0,0),(0,\theta,0),(0,\theta-1,0)$, and the designated probe row strictly wins. The equal-length differences $(0,1)$ and $(-1,1)$ generate $\mathbb Z^2$, so $v=0$. This proves positive definiteness. In particular

$$
\ell\cdot m=P'(\beta),\qquad J=\ell H\ell^{\mathsf T}=P''(\beta)>0.
\tag{86.7}
$$

For completeness, the Fourier separation is on the whole coefficient torus, rather than an unbounded real score-frequency line. Fix a nearby real $\mathbf b'$ and $t\in\mathbb R^2/(2\pi\mathbb Z)^2$. Absolute majorization by $R_{\mathbf b'}(|z|)$ excludes denominator zeros for $|z|<r(\mathbf b')$. A zero on its circle, writing $z=r(\mathbf b')e^{i\phi}$, would require

$$
e^{i(t\cdot X(C)+\phi L(C))}=1\quad\hbox{for every literal block }C.
\tag{86.8}
$$

The equal-length blocks (86.6) force $t_2=0$ and $-t_1+t_2=0$ modulo $2\pi$. Hence $t=0$ on the torus, and the length-one block $p_1$, with $X=(-32,0)$, then forces $\phi=0$. For frequencies outside any fixed neighborhood of zero there are therefore no zeros on the closed normalized disk $|z/r(\mathbf b')|\le1$. On a small closed real parameter ball, continuity and compactness, using a common absolute-convergence disk, extend this to $|z/r(\mathbf b')|\le1+\eta_0$ for a uniform $\eta_0>0$. Cauchy's estimate and the positive real partition asymptotics imply exponential decay of $Z_n(\mathbf b'+it)/Z_n(\mathbf b')$ on that compact frequency set, uniformly in $\mathbf b'$.

Near zero, the centered characteristic function satisfies

$$
\varphi_n(t)=\frac{c(\mathbf b+it)}{c(\mathbf b)}
\exp\{n[P(\mathbf b+it)-P(\mathbf b)-it\cdot m]\}+O(\rho_0^n),
\qquad \rho_0<1.
\tag{86.9}
$$

Taylor expansion and $H>0$ give $|\varphi_n(t)|\le C e^{-c_2n|t|^2}+C\rho_0^n$ on a fixed sufficiently small neighborhood. All these constants may be chosen uniformly on a smaller real ball, since its Hessians remain positive definite. Put $N=\sqrt n$ and extend $\varphi_n(u/N)$ by zero from the rescaled torus $[-\pi N,\pi N]^2$ to $\mathbb R^2$. It converges pointwise to $e^{-u^{\mathsf T}Hu/2}$. On the origin neighborhood the Gaussian bound is integrable and the integrated pole error is $O(n\rho_0^n)$; outside it the preceding compact-torus separation gives another $O(n\rho_1^n)$. Dominated convergence and these estimates prove convergence in $L^1(\mathbb R^2)$.

Fourier inversion writes $n\Pr\{X=k\}$ as the integral of this rescaled characteristic function times $e^{-iu\cdot(k-nm)/N}/(2\pi)^2$. The same formula for the Gaussian has that phase of modulus one. The $L^1$ difference bounds the error uniformly in $k$, giving (86.4). The uniform integral bounds also give $\sup_k\Pr_{\mathbf b'}\{X=k\}\le C/n$, with finitely many small $n$ absorbed into $C$.

If $k$ is reachable, (86.1) gives $d=k-nm$ with $|d|\le C_0n$. Choose a fixed small $\eta>0$ and tilt to $\mathbf b'=\mathbf b+\eta d/n$, inside that real ball. Exact change of weights and the uniform partition bounds give

$$
\begin{aligned}
\Pr_{\mathbf b}\{X=k\}
&=\frac{Z_n(\mathbf b')}{Z_n(\mathbf b)}
 e^{-(\mathbf b'-\mathbf b)\cdot k}\Pr_{\mathbf b'}\{X=k\}\\
&\le\frac Cn\exp\{n[P(\mathbf b')-P(\mathbf b)]-(\mathbf b'-\mathbf b)\cdot k\}\\
&\le\frac Cn\exp\{(-\eta+O(\eta^2))|d|^2/n\}.
\end{aligned}
\tag{86.10}
$$

The linear Taylor term is $\eta m\cdot d$ and cancels the corresponding term from $k=nm+d$. Bounded Hessians control the displayed remainder. Choosing $\eta$ small proves (86.5); unreachable points have zero mass. All these probabilities remain probabilities on the original physical words with the prescribed free endpoints. $\square$

**引理 86.2 (Short-arc count with its actual starting phase).** There is a constant $C$ such that, for every integer $N\ge1$, every segment of $N$ consecutive integers $j$, every $\alpha\in\mathbb R$ and every half-open circle arc $I$ of length $0<h\le1$,

$$
\left|\#\{j:\{j\theta+\alpha\}\in I\}-Nh\right|
\le C\bigl(1+\log(1+Nh)\bigr).
\tag{86.11}
$$

*Proof.* The convergents of $\theta=[0;2,2,\ldots]$ have denominators $q$ with next denominator $q_{\rm next}$ satisfying $2q\le q_{\rm next}<3q$, and $|\theta-p/q|<1/(qq_{\rm next})$. In a block of $q$ consecutive orbit points, retain the actual initial phase and replace its successive increments by $p/q$. The resulting points form a shifted uniform $q$-grid, and each point moves by less than $1/q$. Only $O(1)$ grid points near each endpoint of an arc can change membership; the grid itself counts the arc as $qh+O(1)$. Thus every such block has discrepancy $O(1)$ uniformly in the starting phase, including wrapping half-open arcs.

Greedily subtract the largest convergent denominator not exceeding the remaining length, while that denominator is at least $1/h$. Each denominator is used at most twice, and the denominators grow by factors between $2$ and $3$. The number of blocks removed is $O(1+\log(1+Nh))$. The remainder has fewer than $3/h$ points. To control it, for $m\ne0$ and an integer $r$ nearest $m\theta$, put $l=m+r$. Then

$$
\|m\theta\|=|m\sqrt2-l|=
\frac{|2m^2-l^2|}{|m\sqrt2+l|}\ge\frac{c_3}{|m|}.
\tag{86.12}
$$

The integer numerator is nonzero, and $|l|\le\sqrt2|m|+1/2$ bounds the denominator. Distinct points in the remainder therefore have circular separation at least a constant times $h$. An arc of length $h$ contains only $O(1)$ of them, and their expected count is also $O(1)$ because the remainder length is below $3/h$. Its discrepancy is bounded. Adding the block discrepancies proves (86.11). For $h=1$, the count is exactly $N$, so that endpoint case holds as well. $\square$

**定理 86.3 (Exact algebraic atoms and the matching mesoscopic law).** Continue at any fixed real $\beta$, with $m,H,J$ as above. Let $k_n^0$ be any integer vector nearest to $nm$, and put $x_n=\ell\cdot k_n^0$. For all sufficiently large $n$, $x_n$ is an actual score, $x_n-nP'(\beta)=O(1)$, and

$$
n\Pr\{W=x_n\}\longrightarrow g_H(0)>0.
\tag{86.13}
$$

More generally every exact score $A+\theta B$ has exactly the point probability in (86.4), retaining both coefficient displacements. If $h_n>0$ and $h_n=o(n^{-1/2})$, then

$$
\frac{\Pr\{W\in[x_n,x_n+h_n)\}}{h_n/\sqrt n}\longrightarrow+\infty.
\tag{86.14}
$$

Conversely, for every sequence $0<h_n\le1$ with $h_n\sqrt n\to\infty$ and every fixed $M<\infty$,

$$
\sup_{|x-nP'(\beta)|\le M\sqrt n}
\left|\frac{\sqrt n}{h_n}\Pr\{W\in[x,x+h_n)\}
-g_J\left(\frac{x-nP'(\beta)}{\sqrt n}\right)\right|\longrightarrow0,
\quad g_J(y)=\frac{e^{-y^2/(2J)}}{\sqrt{2\pi J}}.
\tag{86.15}
$$

*Proof.* Irrationality makes $k\mapsto\ell\cdot k$ injective. Since $|k_n^0-nm|$ is bounded, (86.4) gives (86.13), and its positive limit proves eventual reachability. The window in (86.14) contains that atom, so its ratio is at least $(g_H(0)+o(1))/(h_n\sqrt n)$, which diverges.

For (86.15), set $N=\sqrt n$, $y=(x-n\ell\cdot m)/N$ and $v_j=(j-nm_2)/N$. For each integer second coefficient $j$, the strip $x\le k_1+\theta j<x+h_n$ contains at most one integer $k_1$, since $h_n\le1$. Existence is exactly a half-open circle-arc condition of length $h_n$ on $\{j\theta+\alpha\}$ for an appropriate phase $\alpha$ depending on $x$. For every admissible $j$,

$$
\frac{(k_1,j)-nm}{N}=(y-\theta v_j,v_j)+(O(N^{-1}),0).
\tag{86.16}
$$

The error is uniform in $x,j$ because the score lies within $h_n\le1$ of $x$.

In a fixed band $|v_j|\le D$, Lemma 86.2 gives $O(h_nN)$ admissible $j$: indeed $h_nN\to\infty$ and $\log(1+h_nN)=o(h_nN)$. The uniform lattice error (86.4), summed over these points, is $o(h_n/N)$. Uniform continuity of $g_H$ on the relevant compact set also allows the error in (86.16) to be removed with the same accuracy. Partition $[-D,D]$ into finitely many intervals of a fixed positive mesh. In each interval the number of admissible $j$ is $h_n$ times the total integer count plus $o(h_nN)$ by (86.11), uniformly in $x$ and in the initial phase. Uniform continuity of $g_H(y-\theta v,v)$ for $|y|\le M$ now shows, first letting $n\to\infty$ and then the mesh tend to zero, that the band's probability multiplied by $N/h_n$ converges uniformly to

$$
\int_{-D}^Dg_H(y-\theta v,v)\,dv.
\tag{86.17}
$$

For the omitted bands $D+l\le|v_j|<D+l+1$, each of their at most two integer segments has $O(N)$ indices. Lemma 86.2 bounds its admissible count by $O(h_nN)$ uniformly in $l,x$. By (86.5), each point in it has mass at most $C n^{-1}e^{-c_4(D+l)^2}$. Hence the omitted probability after multiplication by $N/h_n$ is at most $C\sum_{l\ge0}e^{-c_4(D+l)^2}$, uniformly in $n$ large and $x$. Let $D\to\infty$. The full integral in (86.17) is $g_J(y)$: the map $(z_1,z_2)\mapsto(z_1+\theta z_2,z_2)$ has determinant one, and the first Gaussian marginal has variance $\ell H\ell^{\mathsf T}=J$. This proves (86.15) with all its quantifiers. The critical scale $h_nN$ of constant order is treated separately in §87. $\square$

## 87. Pell subsequences at the critical score-window scale

Retain a fixed real physical inverse temperature $\beta$, the coefficient law $m,H$ of §86, $k_n^0$ nearest to $nm$, $x_n=\ell\cdot k_n^0$ and $N=\sqrt n$. Set

$$
\lambda=1/\theta=1+\sqrt2,\qquad \kappa=\frac1{2\sqrt2}.
$$

**定理 87.1 (Critical Pell lattice limits, including the exact-zero boundary).** Let $p_j/q_j$ be the convergents of $\theta$, starting with $p_0/q_0=0/1$ and $p_1/q_1=1/2$. They satisfy

$$
q_j=\frac{\lambda^{j+1}-(-\theta)^{j+1}}{2\sqrt2},\qquad
q_j\theta-p_j=(-1)^j\theta^{j+1}.
\tag{87.1}
$$

For $j=j(n)$ chosen by $q_j\le N<q_{j+1}$, take any subsequence on which $(-1)^j=e\in\{-1,1\}$ is fixed and $N/q_j\to\sigma$. Necessarily $1\le\sigma\le\lambda$. Define the lattice

$$
\mathcal L_{e,\sigma}=M\mathbb Z^2,\qquad
M=\begin{pmatrix}
e\kappa\sigma&-e\kappa\lambda\sigma\\
1/\sigma&\theta/\sigma
\end{pmatrix}.
\tag{87.2}
$$

For every fixed pair of real numbers $a<d$ such that neither endpoint belongs to the first-coordinate projection of $\mathcal L_{e,\sigma}$, and every $a_n\to a,d_n\to d$,

$$
n\Pr\left\{W\in\left[x_n+\frac{a_n}{N},x_n+\frac{d_n}{N}\right)\right\}
\longrightarrow
\sum_{\substack{(s,y)\in\mathcal L_{e,\sigma}\\a\le s<d}}
 g_H(-\theta y,y).
\tag{87.3}
$$

The series is finite in value and converges absolutely. An endpoint equal to zero is also allowed if that endpoint is exactly zero in the rescaled coordinates for every sufficiently large $n$, and its inclusion or exclusion is copied into the limiting interval. All other endpoints retain the stated projection-avoidance condition. In particular this convention applies along $n=q_j^2$, for either parity, where $\sigma=1$; it also applies to every subsequence just described.

*Proof.* The convergent recurrences are $p_{j+1}=2p_j+p_{j-1}$ and $q_{j+1}=2q_j+q_{j-1}$. The characteristic roots are $\lambda,-\theta$, and the displayed denominator formula follows from $q_0=1,q_1=2$. The errors $q_j\theta-p_j$ obey the same recurrence and start at $\theta,-\theta^2$, giving the second formula in (87.1). In particular $q_{j+1}/q_j\to\lambda$, which proves the bounds on $\sigma$.

Consecutive convergents have determinant of absolute value one: the recurrence reverses the sign of $p_jq_{j-1}-p_{j-1}q_j$, starting with $1$ at $j=1$. Thus, for all sufficiently large $n$, the vectors $(-p_j,q_j),(-p_{j-1},q_{j-1})$ form an integer basis. For a coefficient difference $(u,v)\in\mathbb Z^2$, use its integer coordinates $h\in\mathbb Z^2$ in this basis and map it to

$$
(s_n,y_n)=\left(N(u+\theta v),\frac vN\right)=M_nh,
\quad
M_n=\begin{pmatrix}
N(q_j\theta-p_j)&N(q_{j-1}\theta-p_{j-1})\\
q_j/N&q_{j-1}/N
\end{pmatrix}.
\tag{87.4}
$$

The linear map $(u,v)\mapsto(N(u+\theta v),v/N)$ has determinant one, so $|\det M_n|=1$. By (87.1), $q_j\theta^{j+1}\to\kappa$, and $q_{j-1}/q_j\to\theta$. Consequently $M_n\to M$ with the signs and columns in (87.2); also $\det M=e\kappa(\lambda+\theta)=e$. In particular the inverse matrices are uniformly bounded.

Every physical coefficient vector is $k=k_n^0+(u,v)$ for exactly one $h$. Its score belongs to the event in (87.3) exactly when $s_n\in[a_n,d_n)$. For each fixed $h$, write $(s,y)=Mh$. Then

$$
\frac{k-nm}{N}
=\frac{k_n^0-nm}{N}+\left(\frac{s_n}{n}-\theta y_n,y_n\right)
\longrightarrow(-\theta y,y).
\tag{87.5}
$$

Theorem 86.1 therefore gives convergence of $n$ times that point probability to $g_H(-\theta y,y)$.

On any fixed rectangle in $(s_n,y_n)$, uniform boundedness of $M_n^{-1}$ restricts possible $h$ to a fixed finite set. The same holds for $M^{-1}$. Membership in the horizontal interval stabilizes for each of these $h$ because its limiting first coordinate is not either endpoint. Choose a vertical truncation $|y|\le D$ whose boundaries avoid all limiting lattice heights. Finite summation using (87.5) proves (87.3) within this truncation.

To remove the truncation, note that $|M_nh|\ge c_5|h|$. Distinct points of $M_n\mathbb Z^2$ have uniform positive Euclidean separation. In any bounded-width horizontal strip, disk packing bounds the number of such points in each vertical unit band by a constant independent of the band's height and of $n$. On the score strip under consideration, (86.5) gives

$$
n\Pr\{X=k\}\le C\exp\{-c_6(|y_n|-1)_+^2\},
\tag{87.6}
$$

since $(k_2-nm_2)/N=y_n+O(N^{-1})$. Thus the sum over $|y_n|>D$ is bounded by a constant times a Gaussian tail series, tending to zero uniformly as $D\to\infty$. The limiting lattice has the same separation and Gaussian bound, so its series also converges absolutely and has vanishing tails. This proves the full limit, including moving generic endpoints.

Both coordinate projections of $M\mathbb Z^2$ are injective: $s=e\kappa\sigma(h_1-\lambda h_2)$ and $y=(h_1+\theta h_2)/\sigma$, and $\lambda,\theta$ are irrational. Hence the only limiting point on $s=0$ is the origin. At every finite $n$, irrationality also makes the only point with $s_n=0$ the exact origin. If the boundary is exactly zero, the membership of this point is therefore fixed by the selected inclusion or exclusion, while all other points in each finite truncation have stable membership. The same tail argument proves the exact-zero convention. It would not justify replacing such a boundary by an arbitrary nonzero sequence merely tending to zero, which is why exactness is required. $\square$

**推论 87.2 (Every fixed critical width has translation-dependent limits).** For every $c>0$, the prediction $c\,g_J(0)$ cannot be the limit of $n\Pr\{W\in[x_n+a/N,x_n+(a+c)/N)\}$ for all generic fixed shifts $a$, already along either fixed parity of $n=q_j^2$. Thus (86.15) has a genuine arithmetic obstruction at widths $c/\sqrt n$, for each $c>0$, in addition to the subcritical atomic obstruction (86.14).

*Proof.* Fix any one limiting lattice $\mathcal L$ in Theorem 87.1, and for generic $a$ put

$$
F_c(a)=\sum_{\substack{(s,y)\in\mathcal L\\a\le s<a+c}}g_H(-\theta y,y).
\tag{87.7}
$$

Its one-sided limits as $a$ approaches zero through generic values exist. To see this despite the dense first projection, first restrict $|y|\le D$. Only finitely many points then lie in a fixed bounded-width horizontal strip, so the one-sided membership limits exist term by term. The Gaussian tail estimate is uniform for $a$ near zero, allowing $D\to\infty$ afterwards. The only points whose membership changes between the two sides are the origin leaving at the left endpoint and, if it exists, the unique point $(c,y_c)$ entering at the right endpoint. Hence

$$
F_c(0-)-F_c(0+)=
\begin{cases}
g_H(0,0)-g_H(-\theta y_c,y_c),&(c,y_c)\in\mathcal L,\\
g_H(0,0),&c\notin\operatorname{proj}_1\mathcal L.
\end{cases}
\tag{87.8}
$$

If the point at $c$ exists, injectivity of the second projection gives $y_c\ne0$, since $c>0$. Positive definiteness of $H$ then makes its Gaussian weight strictly smaller than $g_H(0,0)$. The jump is therefore strictly positive for every $c>0$. In particular $F_c$ is not constant on generic shifts and cannot equal $c\,g_J(0)$ for all of them. Take $\sigma=1$ and either parity to obtain the stated physical subsequences. Since $(x_n+a/N-nP'(\beta))/N\to0$, the Gaussian window prediction on this normalization is exactly $c\,g_J(0)$. This proves the obstruction on the same ensemble as the mesoscopic theorem. $\square$

## 88. Exact binning risk at the Chernoff threshold

**定理 88.1 (Finite-volume binning identity and the critical excess-risk constant).** Fix any $\beta_0<\beta_1$. Let $b_*\in(\beta_0,\beta_1)$ be the Chernoff tilt of Theorem 83.1, and set

$$
D=\beta_1-\beta_0,\quad u=b_*-\beta_0>0,\quad v=\beta_1-b_*>0,\quad
\rho=u/D,\quad
C=(1-\rho)P(\beta_0)+\rho P(\beta_1)-P(b_*)>0.
\tag{88.1}
$$

Use the coefficient mean $m$ and covariance $H$ at physical temperature $b_*$, and the resulting $k_n^0,x_n,N$ from §87. Fix real $a<\tau<d$. Partition the real score line into adjacent half-open bins of width $(d-a)/N$, one of which is

$$
\mathcal B_n=[x_n+a/N,x_n+d/N).
$$

Choose the prior $p_n$ on $\beta_0$ by the exact likelihood threshold $T_n=x_n+\tau/N$, that is,

$$
\frac{p_n}{1-p_n}=e^{DT_n}\frac{Z_n(\beta_0)}{Z_n(\beta_1)}.
\tag{88.2}
$$

This uniquely defines $p_n\in(0,1)$, and all these priors lie in a compact subinterval of $(0,1)$. Let $R_{\rm full}$ be the optimal Bayes risk on the full score, equivalently on the original words, and $R_{\rm bin}$ the optimal risk on the observed bin index. Define the equal normalizations

$$
K_n=p_n\frac{Z_n(b_*)}{Z_n(\beta_0)}e^{-uT_n}
=(1-p_n)\frac{Z_n(b_*)}{Z_n(\beta_1)}e^{vT_n}.
\tag{88.3}
$$

Let $\mu_n$ be the law of the actual score under $\pi_{n,b_*}$, and put

$$
f_n(W)=e^{-u(W-T_n)}-e^{v(W-T_n)}.
$$

The exact loss, at every finite $n$, is

$$
R_{\rm bin}-R_{\rm full}
=K_n\min\left\{\int_{\mathcal B_n}(f_n)_+\,d\mu_n,
                    \int_{\mathcal B_n}(-f_n)_+\,d\mu_n\right\}.
\tag{88.4}
$$

Along every subsequence of Theorem 87.1 with limiting lattice $\mathcal L=\mathcal L_{e,\sigma}$ and with $a,d$ outside its first-coordinate projection,

$$
\begin{aligned}
\frac{n^{3/2}}{K_n}(R_{\rm bin}-R_{\rm full})\longrightarrow D\min\Bigg\{&
\sum_{\substack{(s,y)\in\mathcal L\\a\le s<d}}(\tau-s)_+g_H(-\theta y,y),\\
&\sum_{\substack{(s,y)\in\mathcal L\\a\le s<d}}(s-\tau)_+g_H(-\theta y,y)\Bigg\}.
\end{aligned}
\tag{88.5}
$$

The two sums converge and are strictly positive for every such $a<\tau<d$. Moreover $K_n\asymp e^{-nC}$. Consequently the binning loss is of order $n^{-3/2}e^{-nC}$ along each stated subsequence, with the exact positive normalized constant (88.5).

*Proof.* Since $\ell\cdot m=P'(b_*)=[P(\beta_1)-P(\beta_0)]/D$ and $k_n^0-nm$ is bounded, $T_n-nP'(b_*)$ is bounded. The pole asymptotics imply

$$
\log\frac{p_n}{1-p_n}
=D[T_n-nP'(b_*)]+\log\frac{c(\beta_0)}{c(\beta_1)}+o(1).
\tag{88.6}
$$

Thus the log odds are bounded, proving the asserted compact range; finitely many initial $n$ cause no difficulty. Equation (88.2) is precisely (83.2), so it also proves (88.3). In terms of $c_{h,n}=Z_n(h)e^{-nP(h)}$, direct substitution gives the exact identity

$$
K_n=e^{-nC}
\frac{c_{b_*,n}}{c_{\beta_0,n}^{1-\rho}c_{\beta_1,n}^{\rho}}
 p_n^{1-\rho}(1-p_n)^\rho.
\tag{88.7}
$$

All three $c_{h,n}$ converge to positive residues, and $p_n$ stays in the compact interior interval. This proves $K_n\asymp e^{-nC}$ without assuming that the rounding-dependent priors converge.

At a word with score $W$, the prior-weighted $\beta_0$ and $\beta_1$ masses, relative to the tilted word law, are exactly $K_ne^{-u(W-T_n)}$ and $K_ne^{v(W-T_n)}$. These densities depend only on the physical score, so summing over equal-score words preserves both densities and shows sufficiency of the full score. Their difference has the sign of $T_n-W$, with zero at a likelihood tie. On each bin other than $\mathcal B_n$, the sign is constant, and minimizing before or after summing that bin gives the same Bayes error.

In $\mathcal B_n$, write $A=\int e^{-u(W-T_n)}\,d\mu_n$ and $B=\int e^{v(W-T_n)}\,d\mu_n$, with these integrals restricted to the bin. The full-score contribution is $K_n\int\min\{e^{-u(W-T_n)},e^{v(W-T_n)}\}\,d\mu_n$; the bin contribution is $K_n\min(A,B)$. The identity $\min(A,B)=(A+B-|A-B|)/2$ shows their difference is

$$
\frac{K_n}{2}\left[\int|f_n|\,d\mu_n-\left|\int f_n\,d\mu_n\right|\right]
=K_n\min\left\{\int(f_n)_+\,d\mu_n,\int(-f_n)_+\,d\mu_n\right\}.
$$

This is (88.4), including arbitrary assignment or randomization at a likelihood tie.

For the critical limit, use exactly the lattice coordinates $s_n=N(W-x_n)$ of (87.4). On the crossing bin, $a\le s_n<d$ and $W-T_n=(s_n-\tau)/N$. Taylor's formula on this fixed bounded interval gives the uniform limits

$$
\begin{aligned}
N f_n(W)&=D(\tau-s_n)+O(N^{-1}),\\
N(f_n(W))_+&=D(\tau-s_n)_++O(N^{-1}),\\
N(-f_n(W))_+&=D(s_n-\tau)_++O(N^{-1}).
\end{aligned}
\tag{88.8}
$$

The positive-part map is Lipschitz, which justifies the last two lines also at $s_n=\tau$. For each fixed lattice coordinate pair, (87.5) and (86.4) give convergence of $n$ times its tilted mass. In a bounded vertical truncation, only finitely many pairs occur; the endpoint assumption stabilizes bin membership and the weights in (88.8) converge at each pair. Outside the truncation, these weights are uniformly bounded on $[a,d]$, and (87.6) together with the uniform strip count gives a summable Gaussian bound. Thus the finite-sum and tail argument of Theorem 87.1 applies to both weighted sums and yields

$$
\begin{aligned}
nN\int_{\mathcal B_n}(f_n)_+\,d\mu_n
&\longrightarrow D\sum_{\substack{(s,y)\in\mathcal L\\a\le s<d}}(\tau-s)_+g_H(-\theta y,y),\\
nN\int_{\mathcal B_n}(-f_n)_+\,d\mu_n
&\longrightarrow D\sum_{\substack{(s,y)\in\mathcal L\\a\le s<d}}(s-\tau)_+g_H(-\theta y,y).
\end{aligned}
\tag{88.9}
$$

Since $nN=n^{3/2}$ and minimum is continuous, (88.4) proves (88.5). A point with $s=\tau$ has zero limiting weight in both sums, so no nonresonance assumption on $\tau$ is needed.

Finally the first projection $e\kappa\sigma(\mathbb Z-\lambda\mathbb Z)$ is dense in $\mathbb R$. Indeed irrationality gives nonzero elements of $\mathbb Z-\lambda\mathbb Z$ arbitrarily close to zero by the pigeonhole principle applied to fractional parts of multiples of $\lambda$; integer multiples of such an element meet every prescribed open interval once it is sufficiently small. Thus there is a lattice point with $a<s<\tau$ and another with $\tau<s<d$. Each has positive Gaussian weight and a strictly positive factor in its respective sum. Both sums are strictly positive, and their convergence follows from the same bounded-weight Gaussian tail estimate. Combining the positive limit with (88.7) gives the claimed order of the physical binning risk. $\square$

The proof inputs supplied for this append are `rare-score-renewal-conditioning.txt` (SHA-256 `6302921b5c304971bf6d4ca15b62230acd28d59155d3a41d8c18060713b4503d`) for §85; `arithmetic-score-resolution.txt` (SHA-256 `586389e4ab24f678116c65fe6cbd5b77fd8ec113e87d03f63e2984201111913d`) for §86; and `critical-score-window.txt` (SHA-256 `1643650574947169b2814c31be554b9d8102be00ef7d1935ef9e307455126a0b`) for §§87–88. They were read from the explicitly assigned `q61-finite-temperature-renewal-20261205` input directory; no neighboring research output was consulted. The arguments above expand those inputs using the physical reset identity and previously proved analytic and sharp-tail estimates. This is a repo-derived continuation for Definition 66.1, preserving the supplied results' quantifiers, both tail signs, and both free Bob endpoints.

The present append used the local Theory writing and intake skills, without additional agents, oracle calls or Lean. Its new formalizable claims remain outstanding in the intake ledger. Earlier manuscript and atom bytes, source authorship and licenses, and all earlier context versions are retained. Further corrections, checks, acceptance and publication belong to the owning session. The append makes no universal Q6.1 claim, no universal quadratic-field membership claim, and no Q6.2 claim.

## 追加锚（本行以下为增补区）

## 89. Sharp score resolution over every fixed real number field

This append starts at `b51fe1cb45456a7ca9f3fadd9bc908df7627a990`, after §88. For §89 take the separate sharp-width witness of §79 with Bob complete on vertices $0,1$, including loops. Fix a number field $K$ of degree $d\ge2$ with a specified real embedding and rational basis $1,\theta_2,\ldots,\theta_d$, where $0<\theta_j<1$ in that embedding; total reality is not assumed. Write $\theta=(\theta_2,\ldots,\theta_d)$ and $\ell=(1,\theta)$. Alice has one vertex and the $2d+1$ distinct loops consisting of idle, both shifts for every $j\ge2$, and probes $p_0,p_1$. Explicitly, with $C_{ii}=0,C_{ik}=10$ for $i\ne k$, idle is $C$ and the two moves for $j$ are

$$
M_j^+(i,k)=C_{ik}+\theta_j\mathbf1_{k=1},\qquad
M_j^-(i,k)=C_{ik}+(\theta_j-1)\mathbf1_{k=1}.
\tag{89.1}
$$

Probe $p_i$ has its designated row $i$ constantly $-32$ and its other row constantly $1$. Both graphs are primitive. The physical recurrence starts at $A(\varepsilon)=(0,0)$ and is $A(we)_k=\min_i(A(w)_i+M_e(i,k))$; the actual offline score is $W(w)=\min_k A(w)_k$, with both Bob endpoints literally free. Its unique field coefficient vector is $X(w)\in\mathbb Z^d$, with $W(w)=\ell\cdot X(w)$. Every original Alice word is counted once. For a vector parameter $\mathbf b$, set $Z_n(\mathbf b)=\sum_{|w|=n}e^{\mathbf b\cdot X(w)}$: the physical minimum is taken before introducing this parameter. At $\mathbf b=\beta\ell$ this is exactly the scalar Gibbs partition $Z_n(\beta)$, and $\pi_{n,\beta}(w)=e^{\beta W(w)}/Z_n(\beta)$.

**定理 89.1 (Physical renewal, uniform vector Fourier estimates and point masses).** For every fixed finite real $\beta$, put $\mathbf b=\beta\ell$. There are analytic vector pressure $\mathcal P$ and residue $c$ near $\mathbf b$, with $P(\beta)=\mathcal P(\beta\ell)$, and $s>r(\mathbf b)=e^{-\mathcal P(\mathbf b)}$, such that uniformly on a complex neighborhood of $\mathbf b$,

$$
Z_n(\mathbf b')=c(\mathbf b')e^{n\mathcal P(\mathbf b')}+O(s^{-n}).
\tag{89.2}
$$

The relative error is exponentially small; $r,c$ are positive on a smaller real ball. Let $m=\nabla\mathcal P(\mathbf b)$, $H=\nabla^2\mathcal P(\mathbf b)$, and $J=\ell H\ell^{\mathsf T}=P''(\beta)$. Then $H$ is positive definite, and, writing $g_H(z)=(2\pi)^{-d/2}(\det H)^{-1/2}e^{-z^{\mathsf T}H^{-1}z/2}$,

$$
\begin{aligned}
&\sup_{k\in\mathbb Z^d}\left|n^{d/2}\pi_{n,\beta}\{X=k\}-g_H\left(\frac{k-nm}{\sqrt n}\right)\right|\longrightarrow0,\\
&n^{d/2}\pi_{n,\beta}\{X=k\}\le C\exp\left(-c_0\frac{|k-nm|^2}{n}\right).
\end{aligned}
\tag{89.3}
$$

On a small closed real ball about $\mathbf b$, the point bound $\sup_k\Pr_{\mathbf b'}\{X=k\}\le Cn^{-d/2}$ and the partition-ratio bounds from (89.2) are uniform. The centered characteristic functions on the coefficient torus have uniform bounds $Ce^{-cn|t|^2}+C\rho^n$ near zero and $C\rho^n$ outside any fixed neighborhood of zero, with $\rho<1$ (depending on the neighborhood). For $k_n^0$ nearest to $nm$, $\Pr\{X=k_n^0\}\sim n^{-d/2}g_H(0)$.

*Proof.* For any real input row $x$, choose an origin $i$ minimizing output coordinate $j$ under a move. Using the same origin for coordinate $k$ gives $F_M(x)_k-F_M(x)_j\le M_{ik}-M_{ij}\le11$. Interchange $j,k$ to bound the spread by $11$, without assuming a unique minimizer. Probe columns are identical, so their output spread is zero. Every reachable row consequently has spread at most $11$. At a probe, the undesignated candidate exceeds the designated one by at least $33-11>0$. Monotonicity and $F_M(x+t\mathbf1)=F_M(x)+t\mathbf1$ therefore give the exact identities

$$
F_{p_i}(A(u))=(A_i(u)-32)\mathbf1,\qquad
W(up_iv)=A_i(u)-32+W(v).
\tag{89.4}
$$

Uniqueness of field coordinates gives vector additivity in (89.4). A minimizing physical path exists; each of its finitely many edge types has bounded integer coefficients. Hence $|X(w)|\le C|w|$, even at ties.

For move-only $u,v$, the row after $u$ lies between $W(u)\mathbf1$ and $(W(u)+11)\mathbf1$. Thus $0\le W(uv)-W(u)-W(v)\le11$. If $D_n$ is the move-only scalar partition, $K_0=11|\beta|$ gives $|\log D_{n+m}-\log D_n-\log D_m|\le K_0$. Adding and subtracting $K_0$, Fekete's lemma, and iteration at a fixed block size yield a rate $P_{\rm move}$ with $e^{-K_0}e^{nP_{\rm move}}\le D_n\le e^{K_0}e^{nP_{\rm move}}$. For every length-$n$ move word, $A_i-W\in[0,11]$, so the total first-probe weight at length $n+1$ lies between $2e^{-32\beta-11|\beta|}D_n$ and $2e^{-32\beta+11|\beta|}D_n$.

Let $R_{\mathbf b}(z)$ sum first-probe blocks $C=up_i$ with weights $e^{\mathbf b\cdot X(C)}z^{L(C)}$, and let $B_{\mathbf b}$ sum move-only terminal words, including the empty word. At $\mathbf b=\beta\ell$, $R$ increases from zero to infinity at the move radius $e^{-P_{\rm move}}$, and has a unique simple positive unit root $r$ strictly inside it. On $|z|=r$, equality in the positive majorant and a length-one block force any zero of $1-R$ to have $z=r$. Unique splitting at successive probes and (89.4) give the exact generating series $B/(1-R)$.

Choose $s>r$ below the move radius with no other denominator zero on $|z|\le s$. The coefficient bound $|X|\le CL$ implies joint holomorphy in $z,\mathbf b'$ on a neighborhood of this disk. The implicit function theorem and Rouché on its boundary preserve the unique simple zero under a small complex parameter change. Subtract the simple pole and apply Cauchy's bound on $|z|=s$ to obtain (89.2), with $\mathcal P=-\log r$ on the branch from the real root and $c=B(r)/(r\partial_zR(r))>0$ at real parameters. Shrinking the neighborhood keeps $|r|<s$ and $c$ bounded away from zero, proving the relative and partition-ratio estimates.

The first-probe probability $q(C)=e^{\mathbf b\cdot X(C)-\mathcal P(\mathbf b)L(C)}$ has an exponential length tail. Differentiating its normalization twice gives

$$
m=\frac{\mathbb E_qX}{\mathbb E_qL},\qquad
H=\frac{\mathbb E_q[(X-mL)(X-mL)^{\mathsf T}]}{\mathbb E_qL}.
\tag{89.5}
$$

From the physical zero row, the length-two blocks idle $p_1$, $M_j^+p_1$, $M_j^-p_1$ have respectively $X=-32e_1,-32e_1+e_j,-33e_1+e_j$. The first move gives endpoint coordinate $1$ equal to $0,\theta_j,\theta_j-1$ respectively, and (89.4) reads it exactly. Their equal-length differences $e_j,-e_1+e_j$ generate $\mathbb Z^d$. Any kernel vector of (89.5) annihilates $X(C)-mL(C)$ for every block, hence these differences, and is zero. Thus $H>0$ and $J>0$.

For nearby real $\mathbf b'$ and $t\in\mathbb R^d/(2\pi\mathbb Z)^d$, absolute majorization by $R_{\mathbf b'}(|z|)$ excludes zeros of $1-R_{\mathbf b'+it}$ inside $r(\mathbf b')$. On the boundary, writing $z=r(\mathbf b')e^{i\phi}$, a zero requires $t\cdot X(C)+\phi L(C)=0$ modulo $2\pi$ for every block. The equal-length differences force $t=0$ on the torus; a length-one probe then forces $\phi=0$. Compactness of a small closed real parameter ball, the torus outside a zero neighborhood, and the closed normalized disk $|z/r(\mathbf b')|\le1$ extends this exclusion to one radius $1+\eta>1$. A common analytic majorant bounds the numerator there. Cauchy's estimate and (89.2) give the uniform exponential Fourier bound away from zero.

Near zero, the pole formula and Taylor expansion give the centered characteristic function

$$
\varphi_n(t)=\frac{c(\mathbf b+it)}{c(\mathbf b)}
e^{n[\mathcal P(\mathbf b+it)-\mathcal P(\mathbf b)-it\cdot m]}+O(\rho_0^n),\qquad
|\varphi_n(t)|\le Ce^{-cn|t|^2}+C\rho_0^n.
\tag{89.6}
$$

All constants are uniform on a smaller closed real ball because its Hessians stay positive definite. For $N=\sqrt n$, extend $\varphi_n(u/N)$ by zero from the rescaled torus to $\mathbb R^d$. It tends locally uniformly to $e^{-u^{\mathsf T}Hu/2}$. The Gaussian bound near zero and the two integrated exponential errors $O(N^d\rho_i^n)$ give convergence in $L^1(\mathbb R^d)$. In Fourier inversion the $k$-dependent phase has modulus one, so this $L^1$ convergence proves the first line of (89.3); the uniform integral bounds give the point bound throughout the real ball.

For reachable $k$, put $a=k-nm$, so $|a|\le Cn$, and tilt to $\mathbf b'=\mathbf b+\epsilon a/n$ with a fixed sufficiently small $\epsilon>0$. Exact change of weights, the uniform point bound and partition ratios imply

$$
\Pr_{\mathbf b}\{X=k\}\le Cn^{-d/2}
e^{n[\mathcal P(\mathbf b')-\mathcal P(\mathbf b)]-(\mathbf b'-\mathbf b)\cdot k}
\le Cn^{-d/2}e^{(-\epsilon+O(\epsilon^2))|a|^2/n}.
\tag{89.7}
$$

Choose $\epsilon$ small to get (89.3); unreachable $k$ have zero mass. The nearest integer vector has $(k_n^0-nm)/N\to0$, proving the final asymptotic and eventual reachability. $\square$

**引理 89.2 (Mahler compactness, the dual obstruction and uniform horizontal averaging).** For real $N\ge1$, the covolume-one lattices

$$
\mathcal L_N=\{(N^{d-1}(k_1+\theta\cdot k_\perp),\ k_\perp/N):k\in\mathbb Z^d\}
\tag{89.8}
$$

are precompact. Their limit set $\mathcal O$ as $N\to\infty$ is invariant under $A_t=\operatorname{diag}(e^{(d-1)t},e^{-t}I_{d-1})$. Every lattice in $\mathcal O$ and its dual has no nonzero pure horizontal or pure vertical vector; its first projection is injective and dense. For every $f\in C_c^\infty(\mathbb R^{d-1})$,

$$
\sup_{a\in\mathbb R,\ v\in\mathbb R^d}
\left|\frac1T\sum_{\substack{(s,y)\in\mathcal L_N+v\\a\le s<a+T}}f(y)
-\int_{\mathbb R^{d-1}}f(y)\,dy\right|\longrightarrow0
\quad(N,T\to\infty).
\tag{89.9}
$$

There is no relative rate restriction on $N,T$. This convergence is also uniform for compact families of smooth functions supported in a fixed bounded vertical region, in particular the cutoff Gaussian weights with bounded score center used below.

*Proof.* Clear the fixed basis denominators to make its elements algebraic integers. The norm of a nonzero scaled field element is a nonzero integer. Every other conjugate is bounded by $C\max(1,|k|)$; conjugate pairs cause no change to this product estimate. Thus, including fields with complex embeddings,

$$
|k_1+\theta\cdot k_\perp|\ge c\max(1,|k|)^{-(d-1)}\quad(0\ne k\in\mathbb Z^d).
\tag{89.10}
$$

If a nonzero vector of $\mathcal L_N$ has norm at most $\delta<1$, then $|k_\perp|\le\delta N$ and $|k_1|\le C\delta N$. When $\delta N<1$, the perpendicular integer coordinates vanish, and the first coordinate has magnitude at least $N^{d-1}\ge1$, a contradiction. Otherwise $\max(1,|k|)\le C'\delta N$, and (89.10) makes the first scaled coordinate at least $c'\delta^{-(d-1)}$, again contradicting its bound by $\delta$ for a sufficiently small fixed $\delta$. The determinant in (89.8) is one. Mahler's criterion gives precompactness, a common positive primal systole, and, by continuity of duality on the compact closure, a common positive dual systole.

Since $A_t\mathcal L_N=\mathcal L_{e^tN}$, the compact limit set $\mathcal O$ is invariant for every real $t$. A nonzero horizontal vector in a limiting lattice would shrink to zero as $t\to-\infty$; a vertical one would shrink as $t\to+\infty$. Both contradict the common systole. On dual lattices the action is $A_t^{-\mathsf T}$, so the same argument applies with the signs reversed. Absence of vertical primal vectors proves injectivity of the first projection. A nondense additive subgroup of $\mathbb R$ is discrete; a discrete first projection would have a nonzero annihilator, giving a pure horizontal dual vector. Thus the projection is dense as well.

To prove (89.9), convolve the horizontal indicator $\mathbf1_{[a,a+T)}$ with a fixed smooth compactly supported kernel $\phi$ of integral one. The sharp and smoothed weighted sums differ by $O(1)$, uniformly in $a,v,N$, because their difference is confined to two bounded horizontal boundary boxes with bounded vertical support; the common systole gives a uniform packing bound. Poisson summation for the smoothed product gives $T\int f$ at the zero dual frequency. Using the convention $\widehat f(\xi)=\int e^{-2\pi i\xi\cdot y}f(y)\,dy$, the absolute value of a normalized nonzero Fourier term is at most

$$
\min\{1,(\pi T|\xi_1|)^{-1}\}\,
|\widehat\phi(\xi_1)\widehat f(\xi_\perp)|,
\qquad \xi\in\mathcal L_N^*\setminus\{0\},
\tag{89.11}
$$

where the minimum is interpreted as $1$ at $\xi_1=0$. On every fixed bounded frequency region, $|\xi_1|$ is bounded away from zero for all sufficiently large $N$: a contrary sequence, by precompactness and the dual systole, would give a nonzero pure vertical dual vector in a member of $\mathcal O$. These finitely many terms therefore vanish as $T\to\infty$, uniformly in all translates and horizontal shifts, which contribute only unit phases. The product $\widehat\phi\widehat f$ decreases rapidly in all frequency directions; dual packing bounds its tail uniformly by an arbitrarily small quantity outside a sufficiently large ball. This proves the unrestricted joint limit. For a compact family, use either uniform smooth bounds for this argument or a finite uniform approximation on the common support: packing bounds the normalized error by a constant times the sup norm. $\square$

**定理 89.3 (The sharp number-field observation scale and every critical-width obstruction).** In the physical ensemble of Theorem 89.1 let $h_n=n^{-(d-1)/2}$ and $g_J(z)=(2\pi J)^{-1/2}e^{-z^2/(2J)}$. If $0<w_n\le1$ and $n^{(d-1)/2}w_n\to\infty$, then for each fixed $M>0$,

$$
\sup_{|x-n\ell\cdot m|\le M\sqrt n}
\left|\frac{\sqrt n}{w_n}\Pr\{W\in[x,x+w_n)\}
-g_J\left(\frac{x-n\ell\cdot m}{\sqrt n}\right)\right|\longrightarrow0.
\tag{89.12}
$$

This uniform law fails for every $w_n=ch_n$, $c>0$, and for every positive subcritical sequence with $w_n/h_n\to0$. More precisely, let $N=\sqrt n$, $k_n^0$ be nearest to $nm$, and $x_n=\ell\cdot k_n^0$. Along any subsequence with $\mathcal L_N\to\mathcal L\in\mathcal O$, for fixed $a<b$ outside the first projection of $\mathcal L$, and also for moving $a_n\to a,b_n\to b$,

$$
n^{d/2}\Pr\{W\in[x_n+a_nh_n,x_n+b_nh_n)\}
\longrightarrow
\sum_{\substack{(s,y)\in\mathcal L\\a\le s<b}}g_H(-\theta\cdot y,y).
\tag{89.13}
$$

The sum converges absolutely. At every $c>0$ these limiting width-$c$ sums depend on the shift, preventing the constant Gaussian prediction.

*Proof.* For a window starting at $x$, use the affine coordinates

$$
s=N^{d-1}(\ell\cdot k-x),\qquad
y=(k_\perp-nm_\perp)/N,\qquad
T=N^{d-1}w_n,\quad z=(x-n\ell\cdot m)/N.
\tag{89.14}
$$

Their set is a translate of $\mathcal L_N$, and in the window $0\le s<T$,
$(k-nm)/N=(z-\theta\cdot y+s/N^d,y)$. The residual $s/N^d$ is at most $w_n/N\to0$. Multiplying probabilities by $N/w_n=N^d/T$, (89.3) on a fixed vertical cutoff gives the normalized weighted sum $T^{-1}\sum g_H(z-\theta\cdot y,y)$ with error $o(1)$ uniformly for $|z|\le M$: packing bounds the number of points in the cutoff by $O(T+1)$, and $T\to\infty$. Lemma 89.2 applies uniformly to these cutoff weights.

The same packing bound in each vertical unit cube, together with the second line of (89.3), bounds the normalized contribution from $|y|>D$, when $T\ge1$, by a constant times the tail of a summable $(d-1)$-dimensional Gaussian series. This tends to zero uniformly in $x,n$ as $D\to\infty$. Finally
$\int g_H(z-\theta\cdot y,y)\,dy=g_J(z)$, because the linear change from the coefficient vector to its scalar score and perpendicular coordinates has determinant one and first marginal variance $J$. This proves (89.12).

For (89.13), write $k=k_n^0+u$ and $(s_n,y_n)=(N^{d-1}\ell\cdot u,u_\perp/N)\in\mathcal L_N$. Convergence in lattice space allows convergent bases. In a bounded rectangle only a fixed finite set of integer labels occurs. For each label,
$(k-nm)/N=(k_n^0-nm)/N+(s_n/N^d-\theta\cdot y_n,y_n)\to(-\theta\cdot y,y)$.
The local limit (89.3) gives its stated Gaussian weight; endpoint avoidance makes membership stable, including moving endpoints. Choose a vertical cutoff whose boundary contains no limiting point. Finite summation proves convergence there. Outside it, the common systole bounds points per vertical unit cube in a bounded horizontal strip, and (89.3) bounds their $n^{d/2}$-scaled masses by a summable Gaussian tail. This removes the cutoff and also proves absolute convergence of the limiting sum.

For width $c>0$ write $F_c(a)=\sum_{a\le s<a+c}g_H(-\theta\cdot y,y)$ on generic shifts. Its one-sided limits at zero exist: first truncate vertically, where only finitely many labels contribute, then remove the cutoff using the uniform Gaussian tail. Injectivity of the first projection shows the only point leaving between $a=0-$ and $a=0+$ is the origin, and at most one point $(c,y_c)$ enters. There is no nonzero pure horizontal vector, so $y_c\ne0$ if that point exists. Therefore

$$
F_c(0-)-F_c(0+)=g_H(0)-
\begin{cases}g_H(-\theta\cdot y_c,y_c),&(c,y_c)\in\mathcal L,\\0,&\text{otherwise},\end{cases}
\quad>0.
\tag{89.15}
$$

Thus $F_c$ cannot equal $c\,g_J(0)$ for all generic shifts. Along the corresponding physical subsequence the Gaussian center tends to zero, and (89.13) contradicts any uniform prediction at width $ch_n$. Finally, the interval starting at $x_n$ always contains the central atom of asymptotic mass $N^{-d}g_H(0)$. If $N^{d-1}w_n\to0$, its normalized mass $N\Pr\{X=k_n^0\}/w_n\sim g_H(0)/(N^{d-1}w_n)$ diverges. This proves the subcritical failure, in the same central region. $\square$

## 90. Quadratic binning loss for fixed priors and arbitrary threshold phases

For this section return to the fixed eight-letter physical game of Definition 66.1, with its three-state complete Bob graph, $\theta=\sqrt2-1$, and both Bob endpoints free. All laws are still on the original finite Alice words, using the actual offline minimum. Use the scalar pressure and partition functions of §§71–88. Fix $\beta_0<\beta_1$, let $b_*$ be their Chernoff tilt, and put

$$
\Delta=\beta_1-\beta_0,\quad u=b_*-\beta_0,\quad v=\beta_1-b_*,\quad
\rho=u/\Delta,\quad a_*=P'(b_*),\quad
C=(1-\rho)P(\beta_0)+\rho P(\beta_1)-P(b_*)>0.
\tag{90.1}
$$

Let $m,H$ be the bivariate mean and positive Hessian of Theorem 86.1 at temperature $b_*$; thus $(1,\theta)\cdot m=a_*$. Write $N=\sqrt n$. For any interior prior $p_n$ on $\beta_0$, its exact likelihood threshold and equal tilted normalization are

$$
\begin{aligned}
T_n&=\frac{\log Z_n(\beta_1)-\log Z_n(\beta_0)+\log(p_n/(1-p_n))}{\Delta},\\
K_n&=p_n\frac{Z_n(b_*)}{Z_n(\beta_0)}e^{-uT_n}
=(1-p_n)\frac{Z_n(b_*)}{Z_n(\beta_1)}e^{vT_n}.
\end{aligned}
\tag{90.2}
$$

**定理 90.1 (All large horizons, fixed priors and uniform affine-phase risk).** Fix $0<E\le B<\infty$ and $M>0$. There are $0<c<C_1<\infty$ and $n_0$, depending only on these constants and the fixed temperatures in this fixed game, such that the following holds for every $n\ge n_0$. Take any interior prior with $|T_n-na_*|\le MN$ and any uniform half-open score binning whose threshold bin is

$$
\mathcal B_n=[T_n-l_n/N,T_n+r_n/N),\qquad E\le l_n,r_n\le B.
\tag{90.3}
$$

Then the optimal bin-index and full-word (equivalently full-score) Bayes risks satisfy

$$
cK_n n^{-3/2}\le R_{\rm bin}-R_{\rm full}\le C_1K_n n^{-3/2}.
\tag{90.4}
$$

Thus every fixed interior prior, with bins offset from its actual threshold by positive bounded scaled margins on both sides, has loss of exact order $e^{-nC}n^{-3/2}$ for all sufficiently large $n$. This conclusion is uniform for priors in any compact subinterval of $(0,1)$ and for all bin phases satisfying the same margin bounds.

There is also an exact affine subsequential constant. Use $j=j(n)$, $q_j\le N<q_{j+1}$, and the Pell bases $M_n$ of (87.4). Reduce the translate of the affine lattice

$$
\{(N[(1,\theta)\cdot k-T_n],(k_2-nm_2)/N):k\in\mathbb Z^2\}
=M_n(\mathbb Z^2+h_n),\qquad h_n\in[0,1)^2.
\tag{90.5}
$$

Along any subsequence on which the Pell parity is fixed, $N/q_j\to\sigma$, $h_n\to h$, $l_n\to l$, $r_n\to r$, and $z_n=(T_n-na_*)/N\to z$, put $\mathcal L=M_*(\mathbb Z^2+h)$ with $M_*$ from (87.2). If $-l,r$ avoid its first projection, then

$$
\begin{aligned}
\frac{n^{3/2}}{K_n}(R_{\rm bin}-R_{\rm full})\longrightarrow\Delta\min\Bigg\{&
\sum_{\substack{(s,y)\in\mathcal L\\-l\le s<r}}(-s)_+g_H(z-\theta y,y),\\
&\sum_{\substack{(s,y)\in\mathcal L\\-l\le s<r}}s_+g_H(z-\theta y,y)\Bigg\}.
\end{aligned}
\tag{90.6}
$$

Both sums are finite in value and strictly positive. No boundary-avoidance condition is needed for the uniform inequalities (90.4).

*Proof.* The two prior-weighted densities relative to $\mu_n=\pi_{n,b_*}$ are $K_ne^{-u(W-T_n)}$ and $K_ne^{v(W-T_n)}$. Their difference has the sign of $T_n-W$, and is zero at a tie. Every bin except the threshold bin has constant sign. On the threshold bin, minimizing before or after summing, or using $\min(A,B)=(A+B-|A-B|)/2$, gives the exact finite-volume identity

$$
\begin{aligned}
R_{\rm bin}-R_{\rm full}
&=K_n\min\left\{\int_{\mathcal B_n}(f_n)_+\,d\mu_n,
                        \int_{\mathcal B_n}(-f_n)_+\,d\mu_n\right\},\\
f_n(W)&=e^{-u(W-T_n)}-e^{v(W-T_n)}.
\end{aligned}
\tag{90.7}
$$

This is the identity of §88 for the present arbitrary prior and offset; it uses no rounding-dependent choice of prior. On writing $s_n=N(W-T_n)$, Taylor's formula and the Lipschitz property of positive part give uniformly for $|s_n|\le B$,

$$
Nf_n=-\Delta s_n+O(N^{-1}),\qquad
N(f_n)_+=\Delta(-s_n)_++O(N^{-1}),\qquad
N(-f_n)_+=\Delta(s_n)_++O(N^{-1}).
\tag{90.8}
$$

Reduction of any translation modulo the basis $M_n$ proves (90.5), regardless of the size or phase of $T_n$. By §87 these bases and their inverses are uniformly bounded for all large $n$; every subsequence has a further one with fixed parity and convergent $N/q_j$, $h_n$, $l_n$, $r_n$, $z_n$. Its limit is an affine lattice as stated. For any fixed affine integer label with $(s_n,y_n)\to(s,y)$, the coefficient vector belonging to that label satisfies

$$
\frac{k-nm}{N}=(z_n+s_n/n-\theta y_n,y_n)\longrightarrow(z-\theta y,y).
\tag{90.9}
$$

Theorem 86.1 yields $n\Pr_{b_*}\{X=k\}\to g_H(z-\theta y,y)>0$. The common systole is unaffected by translations, so packing bounds the number of points in each vertical unit band of any fixed bounded horizontal strip. The tilted point bound (86.5) gives $n\Pr\{X=k\}\le Ce^{-c_2y_n^2}$ there. This supplies a uniform summable Gaussian tail, including all phases and $|z_n|\le M$.

On a fixed vertical truncation, only finitely many affine labels occur. Under the endpoint condition their crossing-bin memberships stabilize. Sum the point limits (90.9) with the weights (90.8), and then remove the truncation with the Gaussian tail. Since $nN=n^{3/2}$, (90.7) gives (90.6). The first projection of the affine lattice is a translate of the dense group $e\kappa\sigma(\mathbb Z-\lambda\mathbb Z)$ of §87. It meets each open half of $(-l,r)$, and the corresponding Gaussian weights and signed distances are positive. Both limiting sums are therefore positive, with convergence justified by the same tail bound.

For the upper inequality in (90.4), (90.8) bounds $N|f_n|$ on the bin, and packing and the point estimate bound $n\mu_n(\mathcal B_n)$ uniformly. For the lower inequality suppose instead that the scaled loss $n^{3/2}(R_{\rm bin}-R_{\rm full})/K_n$ tends to zero along some sequence $n\to\infty$. Take a compact affine subsequence just described; no bin-boundary avoidance is imposed. Density of the limiting first projection gives one fixed label with $s\in(-3E/4,-E/4)$ and another with $s\in(E/4,3E/4)$. Both labels are inside every eventual crossing bin and a definite rescaled distance from the threshold. By (90.9) their $n$-scaled masses tend to strictly positive Gaussian values, and by (90.8) their signed $N$-scaled likelihood differences tend respectively to $\Delta(-s)>0$ and $\Delta s>0$. Thus each of the two sign integrals in (90.7), multiplied by $nN$, has a positive lower limit. Their minimum cannot tend to zero, a contradiction. The sequential contradiction proves a uniform positive lower constant and some $n_0$ over the whole stated class, including boundary-resonant bins.

Finally, with $c_{b,n}=Z_n(b)e^{-nP(b)}$, direct substitution of the exact threshold gives

$$
K_n=e^{-nC}\frac{c_{b_*,n}}{c_{\beta_0,n}^{1-\rho}c_{\beta_1,n}^{\rho}}
p_n^{1-\rho}(1-p_n)^\rho.
\tag{90.10}
$$

Each $c_{b,n}$ tends to a positive residue. For priors in a compact interior interval, (90.2) and the pole estimate give $T_n-na_*=O(1)$ uniformly, so the centrality condition holds for all sufficiently large $n$ and $K_n\asymp e^{-nC}$ uniformly. A fixed interior prior is included, and its exact threshold can be used to set the offset of the uniform bins with any allowed margins. Equations (90.4) and (90.10) prove the claimed all-horizon order. Both decisions and all probabilities throughout are those of the original physical words. $\square$

The exact supplied proof inputs are `number-field-score-resolution.txt` (SHA-256 `e12164e04ecbb67ab6cb9369bd6ba977c7c70214764be5a53c54b358310b8eb1`) for §89 and `affine-score-binning.txt` (SHA-256 `636fbf14028024a4d0fa58902b67f87a627d311809a49a6ca36220998539c297`) for §90, read only from the assigned `q61-finite-temperature-renewal-20261205` directory. Section 89 uses the separate §79 witness over $K$; §90 retains Definition 66.1 and §§86–88. These are repo-derived continuations. The field-norm bound, Mahler compactness, Poisson summation, Fourier inversion and Bayes minimization are the standard ingredients; their required estimates and applications are proved above.

The present author used the local Theory writing and intake skills without additional agents, oracle calls or Lean, and consulted no neighboring research output. Earlier manuscript and atom bytes, source authorship, licenses and context versions are retained. The new formalizable claims remain outstanding in the source ledger; no Lean/kernel verification, main-repository change, universal Q6.1 conclusion, universal quadratic-field membership conclusion or Q6.2 conclusion is asserted.

## 追加锚（本行以下为增补区）

## 91. Bayes binning above and below the number-field observation scale

This append, at base `efb930de8b9142facc7a74d1de6880916bc4a9aa`, returns to the separate degree-$d$ physical witness of §89: $d\ge2$, a fixed number field with its specified real embedding and basis $\ell=(1,\theta)$, complete two-state Bob with both endpoints free, and each original Alice word counted once after taking its actual offline minimum. No total-reality assumption is made. Sections 88 and 90 concern the different three-state game of Definition 66.1; their finite Bayes algebra applies here, but their bivariate/Pell limits are not hypotheses for this witness. We use the physical renewal and uniform Fourier bounds of Theorem 89.1, the field-norm and compactness conclusions of Lemma 89.2, and the supercritical half-open-window law (89.12).

Fix finite real $\beta_0<\beta_1$. Positive definiteness in Theorem 89.1 gives $P''(\beta)>0$ all along the physical scalar line, so there is a unique $b_*\in(\beta_0,\beta_1)$ with

$$
a_*=P'(b_*)=\frac{P(\beta_1)-P(\beta_0)}{\beta_1-\beta_0},\qquad
u=b_*-\beta_0>0,\quad v=\beta_1-b_*>0,\quad D=u+v.
$$

Put $\mathbf b=b_*\ell$, $m=\nabla\mathcal P(\mathbf b)$, $H=\nabla^2\mathcal P(\mathbf b)>0$, $J=\ell H\ell^{\mathsf T}>0$, $N=\sqrt n$, and $\mu_n=\Pr_{\mathbf b}$. For any prior $p_n\in(0,1)$ on $\beta_0$, use its exact threshold and normalization

$$
\begin{aligned}
T_n&=\frac{\log Z_n(\beta_1)-\log Z_n(\beta_0)+\log(p_n/(1-p_n))}{D},\\
K_n&=p_n\frac{Z_n(b_*)}{Z_n(\beta_0)}e^{-uT_n}
=(1-p_n)\frac{Z_n(b_*)}{Z_n(\beta_1)}e^{vT_n}.
\end{aligned}
\tag{91.1}
$$

Except in the finite-separation assertion 91.7, assume $|T_n-na_*|\le MN$ for a fixed finite $M$, and put $z_n=(T_n-na_*)/N$. Let the observed score partition have half-open interval bins, with threshold bin

$$
\mathcal B_n=[T_n-l_nw_n,T_n+r_nw_n),\qquad
0<E\le l_n,r_n\le B<\infty,\qquad w_n>0,\quad w_n\to0.
$$

Uniform binning is included by taking its actual width to be $(l_n+r_n)w_n$. Write $\mathcal E_n=R_{\rm bin}-R_{\rm full}$, $h_n=N^{-(d-1)}$, $Q_n=w_n^{-1/(d-1)}$, and use $g_H$ from (89.3) and $g_J(z)=(2\pi J)^{-1/2}e^{-z^2/(2J)}$. Constants below depend only on the fixed witness, temperatures and displayed fixed bounds, not on the allowed prior or bin phase; compact critical-width bounds are also fixed when used.

**命题 91.1 (Exact sign-min loss).** At every finite horizon,

$$
\begin{aligned}
\frac{\mathcal E_n}{K_n}
&=\frac12\left(\int_{\mathcal B_n}|f_n|\,d\mu_n-
 \left|\int_{\mathcal B_n}f_n\,d\mu_n\right|\right)\\
&=\min\left\{\int_{\mathcal B_n}(f_n)_+\,d\mu_n,
                  \int_{\mathcal B_n}(-f_n)_+\,d\mu_n\right\},\\
f_n(W)&=e^{-u(W-T_n)}-e^{v(W-T_n)}.
\end{aligned}
\tag{91.2}
$$

The sign is that of $T_n-W$, with zero at ties. Uniformly on $\mathcal B_n$, $f_n(W)=D(T_n-W)+O(w_n^2)$ and $|f_n(W)|\le Cw_n$. On either side where $Ew_n/4\le|W-T_n|\le Bw_n$, also $|f_n(W)|\ge cw_n$ for all large $n$.

*Proof.* Relative to the tilted physical word law, the prior-weighted densities are exactly $K_ne^{-u(W-T_n)}$ and $K_ne^{v(W-T_n)}$. They depend only on $W$, so the full word and full score have the same optimal risk. Every bin other than $\mathcal B_n$ has constant likelihood sign and contributes no loss. In the crossing bin, subtract the integral of pointwise minima from the minimum of the two integrals and use $\min(A,B)=(A+B-|A-B|)/2$. Writing $f=f_+-(-f)_+$ gives (91.2), including score ties. This rederives the algebra of (88.4) and (90.7) without importing a Pell limit or a rounding-based choice of prior. Taylor's formula gives the remaining estimates. $\square$

**定理 91.2 (Supercritical constant).** If $w_n/h_n\to\infty$, then, uniformly in the stated margins and centers,

$$
\frac{\mathcal E_n}{K_n}
=\frac{Dg_J(z_n)}{2}\min\{l_n^2,r_n^2\}\frac{w_n^2}{N}
+o(w_n^2/N).
\tag{91.3}
$$

*Proof.* Divide each side of the crossing bin into a fixed number $j$ of equal half-open cells. Each cell has length between $Ew_n/j$ and $Bw_n/j$, hence is supercritical. The uniform law (89.12), applied to any such moving cell and its starting point, gives its mass as its length times $[g_J(z_n)+o(1)]/N$: the starting point is $O(w_n)$ from $T_n$, and $g_J$ is uniformly continuous on the bounded center range. Upper and lower Riemann sums for the distance from $T_n$, first taking $n\to\infty$ and then $j\to\infty$, yield

$$
\int_{\mathcal B_n}(T_n-W)_+\,d\mu_n
=\frac{g_J(z_n)l_n^2w_n^2}{2N}+o(w_n^2/N),\qquad
\int_{\mathcal B_n}(W-T_n)_+\,d\mu_n
=\frac{g_J(z_n)r_n^2w_n^2}{2N}+o(w_n^2/N).
$$

Uniformity for the varying cell lengths follows from (89.12), or by applying it along any contrary sequence of lengths and centers. The whole bin has mass $O(w_n/N)$, so the likelihood Taylor error integrates to $O(w_n^3/N)=o(w_n^2/N)$. Now take the minimum in (91.2). $\square$

**引理 91.3 (Uniform packing and two-sided affine strip hits).** For real $q\ge1$ let

$$
\mathcal L_q=\{(q^{d-1}\ell\cdot k,k_\perp/q):k\in\mathbb Z^d\}.
\tag{91.4}
$$

For any fixed bounded horizontal width, the number of points of any affine translate in that strip over any vertical unit cube is uniformly bounded. For each fixed nonempty open horizontal interval $I$ there are $R_I<\infty$ and $q_I$ such that every affine translate of $\mathcal L_q$, $q\ge q_I$, meets $I\times\{|y|<R_I\}$.

*Proof.* Lemma 89.2 gives precompactness and a uniform positive shortest-vector length; disjoint small balls about the points prove the packing assertion. If the second assertion failed, take $q_j\to\infty$ and translates missing $I\times\{|y|<j\}$. Choose convergent bases for a lattice subsequence, reduce each affine shift in that basis to $[0,1]^d$, and pass to a convergent shift subsequence. The limit is an affine translate of a lattice in the limit set of Lemma 89.2, so its first projection is dense. A limiting point strictly inside $I$ has finite vertical coordinate. Its fixed integer label persists in the approximating affine bases, contradicting the missing strips. The same lemma excludes nonzero horizontal vectors in each limiting linear lattice, a fact also used in 91.8. $\square$

**定理 91.4 (Critical affine weighted constant and uniform positive loss).** If $0<c_-\le w_n/h_n\le c_+<\infty$, then for all sufficiently large $n$, uniformly over all the stated phases and priors,

$$
cK_nN^{-(2d-1)}\le\mathcal E_n\le CK_nN^{-(2d-1)}.
\tag{91.5}
$$

Set $s=N^{d-1}(W-T_n)$, $y=(k_\perp-nm_\perp)/N$; these coordinates form an affine translate of $\mathcal L_N$. Along any subsequence with convergent bases and reduced shifts giving an affine limit $\mathcal L^{\rm aff}$, $z_n\to z$, and $l_nw_n/h_n\to L>0$, $r_nw_n/h_n\to R>0$, assume only that $-L,R$ avoid its first projection. Then

$$
\frac{N^{2d-1}\mathcal E_n}{K_n}\longrightarrow
D\min\left\{
\sum_{\substack{(s,y)\in\mathcal L^{\rm aff}\\-L\le s<R}}(-s)_+g_H(z-\theta\cdot y,y),\quad
\sum_{\substack{(s,y)\in\mathcal L^{\rm aff}\\-L\le s<R}}s_+g_H(z-\theta\cdot y,y)
\right\}.
\tag{91.6}
$$

Both sums converge and are strictly positive. Avoidance at zero is unnecessary, and (91.5) needs no endpoint-avoidance assumption.

*Proof.* At each fixed affine label,

$$
\frac{k-nm}{N}=(z_n+s/N^d-\theta\cdot y,y),\qquad
N^d\mu_n\{X=k\}\longrightarrow g_H(z-\theta\cdot y,y),\qquad
N^{d-1}f_n\longrightarrow-Ds.
$$

The point limit is Theorem 89.1. Packing and its Gaussian upper point bound give uniformly summable vertical tails, even after multiplying by the bounded scaled likelihood factor. On a fixed vertical truncation only finitely many labels occur; endpoint avoidance stabilizes their memberships. The finite-sum limit followed by tail removal proves (91.6). A label at $s=0$ has zero limiting weight. Density of the limiting first projection supplies points in both open halves of the bin, proving strict positivity.

For the upper bound in (91.5), packing and the point bound give total bin mass $O(N^{-d})$, while $|f_n|=O(N^{-(d-1)})$. For the uniform lower bound apply 91.3 to the fixed intervals $(-3Ec_-/4,-Ec_-/4)$ and $(Ec_-/4,3Ec_-/4)$. They lie strictly inside every scaled left and right margin. Each has a point with uniformly bounded $|y|$, whose tilted mass is at least $cN^{-d}$ by the uniform local limit and Gaussian positivity on the resulting compact coefficient region. Its likelihood magnitude is at least $cN^{-(d-1)}$. These two points bound both sign integrals below, uniformly including boundary-resonant phases. This proves (91.5). $\square$

**命题 91.5 (Subcritical exponential upper bound).** If $w_n/h_n\to0$, then

$$
\mathcal E_n\le CK_nw_nN^{-d}\exp(-cQ_n^2/n).
\tag{91.7}
$$

*Proof.* Here $Q_n/N\to\infty$. For a sufficiently small fixed $\eta>0$, at most one coefficient vector in the bin can have $|k_\perp-nm_\perp|\le\eta Q_n$. Otherwise their nonzero integer difference $a$ has $|a_\perp|\le2\eta Q_n$, $|\ell\cdot a|\le2Bw_n$, hence $|a|\le C_0\eta Q_n$ for large $n$. The norm bound (89.10) would give
$|\ell\cdot a|\ge c_0(C_0\eta Q_n)^{-(d-1)}>2Bw_n$, by choosing $\eta$ small, a contradiction. Thus at least one strict likelihood sign has all its mass in $|k_\perp-nm_\perp|>\eta Q_n$; a possible tie contributes to neither sign. At scale $N$ the bin has bounded horizontal width. Packing by vertical unit cubes and (89.3) bound that sign's total mass by $CN^{-d}e^{-cQ_n^2/n}$; polynomial Gaussian-tail factors are absorbed by decreasing $c>0$. Multiply by $|f_n|\le Cw_n$ and use (91.2). $\square$

**定理 91.6 (Parameter-uniform exact center and matching subcritical lower bound).** On a sufficiently small closed real parameter ball about $\mathbf b$, uniformly in $\mathbf b'$ and exact integer centers $k=n\nabla\mathcal P(\mathbf b')\in\mathbb Z^d$,

$$
N^d\Pr_{\mathbf b'}\{X=k\}=g_{\nabla^2\mathcal P(\mathbf b')}(0)+o(1).
\tag{91.8}
$$

Consequently every integer $k$ with $|k/n-m|$ sufficiently small has positive physical mass and

$$
\mu_n\{X=k\}\ge cN^{-d}\exp(-C|k-nm|^2/n)
\tag{91.9}
$$

for all large $n$. If, in addition to $w_n/h_n\to0$, one has $w_nn^{d-1}\to\infty$, then

$$
cK_nw_nN^{-d}e^{-CQ_n^2/n}\le\mathcal E_n
\le CK_nw_nN^{-d}e^{-cQ_n^2/n}.
\tag{91.10}
$$

*Proof.* The uniform pole expansion and Fourier bounds in Theorem 89.1 imply a parameter-uniform exact-center limit, not merely a fixed-parameter additive local limit. Indeed, extend the characteristic function centered at $n\nabla\mathcal P(\mathbf b')$, evaluated at $t=\xi/N$, by zero from the rescaled coefficient torus to $\mathbb R^d$. On each bounded $\xi$-region its difference from $e^{-\xi^{\mathsf T}\nabla^2\mathcal P(\mathbf b')\xi/2}$ tends to zero uniformly in the ball, by the pole expansion and bounded third derivatives. In the remaining rescaled zero neighborhood both main terms are bounded by $Ce^{-c|\xi|^2}$, uniformly since the Hessians stay positive definite. The integrated pole error there and the integrated characteristic function outside that neighborhood are $O(N^d\rho^n)$ for some $\rho<1$. Splitting into a bounded region, its Gaussian tail, and these two errors proves uniform $L^1$ convergence to the parameter-dependent Gaussian. Fourier inversion at the exact integer center proves (91.8); its right side stays uniformly positive.

The inverse function theorem gives a unique nearby $\mathbf b'=\mathbf b+\delta$ with $\nabla\mathcal P(\mathbf b')=k/n$ and $|\delta|\le C|k/n-m|$. Exact tilting back multiplies its centered mass by $Z_n(\mathbf b')e^{-\delta\cdot k}/Z_n(\mathbf b)$. The residue ratio is bounded above and away from zero, uniformly by (89.2), and cancellation of the linear Taylor term gives

$$
n[\mathcal P(\mathbf b')-\mathcal P(\mathbf b)]-\delta\cdot k
\ge-C|k-nm|^2/n.
$$

This proves (91.9) and eventual reachability of every integer vector in that fixed rate neighborhood.

Now $w_nn^{d-1}\to\infty$ is equivalent to $Q_n/n\to0$. In the scale-$Q_n$ affine lattice use coordinates $s=(W-T_n)/w_n$ and $y=(k_\perp-nm_\perp)/Q_n$. Lemma 91.3 supplies one point with bounded $|y|$ in each of $(-3E/4,-E/4)$ and $(E/4,3E/4)$, uniformly over all translations. Each lies inside its strict sign region and satisfies $|k-nm|\le CQ_n$, using $|T_n-na_*|\le MN$ and $N/Q_n\to0$. Since $Q_n/n\to0$, (91.9) applies, giving each mass at least $cN^{-d}e^{-CQ_n^2/n}$. Each likelihood magnitude is at least $cw_n$. The minimum in (91.2) gives the lower bound; 91.5 gives the upper bound. $\square$

**命题 91.7 (Vanishing below finite separation).** If $w_nn^{d-1}\to0$, then $\mathcal E_n=0$ for every sufficiently large $n$, uniformly over arbitrary threshold locations and all $p_n\in(0,1)$, without the centrality hypothesis.

*Proof.* The physical path bound in Theorem 89.1 gives $|X(w)|\le Cn$ for every reachable word. For two distinct scores, their distinct coefficient vectors therefore have difference of norm $O(n)$; (89.10) separates their scores by at least $cn^{-(d-1)}$. The threshold bin has width at most $2Bw_n$, so eventually contains at most one score. Only one strict likelihood sign can then occur, and (91.2) gives exactly zero loss. This finite identity needs no tilt estimate at an extreme prior. No general assertion is made here when $w_nn^{d-1}$ tends to a positive finite constant, or in the unresolved transition sequences between the stated hypotheses. $\square$

**定理 91.8 (Nonresonant subcritical logarithmic constant).** Retain both subcritical hypotheses of 91.6 and put $A_n=Q_n^2/n\to\infty$. Along a subsequence let the scale-$Q_n$ affine lattices just used converge, by bases and reduced shifts, to $\mathcal L^{\rm aff}$ and let $l_n\to l$, $r_n\to r$. Suppose $-l,0,r$ all avoid its first projection. Define

$$
V(y)=\frac12(-\theta\cdot y,y)^{\mathsf T}H^{-1}(-\theta\cdot y,y),\qquad
I_- =\min_{\substack{(s,y)\in\mathcal L^{\rm aff}\\-l<s<0}}V(y),\quad
I_+ =\min_{\substack{(s,y)\in\mathcal L^{\rm aff}\\0<s<r}}V(y).
$$

Both minima are attained, and $\max\{I_-,I_+\}>0$. The exact logarithmic limit is

$$
-\frac1{A_n}\log\left(\frac{\mathcal E_n}{K_nw_nN^{-d}}\right)
\longrightarrow\max\{I_-,I_+\}.
\tag{91.11}
$$

*Proof.* The form $V$ is strictly coercive in $y$. Density gives a point in each open strip; discreteness and coercivity leave finitely many candidates below any fixed energy, so the minima exist. The vertical projection of the underlying limiting linear lattice is injective, since Lemma 89.2 excludes a nonzero horizontal vector. Hence at most one affine point in the two strips has $y=0$; the two minima cannot both vanish.

At a fixed affine label with limit $(s,y)$, centrality and $N/Q_n\to0$ give

$$
\frac{k-nm}{Q_n}\longrightarrow(-\theta\cdot y,y).
$$

For $g=k/n-m$ and the exact saddle displacement $\delta$ of 91.6, Taylor expansion and inversion give

$$
\delta=H^{-1}g+O(|g|^2),\qquad
\mathcal P(\mathbf b+\delta)-\mathcal P(\mathbf b)-\delta\cdot(k/n)
=-\tfrac12g^{\mathsf T}H^{-1}g+O(|g|^3).
$$

Here $|g|=O(Q_n/n)$, so the cubic term multiplied by $n/A_n$ tends to zero. The exact-center limit (91.8) and uniform residue comparison bound the $N^d$-scaled prefactor above and away from zero. Thus
$-A_n^{-1}\log[N^d\mu_n\{X=k\}]\to V(y)$. At a point strictly in one sign strip, $|f_n|/w_n\to D|s|>0$, whose logarithm divided by $A_n$ vanishes. On each fixed vertical truncation, the three nonresonance hypotheses stabilize all memberships and signs, and there are only finitely many affine labels. Each sign's finite sum consequently has rate the minimum of its occurring energies.

For $|y|>L$, $L\ge1$, packing at scale $Q_n$ and the global Gaussian point bound give, for either sign, a normalized contribution at most

$$
\frac{1}{w_nN^{-d}}\int_{\mathcal B_n\cap\{|y|>L\}}(\pm f_n)_+\,d\mu_n
\le C\exp(-cL^2A_n),\qquad A_n\ge1,
$$

with fixed positive constants (enlarging the minimum allowed $L$ if necessary). Indeed each vertical unit cube has uniformly bounded multiplicity in the fixed horizontal strip, and its point weights have exponent $-cQ_n^2|y|^2/n$; the Gaussian-series tail absorbs all polynomial factors. Choose $L$ avoiding limiting point heights, containing both minimizers, and so large that its tail exponent exceeds both $I_-$ and $I_+$. The tail cannot change either logarithmic rate. Finally, (91.2) takes the lesser of the two positive sign sums, which selects the larger rate and proves (91.11). $\square$

The sole new supplied proof input is `number-field-binning-regimes.txt` (SHA-256 `2537cf879e38cca77e529f058463058afaff124fa678051c412205f546b25a47`), read from the assigned `q61-finite-temperature-renewal-20261205` directory. Its parts 1–8 correspond respectively to 91.1–91.8. This repo-derived append uses §§89–90 and §88 only within the hypotheses distinguished above, and does not revise their prior wording. The local writing and intake skills were used without other agents, oracle calls, neighboring research or review logs, or Lean. Earlier manuscript bytes, atom identities, authorship, licenses and context versions are retained. These new claims remain outstanding in the source ledger; no formal verification, universal Q6.1 conclusion or Q6.2 conclusion is asserted.

## 追加锚（本行以下为增补区）

## 92. Exact coefficient entropy and finite-gap Bayes saturation

This append starts at `c8a7bafab4835979e6551b6196c8ed32c9426150`, after §91. Retain literally the separate degree-$d$ witness of §89, not the three-state game of Definition 66.1: $d\ge2$, the fixed real embedding of the degree-$d$ number field, the basis $\ell=(1,\theta_2,\ldots,\theta_d)$ with $0<\theta_j<1$, complete two-state Bob including loops, and one-vertex Alice with its $2d+1$ distinct idle, shift and probe loops. The move matrices are exactly (89.1); probe $p_i$ has row $i$ constantly $-32$ and its other row constantly $1$. The physical row starts at $(0,0)$, both Bob endpoints remain free, and $W(w)=\min_k A(w)_k=\ell\cdot X(w)$ is computed before applying any temperature. Here $A(w)$ denotes the physical row only when its argument is a word; the two-argument $A(n,k)$ below is a word count. No total-reality assumption or change of graph, endpoint convention or word multiplicity is made.

Write $a=2d+1$ for the alphabet size. Let $A(n,k)$ count the literal length-$n$ Alice words ending in a probe and having $X=k\in\mathbb Z^d$, and let $C(n,k)$ count all literal length-$n$ words with that coefficient vector. Set $A(0,k)=C(0,k)=\mathbf1_{k=0}$. Denote the attainable coefficient-slope body by $\mathcal K$, to distinguish it from the underlying number field. Norms below are fixed Euclidean norms; their constants may depend on this fixed witness.

**命题 92.1 (Probe-ended convolution, completion embedding and support group).** For all nonnegative $n,m$ and integer $t,k$,

$$
 A(n+m,t)\ge\sum_{k'+k''=t}A(n,k')A(m,k''),\qquad
 A(n,k)\le C(n,k)\le A(n+1,k-32e_1).
\tag{92.1}
$$

The support $S=\{(n,k):A(n,k)>0\}\subset\mathbb Z^{d+1}$ is an additive semigroup containing zero, with $|k|\le C_Xn$. Its generated integer group is $\mathbb Z^{d+1}$, and

$$
 \mathcal K=\overline{\{k/n:(n,k)\in S,\ n>0\}}
\tag{92.2}
$$

is a compact, convex, full-dimensional body.

*Proof.* A word ending at a probe leaves a constant physical row by (89.4). Concatenating it with any word adds the two offline scores, and uniqueness of field coordinates adds the coefficient vectors. In particular, two nonempty probe-ended words concatenate to another such word. Splitting at the prescribed position $n$ recovers the two words and their individual vectors, so the concatenation map is injective even across distinct coefficient pairs with the same sum. This proves the convolution; empty factors give its stated zero-length cases.

For any original word $w$, choose the smallest $i\in\{0,1\}$ minimizing its final physical row. The exact probe identity gives $W(wp_i)=W(w)-32$ and $X(wp_i)=X(w)-32e_1$. The first $n$ letters recover $w$, so this is an injection into the stated length-$n+1$ probe-ended layer. The other comparison is inclusion. The coefficient bound is the physical minimizing-path bound of 89.1; it holds also at ties.

The length-two first-probe words idle $p_1$, $M_j^+p_1$, $M_j^-p_1$ have vectors $-32e_1$, $-32e_1+e_j$, $-33e_1+e_j$. Their equal-length differences generate $(0,\mathbb Z^d)$, since $e_j$ and $-e_1+e_j$ generate $\mathbb Z^d$. A length-one probe gives $(1,-32e_1)$, completing the support group. These length-two slopes also affinely span $\mathbb R^d$, so $\mathcal K$ is full dimensional. Boundedness gives compactness. If $k/n$ and $l/m$ are realized slopes, concatenate $p$ copies of the first word and $q$ of the second. The resulting slope is their convex combination with weight $pn/(pn+qm)$. These length weights approximate every number in $[0,1]$ as $p,q$ vary. Approximate two arbitrary points of the closure by realized slopes to prove convexity of (92.2). $\square$

**定理 92.2 (Globally defined vector pressure).** For every $\mathbf b\in\mathbb R^d$ the finite limit

$$
 \Phi(\mathbf b)=\lim_{n\to\infty}\frac1n
 \log\sum_k A(n,k)e^{\mathbf b\cdot k}
 =\lim_{n\to\infty}\frac1n
 \log\sum_k C(n,k)e^{\mathbf b\cdot k}
\tag{92.3}
$$

exists. It is convex and globally Lipschitz. On every scalar point $\mathbf b=\beta\ell$ it equals $P(\beta)$, and on a neighborhood of that point it equals the analytic vector pressure $\mathcal P$ of 89.1.

*Proof.* Write $U_n(\mathbf b)=\sum_k A(n,k)e^{\mathbf b\cdot k}>0$. Multiplying the convolution by $e^{\mathbf b\cdot t}$ and summing gives $U_{n+m}\ge U_nU_m$. There is at least one probe-ended word of every positive length, and the coefficient bound gives

$$
 -C_X|\mathbf b|\le n^{-1}\log U_n(\mathbf b)
 \le\log a+C_X|\mathbf b|.
$$

Fekete's lemma proves the first finite limit. Summing the completion comparison gives
$U_n(\mathbf b)\le Z_n(\mathbf b)\le e^{32\mathbf b\cdot e_1}U_{n+1}(\mathbf b)$, proving the second. The finite normalized log sums are convex and $C_X$-Lipschitz, so their limit has both properties. For $\mathbf b=\beta\ell$, $Z_n(\mathbf b)$ is the literal scalar partition. On the neighborhood supplied by (89.2) its normalized logarithm tends to $\mathcal P$; thus (92.3) identifies the two pressures there. This construction does not assume global analyticity away from those neighborhoods. $\square$

**定理 92.3 (Closed concave entropy and exact duality).** With $\log0=-\infty$ and the supremum of an empty set equal to $-\infty$, define, for $x\in\mathcal K$,

$$
 h(x)=\lim_{\epsilon\downarrow0}\limsup_{n\to\infty}
 \sup_{\substack{k\in\mathbb Z^d\\|k/n-x|<\epsilon}}
 \frac1n\log A(n,k).
\tag{92.4}
$$

Then $0\le h\le\log a$, and $h$ is upper semicontinuous and concave on $\mathcal K$. Extended by $-\infty$ off $\mathcal K$, it satisfies

$$
 \Phi(\mathbf b)=\max_{x\in\mathcal K}\{h(x)+\mathbf b\cdot x\},\qquad
 h(x)=\inf_{\mathbf b\in\mathbb R^d}
 \{\Phi(\mathbf b)-\mathbf b\cdot x\}\quad(x\in\mathcal K).
\tag{92.5}
$$

*Proof.* Every neighborhood of $x\in\mathcal K$ contains a realized slope. Repeating its probe-ended word produces that slope at arbitrarily large lengths, with count at least one. This proves the lower bound in (92.4); the total word bound gives the upper bound. For upper semicontinuity, if $x_j\to x$, then for every $\epsilon>0$ and all large $j$, the $\epsilon/2$-ball about $x_j$ lies in the $\epsilon$-ball about $x$. The defining upper limits give $\limsup_jh(x_j)$ at most the upper limit for that $\epsilon$-ball, and then at most $h(x)$ on letting $\epsilon\downarrow0$.

For concavity, choose a finite family of $A(m,k)$ words at one common vector and length with $|k/m-x|<\epsilon$ and $m^{-1}\log A(m,k)\ge h(x)-\epsilon$; such families exist with arbitrarily large $m$ by (92.4). Choose a second family similarly near $y$. Concatenate $p$ blocks from the first family followed by $q$ from the second, retaining their fixed block lengths and positions. The resulting words are distinct, their counts are at least the product of family sizes to these powers, and their length fractions can approach any prescribed $\lambda,1-\lambda$. Taking these repetitions to infinity shows that the upper limit for a neighborhood of $\lambda x+(1-\lambda)y$ is at least $\lambda h(x)+(1-\lambda)h(y)-\epsilon$, with the neighborhood radius tending to zero with $\epsilon$. Letting $\epsilon\downarrow0$ proves concavity.

There are $O((n+1)^d)$ possible coefficient vectors at length $n$. Thus the logarithmic sum and its largest summand differ by $o(n)$. Along a subsequence realizing the upper limiting largest summand, extract $k_n/n\to x\in\mathcal K$. Definition (92.4) bounds its upper count rate by $h(x)$, giving the upper pressure bound in (92.5). For the reverse bound, choose shrinking neighborhoods and increasingly long layers with slopes approaching any specified $x$ and rates approaching $h(x)$ from below. Since the pressure limit exists along every subsequence, it is at least $h(x)+\mathbf b\cdot x$. Compactness and upper semicontinuity give a maximum. Finally, the extended $h$ is a proper closed concave function: its hypograph is closed and convex, including at $\partial\mathcal K$ since $\mathcal K$ is compact. Closed concave conjugacy, equivalently separation of this hypograph, gives the second equality of (92.5). $\square$

**定理 92.4 (Finite conductor and every interior integer layer).** If $k_n\in\mathbb Z^d$ and $k_n/n\to x\in\operatorname{int}\mathcal K$, then both counts are positive for all sufficiently large $n$, and

$$
 \lim_{n\to\infty}\frac1n\log A(n,k_n)
 =\lim_{n\to\infty}\frac1n\log C(n,k_n)=h(x).
\tag{92.6}
$$

For a limiting slope outside $\mathcal K$, both counts are eventually zero. At a boundary slope, the unconditional assertion here is only the upper limiting rate at most $h(x)$.

*Proof.* Choose finitely many realized pairs $v_j=(n_j,k_j)\in S$, $n_j>0$, whose slope hull contains a ball about $x$. To obtain them, take the vertices of a small full-dimensional simplex about $x$ inside $\mathcal K$ and approximate them by realized slopes sufficiently closely to retain a smaller ball. Enlarge this family by the length-one and length-two witnesses in 92.1, so its integer span is $\mathbb Z^{d+1}$. Let $S_0=\sum_j\mathbb Z_{\ge0}v_j$ and $\mathcal C_0=\sum_j\mathbb R_{\ge0}v_j$.

There is a finite conductor $z\in S_0$ such that

$$
 z+(\mathcal C_0\cap\mathbb Z^{d+1})\subset S_0.
\tag{92.7}
$$

Indeed, represent $p\in\mathcal C_0\cap\mathbb Z^{d+1}$ as $\sum_jt_jv_j$, $t_j\ge0$, and round each $t_j$ down. The residual $r=p-\sum_j\lfloor t_j\rfloor v_j$ is an integer point of the bounded set $\{\sum_j\alpha_jv_j:0\le\alpha_j\le1\}$, so only finitely many residuals occur. Since the integer span is full, write each such $r=u_r-v_r$ with $u_r,v_r\in S_0$. Put $z=\sum_rv_r$. Then $z+r=u_r+\sum_{r'\ne r}v_{r'}\in S_0$ for every residual, which proves (92.7) after adding the rounded part. Every member of $S_0$ is physically attainable by probe-ended concatenation.

Choose a closed ball about $x$ strictly inside the slope hull. All sufficiently long integer pairs $(N,k)$ with $k/N$ in this ball belong to $S_0$: after subtracting the fixed $z$, the length remains positive and the slope remains in the larger hull, hence the difference is in $\mathcal C_0\cap\mathbb Z^{d+1}$. Apply (92.7). This establishes actual saturation of these integer layers, not merely density of slopes.

Fix $0<\delta<1$. Definition (92.4) supplies a single length $m$ and vector $k_0$ with a family of $A(m,k_0)$ words of rate at least $h(x)-\delta$, and with $x_0=k_0/m$ so close to $x$ that

$$
 x+\frac{1-\delta}{\delta}(x-x_0)
$$

lies strictly in the smaller ball just chosen. Put $j_n=\lfloor(1-\delta)n/m\rfloor$. The residual pair $(n-j_nm,k_n-j_nk_0)$ has length asymptotic to $\delta n$ and slope tending to the displayed point. The conductor therefore supplies one probe-ended realization of this residual for each sufficiently large $n$. Append it to $j_n$ freely chosen blocks from the fixed family. Splitting at the first $j_n$ prescribed length-$m$ positions recovers all choices. Thus

$$
 \liminf_n\frac1n\log A(n,k_n)
 \ge(1-\delta)(h(x)-\delta).
$$

Let $\delta\downarrow0$. The upper limit is at most $h(x)$ directly from (92.4), proving the first equality in (92.6). The comparison (92.1) bounds $C(n,k_n)$ between $A(n,k_n)$ and $A(n+1,k_n-32e_1)$; the latter also has limiting slope $x$ and normalization $(n+1)/n\to1$. This proves the second equality and eventual positivity. The same comparison gives the boundary upper bound. If the limiting slope is outside $\mathcal K$, an infinite subsequence with $C(n,k_n)>0$ would, by completion, give realized slopes $(k_n-32e_1)/(n+1)$ converging outside the closed set $\mathcal K$, a contradiction. $\square$

For the testing results retain exactly the notation and hypotheses preceding 91.1: finite $\beta_0<\beta_1$, their Chernoff tilt $b_*$, $\mathbf b=b_*\ell$, $m=\nabla\mathcal P(\mathbf b)$, $a_*=\ell\cdot m$, $D=\beta_1-\beta_0=u+v$, the exact prior-dependent $T_n,K_n$ in (91.1), and $\mu_n=\Pr_{\mathbf b}$. The observed partition has half-open interval bins and crossing bin $\mathcal B_n=[T_n-l_nw_n,T_n+r_nw_n)$ with $0<E\le l_n,r_n\le B$. Write $\mathcal E_n=R_{\rm bin}-R_{\rm full}$. Except for the small-gap zero assertion below, assume $|T_n-na_*|\le M\sqrt n$. We now take

$$
 w_nn^{d-1}\longrightarrow\gamma\in(0,\infty),\qquad
 Q_n=w_n^{-1/(d-1)},\qquad Q_n/n\longrightarrow\rho=\gamma^{-1/(d-1)}>0.
\tag{92.8}
$$

**定理 92.5 (Nonresonant finite-gap saturation, eventual zero and exact strict exponent).** Pass to a subsequence on which $l_n\to l$, $r_n\to r$ and the affine lattices with coordinates

$$
 s=\frac{\ell\cdot k-T_n}{w_n},\qquad
 y=\frac{k_\perp-nm_\perp}{Q_n},\qquad k\in\mathbb Z^d,
\tag{92.9}
$$

converge by bases and reduced shifts to $\mathcal L^{\rm aff}$. Their linear parts are $\mathcal L_{Q_n}$ of (91.4), so such subsequences exist. Choose $R<\infty$ so that every physically reachable candidate in $|s|\le B+1$ has $|y|<R$ for all large $n$, and every $y$ with

$$
 x(y)=m+\rho(-\theta\cdot y,y)\in\mathcal K
\tag{92.10}
$$

also has $|y|<R$. Choose its boundary to contain no limiting point with $|s|\le B+1$. Impose precisely the following nonresonance conditions inside this cutoff: no limiting point has $s=-l,0,r$; and every limiting point with $-l<s<r$ has $x(y)\notin\partial\mathcal K$. Define the finite sets

$$
 \begin{aligned}
 S_-&=\{(s,y)\in\mathcal L^{\rm aff}:-l<s<0,\ x(y)\in\operatorname{int}\mathcal K\},\\
 S_+&=\{(s,y)\in\mathcal L^{\rm aff}:0<s<r,\ x(y)\in\operatorname{int}\mathcal K\},\\
 I(x)&=\Phi(\mathbf b)-\mathbf b\cdot x-h(x)\quad(x\in\mathcal K).
 \end{aligned}
\tag{92.11}
$$

If either side set is empty, $\mathcal E_n=0$ for every sufficiently large $n$ in this subsequence. If both are nonempty, $\mathcal E_n>0$ eventually and

$$
 -\lim_{n\to\infty}\frac1n
 \log\frac{\mathcal E_n}{K_nw_n}
 =\max\left\{\min_{(s,y)\in S_-}I(x(y)),\
                 \min_{(s,y)\in S_+}I(x(y))\right\}>0.
\tag{92.12}
$$

*Proof.* The coefficient bound, centrality and $Q_n/n\to\rho>0$ bound $y$ for all reachable vectors in the bounded horizontal strip. Compactness of $\mathcal K$ bounds the $y$ satisfying (92.10). Thus the required strict enclosing cutoff exists. There are only countably many limiting point heights, so increase $R$ if necessary to avoid them. Mahler precompactness in 89.2 gives convergent linear bases; reducing each affine shift in its basis to $[0,1]^d$ and extracting a further subsequence gives the stated affine convergence.

The strip and cutoff are compact. In convergent bases with bounded reduced shifts, every point there has a label in one fixed finite subset of $\mathbb Z^d$. Cutoff and endpoint avoidance stabilize relevant label membership and its strict sign. At a persisting label, the identity

$$
 \frac{k}{n}=m+\left(\frac{T_n}{n}-a_*+\frac{w_ns}{n}
             -\frac{Q_n}{n}\theta\cdot y,\ \frac{Q_n}{n}y\right)
 \longrightarrow x(y)
\tag{92.13}
$$

uses $T_n/n\to a_*$ and $w_n/n\to0$. By support nonresonance a candidate is either exterior, and eventually unreachable by 92.4, or interior, and eventually reachable by that same theorem. At an interior label,

$$
 \frac1n\log\mu_n\{X=k\}
 =\frac1n\log C(n,k)+\mathbf b\cdot\frac{k}{n}
       -\frac1n\log Z_n(\mathbf b)
 \longrightarrow-I(x(y)).
\tag{92.14}
$$

For a negative $s$, $f_n/w_n\to-Ds>0$, while for a positive $s$, $-f_n/w_n\to Ds>0$, by (91.2). Each strictly positive limiting likelihood factor adds zero logarithmic rate. All physically reachable points of either strict sign have been included in the finite label list. An empty side set therefore makes its exact sign sum eventually zero, proving eventual equality of full and binned Bayes risks. If both sets are nonempty, each sign sum is positive eventually, and its rate after division by $w_n$ is the least $I$ among its finite set. The exact sign-min identity (91.2) chooses the smaller of the two sums, hence the larger of their exponents, proving the equality in (92.12).

For strictness, (92.5) gives $I\ge0$. Differentiability of $\Phi=\mathcal P$ at $\mathbf b$ gives, for $x\ne m$ and small $t>0$,

$$
 \begin{aligned}
 I(x)&\ge\Phi(\mathbf b)-\Phi(\mathbf b+t(x-m))
                   +t(x-m)\cdot x\\
     &=t|x-m|^2+o(t)>0.
 \end{aligned}
$$

In fact the maximizing slope in (92.5) must be $m$ by this argument, so $I(m)=0$. In (92.10), $x(y)=m$ exactly when $y=0$. Lemma 89.2 excludes a nonzero horizontal vector from the limiting linear lattice; therefore its affine coset contains at most one point with $y=0$. At least one of the two nonempty finite side sets contains no such point, and its minimum $I$ is strictly positive. This proves the final strict inequality. Limiting endpoints, a limiting tie at zero, and slopes on $\partial\mathcal K$ are excluded exactly as stated; (92.6) supplies no general lower boundary rate for them. $\square$

**命题 92.6 (Haar genericity at a fixed limiting linear lattice).** Fix any limiting linear lattice $\mathcal L\in\mathcal O$ from 89.2 and fixed $l,r,\rho>0$. For Haar-almost every affine phase in $\mathbb R^d/\mathcal L$, both nonresonance conditions of 92.5 hold, with a strict enclosing cutoff chosen as there. This is a statement about Haar phase; it asserts no equidistribution of the actual phases arising at a fixed prior.

*Proof.* First $m\in\operatorname{int}\mathcal K$. The first-probe law of (89.5) has $q(C)>0$ for every first-probe block and finite mean length. Hence

$$
 m=\sum_C\frac{q(C)L(C)}{\mathbb E_qL}\frac{X(C)}{L(C)}
$$

is a convex average of slopes in $\mathcal K$, with every displayed weight positive and total weight one. If $m$ belonged to a supporting hyperplane of $\mathcal K$, all these slopes would have to lie in that hyperplane, since their signed distances from it have one sign and weighted mean zero. The length-two slopes in 92.1 affinely span $\mathbb R^d$, a contradiction.

Let $H_0=\{x:\ell\cdot x=\ell\cdot m\}$, an affine hyperplane of dimension $d-1$. Its section $\mathcal K\cap H_0$ contains a relative neighborhood of $m$, and

$$
 \partial_{H_0}(\mathcal K\cap H_0)=H_0\cap\partial\mathcal K.
\tag{92.15}
$$

Indeed a point interior to $\mathcal K$ is relative interior in the section. Conversely, at a point of $H_0\cap\partial\mathcal K$ choose a nonzero supporting functional of $\mathcal K$. Its restriction to the tangent space of $H_0$ cannot vanish: otherwise its normal is parallel to $\ell$ and its supporting plane is $H_0$, which contains the interior point $m$. Its nonzero restriction supports the section properly, proving (92.15). The relative boundary of this compact convex body has $(d-1)$-dimensional Lebesgue measure zero. For example, contracting the body about a relative interior point places it in its relative interior; the boundary lies in the difference between the body and every such contraction, whose volumes tend to zero.

Represent Haar phase by Lebesgue-uniform $v$ in a fundamental parallelepiped for $\mathcal L$. For each integer lattice label, $s=-l,0,r$ restricts $v$ to one of three affine hyperplanes, all null. The map $y\mapsto m+\rho(-\theta\cdot y,y)$ is an affine isomorphism from $\mathbb R^{d-1}$ to $H_0$. Thus the $y$ for which $x(y)\in\partial\mathcal K$ form a null set by (92.15). Its product with the horizontal coordinate is null by Fubini, and translating by the fixed label preserves nullity. Taking the countable union over labels proves simultaneous avoidance of these events, even before imposing the finite cutoff. For each remaining phase a cutoff boundary can avoid the countable set of point heights as in 92.5. $\square$

**定理 92.7 (All-phase small- and large-finite-gap regimes).** Fix the physical graph, temperatures and $E,B,M$ above. There is $\gamma_0>0$ such that for every $0<\gamma<\gamma_0$ in (92.8), $\mathcal E_n=0$ for all sufficiently large $n$, uniformly over all bin phases and all threshold locations, including noncentral ones and all priors in $(0,1)$. There is $\Gamma<\infty$ such that for every fixed $\gamma>\Gamma$, all sufficiently large $n$ have strictly positive loss uniformly over the stated central thresholds and all phases. More precisely, there are positive constants $c,C$ such that

$$
 cK_nw_nn^{-d/2}e^{-CQ_n^2/n}
 \le\mathcal E_n\le
 CK_nw_nn^{-d/2}e^{-cQ_n^2/n}
\tag{92.16}
$$

for all sufficiently large $n$ in this large-gap regime. For each fixed $\gamma>\Gamma$, $Q_n^2/n\sim\gamma^{-2/(d-1)}n$, so these are upper and lower exponentials in $-n$ with strictly positive exponent constants. Neither regime requires endpoint or support nonresonance.

*Proof.* The field-norm separation in 91.7 supplies $c_{\rm sep}>0$ such that any two distinct reachable length-$n$ scores differ by at least $c_{\rm sep}n^{-(d-1)}$. Set $\gamma_0=c_{\rm sep}/(2B)$. For $\gamma<\gamma_0$, the threshold bin has width at most $2Bw_n<c_{\rm sep}n^{-(d-1)}$ eventually. It contains at most one actual score, irrespective of its location. Thus at most one strict likelihood sign occurs, and (91.2) gives exact zero. This proof uses neither centrality nor a distributional approximation.

For the large-gap assertion apply 91.3 at $q=Q_n$ to the fixed intervals $(-3E/4,-E/4)$ and $(E/4,3E/4)$. Every affine phase has an integer coefficient vector in each interval with $|y|\le R_E$, where $R_E$ is fixed independently of $\gamma$ and phase. Both intervals lie strictly inside the respective margins. The exact coordinates (92.9), centrality and bounded $s,y$ give

$$
 |k-nm|\le C_1Q_n+C_2\sqrt n
$$

for fixed constants independent of $\gamma$ and phase. Let $\eta>0$ be the radius of the exact saddle neighborhood in 91.6 where (91.9) holds. Choose $\Gamma$ large enough that $C_1\Gamma^{-1/(d-1)}<\eta/2$. For every fixed $\gamma>\Gamma$, both vectors have $|k/n-m|<\eta$ for all sufficiently large $n$. They are physically reachable, with masses at least $cn^{-d/2}\exp(-CQ_n^2/n)$ by (91.9), since $\sqrt n/Q_n\to0$. Each is separated from the threshold by at least $Ew_n/4$, so its strict signed likelihood magnitude is at least $cw_n$. Both sign sums in (91.2) have this lower bound, proving the left side of (92.16).

At any fixed finite $\gamma$, $w_n/h_n\to0$ for $h_n=n^{-(d-1)/2}$ and $d\ge2$. The upper bound of 91.5 therefore gives the right side of (92.16), without nonresonance. Finally (92.8) gives the asserted linear-in-$n$ scale of $Q_n^2/n$. These are sufficient small and large ranges; this theorem makes no claim of a single sharp critical $\gamma$ between them. $\square$

The exact supplied proof input for §92 is `/Users/macstudio/omega/research/crossdomain-open-anchor-01a1da1d/q61-finite-temperature-renewal-20261205/number-field-binning-saturation.txt`, SHA-256 `bc940c1db19cbb76322642cf9be4cae346379fca5ae96add0bb4dd05710e25a2`. Its four parts are expanded above using only the literal physical identities and the previously established §§89–91 estimates. This is a repo-derived continuation; the finite-conductor, entropy-duality and null-boundary arguments are supplied explicitly rather than assumed as new physical hypotheses. The local writing and intake skills were used without neighboring research, other agents, oracle calls or Lean. Earlier manuscript and atom bytes, authorship, source licenses and prior context versions are preserved. The new formalizable claims remain outstanding in the source ledger; no Lean verification, frozen coverage, universal Q6.1 claim or Q6.2 claim is asserted.

## 追加锚（本行以下为增补区）

## 93. Threshold and bin-end resonance at finite score separation

This append starts at `30a7573dcdc7ab65bea7c1206b8185429f049c3f`, after §92. Retain the literal two-state real-number-field witness of §89 and the coefficient entropy of §92. The number field has degree $d\ge2$, its specified real embedding and rational basis $\ell=(1,\theta_2,\ldots,\theta_d)$ with $0<\theta_j<1$; it need not be totally real. Bob is complete on $0,1$, including loops. Alice has the same $2d+1$ distinct idle, shift and probe loops, with move matrices (89.1) and probe $p_i$ having row $i$ constantly $-32$ and the other row constantly $1$. The physical recurrence starts at $A(\varepsilon)=(0,0)$ and ends with $W(w)=\min_k A(w)_k=\ell\cdot X(w)$: both original Bob endpoints are free, the minimum precedes temperature weighting, and each original Alice word is counted once. All following assertions concern this witness and preserve these endpoint conventions.

Fix finite $\beta_0<\beta_1$ and retain the Chernoff tilt $b_*$, $u=b_*-\beta_0$, $v=\beta_1-b_*$, $D=u+v$, $\mathbf b=b_*\ell$, $m=\nabla\mathcal P(\mathbf b)$, $a_*=\ell\cdot m$, the tilted law $\mu_n$, and the exact prior-dependent $T_n,K_n$ of (91.1). Write $\mathcal E_n=R_{\rm bin}-R_{\rm full}$. Assume the central threshold $|T_n-na_*|\le M\sqrt n$ and the half-open crossing bin $\mathcal B_n=[T_n-l_nw_n,T_n+r_nw_n)$ with $0<E\le l_n,r_n\le B<\infty$. At positive finite separation take

$$
 w_nn^{d-1}\longrightarrow\gamma\in(0,\infty),\qquad
 Q_n=w_n^{-1/(d-1)},\qquad Q_n/n\longrightarrow\rho=\gamma^{-1/(d-1)}.
\tag{93.1}
$$

Use the affine coordinates

$$
 s_n=\frac{\ell\cdot k-T_n}{w_n},\qquad
 y_n=\frac{k_\perp-nm_\perp}{Q_n},\qquad
 x(y)=m+\rho(-\theta\cdot y,y).
\tag{93.2}
$$

Pass to a subsequence where the affine lattices converge by bases and shifts and $l_n\to l$, $r_n\to r$. As in 92.5, the physical $O(n)$ coefficient bound confines all reachable candidates in the bounded horizontal strip to a fixed vertical cutoff; take that cutoff strictly enclosing the section $x(y)\in\mathcal K$ and avoiding limiting heights. Convergent bases and bounded shifts give one fixed finite set of integer labels containing every candidate that can enter the bin. For each such label write $(s,y)$ for its limit. Identity (92.13) gives $k_n/n\to x(y)$. Here $\mathcal K$ and $h$ are exactly the attainable convex body and entropy of (92.2)–(92.6), and

$$
 I(x)=\Phi(\mathbf b)-\mathbf b\cdot x-h(x),\qquad x\in\mathcal K.
\tag{93.3}
$$

In particular $I\ge0$, with its unique zero on this slice at $m$, as proved in 92.5.

**定理 93.1 (Finite-label status and the extended resonance exponent).** First assume that every candidate with limiting $s\in[-l,r]$ has $x(y)$ either in $\operatorname{int}\mathcal K$ or outside $\mathcal K$. Refine the subsequence so that each label has one constant exact finite-$n$ status: outside the half-open bin; exactly tied at $T_n$; inside the bin with $s_n<0$; or inside the bin with $s_n>0$. The last two statuses are called active on their respective sides. For every active label refine further so that the extended limit

$$
 \lambda(s,y)=\lim_{n\to\infty}-\frac1n\log|s_n|\in[0,\infty]
\tag{93.4}
$$

exists. It is zero whenever $s\ne0$. These refinements always exist and require no tuning assumption on the actual priors or bins. Let $D_-$ and $D_+$ be the active negative and positive labels, respectively, whose limiting slopes are interior to $\mathcal K$.

If either $D_-$ or $D_+$ is empty, then $\mathcal E_n=0$ for all sufficiently large $n$ on this subsequence. If both are nonempty, then $\mathcal E_n>0$ eventually and

$$
 -\lim_{n\to\infty}\frac1n\log\frac{\mathcal E_n}{K_nw_n}
 =\max\left\{
       \min_{(s,y)\in D_-}\bigl[I(x(y))+\lambda(s,y)\bigr],
       \min_{(s,y)\in D_+}\bigl[I(x(y))+\lambda(s,y)\bigr]
       \right\}.
\tag{93.5}
$$

The value $+\infty$ in (93.5) allows positive loss with superexponential decay relative to $K_nw_n$. An exact tie contributes zero. At a limiting bin endpoint, membership is decided by the actual inequalities $-l_n\le s_n<r_n$, not by a replacement inequality for its limit.

*Proof.* There are finitely many labels and four statuses, so successive subsequence extraction stabilizes them all. On an active label $0<|s_n|\le B$. The sequence in (93.4) is bounded below by $-\log B/n$, so its extended accumulation points belong to $[0,\infty]$; compactness of this extended interval gives a common further subsequence for all finitely many active labels. If $s\ne0$, then $|s_n|\to|s|>0$, giving $\lambda=0$.

Exterior slopes are eventually unreachable by 92.4. Every interior integer label is eventually reachable, and (92.6) together with the tilted partition limit gives

$$
 \lim_n\frac1n\log\mu_n\{X=k_n\}=-I(x(y)).
\tag{93.6}
$$

At an active label the exact likelihood difference is
$f_n=e^{-uw_ns_n}-e^{vw_ns_n}$. For $F(t)=e^{-ut}-e^{vt}$, $F(0)=0$ and $F'(t)=-D+O(w_n)$ uniformly for $|t|\le Bw_n$. The mean value theorem therefore gives the relative estimate

$$
 \frac{|f_n|}{w_n}=(D+O(w_n))|s_n|.
\tag{93.7}
$$

Its error is relative even when $|s_n|$ is exponentially or superexponentially small. Combining (93.6) and (93.7), each active interior term $\mu_n\{X=k_n\}|f_n|/w_n$ has extended logarithmic rate $I(x(y))+\lambda(s,y)$. A finite sum of positive terms has the minimum of their extended rates, including the case that all rates are infinite. The exact sign-min identity (91.2) takes the smaller of the negative-side and positive-side sums, hence the maximum of these two rates. Inactive labels contribute zero and exterior labels eventually have zero mass. Consequently an empty side gives eventual exact zero, whereas two nonempty sides give eventual positivity and (93.5). $\square$

**命题 93.2 (Support-boundary squeeze).** Permit limiting slopes on $\partial\mathcal K$, and keep the same finite-label status and extended-rate refinement. Let $A_\pm$ consist of all active labels on the indicated side with $x(y)\in\mathcal K$, and let $D_\pm\subset A_\pm$ retain only those with interior slopes. With an empty minimum defined as $+\infty$, put

$$
 \begin{aligned}
 L&=\max\left\{\min_{A_-}(I+\lambda),\ \min_{A_+}(I+\lambda)\right\},\\
 U&=\max\left\{\min_{D_-}(I+\lambda),\ \min_{D_+}(I+\lambda)\right\},\\
 q_n&=-\frac1n\log\frac{\mathcal E_n}{K_nw_n},\qquad -\log0=+\infty.
 \end{aligned}
\tag{93.8}
$$

Then

$$
 L\le\liminf_n q_n\le\limsup_n q_n\le U.
\tag{93.9}
$$

Thus equality $L=U$ gives an exact extended exponent even in the presence of support-boundary labels. If on one side every potentially contributing label is inactive or exterior, then positive loss is impossible there for all sufficiently large $n$.

*Proof.* For a boundary label 92.4 supplies the upper entropy estimate
$\limsup n^{-1}\log C(n,k_n)\le h(x(y))$, allowing zero counts. Tilting and (93.7) bound its contribution from above with lower decay exponent at least $I(x(y))+\lambda(s,y)$. The same upper bound holds for interior labels by (93.6). Sum over the finite set $A_\pm$ and discard the eventually unreachable exterior labels. Each side sum consequently has lower limiting decay exponent at least its $A_\pm$ minimum. Applying (91.2) gives the lower bound $L$ in (93.9).

For the opposite bound, every interior label is eventually reachable and has exactly the rate in 93.1. Each full sign sum is at least the sum over $D_\pm$, so its upper limiting exponent is at most the corresponding interior minimum. The maximum of these two upper bounds gives $U$. If an interior set is empty this assertion simply uses the bound $+\infty$. When there are no active nonexterior labels on a side, its sign sum is eventually zero exactly. No lower entropy estimate on arbitrary boundary layers is assumed. $\square$

**定理 93.3 (Tuned physical priors with identical limiting geometry).** For every sufficiently large fixed finite $\gamma$ there exist a physical subsequence, a limiting linear lattice and positive fixed margins $l,r$ such that priors in a fixed compact subinterval of $(0,1)$ realize, at those same limiting lattice, margins and coefficient slopes, the normalized loss exponents

$$
 \max\{\tau,I_+\}\quad\text{for every }\tau\in[0,\infty],
 \qquad 0<I_+<\infty.
\tag{93.10}
$$

For $\tau=\infty$ the loss is nonzero and superexponentially small relative to $K_nw_n$. An exact tie of the chosen central score instead gives eventual zero loss at the same limiting geometry.

*Proof.* Set $w_n=\gamma n^{-(d-1)}$. Choose a nearest integer vector $k_n^0$ to $nm$ and its actual score $x_n^0=\ell\cdot k_n^0$. Theorem 89.1 gives
$\mu_n\{X=k_n^0\}\sim n^{-d/2}g_H(0)$, so this is physically attained for every large $n$ and has exponential rate zero. Take the exact threshold

$$
 T_n=x_n^0+\epsilon_nw_n,\qquad \epsilon_n>0,\quad\epsilon_n\to0.
\tag{93.11}
$$

The unique prior producing it is determined by

$$
 \frac{p_n}{1-p_n}
 =\exp(DT_n)\frac{Z_n(\beta_0)}{Z_n(\beta_1)}.
\tag{93.12}
$$

Since $x_n^0-na_*=O(1)$ and $P(\beta_1)-P(\beta_0)=Da_*$, the positive pole coefficients in (89.2) keep these odds bounded above and away from zero. Thus all these priors, including the exact-tie choice $\epsilon_n=0$, stay in a fixed compact subinterval of $(0,1)$.

At threshold $x_n^0$ the central point is $(0,(k_{n,\perp}^0-nm_\perp)/Q_n)\to(0,0)$. By 89.2 pass to convergent bases, representing the affine lattice as its linear lattice translated by this central point. Its limit is a linear lattice $\mathcal L$. Replacing the threshold by (93.11) translates the horizontal coordinate by $-\epsilon_n$, so every choice $\epsilon_n\to0$ has the same limit. There is no nonzero vertical vector in $\mathcal L$, hence its origin is the unique point with $s=0$.

For this fixed $\gamma$, the physical coefficient bound gives a finite support cutoff and a finite candidate list in $-1\le s\le3$. Choose $l\in(0,1)$ so small that no limiting negative point in this cutoff lies in $[-l,0)$, and avoid equality at $-l$. Then the central point, with $s_n=-\epsilon_n$, is the sole negative contributor for all large $n$. For $\epsilon_n=0$ it is exactly tied and there is no negative contribution, proving eventual zero in the tie case.

We next prove that the right side has a fixed finite positive exponent without assuming that every right candidate avoids $\partial\mathcal K$. First apply the uniform covering of 91.3, at threshold $x_n^0$, to the interval $(1,2)$. It supplies a point with $|y_n|$ bounded by a constant depending only on the field-lattice family and that interval, uniformly over affine translations and independently of $\gamma$. Pass to a further subsequence to fix its lattice label. Its limit has $s\in[1,2]$ and bounded $|y|$. Retain this very label for every $\epsilon_n\to0$. Choose $r\in(2,3)$ avoiding the first coordinates of the finitely many limiting points in the support cutoff. The covering label stays strictly on the right and inside the bin.

For small $\rho=\gamma^{-1/(d-1)}$, the covering label has limiting slope in an interior neighborhood of $m$. Its saddle lower bound (91.9) gives a right contribution with exponential rate at most $C\rho^2$, with $C$ independent of large $\gamma$. The Gaussian upper point bound (89.3), and $|k_n-nm|\ge Q_n|y_n|$, give decay rate at least $c\rho^2R^2$ for every candidate with $|y_n|>R$. Choose a fixed large $R$, independently of $\gamma$, with $cR^2>2C$, also enclosing the covering label. For each fixed $\gamma$, all reachable points in the bin lie in a fixed bounded rectangle, since $Q_n/n\to\rho>0$. The common systole bounds their number uniformly in $n$. Summing their Gaussian upper bounds therefore retains a rate strictly greater than $2C\rho^2$ outside this cutoff; multiplication by $|f_n|/w_n\le C'$ changes no rate.

Only after choosing this $R$ take $\gamma$ sufficiently large that every $x(y)$ with $|y|\le R+1$ is interior to $\mathcal K$, using $m\in\operatorname{int}\mathcal K$ from 92.6. Perturb the cutoff radius within this extra unit to avoid limiting heights. The finitely many positive labels inside it are then eventually reachable, have nonzero limiting $s$, and have the entropy rates (93.6). Their least rate $I_+$ is the full right-side exponent, since it is at most $C\rho^2$ whereas omitted labels decay strictly faster. No positive point of the linear lattice can have $y=0$: that would be a nonzero horizontal vector, excluded by 89.2. Thus none has $x(y)=m$, and the unique-zero property of $I$ gives $I_+>0$. It is finite by the covering label. All choices of $l,r,I_+$ depend only on the fixed $\gamma$ and chosen subsequence, and are independent of the vanishing threshold perturbation.

For $0<\tau<\infty$ set $\epsilon_n=e^{-\tau n}$; for $\tau=0$ set $\epsilon_n=1/n$; and for $\tau=\infty$ set $\epsilon_n=e^{-n^2}$. The sole negative atom has mass of rate zero, and (93.7) gives its divided likelihood factor the rate $\tau$. The right sum has rate $I_+$ as just proved. The exact sign-min identity yields (93.10), with positive loss for every nonzero perturbation. The same lattice, margins and limiting slopes also hold for the exact tie. Consequently the unweighted limiting lattice alone cannot determine the loss at threshold resonance. $\square$

**定理 93.4 (One fixed prior and algebraic leading threshold).** Now fix the two temperatures and a single $p\in(0,1)$, independent of $n$. Define the exact log partition remainders by

$$
 \delta_{i,n}=\log Z_n(\beta_i)-nP(\beta_i)-\log c(\beta_i),
 \qquad i=0,1.
$$

The pole estimate gives

$$
 \begin{aligned}
 T_n&=na_*+t_*+e_n,\\
 t_*&=\frac{\log(c(\beta_1)/c(\beta_0))+\log(p/(1-p))}{D},\\
 e_n&=\frac{\delta_{1,n}-\delta_{0,n}}D=O(e^{-cn})
 \end{aligned}
\tag{93.13}
$$

for some $c>0$. Suppose both $a_*$ and $t_*$ are algebraic. There are constants $C,c_0>0$, independent of $n$ and the active physical label, such that whenever its score $W_n$ fails the nominal equality $W_n=na_*+t_*$,

$$
 |W_n-T_n|\ge c_0n^{-C}
\tag{93.14}
$$

for all sufficiently large $n$. Thus every such active label has $\lambda=0$ in the finite-separation regime (93.1), even if $a_*,t_*$ lie in a larger algebraic field than the physical one.

If either $a_*$ or $t_*$ is outside the physical field, nominal equality is possible for at most one integer $n$. If both are in that field, let $\alpha=\operatorname{coeff}(a_*)$, $\zeta=\operatorname{coeff}(t_*)\in\mathbb Q^d$ in the fixed physical basis, and choose a common positive denominator $q$. A nominal hit of the coefficient lattice exists exactly when

$$
 n(q\alpha)+q\zeta\equiv0\pmod q
 \quad\text{coordinatewise}.
\tag{93.15}
$$

On every satisfying residue class its unique candidate is $k_n=n\alpha+\zeta$. If $\alpha\in\operatorname{int}\mathcal K$, it is physically attained for all sufficiently large $n$ in that class. There $W_n-T_n=-e_n$: a nonzero $e_n$ decides its strict side by the sign of $-e_n$, and its additional threshold-distance rate is the extended log rate of $|e_n|$, after the subsequence refinement of 93.1 if needed. If $e_n=0$, the label is exactly tied and contributes zero.

*Proof.* Formula (93.13) follows by substituting the two exact log partition expansions into (91.1); their errors are exponentially small in absolute value. Put the physical field and $a_*,t_*$ in one finite number field $F$, and choose a fixed positive integer denominator $L$ making every physical basis element and both parameters integral after multiplication by $L$. If $\Delta_n=W_n-na_*-t_*\ne0$, then $L\Delta_n$ is a nonzero algebraic integer. Its norm is a nonzero rational integer and has absolute value at least one. The physical coefficient bound $|X|=O(n)$ makes every other conjugate of $L\Delta_n$ of size at most $C_1n$. Hence, in the specified real embedding,

$$
 |\Delta_n|\ge c_1n^{-([F:\mathbb Q]-1)}.
\tag{93.16}
$$

The exponentially small $e_n$ is eventually at most half this bound. Since $W_n-T_n=\Delta_n-e_n$, (93.14) follows with uniform constants. Dividing by the polynomial width $w_n\sim\gamma n^{-(d-1)}$ preserves zero logarithmic rate for an active label: its $|s_n|$ is bounded above and bounded below by a power of $n$.

If nominal equality held at two distinct integers $n_1,n_2$, subtracting the two scores would give $(n_1-n_2)a_*$ in the physical field, hence $a_*$ in it; either equality would then put $t_*$ there too. This proves the outside-field assertion. Within the field, uniqueness of basis coordinates makes the nominal coefficient vector exactly $n\alpha+\zeta$. Integrality is precisely (93.15). Its limiting slope is $\alpha$, so 92.4 proves eventual physical attainment on each satisfying class when $\alpha$ is interior. At a nominal hit (93.13) gives the stated side and tie alternatives. Since $e_n/w_n\to0$, every sufficiently large such hit lies in the bin, and for nonzero $e_n$,

$$
 -\frac1n\log\left|\frac{W_n-T_n}{w_n}\right|
 =-\frac1n\log|e_n|+\frac1n\log w_n.
\tag{93.17}
$$

The final summand tends to zero. Thus any positive extra rate at these algebraic nominal hits comes from the exact partition remainders; existence of a rate without refinement, a particular nonzero tail, or a particular sign is not assumed. $\square$

**命题 93.5 (A genuinely fixed-prior nominal resonance construction).** The algebraic hypotheses and infinitely many interior physical nominal hits of 93.4 can be realized with both temperatures and one prior fixed independently of $n$.

*Proof.* Choose an initial finite scalar $\beta$. Its vector mean $\nabla\mathcal P(\beta\ell)$ is interior to $\mathcal K$ by 92.6. Choose an interior rational coefficient slope $x_0$ sufficiently close to this mean and put $a_*=\ell\cdot x_0$, an element of the physical number field. Strict positivity and continuity of $P''$ make $P'$ locally invertible. Thus this closeness can ensure a nearby $b_*$ with $P'(b_*)=a_*$. The strictly convex function

$$
 G(b)=P(b)-a_*b
$$

has a strict local minimum at $b_*$. Take one level just above $G(b_*)$, small enough that it has one solution $\beta_0<b_*$ and one solution $\beta_1>b_*$ in this neighborhood. Equality of their levels gives

$$
 \frac{P(\beta_1)-P(\beta_0)}{\beta_1-\beta_0}=a_*.
\tag{93.18}
$$

These are two fixed finite temperatures whose Chernoff tilt is this $b_*$. Choose the single fixed prior by

$$
 \frac p{1-p}=\frac{c(\beta_0)}{c(\beta_1)},\qquad
 p=\frac{c(\beta_0)}{c(\beta_0)+c(\beta_1)}\in(0,1).
\tag{93.19}
$$

Its $t_*$ in (93.13) is exactly zero. If $q$ clears the coordinates of $x_0$, every sufficiently large multiple of $q$ has the integer vector $nx_0$, and the interior coefficient theorem 92.4 makes $na_*=\ell\cdot(nx_0)$ an actual score at that length. Thus the temperatures and prior remain fixed throughout an infinite nominally resonant subsequence. The actual threshold is still $na_*+e_n$; its sign, exact ties and nonzero decay depend on the partition tails as in 93.4. This construction establishes fixed-prior nominal resonance and does not prescribe an arbitrary rate for those tails. $\square$

The exact supplied proof input for §93 is `/Users/macstudio/omega/research/crossdomain-open-anchor-01a1da1d/q61-finite-temperature-renewal-20261205/number-field-binning-resonance.txt`, SHA-256 `9c846a6a77b94241dfb71d105841618934055a9fdcf71dd33af5d75f77951ed1`. Its part 1 supplies 93.1–93.2, part 2 supplies 93.3, and part 3 supplies 93.4–93.5. This repo-derived append uses the established physical identities and estimates of §§89–92 under the exact hypotheses above. The local Theory writing and intake skills were used directly, without surrounding research, other agents, oracle calls or Lean. Existing manuscript bytes, atom identities, authorship, source licenses and all old context versions are retained. The new formalizable claims remain outstanding; no frozen coverage, formal verification, universal Q6.1 conclusion or Q6.2 conclusion is asserted.

## 追加锚（本行以下为增补区）

## 94. A fixed-prior physical resonance with an explicit secondary pole

This append starts at `badead4bf4f52d3fe5f8e3f5f091a8241c3847d9`, after §93. For every fixed degree-$d$ number field $K$, $d\ge2$, with the specified real embedding and rational basis $\ell=(1,\theta_2,\ldots,\theta_d)$ of §89, use precisely its two-state physical witness; total reality is not required. The following finite product changes Alice's graph, retains the original Bob graph and its free endpoints, and strengthens the nominal fixed-prior resonance of 93.5 by constructing a nonzero exponential threshold remainder and the resulting loss prefactor. The proof input is exactly `/Users/macstudio/omega/research/crossdomain-open-anchor-01a1da1d/q61-finite-temperature-renewal-20261205/fixed-prior-explicit-pole-resonance.txt`, SHA-256 `3862dc677282ee9957400595bb38f7cf796e8480c90c8934fc7d32b7c0a92684`. All notation with a tilde refers to this new physical product, rather than changing the original ensemble in §§89–93.

**命题 94.1 (Primitive physical product, boundary conditions and both spectral coefficients).** Fix any compact interval $B\subset\mathbb R$ of finite temperatures with nonempty interior. Alice's original single vertex has the $2d+1$ distinct moves and probes of §89. Add an auxiliary vertex $i\in\{0,1\}$, with $M$ distinct zero-cost loops at $0$, $M+1$ distinct zero-cost loops at $1$, and one edge of cost $-1$ in each direction between them. An actual Alice edge is a pair of an original move or probe and an auxiliary edge, and its payoff against every original Bob edge is the sum of their two payoffs. Alice starts at the product vertex with auxiliary coordinate $0$ and has free terminal auxiliary vertex. Bob is still the complete directed graph on $\{0,1\}$, including both loops, with both initial and terminal Bob vertices free as in §89. Every legal Alice path is counted once, including the distinct auxiliary loop choices.

For every positive integer $M$ both physical graphs are primitive and all payoffs are finite elements of $K$. If $j(a)$ is the number of auxiliary transitions in a length-$n$ auxiliary path $a$, the actual offline minimum and its unique coefficient vector are

$$
 \widetilde W(w,a)=W(w)-j(a),\qquad
 \widetilde X(w,a)=X(w)-j(a)e_1\in\mathbb Z^d,
 \qquad |\widetilde X(w,a)|\le Cn.
\tag{94.1}
$$

Put $t_\beta=e^{-\beta}$, $s_\beta=\sqrt{1/4+t_\beta^2}$ and

$$
 \begin{aligned}
 A_\beta&=\begin{pmatrix}M&t_\beta\\t_\beta&M+1\end{pmatrix},\qquad
 \lambda_\pm(\beta)=M+\tfrac12\pm s_\beta,\\
 a_+(\beta)&=v_0(v_0+v_1)=\frac{s_\beta-1/2+t_\beta}{2s_\beta}>0,\\
 a_-(\beta)&=v_1(v_1-v_0)=\frac{s_\beta+1/2-t_\beta}{2s_\beta}>0,
 \end{aligned}
\tag{94.2}
$$

where $(v_0,v_1)$ is the positive unit Perron eigenvector. With the specified initial vertex and free terminal vertex, the exact auxiliary and product partitions are

$$
 \begin{aligned}
 U_n(\beta)&=e_0^{\mathsf T}A_\beta^n\mathbf1
       =a_+(\beta)\lambda_+(\beta)^n+a_-(\beta)\lambda_-(\beta)^n,\\
 \widetilde Z_n(\beta)&=Z_n(\beta)U_n(\beta),\\
 \widetilde P(\beta)&=P(\beta)+\log\lambda_+(\beta),\qquad
 \widetilde c(\beta)=c(\beta)a_+(\beta).
 \end{aligned}
\tag{94.3}
$$

There are $\sigma<1$ and an integer $M_0$ such that, for every fixed integer $M\ge M_0$, uniformly for $\beta\in B$,

$$
 0<\sigma<r_\beta:=\frac{\lambda_-(\beta)}{\lambda_+(\beta)}<1,
 \qquad d_\beta:=\frac{a_-(\beta)}{a_+(\beta)}>0,
\tag{94.4}
$$

$r_\beta$ is strictly increasing in $\beta$, and

$$
 \widetilde Z_n(\beta)
 =\widetilde c(\beta)e^{n\widetilde P(\beta)}
     \bigl[1+d_\beta r_\beta^n+O(\sigma^n)\bigr].
\tag{94.5}
$$

*Proof.* Pairing an arbitrary original word with a legal auxiliary path from $0$ is a bijection onto legal product Alice paths. Its auxiliary cost is independent of the Bob walk, so it can be taken outside the literal minimum over the original free-endpoint Bob paths. This proves (94.1), including ties. The coefficient bound follows from $|X(w)|\le C_0n$ and $0\le j(a)\le n$. The Alice adjacency is $(2d+1)\left(\begin{smallmatrix}M&1\\1&M+1\end{smallmatrix}\right)$, whose entries are positive; Bob's adjacency is unchanged and positive. Thus both graphs are primitive. This is an actual finite physical graph product, with the minimum performed before introducing any Gibbs parameter.

The symmetric matrix $A_\beta$ has eigenvalues (94.2). Its positive Perron vector satisfies $v_1/v_0=(s_\beta+1/2)/t_\beta>1$, and the other unit eigenvector is $(v_1,-v_0)$. Taking their two spectral projections between $e_0$ and $\mathbf1$ gives exactly the two positive coefficients in (94.2), hence (94.3). In particular the secondary coefficient is present with these boundary conditions.

Theorem 89.1 supplies, on a complex neighborhood of every finite real $\beta$, the original partition with exponentially small relative error. A finite cover of $B$ gives a common $0<\sigma<1$ and the exact real remainders

$$
 \eta_n(\beta):=\frac{Z_n(\beta)}{c(\beta)e^{nP(\beta)}}-1,
 \qquad \sup_{\beta\in B}|\eta_n(\beta)|=O(\sigma^n).
\tag{94.6}
$$

Taking $M$ large makes $\lambda_->0$ and $r_\beta\to1$ uniformly on $B$, so (94.4) follows. For $A=M+1/2$ one has $s_\beta'=-t_\beta^2/s_\beta<0$ and $r_\beta'=-2A s_\beta'/(A+s_\beta)^2>0$. Finally the exact normalized product partition is $(1+\eta_n(\beta))(1+d_\beta r_\beta^n)$. Its extra term $\eta_n(\beta)(1+d_\beta r_\beta^n)$ is $O(\sigma^n)$ uniformly on $B$, proving (94.5). $\square$

**定理 94.2 (One fixed prior and the exact secondary threshold remainder).** Fix $B,M$ as in 94.1 and any two fixed temperatures $\beta_0<\beta_1$ in $B$. Write $D=\beta_1-\beta_0$ and set, once and for all,

$$
 \frac p{1-p}=\frac{\widetilde c(\beta_0)}{\widetilde c(\beta_1)},
 \qquad p=\frac{\widetilde c(\beta_0)}
                  {\widetilde c(\beta_0)+\widetilde c(\beta_1)}\in(0,1),
 \qquad
 a_* =\frac{\widetilde P(\beta_1)-\widetilde P(\beta_0)}D.
\tag{94.7}
$$

For this prior on $\beta_0$, the exact likelihood threshold is $T_n=na_*+e_n$, where, writing $r_i=r_{\beta_i}$ and $d_i=d_{\beta_i}$,

$$
 \begin{aligned}
 e_n={1\over D}\bigl[&\log(1+d_1r_1^n)-\log(1+d_0r_0^n)\\
                    &+\log(1+\eta_n(\beta_1))-\log(1+\eta_n(\beta_0))\bigr],\\
 e_n&=\frac{d_1}{D}r_1^n
        +O\bigl(r_1^{2n}+r_0^n+\sigma^n\bigr)
      \sim\frac{d_1}{D}r_1^n>0.
 \end{aligned}
\tag{94.8}
$$

In particular $\tau=-\log r_1>0$ is the exact exponential threshold-distance rate; the temperatures, graph and prior in this statement are independent of $n$.

*Proof.* Insert the exact product factorization following (94.6) into
$DT_n=\log\widetilde Z_n(\beta_1)-\log\widetilde Z_n(\beta_0)+\log(p/(1-p))$. The leading coefficients cancel by (94.7), giving the exact first line of (94.8); all logarithms have positive real arguments. Expanding each logarithm gives the displayed error for this fixed pair, with constants allowed to depend on $D$. Strict monotonicity gives $0<\sigma<r_0<r_1<1$. Thus $r_0^n$, $\sigma^n$ and the log-square term $r_1^{2n}$ are all $o(r_1^n)$. The positive coefficient $d_1/D$ proves eventual strict positivity, not merely an unspecified exponentially small bound. $\square$

**定理 94.3 (Full ambient coefficient lattice and direct product torus LLT).** For every $n\ge2$, differences of actual length-$n$ product coefficient vectors generate $\mathbb Z^d$. Consequently inversion uses the full torus $\mathbb R^d/(2\pi\mathbb Z^d)$ with lattice covolume one. At a vector parameter $\mathbf b$ near any scalar point $\beta\ell$, $\beta\in B$, the product vector pressure and leading coefficient are

$$
 G(\mathbf b)=\mathcal P(\mathbf b)+\log\lambda_+(b_1),\qquad
 \widetilde c(\mathbf b)=c(\mathbf b)a_+(b_1),\qquad
 \widetilde Z_n(\mathbf b)=Z_n(\mathbf b)e_0^{\mathsf T}A_{b_1}^n\mathbf1.
\tag{94.9}
$$

Here $\widetilde c(\beta\ell)=\widetilde c(\beta)$, $G(\beta\ell)=\widetilde P(\beta)$, and $b_1=\beta$ on that scalar line. On a sufficiently small closed real ball $U$ about the scalar point, $G,\widetilde c$ are analytic, $\widetilde c>0$, and $H(\mathbf b')=\nabla^2G(\mathbf b')>0$. Uniformly for $\mathbf b'\in U$, with $m(\mathbf b')=\nabla G(\mathbf b')$ and the product tilted physical law $\widetilde\mu_{n,\mathbf b'}$,

$$
 \sup_{\mathbf b'\in U}\sup_{k\in\mathbb Z^d}
 \left|n^{d/2}\widetilde\mu_{n,\mathbf b'}\{\widetilde X=k\}
 -g_{H(\mathbf b')}\left(\frac{k-nm(\mathbf b')}{\sqrt n}\right)\right|
 \longrightarrow0,
 \qquad g_H(z)=\frac{e^{-z^{\mathsf T}H^{-1}z/2}}{(2\pi)^{d/2}\sqrt{\det H}}.
\tag{94.10}
$$

Fix $\mathbf b$ in the interior of a suitably smaller such ball and put $m=\nabla G(\mathbf b)$. For every $x$ in a sufficiently small closed neighborhood $V$ of $m$, let $\mathbf b(x)$ be the unique nearby solution of $\nabla G(\mathbf b(x))=x$, and define

$$
 I_{\mathbf b}(x)=G(\mathbf b)-G(\mathbf b(x))
                         +(\mathbf b(x)-\mathbf b)\cdot x,
 \qquad 0\le I_{\mathbf b}(x)\le C|x-m|^2.
\tag{94.11}
$$

Uniformly for every ambient integer vector $k$ with $k/n\in V$,

$$
 \begin{aligned}
 \widetilde\mu_{n,\mathbf b}\{\widetilde X=k\}
 &=C_{k/n}\,n^{-d/2}e^{-nI_{\mathbf b}(k/n)}(1+o(1)),\\
 C_x&=\frac{\widetilde c(\mathbf b(x))}{\widetilde c(\mathbf b)}
                      g_{H(\mathbf b(x))}(0)>0,\\
 \widetilde\mu_{n,\mathbf b}\{\widetilde X=k\}
 &\ge c\,n^{-d/2}e^{-nI_{\mathbf b}(k/n)}
 \quad\hbox{for all sufficiently large }n.
 \end{aligned}
\tag{94.12}
$$

In particular every such integer vector is physically attained. For every fixed rational $x\in V$, the first line holds at $k=nx$ along all sufficiently large $n$ for which $nx\in\mathbb Z^d$, with the full constant $C_x$.

*Proof.* Fix one auxiliary zero-cost loop at vertex $0$ and use its all-loop path for every compared word. The original length-two probe-ended blocks idle $p_1$, $M_j^+p_1$, $M_j^-p_1$ have coefficient vectors $-32e_1$, $-32e_1+e_j$, $-33e_1+e_j$. Append the same $n-2$ probes to each. The exact reset additivity (89.4) preserves their differences $e_j,-e_1+e_j$, which generate $\mathbb Z^d$. These are legal product paths from the required auxiliary start. This proves the ambient-lattice assertion at every $n\ge2$, without assuming attainability of any additional integer vector.

Equation (94.1) factors the vector partition exactly as in (94.9). The two auxiliary eigenvalues are distinct and analytic on a sufficiently small complex neighborhood of each real parameter; the real dominant coefficient is positive, and the other eigenvalue has strictly smaller modulus there after shrinking. Multiplying the two local analytic partition expansions gives
$\widetilde Z_n(\mathbf b')=\widetilde c(\mathbf b')e^{nG(\mathbf b')}(1+O(\zeta^n))$ uniformly on a complex neighborhood, for some $\zeta<1$. The function $\log\lambda_+(b_1)$ is convex on the real line: it is the limit of the convex functions $n^{-1}\log U_n(b_1)$. Its full vector Hessian is therefore positive semidefinite. The original Hessian is positive definite on a small real ball by 89.1, hence so is $H$; shrinking to $U$ makes its eigenvalues uniformly bounded away from zero.

For completeness the coefficient local limit follows directly from torus inversion. The normalized characteristic function is the product of the original coefficient characteristic function and $U_n(b_1'+it_1)/U_n(b_1')$. The latter has modulus at most one, since its real path weights are positive. Thus the original uniform exponential Fourier decay from 89.1 persists everywhere outside a fixed neighborhood of zero on the full coefficient torus. Near zero the analytic product expansion gives the centered characteristic function

$$
 \widetilde\varphi_{n,\mathbf b'}(t)
 =\frac{\widetilde c(\mathbf b'+it)}{\widetilde c(\mathbf b')}
   e^{n[G(\mathbf b'+it)-G(\mathbf b')-it\cdot m(\mathbf b')]}
       +O(\zeta_0^n),\qquad
 |\widetilde\varphi_{n,\mathbf b'}(t)|\le Ce^{-cn|t|^2}+C\zeta_0^n
\tag{94.13}
$$

uniformly on $U$, with $\zeta_0<1$. Taylor expansion has uniformly bounded cubic remainder and quadratic part $-t^{\mathsf T}H(\mathbf b')t/2$. Extend $\widetilde\varphi_{n,\mathbf b'}(z/\sqrt n)$ by zero from the rescaled torus. On bounded $z$-sets it converges uniformly in $\mathbf b'$ to $e^{-z^{\mathsf T}H(\mathbf b')z/2}$. The Gaussian bound controls the remaining near-zero tail; the integrated near-zero error and outside-neighborhood contribution are $O(n^{d/2}\zeta_i^n)$. Splitting the integral into a bounded set, its Gaussian tail and these exponential errors proves uniform $L^1$ convergence. In

$$
 \widetilde\mu_{n,\mathbf b'}\{\widetilde X=k\}
  =(2\pi)^{-d}\int_{[-\pi,\pi]^d}
       e^{-it\cdot(k-nm(\mathbf b'))}\widetilde\varphi_{n,\mathbf b'}(t)\,dt,
\tag{94.14}
$$

the remaining phase has modulus one. Rescaling proves (94.10), including the exact-center constant $g_{H(\mathbf b')}(0)$ whenever $k=nm(\mathbf b')$ is integral. No proper sublattice, multiplicity or additional covolume factor enters this inversion.

The inverse function theorem produces $\mathbf b(x)$ with $|\mathbf b(x)-\mathbf b|\le C|x-m|$. Positive definiteness and Taylor's theorem give (94.11): its expression is the convexity remainder of $G$ at $\mathbf b(x)$ evaluated at $\mathbf b$. For every integer $k$ with $k/n=x\in V$, apply the uniform exact-center consequence of (94.10) at $\mathbf b(x)$ and tilt back by the exact identity

$$
 \widetilde\mu_{n,\mathbf b}\{\widetilde X=k\}
 =\frac{\widetilde Z_n(\mathbf b(x))}{\widetilde Z_n(\mathbf b)}
      e^{-(\mathbf b(x)-\mathbf b)\cdot k}
        \widetilde\mu_{n,\mathbf b(x)}\{\widetilde X=k\}.
\tag{94.15}
$$

The analytic partition ratio supplies the residue ratio in $C_x$ and the exponent $-nI_{\mathbf b}(x)$. On the closed neighborhood $V$, all Gaussian constants and residues are uniformly positive, so the additive exact-center error becomes a uniform relative error and proves (94.12). Its strictly positive lower bound proves actual physical attainability, also for moving integer centers. $\square$

**定理 94.4 (Fixed rational slope, actual finite-gap bins and full fixed-prior loss prefactor).** For every fixed field witness above and every $B$ as in 94.1, choose an integer $M\ge M_0$ once. There exist two fixed finite temperatures $\beta_0<b_*<\beta_1$ in $B$, a fixed rational coefficient slope $x_0\in\mathbb Q^d$, and the single fixed prior (94.7) such that

$$
 \widetilde P'(b_*)=a_* =\ell\cdot x_0
   =\frac{\widetilde P(\beta_1)-\widetilde P(\beta_0)}D.
\tag{94.16}
$$

Let $q$ clear all coordinates of $x_0$, put $\mathbf b=b_*\ell$, $I_0=I_{\mathbf b}(x_0)$, $u=b_*-\beta_0>0$, $v=\beta_1-b_*>0$, and $\tau=-\log r_{\beta_1}>0$. All sufficiently large multiples of $q$ physically attain $k_n^0=nx_0$ and its exact score $na_*$. There is $\Gamma<\infty$ such that for every fixed finite $\gamma>\Gamma$ there are an infinite subsequence of these multiples and one fixed $l\in(0,1)$ for which the following holds. Set

$$
 w_n=\gamma n^{-(d-1)},\qquad Q_n=w_n^{-1/(d-1)},\qquad
 \rho=Q_n/n=\gamma^{-1/(d-1)}>0.
\tag{94.17}
$$

Use the actual uniform half-open partition of the score line into bins

$$
 [\,T_n-lw_n+j(l+3)w_n,\ T_n-lw_n+(j+1)(l+3)w_n\,),
 \qquad j\in\mathbb Z.
\tag{94.18}
$$

Its crossing bin is $[T_n-lw_n,T_n+3w_n)$; all graph parameters, temperatures, prior, $\gamma,l$ and right margin $3$ are fixed along the subsequence. Only its offset follows the exact threshold. Write $\mathcal E_n=R_{\rm bin}-R_{\rm full}$ for this physical product experiment and define the exact normalization

$$
 K_n=p\frac{\widetilde Z_n(b_*)}{\widetilde Z_n(\beta_0)}e^{-uT_n}
 =(1-p)\frac{\widetilde Z_n(b_*)}{\widetilde Z_n(\beta_1)}e^{vT_n}.
\tag{94.19}
$$

Then $\mathcal E_n>0$ eventually and, along the subsequence,

$$
 \mathcal E_n\sim K_n C_{x_0}d_{\beta_1}\,n^{-d/2}
                    e^{-n(I_0+\tau)}.
\tag{94.20}
$$

Equivalently the full exponential normalization and prefactor are

$$
 \begin{aligned}
 \mathcal E_n&\sim\mathcal A\,n^{-d/2}
                         e^{-n(\mathcal C+I_0+\tau)},\\
 \mathcal C&=\widetilde P(\beta_0)+u a_*-\widetilde P(b_*)
            =\widetilde P(\beta_1)-v a_*-\widetilde P(b_*)>0,\\
 \mathcal A&=\frac{d_{\beta_1}\widetilde c(\mathbf b(x_0))}
                  {\widetilde c(\beta_0)+\widetilde c(\beta_1)}
           \frac1{(2\pi)^{d/2}\sqrt{\det H(\mathbf b(x_0))}}>0.
 \end{aligned}
\tag{94.21}
$$

*Proof.* The order of the choices controls both the threshold tail and the covering candidate. First fix $B,M$ and hence

$$
 \tau_{\min}:=\min_{\beta\in B}(-\log r_\beta)>0.
\tag{94.22}
$$

This lower bound is independent of the endpoint pair to be chosen. Select any $\beta\in\operatorname{int}B$. Positive definiteness in 94.3 gives $\widetilde P''(\beta)>0$ and the local uniform saddle estimates near $\beta\ell$. Choose $x_0\in\mathbb Q^d$ as close to $\nabla G(\beta\ell)$ as needed. The inverse function theorem for the strictly increasing scalar derivative gives a nearby $b_*$ with $\widetilde P'(b_*)=\ell\cdot x_0$. Both $b_*$ and $\nabla G(b_*\ell)$ tend to their values at $\beta$ as this approximation is tightened. Thus $x_0$ can be chosen so that a fixed closed neighborhood $V_0$ of $x_0$ lies in the saddle neighborhood of 94.3 at $\mathbf b=b_*\ell$ and

$$
 \sup_{x\in V_0}I_{\mathbf b}(x)<\tfrac12\tau_{\min}.
\tag{94.23}
$$

Now $\widetilde P(t)-a_*t$ has a strict local minimum at $b_*$. Take a common level just above this minimum, within $\operatorname{int}B$, to obtain $\beta_0<b_*<\beta_1$ with equal values. This proves the secant identity (94.16). Fix this pair and then fix precisely the prior (94.7). Theorem 94.2 gives $T_n=na_*+e_n$, with $e_n\sim(d_{\beta_1}/D)e^{-n\tau}>0$ and $\tau\ge\tau_{\min}$. By 94.3, every sufficiently large multiple of $q$ physically attains $nx_0$. This fixes the slope, both temperatures and the one prior before any subsequence or binning choices.

For such multiples introduce the ambient coordinates

$$
 (s_n,y_n)=\left(\frac{\ell\cdot k-T_n}{w_n},
                   \frac{k_\perp-nx_{0,\perp}}{Q_n}\right),
 \qquad k\in\mathbb Z^d.
\tag{94.24}
$$

Since $nx_0$ is integral, this is exactly the full linear field lattice $\mathcal L_{Q_n}$ of 89.2 translated by $(-e_n/w_n,0)$, rather than a restricted physical subset. The translation tends to zero. Lemma 91.3, with the fixed interval $(1,2)$, gives $R_{12}<\infty$, independent of $\gamma$ and of the affine phase, and for every sufficiently large such $n$ an ambient integer candidate with

$$
 1<s_n<2,\quad |y_n|<R_{12},\qquad
 \frac{k}{n}=x_0+\rho(-\theta\cdot y_n,y_n)
                    +\frac{e_n+w_ns_n}{n}e_1.
\tag{94.25}
$$

Choose $\Gamma$ large enough that for every fixed $\gamma>\Gamma$ these displacements lie in $V_0$ for all sufficiently large $n$. This is possible because $\rho=\gamma^{-1/(d-1)}$, the vertical bound is fixed, and the last term tends to zero. The moving-center lower bound (94.12), applied to this very integer candidate, proves that it is physically attained and has

$$
 \widetilde\mu_{n,\mathbf b}\{\widetilde X=k\}
    \ge c n^{-d/2}e^{-n\tau/2}.
\tag{94.26}
$$

Indeed (94.23) bounds its actual rate by $\tau_{\min}/2\le\tau/2$. The covering theorem alone supplied an ambient label; (94.12) is what supplies a positive number of actual product paths at that label.

Fix any such finite $\gamma$. By 89.2 pass to an infinite subsequence of the allowed multiples with converging bases for $\mathcal L_{Q_n}$. Its limiting lattice $\mathcal L$ is linear and has no nonzero vertical vector, so its origin is its only point with first coordinate zero. The physical bound $|\widetilde X|\le Cn$ from (94.1) confines every reachable candidate with $s_n\in[-1,3]$ to a fixed vertical cutoff, since $Q_n=\rho n$ and $x_0$ is fixed. Choose a larger strict cutoff. Converging invertible bases make the integer labels in this bounded rectangle a single finite set; every candidate that can enter the physical bin is included. Enlarge the rectangle slightly if needed when taking limits. There are only finitely many nonzero limiting labels in it, and none has first coordinate zero. Choose $0<l<1$ smaller than the distance from zero of every negative first coordinate in that finite set. Thus no nonzero limiting label in the cutoff has first coordinate in $[-l,0]$. Along the subsequence, the sole physically attained score strictly below $T_n$ in the bin (94.18) is consequently the nominal coefficient vector $k_n^0=nx_0$, at

$$
 (s_n,y_n)=(-e_n/w_n,0),\qquad \widetilde W=na_*<T_n.
\tag{94.27}
$$

It lies strictly inside the bin for all large $n$. The candidates (94.25) remain strictly in its positive side. No condition on a limiting positive label at the endpoint $3$ is needed, since these candidates stay in $(1,2)$.

The exact sign-min identity is valid for the product because its two prior-weighted likelihoods relative to $\widetilde\mu_{n,\mathbf b}$ are $K_ne^{-u(W-T_n)}$ and $K_ne^{v(W-T_n)}$. Put $f_n(W)=e^{-u(W-T_n)}-e^{v(W-T_n)}$ and

$$
 S_- =\sum_{\substack{W\text{ in the crossing bin}\\W<T_n}}
                 \widetilde\mu_{n,\mathbf b}\{\widetilde W=W\}f_n(W),\qquad
 S_+ =\sum_{\substack{W\text{ in the crossing bin}\\W>T_n}}
                 \widetilde\mu_{n,\mathbf b}\{\widetilde W=W\}(-f_n(W)).
\tag{94.28}
$$

Then $\mathcal E_n/K_n=\min(S_-,S_+)$, exactly as in (91.2); all other bins have constant likelihood sign. At the sole negative score, (94.8), (94.12) and the relative mean value estimate give

$$
 \begin{aligned}
 f_n(na_*)&=e^{ue_n}-e^{-ve_n}=De_n(1+o(1)),\\
 S_-&\sim C_{x_0}d_{\beta_1}\,n^{-d/2}e^{-n(I_0+\tau)}.
 \end{aligned}
\tag{94.29}
$$

This estimate remains relative at the exponentially small distance $e_n$. At the attained positive candidate in (94.25), $W-T_n\in(w_n,2w_n)$, so $-f_n(W)\ge c w_n$. By (94.26),

$$
 S_+\ge c w_n n^{-d/2}e^{-n\tau/2},\qquad
 \frac{S_-}{S_+}\le Cw_n^{-1}e^{-n(I_0+\tau/2)}(1+o(1))\longrightarrow0.
\tag{94.30}
$$

Here $I_0\ge0$ and $w_n$ is polynomial. Thus both sides are positive and the minimum is eventually $S_-$, proving (94.20) with no $D$ factor left over: the $D$ in the likelihood cancels the $1/D$ in the explicit threshold remainder.

Finally (94.5), $e_n\to0$, and (94.19) give
$K_n\sim[\widetilde c(b_*)/(\widetilde c(\beta_0)+\widetilde c(\beta_1))]e^{-n\mathcal C}$. Strict scalar convexity makes the chord excess $\mathcal C$ in (94.21) positive. Substitution of $C_{x_0}$ from (94.12) cancels $\widetilde c(b_*)$ and yields exactly $\mathcal A$. All choices precede the horizon subsequence, except for the subsequence-dependent but then fixed left margin. This proves an actual fixed-prior finite-separation experiment with an explicit nonzero secondary-mode threshold penalty and its full prefactor. $\square$

This repo-derived append expands the three parts of the exact proof input cited above: part 1 gives 94.1–94.2, part 2 gives the ambient lattice and direct torus/saddle argument in 94.3, and part 3 gives the fixed choices, physically attained covering candidate, bin construction and prefactor in 94.4. It uses only the stated physical renewal and field-lattice results already in this volume. The local Theory writing and intake skills were followed directly, without surrounding research, other agents, oracle calls or Lean. Existing manuscript bytes, atom bytes and identities, source metadata, authorship, licenses and all old context versions are preserved. These new formalizable claims remain outstanding; this append records no frozen coverage or formal verification and asserts no universal Q6.1 or Q6.2 conclusion.

## 追加锚（本行以下为增补区）

## 95. One fixed prior with paired zero and positive parity losses

Fix any degree-$d$ number-field physical witness of §89, with $d\ge2$, its specified real embedding and coefficient basis $\ell=(1,\theta)$, and the original two-state Bob graph with both endpoints free. Each original Alice word $w$ has the literal offline score $W(w)=\ell\cdot X(w)$, $X(w)\in\mathbb Z^d$. We construct one primitive physical product and one fixed interior prior for which paired odd and even horizons have the same limiting affine coefficient lattice and the same nominal coefficient slope, but their actual Bayes binning losses have different eventual behavior.

**定理 95.1 (Physical product, negative secondary mode and alternating fixed-prior threshold).** Let $B\subset\mathbb R$ be any compact interval of positive length. For all sufficiently large integers $M$, take the auxiliary graph with vertices $0,1$, one loop at $0$, two loops at $1$, all of cost zero, and $M$ distinct parallel edges in each direction, all of cost $-1$. Start its path at $0$ and allow either terminal vertex. Replace Alice by her graph product with this auxiliary graph and add the auxiliary cost to each original edge-pair payoff. Bob and his free endpoints are unchanged. For every legal length-$n$ product word $(w,a)$, writing $j(a)$ for its number of auxiliary switches,

$$
 \widetilde W(w,a)=W(w)-j(a),\qquad
 \widetilde X(w,a)=X(w)-j(a)e_1,\qquad
 |\widetilde X(w,a)|\le Cn.
\tag{95.1}
$$

Both physical graphs are primitive, and every payoff stays in the original number field. With $Z_n$ the original partition, put

$$
 \begin{aligned}
 t_\beta&=Me^{-\beta},\qquad
 A_\beta=\begin{pmatrix}1&t_\beta\\t_\beta&2\end{pmatrix},\qquad
 U_n(\beta)=e_0^{\mathsf T}A_\beta^n\mathbf1,\\
 s_\beta&=\sqrt{1/4+t_\beta^2},\qquad
 \lambda_\pm(\beta)=3/2\pm s_\beta,\qquad
 r_\beta=\frac{s_\beta-3/2}{s_\beta+3/2}.
 \end{aligned}
\tag{95.2}
$$

Choose the positive unit Perron vector $v=(v_0,v_1)$ and set

$$
 a_+(\beta)=v_0(v_0+v_1)>0,\qquad
 a_-(\beta)=v_1(v_1-v_0)>0,\qquad
 d_\beta=\frac{a_-(\beta)}{a_+(\beta)}>0.
\tag{95.3}
$$

There are $0<\sigma<1$ and $M_0$ such that for every integer $M\ge M_0$, uniformly on $B$, $s_\beta>3/2$, $\lambda_-<0$, $\sigma<r_\beta<1$, $r_\beta$ strictly decreases in $\beta$, and

$$
 \begin{aligned}
 U_n(\beta)&=a_+(\beta)\lambda_+(\beta)^n
                   [1+d_\beta(-r_\beta)^n],\\
 \widetilde Z_n(\beta)&=Z_n(\beta)U_n(\beta)
  =\widetilde c(\beta)e^{n\widetilde P(\beta)}
                   [1+d_\beta(-r_\beta)^n+O(\sigma^n)],\\
 \widetilde P(\beta)&=P(\beta)+\log\lambda_+(\beta),\qquad
 \widetilde c(\beta)=c(\beta)a_+(\beta)>0.
 \end{aligned}
\tag{95.4}
$$

For any two fixed temperatures $\beta_0<\beta_1$ in $B$, set $D=\beta_1-\beta_0$ and fix the prior on $\beta_0$ by

$$
 \frac p{1-p}=\frac{\widetilde c(\beta_0)}{\widetilde c(\beta_1)},\qquad
 p=\frac{\widetilde c(\beta_0)}{\widetilde c(\beta_0)+\widetilde c(\beta_1)}\in(0,1),\qquad
 a_* =\frac{\widetilde P(\beta_1)-\widetilde P(\beta_0)}D.
\tag{95.5}
$$

The exact likelihood threshold is $T_n=na_*+e_n$, where, writing $r_i=r_{\beta_i}$ and $d_i=d_{\beta_i}$,

$$
 \begin{aligned}
 e_n&=\frac1D\left[
  \log\{1+d_1(-r_1)^n+O(\sigma^n)\}
 -\log\{1+d_0(-r_0)^n+O(\sigma^n)\}\right]\\
 &=-\frac{d_0}D(-r_0)^n
       +O(r_1^n+r_0^{2n}+\sigma^n)
  =-\frac{d_0}D(-r_0)^n(1+o(1)).
 \end{aligned}
\tag{95.6}
$$

The $O(\sigma^n)$ terms in the logarithms denote the exact real remainders from (95.4). In particular $e_n>0$ at every sufficiently large odd horizon and $e_n<0$ at every sufficiently large even horizon.

*Proof.* Product Alice paths are exactly pairs of an original word and an auxiliary path with the specified start. For each pair, every Bob path receives the same extra cost $-j(a)$. Taking the literal minimum over the original free-endpoint Bob paths therefore gives (95.1), before any temperature is introduced. It also proves exact factorization of physical word counts and weighted partitions. The coefficient bound follows from $|X(w)|\le C_0n$ and $j(a)\le n$. Alice's adjacency matrix is $(2d+1)\left(\begin{smallmatrix}1&M\\M&2\end{smallmatrix}\right)$, with every entry positive; Bob's original adjacency remains positive. Thus both graphs are primitive.

The symmetric matrix in (95.2) has the displayed eigenvalues. Its Perron ratio is $v_1/v_0=(s_\beta+1/2)/t_\beta>1$. Projection between $e_0$ and $\mathbf1$ onto $v$ and its perpendicular unit vector $(v_1,-v_0)$ gives (95.3) and the exact first line of (95.4). A finite cover of the local complex pole neighborhoods of 89.1 gives $Z_n(\beta)=c(\beta)e^{nP(\beta)}(1+\eta_n(\beta))$ with $\eta_n=O(\sigma^n)$ uniformly on $B$, for a single $\sigma<1$ independent of $M$. As $M\to\infty$, $s_\beta\to\infty$ and $r_\beta\to1$ uniformly on $B$. Choose $M_0$ so that $s_\beta>3/2$ and $\inf_B r_\beta>\sigma$ for every $M\ge M_0$. Moreover

$$
 s_\beta'=-t_\beta^2/s_\beta<0,\qquad
 r_\beta'=\frac{3s_\beta'}{(s_\beta+3/2)^2}<0.
$$

Multiplying $(1+\eta_n(\beta))[1+d_\beta(-r_\beta)^n]$ proves the uniform remainder in (95.4). Substitute it into the finite-horizon identity
$DT_n=\log\widetilde Z_n(\beta_1)-\log\widetilde Z_n(\beta_0)+\log(p/(1-p))$. The residues cancel exactly by (95.5), giving (95.6); all logarithm arguments are positive. Since $r_0>\max\{r_1,\sigma\}$ and $r_0<1$, expanding the logarithms gives the stated relative equivalent and its strict parity signs. $\square$

**定理 95.2 (Full coefficient torus and product saddle masses).** For the product of 95.1, differences of physical length-$n$ coefficient vectors generate $\mathbb Z^d$ for every $n\ge2$. Its vector partition, pressure and residue near any scalar point $\beta\ell$, $\beta\in B$, are

$$
 \begin{aligned}
 \widetilde Z_n(\mathbf b')&=Z_n(\mathbf b')U_n(b_1'),\\
 G(\mathbf b')&=\mathcal P(\mathbf b')+\log\lambda_+(b_1'),\qquad
 \widetilde c(\mathbf b')=c(\mathbf b')a_+(b_1'),\\
 G(\beta\ell)&=\widetilde P(\beta),\qquad
 \widetilde c(\beta\ell)=\widetilde c(\beta).
 \end{aligned}
\tag{95.7}
$$

On a sufficiently small closed real parameter ball $U$ about that point, $H(\mathbf b')=\nabla^2G(\mathbf b')$ is positive definite and, uniformly in $\mathbf b'\in U$ and $k\in\mathbb Z^d$,

$$
 n^{d/2}\widetilde\mu_{n,\mathbf b'}\{\widetilde X=k\}
 =g_{H(\mathbf b')}\left(\frac{k-n\nabla G(\mathbf b')}{\sqrt n}\right)+o(1),\qquad
 g_H(z)=\frac{e^{-z^{\mathsf T}H^{-1}z/2}}{(2\pi)^{d/2}\sqrt{\det H}}.
\tag{95.8}
$$

For each fixed $\mathbf b$ in the interior of a smaller such ball, put $m=\nabla G(\mathbf b)$. There is a closed neighborhood $V$ of $m$ on which $\nabla G(\mathbf b(x))=x$ has a unique nearby solution and

$$
 \begin{aligned}
 I_{\mathbf b}(x)&=G(\mathbf b)-G(\mathbf b(x))
                      +(\mathbf b(x)-\mathbf b)\cdot x,
       &0\le I_{\mathbf b}(x)&\le C|x-m|^2,\\
 C_x&=\frac{\widetilde c(\mathbf b(x))}{\widetilde c(\mathbf b)}
                         g_{H(\mathbf b(x))}(0)>0.
 \end{aligned}
\tag{95.9}
$$

Uniformly for every ambient integer vector $k$ with $k/n\in V$,

$$
 \widetilde\mu_{n,\mathbf b}\{\widetilde X=k\}
 =C_{k/n}n^{-d/2}e^{-nI_{\mathbf b}(k/n)}(1+o(1))
 \ge c n^{-d/2}e^{-nI_{\mathbf b}(k/n)}
\tag{95.10}
$$

for all sufficiently large $n$. Thus every such integer vector is physically attained. In particular, for every fixed rational $x\in V$, its point equivalent holds along all sufficiently large integer hits $nx\in\mathbb Z^d$, with the constant $C_x$ and lattice normalization one.

*Proof.* Use one fixed auxiliary zero-cost loop at $0$ for all compared words. The original length-two probe-ended words of 89.1 have coefficient differences $e_j$ and $-e_1+e_j$; append identical probes to reach every length $n\ge2$. Reset additivity preserves these differences, which generate $\mathbb Z^d$. The auxiliary all-loop paths leave them unchanged. Thus the inversion torus is the full $\mathbb R^d/(2\pi\mathbb Z^d)$.

The auxiliary eigenvalues are distinct and analytic locally in the complex first parameter. Although the secondary eigenvalue is negative at real parameters, its modulus ratio is strictly below one on a sufficiently small complex neighborhood. The leading projection is nonzero there. Combining its expansion with 89.1 gives $\widetilde Z_n(\mathbf b')=\widetilde c(\mathbf b')e^{nG(\mathbf b')}(1+O(\zeta^n))$ locally uniformly, for some $\zeta<1$. The function $\log\lambda_+(t)$ is convex as the limit of the convex functions $n^{-1}\log U_n(t)$. Its added vector Hessian is positive semidefinite, so the original positive definite Hessian remains positive definite, uniformly after shrinking $U$.

At each real coefficient frequency $t\in\mathbb R^d$, the normalized auxiliary Fourier factor satisfies $|U_n(b_1'+it_1)/U_n(b_1')|\le1$, since it is a characteristic function of positive path weights. The original uniform exponential Fourier decay away from zero on the full torus therefore persists for the product. Near zero, its centered characteristic function, with $t=\xi/\sqrt n$, tends uniformly on bounded $\xi$-sets and in $\mathbf b'\in U$ to $e^{-\xi^{\mathsf T}H(\mathbf b')\xi/2}$. Uniform positive definiteness bounds the remaining rescaled zero neighborhood by $Ce^{-c|\xi|^2}$; the integrated pole error and the outside-torus-neighborhood contribution are $O(n^{d/2}\zeta_1^n)$ for some $\zeta_1<1$. Fourier inversion and Gaussian tail truncation give uniform $L^1$ convergence and hence (95.8), with no additional sublattice or covolume factor.

The inverse function theorem gives $\mathbf b(x)$ and $|\mathbf b(x)-\mathbf b|\le C|x-m|$. Convexity and Taylor's theorem give the nonnegative quadratic bound in (95.9). At the exact center $k=n\nabla G(\mathbf b(k/n))$, (95.8) is uniformly relative because its Gaussian value at zero stays positive. The exact tilt identity

$$
 \widetilde\mu_{n,\mathbf b}\{\widetilde X=k\}
 =\frac{\widetilde Z_n(\mathbf b(k/n))}{\widetilde Z_n(\mathbf b)}
 e^{-(\mathbf b(k/n)-\mathbf b)\cdot k}
 \widetilde\mu_{n,\mathbf b(k/n)}\{\widetilde X=k\}
$$

then gives (95.9)–(95.10), including the residue ratio. The positive constants are bounded away from zero on $V$, proving the uniform lower bound and actual attainability of moving integer centers. $\square$

**定理 95.3 (One fixed prior, paired horizons and exact parity losses).** For every fixed field witness above and every compact interval $B$ of positive length, fix any integer $M\ge M_0$ from 95.1. There exist fixed finite temperatures $\beta_0<b_*<\beta_1$ in $\operatorname{int}B$, a rational vector $x_0\in\mathbb Q^d$ with an odd positive common denominator $q$, and the single interior prior (95.5), such that

$$
 \widetilde P'(b_*)=a_* =\ell\cdot x_0
  =\frac{\widetilde P(\beta_1)-\widetilde P(\beta_0)}{\beta_1-\beta_0}.
\tag{95.11}
$$

Write $\mathbf b=b_*\ell$, $I_0=I_{\mathbf b}(x_0)\ge0$, $u=b_*-\beta_0>0$, $v=\beta_1-b_*>0$, $D=u+v$, and $\tau=-\log r_{\beta_0}>0$. Every sufficiently large multiple $n$ of $q$ physically attains the nominal vector $k_n^0=nx_0$ and score $na_*$. There is $\Gamma<\infty$ such that for every fixed finite $\gamma>\Gamma$ there are increasing odd multiples $n_j\to\infty$ of $q$, paired even multiples $\widehat n_j=n_j+q$, and one fixed $l\in(0,1)$ with the following properties. Put

$$
 w_n=\gamma n^{-(d-1)},\qquad
 Q_n=w_n^{-1/(d-1)}=\rho n,\qquad
 \rho=\gamma^{-1/(d-1)}>0.
\tag{95.12}
$$

At horizon $n$ use the actual uniform half-open score partition

$$
 [\,T_n-lw_n+h(l+3)w_n,\ T_n-lw_n+(h+1)(l+3)w_n\,),
 \qquad h\in\mathbb Z,
\tag{95.13}
$$

whose crossing bin is $\mathcal B_n=[T_n-lw_n,T_n+3w_n)$. All graph parameters, both temperatures, the prior, $\gamma$, and the margins $l,3$ are fixed on both subsequences; the bin offset tracks the exact threshold $T_n$. Define the exact common prior/tilt factor and the physical loss by

$$
 K_n=p\frac{\widetilde Z_n(b_*)}{\widetilde Z_n(\beta_0)}e^{-uT_n}
 =(1-p)\frac{\widetilde Z_n(b_*)}{\widetilde Z_n(\beta_1)}e^{vT_n}>0,
 \qquad \mathcal E_n=R_{\rm bin}-R_{\rm full}.
\tag{95.14}
$$

The full ambient affine lattices centered at the exact threshold and nominal perpendicular coordinate converge by paired bases to the same linear lattice $\mathcal L$ on both subsequences:

$$
 \begin{aligned}
 \mathcal A_n
 &=\left\{\left(\frac{\ell\cdot k-T_n}{w_n},
             \frac{k_\perp-k^0_{n,\perp}}{Q_n}\right):k\in\mathbb Z^d\right\}
   =\mathcal L_{Q_n}+(-e_n/w_n,0),\\
 \mathcal A_{n_j}&\longrightarrow\mathcal L,\qquad
 \mathcal A_{\widehat n_j}\longrightarrow\mathcal L.
 \end{aligned}
\tag{95.15}
$$

Here $\mathcal L_{Q_n}$ is the full field lattice of 89.2 and (91.4). Nevertheless, for every sufficiently large $j$,

$$
 \mathcal E_{\widehat n_j}=0,\qquad \mathcal E_{n_j}>0,\qquad
 \mathcal E_{n_j}\sim
 K_{n_j}C_{x_0}d_{\beta_0}\,n_j^{-d/2}
                  e^{-n_j(I_0+\tau)}.
\tag{95.16}
$$

*Proof.* First fix $B,M$ and then the positive number
$\tau_{\min}=\min_{\beta\in B}(-\log r_\beta)>0$. Select $\beta\in\operatorname{int}B$. The positive definite product Hessian gives $\widetilde P''(\beta)>0$ and uniform local saddle estimates near $\beta\ell$. Rational vectors with an odd common denominator are dense: round each coordinate on grids with increasing odd denominator. Choose such an $x_0$ arbitrarily close to $\nabla G(\beta\ell)$ and set $a_* =\ell\cdot x_0$. Inverting the strictly increasing scalar derivative gives a nearby $b_*$ with $\widetilde P'(b_*)=a_*$. As the approximation is tightened, $b_*\to\beta$ and $\nabla G(b_*\ell)\to\nabla G(\beta\ell)$. We may therefore choose $x_0$ so that a fixed closed neighborhood $V_0$ of $x_0$ lies in the saddle neighborhood at $\mathbf b=b_*\ell$ and

$$
 \sup_{x\in V_0} I_{\mathbf b}(x)<\tau_{\min}/2.
\tag{95.17}
$$

The strictly convex function $\widetilde P(t)-a_*t$ has a strict local minimum at $b_*$. A common level sufficiently close above this minimum gives fixed $\beta_0<b_*<\beta_1$ in $\operatorname{int}B$, proving (95.11). Now fix exactly the prior (95.5). Equation (95.6) gives $T_n=na_*+e_n$ with the stated parity signs and $|e_n|\sim(d_{\beta_0}/D)e^{-n\tau}$, $\tau\ge\tau_{\min}$. Equation (95.10) gives physical attainment of $nx_0$ for every sufficiently large multiple of its odd denominator $q$, with

$$
 \widetilde\mu_{n,\mathbf b}\{\widetilde X=nx_0\}
 \sim C_{x_0}n^{-d/2}e^{-nI_0}.
\tag{95.18}
$$

These parameter choices precede all horizon subsequences.

We next use the uniform affine strip input 91.3. In the coordinates (95.15), its assertion for the fixed open interval $(1,2)$ supplies a constant $R_{12}<\infty$, independent of the affine phase and of $\gamma$, such that for every sufficiently large multiple $n$ of $q$ there is an ambient integer candidate $k$ with

$$
 1<\frac{\ell\cdot k-T_n}{w_n}<2,\qquad
 \frac{|k_\perp-k^0_{n,\perp}|}{Q_n}<R_{12},\qquad
 \left|\frac kn-x_0\right|
 \le C_1R_{12}\rho+C_2\frac{w_n+|e_n|}{n}.
\tag{95.19}
$$

The last bound follows by recovering the first coefficient from $\ell=(1,\theta)$. Choose $\Gamma$ large enough that for every fixed finite $\gamma>\Gamma$ these candidates have slope in $V_0$ for all sufficiently large $n$. This is possible since $\rho=\gamma^{-1/(d-1)}$. By (95.10) and (95.17), every such candidate is physically attained and satisfies

$$
 \widetilde\mu_{n,\mathbf b}\{\widetilde X=k\}
 \ge c n^{-d/2}e^{-n\tau/2}.
\tag{95.20}
$$

Thus 91.3 supplies an ambient label, and the saddle lower bound supplies its actual physical mass.

Fix any such $\gamma$. By compactness in 89.2 choose increasing odd multiples $n_j$ of $q$ for which bases of $\mathcal L_{Q_{n_j}}$ converge to a basis of a linear lattice $\mathcal L$. Put $\widehat n_j=n_j+q$, an even multiple of $q$. The exact linear transformation between the two full lattices is

$$
 \mathcal L_{Q_{\widehat n_j}}=
 \operatorname{diag}\left((1+q/n_j)^{d-1},
                    (1+q/n_j)^{-1}I_{d-1}\right)\mathcal L_{Q_{n_j}}.
\tag{95.21}
$$

It tends to the identity, so applying it to the chosen bases gives the same limit on the paired even horizons. Since $|e_n|/w_n\to0$ on both subsequences, their exact affine lattices also converge to $\mathcal L$, proving (95.15). The nominal coefficient vector has coordinates $(-e_n/w_n,0)$ on each, so the limiting nominal layer is the origin on both.

We also need the primal no-vertical-vector input in 89.2. Its compact limit set is invariant under $\operatorname{diag}(e^{(d-1)t},e^{-t}I_{d-1})$. A nonzero vertical vector would shrink to zero as $t\to+\infty$, contradicting the uniform positive systole. Consequently the origin is the only point of $\mathcal L$ whose first coordinate is zero. This assertion concerns the full ambient lattices, so it applies to every physical support label inside them.

The physical bound (95.1) confines every reachable score with horizontal coordinate in $[-1,3]$ to a common bounded vertical region, because $Q_n=\rho n$ and $x_0,\rho$ are fixed. Choose a strictly larger cutoff rectangle. Convergent invertible bases and vanishing affine shifts put all integer labels that can occur in this rectangle on either subsequence in one finite set. None of its nonzero limiting labels has first coordinate zero. Choose $0<l<1$ strictly smaller than the absolute value of every negative first coordinate in this finite set; if there are no such coordinates, choose any $l\in(0,1)$. The strict cutoff and this strict choice imply that, on both subsequences for all sufficiently large horizons, no nonzero label can lie in the part $[-l,0)$ of the crossing bin. The nominal label lies strictly inside the bin because $|e_n|/w_n\to0$. On odd horizons it is below $T_n$; on even horizons it is above $T_n$. In particular it is the sole possible below-threshold physical score on odd horizons, and there is no below-threshold physical score in the crossing bin on even horizons.

For clarity label the sums by their coordinate sides. The two prior-weighted densities relative to the tilted physical product law $\widetilde\mu_{n,\mathbf b}$ are exactly $K_ne^{-u(W-T_n)}$ and $K_ne^{v(W-T_n)}$. Put

$$
 \begin{aligned}
 f_n(W)&=e^{-u(W-T_n)}-e^{v(W-T_n)},\\
 S_n^{\mathrm{below}}&=
  \sum_{\substack{W\in\mathcal B_n\\ W<T_n}}
  \widetilde\mu_{n,\mathbf b}\{\widetilde W=W\}\,f_n(W),\\
 S_n^{\mathrm{above}}&=
  \sum_{\substack{W\in\mathcal B_n\\ W>T_n}}
  \widetilde\mu_{n,\mathbf b}\{\widetilde W=W\}\,[-f_n(W)].
 \end{aligned}
\tag{95.22}
$$

Here $f_n>0$ below $T_n$ and $f_n<0$ above it. Both displayed sums are nonnegative. All other bins have constant likelihood sign; ties contribute zero. The finite Bayes identity (91.2) therefore gives the exact real sign minimum

$$
 \frac{\mathcal E_n}{K_n}
 =\frac12\left(\int_{\mathcal B_n}|f_n|\,d\widetilde\mu_{n,\mathbf b}
       -\left|\int_{\mathcal B_n}f_n\,d\widetilde\mu_{n,\mathbf b}\right|\right)
 =\min\{S_n^{\mathrm{below}},S_n^{\mathrm{above}}\}.
\tag{95.23}
$$

At every sufficiently large paired even horizon, $S_n^{\mathrm{below}}=0$ identically, so (95.23) proves the exact equality $\mathcal E_n=0$.

On the paired odd horizons the sole below-threshold score is $na_*$, and $e_n>0$. The relative mean value estimate at its exponentially small displacement is

$$
 f_n(na_*)=e^{ue_n}-e^{-ve_n}
       =De_n(1+O(e_n)),\qquad
 De_n\sim d_{\beta_0}e^{-n\tau}.
\tag{95.24}
$$

Multiplying by (95.18) gives a strictly positive below-threshold sum and its full equivalent

$$
 S_n^{\mathrm{below}}
 \sim C_{x_0}d_{\beta_0}n^{-d/2}e^{-n(I_0+\tau)}.
\tag{95.25}
$$

For the physically attained candidate (95.19), $w_n<W-T_n<2w_n$, strictly inside the above-threshold part of the bin. Taylor's formula gives $-f_n(W)\ge c w_n$ there. Equation (95.20) thus yields

$$
 S_n^{\mathrm{above}}\ge c w_n n^{-d/2}e^{-n\tau/2},\qquad
 \frac{S_n^{\mathrm{below}}}{S_n^{\mathrm{above}}}
 \le Cw_n^{-1}e^{-n(I_0+\tau/2)}(1+o(1))\longrightarrow0.
\tag{95.26}
$$

Here $I_0\ge0$ and $w_n$ is polynomial. Both coordinate-side sums are strictly positive on every sufficiently large paired odd horizon, and the exact minimum in (95.23) is eventually $S_n^{\mathrm{below}}$. Restoring the exact factor $K_n$ proves (95.16), including strict positivity and the full constant $C_{x_0}d_{\beta_0}$; the likelihood factor $D$ cancels the $1/D$ in the threshold remainder. Thus the paired behavior is realized by one primitive physical graph, one fixed prior and fixed margins, with no parity-dependent parameter choices. $\square$

## 追加锚（本行以下为增补区）

## 96. Arbitrary periodic losses, common nominal bins and matched transfer data

At pinned base `27f8f06bf789725c5395e2a8724b2d7c29f8e52b`, this append follows §95. Fix the degree-$d$ physical number-field witness of §89, $d\ge2$, with its specified real embedding, coefficient basis $\ell=(1,\theta)$, original one-vertex Alice, and complete two-state Bob with both Bob endpoints free. Total reality is unnecessary. All products below retain that Bob graph and take the literal Bob minimum before introducing a temperature. We use §§89, 91, 94 and 95 within their stated hypotheses.

**定理 96.1 (Finite legal cycle product, exact partition and unchanged maximin).** Fix $m\ge2$, write indices in $\mathbb Z/m\mathbb Z$, and let $h_i>0$ be rational. Put

$$
 H_0=\frac1m\sum_i h_i,\qquad S=\operatorname{diag}(1/h_i),\qquad
 P_{ij}=\mathbf1_{j=i+1},\qquad J=\mathbf1\mathbf1^{\mathsf T},\qquad U=J/m.
\tag{96.1}
$$

Choose positive integers $a,M$ such that $aS_{ii}/S_{jj}$ and $MS_{ii}/S_{jj}$ are positive integers for every $i,j$. The auxiliary Alice graph has $aS_{ii}/S_{jj}$ distinct cost-zero edges from $i$ to $j$ when $j\ne i+1$, and $MS_{ii}/S_{jj}$ distinct cost-$-1$ edges when $j=i+1$. Start at $0$ and leave the terminal auxiliary vertex free. Pair every auxiliary edge with every original Alice edge, adding its cost to every original Bob-edge payoff. Every resulting Alice path, including parallel-edge choices, is counted once. Both physical graphs are primitive, all multiplicities are finite integers, and for each length-$n$ product path $(w,\alpha)$,

$$
 \widetilde W(w,\alpha)=W(w)-j(\alpha),\qquad
 \widetilde X(w,\alpha)=X(w)-j(\alpha)e_1\in\mathbb Z^d,
 \qquad |\widetilde X(w,\alpha)|\le Ln,
\tag{96.2}
$$

where $j(\alpha)$ counts successor edges. The original finite-horizon offline maximin value is preserved exactly for every $n$ and every specified original Alice start; the same holds with a prescribed original Alice terminal vertex whenever a path exists, keeping auxiliary endpoints as specified.

The scalar convention is the actual $Z_n(\beta)=\sum_w\exp(+\beta W(w))$. Thus a unit negative auxiliary payoff has weight $e^{-\beta}$. With $t_\beta=Me^{-\beta}$, the auxiliary matrix, start/free-end partition and normalized mode coefficients are exactly

$$
 \begin{aligned}
 A_\beta&=S[aJ+(t_\beta-a)P]S^{-1},\\
 \lambda_\beta&=t_\beta+(m-1)a,\qquad \mu_\beta=t_\beta-a,
 \qquad r_\beta=\mu_\beta/\lambda_\beta,\qquad c_j=h_j/H_0-1,\\
 F_n(\beta)&=e_0^{\mathsf T}A_\beta^n\mathbf1
       =\frac{H_0}{h_0}\lambda_\beta^n[1+c_{n\bmod m}r_\beta^n],\\
 \widetilde Z_n(\mathbf b)&=Z_n(\mathbf b)F_n(b_1),\qquad
 \widetilde Z_n(\beta)=Z_n(\beta)F_n(\beta).
 \end{aligned}
\tag{96.3}
$$

Here $\mathbf b=\beta\ell$ gives exactly the scalar convention. On any fixed compact scalar interval $B$ of positive length, one can first fix $a$ and then take $M$ in sufficiently large allowed multiples so that, uniformly on $B$,

$$
 0<\sigma<r_\beta<1,\qquad
 r_\beta'=-\frac{ma t_\beta}{\lambda_\beta^2}<0,\qquad
 \widetilde Z_n(\beta)=\widetilde c(\beta)e^{n\widetilde P(\beta)}
                 [1+c_{n\bmod m}r_\beta^n+O(\sigma^n)],
\tag{96.4}
$$

where $Z_n(\beta)=c(\beta)e^{nP(\beta)}[1+O(\sigma^n)]$ is the original uniform expansion,
$\widetilde P=P+\log\lambda_\beta$, and $\widetilde c=cH_0/h_0>0$.

*Proof.* All ratios are positive rational numbers; clearing their finitely many denominators permits these integer choices and arbitrarily large allowed $M$. Every ordered pair, including each loop, has positive multiplicity. Alice's product adjacency is therefore positive, as is Bob's unchanged adjacency. For a fixed actual product path the auxiliary cost is independent of Bob, so it comes outside the original free-endpoint minimum and gives (96.2), including ties. The coefficient bound follows from §89 and $0\le j(\alpha)\le n$. The sum of auxiliary costs is always nonpositive, and an all-loop cost-zero path exists from every auxiliary start. Hence for each fixed original Alice walk, maximization over its auxiliary companion adds exactly zero to the original Bob minimum. Maximizing over the allowed original walks proves the maximin assertions, including the stated original terminal constraint.

The matrix entries are precisely the finite edge multiplicities times their Gibbs weights. Since $UP=PU=U$ and $P^m=I$,

$$
 [aJ+\mu_\beta P]^n
   =\lambda_\beta^n U+\mu_\beta^nP^n(I-U).
\tag{96.5}
$$

Also $e_0^{\mathsf T}S=h_0^{-1}e_0^{\mathsf T}$, $S^{-1}\mathbf1=h$, $Uh=H_0\mathbf1$, and $(P^nh)_0=h_{n\bmod m}$. This proves the exact start/free-end formula, not a trace partition. Independence of the two Alice coordinates and (96.2) prove both factorizations. A finite cover of the original pole neighborhoods in 89.1 supplies one $\sigma<1$ on $B$, independent of $M$. As $M\to\infty$ in allowed multiples, $t_\beta>a$ and $r_\beta\to1$ uniformly there. Differentiation gives (96.4); multiplication by the original relative remainder keeps its mixed term $O(\sigma^n)$ uniformly. $\square$

**定理 96.2 (Instantiation of the full-torus saddle proof).** For this cycle product the coefficient span is $\mathbb Z^d$ at every length $n\ge2$. On a sufficiently small real neighborhood of any $\beta\ell$, $\beta\in B$, put

$$
 G(\mathbf b)=\mathcal P(\mathbf b)+\log\lambda_{b_1},\qquad
 \widetilde c(\mathbf b)=c(\mathbf b)H_0/h_0,\qquad
 \mathsf H(\mathbf b)=\nabla^2G(\mathbf b)>0.
\tag{96.6}
$$

The uniform coefficient local limit (95.8) holds with this $G,\widetilde c,\mathsf H$. In particular, for fixed $\mathbf b$ and a sufficiently small closed saddle neighborhood $V$ of $\nabla G(\mathbf b)$, let $\nabla G(\mathbf b(y))=y$. Then

$$
 \begin{aligned}
 I_{\mathbf b}(y)&=G(\mathbf b)-G(\mathbf b(y))
                    +(\mathbf b(y)-\mathbf b)\cdot y\ge0,\\
 C_y&=\frac{\widetilde c(\mathbf b(y))}{\widetilde c(\mathbf b)}
       \frac1{(2\pi)^{d/2}\sqrt{\det\mathsf H(\mathbf b(y))}}>0,\\
 \widetilde\mu_{n,\mathbf b}\{\widetilde X=k\}
   &=C_{k/n}n^{-d/2}e^{-nI_{\mathbf b}(k/n)}(1+o(1))
    \ge c_*n^{-d/2}e^{-nI_{\mathbf b}(k/n)}
 \quad(k\in\mathbb Z^d,\ k/n\in V).
 \end{aligned}
\tag{96.7}
$$

The relative error and positive lower bound are uniform over these moving integer slopes for all sufficiently large $n$. Every such integer vector is physically attained; the lattice normalization is one.

*Proof.* Fix one zero-cost auxiliary loop at $0$. Pair its all-loop path with the original length-two probe-ended words used in 89.1 and append identical probes to reach length $n$. Their unchanged differences $e_j,-e_1+e_j$ generate $\mathbb Z^d$, exactly as in 95.2. The torus is consequently the full coefficient torus, rather than a torus of separately retained auxiliary coordinates. Formula (96.5) is analytic in a complex first parameter. Near each real parameter with $t>a$, $|\mu/\lambda|<1$ remains uniformly strict on a smaller complex neighborhood, and the leading coefficient $H_0/h_0$ is nonzero. Thus the analytic leading product expansion required by the proof of 95.2 holds locally uniformly. Further,
$\log\lambda_t=\log((m-1)a+Me^{-t})$ is convex, so its added Hessian is positive semidefinite and the original positive definite Hessian stays positive definite.

At every real coefficient frequency $z$, the normalized auxiliary factor $F_n(b_1+iz_1)/F_n(b_1)$ is a characteristic function of positive real path weights and has modulus at most one. The original uniform exponential torus gap from 89.1 therefore bounds the product outside every fixed zero neighborhood. These are exactly the span, analytic pole, Hessian and Fourier hypotheses of the proof of 95.2 (equivalently 94.3). Its near-zero Gaussian inversion gives the parameter-uniform local limit with covolume one; its inverse-function and exact-tilt argument gives (96.7), including the residue ratio, uniform relative error and attainability. No additional Fourier assertion about an enlarged auxiliary-coordinate torus is needed. $\square$

**定理 96.3 (Arbitrary period on the entire synchronized progression and a common nominal readout).** Fix $m\ge2$, a nonempty proper subset $H\subset\mathbb Z/m\mathbb Z$, and any prescribed positive rational magnitudes $v_j$, $j\in H$. Choose rational $\epsilon>0$ with $\epsilon\max_{j\in H}v_j<1$ and set

$$
 c_j=\begin{cases}-\epsilon v_j,&j\in H,\\
 \displaystyle\frac{\epsilon\sum_{i\in H}v_i}{m-|H|},&j\notin H,
 \end{cases}
 \qquad h_j=1+c_j.
\tag{96.8}
$$

Then $H_0=1$, every $c_j>-1$, $\sum_jc_j=0$, and 96.1 gives a single primitive physical product. Fix its allowed $a,M$ and interval $B$ so that (96.4) holds. There exist one rational vector $x\in\mathbb Q^d$ with a positive common denominator $q$ coprime to $m$, fixed temperatures $\beta_0<b_*<\beta_1$ in $\operatorname{int}B$, and one fixed prior $p\in(0,1)$ on $\beta_0$, satisfying

$$
 a_*:=\ell\cdot x=\widetilde P'(b_*)
       =\frac{\widetilde P(\beta_1)-\widetilde P(\beta_0)}{D},\qquad
 D=\beta_1-\beta_0,\qquad
 \frac p{1-p}=\frac{\widetilde c(\beta_0)}{\widetilde c(\beta_1)}.
\tag{96.9}
$$

Put $\mathbf b=b_*\ell$, $I_0=I_{\mathbf b}(x)$, $\alpha=b_*-\beta_0>0$, $\eta=\beta_1-b_*>0$, and $\tau=-\log r_{\beta_0}>0$. There is $\Gamma<\infty$ such that for every fixed finite $\gamma>\Gamma$ one may then choose a fixed left margin $l\in(0,1)$ so that the following holds for every sufficiently large multiple $n$ of $q$. Set $w_n=\gamma n^{-(d-1)}$, $Q_n=w_n^{-1/(d-1)}=\rho n$, $\rho=\gamma^{-1/(d-1)}$. The observation is the integer bin index of the actual score $\widetilde W$ in the uniform half-open partition

$$
 [\,na_*-lw_n+h(l+3)w_n,\ na_*-lw_n+(h+1)(l+3)w_n\,),
 \qquad h\in\mathbb Z.
\tag{96.10}
$$

Thus its actual width is $(l+3)w_n$, and its distinguished bin is the nominal common bin $\mathcal B_n=[na_*-lw_n,na_*+3w_n)$. The offset uses the publicly fixed nominal slope, with no adjustment to an exact threshold. Full observation means the full product Alice path, or equivalently its exact score for these two likelihoods. With the same prior and temperatures, let $\mathcal E_n=R_{\rm bin}-R_{\rm full}$. Define the exact threshold and exact tilt factor by

$$
 \begin{aligned}
 T_n&=\frac{\log\widetilde Z_n(\beta_1)-\log\widetilde Z_n(\beta_0)
                           +\log(p/(1-p))}{D}=na_*+e_n,\\
 K_n&=p\frac{\widetilde Z_n(b_*)}{\widetilde Z_n(\beta_0)}e^{-\alpha T_n}
      =(1-p)\frac{\widetilde Z_n(b_*)}{\widetilde Z_n(\beta_1)}e^{\eta T_n}.
 \end{aligned}
\tag{96.11}
$$

Writing $j=n\bmod m$, the full-progression loss law and its full prefactor are

$$
 \begin{aligned}
 &\mathcal E_n=0 &&(j\notin H),\\
 &\mathcal E_n>0,\qquad
 \mathcal E_n\sim K_n C_x(-c_j)n^{-d/2}e^{-n(I_0+\tau)}
       \sim\mathcal A_j n^{-d/2}e^{-n(\mathcal C+I_0+\tau)}
       &&(j\in H),\\
 &\mathcal C=\widetilde P(\beta_0)+\alpha a_*-\widetilde P(b_*)
             =\widetilde P(\beta_1)-\eta a_*-\widetilde P(b_*)>0,\\
 &\mathcal A_j=
 \frac{(-c_j)\widetilde c(\mathbf b(x))}
      {\widetilde c(\beta_0)+\widetilde c(\beta_1)}
 \frac1{(2\pi)^{d/2}\sqrt{\det\mathsf H(\mathbf b(x))}}>0.
 \end{aligned}
\tag{96.12}
$$

Equivalents here are along each residue within $q\mathbb N$; the zero law holds at every sufficiently large synchronized horizon outside $H$. Moreover there are $m$ paired subsequences, covering every residue, on which the full ambient affine coefficient lattices centered at the respective true thresholds have the same limiting lattice, and the nominal coefficient layer has the same limiting origin. For example, the unscaled choices $h=(1,1/2,1/2)$ and $h=(1,1/2,1/4)$ give normalized coefficients $(1/2,-1/4,-1/4)$ and $(5/7,-1/7,-4/7)$, hence positive-loss profiles proportional to $(0,1/4,1/4)$ and $(0,1/7,4/7)$ respectively.

*Proof.* First fix the graph and $B$, hence the endpoint-independent constant
$\tau_{\min}=\min_{\beta\in B}(-\log r_\beta)>0$. Choose $\beta\in\operatorname{int}B$. Rational grids with common denominator $q=km+1$ are dense. Fit $x$ on one sufficiently fine such grid near $\nabla G(\beta\ell)$, before choosing either endpoint. Strict scalar convexity gives a nearby $b_*$ with $\widetilde P'(b_*)=\ell\cdot x$. Continuity of the local saddle inverse and of its nonnegative rate, which vanishes at the mean, permits this fit so that a closed neighborhood $V_0$ of $x$ lies in the saddle chart at $\mathbf b=b_*\ell$ and

$$
 \sup_{y\in V_0}I_{\mathbf b}(y)<\tau_{\min}/2.
\tag{96.13}
$$

Only now choose two endpoints on a common level slightly above the strict minimum of $\widetilde P(t)-a_*t$, inside $\operatorname{int}B$. This gives (96.9), and then fixes the displayed prior. From (96.4) its leading residues cancel exactly in (96.11). For $r_i=r_{\beta_i}$ and $j=n\bmod m$,

$$
 \begin{aligned}
 e_n&=\frac1D\bigl[\log\{1+c_jr_1^n+O(\sigma^n)\}
                    -\log\{1+c_jr_0^n+O(\sigma^n)\}\bigr]\\
     &=-\frac{c_j}{D}r_0^n+O(r_1^n+r_0^{2n}+\sigma^n)
      =-\frac{c_j}{D}e^{-n\tau}(1+o(1)).
 \end{aligned}
\tag{96.14}
$$

The logarithms denote the exact positive partition remainders. Since $r_0>\max(r_1,\sigma)$ and every $c_j\ne0$, the relative equivalent and strict sign are uniform over the finite set of residues: eventually $e_n>0$ exactly on $H$. Equation (96.7) physically attains $nx$ for every sufficiently large multiple of $q$, with mass $C_xn^{-d/2}e^{-nI_0}(1+o(1))$.

Apply 91.3 in coordinates centered at $nx$ to the interval $(1,2)$. Its constant $R_{12}$ is independent of the affine phase and of $\gamma$. For every sufficiently large synchronized $n$ it gives an ambient integer $k$ such that

$$
 1<s:=\frac{\ell\cdot k-na_*}{w_n}<2,\qquad
 y:=\frac{k_\perp-nx_\perp}{Q_n},\quad |y|<R_{12},\qquad
 \frac kn=x+\rho(-\theta\cdot y,y)+\frac{w_ns}{n}e_1.
\tag{96.15}
$$

Choose $\Gamma$ so large that for every fixed finite $\gamma>\Gamma$ these slopes lie in $V_0$ for all sufficiently large $n$. They are then physically attained by (96.7), with mass at least $c n^{-d/2}e^{-n\tau/2}$ by (96.13). This step uses a positive physical point estimate, beyond merely finding an ambient lattice label.

Fix that $\gamma$ before selecting the left margin. For any physically reachable $k\ne nx$, the integral difference $k-nx$ has norm at most $(L+|x|)n$. Equation (89.10), applied to this difference, gives the uniform isolation

$$
 \frac{|\ell\cdot k-na_*|}{w_n}
 \ge\delta:=\frac{c_{\rm field}}
                  {\gamma\max(1,L+|x|)^{d-1}}>0.
\tag{96.16}
$$

Choose once $0<l<\min(1,\delta/2)$. Since $e_n=o(w_n)$, the true threshold lies strictly inside $\mathcal B_n$ eventually. A nonnominal score in that bin cannot have negative nominal displacement, since its magnitude would be at least $\delta w_n>lw_n$; its positive displacement is at least $\delta w_n>|e_n|$. Thus no nonnominal point in the bin lies weakly below $T_n$. This argument holds on the entire synchronized progression, without taking a lattice subsequence. In particular the only below-threshold mass is the nominal point when $j\in H$, and there is none when $j\notin H$. Every other bin lies wholly on one side of the true threshold. The candidates (96.15) are above it and strictly inside the same nominal bin.

The two prior-weighted path densities relative to $\widetilde\mu_{n,\mathbf b}$ are exactly $K_ne^{-\alpha(W-T_n)}$ and $K_ne^{\eta(W-T_n)}$. Put $f_n(W)=e^{-\alpha(W-T_n)}-e^{\eta(W-T_n)}$ and let $S_-$ and $S_+$ be the integrals of $(f_n)_+$ and $(-f_n)_+$ over $\mathcal B_n$. The finite sign-min identity 91.1 gives $\mathcal E_n/K_n=\min(S_-,S_+)$; ties contribute zero. For $j\notin H$, $S_-=0$ exactly. For $j\in H$, (96.14) yields the relative, exponentially small-distance estimate

$$
 \begin{aligned}
 f_n(na_*)&=e^{\alpha e_n}-e^{-\eta e_n}=De_n(1+o(1))
                =(-c_j)e^{-n\tau}(1+o(1)),\\
 S_-&\sim C_x(-c_j)n^{-d/2}e^{-n(I_0+\tau)},\\
 S_+&\ge c w_n n^{-d/2}e^{-n\tau/2},\qquad
 S_-/S_+\le Cw_n^{-1}e^{-n(I_0+\tau/2)}(1+o(1))\longrightarrow0.
 \end{aligned}
\tag{96.17}
$$

The last lower bound uses the attained candidate (96.15) and the likelihood derivative bound from 91.1, since its distance above $T_n$ is between $w_n/2$ and $3w_n$ eventually. Hence the minimum is eventually the strictly positive $S_-$ on $H$, proving the first equivalent with no residual $D$ factor. Also
$K_n\sim[\widetilde c(b_*)/(\widetilde c(\beta_0)+\widetilde c(\beta_1))]e^{-n\mathcal C}$ by (96.4), $e_n\to0$ and (96.11). Strict convexity gives $\mathcal C>0$; substituting $C_x$ from (96.7) proves the full prefactor in (96.12).

For the additional common geometry, use 89.2 to take increasing multiples $n_k$ of $mq$ with converging bases of $\mathcal L_{Q_{n_k}}$. Pair them with $n_k+tq$, $0\le t<m$. Since $\gcd(q,m)=1$, these cover all residues, and all nominal vectors remain integral. The exact basis transformation is

$$
 \mathcal L_{Q_{n_k+tq}}=
 \operatorname{diag}\bigl((1+tq/n_k)^{d-1},(1+tq/n_k)^{-1}I_{d-1}\bigr)
 \mathcal L_{Q_{n_k}}.
\tag{96.18}
$$

It tends to the identity. The full ambient coordinates centered at each true threshold are exactly
$\mathcal L_{Q_n}+(-e_n/w_n,0)$, whose extra translation tends to zero. Thus all $m$ paired affine lattices converge by bases to the same linear lattice, and the nominal layer tends to its origin. This final subsequence choice adds the common limiting geometry; the bin and loss law already hold on the full progression. $\square$

**定理 96.4 (Exactly matched Q6.1 data and spectra with genuinely different losses).** There are two three-state auxiliary products preserving the original Q6.1 finite-horizon maximin values exactly and having identical vector pressure, leading partition amplitude, and normalized subsidiary transfer eigenvalues with their multiplicities on a common real neighborhood. They admit exactly the same slope $x$, synchronized horizons, temperatures, prior, width and actual bin boundaries (96.10), while their losses differ. Take

$$
 h=(5/4,1/2,5/4),\qquad h'=(5/4,5/4,1/2).
\tag{96.19}
$$

With common admissible integers $a,M$, both have $H_0=1$, $h_0=h'_0=5/4$, $\lambda_\beta=Me^{-\beta}+2a$, leading auxiliary amplitude $4/5$, and normalized auxiliary spectrum

$$
 \{1,r_\beta\zeta,r_\beta\zeta^2\},\qquad
 \zeta=e^{2\pi i/3},\qquad r_\beta=\frac{Me^{-\beta}-a}{Me^{-\beta}+2a},
\tag{96.20}
$$

each eigenvalue with multiplicity one. Their boundary coefficient profiles are respectively $(1/4,-1/2,1/4)$ and $(1/4,1/4,-1/2)$. For every sufficiently large synchronized $n\equiv1\pmod3$, the first loss satisfies

$$
 \mathcal E_n\sim\tfrac12K_n C_x n^{-d/2}e^{-n(I_0+\tau)}>0,
 \qquad \mathcal E'_n=0.
\tag{96.21}
$$

For $n\equiv2\pmod3$ their roles reverse; for $n\equiv0\pmod3$ both losses are exactly zero eventually. The point prefactor $C_x$, rates and full leading loss prefactor formula are common apart from the displayed boundary coefficient. Exact $K_n,K'_n$ need not coincide, but their leading equivalents do.

*Proof.* Clear all ratio denominators for both $h$ vectors with the same $a,M$, then increase the common allowed $M$ to dominate the same original pole error on $B$. The maximin statement follows from 96.1. Both matrices are similar to the identical $aJ+(Me^{-b_1}-a)P$, so their entire auxiliary transfer spectra and multiplicities, before and after normalization, coincide for every vector parameter in the neighborhood. On $\operatorname{ran}U$ its eigenvalue is $\lambda$; on $\ker U$ the two eigenvalues are $\mu\zeta,\mu\zeta^2$. Formula (96.3) gives the same leading amplitude $4/5$, so $G,\widetilde c,\mathsf H$, the saddle inverse and $C_x$ agree identically as functions, not only at the selected endpoints.

These spectra also give identical normalized first subsidiary pole ratios $r\zeta,r\zeta^2$ in the physical product partition. Indeed, writing $\widehat c_k=3^{-1}\sum_jc_j\zeta^{-kj}$ and $\mathscr Z(z)=\sum_{n\ge0}Z_n(\mathbf b)z^n$, the exact product generating function is

$$
 \sum_{n\ge0}\widetilde Z_n(\mathbf b)z^n
 =\frac45\left[\mathscr Z(\lambda z)
                 +\sum_{k=1}^2\widehat c_k\mathscr Z(\mu\zeta^k z)\right].
\tag{96.22}
$$

For each displayed profile both nonzero-frequency Fourier coefficients are nonzero. Since $r>\sigma$, the original remainder is analytic beyond all three displayed simple poles; their distinct locations preclude cancellation. Relative to the common leading base $e^{\mathcal P}\lambda$, the subsidiary bases are precisely $r\zeta,r\zeta^2$, with simple poles in both products. The start/free-end projections, and hence their residues, differ.

Choose the rational grid, fitted slope, saddle neighborhood and endpoint pair as in 96.3 using their common $G,\widetilde c,r$. The prior is therefore identical. Use the larger physical bound $L$ for the two supports; first fix a common sufficiently large $\gamma$, then use its common $\delta$ in (96.16) to choose one $l$. Consequently (96.10) is literally the same observation function of the scalar score for both experiments at every synchronized horizon and under both temperatures. No bin is recentered at either true threshold. Apply the full-progression proof of 96.3 to their two displayed profiles: one has $H=\{1\}$ and coefficient $-c_1=1/2$, the other $H'=\{2\}$. This gives (96.21) and the reversed and zero cases. Common lattice subsequences from (96.18) may also be used for both, since both threshold translations vanish. Finally (96.11) and the common leading partition functions give the common leading equivalent of $K_n,K'_n$. Thus exactly matched maximin, pressure, leading and normalized subsidiary spectral data leave different losses under the same nominal observation rule. $\square$

**定理 96.5 (Sharp auxiliary-state bound for the full partition profile).** For any $m\ge2$ choose a residue $j_0$ and rational $0<v<1$, and set $c_{j_0}=-v$, $c_j=v/(m-1)$ otherwise, $h_j=1+c_j$. At any one fixed real temperature with $t>a$, the exact auxiliary start/free-end partition of 96.1 has minimum linear realization dimension $m$. In particular no weighted finite graph with fewer than $m$ vertices, a specified start and free terminal vertex, realizes this full sequence. The same lower bound holds for any finite-dimensional rival sequence agreeing with it through its full first periodic term up to $o(\mu^n)$:

$$
 Y_n=A\lambda^n+A c_{n\bmod m}\mu^n+o(\mu^n),\qquad
 A=H_0/h_0>0,\quad \lambda=t+(m-1)a,\quad \mu=t-a>0.
\tag{96.23}
$$

The positive finite $m$-state graph constructed above attains the bound.

*Proof.* With $\zeta=e^{2\pi i/m}$ and the Fourier normalization $\widehat c_k=m^{-1}\sum_jc_j\zeta^{-kj}$,

$$
 \widehat c_0=0,\qquad
 \widehat c_k=-\frac{v}{m-1}\zeta^{-kj_0}\ne0\quad(1\le k<m).
\tag{96.24}
$$

Thus the exact $F_n$ is a sum of $m$ exponentials with nonzero amplitudes and pairwise distinct bases $\lambda,\mu\zeta,\ldots,\mu\zeta^{m-1}$; $0<\mu<\lambda$. Its $m\times m$ Hankel matrix $(F_{i+j})_{0\le i,j<m}$ factors as $VDV^{\mathsf T}$, where $V$ is the Vandermonde matrix on these bases and $D$ is the diagonal matrix of nonzero amplitudes. Both are invertible, so the Hankel rank is $m$. Any realization $u^{\mathsf T}B^n v_*$ of dimension $s$ factors that same matrix through the $s$ columns $(u^{\mathsf T}B^i)$ and rows $(B^jv_*)$, hence $s\ge m$. A graph with $s$ vertices is such a realization, including the specified-start/free-end case $u=e_i$, $v_*=\mathbf1$.

For the asymptotic assertion let $Q(z)=\sum_{k=0}^s q_kz^k$ be the monic characteristic polynomial of a dimension-$s$ rival. Cayley–Hamilton gives $\sum_kq_kY_{n+k}=0$. Insert (96.23), divide first by $\lambda^n$ and let $n\to\infty$ to obtain $Q(\lambda)=0$. This cancels its leading term exactly. Next divide by $\mu^n$ and take limits along each residue $j$ to obtain $\sum_kq_k\mu^kc_{j+k}=0$. Fourier transformation in $j$ gives $\widehat c_lQ(\mu\zeta^l)=0$ for every $1\le l<m$. By (96.24) all these roots occur. Together with $\lambda$ they are $m$ distinct roots, so $s\ge m$. This bound concerns the full signed periodic partition profile; a Bayes zero/nonzero sign pattern alone is a different realization problem and is not assigned this bound. $\square$

The four fixed proof inputs for this repo-derived append are `fixed-prior-periodic-binning.txt` (SHA-256 `9190e53400707f7d6809aecb22d4a0891cb1725d6759a4c6151eddf49e4263a5`), `periodic-binning-uniform-nominal-bin.txt` (`d1927a2c8f7f685a2d55d71caddc38591095a182095c20e328c7e6de4cf98d0d`), `periodic-binning-matched-transfer.txt` (`9ba6f8a2054b026c59d33a8ecee25693f6c0efe48c9a1698ddff515ffd01b426`), and `periodic-binning-transfer-dimension.txt` (`6180d76d81960f07edb69fab8c22aab039bc7bdea221134116cf5e9edb265c77`). The second input supplies the actual nominal-bin refinement used throughout 96.3–96.4. All new arguments are included above, using only the permitted preceding results and repository instructions. The local writing and ingestion skills were used directly, without other agents, oracle calls, neighboring research or Lean. Earlier text, atom identities, source metadata, authorship, licenses and context versions are retained. The new claims remain outstanding in the source ledger, with no assertion of formal verification, frozen coverage, or a universal Q6.1 or Q6.2 conclusion.

## 追加锚（本行以下为增补区）

## 97. Oriented cycle drift, finite physical search and the critical width dichotomy

This append starts from `492921f05a940b2b80d5d01402bcd624515d0f85`. It uses the literal offline game of Meyerovitch and Young, *Rationality and computability of the covering radius for sofic shifts*, [arXiv:2603.21449v1, §4, equation (6)](https://arxiv.org/html/2603.21449v1#S4.E6) and [Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1). Alice has a finite primitive directed multigraph $G_A$, with prescribed start $v_0$ and free terminal vertex; parallel edges retain their identities. Bob has the complete two-vertex directed graph with both loops and both endpoints free. Every Alice edge $e$ has its actual matrix $Q_e\in K^{2\times2}$, where $K=\mathbb Q(\sqrt2)$ in its positive real embedding. No choice of Bob's response is made available to Alice before her whole word is fixed.

For a legal Alice word $w=e_1\cdots e_n$, start $A=(0,0)$ and iterate

$$
A'_j=\min_{i=0,1}(A_i+Q_e(i,j)),\quad x=A_0-A_1,\quad m=(A_0+A_1)/2,\quad W(w)=m-|x|/2.
\tag{97.1}
$$

Splitting a Bob walk at its last edge proves this recurrence by induction, and the last minimum is over both physical terminal states. Put $V_n=\max_{w:v_0,\,|w|=n}W(w)/n$; $V$ denotes its limiting value. All transitions below have physical duration one. The two-state normal form in §63 is used for arbitrarily many matrices here. The discrete projection of cycle displacements and finite-history refinement in [Theory volume I, §24](MEYEROVITCH_YOUNG_ASSIGNMENT_THRESHOLD_AND_COUPLED_ROTATION.md#24-cycle-displacement-and-finite-history-for-the-closed-threshold) are antecedents for guarded two-coordinate viability with virtual starts; the present statements concern physical zero-start scores, signed one-coordinate lifts and exact weighted values.

**Theorem 97.1 (Sign or discrete drift gives finite physical search).** For each nonconstant uncut branch of $Q_e$, write $x'=s_ex+k_e$, $s_e\in\{1,-1\}$, on its closed uncut interval. Form the orientation lift with vertices $(v,o)$, $o\in\{1,-1\}$, and edge

$$
(v,o)\longrightarrow(w,o'),\qquad o'=os_e,\qquad d_{e,o}=o'k_e,
\tag{97.2}
$$

for every nonconstant edge $e:v\to w$. Constant projective maps contribute no lift edges. Suppose in every SCC of this finite lift either all directed simple cycle displacements have one weak sign, or their $\mathbb Q$-span has dimension at most one. Then the set of reachable physical profiles $(v,x)$ from $(v_0,0)$ is finite, with an effective a priori upper bound. Exact exploration using the original matrices terminates, computes $V\in K$ and exact closed threshold comparisons in $K$, and produces an eventually periodic legal Alice word attaining $V$. No restriction on the number of clipping bounds, on individual signs of edge shifts, or on reflections is imposed.

Proof. First derive all branches directly. For $Q=\begin{pmatrix}a&b\\c&d\end{pmatrix}$ set $\alpha=c-a$, $\beta=d-b$, $l=\min(\alpha,\beta)$, $u=\max(\alpha,\beta)$, $p(x)=\max(l,\min(u,x))$ and $\tau=\min(a+d,b+c)/2$. Taking the column minima in (97.1) gives

$$
x'=s p(x)+k,\qquad g_e(x):=m'-m=\tau-|x-p(x)|/2,
\tag{97.3}
$$

with $(s,k)=(1,a-d)$ for $\alpha>\beta$, and $(-1,c-b)$ for $\alpha<\beta$. For $\alpha=\beta$ the map is constant, with output $a-b=c-d$. For a nonconstant branch the endpoints $l,u$ are uncut, including ties; each strict clip outside $[l,u]$ resets $x$ to one of two fixed outputs. Thus all reset outputs lie in $K$ and form a finite list with their target Alice vertices. The gain depends only on $(e,x)$, not on $m$.

Let $B=\max_{e,i}|Q_e(i,0)-Q_e(i,1)|$. If $i_j$ minimizes column $j$, then $x'\le Q_e(i_1,0)-Q_e(i_1,1)$ and $x'\ge Q_e(i_0,0)-Q_e(i_0,1)$. Consequently $|x|\le B$ at every physical time, including the zero start, and every reset output is in this interval.

Between resets initialize $o=1$ and put $y=ox$. Equation (97.2) gives $y'=y+d_{e,o}$ and $|y|\le B$. Fix an entry oriented vertex and entry value in a component $C$. Delete directed simple cycles from any internal path as an additive identity, leaving a vertex-simple path $P$ with the same endpoints. If $C_1,\ldots,C_t$ are the simple directed cycles, its displacement is

$$
d(P)+\sum_{j=1}^t n_jd(C_j),\qquad n_j\in\mathbb Z_{\ge0}.
\tag{97.4}
$$

This deletion makes no assertion that the shortened path satisfies guards. Let $D_C$ bound $|d(P)|$ over the finite simple-path list, including empty paths. The original endpoints give $|\sum_jn_jd(C_j)|\le2B+D_C$. In a one-sign component let $\epsilon_C$ be the least nonzero $|d(C_j)|$; at most $\lfloor(2B+D_C)/\epsilon_C\rfloor$ nonzero cycle summands occur. Zero cycles add nothing. If every cycle is zero the simple-path list alone suffices. In a rank-one component, clearing denominators in the rational multiples of one nonzero cycle gives $c_C>0$ in $K$ with every cycle shift in $c_C\mathbb Z$. Then the excess in (97.4) is $\ell c_C$ with $|\ell|\le\lfloor(2B+D_C)/c_C\rfloor$. This gives finite, exactly enumerable internal shift lists, retaining endpoint vertices.

The condensation graph is a finite DAG. From each reset seed, or the zero seed, an uncut segment visits each component at most once. Combine its finite internal lists with the finitely many intercomponent edges along all DAG routes. This produces a finite over-cover of all $(v,o,y)$, hence of $(v,x)$ by $x=oy$. Starting each segment with orientation $1$ loses no physical trajectory. Apply the actual column minima, including all strict clips and endpoint ties, in breadth-first search from $(v_0,0)$; the over-cover proves termination and is not used to admit infeasible paths. Exact equality and order in $K$ decide every transition. Label it with $g_e(x)$ and duration one.

Let $\lambda$ be the maximum mean of a reachable directed simple cycle of the resulting finite weighted graph. There is a reachable cycle because arbitrary physical horizons exist. Deleting cycles from a path leaves a bounded-length residual path, so its total gain is at most $n\lambda+O(1)$. Reach a maximizing cycle from the actual start and repeat its physical edge word. The profile returns after each circuit; every intermediate horizon differs from $n\lambda$ by $O(1)$. Finally $W=m-|x|/2$ differs from accumulated mean gain by at most $B/2$. These two bounds prove $V_n\to\lambda$, attainment and $V=\lambda\in K$. Finite cycle enumeration computes it exactly. A freely chosen Alice start has the same limit: fixed primitive connectors reach each vertex, and monotonicity and additive homogeneity of the minima imply $\|F_w(A)-F_w(\widetilde A)\|_\infty\le\|A-\widetilde A\|_\infty$, so a bounded connector and its resulting profile change scores by a bounded amount. This also identifies the rate with the original free-start Q6.1 convention.

**Proposition 97.2 (Norm height cutoff, effective test and exponential exploration).** Under Theorem 97.1 choose an integer $D\ge1$ clearing denominators and an integer $H\ge1$ so that every lifted shift, signed reset seed and $B$ has form $(a_0+a_1\sqrt2)/D$ with $|a_i|\le H$. Let $N=2|V_A|$. Every reachable $x$ has scaled integer coefficients bounded by

$$
L=H+NH+N\bigl[NH+9N^2(N+2)H^3\bigr].
\tag{97.5}
$$

There are at most $|V_A|(2L+1)^2$ reachable physical profiles. The SCC hypothesis has a polynomial-time exact graph and rational-linear-algebra test; for binary input the stated explicit state bound is singly exponential. This exponential order can be necessary for enumerating reachable profiles, without being necessary for a different algorithm computing the value.

Proof. A simple path or cycle has at most $N$ edges, scaled coefficients bounded by $NH$, and absolute displacement at most $3NH/D$. For a nonzero integer pair with $|c_i|\le NH$,

$$
1\le|c_0^2-2c_1^2|=|c_0+c_1\sqrt2|\,|c_0-c_1\sqrt2|,
\qquad |c_0+c_1\sqrt2|\ge(3NH)^{-1}.
\tag{97.6}
$$

Also $2B+3NH/D\le3(N+2)H/D$. Therefore in a one-sign component (97.4) has at most $9N(N+2)H^2$ nonzero cycle summands, whose total scaled coefficients are bounded by $9N^2(N+2)H^3$. A zero shift has both coefficients zero. In a nonzero rank-one component divide one simple cycle's integer coefficient vector by its coordinate gcd to obtain a primitive vector $u$, with $|u_i|\le NH$. Every integer vector on its rational line equals $\ell u$ for an integer $\ell$: Bézout applied to $u$ makes this scalar integral. By (97.6) applied to $u$, the bounded excess has $|\ell|\le9N(N+2)H^2$, giving the same coefficient bound. Rank zero has no excess.

An uncut segment uses at most $N$ components and $N-1$ crossing edges. Add its seed, the crossing-edge coefficient bound $NH$, and at most $N$ internal contributions consisting of a simple path and the preceding cycle excess. This is exactly (97.5); changing orientation preserves the bound. Taking all integer coefficient pairs in $[-L,L]^2$ gives the claimed over-cover, including reset segments of length zero.

For the hypothesis test, find negative cycles with weights $d_e$ and with weights $-d_e$ by the finite shortest-path relaxation algorithm. Absence of a negative cycle in one of the two tests is exactly the one-weak-sign condition. For the rank test choose directed root paths of shifts $h_v$ inside an SCC and put $r_e=d_e+h_v-h_w$ for each internal $e:v\to w$. Potential terms telescope on cycles. Conversely, append a fixed return path from $w$ to the root to the two paths with shifts $h_v+d_e$ and $h_w$; the difference of the resulting closed-walk shifts is $r_e$. Decomposition of closed walks into simple cycles proves equality of the rational spans of the $r_e$ and cycle shifts. Compute its rank in the two rational coordinates of $K$. Path lengths, rational bit lengths and exact sign comparisons via integer squares are polynomial in the input length. A common denominator and $H$ can be chosen with $D,H\le2^{O(s)}$ for binary input length $s$, while $N=O(s)$, so (97.5) is singly exponential. The maximum cycle mean can also be computed in polynomial time in the size and bit length of the explicit graph, for example by the usual length-indexed maximum-path dynamic program.

For the lower example take one primitive Alice vertex with one loop, shift $k=2^{-b}$, uncut gain zero, and radius $1$. Its actual matrix is

$$
Q=\begin{pmatrix}k/2&k/2+1\\-k/2+1&-k/2\end{pmatrix}.
\tag{97.7}
$$

Direct minima give $x_j=\min(1,j2^{-b})$ from zero: exactly $2^b+1$ profiles for input bit length $O(b)$. Its two lift loops have one sign each. Once $x=1$ the mean gain is $-k/2$, so its value is directly $-k/2$ despite the exponential explicit search. The upper count and this example concern state enumeration, not a general lower bound on exact value computation.

**Theorem 97.3 (Wide-guard converse with the same graph and uncut rewards).** Fix the primitive Alice graph, its prescribed start, every nonconstant uncut action $s_ex+k_e$ and its constant uncut mean gain $\tau_e$, and any constant matrices. If an SCC of the orientation lift has both positive and negative cycle displacements and rational cycle rank two, then these same data admit physical matrices over $K$ with sufficiently wide guards and infinitely many reachable profiles. No new Alice edges are needed. Thus Theorem 97.1 is an exact criterion, based on this lift alone, for finiteness for every choice of physical guard widths. Failure of the test need not make a particular narrow-guard instance infinite.

Proof. At a fixed lifted vertex in the bad SCC, transport a positive cycle to that vertex by fixed directed connectors and repeat the cycle enough times to dominate the connectors; do the same for a negative cycle. This gives positive and negative closed-walk shifts there. Moreover every original cycle shift belongs to the rational span of shifts of closed walks based there: subtract the shift of its two connectors without that cycle from the shift with the cycle inserted. Fix a positive based shift $p$ and a negative based shift $n$. If $n/p$ is irrational use them. Otherwise rank two gives a based closed walk of shift $h$ irrational relative to $p$; following it by sufficiently many copies of the negative walk makes its shift negative while preserving that irrationality. We obtain two actual closed edge words at one lifted vertex with shifts $p,-q$, $p,q>0$, $p/q\notin\mathbb Q$. Both return the lifted orientation.

For each nonconstant edge use a common large $R\in K$, $R>0$, and the actual matrix

$$
Q_e(R)=\begin{pmatrix}\tau_e+k_e/2&\tau_e+k_e/2+R\\
\tau_e-k_e/2+R&\tau_e-k_e/2\end{pmatrix}
\tag{97.8}
$$

when $s_e=1$; exchange its two input rows when $s_e=-1$. Direct minima give

$$
x'=\operatorname{clip}_{[-R,R]}(s_ex+k_e),\qquad
m'-m=\tau_e-\tfrac12|s_ex+k_e-x'|.
\tag{97.9}
$$

Thus every uncut affine action and uncut reward is unchanged, with strict clips still resets. Retain the original constant matrices. Choose a fixed Alice connector from $v_0$ to the underlying vertex of the two closed words. Compute it from physical $x=0$ using the affine actions on nonconstant steps and the original constant maps otherwise, before choosing $R$. Choose orientation bookkeeping along this connector to end in the selected lifted orientation; its initial sign is arbitrary and signs may restart at constants. This is bookkeeping only and changes no physical score. Let its final signed difference be $y_0$.

At macro endpoints in $[y_0,y_0+p+q)$ use the positive word if $y<y_0+q$ and the negative word otherwise. The return map is addition of $p$ modulo $p+q$. Irrationality makes all its iterates distinct. There are only finitely many within-word affine isometries; their images of the closed starting band have a finite absolute bound. Choose $R$ strictly larger than this bound, the connector's intermediate absolute differences, and all within-row column differences of retained constant matrices. All intended nonconstant steps are physically uncut, and the actual constant steps agree with the computed connector. Hence every constructed macro endpoint is physically attained from zero, and infinitely many $(v,x)$ are distinct. This proves the converse on the same graph and with the same uncut rewards. It is a reachability obstruction, not an impossibility theorem for computing the one limiting value.

**Proposition 97.4 (Optional probes distinguish future literal scores).** To the wide witness of Theorem 97.3 one may separately add two rank-one probe loops at its macro vertex. The resulting game has no deterministic finite-state exact representation of all legal word scores by accumulated additive rewards and a state-dependent terminal correction, even allowing arbitrary real rewards. The uncut lift is unchanged by the probes. This assertion concerns the enlarged graph; Theorem 97.3 itself needs no probes or added edges.

Proof. Its profiles satisfy $|x|\le R$ by the choice of $R$. Choose $C\in K$ with $C>2R$. Probe $j\in\{0,1\}$ has both columns equal, entry $-C$ on input row $j$ and $0$ on the other row. The designated row strictly minimizes both columns, so its exact score is $A_j-C$ and its output difference is zero. Relative to the prefix's own score $\min(A_0,A_1)$, the two one-probe increments are

$$
\bigl(-C+\max(x,0),\;-C+\max(-x,0)\bigr).
\tag{97.10}
$$

Their difference is $x$, so the infinitely many macro profiles have distinct future incremental score maps. In a deterministic finite-state additive representation, subtracting the output on a prefix from the output on its extension cancels all previously accumulated rewards. The remainder depends only on the current state, the suffix and the two terminal corrections. At one Alice vertex there can be only finitely many such maps, contradicting (97.10). Both probe maps are constant, so they add no uncut lift edges. Adding loops preserves Alice primitivity; Bob is still the same complete graph. This excludes finite additive scoring realizations of all words for this optional extension, and supplies no general lower bound for algorithms computing $V$.

**Theorem 97.5 (Interior dual slope and wide-radius equality).** For a second family fix the primitive Alice graph and $d_e,t_e\in K$, and use (97.8) with $s_e=1$, $k_e=d_e$, $\tau_e=t_e$ on every edge. Denote its literal value at radius $R>0$ in $K$ by $V_R$. Over all directed simple Alice cycles put

$$
\Lambda=\min_{h\in[-1/2,1/2]}\max_C\frac{\sum_{e\in C}(t_e-hd_e)}{|C|}.
\tag{97.11}
$$

Assume an interior minimizer exists; choose one $h\in K$ with $|h|<1/2$. There are $U:V_A\to K$ and $c_e\ge0$ in $K$ with

$$
t_e-hd_e=\Lambda+U(w)-U(v)-c_e\quad(e:v\to w).
\tag{97.12}
$$

Call the zero-slack subgraph critical. Always $V_R\le\Lambda$. If a critical SCC contains a nonempty zero-displacement closed word, or contains cycles with opposite displacement signs, then $V_R=\Lambda$ for all sufficiently large $R$. Otherwise every cyclic critical SCC has all its simple cycle shifts strictly positive or all strictly negative, and the strict quantitative alternative in Theorem 97.6 holds at every finite radius. These alternatives are decidable by finite simple-cycle checks.

Proof. Formula (97.11) is a finite maximum of affine functions, so its minimum and a minimizer are found exactly from endpoints, intersections and any flat minimizing interval. All breakpoints lie in $K$; an interior minimizing interval has a point in $K$. For $h$ as stated, the weights $t_e-hd_e-\Lambda$ have no positive cycle. Fix a root and let $U(w)$ be the maximum weight of a path from it to $w$. Cycles of nonpositive weight can be deleted, so simple paths give this finite maximum in $K$. Appending an edge shows (97.12) with $c_e\ge0$. Summing around a maximizing cycle gives $\sum c_e=0$, so all its edges are critical. Conversely every all-critical cycle maximizes the tilted mean.

For a physical step let $z=x+d_e-x'$. Equation (97.9) and (97.12) give the exact identity

$$
m'-m=\Lambda+U(w)-U(v)+h(x'-x)-c_e+hz-|z|/2.
\tag{97.13}
$$

Write $\delta=1/2-|h|>0$. The last terms lose at least $c_e+\delta|z|$. Summing (97.13) telescopes $U$ and $hx$; at fixed $R$ their boundary terms and the actual terminal correction $-|x|/2$ are bounded. This proves the upper rate bound uniformly over physical words. Here is also a direct proof of the limiting-value convention. Let $M_n$ be the maximum literal score with Alice start free, and $T$ the maximum absolute physical matrix entry at this fixed radius. After a prefix of score $W$, its row entries lie in $[W,W+R]$, so monotonicity and homogeneity give $M_{n+m}\le M_n+M_m+R$. Primitivity gives a common connector length $r$ between all Alice vertex pairs. Concatenating maximizing words with such a connector gives $M_{n+r+m}\ge M_n+M_m-rT$. Extending or truncating one edge changes an optimum by at most $T$, hence $M_{n+m}\ge M_n+M_m-2rT$. Thus $|M_{n+m}-M_n-M_m|\le C_R$ for a fixed $C_R$. Repeated concatenation in blocks of any fixed length $j$, with a bounded remainder, places the lower and upper limiting rates between $(M_j-C_R)/j$ and $(M_j+C_R)/j$. Their difference is at most $2C_R/j$ for every $j$, proving convergence. A connector of length $r$ from $v_0$ reaches the start of an optimal length-$(n-r)$ word, so the prescribed-start optimum is between $M_n-2rT$ and $M_n$ for $n\ge r$. Its limit is the same $V_R$.

A critical closed word with zero shift has bounded intermediate displacements under arbitrary repetition. Prepend any fixed connector from $v_0$ and take $R$ large enough for this connector and all repeated-word offsets. All steps are uncut, and (97.13) then gives $W=n\Lambda+O(1)$. If one critical SCC has positive and negative cycles, critical directed connectors inside that SCC transport sufficiently many repetitions to two closed critical words at a common vertex, of shifts $p,-q$ with $p,q>0$. From the fixed connector's endpoint $x_0$, use the positive word below $x_0+q$ and the negative word above, in $[x_0,x_0+p+q)$. All internal offsets are bounded, so this is uncut for all sufficiently large $R$. Every used edge has zero slack and again $W=n\Lambda+O(1)$. The rules specify a fixed legal Alice word via the exact prefix recurrence; they require no observation of Bob's chosen response. If $p/q$ is irrational, infinitely many profiles are attained and this word is aperiodic: an eventually periodic uncut edge word in a bounded interval must have zero period shift and only finitely many profiles.

Finally, decomposing a nonempty zero-shift closed word into simple cycles gives either a zero-shift simple cycle or cycles of opposite signs in its SCC. If neither occurs, each cyclic critical SCC has one strict sign on all its simple cycles. This proves exhaustiveness of the alternatives; mixed signs in different critical SCCs belong to the separated alternative, not to the equality construction.

**Theorem 97.6 (Separated critical components have exactly a reciprocal-width gap).** Under the interior-slope hypotheses of Theorem 97.5, suppose every cyclic critical SCC has one strict sign on its simple cycle shifts. Let $a=|V_A|$, $d_{\max}=\max_e|d_e|$, and let $\mu>0$ be the minimum of $|\sum_Cd_e|/|C|$ over critical simple cycles (use $1$ if there are none). Let $c_0$ be the least positive slack on noncritical edges (use $1$ if none exist). Put

$$
A_R=a(a+1)+\frac{a(2R+a d_{\max})}{\mu},\qquad
\varepsilon_R=\min\left(\frac{c_0}{A_R+1},\;\mu\delta\right),\qquad \delta=\tfrac12-|h|.
\tag{97.14}
$$

For every finite $R>0$, $V_R\le\Lambda-\varepsilon_R<\Lambda$. There are computable constants $\kappa,B_1,R_0>0$, independent of $R$, such that

$$
\frac{\kappa}{R}\le\Lambda-V_R\le\frac{B_1}{R}\qquad(R\ge R_0,\ R\in K).
\tag{97.15}
$$

Thus the preceding equality alternative and this separated alternative form an exact wide-radius dichotomy. The theorem does not assert $V_R\in K$ for arbitrary finite $R$ in the separated case.

Proof. In a consecutive critical run, the critical condensation DAG visits at most $a$ SCCs, with at most $a-1$ crossing edges. In one internal piece, delete simple cycles, leaving a path of at most $a$ steps and displacement at most $a d_{\max}$. The cycles have one strict sign. If $Z_i$ is the sum of $|z|$ in that piece, the physical displacement identity $\sum d_e=x_{\rm end}-x_{\rm start}+\sum z$ bounds the absolute sum of its deleted cycle shifts by $2R+a d_{\max}+Z_i$. Their total length is at most this quantity divided by $\mu$. The internal length is therefore at most

$$
a+(2R+a d_{\max}+Z_i)/\mu.
\tag{97.16}
$$

For acyclic pieces the same bound holds without deleted cycles. Sum (97.16) over the at most $a$ pieces and add crossings to bound each critical run by $A_R+Z_{\rm run}/\mu$. A physical length-$n$ word with $k$ noncritical steps and total clipped amount $Z$ has at most $k+1$ critical runs, hence

$$
n\le(A_R+1)k+A_R+Z/\mu.
\tag{97.17}
$$

By (97.13) the cumulative loss from $n\Lambda$, apart from bounded boundary terms at fixed $R$, is at least $c_0k+\delta Z\ge\varepsilon_R(n-A_R)$. Taking the maximum over all words and then the limiting rate proves the strict upper bound in (97.14). In particular write $A_R=\alpha R+\beta$ with $\alpha=2a/\mu$ and $\beta=a(a+1)+a^2d_{\max}/\mu$. For $R\ge1$,

$$
\varepsilon_R\ge\frac{\kappa}{R},\qquad
\kappa=\min\left(\frac{c_0}{\alpha+\beta+1},\;\mu\delta\right)>0.
\tag{97.18}
$$

For the matching construction, interior optimality in (97.11) implies that zero belongs to the convex hull of the slopes of its active cycle lines: otherwise moving $h$ slightly toward decreasing all active lines decreases their finite maximum, since inactive lines have positive separation. In the separated case no active cycle has zero displacement. There must therefore be maximizing cycles $P,N$ of total shifts $p>0,-q<0$, based at vertices $u,v$ in different critical SCCs. Choose fixed physical directed paths $J:u\to v$ and $H:v\to u$ in the original strongly connected Alice graph. Let $d_0$ be their combined displacement and $L_0$ their combined slack. Both cycles are critical. Also $L_0>0$: if both paths had zero total slack, every edge on them would be critical and the two cycles would lie in the same critical SCC.

For large integers $k$ set $\ell=\lfloor(kp+d_0)/q\rfloor\ge0$ and $D_k=kp+d_0-\ell q\in[0,q)$. At $u$ use the two actual physical closed words

$$
P^kJN^\ell H,\qquad P^kJN^{\ell+1}H,
\tag{97.19}
$$

of shifts $D_k$ and $D_k-q$. If $D_k=0$, repeat the first. Otherwise, after a fixed connector from $v_0$ with endpoint $x_0$, keep macro endpoints in $[x_0,x_0+q)$: use the first word below $x_0+q-D_k$, and the second at or above it. This is addition of $D_k$ modulo $q$. Since $\ell=O(k)$, the finite prefix shifts inside $P,N,J,H$ give a computable constant $C\ge1$ such that every absolute physical prefix difference in this construction, including the initial connector and all starts in the band, is at most $C(k+1)$. For example bound each repeated cycle by its repetition count times its absolute total shift plus its maximum within-cycle prefix shift, and add the fixed connector and band bounds; all these constants are independent of $R,k$.

For sufficiently large $R$ choose $k=\lfloor R/(2C)\rfloor$ large enough that $\ell\ge0$. Since $C(k+1)\le R$ for $R\ge2C$, every step is physically uncut. Both macro words have length at least $k$ and exactly $L_0$ slack; no guards or actual matrices have been substituted by virtual jumps. At fixed $R$ the initial connector and an unfinished macro word contribute bounded terms. In (97.13) the complete macro words have total slack at most $L_0n/k+O_R(1)$ and no clipping; telescoping and the free-endpoint correction therefore give $V_R\ge\Lambda-L_0/k$. For $R\ge4C$, $k\ge R/(4C)$, so (97.15) holds with $B_1=4CL_0$ and a computable $R_0$ absorbing the earlier thresholds. This proves both quantitative orders using legal duration-one physical words and literal offline Bob minima.

### 97.7. Sources, exact replay and scope

This repo-derived continuation expands the three supplied ordinary proof inputs in `/Users/macstudio/omega/research/crossdomain-open-anchor-01a1da1d/petz-q61-frontier-20261206/oriented-cycles/`: `proof.txt` supplies 97.1 and 97.3–97.4; `coefficient-cutoff.txt` supplies 97.2; `critical-cycle-clip-width.txt` supplies 97.5–97.6. Their SHA-256 hashes are respectively `c4dd8818a7ec1038411430d961b1ca4ea6266479ce29dda3fd3c46d0fae26a24`, `cd8301cdc1544de2eea38ff8580d7538edfff4f57135a65c96001d29dbc2642b`, and `f890aaf0b20d280704364e615700a8680a00d72ddb88548a27bc5d8a63e71ea3`. The formulas and complete direct arguments are included above. The normal form and literal endpoint convention are those of §63; the componentwise cycle-span reduction has the discrete-projection antecedent in Theory volume I §24. The game and original question belong to Meyerovitch and Young as cited at the start of this section.

The supplied `replay.py` (SHA-256 `3b39fd16071dafa99858c66e648da88aeba5de506405b49424cf5b0193a809d3`) was actually executed with exact rational pairs for $a+b\sqrt2$, and its stdout was compared byte for byte with `replay-output.txt` (SHA-256 `27faff6c22e9af7cc51bdb38305f339e76509522f6daf96af18a08f07fcec012`). It reports 14 reachable profiles and 35 transitions in a reflected, rank-two but sign-definite fixture with exact value $\sqrt2/2$; it independently checks the literal free-endpoint Bob minimum on 231 physical Alice words through horizon five, and checks 1,001 distinct attained phases in the mixed-sign wide fixture. The script's transition inequalities and attained loop certify that fixture's value. These finite checks corroborate the physical recurrence; the all-input finiteness, infinitude and width estimates rest on the proofs above. In particular the supplied replay does not enumerate the critical-width dichotomy or establish infinite orbits merely by a finite sample. Essential replay and intake logs, input hashes and the canonical claim-byte map are preserved in the assigned implementation attempt.

Sharpness here concerns explicit reachable-profile enumeration and, only after the explicitly optional probes, deterministic finite additive representations of all word scores. It does not rule out another exact algorithm for a single limiting value, prove universal quadratic-field membership, or resolve the unrestricted Q6.1 assertions or Q6.2. This append used the local Theory writing and intake skills as sole writer, without other agents, writes outside the assigned checkout and attempt, commits or Lean. Earlier manuscript bytes, atom identities, context versions, authorship and source licenses are retained; the new formalizable claims remain outstanding for the owner's review and subsequent formal work.

## 追加锚（本行以下为增补区）

## 98. Exact finite-width two-speed relaxation and the irrational plateau

Fix $K=\mathbb Q(\sqrt2)$, two positive loop speeds $p\le q$, width $L=2R>0$, and positive switch costs $c_A,c_B$ with $C=c_A+c_B$. Alice has a $+p$ loop at $A$, a $-q$ loop at $B$, and the two zero-displacement switches. Bob has the original complete two-vertex graph, with both endpoints free. The Alice start is a prescribed vertex $v_0\in\{A,B\}$ and the initial physical difference is $x=0$; the terminal Alice vertex and terminal Bob vertex remain free. A loop loses half its actual clipping, a switch loses its displayed cost, and the physical terminal correction is $|x|/2$. Write $V_R(v_0)$ for the limiting literal payoff per edge, and write $\mathcal L(w)$ for the negative of the literal payoff of a word $w$.

Put

$$
M=\left\lfloor\frac Lq\right\rfloor,\qquad r=L-Mq,\qquad\epsilon=q-r,\qquad
D_0=2+\left(1+\frac qp\right)M,\qquad D_1=2+\frac Lp+M+1,
$$

and

$$
v_0^*=\frac C{D_0},\qquad v_1^*=\frac{C+\epsilon/2}{D_1},\qquad
v^*=\min\left(\frac p2,v_0^*,v_1^*\right).
\tag{98.1}
$$

**Theorem 98.1 (All-words relaxation bound).** For every $n$ and every legal length-$n$ Alice word from the prescribed start, with the literal offline free-endpoint Bob minimum,

$$
\mathcal L(w)\ge v^*n-O_R(1).
\tag{98.2}
$$

Consequently the limiting value exists in the usual primitive finite-width game and

$$
V_R(v_0)\le-v^*.
\tag{98.3}
$$

The constant in (98.2) depends on $R,p,q,C$ and the prescribed finite connector, but not on $n$ or on the word.

**Proof.** Discard a leading and a trailing loop-only piece and at most two switches, and parse the rest into complete rounds, each containing an $A$ run, both switches, and a $B$ run. Let $a,b$ be the two loop counts in a round, let $z_A,z_B\ge0$ be its actual clipping amounts, and let $x_i,x_o$ be its physical endpoints. Then

$$
x_o-x_i=pa-qb-z_A+z_B,
$$

and its loss minus $v^*$ times its duration is

$$
C-v^*\left[2+\left(1+\frac qp\right)b\right]
+\left(\frac12-\frac{v^*}p\right)z_A
+\left(\frac12+\frac{v^*}p\right)z_B
-\frac{v^*}p(x_o-x_i).
\tag{98.4}
$$

The last term telescopes. For $0\le b\le M$, the non-telescoping part is minimized at $b=M$ and is nonnegative because $v^*\le v_0^*$. For $b\ge M+1$, $z_B\ge qb-L$ and the slope in $b$ is $q/2-v^*\ge0$; at $b=M+1$ the expression is

$$
C+\frac\epsilon2-v^*D_1\ge0
$$

because $v^*\le v_1^*$. A loop-only piece of $a$ positive loops has clipping at least $pa-L$, hence loss at least $v^*a-L/2$; the same displacement estimate applies to a negative piece. The discarded switches and the terminal correction contribute only $O_R(1)$. Summing (98.4) proves (98.2). The literal finite-horizon maxima are almost additive up to a fixed connector cost, so their normalized limits exist; the same connector from $v_0$ to any maximizing entry word changes the total by $O_R(1)$, proving (98.3) for the prescribed start. $\square$

**Theorem 98.2 (Both attained branches).** If $r\ge p$ and $v_0^*\le\min(p/2,v_1^*)$, then

$$
V_R(v_0)=-v_0^*.
\tag{98.5}
$$

If $L/p$ is an integer, then the second branch is attained from every prescribed start whenever $v_1^*\le\min(p/2,v_0^*)$, and in the tie case $r\ge p$ and $L/p\in\mathbb Z$ one has $V_R(v_0)=-v^*$.

**Proof.** A fixed finite connector reaches $A$ and changes the normalized payoff by $O_R(1)$. Staying on the positive loop gives rate $-p/2$, so it realizes the first candidate whenever that candidate is minimal. For the sharper realization, execute maximal uncut positive sweeps and maximal uncut negative sweeps. Just before each negative sweep put $u=R-x\in[0,p)$. Since $r\ge p$, exactly $M$ negative loops are uncut; the following positive sweep returns to the same band. Over $t$ rounds, the clipping is zero and the displacement telescopes, so the average duration is

$$
2+M+\frac{qM}{p}=D_0.
$$

Both switches cost $C$, giving rate $-C/D_0=-v_0^*$. The finite prefix from $x=0$ and any prescribed starting vertex is harmless.

If $L/p\in\mathbb Z$, start a round at $A$ and $x=-R$. Take $L/p$ positive loops, both switches, and $M+1$ negative loops. The word returns to $x=-R$; its only clipping is the final amount $\epsilon$, so its loss is $C+\epsilon/2$ over $D_1$ edges and its rate is $-v_1^*$. A finite negative sweep and switch reaches this entry point from $x=0$ and from either prescribed vertex. Combine these lower bounds with (98.3). $\square$

**Proposition 98.3 (Irrational periodic exclusion on the strict plateau).** Assume $M\ge1$, $p/q\notin\mathbb Q$, $r\ge p$, and

$$
v_0^*<\min(p/2,v_1^*).
\tag{98.6}
$$

No ultimately periodic original Alice word, with either prescribed starting vertex and the literal free-endpoint Bob objective, has rate $-v_0^*$.

**Proof.** A period without both switches is eventually one-directional and has loss rate at least $p/2>v_0^*$. For a period containing switches, remove the telescoping term in (98.4). Every round deficit is nonnegative and is zero only if $b=M$ and $z_A=z_B=0$: for $b<M$ its slack is at least $v_0^*(1+q/p)$, while for $b>M$ its minimum is at least $(v_1^*-v_0^*)D_1>0$. If one cyclic round has $b\ne M$, repetition has a fixed positive density of slack. Otherwise every round has $b=M$; then a period with no clipping has displacement $pa-qM$, which is nonzero by irrationality. Repeating it therefore forces clipping linearly, and the positive coefficient of clipping in (98.4) again gives a strict excess over $v_0^*$. A finite prefix and the terminal correction do not alter the rate. $\square$

For the exact example $p=1$, $q=\sqrt2$, $L=4$, one has

$$
M=2,\quad r=4-2\sqrt2,\quad\epsilon=3\sqrt2-4,\quad
D_0=4+2\sqrt2,\quad D_1=9.
$$

Thus $v_0^*=C/(4+2\sqrt2)$ and $v_1^*=(C+(3\sqrt2-4)/2)/9$. For $C=1/4$, $v_0^*<v_1^*$ and the strict plateau is aperiodic; for $C=1$, $v_1^*<v_0^*$ and the nine-edge clipped cycle is periodic and attains $-v_1^*$.

**Theorem 98.4 (Strict positive gap just outside the uncut plateau).** Assume $M\ge1$, $p/q\notin\mathbb Q$, $r<p$, and (98.6). Then there is a computable $\Delta_R>0$ such that

$$
V_R(v_0)\le-v_0^*-\Delta_R.
\tag{98.7}
$$

**Proof.** Choose $\eta>0$ with $r+3\eta<p$. Rotation by $Mq$ modulo $p$ is irrational. Uniform minimality on the circle gives a $k$ such that no $k$ consecutive exact rotation phases lie in the closed arc $[-\eta,r+2\eta]$ modulo $p$. Consider $k$ consecutive rounds whose negative runs each have $b=M$. If their total clipping were at most $\eta$, each high deficit would lie in $[0,r+\eta]$, while the recurrence differs from the exact rotation by errors whose total size is at most $\eta$; all $k$ exact phases would then lie in the forbidden arc, a contradiction. Hence every block of $k$ complete rounds has either $b\ne M$ or clipping at least $\eta$.

Set

$$
\kappa_0=\frac12-\frac{v_0^*}{p}>0,\qquad
\gamma=\min\left(v_0^*\left(1+\frac qp\right),(v_1^*-v_0^*)D_1\right)>0,\qquad
\rho=\min(\gamma,\kappa_0\eta)>0.
$$

By (98.4), a complete block pays at least $\rho$ after the telescoping term, and all clipping pays at least $\kappa_0$ per unit. If $t$ is the number of complete rounds and $Z$ total clipping, then the displacement identity gives

$$
n\le D_0t+O_R(1)+KZ,\qquad K=\max\left(\frac1p,\frac q{p\epsilon}\right).
\tag{98.8}
$$

Indeed $b\le M+z_B/\epsilon$ in each round and $pa\le2R+qb+z_A$ after summing displacements; the two loop-only pieces obey the same estimate. Also

$$
\mathcal L(w)-v_0^*n\ge \rho\left\lfloor\frac tk\right\rfloor+\kappa_0Z-O_R(1).
\tag{98.9}
$$

For large $t$, replace the floor by $t/(2k)$. Equations (98.8)--(98.9) imply, for example, any

$$
0<\Delta_R<\frac12\min\left(\frac\rho{2kD_0},\frac{\kappa_0}{K}\right)
$$

is valid after enlarging the bounded term. Taking limiting rates proves (98.7), uniformly for every word from the prescribed start and with the original offline Bob minimum. $\square$

### 98.5. Source, replay and scope

The owner-approved source inputs are exact-width.txt (SHA-256 e8be335383c04125645ae765c7c344cd729873fa377b6433803f8a92869c0f43), replay.py (5948cd615e457894ce693f1bc311c7bd34765c21e080af608caabbdb7d98c7dd), and replay-output.txt (fd07f44b5ee5a5794172970cc60208f200e59467dd36a51fa7ac329fa0eb8143). The replay was executed with exact $a+b\sqrt2$ arithmetic and its stdout matched the supplied output byte for byte. It checks the 400-round uncut sector, the clipped nine-edge cycle, 231 literal physical words through horizon five, and 1,001 distinct mixed phases. Those finite checks corroborate the recurrence; (98.2), the periodic exclusion, and the strict gap are the all-word arguments above.

This is an ordinary mathematics append. It preserves the earlier manuscript bytes, authorship, numbering, source metadata, and licenses. It does not assert Lean verification, universal quadratic-field membership, or a solution of unrestricted Q6.1/Q6.2. The new claims remain outstanding for owner review.

## 追加锚（本行以下为增补区）

## 99. Sharp physical-profile threshold for two constant-speed components

We continue §98 in the two-component model of §97. Put
$K=\mathbb Q(\sqrt2)$, $0<p\le q$, $R>0$, and $L=2R$, with all
parameters in $K$. Alice has vertices $A,B$, loops $a,b$ with
$(d,t)=(p,0),(-q,0)$, and switches $s_{AB},s_{BA}$ with
$(d,t)=(0,-c_A),(0,-c_B)$, where $c_A,c_B>0$. Every edge has duration
one. Her initial vertex $v_*$ is fixed and her terminal vertex is free.
Bob has the complete two-state graph, including loops, and chooses
his whole path offline with both endpoints free. An edge $(d,t)$ has
physical payoff matrix

$$
M_{d,t,R}=\begin{pmatrix}
t+d/2&t+d/2+R\\
t-d/2+R&t-d/2
\end{pmatrix}.
$$

Start Bob's min-plus row at $(A_0,A_1)=(0,0)$. With
$x=A_0-A_1$ and $m=(A_0+A_1)/2$, the exact update and word score are

$$
x'=\operatorname{clip}_{[-R,R]}(x+d),\qquad
 g_e(x)=m'-m=t-\frac{|x+d-x'|}{2},\qquad
 F(w)=m-\frac{|x|}{2}.
$$

Thus $F(w)$ is the minimum over all Bob paths for that original Alice
word. Write $V_R=\lim_{n\to\infty}n^{-1}\max_{|w|=n}F(w)$, taking the
horizon limit at fixed $R$. A physical projective profile is $(v,x)$,
including Alice's current vertex.

**theorem 99.1 (Exact threshold, including equality).** If
$p/q\notin\mathbb Q$, then

$$
\{(v,x):\text{reachable from }(v_*,0)\}\text{ is finite}
\quad\Longleftrightarrow\quad L<p+q.
$$

In this finite regime, exact breadth-first search on the original
physical transitions terminates, and

$$
V_R=\max_{\gamma\text{ reachable directed cycle}}
\frac{1}{|\gamma|}\sum_{e\in\gamma}g_e(x_e)\in K.
$$

It decides every closed threshold comparison in $K$, including equality,
and produces an eventually periodic attaining original Alice word.
For $p/q\in\mathbb Q$, reachability is finite at every finite width,
and the same exact computation and attainment conclusions hold.

Proof. First assume $p/q$ irrational and $L<p+q$. Decompose any legal
path into maximal stretches of uncut steps, separated by strict clips.
Each uncut stretch starts at one of the three seeds

$$
(v_*,0),\qquad (A,R),\qquad (B,-R).
$$

Landing exactly on a guard endpoint is uncut. Switches preserve $x$
and never clip. If $L<q$, an uncut segment contains no $b$ loop.
Otherwise put $r=L-q\in[0,p)$. Immediately before any uncut $b$ loop,
its upper deficit $u=R-x$ satisfies $0\le u\le r$. Between successive
such loops only switches and some $a$ loops intervene, so

$$
u_{j+1}\equiv u_j+q\pmod p.
$$

Rotation by $q$ on $\mathbb R/p\mathbb Z$ is irrational. No orbit can
remain forever in the proper closed arc $[0,r]$. More strongly, there
is a uniform finite $k$ such that no $k$ consecutive phases all belong
to that arc: inverse translates of its open complement cover the
circle, and compactness supplies a finite initial subcover. This is
effective in $K$: enumerate $k$ and test coverage by the first $k$
open translates using their exact endpoints, including the circle cut
and endpoint membership. Density guarantees termination. Hence every
uncut segment has at most $b_{\max}=k-1$ negative loops; for $L<q$ set
$b_{\max}=0$.

At every prefix of such a segment, if $a,b$ count its positive and
negative loops, then

$$
x=x_{\rm seed}+pa-qb,\qquad |pa-qb|\le L,\qquad
0\le b\le b_{\max},\quad
0\le a\le\left\lfloor\frac{L+qb_{\max}}p\right\rfloor.
$$

There are therefore only finitely many possible $x$ from these three
seeds and two Alice vertices. Arbitrarily long switch-only stretches
add no new profiles. The finitely many clipped outputs are already
seeds. This proves finiteness without restricting legal words.

Run BFS from $(v_*,0)$, retaining both outgoing duration-one edges at
every reached profile, with the displayed exact update and gain.
This explores precisely the reachable weighted graph, including strict
clips, endpoint ties, empty loop runs, and every switch. Cycle deletion
bounds any length-$n$ gain by $n$ times its maximum cycle mean plus a
fixed graph-dependent error. A finite path to a maximizing cycle,
followed by its repetition, attains that mean; incomplete traversals
have bounded error. Bob's terminal correction has magnitude at most
$R/2$. These errors vanish after division by $n$ at fixed $R$, proving
the formula and eventual periodic attainment. All arithmetic and
comparisons are exact in $K$.

Conversely let $L\ge p+q$, put $H=(p+q)/2$, and work in the half-open
band $[-H,H)\subseteq[-R,R]$, which contains $0$. At phase $x$ choose
$a$ if $x<H-p$ and $b$ otherwise, first using the appropriate original
switch if necessary. Switches cost one physical step and leave $x$
unchanged. The chosen loop sends $x$ to $x+p$ or $x-q$, respectively,
and remains uncut. At the branch tie $x=H-p$ the negative loop lands
exactly at $-H$; the positive branch approaches but excludes $H$.
The successive loop phases are addition of $p$ modulo $p+q$.
Irrationality makes them all distinct. This gives infinitely many
reachable physical profiles already at $L=p+q$, independently of the
two switching costs.

Finally, for rational $p/q$ choose $h>0$ in $K$ with
$p,q\in h\mathbb Z$. Every uncut segment lies in one of
$h\mathbb Z$, $R+h\mathbb Z$, or $-R+h\mathbb Z$. Each has finite
intersection with $[-R,R]$. The same seeds, BFS, and cycle argument
apply at every finite width. This completes the proof.

**corollary 99.2 (A finite irrational example).** For
$p=1$, $q=\sqrt2$, $R=1$ and $c_A=c_B=1/2$, the replay fixture has
14 reachable profiles and 28 transitions. Exact cycle comparison in
the real embedding of $K$ gives

$$
V_1=\frac{2\sqrt2-7}{18}.
$$

Starting at $A$, the prefix $a$ reaches $(A,1)$. The nine-edge period
$(s_{AB}bs_{BA}a)^2a$ follows the profile cycle

$$
\begin{aligned}
(A,1)&\to(B,1)\to(B,1-\sqrt2)\to(A,1-\sqrt2)\\
&\to(A,2-\sqrt2)\to(B,2-\sqrt2)\to(B,2-2\sqrt2)\\
&\to(A,2-2\sqrt2)\to(A,3-2\sqrt2)\to(A,1).
\end{aligned}
$$

Its four switches lose $2$ in total, and its final $a$ loop is the
only clip, losing $(3-2\sqrt2)/2$. Its mean gain is therefore
$(2\sqrt2-7)/18$; exact computation on the reachable graph certifies
that no cycle has larger mean. From a $B$ start a single initial
switch suffices. Here $q\le L=2<p+q$: opposite shifts of rational rank
two coexist with finite physical reachability.


When $M=0$, the loop-free alternating switch word attains the candidate $-C/2$ of Theorem 98.2 for every $L<q$. This adds the switch-only endpoint to the range of that value formula.

## 追加锚（本行以下为增补区）
