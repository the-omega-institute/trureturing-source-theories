# Closed assignment thresholds for two-coordinate skew translations

> This companion uses the generic-v1 atomizer. Published entries are append-only. Corrections and extensions follow the final append anchor.

## 1. Relation to the assignment-threshold volume

In the Meyerovitch–Young offline game, Alice chooses a whole legal walk and then Bob minimizes over walks with both endpoints free. This companion decides equality at the mean-assignment cap for a two-coordinate skew translation with finite closed phase control. It uses the physical assignment reduction of §2 and the minimum-image argument of §23 of the companion volume on assignment bounds. The new step is effective recurrence for the full skew translation, which can have a rank-four displacement group with no discrete linear projection. Sections 23–24 of the assignment volume treat discrete projection and finite refinements. [Assignment bound and realization](MEYEROVITCH_YOUNG_ASSIGNMENT_THRESHOLD_AND_COUPLED_ROTATION.md#2-the-offline-game-and-the-assignment-bound) · [Discrete projection](MEYEROVITCH_YOUNG_ASSIGNMENT_THRESHOLD_AND_COUPLED_ROTATION.md#23-deciding-the-closed-threshold-with-a-discrete-linear-projection) · [Cycle displacement and finite history](MEYEROVITCH_YOUNG_ASSIGNMENT_THRESHOLD_AND_COUPLED_ROTATION.md#24-cycle-displacement-and-finite-history-for-the-closed-threshold)

## 2. Haar distribution and effective hitting

**Definition 2.1 (Full branches and closed phase control).** Put $K=\mathbb Q(\sqrt 2)$ and take irrational $\alpha,\beta\in K\cap(0,1)$. Let $f$ be integer-valued and constant on the open intervals of a finite circle partition at $K$-valued cuts, including zero. Its mean $\mu=\int_{\mathbb T} f(x)\,dx$ is an exact element of $K$, obtained by multiplying lengths by step values and summing. We assume $\mu=p/d$ in lowest terms with $d\ge2$. The torus rule away from the cuts is

$$
T(x,y)=(x+\alpha,\ y+\beta f(x))\pmod 1.
$$

For each interval of value $j$, take its closure in $[0,1]$. For every integer pair $(a,b)$, keep the part of that interval times $[0,1]$ whose translate by $(\alpha-a,\beta j-b)$ lies in the square. The nonempty parts give finitely many closed rectangular branches, including any degenerate lifts. This keeps both adjacent values at an interior cut, the adjacent values at the respective lifts $0$ and $1$ of the $x$ seam, and every legal square output at a wrap. A permitted edge between two of finitely many phases uses one full branch translation on a closed $K$-polyhedral subset of its domain. Any real start in the square and any phase are allowed.

**Lemma 2.2 (Haar empirical distribution and effective uniform hitting).** Every infinite full closed branch path has empirical distribution equal to Haar on the torus. For any open box with $K$ endpoints strictly inside the square, one can compute $H$ such that every full path hits it at a time in $[0,H]$.

**Proof.** Consider a stationary process on full branch paths and write $\nu$ for the one-time torus law. Its $x$ marginal is invariant under rotation by $\alpha$. By Fourier coefficients and irrationality this marginal is Lebesgue, so the cuts are null. The joint law is then invariant under $T$ with any measurable choice of values at cuts, since legal output lifts agree on the torus.

For $k\in\mathbb Z\setminus\{0\}$, let $h_k$ be the Radon–Nikodym density, with respect to Lebesgue in $x$, of the complex measure $A\mapsto\int_{A\times\mathbb T} e^{2\pi i k y}\,d\nu(x,y)$. Its modulus is at most one and invariance gives

$$
h_k(x+\alpha)=e^{2\pi i k\beta f(x)}h_k(x)
$$

almost everywhere. The modulus is constant almost everywhere, since a rotation-invariant $L^2$ function has only the constant Fourier coefficient. If the constant is positive, normalize to a function $h$ of modulus one.

Let $a_q/q$ run through convergents of $\alpha$ with $d\nmid q$. There are infinitely many, since successive denominators are coprime. We have $q\alpha-a_q\to0$. Put $F_q(x)=\sum_{j=0}^{q-1} f(x+j\alpha)$ and $D_q(x)=dF_q(x)-pq$. Each of the first $q$ orbit points is within circular distance $1/q$ of its partner on the shifted $q$-grid $x+j a_q/q$. The grid counts each partition interval to within two of $q$ times its length. Changing the grid to the orbit changes the count only at grid points within $1/q$ of an endpoint, a uniformly bounded number. The finitely many fixed step heights therefore give a uniform bound on $D_q$. Cut choices also change the count by a uniformly bounded amount, since an irrational-rotation orbit hits each cut at most once. The integer $D_q$ is nonzero because $d\nmid pq$.

Write $\beta=r+s\alpha$ with $r,s\in\mathbb Q$, using that $K$ has degree two. Then

$$
\beta F_q(x)=\frac p d(rq+s a_q)+\frac{\beta}{d}D_q(x)
             +\frac{ps}{d}(q\alpha-a_q).
$$

The first term modulo one lies in a fixed finite rational set. The second lies in a fixed finite set of irrational numbers, since $\beta$ is irrational and $D_q$ is bounded and nonzero. After multiplication by $k\ne0$, all their sums have a common positive distance from the integers. The last term tends uniformly to zero. Thus $e^{2\pi i k\beta F_q(x)}$ stays uniformly separated from one for large qualifying $q$. Iterating the density equation gives this same exponential as $h(x+q\alpha)\overline{h(x)}$ almost everywhere. Continuity of translations in $L^2(\mathbb T)$ forces convergence to one in $L^2$, a contradiction. All $h_k$ for $k\ne0$ vanish. Together with the Lebesgue $x$ marginal, this determines $\nu$ as product Haar by trigonometric polynomials.

Record square points and branch labels in the one-sided full path space. It is compact by closedness of the branches, and its shift is continuous. Empirical measures of successive shifts of any full path have stationary subsequential limits by telescoping. Every limit has one-time torus marginal Haar by the preceding argument. This proves empirical convergence and implies that every full path visits every interior open box.

For a proposed $H$, test whether a full prefix with $H$ edges and $H+1$ points can avoid the box. Its complement in the square is a finite union of closed rectangles. Enumerate the branches and a rectangle for each of the $H+1$ points. Pull each constraint back by the appropriate prefix translation and solve weak affine feasibility over $K$. Field elements and their signs are exact, so ordinary linear elimination decides this test. If a prefix existed at every horizon, finite branching and nested compact sets of starts would give an infinite avoiding path. The Haar conclusion rules this out. Hence the first infeasible avoidance horizon is a verified bound $H$. The test retains the original closed choices at cuts and seams.

## 3. Finite certificates for the closed threshold

**Theorem 3.1 (Decidability for closed phase control).** The system in Definition 2.1 admits an algorithm deciding whether there is an infinite permitted path. A positive answer has a finite automaton certificate. A negative answer has a finite horizon at which all original closed permitted words are infeasible. This includes singleton guards and other lower-dimensional guards.

**Proof.** Let $\mathcal L$ be the union of the square sides, the lines of the full branch boundaries, and the lines of the guard inequalities. Evaluate constant rows first. A full orbit is generic if it avoids $\mathcal L$ at every time. Off $\mathcal L$ the full branch is unique, and the set of enabled permitted edges is locally constant. Starting points that can reach $\mathcal L$ are contained in the countable union of its pullbacks by all finite prefix translations. This is a null set. At each input of a generic orbit use the enabled edge subset as a letter, retaining individual edge identities.

Compute the generic length-$n$ factors by enumerating full branch words of length $n$, pulling back the square constraints and all lines at the consecutive inputs, and enumerating nonempty open sign cells by strict affine feasibility over $K$. On each cell retain the branch word if its domains hold, and read off the enabled edge sets. Every cell contains a generic start because it is open and the exceptional set is null. Conversely, a generic factor has a cell given by its strict signs. For a listed factor $u$, find an open box with $K$ endpoints strictly inside a witnessing cell. Lemma 2.2 gives a computable bound $H(u)$ on the delay until $u$ starts from any time on any generic orbit. All generic orbits thus have the same factor language.

Survival for the original closed relation is equivalent to acceptance of every generic factor by the phase graph. In one direction, average shifts of any infinite permitted path in the compact space of permitted paths, recording its phases and edges. A stationary subsequential limit on that space has Haar one-time torus law by Lemma 2.2's stationary argument. The torus image of $\mathcal L$ is Haar-null, including the lines on the seams. At every time the sampled path therefore avoids $\mathcal L$ with probability one. Such a path belongs to the original permitted relation and contains every generic factor by the hitting property. Its phase subpaths accept those factors. In the other direction, fix a generic orbit. Its accepted finite prefixes give a finitely branching tree of compatible phase prefixes of unbounded depth. König's lemma gives an infinite permitted path on that orbit.

For the finite test, start the deterministic subset automaton at the set of all phases. A letter carries each phase forward along all edges in the letter leaving that phase. Take the finite state set $Q$ of reachable subsets, using the finite alphabet of edge subsets. For a word $w$, write $Qw$ for its image on all states in $Q$. A nonempty subset accepts. If the empty subset is unreachable the automaton accepts every word. Otherwise the empty subset is a sink denoted $0$. A word is rejected exactly when $Qw=\{0\}$. Indeed all reachable subsets are contained in the initial one, and the transitions preserve inclusion.

In the case with a reachable sink, a positive certificate specifies a nonempty generic factor $u$, its witnessing box and the verified bound $H=H(u)$. Write $h=|u|$ and $C=Qu$. Check $|C|\ge2$ and require

$$
Cv=C\quad\text{for every generic factor }uv\text{ ending in }u
       \text{ with }2h\le |uv|\le 2h+H.
$$

These checks are finite. Starting at any occurrence of $u$ on a generic orbit, choose a next occurrence starting at or after its end, with at most $H$ intervening positions. Repeat. The factor from a chosen start to the next chosen end satisfies the displayed condition. Starting from $Q$ at the first chosen occurrence, the image at every chosen end is thus $C$. Any rejected generic factor would occur arbitrarily far along this same orbit and be contained between the first chosen start and some later chosen end. Its transition would send every reachable subset to the sink, contradicting $|C|\ge2$.

For completeness, if all generic factors are accepted, choose a nonempty one $u$ minimizing $|Qu|$. Its image contains both the sink and a nonsink. Whenever $uv$ is a generic factor ending in $u$, then $Q(uv)\subseteq Qu$ since the image after the prefix before the final $u$ is contained in $Q$. Minimality forces equality. This supplies the certificate for any verified hitting bound of its box.

Interleave the search over positive certificates with enumeration of rejected generic factors. One search terminates by the equivalence and the minimum-image argument. After rejection, test horizons for absence of a feasible word in the original closed relation, pulling guards back by prefix translations. This final search terminates. Feasibility at arbitrarily large horizons would give, by finite branching, a single infinite compatible edge word whose nested compact sets of starts have a common point.

## 4. Primitive realization and the free-endpoint value

**Theorem 4.1 (Physical assignment comparison).** If the permitted guards in Definition 2.1 are difference guards in $(0,x,y)$, there is an effective primitive Alice game with complete three-state Bob and mean-assignment cap zero. It has physical value $V=0$ exactly when the closed system survives. In the negative case one can compute a strict gap. The same test decides equality at the computed cap of a primitive input game with complete three-state Bob whenever its entire tight relation is of the form in Definition 2.1.

**Proof.** For an Alice edge $e$ with matrix $M_e$, let $S=(S_0,S_1,S_2)$ store Bob's three least costs conditional on the final vertex. With $F_w$ denoting the composition in word order,

$$
F_e(S)_j=\min_i(S_i+M_e(i,j)),\qquad
S_{\mathrm{initial}}=(0,0,0),\qquad W(w)=\min_j F_w(0)_j.
$$

This follows by splitting Bob's walk at its final edge. The physical zero allows all starts, and the final minimum allows all ends. Put $z=(0,x,y)$ where $x=S_1-S_0$ and $y=S_2-S_0$. Combine bounds of the same type $z_j-z_i\le c_{ij}$ by minima and fill missing types with redundant bounds valid on the bounded guard. Discard an empty guard. For its branch displacement $\eta=(\eta_1,\eta_2)$ define

$$
d_0=-\frac{\eta_1+\eta_2}{3},\qquad d_j=d_0+\eta_j\ (j=1,2),\qquad
M_e(j,j)=d_j,\quad M_e(i,j)=d_j+c_{ij}\ (i\ne j).
$$

Write $b(S)=\frac13\sum_i S_i$. The diagonal candidates show $b(F_e(S))\le b(S)$. Equality holds exactly when all diagonal candidates minimize their columns, which is precisely the closed difference guard. In that case $S$ advances by $d$ and $(x,y)$ by $\eta$. A rectangle is a difference guard by its bounds on $x,y$ and a redundant pair on their difference. At a guard point each column comparison can be summed against any permutation of the input rows. The input scores cancel, proving that every assignment costs at least the zero diagonal sum. Hence each synthesized guard edge has minimum assignment mean zero.

Include a connector of constant matrix $-1$ for every ordered pair of phases, including loops. It outputs $(\min_i S_i-1)\mathbf 1$ and lowers $b$ by at least one. Add two auxiliary phases with zero-displacement edges in opposite directions guarded respectively by the singletons $(0,0)$ and $(1,1)$, and connect them by the same rule. These two guarded edges cannot be tight consecutively, but their assignment weights make a cycle of mean zero even when the original system is mortal. The maximum cycle mean of the minimum assignment weights is therefore zero. Both adjacency matrices are positive. A common $K$-valued scalar added to every payoff shifts both the cap and the value by that scalar.

Completeness of Bob gives a uniform spread bound
$B=\max_{e,i,j,k}|M_e(i,j)-M_e(i,k)|$ on the output of any edge. Compare column minima using a row minimizing one column and then exchange the columns. Centering by the mean gives the compact score domain $\{S:b(S)=0,\ \max_i S_i-\min_i S_i\le B\}$, containing physical zero. Monotonicity and equivariance under adding a constant imply

$$
\lVert F_w(S)-F_w(S')\rVert_\infty\le\lVert S-S'\rVert_\infty
$$

for every word. Given an infinite tight trajectory, center its virtual start at mean zero. Every positive-length virtual prefix has terminal minimum at least $-B$. From any prescribed Alice start one connector reaches the virtual phase and leaves actual score $-\mathbf1$. The bound above transfers the virtual terminal minimum to the physical one at a cost independent of prefix length. When starting in the virtual phase, one may instead play directly from zero. The asymptotic physical value is therefore at least zero, and the mean bound gives the reverse inequality.

If the system is mortal, choose an infeasible tight horizon $N\ge2$. The same horizon excludes tight paths in the synthesized game, since connectors lose and the auxiliary part cannot be tight twice. Over every legal length-$N$ word and the compact centered score domain, total mean loss is a continuous nonnegative function, strictly positive since zero would require all steps to be tight. Its common minimum $\Delta>0$ is computable over $K$. Choose each column minimizer at each step, use its weak affine comparisons to define a chamber, and minimize the resulting affine loss on each nonempty chamber. There are finitely many chambers and words. Every physical word of length $n$ loses at least $\lfloor n/N\rfloor\Delta$ in mean. Its free terminal minimum is at most its terminal mean, giving $V\le-\Delta/N$.

For completeness, let $H_n=\max_{|w|=n} W(w)$ with free Alice endpoints. After a length-$n$ prefix the score vector is componentwise at most $(H_n+B)\mathbf1$. Thus $H_{n+m}\le H_n+H_m+B$ for $n,m>0$. Fekete's lemma applied to $H_n+B$ gives an ordinary normalized limit, bounded below by the least one-edge payoff. A connector from a prescribed Alice start to a maximizing word costs one unit and adds one step, so the prescribed-start limit agrees with the free one.

For the input-game comparison, let $g(e)=\frac13\min_\pi\sum_j M_e(\pi(j),j)$ and let $\lambda$ be its maximum cycle mean. Summing the column inequalities for a minimizing assignment proves $b(F_e(S))-b(S)\le g(e)$. Set $H(v)$ to the maximum walk weight from $v$ in weights $g-\lambda$, including the empty walk. Every cycle has nonpositive weight, so removing such cycles shows that a finite maximum suffices. Then $g(e)\le\lambda+H(\mathrm{source})-H(\mathrm{target})$. The latter edge bound minus the actual mean increment is a nonnegative loss. It vanishes exactly when the potential inequality is tight and an assignment attaining $g(e)$ minimizes all its columns. Potential terms telescope to a bounded endpoint difference. A tight trajectory then gives a virtual payoff at least $n\lambda-O(1)$, which transfers to actual zero by nonexpansiveness and a bounded-length Alice path to the virtual phase. In a primitive graph one may choose a common bridge length for all ordered phase pairs. Its bounded cost also gives the prescribed-start limit from the free one. If there is no tight trajectory, the same compact, piecewise-affine block minimum gives $V\le\lambda-\Delta/N$. The mean bound gives $V\le\lambda$ in either case. In particular, the equality case gives the exact value $\lambda\in K$.

## 5. Rank-four equality and the six-step obstruction

**Proposition 5.1 (Rank-four physical equality and unbounded discrepancy).** Take $\alpha=\beta=\theta=\sqrt2-1$ with $f=1$ on $(0,1/2)$ and $f=0$ on $(1/2,1)$. Use one phase and the following four permitted branches, numbered in display order.

$$
\begin{array}{c|c|c}
\text{displacement}&x\text{ domain}&y\text{ domain}\\ \hline
(\theta,\theta)&[0,1/2]&[0,1-\theta]\\
(\theta,\theta-1)&[0,1/2]&[1-\theta,1]\\
(\theta,0)&[1/2,1-\theta]&[0,1]\\
(\theta-1,0)&[1-\theta,1]&[0,1]
\end{array}
$$

The last two permitted branches use the identity lift on the whole closed $y$ interval. The game of Theorem 4.1 using these loops and the negative connector has cap and value zero, with a tight path from actual zero. The displacement group has rational rank four and no nonzero discrete $K$-linear projection. Every infinite tight path is dense, has unbounded count discrepancy, and cannot be made by concatenating a fixed finite list of blocks with bounded count discrepancy in the block counts.

**Proof.** The half-open convention on $[0,1)^2$ supplies an infinite permitted path from $(0,0)$. The guarded loops already give zero assignment cap. On the path from actual zero the mean remains zero and the free terminal minimum is $-(x+y)/3\ge-2/3$. Integer combinations of the four shifts give $(1,0),(0,1),(\theta,0),(0,\theta)$. They generate the two coordinate copies of $\mathbb Z+\theta\mathbb Z$, so the rank is four. Any nonzero $K$-linear form has nonzero coefficient on at least one coordinate, on which its image contains a nonzero multiple of the dense group $\mathbb Z+\theta\mathbb Z$. Lemma 2.2 gives density of every infinite tight path in the square.

Density forces the path arbitrarily close to the square sides, so there is no positive uniform guard margin. A specified vertical edge face can occur at most once, since $x$ rotates by $\theta$ at every step. Steps with $f=1$ have bounded gaps by uniform hitting of an open subinterval of the lower half under irrational rotation. Each advances $y$ by $\theta$ modulo one. A specified horizontal face therefore permits at most one count of these steps, and that count lasts only finitely many steps. Thus there is no infinite repetition of a specified edge-face contact.

Let $S_n$ count the $f=1$ steps among the first $n$. In the basis $(1,\theta)$ the two irrational coefficients of cumulative displacement are $(n,S_n)$. Equidistribution of $x$ and the finite number of cut visits give $S_n/n\to1/2$. Nevertheless,

$$
\sup_{n\ge1}|S_n-n/2|=\infty .
$$

To prove this, use the half-open convention, since cut choices change sums by a bounded amount. In the general setting of Definition 2.1 let $U_n(x)=\sum_{j=0}^{n-1}(f(x+j\alpha)-\mu)$. If $|U_n(x_0)|\le M$ for all $n$, subtraction gives $|U_n(x_0+t\alpha)|\le2M$ for every $t\ge0$ and $n\ge1$. For each $n$, density of the forward orbit extends this bound to every open interval of constancy of $U_n$. The bound then holds for all $n$ on a common full-measure set, which may be made invariant by intersecting its rotation translates. The finite function $g(x)=\limsup_n U_n(x)$ satisfies $g(x+\alpha)=g(x)-f(x)+\mu$ almost everywhere. Since $f$ is integer-valued, $e^{2\pi i g}$ is an $L^2$ rotation eigenfunction with eigenvalue $e^{2\pi i\mu}$. Its nonzero Fourier coefficients require that eigenvalue to equal $e^{2\pi i m\alpha}$ for some $m\in\mathbb Z$. Irrationality of $\alpha$ and rational nonintegrality of $\mu$ make this impossible.

The coefficient path $(n,S_n)$ lies on no finite union of affine lines even with real slopes. A line of slope other than $1/2$ contains only finitely many of its indices by the limiting proportion, and a vertical line contains at most one. A finite union of the remaining lines would give bounded discrepancy.

For the block assertion, let the fixed nonempty blocks have lengths $\ell_j$, $f=1$ counts $s_j$ and block counts $N_j(m)=p_j m+O(1)$ after $m$ blocks. At block ends,

$$
n=m\sum_j p_j\ell_j+O(1),\qquad S_n=m\sum_j p_j s_j+O(1).
$$

The limiting proportion forces $\sum_j p_j s_j=\frac12\sum_j p_j\ell_j$. Bounded block lengths extend the resulting bounded discrepancy to all times, a contradiction. In particular, the earlier closed zonotope schedule, which orders the event times $k/\lambda_j$ for normalized block weights $\lambda_j$, obeys $|N_j-T\lambda_j|\le1$ at event time $T$ and $m=T+O(1)$, so it cannot produce this path. The obstruction also applies to position-dependent return domains if their schedule still has bounded block-count discrepancy with a fixed finite list. The full square itself is controlled invariant, since every point admits at least one of the four permitted branches.

**Proposition 5.2 (Exact six-step mortality and a physical gap).** Use the same four permitted rectangles but impose two phases $A,B$. Branches 1 and 2 go from $A$ to $B$, and 3 and 4 go from $B$ to $A$. The maximum tight horizon is six. The primitive game given by the diagonal matrices and negative connectors has cap zero and

$$
V\le-\frac{17-12\sqrt2}{42}.
$$

**Proof.** The input $x$ alternates closed halves. Put $\gamma=1-2\theta=3-2\sqrt2$. Every other input belongs to the same half and moves by $-\gamma$ modulo one. The only such displacement between lifts in a fixed closed half is $-\gamma$, since $1-\gamma>1/2$. This includes the seam endpoints. Four alternate inputs would span $3\gamma>1/2$, excluding a seven-step tight word. For six steps from $A$, take $x=9/20$ and any $y\in[0,1]$. The $A$ inputs are $9/20-j\gamma$ and the $B$ inputs $9/20+\theta-j\gamma$ for $j=0,1,2$, in their required halves. Each $y$ has a permitted lift. From $B$ one may also take $x=19/20$. Its $B$ inputs are $19/20-j\gamma$ and its $A$ inputs $19/20+\theta-1-j\gamma$. The alternating graph has a zero assignment cycle, so the auxiliary phases are unnecessary.

Fix any seven-step physical block. A connector alone loses at least one in mean. Without one, let $v_i(t)\ge0$ be the true column deficit from its diagonal candidate at step $t$ and $C_i(t)=\sum_{s<t}v_i(s)$. If $D$ is the total mean loss then $\sum_i C_i(7)=3D$. The virtual score obtained by accumulating only diagonal increments is the true score plus $C(t)$. On an edge whose $x$ guard lies in the half $[l,u]$, the comparisons in columns 0 and 1 place the true $x$ at step $t$ between $l-v_0(t)$ and $u+v_1(t)$. Its virtual $x$ therefore lies between $l-C_0(7)$ and $u+C_1(7)$. The four virtual values at times $0,2,4,6$ all lie in one such interval, of width at most $1/2+3D$. If $D<(3\gamma-1/2)/3$, that width is less than $3\gamma$ and hence less than $1-\gamma$. Each consecutive difference among those four values is congruent to $-\gamma$ modulo one, so it must be exactly $-\gamma$. Their span would be $3\gamma$, a contradiction. Thus every seven-step block loses at least $(3\gamma-1/2)/3$. Divide by seven and use the bound of the physical free terminal minimum by the mean. The result is the displayed estimate.

## 6. Exact replay, sources and scope

For the positive one-letter certificate take $u$ to name branch 1 and use the box $(1/10,2/5)\times(1/10,1/2)$. There are eight full branches, including the two extra $f=0$ seam lifts for each of its two $x$ branches. Use the four overlapping closed rectangles forming the box complement in the square. Start at this union for zero remaining steps. At each step take its inverse translates, intersect with the matching full branch domains and the box complement, and deduplicate identical rectangles. This gives precisely the starts of avoiding prefixes. In exact $K$ arithmetic the first empty union is at $H=30$. The independent replay's counts at horizons $0$ through $30$ were

$$
\begin{gathered}
4,32,69,104,130,157,176,191,195,181,163,133,119,100,96,90,83,\\
75,66,59,51,40,29,17,14,10,8,6,4,2,0.
\end{gathered}
$$

The one-phase automaton has the nonempty phase set and the sink, so $|Qu|=2$. Every generic letter enables a loop. All 1,095 generic return factors of lengths 2 through 32 passed the return condition in Theorem 3.1. The independent replay also checked the four assignment means, 4,096 physical updates and terminal minima from zero, and direct minimization over Bob walks for two seven-step words. Closed rectangle pullbacks for the alternating game gave four length-six branch words from each phase and zero at length seven. From $A$ the length-six words were $141423$, $142413$, $241413$, $241423$. From $B$ they were $414142$, $414241$, $424141$, $424241$.

Tom Meyerovitch and Aidan Young, *Rationality and computability of the covering radius for sofic shifts*, arXiv:2603.21449v1, supply the offline payoff in equation (6) and pose Question 6.1. The minimum there runs over full Bob walks in $G$, as the formula and payoff domain specify. Theorem C gives rationality and finite-time exact computation on primitive graphs with integer payoffs. Section 6 covers rational payoffs by clearing denominators. Theorems A and B address the covering radius of primitive sofic shifts. Theorem D gives the invariant-joining formula with the stated integer-payoff hypothesis. Question 6.2 asks a separate shift-space question. The public record has one version dated 22 March 2026 and gives no journal reference. [arXiv record](https://arxiv.org/abs/2603.21449) · [Equation (6)](https://arxiv.org/html/2603.21449v1#S4.E6) · [Theorem C](https://arxiv.org/html/2603.21449v1#Thmthm3) · [Theorem D](https://arxiv.org/html/2603.21449v1#Thmthm4) · [Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1) · [DOI](https://doi.org/10.48550/arXiv.2603.21449)

These ordinary proofs are from the authored research note *Closed assignment threshold for a two-coordinate skew translation* dated 1 December 2026, with SHA-256 a7d1d5bafb4df248df3efb410bca7111fad3090ba2ab4f89a7c6e0ba32ac5db8. The Theory publication follows a separate sshx review of that exact note, with one approval and no required corrections. The review independently replayed the finite examples using integer-pair arithmetic in $K$. The minimum-image certificate comes from the discrete-projection work in §23 of the assignment volume. The earlier guarded-translation research note supplied the uniform-margin, exact-face-return and balanced-block comparisons. [Assignment-volume provenance](MEYEROVITCH_YOUNG_ASSIGNMENT_THRESHOLD_AND_COUPLED_ROTATION.md#23-deciding-the-closed-threshold-with-a-discrete-linear-projection)

Theorems 3.1 and 4.1 cover the specified skew translation with rational nonintegral mean. At the cap the value is computed exactly in $K$. Below it the algorithm supplies a strict gap, while exact recovery below the cap in this class is open. The unrestricted closed translation problem and general field membership in Question 6.1 remain open. Formalization of the present results is outstanding.

## 追加锚（本行以下为增补区）

## 7. Finite-dimensional vector skew extension

The vector companion extends closed-guard survival to every finite number of skew coordinates using the lattice of actual cut-class sums. Its game transfer keeps a fixed starting Alice phase and both Bob endpoints free. The audited parameter-wall example compares a surviving upper seam lift with a four-step obstruction at the lower lift. [Vector step companion](MEYEROVITCH_YOUNG_QUADRATIC_VECTOR_STEP_SKEW.md)

## 追加锚（本行以下为增补区）

## 8. The physical zero start and an exact Pell recurrence

This continuation concerns the four rectangles of Proposition 5.1, with their displayed closed domains and translations, and the physical initial score $(0,0,0)$ of Theorem 4.1. Write $\theta=\sqrt2-1$, $K=\mathbb Q(\theta)$ and $\delta=\theta^2=3-2\sqrt2$. In particular $2\theta=1-\delta$, $\delta^{-1}=6-\delta$ and $\delta^2-6\delta+1=0$. All terminal coordinates below are literal representatives in $[0,1)^2$. A terminal guard is tested only at the requested horizon; it is not imposed on every intermediate point. The uniform open-box recurrence in Lemma 2.2 does not by itself decide these exact terminal predicates. [Original physical guard, Proposition 5.1 at the base revision](https://github.com/the-omega-institute/trureturing-source-theories/blob/3576d414aa016530bec4c57021e18c34cddd0feb/docs/develop/theory/MEYEROVITCH_YOUNG_CLOSED_SKEW_PHASE_CONTROL.md#5-rank-four-equality-and-the-six-step-obstruction) · [Physical free-endpoint reduction, Theorem 4.1](#4-primitive-realization-and-the-free-endpoint-value) · [Uniform recurrence, Lemma 2.2](#2-haar-distribution-and-effective-hitting)

**Lemma 8.1 (Unique tight trajectory from actual zero).** The four-rectangle tight relation has exactly one infinite trajectory starting at $(x_0,y_0)=(0,0)$. Put

$$
S_n=\sum_{j=0}^{n-1}\mathbf1_{[0,1/2)}(\{j\theta\}),\qquad D_n=2S_n-n.
$$

Its points are $x_n=\{n\theta\}$ and $y_n=\{S_n\theta\}$. We have $D_0=0$ and $D_n\ge1$ for $n\ge1$. The function $D_n$ is exactly computable using $O(\log(n+2))$ quadratic-field arithmetic steps, with operands of $O(\log(n+2))$ bits, and

$$
D_n\le 2+2\log_2(n+1).
$$

Every positive integer occurs as some $D_n$.

*Proof.* At zero only branch 1 applies. On the proposed trajectory no positive $x_n$ equals $0$, $1/2$ or $1-\theta$: each such equality would make a nonzero integer multiple of $\theta$ rational. The $y$ wrap ambiguity would require $\{S_n\theta\}=1-\theta$, likewise impossible for $S_n\ge0$. Starting from zero, the four closed branches therefore give the displayed half-open rule uniquely, including its square lifts. The negative connectors and auxiliary part in the realization of Theorem 4.1 supply no additional tight continuation from this phase. This proves the trajectory formula and uniqueness.

Here is the exact block calculation needed for the later reverse construction. For $j\ge0$ put

$$
d_j=2\mathbf1_{[0,1/2)}(\{j\theta\})-1
    =(-1)^{\lfloor2j\theta\rfloor}
    =(-1)^{j-\lceil j\delta\rceil},\qquad
U_m=\lfloor m/\delta\rfloor=6m-\lceil m\delta\rceil.
$$

For $m\ge1$ the indices with $\lceil j\delta\rceil=m$ are exactly $U_{m-1}+1,\ldots,U_m$. Their number is five or six, their signs alternate, and their first sign is $d_{m-1}$. An odd block occurs precisely at an upward crossing of $\lceil m\delta\rceil$. Its index is $m=U_{s-1}+1$ for that crossing $s$, and its sum is $d_{U_{s-1}}=d_{s-1}$. Indeed $\lceil U_{s-1}\delta\rceil=s-1$ and the identity for $U_{s-1}$ gives this parity equality, also when $s=1$. Adding the singleton $j=0$ and all completed blocks yields

$$
D_{U_m+1}=1+D_{\lceil m\delta\rceil}\quad(m\ge0).
$$

For an arbitrary $n\ge2$ define

$$
m=\lceil(n-1)\delta\rceil,\qquad
J=\lceil(m-1)\delta\rceil,\qquad
r=n-U_{m-1}-1.
$$

The completed blocks before block $m$ and its first $r$ alternating signs give

$$
D_n=1+D_J+\mathbf1_{r\ {
m odd}}(-1)^{m-1-J}.                 \tag{8.1}
$$

If $m=1$, then $J=0$ and the final sign is positive. Otherwise $1\le J<n$, so induction gives strict positivity. Also $J\le\delta^2(n-1)+1<n/2$ for $n\ge3$; each reduction adds at most two. Together with $D_1=1$, $D_2=2$ this proves the stated bound and logarithmic recursion depth. Exact ceilings of quadratic irrationals are obtained by integer-square-root comparisons, using integers of the stated size. Finally, given $k\ge1$, set $m=U_{k-1}+1$. Then $\lceil m\delta\rceil=k$ and $D_{U_m+1}=1+D_k$. Starting with $D_1=1$ realizes every positive discrepancy. $\square$

**Lemma 8.2 (Complete reverse legal digits).** The six seed horizons $n=1,\ldots,6$, together with the following reverse edges, produce every positive horizon, each with its unique predecessor chain. At a source horizon $J\ge1$ write

$$
z=J-1,\qquad h=\lceil\delta z\rceil,\qquad e=h-\delta z\in[0,1).
$$

For $q,r\in\{1,\ldots,6\}$ form

$$
\begin{aligned}
t&=6z-h+q,\\
z^+&=6t-(z+1)+r,\qquad h^+=t+1,\\
e_{\rm int}&=1+\delta(e-q),\\
e^+&=\delta^2 e+b_{q,r},\qquad
b_{q,r}=q+1-\delta(6q-1+r).
\end{aligned}                                                   \tag{8.2}
$$

The digit pair is legal exactly when $0<e_{\rm int}<1$ and $0<e^+<1$. Its destination is $n=z^++1>J$, with $h^+=\lceil\delta z^+\rceil$, and

$$
D_n=D_J+1+\mathbf1_{r\ {
m odd}}(-1)^{t-J}.                       \tag{8.3}
$$

Thus the discrepancy increment is zero, one or two, and its value and the new residues $(z^+,h^+)\bmod4$ depend only on $(z,h)\bmod4$ and the digits.

*Proof.* For $n\ge7$, equation (8.1) has $m\ge2$ and $J\ge1$. The integers $t=m-1$ with $\lceil t\delta\rceil=J$ are exactly $U_{J-1}+1,\ldots,U_J$. Hence $t=6z-h+q$ with $1\le q\le6$. The first strict inequality in the lemma is precisely $0<J-\delta t<1$. For this $t$, the integers $n-1$ with $\lceil(n-1)\delta\rceil=t+1$ are $U_t+1,\ldots,U_{t+1}$, giving $z^+=6t-J+r$, $1\le r\le6$. The second strict inequality is precisely $0<t+1-\delta z^+<1$. These endpoints are strict because $t,z^+$ are positive integers and $\delta$ is irrational. Expanding this last error using $\delta^2-6\delta+1=0$ gives (8.2). Conversely, the two inequalities certify exactly those two ceilings, so reconstruct (8.1) with its unique $m,J,r$. They also force $n\ge7$ and $J<n$. Horizons with $m=1$, together with $n=1$, are precisely the six seeds. Equation (8.3) follows from (8.1), and its parity follows from the displayed integer formulas. $\square$

## 9. Exact rational affine faces and their bit costs

Input rationals are encoded in binary, elements of $K$ by their two rational coefficients in the basis $(1,\theta)$, and an output horizon in binary. A closed rectangle may be degenerate and may include a coordinate endpoint $1$; that endpoint is tested literally against the representatives, so the singleton coordinate $1$ is unreachable.

**Theorem 9.1 (Polynomial cost away from the critical normal).** Given a closed $K$-endpoint rectangle $R\subseteq[0,1]^2$, $(u,v)\in\mathbb Q^2\setminus\{(0,0)\}$ with $2u+v\ne0$, and $\gamma\in K$, one can decide whether

$$
(x_n,y_n)\in R,\qquad ux_n+vy_n=\gamma
$$

for some $n\ge0$, and return the earliest such $n$, with a number of bit operations polynomial in the input length.

*Proof.* Test $n=0$ separately. Clear denominators of the normal, scaling $\gamma$ at the same time, to make $u,v$ integers, and write the scaled target $a+b\theta$ with $a,b\in\mathbb Q$. Since $x_n=n\theta-\lfloor n\theta\rfloor$ and $y_n=S_n\theta-\lfloor S_n\theta\rfloor$, a hit requires $b\in\mathbb Z$ and

$$
2b=(2u+v)n+vD_n.                                                \tag{9.1}
$$

If $b$ is not integral reject positive horizons. Put $A=2u+v$. Since $|A|\ge1$, Lemma 8.1 bounds every candidate by

$$
n\le2|b|+|v|(2+2\log_2(n+1)).
$$

Let $M=2+2|b|+4|v|$ and $B=\max(16,4M^2)$. For $n\ge16$, the elementary inequality $1+\log_2(n+1)\le2\sqrt n$ gives $n\le4M^2$; hence $n\le B$ in all cases. There are only $O(\log(M+2))$ possible integers $D$ in $1\le D\le2+2\log_2(B+1)$. For each, solve (9.1) for $n=(2b-vD)/A$ and retain positive integral candidates. Compute the actual $D_n$ by Lemma 8.1, $S_n=(n+D_n)/2$, and the two exact representatives. Check the full equality, including its rational coefficient, and all closed inequalities of $R$. Take the smallest accepted $n$. The bound $B$ has polynomial binary length, so all these operations and the output have polynomial cost. $\square$

**Theorem 9.2 (Singly exponential critical decision and earliest BFS).** For the same input with $2u+v=0$, existence and the earliest binary horizon are computable in $2^{p(L)}$ bit operations for some polynomial $p$ of the input length $L$. Consequently all rational affine normals admit exact terminal-face decision on this physical trajectory.

*Proof.* Test zero first and divide the equality by $u\ne0$ to write $x_n-2y_n=a-k\theta$. At a positive hit, comparison of coefficients requires $a\in\mathbb Z$ and $k=D_n\in\mathbb Z_{\ge1}$. If these tests fail there is no positive hit. In particular, discrepancy zero only needs the zero-horizon test.

Fix $k\ge1$. On a reverse state with $D_n=k$, put $z=n-1$, $h=\lceil\delta z\rceil$ and $e=h-\delta z$. Direct substitution gives

$$
x_n=\left\{\frac{z+1-h+e-\delta}{2}\right\},\qquad
y_n=\left\{\frac{z+1+k-h+e-(1+k)\delta}{4}\right\}.              \tag{9.2}
$$

For each residue pair $(z,h)\bmod4$ these are piecewise affine functions of $e$, with cuts in $K$. On each piece $x_n-2y_n$ is constant in $e$. Thus the equality and the rectangle test give a finite union of open intervals and singleton cuts, with exact endpoint inclusion and all endpoints in $K$.

Take as initial cuts $0,1$, all boundaries of the two strict legality tests for every digit pair in Lemma 8.2, and every modulo-one and terminal cut from (9.2), for all residue pairs. Keep cuts in $[0,1]$. Repeatedly add every $\phi_{q,r}^{-1}(c)$ lying in $[0,1]$, where $\phi_{q,r}(e)=\delta^2e+b_{q,r}$. This exact pullback closure is finite. Choose a common denominator $N$ so all initial cuts and all $b_{q,r}$ belong to $N^{-1}\mathbb Z[\delta]$. As $\delta$ is a unit, pullbacks stay in this lattice. Under the other real embedding, denoted by a prime, $\delta'=\delta^{-1}>1$ and

$$
c'\longmapsto\frac{c'-b_{q,r}'}{(\delta')^2}.
$$

If $B_0=\max_{q,r}|b_{q,r}'|$, every generated conjugate has modulus at most

$$
C=\max\left(\max_{\text{initial }c}|c'|,\frac{B_0}{(\delta')^2-1}\right).
$$

The two embeddings of $N^{-1}\mathbb Z[\delta]$ form a discrete lattice, and generated cuts lie in $[0,1]\times[-C,C]$. There are finitely many. Moreover $N,C$ have polynomial binary length in $L$, so the number of these lattice points is at most $2^{p_0(L)}$, and their two integer coefficients have polynomial bit length. This proves both termination and an effective singly exponential bound for constructing the cuts.

Partition $[0,1)$ into singleton cuts and the intervening open intervals. A branch is either illegal on a whole cell or legal on a whole cell, and a legal cell has its image inside one cell: otherwise an intervening target cut would have an unrecorded preimage in the source cell. Singleton images are retained exactly. Form graph states from a cell, the two residues modulo four, and a counter $D\in\{1,\ldots,k\}$. Use (8.2) and (8.3) for edges and discard transitions with counter greater than $k$. This loses no path because the counter never decreases. Initialize with the six exact seed states. Accept precisely states with counter $k$ satisfying the terminal test. Every graph path replays a genuine horizon because legality holds on the entire cell; conversely Lemma 8.2 supplies every positive horizon. Finite reachability therefore decides existence, including equalities on cuts.

For the earliest witness, use multi-source breadth-first search, starting the six seeds in increasing horizon order, and order each vertex's outgoing digits lexicographically by $(q,r)$. This ordering must be justified in physical time. Define the predecessor to be zero on the seeds and, for $n\ge7$, to be

$$
J(n)=\left\lceil\delta\left(\lceil\delta(n-1)\rceil-1\right)\right\rceil.
$$

It is nondecreasing and strictly less than $n$. Consequently the depth of a horizon in the predecessor forest is nondecreasing with that horizon, by induction using $\operatorname{depth}(n)=1+\operatorname{depth}(J(n))$ above the seeds. Within a depth, the children of distinct predecessors occupy disjoint ordered fibers of this nondecreasing map. Within one fiber, increasing $q$ increases $t$ to the next block, and increasing $r$ increases $n$ within that block. Induction on depth proves that seed order followed by lexicographic digit order is exactly increasing physical horizon order at each depth.

When distinct paths first reach the same finite graph state, retaining only the first is sound even for earliest hitting. Every suffix of digits is legal and has the same acceptance from either represented error value. Appending that same suffix preserves comparison by depth (smaller depth first), and at equal depth preserves the seed-and-digit order just proved. Thus a discarded later path cannot yield an earlier accepted horizon than the retained path with the same suffix. The first accepting BFS path replays the actual earliest positive hit.

There are at most $16k$ times the number of cells states and at most 36 outgoing digit pairs per state. The numerical value $k$ is at most exponential in its binary length. All graph and cut arithmetic therefore has singly exponential cost. A first-visit path has length at most the number of states. Each reverse update has a fixed integer matrix and bounded digits, so it increases the binary length of $z,h$ by at most a constant. Replaying the BFS witness, including the earliest binary horizon itself, has the same singly exponential bound. $\square$

## 10. Conjugate reduction of exact algebraic curves

**Theorem 10.1 (Finite horizon and critical-line covering).** For a nonzero $P\in K[X,Y]$, one can compute integers $N\ge0$ and $k_{\max}\ge0$ such that every zero-start orbit hit of $P(x_n,y_n)=0$ either has $n\le N$ or belongs to one of the finitely many critical lines

$$
x_n-2y_n=a-k\theta,\qquad
1\le k\le k_{\max},\quad a\in\mathbb Z,\quad -2<a-k\theta<1.
$$

This is a covering of possible hits, with the original polynomial equality still to be checked on each line.

*Proof.* Conjugate the equality in $K$. Set $U=x_n'$ and $V=x_n'-2y_n'$. The representative formulas give

$$
U=x_n-2\sqrt2\,n,\qquad
V=x_n-2y_n+2\sqrt2\,D_n.
$$

Thus $|U|\ge n$ for $n\ge1$, whereas $|V|\le2+2\sqrt2D_n\le C_2(1+\log(n+2))$ for an effective constant $C_2$. The invertible substitution gives a nonzero polynomial

$$
Q(U,V)=P'\left(U,\frac{U-V}{2}\right)=\sum_{j=0}^m a_j(V)U^j,
\qquad a_m\ne0.
$$

Choose computable $V_0,C_0,C_1\ge1$ and integer $d\ge0$ so for $|V|\ge V_0$,

$$
|a_m(V)|\ge C_0^{-1},\qquad
|a_j(V)|\le C_1(1+|V|)^d\quad(0\le j\le m).
$$

For example, leading-coefficient dominance outside a computable interval gives the lower bound, and coefficient sums give the upper bounds. If $m=0$, no such $V$ is a root. If $m\ge1$, moving the lower terms and using $|U|\ge1$ gives

$$
|U|\le m C_0C_1(1+|V|)^d.
$$

Therefore a root with $|V|\ge V_0$ must satisfy $n\le C_3(1+\log(n+2))^d$ for an effective $C_3$. This gives a computable finite horizon bound. Explicitly, on $2^j\le n<2^{j+1}$ the right side is at most $C_4(j+4)^d$. For $j\ge4d+4$ the ratio $C_4(j+4)^d/2^j$ decreases by a factor at most $e^{1/4}/2<1$ at each increment. Search until it is below one; all larger dyadic blocks are then excluded. Take the resulting power of two as $N$.

For any later root we have $|V|<V_0$. Since $|x_n-2y_n|<2$, this forces $D_n<(V_0+2)/(2\sqrt2)$; choose an integer upper bound $k_{\max}$. Finally

$$
x_n-2y_n=-D_n\theta-\lfloor n\theta\rfloor+2\lfloor S_n\theta\rfloor.
$$

The last two terms are an integer $a$, and the physical range is $(-2,1)$. There are only finitely many such $a$ for each of the finitely many $k$. The zero horizon is already in the direct finite part. $\square$

## 11. Graph closure extrema and algebraic terminal cuts

**Lemma 11.1 (Extrema and gap endpoints are in the quadratic field).** Let a finite directed graph have finitely many seeds in $K\cap[0,1]$ and edge maps $\phi(e)=\lambda e+b$ with $\lambda=\delta^2\in(0,1)$ and $b\in K$. Suppose each edge is legal on its whole source cell and maps that cell into its target cell, and all actually reachable values lie in $[0,1]$. Delete states inaccessible from the seeds. For a remaining state $v$, let $C_v$ be the closure of its values reachable by finite seed paths. Then $C_v$ is nonempty compact, both its extrema lie in $K$, and any endpoint belonging to $C_v$ of an open interval $(a,b)$ disjoint from $C_v$ lies in $K$.

*Proof.* Continuity, finite unions and compactness give the exact set identities

$$
C_v=\operatorname{seeds}(v)\ \cup\!!\bigcup_{w\to v}\phi_{w\to v}(C_w).       \tag{11.1}
$$

This includes limits on excluded cell boundaries: the affine maps extend continuously there, and their images are limits of legal finite-path values. For each state, its minimum is either a seed or the image of a predecessor minimum, because the edge maps are increasing. Fix one such attaining choice for every state. Following these choices backwards either reaches a seed or repeats a state. In the second case the minimum on the resulting cycle is the unique fixed point of a composition $e\mapsto\lambda^\ell e+B$ with $B\in K$ and $\ell\ge1$. It equals $B/(1-\lambda^\ell)\in K$. Back-substitution gives all preceding minima in $K$. The identical argument with maxima proves the other extremum statement.

Iterating (11.1) to depth $\ell$ expresses $C_v$ as a finite union of seed-path points of length less than $\ell$ and images of sets $C_w$ under length-$\ell$ paths. Every such component has diameter at most $\lambda^\ell$ and has extrema in $K$. Suppose $(a,b)\cap C_v=\varnothing$ and $a\in C_v$. Choose $\ell$ with $\lambda^\ell<b-a$. A component containing $a$ cannot reach $b$ and has no point in $(a,b)$, so its maximum is $a$. Hence $a\in K$. If $b\in C_v$, use the minimum of a component containing $b$. $\square$

**Theorem 11.2 (Effective algebraic endpoint tests at fixed discrepancy).** Given $k\ge1$ and a semialgebraic terminal condition on $(x_n,y_n)$ with effectively given real algebraic coefficients, it is decidable whether a horizon with $D_n=k$ satisfies that condition.

*Proof.* For each residue pair in (9.2), substitution and univariate real-algebraic root isolation partition the terminal condition into finitely many intervals and singleton points of $e$, with real algebraic endpoints and the prescribed open or closed inclusion. Membership of an algebraic number in $K$ is decidable, for example by exact arithmetic in the compositum of its number field with $K$ and testing whether its coordinates outside the $K$ subspace vanish.

Build the finite graph of Theorem 9.2, putting every terminal cut that belongs to $K$ into its initial cuts, as well as the branch and modulo-one cuts. Leave terminal endpoints outside $K$ out of this cut construction. On a cell, any restriction from a $K$ endpoint is constant, so retain exactly the states and terminal singleton cells permitted by that restriction; this filtering concerns terminal acceptance, not the intermediate graph paths. Singleton terminal targets in $K$ are decided by reachability of their singleton cells with the required residues and counter. Singleton targets outside $K$ are impossible, since all finite-path values lie in $K$. Inclusion at a non-$K$ endpoint can be replaced by exclusion for the same reason.

It remains, state by state with counter $k$, to test an open interval $I$ whose finite endpoints lie outside $K$. One-sided intervals are allowed; replace an infinite far endpoint by a bound outside $[0,1]$ lying outside $K$. Apply Lemma 11.1 to the full accessible graph, retaining counters $1,\ldots,k$. If $I$ meets $C_v$ in its interior, the definition of closure supplies a reachable value inside $I$. If it does not, the gap-endpoint conclusion prevents contact at either endpoint of $I$, so the compact set $C_v$ has positive distance from $I$ (unless it is empty, a case already removed). This also proves the assertion for a one-sided interval.

Both alternatives have effective semidecisions. For a positive answer enumerate finite paths and compare their exact $K$ values to the algebraic endpoints. For a negative answer, expand (11.1) to depth $\ell$, replacing each terminal $C_w$ in that expansion by $[0,1]$ and retaining the finite seed-path points. This gives a finite union $O_{v,\ell}$ of closed intervals and points, containing $C_v$. Every length-$\ell$ cylinder begins at an accessible state $w$. Choose one actual reachable value at $w$; extending along that cylinder gives a value in $C_v$ within $\lambda^\ell$ of every point of the cylinder interval. Thus every point of $O_{v,\ell}$ is within $\lambda^\ell$ of $C_v$. When $C_v$ has positive distance from $I$, an expansion eventually has $O_{v,\ell}\cap I=\varnothing$, certified by exact algebraic comparisons. Alternate these two searches. One terminates by the preceding dichotomy. The finite union over intervals, residues and terminal states decides the requested predicate, preserving every equality and endpoint convention. $\square$

## 12. Closed semialgebraic zero-start hitting and the original question

**Theorem 12.1 (Exact semialgebraic hitting from physical zero).** For the unique trajectory of Lemma 8.1, it is decidable whether there exists $n\ge0$ with $(x_n,y_n)$ in any given closed semialgebraic subset of the physical square, described by finitely many effectively given real algebraic polynomial signs and equalities. If a hit exists, the earliest horizon can be returned in binary. The same decidability assertion holds for arbitrary Boolean combinations of such conditions. The polynomial and singly exponential bit bounds of Theorems 9.1 and 9.2 apply to their stated rational affine subclasses; no corresponding bound is asserted here for the general semialgebraic problem.

*Proof.* Effective real algebraic procedures decide whether the set has nonempty Euclidean interior. If so, Lemma 2.2 applied to this trajectory gives a hit: every nonempty open part contains an interior box. Exact sequential enumeration of the orbit finds the earliest one.

Suppose instead that the interior is empty. After evaluating identically zero and constant defining polynomials, every member of the set lies on the zero set of a nonzero defining polynomial or on a side of the square. Indeed, away from this finite union all polynomial signs and square constraints are constant on a neighborhood; membership would give an interior neighborhood. Include the square boundary polynomials $X,Y,X-1,Y-1$ among the candidates.

First assume all coefficients lie in $K$. Apply Theorem 10.1 to each candidate polynomial. This gives a finite list of direct horizons and critical lines covering every possible hit. At the direct horizons compute the orbit exactly and test the original Boolean formula. On every critical line $x-2y=a-k\theta$, retain its line equality together with the original formula and use Theorem 11.2 at discrepancy $k$. This finite union decides existence. If any branch is positive, direct exact enumeration from zero terminates at the earliest horizon; existence has already been decided, so this last search is an effective total witness procedure on positive instances.

For arbitrary real algebraic coefficients take a finite compositum $E$ containing them and $K$. Expand each nonzero candidate polynomial in a $K$-basis of $E$ as $P=\sum_i\beta_iP_i$ with $P_i\in K[X,Y]$. At every orbit point, which lies in $K^2$, $P=0$ forces every $P_i=0$ by linear independence. Choose any nonzero $P_i$ and apply Theorem 10.1 to obtain a covering of all possible zeros of $P$ along the orbit. Keep the original algebraic signs and equalities in all finite and critical-line tests. Theorem 11.2 already admits these coefficients and endpoints. Hence the same finite reduction works. Literal representative endpoints, including unattainable singleton coordinate $1$, are preserved throughout. $\square$

Tom Meyerovitch and Aidan Young's *Rationality and computability of the covering radius for sofic shifts*, arXiv:2603.21449v1, equation (6), defines $V(G,H,P)=\lim_{n\to\infty}V_n(G,H,P)/n$. The displayed finite-horizon definition immediately before it is the maximum over whole Alice walks in $H$ of the minimum over whole Bob walks in $G$, with both Bob endpoints free. Question 6.1 asks, for two primitive graphs and $\mathbb Q(\sqrt2)$-valued payoffs, whether an algorithm returns an exact value in finite time and whether that value belongs to $\mathbb Q(\sqrt2)$. The present results concern terminal reachability on one already specified tight trajectory in the cap-zero fixture of Proposition 5.1. They do not give an algorithm for those general input games or establish general field membership. [Original equation (6)](https://arxiv.org/html/2603.21449v1#S4.E6) · [Original Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1) · [arXiv source and authors](https://arxiv.org/abs/2603.21449v1)

The derivations in §§8–12 develop the authored research notes *Exact renormalization of the signed visit discrepancy at the physical zero start*, *Exact closed affine-face hitting on the four-rectangle Meyerovitch–Young Q6.1 zero-start orbit*, and *Exact hits of algebraic curves and semialgebraic sets on the same physical Q6.1 orbit*, supplied for this continuation on 3 December 2026. Their persistent source filenames are `zero-start-pell-discrepancy.txt`, `all-rational-affine-closed-face-hits.txt` and `closed-semialgebraic-zero-start-hits.txt`. The physical construction, its value-zero realization and recurrence are the previously published Theory claims cited in §8; the new proofs use that same construction. The original article's authorship and CC BY 4.0 license remain attributed to Meyerovitch and Young; the existing manuscript, provenance and source metadata are preserved. No academic priority is claimed, including for the classical strict-heavy phenomenon in half-interval rotation sums. General Question 6.1 and formalization of this continuation remain outstanding.

## 追加锚（本行以下为增补区）

## 13. Exact earliest-horizon search by numerical labels

The finite graph of Theorem 9.2 also admits a label-setting algorithm with the actual binary horizon as key. This supplies a direct dominance proof for merging states. For a fixed legal digit pair $(q,r)$, (8.2) gives

$$
n'=35(n-1)-6\lceil\delta(n-1)\rceil+6q+r.
$$

If $n_2>n_1$, the corresponding ceiling difference is at most $n_2-n_1$ because $0<\delta<1$ and $n_2-n_1$ is an integer. Therefore the successor difference is at least $29(n_2-n_1)>0$. Every continuation from one graph state is valid for every actual horizon represented by that state, with identical successor states and acceptance. Replacing a label by a smaller horizon consequently gives a smaller horizon throughout any common continuation. Each inverse edge also strictly increases its own horizon.

Initialize the priority queue with the six seeds and retain only the smallest horizon and its exact integer pair at each state. When the queue pops its smallest unsettled label, that label is final. If a smaller path to that state existed, consider its first unsettled state. Its predecessor, if any, already had a settled label no greater than that path's predecessor by induction. The edge and dominance property would have queued the first unsettled state with a label at most its actual prefix horizon, hence smaller than the popped label. The same contradiction follows if this first state was an initial seed. The first accepting state popped returns the true earliest positive horizon. Test horizon zero separately using the original predicate, as in Theorem 9.2.

Each settled state is expanded once. A label stored by the queue extends a path of settled predecessors and has at most the number of graph states inverse steps. In each step the bit length grows by at most a constant, so this algorithm has the same singly exponential bound for exact earliest reconstruction. Independent exact replay of the numerical-label search and the ordered breadth-first search agreed on 84 critical target and rectangle pairs.

## 追加锚（本行以下为增补区）

## 14. Finite versus unbounded exact semialgebraic returns

Continue on the unique physical zero-start trajectory of Lemma 8.1, with literal representatives in $[0,1)^2$, $K=\mathbb Q(\sqrt2)$ and $\lambda=\delta^2\in(0,1)$. The results below extend the exact terminal-hit decision of §§8–13, published in [Theory #271](https://github.com/the-omega-institute/trureturing-source-theories/pull/271) at revision `f3fe698b3a972cbac95c04476ce4dc935f561720`. A target is tested only at its return horizon. Path length always counts inverse-graph edges; seeds have length zero.

**Lemma 14.1 (Cycles and graph-directed tail limits).** Fix a discrepancy bound $k\ge1$ and the finite graph of Theorem 9.2, refined by any finite collection of terminal cuts in $K$ as in Theorem 11.2. Delete states inaccessible from the six seeds and let $M$ be the number of remaining states. For acceptance by whole states, including retained singleton cells, accepted horizons are unbounded exactly when a directed cycle can reach an accepting state; otherwise every accepted path has length less than $M$. For every remaining state define

$$
A_v=\bigcap_{m\ge0}\overline{\{e:\ e\text{ is attained by a seed path of length at least }m\text{ ending at }v\}}\ \subseteq[0,1].
$$

Call $v$ surviving if a directed cycle can reach it. Then $A_v$ is nonempty compact exactly for surviving $v$, and on those states

$$
A_v=\bigcup_{\substack{w\to v\\w\text{ surviving}}}\phi_{w\to v}(A_w),\qquad
\phi_{w\to v}(e)=\lambda e+b_{w\to v},\quad b_{w\to v}\in K.       \tag{14.1}
$$

Both extrema of every nonempty $A_v$ lie in $K$. If $(a,b)$ misses $A_v$, either endpoint that belongs to $A_v$ lies in $K$.

*Proof.* Whole-cell legality makes every seed path, including any finite number of repetitions of a directed cycle followed by a fixed suffix, an actual horizon by Lemma 8.2. Each edge strictly increases that horizon. Conversely any path of at least $M$ edges repeats a state, giving a cycle with a suffix to its endpoint. There are only finitely many bounded-length paths, so unbounded path lengths and unbounded horizons are equivalent. This proves the cycle criterion and, by nested compactness in $[0,1]$, the assertion about nonempty $A_v$.

Extending paths whose lengths tend to infinity proves the inclusion from right to left in (14.1). For the reverse inclusion, approximate a point of $A_v$ by terminal errors of paths of lengths tending to infinity. A subsequence has a fixed final edge; compactness supplies a convergent subsequence of its predecessor errors. The predecessor lengths still tend to infinity, so their limit belongs to $A_w$. Continuity proves (14.1), even when a limit lies on an excluded cell boundary.

For each surviving state choose once an incoming edge attaining its minimum in (14.1). Because all maps increase, that minimum is the image of the predecessor minimum. Following these fixed choices backwards repeats a state. On the resulting cycle its minimum solves $a=\lambda^d a+B$ with $d\ge1$ and $B\in K$, hence $a=B/(1-\lambda^d)\in K$. Back-substitution proves the claim for every minimum; maxima are identical. Expanding (14.1) to depth $d$ gives finitely many compact pieces $\phi_{\rm path}(A_w)$ with extrema in $K$ and diameter at most $\lambda^d$. If $a\in A_v$ and $(a,b)$ misses $A_v$, choose $d$ with $\lambda^d<b-a$. A piece containing $a$ cannot jump to $b$ and has no point in $(a,b)$, so its maximum is $a\in K$. The other endpoint uses a minimum. $\square$

**Lemma 14.2 (Terminating cover decision and exact finite length bound).** At fixed discrepancy, every real algebraic semialgebraic terminal test can be classified as having unbounded accepted horizons or finitely many, with an effective exclusive bound on the accepted path lengths in the latter case.

*Proof.* Use (9.2) and exact univariate algebraic root isolation as in Theorem 11.2. Put every terminal endpoint in $K$ into the finite pullback partition. Restrictions from such endpoints select accepting cells, retaining equality cells exactly when required; they never delete intermediate graph paths. Whole-cell and singleton acceptance is settled by Lemma 14.1, with exclusive bound $M$ in the finite case. A singleton outside $K$ is unreachable because every actual error is in $K$; inclusion at any non-$K$ endpoint can likewise be replaced by exclusion. After enforcing the $K$ sides by terminal cells, each remaining interval test at a state has the form $e\in I=(\alpha,\beta)$ with endpoints outside $K$. A missing far endpoint can be replaced by a real algebraic endpoint outside both $K$ and $[0,1]$. This also treats mixed endpoints.

For a nonsurviving terminal state every path already has length less than $M$. For a surviving state $v$, if $I$ meets $A_v$, openness and the definition of $A_v$ give actual accepted paths of arbitrarily large lengths. Otherwise Lemma 14.1 prevents contact at $\alpha$ or $\beta$, so compactness gives $\operatorname{dist}(A_v,\overline I)>0$.

For $L\ge0$, enumerate all directed paths of length $L$ ending at $v$ whose initial state survives, and form the finite outer cover

$$
U_v(L)=\bigcup_{\substack{w\overset{L}{\longrightarrow}v\\w\text{ surviving}}}\phi_{\rm path}([0,1]).                  \tag{14.2}
$$

Iteration of (14.1) proves $A_v\subseteq U_v(L)$. Every constituent cylinder interval has diameter $\lambda^L$ and contains the image of some point in the nonempty $A_w$, hence a point of $A_v$. Thus every point of $U_v(L)$ is within $\lambda^L$ of $A_v$. Test by exact algebraic comparisons whether an individual cylinder lies wholly inside $I$, or whether $U_v(L)\cap\overline I=\varnothing$. The former certifies unbounded returns. If $A_v\cap I\ne\varnothing$, sufficiently small cylinders containing an interior point give the former certificate; otherwise positive separation eventually gives the latter. Increasing $L$ therefore terminates.

For a negative certificate at depth $L$, no accepted path has length at least $L+M$. Indeed, remove the last $L$ edges of such a path. Its prefix has at least $M$ edges and repeats a state, so its endpoint $w$ survives. The remaining suffix puts the actual terminal error in a cylinder of $U_v(L)$, contradicting the certificate. This proves the exclusive bound $L+M$. Taking the maximum of the finitely many terminal bounds and enumerating all shorter seed paths gives the complete finite set after exact terminal testing and horizon deduplication. One representative per state would not suffice for this enumeration. The actual error partition remains $[0,1)$: its endpoint $1$ is allowed in limits and covers, never as an actual singleton state. $\square$

**Theorem 14.3 (Return finiteness and complete finite enumeration).** Given any semialgebraic target $T\subseteq[0,1]^2$ by a finite Boolean formula of polynomial signs and equalities with effectively given real algebraic coefficients, it is decidable whether

$$
\mathcal R(T)=\{n\in\mathbb Z_{\ge0}:(x_n,y_n)\in T\}
$$

is finite or unbounded. In the finite case an exact finite horizon cutoff and the entire sorted list $\mathcal R(T)$ can be returned.

*Proof.* Nonempty two-dimensional interior gives unbounded returns by Haar empirical distribution in Lemma 2.2: an interior box has positive Haar measure and positive limiting visit frequency. For empty interior, the reduction of Theorem 12.1 covers every possible hit by the zeros of finitely many nonzero defining or square-boundary polynomials. It then gives a computable direct horizon bound $N_0$ and finitely many critical lines at fixed positive discrepancies covering all later hits. For coefficients in an effective algebraic extension $E/K$, expand each candidate polynomial in a $K$-basis of $E$; at orbit points in $K^2$, its vanishing forces each coefficient polynomial over $K$ to vanish. Choose a nonzero coefficient polynomial for the covering argument of Theorem 10.1. Keep the original algebraic Boolean formula and the critical-line equality in all terminal tests. These are coverings, so extraneous candidates produce no false returns.

Apply Lemma 14.2 to every critical terminal subproblem. If any has unbounded returns, so does $T$. Otherwise all have exclusive finite path-length bounds; choose $B\ge1$ at least their maximum, or $B=1$ if there are no critical subproblems. The exact inverse update (8.2), for source horizon $n\ge1$, gives

$$
n^+=35(n-1)-6h+6q+r\le35n+7\le42n.
$$

Seeds have horizon at most $6$, so every accepted critical path of length less than $B$ has horizon at most $6\cdot42^{B-1}$. Consequently

$$
H=\max\{N_0,\ 6\cdot42^{B-1}\}                              \tag{14.3}
$$

is a certified inclusive finite cutoff: no hit has $n>H$. Enumerate direct horizons through $N_0$ (including zero) and every seed path of length less than its applicable finite bound, reconstruct its exact integer horizon and test the original formula. Sort and deduplicate the union. The covering and length bounds prove this list equals $\mathcal R(T)$; alternatively exact enumeration through $H$ gives the same list. No general complexity bound is claimed beyond the rational affine subclasses of §9. For a geometric singleton, injectivity of $x_n=\{n\theta\}$ shows that this procedure returns either no horizon or its unique horizon. $\square$

This continuation develops the supplied research note `semialgebraic-return-finiteness.txt` (3 December 2026). The read-only independent review under `return-finiteness-audit/consensus-rnd/sshx/3089ac4071a400c256223b80/attempt-1` approved the cycle, limit-set, endpoint and cutoff arguments; its independent exact arithmetic replay compared 12,001 horizons and 1,746 inverse edges, including finite and unbounded physical strict-segment examples. That finite replay corroborates the proofs above. Existing authorship and licenses remain as attributed in §12. Meyerovitch–Young Question 6.1 still asks for finite-time exact computation and $\mathbb Q(\sqrt2)$ membership of the asymptotic offline value for arbitrary primitive input graphs, with whole Alice and Bob walks and free Bob endpoints. This section decides exact return times only on the already specified physical zero-start tight trajectory of Proposition 5.1; it does not resolve that general question. General Q6.1 and formalization of this continuation remain outstanding.

## 追加锚（本行以下为增补区）

## 15. Exact counting rates of terminal critical affine returns

Continue only on the unique physical zero-start trajectory of Lemma 8.1, with the literal representatives $(x_n,y_n)\in[0,1)^2$, $K=\mathbb Q(\sqrt2)$, $\delta=3-2\sqrt2$, and $\kappa=\delta^{-2}=17+12\sqrt2$. Fix a positive discrepancy $k$, an integer $a$, and a closed $K$-endpoint rectangle $R\subseteq[0,1]^2$. Define

$$
H_{k,a,R}(N)=\#\{1\le n\le N:(x_n,y_n)\in R,\ D_n=k,\ x_n-2y_n=a-k\theta\}.
$$

The zero horizon is absent because $k>0$. The terminal condition is tested with the actual representatives, including the literal exclusion of the coordinate endpoint $1$.

**Theorem 15.1 (Finite or exact power-logarithmic terminal return rate).** Refine the finite reverse graph of Theorems 9.2 and 11.2 by the terminal cuts for the equality and rectangle above. Keep a distinct labelled edge for every legal digit pair $(q,r)$, including parallel edges, and keep every actual seed occurrence. Delete states that are unreachable from a seed or that cannot reach an accepting terminal state. If the resulting graph has no directed cycle, then $H_{k,a,R}(N)$ is eventually constant, and all hits occur below an effective finite bound supplied by the finite case of Theorem 14.3.

Otherwise, for each remaining strongly connected component $C$ let $A_C$ be its adjacency matrix with edge multiplicities, let $\rho$ be the largest spectral radius among the components, and let $j$ be the largest number of components of radius $\rho$ occurring on one directed route from a seed to an accepting state in the condensation graph. Then $\rho\ge1$, $j\ge1$, and

$$
H_{k,a,R}(N)=
\begin{cases}
\Theta\!\left(N^{\log\rho/\log\kappa}(\log N)^{j-1}\right),&\rho>1,\\[2mm]
\Theta\!\left((\log N)^j\right),&\rho=1.
\end{cases}
$$

Both $\rho$ and $j$ are effectively computable by finite exact algebraic operations. The exponent in the first line is strictly less than one. The finite/unbounded alternative and the effective finite cutoff used in the first paragraph are exactly the classification of §14; this theorem supplies the rate in its unbounded case.

*Proof.* Lemma 8.2 gives a bijection between actual horizons and paths in the reverse multigraph: a nonseed horizon has one predecessor and one digit pair, while each seed occurrence is retained separately. Thus graph paths are counted with their labelled edges and seed multiplicities; merging two paths at a state is allowed only for future-state computation and never for their multiplicity. The counter is nondecreasing, so deleting states with counter above $k$ loses no accepting path. The terminal equality and the closed rectangle are constant on the retained terminal cells, including singleton cells.

Let $C(L)$ be the number of accepting paths of depth at most $L$. For a source horizon $n\ge1$, put $e=\lceil\delta(n-1)\rceil-\delta(n-1)$. Equation (8.2) gives, for every legal digit pair,

$$
 n'-1=\kappa(n-1)+6q+r-1-6e,
 \qquad 0<6q+r-1-6e\le41.                         \tag{15.1}
$$

Hence $n'-1\ge\kappa(n-1)$ and $n'-1\le\kappa(n-1)+41$. Seeds $2,\ldots,6$ satisfy the same comparison from depth zero, and every child of seed $1$ has horizon between $7$ and $42$. Consequently one may take $A=6/\kappa$ and $B=6+41/(\kappa-1)$: iterating the upper bound gives $n\le1+5\kappa^\ell+41(\kappa^\ell-1)/(\kappa-1)$, while the lower bound for seed $1$ starts with $n-1\ge6$ after its first edge. These choices also cover depth zero. Thus a path of depth $\ell$ has

$$
 A\kappa^\ell\le n\le B\kappa^\ell.                 \tag{15.2}
$$

In particular, for all sufficiently large $N$,

$$
 C(\lfloor\log_\kappa(N/B)\rfloor)
 \le H_{k,a,R}(N)
 \le C(\lfloor\log_\kappa(N/A)\rfloor).             \tag{15.3}
$$

The no-cycle alternative is finite by Lemma 14.1; the empty trimmed graph has no hits. In the cyclic alternative, a directed integer-adjacency cycle gives spectral radius at least one, so $\rho\ge1$ and $j\ge1$.

There are finitely many routes through the condensation DAG. Fix one route, its seed and target vertices, and one connecting edge between each successive pair of components; the remaining walk lengths lie inside the components. In an irreducible component of radius $r$, Perron--Frobenius applied to the primitive diagonal blocks of a period-th power gives $O(r^\ell)$ walks between fixed entry and exit vertices, and a positive constant times $r^\ell$ on every sufficiently large permitted residue class. This statement preserves periods and does not assume eventual positivity of the original block.

Suppose first that $\rho>1$. Along a fixed route, lengths spent in components of radius less than $\rho$ have a convergent normalized geometric sum. If the route has $s$ components of radius $\rho$, the remaining internal lengths have $O((L+1)^{s-1})$ weak compositions, so the route contributes $O(\rho^L(L+1)^{s-1})$. A route with no critical component contributes $O(\rho^L)$ by the convergent product of normalized noncritical sums; an acyclic singleton permits only zero internal length. Summing over exact lengths up to $L$ preserves $O(\rho^L(L+1)^{j-1})$ because $\rho>1$. Summing the finitely many routes therefore gives that cumulative upper bound. For a route attaining $j$, fix permitted connector walks and permitted base lengths in the critical components. Choose a common multiple of their periods and add that multiple times nonnegative integers whose sum fills the available depth to within a fixed residue error. There are $\Theta((L+1)^{j-1})$ choices, each contributing $\Theta(\rho^L)$ paths. This gives the matching cumulative lower bound for all sufficiently large $L$, despite periodic gaps in individual exact depths.

If $\rho=1$, every cyclic component is critical: any component containing a cycle has radius at least one. All other components are acyclic singletons. The fixed-entry--exit counts are bounded on their permitted residues, and allowing the $j$ critical lengths to have total at most $L$ gives $\Theta((L+1)^j)$ choices. The same composition argument gives the upper bound. Substitution of (15.2) proves the two displayed rates.

The set $\{(x,y)\in R:x-2y=a-k\theta\}$ has Haar measure zero. Haar empirical distribution from Lemma 2.2, applied on the torus to arbitrarily small neighborhoods of the compact image of this line-square intersection (including seam points), gives $H_{k,a,R}(N)=o(N)$. If $\rho\ge\kappa$, the lower bound for $\rho>1$ would be at least a positive multiple of $N$, since $j\ge1$, a contradiction. Thus $\rho<\kappa$ and $\log\rho/\log\kappa<1$. Compute the strongly connected components and their integer adjacency characteristic polynomials; real algebraic root isolation and comparison compute their Perron radii exactly. Weight a component by one when its radius is $\rho$ and by zero otherwise. A longest weighted seed-to-target route in the condensation DAG computes $j$. These operations are finite and exact. The no-cycle alternative is precisely the finite alternative already proved in §14. $\square$

The exact audited full-square fixtures make the rates concrete. For $R=[0,1]^2$, the pullback cuts are $0,\delta,2\delta,1$ at $k=1$ and $0,\delta,3\delta,1$ at $k=2$; in either case there are six cells.

| discrepancy | intercepts $a$ | reachable/trimmed states | labelled edges | maximal $\rho$ | $j$ | rate |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| $k=1$ | $-1,0$ | $9/9$ | $78$ | $9$ | $1$ | $\Theta(N^\alpha)$ |
| $k=2$ | $-1,0,1$ | $33/33$ | $432$ | $9$ | $2$ | $\Theta(N^\alpha\log N)$ |

Here

$$
\alpha=\frac{\log 9}{\log(17+12\sqrt2)}
      =\frac{\log 3}{\log(3+2\sqrt2)}
      \approx0.6232387178649079.
$$

For $k=1$, each intercept has one radius-nine eight-state component, period one, with characteristic polynomial
$\lambda^4(\lambda-9)(\lambda-3)^2(\lambda-1)$ and positive right eigenvector $(1,\ldots,1)$. In the audit state order $1,\ldots,8$, its exact adjacency matrix is

$$
\begin{pmatrix}
2&1&0&0&2&1&2&1\\
1&2&0&0&1&2&1&2\\
0&0&2&1&2&1&2&1\\
0&0&1&2&1&2&1&2\\
2&1&0&0&2&1&2&1\\
1&2&0&0&1&2&1&2\\
0&0&2&1&2&1&2&1\\
0&0&1&2&1&2&1&2
\end{pmatrix}.
$$

Every row sums to nine and there are self-loops; the audit checks irreducibility. The remaining state is transient with six outgoing labelled edges. The full-square target $a=1$ at $k=1$ is empty. The exact accepting depth counts for $a=-1$ are

$$
1,12,108,972,8748,78732,708588,6377292,57395628,516560652,4649045868,41841412812,376572715308,3389154437772,30502389939948,
$$

and for $a=0$ they are

$$
2,12,108,972,8748,78732,708588,6377292,57395628,516560652,4649045868,41841412812,376572715308,3389154437772,30502389939948.
$$

From depth one onward both sequences equal $12\cdot9^{\ell-1}$. The maximizing route witnesses are seed horizon $3$ for $a=-1$ and seed horizon $5$ for $a=0$.

For $k=2$, there are two radius-nine eight-state components, four singleton radius-one components with loops, and thirteen acyclic singleton components. Each radius-nine component has the same characteristic polynomial and period one as above, with all-ones positive right eigenvector and exact row sum nine. All three intercepts have $j=2$. Their exact accepting depth counts through depth fourteen are respectively

$$
\begin{aligned}
a=-1:;&0,8,140,1836,21708,242028,2598156,27162540,278475084,2812385772,28066462092,277393070124,2719691832780,26485614309996,256446019124748,\\
a=0:;&2,36,516,6372,72900,796068,8424324,87156324,886443588,8896322340,88331871492,869371577316,8493806800836,82469424652452,796451292876420,\\
a=1:;&1,28,376,4536,51192,554040,5826168,59993784,607968504,6083936568,60265409400,591978507192,5774114968056,55983810342456,540005273751672.
\end{aligned}
$$

The exact maximizing transitions replay as $3\xrightarrow{(2,4)}80$ for $a=-1$, $3\xrightarrow{(2,2)}78$ for $a=0$, and $3\xrightarrow{(4,2)}90$ for $a=1$. Independent exact replay through $N=100000$ checked all $100000$ literal discrepancies and all $99994$ nonseed inverse steps with no missing or duplicate horizons. It found $1188$ horizons with $D_n\le1$ and $8167$ with $D_n\le2$; the terminal counts $(a=-1,0)$ at $k=1$ were $(594,594)$, and $(a=-1,0,1)$ at $k=2$ were $(986,3490,2503)$.

**Theorem 15.2 (Explicit complete-discrepancy-level formula).** For every fixed $k\ge1$, without restricting the integer intercept or a terminal rectangle, let

$$
H_k(N)=\#\{1\le n\le N:D_n=k\}.
$$

Then

$$
H_k(N)=\Theta_k\!\left(N^\alpha(\log N)^{k-1}\right),
\qquad
\alpha=\frac{\log 9}{\log(\delta^{-2})}
       =\frac{\log 3}{\log(\delta^{-1})}.
$$

*Proof.* On a reverse edge from a source with $z=J-1$ and $h=\lceil\delta z\rceil$, equation (8.3) has zero increment exactly when $r$ is odd and $t-J$ is odd. Since $t=6z-h+q$, this is equivalent to $q\equiv z-h\pmod2$. There are at most three choices of $q$ of the required parity and three odd choices of $r$, hence at most nine zero-increment edges. For odd $r$, (8.2) gives $z^+\equiv z$ and $h^+\equiv h+q+1\pmod2$; under $q\equiv z-h$, their difference is odd. From an odd-parity state all nine pairs

$$
(q,r)\in\{1,3,5\}\times\{1,3,5\}
$$
are legal on the whole error interval $0\le e<1$. Indeed, $e_{\rm int}=1+\delta(e-q)$ lies strictly between zero and one, and

$$
e^+=1+\delta(1-r)+\delta^2(e-q).
$$

Its upper bound is strict because $e<1\le q$ and $r\ge1$; the lower bounds for the nine choices follow from

$$
1-5\delta>0,\qquad 1-4\delta-5\delta^2>0,
$$

since $0<\delta<1/5$. These nine edges have zero increment and keep odd parity. The pair $(q,r)=(2,2)$ has increment one; for even $r$, $z^+-h^+\equiv z-h-q\pmod2$, so it also keeps odd parity. Its first error satisfies $0<1+\delta(e-2)<1$, and its second is $1-\delta+\delta^2(e-2)\in(0,1)$, using

$$
1-\delta-2\delta^2>0.
$$

Seed horizon $1$ has $z=h=e=0$ and $D_1=1$. The initial pair $(2,1)$ is legal since $1-2\delta\in(0,1)$ and $1-2\delta^2\in(0,1)$. It has zero increment and reaches horizon $13$, where $z^+-h^+=12-3=9$ is odd. Therefore, at depth $\ell\ge k$, choose the first edge $(2,1)$, choose $k-1$ of the remaining $\ell-1$ positions for $(2,2)$, and choose any of the nine odd pairs elsewhere. This gives

$$
\binom{\ell-1}{k-1}9^{\ell-k}
$$

distinct horizons of discrepancy $k$ at depth $\ell$. Conversely, every positive increment is one or two, every seed discrepancy is at least one, and a path ending at discrepancy $k$ has at most $k-1$ positive-increment positions. Choosing their positions and their at most $36$ digit labels gives

$$
O_k\!\left(9^\ell(\ell+1)^{k-1}\right)
$$

paths at depth $\ell$. The depth-horizon comparison (15.2), followed by summation over depths, turns these matching bounds into the displayed formula. For a nonempty cyclic terminal graph, $H_{k,a,R}(N)\le H_k(N)$; Theorem 15.1 would contradict this comparison if $\rho>9$, regardless of the fixed logarithmic factors. Thus every individual terminal critical-face spectral radius is at most $9$. $\square$

This continuation develops the supplied research note `critical-return-count-growth.txt` (3 December 2026), including its final complete-level argument; its SHA-256 is `9f445bbe3c3a6c640881c07786d4b8e525af58a2e2318ce6ad74595e8c783919`. The independent review at `critical-count-growth-audit/consensus-rnd/sshx/b282a4d89d67d4d0bea5dda3/attempt-1` approved both arguments; `exact-results.json`, `graph-k1.json`, `graph-k2.json` and `spectral-certificates.json` retain the exact finite replay and spectral certificates. These finite checks corroborate the proofs and are not substituted for them.

This section uses §14's finite/unbounded return classification and the exact terminal graph of Theorem 9.2 only for the fixed arithmetic condition on the original four-rectangle zero-start orbit. It makes no claim about general Question 6.1, no claim for arbitrary input games or trajectories, and no external priority claim. Existing authorship and licenses remain as attributed in §12. General Q6.1 and formalization of this continuation remain outstanding.

## 追加锚（本行以下为增补区）
## 16. Reward and elapsed time for the partially shared rotation

Put $a=\sqrt2-1$, $b=a/2$, and $K=\mathbb Q(\sqrt2)$.
Consider the closed skew from §2 with the following literal guards
and translations.

| Guard | Source rectangle | Translation |
| --- | --- | --- |
| $B$ | $[0,1/2]\times[0,1-b]$ | $(a,b)$ |
| $A$ | $[0,1/2]\times[1-b,1]$ | $(a,b-1)$ |
| $C$ | $[1/2,1-a]\times[0,1]$ | $(a,0)$ |
| $D$ | $[1-a,1]\times[0,1]$ | $(a-1,0)$ |

Refine these rectangles by finitely many cuts in $K$. Each refined
cell $Q_s$ has a finite nonempty menu of scalar rewards $r_{so}\in K$
and positive integer physical durations $d_{so}$. The options share
the same guard and translation on the cell. At a shared boundary
allow all indicated closed lifts.

**Theorem 16.1 (Exact weighted rate on assignment-tight paths).**
Writing $v_s$ for the area of $Q_s$, the largest assignment-tight
rate per physical step is the exact element of $K$

$$
U=\max_{(o_s)_s}
\frac{\sum_s v_s r_{s o_s}}{\sum_s v_s d_{s o_s}}.
\tag{16.1}
$$

It is attained from every literal start in the square with free
terminal vertex. For every positive rational $\epsilon$ one can
compute a uniform constant bounding excess above $(U+\epsilon)$
times duration on all finite assignment-tight segments.

**Proof.** The marginal of every stationary closed skew law is
Haar by §2. The same is true after refining by the closed menu
labels and projecting. Boundaries have Haar measure zero. At price
$t$ the stationary mean excess per macro is at most

$$
H(t)=\sum_s v_s\max_o(r_{so}-t d_{so}).
$$

The largest ratio in (16.1) is its unique zero. This follows by
maximizing the numerator of reward minus price times duration
independently in each cell, and using the positive denominators.
A selector maximizing the excess at $U$ gives stationary mean
exactly zero. Empirical measures of successive shifts have
stationary limit points on the compact closed path space.
This proves attainment and a uniform sublinear upper bound on
excess for arbitrary finite tight segments. For the latter bound,
arbitrarily long violating segments could be continued and
averaged to give a stationary law with positive excess.

One can test finite tight words by pulling back each closed
rectangular constraint along its prefix translations. This gives
finite weak linear inequalities over $K$. Let $A_j$ be the maximum
excess over all length-$j$ macro words feasible from some literal
start. The search for the first $j$ with $A_j\le\epsilon j$ terminates
by the uniform upper bound. Decompose an arbitrary word into those
blocks and one short remainder. The duration of a block is at least
its macro count, so this gives the claimed bound by including the
maximum absolute excess of a remainder. For the physical game,
the terminal minimum and any unfinished petal contribute bounded
ends as described below. $\square$

For the actual realization, take complete three-state Bob, with
payoff rows recording the source and columns the destination.
The offline score row starts at $(0,0,0)$ and updates by
$F_M(w)_j=\min_i(w_i+M_{ij})$, with terminal score $\min_j w_j$.
This recursion follows from conditioning legal full walks on their
last edge. For a guard $Q=[l_1,u_1]\times[l_2,u_2]$ and translation
$\delta=(\delta_1,\delta_2)$, put $\delta_0=0$ and
$c_j=\delta_j-(\delta_1+\delta_2)/3$. The physical matrix is

$$
M_Q(i,j)=r+c_j+
\begin{pmatrix}
0&u_1&u_2\\ -l_1&0&1\\-l_2&1&0
\end{pmatrix}_{ij}.
$$

The diagonal candidates show that the mean score increment is at
most $r$. They all minimize exactly on the guard in projective
coordinates $x=w_1-w_0,\ y=w_2-w_0$, and then those coordinates
translate by $\delta$. The additional two pair comparisons are
$|x-y|\le1$, already implied by the square. The free Bob terminal
correction to the accumulated reward is bounded there. An arbitrary
positive duration is realized by padding on private Alice vertices.
The padding matrix has zero diagonal and constant positive
off-diagonal entries larger than the common reachable score spread.
Each padding step fixes the score row exactly. A finite matrix's
output spread is bounded by the largest within-row difference of
its entries, by comparing the predecessor minimizing each column.
This gives a computable common bound on all reachable score rows
and on any unfinished petal.

## 17. An intrinsic obstruction to replacing the reset-free rate

**Theorem 17.1 (Three distinct rates in one primitive game).**
There is a six-edge primitive Alice game with two vertices, complete
three-state Bob, payoff field $K$, a prescribed Alice start and free
ends, with the following three rates at reward parameter $R=2$.

$$
U=\frac{38-8\sqrt2}{47}
\ <\
L=\frac{84-20\sqrt2}{69}
\ <\
V=\frac{5-\sqrt2}{4}.
$$

Here $U$ is the assignment-tight rate, $L$ is attained by a physical
path every nonempty finite contiguous word of which has a min-plus
product that cannot be written as $u_i+v_j$, and $V$ is the exact
unrestricted game value. All three constructions and strict comparisons hold for
every $R\in K$ with $R\ge1$ using the formulas below.

**Proof.** Use the guard matrices above with reward $R$ for $B$
and zero for $A,C,D$. At Alice's vertex $P$ take loops for $A,C,D$
and a reset loop of constant matrix $-1$. Split the $B$ macro into
an edge $P\to P'$ of matrix $M_B$ and an edge $P'\to P$ of padding
matrix with zero diagonal and off-diagonal value $8$. This gives
six physical edges. Both graphs are primitive. The score spread
after any of the guard edges is less than four by the preceding
row bound, so the padding is the identity on reachable rows.
The $B$ macro has duration two and the other guard macros have
duration one. Put $p_B=(1-b)/2$. Theorem 16.1 gives
$U=R p_B/(1+p_B)$.

For the exact full value let $h=R-a/2$ and $v=h/2$.
Bob's constant state-zero walk gives an upper score $nv+v$ at
every horizon $n$. In fact the state-zero diagonal fee on
$P\to P'$ is $2v$, the fee on $P'\to P$ is zero and every
loop fee is at most $v$. These are edgewise upper bounds by
$v$ plus the potential difference for potentials $0,v$.
Repeating the $B$ macro from zero has $w_0=kh$ after
$k$ macros with $x,y\ge0$. The exact updates on these
iterates are $x'=a+\min(x,1/2)$ and $y'=b+\min(y,1-b)$.
Thus the free-end value is at least $nv$ by stopping after the
first edge of the next macro at odd horizons. This proves
$V=v$, including when the named reset loop is forbidden.
Every closed comparison with a price in $K$ uses exact
quadratic arithmetic for this family.

For the strictly separated path, play three $B$ macros from
zero to reach $x_*=1/2+a,\ y=3b$. Thereafter play $B$ for
$0<y<1-b$ and $A$ for $1-b<y<1$. The literal zero-start
orbit never reaches a seam by irrationality. Substitution
in the matrices gives unique minimizing predecessor list
$(0,0,2)$ off the seams, keeps $x=x_*$ and updates $y$ by
$b$ modulo one. The state-zero gains are $R-a/2$ and
$1/3-a/2$ on the two branches, respectively. State zero
is the free terminal minimum. The branch frequencies are
$1-b,b$, giving the rate

$$
L=\frac{R(1-b)-a/3}{2-b}.
$$

Every finite factor on this path carries the incoming second
projective coordinate with coefficient one under a small
enough perturbation, by the strict predecessors and the
identity padding. For a factor meeting the initial three
macros a small positive perturbation of $y$ is carried by
the uncapped update throughout that finite prefix. It can be
chosen small enough to preserve all later strict inequalities
in the factor. A rank-one min-plus matrix would send every
incoming row to a single projective row, so no such factor
has rank one. The inequalities follow from $R\ge1$ and
$0<b<1/4$:

$$
L-U=\frac{R(1-b)/(3-b)-a/3}{2-b}>0,
\qquad
V-L=\frac{Rb-a/3+ab/2}{2(2-b)}>0 .
$$

The $B$ matrix's three principal mixed differences have distinct
positive absolute values $1/2,1-b,2$. A common-toll matrix has at
most two nonzero absolute mixed differences, including after row and
column offsets and permutations. The tight skew has dense actual
zero-start orbits by §2 and displacements generating two independent
dense additive coordinate groups. The exhibited off-guard branch
collapses the first coordinate and keeps an interval in the second.
Its rate exceeds (16.1) by a fixed positive amount, so assignment-tight
tails cannot bound all physical paths avoiding rank-one products.
$\square$

The weighted rate uses the Haar result already present in this
volume. The strict obstruction and the six-edge family were proved
and replayed in a Codex CLI research pass. The supremal rate over
all intrinsic rank-one-avoiding paths and unrestricted Question 6.1
remain open.
[Meyerovitch and Young v1, Equation (6)](https://arxiv.org/html/2603.21449v1#S4.E6)
[Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1)

## 追加锚（本行以下为增补区）
## 18. The exact pressure avoiding all rank-one products

Use the literal six-edge game of Theorem 17.1, with prescribed
start $P$ and $R\in K$, $R\ge1$. A word avoids rank one when
every nonempty contiguous physical factor has a min-plus product
that cannot be written in the form $u_i+v_j$. Keep the free
Bob endpoints and elapsed physical time. Write
$a=\sqrt2-1$, $b=a/2$ and $h=R-b$.

**Theorem 18.1 (Exact intrinsic reset-free rate).**
The largest limiting rate of an infinite rank-one-avoiding
physical path is

$$
L=\frac{R(1-b)-a/3}{2-b}.
$$

In fact every finite rank-one-avoiding word has offline score
at most $L$ times its physical length plus a constant depending
only on $R$. The path in Theorem 17.1 attains $L$.

**Proof.** We use $A,B,C,D$ for the four completed guard
macros. The reset loop itself has rank one, so it is absent.
Each padding after $B$ acts as the identity on every score
row that can exit its first edge, for arbitrary incoming
finite scores, by the within-row spread bound of §17.
Products of completed macros therefore have exactly the
same action on finite rows as their unpadded matrices.
An unfinished last $B$ edge contributes one bounded term,
so we first use only completed macros.

For any incoming finite score row, the output of a guard
matrix has projective coordinates $x=w_1-w_0\ge0$ and
$y=w_2-w_0\ge0$. Indeed its state-zero column is the
entrywise smallest of its three columns, as is seen from
the four rectangles and offsets in §16. Both output
coordinates are less than four by the spread bound.
For a nonnegative incoming pair $(x,y)$ the projective
maps take the following exact form. Write
$l_C=1/2$, $l_D=1-a$, $u_C=1-a$, $u_D=1$,
$d_C=a$, $d_D=a-1$, and $z_+=\max(z,0)$.

$$
\begin{aligned}
B(x,y)&=(a+\min(x,1/2),\ b+\min(y,1-b)),\\
A(x,y)&=(a+\min(x,1/2)+(1-b-y)_+,\ \min(b,(y+b-1)_+)),\\
e(x,y)&=(d_e+\min(x,u_e)+(l_e-x)_+,\ \min(y,1)+(l_e-x)_+),
\qquad e=C,D.
\end{aligned}
\tag{18.1}
$$

To obtain these formulas, remove the scalar reward and
the prescribed column shifts before taking the column minima.
The first is $\min(0,x-l_1,y-l_2)$, the second is
$\min(u_1,x,y+1)=\min(u_1,x)$ and the third is
$\min(u_2,x+1,y)=\min(u_2,y)$, using $x,y\ge0$ and
$u_1,u_2\le1$.

For an arbitrary finite min-plus matrix, the map on finite
incoming rows is projectively constant exactly when the
matrix has rank one. For the converse choose a finite
incoming row with one strictly lowest coordinate and the
other coordinates sufficiently high that the chosen matrix
row supplies every column minimum. A constant projective
output therefore forces every matrix row to have the same
projective coordinates. For a word with nonconstant output
choose two finite incoming rows with different outputs and
the line segment joining them. All prefix maps on the
segment are continuous piecewise affine. Choose an open
subinterval on which all prefix coordinates are affine
and the terminal output varies. No intermediate output
can be constant on this subinterval.

After any occurrence of $BBB$, the projective $x$ coordinate
is exactly $a+1/2$ for every incoming row. For the first
$B$, column differences give $x\ge a$ even without a
nonnegative incoming pair. The second gives $x\ge2a>1/2$,
and the third gives the asserted constant. Hence after
the first $BBB$ the nonconstant subinterval just chosen
has variation only in $y$. After that, each prefix has
exactly one varying coordinate on the subinterval. This
follows directly from (18.1). A variation in $y$ can
move to $x$ only through the underflow branch of $A$,
where the new $y$ is zero. A variation in $x$ can move
to $y$ only through the underflow branch of $C$ or $D$,
where the new $x$ is constant. The remaining branches
preserve the varying coordinate or erase it. Erasure
is excluded by nonconstancy of the terminal output. A
fixed coordinate may lie on a boundary of two formulas,
where they have identical values. A varying coordinate
can be taken in one affine piece by restricting the
subinterval.

For a prefix on this subinterval put $\Phi=y$ if the
varying coordinate is $y$ and $\Phi=x/2-b$ if it is $x$.
The actual zero-state Bob diagonal fees for $A,B,C,D$ are
$A_0=1/3-b$, $h$, $C_0=-a/3$, and $D_0=(1-a)/3$.
Let $w_e$ be fee minus $L$ times the macro duration and put

$$
t=\frac{h-2A_0}{2-b}>0 .
$$

Then $w_B=bt$ and $w_A=-(1-b)t$. The other two obey
$w_C\le w_D\le-2bt$. The last inequality follows from
$L-D_0-2bt=(22\sqrt2-28)/69$ at $R=1$ and its positive
slope $(1-3b)/(2-b)$ in $R$.

On every surviving step after the first $BBB$ one has
$w_e/t\le\Phi_{\mathrm{new}}-\Phi_{\mathrm{old}}$.
For a surviving $y$ coordinate the $B$ branch increases
$\Phi$ by $b$, the nonconstant $A$ branch decreases it
by $1-b$, and $C,D$ add a nonnegative amount. For a
surviving $x$ coordinate, $B$ increases it by $a$,
$A$ by at least $a$ and $C$ by $a$. The $D$ branch
decreases it by $1-a$, whose cost in $\Phi$ is at most
$2b$ since $(1-a)/2\le a$. For the switch from $y$ to $x$
in $A$, one has $y\le1-b$ and $x_{\mathrm{new}}\ge a$,
so $x_{\mathrm{new}}/2-b-y\ge-(1-b)$. For a switch
from $x$ to $y$ in $e=C$ or $D$, one has $x\le l_e$
and $y_{\mathrm{new}}\ge l_e-x$. Thus
$y_{\mathrm{new}}-x/2+b\ge b-l_e/2\ge-2b$.
These comparisons also cover limiting values of each
affine piece. Since $\Phi$ is bounded, the sum of the
centered diagonal fees after the first $BBB$ is bounded
above independently of the word.

Before the first $BBB$, a prefix with no such factor has
at most twice as many $B$ macros as other macros, plus
two. Its total centered fee is at most $2bt$ by the bounds
on $w_e$. Including the three $B$ macros costs another
$3bt$. If there is no $BBB$, the prefix estimate applies
to the entire word. Bob's path that stays in state zero
is legal for the entire physical horizon and its fee
gives an upper bound on the offline optimum. This proves
the uniform finite upper bound. The path of §17 attains
$L$ and avoids every rank-one factor. $\square$

Closed comparisons for the intrinsic pressure of this
family now reduce to a sign in $K$. The result retains the
actual elapsed durations, including the physical padding.
[Meyerovitch and Young, Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1)

## 追加锚（本行以下为增补区）
## 19. Finite factor tests strictly overestimate the intrinsic pressure

In the game of §18 let $L_N$ be the supremal limiting offline
rate of infinite physical paths from $P$ with no rank-one factor
of physical length at most $N$. Thus the intrinsic condition
of §18 imposes the tests for every $N$ simultaneously.

**Theorem 19.1 (Physical periodic separation at every finite length).**
For every $N\ge1$ and $R\ge1$, a periodic physical path from
$P$ satisfies all factor tests through length $N$ and has rate
strictly above $L$. In particular, with $h=R-b$ and $A_0=1/3-b$,

$$
L_N-L\ \ge\ \frac{h-2A_0}{192(N+2)^2}.
$$

There is also an upper bound $L_N\le L+O_R(N^{-1})$ as
$N\to\infty$.

**Proof.** Put $m=N+2$ and $\eta=1/(24m^2)$. For any rational
$p/q\in[0,1]$ with $1\le q\le m$, the polynomial
$f(z)=4z^2+4z-1$ is nonzero there with absolute value at
least $q^{-2}$. Since $f(b)=0$ and $|f'|\le12$ on $[0,1]$,
the distance from $b$ is at least $1/(12q^2)$. In particular
there is no such rational in $[b-\eta,b]$. Choose a rational
$s\in(b-\eta,b-\eta/2)$.

Use the periodic rotation code at step $s$, initially at zero.
Write $A$ when a step of that rotation crosses the seam and
$B$ otherwise. These are legal physical macros, with the $B$
padding retained. Every length-$m$ macro factor of this periodic
word occurs in the strict two-branch rotation of §17 at step $b$.
Indeed the rotation code lines for $m$ steps have boundaries
$-js$ modulo one for $0\le j\le m$. Their circular order is
constant as the step runs from $s$ to $b$, since a collision
would give a rational step with denominator at most $m$.
The word on each interval of phases is therefore constant,
with boundary words equal to the word on one adjacent interval
by the half-open convention. The strict $b$ orbit in §17
visits every open interval, so it realizes every one of these
words. A physical factor of length at most $N$ in the
periodic path fits inside a window of at most $m$ macros.
It occurs as a physical factor on the rank-one-avoiding
path of §17, including when it begins or ends in padding.

The physical score along the periodic path is exact.
For an actual second coordinate $y$ the two updates are
$\min(1,y+b)$ on $B$ and $\min(b,(y+b-1)_+)$ on $A$ by
(18.1). Both maps increase weakly in $y$ and in the step
parameter. At step $s$ the same updates give the actual
rotation coordinate because the actions are chosen by its
seam. Starting both coordinates at zero and using $b>s$,
induction shows that the physical coordinate is at least
the rotation coordinate. At each $A$ step the latter is
at least $1-s>1-b$. The physical $A$ step therefore has no
underflow loss in the state-zero fee. The $B$ step likewise
earns its full state-zero fee, and state zero gives the
free terminal minimum because both projective coordinates
are nonnegative. Thus the actual rate is

$$
F(s)=\frac{(1-s)h+s A_0}{2-s}.
$$

For $s<b$, use $F(b)=L$ and
$-F'(s)=(h-2A_0)/(2-s)^2\ge(h-2A_0)/4$. Since
$b-s>\eta/2$, this proves the displayed lower bound.

For the upper bound take $N\ge2$, and group completed
macros into blocks of $\lfloor N/2\rfloor$ macros, with
a final bounded remainder. The reset loop is forbidden
even at $N=1$. Each full block has physical length at most
$N$ and has nonconstant projective product. The proof of
§18 bounds the centered zero-state Bob fee for each such
block by a constant depending only on $R$, independent of
the score row at its start. Summing those bounds and
using the legal constant Bob walk gives the upper bound.
$\square$

**Corollary 19.2 (Nonregular language of intrinsic avoidance).**
The language of finite completed macro words whose physical
products avoid rank one is nonregular.

**Proof.** Give each macro its actual zero-state diagonal fee
and its physical duration. The supremal infinite rate of these
fees on avoiding words equals $L$. This follows from the fee
bound proved in §18 and the attaining path from §17. We show
that no eventually periodic avoiding word can attain the
same fee rate. If its periodic tail has no $BBB$, the counting
bound of §18 is strict at positive frequency, since
$w_e<-2bt$ for every non-$B$ macro. Otherwise there is a
first $BBB$ at finite time. In the bounded potential proof
of §18 every $C$ or $D$ step after it has a uniform positive
surplus in the inequality for the potential. In fact
$w_C/t\le w_D/t<-2b$ while every such potential change is
at least $-2b$. A periodic tail with any $C$ or $D$ therefore
has strictly smaller fee rate. For a periodic tail of $A,B$,
the centered rate can vanish only if the frequency of $A$
is exactly the irrational $b$, which is impossible.

A regular prefix-closed language is recognized by a finite
automaton with all surviving states accepting. Its maximal
asymptotic edge fee divided by elapsed duration is attained
by reaching and repeating a maximum-ratio cycle, since
cycle erasure bounds the excess contributed by the remaining
simple path. The maximum here would have to equal $L$ by
the attained infinite rate and the uniform finite bound.
The absence of an eventually periodic attaining word
contradicts that conclusion. $\square$

This obstruction uses the intrinsic rank-one condition on
physical words. The full original game value remains the
exact number of Theorem 17.1.
[Meyerovitch and Young, Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1)

## 追加锚（本行以下为增补区）
## 20. Sharp convergence of the finite physical factor tests

Use $L_N$, $L$, $a$, $b$ and the six-edge game of §§18–19, with
each $B$ macro taking two physical steps. All constants below can
depend on the fixed reward parameter $R\ge1$.

**Theorem 20.1 (Sharp quadratic rate for the full game).**
There is $C_R<\infty$ such that for every $N\ge1$,

$$
\frac{h-2A_0}{192(N+2)^2}
\ \le\ L_N-L\ \le\ \frac{C_R}{N^2},
\qquad h=R-b,\quad A_0=1/3-b.
$$

The upper bound also holds for the upper limiting rate of each
physical path passing the length-$N$ tests. In particular the
upper bound allows the macros $C,D$ as well as $A,B$.

**Proof.** The lower bound is Theorem 19.1. Write $v_e=w_e/t$
for the normalized centered fee in §18, where
$t=(h-2A_0)/(2-b)>0$. Then

$$
v_B=b,\qquad v_A=-(1-b),\qquad v_C\le v_D<-2b .
$$

Take $0<\delta\le\min(1-3b,-2b-v_D)$. The finite proof of
§18 in fact gives, for every complete macro word with
nonconstant product,

$$
\sum_e v_e\le C-\delta\,\#\{C,D\},\qquad C=4+6b.
\tag{20.1}
$$

To see the strict margin, before the first $BBB$ the number
of $B$ macros is at most twice the number of other macros
plus two. Each other macro contributes at most $-2b-\delta$.
Including the first $BBB$ adds $3b$. In the varying-coordinate
potential proof for the suffix, each $C,D$ step has potential
change at least $-2b$. Thus such steps have a surplus of at
least $\delta$ over their normalized fee. The full potential
change is bounded above by $4+b$. The same counting estimate
handles a word with no $BBB$. This proves (20.1).

We next bound the range of the second coordinate after a long
substring using only $A,B$. The first step makes both coordinates
nonnegative, and the formulas (18.1) give $0\le y\le1$ after the
second step. On $[0,1]$ subsequent $A,B$ steps clip the
translation by $b-1,b$, respectively, to $[0,1]$. For $r$ such
steps write $\sigma_j=jb-\#A\text{ in the first }j\text{ steps}$
for the cumulative translations, including $\sigma_0=0$.
If the output has positive range, its diameter over $[0,1]$ is

$$
1-\left(\max_{0\le j\le r}\sigma_j-
           \min_{0\le j\le r}\sigma_j\right).
\tag{20.2}
$$

Indeed the composition is continuous, piecewise affine and
nondecreasing. Its derivative is one precisely on the interior
of the interval where all prefix translations remain in $[0,1]$.
A clipping plateau at any step makes the later derivative zero.
Integrating the derivative gives (20.2), with zero diameter
when the interval has zero length. The positive diameter is
bounded by the largest empty circular gap among the $r+1$
points $jb$ modulo one, since the interval of real values
$\sigma_j$ projects to an arc containing the sample.

For a direct gap bound write
$p_n+q_n\sqrt2=(1+\sqrt2)^{2n+1}$, $n\ge0$.
The integers $p_n,q_n$ are odd and coprime, since
$p_n^2-2q_n^2=-1$. The rational $(p_n-q_n)/(2q_n)$ has
reduced denominator $q_n$ and is within $1/q_n^2$ of $b$.
Also $q_{n+1}=2p_n+3q_n<6q_n$. Choose the largest
$q_n\le r$ for $r\ge1$. The first $q_n$ sample points
are within $1/q_n$ of their partners on the uniform
$q_n$-grid. The largest empty gap is at most
$3/q_n\le18/r$. It follows that an $A,B$ substring of
length $\ell\ge3$ has $y$ output diameter at most
$18/(\ell-2)$ over all finite incoming rows. If it ends
in $B$ and $\ell\ge3$, its output $x$ is exactly
$a+1/2$ for all incoming rows. The first $A$ or $B$
gives $x\ge a$ by its column differences, the second
gives $x\ge2a>1/2$, and every subsequent one retains
that lower bound.

Fix an integer $K$ with $\delta(K+1)>3C+1$. Put
$m=\lfloor N/4\rfloor$, taking $N$ large enough that
$m\ge12(K+1)$. Group successive macros into blocks of $m$.
The reset loop is forbidden. Call a block good if it has
at most $K$ occurrences of $C,D$. Each other block has
centered normalized fee at most $-(2C+1)$ by (20.1),
because its physical length is at most $N$.

Each good block contains an $A,B$ substring of length at
least $(m-K)/(K+1)$. There are no three consecutive $A$
macros under these tests. The first $A$ sends $y$ to
$[0,b]$, the second sends it to zero and gives $x\ge2a$,
and the third therefore has constant projective output.
Choose a cut at the last $B$ in the long $A,B$ substring.
Its preceding $A,B$ substring inside the same block has
length $\ell\ge(m-K)/(K+1)-2$, so $\ell-2\ge
m/[2(K+1)]$. This cut has output $x=a+1/2$ and its $y$
output lies in an interval $I$ of diameter at most $D/m$,
where $D=36(K+1)$. The interval is a property of the
substring applied to arbitrary finite incoming rows.
Choose any one point $\bar y\in I$, using the closed
range interval if an endpoint is a limit.

Consider consecutive good blocks. The word from the start
of the first chosen substring through the second cut has
physical length at most $4m\le N$, so it has nonconstant
projective product. Choose an affine interval of incoming
rows as in §18 on which the final output varies. At both
cuts the first coordinate is fixed. The second coordinate
varies, since losing all projective variation at the
earlier cut would make the final output constant. The
potential argument of §18 starts at that cut with the
surviving $y$ coordinate, and ends with the $y$ coordinate
at the next cut. It therefore gives

$$
\sum_{\text{between cuts}}v_e
\le y_{\mathrm{next}}-y_{\mathrm{old}}
\le\bar y_{\mathrm{next}}-\bar y_{\mathrm{old}}+2D/m .
\tag{20.3}
$$

A different input witness is allowed for each neighboring
pair because both endpoint ranges have diameter at most
$D/m$ and refer to the same fixed substrings.

On a maximal consecutive run of good blocks the
$\bar y$ differences telescope and cost at most one,
as the selected coordinates lie in $[0,1]$. The initial
and final pieces of the run each cost at most $C$ by
(20.1). Its entire centered fee is thus at most
$2C+1$ plus $2D/m$ per link between good blocks. There
are at most one more good runs than bad blocks. Each
bad block pays the entire constant $2C+1$, so the total
centered normalized fee through $J$ whole blocks is at
most $2C+1+2DJ/m$. A final partial block has physical
length at most $2m$ and cost at most $C$ by (20.1).
An unfinished final $B$ adds one bounded term. The
constant zero-state Bob walk is legal, so the offline
score is bounded above by these same fees. Physical
time per complete block is at least $m$. The upper
limiting excess rate is at most $2tD/m^2=O_R(N^{-2})$.
For the finitely many smaller $N$ enlarge $C_R$ using
the full value $V$ of §17. $\square$

The proof applies the exact finite window conditions to the
physical words and retains an arbitrary initial Bob score row
in the projective witness. The factor obstruction is for this
primitive Q6.1 family.
[Meyerovitch and Young, Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1)

## 追加锚（本行以下为增补区）
## 21. Exact finite cutoff pressure of the two-letter paths

Restrict Alice in the physical six-edge game to the $A$ loop
and the two-edge $B$ macro, starting at $P$. A finite horizon
may stop after the first $B$ edge. Let $L_N^{AB}$ be the
supremal upper limiting rate when every physical factor of
length at most $N$ has a non-rank-one product. Set
$D=h-2A_0=R-2/3+b>0$, $p(q)=\lfloor qb\rfloor$ and
$d(q)=2q-p(q)$ for integers $q\ge1$.

**Theorem 21.1 (Exact staircase at the physical cutoff).**
For every integer $N\ge1$ and $R\in K$ with $R\ge1$,

$$
s_N=\max\bigl(\{0\}\cup\{p(q)/q:d(q)\le N\}\bigr),
\qquad
L_N^{AB}=\frac{(1-s_N)h+s_N A_0}{2-s_N}.
$$

A periodic physical path from literal zero attains the
value. The maximum is a finite calculation with exact
quadratic arithmetic. For $N\ge2$,

$$
\frac{D}{8N^2}<L_N^{AB}-L<\frac{12D}{N^2}.
$$

**Proof.** The $A,B$ guard matrices each have every row and
column spread less than four. Therefore the padding matrix
with diagonal zero and off-diagonal eight is absorbed on
either side of either guard matrix in the min-plus product.
It is itself non-rank-one. A factor that begins and ends at
a $B$ guard can omit the last padding edge, so the shortest
physical realization of that macro factor has duration
$2\#B+\#A-1$.

After the first $B$ matrix the possible $y$ range over all
finite incoming rows is $[b,1+b]$. This follows by taking
the smallest and largest row differences of columns two
and zero, both achieved by isolating one input row. After
the first $A$ matrix the range is $[0,b]$. For either next
letter, the exact maps (18.1) take $[b,1+b]$ to the same
range as $[b,1]$. Thus after two letters the scalar $y$
range equals that from the clipped interval model starting
at $[0,1]$. All subsequent $y$ updates are independent of
$x$. The last $B$ of a word of length at least three fixes
$x=a+1/2$, by the $x\ge2a$ bound after the first two
letters. The scalar range formula (20.2) therefore shows
that a word ending in $B$ has rank-one product exactly
when the oscillation of the cumulative increments
$b-\mathbf 1_{\{A\}}$ exceeds one. Equality at one is
excluded by irrationality. For the ending-$B$ words of
length one or two this equivalence follows by direct
multiplication. For a word ending in $A$, only the
implication from rank one to oscillation above one is
needed. Oscillation below one gives a varying $y$ from
inputs with $x=a+1/2$ by (20.2), which excludes rank one.

If a $q$-macro window contains fewer than $p(q)$ letters
$A$, it has total increment greater than one. Choose a
shortest contiguous subword with increment greater than
one. Both ends are $B$, since dropping an endpoint $A$
would increase the increment. If its length is $k$,
removing its last $B$ shows that its increment lies in
$(1,1+b]$. Its $A$ count is therefore $p(k)-1$, and the
ending-$B$ criterion gives a rank-one product. Its
physical length from first to last guard is $d(k)\le d(q)$,
since $d$ increases with $q$. Thus the factor tests force
at least $p(q)$ letters $A$ in every $q$-window with
$d(q)\le N$. The limiting lower frequency of $A$ is at
least $s_N$. The diagonal fee from the legal constant
Bob walk bounds the offline score. Its rate is at most
$F(s_N)$, with $F(s)=((1-s)h+sA_0)/(2-s)$ strictly
decreasing. A terminal partial $B$ affects only a bounded
term.

For attainment follow the periodic mechanical word of
step $s_N$ from phase zero. In a $k$-factor its $A$ count
is $\lfloor ks_N\rfloor$ or $\lceil ks_N\rceil$. Every
forward increment at step $b$ is greater than $-1$ since
$s_N<b$. If a physical factor is rank one, absorption of
padding and the scalar necessary condition give an
oscillation greater than one. It must come from a forward
increment greater than one. Its shortest subword has
$A$ count $p(k)-1$ and physical length $d(k)$ by the
preceding argument. If this length is at most $N$, the
definition of $s_N$ gives $k s_N\ge p(k)$, contradicting
mechanical balance. The periodic path therefore passes
all tested lengths, including factors straddling padding.
Its actual $y$ at step $b$ dominates the mechanical phase
at step $s_N$ by monotonicity of both clipped maps. At an
$A$ step this phase is at least $1-s_N>1-b$, so the
actual score has no underflow loss. The full $B$ score
is $h$ and both projective coordinates stay nonnegative.
The score is the actual state-zero fee at every physical
prefix, giving rate $F(s_N)$.

For the bounds, the root polynomial $4x^2+4x-1$ implies
$b-p/q\ge1/(4\sqrt2\,q^2)$ for each eligible fraction.
A maximizing denominator satisfies $q<N/(2-b)$ for
$N\ge2$, since $d(q)>(2-b)q$. Use the identity
$F(s)-F(b)=D(b-s)/[(2-s)(2-b)]$ to obtain the lower
constant. For the upper constant use the Pell fractions
in §20. In reduced numerator notation their recurrence is
$(p,q)\mapsto(p+q,4p+5q)$ from $(0,1)$. Their durations
$2q-p$ increase by a factor less than six. The last one
with duration at most $N$ has $q>N/12$, and its error
below $b$ is less than $1/(4q^2)$. It is eligible for
$s_N$. Since $(2-b)^2>3$, the same rate identity gives
the upper constant. $\square$

The explicit first slopes are $0$ for $N\le8$, $1/5$ for
$9\le N\le51$, and $6/29$ for $52\le N\le302$. The exact
Codex CLI replay checks the staircase through $N=2000$.
The lower bound also strengthens the full game's lower
bound in §20, whose upper bound includes the $C,D$ macros.
[Meyerovitch and Young, Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1)

## 追加锚（本行以下为增补区）

## 22. The first finite cutoff separates the full and two-letter games

Keep the six physical edges and free Bob endpoints of §17.
Let $h=R-b$, $A_0=1/3-b$ and $D_0=(1-a)/3$ as in §§18 and 21.

**Theorem 22.1 (Exact full-game value at the first nontrivial cutoff).**
For every $R\in\mathbb Q(\sqrt2)$ with $R\ge1$, the full game has
$L_N=h/2$ for $1\le N\le 8$ and
$L_9=(4h+D_0)/9$. At cutoff nine the period
$(B_1B_2)^4D$ attains this value from the literal zero score row
and has an actual limiting rate over all physical horizons.
At that cutoff the two-letter value is smaller by $a/54>0$.

**Proof.** The constant zero-state Bob walk bounds the score
by the sum of the four diagonal macro fees, with a bounded
final correction for an unfinished $B$. The rank-one reset
edge is forbidden even at cutoff one. Each one-step macro
fee is strictly below $h/2$ for $R\ge1$. The $B$ macro costs
two physical steps and pays $h$. Its straight repetition
attains $h/2$ at every cutoff up to eight by Theorem 21.1.

The factor containing five consecutive $B_1$ edges from
the first $B_1$ through the fifth has length nine and is
rank one. The padding is the identity on these products,
and the $B^5$ rank-one criterion follows from §21 since
$5b>1$. Thus in any finite prefix at cutoff nine the number
of completed $B$ macros is at most $4(j+1)$, where $j$ is
the number of one-step macros. Each of those one-step fees
is at most $D_0$ since $D_0-A_0=a/6>0$ and $D_0-C_0=1/3$.
For $\lambda=(4h+D_0)/9$, the centered diagonal fee on
$b'$ completed $B$ macros and $j$ one-step macros is at most
$(h-2\lambda)(b'-4j)$. This is bounded above uniformly in
the length since $h-2\lambda=(h-2D_0)/9>0$.

To check the attaining period, consider its nine cyclic
factors of length nine. Its shorter factors lie inside these,
and multiplying on either side of a rank-one matrix by a
finite min-plus matrix preserves rank one. It suffices to
check the nine maximal factors. The padding $B_2$ has
diagonal zero and off-diagonal eight. It is absorbed on
either side of $B_1$ or $D$ since each corresponding row
and column span is less than eight. The nine products
therefore reduce to $B^i D B^{4-i}$ for $i=0,\ldots,4$.
The scalar fee in each matrix can be removed for a
projective computation. The normalized matrices are

$$
N_B=
\begin{pmatrix}
0&a+1/2&1\\
0&a&1+b\\
0&a+1&b
\end{pmatrix},\qquad
N_D=
\begin{pmatrix}
0&a&1\\
a-1&a-1&1\\
0&a&0
\end{pmatrix}.
$$

For $N_B^i N_D N_B^{4-i}$, the column difference
$M(j,2)-M(j,0)$ in rows $j=0,2$ is as follows.

| $i$ | Row $0$ | Row $2$ |
| --- | --- | --- |
| $0$ | $1$ | $4b$ |
| $1$ | $1$ | $4b$ |
| $2$ | $1$ | $4b$ |
| $3$ | $1$ | $4b$ |
| $4$ | $1$ | $4b$ |

For the first row, either initial letter sends $y$ to one.
Subsequent $B$ steps send every input $y\ge1$ to one.
An interior $D$ can only increase that input, and a final
$D$ preserves it since the preceding four $B$ steps set
$x=a+1/2>1-a$. If
$D$ is first, its row $2$ gives $y=0$, and four $B$ steps
give $4b$. If $B$ is first, its row $2$ gives $(x,y)=(a+1,b)$.
At each possible subsequent position of $D$, the incoming
$x$ is at least $a+1/2>1-a$. Formula (18.1) then preserves
$y$ through $D$. The four $B$ steps together give $4b$.
Thus the displayed minor difference is $1-4b=3-2\sqrt2>0$
in every cyclic factor. All shorter factors pass as well.

For the literal zero-score start and across all completed
periods, the $B$ steps add exactly $h$ to the state-zero
score and make both projective coordinates nonnegative.
Four such steps give $x=a+1/2$, regardless of the incoming
nonnegative coordinates. The $D$ step therefore adds
exactly $D_0$ to the state-zero score. That score remains
the free-terminal minimum. Bounded end corrections show
that the score divided by physical length tends to
$\lambda$. Theorem 21.1 gives $L_9^{AB}=(4h+A_0)/9$.
Their difference is $(D_0-A_0)/9=a/54$. $\square$

The exact rank-one test reads the same min-plus matrices
as the offline game. In particular projecting the full
finite cutoffs onto the $A,B$ subclass loses the value
already at the first cutoff that excludes unrestricted
$B$ repetition.
[Meyerovitch and Young, Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1)

## 追加锚（本行以下为增补区）

## 23. Exact equality with the two-letter value through cutoff fifty-one

Keep the original six physical edges, $R\ge1$ in
$\mathbb Q(\sqrt2)$, and the prescribed zero start with free
Bob terminal. Use $a=\sqrt2-1$, $b=a/2$, $h=R-b$,
$A_0=1/3-b$ and $D_0=(1-a)/3$.

**Theorem 23.1 (The second full-game cutoff plateau).**
For every integer $10\le N\le51$,

$$
L_N=L_N^{AB}=\frac{4h+A_0}{9}.
$$

The period $(B_1B_2)^4 A$ attains this rate. Put
$\lambda=(4h+A_0)/9$ and
$\gamma=(2h+5A_0-9D_0)/9>0$. For every finite admissible
physical prefix of length $n$ at any cutoff $N\ge10$,
its actual offline score is at most
$\lambda n-\gamma e+C_R$, where $e$ counts the letters
$C,D$ and $C_R$ is independent of the prefix. In particular
an attaining subsequence has $e/n\to0$.

**Proof.** In addition to the rank-one factor $B^5$ from §22,
each of the eight products

$$
B^i E B^{5-i},\qquad E\in\{C,D\},\quad i=1,2,3,4,
$$

is rank one. Here the physical factor starting at the first
$B_1$ and ending at the last $B_1$ has length ten. The
intervening pads are absorbed by the guard matrices.
For a direct product check, let $X=a+1/2$. The common
projective row of each normalized product is $(X,1)$
except for $B^4DB$, whose common row is $(3a-1/2,1)$.
These values result from applying (18.1) to the three
projective rows of the first $B$. After the first $B$,
$x\ge a$ and $y\ge b$. If $i\ge2$, the input to $E$ has
$x\ge2a>1-a$ and $y\ge ib$, so $E$ preserves $y$.
If $i=1$, it only increases the incoming $y$ after
clipping at one. In every case the remaining $B$ steps
make $y=1$ because $5b>1$. For $i=1,2$ there are at
least three final $B$ steps, which fix $x=X$. For
$i=3,4$ the initial $B$ steps already fix $x=X$.
Applying $E$ and the remaining $B$ steps to this
fixed value gives exactly the two displayed values.
Equal projective rows give the rank-one claim.

A finite prefix of complete macros has $s+1$ runs of
$B$, counting empty runs, where $s$ is its number of
non-$B$ letters. Each run length $b_j$ is at most four.
At each $C$ or $D$ separator the two adjacent lengths
sum to at most four. Otherwise, since each is at most
four, a suffix of one and a prefix of the other supply
one of the eight forbidden words. Set $d_j=4-b_j$.
The two adjacent deficits at each such separator sum
to at least four. Each $d_j$ is counted at most twice.
Thus $\sum_jd_j\ge2e$ and the total number $B'$
of complete $B$ macros obeys

$$
B'\le4(s+1)-2e=4A'+2e+4,
$$

where $A'$ counts the $A$ macros. The constant
zero-state Bob walk bounds the actual offline score by
$hB'+A_0A'+D_0 e$. Subtract $\lambda$ times the
physical length $2B'+A'+e$ of these macros. Since
$h-2\lambda>0$, insert the run bound. The coefficient
of $A'$ cancels, leaving at most
$4(h-2\lambda)-\gamma e$. At $R=1$ the numerator
of $\gamma$ is $7/6-\sqrt2/2>0$ and it increases
with $R$. If the prefix ends halfway through $B$,
the diagonal fee of that extra edge changes the
centered bound by a constant. This proves the
finite bound with the actual free terminal.

For $10\le N\le51$, §21 gives $s_N=1/5$.
Its periodic mechanical word is a cyclic shift
of $B^4A$, and the shift with four initial $B$
macros attains from the literal zero row as in
§21. Its actual limiting rate is $\lambda$.
The finite bound gives equality. Dividing its
strict surcharge by $n$ gives the assertion
on attaining subsequences. $\square$

The eight products can be checked by exact min-plus
multiplication in $\mathbb Q(\sqrt2)$, retaining the physical
pads. The plateau and the frequency bound concern the
specified primitive six-edge family of Question 6.1.
[Meyerovitch and Young, Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1)

## 追加锚（本行以下为增补区）

## 24. Exact full-game pressure at every finite cutoff

Use the six physical edges of §17 and the actual free-terminal
Bob score from the prescribed zero start. Let $s_N$ be the
rational slope in Theorem 21.1. Write $a=\sqrt2-1$,
$b=a/2$, $h=R-b$, $A_0=1/3-b$, $C_0=-a/3$ and
$D_0=(1-a)/3$ as in §23.

**Theorem 24.1 (All finite cutoffs in the six-edge family).**
For every $R\ge1$ in $\mathbb Q(\sqrt2)$ and every integer
$N\ge10$,

$$
L_N=L_N^{AB}=\frac{(1-s_N)h+s_N A_0}{2-s_N}.
$$

The periodic mechanical word from §21 attains this rate at
the physical durations. For each such $N$ there is also a
strict surcharge per $C$ or $D$ in the uniform upper bound
on the actual score of any admissible prefix.

**Proof.** Fix $N$ and choose an optimizing pair
$p_*=\lfloor q_*b\rfloor>0$ in Theorem 21.1.
Take $q_*$ to be the least denominator having this
numerator, so $q_*=\lceil p_*/b\rceil$. This choice preserves
eligibility since $d(q)=2q-\lfloor qb\rfloor$ increases,
and improves the ratio if the original denominator was
larger. Write

$$
\delta_N=5-q_*/p_*,
\qquad \delta_\infty=5-1/b=3-2\sqrt 2 .
$$

The eligible ratio $1/5$ at cutoff nine and irrationality
give $0\le\delta_N<\delta_\infty$.

Write the complete physical prefix as alternating runs of
$B$ and single letters from $\{A,C,D\}$, allowing empty runs.
As in §23 the run lengths $b_j$ are at most four, and their
deficits $d_j=4-b_j$ satisfy $d_j+d_{j+1}\ge4$ across
each $C$ or $D$. Within a block of runs separated solely by
$A$, consider any $p$ consecutive runs for $1\le p\le p_*$.
Set $q_p=\lceil p/b\rceil$. Then $\lfloor q_pb\rfloor=p$
and $d(q_p)\le d(q_*)\le N$. If these runs have at least
$q_p-p+1$ copies of $B$, their span has a $q_p$-macro
window with at most $p-1$ letters $A$. The shortest
positive-excess subword argument of §21 supplies a
rank-one physical factor of length at most $d(q_p)$.
Thus the sum of their deficits is at least $5p-q_p$.

In particular a block of $p_*$ runs has deficit at least
$\delta_N p_*$. Split any block of $\ell$ runs separated
by $A$ into these full blocks and one remainder $p<p_*$.
For $p>0$ the remainder deficit is at least
$5p-q_p>\delta_\infty p-1\ge\delta_Np-1$.
An empty remainder has no cost. We obtain the uniform
bound $\delta_N\ell-1$ on any such block's deficit.

Now partition the whole run sequence into maximal
blocks separated internally by $A$. Count the blocks
having length at least two by $r$, and count all $A$
letters by $A'$. In each of the $r$ blocks discard its
two boundary runs for the interior estimate above.
For a block of length $\ell$ the interior then has
deficit at least $\delta_N(\ell-1)-(1+\delta_N)$.
All $A$ separators occur inside these $r$ blocks,
so the total interior deficit is at least
$\delta_N A'-(1+\delta_N)r$.

On the remaining runs, retain the edges across
$C,D$ separators. The resulting graph consists of
chains and isolated runs. Let $e$ count its edges
and $o$ count the chains with an odd number of edges.
In a chain with $k$ edges, alternate edges give a
matching of size $\lceil k/2\rceil$. Every matched
edge contributes at least four to the sum of its
two endpoint deficits. The sum of the boundary
deficits is therefore at least $2e+2o$.
Between consecutive blocks counted by $r$ lies at
least one distinct chain, and each even chain has
at least two edges. Hence $r-1\le(e+o)/2$.
Combining the interior and boundary bounds gives

$$
\sum_j d_j\ge
\delta_N A'+\frac{3-\delta_N}{2}e-(1+\delta_N).
$$

The omitted coefficient of $o$ is $(3-\delta_N)/2>0$.
There are $A'+e+1$ original runs, yielding a uniform
bound on the number $B'$ of complete $B$ macros,

$$
B'\le r_A A'+r_E e+5+\delta_N,
\qquad r_A=4-\delta_N,\quad r_E=(5+\delta_N)/2 .
$$

Put $\lambda=(r_A h+A_0)/(2r_A+1)$, which equals the
formula in the theorem. The legal constant Bob walk
bounds the score by $hB'+A_0A'+D_0 e$. Subtracting
$\lambda(2B'+A'+e)$ and applying the count bound gives
$(h-2\lambda)(5+\delta_N)-\gamma_N e$ with

$$
\gamma_N=(2r_E+1)\lambda-r_Eh-D_0 .
$$

The coefficient $h-2\lambda$ is positive since
$h-2A_0=R-2/3+b>0$. Also $h-2D_0=R-2/3+a/6>0$.
For $X=A_0,D_0$ the derivative of
$(rh+X)/(2r+1)$ with respect to $r$ is
$(h-2X)/(2r+1)^2>0$. As $\delta_N$ increases,
$r_A$ decreases and $r_E$ increases. It suffices
to compare the rates at $\delta_\infty$. There the
numerator of their difference is

$$
(r_A-r_E)h+(2r_E+1)A_0-(2r_A+1)D_0
=3a(R-1)+8/3-11\sqrt2/6>0.
$$

This shows $\gamma_N>0$. The constant zero-state
Bob path is available through the final physical edge.
If the prefix ends with $B_1$ and omits $B_2$, its
bound gains $h$ and its duration increases by one,
so the centered bound increases by exactly $h-\lambda$.
This proves the stated finite upper bound including
the free terminal.

The two-letter mechanical period in §21 passes
every physical test at cutoff $N$ and attains
$\lambda$ from zero with the actual terminal
minimum. Together the bounds give the formula
at every $N\ge10$. $\square$

The cutoffs $N\le9$ are given by §22, so the
entire finite-cutoff sequence of the primitive
six-edge family is now explicit. Every cutoff
admits exact comparisons in the ordered
quadratic field, including equality.
[Meyerovitch and Young, Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1)

## 追加锚（本行以下为增补区）

## 25. The exact cutoff cluster interval and its inverse

Keep the six physical Alice edges of §17, the prescribed Alice start $P$, complete three-state Bob, the literal initial score row $(0,0,0)$ and free Bob terminal. Assume $R\in\mathbb Q(\sqrt2)$ and $R\ge1$, with the positive real embedding of $\sqrt2$. The macros $A,C,D$ have duration one and $B=B_1B_2$ has duration two. The padding $B_2$ retains zero diagonal and off-diagonal eight. The reset edge remains the constant matrix $-1$. For $L_N$ use the supremal upper limiting offline rate among infinite physical paths having no rank-one contiguous physical factor of length at most $N$. Here rank one means a finite min-plus matrix of the form $u_i+v_j$. The offline whole-word convention is the one in the original version of Meyerovitch and Young. [Meyerovitch and Young v1, §4 and Equation (6)](https://arxiv.org/html/2603.21449v1#S4.E6)

Put

$$
\begin{aligned}
t&=\sqrt2,& a&=t-1,& b&=(t-1)/2,& c&=2-b,\\
h&=R-b,& A_0&=1/3-b,& D_0&=(1-a)/3,& D&=h-2A_0=R-2/3+b>0,\\
F(s)&=\frac{(1-s)h+sA_0}{2-s},&
\lambda&=3+2t,& \rho&=3-2t=\lambda^{-1},& \mathcal A&=\frac{D}{4t}.
\end{aligned}
\tag{25.1}
$$

The input from §18 is $L=F(b)$. The input from §§21 and 24 is $L_N=F(s_N)$ for every $N\ge10$, where

$$
s_N=\max\bigl(\{0\}\cup\{\lfloor qb\rfloor/q\mid q\ge1,\ 2q-\lfloor qb\rfloor\le N\}\bigr).
\tag{25.2}
$$

Section 22 gives $L_N=h/2$ for $1\le N\le8$ and $L_9=(4h+D_0)/9$. In particular $L_9-F(1/5)=a/54>0$. The full-family upper bound of §24 supplies the necessary comparison against paths using $C,D$. The periodic $A,B$ words of §21 supply attainment from the literal zero row. [Exact full-game staircase, §24](#24-exact-full-game-pressure-at-every-finite-cutoff) · [The exceptional cutoff, §22](#22-the-first-finite-cutoff-separates-the-full-and-two-letter-games)

**Theorem 25.1 (Every cutoff cluster value).** The complete set of subsequential limits as integer $N$ tends to infinity is

$$
\operatorname{Acc}_{N\to\infty}N^2(L_N-L)
=\left[\frac{D}{4\sqrt2},\frac{D(17+12\sqrt2)}{4\sqrt2}\right]
=[\mathcal A,\lambda^2\mathcal A].
\tag{25.3}
$$

Both endpoints and every intervening real number occur. Thus the ratio of the limsup to the liminf is $17+12\sqrt2$, and there is no constant $C$ with $L_N-L\sim C/N^2$.

Proof. Define

$$
(p_0,q_0)=(0,1),\qquad
(p_{n+1},q_{n+1})=(p_n+q_n,4p_n+5q_n),\qquad
\ell_n=p_n/q_n,\quad z_n=q_nb-p_n,\quad m_n=2q_n-p_n.
\tag{25.4}
$$

Induction using $4b^2+4b=1$ and $1-4b=\rho$ gives

$$
q_n^2-4p_nq_n-4p_n^2=1,\qquad z_n=b\rho^n\in(0,1).
\tag{25.5}
$$

Consequently $p_n=\lfloor q_nb\rfloor$ and $\ell_n$ is reduced. The upper fraction $u_n=q_n/[4(p_n+q_n)]$ satisfies

$$
\ell_n<b<u_n,\qquad
q_n^2-4p_n(p_n+q_n)=1,\qquad
q_n-4(p_n+q_n)b=4bz_n>0.
\tag{25.6}
$$

Its mediant with $\ell_n$ is exactly $\ell_{n+1}$ and lies below $b$ by (25.5). This proves exhaustiveness of the records as follows. For reduced Farey neighbors $p/q<r/s$ with $rq-ps=1$, any reduced $x/y$ strictly between them has positive integers $A=ry-sx$ and $B=qx-py$ and satisfies $(x,y)=A(p,q)+B(r,s)$. Hence $y\ge q+s$, with equality only for the mediant. Apply this to the two fractions in (25.6). Every rational strictly improving $\ell_n$ while remaining below $b$ has reduced denominator at least $q_{n+1}$. Reduction only lowers a candidate denominator. The new record occurs at $q_{n+1}$ itself. Starting from $\ell_0=0$, induction therefore lists every strict record of $\lfloor qb\rfloor/q$, over all positive denominators.

The order of these records persists under the physical cutoff. For each positive integer $q$, the change in $\lfloor qb\rfloor$ when $q$ increases by one is either zero or one. Thus $d(q)=2q-\lfloor qb\rfloor$ strictly increases. A shortest positive-excess subword of $q$ macros in the argument of §21 has $\lfloor qb\rfloor-1$ letters $A$ and $q-\lfloor qb\rfloor+1$ letters $B$. It starts and ends at a $B$ guard. It retains every intervening pad and omits the final $B_2$. Its physical length is exactly

$$
2(q-\lfloor qb\rfloor+1)+(\lfloor qb\rfloor-1)-1
=2q-\lfloor qb\rfloor=d(q).
\tag{25.7}
$$

This is the activation length used in (25.2). Therefore

$$
s_N=\ell_n\quad\hbox{for }m_n\le N\le m_{n+1}-1.
\tag{25.8}
$$

For $N=1$ the maximum is also zero. The first pairs $(p_n,q_n,m_n)$ are $(0,1,2)$, $(1,5,9)$, $(6,29,52)$, $(35,169,303)$ and $(204,985,1766)$. For the full game the first $F(\ell_1)$ plateau starts at $10$, since $N=9$ has the separate value above. The next complete plateaus are $52\le N\le302$ and $303\le N\le1765$. A new record is already active at $N=m_{n+1}$. It persists at $N=m_{n+1}+1$. [Physical obstruction and attaining mechanical words, §21](#21-exact-finite-cutoff-pressure-of-the-two-letter-paths)

For $n\ge1$ put $E_n=F(\ell_n)-L$. Direct subtraction gives

$$
F(s)-F(b)=\frac{D(b-s)}{(2-s)c},\qquad
E_n=\frac{Dz_n}{cm_n}>0.
\tag{25.9}
$$

These errors strictly decrease to zero. The exact Pell identity

$$
(q_n+2p_n)+q_nt=(1+t)\lambda^n,\qquad
(q_n+2p_n)^2-2q_n^2=-1
\tag{25.10}
$$

implies $q_{n+1}/q_n\to\lambda$ and $\ell_n\to b$. Rationalizing the latter difference gives

$$
q_n^2(b-\ell_n)
=\frac{1}{2\bigl(t+(q_n+2p_n)/q_n\bigr)}\longrightarrow\frac1{4t}.
\tag{25.11}
$$

Since $m_n/q_n=2-\ell_n\to c$, (25.9) yields

$$
m_n^2E_n\longrightarrow\mathcal A,\qquad
\frac{m_{n+1}}{m_n}\longrightarrow\lambda,\qquad
(m_{n+1}-1)^2E_n\longrightarrow\lambda^2\mathcal A.
\tag{25.12}
$$

For any sequence of cutoffs tending to infinity, its plateau index tends to infinity and $1\le N/m_n\le(m_{n+1}-1)/m_n$. Thus every finite accumulation value lies in the interval in (25.3), and the same bounds exclude divergence. Conversely choose any $1<x<\lambda$ and set $N_n=\lfloor xm_n\rfloor$. Eventually this cutoff lies in plateau $n$ and $N_n^2(L_{N_n}-L)\to\mathcal A x^2$. The endpoint choices are $N_n=m_n$ and $N_n=m_{n+1}-1$. The image of $[1,\lambda]$ under $x\mapsto\mathcal A x^2$ is the entire interval in (25.3). This proves the no-gap assertion. $\square$

**Theorem 25.2 (Exact inverse thresholds and their cluster interval).** For any positive real tolerance $\epsilon$ define

$$
K_{\le}(\epsilon)=\min\{N\ge1\mid L_N-L\le\epsilon\},\qquad
K_{<}(\epsilon)=\min\{N\ge1\mid L_N-L<\epsilon\}.
\tag{25.13}
$$

Both minima are finite. Set $E_{\mathrm B}=h/2-L$ and $E_9=(4h+D_0)/9-L$. Then $E_{\mathrm B}>E_9>E_1>E_2>\cdots>0$. The following table gives every inverse cutoff, including the initial exceptions.

| Cutoff | Condition for $K_{\le}(\epsilon)$ | Condition for $K_{<}(\epsilon)$ |
| --- | --- | --- |
| $1$ | $E_{\mathrm B}\le\epsilon$ | $E_{\mathrm B}<\epsilon$ |
| $9$ | $E_9\le\epsilon<E_{\mathrm B}$ | $E_9<\epsilon\le E_{\mathrm B}$ |
| $10$ | $E_1\le\epsilon<E_9$ | $E_1<\epsilon\le E_9$ |
| $m_n$, $n\ge2$ | $E_n\le\epsilon<E_{n-1}$ | $E_n<\epsilon\le E_{n-1}$ |

In particular, for $n\ge2$ the exact equality boundary has

$$
K_{\le}(E_n)=m_n,\qquad K_{<}(E_n)=m_{n+1}.
\tag{25.14}
$$

At $E_2$, these values are $52$ and $303$. At the initial error $E_1$ they are $10$ and $52$. As positive $\epsilon$ tends to zero,

$$
\begin{aligned}
\operatorname{Acc}_{\epsilon\downarrow0}\epsilon K_{\le}(\epsilon)^2
&=\operatorname{Acc}_{\epsilon\downarrow0}\epsilon K_{<}(\epsilon)^2
=[\mathcal A,\lambda^2\mathcal A],\\
\operatorname{Acc}_{\epsilon\downarrow0}\sqrt\epsilon K_{\le}(\epsilon)
&=\operatorname{Acc}_{\epsilon\downarrow0}\sqrt\epsilon K_{<}(\epsilon)
=[\sqrt{\mathcal A},\lambda\sqrt{\mathcal A}].
\end{aligned}
\tag{25.15}
$$

These sets remain the same if tolerances are restricted to positive elements of $\mathbb Q(\sqrt2)$. Neither inverse convention admits an equivalent $C/\sqrt\epsilon$ with a constant $C$.

Proof. The staircase and the exceptional values give the table directly. The first strict comparison follows from $h-2D_0>0$, the second from $D_0-A_0=a/6>0$, and the rest from the strict increase of $\ell_n$. On the $n$th small-tolerance interval, the normalized quantity is $\epsilon m_n^2$. Its two limiting endpoint values are $E_nm_n^2\to\mathcal A$ and $E_{n-1}m_n^2\to\lambda^2\mathcal A$. These bounds capture every possible cluster value. For any $1<r<\lambda^2$, take $\epsilon_n=rE_n$. Since $E_{n-1}/E_n\to\lambda^2$, these tolerances eventually belong to the required open interval for both conventions, and $\epsilon_nm_n^2\to r\mathcal A$. For the endpoints, $\epsilon=E_n$ yields the lower endpoint for $K_{\le}$ and the upper endpoint for $K_{<}$. Tolerances $(1+1/n)E_n$ give the lower endpoint for $K_{<}$, and $(1-1/n)E_{n-1}$ give the upper endpoint for $K_{\le}$ for all sufficiently large $n$. Square roots give the second interval. To stay in the payoff field, replace a real $r$ by rational $r_n\to r$ inside $(1,\lambda^2)$. Each $E_n$ already belongs to that field, as do the stated endpoint-approaching tolerances. $\square$

The new conclusions are the exhaustive Farey record description, exact persistence at physical activation lengths, the full no-gap cluster interval and the inverse threshold laws. They are deductions from the repository's exposed six-edge construction and exact staircase. The archived exact replay checks all denominators and physical cutoffs through $2000$, the activation examples at $9$ and $52$, and literal zero-row scores for the first two positive record slopes. These finite checks accompany the all-index arguments above. No Lean verification is asserted. [Intrinsic pressure, §18](#18-the-exact-pressure-avoiding-all-rank-one-products) · [Full-family equality, §24](#24-exact-full-game-pressure-at-every-finite-cutoff)

The inverse cost measures required physical cutoff length. The unrestricted value of this same game remains $V=h/2$ by §17. The interval of normalized limits is a different object from the value of an input game. Its containing numbers outside the payoff field gives no conclusion about universal field membership or an exact algorithm for the original question. [Meyerovitch and Young v1, Question 6.1](https://arxiv.org/html/2603.21449v1#S6.Thmlemma1)

## 追加锚（本行以下为增补区）
