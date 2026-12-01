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
